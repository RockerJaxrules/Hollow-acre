"""church_f.py: Marrow Hollow Church from inside. A country church: limewash, oak and cold flags. The valley's lamps stand at the ends of the pews, and the east window is
the only bright thing in it that nobody has to light. One thing only it has: a kneeler hangs behind every seat, each stitched by whoever sits there, so you can read the
town off the backs of the pews: a pumpkin, a trout, a wrench, a crow.

1 art px = 1 game px, 32 px a pace. The room is 10 paces by 12; its picture is 344 x 496, the floor's top left corner at (12, 100). Light from the upper left. Every
shape is typed here.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import cabin_f as C

Cv, M, OUT, nz, grid, rect, ell, shades = C.Cv, C.M, C.OUT, C.nz, C.grid, C.rect, C.ell, C.shades
IRN, BRS, TIN, W, TIM = C.IRN, C.BRS, C.TIN, C.W, C.TIM
LIM = ['#8f8f94', '#aeada9', '#c6c3b7', '#d8d4c4', '#e8e4d2']                                 # limewash, put on over limewash
OAK = ['#2b1a14', '#46291a', '#643c24', '#84542f', '#a57142', '#c4935c']                       # oak, dark with two hundred years of hands
FLG = ['#34333c', '#4b4a53', '#5e5c65', '#6e6b73', '#7f7b81', '#939094']                       # the flags
CAR = ['#3d1219', '#5e1c22', '#7e2b2b', '#9a3f35', '#b9614a']                                 # the runner
LIN = ['#a7a196', '#cfc9ba', '#e9e4d4', '#fbf8ec']
RED, BLU, MUS, SGE, PLU, TEL = ['#6e2424', '#a23a30', '#cc6048'], ['#2c4258', '#466784', '#7396ae'], ['#8a5f1e', '#c08a30', '#e3b858'], ['#40543a', '#66804f', '#93a870'], ['#4a2c48', '#724868', '#9a7090'], ['#1f5550', '#35807a', '#69aca0']
STN = ['#4c4a50', '#6c6a6e', '#8b888a', '#a9a5a3', '#c6c2bb']
FLM = ('#fff6d0', '#ffd66c', '#f09a34')
X0, Y0, W_, H_ = 12, 100, 344, 496
WP, DP, DOOR, WIN = 10, 12, 5, (5,)


def px_(p):
    return X0 + int(round(p * 32))


# ---------------------------------------------------------------- the glass
GLS = {'r': ('#7c1f28', '#b8323a', '#e0645a'), 'b': ('#1f3a68', '#2f5c96', '#5f92c4'), 'g': ('#23523c', '#3a7c54', '#74ac78'), 'y': ('#a06818', '#dc9c30', '#f6d070'), 'p': ('#47265a', '#6c3f82', '#9c6eb0'), 'w': ('#8fa8b4', '#c2d6da', '#eef6f2')}


def arch(w, h, cx, top, bot, hw):
    """a pointed opening: straight to the spring of the arch, then two arcs that meet"""
    ys, xs = grid(w, h)
    sp = top + int(hw * 1.5)
    R = (hw * hw + (sp - top) ** 2) / (2. * hw)
    dx = np.abs(xs - cx)
    return (ys >= sp) & (ys <= bot) & (dx <= hw) | (ys < sp) & (ys >= top) & ((dx + R - hw) ** 2 + (sp - ys) ** 2 <= R * R)


def glass(c, m, cx, y0, night, seed=3, order='bgybrbgpb'):
    """lead in diamonds, and a colour in each"""
    ys, xs = grid(c.w, c.h)
    a, b = (xs - cx + (ys - y0)) , (xs - cx - (ys - y0))
    ia, ib = np.floor_divide(a, 10), np.floor_divide(b, 10)
    for i in range(int(ia.min()), int(ia.max()) + 1):
        for j in range(int(ib.min()), int(ib.max()) + 1):
            k = m & (ia == i) & (ib == j)
            if not k.any():
                continue
            t = GLS[order[(i * 2 + j * 3 + seed) % len(order)]]
            if night:
                t = [M(q, '#0c1022', .62) for q in t]
            c.on(k, t[1])
            c.on(k & (np.mod(a, 10) + np.mod(-b, 10) < 7), t[2])
            c.on(k & (np.mod(a, 10) + np.mod(-b, 10) > 14), t[0])
    c.on(m & ((np.mod(a, 10) == 0) | (np.mod(b, 10) == 0)), '#15131c')


def window(night=False, plain=False):
    """the east window: three lights and a rose over them. In the middle one a lantern, because of where we are. Canvas 80 x 86, foot (40, 82)"""
    w, h, cx = 80, 86, 40
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.on(arch(w, h, cx, 2, 80, 34), OUT)
    c.on(arch(w, h, cx, 3, 79, 33), STN[3])
    c.on(arch(w, h, cx, 3, 79, 33) & ~arch(w, h, cx + 1, 5, 80, 33), STN[4])
    c.on(arch(w, h, cx, 5, 79, 31) & ~arch(w, h, cx, 7, 79, 29), STN[2])
    c.on(arch(w, h, cx, 7, 78, 29), STN[1])
    for y in range(47, 78, 9):                                                                     # the courses of the stone frame
        c.r(cx - 33, y, cx - 30, y, STN[1])
        c.r(cx + 30, y, cx + 33, y, STN[1])
    o = arch(w, h, cx, 9, 77, 27)
    c.on(o, OUT)
    # the three lights
    for (x, t, s, od) in ((cx - 18, 36, 1, 'bgrbybrgb'), (cx + 18, 36, 5, 'brgbbygrb'), (cx, 30, 2, 'bbpbbgbpb')):
        k = arch(w, h, x, t, 76, 7)
        glass(c, k, x, 30, night, s, od)
        c.on(arch(w, h, x, t - 2, 77, 9) & ~k & o, STN[2])
        c.on(arch(w, h, x, t - 2, 77, 9) & ~k & o & (xs < x), STN[3])
    D = (lambda q: M(q, '#0c1022', .55)) if night else (lambda q: q)
    # the lantern in the middle light, and the hill it stands on
    c.grid(cx - 6, 43, """\
.....kk......
....k..k.....
....k..k.....
...kkkkkk....
..kbbbbbbk...
...kkkkkk....
...kyyyyk....
..yk.ww.ky...
..yk.ww.ky...
.yykwwwwkyy..
..ykwwwwky...
...kywwyk....
...kkkkkk....
..kbbbbbbk...
..kkkkkkkk...""".replace('.ww.', 'ywwy'), {'k': '#15131c', 'b': D('#c08a30'), 'y': D('#f6c84c'), 'w': '#fff8dc' if not night else '#8c8a78'})
    k = arch(w, h, cx, 30, 76, 7) & (ys > 66 + np.abs(xs - cx - 2) // 4)
    c.on(k, D('#3a7c54'))
    c.on(k & (ys == 67 + np.abs(xs - cx - 2) // 4), D('#74ac78'))
    c.on(k & (ys > 73), D('#23523c'))
    # the rose over them, and the two small eyes beside it
    for (x, y, r, od) in ((cx, 19, 7, 'ryrb'), (cx - 12, 28, 4, 'bg'), (cx + 12, 28, 4, 'gb')):
        c.on(ell(w, h, x, y, r + 1, r + 1), STN[3])
        c.on(ell(w, h, x, y, r, r), '#15131c')
        for i in range(8):
            q = (np.floor((np.arctan2(ys - y, xs - x) / np.pi * 4 + 8.5)) % 8 == i) & ell(w, h, x, y, r - 1, r - 1)
            c.on(q, D(GLS[od[i % len(od)]][1 if i % 2 else 2]))
        if r > 5:
            c.on(ell(w, h, x, y, 2, 2), '#15131c')
            c.on(ell(w, h, x, y, 1.3, 1.3), D('#f6d070'))
    # the one pane that isn't coloured any more
    if plain:
        k = np.zeros((h, w), bool)
        X, Y = cx + 18, 60
        k = (np.abs(xs - X) + np.abs(ys - Y) < 7) & arch(w, h, X, 36, 76, 7)
        c.on(k, '#dcecf0' if not night else '#2a3856')
        c.on(k & (xs + ys < X + Y - 1), '#ffffff' if not night else '#3c4c70')
    else:
        X, Y = cx + 18, 60
        k = (np.abs(xs - X) + np.abs(ys - Y) < 7) & arch(w, h, X, 36, 76, 7)
        c.on(k, D('#b8323a'))
        c.on(k & (xs + ys < X + Y - 1), D('#e0645a'))
    c.on((np.abs(xs - X) + np.abs(ys - Y) == 7) & arch(w, h, X, 36, 76, 7), '#15131c')
    # the sill
    c.box(cx - 36, 78, cx + 36, 83, STN[3])
    c.r(cx - 35, 79, cx + 35, 79, STN[4])
    c.r(cx - 35, 82, cx + 35, 82, STN[1])
    return c


# ---------------------------------------------------------------- the room itself
def shell(night=False):
    w, h = W_, H_
    c = Cv(w, h)
    ys, xs = grid(w, h)
    x1, y1 = w - 13, 483
    rng = np.random.default_rng(29)
    fl = rect(w, h, X0, Y0, x1, y1)
    # ---- the flags: no two of a size, worn hollow down the middle and along the front
    c.on(fl, FLG[1])
    y, row = Y0, 0
    while y <= y1:
        n = (17, 21, 15, 19, 22, 16, 20)[row % 7]
        x = X0 - int(rng.integers(0, 26))
        while x <= x1:
            L = int(rng.integers(24, 47))
            a, b, e, f = max(X0, x + 1), y, min(x1, x + L - 1), min(y1, y + n - 2)
            if e >= a:
                K = (FLG[3], M(FLG[2], FLG[3], .4), M(FLG[3], FLG[4], .45), M(FLG[3], '#80706a', .3), M(FLG[2], '#5a6470', .4))[int(rng.integers(0, 5))]
                c.r(a, b, e, f, K)
                c.r(a, b, e, b, M(K, FLG[5], .4))
                c.r(a, b, a, f, M(K, FLG[5], .28))
                c.r(a, f, e, f, M(K, FLG[1], .5))
                for (q, r_) in ((a, b), (e, b), (a, f), (e, f)):
                    c.px(q, r_, FLG[1])
                for _ in range(3):                                                               # the mason's marks
                    u, v = int(rng.integers(a, e + 1)), int(rng.integers(b + 1, f + 1))
                    c.r(u, v, min(e, u + int(rng.integers(1, 5))), v, M(K, FLG[int(rng.integers(1, 6))], .35))
                if rng.random() < .13:                                                            # a crack
                    u, v = a + (e - a) // 3, b
                    while v <= f:
                        c.px(min(e, u), v, FLG[1])
                        v += 1
                        u += int(rng.integers(0, 2))
            x += L
        y += n
        row += 1
    # ---- the step the altar stands on: two boards' width of oak, and its edge
    a, z, b = px_(3.0), px_(7.0) - 1, 100 + 62
    c.r(a, Y0, z, b, OAK[3])
    for i, yy in enumerate(range(Y0, b, 12)):
        c.r(a, yy + 11, z, yy + 11, OAK[1])
        c.r(a, yy, z, yy, OAK[4])
        for x in range(a + (i * 47) % 60, z, 71):
            c.r(x, yy, x, yy + 11, OAK[1])
        for k in range(7):
            u = a + (k * 29 + i * 13) % (z - a - 14)
            c.r(u, yy + 3 + (k * 5) % 7, u + 8, yy + 3 + (k * 5) % 7, M(OAK[2], OAK[3], .4))
    c.r(a, b, z, b, OAK[5])
    c.r(a, b + 1, z, b + 4, OAK[2])
    c.r(a, b + 5, z, b + 5, OUT)
    c.r(a - 1, Y0, a - 1, b + 5, OUT)
    c.r(z + 1, Y0, z + 1, b + 5, OUT)
    # ---- the runner, from the door to the step, and up it
    for (yy, zz) in ((132, b), (b + 1, b + 4), (b + 6, y1)):
        dk = zz == b + 4
        c.r(150, yy, 193, zz, CAR[1] if dk else CAR[2])
        for (x, k) in ((150, 0), (151, 0), (153, 5), (154, 5), (189, 5), (190, 5), (192, 0), (193, 0)):
            c.r(x, yy, x, zz, (CAR[0] if k == 0 else M(BRS[1], CAR[1], .35 if not dk else .65)))
        if not dk:
            for yq in range(yy, zz + 1):
                for x in range(157, 188):
                    k = (abs(((x - 172) + 40) % 16 - 8) + abs((yq % 20) - 10))                     # a figure in the weave, all but trodden out
                    q = np.exp(-((x - 172 + 2 * np.sin(yq / 21.)) / 8.) ** 2)
                    col = CAR[2]
                    if k in (7, 8):
                        col = CAR[1]
                    elif k < 2:
                        col = CAR[3]
                    if q > .55 and (x * 7 + yq * 3) % 5 != 0:
                        col = M(col, CAR[3], .7)
                    if q > .82 and (x * 3 + yq * 5) % 7 < 3:
                        col = M(CAR[3], CAR[4], .5)
                    if col != CAR[2]:
                        c.px(x, yq, col)
    c.box(176, 371, 186, 380, CAR[1], CAR[0])                                                          # Ida's darn, in the wrong red
    for i in range(4):
        c.r(178, 373 + i * 2, 184, 373 + i * 2, RED[1])
    c.r(149, 132, 149, y1, FLG[0], fl)
    c.r(194, 132, 194, y1, FLG[0], fl)
    # ---- the sun through the east window lies on the flags in its colours
    if not night:
        G_ = [np.array([int(q[j:j + 2], 16) for j in (1, 3, 5)], float) for q in ('#ff8a72', '#7ab0ff', '#ffe08a', '#8fd8a0', '#7ab0ff', '#ffb070', '#b494ec')]
        f = c.a[..., :3].astype(float)

        def lay(k, u, v, st):
            """k: where it falls; u, v: across and along the pane it came through"""
            s, t = np.floor_divide(u + v, 9), np.floor_divide(u - v, 9)
            for i, q in enumerate(G_):
                p = k & (np.mod(s * 2 + t * 3, 7) == i)
                c.a[p, :3] = np.clip(f[p] * (1 - st * .8) + q * st, 0, 255).astype(np.uint8)
        # the east window's three lights, thrown to the right of the aisle
        v = ys - 176
        for a in (0, 15, 30):
            u = xs - (201 + a) - v * .55
            lay((v >= 0) & (v < 40) & (np.abs(u - 6) <= 6) & (v > 12 - np.sqrt(np.clip(144 - (u - 6) ** 2 * 4, 0, 200)) - 3) & fl, u, v, .42)
        # and the windows of the south wall, one to a row, falling in from the left
        for zz in (4.75, 6.55, 8.35, 10.3):
            v = xs - X0
            for a in (0, 10):
                u = ys - (Y0 + zz * 32 - 26 + a) - v * .5
                lay((v >= 0) & (v < 62 - a) & (u >= 0) & (u < 8) & (np.mod(v, 21) > 0) & fl, u, v, .36)
    # ---- the back wall: limewash over old boards
    c.r(X0, 8, x1, 66, LIM[3])
    for i, yy in enumerate(range(8, 67, 9)):
        c.r(X0, yy, x1, yy, M(LIM[2], LIM[3], .25))
        c.r(X0, yy + 1, x1, yy + 1, M(LIM[3], LIM[4], .6))
    for i in range(46):
        a, b = X0 + (i * 83) % 316, 11 + (i * 37) % 54
        c.r(a, b, a + 3 + (i * 7) % 11, b, M(LIM[3], LIM[2 if i % 3 else 4], .5))
    c.on(rect(w, h, X0, 8, x1, 15), M(LIM[2], LIM[1], .55))
    c.on(rect(w, h, X0, 16, x1, 18), LIM[2])
    # the damp, coming through by the vestry
    for (x, y, r, s) in ((314, 62, 17, 14), (322, 50, 10, 17), (304, 67, 10, 6)):
        c.on(ell(w, h, x, y, r, s) & rect(w, h, X0, 8, x1, 66), M(LIM[2], '#8a8a72', .45))
    for (x, y, r, s) in ((316, 64, 12, 9), (324, 52, 6, 11)):
        c.on(ell(w, h, x, y, r, s) & rect(w, h, X0, 8, x1, 66), M(LIM[1], '#7d8066', .5))
    # ---- the frame of it: four oak posts, and a brace from each to the beam
    for x in (px_(.35), px_(3.38), px_(6.62), px_(9.66)):
        c.r(x - 4, 8, x + 4, 99, OUT)
        c.r(x - 3, 8, x + 3, 99, OAK[2])
        c.r(x - 3, 8, x - 2, 99, OAK[4])
        c.r(x + 2, 8, x + 3, 99, OAK[1])
        for yy in range(14 + x % 7, 99, 23):
            c.r(x, yy, x, yy + 12, OAK[1])
        for s in (-1, 1):
            for t in range(22):
                xx, yy = x + s * (4 + t), 8 + int(round(22 * (1 - np.sqrt(max(0, 1 - ((21 - t) / 22.) ** 2)))))
                yy = 8 + int(round(20 * (1 - (t / 21.)) ** 1.7))
                if X0 <= xx <= x1:
                    c.r(xx, yy, xx, yy + 5, OAK[2])
                    c.px(xx, yy, OAK[3 if s > 0 else 4])
                    c.px(xx, yy + 6, OUT)
                    c.r(xx, yy + 7, xx, yy + 8, M(LIM[2], LIM[0], .4))
        for yy in (30, 95):
            c.px(x - 1, yy, OAK[5])
            c.px(x + 1, yy, OAK[0])
    # ---- oak to the height of a chair back
    pn = rect(w, h, X0, 67, x1, 98)
    for x in (px_(.35), px_(3.38), px_(6.62), px_(9.66)):
        pn &= ~rect(w, h, x - 4, 67, x + 4, 98)
    c.on(pn, OAK[2])
    for x in range(X0 + 9, x1, 17):
        k = rect(w, h, x - 6, 74, x + 6, 91) & pn
        c.on(k, OAK[1])
        c.on(rect(w, h, x - 5, 75, x + 6, 91) & pn, M(OAK[2], OAK[3], .35))
        c.on(rect(w, h, x + 6, 75, x + 6, 91) & pn | rect(w, h, x - 5, 91, x + 6, 91) & pn, OAK[3])
        c.on(rect(w, h, x - 2, 78, x + 3, 88) & pn, M(OAK[2], OAK[3], .7))
    c.on(rect(w, h, X0, 67, x1, 67) & pn, OUT)
    c.on(rect(w, h, X0, 68, x1, 68) & pn, OAK[5])
    c.on(rect(w, h, X0, 69, x1, 70) & pn, OAK[3])
    c.on(rect(w, h, X0, 71, x1, 71) & pn, OAK[0])
    c.on(rect(w, h, X0, 94, x1, 98) & pn, OAK[1])
    c.on(rect(w, h, X0, 94, x1, 94) & pn, OAK[3])
    c.r(X0, 99, x1, 99, OUT)
    # ---- the hymns for Sunday
    x = px_(7.3)
    c.box(x - 13, 21, x + 12, 58, OAK[3])
    c.r(x - 12, 22, x + 11, 22, OAK[5])
    c.r(x - 12, 22, x - 12, 57, OAK[4])
    c.on(ell(w, h, x - .5, 21, 7, 5) & (ys < 21), OAK[3])
    c.r(x - 2, 17, x + 1, 17, OAK[5])
    N = {'1': '.k.\nkk.\n.k.\n.k.\nkkk', '2': 'kk.\n..k\n.k.\nk..\nkkk', '3': 'kk.\n..k\n.k.\n..k\nkk.', '4': 'k.k\nk.k\nkkk\n..k\n..k', '6': '.kk\nk..\nkk.\nk.k\n.k.', '7': 'kkk\n..k\n.k.\n.k.\n.k.', '8': '.k.\nk.k\n.k.\nk.k\n.k.', '9': '.k.\nk.k\n.kk\n..k\nkk.'}
    for i, s in enumerate(('141', '38', '297')):
        y = 25 + i * 10
        c.r(x - 10, y + 8, x + 9, y + 8, OAK[1])
        for j, d in enumerate(s):
            u = x - 10 + j * 7
            c.r(u, y, u + 5, y + 7, LIN[2])
            c.r(u, y, u + 5, y, LIN[3])
            c.grid(u + 1, y + 1, N[d], {'k': '#2a2430'})
    # ---- the vestry door: old, small, and shut
    a, z = px_(8.83) - 15, px_(8.83) + 14
    ax = (a + z) / 2.
    top = 24
    c.on(arch(w, h, ax, top - 5, 99, 18.5), OUT)
    c.on(arch(w, h, ax, top - 4, 99, 17.5), STN[3])
    c.on(arch(w, h, ax, top - 4, 99, 17.5) & (xs < ax - 6), STN[4])
    for y in range(40, 99, 11):
        c.r(a - 3, y, a, y, STN[1])
        c.r(z, y + 4, z + 3, y + 4, STN[1])
    dr = arch(w, h, ax, top, 98, 13.5)
    c.on(arch(w, h, ax, top - 1, 99, 14.5), OUT)
    c.on(dr, OAK[2])
    for i, x in enumerate(range(a + 1, z, 7)):
        c.on(dr & (xs == x), OAK[0])
        c.on(dr & (xs == x + 1), OAK[3])
        for y in range(34 + (i * 13) % 17, 96, 19):
            c.on(dr & rect(w, h, x + 4, y, x + 4, y + 9), OAK[1])
    for y in (43, 80):                                                                              # strap hinges
        c.on(dr & rect(w, h, a + 1, y, a + 21, y + 3), IRN[1])
        c.on(dr & rect(w, h, a + 1, y, a + 21, y), IRN[3])
        for x in (a + 4, a + 11, a + 18):
            c.px(x, y + 1, IRN[4])
        c.on(dr & (rect(w, h, a + 21, y - 2, a + 22, y - 1) | rect(w, h, a + 21, y + 4, a + 22, y + 5)), IRN[1])
    c.box(z - 9, 58, z - 3, 68, IRN[2])                                                              # the lock, and how often it's been used
    c.r(z - 8, 59, z - 4, 59, IRN[4])
    c.r(z - 6, 62, z - 6, 65, OUT)
    c.r(z - 7, 62, z - 5, 63, OUT)
    c.on(ell(w, h, z - 6, 73, 3, 3) & ~ell(w, h, z - 6, 73, 1.4, 1.4), BRS[2])
    c.px(z - 7, 71, BRS[4 if len(BRS) > 4 else 3])
    c.r(a, 98, z, 99, '#e0a04c' if False else OUT)
    # ---- a banner the Mothers made, between the organ and the window
    # (the organ's pipes stand before the wall on the left)
    # ---- the beam, the side walls and the wall nearest us
    T_ = TIM
    c.r(0, 0, w - 1, 7, T_[2])
    c.r(0, 0, w - 1, 1, T_[1])
    c.r(0, 6, w - 1, 6, T_[4])
    c.r(0, 7, w - 1, 7, OUT)
    for x in range(9, w, 41):
        c.r(x, 3, min(w - 1, x + 17), 3, T_[1])
    for (a, z, q) in ((0, 11, 11), (w - 12, w - 1, w - 12)):
        c.r(a, 0, z, h - 1, T_[1])
        c.r(a + 3, 3, a + 8, h - 1, T_[2])
        c.r(a + 3, 3, a + 3, h - 1, T_[3])
        c.r(q, 7, q, h - 1, OUT)
        for y in range(23, h, 53):
            c.r(a + 5, y, a + 5, min(h - 1, y + 21), T_[1])
    c.r(0, 484, w - 1, h - 1, T_[1])
    c.r(0, 484, w - 1, 484, OUT)
    c.r(0, 485, w - 1, 487, T_[3])
    c.r(0, 485, w - 1, 485, T_[4])
    d = px_(DOOR)
    c.r(d - 30, 484, d + 29, h - 1, OUT)
    c.r(d - 29, 484, d + 28, h - 1, STN[2])
    c.r(d - 29, 484, d + 28, 486, STN[4])
    c.on(ell(w, h, d, 485, 20, 2.4) & rect(w, h, d - 29, 484, d + 28, 488), '#dcd6cc')
    c.r(d - 29, 491, d + 28, h - 1, STN[1])
    return c


# ---------------------------------------------------------------- what stands in it
def flame(c, x, y):
    c.grid(x - 1, y - 5, ".a.\n.a.\nbab\nbab\ncbc", {'a': FLM[0], 'b': FLM[1], 'c': FLM[2]})


def altar(lit=False):
    """the altar in its harvest cloth. A brass cross, two candles, the big book open at the place, and flowers from whoever's turn it is. Canvas 88 x 66, foot (44, 60)"""
    w, h, F = 88, 66, 60
    c = Cv(w, h)
    # the table
    c.box(4, 26, 83, 32, LIN[2])
    c.r(5, 27, 82, 27, LIN[3])
    c.r(5, 28, 82, 30, LIN[2])
    c.box(6, 33, 81, F - 1, SGE[0])
    c.r(7, 34, 80, F - 3, SGE[1])
    for x in range(7, 81, 9):                                                                      # the frontal hangs in folds
        c.r(x, 34, x, F - 3, SGE[0])
        c.r(x + 2, 34, x + 3, F - 3, M(SGE[1], SGE[2], .45))
    c.r(7, F - 5, 80, F - 5, MUS[1])
    for x in range(7, 81, 2):
        c.r(x, F - 4, x, F - 2, MUS[2 if x % 4 else 1])
    # white linen over it, with a worked edge
    for x in range(5, 83):
        d = 38 + (0, 1, 2, 2, 1, 0)[(x - 5) % 6]
        c.r(x, 32, x, d, LIN[2 if x % 13 > 1 else 1])
        c.px(x, d, LIN[1])
        c.px(x, d + 1, OUT)
        if (x - 5) % 6 in (2, 3):
            c.px(x, d - 2, SGE[2])
    c.r(5, 32, 82, 32, LIN[1])
    # a sheaf, in gold thread, on the front
    c.grid(35, 41, """\
.y..y.Y.y..y..y.
y.Yy.y.Yy.y.Yy.y
.y.yY.y.y.Yy.y..
..yy.yYyYy.yy...
...yYyyYyyYy....
.....yYyYy......
....rrrrrrr.....
.....yYyYy......
....yYyyyYy.....
...yY.yYy.yY....
..yy..yY...yy...""", {'y': MUS[2], 'Y': '#f7dc96', 'r': RED[1]})
    for x in (18, 68):
        c.grid(x - 3, 43, "..y..\n..y..\nyyyyy\n..y..\n..y..\n..y..\n..y..", {'y': MUS[2]})
    # the cross
    c.box(42, 2, 46, 25, BRS[2])
    c.box(36, 7, 52, 11, BRS[2])
    c.r(43, 3, 43, 24, BRS[3])
    c.r(37, 8, 51, 8, BRS[3])
    c.r(43, 8, 45, 10, BRS[2])
    c.r(45, 12, 45, 24, BRS[1])
    c.box(38, 23, 50, 27, BRS[1])
    c.r(39, 24, 49, 24, BRS[3])
    # candles
    for x in (26, 61):
        c.box(x - 2, 11, x + 2, 23, LIN[3])
        c.r(x + 1, 12, x + 1, 22, LIN[1])
        c.box(x - 4, 23, x + 4, 27, BRS[2])
        c.r(x - 3, 24, x + 3, 24, BRS[3])
        c.px(x, 10, OUT)
        if lit:
            flame(c, x, 10)
    # the book, on its cushion
    c.box(66, 22, 81, 28, RED[1])
    c.grid(65, 15, """\
.kkkkkk.kkkkkk..
kwwwwwwkwwwwwwk.
kwllllwkwllllwk.
kwwwwwwkwwwwwwk.
kwlllwwkwllllwk.
kwwwwwwkwwwwwwk.
kbbbbbbkbbbbbbk.
.kkkkkkkkkkkkk..""", {'k': OUT, 'w': LIN[3], 'l': LIN[0], 'b': OAK[2]})
    c.r(75, 22, 76, 28, RED[2])
    # chrysanthemums in a jam jar
    c.grid(7, 7, """\
.....yy..rr....
....yYYyrRRr...
..oo.yyyrRRr...
.oOOoyYYyrrpp..
.oOOo.yygpPPPp.
..oogg.gg.pPPp.
.yy..ggg.ggpp..
yYYyg.gGg......
yYYy.gGg.ggg...
.yyggggGgg.....
...kkkkkkk.....
...kwbbbwk.....
...kwbgbbk.....
...kwbgbbk.....
...kwbbgbk.....
...kkbbbkk.....
....kkkkk......""", {'y': MUS[1], 'Y': MUS[2], 'r': RED[1], 'R': RED[2], 'o': '#c06a24', 'O': '#ea9a44', 'p': PLU[1], 'P': PLU[2], 'g': SGE[1], 'G': SGE[0], 'k': OUT, 'w': '#e2f0f0', 'b': '#9cb8c0'})
    W.ring_out(c)
    return c


def rail(k=0):
    """half the rail, and the long cushion you kneel on. Canvas 56 x 40, foot (28, 34)"""
    w, h, F = 52, 40, 34
    c = Cv(w, h)
    for x in (4, 44):                                                                              # posts
        c.box(x, 6, x + 4, F - 3, OAK[3])
        c.r(x + 1, 7, x + 1, F - 4, OAK[5])
        c.box(x - 1, 3, x + 5, 7, OAK[4])
        c.r(x, 4, x + 4, 4, OAK[5])
    for x in range(11, 43, 6):                                                                      # turned balusters
        c.r(x, 12, x + 3, F - 4, OUT)
        c.r(x + 1, 12, x + 2, F - 4, OAK[3])
        c.r(x, 17, x + 3, 21, OUT)
        c.r(x, 18, x + 3, 20, OAK[3])
        c.r(x + 1, 12, x + 1, F - 4, OAK[5])
    c.box(2, 8, 50, 12, OAK[3])
    c.r(3, 9, 49, 9, OAK[5])
    c.r(3, 11, 49, 11, OAK[2])
    c.box(3, 26, 49, F, CAR[2])
    c.r(4, 27, 48, 28, CAR[4])
    c.r(4, 29, 48, 29, CAR[3])
    c.r(4, F - 1, 48, F - 1, CAR[1])
    for i, x in enumerate(range(9, 47, 9)):                                                         # stitched: leaves, then berries, then leaves
        if (i + k) % 2:
            c.grid(x - 2, 29, "g.g\n.g.\ng.g", {'g': SGE[2]})
        else:
            c.grid(x - 2, 29, ".y.\nyYy\n.y.", {'y': MUS[1], 'Y': MUS[2]})
    b = Cv(56, h)
    b.a[:, 2:54] = c.a
    W.ring_out(b)
    return b


def stand(lit=False):
    """a tall iron candle stand, five to a branch. Canvas 38 x 78, foot (19, 73)"""
    w, h, F = 34, 76, 71
    c = Cv(w, h)
    c.r(16, 26, 18, F - 3, IRN[1])
    c.r(16, 26, 16, F - 3, IRN[4])
    for y in (38, 52):
        c.box(14, y, 20, y + 3, IRN[2])
        c.r(15, y + 1, 19, y + 1, IRN[4])
    c.grid(6, F - 5, "..........k...........\n......kkkkkkkkk.......\n...kkkk...k...kkkk....\n.kkk......k......kkk..\n.kk.......k.......kk..".replace('..........k...........', '.........kkk..........'), {'k': IRN[1]})
    for i, (x, y) in enumerate(((4, 24), (10, 20), (17, 16), (24, 20), (30, 24))):
        c.r(x, y + 3, x, 31 - abs(i - 2) * 1, IRN[1])
    c.r(4, 29, 30, 30, IRN[1])
    c.r(5, 29, 29, 29, IRN[3])
    c.r(8, 32, 26, 32, IRN[1])
    for (x, y, n) in ((4, 24, 7), (10, 20, 9), (17, 16, 8), (24, 20, 6), (30, 24, 8)):
        c.box(x - 3, y, x + 2, y + 3, IRN[2])
        c.r(x - 2, y + 1, x + 1, y + 1, IRN[4])
        c.r(x - 2, y - n, x + 1, y, OUT)
        c.r(x - 1, y - n, x, y - 1, LIN[3])
        c.r(x, y - n, x, y - 1, LIN[1])
        c.px(x - 1, y - n + 3, LIN[2])
        if lit:
            flame(c, x, y - n)
        else:
            c.px(x, y - n - 1, OUT)
    b = Cv(38, 78)
    b.a[2:78, 2:36] = c.a
    W.ring_out(b)
    return b


def organ():
    """Ida's organ: eleven pipes that sound, four that never have, two rows of keys and a hymn left open. Canvas 88 x 104, foot (44, 98)"""
    w, h, F = 88, 104, 98
    c = Cv(w, h)
    # the case
    c.box(8, 30, 79, 64, OAK[1])
    # pipes, tallest at the sides and in the middle
    L = (4, 9, 14, 18, 14, 8, 3, 8, 14, 18, 14, 9, 4)
    for i, t in enumerate(L):
        x = 10 + i * 5 + (1 if i > 6 else 0) + (1 if i > 5 else 0)
        c.r(x, t + 2, x + 4, 48, OUT)
        c.r(x + 1, t + 3, x + 3, 47, ('#8d8a86', '#a89c80')[i % 2])
        c.r(x + 1, t + 3, x + 1, 47, ('#dcd8cc', '#ecdcae')[i % 2])
        c.r(x + 3, t + 3, x + 3, 47, ('#5c5a60', '#76684c')[i % 2])
        c.r(x, t + 1, x + 4, t + 2, OUT)
        c.r(x + 1, t + 2, x + 3, t + 2, '#efe8d0')
        c.r(x + 1, 41, x + 3, 43, OUT)                                                            # the mouths
        c.r(x + 1, 44, x + 3, 44, '#efe8d0')
    # posts with carved tops, and a rail across the pipes
    for x in (4, 78):
        c.box(x, 12, x + 5, F, OAK[3])
        c.r(x + 1, 13, x + 1, F - 1, OAK[5])
        c.r(x + 4, 13, x + 4, F - 1, OAK[2])
        c.on(ell(w, h, x + 2.5, 8, 4, 4), OUT)
        c.on(ell(w, h, x + 2.5, 8, 3, 3), OAK[3])
        c.on(ell(w, h, x + 1.8, 7.2, 1.4, 1.4), OAK[5])
    c.box(9, 30, 78, 34, OAK[3])
    c.r(10, 31, 77, 31, OAK[5])
    for x in range(13, 76, 8):
        c.grid(x, 32, "yy", {'y': MUS[1]})
    # the desk
    c.box(9, 47, 78, 60, OAK[2])
    c.r(10, 48, 77, 48, OAK[4])
    for j in range(2):                                                                            # stops, one of them pulled
        for i in range(4):
            for s in (13, 62):
                x, y = s + i * 4, 51 + j * 4
                c.r(x, y, x + 1, y + 1, LIN[2])
                c.px(x, y, LIN[3])
    c.box(33, 42, 54, 57, LIN[2])                                                                   # the hymn
    c.r(43, 43, 44, 56, LIN[0])
    for y in (45, 49, 53):
        c.r(35, y, 41, y, IRN[2])
        c.r(46, y, 52, y, IRN[2])
        for x in (36, 39, 47, 50):
            c.px(x + (y % 3), y - 1, OUT)
    c.box(6, 60, 81, 66, OAK[3])                                                                     # the keys
    c.r(8, 61, 79, 63, LIN[3])
    c.r(8, 64, 79, 65, LIN[1])
    for x in range(8, 80, 3):
        c.r(x, 61, x, 65, LIN[0])
    for x in range(10, 80, 21):
        for d in (0, 3, 9, 12, 15):
            if x + d < 79:
                c.r(x + d, 61, x + d + 1, 63, OUT)
    # the front below, with its fretwork and its cloth
    c.box(9, 67, 78, F, OAK[2])
    c.r(10, 68, 77, 68, OAK[1])
    for x in (13, 46):
        c.box(x, 71, x + 28, 88, RED[0])
        for i in range(x + 1, x + 28, 4):
            c.r(i, 72, i + 1, 87, RED[1])
        for i in range(x + 4, x + 28, 7):                                                         # a fret of quatrefoils
            for y in (75, 82):
                c.grid(i - 3, y - 2, "ooOoo\no...o\nO...O\no...o\nooOoo", {'o': OAK[2], 'O': OAK[4]})
        c.r(x + 1, 71, x + 27, 71, OAK[4])
    for x in (34, 48):                                                                              # the pedals
        c.box(x, 90, x + 8, F, IRN[2])
        c.r(x + 1, 91, x + 7, 91, IRN[4])
        c.r(x + 1, 94, x + 7, 94, IRN[1])
    c.r(5, F - 1, 32, F - 1, OAK[1])
    W.ring_out(c)
    return c


def bench():
    """the organ bench, with the cushion she stitched so she could reach. Canvas 48 x 30, foot (24, 25)"""
    w, h, F = 48, 30, 25
    c = Cv(w, h)
    for x in (6, 38):
        C._post(c, x, 13, F, OAK, 4)
    c.r(10, 19, 38, 20, OAK[1])
    c.box(3, 9, 44, 14, OAK[3])
    c.r(4, 10, 43, 10, OAK[5])
    c.box(9, 5, 38, 11, TEL[1])
    c.r(10, 6, 37, 7, TEL[2])
    c.r(10, 10, 37, 10, TEL[0])
    for x in range(14, 36, 7):
        c.grid(x - 1, 7, ".y.\nyoy\n.y.", {'y': LIN[3], 'o': MUS[1]})
    W.ring_out(c)
    return c


def pulpit():
    """the pulpit, six-sided, with a red cloth over its edge and a glass of water nobody's drunk. Canvas 56 x 76, foot (28, 70)"""
    w, h, F = 56, 76, 70
    c = Cv(w, h)
    # the foot
    c.box(17, 58, 38, F, OAK[2])
    c.r(18, 59, 22, F - 1, OAK[3])
    c.r(34, 59, 37, F - 1, OAK[1])
    c.box(12, F - 5, 43, F, OAK[3])
    c.r(13, F - 4, 42, F - 4, OAK[5])
    # the tub: three sides to be seen
    for y in range(28, 60):
        t = max(0, (y - 50) / 10.)
        q = int(round(22 - 6 * t * t))
        c.r(28 - q, y, 27 + q, y, OAK[3])
        c.r(28 - q, y, 28 - q, y, OUT)
        c.r(27 + q, y, 27 + q, y, OUT)
        c.r(29 - q, y, 28 - q + 9, y, OAK[4])
        c.r(27 + q - 9, y, 26 + q, y, OAK[2])
    c.r(12, 60, 43, 60, OUT)
    for (a, z, K, H) in ((8, 14, OAK[3], OAK[5]), (18, 37, OAK[2], OAK[4]), (41, 47, OAK[1], OAK[3])):
        c.box(a, 34, z, 51, K, OAK[1])
        c.r(a + 1, 50, z - 1, 50, H)
        c.r(z - 1, 35, z - 1, 50, H)
    c.r(16, 30, 16, 57, OAK[1])
    c.r(39, 30, 39, 57, OAK[1])
    c.grid(24, 36, """\
...yy...
...yy...
.yyyyyy.
.yyyyyy.
...yy...
...yy...
...yy...
...yy...
...yy...
..yyyy..""", {'y': MUS[1]})
    c.r(27, 36, 27, 45, MUS[2])
    # the edge, and the cloth
    c.box(3, 24, 52, 30, OAK[4])
    c.r(4, 25, 51, 25, OAK[5])
    c.r(4, 29, 51, 29, OAK[2])
    c.box(15, 19, 40, 31, CAR[2])
    c.r(16, 20, 39, 21, CAR[4])
    c.r(16, 29, 39, 29, MUS[1])
    for x in range(16, 40, 2):
        c.r(x, 30, x, 32, MUS[2 if x % 4 else 1])
    # the book, tilted to him: we see its back
    c.box(18, 9, 37, 21, '#4a2a2c')
    c.r(19, 10, 36, 10, '#7a4a44')
    c.r(27, 10, 28, 20, '#2e181c')
    c.r(17, 8, 27, 8, LIN[2])
    c.r(28, 8, 38, 8, LIN[1])
    c.r(33, 21, 33, 27, MUS[2])
    c.grid(43, 14, ".kkkk.\nkw..wk\nkwbbwk\nkwbbwk\nkwbbwk\nkwbbwk\nkkkkkk".replace('..', 'aa'), {'k': OUT, 'w': '#eef6f2', 'b': '#a8c4cc', 'a': '#d4e4e4'})
    W.ring_out(c)
    return c


# what's stitched on the kneelers: 11 x 9 each
KN = {
 'pumpkin': ('b', ".....g.....\n....gg.....\n..oOooOo...\n.oOooOooo..\n.oOooOooo..\n.oOooOooo..\n..oooooo...", {'o': '#d8762c', 'O': '#f4a858', 'g': SGE[1]}),
 'trout': ('t', "...........\n..ssss...s.\n.sSSSSs.ss.\nskSsSsSsss.\n.sSSSSs.ss.\n..ssss...s.\n...........", {'s': '#b8c4c0', 'S': '#eef2e6', 'k': OUT}),
 'wrench': ('r', ".w.w.......\n.www.......\n..www......\n....www....\n......www..\n.......www.\n.......w.w.", {'w': '#e8e8e0'}),
 'crow': ('y', "...........\n..kkk......\nykkkkk.....\n..kkkkkkk..\n...kkkkkkk.\n....kkk..k.\n....y.y....", {'k': '#221c28', 'y': '#5e3a14'}),
 'lamp': ('b', "....kk.....\n...k..k....\n...kkkk....\n...kyyk....\n..ykYYky...\n...kyyk....\n...kkkk....", {'k': '#1c1a24', 'y': '#f2b83c', 'Y': '#fff4c4'}),
 'bread': ('g', "...........\n...hhhh....\n..hbhbhb...\n.hbbhbbhb..\n.bbbbbbbb..\n..aaaaaa...\n...........", {'h': '#f4d49c', 'b': '#d49a4c', 'a': '#94602c'}),
 'hen': ('r', "..r........\n.www....w..\nyww..ww.ww.\n..wwwwwww..\n..wwwaaww..\n...wwwww...\n....y.y....", {'w': '#f6f0e0', 'a': '#c8b898', 'r': '#f08060', 'y': '#f2b83c'}),
 'sheaf': ('p', "..y.y.y....\n.yYyYyYy...\n..yYyYy....\n...rrr.....\n...yYy.....\n..yYyYy....\n.yy.y.yy...", {'y': '#e0ac40', 'Y': '#fae09c', 'r': '#d8543c'}),
 'horse': ('g', "..n........\n.nnnn......\nnnnnnn.....\n.n.nnnnnn..\n...nnnnn.n.\n...n.n.nn..\n...n.n.n...", {'n': '#7a4826'}),
 'heart': ('b', "..rr.rr....\n.rRrrrrr...\n.rRrrrrr...\n..rrrrr....\n...rrr.....\n....r......\n...........", {'r': '#d0463c', 'R': '#f49c84'}),
 'bell': ('p', "....y......\n...yYy.....\n..yYyyy....\n..yYyyy....\n..yYyyy....\n.yYyyyyy...\n....a......", {'y': '#e0ac40', 'Y': '#fae09c', 'a': '#8a5f1e'}),
 'tree': ('y', "....g......\n...gGg.....\n..gGggg....\n...gGg.....\n..gGgggg...\n.gGgggggg..\n....n......", {'g': '#3c5c38', 'G': '#74985c', 'n': '#6a3e20'}),
}
GRD = {'b': BLU, 't': TEL, 'r': RED, 'y': MUS, 'g': SGE, 'p': PLU}


def kneeler(c, x, y, n):
    k, g, m = KN[n]
    K = GRD[k]
    c.r(x + 3, y - 3, x + 3, y, OUT)                                                              # its loop, over a brass hook
    c.r(x + 13, y - 3, x + 13, y, OUT)
    c.px(x + 3, y - 4, BRS[3])
    c.px(x + 13, y - 4, BRS[3])
    c.box(x, y, x + 16, y + 11, K[1])
    c.r(x + 1, y + 1, x + 15, y + 1, K[2])
    c.r(x + 1, y + 1, x + 1, y + 10, K[2])
    c.r(x + 1, y + 10, x + 15, y + 10, K[0])
    c.grid(x + 3, y + 2, g, m)


def pew(kind=0):
    """a pew from behind: the way everybody in this town knows it. Hymn books on the ledge; the kneelers hang under. The third row's is stained where the roof lets in.
    Canvas 110 x 56, foot (55, 50)"""
    w, h, F = 110, 56, 50
    c = Cv(w, h)
    # the seat's far edge, over the back
    c.box(8, 26, 101, F - 2, OAK[2])
    for i, x in enumerate((11, 41, 71)):                                                            # three panels
        c.box(x, 32, x + 27, F - 4, OAK[1], OAK[0])
        c.r(x + 1, 33, x + 26, F - 5, M(OAK[1], OAK[2], .55))
        c.r(x + 1, F - 5, x + 26, F - 5, OAK[3])
        c.r(x + 26, 33, x + 26, F - 5, OAK[3])
    c.box(6, 21, 103, 26, OAK[4])                                                                     # the top rail, rubbed pale
    c.r(7, 22, 102, 22, OAK[5])
    c.r(7, 25, 102, 25, OAK[3])
    for (a, z) in ((18, 33), (47, 66), (80, 95)):
        c.r(a, 23, z, 23, '#d8b07c')
    c.box(8, 28, 101, 31, OAK[3])                                                                      # the ledge
    c.r(9, 29, 100, 29, OAK[5])
    c.r(9, F - 3, 100, F - 2, OAK[3])
    c.r(8, F - 1, 101, F - 1, OUT)
    bk = ((RED[1], 13), (RED[1], 21), (BLU[1], 34), (SGE[1], 63), (RED[1], 71), (RED[1], 88)), ((RED[1], 14), (BLU[1], 23), (RED[1], 52), (RED[1], 60), (PLU[1], 81), (RED[1], 90)), \
         ((SGE[1], 12), (RED[1], 42), (RED[1], 50), (BLU[1], 78), (RED[1], 87)), ((RED[1], 19), (RED[1], 27), (RED[1], 55), (BLU[1], 64), (RED[1], 91))
    for (k, x) in bk[kind]:
        c.box(x, 24, x + 7, 29, k)
        c.r(x + 1, 25, x + 6, 25, M(k, '#ffffff', .3))
        c.r(x + 1, 28, x + 6, 28, LIN[2])
    for i, n in enumerate((('pumpkin', 'hen', 'trout'), ('wrench', 'heart', 'horse'), ('bell', 'crow', 'bread'), ('lamp', 'sheaf', 'tree'))[kind]):
        kneeler(c, (16, 46, 77)[i], 34, n)
    if kind == 2:                                                                                   # the rain's own place
        for (x, y, r, s) in ((39, 22, 12, 3), (33, 31, 6, 3)):
            k = ell(w, h, x, y, r, s) & c.m
            f = c.a[..., :3].astype(float)
            c.a[k, :3] = (f[k] * .74).astype(np.uint8)
    # the ends: a trefoil on each, no two carved by the same hand
    for x in (3, 100):
        c.box(x, 21, x + 6, F, OAK[3])
        c.r(x + 1, 22, x + 1, F - 1, OAK[5])
        c.r(x + 5, 22, x + 5, F - 1, OAK[2])
        c.r(x + 3, 32, x + 3, 43, OAK[1])
        c.grid(x - 1, 12, """\
...kkk...
..kohbk..
..kobbk..
.kkkbkkk.
kohbbbhbk
kobbbbbak
kkkbbbkkk
..kobbk..
..kobak..
.kkkkkkk.""", {'k': OUT, 'o': OAK[5], 'h': OAK[4], 'b': OAK[3], 'a': OAK[1]})
    W.ring_out(c)
    return c


def lantern(lit=False, flip=True):
    """one of the valley's lamps, on an iron crook at the end of a pew. Canvas 22 x 74, foot (9, 70)"""
    w, h, F = 22, 74, 70
    c = Cv(w, h)
    c.r(8, 8, 10, F, OUT)
    c.r(9, 8, 9, F - 1, IRN[3])
    c.r(5, F - 1, 13, F, IRN[1])
    c.r(6, F - 1, 12, F - 1, IRN[3])
    c.grid(8, 3, ".kkkkk...\nkk...kk..\nk.....k..\n......k..\n......k..\n.....kk..", {'k': IRN[1]})
    c.grid(8, 9, """\
....kkk....
...kbbbk...
..khbbbak..
.kkkkkkkkk.
.kgGgggagk.
.kgGyyyagk.
.kgGyYyagk.
.kgGyYyagk.
.kgggwggak.
.kkkkkkkkk.
..khbbbak..
...kkkkk...""".replace('g', 'v'), {'k': OUT, 'b': BRS[2], 'h': BRS[3], 'a': BRS[1] if not lit else FLM[2], 'v': FLM[1] if lit else '#8fa6a8', 'G': FLM[0] if lit else '#d4e2de', 'y': FLM[1] if lit else '#8fa6a8', 'Y': '#ffffff' if lit else '#a8babA', 'w': LIN[3]})
    if flip:
        c.a = c.a[:, ::-1].copy()
    W.ring_out(c)
    return c


def harvest():
    """what's been brought in for the harvest: a stook of corn, pumpkins, apples in a trug, a loaf shaped like a sheaf. Canvas 62 x 60, foot (31, 54)"""
    w, h, F = 62, 60, 54
    c = Cv(w, h)
    # the stook
    for i, (x, t, s) in enumerate(((10, 8, 5), (14, 4, 3), (18, 2, 1), (22, 3, -1), (26, 5, -3), (30, 9, -5), (12, 12, 3), (28, 13, -3), (20, 9, 0))):
        for y in range(t, F - 3):
            q = (y - t) / float(F - 3 - t)
            xx = int(round(x + s * np.sin(q * np.pi) * 1.0))
            c.r(xx - 1, y, xx + 1, y, OUT)
        for y in range(t + 1, F - 3):
            q = (y - t) / float(F - 3 - t)
            xx = int(round(x + s * np.sin(q * np.pi) * 1.0))
            c.px(xx, y, ('#c9a24c', '#e2c06a', '#a87c34')[(i + y // 9) % 3])
        for y in range(t, t + 9, 2):                                                             # the ear
            c.r(x - 1, y, x + 1, y, '#e8c874')
            c.px(x, y + 1, '#b88a3c')
    c.r(12, 30, 28, 33, OUT)
    c.r(12, 31, 28, 32, RED[1])
    c.r(12, 31, 28, 31, RED[2])
    c.grid(17, 33, "k..k\nr.kr\nr..r\nk..r", {'k': OUT, 'r': RED[1]})
    # pumpkins
    def pumpkin(cx, cy, rx, ry):
        c.on(ell(w, h, cx, cy, rx + 1, ry + 1), OUT)
        ys, xs = grid(w, h)
        k = ell(w, h, cx, cy, rx, ry)
        c.on(k, '#d8762c')
        c.on(ell(w, h, cx - rx * .35, cy - ry * .3, rx * .55, ry * .55), '#f09a48')
        c.on(k & ~ell(w, h, cx - 1.5, cy - 1.5, rx, ry), '#a8501c')
        for q in (-.5, 0, .5):
            u = np.abs((xs - cx) - q * rx * 1.15 * np.sqrt(np.clip(1 - ((ys - cy) / ry) ** 2, 0, 1)))
            c.on(k & (u < .55), '#a8501c')
        c.r(int(cx) - 1, int(cy - ry) - 4, int(cx) + 1, int(cy - ry) + 1, OUT)
        c.r(int(cx), int(cy - ry) - 3, int(cx), int(cy - ry), SGE[1])
    pumpkin(39, 40, 10, 8)
    pumpkin(14, 47, 8, 6)
    # the trug of apples
    c.grid(26, 38, """\
.....rr.rr.gg......
...rrRrrRrgGgrr....
..rRrrrrrggggRrr...
.kkkkkkkkkkkkkkkk..
.kohohohohohohohk..
.khohohohohohohok..
.kohohohohohohohk..
..khohohohohohok...
..kkkkkkkkkkkkkk...""".replace('\\n.....rr', '\\n.....rr'), {'r': RED[1], 'R': RED[2], 'g': SGE[1], 'G': SGE[2], 'k': OUT, 'o': OAK[3], 'h': OAK[5]})
    c.r(27, 47, 41, 47, OUT)
    pumpkin(50, 47, 7, 5.6)
    W.ring_out(c)
    return c


def font():
    """the font, older than the church round it, with its oak lid on. Canvas 44 x 56, foot (22, 50)"""
    w, h, F = 44, 56, 50
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.box(9, F - 5, 34, F, STN[2])
    c.r(10, F - 4, 33, F - 4, STN[4])
    c.box(12, F - 9, 31, F - 5, STN[3])
    c.box(15, 28, 28, F - 9, STN[2])
    c.r(16, 28, 18, F - 10, STN[4])
    c.r(26, 28, 27, F - 10, STN[1])
    for y in range(20, 32):
        q = int(round(17 - max(0, y - 25) ** 2 * .16))
        c.r(22 - q, y, 21 + q, y, STN[3])
        c.px(22 - q, y, OUT)
        c.px(21 + q, y, OUT)
        c.r(23 - q, y, 23 - q + 7, y, STN[4])
        c.r(21 + q - 8, y, 20 + q, y, STN[2])
    for x in (9, 18, 27):                                                                          # leaves cut in it
        c.grid(x, 21, "..s..\n.sls.\nslsls\n.sls.\n..s..", {'s': STN[1], 'l': STN[4]})
    c.r(5, 19, 38, 19, OUT)
    c.box(4, 14, 39, 19, OAK[3])
    c.r(5, 15, 38, 15, OAK[5])
    c.r(5, 18, 38, 18, OAK[1])
    c.on(ell(w, h, 21.5, 13, 15, 6) & (ys < 14), OUT)
    c.on(ell(w, h, 21.5, 13, 14, 5) & (ys < 14), OAK[3])
    c.on(ell(w, h, 17, 12, 8, 3) & (ys < 14), OAK[4])
    c.on(ell(w, h, 21.5, 5, 3.4, 3.4), OUT)
    c.on(ell(w, h, 21.5, 5, 2.4, 2.4), BRS[2])
    c.r(20, 4, 21, 4, BRS[3])
    W.ring_out(c)
    return c


def table():
    """by the door: hymn books, the plate, the visitors' book with a pencil on a string. Canvas 66 x 54, foot (33, 48)"""
    w, h, F = 66, 54, 48
    c = Cv(w, h)
    for x in (6, 56):
        C._post(c, x, 26, F, OAK, 4)
    c.r(10, 40, 56, 42, OUT)
    c.r(10, 41, 56, 41, OAK[2])
    c.box(3, 18, 62, 27, OAK[4])
    c.r(4, 19, 61, 19, OAK[5])
    for y in (22, 24):
        c.r(12, y, 40, y, OAK[3])
    c.box(4, 27, 61, 33, OAK[2])
    c.r(5, 28, 60, 28, OAK[3])
    c.r(30, 30, 34, 31, BRS[2])
    for i, k in enumerate((RED, RED, BLU, RED)):                                                    # books, in a pile and a half
        c.box(7 + (i % 2), 16 - i * 4, 21 + (i % 2), 20 - i * 4, k[1])
        c.r(8 + (i % 2), 17 - i * 4, 20 + (i % 2), 17 - i * 4, k[2])
        c.r(18 + (i % 2), 18 - i * 4, 20 + (i % 2), 19 - i * 4, LIN[2])
    c.grid(24, 13, """\
.kkkkkkkk.kkkkkkkk.
kwwwwwwwwkwwwwwwwwk
kwlllllwwkwllllwwwk
kwwwwwwwwkwwwwwwwwk
kwllllwwwkwlllllwwk
kwwwwwwwwkwwwwwwwwk
kbbbbbbbbkbbbbbbbbk
.kkkkkkkkkkkkkkkkk.""", {'k': OUT, 'w': LIN[3], 'l': BLU[2], 'b': OAK[2]})
    c.r(43, 22, 48, 22, MUS[2])
    c.on(ell(w, h, 53, 21, 7, 3.4), OUT)                                                             # the plate: a button, two coins
    c.on(ell(w, h, 53, 20.6, 6, 2.6), BRS[2])
    c.on(ell(w, h, 53, 20.8, 4, 1.6), BRS[1])
    c.px(51, 20, LIN[3])
    c.r(54, 21, 55, 21, MUS[2])
    c.box(46, 5, 60, 16, LIN[2])                                                                     # and a card: come in
    c.r(48, 8, 58, 8, RED[1])
    c.r(48, 10, 57, 10, IRN[2])
    c.r(48, 12, 55, 12, IRN[2])
    W.ring_out(c)
    return c


FEET = {'window': (40, 82), 'window_n': (40, 82), 'window_plain': (40, 82), 'window_plain_n': (40, 82), 'altar': (44, 60), 'altar_n': (44, 60), 'rail': (28, 34), 'rail2': (28, 34), 'stand': (19, 73), 'stand_n': (19, 73), 'organ': (44, 98), 'bench': (24, 25),
        'pulpit': (28, 70), 'pew': (55, 50), 'pew2': (55, 50), 'pew3': (55, 50), 'pew4': (55, 50), 'lantern': (12, 70), 'lantern_n': (12, 70), 'lantern2': (9, 70), 'lantern2_n': (9, 70), 'harvest': (31, 54), 'font': (22, 50), 'table': (33, 48)}
MAKE = {'window': window, 'window_n': lambda: window(True), 'window_plain': lambda: window(False, True), 'window_plain_n': lambda: window(True, True), 'altar': altar, 'altar_n': lambda: altar(True), 'rail': rail, 'rail2': lambda: rail(1),
        'stand': stand, 'stand_n': lambda: stand(True), 'organ': organ, 'bench': bench, 'pulpit': pulpit, 'pew': pew, 'pew2': lambda: pew(1), 'pew3': lambda: pew(2), 'pew4': lambda: pew(3), 'lantern': lantern, 'lantern_n': lambda: lantern(True), 'lantern2': lambda: lantern(False, False), 'lantern2_n': lambda: lantern(True, False),
        'harvest': harvest, 'font': font, 'table': table}
FLAT = ()
DECO = ('window', 'window_plain')                                                      # (the game draws no night picture of a flat thing)
_P = (-1.55, -.42, 1.55, 0)
BOX = {'altar': (-1.2, -.6, 1.2, 0), 'rail': (-.7, -.26, .7, 0), 'rail2': (-.7, -.26, .7, 0), 'stand': (-.3, -.25, .3, 0), 'organ': (-1.24, -.6, 1.24, 0), 'bench': (-.6, -.26, .6, 0), 'pulpit': (-.7, -.45, .7, 0), 'pew': _P, 'pew2': _P, 'pew3': _P, 'pew4': _P,
       'lantern': (-.1, -.12, .1, 0), 'lantern2': (-.1, -.12, .1, 0), 'harvest': (-.8, -.4, .8, 0), 'font': (-.5, -.4, .5, 0), 'table': (-.9, -.5, .9, 0)}
PLACE = [('window', 5, -.5), ('altar', 5, 1.2), ('rail', 3.72, 1.92), ('rail2', 6.28, 1.92), ('stand', 3.36, .95), ('stand', 6.64, .95), ('organ', 1.62, .72), ('bench', 1.62, 1.74), ('pulpit', 7.75, 1.75), ('harvest', 2.6, 2.75),
         ('pew', 2.6, 4.3), ('pew2', 7.4, 4.3), ('pew3', 2.6, 6.1), ('pew4', 7.4, 6.1), ('pew2', 2.6, 7.9), ('pew3', 7.4, 7.9), ('pew4', 2.6, 9.7), ('pew', 7.4, 9.7),
         ('lantern', 4.3, 4.46), ('lantern2', 5.7, 4.46), ('lantern', 4.3, 8.06), ('lantern2', 5.7, 8.06), ('table', 1.35, 11.35), ('font', 8.75, 11.3)]
KEY, PIC, PRE, HER = 'church', 'room_church', 'church_', (5, 6.4)
WAKE = {'hale': (5, 2.3), 'you': (5.95, 2.85), 'ida': (1.62, 1.12), 'agnes': (3.4, 4.0), 'silas': (2.6, 5.8), 'mae': (6.6, 4.0), 'pip': (7.5, 4.0), 'otto': (8.4, 5.8), 'june': (1.7, 7.6), 'everett': (7.4, 7.6)}
SPOTS = {'before the altar': (5, 2.3), 'beside Hale': (5.9, 2.7), 'Ida, chapter 11': (6, 2.45), 'the vestry': (8.85, .7), 'the organ': (1.62, 1.12), 'the harvest': (2.6, 3.2), 'the pulpit': (8.85, 1.9), 'the aisle': (5, 5.7), 'the font': (8.75, 11.65),
         "the visitors' book": (1.35, 11.68), 'first pew left': (2.6, 3.5), 'first pew right': (7.4, 3.5), 'third pew left': (2.6, 7.1), 'third pew right': (7.4, 7.1), 'last pew': (7.4, 8.9), 'side aisle': (.6, 5.7), 'side aisle right': (9.4, 7)}
GLOW = [(3.36, .95, 58, 170, (255, 190, 104), .62), (6.64, .95, 58, 170, (255, 190, 104), .62), (5, 1.2, 40, 120, (255, 206, 130), .4)] + [(x, z, 50, 130, (255, 194, 110), .55) for x in (4.0, 6.0) for z in (4.46, 8.06)]
