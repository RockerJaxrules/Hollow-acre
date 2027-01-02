"""farm_f.py: what stands on Grandpa's farm besides the house: the barn, the silo, the wind pump, the shed, and the things that lie about a yard.

1 art px = 1 game px, 32 px a pace, light from the upper left. Every shape is typed here. The barn is the biggest thing on the hill after the oaks: red once, a roof with a
knee in it, a loft with hay in its door, and two sliding doors that don't quite meet.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import yard_f as Y
import yard3_f as W
import town_f as T
import street_f as S

Cv, M, OUT, poly = Y.Cv, Y.M, Y.OUT, Y.poly
nz, grid, rect, ell = T.nz, T.grid, T.rect, T.ell
OAK, BRS, CRM, RED, IRN, STN = T.OAK, T.BRS, T.CRM, T.RED, T.IRN, T.STN
BRN = ['#33191f', '#55262a', '#763531', '#964a3b', '#b0654b', '#c98a68']                 # barn red, forty summers old
SHG = ['#2b2630', '#443d48', '#5f5762', '#7c737b', '#9a9092', '#b8aea6']                 # its shingles: gone the grey of driftwood
HAY = ['#5e4322', '#8a642c', '#b98c3c', '#dcb458', '#f2d88a']
WTH = ['#33292b', '#51433f', '#716053', '#928069', '#b3a184', '#cfc0a0']
DRK = '#17131b'
GRS = ('#3f5a2c', '#566f34', '#6c8a3e', '#93a550')


def band_roof(c, ax, ay, prof, half, deep, R, seed, tl=4, tr=2, step=8, worn=.5):
    """a roof seen from its gable end, whatever the line of that gable is: prof(d) says how far it has come down at d from the ridge. The ridge runs up the picture. Courses
    lie along the ridge and are measured down the slope, so they stand closer together where it is steep. Laid from the eave up, every shingle its own"""
    ys, xs = grid(c.w, c.h)
    d = np.abs(xs - ax)
    dd = np.arange(half + 2)
    pr = np.array([prof(q) for q in dd], float)
    arc = np.concatenate([[0], np.cumsum(np.hypot(1, np.diff(pr)))])
    P = np.interp(d, dd, pr)
    s = np.interp(d, dd, arc)
    u = np.floor(ay + P - ys)
    m = (d <= half) & (u >= 0) & (u <= deep)
    rng = np.random.default_rng(seed)
    n = nz(c.w, c.h, 24, seed) + .5 * nz(c.w, c.h, 9, seed + 1)
    top = arc[half]
    for s_ in (-1, 1):
        k = m & ((xs < ax) if s_ < 0 else (xs >= ax))
        t0 = tl if s_ < 0 else tr
        c.on(k, R[max(0, t0 - 2)])
        E = [0]
        while E[-1] < top:
            E.append(E[-1] + step + (0, -1, 1, 0)[len(E) % 4])
        for q in range(len(E) - 2, -1, -1):
            a0, a1 = E[q], E[q + 1]
            u0 = -int(rng.integers(0, 9))
            while u0 <= deep:
                L = int(rng.choice([6, 7, 8, 9, 11]))
                o = int(rng.choice([-1, 0, 0, 1, 1]))
                b = k & (u >= u0) & (u < u0 + L) & (s >= a0) & (s < a1 + o)
                if b.any():
                    v = float(n[b].mean())
                    f = (a0 + a1) / 2 / top
                    t = t0 + (v > .22) - (v < -.26) - (f > .62) * (1 if s_ > 0 else 0) + (rng.random() < .07) - (rng.random() < .10)
                    t = int(np.clip(t, 0, 5))
                    gone = rng.random() < .03 * worn * 2 and 0 < q < len(E) - 2
                    c.on(b, R[t] if not gone else R[0])
                    if s_ < 0 and v > .1:
                        c.on(b & (s < a0 + 2.4), M(R[t], R[min(5, t + 1)], .55))
                    c.on(b & (u == u0), R[max(0, t - 1)])
                    c.on(b & (s >= a1 + o - 1.15) & (u > u0), R[max(0, t - 2)])
                u0 += L
    c.on(m & (d < 1), R[5])
    c.on(m & (xs == ax + 1), R[4])
    c.on(m & (xs == ax + 2), R[max(0, tr - 1)])
    return m


def upright(c, k, R, seed, step=7, base=3):
    """boards set on end, each with a line of light down its left and a crack at its right; a few greyer or newer than the rest"""
    ys, xs = np.nonzero(k)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    rng = np.random.default_rng(seed)
    x = x0
    while x <= x1:
        w = step + int(rng.choice([-1, 0, 0, 1]))
        t = base + (rng.random() < .12) - (rng.random() < .16)
        c.r(x, y0, x + w - 1, y1, R[t], k)
        for _ in range(max(1, (y1 - y0) // 30)):                                                                # where the red has gone thin, or run
            a = int(rng.integers(y0, y1))
            L = int(rng.integers(7, 24))
            q = x + 1 + int(rng.integers(0, max(1, w - 3)))
            c.r(q, a, q + (1 if w > 6 else 0), a + L, M(R[t], R[t + 1 if rng.random() < .5 else t - 1], .5), k)
        c.r(x, y0, x, y1, M(R[t], R[t + 1], .6), k)
        c.r(x + w - 1, y0, x + w - 1, y1, R[max(0, t - 2)], k)
        x += w


def weeds(c, foot, spots, seed=0):
    rng = np.random.default_rng(seed)
    for a, b in spots:
        for x in range(a, b + 1):
            if rng.random() < .62:
                hgt = int(rng.integers(2, 7))
                c.r(x, foot - hgt, x, foot, GRS[int(rng.integers(0, 3))])
                if hgt > 4:
                    c.px(x, foot - hgt, GRS[3])


# ---------------------------------------------------------------- the barn
BW, BH, BX, BF = 268, 248, 134, 238
KNEE, HALF, DEEP, PEAK = 74, 117, 38, 62


def bprof(d):
    """its gable: a low slope, a knee, a steep one, and a kick out over the eave"""
    if d <= KNEE:
        return d * .49
    e = d - KNEE
    return KNEE * .49 + (e * 1.52 if e < 34 else 34 * 1.52 + (e - 34) * .9)


def barn(open_=False):
    """Grandpa's barn. open_: its doors slid back, the straw, the stall and the lantern inside. Canvas 268 x 248, foot (134, 238)"""
    w, h, cx = BW, BH, BX
    c = Cv(w, h)
    ys, xs = grid(w, h)
    d = np.abs(xs - cx)
    P = np.vectorize(bprof)(np.arange(0, 400))[np.clip(d.astype(int), 0, 399)]
    front = PEAK + P
    # ---- the wall, under the line of the roof
    wall = (xs >= cx - 107) & (xs <= cx + 107) & (ys > front) & (ys <= BF - 1)
    upright(c, wall, BRN, 71)
    fade = nz(w, h, 34, 72)
    Y.drop(c, wall & (fade < -.52), [BRN], 1)
    c.on(wall & (ys >= 153) & (ys <= 154), BRN[1])                                                              # the loft's floor, showing through as a line
    c.on(wall & (ys == 152), M(BRN[3], BRN[4], .6))
    Y.drop(c, wall & (ys <= front + 13), [BRN], 1)                                                              # the shade its own roof throws
    Y.drop(c, wall & (ys <= front + 7) & (xs > cx - 80), [BRN], 1)
    Y.drop(c, wall & (xs > cx + 78), [BRN], 1)
    # ---- its footing
    ft = rect(w, h, cx - 109, BF - 9, cx + 109, BF)
    c.on(ft, STN[2])
    rng = np.random.default_rng(73)
    x = cx - 109
    while x < cx + 110:
        L = int(rng.integers(12, 24))
        c.r(x, BF - 8, x + L - 2, BF - 1, STN[int(rng.choice([2, 3, 3, 4]))], ft)
        c.r(x, BF - 8, x + L - 2, BF - 8, STN[5], ft)
        c.r(x, BF - 2, x + L - 2, BF - 1, STN[2], ft)
        c.r(x + L - 1, BF - 9, x + L - 1, BF, STN[0], ft)
        x += L
    c.r(cx - 109, BF - 9, cx + 109, BF - 9, OUT)
    Y.drop(c, ft & (xs > cx + 78), [STN], 1)
    # ---- corner boards, and the long board over the doors
    for a in (cx - 107, cx + 102):
        k = wall & rect(w, h, a, 100, a + 5, BF - 10)
        c.on(k, CRM[2 if a < cx else 1])
        c.on(k & (xs == a), CRM[4 if a < cx else 2])
        c.on(k & (xs == a + 5), CRM[1])
        c.on(wall & (xs == (a + 6 if a < cx else a - 1)) & (ys > 112), BRN[1])
    # ---- the windows
    for a, sd in ((cx - 88, 0), (cx + 61, 1)):
        c.box(a, 172, a + 27, 203, CRM[2 if not sd else 1])
        c.r(a + 1, 173, a + 26, 173, CRM[4 if not sd else 2])
        S.pane(c, a + 4, 176, a + 23, 199, False)
        c.r(a + 13, 176, a + 14, 199, CRM[2])
        c.r(a + 4, 187, a + 23, 188, CRM[2])
        for (x0, y0, x1, y1) in ((a + 3, 175, a + 24, 175), (a + 3, 175, a + 3, 200)):
            c.r(x0, y0, x1, y1, OUT)
        c.r(a - 2, 203, a + 29, 206, CRM[3 if not sd else 2])
        c.r(a - 2, 206, a + 29, 206, CRM[1])
        c.r(a - 1, 207, a + 28, 208, BRN[1])
    c.grid(cx + 67, 190, "o....o\n.o..o.\n..oo..\n.o..o.\n", {'o': '#7d8894'})                                                    # a web in the right one
    # ---- the loft: its two leaves, one of them back; hay; the beam and its hook
    a, z = cx - 19, cx + 19
    c.box(a - 4, 100, z + 4, 143, CRM[2])
    c.r(a - 3, 101, z + 3, 101, CRM[4])
    c.r(a - 3, 101, a - 3, 142, CRM[4])
    c.r(z + 3, 102, z + 3, 142, CRM[1])
    c.r(a, 104, z, 139, DRK)
    for q in (a + 7, a + 19, a + 31):
        c.r(q, 104, q + 1, 118, '#241d26')
    c.r(a, 110, z, 111, '#2a222b')
    hy = Cv(w, h)
    k = poly(w, h, [(a, 139), (a, 127), (a + 5, 122), (a + 12, 119), (a + 20, 121), (a + 27, 124), (a + 33, 129), (z + 1, 133), (z + 1, 140)])
    hy.on(k, HAY[2])
    for i in range(110):
        x, y = int(rng.integers(a, z)), int(rng.integers(118, 140))
        L = int(rng.integers(2, 6))
        hy.r(x, y, x + L, y, HAY[int(rng.choice([1, 3, 3, 4]))] if x < a + 24 else HAY[int(rng.choice([1, 1, 2, 3]))], k)
    hy.on(k & ~np.roll(k, 1, 0), HAY[4])
    c.over(hy)
    c.r(a - 1, 140, z + 1, 142, CRM[3])
    c.r(a - 1, 143, z + 1, 143, OUT)
    for (x, y, L) in ((a + 4, 140, 6), (a + 11, 141, 8), (a + 16, 141, 5), (a + 7, 144, 3)):                                      # a wisp of it over the sill
        c.r(x, y, x + 1, y + L, HAY[3])
        c.px(x, y + L, HAY[1])
    lf = rect(w, h, z - 13, 104, z, 139)                                                                                # the leaf that's shut
    c.on(lf, BRN[3])
    for x in (z - 9, z - 5, z - 1):
        c.r(x, 104, x, 139, BRN[1])
    for y in (107, 131):
        c.r(z - 13, y, z, y + 4, CRM[2])
        c.r(z - 13, y, z, y, CRM[3])
        c.r(z - 13, y + 4, z, y + 4, CRM[1])
    for i in range(19):
        c.r(z - 12 + int(i * 11 / 18), 130 - i, z - 10 + int(i * 11 / 18), 130 - i, CRM[2])
    c.r(z - 14, 104, z - 14, 139, OUT)
    c.box(cx - 3, 82, cx + 3, 96, OAK[3])                                                                              # the beam's end, out from under the peak, and its rope
    c.r(cx - 2, 83, cx + 2, 84, OAK[5])
    c.r(cx + 1, 85, cx + 2, 95, OAK[2])
    c.box(cx - 2, 97, cx + 2, 103, IRN[2])
    c.px(cx - 1, 98, IRN[4])
    c.r(cx - 1, 104, cx - 1, 121, '#c7ab74')
    c.r(cx, 104, cx, 121, '#7a5f3c')
    c.grid(cx - 3, 121, "..oo.\n.oho.\n.oio.\n.oioo\n.oooio\noi..io\noio.io\n.oiio.\n..oo..", {'o': OUT, 'h': IRN[4], 'i': IRN[3]})
    # ---- what it's called, on the board over the doors
    T.word(c, cx - T.width('HOLLOW ACRE', 2) // 2, 156, 'HOLLOW ACRE', M(CRM[2], CRM[3], .5), BRN[1], gap=2)
    # ---- the doors
    a, z, t, b = cx - 45, cx + 45, 172, BF - 5
    c.r(a - 4, t - 1, z + 4, b, OUT)
    c.r(a - 3, t, z + 3, b, CRM[2])
    c.r(a - 3, t, a - 3, b, CRM[4])
    c.r(z + 3, t, z + 3, b, CRM[1])
    c.r(a, t + 2, z, b, DRK)
    if open_:
        inside(c, a, t + 2, z, b)
        leaves = ((a - 46, 0), (z + 4, 1))
    else:
        leaves = ((a, 0), (cx + 3, 1))                                                                             # they don't meet: a hand's width of dark
    for x0, sd in leaves:
        door(c, x0, t + 2, x0 + 42, b - 1, sd, folded=open_)
    r0, r1 = (a - 50, z + 50) if open_ else (a - 14, z + 14)
    c.box(r0, t - 5, r1, t - 1, IRN[2])                                                                                   # the rail they run on
    c.r(r0 + 1, t - 4, r1 - 1, t - 4, IRN[4])
    for x0, sd in leaves:
        for q in (x0 + 8, x0 + 33):
            c.box(q - 2, t - 7, q + 2, t + 5, IRN[1])
            c.r(q - 1, t - 6, q - 1, t + 4, IRN[3])
            c.px(q, t - 3, IRN[4])
    c.box(cx - 47, BF - 5, cx + 47, BF, STN[3])                                                                          # the sill stone
    c.r(cx - 46, BF - 4, cx + 46, BF - 4, STN[5])
    c.r(cx - 46, BF - 1, cx + 46, BF - 1, STN[2])
    for q in (cx - 18, cx + 22):
        c.r(q, BF - 4, q, BF - 1, STN[1])
    if not open_:
        c.grid(cx + 52, 178, ".oooo.\no.ii.o\n..oo..\n.obbo.\nobbbbo\no.yy.o\nogyygo\nogyygo\nogyygo\no.yy.o\nobbbbo\n.oooo.", {'o': OUT, 'i': IRN[3], 'b': IRN[2], 'y': '#6b6a5a', 'g': '#8f8d78', '.': None} if 0 else {'o': OUT, 'i': IRN[3], 'b': IRN[2], 'y': '#77745f', 'g': '#9b987f'})      # his lantern, on its nail
    # ---- the roof
    roof = band_roof(c, cx, PEAK, bprof, HALF, DEEP, SHG, 74)
    ms = nz(w, h, 13, 75)
    u = front - ys
    for (x0, x1, lo, r_) in ((cx - 117, cx - 92, 4, 11), (cx - 86, cx - 62, 3, 8), (cx + 92, cx + 117, 3, 10)):                    # moss, low down, where it's wet longest
        k = roof & (xs > x0) & (xs < x1) & (np.abs(u - lo) < r_ * (1 - ((xs - (x0 + x1) / 2) / (x1 - x0) * 2) ** 2) + 3 * ms)
        c.on(k, '#5d6a34')
        c.on(k & (nz(w, h, 4, 78) > .2), '#77853e')
        c.on(k & ~np.roll(k, 1, 0), '#98a350')
    r0 = np.floor(front)
    for s_ in (-1, 1):                                                                                                  # the boards along its front
        k = (d <= HALF) & ((xs < cx) if s_ < 0 else (xs >= cx))
        c.on(k & (ys >= r0) & (ys < r0 + 2), SHG[5 if s_ < 0 else 3])
        c.on(k & (ys == r0 + 2), OUT)
        c.on(k & (ys > r0 + 2) & (ys <= r0 + 7), CRM[3 if s_ < 0 else 2])
        c.on(k & (ys == r0 + 3), CRM[4 if s_ < 0 else 3])
        c.on(k & (ys == r0 + 7), CRM[1])
        c.on(k & (ys == r0 + 8), OUT)
    c.box(cx - 4, PEAK - 1, cx + 4, PEAK + 14, CRM[3])
    c.r(cx - 3, PEAK, cx - 3, PEAK + 13, CRM[4])
    c.r(cx + 3, PEAK, cx + 3, PEAK + 13, CRM[1])
    W.ring_out(c)
    cupola(c, cx, PEAK - 12)
    weeds(c, BF + 1, ((cx - 110, cx - 78), (cx - 70, cx - 50), (cx + 54, cx + 68), (cx + 84, cx + 111)), 76)
    return c


def door(c, x0, y0, x1, y1, sd, folded=False):
    """one of the two: boards on end, a cream frame and a cross in it"""
    k = rect(c.w, c.h, x0, y0, x1, y1)
    c.on(k, OUT)
    k = rect(c.w, c.h, x0 + 1, y0, x1 - 1, y1)
    base = 3 if not sd else 2
    c.on(k, BRN[base])
    for x in range(x0 + 7, x1 - 3, 6):
        c.r(x, y0, x, y1, BRN[base - 1], k)
        c.r(x + 1, y0, x + 1, y1, M(BRN[base], BRN[base + 1], .5), k)
    A, B, D = (CRM[3], CRM[4], CRM[1]) if not sd else (CRM[2], CRM[3], CRM[1])
    ym = (y0 + y1) // 2
    for (u0, v0, u1, v1) in ((x0 + 5, y0 + 5, x1 - 5, ym - 2), (x0 + 5, y1 - 5, x1 - 5, ym + 3)):                         # the two braces
        n = abs(v1 - v0)
        for i in range(n + 1):
            y = v0 + (i if v1 > v0 else -i)
            x = u0 + int(round((u1 - u0 - 5) * (i / n)))
            c.r(x, y, x + 5, y, A, k)
            c.px(x, y, B, k)
            c.px(x + 5, y, D, k)
            c.px(x + 6, y, BRN[1], k)
    for (a, b, u, v) in ((x0 + 1, y0, x1 - 1, y0 + 4), (x0 + 1, ym - 2, x1 - 1, ym + 2), (x0 + 1, y1 - 4, x1 - 1, y1), (x0 + 1, y0, x0 + 5, y1), (x1 - 5, y0, x1 - 1, y1)):
        c.r(a, b, u, v, A)
        if v - b < 6:
            c.r(a, b, u, b, B)
            c.r(a, v, u, v, D)
        else:
            c.r(a, b, a, v, B)
            c.r(u, b, u, v, D)
    c.r(x0 + 6, y0 + 5, x1 - 6, y0 + 5, BRN[1])
    c.r(x0 + 6, ym + 3, x1 - 6, ym + 3, BRN[1])
    q = x1 - 9 if not sd else x0 + 6
    c.r(q, ym - 9, q + 3, ym + 9, OUT)                                                                              # its handle
    c.r(q + 1, ym - 8, q + 1, ym + 8, IRN[4])
    c.r(q + 2, ym - 8, q + 2, ym + 8, IRN[2])


def inside(c, a, t, z, b):
    """the barn with its doors back: straw, a stall, a ladder up to the loft"""
    k = rect(c.w, c.h, a, t, z, b)
    ys, xs = grid(c.w, c.h)
    c.on(k, '#1f1920')
    for x in range(a + 5, z, 11):
        c.r(x, t, x, b - 12, '#2a222a', k)
    c.r(a, t, z, t + 3, '#0f0c12')
    for x in (a + 26, z - 28):                                                                                        # posts
        c.r(x, t, x + 5, b - 6, '#4a372e')
        c.r(x, t, x, b - 6, '#6a5040')
        c.r(x + 5, t, x + 5, b - 6, '#2c2020')
    c.r(z - 22, b - 34, z, b - 29, '#5d4738')                                                                           # the stall's rails
    c.r(z - 22, b - 34, z, b - 34, '#80624a')
    c.r(z - 22, b - 21, z, b - 16, '#5d4738')
    c.r(z - 22, b - 21, z, b - 21, '#80624a')
    for y in range(t + 6, b - 8, 8):                                                                                    # the ladder
        c.r(a + 7, y, a + 18, y + 1, '#80624a')
    for x in (a + 6, a + 18):
        c.r(x, t, x + 1, b - 7, '#6a5040')
    fl = k & (ys > b - 13 + 3 * np.sin(xs * .13))
    c.on(fl, HAY[1])
    rng = np.random.default_rng(77)
    for i in range(170):
        x, y = int(rng.integers(a, z)), int(rng.integers(b - 14, b + 1))
        c.r(x, y, x + int(rng.integers(2, 6)), y, HAY[int(rng.choice([0, 2, 2, 3]))], fl)


def cupola(c, cx, foot):
    """a small louvred house on the ridge, for the hay's heat to leave by, with an arrow on top that hasn't moved"""
    q = Cv(c.w, c.h)
    q.box(cx - 11, foot - 21, cx + 11, foot, CRM[2])
    q.r(cx - 10, foot - 20, cx - 10, foot - 1, CRM[4])
    q.r(cx + 8, foot - 20, cx + 10, foot - 1, CRM[1])
    q.r(cx - 7, foot - 17, cx + 6, foot - 3, OUT)
    for y in range(foot - 16, foot - 3, 3):
        q.r(cx - 6, y, cx + 5, y, CRM[3])
        q.r(cx - 6, y + 1, cx + 5, y + 1, CRM[0])
    q.r(cx - 11, foot - 2, cx + 11, foot - 1, CRM[3])
    k = poly(c.w, c.h, [(cx - 15, foot - 21), (cx + 15, foot - 21), (cx + 4, foot - 32), (cx - 4, foot - 32)])
    ys, xs = grid(c.w, c.h)
    q.on(k, SHG[4])
    q.on(k & (xs > cx + 3), SHG[2])
    q.on(k & (np.abs(ys - foot + 25) < .6), SHG[2])
    q.on(k & (np.abs(ys - foot + 21) < .6), SHG[1])
    q.r(cx, foot - 47, cx + 1, foot - 32, IRN[2])
    q.r(cx, foot - 47, cx, foot - 32, IRN[4])
    q.grid(cx - 11, foot - 46, "...o................\n..oi.............ooo\n.oiiooooooooooooooi.\noiiiiiiiiiiiiiiiioi.\n.oiiooooooooooooooi.\n..oi.............ooo\n...o................", {'o': IRN[1], 'i': BRS[1]})
    W.ring_out(q)
    c.over(q)


# ---------------------------------------------------------------- the silo and the wind pump
CNC = ['#45414a', '#6b6666', '#8d877e', '#aca593', '#c8c0a8', '#e0d8c0']                 # poured staves, gone warm and grey
TNR = ['#22343a', '#36535a', '#507781', '#76a0a4', '#a3c3c0', '#cfe0d6']                 # tin, the blue-green of the porch roof
RST = ['#5a3024', '#8a4a2e', '#b46a3c']
SW, SH_, SX, SF = 76, 214, 38, 206


def silo():
    """the silo, behind the barn: staves and hoops, a tin cap, a chute up its front with a door at every hoop, one of them hanging open. Canvas 76 x 214, foot (38, 206)"""
    w, h, cx, G = SW, SH_, SX, SF
    c = Cv(w, h)
    ys, xs = grid(w, h)
    r, top = 27, 42
    u = (xs - cx) / r
    bow = np.sqrt(np.clip(1 - u * u, 0, 1))                                                               # how far the front of the round comes down
    m = (np.abs(u) <= 1) & (ys >= top + 2 * bow) & (ys <= G - 5 + 5 * bow)
    f = u + .10 * nz(w, h, 16, 81)
    c.on(m, CNC[3])
    c.on(m & (f < -.18) & (f > -.72), CNC[4])
    c.on(m & (f < -.36) & (f > -.60), CNC[5])
    c.on(m & (f > .34), CNC[2])
    c.on(m & (f > .74), CNC[1])
    for q in np.arange(-1.4, 1.5, .2):                                                                       # its staves, closer together toward the sides
        x = int(round(cx + r * np.sin(q)))
        c.on(m & (xs == x), M(CNC[2], CNC[3], .45) if q < .3 else M(CNC[1], CNC[2], .5))
    st = nz(w, h, 11, 82)
    c.on(m & (st > .55) & (u < .3), M(CNC[2], CNC[3], .5))
    for y in range(top + 12, G - 14, 21):                                                                       # iron hoops
        k = m & (np.abs(ys - (y + 5 * bow)) < 1.2)
        c.on(k, IRN[2])
        c.on(k & (u < -.2) & (u > -.75), IRN[4])
        c.on(k & (u > .5), IRN[1])
        k = m & (np.abs(ys - (y + 2 + 5 * bow)) < .6)
        c.on(k, M(CNC[1], CNC[2], .4))
        for x, on in ((cx - 17, y % 4 != 2), (cx + 20, y % 5 > 1)):                                                 # and rust under some of the lugs
            if not on:
                continue
            L = 4 + (x * y) % 9
            yy = int(y + 5 * np.sqrt(1 - ((x - cx) / r) ** 2))
            c.r(x, yy + 2, x, yy + 2 + L, RST[2], m)
            c.r(x + 1, yy + 2, x + 1, yy + L - 1, RST[1], m)
    k = m & (ys > G - 14 + 5 * bow)                                                                              # a stone foot, and green on it
    c.on(k, STN[3])
    c.on(k & (u > .3), STN[2])
    c.on(m & (np.abs(ys - (G - 14 + 5 * bow)) < .6), STN[5])
    c.on(k & (nz(w, h, 7, 83) > .15) & (u < .1), '#77853e')
    # the chute
    a, z = cx - 7, cx + 6
    c.r(a - 1, top + 3, z + 1, G, OUT)
    c.r(a, top + 7, z, G - 4, BRN[3])
    c.r(a, top + 7, a, G - 4, BRN[5])
    c.r(z - 2, top + 7, z, G - 4, BRN[2])
    for x in (a + 4, a + 8):
        c.r(x, top + 7, x, G - 4, BRN[2])
    for i, y in enumerate(range(top + 14, G - 22, 21)):
        hung = i == 4
        c.box(a + 1, y, z - 1, y + 11, DRK if hung else BRN[2], OUT)
        if hung:
            c.box(z - 1, y + 1, z + 6, y + 13, BRN[3])
            c.r(z, y + 2, z, y + 12, BRN[5])
        else:
            c.r(a + 2, y + 1, z - 2, y + 1, BRN[4])
            c.r(a + 3, y + 5, a + 3, y + 7, IRN[4])
    c.box(a - 1, G - 21, z + 1, G, OAK[2])                                                                    # the door at its foot
    c.r(a, G - 20, z, G - 20, OAK[4])
    for x in (a + 4, a + 9):
        c.r(x, G - 19, x, G - 1, OAK[1])
    c.r(z - 2, G - 12, z - 2, G - 9, IRN[4])
    # the cap
    k = ((xs - cx) / (r + 3)) ** 2 + ((ys - top - 2) / 32) ** 2 <= 1
    k &= ys <= top + 3 * bow + 1
    c.on(k, TNR[3])
    v = np.arcsin(np.clip((xs - cx) / np.maximum((r + 3) * np.sqrt(np.clip(1 - ((ys - top - 2) / 32) ** 2, .001, 1)), .1), -1, 1))
    c.on(k & (v < -.25), TNR[4])
    c.on(k & (v > .35), TNR[2])
    c.on(k & (v > .95), TNR[1])
    for q in (-1.15, -.75, -.32, .12, .55, .98):
        c.on(k & (np.abs(v - q) < .045 + .02 * (np.abs(q) < .5)), TNR[1 if q > 0 else 2])
        c.on(k & (np.abs(v - q - .10) < .035) & (q < .2), TNR[5])
    c.on(k & (v > -.2) & (v < .5) & (nz(w, h, 6, 84) + (ys - top) * .05 > .25), RST[1])                                  # rust, coming up from the edge
    c.on(k & (ys > top + 3 * bow - 2), TNR[1])
    c.on(k & (np.abs(ys - (top + 3 * bow - 3)) < .6) & (u < .2), TNR[5])
    c.box(cx - 4, top - 37, cx + 4, top - 28, IRN[2])
    c.r(cx - 3, top - 36, cx - 3, top - 29, IRN[4])
    c.box(cx - 6, top - 40, cx + 6, top - 36, IRN[3])
    W.ring_out(c)
    weeds(c, G + 1, ((cx - 28, cx - 12), (cx + 12, cx + 28)), 85)
    return c


MW, MH, MX, MF = 84, 200, 36, 192
HUB = 164                                                                                  # how high over the foot its wheel turns


def windpump():
    """the wind pump over the old well by the field, without its wheel (blades() turns in front of it): four iron legs, a rod that goes down to the water, a tail with a
    faded H. A. on it. Canvas 84 x 200, foot (36, 192); the hub is 164 px over the foot"""
    w, h, cx, G = MW, MH, MX, MF
    c = Cv(w, h)
    hy = G - HUB

    def bar(x0, y0, x1, y1, wd, R, on=None):
        t = Cv(w, h)
        n = int(max(abs(x1 - x0), abs(y1 - y0))) * 2 + 1
        for i in range(n):
            x, y = x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * i / (n - 1)
            if abs(y1 - y0) >= abs(x1 - x0):
                for j in range(wd):
                    t.px(int(round(x)) + j, int(round(y)), R[0 if j == 0 else (2 if j == wd - 1 else 1)])
            else:
                for j in range(wd):
                    t.px(int(round(x)), int(round(y)) + j, R[0 if j == 0 else (2 if j == wd - 1 else 1)])
        W.ring_out(t)
        c.over(t)
    LT, MD, DK = (IRN[4], IRN[3], IRN[2]), (IRN[3], IRN[2], IRN[1]), (IRN[2], IRN[1], IRN[1])
    leg = lambda y, s_, k: cx + s_ * (4 + (y - hy - 10) * k)
    # behind
    for s_ in (-1, 1):
        bar(leg(hy + 12, s_, .10), hy + 12, leg(G - 8, s_, .10), G - 8, 2, DK)
    # the rod and the pipe it works in
    bar(cx, hy + 6, cx, G - 30, 2, (IRN[4], IRN[3], IRN[2]))
    # in front: girts, braces, legs
    L = (hy + 14, hy + 46, hy + 82, hy + 120, G - 4)
    for a, z in zip(L[:-1], L[1:]):
        x0, x1, u0, u1 = leg(a, -1, .165), leg(a, 1, .165), leg(z, -1, .165), leg(z, 1, .165)
        bar(x0, a, u1, z, 1, (IRN[2],))
        bar(x1, a, u0, z, 1, (IRN[3],))
    for y in L[1:-1]:
        bar(leg(y, -1, .165), y, leg(y, 1, .165) + 2, y, 3, MD)
    for s_ in (-1, 1):
        bar(leg(hy + 10, s_, .165), hy + 10, leg(G - 2, s_, .165), G - 2, 3, LT if s_ < 0 else MD)
    # the stage under the wheel
    c.box(cx - 13, hy + 13, cx + 14, hy + 18, WTH[3])
    c.r(cx - 12, hy + 14, cx + 13, hy + 14, WTH[5])
    for x in range(cx - 7, cx + 13, 6):
        c.r(x, hy + 15, x, hy + 17, WTH[1])
    # a ladder up the left leg
    for i in range(24):
        y = hy + 22 + i * 6
        if y > G - 8:
            break
        x = int(round(leg(y, -1, .165)))
        c.r(x + 3, y, x + 9, y, IRN[4])
        c.r(x + 3, y + 1, x + 9, y + 1, OUT)
        c.r(x + 9, y - 5, x + 9, y + 1, IRN[2])
    # its foot: the well's lid, the pump and its spout
    c.box(cx - 17, G - 9, cx + 18, G, STN[3])
    c.r(cx - 16, G - 8, cx + 17, G - 7, STN[5])
    c.r(cx - 16, G - 1, cx + 17, G - 1, STN[1])
    c.r(cx + 5, G - 6, cx + 5, G - 1, STN[1])
    c.box(cx - 3, G - 31, cx + 4, G - 8, '#7a2f2c')
    c.r(cx - 2, G - 30, cx - 1, G - 9, '#b0533e')
    c.r(cx + 3, G - 30, cx + 3, G - 9, '#4c1e24')
    c.box(cx - 5, G - 34, cx + 6, G - 30, '#7a2f2c')
    c.r(cx - 4, G - 33, cx + 5, G - 33, '#c96f50')
    c.box(cx - 13, G - 27, cx - 3, G - 23, '#7a2f2c')
    c.box(cx - 13, G - 24, cx - 10, G - 19, '#5a2428')
    # the head and the tail
    t = Cv(w, h)
    t.r(cx, hy - 1, cx + 24, hy + 1, IRN[3])
    t.r(cx, hy - 1, cx + 24, hy - 1, IRN[4])
    t.on(poly(w, h, [(cx + 22, hy - 5), (cx + 43, hy - 12), (cx + 43, hy + 12), (cx + 22, hy + 5)]), RED[2])
    t.on(poly(w, h, [(cx + 22, hy + 1), (cx + 43, hy + 3), (cx + 43, hy + 12), (cx + 22, hy + 5)]), RED[1])
    t.r(cx + 26, hy - 6, cx + 41, hy - 6, RED[3])
    t.on(poly(w, h, [(cx + 35, hy - 9), (cx + 39, hy - 10), (cx + 39, hy + 11), (cx + 35, hy + 9)]), CRM[2])
    t.on(poly(w, h, [(cx + 35, hy + 2), (cx + 39, hy + 3), (cx + 39, hy + 11), (cx + 35, hy + 9)]), CRM[1])
    W.ring_out(t)
    c.over(t)
    c.box(cx - 5, hy - 5, cx + 6, hy + 8, IRN[2])
    c.r(cx - 4, hy - 4, cx + 5, hy - 4, IRN[4])
    W.ring_out(c)
    weeds(c, G + 1, ((cx - 27, cx - 18), (cx + 19, cx + 29)), 86)
    return c


WHL, WHN = 72, 48                                                                           # a frame of the wheel, and how many there are in one whole turn


def wheel_at(turn):
    """the wheel, turned by `turn` of a whole turn: sixteen sails, one of them bent flat since some winter, so you can see it go round"""
    w = h = WHL
    c = Cv(w, h)
    ys, xs = grid(w, h)
    x, y = xs - 35.5, ys - 35.5
    r = np.hypot(x, y)
    an = np.arctan2(y, x) / (2 * np.pi) - turn
    s = (an * 16) % 1
    n = np.floor(an * 16).astype(int) % 16
    sail = (r > 12.5) & (r < 33) & (s < .62)
    bent = n == 0
    lit = np.cos(np.arctan2(y, x) - np.radians(225)) 
    sail &= ~(bent & (r > 24))
    c.on(sail, TNR[3])
    c.on(sail & (lit > .25), TNR[4])
    c.on(sail & (lit < -.35), TNR[2])
    c.on(sail & (s < .20), TNR[5])
    c.on(sail & (s < .20) & (lit < -.1), TNR[4])
    c.on(sail & (s > .48), TNR[1])
    c.on(sail & bent, RST[1])
    c.on(sail & bent & (s < .3), RST[2])
    k = (np.abs(r - 22) < 1.0)                                                                              # the ring that holds them
    c.on(k, IRN[3])
    for q in range(4):                                                                                       # four arms
        a_ = (turn + q / 4 + .02) * 2 * np.pi
        d = np.abs(x * np.sin(a_) - y * np.cos(a_))
        on = (x * np.cos(a_) + y * np.sin(a_)) > 0
        c.on((d < 1.1) & on & (r < 22), IRN[2])
    c.on(r < 5.2, IRN[1])
    c.on(r < 4.2, IRN[3])
    c.on((r < 4.2) & (x + y < -1.5), IRN[4])
    c.on(r < 1.2, OUT)
    W.ring_out(c)
    return c


def blades():
    """one whole turn, laid out in a row, 48 pictures of 72 x 72"""
    c = Cv(WHL * WHN, WHL)
    for i in range(WHN):
        c.over(wheel_at(i / WHN), i * WHL, 0)
    return c


# ---------------------------------------------------------------- the sheds
OXR = ['#2a1826', '#45223a', '#65303f', '#824145', '#a05a4c', '#c58264']                 # the house's own roof: ox-blood and violet
TEA = ['#143236', '#1f5054', '#2f7470', '#4e9a8c', '#86c3ac']                            # its shutters' green
DW, DH, DX, DF = 118, 134, 57, 124


def spade(c, x, foot, tall=44, R=WTH):
    c.r(x, foot - tall, x + 1, foot - 11, R[4])
    c.r(x + 1, foot - tall, x + 1, foot - 11, R[2])
    c.box(x - 3, foot - tall - 5, x + 4, foot - tall, R[3])
    c.r(x - 1, foot - tall - 3, x + 2, foot - tall - 2, OUT)
    c.grid(x - 4, foot - 12, "ooooooooo\nohhhiiijo\nohhhiiijo\nohhiiiijo\nohhiiiijo\nohhiiiijo\nohhiiijjo\n.ohiiijo.\n..ohijo..\n...ooo...", {'o': OUT, 'h': IRN[4], 'i': IRN[3], 'j': IRN[2]})


def shed():
    """his tool shed: bare boards that have stood in the weather, the house's own roof and its green on the door, a window with jars in it, a spade and a fork where he
    left them. Canvas 118 x 134, foot (57, 124)"""
    w, h, cx, G = DW, DH, DX, DF
    c = Cv(w, h)
    ys, xs = grid(w, h)
    half, fall, ay = 49, 36, 38
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wall = rect(w, h, cx - 37, 30, cx + 37, G - 1) & (ys > line)
    upright(c, wall, WTH, 91, step=6)
    Y.drop(c, wall & (ys <= line + 12), [WTH], 1)
    Y.drop(c, wall & (xs > cx + 27), [WTH], 1)
    for (x0, x1, y) in ((cx - 37, cx - 20, 70), (cx + 20, cx + 37, 70)):
        c.r(x0, y, x1, y + 3, WTH[2], wall)
        c.r(x0, y, x1, y, WTH[4], wall)
        c.r(x0, y + 4, x1, y + 4, WTH[0], wall)
    for a, sd in ((cx - 37, 0), (cx + 33, 1)):                                                                # corner posts
        c.r(a, 70, a + 4, G - 5, WTH[3 if not sd else 2], wall)
        c.r(a, 70, a, G - 5, WTH[5 if not sd else 3], wall)
        c.r(a + 4, 70, a + 4, G - 5, WTH[1], wall)
    ft = rect(w, h, cx - 39, G - 6, cx + 39, G)
    x = cx - 39
    rng = np.random.default_rng(92)
    while x < cx + 40:
        L = int(rng.integers(9, 17))
        c.r(x, G - 6, x + L - 2, G, STN[int(rng.choice([3, 3, 4]))], ft)
        c.r(x, G - 5, x + L - 2, G - 5, STN[5], ft)
        c.r(x, G - 1, x + L - 2, G, STN[2], ft)
        c.r(x + L - 1, G - 6, x + L - 1, G, STN[0], ft)
        x += L
    c.r(cx - 39, G - 6, cx + 39, G - 6, OUT)
    # the door
    a, z, t = cx - 13, cx + 12, 72
    c.box(a - 5, t - 5, z + 5, G - 1, WTH[4])
    c.r(a - 4, t - 4, z + 4, t - 4, WTH[5])
    c.r(z + 2, t - 3, z + 4, G - 2, WTH[2])
    c.box(a - 1, t - 1, z + 1, G - 1, TEA[2])
    for x in (a + 6, a + 13, a + 20):
        c.r(x, t, x, G - 2, TEA[1])
        c.r(x + 1, t, x + 1, G - 2, M(TEA[2], TEA[3], .6))
    c.r(a, t, z, t, TEA[3])
    c.r(a, t, a, G - 2, TEA[4])
    c.r(z, t, z, G - 2, TEA[1])
    for y in (t + 7, G - 14):
        c.r(a, y, z, y + 4, TEA[2])
        c.r(a, y, z, y, TEA[4])
        c.r(a, y + 5, z, y + 5, TEA[0])
        c.r(a, y + 1, a + 9, y + 3, IRN[2])
        c.r(a, y + 1, a + 9, y + 1, IRN[4])
    for i in range(20):
        y = t + 14 + i
        if y < G - 14:
            c.r(a + 2 + int(i * 1.05), G - 16 - i, a + 6 + int(i * 1.05), G - 16 - i, TEA[2])
            c.px(a + 2 + int(i * 1.05), G - 16 - i, TEA[4])
            c.px(a + 7 + int(i * 1.05), G - 16 - i, TEA[0])
    c.r(z - 5, t + 24, z - 3, t + 31, OUT)
    c.r(z - 5, t + 24, z - 4, t + 30, IRN[4])
    c.box(a - 3, G - 3, z + 3, G + 3, WTH[3])                                                                  # a step
    c.r(a - 2, G - 2, z + 2, G - 2, WTH[5])
    c.r(a - 2, G + 2, z + 2, G + 2, WTH[1])
    # the window on the right, and what he kept on its sill
    x0, y0 = cx + 21, 84
    c.box(x0 - 2, y0 - 2, x0 + 13, y0 + 17, WTH[4])
    c.r(x0 - 1, y0 - 1, x0 + 12, y0 - 1, WTH[5])
    S.pane(c, x0 + 1, y0 + 1, x0 + 10, y0 + 14, False)
    c.r(x0, y0, x0 + 11, y0, OUT)
    c.r(x0, y0, x0, y0 + 15, OUT)
    c.r(x0 + 5, y0 + 1, x0 + 6, y0 + 14, WTH[3])
    c.grid(x0 + 1, y0 + 9, "gg...rr..\nhg...sr..\nhg.o.sr..\nhg.o.sr..\nhg.o.sr..\nhg.o.sr..", {'g': '#4f7a6a', 'h': '#8db49a', 'r': '#9a4a34', 's': '#d08050', 'o': '#c9a24a'})
    c.r(x0 - 4, y0 + 17, x0 + 15, y0 + 19, WTH[4])
    c.r(x0 - 4, y0 + 19, x0 + 15, y0 + 19, WTH[1])
    # the peak: a vent, and a horseshoe under it
    c.box(cx - 7, 50, cx + 7, 60, WTH[1])
    for y in (52, 55, 58):
        c.r(cx - 6, y, cx + 6, y, WTH[4])
    # the roof
    m = S.gable_roof(c, cx, ay, half, fall, 27, OXR, 93)
    ms = nz(w, h, 9, 94)
    u = line - ys
    k = m & (xs < cx - 22) & (np.abs(u - 3) < 7 * (1 - ((xs - cx + 36) / 14.) ** 2) + 3 * ms)
    c.on(k, '#5d6a34')
    c.on(k & ~np.roll(k, 1, 0), '#98a350')
    S.rakes(c, cx, ay, half, fall, 4, CRM, OXR)
    W.ring_out(c)
    # against the left wall: a spade and a hay fork
    t = Cv(w, h)
    spade(t, cx - 27, G + 1)
    t.r(cx - 18, G - 53, cx - 17, G - 12, WTH[4])
    t.r(cx - 17, G - 53, cx - 17, G - 12, WTH[2])
    t.grid(cx - 23, G - 13, "..oooooooo..\n.oiiiiiiiio.\noioooiiooio.\noio.oiio.oio\noio.oiio.oio\noio.oiio.oio\noio.oiio.oio\noio.oiio.oio\nojo.ojjo.ojo\nojo.ojjo.ojo\n.o...oo...o.", {'o': OUT, 'i': IRN[4], 'j': IRN[3]})
    W.ring_out(t)
    c.over(t)
    weeds(c, G + 2, ((cx - 40, cx - 32), (cx + 18, cx + 26), (cx + 32, cx + 41)), 95)
    return c


VW, VH, VX, VF = 118, 104, 57, 95


def woodshed():
    """a lean-to for firewood: a tin roof falling this way, one bay open and full of split logs, the other shut behind a plank door. Canvas 118 x 104, foot (57, 95)"""
    w, h, cx, G = VW, VH, VX, VF
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z = cx - 47, cx + 47
    c.r(a, 38, z, G, WTH[2])
    # the open bay
    c.r(a + 4, 40, cx + 14, G - 3, DRK)
    for x in range(a + 10, cx + 12, 9):
        c.r(x, 40, x, 58, '#29222b')
    rng = np.random.default_rng(96)
    _stack(c, ((G - 9.5, 5, a + 10.5), (G - 19.5, 4, a + 15.5), (G - 29.5, 5, a + 10.5), (G - 39.5, 3, a + 15.5)), 96)
    k = rect(w, h, a + 4, 40, cx + 14, 46)
    c.a[k, :3] = (c.a[k, :3] * .45).astype(np.uint8)
    # its posts, the shut bay and the door in it
    k = rect(w, h, cx + 15, 38, z, G - 3)
    upright(c, k, WTH, 97, step=6)
    Y.drop(c, k & (ys < 50), [WTH], 1)
    d0, d1 = cx + 21, z - 7
    c.box(d0, 47, d1, G - 3, WTH[3])
    for x in (d0 + 6, d0 + 12):
        c.r(x, 48, x, G - 4, WTH[1])
    c.r(d0 + 1, 48, d1 - 1, 48, WTH[5])
    for y in (54, G - 16):
        c.r(d0 + 1, y, d1 - 1, y + 3, WTH[4])
        c.r(d0 + 1, y + 4, d1 - 1, y + 4, WTH[0])
        c.r(d0, y + 1, d0 + 7, y + 2, IRN[2])
        c.r(d0, y + 1, d0 + 7, y + 1, IRN[3])
    c.box(d1 - 5, 68, d1 - 2, 72, IRN[3])                                                                       # a padlock
    c.r(d1 - 4, 65, d1 - 3, 67, IRN[4])
    for x, t in ((a, 4), (cx + 12, 4), (z - 4, 4)):
        c.r(x, 38, x + t, G - 1, WTH[4])
        c.r(x, 38, x, G - 1, WTH[5])
        c.r(x + t, 38, x + t, G - 1, WTH[1])
    for x in (a - 2, cx + 10, z - 6):
        c.box(x, G - 4, x + 8, G + 1, STN[3])
        c.r(x + 1, G - 3, x + 7, G - 3, STN[5])
    c.r(a, 36, z, 39, WTH[1])
    # the roof
    k = poly(w, h, [(a - 2, 8), (z + 2, 8), (z + 7, 37), (a - 7, 37)])
    c.on(k, TNR[3])
    U = (xs - cx) / (1 + (ys - 8) * .0035)
    for i, q in enumerate(range(-48, 60, 8)):
        e = k & (np.abs(U - q) < .7)
        c.on(e, TNR[1])
        c.on(k & (np.abs(U - q - 1.3) < .7), TNR[5 if i < 7 else 4])
        if i in (2, 9, 10):
            c.on(k & (U > q + 1.6) & (U < q + 7.4), TNR[2])
        if i in (5, 6):
            c.on(k & (U > q + 1.6) & (U < q + 7.4), TNR[4])
    c.on(k & (nz(w, h, 7, 98) + (ys - 30) * .06 > .62), RST[1])
    c.on(k & (nz(w, h, 7, 98) + (ys - 30) * .06 > .85), RST[2])
    c.on(k & (ys < 10), TNR[5])
    c.on(k & (ys >= 35), TNR[1])
    c.on(k & (np.abs(ys - 34) < .6) & (xs < cx + 20), TNR[5])
    W.ring_out(c)
    weeds(c, G + 2, ((a - 1, a + 9), (cx + 20, cx + 30), (z - 6, z + 6)), 99)
    return c


# ---------------------------------------------------------------- what lies about
def _pumpkin(t, x, y, rx, ry, lit_=False):
    w, h = t.w, t.h
    ys, xs = grid(w, h)
    PUM = T.PUM
    m = ((xs - x) / rx) ** 2 + ((ys - y) / ry) ** 2 <= 1
    t.on(m, PUM[2])
    u = (xs - x) / np.maximum(rx * np.sqrt(np.clip(1 - ((ys - y) / ry) ** 2, .02, 1)), 1)
    t.on(m & (u < -.15), PUM[3])
    t.on(m & (u > .5), PUM[1])
    for z in (-.62, -.22, .22, .62):
        t.on(m & (np.abs(u - z) < .7 / rx), PUM[1 if z < .5 else 0])
    t.on(m & (u > -.55) & (u < -.3) & (ys < y - ry * .15) & (ys > y - ry * .75), PUM[4])
    t.on(m & (ys > y + ry * .72), PUM[1])


def pumpkin(v=0):
    """v 0: a round one; 1: a flat one, paler; 2: one with a face cut in it and a candle behind the face. Canvas 30 x 28, foot (15, 24)"""
    c = Cv(30, 28)
    if v == 1:
        _pumpkin(c, 14.5, 16.5, 12.5, 7.5)
        k = c.m
        c.a[k, :3] = (c.a[k, :3] * .82 + np.array(Y.rgb('#f0d8a0')) * .18).astype(np.uint8)
    else:
        _pumpkin(c, 14.5, 15, 12, 9.6)
    W.ring_out(c)
    top = 8 if v == 1 else 5
    c.grid(13, top - 4, "..ooo\n.o22o\n.o21o\no211o\no2o1o\n.o.o.", {'o': OUT, '2': '#8ca044', '1': '#5c7030'})
    if v == 2:
        c.grid(6, 10, ".oo......oo..\n.oyo....oyo..\noyyyo..oyyyo.\nooooo..ooooo.\n......o......\n.o...oyo...o.\noyo..ooo..oyo\n.oyoyyoyyoyo.\n..oyyyyyyyo..\n...oyooyoo...\n....o..o.....", {'o': '#5c2a1c', 'y': '#ffd860'})
    return c


def barrel():
    """a cask with its lid on. Canvas 34 x 40, foot (17, 36)"""
    c = T.barrel(0) if False else Cv(34, 40)
    ys, xs = grid(34, 40)
    y = (ys - 7) / 29
    r = 11.4 + 2.6 * np.sin(np.clip(y, 0, 1) * np.pi)
    u = (xs - 16.5) / r
    b = 3 * np.sqrt(np.clip(1 - u * u, 0, 1))
    m = (np.abs(u) <= 1) & (ys >= 7) & (ys <= 33 + b)
    c.on(m, OAK[3])
    c.on(m & (u < -.25) & (u > -.8), OAK[4])
    c.on(m & (u < -.42) & (u > -.62), OAK[5])
    c.on(m & (u > .38), OAK[2])
    c.on(m & (u > .78), OAK[1])
    for q in (-.66, -.24, .18, .56):
        c.on(m & (np.abs(u - q) < .045), OAK[1 if q > 0 else 2])
    for y0 in (11, 27):
        k = m & (np.abs(ys - (y0 + b)) < 1.6)
        c.on(k, IRN[2])
        c.on(k & (u < -.3) & (u > -.75), IRN[4])
        c.on(m & (np.abs(ys - (y0 + 2 + b)) < .6), OAK[1])
    k = ((xs - 16.5) / 11.6) ** 2 + ((ys - 7) / 3.6) ** 2 <= 1
    c.on(k, OUT)
    k = ((xs - 16.5) / 10.6) ** 2 + ((ys - 7) / 2.7) ** 2 <= 1
    c.on(k, OAK[4])
    c.on(k & (np.abs(xs - 13) < .6), OAK[2])
    c.on(k & (np.abs(xs - 20) < .6), OAK[2])
    c.on(k & (ys < 6), OAK[5])
    W.ring_out(c)
    return c


def crate():
    """a shut crate, a rope handle on the side. Canvas 38 x 38, foot (19, 34)"""
    c = Cv(38, 38)
    c.box(2, 5, 35, 34, OAK[2])
    c.r(3, 6, 34, 12, OAK[4])                                                                                  # its lid, seen from above
    c.r(3, 6, 34, 6, OAK[5])
    c.r(3, 9, 34, 9, OAK[2])
    c.r(3, 13, 34, 13, OUT)
    for i, y in enumerate((14, 21, 28)):
        c.r(3, y, 34, y + 5, OAK[(3, 3, 2)[i]])
        c.r(3, y, 34, y, OAK[4])
        c.r(3, y + 6, 34, y + 6, OAK[1]) if y < 28 else None
    for i in range(15):
        c.r(9 + i, 30 - i, 13 + i, 30 - i, OAK[4])
        c.px(9 + i, 30 - i, OAK[5])
        c.px(14 + i, 30 - i, OAK[1])
    for x in (3, 30):
        c.r(x, 14, x + 4, 33, OAK[4 if x < 9 else 3])
        c.r(x, 14, x, 33, OAK[5 if x < 9 else 4])
        c.r(x + 4, 14, x + 4, 33, OAK[1])
        for y in (17, 31):
            c.px(x + 2, y, IRN[1])
    W.ring_out(c)
    return c


def _stack(c, rows, seed, R=5.8, dx=11):
    """log ends lying in each other's hollows, the dark between them; rows: (y, how many, x of the first), the lowest first"""
    rng = np.random.default_rng(seed)
    ys, xs = grid(c.w, c.h)
    for (y, n, x0) in rows:
        c.on((np.abs(ys - y) <= 5) & (xs > x0 - 2) & (xs < x0 + (n - 1) * dx + 2), M(WTH[0], OUT, .55))
    for (y, n, x0) in rows:
        for i in range(n):
            W.log(c, x0 + i * dx, y, R, face=int(rng.integers(0, 4)), split=(None, None, None, 'u', None, 'd', None, None)[int(rng.integers(0, 8))] if y != rows[0][0] else None)


def firewood():
    """a small stack of split logs. Canvas 62 x 40, foot (31, 36)"""
    c = Cv(62, 40)
    _stack(c, ((29.5, 5, 8.5), (19.5, 4, 14.5), (9.5, 2, 20.5)), 101)
    W.ring_out(c)
    return c


def lumber():
    """sawn boards, stickered to dry. Canvas 66 x 34, foot (33, 30)"""
    c = Cv(66, 34)
    for x in (8, 50):
        c.box(x, 25, x + 7, 31, OAK[1])
        c.r(x + 1, 26, x + 6, 26, OAK[3])
    for j, (y, a, z, k) in enumerate(((19, 2, 62, 3), (13, 4, 63, 4), (7, 2, 58, 3))):
        c.box(a, y - 3, z, y + 5, OAK[k])
        c.r(a + 1, y - 2, z - 1, y, OAK[4])                                                                       # the top of the board, and its edge
        c.r(a + 1, y - 2, z - 1, y - 2, OAK[5])
        c.r(a + 1, y + 1, z - 1, y + 1, OAK[1])
        c.r(a + 1, y + 4, z - 1, y + 4, OAK[2])
        for (p, q) in ((a + 7 + j * 5, a + 21 + j * 2), (a + 33 - j * 3, a + 40 + j * 4)):
            c.r(p, y + 2 + j % 2, q, y + 2 + j % 2, OAK[2])
        c.r(z - 3, y + 2, z - 1, y + 4, OAK[5])
    W.ring_out(c)
    return c


def bucket():
    """a pail with water in it. Canvas 26 x 30, foot (13, 26)"""
    c = Cv(26, 30)
    ys, xs = grid(26, 30)
    m = (ys >= 10) & (ys <= 26) & (np.abs(xs - 12.5) <= 9.5 - (ys - 10) * .16)
    c.on(m, IRN[3])
    c.on(m & (xs < 9), IRN[4])
    c.on(m & (xs > 16), IRN[2])
    c.on(m & (xs > 19), IRN[1])
    for y in (15, 22):
        c.r(0, y, 25, y, IRN[1], m)
        c.r(0, y + 1, 25, y + 1, '#c3c8cc', m & (xs < 14))
    k = ((xs - 12.5) / 10) ** 2 + ((ys - 10) / 3.4) ** 2 <= 1
    c.on(k, IRN[4])
    k = ((xs - 12.5) / 8.4) ** 2 + ((ys - 10) / 2.3) ** 2 <= 1
    c.on(k, '#2c4a5c')
    c.on(k & (ys < 10) & (xs > 12), '#6f9db0')
    W.ring_out(c)
    for x in range(3, 23):                                                                                      # its bail, up
        y = int(round(9 - 7.5 * np.sqrt(max(0, 1 - ((x - 12.5) / 9.6) ** 2))))
        c.px(x, y, IRN[4] if x < 13 else IRN[2])
        c.px(x, y - 1, OUT)
    c.r(9, 0, 16, 2, OUT)
    c.r(10, 1, 15, 1, OAK[4])
    return c


def _wheel(c, cx, cy, r, n=10):
    ys, xs = grid(c.w, c.h)
    t = Cv(c.w, c.h)
    d = np.hypot(xs - cx, ys - cy)
    an = np.arctan2(ys - cy, xs - cx)
    lit = (xs - cx) + (ys - cy)
    t.on((d <= r) & (d > r - 1.7), IRN[3])
    t.on((d <= r) & (d > r - 1.7) & (lit > r * .5), IRN[1])
    t.on((d <= r - 1.7) & (d > r - 4.2), OAK[3])
    t.on((d <= r - 1.7) & (d > r - 4.2) & (lit < -r * .3), OAK[5])
    t.on((d <= r - 1.7) & (d > r - 4.2) & (lit > r * .6), OAK[2])
    for q in range(n):
        a_ = q * 2 * np.pi / n + .16
        e = np.abs((xs - cx) * np.sin(a_) - (ys - cy) * np.cos(a_))
        on = ((xs - cx) * np.cos(a_) + (ys - cy) * np.sin(a_)) > 0
        t.on((e < .95) & on & (d <= r - 4), OAK[4 if np.cos(a_ - 3.9) > 0 else 2])
    t.on(d <= 3.4, OUT)
    t.on(d <= 2.6, OAK[4])
    t.on(d <= 1.1, IRN[1])
    W.ring_out(t)
    c.over(t)


def cart():
    """his harvest cart, let down on its shafts and still loaded. Canvas 104 x 72, foot (54, 66)"""
    w, h, G = 104, 72, 66
    c = Cv(w, h)
    ys, xs = grid(w, h)
    _wheel(c, 42, G - 14, 12)                                                                                   # the far wheels, darker
    _wheel(c, 80, G - 14, 12)
    k = c.m
    c.a[k, :3] = (c.a[k, :3] * .55).astype(np.uint8)
    t = Cv(w, h)                                                                                               # the shaft, down to the ground on the left
    for q in range(34):
        t.r(34 - q, G - 24 + int(q * .66), 34 - q, G - 21 + int(q * .66), OAK[3])
        t.px(34 - q, G - 24 + int(q * .66), OAK[5])
        t.px(34 - q, G - 21 + int(q * .66), OAK[1])
    W.ring_out(t)
    c.over(t)
    p = Cv(w, h)                                                                                               # the load
    for (x, y, rx, ry) in ((46, G - 41, 9, 7.5), (76, G - 41, 9, 7), (61, G - 47, 10.5, 9), (39, G - 35, 8, 7), (54, G - 36, 9, 7.5), (70, G - 36, 9.5, 8), (85, G - 35, 8, 6.5)):
        q = Cv(w, h)
        _pumpkin(q, x, y, rx, ry)
        W.ring_out(q)
        q.grid(int(x) - 2, int(y - ry) - 3, ".oo..\no21o.\n.o21o\n..oo.", {'o': OUT, '2': '#8ca044', '1': '#5c7030'})
        p.over(q)
    c.over(p)
    b = Cv(w, h)
    for i, y in enumerate((G - 33, G - 26, G - 19)):
        b.r(28, y, 95, y + 6, OAK[(4, 3, 2)[i]])
        b.r(28, y, 95, y, OAK[(5, 4, 3)[i]])
        b.r(28, y + 6, 95, y + 6, OAK[1])
        for (p0, q0) in ((36, 46), (60, 76), (82, 90)):
            b.r(p0 + i * 3, y + 3, q0 + i * 2, y + 3, OAK[(3, 2, 1)[i]])
    for x in (28, 60, 91):
        b.r(x, G - 37, x + 4, G - 12, OAK[3])
        b.r(x, G - 37, x, G - 12, OAK[5])
        b.r(x + 4, G - 37, x + 4, G - 12, OAK[1])
        for y in (G - 30, G - 16):
            b.px(x + 2, y, IRN[1])
    W.ring_out(b)
    c.over(b)
    _wheel(c, 38, G - 12, 12.6)
    _wheel(c, 84, G - 12, 12.6)
    return c


def plough():
    """a walking plough with the grass grown up round it. Canvas 78 x 50, foot (36, 46)"""
    w, h, G = 78, 50, 46
    c = Cv(w, h)
    t = Cv(w, h)
    for q in range(40):                                                                                          # the beam, and the two stilts behind it
        t.r(4 + q, G - 14 - int(q * .22), 4 + q, G - 10 - int(q * .22), OAK[3])
        t.px(4 + q, G - 14 - int(q * .22), OAK[5])
        t.px(4 + q, G - 10 - int(q * .22), OAK[1])
    for (dx, dy, R) in ((5, -5, 2), (0, 0, 4)):
        for q in range(32):
            x, y = 40 + dx + q, G - 14 + dy - int(q * .75 + max(0, q - 22) * -.55)
            t.r(x, y, x, y + 3, OAK[R - 1])
            t.px(x, y, OAK[R])
            t.px(x, y + 3, OAK[1])
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)
    t.on(poly(w, h, [(20, G), (34, G - 20), (48, G - 22), (50, G - 8), (40, G)]), IRN[3])
    t.on(poly(w, h, [(20, G), (34, G - 20), (38, G - 20), (28, G)]), IRN[4])
    t.on(poly(w, h, [(42, G - 21), (48, G - 22), (50, G - 8), (44, G - 2)]), IRN[2])
    t.on(poly(w, h, [(33, G - 4), (46, G - 9), (47, G - 5), (40, G)]), RST[1])
    t.r(24, G - 18, 26, G - 3, IRN[2])
    t.r(24, G - 18, 24, G - 3, IRN[4])
    W.ring_out(t)
    c.over(t)
    q = Cv(w, h)
    _wheel(q, 8, G - 7, 7, 6)
    c.over(q)
    weeds(c, G + 1, ((14, 24), (32, 44), (50, 58)), 102)
    return c


def sign_farm():
    """the board at the gate, hung from a post's arm: HOLLOW ACRE, cream on green, and a pumpkin. Canvas 70 x 78, foot (12, 74)"""
    w, h, G = 74, 78, 74
    c = Cv(w, h)
    t = Cv(w, h)
    t.r(9, 6, 14, G, WTH[3])
    t.r(9, 6, 10, G, WTH[5])
    t.r(13, 6, 14, G, WTH[1])
    t.r(8, 3, 15, 5, WTH[4])
    t.r(15, 12, 66, 15, WTH[3])
    t.r(15, 12, 66, 12, WTH[5])
    t.r(15, 15, 66, 15, WTH[1])
    for q in range(11):
        t.r(15 + q, 27 - q, 17 + q, 27 - q, WTH[2])
        t.px(15 + q, 27 - q, WTH[4])
    W.ring_out(t)
    c.over(t)
    for x in (27, 61):
        for y in (17, 19, 21):
            c.r(x, y, x + 1, y, IRN[4])
            c.r(x - 1, y - 1, x - 1, y + 1, OUT)
            c.r(x + 2, y - 1, x + 2, y + 1, OUT)
    b = Cv(w, h)
    b.on(rect(w, h, 19, 23, 70, 49), T.GRN[2])
    b.r(19, 23, 70, 23, T.GRN[4])
    b.r(19, 23, 19, 49, T.GRN[4])
    b.r(19, 48, 70, 49, T.GRN[1])
    b.r(69, 24, 70, 49, T.GRN[1])
    for (x0, y0, x1, y1) in ((21, 25, 68, 25), (21, 47, 68, 47), (21, 25, 21, 47), (68, 25, 68, 47)):
        b.r(x0, y0, x1, y1, CRM[2])
    W.ring_out(b)
    T.word(b, 45 - T.width('HOLLOW') // 2, 28, 'HOLLOW', CRM[4], T.GRN[0])
    T.word(b, 45 - T.width('ACRE') // 2, 38, 'ACRE', CRM[4], T.GRN[0])
    c.over(b)
    weeds(c, G + 1, ((4, 8), (15, 20)), 103)
    return c


FEET = {'barn': (134, 238), 'barn_open': (134, 238), 'silo': (38, 206), 'windpump': (36, 192), 'blades': (36, 64), 'shed': (57, 124), 'woodshed': (57, 95), 'cart': (54, 66), 'plough': (36, 46), 'sign_farm': (12, 74),
        'pumpkin': (15, 24), 'pumpkin_pale': (15, 24), 'jack': (15, 24), 'barrel': (17, 36), 'crate': (19, 34), 'firewood': (31, 36), 'lumber': (33, 30), 'bucket': (13, 26)}
MAKE = {'barn': lambda: barn(False), 'barn_open': lambda: barn(True), 'silo': silo, 'windpump': windpump, 'blades': blades, 'shed': shed, 'woodshed': woodshed, 'cart': cart, 'plough': plough, 'sign_farm': sign_farm,
        'pumpkin': pumpkin, 'pumpkin_pale': lambda: pumpkin(1), 'jack': lambda: pumpkin(2), 'barrel': barrel, 'crate': crate, 'firewood': firewood, 'lumber': lumber, 'bucket': bucket}
