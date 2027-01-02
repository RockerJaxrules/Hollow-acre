"""hall_f.py: the town hall: the land office's counter, a hall door on a chain, a clock that stopped at two. A town that filed everything and then stopped.
Marble squares, mahogany to the hip, a painted frieze of harvest leaves nobody's touched up; a model of Main Street with one window lit.

16 paces by 9. roomkit_f.py gives the beam and the side walls; every piece is drawn here by itself. Light from the upper left; by night the clerk's lamp, the lamp on the big desk, two gas brackets.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # lines, not furniture: a bar with a lit edge, a round with an outline, a thin shade on the wall
from carp_f import P, grain, stamp                                                                   # an outlined shape in one colour, strokes along the wood, small things dot by dot
from fenn_f import bx                                                                                # a flat face with an outline
from vale_f import cloth
from cora_f import ABC

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLOORC = '#c2b8a4'
MAR = ['#7c7468', '#a89e8c', '#c8bea8', '#dcd4c0', '#eee8d8']                                       # the light squares
SLB = ['#4a5450', '#64716a', '#7c8a80', '#94a296', '#b2beb0']                                       # the dark ones: green stone
MAH = ['#2a1210', '#4e2018', '#743424', '#964a30', '#b86a44', '#dc9a68']                            # mahogany
OAK = ['#2c1a12', '#5c3820', '#8a5a34', '#b27e4a', '#d2a268', '#ecca98']
TEA = ['#123238', '#1e4e54', '#2e7074', '#4c9694', '#86c2ba']                                       # the hall's teal, as on its street door
WIN_ = ['#3e1420', '#6a2232', '#963848', '#ba5c62', '#dc9490']                                      # wine red
PLA = ['#c4a878', '#dcc598', '#ecdbb4', '#f6ebd0']                                                  # the plaster
IRN = ['#17161a', '#2c2b32', '#46464f', '#666872', '#93979d', '#c8cccb']
WHT = ['#a49c90', '#cdc5b6', '#e8e2d4', '#f8f4ea', '#ffffff']
RED = ['#5a1a1e', '#96302e', '#c44838', '#e07a58', '#f4ac8c']
BLU = ['#1e3050', '#34547c', '#5480a8', '#86aecb', '#c0dae2']
MUS = ['#74480e', '#a87420', '#d4a038', '#eec468', '#fae4a2']
GRN = ['#24421e', '#3e6830', '#649048', '#92b864', '#c4d894']
PAP = ['#a08c64', '#c8b48a', '#e4d4ac', '#f2e8cc', '#fcf6e4']
COP = ['#2e5a4c', '#4a8470', '#6cae92', '#9cd0b4']
WP, DP, DOOR, WIN = 16, 9, 8, (1.75, 8.65)


def txt(c, x, y, s, ink):
    """a word in small capitals, dot by dot; gives back where it ends"""
    for q in s:
        if q == ' ':
            x += 3; continue
        g = ABC[q]; stamp(c, x, y, [r.replace('b', 'a') for r in g], {'a': ink}); x += len(g[0]) + 1
    return x


def wide(s):
    return sum(3 if q == ' ' else len(ABC[q][0]) + 1 for q in s) - 1


# ---------------------------------------------------------------- the land office
def cards():
    """everybody who's ever lived here, in twenty-five small drawers; one's been left out. Canvas 72 x 80, foot (36, 72): to the crown of her head"""
    w, h, F = 72, 80, 72
    c = Cv(w, h); T = F - 50; c.r(4, T, 67, F, OUT); c.r(5, T + 1, 66, F - 1, MAH[2]); c.r(5, T + 1, 6, F - 1, MAH[4]); c.r(65, T + 1, 66, F - 1, MAH[1]); c.r(1, T - 4, 70, T + 1, OUT); c.r(2, T - 3, 69, T, MAH[3]); c.r(2, T - 3, 69, T - 3, MAH[5]); c.r(3, T + 2, 68, T + 2, MAH[1])
    for r in range(5):
        for k in range(5):
            x, y = 8 + k * 11, T + 4 + r * 8; c.r(x, y, x + 10, y + 7, OUT); c.r(x + 1, y + 1, x + 9, y + 6, MAH[3]); c.r(x + 1, y + 1, x + 9, y + 1, MAH[4]); c.r(x + 1, y + 6, x + 9, y + 6, MAH[2]); c.r(x + 3, y + 2, x + 7, y + 3, PAP[3]); c.px(x + 4 + (r * k) % 3, y + 3, OAK[1]); c.r(x + 4, y + 5, x + 6, y + 5, BRS[3])
    x, y = 30, T + 28; c.r(x - 1, y + 2, x + 11, y + 11, OUT); c.r(x, y + 3, x + 10, y + 5, OAK[1]); [c.r(x + 1 + i, y - (i % 3 == 1), x + 1 + i, y + 4, PAP[3 if i % 2 else 2]) for i in range(9)]; c.r(x + 6, y - 3, x + 8, y + 1, OUT); c.r(x + 6, y - 2, x + 7, y + 1, RED[3]); c.r(x, y + 5, x + 10, y + 10, MAH[3]); c.r(x, y + 5, x + 10, y + 5, MAH[5]); c.r(x + 3, y + 7, x + 7, y + 8, PAP[3]); c.r(x + 4, y + 10, x + 6, y + 10, BRS[3])      # the one that's out: a card stands up in it
    c.r(4, F - 7, 67, F, OUT); c.r(5, F - 6, 66, F - 1, MAH[2]); c.r(5, F - 6, 66, F - 6, MAH[4])
    c.r(8, T - 11, 25, T - 4, OUT); c.r(9, T - 10, 24, T - 5, PAP[1]); c.r(9, T - 10, 24, T - 9, PAP[3]); c.r(15, T - 10, 17, T - 5, WIN_[2]); [(c.r(x, T - 7 - d, x + 21, T - 4 - d, OUT), c.r(x + 1, T - 6 - d, x + 20, T - 5 - d, PAP[2]), c.r(x + 1, T - 6 - d, x + 20, T - 6 - d, PAP[4]), c.r(x + 20, T - 6 - d, x + 20, T - 5 - d, PAP[0]), c.r(x + 9, T - 6 - d, x + 10, T - 5 - d, q[2])) for x, d, q in ((34, 0, TEA), (37, 3, WIN_))]; return c


def safe():
    """the town's safe, green, its door a hand's breadth open: there was never much in it. Canvas 54 x 66, foot (27, 58): to her chin"""
    w, h, F = 54, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 48
    for x in (6, 39):
        c.r(x, F - 5, x + 7, F, OUT); c.r(x + 1, F - 4, x + 6, F - 1, IRN[3]); c.px(x + 2, F - 3, IRN[5])
    c.r(4, T, 48, F - 5, OUT); c.r(5, T + 1, 47, F - 6, TEA[1]); c.r(5, T + 1, 47, T + 3, TEA[3]); c.r(5, T + 1, 6, F - 6, TEA[3]); c.r(46, T + 4, 47, F - 6, TEA[0]); c.r(8, T + 6, 44, F - 9, OUT); c.r(9, T + 7, 43, F - 10, TEA[2]); c.r(9, T + 7, 43, T + 7, TEA[4]); c.r(9, T + 7, 9, F - 10, TEA[3]); c.r(40, T + 7, 43, F - 10, IRN[0]); c.r(40, T + 14, 42, T + 17, PAP[2]); c.r(40, T + 25, 42, T + 26, PAP[1])     # ajar: dark, a paper or two
    k = np.zeros((h, w), bool); r = rect(w, h, 12, T + 10, 37, F - 13); c.on(r & ~rect(w, h, 13, T + 11, 36, F - 14), BRS[2]); [c.px(x, y, BRS[3]) for x, y in ((12, T + 10), (37, T + 10), (12, F - 13), (13, T + 10), (12, T + 11))]
    txt(c, 25 - wide('TOWN') // 2, T + 13, 'TOWN', BRS[3]); disc(c, 19, T + 25, 4, 4, BRS[2]); disc(c, 19, T + 25, 1.6, 1.6, IRN[1]); [c.px(19 + a, T + 25 + b, OUT) for a, b in ((0, -3), (3, 0), (0, 3), (-3, 0))]; c.px(17, T + 23, BRS[3])
    for a in np.linspace(0, 2 * np.pi, 6)[:-1]:                                                                       # the wheel
        bar(c, (31, T + 25), (int(round(31 + 5 * np.cos(a))), int(round(T + 25 + 5 * np.sin(a)))), 0, OUT); [c.px(int(round(31 + d * np.cos(a))), int(round(T + 25 + d * np.sin(a))), IRN[5]) for d in range(0, 6)]
    disc(c, 31, T + 25, 1.6, 1.6, IRN[4]); [(c.r(5, y, 8, y + 5, OUT), c.r(5, y + 1, 7, y + 4, IRN[4])) for y in (T + 9, F - 18)]
    c.on(ell(w, h, 16, T - 2, 8, 2.6), OUT); c.on(ell(w, h, 16, T - 2, 7, 1.7), WIN_[2]); c.on(ell(w, h, 16, T - 4, 5, 3.6) & (ys < T - 1), OUT); c.on(ell(w, h, 16, T - 4, 4, 2.7) & (ys < T - 2), WIN_[3]); c.r(12, T - 3, 20, T - 3, WIN_[0])                                                        # Agnes's hat
    c.r(29, T - 9, 42, T, OUT); c.r(30, T - 8, 41, T - 1, PAP[2]); c.r(30, T - 8, 41, T - 7, PAP[4]); c.r(30, T - 4, 41, T - 4, PAP[0]); c.r(35, T - 8, 36, T - 1, RED[2]); return c


def plans():
    """a chest of shallow drawers for plans that lie flat, and the ones that won't in a basket on top. Canvas 72 x 62, foot (36, 54)"""
    w, h, F = 72, 62, 54
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 32
    c.r(6, T, 65, F, OUT); c.r(7, T + 1, 64, F - 1, OAK[3]); c.r(7, T + 1, 7, F - 1, OAK[5]); c.r(64, T + 1, 64, F - 1, OAK[1])
    for i in range(5):
        y = T + 4 + i * 5; o = 3 if i == 2 else 0; o and c.r(9, y - 1, 62, y + 1, '#1c120e'); y += o // 2; c.r(9, y, 62, y + 5, OUT); c.r(10, y + 1, 61, y + 4, OAK[4] if o else OAK[3]); c.r(10, y + 1, 61, y + 1, OAK[5]); [(c.r(x, y + 3, x + 5, y + 3, BRS[2]), c.px(x, y + 3, BRS[3])) for x in (17, 49)]; c.r(33, y + 2, 38, y + 3, PAP[3]); o and (c.r(14, y - 2, 40, y, PAP[3]), c.r(14, y - 2, 40, y - 2, PAP[4]), c.r(18, y - 1, 30, y - 1, BLU[2]))      # one's been opened, and a map sticks in it
    k = poly(w, h, [(8, T - 9), (63, T - 9), (67, T), (4, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys < T - 7), OAK[5]); c.r(4, T, 67, T + 3, OUT); c.r(5, T + 1, 66, T + 2, OAK[3]); c.r(5, T + 1, 66, T + 1, OAK[5])
    P(c, [(12, T - 8), (36, T - 8), (38, T - 2), (10, T - 2)], BLU[1]); [c.r(x, y, x + n, y, BLU[4]) for x, y, n in ((14, T - 6, 8), (24, T - 6, 8), (13, T - 4, 5), (20, T - 4, 12))]; c.r(22, T - 7, 22, T - 3, BLU[3]); c.r(12, T - 10, 15, T - 7, OUT); c.r(13, T - 9, 14, T - 8, BRS[3]); c.r(33, T - 10, 36, T - 7, OUT); c.r(34, T - 9, 35, T - 8, BRS[3])                                                                      # a blueprint of the hall, held down
    for x, y, q in ((47, T - 16, 0), (52, T - 18, 1), (57, T - 15, 0), (49, T - 13, 1), (55, T - 13, 0)):
        c.r(x - 1, y + 1, x + 4, T - 5, OUT); c.r(x, y + 1, x + 3, T - 5, PAP[3 if q else 2]); c.r(x, y + 1, x, T - 5, PAP[4]); c.r(x + 3, y + 1, x + 3, T - 5, PAP[1]); stamp(c, x - 1, y - 2, ('.OOOO.', 'OwwwwO', 'OwddwO', '.OwwO.'), {'O': OUT, 'w': PAP[4], 'd': OAK[1]}); c.r(x, y + 5, x + 3, y + 5, (WIN_, TEA)[q][2])
    c.r(45, T - 12, 61, T - 2, OUT); c.r(46, T - 11, 60, T - 3, OAK[2]); c.on(rect(w, h, 46, T - 11, 60, T - 3) & (((xs // 2 + ys // 2) % 2) == 0), OAK[4]); c.r(45, T - 12, 61, T - 10, OUT); c.r(46, T - 11, 60, T - 11, OAK[5]); return c


def counter(lit=False):
    """the clerk's counter: LAND OFFICE along it, a brass grille with a hatch, a tin box of deeds, the ledger with a pen on a string. You sign for yourself. Canvas 124 x 74, foot (62, 66): its edge to her waist"""
    w, h, F = 124, 74, 66
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 34
    c.r(5, T + 4, 118, F, OUT); c.r(6, T + 5, 117, F - 1, MAH[2]); c.r(6, F - 6, 117, F - 1, MAH[1]); c.r(6, F - 6, 117, F - 6, MAH[3]); c.r(6, T + 5, 6, F - 1, MAH[4])
    for x in (8, 27, 79, 98):                                                                                         # panels; between them the words
        bx(c, x, T + 9, x + 17, F - 8, MAH, 3)
    c.r(46, T + 9, 77, F - 8, OUT); c.r(47, T + 10, 76, F - 9, TEA[1]); c.r(47, T + 10, 76, T + 10, TEA[3]); c.r(49, T + 12, 74, F - 11, TEA[2]); txt(c, 62 - wide('LAND') // 2, T + 13, 'LAND', BRS[3]); txt(c, 62 - wide('OFFICE') // 2, T + 19, 'OFFICE', BRS[3])
    k = poly(w, h, [(7, T - 9), (116, T - 9), (121, T), (2, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, MAH[4]); c.on(j & (ys < T - 7), MAH[5]); grain(c, j & (ys > T - 6), MAH[3], 16, 3, (6, 18)); c.r(2, T, 121, T + 5, OUT); c.r(3, T + 1, 120, T + 4, MAH[3]); c.r(3, T + 1, 120, T + 1, MAH[5]); c.r(3, T + 4, 120, T + 4, MAH[1])
    # the clerk's window: a plate over it, seven bars, a round hatch to push a paper through
    c.r(8, T - 30, 41, T - 21, OUT); c.r(9, T - 29, 40, T - 22, TEA[1]); c.r(9, T - 29, 40, T - 29, TEA[3]); txt(c, 25 - wide('CLERK') // 2, T - 28, 'CLERK', BRS[3])
    for x in (8, 38):
        c.r(x, T - 21, x + 3, T - 4, OUT); c.r(x + 1, T - 21, x + 2, T - 5, BRS[2]); c.r(x + 1, T - 21, x + 1, T - 5, BRS[3])
    for x in range(14, 37, 4):
        y = T - 6 if x < 18 or x > 30 else T - 13; c.r(x, T - 20, x, y, BRS[3]); c.r(x + 1, T - 20, x + 1, y, BRS[1])
    c.r(11, T - 7, 38, T - 4, OUT); c.r(12, T - 6, 37, T - 5, BRS[2]); c.r(12, T - 6, 37, T - 6, BRS[3]); k = ell(w, h, 25, T - 5, 7.6, 8) & (ys < T - 3); c.on(k, OUT); c.on(ell(w, h, 25, T - 5, 6.6, 7) & (ys < T - 3), BRS[3]); q = ell(w, h, 25, T - 5, 5, 5.4) & (ys < T - 3); c.on(q, OUT); c.on(ell(w, h, 25, T - 5, 4, 4.4) & (ys < T - 3), '#3a2420'); c.r(20, T - 4, 30, T - 3, PAP[4]); c.r(20, T - 2, 31, T - 2, OUT)
    # the tin box, open: rolled deeds
    c.r(46, T - 12, 60, T - 3, OUT); c.r(47, T - 11, 59, T - 7, '#241c1c'); [(c.r(x, T - 11 + d, x + 2, T - 7, PAP[3]), c.px(x + 2, T - 10 + d, PAP[1]), c.r(x, T - 9, x + 2, T - 9, WIN_[2])) for x, d in ((48, 1), (52, 0), (56, 1))]; c.r(47, T - 7, 59, T - 4, IRN[2]); c.r(47, T - 7, 59, T - 7, IRN[4]); c.r(47, T - 7, 47, T - 4, IRN[4]); c.r(52, T - 6, 54, T - 4, BRS[2]); P(c, [(46, T - 12), (47, T - 17), (59, T - 17), (60, T - 12)], IRN[2]); c.r(48, T - 16, 58, T - 16, IRN[4])
    # the ledger, a pen on a string
    k = poly(w, h, [(69, T - 8), (88, T - 8), (90, T - 3), (67, T - 3)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PAP[4]); c.on(j & (np.abs(xs - 78.5) < 1), PAP[1]); c.on(j & (ys == T - 6) & (np.abs(xs - 78.5) > 2), BLU[2]); c.r(68, T - 3, 89, T - 2, WIN_[1]); bar(c, (83, T - 4), (90, T - 11), 0, OUT); [c.px(83 + d, T - 4 - d, WHT[4] if d > 2 else OUT) for d in range(8)]
    [c.px(x, int(round(T - 11 + 4 * np.sin((x - 90) / 9. * np.pi))), PAP[1]) for x in range(90, 100)]; c.r(98, T - 12, 100, T - 10, OUT); c.px(99, T - 11, BRS[3]); disc(c, 98, T - 4, 2.6, 1.9, BRS[2]); c.px(97, T - 5, BRS[3]); c.px(98, T - 7, BRS[3])      # a bell to hit
    c.on(ell(w, h, 109, T - 3, 5, 2), OUT); c.on(ell(w, h, 109, T - 3.4, 4, 1.2), BRS[2]); c.r(108, T - 14, 110, T - 4, OUT); c.r(109, T - 14, 109, T - 4, BRS[3]); k = poly(w, h, [(101, T - 14), (104, T - 20), (114, T - 20), (117, T - 14)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, TEA[3] if lit else TEA[2]); c.on(j & (ys < T - 18), TEA[4]); c.on(j & (xs > 113), TEA[1]); lit and c.r(103, T - 14, 115, T - 14, '#ffe9a0')
    return c


# ---------------------------------------------------------------- the surveyors
PX, PZ = lambda x: int(round(33 + (x + 3) * .98)), lambda z: int(round(15 + z * .72))
PARC = {'west': (-23, 1, 9, 9), 'east': (6, 1, 11, 8), 'south': (12, 11, 6, 12), 'long': (-16, 26, 27, 8)}


def plat():
    """the Marsh plat, 1952: the road, the creek, the home field in furrows, and four parcels in dotted ink. Canvas 66 x 74, foot (33, 66): to the top of her head"""
    w, h, F = 66, 74, 66
    c = Cv(w, h); ys, xs = grid(w, h)
    bar(c, (13, 46), (8, F - 1), 2, MAH[3], MAH[5], MAH[1]); bar(c, (52, 46), (57, F - 1), 2, MAH[3], MAH[4], MAH[1]); bar(c, (32, 46), (32, F - 6), 2, MAH[2], MAH[3]); c.r(11, F - 11, 55, F - 9, OUT); c.r(12, F - 10, 54, F - 10, MAH[4])
    c.r(3, 1, 62, 49, OUT); c.r(4, 2, 61, 48, MAH[3]); c.r(4, 2, 61, 2, MAH[5]); c.r(4, 2, 4, 48, MAH[5]); c.r(61, 3, 61, 48, MAH[1]); c.r(4, 48, 61, 48, MAH[1]); c.r(6, 4, 59, 46, OUT); c.r(7, 5, 58, 45, PAP[2]); c.r(7, 5, 58, 5, PAP[4]); c.r(7, 44, 58, 45, PAP[1]); g = rect(w, h, 7, 5, 58, 45)
    txt(c, 9, 7, 'MARSH', OAK[1]); c.r(30, 9, 46, 9, OAK[2]); stamp(c, 50, 6, ('..a..', '.bab.', 'aaaaa', '.bab.', '..a..'), {'a': RED[1], 'b': PAP[0]})
    c.r(7, 13, 58, 14, PAP[0]); c.r(7, 13, 58, 13, OAK[2]); [c.px(x, 42 + int(round(np.sin(x * .3))), BLU[2]) for x in range(7, 59)]; [c.px(x, 43 + int(round(np.sin(x * .3))), BLU[3]) for x in range(7, 59)]
    c.on(ell(w, h, 24, 30, 9, 6) & g, GRN[3]); [c.px(x, y, GRN[2]) for x, y in ((19, 28), (23, 26), (28, 29), (21, 32), (26, 33), (24, 30))]
    a, b, d, e = PX(-6), PZ(1), PX(5), PZ(9); c.r(a, b, d, e, OAK[2]); c.r(a + 1, b + 1, d - 1, e - 1, M(PAP[2], GRN[3], .35)); [c.px(x, y, M(PAP[1], OAK[2], .6)) for y in range(b + 1, e) for x in range(a + 1, d) if (x + 2 * y) % 5 == 0 or (x + 2 * y) % 5 == 1]; c.r(a - 5, b, a - 3, b + 2, RED[2]); c.px(a - 4, b - 1, RED[1])                                                                                           # the field, the house
    for x0, z0, n, m in PARC.values():
        a, b, d, e = max(8, PX(x0)), PZ(z0), min(57, PX(x0 + n)), PZ(z0 + m); c.r(a, b, d, e, M(PAP[2], MUS[2], .25)); [c.px(x, y, OAK[1]) for x in range(a, d + 1) for y in (b, e) if (x + y) % 2 == 0]; [c.px(x, y, OAK[1]) for y in range(b, e + 1) for x in (a, d) if (x + y) % 2 == 0]
    return c


def parcel(k, own=False):
    """one parcel on the plat: a pin in it; when it's yours, hatched red. The plat's own canvas and foot"""
    c = Cv(66, 74); x0, z0, n, m = PARC[k]; a, b, d, e = max(8, PX(x0)), PZ(z0), min(57, PX(x0 + n)), PZ(z0 + m)
    if own:
        [c.px(x, y, RED[2] if (x + y) % 3 == 0 else M(PAP[3], RED[3], .35)) for x in range(a + 1, d) for y in range(b + 1, e)]; [c.r(a, y, d, y, RED[1]) for y in (b, e)]; [c.r(x, b, x, e, RED[1]) for x in (a, d)]
    else:
        x, y = (a + d) // 2, (b + e) // 2; c.px(x, y, OUT); c.px(x, y - 1, BRS[3]); c.px(x + 1, y - 1, BRS[2]); c.px(x, y - 2, BRS[3])
    return c


def level():
    """a surveyor's level on three legs, pointed at the door; beside it, on a hook of the leg, the chain he measured the valley with. Canvas 48 x 64, foot (24, 56)"""
    w, h, F = 48, 64, 56
    c = Cv(w, h); ys, xs = grid(w, h); bar(c, (24, 20), (24, F - 6), 2, OAK[2], OAK[3], OAK[1]); [bar(c, (24, 20), q, 2, OAK[3], OAK[5], OAK[1]) for q in ((10, F - 2), (38, F - 2))]; [(c.r(x - 1, y - 3, x + 2, y, OUT), c.r(x, y - 3, x + 1, y - 1, BRS[2])) for x, y in ((10, F), (37, F), (24, F - 4))]
    c.r(18, 17, 31, 21, OUT); c.r(19, 18, 30, 20, BRS[2]); c.r(19, 18, 30, 18, BRS[3]); disc(c, 24.5, 13.5, 3.6, 3.6, BRS[2]); c.r(23, 12, 25, 12, BRS[3])
    c.r(14, 6, 33, 11, OUT); c.r(15, 7, 32, 10, BRS[2]); c.r(15, 7, 32, 7, BRS[3]); c.r(15, 10, 32, 10, BRS[1]); c.r(32, 5, 36, 12, OUT); c.r(33, 6, 35, 11, IRN[2]); c.r(33, 6, 33, 11, IRN[4]); c.r(11, 7, 14, 10, OUT); c.r(12, 8, 13, 9, IRN[3]); [c.r(x, 7, x, 10, BRS[1]) for x in (18, 29)]; c.r(20, 3, 28, 6, OUT); c.r(21, 4, 27, 5, '#c8dcd4'); c.r(23, 4, 24, 5, GRN[2])
    for i, (x, y) in enumerate(((13, 31), (13, 36), (14, 41), (18, 44), (22, 41), (22, 36), (21, 31))):                 # seven long links in one loop, a brass tag at the end
        up = i != 3; k = ell(w, h, x, y, 1.6 if up else 3.2, 3.2 if up else 1.6); c.on(ell(w, h, x, y, 2.6 if up else 4.2, 4.2 if up else 2.6), OUT); c.on(k, IRN[4]); c.on(k & (xs < x), IRN[5]); c.px(x, y, OUT); up and c.px(x, y + 1, OUT)
    c.r(12, 27, 23, 29, OUT); c.r(13, 28, 22, 28, BRS[2]); return c


# ---------------------------------------------------------------- the meeting that hasn't been
def doors(open_=False, night=False):
    """the meeting hall's doors: chained, and a notice; when the town's mending, open, and the chairs still stand in rows. Canvas 86 x 94, foot (43, 88)"""
    w, h, F = 86, 94, 88
    c = Cv(w, h); ys, xs = grid(w, h); c.r(2, 5, 83, F, OUT); c.r(3, 6, 82, F, MAH[3]); c.r(3, 6, 4, F, MAH[5]); c.r(81, 6, 82, F, MAH[1]); P(c, [(1, 7), (43, 2), (84, 7), (84, 11), (1, 11)], MAH[4]); c.r(3, 9, 82, 9, MAH[2]); c.r(8, 12, 77, F, OUT)
    txt(c, 43 - wide('MEETING') // 2, 5, 'MEETING', MUS[3])
    if open_:
        g = rect(w, h, 9, 13, 76, F); c.on(g, '#3c2a28'); c.r(22, 13, 63, 60, '#e8d4a8'); c.r(22, 13, 63, 20, '#c8a878'); [c.r(x, 20, x + 9, 44, '#1c2a46' if night else '#a8d0dc') for x in (27, 49)]; [(c.r(x, 20, x, 44, WHT[3]), c.r(x + 9, 20, x + 9, 44, WHT[3]), c.r(x, 32, x + 9, 32, WHT[3])) for x in (27, 49)]; [(P(c, [(x, 19), (x + 5, 19), (x + 5, 46), (x, 46)], WIN_[2]), c.r(x + 2, 20, x + 2, 45, WIN_[1])) for x in (22, 58)]
        c.r(22, 50, 63, 60, OAK[2]); c.r(22, 50, 63, 51, OAK[4]); c.r(22, 60, 63, F, OAK[3]); c.r(39, 41, 46, 50, OUT); c.r(40, 42, 45, 49, MAH[3])                                                                                        # a stage with a stand on it
        for y, X, a, b in ((70, (25, 34, 45, 54), 7, 11), (85, (23, 33, 45, 55), 9, 17)):                                  # every one of them dusted, their backs to the door
            for x in X:
                [c.r(u, y - b, u, y, OUT) for u in (x, x + a - 1)]; c.r(x, y - b, x + a - 1, y - b + 3 + a // 9, OUT); c.r(x + 1, y - b + 1, x + a - 2, y - b + 2 + a // 9, OAK[4]); c.r(x + 1, y - b + 1, x + a - 2, y - b + 1, OAK[5]); m = y - b // 2; c.r(x, m, x + a - 1, m + 2, OUT); c.r(x + 1, m + 1, x + a - 2, m + 1, OAK[3]); c.r(x + a // 2, y - b + 4, x + a // 2, m, OAK[4]) if a > 7 else None
        for a, b in ((9, 21), (76, 64)):                                                                              # the leaves, folded back
            k = poly(w, h, [(a, 13), (b, 18), (b, F - 6), (a, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, TEA[2] if a < 40 else TEA[1]); c.on(j & (np.abs(xs - (a + b) / 2.) < 3) & (((ys > 26) & (ys < 48)) | ((ys > 54) & (ys < 76))), TEA[1] if a < 40 else TEA[0]); c.on(j & (np.abs(xs - (a if a < 40 else b)) < 2), TEA[3])
        return c
    for x in (9, 43):
        c.r(x, 13, x + 33, F, TEA[2]); c.r(x, 13, x + 33, 13, TEA[4]); c.r(x, 13, x, F, TEA[3]); c.r(x + 33, 13, x + 33, F, TEA[0]); bx(c, x + 5, 18, x + 28, 44, TEA, 2); bx(c, x + 5, 50, x + 28, F - 11, TEA, 2); c.r(x, F - 7, x + 33, F, OUT); c.r(x, F - 6, x + 33, F - 1, BRS[1]); c.r(x, F - 6, x + 33, F - 6, BRS[3])
    c.r(42, 13, 43, F, OUT); [(c.r(x, 46, x + 3, 58, OUT), c.r(x + 1, 47, x + 2, 57, BRS[2]), c.r(x + 1, 47, x + 1, 57, BRS[3])) for x in (37, 45)]
    for s in (-1, 1):                                                                                                 # chains through the handles
        for i in range(13):
            X, Y = 42.5 + s * (2 + i * 2.6), 52 - i * 1.5 + 4 * np.sin(i / 12. * np.pi); c.on(np.hypot((xs - X) / 1.3, ys - Y) < 1.9, OUT)
        for i in range(13):
            X, Y = 42.5 + s * (2 + i * 2.6), 52 - i * 1.5 + 4 * np.sin(i / 12. * np.pi); c.px(int(X), int(round(Y)), IRN[5]); c.px(int(X) + 1, int(round(Y)), IRN[4] if i % 2 else IRN[2])
    c.r(38, 53, 47, 63, OUT); c.r(39, 56, 46, 62, BRS[2]); c.r(39, 56, 46, 56, BRS[3]); c.r(40, 54, 45, 54, IRN[4]); c.r(42, 58, 43, 60, OUT)
    P(c, [(14, 21), (32, 20), (33, 42), (15, 43)], PAP[2]); c.r(17, 23, 30, 24, RED[1]); [c.r(17, y, 30 - (y % 5), y, PAP[0]) for y in (27, 29, 31, 33, 38)]; c.r(17, 35, 30, 36, RED[2]); c.px(23, 21, IRN[4]); return c      # TOWN MEETING, and POSTPONED across it


def clock(wound=False):
    """a tall case clock. It stopped at two. Canvas 34 x 92, foot (17, 84)"""
    w, h, F = 34, 92, 84
    c = Cv(w, h); ys, xs = grid(w, h); P(c, [(5, 14), (5, 8), (11, 7), (16, 2), (21, 7), (28, 8), (28, 14)], MAH[3]); c.r(7, 9, 26, 9, MAH[5]); disc(c, 16.5, 4, 1.8, 1.8, BRS[3]); c.r(5, 13, 28, 36, OUT); c.r(6, 14, 27, 35, MAH[3]); c.r(6, 14, 6, 35, MAH[5]); c.r(27, 14, 27, 35, MAH[1]); c.r(8, 16, 25, 34, OUT); c.r(9, 17, 24, 33, BRS[2]); disc(c, 16.5, 25, 7.4, 7.4, PAP[4], BRS[1])
    [c.px(int(round(16.5 + 6 * np.sin(a))), int(round(25 - 6 * np.cos(a))), OAK[0]) for a in np.linspace(0, 2 * np.pi, 13)]
    (c.r(16, 20, 17, 25, OUT), [c.px(17 + d, 25 - d // 2, OUT) for d in range(4)]) if not wound else (c.r(16, 25, 17, 30, OUT), [c.px(17 + d, 24 - d, OUT) for d in range(4)]); c.px(16, 25, RED[2])
    c.r(8, 37, 25, 66, OUT); c.r(9, 37, 24, 65, MAH[2]); c.r(9, 37, 9, 65, MAH[4]); c.r(11, 40, 22, 62, OUT); c.r(12, 41, 21, 61, '#241614'); x = 16 if not wound else 18; bar(c, (16, 41), (x, 54), 0, BRS[1]); c.r(x, 41, x, 54, BRS[2]); disc(c, x + .5, 56, 2.8, 2.8, BRS[3]); c.r(13, 41, 13, 50, BRS[2]); c.r(13, 48, 14, 52, BRS[3]); c.r(20, 41, 20, 46, BRS[2]); c.r(19, 45, 20, 49, BRS[3]); wound or [c.px(a, b, WHT[1]) for a, b in ((12, 41), (13, 42), (14, 43), (12, 44), (15, 41), (13, 44), (15, 42))]      # a web in the corner
    c.r(4, 66, 29, F, OUT); c.r(5, 67, 28, F - 1, MAH[3]); c.r(5, 67, 28, 67, MAH[5]); bx(c, 8, 70, 25, F - 5, MAH, 3); c.r(3, F - 4, 30, F, OUT); c.r(4, F - 3, 29, F - 1, MAH[2]); c.r(4, F - 3, 29, F - 3, MAH[4]); return c


def works(step=0):
    """plans for mending the town, pinned up and gone yellow, a ribbon across them all; the ribbon goes when the town's its own again. Canvas 76 x 78, foot (38, 70)"""
    w, h, F = 76, 78, 70
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (6, 66):
        c.r(x, 5, x + 3, F, OUT); c.r(x + 1, 6, x + 2, F - 1, OAK[3]); c.r(x + 1, 6, x + 1, F - 1, OAK[5]); disc(c, x + 1.5, 4, 1.8, 1.8, OAK[4]); P(c, [(x - 4, F), (x, F - 5), (x + 4, F - 5), (x + 8, F)], OAK[3])
    c.r(3, 8, 72, 56, OUT); c.r(4, 9, 71, 55, OAK[3]); c.r(4, 9, 71, 9, OAK[5]); c.r(4, 9, 4, 55, OAK[5]); c.r(71, 10, 71, 55, OAK[1]); c.r(4, 55, 71, 55, OAK[1]); c.r(6, 11, 69, 53, OUT); c.r(7, 12, 68, 52, '#a8784a'); rng = np.random.default_rng(4); [c.px(int(rng.integers(8, 68)), int(rng.integers(13, 52)), '#946438') for _ in range(70)]
    k = PAP if step == 0 else [PAP[0], PAP[1], PAP[3], PAP[4], WHT[4]]; S_ = ((9, 14, 13, 15), (24, 13, 15, 13), (41, 15, 12, 15), (55, 13, 12, 17), (9, 32, 15, 18), (26, 29, 12, 13), (40, 33, 16, 12), (58, 33, 9, 14), (27, 44, 11, 7))
    for i, (x, y, n, m) in enumerate(S_):
        c.r(x, y, x + n, y + m, OUT); c.r(x + 1, y + 1, x + n - 1, y + m - 1, k[2 if i % 3 else 1]); c.r(x + 1, y + 1, x + n - 1, y + 1, k[4]); c.r(x + n // 2, y, x + n // 2 + 1, y + 1, (RED, TEA, MUS)[i % 3][2])
    I = OAK[1]
    c.r(13, 20, 14, 26, I); P(c, [(11, 20), (13, 16), (15, 16), (17, 20)], MUS[2]) ; c.r(27, 21, 35, 24, BLU[2]); P(c, [(26, 21), (31, 16), (36, 21)], RED[2]); c.r(46, 19, 47, 22, I); c.r(45, 20, 48, 20, I); c.r(44, 23, 49, 28, IRN[4]); c.r(46, 25, 47, 28, I)                                          # a lamp, a roof, the chapel
    c.r(59, 17, 63, 25, WHT[1]); c.r(59, 17, 63, 17, BLU[2]); [c.r(59, y, 63, y, BLU[2]) for y in (20, 23)]; [c.r(12, y, 21, y, I) for y in (36, 41, 46)]; [c.r(x, 36, x, 46, I) for x in (12, 21)]; c.r(15, 38, 17, 39, GRN[2]); c.r(29, 33, 35, 38, SCH_[2]); c.r(30, 35, 33, 35, WHT[3]); c.on(ell(w, h, 48, 39, 5, 3), GRN[3]); c.r(48, 39, 48, 43, I); c.r(60, 38, 64, 38, I); c.r(60, 41, 63, 41, I); c.r(60, 44, 64, 44, I)      # windows, the streets, the slate, trees
    if step == 0:
        k_ = poly(w, h, [(5, 46), (5, 52), (70, 19), (70, 13)]); c.on(k_, OUT); c.on(k_ & ~edge(k_), WIN_[2]); c.on(k_ & ~edge(k_) & ~np.roll(k_ & ~edge(k_), 1, 0), WIN_[3]); [(P(c, q, WIN_[1]), P(c, r_, WIN_[2])) for q, r_ in (([(1, 47), (5, 45), (5, 53), (1, 55)], [(3, 46), (8, 44), (8, 51), (3, 53)]), ([(70, 12), (74, 10), (74, 18), (70, 20)], [(67, 14), (72, 11), (72, 18), (67, 21)]))]
    if step == 2:
        for i, (x, y, n, m) in enumerate(S_[:8]):
            stamp(c, x + n - 6, y + m - 5, ('....a', '...aa', 'a.aa.', 'aaa..', '.a...'), {'a': GRN[2]})
    return c


SCH_ = ['#1a3a34', '#2a5a4c', '#3e7a66', '#649c82', '#9cc8aa']


def stand():
    """the speaker's stand, teal and gilt, the hall's own tower on it; a gavel, a glass, the 1952 agenda with one item. Canvas 40 x 56, foot (20, 48)"""
    w, h, F = 40, 56, 48
    c = Cv(w, h); ys, xs = grid(w, h); c.r(6, F - 5, 33, F, OUT); c.r(7, F - 4, 32, F - 1, MAH[2]); c.r(7, F - 4, 32, F - 4, MAH[4]); P(c, [(9, 15), (30, 15), (29, F - 5), (10, F - 5)], MAH[3]); c.r(10, 17, 10, F - 6, MAH[5]); c.r(28, 17, 28, F - 6, MAH[1]); bx(c, 13, 20, 26, F - 8, TEA, 2); c.r(18, 28, 21, 37, BRS[3]); c.r(18, 24, 21, 27, COP[2]); c.r(19, 22, 20, 23, COP[3]); c.r(15, 34, 24, 37, BRS[2]); c.r(19, 29, 20, 30, OUT); c.r(19, 35, 20, 37, OUT)
    k = poly(w, h, [(8, 6), (31, 6), (35, 14), (4, 14)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, MAH[4]); c.on(j & (ys < 8), MAH[5]); c.r(4, 14, 35, 17, OUT); c.r(5, 15, 34, 16, MAH[3]); c.r(5, 15, 34, 15, MAH[5]); P(c, [(12, 7), (21, 7), (21, 12), (11, 12)], PAP[4]); c.r(14, 9, 18, 9, OAK[1]); c.r(13, 11, 16, 11, PAP[0]); stamp(c, 23, 7, ('.OOO...', 'OhmO...', 'OhmOOO.', 'OhmhhhO', 'OmmOOO.', '.OO....'), {'O': OUT, 'h': OAK[5], 'm': OAK[3]}); c.r(7, 4, 10, 10, OUT); c.r(8, 5, 9, 9, '#c8dede'); c.r(8, 7, 9, 9, BLU[3]); return c


# ---------------------------------------------------------------- the floor of the hall
def model(lit=False):
    """Main Street under glass, somebody's winter's work: the church, the hall with its copper tower, the shop, the bridge. One small window has a light in it. Canvas 94 x 72, foot (47, 64): its edge to her hip"""
    w, h, F = 94, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 24
    for x in (8, 79):
        c.r(x, T + 4, x + 5, F, OUT); c.r(x + 1, T + 4, x + 4, F - 1, MAH[3]); c.r(x + 1, T + 4, x + 1, F - 1, MAH[5]); c.r(x - 1, F - 4, x + 6, F, OUT); c.r(x, F - 3, x + 5, F - 1, MAH[2]); c.r(x, F - 3, x + 5, F - 3, MAH[4])
    c.r(14, F - 9, 79, F - 7, OUT); c.r(15, F - 8, 78, F - 8, MAH[3]); k = poly(w, h, [(9, T - 17), (84, T - 17), (90, T), (3, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GRN[2]); c.on(j & (ys < T - 12), GRN[3]); r = np.random.default_rng(3); [c.px(int(r.integers(8, 86)), int(r.integers(T - 15, T - 1)), GRN[1] if q % 2 else GRN[3]) for q in range(60)]
    c.r(3, T, 90, T + 5, OUT); c.r(4, T + 1, 89, T + 4, MAH[3]); c.r(4, T + 1, 89, T + 1, MAH[5]); c.r(4, T + 4, 89, T + 4, MAH[1]); c.r(32, T + 1, 61, T + 4, OUT); c.r(33, T + 2, 60, T + 3, BRS[2]); c.r(33, T + 2, 60, T + 2, BRS[3])
    c.on(poly(w, h, [(5, T - 6), (89, T - 6), (90, T - 2), (4, T - 2)]) & j, PAP[1]); c.on(poly(w, h, [(5, T - 6), (89, T - 6), (89, T - 5), (5, T - 5)]) & j, PAP[3]); c.on(poly(w, h, [(72, T - 16), (77, T - 16), (84, T - 1), (77, T - 1)]) & j, BLU[2]); c.on(poly(w, h, [(73, T - 16), (74, T - 16), (79, T - 1), (78, T - 1)]) & j, BLU[4]); c.r(74, T - 8, 85, T - 2, OUT); c.r(75, T - 7, 84, T - 3, OAK[4]); c.r(75, T - 7, 84, T - 7, OAK[5]); [c.r(x, T - 6, x, T - 3, OAK[2]) for x in range(77, 84, 3)]
    def house(x, y, n, m, wall, roof, t=5, win=1):
        c.r(x, y - m, x + n, y, OUT); c.r(x + 1, y - m, x + n - 1, y - 1, wall[2]); c.r(x + 1, y - m, x + 2, y - 1, wall[3]); c.r(x + n - 1, y - m, x + n - 1, y - 1, wall[1]); P(c, [(x - 1, y - m), (x + 3, y - m - t), (x + n - 3, y - m - t), (x + n + 1, y - m)], roof[2]); c.r(x + 3, y - m - t + 1, x + n - 4, y - m - t + 1, roof[3]); [c.r(q, y - m + 3, q + 1, y - m + 4, win if isinstance(win, str) else IRN[1]) for q in range(x + 3, x + n - 2, 4)]; c.r(x + n // 2, y - 4, x + n // 2 + 1, y - 1, OAK[0])
    house(9, T - 7, 13, 9, RED, IRN); house(24, T - 8, 11, 8, PAP, OAK, 5)
    c.r(40, T - 20, 56, T - 7, OUT); c.r(41, T - 19, 55, T - 8, PAP[3]); c.r(55, T - 19, 55, T - 8, PAP[1]); P(c, [(39, T - 20), (43, T - 25), (53, T - 25), (57, T - 20)], COP[1]); c.r(43, T - 24, 53, T - 24, COP[3]); c.r(45, T - 34, 51, T - 24, OUT); c.r(46, T - 32, 50, T - 25, PAP[3]); c.r(47, T - 31, 49, T - 29, WHT[4]); c.px(48, T - 30, OUT); P(c, [(44, T - 33), (48, T - 38), (52, T - 33)], COP[2]); [c.r(x, T - 17, x + 1, T - 14, TEA[1]) for x in (43, 46, 50, 53)]; c.r(47, T - 12, 49, T - 8, TEA[2])      # the hall
    house(60, T - 9, 10, 8, WHT, WIN_, 5); c.r(62, T - 24, 66, T - 16, OUT); c.r(63, T - 23, 65, T - 17, WHT[3]); P(c, [(61, T - 23), (64, T - 32), (67, T - 23)], IRN[3]); c.px(64, T - 33, BRS[3])                                                                                      # the church
    for x, y in ((6, T - 5), (36, T - 9), (58, T - 7), (71, T - 9), (88 - 1, T - 3)):
        c.r(x, y - 1, x, y, OAK[1]); disc(c, x + .5, y - 3.5, 2.2, 2.6, MUS[2] if x % 2 else GRN[1])
    c.r(28, T - 13, 29, T - 12, '#ffd867'); lit and c.on((np.hypot(xs - 28.5, ys - T + 12.5) < 3) & c.m & (c.a.sum(2) > 200 if c.a.ndim == 3 else True), '#ffe9a0')
    # the glass over it: a lit edge, two gleams
    [c.px(x, y, '#dcecec') for x, y in ((8, T - 18), (85, T - 18))]; return c


def bench():
    """a waiting bench: nobody's number has come up; a newspaper, somebody's glove. Canvas 78 x 48, foot (39, 40)"""
    w, h, F = 78, 48, 40
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 14
    for x in (8, 65):
        c.r(x, T + 3, x + 4, F, OUT); c.r(x + 1, T + 3, x + 3, F - 1, IRN[2]); c.r(x + 1, T + 3, x + 1, F - 1, IRN[4]); c.r(x - 2, F - 3, x + 6, F, OUT); c.r(x - 1, F - 2, x + 5, F - 1, IRN[3])
    c.r(7, 6, 70, T, OUT); [(c.r(8, y, 69, y + 3, OAK[3]), c.r(8, y, 69, y, OAK[5]), c.r(8, y + 4, 69, y + 4, OUT)) for y in (7, 12, 17)]; c.r(8, 22, 69, T, OAK[1])
    k = poly(w, h, [(8, T - 3), (69, T - 3), (73, T + 2), (4, T + 2)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys == T - 2), OAK[5]); c.r(4, T + 2, 73, T + 5, OUT); c.r(5, T + 3, 72, T + 4, OAK[2]); c.r(5, T + 3, 72, T + 3, OAK[4])
    for x in (4, 36, 68):                                                                                             # iron arms: three, so nobody lies down
        c.r(x, 13, x + 5, 16, OUT); c.r(x + 1, 14, x + 4, 15, IRN[3]); c.r(x + 1, 14, x + 4, 14, IRN[5]); c.r(x + 1, 16, x + 3, T + 1, OUT); c.r(x + 2, 16, x + 2, T + 1, IRN[4])
    P(c, [(13, T - 5), (28, T - 6), (31, T), (12, T + 1)], PAP[3]); c.r(15, T - 4, 27, T - 4, OUT); [c.r(15, y, 28 - y % 3, y, PAP[0]) for y in (T - 2,)]; stamp(c, 50, T - 5, ('...OOOOOOO..', '..OccccccwO.', '..OwcwcwcwO.', '.OOaaaaaaaO.', 'OabOaaaaaabO', 'ObaOaaaaaabO', '.OOOabOabObO', '..OaObaObOaO', '..OaObaObOaO', '..OaObaObOaO', '..OaObOOOObO', '...OOO...OO.'), {'O': OUT, 'a': WIN_[4], 'b': WIN_[3], 'c': WHT[2], 'w': WHT[4]}); return c


def folded(c, x, F, Q, lean=2, card=False):
    """a folding chair shut, from the front: two rails, a back board, the seat turned up between them, air above and under it, a rung, two feet. 36 high"""
    X = lambda y: x + int(round((F - y) * lean / 36.))
    for y in range(F - 36, F + 1):
        for d in (0, 13):
            u = X(y) + d; c.r(u, y, u + 3, y, OUT); F - 36 < y < F and c.r(u + 1, y, u + 2, y, Q[3]) is None and c.px(u + 1, y, Q[4])
    for a, b, q in ((34, 28, 3), (21, 8, 2), (5, 4, 2)):                                                               # the back board, the seat, the rung
        for y in range(F - a, F - b + 1):
            u = X(y); c.r(u + 3, y, u + 13, y, OUT if y in (F - a, F - b) else Q[q]); y == F - a + 1 and c.r(u + 4, y, u + 12, y, Q[q + 2]); F - a < y < F - b and c.px(u + 4, y, Q[q + 1])
    u = X(F - 15); c.r(u + 5, F - 24, u + 6, F - 22, IRN[4]); c.r(u + 10, F - 24, u + 11, F - 22, IRN[4])               # the hinges
    if card:
        P(c, [(u + 4, F - 19), (u + 13, F - 20), (u + 14, F - 10), (u + 5, F - 9)], PAP[4]); c.r(u + 6, F - 17, u + 11, F - 16, RED[2]); c.r(u + 6, F - 14, u + 12, F - 14, PAP[0]); c.r(u + 7, F - 12, u + 11, F - 12, PAP[0])


def chairs(n=3):
    """the folding chairs for the meeting on a low truck, two shut and one half open; a card: DO NOT TAKE. In the eleventh chapter they've been taken, and carried to the church. Canvas 52 x 58, foot (26, 50): a chair's height"""
    w, h, F = 52, 58, 50
    c = Cv(w, h); c.r(3, F - 4, 48, F - 1, OUT); c.r(4, F - 3, 47, F - 2, IRN[2]); c.r(4, F - 3, 47, F - 3, IRN[4]); [disc(c, x, F - 1, 1.4, 1.4, IRN[3]) for x in (8, 43)]
    if not n:                                                                                                         # the empty truck, its handle, the card face up on it
        c.r(45, F - 26, 48, F - 4, OUT); c.r(46, F - 25, 47, F - 4, IRN[4]); c.r(40, F - 27, 48, F - 24, OUT); c.r(41, F - 26, 47, F - 25, IRN[4]); P(c, [(15, F - 10), (29, F - 11), (31, F - 5), (14, F - 5)], PAP[4]); c.r(17, F - 9, 27, F - 9, RED[2]); c.r(17, F - 7, 28, F - 7, PAP[0]); return c
    G = F - 4; folded(c, 9, G - 1, TEA[:1] + TEA[1:] + ['#c4e2da'], 4); folded(c, 3, G, OAK, 3, True)
    # the open one, from the side: the long rail runs from the back's top to the front foot, the short one crosses it under the seat
    for dx, dy, a, b, d in ((5, -3, OAK[2], OAK[3], OAK[1]), (0, 0, OAK[3], OAK[5], OAK[2])):
        bar(c, (28 + dx, G - 17 + dy), (42 + dx, G + dy), 2, a, b, d); bar(c, (41 + dx, G - 34 + dy), (28 + dx, G + dy), 2, a, b, d)
        if dx:
            P(c, [(38, G - 34), (41, G - 38), (47, G - 38), (44, G - 28), (39, G - 28)], OAK[3]); c.r(41, G - 36, 45, G - 36, OAK[5]); c.r(41, G - 32, 43, G - 32, OAK[4])
    k = poly(c.w, c.h, [(24, G - 17), (30, G - 21), (43, G - 21), (38, G - 17)]); c.on(k, OUT); c.on(k & ~edge(k), OAK[5]); c.r(24, G - 17, 38, G - 15, OUT); c.r(25, G - 16, 37, G - 16, OAK[3]); return c


FACES = (("....gggg..", "...gGGGGg.", "..gGffffg.", "..gfffffs.", "..feffes..", "..ffnfsS..", "..gGGGGg..", "..gGhGGg..", "...gGGg...", "...gGg....", ".kkkWkkkk.", "kKKkWkkkkk", "kKKkRkkkkk", "kKKkRkkkkk", "kKkkkkkkkk"),
         ("..........", "...bbbb...", "..bBBbbb..", ".bBffffbb.", ".bfeffesb.", ".bfffnfsb.", ".bbfrrsbb.", "..bffssb..", "....fs....", "...wfsw...", "..vwwwwv..", ".vVvwwvvv.", ".vVvvMvvv.", "vVVvvvvvvv", "vVvvvvvvvv"),
         ("...oooo...", "..oOOOoo..", ".oOfffooo.", ".offffsoo.", ".eoefssoo.", "nfoffssao.", ".fffmmso..", "..mMmms...", "..fffss...", "....fs....", "...tWWt...", ".ttTWWttt.", "tTTtWttttt", "tTTtttttt.", "tTtttttttt"))


def lost():
    """two pigeonholes of drawers: MISSING, LOST; on top what's been handed in and never claimed: a child's mitten, spectacles, one boot, a doll with her coat on. Canvas 50 x 66, foot (25, 58)"""
    w, h, F = 50, 66, 58
    c = Cv(w, h); T = F - 38; c.r(4, T, 45, F, OUT); c.r(5, T + 1, 44, F - 1, TEA[2]); c.r(5, T + 1, 5, F - 1, TEA[4]); c.r(44, T + 1, 44, F - 1, TEA[0]); c.r(2, T - 3, 47, T + 2, OUT); c.r(3, T - 2, 46, T + 1, TEA[3]); c.r(3, T - 2, 46, T - 2, TEA[4])
    for i, s in enumerate(('MISSING', 'LOST', 'FOUND')):
        y = T + 4 + i * 11; c.r(7, y, 42, y + 10, OUT); c.r(8, y + 1, 41, y + 9, TEA[2]); c.r(8, y + 1, 41, y + 1, TEA[4]); n = wide(s); c.r(25 - n // 2 - 2, y + 2, 25 + n // 2 + 2, y + 8, PAP[3]); txt(c, 25 - n // 2, y + 3, s, RED[1] if i == 0 else OAK[0]); i == 0 and c.r(8, y - 2, 41, y - 1, PAP[2])
    c.r(7, T - 13, 13, T - 3, OUT); c.r(7, T - 6, 17, T - 3, OUT); c.r(8, T - 12, 12, T - 4, OAK[2]); c.r(8, T - 12, 8, T - 4, OAK[4]); c.r(12, T - 5, 16, T - 4, OAK[2]); c.r(8, T - 12, 12, T - 11, OAK[4])
    stamp(c, 19, T - 8, ('.oooo.', 'orrrro', 'orRRro', 'orrrro', '.oooo.'), {'o': OUT, 'r': RED[2], 'R': RED[4]}); c.r(24, T - 6, 26, T - 4, RED[2])
    c.r(29, T - 5, 32, T - 3, OUT); c.r(34, T - 5, 37, T - 3, OUT); c.px(30, T - 4, BLU[4]); c.px(35, T - 4, BLU[4]); c.px(33, T - 5, OUT)
    disc(c, 42, T - 15, 3, 3, '#f0c8a4'); c.r(39, T - 19, 44, T - 16, OUT); c.r(40, T - 18, 44, T - 17, MUS[2]); c.px(41, T - 15, OUT); c.px(43, T - 15, OUT); P(c, [(39, T - 12), (45, T - 12), (46, T - 3), (38, T - 3)], WIN_[2]); c.px(42, T - 9, BRS[3]); c.px(42, T - 6, BRS[3]); return c


def big_chair():
    """the chair somebody's been in for twenty years: green leather, buttoned, worn pale in the middle, on five feet. Canvas 42 x 54, foot (21, 46): to her chest"""
    w, h, F = 42, 54, 46
    c = Cv(w, h); ys, xs = grid(w, h); H = F - 5
    for q, a in (((7, F - 4), 2), ((34, F - 4), 2), ((13, F), 3), ((28, F), 3), ((21, F - 6), 2)):                        # five feet: two in front, two at the sides, one behind
        bar(c, (20, H - 1), q, 2, OAK[a], OAK[a + 2], OAK[1]); c.r(q[0] - 1, q[1] - 1, q[0] + 2, q[1] + 2, OUT); c.r(q[0], q[1], q[0] + 1, q[1] + 1, IRN[3])
    c.r(18, H - 6, 23, H + 1, OUT); c.r(19, H - 6, 22, H, IRN[3]); c.r(19, H - 6, 19, H, IRN[5])
    k = poly(w, h, [(8, H - 11), (7, H - 26), (11, H - 32), (17, H - 33), (24, H - 33), (30, H - 32), (34, H - 26), (33, H - 11)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GRN[1]); v = (xs - 20) * .75 + (ys - (H - 21)); c.on(j & (v < 2), GRN[2]); c.on(j & (v < -10), GRN[3]); c.on(j & (v > 14), GRN[0]); c.on(j & (np.hypot((xs - 15) / 5., (ys - H + 28) / 2.2) < 1), GRN[4])
    for y, X in ((H - 27, (15, 21, 27)), (H - 21, (12, 18, 24, 30)), (H - 16, (15, 21, 27))):                          # buttons, a pull in the leather to the right of each
        for x in X:
            c.px(x, y, OUT); c.px(x + 1, y + 1, GRN[0]); c.px(x - 1, y - 1, GRN[4] if x < 24 else GRN[2])
    k = poly(w, h, [(7, H - 12), (34, H - 12), (36, H - 7), (33, H - 5), (8, H - 5), (5, H - 7)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GRN[2]); c.on(j & (ys < H - 9), GRN[3]); c.on(j & (np.hypot((xs - 19) / 8., (ys - H + 10) / 1.6) < 1), GRN[4]); c.on(j & (xs > 31), GRN[1])
    for x, a in ((3, 0), (33, 1)):                                                                                    # arms
        c.r(x, H - 18, x + 5, H - 15, OUT); c.r(x + 1, H - 17, x + 4, H - 16, OAK[3]); c.r(x + 1, H - 17, x + 4 - a, H - 17, OAK[5 - a]); c.r(x + 1, H - 15, x + 4, H - 7, OUT); c.r(x + 2, H - 15, x + 3, H - 8, OAK[2]); a or c.r(x + 2, H - 15, x + 2, H - 8, OAK[4])
    return c


def desk(lit=False):
    """the big desk: a drawer for the forms, a drawer for the forms that ask for a form, one that isn't for forms and stands open a crack. A hundred pencils, all sharp. Canvas 74 x 60, foot (37, 52)"""
    w, h, F = 74, 60, 52
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 26
    c.r(24, T + 4, 49, F - 6, OUT); c.r(25, T + 5, 48, F - 7, OAK[1])
    for x in (5, 49):
        c.r(x, T + 4, x + 19, F, OUT); c.r(x + 1, T + 5, x + 18, F - 1, OAK[2]); c.r(x + 1, T + 5, x + 1, F - 1, OAK[4])
        for i, y in enumerate((T + 6, T + 12, T + 18)):
            o = 1 if x > 9 and i == 2 else 0; c.r(x + 2 - o, y, x + 17 + o, y + 6, OAK[0]); c.r(x + 3 - o, y + o, x + 16 + o, y + 5, OAK[3]); c.r(x + 3 - o, y + o, x + 16 + o, y + o, OAK[5]); c.r(x + 8, y + 3, x + 11, y + 4, BRS[2]); c.px(x + 8, y + 3, BRS[3]); not o and c.r(x + 4, y + 2, x + 6, y + 3, PAP[3]); o and (c.r(x + 4, y - 1, x + 8, y, WIN_[2]), c.r(x + 11, y - 1, x + 14, y, PAP[1]))      # a strap, a handle: something's packed
    k = poly(w, h, [(7, T - 12), (66, T - 12), (70, T), (3, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys < T - 10), OAK[5]); c.on(poly(w, h, [(22, T - 10), (52, T - 10), (54, T - 2), (20, T - 2)]), WIN_[1]); c.on(poly(w, h, [(23, T - 9), (51, T - 9), (53, T - 3), (21, T - 3)]), WIN_[2]); c.r(3, T, 70, T + 4, OUT); c.r(4, T + 1, 69, T + 3, OAK[3]); c.r(4, T + 1, 69, T + 1, OAK[5])
    for i in range(6):
        c.r(8 + i % 2, T - 4 - i * 2, 19 + i % 2, T - 2 - i * 2, OUT); c.r(9 + i % 2, T - 3 - i * 2, 18 + i % 2, T - 3 - i * 2, PAP[3 if i % 2 else 2])
    P(c, [(29, T - 9), (42, T - 9), (43, T - 4), (28, T - 4)], PAP[4]); [c.r(31, y, 40, y, PAP[0]) for y in (T - 7, T - 5)]; c.r(45, T - 9, 49, T - 3, OUT); c.r(46, T - 6, 48, T - 4, IRN[2]); c.r(46, T - 8, 48, T - 7, OAK[3]); c.r(46, T - 12, 48, T - 9, OAK[4]); c.r(46, T - 12, 46, T - 9, OAK[5])                                                                            # a form; the rubber stamp
    [c.r(x, T - 15 - (x % 3 == 0), x, T - 9, MUS[2] if x % 2 else RED[2]) for x in range(55, 60)]; [c.px(x, T - 16 - (x % 3 == 0), OUT) for x in range(55, 60)]; c.r(54, T - 9, 60, T - 3, OUT); c.r(55, T - 8, 59, T - 4, TEA[2]); c.r(55, T - 8, 55, T - 4, TEA[4])
    c.on(ell(w, h, 64, T - 4, 3.6, 1.8), OUT); c.r(63, T - 15, 65, T - 4, OUT); c.r(64, T - 15, 64, T - 4, BRS[3]); k = poly(w, h, [(58, T - 16), (60, T - 22), (68, T - 22), (71, T - 16)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#ffe9a0' if lit else PAP[3]); c.on(j & (xs > 67), PAP[1] if not lit else '#f0c070'); c.r(60, T - 17, 69, T - 17, WIN_[2]); return c


def vote():
    """a table with a green cloth where the vote was counted: a box with a slot, slips in two heaps, not alike. Canvas 72 x 62, foot (36, 54)"""
    w, h, F = 72, 62, 54
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 25; [(c.r(x, F - 14, x + 4, F, OUT), c.r(x + 1, F - 14, x + 3, F - 1, MAH[3]), c.r(x + 1, F - 14, x + 1, F - 1, MAH[5])) for x in (7, 60)]
    k = rect(w, h, 3, T, 68, T + 12) | poly(w, h, [(7, T - 11), (64, T - 11), (68, T), (3, T)]); c.on(k, OUT); j = poly(w, h, [(8, T - 10), (63, T - 10), (67, T), (4, T)]); c.on(j, GRN[2]); c.on(j & (ys < T - 8), GRN[3])
    c.r(3, T, 3, T + 14, OUT); c.r(68, T, 68, T + 14, OUT)
    for x in range(4, 68):
        q = np.sin((x + 3 * np.sin(x * .13)) * .48); d = int(round(q)); c.r(x, T + 1, x, T + 5, GRN[2]); c.r(x, T + 6 - 2 * (q > .5), x, T + 14 + d, GRN[3] if q > .5 else GRN[1] if q < -.45 else GRN[2]); c.r(x, T + 11 + d, x, T + 12 + d, BRS[2 if q > -.45 else 1]); c.px(x, T + 15 + d, OUT)
    c.r(4, T, 67, T, GRN[4]); c.r(27, T - 21, 47, T - 4, OUT); c.r(28, T - 16, 46, T - 5, MAH[3]); c.r(28, T - 16, 28, T - 5, MAH[5]); c.r(45, T - 16, 46, T - 5, MAH[1]); c.r(28, T - 20, 46, T - 17, MAH[4]); c.r(28, T - 20, 46, T - 20, MAH[5]); c.r(32, T - 19, 42, T - 18, OUT); P(c, [(35, T - 27), (40, T - 26), (39, T - 18), (34, T - 18)], PAP[4]); c.r(34, T - 12, 41, T - 7, OUT); c.r(35, T - 11, 40, T - 8, BRS[2]); c.px(37, T - 9, OUT); c.px(38, T - 9, OUT); c.r(35, T - 11, 40, T - 11, BRS[3])
    for i in range(7):                                                                                                # a high heap, a low one
        c.r(12 + i % 3, T - 4 - i * 2, 21 + i % 2, T - 2 - i * 2, OUT); c.r(13 + i % 3, T - 3 - i * 2, 20 + i % 2, T - 3 - i * 2, PAP[4 if i % 2 else 3])
    c.r(53, T - 5, 61, T - 2, OUT); c.r(54, T - 4, 60, T - 3, PAP[4]); c.r(55, T - 9, 59, T - 6, OUT) if 0 else None; bar(c, (24, T - 3), (18, T - 1), 0, MUS[2]); return c


def ladder():
    """somebody began on the frieze: steps, a pot of teal, a brush gone hard, a stencil of one leaf. Canvas 50 x 78, foot (25, 70)"""
    w, h, F = 50, 78, 70
    c = Cv(w, h); ys, xs = grid(w, h); [bar(c, (x, 12), q, 2, OAK[2], OAK[3], OAK[1]) for x, q in ((21, (13, F - 8)), (33, (41, F - 8)))]; c.r(16, 40, 39, 41, IRN[2])
    for x, q in ((17, 7), (32, 42)):                                                                                  # the front pair, five treads
        bar(c, (x, 9), (q, F - 1), 3, OAK[3], OAK[5], OAK[1])
    for i in range(5):
        y = 20 + i * 10; d = int(round((y - 9) * 10 / 60.)); c.r(16 - d, y, 35 + d, y + 3, OUT); c.r(17 - d, y + 1, 34 + d, y + 2, OAK[4]); c.r(17 - d, y + 1, 34 + d, y + 1, OAK[5])
    k = poly(w, h, [(14, 5), (37, 5), (40, 10), (11, 10)]); c.on(k, OUT); c.on(k & ~edge(k), OAK[4]); c.r(13, 9, 38, 9, OAK[5]); c.r(11, 10, 40, 12, OUT); c.r(12, 11, 39, 11, OAK[3])
    c.r(22, 24, 32, 30, OUT) if 0 else None; c.r(19, 31, 30, 40, OUT); c.r(20, 33, 29, 39, IRN[4]); c.r(20, 33, 21, 39, IRN[5]); c.r(20, 32, 29, 33, TEA[2]); c.r(24, 34, 25, 38, TEA[2]); c.px(27, 34, TEA[2]); bar(c, (28, 33), (33, 25), 1, OAK[4]); [c.px(int(round(24.5 + 5 * np.cos(a))), int(round(31 - 5 * np.sin(a))), IRN[4]) for a in np.linspace(.2, 2.9, 14)]
    P(c, [(20, 47), (33, 46), (34, 59), (21, 60)], PAP[3]); c.on(np.hypot((xs - 27) / 4.6, (ys - 53) / 3) < 1, MUS[2]); c.r(23, 53, 31, 53, PAP[3]); c.px(22, 48, IRN[4]); return c


def palm():
    """a palm in a tub. Somebody waters it. Nobody's said who. Canvas 62 x 76, foot (31, 68)"""
    w, h, F = 62, 76, 68
    c = Cv(w, h); ys, xs = grid(w, h)
    # from, to, how far it arches, how wide, its shade, where its edge is cut in
    L = [((31, 42), (17, 7), 3, 4.6, 0, (17, 33, 46)), ((32, 42), (45, 10), 5, 5.4, 0, (22, 40)), ((31, 40), (30, 3), 0, 3.4, 1, (30,)), ((31, 45), (56, 25), 13, 6.4, 1, (20, 31, 44)), ((31, 45), (7, 20), 12, 5.6, 1, (26, 38, 50)), ((31, 47), (54, 45), 12, 5., 1, (24, 43)), ((31, 47), (5, 43), 15, 6.6, 1, (18, 29, 41, 51))]
    for n, (a, b, up, fat, lit, cuts) in enumerate(L):
        Q = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - up * np.sin(np.pi * t) * .8, 1.1 + fat * np.sin(np.pi * min(1, t * (.86 + .05 * (n % 3)) + .07))) for t in np.linspace(.12, 1, 60)]; k = np.zeros((h, w), bool); D = np.full((h, w), 99.); I = np.zeros((h, w), int)
        for i, (X, Y, m) in enumerate(Q):
            d = np.hypot(xs - X, ys - Y); k |= d < m; I[d < D] = i; D = np.minimum(D, d)
        X_, Y_ = np.array([q[0] for q in Q]), np.array([q[1] for q in Q]); tx, ty = np.gradient(X_), np.gradient(Y_); side = (xs - X_[I]) * ty[I] - (ys - Y_[I]) * tx[I]; side = side if b[0] > a[0] else -side; along = I + D * 1.9
        for i, q in enumerate(cuts):                                                                                  # the blade is torn between its ribs, never in the same place
            k &= ~((np.abs(along - q) < .5 + .32 * D) & (D > 1.8) & ((side > 0) == ((i + n) % 2 == 0)))
        c.on(k, OUT); j = k & ~edge(k); c.on(j, GRN[1 + lit]); c.on(j & (side > 0), GRN[2 + lit]); c.on(j & (side > 0) & (D > fat * .5) & (I < 40), GRN[3 + lit] if lit else GRN[3]); c.on(j & (side <= 0) & (I < 14), GRN[lit]); c.on(j & (D < .7), GRN[3 + lit]); n in (3, 6) and c.on(j & (np.hypot(xs - b[0], ys - b[1]) < 3.4), MUS[1 if n == 6 else 2])
    for x, y0, d in ((30, 42, 0), (34, 46, 1)):
        c.r(x - 1, y0, x + 3, F - 20, OUT); c.r(x, y0, x + 2, F - 20, OAK[2]); c.r(x, y0, x, F - 20, OAK[4]); [c.r(x, y, x + 2, y, OAK[1]) for y in range(y0 + 3 + d, F - 21, 4)]
    C_ = ['#5a2c1c', '#8e4a2c', '#c07040', '#e09c62', '#f8caa0']; k = poly(w, h, [(17, F - 16), (45, F - 16), (41, F - 1), (38, F), (24, F), (21, F - 1)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, C_[2]); c.on(j & (xs < 24), C_[4]); c.on(j & (xs > 38), C_[1]); c.r(15, F - 19, 47, F - 14, OUT); c.r(16, F - 18, 46, F - 15, C_[3]); c.r(16, F - 18, 20, F - 15, C_[4]); c.r(42, F - 18, 46, F - 15, C_[1])
    c.on(ell(w, h, 31, F - 19, 16, 4), OUT); c.on(ell(w, h, 31, F - 19, 15, 3.1), C_[4]); c.on(ell(w, h, 31, F - 18.6, 13, 2.3), '#3a2418'); [c.r(x, y, x + 1, y, '#5e4030') for x, y in ((21, F - 19), (26, F - 18), (39, F - 19), (36, F - 17))]                                                      # earth in it, dark: it's been watered
    for x, y0 in ((30, F - 26), (34, F - 25)):
        c.r(x - 1, y0, x + 3, F - 19, OUT); c.r(x, y0, x + 2, F - 20, OAK[2]); c.r(x, y0, x, F - 20, OAK[4])
    return c


def banner():
    """the harvest banner on its pole, for the one night a year it's carried: MARROW HOLLOW, a sheaf, moth. Canvas 54 x 96, foot (27, 88)"""
    w, h, F = 54, 96, 88
    c = Cv(w, h); ys, xs = grid(w, h); c.r(25, 5, 28, F - 6, OUT); c.r(26, 6, 27, F - 6, BRS[2]); c.r(26, 4, 26, F - 6, BRS[3]); disc(c, 26.5, 5, 3, 3, BRS[3]); c.on(ell(w, h, 26.5, F - 4, 13, 4.4), OUT); c.on(ell(w, h, 26.5, F - 4.6, 12, 3.2), IRN[2]); c.on(ell(w, h, 23, F - 5.6, 7, 1.4), IRN[4]); c.r(5, 9, 48, 12, OUT); c.r(6, 10, 47, 11, OAK[3]); c.r(6, 10, 47, 10, OAK[5]); [disc(c, x, 10.5, 2, 2, BRS[3]) for x in (5, 48)]
    k = poly(w, h, [(8, 12), (45, 12), (45, 62), (36, 68), (27, 61), (17, 68), (8, 62)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WIN_[2]); c.on(j & (xs < 12), WIN_[3]); c.on(j & (xs > 41), WIN_[1]); [c.on(j & (np.abs(xs - x - np.sin(ys * .1)) < 1) & (ys > 48), WIN_[1]) for x in (17, 33)]; c.on(j & np.roll(edge(k), -2, 0) & (ys > 54), MUS[3]); e = j & ~np.roll(j, 3, 1) | j & ~np.roll(j, -3, 1); c.on(e & (ys > 15), MUS[2])
    txt(c, 27 - wide('MARROW') // 2, 17, 'MARROW', MUS[4]); txt(c, 27 - wide('HOLLOW') // 2, 24, 'HOLLOW', MUS[4])
    for d in (-4, 4, -2, 2, -3, 3, -1, 1, 0):                                                                         # a sheaf: nine ears, the outer ones hanging
        X, Y = 27 + d * 2.3, 34 + d * d * .42
        [c.px(int(round(27 + d * .45 + (X - 27 - d * .45) * t)), int(round(48 + (Y - 48) * t)), MUS[3] if d % 2 else MUS[2]) for t in np.linspace(0, 1, 26)]; [c.px(int(round(27 + d * (.45 + .6 * t))), int(round(50 + 6 * t)), MUS[2] if d % 2 else MUS[3]) for t in np.linspace(0, 1, 10)]
        x, y = int(round(X)), int(round(Y)); c.r(x, y - 3, x, y + 1, MUS[4]); c.r(x + 1, y - 2, x + 1, y, MUS[1]); c.px(x - 1, y - 1, MUS[3])
    c.r(23, 47, 31, 49, TEA[3]); [c.r(x, y, x + n, y, '#3a1a20') for x, y, n in ((38, 40, 1), (39, 41, 1), (14, 53, 1), (36, 57, 0))]; return c


def seal():
    """let into the floor before the door: the town's seal, a tower, two hills, a river, in stone. Everybody walks round it. Canvas 110 x 60, foot (55, 56)"""
    w, h = 110, 60
    c = Cv(w, h); ys, xs = grid(w, h); e = lambda a, b: ell(w, h, 54.5, 29.5, a, b); c.on(e(53, 28.5), SLB[0]); c.on(e(52, 27.6), TEA[1]); c.on(e(50, 26.4), BRS[2]); c.on(e(49, 25.7), TEA[2]); c.on(e(39, 19.6), BRS[2]); c.on(e(38, 19), MAR[3])
    for i, q in enumerate('MARROWHOLLOW'):                                                                            # two words round the ring, upright, as a floor has them; a sheaf stands between them at the top
        a = np.pi * (1.02 + (i + (1.7 if i > 5 else 0)) * .96 / 12.7); X, Y = 54.5 + 44 * np.cos(a), 29.5 + 22.6 * np.sin(a); g = ABC[q]; stamp(c, int(round(X)) - len(g[0]) // 2, int(round(Y)) - 2, [r.replace('b', 'a') for r in g], {'a': MUS[4]})
    stamp(c, 52, 4, ('a.a.a', '.aaa.', '..a..', '.aaa.'), {'a': BRS[3]})
    for i in range(9):
        a = np.pi * (i + 1) / 10.; X, Y = 54.5 + 44 * np.cos(a), 29.5 + 22.6 * np.sin(a); c.r(int(X) - 1, int(Y), int(X) + 1, int(Y), BRS[3]); c.r(int(X), int(Y) - 1, int(X), int(Y) + 1, BRS[3])
    j = e(37, 18.2); c.on(j & (ys > 38), BLU[2]); c.on(j & (ys > 38) & ((xs + (ys % 4) * 3) % 9 < 5) & (ys % 3 == 0), BLU[4]); c.on(j & (np.hypot((xs - 34) / 14., (ys - 40) / 7.) < 1) & (ys < 39), GRN[2]); c.on(j & (np.hypot((xs - 76) / 14., (ys - 40) / 8.) < 1) & (ys < 39), GRN[1])
    c.r(46, 26, 63, 38, OUT); c.r(47, 27, 62, 38, PAP[3]); c.r(61, 27, 62, 38, PAP[1]); P(c, [(44, 27), (48, 22), (61, 22), (65, 27)], COP[1]); c.r(51, 15, 58, 24, OUT); c.r(52, 16, 57, 23, PAP[3]); P(c, [(50, 16), (54, 11), (55, 11), (59, 16)], COP[2]); c.r(54, 18, 55, 20, TEA[0]); c.r(53, 31, 56, 38, TEA[1]); [c.r(x, 30, x + 1, 33, TEA[1]) for x in (49, 59)]; return c


# ---------------------------------------------------------------- what hangs on the wall
def sign():
    """LAND OFFICE, gilt on teal, on two chains. Canvas 64 x 26"""
    w, h = 64, 26
    c = Cv(w, h); [(c.r(x, 1, x + 1, 8, IRN[1]), [c.px(x, y, IRN[4]) for y in (2, 4, 6)]) for x in (10, 52)]; c.r(2, 7, 61, 23, OUT); c.r(3, 8, 60, 22, BRS[2]); c.r(3, 8, 60, 8, BRS[3]); c.r(5, 10, 58, 20, TEA[1]); c.r(5, 10, 58, 10, TEA[0]); txt(c, 32 - wide('LAND OFFICE') // 2, 13, 'LAND OFFICE', MUS[4]); return c


def gas(lit=False):
    """a gas bracket turned electric. Canvas 16 x 30"""
    w, h = 16, 30
    c = Cv(w, h); disc(c, 8, 22, 3, 3, BRS[2]); bar(c, (8, 22), (8, 15), 1, BRS[2], BRS[3]); P(c, [(3, 4), (12, 4), (10, 14), (5, 14)], '#ffeab0' if lit else WHT[3]); c.r(5, 5, 6, 12, WHT[4]); c.r(4, 14, 11, 15, BRS[3]); return c


def mayors():
    """three mayors in one frame: an old man with a beard, a woman with her hair up and a chain, a stout one with a moustache who looks aside; and a fourth space with a card in it. Canvas 54 x 27"""
    w, h = 54, 27
    c = Cv(w, h); bx(c, 0, 0, 53, 26, MAH, 3); key = {'g': '#a8a49c', 'G': '#dcd8d0', 'h': '#f4f0ea', 'f': '#f0cca4', 's': '#cc9c74', 'S': '#a8785a', 'e': OUT, 'n': '#e0b088', 'k': '#241f2c', 'K': '#443c50', 'W': WHT[3], 'R': RED[2], 'b': '#4a2618', 'B': '#7a4630', 'r': '#b04c48', 'w': WHT[2], 'v': WIN_[1], 'V': WIN_[2], 'M': MUS[3], 'o': '#8a4e1e', 'O': '#c07c38', 'a': '#cc9c74', 'm': '#5e3414', 'q': OUT, 't': BLU[1], 'T': BLU[2]}
    for i, g in enumerate(FACES):
        x = 3 + i * 12; B = ((TEA[1], TEA[2]), ('#4c4632', '#6a6246'), ('#5a3430', '#7a4a40'))[i]; c.r(x, 3, x + 11, 22, OUT); c.r(x + 1, 4, x + 10, 21, B[0]); c.r(x + 1, 4, x + 4, 14, B[1]); stamp(c, x + 1, 7, g, key); c.r(x + 3, 24, x + 8, 24, BRS[2])
    c.r(39, 3, 50, 22, OUT); c.r(40, 4, 49, 21, PAP[1]); c.r(40, 4, 49, 4, PAP[0]); c.r(41, 9, 48, 15, OUT); c.r(42, 10, 47, 14, PAP[4]); c.r(43, 12, 46, 12, OAK[2]); c.r(42, 24, 47, 24, BRS[2]); return c


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c); ys, xs = grid(c.w, c.h); a, b = 12, c.w - 13; rng = np.random.default_rng(1952)
    for j in range(0, 12):                                                                                            # stone squares, a pace each way, light and green
        for i in range(0, 17):
            x, y = 12 + i * 32, 100 + j * 26; k = rect(c.w, c.h, x, y, x + 31, y + 25) & fl; Q = (MAR, SLB)[(i + j) % 2]; q = M(Q[2], Q[3] if rng.random() > .5 else Q[1], .25 * rng.random()); c.on(k, q); u, v = rng.integers(3, 26), rng.integers(3, 20)
            for t in range(int(rng.integers(9, 18))):                                                                 # a vein
                X, Y = x + u + t * (1 if (i * j) % 2 else -1), y + v + int(1.6 * np.sin(t * .6 + i)) + t // 3; (x < X < x + 31 and y < Y < y + 25) and c.px(int(X), int(Y), M(q, Q[4], .45))
            c.on(rect(c.w, c.h, x, y, x + 31, y) & fl, M(q, Q[4], .5)); c.on(rect(c.w, c.h, x, y, x, y + 25) & fl, M(q, Q[4], .3)); c.on(rect(c.w, c.h, x, y + 25, x + 31, y + 25) & fl, M(q, Q[0], .5)); c.on(rect(c.w, c.h, x + 31, y, x + 31, y + 25) & fl, M(q, Q[0], .4))
    K.wear(c, fl, [[(8, 9), (6.6, 6.6), (4.4, 4.4)], [(8, 9), (9.6, 6.4), (12.8, 1.8)]], '#f6eedc', .2, 12); not night and K.sun(c, fl, WIN, .26, .1)
    c.r(a, 8, b, 99, PLA[1]); c.r(a, 8, b, 14, MAH[1]); c.r(a, 9, b, 11, MAH[3]); c.r(a, 9, b, 9, MAH[5]); c.r(a, 15, b, 24, TEA[1]); c.r(a, 25, b, 25, MUS[2]); c.r(a, 15, b, 15, TEA[0])                              # a frieze: leaves and sheaves, nobody's touched it up
    for i, x in enumerate(range(a + 4, b - 8, 16)):
        if i % 7 == 4:
            [c.px(x + d, 20 - (d * 5 % 3), TEA[2]) for d in range(1, 9)]; continue
        q = (MUS, WIN_, GRN)[i % 3]; [c.on(np.hypot((xs - x - 4 - d) / 3.2, (ys - 20 - d * .5) / 1.8) < 1, q[3 if d < 0 else 2]) for d in (-3, 3)]; c.r(x + 9, 20, x + 12, 20, MUS[2])
    c.on(rect(c.w, c.h, a, 26, b, 58) & (((xs - a) // 16 + 0) % 2 == 0), M(PLA[1], PLA[2], .6)); c.on(rect(c.w, c.h, a, 26, b, 27), PLA[0])
    k = rect(c.w, c.h, 392, 26, 412, 40) & (np.hypot((xs - 404) / 11., (ys - 26) / 9.) < 1); c.on(k, M(PLA[1], PLA[0], .5))                                                                                                      # damp
    c.r(a, 58, b, 63, OUT); c.r(a, 59, b, 62, MAH[3]); c.r(a, 59, b, 59, MAH[5]); c.r(a, 62, b, 62, MAH[1]); c.r(a, 64, b, 93, MAH[2])
    for x in range(a, b + 1, 32):
        e = min(b, x + 28); c.r(x + 3, 67, e, 90, MAH[1]); c.r(x + 4, 68, e, 90, MAH[2]); c.r(x + 4, 90, e, 90, MAH[4]); c.r(e, 68, e, 90, MAH[4]); c.r(x + 7, 71, e - 4, 86, MAH[3]); c.r(x + 7, 71, e - 4, 71, MAH[1]); c.r(x + 7, 86, e - 4, 86, MAH[4])
    c.r(a, 92, b, 99, OUT); c.r(a, 93, b, 98, MAH[1]); c.r(a, 93, b, 93, MAH[4]); c.r(a, 100, b, 101, M(MAR[0], OUT, .3), fl)
    # tall windows: the square, the bandstand's roof, the hill
    for n, wx in enumerate(WIN):
        x0 = K.px_(wx) - 25; x1 = x0 + 50; S_ = ('#141a2c', '#1e2a46', '#2c3a5e') if night else ('#92c6dc', '#c2e0e6', '#f4f8f2'); T = (lambda d, m: m) if night else (lambda d, m: d); c.r(x0, 17, x1, 60, OUT); c.r(x0 + 1, 18, x1 - 1, 59, PLA[3]); g = rect(c.w, c.h, x0 + 4, 21, x1 - 4, 55); c.r(x0 + 3, 20, x1 - 3, 56, OUT); c.on(g, S_[1]); c.on(g & (ys < 29), S_[0]); night or c.on(g & (np.hypot((xs - x0 - 18 - n * 14) / 9., (ys - 28) / 2.4) < 1), S_[2])
        c.on(g & (ys > 46 - 5 * np.sin((xs - x0) * .06 + n)), T('#8cae74', '#1a2830')); c.on(g & (ys > 49), T('#c4b490', '#28303c'))
        if n == 0:
            c.on(g & rect(c.w, c.h, x0 + 12, 41, x0 + 30, 51), T('#a8573e', '#322632')); c.on(g & poly(c.w, c.h, [(x0 + 9, 42), (x0 + 14, 34), (x0 + 28, 34), (x0 + 33, 42)]), T('#5a4a48', '#1a1c28')); [c.on(g & rect(c.w, c.h, x0 + d, 44, x0 + d + 3, 47), T('#d8e4d8', '#ffd070')) for d in (15, 24)]; c.on(g & (np.hypot((xs - x0 - 40) / 6., (ys - 41) / 8.) < 1), T('#cc8c3a', '#282a36'))
        else:
            c.on(g & poly(c.w, c.h, [(x0 + 14, 40), (x0 + 25, 32), (x0 + 36, 40)]), T('#4a8470', '#1c2e34')); [c.on(g & rect(c.w, c.h, x0 + d, 40, x0 + d + 1, 50), T('#f4ecd8', '#5a5c68')) for d in (16, 22, 28, 33)]; c.on(g & rect(c.w, c.h, x0 + 14, 49, x0 + 36, 50), T('#f4ecd8', '#5a5c68')); c.on(g & (np.hypot((xs - x0 - 8) / 5., (ys - 44) / 6.) < 1), T('#d8a040', '#2a2c38'))
        night or c.on(g & (np.abs(xs - x0 - 8 - (58 - ys) * .5) < 1.2), '#ecf6f4'); c.r(x0 + 24, 20, x0 + 26, 56, OUT); c.r(x0 + 25, 20, x0 + 25, 56, PLA[3]); [(c.r(x0 + 3, y, x1 - 3, y + 2, OUT), c.r(x0 + 4, y + 1, x1 - 4, y + 1, PLA[3])) for y in (31, 43)]
        for s, X in ((0, x0 - 5), (1, x1 - 5)):                                                                       # wine red curtains, tied
            for d in range(11):
                e = 60 - int(abs(d - (2 if s == 0 else 8)) * .3); v = np.sin(d * 1.3); n_ = 44 < 60; [c.px(X + d, y, OUT if d in (0, 10) or y == e else WIN_[3] if v > .5 else WIN_[1] if v < -.5 else WIN_[2]) for y in range(17, e + 1) if not (y > 40 and (d > 7 if s == 0 else d < 3) and y < 52)]
            c.r(X + (0 if s == 0 else 2), 45, X + (8 if s == 0 else 10), 46, BRS[3])
        c.r(x0 - 7, 13, x1 + 7, 17, OUT); c.r(x0 - 6, 14, x1 + 6, 16, BRS[2]); c.r(x0 - 6, 14, x1 + 6, 14, BRS[3]); c.r(x0 - 2, 57, x1 + 2, 61, OUT); c.r(x0 - 1, 58, x1 + 1, 60, PLA[2]); c.r(x0 - 1, 58, x1 + 1, 58, PLA[3])
    hang(c, sign(), 114, 22, .76); hang(c, gas(night), 184, 28, .76); hang(c, gas(night), 372, 28, .76); hang(c, mayors(), 201, 29, .76)
    K.frame(c, DOOR, [OUT, TEA[1], TEA[2], TEA[4]])
    return c


FEET = {'cards': (36, 72), 'safe': (27, 58), 'plans': (36, 54), 'counter': (62, 66), 'counter_n': (62, 66), 'plat': (33, 66), 'level': (24, 56), 'doors': (43, 88), 'doors_o': (43, 88), 'doors_o_n': (43, 88), 'clock': (17, 84), 'clock_go': (17, 84), 'works': (38, 70), 'works_o': (38, 70), 'works_all': (38, 70), 'stand': (20, 48),
        'model': (47, 64), 'model_n': (47, 64), 'bench': (39, 40), 'chairs': (26, 50), 'chairs_out': (26, 50), 'ladder': (25, 70), 'lost': (25, 58), 'chair': (21, 46), 'desk': (37, 52), 'desk_n': (37, 52), 'vote': (36, 54), 'palm': (31, 68), 'banner': (27, 88), 'seal': (55, 56)}
MAKE = {'cards': cards, 'safe': safe, 'plans': plans, 'counter': counter, 'counter_n': lambda: counter(True), 'plat': plat, 'level': level, 'doors': doors, 'doors_o': lambda: doors(True), 'doors_o_n': lambda: doors(True, True), 'clock': clock, 'clock_go': lambda: clock(True), 'works': works, 'works_o': lambda: works(1), 'works_all': lambda: works(2), 'stand': stand,
        'model': model, 'model_n': lambda: model(True), 'bench': bench, 'chairs': chairs, 'chairs_out': lambda: chairs(0), 'ladder': ladder, 'lost': lost, 'chair': big_chair, 'desk': desk, 'desk_n': lambda: desk(True), 'vote': vote, 'palm': palm, 'banner': banner, 'seal': seal}
for _k in PARC:
    FEET['p_' + _k] = FEET['p_' + _k + '_own'] = (33, 67); MAKE['p_' + _k] = lambda k=_k: parcel(k); MAKE['p_' + _k + '_own'] = lambda k=_k: parcel(k, True)
WALLP = {'sign': sign, 'gas': gas, 'mayors': mayors}
FLAT = ('seal',)
DECO = ('doors', 'doors_o', 'doors_o_n') + tuple('p_' + k + o for k in PARC for o in ('', '_own'))
BOX = {'cards': (-1, -.45, 1, 0), 'safe': (-.7, -.45, .7, 0), 'plans': (-.95, -.45, .95, 0), 'counter': (-1.85, -.4, 1.85, 0), 'plat': (-.85, -.35, .85, 0), 'level': (-.55, -.35, .55, 0), 'clock': (-.45, -.35, .45, 0), 'works': (-1.08, -.32, 1.08, 0), 'stand': (-.45, -.35, .45, 0), 'model': (-1.35, -.65, 1.35, 0),
       'bench': (-1.1, -.42, 1.1, 0), 'chairs': (-.6, -.4, .6, 0), 'lost': (-.68, -.4, .68, 0), 'chair': (-.5, -.4, .5, 0), 'desk': (-1.05, -.55, 1.05, 0), 'vote': (-1, -.55, 1, 0), 'palm': (-.5, -.4, .5, 0), 'banner': (-.42, -.3, .42, 0), 'ladder': (-.6, -.4, .6, 0)}
PLACE = [('cards', 1.15, .65), ('safe', 3.0, .7), ('plans', 5.3, .75), ('counter', 4.2, 3.2), ('plat', 7.2, 1.7)] + [('p_' + k, 7.2, 1.73) for k in PARC] + [('level', 9.35, 3.45), ('works', 10.2, 1.7), ('doors', 13.0, -.45), ('clock', 15.3, .6),
         ('stand', 11.05, 4.3), ('lost', 15.15, 3.2), ('bench', 13.2, 5.1), ('chairs', 15.1, 6.0), ('model', 8.0, 5.35), ('chair', 2.75, 5.4), ('desk', 2.75, 6.55), ('banner', .8, 8.7), ('seal', 8.0, 8.55), ('vote', 12.3, 8.0), ('palm', 15.1, 8.75), ('ladder', 5.0, 8.35)]
KEY, PIC, PRE, HER = 'hall', 'room_townhall', 'hl_', (8.0, 7.2)
SPOTS = {'the ladder': (6.1, 8.0), 'the counter': (4.2, 4.15), 'Agnes': (4.7, 2.45), 'the plat': (7.2, 2.4), 'the doors': (13.0, .9), 'the works': (10.2, 2.4), 'the bench': (13.0, 5.6), 'the model': (8.0, 6.1), 'the desk': (2.75, 7.1), 'the vote': (12.3, 8.5), 'lost property': (15.1, 3.7), 'browse a': (12.6, 4.2), 'browse b': (9.0, 6.0), 'browse c': (8.0, 6.2)}
GLOW = [(5.7, 3.1, 48, 175, (255, 212, 140), .86), (3.6, 6.45, 44, 165, (255, 206, 132), .84), (5.6, 0, 58, 120, (255, 206, 136), .66), (11.5, 0, 58, 130, (255, 206, 136), .7), (8, 5.6, 0, 320, (206, 190, 166), .3), (13, 4.4, 0, 230, (214, 190, 158), .3)]
_C = "typeof cp3Ch==='function'&&cp3Ch()"
EXTRA = ("folk:{browse:[[12.6,4.2],[9,6],[8,6.2]],spots:{agnes:[4.7,2.45],dunn:[2.75,5.45]}},seat:{hl_bench:{f:'S',at:[-.6,.6],lift:2}},\n  when:[['hl_doors','hl_doors_o',()=>mendOpen()],['hl_works','hl_works_o',()=>mendOpen()],['hl_works_o','hl_works_all',()=>mendOpen()&&MEND.every(m=>mendS()[m.k])],['hl_clock','hl_clock_go',()=>%s>=14],['hl_chairs','hl_chairs_out',()=>%s===11],"
         "\n   ...['west','east','south','long'].map(k=>['hl_p_'+k,'hl_p_'+k+'_own',()=>!!(S.land&&S.land.own&&S.land.own[k])])]" % (_C, _C))
