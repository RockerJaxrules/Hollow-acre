#!/usr/bin/env python3
"""wick_f.py: Wickham, over the river: the Lantern Inn, the surgery, the print shop, the Kerrigans', Iris's, the chapel; and Moss's hut in the Fen and Greyfield Rest.
A marsh town is built of what the marsh gives: tar, reed, plaster, silver boards, clay tiles brought up by boat. One art px to one game px, 32 to a pace, light from the upper left."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from town2_f import *
from homes_f import PLA, TAR, THA, thatch
from civic_f import VRD
from road_f import text, wide
import house3 as H
GRN_ = ['#1c3330', '#2c4d46', '#3f6a5e', '#5a8a78', '#86ae98', '#b8d2bc']

TIL = ['#48231f', '#76392b', '#a05539', '#bf744a', '#d99762', '#efbd8a']                 # clay tiles
TIM = ['#1d1719', '#33282a', '#4a3a38', '#665149', '#87705f', '#a89078']                 # tarred oak
SIL = ['#2f3038', '#4c4e56', '#6d7074', '#8f9390', '#b1b4aa', '#d2d2c2']                 # boards gone silver
LIL = ['#2c2740', '#4a4362', '#6c6486', '#9189a6', '#b8b0c4', '#dcd5de']                 # Iris's shingles
MNT = ['#24403c', '#37635a', '#548a7c', '#7db09f', '#abd0bd', '#d5e8d6']                 # the surgery's green
CR = CRM + [CRM[4]]


def pantiles(c, k, seed, tone, R=TIL):
    shingles(c, k, R, seed, tone, course=7, wide=(6, 7, 8), worn=.07)


def lamp2(c, x, y, lit_, red=False):
    """the same, symmetric: 11 x 18"""
    a, b, d = ('#e07f2a', '#f6bb52', '#fff3c2') if lit_ else ('#70848a', '#94a6a8', '#c4d0ca')
    if red:
        a, b, d = ('#e0301e', '#ff5a3a', '#ffc0a0') if lit_ else ('#8a2424', '#c23a30', '#ec8a72')
    c.grid(x - 5, y, "....ooo....\n....o.o....\n....ooo....\n...oihio...\n..oihiiio..\n.ooooooooo.\n.oaaoaoaao.\n.oabobobao.\n.obdodobbo.\n.obdodobbo.\n.oabobobao.\n.oaaoaoaao.\n.ooooooooo.\n..oihiiio..\n...ooooo...",
           {'o': OUT, 'i': IRN[2], 'h': IRN[4], 'a': a, 'b': b, 'd': d})


def frame(c, x0, y0, x1, y1, R=TIM, wd=6):
    """one timber, straight, (x0, y0) to (x1, y1) being the middle of its ends"""
    n = int(max(abs(x1 - x0), abs(y1 - y0))) or 1
    P_ = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    flat = abs(x1 - x0) >= abs(y1 - y0)
    for o in (1, 0):
        for (x, y) in P_:
            x, y = int(round(x)), int(round(y))
            if flat:
                if o:
                    c.r(x, y - wd // 2 - 1, x, y + wd // 2, OUT)
                else:
                    c.r(x, y - wd // 2, x, y + wd // 2 - 1, R[2])
                    c.px(x, y - wd // 2, R[4])
                    c.px(x, y + wd // 2 - 1, R[1])
            else:
                if o:
                    c.r(x - wd // 2 - 1, y, x + wd // 2, y, OUT)
                else:
                    c.r(x - wd // 2, y, x + wd // 2 - 1, y, R[2])
                    c.px(x - wd // 2, y, R[4])
                    c.px(x + wd // 2 - 1, y, R[1])


def plaster(c, k, seed, x1, R=PLA):
    ys, xs = grid(c.w, c.h)
    f = nz(c.w, c.h, 24, seed)
    c.on(k, R[4])
    c.on(k & (f > .65), R[5])
    c.on(k & (f < -.85), R[3])
    c.on(k & (xs > x1), R[3])
    c.on(k & (xs > x1) & (f < -.5), R[2])


def rakes(c, cx, top, hw, R, trim, thick=5):
    """the two edges of a gable at 45 degrees, tiled over: top = the row of its point"""
    for q in range(hw + 1):
        for s_ in (-1, 1):
            x, y = cx + s_ * q, top + q
            c.r(x, y - 1, x, y + thick + 4, OUT)
            c.r(x, y, x, y + thick - 2, R[4 if s_ < 0 else 2])
            c.px(x, y, R[5 if s_ < 0 else 3])
            c.r(x, y + thick - 1, x, y + thick + 3, trim[4 if s_ < 0 else 2])


def roof(c, pts, R, seed, y0, tilt=(3.7, 170, 95), course=8, wide_=(7, 9, 11, 13)):
    k = poly(c.w, c.h, pts)
    xa = min(p[0] for p in pts)
    shingles(c, k, R, seed, lambda x, y: tilt[0] - (x - xa) / tilt[1] - (y - y0) / tilt[2], course=course, wide=wide_)
    c.on(Y.edge(k), OUT)
    return k


def ridge(c, x0, x1, y, R):
    c.r(x0, y - 2, x1, y + 2, OUT)
    c.r(x0 + 1, y - 1, x1 - 1, y + 1, R[4])
    c.r(x0 + 1, y - 1, x1 - 1, y - 1, R[5])
    c.r(x0 + 1, y + 1, x1 - 1, y + 1, R[2])


def bay(c, cx, y0, y1, hw, R, lit_, seed, roofR, curtain=None, panes=3):
    """a bay window that stands out from the wall: a panelled foot, its glass in little panes, a lid of tiles"""
    x0, x1 = cx - hw, cx + hw
    c.box(x0, y1 - 12, x1, y1, R[3])
    c.r(x0 + 1, y1 - 11, x1 - 1, y1 - 11, R[4])
    for q in range(3):
        a = x0 + 4 + q * (2 * hw - 6) // 3
        z = a + (2 * hw - 6) // 3 - 4
        c.r(a, y1 - 9, z, y1 - 3, R[2])
        c.r(a, y1 - 9, z, y1 - 9, R[1])
        c.r(a, y1 - 3, z, y1 - 3, R[4])
    c.box(x0, y0, x1, y1 - 12, R[3])
    c.r(x0 + 1, y0 + 1, x0 + 1, y1 - 13, R[4])
    c.r(x1 - 1, y0 + 1, x1 - 1, y1 - 13, R[1])
    w = (2 * hw - 6 - (panes - 1) * 3) // panes
    for q in range(panes):
        a = x0 + 3 + q * (w + 3)
        c.r(a - 1, y0 + 3, a + w, y1 - 14, OUT)
        g = S.pane(c, a, y0 + 4, a + w - 1, y1 - 15, lit_)
        if curtain:
            cu = [M(v, DIM[2], .45) for v in curtain] if lit_ else curtain
            if q == 0 or q == panes - 1:
                for yy in range(y0 + 4, y1 - 14):
                    d = max(2, int(w * .7 - (yy - y0 - 4) * .35))
                    if q == 0:
                        c.r(a, yy, a + d, yy, cu[3], g)
                        c.px(a + d, yy, cu[1], g)
                    else:
                        c.r(a + w - 1 - d, yy, a + w - 1, yy, cu[2], g)
                        c.px(a + w - 1 - d, yy, cu[1], g)
        for yy in range(y0 + 4 + 9, y1 - 17, 10):
            c.r(a, yy, a + w - 1, yy, R[3])
        c.r(a + w // 2, y0 + 4, a + w // 2, y1 - 15, R[3])
    k = poly(c.w, c.h, [(x0 + 4, y0 - 10), (x1 - 4, y0 - 10), (x1 + 5, y0), (x0 - 5, y0)])
    shingles(c, k, roofR, seed, lambda x, y: 3.6 - (x - x0) / 80, course=5, wide=(6, 7))
    c.on(Y.edge(k), OUT)
    c.r(x0 - 5, y0, x1 + 5, y0 + 1, OUT)


# ---------------------------------------------------------------- the Lantern Inn
def inn(lit_=False):
    """Tess and Hob's: stone below, plaster and tarred oak above, clay tiles; five lanterns under the overhang and one over the door. The brightest front in Wickham by night.
    Canvas 400 x 304, foot (200, 292)"""
    return tidy(_inn, lit_, 84)


def _inn(lit_):
    w, h, cx, Gd = 400, 304, 200, 291
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ev, jt = 34, 366, 118, 194                                                         # walls; the eave; the overhang between the floors
    chimney(c, 58, 82, 30, 84, STN, 501, pots=2, brick=False)
    chimney(c, 322, 342, 34, 84, STN, 502, brick=False)
    # below: stone
    k = rect(w, h, a, jt, z, Gd)
    S3.rubble(c, k, FLD, 503, course=10)
    H.turn(c, k, z, 30, 952, course=10)
    c.r(a - 1, jt, a - 1, Gd, OUT)
    c.r(z + 1, jt, z + 1, Gd, OUT)
    # above: plaster in its frame, standing out a hand's breadth
    k2 = rect(w, h, a - 8, ev, z + 8, jt - 4)
    plaster(c, k2, 504, z - 24)
    c.r(a - 9, ev, a - 9, jt, OUT)
    c.r(z + 9, ev, z + 9, jt, OUT)
    # the roof
    rf = poly(w, h, [(62, 52), (338, 52), (z + 24, ev), (a - 24, ev)])
    pantiles(c, rf, 505, lambda x, y: 4.2 - (x - 40) / 165 - (y - 52) / 75)
    c.on(Y.edge(rf), OUT)
    ridge(c, 58, 342, 51, TIL)
    H.butts(c, a - 25, z + 25, ev - 1, TIL, 951, wide=(9, 12), deep=6)
    H.under_eave(c, k2, ev + 6, 13, 952)
    # the frame
    for x in (a - 5, 84, 140, 260, 316, z + 5):
        frame(c, x, ev + 6, x, jt - 4)
    frame(c, a - 8, jt - 8, z + 8, jt - 8, wd=7)
    frame(c, a - 8, 156 + 24, z + 8, 156 + 24, wd=5)
    for x, d in ((a - 5, 1), (z + 5, -1)):
        frame(c, x + d * 4, jt - 12, x + d * 40, ev + 14, wd=5)
    # two dormers and the big gable in the middle, over the door
    for x in (106,):
        dormer(c, x, 104, 17, TIL, PLA, CR, lit_, 507 + x, up=24)
    k3 = poly(w, h, [(cx - 50, 86), (cx, 36), (cx + 50, 86), (cx + 50, jt - 8), (cx - 50, jt - 8)])
    t = Cv(w, h)
    plaster(t, k3, 509, cx + 34)
    t.on(k3 & (ys < 36 + np.abs(xs - cx) + 16), PLA[2])
    t.on(Y.edge(k3), OUT)
    c.over(t)
    for x in (cx - 47, cx + 47):
        frame(c, x, 92, x, jt - 10)
    frame(c, cx - 48, 92, cx + 48, 92)
    frame(c, cx - 48, 150, cx + 48, 150)
    frame(c, cx, 52, cx, 90)
    frame(c, cx - 26, 90, cx - 8, 60, wd=5)
    frame(c, cx + 26, 90, cx + 8, 60, wd=5)
    for x in (cx - 21, cx + 18):                                                             # two posts under the window's ends: the crosses end in them
        frame(c, x, 150, x, jt - 8, wd=5)
    for s_ in (-1, 1):
        frame(c, cx + s_ * 44, 183, cx + s_ * 23, 155, wd=4)
        frame(c, cx + s_ * 44, 155, cx + s_ * 23, 183, wd=4)
    frame(c, cx - 50, jt - 8, cx + 50, jt - 8, wd=7)
    rakes(c, cx, 28, 62, TIL, TIM)
    win(c, cx - 30, 102, cx + 29, 140, CR, lit_, bars=(3, 1), curtain=[OUT, RED[1], RED[3], '#ecd2b8'])
    for x in (54, 104):
        win(c, x, 136, x + 22, 166, CR, lit_ and x != 54, bars=(1, 1), curtain=[OUT, RED[1], RED[3], '#ecd2b8'])
    for x in (274, 324):
        win(c, x, 136, x + 22, 166, CR, lit_ and x != 324, bars=(1, 1), curtain=[OUT, RED[1], RED[3], '#ecd2b8'])
    # the overhang: joist ends, their shade on the stone
    c.r(a - 9, jt - 4, z + 9, jt - 4, OUT)
    shade(c, k & (ys < jt + 13), .58)
    for x in range(a - 4, z + 6, 15):
        c.box(x, jt - 4, x + 6, jt + 3, TIM[3])
        c.r(x + 1, jt - 3, x + 5, jt - 3, TIM[5])
        c.r(x + 1, jt + 2, x + 5, jt + 2, TIM[1])
    # below: the door, a bay to each side, and small panes at the ends
    door(c, cx, Gd - 6, 32, 58, ['#1d2f30', '#2c4a49', '#3e6a64', '#588a7e', '#83ad9b', '#b5d0bd'], TIM + [], lit_, 'porthole')
    bay(c, 116, 218, Gd - 1, 37, CR, lit_, 511, TIL, [OUT, RED[1], RED[3], '#ecd2b8'], 4)
    for x in (252, 292):                                                                       # the taproom's side: two windows with shutters, a box of late flowers under each
        win(c, x + 4, 222, x + 24, 252, CR, lit_, bars=(1, 1), sill=False, shut=None)
        c.box(x - 6, 219, x - 2, 256, GRN_[2])
        c.r(x - 5, 220, x - 5, 255, GRN_[4])
        c.box(x + 30, 219, x + 34, 256, GRN_[2])
        c.r(x + 31, 220, x + 31, 255, GRN_[3])
        c.box(x - 1, 257, x + 29, 265, OAK[2])
        c.r(x, 258, x + 28, 258, OAK[4])
        rg = np.random.default_rng(x)
        for q in range(26):
            u, v = x + 1 + int(rg.integers(0, 27)), 252 + int(rg.integers(0, 6))
            c.r(u, v, u + 1, v + 1, (MOS[1], MOS[2], MOS[3], RED[3], '#e8b84a')[int(rg.integers(0, 5))])
    for x in (47, 336):
        win(c, x, 226, x + 17, 252, CR, lit_, bars=(1, 2))
    # its sign
    s = 'LANTERN INN'
    n = wide(s, 1) + 24
    c.box(cx - n // 2, 206, cx + n // 2, 221, ['#1d2f30', '#2c4a49'][1])
    c.r(cx - n // 2 + 1, 207, cx + n // 2 - 1, 207, '#588a7e')
    c.r(cx - n // 2 + 1, 220, cx + n // 2 - 1, 220, '#1d2f30')
    c.r(cx - n // 2 + 2, 209, cx - n // 2 + 2, 218, T.GLD[2])
    c.r(cx + n // 2 - 2, 209, cx + n // 2 - 2, 218, T.GLD[2])
    text(c, cx - wide(s, 1) // 2, 209, s, '#f2dfa0', '#16201f')
    footing(c, a, z, Gd - 4, Gd, STN, 513)
    step(c, cx - 24, cx + 24, Gd - 8, 2, STN, 5)
    W.ring_out(c)
    # the lanterns, under the joists
    for x in (64, cx - 53, cx + 53, 336):
        c.r(x, jt + 3, x, jt + 6, OUT)
        lamp2(c, x, jt + 5, lit_)
    # a bench, two barrels, the crock on one of them
    t = Cv(w, h)
    t.r(152, Gd - 14, 176, Gd - 11, OAK[3])
    t.r(152, Gd - 14, 176, Gd - 14, OAK[5])
    for x in (154, 171):
        t.r(x, Gd - 10, x + 3, Gd, OAK[2])
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)
    b = F.barrel()
    t.over(b, 336, Gd - 36)
    t.over(b, 360, Gd - 33)
    c.over(t)
    t = Cv(w, h)
    for q, (x0, x1) in enumerate(((3, 6), (3, 6), (2, 7), (1, 8), (0, 9), (0, 9), (0, 9), (0, 9), (1, 8))):
        t.r(348 + x0, Gd - 47 + q, 348 + x1, Gd - 47 + q, '#a8794c' if q > 3 else '#d8c8a0')
        t.r(348 + x1 - 1, Gd - 47 + q, 348 + x1, Gd - 47 + q, '#7a5234')
        t.px(348 + x0 + 1, Gd - 47 + q, '#efe0bc')
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a, cx - 32)
    S.under(c, Gd + 1, cx + 32, z)
    S.shrub(c, 50, Gd + 2, 16, 15, 514)
    weeds(c, Gd + 3, ((70, 82), (158, 168), (240, 250), (318, 330), (386, 394)), 515)
    return c


# ---------------------------------------------------------------- the surgery
def surgery(lit_=False):
    """Lyle Ashby's: white boards, a slate roof, the doctor's red lamp over the door, bottles in one window, the other frosted to a man's height; Vera's light under the roof.
    Canvas 248 x 256, foot (124, 244)"""
    return tidy(_surgery, lit_, 78)


def _surgery(lit_):
    w, h, cx, Gd = 248, 256, 124, 243
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ev = 30, 218, 104
    WB = ['#4a4d52', '#80857f', '#aab0a4', '#cdd2c2', '#e6e8d8', '#f4f3e4']
    chimney(c, 176, 196, 28, 74, STN, 521, brick=True)
    k = rect(w, h, a, ev, z, Gd)
    S.boards(c, k, WB, 522, step=6)
    H.turn(c, k, z, 24, 974, course=6)
    c.r(a - 1, ev, a - 1, Gd, OUT)
    c.r(z + 1, ev, z + 1, Gd, OUT)
    corner(c, a, ev, Gd, MNT)
    corner(c, z - 5, ev, Gd, MNT, True)
    roof(c, [(60, 46), (188, 46), (z + 14, ev), (a - 14, ev)], SBL, 523, 46, (3.3, 170, 90))
    ridge(c, 57, 191, 45, SBL)
    eave(c, a - 15, z + 15, ev, CRM, k)
    dormer(c, 92, 96, 18, SBL, WB, MNT, lit_, 524, up=26)
    c.r(a, 168, z, 171, OUT)
    c.r(a, 169, z, 170, MNT[3])
    c.r(a, 169, z, 169, MNT[4])
    for x in (46, 111, 176):
        win(c, x, 122, x + 25, 152, CR, lit_ and x == 46, bars=(1, 1), curtain=[OUT, MNT[1], MNT[3], MNT[5]], shut=MNT if x != 111 else None)
    # below: the bottles, the door, the frosted glass
    g = win(c, 46, 190, 82, 220, CR, lit_, bars=(2, 0))
    m = lambda v: M(v, DIM[2], .30) if lit_ else M(v, GLS[1], .20)
    kk = rect(w, h, 46, 190, 82, 220)
    for y in (204, 219):
        c.r(46, y, 82, y + 1, m('#c9b88e'), kk)
    rng = np.random.default_rng(525)
    for y in (204, 219):
        x = 48
        while x < 80:
            q = int(rng.integers(0, 4))
            col = ['#8a4a2e', '#3f7a6a', '#c9a24a', '#5a6f9a'][q]
            ww, hh = (4, 9) if q % 2 else (5, 7)
            c.r(x, y - hh, x + ww - 1, y - 1, m(col), kk)
            c.r(x, y - hh, x, y - 1, m(M(col, '#ffffff', .4)), kk)
            c.r(x + 1, y - hh - 2, x + ww - 2, y - hh - 1, m('#e8e0c8'), kk)
            c.r(x + 1, y - 5, x + ww - 1, y - 3, m('#efe6cc'), kk)
            x += ww + int(rng.integers(1, 4))
    for x in (58, 70):
        c.r(x, 190, x, 220, CRM[3])
        c.r(x + 1, 190, x + 1, 220, CRM[1])
    win(c, 166, 190, 202, 220, CR, lit_, bars=(1, 1))
    kk = rect(w, h, 166, 206, 202, 220)
    c.on(kk & (c.a[..., 3] > 0), '#e6c98e' if lit_ else '#aebfbb')
    c.on(kk & ((xs + ys) % 9 == 0), '#f2dca8' if lit_ else '#c6d2cb')
    c.r(166, 205, 202, 206, CRM[3])
    c.r(184, 190, 185, 220, CRM[3])
    door(c, cx, Gd - 6, 28, 56, MNT, CR, lit_, 'panel')
    c.box(cx - 24, 172, cx + 23, 178, CRM[3])                                                # a lid over the door on two brackets
    c.r(cx - 23, 173, cx + 22, 173, CRM[4])
    c.r(cx - 23, 177, cx + 22, 177, CRM[1])
    shade(c, rect(w, h, cx - 18, 179, cx + 18, 184), .7)
    # the brass plate, polished every morning
    c.box(cx + 21, 198, cx + 33, 206, T.GLD[2])
    c.r(cx + 22, 199, cx + 32, 199, T.GLD[3])
    for y in (201, 204):
        c.r(cx + 23, y, cx + (31 if y < 203 else 28), y, T.GLD[0])
    footing(c, a, z, Gd - 4, Gd, STN, 526)
    step(c, cx - 21, cx + 21, Gd - 8, 2, STN, 5)
    W.ring_out(c)
    # the red lamp, on its bracket: you can find it in the dark
    c.r(cx - 45, 178, cx - 22, 180, OUT)
    c.r(cx - 44, 179, cx - 22, 179, IRN[4])
    c.r(cx - 23, 173, cx - 21, 188, IRN[2])
    c.r(cx - 38, 181, cx - 38, 182, OUT)
    lamp2(c, cx - 38, 181, lit_, True)
    # his other bag, on the step
    t = Cv(w, h)
    t.grid(cx - 40, Gd - 13, "....aaaaaa....\n...a......a...\n..bbbbbbbbbb..\n.bcccccgcccbb.\nbcccccccccccbb\nbccccccccccbbb\nbccccccccccbbb\nbcccccccccbbbb\nbbbbbbbbbbbbbb", {'a': '#5a4038', 'b': '#2c2428', 'c': '#4a3c40', 'g': T.GLD[3]})
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a, cx - 30)
    S.under(c, Gd + 1, cx + 30, z)
    for x, sd in ((44, 527), (196, 528), (212, 529)):
        S.shrub(c, x, Gd + 2, 11, 12, sd)
        rg = np.random.default_rng(sd)
        for i in range(9):
            q = x + int(rg.integers(-9, 9))
            y = Gd - 10 - int(rg.integers(0, 5))
            c.r(q, y, q, y + 3, '#8a7fb0' if i % 2 else '#6a5f92')
            c.px(q, y, '#b5abd0')
    weeds(c, Gd + 3, ((62, 74), (160, 172), (224, 232)), 530)
    return c


# ---------------------------------------------------------------- the print shop
def printer(lit_=False):
    """behind the inn: a shop front of dark green panes with the press in it and sheets hung on a line to dry, tarred boards above. Nobody lives here: dark by night.
    Canvas 240 x 256, foot (120, 244)"""
    return tidy(_printer, False, 78)


def _printer(lit_):
    w, h, cx, Gd = 240, 256, 120, 243
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ay, half, fall = 30, 210, 44, 106, 92
    GN = ['#16272b', '#223f43', '#34605f', '#4d817a', '#7aa797', '#aecbb6']
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wl = rect(w, h, a, ay, z, Gd) & (ys > line)
    upright(c, wl, TAR, 541, step=9)
    H.turn(c, wl, z, 22, 972, course=0)
    shade(c, wl & (ys <= line + 15), .70)
    c.r(a - 1, 134, a - 1, Gd, OUT)
    c.r(z + 1, 134, z + 1, Gd, OUT)
    corner(c, a, 134, 170, CR)
    corner(c, z - 5, 134, 170, CR, True)
    S.gable_roof(c, cx, ay, half, fall, 30, TIL, 542)
    S.rakes(c, cx, ay, half, fall, 5, CRM, TIL)
    # upstairs: the paper store's window, and to its sides two letters cut a yard high
    win(c, cx - 15, 98, cx + 14, 128, CR, False, bars=(1, 1))
    c.r(cx - 14, 116, cx + 13, 128, M('#efe6cc', GLS[1], .35), c.m & rect(w, h, cx - 15, 98, cx + 14, 128) & (xs != cx) & (xs != cx - 1))
    for x in range(cx - 13, cx + 13, 5):
        c.r(x, 116 + (x % 3), x, 128, M('#b8ae94', GLS[1], .35))
    for (x, y, s, col) in ((66, 128, 'A', '#b8452f'), (154, 128, 'B', '#c99b3a')):
        c.box(x, y - 4, x + 24, y + 24, OAK[3])
        c.r(x + 1, y - 3, x + 23, y - 3, OAK[5])
        c.r(x + 1, y - 3, x + 1, y + 23, OAK[4])
        c.r(x + 23, y - 3, x + 23, y + 23, OAK[1])
        text(c, x + 12 - wide(s, 3) // 2, y - 1, s, col, OAK[1], 3)
    # the board
    c.box(a - 2, 164, z + 2, 182, GN[1])
    c.r(a - 1, 165, z + 1, 165, GN[3])
    c.r(a - 1, 181, z + 1, 181, GN[0])
    text(c, cx - wide('WICKHAM PRINTING', 1) // 2, 169, 'WICKHAM PRINTING', '#f2dfa0', GN[0])
    c.box(a - 5, 182, z + 5, 186, GN[3])
    c.r(a - 4, 183, z + 4, 183, GN[5])
    # the shop front
    k = rect(w, h, a, 187, z, Gd - 4)
    c.on(k, GN[2])
    shade(c, k & (ys < 192), .7)
    for (x0, x1) in ((a + 6, cx - 26), (cx + 26, z - 6)):
        c.box(x0 - 2, 192, x1 + 2, 224, GN[3])
        c.r(x0 - 1, 193, x1 + 1, 193, GN[4])
        c.r(x0 - 1, 223, x1 + 1, 223, GN[1])
        c.r(x0, 194, x1, 222, OUT)
        S.pane(c, x0 + 1, 195, x1 - 1, 221, False)
        c.box(x0 - 2, 228, x1 + 2, Gd - 6, GN[2])
        for q in range(3):
            n = (x1 - x0) // 3
            p = x0 + 2 + q * n
            c.r(p, 230, p + n - 5, Gd - 8, GN[1])
            c.r(p, Gd - 8, p + n - 5, Gd - 8, GN[4])
            c.r(p + n - 5, 231, p + n - 5, Gd - 8, GN[3])
    m = lambda v, f=.10: M(v, GLS[1], f)
    # the press: a hand press, its bar and its wheel; an eagle would be a brand, a ball will do
    kk = rect(w, h, a + 7, 195, cx - 27, 221)
    t = Cv(w, h)
    for x in (46, 70):
        t.r(x, 199, x + 4, 221, m(IRN[2]))
        t.r(x, 199, x, 221, m(IRN[4]))
    t.r(44, 198, 76, 202, m(IRN[2]))
    t.r(44, 198, 76, 198, m(IRN[4]))
    t.r(57, 195, 63, 197, m(T.GLD[2]))
    t.r(58, 203, 62, 209, m(IRN[3]))
    t.r(50, 209, 70, 211, m(IRN[4]))
    t.r(40, 215, 82, 217, m(OAK[4]))
    t.r(40, 215, 82, 215, m('#efe6cc'))
    t.r(75, 205, 86, 206, m(OAK[4]))
    t.r(44, 218, 48, 221, m(IRN[2]))
    t.r(72, 218, 76, 221, m(IRN[2]))
    c.a[kk & t.m] = t.a[kk & t.m]
    # sheets on their line
    kk = rect(w, h, cx + 27, 195, z - 7, 221)
    c.r(cx + 27, 198, z - 7, 198, m('#c9b27c'), kk)
    for i, x in enumerate(range(cx + 29, z - 12, 13)):
        yb = 214 + (i % 2) * 2
        c.r(x, 199, x + 9, yb, m('#efe6cc', .12), kk)
        c.r(x + 9, 199, x + 9, yb, m('#b8ae94', .2), kk)
        c.r(x + 2, 201, x + 7, 202, m('#3a2c2a' if i % 2 else '#a83a30', .1), kk)
        for y in range(204, yb - 1, 2):
            c.r(x + 2, y, x + (7 if y % 4 else 6), y, m('#8a7e70', .2), kk)
    door(c, cx, Gd - 5, 28, 54, GN, GN, False, 'dutch')
    footing(c, a, z, Gd - 4, Gd, STN, 543)
    step(c, cx - 20, cx + 20, Gd - 5, 1, STN, 6)
    W.ring_out(c)
    # a trough of old type somebody has planted
    t = Cv(w, h)
    t.r(192, Gd - 9, 220, Gd, OAK[2])
    t.r(192, Gd - 9, 220, Gd - 9, OAK[4])
    for x in range(192, 221, 7):
        t.r(x, Gd - 8, x, Gd, OAK[1])
    for i, x in enumerate(range(194, 219, 4)):
        t.r(x, Gd - 14 - i % 3, x, Gd - 10, GRN[2])
        t.r(x - 1, Gd - 16 - i % 3, x + 1, Gd - 14 - i % 3, ('#d8963a', '#c8553c', '#e6c86a')[i % 3])
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a, cx - 24)
    S.under(c, Gd + 1, cx + 24, z)
    weeds(c, Gd + 3, ((36, 48), (70, 82), (152, 166), (224, 232)), 544)
    return c


# ---------------------------------------------------------------- the Kerrigans'
TRF = ['#22301c', '#3a4e28', '#566f34', '#76903f', '#9db154', '#c6cf78']                 # turf


def turf(c, k, seed, x0):
    """a roof with grass on it: tufts in rows that hang down the slope, lit on their upper left"""
    ys, xs = grid(c.w, c.h)
    t = np.clip(np.round(3.2 - (xs - x0) / 150. + .9 * nz(c.w, c.h, 20, seed) + .4 * nz(c.w, c.h, 7, seed + 1)), 1, 4).astype(int)
    for i in range(6):
        c.on(k & (t == i), TRF[i])
    rng = np.random.default_rng(seed)
    yy, xx = np.nonzero(k)
    for q in rng.integers(0, len(yy), int(k.sum() / 34)):
        y, x = int(yy[q]), int(xx[q])
        v = t[y, x]
        c.grid(x, y, ("a...a\n.a.ab\n.abab\n..bb.", "..a..\na.ab.\nabab.\n.bb..", ".a..\nab.a\nabab\n.bb.")[q % 3], {'a': TRF[min(5, v + 1)], 'b': TRF[max(0, v - 1)]}, k)


def kerrigan(lit_=False):
    """Ada's and Moss's: driftwood boards and planks off somebody's blue boat, grass on the roof, half a boat for a porch, hides on a frame, Ada's shoes in a row.
    Canvas 292 x 214, foot (136, 202)"""
    return tidy(_kerrigan, lit_, 82)


def _kerrigan(lit_):
    w, h, cx, Gd = 292, 214, 136, 201
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ev = 34, 246, 112
    chimney(c, 196, 218, 26, 72, STN, 551, brick=False)
    k = rect(w, h, a, ev, z, Gd)
    S.boards(c, k, WTH, 552, step=9)
    rng = np.random.default_rng(553)                                                         # the boat's planks among them, still blue
    for y in range(ev + 4, Gd - 6, 9):
        if rng.random() < .55:
            x0 = int(rng.integers(a, z - 60))
            L = int(rng.integers(30, 74))
            kk = rect(w, h, x0, y, min(z, x0 + L), y + 8) & k
            yy = (ys - y)
            c.on(kk, HAR[3])
            c.on(kk & (nz(w, h, 7, 554) > .5), HAR[4])
            c.on(kk & (nz(w, h, 6, 555) < -.8), WTH[3])
            c.on(kk & (yy == 0), HAR[4])
            c.on(kk & (yy == 8), HAR[1])
    H.turn(c, k, z, 24, 914, course=8)
    c.r(a - 1, ev, a - 1, Gd, OUT)
    c.r(z + 1, ev, z + 1, Gd, OUT)
    for x, r_ in ((a, False), (z - 7, True)):                                                # corner posts, whole trunks
        c.box(x - 1, ev, x + 7, Gd, OAK[3])
        c.r(x, ev, x + 1, Gd - 1, OAK[5 if not r_ else 4])
        c.r(x + 5, ev, x + 6, Gd - 1, OAK[1])
    # the roof
    top = lambda x: 58 + 6 * np.abs((x - 140) / 90.) ** 3 + 1.6 * np.sin(x / 9.)
    low = lambda x: ev + 4 + 1.4 * np.sin(x / 5.) + 1.2 * np.sin(x / 2.3)
    rf = (ys > top(xs)) & (ys <= low(xs)) & (np.abs(xs - 140) < 88 + (ys - 58) * .62)
    turf(c, rf, 556, 20)
    c.on(rf & (ys > low(xs) - 5), TRF[1])
    c.on(rf & (ys > low(xs) - 2), OAK[1])
    for i in range(46):                                                                      # what flowers in it
        x, y = int(rng.integers(34, 250)), int(rng.integers(62, 104))
        if rf[y, x]:
            q = i % 3
            c.r(x, y + 1, x, y + 4, TRF[1], rf)
            c.grid(x - 1, y - 1, ".a.\naba\n.a.", {'a': ('#f0e6c0', '#e8b84a', '#c98aa8')[q], 'b': ('#d8963a', '#a8641e', '#f0d8c0')[q]}, rf)
    c.on(Y.edge(rf), OUT)
    c.r(a - 20, ev + 5, z + 22, ev + 9, OUT)
    c.r(a - 19, ev + 6, z + 21, ev + 8, OAK[3])
    c.r(a - 19, ev + 6, z + 21, ev + 6, OAK[5])
    for x in (a - 20, z + 20):
        c.on(ell(w, h, x, ev + 7, 4, 4), OUT)
        c.on(ell(w, h, x, ev + 7, 3, 3), OAK[4])
        c.on(ell(w, h, x, ev + 7, 1, 1), OAK[2])
    shade(c, k & (ys > ev + 9) & (ys < ev + 19), .66)
    # the porch: half a boat stood on its stern against the wall, its planks to the weather
    t = Cv(w, h)
    b = lambda y: 32 * np.clip(1 - np.clip((150 - y) / 58., 0, 1) ** 1.9, 0, 1)
    kb = (np.abs(xs - cx) < b(ys)) & (ys > 92) & (ys < Gd)
    kin = (np.abs(xs - cx) < b(ys + 0) - 7) & (ys > 102) & (ys < Gd)
    t.on(kb, HAR[3])
    t.on(kb & (xs < cx - 2) & (np.abs(xs - cx) > b(ys) - 3), HAR[5])
    t.on(kb & (xs > cx + 2), HAR[2])
    t.on(kb & (np.abs(xs - cx) < b(ys) - 5), CRM[3])
    t.on(kb & (np.abs(xs - cx) < b(ys) - 5) & (xs > cx), CRM[2])
    t.on(kin, '#2c2226')
    for y in range(106, Gd, 8):
        t.r(cx - 32, y, cx + 32, y, '#3c2e30', kin)
    t.on(Y.edge(kb), OUT)
    t.on(Y.edge(kin) & kin, OUT)
    c.over(t)
    if lit_:
        c.on(kin & (np.hypot(xs - cx, ys - 124) < 17), '#6a4630')
    door(c, cx, Gd - 5, 28, 54, OXR, OAK, lit_, 'plank')
    c.on((np.abs(xs - cx) < 19) & (ys > Gd - 66) & (ys < Gd - 58) & kin, '#3a2a28')
    lamp2(c, cx, 108, lit_)
    # windows, one with Moss's bottles, one with a geranium
    win(c, 56, 142, 86, 168, OAK, lit_, bars=(1, 1), curtain=[OUT, RED[1], RED[3], '#ecd2b8'])
    win(c, 180, 142, 210, 168, OAK, lit_, bars=(1, 1), curtain=[OUT, GRN[1], GRN[3], '#c9d6a4'])
    c.r(58, 136, 60, 138, OAK[2])
    footing(c, a, z, Gd - 4, Gd, FLD, 557)
    step(c, cx - 22, cx + 22, Gd - 5, 1, FLD, 6)
    W.ring_out(c)
    # hides on their frames against the wall, at the left; a string of traps at the right
    t = Cv(w, h)
    for (x, y0, col) in ((26, 146, ('#7a5236', '#9a6e4a', '#5a3a28')),):
        for q in (x - 11, x + 11):
            t.r(q, y0, q + 2, Gd, OAK[4])
            t.r(q + 2, y0, q + 2, Gd, OAK[2])
        for y in (y0 + 3, Gd - 10):
            t.r(x - 13, y, x + 15, y + 2, OAK[4])
            t.r(x - 13, y + 2, x + 15, y + 2, OAK[2])
        kk = ell(w, h, x + 1, y0 + 24, 8, 16) | poly(w, h, [(x - 7, y0 + 8), (x - 3, y0 + 14), (x + 5, y0 + 14), (x + 9, y0 + 8), (x + 9, y0 + 40), (x - 7, y0 + 40)])
        t.on(kk, col[0])
        t.on(kk & (nz(w, h, 6, 558) > .1), col[1])
        t.on(kk & (xs > x + 5), col[2])
        for (p, q, r_, s_) in ((x - 7, y0 + 8, x - 9, y0 + 6), (x + 9, y0 + 8, x + 11, y0 + 6), (x - 7, y0 + 40, x - 9, y0 + 42), (x + 9, y0 + 40, x + 11, y0 + 42)):
            t.px(p, q, '#e8d9b0')
            t.px(r_, s_, '#e8d9b0')
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)
    for i, x in enumerate((231,)):
        y = 134 + i * 3
        t.r(x + 2, y - 8, x + 2, y, IRN[3])
        for q in range(4):
            t.r(x - 3, y + q * 4, x + 7, y + q * 4, OAK[4])
            t.r(x - 3, y + q * 4 + 1, x + 7, y + q * 4 + 1, OAK[2])
        t.r(x - 4, y, x - 3, y + 15, OAK[4])
        t.r(x + 7, y, x + 8, y + 15, OAK[2])
        for q in range(y + 2, y + 14, 4):
            for v in range(x - 2, x + 7, 2):
                t.px(v, q, '#c9b27c')
    W.ring_out(t)
    c.over(t)
    # peat, cut and stacked; Ada's shoes on the plank: three pairs, one small and old
    t = Cv(w, h)
    for r_ in range(4):
        for i in range(5 - r_):
            x, y = 236 + r_ * 5 + i * 10, Gd - 7 - r_ * 7
            t.r(x, y, x + 8, y + 6, ('#4a3830', '#54402f', '#423028')[(i + r_) % 3])
            t.r(x, y, x + 8, y, '#7a5f46')
            t.r(x + 8, y, x + 8, y + 6, '#2c2020')
            t.r(x, y + 6, x + 8, y + 6, '#2c2020')
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)
    t.r(66, Gd - 11, 100, Gd - 8, WTH[4])
    t.r(66, Gd - 8, 100, Gd - 8, WTH[2])
    for x in (69, 94):
        t.r(x, Gd - 7, x + 2, Gd, WTH[2])
    for i, (x, col, dk) in enumerate(((68, '#7a3a2c', '#4a2420'), (75, '#7a3a2c', '#4a2420'), (83, '#3a4a5c', '#222c3a'), (90, '#3a4a5c', '#222c3a'))):
        t.grid(x, Gd - 15, "aa...\naab..\naaaab\ncccc.", {'a': col, 'b': dk, 'c': '#241c1c'})
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a, cx - 24)
    S.under(c, Gd + 1, cx + 24, z)
    weeds(c, Gd + 3, ((10, 18), (42, 58), (164, 178), (190, 212), (280, 288)), 559)
    return c


# ---------------------------------------------------------------- Iris's
def iris(lit_=False):
    """where she goes home to when the bridge is mended: tall and narrow, lilac shingles, a flag iris in coloured glass over a round-headed door.
    Canvas 212 x 262, foot (106, 250)"""
    return tidy(_iris, lit_, 80)


def _iris(lit_):
    w, h, cx, Gd = 212, 262, 106, 249
    c = Cv(w, h)
    ys, xs = grid(w, h)
    VI = ['#241c34', '#3a2e54', '#55467a', '#74649c', '#9d8fbe', '#cabfdb']
    a, z, ay, half, fall = 34, 178, 46, 88, 104
    chimney(c, 150, 166, 62, 120, STN, 561, brick=True)
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wl = rect(w, h, a, ay, z, Gd) & (ys > line)
    shingles(c, wl, LIL, 562, lambda x, y: 3.9 - (x > z - 22) * 1.0, course=7, wide=(6, 7, 9))
    shade(c, wl & (ys <= line + 14), .72)
    c.r(a - 1, 140, a - 1, Gd, OUT)
    c.r(z + 1, 140, z + 1, Gd, OUT)
    corner(c, a, 142, Gd, CR)
    corner(c, z - 5, 142, Gd, CR, True)
    S.gable_roof(c, cx, ay, half, fall, 30, SBL, 563)
    S.rakes(c, cx, ay, half, fall, 5, CRM, SBL)
    for i in range(0, 40, 10):                                                               # turned drops along the boards of the gable
        for s_ in (-1, 1):
            x = cx + s_ * (18 + i)
            y = int(ay + S.slope(np.array([18 + i]), half, fall)[0]) + 9
            c.grid(x - 1, y, "oao\noao\n.o.", {'o': OUT, 'a': CRM[3]})
    # her room: two sashes and a round light over them
    win(c, cx - 25, 112, cx - 4, 144, CR, lit_, bars=(0, 1), sill=False, curtain=[OUT, VI[2], VI[4], '#e2dae8'])
    win(c, cx + 4, 112, cx + 25, 144, CR, lit_, bars=(0, 1), sill=False, curtain=[OUT, VI[2], VI[4], '#e2dae8'])
    c.box(cx - 32, 148, cx + 32, 152, CRM[3])
    c.r(cx - 31, 149, cx + 31, 149, CRM[4])
    t = Cv(w, h)
    t.r(cx - 28, 153, cx + 28, 159, OAK[2])
    t.r(cx - 28, 153, cx + 28, 153, OAK[4])
    W.ring_out(t)
    c.over(t)
    rng = np.random.default_rng(564)
    for x in range(cx - 27, cx + 27, 3):
        y = 144 + int(rng.integers(0, 4))
        c.r(x, y, x + 1, 153, GRN[2] if x % 2 else GRN[3])
    for x in range(cx - 25, cx + 26, 6):
        y = 141 + int(rng.integers(0, 4))
        c.grid(x - 2, y, ".aba.\nabcba\n.aba.\n..d..", {'a': VI[3], 'b': VI[5], 'c': '#f0c04c', 'd': GRN[1]})
    # a belt between the floors
    c.box(a - 3, 168, z + 3, 173, CRM[3])
    c.r(a - 2, 169, z + 2, 169, CRM[4])
    c.r(a - 2, 172, z + 2, 172, CRM[1])
    shade(c, wl & (ys > 173) & (ys < 180), .74)
    # the door: round-headed, an iris in the glass over it
    ro = lambda r_: ell(w, h, cx, 196, r_, r_) & (ys <= 196) | rect(w, h, cx - r_, 196, cx + r_, Gd - 6)
    c.on(ro(22), OUT)
    c.on(ro(21), CRM[3])
    c.on(ro(21) & (xs < cx - 17) | (ro(21) & ~ro(19) & (xs < cx) & (ys < 196)), CRM[4])
    c.on(ro(21) & (xs > cx + 18), CRM[2])
    c.on(ro(16), OUT)
    c.on(ro(15), VI[2])
    fan = ell(w, h, cx, 196, 15, 15) & (ys <= 196)
    c.on(fan, '#e6b25c' if lit_ else '#6f94a0')
    c.on(fan & (ys < 188), '#f0cc80' if lit_ else '#8fb2b4')
    m = lambda v: M(v, '#ffcf80', .30) if lit_ else v
    c.grid(cx - 6, 183, "......a......\n.....aba.....\n....abbba....\n.aa.abbba.aa.\nabba.aba.abba\nabbbaacaabbba\n.abba.c.abba.\n..abacgcaba..\n.g..agggа..g.\n.gg..g.g..gg.\n..gggg.gggg..\n....gg.gg....".replace('а', 'a'), {'a': m(VI[2]), 'b': m(VI[4]), 'c': m('#f0c04c'), 'g': m('#5a8a4a')}, fan)
    for an in (-.9, 0.9):
        for r_ in range(9, 16):
            c.px(int(round(cx + r_ * np.sin(an))), int(round(196 - r_ * np.cos(an))), OUT, fan)
    c.r(cx - 15, 197, cx + 15, 198, OUT)
    dk = rect(w, h, cx - 14, 199, cx + 14, Gd - 7)
    c.on(dk, VI[2])
    for q in range(1, 4):
        x = cx - 14 + q * 7
        c.r(x, 199, x, Gd - 7, VI[1])
        c.r(x + 1, 199, x + 1, Gd - 7, VI[3])
    c.r(cx - 14, 199, cx - 14, Gd - 7, VI[4])
    c.r(cx + 14, 199, cx + 14, Gd - 7, VI[1])
    for y in (205, Gd - 14):
        c.r(cx - 14, y, cx + 5, y + 2, IRN[2])
        c.r(cx - 14, y, cx + 5, y, IRN[4])
    c.r(cx + 8, 222, cx + 10, 227, OUT)
    c.r(cx + 8, 222, cx + 9, 226, T.GLD[2])
    c.px(cx + 8, 222, T.GLD[3])
    # a window to each side
    for x in (48, 144):
        win(c, x, 192, x + 20, 222, CR, lit_, bars=(1, 1), curtain=[OUT, VI[2], VI[4], '#e2dae8'])
    lantern(c, cx + 29, 190, lit_)
    footing(c, a, z, Gd - 4, Gd, STN, 565)
    step(c, cx - 23, cx + 23, Gd - 8, 2, STN, 5)
    W.ring_out(c)
    # two suitcases she hasn't carried in yet; flags by the wall
    t = Cv(w, h)
    for (x, y, ww, hh, R) in ((58, Gd - 14, 22, 14, OAK), (62, Gd - 25, 17, 10, OXR)):
        t.r(x, y, x + ww, y + hh, R[3])
        t.r(x, y, x + ww, y, R[4])
        t.r(x + ww, y, x + ww, y + hh, R[1])
        t.r(x, y + hh // 2, x + ww, y + hh // 2, R[1])
        for q in (x + 4, x + ww - 5):
            t.r(q, y, q + 1, y + hh, CRM[1])
        t.r(x + ww // 2 - 3, y - 2, x + ww // 2 + 3, y - 1, R[1])
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a, cx - 32)
    S.under(c, Gd + 1, cx + 32, z)
    t = Cv(w, h)
    rng = np.random.default_rng(567)
    for i in range(26):
        x, tall, d = 150 + int(rng.integers(0, 26)), int(rng.integers(9, 20)), int(rng.choice((-1, 1)))
        for q in range(tall):
            X = x + d * (q * q) // 70
            t.r(X, Gd + 1 - q, X + (1 if q < tall - 4 else 0), Gd + 1 - q, FRN[3 + (i % 2)] if d < 0 else FRN[2 + (i % 2)])
    for x, y in ((153, 24), (163, 27), (172, 22)):
        t.r(x, Gd - y + 6, x, Gd - 8, FRN[2])
        t.grid(x - 3, Gd - y, "..bbb..\n.abcba.\naabbbaa\nab.a.ba\na..a..a", {'a': VI[3], 'b': VI[4], 'c': '#f0c04c'})
    W.ring_out(t)
    c.over(t)
    weeds(c, Gd + 3, ((38, 52), (136, 146), (182, 192)), 566)
    return c


# ---------------------------------------------------------------- the chapel
def chapel(lit_=False):
    """Wickham's: silver boards on a stone foot, a square tower with slats behind the gable, the bell's rope room; Quinn's candles in every window.
    Canvas 300 x 400, foot (150, 388)"""
    return tidy(_chapel, lit_, 76)


def _chapel(lit_):
    w, h, cx, Gd = 300, 376, 150, 363
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ay, half, fall = 34, 266, 146, 130, 118
    CP = VRD
    # the tower, behind the gable
    t0, t1, ty = cx - 36, cx + 36, 96
    k = rect(w, h, t0, ty, t1, 214)
    upright(c, k, SIL, 571, step=9)
    H.turn(c, k, t1, 16, 971, course=0)
    c.r(t0 - 1, ty, t0 - 1, 214, OUT)
    c.r(t1 + 1, ty, t1 + 1, 214, OUT)
    corner(c, t0, ty, 214, CR)
    corner(c, t1 - 5, ty, 214, CR, True)
    for x in (cx - 24, cx + 5):                                                              # its slats: the sound goes out, and somebody can see in or out
        c.box(x, 108, x + 19, 146, CRM[3])
        c.r(x + 1, 109, x + 18, 109, CRM[4])
        c.r(x + 2, 110, x + 17, 145, DRK)
        if lit_:
            c.r(x + 2, 116, x + 17, 141, '#8a5430')
        for y in range(111, 145, 5):
            c.r(x + 2, y, x + 17, y + 2, SIL[3])
            c.r(x + 2, y, x + 17, y, SIL[5])
            c.r(x + 2, y + 2, x + 17, y + 2, SIL[1])
    # its cap: copper in four falls, a ball and a weather fish
    k = poly(w, h, [(cx, 34), (cx + 46, ty - 4), (cx - 46, ty - 4)]) & (ys > 34)
    k = (np.abs(xs - cx) <= 3 + 43 * np.clip((ys - 34) / 58., 0, 1) ** 1.35) & (ys >= 34) & (ys <= ty - 4)
    c.on(k, CP[3])
    c.on(k & (xs > cx + (ys - 34) * .10), CP[2])
    c.on(k & (xs > cx + (ys - 34) * .50), CP[1])
    c.on(k & (xs < cx - (ys - 34) * .50), CP[4])
    for r_ in (-.72, -.36, 0, .36, .72):
        for y in range(38, ty - 3):
            hw = 3 + 43 * ((y - 34) / 58.) ** 1.35
            x = int(round(cx + r_ * hw))
            c.px(x, y, CP[5] if r_ < 0.1 else CP[3], k)
            c.px(x + 1, y, CP[1], k)
    c.on(Y.edge(k), OUT)
    c.box(cx - 48, ty - 5, cx + 48, ty + 1, CRM[3])
    c.r(cx - 47, ty - 4, cx + 47, ty - 4, CRM[4])
    c.r(cx - 47, ty, cx + 47, ty, CRM[1])
    shade(c, rect(w, h, t0, ty + 2, t1, ty + 9), .66)
    c.r(cx - 1, 14, cx + 1, 36, OUT)
    c.r(cx, 14, cx, 36, IRN[4])
    c.on(ell(w, h, cx, 30, 4, 4), OUT)
    c.on(ell(w, h, cx, 30, 3, 3), T.GLD[2])
    c.px(cx - 1, 29, T.GLD[3])
    c.grid(cx - 13, 6, "...........oooo...........\no.......ooohhhhooo........\nhoo...oohhhhhhhhhhoo......\n.hhoohhhhhhgghhhhoahho....\n..ohhhhggggggggggghhhhoo..\n.oggoogggggdddgggggggoo...\nogo...ooggddddddggooo.....\no.......oooddoooo.........\n...........oo.............", {'o': OUT, 'h': T.GLD[3], 'g': T.GLD[2], 'd': T.GLD[1], 'a': OUT})
    c.on(rect(w, h, t0, 214, t1, 240), SIL[1])
    tw, c = c, Cv(w, h)                                                                      # the front on a sheet of its own, 24 lower
    # the front
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wl = rect(w, h, a, ay, z, Gd) & (ys > line)
    upright(c, wl, SIL, 572, step=10)
    H.turn(c, wl, z, 28, 919, course=0)
    lo = wl & (ys > 330)
    S3.rubble(c, lo, FLD, 573, course=10)
    H.turn(c, lo, z, 28, 922, course=10)
    c.r(a, 327, z, 330, OUT)
    c.r(a, 328, z, 329, CRM[2])
    c.r(a, 328, z, 328, CRM[4])
    shade(c, wl & (ys <= line + 18), .68)
    c.r(a - 1, 264, a - 1, Gd, OUT)
    c.r(z + 1, 264, z + 1, Gd, OUT)
    corner(c, a, 266, 327, CR)
    corner(c, z - 5, 266, 327, CR, True)
    S.gable_roof(c, cx, ay, half, fall, 24, SBL, 574)
    S.rakes(c, cx, ay, half, fall, 6, CRM, SBL)
    # over the door: a ring of candles in a round window
    for r_, col in ((24, OUT), (23, CRM[3]), (18, OUT), (17, None)):
        kk = ell(w, h, cx, 224, r_, r_)
        if col:
            c.on(kk, col)
    c.on(ell(w, h, cx, 224, 23, 23) & ~ell(w, h, cx + 1, 225, 22, 22), CRM[4])
    kk = ell(w, h, cx, 224, 17, 17)
    c.on(kk, '#a86a3a' if lit_ else '#31485c')
    c.on(kk & (np.hypot(xs - cx, ys - 226) < 11), '#d89a4c' if lit_ else '#41607a')
    for i in range(8):
        an = i * np.pi / 4
        for r_ in range(6, 18):
            c.px(int(round(cx + r_ * np.cos(an))), int(round(224 + r_ * np.sin(an))), CRM[2], kk)
    c.on(ell(w, h, cx, 224, 6, 6), CRM[3])
    c.on(ell(w, h, cx, 224, 4, 4), '#f2c878' if lit_ else '#7b99a4')
    # tall windows with pointed heads, three candles on each sill
    for x in (64, 236):
        for g_, col in ((15, OUT), (14, CRM[3]), (10, OUT), (9, None)):
            q = (np.abs(xs - x) <= g_ * np.clip(1 - np.clip((274 - ys) / (g_ * 1.7), 0, 1) ** 1.7, 0, 1)) & (ys <= 316 + (g_ - 10) // 2) & (ys > 275 - g_ * 1.7)
            if col:
                c.on(q, col)
            else:
                gl = q
        c.on(gl, '#94603e' if lit_ else '#223044')
        if lit_:
            c.on(gl & (ys > 292), '#b87a44')
        else:
            c.on(gl & ((xs - x + ys) % 38 < 5), '#33495e')
        c.r(x - 1, 252, x, 316, CRM[2], gl)
        for y in (276, 294):
            c.r(x - 9, y, x + 9, y, CRM[2], gl)
        c.box(x - 18, 318, x + 18, 322, CRM[3])
        c.r(x - 17, 319, x + 17, 319, CRM[4])
        for i, q in enumerate((x - 7, x - 2, x + 4)):
            hh = (9, 13, 7)[i]
            c.r(q, 317 - hh, q + 2, 316, '#efe6cc', gl | rect(w, h, x - 9, 300, x + 9, 317))
            c.r(q + 2, 317 - hh, q + 2, 316, '#b8ae94')
            c.r(q + 1, 314 - hh, q + 1, 316 - hh, '#ffdf90' if lit_ else '#4a3a34')
            if lit_:
                c.r(q, 315 - hh, q + 2, 315 - hh, '#ffb84c')
                c.px(q + 1, 315 - hh, '#fff6d8')
    # the porch: a small gable on two posts, two leaves of a red door
    door_ = ['#331419', '#5c2226', '#853532', '#a84e42', '#c9735a', '#e4a183']
    c.box(cx - 25, 286, cx + 25, Gd - 9, CRM[3])
    for s_ in (0, 1):
        x0 = cx - 21 + s_ * 21
        c.r(x0, 290, x0 + 20, Gd - 10, OUT)
        c.r(x0 + 1, 291, x0 + 19, Gd - 10, door_[2 if s_ else 3])
        for q in range(x0 + 5, x0 + 19, 5):
            c.r(q, 291, q, Gd - 10, door_[1])
            c.r(q + 1, 291, q + 1, Gd - 10, door_[3 if s_ else 4])
        for y in (300, 338):
            c.r(x0 + 1, y, x0 + 17, y + 2, IRN[2])
            c.r(x0 + 1, y, x0 + 17, y, IRN[4])
    for x in (cx - 4, cx + 3):
        c.r(x, 322, x + 1, 327, OUT)
        c.r(x, 322, x, 326, T.GLD[2])
    c.box(cx + 8, 306, cx + 18, 318, '#efe6cc')                                              # what's pinned to it, held on with candle wax
    for y in range(309, 317, 2):
        c.r(cx + 10, y, cx + (16 if y % 4 else 15), y, '#8a7e70')
    c.px(cx + 13, 306, '#e8d9b0')
    k3 = poly(w, h, [(cx - 38, 286), (cx, 258), (cx + 38, 286)])
    c.on(k3, SIL[4])
    c.on(k3 & (ys > 280), SIL[2])
    c.on(Y.edge(k3), OUT)
    for q in range(43):
        for s_ in (-1, 1):
            x, y = cx + s_ * q, 251 + int(q * .74)
            c.r(x, y - 1, x, y + 8, OUT)
            c.r(x, y, x, y + 4, SBL[4 if s_ < 0 else 2])
            c.r(x, y + 5, x, y + 7, CRM[4 if s_ < 0 else 2])
    c.box(cx - 38, 285, cx + 38, 289, CRM[3])
    c.r(cx - 37, 286, cx + 37, 286, CRM[4])
    for x in (cx - 36, cx + 30):
        c.box(x, 289, x + 6, Gd - 9, CRM[3])
        c.r(x + 1, 290, x + 1, Gd - 10, CRM[4])
        c.r(x + 5, 290, x + 5, Gd - 10, CRM[1])
    shade(c, rect(w, h, cx - 29, 290, cx + 29, 296), .66)
    lamp2(c, cx, 288, lit_)
    footing(c, a, z, Gd - 3, Gd, STN, 575)
    step(c, cx - 40, cx + 40, Gd - 10, 2, STN, 6)
    W.ring_out(c)
    S.under(c, Gd + 1, a, cx - 48)
    S.under(c, Gd + 1, cx + 48, z)
    S.shrub(c, 46, Gd + 2, 15, 14, 576)
    S.shrub(c, 252, Gd + 2, 14, 12, 577)
    weeds(c, Gd + 3, ((66, 84), (212, 232), (272, 280)), 578)
    out = Cv(w, h + 24)
    W.ring_out(tw)
    out.over(tw)
    out.over(c, 0, 24)
    return out


# ---------------------------------------------------------------- Moss's hut
def mosshut(lit_=False):
    """in the Fen: driftwood on legs, a reed roof with a crow's worth of patches, a lamp out on a pole for whoever is still on the boards. Canvas 208 x 206, foot (96, 194)"""
    return tidy(_mosshut, lit_, 70)


def _mosshut(lit_):
    w, h, cx, Gd = 208, 206, 96, 193
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ev, fl = 34, 160, 86, 160                                                          # walls, eave, floor
    c.box(136, 26, 145, 60, IRN[2])                                                          # a stove pipe
    c.r(137, 27, 138, 60, IRN[4])
    c.box(132, 21, 149, 26, IRN[3])
    # legs, and the dark under the floor
    k = rect(w, h, a + 2, fl, z - 2, Gd - 2)
    c.on(k, '#221c20')
    c.on(k & (ys > Gd - 8), '#2c2a24')
    for i, x in enumerate((a, 66, 122, z - 7)):
        c.box(x, fl, x + 7, Gd, OAK[2 if i in (1, 2) else 3])
        c.r(x + 1, fl + 1, x + 1, Gd - 1, OAK[4])
        c.r(x + 6, fl + 1, x + 6, Gd - 1, OAK[1])
        c.r(x + 1, Gd - 10, x + 6, Gd - 1, MOS[2])
        c.r(x + 1, Gd - 10, x + 2, Gd - 4, MOS[3])
    frame(c, a + 8, Gd - 4, 64, fl + 6, OAK, 4)
    frame(c, z - 8, Gd - 4, 130, fl + 6, OAK, 4)
    # walls: whatever came down the river
    k = rect(w, h, a, ev, z, fl)
    upright(c, k, WTH, 581, step=8)
    rng = np.random.default_rng(582)
    for (x, ww, R) in ((42, 8, HAR), (122, 8, OXR), (146, 8, WTH)):
        kk = rect(w, h, x, ev, x + ww - 1, fl)
        c.on(kk, R[3])
        c.on(kk & (nz(w, h, 7, 583) > .4), R[4])
        c.on(kk & (nz(w, h, 7, 584) < -.8), WTH[3])
        c.r(x, ev, x, fl, R[4])
        c.r(x + ww - 1, ev, x + ww - 1, fl, R[1])
    H.turn(c, k, z, 18, 967, course=0)
    c.r(a - 1, ev, a - 1, fl, OUT)
    c.r(z + 1, ev, z + 1, fl, OUT)
    # the roof
    top = lambda x: 40 + 5 * np.abs((x - 97) / 56.) ** 3
    low = lambda x: ev + 5 + 1.5 * np.sin(x / 4.) + 1.2 * np.sin(x / 2.1)
    rf = (ys > top(xs)) & (ys <= low(xs)) & (np.abs(xs - 97) < 50 + (ys - 40) * .62)
    thatch(c, rf, 585, lambda x, y: 3.0 - (x - 20) / 90. - (y > ev - 6) * .7, 97)
    kk = rf & (c.a[..., 3] > 0)
    c.a[kk, :3] = (c.a[kk, :3].astype(float) * .55 + np.array([112, 98, 84]) * .45 - 8).clip(0, 255).astype(np.uint8)
    for (x, y, ww, hh) in ((58, 58, 26, 16), (112, 66, 22, 14)):                             # a patch of tin, a patch of sail
        t = Cv(w, h)
        q = rect(w, h, x, y, x + ww, y + hh)
        if x < 100:
            t.on(q, TNR[3])
            for v in range(x, x + ww, 5):
                t.r(v, y, v, y + hh, TNR[1])
                t.r(v + 1, y, v + 1, y + hh, TNR[4])
        else:
            t.on(q, CRM[3])
            t.on(q & (nz(w, h, 6, 586) < -.2), CRM[2])
            for v in range(x + 1, x + ww, 4):
                t.px(v, y + 1, OXR[2])
                t.px(v, y + hh - 1, OXR[2])
        W.ring_out(t)
        c.over(t)
    c.on(Y.edge(rf), OUT)
    shade(c, k & (ys > ev + 4) & (ys < ev + 14), .66)
    # the door at the top of its steps, the window
    door(c, cx, fl, 27, 54, OAK, WTH + [], lit_, 'plank')
    win(c, 122, 112, 146, 134, OAK, lit_, bars=(1, 1), curtain=None)
    lantern(c, cx + 20, 108, lit_)
    # a string of floats
    t = Cv(w, h)
    for i in range(5):
        x, y = 44 + i * 7, 118 + int(3 * np.sin(i * 1.05))
        t.on(ell(w, h, x, y, 3, 3), (RED[3], CRM[3], HAR[3])[i % 3])
        t.px(x - 1, y - 1, '#fff2dc')
    t.r(41, 113, 77, 113, '#c9b27c')
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)                                                                             # an eel trap hung to dry
    kk = ell(w, h, 58, 140, 13, 7)
    t.on(kk, OAK[4])
    t.on(kk & ((xs + ys) % 5 == 0), OAK[2])
    t.on(kk & ((xs - ys) % 5 == 0), OAK[2])
    t.on(ell(w, h, 48, 140, 3, 5), DRK)
    W.ring_out(t)
    c.over(t)
    # the deck and its rail
    c.box(a - 8, fl, z + 10, fl + 6, WTH[3])
    c.r(a - 7, fl + 1, z + 9, fl + 1, WTH[5])
    c.r(a - 7, fl + 5, z + 9, fl + 5, WTH[1])
    for x in range(a - 1, z + 8, 11):
        c.r(x, fl + 2, x, fl + 5, WTH[1])
    # steps down to the ground, before the door
    for i in range(5):
        y = fl + 3 + i * 6
        c.box(cx - 17 - i, y, cx + 16 + i, y + 5, WTH[3 if i % 2 else 4])
        c.r(cx - 16 - i, y + 1, cx + 15 + i, y + 1, WTH[5])
        c.r(cx - 16 - i, y + 4, cx + 15 + i, y + 4, WTH[1])
    W.ring_out(c)
    # the lamp on its pole
    t = Cv(w, h)
    t.r(182, 92, 186, Gd, OAK[3])
    t.r(182, 92, 182, Gd, OAK[5])
    t.r(186, 92, 186, Gd, OAK[1])
    t.r(170, 96, 186, 98, OAK[3])
    t.r(170, 96, 186, 96, OAK[5])
    for i in range(8):
        t.r(175 + i, 105 - i, 176 + i, 105 - i, OAK[2])
    W.ring_out(t)
    c.over(t)
    lamp2(c, 171, 99, lit_)
    # reeds
    t = Cv(w, h)
    rng = np.random.default_rng(587)
    for i in range(34):
        x = int(rng.choice((rng.integers(8, 34), rng.integers(150, 200))))
        tall, d = int(rng.integers(12, 30)), int(rng.choice((-1, 1)))
        for q in range(tall):
            X = x + d * (q * q) // 160
            t.px(X, Gd + 1 - q, (FRN[3], FRN[4], '#a89a5a')[i % 3])
            if q < tall // 2:
                t.px(X + 1, Gd + 1 - q, FRN[2])
        if i % 4 == 0:
            X = x + d * (tall * tall) // 160
            t.r(X, Gd - tall - 5, X + 1, Gd - tall + 1, '#5a3a28')
            t.px(X, Gd - tall - 6, '#a89a5a')
    c.over(t)
    S.under(c, Gd + 1, a, z)
    weeds(c, Gd + 3, ((36, 60), (120, 150)), 588)
    return c


# ---------------------------------------------------------------- Greyfield Rest
def rest(lit_=False):
    """a company's rest home that nobody came home from: three floors of the same window, a veranda with its chairs turned to the wall, no name on the board over the steps,
    and a front door with no handle. No light in it. Canvas 468 x 348, foot (234, 336)"""
    return tidy(_rest, False, 78)


def _rest(lit_):
    w, h, cx, Gd = 468, 348, 234, 335
    c = Cv(w, h)
    ys, xs = grid(w, h)
    G_ = ['#2a2b33', '#474953', '#686a70', '#8a8b8a', '#aaaaa2', '#c9c7b8']                  # its stone: cold, and gone darker where the wet sits
    PW = ['#3a3c40', '#5f6262', '#878a84', '#adafa4', '#cccdbd', '#e4e3d2']  # its white paint, grey now
    RF = ['#1c1d28', '#2c2e3d', '#404456', '#575d70', '#737a8a', '#949ba5']
    a, z, ev = 28, 440, 112
    chimney(c, 92, 116, 32, 74, G_, 601, pots=2, brick=False)
    chimney(c, 352, 376, 32, 74, G_, 602, pots=2, brick=False)
    # the walls
    k = rect(w, h, a, ev, z, Gd)
    S3.rubble(c, k, G_, 603, course=11)
    f = nz(w, h, 40, 604)
    c.r(a - 1, ev, a - 1, Gd, OUT)
    c.r(z + 1, ev, z + 1, Gd, OUT)
    for x in range(a + 6, z, 11):                                                            # wet, down from the gutter
        q = int(18 + 14 * f[ev + 4, x] + (x * 7) % 13)
        shade(c, rect(w, h, x, ev, x + 5, ev + max(6, q)) & k, .84)
    H.turn(c, k, z, 34, 991, course=11)
    # a steep slate roof with a flat top and an iron crest
    rf = poly(w, h, [(58, 58), (410, 58), (z + 14, ev), (a - 14, ev)])
    shingles(c, rf, RF, 605, lambda x, y: 3.4 - (x - 20) / 230 - (y - 58) / 70, course=8, wide=(9, 10, 11))
    for (x, y) in ((140, 84), (148, 92), (312, 76), (404, 98)):                              # slates gone, the boards under them
        c.r(x, y, x + 9, y + 6, '#1b161a', rf)
    c.on(Y.edge(rf), OUT)
    ridge(c, 55, 413, 57, RF)
    for x in range(60, 410, 8):
        if (x // 8) % 11 != 5:
            c.r(x, 48, x, 55, IRN[1])
            c.px(x, 47, IRN[3])
            c.r(x - 2, 51, x + 2, 51, IRN[2])
    eave(c, a - 15, z + 15, ev, PW, k)
    # dormers, four, two of them boarded
    for i, x in enumerate((92, 160, 308, 376)):
        dormer(c, x, 104, 16, RF, G_, PW, False, 606 + i, up=24)
        if i in (1, 2):
            for y in (87, 92):
                c.r(x - 8, y, x + 7, y + 2, WTH[3])
                c.r(x - 8, y, x + 7, y, WTH[4])
                c.r(x - 8, y + 2, x + 7, y + 2, WTH[1])
    # the middle comes forward: a gable, an empty round where a clock or a name was
    m0, m1 = cx - 48, cx + 48
    t = Cv(w, h)
    k3 = poly(w, h, [(m0, 84), (cx, 36), (m1, 84), (m1, Gd), (m0, Gd)])
    S3.rubble(t, k3, G_, 610, course=11)
    shade(t, k3 & (ys < 36 + np.abs(xs - cx) + 15), .70)
    H.turn(t, k3, m1, 12, 922, course=11)
    t.on(Y.edge(k3), OUT)
    c.over(t)
    for y in range(90, Gd - 10, 11):
        q = 10 if (y // 11) % 2 else 6
        for x, s_ in ((m0 + 1, 0), (m1 - 1 - q, 1)):
            c.r(x, y, x + q, y + 9, G_[5 if not s_ else 3])
            c.r(x, y + 10, x + q, y + 10, G_[1])
    rakes(c, cx, 28, 58, RF, PW)
    for r_, col in ((15, OUT), (14, PW[3]), (10, OUT), (9, '#1f2430')):
        c.on(ell(w, h, cx, 74, r_, r_), col)
    c.on(ell(w, h, cx, 74, 14, 14) & ~ell(w, h, cx + 1, 75, 13, 13), PW[5])
    c.on(ell(w, h, cx, 74, 9, 9) & ((xs - cx + ys - 74) % 16 < 3), '#333c4c')
    # window after window after window
    def tall(x, y, boarded=0, broken=False, blind=0):
        win(c, x, y, x + 19, y + 34, PW, False, bars=(1, 1))
        g = rect(w, h, x, y, x + 19, y + 34)
        if blind:
            c.r(x, y, x + 19, y + blind, '#8d8a7c', g)
            c.r(x, y + blind, x + 19, y + blind, '#5a5850', g)
            c.r(x + 9, y, x + 10, y + blind, '#9c998a', g)
        if broken:
            c.grid(x + 11, y + 20, "..a.....\n.aaab...\naaaaab..\n.aaaaaab\n..aaaab.\n...aab..\n....b...", {'a': '#0f0f16', 'b': '#7f95a0'}, g)
        for q in range(boarded):
            yy = y + 5 + q * 12
            for i in range(-6, 26):
                v = yy + (i // 9 if q % 2 else -(i // 9))
                c.r(x + i, v - 1, x + i, v + 5, OUT)
                c.r(x + i, v, x + i, v + 4, WTH[3])
                c.px(x + i, v, WTH[4])
                c.px(x + i, v + 4, WTH[1])
            for i in (-4, 23):
                c.px(x + i, yy + 2, IRN[0])
    XL = (48, 88, 128, 320, 360, 400)
    for i, x in enumerate(XL):
        tall(x, 132, boarded=3 if i in (1, 5) else 0, broken=i == 3, blind=(0, 0, 22, 0, 12, 0)[i])
    for i, x in enumerate((cx - 32, cx + 13)):
        tall(x, 106, blind=(0, 16)[i])
    for i, x in enumerate((cx - 32, cx + 13)):
        tall(x, 166, boarded=3 if i == 1 else 0)
    c.box(a - 3, 184, z + 3, 189, G_[4])                                                     # a string course; the middle goes over it
    c.r(a - 2, 185, z + 2, 185, G_[5])
    c.r(a - 2, 188, z + 2, 188, G_[1])
    c.over(_part(c, w, h, m0, m1, 184, 190, G_))
    for i, x in enumerate((cx - 32, cx + 13)):
        tall(x, 166, boarded=3 if i == 1 else 0)
    for i, x in enumerate(XL):
        tall(x, 246, boarded=3 if i in (0, 4) else 0, broken=i == 2)
    # the veranda, right across: its roof, its posts; the middle stands out with a board over the steps
    vb = rect(w, h, a, 224, z, Gd - 12)
    shade(c, vb & (ys < 246), .58)
    shade(c, vb & (ys >= 246), .82)
    door_ = ['#141a20', '#1e2a32', '#2c3c46', '#3f525c', '#5a6d74', '#7d9094']
    c.box(cx - 30, 246, cx + 30, Gd - 12, PW[2])
    c.r(cx - 29, 247, cx - 28, Gd - 13, PW[4])
    for s_ in (0, 1):                                                                        # two leaves, a square of glass each. Look for the handle
        x0 = cx - 25 + s_ * 25
        c.r(x0, 252, x0 + 24, Gd - 12, OUT)
        c.r(x0 + 1, 253, x0 + 23, Gd - 12, door_[2])
        c.r(x0 + 1, 253, x0 + 1, Gd - 12, door_[4])
        c.r(x0 + 23, 253, x0 + 23, Gd - 12, door_[1])
        c.r(x0 + 5, 258, x0 + 19, 280, OUT)
        S.pane(c, x0 + 6, 259, x0 + 18, 279, False)
        for (y0, y1) in ((286, 300), (305, Gd - 17)):
            c.r(x0 + 5, y0, x0 + 19, y1, door_[1])
            c.r(x0 + 6, y1, x0 + 19, y1, door_[4])
            c.r(x0 + 19, y0 + 1, x0 + 19, y1, door_[3])
    for y in (292, 296):                                                                     # the holes it was screwed on by
        c.px(cx + 4, y, '#0c0c10')
    c.r(cx + 3, 288, cx + 6, 300, door_[3])
    c.px(cx + 4, 290, '#0c0c10')
    c.px(cx + 4, 298, '#0c0c10')
    k4 = poly(w, h, [(a + 4, 206), (z - 4, 206), (z + 10, 226), (a - 10, 226)])
    shingles(c, k4, RF, 612, lambda x, y: 3.9 - (x - 20) / 230 - (y - 206) / 60, course=7, wide=(9, 10, 11))
    c.on(Y.edge(k4), OUT)
    c.r(a - 11, 226, z + 11, 232, OUT)
    c.r(a - 10, 227, z + 10, 231, PW[3])
    c.r(a - 10, 227, z + 10, 227, PW[5])
    c.r(a - 10, 231, z + 10, 231, PW[1])
    PX = (a - 4, 76, 118, 168, 293, 343, 385, z - 3)
    for x in PX:
        c.box(x, 232, x + 7, Gd - 12, PW[3])
        c.r(x + 1, 233, x + 1, Gd - 13, PW[5])
        c.r(x + 6, 233, x + 6, Gd - 13, PW[1])
        c.box(x - 2, 232, x + 9, 236, PW[4])
        for s_ in (-1, 1):                                                                   # a bracket each side
            for q in range(9):
                X = (x - 1 - q) if s_ < 0 else (x + 8 + q)
                if a - 6 < X < z + 6:
                    c.r(X, 236, X, 236 + max(0, 8 - q), PW[3 if s_ > 0 else 2])
                    c.px(X, 237 + max(0, 8 - q), OUT)
    for x0, x1 in zip(PX, PX[1:]):                                                           # the rail, a stick or two short
        if x0 == 168:
            continue
        c.r(x0 + 8, Gd - 34, x1 - 1, Gd - 31, OUT)
        c.r(x0 + 8, Gd - 33, x1 - 1, Gd - 32, PW[4])
        for x in range(x0 + 11, x1 - 2, 6):
            if (x * 13) % 17 != 3:
                c.r(x, Gd - 30, x + 1, Gd - 13, PW[3])
                c.r(x + 1, Gd - 30, x + 1, Gd - 13, PW[1])
    t = Cv(w, h)                                                                             # the board over the steps: paint, and the ghost of nothing
    t.r(cx - 52, 206, cx + 52, 226, PW[2])
    t.r(cx - 52, 206, cx + 52, 206, PW[5])
    t.r(cx - 52, 226, cx + 52, 226, PW[1])
    t.on(rect(w, h, cx - 46, 210, cx + 46, 222), PW[1])
    t.on(rect(w, h, cx - 46, 210, cx + 46, 222) & (nz(w, h, 9, 613) > .1), PW[2])
    for x in (cx - 48, cx + 48):
        t.px(x, 209, IRN[0])
        t.px(x, 223, IRN[0])
    W.ring_out(t)
    c.over(t)
    c.box(a - 8, Gd - 12, z + 8, Gd - 8, PW[3])
    c.r(a - 7, Gd - 11, z + 7, Gd - 11, PW[5])
    c.box(a - 5, Gd - 8, z + 5, Gd, G_[1])
    for x in range(a - 3, z + 5, 5):
        c.r(x, Gd - 7, x + 1, Gd - 1, PW[1])
    t = Cv(w, h)                                                                             # wicker chairs, turned round: you see their backs
    for x in (52, 93, 138, 316, 361):
        kk = ell(w, h, x, Gd - 32, 9, 9) & (ys < Gd - 26) | rect(w, h, x - 9, Gd - 32, x + 9, Gd - 20)
        t.on(kk, WTH[4])
        t.on(kk & ((xs + ys) % 4 == 0), WTH[2])
        t.on(kk & ((xs - ys) % 4 == 0), WTH[3])
        t.on(kk & (xs > x + 5), WTH[2])
        t.r(x - 8, Gd - 19, x - 6, Gd - 13, WTH[2])
        t.r(x + 6, Gd - 19, x + 8, Gd - 13, WTH[2])
    W.ring_out(t)
    c.over(t)
    step(c, cx - 44, cx + 44, Gd - 12, 3, G_, 4)
    W.ring_out(c)
    # ivy up the left end, brown in it already
    rng = np.random.default_rng(614)
    t = Cv(w, h)
    wall = c.m.copy()
    for i in range(520):
        f_ = rng.random()
        y = Gd - int(f_ * 200)
        x = 34 + int(rng.normal(0, 4 + 12 * (1 - f_)) + 5 * np.sin(y / 17.))
        if 20 < x < 80 and wall[y, x:x + 3].all():
            R = (MOS, OXR)[1] if rng.random() < .18 else MOS
            t.grid(x, y, ".a.\naab\n.b.", {'a': R[2 if rng.random() < .6 else 3], 'b': R[1]})
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a - 6, cx - 56)
    S.under(c, Gd + 1, cx + 56, z + 6)
    S.shrub(c, 418, Gd + 2, 20, 18, 615)
    S.shrub(c, 398, Gd + 2, 14, 12, 616)
    weeds(c, Gd + 3, ((60, 84), (110, 150), (300, 340), (440, 456)), 617)
    return c


def _part(c, w, h, x0, x1, y0, y1, R):
    """a strip of the middle's own stone, laid back over what crossed it"""
    t = Cv(w, h)
    k = rect(w, h, x0 + 1, y0, x1 - 1, y1)
    S3.rubble(t, k, R, 610, course=11)
    shade(t, k & (grid(w, h)[1] > x1 - 12), .84)
    return t


FEET = {'inn': (200, 292), 'surgery': (124, 244), 'printer': (120, 244), 'kerrigan': (136, 202), 'iris': (106, 250), 'chapel': (150, 388), 'mosshut': (96, 194), 'rest': (234, 336)}
MAKE = {'inn': inn, 'surgery': surgery, 'printer': printer, 'kerrigan': kerrigan, 'iris': iris, 'chapel': chapel, 'mosshut': mosshut, 'rest': rest}
