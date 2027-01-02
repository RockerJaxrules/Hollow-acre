"""store_f.py: Coyle's General Store from inside. Caitlyn keeps it, her two boys sweep it, and everybody in the valley owes it money. It's the fullest room there is:
green shelves to the ceiling, a counter with a till that sticks, a stove two old men have sat at since before the war, and by the door a corkboard so thick with
old paper that the pins have to be long ones. One thing only she has: at the end of the shelf behind the counter, a man's photograph and a paper sunflower.

1 art px = 1 game px, 32 px a pace. The room is 18 paces by 11; its picture is 600 x 464, the floor's top left corner at (12, 100). Light from the upper left,
through the windows. Every shape is typed here.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import cabin_f as C
import rest_f as R

Cv, M, OUT, poly, nz, grid, rect, ell, shades = C.Cv, C.M, C.OUT, C.poly, C.nz, C.grid, C.rect, C.ell, C.shades
IRN, BRS, TIN, PIN, W, Y = C.IRN, C.BRS, C.TIN, C.PIN, C.W, C.Y
HNY = ['#7c5532', '#a67a47', '#c29860', '#d6b179', '#e8cb98']                                 # the walls: pine boards, varnished every ten years
OXR = ['#3a1b1e', '#552826', '#6f3830', '#894e40', '#ab7258']                                 # and red below, where the crates knock them
GRN = ['#142c27', '#204438', '#2d5c4a', '#437862', '#6fa286']                                 # everything Coyle's ever built is this green
FLR = ['#352a27', '#4f4038', '#6b584b', '#7e6a5b', '#94806d', '#ab9781']                       # oiled boards, gone grey with boots
OKB = ['#3b2519', '#5b3a26', '#7d5434', '#a07245', '#c0935d', '#dcb67e']                       # the counter's top, the crates, the barrels
CRM = ['#a89470', '#cdbb94', '#e2d3b0', '#f3e9cf']
SKN = '#1d1613'                                                                            # the dark at the back of a shelf
SKY, TIM, PAPR = C.SKY, C.TIM, ['#c9b88f', '#e4d8b6', '#f4ecd4']
RED, BLU, MUS, SGE, PLU, TEL = ['#6e2424', '#a23a30', '#cc6048'], ['#2c4258', '#466784', '#7396ae'], ['#8a5f1e', '#c08a30', '#e3b858'], ['#40543a', '#66804f', '#93a870'], ['#4a2c48', '#724868', '#9a7090'], ['#1f5550', '#35807a', '#69aca0']
X0, Y0, W_, H_ = 12, 100, 600, 464
WP, DP, DOOR, WIN = 18, 11, 9, (6.8, 10.7)
ROWS = (13, 12, 14, 12, 13, 14, 12, 13, 12, 14, 13, 12, 14, 13, 12, 13, 14, 12, 13, 14, 12, 13, 12, 14, 13, 12, 13, 14)


def px_(p):
    return X0 + int(round(p * 32))


# ---------------------------------------------------------------- the room itself
def lamp(c, x, y, night):
    """a lamp on a bracket with a tin plate behind it. x, y: the foot of its bowl"""
    c.on(ell(c.w, c.h, x, y - 9, 9, 11), OUT)
    c.on(ell(c.w, c.h, x, y - 9, 8, 10), '#ffe7a8' if night else TIN[1])
    c.on(ell(c.w, c.h, x - 1, y - 10, 5, 7), '#fff6d8' if night else TIN[2])
    c.r(x - 1, y + 1, x + 1, y + 7, IRN[1])
    c.r(x - 5, y + 6, x + 5, y + 7, IRN[2])
    c.box(x - 4, y - 4, x + 4, y + 1, BRS[2])
    c.r(x - 3, y - 3, x - 2, y - 1, BRS[3])
    c.r(x + 3, y - 3, x + 3, y, BRS[1])
    c.r(x - 2, y - 14, x + 2, y - 5, '#ffd873' if night else '#cfdcd8')
    c.r(x - 2, y - 14, x - 2, y - 5, '#ffeebc' if night else '#eef4f0')
    c.r(x + 2, y - 14, x + 2, y - 5, '#f0a840' if night else '#9fb2b0')
    if night:
        c.r(x, y - 11, x, y - 6, '#fffbe6')


def shell(night=False):
    w, h = W_, H_
    c = Cv(w, h)
    ys, xs = grid(w, h)
    x1, y1 = w - 13, 451
    rng = np.random.default_rng(81)
    fl = rect(w, h, X0, Y0, x1, y1)
    # ---- the floor
    c.on(fl, FLR[3])
    walk = np.full((h, w), 99.)
    for L in (((9, 11), (9, 7.6), (9.6, 5.2), (13.2, 4.4), (15, 4.4)), ((9, 7.6), (9.2, 1.6)), ((9, 10), (11, 10), (12, 9.8)), ((9.2, 2.2), (5.5, 2.3), (2.4, 2.6)), ((13, 2), (15.6, 2.0), (16.9, .4))):
        for (a, b), (e, f) in zip(L, L[1:]):
            ax, ay, bx, by = X0 + a * 32, Y0 + b * 32, X0 + e * 32, Y0 + f * 32
            u = np.clip(((xs - ax) * (bx - ax) + (ys - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            walk = np.minimum(walk, np.hypot(xs - ax - u * (bx - ax), (ys - ay - u * (by - ay)) * 1.1))
    wr = np.clip(1 - walk / 19, 0, 1)
    y = Y0
    for i, n in enumerate(ROWS):
        x = X0 - int(rng.integers(0, 70))
        while x <= x1:
            L = int(rng.integers(74, 140))
            k = rect(w, h, max(X0, x), y, min(x1, x + L - 1), min(y1, y + n - 1))
            c.on(k, (FLR[3], M(FLR[2], FLR[3], .5), M(FLR[3], FLR[4], .25), M(FLR[2], FLR[3], .8))[int(rng.integers(0, 4))])
            c.on(k & (ys == y), M(FLR[3], FLR[4], .5))
            for _ in range(3):
                a, b = x + int(rng.integers(5, L - 18)), y + int(rng.integers(3, n - 2))
                c.r(max(X0, a), b, min(x1, a + int(rng.integers(6, 22))), b, M(FLR[2], FLR[3], .4), fl)
            if X0 < x <= x1:
                c.r(x, y, x, min(y1, y + n - 1), FLR[1], fl)
                for b in (y + 3, y + n - 4):
                    c.px(x - 3, b, FLR[1], fl)
                    c.px(x + 3, b, FLR[1], fl)
            x += L
        for yy in range(y + 1, min(y1 + 1, y + n - 1)):
            s = int(rng.integers(0, 9))
            for a in range(X0 - s, x1 + 1, 9):
                m = wr[yy, min(w - 1, max(0, a + 4))]
                if m > .2 and rng.random() < m * 1.2:
                    c.r(max(X0, a), yy, min(x1, a + int(rng.integers(5, 14))), yy, M(FLR[4], FLR[5], .1) if m < .62 else M(FLR[4], FLR[5], .5), fl)
        c.r(X0, min(y1, y + n - 1), x1, min(y1, y + n - 1), FLR[1])
        y += n
    if not night:                                                                              # the sun, through two windows
        for q in WIN:
            cx = px_(q)
            for (u, v) in ((cx - 14, cx - 2), (cx + 1, cx + 13)):
                for (a, b) in ((106, 126), (129, 152)):
                    k = (ys >= a) & (ys < b) & (xs >= u + (ys - 100) * .78) & (xs < v + (ys - 100) * .78) & fl
                    f = c.a[..., :3].astype(float)
                    c.a[k, :3] = np.clip(f[k] * .68 + np.array([255, 226, 160]) * .32 + 4, 0, 255).astype(np.uint8)
    # ---- the back wall
    c.r(X0, 8, x1, 69, HNY[3])
    for i, x in enumerate(range(X0 + 7, x1 + 1, 10)):
        c.r(x, 8, x, 69, HNY[1])
        c.r(x + 1, 8, x + 1, 69, HNY[4])
        if i % 4 in (1, 2):
            c.r(x + 2, 8, min(x1, x + 9), 69, M(HNY[2], HNY[3], .45))
        a = 16 + (i * 19) % 38
        c.r(x + 5, a, x + 5, a + 7, HNY[2])
        if i % 5 == 3:
            c.r(x + 4, a + 11, x + 6, a + 13, HNY[1])
            c.px(x + 5, a + 12, HNY[0])
    c.r(X0, 8, x1, 11, HNY[0])
    shades(c, rect(w, h, X0, 12, x1, 14), .66, '#3a2420')
    c.r(X0, 70, x1, 93, OXR[2])
    for i, x in enumerate(range(X0, x1 + 1, 10)):
        c.r(x, 73, x, 93, OXR[0])
        c.r(x + 1, 73, x + 1, 93, OXR[3])
        if i % 3 == 1:
            c.r(x + 2, 73, min(x1, x + 9), 93, M(OXR[1], OXR[2], .5))
    for (a, b, n) in ((214, 84, 5), (243, 88, 4), (330, 86, 6), (366, 81, 3), (557, 89, 4), (532, 86, 3)):      # knocked by crates
        c.r(a, b, a + n, b, OXR[4])
        c.r(a + 1, b + 1, a + n - 1, b + 1, HNY[2])
    c.r(X0, 69, x1, 72, OXR[3])
    c.r(X0, 69, x1, 69, OXR[4])
    c.r(X0, 72, x1, 72, OXR[0])
    c.r(X0, 94, x1, 98, OXR[1])
    c.r(X0, 94, x1, 94, OXR[3])
    c.r(X0, 99, x1, 99, OUT)
    # the tin behind the stove
    a, z = px_(.95) - 24, px_(.95) + 24
    c.box(a, 26, z, 94, TIN[1])
    c.r(a + 1, 27, z - 1, 27, TIN[2])
    for x in (a + 16, a + 33):
        c.r(x, 27, x, 93, TIN[0])
        c.r(x + 1, 27, x + 1, 93, TIN[2])
    for x in (a + 3, a + 13, a + 20, a + 30, a + 37, z - 3):
        for y in (31, 60, 90):
            c.px(x, y, TIN[0])
    # ---- the windows
    F = GRN
    for q in WIN:
        cx = px_(q)
        C.window(c, cx, F, night)
        shades(c, rect(w, h, cx + 19, 20, cx + 21, 60) | rect(w, h, cx - 18, 66, cx + 23, 67), .7, '#3a2420')
        for x in range(cx - 15, cx + 15):                                                             # a little striped blind, the awning's own
            d = 27 + (2 if (x - cx) % 10 in (3, 4, 5, 6) else 1 if (x - cx) % 10 in (2, 7) else 0)
            k = CRM[2] if ((x - cx + 15) // 5) % 2 else GRN[2]
            c.r(x, 21, x, d, k)
            c.px(x, d, M(k, '#2a2024', .3))
        c.r(cx - 15, 21, cx + 14, 21, GRN[1])
    # a pot of geraniums on the first sill, a cat's dish on the second
    cx = px_(WIN[0])
    c.grid(cx - 15, 44, """\
...r..rr..
..rRr.RrR.
.gRrgrrRr.
.rgrggRgg.
gRrggggrg.
.gggGgGgg.
..gGgGgg..
.ooooooo..
.ohbbbao..
..obbao...
..ohbao...
..ooooo...""", {'r': '#c8463c', 'R': '#e88068', 'g': '#5a7a44', 'G': '#3c5634', 'o': '#4a2018', 'h': '#d8875c', 'b': '#b4603c', 'a': '#8a442c'})
    # ---- the clock, which is right, and the calendar, which is this year's
    cx = px_(11.75)
    c.on(ell(w, h, cx, 34, 10, 10), OUT)
    c.on(ell(w, h, cx, 34, 9, 9), OKB[3])
    c.on(ell(w, h, cx - 1, 33, 8, 8), OKB[4])
    c.on(ell(w, h, cx, 34, 7, 7), CRM[3])
    for (x, y) in ((0, -6), (6, 0), (0, 6), (-6, 0)):
        c.px(cx + x, 34 + y, OUT)
    c.r(cx, 30, cx, 34, OUT)
    c.r(cx, 34, cx + 3, 34, OUT)
    c.box(cx - 5, 44, cx + 5, 58, OKB[3])
    c.r(cx - 3, 46, cx + 3, 56, SKN)
    c.r(cx, 46, cx, 52, BRS[1])
    c.r(cx - 1, 52, cx + 1, 54, BRS[3])
    # the poster, by the shelves: LOST, faded to cream, and what was lost was an umbrella
    a = px_(5.86) - 9
    c.box(a, 24, a + 19, 54, PAPR[1], M(PAPR[0], OUT, .55))
    c.r(a + 1, 25, a + 18, 25, PAPR[2])
    c.grid(a + 3, 28, "k...kk..kk.kkk\nk..k..k.k...k.\nk..k..k.kk..k.\nk..k..k..k..k.\nkkk.kk.kk...k.", {'k': '#a2443a'})
    c.grid(a + 4, 36, """\
.....k......
...kkkkk....
.kkbbkbbkk..
kbbbbkbbbbk.
kbbbbkbbbbk.
k..k.k.k..k.
.....k......
.....k......
...k.k......
....k.......""", {'k': '#5a5a64', 'b': '#8e97a4'})
    c.r(a + 4, 48, a + 15, 48, M(IRN[2], PAPR[1], .4))
    c.r(a + 6, 50, a + 13, 50, M(IRN[3], PAPR[1], .4))
    for x in (a + 1, a + 18):
        c.px(x, 25, IRN[1])
    # ---- the door to the stairs: they live up there
    a, z = px_(16.95) - 15, px_(16.95) + 14
    c.box(a, 15, z, 99, GRN[2])
    c.r(a + 1, 16, z - 1, 16, GRN[4])
    c.r(a + 1, 16, a + 1, 98, GRN[3])
    c.r(z - 1, 17, z - 1, 98, GRN[1])
    c.box(a + 4, 19, z - 4, 99, GRN[3])
    c.r(a + 5, 20, a + 5, 98, GRN[4])
    c.r(z - 5, 20, z - 5, 98, GRN[1])
    c.box(a + 8, 24, z - 8, 50, '#231c26' if night else '#3b3230', GRN[1])
    for x in range(a + 9, z - 8):                                                                     # a flowered curtain on its glass
        c.r(x, 25, x, 49, (CRM[2], CRM[3], CRM[1])[(x - a) % 3])
    for (x, y) in ((11, 28), (16, 31), (12, 36), (17, 40), (11, 44), (15, 47)):
        c.px(a + x, y, RED[1])
        c.px(a + x + 1, y, RED[2])
        c.px(a + x, y + 1, SGE[1])
    for (y, b) in ((55, 72), (76, 94)):
        c.box(a + 8, y, z - 8, b, GRN[2], GRN[1])
        c.r(a + 9, b - 1, z - 9, b - 1, GRN[3])
    c.r(a + 7, 58, a + 8, 60, BRS[3])
    c.px(a + 8, 61, BRS[1])
    # two boys' heights, on the frame, and the years between them
    for (y, n, k) in ((78, 3, 0), (74, 3, 1), (69, 4, 0), (66, 3, 1), (61, 4, 0), (55, 4, 0), (59, 3, 1)):
        c.r(a - 1 - n, y, a - 2, y, (RED[1], BLU[1])[k])
    # ---- lamps
    for x in (px_(9.86), px_(16.1)):
        lamp(c, x, 44, night)
    lamp(c, px_(2.02), 44, night)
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
    c.r(0, 452, w - 1, h - 1, T_[1])
    c.r(0, 452, w - 1, 452, OUT)
    c.r(0, 453, w - 1, 455, T_[3])
    c.r(0, 453, w - 1, 453, T_[4])
    d = px_(DOOR)                                                                               # a double door: twice the step
    c.r(d - 30, 452, d + 29, h - 1, OUT)
    c.r(d - 29, 452, d + 28, h - 1, FLR[3])
    c.r(d - 29, 452, d + 28, 454, FLR[5])
    c.on(ell(w, h, d, 453, 20, 2.4) & rect(w, h, d - 29, 452, d + 28, 456), '#c4b299')
    c.r(d - 29, 459, d + 28, h - 1, FLR[2])
    return c


# ---------------------------------------------------------------- the goods. y: the board they stand on
def can(c, x, y, K, wd=7, ht=9):
    c.r(x, y - ht, x + wd - 1, y, OUT)
    c.r(x + 1, y - ht + 1, x + wd - 2, y - 1, K[1])
    c.r(x + 1, y - ht + 1, x + 1, y - 1, K[2])
    c.r(x + wd - 2, y - ht + 1, x + wd - 2, y - 1, K[0])
    c.r(x + 1, y - ht + 1, x + wd - 2, y - ht + 1, TIN[2])
    c.r(x + 1, y - 1, x + wd - 2, y - 1, TIN[1])
    c.r(x + 2, y - ht + 4, x + wd - 3, y - 4, CRM[3])


def jar(c, x, y, K, wd=8, ht=11):
    c.r(x + 1, y - ht, x + wd - 2, y - ht + 2, OUT)
    c.r(x + 2, y - ht + 1, x + wd - 3, y - ht + 1, BRS[3])
    c.r(x, y - ht + 3, x + wd - 1, y, OUT)
    c.r(x + 1, y - ht + 3, x + wd - 2, y - 1, K[1])
    c.r(x + 1, y - ht + 3, x + wd - 2, y - ht + 3, M(K[2], '#e8f0ea', .6))
    c.r(x + 1, y - ht + 4, x + 1, y - 2, M(K[2], '#ffffff', .4))
    c.r(x + wd - 2, y - ht + 4, x + wd - 2, y - 1, K[0])
    c.px(x + 3, y - 3, K[2])
    c.px(x + 5, y - 5, K[0])


def bottle(c, x, y, K, ht=13):
    c.r(x + 1, y - ht, x + 3, y - ht + 4, OUT)
    c.r(x + 2, y - ht + 1, x + 2, y - ht + 4, K[1])
    c.r(x, y - ht + 5, x + 4, y, OUT)
    c.r(x + 1, y - ht + 5, x + 3, y - 1, K[1])
    c.r(x + 1, y - ht + 5, x + 1, y - 1, K[2])
    c.r(x + 1, y - 4, x + 3, y - 3, CRM[3])


def box_(c, x, y, wd, ht, K, mark=None):
    c.box(x, y - ht, x + wd - 1, y, K[1])
    c.r(x + 1, y - ht + 1, x + wd - 2, y - ht + 1, K[2])
    c.r(x + wd - 2, y - ht + 2, x + wd - 2, y - 1, K[0])
    if mark:
        c.r(x + 2, y - ht + 3, x + wd - 4, y - 3, mark)


def flour(c, x, y, K=CRM, wd=13, ht=14, ink=None):
    c.on(poly(c.w, c.h, [(x + 1, y), (x, y - ht + 5), (x + 3, y - ht + 2), (x + wd - 4, y - ht + 2), (x + wd - 1, y - ht + 5), (x + wd - 2, y)]), OUT)
    c.on(poly(c.w, c.h, [(x + 2, y - 1), (x + 1, y - ht + 5), (x + 4, y - ht + 3), (x + wd - 5, y - ht + 3), (x + wd - 2, y - ht + 5), (x + wd - 3, y - 1)]), K[2])
    c.r(x + 2, y - ht + 6, x + 2, y - 2, K[3])
    c.r(x + wd - 3, y - ht + 6, x + wd - 3, y - 1, K[1])
    c.r(x + 3, y - ht, x + wd - 4, y - ht + 2, OUT)
    c.r(x + 4, y - ht + 1, x + wd - 5, y - ht + 1, K[1])
    if ink:
        c.r(x + 4, y - 7, x + wd - 5, y - 6, ink)
        c.r(x + 5, y - 4, x + wd - 6, y - 4, ink)


def board_(c, x, y, z, K=GRN):
    """a shelf's own board, 3 px, and the shade it throws on what's under it"""
    c.r(x, y, z, y + 2, K[3])
    c.r(x, y, z, y, K[4])
    c.r(x, y + 2, z, y + 2, K[1])


def case(c, x, y0, z, y1, K=GRN):
    """an open case of shelves: its sides, its cornice, its foot"""
    c.r(x, y0, z, y1, K[2])
    c.r(x + 3, y0 + 7, z - 3, y1 - 6, SKN)
    c.r(x, y0 + 5, x + 2, y1, K[3])
    c.r(x, y0 + 5, x, y1, K[4])
    c.r(z - 2, y0 + 5, z, y1, K[1])
    c.r(x - 2, y0, z + 2, y0 + 5, K[3])
    c.r(x - 2, y0, z + 2, y0, K[4])
    c.r(x - 2, y0 + 4, z + 2, y0 + 5, K[1])
    c.r(x, y1 - 5, z, y1, K[2])
    c.r(x, y1 - 5, z, y1 - 5, K[4])
    c.r(x, y1, z, y1, K[0])


def drygoods():
    """three bays of tins, jars, flour and lamp glass, as high as she can reach. Canvas 112 x 104, foot (56, 98)"""
    w, h, F = 112, 104, 98
    c = Cv(w, h)
    case(c, 5, 5, 106, F)
    R_ = [28, 47, 67, 92]
    # top: boxes and lamp glass
    y = 27
    for i, K in enumerate((MUS, RED, BLU)):
        box_(c, 9 + i * 10, y, 11, 12 - (i == 1) * 2, K, CRM[3])
    for x in (43, 50, 57, 64):                                                                    # chimneys
        c.grid(x, y - 13, ".ooo.\n.oho.\n.oho.\nohaao\nohaao\nohaao\nohaao\nohaao\nohaao\n.oho.\n.oho.\n.oho.\n.ooo.", {'o': '#3c4a4c', 'h': '#eef6f2', 'a': '#a9c2c0'})
    for i in range(3):
        box_(c, 73, y - i * 5, 16, 6, (TEL, CRM, TEL)[i])
    box_(c, 90, y, 13, 12, SGE, CRM[3])
    # second: tins, in runs, with one gone from the front of the reds
    y = 46
    for i in range(12):
        x = 9 + i * 8
        if i == 4:
            continue
        can(c, x, y, RED if i < 5 else BLU if i < 9 else SGE)
    for i in (0, 1, 2, 5, 6, 9, 10):
        can(c, 13 + i * 8, y - 8, RED if i < 4 else BLU if i < 8 else SGE, 7, 7)
    # third: jars
    y = 66
    J = (MUS, RED, SGE, MUS, ['#6e2c18', '#b4561e', '#e08a3c'], PLU, RED, SGE, ['#6e2c18', '#b4561e', '#e08a3c'], MUS)
    for i, K in enumerate(J):
        jar(c, 9 + i * 9 + (i > 4) * 2, y, K)
    # bottom: sacks, a crock, bottles
    y = 91
    flour(c, 9, y, CRM, 17, 20, BLU[1])
    flour(c, 25, y, CRM, 17, 18, BLU[1])
    flour(c, 41, y, ['#8a7048', '#b0925f', '#c9ad78', '#dcc592'], 16, 17, RED[1])
    for i, K in enumerate((SGE, SGE, MUS, SGE)):
        bottle(c, 60 + i * 6, y, K, 17)
    c.grid(84, y - 13, """\
..oooooooooo..
.ohhhhhhhhhao.
oooooooooooooo
ohbbbbbbbbbbao
ohbbbbbbbbbbao
ohbbssssssbbao
ohbbbbbbbbbbao
ohbbbssssbbbao
ohbbbbbbbbbbao
ohbbbbbbbbbbao
ohbbbbbbbbbaao
.obbbbbbbbbao.
..oooooooooo..""", {'o': '#3a3034', 'h': '#f3ead4', 'b': '#d3c4a4', 'a': '#a08e70', 's': '#4b627c'})
    for y in R_[:3]:
        board_(c, 8, y, 103)
    for x in (42, 72):                                                                             # the uprights, in front of nothing
        c.r(x - 1, 12, x, 27, GRN[1])
    W.ring_out(c)
    return c


def cloth():
    """bolts of cloth, a rack of ribbon, and two hats. Canvas 74 x 104, foot (37, 98)"""
    w, h, F = 74, 104, 98
    c = Cv(w, h)
    case(c, 5, 5, 68, F)
    y = 27                                                                                      # hats
    c.grid(11, y - 9, """\
......ooooo........
.....ohhbbbo.......
.....ohbbbao.......
.....orrrrro.......
.ooooohbbbaoooooo..
ohhhhhbbbbbbbbbbao.
.oooooooooooooooo..""", {'o': '#3b2519', 'h': '#ecd9a0', 'b': '#d0b26c', 'a': '#a8884a', 'r': RED[1]})
    c.grid(38, y - 10, """\
......oooooo........
.....ohbbbbao.......
.....ohbbbbao.......
.....ohbbbbao.......
.....odddddao.......
.ooooohbbbbaooooo...
ohhhbbbbbbbbbbbbbao.
.ooooooooooooooooo..""", {'o': '#1c1614', 'h': '#7f6a58', 'b': '#5c4a3e', 'a': '#40322a', 'd': '#2a201c'})
    # bolts, stood on their ends: a band of the cloth and the board it's wound on
    B = [(RED, 'c'), (BLU, 's'), (MUS, 'd'), (SGE, 'c'), (PLU, 'p'), (CRM, 's'), (TEL, 'd')]
    y = 58
    for i, (K, pt) in enumerate(B):
        x = 9 + i * 8
        t = y - 24 - (i % 3)
        c.box(x, t, x + 8, y, K[1])
        c.r(x + 1, t + 1, x + 1, y - 1, K[2])
        c.r(x + 7, t + 1, x + 7, y - 1, K[0])
        c.r(x + 1, t + 1, x + 7, t + 1, K[2])
        for yy in range(t + 3, y - 1):
            for xx in range(x + 2, x + 7):
                u, v = xx - x, yy - t
                if (pt == 's' and v % 5 == 0) or (pt == 'd' and v % 5 == 1 and u % 3 == 0) or (pt == 'c' and (v % 6 < 2 or u % 4 == 0) and not (v % 6 < 2 and u % 4 == 0)) or (pt == 'p' and (u * 2 + v * 3) % 11 == 0):
                    c.px(xx, yy, K[2] if pt != 's' or K is not CRM else RED[1])
    # folded lengths
    y = 91
    for j, S in enumerate(((BLU, CRM, RED, TEL), (MUS, PLU, SGE, CRM), (RED, BLU, MUS))):
        x = 10 + j * 19
        for i, K in enumerate(S):
            b = y - i * 6
            c.box(x, b - 6, x + 17, b, K[1])
            c.r(x + 1, b - 5, x + 16, b - 5, K[2])
            c.r(x + 1, b - 3, x + 16, b - 3, K[0])
            c.r(x + 1, b - 5, x + 1, b - 1, K[2])
            c.r(x + 16, b - 4, x + 16, b - 1, K[0])
    for y in (28, 59):
        board_(c, 8, y, 65)
    # ribbon, on a rod along the edge of the second board
    for i, K in enumerate((RED, BLU, MUS, SGE, PLU, TEL, CRM, RED)):
        x = 11 + i * 7
        c.r(x, 60, x + 3, 61, K[1])
        c.r(x, 60, x, 65 + (i * 3) % 4, K[2])
        c.r(x + 1, 62, x + 1, 64 + (i * 3) % 4, K[1])
    W.ring_out(c)
    return c


def backbar():
    """what stands behind her: jars and remedies, forty little drawers, and at the end of the shelf the photograph. Canvas 122 x 104, foot (61, 98)"""
    w, h, F = 122, 104, 98
    c = Cv(w, h)
    case(c, 5, 5, 116, F)
    y = 27
    for i in range(11):
        K = (MUS, RED, SGE, TEL, PLU)[i % 5]
        if i in (3, 4):
            continue
        bottle(c, 9 + i * 7, y, K, 13 - (i % 3))
    box_(c, 30, y, 12, 11, RED, CRM[3])
    for i in range(3):
        c.grid(88 + i * 9, y - 9, "..ooo..\n.owwwo.\nowwwwwo\nohwwwao\nohwwwao\nohwwaao\n.ooooo.", {'o': '#5a4a34', 'w': '#e8d9b0', 'h': '#fbf3da', 'a': '#b8a478'})         # balls of string
    y = 48
    for i, K in enumerate((MUS, ['#6e2c18', '#b4561e', '#e08a3c'], RED, SGE, CRM, PLU, MUS, RED)):
        jar(c, 9 + i * 10, y, K, 10, 14)
    # the photograph: a man in his Sunday collar, squinting. And a paper sunflower
    c.box(92, y - 15, 104, y, OKB[4], OKB[1])
    c.r(93, y - 14, 103, y - 14, OKB[5])
    c.r(94, y - 13, 102, y - 2, '#d8c8a4')
    c.grid(95, y - 12, """\
..kkk..
.kkkkk.
.ksssk.
.ssess.
.sssss.
..sss..
.wwsww.
dddwddd
ddddddd
ddddddd""", {'k': '#4a3a2c', 's': '#b89a74', 'e': '#a08460', 'w': '#ece0c4', 'd': '#6a5844'})
    c.grid(106, y - 14, """\
.yYy..
yYkYy.
yYkkYy
.yYYy.
..yy..
..g...
..g...
..gg..
..g...
.ooo..
.obo..
.obo..
.ooo..""", {'y': '#d8982c', 'Y': '#f4c84c', 'k': '#5a3a20', 'g': '#5a7a44', 'o': '#2c4258', 'b': '#7396ae'})
    for y in (28, 49):
        board_(c, 8, y, 113)
    # forty drawers, each with its knob; one is open a finger
    for j in range(4):
        for i in range(10):
            x, y = 9 + i * 10 + (i > 4) * 3, 53 + j * 10
            c.box(x, y, x + 10, y + 9, OKB[3], OKB[1])
            c.r(x + 1, y + 1, x + 9, y + 1, OKB[4])
            c.r(x + 9, y + 2, x + 9, y + 8, OKB[2])
            c.r(x + 3, y + 3, x + 7, y + 4, CRM[2])
            c.r(x + 5, y + 6, x + 5, y + 7, BRS[3])
    x, y = 9 + 7 * 10 + 3, 53 + 20
    c.r(x + 1, y + 1, x + 9, y + 2, SKN)
    c.box(x, y + 2, x + 10, y + 11, OKB[4], OKB[1])
    c.r(x + 3, y + 5, x + 7, y + 6, CRM[3])
    c.r(x + 5, y + 8, x + 5, y + 9, BRS[3])
    W.ring_out(c)
    return c


def counter():
    """the counter: worn pale in the middle, where every parcel in the valley has been tied. The till on her left, sweets where a child can see them. Canvas 112 x 66, foot (56, 60)"""
    w, h, F = 112, 66, 60
    c = Cv(w, h)
    # the front: green panels, a brass foot rail
    c.r(6, 38, 105, F, GRN[2])
    c.r(6, 38, 6, F, GRN[4])
    c.r(105, 38, 105, F, GRN[0])
    for i in range(5):
        x = 9 + i * 19
        c.box(x, 41, x + 16, F - 6, GRN[3], GRN[1])
        c.r(x + 1, 42, x + 15, 42, GRN[4])
        c.box(x + 3, 44, x + 13, F - 9, GRN[2], GRN[1])
        c.r(x + 4, F - 10, x + 12, F - 10, GRN[3])
    c.r(6, F - 3, 105, F, GRN[1])
    c.r(6, F, 105, F, GRN[0])
    c.r(9, F - 4, 102, F - 4, BRS[3])
    c.r(9, F - 3, 102, F - 3, BRS[1])
    for x in (14, 40, 70, 96):
        c.r(x, F - 5, x + 1, F - 2, BRS[2])
    # the top
    c.r(3, 19, 108, 34, OKB[4])
    c.r(3, 19, 108, 19, OKB[5])
    for (a, y, n) in ((6, 23, 22), (38, 24, 30), (74, 22, 26), (12, 29, 40), (60, 30, 34), (30, 27, 18)):
        c.r(a, y, a + n, y, OKB[3])
    c.on(ell(w, h, 54, 27, 26, 5), M(OKB[4], OKB[5], .5))
    c.r(44, 28, 64, 28, OKB[4])
    c.r(3, 35, 108, 37, OKB[2])
    c.r(3, 35, 108, 35, OKB[5])
    c.r(3, 37, 108, 37, OKB[1])
    # the till: brass and iron, four keys worn blank
    c.grid(8, 2, """\
....oooooooooooo....
...ohyyyyyyyyyyao...
...ohywwwwwwwwyao...
...ohywkkwkkwwyao...
...ohywwwwwwwwyao...
....obbbbbbbbbbo....
..oohyyyyyyyyyyaoo..
.ohhyyyyyyyyyyyyaao.
.ohyqyqyqyqyqyqyyao.
.ohyyyyyyyyyyyyyyao.
.ohyqyqyqyqyqyqyyao.
.ohyyyyyyyyyyyyyyao.
oooooooooooooooooooo
ohhhhhhhhhhhhhhhhhao
obbbbbbbbkkbbbbbbbao
obbbbbbbbbbbbbbbbbao
obbbbbbbbbbbbbbbbaao
oooooooooooooooooooo""", {'o': '#2c1c14', 'h': BRS[3], 'y': BRS[2], 'a': BRS[1], 'b': OKB[2], 'w': '#f3ead4', 'k': '#2c1c14', 'q': '#f3ead4'})
    c.r(9, 15, 25, 15, OKB[3])
    # paper on its roller, string in its tin
    c.grid(32, 11, """\
ooooooooooooo
ohhhhhhhhhhho
obbbbbbbbbbbo
obbbbbbbbbbao
oaaaaaaaaaaao
.ooooooooooo.""", {'o': '#4a3420', 'h': '#e2c79a', 'b': '#c9a874', 'a': '#a08050'})
    c.r(34, 16, 43, 24, '#d6b888')
    c.r(34, 16, 34, 24, '#ecd6ac')
    c.r(34, 24, 43, 24, '#a08050')
    # sweets
    for i, (K, x) in enumerate(((RED, 74), (MUS, 85), (TEL, 96))):
        c.r(x + 2, 3, x + 8, 5, OUT)
        c.r(x + 3, 4, x + 7, 4, TIN[2])
        c.r(x, 6, x + 10, 21, OUT)
        c.r(x + 1, 6, x + 9, 20, '#c6d6d2')
        c.r(x + 1, 10, x + 9, 20, K[1])
        for (a, b, k) in ((2, 11, 2), (5, 10, 2), (8, 12, 0), (3, 14, 0), (6, 13, 2), (2, 17, 2), (5, 16, 0), (8, 16, 2), (4, 19, 2), (7, 19, 0)):
            c.r(x + a, b, x + a + 1, b + 1, K[k])
            if k == 2:
                c.px(x + a, b, CRM[3])
        c.r(x + 1, 7, x + 1, 19, '#eef6f2')
        c.r(x + 9, 7, x + 9, 20, M(K[0], '#5a6a6a', .5))
    W.ring_out(c)
    return c


def gondola(kind=0):
    """an island of shelves, low enough to see who's behind it. 0: kitchen things and soap; 1: lanterns and boots; 2: the same with a cloth on it and what everybody brought. Canvas 112 x 72, foot (56, 66)"""
    w, h, F = 112, 72, 66
    c = Cv(w, h)
    c.r(6, 24, 105, F, GRN[2])
    c.r(9, 28, 102, F - 5, SKN)
    c.r(6, 24, 8, F, GRN[3])
    c.r(6, 24, 6, F, GRN[4])
    c.r(103, 24, 105, F, GRN[1])
    c.r(6, F - 4, 105, F, GRN[2])
    c.r(6, F - 4, 105, F - 4, GRN[4])
    c.r(6, F, 105, F, GRN[0])
    # the bottom shelf
    y = F - 5
    if kind == 0:
        for i, K in enumerate((TEL, TEL, RED, RED, MUS, MUS)):
            box_(c, 11 + i * 11, y, 11, 13 - i % 2, K, CRM[3])
        for i in range(3):                                                                     # soap, cut and stacked
            for j in range(3):
                c.box(79 + i * 7, y - 4 - j * 4, 86 + i * 7, y - j * 4, ('#e6dcae', '#cfe0c0', '#e8c8b8')[i], '#5a5040')
    else:
        for i, K in enumerate((OKB, IRN, OKB, OKB)):                                                 # boots, in pairs
            for s in (0, 7):
                x = 11 + i * 17 + s
                b, d, l = (OKB[2], OKB[1], OKB[3]) if K is OKB else (IRN[2], IRN[1], IRN[4])
                c.r(x, y - 13, x + 4, y, OUT)
                c.r(x + 1, y - 12, x + 3, y - 1, b)
                c.r(x + 1, y - 12, x + 1, y - 3, l)
                c.r(x + 4, y - 4, x + 6, y, OUT)
                c.r(x + 3, y - 3, x + 5, y - 1, b)
                c.r(x + 1, y - 1, x + 5, y - 1, d)
        box_(c, 81, y, 20, 13, OKB[1:4], CRM[2])
    # the top one
    y = F - 21
    if kind == 0:
        for i in range(6):
            can(c, 11 + i * 8, y, (MUS, SGE)[i // 3], 7, 10)
        for i, K in enumerate((BLU, CRM, RED)):                                                   # enamel pots
            x = 62 + i * 13
            c.box(x, y - 8, x + 11, y, K[1] if K is not CRM else K[2])
            c.r(x + 1, y - 7, x + 1, y - 1, K[2] if K is not CRM else K[3])
            c.r(x + 10, y - 7, x + 10, y - 1, K[0])
            c.r(x - 1, y - 9, x + 12, y - 8, OUT)
            c.r(x, y - 9, x + 11, y - 9, K[2])
    else:
        for i in range(5):                                                                     # candles, by the dozen
            x = 11 + i * 9
            c.r(x, y - 10, x + 7, y, OUT)
            for k in range(3):
                c.r(x + 1 + k * 2, y - 9, x + 1 + k * 2, y - 1, ('#f6eccf', '#e2d3a8', '#f6eccf')[k])
                c.r(x + 2 + k * 2, y - 9, x + 2 + k * 2, y - 1, '#c9b688')
            c.r(x + 1, y - 5, x + 6, y - 4, RED[1] if i % 2 else BLU[1])
        for i in range(3):
            x = 60 + i * 14                                                                    # matches, wicks
            box_(c, x, y, 12, 9, (RED, MUS, BLU)[i], CRM[3])
    c.r(9, F - 20, 102, F - 18, GRN[3])
    c.r(9, F - 20, 102, F - 20, GRN[4])
    c.r(9, F - 18, 102, F - 18, GRN[1])
    # the top itself, and what's on it
    c.r(3, 18, 108, 28, OKB[4])
    c.r(3, 18, 108, 18, OKB[5])
    for (a, y, n) in ((8, 22, 26), (50, 23, 30), (84, 21, 16), (20, 26, 40), (70, 26, 24)):
        c.r(a, y, a + n, y, OKB[3])
    c.r(3, 28, 108, 30, OKB[2])
    c.r(3, 28, 108, 28, OKB[5])
    c.r(3, 30, 108, 30, OKB[1])
    if kind == 0:
        for i, x in enumerate((8, 24)):                                                        # crockery, in straw
            c.grid(x, 13, "..oooooooooo..\n.ohhhhhhhhao.\nohhbbbbbbbbao\n.obbbbbbbbao.\n..obbbbbbao..\n...oooooo....", {'o': '#3a3034', 'h': '#fbf6e8', 'b': ('#e4dcc8', '#c9d8d8')[i], 'a': ('#b8ac94', '#93a8ac')[i]})
        for i, K in enumerate((BLU, RED, MUS, TEL)):                                                # cups
            c.grid(42 + i * 9, 15, "oooooo..\nohkkkooo\nohkkka.o\nohkkkooo\n.oooo...", {'o': '#2a2024', 'h': K[2], 'k': K[1], 'a': K[0]})
        c.grid(82, 5, """\
.....ooo.......
....okkko......
...oo...oo.....
..o.......o....
.ooooooooooo...
ohhhbbbbbbbaooo
ohhbbbbbbbbaobo
ohbbbbbbbbbao..
ohbbbbbbbbbao..
ohbbbbbbbbbao..
ohbbbbbbbbbao..
ohbbbbbbbbaao..
.obbbbbbbaao...
..ooooooooo....""", {'o': '#1c2a30', 'h': '#c8dce0', 'b': '#7396ae', 'a': '#466784', 'k': OKB[3]})
    elif kind == 1:
        for i, x in enumerate((9, 27, 45)):                                                      # lanterns
            c.grid(x, 2, """\
....ooo....
...o...o...
..o.ooo.o..
..oohhhoo..
..obbbbbo..
.ooooooooo.
.oohgggaoo.
.o.hgggа.o.
.o.hgggа.o.
.o.hgggа.o.
.o.hgggа.o.
.oohgggaoo.
.obbbbbbbo.
ohhhbbbbbao
obbbbbbbaao
ooooooooooo""".replace('а', 'a'), {'o': IRN[0], 'h': (TIN[2], '#e07a5c', TIN[2])[i], 'b': (TIN[1], RED[1], TIN[1])[i], 'a': (TIN[0], RED[0], TIN[0])[i], 'g': '#b9ccc6'})
        c.grid(66, 9, """\
...ooooooooo.....
..ohhbohhbohho...
.ohbbohbbohbbbo..
.obbohbbohbboao..
.obohbbohbbobao..
.oobbbobbbobbao..
..oaaaoaaaoaao...
...ooooooooo.....""", {'o': '#4a3420', 'h': '#e8d4a4', 'b': '#c9ac70', 'a': '#94784a'})                      # rope
        c.grid(88, 7, """\
.oooooooooo...
ohhhhhhhhhao..
ohbbbbbbbbao..
ohbwwwwwwbao..
ohbwrrrrwbao..
ohbwwwwwwbao..
ohbbbbbbbbao..
ohbbbbbbbbao..
ohbbbbbbbaao..
.oooooooooo...""", {'o': OUT, 'h': SGE[2], 'b': SGE[1], 'a': SGE[0], 'w': CRM[3], 'r': RED[1]})
    if kind == 2:                                                                             # the wake: her best cloth over it, and nobody came with empty hands
        ys, xs = grid(w, h)
        c.r(2, 16, 109, 29, '#efe9dc')
        c.r(2, 16, 109, 16, '#fffaf0')
        for x in range(2, 110):
            d = 40 + int(round(2.2 * np.sin(x / 6.5) + 1.2 * np.sin(x / 2.9)))
            f = (x * 7) % 23
            c.r(x, 29, x, d, '#ddd5c6' if f < 13 else '#c6bdb0' if f < 18 else '#efe9dc')
            c.px(x, d, '#a89e94')
            c.px(x, d - 2, RED[2] if x % 4 < 2 else '#ddd5c6')
        c.r(2, 29, 109, 29, '#cfc6b8')
        def plate(x, y, K, lid=None):
            c.on(ell(w, h, x, y, 8, 3.4), '#6a6470')
            c.on(ell(w, h, x, y - 1, 8, 3.2), '#fbf6ea')
            c.on(ell(w, h, x, y - 1, 5.4, 2), '#dcd6cc')
        plate(13, 24, None)
        c.grid(7, 14, "...ooooooo...\n..ohhphhpho..\n.ohppbppbpao.\nohbbbbbbbbbao\n.oooooooooooo".replace('oooooooooooo', 'ooooooooooo.'), {'o': '#5a2e18', 'h': '#f0c47c', 'b': '#c8843c', 'p': '#a85a24', 'a': '#8a4a20'})      # a pie
        plate(33, 23, None)
        c.grid(27, 13, "..ooooooooo..\n.ohhhhhhhhbo.\nohhbbhbbhbbao\nohbbbbbbbbbao\nobbbbbbbbbaao\n.ooooooooooo.", {'o': '#5a2e18', 'h': '#e6ab62', 'b': '#c07f42', 'a': '#965a2e'})                         # bread
        c.grid(46, 6, """\
......oo........
.....obbo.......
...oooooooo.....
..ohhbbbbbao....
.ohhbbbbbbbaoo..
.ohbbbbbbbbaobo.
.ohbbbbbbbbao.oo
.ohbbbbbbbbao...
.ohbbbbbbbbao...
.ohbbbbbbbbao...
.ohbbbbbbbaao...
..obbbbbbaao....
...oooooooo.....""", {'o': '#2a2430', 'h': '#d6dee4', 'b': '#9aa8b6', 'a': '#66748a'})                         # the big coffee pot
        for i, x in enumerate((65, 73, 66)):
            c.grid(x, (16, 17, 21)[i], "oooooo.\nohkkaoo\nohbba.o\nohbbaoo\n.oooo..", {'o': '#3a3034', 'h': '#fffaf0', 'b': '#e4dcc8', 'a': '#b8ac94', 'k': '#4a2c1c'})
        plate(91, 24, None)
        for (x, y) in ((85, 18), (90, 17), (95, 18), (87, 21), (93, 21)):
            c.grid(x, y, ".ooo.\nohhbo\nobbao\n.ooo.", {'o': '#5a3a20', 'h': '#f6d8a0', 'b': '#dca860', 'a': '#b07a3c'})                                      # biscuits
        c.grid(101, 10, "..ooo..\n.olllo.\n.oowoo.\n.oywyo.\n.oyyyo.\n.obbbo.\n.oooo..".replace('.oooo..', '.ooooo.'), {'o': OUT, 'l': '#ffd873', 'w': '#fff6d8', 'y': '#ffc85a', 'b': BRS[2]})
    W.ring_out(c)
    return c


def produce():
    """what the farms brought in this morning: five sloped boxes, pumpkins underneath, and the prices on a slate. Canvas 104 x 74, foot (52, 68)"""
    w, h, F = 104, 74, 68
    c = Cv(w, h)
    # the frame
    c.r(7, 44, 96, F, OKB[1])
    c.r(10, 48, 93, F - 2, SKN)
    for x in (5, 50, 94):
        C._post(c, x, 28, F, OKB, 4)
    # pumpkins below
    def pump(x, y, r, K=('#7a3410', '#b4581e', '#dc7f2e', '#f2a950')):
        ry = r * .78
        c.on(ell(w, h, x, y, r + 1, ry + 1), OUT)
        c.on(ell(w, h, x, y, r, ry), K[1])
        c.on(ell(w, h, x - 1, y - 1, r * .8, ry * .82), K[2])
        c.on(ell(w, h, x - r * .4, y - ry * .4, r * .32, ry * .4), K[3])
        for q in (-.45, .1, .55):
            for yy in range(int(y - ry * .8), int(y + ry * .85) + 1):
                t = (yy - y) / ry
                c.px(int(round(x + q * r * np.sqrt(max(0, 1 - t * t)) * 1.25)), yy, K[1] if q < .5 else K[0])
        c.r(int(x), int(y - ry) - 3, int(x) + 1, int(y - ry), '#5a6a34')
        c.px(int(x) + 2, int(y - ry) - 3, '#5a6a34')
    for (x, y, r) in ((19, 60, 8), (36, 60, 9), (64, 60, 9), (83, 61, 7)):
        pump(x, y, r)
    pump(50, 61, 6)
    c.r(50, 44, 53, F, OKB[3])
    c.r(50, 44, 50, F, OKB[4])
    c.r(53, 44, 53, F, OKB[1])
    c.r(5, F - 2, 98, F, OKB[2])
    c.r(5, F - 2, 98, F - 2, OKB[4])
    # five boxes, tilted to the shop
    IN = ('#2a1c14', '#46301f')
    for i in range(5):
        x = 4 + i * 19
        c.box(x, 20, x + 19, 44, OKB[2], OKB[0])
        c.r(x + 2, 22, x + 17, 41, IN[0])
    def turnip(x, y):
        c.grid(x, y, "..g..\n.gg..\n.ppp.\noppPo\nowwPo\n.owo.\n..o..", {'g': '#6a8a48', 'p': '#a85a88', 'P': '#7a3c62', 'w': '#f0e6dc', 'o': '#5a3048'})
    def carrot(x, y):
        c.grid(x, y, "g.g.\n.gg.\noOOo\noOOo\n.Oo.\n.Oo.\n.o..", {'g': '#5f8a48', 'O': '#ee8f3a', 'o': '#b4581e'})
    def spud(x, y):
        c.grid(x, y, ".ooo.\nohhbo\nohbbo\n.obo.", {'o': '#54361f', 'h': '#d6ae74', 'b': '#a87c4c'})
    def apple(x, y, K=('#6e1c1c', '#b4342c', '#e0705c')):
        c.grid(x, y, "..t..\n.kkk.\nkhrrk\nkrrrk\n.kkk.", {'t': '#4a3018', 'k': K[0], 'r': K[1], 'h': K[2]})
    def cabb(x, y):
        c.grid(x, y, "..oooo..\n.oGggGo.\noGgGggGo\noggGgGgo\noGgGGggo\n.oggGgo.\n..oooo..", {'o': '#2c4a2c', 'G': '#a4c07a', 'g': '#7a9c56'})
    for j in range(3):
        for i in range(3):
            turnip(6 + i * 5 + (j % 2), 21 + j * 6)
            carrot(26 + i * 5, 21 + j * 6)
        for i in range(3):
            spud(44 + i * 5 - (j % 2), 22 + j * 6)
            spud(45 + i * 5 - (j % 2), 25 + j * 6)
        for i in range(3):
            apple(63 + i * 5 + (j % 2), 21 + j * 6, ('#6e1c1c', '#b4342c', '#e0705c') if (i + j) % 4 else ('#5a5a1c', '#a4a43c', '#d8d878'))
    for (x, y) in ((82, 22), (90, 23), (82, 30), (90, 31)):
        cabb(x, y)
    for i in range(5):                                                                             # each box's front board
        x = 4 + i * 19
        c.box(x, 39, x + 19, 46, OKB[3], OKB[0])
        c.r(x + 1, 40, x + 18, 40, OKB[5])
        c.r(x + 1, 45, x + 18, 45, OKB[2])
        c.box(x + 6, 40, x + 13, 45, CRM[3], OKB[2])
        c.r(x + 8, 42, x + 11, 42, RED[1])
        c.r(x + 8, 44, x + 10, 44, IRN[2])
    # the slate on its stick
    c.r(51, 12, 52, 22, OKB[2])
    c.box(40, 2, 64, 15, OKB[3], OKB[0])
    c.r(42, 4, 62, 13, '#2c3638')
    c.grid(44, 5, "w.w.www.ww..www.w\nw.w.w.w.w.w.w...w\nwww.www.ww..ww..w\n..w.w.w.w.w.w....\n..w.w.w.ww..www.w", {'w': '#dfe6e0'})
    c.r(42, 4, 62, 13, '#2c3638')
    c.r(45, 6, 59, 6, '#dfe6e0')
    c.r(45, 8, 54, 8, '#b4c0ba')
    c.r(45, 10, 57, 10, '#b4c0ba')
    c.r(57, 8, 59, 8, '#e3b858')
    W.ring_out(c)
    return c


def stove(lit=False):
    """a round-bellied stove, blacked every spring, its pipe up the wall and a coffee pot on it. Canvas 48 x 136, foot (24, 130)"""
    w, h, F = 48, 136, 130
    c = Cv(w, h)
    # the pipe
    c.r(20, 3, 27, 86, IRN[2])
    c.r(21, 3, 22, 86, IRN[3])
    c.r(21, 3, 21, 86, IRN[4])
    c.r(26, 3, 27, 86, IRN[1])
    for y in (3, 34, 66):
        c.r(19, y, 28, y + 3, IRN[2])
        c.r(19, y, 28, y, IRN[4])
        c.r(19, y + 3, 28, y + 3, IRN[0])
    # its top, its belly, its foot
    ys, xs = grid(w, h)
    P = [(16, 84, 31, 88), (12, 89, 35, 91)]
    for (a, y, z, b) in P:
        c.r(a, y, z, b, IRN[2])
        c.r(a, y, z, y, IRN[4])
    prof = {}
    for y in range(92, 121):
        t = (y - 92) / 28.
        prof[y] = int(round(12 + 7.5 * np.sin(np.pi * min(1, t * 1.02)) - (2 if y > 116 else 0)))
    for y, r_ in prof.items():
        a, z = 24 - r_, 23 + r_
        c.r(a, y, z, y, IRN[1])
        c.r(a + 1, y, a + int(r_ * .9), y, IRN[2])
        c.r(a + 3, y, a + 5, y, IRN[3])
        c.px(a + 4, y, IRN[4])
        c.r(z - 3, y, z, y, IRN[0])
    for y in (92, 104, 118):
        r_ = prof[y]
        c.r(24 - r_, y, 23 + r_, y, IRN[3])
        c.r(24 - r_, y + 1, 23 + r_, y + 1, IRN[0])
    c.box(17, 107, 30, 116, IRN[2], IRN[0])                                                          # its door
    c.r(18, 108, 29, 108, IRN[4])
    c.box(19, 110, 28, 114, '#ffb44a' if lit else '#1a1318', IRN[0])
    if lit:
        c.grid(20, 111, "ybhyybhy\nbyhhybyy\nrbyybrbr", {'h': '#fff3c4', 'y': '#ffd873', 'b': '#ff9c3a', 'r': '#d8562a'})
    for x in (21, 24, 27):
        c.r(x, 110, x, 114, IRN[0])
    c.r(31, 111, 33, 111, BRS[3])
    c.r(12, 121, 35, 123, IRN[2])
    c.r(12, 121, 35, 121, IRN[4])
    for x in (12, 32):
        c.r(x, 124, x + 3, F, IRN[2])
        c.r(x, 124, x, F, IRN[4])
    c.r(9, F - 1, 38, F, '#6a4a40')                                                                 # the slab it stands on
    c.r(9, F - 1, 38, F - 1, '#8a6a58')
    # the ring of nickel, and the coffee
    c.r(10, 98, 37, 99, TIN[1])
    c.r(10, 98, 24, 98, TIN[3])
    c.grid(28, 77, """\
...oo.....
..ohbo....
.oooooo...
ohhbbbaoo.
ohbbbbao.o
ohbbbbao.o
ohbbbbaoo.
ohbbbbao..
.oobbboo..
...ooo....""", {'o': '#2a2430', 'h': '#d6dee4', 'b': '#8a9aa8', 'a': '#5a687c'})
    W.ring_out(c)
    return c


def checkers():
    """a barrel with the board on it, and two kegs to sit on with a cushion each. Red is winning. Canvas 92 x 50, foot (46, 44)"""
    w, h, F = 92, 50, 44
    c = Cv(w, h)
    def cask(x, y0, y1, r_, K):
        for y in range(y0, y1 + 1):
            t = (y - y0) / float(y1 - y0)
            q = int(round(r_ + 2 * np.sin(np.pi * t)))
            c.r(x - q, y, x + q, y, K[2])
            c.r(x - q, y, x - q + 1, y, K[3])
            c.r(x + q - 2, y, x + q, y, K[1])
        for i in range(-r_ + 3, r_, 5):
            c.r(x + i, y0, x + i, y1, K[1])
        for t in (.2, .75):
            y = int(y0 + (y1 - y0) * t)
            q = int(round(r_ + 2 * np.sin(np.pi * t)))
            c.r(x - q, y, x + q, y + 1, IRN[2])
            c.r(x - q, y, x - 2, y, IRN[4])
        c.r(x - r_, y1, x + r_, y1, K[0])
    for (x, K) in ((13, RED), (78, BLU)):
        cask(x, 24, F - 2, 9, OKB)
        c.on(ell(w, h, x, 23, 10, 4), OUT)
        c.on(ell(w, h, x, 22, 9, 3.6), K[1])
        c.on(ell(w, h, x - 2, 21, 5, 1.8), K[2])
        for i in range(-7, 8, 3):
            c.px(x + i, 25, K[0])
    cask(46, 17, F, 14, OKB)
    c.box(27, 6, 64, 21, OKB[4], OKB[0])
    c.r(28, 7, 63, 7, OKB[5])
    for j in range(6):
        for i in range(16):
            c.r(30 + i * 2, 8 + j * 2, 31 + i * 2, 9 + j * 2, ('#2a201c', '#d0b482')[(i // 2 + j) % 2])
    for (x, y, k) in ((31, 9, 0), (39, 9, 0), (51, 9, 0), (35, 11, 0), (47, 13, 1), (43, 15, 1), (55, 13, 0), (31, 17, 1), (39, 17, 1), (47, 17, 1), (55, 17, 1), (59, 15, 1)):
        K = (['#1c1614', '#3c302a'], ['#7a2020', '#cc4a38'])[k]
        c.r(x, y, x + 3, y + 1, K[1])
        c.r(x, y + 1, x + 3, y + 1, K[0])
    c.r(27, 21, 64, 22, OKB[1])
    W.ring_out(c)
    return c


NOTE = [  # x, y, w, h, colour, pin: what's on the board this week
    (8, 14, 13, 16, 'w', 'r'), (23, 12, 15, 11, 'y', 'b'), (40, 13, 12, 17, 'w', 'g'), (54, 12, 16, 12, 'p', 'r'), (24, 25, 14, 14, 'w', 'r'),
    (9, 32, 14, 10, 'g', 'y'), (41, 32, 13, 10, 'y', 'r'), (56, 26, 13, 15, 'w', 'b')]


def board():
    """the corkboard, on two legs: a plank that says what it is, and more paper than cork. Canvas 84 x 74, foot (42, 68)"""
    w, h, F = 84, 74, 68
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (8, 72):                                                                             # legs, with a foot fore and aft
        C._post(c, x, 40, F, OKB, 4)
        c.r(x - 2, F - 2, x + 5, F, OKB[2])
        c.r(x - 2, F - 2, x + 5, F - 2, OKB[4])
        c.r(x - 2, F, x + 5, F, OKB[0])
    c.r(12, 56, 71, 58, OKB[2])
    c.r(12, 56, 71, 56, OKB[4])
    c.box(3, 8, 80, 50, OKB[3], OKB[0])
    c.r(4, 9, 79, 9, OKB[5])
    c.r(4, 9, 4, 49, OKB[4])
    c.r(79, 10, 79, 49, OKB[1])
    c.r(4, 48, 79, 49, OKB[2])
    ck = rect(w, h, 7, 11, 76, 46)
    c.on(ck, '#b98a58')
    n = nz(w, h, 3, 811)
    c.on(ck & (n > .9), '#a87848')
    c.on(ck & (n < -.9), '#cca06c')
    c.r(7, 11, 76, 11, '#7d5434')
    c.r(7, 11, 7, 46, '#8a6038')
    PC = {'w': ('#f6efdb', '#fffaf0', '#cfc4a8'), 'y': ('#ecd48c', '#f8e6b0', '#bfa45c'), 'p': ('#e4bcae', '#f2d4c8', '#b48a7e'), 'g': ('#c8d4b0', '#dce6ca', '#98a680')}
    PN = {'r': '#cc3c34', 'b': '#3c6c9c', 'g': '#4c8048', 'y': '#e0a83c'}
    for (x, y, a, b, k, p) in ((14, 21, 14, 13, 'y', 'r'), (33, 20, 13, 14, 'p', 'r'), (50, 21, 12, 13, 'g', 'r'), (62, 34, 13, 11, 'y', 'r'), (28, 34, 16, 11, 'p', 'r'), (12, 36, 12, 9, 'w', 'r'), (48, 37, 12, 8, 'w', 'b')):       # last month's, under it
        c.r(x, y, x + a, y + b, M(PC[k][0], '#8a6a48', .42))
        c.r(x, y + b, x + a, y + b, '#7d5434')
    for (x, y, a, b, k, p) in NOTE:
        K = PC[k]
        c.r(x + 1, y + 1, x + a, y + b, '#6e4a2c')
        c.r(x, y, x + a - 1, y + b - 1, K[0])
        c.r(x, y, x + a - 1, y, K[1])
        c.r(x + a - 1, y + 1, x + a - 1, y + b - 1, K[2])
        c.r(x, y + b - 1, x + a - 1, y + b - 1, K[2])
        for i, yy in enumerate(range(y + 4, y + b - 2, 2)):
            c.r(x + 2, yy, x + a - 4 - (i * 5) % 4, yy, '#5a5460' if i else '#8a3a34')
        c.r(x + a // 2 - 1, y + 1, x + a // 2, y + 2, PN[p])
        c.px(x + a // 2 - 1, y + 1, '#ffffff')
    c.grid(43, 20, "..o..\n.OOO.\noOOOo\n.OOO.", {'o': '#b4581e', 'O': '#df8432'})
    # the plank along the top
    c.box(18, 2, 65, 11, GRN[2], GRN[0])
    c.r(19, 3, 64, 3, GRN[4])
    R.say(c, 42, 4, 'NOTICES', '#f4ecd4')
    c.box(66, 44, 77, 48, OKB[4], OKB[0])                                                             # a tin of pins on the ledge
    W.ring_out(c)
    return c


def tools():
    """a barrel of handles: a broom each way up, a rake, a spade. Canvas 52 x 88, foot (26, 82)"""
    w, h, F = 52, 88, 82
    c = Cv(w, h)
    for (x0, x1, y0) in ((9, 18, 14), (20, 23, 17), (31, 27, 9), (42, 32, 14)):
        for y in range(y0, 56):
            x = int(round(x0 + (x1 - x0) * (y - y0) / (56. - y0)))
            c.r(x - 1, y, x + 2, y, OUT)
        for y in range(y0, 56):
            x = int(round(x0 + (x1 - x0) * (y - y0) / (56. - y0)))
            c.r(x, y, x + 1, y, OKB[3])
            c.px(x, y, OKB[5])
    c.grid(3, 3, """\
.y.yYy.y.
yYyyYyyYy
yYyYyyYyy
yyyYyYyyY
yYyyyYyYy
.yYyYyyy.
.rrrrrrr.
.yyYyYyy.
.rrrrrrr.
..bbbbb..
...bbb...""", {'y': '#c9a24c', 'Y': '#ecd28a', 'r': RED[1], 'b': '#8a6428'})
    c.grid(16, 4, """\
kkkkkkkkkk
kllllllllk
kmkkmkkmkk
kmk.mk.mk.
kmk.mk.mk.
.k..k..k..""".replace('.k..k..k..', '..........'), {'k': IRN[0], 'l': TIN[2], 'm': TIN[1]})
    c.r(20, 9, 21, 17, OKB[3])
    c.r(20, 9, 20, 17, OKB[5])
    c.grid(28, 2, """\
.hhhhhh.
.hbbbba.
.hbhbba.
.hbhbba.
.hbhbba.
.hbhbba.
.hbbbba.
..bbba..
...ba...""", {'h': TIN[2], 'b': TIN[1], 'a': TIN[0]})
    c.grid(38, 5, """\
bbbbbbbbb
rrrrrrrrr
gGggGgggG
gggGggGgg
gGgggGggg
ggGggggGg
.gggGggg.
...bb....
...bb....""", {'b': OKB[3], 'r': BLU[1], 'g': '#4a4038', 'G': '#6e6052'})
    for y in range(52, F + 1):
        t = (y - 52) / float(F - 52)
        q = int(round(13 + 2.4 * np.sin(np.pi * t)))
        c.r(26 - q, y, 25 + q, y, OKB[2])
        c.r(26 - q, y, 28 - q, y, OKB[4])
        c.r(28 - q, y, 32 - q, y, OKB[3])
        c.r(22 + q, y, 25 + q, y, OKB[1])
    for x in (19, 25, 31):
        c.r(x, 54, x, F, OKB[1])
    for y in (57, 74):
        t = (y - 52) / float(F - 52)
        q = int(round(13 + 2.4 * np.sin(np.pi * t)))
        c.r(26 - q, y, 25 + q, y + 2, IRN[2])
        c.r(26 - q, y, 24, y, IRN[4])
        c.r(26 - q, y + 2, 25 + q, y + 2, IRN[0])
    c.r(13, 52, 38, 53, OKB[1])
    c.r(13, 52, 38, 52, OKB[4])
    W.ring_out(c)
    return c


def barrels():
    """three barrels with their lids off: crackers, apples, pickles. Canvas 98 x 54, foot (49, 48)"""
    w, h, F = 98, 54, 48
    c = Cv(w, h)
    for i, x in enumerate((17, 49, 81)):
        for y in range(16, F + 1):
            t = (y - 16) / float(F - 16)
            q = int(round(12 + 2.4 * np.sin(np.pi * t)))
            c.r(x - q, y, x + q, y, OKB[2])
            c.r(x - q, y, x - q + 1, y, OKB[4])
            c.r(x - q + 2, y, x - q + 6, y, OKB[3])
            c.r(x + q - 3, y, x + q, y, OKB[1])
        for a in (-7, -1, 5):
            c.r(x + a, 20, x + a, F, OKB[1])
        for y in (23, 40):
            t = (y - 16) / float(F - 16)
            q = int(round(12 + 2.4 * np.sin(np.pi * t)))
            c.r(x - q, y, x + q, y + 2, IRN[2])
            c.r(x - q, y, x, y, IRN[4])
            c.r(x - q, y + 2, x + q, y + 2, IRN[0])
        c.r(x - 12, F, x + 12, F, OKB[0])
        c.on(ell(w, h, x, 15, 13, 5), OUT)
        c.on(ell(w, h, x, 14, 12, 4.6), OKB[4])
        c.on(ell(w, h, x, 15, 10, 3.6), SKN)
        top = ell(w, h, x, 13, 10, 4.4) | ell(w, h, x, 15, 10, 3.4)
        if i == 0:
            c.on(top, '#c08c4c')
            for (a, b) in ((-8, 13), (-3, 11), (2, 12), (6, 14), (-5, 16), (0, 15), (4, 17), (-1, 9)):
                c.r(x + a, b, x + a + 3, b + 2, '#e8c284')
                c.r(x + a, b + 2, x + a + 3, b + 2, '#94642e')
                c.px(x + a + 1, b + 1, '#94642e')
        elif i == 1:
            for (a, b) in ((-9, 12), (-5, 10), (0, 9), (4, 11), (-7, 15), (-2, 14), (3, 15), (6, 13)):
                c.grid(x + a, b, ".kkk.\nkhrrk\nkrrrk\n.kkk.", {'k': '#6e1c1c', 'r': '#b4342c', 'h': '#e87c64'})
        else:
            c.on(ell(w, h, x, 15, 10, 3.6), '#5c6a34')
            c.on(ell(w, h, x - 1, 14, 7, 1.8), '#8a9a54')
            for (a, b) in ((-6, 14), (0, 16), (3, 13)):
                c.r(x + a, b, x + a + 4, b + 1, '#3c5228')
                c.r(x + a, b, x + a + 3, b, '#7a9448')
            c.r(x + 6, 4, x + 7, 15, OKB[4])                                                            # the tongs
            c.r(x + 7, 4, x + 7, 15, OKB[2])
    c.box(8, 26, 26, 34, CRM[3], OKB[1])
    c.r(11, 29, 23, 29, RED[1])
    c.r(13, 31, 21, 31, IRN[2])
    W.ring_out(c)
    return c


def sacks():
    """feed and seed, stacked by a boy who has been told not to climb on it. Canvas 62 x 56, foot (31, 50)"""
    w, h, F = 62, 56, 50
    c = Cv(w, h)
    K = ['#7a6240', '#a68a5c', '#c4a874', '#dcc594']
    def sack(x, y, a, b, ink):
        m = ell(w, h, x, y, a, b) | rect(w, h, x - a + 3, y - b + 2, x + a - 3, y + b - 1)
        c.on(Y.edge(m) | m, OUT)
        m2 = m & ~Y.edge(m)
        c.on(m2, K[2])
        ys, xs = grid(w, h)
        c.on(m2 & (ys < y - b + 4), K[3])
        c.on(m2 & (xs > x + a - 5), K[1])
        c.on(m2 & (ys > y + b - 3), K[1])
        c.grid(x - a - 2, y - 3, "oo..\nobo.\n.obo\nobo.\noo..", {'o': OUT, 'b': K[3]})
        c.box(x - 5, y - 3, x + 6, y + 3, CRM[2], ink)
        c.r(x - 3, y - 1, x + 4, y, ink)
    sack(20, 42, 15, 8, RED[1])
    sack(45, 42, 13, 8, BLU[1])
    sack(31, 28, 15, 8, BLU[1])
    sack(33, 15, 13, 7, RED[1])
    W.ring_out(c)
    return c


def cat():
    """Biscuit, on her cushion, in the warmest place there is. Canvas 40 x 26, foot (20, 20)"""
    w, h = 40, 26
    c = Cv(w, h)
    c.on(ell(w, h, 19.5, 16, 17.4, 6.6), OUT)
    c.on(ell(w, h, 19.5, 15, 16.6, 6), PLU[1])
    c.on(ell(w, h, 18, 14, 13, 4), PLU[2])
    c.grid(8, 3, """\
......oo...oo...........
.....opbo.obpo..........
.....obbooobbo..oooo....
....obbbbbbbbooohbbboo..
....obkbbbkbbohbbbccbbo.
....obbbnbbbohbbbccccbbo
....owwbbbwwobbbbcccbbbo
.oooowwwwwwobbbbbbbbbbao
obbbbowwwwobbbbbbbbbbbao
obccbboooobbbbbbbbbbbaao
oaccbbbbbbbbbbbbbbbbaao.
.oaabbbbbbbbbbbbaaaaao..
..ooooooooooooooooooo...""", {'o': '#4a2a18', 'b': '#e0a060', 'h': '#f4c88c', 'a': '#b47838', 'c': '#8a5428', 'k': '#4a2a18', 'n': '#c8685c', 'p': '#e8a898', 'w': '#fbf0dc'})
    W.ring_out(c)
    return c


def mat():
    """the mat inside the door: a pumpkin nobody can make out any more. Flat. Canvas 78 x 30, foot (39, 26)"""
    w, h = 78, 30
    c = Cv(w, h)
    c.box(2, 3, 75, 26, '#8a6a42', '#4a3420')
    c.r(3, 4, 74, 4, '#a88a5c')
    c.box(5, 6, 72, 23, '#7a5a36', GRN[2])
    for y in range(7, 23):
        for x in range(6, 72):
            if (x * 3 + y * 5) % 7 == 0:
                c.px(x, y, '#94744a')
            elif (x * 5 + y * 3) % 11 == 0:
                c.px(x, y, '#644828')
    c.on(ell(w, h, 38.5, 15, 12, 5.6), '#94582c')
    for q in (-6, 0, 6):
        c.r(38 + q, 10, 38 + q, 20, '#7a4422')
    c.on(ell(w, h, 38.5, 15, 22, 7) & ((np.mgrid[:h, :w][1] + np.mgrid[:h, :w][0]) % 3 == 0), '#8a6a42')
    for x in range(2, 76, 3):
        c.px(x, 27, '#6a4c2c')
        c.px(x, 2, '#6a4c2c')
    return c


def seeds():
    """a wire rack of seed: turn it and it sings. Canvas 44 x 78, foot (22, 72)"""
    w, h, F = 44, 78, 72
    c = Cv(w, h)
    c.r(21, 4, 22, F - 3, IRN[2])
    c.r(21, 4, 21, F - 3, IRN[4])
    c.on(ell(w, h, 22, F - 2, 12, 3.4), IRN[1])
    c.on(ell(w, h, 21, F - 3, 11, 2.6), IRN[3])
    PK = [('#e4d8b6', '#c8463c'), ('#d6e0c0', '#df8432'), ('#e4d8b6', '#a85a88'), ('#cfe0dc', '#e3b858'), ('#e8d0c0', '#5a7a44'), ('#d6e0c0', '#c8463c')]
    for j in range(4):
        y = 7 + j * 15
        c.r(3, y + 13, 40, y + 14, IRN[2])
        c.r(3, y + 13, 40, y + 13, IRN[4])
        for i in range(4):
            x = 4 + i * 9
            p, q = PK[(i + j * 3) % 6]
            if (i, j) == (2, 2):
                continue
            c.box(x, y, x + 8, y + 12, p, '#4a4038')
            c.r(x + 1, y + 1, x + 7, y + 1, '#fffaf0')
            c.r(x + 2, y + 2, x + 6, y + 3, SGE[1])
            c.r(x + 3, y + 5, x + 5, y + 9, q)
            c.r(x + 2, y + 6, x + 6, y + 8, q)
            c.px(x + 3, y + 6, M(q, '#ffffff', .5))
            c.px(x + 4, y + 4, SGE[0])
    W.ring_out(c)
    return c


def display(kind=0):
    """the back of a shop window: a low stage with this week's show on it, seen from inside. 0: the harvest; 1: things to give somebody. Canvas 124 x 48, foot (62, 43)"""
    w, h, F = 124, 48, 43
    c = Cv(w, h)
    c.r(3, 24, 120, 32, GRN[3])
    c.r(3, 24, 120, 24, GRN[4])
    c.r(3, 32, 120, F, GRN[2])
    c.r(3, 33, 120, 33, GRN[1])
    for i in range(5):
        c.box(7 + i * 23, 35, 24 + i * 23, F - 2, GRN[1], GRN[0])
        c.r(8 + i * 23, F - 3, 23 + i * 23, F - 3, GRN[3])
    c.r(3, F, 120, F, GRN[0])
    # straw, and three pumpkins, a lamp, a wheelbarrow's worth of jars
    for i in range(46):
        x, y = 6 + (i * 37) % 110, 24 + (i * 7) % 7
        c.r(x, y, x + 4 + i % 4, y, ('#d8b45c', '#f0d488', '#a8842e')[i % 3])
    def pump(x, y, r):
        K = ('#7a3410', '#b4581e', '#dc7f2e', '#f2a950')
        ry = r * .78
        c.on(ell(w, h, x, y, r + 1, ry + 1), OUT)
        c.on(ell(w, h, x, y, r, ry), K[1])
        c.on(ell(w, h, x - 1, y - 1, r * .8, ry * .82), K[2])
        c.on(ell(w, h, x - r * .4, y - ry * .4, r * .32, ry * .4), K[3])
        for q in (-.45, .1, .55):
            for yy in range(int(y - ry * .8), int(y + ry * .85) + 1):
                t = (yy - y) / ry
                c.px(int(round(x + q * r * np.sqrt(max(0, 1 - t * t)) * 1.25)), yy, K[1] if q < .5 else K[0])
        c.r(int(x), int(y - ry) - 3, int(x) + 1, int(y - ry), '#5a6a34')
    if kind == 0:
        pump(17, 18, 9)
        pump(34, 21, 6)
        pump(108, 19, 8)
        for i, K in enumerate((RED, MUS, SGE)):
            jar(c, 46 + i * 9, 27, K)
        c.grid(76, 7, """\
....ooo....
...o...o...
..o.ooo.o..
..oohhhoo..
..obbbbbo..
.ooooooooo.
.oohgggaoo.
.o.hggga.o.
.o.hggga.o.
.o.hggga.o.
.oohgggaoo.
.obbbbbbbo.
ohhhbbbbbao
obbbbbbbaao
ooooooooooo""", {'o': IRN[0], 'h': '#e07a5c', 'b': RED[1], 'a': RED[0], 'g': '#b9ccc6'})
        box_(c, 90, 28, 9, 11, BLU, CRM[3])
    else:
        c.grid(9, 5, """\
......oo...oo.......
.....ohho.ohho......
.....ohpo.ohpo......
.....ohhooohho......
....ohhhhhhhho......
....ohkhhhkhho......
....ohhhnhhhao......
.....ohhhhhao.......
......orrrro........
....oohhhhhaoo......
...ohhohhhhohao.....
...ohhohhhhohao.....
...oaaohhhhoaao.....
....oohhhhhaoo......
....ohhhoohhhao.....
....ohhao.ohhao.....
....oooo...oooo.....""", {'o': '#4a3018', 'h': '#d8b07c', 'p': '#c88870', 'k': '#2a1a14', 'n': '#6a3a2c', 'a': '#a87c4c', 'r': RED[1]})                # a stuffed hare
        c.grid(34, 10, """\
...oo...........
...oooo.........
...ohro.........
.ooohroooo......
.ohhhrrrro..oooo
.ohwwohwworroggo
.ohwwohwwrrrohgo
.ohhhrrrrrrrohgo
.orrrrrrrrrroggo
oooooooooooooooo
.okko.okko.okko.
.okko.okko.okko.
..oo...oo...oo..""", {'o': OUT, 'h': RED[2], 'r': RED[1], 'w': '#f3e9cf', 'g': GRN[2], 'k': MUS[1]})                                                                 # a tin engine
        c.grid(56, 4, """\
...yYyY....
..YyYyYy...
.yYkkkkYy..
.YkKkkKkY..
.yykkkkyY..
..YyYyYy...
...yYgYy...
.....g..gg.
..gg.g.gGg.
..gGgg.gg..
...gggg....
....g......
..ooooooo..
..ohbbbao..
..obwwbao..
..ohbbbao..
...obbao...
...ooooo...""", {'y': '#d8982c', 'Y': '#f4c84c', 'k': '#4a2e1a', 'K': '#6e4a2a', 'g': '#4c6a3a', 'G': '#7a9c56', 'o': '#2c4258', 'h': '#a8c4d8', 'b': '#7396ae', 'a': '#466784', 'w': '#ecf2f2'})                       # a sunflower in a jug
        for i, (K, r_) in enumerate(((TEL, CRM[3]), (PLU, MUS[2]))):                                       # parcels, tied
            x, y = 72 + i * 3, 27 - i * 10
            c.box(x, y - 10, x + 20 - i * 6, y, K[1])
            c.r(x + 1, y - 9, x + 19 - i * 6, y - 9, K[2])
            c.r(x + 9 - i * 3, y - 9, x + 10 - i * 3, y - 1, r_)
            c.r(x + 1, y - 5, x + 19 - i * 6, y - 5, r_)
        c.grid(99, 8, """\
......oo........
.....orro.......
...oorrrroo.....
..orrhrrrrro....
.orrhrrrrrrro...
.orhrrrrrrraro..
.orrrrrrrrraro..
.orrrrrrrraaro..
..orrrrrraaro...
...oorrraaoo....
....oooooooo....
...ohhhhhhao....
...obbbbbbao....
....oooooooo....""".replace('.', '.'), {'o': OUT, 'r': BLU[1], 'h': BLU[2], 'a': BLU[0], 'b': OKB[2]})                          # a globe of blue glass, on its stand
    W.ring_out(c)
    return c


def table():
    """the round table in the middle, for what won't keep: two pies, honey, a bowl of eggs, and a card that says to ask. Canvas 66 x 50, foot (33, 44)"""
    w, h, F = 66, 50, 44
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (17, 45):
        C._post(c, x, 26, F, OKB, 4)
    C._post(c, 31, 28, F - 1, OKB, 4)
    c.on(ell(w, h, 32.5, 20, 29, 10), OUT)
    m = ell(w, h, 32.5, 19, 28, 9.4)
    lo = np.zeros((h, w), bool)                                                                     # a checked cloth, and how far it hangs
    for x in range(5, 61):
        col = np.nonzero(m[:, x])[0]
        if len(col):
            d = col.max() + 8 + (1 if x % 9 in (3, 4, 5) else 0)
            lo[col.max():d + 1, x] = True
            c.px(x, d + 1, OUT)
    c.on(lo, CRM[2])
    c.on(lo & ((xs // 4) % 2 == 0), '#cc6048')
    c.on(lo & (((ys + (xs // 9)) // 4) % 2 == 0), M(CRM[2], '#cc6048', .5))
    c.on(lo & ((xs // 4) % 2 == 0) & (((ys + (xs // 9)) // 4) % 2 == 0), '#a23a30')
    c.on(lo & (xs % 9 > 6), M('#cc6048', OUT, .75))
    c.on(m, CRM[3])
    c.on(m & ((xs // 4) % 2 == 0), '#e0836a')
    c.on(m & ((ys // 3) % 2 == 0), '#ecb8a0')
    c.on(m & ((xs // 4) % 2 == 0) & ((ys // 3) % 2 == 0), '#c8543f')
    for (x, y, f) in ((8, 12, '#a85a24'), (24, 8, '#8a3044')):
        c.on(ell(w, h, x + 7.5, y + 8, 9, 3.6), OUT)
        c.on(ell(w, h, x + 7.5, y + 7, 8, 3), TIN[2])
        c.grid(x, y, "....oooooooo....\n..oohhphhphoo...\n.ohpphbpphbpao..\n.obbbpbbbpbbao..\n..oobbbbbbaoo...\n....oooooooo....", {'o': '#5a2e18', 'h': '#f0c47c', 'b': '#d8984c', 'p': f, 'a': '#8a4a20'})
    for i in range(2):                                                                             # honey
        jar(c, 42 + i * 8, 17 + i, ['#8a5010', '#d8901c', '#f6c04c'], 8, 11)
    c.grid(27, 18, """\
...ooo.ooo....
..owwooewwo...
.oweewowwewo..
oooooooooooooo
ohhhbbbbbbbbao
.ohbbbbbbbbao.
..obbbbbbaao..
...oooooooo...""", {'o': '#3a3034', 'w': '#f6e6d0', 'e': '#e0bc98', 'h': '#a8c4d8', 'b': '#7396ae', 'a': '#466784'})
    c.box(46, 20, 56, 27, CRM[3], OKB[1])
    c.r(48, 22, 54, 22, RED[1])
    c.r(48, 24, 52, 24, IRN[2])
    W.ring_out(c)
    return c


def crate():
    """the crate Caitlyn stocks the low shelves out of (work_f.py puts the tins in): pine slats, a grip cut in the front. Canvas 23 x 17, foot (11, 15)"""
    c = Cv(23, 17)
    c.r(1, 2, 21, 15, OUT); c.r(2, 3, 20, 6, '#3a2416'); c.r(2, 3, 20, 3, '#c8955c'); c.r(2, 4, 2, 14, '#a5764a'); c.r(20, 4, 20, 14, '#7e5432')
    c.r(1, 5, 21, 5, OUT); c.r(2, 6, 20, 9, '#c8955c'); c.r(2, 6, 20, 6, '#e6bd84'); c.r(2, 10, 20, 10, '#7e5432'); c.r(2, 11, 20, 14, '#b98550'); c.r(2, 11, 20, 11, '#d6a66c'); c.r(2, 14, 20, 14, '#8e6038')
    c.r(9, 7, 13, 8, OUT); c.r(3, 8, 3, 8, '#6a4426'); c.r(19, 8, 19, 8, '#6a4426'); c.r(3, 13, 3, 13, '#6a4426'); c.r(19, 13, 19, 13, '#6a4426'); c.r(5, 9, 8, 9, '#a5764a'); c.r(12, 13, 16, 13, '#9a6a3e')
    return c


FEET = {'crate': (11, 15), 'drygoods': (56, 98), 'cloth': (37, 98), 'backbar': (61, 98), 'counter': (56, 60), 'shelves': (56, 66), 'shelves_lamps': (56, 66), 'shelves_wake': (56, 66), 'produce': (52, 68), 'stove': (24, 130), 'stove_n': (24, 130),
        'checkers': (46, 44), 'board': (42, 68), 'tools': (26, 82), 'barrels': (49, 48), 'sacks': (31, 50), 'cat': (20, 20), 'mat': (39, 26), 'seeds': (22, 72), 'display': (62, 43), 'display_gifts': (62, 43), 'table': (33, 44)}
MAKE = {'crate': crate, 'drygoods': drygoods, 'cloth': cloth, 'backbar': backbar, 'counter': counter, 'shelves': gondola, 'shelves_lamps': lambda: gondola(1), 'shelves_wake': lambda: gondola(2), 'produce': produce, 'stove': stove, 'stove_n': lambda: stove(True),
        'checkers': checkers, 'board': board, 'tools': tools, 'barrels': barrels, 'sacks': sacks, 'cat': cat, 'mat': mat, 'seeds': seeds, 'display': display, 'display_gifts': lambda: display(1), 'table': table}
FLAT = ('mat',)
BOX = {'drygoods': (-1.6, -.4, 1.6, 0), 'cloth': (-1.02, -.4, 1.02, 0), 'backbar': (-1.8, -.4, 1.8, 0), 'counter': (-1.6, -.6, 1.6, 0), 'shelves': (-1.56, -.5, 1.56, 0), 'shelves_lamps': (-1.56, -.5, 1.56, 0), 'produce': (-1.5, -.6, 1.5, 0),
       'stove': (-.6, -.5, .6, 0), 'checkers': (-1.3, -.4, 1.3, 0), 'board': (-1.2, -.2, 1.2, 0), 'tools': (-.46, -.4, .46, 0), 'barrels': (-1.4, -.45, 1.4, 0), 'sacks': (-.86, -.4, .86, 0), 'cat': None, 'seeds': (-.4, -.3, .4, 0), 'display': (-1.85, -.4, 1.85, 0), 'display_gifts': (-1.85, -.4, 1.85, 0), 'table': (-.8, -.5, .8, 0)}
# (picture, x, z) in paces from the floor's top left corner
PLACE = [('stove', .95, 1.0), ('drygoods', 3.95, .62), ('cloth', 8.6, .62), ('backbar', 13.95, .62), ('counter', 14, 3.3), ('checkers', 1.6, 3.2), ('shelves', 3.1, 5.6), ('shelves_lamps', 3.1, 7.75), ('produce', 7.35, 5.9), ('seeds', 5.6, 4.2),
         ('barrels', 16.45, 6.95), ('tools', 17.1, 4.5), ('sacks', 16.95, 9.4), ('cat', .72, 5.35), ('table', 11.6, 6.05), ('board', 11, 9.0), ('mat', 9, 10.75), ('display', 3.6, 10.95), ('display_gifts', 14.4, 10.95)]
# ---- what the game wants to know about it (rooms.py): the room's name there and here, who stands where, what lights it
KEY, PIC, PRE = 'store', 'room_coyle', 'coyle_'
WAKE = {'mae': (14, 2.2), 'hollis': (5.4, 8.8), 'silas': (7.1, 8.7), 'abel': (6.2, 8.1), 'gideon': (6.3, 9.5), 'otto': (9.9, 6.3), 'agnes': (3.1, 9.2), 'ida': (11.6, 4), 'ezra': (13.2, 6.3), 'hale': (15.4, 5.2), 'pip': (15.8, 2.2), 'tobias': (15.2, 8.3),
        'june': (9.6, 2), 'cora': (6.7, 3), 'dunn': (7.7, 2.1), 'nell': (4.4, 3.4), 'wes': (12.8, 8.9), 'della': (13.7, 9)}
SPOTS = dict({'behind the till': (14, 2.3), "Everett's crate": (15.3, 2.3), 'the table': (11.6, 6.5), "Caitlyn's drawer": (15.3, 1.7), 'before the counter': (14, 4.1), 'the talk about nine': (13.2, 5.4), 'the corkboard': (11, 10), 'the stairs': (16.95, .7), 'the stove': (.95, 1.6), 'the checkers': (1.6, 3.7),
              'the cat': (.72, 5.9), 'the seeds': (5.6, 4.7), 'the turnips': (7.35, 6.4), 'the barrels': (16.45, 7.4), 'the cloth': (8.6, 1.2), 'the tins': (3.95, 1.2)}, **{'the wake: ' + k: v for k, v in WAKE.items()})
SWAPS = {'wake': {('shelves_lamps', 7): 'shelves_wake'}}
GLOW = [(2.02, -1.85, 0, 190, (255, 200, 116), .62), (9.86, -1.85, 0, 230, (255, 200, 116), .7), (16.1, -1.85, 0, 200, (255, 200, 116), .66), (.95, 1.0, 14, 100, (255, 140, 60), .75), (9, 6.5, 0, 260, (255, 190, 120), .26)]
