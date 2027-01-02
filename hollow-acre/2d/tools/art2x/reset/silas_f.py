"""silas_f.py: Silas Crane's house, the sexton's, thick stone under the churchyard wall. He is a cheerful man and it's a cheerful room: a fire, a good chair, more flowers than he can carry up
the hill. He built the cupboard out of the wrong size. The table is a stone that came back with the name spelled wrong. Nobody who eats here minds for long.

13 paces by 8. roomkit_f.py gives the beam and the side walls; every piece is drawn here by itself. Light from the upper left; by night the fire, a candle on the table, one lamp he has got bright.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture
from carp_f import P, grain, stamp                                                                   # an outlined shape in one colour, strokes along the wood, small things dot by dot: lines too

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLG = ['#4c4038', '#77675a', '#93816f', '#ab9883', '#c6b49c']                                   # the floor: flags of brown sandstone
FLOORC = '#93816f'
LIM = ['#8b8372', '#b8af9a', '#d8d0ba', '#ebe5d2', '#faf7ea']                                   # limewash over stone
STN = ['#54514c', '#7c776d', '#a09a8c', '#c0b9a8']                                              # where it has come off
SLA = ['#2c323a', '#4a525c', '#687280', '#8b95a0', '#b4bcc2', '#d8dcdc']                        # slate
OAK = ['#2c1c16', '#55382a', '#7e563a', '#a57850', '#c89c6c', '#e6c494']
ELM = ['#3c2820', '#6b4a34', '#977050', '#bd9468', '#dab688', '#f0d8ac']                        # coffin boards
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']
STL = ['#3a424c', '#66727c', '#94a1a7', '#bcc8c9', '#e0e8e4', '#fafcf4']
RED = ['#4c1a1c', '#842c28', '#b84436', '#d86c4c', '#f0a07c']
MOS = ['#28301f', '#46523a', '#667550', '#8a9a68', '#b4c08c']                                   # corduroy
BLK = ['#141318', '#25242c', '#383742', '#53525e', '#7a7a86']                                   # his good coat
WOL = ['#a49a86', '#cbc2ac', '#e6dfca', '#f6f1e2', '#ffffff']
ORG = ['#7a3a18', '#b8601f', '#e08c34', '#f6b858', '#fde09a']
PUR = ['#3e2648', '#664074', '#9468a2', '#c096c8', '#e2c8e4']
LEF = ['#22382a', '#3c5c3c', '#5e8450', '#8eac6c', '#bcd092']
NAV = ['#1f2c44', '#35496a', '#567094', '#86a0b8']
PAP = ['#a08c68', '#cdb98e', '#e8dab4', '#f8f0d6', '#fffcee']
WP, DP, DOOR, WIN = 13, 8, 6.5, (5.7,)


# ---------------------------------------------------------------- along the back
def hearth(lit=False):
    """the fire: a breast of rough stone, limewashed so often that it has gone round, an oak beam across it, a pot on its chain, the iron door of the bread oven. On the beam the jar of humbugs
    and the candles he gives to widows. Canvas 124 x 140, foot (62, 132)"""
    w, h, F = 124, 140, 132
    c = Cv(w, h); ys, xs = grid(w, h)
    k = poly(w, h, [(34, 2), (90, 2), (94, 36), (104, 48), (118, 60), (119, F), (5, F), (6, 60), (20, 48), (30, 36)]); c.on(k, OUT); j = k & ~edge(k)
    c.on(j, LIM[2]); c.on(j & (xs < 40 - ys * .28 + (ys > 58) * 2), LIM[3]); c.on(j & (xs > 88 + np.clip(ys - 20, 0, 60) * .36), LIM[1])
    for (x, y, a, b) in ((44, 12, 12, 6), (62, 10, 14, 7), (52, 22, 15, 6), (72, 24, 12, 7), (40, 32, 13, 6), (60, 34, 17, 6), (82, 38, 9, 5), (12, 70, 10, 7), (9, 84, 12, 8), (13, 100, 11, 7), (9, 114, 13, 8), (104, 70, 11, 8), (102, 112, 13, 8)):       # the stones under it
        m = ell(w, h, x + a / 2., y + b / 2., a / 2. + .5, b / 2. + .5) & j; c.on(m & ~edge(m) & (ys < y + 2), LIM[4]); c.on(edge(m) & ((ys > y + b / 2.) | (xs > x + a * .8)), LIM[1])
    for (x, y, a, b) in ((74, 13, 11, 6), (107, 84, 9, 6)):                                                       # and two where it has come off
        m = ell(w, h, x + a / 2., y + b / 2., a / 2. + 1, b / 2. + 1) & j; c.on(m, STN[1]); c.on(m & ~edge(m), STN[2]); c.on(m & ~edge(m) & (ys < y + 2), STN[3])
    a0 = (np.abs(xs - 55) < 32) & (ys > 78 + np.round(((xs - 55) / 32.) ** 2 * 10)) & (ys < F - 6)                                                                                       # the opening, an easy arch
    c.on(K.C.Y.edge(a0 | (np.roll(a0, 1, 0))) | (np.roll(a0, -4, 0) & ~a0), STN[2]); g = a0; c.on(g, OUT); i = g & ~edge(g); c.on(i, '#241a1a'); c.on(i & (ys < 112) & (((ys // 6) * 5 + xs) % 12 < 10) & (ys % 6 < 4), '#38282a')
    ring = (np.abs(xs - 55) < 41) & (ys > 68 + np.round(((xs - 55) / 41.) ** 2 * 13)) & (ys < 98) & ~a0; c.on(ring, STN[0]); s = ring & ~edge(ring); an = np.arctan2(118. - ys, (xs - 55) * 1.15); t = np.floor(an / np.pi * 11).astype(int); cut = (t != np.roll(t, 1, 1)) | (t != np.roll(t, 1, 0))     # the arch, eleven stones cut to it
    for i in range(11):
        c.on(s & (t == i), (LIM[2], LIM[3], M(LIM[2], STN[3], .5))[(i * 5) % 3])
    c.on(s & ~np.roll(s, 1, 0), LIM[4]); c.on(s & (ys > 90) & (xs > 90), LIM[1]); c.on(s & cut, STN[1])
    c.r(16, F - 7, 94, F, OUT); c.r(17, F - 6, 93, F - 1, STN[2]); c.r(17, F - 6, 93, F - 5, STN[3]); c.r(17, F - 1, 93, F - 1, STN[0])
    for x in (38, 66):
        c.r(x, F - 6, x, F - 1, STN[0])
    c.r(55, 80, 55, 92, IRN[4]); c.r(56, 80, 56, 92, OUT)
    for y in range(81, 92, 2):
        c.px(55, y, IRN[2])
    k = ell(w, h, 55, 102, 13.4, 9.6) & (ys > 95); c.on(k | rect(w, h, 40, 93, 70, 97), OUT); j2 = k & ~edge(k); c.on(j2, IRN[2]); c.on(j2 & (xs < 50), IRN[3]); c.on(j2 & (xs > 63), IRN[1]); c.r(41, 94, 69, 96, IRN[3]); c.r(41, 94, 60, 94, IRN[5]); c.on((np.hypot((xs - 55) / 13., (ys - 94) / 9.) < 1.05) & (np.hypot((xs - 55) / 13., (ys - 94) / 9.) > .92) & (ys < 93), IRN[4])     # the pot
    for (x, y, X) in ((38, 118, 70), (44, 112, 74)):                                                              # two logs, one across the other, their sawn ends to you
        c.r(x, y - 3, X, y + 4, OUT); c.r(x, y - 2, X - 1, y + 3, OAK[2]); c.r(x, y - 2, X - 1, y - 2, OAK[4]); c.r(x, y + 2, X - 1, y + 3, OAK[1]); c.r(x + 10, y, x + 17, y, OAK[1]); c.r(x + 20, y - 1, x + 26, y - 1, OAK[3]); disc(c, x, y, 3, 3.4, ELM[4]); c.on(ell(w, h, x, y, 1.6, 1.9), ELM[3]); c.px(x, y, ELM[1])
    if lit:
        for (x, t, n) in ((40, 109, 5), (46, 104, 6), (53, 110, 5), (60, 103, 6), (67, 107, 5), (72, 112, 4)):
            m = (np.abs(xs - x) < n * np.clip((ys - t) / 12., 0, 1) ** .8) & (ys >= t) & (ys < 121); c.on(m, '#e8622a'); m = (np.abs(xs - x) < (n - 1.6) * np.clip((ys - t - 3) / 10., 0, 1) ** .8) & (ys >= t + 3) & (ys < 121); c.on(m, '#ffa53c'); m = (np.abs(xs - x) < (n - 3) * np.clip((ys - t - 7) / 8., 0, 1)) & (ys >= t + 7) & (ys < 121); c.on(m, '#ffe694')
        c.r(37, 121, 76, 123, '#b8401c'); c.r(41, 121, 70, 121, '#ffc05a'); c.on(edge(k) & (ys > 104), '#c4532a')
    else:
        c.r(36, 122, 77, 124, '#8a8078'); c.r(40, 121, 72, 122, '#aaa298'); c.r(50, 122, 55, 123, '#5c544e')
    c.r(96, 86, 113, 106, OUT); c.r(97, 87, 112, 105, IRN[2]); c.r(97, 87, 112, 87, IRN[4]); c.r(97, 87, 97, 105, IRN[3]); c.r(100, 90, 109, 102, IRN[1]); c.r(101, 91, 109, 102, IRN[2]); c.r(104, 95, 111, 97, OUT); c.r(105, 96, 110, 96, BRS[3]); c.r(96, 89, 98, 91, IRN[4]); c.r(96, 101, 98, 103, IRN[4])                               # the bread oven
    c.r(3, 58, 120, 68, OUT); c.r(4, 59, 119, 67, OAK[2]); c.r(4, 59, 119, 60, OAK[4]); c.r(4, 66, 119, 67, OAK[1]); grain(c, rect(w, h, 8, 61, 116, 65), OAK[1], 14, 7, (6, 18)); grain(c, rect(w, h, 8, 61, 116, 65), OAK[3], 8, 9, (6, 14))                                   # the beam
    J = 4; c.r(24 + J, 38, 41 + J, 58, OUT); c.r(25 + J, 41, 40 + J, 57, '#b8ccc8'); c.r(25 + J, 41, 26 + J, 57, '#eef8f2')                                                                                                 # humbugs, striped
    for r, y in enumerate((54, 50, 46)):                                                                          # brown, with one white stripe
        for x in range(27 + J + r % 2 * 2, 38 + J, 5):
            c.r(x, y, x + 3, y + 2, '#6e3620'); c.r(x, y, x + 2, y, '#a8623a'); c.r(x + 1, y, x + 1, y + 2, '#fbf6ea'); c.px(x + 2, y + 2, '#fbf6ea')
    c.r(25 + J, 41, 25 + J, 57, '#eef8f2'); c.r(23 + J, 36, 42 + J, 41, OUT); c.r(24 + J, 37, 41 + J, 40, BRS[2]); c.r(24 + J, 37, 41 + J, 37, BRS[3]); c.r(31 + J, 33, 34 + J, 36, OUT); c.r(32 + J, 34, 33 + J, 35, BRS[3])
    for i, (x, t) in enumerate(((52, 40), (59, 36), (66, 42))):                                                      # three candles, tied together with black thread, and two in brass
        c.r(x - 2, t, x + 2, 58, OUT); c.r(x - 1, t + 1, x + 1, 57, WOL[3]); c.r(x + 1, t + 1, x + 1, 57, WOL[1]); c.px(x, t - 1, OUT); c.r(x - 1, 50, x + 1, 51, BLK[1])
    for x in (86, 102):
        t = 42 if x == 86 else 46; c.r(x - 5, 55, x + 5, 58, OUT); c.r(x - 4, 56, x + 4, 57, BRS[2]); c.r(x - 4, 56, x + 2, 56, BRS[3]); c.r(x - 2, 50, x + 2, 55, OUT); c.r(x - 1, 50, x + 1, 55, BRS[2]); c.r(x - 1, 50, x - 1, 55, BRS[3]); c.r(x - 2, t, x + 2, 50, OUT); c.r(x - 1, t + 1, x + 1, 50, WOL[3]); c.r(x + 1, t + 1, x + 1, 50, WOL[1])
        if lit and x == 86:
            c.r(x - 1, t - 6, x + 1, t, '#ffb04a'); c.r(x, t - 5, x, t - 1, '#fff2b8'); c.px(x, t - 7, '#ffb04a')
        else:
            c.px(x, t - 1, IRN[0])
    return c


def cup():
    """the good cupboard: a coffin he was given back, too short by a hand, stood on its foot and shelved. Plates, cups, jam, a brown loaf. Canvas 66 x 124, foot (33, 116)"""
    w, h, F = 66, 124, 116
    c = Cv(w, h); ys, xs = grid(w, h)
    sil = lambda d: poly(w, h, [(18 + d, 4 + d), (47 - d, 4 + d), (61 - d * 1.1, 34), (49 - d, F - d), (16 + d, F - d), (4 + d * 1.1, 34)])
    k = sil(0); c.on(k, OUT); j = k & ~edge(k); c.on(j, ELM[3]); c.on(j & (xs < 17), ELM[4]); c.on(j & (xs > 48), ELM[2]); c.on(j & (ys < 8), ELM[5])
    i = sil(6); c.on(i, OUT); g = i & ~edge(i); c.on(g, '#33231f'); c.on(g & (xs < 14), '#241815'); c.on(g & (ys < 14), '#241815')
    for y in (33, 54, 74, 93):                                                                                 # shelves
        e = np.nonzero(g[y])[0]; a, b = int(e.min()), int(e.max()); c.r(a, y - 1, b, y + 2, OUT); c.r(a, y, b, y + 1, ELM[3]); c.r(a, y, b, y, ELM[5])
    for x in (24, 32, 40):                                                                                    # plates on edge, blue rims
        c.on(ell(w, h, x, 25, 5.2, 7.2) & (ys < 33), OUT); c.on(ell(w, h, x, 25, 4.1, 6.1) & (ys < 33), NAV[2]); c.on(ell(w, h, x, 25, 3.1, 5.1) & (ys < 33), WOL[3]); c.on(ell(w, h, x + .5, 25.5, 1.6, 3), WOL[1])
    for n, (x, q) in enumerate(((13, RED), (23, NAV), (33, ORG), (43, LEF))):                                         # cups on hooks, and what stands under them
        c.px(x + 3, 37, BRS[3]); c.r(x, 38, x + 7, 45, OUT); c.r(x + 1, 39, x + 6, 44, q[2]); c.r(x + 1, 39, x + 2, 44, q[3]); c.r(x + 7, 40, x + 9, 43, OUT); c.r(x + 8, 41, x + 8, 42, q[2]); c.r(x + 1, 41, x + 6, 41, WOL[2])
    c.r(14, 50, 24, 53, OUT); c.r(15, 51, 23, 52, WOL[2]); c.r(30, 48, 44, 53, OUT); c.r(31, 49, 43, 52, WOL[3]); c.r(31, 51, 43, 51, NAV[2])
    for n, (x, q) in enumerate(((14, '#7a2438'), (22, '#c47a24'), (30, '#5c2a4a'), (38, '#a83a2c'))):                     # jam
        c.r(x, 60, x + 7, 73, OUT); c.r(x + 1, 63, x + 6, 72, q); c.r(x + 1, 63, x + 1, 72, M(q, '#ffffff', .45)); c.r(x + 1, 61, x + 6, 63, RED[2] if n % 2 else WOL[3]); c.px(x + 2, 62, WOL[3] if n % 2 else RED[2]); c.px(x + 5, 62, WOL[3] if n % 2 else RED[2]); c.r(x + 2, 67, x + 5, 70, PAP[3])
    c.on(ell(w, h, 26, 87, 9.4, 6.6) & (ys < 93), OUT); m = ell(w, h, 26, 87, 8.2, 5.4) & (ys < 93); c.on(m, '#a8682e'); c.on(m & (ys < 86), '#cf9248'); c.on(m & ((xs + ys * 2) % 8 == 0) & (ys < 89), '#f0c880'); c.r(40, 79, 48, 92, OUT); c.r(41, 82, 47, 91, '#8a5a3a'); c.r(41, 82, 42, 91, '#b8835a'); c.r(41, 80, 47, 81, ELM[4])      # the loaf, a crock
    c.r(18, 99, 30, 109, OUT); c.r(19, 100, 29, 108, IRN[3]); c.r(19, 100, 20, 108, IRN[5]); c.r(18, 102, 30, 102, OUT); c.r(33, 101, 45, 109, OUT); c.r(34, 102, 44, 108, ELM[4]); c.r(34, 102, 44, 102, ELM[5]); c.r(36, 105, 42, 105, RED[2])                                    # a pan, the biscuit tin
    for (x, y) in ((6, 46), (57, 46), (12, 86), (51, 86)):                                                              # its handles are still on it
        c.r(x - 1, y, x + 2, y + 9, OUT); c.r(x, y + 1, x + 1, y + 8, BRS[2]); c.r(x, y + 1, x, y + 8, BRS[3])
    c.r(13, F - 4, 52, F, OUT); c.r(14, F - 3, 51, F - 1, ELM[2]); c.r(14, F - 3, 51, F - 3, ELM[4])
    return c


def spades():
    """five of them, stood in a trough of oiled sand, all bright: the long one for the depth, the square one, the fork, the pick, and a short one that was his father's, worn to half its blade. Canvas 96 x 112, foot (48, 104)"""
    w, h, F = 96, 112, 104
    c = Cv(w, h); ys, xs = grid(w, h)
    for y in (30, 62):                                                                                         # two rails to lean on
        c.r(5, y, 90, y + 5, OUT); c.r(6, y + 1, 89, y + 4, OAK[2]); c.r(6, y + 1, 89, y + 1, OAK[4]); c.r(6, y + 4, 89, y + 4, OAK[1])
    for x in (5, 86):
        c.r(x, 24, x + 5, F - 8, OUT); c.r(x + 1, 25, x + 4, F - 9, OAK[2]); c.r(x + 1, 25, x + 1, F - 9, OAK[4])
    def haft(x, a, b, q=ELM):
        c.r(x - 2, a, x + 2, b, OUT); c.r(x - 1, a, x + 1, b, q[3]); c.r(x - 1, a, x - 1, b, q[5]); c.r(x + 1, a, x + 1, b, q[2])
    haft(18, 10, 64); c.r(11, 5, 25, 10, OUT); c.r(12, 6, 24, 9, ELM[3]); c.r(12, 6, 24, 6, ELM[5]); c.r(16, 56, 20, 68, OUT); c.r(17, 56, 19, 67, STL[2]); c.r(17, 56, 17, 67, STL[4])                                     # the long one: a T, a narrow blade
    k = poly(w, h, [(12, 66), (24, 66), (23, F - 5), (13, F - 5)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, STL[2]); c.on(j & (xs < 15), STL[4]); c.on(j & (xs > 20), STL[1]); c.r(14, 68, 14, 80, STL[5]); c.r(18, 70, 18, 88, STL[3])
    def dee(x, t):                                                                                              # a D to hold it by
        stamp(c, x - 6, t, ('..OOOOOOOOO..', '.OaaaaaaabbO.', '.ObccccccbbO.', '.ObOOOOOObO..', '.ObO...ObO..', '..ObO.ObO...', '..ObbObbO...', '...ObbbO....'), {'O': OUT, 'a': ELM[5], 'b': ELM[3], 'c': ELM[2]})
    haft(37, 16, 62); dee(37, 9); k = poly(w, h, [(28, 62), (46, 62), (46, 90), (43, F - 6), (31, F - 6), (28, 90)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, STL[2]); c.on(j & (xs < 32), STL[4]); c.on(j & (xs > 42), STL[1]); c.on(j & (np.abs(xs * 2 + ys - 162) < 3), STL[5]); c.r(35, 54, 39, 72, OUT); c.r(36, 54, 38, 71, STL[1]); c.r(36, 54, 36, 71, STL[3])    # the square one
    haft(56, 13, 66, OAK); dee(56, 6); c.r(54, 62, 58, 70, OUT); c.r(55, 62, 57, 69, STL[1]); c.r(49, 69, 64, 73, OUT); c.r(50, 70, 63, 72, STL[2]); c.r(50, 70, 63, 70, STL[4])                                      # the fork
    for x in (49, 54, 58, 63):
        c.r(x - 1, 72, x + 1, F - 6, OUT); c.r(x, 72, x, F - 7, STL[3])
    haft(73, 14, F - 8, OAK); k = poly(w, h, [(61, 21), (66, 14), (73, 11), (80, 13), (87, 21), (80, 18), (76, 17), (70, 17), (66, 19)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, STL[1]); c.on(j & (ys < 15), STL[4]); c.r(71, 10, 75, 19, OUT); c.r(72, 11, 74, 18, IRN[3]); c.r(72, 11, 72, 18, IRN[5])               # the pick
    haft(83, 44, 78, OAK); c.r(78, 40, 88, 44, OUT); c.r(79, 41, 87, 43, OAK[4]); c.r(79, 41, 87, 41, OAK[5]); k = poly(w, h, [(78, 77), (88, 77), (89, 86), (85, 92), (81, 91), (77, 86)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, STL[2]); c.on(j & (xs < 81), STL[4]); c.r(82, 71, 84, 80, STL[1])                                 # his father's
    c.r(3, F - 13, 92, F, OUT); c.r(4, F - 12, 91, F - 8, '#c2a878'); c.r(4, F - 12, 91, F - 12, '#8d7650')
    for x in range(6, 90, 5):
        c.px(x + (x // 5) % 3, F - 10, '#e0cc9c'); c.px(x, F - 9, '#9a8258')
    for (a, b) in ((11, 25), (29, 45), (48, 64), (71, 76), (80, 86)):                                               # the sand stands up a little round each
        c.r(a, F - 13, b, F - 13, OUT); c.r(a, F - 12, b, F - 12, '#8d7650'); c.r(a + 1, F - 11, b - 1, F - 11, '#e0cc9c')
    c.r(3, F - 8, 92, F, OUT); c.r(4, F - 7, 91, F - 1, OAK[3]); c.r(4, F - 7, 91, F - 7, OAK[5]); c.r(4, F - 1, 91, F - 1, OAK[1]); grain(c, rect(w, h, 6, F - 5, 89, F - 2), OAK[2], 10, 5)
    return c


def pew():
    """a short pew from the old chapel, with a red cushion and the hymn book ledge still behind it: he sits here to do his boots. Canvas 92 x 62, foot (46, 54)"""
    w, h, F = 92, 62, 54
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(8, 8, 83, 32, OUT); c.r(9, 9, 82, 31, OAK[2]); c.r(9, 9, 82, 9, OAK[4])
    for x in range(12, 80, 14):                                                                                 # panels in its back
        c.r(x, 13, x + 11, 28, OAK[1]); c.r(x + 1, 14, x + 11, 28, OAK[3]); c.r(x + 1, 28, x + 11, 28, OAK[4]); c.r(x + 3, 16, x + 9, 26, OAK[2])
    c.r(6, 5, 85, 9, OUT); c.r(7, 6, 84, 8, OAK[3]); c.r(7, 6, 84, 6, OAK[5])
    c.r(8, 32, 83, 42, OUT); c.r(9, 31, 82, 32, OAK[1]); c.r(9, 33, 82, 36, OAK[3]); c.r(9, 38, 82, 41, OAK[1]); c.r(9, 37, 82, 38, OAK[4]); c.r(13, 42, 78, F - 6, OUT); c.r(14, 42, 77, F - 7, OAK[2]); c.r(14, 42, 77, 43, OAK[1]); c.r(14, F - 7, 77, F - 7, OAK[1])
    for x in (29, 45, 61):                                                                                      # the boards under the seat
        c.r(x, 42, x, F - 7, OAK[1]); c.r(x + 1, 44, x + 1, F - 8, OAK[4])
    k = poly(w, h, [(12, 31), (15, 28), (57, 28), (60, 31), (60, 36), (57, 38), (14, 38), (12, 36)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (ys < 31), RED[3]); c.on(j & (ys > 35), RED[1])                                                                                     # the cushion, buttoned
    for x in (24, 36, 48):
        c.px(x, 32, RED[0]); c.px(x + 1, 32, RED[4])
    P(c, [(65, 27), (77, 26), (79, 34), (66, 35)], '#2c3a2e'); c.r(67, 28, 76, 28, '#4c6450'); c.r(67, 34, 78, 34, PAP[3]); c.r(71, 29, 72, 32, BRS[3]); c.r(70, 30, 73, 30, BRS[3])                      # a hymn book
    for (x, s) in ((3, 0), (80, 1)):                                                                              # the ends, cut to a shoulder, a clover through each
        k = poly(w, h, [(x, 12), (x + 2, 6), (x + 5, 3), (x + 8, 8), (x + 8, 24), (x + 9, 32), (x + 9, F), (x - 1, F), (x - 1, 30), (x, 24)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & (xs <= x + 1), OAK[5]); c.on(j & (xs > x + 6), OAK[2])
        stamp(c, x + 2, 14, ('..a..', '.aaa.', 'aabaa', '.a.a.', '..a..'), {'a': OAK[0], 'b': OAK[3]}); c.r(x - 1, F - 4, x + 9, F, OUT); c.r(x, F - 3, x + 8, F - 1, OAK[2]); c.r(x, F - 3, x + 8, F - 3, OAK[4])
    return c


# ---------------------------------------------------------------- the floor
def bed():
    """an iron bed with brass on it and his mother's patchwork; a nightcap on the knob. The blanket's too short for him: it's a sexton's joke that he has measured everybody but himself. Canvas 78 x 116, foot (39, 108)"""
    w, h, F = 78, 116, 108
    c = Cv(w, h); ys, xs = grid(w, h)
    def rails(y0, y1, n, q):                                                                                     # an end of bent iron
        for x in (7, 67):
            c.r(x, y0 + 4, x + 3, y1, OUT); c.r(x + 1, y0 + 4, x + 2, y1 - 1, q[2]); c.r(x + 1, y0 + 4, x + 1, y1 - 1, q[4]); disc(c, x + 1.5, y0 + 2, 2.8, 2.8, BRS[2]); c.px(x + 1, y0 + 1, BRS[3])
        for t in range(57):
            x, y = 10 + t, y0 + 6 - int(round(5 * np.sin(np.pi * t / 56.))); c.r(x, y - 1, x, y + 2, OUT); c.r(x, y, x, y + 1, q[3]); c.px(x, y, q[4])
        for x in range(17, 64, 8):
            y = y0 + 8 - int(round(5 * np.sin(np.pi * (x - 10) / 56.))); c.r(x - 1, y, x + 1, y1 - n, OUT); c.r(x, y, x, y1 - n, q[3])
    rails(10, 60, 24, IRN)
    c.r(9, 34, 69, F - 14, OUT); c.r(10, 35, 68, F - 15, WOL[2]); c.r(10, 35, 68, 36, WOL[4]); c.r(66, 37, 68, F - 15, WOL[0])
    for (a, b, y) in ((12, 38, 0), (40, 66, 1)):                                                                 # two pillows; he uses both
        k = poly(w, h, [(a, 34 + y), (a + 2, 29 + y), (b - 2, 29 + y), (b, 34 + y), (b - 1, 43 + y), (a + 1, 43 + y)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WOL[3]); c.on(j & (ys < 32), WOL[4]); c.on(j & (ys > 40), WOL[1]); c.on(ell(w, h, (a + b) / 2., 36 + y, 7, 2.6), WOL[2])
        for x in range(a + 4, b - 2, 5):
            c.r(x, 31 + y, x, 41 + y, RED[3])
    c.r(8, 47, 70, F - 14, OUT); T = [RED[2], WOL[2], NAV[2], ORG[2], LEF[2], WOL[1], PUR[1], NAV[1], ORG[3], RED[1]]
    for r, y in enumerate(range(48, F - 15, 9)):                                                                  # the patchwork
        for i, x in enumerate(range(9, 70, 9)):
            e, f = min(69, x + 8), min(F - 15, y + 8); q = T[(r * 5 + i * 3 + r * r) % len(T)]; c.r(x, y, e, f, q); c.r(x, y, e, y, M(q, '#ffffff', .36)); c.r(x, f, e, f, M(q, '#201418', .36)); c.r(e, y, e, f, M(q, '#201418', .36)); z = (r + i * 2) % 4; p = M(q, '#ffffff', .36) if (r + i) % 3 else M(q, '#201418', .36)
            if z == 0:
                for d in (2, 5):
                    c.px(x + d, y + 2, p); c.px(x + d + 1, y + 5, p)
            elif z == 1:
                for d in range(1, 8, 3):
                    c.r(min(e, x + d), y + 1, min(e, x + d), f - 1, p)
            elif z == 2:
                for d in range(2, 7):
                    x + d < e and c.px(x + d, y + d, p); x + 8 - d < e and c.px(x + 8 - d, y + d, p)
    for x in range(9, 70):                                                                                      # it falls over the foot of the mattress, darker
        for y in range(F - 27, F - 14):
            c.px(x, y, M('#%02x%02x%02x' % tuple(int(v) for v in c.a[y, x, :3]), '#241820', .24))
    c.r(9, F - 27, 69, F - 27, OUT); c.r(12, F - 14, 66, F - 10, '#2a2024')
    c.r(10, 46, 68, 50, OUT); c.r(11, 47, 67, 49, WOL[3]); c.r(11, 47, 67, 47, WOL[4])                                 # the sheet, turned down
    rails(F - 40, F, 12, IRN); c.r(8, F - 13, 69, F - 10, OUT); c.r(9, F - 12, 68, F - 11, IRN[3]); c.r(9, F - 12, 68, F - 12, IRN[4])
    k = poly(w, h, [(62, F - 38), (73, F - 38), (73, F - 44), (70, F - 50), (65, F - 50), (61, F - 44)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WOL[3]); c.on(j & (xs > 69), WOL[1]); c.on(j & (ys % 4 < 2), NAV[2]); c.on(j & (ys % 4 < 2) & (xs < 66), NAV[3]); bar(c, (70, F - 48), (74, F - 40), 1, NAV[2]); disc(c, 74, F - 37, 1.2, 1.4, WOL[3])     # the nightcap
    return c


def table(lit=False):
    """his table is a headstone of slate, round at one end, on two stumps: the name came out wrong and nobody would have it. A pot in a knitted cosy, a sandwich the size of a prayer book, a candle. Canvas 126 x 78, foot (62, 70)"""
    w, h, F = 126, 78, 70
    c = Cv(w, h); ys, xs = grid(w, h)
    for (x, r) in ((28, 11), (95, 12)):                                                                           # two stumps, bark on
        k = (np.abs(xs - x) < r + np.clip((ys - F + 8) / 3., 0, 3)) & (ys >= 44) & (ys <= F); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[2]); c.on(j & (xs < x - 5), OAK[3]); c.on(j & (xs > x + 5), OAK[1])
        for i in range(-9, 11, 4):
            for y in range(47, F - 2, 7):
                c.r(x + i, y + (i % 3), x + i, y + 3 + (i % 3), OAK[0]); c.px(x + i - 1, y + (i % 3), OAK[4])
    top = ((xs >= 22) & (xs <= 121) & (ys >= 20) & (ys <= 42) & (xs - ys < 99) & (xs + ys < 161)) | (np.hypot((xs - 24) / 20., (ys - 31) / 11.4) <= 1); front = np.roll(top, 6, 0) | np.roll(top, 3, 0)                                                                                     # the stone, thick as a hand
    c.on((front | top) & (ys < 49), OUT); f = front & ~edge(front | top) & (ys < 48); c.on(f, SLA[2]); c.on(f & (ys > 45), SLA[1]); j = top & ~edge(top); c.on(j, SLA[3]); c.on(j & (ys < 22), SLA[4]); c.on(edge(top) & (ys > 30), SLA[5]); c.on(edge(top) & (ys <= 30), OUT); c.on(edge(front | top), OUT)
    rng = np.random.default_rng(3)
    for _ in range(16):
        x, y = int(rng.integers(12, 104)), int(rng.integers(24, 40)); j[y, x:x + 7].all() and c.r(x, y, x + int(rng.integers(2, 7)), y, SLA[4 if rng.random() < .5 else 2])
    stamp(c, 11, 26, ('.....aaa...', '...aab.aa..', '..a.a.a..a.', '.a..a.a...a', '....a......', '...aaa.....'), {'a': SLA[1], 'b': SLA[2]})                                                                          # a willow, cut well
    for i, (a, b) in enumerate(((27, 50), (28, 45), (30, 49), (27, 41))):                                              # the lines he won't read out
        for x in range(a, b, 3):
            c.r(x, 24 + i * 4, x + 1, 25 + i * 4, SLA[1])
    c.r(26, 28, 47, 28, SLA[5])
    P(c, [(61, 32), (84, 30), (89, 40), (64, 42)], WOL[3])                                                          # a checked cloth
    q = poly(w, h, [(61, 32), (84, 30), (89, 40), (64, 42)]); q &= ~edge(q); c.on(q & (((xs + ys // 3) // 3) % 2 == 0), RED[3]); c.on(q & ((ys // 3) % 2 == 0) & (((xs + ys // 3) // 3) % 2 == 0), RED[2]); c.on(q & ((ys // 3) % 2 == 0) & (((xs + ys // 3) // 3) % 2 == 1), RED[4])
    c.on(ell(w, h, 75, 35, 9.4, 4), OUT); c.on(ell(w, h, 75, 34.6, 8.2, 3), WOL[4]); k = poly(w, h, [(66, 34), (69, 24), (82, 23), (84, 33), (75, 36)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#d8a258'); c.on(j & (ys < 27), '#f2cf8c'); c.on(j & (ys > 27) & (ys < 30), '#c4564a'); c.on(j & (ys == 30), LEF[3]); c.on(j & (ys == 31), WOL[4])      # the sandwich
    k = ell(w, h, 101, 28, 9.6, 9); c.on(k, OUT); j = k & ~edge(k); c.on(j, ORG[2])                                          # the pot under its cosy
    for y in range(20, 38):
        c.on(j & (ys == y) & ((y // 3) % 2 == 0), PUR[1]); c.on(j & (ys == y) & ((y // 3) % 2 == 0) & (xs < 98), PUR[2])
    c.on(j & (xs < 97) & ((ys // 3) % 2 == 1), ORG[3]); c.on(j & (xs > 106) & ((ys // 3) % 2 == 1), ORG[1]); c.on(j & (xs % 3 == 0) & (ys % 2 == 0), M(ORG[1], PUR[0], .4)); disc(c, 101, 17, 2.8, 2.6, WOL[3]); P(c, [(90, 31), (85, 25), (87, 23), (93, 27)], NAV[2]); c.on((np.hypot(xs - 111, ys - 28) < 4.8) & (np.hypot(xs - 111, ys - 28) > 2.2) & (xs > 109), NAV[2])
    c.on((np.hypot(xs - 111, ys - 28) < 5.6) & (np.hypot(xs - 111, ys - 28) >= 4.6) & (xs > 109), OUT)
    c.r(92, 36, 100, 44, OUT); c.r(93, 37, 99, 43, WOL[3]); c.r(93, 37, 94, 43, WOL[4]); c.r(93, 40, 99, 40, NAV[2]); c.r(94, 37, 98, 37, '#6a3e26'); c.r(100, 38, 102, 42, OUT); c.r(100, 39, 101, 41, WOL[1])                                                                                      # his mug
    x = 56; c.on(ell(w, h, x, 30, 6.6, 2.8), OUT); c.on(ell(w, h, x, 29.6, 5.4, 1.8), BRS[2]); c.r(x - 4, 29, x, 29, BRS[3]); c.r(x - 2, 14, x + 2, 29, OUT); c.r(x - 1, 15, x + 1, 28, WOL[3]); c.r(x + 1, 15, x + 1, 28, WOL[1]); c.r(x - 1, 26, x + 1, 28, BRS[2]); c.r(x + 2, 17, x + 2, 21, WOL[3])                                  # the candle
    if lit:
        c.r(x - 1, 7, x + 1, 13, '#ffb04a'); c.r(x, 8, x, 12, '#fff2b8'); c.px(x, 6, '#ffb04a')
    else:
        c.r(x, 12, x, 13, IRN[0])
    return c


def stump():
    """what he sits on at it: a round of elm, a red checked cushion tied on. Canvas 42 x 44, foot (21, 37)"""
    w, h, F = 42, 44, 37
    c = Cv(w, h); ys, xs = grid(w, h)
    k = ((np.abs(xs - 21) < 13 + np.clip((ys - 30) / 3., 0, 2)) & (ys >= 16) & (ys <= 33)) | ell(w, h, 21, 33, 15, 4); c.on(k, OUT); j = k & ~edge(k); c.on(j, ELM[2]); c.on(j & (xs < 15), ELM[3]); c.on(j & (xs > 28), ELM[1])
    for (x, a, b) in ((11, 24, 30), (16, 26, 33), (22, 25, 29), (25, 30, 35), (31, 24, 31)):                         # bark, split as it dried
        c.r(x, a, x, b, ELM[0]); c.r(x - 1, a + 1, x - 1, b - 1, ELM[4 if x < 24 else 3])
    side = poly(w, h, [(3, 14), (7, 4), (11, 5), (31, 5), (35, 4), (39, 14), (36, 21), (28, 22), (14, 22), (6, 21)]); c.on(side, OUT); j = side & ~edge(side)                                        # the cushion: square, its corners pinched, plump in the middle
    top = poly(w, h, [(5, 14), (8, 6), (12, 7), (30, 7), (34, 6), (37, 14), (29, 16), (13, 16)]); A, B = np.floor((xs - 21) / (3.4 + ys * .09)).astype(int), (ys - 5) // 3; half, odd = A % 2 == 0, B % 2 == 0
    c.on(j, RED[2]); c.on(j & (xs > 28), RED[1]); c.on(j & (ys > 19), RED[1]); c.on(top, RED[3]); c.on(top & half, WOL[3]); c.on(top & half & odd, RED[4]); c.on(top & ~half & odd, RED[2])
    c.on(j & ~top & np.roll(top, 1, 0), RED[0])                                                                 # its seam
    c.on(ell(w, h, 21, 11, 4, 1.8), RED[1]); c.r(20, 10, 22, 11, OUT); c.r(20, 10, 21, 10, WOL[4])                                                                            # a button pulled tight
    for x in (4, 38):                                                                                          # a tassel at each corner
        c.r(x - 2, 15, x + 1, 22, OUT); c.r(x - 1, 16, x, 21, YLW[2]); c.r(x - 1, 16, x, 16, YLW[3])
    return c


def chair():
    """the good chair: moss green corduroy, broad as he is, both arms patched, a dent that fits nobody else, a crocheted square on the back. Canvas 74 x 76, foot (37, 68)"""
    w, h, F = 74, 76, 68
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (12, 56):
        c.r(x, F - 6, x + 5, F, OUT); c.r(x + 1, F - 6, x + 4, F - 1, OAK[2]); c.r(x + 1, F - 6, x + 1, F - 1, OAK[4])
    k = poly(w, h, [(12, 46), (11, 18), (15, 8), (24, 4), (49, 4), (58, 8), (62, 18), (61, 46)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, MOS[2]); c.on(j & (xs < 24), MOS[3]); c.on(j & (xs > 52), MOS[1]); c.on(j & (ys < 8), MOS[4]); c.on(j & (xs % 4 == 0) & (ys > 8), MOS[1]); c.on(ell(w, h, 37, 30, 13, 11) & (xs % 4 != 0), MOS[1]); c.on(ell(w, h, 38, 32, 12, 10) & (xs % 4 != 0), MOS[2])
    k = poly(w, h, [(22, 5), (52, 5), (50, 19), (44, 23), (37, 19), (30, 23), (24, 19)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WOL[3]); c.on(j & (((xs + ys) % 4 == 0) | ((xs - ys) % 4 == 0)), WOL[1]); c.on(j & (ys < 8), WOL[4])                                                                 # the crocheted square
    k = poly(w, h, [(17, 44), (22, 40), (51, 40), (57, 44), (57, 54), (17, 54)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, MOS[3]); c.on(j & (ys < 43), MOS[4]); c.on(j & (xs % 4 == 0) & (ys > 43), MOS[2]); c.on(j & (ys == 50), MOS[2]); c.on(j & (ys > 50), MOS[1]); c.r(17, 54, 57, F - 6, OUT); c.r(18, 55, 56, F - 7, MOS[2]); c.r(18, 55, 56, 55, MOS[0])
    for x in range(20, 56, 4):
        c.r(x, 56, x, F - 7, MOS[1])
    for (x, s) in ((3, 1), (52, 0)):                                                                                # rolled arms, a patch on each
        k = poly(w, h, [(x, 38), (x + 3, 33), (x + 14, 33), (x + 18, 38), (x + 17, 46), (x + 17, F - 5), (x + 1, F - 5), (x + 1, 46)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, MOS[2]); c.on(j & (xs < x + 5), MOS[3]); c.on(j & (xs > x + 13), MOS[1]); c.on(j & (xs % 4 == 0) & (ys > 45), MOS[1]); c.on(ell(w, h, x + 9, 38, 7.6, 5.4), OUT); c.on(ell(w, h, x + 9, 38, 6.4, 4.2), MOS[3]); c.on(ell(w, h, x + 8, 37, 4, 2.2), MOS[4])
        c.r(x + 4, 46, x + 14, 57, OUT); c.r(x + 5, 47, x + 13, 56, '#8e6844'); c.r(x + 5, 47, x + 13, 47, '#b58c60'); c.r(x + 5, 47, x + 5, 56, '#b58c60'); c.r(x + 13, 48, x + 13, 56, '#664628')
        for y in range(48, 57, 3):
            c.px(x + 4, y, YLW[3]); c.px(x + 14, y, YLW[2])
        for u in range(x + 6, x + 14, 3):
            c.px(u, 57, YLW[2])
    return c


def lamps():
    """the lamp bench: four that go before a coffin. One has been rubbed until it's gold, one is half way, two are black. The tin, the rag. Canvas 104 x 92, foot (52, 84)"""
    return _lamps(False)


def _lamps(lit):
    w, h, F = 104, 92, 84
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (9, 86):
        c.r(x, 54, x + 7, F, OUT); c.r(x + 1, 54, x + 6, F - 1, OAK[2]); c.r(x + 1, 54, x + 2, F - 1, OAK[4]); c.r(x + 6, 54, x + 6, F - 1, OAK[1])
    c.r(12, F - 14, 91, F - 10, OUT); c.r(13, F - 13, 90, F - 11, OAK[3]); c.r(13, F - 13, 90, F - 13, OAK[5])
    c.r(24, F - 24, 50, F - 13, OUT); c.r(25, F - 23, 49, F - 14, ELM[3]); c.r(25, F - 23, 49, F - 23, ELM[5]); c.r(25, F - 15, 49, F - 14, ELM[1]); [c.r(x, F - 27, x + 2, F - 21, WOL[3]) or c.r(x, F - 27, x, F - 21, WOL[4]) or c.px(x + 1, F - 28, OUT) for x in range(27, 48, 4)]; c.r(25, F - 22, 49, F - 20, ELM[3]); c.r(24, F - 24, 24, F - 13, OUT)         # a box of candles
    c.on(ell(w, h, 69, F - 18, 10, 4.4) | rect(w, h, 59, F - 24, 79, F - 18), OUT); q = ell(w, h, 69, F - 18, 9, 3.4) | rect(w, h, 60, F - 24, 78, F - 18); c.on(q, STL[2]); c.on(q & (xs < 64), STL[4]); c.on(q & (xs > 74), STL[1]); c.on(ell(w, h, 69, F - 24, 10.4, 3), OUT); c.on(ell(w, h, 69, F - 24, 9.4, 2), STL[4]); c.on(ell(w, h, 69, F - 23.6, 7.6, 1.3), IRN[1])      # a tin basin,
    P(c, [(65, F - 25), (76, F - 25), (77, F - 17), (66, F - 17)], WOL[2]); c.r(66, F - 24, 75, F - 24, WOL[4]); c.r(75, F - 23, 75, F - 18, WOL[0]); c.r(67, F - 20, 76, F - 20, RED[3]); c.r(70, F - 23, 70, F - 18, WOL[1])                                             # and a clean cloth over its rim
    P(c, [(7, 40), (96, 40), (100, 50), (3, 50)], OAK[4]); k = poly(w, h, [(7, 40), (96, 40), (100, 50), (3, 50)]); grain(c, k & ~edge(k), OAK[3], 14, 12); c.r(9, 41, 94, 41, OAK[5]); c.r(3, 49, 100, 56, OUT); c.r(4, 50, 99, 55, OAK[3]); c.r(4, 50, 99, 50, OAK[5]); c.r(4, 54, 99, 55, OAK[1])
    for n, (x, q) in enumerate(((17, ('#1e1c20', '#36343a', '#504e54', '#77757a')), (39, ('#1e1c20', '#36343a', '#504e54', '#77757a')), (61, (BRS[0], BRS[2], BRS[3], '#fff2c0')), (83, (BRS[0], BRS[2], BRS[3], '#fff8d8')))):       # the lanterns
        on = lit and n == 3; b = 46
        c.on((np.hypot(xs - x, (ys - 12) * .9) < 6.4) & (np.hypot(xs - x, (ys - 12) * .9) > 3.4) & (ys < 13), OUT); c.on((np.hypot(xs - x, (ys - 12) * .9) < 5.4) & (np.hypot(xs - x, (ys - 12) * .9) > 4.4) & (ys < 13), q[2])
        P(c, [(x - 3, 11), (x + 3, 11), (x + 9, 20), (x - 9, 20)], q[1]); c.r(x - 4, 14, x - 2, 14, q[3]); c.r(x - 7, 18, x - 1, 18, q[2]); c.r(x - 9, 19, x + 9, 22, OUT); c.r(x - 8, 20, x + 8, 21, q[1]); c.r(x - 8, 20, x, 20, q[3])
        c.r(x - 7, 22, x + 7, b - 5, OUT); g = '#ffe08a' if on else ('#5a5650' if n < 2 else '#a8c0ba'); c.r(x - 6, 22, x + 6, b - 6, g); c.r(x - 6, 22, x - 5, b - 6, '#fff4c8' if on else ('#77726a' if n < 2 else '#dcece4'))
        c.r(x - 1, b - 14, x + 1, b - 6, WOL[3] if n > 1 else WOL[0]); on and (c.r(x - 1, b - 20, x + 1, b - 14, '#ff9a3c'), c.r(x, b - 19, x, b - 15, '#fffbe0'))
        for u in (x - 7, x, x + 7):
            u != x and (c.r(u - 1, 22, u + 1, b - 5, OUT), c.r(u, 22, u, b - 6, q[2 if u < x else 1]))
        c.r(x - 9, b - 6, x + 9, b, OUT); c.r(x - 8, b - 5, x + 8, b - 1, q[1]); c.r(x - 8, b - 5, x + 3, b - 5, q[3]); c.r(x - 8, b - 2, x + 8, b - 1, q[0])
        if n == 2:                                                                                            # half way: his thumb has got as far as the door
            for (a, y, e, f) in ((x + 1, 12, x + 5, 17), (x + 1, 20, x + 8, 21), (x + 1, b - 5, x + 8, b - 1)):
                m = rect(w, h, a, y, e, f); s = (c.a[..., :3] != np.array(K.C.Y.rgb(OUT))).any(-1) & c.m; c.on(m & s, '#46403a'); c.on(m & s & (ys == y), '#6a625a')
        if n == 3:
            c.r(x - 5, 15, x - 4, 16, '#fffdf0'); c.r(x - 7, b - 5, x - 3, b - 5, '#fffdf0'); c.r(x - 4, 25, x - 4, 33, '#ffffff')                    # it shines
    c.r(46, 47, 54, 53, OUT); c.r(47, 48, 53, 52, RED[2]); c.r(47, 48, 53, 48, IRN[5]); c.r(49, 50, 51, 51, WOL[3]); P(c, [(68, 48), (77, 46), (80, 51), (75, 56), (66, 53)], WOL[2]); c.r(70, 50, 76, 50, '#8a8274'); c.px(73, 52, '#5c554a')              # the polish, the rag he's using
    return c


def mums():
    """chrysanthemums for the hill, a pot for everyone who has nobody: rust, white, purple. Canvas 86 x 74, foot (43, 66)"""
    w, h, F = 86, 74, 66
    c = Cv(w, h); ys, xs = grid(w, h); rng = np.random.default_rng(12)
    for (x, t, b, q, r, pot) in ((44, 20, F - 10, (WOL[1], WOL[3], WOL[4], ORG[3]), 15, ('#8a8f94', '#b8bcbc', '#dcdcd6', '#5e6468')), (20, 30, F - 2, (ORG[1], ORG[2], ORG[3], ORG[0]), 15, ('#a4583a', '#c87a54', '#e4a27c', '#6e3626')), (66, 32, F, (PUR[1], PUR[2], PUR[3], ORG[3]), 15, ('#4c6a7c', '#6e92a2', '#a2bec4', '#304654'))):
        k = poly(w, h, [(x - 10, b - 17), (x + 10, b - 17), (x + 7, b), (x - 7, b)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, pot[0]); c.on(j & (xs < x - 3), pot[1]); c.on(j & (xs > x + 4), pot[3]); c.r(x - 12, b - 21, x + 12, b - 15, OUT); c.r(x - 11, b - 20, x + 11, b - 16, pot[0]); c.r(x - 11, b - 20, x + 2, b - 20, pot[2]); c.r(x - 11, b - 19, x - 8, b - 16, pot[1])
        cy = b - 30; k = ell(w, h, x, cy, r + 2.4, 13.4); k &= ~((np.arctan2(ys - cy, xs - x) * 9).astype(int) % 5 == 0) | ell(w, h, x, cy, r + .8, 12); c.on(k, OUT); c.on(ell(w, h, x, cy, r + 1.2, 12.2) & k & ~edge(k), LEF[1])
        for i in range(26):
            a = rng.random() * 2 * np.pi; d = rng.random() ** .5; u, v = int(x + d * (r + 1) * np.cos(a)), int(cy + d * 11 * np.sin(a)); k[min(h - 1, max(0, v)), min(w - 1, max(0, u))] and (c.px(u, v, LEF[2]), c.px(u + 1, v, LEF[2 if i % 2 else 3]))
        L = [(-9, -4), (-3, -8), (4, -8), (10, -3), (-12, 3), (-5, 0), (2, -2), (8, 3), (-8, 7), (0, 6), (13, 4)]
        for i, (u, v) in enumerate(sorted(L, key=lambda p: p[1])):                                                         # heads as big as a thumb: a dark ring, a round of petals, a light top
            n = (i * 7 + x) % 11; X, Y = x + u + (n % 3 - 1), cy + v + (n % 2)
            if n in (2, 6, 9):                                                                                  # a bud, still green underneath
                c.on(ell(w, h, X, Y, 2.7, 2.5), LEF[0]); c.on(ell(w, h, X, Y, 1.7, 1.6), q[1]); c.px(X - 1, Y - 1, q[2]); c.r(X - 1, Y + 1, X + 1, Y + 1, LEF[3]); continue
            s = (0, .9, 0, .4, 0, .9, 0, -.4, .5, 0, -.4)[n]; c.on(ell(w, h, X, Y, 4.2 + s, 3.6 + s), OUT if i > 6 else LEF[0]); c.on(ell(w, h, X, Y, 3.3 + s, 2.8 + s), q[0]); c.on(ell(w, h, X - .3, Y - .5, 2.6 + s, 2 + s), q[1]); c.r(X - 2, Y - 2, X, Y - 2, q[2]); c.px(X - 2 - (s > .6), Y, q[2]); c.px(X + 1, Y, q[0]); c.px(X, Y - 1, q[3])
            if s > .6:
                c.px(X + 2, Y - 2, q[2]); c.px(X, Y + 2, q[2]); c.px(X - 2, Y + 1, q[0])
    c.on(ell(w, h, 34, F - 2, 3, 1.4), ORG[2]); c.px(33, F - 3, ORG[3]); c.px(50, F - 2, WOL[3]); c.px(51, F - 2, WOL[2])
    return c


def turnips():
    """a trug of turnips and a short knife; one of them has a face begun. It's a kind face. Canvas 66 x 56, foot (33, 48)"""
    w, h, F = 66, 56, 48
    c = Cv(w, h); ys, xs = grid(w, h)
    k = (np.hypot((xs - 33) / 24., (ys - 28) / 23.) < 1.06) & (np.hypot((xs - 33) / 24., (ys - 28) / 23.) > .9) & (ys < 28); c.on(k | (np.roll(k, 1, 0)), OUT); c.on(k & (np.hypot((xs - 33) / 24., (ys - 28) / 23.) < 1.02) & (np.hypot((xs - 33) / 24., (ys - 28) / 23.) > .94), OAK[4])                                         # the handle
    def neep(x, y, r, leaf=1):
        if leaf:
            for (a, b) in ((-3, -5), (0, -7), (3, -5)):
                bar(c, (x, int(y - r + 1)), (x + a, int(y - r + b + 2)), 1, LEF[2], None); c.px(x + a, int(y - r + b + 1), LEF[3])
        c.on(ell(w, h, x, y, r + 1.2, r + .6), OUT); m = ell(w, h, x, y, r, r - .6); c.on(m, WOL[2]); c.on(m & (ys < y + 1), PUR[2]); c.on(m & (ys < y - 1) & (xs < x), PUR[3]); c.on(m & (xs > x + r * .5) & (ys < y + 1), PUR[1]); c.on(m & (xs > x + r * .4) & (ys >= y + 1), WOL[1]); c.px(int(x - r * .5), int(y - r * .4), PUR[4]); c.on(m & (ys == int(y + 1)) & (xs % 2 == 0), PUR[3])
    c.r(8, 27, 58, 34, OUT); c.r(9, 28, 57, 34, OAK[1]); neep(20, 26, 6); neep(47, 26, 6); neep(33, 20, 6)
    neep(14, 32, 6, 0); neep(53, 32, 6, 0)
    c.on(ell(w, h, 33.5, 26, 11, 9.8), OUT); m = ell(w, h, 33.5, 26, 9.8, 8.6); c.on(m, WOL[3]); c.on(m & (ys < 21), PUR[2]); c.on(m & (ys < 20) & (xs < 33), PUR[3]); c.on(m & (xs > 41), WOL[1]); c.r(29, 23, 30, 25, '#6a4a2c'); c.r(37, 23, 38, 25, '#6a4a2c'); c.r(33, 26, 34, 27, WOL[0])
    for (x, y) in ((29, 28), (30, 29), (31, 30), (32, 30), (33, 30), (34, 30), (35, 30), (36, 30), (37, 29), (38, 28)):                       # her smile
        c.px(x, y, '#6a4a2c')
    k = poly(w, h, [(3, 34), (62, 34), (57, F), (8, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ELM[3])
    for (y, q) in ((35, 5), (40, 1), (41, 5), (F - 1, 1)):
        c.on(j & (ys == y), ELM[q])
    for x in (18, 47):
        c.r(x, 34, x + 3, F, OUT); c.r(x + 1, 35, x + 2, F - 1, ELM[2]); c.px(x + 1, 37, IRN[4]); c.px(x + 1, 44, IRN[4])
    bar(c, (50, 33), (58, 27), 2, STL[3], STL[5]); bar(c, (45, 36), (50, 33), 3, RED[2], RED[3])
    return c


def coats():
    """his good clothes, brushed: the black coat, the tall hat with its crape, an umbrella; and over them the red scarf he wears the rest of the time. Canvas 62 x 116, foot (31, 108)"""
    w, h, F = 62, 116, 108
    c = Cv(w, h); ys, xs = grid(w, h)
    for (a, b) in ((31, 12), (31, 50)):
        bar(c, (a, F - 16), (b, F - 2), 3, OAK[2], OAK[4], OAK[1])
    c.r(28, 14, 34, F - 6, OUT); c.r(29, 15, 33, F - 7, OAK[2]); c.r(29, 15, 30, F - 7, OAK[4]); c.r(33, 15, 33, F - 7, OAK[1])
    for (x, s) in ((13, 1), (49, -1)):
        bar(c, (31, 30), (x, 24), 2, OAK[3], OAK[5]); disc(c, x, 23, 2, 2, OAK[4])
    c.on(ell(w, h, 31, 22, 14.4, 4.2), OUT); c.on(ell(w, h, 31, 21.6, 13.2, 3.1), BLK[2]); c.r(20, 21, 34, 21, BLK[4]); k = poly(w, h, [(21, 3), (41, 3), (39, 20), (23, 20)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLK[2]); c.on(j & (xs < 27), BLK[3]); c.on(j & (xs == 25), BLK[4]); c.on(j & (xs > 36), BLK[1]); c.on(ell(w, h, 31, 4, 9, 2), BLK[3]); c.r(23, 14, 39, 19, BLK[0]); c.r(24, 15, 38, 15, BLK[1])      # the hat
    P(c, [(38, 15), (44, 18), (47, 32), (42, 34), (39, 22)], BLK[1]); c.r(42, 20, 43, 30, BLK[3])                          # the crape, hanging
    k = poly(w, h, [(20, 30), (41, 30), (47, 36), (50, 62), (45, 64), (43, 52), (46, 88), (15, 88), (18, 52), (16, 64), (11, 62), (14, 36)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLK[2]); c.on(j & (xs < 24), BLK[3]); c.on(j & (xs < 17), BLK[4]); c.on(j & (xs > 40), BLK[1])          # the coat
    c.on(poly(w, h, [(24, 30), (38, 30), (31, 50)]), OUT); c.on(poly(w, h, [(27, 31), (35, 31), (31, 44)]), BLK[0]); P(c, [(22, 30), (27, 31), (30, 50), (23, 42)], BLK[3]); P(c, [(40, 30), (35, 31), (32, 50), (39, 42)], BLK[1]); c.r(31, 50, 31, 87, OUT)
    for y in (54, 62, 70):
        c.px(28, y, BRS[3]); c.px(34, y, BRS[2])
    c.r(20, 62, 26, 63, OUT); c.r(36, 62, 42, 63, OUT); c.r(22, 72, 22, 86, BLK[1]); c.r(38, 72, 38, 86, BLK[0]); c.r(12, 59, 17, 61, WOL[3]); c.r(44, 59, 49, 61, WOL[2])
    k = poly(w, h, [(19, 29), (31, 34), (43, 29), (45, 34), (38, 39), (40, 66), (33, 66), (33, 41), (30, 40), (17, 34)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (((xs // 3) + (ys // 4)) % 2 == 0), RED[3]); c.on(j & (ys % 8 == 1), WOL[2]); c.on(j & (xs == 39), RED[1])                                # the scarf
    for x in (34, 36, 38):
        c.r(x, 66, x, 69, RED[2])
    k = poly(w, h, [(49, 38), (53, 38), (55, 76), (52, 86), (50, 86), (48, 76)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLK[2]); c.on(j & (xs < 51), BLK[4]); c.r(51, 86, 51, 92, OUT); q = np.hypot(xs - 48, ys - 23.5); c.r(50, 24, 53, 38, OUT); c.on((q < 5.6) & (q > 2.4) & (ys < 25), OUT); c.on((q < 4.6) & (q > 3.2) & (ys < 25), OAK[5]); c.r(51, 24, 52, 38, OAK[4]); c.r(51, 24, 51, 38, OAK[5]); c.r(50, 40, 53, 41, BRS[2])     # the umbrella, hung by its crook
    return c


def boots():
    """his boots on yesterday's paper, one standing, one fallen over, the clay still on them, and the brush. Canvas 64 x 50, foot (32, 42)"""
    w, h, F = 64, 50, 42
    c = Cv(w, h); ys, xs = grid(w, h); L = ('#2e1c16', '#5a3a28', '#7c5438', '#a07450', '#c49a70'); D = ('#8a6238', '#b08450', '#d0a870')
    P(c, [(6, F - 15), (57, F - 16), (61, F - 1), (2, F)], PAP[2]); c.r(8, F - 14, 56, F - 14, PAP[4])
    for (a, b, y) in ((36, 52, 12), (40, 56, 9), (6, 11, 9), (5, 14, 5), (44, 57, 3), (18, 32, 2)):
        c.r(a, F - y, b, F - y, '#a49c88')
    k = poly(w, h, [(9, 9), (22, 9), (22, 22), (25, 25), (31, 27), (33, 31), (33, 35), (9, 35), (10, 26), (8, 17)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, L[2]); c.on(j & (xs < 13), L[3]); c.on(j & (xs > 19) & (ys < 24), L[1]); c.on(ell(w, h, 27, 28.6, 3, 1.4) & j, L[4]); c.on(j & (ys > 31), L[1])         # the one that stands: shaft, ankle, a round toe
    c.on(ell(w, h, 15.5, 9, 7.6, 3.6), OUT); c.on(ell(w, h, 15.5, 8.8, 6.4, 2.6), L[3]); c.on(ell(w, h, 15.8, 9.4, 5, 1.7), '#1c1210'); c.r(8, 11, 9, 16, L[4])                                              # you look into it; a loop to pull it on by
    for i, y in enumerate((14, 17, 20, 23)):
        c.r(17 + i // 2, y, 21 + i // 2, y, PAP[2]); c.px(16 + i // 2, y + 1, OUT)
    c.r(8, 34, 34, 38, OUT); c.r(9, 35, 33, 37, L[0]); c.r(9, 35, 33, 35, D[1]); c.r(10, 33, 16, 35, D[1]); c.r(22, 32, 28, 35, D[1]); c.r(23, 32, 26, 32, D[2]); c.r(29, 36, 33, 37, D[0]); c.r(11, 33, 13, 33, D[2])                            # its sole, and the hill on it
    k = poly(w, h, [(33, 26), (37, 23), (49, 24), (53, 21), (54, 16), (58, 15), (61, 19), (60, 31), (57, 36), (36, 35), (32, 31)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, L[2]); c.on(j & (ys < 27), L[3]); c.on(j & (ys > 32), L[1]); c.on(ell(w, h, 35, 29.5, 3, 5.4), OUT); c.on(ell(w, h, 34.8, 29.5, 1.9, 4.3), L[3]); c.on(ell(w, h, 35.2, 29.7, 1.2, 3.4), '#1c1210')  # the other on its side, its toe in the air
    c.r(59, 15, 62, 35, OUT); c.r(60, 16, 61, 34, L[0]); c.r(60, 17, 60, 21, D[1]); c.r(60, 26, 61, 32, D[1]); c.r(57, 27, 59, 31, D[1]); c.r(57, 27, 58, 28, D[2])
    for x in (41, 44, 47):
        c.r(x, 24, x, 27, PAP[2])
    c.r(38, F - 7, 54, F - 3, OUT); c.r(39, F - 6, 53, F - 4, ELM[3]); c.r(39, F - 6, 53, F - 6, ELM[5]); c.r(40, F - 3, 52, F - 1, OUT)                                                      # the brush, on its bristles
    for x in range(41, 52, 2):
        c.r(x, F - 3, x, F - 2, WOL[1])
    return c


def fleece():
    """a sheepskin before the fire. Canvas 80 x 46, foot (40, 40)"""
    w, h = 80, 46
    c = Cv(w, h); ys, xs = grid(w, h)
    k = ell(w, h, 37, 23, 25, 14) | ell(w, h, 63, 22, 9, 8) | ell(w, h, 56, 22, 10, 10)                                      # the back, and a broad neck
    for (x, y, a, b) in ((14, 12, 8, 5.6), (13, 34, 8, 5.6), (55, 10, 7, 5.4), (56, 35, 7, 5.4)):
        k |= ell(w, h, x, y, a, b) | ell(w, h, (x + 37) / 2., (y + 23) / 2., a + 3, b + 3)
    n = int(k.sum()); e = np.argwhere(edge(k)); a = np.arctan2((e[:, 0] - 23) * 1.7, e[:, 1] - 38.); e = e[np.argsort(a)]
    for (y, x) in e[::7]:                                                                                       # locks round the edge
        k |= ell(w, h, x, y, 2.5, 2.1)
    c.on(k, OUT); j = k & ~edge(k); low = j & ~(np.roll(j, -3, 0) & np.roll(j, -2, 1)); lip = j & ~np.roll(j, 1, 0); c.on(j, WOL[3]); c.on(low, WOL[1]); c.on(j & ~low & ~(np.roll(j, -6, 0) & np.roll(j, -5, 1)), WOL[2]); c.on(lip & (ys < 26), WOL[4])
    for i, (x, y) in enumerate(((18, 13), (27, 12), (37, 11), (47, 12), (58, 13), (22, 19), (32, 18), (42, 18), (52, 19), (62, 20), (17, 26), (27, 25), (37, 25), (47, 25), (57, 26), (66, 25), (22, 32), (32, 32), (42, 32), (52, 32))):       # curls: a hook of shade, a light on its back
        s = 1 if i % 3 else 0; x += (0, 2, -1, 3, 1)[i % 5]; y += (0, 1, -1, 2)[i % 4]; c.r(x, y + 2, x + 2 + s, y + 2, WOL[1]); c.px(x + 3 + s, y + 1, WOL[1]); c.px(x - 1, y + 1, WOL[1]); c.r(x, y, x + 2, y, WOL[4]); c.px(x + 1, y + 3, WOL[2])
    return c


# ---------------------------------------------------------------- on the wall
def plan():
    """the hill as he knows it, on a sheet that has been folded in four: the wall, the path, the church, the yews, a cross for everyone, three in red that he sees to himself. Canvas 50 x 50"""
    w, h = 50, 50
    c = Cv(w, h); ys, xs = grid(w, h)
    k = poly(w, h, [(2, 4), (24, 2), (47, 3), (48, 36), (38, 47), (3, 46)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PAP[2]); c.on(j & (xs < 25) & (ys < 25), PAP[3]); c.on(j & (xs > 25) & (ys > 25), M(PAP[1], PAP[2], .5)); c.on(j & ((xs == 25) | (ys == 25)), PAP[1]); c.on(j & ((xs == 24) | (ys == 24)), PAP[4])     # the folds
    wall = poly(w, h, [(7, 12), (15, 8), (33, 7), (43, 12), (43, 30), (36, 40), (17, 42), (7, 34)]); c.on(edge(wall), '#8a6a48'); c.on(wall & ~edge(wall), M(LEF[4], PAP[2], .45))                                      # the wall, the grass
    for (x, y) in ((27, 42), (26, 40), (25, 38), (23, 36), (21, 34), (20, 32), (20, 30), (21, 28), (23, 26), (24, 24), (25, 22), (25, 20)):                                                         # the path, up the hill
        c.r(x - 1, y - 1, x + 1, y, PAP[4]); c.px(x + 2, y, PAP[0])
    c.r(20, 12, 30, 19, IRN[1]); c.r(21, 15, 29, 18, WOL[3]); P(c, [(19, 15), (22, 11), (28, 11), (31, 15)], NAV[2]); c.r(29, 9, 33, 19, IRN[1]); c.r(30, 13, 32, 18, WOL[2]); P(c, [(29, 12), (31, 5), (33, 12)], NAV[1]); c.r(24, 16, 25, 18, OAK[1])                                    # the church, drawn as a child would
    for (x, y, r) in ((11, 15, 3), (39, 15, 3), (39, 28, 3), (12, 36, 3)):                                              # the yews
        c.on(ell(w, h, x, y, r, r), LEF[0]); c.on(ell(w, h, x - .5, y - .6, r - 1, r - 1), LEF[2]); c.px(x - 1, y - 2, LEF[3])
    for (x, y, q) in ((11, 22, 0), (16, 20, 0), (13, 28, 1), (17, 25, 0), (29, 24, 0), (34, 22, 1), (30, 30, 0), (35, 28, 0), (28, 35, 0), (33, 35, 1), (16, 37, 0), (37, 21, 0)):
        c.r(x, y, x, y + 3, RED[2] if q else NAV[0]); c.r(x - 1, y + 1, x + 1, y + 1, RED[2] if q else NAV[0])
    P(c, [(38, 47), (39, 38), (48, 36)], PAP[4]); c.r(40, 39, 42, 39, WOL[4])                                              # one corner has curled
    for (x, y) in ((5, 6), (44, 5), (6, 43)):
        disc(c, x, y, 1.4, 1.4, RED[3])
    return c


def tapes():
    """measuring tapes on hooks, no two alike, all of them clean. Canvas 52 x 48"""
    w, h = 52, 48
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(1, 1, 50, 7, OUT); c.r(2, 2, 49, 6, OAK[3]); c.r(2, 2, 49, 2, OAK[5]); c.r(2, 6, 49, 6, OAK[1])
    def strip(x, y, L, q, bend, tick=1):                                                                        # a tape hanging, with a little curl in it and a brass end
        X = [x + int(round(bend * np.sin(np.pi * i / L))) for i in range(L + 1)]
        for i, u in enumerate(X):
            c.r(u - 1, y + i, u + 4, y + i + 1, OUT)
        for i, u in enumerate(X):
            m = i > L - 3; c.r(u, y + i, u + 3, y + i, BRS[2] if m else q[2]); c.px(u, y + i, BRS[3] if m else q[3]); c.px(u + 3, y + i, BRS[1] if m else q[1]); tick and not m and i % 3 == 1 and c.r(u + 2 - (i % 6 == 1), y + i, u + 3, y + i, IRN[1])
    for x in (8, 21, 33, 44):
        c.r(x - 1, 3, x + 1, 9, OUT); c.r(x, 4, x, 9, BRS[3])
    strip(9, 16, 25, YLW, 3); disc(c, 8, 14, 5, 5, YLW[2]); c.on(ell(w, h, 8, 14, 3.4, 3.4), YLW[1]); c.on(ell(w, h, 8, 14, 2.4, 2.4), YLW[3]); c.r(7, 13, 8, 14, OUT); c.r(5, 11, 6, 11, YLW[4])                          # a tailor's, rolled
    strip(20, 20, 15, WOL, -2); disc(c, 21, 15, 6, 6, OAK[2]); c.on(ell(w, h, 20, 14, 4, 4), OAK[3]); disc(c, 21, 15, 2, 2, BRS[2]); c.r(21, 14, 25, 14, OUT); c.r(21, 15, 25, 15, BRS[3]); c.r(25, 16, 25, 17, BRS[3])               # a surveyor's, in a leather case, with a crank
    strip(30, 9, 20, RED, -2, 0); strip(34, 9, 29, RED, 2, 0)                                                         # a ribbon thrown over its hook
    for i, y in enumerate((9, 17, 25, 33)):                                                                       # a folding rule, hung up open
        a, b = (42, 47) if i % 2 == 0 else (47, 42); bar(c, (a, y), (b, y + 8), 2, ELM[3], ELM[5], ELM[2])
    for (x, y) in ((42, 9), (47, 17), (42, 25), (47, 33)):
        c.r(x, y, x + 1, y + 1, BRS[2])
    return c


YLW = ['#7a5a1c', '#b8862c', '#e0b040', '#f4d070', '#fcecac']


def wreath():
    """a ring of straw, half of it bound with ivy. Canvas 36 x 36"""
    w, h = 36, 36
    c = Cv(w, h); ys, xs = grid(w, h); r = np.hypot(xs - 17.5, ys - 18.5); t = np.arctan2(ys - 18.5, xs - 17.5)
    k = (r < 14.6) & (r > 7.2); c.on(k, OUT); j = (r < 13.4) & (r > 8.4); c.on(j, YLW[2]); c.on(j & (r > 11.5) & (xs + ys < 34), YLW[3]); c.on(j & (r < 10) & (ys > 18), YLW[1]); c.on(j & (np.floor(t * 10 + r * .4) % 4 == 0), YLW[1])
    for i in range(17):                                                                                         # ivy, from the top round to the right
        a = -2.0 + i * .19; x, y = int(round(17.5 + (11 + 2.2 * (i % 2 * 2 - 1)) * np.cos(a))), int(round(18.5 + (11 + 2.2 * (i % 2 * 2 - 1)) * np.sin(a)))
        c.on(ell(w, h, x, y, 3, 2.7), OUT); c.on(ell(w, h, x, y, 2, 1.8), LEF[2 if i % 3 else 1]); c.px(x - 1, y - 1, LEF[3]); c.px(x, y, LEF[1])
    c.r(17, 1, 18, 5, OUT); c.px(17, 2, IRN[4]); stamp(c, 5, 25, ('.aa.aa.', 'abbabba', '.aabaa.', '..aba..', '.ab.ba.', '.a...a.'), {'a': OUT, 'b': BLK[3]})
    return c


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h); rng = np.random.default_rng(17)
    y = 100; i = 0
    while y < c.h - 12:                                                                                          # flags, no two alike
        n = (22, 26, 20, 28, 23, 25)[i % 6]; x = 12 - int(rng.integers(0, 24))
        while x < c.w - 12:
            L = int(rng.integers(30, 66)); q = (FLG[2], M(FLG[1], FLG[2], .55), M(FLG[2], FLG[3], .45), M(FLG[2], '#7c8078', .28))[int(rng.integers(0, 4))]; s = rect(c.w, c.h, max(0, x), y, x + L - 1, y + n - 1) & fl
            c.on(s, q); c.on(s & (ys == y), M(q, '#ffffff', .2)); c.on(s & (xs == max(12, x)), M(q, '#ffffff', .1)); c.on(s & (ys >= y + n - 2), M(q, FLG[0], .4)); c.on(s & ((ys == y + n - 1) | (xs == x + L - 1)), FLG[0])
            for (u, v) in ((x, y), (x + L - 2, y), (x, y + n - 2), (x + L - 2, y + n - 2)):                            # corners worn off
                c.on(rect(c.w, c.h, max(0, u), v, u, v) & fl, FLG[0])
            for _ in range(int(L * n / 260)):
                u, v = x + int(rng.integers(3, L - 7)), y + int(rng.integers(3, n - 4)); c.on(rect(c.w, c.h, max(0, u), v, u + int(rng.integers(1, 5)), v) & s, M(q, FLG[0 if rng.random() < .5 else 4], .3))
            x += L
        y += n; i += 1
    K.wear(c, fl, [[(6, 8), (6, 5), (4.6, 2.4)], [(6, 5), (8.4, 2.4)]], '#cbbaa2', .18, 12)
    not night and K.sun(c, fl, WIN, .2, .2)
    # the walls: limewash on stone, the stones showing through it, bare in a few places, oak posts
    c.r(12, 8, c.w - 13, 99, LIM[2])
    for r, y in enumerate(range(14, 98, 11)):
        x = 12 + (r * 17) % 13
        while x < c.w - 16:
            a = int(rng.integers(13, 27)); b = 8 + int(rng.integers(0, 3)); m = ell(c.w, c.h, x + a / 2., y + b / 2., a / 2., b / 2.) | rect(c.w, c.h, x + 3, y, x + a - 3, y + b); m &= rect(c.w, c.h, 12, 9, c.w - 13, 98); bare = rng.random() < .07 and y > 40
            c.on(m, STN[2] if bare else LIM[3 if rng.random() < .55 else 2]); c.on(m & (ys == y), STN[3] if bare else LIM[4]); c.on(m & (ys == y + b), STN[0] if bare else LIM[1]); c.on(m & (xs >= x + a - 1), STN[1] if bare else LIM[1]); x += a + 2
    c.r(12, 8, c.w - 13, 10, LIM[0]); c.r(12, 11, c.w - 13, 11, LIM[1]); c.r(12, 92, c.w - 13, 99, OUT); c.r(12, 93, c.w - 13, 98, OAK[2]); c.r(12, 93, c.w - 13, 93, OAK[4]); c.r(12, 98, c.w - 13, 98, OAK[1])
    # the window: deep in the wall, a stone sill; the stones up the hill and the church's corner; a turnip lamp waits for October, geraniums don't
    x = K.px_(WIN[0]); A = ('#131a2b', '#1c2842', '#2c3c62') if night else ('#7fa8b0', '#b0d0d2', '#f0f8ee')
    k = rect(c.w, c.h, x - 32, 16, x + 32, 68) | ((np.hypot((xs - x) / 32.5, (ys - 18) / 9.) < 1) & (ys < 20)); c.on(k, OUT); c.on(k & ~edge(k), LIM[1]); c.on(k & ~edge(k) & (xs < x - 24), LIM[0]); c.on(k & ~edge(k) & (ys < 17), LIM[0]); c.r(x - 25, 18, x + 25, 62, OUT); c.r(x - 24, 19, x + 24, 61, OAK[3]); c.r(x - 24, 19, x + 24, 19, OAK[5]); c.r(x - 21, 22, x + 21, 58, OUT); c.r(x - 20, 23, x + 20, 57, A[1])
    G = '#0f1a1c' if night else '#7f9a62'; hill = (ys > 46 - (xs - x + 20) * .22) & rect(c.w, c.h, x - 20, 23, x + 20, 57); c.on(hill, G); c.on(hill & (ys < 48 - (xs - x + 20) * .22), '#1a2a2a' if night else '#a2b87c')
    for (u, v, z) in ((-15, 50, 5), (-8, 49, 6), (-1, 48, 5), (-12, 57, 6), (-4, 56, 7), (5, 54, 6), (13, 54, 7)):                       # stones up the hill
        s = '#2c3844' if night else '#a8aeb0'; c.r(x + u, v - z, x + u + 3, v, '#0b1014' if night else '#6c747a'); c.r(x + u, v - z + 1, x + u + 2, v, s); c.r(x + u + 1, v - z, x + u + 1, v - z, s)
    c.r(x + 9, 26, x + 20, 41, '#0b1014' if night else '#8a857a'); c.on(poly(c.w, c.h, [(x + 7, 27), (x + 14, 23), (x + 20, 23), (x + 20, 27)]), '#080c10' if night else '#5e5852'); c.r(x + 13, 30, x + 15, 36, '#e8b85a' if night else '#4c5a66'); night and disc(c, x - 10, 30, 3, 3, '#e8e6cc', None)
    for (u, v) in ((-20, 0), (0, 0)):
        c.r(x - 1, 22, x + 1, 58, OAK[3]); c.r(x - 1, 22, x - 1, 58, OAK[5])
    c.r(x - 20, 39, x + 20, 41, OAK[3]); c.r(x - 20, 39, x + 20, 39, OAK[5]); c.r(x - 20, 41, x + 20, 41, OAK[1])
    c.r(x - 35, 62, x + 35, 71, OUT); c.r(x - 34, 63, x + 34, 67, STN[3]); c.r(x - 34, 63, x + 34, 63, LIM[4]); c.r(x - 34, 68, x + 34, 70, STN[1])
    for (u, q) in ((-19, RED), (-6, RED), (15, WOL)):                                                              # geraniums on the sill
        X = x + u; c.on(ell(c.w, c.h, X, 49, 6.4, 5.4), OUT); c.on(ell(c.w, c.h, X, 49, 5.3, 4.3), LEF[1]); c.r(X - 4, 48, X - 2, 49, LEF[2]); c.r(X + 1, 50, X + 3, 51, LEF[2]); c.px(X, 48, LEF[3])
        for (a, b) in ((-4, -4), (1, -6), (4, -2)):
            c.r(X + a - 1, 49 + b - 1, X + a + 1, 49 + b + 1, OUT); c.r(X + a - 1, 49 + b - 1, X + a, 49 + b, q[3]); c.px(X + a - 1, 49 + b - 1, q[4])
        c.r(X - 5, 54, X + 5, 57, OUT); c.r(X - 4, 55, X + 4, 56, '#c87a54'); c.r(X - 4, 55, X, 55, '#e4a27c'); P(c, [(X - 4, 57), (X + 4, 57), (X + 3, 65), (X - 3, 65)], '#a4583a'); c.r(X - 2, 58, X - 2, 64, '#c87a54')
    for (nm, a, y) in (('tapes', 109, 17), ('plan', 229, 10)):
        hang(c, WALLP[nm](), a, y, .72)
    K.frame(c, DOOR, [OUT, '#54504a', '#8a8478', '#b4ac9c'])
    return c


FEET = {'hearth': (62, 132), 'hearth_n': (62, 132), 'cup': (33, 116), 'spades': (48, 104), 'pew': (46, 54), 'bed': (39, 108), 'table': (62, 70), 'table_n': (62, 70), 'stump': (21, 37), 'chair': (37, 68), 'lamps': (52, 84), 'lamps_n': (52, 84), 'mums': (43, 66), 'turnips': (33, 48),
        'coats': (31, 108), 'boots': (32, 42), 'fleece': (40, 40)}
MAKE = {'hearth': hearth, 'hearth_n': lambda: hearth(True), 'cup': cup, 'spades': spades, 'pew': pew, 'bed': bed, 'table': table, 'table_n': lambda: table(True), 'stump': stump, 'chair': chair, 'lamps': lamps, 'lamps_n': lambda: _lamps(True), 'mums': mums, 'turnips': turnips,
        'coats': coats, 'boots': boots, 'fleece': fleece}
WALLP = {'plan': plan, 'tapes': tapes, 'wreath': wreath}
FLAT = ('fleece',)
DECO = ()
BOX = {'hearth': (-1.8, -.7, 1.8, 0), 'cup': (-.65, -.4, .75, 0), 'spades': (-1.4, -.4, 1.4, 0), 'pew': (-1.35, -.4, 1.35, 0), 'bed': (-1.0, -2.2, 1.0, 0), 'table': (-1.65, -.55, 1.65, 0), 'stump': (-.45, -.35, .45, 0), 'chair': (-1.0, -.5, 1.0, 0), 'lamps': (-1.5, -.45, 1.5, 0), 'mums': (-1.2, -.45, 1.2, 0),
       'turnips': (-.9, -.4, .9, 0), 'coats': (-.7, -.35, .7, 0), 'boots': (-.8, -.35, .8, 0)}
PLACE = [('spades', 1.55, .5), ('pew', 5.7, .95), ('hearth', 9.45, 1.05), ('cup', 12.12, .8), ('fleece', 9.2, 2.6), ('chair', 6.7, 3.2), ('table', 3.75, 4.3), ('stump', 4.5, 5.42), ('bed', 11.72, 5.35), ('lamps', 1.95, 7.55), ('mums', 9.4, 7.7), ('turnips', 4.55, 7.65), ('coats', 1.0, 4.3), ('boots', 11.8, 7.6)]
KEY, PIC, PRE, HER = 'home_silas', 'room_silas', 'sx_', (6.55, 5.6)
SPOTS = {'Silas': (8.3, 3.7), 'the tapes': (3.7, 1.4), 'the plan': (7.3, 1.6), 'the table': (5.7, 4.6), 'the lamps': (3.8, 6.8), 'the cupboard': (12.1, 1.5), 'the fire': (9.0, 2.0), 'the bed': (10.3, 4.6)}
GLOW = [(9.2, 1.05, 20, 185, (255, 150, 76), .84), (3.65, 4.3, 58, 150, (255, 200, 126), .66), (2.92, 7.55, 54, 120, (255, 204, 130), .58), (6.8, 5.4, 0, 290, (210, 178, 146), .24)]
EXTRA = "home:{silas:[8.3,3.7]},seat:{sx_pew:{f:'S',at:[-.6,.5],lift:2},sx_chair:{f:'S',lift:3},sx_stump:{f:'N',dz:-.03,lift:4}}"
