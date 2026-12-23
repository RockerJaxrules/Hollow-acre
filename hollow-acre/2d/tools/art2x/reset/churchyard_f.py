#!/usr/bin/env python3
"""churchyard_f.py: the churchyard's pixels, ROUND 2: the first place the player ever stands. Same rules as the farmhouse yard (yard_f.py on):
1 art px = 1 game px, 32 px a pace, light from the top left, one warm outline on things and none on the ground. Every pixel is typed or
ruled by hand. The funeral scene (src/cut3scenes.js) and the play after it (src/story3.js) dress the same place, so the grave here is cut
to their own opening: 50 x 76 px about its middle.

  pit() coffin() straps() heap() filled()      the one open grave, his coffin, its ropes, the earth out of it, and the grave closed
  slab() block() cross() wood()                three kinds of headstone and the wooden crosses
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import yard_f as Y
import yard2_f as Z
import yard3_f as W
import yard4_f as X4

Cv, M, rgb, OUT, edge, poly = Y.Cv, Y.M, Y.rgb, Y.OUT, Y.edge, Y.poly
EAR = ['#2b1b1b', '#452c26', '#614132', '#7f5b41', '#9d7753']                        # earth new out of the ground, still wet
CLAY = ['#4a2c22', '#6e4229', '#925d34', '#b27d47']                                    # the clay from lower down
STN = ['#34303c', '#54525c', '#777673', '#98968b', '#b9b5a4', '#d3ceb9']               # gravestone: violet in the shade, warm in the light
SLT = ['#2c2e3d', '#454b5c', '#626b78', '#808a92', '#a2aaa9', '#c2c6be']               # slate: colder and bluer
IRN = ['#1d1a24', '#34333f', '#50525f', '#777b86', '#a3a8ad']
MOS = ['#3d4a30', '#566638', '#768344', '#98a052']
COF = ['#2a1716', '#43231e', '#5f3425', '#82492c', '#aa6c3c', '#cf9658']               # his coffin: plain oiled oak, red-brown
BRS = ['#5e4120', '#97702c', '#cfa445', '#f2da8a']
nz = X4.Z_noise


def grid(w, h):
    ys, xs = np.mgrid[0:h, 0:w]
    return ys.astype(float), xs.astype(float)


def lit(h, k=1.0):
    """how much light a heap of ground takes from the top left, from its height in px"""
    gy, gx = np.gradient(h)
    return k * (gx * .62 + gy * .78)


def tones(c, mask, v, ramp, cuts):
    """v cut into the ramp's steps, each a whole patch"""
    t = np.digitize(v, cuts)
    for q in range(len(ramp)):
        c.on(mask & (t == q), ramp[q])


def lumps(w, h, pts):
    """a height in px from round clods: (x, y, r, tall)"""
    ys, xs = grid(w, h)
    H = np.zeros((h, w))
    for (x, y, r, t) in pts:
        d = np.hypot(xs - x, (ys - y) * 1.15) / r
        H = np.maximum(H, t * np.sqrt(np.clip(1 - d * d, 0, 1)))
    return H


# ================================================================ the open grave
GW, GH = 50, 76                                     # the scene's own opening
PW, PH = 124, 128                                   # the canvas; the grave's middle at (62, 64)
PX, PY = 62 - GW // 2, 64 - GH // 2


def pit(wet=True):
    """the grave, cut square through turf into dark earth and then clay: the far side's face, the floor with a skin of rain on it, a lip of cut
    turf all round, and the ground trodden bare about it. Flat on the ground; middle at (62, 64)"""
    c = Cv(PW, PH)
    ys, xs = grid(PW, PH)
    x0, y0, x1, y1 = PX, PY, PX + GW - 1, PY + GH - 1
    # trodden ground: ragged, darker the nearer
    d = np.hypot(np.clip(np.maximum(x0 - xs, xs - x1), 0, None) / 1.0, np.clip(np.maximum(y0 - ys, ys - y1), 0, None) / .85)
    n = nz(PW, PH, 17, 5) * 11 + nz(PW, PH, 4, 6) * 8
    c.on(d + n < 18, EAR[3])
    c.on((d + n < 18) & (nz(PW, PH, 9, 7) > .10), EAR[4])
    c.on(d + n * .8 < 9, EAR[2])
    c.on((d + n * .8 < 9) & (nz(PW, PH, 6, 8) > .16), EAR[3])
    rng = np.random.default_rng(12)
    for _ in range(52):                                                                 # crumbs off the spade
        a = rng.uniform(0, 6.283)
        x, y = 62 + np.cos(a) * (GW / 2 + rng.uniform(5, 18)), 64 + np.sin(a) * (GH / 2 + rng.uniform(4, 13))
        g = ('.cb\ndcb\nba.', 'dc.\ncbb\n.a.', 'cb\nba', 'dcb\nbba')[int(rng.integers(0, 4))]
        c.grid(int(x), int(y), g, {'d': EAR[4], 'c': EAR[3], 'b': EAR[1], 'a': EAR[0]})
    # the cut: turf two px thick, then the hole
    hole = (xs >= x0) & (xs <= x1) & (ys >= y0) & (ys <= y1)
    wob = np.round(nz(PW, PH, 7, 11) * 2.2)
    lip = (xs >= x0 - 2) & (xs <= x1 + 2) & (ys >= y0 - 2 + wob * .5) & (ys <= y1 + 2)
    c.on(lip, EAR[1])
    c.on(lip & (ys > y1), EAR[4])                                                           # the near lip looks at the sky
    c.on(lip & (ys > y1 + 1), EAR[2])
    c.on(lip & (xs > x1), EAR[3])
    c.on(lip & (xs < x0), EAR[0])
    c.on(hole, Y.DARK)
    # the far face, thirty rows of it: topsoil, a line of stones, clay, then too dark to say
    v = ys - y0 + nz(PW, PH, 8, 13) * 5 + nz(PW, PH, 22, 14) * 6
    face = hole & (ys < y0 + 31)
    for (a, b, col) in ((-9, 3, EAR[0]), (3, 9, EAR[2]), (9, 13, EAR[1]), (13, 20, CLAY[1]), (20, 25, CLAY[0]), (25, 60, EAR[0])):
        c.on(face & (v >= a) & (v < b), col)
    for (x, y, w) in ((6, 5, 5), (17, 7, 4), (31, 4, 6), (41, 8, 4), (11, 15, 6), (27, 17, 5), (38, 14, 5), (21, 13, 3)):      # where the spade came down, and roots
        c.r(x0 + x, y0 + y, x0 + x + w, y0 + y, EAR[3] if y < 10 else CLAY[2])
        c.r(x0 + x + 1, y0 + y + 1, x0 + x + w, y0 + y + 1, EAR[1] if y < 10 else CLAY[0])
    for (x, y, k) in ((9, 11, 0), (24, 10, 1), (35, 11, 2), (45, 12, 0)):
        c.grid(x0 + x, y0 + y, ('.ee.\needc\n.cc.', 'eed\ndcc', '.ed\needc\ncc.')[k], {'e': STN[3], 'd': STN[2], 'c': STN[1]})
    for (x, y, L, s) in ((14, 2, 6, 1), (33, 2, 5, -1), (43, 3, 7, -1)):
        for q in range(L):
            c.px(x0 + x + int(q * .4 * s), y0 + y + q, EAR[4] if q < 2 else EAR[3], hole)
    # the sides, seen edge on, and the floor
    side = hole & (ys >= y0 + 2)
    c.on(side & (xs < x0 + 3) & (ys < y1), EAR[0])
    c.on(side & (xs > x1 - 3), CLAY[0])
    c.on(side & (xs > x1 - 1) & (ys < y0 + 44), EAR[2])
    fl = hole & (ys >= y0 + 31) & (xs >= x0 + 3) & (xs <= x1 - 3)
    c.on(fl, '#1c1218')
    if wet:                                                                                 # a hand's depth of rain at the near end, the sky in it
        p = ((xs - 61) / 18) ** 2 + ((ys - (y1 - 13)) / 7) ** 2 + nz(PW, PH, 9, 18) * .8 < 1
        c.on(fl & p, '#2c2a3a')
        c.on(fl & p & (np.abs(ys - (y1 - 15)) < 1.1) & (np.abs(xs - 58) < 9 + nz(PW, PH, 5, 19) * 9), '#4c5266')
    c.on(hole & (ys > y1 - 3), '#130c11')
    # grass hanging over the far edge and standing at the near one
    for i in range(34):
        x = int(x0 - 1 + i * 1.55)
        if rng.random() < .62:
            L = int(rng.integers(2, 5))
            for q in range(L):
                c.px(x + (q > 1) * int(rng.integers(0, 2)), y0 - 3 + q, W.GR[2 if q < 1 else 1 if q < 3 else 0])
    return c


COFW, COFH = 40, 70


def coffin(foot=0):
    """his coffin from above and from its foot: shouldered, oiled oak, a brass plate with nothing on it and three handles a side. Canvas 40 x 70,
    its lid's middle at (20, 31); the foot end's face is the last nine rows"""
    c = Cv(COFW, COFH)
    lid = lambda g=0: poly(COFW, COFH, [(11 + g, 1 + g), (28 - g, 1 + g), (35 - g, 18), (28 - g, 59 - g), (11 + g, 59 - g), (4 + g, 18)])
    low = np.zeros((COFH, COFW), bool)
    for q in range(1, 9):
        low |= np.roll(lid(), q, 0)
    low &= ~lid()
    ys, xs = grid(COFW, COFH)
    c.on(low, COF[1])
    c.on(low & (xs < 20) & (ys < 59), COF[2])
    c.on(low & (ys >= 60), COF[2])                                                         # the foot end
    c.on(low & (ys >= 60) & (xs > 20), COF[1])
    c.on(low & (ys == 60), COF[0])
    c.on(lid(), COF[3])
    c.on(lid(2), COF[4])
    g = lid(2)
    for x in (13, 20, 27):                                                                  # three boards
        c.on(g & (xs == x), COF[3])
    for (x, ya, yb) in ((9, 14, 24), (10, 30, 47), (16, 6, 14), (17, 40, 54), (23, 9, 20), (24, 44, 52), (30, 16, 27)):
        c.on(g & (xs == x) & (ys >= ya) & (ys <= yb), M(COF[3], COF[4], .45))
    c.on(g & (xs + ys * .45 < 21), COF[5])
    c.on(g & (xs - 1 + ys * .45 < 19) & (ys < 12), M(COF[5], '#e0b478', .35))
    c.on(g & (xs + ys * .2 > 38), COF[3])
    rim = lid() & ~lid(1)
    c.on(rim & (xs + ys * .3 < 20), COF[5])
    c.on(lid(1) & ~lid(2) & (xs > 24), COF[2])
    # a plain cross let into the lid, and the plate, bare
    c.r(19, 10, 20, 27, BRS[1])
    c.r(15, 15, 24, 16, BRS[1])
    c.r(19, 10, 19, 26, BRS[2])
    c.r(15, 15, 23, 15, BRS[2])
    c.px(19, 10, BRS[3])
    c.box(14, 33, 25, 39, BRS[2], out=BRS[0]) if False else None
    c.r(14, 33, 25, 39, BRS[0])
    c.r(15, 34, 24, 38, BRS[2])
    c.r(15, 34, 21, 34, BRS[3])
    c.r(16, 38, 24, 38, BRS[1])
    for (x, y, s) in ((4, 24, -1), (6, 36, -1), (8, 48, -1), (35, 24, 1), (33, 36, 1), (31, 48, 1)):       # handles
        c.r(x - (s < 0), y, x + (s > 0), y + 4, BRS[1])
        c.px(x, y, BRS[3] if s < 0 else BRS[2])
    if foot:                                                                                   # its foot end is the same wood as its lid, two boards deep, with its own handle
        f = low & (ys >= 60) & (ys <= 66)
        c.a[low & (ys > 66)] = 0
        c.on(f, COF[3])
        c.on(f & (xs < 20), COF[4])
        c.on(f & (ys == 60), COF[1])
        c.on(f & (ys == 61), COF[4])
        c.on(f & (ys == 66), COF[2])
        c.r(16, 63, 23, 63, BRS[1])
        c.r(16, 62, 23, 62, BRS[3])
    W.ring_out(c)
    c.on(edge(c.m) & (ys >= (65 if foot else 67)), OUT)
    return c


def strap(c, pts, wd=2):
    """a webbing strap or a rope, pale, twisted, along a bent line"""
    P = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = int(max(abs(bx - ax), abs(by - ay)) * 2) + 1
        P += [(ax + (bx - ax) * q / n, ay + (by - ay) * q / n) for q in range(n)]
    for (x, y) in P:
        c.r(int(round(x)) - 1, int(round(y)) - 1, int(round(x)) + wd, int(round(y)) + wd, OUT)
    for i, (x, y) in enumerate(P):
        k = (i // 3) % 3
        c.r(int(round(x)), int(round(y)), int(round(x)) + wd - 1, int(round(y)) + wd - 1, ('#d9c49a', '#bfa67a', '#957a56')[k])


def boards_():
    """the two boards laid along the grave for the bearers to stand on: canvas and middle as the pit's"""
    c = Cv(PW, PH)
    D = ['#4a3a38', '#6d5a4e', '#8d7862', '#a8927a', '#c0ab8c']
    for (x, y, h, s) in ((PX - 13, PY - 5, GH + 11, 0), (PX + GW + 2, PY - 3, GH + 10, 1)):
        for q in range(h + 1):
            dx = int(round((q / h - .5) * (1.6 if s else -1.4)))
            c.r(x + dx, y + q, x + dx + 10, y + q, D[2])
            c.px(x + dx + 1, y + q, D[4 if q < h - 3 else 3])
            c.r(x + dx + 8, y + q, x + dx + 9, y + q, D[1])
            if (q + 7 * s) % 29 < 17:
                c.px(x + dx + 4 + s, y + q, D[1 if q % 29 < 11 else 3])
            if 8 < (q + 11 * s) % 37 < 20:
                c.px(x + dx + 6, y + q, D[3])
        c.r(x - 1, y + h + 1, x + 11, y + h + 2, D[0])
        for (u, v) in ((3, 9), (7, 9), (3, h - 9), (7, h - 9)):
            c.px(x + u, y + v, D[0])
    W.ring_out(c)
    return c


HANDS = ((-45, -46), (-45, -14), (45, -46), (45, -14))                              # where the scene's bearers hold them, from the grave's middle


def straps(down=1.0, hands=HANDS, end=6):
    """the two ropes with his weight on them: from the bearers' hands, over the grave's edge, straight down and under the coffin. Each is one tight
    line a side with a hand's length hanging free. hands: the four holds, back then front on each side. Canvas 156 x 140, middle at (78, 76)"""
    c = Cv(156, 140)
    dp = 30 * down
    for i, (hx, hy) in enumerate(hands):
        s = -1 if hx < 0 else 1
        q = i % 2                                                                          # 0 the back rope, 1 the front one
        yi = -GH / 2 + (18, 50)[q] + dp * .55
        a, b = (78 + s * (14.5 - 2.5 * q), 76 + yi + 5), (78 + hx, 76 + hy)
        n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)
        P = [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n + 1.2 * np.sin(np.pi * t / n)) for t in range(n + 1)]
        P += [(b[0] + s * t * .22, b[1] + t) for t in range(end + 1)]                         # past the hands it just hangs
        for (x, y) in P:
            c.r(int(round(x)) - 1, int(round(y)) - 1, int(round(x)) + 2, int(round(y)) + 2, OUT)
        for t, (x, y) in enumerate(P):
            k = (int(round(x)) * 2 + int(round(y))) % 5
            X, Y_ = int(round(x)), int(round(y))
            c.r(X, Y_, X + 1, Y_ + 1, '#b39a6e' if k > 1 else '#8b7350')
            c.px(X, Y_, '#e3d0a4' if k > 1 else '#b39a6e')
    return c


def coil():
    """the ropes taken up again: one coil on the grass, its end across it. Canvas 26 x 18, foot row 16"""
    c = Cv(26, 18)
    for (r, dy) in ((9.0, 3), (7.6, 1), (8.4, -1)):
        t = np.linspace(0, 6.283, 40)
        strap(c, [(12 + r * np.cos(a), 8 + dy + r * .46 * np.sin(a)) for a in t])
    strap(c, [(14, 11), (19, 13), (23, 12)])
    return c


# ================================================================ the earth out of it
def heap(cloth=True, spades=True):
    """the earth out of the grave, thrown up on one side: topsoil at the bottom and clay on top, as it came, clods rolled to the foot; a wet
    canvas thrown half over it, two spades stood in it. Canvas 112 x 76, foot row 68"""
    WD, HT = 112, 76
    c = Cv(WD, HT)
    ys, xs = grid(WD, HT)
    rng = np.random.default_rng(31)
    top = np.zeros(WD)
    for (cx, w, h) in ((36, 34, 27), (62, 36, 33), (86, 24, 19)):
        u = (np.arange(WD) - cx) / w
        top = np.maximum(top, h * np.clip(1 - np.abs(u) ** 1.9, 0, None))
    top += (nz(WD, 4, 2, 3)[1] * 2.2 + 0) * (top > 3)
    foot = 66 - 5 * np.clip((np.abs(np.arange(WD) - 57) / 52) ** 2.4, 0, 1)
    m = (ys >= 66 - top[None, :]) & (ys <= foot[None, :]) & (top[None, :] > 1.5)
    H = np.where(m, (ys - (66 - top[None, :])), 0)
    pts = []
    for _ in range(170):
        x, y = rng.uniform(4, WD - 4), rng.uniform(30, 67)
        if m[min(HT - 1, int(y)), int(x)]:
            r = rng.choice([1.8, 2.6, 3.4, 4.6], p=[.35, .33, .22, .10])
            pts.append((x, y, r, r * .9))
    L = lumps(WD, HT, pts)
    u = np.clip((ys - (66 - top[None, :])) / np.maximum(top[None, :], 1), 0, 1)
    side = (xs - 58) / 52
    v = .62 - .55 * u - .34 * side + lit(L, .30) + nz(WD, HT, 9, 33) * .35
    tones(c, m, v, EAR, (-.16, .10, .38, .72))
    cl = m & (u < .55 + nz(WD, HT, 14, 35) * .8) & (nz(WD, HT, 17, 36) + .12 > 0)                # clay came out last and lies on top
    t = np.digitize(v, (-.10, .20, .60))
    for q in range(4):
        c.on(cl & (t == q), CLAY[q])
    roll = Cv(WD, HT)                                                                          # they lie on the grass, so no outline
    for (x, y) in ((9, 66), (20, 68), (31, 67), (74, 68), (88, 67), (101, 65), (52, 69), (15, 63), (97, 68)):          # clods that rolled
        roll.grid(x, y - 1 + x % 2, ('.dc.\ndccb\n.ba.', 'dc.\nccb\nba.', '.c\nbb')[(x + y) % 3], {'d': EAR[4], 'c': EAR[3], 'b': EAR[1], 'a': EAR[0]})
    for (x, y) in ((29, 48), (47, 60), (70, 52), (83, 60), (22, 60), (60, 44)):
        c.grid(x, y, '.fe.\nfeed\n.dd.', {'f': STN[4], 'e': STN[3], 'd': STN[1]})
    W.calm(c)
    if cloth:                                                                                  # the canvas: over the right shoulder, its hem in folds, a corner turned back
        CL = ['#2a383d', '#40565a', '#5a7571', '#7c978c', '#a9bcab']                              # oilcloth, once green: nothing else here is, so it can't be stone
        a = np.arange(WD)
        FO = [(60, 57), (66, 67), (73, 78), (80, 88), (87, 97), (93, 105)]                          # the folds: where each leaves the ridge, where it meets the hem
        bx = np.array([q for _, q in FO], float)
        near = np.abs(a[:, None] - bx[None, :]).min(1)
        hem = 63 + np.clip(3.2 - near * .75, 0, 3.2) - 10 * np.clip((62 - a) / 8, 0, 1) - 3 * np.clip((a - 100) / 6, 0, 1)      # it hangs lowest where a fold comes down
        k = (m | np.roll(m, -2, 0) | np.roll(m, -3, 0) | np.roll(m, 1, 0)) & (xs > 56 - np.clip(ys - 34, 0, 30) * .16) & (ys < hem[None, :]) & (xs < 109)
        k = ndi.binary_fill_holes(ndi.binary_opening(k, iterations=1))
        tp = np.array([np.nonzero(k[:, x])[0].min() if k[:, x].any() else 0 for x in range(WD)])
        t_ = np.clip((ys - tp[None, :]) / np.maximum(hem[None, :] - tp[None, :], 1), 0, 1)
        c.on(k, CL[2])
        c.on(k & (xs > 84 + 8 * t_), CL[1])
        c.on(k & (t_ < .30) & (xs < 92), CL[3])                                                    # the ridge looks at the sky
        for i, (xa, xb) in enumerate(FO):
            for y in range(HT):
                for x in range(WD):
                    if not k[y, x] or t_[y, x] < .10 + .12 * (i % 2):
                        continue
                    d = x - (xa + (xb - xa) * t_[y, x])
                    w_ = 1 + 2.6 * t_[y, x]
                    if 0 <= d < w_ * .8:
                        c.px(x, y, CL[0 if d < 1 and t_[y, x] > .35 else 1])
                    elif -w_ <= d < 0:
                        c.px(x, y, CL[4 if i < 3 and d >= -1.6 else 3])
        h_ = k & ~np.roll(k, -4, 0)                                                              # the hem: a band turned under and stitched, an eyelet to each fold
        c.on(h_ & ~np.roll(h_, 1, 0), CL[1])
        c.on(h_ & np.roll(h_, 1, 0), CL[3])
        c.on(h_ & np.roll(h_, 1, 0) & (xs > 90), CL[2])
        e = k & ~np.roll(k, -1, 0)
        c.on(e, CL[0])
        for xb in (62, 72, 83, 92, 101):
            y = np.nonzero(k[:, xb])[0]
            if len(y):
                c.px(xb, y.max() - 2, OUT)
        c.on(np.roll(e, 1, 0) & m & ~k, EAR[0])
        c.on(k & ~np.roll(k, 1, 1) & (ys > tp[None, :] + 2), CL[4])                                  # its near edge, turned up to the light
        c.on(k & ~np.roll(k, 1, 0), CL[4])
        for (x, y, w_, h_2) in ((68, 33, 11, 7),):                                                    # one stone to hold it down
            s_ = ((xs - x - w_ / 2) / (w_ / 2)) ** 2 + ((ys - y - h_2 / 2) / (h_2 / 2)) ** 2 <= 1.05
            c.on(ndi.binary_dilation(s_), OUT)
            c.on(s_, STN[3])
            c.on(s_ & (ys <= y + 2), STN[5])
            c.on(s_ & (ys >= y + h_2 - 1), STN[1])
    body = Cv(WD, HT)
    body.over(c)
    W.ring_out(body)
    out = Cv(WD, HT)
    if spades:
        for (x, y, ln, t) in ((27, 44, 36, -.10), (41, 38, 34, .12)):
            for q in range(ln):
                X = int(round(x + t * q))
                out.r(X, y - q, X + 1, y - q, Y.DECK[3])
                out.px(X, y - q, Y.DECK[4] if q % 9 else Y.DECK[2])
            X, Yy = int(round(x + t * ln)), y - ln
            out.r(X - 3, Yy, X + 4, Yy + 1, Y.DECK[3])
            out.r(X - 3, Yy, X + 3, Yy, Y.DECK[4])
        W.ring_out(out)
    base = Cv(WD, HT)
    base.over(roll)
    base.over(out)
    out = base
    out.over(body)
    if spades:                                                                                # the blades' shoulders stand clear of the earth
        for (x, y) in ((27, 45), (41, 39)):
            out.grid(x - 4, y - 3, 'ooooooooo\noihhhhgfo\noihhhggfo\noihhhggfo\n.oihhggo.', {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[2], 'f': IRN[1]})
    return out


def filled(flowers=True):
    """the grave closed: a low mound of new earth, shorter than she is across, sloping off every way, with the clods that rolled lying in the grass and the
    spade's flat marks on it; flowers at its head. Canvas and middle as the pit's; nothing stands over it, so it lies flat with the ground"""
    c = Cv(PW, PH)
    ys, xs = grid(PW, PH)
    rng = np.random.default_rng(9)
    n = nz(PW, PH, 11, 41) + .55 * nz(PW, PH, 4, 40)
    u, v = (xs - 62) / 21, (ys - 65) / 35
    d = (np.abs(u) ** 2.1 + np.abs(v) ** 2.3) ** (1 / 2.2) + n * .17
    skirt = (d < 1.34) & (nz(PW, PH, 5, 44) + .7 * nz(PW, PH, 2, 45) > (d - 1.05) * 1.9 - .16 - .22 * (u + .4 * v))                        # loose earth thinning into the grass: no ring
    c.on(skirt, EAR[3])
    c.on(skirt & (nz(PW, PH, 4, 46) > .10), EAR[2])
    m = d < 1
    H = np.where(m, (1 - np.clip(d, 0, 1) ** 2) * 8, 0)
    pts = []
    for _ in range(190):
        x, y = rng.uniform(38, 86), rng.uniform(28, 102)
        if m[int(y), int(x)]:
            r = rng.choice([1.6, 2.3, 3.2], p=[.45, .37, .18])
            pts.append((x, y, r, r * .7))
    v_ = .52 + np.maximum(lit(ndi.gaussian_filter(H, 2), .95), -.34) + lit(lumps(PW, PH, pts), .24) + nz(PW, PH, 13, 43) * .30
    tones(c, m, v_, EAR, (-.60, .04, .40, .84))
    c.on(m & (d > .86) & (u + .5 * v > .2) & (nz(PW, PH, 2, 49) + .5 * nz(PW, PH, 5, 50) > .02), EAR[2])                 # its lee side runs out into loose crumbs and ends no harder than it began
    for (x, y, w, h, t) in ((49, 58, 11, 9, .3), (62, 74, 12, 10, -.25)):                                             # where the back of a spade patted it down: a lit edge and no more
        k = (np.abs(xs - x - w / 2 - (ys - y) * t) < w / 2) & (ys >= y) & (ys < y + h) & m
        c.on(k & (v_ > .1), EAR[3])
        c.on(k & (ys == y), EAR[4])
        c.on(k & ~np.roll(k, 1, 1) & (ys < y + h - 2), EAR[4])
        c.on(k & ~np.roll(k, -1, 1) & (ys > y + 1), EAR[2])
    W.calm(c)
    G_ = ('.dc.\ndccb\nbba.', 'dc.\nccb\n.ba', '.c\nbb', 'dccb\n.ba.', 'c\nb')
    P = {'d': EAR[4], 'c': EAR[3], 'b': EAR[2], 'a': EAR[1]}
    for i in range(40):                                                                                              # what rolled: near the foot and the right side most
        a = rng.uniform(0, 6.283)
        r = 1.10 + rng.exponential(.20)
        x, y = 62 + np.cos(a) * 21 * r, 65 + np.sin(a) * 35 * min(r, 1.5)
        c.grid(int(x), int(y), G_[int(rng.integers(0, 5 if r > 1.3 else 4))], P)
    if flowers:                                                                                # what they had: asters and late roses, tied with string
        G = {'s': '#3d5230', 't': '#5d7440', 'w': '#ece4d0', 'v': '#c9bfae', 'p': '#8d6a9a', 'q': '#b48fbd', 'r': '#9a3438', 'R': '#c4524a', 'y': '#e0b04a', 'k': '#c9b083', 'o': OUT}
        c.grid(47, 36, """
....pp..ww......
..pqyqpwwyw.rr..
..ppqpwwvw.rRRr.
.wwtppstv.trRRr.
wwywtsstspp.rrt.
.wwvtstspqqps...
...ttsstsppt....
.....tsskst.....
......skks......
......tsst......
.....ts.ts......
""", G)
        c.grid(65, 44, """
..rr....
.rRRr.ww
.rRRrwwyw
..rrt.vv
...ts.t.
....kst.
....sts.
...ts..s
""", G)
    return c


AW, AH = 92, 84


def rock(c, x, y, v=0):
    """a field stone about 18 x 13, three planes of it: the top in the light, a face, a dark side"""
    P = ([(3, 5), (7, 1), (13, 0), (18, 4), (19, 9), (15, 13), (5, 13), (1, 10)], [(1, 7), (4, 2), (10, 0), (16, 2), (19, 7), (17, 12), (8, 14), (2, 12)])[v % 2]
    T = ([(4, 5), (7, 2), (13, 1), (17, 4), (11, 7), (6, 7)], [(3, 6), (5, 3), (10, 1), (15, 3), (14, 6), (7, 8)])[v % 2]
    S = ([(17, 4), (18, 9), (15, 12), (12, 12), (12, 7)], [(16, 3), (18, 7), (16, 11), (11, 13), (13, 7)])[v % 2]
    mv = lambda Q: poly(c.w, c.h, [(x + a, y + b) for a, b in Q])
    m = mv(P)
    c.on(ndi.binary_dilation(m), OUT)
    c.on(m, STN[3])
    c.on(mv(S) & m, STN[2])
    c.on(mv(T) & m, STN[5])
    c.r(x + 5, y + 10, x + 8, y + 10, STN[2])


def ahead(v=0):
    """a grave dug ahead of need and boarded over: old planks across it on two bearers, a stone on them so the wind leaves them alone, the turned earth gone
    to weed; one board is short, and there it's black. Flat, middle at (46, 42), the opening under it 42 x 58"""
    c = Cv(AW, AH)
    ys, xs = grid(AW, AH)
    d = np.hypot(np.clip(np.abs(xs - 46) - 21, 0, None), np.clip(np.abs(ys - 42) - 29, 0, None) * 1.1)
    n = nz(AW, AH, 13, 60 + v) * 11 + nz(AW, AH, 4, 61 + v) * 5
    c.on(d + n < 9, EAR[3])
    c.on((d + n < 9) & (nz(AW, AH, 6, 62 + v) > .06), EAR[2])
    c.on(d < 2, EAR[1])
    c.on((np.abs(xs - 46) <= 21) & (np.abs(ys - 42) <= 29), '#130d12')
    c.on((np.abs(xs - 46) <= 21) & (ys >= 13) & (ys < 19), EAR[0])
    D = ['#3a3034', '#5b4d49', '#776759', '#93826c', '#af9d82']
    b = Cv(AW, AH)
    rng = np.random.default_rng(66 + v)
    y = 10
    for i in range(7):                                                                         # seven planks, none cut to the same length
        h = (9, 8, 10, 8, 9, 9, 8)[(i + v * 3) % 7]
        xa, xb = 17 + int(rng.integers(-3, 4)), 75 + int(rng.integers(-3, 4))
        if i == (4, 2)[v]:
            xb = 56
        tilt = rng.uniform(-1.6, 1.6)
        for x in range(xa, xb + 1):
            Y0 = y + int(round(tilt * (x - 46) / 29))
            b.r(x, Y0, x, Y0 + h - 1, OUT)
            b.r(x, Y0 + 1, x, Y0 + h - 2, D[3 if (i + v) % 3 else 2])
            b.px(x, Y0 + 1, D[4])
            b.px(x, Y0 + h - 2, D[1])
            for q in range(2, h - 2):
                if np.sin(x * .19 + q * 2.6 + i * 4.1 + v) + .6 * np.sin(x * .47 + i * 1.7 + q) > .92:
                    b.px(x, Y0 + q, D[2 if (i + v) % 3 else 1])
        for x in (xa, xb):
            Y0 = y + int(round(tilt * (x - 46) / 29))
            b.r(x, Y0, x, Y0 + h - 1, OUT)
        for x in (24, 68):
            if x < xb - 2:
                Y0 = y + int(round(tilt * (x - 46) / 29))
                b.px(x, Y0 + 3, D[0])
        y += h
    c.over(b)
    rock(c, (30, 46)[v], (24, 38)[v], v)                                                        # the stone
    for i in range(34):                                                                         # weeds have had time
        a = rng.uniform(0, 6.283)
        x, yy = int(46 + np.cos(a) * rng.uniform(30, 38)), int(43 + np.sin(a) * rng.uniform(33, 38))
        for q in range(int(rng.integers(2, 7))):
            c.px(x + int(q * rng.uniform(-.4, .4)), yy - q, W.GR[min(3, q)])
    return c


# ================================================================ the stones
def carve(c, F, x0, x1, rows, dk, lt, rng, jit=3):
    """lines of lettering too worn to read: broken dashes cut into the face, each with a lit lower edge"""
    for y in rows:
        a, b = x0 + int(rng.integers(0, jit)), x1 - int(rng.integers(0, jit))
        x = a
        while x < b:
            w = int(rng.integers(2, 6))
            c.r(x, y, min(b, x + w - 1), y, dk, F)
            c.r(x + 1, y + 1, min(b, x + w - 1), y + 1, lt, F)
            x += w + 1


def standing(w, h, F, deep, ramp, seed, foot, moss=.5, wet=True):
    """a stone from its front: the face, the top of its thickness lit above it, a bright left arris, a shaded right one, damp rising from the
    ground, lichen and moss where the rain sits. F the face's mask"""
    c = Cv(w, h)
    ys, xs = grid(w, h)
    F = ndi.binary_opening(F, np.ones((1, 3)))
    T = np.zeros_like(F)
    for q in range(1, deep + 1):
        T |= np.roll(F, -q, 0)
    T &= ~F
    n = nz(w, h, 7, seed) + .5 * nz(w, h, 3, seed + 1)
    c.on(F, ramp[3])
    c.on(F & (n > .24), M(ramp[3], ramp[4], .55))
    c.on(F & (n < -.26), M(ramp[3], ramp[2], .6))
    x0, x1 = np.nonzero(F)[1].min(), np.nonzero(F)[1].max()
    c.on(F & (xs > x1 - (x1 - x0) * .20 + n * 3), ramp[2])                                     # turning from the light
    c.on(F & ~np.roll(F, -1, 1), ramp[1])
    c.on(F & ~np.roll(F, 1, 1) & (ys < foot - 5), ramp[5])
    c.on(F & ~np.roll(F, 1, 0), ramp[5])                                                       # the front arris
    if wet:
        c.on(F & (ys > foot - 6 + n * 5), ramp[2])
        c.on(F & (ys > foot - 3 + n * 3), ramp[1])
    c.on(T, ramp[4])
    c.on(T & (n > .1), ramp[5])
    c.on(T & (xs > x1 - (x1 - x0) * .25), ramp[3])
    rng = np.random.default_rng(seed + 5)
    if moss:
        k = nz(w, h, 6, seed + 9) + .5 * nz(w, h, 3, seed + 10)
        up = (T | F) & (ys < np.nonzero(T | F)[0].min() + deep + 2) & (k > .40 - .42 * moss) & (xs > (x0 + x1) / 2 - 3)
        dn = F & (ys > foot - 9) & (k > .34 - .36 * moss)
        for m in (up, dn):
            c.on(m, MOS[1])
            c.on(m & ~np.roll(m, 1, 0), MOS[2])
            c.on(m & ~np.roll(m, -1, 0), MOS[0])
        for _ in range(int(3 + 4 * moss)):                                                    # lichen: small pale rounds
            x, y = int(rng.integers(x0 + 2, x1 - 2)), int(rng.integers(foot - 28, foot - 8))
            if F[max(0, y - 1):y + 3, x:x + 3].all():
                c.grid(x, y, ('.l\nll', 'll\n.l', 'll.\n.ll')[int(rng.integers(0, 3))], {'l': M(ramp[4], '#b9b06a', .45)})
    return c


def sod(c, foot, seed=0, x0=None, x1=None, tall=1.0):
    """grass at a foot: blades up over the last rows, a few leaning"""
    rng = np.random.default_rng(seed + 70)
    xs = np.nonzero(c.m[foot - 2])[0]
    x0, x1 = (xs.min() if x0 is None else x0) - 2, (xs.max() if x1 is None else x1) + 2
    x = x0
    while x <= x1:
        L = int(rng.integers(2, 7) * tall)
        d = rng.uniform(-.45, .45)
        t = int(rng.integers(0, 3))
        for q in range(L):
            c.px(int(round(x + d * q)), foot + 1 - q, W.GR[(0, 1, 1, 2)[min(3, q)] if t < 2 else (1, 2, 3, 3)[min(3, q)]])
        x += int(rng.integers(1, 4))


def lean(c, k, foot):
    """the whole stone out of plumb: k px at its head"""
    out = Cv(c.w, c.h)
    top = np.nonzero(c.m)[0].min()
    for y in range(c.h):
        d = int(round(k * np.clip((foot - y) / max(1, foot - top), 0, 1)))
        out.a[y] = np.roll(c.a[y], d, 0)
    return out


SW, SH = 60, 64
SFOOT = 58


def slab(v=0):
    """a slate tablet with a round head and two shoulders, thin and tall, as the oldest here are. v 0 upright, 1 leaning, its corner gone,
    2 sunk to half its height"""
    F = np.zeros((SH, SW), bool)
    ys, xs = grid(SW, SH)
    cx, w = 30, 12
    top = SFOOT - 36
    F |= (np.abs(xs - cx) <= w) & (ys >= top + 8) & (ys <= SFOOT)
    F |= (np.hypot(xs - cx, (ys - top - 8) * 1.05) <= 8.4)
    F &= ys <= SFOOT
    if v == 1:
        F &= ~((xs - (cx + w) > -(ys - top - 9) * .0 - 7 + (ys - top - 8) * .9) & (ys < top + 17))
    c = standing(SW, SH, F, 3, SLT, 100 + v * 7, SFOOT, (.25, .7, 1.0)[v])
    rng = np.random.default_rng(3 + v)
    f = F & ~edge(F)
    dk, lt = SLT[1], SLT[4]
    # in the head, one ear of corn
    if v != 1:
        c.grid(cx - 3, top + 2, """
...a...
..aba..
...a...
.a.a.a.
.baaab.
..bab..
.a.a.a.
.baaab.
..bab..
...a...
""", {'a': dk, 'b': SLT[2]}, f)
    c.r(cx - 8, top + 13, cx + 8, top + 13, dk, f)
    c.r(cx - 8, top + 14, cx + 8, top + 14, lt, f)
    carve(c, f, cx - 8, cx + 8, (top + 17, top + 20, top + 23), dk, lt, rng)
    if v == 0:
        carve(c, f, cx - 5, cx + 5, (top + 27,), dk, lt, rng, 1)
    if v == 1:                                                                                # a crack right through
        for q, (x, y) in enumerate(((19, 41), (21, 40), (23, 40), (25, 38), (28, 38), (30, 36), (33, 36), (36, 34), (39, 33), (41, 33))):
            c.r(x, y, x + 2, y, SLT[0], F)
    if v == 2:                                                                                # sunk
        n = Cv(SW, SH)
        n.a[14:] = c.a[:-14]
        n.a[SFOOT + 1:] = 0
        c = n
    if v == 1:
        c = lean(c, 4, SFOOT)
    W.ring_out(c)
    c.a[SFOOT + 2:] = 0
    sod(c, SFOOT, v)
    return c


EMB = {'tree': """
...aaaaa...
..aaaaaaa..
.aaaaaaaaa.
.aaaaaaaaa.
.aaaaaaaaa.
..aaaaaaa..
....aaa....
.....a.....
.....a.....
....aaa....
..aaaaaaa..
""", 'urn': """
....aaa....
...aaaaa...
....aaa....
.aaaaaaaaa.
..aaaaaaa..
.aaaaaaaaa.
.aaaaaaaaa.
..aaaaaaa..
...aaaaa...
....aaa....
..aaaaaaa..
"""}


def block(v=0, emblem=None):
    """a family's stone: broad, low, on a plinth, a sheaf of corn cut in the middle and a column of lettering each side. v 0 kept, 1 let go"""
    ys, xs = grid(SW, SH)
    cx = 30
    B = (np.abs(xs - cx) <= 24) & (ys >= SFOOT - 6) & (ys <= SFOOT)
    top = SFOOT - 33
    F = (np.abs(xs - cx) <= 20) & (ys <= SFOOT - 7) & (ys >= top + 5 - 5 * np.sqrt(np.clip(1 - ((xs - cx) / 20) ** 2, 0, 1)))
    c = standing(SW, SH, F, 5, STN, 200 + v * 9, SFOOT - 3, (.2, .9)[v], wet=False)
    b = standing(SW, SH, B, 3, STN, 230 + v, SFOOT, (.3, .8)[v])
    f = F & ~edge(F)
    dk, lt = STN[1], STN[5]
    # a sunk panel, its upper edge dark and its lower one lit
    P = (np.abs(xs - cx) <= 16) & (ys >= top + 7) & (ys <= SFOOT - 10)
    c.on(P & f, M(STN[3], STN[2], .35))
    c.on(P & ~np.roll(P, 1, 0) | P & ~np.roll(P, 1, 1), dk)
    c.on(P & ~np.roll(P, -1, 0) | P & ~np.roll(P, -1, 1), lt)
    if emblem:                                                                                # one thing cut deep, its far lip in shade and its near one lit
        g = Cv(SW, SH)
        g.grid(cx - 5, top + 8, EMB[emblem], {'a': dk})
        e = g.m
        c.on(np.roll(np.roll(e, 1, 0), 1, 1) & ~e & P, lt)
        c.on(e, dk)
        c.on(e & ~np.roll(e, 1, 0), STN[0])
        c.on(e & ~np.roll(e, 1, 1), STN[0])
        c.on(e & ~np.roll(e, -1, 0), STN[2])
    else:
        c.grid(cx - 5, top + 9, """
.a.a.a.a.a.
abababababa
babababab.b
.babababab.
..bababab..
...babab...
...ccccc...
...babab...
..babbbab..
.ab.b.b.ba.
""", {'a': lt, 'b': dk, 'c': STN[0]})
    rng = np.random.default_rng(8 + v)
    carve(c, P, cx - 14, cx - 7, range(top + 11, SFOOT - 11, 3), dk, STN[4], rng, 2)
    carve(c, P, cx + 7, cx + 14, range(top + 11, SFOOT - 11, 3), dk, STN[4], rng, 2)
    if v:                                                                                     # ivy up one side
        for i in range(26):
            y = SFOOT - 4 - i * 1.15
            x = cx + 20 - 3.2 * np.sin(i * .5) - i * .22
            c.grid(int(x) - 2, int(y) - 1, ('.dd.\ndccb\n.bb.', 'dd.\ncdc\n.cb', '.d\ndc\ncb')[i % 3], {'d': MOS[2 + (i % 4 == 0)], 'c': MOS[1], 'b': MOS[0]})
    o = Cv(SW, SH)
    o.over(b)
    o.over(c)
    c = o
    W.ring_out(c)
    ln = (ys == SFOOT - 6 - 1) & (np.abs(xs - cx) <= 20)
    c.on(ln & c.m, STN[0])
    c.a[SFOOT + 2:] = 0
    sod(c, SFOOT, 10 + v, tall=.8)
    return c


def cross(v=0):
    """a stone cross with a ring, on two steps, the tallest thing among them. v 0 whole, 1 one arm lost and out of plumb"""
    ys, xs = grid(SW, SH)
    cx = 30
    top = SFOOT - 53
    cy = top + 15
    F = (np.abs(xs - cx) <= 2.6 + np.clip(ys - cy, 0, 99) * .03) & (ys >= top) & (ys <= SFOOT - 9)
    arm = (np.abs(ys - cy) <= 2.5) & (np.abs(xs - cx) <= 13)
    if v:
        arm &= xs < cx + 6
    ring = (np.abs(np.hypot(xs - cx, ys - cy) - 9.6) <= 1.3)
    if v:
        ring &= xs < cx + 3
    F |= arm | ring
    c = standing(SW, SH, F, 1, STN, 300 + v * 5, SFOOT - 8, (.35, .9)[v], wet=False)
    f = F & ~edge(F)
    for (x, y) in ((cx - 10, cy), (cx - 7, cy), (cx + 7, cy), (cx + 10, cy), (cx, cy - 10), (cx, cy - 7), (cx, cy + 7), (cx, cy + 10), (cx, cy + 13), (cx, cy + 16), (cx, cy + 19)):
        if f[y, x]:
            c.r(x - 1, y, x + 1, y, STN[2], f)
            c.px(x, y + 1, STN[1], f)
    c.r(cx - 1, cy - 1, cx + 1, cy + 1, STN[1], f)
    c.px(cx - 1, cy - 1, STN[5], f)
    if v:
        c = lean(c, -4, SFOOT - 8)
    o = Cv(SW, SH)
    for (w, a, b) in ((14, SFOOT - 4, SFOOT), (9, SFOOT - 9, SFOOT - 5)):
        s = (np.abs(xs - cx) <= w) & (ys >= a) & (ys <= b)
        o.over(standing(SW, SH, s, 2, STN, 330 + w, b + 1, .4 + .5 * v))
        o.on((ys == b) & s, STN[1])
    o.over(c)
    W.ring_out(o)
    o.a[SFOOT + 2:] = 0
    sod(o, SFOOT, 20 + v, tall=.7)
    return o


def wood(v=0):
    """a wooden cross for those who had no stone: two weathered boards, nailed (0), or bound with cord, leaning, one arm dropped (1)"""
    c = Cv(SW, SH)
    D = ['#3f3332', '#5f5049', '#7f6f60', '#9d8d78', '#b8a98f']
    cx, top = 30, SFOOT - 31
    def board(x0, y0, x1, y1, up, k=0):
        n = int(max(abs(x1 - x0), abs(y1 - y0)))
        for q in range(n + 1):
            x, y = x0 + (x1 - x0) * q / n, y0 + (y1 - y0) * q / n
            for w in range(5):
                col = D[(4, 3, 3, 2, 1)[w]]
                if w in (1, 2) and (q * 5 + k * 11 + w * 7) % 23 < 8:
                    col = D[2]
                if up:
                    c.px(int(round(x)) - 2 + w, int(round(y)), col)
                else:
                    c.px(int(round(x)), int(round(y)) - 2 + w, col)
    if v == 0:
        board(cx, top, cx, SFOOT, True)
        board(cx - 10, top + 9, cx + 10, top + 9, False, 1)
        for (x, y) in ((cx - 1, top + 8), (cx + 1, top + 10)):
            c.px(x, y, D[0])
        c.r(cx - 7, top + 9, cx - 4, top + 9, D[1])
        c.r(cx + 4, top + 9, cx + 8, top + 9, D[1])
    else:
        board(cx + 5, top + 2, cx - 1, SFOOT, True, 2)
        board(cx - 7, top + 8, cx + 14, top + 15, False, 3)
        for q in range(4):
            c.r(cx + 1 + q % 2, top + 9 + q * 2, cx + 6, top + 9 + q * 2, '#c9b083')
            c.r(cx + 1, top + 10 + q * 2, cx + 6 - q % 2, top + 10 + q * 2, '#8b7350')
    c.on(c.m & (grid(SW, SH)[0] > SFOOT - 5), D[1])
    W.ring_out(c)
    c.a[SFOOT + 2:] = 0
    sod(c, SFOOT, 30 + v)
    return c


# ================================================================ the iron fence on its stone foot
FBH = 46                                                                                     # a bay's canvas: 78 x 46, foot row 43; bays of 64
BFOOT = 43


def kerb(c, x0, x1, seed=0):
    """the stone foot under the iron: dressed blocks, their tops lit, a joint every pace or so, moss in some"""
    ys, xs = grid(c.w, c.h)
    n = nz(c.w, c.h, 6, 400 + seed)
    f = (xs >= x0) & (xs <= x1) & (ys >= BFOOT - 5) & (ys <= BFOOT)
    t = (xs >= x0) & (xs <= x1) & (ys >= BFOOT - 9) & (ys < BFOOT - 5)
    c.on(t, STN[4])
    c.on(t & (n > .15), STN[5])
    c.on(t & (n < -.2), STN[3])
    c.on(f, STN[2])
    c.on(f & (n > .1), M(STN[2], STN[3], .6))
    c.on(f & (ys > BFOOT - 2), STN[1])
    c.on((xs >= x0) & (xs <= x1) & (ys == BFOOT - 5), STN[3])
    x = x0 + (13, 24, 18, 9)[seed % 4]
    while x < x1 - 4:
        c.r(x, BFOOT - 9, x, BFOOT, STN[1])
        c.r(x + 1, BFOOT - 9, x + 1, BFOOT - 6, STN[5])
        x += 26 + (seed * 7 + x) % 11
    k = (nz(c.w, c.h, 9, 430 + seed) > .22) & (t | f)
    c.on(k, MOS[1])
    c.on(k & ~np.roll(k, 1, 0), MOS[2])


SPEAR = """
..o..
.oho.
oihgo
oihgo
.ogo.
ohhgo
.ogo.
"""


def picket(c, x, y0, y1, tip=True, rust=False):
    """one upright, two px of iron with its dark, and the spear on it"""
    c.r(x - 1, y0, x + 2, y1, OUT)
    c.r(x, y0, x, y1, IRN[2])
    c.r(x + 1, y0, x + 1, y1, IRN[1])
    c.r(x, y0 + 5, x, y0 + 9, IRN[3])
    if rust:
        c.r(x, y1 - 7, x, y1 - 3, '#7d5138')
        c.px(x + 1, y1 - 5, '#5c3c30')
    if tip:
        c.grid(x - 2, y0 - 6, SPEAR.replace('oihgo', 'oiggo') if rust else SPEAR, {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1]})


def rail_i(c, x0, x1, y):
    c.r(x0, y - 1, x1, y + 3, OUT)
    c.r(x0, y, x1, y, IRN[3])
    c.r(x0, y + 1, x1, y + 1, IRN[2])
    c.r(x0, y + 2, x1, y + 2, IRN[1])


def iron(k='a'):
    """a bay of iron, 64 px from post to post, on its foot. a sound, b a spear gone and rust, c one upright bent, end: the last post"""
    c = Cv(78 if k != 'end' else 14, FBH)
    q = 'abc'.find(k)
    kerb(c, 1 if k == 'end' else 5, 11 if k == 'end' else 69, max(0, q))
    i = Cv(c.w, c.h)
    if k != 'end':
        for n in range(1, 8):
            x = 6 + n * 8
            if (k, n) == ('c', 3):
                for r_ in range(29):
                    d = int(round(5 * np.sin(np.clip(r_ / 24, 0, 1) * 3.14)))
                    i.r(x - 1 + d, BFOOT - 8 - r_, x + 2 + d, BFOOT - 8 - r_, OUT)
                    i.px(x + d, BFOOT - 8 - r_, IRN[2])
                    i.px(x + 1 + d, BFOOT - 8 - r_, IRN[1])
                i.grid(x - 2, BFOOT - 42, SPEAR, {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1]})
                continue
            picket(i, x, BFOOT - 36 + (9 if (k, n) == ('b', 5) else 0), BFOOT - 7, (k, n) != ('b', 5), (k, n) in (('b', 2), ('b', 6), ('a', 4)))
        rail_i(i, 6, 70, BFOOT - 31)
        rail_i(i, 6, 70, BFOOT - 14)
    x = 5                                                                                        # the post: thicker, a ball on it
    i.r(x - 2, BFOOT - 36, x + 3, BFOOT - 6, OUT)
    i.r(x - 1, BFOOT - 36, x, BFOOT - 7, IRN[3])
    i.r(x + 1, BFOOT - 36, x + 1, BFOOT - 7, IRN[2])
    i.r(x + 2, BFOOT - 36, x + 2, BFOOT - 7, IRN[1])
    i.grid(x - 3, BFOOT - 43, """
..oooo..
.oihhgo.
.oihhgo.
.ohhggo.
..oggo..
.oihggo.
oihhhggo
oooooooo
""", {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1]})
    t = Cv(c.w, c.h)
    t.over(c)
    W.ring_out(t)
    t.over(i)
    sod(t, BFOOT, 40 + q, 1, c.w - 9 if k != 'end' else 11, tall=.6)
    return t


VBAY = 96


def iron_away(k='a'):
    """a bay going away, three paces: a post whole and by itself on its own dressed stone, and behind it one thin straight rail over the grass to the next, two
    short spikes on it. The rail is a third of the post's width, so neither is mistaken for the other. Canvas 24 x (96 + 50), post at x 11, foot
    row 143; step 96"""
    H = VBAY + 50
    F = H - 3
    c = Cv(24, H)
    ys, xs = grid(24, H)
    far = F - VBAY
    ya, yb = far + 2, F - 40                                                                     # from the far post's stone to behind this one's ball
    c.r(9, ya, 13, yb, OUT)
    c.r(10, ya, 10, yb, IRN[4])
    c.r(11, ya, 11, yb, IRN[3])
    c.r(12, ya, 12, yb, IRN[1])
    for q in (1, 2):
        y = int(ya + 2 + (yb - ya) * (q - .35) / 2)
        if (k, q) == ('b', 1):                                                                    # one is gone: its stump
            c.r(8, y, 14, y + 2, OUT)
            c.r(9, y + 1, 13, y + 1, '#7d5138')
            continue
        c.grid(7, y - 7, """
....o....
...oio...
...oho...
..oihgo..
..oihgo..
...oho...
.ooooooo.
.oiihhgo.
.ooooooo.
""", {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1]})
    p = Cv(24, H)
    b = standing(24, H, (xs >= 2) & (xs <= 20) & (ys >= F - 5) & (ys <= F), 7, STN, 470 + ord(k), F + 1, .5, wet=False)
    p.over(b)
    W.ring_out(p)
    p.r(6, F - 34, 16, F - 8, OUT)                                                               # the post: 9 px of iron, a foot, a collar, a ball
    p.r(7, F - 34, 8, F - 9, IRN[4])
    p.r(9, F - 34, 11, F - 9, IRN[3])
    p.r(12, F - 34, 13, F - 9, IRN[2])
    p.r(14, F - 34, 15, F - 9, IRN[1])
    p.r(4, F - 12, 18, F - 8, OUT)
    p.r(5, F - 11, 17, F - 9, IRN[2])
    p.r(5, F - 11, 13, F - 11, IRN[4])
    p.r(14, F - 10, 17, F - 9, IRN[1])
    p.grid(4, F - 46, """
.....ooooo.....
....oiihhgo....
...oiiihhhgo...
...oiihhhggo...
...ohhhhgggo...
....ohhgggo....
.....ooooo.....
...ooooooooo...
..oiiihhhhggo..
.oiiihhhhhgggo.
.ooooooooooooo.
""", {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1]})
    if k == 'b':
        p.r(8, F - 16, 8, F - 12, '#7d5138')
        p.r(9, F - 14, 10, F - 12, '#5c3c30')
    c.over(p)
    sod(c, F, 47 + ord(k), 3, 19, tall=.8)
    return c


# ================================================================ the gate
GAW, GAH, GAF = 104, 84, 80


def pier():
    """a gate pier: dressed stone, a cap and a ball. Canvas 28 x 84, foot row 80"""
    c = Cv(28, GAH)
    ys, xs = grid(28, GAH)
    def part(x0, x1, y0, y1, deep, seed, moss=.3):
        s = (xs >= x0) & (xs <= x1) & (ys >= y0) & (ys <= y1)
        c.over(standing(28, GAH, s, deep, STN, seed, y1 + 1, moss, wet=False))
        return s
    part(4, 23, GAF - 7, GAF, 2, 500, .8)
    s = part(6, 21, GAF - 50, GAF - 8, 0, 511, .2)
    for q, y in enumerate(range(GAF - 50 + 9, GAF - 8, 9)):                                   # courses, the joints broken
        c.r(6, y, 21, y, STN[1])
        c.r(7, y + 1, 19, y + 1, STN[4])
        x = 12 if q % 2 else 16
        c.r(x, y - 8, x, y - 1, STN[1])
    part(3, 24, GAF - 56, GAF - 52, 4, 521, .9)
    c.on((ys == GAF - 51) & (xs >= 6) & (xs <= 21), STN[0])
    b = (xs - 13.5) ** 2 + (ys - (GAF - 67)) ** 2 <= 6.2 ** 2
    v = -(xs - 13.5) * .6 - (ys - (GAF - 67)) * .8
    tones(c, b, v, STN[1:], (-3.4, -.6, 2.4, 4.6))
    c.r(11, GAF - 61, 16, GAF - 60, STN[2])
    W.ring_out(c)
    sod(c, GAF, 55, tall=.8)
    return c


def leaf_gate(open_=False):
    """one leaf of the gate, its hinge on the left. Closed, 30 px wide and bowed up to the middle; open, pushed back against the yard and seen
    nearly along: 11 px. Canvas 36 x 84, foot row 80"""
    c = Cv(36, GAH)
    wd = 10 if open_ else 29
    top = lambda x: GAF - 44 - int(round(9 * np.sin(np.clip(x / wd, 0, 1) * 1.57)))
    n = 3 if open_ else 5
    for q in range(1, n):
        x = 2 + int(round(q * wd / n))
        picket(c, x, top(x - 2) - 3, GAF - 3, True, q == 2 and not open_)
    for x in range(1, wd + 3):                                                               # the bowed rail
        y = top(x - 1)
        c.r(x, y - 1, x, y + 3, OUT)
        c.r(x, y, x, y, IRN[3])
        c.r(x, y + 1, x, y + 2, IRN[1])
    rail_i(c, 1, wd + 2, GAF - 24)
    rail_i(c, 1, wd + 2, GAF - 5)
    for x in (0, wd + 1):                                                                    # its stiles
        c.r(x, top(max(0, x - 1)) - 3, x + 3, GAF - 1, OUT)
        c.r(x + 1, top(max(0, x - 1)) - 2, x + 1, GAF - 2, IRN[3])
        c.r(x + 2, top(max(0, x - 1)) - 2, x + 2, GAF - 2, IRN[1])
    x = wd - 4                                                                                # the latch: a plate on the stile, a ring to lift it by
    c.r(x - 1, GAF - 33, wd + 4, GAF - 26, OUT)
    c.r(x, GAF - 32, wd + 3, GAF - 27, IRN[2])
    c.r(x, GAF - 32, wd + 3, GAF - 32, IRN[4])
    c.r(x + 1, GAF - 30, x + 4, GAF - 27, BRS[1])
    c.r(x + 2, GAF - 29, x + 3, GAF - 28, OUT)
    c.r(x + 1, GAF - 30, x + 3, GAF - 30, BRS[3])
    return c


FONT = {'M': """
b...b
bb.bb
bbbbb
b.b.b
b...b
b...b
b...b
""", 'A': """
.bb.
b..b
b..b
bbbb
b..b
b..b
b..b
""", 'R': """
bbb.
b..b
b..b
bbb.
bb..
b.b.
b..b
""", 'O': """
.bb.
b..b
b..b
b..b
b..b
b..b
.bb.
""", 'W': """
b...b
b...b
b...b
b.b.b
bbbbb
bb.bb
b...b
""", 'H': """
b..b
b..b
b..b
bbbb
b..b
b..b
b..b
""", 'L': """
b...
b...
b...
b...
b...
b...
bbbb
"""}
ARW, ARH = 112, 116


OAK = ['#3b2a26', '#5e4334', '#7a5941', '#97714f', '#b48e66', '#d0b088']


def arch_sign(word='MARROW HOLLOW'):
    """the gate's arch: one oak board, steam-bent and pegged to a post behind each pier, the town's name cut into it and painted. Nothing iron or black about it: Greyfield's
    gate is black iron on brick, and nobody should take one for the other. Canvas 112 x 116, foot row 112 (the piers' own), its middle at x 56"""
    c = Cv(ARW, ARH)
    ys, xs = grid(ARW, ARH)
    F = 112
    mid = 56
    top = lambda x: F - 100 + 17 * np.clip(np.abs(x - mid) / 44, 0, 1.2) ** 2
    for s_ in (-1, 1):                                                                          # the posts it is pegged to
        x = mid + s_ * 42
        c.r(x - 5, F - 80, x + 5, F - 58, OUT)
        c.r(x - 4, F - 79, x + 4, F - 58, OAK[2])
        c.r(x - 4, F - 79, x - 2, F - 58, OAK[4])
        c.r(x + 2, F - 79, x + 4, F - 58, OAK[1])
        c.r(x - 4, F - 79, x + 4, F - 78, OAK[1])
    band = (np.abs(xs - mid) <= 49) & (ys >= top(xs)) & (ys <= top(xs) + 15)
    band &= ~((np.abs(xs - mid) > 47) & ((ys < top(xs) + 2) | (ys > top(xs) + 13)))
    c.on(ndi.binary_dilation(band), OUT)
    c.on(band, OAK[2])
    g = np.sin((ys - top(xs)) * 1.9 + xs * .07) + .6 * np.sin(xs * .31 + (ys - top(xs)) * 2.7)
    c.on(band & (g > 1.05), OAK[1])
    c.on(band & (g < -1.1), OAK[3])
    c.on(band & (ys < top(xs) + 2), OAK[4])
    c.on(band & (ys < top(xs) + 1), OAK[5])
    c.on(band & (ys > top(xs) + 13), OAK[1])
    for x in (mid - 42, mid + 42):                                                               # the pegs
        c.r(x - 1, int(top(x)) + 7, x, int(top(x)) + 8, OAK[0])
        c.px(x - 1, int(top(x)) + 7, OAK[5])
    n = sum(len(FONT[ch].strip('\n').split('\n')[0]) + 1 if ch != ' ' else 4 for ch in word) - 1
    x = mid - n // 2
    for ch in word:
        if ch == ' ':
            x += 4
            continue
        w_ = len(FONT[ch].strip('\n').split('\n')[0])
        y = int(round(float(top(x + w_ / 2)))) + 4
        c.grid(x + 1, y + 1, FONT[ch], {'b': OAK[0]}, band)
        c.grid(x, y, FONT[ch], {'b': '#f2e8cc'})
        x += w_ + 1
    return c


# ================================================================ the wall the crows sit on
NUMB = {'a': (26, 25), 'c': (12, 26), 'd': (38, 25), 'e': (22, 26), 'b': (7, 25)}                       # where each length's blank stone sits: its left, its top; the face is 14 x 11


def wall(k='a'):
    """field stone laid dry, 64 px a length, a rough coping. b has a gap where the coping is down and the stones lie at its foot. Canvas 66 x 48,
    foot row 43"""
    WW, WH, F = 66, 48, 43
    c = Cv(WW, WH)
    ys, xs = grid(WW, WH)
    rng = np.random.default_rng(600 + ord(k))
    body = (xs <= 64) & (ys >= F - 24) & (ys <= F)
    if k == 'b':
        for (yb, xa, xb) in ((F - 18, 25, 51), (F - 11, 31, 44)):                                              # it went course by course
            body &= ~((ys < yb) & (xs >= xa) & (xs <= xb))
    c.on(body, M(STN[1], STN[2], .25))
    pal = [M(STN[2], STN[3], .5), STN[3], STN[2], M(STN[3], CLAY[3], .14), M(STN[2], SLT[2], .4)]
    use = np.zeros_like(body)                                                                     # field stone: big ones first, no two rows level, small ones wedged into what is left
    def stone_(x, y, w, h):
        t = pal[int(rng.integers(0, 5))]
        s = (xs >= x) & (xs < x + w) & (ys >= y) & (ys < y + h)
        cut = [int(rng.integers(0, 3)) for _ in range(4)]
        for (q, (px, py, sx, sy)) in enumerate(((x, y, 1, 1), (x + w - 1, y, -1, 1), (x, y + h - 1, 1, -1), (x + w - 1, y + h - 1, -1, -1))):
            s &= ~(((xs - px) * sx + (ys - py) * sy) < min(cut[q], h // 2 - 1 if h > 3 else 1))
        k = s & body
        c.on(k, t)
        c.on(k & ~np.roll(s, 1, 0), M(t, STN[5], .5))
        c.on(k & ~np.roll(s, 1, 1), M(t, STN[4], .5))
        c.on(k & ~np.roll(s, -1, 0), M(t, STN[1], .6))
        use[max(0, y - 1):y + h + 1, max(0, x - 1):x + w + 1] = True
    for (lo, hi, ho, tries) in ((9, 16, (8, 10), 60), (8, 14, (5, 7), 500), (5, 9, (4, 6), 900), (3, 6, (3, 4), 900), (2, 4, (2, 3), 700)):
        for _ in range(tries):
            w, h = int(rng.integers(lo, hi)), int(rng.integers(ho[0], ho[1] + 1))
            x, y = int(rng.integers(0, 66 - w)), int(rng.integers(F - 24, F - h + 2))
            if not use[y:y + h, x:x + w].any():
                stone_(x, y, w, h)
    # the coping: slabs from above, a lit top three rows deep and a lip
    x = 0
    q = 0
    while x < 65:
        w = min(65 - x, (17, 21, 14, 19)[(q + ord(k)) % 4])
        if w < 6:
            w = 65 - x
        if not (k == 'b' and x + w > 27 and x < 50):
            dy = (0, 1, 0, -1)[(q * 3 + ord(k)) % 4]
            s = (xs >= x) & (xs < x + w - 1) & (ys >= F - 31 + dy) & (ys <= F - 24)
            c.on(s, STN[2])
            c.on(s & (ys <= F - 27), STN[4])
            c.on(s & (ys <= F - 27) & (nz(WW, WH, 5, 610 + q) > .1), STN[5])
            c.on(s & (ys == F - 26), STN[3])
            c.on((xs == x + w - 1) & (ys >= F - 30 + dy) & (ys <= F - 24), STN[0])
        x += w
        q += 1
    nx, ny = NUMB[k]                                                                             # one dressed stone a length, smooth and blank: the place for a small carved number
    t = (xs >= nx) & (xs < nx + 14) & (ys >= ny) & (ys < ny + 11)
    c.on(ndi.binary_dilation(t, np.ones((3, 3))) & body, STN[0])
    c.on(t, STN[3])
    c.on(t & (ys == ny), STN[4])
    c.on(t & (xs == nx), STN[4])
    c.on(t & (ys == ny + 10), STN[1])
    c.on(t & (xs == nx + 13), STN[2])
    keep = ndi.binary_dilation(t, np.ones((3, 3)))
    m = (nz(WW, WH, 8, 620 + ord(k)) > .2) & c.m & (ys < F - 21) | (nz(WW, WH, 7, 630 + ord(k)) > .24) & c.m & (ys > F - 7)
    m &= ~keep
    c.on(m, MOS[1])
    c.on(m & ~np.roll(m, 1, 0), MOS[2])
    c.on(m & ~np.roll(m, -1, 0), MOS[0])
    if k == 'b':                                                                              # fallen
        for (x, y, w, h) in ((30, F - 5, 11, 6), (43, F - 3, 8, 5), (24, F - 2, 7, 4)):
            s = ((xs - x - w / 2) / (w / 2)) ** 2 + ((ys - y - h / 2) / (h / 2 + .4)) ** 2 <= 1.12
            c.on(ndi.binary_dilation(s), OUT)
            c.on(s, STN[3])
            c.on(s & (ys <= y + 1), STN[5])
            c.on(s & (ys >= y + h - 2), STN[1])
    p = np.pad(c.m, 1)
    r = (p[:-2, 1:-1] | p[2:, 1:-1]) & ~c.m                                                  # it goes on at both ends, so its outline is only above and below
    c.on(r, OUT)
    sod(c, F, 60 + ord(k), 0, 63)
    c.a[:, 65:] = 0
    return c


# ================================================================ the bench, the lamp, the tree on the hill
def bench():
    """the bench where people wait: three slats for the back, a seat as deep as a lap, iron ends that curl over into arms, front legs you can count and the dark
    under it. Canvas 76 x 60, foot row 54"""
    c = Cv(76, 60)
    F = 54
    G = ['#3b2a26', '#5e4334', '#805f47', '#a17d5c', '#bf9b74', '#d8b88e']
    ys, xs = grid(76, 60)

    def slat(x0, x1, y, h, t, k):
        c.r(x0, y - 1, x1, y + h, OUT)
        c.r(x0, y, x1, y + h - 1, G[t])
        c.r(x0, y, x1, y, G[t + 1])
        c.r(x0, y + h - 1, x1, y + h - 1, G[t - 1])
        for q in range(4):
            a = x0 + 3 + (q * 15 + k * 11) % (x1 - x0 - 12)
            c.r(a, y + 1 + (q + k) % max(1, h - 2), a + 6 + (q * k) % 5, y + 1 + (q + k) % max(1, h - 2), G[t - 1] if (q + k) % 3 else G[t + 1])
        for x in (x0 + 5, x1 - 5):
            c.px(x, y + h // 2, G[0])
    for x in (13, 60):                                                                        # the back legs, in the dark under the seat
        c.r(x - 1, F - 14, x + 3, F - 5, OUT)
        c.r(x, F - 14, x + 2, F - 6, IRN[0])
    c.r(8, F - 11, 67, F - 8, '#241a20')
    for (y, k) in ((F - 49, 0), (F - 41, 1), (F - 33, 2)):                                         # the back leans away from the light; you see the grass between its slats
        slat(9, 66, y, 5, 2, k)
    c.r(6, F - 27, 69, F - 11, OUT)                                                                # the seat from above, as deep as a lap: four boards, the front one worn palest
    for q, y in enumerate((F - 26, F - 22, F - 18, F - 14)):
        t = 3 if q < 2 else 4
        c.r(5, y, 70, y + 2, G[t])
        c.r(5, y + 3, 70, y + 3, G[1])
        c.r(5, y, 70, y, G[min(5, t + 1)])
        for z in range(4):
            a = 9 + (z * 17 + q * 7) % 52
            c.r(a, y + 1 + (z + q) % 2, a + 5 + z * q % 5, y + 1 + (z + q) % 2, G[t - 1])
        c.px(9, y + 1, G[0])
        c.px(66, y + 1, G[0])
    c.r(5, F - 26, 70, F - 26, G[2])                                                                # the back slats' shade along it
    c.r(5, F - 11, 70, F - 9, G[2])                                                                 # its front edge
    c.r(5, F - 9, 70, F - 9, G[1])
    c.r(5, F - 8, 70, F - 8, OUT)
    c.r(4, F - 26, 4, F - 8, OUT)
    c.r(71, F - 26, 71, F - 8, OUT)
    i = Cv(76, 60)
    for x, d in ((4, 0), (68, 1)):
        i.r(x + 1, F - 50, x + 2, F - 28, IRN[3])                                                    # the back post, a curl on it
        i.r(x + 2, F - 50, x + 2, F - 28, IRN[2])
        i.grid(x - 1, F - 53, ".ihg.\nihghg\n.hgg.", {'i': IRN[4], 'h': IRN[3], 'g': IRN[1]})
        i.r(x, F - 37, x + 3, F - 35, IRN[4])                                                       # the arm: out over the seat toward us, down in a curl
        i.r(x, F - 34, x + 3, F - 20, IRN[3])
        i.r(x, F - 34, x, F - 20, IRN[4])
        i.r(x + 3, F - 34, x + 3, F - 20, IRN[1])
        i.grid(x - 1, F - 20, "ihhhgg\nihgghg\n.hhgg.", {'i': IRN[4], 'h': IRN[3], 'g': IRN[1]})
        i.r(x + 1, F - 17, x + 2, F, IRN[3])                                                        # the front leg and its foot
        i.r(x + 2, F - 17, x + 2, F, IRN[1])
        i.r(x - 1, F - 1, x + 4, F, IRN[1])
        i.r(x - 1, F - 1, x + 2, F - 1, IRN[3])
    W.ring_out(i)
    c.over(i)
    c.a[F + 2:] = 0
    sod(c, F, 81, 2, 9, tall=.7)
    sod(c, F, 82, 66, 73, tall=.7)
    return c


LAMPX, LAMPF = 16, 88


def lamp(lit_=False):
    """a lamp post for a hill with one road: a cast foot, a ringed stem, a four-sided lantern under a little roof, a cross-bar for the ladder.
    Canvas 32 x 92, stem at x 15-16, foot row 88. lit_: the panes and the flame, for the glow layer to sit on"""
    c = Cv(32, 92)
    F = LAMPF
    c.grid(9, F - 14, """
....oooooo....
....oihhgo....
....oihhgo....
...oiihhggo...
...oooooooo...
....oihhgo....
....oihhgo....
...oiihhggo...
...oihhhhgo...
..oiihhhhggo..
..oihhhhhggo..
.oooooooooooo.
oiihhhhhhhgggo
oihhhhhhhhgggo
oooooooooooooo
""", {'o': OUT, 'i': IRN[4], 'h': IRN[2], 'g': IRN[1]})
    c.r(13, F - 62, 18, F - 14, OUT)
    c.r(14, F - 62, 14, F - 14, IRN[3])
    c.r(15, F - 62, 16, F - 14, IRN[2])
    c.r(17, F - 62, 17, F - 14, IRN[1])
    for y in (F - 24, F - 44, F - 60):
        c.grid(11, y, ".oooooooo.\noihhhhhggo\n.oooooooo.", {'o': OUT, 'i': IRN[4], 'h': IRN[2], 'g': IRN[1]})
    c.r(9, F - 56, 22, F - 53, OUT)
    c.r(9, F - 55, 22, F - 55, IRN[3])
    c.r(9, F - 54, 22, F - 54, IRN[1])
    for x in (7, 21):
        c.grid(x, F - 57, ".oo.\noigo\nohgo\n.oo.", {'o': OUT, 'i': IRN[4], 'h': IRN[2], 'g': IRN[1]})
    P = {'o': OUT, 'i': IRN[4], 'h': IRN[2], 'g': IRN[1], 'm': IRN[3]}
    P.update({'a': '#5d6b78', 'b': '#7f8f98', 'c': '#a9b6b8', 'f': '#4c4a50', 'w': '#6a5a48'} if not lit_ else {'a': '#d98a34', 'b': '#f0b04c', 'c': '#ffd98a', 'f': '#fff4cf', 'w': '#ffe9ae'})
    c.grid(7, F - 83, """
........oo........
.......oimo.......
........oo........
.......oihgo......
......oihhggo.....
.....oihhhgggo....
....oihhhhhgggo...
...oihhhhhhhgggo..
..oiihhhhhhhhgggo.
..oooooooooooooooo
...ocbbbohobbaao..
...ocbbbohobbaao..
...ocbbwohowbaao..
...obbwfohofwbao..
....obwfohofwao...
....obwfohofwao...
....obbwohowaao...
....oobbohobaoo...
.....oooooooo.....
.....oiihhggo.....
......oohhoo......
.......oooo.......
""", P)
    sod(c, F, 91, 8, 24, tall=.6)
    return c


HTW, HTH = 168, 172


def hilltree(crows=False):
    """the bare tree above the graves: an old elm gone grey, struck once, its top out and one side stripped, the long limb on the left still
    reaching. Canvas 168 x 172, foot at (84, 164)"""
    c = Cv(HTW, HTH)
    ys, xs = grid(HTW, HTH)
    fx, fy = 84, 164
    limbs = [([(86, 100), (66, 76), (38, 62), (12, 60)], 8.5, 1.3), ([(84, 92), (74, 58), (58, 34), (52, 14)], 8, 1.1), ([(90, 88), (102, 60), (100, 34), (108, 8)], 8, 1.1),
             ([(92, 98), (116, 78), (138, 74), (158, 58)], 7, 1.1)]
    twigs = [([(38, 62), (28, 48), (24, 34)], 3, 1), ([(52, 68), (40, 78), (26, 82)], 2.8, .7), ([(20, 60), (10, 50), (6, 40)], 2, 1), ([(24, 34), (16, 26), (15, 16)], 1.6, .8), ([(28, 48), (36, 38), (37, 26)], 2, .8),
             ([(68, 48), (78, 34), (78, 18)], 3, 1), ([(56, 28), (42, 20), (36, 8)], 2.4, .9), ([(78, 34), (86, 26), (88, 14)], 1.8, .8), ([(100, 40), (116, 28), (124, 14)], 3, 1), ([(116, 28), (130, 26), (138, 18)], 2, .8),
             ([(104, 22), (96, 12), (96, 4)], 1.8, .8), ([(130, 75), (142, 88), (154, 90)], 2.6, .9), ([(126, 76), (132, 60), (130, 46)], 2.6, .9), ([(146, 68), (150, 52), (148, 42)], 1.9, .8), ([(132, 60), (142, 50), (146, 34)], 1.6, .8)]
    fine = [([(12, 60), (5, 57), (2, 51)], 1.1, .5), ([(18, 60), (13, 67), (6, 70)], 1.1, .5), ([(24, 34), (29, 24), (28, 16)], 1.0, .5), ([(37, 26), (42, 20), (42, 13)], .9, .5), ([(52, 16), (48, 8), (43, 4)], 1.0, .5),
            ([(53, 20), (60, 12), (61, 5)], 1.0, .5), ([(78, 20), (73, 12), (73, 7)], .9, .5), ([(108, 12), (114, 6), (115, 3)], 1.0, .5), ([(107, 14), (101, 7), (103, 3)], .9, .5), ([(124, 16), (129, 9), (129, 5)], .9, .5),
            ([(138, 20), (147, 16), (150, 11)], .9, .5), ([(156, 59), (162, 54), (164, 47)], 1.0, .5), ([(152, 90), (159, 88), (163, 83)], .9, .5), ([(146, 36), (151, 28), (150, 22)], .9, .5), ([(130, 48), (126, 41), (127, 36)], .9, .5),
            ([(28, 82), (20, 80), (15, 84)], .9, .5), ([(26, 82), (22, 89), (17, 91)], .9, .5), ([(148, 90), (153, 96), (159, 98)], .9, .5)]
    for q, (P, a, b) in enumerate(fine + twigs + limbs):
        Z.limb(c, P, a, b, 40 + q)
    Z.bole(c, fx, fy, 88, 92, 7)
    # grey it: bark gone silver where it is stripped, violet in the shade
    G = ['#2c2630', '#443c44', '#625a5c', '#847b76', '#a69c90', '#c4bba9']
    l = c.a[..., :3] @ np.array([.299, .587, .114])
    k = c.m
    v = l + nz(HTW, HTH, 6, 700) * 14
    tones(c, k, v, G, (36, 58, 84, 112, 138))
    strip = poly(HTW, HTH, [(80, 96), (86, 92), (88, 120), (84, 146), (79, 150), (81, 122)]) & k                    # where the lightning ran down
    c.on(strip, G[4])
    c.on(strip & (nz(HTW, HTH, 4, 701) > .1), G[5])
    c.on(strip & ~np.roll(strip, -1, 1), G[1])
    h = ((xs - 90) / 4.2) ** 2 + ((ys - 122) / 6.5) ** 2 < 1                                                      # a hollow
    c.on(ndi.binary_dilation(h) & k, G[1])
    c.on(h & k, Y.DARK)
    c.on(h & ~np.roll(h, -1, 0) & k, G[4])
    W.calm(c)
    W.ring_out(c)
    sod(c, fy, 77, fx - 22, fx + 22)
    if crows:
        for (x, y, p, f) in PERCH:
            q, g = crow(p, f)
            c.over(q, x - g[0], y - g[1])
    return c


PERCH = [(22, 56, 'half', 1), (50, 61, 'us', 0), (120, 73, 'hunch', 0), (142, 69, 'side', 1), (34, 77, 'back', 0)]            # where a crow can sit on it: its feet, how, turned to the left


# ================================================================ the church
CHW, CHH, CHF = 344, 376, 360                                                                # foot row; the walls stand on x 12..331, the door's middle at x 56
CDOOR = 56
CLB = ['#45404e', '#77747a', '#a09c94', '#c3bdac', '#d9d2bd', '#ebe5d0']                    # white paint gone grey: violet in the shade, cream in the light
SLA = ['#23222f', '#363a4b', '#4d5567', '#69748a', '#8b98a8']                                 # its slates
DRD = ['#2f1519', '#52232a', '#75333a', '#934a48', '#b06a5c']                                 # the door: the house roof's red, older
LED = '#22202c'


def lancet(c, x, y, w, h, lit_=False, seed=0, pane=9, out=False):
    """a pointed window: a pale moulding, a sill, small leaded panes. x, y its frame's top left"""
    ys, xs = grid(c.w, c.h)
    cx = x + (w - 1) / 2
    r = w * .92
    def arch(g):
        hw = (w - 1) / 2 - g
        top = y + g
        spring = top + hw * 1.55
        k = (np.abs(xs - cx) <= hw) & (ys >= spring) & (ys <= y + h - 1 - (g > 0) * 1)
        R = hw * 1.75
        k |= (ys < spring) & (np.hypot(xs - (cx - hw + R), (ys - spring)) <= R + .3) & (np.hypot(xs - (cx + hw - R), (ys - spring)) <= R + .3) & (ys >= top)
        return k
    c.on(ndi.binary_dilation(arch(0)), OUT)
    c.on(arch(0), CLB[4])
    c.on(arch(0) & (xs > cx + 1), CLB[2])
    c.on(arch(2), LED)
    g = arch(3)
    rng = np.random.default_rng(800 + seed)
    D = ['#2c3550', '#3a4a66', '#5a2f3e', '#7d4143', '#8c6c3c', '#33524c'] if not lit_ else ['#c06a34', '#e49a44', '#a8432f', '#d8643a', '#ffd070', '#9c8a48']
    u, v = (xs - cx + ys - y), (ys - y - xs + cx)
    a, b = np.floor(u / pane), np.floor(v / pane)
    for i in np.unique(a[g]):
        for j in np.unique(b[g]):
            k = g & (a == i) & (b == j)
            if k.any():
                t = D[int((3 * i + 5 * j + seed) % 6) if (i + j) % 2 and not out else int(i + seed) % 2]                    # two blues for the ground, one colour in every other pane
                c.on(k, t)
                c.on(k & ((u % pane) > 1) & ((u % pane) < 4) & ((v % pane) > pane - 4) & (rng.random() < .55), M(t, '#dfe6e2' if not lit_ else '#fff2c0', .35))
    c.on(g & ((u % pane < 1) | (v % pane < 1)), LED if not lit_ else '#5a2a24')
    c.r(x + 3, y + int(h * .62), x + w - 4, y + int(h * .62), CLB[1], g)
    c.r(x - 3, y + h, x + w + 2, y + h + 3, OUT)
    c.r(x - 2, y + h, x + w + 1, y + h + 1, CLB[5])
    c.r(x - 2, y + h + 2, x + w + 1, y + h + 2, CLB[2])


def clap(c, k, y0, y1, seed, sh=0):
    """clapboard six rows to a board: a lit lip, a quiet face, a seam; joints, a few boards weathered bare"""
    rng = np.random.default_rng(seed)
    x0, x1 = np.nonzero(k)[1].min(), np.nonzero(k)[1].max()
    ys, xs = grid(c.w, c.h)
    n = nz(c.w, c.h, 11, seed) + .5 * nz(c.w, c.h, 4, seed + 1)
    B = CLB if not sh else [CLB[max(0, q - sh)] for q in range(6)]
    for i, y in enumerate(range(y1 - 5, y0 - 7, -6)):
        c.r(x0, y, x1, y + 5, B[3], k)
        c.r(x0, y, x1, y, B[4], k)
        c.r(x0, y + 5, x1, y + 5, M(B[1], B[2], .5), k)
        for _ in range(2 + (x1 - x0) // 70):
            a = int(rng.integers(x0, x1))
            L = int(rng.integers(8, 30))
            q = int(rng.integers(0, 5))
            if q < 2:
                c.r(a, y + 1, min(x1, a + L), y + 3, B[4], k)
            elif q < 4:
                c.r(a, y + 1 + q % 2, min(x1, a + L), y + 4, M(B[2], B[3], .45), k)
            else:
                c.r(a, y + 1, a, y + 4, B[1], k)
    w = k & (ys > y1 - 34 + n * 26) & (ys % 6 != 1)                                             # paint going, from the bottom up
    c.on(w & (n > .16), M(B[2], '#9a8468', .35))
    c.on(k & (ys > y1 - 4) & (n > -.1), B[2])


def crust(c, k, y1, seed, up):
    """moss on a slope: it sits along the bottom edges of the slates, thick at the eave and broken above"""
    ys, xs = grid(c.w, c.h)
    n = nz(c.w, c.h, 16, seed) + .8 * nz(c.w, c.h, 5, seed + 1) + .5 * nz(c.w, c.h, 2, seed + 2)
    m = k & (n - (y1 - ys) / up * .55 > -.06) & (ys > y1 - up * 1.6)
    m = ndi.binary_opening(m, np.ones((1, 2)))
    c.on(m, MOS[1])
    c.on(m & (nz(c.w, c.h, 3, seed + 3) > .10), MOS[2])
    c.on(m & (nz(c.w, c.h, 4, seed + 4) < -.16), MOS[0])
    c.on(m & ~np.roll(m, 1, 0), MOS[2])
    c.on(k & np.roll(m, 1, 0) & ~m, SLA[0])


def church(lit_=False, lights=(1, 1, 0, 0)):
    """the church on the hill from the yard's side: the bell tower with the door in its foot, the nave's long flank with four pointed windows, the
    vestry leaning on its far end. Canvas 344 x 376, foot row 360, steps down to 369"""
    c = Cv(CHW, CHH)
    ys, xs = grid(CHW, CHH)
    F = CHF
    TX0, TX1, NX1, VX1 = 12, 100, 282, 331
    EAV, RDG = F - 94, F - 178
    box = lambda x0, y0, x1, y1: (xs >= x0) & (xs <= x1) & (ys >= y0) & (ys <= y1)

    # ---------------- the vestry
    vtop = lambda x: F - 92 + (x - NX1) * .60
    vw = (xs > NX1) & (xs <= VX1) & (ys >= F - 92 + (xs - NX1) * .60) & (ys <= F - 8)
    clap(c, vw, F - 96, F - 9, 31)
    c.on(vw & (ys < vtop(xs) + 11), CLB[1])
    c.on(vw & (ys < vtop(xs) + 11) & (ys % 6 == 1), CLB[0])
    c.on(vw & (xs < NX1 + 9 - (ys - F + 90) * .0), CLB[2])                                         # the nave's shade
    c.on(vw & (xs < NX1 + 9) & (ys % 6 == 5), CLB[1])
    c.r(VX1 - 4, F - 62, VX1, F - 9, CLB[4], vw)
    c.r(VX1 - 1, F - 62, VX1, F - 9, CLB[2], vw)
    # its door, narrow, a bar and a lock across it
    c.r(298, F - 58, 319, F - 8, OUT)
    c.r(299, F - 57, 318, F - 8, CLB[4])
    c.r(317, F - 57, 318, F - 8, CLB[2])
    c.r(301, F - 55, 316, F - 8, DRD[2])
    for x in (301, 305, 309, 313):
        c.r(x, F - 55, x, F - 8, DRD[1])
        c.r(x + 1, F - 55, x + 1, F - 8, DRD[3])
    c.r(301, F - 55, 316, F - 53, DRD[0])
    c.r(300, F - 34, 317, F - 31, OUT)
    c.r(300, F - 33, 317, F - 33, IRN[3])
    c.r(300, F - 32, 317, F - 32, IRN[1])
    c.grid(306, F - 35, ".oooo.\noihhgo\noihhgo\noihogo\noihhgo\n.oooo.", {'o': OUT, 'i': BRS[3], 'h': BRS[2], 'g': BRS[1]})
    # its roof, end on
    for q in range(-5, VX1 - NX1 + 7):
        x = NX1 + q
        y = int(round(F - 95 + q * .60))
        c.r(x, y - 5, x, y + 3, OUT)
        c.r(x, y - 4, x, y - 3, SLA[4] if q % 9 else SLA[2])
        c.r(x, y - 2, x, y - 2, SLA[2])
        c.r(x, y - 1, x, y + 1, CLB[4])
        c.r(x, y + 2, x, y + 2, CLB[2])
    c.r(VX1 + 7, F - 66, VX1 + 7, F - 58, OUT)

    # ---------------- the nave
    nv = box(TX1, EAV, NX1, F - 8)
    clap(c, nv, EAV, F - 9, 32)
    sd = nv & (ys < EAV + 15)
    c.on(sd, CLB[1])
    c.on(sd & (ys % 6 == 5), CLB[0])
    c.on(nv & (ys >= EAV + 15) & (ys < EAV + 17), CLB[2])
    ts = nv & (xs < TX1 + 17)                                                                 # the tower's shade falls along it
    c.on(ts & (ys >= EAV + 15), CLB[2])
    c.on(ts & (ys >= EAV + 15) & (ys % 6 == 5), CLB[1])
    c.r(NX1 - 5, EAV, NX1, F - 9, CLB[4], nv)
    c.r(NX1 - 5, EAV, NX1 - 5, F - 9, CLB[1])
    c.r(NX1 - 1, EAV, NX1, F - 9, CLB[2])
    c.r(NX1 - 5, EAV, NX1, EAV + 14, CLB[1])
    c.r(NX1 + 1, EAV, NX1 + 1, F - 9, OUT)
    for q in range(4):
        lancet(c, 126 + q * 38, F - 77, 21, 50, lit_ and lights[q], q, out=lit_ and not lights[q])                 # no lamp behind it at night: no colour in it either
    rf = box(TX1 - 2, RDG, NX1 + 6, EAV + 1)
    tone = lambda x, ci: 2 + (ci < 2) * 1 + ((x * 7 + ci * 13) % 11 == 0) - ((x * 5 + ci * 3) % 13 == 0) + (.0 if x < 230 else -.0) - (ci > 9) * 0
    Y.shakes(c, rf, ys - RDG - 5, tone, SLA, (7, 9, 8, 10, 7, 11, 8), (7,) * 13, 3)
    c.on(rf & (xs < TX1 + 22 - (ys - RDG) * .06), SLA[1])
    t = rf & (xs < TX1 + 22 - (ys - RDG) * .06)
    c.on(t & ((ys - RDG - 5) % 7 == 6), SLA[0])
    for (x, y, w, h) in ((214, RDG + 40, 26, 14), (150, RDG + 61, 18, 7)):                            # mended with tin and with new slate
        c.r(x, y, x + w, y + h, SLA[1])
        c.r(x, y, x + w, y + h - 1, '#8d8f8c')
        c.r(x, y, x + w, y + 1, '#b5b5aa')
        c.r(x + w - 1, y, x + w, y + h - 1, '#6f7274')
        c.r(x, y + h - 1, x + w, y + h - 1, '#6f7274')
        c.r(x + w // 2, y + 2, x + w // 2, y + h - 1, '#6f7274')
        c.r(x + w // 2 + 1, y + 2, x + w // 2 + 1, y + h - 2, '#a3a49d')
        for u in range(x + 2, x + w - 1, 4):                                                       # nailed all round
            c.px(u, y + 2, '#3b3d45')
            c.px(u, y + h - 2, '#3b3d45')
        for u in range(y + 2, y + h - 1, 4):
            c.px(x + 1, u, '#3b3d45')
            c.px(x + w - 2, u, '#3b3d45')
        c.r(x + 3, y + h - 1, x + 4, y + h + 1, '#6b4a3a')                                          # and it has run
    for (x, y) in ((186, RDG + 26), (260, RDG + 54), (240, RDG + 19)):                                  # slates gone
        c.r(x, y, x + 8, y + 5, SLA[0])
        c.r(x + 1, y + 5, x + 7, y + 5, CLAY[1])
    crust(c, rf, EAV, 820, 14)
    c.r(TX1 - 2, RDG - 1, NX1 + 8, RDG - 1, OUT)                                                  # ridge tiles
    c.r(TX1 - 2, RDG, NX1 + 7, RDG + 4, SLA[3])
    c.r(TX1 - 2, RDG, NX1 + 7, RDG + 1, SLA[4])
    c.r(TX1 - 2, RDG + 4, NX1 + 7, RDG + 4, SLA[0])
    for x in range(TX1 + 9, NX1 + 6, 13):
        c.r(x, RDG, x, RDG + 3, SLA[1])
    c.r(TX1, RDG, TX1 + 20, RDG + 3, SLA[2])
    c.r(NX1 + 5, RDG + 5, NX1 + 7, EAV + 3, CLB[4])                                               # the barge board, seen edge on
    c.r(NX1 + 7, RDG + 5, NX1 + 7, EAV + 3, CLB[2])
    c.r(NX1 + 8, RDG, NX1 + 8, EAV + 4, OUT)
    c.r(TX1, EAV + 2, NX1 + 7, EAV + 5, CLB[3])                                                  # the gutter board
    c.r(TX1, EAV + 2, NX1 + 7, EAV + 2, CLB[5])
    c.r(TX1, EAV + 5, NX1 + 7, EAV + 5, CLB[1])
    c.r(TX1, EAV + 6, NX1 + 8, EAV + 6, OUT)

    # ---------------- the tower
    TT = F - 212
    tw = box(TX0, TT, TX1, F - 8)
    clap(c, tw, TT, F - 9, 33)
    c.on(tw & (xs > TX1 - 11), CLB[2])                                                            # turning from the light
    c.on(tw & (xs > TX1 - 11) & (ys % 6 == 5), CLB[1])
    for (a, b, u, v) in ((TX0, TX0 + 5, 5, 3), (TX1 - 5, TX1, 3, 1)):                                    # corner boards
        c.r(a, TT, b, F - 9, CLB[u - 1])
        c.r(a, TT, a + 1, F - 9, CLB[u])
        c.r(b, TT, b, F - 9, CLB[v - 1])
    c.on(tw & (ys < TT + 9), CLB[1])
    c.r(TX0 - 1, TT, TX0 - 1, F - 9, OUT)
    c.r(TX1 + 1, TT, TX1 + 1, F - 9, OUT)
    for y in (F - 98, F - 152):                                                                   # string courses
        c.r(TX0 - 4, y - 1, TX1 + 4, y + 5, OUT)
        c.r(TX0 - 3, y, TX1 + 3, y + 4, CLB[4])
        c.r(TX0 - 3, y, TX1 + 3, y, CLB[5])
        c.r(TX0 - 3, y + 4, TX1 + 3, y + 4, CLB[2])
        c.r(TX1 - 8, y, TX1 + 3, y + 4, CLB[2])
        c.r(TX0, y + 6, TX1, y + 8, CLB[2])
        c.r(TX0 + 6, y + 6, TX1 - 6, y + 6, CLB[1])
    # the belfry: two arches, the bell between shutters gone
    def arch(cx, hw, y0, y1):
        return (np.abs(xs - cx) <= hw) & (ys <= y1) & (ys >= y0 + hw - np.sqrt(np.clip(hw * hw - (xs - cx) ** 2, 0, None)) * 1.0)
    A = arch(CDOOR, 21, F - 204, F - 158)
    c.on(ndi.binary_dilation(arch(CDOOR, 24, F - 207, F - 158)), OUT)
    c.on(arch(CDOOR, 24, F - 207, F - 158), CLB[4])
    c.on(arch(CDOOR, 24, F - 207, F - 158) & (xs > CDOOR + 3), CLB[2])
    c.on(A, '#1b1521')
    c.on(A & (ys < F - 190), '#120d16')
    c.on(A & (xs < CDOOR - 16), '#38303c')
    c.r(CDOOR - 21, F - 196, CDOOR + 21, F - 193, '#4a3432', A)                                    # the beam it hangs from
    c.r(CDOOR - 21, F - 196, CDOOR + 21, F - 196, '#6d4e42', A)
    c.grid(CDOOR - 12, F - 193, """
..........oooo..........
.........oihhgo.........
........oooooooo........
.......oeeddccbbo.......
......oeeeddccbbbo......
......oefeddcccbbo......
.....oeefeddcccbbbo.....
.....oeefeddcccbbbo.....
.....oeefeddcccbbbo.....
.....oeefeddcccbbbo.....
.....oeefedddccbbbo.....
.....oeefedddccbbbo.....
....oeeffedddccbbbbo....
....oeefeedddcccbbbo....
...oeeffeedddcccbbbbo...
...ooooooooooooooooooo..
..oeeffeeeddddcccbbbbbo.
.oeeffeeeeddddccccbbbbbo
.oooooooooooooooooooooo.
...........obbo.........
...........obbo.........
...........ooo..........
""", {'o': OUT, 'i': IRN[4], 'h': IRN[2], 'g': IRN[1], 'f': '#e6c06c', 'e': '#b98a44', 'd': '#8b6236', 'c': '#66452e', 'b': '#472f2a'}, A)
    c.r(CDOOR - 27, F - 158, CDOOR + 27, F - 153, OUT)
    c.r(CDOOR - 26, F - 157, CDOOR + 26, F - 155, CLB[5])
    c.r(CDOOR - 26, F - 154, CDOOR + 26, F - 154, CLB[2])
    # a round window in the middle stage
    for (r_, col) in ((15.4, OUT), (14.4, CLB[4]), (10.6, LED)):
        c.on(np.hypot(xs - CDOOR, ys - (F - 121)) <= r_, col)
    d = np.hypot(xs - CDOOR, ys - (F - 121))
    c.on((d <= 14.4) & (d > 10.6) & (xs + ys > CDOOR + F - 121 + 3), CLB[2])
    an = np.floor((np.arctan2(ys - (F - 121), xs - CDOOR) + np.pi) / (np.pi / 4))
    RG = ['#3a4a66', '#7d4143', '#2c3550', '#8c6c3c'] if not lit_ else ['#e49a44', '#d8643a', '#c06a34', '#ffd070']
    for q in range(8):
        c.on((d <= 9.6) & (d > 4.4) & (an == q), RG[q % 4])
    c.on(d <= 3.5, RG[3])
    for q in range(8):
        for r_ in np.arange(3.5, 10, .5):
            a = q * np.pi / 4
            c.px(int(round(CDOOR + r_ * np.cos(a))), int(round(F - 121 + r_ * np.sin(a))), LED if not lit_ else '#5a2a24')

    # ---------------- the spire
    SY0, SY1 = 24, TT + 1
    H = SY1 - SY0
    hw = (ys - SY0) / H * 46 + np.clip(ys - (SY1 - 16), 0, None) * .34                                # it kicks out at the foot
    sp = (ys >= SY0) & (ys <= SY1) & (np.abs(xs - CDOOR) <= hw)
    fl = (xs - CDOOR) < -hw * .42
    fr = (xs - CDOOR) > hw * .42
    crs = (8,) * 20
    for (k, b, sd_) in ((sp & fl, 3, 1), (sp & ~fl & ~fr, 2, 4), (sp & fr, 1, 7)):
        Y.shakes(c, k, ys - SY0, lambda x, ci, b=b: b + ((x * 7 + ci * 5) % 9 == 0) - ((x * 3 + ci * 11) % 10 == 0), SLA, (6, 7, 8, 6, 9, 7), crs, sd_)
    for s_ in (-1, 1):                                                                            # its two arrises
        for y in range(SY0 + 6, SY1 + 1):
            x = int(round(CDOOR + s_ * hw[y, 0] * .42))
            c.px(x, y, SLA[4] if s_ < 0 else SLA[3])
    crust(c, sp, SY1, 830, 13)
    c.r(CDOOR - 53, SY1, CDOOR + 53, SY1 + 6, OUT)
    c.r(CDOOR - 52, SY1 + 1, CDOOR + 52, SY1 + 5, CLB[3])
    c.r(CDOOR - 52, SY1 + 1, CDOOR + 52, SY1 + 1, CLB[5])
    c.r(CDOOR - 52, SY1 + 4, CDOOR + 52, SY1 + 5, CLB[1])
    c.r(CDOOR + 36, SY1 + 1, CDOOR + 52, SY1 + 4, CLB[2])
    X = Cv(CHW, CHH)                                                                              # an iron cross, a little out of true
    for y in range(4, SY0 + 5):
        x = CDOOR + (y < 12)
        X.r(x, y, x, y, IRN[4])
        X.r(x + 1, y, x + 1, y, IRN[2])
    X.r(CDOOR - 5, 10, CDOOR + 7, 10, IRN[4])
    X.r(CDOOR - 5, 11, CDOOR + 7, 11, IRN[2])
    W.ring_out(X)
    c.over(X)

    # ---------------- the door
    for (g, col) in ((25, OUT), (24, CLB[4])):
        c.on(arch(CDOOR, g, F - 82 - (g - 24), F - 8), col)
    c.on(arch(CDOOR, 24, F - 82, F - 8) & (xs > CDOOR + 5), CLB[2])
    c.on(arch(CDOOR, 20, F - 78, F - 8), OUT)
    D = arch(CDOOR, 19, F - 77, F - 8)
    lt_ = D & (ys < F - 57)
    c.on(D, DRD[2])
    for x in range(CDOOR - 19, CDOOR + 20, 5):
        c.r(x, F - 57, x, F - 8, DRD[1], D)
        c.r(x + 1, F - 57, x + 1, F - 8, DRD[3], D)
    c.on(D & (xs > CDOOR + 12) & (ys >= F - 57), DRD[1])
    c.r(CDOOR, F - 57, CDOOR, F - 8, OUT, D)
    c.on(D & (ys >= F - 57) & (ys < F - 53), DRD[0])
    for y in (F - 48, F - 20):                                                                    # long strap hinges
        for s_ in (-1, 1):
            xa = CDOOR + s_ * 18
            c.r(min(xa, xa - s_ * 13), y, max(xa, xa - s_ * 13), y + 1, IRN[1], D)
            c.r(min(xa, xa - s_ * 13), y, max(xa, xa - s_ * 13), y, IRN[3], D)
            c.r(xa - s_ * 14, y - 1, xa - s_ * 14, y + 2, IRN[1], D)
    for x in (CDOOR - 5, CDOOR + 3):                                                              # two rings
        c.grid(x, F - 35, ".kk.\nk..k\nk..k\n.jj.", {'k': BRS[2], 'j': BRS[1]})
    c.on(lt_, LED)                                                                                # the fan of glass over it
    an = np.floor((np.arctan2(F - 57 - ys, xs - CDOOR)) / (np.pi / 5))
    dd = np.hypot(xs - CDOOR, ys - (F - 57))
    for q in range(5):
        c.on(lt_ & (dd < 18.4) & (dd > 5.5) & (an == q), RG[(q * 3 + 1) % 4])
    for q in range(1, 5):
        for r_ in np.arange(5, 20, .5):
            a = q * np.pi / 5
            c.px(int(round(CDOOR + r_ * np.cos(a))), int(round(F - 57 - r_ * np.sin(a))), LED if not lit_ else '#5a2a24', lt_)
    c.r(CDOOR - 19, F - 58, CDOOR + 19, F - 57, CLB[3])
    c.r(CDOOR - 19, F - 57, CDOOR + 19, F - 57, CLB[1])

    # ---------------- the foot of dressed stone, the steps
    ft = box(TX0 - 3, F - 8, VX1 + 2, F)
    c.on(ft, STN[2])
    c.on(ft & (ys < F - 5), STN[4])
    c.on(ft & (ys == F - 8), STN[5])
    n = nz(CHW, CHH, 7, 840)
    c.on(ft & (ys >= F - 5) & (n > .1), M(STN[2], STN[3], .6))
    c.on(ft & (ys > F - 2), STN[1])
    x = TX0 + 8
    while x < VX1:
        c.r(x, F - 8, x, F, STN[1])
        x += 19 + (x * 7) % 12
    m = ft & (nz(CHW, CHH, 10, 841) > .16)
    c.on(m, MOS[1])
    c.on(m & ~np.roll(m, 1, 0), MOS[2])
    for q, (g, y) in enumerate(((27, F - 9), (31, F - 3), (35, F + 3))):
        c.r(CDOOR - g - 1, y - 1, CDOOR + g + 1, y + 7, OUT)
        c.r(CDOOR - g, y, CDOOR + g, y + 3, STN[5])
        c.r(CDOOR - g, y + 4, CDOOR + g, y + 6, STN[2])
        c.r(CDOOR - g, y + 6, CDOOR + g, y + 6, STN[1])
        c.r(CDOOR - g, y + 4, CDOOR + g, y + 4, STN[3])
        k = box(CDOOR - g, y, CDOOR + g, y + 3)
        c.on(k & (np.abs(xs - CDOOR + 2) > 15 + n * 9), STN[4])
        c.on(k & (xs > CDOOR + g - 6), STN[3])
    p = np.pad(c.m, 1)
    r = (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~c.m
    c.on(r, OUT)
    # ivy on the tower's cold corner
    rng = np.random.default_rng(5)
    for i in range(70):
        u = i / 70
        y = F - 6 - u * 96
        x = TX1 - 2 + 7 * np.sin(i * .9) * (1 - .5 * u) + 5 * np.sin(u * 5)
        g = ('.dd.\ndccb\n.bb.', 'dd.\ncdc\n.cb', '.d.\ndcb\ncb.', '.dc\ndcb')[int(rng.integers(0, 4))]
        c.grid(int(x), int(y) - 2, g, {'d': MOS[2 + (rng.random() < .25)], 'c': MOS[1], 'b': MOS[0]}, c.m)
    sod(c, F, 95, TX0 - 2, CDOOR - 37, tall=1.0)
    sod(c, F, 96, CDOOR + 37, VX1 + 1, tall=1.0)
    Y.tidy(c, [c], 4.0)
    return c


# ================================================================ the crows: what is watching
# The bird is the one the farm already has (locked/creatures_r3/crow.png, side on, its feet at 12, 17 of a 24 x 20 cell) in its own colours; the poses that
# face us or half face us are drawn here to stand beside it.
CRW = {'o': '#130e1a', 'a': '#262233', 'b': '#373650', 'c': '#525673', 'd': '#8089ab', 'p': '#635e66', 'q': '#a19a9c', 'e': '#f4dc94'}
_CROW = {'us': """
.....ooooo.....
....occbbao....
...ocdcbbaao...
...ocebbbeao...
...obbqqpbao...
....obqppao....
...occbpbbao...
..occcbbbbaao..
..ocdcbcbbaao..
..obccbcbbaao..
..obbcbbbaaao..
...obbbbaaao...
....obbaaao....
.....oaaao.....
.....p.op.p....
""", 'half': """
......ooooo.....
.....ocdbbao....
....ocdcbbbao...
....occbebbaoo..
....obbbbqqqqpo.
....occbbbpppo..
...ocdcbbbaao...
..ocddcbbbbao...
..occdccbbbaao..
..obccdcbbbaao..
..oabccbbbaaao..
..oaabbbbaaao...
.oaaooaaaaoo....
.oao..oooo......
.oo...p..p......
""", 'hunch': """
...ooooooo...
..occdbbbao..
.ocdcbbbbaao.
.ocebbbbeaao.
ocbbbqqpbbaao
occbbqppbbaao
ocdcbbpbbbaao
obccbbbbbbaao
oabcbbcbbaaao
.oabbbbbbaao.
.ooaabbaaaoo.
...ooaaaoo...
....p..p.....
""", 'mantle': """
.oo...............oo.
ocbo.............obao
ocdbo...ooooo...obbao
.ocdbo.ocdbbao.obbbao
.occdboocbbbaoobbbao.
..occdbobebbeobbbbao.
..occcdbbbqqpbbbbao..
...occcbbbqppbbbaao..
...ooccdbbbbbbbbaoo..
....oooccbbbbaaoo....
......obcbbbaao......
......oabbbaaao......
.......oaaaaao.......
........ooooo........
........p...p........
"""}
CROWP = {'us': (15, 7), 'half': (16, 7), 'hunch': (13, 6), 'mantle': (21, 10)}


def crow(pose, left=False):
    """(canvas, the point its feet stand on). side, back: the farm's own crow, looking right and looking back over its shoulder; us, half, hunch, mantle: these"""
    if pose in ('side', 'back'):
        from PIL import Image
        a = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'locked', 'creatures_r3', 'crow.png')).convert('RGBA'))[20 * (pose == 'back'):][:20]
        c = Cv(24, 20)
        c.a = a.copy()
        f = (12, 17)
    else:
        R = _CROW[pose].strip('\n').split('\n')
        c = Cv(max(map(len, R)), len(R))
        c.grid(0, 0, _CROW[pose], CRW)
        f = (CROWP[pose][1], len(R) - 1)
    if left:
        c.a = c.a[:, ::-1].copy()
        f = (c.w - 1 - f[0], f[1])
    return c, f
