#!/usr/bin/env python3
"""churchyard.py: the churchyard put together, ROUND 2 and its four fixes. One plan for the funeral scene and for the play after it, in paces from the middle of
the grave, so the two dress the same place.

  python3 churchyard.py show <dir> | check | export <dir>
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage as ndi
import yard as Q1
import yard2 as Q2
import yard3 as Q3
import yard4 as Q4
import yard_f as Y
import yard2_f as Z
import yard3_f as W
import yard4_f as X4
import churchyard_f as F

I, paste, field, M = Q2.I, Q2.paste, Q2.field, Y.M
VW, VH = 832, 660
GX, GY = 500, 420                                                   # the middle of the grave on this canvas
FEN, WAL = 570, 272                                                 # the foot rows of the iron fence and of the crows' wall
CHX, CHY = 14, 36                                                   # the church's canvas
GATE = 500                                                          # the middle of the gate
P32 = 32.0
GR, DR = W.GR, X4.DR
WETD = ['#4a3a35', '#64503f', '#80674e', '#96795a', '#a88c69']        # the path after rain
PATHS = [([(70, 402), (84, 452), (150, 494), (262, 512), (392, 516), (500, 522)], 17), ([(500, 660), (500, 590), (502, 540), (500, 470)], 21), ([(0, 644), (832, 640)], 24)]

# name, x, foot row, seed: what stands. Everything is placed by its foot
STONES = [('slab_c', 386, 318), ('cross_a', 436, 316), ('slab_a', 578, 312), ('block_b', 700, 312), ('wood_a', 750, 318), ('slab_b', 794, 316),
          ('block_a', 330, 462), ('wood_b', 392, 470), ('slab_a', 268, 456), ('cross_b', 644, 462), ('slab_c', 706, 462), ('block_a', 768, 456), ('wood_a', 682, 536), ('slab_b', 744, 530),
          ('slab_a', 330, 552), ('block_b', 240, 554), ('slab_c', 164, 550)]
AHEAD = ()                                                            # the two dug ahead of need lie 13 and 15 paces east, past the fence: not on this canvas
LAMPS = [(GATE - 74, 604), (GATE + 74, 604), (420, 398)]               # the church's own stands by the grave, so its light falls in
POOLS = ((206, 505, 31, 9, 1), (438, 528, 21, 7, 2), (506, 556, 15, 6, 3), (112, 476, 17, 6, 4), (640, 640, 38, 9, 5), (330, 647, 28, 8, 6), (570, 470, 17, 6, 7), (484, 624, 17, 6, 8))   # where rain stands
MK = {'slab_a': lambda: F.slab(0), 'slab_b': lambda: F.slab(1), 'slab_c': lambda: F.slab(2), 'block_a': lambda: F.block(0, 'tree'), 'block_b': lambda: F.block(1, 'urn'),
      'cross_a': lambda: F.cross(0), 'cross_b': lambda: F.cross(1), 'wood_a': lambda: F.wood(0), 'wood_b': lambda: F.wood(1)}
CROWS = [(362, 'side', 0), (396, 'half', 0), (424, 'us', 0), (444, 'half', 0), (536, 'half', 1), (556, 'hunch', 0), (580, 'mantle', 0), (664, 'us', 0), (690, 'half', 1), (716, 'back', 0), (774, 'side', 1)]   # on the wall's coping: how, turned to
                                                                     # the left. Most of them look at the grave
_C = {}


def piece(n, f=None):
    if n not in _C:
        _C[n] = (f or MK[n])()
    return _C[n]


def mirror(c):
    o = Y.Cv(c.w, c.h)
    o.a = c.a[:, ::-1].copy()
    return o


def rows(state='open', lit_=False, who=True):
    """(name, foot row, piece, canvas x, canvas y), in no order. state: down (the coffin on its ropes at the grave's mouth, the boards laid), open,
    filled"""
    A = [('church', CHY + F.CHF, piece('church' + '_lit' * lit_, lambda: F.church(lit_, NIGHTW)), CHX, CHY)]
    for i in range(9):
        k = 'dacbdaeca'[i]
        A.append(('wall', WAL, piece('wall_' + k, lambda k=k: F.wall(k)), 268 + i * 64, WAL - 43))
    A.append(('tree', 246, piece('tree', F.hilltree), 618 - 84, 246 - 164))
    for (x, y, p, f) in F.PERCH:
        q, g = piece('crow_%s%d' % (p, f), lambda: F.crow(p, f))
        A.append(('crow', 246, q, 618 - 84 + x - g[0], 246 - 164 + y - g[1]))
    for (x, p, f) in CROWS:
        q, g = piece('crow_%s%d' % (p, f), lambda: F.crow(p, f))
        A.append(('crow', WAL + 1, q, x - g[0], WAL - 30 - g[1]))
    for (n, x, y) in STONES:
        A.append((n, y, piece(n), x - F.SW // 2, y - F.SFOOT))
    # the front: iron on its foot, two piers, the leaves pushed back
    L, R = GATE - 42, GATE + 42
    for i in range(8):
        k = 'abacabca'[i]
        A.append(('iron', FEN, piece('iron_' + k, lambda k=k: F.iron(k)), L - 14 - 64 * (i + 1) - 5, FEN - F.BFOOT))
    for i in range(4):
        k = 'caba'[i]
        A.append(('iron', FEN, piece('iron_' + k, lambda k=k: F.iron(k)), R + 12 + 64 * i - 5, FEN - F.BFOOT))
    A.append(('iron', FEN, piece('iron_end', lambda: F.iron('end')), R + 12 + 256 - 5, FEN - F.BFOOT))
    for i in range(5):                                                                                   # going away, two paces a bay, up to the wall's foot
        k = 'ababa'[i]
        v = piece('ironv_' + k, lambda k=k: F.iron_away(k))
        if i == 4:
            v = piece('ironv_last', lambda: last(v))
        A.append(('iron_v', FEN - 4 - F.VBAY * i, v, R + 12 + 256 - 11, FEN - 4 - F.VBAY * i - 111))
    for x in (L, R):
        A.append(('pier', FEN + 2, piece('pier', F.pier), x - 14, FEN + 2 - F.GAF))
    g = piece('gate_open', lambda: F.leaf_gate(True))
    A.append(('arch', FEN + 1, piece('arch', F.arch_sign), GATE - 56, FEN + 2 - 112))
    A += [('gate', FEN - 1, g, L + 9, FEN - 1 - F.GAF), ('gate', FEN - 1, mirror(g), R - 9 - g.w, FEN - 1 - F.GAF)]
    lm = piece('lamp' + '_lit' * lit_, lambda: F.lamp(lit_))
    A += [('lamp', y, lm, x - F.LAMPX, y - F.LAMPF) for (x, y) in LAMPS]
    b = piece('bench', bench_)
    A.append(('bench', 446, b, 186 - b.w // 2, 446 - b.h + 1))
    if state != 'filled':
        A.append(('heap', 374, piece('heap', F.heap), 664 - 56, 374 - 68))
    if who:
        A.append(('her', 480, Q1.her(), 458 - 24, 480 - 61))
    return [(n, y, c if hasattr(c, 'a') else _cv(c), int(x), int(yy)) for (n, y, c, x, yy) in A]


def last(v):
    """the last bay stops at the wall: 38 px of it"""
    c = Y.Cv(v.w, v.h)
    c.a = v.a.copy()
    c.a[:111 - 74] = 0
    c.a[:111 - 38, :7] = 0
    c.a[:111 - 38, 16:] = 0
    return c


BENCH = os.path.join(HERE, '..', '..', '..', 'spr', 'lpc', 'obj', 'parkbench.png')                            # the game's own bench stays: ours didn't beat it


def bench_():
    a = np.asarray(Image.open(BENCH).convert('RGBA'))
    b = np.nonzero(a[..., 3] > 0)
    return _cv(a[b[0].min():b[0].max() + 1, b[1].min():b[1].max() + 1])


def _cv(a):
    a = np.asarray(a)
    c = Y.Cv(a.shape[1], a.shape[0])
    c.a = a.copy()
    return c


def flat(im, state):
    """what lies on the ground: the grave"""
    for q, (x, y) in enumerate(AHEAD):
        paste(im, I(piece('ahead_%d' % q, lambda: F.ahead(q))), x - 46, y - 42)
    if state == 'filled':
        paste(im, I(piece('filled', F.filled)), GX - 62, GY - 64)
        return
    paste(im, I(piece('pit', F.pit)), GX - 62, GY - 64)


def grave_top(im, state, wet=False):
    """over the grave: the coffin going down, the boards the bearers stand on. The ropes go last of all (ropes): the bearers hold them"""
    if state != 'down':
        return
    c = piece('coffin', F.coffin)
    t = Image.new('RGBA', (VW, VH))
    paste(t, I(wetted(c, 'coffin') if wet else c), GX - 20, GY - 31 + 2)
    a = np.asarray(t).copy()
    hole = np.zeros((VH, VW), bool)
    hole[GY - 38:GY + 38, GX - 25:GX + 25] = True
    a[~hole] = 0
    im.alpha_composite(Image.fromarray(a))
    b = piece('boards', F.boards_)
    paste(im, I(wetted(b, 'boards') if wet else b), GX - 62, GY - 64)


BEAR = (('hollis', 'E', -57, -40), ('man', 'E', -56, 6), ('hollis', 'W', 57, -40), ('man', 'W', 56, 6))        # finished people, there to hold the ropes: who, facing, their feet from the grave's middle
MEN = os.path.join(HERE, 'locked', 'people_m_r2')                                                           # the people's own artist keeps these; their first round stands in where the second isn't there yet
if not os.path.isdir(MEN):
    MEN = MEN[:-1] + '1'


def bearers():
    A = []
    for (n, d, x, y) in BEAR:
        f = os.path.join(MEN, n + '.png')
        a = np.asarray(Image.open(f).convert('RGBA'))[:, {'S': 0, 'E': 48, 'N': 96, 'W': 144}[d]:][:, :48].copy()
        c = Y.Cv(48, a.shape[0])
        c.a = a
        b = np.nonzero(c.m)
        A.append(('man', GY + y, c, GX + x - 24, GY + y - int(b[0].max())))
    return A


# ---------------------------------------------------------------- the ground
def path():
    """how much each pixel is walked on, 0 to 1: a footpath wears in the middle and frays out, and at its ends it gives up"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    v = np.zeros((VH, VW))
    for q, (pts, w) in enumerate(PATHS):
        d, t, _ = Q2.seg(pts, xs, ys)
        T = t.max()
        end = np.clip((T - t) / 60, 0, 1) if q == 1 else 1
        w = w * (1 + .30 * field(VW, VH, 90, 200 + q) * 2)
        v = np.maximum(v, np.clip(1.5 - d / w, 0, 1) * (.35 + .65 * end))
    g = np.hypot((xs - GX) / 92, (ys - GY - 6) / 84)                                                      # and round the grave, where the whole town stood
    v = np.maximum(v, np.clip(1.32 - g, 0, .66))
    b = np.hypot((xs - 186) / 42, (ys - 455) / 12)
    v = np.maximum(v, np.clip(1.3 - b, 0, .72))
    d, t, _ = Q2.seg(TRAIL, xs, ys)                                                                    # something goes through the wall's gap and back, often enough to flatten the grass
    return np.maximum(v, np.clip(1.35 - d / (6.5 + 3 * field(VW, VH, 26, 230)), 0, 1) * .46)


TRAIL = [(498, 262), (500, 292), (482, 322), (478, 350), (492, 376)]


WTR = ['#2f3542', '#4c5767', '#66768a', '#8b9aab', '#b7c4cd', '#e0e8e8']


def pool(a, px, py, rx, ry, sd):
    """rain standing where feet have been: the sky in it, pale at its far side and broken in level strokes, something dark upside down, and the rings of the
    last drops, each a lit line with a dark one inside it"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    n = np.random.default_rng(500 + sd)
    e = ((xs - px) / rx) ** 2 + ((ys - py) / ry) ** 2 + field(VW, VH, 15, 60 + sd) * 1.0
    k = e < 1.05
    k = ndi.binary_opening(k, np.ones((2, 4)))
    rim = ndi.binary_dilation(k, np.ones((3, 3))) & ~k
    a[rim & (ys <= py), :3] = Y.rgb(WETD[0])
    a[rim & (ys > py), :3] = Y.rgb(M(WETD[3], WETD[4], .5))                                              # its near bank is wet and looks at the sky
    a[k, :3] = Y.rgb(WTR[2])
    a[k & (ys < py - ry * .1), :3] = Y.rgb(WTR[3])
    a[k & ~np.roll(k, 2, 0), :3] = Y.rgb(WTR[1])
    a[k & ~np.roll(k, 1, 0), :3] = Y.rgb(WTR[0])
    for q in range(int(rx * .32)):                                                                     # level strokes: light on dark, dark on light
        x, y, L = int(px + n.uniform(-.8, .8) * rx), int(py + n.uniform(-.7, .9) * ry), int(n.integers(3, 8))
        c = Y.rgb(WTR[4] if q % 3 == 0 else WTR[2] if y < py else WTR[3])
        for X in range(x, x + L):
            if 0 <= y < VH and 0 <= X < VW and k[y, X] and k[max(0, y - 2), X]:
                a[y, X, :3] = c
    x0 = int(px + rx * .45)                                                                           # a stem of something, upside down and shaken apart
    for y in range(int(py - ry), int(py + ry) + 1):
        o = (0, 1, 1, 0, -1)[y % 5]
        for X in range(x0 + o, x0 + o + 3):
            if 0 <= y < VH and 0 <= X < VW and k[y, X] and y % 4:
                a[y, X, :3] = Y.rgb(WTR[1])
    for q, (fx, fy, R) in enumerate(((-.36, .1, 7.0), (.40, .1, 7.0))[:2 if rx > 20 else 1]):               # one ring to a drop, all one size, whole: a lit lip with the dark of its trough inside
        fx = 0 if rx <= 20 else fx
        cx, cy = px + fx * rx, py + fy * ry
        d = np.hypot(xs - cx, (ys - cy) * 2.2)
        a[k & (d < R - .8), :3] = Y.rgb(WTR[2])
        for (R0, c) in ((R, WTR[5]), (R - 1.6, WTR[1])):
            a[k & (np.abs(d - R0) < .75), :3] = Y.rgb(c)
        a[k & (np.abs(d - R) < .75) & (ys > cy + 1), :3] = Y.rgb(WTR[4])
        X, Y_ = int(cx), int(cy)
        if 0 < Y_ < VH and k[Y_, X]:
            a[Y_ - 3:Y_, X, :3] = Y.rgb(WTR[5])                                                  # the drop itself, thrown back up
            a[Y_, X - 1:X + 2, :3] = Y.rgb(WTR[4])
    return a


def ground(wet=True):
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    rng = np.random.default_rng(311)
    G = [Y.rgb(c) for c in GR]
    D = [Y.rgb(c) for c in (WETD if wet else DR)]
    a = np.zeros((VH, VW, 3), np.uint8)
    a[:] = G[2]
    # broad quiet patches, their edges broken pixel by pixel, never cut
    f = field(VW, VH, 110, 1) + .5 * field(VW, VH, 38, 2) + .35 * field(VW, VH, 7, 3) + .25 * field(VW, VH, 3, 4)
    a[f > .16] = Y.rgb(M(GR[2], '#94934f', .42))
    a[f < -.26] = Y.rgb(M(GR[2], GR[1], .32))
    w = path()
    rag = field(VW, VH, 17, 5) * .62 + field(VW, VH, 6, 6) * .36 + field(VW, VH, 3, 7) * .10
    m = ndi.binary_opening(w + rag > .56, np.ones((2, 2)))
    lab, n = ndi.label(m)
    sz = ndi.sum(m, lab, range(1, n + 1))
    m = m & ~np.isin(lab, 1 + np.nonzero(sz < 14)[0])
    worn = (w + rag * 1.15 > .34) & ~m                                                                  # half worn: grass thinned to its duller tone
    a[worn & (field(VW, VH, 3, 8) + .4 * field(VW, VH, 8, 9) > -.05)] = Y.rgb(M(GR[1], GR[2], .5))
    # blades lying every way: single strokes and small vees, more where it's thick
    st = [Y.rgb(c) for c in (M(GR[2], GR[3], .55), M(GR[2], GR[1], .5), M(GR[2], GR[1], .28), M(GR[2], GR[3], .3))]
    f1 = field(VW, VH, 46, 21) + .5 * field(VW, VH, 17, 22)
    for _ in range(15000):
        x, y = int(rng.integers(1, VW - 4)), int(rng.integers(6, VH))
        if m[y, x] or rng.random() > .10 + abs(f1[y, x]) * 1.5:
            continue
        c = st[0 if rng.random() < .5 else 3] if f1[y, x] > 0 else st[1 if rng.random() < .55 else 2]
        for dx in ((rng.uniform(-.9, .9),) if rng.random() < .7 else (-.6, .5)):
            for q in range(int(rng.integers(2, 5))):
                a[y - q, min(VW - 1, max(0, int(round(x + dx * q))))] = c
    # the dirt: three tones close together, turning into each other in strokes the way feet drag it, a dark lip under the grass, a lit one at its foot
    T = WETD if wet else DR
    v = w + field(VW, VH, 30, 31) * .42 + ndi.uniform_filter1d(field(VW, VH, 3, 32), 5, axis=1) * .55
    a[m] = D[2]
    a[m & (v > .97)] = Y.rgb(M(T[2], T[3], .62))
    a[m & (v < .66)] = Y.rgb(M(T[2], T[1], .55))
    up = m & ~np.roll(m, 1, 0)
    a[up] = D[1]
    a[np.roll(up, 1, 0) & m & (field(VW, VH, 5, 33) > 0)] = D[1]
    lo = m & ~np.roll(m, -1, 0) & (field(VW, VH, 11, 34) > .06)                                          # the near lip looks at the sky, but only where it runs level for a few px
    a[ndi.binary_opening(lo, np.ones((1, 4)))] = Y.rgb(M((WETD if wet else DR)[3], (WETD if wet else DR)[4], .6))
    ed = m & ~ndi.binary_erosion(m, iterations=2)                                                         # where grass meets dirt the blades hang over it, one by one: no cut edge
    ey, ex = np.nonzero(ed)
    for i in rng.permutation(len(ey))[:int(len(ey) * .30)]:
        x, y = int(ex[i]), int(ey[i])
        c = (G[1], G[2], G[2], Y.rgb(M(GR[2], GR[3], .5)))[int(rng.integers(0, 4))]
        dx = rng.uniform(-.7, .7)
        for q in range(int(rng.integers(3, 7))):
            X, Y_ = int(round(x + dx * q)), y + 1 - q
            if 0 <= X < VW and 0 <= Y_ < VH:
                a[Y_, X] = c
    boots = [(GX - 62, GY - 26), (GX - 58, GY + 8), (GX + 60, GY - 24), (GX + 62, GY + 10), (GX - 22, GY + 62), (GX - 8, GY + 70), (GX + 16, GY + 66), (GX + 30, GY + 58), (GX - 44, GY + 48), (GX + 48, GY + 44),
             (GX - 66, GY + 26), (GX + 70, GY - 6), (GX + 2, GY + 96), (GX - 10, GY + 112), (GX + 6, GY + 128), (182, 458), (196, 460), (168, 459)]
    for q, (x, y) in enumerate(boots):                                                                   # and where they stood: a sole and a heel, twice
        for (u, f) in ((-4, 0), (3, 2 - 3 * (q % 2))):
            for (j, wd) in ((0, 3), (1, 4), (2, 4), (3, 3), (5, 3), (6, 3)):
                for z in range(wd):
                    X, Y_ = x + u + z, y + f + j
                    if m[min(VH - 1, Y_), X]:
                        a[Y_, X] = Y.rgb(M(T[1], T[2], .15 if j not in (3, 6) else .5))
            X, Y_ = x + u, y + f + 7
            if m[min(VH - 1, Y_), X]:
                a[Y_, X:X + 3] = Y.rgb(M(T[3], T[4], .3))
    im = Image.fromarray(a).convert('RGBA')
    if wet:                                                                                            # rain standing where feet have been
        a = np.asarray(im).copy()
        for (px, py, rx, ry, sd) in POOLS:
            a = pool(a, px, py, rx, ry, sd)
        im = Image.fromarray(a)
    lay = []
    ey, ex = np.nonzero(m)
    for i in rng.permutation(len(ey))[:230]:                                                            # crumbs and small stones, in the dirt only
        x, y = int(ex[i]), int(ey[i])
        if x < VW - 5 and y < VH - 3 and m[y:y + 2, x:x + 3].all():
            if rng.random() < .16:
                lay.append((y, I(W.stone(int(rng.integers(2, 7)), int(rng.integers(0, 3)))), x - 4, y - 4))
            else:
                c = D[1] if rng.random() < .55 else D[4]
                for (u, q) in (((0, 0), (1, 0), (2, 1)), ((0, 0), (1, 0)), ((0, 1), (1, 0), (2, 0)))[int(rng.integers(0, 3))]:
                    im.putpixel((x + u, y + q), c + (255,))
    # clumps: thick against what nobody mows round, thin in the open, none in step with the next
    near = np.zeros((VH, VW))
    for (x0, y0, x1, y1, k, s) in ((346, 274, 800, 280, 1.0, 9), (346, 212, 832, 236, 1.0, 16), (0, 566, 440, 576, .9, 6), (556, 566, 812, 576, .9, 6), (800, 280, 818, 570, .9, 7), (106, 398, 350, 404, .8, 7)):
        near = np.maximum(near, k * np.exp(-(np.clip(np.maximum(x0 - xs, xs - x1), 0, None) ** 2 + np.clip(np.maximum(y0 - ys, ys - y1), 0, None) ** 2) / (2 * s * s)))
    for (_, x, y) in STONES:
        near = np.maximum(near, .8 * np.exp(-(((xs - x) / 22) ** 2 + ((ys - y - 1) / 6) ** 2)))
    thick = field(VW, VH, 84, 41) + .6 * field(VW, VH, 31, 42) + .3 * field(VW, VH, 11, 43)
    dens = np.clip((thick - .22) * 2.2, 0, 1) * (ys > 0) + near * (.55 + .9 * field(VW, VH, 22, 44))
    dens *= np.clip(1.15 - w * 1.9, 0, 1)
    inside = (np.abs(xs - GX) < 74) & (np.abs(ys - GY) < 74)
    solid = (xs > CHX + 8) & (xs < CHX + 336) & (ys > 200) & (ys < CHY + F.CHF - 2)
    dens[m | inside | solid] = 0
    pts = {}
    for _ in range(90000):
        x, y = rng.uniform(2, VW - 2), rng.uniform(4, VH + 8)
        yi, xi = min(VH - 1, int(y)), int(x)
        v = dens[yi, xi]
        if rng.random() > v * .62 + .0034 or m[yi, xi] or inside[yi, xi] or solid[yi, xi]:
            continue
        z = int(rng.choice([0, 1, 2, 3], p=[.12, .34, .34, .20])) if v > .6 else int(rng.choice([0, 1, 2], p=[.4, .42, .18])) if v > .25 else int(rng.choice([0, 1], p=[.65, .35]))
        dm = (4, 7, 10, 14)[z] * (rng.uniform(.75, 1.7) if v > .25 else 2.2)
        gx, gy = int(x // 26), int(y // 26)
        if any((x - p) ** 2 + ((y - q) * 1.2) ** 2 < ((dm + e) * .5) ** 2 for u in (-1, 0, 1) for j in (-1, 0, 1) for p, q, e in pts.get((gx + u, gy + j), ())):
            continue
        pts.setdefault((gx, gy), []).append((x, y, dm))
        lay.append((y, Q4.CL(z, int(rng.integers(0, 16)), bool(rng.random() < .10)), int(x) - 20, int(y) - 23))
    for (cx, cy, rx, ry, n) in ((640, 292, 90, 14, 30), (560, 470, 60, 30, 16), (200, 476, 80, 24, 14), (420, 600, 90, 24, 12), (700, 420, 60, 40, 12)):       # leaves blown in from the woods
        for _ in range(n):
            t, r = rng.uniform(0, 6.283), rng.uniform(0, 1) ** .7
            x, y = cx + np.cos(t) * r * rx, cy + np.sin(t) * r * ry
            if 0 <= x < VW - 6 and 0 <= y < VH - 5 and not inside[int(y), int(x)]:
                c = Y.Cv(7, 6)
                c.grid(0, 0, Y.LF[int(rng.integers(0, 5))], dict(zip('dcb', Q2.LEAF[int(rng.integers(0, 3))])))
                lay.append((y - 4, I(c), int(x), int(y)))
    for (_, t, x, y) in sorted(lay, key=lambda q: q[0]):
        paste(im, t, x, y)
    return im


_G = {}


def GROUND(wet):
    if wet not in _G:
        _G[wet] = ground(wet)
    return _G[wet].copy()


# ---------------------------------------------------------------- shadows and light
FEET = {'church': None, 'wall': 4, 'tree': 9, 'iron': 5, 'pier': 6, 'gate': 3, 'lamp': 5, 'bench': 9, 'heap': 12, 'her': 4, 'man': 4, 'crow': 0, 'iron_v': 6, 'arch': 0}


def shadows(k=1.0, soft=False, who=True, state='open', night=False):
    """one layer, so none adds up: each thing's foot drawn out to the right and a little down, its length by its height. Under a grey sky (soft)
    there is no sun: only the dark a thing stands in, two or three px of it"""
    lay = np.zeros((VH, VW), np.uint8)
    for (n, y, c, x, yy) in rows(state, who=who) + (bearers() if state == 'down' and who else []):
        ft = FEET.get(n, 7)
        if ft == 0:
            continue
        m = c.m
        h = y - yy
        if n == 'church':
            b = np.zeros_like(m)
            b[h - 60:h + 1, 12:332] = True
            L = 8 if night else 46                                                                       # (at night its lamp stands where its shade would fall)
        else:
            b = m.copy()
            b[:max(0, h - ft + 1)] = False
            b[h + 1:] = False
            top = h - np.nonzero(m)[0].min()
            L = int(np.clip(top * .42, 5, 44))
        if n == 'tree':
            L = 40
        L, al = (3, 74) if soft else (int(L * k), 84)
        S = np.zeros((m.shape[0] + 60, m.shape[1] + 60), bool)
        for q in range(L + 1):
            S[int(round(q * .34)) + (1 if soft else 0):, q:][:m.shape[0], :m.shape[1]] |= b
        if n == 'church':                                                                               # no square corners in a shade
            S = ndi.gaussian_filter(np.pad(S, 24).astype(float), 7)[24:-24, 24:-24] > .5
        if n == 'bench':                                                                                # the dark right under the seat
            S[h - 6:h + 2, 5:c.w - 5] = True
        d = ndi.distance_transform_edt(S)
        A = np.where(S, np.where(d <= 1, al // 3, np.where(d <= 2, al * 2 // 3, al)), 0).astype(np.uint8)
        Y0, X0 = max(0, yy), max(0, x)
        A = A[Y0 - yy:, X0 - x:][:VH - Y0, :VW - X0]
        t = lay[Y0:Y0 + A.shape[0], X0:X0 + A.shape[1]]
        np.maximum(t, A, out=t)
    return np.dstack([np.full((VH, VW), 38), np.full((VH, VW), 26), np.full((VH, VW), 44), lay]).astype(np.uint8)


SHEEN = '#c9d5dc'
_SL = [Y.rgb(c) for c in F.SLA]


def wetted(c, n):
    """the same piece with rain on it: stone and iron go darker along their tops with one thin line of sky; timber and slate take the sky's pale in crisp short strokes, never a wash"""
    if n in ('her', 'man', 'crow', 'iron_v', 'tree'):
        return c
    o = Y.Cv(c.w, c.h)
    o.a = c.a.copy()
    m = c.m
    ys, xs = np.mgrid[0:c.h, 0:c.w]
    A = c.a[..., :3].astype(float)
    P = np.array(Y.rgb(SHEEN), float)
    L = A @ np.array([.299, .587, .114])
    out = (c.a[..., :3] == np.array(Y.rgb(F.OUT))).all(-1)
    f = field(c.w, c.h, 9, 90) + .5 * field(c.w, c.h, 3, 91)
    k = np.zeros_like(m)
    body = m & ~out
    if n == 'church':
        sl = np.zeros_like(m)
        for q in _SL:
            sl |= (c.a[..., :3] == np.array(q)).all(-1)
        sl &= ys < 300
        run_ = np.sin(xs * 1.7 + np.floor(xs / 7) * 2.1) + .8 * np.sin(ys * .13 + xs * .9)                          # water running down the slates, a thread here and there
        k = sl & (run_ > 1.25) & (L > 60)
        k |= sl & (L > np.percentile(L[sl], 82)) & (f > -.1)
        amt = np.where(k, .50, 0)
        lip = body & ~np.roll(body, 1, 0) & ~sl
        amt = np.where(lip & (f > -.2), .55, amt)
    elif n in ('boards', 'coffin', 'bench', 'ahead'):
        hi = np.percentile(L[body], 55)
        band = ((xs * .8 + ys) % 34) < 9
        amt = np.where(body & (L > hi), np.where(band, .52, .16), 0)
    else:
        amt = np.zeros(m.shape)
        dark = np.zeros_like(m)
        for q in (1, 2, 3, 4):                                                                          # wet stone and iron go darker where the rain sits
            dark |= body & np.roll(out | ~m, q, 0)
        dark &= (ys < c.h * .8) & (L > 60)
        A = np.where(dark[..., None], A * np.array([.74, .77, .82]), A)
        if n not in ('iron', 'gate', 'lamp'):                                                              # and one thin line of sky lies along the top, broken, on the lit side
            one = body & np.roll(out | ~m, 2, 0) & ~np.roll(out | ~m, 1, 0) & (f > .02) & (L > 90)
            one &= ys < np.nonzero(m)[0].min() + 14
            amt = np.where(one, .55, 0)
    o.a[..., :3] = np.where(m[..., None], A + (P - A) * amt[..., None], A).astype(np.uint8)
    return o


def splashes(im, fr, state, seed=17):
    """where drops land: a small crown on the slates, a spark on the mud; on a stone or a fence it reads as frost, so nothing there"""
    rng = np.random.default_rng(seed)
    a = np.asarray(im).copy()
    P, Q_ = Y.rgb('#b9c4c9'), Y.rgb('#93a0a8')
    top = (fr > 0) & (np.roll(fr, 2, 0) != fr)                                                             # the upper edge of anything that stands
    ey, ex = np.nonzero(top)
    pts = [(int(ex[i]), int(ey[i]), 1) for i in rng.permutation(len(ey)) if ey[i] < 250 and ex[i] < 350][:26]                       # on the slates only: on a stone they were frost
    w = path()
    while len(pts) < 100:                                                                                 # and on the mud, where a drop shows
        x, y = int(rng.integers(4, VW - 4)), int(rng.integers(300, VH - 4))
        if w[y, x] > .6 and fr[y, x] == 0:
            pts.append((x, y, 0))
    for (x, y, k) in pts:
        if not (4 < x < VW - 5 and 4 < y < VH - 3) or (state == 'down' and abs(x - GX) < 24 and abs(y - GY) < 34 and k == 0 and rng.random() < .5):
            continue
        g = ((0, 0, P), (-2, -1, Q_), (2, -1, Q_), (-3, -2, P), (3, -2, P), (0, -3, Q_)) if k else ((0, 0, Q_), (-1, -1, P), (2, -1, Q_)) if rng.random() < .5 else ((0, 0, P), (1, 0, Q_))
        for (u, v, c) in g:
            a[y + v, x + u, :3] = c
    return Image.fromarray(a)


def compose(sky='rain', state='open', who=True):
    wet = sky == 'rain'
    im = GROUND(wet)
    flat(im, state)
    men = bearers() if state == 'down' and who else []
    im.alpha_composite(Image.fromarray(shadows(1.0 if sky == 'day' else .8, wet, who, state, sky == 'night')))
    grave_top(im, state, wet)
    fr = np.zeros((VH, VW), int)
    for (n, y, c, x, yy) in sorted(rows(state, sky == 'night', who) + men, key=lambda r: (r[1], r[0] == 'crow')):
        q = wetted(c, n) if wet else c
        paste(im, I(q), x, yy)
        t = Image.new('RGBA', (VW, VH))
        paste(t, I(c), x, yy)
        fr[np.asarray(t)[..., 3] > 0] = y
    if state == 'down':
        paste(im, I(piece('straps', lambda: F.straps(.3))), GX - 78, GY - 76)
    if wet:
        im = splashes(im, fr, state)
    return im, fr


RAIN = np.array([176, 188, 204]) / 255                                                                  # the scene's own light (src/cut3.js)


def drizzle(o, seed=4):
    rng = np.random.default_rng(seed)
    for _ in range(VW * VH // 900):
        x, y, L = int(rng.integers(3, VW)), int(rng.integers(0, VH - 9)), int(rng.integers(4, 8))
        for q in range(L):
            X = x - q // 3
            o[y + q, X] = o[y + q, X] * .72 + np.array([.72, .78, .84]) * .28
    return o


NIGHTW = (1, 1, 0, 0)                                                                                  # which of the church's windows are lit
GLINT = (424, 690)                                                                                    # the crows on the wall whose eyes catch the lamp


def moon_edges(state, who):
    e, k = np.zeros((VH, VW, 3), np.float32), np.zeros((VH, VW), np.float32)
    for (n, y, c, x, yy) in sorted(rows(state, False, who), key=lambda r: (r[1], r[0] == 'crow')):
        q = np.zeros((VH, VW, 4), np.uint8)
        a, m = Z.moon(c, 1.0), c.m
        t = Image.new('RGBA', (VW, VH))
        paste(t, Image.fromarray(np.dstack([a[..., :3], np.where(m, 255, 0)]).astype(np.uint8)), x, yy)
        q = np.asarray(t)
        w = Image.new('RGBA', (VW, VH))
        paste(w, Image.fromarray(np.dstack([a[..., 3]] * 3 + [np.where(m, 255, 0)]).astype(np.uint8)), x, yy)
        w = np.asarray(w)
        h = q[..., 3] > 0
        e[h] = q[h][:, :3] / 255
        k[h] = w[h][:, 0] / 255 * (.30 + .75 * np.clip((y - 200) / 400, 0, 1)) * (1.7 if n == 'crow' else .8 if n == 'church' else 1)
    return e, k


def grade(c, sky, who=True, state='open'):
    base, fr = c
    a = np.asarray(base.convert('RGB')).astype(np.float32) / 255
    if sky == 'day':
        return base.convert('RGB')
    if sky == 'rain':
        lum = (a @ np.array([.299, .587, .114]))[..., None]
        o = (a * .84 + lum * .16) * RAIN * 1.06
        return Image.fromarray((np.clip(drizzle(o), 0, 1) * 255).astype(np.uint8))
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    L = np.zeros((VH, VW))
    for (x, y) in LAMPS:                                         # a pool on the ground under each lamp; what stands takes it by how near its foot is
        ly = y - 72
        r = np.hypot((xs - x) / (100 if y > 500 else 118), (ys - y - (2 if y > 500 else 8)) / (52 if y > 500 else 60)) + field(VW, VH, 2, 72) * .035                      # many small steps, their edges only roughened: no blotches, no closed ring
        p = np.floor(np.clip(1.04 - r, 0, 1) ** 1.25 * 16) / 16
        near = np.exp(-((np.hypot(xs - x, (ys - ly) * .9)) / 50) ** 1.5) * np.exp(-(np.abs(fr - y) / 60.0) ** 2) * (fr > 0)
        L = np.maximum(L, np.where(fr > 0, np.maximum(near * .85, p * .55 * (np.abs(fr - y) < 46)), p * .74))
    ed = np.hypot(np.maximum(np.abs(xs - GX) - 25, 0), np.maximum(np.abs(ys - GY) - 38, 0))                # what is open has a lip, and the church's lamp finds the near side of it
    if state != 'filled':
        lip = (ed > 0) & (ed < 7) & (xs < GX + 10) & (ys < GY + 30)
        L = np.maximum(L, np.where(lip & (fr == 0), (.80 - ed * .05) * np.clip(1.25 - np.hypot((xs - LAMPS[2][0]) / 110, (ys - LAMPS[2][1] - 14) / 74), 0, 1), 0))
        far = (xs >= GX + 16) & (xs < GX + 25) & (np.abs(ys - GY) < 38) & (fr == 0)                          # and the wall of it across from the lamp, down as far as the light can get
        L = np.maximum(L, np.where(far, .8 * np.clip(1 - (ys - GY + 38) / 46, 0, 1) * np.clip((xs - GX - 13) / 9, 0, 1), 0))
    ch = fr == CHY + F.CHF
    for x in [CHX + 136 + q * 38 for q in range(4) if NIGHTW[q]]:                                       # the windows' light, out over the grass
        d = (ys - CHY - F.CHF) / 74
        L = np.maximum(L, np.clip(1 - d, 0, 1) ** 1.4 * (d > 0) / (1 + np.exp((np.abs(xs - x - 8 * d) - (9 + 9 * d)) / 3)) * .42 * (~ch))
    L = L[..., None]
    lum = (a @ np.array([.299, .587, .114]))[..., None]
    warm = (a * .34 + lum * .66) * np.array([1.08, .74, .40]) * L * 1.12                                      # oil light has no green in it, so the grass gives none back
    o = warm + Q3.moon_crisp(a, np.zeros((VH, VW), int)) * 1.42
    e, k = moon_edges(state, who)                                                                             # and the moon along what stands, less the further off it is
    o = 1 - (1 - np.clip(o, 0, 1)) * (1 - e * (k * (1 - np.clip(L * 2.6, 0, 1)[..., 0]))[..., None])
    g = Image.new('RGBA', (VW, VH))
    for (n, y, c, x, yy) in rows(state, True, who):
        if n in ('church', 'lamp'):
            un = piece('church' if n == 'church' else 'lamp', F.church if n == 'church' else F.lamp)
            q = Y.Cv(c.w, c.h)
            k = (c.a != un.a).any(-1) & (c.a[..., 0].astype(int) > c.a[..., 2].astype(int) + 30)                # only what is lit gives light: a dark window differs too
            q.a[k] = c.a[k]
            k2 = np.zeros((VH, VW), bool)
            paste(g, I(q), x, yy)
    ga = np.asarray(g).astype(np.float32) / 255
    al = ga[..., 3:]
    hid = np.zeros((VH, VW), bool)
    k = al[..., 0] > 0
    hid[k] = ~np.isin(fr[k], [CHY + F.CHF] + [y for _, y in LAMPS])
    al = al * ~hid[..., None]
    o = o * (1 - al) + ga[..., :3] * al
    bl = ndi.gaussian_filter(ga[..., :3] * al, (8, 8, 0)) * .45
    o = 1 - (1 - np.clip(o, 0, 1)) * (1 - bl * np.array([1, .72, .38]))
    for (x, p, f) in CROWS:                                                                               # every eye is out but two pairs
        q, g_ = piece('crow_%s%d' % (p, f), lambda: F.crow(p, f))
        ey, ex = np.nonzero((q.a[..., :3] == np.array(Y.rgb(F.CRW['e']))).all(-1) & q.m)
        for (u, v) in zip(ex, ey):
            X, Y_ = x - g_[0] + u, WAL - 30 - g_[1] + v
            o[Y_, X] = np.array([.78, .66, .36]) if x in GLINT else o[Y_ + 1, X]
    return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8))


def view(sky='rain', state='open', who=True):
    return grade(compose(sky, state, who), sky, who, state)


def show(out):
    os.makedirs(out, exist_ok=True)
    for (sky, st) in (('rain', 'down'), ('day', 'filled'), ('night', 'open')):
        view(sky, st).save(os.path.join(out, 'cy_%s.png' % sky))


# ---------------------------------------------------------------- the checks
SOFT = {'pit': 'lies on the ground', 'filled': 'lies on the ground', 'straps': 'thin', 'coil': 'thin'}


def pieces():
    """every piece by its export name: (canvas, foot, what it is)"""
    P = {'grave_open': (F.pit(), (62, 64), 'flat on the ground, its middle at the foot point; the opening is 50 x 76 about it'), 'grave_filled': (F.filled(), (62, 64), 'flat; the same middle'),
         'grave_filled_bare': (F.filled(False), (62, 64), 'flat, before the flowers'), 'coffin': (F.coffin(), (20, 31), "the lid's middle; draw it d x 30 px lower as it goes down, clipped to the opening"),
         'grave_boards': (F.boards_(), (62, 64), 'over the coffin, under the bearers'), 'grave_ropes_up': (F.straps(.3), (78, 76), 'the coffin at the mouth; drawn last, over the bearers: their closed fists are in it. churchyard_f.straps(d, hands, fists=False) draws it for any depth and any hands'),
         'grave_ropes_down': (F.straps(1), (78, 76), 'the coffin at the bottom'), 'rope_coil': (F.coil(), (12, 16), 'the ropes taken up again'),
         'grave_heap': (F.heap(), (56, 68), 'the earth, a cloth over half, two spades'), 'grave_heap_bare': (F.heap(False, False), (56, 68), 'no cloth, no spades')}
    for q in (0, 1):
        P['grave_ahead_' + 'ab'[q]] = (F.ahead(q), (46, 42), 'flat; dug ahead and boarded over, the opening 42 x 58 about its middle')
    for (k, f) in [(k, f) for k in ('side', 'back', 'us', 'half', 'hunch', 'mantle') for f in (0,)]:
        q, g = F.crow(k, f)
        P['crow_' + k] = (q, g, 'faces right or us; mirror it to face left')
    for n, f in MK.items():
        P['stone_' + n if n[:4] != 'wood' else 'cross_' + n] = (f(), (F.SW // 2, F.SFOOT), '')
    for k in 'abc':
        P['iron_' + k] = (F.iron(k), (5, F.BFOOT), 'a bay of 64 px, its post at the foot point')
    P['iron_end'] = (F.iron('end'), (5, F.BFOOT), 'the last post')
    for k in 'ab':
        P['iron_away_' + k] = (F.iron_away(k), (11, 111), 'a bay of 64 px (2 paces) going up the screen, its post at the near end')
    P['iron_away_last'] = (last(F.iron_away('a')), (11, 111), 'the bay that stops at the wall: 38 px of rail and foot behind its post')
    P['gate_arch'] = (F.arch_sign(), (56, 112), 'oak, MARROW HOLLOW; its foot row is the piers\', and it goes behind them; the clear way under it is 66 px')
    P['gate_pier'] = (F.pier(), (14, F.GAF), 'one each side; the way through is 56 px')
    P['gate_leaf'] = (F.leaf_gate(), (2, F.GAF), 'shut; the other leaf is this one mirrored')
    P['gate_leaf_open'] = (F.leaf_gate(True), (2, F.GAF), 'pushed back')
    for k in 'acdeb':
        P['wall_' + {'a': 'a', 'c': 'b', 'd': 'c', 'e': 'd', 'b': 'broken'}[k]] = (F.wall(k), (0, 43), '64 px a length, end to end; a crow stands 30 px above the foot row. One blank dressed stone, 14 x 11, for a small carved number: see number')
    P['church'] = (F.church(), (F.CDOOR, F.CHF), "the foot point is the door's middle; the walls stand on x -44 to 275 from it")
    P['church_lit'] = (F.church(True, NIGHTW), (F.CDOOR, F.CHF), 'the two windows by the tower lit')
    P['lamp_post'] = (F.lamp(), (F.LAMPX, F.LAMPF), '')
    P['lamp_post_lit'] = (F.lamp(True), (F.LAMPX, F.LAMPF), 'the light sits 72 px above the foot')
    P['hill_tree'] = (F.hilltree(), (84, 164), 'crows sit at ' + ', '.join('(%d, %d)' % (x - 84, y - 164) for x, y, _, _ in F.PERCH) + ' from the foot')
    return P


def lone(c):
    """pixels unlike all eight round them, a share of the piece"""
    a = c.a[..., :3].astype(int) @ np.array([1, 256, 65536])
    m = c.m
    same = np.zeros_like(m)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx or dy:
                same |= np.roll(np.roll(a, dy, 0), dx, 1) == a
    return float((m & ~same).sum()) / max(1, m.sum())


def lum(c):
    return np.asarray(c)[..., :3].astype(float) @ np.array([.299, .587, .114])


def check():
    R = []

    def t(ok, s):
        R.append(bool(ok))
        print(('ok    ' if ok else 'FAIL  ') + s)
    P, P2 = pieces(), pieces()
    t(all((P[n][0].a == P2[n][0].a).all() for n in P), '%d pieces, drawn twice, the same to the pixel' % len(P))
    bad = []
    out = Y.rgb(F.OUT)
    for n, (c, foot, _) in P.items():
        m = c.m
        if not (0 <= foot[0] < c.w and 0 <= foot[1] < c.h):
            bad.append(n + ' foot')
        if set(np.unique(c.a[..., 3])) - {0, 255}:
            bad.append(n + ' alpha')
        if m[0].any() and n[:4] not in ('wall', 'crow') and (c.a[0][m[0]][:, :3] != np.array(Y.rgb(F.OUT))).any():
            bad.append(n + ' cut at the top')
        e = Y.edge(m)
        e[foot[1] - 8:] = False
        if n[:4] not in ('wall', 'iron', 'crow') and not n.startswith(('grave_open', 'grave_filled', 'grave_ahead', 'grave_ropes', 'rope')) and e.any():
            s = (c.a[e][:, :3] == np.array(out)).all(1).mean()
            if s < .93:
                bad.append('%s outline %.2f' % (n, s))
    t(not bad, 'feet, alpha, outlines, nothing cut off: %s' % (bad or 'all'))
    q = {n: len(np.unique(c.a[c.m][:, :3], axis=0)) for n, (c, _, _) in P.items()}
    big = {n: k for n, k in q.items() if k > (64 if n[:6] == 'church' else 36)}
    t(not big, 'colours in a piece: most %s, church %d %s' % (max((k, n) for n, k in q.items() if n[:6] != 'church'), q['church'], big or ''))
    l = sorted(((lone(c), n) for n, (c, _, _) in P.items() if n[:4] != 'crow' and n not in ('grave_ropes_up', 'grave_ropes_down', 'rope_coil')), reverse=True)
    t(l[0][0] < .10, 'lone pixels: most %.3f %s, %.3f %s' % (l[0] + l[1]))
    pit, cof = P['grave_open'][0], P['coffin'][0]
    t((F.GW, F.GH) == (50, 76), 'the opening is the funeral scene\'s own, 50 x 76')
    xs = np.nonzero(cof.m)[1]
    t(xs.max() - xs.min() + 1 <= F.GW - 8 and np.ptp(np.nonzero(cof.m)[0]) + 1 <= F.GH - 4, 'the coffin goes in: %d x %d in 50 x 76' % (xs.max() - xs.min() + 1, np.ptp(np.nonzero(cof.m)[0]) + 1))
    # the place
    S = [(x, y) for (_, x, y) in STONES]
    room = [(x, y) for (x, y) in S if max(abs(x - GX) - 25, 0) < 40 and max(abs(y - GY) - 38, 0) < 32]
    t(not room, 'nothing stands within 40 px of the grave, so 25 people can: %s' % (room or 'clear'))
    w = path()
    on = [(n, x, y) for (n, x, y) in STONES if w[y - 2:y + 3, x - 10:x + 10].max() > .72]
    t(not on, 'no stone on the path: %s' % (on or 'none'))
    t(len(STONES) == len({(x, y) for x, y in S}) and sum(1 for (n, *_) in rows() if n == 'heap') == 1, 'one open grave, one heap, %d stones' % len(STONES))
    ends = [any(r[0] == 'wall' and r[3] <= x < r[3] + 64 for r in rows()) for (x, _, _) in CROWS]
    gap = [x for (x, _, _) in CROWS for r in rows() if r[0] == 'wall' and r[2] is _C['wall_b'] and r[3] + 24 <= x <= r[3] + 52]
    t(all(ends) and not gap, 'every crow has stone under it')
    look = [p in ('us', 'mantle', 'hunch') or (p != 'back') == ((x < GX) == (not f)) for (x, p, f) in CROWS]
    t(sum(look) >= len(CROWS) * .7, 'crows turned to the grave: %d of %d, %d poses' % (sum(look), len(CROWS), len({p for _, p, _ in CROWS})))
    blank = []
    for k, (nx, ny) in F.NUMB.items():
        c = F.wall(k)
        q = c.a[ny + 1:ny + 10, nx + 1:nx + 13, :3].reshape(-1, 3)
        blank.append(len(np.unique(q, axis=0)) == 1 and c.m[ny:ny + 11, nx:nx + 14].all())
    t(all(blank) and sum(r[0] == 'wall' for r in rows()) == 9, 'nine lengths of wall, a smooth blank stone in each, 12 x 9 clear')
    st = F.straps(.3)
    hy, hx = np.nonzero(st.m)
    t(all(st.m[76 + b - 1:76 + b + 2, 78 + a - 1:78 + a + 2].all() for a, b in F.HANDS) and all(abs(x - h[0]) <= 5 and 11 <= (y - h[1]) <= 13 for (n, d, x, y), h in
          zip(BEAR, F.HANDS)), 'each rope ends in a fist and each fist is on a hand: %d bearers' % len(BEAR))
    v = {k: view(k, s) for k, s in (('rain', 'down'), ('day', 'filled'), ('night', 'open'))}
    im = {k: lum(a) for k, a in v.items()}
    R_ = im['rain']
    g = [R_[GY - 20:GY + 24, GX - 12:GX + 12].mean(), R_[GY + 22:GY + 34, GX + 17:GX + 20].mean(), R_[300:400, 440:470].mean()]
    t(g[0] > g[1] + 35, 'in the rain the coffin is %.0f, the dark beside it %.0f, the grass %.0f' % tuple(g))
    L, D = im['night'][596:616, GATE - 90:GATE - 60].mean(), im['night'][350:400, 520:600].mean()
    t(L > 2.0 * D and D < 22, "at night the lamp's pool %.0f, the open ground %.0f" % (L, D))
    b = [im['night'][y0:y1, x0:x1].mean() for (y0, y1, x0, x1) in ((246, 270, 560, 800), (530, 566, 600, 800))]
    t(b[1] > b[0], 'at night the near fence is lighter than the far wall: %.0f, %.0f' % (b[1], b[0]))
    wn = [im['night'][CHY + F.CHF - 50:CHY + F.CHF - 40, CHX + 130 + q * 38:CHX + 142 + q * 38].mean() for q in range(4)]
    t(min(wn[:2]) > 90 and max(wn[2:]) < 30, 'the church at night: two windows lit, two dark: %.0f %.0f %.0f %.0f' % tuple(wn))
    gr = np.asarray(GROUND(False))[..., :3]
    row = lum(gr)[290:560, 560:800]
    row = row - ndi.gaussian_filter(row, 12)
    f = np.abs(np.fft.rfft2(row)) ** 2
    ratio = f[4:60, 0:2].sum() / f[0:2, 4:60].sum()
    t(ratio < 3, 'the grass has no rows: up-and-down against side-to-side %.2f' % ratio)
    a = lum(gr)
    r = Q2.repeats(GROUND(False).crop((440, 280, 800, 560)))
    r = r[0] if isinstance(r, tuple) else r
    t(r < .35, 'the ground repeats itself at most %.2f' % r)
    print('%d ok, %d failed' % (sum(R), len(R) - sum(R)))
    return all(R)


# ---------------------------------------------------------------- for the builder
def export(out):
    os.makedirs(out, exist_ok=True)
    J = {'about': "The churchyard, round 2 with its four fixes: stand-ins, over today's in every light. The bench stays the game's own (parkbench). 1 px = 1 game px, 32 px a pace. foot = the point that stands at (x, z). The place is laid out from the middle of the open "
                  "grave, in paces, x to the right and z toward us, so the funeral scene (src/cut3scenes.js) and the play after it can dress it the same way.", 'pieces': {}, 'place': {}}
    for n, (c, foot, note) in pieces().items():
        I(c).save(os.path.join(out, n + '.png'))
        J['pieces'][n] = {'src': n + '.png', 'w': c.w, 'h': c.h, 'foot': list(foot), 'state': 'locked' if n == 'coffin' else 'stand-in', **({'note': note} if note else {})}
        if n in ('hill_tree', 'church', 'church_lit') or n.startswith(('stone', 'cross', 'gate', 'iron', 'lamp', 'wall', 'crow')):
            m = Z.moon(c, 1.0)
            Image.fromarray(m).save(os.path.join(out, n + '_moon.png'))
            J['pieces'][n]['moon'] = n + '_moon.png'
    B = J['pieces']
    B['grave_open']['box'] = [-25, -38, 25, 38]
    B['church']['box'] = B['church_lit']['box'] = [-47, -60, 277, 0]
    B['church']['steps'] = B['church_lit']['steps'] = [-35, 0, 35, 9]
    B['grave_heap']['box'] = B['grave_heap_bare']['box'] = [-50, -16, 50, 0]
    B['hill_tree']['box'] = [-14, -8, 14, 0]
    for n in B:
        if n.startswith('wall'):
            B[n]['box'] = [0, -9, 64, 0]
            k = {'wall_a': 'a', 'wall_b': 'c', 'wall_c': 'd', 'wall_d': 'e', 'wall_broken': 'b'}[n]
            B[n]['number'] = [F.NUMB[k][0] + 1, F.NUMB[k][1] + 1, 12, 9]                                    # x, y on its canvas, w, h
        elif n.startswith('iron_away'):
            B[n]['box'] = [-6, -38 if n.endswith('last') else -64, 6, 0]
        elif n in ('iron_a', 'iron_b', 'iron_c'):
            B[n]['box'] = [0, -8, 64, 0]
    pc = lambda x, y: [round((x - GX) / P32, 3), round((y - GY) / P32, 3)]
    pl = J['place']
    pl['grave'] = [0, 0]
    pl['church_door'] = pc(CHX + F.CDOOR, CHY + F.CHF)
    pl['stones'] = [['stone_' + n if n[:4] != 'wood' else 'cross_' + n] + pc(x, y) for (n, x, y) in STONES]
    pl['heap'], pl['tree'], pl['bench'] = pc(664, 374), pc(618, 246), pc(186, 446)
    pl['lamps'] = [pc(*q) for q in LAMPS]
    pl['dug_ahead'] = [[12.8, 1.6], [15.2, 1.6]]                                                          # where the valley has them today
    pl['bearers_px'] = {'feet': [list(b[2:]) for b in BEAR], 'hands': [list(h) for h in F.HANDS], 'from': "the grave's middle; back then front on each side"}
    pl['trail'] = [pc(*q) for q in TRAIL]
    pl['gate'] = {'piers': [pc(GATE - 42, FEN + 2), pc(GATE + 42, FEN + 2)], 'way_through': 56 / P32, 'leaves_open_px': "canvas left edge 9 px right of the left pier's middle, foot row 3 px above the pier's; the right one mirrored",
                  'leaves_shut_px': "10 px right of the left pier's middle, foot row 1 px above; the right one mirrored, its canvas 44 px left of the right pier's middle; both behind the piers"}
    pl['fence_foot_z'], pl['wall_foot_z'] = pc(0, FEN)[1], pc(0, WAL)[1]
    pl['fence_x'] = [pc(0, 0)[0], pc(GATE + 42 + 12 + 256, 0)[0]]
    pl['wall_x'] = [pc(268, 0)[0], pc(VW, 0)[0]]
    pl['crows_on_wall'] = [[pc(x, 0)[0], p, 'left' if f else 'right'] for x, p, f in CROWS]
    pl['wall_run'] = {'pieces': ['wall_' + {'a': 'a', 'c': 'b', 'd': 'c', 'e': 'd', 'b': 'broken'}[k] for k in 'dacbdaeca'], 'gap_x': [pc(460 + 24, 0)[0], pc(460 + 52, 0)[0]]}
    pl['fence_away'] = {'bay_px': F.VBAY, 'x': pc(GATE + 42 + 12 + 256, 0)[0], 'post_feet_z': [pc(0, FEN - 4 - F.VBAY * i)[1] for i in range(5)]}
    pl['paths'] = [{'points': [pc(*p) for p in pts], 'half_width_px': w} for pts, w in PATHS]
    pl['scene_origin'] = "the scene counts from the grave's foot: take 1.3 off every z here (CUT3_GR.z is -1.3)" 
    pl['play_origin'] = "the grave's middle is at [178.4, -42.2] in the valley today"
    J['ground'] = {'grass': GR, 'dry path': DR, 'wet path': WETD, 'how': 'churchyard.ground(): broad quiet patches with broken edges, single strokes lying every way, clumps set by a round spacing (never flatter than '
                   '1.2 to 1, or they fall into rows). churchyard.path(): how much each spot is walked on; it wears in the middle, frays at the sides and gives up at its end.'}
    J['light'] = {'wet': "churchyard.wetted(): the top four px of stone and iron go darker (x .74 .77 .82) with one thin broken line of #c9d5dc; timber and slate take it in short strokes; churchyard.pool(): the puddles; churchyard.splashes(): a small crown on the slates, a spark on the mud, none on stone or fence", 'rain': "multiply by [176, 188, 204] (the scene's own) x 1.06 after taking .16 of the colour out; no sun, so no cast shadows: 3 px of dark at the right of each foot", 'night': 'churchyard.grade()',
                  'edge at night': '*_moon.png screened over the dark, times .30 at the back wall up to 1 at the front fence, so the far things recede'}
    for wet in (0, 1):
        GROUND(bool(wet)).convert('RGB').save(os.path.join(out, 'churchyard_ground%s.png' % ('_wet' * wet)))
    J['ground']['pictures'] = {'files': ['churchyard_ground.png', 'churchyard_ground_wet.png'], 'grave_middle_px': [GX, GY]}
    json.dump(J, open(os.path.join(out, 'churchyard.json'), 'w'), indent=1)
    miss = [f for p in B.values() for f in (p['src'], p.get('moon')) if f and not os.path.exists(os.path.join(out, f))]
    assert not miss, miss
    print('%d pieces, %d files' % (len(B), len(os.listdir(out))))


if __name__ == '__main__':
    if sys.argv[1] == 'show':
        show(sys.argv[2])
    elif sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    else:
        export(sys.argv[2])
