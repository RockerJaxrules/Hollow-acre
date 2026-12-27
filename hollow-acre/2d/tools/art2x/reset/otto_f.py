"""otto_f.py: Otto Lindqvist's house, over the shop. His people came from Sweden and it still looks it: a stove of white tiles, a bed in a cupboard, a clock with a waist, everything painted.
His chair is at the window, turned to look out over the water. The second bed is his brother's, made; he keeps rods on it. There is a letter on the table, begun.

12 paces by 8. roomkit_f.py gives the beam and the side walls; every piece is drawn here by itself. Light from the upper left; by night a lamp by the letter, the stove, a candle in the window.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture
from carp_f import P, grain, stamp                                                                   # an outlined shape in one colour, strokes along the wood, small things dot by dot: lines too

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#3c3230', '#6d5f54', '#8a7969', '#a69381', '#c0ae98']                                   # the floor: pine scrubbed with sand, gone grey
FLOORC = '#8a7969'
OCH = ['#9a7440', '#c49c5c', '#dcb878', '#e9cd94', '#f6e4b8']                                   # the walls: limewash with a little ochre in it
DAD = ['#33434c', '#4e6670', '#6b8790', '#8ea8ac', '#b8ccc8']                                   # below the rail: grey blue
WHI = ['#77746e', '#a8a598', '#cfcbb8', '#e8e4d0', '#faf6e6']                                   # old white paint
BLU = ['#1d3046', '#2f506c', '#457092', '#6f9cb2', '#b0ced2']                                   # the blue of the cupboard
FAL = ['#471b1a', '#7a2c26', '#a54433', '#cc6b4a', '#eaa67c']                                   # copper red
PIN = ['#3a2820', '#6c4c36', '#9a744e', '#c09a6a', '#dcbc8c', '#f2dcb2']                        # pine, waxed
TIL = ['#808a90', '#aeb8ba', '#d4dad4', '#eef0e8', '#ffffff']                                   # the stove's tiles
YEL = ['#6e4a18', '#a8761e', '#dca42c', '#f4c848', '#fce890']                                   # his jersey
LEF = ['#2c4034', '#4a6a4c', '#76986a', '#a8c08c']
WIC = ['#4c3424', '#7c5a3a', '#a9835a', '#cdaa7c', '#ead0a4']                                   # cane
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']
TWN = ['#3c3022', '#66543a', '#8f7a54', '#b9a478', '#dccca4']                                   # tarred twine
PAP = ['#a08c68', '#cdb98e', '#e8dab4', '#f8f0d6', '#fffcee']
WP, DP, DOOR, WIN = 12, 8, 6, (5.45,)
ROSE = ('..aa..', '.abba.', 'abccba', 'abcdba', '.abba.', '..aa..')


def bloom(c, x, y, q=FAL, leaf=LEF, s=1):
    """one painted flower with two strokes of leaf, as they're put on with a round brush"""
    stamp(c, x - 3, y - 3, ROSE, {'a': q[1], 'b': q[2], 'c': q[3], 'd': YEL[3]})
    for i in range(4 * s):
        c.px(x - 4 - i, y + 1 + i // 2, leaf[1]); c.px(x + 3 + i, y + 1 + i // 2, leaf[1]); i and i < 3 and (c.px(x - 4 - i, y + i // 2, leaf[2]), c.px(x + 3 + i, y + i // 2, leaf[2]))


# ---------------------------------------------------------------- along the back
def clock():
    """a clock from Mora with a round head, a waist and hips. It stopped at ten to two, and he left it. Canvas 46 x 124, foot (23, 116)"""
    w, h, F = 46, 124, 116
    c = Cv(w, h); ys, xs = grid(w, h)
    q = [(34, 12), (46, 7), (77, 15), (104, 10)]; half = np.zeros((h, w)) + 10
    for (a, b), (d, e) in zip(q, q[1:]):                                                                       # in at the waist, out at the hips, one easy line
        z = (ys >= a) & (ys <= d); half[z] = np.round((b + (e - b) * (1 - np.cos(np.pi * (ys - a) / (d - a))) / 2))[z]
    k = (np.abs(xs - 23) <= half) & (ys >= 34) & (ys <= 104); c.on(k, OUT); j = k & ~edge(k)
    c.on(j, WHI[2]); c.on(j & (xs - 23 < -half * .45), WHI[3]); c.on(j & (xs - 23 < -half * .78), WHI[4]); c.on(j & (xs - 23 > half * .5), WHI[1])
    e = k & ~((np.abs(xs - 23) <= half - 3)); c.on(j & (np.abs(np.abs(xs - 23) - half + 3.5) < .6) & (ys > 40) & (ys < 101), BLU[3])                                                          # a blue line down each hip
    c.r(6, 102, 40, F, OUT); c.r(7, 103, 39, F - 1, WHI[2]); c.r(7, 103, 39, 104, WHI[4]); c.r(7, 105, 8, F - 1, WHI[3]); c.r(37, 105, 39, F - 1, WHI[1]); c.r(7, F - 3, 39, F - 1, BLU[2]); c.r(7, F - 3, 39, F - 3, BLU[3])
    c.on(ell(w, h, 23, 23, 17.2, 16.4), OUT); c.on(ell(w, h, 23, 23, 16, 15.2), WHI[2]); c.on(ell(w, h, 21.6, 21.6, 13.8, 13), WHI[4]); c.on(ell(w, h, 23, 23, 16, 15.2) & (xs + ys > 58), WHI[1]); c.on(ell(w, h, 23, 23, 12.6, 12), OUT); c.on(ell(w, h, 23, 23, 11.6, 11), BRS[2]); c.on(ell(w, h, 23, 23, 11.6, 11) & (xs + ys < 38), BRS[3]); c.on(ell(w, h, 23, 23, 10, 9.4), '#f4eed8')   # the face
    for t in range(12):
        a = t * np.pi / 6; c.r(int(round(23 + 8.2 * np.sin(a))), int(round(23 - 7.7 * np.cos(a))), int(round(23 + 8.2 * np.sin(a))), int(round(23 - 7.7 * np.cos(a))) + (t % 3 == 0), IRN[1])
    for (a, n, t) in ((-55, 5, 1), (62, 8, 0)):                                                                   # its hands
        for d in range(n + 1):
            x, y = int(round(23 + d * np.sin(np.radians(a)))), int(round(23 - d * np.cos(np.radians(a)))); c.r(x, y, x + t, y + t, IRN[0])
    c.r(22, 22, 24, 24, BRS[1]); c.px(22, 22, BRS[3])
    P(c, [(14, 8), (18, 4), (22, 6), (23, 2), (25, 6), (28, 4), (32, 8), (28, 10), (18, 10)], BRS[2]); c.r(17, 7, 23, 7, BRS[3])                                                       # its crown
    c.on(ell(w, h, 23, 77, 7, 8), OUT); c.on(ell(w, h, 23, 77, 5.8, 6.8), '#2c2224'); c.r(23, 68, 23, 78, BRS[2]); disc(c, 23, 79, 3, 3, BRS[2], None); c.r(21, 77, 22, 78, BRS[3])                         # the glass, the weight hanging still
    bloom(c, 23, 58, BLU, BLU); bloom(c, 23, 95, FAL, LEF)
    return c


def boxbed():
    """a bed in a cupboard: white doors gone, a checked curtain, two pillows, his blanket. He sleeps sitting up, nearly. Canvas 100 x 120, foot (50, 112)"""
    w, h, F = 100, 120, 112
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(5, 14, 94, F, OUT); c.r(6, 15, 93, F - 1, WHI[2]); c.r(6, 15, 7, F - 1, WHI[4]); c.r(91, 15, 93, F - 1, WHI[1])
    k = poly(w, h, [(2, 15), (4, 9), (30, 8), (42, 3), (57, 3), (69, 8), (95, 9), (97, 15)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHI[3]); c.on(j & (ys < 9), WHI[4]); c.r(3, 14, 96, 17, OUT); c.r(4, 15, 95, 16, BLU[2]); c.r(4, 15, 95, 15, BLU[3]); bloom(c, 50, 9, FAL, LEF, 2)          # the cornice
    k = (np.abs(xs - 49.5) < 37) & (ys > 21) & (ys < 76) & ~((np.abs(xs - 49.5) > 33 - (ys < 24) * 4) & (ys < 27)); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#33262a'); c.on(j & (ys > 27) & (ys < 58), '#5a4644'); c.on(j & (ys > 27) & (ys < 31), '#443436')
    for x in range(20, 80, 10):                                                                               # boards at the back
        c.r(x, 27, x, 57, '#33262a'); c.r(x + 1, 31, x + 1, 57, '#6c5550')
    c.r(48, 38, 66, 41, OUT); c.r(49, 39, 65, 39, PIN[4]); c.r(49, 40, 65, 40, PIN[2]); c.r(51, 31, 54, 38, OUT); c.r(52, 32, 53, 37, FAL[2]); c.r(55, 33, 57, 38, OUT); c.r(56, 34, 56, 37, YEL[2]); c.r(60, 34, 64, 38, OUT); c.r(61, 35, 63, 37, WHI[3])       # a shelf at his head: two books, a glass
    c.r(13, 62, 40, 76, OUT); c.r(14, 63, 40, 75, WHI[2]); c.r(14, 63, 40, 64, WHI[4]); c.r(14, 71, 40, 75, WHI[1])                                             # the mattress
    k = poly(w, h, [(15, 58), (17, 47), (22, 44), (44, 44), (49, 47), (51, 58)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLU[3]); c.on(j & (ys < 47), BLU[4]); c.on(j & (xs % 5 == 2), WHI[3])                                         # two pillows: one in blue ticking against the end,
    k = poly(w, h, [(12, 61), (15, 54), (21, 51), (49, 51), (55, 54), (57, 61), (52, 66), (17, 66)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHI[3]); c.on(j & (ys < 54), WHI[4]); c.on(j & (ys > 62), WHI[1]); c.on(ell(w, h, 33, 57, 9, 3), WHI[2]); c.on(ell(w, h, 34, 58, 8, 2.2), WHI[3])     # one white and flat, a head's dent in it
    k = poly(w, h, [(34, 76), (36, 60), (50, 55), (74, 54), (86, 57), (86, 76)]) & (xs < 87); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLU[2]); c.on(j & (ys < 61), BLU[3])
    for u in range(38, 86, 9):                                                                               # the blanket: blue, with stripes his mother wove
        c.on(j & (xs >= u) & (xs < u + 3), WHI[3]); c.on(j & (xs == u + 1), FAL[2]); c.on(j & (xs >= u) & (xs < u + 3) & (ys > 68), WHI[1])
    c.on(poly(w, h, [(34, 66), (37, 59), (50, 54), (54, 55), (43, 62), (40, 70)]), OUT); c.on(poly(w, h, [(35, 65), (38, 60), (50, 55), (52, 56), (42, 61), (39, 68)]), WHI[4])               # the sheet turned back
    for (a, b, n) in ((13, 26, 1), (74, 86, -1)):                                                             # the curtain, drawn to both sides
        for y in range(25, 76):
            t = (y - 25) / 50.; s = 0 if y < 50 else (1, 2, 3, 4, 4, 5, 5, 5, 5, 4, 3, 2, 2, 1, 1)[min(14, y - 50)] if y < 65 else 1
            l, r = (a, b - s) if n > 0 else (a + s, b)
            c.r(l, y, r, y, OUT)
            for x in range(l + 1, r):
                u = (x - a) if n > 0 else (b - x); q = (u // 3 + (y + (0, 0, 1, 1, 1, 0, 0)[u % 7]) // 3) % 2; f = (u + int(t * 3)) % 7 == 5; c.px(x, y, FAL[1] if f and q else WHI[1] if f else FAL[2 if u % 7 < 4 else 1] if q else WHI[4 if u % 7 < 3 else 3])
        l, r = (a, b - 5) if n > 0 else (a + 5, b); c.r(l, 56, r, 58, OUT); c.r(l + 1, 57, r - 1, 57, BRS[3])
    c.r(12, 23, 87, 25, OUT); c.r(13, 24, 86, 24, BRS[3])
    c.r(9, 75, 90, F - 8, OUT); c.r(10, 76, 89, F - 9, WHI[3]); c.r(10, 76, 89, 78, PIN[4]); c.r(10, 76, 89, 76, PIN[5]); c.r(10, 79, 89, 79, PIN[1])                                       # the front, its edge worn to the wood
    for a in (14, 52):
        c.r(a, 82, a + 33, 100, OUT); c.r(a + 1, 83, a + 32, 99, BLU[3]); c.r(a + 1, 83, a + 32, 83, BLU[1]); c.r(a + 1, 83, a + 1, 99, BLU[1]); c.r(a + 2, 99, a + 32, 99, BLU[4]); bloom(c, a + 16, 91, FAL, LEF, 2); bloom(c, a + 6, 87, YEL, LEF, 0) if a < 40 else bloom(c, a + 27, 87, YEL, LEF, 0)
    c.r(3, F - 8, 96, F, OUT); c.r(4, F - 7, 95, F - 1, BLU[2]); c.r(4, F - 7, 95, F - 7, BLU[4]); c.r(4, F - 2, 95, F - 1, BLU[1])
    c.r(36, F - 6, 62, F, OUT); c.r(37, F - 5, 61, F - 1, PIN[3]); c.r(37, F - 5, 61, F - 5, PIN[5])                                                                                    # the step he climbs in by
    return c


def stove(lit=False):
    """the tiled stove: white, round, as tall as the room, a blue spray on every other tile, brass doors, a niche where the coffee keeps warm. Canvas 66 x 140, foot (33, 132)"""
    w, h, F = 66, 140, 132
    c = Cv(w, h); ys, xs = grid(w, h)
    E = (8, 13, 22, 33, 43, 52, 58)                                                                            # where the tiles meet, closer towards the sides: it is round
    c.r(7, 20, 58, F - 10, OUT)
    for i, (a, b) in enumerate(zip(E, E[1:])):
        for n, y in enumerate(range(22, F - 12, 13)):
            b1, y1 = b - 1, min(F - 12, y + 12); q = TIL[(3, 4, 3, 2, 2, 1)[i]]; c.r(a, y, b1, y1, q); c.r(a, y1, b1, y1, TIL[1 if i < 4 else 0]); c.r(b1, y, b1, y1, TIL[1 if i < 4 else 0]); i < 4 and c.r(a, y, b1 - 1, y, M(q, '#ffffff', .5))
            if (i + n) % 2 and 0 < i < 5:                                                                      # the spray
                x = (a + b) // 2; q = BLU[2] if i < 4 else BLU[1]
                stamp(c, x - 3, y + 2, ('..a.a..', '...a...', '.a.a.a.', '..aaa..', '...a...', '.a.a.a.', '..aaa..', '...a...') if i in (2, 3) else ('.a.', 'aaa', '.a.', 'a.a', 'aaa', '.a.', '.a.'), {'a': q})
    for (y, d, n) in ((10, 4, 10), (F - 14, 3, 6)):                                                            # the crown, the sill
        c.r(7 - d, y, 58 + d, y + n, OUT); c.r(8 - d, y + 1, 57 + d, y + n - 1, TIL[2]); c.r(8 - d, y + 1, 48, y + 2, TIL[4]); c.r(50, y + 1, 57 + d, y + n - 1, TIL[1]); c.r(8 - d, y + n - 1, 57 + d, y + n - 1, TIL[0]); c.r(8 - d, y + n // 2, 57 + d, y + n // 2, BLU[2])
    k = poly(w, h, [(14, 11), (18, 5), (28, 5), (33, 2), (38, 5), (48, 5), (52, 11)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, TIL[3]); c.on(j & (xs > 40), TIL[1]); bloom(c, 33, 8, BLU, BLU)
    c.r(3, F - 9, 62, F, OUT); c.r(4, F - 8, 61, F - 1, '#9a958c'); c.r(4, F - 8, 61, F - 7, '#c2bdb0'); c.r(4, F - 2, 61, F - 1, '#6c6863'); c.r(24, F - 6, 24, F - 1, '#6c6863'); c.r(44, F - 6, 44, F - 1, '#6c6863')
    k = rect(w, h, 21, 52, 44, 72) & ~((ys < 55) & ((xs < 24) | (xs > 41))); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#3a3436'); c.on(j & (ys > 69), TIL[1])                                      # the niche, the coffee pot in it
    k = poly(w, h, [(27, 70), (29, 60), (37, 60), (39, 70)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#b8683c'); c.on(j & (xs < 32), '#e09a62'); c.on(j & (xs > 35), '#84402a'); c.r(30, 57, 36, 60, OUT); c.r(31, 58, 35, 59, '#e09a62'); c.r(33, 56, 33, 56, OUT); c.r(24, 61, 27, 62, OUT); c.r(25, 62, 28, 64, '#b8683c'); c.r(39, 61, 41, 61, OUT); c.r(41, 61, 42, 67, OUT); c.r(39, 67, 41, 67, OUT)
    c.r(18, 86, 47, 110, OUT); c.r(19, 87, 46, 109, BRS[1]); c.r(19, 87, 46, 87, BRS[3])                                                                                                  # brass doors
    if lit:
        c.r(21, 89, 44, 107, '#5a1e14'); c.r(22, 96, 43, 107, '#b8401c')
        for (x, t) in ((24, 98), (28, 93), (32, 97), (36, 91), (40, 96)):
            c.r(x - 1, t + 3, x + 2, 106, '#ff9a3c'); c.r(x, t, x + 1, 106, '#ff9a3c'); c.r(x, t + 6, x + 1, 106, '#ffe28a')
        c.r(21, 104, 44, 107, '#6a3426'); c.r(23, 104, 32, 105, '#e8dcc4'); c.r(33, 105, 43, 106, '#c8b89c')
        for (a, b) in ((13, 18), (47, 52)):
            c.r(a, 86, b, 110, OUT); c.r(a + 1, 87, b - 1, 109, BRS[2]); c.r(a + 1, 87, a + 1, 109, BRS[3])
    else:
        for a in (20, 33):
            c.r(a, 89, a + 12, 107, BRS[2]); c.r(a, 89, a + 12, 89, BRS[3]); c.r(a, 89, a, 107, BRS[3]); c.r(a + 12, 90, a + 12, 107, BRS[0]); c.r(a + 3, 92, a + 9, 104, BRS[1]); c.r(a + 4, 93, a + 9, 104, BRS[2])
            for y in (95, 98, 101):
                c.r(a + 5, y, a + 8, y, BRS[0])
        disc(c, 30, 98, 1, 1, BRS[3]); disc(c, 36, 98, 1, 1, BRS[3])
    return c


def cupboard():
    """the kitchen cupboard, painted for a wedding in 1874: blue, a jar of flowers on each door. One door won't shut any more; behind it, tins, to the top. Canvas 92 x 118, foot (46, 110)"""
    w, h, F = 92, 118, 110
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(8, 12, 83, 66, OUT); c.r(9, 13, 82, 65, BLU[2]); c.r(9, 13, 10, 65, BLU[3]); c.r(80, 13, 82, 65, BLU[1])
    k = poly(w, h, [(4, 13), (6, 7), (32, 7), (40, 2), (51, 2), (59, 7), (85, 7), (87, 13)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, FAL[2]); c.on(j & (ys < 8), FAL[3]); c.on(j & (ys > 10), FAL[1]); c.r(5, 12, 86, 15, OUT); c.r(6, 13, 85, 14, YEL[2]); c.r(6, 13, 85, 13, YEL[4])
    stamp(c, 42, 5, ('.a..a.', 'abaaba', '.abba.', '..aa..'), {'a': WHI[4], 'b': YEL[3]})
    c.r(45, 18, 78, 62, OUT); c.r(46, 19, 77, 61, '#1c1a20')                                                       # inside: tins on three shelves
    for y in (32, 46, 60):
        for (x, b, n, t, q) in {32: ((54, 0, 6, 11, BLU), (61, 0, 6, 9, FAL), (68, 0, 9, 5, BLU), (68, 5, 9, 5, YEL)), 46: ((54, 0, 10, 5, FAL), (54, 5, 10, 5, BLU), (65, 0, 6, 8, YEL), (71, 0, 6, 11, BLU)), 60: ((54, 0, 6, 9, BLU), (60, 0, 6, 11, LEF), (67, 0, 10, 5, FAL), (67, 5, 9, 5, FAL))}[y]:      # sardines from every cannery there is
            c.r(x, y - b - t, x + n, y - b, OUT); e = 2 if t > 5 else 1; c.r(x + 1, y - b - t + 1, x + n - 1, y - b - 1, IRN[4]); c.r(x + 1, y - b - t + 1, x + n - 1, y - b - t + 1, IRN[5]); c.r(x + 1, y - b - 1, x + n - 1, y - b - 1, IRN[3]); c.r(x + 1, y - b - t + 1 + e, x + n - 1, y - b - 1 - e, q[2]); t > 5 and (c.r(x + 1, y - b - t + 3, x + 1, y - b - 3, q[3]), c.r(x + 2, y - b - t // 2, x + n - 2, y - b - t // 2, WHI[4]))
        c.r(46, y + 1, 77, y + 1, BLU[1])
    def door(a, y, W, H, q):                                                                                     # a panel with a jar of flowers
        c.r(a, y, a + W, y + H, OUT); c.r(a + 1, y + 1, a + W - 1, y + H - 1, BLU[2]); c.r(a + 1, y + 1, a + W - 1, y + 1, BLU[4]); c.r(a + 1, y + 1, a + 1, y + H - 1, BLU[3]); c.r(a + 4, y + 4, a + W - 4, y + H - 4, BLU[1]); c.r(a + 5, y + 5, a + W - 4, y + H - 4, WHI[3]); c.r(a + 5, y + H - 4, a + W - 4, y + H - 4, WHI[4])
        m, b = a + W // 2, y + H - 7
        if W > 16:
            c.r(m - 3, b - 5, m + 3, b + 1, BLU[1]); c.r(m - 2, b - 4, m + 2, b, BLU[3]); c.r(m, b - H // 2 - 2, m, b - 5, LEF[1]); bloom(c, m, b - H // 2 - 2, q[0], LEF, 1); bloom(c, m - 6, b - 10, q[1], LEF, 0); bloom(c, m + 7, b - 10, q[2], LEF, 0); c.px(m - 3, b - 7, LEF[1]); c.px(m + 3, b - 7, LEF[1]); c.px(m - 2, b - 6, LEF[1]); c.px(m + 2, b - 6, LEF[1])
    door(13, 18, 31, 44, (FAL, YEL, BLU))
    k = poly(w, h, [(45, 18), (54, 21), (54, 66), (45, 62)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLU[1]); c.on(j & (xs == 46), BLU[3]); c.r(48, 25, 51, 58, WHI[1]); c.r(48, 25, 48, 58, WHI[3]); c.r(49, 38, 51, 42, FAL[2]); c.r(49, 46, 50, 52, LEF[1]); c.r(52, 43, 53, 45, BRS[3])                 # the other door, ajar
    c.r(40, 38, 42, 42, OUT); c.r(41, 39, 41, 41, BRS[3])
    c.r(4, 64, 87, 70, OUT); c.r(5, 65, 86, 69, PIN[3]); c.r(5, 65, 86, 65, PIN[5]); c.r(5, 68, 86, 69, PIN[1])                                                                          # the board, wax and coffee rings
    c.r(6, 70, 85, F, OUT); c.r(7, 71, 84, F - 1, BLU[2]); c.r(7, 71, 8, F - 1, BLU[3]); c.r(82, 71, 84, F - 1, BLU[1]); c.r(7, F - 5, 84, F - 1, FAL[1]); c.r(7, F - 5, 84, F - 5, FAL[2])
    for a in (11, 47):
        c.r(a, 73, a + 33, 81, OUT); c.r(a + 1, 74, a + 32, 80, BLU[3]); c.r(a + 1, 74, a + 32, 74, BLU[4]); c.r(a + 1, 80, a + 32, 80, BLU[1]); disc(c, a + 16, 77, 1.4, 1.4, BRS[3])
    for a in (11, 47):                                                                                          # two low doors
        c.r(a, 82, a + 33, 103, OUT); c.r(a + 1, 83, a + 32, 102, BLU[2]); c.r(a + 1, 83, a + 32, 83, BLU[4]); c.r(a + 1, 83, a + 1, 102, BLU[3]); c.r(a + 4, 86, a + 29, 99, BLU[1]); c.r(a + 5, 87, a + 29, 99, WHI[3]); c.r(a + 5, 99, a + 29, 99, WHI[4]); bloom(c, a + 17, 92, YEL if a < 40 else FAL, LEF, 3)
    c.r(58, 57, 58, 57, OUT); k = ell(w, h, 24, 60, 8, 3.4) | rect(w, h, 19, 60, 29, 65); c.on(k, OUT); c.on(k & ~edge(k), FAL[2]); c.r(18, 59, 27, 59, FAL[4]); c.r(20, 62, 20, 63, FAL[3])            # a red bowl
    return c


def birch():
    """birch logs in a basket, their bark still on, no two of a length. Canvas 40 x 48, foot (20, 41)"""
    w, h, F = 40, 48, 41
    c = Cv(w, h); ys, xs = grid(w, h)
    for (b, x, t, n, T) in ((13, 11, 7, 3, ((12, 0, 2), (16, -2, 1))), (27, 31, 8, 3, ((14, -1, 1), (19, 0, 2))), (21, 22, 4, 4, ((9, -3, 2), (13, 0, 3), (17, -2, 0))), (8, 6, 13, 3, ((18, -1, 1),)), (16, 15, 11, 4, ((17, -3, 0), (20, 1, 3))), (31, 30, 15, 3, ((20, -2, 0),))):
        k = poly(w, h, [(x - n, t), (x + n, t), (b + n, 30), (b - n, 30)]); c.on(k, OUT); j = k & ~edge(k); m = x + (b - x) * (ys - t) / (30. - t)                                      # one log, standing or leaning
        c.on(j, WHI[3]); c.on(j & (xs < m - n + 2.4), WHI[4]); c.on(j & (xs > m + n - 2.4), WHI[1]); c.on(j & (ys > 20), WHI[1]); c.on(j & (ys > 21) & (xs > m), WHI[0])
        if b in (31, 8):                                                                                       # two of them split: the pale wood, bark down one side
            c.on(j, PIN[4]); c.on(j & (xs < m - n + 2.2), WHI[3]); c.on(j & (np.abs(xs - m + n - 2.8) < .5), PIN[2]); c.on(j & (np.abs(xs - m - 1.2) < .5) & (ys % 7 < 5), PIN[3]); c.on(j & (ys > 20), PIN[3]); T = ()
        for (y, l, r) in T:
            c.on(j & (ys == y) & (xs >= np.round(m) + l) & (xs <= np.round(m) + r), IRN[1])
        c.on(ell(w, h, x, t, n + .7, 2.7), OUT); c.on(ell(w, h, x, t, n - .4, 1.7), PIN[4]); c.on(ell(w, h, x - .6, t - .5, n - 1.6, .8), PIN[5]); c.px(x, t, PIN[2])                                    # its sawn end
    k = poly(w, h, [(3, 24), (36, 24), (33, F), (6, F)]); c.on(k, OUT); j = k & ~edge(k)
    v = ((xs - 4) // 5 + (ys - 25) // 4) % 2; c.on(j, WIC[2]); c.on(j & (v == 1), WIC[3]); c.on(j & (v == 0) & ((xs - 4) % 5 == 0), WIC[1]); c.on(j & (v == 1) & ((ys - 25) % 4 == 0), WIC[4]); c.on(j & (v == 1) & ((ys - 25) % 4 == 3), WIC[1]); c.on(j & (xs > 30) & (v == 1), WIC[2])
    c.r(2, 22, 37, 26, OUT); c.r(3, 23, 36, 25, WIC[2]); c.r(3, 23, 36, 23, WIC[4])
    for x in range(5, 36, 4):
        c.px(x, 24, WIC[1]); c.px(x + 1, 25, WIC[1])
    return c


# ---------------------------------------------------------------- the floor
def wicker():
    """his chair, a tub of cane, side on to the window: a red cushion with a hollow in it, his grey rug over the arm. Canvas 66 x 72, foot (33, 63)"""
    w, h, F = 66, 72, 63
    c = Cv(w, h); ys, xs = grid(w, h)
    def weave(z, dark):                                                                                       # strands of three over strands of three
        v = ((xs // 4) + (ys // 4)) % 2 == 0; a = 1 if dark else 2; c.on(z, WIC[a]); c.on(z & v & (ys % 4 < 2), WIC[a + 1]); c.on(z & v & (ys % 4 == 0) & (not dark), WIC[4]); c.on(z & ~v & (xs % 4 == 0), WIC[a + 1]); c.on(z & (xs % 4 == 3) & ~v, WIC[a - 1]); c.on(z & v & (ys % 4 == 3), WIC[a - 1])
    def rim(pts, q=3):                                                                                        # a bound edge, thick as a thumb
        for (a, b) in zip(pts, pts[1:]):
            bar(c, a, b, 3, WIC[q], WIC[4], WIC[1])
    for x in (17, 50):
        c.r(x, 50, x + 4, F - 5, OUT); c.r(x + 1, 50, x + 3, F - 6, WIC[1])                                          # the far legs
    k = poly(w, h, [(26, 26), (54, 25), (57, 28), (57, 42), (26, 42)]); c.on(k, OUT); weave(k & ~edge(k), True); rim([(27, 25), (55, 24)])                                               # the far arm, its inside in the shade
    b = poly(w, h, [(5, 46), (5, 18), (9, 8), (16, 3), (24, 4), (30, 10), (32, 21), (32, 42), (22, 50)]); c.on(b, OUT); j = b & ~edge(b); weave(j, False); c.on(j & (xs > 27) & (((xs // 4) + (ys // 4)) % 2 == 1), WIC[1])      # the back, bent round him
    r = b & ~poly(w, h, [(9, 50), (9, 19), (12, 11), (17, 7), (23, 8), (27, 12), (28, 22), (28, 50)]); c.on(r & ~edge(b), WIC[3]); c.on(r & ~edge(b) & ((xs + ys) % 5 == 0), WIC[1]); c.on(r & ~edge(b) & (xs + ys < 32), WIC[4]); c.on(edge(b & ~r) & ~r & (ys < 48), WIC[0])
    k = poly(w, h, [(22, 35), (30, 31), (56, 31), (60, 35), (58, 46), (22, 48)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, FAL[2]); c.on(j & (ys < 39), FAL[3]); c.on(j & (ys < 33), FAL[4]); c.on(ell(w, h, 41, 36, 8, 1.7), FAL[2]); c.r(41, 36, 42, 36, YEL[3])                # the cushion, a button in its hollow
    c.r(54, 42, 59, F, OUT); c.r(55, 43, 58, F - 1, WIC[2]); c.r(55, 43, 55, F - 1, WIC[4]); c.r(58, 43, 58, F - 1, WIC[1]); c.r(7, 48, 12, F, OUT); c.r(8, 49, 11, F - 1, WIC[2]); c.r(8, 49, 8, F - 1, WIC[4])            # the near legs
    k = poly(w, h, [(7, 42), (57, 42), (55, 57), (9, 57)]); c.on(k, OUT); weave(k & ~edge(k), False); rim([(8, 41), (55, 41)]); c.on(ell(w, h, 57, 42, 3.6, 3.4), OUT); c.on(ell(w, h, 57, 42, 2.4, 2.2), WIC[3]); c.px(56, 41, WIC[4]); c.px(57, 42, WIC[1])       # the near arm, rolled at its end
    c.r(8, 56, 56, 59, OUT); c.r(9, 57, 55, 58, WIC[3]); c.r(9, 58, 55, 58, WIC[1])
    k = poly(w, h, [(32, 38), (47, 38), (49, 42), (49, 53), (30, 53), (30, 42)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#77797c'); c.on(j & (ys < 42), '#a4a6a4'); c.on(j & (xs > 45) & (ys > 41), '#5c5e64')                                  # the rug, over the arm
    for y in (44, 49):
        c.on(j & (ys == y), FAL[2]); c.on(j & (ys == y + 1), '#c8c6ba')
    for x in range(31, 49, 2):                                                                                 # its fringe, against the cane
        c.r(x, 53, x, 55, '#a4a6a4'); c.r(x + 1, 54, x + 1, 55, OUT)
    return c


def table(lit=False):
    """a drop leaf table, scrubbed: the letter to his brother, begun again; his cup, the end of a rye loaf, the lamp. Canvas 92 x 84, foot (46, 76)"""
    w, h, F = 92, 84, 76
    c = Cv(w, h); ys, xs = grid(w, h)
    for (x, q) in ((22, 1), (64, 1)):                                                                            # the far legs
        c.r(x, 50, x + 4, F - 8, OUT); c.r(x + 1, 50, x + 3, F - 9, BLU[q])
    for x in (14, 72):                                                                                          # turned legs, blue
        c.r(x, 50, x + 5, 56, OUT); c.r(x + 1, 50, x + 4, 55, BLU[2]); c.on(ell(w, h, x + 2.5, 61, 3.6, 5), OUT); c.on(ell(w, h, x + 2.5, 61, 2.5, 4), BLU[2]); c.r(x + 1, 59, x + 1, 62, BLU[4]); c.r(x + 1, 65, x + 4, F, OUT); c.r(x + 2, 65, x + 3, F - 1, BLU[2]); c.r(x + 1, 51, x + 1, 55, BLU[4]); c.r(x, F - 3, x + 5, F, OUT); c.r(x + 1, F - 2, x + 4, F - 1, BLU[2])
    P(c, [(10, 24), (81, 24), (87, 44), (4, 44)], PIN[4]); k = poly(w, h, [(10, 24), (81, 24), (87, 44), (4, 44)]); grain(c, k & ~edge(k), PIN[3], 26, 9, (6, 18)); c.r(12, 25, 80, 25, PIN[5])
    c.on(edge(k), OUT); c.r(4, 43, 87, 52, OUT); c.r(5, 44, 86, 46, PIN[3]); c.r(5, 44, 86, 44, PIN[5]); c.r(8, 47, 83, 51, BLU[2]); c.r(8, 47, 83, 47, BLU[1]); c.r(8, 51, 83, 51, BLU[1]); c.r(38, 47, 53, 51, OUT); c.r(39, 48, 52, 50, BLU[3]); c.r(45, 49, 46, 49, BRS[3])                               # a drawer
    P(c, [(30, 31), (45, 30), (47, 42), (30, 43)], PAP[2]); P(c, [(35, 29), (50, 29), (53, 41), (36, 41)], PAP[4])                                                         # the letter
    for i, (a, b) in enumerate(((38, 43), (39, 48), (39, 47), (39, 49), (40, 45))):
        c.r(a, 31 + i * 2, b, 31 + i * 2, BLU[2])
    bar(c, (47, 40), (55, 34), 1, IRN[2]); c.px(46, 40, IRN[0]); c.r(56, 31, 62, 38, OUT); c.r(57, 33, 61, 37, BLU[1]); c.r(57, 33, 57, 37, BLU[3]); c.r(58, 31, 60, 32, IRN[4])                             # pen and ink
    k = ell(w, h, 20, 36, 9.6, 5.6) | rect(w, h, 11, 36, 27, 40); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#8a5630'); c.on(j & (ys < 36), '#a86c3c'); c.on(j & (ys < 33) & (xs < 22), '#c88c54'); c.on(j & (ys > 38), '#643a22')                   # a rye loaf, slashed, its cut end to the lamp
    for x in (14, 18, 22):
        c.px(x + 1, 32 + (x == 14), '#f0d8a8'); c.px(x, 33 + (x == 14), '#f0d8a8'); c.px(x, 34 + (x == 14), '#e0bc84')
    c.on(ell(w, h, 27, 37, 3, 3.6), OUT); c.on(ell(w, h, 27, 37, 1.9, 2.6), '#e0bc84'); c.px(27, 37, '#c89a5a')
    c.r(64, 34, 72, 42, OUT); c.r(65, 35, 71, 41, WHI[3]); c.r(65, 35, 66, 41, WHI[4]); c.r(70, 36, 71, 41, WHI[1]); c.r(65, 38, 71, 38, BLU[2]); c.r(65, 35, 71, 35, '#4a2c20'); c.r(72, 36, 74, 40, OUT); c.r(72, 37, 73, 39, WHI[2])                              # his cup
    x = 26; c.r(x - 6, 30, x + 6, 33, OUT); c.r(x - 5, 31, x + 5, 32, BRS[2]); c.r(x - 5, 31, x, 31, BRS[3]); c.r(x - 2, 24, x + 2, 30, OUT); c.r(x - 1, 24, x + 1, 30, BRS[2]); c.r(x - 1, 24, x - 1, 30, BRS[3])                                                       # the lamp: brass, a white globe
    c.on(ell(w, h, x, 22, 5.4, 3.4), OUT); c.on(ell(w, h, x, 22, 4.2, 2.3), FAL[2]); c.r(x - 3, 21, x, 21, FAL[4]); c.on(ell(w, h, x, 13, 8, 7.4), OUT); c.on(ell(w, h, x, 13, 6.8, 6.2), '#ffe9a8' if lit else WHI[3]); c.on(ell(w, h, x - 1.4, 11.6, 4, 3.6), '#fffbe6' if lit else WHI[4]); not lit and c.on(ell(w, h, x, 13, 6.8, 6.2) & (xs + ys > x + 19), WHI[1]); c.r(x - 2, 2, x + 2, 7, OUT); c.r(x - 1, 2, x + 1, 7, '#fff6d8' if lit else '#cfdcd8'); c.r(x - 2, 2, x + 2, 2, OUT)
    return c


def chair():
    """a stick chair, red, pushed back from the table; it faces west. Canvas 44 x 64, foot (21, 56)"""
    w, h, F = 44, 64, 56
    c = Cv(w, h); ys, xs = grid(w, h)
    def leg(x, a, b, i, lit=0):                                                                                # 3 px of turned wood, lit on the left
        c.r(x - 1, a, x + 3, b, OUT); c.r(x, a + 1, x + 2, b - 1, FAL[i]); lit and (c.r(x, a + 1, x, b - 1, FAL[lit]), c.r(x + 2, a + 1, x + 2, b - 1, FAL[i - 1]))
    leg(24, 9, 35, 2, 3); leg(24, 43, F - 7, 1); leg(8, 41, F - 7, 1); c.r(11, F - 14, 23, F - 12, OUT); c.r(11, F - 13, 23, F - 13, FAL[1])                                        # the far post, the far legs
    for x in (29, 31):                                                                                         # the sticks, from the rail down into the seat
        t = 13 + (x - 24) * 8 // 10; c.r(x - 1, t, x + 1, t + 27, OUT)
    for x in (29, 31):
        t = 13 + (x - 24) * 8 // 10; c.r(x, t, x, t + 26, FAL[3])
    P(c, [(35, 43), (26, 33), (3, 33), (8, 43)], FAL[3]); k = poly(w, h, [(35, 43), (26, 33), (3, 33), (8, 43)]); k &= ~edge(k); c.on(k & (ys < 36), FAL[4]); c.on(ell(w, h, 18, 38.6, 8, 2.4) & k, FAL[2]); c.on(ell(w, h, 18.6, 39.3, 7, 1.7) & k, FAL[3])               # the seat, scooped
    P(c, [(3, 33), (8, 43), (8, 48), (3, 38)], FAL[4]); c.r(8, 43, 36, 48, OUT); c.r(9, 44, 35, 47, FAL[2]); c.r(9, 44, 35, 44, FAL[4]); c.r(9, 47, 35, 47, FAL[1])
    leg(34, 17, 44, 2, 4); leg(34, 48, F, 2, 4); leg(10, 48, F, 2, 4); c.r(13, 51, 33, 53, OUT); c.r(13, 52, 33, 52, FAL[3])                                                              # the near post, the near legs, a rung
    for x in range(21, 40):                                                                                    # the rail over them: a board, a little higher in the middle
        y = 3 + int(round((x - 21) * 8 / 18.)); y -= 1 if 25 < x < 35 else 0
        c.r(x, y, x, y + 8, OUT)
        if 21 < x < 39:
            c.r(x, y + 1, x, y + 7, FAL[2]); c.r(x, y + 1, x, y + 1, FAL[4]); c.r(x, y + 2, x, y + 3, FAL[3]); c.r(x, y + 7, x, y + 7, FAL[1])
    bloom(c, 30, 10, YEL, LEF, 0)
    return c


def horse():
    """a clothes horse by the stove: his other yellow jersey, hung out by the arms, and the socks he knits himself. Canvas 82 x 84, foot (41, 76)"""
    w, h, F = 82, 84, 76
    c = Cv(w, h); ys, xs = grid(w, h)
    for (a, b) in ((14, 6), (68, 76)):
        bar(c, (a, 8), (2 * a - b, F - 7), 2, PIN[1], PIN[2]); bar(c, (a, 8), (b, F), 3, PIN[3], PIN[5], PIN[2])
    c.r(8, 60, 74, 63, OUT); c.r(9, 61, 73, 62, PIN[3]); c.r(9, 61, 73, 61, PIN[4])
    k = poly(w, h, [(24, 12), (43, 12), (49, 15), (55, 41), (48, 44), (44, 31), (45, 55), (21, 55), (22, 31), (18, 44), (11, 41), (17, 15)]); c.on(k, OUT); j = k & ~edge(k)                                                # the jersey
    c.on(j, YEL[2]); c.on(j & (xs < 28), YEL[3]); c.on(j & (xs > 41), YEL[1])
    for x in range(23, 46, 4):                                                                                 # a cable down the front, ribs beside it
        c.on(j & (xs == x) & (ys > 20) & (ys < 50) & (np.abs(xs - 33) > 3), YEL[1])
    for y in range(20, 50):
        d = (0, 1, 2, 2, 1, 0)[y % 6]; c.px(32 + d, y, YEL[4]); c.px(35 - d, y, YEL[1]); c.px(31, y, YEL[1]); c.px(36, y, YEL[1])
    c.on(j & (ys > 50) & (xs > 20) & (xs < 46), YEL[2]); c.on(j & (ys > 50) & (xs > 20) & (xs < 46) & (xs % 2 == 0), YEL[1]); c.on(j & (ys == 50) & (xs > 20) & (xs < 46), YEL[0]); c.on(j & (ys > 37) & ((xs < 21) | (xs > 45)), YEL[2]); c.on(j & (ys > 37) & ((xs < 21) | (xs > 45)) & (xs % 2 == 0), YEL[1]); c.on(j & (ys == 37) & ((xs < 21) | (xs > 45)), YEL[0])
    c.r(26, 8, 41, 15, OUT); c.r(27, 9, 40, 14, YEL[2]); c.r(27, 9, 40, 9, YEL[4])
    for x in range(28, 41, 2):
        c.r(x, 10, x, 14, YEL[1])
    c.r(12, 5, 72, 9, OUT); c.r(13, 6, 71, 8, PIN[3]); c.r(13, 6, 71, 6, PIN[5]); c.r(13, 8, 71, 8, PIN[1])                                                                                    # the rail over it, two pegs
    for x in (22, 44):
        c.r(x, 3, x + 3, 13, OUT); c.r(x + 1, 4, x + 2, 12, PIN[4]); c.r(x + 1, 9, x + 2, 9, IRN[2])
    for (x, q, n) in ((56, FAL, 0), (65, BLU, 2)):                                                               # socks, one pair, two colours
        k = poly(w, h, [(x, 8), (x + 6, 8), (x + 6, 24 + n), (x + 10, 28 + n), (x + 8, 32 + n), (x + 1, 30 + n), (x, 26 + n)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHI[3]); c.on(j & (ys % 5 < 2), q[2]); c.on(j & (ys > 26 + n), q[2]); c.on(j & (xs == x + 1), WHI[4]); c.on(j & (ys < 12), q[2])
    return c


def wash():
    """the washstand: a basin let into the board, the jug, a glass on two posts turned down so that it shows the floor, a striped towel. Canvas 62 x 96, foot (31, 88)"""
    w, h, F = 62, 96, 88
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (13, 45):
        c.r(x, 6, x + 4, 50, OUT); c.r(x + 1, 7, x + 3, 50, WHI[2]); c.r(x + 1, 7, x + 1, 50, WHI[4]); disc(c, x + 2, 5, 2, 2, BRS[2])
    k = ell(w, h, 31, 22, 11.4, 14); c.on(k, OUT); c.on(ell(w, h, 31, 22, 10.2, 12.8), PIN[3]); c.on(ell(w, h, 31, 22, 10.2, 12.8) & (xs + ys < 44), PIN[4]); c.on(ell(w, h, 31, 22, 7.8, 10.2), OUT); c.on(ell(w, h, 31, 22, 6.9, 9.3), '#8fa4a6'); g = ell(w, h, 31, 22, 6.9, 9.3); c.on(g & (ys > 22), '#7a7468'); c.on(g & (ys > 26), '#8f8070'); c.on(g & (np.abs(xs + ys - 48) < 2), '#c8d8d4'); c.r(18, 21, 20, 23, BRS[2]); c.r(42, 21, 44, 23, BRS[2])     # the glass
    c.r(6, 48, 55, 56, OUT); P(c, [(9, 46), (52, 46), (56, 55), (5, 55)], PIN[4]); c.r(10, 47, 51, 47, PIN[5]); c.r(5, 54, 56, 60, OUT); c.r(6, 55, 55, 59, WHI[2]); c.r(6, 55, 55, 55, WHI[4])
    c.on(ell(w, h, 26, 49, 14.4, 5.2), OUT); c.on(ell(w, h, 26, 48.6, 13.2, 4.2), WHI[4]); c.on(ell(w, h, 26, 49.2, 11, 3), BLU[2]); c.on(ell(w, h, 26, 49.8, 10, 2.3), '#a8c4c8'); c.r(20, 49, 26, 49, '#e4f0ee')                                                          # the basin, water in it
    k = poly(w, h, [(43, 51), (41, 43), (44, 36), (43, 31), (53, 31), (52, 36), (55, 43), (53, 51)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHI[3]); c.on(j & (xs < 46), WHI[4]); c.on(j & (xs > 51), WHI[1]); c.r(43, 33, 53, 33, BLU[2]); c.on(j & (ys == 48), BLU[2]); bloom(c, 48, 43, BLU, BLU, 0); P(c, [(40, 30), (45, 30), (45, 33), (42, 34)], WHI[4])     # the jug
    for x in (7, 50):
        c.r(x, 60, x + 4, F, OUT); c.r(x + 1, 60, x + 3, F - 1, WHI[2]); c.r(x + 1, 60, x + 1, F - 1, WHI[4])
    c.r(8, 76, 53, 80, OUT); c.r(9, 77, 52, 79, WHI[2]); c.r(9, 77, 52, 77, WHI[4])
    c.on((np.hypot((xs - 25) / 9., (ys - 68) / 7.) < 1.05) & (np.hypot((xs - 25) / 9., (ys - 68) / 7.) > .88) & (ys < 68), OUT); k = poly(w, h, [(16, 67), (34, 67), (31, 77), (19, 77)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHI[3]); c.on(j & (xs < 20), WHI[4]); c.on(j & (xs > 29), WHI[1]); c.r(15, 66, 35, 69, OUT); c.r(16, 67, 34, 68, BLU[2]); c.r(16, 67, 26, 67, BLU[4])                                                                             # a can for hot water
    k = rect(w, h, 37, 59, 48, 78); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHI[3]); c.on(j & (xs == 38), WHI[4]); c.on(j & (ys % 6 < 2), FAL[2]); c.on(j & (xs == 47), WHI[1])                                                                             # the towel
    for x in range(38, 48, 2):
        c.px(x, 79, WHI[2])
    return c


def _bed(rods):
    """the other bed: his brother's, white, its blanket tucked in tight. He keeps two rods on it, so that it's a shelf and not a bed. Canvas 122 x 78, foot (60, 70)"""
    w, h, F = 122, 78, 70
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(10, 54, 110, 63, OUT); c.r(11, 55, 109, 62, WHI[2]); c.r(11, 55, 109, 55, WHI[3]); c.r(11, 61, 109, 62, WHI[1])                                                                       # the side rail
    c.r(10, 26, 110, 58, OUT); c.r(11, 27, 109, 57, WHI[3]); c.r(11, 50, 109, 57, WHI[2]); c.r(11, 56, 109, 57, WHI[1])                                                                       # the mattress: its top, its side
    k = poly(w, h, [(14, 32), (16, 29), (31, 29), (34, 32), (34, 46), (31, 49), (16, 49), (14, 46)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHI[4]); c.on(j & (ys > 45), WHI[2]); c.on(j & (xs > 31), WHI[2]); c.on(ell(w, h, 24, 39, 6, 6), WHI[3]); c.r(17, 30, 30, 30, '#ffffff'); c.r(18, 47, 30, 47, BLU[4])      # the pillow, plump: no head on it for years
    c.r(38, 25, 110, 60, OUT); c.r(39, 26, 109, 59, BLU[2]); c.r(39, 26, 109, 49, BLU[3]); c.r(39, 26, 109, 27, BLU[4]); c.r(39, 50, 109, 50, BLU[1]); c.r(39, 58, 109, 59, BLU[1])                                      # the blanket, over the edge and down
    for x in (52, 94):
        c.r(x, 26, x + 6, 49, WHI[3]); c.r(x, 50, x + 6, 59, WHI[1]); c.r(x + 2, 26, x + 4, 49, FAL[3]); c.r(x + 2, 50, x + 4, 59, FAL[1])
    c.r(36, 25, 43, 60, OUT); c.r(37, 26, 42, 49, WHI[4]); c.r(37, 50, 42, 59, WHI[2]); c.r(42, 26, 42, 59, WHI[1])                                                                          # the sheet turned down over it
    for (x, t, n) in ((4, 6, 34), (109, 16, 42)):                                                                   # head and foot, seen from the side: the board's top runs back to the wall
        c.r(x, t, x + 7, F, OUT); c.r(x + 1, t + 1, x + 6, n, WHI[4]); c.r(x + 5, t + 1, x + 6, n, WHI[2]); c.r(x + 1, n + 1, x + 6, F - 1, WHI[3]); c.r(x + 1, n + 1, x + 1, F - 1, WHI[4]); c.r(x + 6, n + 1, x + 6, F - 1, WHI[1]); c.r(x + 1, n, x + 6, n, WHI[1])
        for y in (t + 1, n + 2):
            disc(c, x + 3.5, y, 3.2, 3, BLU[2]); c.r(x + 2, y - 2, x + 3, y - 1, BLU[4])
        c.r(x + 1, F - 6, x + 6, F - 5, BLU[2])
    if rods:                                                                                                    # two of them, side by side, clear of the foot
        for (y, q, g) in ((33, YEL, BRS), (43, FAL, IRN[2:])):
            c.r(46, y, 107, y + 2, OUT); c.r(47, y + 1, 106, y + 1, q[3]); c.r(46, y - 1, 60, y + 3, OUT); c.r(47, y, 59, y + 2, WIC[3]); c.r(47, y, 59, y, WIC[4]); c.r(47, y + 2, 59, y + 2, WIC[1]); c.r(50, y, 50, y + 2, WIC[1]); c.r(60, y, 62, y + 2, g[1])
            disc(c, 67, y + 4, 4, 3.8, g[2]); c.on(ell(w, h, 66, y + 3, 2, 1.8), g[3]); c.r(67, y + 4, 67, y + 4, OUT); c.r(71, y + 4, 74, y + 4, OUT); c.r(74, y + 3, 75, y + 5, OUT); c.px(74, y + 4, WIC[4])                                 # the reel, its handle
            for x in (84, 96, 105):
                c.r(x, y + 2, x + 2, y + 4, OUT); c.px(x + 1, y + 3, IRN[5])
    else:
        P(c, [(66, 34), (84, 32), (87, 43), (69, 45)], YEL[2]); c.r(68, 35, 82, 35, YEL[4]); c.r(70, 40, 85, 40, YEL[1]); c.r(75, 33, 78, 36, YEL[1])                                                  # a yellow jersey, folded
    return c


def loom():
    """a net on its rail, being mended: tarred twine, corks along the top, leads along the foot, and a hole he's half closed in new white cord. Canvas 122 x 82, foot (61, 74)"""
    w, h, F = 122, 82, 74
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (10, 108):                                                                                         # two forked posts on feet
        c.r(x - 7, F - 4, x + 10, F, OUT); c.r(x - 6, F - 3, x + 9, F - 1, PIN[2]); c.r(x - 6, F - 3, x + 9, F - 3, PIN[4]); c.r(x, 12, x + 4, F - 3, OUT); c.r(x + 1, 13, x + 3, F - 4, PIN[3]); c.r(x + 1, 13, x + 1, F - 4, PIN[5]); c.r(x + 3, 13, x + 3, F - 4, PIN[1])
        bar(c, (x + 1, 13), (x - 3, 5), 2, PIN[3], PIN[5]); bar(c, (x + 2, 13), (x + 6, 5), 2, PIN[2], PIN[3])
    top = 14 + 5.5 * np.sin(np.clip((xs - 14) / 94., 0, 1) * np.pi * 2.) ** 2; bot = 61 + 3 * np.sin((xs - 14) / 94. * np.pi * 3)
    k = (xs > 14) & (xs < 108) & (ys > top) & (ys < bot)
    p, q = (xs + ys) % 8 == 0, (xs - ys) % 8 == 4; L = p | q; kn = p & q                                          # meshes a hand's breadth wide
    c.on(k & (np.roll(L, 1, 0)) & ~L, TWN[0]); c.on(k & L, TWN[2]); c.on(k & L & (xs < 46), TWN[3]); c.on(k & kn, TWN[4])
    d = np.abs(xs - 66) + np.abs(ys - 38); new = (d <= 16) & ~((xs - ys > 28) & (xs + ys > 112)); gap = (d < 16) & ~new; white = (TWN[2], '#cbbf9c', '#dfd6b8')                  # and a lozenge of it new, in white cord, all but the last corner
    e = new & ~(np.roll(new, 1, 0) & np.roll(new, -1, 0) & np.roll(new, 1, 1) & np.roll(new, -1, 1)); o = (np.roll(new, 1, 0) | np.roll(new, -1, 0) | np.roll(new, 1, 1) | np.roll(new, -1, 1)) & ~new
    for z in (new, gap):
        c.a[z & k] = 0; c.m[z & k] = False
    c.on(o | (new & (d == 14)), OUT); c.on(new & np.roll(L, 1, 0) & ~L, OUT); c.on(new & L, white[1]); c.on(new & (d >= 15), white[1]); c.on(e, white[1]); c.on(new & kn, white[2]); c.on(e & ((xs + ys * 3) % 6 == 0), white[0])
    for x in range(15, 108):                                                                                    # the head rope with its corks, the foot rope with its leads
        y = int(round(14 + 5.5 * np.sin((x - 14) / 94. * np.pi * 2) ** 2)); c.r(x, y - 1, x, y + 1, OUT); c.px(x, y, TWN[3]); z = int(round(61 + 3 * np.sin((x - 14) / 94. * np.pi * 3))); c.r(x, z - 1, x, z + 1, OUT); c.px(x, z, TWN[2])
    for x in range(20, 106, 12):
        y = int(round(14 + 5.5 * np.sin((x - 14) / 94. * np.pi * 2) ** 2)); c.on(ell(w, h, x, y, 4.6, 3.8), OUT); c.on(ell(w, h, x, y, 3.5, 2.7), WIC[2]); c.on(ell(w, h, x - .6, y - .7, 2.4, 1.6), WIC[4]); c.r(x, y - 2, x, y + 2, WIC[1])
        z = int(round(61 + 3 * np.sin((x - 14) / 94. * np.pi * 3))); c.r(x - 2, z - 1, x + 3, z + 2, OUT); c.r(x - 1, z, x + 2, z + 1, IRN[4]); c.r(x - 1, z, x + 2, z, IRN[5])
    c.r(4, 3, 117, 8, OUT); c.r(5, 4, 116, 7, PIN[3]); c.r(5, 4, 116, 4, PIN[5]); c.r(5, 7, 116, 7, PIN[1])                                                                                   # the rail
    for x in (16, 38, 61, 84, 105):
        y = int(round(14 + 5.5 * np.sin((x - 14) / 94. * np.pi * 2) ** 2)); c.r(x, 3, x + 1, y, OUT); c.px(x, 4, TWN[4]); c.r(x, 5, x, y - 1, TWN[3])
    for (x, y) in ((67, 39), (68, 40), (69, 42), (69, 43), (70, 45), (70, 46), (71, 47)):                               # the cord goes on into his needle, which hangs by it
        c.r(x - 1, y - 1, x + 1, y + 1, OUT)
    for (x, y) in ((67, 39), (68, 40), (69, 41), (69, 42), (69, 43), (70, 44), (70, 45), (70, 46), (71, 47)):
        c.px(x, y, white[2])
    stamp(c, 68, 46, ('..OOO..', '.OabbO.', '.OabbO.', 'OawwwbO', 'OabbbbO', 'OawwwbO', 'OabbbbO', 'OawwwbO', '.OabbO.', '.OabO..', '..OO...'), {'O': OUT, 'a': PIN[5], 'b': PIN[3], 'w': white[1]})
    return c


def stool():
    """what he sits on to do it: three legs, a ball of twine on the seat, its end hanging. Canvas 38 x 46, foot (19, 39)"""
    w, h, F = 38, 46, 39
    c = Cv(w, h); ys, xs = grid(w, h)
    P(c, [(17, 24), (21, 24), (21, F - 5), (17, F - 5)], PIN[1])
    for (a, b) in ((8, 5), (28, 31)):
        P(c, [(a, 24), (a + 4, 24), (b + 3, F), (b - 1, F)], PIN[2 if a > 20 else 3]); c.r(a + 1, 25, a + 1, 30, PIN[4])
    c.on(ell(w, h, 19, 24.5, 15.4, 5.4), OUT); c.on(ell(w, h, 19, 24.5, 14.2, 4.3), PIN[2]); c.on(ell(w, h, 19, 21.5, 15.4, 5.4), OUT); c.on(ell(w, h, 19, 21.5, 14.2, 4.3), PIN[4]); c.on(ell(w, h, 11, 20.4, 5, 2), PIN[5]); c.on(ell(w, h, 21, 22.6, 10, 2.2), PIN[2])
    X, Y, R = 19, 12, 9.6; u, v = xs - X, ys - Y; c.on(ell(w, h, X, Y, R + 1.2, R + 1), OUT); k = ell(w, h, X, Y, R, R - .2)                                                               # the ball: wound first one way, then the other
    s = np.clip((u + v * 1.1) / (R * 1.5), -1, 1); tone = lambda m, l, q: c.on(k & m & l, q)
    belt = np.abs(v - u * .3 - u * u * .035) < 3.6; up = ~belt & (v < u * .3 + u * u * .035); lo = ~belt & ~up
    for (m, f) in ((belt, np.round(v - u * .3 - u * u * .035)), (up, np.round(u * .75 + v * .75)), (lo, np.round(u * .8 - v * .6))):
        c.on(k & m, TWN[3]); c.on(k & m & (s < -.28), TWN[4]); c.on(k & m & (s > .35), TWN[2]); c.on(k & m & (f % 3 == 0), TWN[2]); c.on(k & m & (f % 3 == 0) & (s > .35), TWN[1])
    c.on(k & belt & (np.roll(up, 1, 0) | np.roll(lo, -1, 0)), TWN[1])
    for (x, y) in ((27, 17), (28, 18), (29, 19), (30, 20), (31, 21), (32, 22), (33, 23), (33, 24), (33, 25), (33, 26), (32, 27), (32, 28), (32, 29), (33, 30), (33, 31)):                         # its loose end
        c.r(x - 1, y - (x < 32), x + 1, y + 1, OUT)
    for (x, y) in ((27, 17), (28, 18), (29, 19), (30, 20), (31, 21), (32, 22), (33, 23), (33, 24), (33, 25), (33, 26), (32, 27), (32, 28), (32, 29), (33, 30), (33, 31)):
        c.px(x, y, TWN[4])
    return c


def chest():
    """the chest they came over with, domed, blue, roses on it; on the lid a toy boat that floats. Canvas 84 x 74, foot (42, 66)"""
    w, h, F = 84, 74, 66
    c = Cv(w, h); ys, xs = grid(w, h)
    k = rect(w, h, 6, 32, 77, F) ; c.on(k, OUT); c.r(7, 33, 76, F - 1, LEF[0]); c.r(7, 44, 76, F - 1, '#3f6158'); c.r(7, 44, 8, F - 1, '#6d9080'); c.r(74, 44, 76, F - 1, '#2a443e')
    k = ((np.abs(xs - 41.5) < 37.5) & (ys >= 24 + ((xs - 41.5) / 37.) ** 4 * 5) & (ys <= 43)); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#4c7166'); c.on(j & (ys < 29), '#82a692'); c.on(j & (ys >= 29) & (ys < 32), '#648a7a'); c.on(j & (ys > 39), '#355249'); c.r(4, 42, 79, 45, OUT); c.r(5, 43, 78, 44, IRN[3]); c.r(5, 43, 78, 43, IRN[5])   # the lid
    for x in (17, 63):                                                                                          # iron straps
        c.r(x, 25, x + 4, F, OUT); c.r(x + 1, 26, x + 3, F - 1, IRN[3]); c.r(x + 1, 26, x + 1, F - 1, IRN[4])
        for y in (30, 38, 49, 58):
            c.px(x + 2, y, IRN[5])
    bloom(c, 31, 34, FAL, LEF, 1); bloom(c, 53, 34, YEL, LEF, 1); bloom(c, 42, 56, FAL, LEF, 3); bloom(c, 32, 53, YEL, LEF, 0); bloom(c, 53, 53, YEL, LEF, 0)
    c.r(38, 42, 46, 51, OUT); c.r(39, 43, 45, 50, BRS[2]); c.r(39, 43, 45, 43, BRS[3]); c.r(42, 46, 42, 48, OUT); c.r(7, F - 4, 76, F - 1, '#2a443e')
    c.on((np.hypot(xs - 6, ys - 52) < 5) & (np.hypot(xs - 6, ys - 52) > 2.6) & (xs < 7), OUT); c.on((np.hypot(xs - 77, ys - 52) < 5) & (np.hypot(xs - 77, ys - 52) > 2.6) & (xs > 76), OUT)
    k = ell(w, h, 43, 27, 16, 2.6); c.a[k, :3] = (c.a[k, :3] * .66).astype('uint8')                                         # its shadow on the lid
    k = poly(w, h, [(24, 17), (58, 17), (52, 25), (30, 25)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, FAL[2]); c.on(j & (ys < 20), WHI[3]); c.on(j & (ys == 18), WHI[4]); c.on(j & (xs > 48), FAL[1]); c.r(40, 1, 42, 17, OUT); c.r(41, 2, 41, 17, PIN[3])                          # the toy boat
    P(c, [(43, 3), (55, 14), (43, 15)], WHI[3]); c.r(44, 6, 44, 13, WHI[4]); c.r(48, 12, 51, 13, WHI[1]); P(c, [(39, 5), (39, 15), (29, 15)], WHI[2]); c.r(41, 1, 45, 2, FAL[2])
    return c


def keg():
    """salt herring in a keg, a board across it, one of them on the board. Canvas 44 x 54, foot (22, 47)"""
    w, h, F = 44, 54, 47
    c = Cv(w, h); ys, xs = grid(w, h)
    k = (np.abs(xs - 22) < 14.6 + 3.4 * np.sin(np.clip((ys - 18) / 29., 0, 1) * np.pi)) & (ys >= 18) & (ys <= F); c.on(k, OUT); j = k & ~edge(k)
    for i, x in enumerate(range(3, 42, 6)):
        c.on(j & (xs >= x) & (xs < x + 6), PIN[(4, 4, 3, 3, 3, 2, 2)[i]]); c.on(j & (xs == x), PIN[1])
    for y in (22, 38):
        c.on(k & (ys >= y) & (ys < y + 4), OUT); c.on(j & (ys > y) & (ys < y + 3), WIC[2]); c.on(j & (ys == y + 1) & (xs < 30), WIC[4]); c.on(j & (ys == y + 2) & (xs % 4 == 0), WIC[0])                                                        # hoops of split willow
    c.on(ell(w, h, 22, 18, 15.6, 5.2), OUT); c.on(ell(w, h, 22, 18, 14.4, 4.1), PIN[4]); c.on(ell(w, h, 22, 18.4, 12.6, 3), '#54656a')
    P(c, [(2, 11), (38, 8), (42, 17), (4, 21)], PIN[3]); c.r(6, 12, 20, 12, PIN[5]); c.r(21, 11, 37, 11, PIN[5]); c.r(8, 19, 24, 19, PIN[2]); c.r(25, 17, 39, 17, PIN[2])                               # the board
    k = ell(w, h, 16, 10.5, 11.6, 4.6) | poly(w, h, [(25, 9), (35, 3), (33, 9), (36, 15), (25, 12)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#8fa6b0'); c.on(j & (ys < 10), BLU[2]); c.on(j & (ys > 11), '#dfe8e4'); c.on(j & (xs > 27), BLU[2]); c.on(j & (xs == 9) & (ys > 7), BLU[1])      # one herring
    c.r(6, 9, 7, 10, '#f8f4e0'); c.px(7, 10, IRN[0]); c.r(12, 8, 18, 8, BLU[4])
    for x in range(13, 24, 3):
        c.px(x, 10, '#c4d4d6'); c.px(x + 1, 11, '#6f8894')
    return c


def runner():
    """a rag runner, woven of everything they ever wore: blue, red, and in one place yellow. Canvas 56 x 132, foot (28, 126)"""
    w, h = 56, 132
    c = Cv(w, h); rng = np.random.default_rng(4)
    c.r(5, 5, 50, 126, OUT); y = 6; i = 0
    S = [WHI[2], BLU[2], WHI[3], FAL[2], WHI[2], BLU[3], BLU[1], WHI[3], LEF[1], WHI[2], FAL[2], FAL[1], WHI[3], BLU[2], WHI[2], YEL[2], WHI[3], BLU[1], FAL[2], WHI[2]]
    while y < 126:
        n = (4, 3, 5, 2, 4, 3)[i % 6]; q = S[i % len(S)]; e = min(125, y + n - 1); c.r(6, y, 49, e, q); c.r(6, y, 49, y, M(q, '#ffffff', .22)); c.r(6, e, 49, e, M(q, '#1c1418', .25))
        for x in range(6 + i % 2 * 2, 50, 4):                                                                   # the warp shows
            c.r(x, y, x, e, M(q, '#1c1418', .16))
        y += n; i += 1
    for x in range(6, 50, 3):                                                                                  # fringes
        for (a, b) in ((2, 4), (127, 129)):
            c.r(x, a, x, b, WHI[2]); c.px(x + 1, a if a < 9 else b, OUT); c.px(x - 1, a if a < 9 else b, OUT)
    return c


# ---------------------------------------------------------------- on the wall
def mother():
    """his mother with her hair done, the year she had to dress for it. Canvas 24 x 30"""
    w, h = 24, 30
    c = Cv(w, h); ys, xs = grid(w, h)
    c.on(ell(w, h, 11.5, 14.5, 10.6, 13.4), OUT); c.on(ell(w, h, 11.5, 14.5, 9.5, 12.3), BRS[1]); c.on(ell(w, h, 11, 13.6, 8.8, 11.4), BRS[2]); c.on(ell(w, h, 11.5, 14.5, 9.5, 12.3) & (xs + ys < 17), BRS[3]); c.on(ell(w, h, 11.5, 14.5, 7.8, 10.6), OUT); g = ell(w, h, 11.5, 14.5, 7, 9.8); c.on(g, '#a9a284'); c.on(g & (xs + ys < 22), '#c4bc98')
    c.on(g & (ys > 19), '#3e3a46'); c.on(g & (ys > 19) & (xs < 9), '#565262')
    stamp(c, 6, 5, ('....hHHh....', '...hHhhhh...', '...hhhhhh...', '..hHhhhhhh..', '.hHhhhhhhhh.', '.hhhaaabhhh.', '.hhaaabbbhh.', '.hhkaabkbhh.', '.hhaaabbchh.', '..hraadbrh..', '...aaabbc...', '...aammbc...', '....abbc....', '.....bcc....', '...wwbcww...', '..wwwwwww...', '....wBBw....', '.....ww.....'),
          {'h': '#5a4430', 'H': '#8a6c48', 'a': '#f0d2ac', 'b': '#dcb48a', 'c': '#b88a66', 'd': '#c49870', 'k': '#2c2224', 'r': '#dc9c80', 'm': '#b0705c', 'w': '#f4efdc', 'B': BRS[3]})
    return c


def snap():
    """the photograph: two young men in a rowing boat, one holding up a very small fish. Canvas 30 x 30"""
    w, h = 30, 30
    c = Cv(w, h)
    c.r(1, 3, 28, 27, OUT); c.r(2, 4, 27, 26, '#f8f2dc'); c.r(2, 25, 27, 26, '#d8cfb0'); c.r(4, 6, 25, 22, '#d6d0b4'); c.r(4, 12, 25, 13, '#8c9680'); c.r(4, 14, 25, 22, '#a3aba0')                                               # sky, the far bank, water
    stamp(c, 5, 6, ('...hhh......HHH.....', '..hhhhh....HHHHH....', '..hfffh....HFFFH..s.', '...fff......FFF..sss', '..wwwww....DDDDD..F.', '.wwwwwww..DDDDDDDDF.', '.wwwwwww..DDDDDDDD..', '.fwwwwwf..FDDDDD....', 'kkkkkkkkkkkkkkkkkkkk', 'kbbbbbbbbbbbbbbbbbbk', '.kbBBBBBBBBBBBBBBbk.', '..kkkkkkkkkkkkkkkk..'),
          {'h': '#8a7048', 'H': '#40342c', 'f': '#ecc8a0', 'F': '#ecc8a0', 'w': '#fbf7e6', 'D': '#5a5c60', 's': '#ffffff', 'k': '#3a2c22', 'b': '#a07c54', 'B': '#7a5a3c'})
    c.r(5, 20, 9, 20, '#d0d6cc'); c.r(17, 21, 24, 21, '#d0d6cc'); disc(c, 14, 3, 1.8, 1.8, FAL[3]); c.px(13, 2, FAL[4])                                                                                    # the pin
    return c


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h)
    K.planks(c, fl, FLR, seed=31, hs=(13, 14, 12, 14, 13), long=(120, 240))
    K.wear(c, fl, [[(6, 8), (6, 4.4), (5.5, 2.8)], [(6, 4.4), (3.8, 4.8)], [(6, 4), (9.6, 2.2)]], '#c8b8a0', .2, 11)
    not night and K.sun(c, fl, WIN, .2, .2)
    # the walls: ochre limewash with a garland put on through a stencil, a peg rail, grey blue boards below it
    c.r(12, 8, c.w - 13, 99, OCH[2]); rng = np.random.default_rng(8)
    for _ in range(70):                                                                                         # brush marks
        x, y, n = int(rng.integers(14, c.w - 30)), int(rng.integers(20, 62)), int(rng.integers(5, 15)); c.r(x, y, x + n, y, OCH[3 if rng.random() < .6 else 1] if rng.random() < .4 else M(OCH[2], OCH[3], .5))
    c.r(12, 8, c.w - 13, 11, OCH[0]); c.r(12, 12, c.w - 13, 13, OCH[1])
    for i, x in enumerate(range(20, c.w - 16, 16)):                                                               # the garland
        for t in range(16):
            x + t < c.w - 14 and c.px(x + t - 8, 18 + int(round(1.8 * np.sin(t / 16. * 2 * np.pi))), DAD[1])
        stamp(c, x - 3, 15 + (i % 2) * 2, ('..a..', '.aba.', '..a..') if i % 2 else ('.a.a.', 'aabaa', '.aaa.'), {'a': FAL[2] if i % 2 else DAD[1], 'b': YEL[3]}); c.r(x + 4, 21, x + 5, 21, LEF[1]); c.r(x - 7, 15, x - 6, 15, LEF[1])
    for i, x in enumerate(range(12, c.w - 12, 13)):                                                                 # the boards below
        e = min(c.w - 13, x + 12); c.r(x, 64, e, 99, DAD[2]); c.r(x, 64, x, 99, DAD[0]); c.r(x + 1, 64, x + 1, 99, DAD[3]); i % 3 == 1 and c.r(x + 6, 78, x + 6, 88, DAD[1])
    c.r(12, 61, c.w - 13, 66, OUT); c.r(12, 62, c.w - 13, 65, DAD[3]); c.r(12, 62, c.w - 13, 62, DAD[4]); c.r(12, 65, c.w - 13, 65, DAD[1]); c.r(12, 93, c.w - 13, 99, OUT); c.r(12, 94, c.w - 13, 98, DAD[1]); c.r(12, 94, c.w - 13, 94, DAD[3])
    # the window: white, six panes, short blue curtains; the pond right under it, and a brass candlestick on the sill
    x = K.px_(WIN[0]); A = ('#131a2b', '#1e2a47', '#31436c') if night else ('#74a6ac', '#a9d0d0', '#ecf8ee')
    c.r(x - 29, 14, x + 29, 68, OUT); c.r(x - 28, 15, x + 28, 67, WHI[3]); c.r(x - 28, 15, x + 28, 15, WHI[4]); c.r(x - 28, 15, x - 27, 67, WHI[4]); c.r(x + 27, 16, x + 28, 67, WHI[1]); c.r(x - 24, 19, x + 24, 63, OUT)
    c.r(x - 23, 20, x + 23, 62, A[1]); c.r(x - 23, 41, x + 23, 45, '#101a22' if night else '#6d9070'); c.r(x - 23, 46, x + 23, 62, '#182840' if night else '#5c9296')
    for i, (u, v, n) in enumerate(((-20, 49, 12), (2, 51, 14), (-8, 54, 11), (8, 57, 12), (-19, 59, 10))):
        c.r(x + u, v, x + u + n, v, '#30486a' if night else '#a6d2ca')
    for i, (u, n) in enumerate(((-21, 5), (-15, 8), (-6, 4), (0, 7), (8, 5), (14, 8), (20, 4))):                     # the far bank's firs
        c.r(x + u, 41 - n, x + u, 41, '#0e161e' if night else '#4c705c'); c.r(x + u - 1, 41 - n // 2, x + u + 1, 41, '#0e161e' if night else '#4c705c')
    night and disc(c, x + 12, 28, 3.4, 3.4, '#e8e6cc', None); night and c.r(x + 9, 48, x + 14, 48, '#c8ccb8'); night and c.r(x + 10, 52, x + 13, 52, '#8c9aa8')
    for t in range(7):
        not night and c.r(x - 8 - t, 24 + t, x - 6 - t, 24 + t, A[2])
    c.r(x - 1, 19, x + 1, 63, WHI[3]); c.r(x - 1, 19, x - 1, 63, WHI[4]); c.r(x - 24, 36, x + 24, 38, WHI[3]); c.r(x - 24, 36, x + 24, 36, WHI[4]); c.r(x - 24, 38, x + 24, 38, WHI[1])
    for (a, n) in ((x - 24, 1), (x + 14, -1)):                                                                    # curtains, tied nowhere, just short
        for u in range(11):
            b = 49 + (u % 4 in (1, 2)); c.r(a + u, 20, a + u, b, BLU[(3, 4, 3, 2)[u % 4]]); c.r(a + u, 45, a + u, 46, WHI[4]); c.px(a + u, b, BLU[1])
        c.r(a + (11 if n > 0 else -1), 20, a + (11 if n > 0 else -1), 49, OUT); c.r(a, 50, a + 10, 50, BLU[0])
    c.r(x - 25, 17, x + 25, 20, OUT); c.r(x - 24, 18, x + 24, 19, BRS[2]); c.r(x - 24, 18, x + 24, 18, BRS[3])
    c.r(x - 32, 66, x + 32, 72, OUT); c.r(x - 31, 67, x + 31, 70, WHI[3]); c.r(x - 31, 67, x + 31, 67, WHI[4]); c.r(x - 31, 71, x + 31, 71, WHI[0])
    c.r(x + 5, 64, x + 13, 67, OUT); c.r(x + 6, 65, x + 12, 66, BRS[2]); c.r(x + 7, 52, x + 11, 64, OUT); c.r(x + 8, 53, x + 10, 64, WHI[4]); c.r(x + 10, 54, x + 10, 64, WHI[1])                                    # the candle
    night and (c.r(x + 8, 46, x + 10, 52, '#ffb04a'), c.r(x + 9, 47, x + 9, 51, '#fff2b8')); not night and c.px(x + 9, 51, IRN[0])
    for (nm, a, y) in (('mother', 219, 15), ('snap', 216, 46)):
        hang(c, WALLP[nm](), a, y, .72)
    K.frame(c, DOOR, [OUT, '#5c4a38', '#97795a', '#c4a47c'])
    return c


FEET = {'clock': (23, 116), 'boxbed': (50, 112), 'stove': (33, 132), 'stove_n': (33, 132), 'cupboard': (46, 110), 'birch': (20, 41), 'wicker': (33, 63), 'table': (46, 76), 'table_n': (46, 76), 'chair': (21, 56), 'horse': (41, 76), 'wash': (31, 88), 'bed': (60, 70), 'bed_made': (60, 70),
        'loom': (61, 74), 'stool': (19, 39), 'chest': (42, 66), 'keg': (22, 47), 'runner': (28, 126)}
MAKE = {'clock': clock, 'boxbed': boxbed, 'stove': stove, 'stove_n': lambda: stove(True), 'cupboard': cupboard, 'birch': birch, 'wicker': wicker, 'table': table, 'table_n': lambda: table(True), 'chair': chair, 'horse': horse, 'wash': wash, 'bed': lambda: _bed(True), 'bed_made': lambda: _bed(False),
        'loom': loom, 'stool': stool, 'chest': chest, 'keg': keg, 'runner': runner}
WALLP = {'mother': mother, 'snap': snap}
FLAT = ('runner',)
DECO = ()
BOX = {'clock': (-.6, -.35, .6, 0), 'boxbed': (-1.45, -.7, 1.45, 0), 'stove': (-.95, -.55, .95, 0), 'cupboard': (-1.3, -.4, 1.3, 0), 'birch': (-.55, -.35, .55, 0), 'wicker': (-.8, -.4, .85, 0), 'table': (-1.3, -.6, 1.3, 0), 'chair': (-.5, -.35, .5, 0), 'horse': (-1.1, -.35, 1.1, 0), 'wash': (-.8, -.4, .8, 0),
       'bed': (-1.75, -1.2, 1.75, 0), 'loom': (-1.7, -.3, 1.7, 0), 'stool': (-.45, -.35, .45, 0), 'chest': (-1.15, -.5, 1.15, 0), 'keg': (-.55, -.4, .55, 0)}
PLACE = [('clock', .74, .7), ('boxbed', 2.98, .85), ('stove', 8.3, 1.15), ('cupboard', 10.55, .62), ('birch', 6.72, .95), ('wicker', 5.45, 2.15), ('table', 2.3, 3.85), ('chair', 4.35, 3.8), ('horse', 8.4, 3.3), ('wash', 11.05, 3.32), ('keg', .8, 5.45), ('bed', 2.1, 7.45), ('loom', 9.95, 5.85),
         ('stool', 8.0, 6.75), ('chest', 10.6, 7.7), ('runner', 6.0, 7.8)]
KEY, PIC, PRE, HER = 'home_otto', 'room_otto', 'ol_', (6.05, 5.2)
SPOTS = {'the cupboard': (10.55, 1.3), 'Otto': (5.6, 3.2), 'the photograph': (6.8, 1.6), 'the letter': (2.3, 4.6), 'his brother’s bed': (4.3, 7.0), 'the net': (9.9, 6.4)}
GLOW = [(1.68, 3.85, 62, 165, (255, 214, 140), .76), (8.3, 1.15, 34, 150, (255, 150, 76), .74), (5.73, -1.55, 0, 90, (255, 206, 124), .5), (6.2, 5.4, 0, 290, (206, 180, 150), .24)]
EXTRA = "home:{otto:[5.6,3.2]},seat:{ol_wicker:{f:'E',dx:.12,lift:4},ol_chair:{f:'W',dx:-.04}},\n  when:[['ol_bed','ol_bed_made',()=>typeof cp3Is==='function'&&cp3Is({since:['poles11',1]})]]"
