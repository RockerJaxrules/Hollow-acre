"""carp_f.py: Hartley Carpentry from inside. Nell measures everything twice, out loud; her brother Roy taught her all of it, and his chest still stands where he left it.

15 paces by 9. roomkit_f.py gives the beam, the side walls and the boards of the floor; every piece is drawn here by itself: its own silhouette, its own wood, its own wear.
What is finished shines, what is begun is pale. Light from the upper left; by night a lamp on the counter, one at the drawing board, and the glue stove, each its own pool.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#33241c', '#6b4e38', '#8a694c', '#a5825f', '#c4a27c']                                   # the floor: spruce, pale with sawdust
FLOORC = '#8a694c'
SLT = ['#252c3a', '#3a4759', '#4d5e72', '#64788b', '#8397a5']                                   # the walls: milk paint, slate blue
BEE = ['#4a3020', '#8a6440', '#b78c5a', '#d9b27a', '#eccd98', '#f9e8c0']                        # beech and maple, new
OAK = ['#33201a', '#64412a', '#8d6238', '#b3854c', '#d2aa6c', '#ebce96']                        # golden oak
CHR = ['#2c1412', '#57281e', '#82402c', '#a75d3e', '#c9845a', '#e6b288']                        # cherry, oiled
WAL = ['#21141a', '#3e2829', '#5c3f38', '#7a5848', '#9a7760', '#bc9b80']                        # walnut
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']
STL = ['#3a424c', '#66727c', '#94a1a7', '#bcc8c9', '#e0e8e4', '#fafcf4']
RED = ['#4a1a1a', '#7e2c26', '#ac4232', '#cf6a4a', '#e89a74']
GRN = ['#1f3330', '#33524a', '#4c7364', '#6f9680', '#9dbb9c']                                   # shutter green
PAP = ['#a08c68', '#cdb98e', '#e8dab4', '#f8f0d6', '#fffcee']
BLU = ['#23344e', '#3a567a', '#5f82a4', '#94b4c8']
SHV = ['#a87c4c', '#d8b078', '#f0d49c', '#fbecc6']                                              # shavings
WP, DP, DOOR, WIN = 15, 9, 7.5, (4.4, 11.2)


def P(c, pts, col):
    """an outlined shape in one colour; gives back its inside"""
    k = poly(c.w, c.h, pts); c.on(k, OUT); j = k & ~edge(k); c.on(j, col)
    return j


def stamp(c, x, y, rows, key):
    """small things set dot by dot: rows of letters, key says each letter's colour ('.' and ' ' stay clear)"""
    for j, r in enumerate(rows):
        for i, q in enumerate(r):
            q in key and c.px(x + i, y + j, key[q])


def grain(c, k, col, n, seed, size=(4, 13)):
    """short strokes along the wood"""
    ys, xs = np.nonzero(k)
    rng = np.random.default_rng(seed)
    for _ in range(n):
        i = int(rng.integers(0, len(xs))); L = int(rng.integers(*size))
        if xs[i] + L < c.w and k[ys[i], xs[i]:xs[i] + L].all():
            c.r(int(xs[i]), int(ys[i]), int(xs[i]) + L - 1, int(ys[i]), col)


def curl(c, x, y, s=0):
    """one shaving"""
    c.grid(x, y, (".OOO.\nOabcO\nObOaO\n.OcbO\n..OO.", ".OOOO.\nOabbcO\nOaOObO\n.O.OcO", "OOO..\nObcO.\n.ObaO\n..OO.")[s % 3], {'O': SHV[0], 'a': SHV[1], 'b': SHV[2], 'c': SHV[3]})


# ---------------------------------------------------------------- where she works
def plane(c, x=68, y=20):
    """her plane, 25 x 18 px from x, y: on the bench, and in her hands (work_f.py)"""
    X, Y = x - 68, y - 20
    q = Cv(128, 88) if X or Y else c
    q.r(68, 26, 92, 37, OUT); q.r(69, 29, 91, 36, OAK[3]); q.r(69, 29, 91, 29, OAK[5]); q.r(69, 34, 91, 36, OAK[1]); P(q, [(84, 22), (90, 24), (91, 30), (85, 30)], WAL[3]); P(q, [(76, 20), (81, 22), (79, 31), (74, 31)], STL[3]); q.r(71, 25, 74, 28, OUT); q.r(72, 26, 73, 29, WAL[4])
    if q is not c:
        c.over(q, X, Y)


def bench(on=True):
    """her joiner's bench: a slab of beech on four square legs, a wooden leg vice with a board in it, dog holes, a shelf of planes under it. She has planed the top twice since
    Roy; the ring by the vice is his mug. Canvas 128 x 88, foot (64, 80)"""
    w, h, F = 128, 88, 80
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (18, 102):                                                                                       # back legs
        c.box(x, 50, x + 7, F - 8, BEE[1])
    c.r(16, 52, 112, 64, '#2a1c18')
    c.r(12, 66, 116, 74, OUT); c.r(13, 67, 115, 70, BEE[2]); c.r(13, 67, 115, 67, BEE[3]); c.r(13, 71, 115, 73, BEE[1]); c.r(13, 70, 115, 70, BEE[1])
    for (x, L, q) in ((40, 22, CHR), (66, 16, OAK), (86, 13, WAL)):                                             # three planes on the shelf, long to short
        c.r(x, 60, x + L, 67, OUT); c.r(x + 1, 61, x + L - 1, 66, q[3]); c.r(x + 1, 61, x + L - 1, 61, q[4]); c.r(x + 1, 65, x + L - 1, 66, q[2])
        c.r(x + L // 2 - 1, 57, x + L // 2 + 2, 61, OUT); c.r(x + L // 2, 58, x + L // 2 + 1, 61, STL[3]); c.r(x + 3, 58, x + 5, 60, OUT); c.px(x + 4, 59, q[4])
    for x in (11, 108):                                                                                       # front legs
        c.box(x, 54, x + 9, F, BEE[2]); c.r(x + 1, 55, x + 2, F - 1, BEE[4]); c.r(x + 7, 55, x + 8, F - 1, BEE[1]); c.r(x + 1, F - 2, x + 8, F - 1, BEE[1]); c.r(x + 4, 60, x + 4, 68, BEE[1])
    j = P(c, [(10, 32), (117, 32), (123, 47), (4, 47)], BEE[4])                                               # the top
    c.on(j & (ys == 33), BEE[5]); c.on(j & (ys == 39), BEE[3]); grain(c, j & (ys > 34), BEE[3], 26, 3)
    c.r(4, 46, 123, 57, OUT); c.r(5, 47, 122, 56, BEE[3]); c.r(5, 47, 122, 47, BEE[5]); c.r(5, 55, 122, 56, BEE[1]); grain(c, rect(w, h, 34, 49, 121, 54), BEE[2], 12, 4)
    for x in range(42, 104, 12):                                                                              # dog holes, and one dog up
        c.r(x, 44, x + 2, 45, BEE[0]); c.r(x, 50, x + 2, 52, BEE[0]); c.px(x, 53, BEE[4])
    # the leg vice: a jaw of oak, a wooden screw, its bar
    c.box(22, 45, 35, F - 3, OAK[3]); c.r(23, 46, 24, F - 4, OAK[5]); c.r(33, 46, 34, F - 4, OAK[1]); c.r(25, 48, 25, 70, OAK[2]); c.r(23, 46, 34, 46, OAK[5]); c.r(29, 64, 30, 73, OAK[2])
    disc(c, 29, 57, 4, 4, OAK[4]); disc(c, 29, 57, 1.6, 1.6, OAK[1], None); bar(c, (19, 62), (39, 51), 2, BEE[4], BEE[5]); disc(c, 19, 63, 1.4, 1.4, BEE[3]); disc(c, 39, 52, 1.4, 1.4, BEE[3])
    # on it: a board being planed, the plane on it, what comes off
    c.r(46, 35, 102, 42, OUT); c.r(47, 36, 101, 38, CHR[4]); c.r(47, 36, 101, 36, CHR[5]); c.r(47, 39, 101, 41, CHR[2]); c.r(47, 39, 101, 39, CHR[3])
    if on: plane(c)
    for (x, y, s) in ((58, 42, 2), (52, 43, 0), (108, 40, 1)):                                               # (what came off lies before the board: the plane has to pass)
        curl(c, x, y, s)
    # a mallet, a square, a marking pot
    c.r(14, 30, 27, 39, OUT); c.r(15, 31, 26, 38, OAK[3]); c.r(15, 31, 26, 32, OAK[5]); c.r(15, 37, 26, 38, OAK[1]); bar(c, (27, 34), (40, 38), 2, BEE[3], BEE[5])
    c.r(106, 28, 115, 38, OUT); c.r(107, 29, 114, 37, IRN[3]); c.r(107, 29, 108, 37, IRN[5]); c.r(107, 29, 114, 29, IRN[1]); c.r(113, 30, 114, 37, IRN[2]); bar(c, (110, 28), (114, 17), 1, BEE[4]); c.r(107, 32, 111, 34, '#c8843c')
    return c


def saws():
    """four saws, no two alike: her rip saw by its cherry grip, a bow saw with its cord wound tight, the tenon saw with a brass back, a keyhole saw. Canvas 66 x 54"""
    w, h = 66, 54
    c = Cv(w, h); ys, xs = grid(w, h)
    c.box(1, 1, 64, 6, OAK[3]); c.r(2, 2, 63, 2, OAK[5]); c.r(2, 5, 63, 5, OAK[1])
    k = poly(w, h, [(3, 18), (14, 18), (9, 51), (4, 51)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, STL[2]); c.on(j & (xs <= 5), STL[4]); c.on(j & (ys * 2 - xs > 58) & (ys * 2 - xs < 66), STL[3])      # the rip saw
    for y in range(21, 50, 3):                                                                                # teeth, one by one
        e = int(np.nonzero(k[y])[0].max()); c.px(e, y, STL[3]); c.px(e + 1, y, OUT)
    q = {'O': OUT, 'a': CHR[5], 'b': CHR[4], 'c': CHR[3], 'd': CHR[2], 'r': BRS[3]}
    stamp(c, 2, 6, ('...OOOOO.....', '..OaaabbOO...', '.OabbbbbccO..', '.OabOOObccO..', 'OabO...ObccO.', 'OabO...ObccO.', 'OabO...ObcdO.', 'OabbO..ObcdO.', '.OabbOObccdO.', '.ObbrbbbrcdO.', '.ObbbbbbccdOO', '..OccccccdddO', '..OOOOOOOOOO.'), q)
    for (y, a, b) in ((11, 19, 39), (42, 19, 39)):                                                            # the bow saw: two arms, a stretcher, the cord with its stick, the thin blade
        P(c, [(a, y + 1), (a + 3, y - 1), (b - 3, y - 1), (b, y + 1), (b, y + 5), (a, y + 5)], OAK[3]); c.r(a + 3, y, b - 3, y, OAK[5]); c.r(a + 1, y + 4, b - 1, y + 4, OAK[1])
    c.r(27, 16, 31, 42, OUT); c.r(28, 16, 30, 42, OAK[3]); c.r(28, 16, 28, 42, OAK[5]); c.r(30, 16, 30, 42, OAK[2])
    for y in range(17, 42):
        c.r(20, y, 23, y, OUT); c.px(21 + (y // 2) % 2, y, PAP[3]); c.px(22 - (y // 2) % 2, y, PAP[0])
    c.r(20, 27, 27, 30, OUT); c.r(21, 28, 26, 29, CHR[4])
    c.r(35, 17, 38, 41, OUT); c.r(36, 17, 37, 41, STL[3])
    for y in range(18, 41, 2):
        c.px(38, y, STL[1])
    for y in (7, 48):
        c.r(34, y, 39, y + 4, OUT); c.r(35, y + 1, 38, y + 3, CHR[4]); c.r(35, y + 1, 35, y + 3, CHR[5])
    c.r(29, 4, 29, 9, IRN[1]); c.px(29, 4, BEE[5])
    c.r(43, 18, 53, 42, OUT); c.r(44, 18, 52, 41, STL[2]); c.r(44, 18, 45, 41, BRS[3]); c.r(46, 18, 46, 41, BRS[1]); c.r(47, 20, 47, 40, STL[4])                                                  # the tenon saw
    for y in range(20, 41, 2):
        c.px(53, y, STL[3])
    q.update(a=WAL[5], b=WAL[4], c=WAL[3], d=WAL[2])
    stamp(c, 42, 6, ('..OOOOOO...', '.OaabbbcO..', '.OabbbbccO.', 'OabOOOOcdO.', 'OabO..OcdO.', 'OabO..OcdO.', 'OabbO.OcdO.', '.OabbObcdO.', '.ObrbbbrdO.', '.ObbbbbcdOO', '.OcccccdddO', '.OOOOOOOOOO'), q)
    k = poly(w, h, [(57, 21), (63, 21), (61, 47), (59, 47)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, STL[3]); c.on(j & (xs == 58), STL[4])                                                          # the keyhole saw
    q.update(a=BEE[5], b=BEE[4], c=BEE[3], d=BEE[2])
    stamp(c, 56, 7, ('..OOOO..', '.OabccO.', '.OabccO.', 'OabbccdO', 'OabbccdO', '.OabcdO.', '.OabcdO.', '.OabcdO.', 'OabbccdO', 'OabbccdO', '.OabcdO.', '.OOOOOO.', '..OrrO..', '..OrrO..', '..OOOO..'), q)
    for x in (7, 47, 59):
        c.r(x, 4, x + 1, 9, IRN[1]); c.px(x, 4, BEE[5])
    return c


def clamps():
    """what holds the work: two bar clamps with their screws and turned handles, and three red G clamps, large to small. Canvas 58 x 60"""
    w, h = 58, 60
    c = Cv(w, h); ys, xs = grid(w, h)
    c.box(1, 6, 56, 12, BEE[3]); c.r(2, 7, 55, 7, BEE[5]); c.r(2, 11, 55, 11, BEE[1])
    def screw(x, a, b):                                                                                       # a thread: light and dark turns
        c.r(x - 1, a, x + 2, b, OUT)
        for y in range(a, b):
            c.r(x, y, x + 1, y, STL[4] if y % 2 else STL[1])
    for (x, L, s, q) in ((3, 50, 27, CHR), (18, 43, 21, OAK)):
        c.r(x - 1, 1, x + 3, L, OUT); c.r(x, 2, x + 2, L - 1, IRN[4]); c.r(x, 2, x, L - 1, STL[4]); c.r(x + 2, 2, x + 2, L - 1, IRN[2])
        for y in range(16, L - 2, 4):
            c.px(x + 1, y, IRN[2])
        c.r(x - 1, 2, x + 12, 7, OUT); c.r(x, 3, x + 11, 6, IRN[3]); c.r(x, 3, x + 11, 3, IRN[5]); c.r(x + 7, 7, x + 12, 10, OUT); c.r(x + 8, 6, x + 11, 9, IRN[3]); c.r(x + 8, 9, x + 11, 9, IRN[5])    # the fixed jaw
        screw(x + 9, s - 8, s + 12); c.r(x + 6, s - 10, x + 13, s - 7, OUT); c.r(x + 7, s - 9, x + 12, s - 8, IRN[5])                                                                           # its shoe
        c.r(x - 2, s, x + 12, s + 5, OUT); c.r(x - 1, s + 1, x + 11, s + 4, IRN[3]); c.r(x - 1, s + 1, x + 11, s + 1, IRN[5]); c.r(x - 1, s + 4, x + 11, s + 4, IRN[1])                     # the arm that slides
        k = ell(w, h, x + 9.5, s + 16, 3.4, 6.4); c.on(k, OUT); j = k & ~edge(k); c.on(j, q[3]); c.on(j & (xs < x + 9), q[5]); c.on(j & (xs > x + 10), q[2]); c.r(x + 7, s + 11, x + 12, s + 12, BRS[2])   # a turned handle
    for (x, y, a, b, t) in ((34, 9, 11, 22, 6), (48, 9, 8, 15, 4), (47, 34, 8, 13, 4)):                             # G clamps, by their backs
        k = rect(w, h, x - 1, y - 1, x + a, y + b) & ~rect(w, h, x + t - 1, y + t - 1, x + a, y + b - t + 1); k &= ~(rect(w, h, x - 1, y - 1, x - 1, y - 1) | rect(w, h, x - 1, y + b, x - 1, y + b)); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & ((xs == x) | (ys == y)), RED[4]); c.on(j & (ys >= y + b - 1), RED[1])
        c.r(x + a - 4, y + t - 1, x + a, y + t + 1, OUT); c.r(x + a - 3, y + t - 1, x + a - 1, y + t, IRN[5])
        screw(x + a - 3, y + t + 4 + (b > 20) * 2, y + b + 5); c.r(x + a - 5, y + t + 3 + (b > 20) * 2, x + a + 1, y + t + 5 + (b > 20) * 2, OUT); c.r(x + a - 4, y + t + 4 + (b > 20) * 2, x + a, y + t + 4 + (b > 20) * 2, IRN[5])
        c.r(x + a - 5, y + b - t + 1, x + a, y + b, OUT); c.r(x + a - 4, y + b - t + 2, x + a - 1, y + b - 1, RED[2]); c.r(x + a - 4, y + b - t + 2, x + a - 1, y + b - t + 2, RED[3])
        u = y + b + 4; c.r(x + a - 7, u, x + a + 3, u + 2, OUT); c.r(x + a - 6, u + 1, x + a + 2, u + 1, STL[3]); c.px(x + a - 6, u + 1, STL[5])                                             # the bar you turn it by
    return c


def rack():
    """boards stood on end to dry, in a frame of two rails: cherry, oak, walnut, pine, one still with its bark. Canvas 78 x 112, foot (39, 104)"""
    w, h, F = 78, 112, 104
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(5, 38, 72, F - 4, '#221a1e')
    for i, (x, n, t, q, m) in enumerate(((6, 9, 12, CHR, 0), (15, 11, 4, OAK, 1), (26, 8, 18, WAL, 0), (34, 12, 8, BEE, 2), (46, 9, 22, CHR, 0), (55, 7, 14, OAK, 0), (62, 10, 28, BEE, 3))):
        c.r(x, t, x + n, F - 4, OUT); c.r(x + 1, t + 1, x + n - 1, F - 5, q[3]); c.r(x + 1, t + 1, x + n - 1, t + 3, q[4]); c.r(x + 1, t + 1, x + n - 1, t + 1, q[5]); c.r(x + 1, t + 4, x + 1, F - 5, q[4]); c.r(x + n - 1, t + 4, x + n - 1, F - 5, q[2])
        rng = np.random.default_rng(i + 40)
        for _ in range(7):                                                                                   # grain runs up
            u, v = x + int(rng.integers(3, max(4, n - 2))), int(rng.integers(t + 8, 88)); c.r(u, v, u, min(F - 6, v + int(rng.integers(5, 15))), q[2])
        if m == 1:                                                                                           # a cathedral in the oak
            for d in range(4):
                c.r(x + 3 + d, 50 - d * 5, x + 3 + d, 66 + d * 2, q[2]); c.r(x + n - 3 - d, 50 - d * 5, x + n - 3 - d, 66 + d * 2, q[2])
        if m == 2:                                                                                           # her chalk: measured twice
            for (a, b) in ((37, 22), (37, 26)):
                c.r(a, b, a + 6, b, BLU[1]); c.r(a, b - 1, a, b + 1, BLU[1]); c.r(a + 6, b - 1, a + 6, b + 1, BLU[1])
        if m == 3:
            c.r(x + n - 3, t + 1, x + n - 1, F - 5, WAL[2])
            for y in range(t + 3, F - 6, 6):
                c.r(x + n - 2, y, x + n - 1, y + 2, WAL[4])
    for y in (44, 82):                                                                                        # the rails before them, pegged to the posts
        c.r(1, y, 76, y + 7, OUT); c.r(2, y + 1, 75, y + 6, OAK[3]); c.r(2, y + 1, 75, y + 1, OAK[5]); c.r(2, y + 5, 75, y + 6, OAK[1]); grain(c, rect(w, h, 8, y + 2, 70, y + 4), OAK[2], 6, y)
    for x in (1, 70):
        c.r(x, 36, x + 7, F, OUT); c.r(x + 1, 37, x + 6, F - 1, OAK[2]); c.r(x + 1, 37, x + 2, F - 1, OAK[4]); c.r(x + 6, 37, x + 6, F - 1, OAK[1]); c.r(x + 1, 37, x + 6, 37, OAK[5])
        for y in (47, 85):
            c.r(x + 3, y, x + 4, y + 1, BEE[5]); c.px(x + 4, y + 1, BEE[1])
    c.r(8, F - 5, 69, F - 1, OUT); c.r(8, F - 4, 69, F - 2, OAK[1])
    return c


def stove(lit=False):
    """the glue stove: a fat little iron thing on a slab, its pipe up the wall; the double pot on it hasn't been cold since Roy. Canvas 56 x 136, foot (28, 128)"""
    w, h, F = 56, 136, 128
    c = Cv(w, h); ys, xs = grid(w, h)
    P(c, [(6, F - 9), (49, F - 9), (53, F), (2, F)], '#8d8c8a'); c.r(7, F - 8, 48, F - 8, '#b8b6ae'); c.r(3, F - 2, 52, F - 1, '#5e5c5e'); c.r(20, F - 8, 20, F - 3, '#6f6d6d'); c.r(38, F - 7, 38, F - 3, '#6f6d6d')
    c.r(23, 1, 33, 66, OUT); c.r(24, 1, 32, 66, IRN[2]); c.r(25, 1, 26, 66, IRN[4]); c.r(31, 1, 32, 66, IRN[1]); c.r(21, 1, 35, 4, OUT); c.r(22, 2, 34, 3, IRN[3]); c.r(22, 2, 34, 2, IRN[5])                                          # the pipe, its collar at the ceiling
    for y in (18, 46):
        c.r(22, y, 34, y + 3, OUT); c.r(23, y + 1, 33, y + 2, IRN[3]); c.r(24, y + 1, 26, y + 1, IRN[5])
    for (x, s) in ((13, -1), (39, 1)):                                                                          # bandy legs
        P(c, [(x, F - 14), (x + 4, F - 14), (x + 4 + s * 2, F - 3), (x + s * 3, F - 3)], IRN[2])
    k = (np.abs((xs - 28) / 19.5) ** 2.6 + np.abs((ys - 93) / 22.) ** 2.6) < 1; c.on(k, OUT); j = k & ~edge(k)                                          # its belly
    c.on(j, IRN[2]); c.on(j & (xs < 21), IRN[3]); c.on(j & (xs < 16), IRN[4]); c.on(j & (xs > 40), IRN[1])
    for y in (80, 107):
        n = int(np.nonzero(k[y])[0].min()); c.r(n - 1, y, 57 - n, y + 3, OUT); c.r(n, y + 1, 56 - n, y + 2, IRN[3]); c.r(n + 1, y + 1, n + 12, y + 1, IRN[5])
    c.r(18, 86, 38, 103, OUT); c.r(19, 87, 37, 102, IRN[3]); c.r(19, 87, 37, 87, IRN[5]); c.r(19, 87, 19, 102, IRN[4])                                    # the door, three slits
    for x in (22, 27, 32):
        c.r(x, 90, x + 2, 98, OUT); c.r(x, 91, x + 2, 98, '#ff9c3c' if lit else '#5c2a1e'); lit and c.r(x, 95, x + 2, 98, '#ffe28a')
    c.r(36, 93, 41, 95, OUT); c.r(37, 94, 40, 94, BRS[3])
    P(c, [(11, 64), (45, 64), (49, 73), (7, 73)], IRN[3]); c.r(12, 65, 44, 65, IRN[5]); c.r(7, 72, 49, 76, OUT); c.r(8, 73, 48, 75, IRN[2]); c.r(8, 73, 40, 73, IRN[4])                      # its plate
    c.r(13, 54, 31, 70, OUT); c.r(14, 58, 30, 69, '#a45e36'); c.r(14, 58, 16, 69, '#d69460'); c.r(28, 58, 30, 69, '#743a24'); c.on(ell(w, h, 22, 57, 9.5, 3.4), OUT); c.on(ell(w, h, 22, 57, 8.3, 2.4), '#d69460'); c.on(ell(w, h, 22, 57.4, 6.6, 1.6), '#8a4a18'); c.r(18, 57, 21, 57, '#e0a048')
    bar(c, (24, 56), (30, 44), 2, BEE[3], BEE[5]); c.r(9, 60, 13, 65, OUT); c.r(10, 61, 12, 61, '#d69460')                                                # brush, and an ear
    c.r(38, 60, 45, 70, OUT); c.r(39, 61, 44, 69, '#e6e0cc'); c.r(39, 61, 40, 69, '#fffcee'); c.r(39, 64, 44, 65, BLU[2]); c.r(45, 63, 47, 67, OUT); c.px(46, 65, '#e6e0cc')                 # her tea
    return c


def lathe():
    """the treadle lathe, green iron and an oak bed; a stair spindle half turned in it, pale where the gouge has been. Canvas 120 x 84, foot (60, 76)"""
    w, h, F = 120, 84, 76
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(12, F - 6, 106, F - 2, OUT); c.r(13, F - 5, 105, F - 3, WAL[2]); c.r(13, F - 5, 105, F - 5, WAL[4])                                              # the treadle, right across
    for (x, s) in ((14, 1), (92, -1)):                                                                          # cast legs, splayed
        for d in (0, 13):
            P(c, [(x + 4, 38), (x + 9, 38), (x + (d if d else -3) + 5, F), (x + (d if d else -3), F)], GRN[2] if d == 0 else GRN[1])
        c.r(x - 1, 56, x + 15, 60, OUT); c.r(x, 57, x + 14, 59, GRN[2]); c.r(x, 57, x + 14, 57, GRN[4])
    disc(c, 34, 52, 16, 16, IRN[3]); disc(c, 34, 52, 12.4, 12.4, FLOORC)                                          # the big wheel, five spokes
    c.on((np.hypot(xs - 34, ys - 52) < 16) & (np.hypot(xs - 34, ys - 52) > 14.4) & (xs + ys < 84), IRN[5])
    for t in range(5):
        a = t * 2 * np.pi / 5 - 1.2; bar(c, (34, 52), (int(34 + 12 * np.cos(a)), int(52 + 12 * np.sin(a))), 2, IRN[3], IRN[4])
    disc(c, 34, 52, 3, 3, IRN[4]); c.px(33, 51, IRN[5]); bar(c, (36, 55), (44, F - 5), 1, IRN[4])
    c.r(6, 33, 113, 43, OUT); c.r(7, 34, 112, 36, OAK[4]); c.r(7, 34, 112, 34, OAK[5]); c.r(7, 37, 112, 42, OAK[2]); c.r(7, 37, 112, 37, OAK[3]); c.r(7, 41, 112, 42, OAK[1]); grain(c, rect(w, h, 8, 38, 111, 40), OAK[1], 10, 6)
    # headstock with its stepped pulley, tailstock with its hand wheel
    P(c, [(10, 34), (12, 14), (30, 14), (34, 34)], GRN[2]); c.r(12, 15, 29, 15, GRN[4]); c.r(13, 16, 13, 32, GRN[3])
    for (x, r) in ((17, 9), (21, 7), (25, 5)):
        c.r(x, 20 - r, x + 4, 20 + r, OUT); c.r(x + 1, 21 - r, x + 3, 19 + r, IRN[3]); c.r(x + 1, 21 - r, x + 3, 22 - r, IRN[5]); c.r(x + 1, 17 + r, x + 3, 19 + r, IRN[1])
    c.r(18, 22, 19, 48, '#5a3a28'); c.r(44, 38, 45, 50, OUT)
    P(c, [(90, 34), (92, 15), (103, 15), (107, 34)], GRN[2]); c.r(92, 16, 102, 16, GRN[4]); c.r(93, 17, 93, 32, GRN[3]); c.r(103, 18, 109, 22, OUT); c.r(103, 19, 109, 21, STL[2]); disc(c, 111, 20, 2.4, 6, IRN[4]); c.r(110, 16, 110, 23, IRN[5])
    c.r(29, 18, 37, 22, OUT); c.r(29, 19, 37, 21, STL[3]); c.r(84, 18, 92, 22, OUT); c.r(84, 19, 92, 21, STL[3])
    # the spindle: turned to the middle, square after
    pf = [3, 4, 5, 5, 4, 2, 2, 4, 5, 6, 6, 6, 5, 4, 3, 3, 2, 2, 3, 5, 3, 2, 3, 4, 5, 5]
    for i, r in enumerate(pf):
        x = 37 + i; c.r(x, 19 - r, x, 21 + r, OUT)
    for i, r in enumerate(pf):
        x = 37 + i; c.r(x, 20 - r, x, 20 + r, BEE[3]); c.r(x, 20 - r, x, 20 - r + max(1, r // 2), BEE[5]); c.r(x, 20 + r - r // 3, x, 20 + r, BEE[2])
    for i in (5, 7, 13, 17, 20, 22):
        r = pf[i]; c.r(37 + i, 20 - r, 37 + i, 20 + r, BEE[1])
    c.r(62, 13, 84, 27, OUT); c.r(63, 14, 83, 26, OAK[3]); c.r(63, 14, 83, 17, OAK[5]); c.r(63, 23, 83, 26, OAK[2]); c.r(63, 18, 83, 18, OAK[4])
    c.r(48, 30, 74, 33, OUT); c.r(49, 31, 73, 31, STL[4]); c.r(60, 33, 63, 36, IRN[2]); bar(c, (58, 30), (76, 25), 1, STL[4]); bar(c, (76, 24), (86, 28), 2, CHR[3], CHR[5])                 # the rest, the gouge laid on it
    for (x, y, s) in ((44, 31, 0), (39, 32, 2), (52, F - 9, 1), (60, F - 7, 0), (70, F - 9, 2), (80, F - 6, 1), (52, 26, 2)):
        curl(c, x, y, s)
    return c


# ---------------------------------------------------------------- what the customer sees
def counter(lit=False):
    """her counter is her sign: walnut and maple locked at the corner in dovetails as long as a hand, three drawers no two of one wood, a folding rule left open. Canvas 128 x 92,
    foot (64, 83)"""
    w, h, F = 128, 92, 83
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(9, F - 6, 118, F, OUT); c.r(10, F - 5, 117, F - 1, WAL[1])
    c.r(6, 47, 121, F - 4, OUT); c.r(7, 48, 120, F - 5, WAL[3]); c.r(7, 48, 120, 49, WAL[1]); c.r(7, F - 6, 120, F - 5, WAL[1]); grain(c, rect(w, h, 8, 51, 119, F - 8), WAL[2], 18, 9)
    for s in (0, 1):                                                                                          # the dovetails: maple tails, wider at their far end, walnut pins between
        c.r(*((7, 50, 25, F - 7) if s == 0 else (102, 50, 120, F - 7)), WAL[2])
        for y in (51, 62):
            for i in range(15):
                u, d = (7 + i if s == 0 else 120 - i), i // 4
                c.r(u, y + 3 - d, u, y + 7 + d, BEE[4]); c.px(u, y + 3 - d, BEE[5]); c.px(u, y + 7 + d, BEE[2]); c.px(u, y + 2 - d, OUT); c.px(u, y + 8 + d, OUT)
            u = 22 if s == 0 else 105; c.r(u, y - 1, u, y + 11, OUT)
    for (a, b, q) in ((27, 50, CHR), (53, 76, OAK), (79, 101, BEE)):                                             # three drawers
        c.r(a, 52, b, 73, OUT); c.r(a + 1, 53, b - 1, 72, q[3]); c.r(a + 1, 53, b - 1, 53, q[5]); c.r(a + 1, 53, a + 1, 72, q[4]); c.r(b - 1, 54, b - 1, 72, q[1]); c.r(a + 1, 71, b - 1, 72, q[2]); grain(c, rect(w, h, a + 3, 55, b - 3, 70), q[2], 7, a)
        m = (a + b) // 2; c.on(ell(w, h, m + .5, 62, 4.4, 3.2), OUT); c.on(ell(w, h, m + .5, 62, 3.4, 2.2), BRS[2]); c.r(m - 1, 61, m + 1, 61, BRS[3]); c.r(m - 1, 63, m + 2, 63, OUT)
    j = P(c, [(9, 30), (118, 30), (125, 45), (2, 45)], OAK[4]); c.on(j & (ys == 31), OAK[5]); c.on(j & (ys == 37), OAK[3]); grain(c, j & (ys > 32), OAK[3], 28, 12)
    c.r(2, 44, 125, 49, OUT); c.r(3, 45, 124, 48, OAK[3]); c.r(3, 45, 124, 45, OAK[5]); c.r(3, 48, 124, 48, OAK[1])
    # the plan of somebody's stairs, held down by a plane iron; the rule, open in a zigzag
    P(c, [(44, 31), (80, 31), (83, 42), (41, 42)], PAP[3]); c.r(46, 32, 79, 32, PAP[4]); 
    for i in range(5):
        c.r(50 + i * 5, 40 - i * 2, 54 + i * 5, 40 - i * 2, BLU[1]); c.r(54 + i * 5, 38 - i * 2, 54 + i * 5, 40 - i * 2, BLU[1])
    c.r(47, 34, 56, 34, BLU[2]); c.r(47, 36, 53, 36, BLU[2]); c.r(76, 38, 79, 40, RED[2])
    for (p, q) in (((86, 41), (92, 33)), ((92, 33), (98, 41)), ((98, 41), (104, 33)), ((104, 33), (109, 40))):
        bar(c, p, q, 2, '#f2d060', '#fff0a4')
    for (x, y) in ((92, 33), (98, 41), (104, 33)):
        c.r(x, y, x + 1, y + 1, IRN[2])
    # a birdhouse with a shingled roof: what she makes when it rains
    c.r(14, 20, 32, 40, OUT); c.r(15, 21, 31, 39, BEE[3]); c.r(15, 21, 17, 39, BEE[5]); c.r(29, 21, 31, 39, BEE[2]); disc(c, 23, 28, 2.8, 2.8, '#2a1a18'); c.r(21, 34, 25, 36, OUT); c.r(22, 35, 24, 35, CHR[4])
    P(c, [(23, 6), (37, 21), (33, 25), (23, 14), (13, 25), (9, 21)], RED[2])
    for t in range(12):
        c.px(22 - t, 9 + t, RED[4]); t % 4 == 2 and (c.r(20 - t, 12 + t, 21 - t, 13 + t, RED[1]), c.r(25 + t, 12 + t, 26 + t, 13 + t, RED[1]))
    # the cash box: finger jointed, a slot in its lid; a jar of flat pencils
    c.r(108, 19, 119, 38, OUT); c.r(109, 26, 118, 37, '#7c9ca0'); c.r(109, 26, 110, 37, '#d4e6e0'); c.r(117, 26, 118, 37, '#4e6a72')
    for i, (x, t, q) in enumerate(((109, 17, RED), (112, 13, BLU), (115, 16, GRN))):
        c.r(x - 1, t - 1, x + 3, 26, OUT); c.r(x, t + 3, x + 2, 26, q[2]); c.r(x, t + 3, x, 26, q[3]); c.r(x, t, x + 2, t + 2, BEE[4]); c.px(x + 1, t, IRN[1])
    # the lamp: a brass foot, a green shade
    x = 88; c.on(ell(w, h, x, 31, 7.4, 3), OUT); c.on(ell(w, h, x, 30.6, 6.3, 2.1), BRS[2]); c.r(x - 4, 30, x, 30, BRS[3]); c.r(x - 1, 16, x + 1, 30, OUT); c.r(x, 16, x, 30, BRS[3])
    j = P(c, [(x - 6, 6), (x + 6, 6), (x + 12, 18), (x - 12, 18)], '#ffe9a0' if lit else GRN[2]); c.on(j & (xs < x - 2), '#fff8d8' if lit else GRN[3]); c.on(j & (xs + ys // 2 < x - 1), '#fffdf0' if lit else GRN[4]); c.on(j & (ys > 15), '#f6b954' if lit else GRN[1]); c.r(x - 1, 3, x + 1, 6, OUT); c.px(x, 4, BRS[3])
    return c


def horses():
    """two sawhorses and a plank of oak, the saw stopped half way: she's gone to measure it again. Canvas 124 x 66, foot (62, 58)"""
    w, h, F = 124, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (22, 88):
        for (a, b, q) in ((6, 12, 2), (16, 8, 1)):                                                              # far legs
            P(c, [(x + a, 28), (x + a + 5, 28), (x + b + 5, F - 8), (x + b, F - 8)], BEE[q])
        P(c, [(x + 1, 28), (x + 7, 28), (x + 1, F), (x - 6, F)], BEE[3]); c.r(x - 3, 46, x - 2, F - 2, BEE[4]); P(c, [(x + 14, 28), (x + 20, 28), (x + 27, F), (x + 20, F)], BEE[2])
        c.r(x - 2, 44, x + 23, 48, OUT); c.r(x - 1, 45, x + 22, 47, BEE[2]); c.r(x - 1, 45, x + 22, 45, BEE[4])
        c.r(x - 2, 22, x + 23, 30, OUT); c.r(x - 1, 23, x + 22, 29, BEE[3]); c.r(x - 1, 23, x + 22, 23, BEE[5]); c.r(x - 1, 28, x + 22, 29, BEE[1])
    j = P(c, [(5, 14), (120, 14), (118, 24), (3, 24)], OAK[4]); c.on(j & (ys == 15), OAK[5]); grain(c, j & (ys > 15), OAK[3], 26, 20, (5, 18)); c.r(3, 23, 118, 28, OUT); c.r(4, 24, 117, 27, OAK[2]); c.r(4, 24, 117, 24, OAK[3])
    for d in range(3):                                                                                       # end grain at the left, a knot
        c.px(5 + d * 2, 26, OAK[1])
    c.on(ell(w, h, 92, 19, 4, 2), OAK[2]); c.on(ell(w, h, 92, 19, 2, 1), OAK[1]); c.r(36, 15, 36, 23, BLU[1]); c.r(38, 15, 38, 23, BLU[1])                         # measured twice: two lines
    j = P(c, [(63, 11), (74, 13), (62, 44), (57, 42)], STL[2]); c.on(j & (xs * 3 + ys < 213), STL[4])                  # a panel saw, leaning back in its cut
    for y in range(14, 42, 3):
        n = np.nonzero(j[y])[0]; len(n) and c.px(int(n.min()) - 1, y, STL[1])
    c.grid(62, 0, "...OOOOOOO....\n..OhhhhhhhOO..\n.OhhhhhhhhhhO.\n.OhhOOOOOhhhO.\n.OhO.....OhhO.\n.OhO....OhhhO.\nOhhhOOOOhhhO..\nOmmmmmmmmmmO..\nOmmmmmmmmmmO..\n.OdddddddddO..\n.Oddbddddbdo..\n..OOOOOOOOO...", {'O': OUT, 'o': OUT, 'h': CHR[5], 'm': CHR[3], 'd': CHR[2], 'b': BRS[3]})
    c.r(56, 24, 69, 24, OUT); c.r(56, 25, 69, 27, OAK[2]); c.r(56, 28, 69, 28, OUT); c.r(56, 25, 69, 25, OAK[3])
    for (x, y) in ((58, 53), (63, 55), (68, 52), (60, 56), (71, 55), (65, 53), (55, 55), (74, 53)):                 # sawdust under it
        c.r(x, y, x + 3, y, SHV[2]); c.px(x + 1, y + 1, SHV[1])
    return c


def stages():
    """how a chair is made, for people who ask what it costs: a seat on its legs, the bow put in, the last one finished. Canvas 122 x 72, foot (61, 64)"""
    w, h, F = 122, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(2, F - 6, 119, F, OUT); c.r(3, F - 5, 118, F - 4, WAL[4]); c.r(3, F - 3, 118, F - 1, WAL[2])               # the low board they stand on
    for n, (x, q) in enumerate(((5, BEE), (44, BEE), (83, CHR))):
        s = 38
        for (a, b) in ((6, 9), (26, 23)):
            P(c, [(x + a, s + 6), (x + a + 4, s + 6), (x + b + 3, F - 9), (x + b, F - 9)], q[1])
        P(c, [(x + 4, s + 6), (x + 8, s + 6), (x + 5, F - 3), (x + 1, F - 3)], q[3]); P(c, [(x + 24, s + 6), (x + 28, s + 6), (x + 31, F - 3), (x + 27, F - 3)], q[2]); c.r(x + 4, F - 13, x + 28, F - 11, OUT); c.r(x + 5, F - 12, x + 27, F - 12, q[3])
        if n:
            k = (np.hypot((xs - x - 16) / 13.5, (ys - 24) / 21.) < 1) & (ys < s); i = (np.hypot((xs - x - 16) / 10.5, (ys - 24) / 18.) < 1) & (ys < s)
            c.on(k & ~i, OUT); k2 = (np.hypot((xs - x - 16) / 12.6, (ys - 24) / 20.) < 1) & ~(np.hypot((xs - x - 16) / 11.3, (ys - 24) / 18.8) < 1) & (ys < s); c.on(k2, q[4])
            for u in ((8, 12, 16, 20, 24) if n == 2 else (12, 20)):
                t = int(24 - 18.6 * np.sqrt(max(0, 1 - ((u - 16) / 11.) ** 2))) + 1; c.r(x + u - 1, t, x + u + 1, s, OUT); c.r(x + u, t, x + u, s, q[4] if u < 20 else q[3])
        k = ell(w, h, x + 16, s + 3, 15.5, 6); c.on(k, OUT); c.on(ell(w, h, x + 16, s + 2.6, 14.4, 4.8), q[3]); c.on(ell(w, h, x + 15, s + 1.8, 11.5, 3), q[4]); c.on(ell(w, h, x + 16, s + 2.6, 7, 1.8), q[3]); c.r(x + 6, s, x + 14, s, q[5])
        if n == 0:                                                                                           # the holes for the bow, and the bow itself lying across it
            for u in (7, 12, 16, 20, 25):
                c.r(x + u, s, x + u + 1, s + 1, BEE[0])
    for (x, y, s) in ((33, F - 11, 0), (40, F - 9, 2), (17, F - 9, 1)):
        curl(c, x, y, s)
    return c


def cradle():
    """a cradle, finished and oiled, on one long rocker a side: a hood with a heart cut through, turned posts, a red tag tied to the foot. Nobody ever came for it. Canvas 82 x 70, foot (41, 60)"""
    w, h, F = 82, 70, 60
    c = Cv(w, h); ys, xs = grid(w, h)
    for (dy, q) in ((-6, 1), (0, 3)):                                                                          # both rockers, the far one a shade behind
        d = np.hypot(xs - 41, ys - (F - 64 + dy)); k = (d <= 64.4) & (d > 58.6) & (np.abs(xs - 41) < 36.5) & (ys > F - 24); c.on(k, OUT); j = k & ~edge(k); c.on(j, CHR[q]); q == 3 and (c.on(j & (d < 60.8), CHR[5]), c.on(j & (d > 62.6), CHR[2]))
    P(c, [(24, 18), (72, 23), (69, 32), (24, 31)], CHR[1]); c.r(27, 24, 67, 30, '#2c1612'); c.r(29, 25, 65, 30, PAP[2]); c.r(29, 25, 65, 25, PAP[4]); c.r(29, 29, 65, 30, PAP[1])                 # the hollow, a clean sheet
    j = P(c, [(10, 30), (71, 30), (67, F - 10), (14, F - 10)], CHR[3]); c.on(j & (ys > F - 14), CHR[2]); grain(c, j & (ys > 34), CHR[2], 18, 31, (6, 15)); c.r(8, 29, 72, 33, OUT); c.r(9, 30, 71, 32, CHR[4]); c.r(9, 30, 71, 30, CHR[5])
    k = poly(w, h, [(5, 32), (5, 15), (9, 7), (17, 3), (28, 3), (33, 8), (35, 16), (32, 32)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CHR[3]); c.on(j & (ys < 9), CHR[5]); c.on(j & (ys >= 9) & (ys < 12), CHR[4])   # the hood
    c.r(21, 12, 21, 31, CHR[2]); c.on(poly(w, h, [(26, 31), (26, 14), (30, 9), (33, 13), (32, 31)]), OUT); c.on(poly(w, h, [(27, 31), (27, 15), (30, 11), (32, 14), (31, 31)]), '#3a1c16')
    stamp(c, 10, 17, ('.OO.OO.', 'OOOOOOO', 'OOOOOOO', '.OOOOO.', '..OOO..', '...O...'), {'O': '#2c1612'}); c.r(12, 23, 12, 23, CHR[5]); c.px(13, 24, CHR[5])
    for (x, t) in ((6, 30), (69, 17)):                                                                         # its posts go down into the rocker
        c.r(x, t, x + 6, F - 5, OUT); c.r(x + 1, t + 1, x + 5, F - 5, CHR[3]); c.r(x + 1, t + 1, x + 1, F - 5, CHR[5]); c.r(x + 5, t + 1, x + 5, F - 5, CHR[2]); c.r(x + 1, F - 6, x + 5, F - 6, CHR[1])
    disc(c, 72, 14, 3, 3, CHR[4]); c.px(71, 13, CHR[5]); c.r(69, 21, 75, 22, OUT)
    bar(c, (72, 23), (75, 30), 1, PAP[3]); P(c, [(71, 33), (76, 30), (80, 33), (80, 46), (71, 46)], RED[2]); c.r(72, 34, 72, 45, RED[4]); c.r(76, 33, 76, 33, PAP[4]); c.r(74, 38, 78, 38, PAP[3]); c.r(74, 41, 77, 41, PAP[2])           # the tag
    return c


def rocker():
    """a rocking chair with a woven seat, to be tried before you buy; it faces the door. Canvas 62 x 72, foot (30, 64)"""
    w, h, F = 62, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h)
    for (dx, dy, q) in ((8, -6, OAK[1]), (0, 0, None)):                                                         # far rocker, near rocker
        k = (np.hypot((xs - 28 - dx) / 1.5, ys - F + 23 - dy) < 23.4) & (np.hypot((xs - 28 - dx) / 1.5, ys - F + 25 - dy) > 21.4) & (ys > F - 9 + dy); c.on(k, OUT); c.on(k & ~edge(k), q or OAK[3])
    P(c, [(44, 38), (48, 38), (49, F - 8), (45, F - 8)], OAK[1]); P(c, [(20, 36), (24, 36), (24, F - 10), (20, F - 10)], OAK[1])                                 # far legs
    # back: five ladder slats between posts that lean
    P(c, [(15, 3), (20, 3), (26, 42), (21, 42)], OAK[2])
    for i, y in enumerate((7, 14, 21, 28)):
        x = 7 + i; P(c, [(x, y + 1), (x + 12, y - 3), (x + 12, y + 1), (x, y + 5)], OAK[4]); c.r(x + 2, y + 1, x + 9, y + 1, OAK[5]) if i == 0 else None
    P(c, [(4, 6), (9, 6), (17, F - 4), (12, F - 4)], OAK[3]); 
    for y in range(8, F - 6):
        c.px(5 + int((y - 6) * .145) + 1, y, OAK[5])
    disc(c, 6, 5, 2.2, 2.4, OAK[4]); disc(c, 17, 2.8, 1.6, 1.4, OAK[3])
    P(c, [(13, 42), (24, 36), (50, 36), (46, 45), (15, 47)], '#d8b978'); k = poly(w, h, [(14, 42), (24, 37), (49, 37), (45, 44), (15, 46)]) & ~edge(poly(w, h, [(13, 42), (24, 36), (50, 36), (46, 45), (15, 47)]))                 # the seat, woven
    c.on(k & ((xs // 3 + ys // 2) % 2 == 0), '#b48d4e'); c.on(k & (ys == 37), '#f2dca4')
    P(c, [(41, 44), (46, 44), (45, F - 4), (41, F - 4)], OAK[3]); c.r(42, 46, 42, F - 6, OAK[5]); c.r(16, 52, 43, 55, OUT); c.r(17, 53, 42, 54, OAK[3])
    P(c, [(11, 26), (44, 28), (48, 30), (47, 33), (12, 30)], OAK[4]); c.r(14, 28, 44, 29, OAK[5]); c.r(41, 31, 45, 44, OUT); c.r(42, 32, 44, 44, OAK[3]); c.r(42, 32, 42, 44, OAK[5])                                            # arm, its post
    c.r(24, 31, 24, 38, OUT)
    return c


def table():
    """where she drinks her tea: a cable spool stood on end, a pot, a mug with a lid of sawdust, a heel of bread, the bridge drawn on the back of a bill. Canvas 74 x 66, foot (37, 58)"""
    w, h, F = 74, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h)
    c.on(ell(w, h, 37, F - 6, 25.2, 6.2), OUT); c.on(ell(w, h, 37, F - 6, 23.9, 5), OAK[2]); c.on(ell(w, h, 37, F - 6.6, 22, 3.6), OAK[3])
    c.r(24, 28, 50, F - 6, OUT)
    for i, x in enumerate(range(25, 50, 4)):                                                                  # its drum, staved
        c.r(x, 28, min(49, x + 2), F - 7, OAK[(4, 4, 3, 3, 3, 2, 1)[i]]); c.r(x + 3, 28, min(49, x + 3), F - 7, OAK[1])
    c.on(ell(w, h, 37, F - 6, 13, 2.4) & (ys > F - 7), OAK[1])
    c.on(rect(w, h, 3, 21, 71, 26) | (ell(w, h, 37, 26, 34.6, 9.4) & (ys > 25)), OUT); c.on(rect(w, h, 4, 21, 70, 26) | (ell(w, h, 37, 25.6, 33.4, 8.4) & (ys > 25)), OAK[2]); c.on(ell(w, h, 37, 20, 34.6, 9.6), OUT); c.on(ell(w, h, 37, 20, 33.4, 8.4), OAK[4])
    k = ell(w, h, 37, 20, 33.4, 8.4); grain(c, k, OAK[3], 26, 51); c.on(k & ~ell(w, h, 37.6, 20.8, 33.4, 8.4), OAK[5])
    for x in (16, 31, 44, 58):
        c.px(x, 30 if x in (16, 58) else 32, BEE[5])
    # pot, mug, plan, bread
    c.on(ell(w, h, 22, 13, 9.6, 8), OUT); c.on(ell(w, h, 22, 13, 8.4, 6.8), BLU[1]); c.on(ell(w, h, 20, 11.4, 5.4, 4), BLU[2]); c.r(16, 9, 18, 10, BLU[3]); c.r(18, 4, 26, 7, OUT); c.r(19, 5, 25, 6, BLU[2]); disc(c, 22, 3, 1, 1, BRS[2])
    P(c, [(30, 13), (36, 7), (38, 9), (32, 17)], BLU[1]); c.on((np.hypot(xs - 12, ys - 13) < 5) & (np.hypot(xs - 12, ys - 13) > 2.2) & (xs < 14), OUT); c.on((np.hypot(xs - 12, ys - 13) < 4) & (np.hypot(xs - 12, ys - 13) > 3) & (xs < 14), BLU[2])
    P(c, [(39, 17), (60, 15), (63, 23), (41, 25)], PAP[3])
    for t in range(17):                                                                                       # a bow of beams: the bridge
        y = 22 - int(4.2 * np.sin(np.pi * t / 16)); c.px(43 + t, y, BLU[1]); t % 4 == 0 and c.r(43 + t, y, 43 + t, 22, BLU[1])
    c.r(43, 22, 60, 22, BLU[1])
    c.r(50, 5, 60, 16, OUT); c.r(51, 6, 59, 15, '#e6e0cc'); c.r(51, 6, 52, 15, '#fffcee'); c.r(58, 6, 59, 15, '#b4ab90'); c.r(51, 6, 59, 7, SHV[1]); c.r(52, 6, 56, 6, SHV[3]); c.r(60, 8, 63, 13, OUT); c.r(60, 10, 61, 11, '#e6e0cc'); c.r(51, 11, 59, 12, RED[2])
    return c


def _tea(face):
    """a chair of her own making, side on: two posts, three steamed slats between them, a board seat on four legs. face 1 looks east, -1 west (drawn, not mirrored: the light stays)"""
    w, h, F = 42, 62, 54
    c = Cv(w, h); m = (lambda x: x) if face > 0 else (lambda x: w - 1 - x)
    q = lambda a, i, d: P(c, [(m(x), y) for x, y in a], CHR[i if face > 0 else d])
    def leg(x, a, b, i, lit=None):                                                                             # 3 px of wood, its lit edge always on the left
        l, r = sorted((m(x), m(x + 2))); c.r(l - 1, a, r + 1, b, OUT); c.r(l, a + 1, r, b - 1, CHR[i]); lit and c.r(l, a + 1, l, b - 1, CHR[lit]); lit and c.r(r, a + 1, r, b - 1, CHR[i - 1])
    leg(15, 3, 34, 2); leg(15, 40, F - 7, 1); leg(34, 38, F - 7, 1)                                               # the far post and the far legs, under the seat
    a, b = sorted((m(16), m(33))); c.r(a, F - 13, b, F - 11, OUT); c.r(a, F - 12, b, F - 12, CHR[1])
    for t in (7, 15, 23):                                                                                      # the slats, all three alike
        q([(8, t + 6), (15, t), (15, t + 5), (8, t + 11)], 4, 3); l, r = (m(8), m(14)) if face > 0 else (m(14), m(8))
        for x in range(l + 1, r):
            u = x if face > 0 else w - 1 - x; c.px(x, t + 6 - int(round((u - 8) * 6 / 7.)) + 1, CHR[5])
    q([(7, 39), (14, 31), (38, 31), (34, 39)], 4, 4); a, b = sorted((m(16), m(36))); c.r(a, 32, b, 32, CHR[5])                                                                     # the seat, its front, its end
    q([(34, 39), (38, 31), (38, 36), (34, 44)], 2, 3)
    a, b = sorted((m(6), m(34))); c.r(a, 39, b, 44, OUT); c.r(a + 1, 40, b - 1, 43, CHR[3]); c.r(a + 1, 40, b - 1, 40, CHR[4]); c.r(a + 1, 43, b - 1, 43, CHR[1])
    leg(6, 9, F, 3, 5); leg(29, 44, F, 3, 5); a, b = sorted((m(9), m(28))); c.r(a, 48, b, 50, OUT); c.r(a, 49, b, 49, CHR[3])                                                    # the near post and leg, a stretcher
    l, r = sorted((m(6), m(8))); c.px(l, 9, CHR[5]); c.px(r, 9, CHR[4]); c.px(l + 1, 8, CHR[5]); c.r(l, 8, r, 8, CHR[5]); c.r(l, 7, r, 7, OUT)
    return c


def drafting(lit=False):
    """her drawing board, tilted on its trestle: your grandfather's house, front and side, every wall with two figures on it. A lamp clipped to its corner. Canvas 92 x 90, foot (46, 82)"""
    w, h, F = 92, 90, 82
    c = Cv(w, h); ys, xs = grid(w, h)
    for (a, b, q) in ((20, 30, 1), (66, 56, 1)):
        P(c, [(a, 40), (a + 5, 40), (b + 5, F - 6), (b, F - 6)], BEE[q])
    for (a, b, q) in ((18, 10, 3), (68, 76, 2)):
        P(c, [(a, 46), (a + 6, 46), (b + 6, F), (b, F)], BEE[q])
    c.r(16, 64, 75, 69, OUT); c.r(17, 65, 74, 68, BEE[3]); c.r(17, 65, 74, 65, BEE[5]); c.r(17, 68, 74, 68, BEE[1])
    j = P(c, [(12, 16), (79, 16), (85, 52), (6, 52)], BEE[3]); c.on(j & (ys < 18), BEE[5]); c.r(6, 51, 85, 57, OUT); c.r(7, 52, 84, 56, BEE[2]); c.r(7, 52, 84, 53, BEE[4]); c.r(7, 56, 84, 56, BEE[1])
    P(c, [(19, 20), (73, 20), (77, 48), (15, 48)], PAP[3]); c.r(21, 21, 71, 21, PAP[4])
    L = BLU[1]                                                                                              # the house from the front
    for t in range(9):
        c.px(26 + t, 32 - t, L); c.px(44 - t, 32 - t, L)
    c.r(25, 32, 45, 32, L); c.r(26, 32, 26, 43, L); c.r(44, 32, 44, 43, L); c.r(24, 43, 46, 43, L); c.r(33, 36, 37, 43, L); c.r(34, 37, 36, 43, PAP[2]); c.r(29, 35, 31, 38, BLU[2]); c.r(39, 35, 41, 38, BLU[2]); c.r(41, 24, 42, 28, L)
    c.r(52, 32, 70, 32, L); c.r(53, 26, 69, 26, L); c.r(52, 27, 52, 43, L); c.r(70, 27, 70, 43, L); c.r(50, 43, 72, 43, L); c.r(56, 35, 59, 38, BLU[2]); c.r(63, 35, 66, 38, BLU[2])                                      # and from the side
    for (a, b, y) in ((26, 44, 46), (52, 70, 46)):
        c.r(a, y, b, y, RED[2]); c.r(a, y - 1, a, y + 1, RED[2]); c.r(b, y - 1, b, y + 1, RED[2])
    bar(c, (50, 40), (66, 47), 1, OAK[4]); c.r(16, 48, 24, 50, OUT); c.r(17, 49, 23, 49, RED[3]); c.r(28, 48, 40, 50, OUT); c.r(29, 49, 39, 49, '#f2d060')
    # the lamp, on a jointed arm
    c.r(74, 14, 80, 22, OUT); c.r(75, 15, 79, 21, IRN[3]); c.px(75, 15, IRN[5]); bar(c, (77, 14), (83, 3), 1, BRS[3]); bar(c, (83, 3), (70, 5), 1, BRS[3])
    j = P(c, [(66, 3), (73, 3), (77, 13), (61, 13)], RED[2]); c.on(j & (xs * 2 + ys < 139), RED[3]); c.on(j & (xs * 2 + ys < 133), RED[4]); c.on(j & (xs - ys > 68), RED[1]); c.r(63, 13, 75, 14, '#ffeaa0' if lit else PAP[1]); lit and c.on(poly(w, h, [(63, 15), (75, 15), (77, 19), (61, 19)]) & ~rect(w, h, 73, 0, 91, 89), '#fff2c0')
    return c


def lumber():
    """oak in stick: four layers with laths between, the ends painted red against splitting. Canvas 106 x 58, foot (53, 50)"""
    w, h, F = 106, 58, 50
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (12, 48, 86):
        c.box(x, F - 5, x + 9, F, WAL[2]); c.r(x + 1, F - 4, x + 8, F - 4, WAL[4])
    j = P(c, [(9, 4), (100, 4), (97, 14), (4, 14)], OAK[4]); c.on(j & (ys == 5), OAK[5]); c.on(j & (ys == 9), OAK[2]); c.on(j & (ys == 10), OAK[5]); grain(c, j, OAK[3], 22, 61, (6, 20))
    for i, (y, a, b) in enumerate(((14, 4, 97), (25, 7, 101), (36, 3, 98))):
        c.r(a, y, b, y + 8, OUT); c.r(a + 1, y + 1, b - 1, y + 7, OAK[3]); c.r(a + 1, y + 1, b - 1, y + 1, OAK[5]); c.r(a + 1, y + 6, b - 1, y + 7, OAK[1]); grain(c, rect(w, h, a + 8, y + 2, b - 4, y + 5), OAK[2], 13, 70 + i, (5, 18))
        c.r(a + 1, y + 1, a + 4, y + 7, RED[2]); c.r(a + 1, y + 1, a + 4, y + 1, RED[4]); c.r(a + 5, y + 1, a + 5, y + 7, OAK[1])
        i < 2 and c.r(8, y + 9, 95, y + 10, '#2a1c18')
        for x in (16, 50, 88):
            i < 2 and (c.r(x, y + 8, x + 5, y + 11, OUT), c.r(x + 1, y + 9, x + 4, y + 10, BEE[4]))
    c.r(62, 28, 74, 28, PAP[3]); c.r(62, 30, 70, 30, PAP[3]); c.r(66, 27, 66, 31, PAP[3])                                                                  # her chalk
    c.r(26, 8, 61, 8, OAK[1]); c.r(59, 5, 61, 8, OAK[1]); c.r(24, 1, 58, 7, OUT); c.r(25, 2, 57, 3, CHR[4]); c.r(25, 4, 57, 6, CHR[2]); c.r(25, 2, 57, 2, CHR[5])                                                # one of cherry left on top
    return c


def chest():
    """Roy's tool chest, open the way he left it: blue outside, his tools in their places in the lid, his bib folded on the till. She dusts it. Canvas 78 x 74, foot (39, 66)"""
    w, h, F = 78, 74, 66
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(8, 3, 69, 33, OUT); c.r(9, 4, 68, 32, BLU[1]); c.r(9, 4, 68, 4, BLU[3]); c.r(9, 4, 9, 32, BLU[2]); c.r(12, 7, 65, 31, OUT); c.r(13, 8, 64, 31, OAK[2]); c.r(13, 8, 64, 9, OAK[1]); grain(c, rect(w, h, 14, 11, 63, 30), OAK[1], 14, 80)
    for (x, L, q) in ((16, 15, RED), (22, 12, BEE), (28, 17, BEE)):                                              # chisels in a loop
        c.r(x, 11, x + 4, 18, OUT); c.r(x + 1, 12, x + 3, 17, q[3]); c.r(x + 1, 12, x + 1, 17, q[4]); c.r(x, 18, x + 3, 13 + L, OUT); c.r(x + 1, 18, x + 2, 12 + L, STL[3])
    c.r(14, 20, 33, 22, OUT); c.r(14, 21, 33, 21, CHR[3])
    c.r(38, 12, 41, 30, OUT); c.r(39, 13, 40, 29, CHR[4]); c.r(38, 12, 60, 15, OUT); c.r(39, 13, 59, 14, STL[4])                                               # a square; a brace
    c.r(50, 18, 53, 31, OUT); c.r(51, 19, 52, 30, BEE[4]); c.r(45, 17, 59, 22, OUT); c.r(46, 18, 55, 21, IRN[4]); c.r(46, 18, 55, 18, STL[4]); c.r(56, 19, 58, 20, IRN[3])                   # a hammer
    c.r(4, 33, 73, 45, OUT); c.r(5, 34, 72, 44, '#2a1c18'); c.r(5, 34, 72, 34, BLU[1])                                                              # the well, its sliding till
    c.r(8, 35, 40, 44, OUT); c.r(9, 36, 39, 43, OAK[3]); c.r(9, 36, 39, 36, OAK[5]); c.r(11, 38, 37, 42, OAK[1])
    P(c, [(12, 33), (36, 33), (38, 41), (10, 41)], PAP[2]); c.r(13, 34, 35, 34, PAP[4]); c.r(12, 37, 37, 37, PAP[1]); c.r(20, 35, 21, 40, PAP[0]); bar(c, (26, 35), (34, 35), 1, '#e0a838')               # the bib; a pencil on it
    c.r(46, 37, 66, 43, OUT); c.r(47, 38, 65, 43, CHR[3]); c.r(47, 38, 65, 38, CHR[5]); P(c, [(54, 33), (59, 33), (57, 39), (52, 39)], STL[3]); c.r(61, 34, 64, 38, OUT); c.r(62, 35, 63, 38, WAL[4])          # his block plane
    c.r(3, 44, 74, F, OUT); c.r(4, 45, 73, F - 1, BLU[1]); c.r(4, 45, 73, 46, BLU[3]); c.r(4, 45, 5, F - 1, BLU[2]); c.r(72, 47, 73, F - 1, BLU[0]); c.r(4, F - 6, 73, F - 1, BLU[0]); c.r(4, F - 6, 73, F - 6, BLU[2]); c.r(4, 55, 73, 55, BLU[0])
    for x in (4, 66):
        c.r(x, 45, x + 7, 52, OUT); c.r(x + 1, 46, x + 6, 51, BRS[2]); c.r(x + 1, 46, x + 6, 46, BRS[3]); c.px(x + 3, 49, OUT)
    c.r(34, 45, 43, 56, OUT); c.r(35, 46, 42, 55, BRS[2]); c.r(35, 46, 42, 46, BRS[3]); c.r(38, 49, 39, 52, OUT)
    return c


def shutters():
    """a pair of shutters, green, a pine cut through each. The front one is half done: its last board is bare below the brush, and the pot stands by it. Canvas 74 x 88, foot (37, 80)"""
    w, h, F = 74, 88, 80
    c = Cv(w, h)
    for (x, y, q) in ((36, 4, 1), (4, 9, 2)):
        b = F - (0 if q == 2 else 4)
        c.r(x, y, x + 34, b, OUT); c.r(x + 1, y + 1, x + 33, b - 1, GRN[q]); c.r(x + 1, y + 1, x + 33, y + 1, GRN[4]); c.r(x + 1, y + 1, x + 2, b - 1, GRN[q + 1]); c.r(x + 32, y + 2, x + 33, b - 1, GRN[q - 1])
        for a in (12, 23):
            c.r(x + a, y + 2, x + a, b - 1, GRN[0]); c.r(x + a + 1, y + 2, x + a + 1, b - 1, GRN[q + 1])
        if q == 2:                                                                                             # the board that waits for its paint
            c.r(x + 24, y + 38, x + 33, b - 1, BEE[3]); c.r(x + 24, y + 38, x + 24, b - 1, BEE[4]); c.r(x + 33, y + 38, x + 33, b - 1, BEE[2]); grain(c, rect(w, h, x + 25, y + 42, x + 32, b - 2), BEE[2], 9, 4, (3, 6))
            for (a, n) in ((24, 5), (27, 11), (30, 2)):                                                          # three strokes of the brush
                c.r(x + a, y + 38, x + a + 2, y + 38 + n, GRN[2]); c.r(x + a, y + 38, x + a, y + 38 + n, GRN[3]); c.r(x + a, y + 39 + n, x + a + 1, y + 39 + n, GRN[1])
        for v in (y + 7, b - 14):
            c.r(x + 1, v, x + 33, v + 7, OUT); c.r(x + 1, v + 1, x + 33, v + 6, GRN[q + 1]); c.r(x + 1, v + 1, x + 33, v + 1, GRN[4]); c.r(x + 1, v + 6, x + 33, v + 6, GRN[q])
            for a in (5, 28):
                c.r(x + a, v + 3, x + a + 1, v + 3, GRN[0])
        for i, r in enumerate((0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 6, 0, 0)):                                      # the pine, whole in both
            c.r(x + 17 - r, y + 19 + i, x + 17 + r, y + 19 + i, '#1c2028'); q == 2 and r and c.px(x + 17 + r, y + 20 + i, GRN[3]) if i in (3, 7, 12) else None
    c.r(48, F - 13, 62, F, OUT); c.r(49, F - 12, 61, F - 1, IRN[4]); c.r(49, F - 12, 50, F - 1, IRN[5]); c.r(59, F - 12, 61, F - 1, IRN[3]); c.r(47, F - 15, 63, F - 11, OUT); c.r(48, F - 14, 62, F - 12, GRN[1]); c.r(49, F - 14, 61, F - 14, GRN[3]); c.r(52, F - 11, 54, F - 5, GRN[2]); c.r(52, F - 11, 52, F - 5, GRN[3])                       # the pot of paint
    bar(c, (56, F - 14), (66, F - 24), 2, BEE[4], BEE[5], BEE[2])
    return c


def offcuts():
    """a crate of ends, for the price of asking: dowels, a ball that was a newel, blocks with their rings. Canvas 62 x 64, foot (31, 56)"""
    w, h, F = 62, 64, 56
    c = Cv(w, h)
    for (x, t, n, q) in ((8, 12, 5, BEE), (15, 4, 4, CHR), (22, 14, 6, OAK), (44, 8, 5, BEE), (50, 18, 4, WAL)):
        c.r(x, t, x + n, 34, OUT); c.r(x + 1, t + 1, x + n - 1, 34, q[3]); c.r(x + 1, t + 1, x + 1, 34, q[4]); c.r(x + 1, t + 1, x + n - 1, t + 2, q[5])
    c.r(32, 28, 38, 34, OUT); c.r(33, 28, 37, 34, CHR[2]); disc(c, 35, 21, 7, 7, CHR[2]); disc(c, 34, 20, 5.4, 5.4, CHR[3], None); disc(c, 33, 18, 2.6, 2.2, CHR[4], None); c.r(32, 17, 33, 17, CHR[5]); c.r(31, 27, 39, 29, OUT); c.r(32, 28, 38, 28, CHR[4])
    c.r(4, 32, 57, F, OUT); c.r(5, 33, 56, 34, '#2a1c18')
    for i, y in enumerate((34, 41, 48)):
        c.r(5, y, 56, y + 6, OAK[(4, 3, 3)[i]]); c.r(5, y, 56, y, OAK[5]); c.r(5, y + 5, 56, y + 5, OAK[2]); c.r(5, y + 6, 56, y + 6, OUT); grain(c, rect(w, h, 14, y + 1, 48, y + 4), OAK[2], 5, y)
    for x in (4, 51):
        c.r(x, 32, x + 6, F, OUT); c.r(x + 1, 33, x + 5, F - 1, OAK[3]); c.r(x + 1, 33, x + 1, F - 1, OAK[5])
        for y in (37, 44, 51):
            c.px(x + 3, y, IRN[1])
    disc(c, 30, 44, 4.4, 4.4, BEE[4]); disc(c, 30, 44, 2.6, 2.6, BEE[2], None); disc(c, 30, 44, 1.4, 1.4, BEE[4], None)
    return c


def bob():
    """Roy's plumb bob, on a nail. It hangs dead straight. Canvas 14 x 68"""
    c = Cv(14, 68)
    disc(c, 7, 3, 1.4, 1.4, IRN[4]); c.r(7, 5, 7, 44, PAP[2])
    stamp(c, 2, 43, ('...OOOOO...', '...OabcO...', '..OOOOOOO..', '.OaabbbccO.', 'OaabbbbbccO', 'OaabbbbbccO', 'OaabbbbbccO', '.OabbbbbcO.', '.OabbbbbcO.', '..OabbbcO..', '..OabbbcO..', '...OabcO...', '...OabcO...', '...OabcO...', '....OsO....', '....OsO....', '.....O.....'), {'O': OUT, 'a': BRS[3], 'b': BRS[2], 'c': BRS[1], 's': STL[3]})
    return c


# ---------------------------------------------------------------- the room
def _window(c, q, night, on):
    """six panes in an oak frame, let in by herself: the corners meet; its sill is a plank with something on it"""
    x = K.px_(q); A = ('#141b2c', '#1f2b48', '#30406a') if night else ('#8fb4ba', '#bcd9d8', '#f0f8ec')
    c.r(x - 24, 13, x + 24, 53, OUT); c.r(x - 23, 14, x + 23, 52, OAK[3]); c.r(x - 23, 14, x + 23, 14, OAK[5]); c.r(x - 23, 14, x - 23, 52, OAK[4]); c.r(x + 22, 15, x + 23, 52, OAK[1]); c.r(x - 20, 17, x + 20, 50, OUT)
    for i, a in enumerate((x - 19, x - 5, x + 9)):
        for b in (18, 35):
            c.r(a, b, a + 10, b + 14, A[1]); c.r(a, b + 12, a + 10, b + 14, A[0])
            for t in range(6):
                (i + (b > 20)) % 2 == 0 and c.r(a + 7 - t, b + 1 + t, a + 9 - t, b + 1 + t, A[2])
    for (u, v, s, t) in ((x - 8, 18, x - 6, 49), (x + 6, 18, x + 8, 49), (x - 19, 33, x + 19, 34)):
        c.r(u, v, s, t, OAK[3]); c.r(u, v, u if t - v > 5 else s, t if t - v > 5 else v, OAK[4])
    c.r(x - 27, 51, x + 27, 57, OUT); c.r(x - 26, 52, x + 26, 55, OAK[4]); c.r(x - 26, 52, x + 26, 52, OAK[5]); c.r(x - 26, 56, x + 26, 56, OAK[1])
    if on == 'horse':                                                                                        # a little horse on wheels, no paint yet
        c.grid(x + 4, 37, "...........OOO..\n..........OaabO.\n.........OaabbbO\nO........ObbOOO.\nOOOOOOOOOObbO...\nObaaaaaaaabbO...\nObbbbbbbbbbcO...\nObbbbbbbbbccO...\nObccccccccccO...\nObcOOOOOOObcO...\nObcO.....ObcO...\nObcO.....ObcO...\nOOOOOOOOOOOOOO..\nOrrrrrrrrrrrrO..\n.OOO......OOO...", {'O': OUT, 'a': BEE[5], 'b': BEE[4], 'c': BEE[2], 'r': RED[2]})
    else:                                                                                                    # a geranium in a turned pot
        ys, xs = grid(c.w, c.h); a = x - 13
        k = ell(c.w, c.h, a, 37, 8, 6.4); c.on(k, OUT); c.on(ell(c.w, c.h, a, 37, 7, 5.4), GRN[2]); c.on(ell(c.w, c.h, a - 2, 35, 4, 3), GRN[3]); c.r(a - 4, 43, a + 4, 51, OUT); c.r(a - 3, 44, a + 3, 50, CHR[3]); c.r(a - 3, 44, a - 2, 50, CHR[4]); c.r(a - 3, 44, a + 3, 44, CHR[5])
        for (u, v) in ((-4, 32), (2, 31), (5, 36), (-1, 36)):
            c.r(a + u - 1, v - 1, a + u + 1, v + 1, RED[2]); c.px(a + u - 1, v - 1, RED[4]); c.px(a + u, v, RED[3])


def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h)
    K.planks(c, fl, FLR, seed=61, hs=(12, 13, 12, 14, 12), long=(80, 170))
    K.wear(c, fl, [[(7.5, 9), (7.8, 6.2), (9.4, 5.6), (11.4, 5.4)], [(7.8, 6.4), (7.4, 2.8), (4.6, 2.0)]], '#d8bc92', .16, 12)
    rng = np.random.default_rng(3)                                                                           # sawdust, grain by grain, thickest where she works
    for (x, z, rx, rz, n) in ((4.3, 1.8, 1.5, .3, 420), (10.4, 1.75, 1.3, .22, 300), (5.75, 4.05, 1.1, .2, 260), (7.8, 5.2, 2.6, 1.5, 90)):
        for _ in range(n):
            u, v = int(12 + 32 * rng.normal(x, rx * .55)), int(100 + 32 * rng.normal(z, rz * .7))
            if 12 < u < c.w - 16 and 101 < v < c.h - 13:
                c.r(u, v, u + int(rng.integers(0, 4)), v, ('#c9a676', '#dcc194', '#b8946a')[int(rng.integers(0, 3))])
    not night and K.sun(c, fl, WIN, .2, .75)
    rng = np.random.default_rng(8)
    for (x, z, rx, rz, n) in ((4.4, 1.8, 1.9, .3, 9), (10.3, 1.85, 1.4, .3, 6), (5.8, 4.4, 1.4, .3, 5), (8.3, 3.2, .8, .6, 2)):
        for i in range(n):
            curl(c, int(12 + (x + rng.uniform(-rx, rx)) * 32), int(100 + (z + rng.uniform(-rz, rz)) * 32), int(rng.integers(0, 3)))
    # the walls: milk paint on wide boards, and a rail of oak with pegs all the way round
    x, i = 12, 0
    while x < c.w - 12:
        n = int(rng.integers(15, 24)); e = min(c.w - 13, x + n - 1)
        q = (SLT[2], M(SLT[2], SLT[3], .3), SLT[2], M(SLT[1], SLT[2], .6))[i % 4]
        c.r(x, 8, e, 99, q); c.r(x, 8, x, 99, SLT[0]); c.r(x + 1, 8, x + 1, 99, SLT[3])
        for _ in range(3):
            u, v = x + int(rng.integers(3, n - 1)), int(rng.integers(18, 84)); u <= e and c.r(u, v, u, v + int(rng.integers(5, 13)), M(SLT[1], SLT[2], .45) if _ else SLT[3])
        x += n; i += 1
    c.r(12, 8, c.w - 13, 12, SLT[1]); c.r(12, 13, c.w - 13, 14, M(SLT[1], SLT[2], .5))
    c.r(12, 66, c.w - 13, 72, OUT); c.r(12, 67, c.w - 13, 71, OAK[3]); c.r(12, 67, c.w - 13, 67, OAK[5]); c.r(12, 71, c.w - 13, 71, OAK[1])
    for q in range(24, c.w - 20, 28):
        c.r(q, 68, q + 2, 71, OUT); c.px(q + 1, 69, OAK[5])
    c.r(12, 93, c.w - 13, 99, OUT); c.r(12, 94, c.w - 13, 98, OAK[2]); c.r(12, 94, c.w - 13, 94, OAK[4]); c.r(12, 98, c.w - 13, 98, OAK[1])
    c.r(238, 74, 294, 99, OUT)                                                                              # brick behind the stove
    for j, y in enumerate(range(75, 99, 6)):
        for u in range(239 - (j % 2) * 6, 294, 13):
            a, b = max(239, u), min(293, u + 11); a <= b and (c.r(a, y, b, y + 4, ('#8a4a3a', '#7a3f34', '#96543f')[(u + j) % 3]), c.r(a, y, b, y, '#b06c52'))
    _window(c, WIN[0], night, 'plant'); _window(c, WIN[1], night, 'horse')
    # the door to her loft: every panel of another wood, so that people can point
    x = K.px_(13.4)
    c.r(x - 19, 16, x + 19, 99, OUT); c.r(x - 18, 17, x + 18, 99, OAK[3]); c.r(x - 18, 17, x + 18, 17, OAK[5]); c.r(x - 18, 17, x - 17, 98, OAK[4]); c.r(x + 17, 18, x + 18, 98, OAK[1]); c.r(x - 15, 20, x + 15, 99, OUT); c.r(x - 14, 21, x + 14, 97, BEE[3]); c.r(x - 14, 21, x + 14, 21, BEE[5]); c.r(x - 14, 21, x - 14, 97, BEE[4]); c.r(x + 14, 22, x + 14, 97, BEE[1])
    for j, y in enumerate((25, 49, 73)):
        for i, a in enumerate((x - 11, x + 2)):
            q = (CHR, WAL, OAK, CHR, WAL, BEE)[j * 2 + i if (j, i) != (2, 1) else 5]; f = 2 if q is BEE else 3
            c.r(a, y, a + 9, y + 20, BEE[1]); c.r(a + 1, y + 1, a + 9, y + 20, q[f]); c.r(a + 1, y + 1, a + 8, y + 1, q[f - 1]); c.r(a + 1, y + 20, a + 9, y + 20, q[f + 1])
            for d in range(3):
                c.r(a + 3 + d * 2, y + 4 + d * 3 % 5, a + 3 + d * 2, y + 12 + d * 5 % 7, q[f - 1])
    c.on(ell(c.w, c.h, x + 11.5, 60, 2.6, 2.6), OUT); c.on(ell(c.w, c.h, x + 11.5, 60, 1.6, 1.6), BRS[3]); c.r(x - 14, 97, x + 14, 98, BEE[0]); c.r(x - 14, 99, x + 14, 99, '#c8843a' if night else '#17131a')
    for (nm, a, y) in (('saws', 182, 14), ('clamps', 279, 11), ('bob', 404, 16)):
        hang(c, WALLP[nm](), a, y, .72)
    K.frame(c, DOOR, [OUT, '#5a4430', '#8a6c4a', '#b8976a'])
    return c


FEET = {'bench': (64, 80), 'bench_bare': (64, 80), 'rack': (39, 104), 'stove': (28, 128), 'stove_n': (28, 128), 'lathe': (60, 76), 'counter': (64, 83), 'counter_n': (64, 83), 'horses': (62, 58), 'stages': (61, 64), 'cradle': (41, 60), 'rocker': (30, 64), 'table': (37, 58),
        'chair_E': (21, 54), 'chair_W': (20, 54), 'drafting': (46, 82), 'drafting_n': (46, 82), 'lumber': (53, 50), 'chest': (39, 66), 'shutters': (37, 80), 'offcuts': (31, 56)}
MAKE = {'bench': bench, 'bench_bare': lambda: bench(False), 'rack': rack, 'stove': stove, 'stove_n': lambda: stove(True), 'lathe': lathe, 'counter': counter, 'counter_n': lambda: counter(True), 'horses': horses, 'stages': stages, 'cradle': cradle, 'rocker': rocker, 'table': table,
        'chair_E': lambda: _tea(1), 'chair_W': lambda: _tea(-1), 'drafting': drafting, 'drafting_n': lambda: drafting(True), 'lumber': lumber, 'chest': chest, 'shutters': shutters, 'offcuts': offcuts}
WALLP = {'saws': saws, 'clamps': clamps, 'bob': bob}
FLAT = ()
DECO = ()
BOX = {'bench': (-1.85, -.5, 1.8, 0), 'bench_bare': None, 'rack': (-1.2, -.4, 1.2, 0), 'stove': (-.8, -.45, .8, 0), 'stove_n': None, 'lathe': (-1.68, -.45, 1.66, 0), 'counter': (-1.85, -.6, 1.85, 0), 'horses': (-1.5, -.4, 1.6, 0), 'stages': (-1.85, -.3, 1.85, 0), 'cradle': (-1.05, -.45, 1.0, 0),
       'rocker': (-.6, -.4, .6, 0), 'table': (-.95, -.55, .95, 0), 'chair_E': (-.42, -.35, .42, 0), 'chair_W': (-.42, -.35, .42, 0), 'drafting': (-1.2, -.6, 1.2, 0), 'lumber': (-1.55, -.5, 1.5, 0), 'chest': (-1.1, -.5, 1.1, 0), 'shutters': (-.95, -.3, .95, 0), 'offcuts': (-.85, -.45, .85, 0)}
PLACE = [('rack', 1.35, .5), ('bench', 4.4, 1.65), ('stove', 7.95, .9), ('lathe', 10.6, 1.3), ('counter', 11.4, 4.6), ('horses', 5.7, 3.8), ('chest', 1.35, 3.1), ('rocker', 1.3, 5.05), ('cradle', 3.0, 6.85), ('drafting', 5.6, 7.2), ('lumber', 1.85, 8.65),
         ('chair_E', 11.4, 6.85), ('table', 12.8, 6.85), ('chair_W', 14.2, 6.85), ('stages', 10.7, 8.75), ('offcuts', 14.05, 8.75), ('shutters', 13.85, 3.0)]
KEY, PIC, PRE, HER = 'shop_carp', 'room_carp', 'nh_', (8.3, 6.2)
SPOTS = {'the counter': (11.4, 5.4), 'Nell': (11.4, 3.6), 'the cradle': (3.0, 7.6), 'browse, the plank': (4.6, 5.0), 'browse, the chairs': (13.0, 7.8), 'browse, the stove': (8.6, 1.7), 'her loft': (13.4, .85), 'the drawing board': (5.4, 7.9), 'the bench': (4.4, 2.2), "Roy's chest": (1.4, 3.7)}
GLOW = [(12.15, 4.6, 70, 165, (255, 214, 140), .72), (6.3, 7.2, 68, 135, (255, 206, 130), .7), (7.95, .9, 34, 150, (255, 150, 76), .72), (8.2, 5, 0, 300, (222, 184, 140), .26)]
EXTRA = "folk:{browse:[[4.6,5],[13,7.8],[8.6,1.7]],spots:{nell:[11.4,3.6]}},\n  seat:{nh_rocker:{f:'E',dx:.06,lift:4},nh_chair_E:{f:'E',dx:.04},nh_chair_W:{f:'W',dx:.04}}"

K.roomy(MAKE, FEET, ('rack', 'cradle', 'rocker', 'horses'))
