#!/usr/bin/env python3
"""people.py: the townsfolk (people_f.py) composed, checked, measured and shown.

    python3 -I people.py check               every frame: the letters, the lint, the outline, the blink and the breath where they
                                             may change, the soles, the looks; exit 1 on any problem
    python3 -I people.py measure             their heads and heights beside hers (her locked idle), as a table
    python3 -I people.py view <outdir>       working views: 1x, 4x, grey and night
    python3 -I people.py write <outdir>      each person's sheet in today's layout (spr/lpc/<id>.png: 432x1856, 48x64 frames), only
                                             the rows drawn so far, for the install step; nothing is installed here
    python3 -I people.py install <outdir>    the two sheets the game draws behind ?v3=1 (src/people3.js, spr/v3/people): each person by
                                             day and in mourning, 9x8 frames: walk N W S E (standing, 1-8), idle N W S E
    python3 -I people.py judge <folder>      the critic folder (people_judge.py)
Nothing is drawn here: every pixel is one typed in people_f.py.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import people_f as P

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FACINGS = 'SENW'
NAMES = {'mae': 'Caitlyn', 'agnes': 'Agnes'}
IDS = [i for i in ('mae', 'agnes') if i in P.PARTS]
FW, FH, COLS, ROWS = 48, 64, 9, 29
IDLE_ROW = {'N': 8, 'W': 9, 'S': 10, 'E': 11}            # today's rows (farmer.json)
WALK_ROW = {'N': 0, 'W': 1, 'S': 2, 'E': 3}
SOLE = 61                                                 # the soles' outline row, hers
# the head's own rows, crown line to chin line (a bun or a hat apart), and the eye box a blink may change
HEAD = {'mae': (16, 35), 'agnes': (24, 43)}
EYES = {'mae': (28, 30), 'agnes': (34, 36)}
EDGE_OK = set('oABrWGQl1')                       # what may lie on the silhouette: the outline, or a lit edge's deep step


def palette(who, look='day'):
    """letter -> colour. look: 'day', a named look (people_f.LOOKS), or either with '+night' (the ramps under the moon)"""
    name, _, night = look.partition('+')
    pal = {'o': P.OUTLINE}
    for slot, r in P.RAMPS[who].items():
        pal.update(r)
    if name != 'day':
        for slot, r in P.LOOKS[who][name].items():
            pal.update(r)
    if night:
        keys = sorted(pal)
        a = np.array([[C.hexrgb(pal[k]) + (255,) for k in keys]], np.uint8)
        pal = {k: '#%02x%02x%02x' % tuple(int(v) for v in c[:3]) for k, c in zip(keys, C.night(a)[0])}
    return pal


def dressed(who, f, name, part, look):
    """a part as a look wears it: the part, with its sleeves if the look has sleeves, and what lies over it"""
    d = getattr(P, 'DRESS', {}).get(who, {}).get(look.partition('+')[0])
    rows, x0, y0 = part
    if not d:
        return [part]
    if name == 'torso':
        x, y, over = d['over'][f]
        return [part, (C.part(over), x, y)]
    if name.startswith(('arm', 'near', 'far')):
        band = [j for j, r in enumerate(rows) if 'k' in r]
        n = d['hand'].get(f, {}).get(name, 99) - y0
        n = n if n < len(rows) else band[0] if band else len(rows) - 5
        swap = str.maketrans(d['sleeve'])
        return [([r.translate(swap) if j < n else r for j, r in enumerate(rows)], x0, y0)]
    return [part]


def layers(who, f, k=0, look='day'):
    """the idle's frame k as a layer list (core.compose)"""
    move = P.IDLE[who][f].get(k, {}) if k else {}
    blink = move == 'blink'
    move = {} if blink else move
    var = P.VARIANTS[who][f]
    out = []
    for name, x0, y0, rows in P.PARTS[who][f]:
        dx = dy = 0
        if name in move:
            to, dx, dy = move[name]
            if to != name:
                x0, y0, rows = var[to]
                name = to
        out += [(r, x + dx, y + dy) for r, x, y in dressed(who, f, name, (C.part(rows), x0, y0), look)]
    if blink:
        x0, y0, rows = var['blink']
        out.append((C.part(rows), x0, y0))
    return out


def chars(who, f, k=0, look='day'):
    return C.compose(layers(who, f, k, look))


def rgba(who, f, k=0, look='day'):
    return C.render(chars(who, f, k, look), palette(who, look))


def has_walk(who, f):
    return f in getattr(P, 'WALK', {}).get(who, {})


def walk_layers(who, f, k, look='day'):
    """walk frame k (1-8, today's columns) as a layer list"""
    lib = dict({n: (x, y, r) for n, x, y, r in P.PARTS[who][f]}, **P.VARIANTS[who][f])
    lib.update(P.STEPS[who][f])
    out = []
    for name, dx, dy, *cut in P.WALK[who][f][k - 1]:
        x0, y0, rows = lib[name]
        end = y0 + len(C.part(rows)) - 1
        for i, (rows, x0, y0) in enumerate(dressed(who, f, name, (C.part(rows), x0, y0), look)):
            if cut:
                a, b = max(0, cut[0] - y0), max(0, cut[1] - y0 + 1)
                if i and cut[1] >= end:           # what hangs below the top's hem goes with the hem
                    b = len(rows)
                rows, y0 = rows[a:b], y0 + a
            if rows:
                out.append((rows, x0 + dx, y0 + dy))
    return out


def walk_chars(who, f, k, look='day'):
    return C.compose(walk_layers(who, f, k, look))


def walk_rgba(who, f, k, look='day'):
    return C.render(walk_chars(who, f, k, look), palette(who, look))


def her(f='S'):
    return np.array(Image.open(os.path.join(HERE, 'locked', 'her_r21_idle_%s.png' % f)).convert('RGBA'))


def today(who, f, k=0, clip='idle'):
    """today's sprite (spr/lpc/<id>.png, read only)"""
    im = Image.open(os.path.join(ROOT, 'spr', 'lpc', who + '.png')).convert('RGBA')
    r = (IDLE_ROW if clip == 'idle' else WALK_ROW)[f]
    return np.array(im.crop((k * FW, r * FH, k * FW + FW, r * FH + FH)))


def box(a):
    m = a[..., 3] > 0 if a.ndim == 3 else a != '.'
    ys, xs = np.where(m)
    return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())


def lone(c):
    """a fill pixel with no 8-neighbour of its own letter or of a letter beside it on its ramp is a speck"""
    hers = 'M' in c                          # Caitlyn's letters: the peach px h is hair, n her cuff
    ramps = ['1234bpL', 'ABCDEFVe' + 'hrstuv' * hers, 'QRTU', 'GHMNn' if hers else 'lmnqh', 'WXYZ', 'xy', 'kK', 'wgij', 'acdf', 'IOPS']
    of = {}
    for r in ramps:
        for ch in r:
            of[ch] = r
    out = []
    for y in range(1, FH - 1):
        for x in range(1, FW - 1):
            ch = c[y, x]
            if ch in '.o':
                continue
            near = [c[y + j, x + i] for j in (-1, 0, 1) for i in (-1, 0, 1) if i or j]
            if not any(n in of[ch] for n in near):
                out.append((x, y, str(ch)))
    return out


def check():
    bad = []
    for who in IDS:
        pal = palette(who)
        for look in ['day'] + sorted(P.LOOKS[who]):
            q = palette(who, look)
            if set(q) != set(pal):
                bad.append('%s look %s: other letters than the day ramps' % (who, look))
        used = set()
        for f in FACINGS:
            rest = chars(who, f)
            for k in range(8):
                look = 'day' if k < 4 else 'funeral'
                k %= 4
                c = chars(who, f, k, look)
                rest = chars(who, f, 0, look)
                tag = '%s %s idle %d %s' % (who, f, k, look)
                miss = {str(v) for v in np.unique(c)} - set(pal) - {'.'}
                if miss:
                    bad.append('%s: letters with no colour %s' % (tag, sorted(miss)))
                    continue
                used |= {str(v) for v in np.unique(c)} - {'.'}
                bad += ['%s: open fill pixel %s at %d,%d' % (tag, e[3], e[1], e[2]) for e in C.lint(c, edge_ok=EDGE_OK)]
                bad += ['%s: a speck %s at %d,%d' % (tag, e[2], e[0], e[1]) for e in lone(c)]
                x0, y0, x1, y1 = box(c)
                if y1 != SOLE:
                    bad.append('%s: the soles on row %d, not %d' % (tag, y1, SOLE))
                if x0 < 2 or x1 > FW - 3 or y0 < 2:
                    bad.append('%s: past the frame\'s margin (%d-%d, top %d)' % (tag, x0, x1, y0))
                d = c != rest
                if k == 3:
                    ys = np.where(d)[0]
                    if f == 'N' and d.any() or f != 'N' and (not d.any() or ys.min() < EYES[who][0] or ys.max() > EYES[who][1]):
                        bad.append('%s: the blink leaves the eye rows' % tag)
                if k in (1, 2):
                    ys = np.where(d)[0]
                    if not d.any():
                        bad.append('%s: no breath' % tag)
                    head = C.compose([(C.part(r), x, y) for n, x, y, r in P.PARTS[who][f] if n == 'head']) != '.'
                    if (d & head)[:HEAD[who][1] - (8 if f == 'N' else 0)].any():      # from behind her back stands before the nape
                        bad.append('%s: the breath moves the head (row %d)' % (tag, np.where(d & head)[0].min()))
                    if (c[59:] != rest[59:]).any():
                        bad.append('%s: the breath moves the feet' % tag)
        for f in FACINGS:
            if not has_walk(who, f):
                continue
            seen = [chars(who, f).tobytes()]
            for k in range(1, 17):
                look = 'day' if k < 9 else 'funeral'
                k = (k - 1) % 8 + 1
                c = walk_chars(who, f, k, look)
                tag = '%s %s walk %d %s' % (who, f, k, look)
                miss = {str(v) for v in np.unique(c)} - set(pal) - {'.'}
                if miss:
                    bad.append('%s: letters with no colour %s' % (tag, sorted(miss)))
                    continue
                bad += ['%s: open fill pixel %s at %d,%d' % (tag, e[3], e[1], e[2]) for e in C.lint(c, edge_ok=EDGE_OK)]
                bad += ['%s: a speck %s at %d,%d' % (tag, e[2], e[0], e[1]) for e in lone(c)]
                x0, y0, x1, y1 = box(c)
                if x0 < 1 or x1 > FW - 2 or y0 < 2 or y1 > FH - 1 or y1 < SOLE - 2:
                    bad.append('%s: past the frame, or off the ground (%d-%d, %d-%d)' % (tag, x0, x1, y0, y1))
                if look == 'day' and c.tobytes() in seen:
                    bad.append('%s: a copy of another frame' % tag)
                seen.append(c.tobytes())
                used |= {str(v) for v in np.unique(c)} - {'.'}
        if set(pal) - used:
            bad.append('%s: letters never drawn %s' % (who, sorted(set(pal) - used)))
        if len({chars(who, f).tobytes() for f in FACINGS}) < 4 or (chars(who, 'W') == chars(who, 'E')[:, ::-1]).all():
            bad.append('%s: a facing is a copy of another' % who)
        n = {f: len(C.colours(chars(who, f), pal)) for f in FACINGS}
        print('%-9s letters %d, colours a frame %s, breath px %s, blink px %s' % (
            NAMES[who], len(used), n, {f: [int((chars(who, f, k) != chars(who, f)).sum()) for k in (1, 2)] for f in FACINGS},
            {f: int((chars(who, f, 3) != chars(who, f)).sum()) for f in FACINGS}))
    for b in bad:
        print('  BAD', b)
    print('people check: %s' % ('%d problems' % len(bad) if bad else 'clean'))
    return not bad


def measure():
    """heads and heights beside hers: the head from its crown line to its chin line, the figure to the soles"""
    out = [('her', 'S', 16, 35, her('S'))] + [(NAMES[w], 'S', *HEAD[w], rgba(w, 'S')) for w in IDS]
    print('%-9s %6s %5s %9s %10s %11s %9s' % ('facing S', 'height', 'width', 'head rows', 'head/height', 'under chin', 'eye row'))
    for n, f, a, b, im in out:
        x0, y0, x1, y1 = box(im)
        eye = {'her': 28}.get(n) or EYES[[k for k, v in NAMES.items() if v == n][0]][0]
        print('%-9s %6d %5d %9d %10.2f %11d %9d' % (n, y1 - y0 + 1, x1 - x0 + 1, b - a + 1, (b - a + 1) / (y1 - y0 + 1), y1 - b, eye))
    for f in FACINGS:
        print(f, ' '.join('%s %dx%d' % ((n,) + (lambda q: (q[2] - q[0] + 1, q[3] - q[1] + 1))(box(im)))
                          for n, im in [('her', her(f))] + [(NAMES[w], rgba(w, f)) for w in IDS]))


def write(out):
    os.makedirs(out, exist_ok=True)
    for who in IDS:
        im = Image.new('RGBA', (COLS * FW, ROWS * FH), (0, 0, 0, 0))
        for f in FACINGS:
            for k in range(4):
                im.paste(Image.fromarray(rgba(who, f, k)), (k * FW, IDLE_ROW[f] * FH))
            im.paste(Image.fromarray(rgba(who, f)), (0, WALK_ROW[f] * FH))      # walk column 0 is idle column 0
            for k in range(1, 9) if has_walk(who, f) else ():                   # a facing with no walk yet stays empty
                im.paste(Image.fromarray(walk_rgba(who, f, k)), (k * FW, WALK_ROW[f] * FH))
        im.save(os.path.join(out, who + '.png'))
        print('wrote', os.path.join(out, who + '.png'))


def install(out):
    os.makedirs(out, exist_ok=True)
    for who in IDS:
        for look, tail in (('day', ''), ('funeral', '_black')):
            im = Image.new('RGBA', (COLS * FW, 8 * FH), (0, 0, 0, 0))
            for r, f in enumerate('NWSE'):
                for k in range(9):
                    im.paste(Image.fromarray(walk_rgba(who, f, k, look) if k else rgba(who, f, 0, look)), (k * FW, r * FH))
                for k in range(4):
                    im.paste(Image.fromarray(rgba(who, f, k, look)), (k * FW, (4 + r) * FH))
            im.save(os.path.join(out, who + tail + '.png'), optimize=True)
            print('wrote', os.path.join(out, who + tail + '.png'))


def view(out):
    os.makedirs(out, exist_ok=True)
    rows = [[her(f) for f in FACINGS]] + [[rgba(w, f) for f in FACINGS] for w in IDS]
    flat = [a for r in rows for a in r]
    C.sheet(flat, 4).save(os.path.join(out, 'people_1x.png'))
    C.sheet(flat, 4, scale=4).save(os.path.join(out, 'people_4x.png'))
    C.sheet([C.grey(a) for a in flat], 4, scale=3).save(os.path.join(out, 'people_grey_3x.png'))
    C.sheet([C.night(a) for a in flat], 4, scale=3).save(os.path.join(out, 'people_night_3x.png'))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(0 if check() else 1)
    elif cmd == 'measure':
        measure()
    elif cmd == 'judge':
        import people_judge
        people_judge.main(sys.argv[2])
    else:
        {'view': view, 'write': write, 'install': install}[cmd](sys.argv[2])
