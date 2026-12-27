"""vale_f.py: Iris Vale's room, the sewing room she lives in. The same room in both places the script gives her: over the post office while the river is between her and home, then in her lilac house in
Wickham. A north window, a lamp on its sill that goes left to right when she says good night, patterns by size, curtains for everybody and later coats for everybody; a chair nobody can sit on for sleeves.

13 paces by 8. roomkit_f.py gives the beam and the side walls; every piece is drawn here by itself. Light from the upper left; by night the iron stove, the lamp on the sill, the lamp by the armchair.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # lines, not furniture: a bar with a lit edge, a round with an outline, a thin shade on the wall
from carp_f import P, grain, stamp                                                                   # an outlined shape in one colour, strokes along the wood, small things dot by dot
from fenn_f import bx                                                                                # a flat face with an outline

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#7a4a2c', '#ac7646', '#c6925a', '#d9ae76', '#ecca98']                                   # the floor: beech boards, waxed
FLOORC = '#c6925a'
LIL = ['#8a7ca8', '#ab9dc6', '#c6bada', '#dad2e8', '#eeeaf6']                                   # her wallpaper
CRM = ['#a08c72', '#cbb898', '#e6d8ba', '#f5ecd6', '#fffaf0']                                   # white paint
OAK = ['#2c1a12', '#5a3620', '#855632', '#ae7a48', '#cf9f66', '#eac898']
CHR = ['#34140f', '#642a1c', '#8e4228', '#b2603a', '#d28856', '#edb684']                        # cherry wood
IRN = ['#17161a', '#2c2b32', '#46464f', '#666872', '#93979d', '#c8cccb']
ROS = ['#6e2844', '#a2446a', '#c86c8c', '#e298ae', '#f6c8d2']
PLU = ['#2e1c48', '#4c3274', '#6e509c', '#9676be', '#c2a8dc']
GRN = ['#1c3a30', '#2e5a46', '#46795c', '#6c9c78', '#9cc49c']
NAV = ['#1a2442', '#2e4068', '#486090', '#7690b8', '#b0c6dc']
MUS = ['#7a4e14', '#b07c24', '#d8a63c', '#eec868', '#fae6a4']
TEA = ['#164048', '#286470', '#428c94', '#74b4b4', '#b0dcd4']
RUS = ['#5c2414', '#8e3e22', '#ba5e36', '#da8a58', '#f2bc8e']
GRY = ['#3c3a44', '#5c5a66', '#84828e', '#acaab2', '#d4d2d6']
BLK = ['#100e16', '#201d2a', '#322e40', '#4a4658', '#6c687c']
WHT = ['#a49c98', '#cdc5bc', '#e8e2d6', '#f7f3ea', '#ffffff']
PAP = ['#a88a5c', '#d0b484', '#e8d2a4', '#f6e6c2', '#fdf6e2']                                   # pattern paper
STM = '#a04a40'
WP, DP, DOOR, WIN = 13, 8, 6.5, (5.62, 6.75)


def cloth(c, pts, Q, folds=(), lit=2, dark=2):
    """a piece of cloth: outline, its left edge in the light, its right in the shade, folds as a lit ridge with its shade to the right of it. folds: (x0, y0, x1, y1)"""
    k = poly(c.w, c.h, pts); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[2]); ys, xs = grid(c.w, c.h)
    L = R = j
    for _ in range(lit):
        L = L & np.roll(L, 1, 1)
    for _ in range(dark):
        R = R & np.roll(R, -1, 1)
    c.on(j & ~L, Q[3]); c.on(j & ~R, Q[1])
    for (x0, y0, x1, y1) in folds:
        for y in range(y0, y1 + 1):
            x = int(round(x0 + (x1 - x0) * (y - y0) / max(1, y1 - y0)))
            for d, q in ((-1, 3), (0, 1), (1, 1)):
                if 0 <= y < c.h and 0 <= x + d < c.w and j[y, x + d] and (d < 1 or y > y0 + (y1 - y0) * .4):
                    c.px(x + d, y, Q[q])
    return j


def drape(c, x0, x1, y0, y1, Q, n=3, amp=1., ph=.6, top=.3, skew=0.):
    """cloth hanging down over an edge: its folds begin under the edge and grow; each comes forward in the light and goes back in the shade, and the hem goes with them, round, never in points"""
    W = x1 - x0; ph0 = ph
    for x in range(x0, x1 + 1):
        p = (x - x0) / float(W) * n * 2 * np.pi + ph0; e = int(round(y1 + amp * np.sin(p) + skew * (x - x0))); v = np.cos(p - .7)
        for y in range(y0, e + 1):
            q = OUT if y == e or x in (x0, x1) else Q[2] if y < y0 + (y1 - y0) * top else Q[3] if v > .5 else Q[1] if v < -.55 else Q[2]
            c.px(x, y, q)
        x0 < x < x1 and c.px(x, e - 1, Q[1] if v < .3 else Q[2])


def iron3(c, x, y, face=0):
    """an iron on its heel (face 0: sole to the left, 1: sole to the right) or lying ready (2); (x, y) its lower left corner"""
    A = ('...o......', '..oso.....', '..osmo....', '.osmmo....', '.osmmowww.', '.osmmmo..w', '.osmmo...w', '.osmmmowww', '.osmmmmo..', '.ooooooo..')
    B = ('...wwwwww..', '..w.....w..', '..ww...ww..', '.oommmmmoo.', 'ommmmmmmmmo', 'ossssssssso', 'ooooooooooo')
    r = B if face == 2 else A if not face else tuple(q[::-1] for q in A)
    stamp(c, x, y - len(r) + 1, r, {'o': OUT, 's': WHT[4], 'm': IRN[4], 'w': RUS[3]})


def spool(c, x, y, Q, n=6, full=1.):
    """a reel of thread standing, its foot at y"""
    c.r(x, y - n - 1, x + 4, y, OUT); c.r(x, y - n - 1, x + 4, y - n - 1, OAK[4]); c.r(x, y, x + 4, y, OAK[2])
    a = 0 if full > .5 else 1
    c.r(x + a, y - n, x + 4 - a, y - 1, Q[2]); c.r(x + a, y - n, x + a, y - 1, Q[3]); c.r(x + 4 - a, y - n, x + 4 - a, y - 1, Q[1])


# ---------------------------------------------------------------- along the back
def stove(lit=False):
    """a tailor's stove: a low iron drum with a wide plate on it, and her two irons on the plate, each on its heel. Canvas 52 x 134, foot (26, 126): the plate to her hip"""
    w, h, F = 52, 134, 126
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 30
    c.r(21, 2, 31, T - 3, OUT); c.r(22, 2, 30, T - 3, IRN[2]); c.r(22, 2, 23, T - 3, IRN[4]); c.r(24, 2, 24, T - 3, IRN[3]); c.r(29, 2, 30, T - 3, IRN[1]); c.r(19, 1, 33, 6, OUT); c.r(20, 2, 32, 5, IRN[3]); c.r(20, 2, 24, 2, IRN[5]); [(c.r(20, y, 32, y + 3, OUT), c.r(21, y + 1, 31, y + 2, IRN[3]), c.r(21, y + 1, 23, y + 1, IRN[5])) for y in (24, 58)]; c.r(17, T - 22, 35, T - 20, OUT); c.r(18, T - 21, 34, T - 21, BRS[3])     # the pipe, a damper's ring
    for x in (10, 37):                                                                                                # feet
        P(c, [(x, F - 6), (x + 5, F - 6), (x + 4, F), (x + 1, F)], IRN[2])
    k = poly(w, h, [(9, T + 2), (43, T + 2), (41, T + 12), (42, F - 5), (38, F - 3), (14, F - 3), (10, F - 5), (11, T + 12)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[2]); c.on(j & (xs < 16), IRN[3]); c.on(j & (xs < 13), IRN[4]); c.on(j & (xs > 37), IRN[1]); c.r(11, F - 7, 41, F - 7, IRN[3]); c.r(11, F - 6, 41, F - 6, IRN[1])       # the drum
    c.on(ell(w, h, 26, T + 2, 22.6, 6), OUT); c.on(ell(w, h, 26, T + 2.4, 21.4, 5), IRN[1]); c.on(ell(w, h, 26, T, 22.6, 6), OUT); c.on(ell(w, h, 26, T, 21.4, 5), IRN[3]); c.on(ell(w, h, 22, T - .8, 15, 3.2), IRN[4]); c.on(np.abs(np.hypot((xs - 26) / 9., (ys - T - .4) / 2.4) - 1) < .16, IRN[1]); c.on(ell(w, h, 26, T, 21.4, 5) & (ys > T + 3), IRN[2])        # the plate, its ring
    c.r(22, T - 9, 30, T - 3, IRN[2]); c.r(21, T - 9, 21, T - 3, OUT); c.r(31, T - 9, 31, T - 3, OUT); c.r(22, T - 9, 23, T - 3, IRN[4]); c.r(29, T - 9, 30, T - 3, IRN[1]); c.r(20, T - 4, 32, T - 3, OUT)
    iron3(c, 9, T + 3); iron3(c, 33, T + 3, 1)
    c.r(17, T + 11, 35, F - 9, OUT); c.r(18, T + 12, 34, F - 10, IRN[3]); c.r(18, T + 12, 34, T + 12, IRN[5]); c.r(33, T + 13, 34, F - 10, IRN[1]); c.r(20, T + 13, 31, F - 11, OUT)                              # the door, a grate in it
    c.r(21, T + 14, 30, F - 12, '#ff9a3c' if lit else '#3a1c18'); lit and c.r(21, F - 13, 30, F - 12, '#ffe08a'); [c.r(x, T + 14, x, F - 12, IRN[1]) for x in (23, 26, 28)]; c.r(32, T + 15, 33, T + 17, BRS[3])
    if lit:
        c.r(17, F - 2, 35, F - 2, '#a84a24')
    return c


ROLLS = (PLU, GRN, ROS, NAV, MUS, RUS, TEA, GRY)


def bolts(yellow=False):
    """her cloth: bolts on their boards above, rolls end on in the middle, remnants folded below. One roll is only its tube with an end of black thread; she doesn't remember who bought it. Canvas 80 x 90,
    foot (40, 82): as high as her reach"""
    w, h, F = 80, 90, 82
    c = Cv(w, h); ys, xs = grid(w, h); T = 20
    c.r(5, T, 74, F, OUT); c.r(6, T + 1, 73, F - 1, CRM[2]); c.r(6, T + 1, 7, F - 1, CRM[4]); c.r(72, T + 1, 73, F - 1, CRM[0]); c.r(10, T + 4, 69, F - 5, '#3a2830')
    c.r(3, T - 2, 76, T + 3, OUT); c.r(4, T - 1, 75, T, CRM[4]); c.r(4, T + 1, 75, T + 2, CRM[2])
    for y in (T + 22, T + 42):
        c.r(9, y, 70, y + 3, OUT); c.r(10, y, 69, y + 1, CRM[3]); c.r(10, y + 2, 69, y + 2, CRM[1])
    for i, (x, b, q) in enumerate(((10, 15, GRN), (19, 11, ROS), (27, 16, NAV), (36, 12, MUS if yellow else CRM), (45, 15, PLU), (54, 10, TEA), (62, 14, RUS))):       # above: rolls stood on end, their oval tops with the cloth going round
        y = T + 21 - b; k = rect(w, h, x, y, x + 8, T + 21) | ell(w, h, x + 4, y, 4.4, 2.6); c.on(k & (ys <= T + 21), OUT); c.r(x + 1, y, x + 7, T + 21, q[2]); c.r(x + 1, y, x + 2, T + 21, q[3]); c.r(x + 7, y, x + 7, T + 21, q[1]); c.on(ell(w, h, x + 4, y, 3.4, 1.7), q[4 if q is not CRM else 3]); c.r(x + 3, y, x + 5, y, q[1]); c.px(x + 4, y, PAP[4])
        c.r(x + 5, y + 4, x + 5, T + 21, q[1]); c.r(x + 6, y + 4, x + 6, T + 21, q[3])                                 # the loose end
        i % 3 == 0 and [c.px(x + 2 + (v % 2) * 2, y + 5 + v * 2, q[4]) for v in range(5) if y + 5 + v * 2 < T + 20]
    for i, q in enumerate((ROS, None, TEA, PLU, GRY, RUS)):                                                           # rolls, end on
        a = 15.5 + i * 9.8; b = T + 36.5
        if q is None:
            disc(c, a, b, 3, 3, PAP[1]); disc(c, a, b, 1.4, 1.4, '#3a2830', None); [c.px(int(a) + u, int(b) + v, BLK[3]) for u, v in ((3, -2), (4, -1), (4, 0), (5, 1), (5, 2), (4, 3), (4, 4))]; continue
        disc(c, a, b, 4.2, 4.2, q[2]); c.on(ell(w, h, a, b, 4.3, 4.3) & (xs + ys < a + b - 2.6), q[3]); r = np.hypot(xs - a, ys - b); t = np.arctan2(ys - b, xs - a); c.on((r < 4.2) & (np.abs((r - t * .32) % 2.1 - 1) < .5), q[1]); c.r(int(a), int(b), int(a) + 1, int(b) + 1, PAP[3])
    for x, n, Q_ in ((11, 18, (GRY, ROS, CRM)), (31, 17, (MUS, GRN, PLU)), (50, 19, (NAV, RUS, LIL))):          # below: folded, a fold to the front
        y = F - 5
        for q in Q_:
            c.r(x, y - 5, x + n, y, OUT); c.r(x + 1, y - 4, x + n - 1, y - 1, q[2]); c.r(x + 1, y - 4, x + n - 1, y - 4, q[3]); c.r(x + 1, y - 2, x + n - 2, y - 2, q[1]); c.r(x + 1, y - 3, x + 1, y - 2, q[4]); y -= 5
    c.r(5, F - 4, 74, F, OUT); c.r(6, F - 4, 73, F - 2, CRM[2]); c.r(6, F - 4, 73, F - 4, CRM[4])
    # on top: a round hat box in stripes, a flat box with its lid on crooked
    c.on(ell(w, h, 20, T - 3.5, 13, 3) | rect(w, h, 7, T - 13, 33, T - 4), OUT)
    for x in range(8, 33):
        n = int(round(2.6 * np.sqrt(max(0, 1 - ((x - 20) / 13.) ** 2)))); c.r(x, T - 12, x, T - 4 + n - 1, (ROS[2] if x < 28 else ROS[1]) if (x // 3) % 2 else (CRM[4] if x < 14 else CRM[3] if x < 28 else CRM[1]))
    c.on(ell(w, h, 20, T - 13.5, 14.4, 4.4), OUT); c.on(ell(w, h, 20, T - 14.2, 13.2, 3.2), ROS[3]); c.on(ell(w, h, 18, T - 14.6, 8, 1.6), ROS[4]); c.r(19, T - 16, 21, T - 13, PLU[2]); c.r(16, T - 15, 18, T - 14, PLU[3]); c.r(22, T - 15, 24, T - 14, PLU[1])
    c.r(41, T - 10, 69, T - 2, OUT); c.r(42, T - 9, 68, T - 3, GRN[2]); c.r(42, T - 9, 42, T - 3, GRN[3]); c.r(67, T - 9, 68, T - 3, GRN[1]); P(c, [(39, T - 14), (70, T - 11), (70, T - 7), (39, T - 9)], GRN[3]); c.r(50, T - 6, 60, T - 4, PAP[3]); c.r(52, T - 5, 58, T - 5, GRY[1])
    return c


def machine():
    """her machine on its iron stand: a treadle, a wheel, a black arm with gold leaf on it, and a hem going under the needle. Canvas 64 x 64, foot (32, 56): the table to her hip"""
    w, h, F = 64, 64, 56
    c = Cv(w, h); ys, xs = grid(w, h); T = 26
    for x, s in ((9, 1), (51, -1)):                                                                                   # iron ends, a cross in each
        bar(c, (x, T + 6), (x, F - 2), 2, IRN[2], IRN[4]); bar(c, (x + s * 6, T + 6), (x + s * 6, F - 4), 1, IRN[2], IRN[3]); c.r(x - 2, F - 3, x + 4, F, OUT); c.r(x - 1, F - 2, x + 3, F - 1, IRN[3])
    bar(c, (12, T + 12), (52, F - 10), 1, IRN[2], IRN[4]); bar(c, (12, F - 10), (52, T + 12), 1, IRN[1], IRN[3])
    disc(c, 45, F - 15, 7.4, 7.4, IRN[3]); c.on(ell(w, h, 45, F - 15, 5.4, 5.4), OUT); c.on(ell(w, h, 45, F - 15, 4.6, 4.6), '#54382a'); [c.r(*q, IRN[3]) for q in ((45, F - 20, 45, F - 10), (40, F - 15, 50, F - 15))]; c.r(44, F - 16, 46, F - 14, IRN[5]); c.px(40, F - 20, IRN[5]); c.px(41, F - 21, IRN[5])        # the wheel
    P(c, [(20, F - 8), (39, F - 8), (42, F - 3), (17, F - 3)], IRN[3]); [c.r(x, F - 7, x + 1, F - 4, IRN[1]) for x in (23, 27, 31, 35)]; c.r(20, F - 7, 38, F - 7, IRN[4])                   # the treadle
    c.r(5, T - 2, 58, T + 8, OUT); c.r(6, T - 1, 57, T + 3, CHR[3]); c.r(6, T - 1, 57, T - 1, CHR[5]); grain(c, rect(w, h, 8, T, 55, T + 2), CHR[2], 6, 3, (5, 12)); c.r(6, T + 4, 57, T + 7, CHR[2]); c.r(6, T + 7, 57, T + 7, CHR[1]); c.r(44, T + 4, 55, T + 7, CHR[1]); c.r(45, T + 5, 54, T + 6, CHR[3]); c.r(49, T + 5, 50, T + 6, BRS[3])
    # the machine: base, pillar, arm, head, needle
    c.r(16, T - 4, 49, T, OUT); c.r(17, T - 3, 48, T - 1, IRN[1]); c.r(17, T - 3, 48, T - 3, IRN[3])
    k = poly(w, h, [(38, T - 3), (38, T - 11), (24, T - 11), (24, T - 5), (18, T - 5), (18, T - 17), (22, T - 19), (45, T - 18), (47, T - 15), (47, T - 3)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLK[2]); c.on(j & (ys < T - 16), BLK[4]); c.on(j & (xs > 44), BLK[1]); c.on(j & (xs < 21), BLK[3])
    for x in range(26, 43, 4):                                                                                       # gold leaf
        c.px(x, T - 14, BRS[3]); c.px(x + 1, T - 15, BRS[2]); c.px(x + 2, T - 14, BRS[2])
    c.r(41, T - 9, 43, T - 6, BRS[2]); c.px(41, T - 9, BRS[3]); c.r(21, T - 5, 21, T - 3, IRN[5]); c.r(20, T - 6, 22, T - 6, IRN[4])
    disc(c, 50, T - 11, 3.4, 5, IRN[3]); c.r(49, T - 14, 49, T - 8, IRN[5]); c.r(50, T - 12, 51, T - 10, IRN[1]); [c.px(35 + d, T - 25, q) for d, q in ((-1, OUT), (0, IRN[5]), (1, OUT))]; spool(c, 33, T - 19, ROS, 4)
    k = poly(w, h, [(5, T - 3), (27, T - 3), (27, T + 3), (3, T + 3)]); c.on(k, OUT); c.on(k & ~edge(k), ROS[3]); c.r(6, T - 2, 26, T - 1, ROS[4]); drape(c, 3, 23, T + 3, T + 16, ROS, 2, 1., .5, .15); c.r(4, T + 3, 22, T + 3, ROS[3]); [c.px(x, T + 12, ROS[4]) for x in range(5, 22, 2)]        # a hem
    return c


def trestle():
    """she has given you the table and can't get home to the other one: a blue door laid over two sawhorses, a candle, a cushion of pins, a hem done by hand. Canvas 68 x 58, foot (34, 50)"""
    w, h, F = 68, 58, 50
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 27
    for x in (17, 50):                                                                                                # each horse: a beam, two legs to us, two behind
        for a, b, y1, q in ((-4, -6, F - 5, (OAK[1], OAK[2])), (4, 7, F - 5, (OAK[1], OAK[2])), (-5, -10, F - 1, (OAK[3], OAK[5])), (5, 10, F - 1, (OAK[3], OAK[4]))):
            bar(c, (x + a, T + 9), (x + b, y1), 2, q[0], q[1])
        c.r(x - 8, F - 12, x + 8, F - 9, OUT); c.r(x - 7, F - 11, x + 7, F - 10, OAK[3]); c.r(x - 7, F - 11, x + 7, F - 11, OAK[4]); c.r(x - 10, T + 6, x + 11, T + 11, OUT); c.r(x - 9, T + 7, x + 10, T + 10, OAK[3]); c.r(x - 9, T + 9, x + 10, T + 10, OAK[2])
    k = poly(w, h, [(6, T - 8), (61, T - 8), (65, T + 3), (2, T + 3)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, NAV[3]); c.on(j & (ys < T - 6), NAV[4]); c.r(2, T + 3, 65, T + 7, OUT); c.r(3, T + 4, 64, T + 6, NAV[2]); c.r(3, T + 4, 64, T + 4, NAV[3])                                                    # a door, on its back
    for a in ([(10, T - 5), (31, T - 5), (30, T + 1), (8, T + 1)], [(36, T - 5), (56, T - 5), (58, T + 1), (36, T + 1)]):
        m = poly(w, h, a); c.on(m, NAV[2]); c.on(m & ~np.roll(m, 1, 0), NAV[1]); c.on(m & ~np.roll(m, 1, 1), NAV[1]); c.on(m & ~np.roll(m, -1, 0), NAV[4])
    disc(c, 61, T - 2, 1, .8, BRS[3])
    k = poly(w, h, [(11, T - 7), (32, T - 7), (34, T + 3), (9, T + 3)]); c.on(k, OUT); c.on(k & ~edge(k), GRN[3]); c.r(12, T - 6, 31, T - 5, GRN[4]); drape(c, 9, 34, T + 3, T + 15, GRN, 3, 1., .4); [c.px(x, T + 12, GRN[4]) for x in range(11, 33, 3)]; c.r(10, T + 3, 33, T + 3, GRN[3])                                     # the hem
    for d in range(6):
        c.px(25 + d, T + 1 - d, IRN[5])
    [c.px(31 + d, T - 5 + (d * d) // 7, ROS[2]) for d in range(0, 7)]
    c.r(41, T - 5, 46, T - 1, OUT); c.r(42, T - 4, 45, T - 2, ROS[3]); c.r(42, T - 2, 45, T - 2, ROS[1]); c.r(42, T - 4, 42, T - 3, ROS[4]); [(c.px(x, T - 6 - d, WHT[4])) for x, d in ((42, 1), (45, 0))]                    # a square of felt for the pins
    c.on(ell(w, h, 53, T - 2, 4.4, 2), OUT); c.on(ell(w, h, 53, T - 2.2, 3.2, 1), BRS[3]); c.r(51, T - 10, 55, T - 3, OUT); c.r(52, T - 9, 54, T - 3, WHT[3]); c.r(54, T - 9, 54, T - 3, WHT[1]); c.r(52, T - 13, 53, T - 11, '#f0a03c'); c.px(53, T - 14, '#ffd66c')
    return c


def stool():
    """what she sits on, screwed up to her own height. Canvas 26 x 30, foot (13, 22)"""
    w, h, F = 26, 30, 22
    c = Cv(w, h)
    for p, q in (((11, 9), (4, F - 1)), ((14, 9), (20, F - 1)), ((12, 9), (12, F + 2))):
        bar(c, p, q, 2, CHR[2], CHR[4], CHR[1])
    c.r(11, 8, 15, 13, OUT); c.r(12, 8, 14, 12, IRN[4]); [c.r(12, y, 14, y, IRN[2]) for y in (9, 11)]
    c.on(ell(w, h, 12.5, 8, 10.4, 4.6), OUT); c.on(ell(w, h, 12.5, 8, 9.4, 3.8), CHR[3]); c.on(ell(w, h, 12.5, 8, 9.4, 3.8) & (ell(w, h, 9, 8, 5, 4)), CHR[4]); c.on(ell(w, h, 12.5, 6.2, 11, 4.6), OUT); c.on(ell(w, h, 12.5, 6.8, 9.8, 4), PLU[1]); c.on(ell(w, h, 12.5, 5.6, 9.8, 3.6), PLU[2]); c.on(ell(w, h, 11, 4.8, 6, 1.8), PLU[3]); c.px(12, 5, PLU[1]); c.px(13, 5, PLU[1])
    return c


def chest(black=False):
    """the haberdashery: thirty small drawers, a button sewn on each to say what's in it, and across the top one long drawer, pulled out, thread in every colour. The black's nearly gone. In the fourth
    chapter one of the small ones doesn't shut: eleven bands. Canvas 70 x 68, foot (35, 60): to her chest"""
    w, h, F = 70, 68, 60
    c = Cv(w, h); T = 19
    c.r(5, T, 64, F - 3, OUT); c.r(6, T + 1, 63, F - 4, CHR[2]); c.r(6, T + 1, 7, F - 4, CHR[4]); c.r(62, T + 1, 63, F - 4, CHR[1])
    for x in (6, 57):
        c.r(x, F - 4, x + 6, F, OUT); c.r(x + 1, F - 4, x + 5, F - 1, CHR[1]); c.r(x + 1, F - 4, x + 1, F - 1, CHR[3])
    c.r(3, T - 5, 66, T + 1, OUT); c.r(4, T - 4, 65, T - 1, CHR[4]); c.r(4, T - 4, 65, T - 4, CHR[5]); c.r(4, T, 65, T, CHR[2]); grain(c, rect(w, h, 6, T - 3, 63, T - 2), CHR[3], 6, 9, (6, 14))
    B = [ROS[3], MUS[3], WHT[4], TEA[3], PLU[4], RUS[3], GRY[4], GRN[4], NAV[4], CRM[3], ROS[4], MUS[2], TEA[4], LIL[2], RUS[4]]
    for r in range(3):
        for k in range(6):
            x, y = 8 + k * 9, T + 14 + r * 7; c.r(x, y, x + 8, y + 6, CHR[0]); c.r(x + 1, y + 1, x + 7, y + 5, CHR[3]); c.r(x + 1, y + 1, x + 7, y + 1, CHR[4]); c.r(x + 7, y + 2, x + 7, y + 5, CHR[2]); q = B[(r * 6 + k * 5) % 15]; c.r(x + 3, y + 2, x + 5, y + 4, OUT); c.r(x + 3, y + 2, x + 4, y + 3, q)
    # the long drawer, out: its reels in a row, light to dark, seen from above
    c.r(7, T + 3, 62, T + 14, OUT); c.r(8, T + 3, 61, T + 8, '#3a1c18')
    R = (WHT, MUS, RUS, ROS, STM, PLU, NAV, TEA, GRN, GRY, None)
    for i, q in enumerate(R):
        x = 9 + i * 5 - (i > 5); x = 9 + int(round(i * 4.8))
        if q is None:
            c.r(x, T + 3, x + 3, T + 3, OAK[4]); c.r(x + 1, T + 4, x + 2, T + 7, OAK[3]); c.px(x + 1, T + 6, BLK[1]); c.px(x + 2, T + 7, BLK[1]); c.r(x, T + 8, x + 3, T + 8, OAK[2]); continue
        q = [RUS[0], '#7c2424', '#b4362e', '#d86048', '#f0a088'] if q == STM else q
        c.r(x, T + 3, x + 3, T + 3, OAK[4]); c.r(x, T + 4, x + 3, T + 7, q[2]); c.r(x, T + 4, x, T + 7, q[4]); c.r(x + 3, T + 4, x + 3, T + 7, q[1]); c.r(x, T + 8, x + 3, T + 8, OAK[2])
    c.r(8, T + 9, 61, T + 13, CHR[3]); c.r(8, T + 9, 61, T + 9, CHR[5]); c.r(8, T + 13, 61, T + 13, CHR[1])
    for x in (19, 48):
        c.r(x, T + 10, x + 4, T + 12, OUT); c.r(x + 1, T + 10, x + 3, T + 11, BRS[3])
    if black:                                                                                                         # one drawer that doesn't shut
        c.r(43, T + 21, 55, T + 30, OUT); c.r(44, T + 22, 54, T + 24, '#241410'); c.r(44, T + 26, 54, T + 29, CHR[3]); c.r(44, T + 26, 54, T + 26, CHR[5]); c.r(48, T + 27, 49, T + 28, BRS[3])
        for i, (x, n) in enumerate(((44, 9), (47, 13), (50, 8), (52, 11))):
            c.r(x, T + 22, x + 3, T + 22 + n, OUT); c.r(x + 1, T + 23, x + 2, T + 21 + n, BLK[2 if i % 2 else 3]); c.px(x + 1, T + 23, BLK[4])
    # on it: a jar of buttons, small scissors, a card of lace
    c.r(9, T - 16, 19, T - 3, OUT); c.r(10, T - 14, 18, T - 4, '#cfe4e4'); [c.px(10 + (i * 5) % 9, T - 5 - i // 5, B[i % 15]) for i in range(40)]; [c.px(11 + (i * 4) % 7, T - 5 - i // 4, OUT) for i in range(0, 32, 5)]; c.r(10, T - 14, 10, T - 5, WHT[4]); c.r(8, T - 17, 20, T - 14, OUT); c.r(9, T - 16, 19, T - 15, RUS[2]); c.r(9, T - 16, 19, T - 16, RUS[4])
    c.r(45, T - 14, 60, T - 3, OUT); c.r(46, T - 13, 59, T - 4, NAV[2]); c.r(46, T - 13, 59, T - 13, NAV[4]); [(c.r(46, y, 59, y + 1, WHT[4]), [c.px(x, y + 2, WHT[4]) for x in range(46 + y % 2, 60, 2)]) for y in (T - 11, T - 7)]
    c.r(27, T - 6, 36, T - 2, OUT); c.r(28, T - 5, 35, T - 3, OAK[4]); c.r(28, T - 5, 35, T - 5, OAK[5])
    for x, q in ((28, MUS), (33, GRN)):                                                                              # two reels on the pins of their own little stand
        c.r(x + 1, T - 13, x + 1, T - 11, IRN[4]); c.r(x - 1, T - 11, x + 3, T - 6, OUT); c.r(x, T - 10, x + 2, T - 7, q[2]); c.r(x, T - 10, x, T - 7, q[4]); c.r(x - 1, T - 11, x + 3, T - 11, OAK[4])
    return c


def lamp(lit=False):
    """the lamp on the sill, small, its glass clear and a flame in it that's never quite out. Left to right, left to right: that's how they say good night in Wickham. Canvas 14 x 22; it stands on the sill, so
    its place is further down"""
    w, h = 14, 22
    c = Cv(w, h)
    c.on(ell(w, h, 6.5, 18, 5, 2.2), OUT); c.on(ell(w, h, 6.5, 17.8, 3.9, 1.3), BRS[1]); c.on(ell(w, h, 6.5, 14.6, 4.2, 3), OUT); c.on(ell(w, h, 6.5, 14.6, 3.1, 2), BRS[2]); c.r(4, 13, 6, 13, BRS[3]); c.px(4, 14, BRS[3]); c.r(4, 10, 9, 12, OUT); c.r(5, 11, 8, 11, BRS[3])
    [c.px(x, y, OUT) for x, y in ((11, 13), (12, 14), (12, 15), (11, 16))]
    k = poly(w, h, [(5, 10), (3, 7), (4, 4), (5, 1), (8, 1), (9, 4), (10, 7), (8, 10)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#ffe6a2' if lit else '#c4dadc')
    c.px(6, 8, '#ffb040'); c.px(7, 8, '#ffb040'); c.px(6, 7, '#fff4c8' if lit else '#ffcf70'); c.px(7, 7, '#fff4c8' if lit else '#ffcf70'); c.px(6, 6, '#ffcf70'); lit and c.px(7, 5, '#ffcf70'); c.px(5, 5, '#ffffff'); c.px(5, 6, '#ffffff'); c.px(6, 2, '#ffffff')
    return c


# ---------------------------------------------------------------- where she works
def iron():
    """a board on crossed legs, scorched where everybody scorches it, a curtain half pressed, an iron stood on its heel. Canvas 70 x 48, foot (35, 40): to her waist"""
    w, h, F = 70, 48, 40
    c = Cv(w, h); ys, xs = grid(w, h); T = 13
    bar(c, (17, T + 5), (54, F - 2), 2, OAK[2], OAK[3]); bar(c, (53, T + 5), (14, F - 2), 2, OAK[3], OAK[5], OAK[2]); c.r(9, F - 2, 20, F, OUT); c.r(10, F - 1, 19, F - 1, OAK[4]); c.r(50, F - 2, 61, F, OUT); c.r(51, F - 1, 60, F - 1, OAK[3]); disc(c, 35, 28, 1, 1, IRN[4])
    k = poly(w, h, [(3, T), (8, T - 5), (20, T - 7), (64, T - 7), (66, T - 5), (66, T + 5), (62, T + 7), (20, T + 7), (8, T + 5)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CRM[3]); c.on(j & (ys < T - 4), CRM[4]); c.on(j & (ys > T + 3), CRM[1]); [c.px(x, T + 4, MUS[2]) for x in range(12, 62, 4)]
    k = poly(w, h, [(11, T + 1), (14, T - 3), (18, T - 4), (21, T - 3), (22, T + 1)]); c.on(k, CRM[1]); c.on(edge(k), RUS[3])                                                                                          # somebody was talking to her
    k = poly(w, h, [(29, T - 7), (47, T - 7), (47, T + 7), (28, T + 7)]); c.on(k, OUT); c.on(k & ~edge(k), TEA[3]); c.r(30, T - 6, 46, T - 5, TEA[4]); drape(c, 28, 47, T + 6, T + 18, TEA, 2, 1., 1.2, .2); c.r(29, T + 6, 46, T + 6, TEA[2]); [stamp(c, x, y, ('.a.', 'aba', '.a.'), {'a': TEA[4], 'b': MUS[3]}) for x, y in ((31, T - 3), (39, T - 1), (33, T + 2), (43, T + 3), (31, T + 10), (40, T + 11))]
    stamp(c, 51, T - 12, ('...o......', '..oso.....', '..osmo....', '.osmmo....', '.osmmmowww', '.osmmoo..w', '.osmmo...w', '.osmmmowww', '.osmmmmo..', '.osmmmmo..', '.ooooooo..'), {'o': OUT, 's': WHT[4], 'm': IRN[4], 'w': RUS[2]})
    return c


def cut(what=''):
    """the cutting table, big enough to lie down on. A curtain for somebody (heavy, green), the paper pinned on it, her shears, chalk, a tape over the edge. '' curtains; 'bells' the seventh chapter, a saucer
    of small bells and a hem with them on; 'small' the twelfth: a tiny coat in blue and a small one in grey. Canvas 108 x 68, foot (54, 60): to her hip"""
    w, h, F = 108, 68, 60
    c = Cv(w, h); ys, xs = grid(w, h); T, B = 10, 32                                                                  # the top's far and near edge
    for x in (9, 92):
        c.r(x, B + 2, x + 7, F, OUT); c.r(x + 1, B + 2, x + 6, F - 1, OAK[2]); c.r(x + 1, B + 2, x + 2, F - 1, OAK[4]); c.r(x + 6, B + 2, x + 6, F - 1, OAK[1])
    c.r(16, F - 14, 92, F - 9, OUT); c.r(17, F - 13, 91, F - 12, OAK[4]); c.r(17, F - 11, 91, F - 10, OAK[2])                                                                                     # a shelf underneath, with what's left over
    for x, y, a, b, q in ((22, F - 21, 18, 7, CRM), (24, F - 26, 14, 5, MUS), (71, F - 23, 17, 9, NAV)):
        c.r(x, y, x + a, y + b, OUT); c.r(x + 1, y + 1, x + a - 1, y + b - 1, q[2]); c.r(x + 1, y + 1, x + a - 1, y + 1, q[4]); c.r(x + 1, y + b - 1, x + a - 1, y + b - 1, q[1]); c.r(x + 1, y + b // 2 + 1, x + a - 2, y + b // 2 + 1, q[1])
    for x, q in ((49, RUS), (56, PLU), (63, GRY)):
        disc(c, x, F - 17, 3.2, 3.2, q[2]); c.px(x - 1, F - 19, q[4]); c.px(x, F - 17, PAP[3])
    k = poly(w, h, [(8, T), (99, T), (105, B), (2, B)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys < T + 2), OAK[5]); grain(c, j & (ys > T + 2), OAK[3], 26, 7, (6, 18)); c.r(2, B, 105, B + 6, OUT); c.r(3, B + 1, 104, B + 5, OAK[3]); c.r(3, B + 1, 104, B + 1, OAK[5]); c.r(3, B + 5, 104, B + 5, OAK[1])
    [(c.r(x, B - 2, x, B - 1, OAK[1])) for x in range(8, 104, 6)]                                                    # inches, cut into the edge
    if what == 'small':
        for (x, y, s, q, d) in ((34, 13, 1., NAV, 0), (62, 11, 1.35, GRY, 1)):                                       # two coats, laid out flat: so big
            f = lambda pts: [(int(round(x + a * s)), int(round(y + b * s))) for a, b in pts]
            q = ['#1c3a72', '#2c5aa4', '#4a80cc', '#7cacea', '#b4d4f8'] if not d else q
            cloth(c, f([(-4, 1), (-11, 9), (-8, 11), (-4, 7)]), q); cloth(c, f([(4, 1), (11, 9), (8, 11), (4, 7)]), q); cloth(c, f([(-5, 0), (5, 0), (6, 12), (-6, 12)]), q, ((x + 1, y + 2, x + 1, y + int(11 * s)),), 1, 1); a = int(2.6 * s); c.r(x - a, y, x + a, y + 1, q[4]); [c.px(x - 1, y + int(b * s), MUS[3]) for b in (4, 7, 10)]
        c.r(12, B - 8, 21, B - 5, OUT); c.r(13, B - 7, 20, B - 6, '#4a80cc'); c.on(ell(w, h, 88, B - 6, 3.6, 2.8), OUT); c.on(ell(w, h, 88, B - 6.4, 2.6, 1.8), TEA[2]); c.r(86, B - 8, 87, B - 7, TEA[4]); [(c.px(a, b, '#f08a6a'), c.px(a, b + 1, IRN[4])) for a, b in ((87, B - 11), (90, B - 10))]
    else:
        q = GRN if not what else PLU
        k = cloth(c, [(12, T + 3), (72, T + 2), (76, B - 3), (60, B - 2), (60, B + 1), (20, B + 1), (20, B - 2), (7, B - 3)], q, (), 1, 1); drape(c, 20, 60, B + 1, B + 15, q, 4, 1.05, .3, .1); c.r(21, B + 1, 59, B + 1, q[3])
        c.on(k & (ys < B - 2) & (ys < T + 6), q[3]); c.on(k & (np.abs(ys - B) < 1), q[3])
        c.r(66, T - 5, 90, T + 5, OUT); c.r(67, T - 4, 89, T + 4, q[2]); c.r(67, T - 4, 89, T - 3, q[4]); c.r(67, T - 2, 89, T - 1, q[3]); c.r(67, T + 3, 89, T + 4, q[1]); disc(c, 91, T, 3, 5, q[3]); disc(c, 91, T, 1.2, 2, PAP[3], q[1]); c.r(62, T - 1, 65, T + 1, OUT); c.r(63, T, 66, T, PAP[1])      # the bolt it comes off, on its tube
        if what:                                                                                                      # bells, in a saucer and along the hem
            [(c.r(x - 1, B + 11, x + 1, B + 14, OUT), c.r(x - 1, B + 12, x, B + 13, BRS[3]), c.px(x + 1, B + 13, BRS[2])) for x in (25, 33, 42, 51)]
            c.on(ell(w, h, 34, T + 12, 10, 4.6), OUT); c.on(ell(w, h, 34, T + 11.6, 8.8, 3.6), WHT[3]); c.on(ell(w, h, 34, T + 11.6, 6.4, 2.2), WHT[1]); [(disc(c, x, y, 1.4, 1.4, BRS[2]), c.px(x - 1, y - 1, BRS[3])) for x, y in ((30, T + 11), (34, T + 10), (38, T + 11), (33, T + 13), (36, T + 13))]
        else:                                                                                                         # the pattern, pinned: a back with its armhole
            k = poly(w, h, [(20, T + 5), (50, T + 5), (52, T + 9), (47, T + 10), (46, T + 14), (54, T + 15), (56, T + 18), (17, T + 18)]); c.on(k, PAP[0]); c.on(k & ~edge(k), PAP[3]); [c.px(x, T + 12, PAP[0]) for x in range(23, 45, 2)]; [c.px(x, y, '#c43a34') for x, y in ((22, T + 7), (48, T + 7), (20, T + 16), (53, T + 16), (36, T + 7))]
        c.on(ell(w, h, 62, B - 6, 3.6, 2.8), OUT); c.on(ell(w, h, 62, B - 6.4, 2.6, 1.8), TEA[2]); c.r(60, B - 8, 61, B - 7, TEA[4]); [(c.px(a, b, '#f08a6a'), c.px(a, b + 1, IRN[4])) for a, b in ((61, B - 11), (64, B - 10))]
    # her shears, open; the tape, over the edge
    X = 14 if what == 'small' else 80; Y = T + 6 if what == 'small' else B - 4; bar(c, (X + 4, Y - 2), (X + 14, Y - 8), 1, IRN[5], WHT[4]); bar(c, (X + 4, Y - 2), (X + 16, Y - 3), 1, IRN[4], IRN[5])
    for u, v in ((X, Y - 4), (X + 1, Y + 1)):
        c.on(ell(w, h, u, v, 3.4, 2.4), OUT); c.on(ell(w, h, u, v, 2.5, 1.6), RUS[2]); c.r(u - 1, v, u + 1, v, OAK[3]); c.px(u - 1, v - 1, RUS[4])
    c.r(72, B - 3, 74, B + 15, OUT); c.r(73, B - 2, 73, B + 14, MUS[3]); [c.px(73, y, OUT) for y in range(B, B + 14, 3)]; c.r(71, B + 15, 75, B + 17, OUT); c.r(72, B + 16, 74, B + 16, BRS[3]); what == 'small' or c.r(66, B - 3, 73, B - 3, MUS[2])
    return c


def form():
    """somebody's jacket on the form, basted in white, one sleeve on it and one to come. Canvas 36 x 64, foot (18, 56): her own size, so as high as she is"""
    w, h, F = 36, 64, 56
    c = Cv(w, h); ys, xs = grid(w, h)
    bar(c, (17, 36), (17, F - 5), 2, CHR[3], CHR[5], CHR[1]); c.r(15, 44, 21, 47, OUT); c.r(16, 45, 20, 46, CHR[3]); c.px(16, 45, CHR[5])
    bar(c, (17, F - 7), (8, F - 1), 2, CHR[3], CHR[4]); bar(c, (17, F - 7), (26, F - 1), 2, CHR[2], CHR[3]); bar(c, (17, F - 7), (17, F + 2), 2, CHR[3], CHR[4], CHR[1])
    c.r(14, 5, 21, 11, OUT); c.r(15, 6, 20, 11, CRM[2]); c.r(15, 6, 16, 11, CRM[4]); c.on(ell(w, h, 17.5, 4, 4.4, 2.6), OUT); c.on(ell(w, h, 17.5, 3.6, 3.4, 1.7), CHR[4]); c.px(16, 3, CHR[5])
    k = poly(w, h, [(7, 14), (12, 10), (23, 10), (28, 14), (29, 20), (26, 27), (29, 38), (6, 38), (9, 27), (6, 20)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CRM[2]); c.on(j & (xs > 24), CRM[1])                               # the form
    j2 = cloth(c, [(8, 14), (12, 10), (16, 16), (17, 38), (4, 40), (8, 27), (6, 20)], PLU, ((12, 18, 12, 38),), 2, 1); cloth(c, [(27, 14), (23, 10), (19, 16), (18, 38), (31, 40), (27, 27), (29, 20)], PLU, ((24, 18, 24, 38),), 1, 2)     # the jacket, two fronts
    P(c, [(12, 10), (16, 16), (15, 21), (10, 15)], PLU[3]); P(c, [(23, 10), (19, 16), (20, 21), (25, 15)], PLU[2])
    cloth(c, [(8, 13), (4, 16), (1, 26), (1, 36), (6, 37), (8, 27), (9, 20)], PLU, (), 2, 1); [c.px(x, y, WHT[4]) for x, y in ((8, 14), (8, 16), (8, 18), (9, 20))]                                                                          # the sleeve that's on
    c.on(ell(w, h, 27, 18, 2.8, 5), OUT); c.on(ell(w, h, 27, 18, 1.8, 4), PLU[0]); c.r(25, 16, 25, 20, PLU[3]); [c.px(x, y, WHT[4]) for x, y in ((24, 14), (24, 17), (24, 20), (24, 23))]                                                                      # the hole for the other
    [c.px(14, y, WHT[4]) for y in range(23, 38, 3)]; [c.px(21, y, WHT[4]) for y in range(23, 38, 3)]; [c.px(x, 36, WHT[4]) for x in range(7, 30, 3)]; c.r(16, 25, 19, 25, WHT[4])
    return c


def mirror(over=False):
    """the long glass, on two posts, tipped to the light. From the sixth chapter there's a sheet over it, for the dust. Canvas 48 x 76, foot (24, 68): a hand higher than she is"""
    w, h, F = 48, 76, 68
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (5, 39):
        c.r(x, 14, x + 3, F - 4, OUT); c.r(x + 1, 15, x + 2, F - 4, CHR[3]); c.r(x + 1, 15, x + 1, F - 4, CHR[5]); disc(c, x + 1.5, 12, 2, 2.4, CHR[3]); c.px(x + 1, 11, CHR[5]); s = -1 if x < 9 else 1
        P(c, [(x - 1, F - 5), (x + 4, F - 5), (x + 5 + (s > 0) * 2, F), (x - 2 - (s < 0) * 2, F)], CHR[2]); c.r(x, F - 4, x + 3, F - 4, CHR[4])
    c.r(8, F - 11, 39, F - 7, OUT); c.r(9, F - 10, 38, F - 8, CHR[3]); c.r(9, F - 10, 38, F - 10, CHR[5])
    k = ell(w, h, 23.5, 31, 15.4, 29); c.on(k, OUT); c.on(ell(w, h, 23.5, 31, 14.4, 28), CHR[3]); c.on(ell(w, h, 23.5, 31, 14.4, 28) & (xs + ys * .5 < 32), CHR[5]); c.on(ell(w, h, 23.5, 31, 14.4, 28) & (xs + ys * .4 > 48), CHR[1]); c.on(ell(w, h, 23.5, 31, 12, 25.6), OUT)
    g = ell(w, h, 23.5, 31, 11, 24.6); c.on(g, '#8cb4c4'); c.on(g & (ys < 24), '#a8cdd6'); c.on(g & (ys > 42), '#b08a68'); c.on(g & (ys > 42) & (ys < 44), '#7a6a8e'); d = xs + ys * .62; c.on(g & (d > 32) & (d < 38), '#dcf0f0'); c.on(g & (d > 40) & (d < 42), '#dcf0f0'); c.on(g & (xs > 31), '#7898ac')
    c.r(5, 30, 9, 33, OUT); c.r(6, 31, 8, 32, BRS[3]); c.r(38, 30, 42, 33, OUT); c.r(39, 31, 41, 32, BRS[2])
    if over:
        k = cloth(c, [(23, 1), (30, 3), (36, 11), (40, 24), (42, 40), (43, 58), (38, 56), (33, 61), (27, 57), (20, 61), (14, 57), (9, 60), (4, 57), (5, 40), (7, 24), (11, 11), (17, 3)], WHT, ((18, 16, 12, 56), (26, 10, 26, 56), (33, 20, 37, 54)), 3, 3)
        c.on(k & (np.abs(xs - 21 + (ys - 6) * .28) < 1.6) & (ys > 5) & (ys < 28), WHT[4]); c.on(k & (np.abs(ys - 30 - 2 * np.sin(xs * .3)) < .6) & (xs > 7) & (xs < 40), WHT[0]); c.on(k & (np.abs(ys - 32 - 2 * np.sin(xs * .3)) < 1.2), PLU[3]); P(c, [(30, 31), (36, 28), (36, 35)], PLU[3]); P(c, [(30, 31), (25, 28), (25, 35)], PLU[3]); c.r(29, 30, 31, 33, PLU[1])      # tied, with a bow: you do that with a parcel
    return c


# ---------------------------------------------------------------- where she sits, and where nobody can
def arm():
    """the one you may sit in: rose plush gone bald on the arms, a cushion of her own making. Canvas 52 x 54, foot (26, 46): its back to her chest"""
    w, h, F = 52, 54, 46
    c = Cv(w, h); ys, xs = grid(w, h); Q = ROS
    for x in (8, 38):
        P(c, [(x, F - 6), (x + 5, F - 6), (x + 4, F), (x + 1, F)], CHR[2])
    k = poly(w, h, [(9, 30), (7, 14), (10, 6), (18, 3), (26, 2), (34, 3), (41, 6), (44, 14), (42, 30)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[2]); c.on(j & (np.hypot((xs - 20) / 13., (ys - 9) / 6.) < 1), Q[3]); c.on(j & (xs > 39), Q[1]); c.on(j & (ys > 24), Q[1]); c.r(15, 5, 35, 5, Q[4])
    [c.on(j & (np.abs(xs - 25.5 - q * (1 + (18 - ys) * .02)) < .6) & (ys > 6), Q[1]) for q in (-9, 0, 9)]
    k = poly(w, h, [(11, 28), (40, 28), (43, 35), (8, 35)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[3]); c.on(j & (ys < 31), Q[4]); c.r(8, 34, 43, F - 5, OUT); c.r(9, 35, 42, F - 6, Q[2]); c.r(9, 35, 42, 35, Q[3]); c.r(9, F - 7, 42, F - 6, Q[1])                            # seat, front
    for s in (0, 1):                                                                                                 # arms: rolls, seen end on
        x = 3 if not s else 38; c.on(rect(w, h, x, 25, x + 10, F - 5), OUT); c.r(x + 1, 25, x + 9, F - 6, Q[2]); c.r(x + 1, 25, x + 2, F - 6, Q[3]); c.r(x + 8, 25, x + 9, F - 6, Q[1]); disc(c, x + 5, 23, 5, 4.6, Q[3]); c.on(ell(w, h, x + 4, 21.6, 3, 2), Q[4]); disc(c, x + 5, 24, 1.8, 1.6, Q[2], Q[1]); c.r(x + 3, 19, x + 7, 19, CRM[2])
    k = poly(w, h, [(16, 18), (19, 16), (32, 15), (35, 18), (36, 30), (32, 32), (19, 32), (15, 30)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, LIL[2]); c.on(j & (ys < 18), LIL[4]); c.on(j & (xs > 33), LIL[0]); c.on(j & (ys > 29), LIL[0]); stamp(c, 22, 19, ('..a...a..', '.aba.aba.', '.abbabba.', '..abcba..', '...aca...', '....g....', '..g.g.g..', '...ggg...'), {'a': PLU[1], 'b': PLU[3], 'c': MUS[3], 'g': GRN[2]})     # a flag iris, worked in wool
    [(c.px(x, y, MUS[2]), c.px(x + d, y + 1, MUS[3])) for x, y, d in ((15, 17, -1), (36, 17, 1), (14, 31, -1), (37, 31, 1))]
    return c


def sleeve(c, x, y, L, a, b, Q, cuff, lean=0., s=1):
    """one sleeve hanging: round at the shoulder, narrower to its cuff, two buttons. (x, y) the middle of its top, L its length, a and b half its width above and at the cuff"""
    w, h = c.w, c.h; ys, xs = grid(w, h); u = np.clip((ys - y) / L, 0, 1); m = x + lean * (ys - y) + 1.2 * np.sin(u * 5.); r = a + (b - a) * u ** .8; r = np.where(ys - y < 4, a * np.sqrt(np.clip(1 - ((4 - (ys - y)) / 4.6) ** 2, 0, 1)), r)
    k = (np.abs(xs - m) <= r) & (ys >= y) & (ys <= y + L); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[2]); c.on(j & (xs < m - r * .35), Q[3]); c.on(j & (xs > m + r * .45), Q[1]); c.on(j & (np.abs(ys - y - L * .5 - (xs - m) * .5) < .8) & (xs > m - 1), Q[1])
    c.on(j & (ys > y + L - 6), cuff[3]); c.on(j & (ys > y + L - 6) & (xs > m + r * .3), cuff[1]); c.on(k & (np.abs(ys - y - L + 6) < .6), OUT); c.px(int(round(x + lean * (L - 3) + 1.2 * np.sin(4.6))) - 1, int(y + L - 3), OUT)


def sleeves():
    """the sleeve rail. Everybody's sleeves for a month, stuffed so they hang as they'll be worn: a man's, a coat's, a puffed one, a small one, each with its own cuff, a pin through every shoulder. Canvas 62 x 46,
    foot (31, 38): to her chest"""
    w, h, F = 62, 46, 38
    c = Cv(w, h); T = 8
    for x in (5, 53):
        c.r(x, T - 3, x + 3, F, OUT); c.r(x + 1, T - 2, x + 2, F - 1, OAK[3]); c.r(x + 1, T - 2, x + 1, F - 1, OAK[5]); P(c, [(x - 4, F), (x - 1, F - 4), (x + 4, F - 4), (x + 7, F)], OAK[3]); c.px(x - 1, F - 2, OAK[5])
    c.r(3, T - 1, 58, T + 2, OUT); c.r(4, T, 57, T + 1, OAK[3]); c.r(4, T, 57, T, OAK[5])
    for x, L, a, q, cf, puff in ((14, 23, 4, NAV, WHT, 0), (25, 21, 4, GRN, MUS, 0), (36, 22, 4, PLU, ROS, 1), (47, 16, 3, RUS, CRM, 0)):
        y = T - 3; n = int(L * .46)
        for t in range(L + 1):                                                                                        # round at the shoulder, bent at the elbow, narrower to the wrist
            u = t / float(L); r = a * np.sqrt(max(0., 1 - ((3 - t) / 3.6) ** 2)) if t < 3 else a + (2 if puff and t < n else 0) * np.sin(np.pi * min(1., t / float(n))) - u * 1.6; m = x + (0 if t < n else -(t - n) * .3)
            x0, x1 = int(round(m - r)), int(round(m + r)); c.r(x0 - 1, y + t, x1 + 1, y + t, OUT)
            if 0 < t < L:
                Q = cf if t > L - 5 else q; c.r(x0, y + t, x1, y + t, Q[2 if Q is not WHT else 3]); c.r(x0, y + t, x0 + 1, y + t, Q[4 if Q is WHT else 3]); c.r(x1 - (a > 3), y + t, x1, y + t, Q[1]); t == L - 5 and c.r(x0, y + t, x1, y + t, OUT)
            if t == 0:
                c.r(x0 - 1, y, x1 + 1, y, OUT)
            t == L - 3 and c.px(x1 - 2, y + t, OUT)
        c.px(x - 1, y + n, q[1]); c.px(x, y + n + 1, q[1]); c.px(x + 1, y + n, q[1]); puff and [c.px(x + d, y + n + 1, ROS[3]) for d in range(-4, 5)]
        c.px(x, y + 3, '#e04a3c'); c.px(x, y + 4, IRN[5])
    return c


def stand(lit=False):
    """a lamp on a tall foot with a fringe on its shade, so that a hem can be seen to. Canvas 34 x 70, foot (17, 62)"""
    w, h, F = 34, 70, 62
    c = Cv(w, h); ys, xs = grid(w, h); q = ['#c86a34', '#f0a04c', '#ffcf7c', '#ffe9b0', '#fff8dc'] if lit else MUS
    c.r(15, 26, 18, F - 4, OUT); c.r(16, 26, 17, F - 4, BRS[2]); c.r(16, 26, 16, F - 4, BRS[3]); [disc(c, 16.5, y, 2.2, 2, BRS[2]) for y in (34, F - 12)]; c.on(ell(w, h, 16.5, F - 3, 9.4, 3.8), OUT); c.on(ell(w, h, 16.5, F - 3.6, 8.2, 2.8), BRS[1]); c.on(ell(w, h, 14.5, F - 4.2, 5, 1.4), BRS[3])
    k = poly(w, h, [(11, 5), (22, 5), (26, 12), (31, 21), (2, 21), (7, 12)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, q[2]); c.on(j & (xs < 12), q[3]); c.on(j & (xs > 23), q[1]); [c.on(j & (np.abs((xs - 16.5) / (5.5 + (ys - 5) * .55) - v) < .05), q[1]) for v in (-.6, 0, .6)]; c.r(10, 4, 23, 6, OUT); c.r(11, 5, 22, 5, ROS[3]); c.r(15, 1, 18, 4, OUT); c.r(16, 2, 17, 3, BRS[3])
    c.r(2, 20, 31, 23, OUT); c.r(3, 21, 30, 22, ROS[2]); c.r(3, 21, 30, 21, ROS[4])
    for x in range(3, 31):
        n = 26 + (x % 3 == 0); c.r(x, 23, x, n, ROS[3] if x % 2 else ROS[1])
    return c


def rug():
    """a hooked rug in two lilacs with a flag iris in it. Canvas 116 x 62, foot (58, 31)"""
    w, h = 116, 62
    c = Cv(w, h); ys, xs = grid(w, h); cx, cy = 57.5, 30.5; sq = lambda a, b: (np.abs((xs - cx) / a) ** 3.4 + np.abs((ys - cy) / b) ** 3.4) < 1
    c.on(sq(55, 28.4), OUT)
    for (a, b, q) in ((54, 27.4, PLU[1]), (51.6, 25.2, ROS[3]), (49.8, 23.6, PLU[2]), (45, 19.6, LIL[3]), (43.6, 18.4, LIL[2])):
        c.on(sq(a, b), q)
    c.on(sq(54, 27.4) & ~sq(51.6, 25.2) & ((xs + ys) % 4 < 1.5), PLU[3]); g = sq(49.8, 23.6) & ~sq(45, 19.6); c.on(g & ((xs * 1 + ys * 2) % 9 < 2.6), PLU[3]); f = sq(43.6, 18.4); c.on(f & (ys % 4 == 1) & ((xs + ys // 4 * 3) % 6 < 3), M(LIL[2], LIL[3], .5))
    E = lambda x, y, a, b, t=0.: (((xs - x) * np.cos(t) + (ys - y) * np.sin(t)) / a) ** 2 + ((-(xs - x) * np.sin(t) + (ys - y) * np.cos(t)) / b) ** 2 < 1
    for s in (-1, 1):                                                                                                # leaves, a stem, the flower: three up, three down
        k = E(cx + s * 13, cy + 7, 11, 2.6, s * -.42); c.on(k, GRN[2]); c.on(k & (ys < cy + 6.6 - s * (xs - cx - s * 13) * .4), GRN[3])
    c.r(56, 33, 58, 46, GRN[1]); c.r(56, 33, 56, 46, GRN[3])
    for x, y, a, b, t, q in ((-6, -8, 7, 3.6, 1.1, PLU[2]), (6, -8, 7, 3.6, -1.1, PLU[1]), (0, -10, 3.8, 7, 0, PLU[3]), (-9, 1, 8, 3.8, -.35, PLU[3]), (9, 1, 8, 3.8, .35, PLU[2]), (0, 3, 4.2, 6.6, 0, PLU[4])):
        k = E(cx + x, cy + y, a, b, t); c.on(k, PLU[0]); c.on(E(cx + x, cy + y, a - 1, b - 1, t), q)
    for x, y in ((0, 1), (-7, 0), (7, 0)):
        c.on(E(cx + x, cy + y, 2.2, 1.4), MUS[3])
    return c


def bed():
    """narrow, painted white, a flag iris on its headboard; the quilt is every sample book she ever wore out, set in fans. Canvas 54 x 112, foot (27, 104)"""
    w, h, F = 66, 112, 104
    c = Cv(w, h); ys, xs = grid(w, h); e = F - 24
    k = poly(w, h, [(5, 50), (5, 18), (10, 15), (14, 9), (23, 4), (32, 2), (42, 4), (51, 9), (55, 15), (60, 18), (60, 50)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CRM[3]); c.on(j & (xs < 9), CRM[4]); c.on(j & (xs > 56), CRM[1]); c.on(j & ~(np.roll(j, 2, 0)), CRM[4]); k2 = poly(w, h, [(12, 40), (12, 20), (17, 13), (25, 8), (32, 7), (40, 8), (48, 13), (53, 20), (53, 40)]); c.on(edge(k2), CRM[1]); c.on(k2 & ~edge(k2), CRM[2])
    for x in (3, 57):                                                                                                 # posts
        c.r(x, 14, x + 5, 56, OUT); c.r(x + 1, 15, x + 4, 55, CRM[3]); c.r(x + 1, 15, x + 1, 55, CRM[4]); c.r(x + 4, 15, x + 4, 55, CRM[1]); disc(c, x + 2.5, 12, 2.8, 2.8, CRM[3]); c.px(x + 1, 11, CRM[4]); c.px(x + 2, 10, CRM[4])
    c.r(6, 36, 59, F - 6, OUT); c.r(7, 37, 58, F - 7, WHT[2])
    k = poly(w, h, [(12, 36), (17, 28), (48, 28), (54, 36), (53, 43), (49, 46), (17, 46), (12, 43)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (ys < 32), WHT[4]); c.on(j & ((ys > 42) | (xs > 50)), WHT[1]); c.on(ell(w, h, 31, 37, 13, 2.6), WHT[2]); c.r(16, 30, 16, 43, LIL[1]); c.r(49, 30, 49, 43, LIL[1]); [c.px(13 + (y % 2), y, LIL[2]) for y in range(33, 43)]; [c.px(51 + (y % 2), y, LIL[2]) for y in range(33, 43)]     # a frilled pillow
    k = poly(w, h, [(5, 50), (60, 50), (61, F - 24), (62, F - 9), (54, F - 7), (45, F - 10), (34, F - 7), (24, F - 9), (14, F - 6), (4, F - 9), (4, F - 24)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[2])
    c.on(j & (ys > e), PLU[2]); c.on(j & (ys > e) & (xs < 12), PLU[3]); c.on(j & (ys > e) & (xs > 50), PLU[1]); [c.on(j & (ys > e + 2) & (np.abs(xs - x - (ys - e) * s) < 1), PLU[1]) for x, s in ((16, -.1), (25, .05), (44, .1), (54, .1))]; [c.on(j & (ys > e + 2) & (np.abs(xs - x + 2 - (ys - e) * s) < 1), PLU[3]) for x, s in ((16, -.1), (25, .05), (44, .1))]; c.r(5, e, 60, e, PLU[4]); c.on(j & np.roll(edge(k), -3, 0) & (ys > e + 8), MUS[2])
    c.r(6, 46, 59, 51, OUT); c.r(7, 47, 58, 50, WHT[3]); c.r(7, 47, 58, 47, WHT[4]); [c.px(x, 49, LIL[0]) for x in range(9, 58, 3)]                                                                                       # the sheet, turned down
    for x in (5, 54):
        c.r(x, F - 9, x + 6, F, OUT); c.r(x + 1, F - 8, x + 5, F - 1, CRM[2]); c.r(x + 1, F - 8, x + 1, F - 1, CRM[4]); c.r(x + 5, F - 8, x + 5, F - 1, CRM[0])
    c.on(rect(w, h, 11, F - 6, 53, F - 4) & ~c.m, '#2a1a20')
    keep = np.r_[0:27, 39:66]; d = Cv(54, h); d.a[:] = c.a[:, keep]; j = j[:, keep]; c = d; w = 54; ys, xs = grid(w, h)   # a single: a man's reach across, so the middle of it is left out
    stamp(c, 21, 9, ('....aba....', '...abcba...', '.aa.aba.aa.', 'abbaabaabba', 'abcbagabcba', '.aabgggbaa.', '...abcba...', '...abcba...', '....aba....', '.....l.....', '.l...l...l.', '.ll..l..ll.', '..ll.l.ll..', '...lllll...'), {'a': PLU[1], 'b': PLU[2], 'c': PLU[4], 'g': MUS[3], 'l': GRN[2]})
    S = (ROS, TEA, MUS, PLU, CRM, GRN, RUS, LIL, NAV, ROS, MUS)                                                      # fans: each a quarter of seven rays with a red heart, one row over the next
    for r in range(5):
        for q in range(-1, 5):
            X, Y = 4 + q * 15 + (r % 2) * 7.5, 61 + r * 9; n = (r * 5 + q * 3) % 11; d = np.hypot((xs - X) / 8.2, (ys - Y) / 11.); m = j & (d < 1) & (ys <= Y) & (ys > 51) & (ys < e); a = np.floor((np.arctan2(Y - ys, xs - X) / np.pi) * 4.99).astype(int)
            for v in range(5):
                Q_ = S[(n + v * 2) % 11]; c.on(m & (a == v), Q_[3 if v > 2 else 2])
            c.on(m & (a != np.roll(a, 1, 1)) & (d > .3), WHT[2]); c.on(m & (d > .87), WHT[4]); c.on(m & (d < .26), PLU[2])
    return c


def wool():
    """three balls, clean, and one end that's got away over the side. Canvas 30 x 28, foot (14, 21): as high as her shin"""
    w, h, F = 30, 28, 21
    c = Cv(w, h); ys, xs = grid(w, h)
    for (x, y, q) in ((8, 9, CRM), (20, 9, TEA), (14, 7, PLU)):
        r = 5.4; k = ell(w, h, x, y, r, r); c.on(k, OUT); j = k & ~edge(k); c.on(j, q[2]); u, v = xs - x, ys - y; c.on(j & (u + v < -2), q[3]); c.on(j & (u + v > 4), q[1])
        c.on(j & ((u + v + 40) % 3 == 0) & (u < v + 1), q[4]); c.on(j & ((u - v + 40) % 3 == 0) & (u >= v + 1), q[1])                                                                                          # wound one way, then the other
    k = poly(w, h, [(3, 12), (25, 12), (23, F), (5, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (((xs // 3 + ys // 2) % 2) == 0), OAK[3]); c.on(j & (xs < 6), OAK[5]); c.on(j & (xs > 21), OAK[2]); c.r(2, 11, 26, 14, OUT); c.r(3, 12, 25, 13, OAK[4]); [c.px(x, 12, OAK[5]) for x in range(3, 25, 2)]
    for x, y in ((22, 10), (23, 11), (23, 12), (23, 13), (24, 14), (24, 15), (24, 16), (23, 17), (23, 18), (24, 19), (25, 20), (26, 20), (27, 19)):
        c.px(x, y, TEA[3]); c.px(x + 1, y, OUT) if y < 19 else c.px(x, y + 1, OUT)
    return c


# ---------------------------------------------------------------- by the door
def rail(coats=False):
    """what's been ordered. First curtains, forty yards in a week, folded over the rail, and nobody asks for a pattern, only how thick. From the eighth chapter coats on hangers, all sizes, in case, a bit big, a name
    tape in every collar. Canvas 96 x 72, foot (48, 64): a hand higher than she is"""
    w, h, F = 96, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (6, 86):
        c.r(x, 6, x + 3, F - 3, OUT); c.r(x + 1, 7, x + 2, F - 3, OAK[3]); c.r(x + 1, 7, x + 1, F - 3, OAK[5]); disc(c, x + 1.5, 5, 2.4, 2.4, OAK[4]); P(c, [(x - 4, F), (x - 2, F - 4), (x + 5, F - 4), (x + 7, F)], OAK[3])
    c.r(8, F - 12, 88, F - 9, OUT); c.r(9, F - 11, 87, F - 10, OAK[2]); c.r(9, F - 11, 87, F - 11, OAK[4])
    c.r(4, 8, 91, 11, OUT); c.r(5, 9, 90, 10, BRS[2]); c.r(5, 9, 90, 9, BRS[3])
    if coats:
        for i, (x, n, a, q) in enumerate(((17, 33, 7, NAV), (30, 38, 8, RUS), (44, 36, 8, GRN), (57, 38, 8, GRY), (69, 28, 7, MUS), (80, 20, 5, TEA))):
            c.r(x - 1, 6, x + 1, 8, OUT); c.px(x, 7, IRN[5]); c.r(x, 11, x, 14, IRN[4]); y = 14
            [(c.px(x + s * d, y + 1 + d // 3, OUT), c.px(x + s * d, y + 2 + d // 3, OAK[4])) for s in (-1, 1) for d in range(1, a - 1)]                                                                        # the hanger
            cloth(c, [(x - 2, y + 2), (x + 2, y + 2), (x + a - 1, y + 4), (x + a + 1, y + 8), (x + a + 1, y + n), (x - a - 1, y + n), (x - a - 1, y + 8), (x - a + 1, y + 4)], q, (), 2, 2)
            for s in (-1, 1):                                                                                        # its sleeves, hanging flat
                m = int(y + n * .72); u = x + s * (a - 1); c.r(u - 1, y + 7, u + 1, m, q[3 if s < 0 else 1]); c.r(x + s * (a - 3), y + 9, x + s * (a - 3), m, OUT); c.r(u - 1, m, u + 1, m, OUT); c.r(u - 1, m - 2, u + 1, m - 2, q[4 if s < 0 else 2])
            c.r(x, y + 7, x, y + n - 1, q[0]); [c.px(x + 1, y + v, q[4]) for v in range(10, n - 5, 6)]; P(c, [(x - 4, y + 3), (x + 4, y + 3), (x, y + 9)], q[3]); c.r(x - 1, y + 3, x + 1, y + 4, WHT[4]); c.px(x, y + 4, STM)
        return c
    for x, y1, a, q, m in ((22, 48, 13, GRN, 0), (49, 43, 12, PLU, 1), (74, 46, 11, NAV, 2)):                         # the back fall longer than the front, the rail inside the fold
        drape(c, x - a + 1, x + a, 9, y1 + 4, [q[0], q[0], q[1], q[1], q[2]], 3, .55, .5 + m); drape(c, x - a, x + a, 7, y1, q, 3, .9, .5 + m, .12)
        c.r(x - a + 1, 6, x + a - 1, 6, OUT); c.r(x - a + 1, 7, x + a - 1, 8, q[4]); c.r(x - a + 1, 9, x + a - 1, 9, q[3]); c.r(x - a + 1, 12, x + a - 1, 12, q[1])                                               # the fold: light on top, the rail's shade under it
        if m == 0:
            c.r(x - a + 1, y1 - 7, x + a - 1, y1 - 6, MUS[2]); c.r(x - a + 1, y1 - 7, x + a - 1, y1 - 7, MUS[3])
        if m == 1:
            [c.px(u, v, PLU[4]) for v in range(16, y1 - 4, 7) for u in range(x - 9 + (v // 7 % 2) * 4, x + 10, 8)]
        if m == 2:
            [c.r(u, 14, u, y1 - 3, NAV[4]) for u in (x - 7, x, x + 7)]
        c.px(x + 3, 15, IRN[5]); c.r(x + 1, 16, x + 6, 24, OUT); c.r(x + 2, 17, x + 5, 23, PAP[3]); [c.r(x + 2, v, x + 5 - (v == 22), v, PAP[0]) for v in (19, 21)]
    return c


def trunk(home=False):
    """she's packed. She's unpacked, for a pin. She's packed. When she's home it's shut, and her own cushion is on it. Canvas 56 x 58, foot (28, 50)"""
    w, h, F = 56, 58, 50
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 20; Q = TEA
    if not home:                                                                                                      # the lid, up, one shape: paper with sprigs inside it
        k = poly(w, h, [(5, T + 1), (5, 9), (9, 5), (46, 5), (50, 9), (50, T + 1)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[2]); c.on(j & (ys < 8), Q[4]); c.on(j & (xs > 47), Q[1]); c.r(9, 9, 46, T, OUT); c.r(10, 10, 45, T, CRM[2]); c.r(10, 10, 45, 10, CRM[0]); [stamp(c, x, y, ('.a.', 'aba', '.g.'), {'a': ROS[2], 'b': MUS[3], 'g': GRN[2]}) for x, y in ((13, 12), (23, 12), (33, 12), (42, 12), (18, 17), (28, 17), (38, 17))]
        k = poly(w, h, [(7, T - 5), (48, T - 5), (51, T + 1), (4, T + 1)]); c.on(k, OUT); c.on(k & ~edge(k), '#241620')                                                                                         # dark inside, and deep
        for x0, x1, y, q in ((9, 21, T - 4, ROS), (23, 33, T - 3, WHT), (35, 47, T - 4, NAV)):                        # folded, under the rim
            c.r(x0, y, x1, T, q[2 if q is not WHT else 3]); c.r(x0, y, x1, y, q[4]); c.r(x0, y + 2, x1, y + 2, q[1]); c.r(x1, y, x1, T, q[1])
        k = ell(w, h, 28, T - 5, 5.2, 4.2); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#c8382e'); c.on(j & (xs < 27) & (ys < T - 4), '#ec7a60'); c.on(j & (xs > 30), '#8e2420'); [c.r(x, T - 8, x, T - 2, '#8e2420', j) for x in (26, 30)]; stamp(c, 26, T - 9, ('g.g.g', '.ggg.'), {'g': GRN[2]}); [(c.px(x, y, WHT[4]), c.px(x, y + 1, IRN[4])) for x, y in ((24, T - 10), (32, T - 9))]                                          # a cloth tomato full of pins, on the very top
    y = T + 1; c.r(4, T, 51, F, OUT); c.r(5, y, 50, F - 1, Q[2]); c.r(5, y, 50, y, Q[4]); c.r(5, y + 1, 6, F - 1, Q[3]); c.r(48, y + 1, 50, F - 1, Q[1]); c.r(5, F - 2, 50, F - 1, Q[1])
    if home:                                                                                                          # the lid, down: a top to sit on, its front lip
        k = poly(w, h, [(8, T - 11), (47, T - 11), (51, T - 2), (4, T - 2)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[3]); c.on(j & (ys < T - 9), Q[4]); c.r(4, T - 2, 51, T + 3, OUT); c.r(5, T - 1, 50, T + 2, Q[2]); c.r(5, T - 1, 50, T - 1, Q[4]); c.r(48, T - 1, 50, T + 2, Q[1])
    for x in (13, 38):                                                                                                # wooden ribs
        c.r(x, y, x + 4, F, OUT); c.r(x + 1, y, x + 3, F - 1, OAK[3]); c.r(x + 1, y, x + 1, F - 1, OAK[5]); home and (P(c, [(x + (x < 20), T - 11), (x + 4 - (x > 20), T - 11), (x + 4, T + 3), (x, T + 3)], OAK[3]), c.r(x + 1, T - 1, x + 3, T - 1, OAK[5]))
    for x in (4, 47):
        c.r(x, F - 4, x + 4, F, OUT); c.r(x + 1, F - 3, x + 3, F - 1, BRS[2]); c.px(x + 1, F - 3, BRS[3])
    c.r(24, y + 2, 31, y + 9, OUT); c.r(25, y + 3, 30, y + 8, BRS[2]); c.r(25, y + 3, 30, y + 3, BRS[3]); c.r(27, y + 5, 28, y + 7, OUT)
    if home:                                                                                                          # her own cushion: square, buttoned, four patches
        k = poly(w, h, [(17, T - 14), (39, T - 14), (42, T - 8), (41, T - 4), (15, T - 4), (14, T - 8)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ROS[2]); c.on(j & (xs > 28) & (ys < T - 9), LIL[2]); c.on(j & (xs <= 28) & (ys >= T - 9), LIL[3]); c.on(j & (ys < T - 12) & (xs <= 28), ROS[3]); c.on(j & (ys < T - 12) & (xs > 28), LIL[3]); c.on(j & (ys > T - 6), PLU[2]); c.on(j & (xs > 39), ROS[1]); c.r(28, T - 10, 29, T - 9, MUS[3]); c.px(29, T - 9, MUS[1]); [c.px(x, y_, PLU[3]) for x, y_ in ((16, T - 13), (40, T - 13), (13, T - 4), (43, T - 4))]
    return c


def shoes(mud=False):
    """her good ones, side by side, toes to the room, on a sheet of the Record. In the tenth chapter she walked over the bridge in them at four in the morning; she's keeping the mud. Canvas 30 x 20, foot (15, 15)"""
    w, h = 30, 20
    c = Cv(w, h); ys, xs = grid(w, h); k = poly(w, h, [(3, 4), (26, 4), (28, 17), (1, 17)]); c.on(k, OUT); c.on(k & ~edge(k), WHT[2]); c.r(4, 5, 25, 5, WHT[3]); [c.r(x, y, x + 2, y, GRY[3]) for x, y in ((3, 14), (24, 8), (24, 12), (4, 9), (3, 12), (25, 15))]
    A = ('..ooooo..', '.oiiiiio.', 'oldiiidro', 'oldddddro', 'oldddddro', 'olbdddbro', 'ollbbbrro', 'olhlllrro', 'olhllrrro', '.ollllrro', '..ollrro.', '...oooo..')
    B = tuple(q[::-1].replace('l', 'L').replace('r', 'l').replace('L', 'r') for q in A)
    for x, R in ((6, A), (15, tuple(q.replace('h', 'l') for q in B))):
        K_ = {'o': OUT, 'l': ROS[2], 'r': ROS[1], 'h': ROS[4], 'd': '#3a1826', 'i': CRM[2], 'b': PLU[3]}
        for j, q in enumerate(R):
            for i, z in enumerate(q):
                if z in K_:
                    c.px(x + i, 3 + j, (OAK[2] if (i + j) % 5 else OAK[3]) if mud and j > 8 and z in 'lrh' else K_[z])
        c.px(x + (2 if x < 10 else 3), 10, ROS[4]); c.px(x + (2 if x < 10 else 3), 11, ROS[4] if not mud else ROS[2])
        mud and c.r(x + 1, 15, x + 5, 15, OAK[2])
    return c


def screen():
    """three leaves, yellow silk, flags in flower along the foot of it; a dress somebody has thrown over the top. Canvas 80 x 76, foot (40, 68): a head higher than she is"""
    w, h, F = 80, 76, 68
    c = Cv(w, h); ys, xs = grid(w, h)
    L = (((5, 9), (27, 6), (27, F - 3), (5, F)), ((27, 6), (51, 10), (51, F), (27, F - 3)), ((51, 10), (74, 6), (74, F - 4), (51, F)))
    for i, p in enumerate(L):
        k = poly(w, h, p); c.on(k, OUT); j = k & ~edge(k); q = CHR if i != 1 else ['#34140f', '#54221a', '#783820', '#9a5030', '#bc7448', '#dca072']; c.on(j, q[3]); c.on(j & np.roll(edge(k), 1, 1), q[5]); (a, b), (d, e) = p[0], p[1]; f = (e - b) / float(d - a); y = b + (xs - a) * f
        n = j & (xs > a + 3) & (xs < d - 3) & (ys > y + 5) & (ys < y + F - 9 - 6); c.on(n, OUT); m = n & ~edge(n); c.on(m, (MUS[4], M(MUS[3], MUS[4], .35), MUS[4])[i]); c.on(m & (ys < y + 9), M(MUS[3], RUS[3], .15)); c.on(j & (np.abs(ys - y - 1) < .6), q[5]); g = y + F - 20
        for u, v in (((9, 13), (15, 19), (21, 11)), ((33, 12), (40, 18), (46, 13)), ((57, 16), (64, 12), (69, 18)))[i]:   # irises: a stem, two blades, a flower
            Y = int(b + (u - a) * f + F - 18); [c.px(u, Y - t, GRN[2]) for t in range(0, v)]; [(c.px(u - 1 - t // 6, Y - t, GRN[3]), c.px(u + 1 + t // 5, Y - t, GRN[1])) for t in range(0, int(v * .7)) if m[Y - t, u - 1 - t // 6] and m[Y - t, u + 1 + t // 5]]
            if (u * 7 + v) % 3 == 0:                                                                                     # this one hasn't opened yet
                stamp(c, u - 2, Y - v - 5, ('..a..', '.aba.', '.acb.', '.aba.', '.gag.', '..g..'), {'a': PLU[1], 'b': PLU[3], 'c': PLU[4], 'g': GRN[2]}); continue
            stamp(c, u - 3, Y - v - 6, ('...a...', '..aba..', '.a.b.a.', 'abbabba', 'acagaca', '.a.b.a.', '..aca..', '...a...'), {'a': PLU[1], 'b': PLU[3], 'c': PLU[4], 'g': MUS[2]})
        c.on(m & (ys > g + 1), GRN[3]); c.on(m & (ys > g + 3), GRN[2])
    for x, y in ((27, 14), (27, F - 14), (51, 17), (51, F - 12)):
        c.r(x - 1, y, x + 1, y + 3, OUT); c.r(x - 1, y + 1, x, y + 2, BRS[3])
    drape(c, 31, 48, 6, 34, TEA, 2, 1., .3, .3); c.r(32, 5, 47, 5, OUT); c.r(32, 6, 47, 7, TEA[4]); c.r(32, 10, 47, 10, TEA[1]); c.r(32, 18, 47, 19, MUS[2]); c.r(32, 18, 47, 18, MUS[3])
    for x in (29, 46):                                                                                              # its sleeves, one each side of the fold
        k = poly(w, h, [(x, 8), (x + 4, 8), (x + 4, 21), (x + 3, 25), (x, 25), (x - 1, 20)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, TEA[3 if x < 40 else 2]); c.on(j & (ys > 21), WHT[3])
    [c.px(x, y, WHT[4]) for x, y in ((36, 13), (42, 15), (38, 23), (43, 25), (35, 28), (40, 30))]
    return c


def hats(slip=False):
    """her mother made hats: three turned blocks on her table, and the best felt, gray, still on one of them. It wanted a new band. In the end it's made somebody a pair of slippers. Canvas 60 x 62, foot (30, 54)"""
    w, h, F = 60, 62, 54
    c = Cv(w, h); ys, xs = grid(w, h); T = 30
    for p, q in (((14, T + 5), (9, F - 1)), ((43, T + 5), (48, F - 1)), ((29, T + 5), (29, F + 2))):
        bar(c, p, q, 2, CHR[2], CHR[4], CHR[1])
    c.on(ell(w, h, 29.5, T + 3, 27, 7.4), OUT); c.on(ell(w, h, 29.5, T + 2.6, 25.8, 6.2), CHR[1]); c.on(ell(w, h, 29.5, T, 27, 7.4), OUT); c.on(ell(w, h, 29.5, T, 25.8, 6.2), CHR[3]); c.on(ell(w, h, 24, T - 1.6, 17, 3.4), CHR[4]); k = ell(w, h, 29.5, T + 1, 20, 5) & (ys > T - 3); c.on(k, WHT[3]); c.on(k & ~ell(w, h, 29.5, T + .4, 18.4, 4), WHT[1])                 # a cloth under them
    def stand(x, y, n):                                                                                              # turned: a foot, a ring, a waist, a ring, the block it carries
        c.on(ell(w, h, x, y, 5, 2), OUT); c.on(ell(w, h, x, y - .3, 4, 1.1), OAK[3]); c.r(x - 1, y - n, x + 2, y - 1, OUT); c.r(x, y - n, x + 1, y - 1, OAK[4]); c.r(x + 1, y - n, x + 1, y - 1, OAK[2]); c.r(x - 2, y - n // 2 - 1, x + 3, y - n // 2 + 1, OUT); c.r(x - 1, y - n // 2, x + 2, y - n // 2, OAK[5])
    stand(12, T + 1, 9); stand(46, T + 1, 9); slip or stand(29, T + 5, 9)
    k = ell(w, h, 12.5, T - 8, 10.6, 3.6); c.on(k, OUT); c.on(k & ~edge(k), ROS[2]); c.on(k & ~edge(k) & (xs < 12) & (ys < T - 7), ROS[4]); k = ell(w, h, 12.5, T - 13, 6.6, 6.6) & (ys < T - 8); c.on(k, OUT); j = k & ~edge(k); c.on(j, ROS[2]); c.on(j & (xs < 11), ROS[3]); c.on(j & (xs > 15), ROS[1]); c.on(j & ((xs + ys) % 3 == 0) & (xs < 15), ROS[3]); c.r(7, T - 11, 18, T - 9, PLU[2]); c.r(7, T - 11, 11, T - 11, PLU[3]); disc(c, 17, T - 11, 2, 2, MUS[3]); c.px(17, T - 11, RUS[2])                       # rose straw, a flower on its band
    k = poly(w, h, [(38, T - 7), (39, T - 13), (43, T - 18), (50, T - 18), (54, T - 13), (55, T - 7), (47, T - 5)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GRN[2]); c.on(j & (xs < 43), GRN[3]); c.on(j & (xs > 51), GRN[1]); c.on(j & (ys > T - 10), GRN[0]); c.r(39, T - 8, 54, T - 8, GRN[3])                                                                         # a green cloche
    k = poly(w, h, [(50, T - 9), (52, T - 14), (55, T - 20), (57, T - 25), (58, T - 21), (57, T - 14), (54, T - 9)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RUS[3]); [c.px(int(round(52 + d * .42)), T - 10 - d, CRM[4]) for d in range(0, 13)]; [c.px(x, y, RUS[1]) for x, y in ((55, T - 13), (56, T - 16), (57, T - 19), (54, T - 11))]                                                             # and its feather, broad, a quill up the middle
    if slip:
        for x in (22, 31):                                                                                            # slippers, toes to us
            k = poly(w, h, [(x, T - 4), (x + 5, T - 4), (x + 7, T + 1), (x + 6, T + 5), (x, T + 5), (x - 1, T + 1)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GRY[2]); c.on(j & (xs < x + 2), GRY[4]); c.on(j & (ys < T - 1), GRY[0]); c.r(x + 2, T + 2, x + 3, T + 2, ROS[2])
    else:
        k = ell(w, h, 29, T - 5, 13, 4.4); c.on(k, OUT); c.on(ell(w, h, 29, T - 5.4, 11.8, 3.3), GRY[2]); c.on(ell(w, h, 25, T - 6.4, 7, 1.6), GRY[3]); k = poly(w, h, [(21, T - 6), (22, T - 15), (25, T - 18), (29, T - 16), (33, T - 18), (36, T - 15), (37, T - 6), (29, T - 4)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GRY[2]); c.on(j & (xs < 25), GRY[4]); c.on(j & (xs > 33), GRY[1]); c.on(j & (ys > T - 10), BLK[2]); c.on(j & (ys > T - 10) & (xs < 25), BLK[3]); c.r(28, T - 15, 29, T - 12, GRY[1])
    return c


# ---------------------------------------------------------------- what hangs on the wall
def pats():
    """paper patterns, pinned up in order of size: a collar, a sleeve, a back, a front with its dart, a skirt. Brown paper, a dashed line where the seam goes, a nail through the hole in each. Canvas 98 x 44"""
    w, h = 98, 44
    c = Cv(w, h); ys, xs = grid(w, h); B = ['#7a5430', '#b48a56', '#cfa570', '#e2c08c', '#f2dcb4']
    L = [([(2, 8), (6, 5), (8, 9), (11, 9), (13, 5), (17, 8), (15, 14), (10, 17), (4, 14)], (9, 5)),
         ([(18, 15), (20, 9), (25, 5), (30, 9), (32, 15), (30, 26), (20, 26)], (25, 5)),
         ([(35, 6), (39, 5), (42, 7), (46, 7), (49, 5), (53, 6), (55, 10), (52, 16), (52, 30), (36, 30), (36, 16), (33, 10)], (44, 7)),
         ([(56, 8), (61, 5), (64, 11), (69, 14), (73, 5), (75, 6), (75, 34), (58, 34), (60, 24), (60, 16), (57, 13)], (73, 7)),
         ([(82, 5), (92, 5), (93, 12), (96, 37), (90, 40), (83, 40), (77, 37), (81, 12)], (87, 5))]
    for i, (p, (x, y)) in enumerate(L):
        k = poly(w, h, p); c.on(k, OUT); j = k & ~edge(k); c.on(j, B[3]); c.on(j & ~np.roll(j, 1, 0), B[4]); c.on(j & ~np.roll(j, 1, 1), B[4]); c.on(j & ~np.roll(j, -1, 1), B[1]); c.on(j & ~np.roll(j, -1, 0), B[1])
        s = j
        for _ in range(2):
            s = s & ~edge(s)
        i and c.on(edge(s) & ((xs + ys) % 4 < 2), B[0])                                                              # where the needle goes
    [c.px(x, y, B[0]) for x, y in ((5, 9), (6, 12), (8, 14), (11, 14), (13, 12), (14, 9))]
    for x, y0, y1 in ((25, 13, 21), (44, 14, 25), (87, 14, 32)):                                                      # the straight of the cloth
        c.r(x, y0, x, y1, '#8a5a48'); [c.px(x + d, y0 + 1, '#8a5a48') for d in (-1, 1)]; [c.px(x + d, y1 - 1, '#8a5a48') for d in (-1, 1)]
    [(c.px(66 - d // 3, 32 - d, B[0]), c.px(66 + d // 3, 32 - d, B[0])) for d in range(0, 10)]                          # a dart
    for x, y in ((9, 11), (25, 6), (44, 8), (73, 7), (87, 6)):
        c.r(x - 1, y - 1, x + 1, y + 1, OUT); c.px(x, y, IRN[5]); c.px(x - 1, y - 1, IRN[4])
    return c


def mother():
    """her mother, in the hat. Canvas 28 x 34"""
    w, h = 28, 34
    c = Cv(w, h); ys, xs = grid(w, h); c.on(ell(w, h, 13.5, 16.5, 13, 16), OUT); c.on(ell(w, h, 13.5, 16.5, 12, 15), BRS[2]); c.on(ell(w, h, 13.5, 16.5, 12, 15) & (xs + ys < 24), BRS[3]); c.on(ell(w, h, 13.5, 16.5, 9.8, 12.8), OUT); g = ell(w, h, 13.5, 16.5, 9, 12); c.on(g, '#5e4e6c'); c.on(g & (ys < 12), '#6c5a7c')
    k = ell(w, h, 13.5, 28, 8.4, 6) & g; c.on(k, PLU[0]); c.on(ell(w, h, 13.5, 28.6, 7.4, 5.4) & g, PLU[1]); c.r(12, 20, 15, 23, '#d8a088'); c.on(ell(w, h, 13.5, 16.5, 4.4, 5.2), OUT); c.on(ell(w, h, 13.5, 16.5, 3.6, 4.4), '#f0c4aa'); c.r(16, 14, 16, 18, '#d8a088'); c.r(10, 13, 10, 18, '#e0c480'); c.r(17, 13, 17, 18, '#b89a58'); c.px(12, 16, OUT); c.px(15, 16, OUT); c.r(13, 19, 14, 19, '#b85a5a'); c.r(12, 23, 15, 23, WHT[3])
    c.on(ell(w, h, 13.5, 12.6, 8, 2.2), OUT); c.on(ell(w, h, 13.5, 12.2, 7, 1.2), GRY[4]); c.r(9, 5, 18, 11, OUT); c.r(10, 6, 17, 10, GRY[3]); c.r(10, 6, 12, 10, GRY[4]); c.r(17, 7, 17, 10, GRY[2]); c.r(10, 9, 17, 11, ROS[1]); c.r(10, 9, 12, 9, ROS[3])
    return c


def panes(night=False, main=False):
    """what's in the glass of the north window. Wickham's hill is in the shell already; this lays the same panes over it, or, while the bridge is out and she lodges over the post office, Main Street:
    Coyle's roof, the church on its rise, the hall's green copper and its clock, the inn. Only the glass, never the bars, the curtains or the sill. Canvas 86 x 41, foot (41, 69)"""
    c = Cv(86, 41)
    s = SHELL.setdefault(night, None) or SHELL.__setitem__(night, shell(night)) or SHELL[night]
    a = s.a[17:58, 166:252]; g = np.zeros((41, 86), bool)
    for u, v in GLASS:                                                                                                # each light, over and under its bar, as far as the curtain lets it show
        for y0, y1 in ((18, 35), (39, 56)):
            g[y0 - 17:y1 - 16, max(u + 1, 167) - 166:min(v - 1, 250) - 165] = True
    if not main:
        c.a[g] = a[g]; return c
    ys, xs = grid(86, 41); on = lambda k, q: c.on(k & g, q); bx_ = lambda x0, y0, x1, y1, q: on((xs >= x0) & (xs <= x1) & (ys >= y0) & (ys <= y1), q)
    T = (lambda d, n: n) if night else (lambda d, n: d)
    on(ys >= 0, T('#c2dde0', '#1c2842')); on(ys < 9, T('#9cc4d4', '#131a2b'))
    if night:
        [bx_(x, y, x, y, '#c8d0e0') for x, y in ((6, 4), (17, 8), (36, 3), (69, 5), (79, 11), (30, 10))]
    else:
        on(np.hypot((xs - 14) / 13., (ys - 9) / 2.6) < 1, '#f4f8ee'); on(np.hypot((xs - 74) / 11., (ys - 6) / 2.2) < 1, '#f4f8ee')
    on(ys > 24 - 5 * np.exp(-((xs - 43) / 17.) ** 2), T('#8fb08c', '#1a2634')); on(ys > 30, T('#6e9670', '#141d28'))
    # the church: slate and white boards, the steeple the highest thing in the street
    ln, sl, s2, wd, wh = T('#3c4a5c', '#0e1522'), T('#5c6c86', '#2a3856'), T('#8294ac', '#3c4e72'), T('#cfcabc', '#2c3852'), T('#f2ecdc', '#3a4864')
    on(poly(86, 41, [(47, 23), (64, 23), (67, 30), (46, 30)]), sl); on(poly(86, 41, [(47, 23), (64, 23), (64, 24), (47, 24)]), s2); bx_(47, 31, 66, 40, wd)
    [bx_(x, 32, x + 1, 35, T('#5a6c86', '#ffc860')) for x in (50, 55, 60)]
    bx_(38, 17, 47, 40, wh); bx_(45, 17, 47, 40, wd); on(poly(86, 41, [(42, 5), (43, 5), (49, 17), (36, 17)]), sl); on(poly(86, 41, [(42, 5), (42, 5), (40, 17), (36, 17)]), s2); bx_(36, 17, 49, 17, ln); bx_(42, 1, 42, 5, T('#6a5230', '#3a4864')); bx_(41, 3, 43, 3, T('#6a5230', '#3a4864'))
    bx_(40, 22, 44, 27, ln); bx_(41, 24, 43, 26, T('#d8a840', '#8a6c34')); bx_(37, 29, 48, 29, wd)
    # Coyle's: brown shingles, a brick chimney
    bx_(15, 14, 20, 26, T('#8e3e2e', '#221a2a')); bx_(15, 14, 16, 26, T('#b85a42', '#2e2436')); bx_(14, 13, 21, 14, T('#5c2a22', '#121420'))
    q = poly(86, 41, [(0, 23), (23, 23), (31, 36), (0, 36)]); on(q, T('#8a6a52', '#1c1f30')); on(q & (ys % 4 == 2), T('#6c4e3c', '#141726')); on(q & (ys == 23), T('#b8967a', '#2c3048')); on(q & (ys % 4 == 0) & ((xs * 7 + ys) % 11 < 3), T('#a68468', '#262a40')); on(q & ~np.roll(q, -1, 1), T('#4a3228', '#0e101c')); bx_(0, 37, 29, 40, T('#f0e6d0', '#2c3048')); bx_(4, 38, 9, 40, T('#5a7890', '#ffd070')); bx_(16, 38, 21, 40, T('#5a7890', '#ffd070'))
    # the hall: copper gone green, the clock in its turret at two
    bx_(68, 9, 76, 26, T('#e4dcc0', '#343e58')); bx_(75, 9, 76, 26, T('#b8ac8c', '#262e46')); q = ell(86, 41, 72, 8.6, 4.6, 4.4) & (ys < 9); on(q, T('#5f9c88', '#1e3040')); on(q & (xs < 71), T('#8cc4ac', '#2c4456')); bx_(72, 2, 72, 4, T('#3e6c60', '#16222e')); bx_(67, 9, 77, 9, T('#8a7e62', '#1c2236'))
    q = ell(86, 41, 72, 14, 3.4, 3.4); on(q, T('#4a4436', '#0e1422')); on(ell(86, 41, 72, 14, 2.4, 2.4), T('#fbf4dc', '#f0d890')); bx_(72, 12, 72, 14, '#2a2430'); bx_(73, 13, 73, 13, '#2a2430')
    q = poly(86, 41, [(59, 26), (86, 26), (86, 35), (54, 35)]); on(q, T('#5f9c88', '#1e3040')); on(q & (xs % 5 == 1), T('#47806e', '#16242e')); on(q & (ys == 26), T('#a4d4bc', '#34505e')); on(q & ~np.roll(q, 1, 1), T('#34604e', '#101a24')); bx_(54, 36, 86, 36, T('#8a7e62', '#141a2a')); bx_(56, 37, 86, 40, T('#e4dcc0', '#343e58')); [bx_(x, 38, x + 3, 40, T('#5a7890', '#ffd070')) for x in (60, 69, 78)]
    # what the glass itself does, as in the shell
    for u, v in GLASS:
        k = g & (xs + 166 > u) & (xs + 166 < v); on(k & (xs + 166 == u + 1), M(T('#c2dde0', '#1c2842'), '#ffffff', .3))
        if not night:
            d = k & (np.abs(xs + 166 - u - 5 - (56 - ys - 17) * .5) < 1); c.a[d, :3] = (c.a[d, :3] * .5 + 127).astype(np.uint8)
    return c


SHELL = {}
GLASS = ((163, 191), (194, 222), (225, 253))


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c); ys, xs = grid(c.w, c.h); rng = np.random.default_rng(38)
    K.planks(c, fl, FLR, 21, (13, 12, 13, 14), (80, 150)); K.wear(c, fl, [[(6.5, 8), (6.5, 5), (6.3, 2)], [(6.3, 3.4), (3, 2.9)], [(6.5, 5.6), (9.5, 5.6)]], '#f0d6a8', .26, 12)
    not night and K.sun(c, fl, WIN, .26, .1)
    a, b = 12, c.w - 13
    c.r(a, 8, b, 99, LIL[2]); c.r(a, 8, b, 11, LIL[0]); c.r(a, 12, b, 14, LIL[1])                                   # the paper: pale stripes, small flags in every other one
    for x in range(a, b + 1, 22):
        c.r(x, 15, min(b, x + 10), 66, LIL[3])
        for i, y in enumerate(range(20 + (x // 22 % 2) * 9, 62, 18)):
            x + 8 < b and stamp(c, x + 3, y, ('.a.a.', 'abab.'[:5], '.aga.', '..l..', '.lll.', '..l..'), {'a': LIL[0], 'b': LIL[1], 'g': MUS[2], 'l': '#8cae98'})
    for x in range(a, b + 1, 9):                                                                                      # white boards under the rail
        c.r(x, 67, min(b, x + 8), 93, (CRM[2], M(CRM[2], CRM[3], .5))[(x // 9) % 2]); c.r(x, 67, x, 93, CRM[0]); c.r(min(b, x + 1), 67, min(b, x + 1), 93, CRM[4])
    c.r(a, 63, b, 68, OUT); c.r(a, 64, b, 67, CRM[3]); c.r(a, 64, b, 64, CRM[4]); c.r(a, 67, b, 67, CRM[0]); c.r(a, 92, b, 99, OUT); c.r(a, 93, b, 98, CRM[2]); c.r(a, 93, b, 93, CRM[4]); c.r(a, 98, b, 98, CRM[0]); c.r(a, 100, b, 101, FLR[0], fl)
    # the north window: one long light in three, a sill to match, the paint gone from the middle of it, left to right
    x0, x1 = K.px_(4.6), K.px_(7.7); S = ('#131a2b', '#1c2842', '#2c3c62') if night else ('#9cc4d4', '#c2dde0', '#f4f8ee')
    c.r(x0, 13, x1, 60, OUT); c.r(x0 + 1, 14, x1 - 1, 59, CRM[3]); c.r(x0 + 1, 14, x1 - 1, 14, CRM[4]); c.r(x0 + 1, 14, x0 + 1, 59, CRM[4]); n = (x1 - x0 - 6) // 3
    for i in range(3):
        u = x0 + 4 + i * n; v = u + n - 3; g = rect(c.w, c.h, u + 1, 18, v - 1, 56); c.r(u, 17, v, 57, OUT); c.on(g, S[1]); c.on(g & (ys < 26), S[0]); not night and c.on(g & (np.hypot((xs - x0 - 30) / 22., (ys - 28) / 4.) < 1), S[2]); not night and c.on(g & (np.hypot((xs - x0 - 78) / 16., (ys - 23) / 3.) < 1), S[2])
        H = 41 + 3 * np.sin(xs / 13.); c.on(g & (ys > H), '#1a2634' if night else '#8fb08c'); c.on(g & (ys > H + 6), '#141d28' if night else '#6e9670')
        for (p, q_, e, f) in ((9, 38, 13, LIL), (24, 40, 10, ROS), (48, 36, 12, MUS), (66, 40, 12, TEA), (84, 37, 10, RUS)):        # a street going up a hill, a light in every one of them
            r = x0 + p; m = g & (xs >= r) & (xs < r + e) & (ys >= q_) & (ys < 51); c.on(m, '#26304a' if night else f[2 if f is not MUS else 3]); t = g & (np.abs(xs - r - e / 2. + .5) < (ys - q_ + 6) * 1.1) & (ys < q_) & (ys > q_ - 6); c.on(t, '#141a2c' if night else '#5c7488'); [c.r(z, q_ + 3, z + 1, q_ + 5, '#ffd66c' if night else '#fbeab0', g) for z in (r + 3, r + e - 5)]
        c.on(g & (xs == u + 1), M(S[1], '#ffffff', .3)); night or c.on(g & (np.abs(xs - u - 5 - (56 - ys) * .5) < 1), M(S[1], '#ffffff', .55)); c.r(u, 36, v, 37, CRM[3]); c.r(u, 38, v, 38, OUT)
    for s in (0, 1):                                                                                                  # her own curtains, heavy, drawn right back
        for x in range(12):
            y1 = 66 - int(2 * np.sin(x * .9)); X = x0 - 4 + x if not s else x1 + 4 - x; c.r(X, 13, X, y1, OUT if x in (0, 11) else (PLU[3], PLU[2], PLU[1], PLU[1], PLU[2])[(x + s * 2) % 5]); c.px(X, y1, OUT); 0 < x < 11 and c.px(X, y1 - 2, MUS[2])
        X = x0 - 4 if not s else x1 - 7; c.r(X, 44, X + 11, 47, OUT); c.r(X + 1, 45, X + 10, 46, MUS[2]); c.r(X + 1, 45, X + 10, 45, MUS[3])
    c.r(x0 - 9, 10, x1 + 9, 13, OUT); c.r(x0 - 8, 11, x1 + 8, 12, CHR[3]); c.r(x0 - 8, 11, x1 + 8, 11, CHR[5]); disc(c, x0 - 9, 11.5, 2.4, 2.4, CHR[4]); disc(c, x1 + 9, 11.5, 2.4, 2.4, CHR[3])
    c.r(x0 + 4, 58, x1 - 4, 66, OUT); c.r(x0 + 5, 59, x1 - 5, 62, CRM[4]); c.r(x0 + 5, 63, x1 - 5, 65, CRM[2]); c.r(x0 + 12, 60, x1 - 14, 61, OAK[4]); c.r(x0 + 16, 60, x1 - 24, 60, OAK[5]); [c.r(x0 + 12 + d, 59, x0 + 14 + d, 59, OAK[4]) for d in (4, 17, 33, 52)]       # the sill
    hang(c, pats(), 278, 15, .74); hang(c, mother(), 384, 20, .74)
    K.frame(c, DOOR, [OUT, '#54467a', '#74649c', '#9d8fbe'])
    return c


FEET = {'stove': (26, 126), 'stove_n': (26, 126), 'bolts': (40, 82), 'bolts_y': (40, 82), 'machine': (32, 56), 'trestle': (34, 50), 'stool': (13, 22), 'chest': (35, 60), 'chest_black': (35, 60), 'lamp': (6, 57), 'lamp_n': (6, 57), 'iron': (35, 40), 'cut': (54, 60), 'cut_bells': (54, 60), 'cut_small': (54, 60), 'form': (18, 56),
        'mirror': (24, 68), 'mirror_over': (24, 68), 'arm': (26, 46), 'sleeves': (31, 38), 'stand': (17, 62), 'stand_n': (17, 62), 'rug': (58, 31), 'bed': (27, 104), 'wool': (14, 21), 'rail': (48, 64), 'rail_coats': (48, 64), 'trunk': (28, 50), 'trunk_home': (28, 50), 'shoes': (15, 15), 'shoes_mud': (15, 15), 'screen': (40, 68),
        'hats': (30, 54), 'hats_slip': (30, 54), 'window': (41, 69), 'window_n': (41, 69), 'window_main': (41, 69), 'window_main_n': (41, 69)}
MAKE = {'stove': stove, 'stove_n': lambda: stove(True), 'bolts': bolts, 'bolts_y': lambda: bolts(True), 'machine': machine, 'trestle': trestle, 'stool': stool, 'chest': chest, 'chest_black': lambda: chest(True), 'lamp': lamp, 'lamp_n': lambda: lamp(True), 'iron': iron, 'cut': cut, 'cut_bells': lambda: cut('bells'),
        'cut_small': lambda: cut('small'), 'form': form, 'mirror': mirror, 'mirror_over': lambda: mirror(True), 'arm': arm, 'sleeves': sleeves, 'stand': stand, 'stand_n': lambda: stand(True), 'rug': rug, 'bed': bed, 'wool': wool, 'rail': rail, 'rail_coats': lambda: rail(True), 'trunk': trunk, 'trunk_home': lambda: trunk(True),
        'shoes': shoes, 'shoes_mud': lambda: shoes(True), 'screen': screen, 'hats': hats, 'hats_slip': lambda: hats(True), 'window': panes, 'window_n': lambda: panes(True), 'window_main': lambda: panes(False, True), 'window_main_n': lambda: panes(True, True)}
WALLP = {'pats': pats, 'mother': mother}
FLAT = ('rug',)
DECO = ('window', 'window_n', 'window_main', 'window_main_n', 'lamp', 'lamp_n', 'shoes', 'shoes_mud')      # (the game draws no night picture of a flat thing)
BOX = {'stove': (-.65, -.5, .65, 0), 'bolts': (-1.15, -.45, 1.15, 0), 'machine': (-.9, -.5, .9, 0), 'stool': (-.32, -.3, .32, 0), 'chest': (-1, -.45, 1, 0), 'iron': (-.75, -.35, .75, 0), 'cut': (-1.6, -.75, 1.6, 0), 'form': (-.4, -.35, .4, 0), 'mirror': (-.65, -.35, .65, 0), 'arm': (-.72, -.45, .72, 0), 'sleeves': (-.95, -.3, .95, 0),
       'stand': (-.3, -.3, .3, 0), 'bed': (-.78, -2.1, .78, 0), 'wool': (-.36, -.3, .36, 0), 'rail': (-1.4, -.4, 1.4, 0), 'trunk': (-.8, -.45, .8, 0), 'screen': (-1.15, -.4, 1.15, 0), 'hats': (-.75, -.45, .75, 0)}
PLACE = [('window', 6.1, -.45), ('stove', 1.05, .8), ('bolts', 3.05, .75), ('lamp', 5.04, .03), ('machine', 6.1, 1.0), ('stool', 6.25, 1.75), ('chest', 9.05, .78), ('iron', 1.5, 2.55), ('cut', 2.55, 4.95), ('form', 5.0, 3.35), ('rug', 9.0, 4.55), ('arm', 7.95, 4.35), ('stand', 9.1, 3.55), ('sleeves', 10.45, 4.15),
         ('bed', 11.75, 2.85), ('mirror', 12.2, 5.35), ('wool', 4.75, 5.55), ('rail', 1.75, 7.7), ('trunk', 4.3, 7.7), ('shoes', 7.85, 7.75), ('screen', 9.75, 7.7), ('hats', 12.0, 7.7)]
KEY, PIC, PRE, HER = 'home_vale', 'room_vale', 'iv_', (6.4, 6.3)
SPOTS = {'Iris': (7.35, 2.35), 'the thread drawer': (9.05, 1.35), 'the bolts': (3.05, 1.4), 'the machine': (7.3, 1.4), 'the cutting table': (4.6, 4.5), 'the armchair': (7.95, 4.75), 'the sleeves': (10.1, 4.8), 'the bed': (10.45, 2.2), 'the mirror': (11.2, 5.4), 'the rail': (2.4, 6.8), 'the trunk': (4.3, 6.8), 'the screen': (9.4, 6.9), 'the hats': (11.6, 6.8),
         'the stove': (1.05, 1.4)}
GLOW = [(1.05, .8, 22, 170, (255, 158, 84), .8), (5.04, 0, 48, 165, (255, 208, 136), .84), (9.1, 3.55, 46, 165, (255, 204, 134), .84), (6.4, 5.4, 0, 290, (214, 180, 150), .25)]
_C = "typeof cp3Ch==='function'&&cp3Ch()"
EXTRA = ("home:{iris:[7.35,2.35]},seat:{iv_arm:{f:'S',lift:2}},\n  when:[['iv_machine','iv_trestle',()=>((S.v3&&S.v3.val||{}).bridge|0)<3&&typeof cp3Is==='function'&&cp3Is({any:[{step:['ch3_iris',2,9]},{done:'ch3_iris'}]})],['iv_trunk','iv_trunk_home',()=>((S.v3&&S.v3.val||{}).bridge|0)>=3],['iv_window','iv_window_main',()=>((S.v3&&S.v3.val||{}).bridge|0)<3],"
         "\n   ['iv_chest','iv_chest_black',()=>%s>=4&&cp3Ch()<8],['iv_mirror','iv_mirror_over',()=>%s>=6&&cp3Ch()<14],['iv_cut','iv_cut_bells',()=>%s>=7&&cp3Ch()<12],['iv_cut','iv_cut_small',()=>%s>=12],\n   ['iv_rail','iv_rail_coats',()=>%s>=8],['iv_shoes','iv_shoes_mud',()=>%s>=10],['iv_hats','iv_hats_slip',()=>%s>=12],['iv_bolts','iv_bolts_y',()=>%s>=14]]" % ((_C,) * 8))
