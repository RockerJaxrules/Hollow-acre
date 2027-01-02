#!/usr/bin/env python3
"""bust.py: the chat portraits, typed (the busts are hand-typed in bust_f.py: read its docstring first).

    python3 -I bust.py check [judge dir]      every look composes in letters that have a colour; a face changes pixels
                                              only inside the face's box, and its brows, eyes and mouth each move; every
                                              concept pose composes; prints the figure's own numbers beside the
                                              reference's (size, colours, the line) and the typed measures; then REBUILDS
                                              the critic folder into a scratch folder and compares it byte for byte with
                                              <judge dir>/port_c_r3 (the hand-written brief and the coordinator's
                                              hidden pieces left out). Exit 1 on a problem
    python3 -I bust.py judge <id> <folder>    the critic's folder, made to be read cold: the bust in its three faces at
                                              1x and 4x, the faces close, grey and at night (its share of the moon
                                              grade), with no labels and no moods in the file names; today's whole
                                              portrait as one unnamed piece (piece_x); and the talk box: THE PROPOSAL
                                              on the game's own frames (the box without its face square, the bust
                                              standing on its top edge at the box's outer end, under half of the
                                              scene's light). The frames come from <judge dir>/port_c_stills
                                              (still_<name>.png, stills.json): screenshots of the running game, taken
                                              once, never rebuilt, and never put in the critic folder
    python3 -I bust.py drills <folder>        the three drills (bust_d.py: hair, hands, cloth) on ONE picture beside today's
                                              portrait and round 1's bust (drills.png); check composes them, prints the hair
                                              drill's numbers beside the reference's and rebuilds the picture byte for byte
    python3 -I bust.py view <id> <look> <out.png> [scale] [pose|-] [x0 y0 x1 y1]     one bust, or a crop of it
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import bust_f as BF

CW, CH = BF.CW, BF.CH


def parse_runs(text):
    """typed runs -> {y: [(x0, x1, letter or None)]}. '@y' sets the row; then one line a row: 'x0-x1' runs (a lone 'x' is one
    pixel), 'L:x0-x1' paints the letter L instead of the part's fill, '*n' at the end repeats the row n times, '.'
    is an empty row; margin notes after '|'"""
    rows, y = {}, None
    for raw in text.strip('\n').split('\n'):
        line = raw.split('|')[0].strip()
        if not line:
            continue
        if line[0] == '@':
            y = int(line[1:])
            continue
        if y is None:
            raise ValueError('a row before any @y: %r' % raw)
        toks, rep = line.split(), 1
        if toks[-1][0] == '*':
            rep, toks = int(toks[-1][1:]), toks[:-1]
        rr = []
        for t in toks:
            if t == '.':
                continue
            letter = None
            if ':' in t:
                letter, t = t.split(':')
            a, b = (t.split('-') + [None])[:2] if '-' in t else (t, t)
            a, b = int(a), int(b)
            if not (0 <= a <= b < CW):
                raise ValueError('run %r on row %d' % (t, y))
            rr.append((a, b, letter))
        for _ in range(rep):
            if not 0 <= y < CH:
                raise ValueError('row %d off the cell' % y)
            rows.setdefault(y, []).extend(rr)
            y += 1
    return rows


def compose(pid, look='neutral', pose=None, parts=None):
    """the bust as letters (CH x CW). Parts are painted first to last, later ones over earlier ones.
      a run part   {'name', 'form', 'fill', 'runs'}: its runs in its fill, or in a run's own letter
      a grid part  {'name', 'form', 'grid': (x0, y0, rows)}: letters typed whole, '.' empty
      'over': a list of letters: the part only recolours pixels that already hold one of them, and leaves their form
              alone (a shade lies on its own material, never on a line or a neighbour)
      'on':   a list of part names: with 'over' or 'map', only pixels that one of those parts painted (one lock's
              light never spills onto the next lock)
      'map':  {letter: letter}: the part recolours the pixels in its runs by that table (a lock's end turns from the
              blonde's steps to the pink's, each lock at its own height)
      'edge': False: the part draws no line of its own (glasses, an eye, a mouth)
      'group', 'inline': against a form of the same group the line takes the part's 'inline' letter (one lock over
              another: the hair's own dark, not the figure's line)
    THE LINE between forms is not typed: after the last part, a pixel takes the line's letter when a 4-neighbour is empty
    (the cell's bottom row is a cut, not an edge), or belongs to another form painted before it (the form on top carries
    the line on its own edge). Parts of one form never draw a line between them. Lines inside a form (locks, folds,
    fingers) are typed"""
    plist = list(parts if parts is not None else BF.parts(pid, look, pose))
    c = np.full((CH, CW), '.', dtype='<U1')
    form = np.full((CH, CW), '', dtype=object)
    own = np.full((CH, CW), -1, int)
    for k, part in enumerate(plist):
        over, on, table = part.get('over'), part.get('on'), part.get('map')
        if 'grid' in part:
            x0, y0, rows = part['grid']
            rows = [r.split('|')[0].strip() for r in rows.strip('\n').split('\n')]
            w = max(len(r) for r in rows)
            if any(len(r) != w for r in rows):
                raise ValueError('%s: ragged grid rows %s' % (part['name'], [i for i, r in enumerate(rows) if len(r) != w]))
            px = {(x0 + i, y0 + j): ch for j, r in enumerate(rows) for i, ch in enumerate(r) if ch != '.'}
        else:
            px = {}
            for y, rr in parse_runs(part['runs']).items():
                for a, b, letter in rr:
                    for x in range(a, b + 1):
                        px[(x, y)] = letter or part.get('fill')
        for (x, y), ch in px.items():
            if not (0 <= x < CW and 0 <= y < CH):
                raise ValueError('%s: %d,%d off the cell' % (part['name'], x, y))
            if over is not None or table is not None or on is not None:
                if on is not None and (own[y, x] < 0 or plist[own[y, x]]['name'] not in on):
                    continue
                if table is not None:
                    if c[y, x] in table:
                        c[y, x] = table[c[y, x]]
                elif over is None or c[y, x] in over:
                    c[y, x] = ch
                continue
            c[y, x] = ch
            form[y, x] = part['form']
            own[y, x] = k
    out = c.copy()
    for y in range(CH):
        for x in range(CW):
            if c[y, x] == '.' or not plist[own[y, x]].get('edge', True):
                continue
            me = plist[own[y, x]]
            for u, v in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if v >= CH:
                    continue
                if not (0 <= u < CW and 0 <= v) or c[v, u] == '.':
                    out[y, x] = BF.LINE
                    break
                if form[v, u] != form[y, x] and own[v, u] < own[y, x]:
                    other = plist[own[v, u]]
                    same = me.get('group') and me.get('group') == other.get('group')
                    out[y, x] = me.get('inline', BF.LINE) if same else BF.LINE
                    if not same:
                        break
    return out


def render(chars, pal):
    a = np.zeros(chars.shape + (4,), np.uint8)
    for ch in np.unique(chars):
        if ch == '.':
            continue
        if ch not in pal:
            raise KeyError('letter %r has no colour' % ch)
        h = pal[ch]
        a[chars == ch] = (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), 255)
    return a


def on_ground(a, ground=(62, 60, 70, 255), scale=1):
    im = Image.new('RGBA', (a.shape[1], a.shape[0]), ground)
    im.alpha_composite(Image.fromarray(a, 'RGBA'))
    return im.resize((im.width * scale, im.height * scale), Image.NEAREST) if scale != 1 else im


# ---- pictures -----------------------------------------------------------------------------------------------------------
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
JUDGE = os.path.join(HERE, '..', 'judge')
FOLDER = {'mae': 'port_c_r3'}
STILLS = 'port_c_stills'            # the game's own frames, kept beside the critic folders, never inside one
LOOKS = ('neutral',)                  # round 3: her neutral face first; the other five after the coordinator's look
POSES = (('A', 'A  her arm down'), ('B', 'B  her hand on her hip (picked)'), ('C', 'C  her hand at her glasses'))
# today's sheet: the script's faces on today's portraits (src/chap3.js CP3_X: neutral, warm -> happy, worried -> think)
TODAY_FACE = {'neutral': 'neutral', 'warm': 'happy', 'worried': 'think'}
SHEET = (58, 56, 62, 255)
INK = (236, 232, 222, 255)
FONT = os.path.join(ROOT, 'spr', 'fonts', 'HollowPixel-Regular.ttf')


def bust(pid, look='neutral', pose=None):
    return render(compose(pid, look, pose), BF.palette(pid) if pose else BF.bust_palette(pid))


def today(pid, look):
    """today's portrait of the same person (spr/portraits/portraits_hd_day.png, read only): the 128 x 128 cell"""
    import json
    j = json.load(open(os.path.join(ROOT, 'spr', 'portraits', 'portraits_hd.json')))
    im = Image.open(os.path.join(ROOT, 'spr', 'portraits', 'portraits_hd_day.png')).convert('RGBA')
    r, e, w, h = j['ids'].index(pid), j['expr'].index(TODAY_FACE[look]), j['pw'], j['ph']
    return np.array(im.crop((e * w, r * h, e * w + w, r * h + h)))


def grey(a):
    g = a.copy().astype(float)
    L = 0.299 * g[..., 0] + 0.587 * g[..., 1] + 0.114 * g[..., 2]
    for i in range(3):
        g[..., i] = L
    return g.astype(np.uint8)


def night(a):
    """the game's moon grade, approximately (core.night): darker, blue-shifted, desaturated"""
    import core
    return core.night(a)


LIGHT = 0.5         # a bust in the talk box takes this much of the scene's light: it stands in front of the scene


def lit(a, to, share=LIGHT):
    """a bust under part of a scene's light: each pixel moved `share` of the way to what the scene's grade makes of it.
    to: the graded picture (the moon grade), or (r, g, b, alpha), a scene's flat overlay as measured on a still (the
    rain's: its colour and how much of it lies over the sprites)"""
    f = a.astype(float)
    if isinstance(to, (tuple, list)):
        r, g, b, al = to
        t = f.copy()
        for i, v in enumerate((r, g, b)):
            t[..., i] = f[..., i] * (1 - al) + v * al
    else:
        t = to.astype(float)
    out = f + (t - f) * share
    out[..., 3] = f[..., 3]
    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def moonlit(a):
    """the bust as the talk box shows it at night: its share of the moon grade's darkness and its blue, and none of its
    greying, so the blonde stays blonde and the pink pink (the moon grade on white gives the three factors)"""
    w = night(np.full((1, 1, 4), 255, np.uint8))[0, 0, :3].astype(float) / 255
    out = a.astype(float)
    out[..., :3] *= 1 - LIGHT * (1 - w)
    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def up(a, k=1, ground=None):
    im = Image.fromarray(np.ascontiguousarray(a), 'RGBA')
    if ground:
        g = Image.new('RGBA', im.size, ground)
        g.alpha_composite(im)
        im = g
    return im.resize((im.width * k, im.height * k), Image.NEAREST) if k != 1 else im


def row(tiles, labels, pad=8, head=14, ground=SHEET):
    """PIL tiles side by side under their labels"""
    from PIL import ImageDraw
    W = pad + sum(t.width + pad for t in tiles)
    H = head + max(t.height for t in tiles) + pad
    out = Image.new('RGBA', (W, H), ground)
    d = ImageDraw.Draw(out)
    x = pad
    for t, lab in zip(tiles, labels):
        d.text((x, 2), lab, fill=INK)
        out.alpha_composite(t, (x, head))
        x += t.width + pad
    return out


HEAD = (18, 6, 112, 116)               # x0, y0, x1, y1: her head and shoulders, for the face sheets


def chat_box(still, box, su, name, text, bust_im, k, flip=False, fs=18, ns=15, pad=(14, 12)):
    """THE PROPOSAL on a still of the running game: the talk box (src/cut3.js #cut3Say) redrawn at its own place and size
    without its face square, the name and the words from its left edge, and the bust standing on its top edge at k
    screen px an art px (whole px), at the box's OUTER edge (the figure's own outermost pixel over the box's outer
    ring: as far from the people in the middle of the scene as the box reaches). still: the game's own frame with
    today's box; box: the box's rectangle in it; bust_im: the bust, already under its share of the scene's light"""
    from PIL import ImageDraw, ImageFont
    im = still.convert('RGBA').copy()
    d = ImageDraw.Draw(im)
    x, y, w, h = [int(round(v)) for v in box]
    r1, r2, r3 = [max(1, int(round(v * su))) for v in (2, 3, 2)]
    for inset, col in ((r1 + r2 + r3, '#1a0e06'), (r1 + r2, '#c89858'), (r1, '#1a0e06'), (0, '#2a1a0e')):
        d.rectangle([x - inset, y - inset, x + w - 1 + inset, y + h - 1 + inset], fill=col)
    px, py = int(round(pad[0] * su)), int(round(pad[1] * su))
    f_nm = ImageFont.truetype(FONT, int(round(ns * su)))
    f_tx = ImageFont.truetype(FONT, int(round(fs * su)))
    d.fontmode = '1'
    d.text((x + px, y + py), name, font=f_nm, fill='#ffd27a')
    yy = y + py + int(round((ns + 10) * su))
    words, line = text.split(), ''
    for wd in words + [None]:
        t = (line + ' ' + wd).strip() if wd else None
        if wd is None or d.textlength(t, font=f_tx) > w - 2 * px:
            d.text((x + px, yy), line, font=f_tx, fill='#f4e6c8')
            yy += int(round(fs * 1.35 * su))
            line = wd or ''
        else:
            line = t
    b = up(bust_im, k)
    if flip:
        b = b.transpose(Image.FLIP_LEFT_RIGHT)
    left = int(np.nonzero(np.asarray(b)[..., 3].any(axis=0))[0][0])            # the figure's own outermost column
    bx = x - (r1 + r2 + r3) - left
    im.alpha_composite(b, (bx, y - (r1 + r2 + r3) - b.height))
    return im


def stills(folder):
    """the game's own frames (taken once from the running game, not rebuilt): {name: (image, box, interface scale)} from
    still_<name>.png and stills.json. They show today's portrait in today's box, so they stay out of the critic folder"""
    import json
    p = os.path.join(folder, 'stills.json')
    if not os.path.exists(p):
        return {}
    j = json.load(open(p))
    return {n: (Image.open(os.path.join(folder, 'still_%s.png' % n)), v) for n, v in j.items()}


def judge(pid, out, src=None, quiet=False):
    """the critic's folder, made to be READ COLD: no labels on the sheets and no moods in the file names (the three
    faces stand left to right in the order of LOOKS), and today's portrait goes in unnamed, as one of the pieces
    (piece_x). src: the folder that holds the game's stills (default: STILLS beside the critic folder)"""
    os.makedirs(out, exist_ok=True)
    save = lambda im, n: im.save(os.path.join(out, n))
    bare = [''] * len(LOOKS)
    # the finished bust in its three faces
    bs = {f: bust(pid, f) for f in LOOKS}
    for k in (1, 4):
        save(row([up(bs[f], k, SHEET) for f in LOOKS], bare), 'bust_%dx.png' % k)
    x0, y0, x1, y1 = HEAD
    for k in (1, 6):
        save(row([up(bs[f][y0:y1, x0:x1], k, SHEET) for f in LOOKS], bare), 'faces_%dx.png' % k)
    save(row([up(grey(bs[f]), 4, SHEET) for f in LOOKS], bare), 'bust_grey_4x.png')
    for k in (1, 4):
        save(row([up(moonlit(bs[f]), k, (16, 18, 30, 255)) for f in LOOKS], bare, ground=(16, 18, 30, 255)),
             'bust_night_%dx.png' % k)
    # today's portrait, whole, the same three faces: a piece among the hidden pieces
    td = {f: today(pid, f) for f in LOOKS}
    for k in (1, 4):
        save(row([up(td[f], k, SHEET) for f in LOOKS], bare), 'piece_x_%dx.png' % k)
    # the talk box: THE PROPOSAL on the game's own frames, the bust under half of that scene's light (stills.json
    # 'light': the scene's overlay as measured on a sprite in the still)
    for n, (still, v) in sorted(stills(src or os.path.join(os.path.dirname(os.path.abspath(out)), STILLS)).items()):
        dpr = v.get('dpr', 1)
        for i, f in enumerate(LOOKS):
            b = lit(bs[f], tuple(v['light'])) if v.get('light') else bs[f]
            save(chat_box(still, [q * dpr for q in v['box']], v['su'] * dpr, BF.NAME[pid], BF.CHAT_LINE[f], b,
                          BF.CHAT_SCALE[n] * dpr, fs=v.get('fs', 18), ns=v.get('ns', 15), pad=tuple(v.get('pad', (14, 12)))),
                 'chat_%s_%d.png' % (n, i + 1))
    if not quiet:
        print('wrote', out, len(os.listdir(out)), 'files')


# ---- the checks ---------------------------------------------------------------------------------------------------------
def measures(pid):
    """the bust's own numbers, the ones measured on the reference (the table in bust_f.py)"""
    c = compose(pid)
    a = render(c, BF.bust_palette(pid))
    op = c != '.'
    ys, xs = np.nonzero(op)
    lum = lambda h: 0.299 * int(h[1:3], 16) + 0.587 * int(h[3:5], 16) + 0.114 * int(h[5:7], 16)
    dark = np.isin(c, [k for k, v in BF.bust_palette(pid).items() if lum(v) <= 45])
    pad = np.pad(op, 1)
    edge = op & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
    edge[-1, :] = False
    n = int(op.sum())
    cols = len({tuple(v) for v in a[op]})
    return dict(size=(int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)), px=n, colours=cols,
                dark=round(100 * dark.sum() / n, 1), inner=int(round(1000 * (dark & ~edge).sum() / n)),
                letters=''.join(sorted(set(c[op]))))


def check(judge_dir=JUDGE):
    import tempfile, filecmp
    bad = 0
    for pid in BF.BUST:
        pal = BF.bust_palette(pid)
        base = compose(pid, 'neutral')
        nocol = False
        for look in LOOKS:
            c = compose(pid, look)
            miss = sorted(str(q) for q in set(np.unique(c)) - set(pal) - {'.'})
            if miss:
                print(pid, look, 'letters with no colour', miss)
                bad += 1
                nocol = True
            ys, xs = np.nonzero(c != base)
            if look != 'neutral':
                if not len(ys):
                    print(pid, look, 'is the neutral face')
                    bad += 1
                    continue
                box = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
                fx0, fy0, fx1, fy1 = BF.FACE_BOX[pid]
                inside = fx0 <= box[0] and box[2] <= fx1 and fy0 <= box[1] and box[3] <= fy1
                regs = {n: int(((ys >= a) & (ys <= b)).sum()) for n, (a, b) in BF.FACE_ROWS[pid].items()}
                print('%s %-8s %3d px differ from neutral, x%d-%d y%d-%d (%s her face box); %s' % (
                    pid, look, len(ys), box[0], box[2], box[1], box[3], 'inside' if inside else 'OUTSIDE',
                    ', '.join('%s %d' % kv for kv in regs.items())))
                bad += not inside
                if min(regs.values()) < 6:
                    print(pid, look, 'a part of the face barely moves', regs)
                    bad += 1
        for pose, _ in POSES:
            compose(pid, pose=pose)
        if nocol:
            continue                                # nothing to render
        m = measures(pid)
        print('%s: the figure %dx%d px, %d opaque, %d colours; dark (the line and the blacks) %.1f%% of it, %d per 1000 inside '
              'the silhouette; letters %s' % (pid, m['size'][0], m['size'][1], m['px'], m['colours'], m['dark'], m['inner'], m['letters']))
        for k, v in BF.MEASURED[pid].items():
            print('   %-14s hers %-22s the reference %s' % (k, v[0], v[1]))
        have = os.path.join(judge_dir, FOLDER[pid])
        with tempfile.TemporaryDirectory() as tmp:
            judge(pid, tmp, src=os.path.join(judge_dir, STILLS), quiet=True)
            mine = sorted(os.listdir(tmp))
            if not os.path.isdir(have):
                print('rebuilt %d files; no %s to compare with' % (len(mine), have))
                continue
            # left out: the hand-written brief, and the hidden pieces the coordinator adds (piece_* that are not mine)
            keep = {'brief.txt'} | {x for x in os.listdir(have) if x.startswith('piece_') and x not in mine}
            theirs = sorted(x for x in os.listdir(have) if x not in keep)
            diff = [x for x in mine if x not in theirs or not filecmp.cmp(os.path.join(tmp, x), os.path.join(have, x), shallow=False)]
            extra = [x for x in theirs if x not in mine]
            print('%s: %d files rebuilt, %s' % (FOLDER[pid], len(mine), 'all the same byte for byte' if not diff and not extra
                                                else 'DIFFERENT %s, not rebuilt %s' % (diff, extra)))
            bad += len(diff) + len(extra)
    print('bust check:', 'clean' if not bad else '%d problems' % bad)
    return bad


# ---- the drills (bust_d.py) ---------------------------------------------------------------------------------------------
DRILL_FOLDER = 'port_c_drills'
DRILL_CROP = {'hair': (0, 0, 128, 172), 'hands': (4, 36, 116, 200), 'cloth': (26, 68, 102, 180)}     # x0, y0, x1, y1


def drill(name):
    import bust_d as BD
    return render(compose('mae', parts=BD.DRILLS[name]), BD.palette())


def drills(out, quiet=False):
    """ONE picture: the three drills (hair; the hands on their whole arms; cloth) beside today's portrait of her and
    round 1's bust, large and at 1x"""
    from PIL import ImageDraw
    os.makedirs(out, exist_ok=True)
    cut = lambda a, n: a[DRILL_CROP[n][1]:DRILL_CROP[n][3], DRILL_CROP[n][0]:DRILL_CROP[n][2]]
    ds = {n: cut(drill(n), n) for n in ('hair', 'hands', 'cloth')}
    td = today('mae', 'neutral')
    r1 = render(compose('mae', parts=BF.round1('mae', 'neutral')), BF.palette('mae'))
    big = [up(ds['hair'], 3, SHEET), up(ds['hands'], 3, SHEET), up(ds['cloth'], 3, SHEET), up(td, 3, SHEET), up(r1, 3, SHEET)]
    labs = ['DRILL 1 hair (3x)', 'DRILL 2 hands, on their arms (3x)', 'DRILL 3 cloth (3x)', "today's portrait (3x)",
            'round 1 (3x)']
    top = row(big, labs)
    small = row([up(ds['hair'], 1, SHEET), up(ds['hands'], 1, SHEET), up(ds['cloth'], 1, SHEET), up(td, 1, SHEET), up(r1, 1, SHEET)],
                ['hair 1x', 'hands and arms', 'cloth', 'today', 'round 1'])
    im = Image.new('RGBA', (max(top.width, small.width), top.height + small.height), SHEET)
    im.alpha_composite(top, (0, 0))
    im.alpha_composite(small, (0, top.height))
    im.save(os.path.join(out, 'drills.png'))
    if not quiet:
        print('wrote', os.path.join(out, 'drills.png'), im.size)


def drill_measures():
    """the hair drill's own numbers, the ones counted on the reference"""
    import bust_d as BD
    c = compose('mae', parts=BD.DRILLS['hair'])
    blonde = np.isin(c, list('ABCDEF'))
    share = {L: int(round(100 * (c == L).sum() / blonde.sum())) for L in 'ABCDEF'}
    seen = np.zeros(c.shape, bool)
    pieces = []
    for y, x in zip(*np.nonzero(c == 'F')):
        if seen[y, x]:
            continue
        st, n = [(x, y)], 0
        seen[y, x] = True
        while st:
            u, v = st.pop()
            n += 1
            for a, b in ((u + 1, v), (u - 1, v), (u, v + 1), (u, v - 1)):
                if 0 <= a < CW and 0 <= b < CH and c[b, a] == 'F' and not seen[b, a]:
                    seen[b, a] = True
                    st.append((a, b))
        pieces.append(n)
    locks = [q['name'] for q in BD.DRILLS['hair'] if q.get('group') == 'hair' and 'runs' in q and 'on' not in q]
    return dict(locks=locks, share=share, shine=sorted(pieces, reverse=True),
                pink=int(np.isin(c, list('rstuvh')).sum()), hair=int(np.isin(c, list('ABCDEFrstuvh')).sum()))


def check_drills(judge_dir=JUDGE):
    import tempfile, filecmp
    import bust_d as BD
    bad = 0
    pal = BD.palette()
    for n, parts in BD.DRILLS.items():
        c = compose('mae', parts=parts)
        miss = sorted(str(q) for q in set(np.unique(c)) - set(pal) - {'.'})
        if miss:
            print('drill', n, 'letters with no colour', miss)
            bad += 1
    m = drill_measures()
    print('hair drill: %d locks typed (%s); the blonde by step %s; the shine %d pieces of %s px; pink %d of %d hair px' % (
        len(m['locks']), ' '.join(m['locks']), ' '.join('%s %d%%' % kv for kv in m['share'].items()), len(m['shine']),
        m['shine'], m['pink'], m['hair']))
    for k, v in BD.MEASURED.items():
        print('   %-12s the drill %-40s the reference %s' % (k, v[0], v[1]))
    have = os.path.join(judge_dir, DRILL_FOLDER)
    with tempfile.TemporaryDirectory() as tmp:
        drills(tmp, quiet=True)
        if not os.path.isdir(have):
            print('rebuilt drills.png; no %s to compare with' % have)
        else:
            same = filecmp.cmp(os.path.join(tmp, 'drills.png'), os.path.join(have, 'drills.png'), shallow=False)
            print('%s: drills.png rebuilt, %s' % (DRILL_FOLDER, 'the same byte for byte' if same else 'DIFFERENT'))
            bad += not same
    print('drills check:', 'clean' if not bad else '%d problems' % bad)
    return bad


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        jd = sys.argv[2] if len(sys.argv) > 2 else JUDGE
        sys.exit(1 if check(jd) + check_drills(jd) else 0)
    elif cmd == 'drills':
        drills(sys.argv[2])
    elif cmd == 'judge':
        judge(sys.argv[2], sys.argv[3])
    elif cmd == 'view':
        pid, look, out = sys.argv[2:5]
        k = int(sys.argv[5]) if len(sys.argv) > 5 else 3
        pose = sys.argv[6] if len(sys.argv) > 6 and sys.argv[6] != '-' else None
        a = bust(pid, look, pose)
        if len(sys.argv) > 7:                       # a crop x0 y0 x1 y1
            x0, y0, x1, y1 = map(int, sys.argv[7:11])
            a = a[y0:y1, x0:x1]
        on_ground(a, scale=k).save(out)
        print('wrote', out)
