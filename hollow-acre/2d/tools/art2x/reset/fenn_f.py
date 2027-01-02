"""fenn_f.py: the mill house, Abel's and Della's, brother and sister. The mill comes in through the wall on the right: its pit wheel, its stones, its flour, on everything. He weighs what there is;
she brings what there will be. Two beds, two chairs, a cradle for whoever is next, a bag by the door that's never been unpacked.

15 paces by 9. roomkit_f.py gives the beam and the side walls; every piece is drawn here by itself. Light from the upper left; by night the bread oven, the lamp on the table, her lantern by the door.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # lines, not furniture: a bar with a lit edge, a round with an outline, a thin shade on the wall
from carp_f import P, grain, stamp                                                                   # an outlined shape in one colour, strokes along the wood, small things dot by dot

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#6a5038', '#a08058', '#bc9a70', '#d0b088', '#e6cca6']                                   # the floor: ash boards, scrubbed white, floured
FLOORC = '#bc9a70'
PLS = ['#b8a284', '#d6c2a0', '#ead9b8', '#f5ead0', '#fffaea']                                   # plaster between the posts
BRN = ['#561d1a', '#7e2c24', '#a04032', '#bc5a44', '#d88468']                                   # the mill's red
STN = ['#524a42', '#7e7468', '#9c9284', '#b8ae9c', '#d4ccb8']                                   # river stone
OAK = ['#2c1a12', '#553622', '#7e5434', '#a6764a', '#c89a68', '#e8c494']
ASH = ['#6e4e2c', '#a07a48', '#c8a066', '#e2c088', '#f4deb0', '#fff2d2']                        # pale wood, worn pale by hands
IRN = ['#17161a', '#2c2b32', '#46464f', '#666872', '#93979d', '#c8cccb']
BRK = ['#5a2a20', '#86422e', '#a85c3e', '#c47a54', '#dc9c74']                                   # bricks
SAK = ['#8a7450', '#b89e70', '#d8c294', '#ecdcb4', '#faf0d2']                                   # sacking
WHT = ['#a49c90', '#ccc4b4', '#e6e0d0', '#f6f2e6', '#ffffff']
RED = ['#5a1a1e', '#94302c', '#c24a38', '#de7454', '#f2a888']
NAV = ['#22304a', '#3a5070', '#5c7899', '#8ca8bc', '#c0d4dc']
SGE = ['#2e4236', '#4c6650', '#70906c', '#9cb88e', '#c8dcb4']
LTH = ['#1c1412', '#3a2620', '#5a3c30', '#7e5644', '#a67c62']                                   # her bag
CRU = ['#6a3414', '#9c5a24', '#c8843a', '#e6ac5c', '#f8d894']                                   # crust
PNK = ['#8a4450', '#b86a74', '#dc949a', '#f0bcbc', '#fce0dc']
STM = '#a04a40'
WP, DP, DOOR, WIN = 15, 9, 7, (5.55,)
LET = {'F': ('bbb', 'b..', 'bb.', 'b..', 'b..'), 'E': ('bbb', 'b..', 'bb.', 'b..', 'bbb'), 'N': ('b..b', 'bb.b', 'b.bb', 'b..b', 'b..b')}


def word(c, cx, y, s, ink):
    x = cx - (sum(len(LET[q][0]) + 1 for q in s) - 1) // 2
    for q in s:
        stamp(c, x, y, LET[q], {'b': ink}); x += len(LET[q][0]) + 1


def bx(c, x0, y0, x1, y1, Q, f=2):
    """a flat face with an outline: light above and on the left, dark below and on the right"""
    c.r(x0, y0, x1, y1, OUT); c.r(x0 + 1, y0 + 1, x1 - 1, y1 - 1, Q[f]); c.r(x1 - 1, y0 + 1, x1 - 1, y1 - 1, Q[f - 1]); c.r(x0 + 1, y1 - 1, x1 - 1, y1 - 1, Q[f - 1]); c.r(x0 + 1, y0 + 1, x0 + 1, y1 - 2, Q[f + 1]); c.r(x0 + 1, y0 + 1, x1 - 2, y0 + 1, Q[f + 1])


def ball(c, m, xs, ys, cx, cy, rx, ry, Q, lo=1):
    """a round body: Q dark to light, its lit side up and to the left"""
    d = ((xs - cx) / rx) * .7 + ((ys - cy) / ry) * .72
    c.on(m, Q[lo + 1]); c.on(m & (d < -.32), Q[lo + 2]); c.on(m & (d < -.72), Q[min(len(Q) - 1, lo + 3)]); c.on(m & (d > .42), Q[lo])


# ---------------------------------------------------------------- along the back
def oven(lit=False):
    """the bread oven, a hive of old brick their grandfather laid from the inside out: its mouth, its iron door stood by, wood in the arch below, the peel, two loaves that came to a pound each. Della's
    copper keeps the water hot. Canvas 128 x 142, foot (64, 134)"""
    w, h, F = 128, 142, 134
    c = Cv(w, h); ys, xs = grid(w, h)
    def bricks(m, ox=0, q=None):
        r = (ys - 200) // 6; X = xs + (r % 2) * 6 + ox; k = (r * 7 + (X // 12) * 5) % 9
        c.on(m, BRK[2]); c.on(m & (k < 2), BRK[3]); c.on(m & (k == 4), M(BRK[1], BRK[2], .4)); c.on(m & (k == 6), M(BRK[2], '#c8a888', .35)); c.on(m & ((ys - 200) % 6 == 0) & (k != 4), M(BRK[3], BRK[4], .3)); c.on(m & (((ys - 200) % 6 == 5) | (X % 12 == 11)), M(BRK[0], BRK[1], .55))
    k = poly(w, h, [(48, 10), (74, 10), (76, 46), (45, 46)]); c.on(k, OUT); j = k & ~edge(k); bricks(j); c.on(j & (xs > 69) & ((ys - 200) % 6 != 5), BRK[1]); c.r(43, 22, 78, 27, OUT); c.r(44, 23, 77, 26, BRK[3]); c.r(44, 23, 77, 23, BRK[4])                                                       # the flue
    k = ((np.hypot((xs - 61) / 52., (ys - 80) / 46.) < 1) & (ys < 84)); c.on(k, OUT); j = k & ~edge(k); bricks(j, 3); s = np.hypot((xs - 61 + 10) / 52., (ys - 80 + 8) / 46.)                             # the hive
    c.on(j & (s > .93) & (xs > 61) & ((ys - 200) % 6 != 5), BRK[1]); c.on(j & (np.hypot((xs - 40) / 17., (ys - 53) / 8.) < 1) & ((ys - 200) % 6 != 5), BRK[3]); c.on(j & (np.hypot((xs - 37) / 9., (ys - 51) / 4.) < 1) & ((ys - 200) % 6 != 5), BRK[4])
    for (x, y, a, b) in ((22, 66, 9, 5), (89, 58, 10, 6), (52, 42, 10, 4)):                                             # limewash that has held in patches
        m = j & (np.hypot((xs - x) / float(a), (ys - y) / float(b)) < 1 + .2 * np.sin(xs * .9)); c.on(m, PLS[1]); c.on(m & (ys < y - 1), PLS[3])
    a1 = (np.hypot((xs - 61) / 25., (ys - 83) / 25.) < 1) & (ys < 84); a0 = (np.hypot((xs - 61) / 17., (ys - 84) / 18.) < 1) & (ys < 84); c.on(a1, OUT); rg = a1 & ~edge(a1) & ~a0; an = np.floor(np.arctan2(84. - ys, xs - 61.) / np.pi * 9.99).astype(int)        # the mouth, an arch of nine
    c.on(rg, STN[2]); c.on(rg & (an % 2 == 0), STN[3]); c.on(rg & (an > 5) & (an % 2 == 0), STN[4]); c.on(rg & ((an != np.roll(an, 1, 1)) | (an != np.roll(an, 1, 0))), STN[0]); c.on(a0, OUT); g = a0 & ~edge(a0); c.on(g, '#2a1614')
    if lit:
        c.on(g & (ys > 74), '#7c2a14'); c.on(g & (ys > 78), '#d8602a'); c.on(g & (ys > 80), '#ffb04a')
        for x, t in ((50, 76), (56, 71), (63, 74), (69, 72), (73, 78)):
            m = g & (np.abs(xs - x) < 3.4 * np.clip((ys - t) / 9., 0, 1)); c.on(m, '#f08a34'); c.on(g & (np.abs(xs - x) < 1.8 * np.clip((ys - t - 3) / 7., 0, 1)), '#ffe08a')
    else:
        c.on(g & (ys > 79), '#6a5c54'); c.on(g & (ys > 81), '#968880'); [c.px(x, 80, '#d8602a') for x in (54, 63, 68)]
    c.r(3, 83, 119, 93, OUT); c.r(4, 84, 118, 89, STN[3]); c.r(4, 84, 118, 84, STN[4]); c.r(4, 90, 118, 92, STN[1]); [c.r(x, 85, x, 89, STN[2]) for x in (33, 58, 91)]                                       # the shelf in front of it
    b = rect(w, h, 8, 93, 114, F); c.on(b, OUT); j = rect(w, h, 9, 93, 113, F - 1); bricks(j, 5); c.on(j & (xs > 107) & ((ys - 200) % 6 != 5), BRK[1]); c.r(9, 93, 113, 94, BRK[0])
    v = ((np.hypot((xs - 40) / 23., (ys - 116) / 17.) < 1) & (ys < 117)) | rect(w, h, 17, 116, 63, F - 1); c.on(v, OUT); g = v & ~edge(v); c.on(g, '#241613')                                    # split wood under it
    for i, (x, y) in enumerate(((24, 127), (34, 128), (44, 127), (55, 128), (29, 119), (40, 119), (50, 120), (35, 111), (46, 111))):
        disc(c, x, y, 4.4, 3.8, ASH[3 if i % 3 else 2]); c.on(ell(w, h, x + 1, y + 1, 2.6, 2), ASH[2 if i % 3 else 1]); c.px(x, y, ASH[0]); c.px(x - 2, y - 2, ASH[4])
    P(c, [(71, 101), (92, 101), (92, 124), (71, 124)], IRN[2]); c.r(72, 102, 91, 102, IRN[4]); c.r(72, 102, 72, 123, IRN[3]); c.r(76, 106, 87, 119, OUT); c.r(77, 107, 86, 118, IRN[1]); c.r(80, 111, 88, 113, OUT); c.r(81, 112, 87, 112, BRS[3])                                       # the ash door
    for (x, y, s) in ((88, 84, 0), (104, 85, 1)):                                                                   # two loaves
        c.on(ell(w, h, x, y - 5, 9.4, 6.6) & (ys < y + 1), OUT); m = ell(w, h, x, y - 5, 8.2, 5.4) & (ys < y); c.on(m, CRU[2]); c.on(m & (ys < y - 5), CRU[3]); c.on(m & (ys > y - 3), CRU[1]); [c.r(x + d, y - 9 + abs(d) // 3, x + d + 1, y - 4, CRU[4]) for d in (-5, 0, 5)]
    k = poly(w, h, [(8, 86), (6, 74), (11, 66), (25, 66), (30, 74), (28, 86)]); c.on(k, OUT); j = k & ~edge(k); Q = ['#6a2c18', '#a04a26', '#cc7440', '#e89c64', '#fcd0a0']; c.on(j, Q[2]); c.on(j & (xs < 13), Q[3]); c.on(j & (xs > 24), Q[1]); c.r(10, 70, 11, 78, Q[4]); c.r(9, 82, 27, 82, Q[1])                             # her copper
    c.r(11, 63, 25, 67, OUT); c.r(12, 64, 24, 66, Q[2]); c.r(12, 64, 18, 64, Q[4]); disc(c, 18, 61, 1.6, 1.4, BRS[3]); P(c, [(28, 74), (36, 67), (38, 69), (30, 80)], Q[2]); [c.r(int(round(18 + 9 * np.cos(a))) - 1, int(round(64 - 11 * np.sin(a))) - 1, int(round(18 + 9 * np.cos(a))) + 1, int(round(64 - 11 * np.sin(a))) + 1, OUT) for a in np.linspace(0, 3.14, 40)]; [c.px(int(round(18 + 9 * np.cos(a))), int(round(64 - 11 * np.sin(a))), Q[3]) for a in np.linspace(0, 3.14, 40)]
    bar(c, (117, 18), (117, F - 3), 2, ASH[3], ASH[5]); P(c, [(110, 18), (112, 6), (117, 3), (122, 6), (125, 18), (122, 30), (112, 30)], ASH[3]); c.r(113, 8, 114, 27, ASH[4]); c.r(121, 10, 122, 28, ASH[2]); grain(c, rect(w, h, 113, 8, 121, 28), ASH[2], 5, 2, (2, 5))                                                    # the peel
    return c


def trough():
    """the kneading trough, hollowed out of one tree. The dough's under its cloth, a good weight. Canvas 96 x 66, foot (48, 58)"""
    w, h, F = 96, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h)
    for (a, b, d, e) in ((20, 36, 11, F - 2), (72, 36, 81, F - 2)):                                                   # splayed legs, a stretcher
        bar(c, (a, b), (d, e), 4, OAK[3], OAK[5], OAK[2])
    c.r(16, F - 14, 80, F - 10, OUT); c.r(17, F - 13, 79, F - 11, OAK[3]); c.r(17, F - 13, 79, F - 13, OAK[4])
    disc(c, 60, F - 19, 13, 4.6, ASH[2]); c.on(ell(w, h, 60, F - 20, 11, 3), ASH[1]); c.on(ell(w, h, 60, F - 20, 11, 3) & ((xs + ys) % 2 == 0), WHT[2])                      # a sieve on it
    k = poly(w, h, [(4, 16), (91, 16), (82, 42), (13, 42)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & (ys > 37), OAK[2]); c.on(j & (xs < 14 + (ys - 16) * .35), OAK[4]); grain(c, j & (ys > 27), OAK[2], 12, 3, (6, 18)); grain(c, j & (ys > 27), OAK[4], 9, 4, (5, 14))
    k = poly(w, h, [(3, 12), (92, 12), (88, 25), (7, 25)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys < 14), OAK[5]); i = poly(w, h, [(9, 14), (86, 14), (83, 23), (12, 23)]); c.on(i, OAK[1]); c.on(i & (ys > 20), WHT[1])                                        # its rim, flour in it
    k = (ell(w, h, 34, 16, 24, 11) | ell(w, h, 24, 12, 13, 9) | ell(w, h, 46, 15, 13, 9)) & (ys < 24); c.on(k, OUT); j = k & ~edge(k); c.on(j, PLS[3]); c.on(j & (np.hypot((xs - 22) / 11., (ys - 9) / 5.) < 1), PLS[4]); c.on(j & ((xs > 53) | (ys > 20)), PLS[2]); c.on(ell(w, h, 19, 15, 4, 2.2), PLS[1]); c.on(ell(w, h, 19, 16, 3, 1.4), PLS[2]); c.r(12, 22, 57, 23, OUT); c.r(12, 22, 57, 22, PLS[1])                  # dough, up over the rim, a thumb's dent in it
    k = poly(w, h, [(30, 6), (38, 4), (48, 6), (57, 13), (60, 26), (62, 33), (54, 31), (47, 34), (40, 29), (34, 31), (31, 24), (33, 14)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (xs > 54), WHT[1]); [c.on(j & (np.abs(xs - x - (ys - 10) * .35 - 1.2 * np.sin(ys * .3)) < .6), RED[2]) for x in (35, 38)]; c.on(j & (np.abs(xs - 46 - (ys - 10) * .5) < .8), WHT[1]); c.on(j & (np.abs(xs - 41 - (ys - 14) * .2) < .6) & (ys > 16), WHT[2]); c.on(j & (ys > 29), WHT[2])      # its cloth
    P(c, [(68, 12), (79, 8), (83, 19), (71, 23)], IRN[4]); P(c, [(68, 12), (79, 8), (80, 10), (69, 14)], IRN[5]); bar(c, (66, 11), (79, 6), 3, OAK[4], OAK[5]); c.r(70, 21, 85, 23, OAK[4]); c.r(68, 24, 86, 24, OUT)                                                                                           # a scraper, leaning on the end
    return c


def sacks():
    """flour, by the hundredweight: FENN, two n's. The open one has the scoop in it. Canvas 68 x 66, foot (34, 58)"""
    w, h, F = 68, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h)
    def sack(x, y, n, m, tie=1):                                                                                  # x its left, y its foot, n wide, m tall
        k = poly(w, h, [(x + 3, y), (x, y - 6), (x + 1, y - m * .55), (x + 3, y - m + 5), (x + n * .3, y - m), (x + n * .7, y - m), (x + n - 3, y - m + 5), (x + n - 1, y - m * .55), (x + n, y - 6), (x + n - 3, y)]); c.on(k, OUT); j = k & ~edge(k)
        c.on(j, SAK[2]); c.on(j & (xs < x + n * .32) & (ys < y - 5), SAK[3]); c.on(j & (xs < x + n * .18) & (ys < y - 10), SAK[4]); c.on(j & (xs > x + n * .8), SAK[1]); c.on(j & (ys > y - 4), SAK[1]); c.on(j & ((xs * 3 + ys * 5) % 23 == 0), SAK[1])
        if tie:                                                                                                  # the neck, two ears
            q = int(x + n / 2); P(c, [(q - 7, y - m - 7), (q - 3, y - m - 5), (q + 3, y - m - 5), (q + 7, y - m - 8), (q + 5, y - m + 1), (q - 5, y - m + 1)], SAK[3]); c.r(q - 4, y - m - 1, q + 4, y - m + 1, OUT); c.r(q - 3, y - m, q + 3, y - m, RED[2]); c.r(q - 2, y - m + 3, q - 2, y - m + 7, SAK[1]); c.r(q + 3, y - m + 3, q + 3, y - m + 6, SAK[1])
        return j
    sack(33, F - 4, 30, 40); word(c, 49, F - 27, 'FENN', STM); [c.px(int(round(49 + 5 * np.cos(a))), int(round(F - 14 + 5 * np.sin(a))), STM) for a in np.linspace(0, 6.28, 32)]; [c.px(int(round(49 + r * np.cos(a))), int(round(F - 14 + r * np.sin(a))), STM) for a in np.arange(0, 6.2, np.pi / 4) for r in (1, 2, 3, 4)]
    j = sack(4, F, 33, 30, 0); k = ell(w, h, 20.5, F - 29 , 17, 6) | poly(w, h, [(4, F - 31), (8, F - 36), (13, F - 34), (19, F - 37), (27, F - 34), (33, F - 36), (37, F - 30), (36, F - 24), (29, F - 22), (22, F - 24), (13, F - 21), (5, F - 24)]); c.on(k, OUT); q = k & ~edge(k); c.on(q, SAK[3]); c.on(q & (ys < F - 33), SAK[4]); c.on(q & (xs > 31), SAK[1]); [c.r(x, F - 26, x, F - 23, SAK[1]) for x in (10, 17, 25, 31)]; m = ell(w, h, 20.5, F - 30, 12.6, 3.8); c.on(m, SAK[0]); m = ell(w, h, 20.5, F - 29.5, 12, 3.2) | (ell(w, h, 18, F - 32, 9, 5) & (ys < F - 29)); c.on(m, WHT[3]); c.on(m & (xs < 18) & (ys < F - 33), WHT[4]); c.on(m & (xs > 24), WHT[1])   # open, the mouth rolled down anyhow
    k = ell(w, h, 26, F - 35, 5, 4); c.on(k, OUT); c.on(k & ~edge(k), ASH[3]); c.on(ell(w, h, 25, F - 36, 2.6, 2), ASH[1]); c.on(ell(w, h, 24.6, F - 34.6, 2, 1.2), WHT[4]); bar(c, (30, F - 38), (36, F - 45), 2, ASH[3], ASH[5]); word(c, 20, F - 17, 'FENN', STM); c.r(10, F - 9, 30, F - 9, STM)
    return c


def gear():
    """the pit wheel. It comes through the wall and stands with its foot in the floor; when the river's up, the cups move. Oak, with applewood teeth, a dowel through each. Canvas 128 x 142, foot (64, 134)"""
    w, h, F = 128, 142, 134
    c = Cv(w, h); ys, xs = grid(w, h); X, Y = 62, 80
    c.r(6, 12, 118, F - 6, OUT); c.r(7, 13, 117, F - 7, '#2a2326'); c.r(7, 13, 117, 18, '#1a1518'); [c.r(x, 13, x, F - 7, '#352c2e') for x in range(20, 112, 13)]                                                       # the dark it lives in
    r = np.hypot(xs - X, ys - Y); an = np.arctan2(ys - Y, xs - X)
    n = 32; tooth = (ys < 112) & (r < 56) & (r > 48) & ((np.floor(an / (2 * np.pi) * n * 2) % 2) == 0); c.on(tooth | np.roll(tooth, 1, 0) | np.roll(tooth, -1, 0) | np.roll(tooth, 1, 1) | np.roll(tooth, -1, 1), OUT)
    t2 = (ys < 112) & (r < 55) & (r > 48) & (np.abs(((an / (2 * np.pi) * n) % 1) - .25) < .17); c.on(tooth, ASH[1]); c.on(t2, ASH[3]); c.on(t2 & (xs + ys < X + Y - 30), ASH[4]); c.on(t2 & (xs + ys > X + Y + 36), ASH[1])
    for i in range(3):                                                                                              # six arms, in three beams
        a = i * np.pi / 3 + .26; u, v = np.cos(a), np.sin(a); q = np.abs(-(xs - X) * v + (ys - Y) * u); L = np.abs((xs - X) * u + (ys - Y) * v); m = (q < 5.6) & (L < 42); c.on(m, OUT); m2 = (q < 4.4) & (L < 42); c.on(m2, OAK[3]); s = -(xs - X) * v + (ys - Y) * u; c.on(m2 & ((s if u > .3 else -s) < -2.4), OAK[4]); c.on(m2 & ((s if u > .3 else -s) > 2.6), OAK[2])
    c.on((r < 50) & (r >= 37), OUT); m = (r < 48.8) & (r >= 38.2); c.on(m, OAK[3]); c.on(m & (xs + ys < X + Y - 22), OAK[4]); c.on(m & (xs + ys > X + Y + 26), OAK[2]); c.on(m & (np.abs(r - 47.6) < 1.1) & (xs + ys < X + Y), OAK[5]); c.on(m & (np.abs(r - 39) < .8) & (xs + ys > X + Y), OAK[4])
    c.on(m & (np.abs(((an / (2 * np.pi) * 8) % 1) - .5) < .018), OUT)                                                      # eight cants, pinned
    for i in range(8):
        for d in (-.07, .07):
            a = (i + .5) * np.pi / 4 + d; c.r(int(X + 43.5 * np.cos(a)), int(Y + 43.5 * np.sin(a)), int(X + 43.5 * np.cos(a)) + 1, int(Y + 43.5 * np.sin(a)) + 1, OAK[1])
    disc(c, X, Y, 11, 11, OAK[2]); c.on(ell(w, h, X - 1, Y - 1, 9, 9), OAK[3]); c.on((r < 11.4) & (r > 9), IRN[3]); c.on((r < 11.4) & (r > 9) & (xs + ys < X + Y - 6), IRN[5]); c.r(X - 5, Y - 5, X + 5, Y + 5, OUT); c.r(X - 4, Y - 4, X + 4, Y + 4, IRN[3]); c.r(X - 4, Y - 4, X + 4, Y - 4, IRN[5]); c.r(X - 4, Y - 4, X - 4, Y + 4, IRN[4]); disc(c, X, Y, 1.6, 1.6, IRN[1])   # hub, gudgeon
    for x in (2, 112):                                                                                               # the posts it runs between
        c.r(x, 10, x + 11, F, OUT); c.r(x + 1, 11, x + 10, F - 1, OAK[2]); c.r(x + 1, 11, x + 2, F - 1, OAK[4]); c.r(x + 9, 11, x + 10, F - 1, OAK[1]); grain(c, rect(w, h, x + 3, 14, x + 8, F - 4), OAK[1], 12, x, (2, 6)); [c.r(x + 5, y, x + 6, y + 1, ASH[3]) for y in (24, 60, 96)]
    c.r(1, 8, 125, 17, OUT); c.r(2, 9, 124, 16, OAK[3]); c.r(2, 9, 124, 10, OAK[5]); c.r(2, 15, 124, 16, OAK[1]); grain(c, rect(w, h, 5, 11, 120, 14), OAK[2], 10, 8, (8, 20))
    c.r(1, F - 24, 125, F, OUT); c.r(2, F - 23, 124, F - 19, OAK[4]); c.r(2, F - 23, 124, F - 23, OAK[5]); c.r(2, F - 18, 124, F - 1, OAK[2])                                                                  # a curb of planks, so nobody steps in
    for i, x in enumerate(range(2, 124, 14)):
        c.r(x, F - 18, x, F - 1, OAK[1]); c.r(x + 1, F - 18, x + 1, F - 1, OAK[3]); c.r(x + 6, F - 15, x + 7, F - 14, IRN[2]); c.r(x + 6, F - 5, x + 7, F - 4, IRN[2])
    c.r(2, F - 18, 124, F - 18, OAK[1])
    for (x, L) in ((9, 18), (42, 9), (70, 22), (104, 12)):                                                               # flour on it
        c.r(x, F - 23, x + L, F - 22, WHT[3]); c.r(x + 2, F - 21, x + L - 3, F - 21, WHT[1])
    return c


def tun():
    """the stones, in their tun: the hopper over them, the shoe that shakes, the spout, and a sack on its hooks that fills by itself. Canvas 92 x 140, foot (46, 132)"""
    w, h, F = 92, 140, 132
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (6, 76):                                                                                               # the husk: four oak legs that carry two tons
        c.r(x, 72, x + 9, F, OUT); c.r(x + 1, 73, x + 8, F - 1, OAK[2]); c.r(x + 1, 73, x + 2, F - 1, OAK[4]); c.r(x + 7, 73, x + 8, F - 1, OAK[1])
    c.r(15, 80, 76, F - 8, OUT); c.r(16, 81, 75, F - 9, '#2c2122'); bar(c, (16, 100), (28, 84), 3, OAK[3], OAK[4]); bar(c, (75, 100), (63, 84), 3, OAK[2], OAK[3])
    P(c, [(38, 78), (54, 78), (51, 92), (41, 92)], ASH[2]); c.r(41, 80, 42, 90, ASH[4]); c.r(50, 80, 51, 89, ASH[1])                                                                                                # the spout
    k = poly(w, h, [(36, 91), (56, 91), (59, 99), (62, 112), (60, F - 4), (55, F - 1), (36, F - 1), (31, F - 4), (30, 112), (33, 99)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SAK[2]); c.on(j & (xs < 38), SAK[3]); c.on(j & (xs < 35) & (ys > 104), SAK[4]); c.on(j & (xs > 56), SAK[1]); c.on(j & (ys > F - 5), SAK[1]); c.on(j & (ys < 94), SAK[4])                         # the sack
    word(c, 46, 107, 'FENN', STM); c.r(38, 114, 54, 114, STM); [c.r(x, 95, x, 100, SAK[1]) for x in (40, 46, 52)]; [(c.r(x, 88, x + 2, 93, OUT), c.r(x + 1, 89, x + 1, 92, IRN[4])) for x in (33, 57)]
    c.r(2, 68, 89, 81, OUT); c.r(3, 69, 88, 80, OAK[3]); c.r(3, 69, 88, 70, OAK[5]); c.r(3, 79, 88, 80, OAK[1]); grain(c, rect(w, h, 6, 72, 85, 77), OAK[2], 14, 5, (7, 18)); [(c.r(x, 73, x + 2, 75, OUT), c.px(x + 1, 74, IRN[5])) for x in (9, 80)]                           # a beam
    m = rect(w, h, 8, 46, 83, 66) | ell(w, h, 45.5, 66, 38, 6); c.on(m, OUT); j = m & ~edge(m); c.on(j, ASH[2]); c.on(j & (xs < 24), ASH[3]); c.on(j & (xs > 66), ASH[1])                                                            # the tun: staves, two hoops
    for x in (12, 17, 23, 30, 38, 46, 54, 61, 68, 74, 79):
        c.on(j & (xs == x), ASH[0]); c.on(j & (xs == x + 1), ASH[4] if x < 40 else ASH[3])
    for y in (51, 63):
        u = ys - np.round(5.4 * np.sqrt(np.clip(1 - ((xs - 45.5) / 38.) ** 2, 0, 1))); b = m & (u >= y) & (u < y + 4); c.on(b, OUT); b = j & (u >= y + 1) & (u < y + 3); c.on(b, IRN[3]); c.on(b & (xs < 30), IRN[5]); c.on(b & (xs > 68), IRN[2])
    c.on(ell(w, h, 45.5, 46, 38.6, 8.4), OUT); q = ell(w, h, 45.5, 46, 37.2, 7.2); c.on(q, ASH[3]); c.on(q & (ys < 42), ASH[4]); [c.on(q & (np.abs(ys - y) < .5), ASH[2]) for y in (42, 46, 50)]; c.on(ell(w, h, 46, 47, 13, 3.6), OUT); c.on(ell(w, h, 46, 47, 11.6, 2.6), '#3a2a20')
    [c.r(x, y, x + L, y, WHT[3]) for x, y, L in ((14, 45, 9), (20, 49, 12), (64, 49, 10), (70, 44, 6))]
    for (a, b, d) in ((14, 47, 17), (77, 47, 74), (24, 42, 26), (67, 42, 65)):                                             # the horse that holds the hopper
        bar(c, (a, b), (d, 24), 3, OAK[3], OAK[5], OAK[2])
    c.r(13, 21, 78, 26, OUT); c.r(14, 22, 77, 25, OAK[3]); c.r(14, 22, 77, 22, OAK[5])
    k = poly(w, h, [(14, 8), (77, 8), (55, 42), (37, 42)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ASH[2]); c.on(j & (xs < 27 + (ys - 8) * .5), ASH[3]); c.on(j & (xs > 64 - (ys - 8) * .5), ASH[1]); [c.on(j & (ys == y), ASH[1]) for y in (17, 26, 34)]; [c.on(j & (ys == y + 1), ASH[4]) for y in (17, 26)]                                                         # the hopper
    c.on(j & (np.abs((xs - 14) - (ys - 8) * .68 - 15) < .7), ASH[0]); c.on(j & (np.abs((77 - xs) - (ys - 8) * .68 - 15) < .7), ASH[0])
    P(c, [(11, 8), (17, 2), (74, 2), (80, 8), (78, 11), (13, 11)], ASH[3]); c.r(18, 3, 73, 3, ASH[5]); k = poly(w, h, [(18, 8), (21, 4), (70, 4), (73, 8)]); c.on(k, '#a87828'); c.on(k & (ys < 6) & (xs < 52), '#e0b454'); c.on(k & ((xs * 5 + ys * 3) % 7 == 0), '#f4d684'); c.on(k & ((xs * 3 + ys * 7) % 11 == 0), '#7a5218'); c.r(12, 9, 79, 10, ASH[2]); c.r(12, 9, 60, 9, ASH[4])     # its rim, the wheat
    P(c, [(37, 41), (55, 41), (53, 47), (39, 47)], ASH[3]); c.r(39, 42, 52, 42, ASH[5]); c.r(56, 44, 68, 44, SAK[2])                                            # the shoe, its string
    return c


# ---------------------------------------------------------------- the floor
def table(lit=False):
    """a round table on one turned foot. Bread between them, a brown pot of tea, two cups; at her place a birthday card. Canvas 84 x 72, foot (42, 64)"""
    w, h, F = 84, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h)
    for a, b in (((40, F - 12), (22, F - 4)), ((43, F - 12), (61, F - 4))):                                            # the claw: three feet
        bar(c, a, b, 3, BRN[2], BRN[4], BRN[1]); c.r(b[0] - 3, b[1] - 1, b[0] + 5, b[1] + 3, OUT); c.r(b[0] - 2, b[1], b[0] + 4, b[1] + 2, BRN[3]); c.r(b[0] - 2, b[1], b[0] + 4, b[1], BRN[4])
    k = poly(w, h, [(37, F - 13), (46, F - 13), (47, F - 5), (49, F), (34, F), (36, F - 5)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BRN[2]); c.on(j & (xs < 39), BRN[4]); c.on(j & (xs > 44), BRN[1]); c.r(36, 40, 47, F - 14, OUT); c.r(37, 40, 46, F - 15, BRN[2]); c.r(37, 40, 38, F - 15, BRN[4]); c.r(45, 40, 46, F - 15, BRN[1]); c.r(34, F - 18, 49, F - 13, OUT); c.r(35, F - 17, 48, F - 14, BRN[3]); c.r(35, F - 17, 48, F - 17, BRN[4])
    c.on(ell(w, h, 41.5, 32, 38.6, 15), OUT); m = ell(w, h, 41.5, 32, 37.2, 13.8); c.on(m, ASH[1]); c.on(m & (xs < 34), ASH[2]); c.on(ell(w, h, 41.5, 28, 38.6, 15), OUT); m = ell(w, h, 41.5, 28, 37.2, 13.8); c.on(m, ASH[3]); c.on(m & (np.hypot((xs - 41.5) / 37.2, (ys - 28) / 13.8) > .95) & (ys < 30), ASH[5])        # the top
    for y in (20, 26, 32, 38):
        c.on(m & (ys == y), ASH[2])
    grain(c, ell(w, h, 41.5, 28, 34, 11), ASH[4], 14, 5, (5, 14)); grain(c, ell(w, h, 41.5, 28, 34, 11), ASH[2], 7, 6, (4, 9))
    c.on(ell(w, h, 45, 31, 13.4, 5), OUT); c.on(ell(w, h, 45, 30.6, 12, 3.8), OAK[3]); k = ell(w, h, 43, 26, 9.4, 6) & (ys < 31); c.on(k, OUT); j = k & ~edge(k); c.on(j, CRU[2]); c.on(j & (ys < 24), CRU[3]); c.on(j & (ys > 28), CRU[1]); [c.r(x, 22, x + 1, 26, CRU[4]) for x in (39, 44)]   # the loaf
    P(c, [(49, 22), (53, 24), (54, 31), (49, 31)], PLS[3]); c.r(50, 25, 52, 29, PLS[4]); bar(c, (52, 33), (60, 32), 1, IRN[4], IRN[5])                                                                                           # cut, and the knife
    k = ell(w, h, 19, 24, 7, 5.8); c.on(k, OUT); j = k & ~edge(k); c.on(j, LTH[3]); c.on(j & (xs + ys < 39), LTH[4]); c.on(j & (xs + ys > 48), LTH[2]); c.r(16, 16, 22, 19, OUT); c.r(17, 17, 21, 18, LTH[4]); disc(c, 19, 15, 1, 1, LTH[4]); bar(c, (25, 24), (28, 20), 1, LTH[3], LTH[4]); c.on(ell(w, h, 11, 24, 2.8, 3.6) & ~ell(w, h, 11.5, 24, 1.2, 2), OUT)       # the pot
    for x, y, q in ((26, 34, SGE), (57, 21, WHT)):                                                                       # two cups
        k = poly(w, h, [(x, y - 5), (x + 7, y - 5), (x + 6, y - 1), (x + 5, y), (x + 2, y), (x + 1, y - 1)]); c.on(k, OUT); c.on(k & ~edge(k), q[2]); c.on(ell(w, h, x + 3.5, y - 5, 4.4, 2), OUT); c.on(ell(w, h, x + 3.5, y - 5, 3.4, 1.2), q[4]); c.r(x + 2, y - 5, x + 5, y - 5, LTH[2]); c.r(x + 8, y - 4, x + 9, y - 2, OUT); c.px(x + 8, y - 3, q[3])
    P(c, [(71, 24), (75, 26), (75, 35), (71, 33)], WHT[1]); c.r(62, 24, 71, 34, OUT); c.r(63, 25, 70, 33, WHT[4]); c.r(63, 33, 70, 33, WHT[1]); stamp(c, 64, 27, ('rr.rr', 'rrrrr', '.rrr.', '..r..'), {'r': RED[3]})                                                                             # the card
    c.r(30, 17, 37, 21, OUT); c.r(31, 18, 36, 20, BRS[2]); c.r(31, 18, 34, 18, BRS[3]); c.on(ell(w, h, 33.5, 14, 4.8, 3.4), OUT); c.on(ell(w, h, 33.5, 14, 3.6, 2.3), RED[2]); c.r(31, 13, 33, 13, RED[4]); c.r(31, 9, 36, 11, OUT); c.r(32, 10, 35, 10, BRS[3])                                    # the lamp: a red glass font, a clear chimney
    k = poly(w, h, [(31, 9), (30, 5), (32, 1), (35, 1), (37, 5), (36, 9)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#ffc860' if lit else '#c4d4d0'); c.on(j & (xs < 33), '#fff0b4' if lit else '#eef6f0'); lit and c.r(33, 4, 34, 7, '#fffbe4')
    return c


def chair_s():
    """his: ash, a ladder back, a rush seat gone the shape of him. It faces you across the table. Canvas 36 x 60, foot (18, 52)"""
    w, h, F = 36, 60, 52
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (5, 27):
        c.r(x, 4, x + 3, F - 5, OUT); c.r(x + 1, 5, x + 2, F - 6, ASH[2]); c.r(x + 1, 5, x + 1, F - 6, ASH[4]); disc(c, x + 1.5, 3.5, 1.6, 1.8, ASH[4])
    for i, y in enumerate((8, 15, 22)):                                                                            # three slats, curved at the top
        for x in range(8, 28):
            u = int(round(1.5 * np.sin(np.pi * (x - 8) / 19.))); c.r(x, y - u, x, y + 5, OUT); c.r(x, y + 1 - u, x, y + 4, ASH[3]); c.px(x, y + 1 - u, ASH[5]); c.px(x, y + 4, ASH[1])
    k = poly(w, h, [(5, 29), (30, 29), (33, 39), (2, 39)]); c.on(k, OUT); j = k & ~edge(k); Q = ['#7e5c30', '#aa8046', '#cca264', '#e8cc90']; c.on(j, Q[2]); u = np.abs(xs - 17.5) / 15.; v = np.abs(ys - 34) / 5.; c.on(j & (u > v) & (xs < 17), Q[3]); c.on(j & (u > v) & (xs > 17), Q[1])                 # rush: four triangles
    c.on(j & (u <= v) & (ys % 2 == 0), M(Q[2], Q[1], .55)); c.on(j & (u > v) & (xs % 3 == 0), M(Q[1], Q[0], .4)); c.on(j & (np.abs(u - v) < .1), Q[0])
    c.r(2, 39, 33, 42, OUT); c.r(3, 39, 32, 41, Q[1]); c.r(3, 39, 32, 39, Q[3])
    for x in (3, 29):
        c.r(x, 42, x + 3, F, OUT); c.r(x + 1, 42, x + 2, F - 1, ASH[3]); c.r(x + 1, 42, x + 1, F - 1, ASH[5])
    c.r(6, 45, 29, 47, OUT); c.r(6, 46, 29, 46, ASH[3])
    return c


def chair_w():
    """hers: low, with arms, a flat red cushion. She gets up from it quickly. It faces west. Canvas 42 x 58, foot (20, 50)"""
    w, h, F = 42, 58, 50
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(8, 13, 12, 25, OUT); c.r(9, 14, 11, 25, OAK[2]); c.r(6, 9, 29, 13, OUT); c.r(7, 10, 28, 12, OAK[3]); c.r(7, 10, 28, 10, OAK[4])                                                              # the far arm
    c.r(27, 4, 34, 40, OUT); c.r(28, 5, 33, 39, OAK[3]); c.r(28, 5, 29, 39, OAK[4]); c.r(33, 5, 33, 39, OAK[2]); c.r(26, 2, 35, 8, OUT); c.r(27, 3, 34, 7, OAK[4]); c.r(27, 3, 34, 3, OAK[5]); c.r(33, 4, 34, 7, OAK[2]); c.r(31, 10, 31, 38, OAK[2])                                      # the back, from its side
    c.r(6, 24, 30, 36, OUT); c.r(7, 25, 29, 32, OAK[4]); c.r(7, 33, 29, 35, OAK[2]); c.r(7, 33, 29, 33, OAK[5])                                                                                    # the seat
    k = poly(w, h, [(7, 22), (9, 20), (26, 20), (28, 22), (28, 30), (26, 32), (9, 32), (7, 30)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (ys < 23), RED[3]); c.on(j & (ys > 28), RED[1]); c.on(j & (ys == 28), RED[3]); c.px(17, 25, RED[0]); c.px(18, 24, RED[4])           # the cushion
    for x in (7, 28):                                                                                                 # legs, the near two
        c.r(x, 36, x + 5, F, OUT); c.r(x + 1, 36, x + 4, F - 1, OAK[3]); c.r(x + 1, 36, x + 1, F - 1, OAK[5]); c.r(x + 4, 36, x + 4, F - 1, OAK[2])
    c.r(12, 41, 28, 44, OUT); c.r(12, 42, 28, 43, OAK[3]); c.r(12, 42, 28, 42, OAK[4])
    c.r(7, 20, 11, 35, OUT); c.r(8, 21, 10, 35, OAK[4]); c.r(8, 21, 8, 35, OAK[5]); c.r(4, 16, 32, 20, OUT); c.r(5, 17, 31, 19, OAK[4]); c.r(5, 17, 31, 17, OAK[5]); c.r(5, 19, 31, 19, OAK[2])                                                                    # the near arm, on its post
    return c


def scales():
    """the big scales, the true ones, sixteen ounces to the pound. A loaf on the one side, a pound of iron on the other, and the beam dead level. Canvas 92 x 86, foot (46, 78)"""
    w, h, F = 92, 86, 78
    c = Cv(w, h); ys, xs = grid(w, h); X = 45
    c.r(17, F - 8, 73, F, OUT); c.r(18, F - 7, 72, F - 4, OAK[4]); c.r(18, F - 7, 72, F - 7, OAK[5]); c.r(18, F - 3, 72, F - 1, OAK[2]); c.r(28, F - 12, 62, F - 8, OUT); c.r(29, F - 11, 61, F - 9, OAK[3]); c.r(29, F - 11, 61, F - 11, OAK[5])                                                  # its foot, in two steps
    c.r(X - 4, 14, X + 4, F - 11, OUT); c.r(X - 3, 15, X + 3, F - 12, OAK[3]); c.r(X - 3, 15, X - 2, F - 12, OAK[5]); c.r(X + 3, 15, X + 3, F - 12, OAK[2]); [(c.r(X - 5, y, X + 5, y + 4, OUT), c.r(X - 4, y + 1, X + 4, y + 3, OAK[4]), c.r(X - 4, y + 1, X + 4, y + 1, OAK[5])) for y in (25, F - 22)]     # the post, turned rings
    bar(c, (31, F - 12), (X - 4, F - 20), 2, OAK[3], OAK[5]); bar(c, (59, F - 12), (X + 4, F - 20), 2, OAK[2], OAK[4])
    for x in range(9, 82):                                                                                         # the beam, thick in the middle, level
        d = abs(x - X); q = 11 + (d * d) // 340; b = 17 - d // 13; c.r(x, q - 1, x, b + 1, OUT)
    for x in range(10, 81):
        d = abs(x - X); q = 11 + (d * d) // 340; b = 17 - d // 13; c.r(x, q, x, b, IRN[3]); c.px(x, q, IRN[5]); c.px(x, b, IRN[2])
    disc(c, X, 14, 5, 5, BRS[2]); c.on(ell(w, h, X - 1, 13, 2.6, 2.6), BRS[3]); c.r(X - 1, 5, X + 1, 10, OUT); c.r(X, 4, X, 10, BRS[3]); disc(c, X, 4, 1.6, 1.6, BRS[3]); c.r(X, 13, X + 1, 14, IRN[1])                                                                                    # the pointer
    for x in (12, 78):                                                                                              # hooks, chains, pans
        disc(c, x, 15, 1.8, 1.8, BRS[3])
        for a, n in ((x - 8, 32), (x + 8, 32), (x, 30)):
            [c.px(int(round(x + (a - x) * q / 32.)), 18 + q, IRN[5] if q % 3 else IRN[1]) for q in range(n)]
        c.on(ell(w, h, x, 50, 9.8, 3.6), OUT); k = (np.hypot((xs - x) / 9.8, (ys - 50) / 7.4) < 1) & (ys > 49); c.on(k, OUT); j = k & ~edge(k); c.on(j, BRS[2]); c.on(j & (xs < x - 3), BRS[3]); c.on(j & (xs > x + 5), BRS[1]); c.on(ell(w, h, x, 50, 8.6, 2.5), BRS[1]); c.on(ell(w, h, x, 50.6, 7.6, 1.6), BRS[3])
    k = ell(w, h, 12, 46.5, 7.4, 5.4) & (ys < 51); c.on(k, OUT); j = k & ~edge(k); c.on(j, CRU[2]); c.on(j & (ys < 45), CRU[3]); c.on(j & (ys > 48), CRU[1]); [c.r(x, 43, x + 1, 46, CRU[4]) for x in (8, 11, 14)]                                                                                  # the loaf
    k = poly(w, h, [(73, 50), (74, 42), (76, 40), (81, 40), (83, 42), (84, 50)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[2]); c.on(j & (xs < 76), IRN[4]); c.on(j & (ys < 43), IRN[4]); c.r(76, 36, 80, 40, OUT); c.r(77, 37, 79, 39, IRN[3]); c.px(77, 37, IRN[5]); c.r(77, 45, 80, 47, IRN[4])   # the pound
    for x, n, m in ((20, 8, 9), (32, 6, 7), (53, 6, 6), (64, 4, 4), (69, 3, 3)):                                            # its brothers, by size
        y = F - 8 if x < 28 or x > 62 else F - 12; c.r(x, y - m, x + n, y, OUT); c.r(x + 1, y - m + 1, x + n - 1, y - 1, IRN[2]); c.r(x + 1, y - m + 1, x + 1, y - 1, IRN[4]); c.r(x + 1, y - m + 1, x + n - 1, y - m + 1, IRN[4]); q = x + n // 2; n > 3 and (c.r(q - 1, y - m - 3, q + 1, y - m, OUT), c.px(q, y - m - 2, IRN[4]))
    P(c, [(51, 33), (63, 32), (64, 49), (52, 50)], '#3a4048'); [c.r(54 + (y % 2), y, 60 - (y * 3) % 5, y, '#c8d0cc') for y in (37, 41, 45)]; c.r(52, 34, 62, 34, OAK[4]); c.r(57, 30, 57, 32, OUT); c.r(50, 30, 57, 30, OUT)                                                              # a slate, today's
    return c


def stone():
    """a runner stone, up on blocks to be dressed: French burr, ten harps of furrows, an iron band. His bill lies where he stopped. Canvas 110 x 78, foot (55, 70)"""
    w, h, F = 110, 78, 70
    c = Cv(w, h); ys, xs = grid(w, h); X, Y, A, B = 54.5, 31, 48, 24
    for x in (16, 48, 78):                                                                                          # three baulks under it
        bx(c, x, 48, x + 16, F, OAK, 2); c.r(x + 1, 49, x + 15, 50, OAK[1]); [c.r(x + 4, y, x + 12, y, OAK[1]) for y in (58, 63)]
    m = ell(w, h, X, Y + 15, A, B) | rect(w, h, int(X - A + 1), Y, int(X + A), Y + 15); m &= (ys > Y - 2); c.on(m, OUT); j = m & ~edge(m); c.on(j, STN[2]); c.on(j & (xs < 24), STN[3]); c.on(j & (xs > 84), STN[1])                                                                          # its thickness
    u = ys - np.sqrt(np.clip(1 - ((xs - X) / A) ** 2, 0, 1)) * B - Y; c.on(m & (u >= 5) & (u < 10), OUT); b = j & (u >= 6) & (u < 9); c.on(b, IRN[3]); c.on(b & (xs < 34), IRN[5]); c.on(b & (xs > 82), IRN[2])
    c.on(ell(w, h, X, Y, A, B), OUT); m = ell(w, h, X, Y, A - 1.2, B - 1.2); c.on(m, STN[3]); r = np.hypot((xs - X) / (A - 1.2), (ys - Y) / (B - 1.2)); an = np.arctan2((ys - Y) / float(B), (xs - X) / float(A)); c.on(m & (r > .955) & (xs + ys < X + Y - 8), STN[4])
    rng = np.random.default_rng(3); [c.r(int(x), int(y), int(x) + 1 + int(x) % 3, int(y), STN[2 + 2 * (i % 2)]) for i, (x, y) in enumerate(zip(rng.integers(10, 98, 150), rng.integers(8, 54, 150))) if np.hypot((x - X) / 43., (y - Y) / 20.) < 1]
    gx, gy = (xs - X) / float(A), (ys - Y) / float(B)
    for i in range(10):                                                                                             # ten harps: a master furrow and two shorter ones beside it, all leaning one way
        a = i * np.pi / 5
        for n, (off, r0) in enumerate(((.10, .24), (.27, .46), (.42, .68))):
            q = -gx * np.sin(a) + gy * np.cos(a) - off; along = gx * np.cos(a) + gy * np.sin(a); f = m & (np.abs(q) < .034) & (along > 0) & (r > r0) & (r < .94); c.on(f, STN[0]); f2 = m & (q > .034) & (q < .066) & (along > 0) & (r > r0) & (r < .94); c.on(f2, STN[4])
    c.on(ell(w, h, X, Y, 9.4, 5.6), OUT); c.on(ell(w, h, X, Y, 8, 4.4), '#2a2222'); c.on(ell(w, h, X, Y + 1.6, 7, 2.6), STN[1]); c.r(45, 29, 64, 33, OUT); c.r(46, 30, 63, 32, IRN[3]); c.r(46, 30, 63, 30, IRN[5])                                                                              # the eye, the iron across it
    bar(c, (72, 40), (92, 26), 3, ASH[3], ASH[5], ASH[2]); P(c, [(67, 33), (71, 30), (80, 45), (77, 48)], IRN[4]); c.r(70, 34, 71, 36, IRN[5]); c.px(77, 45, WHT[4]); c.px(69, 32, WHT[4])                                                                                                         # the bill
    for (x, y) in ((8, F + 1), (30, F + 3), (44, F + 1), (72, F + 2), (98, F), (101, F + 2)):                                # chips
        c.r(x, y, x + 2, y + 1, STN[1]); c.r(x, y, x + 1, y, STN[4])
    return c


def bed_a():
    """Abel's: planks, a wheel cut in the headboard, a cover made of flour sacks and shirts, forty of them, hanging down in front. Underneath, where he can see it, a sack tied with black. Canvas 84 x 128, foot (42, 120)"""
    w, h, F = 84, 128, 120
    c = Cv(w, h); ys, xs = grid(w, h)
    U = M(FLR[0], '#2a1c18', .45); c.r(8, 92, 75, F - 1, U); c.r(8, F - 13, 75, F - 1, M(FLR[0], FLR[1], .35)); [c.r(8, y, 75, y, U) for y in (F - 9, F - 1)]; c.r(8, F - 5, 40, F - 5, M(FLR[1], FLR[0], .4))                                # the floor goes on under it
    k = poly(w, h, [(27, F), (23, F - 5), (25, F - 13), (32, F - 18), (52, F - 18), (59, F - 13), (62, F - 5), (58, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SAK[2]); c.on(j & (xs < 36), SAK[3]); c.on(j & ((xs > 55) | (ys > F - 3)), SAK[1]); c.r(26, F - 9, 59, F - 7, '#1c1a20'); c.r(26, F - 9, 59, F - 9, '#4a4650'); stamp(c, 38, F - 12, ('OO...OO', 'O.OOO.O', 'OOOOOOO', '..OOO..', '.OO.OO.', '.O...O.'), {'O': '#1c1a20'})        # what's under it
    k = poly(w, h, [(5, 14), (20, 7), (42, 4), (63, 7), (78, 14), (78, 54), (5, 54)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & (ys < 17 - np.abs(xs - 41.5) * .02 - (1 - np.abs(xs - 41.5) / 37.) * 9), OAK[5]); [(c.on(j & (xs == x), OAK[1]), c.on(j & (xs == x + 1), OAK[4])) for x in (23, 60)]; grain(c, j & (ys > 12), OAK[2], 14, 4, (4, 12))
    r = np.hypot(xs - 41.5, ys - 18.); a = np.arctan2(ys - 18., xs - 41.5); c.on((r < 11) & (r > 7.6), OAK[1]); c.on((r < 11) & (r > 9.8) & (ys > 18), OAK[5]); c.on((r < 8) & (np.abs(((a / np.pi * 4) % 1) - .5) > .36), OAK[1]); c.on(r < 3, OAK[1]); c.on(r < 1.6, OAK[4])                                                                                                                               # the wheel, cut in
    def post(x, a, b):
        c.r(x, a, x + 6, b, OUT); c.r(x + 1, a + 1, x + 5, b - 1, OAK[3]); c.r(x + 1, a + 1, x + 2, b - 1, OAK[5]); c.r(x + 5, a + 1, x + 5, b - 1, OAK[2]); c.r(x - 1, a - 4, x + 7, a + 1, OUT); c.r(x, a - 3, x + 6, a, OAK[4]); c.r(x, a - 3, x + 6, a - 3, OAK[5])
    post(2, 10, 60); post(75, 10, 60)
    c.r(8, 32, 75, 60, OUT); c.r(9, 33, 74, 60, WHT[2]); c.r(9, 33, 74, 34, WHT[3])
    k = poly(w, h, [(15, 32), (20, 28), (63, 28), (68, 32), (69, 43), (64, 47), (19, 47), (14, 43)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SAK[3]); c.on(j & (ys < 32), SAK[4]); c.on(j & (ys > 43), SAK[1]); c.on(ell(w, h, 41, 37, 13, 4.6), SAK[2]); [c.on(j & (xs == x), STM) for x in (22, 25, 58, 61)]; c.r(33, 36, 48, 36, SAK[1])                                                    # one long bolster
    ed = 87 + 1.5 * np.sin(xs * .13 + 1); hem = 106 + 1.8 * np.sin(xs * .42) + 1.2 * np.sin(xs * .17 + 2); k = (xs > 6) & (xs < 77) & (ys > 48) & (ys < hem); c.on(k, OUT); j = k & ~edge(k)                             # the cover: its top, the edge it goes over, the drop
    X = xs + 2.6 * np.sin(ys * .13 + .5) + 1.4 * np.sin(xs * .13 + ys * .05); Y = np.where(ys < ed, ys + 2.4 * np.sin(xs * .1 + .8) + 1.2 * np.sin(xs * .23), ys + 1.4 * np.sin(xs * .42) + 2.4 * np.sin(xs * .1 + .8)); I = np.floor((X - 5) / 15.).astype(int); J = np.floor((Y - 50) / 13.).astype(int); fx = (X - 5) % 15; fy = (Y - 50) % 13
    T = [SAK[3], '#ece4cc', '#bfa676', WHT[3], SAK[2], '#d8cca4', NAV[4], '#d89c8c']; PAT = ((0, 6, 3, 2, 7), (3, 4, 1, 0, 2), (2, 0, 7, 5, 6), (6, 5, 2, 3, 0), (1, 7, 0, 4, 3))
    for i in range(-1, 7):
        for n in range(-1, 6):
            m = j & (I == i) & (J == n); z = 0 if (i, n) in ((I[70, 46], J[70, 46]), (I[62, 20], J[62, 20])) else PAT[n % 5][i % 5]
            if not m.any():
                continue
            q = T[z]; c.on(m, q)
            if z == 6:
                c.on(m & (fx.astype(int) % 5 == 2), NAV[3])
            elif z == 7:
                c.on(m & ((fy.astype(int) % 5 == 2) | (fx.astype(int) % 5 == 2)), '#b87868')
            elif z == 5:
                c.on(m & (fy.astype(int) % 6 == 3), STM)
            elif z == 3:
                c.on(m & (fx.astype(int) % 6 == 3), M(NAV[2], q, .4))
            elif z == 1 and n % 2:
                c.on(m & (fx.astype(int) % 4 == 1) & (fy.astype(int) % 4 == 1), RED[3])
    for y0, x0, d in ((70, 46, 5), (62, 20, -5)):                                                                       # half a stamp, where the seam took the rest
        m = j & (I == I[y0, x0]) & (J == J[y0, x0]); yy, xx = np.nonzero(m); o = Cv(w, h); word(o, int(xx.mean()) + d, int(yy.mean()) - 2, 'FENN', STM); m &= o.m; c.a[m] = o.a[m]
    c.on(j & ((fx < 1.1) | (fy < 1.1)), SAK[0]); c.on(j & (fx >= 1.1) & (fx < 2.1) & (fy > 2) & ~(ys >= ed), WHT[3])
    sh = np.zeros((h, w))                                                                                             # folds: long ones from the bolster down, and the drop's own
    for x0, sl, y0, y1, wd in ((20, .16, 52, 86, 5.), (38, -.2, 58, 88, 4.), (60, .1, 52, 82, 5.), (70, -.3, 66, 88, 4.)):
        d = xs - x0 - (ys - y0) * sl; g = np.clip(np.sin(np.pi * np.clip((ys - y0) / (y1 - y0), 0, 1)), 0, 1); sh += np.where((d > 0) & (d < wd), .26 * g, 0) - np.where((d > -wd * .7) & (d <= 0), .2 * g, 0)
    dr = ys >= ed; sh = np.where(dr, .2 + .17 * np.sin(xs * .42 + 1.6), sh); sh += np.where(np.abs(ys - ed + 1.5) < 1.2, -.3, 0) + np.where((xs > 74), .16, 0) - np.where(xs < 10, .12, 0) + np.where(ys > hem - 3, .1, 0)
    for y, x in zip(*np.nonzero(j)):
        s = float(sh[y, x]); q = '#%02x%02x%02x' % tuple(int(v) for v in c.a[y, x, :3]); c.px(int(x), int(y), M(q, '#4a2c1c', .36 if s > .28 else .17) if s > .12 else M(q, '#fff8e4', .3) if s < -.12 else q)
    b = j & (ys >= hem - 4.5); c.on(b, RED[2]); c.on(b & (sh > .28), RED[1]); c.on(j & (ys >= hem - 5.5) & (ys < hem - 4.5), OUT)                                                            # bound in red
    c.r(7, 47, 76, 52, OUT); c.r(8, 48, 75, 51, WHT[3]); c.r(8, 48, 75, 48, WHT[4]); c.r(8, 51, 75, 51, WHT[1]); [c.r(x, 49, x + 5, 49, WHT[2]) for x in (18, 40, 61)]
    post(2, 88, F); post(75, 88, F)
    return c


def books():
    """Della's books: everyone she ever brought in, name, weight, time, and one line about the first cry; one for every ten years. The newest lies open. Below, lint, and cards for every birthday in the valley. Canvas 98 x 82, foot (49, 74)"""
    w, h, F = 98, 82, 74
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(5, 24, 92, F, OUT); c.r(6, 25, 91, F - 1, ASH[2]); c.r(9, 31, 88, 50, OUT); c.r(10, 32, 87, 49, '#40291c'); c.r(9, 54, 88, F - 6, OUT); c.r(10, 55, 87, F - 7, '#40291c')
    c.r(3, 20, 94, 30, OUT); c.r(4, 21, 93, 26, ASH[3]); c.r(4, 21, 93, 21, ASH[5]); c.r(4, 27, 93, 29, ASH[2]); c.r(4, 29, 93, 29, ASH[1]); grain(c, rect(w, h, 7, 22, 90, 25), ASH[4], 12, 4, (6, 16)); c.r(9, 50, 88, 54, OUT); c.r(10, 51, 87, 53, ASH[3]); c.r(10, 51, 87, 51, ASH[5])
    for x in (5, 88):
        c.r(x, 30, x + 4, F, OUT); c.r(x + 1, 30, x + 3, F - 1, ASH[3]); c.r(x + 1, 30, x + 1, F - 1, ASH[5])
    c.r(5, F - 6, 92, F, OUT); c.r(6, F - 5, 91, F - 1, ASH[2]); c.r(6, F - 5, 91, F - 5, ASH[4])
    x = 12
    for i, (n, m, q) in enumerate(((11, 16, LTH), (10, 15, NAV), (12, 17, SGE), (10, 14, RED), (11, 16, NAV))):                    # five ledgers, thick, each with its ten years on the back
        q = [q[0], q[1], q[2], q[3]] if q is not LTH else [LTH[0], LTH[2], LTH[3], LTH[4]]; c.r(x, 49 - m, x + n, 49, OUT); c.r(x + 1, 50 - m, x + n - 1, 49, q[1]); c.r(x + 1, 50 - m, x + 2, 49, q[2]); c.r(x + n - 1, 50 - m, x + n - 1, 49, q[0]); [c.r(x + 1, y, x + n - 1, y, BRS[3]) for y in (52 - m, 46)]; c.r(x + 3, 55 - m, x + n - 3, 60 - m, WHT[2]); c.r(x + 4, 57 - m, x + n - 4, 57 - m, LTH[1]); x += n + 1
    P(c, [(x + 2, 49), (x + 8, 34), (x + 14, 37), (x + 9, 49)], RED[1]); c.r(x + 7, 41, x + 10, 42, BRS[3])                                                                    # the sixth, leaning
    for i in range(4):                                                                                              # enamel dishes, in a pile; lint, folded
        y = 66 - i * 3; c.on(ell(w, h, 20, y, 8.4 - i * .3, 2.6), OUT); c.on(ell(w, h, 20, y - .6, 7.2 - i * .3, 1.6), WHT[3]); c.r(13, y, 15, y, WHT[4]); c.r(25, y, 27, y, WHT[1])
    c.on(ell(w, h, 20, 56.4, 6, 1.6), WHT[2]); c.on(ell(w, h, 20, 56.6, 4.6, .9), WHT[1]); c.r(12, 68, 28, 68, OUT); [(c.r(31, y, 42, y + 4, OUT), c.r(32, y + 1, 41, y + 3, WHT[3]), c.r(32, y + 1, 41, y + 1, WHT[4]), c.r(40, y + 2, 41, y + 3, WHT[1])) for y in (63, 59, 55)]
    bx(c, 45, 57, 70, 67, OAK, 2); [(c.r(x, 53 + i % 3, x + 3, 60, OUT), c.r(x + 1, 54 + i % 3, x + 2, 59, (WHT[4], PNK[3], WHT[3], SGE[4], WHT[4], NAV[4], PNK[2])[i])) for i, x in enumerate(range(47, 68, 3))]; c.r(46, 60, 69, 66, OAK[3]); c.r(46, 60, 69, 60, OAK[5]); stamp(c, 55, 62, ('a.a', 'aaa', '.a.'), {'a': RED[3]})      # cards
    for x, q in ((74, SGE), (81, CRU)):
        c.r(x, 56, x + 5, 67, OUT); c.r(x + 1, 59, x + 4, 66, q[2]); c.r(x + 1, 59, x + 1, 66, q[3]); c.r(x + 1, 57, x + 4, 58, WHT[2]); c.r(x + 1, 62, x + 4, 64, WHT[3])
    P(c, [(22, 11), (41, 9), (42, 22), (20, 24)], WHT[3]); P(c, [(42, 9), (61, 11), (63, 24), (43, 22)], WHT[4]); c.r(41, 10, 42, 22, WHT[0]); c.r(20, 24, 42, 25, RED[1]); c.r(43, 24, 63, 25, RED[1])                                                                                            # the newest, open
    [(c.r(25, y, 37 - y % 3, y, NAV[1]), y < 19 and c.r(46, y, 58 - (y * 2) % 5, y, NAV[1])) for y in (13, 15, 17, 19)]; c.px(24, 21, RED[2]); c.px(26, 21, RED[2])
    bar(c, (52, 20), (62, 13), 1, IRN[2], IRN[4]); c.r(68, 13, 76, 22, OUT); c.r(69, 16, 75, 21, NAV[1]); c.r(69, 16, 70, 21, NAV[3]); c.r(70, 14, 74, 15, BRS[3])                                                                                                                                             # ink
    c.r(9, 9, 16, 22, OUT); c.r(10, 12, 15, 21, SGE[3]); c.r(10, 12, 11, 21, SGE[4]); c.r(11, 15, 15, 18, WHT[4]); c.r(10, 10, 15, 11, OAK[4])                                                                                                                                                                        # smelling salts
    k = ell(w, h, 85, 18, 5.4, 5.4) & (ys < 22); c.on(k, OUT); j = k & ~edge(k); c.on(j, BRS[2]); c.on(j & (xs + ys < 101), BRS[3]); c.r(84, 11, 86, 13, OUT); c.px(85, 12, BRS[3])                                                                                                                                             # a handbell
    return c


def go(two=False):
    """by the door, for when they come for her: the bench, the bag, her light, her stick, her boots side by side with the laces open. Since the bridge there are two bags. Canvas 92 x 78, foot (46, 70)"""
    w, h, F = 92, 78, 70
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (9, 74):                                                                                                # board ends, cut to a foot
        k = poly(w, h, [(x, 44), (x + 9, 44), (x + 10, F), (x + 7, F), (x + 5, F - 5), (x + 3, F), (x - 1, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, BRN[2]); c.on(j & (xs < x + 3), BRN[3])
    c.r(16, 49, 76, 54, OUT); c.r(17, 50, 75, 53, BRN[2]); c.r(17, 50, 75, 50, BRN[3])
    c.r(3, 34, 88, 47, OUT); c.r(4, 35, 87, 42, BRN[3]); c.r(4, 35, 87, 35, BRN[4]); c.r(4, 43, 87, 46, BRN[1]); c.r(4, 43, 87, 43, BRN[4]); grain(c, rect(w, h, 7, 37, 84, 41), BRN[2], 14, 5, (6, 18))
    def bag(x, y, Q, n=34):                                                                                           # a doctor's bag: hinged frame, two handles, a brass catch
        k = poly(w, h, [(x, y), (x + 1, y - 13), (x + 5, y - 21), (x + n - 5, y - 21), (x + n - 1, y - 13), (x + n, y)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[2]); c.on(j & (ys < y - 15), Q[3]); c.on(j & (xs < x + 4), Q[3]); c.on(j & (xs > x + n - 5), Q[1]); c.on(j & (ys > y - 4), Q[1])
        c.r(x + 4, y - 22, x + n - 4, y - 19, OUT); c.r(x + 5, y - 21, x + n - 5, y - 20, BRS[2]); c.r(x + 5, y - 21, x + n // 2, y - 21, BRS[3]); m = x + n // 2; c.r(m - 3, y - 22, m + 3, y - 15, OUT); c.r(m - 2, y - 21, m + 2, y - 16, BRS[3]); c.r(m, y - 19, m, y - 17, OUT)
        for t in range(19):
            u, v = m - 9 + t, y - 22 - int(round(6 * np.sin(np.pi * t / 18.))); c.r(u, v - 1, u, v + 1, OUT)
        for t in range(1, 18):
            u, v = m - 9 + t, y - 22 - int(round(6 * np.sin(np.pi * t / 18.))); c.px(u, v, Q[4])
        c.r(x + 4, y - 12, x + 5, y - 3, Q[1]); c.r(x + n - 7, y - 12, x + n - 6, y - 3, Q[1]); c.r(x + 7, y - 13, x + 13, y - 13, Q[4])
    if two:
        bag(43, 37, [LTH[1], '#6a3a1e', '#96582e', '#bc7c46', '#dca46c'], 31); c.r(64, 26, 68, 30, OUT); c.r(65, 27, 67, 29, PNK[3])
    bag(17, 40, LTH)
    if not two:
        c.r(54, 35, 69, 42, OUT); c.r(55, 36, 68, 41, WHT[3]); c.r(55, 36, 68, 36, WHT[4]); c.r(55, 39, 68, 39, RED[2]); c.r(55, 41, 68, 41, WHT[1]); c.r(55, 28, 68, 35, OUT); c.r(56, 29, 67, 34, NAV[3]); c.r(56, 29, 67, 29, NAV[4]); c.r(56, 32, 67, 32, NAV[2]); c.r(56, 34, 67, 34, NAV[2])           # two towels, folded
    bar(c, (8, 6), (11, F - 2), 2, OAK[3], OAK[5]); [c.px(int(round(14 + 5 * np.cos(a))) + d, int(round(7 - 5 * np.sin(a))) + e, OUT) for a in np.linspace(0, 3.4, 26) for d in (-1, 0, 1) for e in (-1, 0, 1)]; [c.px(int(round(14 + 5 * np.cos(a))), int(round(7 - 5 * np.sin(a))), OAK[5] if a > 1 else OAK[4]) for a in np.linspace(0, 3.3, 26)]    # her stick
    for x in (27, 43):                                                                                                # boots, small ones
        k = poly(w, h, [(x, F - 14), (x + 8, F - 14), (x + 8, F - 7), (x + 12, F - 5), (x + 13, F), (x, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, LTH[3]); c.on(j & (xs < x + 3), LTH[4]); c.r(x + 1, F - 13, x + 7, F - 12, '#2c1c18'); c.r(x + 1, F - 1, x + 12, F - 1, LTH[0]); [c.r(x + 5, y, x + 7, y, WHT[2]) for y in (F - 10, F - 8)]; c.px(x + 9, F - 7, WHT[2])
    return c


def light(lit=False):
    """her lantern: tin and glass, a ring to carry it by. It's never let go out. It stands on the end of the bench. Canvas 26 x 40"""
    w, h = 26, 40
    c = Cv(w, h); ys, xs = grid(w, h); r = np.hypot(xs - 12.5, ys - 6.); c.on((r < 5.6) & (r > 2.6), OUT); c.on((r < 4.7) & (r > 3.5), IRN[4]); c.on((r < 4.7) & (r > 3.5) & (xs + ys < 17), IRN[5])                                                                   # the ring
    P(c, [(6, 14), (10, 9), (15, 9), (19, 14)], IRN[4]); c.r(10, 11, 12, 12, IRN[5]); c.r(5, 14, 20, 31, OUT); g = rect(w, h, 6, 15, 19, 28); G = ('#6e4c24', '#c88434', '#f4b850', '#ffe494') if lit else ('#6a6450', '#8e8260', '#c4a868', '#f0d488'); d = np.hypot((xs - 12.5) / 1., (ys - 20.5) / 1.25); c.on(g, G[0]); c.on(g & (d < 8), G[1]); c.on(g & (d < 5.6), G[2]); c.on(g & (d < 3.6), G[3])       # a small halo
    c.r(11, 24, 14, 28, OUT); c.r(12, 24, 14, 28, WHT[3]); c.r(14, 25, 14, 28, WHT[1]); c.r(12, 19, 13, 22, '#fff8d4'); c.px(12, 18, '#ffb040'); c.px(13, 17, '#ffb040'); c.px(12, 23, '#e07828'); c.px(13, 23, OUT)                                                                   # the flame
    c.r(7, 16, 7, 19, '#ffffff'); c.r(8, 16, 9, 16, '#ffffff'); c.px(8, 17, '#ffffff'); c.r(6, 15, 6, 28, IRN[4]); c.r(19, 15, 19, 28, IRN[2]); c.r(6, 14, 19, 14, IRN[3]); c.r(6, 29, 19, 30, IRN[3]); c.r(6, 29, 14, 29, IRN[5])                                                        # a glint in the corner
    return c


def cradle(cap=False):
    """a cradle on rockers, that's gone out to half the houses in the valley and come back. There's nobody due. The blanket's aired all the same; from the fourth chapter on, a hat. Canvas 64 x 76, foot (32, 68)"""
    w, h, F = 64, 76, 68
    c = Cv(w, h); ys, xs = grid(w, h)
    k = poly(w, h, [(8, 40), (8, 17), (13, 8), (22, 3), (41, 3), (50, 8), (55, 17), (55, 40)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ASH[3]); c.on(j & (ys < 7), ASH[5]); c.on(j & (xs < 14), ASH[4]); c.on(j & (xs > 48), ASH[2]); [c.on(j & (np.abs(xs - 31.5 - q * (.72 + (ys - 3) * .012)) < .6), ASH[1]) for q in (-18, -9, 0, 9, 18)]       # the hood, bent boards
    k = poly(w, h, [(13, 40), (13, 21), (18, 14), (25, 11), (38, 11), (45, 14), (50, 21), (50, 40)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#6a4630'); c.on(j & (ys < 19), '#4c3022'); c.on(j & (xs > 44), '#4c3022')                                                           # in under it
    k = poly(w, h, [(17, 32), (20, 26), (43, 26), (46, 32), (45, 40), (18, 40)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (ys < 29), WHT[4]); c.on(j & (xs > 42), WHT[1]); c.on(ell(w, h, 31.5, 33, 7, 2), WHT[2])                                                            # a pillow the size of a hand
    k = poly(w, h, [(11, 35), (52, 35), (54, 49), (9, 49)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SGE[3]); [c.on(j & (np.abs(xs - x) < .6), WHT[3]) for x in (17, 24, 31, 38, 45)]; [c.on(j & (ys == y), WHT[3]) for y in (40, 45)]; c.on(j & (xs > 49), SGE[2]); c.r(11, 34, 52, 38, OUT); c.r(12, 35, 51, 37, WHT[3]); c.r(12, 35, 51, 35, WHT[4])            # the blanket, turned down
    P(c, [(5, 30), (10, 30), (13, 47), (10, 58), (6, 47)], ASH[4]); P(c, [(53, 30), (58, 30), (57, 47), (53, 58), (50, 47)], ASH[2])                                                                                  # the sides
    k = poly(w, h, [(6, 46), (57, 46), (53, 63), (10, 63)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ASH[3]); c.on(j & (ys < 49), ASH[5]); c.on(j & (ys > 60), ASH[1]); c.on(j & (xs > 51), ASH[2]); grain(c, j & (ys > 50) & (ys < 60), ASH[2], 8, 4, (4, 10)); stamp(c, 28, 51, ('.OO.OO.', 'OrrOrrO', 'OrrrrrO', '.OrrrO.', '..OrO..', '...O...'), {'O': RED[0], 'r': RED[2]}); [c.r(x, 59, x + 2, 59, SGE[2]) for x in range(15, 48, 4)]          # its foot, a painted heart
    for x in range(3, 61):                                                                                              # the rocker: one long curve, up at both ends
        y = F - int(round(((x - 31.5) / 28.5) ** 2 * 9)); c.r(x, y - 5, x, y, OUT)
    for x in range(4, 60):
        y = F - int(round(((x - 31.5) / 28.5) ** 2 * 9)); c.r(x, y - 4, x, y - 1, OAK[3]); c.px(x, y - 4, OAK[5]); c.px(x, y - 1, OAK[1])
    if cap:                                                                                                             # it's a hat; it's for a very small person
        k = ell(w, h, 40, 44, 6.4, 6.4) & (ys < 47); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[3]); c.on(j & (xs < 39), RED[4]); c.on(j & (ys % 3 == 1), RED[2]); c.r(33, 45, 47, 49, OUT); c.r(34, 46, 46, 48, WHT[4]); [c.r(x, 46, x, 48, WHT[1]) for x in range(36, 47, 3)]; disc(c, 40, 37, 2, 2, WHT[4]); c.px(41, 38, WHT[1])
    return c


def nurse():
    """a low chair for sitting up in: buttoned, rust red, no arms to knock an elbow on. There's a sock on the needles. Canvas 64 x 62, foot (27, 54)"""
    w, h, F = 64, 62, 54
    c = Cv(w, h); ys, xs = grid(w, h); Q = [BRN[0], BRN[1], BRN[2], BRN[3], BRN[4]]
    k = poly(w, h, [(10, 34), (7, 20), (9, 11), (15, 5), (27, 3), (39, 5), (45, 11), (47, 20), (44, 34)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[2]); c.on(j & (np.hypot((xs - 20) / 12., (ys - 12) / 7.) < 1), Q[3]); c.on(j & (ys < 6), Q[4]); c.on(j & (xs > 41), Q[1]); c.on(j & (ys > 30), Q[1])
    B = [(18, 11), (27, 11), (36, 11), (13, 18), (22, 18), (31, 18), (40, 18), (18, 25), (27, 25), (36, 25)]                                       # buttons, the cloth pulled to them
    for (x, y) in B:
        for (a, b) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            [c.px(x + a * d, y + b * int(round(d * .75)), Q[1]) for d in range(1, 5) if j[y + b * int(round(d * .75)), x + a * d]]
    for (x, y) in B:
        c.r(x, y, x + 1, y + 1, Q[0]); c.px(x, y, Q[4])
    k = poly(w, h, [(8, 34), (12, 30), (42, 30), (46, 34), (48, 41), (45, 45), (9, 45), (6, 41)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[3]); c.on(j & (ys < 33), Q[4]); c.on(j & (ys > 39), Q[2]); c.on(j & (ys > 42), Q[1]); c.r(8, 39, 46, 39, Q[4])
    c.r(8, 44, 46, 48, OUT)
    for x in range(9, 46, 3):                                                                                          # a fringe
        c.r(x, 45, x + 1, 47, CRU[3]); c.r(x + 2, 45, x + 2, 47, CRU[1])
    for x in (9, 41):
        P(c, [(x, 48), (x + 4, 48), (x + 3, F), (x + 1, F)], OAK[3]); c.r(x + 1, 49, x + 1, F - 2, OAK[5])
    bar(c, (24, 34), (42, 31), 1, ASH[3], ASH[5]); bar(c, (24, 37), (43, 36), 1, ASH[3], ASH[5]); c.r(42, 30, 44, 32, OUT); c.px(43, 31, RED[4]); c.r(43, 35, 45, 37, OUT); c.px(44, 36, RED[4])                                                         # two needles
    k = poly(w, h, [(16, 32), (27, 32), (28, 39), (35, 40), (36, 44), (22, 44), (17, 40)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, NAV[3]); c.on(j & (ys < 36) & (xs % 2 == 0), NAV[2]); c.on(j & (ys > 38) & ((xs + ys) % 3 == 0), NAV[2]); c.on(j & (ys > 36) & (ys < 39), WHT[3]); c.on(j & (xs > 32), WHT[3])                               # a sock, white at the toe
    disc(c, 54, F - 4, 4.8, 4.6, NAV[2]); q = ell(w, h, 54, F - 4, 3.8, 3.6); [c.on(q & (np.abs((xs - 54) * .6 + (ys - F + 4) - d) < .6), NAV[4]) for d in (-3, 0)]; c.on(q & (np.abs((xs - 54) * -.8 + (ys - F + 4) - 3) < .6), NAV[1]); [c.px(36 + u, 43 + int(round(6 * (u / 14.) ** 2)), NAV[4]) for u in range(15)]; [c.px(36 + u, 44 + int(round(6 * (u / 14.) ** 2)), NAV[1]) for u in range(13)]     # its wool, on the floor
    return c


def bed_d():
    """Della's: turned spindles, a white cover with a woven border, everything square; the pillow hardly dented. She sleeps on top of it as often as in it, under the shawl. Canvas 82 x 126, foot (41, 118)"""
    w, h, F = 82, 126, 118
    c = Cv(w, h); ys, xs = grid(w, h)
    def rail(y0, y1, n):                                                                                                # an end: a rail, spindles, two ball posts
        for x in range(14, 68, 8):
            c.r(x - 1, y0 + 4, x + 3, y1, OUT); c.r(x, y0 + 5, x + 2, y1 - 1, ASH[2]); c.r(x, y0 + 5, x, y1 - 1, ASH[4]); [(c.r(x - 1, y, x + 3, y + 3, OUT), c.r(x - 1 + 1, y + 1, x + 2, y + 2, ASH[3]), c.px(x, y + 1, ASH[5])) for y in range(y0 + 11, y1 - 4, 11)]
        c.r(6, y0, 75, y0 + 6, OUT); c.r(7, y0 + 1, 74, y0 + 5, ASH[3]); c.r(7, y0 + 1, 74, y0 + 1, ASH[5]); c.r(7, y0 + 5, 74, y0 + 5, ASH[1])
        for x in (4, 72):
            c.r(x, y0 - 1, x + 6, n, OUT); c.r(x + 1, y0, x + 5, n - 1, ASH[3]); c.r(x + 1, y0, x + 2, n - 1, ASH[5]); c.r(x + 5, y0, x + 5, n - 1, ASH[1]); disc(c, x + 3, y0 - 4, 3.6, 3.6, ASH[3]); c.px(x + 2, y0 - 6, ASH[5]); c.px(x + 1, y0 - 5, ASH[5])
    rail(12, 40, 60)
    c.r(8, 33, 73, F - 11, OUT); c.r(9, 34, 72, F - 12, WHT[2])
    k = poly(w, h, [(17, 34), (22, 28), (58, 28), (64, 34), (64, 42), (59, 47), (22, 47), (17, 42)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (ys < 33), WHT[4]); c.on(j & ((ys > 43) | (xs > 60)), WHT[1]); c.on(ell(w, h, 41, 37, 9, 2.6), WHT[2]); [c.px(x, 45, RED[2]) for x in range(23, 60, 3)]; [c.px(x, 44, RED[2]) for x in range(24, 60, 6)]                                         # one pillow, red stitched
    c.r(7, 48, 74, F - 11, OUT); c.r(8, 49, 73, F - 12, WHT[3]); c.r(8, 49, 73, 50, WHT[4])
    for y in range(54, F - 42, 6):                                                                                     # candlewick: knots in lozenges
        [c.px(x, y, WHT[1]) for x in range(12 + (y // 6 % 2) * 4, 72, 8)]; [c.px(x + 1, y + 1, WHT[0]) for x in range(12 + (y // 6 % 2) * 4, 71, 8)]
    for y in (F - 41, F - 32):                                                                                         # the woven border
        c.r(8, y, 73, y + 1, RED[2])
    for x in range(8, 74, 6):
        stamp(c, x, F - 39, ('..a..', '.aba.', 'abcba', '.aba.', '..a..'), {'a': RED[2], 'b': RED[4], 'c': RED[1]})
    c.r(8, F - 30, 73, F - 12, WHT[2]); [c.r(x, F - 26, x, F - 12, WHT[1]) for x in range(9, 74, 3)]
    k = poly(w, h, [(38, 53), (47, 50), (58, 52), (68, 51), (71, 58), (69, 66), (70, 74), (64, 72), (60, 78), (54, 71), (47, 69), (45, 62), (39, 59)]); c.on(k, NAV[1]); j = k & ~edge(k); c.on(j, NAV[2]); c.on(j & (xs + ys < 110), NAV[3]); c.on(j & (np.abs(xs - 54 - (ys - 52) * .3) < 1.2), NAV[1]); c.on(j & (np.abs(xs - 63 + (ys - 52) * .2) < 1.2), NAV[1]); c.on(j & (((xs * 2 + ys) % 7 == 0) | ((xs - ys * 2) % 9 == 0)), NAV[4])
    for x, y in ((39, 60), (43, 63), (46, 69), (50, 71), (54, 73), (57, 76), (60, 79), (63, 75), (67, 74), (70, 75)):               # the shawl, dropped there; its fringe
        c.r(x, y, x, y + 2, NAV[2]); c.px(x, y + 3, NAV[3])
    rail(F - 27, F - 8, F); c.r(9, F - 9, 72, F - 4, OUT); c.r(10, F - 8, 71, F - 5, ASH[2]); c.r(10, F - 8, 71, F - 8, ASH[4])
    return c


def basin(over=False):
    """where she washes her hands, forty times a day: an iron stand, a white basin, a jug under it, a clean towel. From the sixth chapter there's a cloth over the water. It's hygiene. Canvas 58 x 88, foot (29, 80)"""
    w, h, F = 58, 88, 80
    c = Cv(w, h); ys, xs = grid(w, h)
    for (a, b, d) in ((14, 30, 10), (42, 30, 46)):                                                                    # legs, bowed
        bar(c, (a, b), (d, F - 2), 2, IRN[3], IRN[5]); c.r(d - 2, F - 3, d + 4, F, OUT); c.r(d - 1, F - 2, d + 3, F - 1, IRN[3])
    bar(c, (28, 34), (28, F - 5), 2, IRN[2], IRN[4]); c.r(26, F - 7, 32, F - 4, OUT); c.r(27, F - 6, 31, F - 5, IRN[3]); c.on(ell(w, h, 28.5, F - 17, 19, 5), OUT); c.on(ell(w, h, 28.5, F - 17.4, 17.6, 3.8), IRN[2]); c.on(ell(w, h, 28.5, F - 18, 16, 2.6), IRN[3])
    k = poly(w, h, [(20, F - 19), (18, F - 25), (22, F - 30), (21, F - 33), (34, F - 33), (33, F - 30), (37, F - 25), (35, F - 19), (31, F - 17), (24, F - 17)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, NAV[2]); c.on(j & (xs < 23), NAV[4]); c.on(j & (xs > 32), NAV[1]); c.r(22, F - 32, 32, F - 32, NAV[4]); [c.px(int(round(37 + 4 * np.cos(a))), int(round(F - 25 + 4 * np.sin(a))), OUT) for a in np.linspace(-1.6, 1.6, 16)]    # the jug
    for x in (6, 49):                                                                                                 # the towel rails, over it
        c.r(x, 6, x + 2, 32, OUT); c.r(x + 1, 6, x + 1, 32, IRN[4]); c.r(x, 4, x + 2, 6, OUT); c.r(x, 3, x + 2, 5, BRS[2]); c.px(x, 3, BRS[3]); c.px(x + 1, 3, BRS[3])
    c.r(5, 9, 52, 11, OUT); c.r(6, 10, 51, 10, IRN[4]); c.r(16, 8, 38, 27, OUT); c.r(17, 9, 37, 26, WHT[3]); c.r(17, 9, 37, 10, WHT[4]); c.r(17, 9, 18, 26, WHT[4]); c.r(35, 11, 37, 26, WHT[1]); c.r(17, 20, 37, 21, RED[2]); c.r(17, 23, 37, 23, RED[2]); c.r(24, 12, 24, 19, WHT[2]); c.r(30, 12, 30, 19, WHT[2])                                            # a towel
    c.on(ell(w, h, 28.5, 32, 26, 7.4), OUT); k = (np.hypot((xs - 28.5) / 25., (ys - 32) / 14.) < 1) & (ys > 32); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[2]); c.on(j & (xs < 18), WHT[4]); c.on(j & (xs > 42), WHT[0]); c.on(ell(w, h, 28.5, 32, 24.6, 6.2), WHT[4]); c.on(ell(w, h, 28.5, 32, 24.6, 6.2) & (np.hypot((xs - 28.5) / 24.6, (ys - 32) / 6.2) > .93), NAV[2])
    if over:
        s = 9.4 + 3.4 * np.abs(np.sin((xs - 28.5) * .26 + .9)); top = ell(w, h, 30, 30.4, 22.4, 5); k = top | ((np.abs(xs - 30) < 22) & (ys > 30) & (ys < 30.4 + 5 * np.sqrt(np.clip(1 - ((xs - 30) / 22.4) ** 2, 0, 1)) + s - 4)); c.on(k, OUT); j = k & ~edge(k); c.on(j, SGE[3]); c.on(j & top, SGE[4])
        u = np.where(top, (xs - 30) / np.sqrt(np.clip(1 - ((ys - 30.4) / 9.) ** 2, .3, 1)), xs - 30); v = np.where(top, ys, ys - 5 * np.sqrt(np.clip(1 - ((xs - 30) / 22.4) ** 2, 0, 1))); c.on(j & (np.abs((u + 25) % 8 - 4) < 1), SGE[2]); c.on(j & top & ((ys == 28) | (ys == 32)), SGE[2]); c.on(j & ~top & (np.abs(v - 33.5) < .8), SGE[2]); c.on(j & (np.abs(u % 8) < 1) & (np.abs(v % 5) < 1), WHT[3])
        c.on(j & ~top & (np.sin((xs - 28.5) * .52 + 1.8) > .75), SGE[2]); e = edge(k) & ~top & (ys > 38); c.on(np.roll(e, -1, 0) & j, WHT[3])     # a cloth: its checks go over the rim and hang; the basin's lip shows at the left
    else:
        c.on(ell(w, h, 28.5, 33, 20.4, 4.2), '#7fb4bc'); c.on(ell(w, h, 26, 32.4, 14, 2.4), '#a8d4d4'); c.r(18, 32, 25, 32, '#e4f6f2'); c.r(43, 28, 49, 32, OUT); c.r(44, 29, 48, 31, PNK[3]); c.r(44, 29, 47, 29, PNK[4])                                                                                                                                       # water, soap
    return c


def rug():
    """a round mat, worked in rings out of what was left of other people's wool. Canvas 112 x 60, foot (56, 30)"""
    w, h = 112, 60
    c = Cv(w, h); ys, xs = grid(w, h); r = np.hypot((xs - 55.5) / 53., (ys - 29.5) / 27.); t = np.arctan2((ys - 29.5) / 27., (xs - 55.5) / 53.)
    c.on(r + .018 * np.cos(t * 28) < 1, OUT); m = r + .018 * np.cos(t * 28) < .972; Q = (RED[2], WHT[2], NAV[2], CRU[3], SGE[2], WHT[2], BRN[2], NAV[3], CRU[3], RED[2])
    for i, q in enumerate(Q):
        a, b = 1.02 - i * .1, 1.02 - (i + 1) * .1; g = m & (r <= a) & (r > b); n = max(8, 44 - i * 4); s = ((t / (2 * np.pi) * n + (i % 2) * .5) % 1); c.on(g, q); c.on(g & (s < .16), M(q, '#5a3a2c', .26)); c.on(g & (s > .4) & (s < .74) & (r > (a + b) / 2), M(q, '#ffffff', .26)); c.on(g & (r < b + .014), M(q, '#5a3a2c', .22))
    return c


# ---------------------------------------------------------------- what hangs on the wall
def pegs(home=False):
    """a board with pegs: a miller's coat, white to the elbows, his paper hat, a folding rule. They've hung there thirty years, and been washed every spring. When he's home (the epilogue) only an apron is left. Canvas 58 x 66: hangs on the wall"""
    w, h = 58, 66
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(2, 6, 55, 13, OUT); c.r(3, 7, 54, 12, BRN[2]); c.r(3, 7, 54, 7, BRN[4]); c.r(3, 12, 54, 12, BRN[1])
    for x in (14, 36, 50):
        c.r(x - 1, 8, x + 2, 13, OUT); c.r(x, 9, x + 1, 12, ASH[3]); c.px(x, 9, ASH[5])
    if home:
        for s in (-1, 1):                                                                                             # a loop for the neck, over the peg
            [c.r(int(round(36.5 + s * 5.5 * u ** .8)) - 1, 12 + int(9 * u), int(round(36.5 + s * 5.5 * u ** .8)) + 1, 13 + int(9 * u), OUT) for u in np.linspace(0, 1, 14)]
        for s in (-1, 1):
            [c.r(int(round(36.5 + s * 5.5 * u ** .8)), 12 + int(9 * u), int(round(36.5 + s * 5.5 * u ** .8)), 13 + int(9 * u), NAV[4]) for u in np.linspace(0, 1, 14)]
        for s, n in ((-1, 17), (1, 13)):                                                                             # strings, untied
            P_ = [(int(round(36.5 + s * (8 + 4.5 * np.sin(u * 2.2)))), 34 + int(n * u)) for u in np.linspace(0, 1, 26)]; [c.r(x - 1, y, x + 1, y + 1, OUT) for x, y in P_]; [c.px(x, y, NAV[4]) for x, y in P_]
        k = poly(w, h, [(31, 21), (42, 21), (43, 33), (30, 33)]) | poly(w, h, [(29, 33), (44, 33), (46, 46), (47, 60), (41, 61), (36, 60), (31, 62), (26, 60), (27, 46)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, NAV[3]); c.on(j & (xs % 4 == 1), WHT[2]); c.on(j & (np.abs(xs - 40 - (ys - 34) * .12) < 1) & (ys > 35), NAV[2]); c.on(j & (np.abs(xs - 32 + (ys - 34) * .1) < 1) & (ys > 38), NAV[2]); c.on(j & (xs < 30) & (ys > 36), NAV[4]); c.on(j & (ys < 23), WHT[3])        # a narrow bib, a skirt with two folds in it
        c.r(29, 33, 44, 35, OUT); c.r(30, 34, 43, 34, WHT[3]); c.on(j & (np.hypot((xs - 34) / 4., (ys - 47) / 3.) < 1) & ((xs + ys) % 2 == 0), WHT[3])                                             # the band; a hand's worth of flour
        return c
    for s in (-1, 1):                                                                                                 # two sleeves, hanging
        k = poly(w, h, [(14.5 + s * 5, 16), (14.5 + s * 9, 18), (14.5 + s * 12.4, 30), (14.5 + s * 12, 46), (14.5 + s * 7, 46), (14.5 + s * 6, 30)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3 if s < 0 else 1]); c.on(j & (ys == 42), WHT[0]); c.on(j & (ys > 42), WHT[4 if s < 0 else 2])
    k = poly(w, h, [(10, 14), (14, 12), (19, 14), (22, 18), (22, 34), (24, 62), (5, 62), (7, 34), (7, 18)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (xs < 10), WHT[4]); c.on(j & (xs > 19), WHT[1]); c.on(j & (ys > 59), WHT[1]); c.on(j & (np.abs(xs - 11 + (ys - 34) * .06) < .6) & (ys > 34), WHT[1]); c.on(j & (np.abs(xs - 18 - (ys - 34) * .06) < .6) & (ys > 36), WHT[1])
    P(c, [(9, 14), (14, 13), (14, 21), (9, 19)], WHT[4]); P(c, [(15, 13), (20, 14), (20, 19), (15, 21)], WHT[2]); c.r(14, 21, 14, 60, WHT[0]); [c.px(16, y, NAV[1]) for y in (24, 31, 38, 45)]; c.r(17, 26, 20, 26, WHT[0]); c.r(17, 26, 17, 29, WHT[0]); c.r(20, 26, 20, 29, WHT[0])                      # a collar, buttons, a pocket
    P(c, [(29, 19), (31, 11), (42, 11), (44, 19)], WHT[3]); c.r(30, 11, 43, 12, OUT); c.r(29, 16, 44, 20, OUT); c.r(30, 17, 43, 19, WHT[4]); c.r(30, 19, 43, 19, WHT[1]); c.r(33, 13, 33, 15, WHT[1]); c.r(37, 13, 37, 15, WHT[1]); c.r(40, 13, 40, 15, WHT[1])                                     # the paper hat, folded from a sack
    for p, q in (((49, 13), (45, 25)), ((45, 25), (52, 34)), ((52, 34), (46, 44))):                                       # the rule, half open
        bar(c, p, q, 3, '#f0c848', '#fff0a0', '#d8a830')
    for p, q in (((49, 13), (45, 25)), ((45, 25), (52, 34)), ((52, 34), (46, 44))):
        [c.px(int(round(p[0] + (q[0] - p[0]) * u)) + 2, int(round(p[1] + (q[1] - p[1]) * u)) + 1, IRN[1]) for u in (.2, .4, .6, .8)]
    for x, y in ((46, 26), (53, 35), (50, 14)):
        c.r(x, y, x + 1, y + 1, IRN[4])
    return c


def fiddle():
    """six tunes in it, and one that isn't asked for. Canvas 26 x 40"""
    w, h = 26, 40
    c = Cv(w, h); ys, xs = grid(w, h); Q = ['#4a1c10', '#83381c', '#b45c2c', '#d88844', '#f4bc78']
    for y in range(4, 35):                                                                                            # the bow: bent a little, a tip, a frog
        x = 21 + int(round(1.6 * np.sin(np.pi * (y - 4) / 30.))); c.r(x - 1, y, x + 1, y, OUT)
    for y in range(4, 35):
        x = 21 + int(round(1.6 * np.sin(np.pi * (y - 4) / 30.))); c.px(x, y, OAK[4]); 5 < y < 31 and c.px(19, y, WHT[2])
    c.r(18, 3, 21, 5, OUT); c.px(20, 4, OAK[5]); c.r(18, 30, 22, 34, OUT); c.r(19, 31, 21, 33, IRN[2]); c.px(20, 32, WHT[4]); c.r(20, 35, 22, 36, OUT)
    c.r(8, 7, 10, 20, OUT); c.px(9, 8, Q[3]); c.r(9, 9, 9, 24, '#241a1c'); c.on(ell(w, h, 8.6, 4, 3, 2.9), OUT); c.on(ell(w, h, 8.6, 4, 2, 1.9), Q[3]); c.px(9, 4, OUT); c.px(8, 5, OUT); c.px(8, 3, Q[4]); [c.r(x, y, x + 1, y, OUT) for x, y in ((6, 8), (11, 9), (6, 10), (11, 11))]                  # a scroll, four pegs
    k = ell(w, h, 9, 22, 5.6, 4.4) | ell(w, h, 9, 31, 7, 5.6) | rect(w, h, 5, 23, 13, 29); k &= ~(ell(w, h, 2.6, 26.5, 2.6, 2.4) | ell(w, h, 15.4, 26.5, 2.6, 2.4)); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[2]); c.on(j & (xs + ys * .3 < 16), Q[3]); c.on(j & (xs > 12), Q[1]); c.r(6, 19, 7, 19, Q[4]); c.r(4, 29, 4, 32, Q[4])              # a waist
    c.r(9, 17, 9, 25, '#241a1c'); c.r(7, 28, 11, 28, ASH[4]); c.r(8, 32, 10, 35, '#241a1c'); [c.px(x, y, OUT) for x, y in ((6, 25), (6, 26), (7, 27), (12, 25), (12, 26), (11, 27))]; c.r(9, 26, 9, 31, WHT[3])
    return c


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c); ys, xs = grid(c.w, c.h); X = K.px_(9.3)
    K.planks(c, fl, FLR, 33, (15, 14, 16, 15), (90, 170)); K.wear(c, fl, [[(7, 8), (7, 5), (5.6, 2)], [(7, 5), (9, 4.4), (12.6, 2.6)]], '#ead6b4', .26, 12)
    rng = np.random.default_rng(12)
    for _ in range(150):                                                                                              # flour: thick by the stones, thin by the door
        a = X + 20 + int(abs(rng.normal()) * 60); b = 128 + int(abs(rng.normal()) * 34); L = int(rng.integers(2, 11)); a + L < c.w - 13 and b < c.h - 14 and c.r(a, b, a + L, b, M(FLR[3], WHT[3], .6))
    not night and K.sun(c, fl, WIN, .24, .1)
    # the house's wall: plaster between oak posts, red boards under a rail
    a, b = 12, X - 1; c.r(a, 8, b, 99, PLS[2]); c.r(a, 8, b, 12, PLS[0]); c.r(a, 13, b, 15, PLS[1])
    for _ in range(40):
        u, v, L = int(rng.integers(a, b - 18)), int(rng.integers(18, 58)), int(rng.integers(4, 15)); c.r(u, v, u + L, v, PLS[3] if rng.random() < .6 else M(PLS[1], PLS[2], .5))
    for i, x in enumerate(range(a, b + 1, 13)):                                                                        # the boards
        c.r(x, 65, min(b, x + 12), 93, (BRN[2], M(BRN[1], BRN[2], .6), M(BRN[2], BRN[3], .3))[(i * 2) % 3]); c.r(x, 65, x, 93, BRN[0]); c.r(x + 1, 65, x + 1, 93, BRN[3])
    grain(c, rect(c.w, c.h, a + 3, 68, b - 3, 91), BRN[1], 40, 6, (3, 9)); c.r(a, 61, b, 66, OUT); c.r(a, 62, b, 65, OAK[3]); c.r(a, 62, b, 62, OAK[5]); c.r(a, 65, b, 65, OAK[1]); c.r(a, 92, b, 99, OUT); c.r(a, 93, b, 98, OAK[2]); c.r(a, 93, b, 93, OAK[4]); c.r(a, 98, b, 98, OAK[0])
    # the mill's: river stone, big, with flour in the joints
    c.r(X, 8, c.w - 13, 99, STN[1]); y = 9
    while y < 98:
        n = int(rng.integers(12, 19)); x = X - int(rng.integers(0, 16))
        while x < c.w - 13:
            L = int(rng.integers(17, 34)); e, f = min(c.w - 14, x + L - 2), min(98, y + n - 2); s = max(X, x); q = (STN[2], STN[3], M(STN[2], STN[3], .5), M(STN[2], '#a8906c', .4))[int(rng.integers(0, 4))]
            if e - s > 3 and f > y + 2:
                c.r(s, y, e, f, q); c.r(s + 1, y, e - 1, y, STN[4]); c.r(s, f, e, f, STN[0]); c.r(e, y + 1, e, f, M(q, STN[0], .5)); [c.px(p, z, STN[1]) for p, z in ((s, y), (e, y), (s, f), (e, f))]; c.r(s + 4, y + 4, s + 4 + L // 4, y + 4, M(q, STN[4], .4)) if e - s > 14 else None
            x += L
        y += n
    c.r(X, 8, c.w - 13, 13, M(STN[0], STN[1], .4)); c.r(X, 99, c.w - 13, 99, OUT)
    for x in (12, 150 - 14):                                                                                    # posts, and a brace
        c.r(x, 8, x + 9, 99, OUT); c.r(x + 1, 8, x + 8, 98, OAK[2]); c.r(x + 1, 8, x + 2, 98, OAK[4]); c.r(x + 8, 8, x + 8, 98, OAK[1]); [c.r(x + 4, y, x + 4, y + 9, OAK[1]) for y in (20, 47, 74)]
    # the window: small panes, a deep sill, red curtains; the race goes by outside
    x = K.px_(WIN[0]); A = ('#131a2b', '#1c2842', '#2c3c62') if night else ('#86b4c0', '#b4d6da', '#f0f8ee')
    c.r(x - 25, 15, x + 25, 61, OUT); c.r(x - 24, 16, x + 24, 60, OAK[3]); c.r(x - 24, 16, x + 24, 16, OAK[5]); c.r(x - 20, 19, x + 20, 57, OUT); g = rect(c.w, c.h, x - 19, 20, x + 19, 56); c.on(g, A[1]); c.on(ell(c.w, c.h, x - 5, 27, 9, 3) & g & (not night), A[2])
    c.on(g & (ys > 38 + 2 * np.sin(xs / 5.)), '#14222a' if night else '#789858'); c.on(g & (ys > 45), '#1c3040' if night else '#5e9aac'); [c.r(x + u, v, x + u + L, v, '#4a6480' if night else '#c4e4e6') for u, v, L in ((-15, 48, 8), (2, 47, 11), (-4, 52, 9), (8, 54, 7))]; night and disc(c, x + 9, 26, 3, 3, '#ece8cc', None)
    for u in (x - 7, x + 6):
        c.r(u, 19, u + 1, 57, OAK[3]); c.r(u, 19, u, 57, OAK[5])
    for v in (31, 44):
        c.r(x - 19, v, x + 19, v + 1, OAK[3]); c.r(x - 19, v, x + 19, v, OAK[5])
    c.r(x - 28, 13, x + 28, 16, OUT); c.r(x - 27, 14, x + 27, 15, BRS[2]); c.r(x - 27, 14, x + 27, 14, BRS[3]); disc(c, x - 29, 14, 2, 2, BRS[3]); disc(c, x + 29, 14, 2, 2, BRS[3])
    for s in (-1, 1):                                                                                                 # curtains, tied back
        for y in range(16, 60):
            n = 13 - int(round(7 * np.exp(-((y - 44) / 9.) ** 2))) - (1 if y < 20 else 0); e = x + s * 26; p, q = sorted((e, e - s * n)); c.r(p, y, q, y, OUT)
            for u in range(p + 1, q):
                v = (u - p) % 5; c.px(u, y, (RED[3], RED[2], RED[2], RED[1], RED[2])[v] if s < 0 else (RED[2], RED[1], RED[2], RED[2], RED[1])[v])
        e = x + s * 26; p, q = sorted((e, e - s * 7)); c.r(p, 43, q, 45, OUT); c.r(p + 1, 44, q - 1, 44, WHT[3]); p, q = sorted((e, e - s * 13)); c.r(p, 60, q, 60, OUT)
    c.r(x - 30, 60, x + 30, 65, OUT); c.r(x - 29, 61, x + 29, 63, OAK[4]); c.r(x - 29, 61, x + 29, 61, OAK[5]); c.r(x - 29, 64, x + 29, 64, OAK[1])
    hang(c, fiddle(), 280, 17, .72)
    K.frame(c, DOOR, [OUT, '#7a4a3a', '#a86a50', '#cc8c6c'])
    return c


FEET = {'oven': (64, 134), 'oven_n': (64, 134), 'trough': (48, 58), 'sacks': (34, 58), 'gear': (64, 134), 'tun': (46, 132), 'table': (42, 64), 'table_n': (42, 64), 'chair_s': (18, 52), 'chair_w': (20, 50), 'scales': (46, 78), 'stone': (55, 70), 'bed_a': (42, 120), 'books': (49, 74), 'go': (46, 70), 'go2': (46, 70),
        'light': (12, 62), 'light_n': (12, 62), 'cradle': (32, 68), 'cradle_hat': (32, 68), 'nurse': (27, 54), 'bed_d': (41, 118), 'basin': (29, 80), 'basin_over': (29, 80), 'rug': (56, 30), 'pegs': (29, 58), 'pegs_home': (29, 58)}
MAKE = {'oven': oven, 'oven_n': lambda: oven(True), 'trough': trough, 'sacks': sacks, 'gear': gear, 'tun': tun, 'table': table, 'table_n': lambda: table(True), 'chair_s': chair_s, 'chair_w': chair_w, 'scales': scales, 'stone': stone, 'bed_a': bed_a, 'books': books, 'go': go, 'go2': lambda: go(True),
        'light': light, 'light_n': lambda: light(True), 'cradle': cradle, 'cradle_hat': lambda: cradle(True), 'nurse': nurse, 'bed_d': bed_d, 'basin': basin, 'basin_over': lambda: basin(True), 'rug': rug, 'pegs': pegs, 'pegs_home': lambda: pegs(True)}
WALLP = {'fiddle': fiddle}
FLAT = ('rug', 'pegs', 'pegs_home')
DECO = ('light', 'light_n')
BOX = {'oven': (-1.75, -.75, 1.65, 0), 'trough': (-1.3, -.45, 1.3, 0), 'sacks': (-.95, -.45, .95, 0), 'gear': (-1.95, -.6, 1.15, 0), 'tun': (-1.3, -.6, 1.3, 0), 'table': (-1.05, -.55, 1.05, 0), 'chair_s': (-.45, -.35, .45, 0), 'chair_w': (-.45, -.35, .45, 0), 'scales': (-.9, -.3, .9, 0), 'stone': (-1.45, -.7, 1.45, 0),
       'bed_a': (-1.15, -2.5, 1.15, 0), 'books': (-1.4, -.45, 1.4, 0), 'go': (-1.3, -.4, 1.3, 0), 'cradle': (-.85, -.5, .85, 0), 'nurse': (-.7, -.4, .95, 0), 'bed_d': (-1.15, -2.45, 1.15, 0), 'basin': (-.7, -.4, .7, 0)}
PLACE = [('oven', 2.02, 1.1), ('trough', 5.6, .85), ('pegs', 7.42, -.95), ('sacks', 8.0, .95), ('gear', 11.12, .95), ('tun', 13.6, 1.5), ('scales', 7.1, 3.9), ('chair_s', 2.7, 3.38), ('table', 2.75, 4.7), ('chair_w', 4.55, 4.65), ('stone', 11.3, 3.95), ('basin', 14.1, 4.7),
         ('bed_a', 1.3, 8.72), ('books', 4.0, 8.72), ('go', 9.85, 8.72), ('light', 10.72, 8.73), ('rug', 10.45, 5.85), ('nurse', 9.3, 6.0), ('cradle', 11.5, 6.3), ('bed_d', 13.75, 8.72)]
KEY, PIC, PRE, HER = 'home_fenn', 'room_fenn', 'fn_', (6.7, 6.6)
SPOTS = {'Abel': (8.9, 3.2), 'Della': (6.5, 6.6), 'the oven': (2.0, 1.6), 'the trough': (5.6, 1.4), 'the stones': (13.4, 2.0), 'the births books': (3.4, 7.8), 'the cradle': (11.4, 6.8), 'her bed': (12.2, 7.6), 'the basin': (12.9, 5.0), 'his chair': (2.7, 3.76), 'her chair': (4.55, 5.05), 'the nursing chair': (9.2, 6.4), 'the bag': (9.7, 7.9), 'his bed': (2.85, 7.6)}
GLOW = [(1.95, 1.1, 48, 165, (255, 150, 76), .84), (2.5, 4.7, 56, 165, (255, 204, 134), .68), (10.72, 8.73, 44, 130, (255, 200, 122), .58), (8.2, 5.0, 0, 310, (214, 184, 152), .25)]
EXTRA = "home:{abel:[8.9,3.2],della:[6.5,6.6]},seat:{fn_chair_s:{f:'S',lift:3},fn_chair_w:{f:'W',dx:-.04},fn_nurse:{f:'S',lift:2}},\n  when:[['fn_cradle','fn_cradle_hat',()=>typeof cp3Ch==='function'&&cp3Ch()>=4],['fn_go','fn_go2',()=>typeof cp3Ch==='function'&&cp3Ch()>=5],['fn_basin','fn_basin_over',()=>typeof cp3Ch==='function'&&cp3Ch()>=6],['fn_pegs','fn_pegs_home',()=>typeof cp3Ch==='function'&&cp3Ch()>=14]]"
