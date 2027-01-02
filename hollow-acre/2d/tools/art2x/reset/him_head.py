#!/usr/bin/env python3
"""him_head.py: the hats and the jewellery on the MALE PLAYER's head. His skull, his eyes and his ears stand on the rows and
columns of hers (him_f.HEAD beside her bald head), so every piece is her drawing (hats' locks, acc_f.ACC); what his head wants
otherwise is typed here:
  HOOPS   a ring under each of his own ears, for his cuts show them (hers hang at her jaw, over her bob); from behind as
          well, under the hair, so the long cut hides them
  CAPS    facing W one px more outline, where the bill meets his brow
  BOW     two px further in and one lower facing S and from behind, one lower side on: his cuts lie closer than her bob

    python3 -I him_head.py check             each piece on each of his cuts and his bald head, four facings: no gap, no fill
                                             open to the outside, no doubled outline, the moonlit gaps; exit 1 on a problem
    python3 -I him_head.py view <png> <ids,|all> <cuts,> [scale]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import hats as HA, hats_install as HI, acc as A, acc_f as AF
import him as M, him_f as HM, hair_m as HR

HM.HAIR.update({k: v for k, v in HR.HAIR.items() if k not in HM.HAIR})
CUTS = ('tousled', 'crop', 'short', 'long')
HATS = tuple(HI.LOCK)
ACCS = tuple(AF.ACC)


def moved(g, dx, dy):
    return (g[0] + dx, g[1] + dy, g[2])


RINGS = """
..ooo................ooo..
.oPSOo..............oPSOo.
oPo.oOo............oPo.oOo
oP...Oo............oP...Oo
oO...Lo............oO...Lo
.oOLLo..............oOLLo.
..ooo................ooo..
"""
RINGS_N = """
..ooo..........ooo..
.oSPPo........oSPPo.
oP...Oo......oP...Oo
oP...Oo......oP...Oo
oO...Lo......oO...Lo
.oOLLo........oOLLo.
..ooo..........ooo..
"""
OVER = {'hoops': dict(AF.ACC['hoops'], S=(10, 31, RINGS)),
        'bow': dict(AF.ACC['bow'], S=moved(AF.ACC['bow']['S'], -2, 1), N=moved(AF.ACC['bow']['N'], 2, 1), W=moved(AF.ACC['bow']['W'], 0, 1))}
CLOSE = {('cap', 'W'): (16, 25), ('trucker', 'W'): (16, 25)}      # his brow stands one px behind hers there: the bill's outline runs on to it
UNDER = {'hoops': {'N': (14, 31, RINGS_N)}}


def grid(g):
    """a drawing (x0, y0, rows) as the letters of a whole frame"""
    k = np.full((C.FH, C.FW), '.', dtype='<U1')
    if g is None:
        return k
    x0, y0, t = g
    for j, r in enumerate(t.strip('\n').split('\n') if isinstance(t, str) else t):
        for i, c in enumerate(r):
            if c != '.' and 0 <= y0 + j < C.FH and 0 <= x0 + i < C.FW:
                k[y0 + j, x0 + i] = c
    return k


def worn(i, hair, f):
    """him standing in his plain clothes facing f, his cut (None: bald) and one piece -> (letters, who): who names each
    pixel's layer ('base', 'hair', 'item')"""
    ch, who = M.chars(f, hair=None)
    who = np.where(who != '', 'base', '').astype('<U4')
    hat = i in HATS
    over = HI.key_chars(i, f) if hat else grid(OVER.get(i, AF.ACC.get(i, {})).get(f)) if i else grid(None)
    if (i, f) in CLOSE:
        x, y = CLOSE[i, f]
        over = over.copy()
        over[y, x] = 'o'
    under = grid(UNDER.get(i, AF.ACC_U.get(i, {})).get(f)) if i and not hat else grid(None)
    m = under != '.'
    ch[m], who[m] = under[m], 'item'
    if hair:
        rows, x0, y0 = M.hair_part(f, hair)
        h = grid((x0, y0, rows))
        m = (h != '.') & (over != HA.CUT)
        ch[m], who[m] = h[m], 'hair'
    m = ~np.isin(over, ['.', HA.CUT, HA.SHADE])
    if i in AF.ATOP:
        m &= A.inside(ch != '.')
    ch[m], who[m] = over[m], 'item'
    if hat:
        step = HA.tables()[2]
        for y, x in zip(*np.nonzero(over == HA.SHADE)):
            ch[y, x] = step.get(ch[y, x], ch[y, x])
    return ch, who


def rgba(i, ch, who):
    b = np.asarray(C.render(np.where(who == 'item', '.', ch), HM.PAL)).astype(np.uint8).copy()
    if i:
        t = np.asarray(C.render(np.where(who == 'item', ch, '.'), HA.pal(i) if i in HATS else A.pal(i))).astype(np.uint8)
        b[t[..., 3] > 0] = t[t[..., 3] > 0]
    return b


def view(out, ids, cuts, s=2, box=(4, 1, 44, 46)):
    w, h = (box[2] - box[0]) * s, (box[3] - box[1]) * s
    o = Image.new('RGBA', (len(cuts) * (4 * w + 8), len(ids) * (h + 2)), (104, 112, 100, 255))
    for j, i in enumerate(ids):
        for k, hr in enumerate(cuts):
            for m, f in enumerate('SENW'):
                a = Image.fromarray(rgba(i, *worn(i, hr, f)))
                o.alpha_composite(a.crop(box).resize((w, h), 0), (k * (4 * w + 8) + m * w, j * (h + 2)))
    o.convert('RGB').save(out)
    print(out, o.size)


def near(m, r=2):
    o = np.zeros_like(m)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            o |= np.roll(np.roll(m, dy, 0), dx, 1)
    return o


def check():
    bad = 0
    for i in HATS + ACCS:
        for hr in CUTS + (None,):
            for f in 'SENW':
                ch, who = worn(i, hr, f)
                it, ink = who == 'item', ch != '.'
                if not it.any():
                    continue
                say = []
                pad = np.pad(ink, 1)
                fill = it & (ch != 'o')
                op = fill & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
                if op.any() and i not in AF.HOLES:
                    say.append('fill open to the outside %s' % [(int(x), int(y)) for y, x in zip(*np.nonzero(op))][:6])
                hole = ~ink & ((pad[:-2, 1:-1] & pad[2:, 1:-1]) & (pad[1:-1, :-2] & pad[1:-1, 2:]))
                hole &= near(it, 1)
                if hole.any() and i not in AF.HOLES:
                    say.append('a hole %s' % [(int(x), int(y)) for y, x in zip(*np.nonzero(hole))][:6])
                lone = [(int(x), int(y)) for y, x in zip(*np.nonzero(who == 'hair')) if i in HATS and it[y + 1:, x].any()
                        and not (it[y, :x].any() and it[y, x + 1:].any())]
                if lone:
                    say.append('hair over the brim %s' % lone[:6])
                n = HA.luma(C.night(rgba(i, ch, who)))
                hair = (who == 'hair') & (ch != 'o')
                a = [abs(n[y, x] - n[y + dy, x + dx]) for y, x in zip(*np.nonzero(fill)) for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)) if hair[y + dy, x + dx]]
                if i in HATS and a and np.median(a) < 0.08:             # where its outline parts them the outline does the work
                    say.append('by night %.3f from his hair, %d px side by side' % (np.median(a), len(a)))
                if say:
                    bad += 1
                    print(i, hr or 'bald', f, '; '.join(say))
    print('him_head: %d pieces on %d cuts and bald, %s' % (len(HATS) + len(ACCS), len(CUTS), 'clean' if not bad else '%d PROBLEMS' % bad))
    return bad


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['check']:
        sys.exit(1 if check() else 0)
    if a[:1] == ['view']:
        view(a[1], HATS + ACCS if a[2] == 'all' else a[2].split(','), a[3].split(','), int(a[4]) if len(a) > 4 else 2)
    else:
        print(__doc__)
