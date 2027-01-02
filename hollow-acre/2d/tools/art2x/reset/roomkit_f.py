"""roomkit_f.py: what every room is built of, so that a new room is mostly its own furniture. Walls, floors, windows, doors, the band the room is cut by, sun, wear, rugs, lamps
and a few things that stand on shelves. 1 art px = 1 game px, 32 px a pace; the floor's far left corner is at (12, 100); the picture is 32 w + 24 by 32 d + 112.
The light comes from the upper left. A ramp is five colours, dark to light. rooms.py stands a room up, checks it and writes it out.

A back wall can step forward: wall(...) takes x0, x1 in paces and z, how far its foot stands into the room; over it the ceiling is boarded, with its joists.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import cabin_f as C
import store_f as ST
import rest_f as RF

Cv, M, OUT, grid, rect, ell, shades, IRN, BRS, TIN, W, TIM, SKY = C.Cv, C.M, C.OUT, C.grid, C.rect, C.ell, C.shades, C.IRN, C.BRS, C.TIN, C.W, C.TIM, C.SKY
poly, say = ST.poly, RF.say
can, jar, bottle, box_, lamp = ST.can, ST.jar, ST.bottle, ST.box_, ST.lamp
OAKS = ['#3a2018', '#5a3422', '#7c4c30', '#a06a42', '#c08c5c', '#deb482']                     # furniture, honey brown
WAL = ['#2a1614', '#45261e', '#61382a', '#7e4c38', '#9a654a', '#b98662']                       # furniture, dark
CRM = ['#a89470', '#cdbb94', '#e2d3b0', '#f3e9cf', '#fdf8e8']
FLM = ('#fff6d0', '#ffd66c', '#f09a34')
RED, BLU, MUS, SGE, PLU = ['#6e2424', '#a23a30', '#cc6048'], ['#2c4258', '#466784', '#7396ae'], ['#8a5f1e', '#c08a30', '#e3b858'], ['#40543a', '#66804f', '#93a870'], ['#4a2c48', '#724868', '#9a7090']
X0, Y0 = 12, 100


def px_(p):
    return X0 + int(round(p * 32))


def room(wp, dp):
    """an empty picture for a room of wp x dp paces, all outside yet"""
    c = Cv(wp * 32 + 24, dp * 32 + 112)
    c.r(0, 0, c.w - 1, c.h - 1, '#000000')
    return c


def floormask(c):
    return rect(c.w, c.h, X0, Y0, c.w - 13, c.h - 13)


# ---------------------------------------------------------------- floors
def planks(c, k, K, seed=5, hs=(11, 12, 10, 12, 11), long=(56, 118), nails=True):
    """boards running across: two close tones, one dark seam, short grain. K: five colours"""
    rng = np.random.default_rng(seed)
    ys, xs = grid(c.w, c.h)
    y, i = Y0, 0
    while y < c.h - 12:
        n = hs[i % len(hs)]
        x = X0 - int(rng.integers(0, 60))
        while x <= c.w - 13:
            L = int(rng.integers(*long))
            b = rect(c.w, c.h, max(0, x), y, x + L - 1, y + n - 1) & k
            c.on(b, (K[2], M(K[1], K[2], .5), M(K[2], K[3], .35))[int(rng.integers(0, 3))])
            c.on(b & (ys == y), M(K[2], K[3], .7))
            for _ in range(3):
                a, d = x + int(rng.integers(4, L - 16)), y + int(rng.integers(2, n - 2))
                c.on(rect(c.w, c.h, max(0, a), d, a + int(rng.integers(6, 20)), d) & k, M(K[1], K[2], .35))
            c.on(rect(c.w, c.h, max(0, x), y, max(0, x), y + n - 1) & k, K[0])
            if nails and L > 70:
                for a in (x + 3, x + L - 4):
                    for d in (y + 3, y + n - 4):
                        if 0 <= a < c.w and d < c.h and k[d, a]:
                            c.px(a, d, K[0])
            x += L
        c.on(rect(c.w, c.h, 0, y + n - 1, c.w - 1, y + n - 1) & k, K[0])
        y += n
        i += 1


def slabs(c, k, K, tile=(18, 14), seed=5, two=None, chip=.3):
    """squares: linoleum, tiles, flags. two: the other colour, for a chequer"""
    rng = np.random.default_rng(seed)
    ys, xs = grid(c.w, c.h)
    a, b = tile
    for j, y in enumerate(range(Y0, c.h - 12, b)):
        for i, x in enumerate(range(X0 - a // 2, c.w - 12, a)):
            s = rect(c.w, c.h, max(0, x), y, x + a - 1, y + b - 1) & k
            q = two if two and (i + j) % 2 else (K[2], M(K[1], K[2], .6), M(K[2], K[3], .3))[int(rng.integers(0, 3))]
            c.on(s, q)
            c.on(s & (ys == y), M(q, '#ffffff', .12))
            c.on(s & ((ys == y + b - 1) | (xs == x + a - 1)), M(q, K[0], .75))
            for _ in range(2):
                u, v = x + int(rng.integers(2, max(3, a - 4))), y + int(rng.integers(2, b - 2))
                c.on(rect(c.w, c.h, max(0, u), v, u + int(rng.integers(1, 4)), v) & s, M(q, K[0], chip))


def concrete(c, k, K, cast=(4.0, 3.0), seed=7):
    """a poured floor: big bays with a dark joint, a fine crack or two, trowel marks"""
    rng = np.random.default_rng(seed)
    ys, xs = grid(c.w, c.h)
    c.on(k, K[2])
    n = rng.random((c.h // 6 + 2, c.w // 14 + 2))
    n = np.kron(n, np.ones((6, 14)))[:c.h, :c.w]
    c.on(k & (n > .8), M(K[2], K[3], .3))
    c.on(k & (n < .16), M(K[1], K[2], .6))
    for _ in range(c.w * c.h // 900):
        a, d = int(rng.integers(12, c.w - 20)), int(rng.integers(Y0, c.h - 14))
        c.on(rect(c.w, c.h, a, d, a + int(rng.integers(2, 9)), d) & k, M(K[1], K[2], .4) if rng.random() < .6 else M(K[2], K[3], .5))
    for x in range(X0 + int(cast[0] * 32), c.w - 14, int(cast[0] * 32)):
        c.on(k & (xs == x), K[0])
        c.on(k & (xs == x + 1), K[3])
    for y in range(Y0 + int(cast[1] * 32), c.h - 14, int(cast[1] * 32)):
        c.on(k & (ys == y), K[0])
        c.on(k & (ys == y + 1), K[3])


def crack(c, k, pts, col):
    for (a, b), (e, f) in zip(pts, pts[1:]):
        n = max(abs(e - a), abs(f - b), 1)
        for t in range(n + 1):
            x, y = int(round(a + (e - a) * t / n)), int(round(b + (f - b) * t / n))
            if 0 <= y < c.h and 0 <= x < c.w and k[y, x]:
                c.px(x, y, col)


def wear(c, k, lines, col, a=.3, wide=10):
    """where people walk the floor pales, in streaks. lines: lists of (x, z) in paces"""
    ys, xs = grid(c.w, c.h)
    d = np.full((c.h, c.w), 99.)
    for L in lines:
        for (p, q), (e, f) in zip(L, L[1:]):
            ax, ay, bx, by = X0 + p * 32, Y0 + q * 32, X0 + e * 32, Y0 + f * 32
            u = np.clip(((xs - ax) * (bx - ax) + (ys - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            d = np.minimum(d, np.hypot(xs - ax - u * (bx - ax), ys - ay - u * (by - ay)))
    rng = np.random.default_rng(len(lines) * 31 + c.w)
    n = np.kron(rng.random((c.h, c.w // 9 + 2)), np.ones((1, 9)))[:, :c.w]                              # long streaks, along the boards
    for y in range(c.h):
        n[y] = np.roll(n[y], int(rng.integers(0, 9)))
    m = k & (d + np.sin(xs / 9. + ys * .7) * 3 < wide * (.35 + .95 * n))
    f = c.a[..., :3].astype(float)
    c.a[m, :3] = (f[m] * (1 - a) + np.array(C.Y.rgb(col), float) * a).astype(np.uint8)


def sun(c, k, wins, s=.32, z=0):
    """noon through a sash window, on the floor before it"""
    ys, xs = grid(c.w, c.h)
    for q in wins:
        cx, y0 = px_(q), Y0 + int(z * 32)
        for (u, v) in ((cx - 14, cx - 2), (cx + 1, cx + 13)):
            for (a, b) in ((6, 26), (29, 52)):
                m = (ys >= y0 + a) & (ys < y0 + b) & (xs >= u + (ys - y0) * .78) & (xs < v + (ys - y0) * .78) & k
                f = c.a[..., :3].astype(float)
                c.a[m, :3] = np.clip(f[m] * (1 - s) + np.array([255, 232, 172]) * s + 4, 0, 255).astype(np.uint8)


def stain(c, k, x, z, rx, ry, col, a=.5, seed=1):
    ys, xs = grid(c.w, c.h)
    t = np.arctan2(ys - Y0 - z * 32, xs - X0 - x * 32)
    r = np.hypot((xs - X0 - x * 32) / rx, (ys - Y0 - z * 32) / ry)
    m = k & (r < 1 + .16 * np.sin(t * 3 + seed) + .1 * np.sin(t * 7 + seed * 2))
    f = c.a[..., :3].astype(float)
    c.a[m, :3] = (f[m] * (1 - a) + np.array(C.Y.rgb(col), float) * a).astype(np.uint8)


# ---------------------------------------------------------------- the back wall
def wall(c, x0, x1, K, Kw, kind='boards', wains='bead', z=0, dado=64, motif=None):
    """a stretch of back wall from x0 to x1 paces, its foot z paces into the room. K: the upper wall, Kw: under the rail"""
    a, b, t = px_(x0), px_(x1) - 1, int(z * 32)
    if z:
        c.r(a, 0, b, t + 7, TIM[1])                                                                     # boarded over up to the room's own beam: never a black hole
        for y in range(11, t - 2, 9):
            c.r(a, y, b, y, OUT)
            c.r(a, y + 1, b, y + 1, TIM[2])
        for x in range(a + 22, b - 6, 46):
            c.r(x, 8, x + 6, t - 1, OUT)
            c.r(x + 1, 8, x + 5, t - 1, TIM[2])
            c.r(x + 1, 8, x + 1, t - 1, TIM[3])
    r = lambda p, y, q, v, col: c.r(max(a, p), y + t, min(b, q), v + t, col)
    clip = rect(c.w, c.h, a, 8 + t, b, 99 + t)
    r(a, 8, b, 99, K[3])
    if kind == 'boards':
        for i, x in enumerate(range(a + 5, b, 11)):
            r(x, 8, x, dado, K[1])
            r(x + 1, 8, x + 1, dado, K[4])
            if i % 3 == 1:
                r(x + 2, 8, x + 9, dado, M(K[2], K[3], .55))
    elif kind == 'paper':
        for x in range(a + 9, b, 18):
            r(x, 8, x, dado, K[4])
            r(x + 1, 8, x + 1, dado, K[2])
        for j, y in enumerate(range(16, dado - 2, 12)):
            for x in range(a + (j % 2) * 9, b - 2, 18):
                c.grid(x - 2, y - 2 + t, motif[0], motif[1], clip)
    elif kind == 'brick':
        for j, y in enumerate(range(8, 100, 6)):
            for i, x in enumerate(range(a - (j % 2) * 7, b + 1, 14)):
                q = (K[3], M(K[2], K[3], .5), K[3], M(K[3], K[4], .4), K[2])[(i * 5 + j * 3) % 5]
                r(x, y, x + 12, y + 4, q)
                r(x, y, x + 12, y, M(q, K[4], .5))
                r(x + 13, y, x + 13, y + 4, K[1])
            r(a, y + 5, b, y + 5, K[1])
    elif kind == 'stone':
        rng = np.random.default_rng(int(x0 * 7) + 3)
        y = 8
        while y < 100:
            n, x = int(rng.integers(9, 14)), a - int(rng.integers(0, 14))
            while x <= b:
                L = int(rng.integers(12, 27))
                q = (K[2], K[3], M(K[2], K[3], .5), M(K[1], K[2], .5))[int(rng.integers(0, 4))]
                r(x, y, x + L - 1, min(99, y + n - 1), K[0])
                r(x, y, x + L - 2, min(99, y + n - 2), q)
                r(x, y, x + L - 3, y, M(q, K[4], .6))
                r(x, y, x, min(99, y + n - 2), M(q, K[4], .35))
                x += L
            y += n
    elif kind == 'plaster':
        for (p, y, L) in ((7, 22, 15), (39, 48, 9), (71, 17, 20), (96, 55, 12)):
            for x in range(a + p, b, 118):
                r(x, y, x + L, y, K[2])
                r(x + 3, y + 1, x + L - 4, y + 1, K[4])
    if wains:
        r(a, dado, b, 93, Kw[2])
        for x in range(a, b + 1, 8 if wains == 'bead' else 26):
            if wains == 'bead':
                r(x, dado + 4, x, 93, Kw[1])
                r(x + 1, dado + 4, x + 1, 93, Kw[3])
            else:
                r(x + 3, dado + 7, x + 22, 90, Kw[1])
                r(x + 4, dado + 8, x + 22, 90, M(Kw[2], Kw[3], .35))
        r(a, dado - 1, b, dado + 2, Kw[3])
        r(a, dado - 1, b, dado - 1, Kw[4])
        r(a, dado + 2, b, dado + 2, Kw[0])
        r(a, 94, b, 98, Kw[1])
        r(a, 94, b, 94, Kw[3])
    r(a, 8, b, 12, M(K[1], K[0], .4))                                                                  # shade under the ceiling
    r(a, 13, b, 15, M(K[2], K[1], .4))
    r(a, 98, b, 98, (Kw or K)[0])
    r(a, 99, b, 99, OUT)
    if z:                                                                                               # the beam over a wall that stands forward
        r(a, 0, b, 7, TIM[2])
        r(a, 0, b, 0, OUT)
        r(a, 1, b, 1, TIM[3])
        r(a, 6, b, 6, TIM[4])
        r(a, 7, b, 7, OUT)


def side(c, x, z0, z1):
    """the cut side of a wall that runs toward us, 10 px wide, its middle at x paces, from z0 to z1 (z0 None: from the picture's top)"""
    a, t, y = px_(x) - 5, 0 if z0 is None else Y0 + int(z0 * 32), Y0 + int(z1 * 32)
    c.r(a, t, a + 10, y, OUT)
    c.r(a + 1, t, a + 9, y - 1, TIM[2])
    c.r(a + 1, t, a + 2, y - 1, TIM[4])
    c.r(a + 8, t, a + 9, y - 1, TIM[1])
    for q in range(t + 9, y - 14, 26):
        c.r(a + 5, q, a + 5, q + 13, TIM[1])


def low(c, x0, x1, z, K):
    """a wall across the room, cut low so you see over it: its top, and a hand of its face. Its foot is at z paces"""
    a, b, y = px_(x0), px_(x1) - 1, Y0 + int(z * 32)
    c.r(a, y - 20, b, y - 1, OUT)
    c.r(a + 1, y - 19, b - 1, y - 11, TIM[2])
    c.r(a + 1, y - 19, b - 1, y - 18, TIM[4])
    c.r(a + 1, y - 11, b - 1, y - 11, TIM[1])
    c.r(a + 1, y - 9, b - 1, y - 2, K[2])
    c.r(a + 1, y - 9, b - 1, y - 9, K[4])
    c.r(a + 1, y - 2, b - 1, y - 2, K[1])
    for x in range(a + 12, b - 14, 34):
        c.r(x, y - 15, x + 14, y - 15, TIM[1])


def window(c, q, F, night, z=0, curtains=None, trim=None):
    if not z:
        C.window(c, px_(q), F, night)
        if curtains:
            C.curtain(c, px_(q), curtains, trim)
        shades(c, rect(c.w, c.h, px_(q) + 19, 20, px_(q) + 21, 60) | rect(c.w, c.h, px_(q) - 18, 66, px_(q) + 23, 67), .74, '#3a2420')
        return
    o = Cv(c.w, 100)
    C.window(o, px_(q), F, night)
    if curtains:
        C.curtain(o, px_(q), curtains, trim)
    c.over(o, 0, int(z * 32))


def door(c, q, K, z=0, glass=None, knob=1, wide=15):
    """a door in the back wall, its middle at q paces. knob 1: on its right"""
    x, t = px_(q), int(z * 32)
    c.r(x - wide - 4, 18 + t, x + wide + 4, 99 + t, OUT)
    c.r(x - wide - 3, 19 + t, x + wide + 3, 99 + t, K[2])
    c.r(x - wide - 3, 19 + t, x + wide + 3, 19 + t, K[4])
    c.r(x - wide - 3, 19 + t, x - wide - 3, 98 + t, K[3])
    c.box(x - wide, 23 + t, x + wide, 99 + t, K[2])
    c.r(x - wide + 1, 24 + t, x + wide - 1, 24 + t, K[4])
    c.r(x - wide + 1, 24 + t, x - wide + 1, 98 + t, K[3])
    for (a, b) in ((30, 56), (62, 78), (83, 95)):
        c.r(x - wide + 5, a + t, x + wide - 5, b + t, K[1])
        c.r(x - wide + 6, a + 1 + t, x + wide - 5, b + t, M(K[2], K[3], .3))
    if glass:
        c.box(x - wide + 5, 30 + t, x + wide - 5, 56 + t, glass)
    c.on(ell(c.w, c.h, x + knob * (wide - 4), 61 + t, 1.6, 1.6), BRS[3])
    c.r(x - wide, 97 + t, x + wide, 98 + t, K[0])


def frame(c, q, sill, T=TIM, half=21):
    """the beam, both side walls and the wall nearest us, with the way out at q paces"""
    w, h, y = c.w, c.h, c.h - 12
    c.r(0, 0, w - 1, 7, T[2])
    c.r(0, 0, w - 1, 1, T[1])
    c.r(0, 6, w - 1, 6, T[4])
    c.r(0, 7, w - 1, 7, OUT)
    for x in range(9, w, 41):
        c.r(x, 3, min(w - 1, x + 17), 3, T[1])
    for (a, z, k) in ((0, 11, 11), (w - 12, w - 1, w - 12)):
        c.r(a, 0, z, h - 1, T[1])
        c.r(a + 3, 3, a + 8, h - 1, T[2])
        c.r(a + 3, 3, a + 3, h - 1, T[3])
        c.r(k, 7, k, h - 1, OUT)
        for v in range(23, h, 53):
            c.r(a + 5, v, a + 5, min(h - 1, v + 21), T[1])
    c.r(0, y, w - 1, h - 1, T[1])
    c.r(0, y, w - 1, y, OUT)
    c.r(0, y + 1, w - 1, y + 3, T[3])
    c.r(0, y + 1, w - 1, y + 1, T[4])
    d = px_(q)
    c.r(d - half - 1, y, d + half, h - 1, OUT)
    c.r(d - half, y, d + half - 1, h - 1, sill[2])
    c.r(d - half, y, d + half - 1, y + 2, sill[3])
    c.r(d - half, y + 7, d + half - 1, h - 1, sill[1])


# ---------------------------------------------------------------- things
def block(c, x0, top, y0, x1, y1, K, face=2):
    """a solid piece seen from above and in front: its top from `top` to y0, its face from y0 to y1"""
    c.box(x0, y0, x1, y1, K[face])
    c.r(x0 + 1, y0 + 1, x0 + 1, y1 - 1, K[face + 1])
    c.r(x1 - 1, y0 + 1, x1 - 1, y1 - 1, K[face - 1])
    c.r(x0 + 1, y1 - 1, x1 - 1, y1 - 1, K[face - 1])
    c.box(x0 - 1, top, x1 + 1, y0, K[face + 2])
    c.r(x0, top + 1, x1, top + 1, K[min(len(K) - 1, face + 3)])
    c.r(x0, y0 - 1, x1, y0 - 1, K[face + 1])
    c.r(x0 + 1, y0 + 1, x1 - 1, y0 + 2, K[face - 1])


def panel(c, x0, y0, x1, y1, K, face=2):
    c.r(x0, y0, x1, y1, K[face - 1])
    c.r(x0 + 1, y0 + 1, x1, y1, K[face + 1])
    c.r(x0 + 1, y0 + 1, x1 - 1, y1 - 1, M(K[face], K[face + 1], .35))


def ovalrug(rx, ry, cols, seed=0):
    """a braided oval: rings of colour, stitched"""
    c = Cv(rx * 2 + 4, ry * 2 + 4)
    ys, xs = grid(c.w, c.h)
    r = np.hypot((xs - rx - 1.5) / rx, (ys - ry - 1.5) / ry)
    t = (np.arctan2((ys - ry - 1.5) / ry, (xs - rx - 1.5) / rx) * rx / 3.2 + r * 7).astype(int)
    n = len(cols)
    for i, K in enumerate(cols):
        m = (r <= 1 - i / n) & (r > 1 - (i + 1) / n - (.02 if i == n - 1 else 0))
        c.on(m, K[1])
        c.on(m & (t % 3 == 0), M(K[0], K[1], .45))
        c.on(m & (t % 3 == 1), M(K[1], K[2], .3))
    W.ring_out(c)
    return c


def bookrow(c, x, y, n, seed=0, hs=(9, 11, 8, 10, 12)):
    """books on a shelf, y their foot"""
    cs = (RED, BLU, MUS, SGE, PLU, [CRM[0], CRM[1], CRM[2]])
    for i in range(n):
        K, h, w = cs[(i * 5 + seed * 3) % 6], hs[(i * 3 + seed) % 5], 3 + (i * 7 + seed) % 2
        c.r(x, y - h, x + w - 1, y, K[1])
        c.r(x, y - h, x, y, K[2])
        c.r(x, y - h + 2, x + w - 1, y - h + 2, K[0])
        x += w
    return x


def roomy(MAKE, FEET, names, k=2):
    """a canvas two pixels wider all round for the pieces that ran off theirs, and the outline closed where it was cut"""
    for n in names:
        f, (a, b) = MAKE[n], FEET[n]

        def g(f=f):
            o = f()
            c = Cv(o.w + 2 * k, o.h + 2 * k)
            c.over(o, k, k)
            bare = np.pad(c.m & ~((c.a[..., :3] == np.array(C.Y.rgb(OUT))).all(-1) & c.m), 1)
            ys, xs = grid(c.w, c.h)
            out = (ys < k) | (xs < k) | (ys >= c.h - k) | (xs >= c.w - k)
            c.on((bare[:-2, 1:-1] | bare[2:, 1:-1] | bare[1:-1, :-2] | bare[1:-1, 2:]) & ~c.m & out, OUT)
            return c
        MAKE[n], FEET[n] = g, (a + k, b + k)
