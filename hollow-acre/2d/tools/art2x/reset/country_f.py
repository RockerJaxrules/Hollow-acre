#!/usr/bin/env python3
"""country_f.py: what stands outside the town: the orchard house and its cider barn, Corwin's gas station, the water tower.
Drawn like the rest with the parts of town2_f.py: light from the upper left, one art px to one game px, 32 to a pace."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from town2_f import *
from homes_f import PLA, TAR
from road_f import text, wide
import house3 as H

BLS = ['#3c1a20', '#682a2c', '#94403a', '#b65a48', '#cf7c60', '#e4a586']                 # the red of a good apple, forty years in the sun
AGR = ['#26361f', '#3f5a2c', '#5e7f3a', '#83a44e', '#abc570', '#d3e0a0']                 # green apples: the door and the shutters
APL = [('#8c2a26', '#c0402f', '#e0705a'), ('#9a5a1e', '#d8963a', '#f2c868'), ('#4f6a28', '#86a03c', '#bccb68')]
CR = CRM + [CRM[4]]


def apple(c, x, y, v, clip=None):
    d, m, l = APL[v % 3]
    c.grid(x, y, ".ab.\nabbd\nbbbd\n.dd.", {'a': l, 'b': m, 'd': d}, clip)


def applecrate(c, x, foot, w=26, h=15, seed=0, mix=(0, 0, 1)):
    """a slatted crate, heaped"""
    rng = np.random.default_rng(seed)
    t = Cv(c.w, c.h)
    for row, dy in ((2, -7), (1, -4), (0, -1)):
        n = (w - 4) // 4 - row
        for i in range(n):
            apple(t, x + 2 + row * 2 + i * 4 + int(rng.integers(0, 2)), foot - h + dy + int(rng.integers(0, 2)), int(rng.choice(mix)))
    W.ring_out(t)
    c.over(t)
    c.box(x, foot - h, x + w, foot, OAK[1])
    for y in (foot - h + 1, foot - h // 2):
        c.r(x + 1, y, x + w - 1, y + h // 2 - 2, OAK[3])
        c.r(x + 1, y, x + w - 1, y, OAK[5])
    for a in (x + 1, x + w - 3):
        c.r(a, foot - h + 1, a + 2, foot - 1, OAK[4] if a == x + 1 else OAK[2])
        c.px(a + 1, foot - h + 3, IRN[0])
        c.px(a + 1, foot - 4, IRN[0])


def ladder(c, x0, y0, x1, y1, wd=13, R=OAK, step=9, taper=.35):
    """an apple picker's: wide at the foot, close at the top. (x0, y0) its foot, (x1, y1) its top, middle line"""
    t = Cv(c.w, c.h)
    n = abs(y0 - y1)
    for i in range(n + 1):
        f = i / n
        x, y, q = x0 + (x1 - x0) * f, y0 - i, wd / 2 * (1 - f * (1 - taper))
        for s_ in (-1, 1):
            a = int(round(x + s_ * q))
            t.r(a, y, a + 1, y, R[4] if s_ < 0 else R[3])
            t.px(a + 1, y, R[2])
        if i % step == step // 2:
            t.r(int(round(x - q)) + 2, y, int(round(x + q)) - 1, y, R[4])
            t.r(int(round(x - q)) + 2, y + 1, int(round(x + q)) - 1, y + 1, R[2])
    W.ring_out(t)
    c.over(t)


# ---------------------------------------------------------------- Orla's
def orchard(lit_=False):
    """Orla's and Bram's: apple-red boards under a leaf-green roof, a porch right across, rings of apple drying on strings, a rope ladder out of Bram's window.
    Canvas 272 x 250, foot (128, 238)"""
    return tidy(_orchard, lit_, 74)


def _orchard(lit_):
    w, h, cx, Gd = 272, 250, 128, 237
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ev, pe = 30, 226, 100, 150                                                        # walls, the main eave, the porch's eave
    chimney(c, 182, 202, 26, 62, STN, 401, brick=True)
    k = rect(w, h, a, ev - 4, z, Gd - 9)
    S.boards(c, k, BLS, 402, step=6)
    H.turn(c, k, z, 26, 975, course=6)
    c.r(a - 1, ev - 4, a - 1, Gd, OUT)
    c.r(z + 1, ev - 4, z + 1, Gd, OUT)
    corner(c, a, ev, Gd - 9, CR)
    corner(c, z - 5, ev, Gd - 9, CR, True)
    # the main roof, from the side: a green one
    rf = poly(w, h, [(a - 2, 46), (z + 2, 46), (z + 15, ev), (a - 15, ev)])
    shingles(c, rf, FRN, 403, lambda x, y: 4.1 - (x - 30) / 120 - (y - 46) / 80, course=9, grow=.7)
    c.r(a - 3, 43, z + 3, 47, OUT)
    c.r(a - 2, 44, z + 2, 46, FRN[4])
    c.r(a - 2, 46, z + 2, 46, FRN[2])
    c.on(Y.edge(rf), OUT)
    H.butts(c, a - 16, z + 16, ev - 1, FRN, 944)
    H.under_eave(c, k, ev + 5, 11, 945)
    # upstairs: Orla's window and the spare one, small under the eave
    for x in (58, 184):
        win(c, x, 112, x + 21, 128, CR, lit_ and x == 184, bars=(1, 0), sill=False, curtain=[OUT, AGR[1], AGR[3], AGR[5]])
    # the gable in the middle, Bram's window in it
    t = Cv(w, h)
    k2 = poly(w, h, [(cx - 36, 70), (cx, 34), (cx + 36, 70), (cx + 36, 136), (cx - 36, 136)])
    S.boards(t, k2, BLS, 404, step=6)
    fs = k2 & (ys < 66)                                                                      # its top in fish scales
    ty, tx = np.nonzero(fs)
    for y in range(34, 67, 5):
        for x in range(cx - 40 + (y // 5 % 2) * 4, cx + 40, 8):
            t.on(ell(w, h, x, y, 4.2, 4.6) & (ys >= y) & fs, BLS[4] if x < cx else BLS[3])
            t.on(ell(w, h, x, y, 4.2, 4.6) & ~ell(w, h, x, y - 1, 4.2, 4.6) & (ys >= y) & fs, BLS[1])
    H.turn(t, k2, cx + 36, 14, 913, course=6)
    shade(t, k2 & (ys < 41 + np.abs(xs - cx) + 6), .74)
    t.on(Y.edge(k2), OUT)
    c.over(t)
    for q in range(48):
        for s_ in (-1, 1):
            x, y = cx + s_ * q, 27 + q
            c.r(x, y - 1, x, y + 8, OUT)
            c.r(x, y, x, y + 3, FRN[4 if s_ < 0 else 2])
            c.px(x, y, FRN[5 if s_ < 0 else 3])
            c.r(x, y + 4, x, y + 7, CRM[4 if s_ < 0 else 2])
    win(c, cx - 13, 80, cx + 12, 112, CR, lit_, bars=(1, 1), curtain=[OUT, SBL[2], SBL[4], '#c8dfe0'])
    # the porch: its roof, its posts, its floor
    k3 = rect(w, h, a, pe, z, Gd - 10)
    shade(c, k3 & (ys < pe + 20), .66)
    shade(c, k3 & (ys >= pe + 20), .90)
    foot = Gd - 10
    door(c, cx, foot, 28, 56, AGR, CR, lit_, 'dutch')
    for x in (50, 172):
        win(c, x, 172, x + 34, 204, CR, lit_, bars=(2, 1), curtain=[OUT, RED[1], RED[3], '#ecd2b8'])
    lantern(c, cx + 25, 172, lit_)
    c.box(a - 8, Gd - 10, z + 8, Gd - 6, WTH[3])
    c.r(a - 7, Gd - 9, z + 7, Gd - 9, WTH[5])
    c.box(a - 4, Gd - 6, z + 4, Gd, DRK)
    for x in range(a - 2, z + 4, 4):
        c.r(x, Gd - 5, x, Gd - 1, CRM[2])
    k4 = poly(w, h, [(a + 2, 128), (z - 2, 128), (z + 15, pe), (a - 15, pe)])
    shingles(c, k4, FRN, 405, lambda x, y: 4.4 - (x - 30) / 130 - (y - 128) / 40, course=7, grow=.6)
    c.on(Y.edge(k4), OUT)
    c.r(a - 13, pe + 4, z + 13, pe + 8, OUT)
    c.r(a - 12, pe + 4, z + 12, pe + 7, CRM[2])
    c.r(a - 12, pe + 7, z + 12, pe + 7, CRM[1])
    H.butts(c, a - 16, z + 16, pe - 1, FRN, 946)
    P_ = (a - 6, 96, 154, z + 1)
    for x in P_:
        c.box(x, pe + 6, x + 6, Gd - 10, CRM[3])
        c.r(x + 1, pe + 7, x + 1, Gd - 11, CRM[4])
        c.r(x + 5, pe + 7, x + 5, Gd - 11, CRM[1])
        c.box(x - 2, pe + 6, x + 8, pe + 9, CRM[4])
        c.box(x - 2, Gd - 15, x + 8, Gd - 10, CRM[4])
    # apple rings on strings, post to post
    for (x0, x1, sd) in ((P_[0] + 7, P_[1] - 1, 1), (P_[2] + 7, P_[3] - 1, 2)):
        rng = np.random.default_rng(sd)
        n = x1 - x0
        Q = [(x0 + i, pe + 9 + int(round(9 * (1 - ((2 * i / n) - 1) ** 2)))) for i in range(n + 1)]
        for (x, y) in Q:
            c.px(x, y, '#e8d9b0')
        for i in range(5, n - 5, 7):
            x, y = Q[i]
            c.grid(x - 2, y, ".ooo..\noaaao.\noabcao\noaccao\noaaao.\n.ooo..", {'o': '#7a3a24', 'a': ('#f0dcae', '#e6c98e', '#efd9b4')[int(rng.integers(0, 3))], 'b': '#8a5a30', 'c': '#b98c5a'})
    step(c, cx - 24, cx + 24, Gd - 9, 2, WTH, 5)
    W.ring_out(c)
    # crates on the ground at the left, the picking ladder against the roof at the right
    H.dim(c, poly(w, h, [(256, Gd), (262, Gd), (236, 92), (230, 92)]) & c.m, .8)
    ladder(c, 247, Gd, 224, 88, 17)
    applecrate(c, 14, Gd, 28, 16, 1)
    applecrate(c, 48, Gd + 1, 26, 15, 2, (1, 1, 0))
    applecrate(c, 26, Gd - 23, 26, 14, 3, (2, 2, 1))
    t = Cv(w, h)                                                                             # a basket on the porch, and what rolled out of it
    k5 = ell(w, h, 210, Gd - 16, 10, 6) & (ys > Gd - 18) | rect(w, h, 201, Gd - 19, 219, Gd - 16)
    t.on(k5, OAK[3])
    t.on(k5 & ((xs + ys) % 4 < 2), OAK[4])
    t.on(k5 & (xs > 213), OAK[2])
    for i, x in enumerate((202, 206, 210, 214)):
        apple(t, x, Gd - 23 - (i in (1, 2)) * 2, i % 2)
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a - 4, cx - 34)
    S.under(c, Gd + 1, cx + 34, z + 4)
    weeds(c, Gd + 3, ((84, 94), (166, 174), (188, 198)), 407)
    return c


# ---------------------------------------------------------------- the cider barn
def ciderbarn(lit_=False):
    """the barn between the apple rows: stone below, grey boards above, both doors back; the press inside and the crates of the day. Canvas 296 x 256, foot (148, 244)"""
    return tidy(_ciderbarn, False, 72)                                                    # nobody in it after dark


def _ciderbarn(lit_):
    w, h, cx, Gd = 296, 256, 148, 243
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ay, half, fall = 36, 260, 40, 128, 96
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wl = rect(w, h, a, ay, z, Gd) & (ys > line)
    upright(c, wl, WTH, 411, step=9)
    H.turn(c, wl, z, 28, 903, course=0)
    lo = wl & (ys > 196)
    c.on(lo, FLD[2])
    S3.rubble(c, lo, FLD, 412, course=10)
    H.turn(c, lo, z, 28, 907, course=10)
    c.r(a, 194, z, 197, OUT)
    c.r(a, 195, z, 196, OAK[2])
    c.r(a, 195, z, 195, OAK[4])
    shade(c, wl & (ys <= line + 18), .70)
    c.r(a - 1, 140, a - 1, Gd, OUT)
    c.r(z + 1, 140, z + 1, Gd, OUT)
    S.gable_roof(c, cx, ay, half, fall, 34, SHA, 413)
    S.rakes(c, cx, ay, half, fall, 6, CRM, SHA)
    # the loft door with its beam, a crate on the rope
    c.box(cx - 15, 84, cx + 14, 122, OAK[1])
    c.box(cx - 13, 86, cx + 12, 121, DRK)
    c.r(cx - 12, 108, cx + 11, 120, HAY[1])
    for x in range(cx - 12, cx + 12, 3):
        c.r(x, 104 + (x * 7 % 5), x + 1, 112, HAY[2 + (x % 2)])
    c.box(cx - 15, 122, cx + 14, 125, OAK[3])
    for s_, x in ((0, cx - 31), (1, cx + 16)):
        c.box(x, 84, x + 14, 123, AGR[2])
        for q in (x + 5, x + 10):
            c.r(q, 85, q, 122, AGR[1])
            c.r(q + 1, 85, q + 1, 122, AGR[3])
        for y in (90, 114):
            c.r(x + 1, y, x + 13, y + 2, IRN[2])
            c.r(x + 1, y, x + 13, y, IRN[4])
    c.box(cx - 3, 66, cx + 2, 76, OAK[3])
    c.r(cx - 2, 67, cx - 2, 75, OAK[5])
    c.r(cx, 76, cx, 92, '#d8c088')
    t = Cv(w, h)
    applecrate(t, cx - 11, 108, 22, 13, 5)
    c.over(t)
    # the sign: a board, an apple at each end
    c.box(cx - 46, 134, cx + 45, 152, AGR[1])
    c.r(cx - 45, 135, cx + 44, 135, AGR[3])
    c.r(cx - 45, 151, cx + 44, 151, AGR[0])
    text(c, cx - wide('CIDER', 1) // 2, 139, 'CIDER', '#f2e6c0', AGR[0])
    for x in (cx - 34, cx + 26):
        c.grid(x, 137, "....g...\n..o.go..\n.arrrrd.\narrrrrrd\narrrrrrd\nrrrrrrrd\n.rrrrrd.\n..rr.dd.", {'g': AGR[4], 'o': OAK[1], 'a': '#f0a08a', 'r': '#c8442f', 'd': '#8c2a26'})
    # the doorway, 78 wide: the press in the middle, crates, a lamp
    x0, x1, y0 = cx - 39, cx + 38, 164
    c.box(x0 - 5, y0 - 6, x1 + 5, Gd, OAK[2])
    c.r(x0 - 4, y0 - 5, x1 + 4, y0 - 4, OAK[4])
    c.r(x0 - 4, y0 - 5, x0 - 4, Gd - 1, OAK[4])
    inn = rect(w, h, x0, y0, x1, Gd - 1)
    c.on(inn, '#241a1e')
    for x in range(x0 + 4, x1, 9):
        c.r(x, y0, x, Gd - 14, '#34262a', inn)
    c.r(x0, Gd - 13, x1, Gd - 1, '#4a372c', inn)
    for y in (Gd - 9, Gd - 5):
        c.r(x0, y, x1, y, '#3a2a24', inn)
    c.on(inn & (ys > Gd - 7) & (xs < cx + 20 - (Gd - ys) * 2), '#7a5c40')
    if lit_:
        g = np.hypot(xs - cx, (ys - 182) * 1.1)
        c.on(inn & (g < 34) & (ys < Gd - 13), '#54382a')
        c.on(inn & (g < 20) & (ys < Gd - 13), '#7a4e2e')
        c.on(inn & (ys >= Gd - 13) & (np.abs(xs - cx) < 28), '#8a6238')
    t = Cv(w, h)                                                                             # the press: two posts, a beam, the screw, a slatted tub, a crock under its lip
    P = OAK if not lit_ else [M(q, '#e9a53c', .12) for q in OAK]
    for x in (cx - 18, cx + 13):
        t.r(x, 180, x + 4, Gd - 8, P[3])
        t.r(x, 180, x, Gd - 8, P[5])
        t.r(x + 4, 180, x + 4, Gd - 8, P[1])
    t.r(cx - 20, 178, cx + 19, 184, P[3])
    t.r(cx - 20, 178, cx + 19, 178, P[5])
    t.r(cx - 20, 184, cx + 19, 184, P[1])
    t.r(cx - 2, 172, cx + 1, 202, IRN[3])
    for y in range(172, 203, 3):
        t.r(cx - 2, y, cx + 1, y, IRN[1])
    t.r(cx - 12, 170, cx + 11, 172, IRN[3])
    t.r(cx - 12, 170, cx + 11, 170, IRN[4])
    t.r(cx - 10, 202, cx + 9, 206, P[2])
    t.r(cx - 10, 202, cx + 9, 202, P[4])
    for i, x in enumerate(range(cx - 12, cx + 12, 4)):
        t.r(x, 207, x + 2, 225, P[4 if i < 2 else 3 if i < 4 else 2])
        t.r(x + 3, 207, x + 3, 225, '#6a2a22')
    for y in (210, 221):
        t.r(cx - 12, y, cx + 11, y + 1, IRN[2])
        t.r(cx - 12, y, cx + 11, y, IRN[4])
    t.r(cx - 16, 226, cx + 15, 229, P[3])
    t.r(cx - 16, 226, cx + 15, 226, P[5])
    t.r(cx + 6, 230, cx + 14, Gd - 3, '#a8794c')
    t.r(cx + 6, 230, cx + 7, Gd - 3, '#d0a674')
    t.r(cx + 13, 230, cx + 14, Gd - 3, '#6e4a30')
    t.r(cx + 6, 230, cx + 14, 230, '#e0a03c')
    W.ring_out(t)
    c.over(t, 0, 0)
    applecrate(c, x0 + 1, Gd - 3, 19, 13, 6, (0, 0, 2))
    applecrate(c, x0 + 1, Gd - 24, 18, 12, 7, (1, 2, 1))
    applecrate(c, x1 - 20, Gd - 2, 20, 14, 8, (0, 1, 1))
    c.r(cx + 26, y0, cx + 26, y0 + 8, IRN[1])
    lantern(c, cx + 26, y0 + 7, lit_)
    # its two doors, folded back against the wall
    for s_, x in ((0, x0 - 50), (1, x1 + 7)):
        t = Cv(w, h)
        t.r(x, y0 - 4, x + 42, Gd - 3, AGR[2 if s_ else 3])
        for i, q in enumerate(range(x, x + 43, 7)):
            t.r(q, y0 - 4, q, Gd - 3, AGR[1])
            t.r(q + 1, y0 - 4, q + 1, Gd - 3, AGR[3 if s_ else 4])
        n = Gd - y0 - 8
        for i in range(43):
            y = Gd - 8 - int(i * (n - 6) / 42) if not s_ else y0 + 4 + int(i * (n - 6) / 42)
            t.r(x + i, y - 3, x + i, y + 3, CRM[3])
            t.px(x + i, y - 3, CRM[4])
            t.px(x + i, y + 3, CRM[1])
        for (p, q, r_, s2) in ((x, y0 - 4, x + 42, y0 + 1), (x, Gd - 8, x + 42, Gd - 3), (x, y0 - 4, x + 4, Gd - 3), (x + 38, y0 - 4, x + 42, Gd - 3)):
            t.r(p, q, r_, s2, CRM[3])
            t.r(p, q, r_, q, CRM[4])
            t.r(p, s2, r_, s2, CRM[1])
        W.ring_out(t)
        c.over(t)
    c.box(x0 - 54, y0 - 9, x1 + 54, y0 - 6, IRN[2])
    c.r(x0 - 53, y0 - 8, x1 + 53, y0 - 8, IRN[4])
    footing(c, a, x0 - 6, Gd - 3, Gd, STN, 414)
    footing(c, x1 + 6, z, Gd - 3, Gd, STN, 415)
    c.box(x0 - 6, Gd - 2, x1 + 6, Gd + 2, STN[3])
    c.r(x0 - 5, Gd - 1, x1 + 5, Gd - 1, STN[5])
    W.ring_out(c)
    S.under(c, Gd + 1, a, x0 - 8)
    S.under(c, Gd + 1, x1 + 8, z)
    S.shrub(c, 48, Gd + 2, 14, 13, 416)
    weeds(c, Gd + 3, ((66, 80), (214, 228), (246, 262)), 417)
    return c


# ---------------------------------------------------------------- Corwin's
def visible(c, x, foot, lit_, v=0):
    """a pump of the old kind: you pull the lever and see what you've bought, in a glass on its top. x: its middle. 74 px tall"""
    R = [['#143236', '#1f5054', '#2f7470', '#4e9a8c', '#86c3ac', '#bfe0cc'], RED + ([RED[-1]] if len(RED) < 6 else [])][v]
    t = Cv(c.w, c.h)
    t.r(x - 8, foot - 5, x + 8, foot, R[1])
    t.r(x - 8, foot - 5, x + 8, foot - 5, R[3])
    for q in range(foot - 37, foot - 5):                                                     # the body, a drum
        t.r(x - 6, q, x + 6, q, R[2])
        t.r(x - 5, q, x - 3, q, R[4])
        t.px(x - 2, q, R[3])
        t.r(x + 4, q, x + 6, q, R[1])
    for q in (foot - 37, foot - 22):
        t.r(x - 7, q, x + 7, q + 1, R[3])
        t.r(x + 3, q, x + 7, q + 1, R[1])
    t.r(x - 3, foot - 34, x + 3, foot - 26, '#efe6cc')
    t.r(x - 2, foot - 32, x + 2, foot - 32, '#5a4a40')
    t.r(x - 2, foot - 29, x + 1, foot - 29, '#5a4a40')
    for q in range(foot - 62, foot - 38):                                                    # the glass, amber two thirds up
        am = q > foot - 55
        t.r(x - 6, q, x + 6, q, ('#d8913a' if lit_ else '#c98a3c') if am else '#8fb0b4')
        t.r(x - 5, q, x - 4, q, '#f6d79a' if am else '#d8e8e4')
        t.r(x + 4, q, x + 6, q, '#8a5422' if am else '#5f8288')
    t.r(x - 6, foot - 55, x + 6, foot - 55, '#f2c46c')
    for q in range(foot - 60, foot - 39, 5):
        t.r(x + 1, q, x + 2, q, '#efe6cc')
    for q in (-7, 7):
        t.r(x + q, foot - 63, x + q, foot - 38, IRN[3] if q < 0 else IRN[1])
    t.r(x - 8, foot - 65, x + 8, foot - 63, R[3])
    t.r(x - 8, foot - 65, x + 8, foot - 65, R[4])
    W.ring_out(t)
    g = Cv(c.w, c.h)                                                                         # the globe on top
    e = ell(c.w, c.h, x, foot - 71, 6.4, 6.4)
    ys, xs = grid(c.w, c.h)
    g.on(e, '#ffe9b0' if lit_ else '#e6dfc8')
    g.on(e & (xs + ys > x + foot - 68), '#f0c878' if lit_ else '#b8b0a0')
    g.on(ell(c.w, c.h, x - 2, foot - 73, 2, 2), '#fffbe6' if lit_ else '#fbf6e4')
    W.ring_out(g)
    c.over(g)
    c.over(t)
    # the hose, up from the body and down again, the lever
    P_ = [(x + 8, foot - 34), (x + 11, foot - 31), (x + 12, foot - 24), (x + 12, foot - 16), (x + 10, foot - 11), (x + 7, foot - 12)]
    for (p, q) in zip(P_, P_[1:]):
        n = max(abs(q[0] - p[0]), abs(q[1] - p[1]))
        for i in range(n + 1):
            a_, b_ = int(round(p[0] + (q[0] - p[0]) * i / n)), int(round(p[1] + (q[1] - p[1]) * i / n))
            c.r(a_, b_, a_ + 1, b_, '#2a2428')
    c.r(x + 7, foot - 38, x + 13, foot - 36, T.GLD[2])
    c.px(x + 13, foot - 38, T.GLD[3])


def gas(lit_=False):
    """Corwin's: a white box with a green lip, one roof out over the pumps, GAS stood up on it; in the window a calendar of a year long gone. Canvas 312 x 216, foot (126, 204)"""
    return tidy(_gas, lit_, 78)


def _gas(lit_):
    w, h, cx, Gd = 312, 216, 126, 203
    c = Cv(w, h)
    ys, xs = grid(w, h)
    PT = ['#143236', '#1f5054', '#2f7470', '#4e9a8c', '#86c3ac', '#bfe0cc']
    a, z, top, cy = 22, 208, 64, 88                                                         # walls; the parapet's top; the canopy's top
    k = rect(w, h, a, top, z, Gd)
    c.on(k, PLA[4])
    f = nz(w, h, 24, 431)
    c.on(k & (f > .7), PLA[5])
    c.on(k & (f < -.9), PLA[3])
    H.turn(c, k & (ys <= 166), z, 30, 947, course=11, d=.34)
    lo = k & (ys > 168)                                                                      # green tiles to the knee
    c.on(lo, PT[2])
    for y in range(169, Gd, 7):
        c.r(a, y, z, y, PT[3], lo)
        c.r(a, y + 6, z, y + 6, PT[1], lo)
        for x in range(a + (y // 7 % 2) * 6, z, 12):
            c.r(x, y, x, y + 6, PT[1], lo)
    c.r(a, 166, z, 168, OUT)
    c.r(a, 167, z, 167, PT[4])
    H.turn(c, lo, z, 26, 913, course=8)
    rng = np.random.default_rng(432)                                                         # damp, and what the rain has brought down
    for x, n_ in ((a + 4, 15), (z - 13, 22)):                                                 # two old runs of water under the canopy's ends
        for q in range(9):
            c.r(x + q, 106, x + q, 122 + int(n_ * (1 - abs(q - 4) / 5.) * (1 if q % 2 else .6)), PLA[3], k)
    c.r(a - 1, top, a - 1, Gd, OUT)
    c.r(z + 1, top, z + 1, Gd, OUT)
    H.flat(c, a - 5, z + 5, 32, top - 5, 11, ['#3c3a44', '#57545c', '#74706f', '#918b82', '#aca595', '#c5bda8'], 948, lip=PT)
    for x, y in ((66, 38), (150, 42)):                                                        # a vent and the stove's pipe, up there
        H.dim(c, rect(w, h, x + 8, y + 8, x + 22, y + 11) & c.m, .8)
        c.box(x, y - 10, x + 8, y + 10, IRN[3])
        c.r(x + 1, y - 9, x + 2, y + 9, IRN[4])
        c.box(x - 2, y - 13, x + 10, y - 9, IRN[2])
        c.r(x - 1, y - 12, x + 9, y - 12, IRN[4])
    c.box(a - 5, top - 6, z + 5, top + 3, PT[3])                                              # the parapet's lip
    c.r(a - 4, top - 5, z + 4, top - 5, PT[5])
    c.r(a - 4, top + 1, z + 4, top + 2, PT[1])
    # behind the glass
    foot = Gd - 5
    door(c, cx, foot, 29, 58, PT, CR, lit_, 'shop')
    g = win(c, 38, 132, 92, 160, CR, lit_, bars=(1, 0))
    g = rect(w, h, 38, 132, 92, 160)
    m = lambda v: M(v, DIM[2], .30) if lit_ else M(v, GLS[1], .22)
    c.box(43, 135, 59, 154, m('#efe6cc'))                                                  # the calendar: a hill, a red number, every day crossed
    c.r(44, 136, 58, 142, m('#7fa4b0'))
    c.r(44, 140, 58, 142, m('#7d8f52'))
    c.r(49, 138, 54, 142, m('#a8b06a'))
    c.r(45, 144, 49, 144, m('#b8452f'))
    for y in range(146, 154, 2):
        for x in range(45, 58, 2):
            c.px(x, y, m('#6a5a50') if y < 152 else m('#b8452f') if x == 51 else m('#efe6cc'))
    t = Cv(w, h)                                                                             # oil, stacked three, two, one
    for (r_, n) in ((0, 3), (1, 2), (2, 1)):
        for i in range(n):
            x, y = 67 + r_ * 4 + i * 8, 154 - r_ * 7
            t.r(x, y, x + 6, y + 6, m(('#c8442f', '#3f6f8c', '#c99b3a')[(r_ + i) % 3]))
            t.r(x, y, x + 6, y, m('#efe6cc'))
            t.r(x + 5, y + 1, x + 6, y + 6, m('#5a2a26'))
            t.r(x + 1, y + 3, x + 4, y + 3, m('#efe6cc'))
    c.over(t)
    c.r(64, 132, 65, 160, CRM[3])
    c.r(65, 132, 65, 160, CRM[1])
    win(c, 160, 132, 190, 160, CR, lit_, bars=(1, 1), curtain=[OUT, AGR[1], AGR[2], AGR[4]])
    # the roof out over the pumps
    under_ = k & (ys > cy + 14) & (ys < cy + 34)
    H.under_eave(c, k, cy + 17, 17, 950)
    H.flat(c, 12, 298, cy - 13, cy, 8, CRM + [CRM[-1]], 949, seam=26, lip=PT)
    c.box(12, cy, 298, cy + 16, CRM[3])
    c.r(13, cy + 1, 297, cy + 1, CRM[4])
    c.r(13, cy + 12, 297, cy + 15, PT[2])
    c.r(13, cy + 12, 297, cy + 12, PT[4])
    c.r(13, cy + 15, 297, cy + 15, PT[1])
    text(c, 104, cy + 3, 'CORWIN\'S', RED[1])
    text(c, 28, cy + 3, 'OIL  AIR', PT[1])
    text(c, 212, cy + 3, 'SINCE 1931', PT[1])
    for (x, y, n) in ((186, cy + 12, 6), (62, cy + 12, 9), (284, cy + 8, 8)):                # rust where the nails are
        for q in range(n):
            c.px(x, y + q % 5, RST[1])
            c.px(x + 1, y + q % 4, RST[2])
    # GAS, stood up on it, one letter gone a little sideways
    for x in (218, 244, 270):
        c.r(x, cy - 40, x + 1, cy - 1, IRN[1])
        c.r(x, cy - 40, x, cy - 1, IRN[3])
    c.box(206, cy - 30, 284, cy - 28, IRN[2])
    c.box(206, cy - 12, 284, cy - 10, IRN[2])
    t = Cv(w, h)
    on = lit_
    x = 210
    for i, ch in enumerate('GAS'):
        text(t, x, cy - 39 + (i == 1), ch, '#ff8a5c' if on else RED[3], None, 4)
        x += (G.wide(ch) + 2) * 4
    q = t.m.copy()
    u = Cv(w, h)
    u.on(np.roll(np.roll(q, 2, 0), 2, 1), RED[0])
    u.a[q] = t.a[q]
    u.on(q & ~np.roll(q, 1, 0), '#ffd9a0' if on else RED[4])
    W.ring_out(u)
    c.over(u)
    # its two posts and the kerb the pumps stand on
    for x in (214, 284):
        c.box(x, cy + 16, x + 6, Gd - 4, CRM[3])
        c.r(x + 1, cy + 17, x + 1, Gd - 5, CRM[4])
        c.r(x + 5, cy + 17, x + 5, Gd - 5, CRM[1])
        c.r(x + 1, Gd - 34, x + 5, Gd - 5, PT[2])
        c.r(x + 1, Gd - 34, x + 1, Gd - 5, PT[4])
        c.r(x + 5, Gd - 34, x + 5, Gd - 5, PT[1])
    c.box(210, Gd - 5, 298, Gd, STN[3])
    c.r(211, Gd - 4, 297, Gd - 4, STN[5])
    c.r(211, Gd - 1, 297, Gd - 1, STN[1])
    for x in (238, 266):
        c.r(x, Gd - 4, x, Gd - 1, STN[1])
    footing(c, a, z, Gd - 3, Gd, STN, 433)
    step(c, cx - 21, cx + 21, Gd - 5, 1, STN, 6)
    lantern(c, cx + 24, 146, lit_)
    W.ring_out(c)
    visible(c, 236, Gd - 4, lit_, 0)
    visible(c, 264, Gd - 4, lit_, 1)
    # a red cooler by the wall, two crates of empties, a can for water
    t = Cv(w, h)
    t.r(54, Gd - 24, 88, Gd - 4, RED[2])
    t.r(54, Gd - 24, 88, Gd - 24, RED[4])
    t.r(54, Gd - 24, 55, Gd - 4, RED[3])
    t.r(85, Gd - 23, 88, Gd - 4, RED[1])
    t.r(52, Gd - 28, 90, Gd - 25, CRM[3])
    t.r(52, Gd - 28, 90, Gd - 28, CRM[4])
    t.r(57, Gd - 3, 59, Gd, IRN[2])
    t.r(83, Gd - 3, 85, Gd, IRN[2])
    text(t, 71 - wide('COLD') // 2, Gd - 18, 'COLD', '#f2e6c0', RED[0])
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)
    t.over(F.crate(), 14, Gd - 32)
    c.over(t)
    S.under(c, Gd + 1, a, cx - 24)
    S.under(c, Gd + 1, cx + 24, z)
    weeds(c, Gd + 3, ((44, 54), (92, 104), (150, 162), (184, 204), (286, 300)), 434)
    return c


# ---------------------------------------------------------------- the water tower
def watertower(lit_=False):
    """the hollow's own landmark: a riveted tank under a red hat, on four legs, its name across it. The lamp on its top is lit at night. Canvas 176 x 444, foot (88, 434)"""
    return tidy(_watertower, lit_, 56)


def _watertower(lit_):
    w, h, cx, Gd = 176, 444, 88, 433
    c = Cv(w, h)
    ys, xs = grid(w, h)
    TK = ['#3c4a4c', '#667877', '#8fa09a', '#b6c2b4', '#d6dbc8', '#eef0de']                  # its paint: a green so pale it's nearly white
    LG = ['#232228', '#3a3a42', '#565761', '#777b82', '#9da2a4', '#c4c8c4']
    HT = ['#3c1a1e', '#6a2a2a', '#96402f', '#b85a3e', '#d47e58', '#eeb088']
    t0, t1, rr = 70, 158, 56                                                                 # the tank's top and foot, its half width
    hx = lambda s_, y: cx + s_ * (44 + (y - t1) * 22 / (Gd - t1))                            # where a front leg is at y
    bx = lambda s_, y: cx + s_ * (24 + (y - t1) * 14 / (Gd - t1))                            # a back one

    def line(p, q, wd, R, i, clip=None):
        n = int(max(abs(q[0] - p[0]), abs(q[1] - p[1]))) or 1
        for e in range(n + 1):
            x, y = p[0] + (q[0] - p[0]) * e / n, p[1] + (q[1] - p[1]) * e / n
            x, y = int(round(x)), int(round(y))
            if abs(q[0] - p[0]) > abs(q[1] - p[1]):
                c.r(x, y, x, y + wd - 1, R[i], clip)
                if wd > 2:
                    c.px(x, y, R[min(5, i + 1)], clip)
                    c.px(x, y + wd - 1, R[max(0, i - 1)], clip)
            else:
                c.r(x, y, x + wd - 1, y, R[i], clip)
                if wd > 2:
                    c.px(x, y, R[min(5, i + 1)], clip)
                    c.px(x + wd - 1, y, R[max(0, i - 1)], clip)
    LV = [t1 + 8, 238, 312, 384]                                                             # its three rings
    for s_ in (-1, 1):                                                                       # the back legs, darker, in the others' shade
        line((bx(s_, t1), t1), (bx(s_, Gd - 16), Gd - 16), 4, LG, 1)
        c.box(int(bx(s_, Gd - 16)) - 4, Gd - 18, int(bx(s_, Gd - 16)) + 8, Gd - 12, STN[2])
    for y0, y1 in zip(LV, LV[1:]):
        line((bx(-1, y0), y0), (bx(1, y1), y1), 1, LG, 1)
        line((bx(1, y0), y0), (bx(-1, y1), y1), 1, LG, 1)
        line((bx(-1, y1), y1 - 3), (bx(1, y1), y1 - 3), 2, LG, 1)
    c.r(cx - 5, t1, cx + 4, Gd - 6, LG[2])                                                   # the pipe down the middle
    c.r(cx - 5, t1, cx - 5, Gd - 6, OUT)
    c.r(cx + 4, t1, cx + 4, Gd - 6, OUT)
    c.r(cx - 3, t1, cx - 2, Gd - 6, LG[4])
    c.r(cx + 2, t1, cx + 3, Gd - 6, LG[1])
    for y in range(t1 + 40, Gd - 10, 44):
        c.box(cx - 7, y, cx + 6, y + 3, LG[3])
    c.box(cx - 13, Gd - 14, cx + 12, Gd - 5, STN[3])
    c.r(cx - 12, Gd - 13, cx + 11, Gd - 13, STN[5])
    for y0, y1 in zip(LV, LV[1:] + [Gd - 6]):                                                # rods crossed between the front legs
        if y1 < Gd - 20:
            line((hx(-1, y0), y0), (hx(1, y1), y1), 2, LG, 3)
            line((hx(1, y0), y0), (hx(-1, y1), y1), 2, LG, 2)
            c.box(cx - 4, int((y0 + y1) / 2) - 4, cx + 4, int((y0 + y1) / 2) + 4, LG[3])
    for y in LV:
        x0, x1 = int(hx(-1, y)), int(hx(1, y))
        c.box(x0, y - 3, x1, y + 2, LG[3])
        c.r(x0 + 1, y - 2, x1 - 1, y - 2, LG[5])
        c.r(x0 + 1, y + 1, x1 - 1, y + 1, LG[1])
    for s_ in (-1, 1):                                                                       # the front legs
        for y in range(t1, Gd - 5):
            x = int(round(hx(s_, y)))
            c.r(x - 4, y, x + 4, y, OUT)
        for y in range(t1, Gd - 5):
            x = int(round(hx(s_, y)))
            c.r(x - 3, y, x + 3, y, LG[3])
            c.r(x - 3, y, x - 2, y, LG[5])
            c.r(x + 2, y, x + 3, y, LG[1])
            if y % 9 == 0:
                c.px(x, y, LG[1])
        x = int(hx(s_, Gd))
        c.box(x - 10, Gd - 9, x + 10, Gd, STN[3])
        c.r(x - 9, Gd - 8, x + 9, Gd - 8, STN[5])
        c.r(x + 6, Gd - 7, x + 9, Gd - 1, STN[1])
        c.box(x - 6, Gd - 12, x + 6, Gd - 9, LG[2])
    for y in range(t1 + 20, Gd - 46):                                                        # the ladder up the left leg; it stops well over a child's head
        x = int(round(hx(-1, y))) + 9
        c.px(x, y, LG[4])
        c.px(x + 7, y, LG[2])
        if y % 6 == 0:
            c.r(x, y, x + 7, y, LG[4])
            c.r(x, y + 1, x + 7, y + 1, LG[0])
    # the tank
    u = (xs - cx) / rr
    bow = 5 * np.sqrt(np.clip(1 - u ** 2, 0, 1))
    k = (np.abs(u) <= 1) & (ys > t0 + bow * .6) & (ys < t1 + bow)
    lt = 4.55 - 2.9 * np.abs(u + .42) ** 1.5
    c.on(k, TK[2])
    q = np.clip(np.round(lt + .10 * nz(w, h, 30, 441)), 0, 5).astype(int)
    for i in range(6):
        c.on(k & (q == i), TK[i])
    for j in range(1, 4):                                                                    # the plates: three rings of them, riveted
        y = t0 + j * 23
        sel = k & (np.abs(ys - (y + bow)) < .6)
        c.on(sel, TK[1])
        c.on(k & (np.abs(ys - (y + 1 + bow)) < .6) & (u < .3), TK[5])
        c.on(k & (np.abs(ys - (y - 2 + bow)) < .6) & (xs % 5 == 0), TK[1])
    for (v, r0, r1) in ((-.72, 0, 1), (-.1, 0, 1), (.6, 0, 1), (-.45, 3, 4), (.32, 3, 4), (.82, 3, 4)):
        x = int(cx + v * rr)
        y0 = t0 + r0 * 23 + 6
        c.r(x, y0, x, y0 + 20, TK[1], k)
    rng = np.random.default_rng(442)                                                         # rust under the hat and off the rivets
    for i in range(20):
        x = int(rng.integers(cx - rr + 4, cx + rr - 4))
        y = t0 + int(rng.choice((6, 27, 50, 73))) + int(rng.integers(0, 3))
        L = int(rng.integers(5, 17))
        for e in range(L):
            c.px(x, y + e, RST[1] if e < L * .6 else M(RST[2], TK[3], .5), k)
            if e < L // 3:
                c.px(x + 1, y + e, RST[2], k)
    # its name, two lines, painted by hand and gone over once
    for (s, y) in (('MARROW', 99), ('HOLLOW', 118)):
        x = cx - wide(s, 2) // 2
        for i, ch in enumerate(s):                                                            # each letter sits on the bow of the plates
            q = x + G.wide(ch) - cx
            text(c, x, y + int(round(5 * np.sqrt(1 - (q / rr) ** 2))), ch, RED[2] if q < 22 else RED[1], None, 2)
            x += (G.wide(ch) + 1) * 2
    c.on(Y.edge(k), OUT)
    # the walk round it and its rail
    c.box(cx - 66, t1 + 2, cx + 66, t1 + 8, LG[2])
    c.r(cx - 65, t1 + 3, cx + 65, t1 + 3, LG[5])
    c.r(cx - 65, t1 + 7, cx + 65, t1 + 7, LG[0])
    for x in range(cx - 66, cx + 67, 11):
        c.r(x, t1 - 15, x, t1 + 2, OUT if x in (cx - 66, cx + 66) else LG[1])
        c.r(x + 1, t1 - 15, x + 1, t1 + 2, LG[4] if x < cx + 60 else LG[1])
    for y in (t1 - 16, t1 - 8):
        c.r(cx - 66, y, cx + 67, y, LG[4])
        c.r(cx - 66, y + 1, cx + 67, y + 1, LG[0])
    # the hat: tin sheets to a point, its rim
    apx = 20
    hw = lambda y: (y - apx) / (t0 - apx) * (rr + 7)
    k = (np.abs(xs - cx) <= hw(ys)) & (ys >= apx) & (ys <= t0 + 5 * np.sqrt(np.clip(1 - ((xs - cx) / (rr + 7)) ** 2, 0, 1)))
    v = (xs - cx) / np.maximum(1, hw(ys))
    q = np.clip(np.round(4.3 - 3 * np.abs(v + .45) ** 1.2 + .3 * nz(w, h, 18, 443)), 1, 5).astype(int)
    for i in range(6):
        c.on(k & (q == i), HT[i])
    for r_ in (-.8, -.52, -.2, .14, .46, .76):
        for y in range(apx + 6, t0 + 6):
            x = int(round(cx + r_ * hw(y)))
            c.px(x, y, HT[1], k)
            c.px(x + 1, y, HT[5 if r_ < 0 else 3], k)
    c.on(k & ~np.roll(k, -2, 0), HT[1])
    c.on(Y.edge(k), OUT)
    c.box(cx - 5, 12, cx + 4, 22, HT[2])
    c.r(cx - 4, 13, cx - 3, 21, HT[4])
    c.r(cx - 1, 6, cx, 12, IRN[2])
    W.ring_out(c)
    c.grid(cx - 4, 1, "..oooo..\n.oabbco.\noabbbbco\nobbbbbco\nobbbbcco\n.obbcco.\n..oooo..", {'o': OUT, 'a': '#ffd6c0' if lit_ else '#e8a898', 'b': '#ff5a3c' if lit_ else '#a83a30', 'c': '#d8301e' if lit_ else '#7a2622'})
    weeds(c, Gd + 3, ((8, 18), (36, 46), (78, 100), (132, 142), (160, 170)), 444)
    return c


FEET = {'orchard': (128, 238), 'ciderbarn': (148, 244), 'gas': (126, 204), 'watertower': (88, 434)}
MAKE = {'orchard': orchard, 'ciderbarn': ciderbarn, 'gas': gas, 'watertower': watertower}
