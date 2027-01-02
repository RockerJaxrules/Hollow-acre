"""hale_f.py: the parsonage from inside. Pastor Hale and his sister Ida have shared it since their mother died: his half is books and a desk, hers is the kitchen, and the harmonium is
hers wherever it stands. Warm, worn, everything in its place; one plate is always missing from the dresser.

16 paces by 8. roomkit_f.py gives the beam, the side walls, the papered and the boarded wall, the floor's boards and tiles; every piece is drawn here by itself. Light from the upper
left; by night a lamp on his desk, a lamp over her table, candles at the harmonium and what's left of the fire in the bread oven, each its own pool.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#3a2318', '#6a452e', '#875b3c', '#a3724c', '#c09066']                                   # the parlour's boards, waxed on Saturdays
FLOORC = '#7c5238'
TIL = ['#4a2a24', '#74473a', '#8c5a47', '#9f6c55', '#bc8c70']                                   # the kitchen's tiles
PPR = ['#46606c', '#5c7a84', '#739399', '#87a6a8', '#a8c2bc']                              # his mother's paper, blue once
CRW = ['#8f7c5c', '#bfa983', '#dccaa2', '#ebddba', '#f8f0d8']                                   # the kitchen's boards, cream
WHT = ['#8d8474', '#bdb39c', '#ded5be', '#f1ead6', '#fffcee']                                   # painted white
OAK = ['#2b1a12', '#4a2e1e', '#6b442b', '#8d5e3b', '#b08153', '#d2a876']                        # his furniture: old oak
ROS = ['#2a1210', '#4c211a', '#713528', '#96503a', '#bb7552', '#dba27a']                        # the harmonium
PIN = ['#4a3020', '#855c38', '#b58350', '#d6a870', '#ecca94', '#fae6be']                        # pine, scrubbed white with sand
TEA = ['#1f3a3e', '#335a5e', '#4c7a7c', '#6d9b98', '#98bfb4', '#cbe0d0']                        # the dresser's paint
BRK = ['#3c1f1c', '#6a322a', '#8a4636', '#a65c46', '#c07c5e']
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']
PAP = ['#a89a78', '#cdbf98', '#e6dab6', '#f8f0d8']
CPR = ['#5a2616', '#96461f', '#c8703a', '#e89c5c', '#ffd09a']
FIR = ['#6a1c14', '#b03418', '#e8602a', '#ff9a3c', '#ffd470', '#fff4c4']
LOF = ['#5a2c12', '#95551f', '#c07c34', '#dfa454', '#f6cf88']
WP, DP, DOOR, WIN = 16, 8, 8, (4.0, 11.45)


def flame(c, x, y, lit=True):
    """a candle's: x its middle, y the wick's foot"""
    if lit:
        c.r(x - 2, y - 5, x + 2, y - 1, FIR[3]); c.r(x - 1, y - 8, x + 1, y - 1, FIR[4]); c.px(x, y - 9, FIR[3]); c.r(x, y - 5, x, y - 1, '#fffbe6')
    else:
        c.r(x, y - 2, x, y - 1, OUT)


def loaf(c, x, y, v=0):
    """one of hers. x, y: its left foot. 0: a round one with a cross cut in it, 1: a long one, slashed. 15 px wide"""
    k = ell(c.w, c.h, x + 7, y - 3.4, 7.8, 5.2) & rect(c.w, c.h, 0, 0, c.w - 1, y) if v == 0 else ell(c.w, c.h, x + 7, y - 3, 8.2, 4.4) & rect(c.w, c.h, 0, 0, c.w - 1, y)
    ys, xs = grid(c.w, c.h)
    c.on(k, OUT); j = k & ~edge(k); c.on(j, LOF[2]); c.on(j & (ys < y - 4), LOF[3]); c.on(j & (ys > y - 3), LOF[1]); c.on(j & (xs > x + 11), LOF[1]); c.on(j & (xs < x + 6) & (ys < y - 5), LOF[4])
    if v == 0:
        c.r(x + 4, y - 5, x + 9, y - 5, LOF[4]); c.r(x + 7, y - 7, x + 7, y - 3, LOF[4]); c.px(x + 8, y - 4, LOF[0]); c.px(x + 10, y - 5, LOF[0])
    else:
        for q in (3, 6, 9):
            c.r(x + q, y - 5, x + q + 1, y - 4, LOF[4]); c.px(x + q + 2, y - 3, LOF[0])


# ---------------------------------------------------------------- her kitchen
def chimney(fire=0):
    """the kitchen chimney, brick, whitewashed over the shelf. On the left the range, black and cold since spring, a copper pot and a kettle scrubbed for nothing; on the right the bread
    oven, the one whose little door shows outside: that is where she bakes. Canvas 116 x 146, foot (58, 138)"""
    w, h, F = 116, 146, 138
    c = Cv(w, h)
    ys, xs = grid(w, h)
    k = rect(w, h, 7, 13, 108, F - 5); c.on(k, OUT); j = k & ~edge(k); c.on(j, BRK[2])
    for r, y in enumerate(range(58, F - 5, 6)):                                                               # bricks under the shelf, each its own red
        for q, x in enumerate(range(8 - (r % 2) * 7, 108, 14)):
            t = (BRK[2], BRK[3], BRK[2], M(BRK[2], BRK[1], .5), BRK[3], '#8a5a4a')[(r * 5 + q * 7 + r * q) % 6]
            c.on(rect(w, h, max(8, x), y, x + 12, y + 4) & j, t); c.on(rect(w, h, max(8, x), y, x + 12, y) & j, M(t, BRK[4], .5)); c.on(rect(w, h, x + 13, y, x + 13, y + 5) & j, BRK[1])
        c.on(rect(w, h, 8, y + 5, 107, y + 5) & j, BRK[1])
    c.on(j & (ys < 52), WHT[2]); c.on(j & (ys < 52) & (xs < 11), WHT[3]); c.on(j & (ys < 52) & (xs > 103), WHT[1]); c.on(j & (ys < 19), WHT[1])                                    # limewash over it, brick ghosting through
    for r, y in enumerate(range(19, 50, 6)):
        c.on(rect(w, h, 8, y + 5, 107, y + 5) & j, WHT[1])
        for q, x in enumerate(range(8 - (r % 2) * 7, 108, 14)):
            c.on(rect(w, h, x + 13, y, x + 13, y + 5) & j, WHT[1]); c.on(rect(w, h, max(9, x), y, x + 12, y) & j, WHT[3]); u = abs(x + 6 - 40) - (5 - r) * 3; v = M(WHT[1], IRN[3], .22) if u < 6 else M(WHT[2], WHT[1], .8) if u < 16 else None      # the range has smoked up it, brick by brick
            if v:
                c.on(rect(w, h, max(9, x), y, x + 12, y + 4) & j, v); c.on(rect(w, h, max(9, x), y, x + 12, y) & j, M(v, WHT[3], .4))
    c.on(j & (ys > 56) & (xs > 104), BRK[1])
    # the shelf: an old beam; candlestick, two tins, a jug with a spoon, the good clock's empty place left free of dust
    c.r(1, 49, 114, 57, OUT); c.r(2, 50, 113, 56, OAK[3]); c.r(2, 50, 113, 51, OAK[5]); c.r(2, 55, 113, 56, OAK[1]); c.r(18, 53, 36, 53, OAK[2]); c.r(66, 53, 90, 53, OAK[2]); c.r(8, 58, 107, 59, BRK[0])
    c.r(12, 45, 22, 50, OUT); c.r(13, 46, 21, 49, BRS[2]); c.r(13, 46, 17, 46, BRS[3]); c.r(15, 31, 19, 46, OUT); c.r(16, 32, 18, 45, PAP[3]); c.r(18, 34, 18, 45, PAP[1]); flame(c, 17, 32, bool(fire))
    for (x, n, t, q) in ((29, 12, 33, RED_), (43, 11, 37, TEA)):
        c.r(x, t, x + n, 50, OUT); c.r(x + 1, t + 1, x + n - 1, 49, q[2]); c.r(x + 1, t + 1, x + 2, 49, q[4]); c.r(x + n - 1, t + 1, x + n - 1, 49, q[1]); c.r(x + 1, t + 4, x + n - 1, t + 4, q[0]); c.r(x + 1, t + 1, x + n - 1, t + 1, q[4]); c.r(x + 3, t + 7, x + n - 2, t + 10, PAP[2])
    c.on(ell(w, h, 95, 42, 6.8, 7.6) & (ys < 50), OUT); c.on(ell(w, h, 95, 42, 5.6, 6.4) & (ys < 49), '#c8bfa4'); c.on(ell(w, h, 93, 41, 3, 5) & (ys < 48), '#efe7cf'); c.r(90, 41, 100, 42, '#4c6c94'); c.r(90, 32, 100, 36, OUT); c.r(91, 33, 99, 35, '#e4dabf'); c.r(96, 22, 98, 33, OUT); c.r(97, 23, 97, 33, PIN[3]); c.r(95, 19, 99, 24, OUT); c.r(96, 20, 98, 23, PIN[4]); c.r(101, 37, 104, 45, OUT); c.r(101, 39, 102, 43, WHT[2])
    # the range's opening, a stone lintel over it
    c.r(12, 62, 66, F - 5, OUT); c.r(13, 71, 65, F - 5, '#17121a'); c.r(12, 62, 66, 70, OUT); c.r(13, 63, 65, 69, '#9a948a'); c.r(13, 63, 65, 63, '#c8c2b2'); c.r(13, 69, 65, 69, '#6c675f'); c.r(31, 64, 31, 69, '#6c675f'); c.r(50, 64, 50, 69, '#6c675f')
    c.r(13, 71, 65, 80, '#231c22')
    c.r(43, 71, 48, 93, OUT); c.r(44, 71, 45, 93, IRN[2]); c.r(46, 71, 47, 93, IRN[1])                                     # its pipe
    c.r(14, 92, 64, F - 2, OUT); c.r(15, 99, 63, F - 7, IRN[1]); c.r(13, 91, 65, 98, OUT); c.r(14, 92, 64, 97, IRN[2]); c.r(14, 92, 64, 93, IRN[4]); c.r(14, 97, 64, 97, IRN[0])                                          # hotplate
    for (a, b, y, e) in ((17, 34, 102, 123), (38, 61, 102, 118)):                                                  # firebox and oven, a nickel rim, little hinges
        c.r(a, y, b, e, OUT); c.r(a + 1, y + 1, b - 1, e - 1, IRN[2]); c.r(a + 1, y + 1, b - 1, y + 1, IRN[4]); c.r(a + 1, y + 1, a + 1, e - 1, IRN[3]); c.r(a + 3, y + 4, b - 3, e - 3, IRN[1]); c.r(a + 3, e - 3, b - 3, e - 3, IRN[3])
    for x in (21, 25, 29):
        c.r(x, 107, x + 1, 118, '#0d0c12')
    c.r(32, 111, 36, 113, OUT); c.r(33, 112, 35, 112, BRS[3]); c.r(44, 109, 55, 112, OUT); c.r(45, 110, 54, 111, BRS[2]); c.r(45, 110, 54, 110, BRS[3]); c.r(38, 121, 61, 128, OUT); c.r(39, 122, 60, 127, IRN[2]); c.r(39, 122, 60, 122, IRN[4]); disc(c, 49.5, 124.6, 1.3, 1, BRS[2])
    c.r(15, 125, 36, 126, IRN[3]); c.r(12, 127 + 2, 66, F, OUT); c.r(13, 130, 65, F - 1, IRN[1]); c.r(13, 130, 65, 130, IRN[3])
    for x in (16, 57):
        c.r(x, F - 6, x + 5, F, OUT); c.r(x + 1, F - 5, x + 4, F - 1, IRN[3])
    # the copper pot, bright inside and out, and a kettle
    c.r(18, 78, 40, 91, OUT); c.r(19, 79, 39, 90, CPR[2]); c.r(19, 79, 22, 90, CPR[3]); c.r(20, 80, 20, 88, CPR[4]); c.r(36, 79, 39, 90, CPR[1]); c.r(19, 89, 39, 90, CPR[1]); c.on(ell(w, h, 29, 78, 12, 3.4), OUT); c.on(ell(w, h, 29, 78, 11, 2.4), CPR[4]); c.on(ell(w, h, 29, 78.4, 9, 1.6), CPR[1]); c.r(14, 81, 18, 84, OUT); c.r(15, 82, 18, 83, IRN[4]); c.r(40, 81, 44, 84, OUT); c.r(40, 82, 43, 83, IRN[4])
    k = ell(w, h, 57, 88, 6.6, 6) & (ys < 92); c.on(k, OUT); k = ell(w, h, 57, 88, 5.4, 4.8) & (ys < 91); c.on(k, '#a8b4b8'); c.on(k & (xs < 56) & (ys < 89), '#e4ece8'); c.on(k & (xs > 59), '#76848c'); c.r(55, 80, 59, 83, OUT); c.r(56, 81, 58, 82, '#c4ccca'); c.r(50, 84, 53, 86, OUT); c.px(51, 85, IRN[4]); m = np.abs(np.hypot((xs - 57) / 5.4, (ys - 82) / 6.) - 1) < .14; c.on(m & (ys < 82), OUT)
    # the bread oven: an arch of bricks on end, an iron door standing open, what's left of the morning's fire
    a = (ell(w, h, 87, 94, 18.4, 17) & (ys < 95)) | rect(w, h, 69, 94, 105, 106); b = (ell(w, h, 87, 95, 13, 11.6) & (ys < 96)) | rect(w, h, 74, 95, 100, 105)
    c.on(a, OUT); r = a & ~edge(a) & ~b; t = np.arctan2(ys - 95, xs - 87); c.on(r, BRK[3]); c.on(r & (xs < 87) & (ys < 88), BRK[4]); c.on(r & (ys < 95) & (np.abs((t * 5.8) % 1.5 - .75) < .13), OUT); c.on(r & (ys >= 95) & ((ys - 95) % 6 == 0), OUT)
    c.on(b, OUT); i = b & ~edge(b); c.on(i, '#2a1518' if fire else '#1c1218'); c.on(i & ell(w, h, 87, 105, 12, 9), '#7a2a1c' if fire else '#4a1e1a'); c.on(i & ell(w, h, 87, 106, 9, 5.4), '#c8481e' if fire else '#8a3018')
    for (x, y, q) in ((80, 103, 3), (84, 102, 4), (88, 103, 3), (92, 102, 4), (82, 104, 2), (95, 103, 2), (86, 104, 5)):
        c.r(x, y, x + 2, y + 1, FIR[q if fire else max(1, q - 1)])
    c.r(66, 104, 108, 110, OUT); c.r(67, 105, 107, 109, '#9a948a'); c.r(67, 105, 107, 105, '#c8c2b2'); c.r(67, 109, 107, 109, '#6c675f')                                     # its sill, a stone; a loaf just out
    c.r(98, 78, 106, 104, OUT); c.r(99, 79, 105, 103, IRN[2]); c.r(99, 79, 105, 79, IRN[4]); c.r(99, 79, 99, 103, IRN[4]); c.r(101, 88, 104, 89, OUT); c.r(101, 88, 103, 88, BRS[3]); c.r(97, 82, 100, 84, IRN[3]); c.r(97, 98, 100, 100, IRN[3])
    loaf(c, 70, 105, 0)
    # the wood for it, under
    c.r(72, 113, 104, F - 5, OUT); c.r(73, 114, 103, F - 6, '#17121a')
    for (x, y, r, q) in ((77, 128, 4, 3), (86, 128, 4.4, 4), (95, 128, 4, 3), (100, 122, 3.2, 2), (82, 121, 3.6, 4), (91, 120, 3.8, 3)):
        disc(c, x, y, r, r, OAK[q]); disc(c, x - .4, y - .4, r - 1.8, r - 1.8, OAK[min(5, q + 1)], None); c.px(int(x), int(y), OAK[1])
    # the peel, leant in the corner; a hearth of the same stone
    c.r(3, F - 6, 112, F, OUT); c.r(4, F - 5, 111, F - 1, '#8a847a'); c.r(4, F - 5, 111, F - 5, '#bcb6a6'); c.r(40, F - 4, 40, F - 1, '#5c5750'); c.r(78, F - 4, 78, F - 1, '#5c5750')
    if fire:
        c.r(76, F - 4, 100, F - 4, '#d08a5a')
    return c


RED_ = ['#5a1c1a', '#8f3028', '#b84a38', '#d4694e', '#eea07c', '#f8cdb0']


def dresser():
    """the dresser: her mother's blue plates, nine where there were ten. The gap is on the middle shelf and nobody has closed it up. Canvas 86 x 118, foot (43, 110)"""
    w, h, F = 86, 118, 110
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # the back of the shelves, painted, tongue and groove
    c.r(8, 8, 77, 64, OUT); c.r(9, 9, 76, 63, TEA[1])
    for x in range(14, 77, 8):
        c.r(x, 9, x, 63, TEA[0])
    k = poly(w, h, [(3, 9), (6, 2), (79, 2), (82, 9)]); c.on(k, OUT); c.on(k & ~edge(k), TEA[3]); c.r(7, 3, 78, 3, TEA[5]); c.r(5, 7, 80, 7, TEA[2])
    for x in range(12, 76, 9):                                                                                # a cut edge under the cornice
        c.on(ell(w, h, x + 1, 10, 4.4, 3.4) & (ys > 9), OUT); c.on(ell(w, h, x + 1, 10, 3.4, 2.4) & (ys > 9), TEA[3])
    c.r(5, 9, 9, 64, OUT); c.r(6, 10, 8, 64, TEA[3]); c.r(6, 10, 6, 64, TEA[5]); c.r(76, 9, 80, 64, OUT); c.r(77, 10, 79, 64, TEA[2])
    def plate(x, y, r, v=0):
        c.on(ell(w, h, x, y, r + 1.2, r + 1.2), OUT); c.on(ell(w, h, x, y, r + .2, r + .2), '#e8ecec'); q = np.hypot(xs - x, ys - y); c.on((q < r + .2) & (q > r - 1.4) & ((xs + ys) % 2 == 0), '#4a72a4'); c.on((q < r + .2) & (xs - x + ys - y > r * .8), '#a8b8c8')
        c.on(q < r * .45, '#7c9cc0'); c.px(int(x) - 1, int(y) - 1, '#ffffff'); c.px(int(x) - int(r * .6), int(y) - int(r * .6), '#ffffff')
    for y, L, r in ((28, (15, 28, 41, 54, 68), 5.6), (47, (16, 30, None, 57, 69), 5.2)):
        for i, x in enumerate(L):
            if x is not None:
                plate(x + (i == 1), y - r - 1.4, r)
        c.r(9, y, 76, y + 4, OUT); c.r(10, y + 1, 75, y + 3, TEA[3]); c.r(10, y + 1, 75, y + 1, TEA[5]); c.r(9, y + 5, 76, y + 5, TEA[0])
    for i, x in enumerate((13, 25, 38, 51, 64)):                                                               # cups on hooks, one a stranger
        q = ('#e8ecec', '#a8b8c8', '#4a72a4') if i != 3 else ('#e4b050', '#b07c2c', '#7a4a1c')
        c.r(x + 3, 52, x + 3, 54, BRS[2]); c.r(x, 54, x + 7, 60, OUT); c.r(x + 1, 55, x + 6, 59, q[0]); c.r(x + 6, 55, x + 6, 59, q[1]); c.r(x + 1, 57, x + 6, 57, q[2]); c.r(x + 8, 55, x + 9, 58, OUT); c.px(x + 8, 56, q[1])
    # the board, a bowl of eggs, a loaf under a cloth, a toast rack with letters in it
    k = poly(w, h, [(5, 62), (80, 62), (83, 72), (2, 72)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PIN[3]); c.on(j & (ys < 65), PIN[1]); c.on(j & (ys > 69), PIN[2]); c.r(28, 68, 44, 68, PIN[2]); c.r(2, 71, 83, 75, OUT); c.r(3, 72, 82, 74, PIN[3]); c.r(3, 72, 82, 72, PIN[5]); c.r(3, 74, 82, 74, PIN[1])
    k = ell(w, h, 18, 62, 9.4, 8) & (ys > 61); c.on(k, OUT); k = ell(w, h, 18, 62, 8.2, 6.8) & (ys > 62); c.on(k, '#d8b468'); c.on(k & (xs < 15), '#f0d898'); c.on(k & (xs > 22), '#a07c3c'); c.r(10, 65, 26, 65, '#f8f0dc')
    for (x, q) in ((13, '#c88c60'), (18, '#ecdcc0'), (23, '#b87a50')):
        c.on(ell(w, h, x, 60, 3.4, 3), OUT); c.on(ell(w, h, x, 60, 2.4, 2), q); c.px(x - 1, 59, '#fff0dc')
    c.r(9, 61, 27, 63, OUT); c.r(10, 62, 26, 62, '#f0d898')
    c.on(ell(w, h, 46, 66, 9, 5.4) & (ys < 71), OUT); c.on(ell(w, h, 46, 66, 7.8, 4.2) & (ys < 70), WHT[3]); c.on(ell(w, h, 46, 66, 7.8, 4.2) & (ys < 70) & ((xs % 5 == 0) | (ys % 4 == 1)), '#c86a5c'); c.r(37, 69, 55, 70, OUT)
    for x in (62, 66, 70, 74):
        c.r(x, 60, x, 70, IRN[3])
    c.r(61, 69, 76, 71, OUT); c.r(63, 58, 65, 68, PAP[3]); c.r(63, 58, 63, 68, OUT); c.r(67, 60, 69, 68, PAP[2]); c.r(71, 57, 73, 68, '#c4d0d4'); c.r(71, 57, 73, 57, OUT); c.r(63, 57, 65, 57, OUT); c.r(67, 59, 69, 59, OUT)
    # two drawers and two doors, each worn where a hand goes; a cloth over the left one's knob
    c.r(5, 75, 80, F - 3, OUT); c.r(6, 76, 79, F - 4, TEA[2]); c.r(6, 76, 7, F - 4, TEA[4]); c.r(78, 76, 79, F - 4, TEA[1])
    for (a, b) in ((9, 41), (44, 76)):
        c.r(a, 77, b, 85, OUT); c.r(a + 1, 78, b - 1, 84, TEA[3]); c.r(a + 1, 78, b - 1, 78, TEA[4]); c.r(a + 1, 84, b - 1, 84, TEA[1]); disc(c, (a + b) / 2., 81, 1.8, 1.6, PIN[4]); c.r(a + 8, 82, a + 13, 82, TEA[2])
        c.r(a, 87, b, F - 5, OUT); c.r(a + 1, 88, b - 1, F - 6, TEA[3]); c.r(a + 1, 88, b - 1, 88, TEA[4]); c.r(a + 1, 88, a + 1, F - 6, TEA[4]); c.r(a + 5, 91, b - 5, F - 9, TEA[1]); c.r(a + 6, 92, b - 5, F - 9, TEA[2]); c.r(a + 6, F - 9, b - 5, F - 9, TEA[4])
    disc(c, 38, 96, 1.6, 1.6, PIN[4]); disc(c, 47, 96, 1.6, 1.6, PIN[4])
    c.r(60, 82, 72, 101, OUT); c.r(61, 83, 71, 100, WHT[3]); c.r(61, 83, 62, 100, WHT[4]); c.r(70, 83, 71, 100, WHT[1]); c.r(66, 84, 66, 99, WHT[1]); c.r(61, 94, 71, 95, '#c0584a'); c.r(61, 97, 71, 97, '#c0584a')
    for x in (6, 70):
        c.r(x, F - 5, x + 9, F, OUT); c.r(x + 1, F - 4, x + 8, F - 1, TEA[2]); c.r(x + 1, F - 4, x + 8, F - 4, TEA[4])
    c.r(16, F - 4, 69, F - 2, '#1c1412')
    return c


def sink():
    """the stone sink on its brick legs, a green pump, a checked curtain over the buckets. Canvas 70 x 78, foot (35, 70)"""
    w, h, F = 70, 78, 70
    c = Cv(w, h)
    ys, xs = grid(w, h)
    S_ = ['#6a6860', '#96938a', '#bcb8ac', '#dcd8ca', '#f4f0e2']
    for x in (6, 52):
        c.r(x, 44, x + 11, F, OUT); c.r(x + 1, 45, x + 10, F - 1, BRK[1])
        for r, y in enumerate(range(45, F - 1, 5)):
            for q in ((0, 6) if r % 2 else (-3, 3, 9)):
                c.on(rect(w, h, x + 1 + max(0, q), y, x + min(10, q + 5), y + 3), BRK[(3, 2, 3)[(r + q) % 3]]); c.on(rect(w, h, x + 1 + max(0, q), y, x + min(10, q + 5), y), BRK[4])
    c.r(17, 44, 52, F - 4, OUT)                                                                              # the curtain, gathered, red and white
    f = np.sin((xs - 18) * .9)
    j = rect(w, h, 18, 45, 51, F - 6 + 0); c.on(j, WHT[3]); c.on(j & (((xs - 18) % 6 < 3) != ((ys - 45) % 6 < 3)), '#d07868'); c.on(j & ((xs - 18) % 6 < 3) & ((ys - 45) % 6 < 3), '#b04a3e'); c.on(j & ((xs - 18) % 11 == 0), '#7a3a34'); c.on(j & ((xs - 18) % 11 == 1), WHT[4]); c.on(j & (ys < 47), '#7a3a34')
    c.r(18, F - 5, 51, F - 4, '#1c1412')
    # the trough: its rim, its dark inside, water in it, a plate and a brush
    c.r(3, 33, 66, 46, OUT); c.r(4, 34, 65, 45, S_[2]); c.r(4, 34, 65, 34, S_[4]); c.r(4, 44, 65, 45, S_[1]); c.r(4, 34, 5, 45, S_[3]); c.r(64, 35, 65, 45, S_[1]); c.r(18, 38, 26, 38, S_[1]); c.r(44, 41, 50, 41, S_[1]); c.px(60, 37, S_[0])
    k = poly(w, h, [(8, 22), (61, 22), (66, 34), (3, 34)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, S_[3]); c.on(j & (ys < 24), S_[4])
    k = poly(w, h, [(12, 25), (47, 25), (49, 32), (10, 32)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#4c6a72'); c.on(j & (ys > 28), '#6d929a'); c.r(16, 30, 22, 30, '#b8d4d4'); c.r(31, 29, 35, 29, '#b8d4d4')
    c.on(ell(w, h, 34, 28.6, 6, 2.8), OUT); c.on(ell(w, h, 34, 28.6, 4.8, 1.8), '#f0f4f2'); c.r(32, 28, 36, 28, '#7c9cc0')
    c.r(52, 25, 61, 30, OUT); c.r(53, 26, 60, 29, '#e8c878'); c.r(53, 26, 60, 26, '#fbeab8'); c.r(53, 29, 60, 29, '#b8903c'); c.r(55, 27, 58, 27, '#c8a04c')                                                               # scrubbing brush
    # the pump
    c.r(20, 6, 28, 26, OUT); c.r(21, 7, 27, 25, '#3f6a52'); c.r(21, 7, 22, 25, '#7fae8c'); c.r(27, 7, 27, 25, '#27443a'); c.r(18, 4, 30, 8, OUT); c.r(19, 5, 29, 7, '#5c8a6c'); c.r(19, 5, 29, 5, '#a4ccac'); c.r(21, 1, 27, 4, OUT); c.r(22, 2, 26, 4, '#5c8a6c'); c.r(28, 12, 36, 16, OUT); c.r(28, 13, 35, 15, '#3f6a52'); c.r(28, 13, 35, 13, '#7fae8c'); c.r(33, 15, 36, 20, OUT); c.r(34, 15, 35, 19, '#3f6a52'); c.px(34, 23, '#d8ecec')
    bar(c, (19, 5), (9, 17), 2, '#3f6a52', '#7fae8c'); c.r(6, 16, 12, 20, OUT); c.r(7, 17, 11, 19, PIN[3]); c.r(7, 17, 11, 17, PIN[5]); c.r(20, 20, 28, 22, OUT); c.r(21, 21, 27, 21, '#7fae8c')
    c.r(57, 34, 64, 50, OUT); c.r(58, 34, 63, 49, WHT[3]); c.r(58, 34, 58, 49, WHT[4]); c.r(63, 34, 63, 49, WHT[1]); c.r(60, 36, 60, 48, WHT[1]); c.r(58, 45, 63, 46, '#4a72a4')                                  # a cloth over the rim
    return c


def worktable():
    """her baking table: a top scrubbed hollow, clear in the middle where the dough goes, flour in the grain; the yellow bowl, the pin, a salt pig. Canvas 114 x 74, foot (57, 66)"""
    w, h, F = 114, 74, 66
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (9, 97):                                                                                        # turned legs
        c.r(x, 44, x + 7, 50, OUT); c.r(x + 1, 45, x + 6, 50, PIN[2]); c.r(x + 1, 45, x + 1, 50, PIN[4])
        c.r(x + 1, 50, x + 6, F, OUT); c.r(x + 2, 50, x + 5, F - 1, PIN[2]); c.r(x + 2, 50, x + 2, F - 1, PIN[4])
        for y, r in ((51, 2), (53, 4), (55, 3), (57, 3), (59, 3), (61, 2), (63, 3), (65, 2)):
            c.r(x + 3 - r, y, x + 4 + r, y + 1, OUT); c.r(x + 4 - r, y, x + 3 + r, y + 1, PIN[2]); c.r(x + 4 - r, y, x + 4 - r + (r > 2), y + 1, PIN[4]); c.r(x + 3 + r, y, x + 3 + r, y + 1, PIN[1])
        c.r(x + 1, F, x + 6, F, OUT)
    c.r(17, 57, 96, 60, OUT); c.r(17, 58, 96, 59, PIN[1]); c.r(17, 58, 96, 58, PIN[3])                                 # a rail, trodden thin in the middle
    c.r(12, 40, 101, 51, OUT); c.r(13, 41, 100, 50, PIN[2]); c.r(13, 41, 100, 41, PIN[1]); c.r(13, 50, 100, 50, PIN[1]); c.r(20, 46, 34, 46, PIN[1]); c.r(78, 44, 92, 44, PIN[1])
    c.r(41, 41, 72, 50, OUT); c.r(42, 42, 71, 49, PIN[3]); c.r(42, 42, 71, 42, PIN[5]); c.r(42, 49, 71, 49, PIN[1]); disc(c, 56.5, 45.6, 2, 1.8, PIN[4]); c.r(47, 47, 51, 47, PIN[2])                       # the drawer; a corner of cloth shut in it
    k = poly(w, h, [(8, 20), (105, 20), (111, 37), (2, 37)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PIN[4]); c.on(j & (ys == 21), PIN[5]); c.on(j & ((ys == 26) | (ys == 32)), PIN[3]); c.on(j & (ys > 34), PIN[3])
    for (x, y, n) in ((12, 24, 9), (22, 34, 12), (70, 23, 13), (88, 34, 10), (74, 29, 6), (44, 23, 8)):
        c.r(x, y, x + n, y, PIN[3])
    c.r(2, 36, 111, 41, OUT); c.r(3, 37, 110, 40, PIN[3]); c.r(3, 37, 110, 37, PIN[5]); c.r(3, 40, 110, 40, PIN[1]); c.r(34, 39, 52, 39, PIN[2])
    a_ = np.arctan2(ys - 28.4, xs - 57); m = np.hypot((xs - 57) / 23., (ys - 28.4) / 6.4) < 1 + .1 * np.sin(a_ * 5) + .07 * np.sin(a_ * 9 + 1); c.on(m & j, PIN[5]); m = np.hypot((xs - 55) / 17., (ys - 28) / 4.4) < 1 + .12 * np.sin(a_ * 4 + 2); c.on(m & j, '#fffaf0')
    for (x, y) in ((31, 25), (33, 31), (82, 27), (78, 22), (36, 34), (70, 35)):                                    # flour
        c.r(x, y, x + 1, y, '#fffaf0')
    k = ell(w, h, 22, 22, 12.4, 10.4) & (ys > 20); c.on(k, OUT); i = ell(w, h, 22, 22, 11.2, 9.2) & (ys > 20); c.on(i, '#d8a848'); c.on(i & (xs < 17), '#f2d080'); c.on(i & (xs > 28), '#a87828'); c.on(i & ((ys == 25) | (ys == 27)), '#fbf2dc'); c.on(ell(w, h, 22, 20, 13, 4.4), OUT); c.on(ell(w, h, 22, 20, 11.8, 3.2), '#f2d080'); c.on(ell(w, h, 22, 20.4, 9.6, 2.2), '#8a5e20'); c.on(ell(w, h, 21, 21, 7, 1.6), WHT[3])                   # the bowl
    bar(c, (27, 19), (34, 8), 2, PIN[3], PIN[5])
    c.on(poly(w, h, [(79, 32), (99, 25), (101, 29), (81, 36)]), OUT); c.on(poly(w, h, [(80, 32), (98, 26), (100, 28), (82, 35)]), OAK[3]); [c.r(83 + t * 2, 32 - (t * 2) // 3, 84 + t * 2, 32 - (t * 2) // 3, OAK[5]) for t in range(8)]; [c.r(83 + t * 2, 34 - (t * 2) // 3, 84 + t * 2, 34 - (t * 2) // 3, OAK[2]) for t in range(8)]; c.r(75, 34, 80, 37, OUT); c.r(76, 35, 79, 36, OAK[2]); c.r(100, 24, 105, 27, OUT); c.r(101, 25, 104, 26, OAK[2])      # the pin
    c.r(86, 9, 97, 24, OUT); c.r(87, 10, 96, 23, '#b8bcb0'); c.r(87, 10, 89, 23, '#e4e6d8'); c.r(95, 10, 96, 23, '#7c8078'); c.r(87, 13, 96, 13, '#4a72a4'); c.r(85, 6, 98, 10, OUT); c.r(86, 7, 97, 9, PIN[3]); c.r(86, 7, 97, 7, PIN[5]); c.r(90, 3, 93, 6, OUT); c.r(91, 4, 92, 6, PIN[4])                  # flour jar, wooden lid
    return c


def rack(n=9):
    """the bread rack: five slatted shelves in a frame that has never stood quite square, room for twelve. n: how many are on it. Canvas 70 x 100, foot (35, 92)"""
    w, h, F = 70, 100, 92
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(9, 12, 60, F - 8, '#3a2620')                                                                          # its own dark
    for x in (18, 34, 50):
        c.r(x, 12, x + 2, F - 8, '#54382a')
    N = 0
    for r in range(4):                                                                                       # filled from the bottom up
        y = 72 - r * 18
        c.r(7, y, 62, y + 5, OUT); c.r(8, y + 1, 61, y + 4, PIN[2]); c.r(8, y + 1, 61, y + 1, PIN[4]); c.r(8, y + 4, 61, y + 4, PIN[1])
        for x in range(12, 60, 7):
            c.r(x, y + 1, x, y + 4, PIN[1])
        for q in range(3):
            if N < n and (r * 2 + q) % 5 == 3:                                                                # a round one, crossed
                u = 18 + q * 16; k = ell(w, h, u, y - 3, 7, 7) & (ys < y); c.on(k, OUT); j = k & ~edge(k); c.on(j, LOF[2]); c.on(j & (xs < u) & (ys < y - 3), LOF[4]); c.on(j & (ys > y - 3), LOF[1]); c.r(u - 3, y - 6, u + 3, y - 6, LOF[5] if len(LOF) > 5 else LOF[4]); c.r(u, y - 8, u, y - 4, LOF[5] if len(LOF) > 5 else LOF[4])
            elif N < n:
                loaf(c, 11 + q * 16 + (r + q) % 2, y, (r * 2 + q) % 3 == 1)
            elif n == 9 and q:                                                                               # its top shelf: the tins, washed
                u = 12 + q * 16; c.on(poly(w, h, [(u - 1, y - 7), (u + 13, y - 7), (u + 11, y), (u + 1, y)]), OUT); c.on(poly(w, h, [(u + 1, y - 5), (u + 11, y - 5), (u + 10, y - 1), (u + 2, y - 1)]), IRN[4]); c.r(u, y - 6, u + 12, y - 6, IRN[5]); c.r(u + 9, y - 5, u + 10, y - 1, IRN[3])
            N += 1
    c.r(6, F - 12, 63, F - 8, OUT); c.r(7, F - 11, 62, F - 9, PIN[2]); c.r(7, F - 11, 62, F - 11, PIN[4])
    for (x, q) in ((4, 0), (59, 1)):
        c.r(x, 4, x + 6, F, OUT); c.r(x + 1, 5, x + 5, F - 1, PIN[3 - q]); c.r(x + 1, 5, x + 1, F - 1, PIN[5 - q]); c.r(x + 5, 5, x + 5, F - 1, PIN[1]); disc(c, x + 3, 4, 2.4, 2, PIN[4]); c.px(x + 2, 3, PIN[5])
        for y in (21, 39, 57, 75):
            c.r(x + 3, y, x + 3, y + 1, PIN[1])
    c.r(4, 8, 65, 12, OUT); c.r(5, 9, 64, 11, PIN[3]); c.r(5, 9, 64, 9, PIN[5])
    c.r(20, 8, 33, 19, OUT); c.r(21, 8, 32, 18, WHT[3]); c.r(21, 8, 22, 18, WHT[4]); c.r(27, 9, 27, 17, WHT[1]); c.r(21, 15, 32, 16, '#c0584a')                                       # a cloth over the top rail
    return c


def supper(lit=False):
    """the supper table, laid for five by two people: a white cloth with a blue hem, ironed creases, asters in a jam jar, the lamp. Canvas 126 x 88, foot (63, 79)"""
    w, h, F = 126, 88, 79
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (19, 101):
        c.r(x, 56, x + 5, F, OUT); c.r(x + 1, 56, x + 4, F - 1, OAK[2]); c.r(x + 1, 56, x + 1, F - 1, OAK[4]); c.r(x - 1, F - 3, x + 6, F, OUT); c.r(x, F - 2, x + 5, F - 1, OAK[2]); c.r(x, F - 2, x + 2, F - 2, OAK[4])
    # the cloth's fall, scalloped by its folds
    for x in range(7, 119):
        y = 63 + int(round(1.7 * np.sin(x * .2) + .5 * np.sin(x * .47 + 1)))
        c.r(x, 46, x, y + 1, OUT); f = np.sin(x * .2 + .9)
        q = WHT[3] if f > .35 else WHT[1] if f < -.55 else WHT[2]
        c.r(x, 47, x, y, q); c.r(x, y - 5, x, y - 3, '#5a7ea6' if q != WHT[1] else '#3f5e84'); c.px(x, y - 1, '#5a7ea6' if x % 2 else q)
    c.r(7, 47, 7, 62, OUT); c.r(118, 47, 118, 62, OUT)
    k = poly(w, h, [(14, 24), (111, 24), (120, 47), (5, 47)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (ys < 27), WHT[4]); c.on(j & (xs < 26 - (ys - 24) * .4), WHT[4]); c.on(j & (np.abs(ys - 35) < .6), WHT[2]); c.on(j & (np.abs(xs - 62.5) < .6), WHT[2]); c.r(6, 46, 119, 47, WHT[2]); c.r(5, 48, 120, 48, WHT[1])
    # five places: a white plate, knife and fork, a folded napkin
    for i, (x, y) in enumerate(((36, 29), (91, 29), (25, 38), (102, 38), (64, 42))):
        c.r(x - 11, y - 3, x - 11, y + 2, IRN[2]); c.r(x - 12, y - 3, x - 12, y - 1, IRN[2]); c.px(x - 10, y - 3, IRN[2]); c.px(x - 10, y - 2, IRN[2]); c.r(x + 10, y - 3, x + 11, y, IRN[2]); c.r(x + 10, y, x + 10, y + 2, IRN[2])                    # a fork, a knife
        c.on(ell(w, h, x, y, 7.6, 3.6), '#5b6470'); c.on(ell(w, h, x, y - .4, 6.6, 2.8), '#f6f8f6'); c.on(ell(w, h, x, y - .2, 4.2, 1.5), '#ccd6da'); c.r(x - 4, y - 2, x - 1, y - 2, '#ffffff')
    # asters, and the lamp
    c.on(ell(w, h, 52, 40, 9, 2.6), WHT[1]); c.on(ell(w, h, 81, 40.6, 7, 2.2), WHT[1])
    c.r(75, 30, 82, 41, OUT); c.r(76, 31, 81, 40, '#9cb8bc'); c.r(76, 35, 81, 40, '#6c929c'); c.r(76, 31, 76, 39, '#e0f0ee')
    for (x, y, q) in ((74, 27, 0), (79, 24, 1), (84, 28, 0), (77, 29, 1), (82, 23, 0)):
        c.r(x + 1, y + 1, x + 1, y + 5, '#4c6e40'); c.on(ell(w, h, x, y, 3.4, 3), OUT); c.on(ell(w, h, x, y, 2.4, 2), ('#8a70a8', '#c48ab0')[q]); c.px(x - 1, y - 1, ('#c0a8d8', '#eec0d4')[q]); c.px(x, y, '#f0c85a')
    c.r(44, 36, 56, 40, OUT); c.r(45, 37, 55, 39, BRS[1]); c.r(45, 37, 50, 37, BRS[3]); c.on(ell(w, h, 50, 32, 6, 5.4), OUT); c.on(ell(w, h, 50, 32, 4.9, 4.2), BRS[2]); c.on(ell(w, h, 48.4, 31, 2, 2.4), BRS[3]); c.r(47, 25, 53, 28, OUT); c.r(48, 26, 52, 27, BRS[2])
    k = (ell(w, h, 50, 18, 6.6, 6.4) | rect(w, h, 47, 6, 53, 16)) & (ys < 26); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#ffe09a' if lit else '#b8c8c4'); c.on(j & (xs < 49), '#fff6d0' if lit else '#e0eeea'); c.r(49, 17, 51, 23, '#fffbe6' if lit else '#8a9a98'); lit and c.r(49, 20, 51, 23, FIR[3])
    if lit:
        c.on((edge(ell(w, h, 50, 39, 17, 5.4)) == 0) & ell(w, h, 50, 41, 15, 3.6) & (c.a[..., 0] > 200) & ((xs + ys) % 2 == 0), '#ffe9b0')
    return c


def chair(f='E'):
    """her kitchen chairs: elm, seven thin sticks in a hoop, a checked cushion tied on by its corners. f: which way it faces. Canvas 40 x 58, foot (20, 51)"""
    w, h, F = 40, 58, 51
    c = Cv(w, h)
    ys, xs = grid(w, h)
    E_ = ['#3a2016', '#6e4228', '#9c6640', '#c48e5e', '#e6bc8c']
    def cushion(k):
        c.on(k, OUT); j = k & ~edge(k); c.on(j, '#d07868'); c.on(j & ((xs // 2 + ys // 2) % 2 == 0), WHT[3]); c.on(j & (ys == ys[j].max()), '#b04a3e')
    if f in 'EW':                                                                                            # side on, looking right: the same hoop and sticks, seen along
        for (a, b, q) in (((12, 34), (8, F - 1), 1), ((26, 34), (30, F - 3), 1), ((15, 34), (13, F - 4), 0), ((24, 34), (25, F - 5), 0)):
            bar(c, a, b, 2, E_[q + 1], E_[q + 2])
        c.r(11, 44, 28, 46, OUT); c.r(12, 45, 27, 45, E_[2])
        v = np.clip((33 - ys) / 30., 0, 1.2); cx = 13 - 4.6 * v; q = np.sqrt(np.clip(1 - (v / 1.0) ** 3.4, 0, 1)) * 7.6; m = (np.abs(xs - cx) <= q) & (ys < 33) & (v <= 1); i = (np.abs(xs - cx) <= q - 3.4) & (ys < 33) & (v < .87)
        m &= ~i; c.on(m, OUT); j = m & ~edge(m); c.on(j, E_[2]); c.on(j & ((xs < cx) if f == 'E' else (xs > cx)), E_[3]); c.on(j & (v > .88), E_[3]); c.on(j & ~np.roll(j, 1 if f == 'E' else -1, 1) & ((xs < cx) if f == 'E' else (xs > cx)), E_[4])
        for s in (-2.6, .2, 3):
            for y in range(6, 33):
                x = int(round(13 - 4.6 * (33 - y) / 30. + s)); i[y, x] and c.px(x, y, E_[3] if s < 1 else E_[2])
        k = poly(w, h, [(9, 29), (30, 29), (32, 35), (8, 35)]); c.on(k, OUT); c.on(k & ~edge(k), E_[3]); c.r(9, 34, 31, 34, E_[1]); c.r(9, 33, 31, 33, E_[4])
        cushion(ell(w, h, 20.5, 28.4, 10.4, 3.4)); c.r(9, 30, 11, 38, OUT); c.r(10, 30, 11, 37, '#b04a3e')
        if f == 'W':
            c.a[:] = c.a[:, ::-1].copy()
    else:                                                                                                     # S: it faces us; N: we see its back
        front = f == 'S'
        def back():
            k = (ell(w, h, 19.5, 17, 13.4, 14.4) & (ys < 18)) | rect(w, h, 6, 17, 33, 32); i = (ell(w, h, 19.5, 17, 9.8, 11) & (ys < 18)) | rect(w, h, 10, 17, 29, 31)
            m = k & ~i; c.on(m, OUT); j = m & ~edge(m); c.on(j, E_[2]); c.on(j & (xs < 13), E_[3]); c.on(j & (ys < 6), E_[4]); c.on(j & (xs > 29), E_[1])
            for n, x in enumerate((12, 16, 20, 24)):
                t = 6 + (n in (0, 3)) * 3; c.r(x, t, x + 2, 32, OUT); c.r(x + 1, t, x + 1, 32, E_[3 if n < 2 else 2])
        front and back()
        for (a, b, q) in (((9, 34), (6, F - 1), 1), ((28, 34), (31, F - 1), 0), ((13, 34), (12, F - 5), 0), ((25, 34), (26, F - 5), 0)):
            bar(c, a, b, 2, E_[q + 1], E_[q + 2])
        c.r(8, 43, 31, 45, OUT); c.r(9, 44, 30, 44, E_[2])
        k = poly(w, h, [(8, 28), (31, 28), (34, 36), (5, 36)]); c.on(k, OUT); c.on(k & ~edge(k), E_[3]); c.r(6, 35, 33, 35, E_[1]); c.r(6, 34, 33, 34, E_[4]); cushion(ell(w, h, 19.5, 30.4, 12, 3.8))
        if not front:
            back(); c.r(9, 31, 11, 38, '#b04a3e'); c.r(28, 31, 30, 38, '#b04a3e'); c.r(9, 31, 9, 38, OUT); c.r(30, 31, 30, 38, OUT)
    return c


def harmonium(lit=False):
    """Ida's harmonium: rosewood, fretwork with red silk behind it, two rows of stops, bellows trodden bare; hymn sheets on every surface, pencilled all over. Canvas 92 x 88, foot (46, 80)"""
    w, h, F = 92, 88, 80
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(8, 24, 83, F - 3, OUT); c.r(9, 25, 82, F - 4, ROS[2]); c.r(9, 25, 11, F - 4, ROS[4]); c.r(80, 25, 82, F - 4, ROS[1]); c.r(5, F - 6, 86, F, OUT); c.r(6, F - 5, 85, F - 1, ROS[2]); c.r(6, F - 5, 85, F - 5, ROS[4])
    k = poly(w, h, [(9, 16), (82, 16), (86, 25), (5, 25)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ROS[4]); c.on(j & (ys < 18), ROS[5]); c.on(j & (ys > 22), ROS[2]); c.r(5, 24, 86, 27, OUT); c.r(6, 25, 85, 26, ROS[3]); c.r(6, 25, 85, 25, ROS[5])
    # fretwork, two panels, silk behind; the music desk between them
    for (a, b) in ((13, 31), (60, 78)):
        c.r(a, 29, b, 41, OUT); c.r(a + 1, 30, b - 1, 40, '#9a3a38'); m = rect(w, h, a + 1, 30, b - 1, 40); u, v = (xs - (a + b) / 2.), (ys - 35)
        c.on(m & ((np.abs(np.abs(u) - np.abs(v) * 1.2 - 2) < .9) | (np.abs(np.abs(u) + np.abs(v) - 8) < .8)), ROS[4]); c.on(m & (np.hypot(u, v) < 1.6), ROS[5])
    # stops
    c.r(9, 43, 82, 48, OUT); c.r(10, 44, 81, 47, ROS[1])
    for i, x in enumerate(range(15, 80, 7)):
        d = i in (2, 3, 7); c.on(ell(w, h, x + 1, 46 + d, 2.4, 2.4), OUT); c.on(ell(w, h, x + 1, 46 + d, 1.4, 1.4), PAP[3] if i != 5 else '#c0584a')
    # the keys, standing out over her knees
    k = poly(w, h, [(8, 49), (83, 49), (88, 58), (3, 58)]); c.on(k, OUT); c.on(k & ~edge(k), ROS[3]); c.r(3, 57, 88, 62, OUT); c.r(4, 58, 87, 61, ROS[2]); c.r(4, 58, 87, 58, ROS[4])
    m = poly(w, h, [(12, 49), (79, 49), (82, 57), (9, 57)]); c.on(m, OUT); m = m & ~edge(m); c.on(m, '#f6ecd0'); c.on(m & (ys > 55), '#c8b48a'); [c.r(x, 50, x, 56, '#a8926a') for x in range(15, 80, 4)]; [c.r(x - 1, 50, x + 1, 53, OUT) for i, x in enumerate(range(15, 80, 4)) if i % 7 in (0, 1, 3, 4, 5)]
    # under them: the knee board, two pedals in worn carpet
    c.r(13, 62, 78, F - 7, OUT); c.r(14, 63, 77, F - 8, ROS[1]); c.r(14, 63, 77, 63, ROS[0]); c.r(16, 65, 28, 71, ROS[2]); c.r(63, 65, 75, 71, ROS[2]); c.r(16, 65, 28, 65, ROS[3]); c.r(63, 65, 75, 65, ROS[3])
    for x in (32, 48):
        k = poly(w, h, [(x + 1, 64), (x + 11, 64), (x + 13, F - 3), (x - 1, F - 3)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ROS[4]); c.on(j & (ys < 67), ROS[2]); c.on(j & (ys % 3 == 0), ROS[2]); c.on(j & (ys % 3 == 1), ROS[5]); c.on(j & (ys > F - 6), BRS[2])
    # candle brackets
    for (x, s) in ((9, -1), (82, 1)):
        c.r(min(x, x + s * 5), 37, max(x, x + s * 5), 39, OUT); c.r(x + s * 6 - 3, 34, x + s * 6 + 3, 37, OUT); c.r(x + s * 6 - 2, 35, x + s * 6 + 2, 36, BRS[3]); c.r(x + s * 6 - 2, 22, x + s * 6 + 2, 34, OUT); c.r(x + s * 6 - 1, 23, x + s * 6 + 1, 33, PAP[3]); c.r(x + s * 6 + 1, 25, x + s * 6 + 1, 33, PAP[1]); flame(c, x + s * 6, 23, lit)
    # her sheets: on the desk, on top, sliding, one across the keys
    def sheet(P, sd=0):
        k = poly(w, h, P); c.on(k, OUT); j = k & ~edge(k); c.on(j, PAP[3]); y0 = ys[k].min(); c.on(j & ((ys - y0) % 4 == 2) & ((xs + sd) % 9 != 0), '#9a9488'); c.on(j & ((ys - y0) % 4 == 1) & ((xs * 3 + ys + sd) % 7 == 0), OUT)
        return j
    c.r(35, 38, 57, 41, OUT); c.r(36, 39, 56, 40, ROS[4]); a = sheet([(33, 20), (46, 22), (46, 39), (33, 38)]); b = sheet([(46, 22), (58, 20), (59, 38), (46, 39)], 3); c.on(b & (xs > 56), PAP[1])
    for t in range(9):
        c.px(37 + t, 27 - (t % 3), '#c0584a')                                                                 # her pencil: too slow
    c.r(50, 32, 55, 32, '#c0584a')
    for (x, y, n, q) in ((12, 13, 17, PAP[2]), (13, 10, 16, PAP[3]), (11, 7, 18, PAP[1]), (64, 14, 16, PAP[3]), (66, 11, 13, '#c4d0d4')):
        c.r(x, y, x + n, y + 4, OUT); c.r(x + 1, y + 1, x + n - 1, y + 3, q); c.r(x + 1, y + 1, x + n - 1, y + 1, '#fffdf0' if q != PAP[1] else PAP[3]); c.r(x + 3, y + 3, x + n - 4, y + 3, PAP[0])
    sheet([(13, 3), (28, 2), (29, 8), (12, 9)], 2); sheet([(76, 14), (86, 18), (83, 28), (73, 24)], 5)
    return c


def bench():
    """the seat she plays from: a plain oak bench, a thin buttoned cushion on it, two sheets of music left lying. Canvas 56 x 46, foot (28, 39)"""
    w, h, F = 56, 46, 39
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (7, 43):                                                                                        # square legs, tapered, a rail between them
        c.r(x, 22, x + 5, F, OUT); c.r(x + 1, 23, x + 4, F - 1, OAK[2]); c.r(x + 1, 23, x + 1, F - 1, OAK[4]); c.r(x + 4, 23, x + 4, F - 1, OAK[1])
    c.r(12, 32, 43, 34, OUT); c.r(13, 33, 42, 33, OAK[2])
    c.r(5, 17, 50, 27, OUT); c.r(6, 18, 49, 26, OAK[2]); c.r(6, 26, 49, 26, OAK[1]); c.r(6, 18, 49, 18, OAK[1]); c.r(14, 25, 41, 27, None) if 0 else None; k = poly(w, h, [(15, 28), (19, 24), (36, 24), (40, 28)]); c.a[k & (ys < 28)] = 0; c.on(k & edge(k) & (ys < 28), OUT)
    k = poly(w, h, [(7, 6), (48, 6), (52, 16), (3, 16)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys == 7), OAK[5]); c.r(3, 15, 52, 18, OUT); c.r(4, 16, 51, 17, OAK[3]); c.r(4, 16, 51, 16, OAK[5])
    for (x, y, n) in ((33, 9, 11), (30, 11, 7), (39, 11, 9), (34, 13, 14), (7, 13, 5), (8, 10, 3)):                 # its grain
        c.r(x, y, x + n, y, OAK[3])
    k = poly(w, h, [(24, 5), (45, 5), (48, 13), (23, 13)]) | poly(w, h, [(9, 5), (45, 5), (48, 13), (6, 13)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#9c4a48'); c.on(j & (ys < 8), '#c0766a'); c.on(j & (ys > 10), '#7c3034'); c.on(j & (ys == 9) & (xs % 9 == 4), '#5c2028')      # a thin cushion, buttoned
    for P in ([(12, 6), (20, 6), (19, 12), (10, 12)], [(21, 7), (29, 6), (31, 12), (22, 13)]):                           # two sheets, flat, side by side
        k = poly(w, h, P); c.on(k, OUT); j = k & ~edge(k); c.on(j, PAP[3]); c.on(j & (ys % 2 == 0) & (xs % 5 != 0), '#9a9488')
    return c


def desk(lit=False):
    """his desk: old oak, linenfold cut in the front of it, green leather going at the corners. Sunday's sermon with most of it struck out, the Bible, a lamp with a green shade, his spectacles.
    Canvas 104 x 84, foot (52, 76)"""
    w, h, F = 104, 84, 76
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(9, 43, 94, F, OUT); c.r(10, 44, 93, F - 1, OAK[2]); c.r(10, 44, 11, F - 1, OAK[4]); c.r(92, 44, 93, F - 1, OAK[1]); c.r(6, F - 6, 97, F, OUT); c.r(7, F - 5, 96, F - 1, OAK[2]); c.r(7, F - 5, 96, F - 5, OAK[4]); c.r(7, F - 1, 96, F - 1, OAK[0])
    for i, (a, b) in enumerate(((14, 32), (36, 67), (71, 89))):                                                  # three panels of folded cloth, cut in wood; the middle one a plain cross
        c.r(a, 47, b, F - 9, OUT); c.r(a + 1, 48, b - 1, F - 10, OAK[1])
        if i != 1:
            for x in range(a + 2, b - 1, 5):
                c.r(x, 50, x + 3, F - 12, OAK[3]); c.r(x, 50, x, F - 12, OAK[5]); c.r(x + 3, 51, x + 3, F - 11, OAK[0]); c.px(x + 1, F - 11, OAK[3]); c.px(x + 2, 49, OAK[3])
        else:
            c.r(a + 2, 49, b - 2, F - 11, OAK[2]); c.r(50, 49, 53, F - 11, OUT); c.r(45, 53, 58, 56, OUT); c.r(51, 50, 52, F - 12, OAK[4]); c.r(46, 54, 57, 55, OAK[4]); c.r(51, 50, 51, F - 12, OAK[5]); c.r(46, 54, 57, 54, OAK[5]); c.r(39, 52, 39, 63, OAK[1]); c.r(64, 52, 64, 63, OAK[1])
    k = poly(w, h, [(11, 25), (92, 25), (99, 41), (4, 41)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & (ys < 27), OAK[5]); m = poly(w, h, [(17, 28), (86, 28), (91, 38), (12, 38)]); c.on(m, OAK[1]); m = m & ~edge(m); c.on(m, '#3f6250'); c.on(m & (ys < 31), '#547a62'); c.on(m & (xs > 80), '#2c4a3c'); c.r(14, 36, 17, 37, '#8a7a58')
    c.r(4, 40, 99, 45, OUT); c.r(5, 41, 98, 44, OAK[3]); c.r(5, 41, 98, 41, OAK[5]); c.r(5, 44, 98, 44, OAK[1]); c.r(58, 43, 74, 43, OAK[2])
    # the sermon: two sheets, struck through
    for (P, s) in (([(38, 27), (52, 27), (52, 37), (36, 37)], 0), ([(54, 28), (68, 27), (71, 36), (56, 38)], 2)):
        k = poly(w, h, P); c.on(k, OUT); j = k & ~edge(k); c.on(j, PAP[3]); c.on(j & (ys % 3 == s) & ((xs + ys * 3) % 7 != 0), '#6a665e')
    for t in range(12):
        c.px(39 + t, 34 - t // 2, '#2a2430'); c.px(39 + t, 30 + t // 3, '#2a2430')
    # the Bible, its ribbon; spectacles; an inkwell
    c.r(14, 28, 33, 37, OUT); c.r(15, 29, 32, 36, '#2e2228'); c.r(15, 29, 32, 29, '#5c4650'); c.r(15, 35, 32, 36, PAP[2]); c.r(15, 36, 32, 36, PAP[0]); c.r(21, 31, 26, 31, BRS[2]); c.r(23, 30, 24, 33, BRS[2]); c.r(28, 36, 29, 42, '#a83a34'); c.px(28, 42, '#d4694e')
    for x in (75, 81):
        k = np.hypot(xs - x, (ys - 35) * 1.2); c.on(k < 3, BRS[3]); c.on(k < 2, '#b8d4d0')
    c.r(77, 34, 79, 34, BRS[2]); c.r(73, 25, 80, 29, OUT); c.r(74, 26, 79, 28, '#34507a'); c.r(74, 26, 76, 26, '#8fb0d4'); c.r(75, 22, 78, 25, OUT); c.r(76, 23, 77, 24, '#e8ecec'); c.r(84, 37, 90, 38, OUT) if 0 else None; bar(c, (39, 39), (52, 39), 1, '#7c3034', '#c0766a'); c.r(53, 39, 54, 39, BRS[3])
    # the lamp
    c.r(86, 31, 96, 35, OUT); c.r(87, 32, 95, 34, BRS[2]); c.r(87, 32, 91, 32, BRS[3]); c.r(90, 17, 94, 32, OUT); c.r(91, 17, 93, 32, BRS[2]); c.r(91, 17, 91, 32, BRS[3])
    k = poly(w, h, [(86, 5), (98, 5), (102, 16), (82, 16)]); c.on(k, OUT); j = k & ~edge(k); G_ = ['#1f4a38', '#2f6a4e', '#4c9470', '#8cc8a0']; c.on(j, G_[2] if lit else G_[1]); c.on(j & (xs < 89), G_[3] if lit else G_[2]); c.on(j & (xs > 97), G_[1] if lit else G_[0]); c.r(82, 15, 102, 18, OUT); c.r(83, 16, 101, 17, '#fff0b0' if lit else BRS[2]); c.r(90, 2, 94, 5, OUT); c.r(91, 3, 93, 4, BRS[3])
    if lit:
        c.on(j & (ys > 11), '#b8e8a8'); c.on(poly(w, h, [(80, 28), (98, 28), (98, 39), (74, 39)]) & (c.a[..., 1] > 90) & ((xs + ys) % 2 == 0) & (ys > 27) & (ys < 40), '#f0d890')
    return c


def deskchair():
    """his chair, drawn up behind the desk: a tall narrow back with a trefoil cut through it, out of the church before the war. It looks at us. Canvas 44 x 76, foot (22, 69)"""
    w, h, F = 44, 76, 69
    c = Cv(w, h)
    ys, xs = grid(w, h)
    k = poly(w, h, [(11, 14), (21.5, 3), (32, 14), (32, 46), (11, 46)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[2]); c.on(j & (xs < 14), OAK[4]); c.on(j & (xs > 29), OAK[1]); c.on(j & ((np.abs(ys - (14 - (10.5 - np.abs(xs - 21.5)) * 1.05)) < 2.4) & (ys < 15)), OAK[4])
    for r_, q in ((4.2, OAK[5]), (2.9, '#17121a')):                                                           # the trefoil: three rounds, a lit edge
        for (x, y) in ((21.5, 12.6), (18, 18.4), (25, 18.4)):
            c.on(ell(w, h, x, y, r_, r_), q)
    c.r(16, 25, 27, 44, OUT); c.r(17, 26, 26, 43, '#7c3034'); c.r(17, 26, 18, 43, '#b05850'); c.r(26, 26, 26, 43, '#4e1c22')
    for (x, y) in ((17, 26), (26, 26), (17, 34), (26, 34)):
        c.px(x, y, BRS[3])
    for x in (7, 32):                                                                                        # arms, curled at the ends
        s = 1 if x < 20 else -1; k = poly(w, h, [(x, 37), (x + 4, 37), (x + 4 + s * 4, 29), (x + s * 5, 29)]); c.on(k, OUT); c.on(k & ~edge(k), OAK[4]); c.r(x, 36, x + 4, 52, OUT); c.r(x + 1, 37, x + 3, 52, OAK[3]); c.r(x + 1, 37, x + 1, 52, OAK[5]); disc(c, x + 2, 37, 2.6, 2.4, OAK[4])
    k = poly(w, h, [(9, 46), (34, 46), (37, 54), (6, 54)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#8c383a'); c.on(j & (ys < 49), '#b05850'); c.r(6, 53, 37, 58, OUT); c.r(7, 54, 36, 57, OAK[2]); c.r(7, 54, 36, 54, OAK[4])
    for x in (7, 32):
        c.r(x, 57, x + 4, F, OUT); c.r(x + 1, 58, x + 3, F - 1, OAK[2]); c.r(x + 1, 58, x + 1, F - 1, OAK[4])
    c.r(11, 63, 32, 65, OUT); c.r(12, 64, 31, 64, OAK[2])
    return c


def books():
    """his books: a church cupboard with its doors taken off. Sermons bound by the year, commentaries, birds; the valley's registers along the bottom, one of them put back upside down.
    Canvas 88 x 122, foot (44, 114)"""
    w, h, F = 88, 122, 114
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(7, 14, 80, F - 5, OUT); c.r(8, 15, 79, F - 6, OAK[1]); c.r(8, 15, 11, F - 6, OAK[3]); c.r(8, 15, 8, F - 6, OAK[5]); c.r(76, 15, 79, F - 6, OAK[1]); c.r(42, 15, 45, F - 6, OAK[2]); c.r(42, 15, 42, F - 6, OAK[4])
    k = poly(w, h, [(3, 14), (6, 7), (81, 7), (84, 14)]); c.on(k, OUT); c.on(k & ~edge(k), OAK[3]); c.r(7, 8, 80, 8, OAK[5]); c.r(4, 13, 83, 17, OUT); c.r(5, 14, 82, 16, OAK[2]); c.r(5, 14, 82, 14, OAK[4])
    rng = np.random.default_rng(8)
    T = [['#5a2c2c', '#8a443c', '#c08a50'], ['#2c3f50', '#46647c', '#c8a860'], ['#3c4a34', '#5c7050', '#c8a860'], ['#5c4428', '#8a6a40', '#dcc48c'], ['#3a2c40', '#5c4866', '#b8a0b8'], ['#6a5a40', '#a08a64', '#5a3a28'], ['#241c20', '#463a40', '#c08a50']]
    for a in (12, 46):                                                                                        # two bays, each shelf's front cut to a pointed arch at the top
        c.r(a, 18, a + 29, 90, OUT)
        c.r(a + 1, 18, a + 28, 89, '#1c1210')
        for t in range(12):
            q = int(15 * (1 - (1 - t / 12.) ** 1.6)); c.r(a + 1, 18 + t, a + 14 - q, 18 + t, OAK[2]); c.r(a + 15 + q, 18 + t, a + 28, 18 + t, OAK[2]); c.px(a + 14 - q, 18 + t, OAK[4]); c.px(a + 15 + q, 18 + t, OAK[0])
        for n, y in enumerate((42, 58, 74, 90)):
            c.r(a, y, a + 29, y + 2, OUT); c.r(a + 1, y, a + 28, y + 1, OAK[3]); c.r(a + 1, y, a + 28, y, OAK[4])
            x = a + 1; gap = {(12, 1): 19, (46, 2): 9}.get((a, n), 99)
            while x < a + 27:
                b = int(rng.integers(3, 6)); ht = int(rng.integers(8, 13)) if n else int(rng.integers(8, 12)); q = T[int(rng.integers(0, len(T)))]
                if (a, n) == (46, 0):
                    b, ht, q = 4, 11, T[0]                                                                    # the year books, all one make
                if x - a >= gap and x - a < gap + 6:                                                             # a gap; its neighbour leans into it
                    for t in range(11):
                        c.r(x + t // 3, y - 1 - t, x + t // 3 + 3, y - 1 - t, OUT); c.px(x + t // 3 + 1, y - 1 - t, T[3][1]); c.px(x + t // 3 + 2, y - 1 - t, T[3][0])
                    x += 9; gap = 99; continue
                b = min(b, a + 28 - x)
                if b < 2:
                    break
                c.r(x, y - ht, x + b, y - 1, OUT); c.r(x, y - ht + 1, x + b - 1, y - 1, q[1]); c.r(x, y - ht + 1, x, y - 1, M(q[1], '#ffffff', .22)); c.r(x + b - 1, y - ht + 1, x + b - 1, y - 1, q[0]); b > 2 and c.r(x + 1, y - ht + 3, x + b - 2, y - ht + 3, q[2]); (x + n) % 3 == 0 and c.r(x + 1, y - 4, x + b - 2, y - 4, q[2])
                x += b + 1 if b < 3 else b
    # the registers: tall, brown, a date on each back
    c.r(11, 93, 76, F - 6, OUT); c.r(12, 94, 75, F - 7, '#1c1210')
    for i, x in enumerate(range(13, 74, 8)):
        q = ('#7a4c30', '#8a5a38', '#6c4028')[i % 3]; c.r(x, 95, x + 7, F - 7, OUT); c.r(x + 1, 96, x + 6, F - 7, q); c.r(x + 1, 96, x + 1, F - 7, M(q, '#ffffff', .2)); y = 98 if i != 5 else 102; c.r(x + 2, y, x + 5, y + 3, PAP[2]); c.r(x + 3, y + 1, x + 4, y + 1, '#5a4030')
    c.r(11, F - 8, 76, F - 6, OUT); c.r(12, F - 7, 75, F - 7, OAK[4])
    c.r(4, F - 6, 83, F, OUT); c.r(5, F - 5, 82, F - 1, OAK[2]); c.r(5, F - 5, 82, F - 5, OAK[4]); c.r(5, F - 1, 82, F - 1, OAK[0])
    return c


def kneeler():
    """where he kneels: a sloping ledge with a small book on it, a cushion worn in two hollows. The cross hangs on the wall over it. Canvas 48 x 66, foot (24, 59)"""
    w, h, F = 48, 66, 59
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(11, 20, 34, F - 8, OUT); c.r(12, 21, 33, F - 9, OAK[2]); c.r(12, 21, 13, F - 9, OAK[4]); c.r(32, 21, 33, F - 9, OAK[1])
    a = (ell(w, h, 22.5, 32, 7, 8) & (ys < 33)) | rect(w, h, 16, 32, 29, F - 13); c.on(a, OUT); j = a & ~edge(a); c.on(j, OAK[1]); c.on(j & (xs > 26), OAK[2]); c.r(21, 29, 24, 44, OAK[4]); c.r(18, 33, 27, 36, OAK[4]); c.r(24, 29, 24, 44, OAK[3])
    k = poly(w, h, [(9, 10), (36, 10), (39, 20), (6, 20)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & (ys < 12), OAK[5]); c.r(6, 19, 39, 23, OUT); c.r(7, 20, 38, 22, OAK[3]); c.r(7, 20, 38, 20, OAK[5])
    k = poly(w, h, [(15, 9), (22, 11), (29, 9), (31, 17), (22, 19), (13, 17)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PAP[3]); c.on(j & (ys % 2 == 0) & (np.abs(xs - 22) > 1), '#a89e88'); c.r(22, 11, 22, 18, '#a89a78'); c.r(26, 17, 27, 24, '#a83a34')
    k = poly(w, h, [(8, F - 14), (37, F - 14), (42, F - 5), (3, F - 5)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#7c3034'); c.on(j & (ys < F - 11), '#a04a48')
    for x in (15, 30):
        c.on(ell(w, h, x, F - 9.4, 6, 2.8) & j, '#702a30'); c.on(ell(w, h, x, F - 9.8, 4, 1.4) & j, '#64242c')
    c.r(3, F - 6, 42, F, OUT); c.r(4, F - 5, 41, F - 1, OAK[2]); c.r(4, F - 5, 41, F - 5, OAK[4])
    for x in range(6, 41, 5):
        c.px(x, F - 6, BRS[3])
    return c


def chess():
    """the board between their two chairs, a game left standing: white's been thinking since Tuesday. Canvas 52 x 58, foot (26, 51)"""
    w, h, F = 52, 58, 51
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for (a, b) in (((25, 40), (13, F - 2)), ((26, 40), (37, F - 2))):
        bar(c, a, b, 3, OAK[2], OAK[4])
    c.r(22, 24, 29, F - 6, OUT); c.r(23, 25, 28, F - 7, OAK[2]); c.r(23, 25, 24, F - 7, OAK[4]); c.r(20, 32, 31, 36, OUT); c.r(21, 33, 30, 35, OAK[3]); c.r(21, 33, 25, 33, OAK[5]); c.r(23, F - 6, 28, F, OUT); c.r(24, F - 5, 27, F - 1, OAK[3])
    k = poly(w, h, [(9, 10), (42, 10), (48, 24), (3, 24)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.r(3, 23, 48, 27, OUT); c.r(4, 24, 47, 26, OAK[3]); c.r(4, 24, 47, 24, OAK[5])
    c.r(9, 11, 42, 23, OUT)
    for r in range(4):                                                                                       # whole squares
        for q in range(8):
            c.r(10 + q * 4, 12 + r * 3, 13 + q * 4, 14 + r * 3, '#ecd8ac' if (r + q) % 2 == 0 else '#b4804e')
    W_, B_ = {'a': '#fbf2d8', 'b': '#c0ac84', 'o': OUT}, {'a': '#5c4048', 'b': '#33232c', 'o': OUT}
    P_ = '.oo.\noabo\noabo\n.oo.\noabo\noabo'; K_ = '..o..\n.oao.\n..o..\n.oao.\noaabo\noaabo\n.oao.\n.oao.\noaabo\noaabo'; R_ = 'o.o.o\noaobo\noaabo\n.oao.\n.oao.\noaabo\noaabo'; N_ = '..oo.\n.oaao\noaaao\noobao\n.oaao\noaabo\noaabo'
    for (x, y, g, q) in ((12, 6, R_, B_), (25, 3, K_, B_), (35, 9, P_, B_), (34, 14, N_, W_), (11, 15, P_, W_), (21, 12, K_, W_)):
        c.grid(x, y, g, q)
    c.r(43, 19, 45, 22, OUT); c.px(44, 20, B_['a'])                                                               # one that's been taken
    return c


def armchair():
    """his chair: brown leather, cracked pale where his head and his hands go, a tartan rug over the arm, its springs gone on one side. It faces right. Canvas 70 x 74, foot (35, 66)"""
    w, h, F = 70, 74, 66
    c = Cv(w, h)
    ys, xs = grid(w, h)
    L_ = ['#2e1712', '#54301f', '#7c4a2e', '#a26a42', '#c8925e', '#e8bf8c']
    for x in (10, 52):
        c.r(x, F - 6, x + 6, F, OUT); c.r(x + 1, F - 5, x + 5, F - 1, OAK[2]); c.r(x + 1, F - 5, x + 2, F - 1, OAK[4])
    # the back, leaning; its roll at the top
    k = poly(w, h, [(6, 14), (10, 7), (18, 5), (24, 9), (27, 20), (28, 58), (8, 58)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, L_[2]); c.on(j & (xs < 13), L_[3]); c.on(j & (ys < 13), L_[4]); c.on(j & (xs > 21) & (ys > 14), L_[1])
    for (x, y) in ((23, 21), (24, 30)):
        c.r(x, y, x + 1, y, L_[0]) if y == 24 else c.px(x, y, L_[0])
    c.r(11, 9, 17, 9, L_[5]); c.r(13, 12, 18, 12, L_[3])
    # the near side: the arm runs forward in one line and rolls over at its front; under it the panel, studded along the foot
    k = poly(w, h, [(8, 31), (46, 30), (52, 33), (53, 40), (50, 44), (50, 61), (8, 61)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, L_[2]); c.on(j & (ys < 37), L_[4]); c.on(j & (ys < 33), L_[5]); c.on(j & (ys == 37), L_[1]); c.on(j & (ys > 57), L_[1]); c.on(j & (xs > 46) & (ys > 43), L_[1])
    c.on(ell(w, h, 49, 37, 4.6, 5), OUT); c.on(ell(w, h, 49, 37, 3.4, 3.8), L_[3]); c.r(47, 35, 48, 37, L_[5]); c.px(50, 38, L_[1])
    # the seat, thick, sunk in the middle, and its front, which stands out past the arm
    k = poly(w, h, [(51, 40), (58, 40), (63, 44), (63, 51), (51, 51)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, L_[3]); c.on(j & (ys < 44), L_[5]); c.on(j & (ys > 48), L_[2]); c.r(51, 51, 62, 61, OUT); c.r(52, 52, 61, 60, L_[2]); c.r(52, 52, 61, 52, L_[1]); c.r(61, 52, 61, 60, L_[1]); c.r(54, 54, 54, 57, L_[3])
    for x in range(12, 60, 4):
        c.px(x, 59, BRS[3])
    for (x, y, n) in ((12, 45, 5), (40, 48, 6), (40, 54, 5), (14, 55, 4)):
        c.r(x, y, x + n, y, L_[1]); c.r(x + 1, y + 1, x + n - 1, y + 1, L_[3])
    # the rug over the arm
    k = poly(w, h, [(17, 28), (37, 27), (39, 50), (33, 52), (24, 50), (15, 52)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#a83c38'); c.on(j & ((xs - ys // 12) % 9 < 3), '#7a2630'); c.on(j & (ys % 9 < 3), '#7a2630'); c.on(j & ((xs - ys // 12) % 9 == 5), '#e0b860'); c.on(j & (ys % 9 == 6), '#3c5a4c'); c.on(j & (ys < 30), '#d4705c')
    for x in range(16, 39, 3):
        c.r(x, 52 - (x % 2), x, 54, '#a83c38')
    return c


def nurse():
    """hers: a low nursing chair in mustard wool, a tall rounded back with three buttons, no arms, so there's room for elbows. It faces left.
    Canvas 58 x 72, foot (29, 64)"""
    w, h, F = 58, 72, 64
    c = Cv(w, h)
    ys, xs = grid(w, h)
    P_ = ['#5e3a1c', '#8e6428', '#b58638', '#cfa24e', '#e4c276', '#f4e0aa']
    for (x, s) in ((12, -1), (41, 1)):
        bar(c, (x + 2, 49), (x + 2 + s * 3, F - 1), 3, OAK[2], OAK[4], OAK[1]); disc(c, x + 3 + s * 3, F - 1, 1.6, 1.2, BRS[2])
    bar(c, (19, 50), (18, F - 4), 2, OAK[1], OAK[2]); bar(c, (36, 50), (37, F - 4), 2, OAK[1], OAK[2])
    # the back: it leans away and rolls over at the top
    k = poly(w, h, [(31, 48), (32, 24), (34, 13), (39, 7), (46, 6), (52, 11), (52, 19), (49, 24), (48, 50), (31, 50)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, P_[2]); c.on(j & (xs < 40), P_[3]); c.on(j & (xs < 35), P_[4]); c.on(j & (xs > 45), P_[1]); c.r(40, 14, 40, 48, P_[1])
    for y in (27, 34, 41):                                                                                   # the buttons pull it in
        c.r(36, y, 37, y + 1, P_[0]); c.px(36, y, P_[4])
    c.on(j & (ys < 11), P_[4]); c.on(j & (ys < 9) & (xs < 47), P_[5]); c.on(j & (ys < 20) & (xs > 47), P_[1]); c.on(j & (ys > 9) & (ys < 12) & (xs > 38) & (xs < 47), P_[3])
    # the seat: sprung and thick, piped along its edge
    k = poly(w, h, [(7, 41), (11, 36), (31, 35), (35, 39), (37, 50), (8, 51)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, P_[3]); c.on(j & (ys < 41), P_[4]); c.on(j & (ys < 38), P_[5]); c.on(j & (ys > 47), P_[1]); c.r(8, 43, 35, 43, P_[1]); c.r(8, 44, 35, 44, P_[4]); c.on(ell(w, h, 21, 39, 7, 1.4), P_[3])
    c.r(8, 51, 47, 53, OUT); c.r(9, 52, 46, 52, OAK[3]); c.r(9, 52, 20, 52, OAK[4])
    return c


def knit():
    """her basket: grey wool, a sock with the needles still in it. Everybody in the valley has a pair. Canvas 36 x 34, foot (18, 27)"""
    w, h, F = 36, 34, 27
    c = Cv(w, h)
    ys, xs = grid(w, h)
    bar(c, (13, 14), (6, 2), 1, IRN[5], IRN[5]); bar(c, (17, 14), (24, 3), 1, IRN[5], IRN[5])
    for (x, y, r, q) in ((12, 12, 5, ('#6c7078', '#9aa0a4', '#c8ccc8')), (21, 11, 5.4, ('#8a3a38', '#b85a50', '#e09880')), (27, 13, 3.6, ('#3f5e74', '#6488a0', '#a0bccc'))):
        c.on(ell(w, h, x, y, r + 1.2, r + 1), OUT); m = ell(w, h, x, y, r, r - .2); c.on(m, q[1]); c.on(m & ((xs + ys) % 4 == 0), q[0]); c.on(m & (xs < x) & ((xs - ys) % 4 == 1), q[2])
    k = poly(w, h, [(3, 13), (32, 13), (29, F), (6, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PIN[2]); c.on(j & (((xs // 3) + (ys // 2)) % 2 == 0), PIN[4]); c.on(j & (xs > 27), PIN[1]); c.on(j & (ys > F - 3), PIN[1]); c.r(2, 12, 33, 15, OUT); c.r(3, 13, 32, 14, PIN[3]); [c.px(x, 13, PIN[5]) for x in range(3, 32, 2)]
    c.r(8, 13, 14, 21, OUT); c.r(9, 13, 13, 20, '#9aa0a4'); c.r(9, 13, 9, 20, '#c8ccc8'); c.r(9, 16, 13, 16, '#6c7078'); c.r(9, 19, 13, 19, '#6c7078')
    return c


def coats():
    """by the door: his black coat with a sagging pocket, his hat, her blue shawl and straw, one umbrella for the two of them. Canvas 56 x 104, foot (28, 97)"""
    w, h, F = 56, 104, 97
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(26, 6, 30, F - 4, OUT); c.r(27, 7, 29, F - 5, OAK[3]); c.r(27, 7, 27, F - 5, OAK[5]); disc(c, 28, 5, 2.4, 2.4, OAK[4]); c.px(27, 4, OAK[5])
    bar(c, (26, 82), (12, F - 3), 5, OAK[2], OAK[4]); bar(c, (30, 82), (44, F - 3), 5, OAK[2], OAK[4]); c.r(8, F - 3, 16, F, OUT); c.r(9, F - 2, 15, F - 1, OAK[3]); c.r(40, F - 3, 48, F, OUT); c.r(41, F - 2, 47, F - 1, OAK[3]); bar(c, (30, 55), (46, 51), 2, OAK[3], OAK[5]); c.r(26, 84, 31, F, OUT); c.r(27, 84, 30, F - 1, OAK[3]); c.r(27, 84, 27, F - 1, OAK[5])
    for (a, b) in (((26, 14), (13, 9)), ((30, 14), (43, 9)), ((26, 24), (15, 20)), ((30, 24), (42, 20))):
        bar(c, a, b, 2, OAK[3], OAK[5]); disc(c, b[0], b[1], 1.6, 1.6, OAK[4])
    # his coat
    N_ = ['#121118', '#22222c', '#343542', '#4c4e5c', '#6e7280']
    k = poly(w, h, [(14, 20), (22, 24), (27, 40), (28, 74), (22, 78), (6, 77), (4, 72), (6, 40), (9, 26)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, N_[2]); c.on(j & (xs < 9), N_[3]); c.on(j & (xs > 23), N_[1]); c.on(j & (ys > 73), N_[1])
    for x, a, b in ((12, 34, 74), (18, 44, 76), (22, 50, 73)):
        c.r(x, a, x, b, N_[1]); c.r(x + 1, a + 3, x + 1, b - 2, N_[3])
    c.r(12, 58, 19, 66, N_[0]); c.r(13, 59, 18, 65, N_[2]); c.r(13, 59, 18, 59, N_[4]); c.r(12, 22, 19, 25, OUT); c.r(13, 23, 18, 24, N_[4])
    # his hat, on the other high peg her straw one
    c.on(ell(w, h, 13, 13, 10.4, 3.4), OUT); c.r(7, 3, 19, 13, OUT); c.r(8, 4, 18, 12, N_[2]); c.r(8, 4, 10, 12, N_[3]); c.r(8, 10, 18, 11, N_[0]); c.on(ell(w, h, 13, 13, 9.2, 2.2), N_[2]); c.r(5, 12, 13, 12, N_[4]); c.r(9, 4, 14, 4, N_[4])
    c.on(ell(w, h, 43, 12, 10.4, 3.6), OUT); c.on(ell(w, h, 43, 8, 6.4, 5.4) & (ys < 12), OUT); c.on(ell(w, h, 43, 8, 5.2, 4.2) & (ys < 12), PIN[4]); c.on(ell(w, h, 43, 12, 9.2, 2.4), PIN[4]); c.r(35, 11, 43, 11, PIN[5]); c.r(38, 9, 48, 10, '#a83a34'); c.r(38, 13, 49, 13, PIN[2])
    # her shawl
    k = poly(w, h, [(42, 21), (47, 26), (51, 56), (46, 66), (41, 58), (36, 64), (33, 54), (36, 28)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#4c6f92'); c.on(j & (xs < 38), '#7a9cb8'); c.on(j & (xs > 47), '#33506e'); c.on(j & ((xs * 2 + ys) % 9 == 0), '#a4c0d0'); c.r(42, 30, 42, 58, '#33506e')
    for x in range(35, 50, 3):
        y = max([q for q in range(h) if k[q, x]] or [0]); c.r(x, y + 1, x, y + 3, '#7a9cb8')
    # the umbrella
    c.on(poly(w, h, [(44, 60), (48, 60), (50, 88), (47, 93), (44, 88)]), OUT); c.on(poly(w, h, [(45, 62), (47, 62), (49, 87), (47, 91), (45, 87)]), '#3c5a4c'); c.r(46, 64, 46, 88, '#6c8c78'); c.r(46, 92, 47, F - 1, OUT); c.r(45, 52, 47, 61, OUT); c.r(46, 53, 46, 60, OAK[4]); c.r(47, 50, 51, 52, OUT); c.r(50, 51, 52, 55, OUT); c.r(47, 51, 50, 51, OAK[4]); c.px(51, 53, OAK[4])
    return c


def flourbin():
    """the flour bin, open: white enamel, a blue rim, its name on a label, flour heaped to the top with the wooden scoop standing in it, and some of it down the front. Canvas 46 x 62, foot (23, 55)"""
    w, h, F = 46, 62, 55
    c = Cv(w, h)
    ys, xs = grid(w, h)
    E_ = ['#7c8884', '#a8b0a8', '#d4d8ce', '#eef0e6', '#ffffff']; U = ['#2f4a68', '#4a6c90', '#7c9cb8']
    k = rect(w, h, 5, 20, 40, F - 4) | (ell(w, h, 22.5, F - 4, 17.8, 4) & (ys >= F - 4)); c.on(k, OUT); j = k & ~edge(k); c.on(j, E_[2]); c.on(j & (xs < 14), E_[3]); c.on(j & (xs < 9), E_[4]); c.on(j & (xs > 32), E_[1]); c.on(j & (xs > 37), E_[0]); m = j & (ys > F - 6 + np.sqrt(np.clip(1 - ((xs - 22.5) / 17.8) ** 2, 0, 1)) * 3 - 3); c.on(m, U[0]); c.on(m & (xs < 14), U[1])
    c.on(ell(w, h, 22.5, 20, 19.4, 6), OUT); c.on(ell(w, h, 22.5, 20, 18.2, 4.8), U[1]); c.on(ell(w, h, 22.5, 20, 18.2, 4.8) & (xs < 16), U[2]); c.on(ell(w, h, 22.5, 20, 15.6, 3.6), E_[1])
    k = ell(w, h, 22.5, 19, 14.4, 7) & (ys < 22) | ell(w, h, 22.5, 20.4, 14.8, 3); c.on(k, '#fffaf0'); c.on(k & (xs > 28 - (ys - 12) * .4) & (ys > 14), '#e6dcc8'); c.on(edge(k) & (ys < 18), '#b8ac98')
    # the scoop, stuck in upright, sunk to its shoulders
    c.r(24, 2, 28, 13, OUT); c.r(25, 3, 27, 12, OAK[3]); c.r(25, 3, 25, 12, OAK[5]); c.r(23, 1, 29, 4, OUT); c.r(24, 2, 28, 3, OAK[4]); c.r(20, 11, 32, 18, OUT); c.r(21, 12, 31, 18, OAK[2]); c.r(21, 12, 23, 18, OAK[4]); c.r(30, 12, 31, 18, OAK[1])
    k = ell(w, h, 26, 19.5, 10, 4.4); c.on(k, '#fffaf0'); c.on(k & (np.hypot((xs - 25) / 10., (ys - 21) / 4.4) > 1) & (xs > 26), '#e6dcc8'); c.r(20, 15, 32, 15, '#e6dcc8') if 0 else None
    for (x, a, b) in ((13, 25, 30), (15, 25, 27), (34, 24, 28)):                                                  # flour down it
        c.r(x, a, x + 1, b, '#fffdf6')
    x = 10
    c.r(9, 32, 36, 42, U[0]); c.r(10, 33, 35, 41, '#fbf8ee'); c.r(31, 33, 35, 41, E_[3])
    for ch in 'FLOUR':
        g = {'F': 'bbb\nb..\nbb.\nb..\nb..', 'L': 'b..\nb..\nb..\nb..\nbbb', 'O': 'bbb\nb.b\nb.b\nb.b\nbbb', 'U': 'b.b\nb.b\nb.b\nb.b\nbbb', 'R': 'bb.\nb.b\nbb.\nb.b\nb.b'}[ch]
        c.grid(x + 1, 35, g, {'b': U[0]}); x += 5
    return c


def rug():
    """the parlour's carpet: her mother's again, moss and rose. Canvas 166 x 92, foot (83, 86)"""
    w, h = 166, 92
    c = Cv(w, h)
    ys, xs = grid(w, h)
    G_ = ['#2c3a30', '#44564a', '#5c7060', '#7e907a']; R_ = ['#5c2a2c', '#8a4444', '#b46c62', '#dca890']; S_ = '#d8c49a'
    c.r(3, 5, 162, 87, '#40201f'); c.r(4, 6, 161, 86, R_[1]); c.r(8, 10, 157, 82, G_[0]); c.r(9, 11, 156, 81, S_); c.r(11, 13, 154, 79, G_[0]); c.r(12, 14, 153, 78, G_[1])
    for x in range(10, 155, 14):                                                                              # a border of leaves, the same all round
        c.r(x, 7, x + 5, 7, R_[3]); c.r(x + 1, 8, x + 4, 8, R_[2]); c.r(x + 1, 84, x + 4, 84, R_[2]); c.r(x, 85, x + 5, 85, R_[3])
    for y in range(12, 80, 8):
        c.r(5, y, 5, y + 4, R_[3]); c.r(6, y + 1, 6, y + 3, R_[2]); c.r(159, y + 1, 159, y + 3, R_[2]); c.r(160, y, 160, y + 4, R_[3])
    k = ell(w, h, 82.5, 46, 50, 25); c.on(k, G_[0]); c.on(ell(w, h, 82.5, 46, 48.6, 23.8), R_[1]); k = ell(w, h, 82.5, 46, 42.6, 19.6); c.on(k, G_[0]); c.on(k & ~edge(k), '#c8ac84')
    A = """\
....pp...pp....
...pPPp.pPPp...
...pPPPpPPPp...
.pp.pPdddPp.pp.
pPPpddDyDddpPPp
pPPPdDyyyDdPPPp
.pPPpdDyDdpPPp.
..pp.pdddp.pp..
...pPPPpPPPp...
...pPPp.pPPp...
....pp...pp...."""
    B = """\
..pp.pp..
.pPPpPPp.
.pPdddPp.
pPdDyDdPp
pPPdddPPp
.ppPPPpp.
...ppp..."""
    D = """\
....pp....
..ppPPpp..
.pPPdPPPp.
.pPdPPdPp.
.pPPddPPp.
..pPPPPp..
.g.pppp.g.
.gggggggg.
...gggg...
.....g....
....g....."""
    E = """\
....ppp....
..ppPPPpp..
.pPPPdPPPp.
pPPdddddPPp
pPdDdyDdPPp
pPPdDDddPPp
.pPPdddPPp.
..ppPPPpp..
....ppp...."""
    L = {'p': R_[1], 'P': R_[3], 'd': R_[2], 'D': R_[1], 'y': '#f0d080', 'g': G_[1]}
    def rose(x, y, v=0):                                                                                     # v 0: open, 1: the great one, 2: a bud on its stem, 3: a cream one, for the green
        if v != 2:
            q = G_[2] if v == 3 else G_[1]
            for s in (-1, 1):                                                                                # two leaves
                u = x + s * (9 if v else 5); z = y + (4 if v else 3); c.r(min(u, u + s * 3), z, max(u, u + s * 3), z + 1, q); c.r(min(u + s, u + s * 4), z - 1, max(u + s, u + s * 4), z, q); c.px(u + s * 2, z, G_[3])
        g, X, Y = (B, 4, 3) if v == 0 else (D, 4, 5) if v == 2 else (E, 5, 4) if v == 3 else (A, 7, 5)
        c.grid(x - X, y - Y, g, {'p': '#a8805c', 'P': '#f0dcb4', 'd': '#d8a088', 'D': R_[2], 'y': R_[1]} if v == 3 else L)
    rose(82, 46, 1)
    for (x, y, v) in ((59, 40, 0), (106, 40, 0), (59, 52, 0), (106, 52, 0), (82, 35, 2), (82, 58, 2), (28, 25, 3), (136, 25, 3), (28, 68, 3), (136, 68, 3)):
        rose(x, y, v)
    for x in range(3, 163, 3):
        c.r(x, 88, x, 90, S_); c.r(x, 2, x, 4, S_)
    return c


def ragmat():
    """by the sink, plaited out of old shirts. Canvas 80 x 34, foot (40, 29)"""
    w, h = 80, 34
    c = Cv(w, h)
    ys, xs = grid(w, h)
    R_ = ['#5e7488', '#d8cdb0', '#a8544c', '#8a9a80', '#e0c078', '#5e7488', '#c8887c']
    c.on(ell(w, h, 39.5, 16, 37, 13.4), '#3c4a5a')
    for i, q in enumerate(R_):
        r = 1 - i / 7.4; m = ell(w, h, 39.5, 16, 36 * r, 12.4 * r); c.on(m, M(q, '#2a1c1c', .35)); m2 = ell(w, h, 39.5, 16, 36 * r - 1, 12.4 * r - 1); c.on(m2, q); t = np.arctan2((ys - 16) * 2.6, xs - 39.5); c.on(m2 & (np.sin(t * (22 - i * 2) + i) > .72), M(q, '#ffffff', .3))
    return c


# ---------------------------------------------------------------- what the baking needs, drawn for the scenes: each stands on her table by the table's own foot
def _ontable(w, h, f):
    c = Cv(w, h); f(c); return c


def dough(s=0):
    """the dough on the flour, s: 0 at rest, 1 pushed out by the heels of two hands. Canvas 44 x 54, foot (22, 53): its middle lies on the table's middle"""
    def f(c):
        ys, xs = grid(44, 54)
        a, b = (13, 6.4) if not s else (16.4, 5)
        k = ell(44, 54, 22, 14.4, a, b) & (ys < 20); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#e8d6ae'); c.on(j & (ys < 12 + s), '#faf0d4'); c.on(j & (ys > 16), '#bfa070'); c.on(j & (xs > 22 + a * .62), '#cdb283')
        for (x, y, n) in (((15, 13, 4), (23, 11, 5), (27, 15, 4)) if not s else ((12, 13, 6), (21, 15, 6), (29, 13, 4))):
            c.r(x, y, x + n, y, '#cdb283')
    return _ontable(44, 54, f)


def plate(v=0):
    """the tenth blue plate. v: 0 bare, 1 the best of the twelve on it, 2 her cloth laid over that. Canvas 56 x 56, foot (28, 55)"""
    def f(c):
        W, H = 56, 56; ys, xs = grid(W, H)
        c.on(ell(W, H, 27.5, 17, 21, 7), OUT); c.on(ell(W, H, 27.5, 16.6, 19.8, 5.8), '#eef2f0'); m = ell(W, H, 27.5, 16.6, 19.8, 5.8) & ~ell(W, H, 27.5, 16.4, 16.6, 4.2); c.on(m, '#8fb0d0'); c.on(m & (np.sin(np.arctan2((ys - 16.6) * 3.2, xs - 27.5) * 22) > 0), '#3f6698'); c.on(ell(W, H, 27.5, 16.8, 15, 3.4), '#c4ced2')
        if not v:
            c.on(ell(W, H, 27.5, 16.6, 6, 1.6), '#7c9cc0'); return
        k = ell(W, H, 27, 11.5, 15.6, 9) & (ys < 18); k &= ~((ys > 16) & (np.abs(xs - 27) > 13)); c.on(k, OUT); j = k & ~edge(k)                                  # the loaf: a long one, slashed three times, as they lie on the rack
        r = np.hypot((xs - 22) / 17., (ys - 6) / 11.); c.on(j, LOF[2]); c.on(j & (r < .72), LOF[3]); c.on(j & (r > 1.02), LOF[1]); c.on(j & (ys > 15), LOF[1])
        for x in (15, 22, 32):
            for i in range(7):
                u, z = x + i // 2 + (i > 4), 5 + i + (x != 24); j[z, u] and c.r(u - 1, z, u + 1, z, LOF[4]); j[z, u + 2] and c.px(u + 2, z, LOF[0])
        if v == 2:                                                                                           # her cloth, over all but its one end: it takes the loaf's round, then falls to the plate, one corner over the edge
            D = poly(W, H, [(26, 14), (47, 13), (38, 24)])
            k = (ell(W, H, 29.5, 11.5, 15.8, 9.7) & (ys < 16) & (xs > 26 - (ys - 3) * .12)) | D; sh = np.roll(k, -1, 1) & ~k & j; c.on(k, OUT); c.on(sh, LOF[1]); left = k & ~np.roll(k, 2, 1) & (ys > 3) & (ys < 15); j = k & ~edge(k)
            c.on(j, WHT[3]); c.on(j & (np.hypot((xs - 31) / 7., (ys - 5.5) / 4.6) < 1), WHT[4]); c.on(j & (xs > 39 + (ys - 6) * .2), WHT[2])
            for x in range(27, 47):                                                                          # where it bends over the loaf's foot
                z = 14 + int(round(1.2 * np.sin(x * .5))); j[z, x] and c.px(x, z, WHT[1])
            c.on(left & ~edge(k) & (xs < 30), '#5c84b0')
            for P, q in (([(28, 15), (37, 23)], 0), ([(47, 14), (39, 23)], 1)):                                 # the hanging corner's two hems, a blue thread along each
                (x0, y0), (x1, y1) = P
                for y in range(y0, y1):
                    u = int(round(x0 + (x1 - x0) * (y - y0) / float(y1 - y0))) + (2 if not q else -3); D[y, u] and j[y, u] and c.px(u, y, '#5c84b0')
            for P in ([(31, 6), (28, 12)], [(35, 7), (34, 12)], [(39, 6), (41, 12)], [(37, 17), (37, 20)]):          # folds
                (x0, y0), (x1, y1) = P
                for y in range(y0, y1 + 1):
                    u = int(round(x0 + (x1 - x0) * (y - y0) / float(y1 - y0))); j[y, u] and c.px(u, y, WHT[1]); j[y, u + 1] and c.px(u + 1, y, WHT[4])
    return _ontable(56, 56, f)


# ---------------------------------------------------------------- on the walls
def cross():
    """plain, two pieces of the old church's roof. Canvas 26 x 40"""
    c = Cv(26, 40)
    c.r(10, 2, 15, 37, OUT); c.r(2, 10, 23, 15, OUT); c.r(11, 3, 14, 36, OAK[3]); c.r(3, 11, 22, 14, OAK[3]); c.r(11, 3, 11, 36, OAK[5]); c.r(3, 11, 22, 11, OAK[5]); c.r(14, 4, 14, 36, OAK[1]); c.r(4, 14, 22, 14, OAK[1]); c.r(12, 22, 12, 30, OAK[2])
    return c


# ---------------------------------------------------------------- the room
def sash(c, q, night, kitchen):
    """the front's own windows from inside: white frames, two sashes; lace in the parlour, red check in the kitchen with a pie on the sill"""
    x = K.px_(q); A = ('#141b2c', '#1f2b48', '#30406a') if night else ('#8cb4c0', '#b4d8d8', '#eaf8ec')
    ys, xs = grid(c.w, c.h)
    c.r(x - 23, 13, x + 23, 60, OUT); c.r(x - 22, 14, x + 22, 59, WHT[2]); c.r(x - 22, 14, x + 22, 14, WHT[4]); c.r(x - 22, 14, x - 22, 59, WHT[4]); c.r(x + 21, 15, x + 22, 59, WHT[1]); c.r(x - 17, 18, x + 17, 56, OUT)
    for (a, b) in ((x - 16, 19), (x + 1, 19), (x - 16, 38), (x + 1, 38)):
        c.r(a, b, a + 15, b + 17, A[1]); c.r(a, b + 14, a + 15, b + 17, A[0])
        for t in range(9):
            c.r(a + 11 - t, b + 1 + t, a + 13 - t, b + 1 + t, A[2])
    c.r(x - 16, 36, x + 16, 38, WHT[3]); c.r(x - 16, 38, x + 16, 38, WHT[0]); c.r(x, 19, x, 56, WHT[3])
    if kitchen:
        for t in range(-22, 23):
            n = 27 + int(round(1.6 * np.sin(t * .7))); c.r(x + t, 15, x + t, n + 1, OUT)
            for y in range(16, n + 1):
                c.px(x + t, y, ('#b04a3e' if (t + 30) % 6 < 3 and y % 6 < 3 else '#d88878' if ((t + 30) % 6 < 3) != (y % 6 < 3) else WHT[3]) if y > 17 else '#8a3a34')
    else:
        for s in (-1, 1):                                                                                     # lace, tied back
            for y in range(16, 57):
                n = int(13 - 8.5 * np.exp(-((y - 44) / 9.) ** 2) + (y > 46) * (y - 46) * .1)
                for t in range(n + 1):
                    u = x + s * (20 - t); c.px(u, y, OUT if t == n else WHT[4] if (t + y // 2) % 4 == 0 else '#b8b4a4' if (t * 2 + y) % 5 == 0 else WHT[3])
            c.r(x + s * 17 - 3, 43, x + s * 17 + 3, 45, '#5a7ea6')
        c.r(x - 24, 12, x + 24, 16, OUT); c.r(x - 23, 13, x + 23, 15, BRS[2]); c.r(x - 23, 13, x + 23, 13, BRS[3])
    c.r(x - 26, 59, x + 26, 64, OUT); c.r(x - 25, 60, x + 25, 62, WHT[3]); c.r(x - 25, 60, x + 25, 60, WHT[4]); c.r(x - 25, 63, x + 25, 63, WHT[0])
    if kitchen:                                                                                              # mind the pie
        c.on(ell(c.w, c.h, x + 9, 56, 10.4, 3.6), OUT); c.on(ell(c.w, c.h, x + 9, 53.6, 10.4, 4), OUT); c.on(ell(c.w, c.h, x + 9, 56, 9.2, 2.4), IRN[4]); c.on(ell(c.w, c.h, x + 9, 53.4, 9, 2.8), LOF[2]); c.on(ell(c.w, c.h, x + 9, 53, 7, 1.8), LOF[4])
        for t in (-4, 0, 4):
            c.r(x + 9 + t, 52, x + 9 + t, 54, '#7a2430')


def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h)
    X = K.px_(7.72)                                                                                          # where his half stops and hers begins
    par, kit = fl & (xs < X), fl & (xs >= X)
    K.planks(c, par, FLR, seed=29, hs=(12, 11, 13, 11, 12), long=(60, 130))
    for r, y in enumerate(range(100, c.h - 12, 14)):                                                           # her tiles, laid by hand: a course is never quite the next one's
        for q, x in enumerate(range(X - (r % 2) * 10, c.w - 12, 20)):
            h_ = (r * 37 + q * 61 + r * q * 13) % 17; t = TIL[2] if h_ < 9 else TIL[3] if h_ < 14 else M(TIL[1], TIL[2], .5)
            k = rect(c.w, c.h, max(X, x), y, max(X, x + 19), y + 13) & kit; c.on(k, M(TIL[0], TIL[1], .55)); k = rect(c.w, c.h, max(X, x), y, max(X, x + 18), y + 12) & kit; c.on(k, t); c.on(k & (ys == y), M(t, TIL[4], .5)); c.on(k & (xs == x), M(t, TIL[4], .3))
            h_ % 6 == 0 and c.on(rect(c.w, c.h, max(X, x + 5), y + 5 + h_ % 4, x + 11, y + 5 + h_ % 4) & kit, M(t, TIL[1], .5)); h_ == 11 and c.on(rect(c.w, c.h, max(X, x), y + 9, x + 3, y + 12) & kit, TIL[1])
    c.on(fl & (xs >= X - 3) & (xs < X + 3), OAK[2]); c.on(fl & (xs == X - 3), OUT); c.on(fl & (xs == X + 3), OUT); c.on(fl & (xs == X - 2), OAK[4])
    K.wear(c, fl, [[(8, 8), (8.2, 5.4), (9.6, 4.6), (11.7, 4.6)], [(7.9, 6), (6.2, 3.6), (4.4, 2.4)]], '#dcb48c', .15, 12)
    not night and K.sun(c, fl, (WIN[1],), .22, .9)
    if not night:                                                                                            # through the lace it comes in pieces
        f = c.a[..., :3].astype(float); a0 = K.px_(WIN[0]); m = fl & (ys > 118) & (ys < 150) & (xs >= a0 - 16 + (ys - 100) * .78) & (xs < a0 + 15 + (ys - 100) * .78) & ((xs * 3 + ys * 5) % 7 < 4); f[m] = f[m] * .8 + np.array([250, 236, 190]) * .2; c.a[..., :3] = np.clip(f, 0, 255).astype(np.uint8)
    # his wall: his mother's paper over dark panels; hers: cream boards and a rail
    p0, p1 = 0, 7.72
    K.wall(c, p0, p1, PPR, OAK, 'plaster', 'panel')
    for j, y in enumerate(range(18, 60, 11)):                                                                   # sprigs, turn about, a few worn off beside the door
        for i, x in enumerate(range(20 + (j % 2) * 9, X - 4, 18)):
            if (i * 7 + j * 5) % 13 == 0:
                continue
            c.px(x, y, PPR[1]); c.r(x - 1, y + 1, x + 1, y + 1, '#c8b8a0'); c.px(x, y + 1, '#c07c78'); c.px(x, y + 2, PPR[1]); c.px(x - 2, y + 3, PPR[1]); c.px(x + 1, y + 3, PPR[1])
    K.wall(c, 7.72, WP, CRW, CRW, 'boards', 'bead', dado=70)
    c.r(X, 69, c.w - 13, 73, OUT); c.r(X, 70, c.w - 13, 72, TEA[3]); c.r(X, 70, c.w - 13, 70, TEA[4]); c.r(X, 94, c.w - 13, 98, TEA[2]); c.r(X, 94, c.w - 13, 94, TEA[4]); c.r(X, 98, c.w - 13, 98, TEA[0])
    c.r(X - 6, 8, X + 6, 99, OUT); c.r(X - 5, 8, X + 5, 98, OAK[2]); c.r(X - 5, 8, X - 4, 98, OAK[4]); c.r(X + 4, 8, X + 5, 98, OAK[1]); c.r(X - 1, 24, X - 1, 50, OAK[1]); c.r(X + 1, 62, X + 1, 86, OAK[1]); c.r(X - 5, 8, X + 5, 12, OAK[1])                               # the post between them
    for n, y in enumerate((52, 58, 64, 71, 77)):                                                                # cut in it, low down: how tall two children were
        c.r(X - 3, y, X + (1 if n % 2 else 3), y, OAK[5]); c.px(X - 3, y + 1, OAK[0])
    sash(c, WIN[0], night, 0); sash(c, WIN[1], night, 1)
    # the stairs: a panelled door stood open a hand, the first three treads and a rail behind it
    x = K.px_(6.72)
    c.r(x - 19, 17, x + 19, 99, OUT); c.r(x - 18, 18, x + 18, 99, OAK[2]); c.r(x - 18, 18, x + 18, 18, OAK[4]); c.r(x - 18, 18, x - 18, 98, OAK[4]); c.r(x - 15, 21, x + 15, 99, OUT); c.r(x - 14, 22, x + 14, 98, '#1d1418' if not night else '#241a1c')
    for n, y in enumerate((90, 81, 72, 63, 54)):
        q = max(0, 3 - n); c.r(x + 1, y, x + 14, y + 8, OAK[max(0, q - 1)] if n < 4 else '#1d1418'); c.r(x + 1, y, x + 14, y + 1, OAK[q + 1] if n < 4 else OAK[0]); c.r(x + 5, y, x + 11, y + 1, ('#8c383a', '#6e2c30', '#50242a', '#3a1c22', '#2a161a')[n]); c.r(x + 5, y + 2, x + 11, y + 8, ('#6a2a2e', '#50222a', '#3a1c22', '#2a161a', '#1d1418')[n])
    for y in range(26, 92):
        c.r(x + 14, y, x + 14, y, OAK[1])
    k = poly(c.w, c.h, [(x - 14, 22), (x + 1, 26), (x + 1, 99), (x - 14, 99)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & (xs < x - 11), OAK[5]); c.on(j & (xs > x - 2), OAK[2])
    for (a, b) in ((31, 56), (63, 92)):
        c.on(poly(c.w, c.h, [(x - 10, a - 1), (x - 3, a + 1), (x - 3, b), (x - 10, b)]), OAK[1]); c.on(poly(c.w, c.h, [(x - 9, a + 1), (x - 3, a + 2), (x - 3, b), (x - 9, b)]), OAK[2])
    disc(c, x - 2, 60, 1.6, 1.8, BRS[3])
    hang(c, cross(), K.px_(5.66) - 13, 17, .7)
    K.frame(c, DOOR, [OUT, '#5a4636', '#8a7258', '#b89c78'])
    return c


FEET = {'chimney': (58, 138), 'chimney_n': (58, 138), 'dresser': (43, 110), 'sink': (35, 70), 'worktable': (57, 66), 'rack': (35, 92), 'rack_12': (35, 92), 'rack_11': (35, 92), 'supper': (63, 79), 'supper_n': (63, 79), 'chair_E': (20, 51),
        'chair_W': (20, 51), 'chair_S': (20, 51), 'chair_N': (20, 51), 'harmonium': (46, 80), 'harmonium_n': (46, 80), 'bench': (28, 39), 'desk': (52, 76), 'desk_n': (52, 76), 'deskchair': (22, 69), 'books': (44, 114), 'kneeler': (24, 59),
        'chess': (26, 51), 'armchair': (35, 66), 'nurse': (29, 64), 'knit': (18, 27), 'coats': (28, 97), 'flourbin': (23, 55), 'rug': (83, 86), 'ragmat': (40, 29), 'dough': (22, 53), 'dough2': (22, 53), 'plate': (28, 55), 'plate_loaf': (28, 55), 'plate_cloth': (28, 55)}
MAKE = {'chimney': chimney, 'chimney_n': lambda: chimney(1), 'dresser': dresser, 'sink': sink, 'worktable': worktable, 'rack': rack, 'rack_12': lambda: rack(12), 'rack_11': lambda: rack(11), 'supper': supper, 'supper_n': lambda: supper(True),
        'chair_E': chair, 'chair_W': lambda: chair('W'), 'chair_S': lambda: chair('S'), 'chair_N': lambda: chair('N'), 'harmonium': harmonium, 'harmonium_n': lambda: harmonium(True), 'bench': bench, 'desk': desk, 'desk_n': lambda: desk(True),
        'deskchair': deskchair, 'books': books, 'kneeler': kneeler, 'chess': chess, 'armchair': armchair, 'nurse': nurse, 'knit': knit, 'coats': coats, 'flourbin': flourbin, 'rug': rug, 'ragmat': ragmat, 'dough': dough, 'dough2': lambda: dough(1),
        'plate': plate, 'plate_loaf': lambda: plate(1), 'plate_cloth': lambda: plate(2)}
WALLP = {'cross': cross}
FLAT = ('rug', 'ragmat')
DECO = ()
BOX = {'chimney': (-1.72, -.7, 1.7, .05), 'dresser': (-1.25, -.4, 1.25, 0), 'sink': (-.98, -.5, .98, 0), 'worktable': (-1.65, -.6, 1.65, 0), 'rack': (-.98, -.4, .9, 0), 'supper': (-1.78, -.7, 1.78, 0), 'chair_E': (-.42, -.25, .42, 0),
       'chair_W': (-.42, -.25, .42, 0), 'chair_S': (-.45, -.25, .45, 0), 'chair_N': (-.45, -.2, .45, 0), 'harmonium': (-1.28, -.5, 1.28, 0), 'bench': (-.7, -.22, .7, 0), 'desk': (-1.45, -.55, 1.45, 0), 'deskchair': (-.5, -.18, .5, 0),
       'books': (-1.25, -.4, 1.25, 0), 'kneeler': (-.62, -.4, .6, 0), 'chess': (-.55, -.4, .55, 0), 'armchair': (-.85, -.45, .85, 0), 'nurse': (-.62, -.4, .66, 0), 'knit': (-.45, -.3, .45, 0), 'coats': (-.5, -.35, .5, 0), 'flourbin': (-.5, -.4, .5, 0)}
PLACE = [('books', 1.42, .62), ('harmonium', 4.0, .98), ('bench', 3.9, 1.95), ('kneeler', 6.02, 2.65), ('dresser', 9.2, .62), ('sink', 11.45, .85), ('chimney', 14.25, 1.0), ('ragmat', 9.18, 7.28), ('deskchair', 2.3, 3.0), ('desk', 2.3, 3.85),
         ('flourbin', 8.45, 2.75), ('worktable', 11.7, 3.75), ('rack', 14.85, 4.35), ('rug', 2.98, 7.2), ('armchair', 1.35, 6.35), ('chess', 3.0, 6.25), ('nurse', 4.68, 6.35), ('knit', 3.95, 7.3), ('coats', 6.58, 7.75), ('chair_S', 12.05, 5.75),
         ('chair_S', 13.75, 5.75), ('supper', 12.9, 6.75), ('chair_E', 10.6, 6.6), ('chair_W', 15.2, 6.6), ('chair_N', 12.9, 7.65)]
KEY, PIC, PRE, HER = 'home_hale', 'room_hale', 'ha_', (9.4, 4.7)
SPOTS = {'the dough': (11.7, 4.65), 'Ida at her table': (11.7, 2.75), 'the stove': (13.3, 1.7), 'the oven': (14.7, 1.7), 'Hale': (4.75, 3.7), 'the hymn sheets': (5.0, 1.6), 'his books': (1.5, 1.5), 'the kneeler': (6.02, 3.1), 'the stairs': (6.75, .8),
         'the rack': (14.7, 4.9), 'the pumpkins': (9.5, 4.6), 'the chess': (3.0, 5.4), 'Ida at the rack': (13.7, 4.9), 'the supper table': (11.1, 5.6), 'the basket': (4.95, 7.3)}
GLOW = [(3.4, 3.85, 62, 150, (255, 214, 140), .7), (4.0, .98, 62, 120, (255, 206, 130), .66), (15.1, 1.0, 34, 130, (255, 142, 66), .7), (12.5, 6.75, 60, 175, (255, 208, 136), .72), (8.6, 4.6, 0, 280, (226, 176, 130), .22)]
EXTRA = """home:{hale:[4.75,3.7],ida:[11.7,2.75]},as:{ha_worktable:'in_table',ha_harmonium:'in_piano'},
  seat:{ha_chair_E:{f:'E',dx:.04},ha_chair_W:{f:'W',dx:.04},ha_chair_S:{f:'S',lift:1},ha_chair_N:{f:'N',dz:.2},ha_armchair:{f:'E',dx:.12,lift:2},ha_nurse:{f:'W',dx:.1,lift:2},ha_bench:{f:'N',dz:-.06,lift:3},ha_deskchair:{f:'S',lift:10}}"""

K.roomy(MAKE, FEET, ('chimney', 'chimney_n', 'worktable', 'supper', 'supper_n', 'harmonium', 'harmonium_n', 'desk', 'desk_n', 'coats', 'flourbin', 'knit', 'rug', 'dough', 'dough2', 'plate', 'plate_loaf', 'plate_cloth', 'books', 'nurse', 'armchair'))
