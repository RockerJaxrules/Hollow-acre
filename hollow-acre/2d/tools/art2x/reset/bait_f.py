"""bait_f.py: Lindqvist's Bait & Tackle from inside, half of it on posts over the pond. Otto lies about fish and never about the water, and his chair stands with its back to the window.

12 paces by 8. roomkit_f.py gives the beam, the side walls and the boards of the floor; every piece is drawn here by itself: its own silhouette, its own wood or tin, its own
wear. Light from the upper left; by night a boat lamp on the counter, the tank's own green light and the stove, each its own pool.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture
from carp_f import P, grain, stamp                                                                          # an outlined shape in one colour, short strokes along the wood: lines too

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#2c2a2a', '#5a554e', '#797166', '#948a7a', '#b3a996']                                   # the floor: dock boards, grey as driftwood
FLOORC = '#797166'
AQU = ['#4a6a68', '#6f9490', '#8eb2aa', '#a9c8bc', '#c8dfd0']                                   # the walls: the green of old boats
WHT = ['#8a8a80', '#bcbaaa', '#dcd8c6', '#f0ecda', '#fdfaee']                                   # white lead, chalking
SPR = ['#33241e', '#5e4634', '#876a4e', '#ab8c68', '#ccb08a', '#e8d4b0']                        # spruce, bleached by water
TAR = ['#1c1618', '#38292a', '#543e38', '#725649', '#93735f', '#b59880']                        # tarred oak
MHG = ['#2c1412', '#5a271c', '#873f28', '#ad5e38', '#cc8650', '#ecba80']                        # varnished, his grandfather's
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']
ZNC = ['#2b3038', '#525c66', '#7d8890', '#a5b0b2', '#ccd4d0', '#f0f4ec']
RED = ['#4c1a1c', '#842c28', '#b84436', '#d86c4c', '#f0a07c']
YEL = ['#6e4a18', '#a8761e', '#dca42c', '#f4c848', '#fce890']                                   # oilskin
NAV = ['#1c2c3e', '#2f4a60', '#4c7084', '#7a9eaa', '#b4d0d0']
GRN = ['#1e3430', '#2f5248', '#4b7662', '#78a07e', '#b0c8a0']
WAT = ['#1e4a4a', '#2f6e68', '#4c9486', '#7abaa2', '#b8e0c4']                                   # the tank
ROP = ['#5c4630', '#8c6e48', '#b89864', '#dcc08c', '#f2e0b4']
PAP = ['#a08c68', '#cdb98e', '#e8dab4', '#f8f0d6', '#fffcee']
WP, DP, DOOR, WIN = 12, 8, 6, (3.05,)


# ---------------------------------------------------------------- along the back
def rods():
    """rods in a rack cut from a ship's ladder: bamboo, greenheart, one of steel; reels at five heights; one is a boy's. Canvas 66 x 112, foot (33, 104)"""
    w, h, F = 66, 112, 104
    c = Cv(w, h)
    c.r(4, F - 12, 61, F, OUT); c.r(5, F - 11, 60, F - 8, TAR[4]); c.r(5, F - 11, 60, F - 11, TAR[5]); c.r(5, F - 7, 60, F - 1, TAR[2]); c.r(5, F - 7, 60, F - 7, TAR[3]); c.r(5, F - 2, 60, F - 1, TAR[1])
    for x in (4, 56):
        c.r(x, 34, x + 5, F - 10, OUT); c.r(x + 1, 35, x + 4, F - 11, TAR[3]); c.r(x + 1, 35, x + 1, F - 11, TAR[5]); c.r(x + 4, 35, x + 4, F - 11, TAR[1])
    for i, (x, t, q, reel, rq) in enumerate(((13, 4, YEL, 66, BRS), (21, 12, MHG, 74, IRN), (29, 2, GRN, 62, BRS), (37, 16, SPR, 72, ZNC), (45, 6, RED, 67, BRS), (52, 30, NAV, 78, IRN))):
        c.r(x - 1, t, x + 1, 52, OUT); c.r(x, t + 1, x, 52, q[3]); c.r(x - 1, 50, x + 2, F - 10, OUT); c.r(x, 50, x + 1, F - 11, q[2]); c.r(x, 50, x, F - 11, q[4 if len(q) > 4 else 3])
        for y in range(t + 4, 60, 11):                                                                        # its rings, whipped on
            c.r(x + 1, y, x + 3, y + 2, OUT); c.px(x + 2, y + 1, ZNC[5]); c.r(x, y, x, y + 2, RED[2] if i != 4 else WHT[3])
        c.r(x - 1, 82, x + 2, F - 10, OUT); c.r(x, 83, x + 1, F - 11, ROP[3]); c.r(x, 83, x, F - 11, ROP[4]); c.r(x, 86, x + 1, 86, ROP[1]); c.r(x, 90, x + 1, 90, ROP[1])                     # cork
        disc(c, x + 1, reel, 3.4, 3.4, rq[2]); c.on(ell(w, h, x + 1, reel, 3.6, 3.6) & (sum(grid(w, h)) < x + reel - 1), rq[3 if rq is BRS else 5]); c.r(x + 1, reel, x + 5, reel, rq[1]); c.r(x + 5, reel - 1, x + 6, reel + 1, OUT); c.px(x + 5, reel, ROP[4])
    for y in (40, 58):
        c.r(4, y, 61, y + 5, OUT); c.r(5, y + 1, 60, y + 4, TAR[3]); c.r(5, y + 1, 60, y + 1, TAR[5]); c.r(5, y + 4, 60, y + 4, TAR[1])
    return c


def tank():
    """the live bait: a glass box in a frame of tarred oak on two trestles, its water green. The minnows hang all one way, heads to the lower left, very still. Canvas 112 x 84, foot (56, 76)"""
    w, h, F = 112, 84, 76
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (14, 86):                                                                                        # trestles
        P(c, [(x + 2, 48), (x + 7, 48), (x + 1, F), (x - 5, F)], TAR[3]); P(c, [(x + 6, 48), (x + 11, 48), (x + 17, F), (x + 11, F)], TAR[2]); c.r(x - 1, 62, x + 13, 65, OUT); c.r(x, 63, x + 12, 64, TAR[4])
    c.r(44, 56, 66, F - 1, OUT); c.r(45, 57, 65, F - 2, ZNC[2]); c.r(45, 57, 47, F - 2, ZNC[4]); c.r(63, 57, 65, F - 2, ZNC[1]); c.r(43, 55, 67, 58, OUT); c.r(44, 56, 66, 57, ZNC[3]); c.r(44, 56, 60, 56, ZNC[5]); c.r(45, 66, 65, 66, ZNC[1])            # the pail that catches the drip
    c.r(4, 10, 107, 52, OUT); c.r(5, 11, 106, 51, TAR[3]); c.r(5, 11, 106, 11, TAR[5]); c.r(5, 11, 6, 51, TAR[4]); c.r(5, 48, 106, 51, TAR[2]); c.r(5, 48, 106, 48, TAR[4]); c.r(105, 12, 106, 51, TAR[1])
    c.r(9, 14, 102, 47, OUT); k = rect(w, h, 10, 15, 101, 46)
    for y in range(15, 47):
        c.r(10, y, 101, y, M(WAT[3], WAT[1], ((y - 15) // 5 * 5) / 30.))
    c.r(10, 15, 101, 18, '#d8ece0'); c.r(10, 19, 101, 19, WAT[4]);                                                                                          # air, then the skin of the water
    for (x, y, r) in ((14, 45, 3), (21, 46, 2), (28, 45, 4), (38, 46, 3), (47, 45, 2), (55, 46, 4), (66, 45, 3), (76, 46, 3), (84, 45, 4), (93, 46, 3), (99, 45, 2)):                           # gravel
        c.on(ell(w, h, x, y, r + 1, 2.2) & k, ('#b09c74', '#8f8468', '#c8b88c')[x % 3])
    for (x, n, s) in ((90, 20, 1), (95, 14, -1), (86, 11, -1), (70, 9, 1)):                                          # weed
        for t in range(n):
            u = x + int(round(1.6 * np.sin(t * .5) * s)); c.r(u, 44 - t, u + 1, 44 - t, GRN[2 if t % 3 else 3])
    for (x, y, d) in ((22, 37, 0), (33, 32, 1), (30, 41, 1), (42, 36, 0), (47, 28, 1), (54, 40, 0), (57, 33, 1), (66, 37, 0), (68, 27, 1), (77, 32, 0), (79, 40, 1), (41, 24, 0)):                  # all of them, heads down left
        q = (ZNC[5], ZNC[3], NAV[1]) if d else (ZNC[4], ZNC[2], NAV[0])
        stamp(c, x, y - 2, (('......a.', '.....a.b', '..aaab..', '.aaaab..', 'eaabb...', '.bb.....'), ('........', '.aaaa..a', 'eaaaabb.', '.bbbb..b'), ('....a.b', '.....a.', '...aab.', '..aab..', '.aaab..', '.aab...', 'eab....'))[(x * 5 + y) % 3], {'a': q[0], 'b': q[1], 'e': q[2]})
    for t in range(14):                                                                                       # the light on the glass
        c.r(30 - t, 20 + t, 33 - t, 20 + t, WAT[4]); t < 9 and c.px(38 - t, 20 + t, WAT[4])
    c.r(70, 3, 73, 24, OUT); c.r(71, 4, 72, 24, BRS[2]); c.r(71, 4, 71, 24, BRS[3]); c.r(70, 3, 86, 6, OUT); c.r(71, 4, 85, 5, BRS[2]); c.r(71, 4, 85, 4, BRS[3]); c.r(83, 5, 86, 11, OUT); c.r(84, 6, 85, 10, BRS[2])                                  # the pipe from the pond
    for (x, y) in ((71, 28), (73, 32), (70, 35), (72, 39)):
        c.r(x, y, x + 1, y + 1, '#e8f8ec')
    bar(c, (12, 9), (32, 3), 1, SPR[4]); c.on((np.hypot(xs - 38, ys - 7) < 6.4) & (np.hypot(xs - 38, ys - 7) > 4) & (ys < 11), OUT); c.on((np.hypot(xs - 38, ys - 7) < 5.6) & (np.hypot(xs - 38, ys - 7) > 4.6) & (ys < 11), ZNC[4])                       # the dip net, laid across
    for x in range(34, 43, 2):
        c.r(x, 5, x, 10, WHT[2])
    return c


def spools():
    """line, by the yard: his grandfather's apothecary case with spools in every colour, reels in their boxes, and one drawer that says nothing. Canvas 96 x 112, foot (48, 104)"""
    w, h, F = 96, 112, 104
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(7, F - 5, 88, F, OUT); c.r(8, F - 4, 87, F - 1, MHG[1])
    c.r(5, 12, 90, F - 4, OUT); c.r(6, 13, 89, F - 5, MHG[3]); c.r(6, 13, 7, F - 5, MHG[4]); c.r(88, 13, 89, F - 5, MHG[1])
    P(c, [(6, 3), (89, 3), (93, 12), (2, 12)], MHG[4]); c.r(7, 4, 88, 4, MHG[5]); c.r(2, 11, 93, 15, OUT); c.r(3, 12, 92, 14, MHG[2]); c.r(3, 12, 92, 12, MHG[5])
    c.r(10, 18, 85, 66, OUT); c.r(11, 19, 84, 65, MHG[0])
    cols = (RED, YEL, NAV, WHT, GRN, ROP)
    for j, y in enumerate((33, 49, 65)):
        c.r(10, y, 85, y + 3, OUT); c.r(11, y + 1, 84, y + 2, MHG[3]); c.r(11, y + 1, 84, y + 1, MHG[5])
        x = 13
        for i in range(6):
            if (i, j) in ((4, 1), (1, 2)):                                                                    # a reel's box, a gap where the good line was
                j == 1 and (c.r(x, y - 9, x + 10, y, OUT), c.r(x + 1, y - 8, x + 9, y - 1, NAV[2]), c.r(x + 1, y - 8, x + 9, y - 8, NAV[4]), disc(c, x + 5, y - 4, 1.6, 1.6, BRS[3]))
                x += 12; continue
            q = cols[(i * 2 + j * 3 + i // 3) % 6]
            c.r(x, y - 12, x + 10, y - 9, OUT); c.r(x + 1, y - 11, x + 9, y - 10, SPR[5]); c.r(x + 1, y - 10, x + 9, y - 10, SPR[3]); c.r(x + 1, y - 9, x + 9, y - 2, OUT); c.r(x + 2, y - 8, x + 8, y - 3, q[2]); c.r(x + 2, y - 8, x + 3, y - 3, q[4]); c.r(x + 8, y - 8, x + 8, y - 3, q[1]); c.r(x + 2, y - 6, x + 8, y - 6, q[1]); c.r(x + 2, y - 4, x + 8, y - 4, q[1]); c.r(x, y - 3, x + 10, y, OUT); c.r(x + 1, y - 2, x + 9, y - 1, SPR[4]); c.r(x + 1, y - 1, x + 9, y - 1, SPR[2])
            x += 12
    for j, y in enumerate((71, 86)):                                                                           # six drawers
        for i, a in enumerate((9, 36, 63)):
            c.r(a, y, a + 24, y + 12, OUT); c.r(a + 1, y + 1, a + 23, y + 11, MHG[2]); c.r(a + 1, y + 1, a + 23, y + 1, MHG[4]); c.r(a + 1, y + 1, a + 1, y + 11, MHG[3]); c.r(a + 1, y + 11, a + 23, y + 11, MHG[1])
            c.r(a + 7, y + 3, a + 17, y + 7, OUT); c.r(a + 8, y + 4, a + 16, y + 6, PAP[3] if (i, j) != (2, 1) else MHG[1]); c.r(a + 10, y + 8, a + 14, y + 10, BRS[2]); c.r(a + 10, y + 8, a + 14, y + 8, BRS[3])
            if (i, j) != (2, 1):                                                                              # a line of his hand on each card
                c.r(a + 9, y + 5, a + 14 - (i + j) % 3, y + 5, IRN[2])
    return c


def stove(lit=False):
    """a cabin stove off a lake boat, with a rail so the coffee stays on. Canvas 58 x 134, foot (29, 126)"""
    w, h, F = 58, 134, 126
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(33, 1, 42, 78, OUT); c.r(34, 1, 41, 78, IRN[2]); c.r(35, 1, 36, 78, IRN[4]); c.r(40, 1, 41, 78, IRN[1]); c.r(31, 1, 44, 4, OUT); c.r(32, 2, 43, 3, IRN[3]); c.r(32, 2, 43, 2, IRN[5]); c.r(32, 34, 43, 37, OUT); c.r(33, 35, 42, 36, IRN[3]); disc(c, 38, 56, 2.6, 2.6, BRS[2]); bar(c, (38, 56), (47, 56), 1, IRN[4])
    c.r(3, F - 8, 54, F, OUT); c.r(4, F - 7, 53, F - 4, '#a8a69c'); c.r(4, F - 7, 53, F - 7, '#cac8bc'); c.r(4, F - 3, 53, F - 1, '#6e6c68'); c.r(20, F - 7, 20, F - 1, '#6e6c68'); c.r(37, F - 7, 37, F - 1, '#6e6c68')
    for x in (9, 43):
        c.r(x, F - 18, x + 5, F - 5, OUT); c.r(x + 1, F - 17, x + 4, F - 6, IRN[2]); c.r(x + 1, F - 17, x + 1, F - 6, IRN[4])
    c.r(6, 84, 51, F - 14, OUT); c.r(7, 85, 50, F - 15, NAV[1]); c.r(7, 85, 9, F - 15, NAV[2]); c.r(48, 85, 50, F - 15, NAV[0]); c.r(7, 85, 50, 86, NAV[0]); c.r(7, F - 17, 50, F - 15, NAV[0])                                                # blue enamel
    c.r(13, 89, 36, 106, OUT); c.r(14, 90, 35, 105, NAV[2]); c.r(14, 90, 35, 90, NAV[4]); c.r(14, 90, 14, 105, NAV[3]); c.r(18, 94, 31, 101, OUT); c.r(19, 95, 30, 100, '#ff9a3c' if lit else '#4a241e')
    for x in (22, 26, 30):
        c.r(x, 94, x, 101, OUT)
    lit and c.r(19, 99, 30, 100, '#ffe08a'); c.r(39, 90, 47, 97, OUT); c.r(40, 91, 46, 96, NAV[2]); c.r(40, 91, 46, 91, NAV[4]); c.r(39, 100, 47, 106, OUT); c.r(40, 101, 46, 105, IRN[2]); c.r(42, 93, 44, 93, BRS[3]); c.r(36, 97, 38, 99, BRS[3])
    P(c, [(7, 74), (50, 74), (54, 82), (3, 82)], IRN[3]); c.r(8, 75, 49, 75, IRN[5]); c.r(3, 81, 54, 85, OUT); c.r(4, 82, 53, 84, IRN[2]); c.r(4, 82, 44, 82, IRN[4])
    k = poly(w, h, [(13, 60), (25, 60), (29, 79), (9, 79)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (xs * 4 + ys < 128), RED[3]); c.on(j & (xs - ys // 4 > 7), RED[1]); c.r(12, 77, 26, 78, RED[1]); c.r(14, 56, 24, 60, OUT); c.r(15, 57, 23, 59, RED[3]); c.r(18, 53, 20, 56, OUT); c.r(19, 54, 19, 55, BRS[3])   # the coffee pot
    P(c, [(3, 63), (6, 62), (13, 71), (11, 75)], RED[2]); c.on((np.hypot(xs - 28, ys - 68) < 6) & (np.hypot(xs - 28, ys - 68) > 3.2) & (xs > 26), OUT); c.on((np.hypot(xs - 28, ys - 68) < 5) & (np.hypot(xs - 28, ys - 68) > 4) & (xs > 27), IRN[4])
    for x in (6, 51):
        c.r(x, 69, x + 1, 82, OUT); c.r(x, 70, x, 80, BRS[3])
    c.r(5, 78, 52, 80, OUT); c.r(6, 79, 51, 79, BRS[3])                                                          # the rail
    return c


# ---------------------------------------------------------------- the floor
def counter(lit=False):
    """his counter: the forward half of a rowing boat, stood on her keel, a plank across the gunwales. Red lead to the waterline, white above; her stem points at the door. On it a
    reel in pieces, a tin of worms in moss, a jar of hooks and a boat's lamp. Canvas 134 x 94, foot (66, 84)"""
    w, h, F = 134, 94, 84
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (24, 90):                                                                                        # the chocks she sits on
        c.r(x, F - 10, x + 15, F, OUT); c.r(x + 1, F - 9, x + 14, F - 1, TAR[2]); c.r(x + 1, F - 9, x + 14, F - 9, TAR[4])
    k = poly(w, h, [(8, 46), (120, 46), (131, 40), (122, 66), (110, F - 5), (20, F - 5), (11, 66)]); c.on(k, OUT); j = k & ~edge(k)
    L = ((46, WHT[2]), (54, WHT[3]), (62, RED[2]), (70, RED[2]))                                                 # her strakes, lapped
    for i, (y, q) in enumerate(L):
        m = j & (ys >= y) & (ys < y + 8); c.on(m, q); s = y + 7 - np.clip((xs - 100) / 9., 0, 3); s = np.round(s).astype(int)
        c.on(j & (ys == s), (WHT[0] if i < 2 else RED[0])); c.on(j & (ys == s + 1), (WHT[4] if i < 1 else RED[4] if i == 1 else RED[3]))
    c.on(j & (ys >= 70) & (xs > 96), RED[1]); c.on(j & (ys < 62) & (xs > 112), WHT[1]); c.on(j & (ys < 46), WHT[3])
    for x in (26, 46, 66, 86, 104):                                                                             # copper rivets on her ribs
        for y in (51, 59, 67, 75):
            c.px(x, y, '#c87c4c' if y > 60 else '#8c7c64')
    for (x, y, n) in ((34, 57, 5), (74, 50, 4), (57, 66, 5), (92, 58, 4), (20, 64, 4)):                           # worn to the plank
        c.r(x, y, x + n, y, SPR[3]); c.r(x + 1, y + 1, x + n - 1, y + 1, SPR[2])
    P(c, [(120, 47), (127, 36), (131, 38), (124, 64), (112, F - 3), (108, F - 3)], TAR[3]); c.r(127, 38, 128, 42, TAR[5]); c.on(poly(w, h, [(121, 48), (127, 38), (128, 38), (120, 60)]), TAR[4])
    j = P(c, [(11, 28), (116, 28), (122, 43), (4, 43)], SPR[4]); c.on(j & (ys == 29), SPR[5]); c.on(j & (ys == 35), SPR[2]); c.on(j & (ys == 36), SPR[5]); grain(c, j & (ys > 29), SPR[3], 22, 7)                                 # the plank
    c.r(4, 42, 122, 47, OUT); c.r(5, 43, 121, 46, SPR[3]); c.r(5, 43, 121, 43, SPR[5]); c.r(5, 46, 121, 46, SPR[1])
    # worms: a tin, moss, a trowel in it
    c.r(13, 24, 33, 39, OUT); c.r(14, 25, 32, 38, GRN[2]); c.r(14, 25, 16, 38, GRN[3]); c.r(30, 25, 32, 38, GRN[1]); c.r(14, 30, 32, 34, PAP[3]); c.r(19, 32, 22, 32, RED[2]); c.r(22, 31, 24, 31, RED[2]); c.r(24, 32, 27, 32, RED[2]); k = ell(w, h, 23, 24, 10.4, 4); c.on(k, OUT); c.on(k & ~edge(k), '#4a3226')
    for (x, y) in ((16, 23), (20, 22), (26, 23), (29, 24), (23, 25), (18, 25)):
        c.r(x, y, x + 2, y, GRN[3]); c.px(x, y - 1, GRN[4])
    bar(c, (27, 23), (34, 10), 2, MHG[3], MHG[5])
    # a reel, taken to pieces on a cloth
    P(c, [(41, 32), (70, 32), (73, 41), (39, 41)], NAV[2]); c.r(43, 33, 69, 33, NAV[3]); c.r(40, 40, 72, 40, NAV[1]); disc(c, 49, 35, 5, 3.6, BRS[2]); disc(c, 48, 34.4, 3, 2, BRS[3], None); c.px(49, 35, OUT)
    disc(c, 61, 36, 3.6, 2.6, ZNC[4]); c.px(61, 36, OUT); c.r(66, 34, 68, 35, OUT); c.px(67, 34, BRS[3]); c.r(54, 39, 58, 39, ZNC[5]); c.r(67, 38, 68, 38, BRS[3])
    # hooks in a jar, a bell to ring
    c.r(78, 21, 90, 39, OUT); c.r(79, 22, 89, 38, '#a8c4c0'); c.r(79, 22, 80, 38, '#e8f4ec'); c.r(77, 18, 91, 22, OUT); c.r(78, 19, 90, 21, RED[2]); c.r(78, 19, 90, 19, RED[4])
    c.r(79, 32, 89, 38, IRN[3])
    for (x, y) in ((80, 33), (83, 34), (86, 33), (88, 35), (81, 36), (85, 37)):                                       # hooks, half a jar of them
        c.r(x, y, x + 1, y, IRN[5]); c.px(x, y + 1, IRN[1])
    c.r(81, 24, 88, 34, OUT); c.r(82, 25, 87, 33, PAP[3]); stamp(c, 83, 26, ('..OO', '...O', '...O', 'O..O', 'O..O', '.OO.'), {'O': IRN[1]}); c.r(79, 22, 79, 38, '#e8f4ec')
    # the lamp, brass, with its guard
    x = 105; c.r(x - 8, 33, x + 8, 39, OUT); c.r(x - 7, 34, x + 7, 38, BRS[2]); c.r(x - 7, 34, x + 7, 34, BRS[3]); c.r(x - 7, 37, x + 7, 38, BRS[1]); c.on(ell(w, h, x, 25, 7.4, 9), OUT)
    k = ell(w, h, x, 25, 6.3, 7.9); c.on(k, '#ffd878' if lit else '#b4ccc8'); c.on(k & (xs < x - 2), '#ffeaa8' if lit else '#e0f0ea'); lit and c.on(ell(w, h, x, 27, 2.6, 4.4), '#fffbe2'); c.r(x, 27, x, 30, '#e8802c' if lit else IRN[2])
    c.r(x - 7, 25, x + 7, 25, BRS[1]); c.r(x - 5, 12, x + 5, 17, OUT); c.r(x - 4, 13, x + 4, 16, BRS[2]); c.r(x - 4, 13, x + 1, 13, BRS[3])
    c.on((np.hypot(xs - x, (ys - 11) * 1.) < 7.4) & (np.hypot(xs - x, ys - 11) > 5) & (ys < 12), OUT); c.on((np.hypot(xs - x, ys - 11) < 6.6) & (np.hypot(xs - x, ys - 11) > 5.6) & (ys < 12), BRS[3])
    return c


def chair():
    """Otto's chair: a captain's chair, its back to the water, a flat red cushion, one arm rubbed pale by his thumb. Canvas 54 x 66, foot (27, 58)"""
    w, h, F = 54, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h)
    for (x, q) in ((13, 1), (36, 1)):
        P(c, [(x, 38), (x + 4, 38), (x + 4, F - 8), (x, F - 8)], MHG[q])
    P(c, [(10, 40), (15, 40), (11, F), (6, F)], MHG[3]); P(c, [(38, 40), (43, 40), (47, F), (42, F)], MHG[2]); c.r(10, 49, 43, 52, OUT); c.r(11, 50, 42, 51, MHG[3])
    for x in range(10, 45, 6):                                                                                # spindles
        c.r(x, 12, x + 2, 35, OUT); c.r(x + 1, 12, x + 1, 35, MHG[4 if x < 30 else 3])
    k = (np.hypot((xs - 27) / 23., (ys - 20) / 15.) < 1) & ~(np.hypot((xs - 27) / 18.4, (ys - 22) / 11.) < 1) & (ys < 24); c.on(k, OUT); j = k & ~edge(k); c.on(j, MHG[3]); c.on(j & (ys < 9), MHG[5]); c.on(j & (ys >= 9) & (ys < 12), MHG[4])     # the bow, round to the arms
    P(c, [(3, 20), (9, 20), (10, 34), (3, 33)], MHG[4]); c.r(4, 21, 8, 22, '#f4dcb0'); P(c, [(45, 20), (51, 20), (51, 33), (44, 34)], MHG[3]); c.r(46, 21, 50, 21, MHG[5])
    c.r(5, 33, 8, 40, OUT); c.r(6, 34, 7, 40, MHG[3]); c.r(46, 33, 49, 40, OUT); c.r(47, 34, 48, 40, MHG[2])
    k = poly(w, h, [(9, 33), (45, 33), (49, 41), (45, 44), (9, 44), (5, 41)]); c.on(k, OUT); c.on(k & ~edge(k), MHG[3]); c.r(8, 42, 46, 43, MHG[1])
    k = poly(w, h, [(12, 31), (42, 31), (45, 39), (9, 39)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (ys < 34), RED[3]); c.on(j & (ys > 37), RED[1]); c.on(j & ((xs % 7 == 3) | (ys == 35)), RED[1]); c.on(j & (xs % 7 == 4) & (ys < 37), RED[3])
    return c


def cooler():
    """the ice chest, red, dented by somebody's truck; bottles to the neck in ice. Canvas 76 x 66, foot (38, 58)"""
    w, h, F = 76, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h)
    P(c, [(9, 6), (66, 6), (70, 22), (5, 22)], RED[1]); c.r(10, 7, 65, 7, RED[3]); c.r(13, 10, 62, 19, ZNC[2]); c.r(13, 10, 62, 10, ZNC[1]); c.r(13, 19, 62, 19, ZNC[4])                                                # its lid, thrown back
    c.r(4, 21, 71, 32, OUT); c.r(5, 22, 70, 31, ZNC[1])
    rng = np.random.default_rng(4)
    for _ in range(46):                                                                                       # ice
        x, y = int(rng.integers(6, 66)), int(rng.integers(24, 31)); c.r(x, y, x + 3, y + 2, ('#c4dce0', '#e8f6f4', '#9cbcc6')[int(rng.integers(0, 3))])
    for (x, t, q) in ((12, 15, GRN), (22, 18, MHG), (33, 14, GRN), (43, 18, YEL), (54, 16, MHG)):
        c.r(x, t, x + 4, t + 8, OUT); c.r(x + 1, t + 2, x + 3, t + 8, q[2]); c.px(x + 1, t + 4, q[4]); c.r(x + 1, t, x + 3, t + 1, WHT[3]); P(c, [(x, t + 7), (x + 4, t + 7), (x + 7, t + 11), (x + 7, 30), (x - 3, 30), (x - 3, t + 11)], q[2]); c.r(x - 1, t + 11, x - 1, 28, q[4])
    c.r(3, 30, 72, F, OUT); c.r(4, 31, 71, 33, ZNC[3]); c.r(4, 31, 71, 31, ZNC[5]); c.r(4, 34, 71, F - 1, RED[2]); c.r(4, 34, 6, F - 1, RED[3]); c.r(69, 34, 71, F - 1, RED[1]); c.r(4, F - 5, 71, F - 1, RED[1]); c.r(4, 34, 71, 34, RED[0])
    for (x, y) in ((8, 38), (8, 50), (67, 38), (67, 50)):
        c.px(x, y, RED[4])
    k = ell(w, h, 38, 44, 17, 6.6); c.on(k, WHT[3]); c.on(k & ~ell(w, h, 38.6, 44.8, 16.4, 6), WHT[4])                                                                                      # a snowflake on a white oval: cold
    for (dx, dy) in ((1, 0), (0, 1), (.7, .7), (.7, -.7)):
        for t in range(-5, 6):
            u, v = int(round(38 + dx * t)), int(round(44 + dy * t * .9)); abs(v - 44) < 6 and c.px(u, v, NAV[2])
    c.on(ell(w, h, 60, 48, 5, 3.4), RED[1]); c.on(ell(w, h, 61, 49, 3.6, 2.4), RED[3]); c.r(17, 31, 27, 35, OUT); c.r(18, 32, 26, 34, BRS[3]); c.r(18, 34, 26, 34, BRS[1])
    for x in (8, 60):
        c.r(x, F - 1, x + 8, F, OUT)
    return c


def floats():
    """floats, loose, by the handful: red and white, cork, and three of green glass, in a flat bin on barrel ends. Canvas 96 x 70, foot (48, 62)"""
    w, h, F = 96, 70, 62
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (14, 60):                                                                                        # half barrels under it
        k = poly(w, h, [(x, 40), (x + 22, 40), (x + 19, F), (x + 3, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, TAR[3]); c.on(j & (xs < x + 7), TAR[4]); c.on(j & (xs > x + 15), TAR[2]); c.r(x + 7, 41, x + 7, F - 1, TAR[1]); c.r(x + 14, 41, x + 14, F - 1, TAR[1]); c.on(j & (ys > 47) & (ys < 51), IRN[3]); c.on(j & (ys == 48), IRN[5])
    P(c, [(8, 14), (87, 14), (92, 34), (3, 34)], SPR[2]); c.r(12, 17, 83, 32, SPR[0])
    B = [(16, 22, 0), (28, 19, 1), (39, 21, 0), (50, 19, 2), (62, 20, 0), (73, 19, 1), (81, 23, 0), (22, 28, 2), (33, 28, 0), (45, 28, 1), (57, 28, 0), (68, 27, 2), (77, 30, 1), (13, 31, 1), (86, 31, 0), (39, 33, 0), (51, 34, 1), (27, 34, 1), (63, 34, 1), (71, 35, 0)]
    for (x, y, s) in B:
        r = 5.2 if s == 2 else 4.4
        s != 1 and disc(c, x, y, r, r, WHT[3] if s == 0 else WAT[2]); k = ell(w, h, x, y, r + .25, r + .25)
        if s == 0:                                                                                           # half red
            c.on(k & (ys < y), RED[2]); c.on(k & (ys < y - 1) & (xs < x), RED[3]); c.px(x - 2, y - 2, RED[4]); c.r(x - 4, y, x + 4, y, OUT); c.on(k & (ys > y + 1) & (xs > x), WHT[1]); c.r(x, int(y - r) - 2, x, int(y - r) - 1, OUT)
        elif s == 1:                                                                                         # cork, cut across
            c.on(rect(w, h, x - 5, y - 3, x + 5, y + 4) & ~((np.abs(xs - x) == 5) & ((ys == y - 3) | (ys == y + 4))), OUT); c.r(x - 4, y - 2, x + 4, y + 3, ROP[2]); c.r(x - 4, y - 2, x + 4, y - 1, ROP[3]); c.r(x - 4, y + 3, x + 4, y + 3, ROP[1]); c.r(x - 4, y - 2, x - 2, y + 3, ROP[4]); c.r(x - 1, y - 2, x - 1, y + 3, ROP[1]); c.px(x + 1, y + 1, ROP[0]); c.px(x + 3, y, ROP[1]); c.px(x - 3, y, ROP[1])
        else:                                                                                               # glass
            c.on(k & (xs + ys > x + y + 3), WAT[1]); c.on(k & (np.hypot(xs - x + 2, ys - y + 2) < 1.7), '#e8f8ec'); c.px(x + 2, y + 3, WAT[4]); c.r(x - 1, int(y - r) - 1, x + 1, int(y - r), ROP[3])
    c.r(3, 35, 92, 47, OUT); c.r(4, 36, 91, 46, SPR[3]); c.r(4, 36, 91, 36, SPR[5]); c.r(4, 45, 91, 46, SPR[1]); grain(c, rect(w, h, 8, 38, 88, 44), SPR[2], 12, 14)
    c.r(36, 37, 60, 45, OUT); c.r(37, 38, 59, 44, NAV[2]); c.r(37, 38, 59, 38, NAV[4]); disc(c, 48, 41, 2, 2, WHT[3], None); c.r(46, 39, 50, 40, RED[2]); c.r(48, 38, 48, 38, OUT)                       # its sign: one float
    for x in (6, 88):
        c.px(x, 41, IRN[1])
    return c


def nets():
    """two landing nets stood in a keg by their handles, the hoops tipped to you and the bags hanging down outside, and a gaff between them. Canvas 62 x 92, foot (31, 84)"""
    w, h, F = 62, 92, 84
    c = Cv(w, h); ys, xs = grid(w, h)
    def tip(cx, cy, a, b, s):                                                                                 # a hoop lying at a slant
        u, v = (xs - cx) * np.cos(s) + (ys - cy) * np.sin(s), -(xs - cx) * np.sin(s) + (ys - cy) * np.cos(s)
        return np.hypot(u / a, v / b)
    bar(c, (31, 54), (31, 10), 2, IRN[4], IRN[5]); stamp(c, 29, 1, ('..OOOOOO.', '.OaaaaabO', '.OabOOObO', '.OabO.ObO', '.OabO.OO.', '.OabO....'), {'O': OUT, 'a': IRN[5], 'b': IRN[3]})                       # the gaff
    for (cx, cy, a, b, s, foot, q, L, D) in ((16, 15, 13, 6.5, .2, (27, 54), SPR, (WHT[1], WHT[3], WHT[4]), 34), (46, 24, 13, 6.2, -.22, (36, 54), MHG, (GRN[1], GRN[3], GRN[4]), 27)):
        side = 1 if cx < 30 else -1; bar(c, (cx + side * 11, cy + 2), foot, 3, q[3], q[4], q[2])
        r = tip(cx, cy, a, b, s); t = np.clip((ys - cy) / float(D), 0, 1); half = (a - 1.5) * np.sqrt(np.clip(1 - t ** 2.4, 0, 1)); mid = cx - side * 2.5 * t + side * 1.2 * np.sin(t * 3)
        k = (np.abs(xs - mid) <= half) & (ys >= cy) & (ys <= cy + D); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#5b5c55' if q is SPR else '#26433c')                           # the bag, its far side dark through the mesh
        n = np.round((xs - mid) / np.maximum(half, 1.) * 3.2 * 1.5).astype(int); z = (ys - cy)
        c.on(j & ((np.round(xs - mid * 1.).astype(int) + z) % 6 == 0), L[1]); c.on(j & ((np.round(xs - mid * 1.).astype(int) - z) % 6 == 0), L[1]); c.on(j & ((np.round(xs - mid * 1.).astype(int) + z) % 6 == 0) & ((np.round(xs - mid * 1.).astype(int) - z) % 6 == 0) & (xs < mid + 2), L[2])
        k = r <= 1.1; c.on(k, OUT); c.on(r <= 1, q[4]); c.on((r <= 1) & (ys > cy) & (xs > cx), q[3]); c.on(r <= .83, OUT); c.on(r <= .74, '#33352f' if q is SPR else '#182c28')                                          # the hoop over it, its mouth open
        c.on((r <= .74) & (ys > cy) & ((xs + ys) % 6 == 0), L[0])
    k = ((np.abs(xs - 31) < 17 + 4.5 * np.sin(np.clip((ys - 50) / 34., 0, 1) * np.pi)) & (ys >= 50) & (ys <= F)); c.on(k, OUT); j = k & ~edge(k)                                                  # the keg
    for i, x in enumerate((11, 17, 24, 31, 38, 45, 51)):
        c.on(j & (xs >= x - 1) & (xs < x + 7), TAR[(4, 4, 3, 3, 3, 2, 1)[i]]); c.on(j & (xs == x - 1 + (0 if i else -9)), TAR[1])
    for y in (58, 75):
        c.on(k & (ys >= y) & (ys < y + 5), OUT); c.on(j & (ys > y) & (ys < y + 4), IRN[3]); c.on(j & (ys == y + 1) & (xs < 36), IRN[5])
    c.on(ell(w, h, 31, 51, 17, 4.6), OUT); c.on(ell(w, h, 31, 51, 15.8, 3.5), TAR[4]); c.on(ell(w, h, 31, 51.4, 13.6, 2.4), '#1c1416')
    bar(c, (27, 52), (24, 45), 3, SPR[3], SPR[4], SPR[2]); bar(c, (36, 52), (38, 45), 3, MHG[3], MHG[4], MHG[2]); bar(c, (31, 52), (31, 42), 2, SPR[4], SPR[5])
    return c


def boat():
    """a pram keel up on two trestles, half her bottom scraped, half fresh in green; the scraper where he put it down, the pot with its brush. Canvas 146 x 76, foot (73, 68)"""
    w, h, F = 146, 76, 68
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (28, 100):
        P(c, [(x + 2, 40), (x + 7, 40), (x, F), (x - 6, F)], SPR[3]); P(c, [(x + 9, 40), (x + 14, 40), (x + 21, F), (x + 15, F)], SPR[2]); c.r(x - 1, 54, x + 16, 57, OUT); c.r(x, 55, x + 15, 56, SPR[4])
    k = poly(w, h, [(5, 44), (9, 30), (18, 18), (31, 9), (48, 5), (100, 5), (118, 10), (133, 23), (141, 40), (136, 46), (14, 48)]); c.on(k, OUT); j = k & ~edge(k); new = xs + (ys * .5) + 2 * np.sin(ys * .9) > 82
    c.on(j, SPR[3]); c.on(j & new, GRN[2])
    for (d, a) in ((9, 0), (19, 1), (30, 2)):                                                                    # her planks run end to end and close at the bow
        y = np.round(7 + d + ((xs - 74) / 68.) ** 2 * (30 - d) * .85).astype(int); c.on(j & (ys == y), SPR[1]); c.on(j & (ys == y + 1), SPR[4]); c.on(j & new & (ys == y), GRN[1]); c.on(j & new & (ys == y + 1), GRN[3])
    c.on(j & (ys < 11 + ((xs - 76) / 30.) ** 2 * 2), SPR[5]); c.on(j & new & (ys < 11 + ((xs - 76) / 30.) ** 2 * 2), GRN[4]); c.on(j & (ys > 42), SPR[2]); c.on(j & new & (ys > 42), GRN[1])
    rng = np.random.default_rng(9)
    for _ in range(16):                                                                                      # old paint that hasn't come off yet
        x, y = int(rng.integers(16, 62)), int(rng.integers(18, 42)); j[y, x] and not new[y, x] and c.r(x, y, x + int(rng.integers(1, 5)), y, RED[3])
    c.r(33, 2, 114, 8, OUT); c.r(34, 3, 113, 7, TAR[3]); c.r(34, 3, 113, 3, TAR[5]); c.r(34, 7, 113, 7, TAR[1]); c.r(77, 3, 113, 7, GRN[2]); c.r(77, 3, 113, 3, GRN[4]); c.r(77, 7, 113, 7, GRN[1])                                            # keel
    P(c, [(5, 42), (141, 40), (140, 47), (8, 50)], WHT[2]); c.r(10, 44, 136, 44, WHT[4]); c.r(12, 48, 134, 48, WHT[0])                                                                 # the rail, white
    bar(c, (36, 22), (48, 26), 3, MHG[3], MHG[5]); c.r(48, 24, 54, 31, OUT); c.r(49, 25, 53, 30, ZNC[4])                                                                             # the scraper
    c.r(66, F - 16, 82, F, OUT); c.r(67, F - 15, 81, F - 1, ZNC[3]); c.r(67, F - 15, 69, F - 1, ZNC[5]); c.r(79, F - 15, 81, F - 1, ZNC[1]); c.on(ell(w, h, 74, F - 16, 8.4, 3), OUT); c.on(ell(w, h, 74, F - 16, 7.2, 2), GRN[2]); c.r(71, F - 13, 73, F - 7, GRN[2]); c.r(71, F - 13, 71, F - 8, GRN[3])
    bar(c, (76, F - 17), (86, F - 24), 2, SPR[4], SPR[5])
    return c


def motor():
    """an outboard on its stand, cowl off: a red one, two winters older than he says. Canvas 62 x 78, foot (31, 70)"""
    w, h, F = 62, 78, 70
    c = Cv(w, h); ys, xs = grid(w, h)
    P(c, [(38, 24), (43, 24), (55, F - 6), (50, F - 6)], SPR[1]); P(c, [(20, 24), (25, 24), (29, F - 6), (24, F - 6)], SPR[1])
    c.r(27, 30, 35, 58, OUT); c.r(28, 30, 34, 57, ZNC[3]); c.r(28, 30, 29, 57, ZNC[5]); c.r(33, 30, 34, 57, ZNC[1])                                                                       # its leg, in the air
    k = ell(w, h, 31, 56, 12.4, 5); c.on(k, OUT); c.on(k & ~edge(k), ZNC[2]); c.on(ell(w, h, 28, 54.6, 7, 2), ZNC[4]); P(c, [(26, 58), (35, 58), (32, 67), (27, 66)], ZNC[2])
    P(c, [(40, 56), (44, 48), (48, 50), (45, 56)], BRS[2]); P(c, [(40, 57), (45, 57), (48, 63), (44, 65)], BRS[2]); disc(c, 41, 56.5, 2, 2, BRS[3])                                                                    # the screw
    c.r(4, 24, 55, 32, OUT); c.r(5, 25, 54, 31, SPR[3]); c.r(5, 25, 54, 25, SPR[5]); c.r(5, 30, 54, 31, SPR[1])                                                                              # the plank it's clamped to
    P(c, [(10, 30), (16, 30), (10, F), (4, F)], SPR[3]); P(c, [(46, 30), (52, 30), (58, F), (52, F)], SPR[2]); c.r(24, 22, 38, 34, OUT); c.r(25, 23, 37, 33, ZNC[2]); c.r(25, 23, 37, 23, ZNC[4]); disc(c, 31, 30, 2, 2, IRN[2])
    k = poly(w, h, [(16, 24), (13, 14), (17, 6), (26, 3), (38, 3), (46, 7), (48, 14), (46, 24)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (ys < 7), RED[4]); c.on(j & (ys >= 7) & (xs < 21), RED[3]); c.on(j & (xs > 42), RED[1]); c.on(j & (ys > 20), RED[1])
    c.r(16, 13, 45, 18, WHT[3]); c.r(16, 13, 45, 13, WHT[4]); c.r(16, 18, 45, 18, WHT[1]); c.r(20, 15, 27, 16, RED[2]); c.r(30, 15, 33, 16, RED[2]); disc(c, 31, 4, 7, 2.4, IRN[3]); c.r(26, 3, 31, 3, IRN[5]); bar(c, (14, 20), (3, 17), 3, IRN[3], IRN[5], IRN[1]); c.r(2, 16, 5, 21, OUT); c.r(3, 17, 4, 20, IRN[1])
    return c


def oilskin():
    """an oar stood in a coil of rope, and his yellow oilskin on it, the hat above; his boots, and beside them a pair two sizes longer that nobody wears. Canvas 62 x 104, foot (31, 96)"""
    w, h, F = 62, 104, 96
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(28, 3, 33, F - 8, OUT); c.r(29, 4, 32, F - 9, SPR[3]); c.r(29, 4, 29, F - 9, SPR[5])
    k = poly(w, h, [(22, 26), (39, 26), (48, 32), (53, 58), (46, 60), (43, 48), (46, 78), (16, 78), (19, 48), (15, 60), (8, 57), (14, 32)]); c.on(k, OUT); j = k & ~edge(k)
    c.on(j, YEL[2]); c.on(j & (xs < 25), YEL[3]); c.on(j & (xs > 38), YEL[1]); c.on(j & (ys > 73), YEL[1]); c.on(j & (ys < 29), YEL[4])
    for (x, a, b) in ((19, 34, 56), (42, 34, 56), (24, 58, 74), (37, 56, 75), (28, 62, 72)):
        c.r(x, a, x, b, YEL[1]); c.px(x + 1, a, YEL[4])
    c.r(31, 30, 31, 77, YEL[0]); c.r(32, 31, 32, 76, YEL[3])
    for y in (36, 47, 58):
        c.r(29, y, 33, y + 1, OUT); c.r(30, y, 32, y, WHT[3])
    P(c, [(24, 25), (38, 25), (36, 33), (31, 36), (26, 33)], NAV[1]); c.r(20, 62, 27, 63, YEL[0]); c.r(36, 62, 43, 63, YEL[0])
    k = poly(w, h, [(21, 20), (23, 11), (28, 7), (35, 7), (40, 11), (42, 20)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, YEL[2]); c.on(j & (xs < 29), YEL[3]); c.on(j & (ys < 10), YEL[4]); P(c, [(15, 19), (46, 19), (52, 25), (44, 24), (19, 24), (10, 25)], YEL[3]); c.r(19, 22, 44, 22, YEL[1])
    for (y, r, dx) in ((F - 7, 21, 0), (F - 11, 20, 1), (F - 15, 18.6, -1), (F - 18, 17.4, 0)):                          # the rope, turn on turn, each a round strand
        k = ell(w, h, 31 + dx, y, r, 6.4); c.on(k, OUT); j = k & ~edge(k); c.on(j, ROP[2]); z = ys - (y + 5.6 * np.sqrt(np.clip(1 - ((xs - 31 - dx) / r) ** 2, 0, 1)))
        c.on(j & (z < -1.6), ROP[3]); c.on(j & (z > -.8), ROP[1]); c.on(j & (z > -3.6) & ((xs - ys) % 5 == 0), ROP[1])
    c.on(ell(w, h, 31, F - 19, 12.4, 3.6), OUT); c.on(ell(w, h, 31, F - 18.6, 11, 2.4), '#2a1e1a')
    c.r(28, F - 24, 33, F - 18, OUT); c.r(29, F - 24, 32, F - 19, SPR[2])
    for (x, t, q) in ((4, F - 20, GRN), (45, F - 26, TAR)):                                                       # boots
        for d in (6, 0):
            P(c, [(x + d, t), (x + d + 6, t), (x + d + 6, F - 7), (x + d + 9, F - 4), (x + d + 9, F), (x + d, F)], q[2 if d == 0 else 1]); d == 0 and c.r(x + 1, t + 1, x + 1, F - 2, q[4]); c.r(x + d + 1, t + 1, x + d + 5, t + 2, ROP[3] if q is GRN else RED[2])
    return c


def pots():
    """two eel pots, neither like the other: the long one of split willow, bunged at the neck, and on it a fat dark one of hazel with its funnel to the door. Canvas 86 x 68, foot (43, 60)"""
    w, h, F = 86, 68, 60
    c = Cv(w, h); ys, xs = grid(w, h)
    def basket(x0, x1, cy, R, q, way, hoop, ribs):                                                               # woven: hoops bend round it, the rods run with the taper
        t = np.clip((xs - x0) / float(x1 - x0), 0, 1); r = np.interp(t, np.linspace(0, 1, len(R)), R); v = (ys - cy) / np.maximum(r, 1.); k = (np.abs(v) <= 1) & (xs >= x0) & (xs <= x1); c.on(k, OUT); j = k & ~edge(k)
        a = np.arcsin(np.clip(v, -1, 1)) / np.pi * ribs + ribs / 2.; u = xs - way * 4.5 * np.sqrt(np.clip(1 - v ** 2, 0, 1)); g = np.floor(u / hoop).astype(int); p = np.floor(a).astype(int); over = (g + p) % 2 == 0
        for (z, i) in ((v < -.45, 3), ((v >= -.45) & (v < .4), 2), (v >= .4, 1)):
            c.on(j & z & over, q[i + 1]); c.on(j & z & ~over, q[i])
        c.on(j & (a - p < .2) & (v > -.8), q[0]); f = np.mod(u, hoop); c.on(j & (f < 1) & over, q[1])
        return j
    basket(8, 72, F - 11, (10.6, 11.6, 11.4, 9.6, 7.4, 5.4, 4.6), ROP, -1, 6, 5)                                     # the long one
    c.on(ell(w, h, 9, F - 11, 5.4, 11.2), OUT); c.on(ell(w, h, 9, F - 11, 4.2, 10), ROP[3]); c.on(ell(w, h, 9, F - 11, 2.8, 7.6), '#2a1e1a'); c.on(ell(w, h, 11, F - 11, 1.6, 4), ROP[1]); c.on(ell(w, h, 11, F - 11, .8, 2.4), '#17100e')
    for y in range(F - 20, F - 2, 4):                                                                             # the binding round its mouth
        c.px(5 + int(abs(y - F + 11) * .22), y, ROP[1])
    c.r(71, F - 17, 78, F - 6, OUT); c.r(72, F - 16, 77, F - 7, SPR[4]); c.r(72, F - 16, 77, F - 16, SPR[5]); c.r(72, F - 9, 77, F - 7, SPR[2]); c.r(70, F - 16, 71, F - 7, ROP[1])                        # the bung
    HZL = ['#33241e', '#553c2e', '#7a5a42', '#9c7a58', '#bd9c74']
    basket(20, 64, F - 33, (6.4, 9.6, 12.6, 13.4, 13.2, 11.8, 10.4), HZL, 1, 5, 6)                                   # the fat one
    c.on(ell(w, h, 64, F - 33, 5, 11), OUT); c.on(ell(w, h, 64, F - 33, 3.8, 9.8), HZL[4]); c.on(ell(w, h, 63.6, F - 33, 2.6, 7.4), '#1f1614')
    for (a, b) in ((-5, -2), (-2, -1), (2, 1), (5, 2)):                                                            # the funnel's points, inside
        c.r(60 + abs(a) // 3, F - 33 + a, 63, F - 33 + a, HZL[2])
    c.r(13, F - 38, 21, F - 28, OUT); c.r(14, F - 37, 20, F - 29, HZL[3]); c.r(14, F - 37, 20, F - 36, HZL[4]); c.r(14, F - 31, 20, F - 29, HZL[1]); c.r(19, F - 37, 20, F - 29, ROP[3])
    for t in range(15):                                                                                         # the line with its float
        c.px(69 + int(round(4.5 * np.sin(t / 14. * 1.7))), F - 34 + t, ROP[4])
    disc(c, 76, F - 21, 4, 4, RED[2]); c.on(ell(w, h, 76, F - 21, 4.2, 4.2) & (ys > F - 21), WHT[3]); c.on(ell(w, h, 76, F - 21, 4.2, 4.2) & (ys > F - 20) & (xs > 77), WHT[1]); c.r(72, F - 21, 80, F - 21, OUT); c.r(74, F - 24, 75, F - 23, RED[4])
    return c


def pails():
    """two minnow pails, one with its lid of holes ajar. Canvas 62 x 52, foot (31, 44)"""
    w, h, F = 62, 52, 44
    c = Cv(w, h); ys, xs = grid(w, h)
    for (x, t, q, r) in ((42, 12, NAV, 14), (18, 18, ZNC, 14)):
        k = poly(w, h, [(x - r, t), (x + r, t), (x + r - 3, F), (x - r + 3, F)]) | ell(w, h, x, F - 2, r - 3, 2.6); c.on(k, OUT); j = k & ~edge(k); c.on(j, q[2]); c.on(j & (xs < x - 6), q[3]); c.on(j & (xs < x - 9), q[4]); c.on(j & (xs > x + 7), q[1])
        for y in (t + 9, F - 7):
            c.on(j & (ys == y), q[1]); c.on(j & (ys == y + 1), q[4])
        c.on(ell(w, h, x, t, r + 1, 5), OUT); c.on(ell(w, h, x, t, r - .2, 3.9), q[3]); c.on(ell(w, h, x, t + .4, r - 2, 2.9), WAT[2] if q is ZNC else q[2]); q is ZNC and (c.r(x - 7, t, x - 3, t, WAT[4]), c.r(x + 1, t + 1, x + 5, t + 1, WAT[4]))
        for d in ((-9, 0), (-4, -1), (1, -1), (6, 0), (-6, 1), (-1, 1), (4, 1)) if q is NAV else ():
            c.r(x + d[0], t + d[1], x + d[0] + 1, t + d[1], OUT)
        q is NAV and (c.r(x - 2, t - 5, x + 2, t - 2, OUT), c.r(x - 1, t - 4, x + 1, t - 3, BRS[3]))
        n = t + 6; c.on((np.abs(np.hypot((xs - x) / (r + .5), (ys - t) / 13.) - 1) < .07) & (ys > t + 1), OUT); c.r(x - 3, t + 12, x + 3, t + 15, OUT); c.r(x - 2, t + 13, x + 2, t + 14, MHG[3]); c.r(x - 2, t + 13, x + 2, t + 13, MHG[5])                                  # the bail, down, with its grip
    return c


def tackle():
    """a tackle box, open in three steps, all of it for sale but the box. Canvas 74 x 60, foot (37, 52)"""
    w, h, F = 74, 60, 52
    c = Cv(w, h)
    c.r(8, F - 20, 65, F, OUT); c.r(9, F - 19, 64, F - 1, SPR[3]); c.r(9, F - 19, 64, F - 19, SPR[5]); c.r(9, F - 10, 64, F - 10, OUT); c.r(9, F - 9, 64, F - 9, SPR[5]); c.r(9, F - 2, 64, F - 1, SPR[1])                                                      # a crate for a table
    for x in (8, 60):
        c.r(x, F - 20, x + 5, F, OUT); c.r(x + 1, F - 19, x + 4, F - 1, SPR[2]); c.r(x + 1, F - 19, x + 1, F - 1, SPR[4])
    c.r(12, 22, 61, 34, OUT); c.r(13, 23, 60, 33, GRN[2]); c.r(13, 23, 60, 23, GRN[4]); c.r(13, 32, 60, 33, GRN[1]); c.r(33, 25, 40, 30, OUT); c.r(34, 26, 39, 29, BRS[3])
    for s, (a, b, y) in enumerate(((12, 61, 16), (6, 40, 9), (32, 67, 3))):                                         # trays, fanned out
        c.r(a, y, b, y + 7, OUT); c.r(a + 1, y + 1, b - 1, y + 4, '#2a2c30'); c.r(a + 1, y + 5, b - 1, y + 6, GRN[3]); c.r(a + 1, y + 5, b - 1, y + 5, GRN[4])
        for i, x in enumerate(range(a + 2, b - 5, 7)):
            q = (RED, YEL, NAV, WHT, ZNC, GRN)[(i * 2 + s) % 6]; stamp(c, x, y + 1, (('.ab.', 'abbc', 'dddd', '.dd.'), ('a...', 'bb.b', 'bbbc', '.cc.'), ('.b..', '.bb.', '.ab.', '..c.'), ('abb.', '.bbb', 'abb.', '..c.'))[(i + s) % 4], {'a': q[4], 'b': q[3], 'c': q[1], 'd': WHT[3]}); c.r(x + 5, y + 1, x + 5, y + 4, GRN[1])
    for (p, q) in (((13, 24), (8, 14)), ((60, 24), (65, 9))):
        bar(c, p, q, 1, ZNC[4])
    return c


# ---------------------------------------------------------------- on the wall
def bigone():
    """the one that got away: a white board as long as his arms, an empty chalk fish on it from edge to edge, and the notches where he moved the tail. Canvas 96 x 38"""
    w, h = 96, 38
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(1, 1, 94, 35, OUT); c.r(2, 2, 93, 34, TAR[2]); c.r(2, 2, 93, 2, TAR[4]); c.r(2, 33, 93, 34, TAR[1]); c.r(5, 5, 90, 31, OUT); c.r(6, 6, 89, 30, NAV[1]); c.r(6, 6, 89, 6, NAV[0]); grain(c, rect(w, h, 8, 8, 86, 29), M(NAV[1], NAV[2], .4), 14, 3)
    k = ell(w, h, 38, 17, 29, 8.4) | poly(w, h, [(60, 16), (76, 8), (73, 17), (76, 27), (60, 19)]); e = k & ~(np.roll(k, 1, 0) & np.roll(k, -1, 0) & np.roll(k, 1, 1) & np.roll(k, -1, 1)); c.on(e, WHT[4])
    for (x, y) in ((17, 15), (18, 15)):
        c.r(x, y, x, y + 1, WHT[4])
    for t in range(-5, 6):
        c.px(int(round(26 - t * t / 9.)), 17 + t, WHT[3]); abs(t) < 4 and c.px(int(round(39 - t * t / 3.)), 19 + t, WHT[2])
    for x in (68, 74, 79, 84):                                                                                 # further every year
        c.r(x, 27, x, 29, YEL[3])
    c.r(12, 28, 84, 28, YEL[3]); c.r(12, 27, 12, 29, YEL[3]); c.r(80, 9, 84, 9, RED[3]); c.r(82, 7, 82, 11, RED[3])
    return c


def lures():
    """his five best on a cork board: a plug, a brass spoon, a fly, a wooden minnow, a spinner; and the pale place where the sixth was. Canvas 66 x 36"""
    w, h = 66, 36
    c = Cv(w, h)
    c.r(1, 1, 64, 33, OUT); c.r(2, 2, 63, 32, SPR[3]); c.r(2, 2, 63, 2, SPR[5]); c.r(2, 32, 63, 32, SPR[1]); c.r(4, 4, 61, 30, SPR[1]); c.r(5, 5, 60, 29, ROP[2]); c.r(5, 5, 60, 5, ROP[1]); grain(c, rect(w, h, 6, 7, 59, 28), M(ROP[1], ROP[2], .5), 16, 2, (1, 3)); grain(c, rect(w, h, 6, 7, 59, 28), ROP[3], 12, 5, (1, 3))
    D = '#5a3a2a'; H = IRN[2]
    stamp(c, 7, 8, ('....rrrrr.......', '..rrRRRRRrr.....', '.rRPPRRRRRrw..w.', 'rRREePRwwwwWwwW.', 'rRReeRwWWWWWWw..', '.rwwwwWWWWWwwWw.', '..wwwwwwwww..ww.', '....h.....h.....', '..h.h...h.h.....', '..hhh...hhh.....'), {'r': RED[1], 'R': RED[2], 'P': RED[4], 'E': '#fffcee', 'e': OUT, 'w': WHT[1], 'W': WHT[4], 'h': H})                 # the plug
    stamp(c, 26, 7, ('...h....', '..h.h...', '...bb...', '..bYYb..', '.bYPYYb.', '.bYPYYb.', 'bYPPYYYb', 'bYPYYYob', 'bYPYYYob', 'bYYYYoob', '.bYYoob.', '..boob..', '...hh...', '.h.hh.h.', '.hhhhhh.'), {'b': BRS[0], 'Y': BRS[2], 'P': BRS[3], 'o': BRS[1], 'h': H})                                   # the spoon
    stamp(c, 37, 8, ('.....h........', 'g...hNNh...g..', 'gG..NNNN..Gg..', '.gG.NKKN.Gg...', '..gGNNNNGg....', '...gYYYYg.....', '...YyYYyY.....', '..Y.YhYy.Y....', '..Y..h.Y..Y...', '.....h.h......', '.....hhh......'), {'h': H, 'N': IRN[1], 'K': NAV[3], 'g': GRN[2], 'G': GRN[4], 'Y': YEL[3], 'y': YEL[1]})                                          # the fly
    stamp(c, 36, 21, ('....gggggg.....', '..gGGGGGGGgg.g.', '.gGEeGgGgGGGgGg', 'gGGeeGGgGgGGGGg', '.gwwwwwwwwwggGg', '..gwwwwwwgg..g.', '....h...h......', '..hhh.hhh......'), {'g': GRN[1], 'G': GRN[3], 'E': '#fffcee', 'e': OUT, 'w': WHT[3], 'h': H})                                                            # the minnow
    stamp(c, 53, 9, ('...h..', '..zz..', '.zZWz.', 'zZWZz.', 'zZZZz.', '.zZz..', '..R...', '..h...', '..R...', '..h...', '.zZz..', 'zZWZz.', 'zZZZz.', '.zzz..', '..h...', 'h.h.h.', 'hhhhh.'), {'z': ZNC[1], 'Z': ZNC[3], 'W': ZNC[5], 'R': RED[3], 'h': H})                                                                                       # the spinner
    c.on(ell(w, h, 15, 24, 6, 2.6), ROP[3]); c.px(8, 23, IRN[4]); c.px(22, 24, IRN[4])                                                     # it was here
    return c


def hat():
    """a straw hat with a red float in its band, on a nail. Nobody has worn it for a long time. Canvas 32 x 26"""
    w, h = 32, 26
    c = Cv(w, h); ys, xs = grid(w, h)
    a = np.hypot((xs - 16) / 14., (ys - 16.5) / 6.6); k = a <= 1; c.on(k, OUT); j = k & ~edge(k); c.on(j, ROP[3]); c.on(j & (np.floor(a * 7) % 2 == 0), ROP[2]); c.on(j & (a > .8) & (ys < 16) & (xs < 18), ROP[4]); c.on(j & (ys > 19) & (xs > 12), ROP[1]); c.on(j & (ys > 19) & (xs > 12) & (np.floor(a * 7) % 2 == 0), ROP[2])     # the brim, plaited round
    b = np.hypot((xs - 16) / 8.4, (ys - 13) / 10.4); k = (b <= 1) & (ys <= 17 - np.round(((xs - 16) / 8.4) ** 2 * 2)); c.on(k, OUT); j = k & ~edge(k); c.on(j, ROP[3]); u = ys + np.round(((xs - 16) / 8.4) ** 2 * 2)                                      # a round crown
    c.on(j & (u % 2 == 0), ROP[2]); c.on(j & (xs + ys < 20), ROP[4]); c.on(j & (xs + ys < 20) & (u % 2 == 0), ROP[3]); c.on(j & (xs > 21), ROP[1]); c.on(j & (u >= 13) & (u <= 16), NAV[1]); c.on(j & (u == 13), NAV[2])
    c.on(k & (u == 17), OUT); stamp(c, 19, 9, ('..O..', '.OOO.', 'ORPRO', 'ORRRO', 'OOOOO', 'OWWwO', '.OOO.'), {'O': OUT, 'R': RED[2], 'P': RED[4], 'W': WHT[4], 'w': WHT[1]})
    return c


def photo():
    """two brothers on a dock in a varnished frame: the taller one has his arm round the small one, and there's a fish between them. Canvas 28 x 34"""
    w, h = 28, 34
    c = Cv(w, h)
    c.r(1, 1, 26, 32, OUT); c.r(2, 2, 25, 31, MHG[3]); c.r(2, 2, 25, 2, MHG[5]); c.r(2, 2, 2, 31, MHG[4]); c.r(25, 3, 25, 31, MHG[2]); c.r(2, 31, 25, 31, MHG[1]); c.r(4, 4, 23, 29, '#e6d8ae'); c.r(4, 4, 23, 4, MHG[1]); c.r(4, 14, 23, 20, '#bfc1a6'); c.r(4, 14, 23, 14, '#a3a78c'); c.r(4, 21, 23, 29, '#a48e6a'); c.r(4, 25, 23, 25, '#836e50'); c.r(4, 21, 23, 21, '#836e50')
    stamp(c, 4, 5, ('...hhhh.............', '...hhhh.............', '.hhhhhhhh...........', '...fffF.............', '...eFeF......hhh....', '...ffFF.....hhhhh...', '...frrF.....hfffh...', '....fF......feFeF...', '..WWWWWWv...fffFF...', '.WWWWWWWWWv.ffrrF...', '.WWvWWWWvvWv.fFF....', '.WvWWWWWv.vggggggf..', '.WvWWWWWv.gggggggff.', '.WvWWWWWvkggGggggG..', '.fvWWWWWWfSgGggggG..', '.f.vvvvvv.SxgggggG..', '...ttttT.SSxGGGGGF..', '...ttttT.SSxttTtF...', '...tT.tT.SSx.tT.T...', '...tT.tT..S..tT.T...', '...tT.tT.SxS.tT.T...', '...tT.tT.....ff.F...', '...tT.tT.....ff.F...', '..kkk.kkk...fff.FF..'),
          {'h': '#5e4a34', 'f': '#dcb288', 'F': '#b88a66', 'e': '#33241e', 'r': '#96523e', 'W': '#fbf4dc', 'v': '#cbbf98', 'g': '#8a8068', 'G': '#675e4c', 't': '#544638', 'T': '#3c3128', 'k': '#3c3128', 'S': '#e6ece0', 'x': '#75828a'})
    return c


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h)
    K.planks(c, fl, FLR, seed=23, hs=(16, 15, 17, 15, 16), long=(110, 210))
    for y in range(100, c.h - 12):                                                                             # the gaps are wide, and there is water under them
        s = c.a[y, 14:c.w - 14, :3]; m = (s == np.array(K.C.Y.rgb(FLR[0]))).all(-1)
        if m.mean() > .9:
            c.r(12, y, c.w - 13, y, '#1c2c30')
            for x in range(20 + y * 7 % 31, c.w - 30, 43):
                c.r(x, y, x + 5, y, '#3c6a6c' if not night else '#26404e')
    K.wear(c, fl, [[(6, 8), (6.2, 6), (8.0, 5.0), (8.7, 4.8)], [(6.1, 6), (5.2, 3.6), (4.2, 3.0)]], '#c0bcae', .2, 11)
    not night and K.sun(c, fl, WIN, .18, .2)
    for (x, z, rx, rz, s) in ((4.6, 2.95, 20, 5, 2), (1.7, 3.7, 14, 4, 5), (6.6, 2.9, 11, 3, 3)):                 # where it's wet
        K.stain(c, fl, x, z, rx, rz, '#4c5656', .5, s)
        u, v = int(12 + x * 32), int(100 + z * 32); c.r(u - 6, v - 1, u + 2, v - 1, '#a4b4b0')
    # the walls: matched boards, boat green to the shelf rail, white above it, flaking
    rng = np.random.default_rng(6)
    for i, x in enumerate(range(12, c.w - 12, 10)):
        e = min(c.w - 13, x + 9)
        c.r(x, 8, e, 99, AQU[2] if i % 3 else AQU[3]); c.r(x, 8, x, 99, AQU[0]); c.r(x + 1, 8, x + 1, 99, AQU[4])
        if i % 4 == 2:
            y = int(rng.integers(20, 78)); c.r(x + 3, y, x + 7, y + 4, SPR[3]); c.r(x + 4, y + 5, x + 6, y + 7, SPR[3]); c.r(x + 3, y, x + 7, y, AQU[0])
        y = int(rng.integers(16, 80)); c.r(x + 5, y, x + 5, y + 9, AQU[1])
    c.r(12, 8, c.w - 13, 12, AQU[0]); c.r(12, 13, c.w - 13, 14, AQU[1])
    c.r(12, 88, c.w - 13, 99, OUT); c.r(12, 89, c.w - 13, 98, WHT[2]); c.r(12, 89, c.w - 13, 89, WHT[4]); c.r(12, 97, c.w - 13, 98, WHT[0])                                                              # a white skirting, and the tide mark on it
    for x in range(12, c.w - 13):
        t = 93 + int(1.4 * np.sin(x * .11) + 1.2 * np.sin(x * .037 + 1)); c.r(x, t, x, 96, WHT[1]); c.px(x, t, '#8f9a80')
    # the window on the pond: wide, two lights, a glass float in its net, the blind pulled a hand down
    x = K.px_(WIN[0]); A = ('#141b2c', '#1f2b48', '#30406a') if night else ('#6fa0a4', '#a4cccc', '#e8f6ec')
    c.r(x - 27, 14, x + 27, 62, OUT); c.r(x - 26, 15, x + 26, 61, WHT[2]); c.r(x - 26, 15, x + 26, 15, WHT[4]); c.r(x - 26, 15, x - 26, 61, WHT[3]); c.r(x + 25, 16, x + 26, 61, WHT[0]); c.r(x - 23, 18, x + 23, 58, OUT)
    for (a, b) in ((x - 22, x - 2), (x + 2, x + 22)):
        c.r(a, 19, b, 57, A[1]); c.r(a, 44, b, 57, '#1a2c44' if night else '#5e9494'); c.r(a, 44, b, 44, '#16242c' if night else '#42685a'); c.r(a, 41, b, 43, '#101a22' if night else '#6a8e6c')                                                     # sky, the far bank, water
        for (u, v, n) in ((2, 48, 7), (9, 52, 8), (4, 55, 5)):
            c.r(a + u, v, a + u + n, v, '#2c4460' if night else '#a4d0c8')
    for t in range(8):
        c.r(x - 9 - t, 28 + t, x - 6 - t, 28 + t, A[2])
    c.r(x - 1, 18, x + 1, 58, WHT[2]); c.r(x - 1, 18, x - 1, 58, WHT[4]); c.r(x - 24, 17, x + 24, 25, OUT); c.r(x - 23, 18, x + 23, 24, ROP[3]); c.r(x - 23, 18, x + 23, 18, ROP[4]); c.r(x - 23, 24, x + 23, 24, ROP[1]); c.r(x, 25, x, 30, ROP[3]); disc(c, x, 32, 1.4, 1.4, SPR[4])
    disc(c, x + 13, 36, 6, 6, WAT[2]); c.on(ell(c.w, c.h, x + 13, 36, 6, 6) & (((xs + ys) % 5 == 0) | ((xs - ys) % 5 == 0)), ROP[2]); c.on(ell(c.w, c.h, x + 11, 33.6, 1.6, 1.6), '#eafaf0'); c.r(x + 13, 25, x + 13, 29, ROP[3])
    c.r(x - 30, 60, x + 30, 66, OUT); c.r(x - 29, 61, x + 29, 64, WHT[3]); c.r(x - 29, 61, x + 29, 61, WHT[4]); c.r(x - 29, 65, x + 29, 65, WHT[0])
    for (nm, a, y) in (('hat', 337, 17), ('bigone', 143, 14), ('photo', 144, 53), ('lures', 174, 53)):
        hang(c, WALLP[nm](), a, y, .72)
    K.frame(c, DOOR, [OUT, '#4c4a46', '#7a766c', '#a8a294'])
    return c


FEET = {'rods': (33, 104), 'tank': (56, 76), 'spools': (48, 104), 'stove': (29, 126), 'stove_n': (29, 126), 'counter': (64, 84), 'counter_n': (64, 84), 'chair': (27, 58), 'cooler': (38, 58), 'floats': (48, 62), 'nets': (31, 84), 'boat': (73, 68), 'motor': (31, 70),
        'oilskin': (31, 96), 'pots': (43, 60), 'pails': (31, 44), 'tackle': (37, 52)}
MAKE = {'rods': rods, 'tank': tank, 'spools': spools, 'stove': stove, 'stove_n': lambda: stove(True), 'counter': counter, 'counter_n': lambda: counter(True), 'chair': chair, 'cooler': cooler, 'floats': floats, 'nets': nets, 'boat': boat, 'motor': motor, 'oilskin': oilskin, 'pots': pots, 'pails': pails, 'tackle': tackle}
WALLP = {'bigone': bigone, 'lures': lures, 'hat': hat, 'photo': photo}
FLAT = ()
DECO = ()
BOX = {'rods': (-.95, -.4, .95, 0), 'tank': (-1.6, -.5, 1.6, 0), 'spools': (-1.35, -.4, 1.35, 0), 'stove': (-.8, -.5, .8, 0), 'counter': (-1.8, -.6, 1.9, 0), 'chair': (-.68, -.42, .68, 0), 'cooler': (-1.08, -.45, 1.08, 0), 'floats': (-1.4, -.5, 1.4, 0), 'nets': (-.7, -.4, .7, 0), 'boat': (-2.0, -.55, 1.95, 0),
       'motor': (-.85, -.4, .85, 0), 'oilskin': (-.85, -.4, .85, 0), 'pots': (-1.15, -.45, 1.15, 0), 'pails': (-.85, -.4, .85, 0), 'tackle': (-.95, -.4, .95, 0)}
PLACE = [('rods', 1.0, .5), ('spools', 8.6, .62), ('stove', 11.1, .95), ('tank', 4.05, 2.2), ('pails', 6.62, 2.45), ('cooler', 1.2, 3.2), ('counter', 8.6, 4.0), ('chair', 11.15, 2.6), ('oilskin', 10.98, 5.65), ('floats', 3.7, 4.8), ('nets', .95, 5.75), ('boat', 2.4, 7.5),
         ('tackle', 8.98, 5.95), ('motor', 11.0, 7.7), ('pots', 8.7, 7.75)]
KEY, PIC, PRE, HER = 'shop_bait', 'room_bait', 'ot_', (6.3, 5.6)
SPOTS = {'the counter': (8.6, 4.8), 'Otto': (8.6, 3.0), 'the tank': (4.2, 2.9), 'browse, the rods': (1.4, 1.2), 'browse, the floats': (3.6, 5.6), 'browse, the motor': (9.7, 6.8), 'the lures': (6.0, 1.2)}
GLOW = [(9.85, 4.0, 58, 165, (255, 214, 140), .74), (4.15, 2.2, 45, 120, (140, 226, 190), .55), (11.0, .95, 30, 130, (255, 146, 72), .72), (6.2, 5.6, 0, 290, (196, 190, 160), .26)]
EXTRA = "folk:{browse:[[1.4,1.2],[3.6,5.6],[9.7,6.8]],spots:{otto:[8.6,3]}},\n  seat:{ot_chair:{f:'S',lift:2}}"
