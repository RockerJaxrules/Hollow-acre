"""dunn_f.py: Sheriff Dunn's, the office below: his desk, his father's cabinets, a kitchen in the corner, and the lock-up, whose door has stood open so long that he sleeps in there. Upstairs is
for the boy. Four times he tried to leave; the map on the wall knows it, and so does the bottom drawer.

15 paces by 8. roomkit_f.py gives the beam and the side walls; every piece is drawn here by itself. Light from the upper left; by night the desk lamp, the range, a candle in the cell.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture
from carp_f import P, grain, stamp                                                                   # an outlined shape in one colour, strokes along the wood, small things dot by dot: lines too

Cv, M, OUT, grid, rect, ell, poly, edge, say = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge, K.say
BRS = K.BRS
FLR = ['#3a221a', '#6b4432', '#875840', '#9c6c50', '#b88868']                                   # the floor: pine, gone red
FLOORC = '#875840'
CRM = ['#a8926c', '#cbb68c', '#e2d1a8', '#efe3c2', '#faf4de']                                   # the paint of a public office: cream over green
GRN = ['#2c3d34', '#456050', '#5a7a65', '#769878', '#a0bc98']
STN = ['#393b43', '#63666e', '#7f848a', '#9ea3a4', '#c0c4c0']                                   # the lock-up
OAK = ['#2e1a10', '#5e3a20', '#8c5a2e', '#b47e44', '#d4a464', '#eecb8c']
WLN = ['#23130f', '#442619', '#663c26', '#875436', '#a8744e', '#caa07a']                        # his father's, darker
IRN = ['#15151b', '#272931', '#3f434d', '#5f6570', '#8b929a', '#c2c8c8']
STL = ['#2f3b3a', '#4b5d58', '#697f76', '#8a9f92', '#b2c2b0']                                   # office steel, a gray green
RED = ['#4c1a1c', '#842c28', '#b84436', '#d86c4c', '#f0a07c']
KHA = ['#46361f', '#77603a', '#a18856', '#c6ad78', '#e6d6a8']
NAV = ['#1f2c44', '#35496a', '#567094', '#86a0b8', '#b8ccd4']
PAP = ['#a08c68', '#cdb98e', '#e8dab4', '#f8f0d6', '#fffcee']
WOL = ['#77767a', '#9b9a9a', '#bdbab4', '#dcd8cc', '#f4f0e2']                                   # gray blankets
GLD = ['#7a4e14', '#b87c20', '#e2ac38', '#f6d468', '#fff2b0']
ENB = ['#1d3350', '#2f5580', '#4a7cab', '#7fabcc', '#c8e0ea']                                   # blue enamel
ORA = ['#7c2c10', '#c24e18', '#e87630', '#f8a468', '#fdd4a8']
WP, DP, DOOR, WIN = 15, 8, 7.5, (7.7,)


def bx(c, x0, y0, x1, y1, Q, f=2):
    """a flat face with an outline: a light edge above and on the left, a dark one below and on the right"""
    c.r(x0, y0, x1, y1, OUT); c.r(x0 + 1, y0 + 1, x1 - 1, y1 - 1, Q[f]); c.r(x1 - 1, y0 + 1, x1 - 1, y1 - 1, Q[f - 1]); c.r(x0 + 1, y1 - 1, x1 - 1, y1 - 1, Q[f - 1]); c.r(x0 + 1, y0 + 1, x0 + 1, y1 - 2, Q[f + 1]); c.r(x0 + 1, y0 + 1, x1 - 2, y0 + 1, Q[f + 1])


LET = {'F': ('bbb', 'b..', 'bb.', 'b..', 'b..'), 'O': ('bbb', 'b.b', 'b.b', 'b.b', 'bbb'), 'R': ('bb.', 'b.b', 'bb.', 'b.b', 'b.b'), 'M': ('b...b', 'bb.bb', 'b.b.b', 'b...b', 'b...b'), 'S': ('bbb', 'b..', 'bbb', '..b', 'bbb')}


def word(c, cx, y, s, ink):
    """stencilled letters, 5 px tall, their middle at cx"""
    x = cx - (sum(len(LET[q][0]) + 1 for q in s) - 1) // 2
    for q in s:
        stamp(c, x, y, LET[q], {'b': ink}); x += len(LET[q][0]) + 1


def star(c, x, y, Q=GLD):
    """five points of brass, 9 across"""
    stamp(c, x - 5, y - 5, ('.....O.....', '....OaO....', '....OaO....', 'OOOOOabOOOO', 'OaaaaabbbcO', '.OOaaabbOO.', '..OaabbcO..', '..OabObcO..', '.OabO.ObcO.', '.OaO...ObO.', '..O.....O..'), {'O': OUT, 'a': Q[4], 'b': Q[3], 'c': Q[2]})


# ---------------------------------------------------------------- along the back
def stair():
    """up to the boy's room: eight steps, a worn red runner under brass rods, a newel somebody has slid down to. On the second step a bag that has been packed for two years. Canvas 80 x 144, foot (40, 136)"""
    w, h, F = 80, 144, 136
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(4, 4, 70, 60, OUT); c.r(5, 5, 69, 59, OAK[2]); c.r(5, 5, 69, 5, OAK[4]); c.r(5, 5, 6, 59, OAK[3]); c.r(9, 9, 66, 60, OUT); c.r(10, 10, 65, 60, '#2c2226'); c.r(10, 10, 65, 16, '#1e171b')                        # the way up, dark
    c.r(24, 10, 52, 32, '#3a2c2c'); c.r(26, 10, 50, 30, OUT); c.r(27, 10, 49, 29, WLN[1]); c.r(27, 10, 28, 29, WLN[2]); c.r(31, 10, 45, 26, WLN[0]); c.r(32, 10, 45, 26, WLN[1]); c.px(47, 22, BRS[3]); c.px(47, 23, BRS[1])                                  # his door at the top
    c.r(30, 27, 46, 29, WLN[2])
    for i in range(8):                                                                                           # the steps, from the top one down to you
        y = 32 + i * 13; a, b = 11 - i, 63 + i // 2; q = (.55, .55, .68, .68, .82, .82, 1., 1.)[i]; S = lambda k: M('#1c1416', k, q)
        c.r(a - 1, y - 1, b + 1, y + 13, OUT); c.r(a, y, b, y + 4, S(OAK[4])); c.r(a, y, b, y, S(OAK[5])); c.r(a, y + 4, b, y + 4, S(OAK[2])); c.r(a, y + 5, b, y + 12, S(OAK[2])); c.r(a, y + 5, b, y + 6, S(OAK[1])); c.r(b - 2, y + 5, b, y + 12, S(OAK[1]))
        m = 14 - i // 2; u, v = a + m, b - m; c.r(u - 1, y, v + 1, y + 12, S(RED[0])); c.r(u, y, v, y + 4, S(RED[3] if i % 3 else M(RED[3], RED[2], .4))); c.r(u, y + 5, v, y + 12, S(RED[1])); c.r(u, y + 7, v, y + 12, S(RED[2]))
        for x in (u + 2, v - 2):
            c.r(x, y, x, y + 12, S(GLD[2]))
        c.r((u + v) // 2 - 6, y + 1, (u + v) // 2 + 6, y + 2, S(M(RED[4], PAP[2], .35))); c.r(u - 3, y + 5, v + 3, y + 5, S(BRS[3])); c.r(u - 3, y + 6, v + 3, y + 6, S(BRS[1]))
    for i in range(8):                                                                                           # the banister on the right
        y = 26 + i * 13; c.r(66, y, 69, y + 18, OUT); c.r(67, y, 68, y + 17, OAK[3]); c.r(67, y, 67, y + 17, OAK[5]); c.r(66, y + 6, 69, y + 9, OUT); c.r(66, y + 7, 68, y + 8, OAK[4])
    for y in range(20, F - 34):
        x = 67; c.r(x - 1, y, x + 5, y, OUT); c.r(x, y, x + 4, y, OAK[3]); c.px(x, y, OAK[5]); c.px(x + 1, y, OAK[4]); c.px(x + 4, y, OAK[1])
    c.r(66, 19, 72, 19, OUT)
    bx(c, 65, F - 40, 74, F, OAK, 3); c.r(67, F - 34, 72, F - 8, OAK[2]); c.r(68, F - 33, 72, F - 8, OAK[4]); c.r(63, F - 44, 76, F - 39, OUT); c.r(64, F - 43, 75, F - 40, OAK[3]); c.r(64, F - 43, 75, F - 43, OAK[5]); disc(c, 69.5, F - 50, 5, 5, OAK[3]); c.on(ell(w, h, 68, F - 52, 2.4, 2), OAK[5]); c.r(66, F - 46, 73, F - 46, OAK[1])     # the newel
    k = poly(w, h, [(12, F - 20), (15, F - 31), (20, F - 34), (39, F - 34), (44, F - 30), (46, F - 20), (45, F - 14), (13, F - 14)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, KHA[2]); c.on(j & (ys < F - 29), KHA[3]); c.on(j & (ys < F - 32), KHA[4]); c.on(j & ((ys > F - 18) | (xs > 42)), KHA[1])                 # the bag, on the second step
    c.r(16, F - 27, 42, F - 27, KHA[1]); c.r(26, F - 28, 29, F - 25, OUT); c.r(27, F - 27, 28, F - 26, BRS[3])
    for x in (20, 36):
        c.r(x - 1, F - 33, x + 2, F - 14, OUT); c.r(x, F - 33, x + 1, F - 15, WLN[3]); c.r(x, F - 33, x, F - 15, WLN[4]); c.r(x - 1, F - 21, x + 2, F - 19, BRS[2])
    for t in range(17):                                                                                          # its handle
        x, y = 20 + t, F - 34 - int(round(5.5 * np.sin(np.pi * t / 16.))); c.r(x, y - 1, x, y + 1, OUT)
    for t in range(1, 16):
        x, y = 20 + t, F - 34 - int(round(5.5 * np.sin(np.pi * t / 16.))); c.px(x, y, WLN[4])
    P(c, [(30, F - 24), (35, F - 24), (36, F - 17), (30, F - 17)], PAP[3]); c.r(32, F - 21, 34, F - 21, NAV[1]); c.r(32, F - 19, 33, F - 19, NAV[1])                                       # a label with nothing much on it
    return c


def radio():
    """the county's own set, on its iron-legged stand: two dials that glow, a speaker behind cloth, a microphone on a coiled wire. It hasn't picked up another town since he was twenty. Canvas 72 x 76, foot (36, 68)"""
    w, h, F = 72, 76, 68
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (9, 58):                                                                                            # the stand: angle iron, a shelf with the battery on it
        c.r(x, 44, x + 4, F, OUT); c.r(x + 1, 45, x + 3, F - 1, IRN[3]); c.r(x + 1, 45, x + 1, F - 1, IRN[4])
    c.r(12, F - 12, 59, F - 7, OUT); c.r(13, F - 11, 58, F - 8, WLN[3]); c.r(13, F - 11, 58, F - 11, WLN[5]); bx(c, 20, F - 25, 41, F - 11, IRN, 2); c.r(21, F - 24, 40, F - 23, IRN[4])
    for x, q in ((24, RED), (36, IRN)):
        c.r(x, F - 28, x + 2, F - 24, OUT); c.r(x + 1, F - 27, x + 1, F - 25, q[3])
    c.r(24, F - 18, 37, F - 15, GLD[2]); c.r(24, F - 18, 37, F - 18, GLD[3]); bx(c, 45, F - 19, 56, F - 11, RED, 2); c.r(47, F - 16, 54, F - 15, PAP[3])
    c.r(3, 40, 67, 48, OUT); c.r(4, 41, 66, 45, OAK[4]); c.r(4, 41, 66, 41, OAK[5]); c.r(4, 45, 66, 47, OAK[2]); grain(c, rect(w, h, 6, 42, 64, 44), OAK[3], 9, 3)                          # its top
    P(c, [(8, 8), (12, 4), (52, 4), (54, 8), (54, 42), (8, 42)], STL[2]); c.r(10, 7, 52, 8, STL[4]); c.r(9, 9, 9, 41, STL[3]); c.r(52, 9, 53, 41, STL[1]); c.r(9, 40, 53, 41, STL[1]); c.r(8, 9, 54, 9, STL[1])
    c.r(12, 12, 31, 30, OUT); c.r(13, 13, 30, 29, '#6e5636'); c.on(rect(w, h, 13, 13, 30, 29) & ((xs + ys) % 2 == 0), '#8d7248'); c.r(13, 13, 30, 14, '#54402a')                                      # the speaker, behind cloth
    for x in (18, 24):
        c.r(x, 13, x + 1, 29, STL[1]); c.r(x, 13, x, 29, STL[3])
    for x in (39, 48):                                                                                           # two dials, lit
        disc(c, x, 17, 4.6, 4.6, '#f4c060'); c.on(ell(w, h, x - .5, 16.5, 3, 3), '#ffe9a0'); c.r(x, 14, x, 17, OUT); c.px(x + 1, 18, OUT)
    c.r(35, 25, 52, 29, OUT); c.r(36, 26, 51, 28, '#e09838'); c.r(36, 26, 51, 26, '#ffd880'); c.r(44, 25, 44, 29, RED[2])
    for i, x in enumerate((14, 21, 28)):
        disc(c, x, 36, 2, 2, IRN[2]); c.px(x - 1, 35, IRN[5]); c.px(x, 34 + i % 2, PAP[3])
    disc(c, 39, 36, 3, 3, IRN[2]); c.r(39, 33, 39, 35, PAP[3]); c.r(46, 34, 51, 37, OUT); c.r(47, 35, 48, 36, RED[3]); c.r(49, 35, 50, 36, IRN[2])
    c.r(57, 40, 66, 43, OUT); c.r(58, 41, 65, 42, IRN[2]); c.r(58, 41, 65, 41, IRN[4])
    c.r(60, 27, 63, 41, OUT); c.r(61, 28, 62, 40, IRN[4]); disc(c, 61, 22, 4, 5, IRN[3]); c.on(ell(w, h, 60, 21, 2, 3), IRN[5]); c.r(58, 22, 65, 22, IRN[1]); c.r(58, 25, 64, 25, IRN[1])               # the microphone
    return c


def files():
    """two cabinets. His father's, of walnut, whose second drawer won't shut any more, with a shoebox of slips on it; and one of county steel for everything since. Canvas 80 x 112, foot (40, 104)"""
    w, h, F = 80, 112, 104
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(3, 24, 40, F, OUT); c.r(4, 25, 39, 33, WLN[4]); c.r(4, 25, 39, 25, WLN[5]); c.r(4, 33, 39, F - 1, WLN[2]); c.r(4, 33, 4, F - 1, WLN[4]); c.r(38, 33, 39, F - 1, WLN[1]); c.r(4, 33, 39, 33, WLN[1]); c.r(3, F - 5, 40, F, OUT); c.r(4, F - 4, 39, F - 1, WLN[1])
    for i, y in enumerate((36, 53, 70, 84)):
        n = (15, 15, 12, 14)[i]
        if i == 1:
            continue
        bx(c, 6, y, 37, y + n, WLN, 3); c.r(8, y + n - 2, 35, y + n - 2, WLN[2]); c.r(16, y + 3, 27, y + 7, OUT); c.r(17, y + 4, 26, y + 6, PAP[3]); c.r(19, y + 5, 24, y + 5, WLN[1]); c.r(18, y + 9, 25, y + 11, OUT); c.r(19, y + 9, 24, y + 10, BRS[2]); c.r(19, y + 9, 24, y + 9, BRS[3])
    c.r(5, 52, 38, 58, OUT); c.r(6, 53, 37, 57, '#2a1712')                                                         # the one that's open: files in it, askew
    for i, (x, t, q) in enumerate(((7, 47, PAP), (11, 49, KHA), (15, 45, PAP), (19, 48, RED), (22, 46, PAP), (26, 49, NAV), (29, 45, KHA), (33, 48, PAP))):
        c.r(x - 1, t - 1, x + 4, 57, OUT); c.r(x, t, x + 3, 57, q[2]); c.r(x, t, x + 3, t, q[3]); c.r(x + 3, t + 1, x + 3, 57, q[1])
    c.r(4, 57, 39, 70, OUT); c.r(5, 58, 38, 69, WLN[3]); c.r(5, 58, 38, 59, WLN[5]); c.r(5, 60, 5, 69, WLN[4]); c.r(38, 60, 38, 69, WLN[2]); c.r(5, 69, 38, 69, WLN[2]); c.r(16, 61, 27, 65, OUT); c.r(17, 62, 26, 64, PAP[3]); c.r(19, 63, 24, 63, WLN[1]); c.r(18, 66, 25, 68, OUT); c.r(19, 66, 24, 67, BRS[2]); c.r(19, 66, 24, 66, BRS[3]); c.r(5, 71, 38, 72, WLN[0])
    k = poly(w, h, [(8, 12), (36, 12), (36, 28), (8, 28)]); c.on(k, OUT); c.r(9, 13, 35, 17, '#4a3626'); c.r(9, 18, 35, 27, ORA[2]); c.r(9, 18, 9, 27, ORA[3]); c.r(35, 18, 35, 27, ORA[1]); c.r(9, 18, 35, 18, ORA[4]); c.r(9, 27, 35, 27, ORA[1]); c.r(14, 21, 30, 25, OUT); c.r(15, 22, 29, 24, PAP[3]); c.r(17, 23, 26, 23, ORA[0])    # the shoebox
    for i, x in enumerate((10, 14, 18, 22, 26, 30)):                                                              # its slips, tied in years
        t = (9, 11, 8, 10, 7, 11)[i]; c.r(x, t - 1, x + 4, 17, OUT); c.r(x + 1, t, x + 3, 17, PAP[3 if i % 2 else 4]); c.r(x + 3, t, x + 3, 17, PAP[1]); c.r(x + 1, 14, x + 3, 14, RED[2])
    c.r(43, 36, 76, F, OUT); c.r(44, 37, 75, 44, STL[3]); c.r(44, 37, 75, 37, STL[4]); c.r(44, 44, 75, F - 1, STL[2]); c.r(44, 45, 44, F - 1, STL[3]); c.r(74, 45, 75, F - 1, STL[1]); c.r(44, 44, 75, 44, STL[0]); c.r(44, F - 4, 75, F - 1, STL[0])                             # steel
    for i, y in enumerate((47, 65, 83)):
        c.r(46, y, 73, y + 16, STL[0]); c.r(47, y + 1, 72, y + 15, STL[2]); c.r(47, y + 1, 72, y + 1, STL[4]); c.r(47, y + 1, 47, y + 15, STL[3]); c.r(54, y + 4, 65, y + 8, OUT); c.r(55, y + 5, 64, y + 7, PAP[3]); c.r(57, y + 6, 62, y + 6, STL[0]); c.r(55, y + 11, 64, y + 13, OUT); c.r(55, y + 11, 63, y + 12, IRN[5]); c.r(56, y + 12, 63, y + 12, IRN[4]); c.px(69, y + 4, BRS[3])
    for (x, y) in ((51, 77), (68, 95), (50, 97)):                                                                # a dent, two scratches
        c.r(x, y, x + 3, y, STL[1]); c.r(x + 1, y + 1, x + 4, y + 1, STL[4])
    for i, (x, q) in enumerate(((47, KHA), (49, NAV), (46, PAP), (48, KHA), (47, RED))):                              # what hasn't been filed
        y = 37 - i * 4; c.r(x, y - 4, x + 22, y, OUT); c.r(x + 1, y - 3, x + 21, y - 1, q[2]); c.r(x + 1, y - 3, x + 21, y - 3, q[3]); c.r(x + 20, y - 2, x + 21, y - 1, PAP[4]); c.r(x + 6 + i, y - 2, x + 10 + i, y - 1, PAP[3])
    return c


def bench():
    """where you wait to be seen to. Nobody has had to: an oak settle, the varnish whole but for one place, his own; last week's paper on it. Canvas 68 x 60, foot (34, 52)"""
    w, h, F = 68, 60, 52
    c = Cv(w, h); ys, xs = grid(w, h)
    for y in (8, 15, 22):                                                                                        # the back: three laths, daylight between them
        c.r(8, y, 59, y + 5, OUT); c.r(9, y + 1, 58, y + 4, OAK[3]); c.r(9, y + 1, 58, y + 1, OAK[5]); c.r(9, y + 4, 58, y + 4, OAK[2]); grain(c, rect(w, h, 11, y + 2, 56, y + 3), OAK[4], 3, y)
    c.r(8, 29, 59, 42, OUT)
    for i, y in enumerate((30, 34, 38)):                                                                         # the seat, three more
        c.r(9, y, 58, y + 3, OAK[4]); c.r(9, y, 58, y, OAK[5]); c.r(9, y + 3, 58, y + 3, OAK[2]); grain(c, rect(w, h, 11, y + 1, 56, y + 2), OAK[3], 4, 4 + i)
    c.on(ell(w, h, 20, 35, 8, 4) & (ys % 4 != 1), M(OAK[4], '#ffffff', .22)); c.r(9, 41, 58, 45, OUT); c.r(9, 42, 58, 44, OAK[2]); c.r(9, 42, 58, 42, OAK[3])
    for x, b in ((3, 8), (58, 55)):                                                                              # the ends: a tall post behind, a short one in front, an arm from the one to the other
        c.r(b, 5, b + 4, F - 8, OUT); c.r(b + 1, 6, b + 3, F - 9, OAK[3]); c.r(b + 1, 6, b + 1, F - 9, OAK[5]); c.r(b + 3, 24, b + 3, F - 9, OAK[1]); c.r(b + 1, 44, b + 3, F - 9, OAK[1])
        k = poly(w, h, [(b, 20), (b + 4, 20), (x + 6, 29), (x + 6, 33), (x, 33), (x, 29)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys < 24), OAK[5]); c.on(j & (ys > 30), OAK[2])
        c.r(x + 1, 33, x + 5, F, OUT); c.r(x + 2, 33, x + 4, F - 1, OAK[3]); c.r(x + 2, 33, x + 2, F - 1, OAK[5]); c.r(x + 4, 33, x + 4, F - 1, OAK[2])
    P(c, [(33, 31), (52, 30), (55, 38), (36, 39)], PAP[3]); c.r(36, 32, 50, 32, IRN[2]); c.r(37, 34, 43, 34, PAP[0]); c.r(38, 36, 44, 36, PAP[0]); c.r(46, 34, 51, 37, IRN[4]); c.r(37, 38, 54, 38, PAP[1])                               # the paper
    return c


def rng_(lit=False):
    """the kitchen: one iron range with nickel on it, a blue coffee pot that never gets cold, and in the warm oven a plate with another plate over it, as there has been every night since he was
    twenty-two. Canvas 68 x 142, foot (32, 134)"""
    w, h, F = 68, 142, 134
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(25, 10, 37, 60, OUT); c.r(26, 10, 36, 60, IRN[2]); c.r(27, 10, 28, 60, IRN[4]); c.r(34, 10, 36, 60, IRN[1])                                                                                     # the pipe
    for y in (16, 40):
        c.r(24, y, 38, y + 3, OUT); c.r(25, y + 1, 37, y + 2, IRN[3]); c.r(26, y + 1, 29, y + 1, IRN[5])
    P(c, [(6, 52), (12, 47), (51, 47), (57, 52), (57, 60), (6, 60)], IRN[2]); c.r(12, 49, 50, 49, IRN[4]); c.r(7, 58, 56, 59, IRN[5]); c.r(7, 59, 56, 59, IRN[3])                              # the warming shelf over it
    c.r(10, 60, 53, 74, OUT); c.r(11, 61, 52, 74, IRN[1]); c.r(12, 61, 12, 74, IRN[2])
    c.r(4, 74, 59, 85, OUT); c.r(5, 75, 58, 81, IRN[2]); c.r(5, 75, 58, 75, IRN[4]); c.r(5, 82, 58, 84, IRN[5]); c.r(5, 84, 58, 84, IRN[3])                                                     # the top, a nickel edge
    for x in (18, 44):
        c.on(ell(w, h, x, 78, 8, 2.6), IRN[1]); c.on(ell(w, h, x, 78, 6, 1.6), '#7c2c1c' if lit else IRN[2])
    k = poly(w, h, [(11, 77), (13, 62), (24, 62), (26, 77)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ENB[2]); c.on(j & (xs < 15), ENB[3]); c.on(j & (xs > 21), ENB[1]); c.r(13, 58, 24, 62, OUT); c.r(14, 59, 23, 61, ENB[2]); c.r(14, 59, 19, 59, ENB[4]); c.r(17, 55, 20, 58, OUT); c.r(18, 56, 19, 57, IRN[4])         # the pot
    for (x, y) in ((16, 66), (20, 70), (17, 73), (22, 65)):
        c.px(x, y, ENB[4])
    P(c, [(8, 63), (13, 67), (13, 72), (6, 64)], ENB[2]); bar(c, (26, 64), (29, 66), 1, ENB[2]); bar(c, (29, 66), (28, 73), 1, ENB[1]); c.r(26, 74, 27, 75, OUT)
    disc(c, 44, 73, 8, 4, IRN[3]); c.on(ell(w, h, 44, 72, 6.4, 2.6), IRN[1]); c.on(ell(w, h, 43, 71.6, 4, 1.4), '#e8c860'); c.on(ell(w, h, 42, 71.4, 1.6, 1), '#fdf6e0'); bar(c, (52, 73), (60, 71), 2, WLN[3], WLN[5])                                              # one egg, for one
    c.r(6, 85, 57, F - 5, OUT); c.r(7, 86, 56, F - 6, IRN[2]); c.r(7, 86, 7, F - 6, IRN[4]); c.r(55, 86, 56, F - 6, IRN[1])
    c.r(10, 89, 24, 104, OUT); c.r(11, 90, 23, 103, IRN[3]); c.r(11, 90, 23, 90, IRN[5]); c.r(13, 93, 21, 100, OUT)                                                                        # the fire's door, with bars
    c.on(rect(w, h, 14, 94, 20, 99), '#f8922e' if lit else '#3a2420'); lit and c.on(rect(w, h, 14, 97, 20, 99), '#ffd66c')
    for x in (15, 17, 19):
        c.r(x, 94, x, 99, IRN[1])
    c.r(10, 107, 24, 118, OUT); c.r(11, 108, 23, 117, IRN[3]); c.r(11, 108, 23, 108, IRN[4]); c.r(14, 112, 20, 113, BRS[3]); c.r(14, 113, 20, 113, BRS[1])
    c.r(27, 88, 53, 119, OUT); c.r(28, 89, 52, 118, '#1b1518'); c.r(28, 104, 52, 104, IRN[3]); c.r(28, 105, 52, 105, IRN[1]); lit and c.r(28, 89, 52, 90, '#5a2418')                              # the oven, open: the plate
    c.on(ell(w, h, 40, 101, 10.5, 2.8), OUT); c.on(ell(w, h, 40, 101, 9.4, 1.8), PAP[2]); c.on(ell(w, h, 40, 97.4, 7.6, 4.2) & (ys < 101), OUT); c.on(ell(w, h, 40, 97.4, 6.5, 3.2) & (ys < 100), PAP[3]); c.on(ell(w, h, 38, 96, 3, 1.4), PAP[4]); c.r(36, 93, 43, 94, OUT); c.r(37, 93, 42, 93, PAP[2]); c.r(47, 99, 48, 100, PAP[1])
    c.r(25, 116, 55, 124, OUT); c.r(26, 117, 54, 122, IRN[3]); c.r(26, 117, 54, 117, IRN[5]); c.r(26, 122, 54, 123, IRN[1]); c.r(35, 119, 45, 120, IRN[5]); c.r(35, 120, 45, 120, IRN[2])            # its door, let down
    for x in (8, 50):                                                                                            # feet
        P(c, [(x, F - 6), (x + 6, F - 6), (x + 5, F), (x - 1, F)], IRN[3]); c.r(x + 1, F - 5, x + 2, F - 2, IRN[5])
    c.r(4, 88, 5, 98, OUT); c.r(55, 88, 62, 91, OUT); c.r(56, 89, 61, 90, IRN[5]); c.r(58, 91, 63, 108, OUT); c.r(59, 90, 62, 107, PAP[3]); c.r(59, 90, 59, 107, PAP[4]); c.r(59, 101, 62, 102, RED[2]); c.r(59, 105, 62, 105, RED[2])                      # a towel on the rail
    return c


def cot():
    """the cell's own bed. The blanket is tucked in as tight as a drum: he was taught to by his father. His book, his slippers. Canvas 100 x 62, foot (50, 54)"""
    w, h, F = 100, 62, 54
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (4, 89):                                                                                            # two ends of gas pipe
        t = 8 if x == 4 else 17
        c.r(x, t, x + 6, F, OUT); c.r(x + 1, t + 1, x + 5, F, IRN[3]); c.r(x + 1, t + 1, x + 2, F - 1, IRN[4]); c.r(x + 5, t + 2, x + 5, F - 1, IRN[2]); c.r(x + 1, t + 1, x + 4, t + 1, IRN[5]); c.r(x, F - 3, x + 6, F, OUT); c.r(x + 1, F - 2, x + 5, F - 1, IRN[1])
    c.r(9, 20, 90, 45, OUT); c.r(10, 21, 89, 35, WOL[3]); c.r(10, 21, 89, 21, WOL[4]); c.r(10, 36, 89, 44, WOL[1]); c.r(10, 36, 89, 36, WOL[2]); c.r(10, 44, 89, 44, WOL[0])                            # a gray blanket: its top, and its side, tucked
    for y, q in ((24, RED[3]), (26, RED[3]), (39, RED[1]), (41, RED[1])):
        c.r(42, y, 89, y, q)
    for (x, L) in ((50, 12), (68, 9), (56, 10), (78, 8)):
        c.r(x, 30 + x % 3, x + L, 30 + x % 3, WOL[2]); c.r(x + 1, 31 + x % 3, x + L - 2, 31 + x % 3, WOL[4])
    for x in (50, 64, 78):
        c.r(x, 37, x, 43, WOL[0]); c.r(x + 1, 38, x + 1, 43, WOL[2])
    c.r(10, 21, 34, 35, PAP[2]); c.r(10, 36, 34, 44, PAP[1]); c.r(34, 20, 42, 45, OUT); c.r(35, 21, 41, 35, PAP[4]); c.r(35, 36, 41, 44, PAP[2]); c.r(41, 23, 41, 44, PAP[1])                            # the sheet, turned down
    k = poly(w, h, [(11, 21), (14, 17), (29, 17), (33, 21), (34, 28), (31, 32), (13, 32), (10, 28)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PAP[3]); c.on(j & (ys < 21), PAP[4]); c.on(j & (ys > 28), PAP[1]); c.on(j & (ys == 28), PAP[2]); c.on(ell(w, h, 21.5, 24, 6.6, 2.4), PAP[2]); c.r(17, 23, 23, 23, PAP[1]); c.px(12, 27, PAP[1]); c.px(31, 27, PAP[1])            # one pillow, lying flat, one head
    c.r(8, 45, 91, 49, OUT); c.r(9, 46, 90, 48, IRN[3]); c.r(9, 46, 90, 46, IRN[5])
    P(c, [(62, 23), (77, 21), (80, 29), (65, 31)], NAV[1]); P(c, [(63, 22), (70, 21), (72, 28), (66, 29)], PAP[3]); c.r(66, 24, 68, 24, PAP[0]); c.r(67, 26, 69, 26, PAP[0]); c.r(73, 23, 75, 24, GLD[2])            # a book, face down
    for x in (58, 71):                                                                                           # slippers: a sole, a toe, and the hole your foot goes in
        k = ell(w, h, x + 5, F - 3, 6, 4.4); c.on(k, OUT); j = k & ~edge(k); c.on(j, KHA[3]); c.on(j & (ys < F - 5), KHA[2]); c.on(j & (ys > F - 2), KHA[1]); c.on(ell(w, h, x + 5, F - 5, 3.6, 1.9), OUT); c.on(ell(w, h, x + 5, F - 5, 2.6, 1), RED[1]); c.r(x + 3, F - 2, x + 6, F - 2, KHA[4])
    return c


def bars():
    """the lock-up's front: flat iron, riveted, in this town since before the church had a roof, let into the ceiling and the floor. The door hangs from two wheels and has been slid back for good; the key hangs in the lock by a bit of red thread. Canvas 134 x 172, foot (67, 164)"""
    w, h, F = 134, 172, 164
    c = Cv(w, h); ys, xs = grid(w, h); t = F - 92
    c.r(3, 5, 9, F, OUT); c.r(4, 6, 8, F - 1, IRN[2]); c.r(4, 6, 5, F - 1, IRN[4]); c.r(8, 6, 8, F - 1, IRN[1])                                                                                  # the side of it, seen along
    for y in range(14, F - 4, 15):
        c.px(6, y, IRN[5]); c.px(7, y + 1, IRN[0])
    def up(x, a, b, q=0):
        c.r(x - 1, a, x + 2, b, OUT); c.r(x, a, x + 1, b, IRN[3 - q]); c.r(x, a, x, b, IRN[5 - q])
    c.r(9, F - 4, 52, F, OUT); c.r(9, F - 3, 52, F - 1, IRN[3]); c.r(9, F - 3, 52, F - 3, IRN[5]); c.r(9, F - 2, 52, F - 2, IRN[0])                                                                 # the sill, with the groove the door ran in
    c.r(1, 1, 14, 7, OUT); c.r(2, 2, 13, 6, IRN[3]); c.r(2, 2, 13, 2, IRN[5]); c.px(3, 4, IRN[5]); c.px(11, 4, IRN[5]); c.r(1, F - 5, 14, F + 1, OUT); c.r(2, F - 4, 13, F, IRN[3]); c.r(2, F - 4, 13, F - 4, IRN[5]); c.px(3, F - 2, IRN[5]); c.px(11, F - 2, IRN[5])            # a plate at its head, a plate at its foot
    for y in (t + 13, F - 15):                                                                                   # the door, slid behind: its two rails, its edge with the pull on it
        c.r(56, y, 125, y + 3, OUT); c.r(56, y + 1, 125, y + 2, IRN[1])
    c.r(56, t + 6, 60, F - 6, OUT); c.r(57, t + 6, 59, F - 6, IRN[1]); c.r(57, t + 6, 57, F - 6, IRN[2]); c.r(57, t + 50, 62, t + 60, OUT); c.r(58, t + 51, 61, t + 59, IRN[3]); c.r(58, t + 51, 58, t + 59, IRN[4]); c.r(60, t + 53, 60, t + 57, OUT)
    for x in range(67, 120, 14):
        up(x, t + 4, F - 4)
    for x in (50, 124):                                                                                          # posts
        c.r(x - 1, t, x + 5, F, OUT); c.r(x, t + 1, x + 4, F - 1, IRN[3]); c.r(x, t + 1, x + 1, F - 1, IRN[5]); c.r(x + 4, t + 1, x + 4, F - 1, IRN[1])
    y = t + 62
    c.r(50, y, 128, y + 6, OUT); c.r(51, y + 1, 127, y + 5, IRN[3]); c.r(51, y + 1, 127, y + 1, IRN[5]); c.r(51, y + 5, 127, y + 5, IRN[1])
    for x in range(67, 120, 14):
        c.r(x, y + 2, x + 1, y + 3, IRN[5]); c.px(x + 1, y + 4, IRN[0])
    c.r(3, t - 1, 130, t + 7, OUT); c.r(4, t, 129, t + 6, IRN[3]); c.r(4, t, 129, t + 1, IRN[5]); c.r(4, t + 5, 129, t + 6, IRN[1]); c.r(10, t + 3, 128, t + 3, IRN[2])                               # the rail on top
    for x in range(12, 128, 16):
        c.px(x, t + 3, IRN[5])
    for x in (62, 114):                                                                                          # the wheels it hangs from
        c.r(x - 2, t + 4, x + 3, t + 15, OUT); c.r(x - 1, t + 5, x + 2, t + 14, IRN[3]); c.r(x - 1, t + 5, x - 1, t + 14, IRN[5]); disc(c, x + .5, t + 2.5, 4, 4, IRN[4]); c.on(ell(w, h, x, t + 2, 2, 2), IRN[5]); c.px(x, t + 2, OUT); c.px(x + 1, t + 12, IRN[5])
    c.r(12, t + 7, 14, t + 12, OUT); c.r(13, t + 7, 13, t + 11, IRN[4])                                              # the stop it would run to
    c.r(50, F - 6, 130, F, OUT); c.r(51, F - 5, 129, F - 1, IRN[3]); c.r(51, F - 5, 129, F - 5, IRN[5]); c.r(51, F - 1, 129, F - 1, IRN[1])
    c.r(47, t + 50, 58, t + 69, OUT); c.r(48, t + 51, 57, t + 68, IRN[2]); c.r(48, t + 51, 57, t + 52, IRN[4]); c.r(48, t + 51, 48, t + 68, IRN[4])                                                       # the lock, its key
    disc(c, 53, t + 58, 2, 2, BRS[2]); c.r(52, t + 57, 53, t + 58, BRS[3]); c.r(50, t + 60, 50, t + 67, RED[3]); disc(c, 50, t + 70, 2, 2, BRS[3]); c.px(50, t + 70, OUT); c.r(49, t + 73, 52, t + 81, OUT); c.r(50, t + 72, 50, t + 80, BRS[3]); c.r(51, t + 76, 51, t + 77, BRS[3]); c.r(51, t + 79, 51, t + 80, BRS[2])
    return c


# ---------------------------------------------------------------- the floor
def desk(full=True):
    """the sheriff's desk. Buried until chapter four, when it turns out to be oak. One deep drawer, bottom right, with a lock of its own. Canvas 124 x 96, foot (62, 88)"""
    w, h, F = 124, 96, 88
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(40, 50, 84, F - 4, OUT); c.r(41, 51, 83, F - 5, '#2a1912'); c.r(41, F - 14, 83, F - 5, '#3a2418'); c.r(41, 51, 83, 61, '#1c100c')                                                                        # where his knees go
    for (a, b) in ((7, 41), (83, 117)):                                                                          # the two sides, with their drawers
        c.r(a, 52, b, F - 3, OUT); c.r(a + 1, 53, b - 1, F - 4, OAK[2]); c.r(a + 1, 53, a + 2, F - 4, OAK[4]); c.r(b - 2, 53, b - 1, F - 4, OAK[1]); c.r(a + 1, 53, b - 1, 55, OAK[1]); c.r(a - 2, F - 7, b + 2, F, OUT); c.r(a - 1, F - 6, b + 1, F - 1, OAK[2]); c.r(a - 1, F - 6, b + 1, F - 6, OAK[4]); c.r(a - 1, F - 1, b + 1, F - 1, OAK[1])
    def draw(x0, y0, x1, y1, two=0):
        bx(c, x0, y0, x1, y1, OAK, 3); c.r(x0 + 2, y0 + 2, x1 - 2, y1 - 2, M(OAK[3], OAK[2], .35)); c.r(x0 + 2, y1 - 2, x1 - 2, y1 - 2, OAK[4]); m = (x0 + x1) // 2; q = (y0 + y1) // 2 - 1
        c.r(m - 5, q - 1, m + 5, q + 3, OUT); c.r(m - 4, q, m + 4, q + 1, BRS[2]); c.r(m - 4, q, m + 4, q, BRS[3]); c.r(m - 3, q + 2, m + 3, q + 2, OAK[1])
    draw(11, 56, 37, 65); draw(11, 67, 37, 75); c.r(11, 77, 37, F - 8, OAK[1]); draw(87, 56, 113, 64); draw(87, 66, 113, F - 8); c.r(98, 76, 102, 79, OUT); c.r(99, 76, 101, 78, BRS[3]); c.px(100, 77, OUT)            # and the deep one, its keyhole
    c.r(2, 24, 121, 53, OUT); c.r(3, 25, 120, 46, OAK[3]); c.r(3, 25, 120, 25, OAK[5]); c.r(3, 25, 4, 46, OAK[4]); c.r(119, 26, 120, 46, OAK[2]); grain(c, rect(w, h, 6, 27, 117, 45), OAK[4], 26, 5, (6, 18)); grain(c, rect(w, h, 6, 27, 117, 45), OAK[2], 14, 6, (5, 14)); c.r(3, 47, 120, 51, OAK[2]); c.r(3, 47, 120, 47, OAK[5]); c.r(3, 51, 120, 51, OAK[1])      # the top, a thick edge
    P(c, [(41, 29), (84, 29), (86, 45), (39, 45)], GRN[1]); c.r(42, 30, 83, 30, GRN[2])                                                                                                     # a blotter
    for (x, y) in ((41, 30), (83, 30), (40, 43), (84, 43)):
        c.r(x - 1, y - 1, x + 2, y + 2, WLN[2])
    def tel(x, y):                                                                                              # a black telephone
        P(c, [(x, y), (x + 3, y - 9), (x + 14, y - 9), (x + 17, y)], IRN[1]); c.r(x + 4, y - 8, x + 13, y - 8, IRN[3]); disc(c, x + 8.5, y - 4, 3.2, 2.6, PAP[2]); c.r(x + 8, y - 5, x + 9, y - 4, IRN[1]); c.r(x - 2, y - 14, x + 19, y - 10, OUT); c.r(x - 1, y - 13, x + 18, y - 12, IRN[2]); c.r(x - 1, y - 13, x + 3, y - 10, IRN[2]); c.r(x + 14, y - 13, x + 18, y - 10, IRN[2]); c.r(x, y - 13, x + 17, y - 13, IRN[4])
    def heap(x, y, n, L, seed):                                                                                 # files, one on another, never square
        rng = np.random.default_rng(seed); Q = (KHA, NAV, PAP, RED, KHA, PAP, GRN)
        for i in range(n):
            d = int(rng.integers(-3, 4)); q = Q[int(rng.integers(0, 7))]; v = y - i * 4; k = L - int(rng.integers(0, 5)); c.r(x + d, v - 4, x + d + k, v, OUT); c.r(x + d + 1, v - 3, x + d + k - 1, v - 1, q[2]); c.r(x + d + 1, v - 3, x + d + k - 1, v - 3, q[3]); z = (i * 3 + seed) % 5; z in (0, 3) and c.r(x + d + k - 3, v - 2, x + d + k - 1, v - 1, PAP[4 if z else 3]); z == 1 and c.r(x + d + 2, v - 2, x + d + 5, v - 2, PAP[3]); z == 2 and c.r(x + d + k - 6, v - 2, x + d + k - 5, v - 1, q[0]); z == 4 and c.r(x + d + k, v - 3, x + d + k + 1, v - 2, RED[2]); c.r(x + d + 1, v - 1, x + d + k - 4, v - 1, q[1])
        return y - n * 4
    if full:
        t = heap(28, 34, 5, 25, 3); heap(5, 44, 3, 24, 9); t = heap(84, 38, 7, 28, 5); heap(68, 33, 3, 20, 12)                                                                        # no oak to be seen
        P(c, [(33, 37), (52, 36), (56, 47), (36, 47)], PAP[4]); P(c, [(36, 47), (56, 47), (54, 57), (46, 58), (37, 56)], PAP[2]); c.r(37, 47, 55, 47, PAP[3]); [c.r(38, y, 50 - y % 3, y, PAP[0]) for y in (39, 42, 45)]; [c.r(39, y, 51 - y % 3, y, M(PAP[0], WLN[3], .3)) for y in (50, 53)]                                 # a sheet that hangs over the edge
        P(c, [(94, 42), (114, 40), (117, 49), (97, 51)], PAP[4]); [c.r(99, y, 111 - y % 4, y, PAP[1]) for y in (44, 47)]
        hat(c, 66, 41)
    else:
        P(c, [(47, 31), (62, 31), (62, 43), (45, 43)], PAP[3]); P(c, [(62, 31), (78, 31), (80, 43), (62, 43)], PAP[4]); c.r(61, 32, 62, 42, PAP[1])                                                 # the log, open: four pages, and it's got a beginning
        for y in (34, 36, 38, 40):
            c.r(48, y, 59 - y % 3, y, NAV[2]); y < 39 and c.r(65, y, 76 - y % 4, y, NAV[2])
        bar(c, (70, 41), (79, 35), 1, GLD[2], GLD[3]); tel(97, 42); t = heap(91, 31, 1, 24, 2)
        for x in (22, 30):                                                                                      # his father's reading glasses, folded
            disc(c, x, 40, 3.2, 2.6, '#c8dcd8'); c.px(x - 1, 39, '#ffffff')
        c.r(26, 39, 27, 39, OUT); c.r(18, 36, 18, 39, OUT); c.r(34, 36, 34, 39, OUT)
        c.r(9, 32, 16, 44, OUT); c.r(10, 33, 15, 43, WLN[3]); c.r(10, 33, 15, 33, WLN[5]); [c.r(x, 25 + x % 3, x, 34, q) for x, q in ((10, GLD[2]), (12, RED[3]), (13, GLD[3]), (15, NAV[2]))]            # every pencil in the place
    return c


def hat(c, x, y):
    """his hat, set down: a wide brim, a dent in the crown, a dark band. x, y its middle"""
    ys, xs = grid(c.w, c.h)
    c.on(ell(c.w, c.h, x, y, 17.4, 6.4), OUT); c.on(ell(c.w, c.h, x, y - .4, 16.2, 5.2), KHA[2]); c.on(ell(c.w, c.h, x - 1, y - 1.6, 14.6, 3.6), KHA[3]); c.on(ell(c.w, c.h, x + 1, y + .6, 11.4, 3.6), KHA[1])
    k = poly(c.w, c.h, [(x - 10, y + 1), (x - 9, y - 9), (x - 5, y - 13), (x - 1, y - 11), (x + 4, y - 13), (x + 9, y - 9), (x + 10, y + 1), (x + 5, y + 3), (x - 5, y + 3)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, KHA[2]); c.on(j & (xs < x - 4), KHA[3]); c.on(j & (ys < y - 9), KHA[4]); c.on(j & (xs > x + 5), KHA[1])
    c.on(j & (ys > y - 3), WLN[1]); c.on(j & (ys == y - 3), WLN[3]); c.r(x - 1, y - 10, x, y - 6, KHA[1]); c.r(x - 1, y - 1, x + 1, y, GLD[3])


def lampd(lit=False):
    """a brass lamp for the desk, its shade amber glass. Canvas 34 x 40, foot (17, 32): stands on the desk's top"""
    w, h = 34, 40
    c = Cv(w, h); ys, xs = grid(w, h)
    c.on(ell(w, h, 17, 33, 8.4, 3.6), OUT); c.on(ell(w, h, 17, 32.6, 7.2, 2.5), BRS[2]); c.on(ell(w, h, 15.4, 31.8, 4, 1.2), BRS[3]); c.r(15, 15, 18, 32, OUT); c.r(16, 15, 17, 31, BRS[2]); c.r(16, 15, 16, 31, BRS[3]); disc(c, 16.5, 25, 2.2, 2.2, BRS[2]); c.px(16, 24, GLD[4])
    A = ['#8a4a14', '#d88a2a', '#fcc45c', '#ffe6a0', '#fff8dc'] if lit else ['#5c3416', '#96602a', '#c08a44', '#dcb070', '#f2d8a4']
    k = poly(w, h, [(9, 5), (24, 5), (31, 17), (2, 17)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, A[2]); c.on(j & (xs < 15 - (ys - 5) * .5), A[3]); c.on(j & (xs > 20 + (ys - 5) * .4), A[1]); c.on(j & (ys > 14), A[3 if lit else 1]); c.r(10, 6, 23, 6, A[4]); c.r(4, 16, 29, 16, BRS[1])
    for d in (-6, 0, 6):
        for y in range(7, 15):
            c.px(int(round(16.5 + d * (.6 + (y - 7) * .09))), y, A[1])
    c.r(14, 1, 19, 5, OUT); c.r(15, 2, 18, 4, BRS[2]); c.r(15, 2, 16, 2, BRS[3]); lit and c.r(8, 18, 25, 18, '#ffd884'); c.r(22, 18, 22, 23, OUT); c.r(22, 24, 23, 25, BRS[3])
    return c


def swivel():
    """his chair: a captain's back on an iron spindle, green leather gone shiny, his tan coat over one post. It has turned toward the door so often that it stays that way. Canvas 60 x 74, foot (30, 66)"""
    w, h, F = 60, 74, 66
    c = Cv(w, h); ys, xs = grid(w, h)
    bar(c, (29, 56), (12, F - 3), 3, IRN[3], IRN[4]); bar(c, (30, 56), (47, F - 3), 3, IRN[3], IRN[4]); bar(c, (29, 55), (29, F - 2), 3, IRN[3], IRN[5])
    for x in (12, 30, 48):                                                                                      # castors
        disc(c, x, F - 2, 2.4, 2.4, IRN[2]); c.px(x - 1, F - 3, IRN[5])
    c.r(26, 48, 34, 57, OUT); c.r(27, 48, 33, 56, IRN[3]); c.r(27, 48, 28, 56, IRN[5])
    for x in (15, 22, 29, 36, 43):                                                                              # spindles
        c.r(x - 1, 13, x + 2, 38, OUT); c.r(x, 13, x + 1, 38, WLN[3]); c.r(x, 13, x, 38, WLN[5])
    for t in range(41):                                                                                         # the bent rail over them
        x = 10 + t; y = 13 - int(round(7 * np.sin(np.pi * t / 40.))); c.r(x, y - 1, x, y + 7, OUT)
    for t in range(1, 40):
        x = 10 + t; y = 13 - int(round(7 * np.sin(np.pi * t / 40.))); c.r(x, y, x, y + 6, WLN[3]); c.r(x, y, x, y + 1, WLN[5]); c.px(x, y + 6, WLN[2])
    k = poly(w, h, [(9, 40), (14, 35), (45, 35), (50, 40), (50, 48), (46, 51), (13, 51), (9, 48)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GRN[2]); c.on(j & (ys < 39), GRN[3]); c.on(j & (ys > 45), GRN[1]); c.on(ell(w, h, 28, 40.5, 11, 2.6), GRN[3]); c.on(ell(w, h, 25, 39.6, 6, 1.2), GRN[4])           # the leather
    for x in range(12, 49, 4):
        c.px(x, 47, BRS[3])
    for x in (5, 47):                                                                                           # arms
        c.r(x + 2, 26, x + 5, 44, OUT); c.r(x + 3, 26, x + 4, 43, WLN[3]); c.r(x + 3, 26, x + 3, 43, WLN[5]); c.r(x - 1, 22, x + 8, 28, OUT); c.r(x, 23, x + 7, 27, WLN[4]); c.r(x, 23, x + 7, 23, WLN[5]); c.r(x, 27, x + 7, 27, WLN[2])
    k = poly(w, h, [(35, 8), (47, 7), (54, 12), (55, 28), (52, 44), (44, 45), (41, 30), (38, 18)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, KHA[3]); c.on(j & (xs < 42) & (ys < 26), KHA[4]); c.on(j & (xs > 50), KHA[2]); c.on(j & (ys > 41), KHA[2])                                              # the coat
    [c.px(46 + (y > 26), y, KHA[1]) for y in range(12, 43)]; c.r(48, 26, 53, 26, KHA[1]); c.r(48, 27, 53, 27, KHA[4]); c.r(47, 15, 52, 16, GLD[2]); c.r(49, 14, 50, 17, GLD[3]); c.px(43, 20, WLN[2]); c.px(44, 27, WLN[2])
    k = poly(w, h, [(49, 9), (54, 12), (57, 24), (57, 48), (51, 48), (51, 28), (48, 16)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, KHA[3]); c.on(j & (xs < 53), KHA[4]); c.on(j & (xs > 55), KHA[2]); c.on(j & (ys == 43), KHA[1]); c.px(53, 45, GLD[2]); c.r(50, 13, 52, 13, GLD[2])                                                    # its sleeve
    return c


def table():
    """two places. One has been eaten at. At the other there's a chop, two potatoes and beans, under glass, and a note against the mug, for whenever he comes in. Canvas 90 x 72, foot (45, 64)"""
    w, h, F = 90, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h); YL = ['#8c6420', '#c8982e', '#e8c04c', '#f8de88', '#fff3c4']
    for x in (10, 74):                                                                                          # turned legs, white
        c.r(x, 38, x + 6, F, OUT); c.r(x + 1, 38, x + 5, F - 1, PAP[2]); c.r(x + 1, 38, x + 2, F - 1, PAP[4]); c.r(x + 5, 38, x + 5, F - 1, PAP[1]); c.r(x, 48, x + 6, 48, OUT); c.r(x, F - 6, x + 6, F - 6, OUT)
    c.r(16, 40, 74, 47, OUT); c.r(17, 40, 73, 46, PAP[2]); c.r(17, 46, 73, 46, PAP[1]); c.r(38, 41, 52, 46, OUT); c.r(39, 41, 51, 45, PAP[3]); disc(c, 45, 43, 1, 1, BRS[3], None)
    f = np.sin((xs - 6) * .42) + .4 * np.sin((xs - 6) * .19); hem = 43.6 + 1.6 * f                                     # it hangs in folds; the hem and the print go with them
    k = poly(w, h, [(6, 12), (83, 12), (86, 33), (3, 33)]) | ((xs >= 3) & (xs <= 86) & (ys >= 33) & (ys <= hem)); c.on(k, OUT); j = k & ~edge(k); c.on(j, YL[2]); c.on(j & (ys < 14), YL[4]); d = j & (ys > 33); c.on(d, M(YL[1], YL[2], .55)); c.on(d & (f > .7), YL[2]); c.on(d & (f < -.5), YL[1]); c.on(d & (f < -1.05), M(YL[0], YL[1], .5)); c.on(j & (ys == 33), YL[3])
    for r, y in enumerate((17, 23, 29)):                                                                        # printed with cherries
        for x in range(9 + r % 2 * 5, 82, 10):
            c.px(x, y, RED[2]); c.px(x + 1, y, RED[3]); c.px(x + 1, y - 1, GRN[1])
    for x in range(8, 84, 5):
        y = int(round(37.5 + 1.5 * f[0, x])); f[0, x] > -.6 and c.m[y, x] and (c.px(x, y, RED[2]), c.px(x + 1, y, RED[1] if f[0, x] < .3 else RED[3]))
    c.on(ell(w, h, 20, 26, 11, 5.6), OUT); c.on(ell(w, h, 20, 25.6, 9.8, 4.5), PAP[4]); c.on(ell(w, h, 20, 25.8, 6.8, 2.8), PAP[2]); c.r(16, 25, 18, 25, '#8c4a2c'); c.px(22, 27, '#8c4a2c'); c.r(17, 24, 21, 24, PAP[4]); c.px(16, 23, PAP[4]); bar(c, (19, 29), (30, 23), 1, IRN[4], IRN[5]); c.r(16, 28, 19, 30, OUT); c.px(17, 29, IRN[5]); c.px(18, 29, IRN[5])          # eaten: a bone, a knife and fork together
    X = 67; c.on(ell(w, h, X, 27, 14.4, 5.4), OUT); c.on(ell(w, h, X, 26.6, 13.2, 4.3), PAP[4]); c.on(ell(w, h, X, 27.4, 10, 2.6), PAP[2])                                                     # kept
    k = ell(w, h, X - 4, 24, 5, 2.8) | ell(w, h, X - 7, 22.6, 2.4, 2); c.on(k, OUT); c.on(k & ~edge(k), '#9c5430'); c.r(X - 6, 23, X - 3, 23, '#c87c48'); c.r(X - 10, 21, X - 8, 22, PAP[4])
    for x, y in ((X + 3, 22), (X + 7, 24)):
        disc(c, x, y, 2.6, 2.2, KHA[4]); c.px(x - 1, y - 1, PAP[4])
    [c.r(X + a, b, X + a + 2, b, GRN[2]) for a, b in ((-1, 27), (1, 28), (3, 27), (4, 28))]
    g = ell(w, h, X, 25, 12, 14) & (ys < 27); e = edge(g) & (ys < 26); c.on(e, '#5c7c8c'); c.on(ell(w, h, X, 26, 12, 3) & ~ell(w, h, X, 25.4, 11.4, 2.6) & (ys > 26), '#5c7c8c')
    for y, x in zip(*np.nonzero(g & ~e)):
        q = '#%02x%02x%02x' % tuple(int(u) for u in c.a[y, x, :3]); c.px(int(x), int(y), M(q, '#e4f4f8', .16))
    [c.px(X - 8 + abs(y - 18) // 4, y, '#ffffff') for y in range(14, 23)]; [c.px(X - 7 + abs(y - 18) // 4, y, '#ffffff') for y in range(14, 19)]; c.r(X + 6, 15, X + 7, 16, '#ffffff'); disc(c, X, 9.5, 2.4, 2.2, '#a8c8d4'); c.px(X - 1, 9, '#ffffff')                  # the glass, its knob
    c.r(38, 13, 46, 24, OUT); c.r(39, 14, 45, 23, RED[2]); c.r(39, 14, 40, 23, RED[3]); c.r(39, 14, 45, 15, '#3a2018'); c.r(47, 16, 49, 21, OUT); c.px(48, 18, RED[2]); c.px(48, 19, RED[2])                                                                   # a mug
    P(c, [(36, 20), (46, 19), (49, 30), (39, 32)], PAP[4]); c.r(39, 23, 45, 23, NAV[1]); c.r(40, 25, 45, 25, NAV[1]); c.r(41, 28, 44, 28, NAV[1])                                               # and the note against it
    return c


def chair():
    """a kitchen chair, painted, turned from the table toward the door the way the boy left it. His garage jacket hangs on it by one shoulder. Canvas 44 x 56, foot (21, 48)"""
    w, h, F = 44, 56, 48
    c = Cv(w, h); ys, xs = grid(w, h); T = ['#2a4a4c', '#417074', '#62969a', '#8cbabc', '#c0dcda']; D = ['#1c2a40', '#2e4664', '#44648a', '#6a8cb0', '#9cb8d0']
    for x in (8, 30):                                                                                            # posts
        c.r(x - 1, 4, x + 3, 27, OUT); c.r(x, 5, x + 2, 27, T[2]); c.r(x, 5, x, 27, T[4])
    for y in (6, 15):                                                                                            # a top rail and a slat
        c.r(9, y, 31, y + 6, OUT); c.r(10, y + 1, 30, y + 5, T[2]); c.r(10, y + 1, 30, y + 1, T[4]); c.r(10, y + 5, 30, y + 5, T[1])
    k = poly(w, h, [(7, 24), (33, 24), (37, 34), (3, 34)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, T[3]); c.on(j & (ys < 27), T[4]); c.on(ell(w, h, 19, 30, 8, 1.8), T[2]); c.r(3, 34, 37, 38, OUT); c.r(4, 35, 36, 37, T[2]); c.r(4, 35, 36, 35, T[4])
    for x in (4, 33):
        c.r(x - 1, 38, x + 3, F, OUT); c.r(x, 38, x + 2, F - 1, T[2]); c.r(x, 38, x, F - 1, T[4])
    c.r(7, 41, 32, 43, OUT); c.r(7, 42, 32, 42, T[3])
    k = poly(w, h, [(15, 5), (22, 2), (32, 2), (37, 6), (38, 14), (37, 31), (28, 32), (20, 30), (19, 20), (16, 13)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, D[2]); c.on(j & (xs < 23) & (ys > 9), D[3]); c.on(j & (xs > 33), D[1]); c.on(j & (ys == 14) & (xs > 21), D[1]); c.on(j & (ys == 15) & (xs > 21), D[3]); c.on(j & (ys > 28), D[1]); [c.r(x, 17, x, 29, D[1]) for x in (25, 30)]; c.r(26, 18, 26, 27, D[3])       # its back, over the post; the seam across it
    k = poly(w, h, [(13, 8), (17, 7), (21, 13), (19, 26), (18, 33), (13, 33), (13, 24), (14, 15)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, D[2]); c.on(j & (xs < 16), D[3]); c.on(j & (ys == 29), D[0]); c.on(j & (ys > 29), D[3])                             # the shoulder that slipped, its sleeve
    k = poly(w, h, [(34, 6), (39, 9), (41, 20), (41, 40), (35, 40), (35, 22), (33, 12)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, D[2]); c.on(j & (xs < 37), D[3]); c.on(j & (xs > 39), D[1]); c.on(j & (ys == 36), D[0]); c.on(j & (ys > 36), D[3])                       # and the other, straight down
    k = poly(w, h, [(14, 6), (20, 2), (31, 1), (35, 4), (32, 8), (24, 7), (18, 11), (14, 10)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WOL[3]); c.on(j & ((xs * 3 + ys * 2) % 5 == 0), WOL[1]); c.on(j & ((xs + ys * 3) % 7 == 0), WOL[4])              # wool at the collar
    c.r(24, 18, 31, 25, OUT); c.r(25, 19, 30, 24, RED[2]); c.r(26, 20, 29, 20, PAP[4]); c.r(26, 22, 28, 22, PAP[4])                                                         # the garage's patch
    return c


def lost():
    """LOST PROPERTY: an open shelf, everything on it ticketed, dusted, and never asked for: an umbrella, a birdcage, one good boot, a trumpet, spectacles, somebody's teeth. Canvas 112 x 84, foot (56, 76)"""
    w, h, F = 112, 84, 76
    c = Cv(w, h); ys, xs = grid(w, h); Y = 28
    c.r(5, Y, 106, F, OUT); c.r(6, Y + 1, 105, F - 1, WLN[2]); c.r(9, Y + 8, 102, 51, OUT); c.r(10, Y + 9, 101, 50, '#2c1a16'); c.r(9, 55, 102, F - 6, OUT); c.r(10, 56, 101, F - 7, '#2c1a16')
    c.r(3, Y - 2, 108, Y + 8, OUT); c.r(4, Y - 1, 107, Y + 4, WLN[4]); c.r(4, Y - 1, 107, Y - 1, WLN[5]); c.r(4, Y + 5, 107, Y + 7, WLN[3]); c.r(4, Y + 7, 107, Y + 7, WLN[1]); grain(c, rect(w, h, 7, Y, 104, Y + 3), WLN[3], 12, 8, (6, 16))
    c.r(9, 51, 102, 55, OUT); c.r(10, 52, 101, 54, WLN[4]); c.r(10, 52, 101, 52, WLN[5])
    for x in (5, 102):
        c.r(x, Y + 8, x + 4, F, OUT); c.r(x + 1, Y + 8, x + 3, F - 1, WLN[3]); c.r(x + 1, Y + 8, x + 1, F - 1, WLN[5])
    c.r(5, F - 6, 106, F, OUT); c.r(6, F - 5, 105, F - 1, WLN[3]); c.r(6, F - 5, 105, F - 5, WLN[5]); c.r(6, F - 1, 105, F - 1, WLN[1])
    def tag(x, y):                                                                                              # a ticket on a string
        c.px(x, y - 1, PAP[4]); c.r(x - 1, y, x + 4, y + 4, OUT); c.r(x, y + 1, x + 3, y + 3, KHA[4]); c.px(x, y + 1, OUT); c.r(x + 1, y + 2, x + 2, y + 2, KHA[1])
    # on top: a birdcage, a bowler, a trumpet
    k = (ell(w, h, 20, 15, 9.6, 11.4) & (ys < 16)) | rect(w, h, 11, 15, 29, Y + 1); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#6e5a44'); c.on(j & (xs > 23), '#5a4838')
    for x in (13, 16, 20, 24, 27):
        c.on(j & (xs == x), GLD[2]); c.on(j & (xs == x) & (ys < 12), GLD[3])
    c.r(11, 15, 29, 16, GLD[2]); c.r(10, Y - 2, 30, Y + 1, OUT); c.r(11, Y - 1, 29, Y, GLD[2]); c.r(11, Y - 1, 24, Y - 1, GLD[4]); c.r(17, 21, 23, 22, WLN[4]); disc(c, 20, 3, 1.6, 1.6, GLD[3]); tag(26, 17)
    c.on(ell(w, h, 47, 25, 13, 4), OUT); c.on(ell(w, h, 47, 24.6, 11.8, 2.8), IRN[2]); c.on(ell(w, h, 45, 23.6, 9, 1.4), IRN[4]); k = ell(w, h, 47, 21, 8.6, 9) & (ys < 25); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[2]); c.on(j & (xs < 44) & (ys < 20), IRN[4]); c.on(j & (ys > 21), RED[1]); c.on(j & (ys == 21), RED[2]); tag(56, 24)          # a bowler
    bar(c, (72, 22), (92, 22), 2, GLD[2], GLD[4]); bar(c, (76, 27), (88, 27), 1, GLD[2]); k = poly(w, h, [(90, 21), (96, 19), (103, 13), (104, 31), (96, 26), (90, 25)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, GLD[2]); c.on(j & (ys < 21), GLD[4]); c.on(j & (xs > 101), GLD[1]); c.r(69, 20, 72, 25, OUT); c.r(70, 21, 71, 24, GLD[3])          # a trumpet
    for x in (78, 82, 86):
        c.r(x - 1, 15, x + 2, 27, OUT); c.r(x, 16, x + 1, 26, GLD[2]); c.r(x, 16, x, 26, GLD[4])
    # the upper shelf
    c.r(13, 40, 30, 50, OUT); c.r(14, 41, 29, 49, '#8c4a34'); c.r(14, 41, 29, 41, '#bc7a58'); c.r(14, 45, 29, 45, '#5c2a20'); c.r(20, 43, 23, 46, BRS[3]); c.r(18, 37, 25, 40, OUT); c.r(19, 38, 24, 39, WLN[4]); c.r(20, 39, 23, 40, '#2c1a16'); tag(27, 44)                                               # a small case
    for x in (39, 48):                                                                                          # spectacles
        disc(c, x, 47, 3.4, 2.8, '#cfe2de'); c.px(x - 1, 46, '#ffffff')
    c.r(43, 46, 44, 46, OUT); tag(52, 43)
    c.r(62, 37, 71, 50, OUT); c.r(63, 38, 70, 49, '#a8c8cc'); c.r(63, 38, 64, 49, '#e4f4f0'); c.r(64, 43, 70, 49, '#c8e0dc'); c.r(64, 43, 69, 44, RED[3]); c.r(64, 45, 69, 45, PAP[4]); c.r(65, 47, 69, 47, PAP[4]); c.r(64, 48, 69, 48, RED[3])                                                           # and teeth, in a glass
    P(c, [(77, 38), (88, 36), (92, 44), (90, 50), (78, 50)], ORA[2]); c.r(80, 41, 88, 42, ORA[3]); c.r(80, 45, 89, 45, ORA[1]); P(c, [(85, 48), (97, 46), (98, 50), (86, 50)], ORA[2]); tag(93, 41)                                                                                                      # a scarf, folded
    # the lower one
    k = poly(w, h, [(15, 57), (24, 57), (24, 63), (33, 65), (34, 69), (15, 69)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WLN[3]); c.on(j & (xs < 18), WLN[5]); c.r(15, 67, 33, 68, IRN[1]); c.r(20, 60, 23, 60, PAP[3]); c.r(20, 62, 23, 62, PAP[3]); tag(28, 59)                                                # one boot
    bar(c, (44, 66), (92, 60), 3, NAV[1], NAV[3], NAV[0]); bar(c, (92, 60), (96, 60), 1, WLN[4]); disc(c, 97, 63, 2.4, 3, WLN[4]); c.r(95, 61, 97, 65, '#2c1a16'); bar(c, (41, 66), (43, 66), 1, BRS[3]); tag(68, 63)                                                                                                    # an umbrella
    return c


def dog():
    """for the deputy, when he calls: a basket worn down in front where he gets in, a blanket with the shape of him in it, a bowl of water. Canvas 66 x 42, foot (33, 34)"""
    w, h, F = 66, 42, 34
    c = Cv(w, h); ys, xs = grid(w, h); W = ['#5a3a1c', '#8a5e2e', '#b48446', '#d4aa68', '#ecd096']; X = 23
    rim = 13 + np.where(np.abs(xs - X) < 9, 5.4 * np.clip(np.cos((xs - X) / 9. * np.pi / 2), 0, 1) ** .7, 0)                       # the front edge dips
    o = ell(w, h, X, 14, 21, 9.6); lo = ell(w, h, X, 23, 20, 10); k = o | lo | ((np.abs(xs - X) < 20.4) & (ys > 14) & (ys < 23)); c.on(k, OUT); j = k & ~edge(k)
    r = (xs * 1 + (ys // 3 % 2) * 3) % 6; c.on(j, W[2]); c.on(j & (r < 1), W[1]); c.on(j & (r == 3), W[3]); c.on(j & (ys % 3 == 0), W[1]); c.on(j & (xs > X + 14) & (r > 2), W[1]); c.on(j & (ys > 29), W[1]); c.on(j & (xs < X - 14) & (r == 3), W[4])                                  # woven
    c.on(o & ~edge(o), W[3]); c.on(o & ~edge(o) & (ys < 8), W[4]); c.on(o & ~edge(o) & (xs % 4 == 0), W[2]); i = ell(w, h, X, 14.6, 18, 7.4); c.on(i, OUT); i = ell(w, h, X, 14.6, 17, 6.5); c.on(i, W[0]); c.on(i & (ys > 11), W[1]); c.on(i & (ys < 11) & (xs % 4 == 1), '#432a14')               # a rolled rim; down inside, the back wall in shadow
    d = poly(w, h, [(X - 9, 19), (X + 9, 19), (X + 6, 26), (X - 6, 26)]); c.on(d, OUT); d &= ~edge(d); c.on(d, W[0])                                   # the way in
    b = (ell(w, h, X, 18, 15, 5) | poly(w, h, [(X - 7, 18), (X + 7, 18), (X + 5, 25), (X, 26), (X - 5, 25)])); c.on(b, OUT); b &= ~edge(b); Q = GRN; c.on(b, Q[3]); c.on(b & (ys < 16), Q[4]); c.on(b & ell(w, h, X + 1, 18.4, 8.6, 2.5), Q[2]); c.on(b & ell(w, h, X + 2, 18, 6, 1.4), Q[1]); c.on(b & (ys > 22), Q[2]); c.r(X - 13, 18, X - 10, 18, Q[2]); c.r(X + 10, 17, X + 12, 17, Q[2])      # the blanket, dented
    c.on(ell(w, h, 53, 26, 9.6, 4.4), OUT); k = ell(w, h, 53, 29, 9.6, 4.8) | ((np.abs(xs - 53) < 9.7) & (ys > 25) & (ys < 30)); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (xs < 48), RED[3]); c.on(j & (xs > 59), RED[1])
    c.on(ell(w, h, 53, 25.6, 9.4, 4), OUT); c.on(ell(w, h, 53, 25.5, 8.4, 3.1), RED[3]); c.on(ell(w, h, 53, 25.9, 7, 2.2), '#3c6a80'); c.on(ell(w, h, 53, 26.4, 6.4, 1.5), '#7cb4c8'); c.r(49, 26, 52, 26, '#d8f0f4')                                                  # a low bowl, water in it
    return c


def road():
    """what he has against the dark: a trestle with stripes on it, a lantern of red glass, and the cone. Canvas 78 x 66, foot (39, 58)"""
    w, h, F = 78, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h)
    for (a, b) in ((14, 6), (42, 50)):                                                                          # its legs
        bar(c, (a, 14), (b, F - 2), 3, WLN[3], WLN[5]); 
    for y in (17, 34):                                                                                          # two boards, striped
        c.r(3, y, 54, y + 10, OUT); m = rect(w, h, 4, y + 1, 53, y + 9); c.on(m, PAP[3]); s = ((xs - 4 + (ys - y)) // 7) % 2 == 0; c.on(m & s, ORA[2]); c.on(m & (ys == y + 1), PAP[4]); c.on(m & s & (ys == y + 1), ORA[3]); c.on(m & (ys == y + 9), PAP[1]); c.on(m & s & (ys == y + 9), ORA[1])
    disc(c, 28.5, 11, 5.4, 5, RED[2]); c.on(ell(w, h, 26.5, 9.5, 2.4, 2.6), RED[4]); c.on(ell(w, h, 31, 13, 2, 2), RED[1]); c.r(23, 15, 34, 18, OUT); c.r(24, 16, 33, 17, IRN[4]); c.r(24, 16, 30, 16, IRN[5]); c.r(24, 3, 33, 6, OUT); c.r(25, 4, 32, 5, IRN[4]); c.r(26, 1, 31, 3, OUT); c.r(27, 2, 30, 3, IRN[3]); c.r(22, 6, 22, 15, IRN[3]); c.r(35, 6, 35, 15, IRN[2]); [c.r(x, 6, x, 15, IRN[1]) for x in (26, 31)]           # the lantern
    c.r(53, F - 5, 75, F, OUT); c.r(54, F - 4, 74, F - 1, ORA[1]); c.r(54, F - 4, 74, F - 4, ORA[3]); k = poly(w, h, [(62, F - 26), (66, F - 26), (71, F - 4), (57, F - 4)]) | (ell(w, h, 64, F - 4, 7, 1.8)); c.on(k, OUT); j = k & ~edge(k); a = (ys - F + 26) * .1; c.on(j, ORA[2]); c.on(j & (xs < 63 - a), ORA[3]); c.on(j & (xs > 65 + a), ORA[1])                             # the cone
    b = j & (((ys > F - 20) & (ys < F - 15)) | ((ys > F - 11) & (ys < F - 7))); c.on(b, PAP[3]); c.on(b & (xs < 63 - a), PAP[4]); c.on(b & (xs > 65 + a), PAP[1]); c.r(63, F - 25, 65, F - 25, ORA[0])
    return c


def forms():
    """three boxes of forms. There's a form for everything; he'll find it. The top one has a dent the shape of two heels. Canvas 66 x 66, foot (33, 58)"""
    w, h, F = 66, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h); B = ['#5c4022', '#8c6636', '#b48a50', '#d2ac70', '#ecd09a']
    def box(x, y, n, m, s, ink=1):                                                                               # n wide, m tall; y its foot
        P(c, [(x, y - m), (x + 4, y - m - 9), (x + n - 4, y - m - 9), (x + n, y - m)], B[3]); c.r(x + 5, y - m - 8, x + n - 5, y - m - 8, B[4]); bx(c, x, y - m, x + n, y, B, 2); c.r(x + n // 2 - 2, y - m - 8, x + n // 2 + 2, y - m + 5, KHA[4]); c.r(x + n // 2 - 2, y - m, x + n // 2 + 2, y - m, KHA[2]); word(c, x + n // 2, y - m + 8, s, B[0]); c.r(x + 2, y - 3, x + n - 3, y - 3, M(B[1], B[2], .5))
    box(5, F, 34, 20, 'FORMS'); box(34, F, 27, 16, 'FORMS')
    x, y = 12, F - 25; k = poly(w, h, [(x, y - 13), (x + 5, y - 21), (x + 29, y - 21), (x + 34, y - 13)]); c.on(k, OUT); c.on(k & ~edge(k), '#6a4a28'); bx(c, x, y - 13, x + 34, y + 3, B, 2); word(c, x + 17, y - 7, 'FORMS', B[0])                                        # the top one, open
    P(c, [(x, y - 13), (x + 5, y - 21), (x - 3, y - 20), (x - 8, y - 12)], B[4]); P(c, [(x + 34, y - 13), (x + 29, y - 21), (x + 37, y - 20), (x + 42, y - 12)], B[2])                      # its flaps, out
    for i, (a, t) in enumerate(((6, 24), (11, 27), (17, 25), (22, 28))):
        P(c, [(x + a, y - t), (x + a + 7, y - t - 1), (x + a + 8, y - 14), (x + a, y - 14)], PAP[3 if i % 2 else 4]); c.r(x + a + 2, y - t + 3, x + a + 5, y - t + 3, PAP[0]); c.r(x + a + 2, y - t + 6, x + a + 6, y - t + 6, PAP[0])
    c.r(x + 1, y - 13, x + 33, y - 13, OUT); c.r(x + 1, y - 12, x + 32, y - 12, B[4])
    return c


def wheel():
    """what's in the house of the boy's motorcycle: the front wheel, against a crate; on last week's paper a cylinder, out for good, with its plug in, and a tin of what's over. Canvas 82 x 50, foot (41, 42)"""
    w, h, F = 82, 50, 42
    c = Cv(w, h); ys, xs = grid(w, h)
    k = poly(w, h, [(37, 28), (72, 27), (79, F), (36, F + 1)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PAP[2]); c.on(j & (xs < 56 + (ys - 28) * .1), PAP[3]); c.on(j & (np.abs(xs - 57 - (ys - 28) * .1) < .7), PAP[0]); P(c, [(79, F), (72, F), (75, F - 5)], PAP[4])          # a fold down the middle, one corner up
    [c.r(x, y, x + n, y, PAP[0]) for x, y, n in ((59, 30, 9), (60, 32, 11), (60, 34, 8), (61, 36, 12), (61, 38, 9), (41, 39, 6), (41, 37, 5))]
    bx(c, 13, 8, 42, 33, KHA, 2)                                                                                 # the crate
    for y in (9, 17, 25):
        c.r(14, y, 41, y + 6, KHA[3]); c.r(14, y, 41, y, KHA[4]); c.r(14, y + 7, 41, y + 7, OUT); grain(c, rect(w, h, 16, y + 2, 39, y + 5), KHA[2], 4, y, (4, 9))
    for x in (13, 38):
        c.r(x, 8, x + 4, 34, OUT); c.r(x + 1, 9, x + 3, 33, KHA[3]); c.r(x + 1, 9, x + 1, 33, KHA[4]); [c.px(x + 2, y, IRN[1]) for y in (12, 20, 28)]
    c.r(13, 5, 42, 9, OUT); c.r(14, 6, 41, 8, KHA[3]); c.r(14, 6, 41, 6, KHA[4]); P(c, [(26, 3), (36, 2), (39, 7), (27, 8)], RED[1]); c.r(28, 4, 34, 4, RED[2])                                             # a rag on it
    X, Y = 17, 26; r = np.hypot((xs - X) / 14.4, (ys - Y) / 15.6); c.on(r < 1.03, OUT); c.on(r < .97, IRN[1]); c.on((r < .97) & (r > .9) & (xs + ys < X + Y - 4), IRN[3]); c.on((r < .97) & (r > .84) & (np.floor(np.arctan2(ys - Y, xs - X) * 7) % 3 == 0), IRN[0])
    c.on(r < .78, OUT); c.on(r < .74, IRN[4]); c.on((r < .74) & (xs + ys < X + Y), IRN[5]); c.on(r < .62, OUT); g = r < .57; c.on(g, '#3a2620'); c.on(g & (xs > 13) & (ys < 33), KHA[1])                      # through the spokes, the crate
    for i in range(8):
        a = i * np.pi / 4 + .2; [c.px(int(round(X + 14.4 * .57 * q * np.cos(a))), int(round(Y + 15.6 * .57 * q * np.sin(a))), IRN[5]) for q in np.linspace(.2, 1, 12)]
    disc(c, X, Y, 2.4, 2.4, IRN[4]); c.px(X, Y, OUT); c.px(X - 1, Y - 1, IRN[5])
    c.r(46, F - 7, 65, F - 3, OUT); c.r(47, F - 6, 64, F - 4, IRN[3]); c.r(47, F - 6, 64, F - 6, IRN[5]); c.px(49, F - 5, OUT); c.px(62, F - 5, OUT)                                                        # the cylinder: a foot with bolts
    for i in range(6):                                                                                           # fins
        y = F - 10 - i * 3; e = 1 if i == 5 else 0; c.r(46 + e, y, 65 - e, y + 2, OUT); c.r(47 + e, y + 1, 64 - e, y + 1, IRN[4]); c.r(47 + e, y + 1, 52, y + 1, IRN[5]); c.r(61, y + 1, 64 - e, y + 1, IRN[3])
    c.r(50, F - 30, 61, F - 25, OUT); c.r(51, F - 29, 60, F - 26, IRN[3]); c.r(51, F - 29, 60, F - 29, IRN[5]); c.r(54, F - 36, 57, F - 29, OUT); c.r(55, F - 35, 56, F - 31, PAP[4]); c.r(55, F - 37, 56, F - 36, BRS[3]); c.r(54, F - 31, 57, F - 30, IRN[4])                            # its head, the plug
    k = ell(w, h, 72, F - 3, 5, 3) | ((np.abs(xs - 72) < 5) & (ys > F - 9) & (ys < F - 2)); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (xs < 70), RED[3]); c.on(ell(w, h, 72, F - 9, 5, 2.4), OUT); c.on(ell(w, h, 72, F - 9, 4, 1.5), IRN[2]); [c.px(x, F - 9 - (x % 2), IRN[5]) for x in (70, 71, 73, 74)]       # a tin of screws
    return c


def mat():
    """a rag rug before the range, soft with washing, one corner turned back. Under it there's a hatch in the floor, with a ring, and four new nails; they've been put in from this side. Canvas 104 x 60, foot (52, 30)"""
    w, h = 104, 60
    c = Cv(w, h); ys, xs = grid(w, h); C4 = (RED[1], KHA[3], NAV[1], KHA[2], GRN[2], PAP[2], RED[2], NAV[2], KHA[3], RED[1])
    c.r(66, 31, 99, 54, '#1c100c'); c.r(67, 32, 98, 53, FLR[2])                                                      # the hatch, flush with the boards and running their way
    for y in (39, 47):
        c.r(67, y, 98, y, FLR[0]); c.r(67, y + 1, 98, y + 1, M(FLR[2], FLR[3], .5))
    grain(c, rect(w, h, 68, 33, 97, 52), M(FLR[1], FLR[2], .5), 18, 4, (5, 14)); [(c.px(x, y, IRN[5]), c.px(x, y + 1, IRN[0])) for x, y in ((96, 34), (96, 50), (69, 50), (83, 50))]
    c.on(ell(w, h, 90, 43, 3.6, 2.4) & ~ell(w, h, 90, 43, 2, 1.1), IRN[0]); [c.px(x, y, IRN[4]) for x, y in ((87, 42), (88, 41), (89, 41), (90, 41), (91, 41))]; c.r(89, 40, 91, 40, IRN[1])     # its ring, lying in its own groove
    T = 9 + np.round(1.1 * np.sin(xs * .09) + .6 * np.sin(xs * .23 + 1)); B = 47 + np.round(1.2 * np.sin(xs * .075 + 2)); L = 9 + np.round(.9 * np.sin(ys * .22)); R = 90 + np.round(1. * np.sin(ys * .19 + 1)); k = (xs >= L) & (xs <= R) & (ys >= T) & (ys <= B)
    cut = (xs - 64) / 26. + (ys - 28) / 20. > 1; k &= ~cut                                                        # the corner that's turned back
    s = np.roll(np.roll(k, 1, 0), 1, 1) & ~k; c.on(s & (c.m | (ys > 40)) & c.m, '#2c1812')
    rng = np.random.default_rng(5)
    for y in range(11, 47, 2):                                                                                   # its fringe, every thread its own length
        for x, d in ((int(L[y, 0]) - 1, -1), (int(R[y, 0]) + 1, 1)):
            if k[y, x - d]:
                n = int(rng.integers(2, 6)); e = int(rng.integers(-1, 2)); [c.px(x + d * i, y + (e if i > 2 else 0), PAP[2] if i < n - 1 else PAP[1]) for i in range(n)]
    c.on(k, OUT); j = k & ~edge(k); v = ys - T + 1.3 * np.sin(xs * .1 + ys * .05) + .8 * np.sin(xs * .31); a = 0
    for i, n in enumerate((4, 6, 3, 5, 4, 3, 6, 3, 5, 6)):                                                        # stripes: what there was of each shirt
        b = j & (v >= a) & (v < a + n); q = C4[i]; c.on(b, q); c.on(b & (((xs * 7 + ys * 13 + i * 5) % 17) < 2), M(q, '#ffffff', .14)); c.on(b & (((xs * 5 + ys * 11) % 19) < 2), M(q, '#1c1014', .16)); a += n
    for x0, sl, wd in ((30, .5, 3.2), (58, -.35, 2.6)):                                                            # two folds it's kept from the line
        d = xs - x0 - (ys - 28) * sl; f = j & (np.abs(ys - 28) < 17 - np.abs(d))
        for y, x in zip(*np.nonzero(f & (d > -wd) & (d < wd + 2))):
            q = '#%02x%02x%02x' % tuple(int(u) for u in c.a[y, x, :3]); c.px(int(x), int(y), M(q, '#ffffff', .2) if d[y, x] < 0 else M(q, '#1c1014', .28))
    f = poly(w, h, [(63, 48), (75, 40), (90, 27), (80, 23), (70, 22), (65, 26), (62, 37)]); g = np.roll(np.roll(f, 1, 0), -2, 1) & j & ~f; [c.px(int(x), int(y), M('#%02x%02x%02x' % tuple(int(u) for u in c.a[y, x, :3]), '#1c1014', .45)) for y, x in zip(*np.nonzero(g))]
    c.on(f, OUT); j = f & ~edge(f); U = '#8c7450'; c.on(j, U); c.on(j & ((xs + ys * 2) % 5 == 0), '#7a6444'); c.on(j & ((xs - 64) / 26. + (ys - 28) / 20. > .78), '#a88e64'); c.on(j & (ys < 26), '#9a805a'); c.on(j & (np.abs(xs - 70 - (ys - 30) * -.5) < 1), '#6e593c')           # its other side, limp, one colour
    return c


# ---------------------------------------------------------------- what hangs on the wall
def plan():
    """the valley, by county survey, in a frame. Four pins stand where the four roads leave it; from each a red thread runs back to the square, and there's a line through each. Canvas 72 x 48"""
    w, h = 72, 48
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(0, 0, w - 1, h - 1, OUT); c.r(1, 1, w - 2, h - 2, WLN[2]); c.r(1, 1, w - 2, 1, WLN[5]); c.r(1, 1, 1, h - 2, WLN[5]); c.r(2, 2, w - 3, 2, WLN[4]); c.r(2, 2, 2, h - 3, WLN[4]); c.r(2, h - 2, w - 2, h - 2, WLN[1]); c.r(w - 2, 2, w - 2, h - 2, WLN[1]); c.r(3, 3, w - 4, h - 4, OUT); c.r(4, 4, w - 5, h - 5, '#e4d6aa'); c.r(4, 4, w - 5, 4, '#b8a67c')                                # paper; light on the frame from the left
    k = ell(w, h, 35.5, 24, 30, 18.6) & rect(w, h, 5, 5, w - 6, h - 6); c.on(k, '#7e8c58'); m = ell(w, h, 35.5, 24, 27, 16) ; c.on(m, '#b4be84')
    for x, y in ((14, 14), (17, 12), (22, 34), (26, 36), (50, 11), (54, 13), (57, 32), (53, 35), (20, 17), (47, 36), (30, 11), (12, 28)):          # woods
        c.px(x, y, '#6c7c4a'); c.px(x + 1, y, '#6c7c4a'); c.px(x, y - 1, '#7e8c58')
    def way(p, q, w2=1):                                                                                          # a road, cream between two brown lines
        n = 60
        for a in range(2):
            for u in np.linspace(0, 1, n):
                x, y = (1 - u) ** 2 * p[0][0] + 2 * u * (1 - u) * p[1][0] + u * u * p[2][0], (1 - u) ** 2 * p[0][1] + 2 * u * (1 - u) * p[1][1] + u * u * p[2][1]; x, y = int(round(x)), int(round(y)); c.r(x - 1, y - 1, x + 1, y + 1, '#8c744c') if a == 0 else c.r(x, y, x, y, '#f6ecc8')
    for u in np.linspace(0, 1, 90):                                                                               # the river, in from the north and out by the lake
        x = 44 + 5 * np.sin(u * 5) + u * 5; y = 6 + u * 36; x, y = int(round(x)), int(round(y)); c.r(x, y, x + 1, y, '#5c84a0')
    c.on(ell(w, h, 52, 30, 5, 3), '#5c84a0'); c.on(ell(w, h, 51, 29.4, 3, 1.4), '#8cb0c0')
    E = ((9, 25), (32, 8), (62, 19), (28, 41)); Z = (33, 24)
    way((E[0], (20, 29), Z), 0); way((E[1], (37, 15), Z), 0); way((E[2], (50, 24), Z), 0); way((E[3], (27, 32), Z), 0)
    for x, y in ((28, 20), (37, 20), (38, 27), (28, 27), (33, 18)):                                                  # houses round a square
        c.r(x, y, x + 2, y + 1, WLN[3]); c.r(x, y - 1, x + 2, y - 1, RED[2])
    c.r(Z[0] - 2, Z[1] - 2, Z[0] + 2, Z[1] + 2, '#8c744c'); c.r(Z[0] - 1, Z[1] - 1, Z[0] + 1, Z[1] + 1, '#f6ecc8')
    for x, y in E:                                                                                               # thread and pins
        n = 50; [c.px(int(round(x + (Z[0] - x) * u)), int(round(y - 2 + (Z[1] - y) * u)), RED[2]) for u in np.linspace(0, 1, n)]
    for (x0, y0, x1, y1) in ((17, 21, 18, 30), (29, 14, 38, 15), (52, 16, 53, 26), (23, 34, 32, 35)):                       # and a line through each road, in ink: that's what one reads on it
        c.r(x0, y0, x1, y1, '#2a1620')
    for x, y in E + (Z,):
        c.r(x, y - 1, x, y, OUT); c.r(x - 1, y - 4, x + 1, y - 2, RED[1]); c.r(x - 1, y - 4, x, y - 3, RED[3]); c.px(x - 1, y - 4, RED[4])
    return c


def dad():
    """his father, forty-one, in the old uniform, squinting: he'd left his glasses off for it. Canvas 24 x 30"""
    w, h = 24, 30
    c = Cv(w, h)
    bx(c, 0, 0, 23, 29, GLD, 1); c.r(3, 3, 20, 26, OUT); c.r(4, 4, 19, 25, '#b8ac90'); c.r(4, 4, 19, 9, '#ccc0a2')
    stamp(c, 5, 6, ('.....OOO.....', '....OkkjO....', '...OkkkkjO...', '...OhhghhO...', 'OOOkkkkkkjOOO', 'OkkkkkkkkkjjO', '.OOOOOOOOOOO.', '...OsssddO...', '...OsOsOdO...', '...OsssddO...', '...OwwwwyO...', '...OdmmmdO...', '....OddjO....', '..OOkwtwkOO..', '.OkkkwtwkkkO.', 'OkkkkktkkkjjO', 'OkggkktkkkjjO', 'OkggkktkkkjjO', 'OkkkkktkkkjjO'),
          {'O': '#2c2620', 'h': '#4c4236', 's': '#e6d8bc', 'd': '#c0ae90', 'k': '#a08c68', 'j': '#7c6a4c', 'm': '#7c4a3a', 'w': '#f6f0de', 'y': '#d4c8ae', 't': '#4c4236', 'g': '#f4e6b8'})
    c.r(4, 4, 7, 4, '#f4ecd4'); c.px(4, 5, '#f4ecd4'); return c


def keys():
    """four hooks, three keys. Canvas 16 x 40"""
    w, h = 16, 40
    c = Cv(w, h)
    c.r(0, 0, 14, 38, OUT); c.r(1, 1, 13, 37, WLN[3]); c.r(1, 1, 13, 1, WLN[5]); c.r(1, 1, 1, 37, WLN[5]); c.r(12, 2, 13, 37, WLN[1]); c.r(1, 36, 13, 37, WLN[1]); c.r(3, 10, 10, 10, WLN[2]); c.r(4, 27, 9, 27, WLN[2])                      # a board with a thickness
    for i in range(4):
        x, y = 6, 2 + i * 9; c.r(x - 1, y, x + 2, y + 1, OUT); c.r(x, y, x + 1, y + 1, BRS[3]); c.px(x + 2, y + 1, BRS[3])                     # a hook
        if i == 2:                                                                                               # a pale place where one has hung for ever
            c.r(x - 1, y + 3, x + 2, y + 4, WLN[5]); c.r(x, y + 5, x + 1, y + 7, WLN[5]); continue
        a, b = ((BRS[3], BRS[2]), (IRN[5], IRN[4]), 0, (BRS[2], BRS[1]))[i]; c.r(x - 2, y + 2, x + 3, y + 5, OUT); c.r(x - 1, y + 2, x + 2, y + 4, a); c.r(x, y + 3, x + 1, y + 3, OUT); c.r(x - 1, y + 5, x + 3, y + 7, OUT); c.r(x, y + 5, x, y + 7, a); c.px(x + 1, y + 6, b); c.px(x + 2, y + 6, b)
    return c


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c); ys, xs = grid(c.w, c.h); X = K.px_(10.98)
    cell = rect(c.w, c.h, X, 100, c.w - 13, 100 + 67) & fl
    K.planks(c, fl & ~cell, FLR, 21); K.wear(c, fl & ~cell, [[(7.5, 8), (7.3, 5.6), (5.6, 5.2)], [(7.4, 5.6), (8.2, 2.6)], [(1.4, 1.6), (1.4, 3.2), (7, 3)]], '#c09678', .2, 11)
    K.slabs(c, cell, STN, (26, 17), 9)
    c.on(cell & (ys < 108), M(STN[0], STN[1], .5)); c.r(X, 100 + 67, c.w - 13, 100 + 68, FLR[0])
    not night and K.sun(c, fl & ~cell, WIN, .22, .1)
    # the walls: cream over green, a brown line between, and the lock-up's own stone
    K.wall(c, 0, 10.98, CRM, None, 'plaster', None); a, b = 12, X - 1
    c.r(a, 62, b, 93, GRN[2]); c.r(a, 60, b, 62, WLN[2]); c.r(a, 60, b, 60, WLN[4]); c.r(a, 63, b, 64, GRN[1]); c.r(a, 92, b, 92, GRN[3]); c.r(a, 93, b, 98, WLN[2]); c.r(a, 93, b, 93, WLN[4]); c.r(a, 98, b, 98, WLN[0]); c.r(a, 99, b, 99, OUT)
    rng = np.random.default_rng(4)
    for _ in range(26):                                                                                         # the paint is thick, and it's been leaned on
        u, v, L = int(rng.integers(a + 2, b - 20)), int(rng.integers(67, 90)), int(rng.integers(4, 14)); c.r(u, v, u + L, v, GRN[3] if rng.random() < .4 else M(GRN[1], GRN[2], .4))
    K.wall(c, 10.98, WP, STN, None, 'stone', None)
    # the window: a wide sash, a tan blind half down; the backs of the hills
    x = K.px_(WIN[0]); A = ('#131a2b', '#1c2842', '#2c3c62') if night else ('#8fbfc8', '#b8d8d8', '#f0f8ee')
    c.r(x - 28, 15, x + 28, 63, OUT); c.r(x - 27, 16, x + 27, 62, PAP[2]); c.r(x - 27, 16, x + 27, 16, PAP[4]); c.r(x - 27, 16, x - 27, 62, PAP[3]); c.r(x + 27, 17, x + 27, 62, PAP[1]); c.r(x - 23, 20, x + 23, 58, OUT); g = rect(c.w, c.h, x - 22, 21, x + 22, 57); c.on(g, A[1])
    if not night:
        c.on(g & (ys < 38), A[1]); c.on(ell(c.w, c.h, x + 8, 37, 9, 3) & g, A[2]); c.on(g & (ys > 47 - 5 * np.sin((xs - x) / 9.)), '#7f9a72'); c.on(g & (ys > 52 - 3 * np.sin((xs - x) / 7. + 2)), '#5e7a56')
    else:
        c.on(g & (ys > 47 - 5 * np.sin((xs - x) / 9.)), '#101a24'); c.on(g & (ys > 52 - 3 * np.sin((xs - x) / 7. + 2)), '#0b1219'); [c.px(x + u, v, '#e8e6cc') for u, v in ((-14, 40), (6, 37), (15, 41))]
    c.r(x - 1, 20, x + 1, 58, PAP[2]); c.r(x - 1, 20, x - 1, 58, PAP[4]); c.r(x - 22, 42, x + 22, 44, PAP[2]); c.r(x - 22, 42, x + 22, 42, PAP[4]); c.r(x - 22, 44, x + 22, 44, PAP[0])
    c.r(x - 23, 20, x + 23, 34, OUT); c.r(x - 22, 21, x + 22, 33, KHA[3]); c.r(x - 22, 21, x + 22, 23, KHA[2]); c.r(x - 22, 31, x + 22, 33, KHA[2]); c.r(x - 22, 31, x + 22, 31, KHA[4]); c.r(x - 13, 25, x - 13, 30, KHA[2]); c.r(x + 9, 24, x + 9, 30, KHA[2]); c.r(x, 34, x, 38, OUT); disc(c, x, 39, 1.4, 1.4, PAP[3])
    c.r(x - 31, 62, x + 31, 67, OUT); c.r(x - 30, 63, x + 30, 65, PAP[3]); c.r(x - 30, 63, x + 30, 63, PAP[4]); c.r(x - 30, 66, x + 30, 66, PAP[1])
    # the cell: a small window with five bars, what somebody counted, a shelf with a candle and the boy at two
    v = 456; c.r(v - 17, 17, v + 17, 43, OUT); c.r(v - 16, 18, v + 16, 42, STN[1]); c.r(v - 16, 40, v + 16, 42, STN[4]); c.r(v - 13, 20, v + 13, 39, OUT); g = rect(c.w, c.h, v - 12, 21, v + 12, 38); c.on(g, A[1]); c.on(g & (ys > 33), '#101a24' if night else '#7f9a72')
    for u in (-9, -3, 3, 9):
        c.r(v + u - 1, 20, v + u + 1, 39, OUT); c.r(v + u, 20, v + u, 39, IRN[4])
    for (u, y, n) in ((384, 26, 5), (394, 26, 5), (404, 26, 5), (384, 36, 5), (394, 36, 5), (404, 36, 3)):              # fives, and three
        for i in range(min(4, n)):
            c.r(u + i * 2, y, u + i * 2, y + 6, STN[4])
        n > 4 and [c.px(u - 1 + i, y + 5 - i // 2, STN[4]) for i in range(9)]
    c.r(382, 60, 420, 65, OUT); c.r(383, 61, 419, 64, WLN[3]); c.r(383, 61, 419, 61, WLN[5]); c.r(386, 65, 388, 69, OUT); c.r(414, 65, 416, 69, OUT)
    c.r(388, 47, 400, 60, OUT); c.r(389, 48, 399, 59, GLD[1]); c.r(389, 48, 399, 48, GLD[3]); c.r(391, 50, 397, 57, '#d8c8a4'); c.r(393, 51, 395, 54, '#8a6a4c'); c.r(393, 52, 395, 54, '#f0d8b8'); c.r(392, 55, 396, 57, RED[2])
    c.r(406, 57, 414, 60, OUT); c.r(407, 58, 413, 59, BRS[2]); c.r(407, 58, 411, 58, BRS[3]); c.r(408, 47, 412, 57, OUT); c.r(409, 48, 411, 56, PAP[4]); c.r(411, 48, 411, 56, PAP[1]); c.px(410, 46, OUT)
    if night:
        c.r(409, 41, 411, 46, '#ffb04a'); c.r(410, 42, 410, 45, '#fff2b8'); c.px(410, 40, '#ffb04a')
    c.r(X - 5, 8, X + 1, 99, OUT); c.r(X - 4, 8, X, 98, WLN[2]); c.r(X - 4, 8, X - 4, 98, WLN[4])                               # the post where it was built on
    hang(c, plan(), 94, 9, .72); hang(c, dad(), 288, 13, .72); hang(c, keys(), 288, 45, .72)
    K.frame(c, DOOR, [OUT, '#5c3a26', '#8c5e3e', '#b08258'])
    return c


FEET = {'stair': (40, 136), 'radio': (36, 68), 'files': (40, 104), 'bench': (34, 52), 'range': (32, 134), 'range_n': (32, 134), 'cot': (50, 54), 'bars': (67, 164), 'desk': (62, 88), 'desk_clear': (62, 88), 'lamp': (17, 84), 'lamp_n': (17, 84), 'swivel': (30, 66), 'table': (45, 64), 'chair': (21, 48),
        'lost': (56, 76), 'dog': (33, 34), 'road': (39, 58), 'forms': (33, 58), 'wheel': (41, 42), 'mat': (52, 30)}
MAKE = {'stair': stair, 'radio': radio, 'files': files, 'bench': bench, 'range': rng_, 'range_n': lambda: rng_(True), 'cot': cot, 'bars': bars, 'desk': desk, 'desk_clear': lambda: desk(False), 'lamp': lampd, 'lamp_n': lambda: lampd(True), 'swivel': swivel, 'table': table, 'chair': chair,
        'lost': lost, 'dog': dog, 'road': road, 'forms': forms, 'wheel': wheel, 'mat': mat}
WALLP = {'plan': plan, 'dad': dad, 'keys': keys}
FLAT = ('mat',)
DECO = ('lamp', 'lamp_n')
BOX = {'stair': (-1.15, -1.3, 1.1, 0), 'radio': (-1.0, -.4, 1.0, 0), 'files': (-1.15, -.45, 1.15, 0), 'bench': (-.92, -.4, .92, 0), 'range': (-.9, -.6, .9, 0), 'cot': (-1.4, -.75, 1.4, 0), 'bars': (-.55, -.2, 1.95, 0), 'desk': (-1.8, -.7, 1.8, 0), 'swivel': (-.6, -.35, .6, 0), 'table': (-1.2, -.6, 1.2, 0),
       'chair': (-.5, -.35, .5, 0), 'lost': (-1.65, -.4, 1.65, 0), 'dog': (-.75, -.4, .75, 0), 'road': (-1.15, -.35, 1.15, 0), 'forms': (-.95, -.45, .95, 0), 'wheel': (-1.15, -.4, 1.15, 0)}
PLACE = [('stair', 1.26, 1.3), ('radio', 3.72, .5), ('files', 5.92, .6), ('bench', 8.04, .8), ('range', 9.98, 1.0), ('cot', 12.95, 1.05), ('bars', 13.03 - .1, 2.1), ('swivel', 3.55, 3.05), ('desk', 3.6, 4.35), ('lamp', 2.35, 4.36), ('mat', 9.5, 2.35), ('table', 9.5, 5.3), ('chair', 11.75, 5.25),
         ('dog', 1.05, 4.5), ('lost', 2.0, 7.7), ('road', 5.15, 7.7), ('forms', 10.1, 7.7), ('wheel', 13.3, 7.7)]
KEY, PIC, PRE, HER = 'home_dunn', 'room_dunn', 'dn_', (6.7, 5.7)
SPOTS = {'Dunn': (3.5, 5.0), 'Wes': (7.8, 6.1), 'behind the desk': (3.5, 2.1), 'the slips': (5.7, 1.4), 'the range': (9.9, 1.6), 'the cell': (12.0, 1.6), 'the table': (9.6, 6.0), 'lost property': (2.4, 6.7), 'the bench': (8.0, 1.2), 'the chair': (11.75, 5.65), 'the wheel': (13.3, 6.9), 'the stair': (1.3, 1.7)}
WALLS = ((10.9, 0, 11.12, 2.1),)
GLOW = [(9.8, 1.0, 34, 130, (255, 150, 76), .7), (2.35, 4.36, 58, 185, (255, 206, 130), .82), (12.45, 0, 54, 120, (255, 200, 122), .6), (7.5, 5.4, 0, 300, (214, 180, 148), .3)]
EXTRA = "home:{dunn:[3.5,5.1],wes:[7.8,6.1]},seat:{dn_bench:{f:'S',at:[-.42,.42],lift:2},dn_chair:{f:'S',lift:2}},\n  when:[['dn_desk','dn_desk_clear',()=>typeof cp3Ch==='function'&&cp3Ch()>=4&&cp3Ch()!==12]]"
