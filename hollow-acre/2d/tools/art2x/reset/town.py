#!/usr/bin/env python3
"""town.py: Coyle's store on Main Street, and the square, put together: ROUND 1. Two places, each on its own canvas, both laid out in the valley's own paces.

  python3 town.py show <dir> | check | export <dir>
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
import yard as Q1
import yard2 as Q2
import yard3 as Q3
import yard4 as Q4
import yard_f as Y
import yard2_f as Z
import yard3_f as W
import yard4_f as X4
import churchyard_f as F
import churchyard as CY
import town_f as T

I, paste, field, M = Q2.I, Q2.paste, Q2.field, Y.M
GR, DR = W.GR, X4.DR
WLK = ['#4d4849', '#676160', '#7d7671', '#8d867e', '#9d968b', '#b0a99b']           # the footway: old concrete, warm where the sun has it
TAR = ['#2f2d35', '#3d3b42', '#48464c', '#535054', '#625e60', '#777270']
SET = ['#434147', '#565356', '#696462', '#76706a', '#847d74', '#958d81']           # the square's setts
_C = {}


def piece(n, f=None):
    if n not in _C:
        _C[n] = f()
    return _C[n]


def bare(n):
    return CY._cv(_obj(n))


def _obj(n):
    a = np.asarray(Image.open(os.path.join(HERE, '..', '..', '..', 'spr', 'lpc', 'obj', n + '.png')).convert('RGBA'))
    b = np.nonzero(a[..., 3] > 0)
    return a[b[0].min():b[0].max() + 1, b[1].min():b[1].max() + 1]


class Place:
    def __init__(s, name, w, h, ox, oz, x0, y0, frame):
        s.name, s.w, s.h, s.ox, s.oz, s.x0, s.y0, s.frame = name, w, h, ox, oz, x0, y0, frame       # the pace (ox, oz) of the valley stands at (x0, y0)

    def at(s, x, z):
        return int(round(s.x0 + (x - s.ox) * 32)), int(round(s.y0 + (z - s.oz) * 32))

    def pc(s, x, y):
        return [round(s.ox + (x - s.x0) / 32, 2), round(s.oz + (y - s.y0) / 32, 2)]


ST = Place('store', 832, 560, 116, 20.6, 416, 300, (96, 58, 736, 418))
SQ = Place('square', 960, 620, 150, 38.2, 480, 236, (160, 116, 800, 476))
GOODS = (('barrel1', 52, 221), ('crate_apples', 84, 219), ('crate_potatoes', 207, 219), ('pumpkins', 232, 224))            # on the store's own boards, in px on its canvas: middle, foot
PEOPLE = {'store': (('her', 452, 344),), 'square': (('her', 408, 424),)}
SUP = (('hollis', 'S', 322, 336), ('hale', 'S', 606, 336), ('silas', 'E', 436, 316), ('man', 'W', 706, 424))              # finished people, for the supper
TX, TZ = (145.5, 150, 154.5), (42.4, 45.6)
RINGED = (1, 1)                                                                            # the middle table of the near row, as the board has it


def man(n, d):
    a = np.asarray(Image.open(os.path.join(HERE, 'locked', 'people_m_r2', n + '.png')).convert('RGBA'))[:, {'S': 0, 'E': 48, 'N': 96, 'W': 144}[d]:][:, :48].copy()
    return CY._cv(a)


def put(A, n, c, x, y, fx, fy):
    A.append((n, y, c, int(x - fx), int(y - fy)))


def rows(p, sky='day', who=True):
    """(name, foot row, piece, canvas x, canvas y). sky: day, dusk, night"""
    lit_ = sky != 'day'
    A = []
    L_ = '_lit' * lit_
    lamp = piece('lamp' + L_, lambda: F.lamp(lit_))
    if p is ST:
        put(A, 'store', piece('store' + L_, lambda: T.store(lit_)), p.x0, p.y0, T.MID, T.TF)
        for (n, x, y) in GOODS:
            c = piece(n, {'barrel1': lambda: T.barrel(1), 'crate_apples': lambda: T.crate('apples'), 'crate_potatoes': lambda: T.crate('potatoes'), 'pumpkins': T.pumpkins}[n])
            b = np.nonzero(c.m)
            A.append(('goods', p.y0 + .5, c, p.x0 - T.MID + x - int(b[1].min() + b[1].max()) // 2, p.y0 - T.TF + y - int(b[0].max())))
        put(A, 'sacks', piece('sacks', T.sacks), *p.at(110.92, 20.64), 26, 40)
        put(A, 'hydrant', piece('hydrant', T.hydrant), *p.at(123.4, 22.3), piece('hydrant', T.hydrant).w // 2, foot(piece('hydrant', T.hydrant)))
        put(A, 'planter', piece('planter', T.planter), *p.at(121.4, 21.5), piece('planter', T.planter).w // 2, foot(piece('planter', T.planter)))
        for x in (107.4, 121.9 + 3.4):                                                       # out at night: the store is the lit place
            put(A, 'lamp', piece('lamp', lambda: F.lamp(False)), *p.at(x, 22.5), F.LAMPX, F.LAMPF)
        for (sd, x, y) in ((3, 196, 258), (5, 668, 248)):
            put(A, 'oak', piece('oak%d' % sd, lambda: X4.oak(sd)), x, y, X4.OW // 2, X4.OH - 8)
        for (k, sd, x, y) in (('gold', 1, 252, 276), ('gold', 3, 594, 270), ('gold', 2, 756, 276), ('gold', 5, 108, 274)):
            put(A, 'bush', piece('bush%d' % sd, lambda: X4.bush(k, sd)), x, y, X4.BUW // 2, X4.BUH - 5)
    else:
        c = piece('fountain', T.fountain)
        put(A, 'fountain', c, p.x0, p.y0, 66, foot(c))
        put(A, 'board', piece('chalk', T.chalkboard), *p.at(144.9, 38.0), 38, 78)
        b = piece('bench', lambda: bare('parkbench'))
        for x in (153.8,):
            put(A, 'bench', b, *p.at(x, 37.4), b.w // 2, b.h - 1)
        for (k, x, z) in (('apples', 140.9, 40.4), ('squash', 158.9, 40.0), ('squash', 140.6, 46.4), ('apples', 160, 46.6)):
            put(A, 'stall', piece('stall_' + k, lambda: T.stall(k)), *p.at(x, z), 54, 104)
        for (x, z) in ((139, 36.6), (161, 36.6), (139, 49), (161, 49)):
            put(A, 'lamp', lamp, *p.at(x, z), F.LAMPX, F.LAMPF)
        st = {'day': 'laid', 'dusk': 'lit', 'night': 'bare'}[sky]
        f_ = piece('form', T.form)
        for i, x in enumerate(TX):
            for j, z in enumerate(TZ):
                v = (i + j * 2) % 3
                gp = st != 'bare' and (i, j) == RINGED                                              # the one with a place not laid
                t_ = piece('table_%s%d%s%s' % (st, v, '2' * (j == 1 and st != 'bare'), 'g' * gp), lambda: T.table(st, v, gp, j == 1))
                X, y = p.at(x, z)
                put(A, 'table', t_, X, y, 64, 70)
                put(A, 'form', f_, X, y - 42, 60, 20)
                put(A, 'form', f_, X, y + 14, 60, 20)
        ln = [piece('lanterns%s%s' % ('_b' * q, '_lit' * (sky == 'dusk')), lambda: T.lanterns(sky == 'dusk', q)) for q in (0, 1)]
        for q, x in enumerate((145.5, 154.5)):
            put(A, 'lanterns', ln[q], *p.at(x, 40.9), 82, 122)
        for q, x in enumerate(TX):
            put(A, 'lanterns', ln[(1, 0, 1)[q]], *p.at(x, 48.8), 82, 122)
        put(A, 'memorial', piece('memorial', T.memorial), *p.at(163, 37.4), 28, 110)
        put(A, 'barrel', piece('barrel1', lambda: T.barrel(1)), *p.at(157.9, 40.7), piece('barrel1').w // 2, foot(piece('barrel1')))
        put(A, 'crate', piece('crate_potatoes', lambda: T.crate('potatoes')), *p.at(142.1, 41.0), piece('crate_potatoes').w // 2, foot(piece('crate_potatoes')))
        for (sd, x, z) in ((3, 141.0, 36.5), (5, 157.6, 36.2)):
            put(A, 'oak', piece('oak%d' % sd, lambda: X4.oak(sd)), *p.at(x, z), X4.OW // 2, X4.OH - 8)
        if who and sky == 'dusk':
            for (n, d, x, y) in SUP:
                c = piece('man_%s%s' % (n, d), lambda: man(n, d))
                put(A, 'man', c, x, y, 24, foot(c))
    if who:
        for (n, x, y) in PEOPLE[p.name]:
            A.append(('her', y, CY._cv(np.asarray(Q1.her())), x - 24, y - 61))
    return A


def foot(c):
    return int(np.nonzero(c.m)[0].max())


# ---------------------------------------------------------------- the ground
def flags(w, h, seed, hs, ws):
    """slabs in courses, their edges not quite straight: which slab each pixel is on, and where the joints run"""
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    X, V = xs + 1.8 * field(w, h, 14, seed), ys + 1.8 * field(w, h, 14, seed + 1)
    yb = np.cumsum(rng.uniform(*hs, 80))
    r = np.searchsorted(yb, V)
    k = np.zeros((h, w), int)
    for q in range(r.max() + 1):
        xb = np.cumsum(rng.uniform(*ws, 80)) - 30
        s = r == q
        k[s] = q * 200 + np.searchsorted(xb, X[s])
    return k


def setts(w, h, seed, cw=13.0, ch=8.5):
    """small stones laid by hand in rows"""
    rng = np.random.default_rng(seed)
    P = [((q + .5 * (r % 2)) * cw + rng.normal(0, 1.5), r * ch + rng.normal(0, .8)) for r in range(-1, int(h / ch) + 3) for q in range(-1, int(w / cw) + 3)]
    P = np.array(P) * [1, cw / ch]
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    b = 2.2 * field(w, h, 60, seed + 2) * 4                                                              # the rows wander
    d, i = cKDTree(P).query(np.stack([(xs).ravel(), ((ys + b) * cw / ch).ravel()], 1), k=2)
    return i[:, 0].reshape(h, w)


def lay(a, mask, k, R, seed, broad=70, joint=.75, chip=.35, moss=.18):
    """stones from their map: broad breadths of tone first, each stone a little its own, a joint that comes and goes, light on some of the upper left edges"""
    h, w = mask.shape
    rng = np.random.default_rng(seed)
    n = k.max() + 1
    own = rng.normal(0, .55, n)
    f = field(w, h, broad, seed + 5) * 2.4 + field(w, h, broad // 3, seed + 6) * .9
    cnt = np.maximum(1, np.bincount(k.ravel(), minlength=n))
    m_ = np.bincount(k.ravel(), f.ravel(), n) / cnt
    t = (m_ + own * .8)[k]
    C = [np.array(Y.rgb(c)) for c in R]
    mid = lambda i, j, q: np.array(Y.rgb(M(R[i], R[j], q)))
    a[mask] = C[3]
    a[mask & (t > .55)] = mid(3, 4, .55)
    a[mask & (t > 1.15)] = C[4]
    a[mask & (t < -.55)] = mid(3, 2, .6)
    a[mask & (t < -1.2)] = C[2]
    up = (k != np.roll(k, 1, 0))
    lf = (k != np.roll(k, 1, 1))
    j = up | lf
    some = rng.random(n)[k]
    hi = (np.roll(up, 1, 0) | np.roll(lf, 1, 1)) & ~j & (some < chip) & (t > -.4)
    a[mask & hi] = np.where((t > .4)[mask & hi][:, None], mid(4, 5, .5), C[4])
    wear = field(w, h, 26, seed + 7) + .5 * field(w, h, 7, seed + 8)
    a[mask & j] = mid(2, 1, .35)
    a[mask & j & (wear > .30 - joint * .4)] = C[1]
    a[mask & j & (wear < -.25)] = mid(3, 2, .75)
    g = field(w, h, 40, seed + 9) + .4 * field(w, h, 5, seed + 10)
    a[mask & j & (g > moss)] = Y.rgb(M(GR[1], R[2], .35))
    return j


def grass(p, hard, seed):
    """the grass everywhere the paving isn't: broad quiet patches, single strokes lying every way"""
    w, h = p.w, p.h
    rng = np.random.default_rng(seed)
    a = np.zeros((h, w, 3), np.uint8)
    a[:] = Y.rgb(GR[2])
    f = field(w, h, 110, seed + 1) + .5 * field(w, h, 38, seed + 2) + .35 * field(w, h, 7, seed + 3) + .25 * field(w, h, 3, seed + 4)
    a[f > .16] = Y.rgb(M(GR[2], '#94934f', .42))
    a[f < -.26] = Y.rgb(M(GR[2], GR[1], .32))
    st = [Y.rgb(c) for c in (M(GR[2], GR[3], .55), M(GR[2], GR[1], .5), M(GR[2], GR[1], .28), M(GR[2], GR[3], .3))]
    f1 = field(w, h, 46, seed + 5) + .5 * field(w, h, 17, seed + 6)
    for _ in range(15000):
        x, y = int(rng.integers(1, w - 4)), int(rng.integers(6, h))
        if hard[y, x] or rng.random() > .10 + abs(f1[y, x]) * 1.5:
            continue
        c = st[0 if rng.random() < .5 else 3] if f1[y, x] > 0 else st[1 if rng.random() < .55 else 2]
        dx = rng.uniform(-.9, .9)
        for q in range(int(rng.integers(2, 5))):
            a[y - q, min(w - 1, max(0, int(round(x + dx * q))))] = c
    return a


def fringe(a, hard, rng, share=.34):
    """grass hangs over the edge of what is laid, a blade at a time"""
    h, w = hard.shape
    G = [Y.rgb(c) for c in GR]
    ed = hard & ~ndi.binary_erosion(hard, iterations=2, border_value=1)
    ey, ex = np.nonzero(ed)
    for i in rng.permutation(len(ey))[:int(len(ey) * share)]:
        x, y = int(ex[i]), int(ey[i])
        c = (G[1], G[2], G[2], Y.rgb(M(GR[2], GR[3], .5)))[int(rng.integers(0, 4))]
        dx = rng.uniform(-.7, .7)
        for q in range(int(rng.integers(3, 7))):
            X, V = int(round(x + dx * q)), y + 1 - q
            if 0 <= X < w and 0 <= V < h:
                a[V, X] = c


def clumps(p, near, hard, seed, solid=None):
    rng = np.random.default_rng(seed)
    w, h = p.w, p.h
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    n = np.zeros((h, w))
    for (x0, y0, x1, y1, k, s) in near:
        n = np.maximum(n, k * np.exp(-(np.clip(np.maximum(x0 - xs, xs - x1), 0, None) ** 2 + np.clip(np.maximum(y0 - ys, ys - y1), 0, None) ** 2) / (2 * s * s)))
    th = field(w, h, 84, seed + 1) + .6 * field(w, h, 31, seed + 2) + .3 * field(w, h, 11, seed + 3)
    d = np.clip((th - .2) * 2.2, 0, 1) + n * (.55 + .9 * field(w, h, 22, seed + 4))
    d[hard] = 0
    pts, out = {}, []
    for _ in range(60000):
        x, y = rng.uniform(2, w - 2), rng.uniform(4, h + 8)
        yi, xi = min(h - 1, int(y)), int(x)
        v = d[yi, xi]
        if rng.random() > v * .62 + .0034 or hard[yi, xi]:
            continue
        z = int(rng.choice([0, 1, 2, 3], p=[.12, .34, .34, .20])) if v > .6 else int(rng.choice([0, 1, 2], p=[.4, .42, .18])) if v > .25 else int(rng.choice([0, 1], p=[.65, .35]))
        dm = (4, 7, 10, 14)[z] * (rng.uniform(.75, 1.7) if v > .25 else 2.2)
        gx, gy = int(x // 26), int(y // 26)
        if any((x - q) ** 2 + ((y - r) * 1.2) ** 2 < ((dm + e) * .5) ** 2 for u in (-1, 0, 1) for j in (-1, 0, 1) for q, r, e in pts.get((gx + u, gy + j), ())):
            continue
        pts.setdefault((gx, gy), []).append((x, y, dm))
        out.append((y, Q4.CL(z, int(rng.integers(0, 16)), bool(rng.random() < .10)), int(x) - 20, int(y) - 23))
    return out


def blown(drifts, seed, w, h):
    """leaves, lying in drifts where the wind drops them"""
    rng = np.random.default_rng(seed)
    out = []
    for (cx, cy, rx, ry, n) in drifts:
        for _ in range(n):
            t, r = rng.uniform(0, 6.283), rng.uniform(0, 1) ** .7
            x, y = cx + np.cos(t) * r * rx, cy + np.sin(t) * r * ry
            if 0 <= x < w - 6 and 0 <= y < h - 5:
                c = Y.Cv(7, 6)
                c.grid(0, 0, Y.LF[int(rng.integers(0, 5))], dict(zip('dcb', Q2.LEAF[int(rng.integers(0, 3))])))
                out.append((y - 4, I(c), int(x), int(y)))
    return out


KERB, ROAD, FAR = 378, 384, 522                                                     # Main Street's rows on its canvas


def ground_store(p, sd=0):
    """Main Street before one house: grass, the footway, its kerb, the tar. sd: another stretch of the same street"""
    w, h = p.w, p.h
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    rng = np.random.default_rng(61 + sd)
    e = 296 + field(w, h, 20, 62 + sd) * 6
    hard = (ys > e) & (ys < FAR + 34 + field(w, h, 20, 63 + sd) * 6)
    a = grass(p, hard, 610 + sd)
    k = flags(w, h, 64 + sd, (25, 29), (38, 60))
    walk = hard & ((ys < KERB) | (ys >= FAR + 6))
    j = lay(a, walk, k, WLK, 65 + sd, broad=90, joint=.6, chip=.5, moss=.24)
    for (x, y, n, s) in ((186, 352, 26, 1), (560, 330, 34, 2), (700, 366, 24, 3)):                               # a crack here and there, wandering
        r = np.random.default_rng(600 + s + sd)
        X, V = float(x), float(y)
        for q in range(n):
            if walk[int(V), int(X)]:
                a[int(V), int(X)] = Y.rgb(WLK[1])
                if q % 3 == 0:
                    a[int(V) + 1, int(X)] = Y.rgb(WLK[4])
            X, V = X + 1, V + r.choice([-1, 0, 0, 1])
    # the kerbs: a lit top, a face in shade
    for (y0, up) in ((KERB, 0), (FAR, 1)):
        q = (xs + 11 * up) % 62 < 1
        a[y0:y0 + 3] = Y.rgb(WLK[5] if not up else WLK[4])
        a[y0 + 3:y0 + 6] = Y.rgb(WLK[1] if not up else WLK[4])
        a[y0:y0 + 6][q[y0:y0 + 6]] = Y.rgb(WLK[1])
        if not up:
            a[y0 + 6:y0 + 8] = Y.rgb(TAR[0])
    # tar: one long calm surface, the wheels' two paths a shade lighter, a patch, cracks
    tar = (ys >= ROAD + 2) & (ys < FAR)
    t = field(w, h, 120, 66 + sd) * 1.6 + ndi.uniform_filter1d(field(w, h, 9, 67 + sd), 41, axis=1) * 1.2
    a[tar] = Y.rgb(TAR[3])
    a[tar & (t < -.3)] = Y.rgb(M(TAR[3], TAR[2], .4))
    wh = np.minimum.reduce([np.abs(ys - q) for q in (410, 434, 474, 498)]) + field(w, h, 60, 68 + sd) * 5 < 5
    a[tar & wh] = Y.rgb(M(TAR[3], TAR[4], .35))
    a[tar & wh & (ndi.uniform_filter1d(field(w, h, 9, 69 + sd), 61, axis=1) > .05)] = Y.rgb(M(TAR[3], TAR[4], .7))
    for q in range(90):                                                                                  # grit, only where no wheel goes
        x, y = int(rng.integers(4, w - 4)), int(rng.integers(ROAD + 4, FAR - 2))
        if not wh[y, x]:
            a[y, x:x + int(rng.integers(1, 3))] = Y.rgb(TAR[5] if q % 3 else TAR[1])
    for q in range(-1, 9):                                                                                # the middle line, a good deal of it gone
        x0 = 40 + q * 104
        s = (xs >= x0) & (xs < x0 + 46) & (np.abs(ys - 453) < 1.6) & (field(w, h, 4, 70 + sd) + .5 * field(w, h, 2, 71 + sd) > -.12)
        a[s & tar] = Y.rgb('#a08848')
        a[s & tar & (ys < 452.5)] = Y.rgb('#bda35a')
    pt = (xs > 520) & (xs < 610) & (ys > 462 + field(w, h, 11, 72 + sd) * 3) & (ys < 494)
    a[pt & tar] = Y.rgb(TAR[2])
    a[pt & tar & ~np.roll(pt, 1, 0)] = Y.rgb(TAR[1])
    for (x, y, n, s) in ((160, 396, 90, 4), (300, 480, 120, 5), (640, 410, 70, 6), (610, 398, 30, 7)):
        r = np.random.default_rng(600 + s + sd)
        X, V = float(x), float(y)
        for q in range(n):
            if 0 <= X < w and tar[int(V), int(X)]:
                a[int(V), int(X)] = Y.rgb(TAR[1])
            X, V = X + r.choice([1, 1, 0]), V + r.choice([-1, 0, 1, 1])
    fringe(a, hard & (ys < 310), rng)
    im = Image.fromarray(a).convert('RGBA')
    L = clumps(p, ((90, 268, 280, 292, .8, 9), (560, 262, 800, 292, .8, 9)), hard | (np.abs(xs - 416) < 130) & (ys > 200) & (ys < 300), 620 + sd)
    L += blown(((200, 390, 120, 5, 34), (610, 389, 90, 5, 22), (430, 392, 60, 4, 8), (210, 290, 90, 26, 26), (660, 280, 100, 28, 26), (300, 330, 60, 16, 7), (720, 340, 60, 20, 8), (560, 304, 16, 5, 9)), 63 + sd, w, h)
    for (_, t, x, y) in sorted(L, key=lambda q: q[0]):
        paste(im, t, x, y)
    return im


def ground_square(p):
    w, h = p.w, p.h
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    rng = np.random.default_rng(71)
    cx, cy = p.x0, p.y0 - 30
    wob = field(w, h, 26, 72) * 9 + field(w, h, 9, 73) * 3
    x0, y0 = p.at(139.4, 36.0)
    x1, y1 = p.at(160.6, 49.4)
    r = 40
    dx, dy = np.maximum(np.maximum(x0 + r - xs, xs - x1 + r), 0), np.maximum(np.maximum(y0 + r - ys, ys - y1 + r), 0)
    hard = np.hypot(dx, dy) + wob < r
    hard |= (np.abs(xs - cx) + wob * .7 < 60) & (ys < cy)                                                     # the way in from Main Street
    a = grass(p, hard, 710)
    k = setts(w, h, 74)
    lay(a, hard, k, SET, 75, broad=120, joint=.55, chip=.30, moss=.20)
    # where the town has walked for a century the joints are nearly gone: in from the street, round the fountain and between the tables
    wk = np.zeros((h, w))
    for pts, q in (([(480, 0), (480, 110), (400, 190), (392, 262), (480, 300), (570, 262), (566, 190), (480, 110)], 24), ([(160, 318), (800, 318)], 20), ([(160, 420), (800, 420)], 14), ([(408, 300), (408, 560)], 13), ([(552, 300), (552, 560)], 13)):
        d, _, _ = Q2.seg(pts, xs, ys, 1.0)
        wk = np.maximum(wk, np.clip(1.4 - d / q, 0, 1))
    wk += field(w, h, 30, 76) * .7 + field(w, h, 8, 77) * .35
    c = a.astype(float)
    s = hard & (wk > .62)
    sm = np.array(Y.rgb(SET[4]), float)
    c[s] = c[s] * .52 + sm * .48
    s2 = hard & (wk > .98)
    c[s2] = c[s2] * .72 + sm * .28
    a = (np.round(c / 6) * 6).clip(0, 255).astype(np.uint8)
    # a ring of dressed kerb about the fountain, two courses, and the gutter that took its water
    for (rx, ry, R, n) in ((84, 42, 5, 30), (75, 36, 4, 26)):
        e = np.hypot((xs - cx) / rx, (ys - cy) / ry)
        ring = (e < 1) & (e > 1 - R * 1.7 / rx)
        ang = np.degrees(np.arctan2((ys - cy) / ry, (xs - cx) / rx)) % 360
        kq = np.floor(ang / (360 / n)).astype(int)
        own = np.random.default_rng(78).random(n + 1)[kq]
        a[ring] = Y.rgb(SET[4])
        a[ring & (own > .6)] = Y.rgb(M(SET[4], SET[5], .5))
        a[ring & (own < .25)] = Y.rgb(SET[3])
        a[ring & (kq != np.roll(kq, 1, 1))] = Y.rgb(SET[1])
        a[ring & ~np.roll(ring, -1, 0)] = Y.rgb(SET[1])
        a[ring & ~np.roll(ring, 1, 0)] = Y.rgb(M(SET[4], SET[5], .7))
    fringe(a, hard, rng, .42)
    im = Image.fromarray(a).convert('RGBA')
    L = clumps(p, ((0, y0 - 6, 390, y0 + 6, .8, 9), (560, y0 - 6, 960, y0 + 6, .8, 9), (x0 - 10, 150, x0 + 6, 560, .8, 8), (x1 - 6, 150, x1 + 10, 560, .8, 8), (120, y1, 840, y1 + 12, .8, 8)), hard, 720)
    L += blown(((230, 200, 90, 26, 34), (720, 196, 90, 26, 26), (418, 250, 30, 12, 14), (546, 252, 30, 10, 8), (180, 292, 40, 8, 10), (770, 300, 60, 26, 14), (336, 398, 70, 14, 7), (640, 500, 80, 14, 9), (300, 520, 80, 20, 9), (480, 440, 90, 8, 5)), 73, w, h)
    for (_, t, x, y) in sorted(L, key=lambda q: q[0]):
        paste(im, t, x, y)
    return im


_G = {}


def GROUND(p):
    if p.name not in _G:
        _G[p.name] = (ground_store if p is ST else ground_square)(p)
    return _G[p.name].copy()


# ---------------------------------------------------------------- shade and light
FEET = {'lamp': 5, 'oak': 9, 'fountain': 14, 'her': 4, 'man': 4, 'goods': 0, 'lanterns': 6, 'table': 22, 'form': 6, 'bench': 9, 'stall': 12, 'board': 6, 'bush': 8}
HOUSE = {'store': (14, 274)}                                                                         # the houses: their walls, left and right, for the shade they throw
LONG = {'oak': 40, 'store': 44, 'fountain': 16, 'table': 8, 'form': 4, 'stall': 26, 'lanterns': 14, 'bush': 10}


def shadows(p, sky, who=True):
    """one layer, so none adds up: each foot drawn out to the right and a little down; longer when the sun is low"""
    lay_ = np.zeros((p.h, p.w), np.uint8)
    k, slope, al = {'day': (1, .34, 84), 'dusk': (1.7, .16, 64), 'night': (.5, .34, 84)}[sky]
    for (n, y, c, x, yy) in rows(p, sky, who):
        ft = FEET.get(n, 7)
        if not ft:
            continue
        m = c.m
        h = int(y - yy)
        b = m.copy()
        b[:max(0, h - ft + 1)] = False
        b[h + 1:] = False
        if n in HOUSE:
            b = np.zeros_like(m)
            b[h - 74:h - 2, HOUSE[n][0]:HOUSE[n][1]] = True
        top = h - np.nonzero(m)[0].min()
        L = int(LONG.get(n, np.clip(top * .42, 5, 44)) * k)
        S = np.zeros((m.shape[0] + 80, m.shape[1] + 90), bool)
        for q in range(L + 1):
            S[int(round(q * slope)):, q:][:m.shape[0], :m.shape[1]] |= b
        if n in ('table', 'form', 'bench', 'stall'):                                                          # the dark right under it
            x_ = np.nonzero(b.any(0))[0]
            S[h - (18 if n in ('table', 'stall') else 5):h + 2, x_.min() + 3:x_.max() - 2] = True
        if n in HOUSE:
            S = ndi.gaussian_filter(S.astype(float), 3) > .5
        d = ndi.distance_transform_edt(S)
        A = np.where(S, np.where(d <= 1, al // 3, np.where(d <= 2, al * 2 // 3, al)), 0).astype(np.uint8)
        Y0, X0 = max(0, yy), max(0, x)
        A = A[Y0 - yy:, X0 - x:][:p.h - Y0, :p.w - X0]
        if A.size:
            t = lay_[Y0:Y0 + A.shape[0], X0:X0 + A.shape[1]]
            np.maximum(t, A, out=t)
    return np.dstack([np.full((p.h, p.w), 38), np.full((p.h, p.w), 26), np.full((p.h, p.w), 44), lay_]).astype(np.uint8)


def compose(p, sky='day', who=True):
    im = GROUND(p)
    im.alpha_composite(Image.fromarray(shadows(p, sky, who)))
    fr = np.zeros((p.h, p.w))
    for (n, y, c, x, yy) in sorted(rows(p, sky, who), key=lambda r: r[1]):
        paste(im, I(c), x, yy)
        t = Image.new('RGBA', (p.w, p.h))
        paste(t, I(c), x, yy)
        fr[np.asarray(t)[..., 3] > 0] = y
    return im, fr


def lights(p, sky):
    """(x, the ground under it, how high, how wide, how deep, how strong)"""
    A = []
    for (n, y, c, x, yy) in rows(p, sky, False):
        if n == 'lamp' and p is SQ:
            A.append((x + F.LAMPX, y, 72, 104, 54, .92))
        elif n == 'store':
            A += [(p.x0 - 74, y - 6, 60, 108, 66, .74), (p.x0 + 73, y - 6, 60, 108, 66, .74), (p.x0, y - 8, 74, 92, 78, .86)]
        elif n == 'lanterns' and sky == 'dusk':
            A.append((x + 82, y - 20, 96, 96, 50, 1.2))
        elif n == 'table' and sky == 'dusk':
            A.append((x + 64, y - 48, 8, 86, 46, .84))                                                 # the candles stand toward the back edge, so what they throw on the stones lies behind it
    return A


UNLIT = {'store': ('store', lambda: T.store()), 'lamp': ('lamp', lambda: F.lamp()), 'lanterns': ('lanterns', lambda: T.lanterns()), }


BURN = {}                                                                                                # a lamp turned down, in one place: (place, piece): how bright
EMIT = {}                                                                                                # where a piece says itself which of its pixels burn


def moon(p, sky, who):
    e, k = np.zeros((p.h, p.w, 3), np.float32), np.zeros((p.h, p.w), np.float32)
    for (n, y, c, x, yy) in sorted(rows(p, sky, who), key=lambda r: r[1]):
        if n == 'lamp' or n in HOUSE:
            c = piece(*UNLIT[n])
        a, m = Z.moon(c, 1.0), c.m
        t, w = Image.new('RGBA', (p.w, p.h)), Image.new('RGBA', (p.w, p.h))
        paste(t, Image.fromarray(np.dstack([a[..., :3], np.where(m, 255, 0)]).astype(np.uint8)), x, yy)
        paste(w, Image.fromarray(np.dstack([a[..., 3]] * 3 + [np.where(m, 255, 0)]).astype(np.uint8)), x, yy)
        t, w = np.asarray(t), np.asarray(w)
        h = t[..., 3] > 0
        e[h] = t[h][:, :3] / 255
        k[h] = w[h][:, 0] / 255 * (.34 + .66 * np.clip((y - 180) / 320, 0, 1)) * (.7 if n == 'oak' or n in HOUSE else 1)
    return e, k


def grade(p, c, sky, who=True):
    base, fr = c
    if sky == 'day':
        return base.convert('RGB')
    a = np.asarray(base.convert('RGB')).astype(np.float32) / 255
    ys, xs = np.mgrid[0:p.h, 0:p.w].astype(float)
    L = np.zeros((p.h, p.w))
    rough = field(p.w, p.h, 2, 72) * .035
    for (x, y, hi, rx, ry, k, *more) in lights(p, sky):
        more = more[0] if more else {}
        r = np.hypot((xs - x) / rx, (ys - y - 4) / ry) + rough * (0 if more.get('soft') else 1)
        q = np.floor(np.clip(1.04 - r, 0, 1) ** 1.25 * 16) / 16 if not more.get('soft') else np.clip(1 - r, 0, 1) ** 1.6                       # soft: no edge to its pool at all
        near = np.exp(-((np.hypot(xs - x, (ys - y + hi) * .9)) / (rx * .56)) ** 1.5) * np.exp(-(np.abs(fr - y) / 60.0) ** 2) * (fr > 0)
        if 'under' in more:                                                                              # it hangs under a roof, and can't light the top of it
            near = near * (more['under'](ys, xs) if callable(more['under']) else ys > more['under'])
        L = np.maximum(L, k * np.where(fr > 0, np.maximum(near * .9, q * .62 * (np.abs(fr - y) < 52)), q * .80))
    if p is ST:                                                                                          # what the windows throw on the boards, and on the goods set out there
        f = np.clip((ys - (p.y0 - T.TF + T.WF - 26)) / 26, 0, 1) * np.clip(1.25 - (ys - (p.y0 - T.TF + T.WF)) / 52, 0, 1)
        for (x, wd) in ((p.x0 - 74, 40), (p.x0, 22), (p.x0 + 72, 40)):
            q = f * np.clip(1.3 - np.abs(xs - x) / wd, 0, 1) * (np.abs(fr - p.y0) < 1)
            L = np.maximum(L, np.floor(q * .78 * 12) / 12)
    L = L[..., None]
    lum = (a @ np.array([.299, .587, .114]))[..., None]
    warm = (a * .40 + lum * .60) * np.array([1.08, .76, .42]) * L * 1.12
    if sky == 'dusk':                                                                                    # the sun is down behind the hall: plum in the shade, a last rose on whatever looks up
        o = (a * .80 + lum * .20) * np.array([.56, .43, .55]) + (a * .62 + lum * .38) * np.array([1.08, .76, .42]) * L * 1.12 * .92
    else:
        o = warm + Q3.moon_crisp(a, np.zeros((p.h, p.w), int)) * 1.42
        e, k = moon(p, sky, who)
        o = 1 - (1 - np.clip(o, 0, 1)) * (1 - e * (k * (1 - np.clip(L * 2.6, 0, 1)[..., 0]))[..., None])
    g = np.zeros((p.h, p.w, 4), np.float32)
    for (n, y, c, x, yy) in sorted(rows(p, sky, who), key=lambda r: r[1]):                                      # what burns shows whatever the hour, unless something stands before it
        t = Image.new('RGBA', (p.w, p.h))
        paste(t, I(c), x, yy)
        t = np.asarray(t).astype(np.float32) / 255
        g[t[..., 3] > 0] = 0
        if n in UNLIT or n == 'table' and sky == 'dusk':
            u = piece(*UNLIT[n]) if n != 'table' else None
            if n == 'lanterns' and c is _C.get('lanterns_b_lit'):
                u = piece('lanterns_b', lambda: T.lanterns(False, 1))
            if u is c:
                continue
            q = Y.Cv(c.w, c.h)
            k = ((c.a != u.a).any(-1) if u is not None else np.arange(c.h)[:, None] < 16) & (c.a[..., 0].astype(int) > c.a[..., 2].astype(int) + 30) & c.m       # of a table only the flames burn
            if n in EMIT:
                k &= EMIT[n]
            for b in T.BRK + T.DCK:                                                                       # brick and boards only catch the light, they don't give it
                k &= ~(c.a[..., :3] == np.array(Y.rgb(b))).all(-1)
            q.a[k] = c.a[k]
            if (p.name, n) in BURN:
                q.a[k, :3] = (q.a[k, :3] * BURN[p.name, n]).astype(np.uint8)
            t = Image.new('RGBA', (p.w, p.h))
            paste(t, I(q), x, yy)
            t = np.asarray(t).astype(np.float32) / 255
            g = np.where(t[..., 3:] > 0, t, g)
    al = g[..., 3:]
    o = o * (1 - al) + g[..., :3] * al
    bl = ndi.gaussian_filter(g[..., :3] * al, (8, 8, 0)) * .45
    o = 1 - (1 - np.clip(o, 0, 1)) * (1 - bl * np.array([1, .72, .38]))
    return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8))


NIGHTF = (300, 88, 940, 448)                                                          # at night we stand further along, by the lamp


def frame(p, sky):
    return NIGHTF if p is SQ and sky == 'night' else p.frame


def view(p, sky='day', who=True):
    return grade(p, compose(p, sky, who), sky, who)


def show(out):
    os.makedirs(out, exist_ok=True)
    for p, sk in ((ST, ('day', 'night')), (SQ, ('day', 'dusk', 'night'))):
        for s in sk:
            view(p, s).crop(frame(p, s)).save(os.path.join(out, '%s_%s.png' % (p.name, s)))


# ---------------------------------------------------------------- the checks
def pieces():
    """every piece by its export name: (canvas, foot, what it is)"""
    P = {'store': (T.store(), (T.MID, T.TF), "the foot point is the middle of the door's steps, at the boardwalk's front edge"), 'store_lit': (T.store(True), (T.MID, T.TF), 'the shop lit, and one room above it')}
    c = T.fountain()
    P['fountain'] = (c, (66, foot(c)), 'dry; its middle is 30 px above the foot row')
    for v in range(3):
        for two in (False, True):
            if v or not two:                                                                              # the second cream one is the ringed one
                P['table_laid_' + 'abc'[v] + '2' * two] = (T.table('laid', v, False, two), (64, 70), 'the supper; candles out')
                P['table_lit_' + 'abc'[v] + '2' * two] = (T.table('lit', v, False, two), (64, 70), 'candles burning; the cloth is drawn with their light already on it')
    for q in ('laid', 'lit'):
        P['table_%s_ringed' % q] = (T.table(q, 0, True, True), (64, 70), 'the ONE table with a place not laid: the middle one of the near row, the second seat on its near side, as the board has it ringed')
    for v in range(3):
        P['table_bare_' + 'abc'[v]] = (T.table('bare', v), (64, 70), '108 px long; the night after')
    P['form'] = (T.form(), (60, 20), 'the bench for it: one with its foot row 42 px above the table\'s, one 14 px below')
    for q in (0, 1):
        for v in (0, 1):
            P['lanterns' + '_b' * v + '_lit' * q] = (T.lanterns(bool(q), v), (82, 122), 'poles 72 px each side of the foot point; two strings side by side share a pole; use both kinds, side by side')
    P['chalkboard'] = (T.chalkboard(), (38, 78), 'SUPPER, the six tables, one place ringed')
    P['stall_apples'], P['stall_squash'] = (T.stall(), (54, 104), ''), (T.stall('squash'), (54, 104), '')
    P['memorial'] = (T.memorial(), (28, 110), 'the plate can be read but no name is on it')
    for n, f in (('barrel', lambda: T.barrel(0)), ('barrel_apples', lambda: T.barrel(1)), ('crate_apples', T.crate), ('crate_potatoes', lambda: T.crate('potatoes')), ('sacks', T.sacks), ('pumpkins', T.pumpkins), ('planter', T.planter),
                 ('hydrant', T.hydrant)):
        c = f()
        b = np.nonzero(c.m)
        P[n] = (c, (int(b[1].min() + b[1].max()) // 2, foot(c)), '')
    return P


FRAMES = ((ST, 'day'), (ST, 'night'), (SQ, 'day'), (SQ, 'dusk'), (SQ, 'night'))


def check():
    R = []

    def t(ok, s):
        R.append(bool(ok))
        print(('ok    ' if ok else 'FAIL  ') + s)
    P, P2 = pieces(), pieces()
    t(all((P[n][0].a == P2[n][0].a).all() for n in P), '%d pieces, drawn twice, the same to the pixel' % len(P))
    bad, out = [], Y.rgb(F.OUT)
    for n, (c, ft, _) in P.items():
        m = c.m
        if not (0 <= ft[0] < c.w and 0 <= ft[1] < c.h):
            bad.append(n + ' foot')
        if set(np.unique(c.a[..., 3])) - {0, 255}:
            bad.append(n + ' alpha')
        for q, e in (('top', c.a[0][m[0]]), ('left', c.a[:, 0][m[:, 0]]), ('right', c.a[:, -1][m[:, -1]]), ('foot', c.a[-1][m[-1]])):
            if len(e) and (e[:, :3] != np.array(out)).any():
                bad.append(n + ' cut at the ' + q)
        e = Y.edge(m)
        e[ft[1] - 8:] = False
        s = (c.a[e][:, :3] == np.array(out)).all(1).mean()
        if s < .93:
            bad.append('%s outline %.2f' % (n, s))
    t(not bad, 'feet, alpha, outlines, nothing cut off: %s' % (bad or 'all'))
    q = {n: len(np.unique(c.a[c.m][:, :3], axis=0)) for n, (c, _, _) in P.items()}
    big = {n: k for n, k in q.items() if k > (74 if n[:5] == 'store' else 40)}
    t(not big, 'colours in a piece: most %s, the store %d and %d lit %s' % (max((k, n) for n, k in q.items() if n[:5] != 'store'), q['store'], q['store_lit'], big or ''))
    l = sorted(((CY.lone(c), n) for n, (c, _, _) in P.items()), reverse=True)
    t(l[0][0] < .12, 'lone pixels: most %.3f %s, %.3f %s' % (l[0] + l[1]))
    lum = CY.lum
    # one big lit mass, one big shaded one
    rs = []
    for n, (x0, x1, x2, x3), (y0, y1) in (('store', (20, 100, 200, 270), (40, 88)), ('fountain', (8, 40, 92, 124), (84, 110)), ('barrel', (3, 14, 22, 33), (10, 30)), ('stall_apples', (12, 50, 66, 100), (8, 24))):
        c = P[n][0]
        L, m = lum(c.a), c.m
        a, b = L[y0:y1, x0:x1][m[y0:y1, x0:x1]].mean(), L[y0:y1, x2:x3][m[y0:y1, x2:x3]].mean()
        rs.append((n, a, b))
    t(all(a > b + 9 for _, a, b in rs), 'lit side against dark side: ' + ', '.join('%s %.0f %.0f' % q for q in rs))
    # the places
    x = np.nonzero(P['store'][0].m)[1]
    lo, hi = ST.pc(ST.x0 - T.MID + x.min(), 0)[0], ST.pc(ST.x0 - T.MID + x.max(), 0)[0]
    t(lo > 104 + 4.5 and hi < 128 - 4.5, 'the store stands on its own lot: %.1f to %.1f, the neighbours at 104 and 128' % (lo, hi))
    way = [n for (n, y, c, X, yy) in rows(ST, 'day', False) if n != 'store' and n != 'goods' and y > ST.y0 - 6 and X < ST.x0 + 24 and X + c.w > ST.x0 - 24]
    gd = [n for (n, X, y) in GOODS if abs(X - T.MID) < 40]
    t(not way and not gd, 'nothing stands before the door: %s' % ((way + gd) or 'clear'))
    A = [(X + 10, X + 117) for (n, y, c, X, yy) in rows(SQ, 'day', False) if n == 'table']
    A = sorted(set(A))
    gaps = [b[0] - a[1] for a, b in zip(A, A[1:])]
    t(len(A) == 3 and min(gaps) >= 32, 'three tables a row, a pace between them: %s px' % gaps)
    rw = {n: (X, yy, c, y) for (n, y, c, X, yy) in rows(SQ, 'day', False) if n in ('board', 'fountain')}
    hid = {}
    for k, (X, yy, c, y) in rw.items():
        f = np.zeros((SQ.h, SQ.w), bool)
        f[yy + (12 if k == 'board' else 0):yy + (56 if k == 'board' else c.h), X:X + c.w] = c.m[(12 if k == 'board' else 0):(56 if k == 'board' else c.h)]
        o = np.zeros_like(f)
        for (n, y2, c2, X2, yy2) in rows(SQ, 'day', False):
            if y2 > y:
                im = Image.new('RGBA', (SQ.w, SQ.h))
                paste(im, I(c2), X2, yy2)
                o |= np.asarray(im)[..., 3] > 0
        hid[k] = float((f & o).sum() / f.sum())
    a, b = T.table('laid', 0, False, True), T.table('laid', 0, True, True)
    PL = [(x + u - 2, y, x + u + 11, y + 7) for x in T.PLACES for (y, u) in ((20, 0), (40, 3))]
    on = []
    for v in range(3):
        for two in (0, 1):
            for (n, x, f_) in T.SPREAD[v][two]:
                G = T.FOOD[n][0].strip('\n').split('\n')
                on += ['%s on %d.%d' % (n, v, two) for (x0, y0, x1, y1) in PL if x <= x1 and x + max(map(len, G)) - 1 >= x0 and f_ - len(G) <= y1 - 1 and f_ - 1 >= y0]
    t(not on and all(T.SPREAD[v][0] != T.SPREAD[v][1] for v in range(3)), 'no food stands on a plate or in a place, and no two tables are laid alike: %s' % (on or 'clear'))
    df = np.nonzero((a.a != b.a).any(-1))
    t(df[1].min() > T.PLACES[1] and df[1].max() < T.PLACES[2] + 3 and df[0].min() > 34 and sum(r[2] is _C.get('table_laid02g') for r in rows(SQ, 'day', False)) == 1, 'one table in the square, and only one, has a place not laid: px %d-%d' % (df[1].min(), df[1].max()))
    po = [r[3] + q for r in rows(SQ, 'day', False) if r[0] == 'lanterns' and r[1] < 400 for q in (10, 154)]
    st = [(r[0], r[3] + int(np.nonzero(r[2].m)[1].min()), r[3] + int(np.nonzero(r[2].m)[1].max())) for r in rows(SQ, 'day', False) if r[0] in ('crate', 'barrel')]
    t(all(q < a - 5 or q > b + 5 for q in po for _, a, b in st), 'the lantern poles stand clear of the crate and the barrel')
    lk = {f[:-4]: int((np.asarray(Image.open(os.path.join(HERE, 'locked', 'town_goods_r1', f))) != P[f[:-4]][0].a).any(-1).sum()) for f in sorted(os.listdir(os.path.join(HERE, 'locked', 'town_goods_r1')))}
    t(not any(lk.values()), 'the goods that passed are as they passed: %s' % lk)
    t(max(hid.values()) < .02, 'nothing hangs over the chalk board or the fountain: ' + ', '.join('%s %.3f' % q for q in hid.items()))
    v = {(p.name, s): lum(view(p, s)) for p, s in FRAMES}
    d = v['store', 'day']
    wk, tr = d[340:372, 300:360].mean(), d[440:510, 300:500].mean()
    t(wk > tr + 28, 'the footway %.0f, the road %.0f' % (wk, tr))
    n_ = v['store', 'night']
    wn, gr, pv, yard_ = n_[ST.y0 - T.TF + 160:ST.y0 - T.TF + 180, ST.x0 - 88:ST.x0 - 46].mean(), n_[80:120, 130:180].mean(), n_[306:330, 380:450].mean(), n_[440:500, 380:450].mean()
    t(wn > 110 and pv > 2 * yard_ and gr < 24, 'the store at night: its windows %.0f, the footway before it %.0f, the road %.0f, the grass behind %.0f' % (wn, pv, yard_, gr))
    k = v['square', 'dusk']
    tb, st_ = k[SQ.at(150, 42.4)[1] - 44:SQ.at(150, 42.4)[1] - 24, 440:520].mean(), k[SQ.at(150, 42.4)[1] + 22:SQ.at(150, 42.4)[1] + 36, SQ.at(152.2, 0)[0] - 8:SQ.at(152.2, 0)[0] + 8].mean()                      # the stones no candle reaches, before the tables
    q = np.asarray(view(SQ, 'dusk', False).convert('RGB')).astype(float)
    cl = [q[SQ.at(x, 42.4)[1] - 30:SQ.at(x, 42.4)[1] - 23, SQ.at(x, 42.4)[0] + 24:SQ.at(x, 42.4)[0] + 47].reshape(-1, 3).mean(0) for x in TX]          # the same patch of each cloth
    ap = min(np.abs(cl[a] - cl[b]).max() for a, b in ((0, 1), (0, 2), (1, 2)))
    x, y = SQ.at(145.5, 40.9)
    la = q[y - 122 + 36:y - 122 + 48, x - 5:x + 6] @ np.array([.299, .587, .114])
    t(tb > 1.35 * st_ and la.mean() > 1.4 * tb and ap > 14, 'at dusk the lanterns %.0f, the tables %.0f, the stones %.0f; the three cloths at least %.0f apart' % (la.mean(), tb, st_, ap))
    c = P['fountain'][0]
    fo = np.percentile(lum(c.a)[c.m], 60)                                                              # its stone, without the pit and the lines
    g = lum(np.asarray(GROUND(SQ)))
    t(fo - g[330:350, 200:760].mean() > 18, 'the fountain %.0f is paler than the setts %.0f' % (fo, g[330:350, 200:760].mean()))
    for p, box in ((ST, (120, 20, 700, 250)), (SQ, (180, 260, 800, 520))):
        r = Q2.repeats(GROUND(p).crop(box))
        r = r[0] if isinstance(r, tuple) else r
        t(r < .35, "the %s's ground repeats itself at most %.2f" % (p.name, r))
    print('%d ok, %d failed' % (sum(R), len(R) - sum(R)))
    return all(R)


# ---------------------------------------------------------------- for the builder
def STATE(n):
    return 'passed' if n.startswith('lanterns') or n in ('barrel', 'barrel_apples', 'crate_apples', 'crate_potatoes', 'sacks', 'pumpkins') else 'stand-in'


def export(out):
    os.makedirs(out, exist_ok=True)
    J = {'about': "Coyle's store on Main Street and the square, after the critics' two rounds. state: 'passed' is adopted, 'stand-in' goes in behind ?v3=1. 1 px = 1 game px, 32 px a pace. foot = the point that stands at (x, z). Places are in the valley's own paces.", 'pieces': {}, 'place': {}}
    for n, (c, ft, note) in pieces().items():
        I(c).save(os.path.join(out, n + '.png'))
        Image.fromarray(Z.moon(c, 1.0)).save(os.path.join(out, n + '_moon.png'))
        J['pieces'][n] = {'src': n + '.png', 'moon': n + '_moon.png', 'w': c.w, 'h': c.h, 'foot': list(ft), 'state': STATE(n), **({'note': note} if note else {})}
    B = J['pieces']
    for n in ('store', 'store_lit'):
        B[n]['box'] = [-129, -90, 128, -32]
        B[n]['boardwalk'] = {'box': [-137, -32, 137, 0], 'posts_px': [[-111, -10], [-37, -10], [37, -10], [111, -10]], 'note': 'she can walk on it, in from the steps'}
        B[n]['light'] = [[-74, -60], [0, -70], [73, -60]]
    B['fountain']['box'] = [-60, -48, 60, 0]
    for n in B:
        if n.startswith('table'):
            B[n]['box'] = [-54, -20, 54, 0]
        elif n.startswith('stall'):
            B[n]['box'] = [-48, -14, 48, 0]
    names = {'oak': 'the yard\'s oak', 'bush': 'the yard\'s bush', 'lamp': 'lamp_post (the churchyard\'s)', 'bench': 'parkbench'}
    RW = {p: rows(p, 'day', False) for p in (ST, SQ)}
    ids = {id(v): k for k, v in _C.items()}

    def named(n, c):
        k = ids.get(id(c), '')
        if n == 'table':                                                                                 # which cloth stands where, and which one has the place not laid
            return 'table_laid_ringed' if k.endswith('g') else 'table_laid_' + 'abc'[int(k[10])] + k[11:]
        if n == 'lanterns':
            return k
        return {'barrel1': 'barrel_apples'}.get(k, k) if n in ('barrel', 'crate', 'stall') else names.get(n, n)
    for p in (ST, SQ):
        J['place'][p.name] = [[named(n, c)] + p.pc(x + ox, y) for (n, y, c, x, yy) in RW[p] if n != 'goods' for ox in [c.w / 2]]
        GROUND(p).convert('RGB').save(os.path.join(out, 'ground_%s.png' % p.name))
    J['place']['porch_goods_px'] = {'from': "the store's foot point: middle of the piece, its foot row", 'at': [[{'barrel1': 'barrel_apples'}.get(n, n), x - T.MID, y - T.TF] for n, x, y in GOODS], 'draw': 'right after the store, before anyone in front of it'}
    J['ground'] = {'pictures': {'ground_store.png': {'pace': [ST.ox, ST.oz], 'at_px': [ST.x0, ST.y0]}, 'ground_square.png': {'pace': [SQ.ox, SQ.oz], 'at_px': [SQ.x0, SQ.y0]}}, 'footway': WLK, 'road': TAR, 'setts': SET,
                   'how': 'town.flags(), town.setts() and town.lay(): broad breadths of tone first, each stone a little its own, joints that come and go'}
    B['lanterns_lit']['pool'] = B['lanterns_b_lit']['pool'] = {'at_px': [0, -20], 'half_width_px': 96, 'half_depth_px': 50, 'strength': 1}
    for n in B:
        if n.startswith('table_lit'):
            B[n]['pool'] = {'at_px': [0, -48], 'half_width_px': 86, 'half_depth_px': 46, 'strength': .84, 'note': 'on the stones BEHIND the table: the candles stand toward its back edge'}
    J['place']['tables_by_hour'] = 'day: table_laid_*; dusk: table_lit_* with the same letter (table_lit_ringed for table_laid_ringed); after the supper: table_bare_*'
    J['light'] = {'off_at_night': {'lamps': [[107.4, 22.5], [121.6, 22.5]], 'note': 'the paces they stand at in valley3.js; my picture has the second at 125.3, clear of the porch', 'why': "the two street lamps by the store are out at night, so the store is the lit place"}, 'how': 'town.lights() gives every source: x, the ground under it, its height, how wide and deep its pool, how strong. town.grade() is dusk and night'}
    json.dump(J, open(os.path.join(out, 'town.json'), 'w'), indent=1)
    miss = [f for q in B.values() for f in (q['src'], q['moon']) if not os.path.exists(os.path.join(out, f))]
    assert not miss, miss
    print('%d pieces, %d files' % (len(B), len(os.listdir(out))))


if __name__ == '__main__':
    if sys.argv[1] == 'show':
        show(sys.argv[2])
    elif sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    else:
        export(sys.argv[2])
