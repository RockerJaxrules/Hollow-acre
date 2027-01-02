"""inn_f.py: the Lantern Inn from inside. Tess has the counter and the keys, Hob has the fire and the beer; there's a light in it for every hour of the night.

17 paces by 10. roomkit_f.py gives the beam, the side walls, the plaster and the boards of the floor; every piece of furniture and everything on the wall is drawn here by itself: its
own silhouette, its own wood, its own wear. Light from the upper left; by night each lantern has its own pool.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#2a1712', '#4c2e21', '#66422d', '#7d543a', '#9b6e4c']                                   # old oak boards, waxed by feet
FLOORC = '#66422d'
PLS = ['#6f4c2a', '#9c7342', '#c1965a', '#d5ad70', '#e8cb96']                                   # plaster the colour of thirty years of pipes
WN = ['#1e110e', '#38211a', '#533228', '#704639', '#946450']                                    # walnut: her counter, the clock, the letters
OAK = ['#2f1c14', '#523322', '#7a5034', '#a0724a', '#c49865', '#e2bf8c']
ASH = ['#6b5138', '#957450', '#bb9a6e', '#d8bb8e', '#efdcb4']                                   # scrubbed
STN = ['#2b2a32', '#4c4b52', '#6c6a6c', '#8b8780', '#aaa498', '#c9c3b2']
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']
PAP = ['#a89a78', '#cdbf98', '#e6dab6', '#f8f0d8']
FIR = ['#6a1c14', '#b03418', '#e8602a', '#ff9a3c', '#ffd470', '#fff4c4']
WP, DP, DOOR, WIN = 17, 10, 8.5, (1.3, 7.2)


def cobble(c, k, seed, step=(11, 8), tones=(2, 3, 3, 4), warm=()):
    """river stones: every one its own round, set in dark mortar"""
    ys, xs = np.nonzero(k)
    rng = np.random.default_rng(seed)
    P = [(x + (j % 2) * step[0] / 2 + rng.uniform(-2.4, 2.4), y + rng.uniform(-1.6, 1.6)) for j, y in enumerate(range(ys.min() - 4, ys.max() + 9, step[1])) for x in range(xs.min() - 8, xs.max() + 12, step[0])]
    P = np.array(P); T = rng.choice(tones, len(P)); W = rng.random(len(P))
    d = np.hypot(xs[:, None] - P[:, 0], (ys[:, None] - P[:, 1]) * 1.35)
    o = np.argsort(d, 1)[:, :2]; a, b = d[np.arange(len(xs)), o[:, 0]], d[np.arange(len(xs)), o[:, 1]]
    for x, y, i, p, q in zip(xs, ys, o[:, 0], a, b):
        t = int(T[i]); u, v = x - P[i, 0], y - P[i, 1]
        col = STN[0] if q - p < 1.5 else STN[t + 1] if u + v * 1.3 < -4.6 else STN[t - 1] if u + v * 1.3 > 4.4 else STN[t]
        if W[i] < .2 and q - p >= 1.5:
            col = M(col, '#a0683c', .3)
        c.px(x, y, col)


def lantern_(c, x, y, lit, w=6, h=12):
    """one of the house's lanterns, standing: x its middle, y its foot. Tin roof, ring, four panes"""
    c.r(x - 1, y - h - 11, x + 1, y - h - 11, OUT); c.r(x - 3, y - h - 9, x - 3, y - h - 7, OUT); c.r(x + 3, y - h - 9, x + 3, y - h - 7, OUT); c.px(x - 2, y - h - 10, IRN[4]); c.px(x + 2, y - h - 10, OUT)          # its ring, air through it
    c.on(poly(c.w, c.h, [(x, y - h - 6), (x + w + 1, y - h), (x - w - 1, y - h)]), OUT); c.on(poly(c.w, c.h, [(x, y - h - 4), (x + w - 1, y - h - 1), (x - w + 1, y - h - 1)]), BRS[2]); c.r(x - 3, y - h - 2, x - 1, y - h - 1, BRS[3])
    c.r(x - w, y - h, x + w, y, OUT); c.r(x - w + 1, y - h + 1, x + w - 1, y - 3, '#ffcf6e' if lit else '#9a8052'); c.r(x - w + 1, y - h + 1, x - 2, y - 3, '#ffe8a8' if lit else '#baa170')
    c.r(x - 1, y - 7, x + 1, y - 3, PAP[3]); c.px(x, y - 8, '#fffbe0' if lit else '#3a2a20')
    if lit:
        c.r(x, y - 10, x, y - 9, '#fffbe0'); c.px(x, y - 11, FIR[3])
    c.r(x, y - h + 1, x, y - 12, OUT)
    c.r(x - w - 1, y - 2, x + w + 1, y, OUT); c.r(x - w, y - 1, x + w, y - 1, BRS[2]); c.r(x - w, y - 1, x - 1, y - 1, BRS[3])


def mug(c, x, y):
    """pewter, a handle to the right; y its foot"""
    c.r(x, y - 8, x + 6, y, OUT); c.r(x + 1, y - 9, x + 5, y - 9, OUT); c.r(x + 1, y - 4, x + 5, y - 1, IRN[4]); c.r(x + 1, y - 4, x + 1, y - 1, IRN[5]); c.r(x + 5, y - 4, x + 5, y - 1, IRN[3]); c.r(x + 1, y - 8, x + 5, y - 5, IRN[5]); c.r(x + 2, y - 7, x + 4, y - 6, '#a8662c'); c.r(x + 2, y - 7, x + 3, y - 7, '#f4ecd0'); c.r(x + 6, y - 5, x + 8, y - 2, OUT); c.px(x + 7, y - 4, IRN[4]); c.px(x + 7, y - 3, IRN[4])


# ---------------------------------------------------------------- the fire
def hearth(fire=1):
    """the fire Hob won't let out: a chimney of river stones to the ceiling, a beam off a barge for a mantel, a pot on a crane. On the mantel a brass lantern, a pewter plate, a ship in a
    bottle. fire 0 banked, 1 by day, 2 of an evening. Canvas 112 x 138, foot (56, 132)"""
    w, h, F = 112, 138, 132
    c = Cv(w, h)
    ys, xs = grid(w, h)
    k = poly(w, h, [(22, 8), (90, 8), (90, 40), (100, 62), (100, F - 6), (11, F - 6), (11, 62), (22, 40)]); c.on(k, OUT); i = k & ~edge(k)
    cobble(c, i, 4)
    c.on(i & (ys < 13), STN[1]); c.on(i & (ys < 11), STN[0])                                               # the beam's shade
    s = i & (((xs > 92) & (ys > 60)) | ((xs > 85) & (ys < 53)))                                               # the side away from the light: the same stones, darker
    for q in np.unique(c.a[s][:, :3], axis=0):
        c.on(s & (c.a[..., :3] == q).all(-1), M('#%02x%02x%02x' % tuple(q), '#1c1a24', .38))
    c.on(i & (ys > 66) & (ys < 72), STN[1])                                                                  # the mantel's shade
    # the opening: long stones on end for an arch, black behind
    a = (ell(w, h, 55.5, 96, 28.4, 20.4) | rect(w, h, 27, 96, 84, F - 6)) & (ys < F - 5); b = (ell(w, h, 55.5, 97, 21.4, 14.4) | rect(w, h, 34, 97, 77, F - 6)) & (ys < F - 5)
    c.on(a, OUT); r = a & ~edge(a) & ~b; t = np.arctan2(ys - 97, xs - 55.5); c.on(r, STN[4]); c.on(r & (xs > 60), STN[3]); c.on(r & (ys < 97) & (np.abs((t * 5.2) % 1.6 - .8) < .12), OUT); c.on(r & (ys >= 97) & ((ys - 97) % 11 < 1), OUT); c.on(r & (ys < 81) & (xs < 56), STN[5])
    c.on(b, OUT); i = b & ~edge(b); c.on(i, '#17121a')
    if fire:
        c.on(i & ell(w, h, 55.5, 118, 22, 24), '#33191c'); c.on(i & ell(w, h, 55.5, 120, 16, 17), '#5a231c')
        for (x0, y0, x1, y1) in ((36, 96, 38, 120), (74, 96, 76, 120)):
            c.r(x0, y0, x1, y1, '#8a4a34')
    # logs on two iron dogs
    for x in (41, 68):
        c.r(x, 112, x + 3, 126, OUT); c.r(x + 1, 113, x + 1, 125, IRN[4]); disc(c, x + 1.5, 111, 1.6, 1.6, BRS[3])
    for (x, y, n) in ((39, 118, 33), (43, 113, 24)):
        c.r(x, y, x + n, y + 6, OUT); c.r(x + 1, y + 1, x + n - 1, y + 5, OAK[1]); c.r(x + 1, y + 1, x + n - 1, y + 1, OAK[3] if not fire else FIR[2]); disc(c, x + n - 2, y + 3, 2, 2, OAK[4]); c.px(x + n - 2, y + 3, OAK[2])
        if fire:
            for q in range(x + 3, x + n - 5, 6):
                c.r(q, y + 4, q + 2, y + 5, FIR[2]); c.px(q + 1, y + 4, FIR[4])
    if fire:
        T = [(43, 119, 8), (47, 116, 13), (52, 113, 18), (57, 115, 13), (62, 118, 8)] if fire == 1 else [(41, 119, 11), (46, 115, 17), (52, 113, 25), (58, 115, 17), (63, 119, 9), (68, 121, 6)]
        for kk, (x, y, n) in enumerate(T):
            d = 1 if kk % 2 else -1
            for t_ in range(n):
                hw = max(0, int(round((1 - t_ / n) ** .8 * (3.4 if n > 14 else 2.4)))); X = x + (d if n * .4 < t_ < n * .75 else 0)
                c.r(X - hw, y - t_, X + hw, y - t_, FIR[2] if t_ > n * .72 else FIR[3])
                if hw > 1 and t_ < n * .62:
                    c.r(X - hw + 1, y - t_, X + hw - 1, y - t_, FIR[4] if t_ > n * .3 else FIR[5])
        c.r(40, 124, 72, 125, FIR[1]); c.r(46, 124, 65, 124, FIR[3])
    else:
        c.r(42, 123, 70, 125, '#6a6468'); c.r(48, 122, 62, 122, '#8a8488'); c.px(52, 123, FIR[2]); c.px(60, 124, FIR[1])
    # the crane and its pot, swung out clear of the fire
    c.r(75, 88, 77, 124, OUT); c.r(76, 89, 76, 123, IRN[3]); c.r(64, 87, 77, 89, OUT); c.r(65, 88, 76, 88, IRN[4]); c.r(70, 89, 70, 93, OUT)
    k = ell(w, h, 70, 98, 6.4, 5.4) & (ys > 94); c.on(k, OUT); k = ell(w, h, 70, 98, 5.4, 4.4) & (ys > 95); c.on(k, IRN[2]); c.on(k & (xs < 68), IRN[4]); c.r(63, 93, 77, 95, OUT); c.r(64, 94, 76, 94, IRN[4])
    if fire:
        c.on(k & (ys > 100), '#a8583c')
        q = (ell(w, h, 55.5, 97, 24, 17) & ~ell(w, h, 55.5, 97, 21.4, 14.4)) & (ys < 97) & (ys > 80) | (rect(w, h, 32, 97, 33, 122) | rect(w, h, 78, 97, 79, 122))          # the light on the arch's inner edge
        for v in np.unique(c.a[q][:, :3], axis=0):
            if tuple(v) != tuple(int(OUT[n:n + 2], 16) for n in (1, 3, 5)):
                c.on(q & (c.a[..., :3] == v).all(-1), M('#%02x%02x%02x' % tuple(v), '#ff9a4a', .5 if fire == 2 else .32))
    # the hearthstone
    c.on(poly(w, h, [(6, 125), (105, 125), (110, F - 1), (110, F + 2), (1, F + 2), (1, F - 1)]), OUT); q = poly(w, h, [(7, 126), (104, 126), (109, F - 1), (2, F - 1)]); c.on(q, STN[3]); c.r(7, 126, 104, 126, STN[5]); c.r(2, F, 109, F + 1, STN[1]); c.r(40, 127, 41, F - 1, STN[1]); c.r(77, 127, 78, F - 1, STN[1]); c.r(48, 129, 66, 129, STN[2])
    if fire:
        c.r(44, 127, 68, 128, '#c08a5c')
    # the mantel on two stones that stick out
    for x in (17, 85):
        c.r(x, 64, x + 9, 73, OUT); c.r(x + 1, 65, x + 8, 72, STN[3]); c.r(x + 1, 65, x + 8, 66, STN[1]); c.r(x + 1, 67, x + 1, 72, STN[5])
    c.r(4, 53, 107, 65, OUT); c.r(5, 54, 106, 57, OAK[4]); c.r(5, 54, 106, 54, OAK[5]); c.r(5, 58, 106, 64, OAK[2]); c.r(5, 58, 106, 58, OAK[1]); c.r(5, 64, 106, 64, OAK[1])
    for (x, y, n) in ((9, 61, 21), (38, 62, 14), (60, 60, 26), (91, 62, 11)):
        c.r(x, y, x + n, y, OAK[1])
    c.r(30, 59, 32, 62, IRN[1]); c.px(31, 60, IRN[4]); c.r(80, 59, 82, 62, IRN[1]); c.px(81, 60, IRN[4])
    # on it
    lantern_(c, 21, 55, fire == 2)
    disc(c, 55, 46, 8, 8, IRN[4]); c.on(ell(w, h, 55, 46, 5.4, 5.4), IRN[3]); c.on(ell(w, h, 54.4, 45.4, 4.6, 4.6), IRN[4]); c.on(ell(w, h, 55, 46, 8.25, 8.25) & ~ell(w, h, 55.8, 46.8, 8, 8), IRN[5])
    k = ell(w, h, 84, 46.5, 10.4, 7) | rect(w, h, 93, 44, 98, 49); c.on(k, OUT); i = k & ~edge(k); c.on(i, '#5f8c94'); c.on(i & (ys == 41), '#a8ccc6'); c.on(i & (ys < 41), '#e2f2ec'); c.r(77, 42, 77, 44, '#e2f2ec'); c.r(96, 45, 98, 48, OAK[3]); c.on(i & (ys > 49), '#4a7a96'); c.on(i & (ys == 50) & (xs % 4 < 2), '#8ab4c8')
    c.r(79, 48, 89, 49, OAK[1]); c.r(78, 47, 78, 48, OAK[1]); c.r(90, 47, 90, 48, OAK[1]); c.r(80, 42, 80, 47, OAK[0]); c.r(86, 42, 86, 47, OAK[0])          # her hull, two masts, square sails
    c.r(81, 42, 84, 43, '#ffffff'); c.r(81, 45, 84, 46, '#ffffff'); c.r(87, 43, 90, 44, PAP[3]); c.r(87, 46, 89, 46, PAP[3]); c.r(78, 53, 79, 54, OAK[1]); c.r(89, 53, 90, 54, OAK[1])
    return c


def hearthrug():
    """a sheepskin before the fire, gone the colour of tea on the side that faces it. Canvas 92 x 40, foot (46, 35)"""
    c = Cv(92, 40)
    ys, xs = grid(92, 40)
    t = np.arctan2(ys - 20, (xs - 46) * .42); r = np.hypot((xs - 46) / 41., (ys - 20) / 15.5) + .05 * np.sin(t * 9) + .03 * np.sin(t * 17 + 1)
    for (x, y) in ((10, 8), (82, 8), (9, 33), (83, 33)):
        r = np.minimum(r, np.hypot((xs - x) / 8., (ys - y) / 5.5) + .1)
    c.on(r < 1.08, '#5a3c28'); c.on(r < 1.0, '#c0a27a'); c.on(r < .93, '#dcc6a0'); c.on((r < .8), '#ecdcbc')
    rng = np.random.default_rng(3)
    for _ in range(70):
        x, y = int(rng.integers(6, 84)), int(rng.integers(5, 34))
        if r[y, x] < .84:
            q = '#d2b98e' if rng.random() < .6 else '#fbf2dc'
            c.px(x, y, q); c.px(x + 1, y + 1, q); c.px(x + 2, y, q)
    return c


# ---------------------------------------------------------------- hers: the counter and what's behind it
def counter(lit=False):
    """Tess's counter: walnut, bowed in the middle by two hundred years of elbows, arches cut along the front of it, a brass rail for your boot. The guest book and its pen, a bell to
    press, a lantern. Canvas 116 x 72, foot (58, 66)"""
    w, h, F = 116, 72, 66
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(4, 32, 111, F, OUT); c.r(5, 33, 110, F - 1, WN[2]); c.r(5, 33, 5, F - 1, WN[4]); c.r(110, 33, 110, F - 1, WN[1]); c.r(5, 33, 110, 35, WN[0])
    for x in range(9, 105, 20):                                                                              # five arches
        k = (ell(w, h, x + 8.5, 45, 8.4, 7.4) | rect(w, h, x, 45, x + 17, 57)) & (ys < 58); c.on(k, WN[0]); i = (ell(w, h, x + 8.5, 46, 7.4, 6.4) | rect(w, h, x + 1, 46, x + 16, 57)) & (ys < 58); c.on(i, WN[3]); c.on(i & (xs == x + 1), WN[4]); c.on(i & (xs > x + 14), WN[2])
        for (u, a, b) in (((5, 47, 55), (11, 44, 48)), ((8, 43, 50), (12, 50, 55), (4, 51, 54)), ((6, 44, 53), (7, 53, 56)), ((4, 48, 52), (10, 45, 55)), ((9, 49, 56), (5, 45, 47), (13, 47, 50)))[(x - 9) // 20]:          # each its own board
            c.r(x + u, a, x + u, b, WN[2])
        c.r(x + 18, 37, x + 18, 37, WN[2]); c.r(x + 18, 38, x + 18, 57, WN[3])
    c.r(5, 59, 110, F - 1, WN[1]); c.r(5, 59, 110, 59, WN[3])
    # the rail: three brackets and a brass bar worn bright in the middle
    for x in (14, 57, 100):
        c.r(x, 60, x + 3, F, OUT); c.r(x + 1, 61, x + 2, F - 1, BRS[2]); c.r(x + 1, 61, x + 1, F - 1, BRS[3])
    c.r(8, 60, 107, 63, OUT); c.r(9, 61, 106, 62, BRS[2]); c.r(9, 61, 106, 61, BRS[3]); c.r(40, 61, 76, 61, '#fff0b8')
    t = poly(w, h, [(6, 17), (109, 17), (114, 30), (114, 34), (1, 34), (1, 30)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, WN[3]); c.on(i & (ys == 18), WN[4]); c.on(i & (ys == 30), WN[4]); c.on(i & (ys > 30), WN[1])
    for (x, y, n) in ((8, 24, 18), (50, 21, 14), (70, 27, 22), (20, 28, 11)):
        c.r(x, y, x + n, y, WN[2])
    if lit:
        for (rx, ry, q) in ((27, 9, M(WN[3], '#ffb850', .25)), (17, 6, M(WN[3], '#ffb850', .45))):
            c.on(i & ell(w, h, 94, 26, rx, ry) & (ys < 30) & (ys > 18), q)
    # the guest book, and the pen that's tied to it
    b = poly(w, h, [(26, 18), (39, 17), (40, 18), (53, 18), (57, 28), (42, 28), (41, 29), (22, 28)]); c.on(b, OUT); i = b & ~edge(b); c.on(i, PAP[3]); c.on(i & (xs > 38) & (xs < 42), PAP[1]); c.on(i & (ys == 27), PAP[1])
    for (y, n) in ((20, 7), (22, 8), (24, 6)):
        c.r(29, y, 29 + n, y, '#6a5a6a'); c.r(43, y, 43 + n - (y == 24) * 3, y, '#6a5a6a')
    c.grid(60, 10, '.......kk.\n.....kkwwk\n....kwwwk.\n...kwwpk..\n..kwwpwk..\n..kwpwk...\n.kwpwk....\n.kpkk.....\n.kk.......\nkk........\nk.........\nk.........\nk.........', {'k': OUT, 'w': PAP[3], 'p': PAP[0]}); c.on(ell(w, h, 60, 26, 4.4, 3), OUT); c.on(ell(w, h, 60, 25.6, 3.4, 2), '#34405a'); c.r(58, 25, 59, 25, '#7a8cb0')
    # the bell you press
    c.on(ell(w, h, 74, 26, 6.4, 5.4) & (ys < 28), OUT); c.on(ell(w, h, 74, 26, 5.4, 4.4) & (ys < 27), BRS[2]); c.on(ell(w, h, 72.6, 24.6, 2.4, 1.8), '#fff0b8'); c.r(73, 18, 75, 21, OUT); c.px(74, 19, BRS[3]); c.r(67, 27, 81, 29, OUT); c.r(68, 28, 80, 28, WN[0])
    lantern_(c, 94, 29, lit)
    return c


def rack():
    """the letters: whoever's been, and whoever's coming. Walnut again, by the same hand: sixteen little arches, a slope to sort on, two drawers that say nothing. Canvas 72 x 88, foot (36, 82)"""
    w, h, F = 72, 88, 82
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(6, 6, 65, F, OUT); c.r(7, 7, 64, F - 1, WN[2]); c.r(7, 7, 7, F - 1, WN[4]); c.r(64, 7, 64, F - 1, WN[1])
    t = poly(w, h, [(8, 1), (63, 1), (68, 6), (68, 9), (3, 9), (3, 6)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, WN[3]); c.on(i & (ys == 2), WN[4]); c.on(i & (ys == 6), WN[4]); c.on(i & (ys > 6), WN[1])
    c.r(10, 11, 61, 53, WN[1])
    L = {(0, 0): 'wb', (0, 2): 'w', (1, 1): 'pw', (1, 3): 'w', (2, 0): 'w', (2, 1): 'wwb', (2, 3): 'pb', (3, 2): 'w', (3, 0): 'b'}
    for r in range(4):
        for q in range(4):
            x, y = 11 + q * 13, 12 + r * 10 + (r > 1)
            k = (ell(w, h, x + 5.5, y + 4, 5.4, 4) | rect(w, h, x, y + 4, x + 11, y + 8)) & (ys <= y + 8); c.on(k, '#160d0e'); c.r(x, y + 9, x + 11, y + 9, WN[4])
            for n, p in enumerate(L.get((r, q), '')):
                u = x + 1 + n * 3; col = {'w': PAP[3], 'b': '#8fb0c4', 'p': '#e0b0a4'}[p]
                c.r(u, y + 2 + n % 2, u + 3, y + 8, OUT); c.r(u + 1, y + 3 + n % 2, u + 3, y + 8, col); c.r(u + 1, y + 3 + n % 2, u + 1, y + 8, M(col, '#ffffff', .4)); c.px(u + 3, y + 4 + (r + n) % 3, ('#b8443a', '#5a76a4', '#8a7c68', '#4c7c54')[(r * 2 + q + n) % 4]) if (r + q + n) % 3 else None
    # the slope, a bundle in string on it, a stamp
    t = poly(w, h, [(6, 52), (65, 52), (70, 61), (70, 64), (1, 64), (1, 61)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, WN[3]); c.on(i & (ys == 53), WN[4]); c.on(i & (ys == 61), WN[4]); c.on(i & (ys > 61), WN[1])
    c.on(poly(w, h, [(12, 53), (30, 53), (32, 60), (10, 60)]), OUT); c.on(poly(w, h, [(13, 54), (29, 54), (31, 59), (11, 59)]), PAP[2]); c.r(13, 54, 29, 54, PAP[3]); c.r(20, 53, 21, 60, '#a4623a'); c.r(11, 57, 31, 57, '#a4623a')
    c.r(48, 48, 52, 58, OUT); c.r(49, 49, 51, 53, OAK[3]); c.r(49, 49, 49, 53, OAK[5]); c.r(46, 54, 54, 59, OUT); c.r(47, 55, 53, 58, IRN[3]); c.r(47, 55, 53, 55, IRN[5])
    for x in (10, 37):
        c.r(x, 66, x + 24, 75, OUT); c.r(x + 1, 67, x + 23, 74, WN[3]); c.r(x + 1, 67, x + 23, 67, WN[4]); c.r(x + 1, 74, x + 23, 74, WN[1]); c.r(x + 9, 69, x + 15, 72, OUT); c.r(x + 10, 70, x + 14, 70, BRS[3]); c.r(x + 10, 71, x + 14, 71, BRS[1])
    c.r(18, F - 4, 53, F, OUT); c.r(7, F - 4, 17, F - 1, WN[1]); c.r(54, F - 4, 64, F - 1, WN[1])
    return c


def kegs():
    """what Hob draws from: two casks lying on an oak cradle, their heads to you, a third up on their shoulders; brass taps, a tray, a drip that is always just about to. Canvas 74 x 66,
    foot (37, 60)"""
    w, h, F = 74, 66, 60
    c = Cv(w, h)
    ys, xs = grid(w, h)

    def cask(x, y, r, tap):
        for d in range(4, -1, -1):                                                                           # its belly going back
            c.on(ell(w, h, x, y - d, r + 1.4, r + 1.4), OUT)
        c.on(ell(w, h, x, y - 3, r + .3, r + .3) & ~ell(w, h, x, y, r + .3, r + .3), OAK[2]); c.on(ell(w, h, x, y, r + .4, r + .4), IRN[3]); c.on(ell(w, h, x, y, r + .4, r + .4) & (xs + ys < x + y - r * .7), IRN[5]); c.on(ell(w, h, x, y, r - 1.2, r - 1.2), OUT)
        i = ell(w, h, x, y, r - 2.2, r - 2.2); c.on(i, OAK[4]); c.on(i & (xs + ys > x + y + 5), OAK[3]); c.on(i & (xs + ys < x + y - 9), OAK[5])
        for d in (-6, -1, 5):
            c.on(i & (xs == int(x) + d), OAK[2])
        if tap:
            c.r(int(x) - 2, int(y) + 2, int(x) + 2, int(y) + 6, OUT); c.r(int(x) - 1, int(y) + 3, int(x) + 1, int(y) + 5, BRS[3]); c.r(int(x) - 1, int(y) + 6, int(x) + 1, int(y) + 9, OUT); c.px(int(x), int(y) + 7, BRS[2]); c.r(int(x) - 3, int(y), int(x) + 3, int(y) + 2, OUT); c.r(int(x) - 2, int(y) + 1, int(x) + 2, int(y) + 1, BRS[3])
        else:
            disc(c, x, y + 1, 1.6, 1.6, OAK[1]); c.on(i & (ys == int(y) - 5) & (np.abs(xs - x) < 5), '#8a3a2a'); c.on(i & (ys == int(y) - 3) & (np.abs(xs - x) < 3), '#8a3a2a')
    for x in (8, 60):
        c.r(x, 44, x + 6, F, OUT); c.r(x + 1, 45, x + 5, F - 1, OAK[1])
    cask(21, 37, 13, True); cask(53, 37, 13, True)
    s = ell(w, h, 37, 21, 13.8, 13.8) & (ys > 22) & (ell(w, h, 21, 37, 14.4, 14.4) | ell(w, h, 53, 37, 14.4, 14.4))                    # what the top one throws on the two under it
    s = np.roll(s, 3, 0) & (ell(w, h, 21, 37, 13, 13) | ell(w, h, 53, 37, 13, 13))
    for q in np.unique(c.a[s][:, :3], axis=0):
        c.on(s & (c.a[..., :3] == q).all(-1), M('#%02x%02x%02x' % tuple(q), '#2a1712', .42))
    cask(37, 17, 12, False)
    c.r(3, 49, 70, 55, OUT); c.r(4, 50, 69, 54, OAK[3]); c.r(4, 50, 69, 50, OAK[5]); c.r(4, 54, 69, 54, OAK[1])
    for x in (5, 35, 63):
        c.r(x - 1, 46, x + 5, F, OUT); c.r(x, 47, x + 4, F - 1, OAK[2]); c.r(x, 47, x, F - 1, OAK[4])
    c.r(12, F - 5, 62, F, OUT); c.r(13, F - 4, 61, F - 2, IRN[3]); c.r(13, F - 4, 61, F - 4, IRN[5]); c.r(14, F - 3, 60, F - 3, '#5a3a20')
    return c


def clock():
    """the long clock from the landing. It says three, and has for as long as Tess has dusted it. A painted moon over the dial, twelve marks and two iron hands, a brass bob on its rod behind
    a tall glass. Canvas 38 x 112, foot (19, 106)"""
    w, h, F = 38, 112, 106
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(8, 44, 29, 84, OUT); c.r(9, 45, 28, 83, WN[2]); c.r(9, 45, 9, 83, WN[4]); c.r(28, 45, 28, 83, WN[1])
    c.r(4, 82, 33, F, OUT); c.r(5, 83, 32, F - 1, WN[2]); c.r(5, 83, 32, 84, WN[4]); c.r(5, 83, 5, F - 1, WN[4]); c.r(32, 85, 32, F - 1, WN[1]); c.r(9, 88, 28, 99, WN[1]); c.r(10, 89, 28, 99, WN[3]); c.r(10, 89, 28, 89, WN[4]); c.r(5, 102, 32, F - 1, WN[1]); c.r(5, 102, 32, 102, WN[3])
    # the hood: a broken arch, a brass acorn between its horns
    k = poly(w, h, [(3, 14), (6, 6), (12, 6), (16, 11), (21, 11), (25, 6), (31, 6), (34, 14), (34, 45), (3, 45)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, WN[2]); c.on(i & (xs < 6), WN[4]); c.on(i & (xs > 32), WN[1]); c.on(i & (ys < 9), WN[4]); c.r(4, 15, 33, 15, WN[1]); c.r(4, 14, 33, 14, WN[4])
    c.r(17, 5, 20, 11, OUT); c.r(18, 3, 19, 5, OUT); c.r(18, 6, 19, 10, BRS[3]); c.px(18, 4, BRS[3]); c.px(19, 4, BRS[2])
    c.r(3, 42, 34, 46, OUT); c.r(4, 43, 33, 45, WN[3]); c.r(4, 43, 33, 43, WN[4])
    k = ell(w, h, 18.5, 27, 12.4, 12.4) | rect(w, h, 7, 28, 30, 40); c.on(k, OUT); i = k & ~edge(k); c.on(i, BRS[2]); c.on(i & (xs + ys < 38), BRS[3])
    d = ell(w, h, 19, 31, 9.6, 9.6); c.on(d, OUT); d = ell(w, h, 19, 31, 8.6, 8.6); c.on(d, PAP[3]); c.on(d & (np.hypot(xs - 17.5, ys - 29.5) > 8.8), PAP[2])
    c.on(ell(w, h, 18.5, 19, 6.4, 3.4), OUT); c.on(ell(w, h, 18.5, 19, 5.4, 2.6), '#2c3c60'); disc(c, 20, 19, 1.8, 1.8, '#f6e6a8', None); c.px(15, 18, PAP[3]); c.px(14, 20, PAP[3])
    for n in range(12):                                                                                       # twelve marks, the quarters longer
        a = np.pi * n / 6; X, Y = 19 + 7.3 * np.sin(a), 31 - 7.3 * np.cos(a); c.px(int(round(X)), int(round(Y)), '#3a2a24' if n % 3 == 0 else '#8a705a')
        if n % 3 == 0:
            c.px(int(round(19 + 6.2 * np.sin(a))), int(round(31 - 6.2 * np.cos(a))), '#3a2a24')
    c.r(18, 25, 19, 31, OUT); c.r(19, 30, 23, 31, OUT); c.px(24, 30, OUT); c.px(19, 24, OUT); c.r(18, 30, 19, 31, BRS[1])          # three o'clock
    # the case: a tall glass, the rod, the bob
    c.r(12, 48, 25, 81, WN[1]); c.r(13, 49, 25, 81, WN[3]); c.r(13, 49, 25, 49, WN[4])
    g = (ell(w, h, 19, 55, 4.6, 4.2) | rect(w, h, 15, 55, 23, 78)) & (ys < 79); c.on(g, OUT); g &= ~edge(g); c.on(g, '#241a1e'); c.on(g & (xs == 16), '#4a3a40'); c.r(19, 52, 19, 70, BRS[1]); disc(c, 19, 72, 2.5, 2.5, BRS[2]); c.r(18, 71, 18, 72, '#fff0b8'); c.r(18, 70, 19, 70, BRS[3])
    c.r(24, 63, 25, 66, OUT); c.px(24, 64, BRS[3]); c.px(24, 65, BRS[2])                                       # its latch
    return c


def keyboard():
    """the keys: eight rooms, a brass hook and a painted number of dots for each, and one hook with nothing on it, where the wood under it has stayed dark. 52 x 38"""
    w, h = 52, 38
    c = Cv(w, h)
    k = poly(w, h, [(0, 6), (12, 6), (18, 0), (33, 0), (39, 6), (51, 6), (51, 37), (0, 37)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, WN[3])
    ys, xs = grid(w, h); c.on(i & (ys == 7) & ((xs < 13) | (xs > 38)), WN[4]); c.on(i & (ys == 1), WN[4]); c.on(i & (xs == 1), WN[4]); c.on(i & (ys == 36), WN[1]); c.on(i & (xs == 50), WN[1]); c.r(4, 21, 47, 21, WN[1]); c.r(4, 22, 47, 22, WN[4])
    lx = 25; c.r(lx - 3, 3, lx + 3, 9, OUT); c.r(lx - 2, 4, lx + 2, 8, '#ffcf6e'); c.r(lx - 1, 2, lx + 1, 3, BRS[3])                  # the house's sign, a hand high
    for r in range(2):
        for q in range(4):
            x, y = 6 + q * 12, 11 + r * 14
            c.r(x - 1, y - 1, x + 3, y + 1, OUT); c.r(x, y, x + 2, y, BRS[3])
            if (r, q) == (1, 2):
                c.r(x - 1, y + 2, x + 3, y + 9, WN[2]); continue
            tag = ('#b8443a', '#4a7a9c', '#d8a83c', '#5a8a54')[(r * 3 + q) % 4]
            c.on(ell(w, h, x + 1, y + 3, 2.9, 2.6), OUT); c.on(ell(w, h, x + 1, y + 3, 1.9, 1.6), BRS[3]); c.px(x + 1, y + 3, OUT); c.r(x, y + 5, x + 2, y + 9, OUT); c.r(x + 1, y + 5, x + 1, y + 8, BRS[3]); c.r(x + 2, y + 7, x + 3, y + 9, OUT); c.px(x + 2, y + 8, BRS[2])
            c.r(x + 4, y + 1, x + 7, y + 5, OUT); c.r(x + 5, y + 2, x + 6, y + 4, tag)
    return c


def wlantern(lit=False):
    """one of the house's lanterns on an iron arm. 24 x 38"""
    c = Cv(24, 38)
    c.r(0, 6, 3, 26, OUT); c.r(1, 7, 2, 25, IRN[2]); c.r(1, 7, 1, 25, IRN[4]); c.r(2, 8, 15, 10, OUT); c.r(3, 9, 14, 9, IRN[4]); bar(c, (3, 20), (9, 11), 1, IRN[3])
    c.r(13, 9, 14, 13, OUT); lantern_(c, 13, 35, lit)
    return c


# ---------------------------------------------------------------- where they sit
def bent(turn):
    """the bentwood chairs: a hoop of steamed beech, a cane seat gone gold. turn: which way whoever sits in it looks. Canvas 32 x 52, foot (16, 47)"""
    w, h, F = 32, 52, 47
    c = Cv(w, h)
    ys, xs = grid(w, h)
    B = ['#3a1c14', '#6a3420', '#94502e', '#bc7444', '#dc9c68']
    s = 1 if turn == 'E' else -1
    X = lambda x: x if s > 0 else w - 1 - x
    R = lambda x0, y0, x1, y1, q: c.r(min(X(x0), X(x1)), y0, max(X(x0), X(x1)), y1, q)
    # the back, seen from its side: a hoop, a smaller one in it
    k = ell(w, h, X(9), 17, 6.4, 15.4) & ~ell(w, h, X(9), 17, 3.4, 12.4) & (ys < 30); g = np.zeros_like(k); g[1:] |= k[:-1]; g[:-1] |= k[1:]; g[:, 1:] |= k[:, :-1]; g[:, :-1] |= k[:, 1:]
    c.on(g, OUT); c.on(k, B[2]); c.on(k & (xs < X(9) - 3), B[4]); c.on(k & (xs > X(9) + 3), B[1]); c.on(k & (ys < 5), B[4])
    R(8, 8, 10, 29, OUT); R(9, 8, 9, 29, B[3])
    # legs: splayed, a ring of wood between them
    for (a, e, q) in ((9, 7, 1), (23, 25, 1)):
        bar(c, (X(a), 34), (X(e), F - 3), 2, B[1], B[2])
    c.on(ell(w, h, X(16), 40, 9.4, 2.4) & ~ell(w, h, X(16), 40, 7, 1.2), B[1])
    for (a, e) in ((5, 3), (26, 28)):
        x0, x1 = X(a), X(e); bar(c, (x0 - (s < 0), 34), (x1 - (s < 0), F - 1), 2, B[2], B[4], B[2])
    c.on(ell(w, h, X(16), 33, 13.4, 5.2), OUT); c.on(ell(w, h, X(16), 31, 13.4, 5.2), OUT); c.on(ell(w, h, X(16), 33, 12.4, 4.2), B[1]); c.on(ell(w, h, X(16), 31, 12.4, 4.2), B[3]); c.on(ell(w, h, X(16), 31, 12.4, 4.2) & (ys < 29), B[4])
    k = ell(w, h, X(16), 31, 9.6, 2.9); c.on(k, '#d8b468'); c.on(k & ((xs + ys) % 3 == 0), '#a47c3c')
    return c


def ladder(turn):
    """the ladder-backs: ash, four slats, rush seats, not two of them level. turn E, W: from the side; N: whoever sits has their back to us. Canvas 32 x 56, foot (16, 51)"""
    w, h, F = 32, 56, 51
    c = Cv(w, h)
    RS = ['#6e5a2c', '#9c8444', '#c4ac64', '#e0cc8c']
    if turn == 'N':
        for x in (8, 21):
            c.r(x, 30, x + 3, F - 6, OUT); c.r(x + 1, 31, x + 2, F - 7, ASH[0])
        c.on(poly(w, h, [(7, 26), (24, 26), (28, 34), (28, 37), (3, 37), (3, 34)]), OUT); c.on(poly(w, h, [(8, 27), (23, 27), (27, 34), (4, 34)]), RS[2]); c.r(4, 35, 27, 36, RS[0])
        for k in range(4):
            c.r(8 + k * 5, 28, 9 + k * 5, 33, RS[1])
        for x in (3, 25):
            c.r(x - 1, 2, x + 4, F, OUT); c.r(x, 3, x + 3, F - 1, ASH[2]); c.r(x, 3, x, F - 1, ASH[4]); c.r(x + 3, 3, x + 3, F - 1, ASH[1]); c.r(x, 2, x + 3, 3, ASH[4])
        for k, y in enumerate((6, 13, 20)):
            c.on(poly(w, h, [(7, y), (15, y - 2), (24, y), (24, y + 5), (7, y + 5)]), OUT); c.on(poly(w, h, [(7, y + 1), (15, y - 1), (24, y + 1), (24, y + 4), (7, y + 4)]), ASH[3]); c.r(8, y + 4, 23, y + 4, ASH[1]); c.r(12, y, 18, y, ASH[4])
        c.r(7, 41, 24, 43, OUT); c.r(7, 42, 24, 42, ASH[2])
        return c
    s = 1 if turn == 'E' else -1
    X = lambda x: x if s > 0 else w - 1 - x
    R = lambda x0, y0, x1, y1, q: c.r(min(X(x0), X(x1)), y0, max(X(x0), X(x1)), y1, q)
    L, D = (ASH[4], ASH[1]) if s > 0 else (ASH[4], ASH[1])

    def post(x0, y0, x1, y1, w_):
        a, b = min(X(x0), X(x1)), max(X(x0), X(x1)); c.r(a - 1, y0 - 1, b + 1, y1 + 1, OUT); c.r(a, y0, b, y1, ASH[2]); c.r(a, y0, a, y1, L); c.r(b, y0, b, y1, D)
    post(10, 3, 11, F - 6, 2); post(25, 33, 26, F - 6, 2)
    for y in (6, 13, 20):                                                                                     # the slats, end on
        R(6, y, 11, y + 4, OUT); R(7, y + 1, 10, y + 3, ASH[3]); R(7, y + 1, 10, y + 1, ASH[4])
    k = poly(w, h, [(X(5), 28), (X(24), 28), (X(28), 34), (X(28), 37), (X(4), 37), (X(4), 33)]); c.on(k, OUT); i = k & ~edge(k); ys, xs = grid(w, h); c.on(i, RS[2]); c.on(i & (ys < 30), RS[3]); c.on(i & (ys > 34), RS[0]); c.on(i & (ys <= 34) & ((xs + ys) % 5 == 0), RS[1])
    R(5, 42, 26, 44, OUT); R(5, 43, 26, 43, ASH[2])
    post(4, 2, 6, F - 1, 3); post(26, 36, 28, F - 1, 3)
    return c


def bench():
    """what goes with the long table: one plank, a leg let through it at each corner, a hollow for everybody who ever had soup. Canvas 108 x 32, foot (54, 26)"""
    w, h, F = 108, 32, 26
    c = Cv(w, h)
    for x in (16, 88):
        c.r(x - 2, 12, x + 2, F - 4, OUT); c.r(x - 1, 13, x + 1, F - 5, ASH[0])
    for (a, e) in ((9, 5), (96, 100)):
        bar(c, (a, 12), (e, F - 1), 3, ASH[1], ASH[3], ASH[0])
    c.on(poly(w, h, [(4, 4), (103, 4), (106, 11), (106, 15), (1, 15), (1, 11)]), OUT); t = poly(w, h, [(5, 5), (102, 5), (105, 11), (2, 11)]); c.on(t, ASH[3]); c.r(5, 5, 102, 5, ASH[4]); c.r(2, 11, 105, 11, ASH[4]); c.r(2, 12, 105, 14, ASH[1])
    for x in (18, 45, 73):
        c.r(x, 8, x + 15, 8, ASH[2]); c.r(x + 3, 9, x + 11, 9, ASH[2])
    for x in (9, 96):
        c.r(x, 6, x + 3, 8, OUT); c.r(x + 1, 7, x + 2, 7, ASH[1])
    return c


def longtable(lit=False):
    """the long table: scrubbed ash on two cut trestles, wedged through. A place is laid at the far end of it every night, and nobody says for whom; bread, a cheese, mugs, a lantern.
    Canvas 140 x 74, foot (70, 68)"""
    w, h, F = 140, 74, 68
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(37, 44, 102, 47, '#2e1c18'); c.r(37, 48, 102, 49, '#3c2620')                                          # its shade, between the legs
    c.r(20, 53, 119, 58, OUT); c.r(21, 54, 118, 57, ASH[1]); c.r(21, 54, 118, 54, ASH[2])                       # the bar between, a wedge at each end of it
    for x in (22, 107):
        k = poly(w, h, [(x - 5, 42), (x + 15, 42), (x + 11, 50), (x + 11, 56), (x + 17, F - 4), (x + 17, F), (x - 7, F), (x - 7, F - 4), (x - 1, 56), (x - 1, 50)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, ASH[2]); c.on(i & ~np.roll(i, 1, 1), ASH[4]); c.on(i & ~np.roll(i, -1, 1), ASH[0]); c.on(i & (ys < 47), ASH[0])
        c.r(x + 3, 54, x + 7, 57, OUT); c.r(x + 4, 55, x + 6, 56, ASH[4])
        c.r(x + 5, 61, x + 5, 65, ASH[1])
    t = poly(w, h, [(7, 18), (132, 18), (138, 38), (138, 43), (1, 43), (1, 38)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, ASH[3]); c.on(i & (ys == 19), ASH[4]); c.on(i & (ys == 38), ASH[4]); c.on(i & (ys > 38), ASH[1])
    for y in (25, 32):                                                                                       # three boards
        c.on(i & (ys == y), ASH[1])
    for (x, y, n) in ((12, 22, 18), (64, 21, 20), (30, 29, 14), (88, 28, 24), (14, 36, 20), (70, 35, 26), (108, 36, 14)):
        c.r(x, y, x + n, y, ASH[2])
    if lit:
        for (rx, ry, q) in ((34, 11, M(ASH[3], '#ffc868', .35)), (20, 7, M(ASH[3], '#ffd888', .6))):
            c.on(i & ell(w, h, 70, 31, rx, ry) & (ys < 38) & (ys > 19), q)
    # the bread on its board, a knife; a cheese with a piece out
    c.on(ell(w, h, 34, 31, 13.4, 5.4), OUT); c.on(ell(w, h, 34, 30.4, 12.4, 4.4), OAK[3]); k = ell(w, h, 33, 26, 10.4, 6.4); c.on(k, OUT); i = ell(w, h, 33, 26, 9.4, 5.4); c.on(i, '#c4843c'); c.on(i & (ys < 25), '#e8b468'); c.on(i & (ys > 28), '#8a5426')
    for x in (28, 33, 38):
        c.r(x, 22, x + 1, 24, '#fbe4b0')
    c.r(44, 32, 54, 34, OUT); c.r(45, 33, 50, 33, IRN[5]); c.r(51, 33, 53, 33, OAK[1])
    k = poly(w, h, [(89, 26), (94, 20), (103, 20), (107, 26), (107, 33), (89, 33)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, '#e0ae40'); c.on(i & (ys < 27), '#fae6a0'); c.on(i & (ys == 27), '#c8923a'); c.r(93, 30, 94, 31, '#a87428'); c.r(101, 29, 103, 30, '#a87428')          # its top, its cut side
    # the laid place, at the far right: a plate, a fork, a folded cloth
    c.on(ell(w, h, 121, 30, 8.4, 4.4), OUT); c.on(ell(w, h, 121, 30, 7.4, 3.4), PAP[3]); c.on(ell(w, h, 121, 30, 4.6, 1.8), PAP[1]); c.r(109, 27, 109, 33, IRN[2]); c.r(131, 27, 131, 34, IRN[2])
    mug(c, 14, 33); mug(c, 78, 27)
    lantern_(c, 66, 33, lit)
    return c


def round_():
    """the round table by the fire: one oak foot with three claws, a ring for every glass it's ever held; a candle in a bottle, a pipe left in its dish. Canvas 66 x 60, foot (33, 54)"""
    w, h, F = 66, 60, 54
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for (a, e) in (((32, 44), (17, F - 3)), ((32, 44), (47, F - 3))):
        bar(c, a, e, 4, OAK[2], OAK[4], OAK[1])
    for x in (13, 47):
        c.r(x, F - 4, x + 6, F, OUT); c.r(x + 1, F - 3, x + 5, F - 1, OAK[3])
    c.r(28, 28, 37, 48, OUT); c.r(29, 29, 36, 47, OAK[3]); c.r(29, 29, 30, 47, OAK[5]); c.r(35, 29, 36, 47, OAK[1])
    for (y, r) in ((36, 6.6), (43, 7.4)):
        c.on(ell(w, h, 32.5, y, r + 1, 3.4), OUT); c.on(ell(w, h, 32.5, y, r, 2.4), OAK[3]); c.r(int(33 - r), y - 1, 31, y - 1, OAK[5])
    c.r(29, 47, 36, F, OUT); c.r(30, 47, 35, F - 1, OAK[2]); c.r(30, 47, 30, F - 1, OAK[4])
    c.on(ell(w, h, 32.5, 25, 31.4, 11.4), OUT); c.on(ell(w, h, 32.5, 21, 31.4, 11.4), OUT); c.on(ell(w, h, 32.5, 25, 30.4, 10.4), OAK[1]); c.on(ell(w, h, 32.5, 24, 30.4, 10.4), OAK[2]); t = ell(w, h, 32.5, 21, 30.4, 10.4); c.on(t, OAK[4]); c.on(t & ~ell(w, h, 33, 21.6, 29.6, 9.8), OAK[5])
    c.on(t & (np.abs((ys - 21) - 4) < .5) & (xs > 10) & (xs < 40), OAK[3]); c.on(t & (ys == 15) & (xs > 26) & (xs < 50), OAK[3]); c.on(t & (ys == 20) & (xs > 38), OAK[3])
    for (x, y) in ((14, 20), (44, 27)):
        c.on(ell(w, h, x, y, 4, 2) & ~ell(w, h, x, y, 3, 1.1), OAK[3])
    # the bottle and the candle in it, run down
    c.r(27, 10, 35, 24, OUT); c.r(28, 12, 34, 23, '#4c6e4a'); c.r(28, 12, 29, 23, '#88b07c'); c.r(34, 12, 34, 23, '#324c34'); c.r(29, 7, 33, 12, OUT); c.r(30, 8, 32, 11, '#4c6e4a'); c.r(29, 1, 33, 8, OUT); c.r(30, 2, 32, 9, PAP[3]); c.r(32, 3, 32, 9, PAP[1]); c.r(28, 9, 29, 14, PAP[3]); c.px(33, 11, PAP[2]); c.px(31, 1, '#2a1c18')
    # the pipe in its dish
    c.on(ell(w, h, 48, 19, 6.4, 3.4), OUT); c.on(ell(w, h, 48, 18.6, 5.4, 2.4), '#5a7e94'); c.r(43, 15, 47, 19, OUT); c.r(44, 16, 46, 18, '#8a4a2a'); c.px(44, 16, '#c07a4c'); c.r(47, 16, 54, 18, OUT); c.r(48, 17, 53, 17, '#8a4a2a')
    return c


def cards():
    """the card table: green baize let into an oak edge, bowed legs; a hand dealt and left, and a stack of pennies nobody's touched since. Canvas 58 x 52, foot (29, 46)"""
    w, h, F = 58, 52, 46
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (10, 44):
        c.r(x, 26, x + 3, F - 7, OUT); c.r(x + 1, 27, x + 2, F - 8, OAK[0])
    c.r(8, 26, 49, 31, '#1c1214')
    for (a, m, e) in (((5, 27), (2, 34), (5, F - 1)), ((50, 27), (53, 34), (50, F - 1))):
        bar(c, a, m, 3, OAK[2], OAK[4], OAK[1]); bar(c, m, e, 3, OAK[2], OAK[4], OAK[1])
    for x in (3, 49):
        c.r(x, F - 3, x + 6, F, OUT); c.r(x + 1, F - 2, x + 5, F - 1, OAK[3])
    c.r(3, 23, 54, 30, OUT); c.r(4, 24, 53, 29, OAK[2]); c.r(4, 29, 53, 29, OAK[1]); c.r(22, 25, 35, 28, OAK[1]); c.r(23, 26, 34, 28, OAK[3]); c.r(28, 26, 29, 27, BRS[3])
    t = poly(w, h, [(6, 6), (51, 6), (56, 21), (56, 25), (1, 25), (1, 21)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, OAK[4]); c.on(i & (ys == 7), OAK[5]); c.on(i & (ys == 21), OAK[5]); c.on(i & (ys > 21), OAK[1])
    t = poly(w, h, [(9, 9), (48, 9), (52, 19), (5, 19)]); c.on(t, '#1e3a2c'); t = poly(w, h, [(10, 10), (48, 10), (51, 19), (6, 19)]); c.on(t, '#3c6e50'); c.on(t & (xs + ys * 2 < 48), '#4c8260'); c.r(30, 17, 42, 17, '#336046')
    def card(x, y, q, s):                                                                                    # flat on the baize, so it leans as the table does
        k = poly(w, h, [(x, y), (x + 5, y), (x + 5 + s, y + 5), (x + s - 1, y + 5)]); c.on(k, OUT); n = k & ~edge(k); c.on(n, PAP[3] if q != 'x' else '#a84038'); c.px(x + 2, y + 2, {'r': '#c03a34', 'b': '#2a2630', 'x': '#e8b0a0'}[q]); c.px(x + 3, y + 3, {'r': '#c03a34', 'b': '#2a2630', 'x': '#e8b0a0'}[q])
    for (x, q) in ((12, 'r'), (17, 'b'), (22, 'r')):
        card(x, 13, q, -1)
    for x in (32, 36):
        card(x, 9, 'x', 1)
    c.r(42, 11, 49, 19, OUT); c.r(43, 12, 48, 14, '#a84038'); c.r(44, 13, 47, 13, '#e8b0a0'); c.r(43, 15, 48, 18, PAP[2]); c.r(43, 16, 48, 16, PAP[0]); c.r(43, 18, 48, 18, PAP[0])          # the deck: its red back, its paper side
    return c


def wing():
    """the wing chair, turned to the fire: plum plush, bald at the arms, the shape of one person in it. Looks right. Canvas 60 x 68, foot (30, 62)"""
    w, h, F = 60, 68, 62
    c = Cv(w, h)
    ys, xs = grid(w, h)
    P = ['#2e1420', '#521f36', '#7a3350', '#a04e6a', '#c67e90', '#dca8a8']
    for (x, y) in ((8, 8), (45, 6)):                                                                          # legs: the back one raked
        c.r(x, F - y, x + 4, F, OUT); c.r(x + 1, F - y, x + 3, F - 1, OAK[2]); c.r(x + 1, F - y, x + 1, F - 1, OAK[4])
    # what you see of the inside: the back's padding, buttoned, past the wing; the far arm
    k = poly(w, h, [(20, 4), (31, 5), (34, 10), (33, 36), (20, 36)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, P[3]); c.on(i & (ys < 8), P[4]); c.on(i & (xs > 31), P[2])
    for (x, y) in ((29, 13), (29, 21), (29, 29)):
        c.px(x, y, P[0]); c.px(x - 1, y - 1, P[5]); c.px(x + 1, y + 1, P[2])
    k = poly(w, h, [(30, 29), (47, 29), (51, 32), (51, 40), (30, 40)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, P[1]); c.on(i & (ys < 32), P[2])
    # the cushion, dented, its front end square to you
    k = poly(w, h, [(28, 37), (52, 37), (55, 40), (55, 48), (28, 48)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, P[3]); c.on(i & (ys < 40), P[4]); c.on(ell(w, h, 41, 39.5, 7, 1.1), P[3]); c.on(i & (ys > 45), P[2]); c.r(29, 43, 54, 43, P[4])
    # the seat's frame under it
    k = poly(w, h, [(8, 46), (54, 46), (54, 56), (8, 56)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, P[2]); c.on(i & (ys == 47), P[1]); c.on(i & (ys > 53), P[1]); c.on(i & (xs > 51), P[1])
    # the outside, one plain piece: the back's edge, the wing out of it, down in one line into the arm
    k = poly(w, h, [(5, 9), (8, 4), (14, 1), (22, 2), (26, 6), (27, 13), (25, 21), (26, 27), (31, 30), (43, 31), (47, 34), (47, 39), (43, 42), (42, 56), (7, 56), (4, 32)]); c.on(k, OUT); i = k & ~edge(k)
    c.on(i, P[2]); c.on(i & ~np.roll(np.roll(i, 1, 0), 1, 1), P[4]); c.on(i & (xs < 8), P[3]); c.on(i & (ys < 5), P[4])
    c.on(i & (xs - ys * .12 > 21.5) & (ys < 27) & (ys > 5), P[1])                                              # the wing turns in
    c.on(i & (ys > 30) & (ys < 34) & (xs > 26) & (xs < 44), P[4]); c.r(31, 32, 40, 32, P[5])                   # the arm's top, worn bald
    c.on(i & (ys > 50), P[1]); c.on(i & (xs > 39) & (ys > 42), P[1])
    # the arm's front end is its scroll
    disc(c, 44, 36, 4.2, 4.2, P[3]); c.on(ell(w, h, 44, 36, 2.8, 2.8) & ~ell(w, h, 44.4, 36.4, 1.6, 1.6), P[1]); c.px(44, 36, BRS[3]); c.r(42, 33, 44, 33, P[5])
    for x in range(9, 54, 4):
        c.px(x, 54, BRS[3])
    return c


def rocker():
    """Hob's mother's rocker: bent hickory, a splint seat, her quilt still over the back of it. Looks left, at the fire. Canvas 54 x 62, foot (27, 56)"""
    w, h, F = 54, 62, 56
    c = Cv(w, h)
    ys, xs = grid(w, h)
    H = ['#4a2f1c', '#75502e', '#a07444', '#c69a62', '#e4c490']
    # the far runner, the far legs
    r = np.hypot((xs - 26) / 1., (ys - 8) / 1.)
    k = (np.abs(r - 46) < 1.4) & (ys > 44)
    for d in (3,):
        e = np.zeros_like(k); e[:-d] = k[d:]; g = e.copy(); g[1:] |= e[:-1]; g[:-1] |= e[1:]; c.on(g, OUT); c.on(e, H[1])
    for (a, e) in (((14, 34), (13, 47)), ((36, 34), (39, 46))):
        bar(c, a, e, 2, H[1], H[2])
    # the seat, the near legs, the near runner
    k = poly(w, h, [(8, 32), (38, 31), (41, 36), (41, 39), (6, 39), (6, 36)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, H[3]); c.on(i & (ys > 36), H[1]); c.on(i & (ys <= 36) & ((xs // 3 + ys) % 2 == 0), H[2]); c.on(i & (ys == 33), H[4])
    for (a, e) in (((8, 39), (7, 51)), ((37, 39), (41, 50))):
        bar(c, a, e, 3, H[2], H[4], H[1])
    g = k = (np.abs(r - 46) < 1.6) & (ys > 45); g = np.zeros_like(k)
    for (u, v) in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        g |= np.roll(np.roll(k, u, 1), v, 0)
    c.on(g | k, OUT); c.on(k, H[3]); c.on(k & (r > 46.4), H[1])
    # the arm, the back posts going up and away
    bar(c, (9, 23), (8, 33), 2, H[2], H[4]); c.on(poly(w, h, [(4, 20), (36, 19), (37, 23), (5, 24)]), OUT); c.on(poly(w, h, [(5, 21), (36, 20), (36, 22), (6, 23)]), H[3]); c.r(6, 21, 32, 21, H[4])
    bar(c, (36, 38), (44, 3), 3, H[2], H[4], H[1])
    # the quilt over the back: nine-patch, a fringe
    k = poly(w, h, [(36, 5), (49, 3), (51, 7), (48, 33), (46, 36), (43, 35), (40, 37), (36, 35), (33, 36), (33, 30)]); c.on(k, OUT); i = k & ~edge(k)
    Q = ('#a3524a', '#dccdaa', '#5a7c92', '#c49c52', '#6c8a62', '#dccdaa')
    for n, y0 in enumerate(range(4, 37, 5)):
        for m in range(4):
            u = (xs - 33 + (ys // 9)) // 5
            c.on(i & (ys >= y0) & (ys < y0 + 5) & (u == m), Q[(n * 2 + m * 5) % 6])
    c.on(i & ~np.roll(i, 1, 0), PAP[3]); c.on(i & ~np.roll(i, -1, 1), M('#5a3a3a', '#b8443a', .3))
    for (x0, x1) in ((41, 38), (46, 43)):                                                                     # two folds where it hangs
        s = i & (np.abs(xs - (x0 + (x1 - x0) * (ys - 10) / 24.)) < .6) & (ys > 9)
        for q in np.unique(c.a[s][:, :3], axis=0):
            c.on(s & (c.a[..., :3] == q).all(-1), M('#%02x%02x%02x' % tuple(q), '#3a2430', .42))
        s = np.roll(s, -1, 1) & i
        for q in np.unique(c.a[s][:, :3], axis=0):
            c.on(s & (c.a[..., :3] == q).all(-1), M('#%02x%02x%02x' % tuple(q), '#fff4dc', .35))
    return c


def piano():
    """the piano: rosewood, two brass arms for candles, a hymn open that nobody's turned over, teeth gone the colour of old teeth. It has one key that sounds by itself in wet weather.
    Canvas 86 x 76, foot (43, 70)"""
    w, h, F = 86, 76, 70
    c = Cv(w, h)
    ys, xs = grid(w, h)
    R = ['#24100e', '#46201a', '#6c3426', '#904c36', '#b87054']
    for x in (6, 74):                                                                                        # the front legs, turned
        c.r(x, 50, x + 5, F, OUT); c.r(x + 1, 50, x + 4, F - 1, R[2]); c.r(x + 1, 50, x + 1, F - 1, R[4]); c.r(x - 1, 55, x + 6, 58, OUT); c.r(x, 56, x + 5, 57, R[3]); c.r(x - 1, F - 4, x + 6, F, OUT); c.r(x, F - 3, x + 5, F - 1, R[3])
    c.r(8, 48, 77, F - 3, OUT); c.r(9, 49, 76, F - 4, R[1]); c.r(14, 52, 71, F - 8, R[0]); c.r(15, 53, 71, F - 8, R[2]); c.r(15, 53, 71, 53, R[3]); c.r(38, F - 8, 41, F - 1, OUT); c.r(39, F - 4, 40, F - 2, BRS[3]); c.r(45, F - 8, 48, F - 1, OUT); c.r(46, F - 4, 47, F - 2, BRS[3])
    # the upright: a top, two fretted panels
    c.r(6, 9, 79, 44, OUT); c.r(7, 10, 78, 43, R[2]); c.r(7, 10, 7, 43, R[4]); c.r(78, 10, 78, 43, R[1])
    for x in (10, 56):
        c.r(x, 15, x + 19, 34, R[0]); c.r(x + 1, 16, x + 18, 33, '#7c5a34'); c.r(x + 1, 16, x + 18, 16, '#a07c4c')
        for y in range(16, 34):
            for u in range(x + 1, x + 19):
                if (u - x + y) % 6 in (0, 1) or (u - x - y) % 6 in (0, 1):
                    c.px(u, y, R[3])
    t = poly(w, h, [(7, 2), (78, 2), (83, 8), (83, 12), (2, 12), (2, 8)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, R[3]); c.on(i & (ys == 3), R[4]); c.on(i & (ys == 8), R[4]); c.on(i & (ys > 8), R[1]); c.r(48, 5, 66, 5, R[4])
    # the hymn on its rest
    c.r(31, 17, 54, 34, OUT); c.r(32, 18, 53, 33, PAP[3]); c.r(42, 18, 43, 33, PAP[1])
    for y in (21, 25, 29):
        c.r(34, y, 40, y, '#8a7c68'); c.r(45, y, 51, y, '#8a7c68'); c.px(35 + y % 4, y - 1, '#3a2c28'); c.px(39, y - 1, '#3a2c28'); c.px(47, y - 1, '#3a2c28'); c.px(50 - y % 3, y - 1, '#3a2c28')
    c.r(29, 34, 56, 36, OUT); c.r(30, 35, 55, 35, R[4])
    # the keys: a shelf that comes toward you
    t = poly(w, h, [(4, 37), (81, 37), (84, 46), (84, 51), (1, 51), (1, 46)]); c.on(t, OUT); c.r(2, 47, 83, 50, R[2]); c.r(2, 47, 83, 47, R[4]); c.r(2, 50, 83, 50, R[1])
    c.r(3, 38, 7, 46, R[3]); c.r(3, 38, 7, 38, R[4]); c.r(78, 38, 82, 46, R[2])
    c.r(8, 38, 77, 46, OUT); c.r(9, 40, 76, 45, '#e8d8a8'); c.r(9, 45, 76, 45, '#b8a070')
    for k, x in enumerate(range(9, 77, 3)):
        c.r(x + 2, 40, x + 2, 45, '#9c8658')
        if k % 7 not in (2, 6) and x < 73:
            c.r(x + 2, 39, x + 3, 43, '#1c1418')
    # the candle arms
    for x in (8, 74):
        c.r(x - 1, 21, x + 4, 23, OUT); c.r(x, 22, x + 3, 22, BRS[3]); c.r(x, 13, x + 3, 21, OUT); c.r(x + 1, 14, x + 2, 20, PAP[3]); c.px(x + 2, 17, PAP[1]); c.px(x + 1, 12, '#2a1c18')
    return c


def stool():
    """the piano's stool, wound up for somebody small. Canvas 30 x 34, foot (15, 29)"""
    w, h, F = 30, 34, 29
    c = Cv(w, h)
    for (a, e) in (((14, 18), (5, F - 1)), ((15, 18), (23, F - 1))):
        bar(c, a, e, 2, '#6c3426', '#b87054')
    c.r(12, 11, 17, F, OUT); c.r(13, 11, 13, F - 1, IRN[5]); c.r(14, 11, 16, F - 1, IRN[3]); c.r(13, 13, 16, 13, IRN[1]); c.r(13, 15, 16, 15, IRN[1]); c.r(13, 17, 16, 17, IRN[1]); c.r(12, 18, 17, F, OUT); c.r(13, 19, 13, F - 1, '#b87054'); c.r(14, 19, 16, F - 1, '#6c3426')
    c.on(ell(w, h, 14.5, 9, 11.4, 4.4), OUT); c.on(ell(w, h, 14.5, 6.4, 11.4, 4.4), OUT); c.on(ell(w, h, 14.5, 9, 10.4, 3.4), '#46201a'); c.on(ell(w, h, 14.5, 6.4, 10.4, 3.4), '#a03c3c'); c.on(ell(w, h, 13, 5.6, 7, 1.8), '#cc6a5c'); c.px(14, 7, BRS[3])
    return c


def trunk(crock=False):
    """the linen trunk: camphor wood, iron at its corners, a lid that breathes when it's opened; two blankets on it for whoever's cold. With the crock (chapter five): stoneware, a cloth
    tied over it and a stone on the cloth. Canvas 60 x 58, foot (30, 52)"""
    w, h, F = 60, 58, 52
    c = Cv(w, h)
    C_ = ['#4a2a1c', '#7c4a2c', '#ac703f', '#d0955a', '#ecbf86']
    c.r(3, 28, 56, F, OUT); c.r(4, 29, 55, F - 1, C_[2]); c.r(4, 29, 4, F - 1, C_[4]); c.r(55, 29, 55, F - 1, C_[1]); c.r(4, F - 2, 55, F - 1, C_[1]); c.r(4, 29, 55, 30, C_[0])
    for (x, y, n) in ((14, 36, 16), (36, 41, 13), (12, 45, 12), (28, 33, 9)):
        c.r(x, y, x + n, y, C_[1])
    t = poly(w, h, [(5, 17), (54, 17), (58, 26), (58, 31), (1, 31), (1, 26)]); c.on(t, OUT); i = t & ~edge(t); ys, xs = grid(w, h); c.on(i, C_[3]); c.on(i & (ys == 18), C_[4]); c.on(i & (ys == 26), C_[4]); c.on(i & (ys > 26), C_[1]); c.r(30, 22, 50, 22, C_[2])
    for x in (2, 50):                                                                                        # iron: corners, a hasp, a ring at the end
        c.r(x, F - 9, x + 7, F, OUT); c.r(x + 1, F - 8, x + 6, F - 1, IRN[3]); c.r(x + 1, F - 8, x + 1, F - 1, IRN[5]); c.px(x + 4, F - 5, IRN[5]); c.r(x, 26, x + 7, 32, OUT); c.r(x + 1, 27, x + 6, 31, IRN[3]); c.r(x + 1, 27, x + 6, 27, IRN[5])
    c.r(26, 28, 33, 39, OUT); c.r(27, 29, 32, 38, IRN[3]); c.r(27, 29, 27, 38, IRN[5]); c.r(29, 33, 30, 35, OUT)
    # the blankets, folded
    for (y, q) in ((17, ('#3f6a80', '#5c90a4', '#96c0c8')), (12, ('#a08a60', '#d8c698', '#f4e8c4'))):
        c.r(6, y, 28, y + 6, OUT); c.r(7, y + 1, 27, y + 5, q[1]); c.r(7, y + 1, 27, y + 1, q[2]); c.r(7, y + 5, 27, y + 5, q[0]); c.r(24, y + 1, 24, y + 5, '#b8443a'); c.r(7, y + 3, 9, y + 3, q[0])
    c.on(poly(w, h, [(8, 8), (27, 8), (28, 12), (6, 12)]), OUT); c.on(poly(w, h, [(9, 9), (26, 9), (27, 12), (7, 12)]), '#f4e8c4'); c.r(22, 9, 23, 12, '#b8443a'); c.r(10, 10, 17, 10, '#d8c698')          # the top of the pile
    if crock:
        k = ell(w, h, 43, 18, 8.4, 8.4) & (ys > 9) & (ys < 26); c.on(k, OUT); i = ell(w, h, 43, 18, 7.4, 7.4) & (ys > 10) & (ys < 25); c.on(i, '#a89878'); c.on(i & (xs < 40), '#dccfa8'); c.on(i & (xs > 47), '#7a6a50'); c.r(37, 18, 49, 18, '#5a6a8a')
        c.on(poly(w, h, [(36, 8), (50, 8), (52, 13), (34, 13)]), OUT); c.on(poly(w, h, [(37, 9), (49, 9), (51, 12), (35, 12)]), PAP[3]); c.r(36, 12, 50, 12, PAP[1]); c.on(ell(w, h, 43, 6, 5.4, 3.4), OUT); c.on(ell(w, h, 43, 6, 4.4, 2.4), STN[3]); c.r(40, 5, 43, 5, STN[5])
    return c


def plant():
    """an aspidistra in a brass pot on a turned stand. It has outlived two landlords. Canvas 52 x 82, foot (26, 77)"""
    w, h, F = 52, 82, 77
    c = Cv(w, h)
    ys, xs = grid(w, h)
    G = ['#1c3426', '#2f5a3a', '#4c8450', '#7cae68', '#a8cc88']
    bar(c, (28, 62), (37, F - 5), 2, WN[1], WN[2]); c.r(35, F - 6, 41, F - 3, OUT); c.r(36, F - 5, 40, F - 4, WN[2])                      # the leg behind, its foot
    c.r(23, 54, 29, F - 1, OUT); c.r(24, 54, 24, F - 2, WN[4]); c.r(25, 54, 28, F - 2, WN[2]); c.r(22, F - 4, 30, F - 1, OUT); c.r(23, F - 3, 29, F - 2, WN[3])
    bar(c, (24, 62), (14, F - 2), 2, WN[3], WN[4]); c.r(9, F - 2, 16, F + 1, OUT); c.r(10, F - 1, 15, F, WN[3]); c.r(10, F - 1, 14, F - 1, WN[4])          # and the one in front
    c.on(ell(w, h, 26, 54, 11.4, 3.4), OUT); c.on(ell(w, h, 26, 53.4, 10.4, 2.4), WN[3])
    k = poly(w, h, [(15, 38), (37, 38), (35, 53), (17, 53)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, BRS[2]); c.on(i & (xs < 20), BRS[3]); c.on(i & (xs > 32), BRS[1]); c.r(18, 42, 18, 50, '#fff0b8'); c.on(ell(w, h, 26, 37, 13.4, 3.6), OUT); c.on(ell(w, h, 26, 37, 12.4, 2.6), BRS[2]); c.on(ell(w, h, 26, 37, 12.4, 2.6) & (ys < 36), BRS[3]); c.on(ell(w, h, 26, 37.2, 10.4, 1.6), '#2e1c14'); c.r(20, 37, 23, 37, '#5a3a28'); c.r(30, 38, 32, 38, '#5a3a28')
    for (x0, x1, y1, wd, q) in ((22, 3, 22, 4, 1), (30, 49, 20, 4, 1), (24, 12, 6, 4, 2), (28, 41, 5, 4, 2), (25, 19, 1, 4, 3), (27, 31, 2, 4, 2), (23, 5, 34, 3, 2), (29, 48, 33, 3, 1)):          # leaves: long blades, each with its rib
        n = 40
        B = np.zeros((h, w), bool); rib = []
        for t in range(n + 1):
            u = t / n; x = x0 + (x1 - x0) * u ** 1.3; y = 37 + (y1 - 37) * (1 - (1 - u) ** 1.7) + (6 * max(0, u - .7) ** 1.0 if abs(x1 - 26) > 14 else 0); r = wd * np.sin(np.pi * min(1, u * .92 + .06)) ** .7
            B |= np.hypot(xs - x, (ys - y)) < max(.6, r); rib.append((int(round(x)), int(round(y))))
        g = B.copy(); g[1:] |= B[:-1]; g[:-1] |= B[1:]; g[:, 1:] |= B[:, :-1]; g[:, :-1] |= B[:, 1:]; g[37:] = False; B[37:] = False
        c.on(g, OUT); c.on(B, G[q]); c.on(B & ~np.roll(B, 1, 0), G[min(4, q + 1)])
        for (x, y) in rib[8:-4]:
            if y < 36:
                c.px(x, y, G[min(4, q + 1)])
    return c


def rug():
    """under the cards: a hooked rug, deep red, with the house's lantern worked in the middle of it by somebody's aunt. Canvas 150 x 76, foot (75, 70)"""
    w, h = 150, 76
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(3, 3, 146, 71, '#341a16'); c.r(4, 4, 145, 70, '#7c2e2a'); c.r(4, 4, 145, 7, '#c49a58'); c.r(4, 67, 145, 70, '#a07a42'); c.r(4, 4, 9, 70, '#c49a58'); c.r(140, 4, 145, 70, '#a07a42')
    c.r(10, 8, 139, 66, '#341a16'); c.r(11, 9, 138, 65, '#8a3530')
    for x in range(14, 138, 10):                                                                            # a border of tongues
        for (y, d) in ((10, 1), (64, -1)):
            for t in range(4):
                c.r(x + t, y + d * t, x + 7 - t, y + d * t, '#365468')
    c.on(rect(w, h, 11, 9, 138, 65) & ((xs * 3 + ys * 7) % 23 == 0), '#743029')
    k = ell(w, h, 75, 38, 36, 20); c.on(k, '#341a16'); c.on(ell(w, h, 75, 38, 34, 18.4), '#2f4c5e'); c.on(ell(w, h, 75, 38, 30, 15.6), '#c49a58'); c.on(ell(w, h, 75, 38, 28.4, 14.4), '#8a3530')
    c.r(67, 30, 82, 48, '#341a16'); c.r(69, 32, 80, 46, '#e8bc5c'); c.r(71, 34, 74, 44, '#f8e09c'); c.on(poly(w, h, [(75, 22), (85, 30), (65, 30)]), '#341a16'); c.on(poly(w, h, [(75, 25), (81, 29), (69, 29)]), '#c49a58')
    for x in range(5, 146, 3):
        c.r(x, 72, x, 74, '#c8b080'); c.r(x, 0, x, 2, '#c8b080')
    return c


# ---------------------------------------------------------------- the room
def win(c, q, night):
    """an inn's window: small leaded panes, most of them the old green glass with a knot in it, oak round it, a deep sill, a geranium"""
    x = K.px_(q)
    A = ('#121a2c', '#1c2844', '#2c3c60') if night else ('#7ca08c', '#a4c4a4', '#dce8c0')
    c.r(x - 24, 16, x + 24, 64, OUT); c.r(x - 23, 17, x + 23, 63, OAK[2]); c.r(x - 23, 17, x + 23, 17, OAK[4]); c.r(x - 23, 17, x - 23, 63, OAK[4]); c.r(x - 19, 21, x + 19, 60, OUT)
    for i in range(6):
        for j in range(5):
            a, b = x - 18 + i * 6 + (i > 2), 22 + j * 8 - j // 4
            c.r(a, b, a + 4, b + 5, A[1]); c.r(a, b, a + 1, b + 1, A[2]); c.r(a + 3, b + 4, a + 4, b + 5, A[0])
            if (i * 3 + j * 5) % 7 == 0:
                c.r(a + 1, b + 2, a + 3, b + 3, A[2]); c.px(a + 2, b + 3, A[0])
    c.r(x - 1, 21, x + 1, 60, OAK[1])
    c.r(x - 27, 63, x + 27, 69, OUT); c.r(x - 26, 64, x + 26, 66, OAK[4]); c.r(x - 26, 64, x + 26, 64, OAK[5]); c.r(x - 26, 67, x + 26, 68, OAK[2])


def pot(c, x, y, q):
    c.on(poly(c.w, c.h, [(x - 5, y - 8), (x + 5, y - 8), (x + 3, y), (x - 3, y)]), OUT); c.on(poly(c.w, c.h, [(x - 4, y - 7), (x + 4, y - 7), (x + 2, y - 1), (x - 2, y - 1)]), '#b0583a'); c.r(x - 4, y - 7, x - 3, y - 4, '#dc8860')
    for (u, v, r) in ((-4, -11, 3), (3, -12, 3.2), (0, -14, 3)):
        disc(c, x + u, y + v, r, r * .8, '#4c8450')
    for (u, v) in ((-5, -14), (1, -17), (5, -14)):
        c.r(x + u - 2, y + v - 1, x + u + 1, y + v + 2, OUT); c.r(x + u - 1, y + v, x + u, y + v + 1, q); c.px(x + u - 1, y + v, M(q, '#ffffff', .5))


def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h)
    K.planks(c, fl, FLR, seed=33, hs=(13, 11, 14, 12), long=(70, 150))
    K.wear(c, fl, [[(8.5, 10), (8.6, 6.5), (10.4, 4.2), (12.4, 3.9)], [(8.4, 6.6), (6.2, 3.6), (4.6, 2.6)]], '#b88c64', .16, 13)
    f = c.a[..., :3].astype(float)
    if not night:
        for q in WIN:
            for i in range(6):
                for j in range(4):
                    a, b = K.px_(q) - 18 + i * 6, 108 + j * 9
                    m = fl & (ys >= b) & (ys < b + 7) & (xs >= a + (ys - 100) * .78) & (xs < a + 5 + (ys - 100) * .78)
                    f[m] = f[m] * .72 + np.array([244, 232, 176]) * .28
    d = np.hypot((xs - K.px_(4)) / 74., (ys - 142) / 22.); a = np.clip(1 - d, 0, 1)[..., None] * (.5 if night else .3) * fl[..., None]
    f = f * (1 - a) + np.array([240, 132, 60]) * a
    c.a[..., :3] = np.clip(f, 0, 255).astype(np.uint8)
    K.wall(c, 0, WP, PLS, WN, 'plaster', 'panel')
    # oak in the plaster, where the house is held up
    for q in (.12, 5.95, 8.02, 11.3, 14.05, 16.55):
        x = K.px_(q)
        c.r(x - 4, 8, x + 4, 62, OUT); c.r(x - 3, 8, x + 3, 62, OAK[1]); c.r(x - 3, 8, x - 3, 62, OAK[3]); c.r(x + 3, 8, x + 3, 62, OAK[0]); c.r(x - 1, 22, x - 1, 41, OAK[0]); c.r(x + 1, 12, x + 1, 19, OAK[0]); c.r(x - 3, 8, x + 3, 13, OAK[0])
    for q in WIN:
        win(c, q, night)
    pot(c, K.px_(1.3) - 13, 65, '#d8483c'); pot(c, K.px_(7.2) + 12, 65, '#e08aa0')
    for (nm, x, y) in (('keyboard', K.px_(12.55) - 26, 17), ('wlantern', K.px_(5.95) - 2, 14), ('wlantern', K.px_(14.05) - 2, 14)):
        nm = nm + '_n' if night and nm + '_n' in WALLP else nm
        hang(c, WALLP[nm](), x, y, .7)
    # the back door: panelled walnut, a brass plate, a coat hook; the innkeepers live behind it
    x = K.px_(15.2)
    c.r(x - 20, 16, x + 20, 99, OUT); c.r(x - 19, 17, x + 19, 99, OAK[1]); c.r(x - 19, 17, x + 19, 17, OAK[3]); c.r(x - 19, 17, x - 19, 98, OAK[3]); c.r(x - 16, 21, x + 16, 99, OUT); c.r(x - 15, 22, x + 15, 97, WN[2]); c.r(x - 15, 22, x + 15, 22, WN[4]); c.r(x - 15, 22, x - 15, 97, WN[4]); c.r(x + 15, 23, x + 15, 97, WN[1])
    for (a, b) in ((27, 52), (58, 66), (72, 93)):
        for s in (-12, 2):
            c.r(x + s, a, x + s + 10, b, WN[0]); c.r(x + s + 1, a + 1, x + s + 10, b, WN[3]); c.r(x + s + 1, a + 1, x + s + 10, a + 1, WN[4])
    c.r(x + 9, 57, x + 14, 68, OUT); c.r(x + 10, 58, x + 13, 67, BRS[2]); c.r(x + 10, 58, x + 10, 67, BRS[3]); disc(c, x + 11.5, 61, 1.6, 1.6, '#fff0b8')
    c.r(x - 15, 98, x + 15, 99, '#c8843a' if night else '#17131a')
    K.frame(c, DOOR, [OUT, '#4a3a34', '#74604e', '#a08a6c'])
    return c


FEET = {'hearth': (56, 132), 'hearth_n': (56, 132), 'hearthrug': (46, 35), 'counter': (58, 66), 'counter_n': (58, 66), 'rack': (36, 82), 'kegs': (37, 60), 'clock': (19, 106), 'bent_E': (16, 47), 'bent_W': (16, 47), 'ladder_E': (16, 51),
        'ladder_W': (16, 51), 'ladder_N': (16, 51), 'bench': (54, 26), 'longtable': (70, 68), 'longtable_n': (70, 68), 'round': (33, 54), 'cards': (29, 46), 'wing': (30, 62), 'rocker': (27, 56), 'piano': (43, 70), 'stool': (15, 29),
        'trunk': (30, 52), 'trunk_crock': (30, 52), 'plant': (26, 77), 'rug': (75, 70)}
MAKE = {'hearth': hearth, 'hearth_n': lambda: hearth(2), 'hearthrug': hearthrug, 'counter': counter, 'counter_n': lambda: counter(True), 'rack': rack, 'kegs': kegs, 'clock': clock, 'bent_E': lambda: bent('E'), 'bent_W': lambda: bent('W'),
        'ladder_E': lambda: ladder('E'), 'ladder_W': lambda: ladder('W'), 'ladder_N': lambda: ladder('N'), 'bench': bench, 'longtable': longtable, 'longtable_n': lambda: longtable(True), 'round': round_, 'cards': cards, 'wing': wing,
        'rocker': rocker, 'piano': piano, 'stool': stool, 'trunk': trunk, 'trunk_crock': lambda: trunk(True), 'plant': plant, 'rug': rug}
WALLP = {'keyboard': keyboard, 'wlantern': wlantern, 'wlantern_n': lambda: wlantern(True)}
FLAT = ('hearthrug', 'rug')
DECO = ()
BOX = {'hearth': (-1.7, -.7, 1.7, .05), 'counter': (-1.78, -.6, 1.78, 0), 'rack': (-1.05, -.4, 1.05, 0), 'kegs': (-1.1, -.45, 1.1, 0), 'clock': (-.5, -.35, .5, 0), 'bent_E': (-.42, -.35, .42, 0), 'bent_W': (-.42, -.35, .42, 0),
       'ladder_E': (-.42, -.35, .42, 0), 'ladder_W': (-.42, -.35, .42, 0), 'ladder_N': (-.42, -.35, .42, 0), 'bench': (-1.65, -.32, 1.65, 0), 'longtable': (-2.12, -.62, 2.12, 0), 'round': (-.86, -.45, .86, 0), 'cards': (-.86, -.45, .86, 0),
       'wing': (-.72, -.42, .72, 0), 'rocker': (-.7, -.4, .7, 0), 'piano': (-1.3, -.55, 1.3, 0), 'stool': (-.32, -.25, .32, 0), 'trunk': (-.88, -.45, .88, 0), 'plant': (-.45, -.35, .45, 0)}
PLACE = [('hearth', 4.0, 1.0), ('clock', 8.6, .55), ('rack', 10.15, .62), ('kegs', 13.0, .95), ('counter', 12.45, 3.0), ('hearthrug', 3.9, 2.35), ('wing', 1.55, 2.75), ('rocker', 6.75, 2.45), ('round', 3.0, 5.0),
         ('bent_E', 1.62, 4.95), ('bent_W', 4.38, 4.95), ('bench', 5.4, 6.93), ('longtable', 5.4, 8.05), ('bench', 5.4, 8.75), ('trunk', 1.1, 7.5), ('rug', 11.7, 8.3), ('cards', 11.7, 7.2), ('ladder_E', 10.35, 7.15),
         ('ladder_W', 13.05, 7.15), ('ladder_N', 11.7, 7.95), ('piano', 15.45, 5.7), ('stool', 15.3, 6.4), ('plant', 16.15, 9.2)]
KEY, PIC, PRE, HER = 'home_harlow', 'room_inn', 'ln_', (8.7, 4.6)
SPOTS = {'the counter': (12.5, 3.9), 'Tess': (12.4, 2.0), 'by the round table': (3.0, 5.8), 'by the cards, old': (7.0, 6.2), 'left of the long table': (3.2, 8.8), 'right of it': (7.6, 9.0), 'the fire': (5.4, 2.9), 'the trunk': (1.1, 8.4),
         'Hob, his supper': (3.2, 5.8), 'you, his supper': (5.4, 6.0), 'the guest table, his supper': (6.0, 4.6), 'the letters': (10.15, 1.4), 'the back door': (15.2, .8), 'the piano': (14.6, 6.4), 'the cards': (12.6, 8.0)}
GLOW = [(4.0, 1.0, 22, 190, (255, 150, 76), .9), (6.3, -2.2, 0, 130, (255, 206, 124), .6), (14.4, -2.2, 0, 130, (255, 206, 124), .6), (13.6, 3.0, 48, 130, (255, 206, 130), .62), (5.3, 8.05, 48, 150, (255, 206, 130), .66), (8.5, 6.0, 0, 270, (226, 170, 120), .2)]
EXTRA = """as:{ln_trunk:'in_linentrunk',ln_hearth:'in_hearth'},folk:{browse:[[3,5.8],[7,6.2],[3.2,9.1],[7.7,9.1],[5.4,2.9]],spots:{tess:[12.4,2]}},
  when:[['ln_trunk','ln_trunk_crock',()=>typeof cp3Is==='function'&&cp3Is({step:['ch5_brew',2,4]})]]"""

K.roomy(MAKE, FEET, ('counter', 'counter_n', 'kegs', 'rocker', 'plant', 'hearthrug', 'rug'))
