"""thorne_f.py: Maud Thorne's hut at the top of the quarry. Her own stone, laid by people who knew how, and one wall that's half an inch out; at the right the house stops and the quarry goes on, with its
water coming out of it a day after the rain. A stove, two bunks, a table made of one slab, nineteen stones along the window ledge. The nineteenth is Gerald.

12 paces by 8. roomkit_f.py gives the beam and the side walls; every piece is drawn here by itself. Light from the upper left; by night the stove, the lamp one sees from the bottom of the valley, a candle.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang
from carp_f import P, grain, stamp
from fenn_f import bx, word, LET
from vale_f import cloth

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#4a433e', '#726960', '#897f72', '#a09584', '#b8ad9a']                                   # flags, walked smooth
FLOORC = '#897f72'
STB = ['#5e4632', '#8e7050', '#b4946a', '#d0b48a', '#ead4ac']                                   # her stone, buff
SND = ['#74402a', '#a46844', '#c98e5e', '#e2b482', '#f4d6aa']                                   # sandstone
GRY = ['#4e4a4a', '#747070', '#989290', '#b8b2aa', '#dad4c8']                                   # what the quarry's made of
SLT = ['#26303e', '#40505e', '#5e7280', '#869aa4', '#b6c6ca']                                   # slate
IRN = ['#17161a', '#2c2b32', '#46464f', '#666872', '#93979d', '#c8cccb']
PRP = ['#2c1c12', '#584028', '#82623e', '#a98658', '#ccac7c', '#e8d0a4']                        # pit props
OAK = ['#2c1a12', '#553622', '#7e5434', '#a6764a', '#c89a68', '#e8c494']
RED = ['#5a1a1e', '#94302c', '#c04438', '#de7454', '#f2a888']
MUS = ['#74480e', '#a87420', '#d4a038', '#eec468', '#fae4a2']
BLU = ['#1c3450', '#30587c', '#4c80a4', '#7cacc4', '#b8d6de']
GRN = ['#24361e', '#42592e', '#627f40', '#8aa65a', '#b8cc84']
WHT = ['#a49c90', '#ccc4b4', '#e6e0d0', '#f6f2e6', '#ffffff']
LTH = ['#2a1712', '#55301e', '#80482a', '#a8683c', '#cc9460']
WP, DP, DOOR, WIN = 12, 8, 6, (4.5,)
LET = dict(LET, **{'H': ('b.b', 'b.b', 'bbb', 'b.b', 'b.b'), 'O': ('bbb', 'b.b', 'b.b', 'b.b', 'bbb'), 'L': ('b..', 'b..', 'b..', 'b..', 'bbb'), 'W': ('b...b', 'b...b', 'b.b.b', 'b.b.b', '.b.b.')})


def dressed(c, x0, y0, x1, y1, Q, top=0, seed=1, out=True):
    """a squared stone: its top plane, a smooth margin, the tooling in the middle; no two masons strike alike, so by its seed it's slanted strokes, pecks, or combed lines"""
    out and c.r(x0 - 1, y0 - top - 1, x1 + 1, y1 + 1, OUT)
    if top:
        c.r(x0, y0 - top, x1, y0 - 1, Q[4]); c.r(x0, y0 - 1, x1, y0 - 1, Q[3])
    c.r(x0, y0, x1, y1, Q[2]); c.r(x0, y0, x1, y0, Q[3] if not top else M(Q[2], Q[3], .5)); c.r(x0, y0, x0, y1, Q[3]); c.r(x1, y0 + 1, x1, y1, Q[1]); c.r(x0, y1, x1, y1, Q[1])
    r = np.random.default_rng(abs(seed)); z = abs(seed) % 3
    if x1 - x0 > 8 and y1 - y0 > 7:
        for _ in range((x1 - x0) * (y1 - y0) // (26, 20, 40)[z]):
            x, y = int(r.integers(x0 + 3, x1 - 3)), int(r.integers(y0 + 3, y1 - 2)); q = M(Q[2], Q[3] if r.random() < .5 else Q[1], .6); c.px(x, y, q)
            z == 0 and c.px(x + 1, y - 1, q); z == 2 and [c.px(x + d, y, q) for d in range(1, 4) if x + d < x1 - 1]


def lump(c, cx, cy, rx, ry, Q, seed=1, k=None):
    """a rough stone: a bumpy outline, three planes"""
    ys, xs = grid(c.w, c.h); t = np.arctan2(ys - cy, xs - cx); g = np.random.default_rng(seed).random(4) * 6; r = 1 + .09 * np.sin(3 * t + g[0]) + .06 * np.sin(5 * t + g[1]); d = np.hypot((xs - cx) / rx, (ys - cy) / ry) / r
    m = d < 1; c.on(m, OUT); j = m & ~edge(m); u = (xs - cx) / rx * .6 + (ys - cy) / ry * .8; c.on(j, Q[2]); c.on(j & (u < -.28), Q[3]); c.on(j & (u < -.62), Q[4]); c.on(j & (u > .42), Q[1]); return j


# ---------------------------------------------------------------- along the back
def hearth(lit=False):
    """a chimney breast of squared stone with a lintel in one piece and a Thorne S on it, an iron box of a stove stood in the opening, kettle one side, potatoes the other. It's slate underneath: the fire
    stays in till morning. Canvas 112 x 134, foot (56, 126)"""
    w, h, F = 112, 134, 126
    c = Cv(w, h); ys, xs = grid(w, h); c.r(13, 1, 98, F - 5, OUT); y = 2; r = 0; rng = np.random.default_rng(7)
    for n in (15, 14, 16, 13, 14, 15, 14, 14):                                                                        # courses
        x = 14 - (r % 2) * 11
        while x < 98:
            L = int(rng.integers(19, 27)); a, b = max(14, x), min(97, x + L - 2); b - a > 2 and dressed(c, a, y, b, min(F - 6, y + n - 2), [STB, STB, SND, STB, GRY][int(rng.integers(0, 5))], 0, r * 9 + x, False); x += L
        y += n; r += 1
    c.on(rect(w, h, 93, 2, 97, F - 6) & (c.a[..., :3].sum(2) > 260), STB[1])
    c.r(7, 58, 104, 66, OUT); c.r(8, 59, 103, 61, STB[4]); c.r(8, 62, 103, 65, STB[2]); c.r(8, 62, 103, 62, STB[3]); c.r(8, 65, 103, 65, STB[1]); c.r(13, 67, 98, 68, STB[0])                                                                    # the shelf
    dressed(c, 16, 70, 95, 85, STB, 0, 3); [c.px(x + (y % 3), y, STB[1]) for y in (73, 76, 79, 82) for x in range(20, 46, 3)]; stamp(c, 52, 73, ('.aaaaa.', 'aab..aa', 'aa.....', '.aaaab.', '....baa', 'aa...aa', '.aaaaa.'), {'a': STB[0], 'b': STB[1]}); [c.px(x + 1, y + 1, STB[4]) for x, y in ((54, 79), (57, 79), (53, 74), (58, 77))]        # the lintel, one stone; the S
    c.r(22, 86, 89, F - 6, OUT); c.r(24, 88, 87, F - 6, '#2a1c1a'); c.r(24, 88, 27, F - 6, '#4a322a'); c.on(rect(w, h, 24, 88, 87, F - 6) & ((ys - 88) % 7 == 0), '#1c1210')
    c.r(4, F - 7, 107, F, OUT); c.r(5, F - 6, 106, F - 4, SLT[3]); c.r(5, F - 6, 106, F - 6, SLT[4]); c.r(5, F - 3, 106, F - 1, SLT[1]); [c.r(x, F - 6, x, F - 1, SLT[0]) for x in (36, 74)]                                                                               # slate, in three
    # the stove
    c.r(51, 86, 59, 96, OUT); c.r(52, 87, 58, 96, IRN[2]); c.r(52, 87, 53, 96, IRN[4]); c.r(30, 96, 81, 100, OUT); c.r(31, 97, 80, 99, IRN[3]); c.r(31, 97, 80, 97, IRN[5]); c.r(32, 100, 79, F - 9, OUT); c.r(33, 101, 78, F - 10, IRN[2]); c.r(33, 101, 34, F - 10, IRN[4]); c.r(77, 101, 78, F - 10, IRN[1])
    for x in (35, 73):
        c.r(x, F - 10, x + 4, F - 6, OUT); c.r(x + 1, F - 9, x + 3, F - 7, IRN[3])
    c.r(39, 103, 64, F - 12, OUT); c.r(40, 104, 63, F - 13, '#ff9238' if lit else '#4a1e18'); g = rect(w, h, 40, 104, 63, F - 13)
    if lit:
        c.on(g & (ys > 108), '#ffc05a'); c.on(g & (ys > 110), '#ffe9a0'); c.on(g & (ys < 106), '#c8482a')
    else:
        c.on(g & (ys > 109), '#8e3a24'); [c.px(x, 110, '#e8803c') for x in (43, 48, 52, 57, 61)]
    [c.r(x, 104, x + 1, F - 13, IRN[1]) for x in (44, 50, 56)]; c.r(67, 104, 75, 107, OUT); c.r(68, 105, 74, 106, IRN[4]); disc(c, 71, F - 14, 1.4, 1.4, BRS[2]); c.r(39, 102, 64, 102, IRN[4])
    # the kettle, big and black (Gerald's been behind it), a pot of potatoes
    k = poly(w, h, [(27, 96), (25, 91), (28, 86), (39, 86), (42, 91), (40, 96)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[2]); c.on(j & (xs < 31), IRN[4]); c.on(j & (xs > 38), IRN[1]); bar(c, (41, 90), (46, 86), 1, IRN[3]); c.r(31, 84, 36, 86, OUT); c.r(32, 85, 35, 85, IRN[4]); [c.px(int(round(33.5 + 6 * np.cos(a))), int(round(85 - 5 * np.sin(a))), IRN[4]) for a in np.linspace(.3, 2.84, 16)]
    c.r(62, 88, 79, 96, OUT); c.r(63, 89, 78, 95, BLU[2]); c.r(63, 89, 64, 95, BLU[4]); c.r(77, 89, 78, 95, BLU[1]); c.r(61, 87, 80, 89, OUT); c.r(62, 88, 79, 88, BLU[4]); [(disc(c, x, 86, 2, 1.6, SND[3]), c.px(x - 1, 85, SND[4])) for x in (66, 71, 75)]
    # on the shelf: tea, a mug, wedges in a row by size, a photograph
    bx(c, 14, 46, 24, 58, RED); c.r(16, 50, 22, 54, MUS[3]); c.r(13, 44, 25, 47, OUT); c.r(14, 45, 24, 46, RED[3]); c.r(30, 51, 36, 58, OUT); c.r(31, 52, 35, 57, WHT[3]); c.r(31, 52, 35, 52, BLU[2]); c.r(35, 53, 35, 57, WHT[1]); c.r(37, 53, 38, 56, OUT)
    for i, n in enumerate((12, 10, 8, 6)):
        x = 46 + i * 6; P(c, [(x, 58 - n), (x + 4, 58 - n), (x + 3, 58), (x + 1, 58)], IRN[3]); c.r(x + 1, 59 - n, x + 3, 59 - n, IRN[5])
    bx(c, 78, 40, 95, 58, OAK, 3); c.r(80, 42, 93, 56, OUT); c.r(81, 43, 92, 55, '#cfc0a0'); c.r(81, 52, 92, 55, '#8e8068'); c.r(84, 48, 89, 55, '#5e564c'); c.r(85, 45, 88, 48, '#e8d8b8'); c.r(83, 44, 90, 45, '#4a4238'); c.px(86, 47, OUT); c.r(88, 47, 89, 47, '#4a4238')               # Saul: one eye shut
    return c


def ledge(moss=False):
    """the window ledge: that's sandstone, that's sandstone, that's shale. That's Gerald: a round pale one with a face, if you want there to be one, in a red handkerchief drawn up about him. In the end he's got
    moss; it suits him. Canvas 128 x 32: hangs on the wall"""
    w, h = 128, 32
    c = Cv(w, h); Y = 17; ys, xs = grid(w, h)
    for x in (14, 60, 104):
        P(c, [(x, Y + 6), (x + 9, Y + 6), (x + 7, Y + 12), (x + 2, Y + 12)], STB[1]); c.r(x + 2, Y + 8, x + 3, Y + 10, STB[3])
    P(c, [(6, Y - 2), (121, Y - 2), (126, Y + 3), (1, Y + 3)], STB[4]); c.r(5, Y - 1, 122, Y - 1, STB[3]); c.r(1, Y + 3, 126, Y + 7, OUT); c.r(2, Y + 4, 125, Y + 6, STB[2]); c.r(2, Y + 4, 125, Y + 4, STB[3]); c.r(2, Y + 6, 125, Y + 6, STB[1])
    CHK, FLN, RST = ['#8a8474', '#b8b2a0', '#d6d0bc', '#ebe6d4', '#fbf8ec'], ['#1c1a20', '#36323a', '#504c54', '#767078', '#a8a4a8'], ['#4c2a22', '#7c4634', '#a4644a', '#c48a6a', '#e2b496']
    S_ = [(20, 9, [(0, 0), (1, -5), (5, -7), (9, -4), (9, 0)], SND, 0), (31, 7, [(0, 0), (0, -6), (3, -9), (7, -6), (7, 0)], SND, 1), (40, 10, [(0, 0), (0, -4), (10, -5), (10, 0)], SLT, 2), (52, 8, [(0, 0), (1, -4), (4, -6), (7, -5), (8, 0)], FLN, 3),
          (62, 8, [(0, 0), (0, -7), (8, -7), (8, 0)], RST, 4), (72, 9, [(0, 0), (2, -4), (7, -5), (9, -2), (9, 0)], CHK, 5), (83, 7, [(0, 0), (1, -6), (3, -10), (6, -6), (7, 0)], [M(p, q, .5) for p, q in zip(SLT, BLU)], 6), (92, 8, [(0, 0), (1, -5), (5, -6), (8, -3), (8, 0)], GRY, 7)]
    for x, L, p, q, n in S_:                                                                                          # eight, each of its kind; the rest are behind them
        k = poly(w, h, [(x + a, Y + 1 + b) for a, b in p]); c.on(k, OUT); j = k & ~edge(k); c.on(j, q[2]); u = (xs - x) / float(L) + (ys - Y - 1) / 8.; c.on(j & (u < -.12), q[3]); c.on(j & (u < -.42), q[4]); c.on(j & (u > .5), q[1])
        n == 1 and c.on(j & ((ys + xs // 3) % 3 == 0), q[1]); n == 2 and c.on(j & (ys % 2 == 0), q[1]); n == 4 and [c.px(x + a, Y + b, WHT[3]) for a, b in ((2, -4), (5, -2), (4, -5))]; n == 6 and c.on(j & (np.abs(xs - x - 3) < .6), WHT[3]); n == 7 and c.on(j & (np.abs((xs - x) * .5 + ys - Y + 1) < .6), WHT[3]); n == 3 and c.px(x + 3, Y - 3, WHT[4])
    # Gerald
    k = ell(w, h, 114, Y - 6, 7.4, 6.6); c.on(k, OUT); j = k & ~edge(k); Q = CHK; c.on(j, Q[3]); c.on(j & (xs + ys < 114 + Y - 11), Q[4]); c.on(j & (xs + ys > 114 + Y - 2), Q[1]); c.on(j & (xs + ys > 114 + Y - 5) & (xs + ys <= 114 + Y - 2), Q[2])
    [c.px(x, y, q) for x, y, q in ((110, Y - 8, FLN[2]), (111, Y - 8, FLN[3]), (110, Y - 7, FLN[3]), (115, Y - 9, FLN[2]), (116, Y - 9, FLN[3]), (115, Y - 8, FLN[2]), (116, Y - 8, FLN[3]))]; [c.px(x, y, FLN[3]) for x, y in ((109, Y - 5), (110, Y - 5), (111, Y - 4), (112, Y - 4), (113, Y - 4), (114, Y - 5), (115, Y - 5), (116, Y - 5), (117, Y - 6))]     # two dents and a crack
    if moss:
        c.on(j & (ys < Y - 9 + np.sin(xs * 1.3)), GRN[3]); c.on(j & (ys < Y - 10) & (xs < 114), GRN[4]); [c.px(x, Y - 8, GRN[2]) for x in (108, 118, 119)]
    k = poly(w, h, [(103, Y - 4), (107, Y - 2), (110, Y - 1), (114, Y - 2), (118, Y - 1), (121, Y - 3), (124, Y - 4), (124, Y + 1), (121, Y + 4), (107, Y + 4), (103, Y + 1)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (xs < 109), RED[3]); c.on(j & (xs > 119), RED[1]); c.on(j & (ys > Y + 1), RED[1]); [c.px(x, y, WHT[3]) for x, y in ((106, Y), (110, Y + 1), (114, Y), (118, Y + 1), (121, Y - 1))]
    return c


def nail(bob=False):
    """a nail, and a pencil line where the wall ought to be: it's half an inch out, she's never said by whom. Later Saul's bob hangs from it, and doesn't move. Canvas 20 x 62: hangs on the wall"""
    w, h = 20, 62
    c = Cv(w, h); [c.px(5, y, STB[0]) for y in range(8, 34) if y % 4]; c.r(3, 34, 8, 34, STB[0]); c.r(7, 3, 10, 6, OUT); c.r(8, 4, 9, 5, IRN[4]); c.px(8, 4, IRN[5])
    if bob:
        c.r(9, 6, 9, 21, WHT[4]); c.r(8, 21, 10, 22, OUT); c.r(9, 21, 9, 21, IRN[4]); stamp(c, 6, 22, ('.ooooo.', 'obbaaco', 'obbaaco', '.obaao.', '.obaco.', '..oko..', '..oko..', '...o...'), {'o': OUT, 'b': BRS[3], 'a': BRS[2], 'c': BRS[1], 'k': IRN[3]})
    return c


def banker(slate=False):
    """a mason's bench: a baulk across two stones, a block on it with a letter half cut, a mallet turned hollow by one hand. In the eleventh chapter it's a slate for your gate. Below the name it's blank:
    there's room. Canvas 84 x 66, foot (42, 58)"""
    w, h, F = 84, 66, 58
    c = Cv(w, h); T = F - 26; ys, xs = grid(w, h)
    for i, x in enumerate((9, 57)):
        dressed(c, x, F - 9, x + 17, F - 1, GRY, 0, 4 + i * 4); dressed(c, x + 1, T + 8, x + 16, F - 11, (GRY, STB)[i], 0, 12 + i)
    c.r(3, T - 4, 80, T + 7, OUT); c.r(4, T - 3, 79, T + 1, PRP[4]); c.r(4, T - 3, 79, T - 3, PRP[5]); c.r(4, T + 2, 79, T + 6, PRP[2]); c.r(4, T + 2, 79, T + 2, PRP[3]); grain(c, rect(w, h, 6, T + 3, 77, T + 5), PRP[1], 8, 2, (6, 16)); grain(c, rect(w, h, 6, T - 2, 77, T), PRP[3], 7, 3, (6, 14)); disc(c, 7, T + 4, 1, 1, PRP[1], None)
    if slate:
        k = poly(w, h, [(15, T - 24), (22, T - 25), (51, T - 26), (54, T - 24), (54, T - 10), (53, T - 1), (14, T - 1), (14, T - 14)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SLT[2]); c.on(j & ~np.roll(j, 1, 0), SLT[4]); c.on(j & ~np.roll(j, 1, 1), SLT[3]); c.on(j & ~np.roll(j, -1, 1), SLT[1]); c.on(j & ~np.roll(j, -1, 0), SLT[1]); c.on(j & (np.abs(ys - T + 5 + xs * .12) < .5) & (xs > 34), SLT[3]); x = 21
        for q in 'HOLLOW':
            stamp(c, x, T - 19, LET[q], {'b': WHT[3]}); x += len(LET[q][0]) + 1
        c.r(20, T - 12, 49, T - 12, SLT[1])
    else:
        k = poly(w, h, [(17, T - 22), (30, T - 23), (49, T - 22), (52, T - 17), (51, T - 8), (52, T - 1), (14, T - 1), (15, T - 9), (13, T - 16)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SND[2]); c.on(j & (ys < T - 16), SND[4]); c.on(j & (ys == T - 17), SND[3]); c.on(j & (ys >= T - 16) & (xs < 16), SND[3]); c.on(j & (ys >= T - 16) & (xs > 49), SND[1]); c.on(j & (ys > T - 4), SND[1])
        [c.px(x + v, T - 5 + v, SND[0]) for x in range(17, 50, 4) for v in range(3)]; c.r(16, T - 6, 49, T - 6, SND[3])                                                                          # the claw's teeth, along what's still rough
        stamp(c, 21, T - 14, ('.aaa..', 'aab.a.', 'aa....', '.aaaa.', '...baa', 'a...aa', '.aaaa.'), {'a': SND[0], 'b': SND[1]}); c.r(31, T - 14, 31, T - 8, SND[0]); c.r(32, T - 14, 34, T - 14, SND[0]); [c.px(35 + u, T - 14 + v, IRN[1]) for u, v in ((3, 0), (5, 0), (7, 0), (3, 3), (6, 3), (3, 6), (5, 6), (7, 6))]                                # cut as far as the chisel's got, pencilled on from there
        c.r(56, T - 1, 66, T + 1, OUT); c.r(57, T, 65, T, IRN[4]); c.r(57, T, 58, T, IRN[5]); c.r(64, T, 65, T, IRN[2])                                                                                      # the chisel, laid by
    X = 0 if not slate else 3
    k = ell(w, h, 63 + X, T - 8, 5.4, 5); c.on(k | rect(w, h, 58 + X, T - 9, 68 + X, T - 5), OUT); c.r(59 + X, T - 10, 67 + X, T - 6, OAK[4]); c.r(59 + X, T - 10, 60 + X, T - 6, OAK[5]); c.r(66 + X, T - 10, 67 + X, T - 6, OAK[2]); c.r(62 + X, T - 6, 64 + X, T - 6, OAK[2]); c.r(61 + X, T - 4, 65 + X, T - 2, OUT); c.r(62 + X, T - 5, 64 + X, T - 2, PRP[4])                                       # the mallet, on its head's side
    for i, x in enumerate((71, 74, 77) if not slate else (76,)):
        c.r(x, T - 12 + i * 2, x + 2, T - 2, OUT); c.r(x + 1, T - 11 + i * 2, x + 1, T - 3, IRN[5 - i % 2])
    for x, y in (((13, T - 2), (53, T)) if not slate else ((57, T - 1), (11, T))):
        c.r(x, y, x + 1, y, (SLT if slate else SND)[3])
    for x, y in ((33, F + 1), (37, F), (42, F + 1), (47, F + 1)) if not slate else ((31, F + 1), (40, F), (44, F + 1), (50, F + 1)):    # chips, on the floor
        c.r(x, y, x + 1 + x % 2, y, (SLT if slate else SND)[3]); c.r(x, y + 1, x + 1 + x % 2, y + 1, OUT)
    return c


def ledgers():
    """the quarry's ledgers, shelf on shelf, back to 1871; dust along the tops. One's been pushed in less far than the others and there's no dust on that. Canvas 72 x 72, foot (36, 64)"""
    w, h, F = 72, 72, 64
    c = Cv(w, h); T = 16; c.r(6, T, 65, F, OUT); c.r(7, T + 1, 64, F - 1, OAK[2]); c.r(7, T + 1, 8, F - 1, OAK[4]); c.r(63, T + 1, 64, F - 1, OAK[1]); c.r(11, T + 4, 60, F - 5, '#1e1412'); c.r(3, T - 3, 68, T + 3, OUT); c.r(4, T - 2, 67, T, OAK[4]); c.r(4, T - 2, 67, T - 2, OAK[5]); c.r(4, T + 1, 67, T + 2, OAK[2])
    B = (LTH, GRN, LTH, RED, SLT, LTH, MUS, LTH, BLU, LTH, RED, GRN, SLT); i = 0
    for y in (T + 22, F - 5):
        x = 12
        while x < 58:
            a = (7, 6, 8, 7, 6)[i % 5]; b = (16, 14, 15, 17, 14)[(i * 3) % 5]; q = B[i % 13]; a = min(a, 60 - x); out = i == 9
            if out:
                c.r(x, y - b, x + a, y + 2, OUT); c.r(x + 1, y - b + 1, x + a - 1, y + 1, LTH[3]); c.r(x + 1, y - b + 1, x + 1, y + 1, LTH[4]); c.r(x + 1, y - b - 2, x + a - 1, y - b, WHT[3]); c.r(x + 1, y - b, x + a - 1, y - b, WHT[1]); c.r(x, y - b - 3, x + a, y - b - 3, OUT)
            else:
                c.r(x, y - b, x + a, y, OUT); c.r(x + 1, y - b + 1, x + a - 1, y - 1, q[1]); c.r(x + 1, y - b + 1, x + 1, y - 1, q[3]); c.r(x + 1, y - b, x + a - 1, y - b, '#b8b0a4')
            v = i * 5 % 7; c.r(x + 2, y - b + 3 + v % 3, x + a - 1, y - b + 3 + v % 3 + (3, 2, 4, 1, 3, 5, 2)[v], MUS[4] if out else (WHT[1], WHT[2], STB[3], WHT[0], MUS[3], WHT[1], STB[4])[v]); v % 2 and c.r(x + 2, y - 4, x + a - 1, y - 4, BRS[2]); v % 3 == 0 and c.r(x + 2, y - 6, x + a - 1, y - 6, q[3]); x += a; i += 1
        c.r(9, y + 1, 62, y + 4, OUT) if y < F - 6 else None; y < F - 6 and (c.r(10, y + 2, 61, y + 2, OAK[4]), c.r(10, y + 3, 61, y + 3, OAK[2]))
        if y >= F - 6:
            c.r(6, F - 4, 65, F, OUT); c.r(7, F - 3, 64, F - 1, OAK[3]); c.r(7, F - 3, 64, F - 3, OAK[4])
    i = 9; x = 12                                                                                                    # (the one that stands out hangs over its board)
    c.r(10, T - 9, 40, T - 3, OUT); c.r(11, T - 8, 39, T - 7, LTH[3]); c.r(11, T - 6, 38, T - 5, WHT[3]); c.r(11, T - 4, 39, T - 4, LTH[1]); c.r(13, T - 14, 37, T - 9, OUT); c.r(14, T - 13, 36, T - 12, SLT[2]); c.r(14, T - 11, 35, T - 10, WHT[2])                       # two that wouldn't go in
    c.r(48, T - 9, 55, T - 3, OUT); c.r(49, T - 8, 54, T - 4, SLT[2]); c.r(49, T - 8, 49, T - 4, SLT[4]); c.r(50, T - 9, 53, T - 9, IRN[0]); bar(c, (53, T - 10), (58, T - 14), 1, WHT[3], WHT[4])                                                                   # ink
    return c


def trough():
    """water comes out of the rock a day after, as if it's been thinking about it: a wooden spout, a trough cut from one stone, a tin cup on a nail. Canvas 88 x 72, foot (44, 64)"""
    w, h, F = 88, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 24
    k = poly(w, h, [(8, T), (78, T), (82, T + 9), (79, F), (9, F), (5, T + 9)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GRY[2]); c.on(j & (ys < T + 9), GRY[4]); c.on(j & (ys > F - 4), GRY[1]); c.on(j & (xs > 74) & (ys > T + 9), GRY[1]); c.on(j & (xs < 10) & (ys > T + 9), GRY[3]); [(c.px(x, y, GRY[1]), c.px(x + 1, y - 1, GRY[1])) for y in (T + 14, T + 18) for x in range(14 + (y % 3), 74, 5)]; c.r(6, T + 10, 80, T + 10, GRY[3])
    c.on(poly(w, h, [(13, T + 2), (73, T + 2), (76, T + 8), (11, T + 8)]), OUT); g = poly(w, h, [(14, T + 4), (72, T + 4), (74, T + 7), (13, T + 7)]); c.on(g, '#5e98a4'); c.r(14, T + 3, 72, T + 3, GRY[0]); [c.r(x, y, x + L, y, '#b4dce0') for x, y, L in ((20, T + 6, 9), (52, T + 5, 12), (60, T + 7, 8))]
    c.on(g & (np.abs(np.hypot((xs - 40) / 10., (ys - T - 6) / 3.) - .8) < .2), '#d8f0f0')
    k = poly(w, h, [(28, 9), (32, 3), (39, 1), (47, 2), (52, 7), (53, 14), (48, 18), (32, 18), (27, 14)]); c.on(k, SLT[0]); j = k & ~edge(k); c.on(j, SLT[1]); c.on(j & (ys < 6), SLT[3]); c.on(j & (ys < 9) & (xs < 33), SLT[2]); P(c, [(35, 8), (45, 8), (46, 17), (34, 17)], PRP[2]); c.r(36, 9, 44, 11, PRP[1]); c.r(37, 9, 43, 11, '#5e98a4'); c.r(35, 13, 45, 13, PRP[4]); c.r(35, 14, 45, 16, PRP[3]); [c.r(x, 14, x, 16, PRP[1]) for x in (39, 43)]                                                          # the spout's end
    c.r(38, 14, 42, T + 5, '#3e7484'); c.r(39, 13, 41, T + 5, '#9cd0d8'); c.r(39, 13, 39, T + 5, '#e6f8f6'); [c.px(x, y, '#e6f8f6') for x, y in ((36, T + 3), (44, T + 2), (35, T + 5), (46, T + 4), (41, T + 1))]
    c.r(61, 9, 64, 12, OUT); c.r(62, 10, 63, 11, IRN[5]); [c.px(x, y, IRN[3]) for x, y in ((61, 13), (60, 14), (64, 13), (65, 14))]; c.r(58, 14, 67, 22, OUT); c.r(59, 15, 66, 21, IRN[4]); c.r(59, 15, 60, 21, IRN[5]); c.r(65, 15, 66, 21, IRN[3]); c.r(68, 15, 69, 19, OUT)                                                                   # the cup
    cloth(c, [(12, T - 1), (25, T - 1), (26, T + 8), (25, T + 18), (19, T + 17), (12, T + 19), (11, T + 8)], WHT, ((18, T + 2, 18, T + 15),)); c.r(12, T + 13, 24, T + 13, BLU[2]); c.r(12, T + 15, 24, T + 15, BLU[2]); c.r(66, T - 2, 73, T + 1, OUT); c.r(67, T - 1, 72, T, MUS[3])
    for x, y, n in ((44, T + 9, 5), (50, T + 9, 3), (47, T + 12, 2), (31, T + 9, 4), (77, T + 6, 3)):                  # moss, only on the stone, only where it's always wet
        c.r(x, y, x + n, y + 1, GRN[2]); c.r(x, y, x + n - 1, y, GRN[3])
    return c


def coal():
    """a hod of it for one evening, as high as her shin, a scoop pushed in. Canvas 34 x 30, foot (16, 23)"""
    w, h, F = 34, 30, 23
    c = Cv(w, h); ys, xs = grid(w, h); q = ell(w, h, 16, F - 10, 8.6, 3.2)
    k = poly(w, h, [(8, F - 10), (24, F - 10), (23, F - 2), (9, F - 2)]) | ell(w, h, 16, F - 2, 6.8, 2.4) | q | poly(w, h, [(3, F - 13), (9, F - 12), (9, F - 6)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[3]); c.on(j & (xs < 12), IRN[5]); c.on(j & (xs > 20), IRN[2]); c.on(q & ~edge(q), IRN[1]); c.on(edge(q) & (ys > F - 10), IRN[5]); c.on(j & (np.abs(ys - F + 3 - 1.6 * np.sqrt(np.clip(1 - ((xs - 16) / 8.) ** 2, 0, 1))) < .6), IRN[2])    # the tin: its rim and its foot go round, its lip is pulled out to pour
    for x, y, a, b in ((12, F - 12, 4, 3), (20, F - 12, 4, 3), (16, F - 14, 5, 3.6)):
        m = ell(w, h, x, y, a, b); c.on(m, OUT); m = m & ~edge(m); c.on(m, IRN[1]); c.on(m & (xs + ys < x + y - 1), IRN[3]); c.px(x - 1, y - 1, IRN[5])
    bar(c, (20, F - 14), (26, F - 18), 2, PRP[3], PRP[5]); return c


# ---------------------------------------------------------------- the middle
def slab(two=False):
    """the table: one slab on two blocks. It took nine men; the hut was built round it. Potatoes, a knife, one mug. Since your first night up here there are two. Canvas 104 x 60, foot (52, 52)"""
    w, h, F = 104, 60, 52
    c = Cv(w, h); ys, xs = grid(w, h); T = 12
    for x in (16, 66):
        dressed(c, x, T + 22, x + 20, F - 1, STB, 0, x)
    k = poly(w, h, [(9, T + 1), (22, T - 1), (50, T), (80, T - 2), (95, T + 1), (101, T + 9), (99, T + 18), (86, T + 19), (58, T + 19), (33, T + 19), (8, T + 19), (3, T + 14), (4, T + 6)]); d = np.roll(k, 7, 0); c.on(k | d, OUT); j = (k | d) & ~edge(k | d); c.on(j, SLT[1]); c.on(j & d & ~k & (xs < 8), SLT[2]); [c.on(j & d & ~k & (ys == T + b) & (xs > a) & (xs < a + n), SLT[0]) for a, b, n in ((16, 23, 9), (47, 24, 12), (81, 22, 8))]
    e = k & ~edge(k); c.on(edge(k) & (ys > T + 8), SLT[4]); c.on(e, SLT[3]); c.on(e & (ys + xs * .06 < T + 6), SLT[4]); [c.r(x, y, x + L, y, SLT[2]) for x, y, L in ((12, T + 14, 14), (30, T + 17, 18), (58, T + 5, 12), (78, T + 14, 13), (40, T + 3, 9))]; c.on(e & (np.abs(ys - T - 11 - 2 * np.sin(xs * .16)) < .5) & (xs > 74), WHT[2])                        # a white vein
    k = ell(w, h, 30, T + 4, 12.4, 4.6) | (ell(w, h, 30, T + 5, 11, 9) & (ys > T + 4)); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (xs < 23), WHT[4]); c.on(j & (xs > 37), WHT[1]); c.on(j & (np.abs(ys - T - 9) < .6), BLU[2]); c.on(ell(w, h, 30, T + 3.6, 10.6, 3.4), '#5a4a42')
    for x, y in ((23, T + 2), (29, T), (36, T + 2), (32, T + 4), (26, T + 5)):                                        # a bowl of potatoes
        disc(c, x, y, 3.2, 2.6, SND[3]); c.r(x - 2, y - 2, x, y - 1, SND[4]); c.px(x + 2, y + 1, SND[1])
    if two:
        for x, y in ((48, T + 13), (54, T + 11)):
            disc(c, x, y, 3, 2.4, MUS[4]); c.px(x - 1, y - 1, WHT[4])
    for i, (x, y) in enumerate(((44, T + 6), (50, T + 5), (42, T + 11), (56, T + 7), (39, T + 13))):                    # peel, thick
        [c.px(x + d, y + int(round(1.4 * np.sin(d * 1.1 + i))), SND[1 + (d % 2)]) for d in range(5)]
    bar(c, (60, T + 13), (69, T + 10), 1, IRN[5], WHT[4]); c.r(55, T + 14, 60, T + 16, OUT); c.r(56, T + 15, 59, T + 15, LTH[3])
    for x, q in ((80, RED),) + (((90, BLU),) if two else ()):                                                         # a mug; two
        y = T + 5 + (x > 85) * 4; c.r(x, y - 7, x + 7, y + 1, OUT); c.r(x + 1, y - 6, x + 6, y, q[2]); c.r(x + 1, y - 6, x + 1, y, q[4]); c.r(x + 6, y - 6, x + 6, y, q[1]); c.r(x + 1, y - 6, x + 6, y - 6, '#4a2c1c'); c.r(x + 8, y - 5, x + 9, y - 1, OUT)
    return c


def seat():
    """a block of sandstone as high as a chair, dressed on its face, and a sheepskin thrown over it, crooked: one leg of it hangs down the front, the stone's bare at the other corner. It doesn't wobble. Canvas 40 x 40,
    foot (20, 32)"""
    w, h, F = 40, 40, 32
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 15; Q = ['#8a7050', '#c0a880', '#dccaa6', '#efe2c6', '#fbf5e4']
    dressed(c, 7, T, 33, F - 1, SND, 7, 8); [c.r(x, y, x, y + 2, SND[1]) for x, y in ((21, T + 8), (25, T + 5), (29, T + 9), (31, T + 4))]
    k = poly(w, h, [(8, T - 9), (13, T - 10), (22, T - 9), (28, T - 10), (31, T - 7), (28, T - 3), (27, T + 1), (23, T + 3), (19, T + 3), (17, T + 6), (16, T + 11), (13, T + 13), (9, T + 12), (8, T + 7), (5, T + 3), (4, T - 3)])
    for x in range(4, 32):                                                                                            # its edge: locks of two and three, none alike
        b = np.nonzero(k[:, x])[0]
        if len(b):
            n = (1, 2, 1, 0, 0, 2, 1)[(x * 3) % 7]; k[b[-1]:b[-1] + n + 1, x] = True
    c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[3]); c.on(j & (ys > T) & (xs > 14), Q[2]); c.on(j & (ys > T + 7), Q[2]); c.on(j & (ys < T - 6) & (xs < 24), Q[4])
    for i, (x, y, n) in enumerate(((10, T - 7, 4), (15, T - 7, 5), (20, T - 7, 4), (25, T - 7, 4), (8, T - 2, 4), (13, T - 2, 5), (18, T - 3, 4), (23, T - 3, 4), (10, T + 3, 4), (14, T + 4, 4), (11, T + 8, 3), (27, T - 5, 3), (6, T - 1, 3))):      # the wool lies one way, down and a little left
        for d in range(n):
            a = x - (d + i % 2) // 2; j[y + d, a] and c.px(a, y + d, Q[1] if y > T - 5 else Q[2]); j[y + d, a - 1] and d < n - 1 and c.px(a - 1, y + d, Q[4])
    return c


def log():
    """the other seat: a chopping block, a prop's thick end with its rings up and a hatchet stuck in it, for whoever comes. Canvas 32 x 36, foot (14, 28)"""
    w, h, F = 32, 36, 28
    c = Cv(w, h); ys, xs = grid(w, h); X, T = 13.5, F - 13
    k = poly(w, h, [(3, T), (24, T), (24, F - 5), (25, F - 2), (2, F - 2), (3, F - 6)]) | (ell(w, h, X, F - 2, 11.6, 3) & (ys > F - 3)); c.on(k, OUT); j = k & ~edge(k); c.on(j, PRP[1])
    for x in range(3, 25):                                                                                            # bark, in ribs
        q = (PRP[2], PRP[3], PRP[1], PRP[2], PRP[0])[(x * 2) % 5]; q = PRP[4] if x == 5 else PRP[0] if x > 21 and q == PRP[2] else q; c.on(j & (xs == x) & ((ys + x * 3) % 7 > 0), q)
    c.on(ell(w, h, X, T, 11.6, 4.6), OUT); c.on(ell(w, h, X, T, 10.6, 3.8), PRP[2]); c.on(ell(w, h, X, T, 9.4, 3), PRP[5]); c.on(ell(w, h, X, T, 9.4, 3) & (xs + ys * 2 > X + T * 2 + 6), PRP[4]); [c.on(np.abs(np.hypot((xs - X + .5) / 9., (ys - T) / 2.9) - t) < .09, PRP[3]) for t in (.35, .7)]
    [c.px(x, y, PRP[1]) for x, y in ((8, T - 1), (6, T - 1), (10, T), (12, T), (11, T + 2), (10, T + 3))]                # split from the heart outward
    bar(c, (17, T - 1), (27, T - 11), 1, PRP[4], PRP[5]); k = poly(w, h, [(12, T - 5), (17, T - 8), (20, T - 5), (17, T + 1), (14, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[4]); c.on(j & (xs < 15), WHT[4]); c.on(j & (xs > 17), IRN[3])                                # the hatchet
    return c


def chair():
    """hers, by the stove: ash shafts out of old picks, a seat of crane rope, one arm mended with a splint and wire. Canvas 50 x 60, foot (25, 52)"""
    w, h, F = 50, 60, 52
    c = Cv(w, h); ys, xs = grid(w, h)
    for x, y in ((10, 12), (36, 12)):
        bar(c, (x, y), (x, F - 6), 3, PRP[3], PRP[5], PRP[1])
    k = poly(w, h, [(8, 14), (9, 7), (17, 3), (32, 3), (40, 7), (41, 14), (33, 11), (16, 11)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PRP[3]); c.on(j & (ys < 6), PRP[5]); c.on(j & (ys > 8), PRP[2])                                                                            # a bent head rail
    for x in (17, 22, 27, 32):
        c.r(x - 1, 11, x + 2, 32, OUT); c.r(x, 11, x + 1, 32, PRP[3]); c.r(x, 11, x, 32, PRP[5])
    k = cloth(c, [(15, 16), (34, 15), (36, 30), (33, 33), (16, 33), (13, 30)], MUS, (), 2, 2); c.on(k & ((ys + (xs // 2) % 2) % 4 == 0), MUS[1]); c.on(k & ((ys + (xs // 2) % 2) % 4 == 2), MUS[3])                                                                                        # knitted, badly, by somebody fond of her
    k = poly(w, h, [(11, 32), (38, 32), (42, 40), (7, 40)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PRP[4]); c.on(j & ((xs + (ys // 2) * 2) % 4 == 0), PRP[2]); c.on(j & ((ys % 2) == 0) & ((xs + (ys // 2) * 2) % 4 != 0), PRP[5]); c.r(7, 40, 42, 44, OUT); c.r(8, 41, 41, 43, PRP[3]); c.r(8, 41, 41, 41, PRP[5])
    for x in (6, 40):
        bar(c, (x, 26), (x, F - 1), 3, PRP[3], PRP[5], PRP[1]); c.r(x - 2, 22, x + 5, 27, OUT); c.r(x - 1, 23, x + 4, 26, PRP[3]); c.r(x - 1, 23, x + 4, 23, PRP[5])
    [(c.r(39, y, 44, y, OUT), c.r(40, y, 43, y, IRN[4])) for y in (30, 32, 34)]; c.r(9, 47, 39, 49, OUT); c.r(10, 48, 38, 48, PRP[3]); return c


def skin():
    """a fleece before the stove, all of it: the wool parts along the back and lies outward from there. Canvas 78 x 46, foot (39, 23)"""
    w, h = 78, 46
    Q = ['#8c7c64', '#c0ae8c', '#d6c6a4', '#e6d9ba', '#f4ebd4']; c = Cv(w, h); ys, xs = grid(w, h); k = poly(w, h, [(9, 6), (17, 11), (28, 9), (33, 3), (39, 1), (45, 3), (50, 9), (61, 11), (69, 5), (75, 9), (68, 18), (69, 28), (76, 37), (70, 42), (60, 35), (46, 37), (41, 44), (37, 44), (32, 37), (18, 35), (8, 42), (2, 37), (10, 28), (10, 18), (3, 10)]); r = np.random.default_rng(8).random((h, w)); k = (k & ~(edge(k) & (r < .35))) | (np.roll(edge(k), 1, 1) & (r > .7)); k &= rect(w, h, 1, 1, w - 2, h - 2); c.on(k, Q[0]); j = k & ~edge(k); c.on(j, Q[2]); c.on(j & (xs * .35 + ys + 2 * np.sin(xs * .7) < 34), Q[3]); c.on(j & (ys + xs * .2 + 1.5 * np.sin(xs * .8) > 44), Q[1])
    for i in range(0, 13):                                                                                            # locks, row after row, from the spine up and from the spine down
        for s in (-1, 1):
            for v in range(3, 21, 5):
                x = 7 + i * 5 + int(r[i * 3, v + 30 * (s > 0)] * 5); y = 22 + s * v + int(r[i, v + 9] * 3); lean = (x - 39) / 26.
                for d in range(4):
                    a, b = int(round(x + lean * d)), y + s * d
                    if 0 < b < h - 1 and 1 < a < w - 2 and j[b, a]:
                        c.px(a, b, M(Q[1], Q[2], .45)); j[b, a - 1] and d < 3 and c.px(a - 1, b, M(Q[3], Q[4], .7) if s < 0 or v < 9 else Q[3])
    [c.px(x, 22 + (x // 9) % 2, Q[1]) for x in range(13, 66) if x % 6]
    return c


def bunks(made=False):
    """two bunks out of pit props, lashed. Hers is the lower: from there she can put her hand flat on the wall. The upper one is where the core samples live, until you've peeled potatoes; then it's yours, any
    night. Canvas 104 x 84, foot (52, 76)"""
    w, h, F = 104, 84, 76
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(8, 20, 92, F - 8, OUT); c.r(9, 21, 91, F - 9, '#3a2a22'); [c.r(9, y, 91, y, '#4a372c') for y in range(26, F - 9, 9)]                                                                                         # boards behind
    def mat(y, q, P_, n):                                                                                            # a mattress seen from the side, a blanket over it
        c.r(10, y - 4, 90, y + 7, OUT); c.r(11, y - 3, 89, y, WHT[4]); c.r(11, y + 1, 89, y + 6, WHT[2]); [c.r(x, y + 1, x, y + 6, BLU[3]) for x in range(13, 90, 4)]
        k = poly(w, h, [(34, y - 5), (88, y - 4), (91, y + n), (80, y + n + 2), (66, y + n - 1), (52, y + n + 2), (40, y + n), (33, y + n + 1)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, q[2]); c.on(j & (ys < y - 1), q[3]); [c.on(j & (np.abs(xs - x) < 1.5), P_[2]) for x in range(41, 90, 11)]; [c.on(j & (np.abs(xs - x) < 1.5) & (ys < y - 1), P_[4]) for x in range(41, 90, 11)]; c.on(j & (ys > y + n - 3), q[1])
        k = poly(w, h, [(12, y - 1), (13, y - 7), (17, y - 9), (28, y - 8), (32, y - 4), (31, y)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (ys < y - 6), WHT[4]); c.on(j & (ys > y - 3), WHT[1])
    mat(F - 15, RED, MUS, 8)
    if made:
        mat(24, BLU, WHT, 8); P(c, [(34, 19), (44, 19), (45, 29), (34, 29)], WHT[3]); c.r(35, 20, 43, 20, WHT[4]); c.r(43, 22, 44, 28, WHT[1])                                                                      # turned down for you
    else:
        c.r(10, 26, 90, 31, OUT); c.r(11, 27, 89, 30, PRP[3]); c.r(11, 27, 89, 27, PRP[4])
        bx(c, 13, 14, 38, 26, PRP, 3); [c.r(14, y, 37, y, PRP[1]) for y in (18, 22)]; [lump(c, x, 13, 4.4, 4, q, x) for x, q in ((17, GRY), (32, SND), (25, SLT))]                                                    # a box of stones
        for i, q in enumerate((SND, GRY, SLT, SND, GRY)):                                                             # cores, stacked
            x, y = 47 + (i % 3) * 8 + (i > 2) * 4, 23 - (i > 2) * 6; disc(c, x, y, 3, 3, q[3]); c.px(x - 1, y - 1, q[4]); c.r(x, y + 1, x + 1, y + 1, q[1])
        c.r(68, 19, 88, 26, OUT); c.r(69, 20, 87, 25, WHT[3]); c.r(69, 20, 87, 20, WHT[4]); c.r(69, 24, 87, 25, WHT[1]); c.r(72, 19, 74, 26, RED[2]); disc(c, 88, 22.5, 1.6, 2.6, WHT[1])                             # a rolled map
    for y in (31, F - 9):                                                                                             # side rails
        c.r(6, y, 95, y + 6, OUT); c.r(7, y + 1, 94, y + 5, PRP[3]); c.r(7, y + 1, 94, y + 1, PRP[5]); c.r(7, y + 5, 94, y + 5, PRP[1]); grain(c, rect(w, h, 9, y + 2, 92, y + 4), PRP[2], 8, y, (6, 16))
    for x in (4, 91):                                                                                                 # props, lashed where they cross
        k = rect(w, h, x, 9, x + 8, F); c.on(k, OUT); c.r(x + 1, 11, x + 7, F - 1, PRP[2]); c.r(x + 1, 11, x + 2, F - 1, PRP[4]); c.r(x + 7, 11, x + 7, F - 1, PRP[1]); c.on(ell(w, h, x + 4, 9.5, 4.6, 2.8), OUT); c.on(ell(w, h, x + 4, 9.5, 3.6, 1.8), PRP[5]); [c.r(x + 4, y, x + 4, y + 5, PRP[1]) for y in (17, 27, 49, 56)]
        for y in (31, F - 9):
            c.r(x - 1, y, x + 9, y + 6, OUT); [c.r(x, y + v, x + 8, y + v, (WHT[1], PRP[4])[v % 2]) for v in range(1, 6)]
    for x in (74, 84):                                                                                                # a ladder
        bar(c, (x - 1, 24), (x + 1, F - 1), 2, PRP[4], PRP[5], PRP[2])
    for y in (33, 43, 53, 63):
        c.r(77, y, 84, y + 3, OUT); c.r(77, y + 1, 84, y + 2, PRP[4]); c.r(77, y + 1, 84, y + 1, PRP[5])
    k = cloth(c, [(2, 13), (8, 11), (15, 13), (18, 30), (17, 44), (11, 42), (6, 45), (1, 43), (1, 28)], GRN, ((9, 22, 8, 42),), 2, 2); P(c, [(5, 12), (12, 12), (11, 19), (7, 19)], GRN[1]); [c.px(10, y, MUS[3]) for y in (24, 30, 36)]; c.on(ell(w, h, 10, 10, 8.6, 3.4), OUT); c.on(ell(w, h, 10, 9.6, 7.4, 2.2), LTH[3]); c.on(ell(w, h, 10, 7, 5.6, 4.6), OUT); c.on(ell(w, h, 10, 7, 4.6, 3.6), LTH[3]); c.on(ell(w, h, 8.6, 5.6, 2.4, 1.6), LTH[4]); c.r(6, 9, 14, 9, LTH[1])                             # her coat and her hat, on the post
    return c


def split():
    """how it's done: a row of holes, a wedge between two shims in each, one tap each, and then down the row again. You can hear it make its mind up. Canvas 76 x 48, foot (38, 41): to her hip, no more"""
    w, h, F = 76, 48, 41
    c = Cv(w, h); ys, xs = grid(w, h); Q = [M(p, q, .3) for p, q in zip(GRY, STB)]
    k = poly(w, h, [(4, 24), (10, 13), (22, 10), (30, 7), (52, 7), (66, 9), (72, 21), (70, 29), (72, F - 2), (56, F), (52, F - 1), (20, F), (6, F - 2), (3, 33)]); c.on(k, OUT); j = k & ~edge(k)
    t = np.interp(xs, (3, 14, 26, 36, 50, 63, 74), (25, 23, 25, 24, 25, 22, 24)); c.on(j, Q[2]); c.on(j & (ys < t), Q[4]); c.on(j & (ys < t) & (ys > t - 3), Q[3])
    for p, q in (([(4, 25), (14, 24), (16, 38), (7, 39), (4, 34)], 3), ([(58, 23), (71, 23), (69, 33), (71, 39), (59, 40)], 1), ([(16, 29), (25, 26), (29, 32), (26, 40), (18, 39)], 1), ([(36, 26), (45, 25), (42, 32), (36, 33)], 3)):       # broken faces
        m = poly(w, h, p) & j & (ys > t - 1); c.on(m, Q[q]); c.on(m & ~np.roll(m, 1, 0), Q[min(4, q + 1)]); c.on(m & ~np.roll(m, -1, 1), Q[0])
    for x in (46, 51, 56, 61, 66):                                                                                     # where it was split before: half of each old hole down the edge
        y = int(t[0, x]); c.r(x, y - 1, x + 1, y + 9, Q[0]); c.r(x + 2, y, x + 2, y + 9, Q[4]); c.px(x, y + 10, Q[1])
    P_ = [(44, 11), (40, 15), (36, 19), (32, 23)]
    for (a, b), (d, e) in zip([(48, 8)] + P_, P_ + [(30, 26)]):                                                       # the crack, from hole to hole and down the front
        n = max(abs(d - a), abs(e - b)); [(c.px(int(round(a + (d - a) * i / n)), int(round(b + (e - b) * i / n)), OUT), c.px(int(round(a + (d - a) * i / n)) - 1, int(round(b + (e - b) * i / n)), Q[1])) for i in range(n + 1)]
    x = 30
    for y in range(26, F):
        x += (0, 1, 0, -1, 0, 1, 1, -1, 0)[y % 9]; c.r(x, y, x + (y < 34), y, OUT); c.px(x - 1, y, Q[4])
    for i, (x, y) in enumerate(P_):                                                                                    # steel: two shims lying outward, the wedge proud between them; the near ones driven less
        n = 4 + (i > 1) + (i > 2); c.on(ell(w, h, x + .5, y, 4, 1.8), OUT); c.r(x - 3, y - 2, x - 2, y, IRN[4]); c.r(x + 3, y - 2, x + 4, y, IRN[3]); c.r(x - 1, y - n - 1, x + 2, y, OUT); c.r(x, y - n, x + 1, y, IRN[3]); c.r(x, y - n, x, y, IRN[5]); c.r(x - 1, y - n - 1, x + 2, y - n - 1, OUT); c.r(x - 1, y - n, x + 2, y - n, IRN[5]); c.px(x - 2, y - n, OUT); c.px(x + 3, y - n, OUT)
    bar(c, (13, F + 1), (17, 21), 2, PRP[4], PRP[5], PRP[2]); c.r(11, 14, 23, 21, OUT); c.r(12, 15, 22, 20, IRN[3]); c.r(12, 15, 22, 15, IRN[5]); c.r(12, 16, 13, 20, IRN[4]); c.r(21, 16, 22, 20, IRN[2]); return c


# ---------------------------------------------------------------- by the door
def tools(less=False):
    """what she works with, every shaft between two pegs, and over it on two nails her grandmother's pick, its shaft black from hands. She put it down, and you were stood there: afterwards there are two nails. Canvas
    100 x 78, foot (50, 70)"""
    w, h, F = 100, 78, 70
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (6, 88):
        c.r(x, 5, x + 5, F, OUT); c.r(x + 1, 6, x + 4, F - 1, PRP[3]); c.r(x + 1, 6, x + 1, F - 1, PRP[5]); c.r(x + 4, 6, x + 4, F - 1, PRP[1]); P(c, [(x - 4, F), (x, F - 5), (x + 5, F - 5), (x + 9, F)], PRP[2])
    c.r(9, 8, 90, 28, OUT); [(c.r(10, y, 89, y + 5, OAK[3]), c.r(10, y, 89, y, OAK[4]), c.r(10, y + 5, 89, y + 5, OAK[1])) for y in (9, 15, 21)]; c.r(10, 27, 89, 27, OAK[1]); grain(c, rect(w, h, 12, 10, 87, 25), OAK[2], 18, 5, (6, 18))
    c.r(9, F - 16, 90, F - 12, OUT); c.r(10, F - 15, 89, F - 13, PRP[3]); c.r(10, F - 15, 89, F - 15, PRP[5]); c.r(9, 42, 90, 46, OUT); c.r(10, 43, 89, 45, PRP[3]); c.r(10, 43, 89, 43, PRP[5])
    for i, x in enumerate((17, 31, 44, 56, 67, 82)):                                                                  # hung in a row, heads up
        bar(c, (x, 34), (x, F - 3 - (i % 3)), 2, PRP[4], PRP[5], PRP[2])
        if i in (0, 3):
            a = 7 - i; c.r(x - a + 1, 31, x + a + 1, 40, OUT); c.r(x - a + 2, 32, x + a, 39, IRN[3]); c.r(x - a + 2, 32, x + a, 33, IRN[5]); c.r(x - a + 2, 32, x - a + 3, 39, IRN[4]); c.r(x + a - 1, 34, x + a, 39, IRN[2])      # sledges, two weights
        elif i == 1:
            for r, q in ((1, OUT), (0, None)):                                                                        # a pick: two points
                for u in range(-8 - r, 9 + r):
                    v = 34 + int(round((u / 8.) ** 2 * 5)); z = abs(u) < 6; c.r(x + 1 + u, v - 1 - r, x + 1 + u, v + z + r, q or IRN[3]); r or c.px(x + 1 + u, v - 1, IRN[5])
        elif i == 5:                                                                                                  # a mattock: a point one side, a broad blade the other
            c.r(x - 7, 33, x + 3, 37, OUT); c.r(x - 6, 34, x + 2, 36, IRN[3]); c.r(x - 6, 34, x + 2, 34, IRN[5]); c.r(x - 9, 31, x - 5, 41, OUT); c.r(x - 8, 32, x - 6, 40, IRN[4]); c.r(x - 8, 32, x - 8, 40, WHT[4]); P(c, [(x + 2, 33), (x + 6, 36), (x + 2, 37)], IRN[3])
        elif i == 2:
            k = poly(w, h, [(x - 4, 31), (x + 6, 31), (x + 6, 38), (x + 1, 42), (x - 4, 38)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[4]); c.on(j & (xs < x), IRN[5]); c.on(j & (xs > x + 3), IRN[3])                      # a shovel
        else:
            c.r(x - 1, 30, x + 4, F - 3, OUT); c.r(x, 31, x + 3, F - 4, IRN[3]); c.r(x, 31, x, F - 4, IRN[5]); P(c, [(x - 2, 30), (x + 5, 30), (x + 3, 36), (x, 36)], IRN[4])                                                 # a bar
        for d in (-4, 5):                                                                                             # what holds it up: two pegs
            c.r(x + d - 1, 46, x + d + 1, 48, OUT); c.px(x + d, 47, PRP[5])
    for x in (38, 60):
        c.r(x, 19, x + 2, 22, OUT); c.r(x, 19, x + 1, 20, IRN[5])
    if less:
        c.r(30, 17, 70, 18, OAK[4]); c.r(30, 14, 31, 21, OAK[4]); return c
    c.r(32, 15, 71, 19, OUT); c.r(33, 16, 70, 18, '#2a2022'); c.r(33, 16, 70, 16, '#6a5650'); [c.r(x, 17, x + 4, 17, '#46383a') for x in (52, 62)]
    for r, q in ((1, OUT), (0, IRN[4])):                                                                              # its head: bright, and thinner than it was
        for v in range(-7 - r, 8 + r):
            u = 32 + int(round((v / 8.) ** 2 * 5)); c.r(u - 1 - r, 17 + v, u + (abs(v) < 5) + r, 17 + v, q); r or c.px(u - 1, 17 + v, WHT[4])
    c.r(31, 14, 36, 20, OUT); c.r(32, 15, 35, 19, IRN[4]); c.r(32, 15, 35, 15, WHT[4]); return c


def barrow():
    """there are two sorts of day: full one way, or full the other. Canvas 62 x 40, foot (31, 32): its rim to her hip"""
    w, h, F = 62, 40, 32
    c = Cv(w, h); ys, xs = grid(w, h); bar(c, (9, F - 7), (55, F - 15), 2, PRP[3], PRP[5], PRP[1]); c.r(52, F - 17, 58, F - 12, OUT); c.r(53, F - 16, 57, F - 13, LTH[2]); c.r(53, F - 16, 57, F - 16, LTH[4])
    for x, r, q, s in ((23, 4.4, GRY, 1), (39, 4.4, GRY, 3), (30, 6, SND, 2), (26, 4, SLT, 5), (36, 4, STB, 6)):
        lump(c, x, F - 21 + (6 - r) * .8, r, r * .8, q, s)
    k = poly(w, h, [(14, F - 19), (45, F - 19), (41, F - 7), (21, F - 7)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLU[2]); c.on(j & (ys < F - 16), BLU[4]); c.on(j & (xs - (ys - F + 19) * .6 < 17), BLU[3]); c.on(j & (xs + (ys - F + 19) * .4 > 42), BLU[1]); c.on(j & (ys > F - 10), BLU[1])
    [c.on(j & (np.hypot(xs - x, (ys - y) * 1.3) < r), q) for x, y, r, q in ((26, F - 11, 2, SND[2]), (37, F - 13, 1.6, SND[2]), (31, F - 9, 1.4, SND[1]))]                               # blue paint, what's left
    bar(c, (37, F - 8), (40, F - 1), 2, IRN[3], IRN[5]); c.r(37, F - 2, 44, F, OUT); c.r(38, F - 1, 43, F - 1, IRN[4])
    y = F - 6.4; disc(c, 9, y, 6, 6, IRN[3]); c.on(ell(w, h, 9, y, 4.4, 4.4), OUT); c.on(ell(w, h, 9, y, 3.6, 3.6), '#3a2c28'); [c.on(ell(w, h, 9, y, 4, 4) & (np.abs((xs - 9) * np.sin(a) - (ys - y) * np.cos(a)) < .6), IRN[4]) for a in (.3, 1.35, 2.4)]; c.r(9, int(y), 9, int(y), IRN[5]); m = np.abs(np.hypot(xs - 9, ys - y) - 5.6) < .6; c.on(m, IRN[3]); c.on(m & (xs + ys < F + 1), IRN[5]); return c


def flags():
    """forty for a path in Wickham, or what's left of the pile. She asked what was wrong with the path. They said it's dark. Canvas 66 x 52, foot (33, 45)"""
    w, h, F = 66, 52, 45
    c = Cv(w, h); ys, xs = grid(w, h); BRN = ['#4a3c34', '#6e5c4e', '#8e7a68', '#ae9a84', '#d0bea4']; y = F; rng = np.random.default_rng(12)
    for i, (a, b, n, q) in enumerate(((5, 57, 6, GRY), (8, 60, 4, SLT), (3, 53, 5, BRN), (11, 64, 4, GRY), (7, 56, 5, SLT))):    # thick, thin, thick; one's been shoved
        top = [y - n + int(rng.integers(0, 2)) * (x not in (a, b)) for x in range(a, b + 1)]; bot = [y - int(rng.integers(0, 2)) * (i > 0) for x in range(a, b + 1)]
        for x in range(a, b + 1):
            t_, o = top[(x - a) // 5 * 5], bot[(x - a) // 7 * 7]; t_ += (x == a) * 2 + (x == b) * 1; o -= (x in (a, b)) * 1
            for v in range(t_, o + 1):
                c.px(x, v, OUT if v in (t_, o) or x in (a, b) else q[3] if v == t_ + 1 else q[1] if v == o - 1 or x > b - 4 else q[2])
        for x in range(a + 6 + i * 5, b - 5, 19):                                                                     # a flake gone from the edge
            c.r(x, y - 2, x + 3 + i % 2, y - 1, q[1]); c.px(x, y - 3, q[0])
        y -= n
    k = poly(w, h, [(12, y - 6), (30, y - 7), (52, y - 6), (56, y), (7, y)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SLT[3]); c.on(j & (ys < y - 4), SLT[4]); c.on(j & (np.abs((xs - 40) * .4 + ys - y + 3) < .5), SLT[2])
    k = poly(w, h, [(17, y - 16), (24, y - 18), (36, y - 17), (39, y - 14), (38, y - 2), (18, y - 1), (17, y - 8)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SLT[2]); c.on(j & ~np.roll(j, 1, 0), SLT[4]); c.on(j & (xs < 19), SLT[3]); c.on(j & (xs > 36), SLT[1]); stamp(c, 24, y - 12, ('a..a..aa.', 'a..a.a..a', 'aaaa.a..a', '...a.a..a', '...a..aa.'), {'a': WHT[4]})      # chalked: 40
    c.r(43, y - 5, 51, y - 2, OUT); c.r(44, y - 4, 50, y - 3, PRP[3]); c.r(44, y - 4, 50, y - 4, PRP[5]); return c


def rope():
    """the crane's old rope, a coil as high as a knee, one end up through the block it ran in, and the hook. It wants a boy to hold it; it doesn't have to be a boy. Canvas 48 x 42, foot (22, 34)"""
    w, h, F = 48, 42, 34
    c = Cv(w, h); ys, xs = grid(w, h)
    for i in range(4):
        y = F - 5 - i * 4; a = 18 - (i % 2) * 1.2 - i * .4; X = 21 + (i % 2); k = ell(w, h, X, y, a, 5); c.on(k, OUT); j = ell(w, h, X, y, a - 1, 4); c.on(j, PRP[4]); c.on(j & (ys > y + 1), PRP[3]); c.on(j & (xs < 9), PRP[5]); c.on(j & (xs > 33), PRP[2]); c.on(j & (ys > y - 1) & ((xs + ys) % 4 == 0), PRP[1])
    y = F - 18; c.on(ell(w, h, 21, y, 12, 3), OUT); c.on(ell(w, h, 21, y + .5, 10.8, 2.1), '#2c1c16')
    k = poly(w, h, [(12, y - 9), (15, y - 12), (24, y - 12), (27, y - 9), (27, y - 1), (24, y + 2), (15, y + 2), (12, y - 1)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & (xs < 15), OAK[5]); c.on(j & (xs > 24), OAK[1])                                    # the block: two cheeks, the wheel between them
    disc(c, 19.5, y - 5, 4, 4, IRN[2]); c.on(np.abs(np.hypot(xs - 19.5, ys - y + 5) - 3) < .8, IRN[4]); disc(c, 19.5, y - 5, 1, 1, IRN[5])
    for i in range(26):                                                                                               # the rope, over the wheel and down into the coil it came from
        t = i / 25.; X, Y = (24 + 9 * np.sin(t * 1.9), y - 10 + 12 * t ** 1.4); c.on(np.hypot(xs - X, ys - Y) < 2.1, OUT)
    for i in range(26):
        t = i / 25.; X, Y = (24 + 9 * np.sin(t * 1.9), y - 10 + 12 * t ** 1.4); c.on(np.hypot(xs - X, ys - Y) < 1.1, PRP[4] if i % 4 else PRP[1])
    H = [(8 + 3.4 * np.cos(a), y - 1 + 3.8 * np.sin(a)) for a in np.linspace(-.5, 3.6, 40)] + [(12, y - 5 + i * .3) for i in range(8)]                                                                                    # the hook, over the near side
    for q, r in ((OUT, 2.), (IRN[4], 1.)):
        for a, b in H:
            c.on(np.hypot(xs - a, ys - b) < r, q)
    c.px(7, y + 2, IRN[5]); c.px(11, y - 4, IRN[5]); return c


def boots():
    """hers, white to the ankle; one's fallen against the other. Canvas 24 x 22, foot (12, 17)"""
    w, h, F = 24, 22, 17
    c = Cv(w, h); ys, xs = grid(w, h)
    for p, o in (([(12, 5), (17, 4), (18, 10), (21, 13), (22, F), (13, F), (13, 10)], 12), ([(4, 4), (9, 3), (9, 9), (10, 12), (11, F), (2, F), (2, 12), (4, 9)], 3)):
        k = poly(w, h, p); c.on(k, OUT); j = k & ~edge(k); c.on(j, LTH[2]); c.on(j & (xs < o + 3), LTH[3]); c.on(j & (xs > o + 7), LTH[1]); c.on(j & (ys > 12), M(LTH[3], GRY[4], .55)); c.on(j & (ys > 12) & (xs > o + 6), M(LTH[2], GRY[3], .5)); c.r(p[-2][0] if o < 9 else 13, F - 1, p[-3][0] - 1 if o < 9 else 21, F - 1, LTH[0])
    c.r(5, 4, 8, 4, LTH[0]); c.r(13, 5, 16, 5, LTH[0]); [c.r(x, y, x + 1, y, STB[4]) for x, y in ((6, 7), (6, 9), (15, 8), (16, 10))]; c.px(9, 4, LTH[4]); c.px(3, 11, LTH[4]); return c


def lamp(lit=False):
    """the hut light. You can see it from the bottom of the valley; she'd forgotten there was a top. Canvas 16 x 24: it stands on the ledge, so its place is further down"""
    w, h = 16, 24
    c = Cv(w, h); ys, xs = grid(w, h); [c.px(int(round(7.5 + 4 * np.cos(a))), int(round(5 - 3.6 * np.sin(a))), IRN[1]) for a in np.linspace(0, 3.14, 24)]
    P(c, [(3, 8), (5, 4), (10, 4), (12, 8)], RED[2]); c.r(5, 6, 6, 6, RED[4]); c.r(3, 17, 12, 21, OUT); c.r(4, 18, 11, 20, RED[2]); c.r(4, 18, 11, 18, RED[4]); c.r(10, 19, 11, 20, RED[1])
    k = ell(w, h, 7.5, 12.5, 4.4, 5); c.on(k, OUT); g = ell(w, h, 7.5, 12.5, 3.4, 4); c.on(g, '#ffe6a0' if lit else '#cadfe0'); c.r(7, 12, 8, 15, '#ffb040' if lit else '#f0a848'); c.r(7, 13, 8, 14, '#fffbe2' if lit else '#ffe09a'); c.px(5, 10, WHT[4]); c.px(5, 11, WHT[4]); c.r(3, 8, 3, 17, IRN[3]); c.r(12, 8, 12, 17, IRN[2]); c.r(2, 7, 13, 8, OUT); c.r(3, 7, 12, 7, RED[3]); return c


def candle(lit=False):
    """a candle in a dish with a ring for the finger, never quite out while she's in. Canvas 20 x 22: it stands on the slab"""
    w, h = 20, 22
    c = Cv(w, h); c.on(ell(w, h, 8.5, 16, 6.6, 3), OUT); c.on(ell(w, h, 8.5, 15.8, 5.5, 2), BRS[2]); c.on(ell(w, h, 8.5, 15.4, 4, 1.2), BRS[1]); c.r(4, 15, 5, 16, BRS[3]); [c.px(x, y, OUT) for x, y in ((15, 14), (16, 13), (17, 14), (17, 15), (16, 16), (15, 16))]; c.px(16, 14, BRS[3])
    c.r(6, 8, 10, 15, OUT); c.r(7, 9, 9, 15, WHT[3]); c.r(7, 9, 7, 15, WHT[4]); c.r(9, 9, 9, 15, WHT[1]); c.px(10, 11, WHT[3]); c.px(10, 12, WHT[3])
    c.r(8, 5, 8, 7, '#f0a03c'); c.px(8, 6, '#fff0b4'); c.px(9, 6, '#f0a03c')
    if lit:
        c.r(7, 4, 9, 7, '#ffb040'); c.px(8, 2, '#ffb040'); c.px(8, 3, '#ffd070'); c.r(8, 4, 8, 7, '#fff6c8')
    return c


# ---------------------------------------------------------------- what hangs on the wall
def sampler():
    """Enoch and Tabitha, two; her mother said it was a rhyme. A house with two people before it, hand in hand, in red and blue wool. Canvas 32 x 28"""
    w, h = 32, 28
    c = Cv(w, h); bx(c, 1, 1, 30, 26, OAK, 3); c.r(4, 4, 27, 23, OUT); c.r(5, 5, 26, 22, WHT[3]); [c.px(x, y, RED[2]) for x in range(6, 26, 2) for y in (6, 21)]; [c.px(x, y, RED[2]) for y in range(6, 22, 2) for x in (6, 25)]
    stamp(c, 8, 7, ('...aa....', '..aaaa.b.', '.aaaaaab.', 'aaaaaaaa.', '.bbbbbbb.', '.bwbbdwb.', '.bwbbdwb.', '.bbbbdbb.'), {'a': RED[2], 'b': BLU[2], 'w': MUS[3], 'd': RED[1]})
    stamp(c, 8, 13, ('..........hhh.kkk', '..........sss.sss', '..........bbb.rrr', '..........bbbsrrr', '..........bbb.rrr', 'g.g..g....b.b.rrr', 'gggggggg..b.b.rrr'), {'h': OAK[1], 'k': OAK[2], 's': SND[3], 'b': BLU[1], 'r': RED[2], 'g': GRN[2]}); return c


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c); ys, xs = grid(c.w, c.h); rng = np.random.default_rng(71); X = K.px_(9.05); y = 100; r = 0
    while y < c.h - 12:                                                                                               # flags: her courses, no two of a length, every joint as wide as a knife
        n = (22, 25, 20, 24)[r % 4]; x = 12 - int(rng.integers(0, 30))
        while x < c.w - 13:
            L = int(rng.integers(30, 58)); L = c.w - 13 - x + 1 if c.w - 13 - x - L < 12 else L; b = rect(c.w, c.h, max(12, x), y, min(c.w - 13, x + L - 1), min(c.h - 13, y + n - 1)) if x + L > 12 else np.zeros((c.h, c.w), bool); q = (FLR[2], M(FLR[2], FLR[3], .35), M(FLR[2], '#6c7a82', .4), M(FLR[2], '#a8845c', .34), FLR[2])[int(rng.integers(0, 5))]
            c.on(b, q); c.on(b & (ys == y), M(q, FLR[4], .4)); c.on(b & (xs == x), M(q, FLR[4], .3)); c.on(b & (ys == y + n - 1), FLR[0]); c.on(b & (xs == x + L - 1), FLR[0]); c.on(b & (ys == y + n - 2), M(q, FLR[1], .5))
            for _ in range(4):
                a, d = x + int(rng.integers(4, L - 10)), y + int(rng.integers(3, n - 3)); c.on(rect(c.w, c.h, max(12, a), d, a + int(rng.integers(3, 9)), d) & b, M(q, FLR[1], .35))
            x += L
        y += n; r += 1
    K.wear(c, fl, [[(6, 8), (6, 5.6), (3.7, 3.4), (3.4, 1.8)], [(6, 5.6), (8, 3.2)]], '#d6cab4', .2, 12); not night and K.sun(c, fl, WIN, .24, .1)
    # her wall: squared, coursed, buff. The last upright joint before the rock leans: half an inch
    a, b = 12, X; y = 8; r = 0; c.r(a, 8, b + 12, 99, STB[0])
    for n in (13, 15, 14, 16, 13, 14, 8):
        x = a - int(rng.integers(0, 26))
        while x < b - 4:
            L = int(rng.integers(26, 46)); e = min(b - 1 + r // 2, x + L - 2); s = max(a, x); e = b - 1 + r // 2 if b - e < 14 else e; q = (STB, STB, [M(p, z, .35) for p, z in zip(STB, SND)], [M(p, z, .4) for p, z in zip(STB, GRY)])[int(rng.integers(0, 4))]
            e - s > 3 and dressed(c, s, y, e, y + n - 2, q, 0, r * 31 + x, False); x = e + 2 if e >= b - 1 else x + L
        y += n; r += 1
    c.r(a, 8, b, 12, STB[0]); c.r(a, 13, b, 14, STB[1])
    # the quarry: living rock, in ledges, half round holes where it was drilled, wet under the spring
    k = rect(c.w, c.h, X, 8, c.w - 13, 99) & (xs > X + 2 + (ys - 8) * .035 + 2 * np.sin(ys * .3)); c.on(k, SLT[1])
    for i in range(46):
        x, y = int(rng.integers(X, c.w - 20)), int(rng.integers(8, 98)); L, n = int(rng.integers(14, 38)), int(rng.integers(6, 14)); m = poly(c.w, c.h, [(x, y), (x + L, y - 3), (x + L - 3, y + n), (x + 4, y + n + 2)]) & k; q = (SLT, GRY, SLT, [M(p, z, .5) for p, z in zip(SLT, GRY)])[i % 4]; c.on(m, M(q[1], q[2], .7)); c.on(m & ~np.roll(m, 1, 0), q[3]); c.on(m & ~np.roll(m, -1, 0), q[0]); c.on(m & ~np.roll(m, -1, 1), q[1])
    c.on(k & (ys < 14), SLT[0]); c.on(k & ~np.roll(k, 2, 1), OUT)
    for x in (X + 22, X + 58, X + 82):
        c.r(x, 8, x + 3, 44, SLT[0], k); c.r(x + 1, 8, x + 2, 44, SLT[2], k); c.r(x + 2, 8, x + 2, 43, SLT[3], k)
    wx = K.px_(10.62); g = k & (np.abs(xs - wx + 2) < 5 + (ys - 40) * .1) & (ys > 40); c.on(g, M(SLT[0], SLT[1], .55)); c.on(g & (np.abs(xs - wx) < 1) & (ys % 7 < 4), '#8cc0cc'); [c.on(ell(c.w, c.h, x, y, a_, 3) & k, GRN[q]) for x, y, a_, q in ((wx - 10, 52, 6, 1), (wx - 10, 51, 4, 3), (wx + 11, 60, 7, 1), (wx + 10, 59, 5, 2), (c.w - 24, 92, 9, 1), (c.w - 26, 91, 6, 2))]
    c.r(12, 98, c.w - 13, 99, OUT); c.r(12, 100, c.w - 13, 101, FLR[0], fl); c.r(12, 95, X - 1, 97, STB[1])
    # the window: small, deep, blue inside as out; the valley at the bottom of it
    x = K.px_(WIN[0]); S = ('#131a2b', '#1c2842', '#2c3c62') if night else ('#8cc0d4', '#bfe0e2', '#f6f8ee'); c.r(x - 29, 14, x + 29, 20, OUT); dressed(c, x - 28, 15, x + 28, 19, STB, 0, 2, False)
    c.r(x - 24, 20, x + 24, 64, OUT); c.r(x - 23, 21, x + 23, 62, BLU[2]); c.r(x - 23, 21, x - 22, 62, BLU[4]); c.r(x - 23, 21, x + 23, 21, BLU[4]); c.r(x + 22, 22, x + 23, 62, BLU[1]); c.r(x - 20, 24, x + 20, 58, OUT); g = rect(c.w, c.h, x - 19, 25, x + 19, 57); c.on(g, S[1]); c.on(g & (ys < 32), S[0]); not night and (c.on(g & ell(c.w, c.h, x - 9, 32, 8, 2.4), S[2]), c.on(g & ell(c.w, c.h, x + 12, 36, 7, 2), S[2]))
    for (z, f, u, q) in ((42, 9., 2.4, ('#8ca8b0', '#1c2740')), (47, 6., 2., ('#6e9478', '#172034')), (52, 8., 1.6, ('#4e7a52', '#10182a'))):
        c.on(g & (ys > z + u * np.sin((xs - x) / f + z)), q[1] if night else q[0])
    [c.px(x + u, v, '#ffd66c' if night else '#f4e8c0') for u, v in ((-12, 54), (-7, 56), (3, 55), (5, 54), (11, 56), (-2, 50))]; night and disc(c, x + 10, 31, 3, 3, '#ece8cc', None)
    c.r(x - 1, 24, x + 1, 58, OUT); c.r(x, 24, x, 58, BLU[3]); c.r(x - 20, 40, x + 20, 42, OUT); c.r(x - 20, 41, x + 20, 41, BLU[3])
    hang(c, sampler(), 208, 17, .7); K.frame(c, DOOR, [OUT, SLT[1], SLT[2], SLT[3]])
    return c


FEET = {'hearth': (56, 126), 'hearth_n': (56, 126), 'ledge': (64, 34), 'ledge_moss': (64, 34), 'nail': (8, 75), 'nail_bob': (8, 75), 'banker': (42, 58), 'banker_slate': (42, 58), 'ledgers': (36, 64), 'trough': (44, 64), 'coal': (16, 23), 'slab': (52, 52), 'slab_two': (52, 52), 'seat': (20, 32), 'log': (14, 28), 'chair': (25, 52), 'skin': (39, 23),
        'bunks': (52, 76), 'bunks_made': (52, 76), 'split': (38, 41), 'tools': (50, 70), 'tools_less': (50, 70), 'barrow': (31, 32), 'flags': (33, 45), 'rope': (22, 34), 'boots': (12, 17), 'lamp': (7, 58), 'lamp_n': (7, 58), 'candle': (8, 48), 'candle_n': (8, 48)}
MAKE = {'hearth': hearth, 'hearth_n': lambda: hearth(True), 'ledge': ledge, 'ledge_moss': lambda: ledge(True), 'nail': nail, 'nail_bob': lambda: nail(True), 'banker': banker, 'banker_slate': lambda: banker(True), 'ledgers': ledgers, 'trough': trough, 'coal': coal, 'slab': slab, 'slab_two': lambda: slab(True), 'seat': seat, 'log': log, 'chair': chair, 'skin': skin,
        'bunks': bunks, 'bunks_made': lambda: bunks(True), 'split': split, 'tools': tools, 'tools_less': lambda: tools(True), 'barrow': barrow, 'flags': flags, 'rope': rope, 'boots': boots, 'lamp': lamp, 'lamp_n': lambda: lamp(True), 'candle': candle, 'candle_n': lambda: candle(True)}
WALLP = {'sampler': sampler}
FLAT = ('skin', 'ledge', 'ledge_moss', 'nail', 'nail_bob')
DECO = ('lamp', 'lamp_n', 'candle', 'candle_n', 'boots')
BOX = {'hearth': (-1.55, -.7, 1.55, 0), 'banker': (-1.2, -.5, 1.2, 0), 'ledgers': (-.95, -.4, .95, 0), 'trough': (-1.15, -.5, 1.15, 0), 'coal': (-.35, -.3, .35, 0), 'slab': (-1.4, -.65, 1.4, 0), 'seat': (-.42, -.4, .42, 0), 'log': (-.36, -.35, .36, 0), 'chair': (-.58, -.42, .58, 0), 'bunks': (-1.45, -.7, 1.45, 0), 'split': (-1.05, -.45, 1.05, 0),
       'tools': (-1.4, -.35, 1.4, 0), 'barrow': (-.8, -.35, .8, 0), 'flags': (-.95, -.45, .95, 0), 'rope': (-.6, -.4, .6, 0)}
PLACE = [('hearth', 1.75, .9), ('ledge', 5.35, -.55), ('nail', 8.2, -.45), ('lamp', 3.62, .03), ('coal', 4.0, .97), ('banker', 5.65, 1.15), ('ledgers', 8.2, .75), ('trough', 10.62, .95), ('skin', 2.35, 1.95), ('chair', 1.2, 3.15), ('bunks', 10.2, 3.35), ('slab', 5.1, 4.55), ('candle', 6.05, 4.58), ('seat', 3.0, 4.6), ('log', 7.25, 4.6), ('split', 10.1, 5.7),
         ('tools', 1.75, 7.7), ('barrow', 4.2, 6.7), ('flags', 8.35, 7.7), ('rope', 10.85, 7.7), ('boots', 7.0, 7.8)]
KEY, PIC, PRE, HER = 'home_thorne', 'room_thorne', 'tq_', (5.9, 6.6)
SPOTS = {'Maud': (3.3, 2.6), 'the stove': (2.35, 1.5), 'Gerald': (6.9, 1.8), 'the bench': (5.6, 1.7), 'the ledgers': (8.1, 1.3), 'the spring': (10.6, 1.6), 'the bunks': (8.4, 3.0), 'the slab': (5.1, 5.1), 'the fleece seat': (3.0, 5.05), 'her chair': (1.3, 3.65), 'the split stone': (8.6, 5.6), 'the tools': (1.9, 6.7), 'the rope': (9.75, 6.8)}
GLOW = [(1.75, .9, 22, 175, (255, 150, 76), .84), (3.62, 0, 44, 140, (255, 206, 134), .78), (6.05, 4.55, 40, 150, (255, 200, 126), .74), (8.4, 4.4, 0, 310, (220, 186, 150), .4)]
_D = "typeof cp3S==='function'&&!!cp3S().done."
EXTRA = ("home:{maud:[3.3,2.6]},seat:{tq_chair:{f:'S',lift:2},tq_seat:{f:'S',lift:2}},\n  when:[['tq_bunks','tq_bunks_made',()=>%sch7_hut],['tq_slab','tq_slab_two',()=>%sch7_hut],['tq_tools','tq_tools_less',()=>%sch7_lookout],['tq_nail','tq_nail_bob',()=>%sch7_gift_bob],"
         "\n   ['tq_banker','tq_banker_slate',()=>typeof cp3Ch==='function'&&cp3Ch()===11],['tq_ledge','tq_ledge_moss',()=>typeof cp3Ch==='function'&&cp3Ch()>=14]]" % ((_D,) * 4))
