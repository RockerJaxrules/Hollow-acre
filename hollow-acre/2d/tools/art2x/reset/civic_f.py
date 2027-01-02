#!/usr/bin/env python3
"""civic_f.py: the two that stand for the county on Main Street. The sheriff's (his office and one cell below, his rooms above) and the town hall, whose clock stopped at two.
The parts are town2_f.py's. Every house: name(lit_=False); lit_ = the night picture, its lamps turned low."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from town2_f import *
from town2_f import _nell                                                                      # noqa: F401  (the kit's names, all of them)
import house3 as H

LIV = ['#321c20', '#56302f', '#7a4840', '#976050', '#b47f66', '#cea187']                 # the sheriff's brick: liver, weathered to rose
LIM = ['#4b474f', '#77706c', '#a0978a', '#c2b8a3', '#dbd2ba', '#efe8d2']                 # limestone
VRD = ['#1f3a3a', '#335852', '#4d7a6c', '#6d9a86', '#96bba2', '#c2d8bd']                 # copper gone green


def bricks(c, k, R, seed, course=5, wd=11):
    """courses of brick: most of them one colour, a few burnt darker, a few paler, in twos and threes"""
    h, w = k.shape
    rng = np.random.default_rng(seed)
    f = nz(w, h, 17, seed) + .5 * nz(w, h, 6, seed + 1)
    c.on(k, R[1])
    ys = np.nonzero(k.any(1))[0]
    for i, y in enumerate(range(ys[0], ys[-1] + 1, course)):
        x = -int(rng.integers(0, 3)) - (wd // 2 if i % 2 else 0)
        while x < w:
            q = f[min(h - 1, y + 1), min(w - 1, max(0, x + wd // 2))]
            t = 4 if q > .62 else 2 if q < -.62 else 3
            if rng.random() < .05:
                t = max(1, t - 1)
            c.r(x, y, x + wd - 2, y + course - 2, R[t], k)
            c.r(x, y, x + wd - 3, y, R[min(5, t + 1)] if q > .1 and rng.random() < .34 else R[t], k)
            x += wd


def dunn(lit_=False):
    """the sheriff's: a square brick front with a star on it, a stone cell at its side, a blue lamp over the door. Canvas 260 x 250, foot (130, 238)"""
    return tidy(_dunn, lit_, 74)


def _dunn(lit_):
    w, h, cx, Gd = 260, 250, 130, 237
    c = Cv(w, h)
    ys, xs = grid(w, h)
    CR = CRM + [CRM[4]]
    a, z, top, fl = 26, 178, 66, 152
    mx = (a + z) // 2
    chimney(c, 144, 164, 24, 70, LIM, 301, brick=True)
    k = rect(w, h, 144, 24, 164, 70)
    bricks(c, k, LIV, 301)
    H.turn(c, k, 164, 9, 911, course=6, d=.9)
    shade(c, k & (ys < 28), .7)
    # the cell: one room of big stone, a flat roof
    b0, b1, bt = z, 236, 166
    k = rect(w, h, b0, bt, b1, Gd)
    S3.rubble(c, k, FLD, 302, course=11)
    H.turn(c, k, b1, 12, 955, course=11)
    shade(c, k & (xs < b0 + 9) & (ys > bt + 6), .66)
    c.r(b1 + 1, bt, b1 + 1, Gd, OUT)
    c.box(b0 - 2, bt - 8, b1 + 4, bt, FLD[3])
    c.r(b0 - 1, bt - 7, b1 + 3, bt - 7, FLD[5])
    c.r(b0 - 1, bt - 1, b1 + 3, bt - 1, FLD[1])
    shade(c, k & (ys < bt + 7), .64)
    # the front: brick, its top stepped up to the star
    k = rect(w, h, a, top, z, Gd)
    k |= rect(w, h, a + 24, top - 14, z - 24, top)
    k |= rect(w, h, a + 48, top - 28, z - 48, top)
    bricks(c, k, LIV, 303)
    H.turn(c, k, z, 16, 967, course=6)
    c.on(W.dil(k) & ~k & (ys <= Gd), OUT) if hasattr(W, 'dil') else None
    c.r(a - 1, top, a - 1, Gd, OUT)
    c.r(z + 1, top, z + 1, Gd, OUT)
    for (x0, x1, y) in ((a - 3, a + 24, top), (z - 24, z + 3, top), (a + 21, a + 48, top - 14), (z - 48, z - 21, top - 14), (a + 45, z - 45, top - 28)):       # the coping
        c.box(x0, y - 11, x1, y, LIM[3])                                                                   # you see the top of the wall as well as its face
        c.r(x0 + 1, y - 10, x1 - 1, y - 5, LIM[4])
        c.r(x0 + 1, y - 10, x1 - 1, y - 10, LIM[5])
        c.r(x0 + 1, y - 5, x1 - 1, y - 5, LIM[5])
        c.r(x0 + 1, y - 1, x1 - 1, y - 1, LIM[1])
        shade(c, k & (ys > y) & (ys <= y + 4) & (xs >= x0) & (xs <= x1), .66)
    for x in (a + 23, a + 47):
        y = top - 14 if x == a + 23 else top - 28
        c.r(x, y, x, y + 8, OUT)
        c.r(w - 1 - (w - 1 - (a + z - x)), y, a + z - x, y + 8, OUT)
    # the star, in a round of stone
    sy = top + 2
    k2 = ell(w, h, mx, sy, 18.5, 18.5)
    c.on(k2, OUT)
    k2 = ell(w, h, mx, sy, 17.4, 17.4)
    c.on(k2, LIM[3])
    c.on(k2 & (xs - mx + ys - sy < -13), LIM[5])
    c.on(k2 & (xs - mx + ys - sy > 14), LIM[2])
    k2 = ell(w, h, mx, sy, 14, 14)
    c.on(k2, SBL[1])
    c.on(k2 & (xs - mx + ys - sy < -12), SBL[0])
    pts = [(mx + 12.4 * np.sin(q * np.pi / 5) * (1 if q % 2 == 0 else .42), sy + .5 - 12.4 * np.cos(q * np.pi / 5) * (1 if q % 2 == 0 else .42)) for q in range(10)]
    st = poly(w, h, pts)
    c.on(st, T.GLD[2])
    c.on(st & (xs < mx) & (ys < sy + 3), T.GLD[3])
    c.on(st & (xs > mx) & (ys > sy), T.GLD[1])
    # his rooms: his own window with the curtains drawn half, Wes's with a pennant
    for i, x0 in enumerate((44, 128)):
        win(c, x0, 95, x0 + 32, 127, CR, lit_, bars=(2, 1), curtain=[OUT, SBL[2], SBL[4], '#dfe6df'] if i == 0 else None)
        c.box(x0 - 7, 83, x0 + 39, 91, LIM[3])                                                          # a stone lintel
        c.r(x0 - 6, 84, x0 + 38, 84, LIM[5])
        c.r(x0 - 6, 90, x0 + 38, 90, LIM[1])
        c.r(x0 + 13, 83, x0 + 19, 91, LIM[4])
        c.r(x0 + 12, 83, x0 + 12, 91, LIM[1])
        c.r(x0 + 20, 83, x0 + 20, 91, LIM[1])
    q = lambda v: M(v, DIM[2], .45) if lit_ else v                                                        # a blind, let down crooked, its ring on a string
    g = (rect(w, h, 128, 95, 137, 127) | rect(w, h, 140, 95, 148, 127) | rect(w, h, 151, 95, 160, 127))
    for x in range(128, 161):
        y = 104 + (x - 128) // 9
        c.r(x, 95, x, y, q('#a8443a'), g)
        c.r(x, 95, x, 96, q('#7c2f2e'), g)
        c.px(x, y, q('#6a2828'), g)
        c.px(x, y - 1, q('#c4604c'), g)
    # the belt between the floors, his trade on it
    c.box(a - 3, fl - 14, z + 3, fl, LIM[3])
    c.r(a - 2, fl - 13, z + 2, fl - 13, LIM[5])
    c.r(a - 2, fl - 1, z + 2, fl - 1, LIM[1])
    c.r(a - 2, fl - 2, z + 2, fl - 2, LIM[2])
    n = T.width('SHERIFF')
    c.box(mx - n // 2 - 6, fl - 15, mx + n // 2 + 6, fl + 1, SBL[1])
    c.r(mx - n // 2 - 5, fl - 14, mx + n // 2 + 5, fl - 14, SBL[3])
    c.r(mx - n // 2 - 5, fl, mx + n // 2 + 5, fl, SBL[0])
    T.word(c, mx - n // 2, fl - 10, 'SHERIFF', CRM[4], SBL[0])
    shade(c, k & (ys > fl) & (ys < fl + 6), .66)
    # the office: one broad window, his hat on its peg and the lamp on the desk
    x0, x1, y0, y1 = 42, 94, 176, 210
    win(c, x0, y0, x1, y1, CR, lit_, bars=(0, 0))
    ins = lambda v: M(v, '#c98a44', .3) if lit_ else M(v, GLS[1], .42)
    if lit_:                                                                                              # one lamp, low, on the desk: he doesn't sleep much
        c.grid(x0 + 34, y1 - 17, "....ooooo....\n...oGGGGGo...\n..oGgggggGo..\n.oooooooooooo\n...yYYYYYy...\n....yYYYy....\n......o......\n......o......\n....ooooo....", {'o': OUT, 'G': '#3f7a58', 'g': '#5f9a70', 'y': '#fbd27a', 'Y': '#fff0b4'})
    else:
        c.grid(x0 + 34, y1 - 17, "....ooooo....\n...oGGGGGo...\n..oGgggggGo..\n.oooooooooooo\n.............\n.............\n......o......\n......o......\n....ooooo....", {'o': ins(OUT), 'G': ins('#3f7a58'), 'g': ins('#6fae84')})
    c.r(x0, y1 - 8, x1, y1 - 7, ins(OAK[4]))
    c.r(x0, y1 - 6, x1, y1, ins(OAK[2]))
    c.grid(x0 + 6, y1 - 12, ".pppppp..\npppppppp.\nqqqqqqqqq\npppppppp.", {'p': ins('#e8dcc0'), 'q': ins('#b9a888')})                        # papers, more than he'll read
    c.grid(x0 + 9, y0 + 8, "......o......\n....hhhhh....\n....hhHhh....\n....bbbbb....\n.hhhhhhhhhhh.\n..hhhhhhhhh..\n......o......\n......o......\n......o......\n......o......\n......o......\n......o......", {'o': ins(IRN[4]), 'h': ins('#8a6a48'), 'H': ins('#a98a62'), 'b': ins('#3a2a22')})
    for x in (x0 + 17, x0 + 35):
        c.r(x, y0, x + 1, y1, CRM[3])
        c.r(x + 1, y0, x + 1, y1, CRM[1])
    c.r(x0, y0 + 5, x1, y0 + 6, CRM[3])
    c.r(x0, y0 + 6, x1, y0 + 6, CRM[1])
    c.box(x0 - 7, y0 - 12, x1 + 7, y0 - 4, LIM[3])
    c.r(x0 - 6, y0 - 11, x1 + 6, y0 - 11, LIM[5])
    c.r(x0 - 6, y0 - 5, x1 + 6, y0 - 5, LIM[1])
    # the door, and the blue lamp over it
    door(c, cx, Gd - 5, 26, 54, SBL, CR, lit_, 'office')
    c.r(cx - 1, fl + 1, cx + 1, fl + 4, IRN[1])
    c.grid(cx - 6, fl + 3, "....ooooo....\n...oiiiiio...\n..ooooooooo..\n..obBBBBbbo..\n..oBwwBBbbo..\n..oBwBBBbbo..\n...oBBBbbo...\n....ooooo....\n......i......",
           {'o': OUT, 'i': IRN[3], 'b': '#3d7fb0' if lit_ else '#2f5f8c', 'B': '#8fd0ee' if lit_ else '#4f8cb8', 'w': '#e8fbff' if lit_ else '#bfe0ee'})
    # the board beside it: three that are looked for, one of them for a long time
    c.box(151, 172, 173, 208, OAK[3])
    c.r(152, 173, 172, 173, OAK[5])
    c.box(153, 175, 171, 206, BRN[2])
    for (x, y, p, n_) in ((155, 177, '#c9b27c', 3), (163, 179, '#efe6cc', 2), (156, 192, '#efe6cc', 3)):
        c.r(x, y, x + 6, y + 10, p)
        c.r(x, y + 10, x + 6, y + 10, M(p, OUT, .35))
        c.r(x + 2, y + 2, x + 4, y + 5, M(p, OUT, .6))
        c.r(x + 1, y + 7, x + 1 + n_, y + 7, M(p, OUT, .45))
        c.px(x + 3, y, RED[3])
    c.r(165, 195, 169, 200, M(BRN[2], BRN[4], .4))                                                       # and where one was taken down
    c.px(167, 193, IRN[4])
    # the cell's window
    x0, y0 = 196, 184
    c.box(x0 - 4, y0 - 4, x0 + 22, y0 + 20, FLD[4])
    c.r(x0 - 3, y0 - 3, x0 + 21, y0 - 3, FLD[5])
    c.r(x0 - 3, y0 + 19, x0 + 21, y0 + 19, FLD[1])
    c.box(x0 - 1, y0 - 1, x0 + 19, y0 + 17, DRK)
    for x in range(x0 + 2, x0 + 19, 5):
        c.r(x, y0, x + 1, y0 + 16, IRN[2])
        c.r(x, y0, x, y0 + 16, IRN[4])
    footing(c, a, z, Gd - 6, Gd, STN, 304)
    step(c, cx - 19, cx + 19, Gd - 5, 1, STN, 6)
    W.ring_out(c)
    # Wes's bicycle
    t = Cv(w, h)
    for x in (193, 222):
        k = ell(w, h, x, Gd - 10, 11, 11) & ~ell(w, h, x, Gd - 10, 8.6, 8.6)
        t.on(k, IRN[0])
        t.on(k & (xs + ys < x + Gd - 14), IRN[2])
        for d in range(-8, 9):
            t.px(x + d, Gd - 10, IRN[3])
            t.px(x, Gd - 10 + d, IRN[3])
        t.r(x - 1, Gd - 11, x + 1, Gd - 9, IRN[4])
    R_ = [RED[1], RED[2], RED[3], RED[4]]

    def bar(p, q, col):
        n_ = int(max(abs(q[0] - p[0]), abs(q[1] - p[1])))
        for i in range(n_ + 1):
            x, y = p[0] + (q[0] - p[0]) * i / n_, p[1] + (q[1] - p[1]) * i / n_
            t.r(int(round(x)), int(round(y)), int(round(x)) + 1, int(round(y)) + 1, col)
    for p, q, col in (((193, Gd - 10), (201, Gd - 23), R_[1]), ((193, Gd - 10), (205, Gd - 10), R_[1]), ((205, Gd - 10), (200, Gd - 25), R_[2]), ((201, Gd - 23), (217, Gd - 24), R_[3]),
                      ((205, Gd - 10), (217, Gd - 22), R_[2]), ((222, Gd - 10), (216, Gd - 29), IRN[3])):
        bar(p, q, col)
    t.r(195, Gd - 27, 204, Gd - 26, OAK[1])
    t.r(196, Gd - 28, 203, Gd - 28, OAK[3])
    t.r(213, Gd - 31, 219, Gd - 30, IRN[3])
    t.r(219, Gd - 30, 220, Gd - 27, OAK[1])
    t.r(204, Gd - 11, 207, Gd - 8, IRN[2])
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a, 108)
    S.under(c, Gd + 1, 152, b1)
    S.shrub(c, 38, Gd + 2, 12, 12, 305)
    weeds(c, Gd + 3, ((56, 70), (84, 98), (158, 172), (208, 214), (230, 240)), 306)
    return c


def hall(lit_=False):
    """the town hall: limestone, a copper roof gone green, four columns, and the tower whose clock stopped at two. Canvas 372 x 340, foot (186, 326)"""
    return tidy(_hall, lit_, 74)


def ashlar(c, k, R, seed, course=9, wd=19):
    """cut stone: big quiet blocks, the joints only a shade darker"""
    h, w = k.shape
    f = nz(w, h, 40, seed)
    rng = np.random.default_rng(seed)
    c.on(k, R[3])
    ys_ = np.nonzero(k.any(1))[0]
    for i, y in enumerate(range(ys_[0], ys_[-1] + 1, course)):
        x = -(wd // 2 if i % 2 else 0)
        while x < w:
            q = f[min(h - 1, y + 4), min(w - 1, max(0, x + wd // 2))]
            if q > .55:
                c.r(x, y, x + wd - 1, y + course - 1, R[4], k)
            c.r(x, y, x + wd - 2, y, R[4] if q <= .55 else R[5], k)
            c.r(x + wd - 1, y, x + wd - 1, y + course - 1, R[2], k)
            if rng.random() < .10:                                                                       # a stain, a chipped corner
                c.r(x, y + course - 3, x + 4, y + course - 2, R[2], k)
            x += wd
        c.r(0, y + course - 1, w, y + course - 1, R[2], k)


def column(c, cx_, y0, y1, r, R):
    """a round column with its base and its cap: lit on the left, a quarter of it in shade"""
    c.box(cx_ - r - 3, y0, cx_ + r + 3, y0 + 5, R[4])
    c.r(cx_ - r - 2, y0 + 4, cx_ + r + 2, y0 + 4, R[2])
    c.box(cx_ - r - 3, y1 - 6, cx_ + r + 3, y1, R[3])
    c.r(cx_ - r - 2, y1 - 5, cx_ + r + 2, y1 - 5, R[5])
    c.r(cx_ - r - 1, y0 + 6, cx_ + r + 1, y1 - 7, OUT)
    ramp = [4, 5, 5, 4, 4, 3, 3, 2, 2, 1]
    for i, x in enumerate(range(cx_ - r, cx_ + r + 1)):
        c.r(x, y0 + 6, x, y1 - 7, R[ramp[min(9, i * 10 // (2 * r + 1))]])
    c.r(cx_ - r, y0 + 6, cx_ + r, y0 + 8, R[2])


def _hall(lit_):
    w, h, cx, Gd = 372, 340, 186, 325
    c = Cv(w, h)
    ys, xs = grid(w, h)
    CR = CRM + [CRM[4]]
    a, z, ev = 28, 344, 188
    base = Gd - 22                                                                                        # the plinth: everything stands four steps up
    # the walls
    k = rect(w, h, a, ev, z, base)
    ashlar(c, k, LIM, 321)
    H.turn(c, k, z, 20, 963, course=8)
    c.r(a - 1, ev, a - 1, base, OUT)
    c.r(z + 1, ev, z + 1, base, OUT)
    for x, r_ in ((a, False), (z - 9, True)):                                                              # quoins
        for i, y in enumerate(range(ev + 9, base - 8, 9)):
            q = 9 if i % 2 else 13
            x0 = x if not r_ else z - q
            c.r(x0, y, x0 + q, y + 8, LIM[5 if not r_ else 3])
            c.r(x0, y + 8, x0 + q, y + 8, LIM[1])
            c.r(x0 + q if not r_ else x0, y, x0 + q if not r_ else x0, y + 8, LIM[2 if not r_ else 1])
    # the roof: copper in long sheets, green, brown still where the rain doesn't reach
    rf = poly(w, h, [(64, 132), (308, 132), (356, ev), (16, ev)])
    f = nz(w, h, 34, 322)
    c.on(rf, VRD[3])
    c.on(rf & (f > .7), VRD[4])
    c.on(rf & (f < -.75), VRD[2])
    c.on(rf & (ys > ev - 9), VRD[2])
    n = 22
    for i in range(n + 1):                                                                                # the standing seams, fanning out
        xt, xb = 64 + (308 - 64) * i / n, 16 + (356 - 16) * i / n
        for y in range(132, ev + 1):
            x = int(round(xt + (xb - xt) * (y - 132) / (ev - 132)))
            c.px(x, y, VRD[5] if i < n * .7 else VRD[4], rf)
            c.px(x + 1, y, VRD[1], rf)
    rng = np.random.default_rng(323)
    for i in range(16):                                                                                   # a few streaks under the seams
        x = int(rng.integers(40, 330)); y = int(rng.integers(150, 176)); q = int(rng.integers(6, 16))
        c.r(x, y, x, y + q, VRD[4] if i % 3 else VRD[1], rf)
    c.on(rf & ~np.roll(rf, 1, 0), VRD[5])
    c.on(Y.edge(rf), OUT)
    c.box(58, 128, 314, 133, VRD[4])
    c.r(59, 129, 313, 129, VRD[5])
    c.r(59, 132, 313, 132, VRD[2])
    # the tower
    t0, t1, ty = cx - 31, cx + 31, 74
    k = rect(w, h, t0, ty, t1, 178)
    ashlar(c, k, LIM, 324, course=9, wd=15)
    H.turn(c, k, t1, 14, 903, course=9)
    c.r(t0 - 1, ty, t0 - 1, 178, OUT)
    c.r(t1 + 1, ty, t1 + 1, 178, OUT)
    c.box(t0 - 5, ty - 7, t1 + 5, ty, LIM[4])
    c.r(t0 - 4, ty - 6, t1 + 4, ty - 6, LIM[5])
    c.r(t0 - 4, ty - 1, t1 + 4, ty - 1, LIM[1])
    shade(c, k & (ys < ty + 6), .66)
    c.box(t0 - 3, 130, t1 + 3, 135, LIM[3])
    c.r(t0 - 2, 131, t1 + 2, 131, LIM[5])
    c.r(t0 - 2, 134, t1 + 2, 134, LIM[1])
    # the bell's room over it, open on its arches; a cap of the same copper
    b0, b1, bt = cx - 22, cx + 22, 36
    k = rect(w, h, b0, bt, b1, ty - 8)
    c.on(k, LIM[3])
    H.turn(c, k, b1, 10, 917, course=8)
    c.r(b0 - 1, bt, b0 - 1, ty - 8, OUT)
    c.r(b1 + 1, bt, b1 + 1, ty - 8, OUT)
    for x in (cx - 11, cx + 10):
        q = rect(w, h, x - 6, bt + 12, x + 6, ty - 8) | ell(w, h, x, bt + 12, 6.6, 6.6)
        c.on(W.dil(q) if hasattr(W, 'dil') else q, OUT)
        c.on(q, '#232236')
        for y in range(bt + 14, ty - 9, 4):                                                                # slats, against the bats
            c.r(x - 6, y, x + 6, y + 1, LIM[1], q)
            c.r(x - 6, y, x + 6, y, LIM[2], q)
    c.box(b0 - 4, bt - 5, b1 + 4, bt, LIM[4])
    c.r(b0 - 3, bt - 4, b1 + 3, bt - 4, LIM[5])
    c.r(b0 - 3, bt - 1, b1 + 3, bt - 1, LIM[1])
    k = ell(w, h, cx, bt - 5, 23, 20) & (ys < bt - 5)
    c.on(k, VRD[3])
    c.on(k & (xs < cx - 6) & (ys > bt - 22), VRD[4])
    c.on(k & (xs > cx + 9), VRD[2])
    c.on(k & (xs > cx + 16), VRD[1])
    for d in (-13, -5, 5, 13):                                                                            # its ribs
        for y in range(bt - 24, bt - 5):
            q = np.sqrt(max(0, 1 - ((bt - 5 - y) / 20) ** 2))
            c.px(int(round(cx + d * q * 1.05)), y, VRD[5] if d < 0 else VRD[1], k)
    c.on(Y.edge(k), OUT)
    c.r(cx - 1, 6, cx + 1, bt - 24, IRN[3])
    c.r(cx - 1, 6, cx - 1, bt - 24, IRN[5] if len(IRN) > 5 else IRN[4])
    c.grid(cx - 3, 3, ".ooooo.\n.oggdo.\n.oggdo.\n.ooooo.", {'o': OUT, 'g': T.GLD[3], 'd': T.GLD[1]})
    # the clock: two, and it has been two for a good while
    fy = 104
    k = ell(w, h, cx, fy, 23.5, 23.5)
    c.on(k, OUT)
    k = ell(w, h, cx, fy, 22.4, 22.4)
    c.on(k, VRD[3])
    c.on(k & (xs - cx + ys - fy < -16), VRD[5])
    c.on(k & (xs - cx + ys - fy > 17), VRD[1])
    k = ell(w, h, cx, fy, 19, 19)
    c.on(k, OUT)
    k = ell(w, h, cx, fy, 18, 18)
    face = '#d9c48c' if lit_ else '#efe6cb'
    c.on(k, face)
    c.on(k & ((xs - cx - 2) ** 2 + (ys - fy - 2) ** 2 > 17.4 ** 2), M(face, OUT, .28))
    for q in range(12):
        x, y = cx + 14.6 * np.sin(q * np.pi / 6), fy - 14.6 * np.cos(q * np.pi / 6)
        x, y = int(round(x)), int(round(y))
        if q % 3 == 0:
            c.r(x - 1, y - 1, x + 1, y + 1, '#3a2c2a')
        else:
            c.r(x, y, x, y, '#5a4438')
            c.px(x + 1, y, '#5a4438')
    for i in range(0, 12):                                                                                 # the long hand at twelve, the short one at two
        c.r(cx - 1 + (i > 9), fy - i, cx + 1 - (i > 9), fy - i, '#2a1e1f')
    for i in range(0, 20):
        x, y = cx + i * .45 * np.sin(np.pi / 3), fy - i * .45 * np.cos(np.pi / 3)
        c.r(int(round(x)), int(round(y)) - 1, int(round(x)) + 1, int(round(y)) + 1, '#2a1e1f')
    c.r(cx - 1, fy - 1, cx + 1, fy + 1, T.GLD[2])
    # a cornice under the eave
    eave(c, 14, 358, ev, [LIM[0], LIM[1], LIM[2], LIM[4], LIM[5]], rect(w, h, a, ev, z, base), deep=9)
    # two tall windows a side, a stone over each
    for i, x0 in enumerate((43, 83, 265, 305)):
        x1 = x0 + 24
        win(c, x0, 220, x1, 270, CR, False, bars=(1, 2))
        c.box(x0 - 6, 206, x1 + 6, 215, LIM[4])
        c.r(x0 - 5, 207, x1 + 5, 207, LIM[5])
        c.r(x0 - 5, 214, x1 + 5, 214, LIM[1])
        c.box(x0 + 9, 203, x0 + 15, 215, LIM[5])
        c.r(x0 + 14, 204, x0 + 14, 214, LIM[2])
        q = rect(w, h, x0, 220, x1, 270)
        c.r(x0, 220, x1, 229, M('#4f6f5a', GLS[1], .25), q & ~(np.abs(xs - x0 - 12) < 2))                     # green blinds, let down to different heights
        if i in (1, 2):
            c.r(x0, 230, x1, 234, M('#4f6f5a', GLS[1], .25), q & ~(np.abs(xs - x0 - 12) < 2))
        y = 229 if i not in (1, 2) else 234
        c.r(x0, y, x1, y, '#2c4038', q & ~(np.abs(xs - x0 - 12) < 2))
    # the porch: its back wall in shade, the doors, the columns, the gable over them
    p0, p1 = cx - 60, cx + 60
    k = rect(w, h, p0, 212, p1, base)
    shade(c, k, .62)
    door(c, cx - 13, base, 24, 66, GRN, CR, False, 'panel')
    door(c, cx + 12, base, 24, 66, GRN, CR, False, 'panel', hand=-1)
    c.r(cx - 1, base - 66, cx, base - 1, OUT)
    c.box(cx - 30, base - 90, cx + 30, base - 71, CRM[3])                                                    # a fan of glass over the doors
    c.r(cx - 29, base - 89, cx + 29, base - 89, CRM[4])
    q = rect(w, h, cx - 26, base - 86, cx + 26, base - 74)
    c.on(q, OUT)
    q = rect(w, h, cx - 25, base - 85, cx + 25, base - 75)
    c.on(q, GLS[1])
    c.on(q & (np.abs(xs + ys - cx - base + 72) < 5), GLS[2])
    for d in (-17, -9, 0, 9, 17):
        c.r(cx + d, base - 85, cx + d, base - 75, CRM[2])
    c.box(cx + 33, base - 46, cx + 45, base - 30, CRM[4])                                                    # the hours, on a card: nine to three
    c.r(cx + 35, base - 43, cx + 43, base - 43, RED[2])
    for y in (base - 40, base - 37, base - 34):
        c.r(cx + 35, y, cx + 42 - (y % 2), y, '#6a5a52')
    # the plinth and the steps, right across
    footing(c, a - 4, z + 4, base, Gd, LIM[:3] + LIM[2:5], 325)
    c.r(a - 5, base, z + 5, base, OUT)
    c.r(a - 4, base + 1, z + 4, base + 2, LIM[4])
    for i in range(4):
        y = base + 1 + i * 6
        c.box(p0 - 10 - i * 5, y - 1, p1 + 10 + i * 5, y + 5, LIM[3 if i else 4])
        c.r(p0 - 9 - i * 5, y, p1 + 9 + i * 5, y + 1, LIM[5])
        c.r(p0 - 9 - i * 5, y + 4, p1 + 9 + i * 5, y + 4, LIM[1])
        c.r(cx - 24, y, cx + 22, y, LIM[3])                                                                 # worn where everybody goes up
    for x in (p0 + 4, p0 + 23, p1 - 23, p1 - 4):
        column(c, x, 212, base, 6, LIM)
    gb = Cv(w, h)
    gb.r(p0 - 9, 196, p1 + 9, 212, LIM[3])
    gb.r(p0 - 9, 196, p1 + 9, 196, LIM[5])
    gb.r(p0 - 9, 211, p1 + 9, 212, LIM[1])
    k = poly(w, h, [(p0 - 12, 196), (p1 + 12, 196), (cx, 154)])
    gb.on(k, LIM[2])
    k2 = poly(w, h, [(p0 + 8, 192), (p1 - 8, 192), (cx, 163)])
    gb.on(k2, LIM[3])
    gb.on(k2 & (ys < 163 + np.abs(xs - cx) * .56 + 5), LIM[1])
    for q in range(74):
        for s_ in (-1, 1):
            x, y = cx + s_ * q, 153 + int(q * .583)
            if y > 190:
                continue
            gb.r(x, y, x, y + 6, LIM[4 if s_ < 0 else 3])
            gb.px(x, y, LIM[5 if s_ < 0 else 4])
            gb.px(x, y + 6, LIM[1])
    gb.r(p0 - 13, 193, p1 + 13, 196, LIM[4])
    gb.r(p0 - 13, 193, p1 + 13, 193, LIM[5])
    gb.r(p0 - 13, 196, p1 + 13, 196, LIM[1])
    gb.grid(cx - 10, 173, "..........k..........\n.........kKk.........\n........kKKkd........\n.g......kKkKd......g.\n.gg.....KkKkd.....gg.\n.ggg....kKkKd....ggd.\n..ggg...KkKkd...ggd..\n...ggg..kKkKd..ggd...\n....ggg.KkKkd.ggd....\n.....gggkKkKdggd.....\n......gggKkdggd......\n.......gggdggd.......\n.........ggd.........\n.........gd..........",
            {'g': VRD[4], 'd': VRD[1], 'k': T.GLD[2], 'K': T.GLD[1]})                                          # an ear of corn in its leaves: what the county was built on
    W.ring_out(gb)
    c.over(gb)
    T.word(c, cx - T.width('TOWN HALL') // 2, 200, 'TOWN HALL', LIM[0], LIM[5])
    # a lamp each side of the steps, on its own stone
    for i, x in enumerate((p0 - 30, p1 + 30)):
        t = Cv(w, h)
        t.r(x - 7, base + 2, x + 7, Gd, LIM[3])
        t.r(x - 7, base + 2, x + 7, base + 3, LIM[5])
        t.r(x + 4, base + 4, x + 7, Gd, LIM[2])
        t.r(x - 3, base - 3, x + 3, base + 1, IRN[3])
        t.r(x - 3, base - 3, x + 3, base - 3, IRN[4])
        W.ring_out(t)
        c.over(t)
        on = lit_ and i == 0
        c.grid(x - 6, base - 18, "......o......\n.....oio.....\n...ooiiioo...\n..oiiiiiiio..\n..ooooooooo..\n..oabbbbaao..\n..oabccbaao..\n..oabccbaao..\n..oabccbaao..\n..oabbbbaao..\n..oaabbaaao..\n...oaaaaao...\n...ooooooo...\n....oiiio....",
               {'o': OUT, 'i': IRN[3], 'a': '#e9a53c' if on else '#7d8f98', 'b': '#fbd27a' if on else '#a9bcc0', 'c': '#fff0b4' if on else '#d6e2dc'})
    W.ring_out(c)
    S.under(c, Gd + 1, a - 4, p0 - 28)
    S.under(c, Gd + 1, p1 + 28, z + 4)
    for (x, rx, hi, sd) in ((40, 13, 14, 326), (64, 12, 11, 327), (86, 13, 13, 328), (290, 13, 13, 329), (312, 12, 11, 330), (334, 13, 14, 331)):
        S.shrub(c, x, Gd + 2, rx, hi, sd)
    return c


FEET = {'hall': (186, 326), 'sheriff': (130, 238)}
MAKE = {'hall': hall, 'sheriff': dunn}
