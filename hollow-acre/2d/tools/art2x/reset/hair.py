#!/usr/bin/env python3
"""hair.py: her hair items (hair_f.py) worn on her locked idle frame 0, their checks and the critic folder (P1 B6).

    python3 -I hair.py check                 the bald heads and every hair item (below); exit 1 on a problem
    python3 -I hair.py judge <folder>        the critic folder: 1x and 4x sheets (rows: the items, the bald head and her
                                             locked bob; columns S E N W), each item beside today's same item worn at
                                             rest, grey and night views. Write it to judge/ (gitignored) or the scratchpad
    python3 -I hair.py view <outdir> [ids]   working views (1x, 4x, grey, night) of the given items
    python3 -I hair.py b1 <folder> [b1fix]   the breadth round's critic folder (hair_judge.b1): hair_f.GROUP_B1 (b1fix: the
                                             three of GROUP_B1FIX after their fix pass), six styles
                                             S E N W, each beside TODAY's whole sprite, grey, night, five hair colours by
                                             day and by night, heads, and each style through the walk
    python3 -I hair.py blind <folder> <which> [key file]   a blind critic folder (hair_judge.blind): GROUP_<which>, ours and
                                             today's of each style as lettered pieces; the key outside the folder
    python3 -I hair.py motion [ids]          the motion check alone (below), on the given styles (default GROUP_B1)
    python3 -I hair.py drill <folder> [d3]   the hair drill's critic folder (hair_judge.drill): d3 (the default) short_dG,
                                             short_dH, S and N, with d2's short_dE as context; d2 short_dE, short_dF with
                                             d1's short_dA as context (d2 and d3: the night view on the game's soil); d1
                                             short_dA, short_dB, short_dC with round 2's short as context

The checks:
  - the bald head keeps every pixel of her head part that is not her bob (the face, the eyes, the neck): 0 px changed;
  - the bald head under her bob's hair (sheet.key_drawing, as the sheet writer splits it) gives her head part again: 0 px,
    at every head key her body has (so the bald base can lie under her locked bob in every clip);
  - each hair item: only the hair letters A-F and the outline o; no soft alpha (letters only); nothing outside her head
    part's box (a drill item in hair_f.RISE_OF may stand that many rows over its top: drill d3's taller short_dH); no
    fill pixel open to the outside (the outline only on the silhouette), checked on the composed head,
    except the selective outline (round 2): the hair's deep step B may stand for the outline on a lit edge, a pixel open
    only upward or leftward (the light is top left in every facing); open downward or rightward (the shadow side, the
    base) it must be the outline o;
  - each hair item on the bald head: no gap (a transparent pixel inside the item's silhouette over the head) and no
    doubled outline (an outline pixel of the item beside an outline pixel of the bald head with no fill between them
    along the item's edge: two dark rows), and the item never covers her eyes (w g i j) or her mouth (p);
  - her idle frame 0 in each facing, worn with each item, passes core.lint (no fill open to the outside).
  - motion (the breadth rounds' styles, hair_f.GROUP_B1 and EXTRA_B1): a style is drawn once per head key and placed by
    the head's table (sheet.head_table), so each is worn through EVERY frame the sample has (idle, walk, run, thrust, slash,
    hurt, sit: the bald head and the style in place of her head part, moved by that frame's offset; the rest keys' drawings
    at every key) and compared with the same frame under her locked bob: no hole (an empty pixel enclosed by the figure) that
    the locked frame has not, no fill pixel open to the outside, the head still joined to the body, and nothing off the frame;
  - a style bigger than her head part's box keeps to the family's box (hair_f.BOX_OF).
The drill items (hair_f.FACINGS_OF) are checked in their own facings only, and an item with its own outline letter
(hair_f.OUTLINE_OF: the drill's short_dC to short_dH and, from round 3, the four round items outline their silhouette
in the hair's darkest step A, as Sun Haven outlines a hair in its own dark; the coordinator's ruling for every hair
from d2 on) may put that letter anywhere on its silhouette, as 'o'.
Nothing is drawn here: every pixel is one typed in hair_f.py or grids_f.py.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import sample as SM
import sheet as SH
import grids_f as F
import hair_f as HF

B = 'f'
FACINGS = 'SENW'
HAIR_LETTERS = set('ABCDEF')
FACE_LETTERS = set('wgijp')
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TODAY = os.path.join(ROOT, 'spr', 'lpc', 'pl')
TODAY_ROW = {'N': 8, 'W': 9, 'S': 10, 'E': 11}       # today's idle rows (spr/lpc/farmer.json), frame 0
BG = (58, 56, 62, 255)


# ---- her head key at rest, split as the sheet writer splits it (sheet.key_drawing): her bob is the hair layer
def head_split(f, key=None):
    """(letters, layer per pixel) of her head part for a head key (default: the facing at rest), in frame space"""
    parts = SH.head_key_parts(B)[key or f]
    rows, x0, y0 = parts['head']
    ch, own = SH.compose_owned([(rows, x0, y0)])
    return ch, SH.assign(ch, own, B, {0: None}), (x0, y0, len(rows[0]), len(rows))


def head_box(f):
    x0, y0, rows = getattr(F, 'HEAD_' + f)
    rows = C.part(rows)
    return x0, y0, len(rows[0]), len(rows)


def bald(f, key=None):
    """her bald head facing f; at a head key whose face is not the rest key's (hair_f.BALD_KEY: E_up), that key's own"""
    x0, y0, rows = getattr(HF, 'BALD_KEY', {}).get(key) or HF.BALD[f]
    return C.part(rows), x0, y0


def bob(f, key=None):
    """her locked bob's hair at a head key, as a part (rows, x0, y0) in her head part's box"""
    ch, lay, (x0, y0, w, h) = head_split(f, key)
    rows = [''.join(ch[y, x] if lay[y, x] == 'hair' else '.' for x in range(x0, x0 + w)) for y in range(y0, y0 + h)]
    return rows, x0, y0


def item(hid, f):
    """a hair item's part at facing f (rest): 'bob' is her locked bob, 'bald' none"""
    if hid == 'bald':
        return None
    if hid == 'bob':
        return bob(f)
    x0, y0, rows = HF.HAIR[hid][f]
    return C.part(rows), x0, y0


def brows(f):
    """her brows facing f (hair_f.BROWS: hair-letter pixels her bob's layer carries, facing S only), or None"""
    g = getattr(HF, 'BROWS', {}).get(f)
    return (C.part(g[2]), g[0], g[1]) if g else None


def under_skin(hid, f, key=None):
    """the skin part a style lays over what her bob shaded (hair_f.UNDER_SKIN, for the styles and facings of RELIT_FOR;
    a head key with rows of its own has its own), or None"""
    if f not in getattr(HF, 'RELIT_FOR', {}).get(hid, ''):
        return None
    g = HF.UNDER_SKIN.get(key) or HF.UNDER_SKIN.get(f)
    return (C.part(g[2]), g[0], g[1]) if g else None


def hairline(hid, f):
    """the row of shade on her skin under a style's hairline (hair_f.HAIRLINE), or None"""
    g = getattr(HF, 'HAIRLINE', {}).get(hid, {}).get(f)
    return (C.part(g[2]), g[0], g[1]) if g else None


def head_layers(hid, f, key=None):
    """the head as worn: the bald head, her brows (under every style but her bob, whose own drawing has them), the skin
    part of a style that bares what her bob shaded, then the item over it (Z base 10 < hair 65)"""
    out = [bald(f, key)]
    it = item(hid, f)
    if it and hid != 'bob' and brows(f):
        out.append(brows(f))
    if it and under_skin(hid, f, key):
        out.append(under_skin(hid, f, key))
    if it and hairline(hid, f):
        out.append(hairline(hid, f))
    return out + ([it] if it else [])


def frame(hid, f):
    """her idle frame 0 facing f (her locked parts, sample.idle_rest) with her head part replaced by the bald head and
    the item. With 'bob' it is her locked idle frame 0 again (check)"""
    L = SM.idle_rest(B, f)
    head = C.part(getattr(F, 'HEAD_' + f)[2])
    i = [k for k, l in enumerate(L) if l[0] == head]
    assert len(i) == 1, (f, i)
    return L[:i[0]] + head_layers(hid, f) + L[i[0] + 1:]


def rgba(chars):
    return C.render(chars, C.PAL[B])


def today_frame(hid, f):
    """today's same item worn at rest (the shipped 1x sheets, read only): pl_base under pl_hair_<id>, idle frame 0;
    'bald' is the base alone; 'bob' today's bob"""
    r = TODAY_ROW[f]
    base = Image.open(os.path.join(TODAY, 'pl_base.png')).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64))
    if hid != 'bald':
        mid = getattr(HF, 'MAKER_ID', {}).get(hid, hid)                    # the style's id in the maker
        hair = Image.open(os.path.join(TODAY, 'pl_hair_%s.png' % mid)).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64))
        base.alpha_composite(hair)
    return np.array(base)


# ---- checks
def ids():
    """the items drawn in all four facings (the parked round 3 four, then the breadth rounds' styles); the drill items are
    drill_ids()"""
    return [h for h in getattr(HF, 'HAIR', {}) if h not in getattr(HF, 'FACINGS_OF', {})]


def round_ids():
    """the parked round 3 items (hair_judge.main's rows): the four that are not a breadth round's"""
    b = set(group_ids())
    return [h for h in ids() if h not in b]


def drill_ids():
    return [h for h in getattr(HF, 'HAIR', {}) if h in getattr(HF, 'FACINGS_OF', {})]


def facings_of(hid):
    return getattr(HF, 'FACINGS_OF', {}).get(hid, FACINGS)


def outline_of(hid):
    return getattr(HF, 'OUTLINE_OF', {}).get(hid, 'o')


def check_bald():
    bad = 0
    for f in FACINGS:
        rows, x0, y0 = bald(f)
        if (x0, y0, len(rows[0]), len(rows)) != head_box(f):
            print('bald', f, 'box', (x0, y0, len(rows[0]), len(rows)), 'is not her head part\'s', head_box(f))
            bad += 1
            continue
        b = C.compose([(rows, x0, y0)])
        if set(np.unique(b)) - set('.o1234') - FACE_LETTERS - set('b'):
            print('bald', f, 'letters outside the base', set(np.unique(b)) - set('.o1234wgijpb'))
            bad += 1
        # every key of her body at this facing (rest, lag, the breath's, the flung-up tips): the face kept, and bald +
        # the bob's hair == the head part. A key whose face differs from the rest key's (grids_f.HEM_E_UP's row y30 is
        # typed 1 px left of HEAD_E's) has a bald head of its own (hair_f.BALD_KEY), so every key passes
        keys = [k for k in SH.head_key_parts(B) if k.split('_')[0] == f]
        ok = []
        for key in keys:
            ch, lay, _ = head_split(f, key)
            base = lay == 'base'
            b = C.compose([bald(f, key)])              # the key's own bald head where it has one (E_up)
            moved = int((b[base] != ch[base]).sum())
            comp = b.copy()
            comp[lay == 'hair'] = ch[lay == 'hair']
            diff = int((comp != ch).sum())
            if moved or diff:
                print('bald %s under key %s: %d of its face pixels differ from the rest key\'s, bald + bob against the '
                      'head part %d px%s' % (f, key, moved, diff, '' if key != f else ' (FAIL)'))
                bad += key == f
            else:
                ok.append(key)
        print('bald %s: her face kept, bald + bob = her head part, 0 px, at %d of %d keys (%s)'
              % (f, len(ok), len(keys), ' '.join(ok)))
    return bad


def check_item(hid):
    bad = 0
    ol = outline_of(hid)
    for f in facings_of(hid):
        it = item(hid, f) if f in HF.HAIR.get(hid, {}) or hid in ('bob', 'bald') else None
        if it is None:
            print(hid, f, 'not drawn')
            bad += 1
            continue
        rows, x0, y0 = it
        bx, by, bw, bh = head_box(f)
        big = getattr(HF, 'BOX_OF', {}).get(hid)
        if big:
            bx, by, bw, bh = big[0], big[1], big[2] - big[0] + 1, big[3] - big[1] + 1
        rise = getattr(HF, 'RISE_OF', {}).get(hid, 0)
        ys_, xs_ = np.nonzero(C.compose([(rows, x0, y0)]) != '.')
        if not len(xs_):                                  # (bald from behind: no hair and no brows)
            continue
        px = (int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max()))       # the drawn pixels' own extent
        if px[0] < bx or px[1] < by - rise or px[2] >= bx + bw or px[3] >= by + bh:
            print(hid, f, 'outside her head part\'s box', px, (bx, by, bw, bh),
                  'rising %d' % rise if rise else '')
            bad += 1
        own = C.compose([(rows, x0, y0)])
        letters = set(np.unique(own)) - {'.'}
        if letters - HAIR_LETTERS - {'o'}:
            print(hid, f, 'letters that are not the hair\'s or the outline', sorted(letters - HAIR_LETTERS - {'o'}))
            bad += 1
        head = C.compose(head_layers(hid, f))
        bl = C.compose([bald(f)])
        m = own != '.'
        # the outline only on the silhouette of the head as worn; round 2's selective outline: the hair's deep step B may
        # stand for the outline on a LIT edge (open only upward or leftward, the light being top left in every facing),
        # never on the shadow side or the base (open rightward or downward: the full outline there)
        pr = [p for p in C.lint(head, edge_ok={'o', ol}) if m[p[2], p[1]] and not lit_deep(head, p[1], p[2])]
        if pr:
            print(hid, f, 'fill open to the outside', [(x, y, c) for _, x, y, c in pr][:12])
            bad += 1
        # never over her eyes or her mouth
        cov = [(x, y) for y, x in zip(*np.nonzero(m)) if bl[y, x] in FACE_LETTERS]
        if cov:
            print(hid, f, 'covers her eyes or mouth at', cov[:8])
            bad += 1
        # gaps: an empty pixel with the item on both sides of it in a row or a column, over the head's silhouette
        gaps = []
        for y in range(head.shape[0]):
            for x in range(head.shape[1]):
                if head[y, x] != '.':
                    continue
                row = m[y, :x].any() and m[y, x + 1:].any()
                col = m[:y, x].any() and m[y + 1:, x].any()
                near = any(0 <= y + dy < head.shape[0] and 0 <= x + dx < head.shape[1] and m[y + dy, x + dx]
                           for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)))
                if near and row and col:
                    gaps.append((x, y))
        if gaps:
            print(hid, f, 'gaps (empty pixels inside the item)', gaps[:8])
            bad += 1
        # doubled outline: an outline pixel of the item and an outline pixel of the bald head that shows beside it, on
        # the silhouette (both open to the outside): two dark pixels side by side round the edge
        dbl = []
        for y, x in zip(*np.nonzero((own == 'o') | (own == ol))):
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < head.shape[0] and 0 <= xx < head.shape[1] and own[yy, xx] == '.' and bl[yy, xx] == 'o' \
                        and doubled(head, own, bl, (x, y, xx, yy)):
                    dbl.append((x, y, xx, yy))
        if dbl:
            print(hid, f, 'doubled outline', dbl[:8])
            bad += 1
        fr = C.compose(frame(hid, f))
        pr = C.lint(fr)
        if pr:
            print(hid, f, 'idle frame 0: fill open to the outside', [(x, y, c) for _, x, y, c in pr][:12])
            bad += 1
    if not bad:
        rise = getattr(HF, 'RISE_OF', {}).get(hid, 0)
        print('%s: %s in her head box%s, hair letters and the outline only%s, no gap, no doubled outline, clear of the '
              'eyes and mouth, idle frame 0 lint clean' % (hid, ' '.join(facings_of(hid)),
                                                           ' (standing %d rows over its top, the drill\'s rise)' % rise
                                                           if rise else '',
                                                           '' if ol == 'o' else ' (its own outline %s)' % ol))
    return bad


def lit_deep(head, x, y):
    """a silhouette pixel in the hair's deep step B that is open to the outside only upward or leftward (a lit edge, the
    light top left): round 2's selective outline. Open downward or rightward it is the shadow side or the base, which keep
    the full outline"""
    if head[y, x] != 'B':
        return False
    H_, W_ = head.shape

    def open_(dy, dx):
        yy, xx = y + dy, x + dx
        return not (0 <= yy < H_ and 0 <= xx < W_) or head[yy, xx] == '.'
    return (open_(-1, 0) or open_(0, -1)) and not open_(1, 0) and not open_(0, 1)


def doubled(head, own, bl, d):
    """an item outline pixel (x, y) beside a bald outline pixel (xx, yy) that shows: two dark pixels side by side along the
    silhouette are one edge; a doubled line is an outline lying INSIDE the silhouette right behind the other (one of the
    two not open to the outside), a 2 px dark border"""
    x, y, xx, yy = d
    H, W = head.shape

    def open_(py, px):
        return any(not (0 <= py + a < H and 0 <= px + c < W) or head[py + a, px + c] == '.'
                   for a in (-1, 0, 1) for c in (-1, 0, 1))
    return not (open_(y, x) and open_(yy, xx))


# ---- recolour: the game maps a hair sheet's keys A-F (steps 0-5) onto the look's hair colour through v2's hair ramp
# (wardrobe378.js hairV2; its Python twin hd_index.ramp2), the outline o never; at her first pick the art is as drawn
HAIR_COLOURS = (('black', '#14100e'), ('blonde', '#d8c27a'), ('red', '#8a2e1a'), ('grey', '#9a9aa0'), ('dyed blue', '#3a4a6a'))


def dyed_pal(hexcol):
    """her palette with the hair letters A-F in the game's ramp for that hair colour"""
    sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..')))
    import hd_index as HD
    P = dict(C.PAL[B])
    if hexcol.lower() != P['D'].lower():
        R = HD.ramp2(C.hexrgb(hexcol), 'hair')
        # (as sh1.js shMaps: a key's step st goes to R[max(1, min(5, st))], so the tuck step A (0) is the deep step, as B)
        for st, k in enumerate('ABCDEF'):
            P[k] = '#%02x%02x%02x' % tuple(int(v) for v in R[max(1, st)])
    return P


def frame_dyed(hid, f, hexcol):
    """her idle frame 0 wearing the item in another hair colour: the item's pixels and her brows (in the style's own sheet,
    keyed as hair) take the dyed ramp, as in the game"""
    fr = C.compose(frame(hid, f))
    a = rgba(fr)
    it = item(hid, f)
    if it is not None:
        own = C.compose(([brows(f)] if hid != 'bob' and brows(f) else []) + [it])
        d = C.render(fr, dyed_pal(hexcol))
        m = own != '.'
        a[m] = d[m]
    return a


def motion_frames(hid):
    """name -> (letters under the style, letters under her locked bob, facing): every frame the sample has, the head part
    replaced by the bald head and the style at the frame's own offset (sheet.head_table)"""
    frames = SM.frames(B)
    table = SH.head_table(B)
    parts = SH.head_key_parts(B)
    out = {}
    for name, layers in frames.items():
        key, dx, dy = table[name]
        f = key.split('_')[0]
        rows = parts[key]['head'][0]
        i = [k for k, l in enumerate(layers) if l[0] == rows]
        assert len(i) == 1, (name, key, i)
        hl = head_layers(hid, f, key)                    # the key's own bald head and skin part where it has them (E_up)
        worn = [(r, x0 + dx, y0 + dy) for r, x0, y0 in hl]
        out[name] = (C.compose(layers[:i[0]] + worn + layers[i[0] + 1:]), C.compose(layers), f, (dx, dy))
    return out


def holes(ch):
    """the empty pixels the figure encloses (not reached from the frame's border through empty pixels, 4-neighbour)"""
    h, w = ch.shape
    em = ch == '.'
    seen = np.zeros_like(em)
    st = [(y, x) for y in range(h) for x in (0, w - 1) if em[y, x]] + [(y, x) for x in range(w) for y in (0, h - 1) if em[y, x]]
    for p in st:
        seen[p] = True
    while st:
        y, x = st.pop()
        for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= yy < h and 0 <= xx < w and em[yy, xx] and not seen[yy, xx]:
                seen[yy, xx] = True
                st.append((yy, xx))
    return em & ~seen


def check_motion(hid, verbose=False):
    """a style through every frame. Fails on: a hole the style makes standing still (idle: an enclosed empty pixel 4-next to
    the style that the locked frame has not; a hem notch, up to 3 px between two tips right over her body, is allowed: the breath lowers her shoulders a row under it), any of
    the style's fill open to the outside, the head not joined to the body, the style off the frame. Counted, not failed:
    the pockets of air under her jaw and beside her neck that a moving frame closes (her bob covered them), and fill pixels
    of her BODY that her bob used to cover (her raised hands over a lower crown): those are the body's to outline before
    any style but her bob is installed."""
    bad = 0
    n = 0
    worst, pockets, bare, notches = [], 0, {}, 0
    for name, (ch, lock, f, (dx, dy)) in sorted(motion_frames(hid).items()):
        n += 1
        x0, y0, rows = HF.HAIR[hid][f]
        if y0 + dy < 0 or x0 + dx < 0 or x0 + dx + len(C.part(rows)[0]) > C.FW:
            worst.append((name, 'the style leaves the frame', []))
        it = C.compose([(C.part(rows), x0 + dx, y0 + dy)]) != '.'
        hd = C.compose([(r, a + dx, b + dy) for r, a, b in head_layers(hid, f)]) != '.'
        new = holes(ch) & ~holes(lock)
        near = np.zeros_like(it)
        near[1:, :] |= it[:-1, :]; near[:-1, :] |= it[1:, :]; near[:, 1:] |= it[:, :-1]; near[:, :-1] |= it[:, 1:]
        # the new holes, one connected pocket at a time
        todo = {(int(y), int(x)) for y, x in np.argwhere(new)}
        while todo:
            comp, st = [], [todo.pop()]
            while st:
                y, x = st.pop()
                comp.append((y, x))
                for q in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if q in todo:
                        todo.discard(q); st.append(q)
            if not any(near[y, x] for y, x in comp) or not name.startswith('idle_'):
                pockets += 1                      # a pocket of air under her jaw or beside her neck that a moving frame's
                                                  # shoulders, arm or the style's ends close: counted, not failed
            elif len(comp) <= 3 and any(it[y, x - 1] and it[y, x + 1] for y, x in comp if 0 < x < C.FW - 1) and \
                    any(ch[y + 1, x] != '.' and not it[y + 1, x] for y, x in comp):
                notches += 1                      # a hem notch between two tips, over her body
            else:
                worst.append((name, 'a hole beside the style', [(x, y) for y, x in comp][:6]))
        base = {(a, b, d) for _, a, b, d in C.lint(lock)}
        for _, x, y, c in C.lint(ch):
            if (x, y, c) not in base:
                if it[y, x]:
                    worst.append((name, 'the style\'s fill open to the outside', [(x, y, c)]))
                else:
                    bare.setdefault(name.rsplit('_', 1)[0], set()).add(name)
        body = (ch != '.') & ~hd
        j = (hd[1:, :] & body[:-1, :]).any() or (hd[:-1, :] & body[1:, :]).any() or (hd[:, 1:] & body[:, :-1]).any() or \
            (hd[:, :-1] & body[:, 1:]).any()
        if not j:
            worst.append((name, 'the head is not joined to the body', []))
    for w in worst:
        print(hid, *w)
    bad += len(worst)
    if not bad:
        print('%s: worn through %d frames (idle, walk, run, thrust, slash, hurt, sit) by the head table: no hole beside the '
              'style, none of its fill open to the outside, the head joined to the body, inside the frame%s%s%s'
              % (hid, n, '; %d hem notches over her body' % notches if notches else '',
                 '; %d pockets of air under her jaw or beside her neck in moving frames' % pockets if pockets else '',
                 '; her body\'s fill her bob covered, bare in %s' % ', '.join('%s (%d)' % (k, len(v)) for k, v in sorted(bare.items()))
                 if bare else ''))
    return bad


def group_ids(which='b1', extra=True):
    g = list(getattr(HF, 'GROUP_' + which.upper(), ()))
    return g + (list(getattr(HF, 'EXTRA_' + which.upper(), ())) if extra else [])


# ---- locks: a style that has passed, one picture a facing: the skin part, the row of shade and the hair as head_layers lays
# them, without the bald head and her brows (those are the body's). locked/hair_<maker id>_r<n>/hair_<maker id>_<F>.png
HAIR_LOCKS = {'hair_curly_r2': 'curly', 'hair_ponytail_r2': 'ponytail', 'hair_buzz_r1': 'buzz_b1', 'hair_afro_r1': 'afro',
              'hair_long_r1': 'long', 'hair_wavy_r1': 'wavy', 'hair_lob_r1': 'lob', 'hair_sidepart_r1': 'sidepart', 'hair_bun_r1': 'bun',
              'hair_braids_r1': 'braids', 'hair_swoop_r1': 'swoop', 'hair_bangs_r1': 'bangs', 'hair_pigtails_r1': 'pigtails'}


def lock_rgba(hid, f):
    ch = np.full((C.FH, C.FW), '.', dtype='<U1')
    for p in (under_skin(hid, f), hairline(hid, f), item(hid, f)):
        if p:
            for j, r in enumerate(p[0]):
                for i, c in enumerate(r):
                    if c != '.':
                        ch[p[2] + j, p[1] + i] = c
    return rgba(ch)


def write_lock(hid, rnd):
    """locked/hair_<maker id>_r<round>/ from the drawing as it is now; never over an existing lock"""
    g = HF.MAKER_ID.get(hid, hid)
    d = os.path.join(HERE, 'locked', 'hair_%s_r%d' % (g, rnd))
    if os.path.exists(d):
        raise SystemExit('%s exists: a lock is never written over' % d)
    os.makedirs(d)
    for f in FACINGS:
        Image.fromarray(lock_rgba(hid, f).astype('uint8'), 'RGBA').save(os.path.join(d, 'hair_%s_%s.png' % (g, f)))
    print('wrote', d)


def check_locks():
    bad = 0
    for folder, hid in sorted(HAIR_LOCKS.items()):
        g = HF.MAKER_ID.get(hid, hid)
        for f in FACINGS:
            t = np.array(Image.open(os.path.join(HERE, 'locked', folder, 'hair_%s_%s.png' % (g, f))).convert('RGBA'))
            n = int((lock_rgba(hid, f) != t).any(-1).sum())
            print('%s %s lock %s: %d px different%s' % (hid, f, folder, n, '  FAIL' if n else ''))
            bad += n > 0
    return bad


def check():
    bad = check_bald() + check_locks()
    # her locked bob through the same composition is her locked idle frame 0
    for f in FACINGS:
        a = rgba(C.compose(frame('bob', f)))
        t = rgba(C.compose(SM.idle_rest(B, f)))
        n = int((a != t).any(-1).sum())
        print('bob %s: bald + her bob on her idle frame 0 against her locked idle frame 0: %d px different' % (f, n))
        bad += n > 0
    for hid in ids() + drill_ids():
        bad += check_item(hid)
    for hid in group_ids():
        bad += check_motion(hid)
    return bad


# ---- views
def label_sheet(rows, labels, cols, scale, pad=4, tw=64):
    """rows of 48x64 RGBA arrays -> a labelled sheet on a transparent ground (the critic's comparisons are transparent)"""
    fh, fw = rows[0][0].shape[:2]
    W = tw + len(rows[0]) * (fw * scale + pad) + pad
    H = 14 + len(rows) * (fh * scale + pad) + pad
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    x = tw + pad
    for c in cols:
        d.text((x + 2, 2), c, fill=(236, 232, 222, 255))
        x += fw * scale + pad
    y = 14 + pad
    for r, lab in zip(rows, labels):
        d.text((2, y + 2), lab, fill=(236, 232, 222, 255))
        x = tw + pad
        for a in r:
            out.alpha_composite(Image.fromarray(a, 'RGBA').resize((fw * scale, fh * scale), Image.NEAREST), (x, y))
            x += fw * scale + pad
        y += fh * scale + pad
    return out


def view(outdir, hids):
    os.makedirs(outdir, exist_ok=True)
    rows = [[rgba(C.compose(frame(h, f))) for f in FACINGS] for h in hids]
    for nm, fn in (('', None), ('_grey', C.grey), ('_night', C.night)):
        rr = [[fn(a) if fn else a for a in r] for r in rows]
        for s in (1, 4):
            label_sheet(rr, hids, list(FACINGS), s).save(os.path.join(outdir, 'view%s_%dx.png' % (nm, s)))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'view':
        view(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else ['bald', 'bob'] + ids())
    elif cmd == 'judge':
        import hair_judge
        hair_judge.main(sys.argv[2])
    elif cmd == 'b1':
        import hair_judge
        hair_judge.b1(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'b1')
    elif cmd == 'lock':
        write_lock(sys.argv[2], int(sys.argv[3]))
    elif cmd == 'blind':
        import hair_judge
        hair_judge.blind(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    elif cmd == 'motion':
        sys.exit(1 if sum(check_motion(h) for h in (sys.argv[2].split(',') if len(sys.argv) > 2 else group_ids())) else 0)
    elif cmd == 'drill':
        import hair_judge
        hair_judge.drill(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'd3')
