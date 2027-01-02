"""feed_f.py: Bell's Feed & Stock from inside, the ground floor of Ezra's barn. He sells what animals eat and what they wear, and he'd sooner talk to the animals.

15 paces by 9. roomkit_f.py gives the beam, the side walls and the boards of the floor; every piece is drawn here by itself: its own silhouette, its own wood or iron, its own
wear. The bales, the apple barrel and the tied sacks are the ones that stand out of doors (decision 151). Light from the upper left; by night three barn lanterns, each its own pool.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
import street2_f as S2
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#2c2019', '#54402f', '#6f563f', '#886c50', '#a58a69']                                   # barn boards, swept, never scrubbed
FLOORC = '#6f563f'
BRN = ['#33261e', '#59422f', '#7a5d42', '#947452', '#b39369']                              # the wall: rough boards
PIN = ['#3a2417', '#6a452a', '#96683e', '#bd8c56', '#dab07a', '#f0d3a2']                        # pine
CHS = ['#2e1a14', '#54301f', '#7a4a2c', '#9e6a40', '#c08d5a', '#dcb482']                        # chestnut, oiled by hands
SGE = ['#27352c', '#3f5546', '#5c7560', '#7f9779', '#a8ba98', '#ccd8b8']                        # the barn's own green
RED = ['#431816', '#742722', '#9c3a30', '#be5a44', '#dc8868']                                   # and its red
CRM = ['#8a7a5c', '#bba985', '#ddcfa8', '#f3e9cb', '#fdf8e6']
SCK = ['#4e3b36', '#7d6350', '#a88b6b', '#cbb08a', '#e4d0aa', '#f3e6c8']                        # sacking: the tied sacks' own colours
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']
ZNC = ['#2b3038', '#525c66', '#7d8890', '#a5b0b2', '#ccd4d0', '#f0f4ec']
LTH = ['#2a1512', '#4e271b', '#76402a', '#9c5f3c', '#c08a5c', '#e2b98a']
HAY = S2.HAY
CRN = ['#7a4a14', '#b8781e', '#e0a42e', '#f6cc58', '#fdeca0']
WP, DP, DOOR, WIN = 15, 9, 7.5, (5.3,)


def straws(c, k, n, seed, tones=(1, 2, 3, 3, 4), lean=.5, size=(2, 6)):
    """loose straw on a mask: short strokes, each its own way"""
    ys, xs = np.nonzero(k)
    rng = np.random.default_rng(seed)
    for _ in range(n):
        i = int(rng.integers(0, len(xs)))
        s, q = rng.uniform(-lean, lean), HAY[int(rng.choice(tones))]
        for t in range(int(rng.integers(*size))):
            c.px(int(xs[i]) + t, int(round(ys[i] + s * t)), q, k)


def henprint(c, x, y, col, beak=None):
    """the hen he has printed on things. 16 x 11, x, y its upper left"""
    c.grid(x, y, "...........rr...\nr.........rrrr..\nrr........rrrrb.\nrrr......rrrr...\nrrrrrrrrrrrrr...\n.rrrrrrrrrrrr...\n.rrrrrrrrrrr....\n..rrrrrrrrrr....\n...rrrrrrrr.....\n.....r..r.......\n....rr.rr.......", {'r': col, 'b': beak or col})


# ---------------------------------------------------------------- what he weighs out
def bins():
    """the feed bins, built where they stand by his grandfather: one long chest, four lids. Corn's open. Something gnawed the end of it; there's a tin plate over the hole.
    Canvas 128 x 82, foot (64, 74)"""
    w, h, F = 128, 82, 74
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(8, F - 6, 119, F, OUT); c.r(9, F - 5, 118, F - 1, PIN[0])                                              # two sills it stands on
    c.r(5, 40, 122, F - 4, OUT)
    X = (6, 35, 64, 93, 122)
    for i in range(4):                                                                                       # each bay boarded by itself, no two alike
        a, b = X[i], X[i + 1] - 1
        q = 42
        for j, n in enumerate(((11, 9, 8), (8, 12, 8), (13, 15), (9, 9, 10))[i]):
            t = PIN[(3, 2, 3, 3, 2, 3)[(i * 2 + j) % 6]]
            c.r(a, q, b, q + n - 1, t); c.r(a, q, b, q, PIN[4] if j == 0 else PIN[3]); c.r(a, q + n - 1, b, q + n - 1, PIN[1])
            u = a + 3 + (i * 7 + j * 11) % 12
            c.r(u, q + 3, u + 9, q + 3, PIN[1] if t == PIN[2] else PIN[2]); c.r(u + 5, q + n - 4, min(b - 1, u + 13), q + n - 4, PIN[1] if t == PIN[2] else PIN[2])
            q += n
        if i:
            c.r(a - 2, 40, a + 1, F - 4, OUT); c.r(a - 1, 41, a, F - 5, PIN[2]); c.r(a - 1, 41, a - 1, F - 5, PIN[4])
    c.r(6, 41, 6, F - 5, PIN[5]); c.r(121, 42, 121, F - 5, PIN[1])
    # a painted board on each: oats, corn, bran, pellets for the hens
    for i, q in enumerate((20, 49, 78, 107)):
        y = 50 + (0, 1, 0, -1)[i]
        c.r(q - 9, y, q + 8, y + 13, OUT); c.r(q - 8, y + 1, q + 7, y + 12, CRM[2]); c.r(q - 8, y + 1, q + 7, y + 1, CRM[3]); c.r(q - 8, y + 12, q + 7, y + 12, CRM[1]); c.px(q - 7, y + 2, IRN[2]); c.px(q + 6, y + 2, IRN[2])
        if i == 0:
            c.r(q - 1, y + 3, q - 1, y + 11, HAY[1])
            for t in range(3):
                c.r(q - 4, y + 3 + t * 2, q - 3, y + 4 + t * 2, HAY[2]); c.r(q + 1, y + 3 + t * 2, q + 2, y + 4 + t * 2, HAY[1])
            c.r(q - 1, y + 2, q, y + 3, HAY[2])
        elif i == 1:
            c.r(q - 2, y + 3, q + 1, y + 9, CRN[2]); c.r(q - 2, y + 3, q - 1, y + 7, CRN[3]); c.px(q, y + 5, CRN[1]); c.px(q - 1, y + 8, CRN[1]); c.r(q - 4, y + 7, q - 3, y + 10, SGE[2]); c.r(q + 2, y + 6, q + 3, y + 10, SGE[1]); c.r(q - 2, y + 10, q + 1, y + 11, SGE[2])
        elif i == 2:
            c.on(poly(w, h, [(q - 1, y + 4), (q + 6, y + 11), (q - 7, y + 11)]), LTH[3]); c.on(poly(w, h, [(q - 1, y + 4), (q, y + 11), (q - 7, y + 11)]), LTH[4])
            for (u, v) in ((-3, 8), (0, 7), (2, 10), (-1, 10), (-5, 10), (4, 10)):
                c.px(q + u, y + v, LTH[2])
        else:
            henprint(c, q - 8, y + 1, RED[2], CRN[1])
    # the gnawed corner, mended with a flattened tin
    c.on(poly(w, h, [(110, 62), (120, 61), (120, 69), (109, 69)]), OUT); c.on(poly(w, h, [(111, 63), (119, 62), (119, 68), (110, 68)]), ZNC[2]); c.r(111, 63, 118, 63, ZNC[4]); c.px(112, 67, ZNC[0]); c.px(118, 67, ZNC[0]); c.px(118, 64, ZNC[0]); c.r(113, 65, 116, 65, '#a8683c')
    # the lids, sloping to the front
    for i in range(4):
        a, b = X[i], X[i + 1] - 1
        k = poly(w, h, [(a + 1 + (3 - 2 * i), 23), (b - 1 + (1 - 2 * i), 23), (b + 1, 41), (a - 1, 41)])
        c.on(k, OUT); j = k & ~edge(k)
        if i != 1:
            c.on(j, PIN[(4, 0, 3, 4)[i]]); c.on(j & (ys < 25), PIN[5]); c.on(j & (ys == 32), PIN[2]); c.on(j & (ys == 33), PIN[4 if i == 2 else 5]); c.on(j & (ys > 38), PIN[2])
            for (u, v, n) in ((6, 28, 9), (13, 36, 8), (4, 35, 5)):
                c.r(a + u + i, v, a + u + i + n, v, PIN[3 if i != 2 else 2], j)
            u = (a + b) // 2
            c.r(u - 4, 37, u + 4, 40, OUT); c.r(u - 3, 38, u + 3, 38, IRN[4]); c.r(u - 3, 39, u + 3, 39, IRN[2])                 # an iron pull
            for u in (a + 5, b - 6):
                c.r(u, 22, u + 2, 27, OUT); c.px(u + 1, 23, IRN[4]); c.r(u + 1, 24, u + 1, 26, IRN[3])
        else:                                                                                                  # corn, heaped, a tin scoop left in it
            c.on(j, '#2a1a10')
            m = j & (ys > 25 + np.abs(xs - 49) * .22)
            c.on(m, CRN[2]); c.on(m & ((xs * 5 + ys * 3) % 7 == 0), CRN[1]); c.on(m & ((xs * 3 + ys * 5) % 8 == 0), CRN[3]); c.on(m & (ys < 31 + np.abs(xs - 46) * .3) & ((xs + ys * 2) % 3 == 0), CRN[4]); c.on(m & (xs > 57), CRN[1]); c.on(m & (xs > 57) & ((xs + ys) % 3 == 0), CRN[2])
            c.r(35, 40, 63, 41, OUT); c.r(36, 40, 62, 40, PIN[3])
            bar(c, (54, 30), (61, 21), 2, PIN[3], PIN[5]); k = ell(w, h, 50, 32, 6.4, 4.6); c.on(k, OUT); c.on(ell(w, h, 50, 32, 5.2, 3.4), ZNC[3]); c.on(ell(w, h, 49.4, 33.4, 3.8, 2), CRN[3]); c.r(46, 30, 49, 30, ZNC[5])
    # corn's lid, thrown back against the wall: its under side, two battens
    k = poly(w, h, [(38, 5), (63, 6), (62, 23), (36, 23)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PIN[2]); c.on(j & (xs < 40), PIN[4]); c.on(j & (ys < 8), PIN[4]); c.on(j & (ys == 14), PIN[1]); c.r(42, 8, 45, 21, OUT); c.r(43, 9, 44, 20, PIN[3]); c.r(55, 8, 58, 21, OUT); c.r(56, 9, 57, 20, PIN[3]); c.on(j & (ys > 20), PIN[0])
    # what he keeps on the shut ones: a scoop that's lost its handle, a mouse trap that never works, a curry comb
    c.r(12, 29, 22, 34, OUT); c.r(13, 30, 21, 33, LTH[3]); c.r(13, 30, 21, 30, LTH[5]); c.r(14, 31, 20, 31, LTH[2]); c.r(14, 28, 20, 28, OUT); c.r(13, 34, 21, 34, SCK[4])                                       # a brush
    k = poly(w, h, [(100, 28), (113, 28), (115, 35), (99, 35)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CRM[3]); c.on(j & (ys > 32), CRM[1]); c.r(103, 30, 110, 30, IRN[4]); c.r(102, 32, 108, 32, IRN[4]); c.r(111, 27, 113, 33, OUT); c.r(112, 28, 112, 32, RED[3])     # his tally pad, a red pencil across it
    # spilt corn at its foot
    for (x, y) in ((44, F + 1), (47, F + 3), (52, F + 2), (55, F + 1), (59, F + 3), (40, F + 2)):
        c.r(x, y, x + 1, y, CRN[3]); c.px(x + 1, y + 1, CRN[1])
    return c


def drawers():
    """the seed drawers: chestnut, thirty small ones and three deep, a painted seed on each so nobody has to read. One's been left out; one front is new and hasn't darkened yet.
    Canvas 100 x 112, foot (50, 105)"""
    w, h, F = 100, 112, 105
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(7, F - 7, 92, F, OUT); c.r(8, F - 6, 91, F - 1, CHS[1]); c.r(8, F - 6, 91, F - 6, CHS[3])
    for q in (20, 64):
        c.on(ell(w, h, q + 8, F, 10, 3.6) & (ys <= F), OUT)
    c.r(9, 24, 90, F - 6, OUT); c.r(10, 25, 89, F - 7, CHS[1]); c.r(10, 25, 11, F - 7, CHS[4]); c.r(88, 25, 89, F - 7, CHS[0])
    PIC = [('#e07a30', SGE[3]), ('#c0443c', SGE[3]), ('#e8dcc0', '#8a5a94'), (CRN[3], SGE[2]), ('#6f9a4c', '#4c7a3a'), ('#e0a42e', '#7a4a2a')]
    for j in range(5):
        for i in range(6):
            x, y = 13 + i * 12 + (i > 2) * 2, 28 + j * 11
            new, out = (i, j) == (4, 1), (i, j) == (1, 2)
            f = PIN[4] if new else CHS[3] if (i * 5 + j * 3) % 7 != 0 else CHS[2]
            c.r(x, y, x + 10, y + 9, OUT); c.r(x + 1, y + 1, x + 9, y + 8, f); c.r(x + 1, y + 1, x + 9, y + 1, PIN[5] if new else CHS[4]); c.r(x + 1, y + 1, x + 1, y + 8, PIN[5] if new else CHS[4]); c.r(x + 1, y + 8, x + 9, y + 8, PIN[3] if new else CHS[2])
            if out:
                continue
            if not new:
                a, b = PIC[(i * 2 + j * 5 + i * j) % 6]                                                              # its seed, painted small, and a pull
                kind = (i + j * 2) % 4
                if kind == 0:
                    c.r(x + 3, y + 3, x + 4, y + 5, a); c.px(x + 3, y + 6, a); c.r(x + 3, y + 2, x + 4, y + 2, b)
                elif kind == 1:
                    c.r(x + 2, y + 3, x + 4, y + 5, a); c.px(x + 3, y + 2, b)
                elif kind == 2:
                    c.px(x + 2, y + 4, a); c.px(x + 4, y + 3, a); c.px(x + 3, y + 5, a); c.px(x + 5, y + 5, a)
                else:
                    c.r(x + 3, y + 2, x + 3, y + 6, b); c.r(x + 2, y + 3, x + 4, y + 4, a)
            c.r(x + 7, y + 4, x + 8, y + 6, OUT); c.r(x + 7, y + 4, x + 8, y + 5, BRS[2]); c.px(x + 7, y + 4, BRS[3])
    # the one that's out: its inside, paper twists standing in it
    x, y = 25, 50
    c.r(x, y, x + 10, y + 8, '#140b08'); k = poly(w, h, [(x, y + 1), (x + 10, y + 1), (x + 13, y + 9), (x - 3, y + 9)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#24140e'); c.on(j & (xs < x + 1), CHS[3]); c.on(j & (xs > x + 9), CHS[2])
    for (u, v) in ((x + 1, 0), (x + 6, 1)):
        c.r(u, y - 1 + v, u + 3, y + 8, OUT); c.r(u + 1, y + v, u + 2, y + 8, CRM[3 - v]); c.px(u + 1, y + 2 + v, RED[2])
    c.r(x - 4, y + 8, x + 14, y + 18, OUT); c.r(x - 3, y + 9, x + 13, y + 17, CHS[4]); c.r(x - 3, y + 9, x + 13, y + 9, CHS[5]); c.r(x - 3, y + 17, x + 13, y + 17, CHS[2]); c.r(x + 3, y + 12, x + 7, y + 15, OUT); c.r(x + 4, y + 13, x + 6, y + 14, BRS[2]); c.px(x + 4, y + 13, BRS[3]); c.r(x - 3, y + 19, x + 13, y + 20, CHS[1])
    c.r(11, 84, 88, 84, OUT); c.r(11, 85, 88, 85, CHS[4])
    for (x, n) in ((13, 24), (39, 21), (62, 25)):                                                              # three deep ones under them, cup pulls, one hangs crooked
        d = x == 39
        c.r(x, 87, x + n, 97, OUT); c.r(x + 1, 88, x + n - 1, 96, CHS[3]); c.r(x + 1, 88, x + n - 1, 88, CHS[4]); c.r(x + 1, 96, x + n - 1, 96, CHS[1]); c.r(x + 4, 93, x + n - 6, 93, CHS[2])
        u = x + n // 2
        c.r(u - 4, 90 + d, u + 3, 92 + d, OUT); c.r(u - 3, 90 + d, u + 2, 91 + d, BRS[2]); c.r(u - 3, 90 + d, u, 90 + d, BRS[3])
    # its top: a wide board, a jar of beans, a china egg in a nest, brown bottles for sheep that cough
    k = poly(w, h, [(9, 14), (90, 14), (94, 24), (5, 24)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CHS[4]); c.on(j & (ys == 15), CHS[5]); c.on(j & (ys > 21), CHS[2]); c.r(5, 23, 94, 26, OUT); c.r(6, 24, 93, 25, CHS[3]); c.r(6, 24, 93, 24, CHS[5]); c.r(40, 17, 58, 17, CHS[3]); c.r(66, 20, 76, 20, CHS[3])
    c.r(14, 5, 25, 21, OUT); c.r(15, 4, 24, 4, OUT); c.r(13, 2, 26, 5, OUT); c.r(14, 3, 25, 4, IRN[4]); c.r(14, 3, 20, 3, IRN[5]); c.r(15, 7, 24, 20, '#93a8a0'); c.r(15, 9, 24, 20, '#a83c34'); c.on(rect(w, h, 15, 9, 24, 20) & ((xs * 3 + ys * 2) % 5 < 2), '#6e2422'); c.r(16, 7, 16, 19, '#dce8dc'); c.r(24, 7, 24, 20, '#4e2020')
    k = ell(w, h, 44, 18, 9.4, 4); c.on(k, OUT); c.on(ell(w, h, 44, 18, 8.4, 3), HAY[1]); straws(c, ell(w, h, 44, 18, 8.4, 3), 26, 3); c.on(ell(w, h, 44, 12.6, 4.6, 6.2) | ell(w, h, 44, 14.4, 5.2, 4.4), OUT); c.on(ell(w, h, 44, 12.6, 3.6, 5.2) | ell(w, h, 44, 14.4, 4.2, 3.4), '#f4ead2'); c.on(ell(w, h, 43, 12, 1.4, 2.4), '#ffffff'); c.on(ell(w, h, 46, 15.6, 1.8, 1.8), '#d0c0a0'); c.r(39, 18, 49, 19, HAY[2]); c.r(40, 18, 43, 18, HAY[4])
    for (x, t, q) in ((66, 6, '#7a3c1c'), (74, 9, '#8a4a20'), (81, 7, '#6a3018')):
        c.r(x, t + 4, x + 6, 21, OUT); c.r(x + 2, t, x + 4, t + 4, OUT); c.r(x + 3, t + 1, x + 3, t + 4, '#c8b48a'); c.r(x + 1, t + 5, x + 5, 20, q); c.r(x + 1, t + 5, x + 1, 19, '#c07a40'); c.r(x + 1, 14, x + 5, 18, CRM[2]); c.r(x + 2, 16, x + 4, 16, RED[2] if x != 74 else IRN[3])
    return c


def counter(lit=False):
    """his counter: two old stall doors on their sides with a plank laid over, the barn's red, cream where the braces cross. On it the balance, a till that's a
    seed box, a jar of sugar lumps for horses, corn thrown down where the hen likes to stand, and a barn lantern to read the scale by. Canvas 124 x 82, foot (62, 73)"""
    w, h, F = 124, 82, 73
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(6, 42, 117, F, OUT)
    for d, (a, b) in enumerate(((7, 60), (63, 116))):                                                          # the two doors, their boards and their braces
        c.r(a, 43, b, F - 1, RED[2])
        for i, x in enumerate(range(a, b, 9)):
            c.r(x, 43, x, F - 1, RED[0]); c.r(x + 1, 43, x + 1, F - 1, RED[3]); (i + d) % 3 == 1 and c.r(x + 2, 43, x + 8, F - 1, RED[1])
        for (p, q) in (((a + 4, 48), (b - 4, F - 6)), ((a + 4, F - 6), (b - 4, 48))):
            n = q[0] - p[0]
            for t in range(n + 1):
                y = int(round(p[1] + (q[1] - p[1]) * t / n)); c.r(p[0] + t, y - 2, p[0] + t, y + 3, OUT)
            for t in range(n + 1):
                y = int(round(p[1] + (q[1] - p[1]) * t / n)); c.r(p[0] + t, y - 1, p[0] + t, y + 2, CRM[2]); c.px(p[0] + t, y - 1, CRM[3]); c.px(p[0] + t, y + 2, CRM[1])
        for (u, v, s, t) in ((a, 43, b, 47), (a, F - 6, b, F - 1), (a, 43, a + 4, F - 1), (b - 4, 43, b, F - 1)):
            c.r(u, v, s, t, OUT)
        for (u, v, s, t) in ((a, 43, b, 46), (a, F - 5, b, F - 1), (a, 43, a + 3, F - 1), (b - 3, 43, b, F - 1)):
            c.r(u, v, s, t, CRM[2]); c.r(u, v, s if s - u > 9 else u, t if t - v > 9 else v, CRM[3])
        c.r(b, 44, b, F - 1, CRM[1]); c.r(a, F - 1, b, F - 1, CRM[0]); c.r(a, 43, b, 43, CRM[0])
        for (x, y) in ((a + 9, 45), (a + 22, F - 3), (b - 14, 45), (a + 1, 58), (b - 1, 53)):                         # paint gone, wood through
            c.r(x, y, x + 3, y, PIN[2])
    c.r(61, 43, 62, F - 1, OUT)
    for y in (50, 62):                                                                                      # a hinge still on it
        c.r(7, y, 17, y + 3, OUT); c.r(8, y + 1, 16, y + 1, IRN[4]); c.r(8, y + 2, 16, y + 2, IRN[2]); c.px(15, y + 1, IRN[1]); c.px(11, y + 1, IRN[1]); c.r(106, y, 116, y + 3, OUT); c.r(107, y + 1, 115, y + 1, IRN[4]); c.r(107, y + 2, 115, y + 2, IRN[2]); c.px(108, y + 1, IRN[1]); c.px(112, y + 1, IRN[1])
    # the plank
    k = poly(w, h, [(8, 25), (115, 25), (121, 41), (2, 41)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PIN[4]); c.on(j & (ys == 26), PIN[5]); c.on(j & (ys == 33), PIN[2]); c.on(j & (ys == 34), PIN[5]); c.on(j & (ys > 38), PIN[3])
    for (x, y, n) in ((14, 29, 12), (52, 30, 9), (62, 37, 14), (100, 29, 10), (24, 37, 9), (84, 31, 8), (106, 36, 6)):
        c.r(x, y, x + n, y, PIN[3])
    c.r(2, 40, 121, 44, OUT); c.r(3, 41, 120, 43, PIN[3]); c.r(3, 41, 120, 41, PIN[5]); c.r(3, 43, 120, 43, PIN[1])
    # the balance: a cast foot, a brass beam, two pans, a weight in the left one
    c.r(18, 33, 32, 37, OUT); c.r(19, 34, 31, 36, IRN[2]); c.r(19, 34, 30, 34, IRN[4]); c.r(23, 14, 27, 33, OUT); c.r(24, 14, 26, 33, SGE[2]); c.r(24, 14, 24, 33, SGE[4]); disc(c, 25, 12, 2, 2, BRS[2]); c.px(24, 11, BRS[3])
    bar(c, (9, 17), (41, 13), 2, BRS[2], BRS[3]); c.r(24, 12, 26, 18, BRS[2]); c.r(24, 12, 24, 18, BRS[3])
    for (x, t, b) in ((9, 19, 29), (41, 15, 25)):
        for s in (-1, 1):
            for q in range(b - t):
                u = x + int(round(s * 6 * q / (b - t))); c.px(u + s, t + q, OUT); c.px(u, t + q, BRS[3] if q % 3 else BRS[1])
        k = ell(w, h, x, b, 8.4, 3.2) & (ys >= b - 1); c.on(k | rect(w, h, x - 8, b - 2, x + 8, b - 1), OUT); c.r(x - 7, b - 1, x + 7, b - 1, BRS[3]); c.on(ell(w, h, x, b, 7.4, 2.4) & (ys >= b), BRS[1]); c.r(x - 5, b, x - 1, b, BRS[2])
    c.r(5, 22, 11, 27, OUT); c.r(6, 23, 10, 27, IRN[3]); c.r(6, 23, 7, 26, IRN[5]); c.r(7, 20, 9, 22, OUT); c.px(8, 21, IRN[4])
    for (x, n) in ((37, 5), (39, 3)):
        c.r(x, 22 if n == 5 else 21, x + n + 2, 23, CRN[2] if n == 5 else CRN[3])
    # the till: a seed box with a drawer in it, a cup of pencils, his ledger lying open against it
    k = poly(w, h, [(52, 14), (74, 14), (76, 20), (50, 20)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SGE[4]); c.on(j & (ys == 15), SGE[5]); c.r(50, 20, 76, 35, OUT); c.r(51, 21, 75, 34, SGE[3]); c.r(51, 21, 51, 34, SGE[4]); c.r(75, 21, 75, 34, SGE[1]); c.r(53, 26, 73, 33, OUT); c.r(54, 27, 72, 32, PIN[3]); c.r(54, 27, 72, 27, PIN[5]); c.r(54, 32, 72, 32, PIN[1]); c.r(61, 29, 65, 31, OUT); c.r(62, 29, 64, 30, BRS[3])
    c.r(55, 22, 58, 24, CRN[2]); c.r(61, 22, 63, 24, '#c0443c'); c.r(66, 22, 70, 24, SGE[5])                                      # what's left of its picture
    c.r(55, 7, 61, 17, OUT); c.r(56, 9, 60, 16, ZNC[3]); c.r(56, 9, 56, 16, ZNC[5]); c.r(60, 9, 60, 16, ZNC[1]); c.r(56, 3, 57, 9, OUT); c.px(57, 5, CRN[3]); c.r(57, 5, 57, 8, CRN[2]); c.r(59, 5, 60, 9, OUT); c.r(60, 6, 60, 8, RED[3])
    # sugar lumps
    c.r(80, 17, 91, 34, OUT); c.r(81, 15, 90, 17, OUT); c.r(81, 18, 90, 33, '#9ab4b0'); c.on(rect(w, h, 82, 21, 89, 32) & ((xs // 3 + ys // 3) % 2 == 0), '#fbf8ee'); c.on(rect(w, h, 82, 21, 89, 32) & ((xs // 3 + ys // 3) % 2 == 1), '#d4d0c4'); c.r(81, 18, 81, 32, '#e4f0ea'); c.r(82, 15, 89, 16, RED[3]); c.r(82, 15, 85, 15, RED[4]); c.r(90, 19, 90, 33, '#5c7674')
    # corn, where she stands
    for (x, y) in ((95, 33), (99, 30), (97, 37), (92, 36), (101, 34), (94, 29)):
        c.r(x, y, x + 1, y, CRN[3]); c.px(x + 1, y + 1, CRN[1])
    stood(c, 103, 9, lit)
    return c


def scale():
    """the platform scale: cast iron, green once, a brass beam with a poise on it, a plate worn bright by sacks. A sack of oats is still on it. Canvas 62 x 96, foot (31, 88)"""
    w, h, F = 62, 96, 88
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(24, 12, 37, 66, OUT); c.r(25, 13, 36, 65, SGE[1]); c.r(25, 13, 27, 65, SGE[3]); c.r(28, 13, 28, 65, SGE[2]); c.r(35, 13, 36, 65, SGE[0])                       # the pillar, a panel cast in it
    c.r(29, 28, 34, 60, SGE[0]); c.r(30, 29, 34, 60, SGE[1]); c.r(30, 60, 34, 60, SGE[3])
    for (x, y) in ((26, 41), (32, 18), (27, 57), (34, 49)):
        c.r(x, y, x + 1, y + 1, '#8a5030')
    c.on(poly(w, h, [(20, 9), (41, 9), (39, 14), (22, 14)]), OUT); c.on(poly(w, h, [(22, 10), (39, 10), (38, 13), (23, 13)]), SGE[3]); c.r(22, 10, 39, 10, SGE[5])                # its head
    c.r(22, 2, 24, 9, OUT); c.r(23, 3, 23, 9, IRN[4]); c.r(50, 2, 52, 13, OUT); c.r(51, 3, 51, 12, IRN[4])                                                                    # two posts, the beam between them
    c.r(8, 4, 56, 8, OUT); c.r(9, 5, 55, 7, BRS[2]); c.r(9, 5, 55, 5, BRS[3]); c.r(9, 7, 55, 7, BRS[1])
    for x in range(26, 50, 3):
        c.r(x, 6, x, 7, '#5a3a14')
    c.r(37, 2, 43, 10, OUT); c.r(38, 3, 42, 9, IRN[3]); c.r(38, 3, 39, 9, IRN[5]); c.r(8, 8, 10, 14, OUT); c.r(9, 8, 9, 13, IRN[4]); c.r(5, 14, 13, 18, OUT); c.r(6, 15, 12, 17, IRN[3]); c.r(6, 15, 8, 16, IRN[5])
    # the platform, four small wheels
    for x in (9, 45):
        disc(c, x + 3, F - 2, 4, 3.4, IRN[2]); c.px(x + 3, F - 2, IRN[5]); c.r(x + 1, F - 5, x + 3, F - 5, IRN[4])
    k = poly(w, h, [(9, 64), (52, 64), (57, 78), (4, 78)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ZNC[2]); c.on(j & (ys < 67), ZNC[4]); c.on(j & (xs < 9 + (78 - ys) * .4), ZNC[4]); c.on(j & (np.abs(xs - 31) < 15) & (np.abs(ys - 71) < 4) & ((xs + ys * 2) % 5 < 2), ZNC[3]); c.on(j & (xs > 50), ZNC[1])
    c.r(4, 77, 57, F - 5, OUT); c.r(5, 78, 56, F - 6, SGE[2]); c.r(5, 78, 56, 78, SGE[4]); c.r(5, F - 6, 56, F - 6, SGE[0]); c.r(17, 80, 20, 80, '#8a5030'); c.r(39, 81, 44, 81, '#8a5030')
    # oats, in a sack rolled down to show them
    k = ell(w, h, 31, 60, 13.4, 14.6) & (ys < 74) | rect(w, h, 20, 60, 42, 73); c.on(k, OUT); j = k & ~edge(k); c.on(j, SCK[3]); c.on(j & (xs < 26), SCK[4]); c.on(j & (xs > 37), SCK[2]); c.on(j & (ys > 70), SCK[2]); c.r(23, 62, 24, 69, SCK[2]); c.r(34, 57, 35, 66, SCK[2]); c.r(28, 66, 30, 71, SCK[2])
    c.r(18, 47, 44, 54, OUT); c.r(19, 48, 43, 53, SCK[4]); c.r(19, 48, 43, 48, SCK[5]); c.r(19, 53, 43, 53, SCK[2]); c.r(38, 49, 43, 52, SCK[3])
    c.on(ell(w, h, 31, 47, 12.4, 4.4), OUT); c.on(ell(w, h, 31, 47, 11.2, 3.2), HAY[2]); m = ell(w, h, 31, 47, 11.2, 3.2); c.on(m & (ys > 48), HAY[1]); c.on(ell(w, h, 28, 45.6, 6.4, 1.8), HAY[3]); [c.r(x, y, x + 1, y, HAY[q]) for (x, y, q) in ((23, 46, 4), (27, 45, 4), (31, 46, 4), (35, 47, 3), (25, 48, 3), (30, 49, 2), (37, 48, 2), (22, 48, 1), (33, 45, 3), (28, 47, 1), (39, 47, 1))]
    c.r(28, 59, 34, 59, RED[2]); c.r(31, 57, 31, 62, RED[2]); c.px(29, 58, RED[2]); c.px(33, 58, RED[2])
    return c


def saddle():
    """a saddle on a sawhorse of its own, waiting for a girth; the blanket under it is the blue plaid off Tuck's bed. It looks to the right: horn there, cantle behind. Canvas 80 x 84, foot (40, 77)"""
    w, h, F = 80, 84, 77
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for (a, b, q) in (((23, 38), (30, F - 5), 1), ((55, 38), (49, F - 5), 1), ((17, 38), (8, F - 1), 2), ((60, 38), (69, F - 1), 2)):
        bar(c, a, b, 4, PIN[q], PIN[q + 2], PIN[q - 1])
    c.r(12, 66, 68, 69, OUT); c.r(13, 67, 67, 68, PIN[2]); c.r(13, 67, 67, 67, PIN[4]); c.r(5, 36, 74, 42, OUT); c.r(6, 37, 73, 41, PIN[3]); c.r(6, 37, 73, 37, PIN[5]); c.r(6, 41, 73, 41, PIN[1])
    B_ = ['#26414f', '#3f6678', '#6590a0', '#a8c4c4']                                                         # the blanket
    k = poly(w, h, [(17, 27), (62, 27), (66, 54), (54, 57), (42, 54), (27, 57), (13, 54)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, B_[1])
    c.on(j & ((xs + ys // 9) % 11 < 3), B_[0]); c.on(j & (ys % 9 < 3), B_[0]); c.on(j & ((xs + ys // 9) % 11 == 6), B_[3]); c.on(j & (ys % 9 == 5), B_[2])
    for x in range(14, 66, 3):
        y = max([q for q in range(h) if k[q, x]] or [0]); y and c.r(x, y + 1, x, y + 2, B_[3])
    # the skirt: one round-cornered hide, stitched along its edge
    k = (rect(w, h, 17, 26, 63, 46) & ~((xs < 23) & (np.hypot(xs - 23, ys - 40) > 6) & (ys > 40)) & ~((xs > 57) & (np.hypot(xs - 57, ys - 40) > 6) & (ys > 40))); c.on(k, OUT); j = k & ~edge(k); c.on(j, LTH[2]); c.on(j & (xs < 23), LTH[3]); c.on(j & (ys > 43), LTH[1])
    i = j & ~edge(j); c.on(edge(i) & (ys > 30) & ((xs + ys) % 3 == 0), LTH[5])
    # the seat, one long dip from the cantle to the swell
    P = [(10, 17), (12, 10), (17, 6), (23, 6), (27, 10), (30, 17), (36, 22), (43, 23), (49, 20), (53, 15), (58, 13), (63, 16), (65, 24), (62, 31), (50, 35), (30, 35), (16, 31), (11, 25)]
    k = poly(w, h, P); c.on(k, OUT); j = k & ~edge(k); c.on(j, LTH[3]); c.on(j & (ys > 29), LTH[2]); c.on(j & (xs < 24) & (ys < 26), LTH[4]); c.on(j & (xs > 58), LTH[2])
    for (x, y, n) in ((13, 10, 9), (12, 12, 4), (12, 14, 3), (30, 22, 8), (34, 24, 13), (50, 21, 6), (54, 16, 6)):
        c.r(x, y, x + n, y, LTH[5], j)
    for (x, y) in ((25, 12), (27, 16), (30, 20), (34, 23)):
        c.r(x, y, x + 1, y + 5, LTH[2], j)
    # the horn, leaning a little forward
    c.on(poly(w, h, [(56, 7), (62, 6), (63, 15), (55, 15)]), OUT); c.on(poly(w, h, [(58, 8), (61, 8), (61, 14), (57, 14)]), LTH[3]); c.r(57, 8, 57, 13, LTH[5]); c.on(ell(w, h, 60, 5, 6.4, 3.2), OUT); c.on(ell(w, h, 60, 4.7, 5.2, 2), LTH[3]); c.r(56, 4, 60, 4, LTH[5])
    # the fender and its stirrup, over everything
    k = poly(w, h, [(37, 28), (48, 28), (49, 44), (45, 52), (40, 52), (35, 44)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, LTH[3]); c.on(j & (xs < 39), LTH[5]); c.on(j & (xs > 45), LTH[2]); disc(c, 42.5, 37, 2, 2, LTH[2], None); c.px(42, 36, LTH[5])
    k = poly(w, h, [(39, 51), (46, 51), (51, 65), (51, 69), (34, 69), (34, 65)]); c.on(k, OUT); c.on(poly(w, h, [(40, 53), (45, 53), (49, 64), (49, 67), (36, 67), (36, 64)]), PIN[4]); c.on(poly(w, h, [(41, 56), (44, 56), (46, 63), (39, 63)]), B_[0]); c.r(36, 66, 49, 67, PIN[2]); c.r(36, 64, 48, 64, PIN[5])
    for (x, y) in ((22, 31), (55, 30)):                                                                       # strings
        disc(c, x, y, 1.4, 1.4, BRS[2]); c.px(x, y - 1, BRS[3]); c.r(x - 1, y + 2, x - 1, y + 13, LTH[5]); c.r(x + 1, y + 2, x + 1, y + 10, LTH[4])
    return c


def chicks(lit=False):
    """a crate of new chicks under a warm lamp: seven, and the brown one is looking at the door. Canvas 74 x 78, foot (33, 70)"""
    w, h, F = 74, 78, 70
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # the lamp's arm, bolted to the crate's back corner, its cord, a tin shade
    c.r(59, 8, 62, 40, OUT); c.r(60, 9, 60, 40, IRN[4]); c.r(61, 9, 61, 40, IRN[2]); c.r(36, 7, 62, 10, OUT); c.r(37, 8, 61, 8, IRN[4]); c.r(37, 9, 61, 9, IRN[2]); c.r(36, 9, 38, 13, OUT); c.r(37, 9, 37, 13, IRN[4])
    # inside: the far wall, straw
    k = poly(w, h, [(9, 32), (57, 32), (62, 50), (4, 50)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PIN[1]); c.on(j & (ys > 36), HAY[2]); straws(c, j & (ys > 36), 130, 8); c.on(j & (ys < 36), PIN[1]); c.on(j & (ys == 34), PIN[2]); c.on(j & (xs > 55) & (ys > 36), HAY[1])
    Y_ = ['#a8741e', '#e8b43a', '#ffdc6a', '#fff2b0']
    for (x, y, d, q) in ((15, 38, 1, 0), (26, 36, -1, 0), (47, 37, 1, 0), (37, 39, 0, 1), (20, 44, -1, 0), (30, 45, 1, 0), (50, 45, -1, 0)):          # each its own way round; the brown one faces us
        P = ['#7a4c28', '#ac7a44', '#d2a266', '#f0d4a4'] if q else Y_
        c.on(ell(w, h, x, y + 1.6, 5, 3.6), OUT); disc(c, x + d * 2.4, y - 3, 2.6, 2.4, P[2])
        c.on(ell(w, h, x, y + 1.4, 4, 2.6), P[1]); c.on(ell(w, h, x - .8, y + .6, 2.6, 1.4), P[2]); c.px(int(x + d * 2.4) - 1, y - 5, P[3])
        if d:
            c.px(int(x + d * 3.6), y - 3, OUT); c.r(int(x + d * 5.6), y - 3, int(x + d * 5.6) + (d > 0), y - 2, '#e07a30'); c.r(int(x - d * 3) - 1, y, int(x - d * 3) + 1, y, P[0])
        else:
            c.px(x - 2, y - 3, OUT); c.px(x + 2, y - 3, OUT); c.r(x - 1, y - 2, x + 1, y - 2, '#e07a30'); c.r(x, y - 1, x, y - 1, '#b85a20')
    if lit:                                                                                                  # the lamp's warmth on what is nearest to it
        g = c.a[..., :3].astype(float); d = np.hypot((xs - 36) / 24., (ys - 40) / 11.); v = (np.round(np.clip(1.15 - d, 0, .75) * 3) / 3)[..., None] * (j | (c.m & (ys > 28) & (ys < 48)))[..., None] * .55; g = g * (1 - v) + np.minimum(g * np.array([1.34, 1.12, .8]) + np.array([34, 18, 0]), 255) * v; c.a[..., :3] = g.astype(np.uint8)
    # the front: two boards, wire above them, corner posts
    c.r(4, 48, 62, F, OUT); c.r(5, 49, 61, F - 1, PIN[1])
    for (y, n, q) in ((49, 9, 3), (59, 10, 4)):
        c.r(5, y, 61, y + n - 1, PIN[q]); c.r(5, y, 61, y, PIN[5]); c.r(5, y + n - 1, 61, y + n - 1, PIN[1])
        for (u, v, m) in ((12, 3, 9), (30, 6, 12), (48, 4, 8)):
            c.r(u + (y > 50) * 5, y + v, u + (y > 50) * 5 + m, y + v, PIN[2])
    for x in (5, 57):
        c.r(x - 1, 46, x + 5, F, OUT); c.r(x, 47, x + 4, F - 1, PIN[3]); c.r(x, 47, x, F - 1, PIN[5]); c.r(x + 4, 47, x + 4, F - 1, PIN[1])
        for y in (52, 63):
            c.r(x + 2, y, x + 2, y + 1, IRN[1])
    c.r(22, 52, 44, 64, OUT); c.r(23, 53, 43, 63, CRM[2]); c.r(23, 53, 43, 53, CRM[3]); c.r(23, 63, 43, 63, CRM[1]); c.on(ell(w, h, 31, 59, 3.6, 2.8), '#e8b43a'); disc(c, 34, 56, 1.8, 1.6, '#e8b43a', None); c.px(35, 56, OUT); c.r(37, 57, 38, 57, '#d06a28'); c.r(30, 62, 30, 62, '#d06a28'); c.r(33, 62, 33, 62, '#d06a28')
    # the drinker, on a bracket at the corner
    c.r(62, 58, 73, 61, OUT); c.r(62, 59, 72, 60, PIN[4]); bar(c, (63, 67), (70, 61), 1, IRN[3], IRN[4])
    c.r(63, 42, 71, 58, OUT); c.r(64, 43, 70, 54, '#a8c0bc'); c.r(64, 43, 65, 54, '#e4f0ea'); c.r(64, 48, 70, 54, '#5c8c9c'); c.r(64, 48, 65, 54, '#a4ccd0'); c.r(62, 55, 72, 59, OUT); c.r(63, 56, 71, 58, RED[3]); c.r(63, 56, 71, 56, RED[4])
    # the shade
    k = poly(w, h, [(33, 13), (41, 13), (50, 24), (24, 24)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (xs < 34), RED[3]); c.on(j & (xs > 43), RED[1]); c.r(34, 15, 35, 19, RED[4]); c.r(24, 23, 50, 25, OUT); c.r(25, 24, 49, 24, RED[4])
    disc(c, 37, 26, 3.4, 2.4, '#ffd070' if lit else '#e8a850'); c.r(35, 25, 38, 26, '#fff4c4')
    return c


def eggs():
    """the morning's eggs: a wire basket on an apple box stood on its end, an honesty tin beside it. Brown, white, one blue. Canvas 50 x 66, foot (25, 59)"""
    w, h, F = 50, 66, 59
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(6, 34, 43, F, OUT); c.r(7, 35, 42, F - 1, PIN[2]); c.r(7, 35, 8, F - 1, PIN[4]); c.r(41, 35, 42, F - 1, PIN[1]); c.r(12, 39, 37, F - 5, OUT); c.r(13, 40, 36, F - 6, '#24160f')                   # the box, open to us
    c.r(13, F - 9, 36, F - 6, HAY[1]); straws(c, rect(w, h, 13, F - 11, 36, F - 6), 34, 5)
    for (x, y, q) in ((17, 49, 0), (24, 50, 1), (31, 49, 0)):                                                    # more on the straw inside
        c.on(ell(w, h, x, y, 3.8, 3.4), OUT); c.on(ell(w, h, x, y, 2.8, 2.4), ('#a86c40', '#c4bca4')[q]); c.px(x - 1, y - 1, ('#d89c6c', '#f0ead8')[q])
    c.r(7, F - 4, 42, F - 1, PIN[3]); c.r(7, F - 4, 42, F - 4, PIN[5]); c.r(7, F - 5, 42, F - 5, OUT)
    k = poly(w, h, [(8, 27), (41, 27), (44, 34), (5, 34)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, PIN[4]); c.on(j & (ys == 28), PIN[5]); c.r(5, 34, 44, 37, OUT); c.r(6, 35, 43, 36, PIN[3]); c.r(6, 35, 43, 35, PIN[5])
    # the basket
    t = np.hypot((xs - 20) / 13.5, (ys - 15) / 13.); m = (np.abs(t - 1) < .075) & (ys < 18); c.on(m, IRN[1]); c.on(m & (xs < 20), IRN[3])
    k = poly(w, h, [(6, 15), (34, 15), (31, 31), (9, 31)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#3a2a20')
    E_ = [('#8a5230', '#b87a4c', '#e0aa7c'), ('#b8ae96', '#ece4d0', '#ffffff'), ('#8a5230', '#c08656', '#e8b688'), ('#6a8e92', '#a4c4c2', '#dcecea')]
    for (x, y, q) in ((11, 27, 0), (18, 28, 1), (25, 28, 2), (13, 21, 2), (20, 22, 0), (28, 22, 1), (10, 16, 1), (17, 15, 0), (24, 14, 3), (30, 16, 2)):
        c.on(ell(w, h, x, y, 4.2, 4.6) & (ys < 31), OUT); c.on(ell(w, h, x, y, 3.2, 3.6) & (ys < 31), E_[q][1]); c.on(ell(w, h, x + 1.4, y + 1.6, 1.6, 1.6) & (ys < 31), E_[q][0]); c.px(x - 1, y - 2, E_[q][2]); c.px(x - 2, y - 1, E_[q][2])
    for x in (13, 20, 27):
        c.r(x, 19, x, 30, IRN[2])
    c.r(5, 18, 35, 19, OUT); c.r(6, 18, 34, 18, IRN[4]); c.r(8, 25, 32, 25, IRN[2])
    c.r(35, 19, 43, 31, OUT); c.r(36, 20, 42, 30, SGE[2]); c.r(36, 20, 36, 30, SGE[4]); c.r(42, 20, 42, 30, SGE[1]); c.r(36, 20, 42, 21, SGE[4]); c.r(38, 20, 40, 20, OUT); c.r(36, 24, 42, 27, CRM[2]); disc(c, 39, 25.5, 1, 1, BRS[2], None)                       # the tin, a slot in its lid
    return c


def roots():
    """a rack for what's planted by hand: seed potatoes with their eyes out, onion sets, garlic, daffodils for the churchyard. Canvas 86 x 58, foot (43, 50)"""
    w, h, F = 86, 58, 50
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (6, 74):
        c.r(x, 22, x + 5, F, OUT); c.r(x + 1, 23, x + 4, F - 1, CHS[2]); c.r(x + 1, 23, x + 1, F - 1, CHS[4])
    k = poly(w, h, [(9, 8), (76, 8), (81, 32), (4, 32)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#2c1c14')
    c.r(4, 31, 81, 43, OUT); c.r(5, 32, 80, 42, CHS[3]); c.r(5, 32, 80, 32, CHS[5]); c.r(5, 42, 80, 42, CHS[1]); c.r(12, 36, 26, 36, CHS[2]); c.r(38, 39, 50, 39, CHS[2]); c.r(60, 35, 72, 35, CHS[2])
    B = [(10, 26), (27, 43), (44, 60), (61, 76)]
    for i, (a, b) in enumerate(B):
        k = poly(w, h, [(a + (1 - i) * 1 + 1, 10), (b + (2 - i), 10), (b + (1 if i > 1 else 0) + 1, 31), (a - (2 - i), 31)]); j = k & (ys > 9)
        c.on(j, ('#6a4a30', '#8a5426', '#8a8068', '#5c3c20')[i])
        rng = np.random.default_rng(20 + i)
        P = [(a + 3 + (r % 2) * 3 + q * 6 + rng.uniform(-1, 1), 13 + r * 5.4 + rng.uniform(-.8, .8)) for r in range(4) for q in range(3)]
        for n, (x, y) in enumerate(P):
            x = min(x, b - 1)
            if i == 0:
                c.on(ell(w, h, x, y, 4.2, 3.4) & j, OUT); c.on(ell(w, h, x, y, 3.2, 2.4) & j, '#b08a5c'); c.on(ell(w, h, x - .8, y - .8, 1.8, 1) & j, '#dcbc8a'); c.px(int(x) + 1, int(y), '#6a4a30'); n % 3 == 0 and (c.px(int(x), int(y) - 3, '#d8c8dc'), c.px(int(x) + 1, int(y) - 4, '#a878a8'))
            elif i == 1:
                c.on(ell(w, h, x, y, 3.4, 3) & j, OUT); c.on(ell(w, h, x, y, 2.4, 2.1) & j, '#c8782e'); c.px(int(x) - 1, int(y) - 1, '#f4b868'); c.px(int(x), int(y) - 3, '#e8c890')
            elif i == 2:
                c.on(ell(w, h, x, y, 3.4, 3) & j, OUT); c.on(ell(w, h, x, y, 2.4, 2.1) & j, '#e4dcd0'); c.px(int(x) - 1, int(y) - 1, '#ffffff'); c.px(int(x) + 1, int(y), '#a890a4'); c.px(int(x), int(y) - 3, '#c8b8a0')
            else:
                c.on(ell(w, h, x, y, 3.6, 3.2) & j, OUT); c.on(ell(w, h, x, y, 2.6, 2.2) & j, '#8a5a30'); c.px(int(x) - 1, int(y) - 1, '#c08a50'); c.r(int(x), int(y) - 4, int(x), int(y) - 3, '#8fae5a')
    for q in range(3):                                                                                        # boards between the bays
        for y in range(9, 32):
            x = int(round((26.5, 43.5, 60.5)[q] + (q - 1) * (y - 9) * .07)); c.r(x - 1, y, x + 1, y, OUT); c.px(x, y, CHS[4])
    c.r(8, 7, 77, 9, OUT); c.r(9, 7, 76, 8, CHS[4]); c.r(9, 7, 76, 7, CHS[5])
    for i, (x, q) in enumerate(((17, '#b08a5c'), (34, '#c8782e'), (51, '#e4dcd0'), (69, '#f0c83c'))):                     # a slate for each, chalked with what comes up
        c.r(x - 6, 33, x + 5, 41, OUT); c.r(x - 5, 34, x + 4, 40, '#3a4148'); c.r(x - 5, 34, x + 4, 34, '#5c666e'); c.grid(x - 4, 34, ('........\n..ppp...\n.ppdppp.\n.pppppp.\n..pdpp..\n........', '...g....\n...o....\n..ooo...\n.olooo..\n.olooo..\n..ooo...', '...w....\n...w....\n..www...\n.wvwvw..\n.wvwvw..\n..www...', '..y.y...\n.yyoyy..\n..ooo...\n.yyoyy..\n..ygy...\n...g....')[i], {'p': '#c89c68', 'd': '#7a5434', 'g': '#8fbe6a', 'o': '#e08a34', 'l': '#ffd090', 'w': '#f4eee4', 'v': '#b49cb4', 'y': '#ffe06a'})
    c.r(12, 45, 73, 47, OUT); c.r(13, 46, 72, 46, CHS[3])
    return c


def pails():
    """zinc: four pails nested, one stood by itself with a dipper in it, and a red tub of bran. Canvas 72 x 66, foot (36, 59)"""
    w, h, F = 72, 66, 59
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for n in range(4):                                                                                       # the stack, each a little askew; the one below shows its rim
        y, d = F - 4 - n * 9, (0, 1, -1, 1)[n]; o = (0, 0, 1, -1)[n]
        k = poly(w, h, [(6 + d, y - 15), (32 + d, y - 15), (28 + d, y + 4), (10 + d, y + 4)]) & (ys <= F)
        if n:
            k &= ys < (y + 9 - 15) + np.sqrt(np.clip(1 - ((xs - 19 - o) / 13.) ** 2, 0, 1)) * 2.6 - .8
        c.on(k, OUT); j = k & ~edge(k); c.on(j, ZNC[2]); c.on(j & (xs < 14 + d), ZNC[4]); c.on(j & (xs > 25 + d), ZNC[1]); c.on(j & (xs == 17 + d), ZNC[3])
        c.on(ell(w, h, 19 + d, y - 15, 14, 3.6), OUT); c.on(ell(w, h, 19 + d, y - 15, 13, 2.6), ZNC[5]); c.on(ell(w, h, 19 + d, y - 14.6, 11.4, 1.7), ZNC[0])
        for s in (-1, 1):                                                                                    # ears for the handle
            e = 19 + d + s * 14; c.r(e - 2, y - 18, e + 2, y - 12, OUT); c.r(e - 1, y - 17, e + 1, y - 13, ZNC[4]); c.r(e, y - 16, e, y - 15, OUT)
    m = (np.abs(np.hypot((xs - 20) / 12., (ys - 15) / 10.) - 1) < .075) & (ys < 15) & (ys > 4); c.on(m, IRN[1]); c.r(17, 4, 23, 7, OUT); c.r(18, 5, 22, 6, PIN[3])                                 # the top one's handle, up
    # a red tub of bran, a wooden scoop in it
    k = poly(w, h, [(37, 43), (69, 43), (65, F), (41, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (xs < 44), RED[3]); c.on(j & (xs > 61), RED[1]); c.r(42, 47, 42, 55, RED[4]); c.r(41, 52, 65, 52, RED[1])
    c.on(ell(w, h, 53, 43, 16.6, 4.4), OUT); c.on(ell(w, h, 53, 43, 15.6, 3.4), RED[4]); c.on(ell(w, h, 53, 43.2, 14, 2.6), LTH[2]); c.on(ell(w, h, 52, 41.4, 11.4, 3.4), LTH[4]); c.on(ell(w, h, 49, 40.4, 6.4, 1.8), LTH[5])
    for (x, y) in ((44, 43), (50, 44), (57, 43), (61, 42), (54, 41), (46, 41)):
        c.r(x, y, x + 1, y, LTH[3])
    c.r(52, 37, 59, 42, OUT); c.r(53, 38, 58, 41, PIN[4]); c.r(53, 38, 58, 38, PIN[5]); c.r(59, 38, 68, 41, OUT); c.r(59, 39, 67, 40, PIN[3]); c.r(59, 39, 67, 39, PIN[5]); c.r(66, 37, 69, 42, OUT); c.r(67, 38, 68, 41, PIN[4])
    return c


def truck():
    """the sack truck, tipped back on its iron feet, three sacks of layers' mash on its lip. Canvas 66 x 86, foot (33, 78)"""
    w, h, F = 66, 86, 78
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for s in (0, 1):                                                                                         # its two ash shafts, curved over at the top
        x = 13 + s * 34
        c.r(x, 8, x + 5, F - 8, OUT); c.r(x + 1, 9, x + 4, F - 9, RED[2]); c.r(x + 1, 9, x + 1, F - 9, RED[4]); c.r(x + 4, 9, x + 4, F - 9, RED[0])
        c.on(poly(w, h, [(x - (3 if s == 0 else -1), 3), (x + (4 if s == 0 else 8), 3), (x + 5, 10), (x, 10)]), OUT); c.on(poly(w, h, [(x - (1 if s == 0 else -3), 4), (x + (3 if s == 0 else 6), 4), (x + 4, 9), (x + 1, 9)]), PIN[4]); c.r(x + 1 + s, 5, x + 2 + s, 8, PIN[5])
    for y in (16, 27):
        c.r(18, y, 47, y + 4, OUT); c.r(18, y + 1, 47, y + 3, RED[2]); c.r(18, y + 1, 47, y + 1, RED[4]); c.r(26, y + 2, 31, y + 2, PIN[3])
    c.r(8, F - 5, 57, F, OUT); c.r(9, F - 4, 56, F - 1, IRN[3]); c.r(9, F - 4, 56, F - 4, IRN[5]); c.r(9, F - 1, 56, F - 1, IRN[1])
    for n, (y, d) in enumerate(((F - 5, 0), (F - 18, 2), (F - 31, -1))):                                        # flat sacks, sewn ends, a hen printed on each
        k = (np.abs((xs - 32.5 - d) / 25.4) ** 5 + np.abs((ys - y + 6.5) / 7.4) ** 3.4) < 1                              # full, soft at the corners
        c.on(k, OUT); j = k & ~edge(k); c.on(j, CRM[2]); c.on(j & (ys < y - 9), CRM[3]); c.on(j & (ys > y - 3), CRM[1]); c.on(j & (xs > 52 + d), CRM[1]); c.r(11 + d, y - 12, 11 + d, y - 1, CRM[0]); c.r(54 + d, y - 11, 54 + d, y - 1, CRM[0])
        for q in range(y - 11, y - 1, 3):
            c.px(12 + d, q, RED[2]); c.px(53 + d, q, RED[2])
        if n == 1:                                                                                           # this one lies the other way up: only its lines show, and the mill's stripe
            c.r(14 + d, y - 9, 51 + d, y - 8, SGE[2]); c.r(18 + d, y - 5, 30 + d, y - 5, RED[2]); c.r(34 + d, y - 5, 45 + d, y - 5, RED[2])
        else:
            henprint(c, (17 if n == 0 else 32) + d, y - 12, RED[2]); u = (37 if n == 0 else 14) + d; c.r(u, y - 9, u + 12, y - 9, SGE[2]); c.r(u, y - 6, u + 9, y - 6, SGE[2]); n == 0 and c.r(u, y - 3, u + 6, y - 3, SGE[2])
    for x in (7, 58):                                                                                        # the wheels stand out on either side
        c.on(ell(w, h, x, F - 7, 6.6, 7.6), OUT); c.on(ell(w, h, x, F - 7, 5.4, 6.4), IRN[2]); c.on(ell(w, h, x - 1, F - 8, 3.6, 4.4), IRN[3]); c.on(ell(w, h, x, F - 7, 2.6, 3), RED[2]); c.px(x - 1, F - 8, RED[4]); c.px(x, F - 7, OUT)
    if True:                                                                                                  # the top one's top
        k = poly(w, h, [(11, 28), (53, 28), (56, 35), (7, 35)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CRM[3]); c.r(20, 31, 34, 31, CRM[2]); c.r(38, 33, 47, 33, CRM[2])
    return c


def pallet():
    """horse nuts and sheep nuts, laid like bricks on a pallet; the end one has split and the sparrows know it. Canvas 104 x 72, foot (52, 63)"""
    w, h, F = 104, 72, 63
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(5, F - 8, 98, F, OUT); c.r(6, F - 7, 97, F - 5, PIN[2]); c.r(6, F - 7, 97, F - 7, PIN[4]); c.r(6, F - 4, 97, F - 1, '#1c120e')
    for x in (6, 46, 86):
        c.r(x, F - 5, x + 11, F, OUT); c.r(x + 1, F - 4, x + 10, F - 1, PIN[2]); c.r(x + 1, F - 4, x + 1, F - 1, PIN[4])
    G_ = ['#6a5236', '#9a7a50', '#c0a070', '#dcc298', '#f0e0ba']; B_ = ['#4a5a68', '#74889a', '#a0b2bc', '#c8d4d6', '#eaf0ec']
    def sack(x, y, n, P, kind, sd):
        ht = 13
        e = np.hypot(np.clip(np.abs(xs - x - n / 2) - n / 2 + 4, 0, 9), np.clip(np.abs(ys - y + ht / 2) - ht / 2 + 4, 0, 9)) <= 4.3
        c.on(e, OUT); j = e & ~edge(e); c.on(j, P[2]); c.on(j & (ys < y - ht + 5), P[3]); c.on(j & (ys < y - ht + 3), P[4]); c.on(j & (ys > y - 3), P[1]); c.on(j & (xs > x + n - 4), P[1])
        for q in range(3):
            u = x + 6 + (q * 13 + sd * 5) % (n - 14); c.r(u, y - 9 + q * 3, u + 5, y - 9 + q * 3, P[1], j)
        m = x + n // 2
        if kind == 'h':                                                                                       # a horse's head
            c.on(poly(w, h, [(m - 1, y - 11), (m + 3, y - 9), (m + 7, y - 5), (m + 5, y - 3), (m + 1, y - 5), (m + 1, y - 2), (m - 4, y - 2), (m - 3, y - 8)]) & j, RED[1]); c.px(m + 2, y - 8, P[4])
        elif kind == 's':                                                                                     # a sheep's head, woolly on top
            c.grid(m - 4, y - 11, "...www...\n..wwwww..\nd.wwwww.d\nddwdddwdd\n..dedde..\n..ddddd..\n...ddd...\n...dpd...", {'w': '#fffdf4', 'd': '#3a3c4a', 'e': '#f4f0e0', 'p': '#c88c84'})
    for (x, n, q, kd) in ((5, 45, G_, 'h'), (52, 46, B_, 's')):
        sack(x, F - 8, n, q, kd, x)
    for (x, n, q, kd) in ((4, 29, B_, ''), (34, 45, G_, 'h'), (80, 20, G_, '')):
        sack(x, F - 20, n, q, kd, x + 3)
    for (x, n, q, kd) in ((9, 46, G_, 'h'), (57, 38, B_, 's')):
        sack(x, F - 32, n, q, kd, x + 5)
    for (a, b, P) in ((9, 55, G_), (57, 95, B_)):                                                                # the tops of the last two
        k = poly(w, h, [(a + 4, F - 54), (b - 4, F - 54), (b, F - 44), (a, F - 44)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, P[4]); c.on(j & (ys > F - 47), P[3]); c.r(a + 9, F - 50, a + 20, F - 50, P[3]); c.r(b - 17, F - 48, b - 8, F - 48, P[3])
        c.r(a + 2, F - 43, a + 2, F - 34, P[1]); c.r(b - 3, F - 43, b - 3, F - 34, P[1])
    # the split: nuts out of it, down the pallet and on the floor
    c.on(poly(w, h, [(84, F - 31), (89, F - 29), (92, F - 31), (97, F - 28), (98, F - 21), (86, F - 21)]), LTH[1]); rng = np.random.default_rng(4)
    c.r(87, F - 29, 95, F - 23, '#2a1a10')
    for n in range(64):                                                                                      # each nut by itself: thick at the tear, thinner down the sacks, a heap where they land
        v = n / 64.; y = F - 28 + int(v * 22); x = int(91 + v * 3 + rng.normal(0, 2 + v * 1.6)); c.r(x, y, x + 1, y, LTH[4 if n % 3 else 5]); c.px(x + 1, y + 1, LTH[1])
    m = ell(w, h, 95, F + 2, 8.4, 3.4) & (ys < F + 4); c.on(m, OUT); m = m & ~edge(m); c.on(m, LTH[3])
    for n in range(16):
        x, y = int(89 + rng.random() * 11), int(F + rng.random() * 3); c.r(x, y, x + 1, y, LTH[4 if n % 3 else 5]); c.px(x, y + 1, LTH[2])
    for (x, y) in ((82, F + 3), (85, F + 5), (101, F + 5), (88, F + 6)):
        c.r(x, y, x + 1, y, LTH[4]); c.px(x + 1, y + 1, LTH[1])
    # his cap, left on top
    c.on(ell(w, h, 74, F - 53, 9, 5.4) & (ys < F - 50), OUT); c.on(ell(w, h, 74, F - 53, 8, 4.4) & (ys < F - 51), SGE[2]); c.on(ell(w, h, 71.6, F - 55, 4, 2), SGE[4]); c.on(ell(w, h, 82, F - 50, 6.4, 2.4), OUT); c.on(ell(w, h, 82, F - 50, 5.4, 1.4), SGE[1]); c.r(66, F - 50, 78, F - 50, OUT)
    return c


def tools():
    """forks, a shovel and a yard broom for sale, stood in an old churn, a paper tag on each. Canvas 50 x 104, foot (25, 97)"""
    w, h, F = 50, 104, 97
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.on(ell(w, h, 25, 60, 18.4, 4.6), OUT); c.on(ell(w, h, 25, 60, 17.2, 3.4), CHS[4]); c.on(ell(w, h, 25, 60.4, 15, 2.4), '#1e120e')
    for (x, y) in ((11, 24), (24, 26), (37, 20)):
        c.r(x - 1, y, x + 3, 62, OUT); c.r(x, y, x + 2, 62, PIN[3]); c.r(x, y, x, 62, PIN[5]); c.r(x + 2, y, x + 2, 62, PIN[2])
    # the fork: a socket, four curved tines
    c.r(9, 21, 15, 25, OUT); c.r(10, 22, 14, 24, IRN[3]); c.r(5, 16, 19, 21, OUT); c.r(6, 17, 18, 19, IRN[4]); c.r(6, 17, 18, 17, IRN[5])
    for x in (5, 9, 13, 17):
        c.r(x, 5, x + 2, 17, OUT); c.r(x + 1, 4, x + 1, 4, OUT); c.r(x + 1, 6, x + 1, 18, IRN[5] if x < 13 else IRN[4])
    # the shovel, blade up, earth still on it
    k = (ell(w, h, 25, 14, 6.6, 8.6) & (ys < 14)) | rect(w, h, 19, 13, 31, 25) & ~rect(w, h, 19, 24, 20, 25) & ~rect(w, h, 30, 24, 31, 25); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[3]); c.on(j & (xs < 23), IRN[5]); c.on(j & (xs > 28), IRN[2]); c.on(j & (ys < 11 + (xs % 5) * .5), '#5a4030'); c.r(25, 15, 25, 23, IRN[2]); c.r(23, 24, 27, 29, OUT); c.r(24, 25, 26, 28, IRN[4])
    # the broom, bristles up
    k = poly(w, h, [(32, 20), (45, 20), (47, 7), (31, 5)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, HAY[2]); c.on(j & ((xs * 2 + ys // 3) % 5 == 0), HAY[1]); c.on(j & ((xs * 2 + ys // 3) % 5 == 2), HAY[4]); c.r(31, 17, 45, 21, OUT); c.r(32, 18, 44, 20, RED[2]); c.r(32, 18, 44, 18, RED[4])
    for (x, y) in ((13, 40), (26, 46), (32, 36)):                                                              # tags
        c.r(x, y, x + 6, y + 8, OUT); c.r(x + 1, y + 1, x + 5, y + 7, CRM[3]); c.r(x + 2, y + 3, x + 4, y + 3, RED[2]); c.r(x + 2, y + 5, x + 3, y + 5, IRN[3]); c.px(x + 3, y + 1, OUT)
    # the churn: staved, its hoops blue
    k = poly(w, h, [(6, 60), (44, 60), (39, F), (11, F)]) & ~(ell(w, h, 25, 60, 17.6, 3.6) & (ys < 64)); c.on(k, OUT); j = k & ~edge(k); c.on(j, CHS[3]); c.on(j & (xs < 14), CHS[5]); c.on(j & (xs > 36), CHS[1])
    for x in (13, 20, 27, 34):
        for y in range(65, F):
            u = x - int(round((x - 25) * (y - 60) * .006)); j[y, u] and c.px(u, y, CHS[1]); j[y, u + 1] and c.px(u + 1, y, CHS[4])
    for y in (69, 86):
        m = k & (ys >= y) & (ys < y + 5); c.on(m, OUT); m = k & ~edge(k) & (ys > y) & (ys < y + 4); c.on(m, '#5a7284'); c.on(m & (ys == y + 1), '#96aeb8'); c.on(m & (xs > 36), '#34465a')
    c.on(edge(ell(w, h, 25, 60, 18.4, 4.6)) & (ys > 60), OUT); m = ell(w, h, 25, 60, 17.2, 3.4) & ~ell(w, h, 25, 59.6, 15.6, 2.6) & (ys > 60); c.on(m, CHS[5])
    return c


def ladder():
    """up to the loft: two poles and nine rungs, each rung worn in the middle, wisps of hay caught on it. Canvas 42 x 124, foot (20, 117)"""
    w, h, F = 42, 124, 117
    c = Cv(w, h)
    for n in range(9):
        y = 12 + n * 12
        c.r(8, y, 31, y + 4, OUT); c.r(9, y + 1, 30, y + 3, PIN[3]); c.r(9, y + 1, 30, y + 1, PIN[4]); c.r(9, y + 3, 30, y + 3, PIN[1]); c.r(15 + n % 2, y + 1, 24 - n % 3, y + 1, PIN[5]); c.r(16, y + 2, 23, y + 2, PIN[4])
    for (x, q) in ((5, 0), (30, 1)):
        c.r(x, 2, x + 5, F, OUT); c.r(x + 1, 3, x + 4, F - 1, PIN[3 - q]); c.r(x + 1, 3, x + 1, F - 1, PIN[5 - q]); c.r(x + 4, 3, x + 4, F - 1, PIN[1])
        for y in (22, 51, 77, 98):
            c.r(x + 2, y, x + 2, y + 6, PIN[2 - q])
        for n in range(9):
            c.px(x + 2, 14 + n * 12, IRN[1])
    for (x, y, s, n) in ((11, 36, 1, 5), (24, 60, -1, 3), (26, 24, 1, 4), (13, 84, 1, 7)):                       # wisps, no two alike
        for i in range(n):
            c.px(x + i * s, y + (i * i) // (3 + n), HAY[4]); i < n - 2 and c.px(x + (i * s) // 2, y + 1 + i, HAY[3])
    for x in (4, 29):                                                                                        # iron shoes
        c.r(x, F - 6, x + 7, F, OUT); c.r(x + 1, F - 5, x + 6, F - 1, IRN[3]); c.r(x + 1, F - 5, x + 6, F - 5, IRN[5])
    a = c.a.copy(); c.a[:] = 0                                                                                # it leans to the right, a hand in its whole height
    for y in range(h):
        s = int(round((F - y) * .026)); c.a[y, s:] = a[y, :w - s]
    return c


def blanket(front=0):
    """Tuck's place by the door: a big low basket, let down in front so that he can step in, one of Ezra's horse blankets in it with the hollow he has made, a corner of it out over the rim.
    Two pictures, so that he lies IN it: the whole basket, and its front again, which stands before him. Canvas 82 x 62, foot (40, 34) the whole, (40, 50) the front"""
    w, h, X = 82, 62, 40.5
    c = Cv(w, h)
    ys, xs = grid(w, h)
    B_ = ['#1f3644', '#2f5164', '#45708a', '#6c9ab0', '#a9cad0']; R_ = '#c0a260'; I = ['#3a2212', '#6a4424', '#966634', '#c08c4c', '#e0b472', '#f4d79c']
    e = lambda yc, rx, ry: ell(w, h, X, yc, rx, ry)
    rim, hole = e(27, 36, 17), e(27.4, 31.4, 13.6)
    U = np.full((h, w), 9.)                                                                                  # the wall outside: rings from its foot up to the rim, each a little wider
    for i in range(40, -1, -1):
        u = i / 40.; U[e(27 + 14 * u, 36 - 4.5 * u, 17 - 3.2 * u)] = u
    wall = (U < 9) & ~rim
    c.on(wall | rim, OUT); j = wall & ~edge(wall | rim)
    row = np.clip((U * 4).astype(int), 0, 3); q = (xs + row % 2 * 4) % 8
    c.on(j, I[2]); c.on(j & (q < 5), I[3]); c.on(j & (q > 0) & (q < 4) & (U * 4 - row < .5), I[4]); c.on(j & (q == 7), I[1]); c.on(j & (U * 4 - row > .74), I[1])          # woven in and out
    c.on(j & (xs > 64) & (q < 5), I[2]); c.on(j & (xs < 20) & (q > 0) & (q < 4), I[4])
    # its inside: the far wall in the shade of its rim
    c.on(hole, OUT); j = hole & ~edge(hole); q = (xs + (ys // 3) % 2 * 4) % 8; c.on(j, I[1]); c.on(j & (q < 4), I[2]); c.on(j & (ys % 3 == 2), I[0]); c.on(j & (ys < 17), I[0])
    # the rim, plaited
    r = rim & ~edge(rim) & ~hole; t_ = np.arctan2((ys - 27) * 2.1, xs - X); s = np.sin(t_ * 34 + np.hypot((xs - X) / 34., (ys - 27) / 15.4) * 9); c.on(r, I[3]); c.on(r & (s > .1), I[4]); c.on(r & (s > .1) & (ys < 27) & (xs < 56), I[5]); c.on(r & (s < -.72), I[1])
    # the blanket: up the sides a little, down in the middle. No red in it: the one red thing in this basket is his collar
    top = 19.5 + 1.3 * np.sin(xs * .3 + .6) + .6 * np.sin(xs * .71) + 5 * (np.abs(xs - X) / 31.) ** 3
    k = hole & ~edge(hole) & (ys > top); c.on(k, OUT); j = k & (ys > top + 1)
    def plaid(j, u, v, lit=0):
        a, b = u.astype(int) % 13, v.astype(int) % 10; c.on(j, B_[2]); c.on(j & ((a < 4) | (b < 3)), B_[1]); c.on(j & (a < 4) & (b < 3), B_[0]); c.on(j & ((a == 8) | (b == 6)), B_[3]); c.on(j & (a == 8) & (b == 6), B_[4]); c.on(j & (a == 1) & (b > 2), R_)
    g = np.clip(1 - ((xs - X) / 24.) ** 2 - ((ys - 32) / 8.5) ** 2, 0, 1)
    plaid(j, 400 + (xs - X) * (1.12 - .1 * g), 200 + (ys - 16) * 1.35 + 5 * g)
    d = np.hypot((xs - X) / 23., (ys - 32.5) / 7.6)
    for m, q in ((j & (d < 1) & (ys < 31), B_[0]), (j & (d < .8) & (ys < 31), None)):
        pass
    dark = j & (d < 1) & (np.hypot((xs - X - 1.5) / 23., (ys - 36) / 7.6) > 1); c.on(dark, B_[0]); c.on(j & (d >= 1) & (d < 1.14) & (ys > 33), B_[3]); c.on(j & (ys <= top + 2), B_[3])
    # the corner over the rim
    P = [(48, 40), (66, 36), (68, 43), (62, 52), (54, 48)]
    k = poly(w, h, P); sh = np.roll(np.roll(k, 1, 0), 1, 1) & wall & ~k; c.on(sh, I[0]); c.on(k, OUT); j2 = k & ~edge(k); plaid(j2, 400 + (xs - 40) + (ys - 40) * .3, 200 + (ys - 38) + (xs - 58) * .2); c.on(j2 & (ys < 40), B_[3])
    for (x, y) in ((55, 49), (58, 50), (61, 52), (64, 49), (66, 46)):
        c.r(x, y, x, y + 1, B_[2]); c.px(x, y + 2, B_[1])
    if front:                                                                                                # what stands before him: wall, near rim, corner
        keep = (wall | (rim & ~hole) | k | sh) & (ys > 34); keep[48:, 53:69] |= c.a[48:, 53:69, 3] > 0; c.a[~keep] = 0
    return c


def bowl():
    """his bowl, filled to the brim every morning by Ezra. (the tin one that goes with him from the farm is another.) Canvas 28 x 20, foot (14, 15)"""
    w, h, F = 28, 20, 15
    c = Cv(w, h)
    ys, xs = grid(w, h)
    k = poly(w, h, [(5, 7), (22, 7), (25, F), (2, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, ZNC[2]); c.on(j & (xs < 9), ZNC[4]); c.on(j & (xs > 20), ZNC[1]); c.r(4, F - 1, 23, F - 1, ZNC[1])
    c.on(ell(w, h, 13.5, 7, 9.6, 3.4), OUT); c.on(ell(w, h, 13.5, 7, 8.6, 2.4), ZNC[4]); c.on(ell(w, h, 13.5, 5.6, 7.4, 3), OUT); m = ell(w, h, 13.5, 5.6, 6.4, 2.2); c.on(m, '#7a4a28'); [c.r(x, y, x + 1, y, q) for (x, y, q) in ((8, 5, '#b07a44'), (11, 4, '#dca868'), (15, 4, '#b07a44'), (18, 5, '#b07a44'), (13, 6, '#c08a50'), (10, 7, '#a06c38'), (16, 7, '#a06c38'))]
    return c


def sack():
    """one of the two that are paid for: tied at the neck like those on his cart, HOLLOW on a card. Canvas 44 x 52, foot (22, 46)"""
    w, h, F = 44, 52, 46
    c = Cv(w, h)
    ys, xs = grid(w, h)
    ht, hw = 40, 17
    uu = (F - ys) / ht
    prof = np.interp(uu, [0, .05, .22, .5, .68, .76, .80, .88, 1.0], [.86, .98, 1.0, .92, .64, .32, .25, .42, .36])
    q = (xs - 21.5) / (hw * prof); k = (np.abs(q) <= 1) & (uu >= 0) & (uu <= 1) & ~((uu > .95) & (np.sin(xs * 1.5) < -.2)); c.on(k, OUT); j = k & ~edge(k); f = q * .9 - (uu - .45) * .55
    c.on(j, SCK[3]); c.on(j & (f < -.42), SCK[4]); c.on(j & (f < -.75), SCK[5]); c.on(j & (f > .38), SCK[2]); c.on(j & (f > .7), SCK[1])
    for (x0, y0, x1, y1) in ((20, 17, 15, 26), (22, 17, 23, 25), (24, 17, 30, 27), (18, 17, 11, 25)):                 # folds, falling away from the tie
        n = y1 - y0
        for i in range(n + 1):
            x = int(round(x0 + (x1 - x0) * i / n)); c.px(x, y0 + i, SCK[1] if i < n * .6 else SCK[2]); c.px(x + 1, y0 + i, SCK[4])
    for x in (19, 22, 25):
        c.r(x, 7, x, 12, SCK[2])
    c.r(16, 13, 27, 16, OUT); c.r(17, 14, 26, 15, '#a85c40'); c.r(17, 14, 22, 14, '#d8906c'); c.r(26, 15, 29, 17, OUT); c.r(27, 16, 28, 21, '#a85c40'); c.r(29, 16, 29, 20, OUT); c.r(26, 18, 26, 21, OUT)
    dy = np.round(2.6 * np.sqrt(np.clip(1 - ((xs - 21.5) / 17.) ** 2, 0, 1))).astype(int); m = k & (ys >= 25 + dy) & (ys <= 36 + dy); c.on(m, OUT); m &= (ys > 25 + dy) & (ys < 36 + dy) & ~edge(k); c.on(m, CRM[3]); c.on(m & (xs > 31), CRM[2]); c.on(m & (ys == 35 + dy), CRM[1]); x = 8      # the band goes round it
    for ch in 'HOLLOW':                                                                                      # the band's own letters
        g = {'H': 'b..b\nb..b\nbbbb\nb..b\nb..b\nb..b', 'O': '.bb.\nb..b\nb..b\nb..b\nb..b\n.bb.', 'L': 'b..\nb..\nb..\nb..\nb..\nbbb', 'W': 'b...b\nb...b\nb.b.b\nb.b.b\nbb.bb\nb...b'}[ch]; n = len(g.split('\n')[0])
        c.grid(x, 28 + int(dy[0, min(43, x + n // 2)]), g, {'b': '#6e2422'}); x += n + 1
    return c


# ---------------------------------------------------------------- on the walls
def tack():
    """a rail of what horses wear: a collar, a bridle with its bit, a blue halter, a coil of rope. Canvas 90 x 62"""
    w, h = 90, 62
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(1, 4, 88, 11, OUT); c.r(2, 5, 87, 10, CHS[3]); c.r(2, 5, 87, 5, CHS[5]); c.r(2, 10, 87, 10, CHS[1]); c.r(14, 7, 26, 7, CHS[2]); c.r(48, 8, 60, 8, CHS[2])
    for x in (15, 40, 57, 77):
        c.r(x - 1, 6, x + 2, 13, OUT); c.r(x, 7, x + 1, 12, PIN[4]); c.px(x, 7, PIN[5])
    # the collar: padded, straw at a split, two brass balls on the hames
    t = np.hypot((xs - 15.5) / 12.4, (ys - 34) / 21.); m = (t <= 1); i = np.hypot((xs - 15.5) / 6., (ys - 36) / 14.) <= 1
    k = m & ~i; c.on(k, OUT); j = k & ~edge(k); c.on(j, LTH[1]); c.on(j & (xs < 12), LTH[2]); c.on(j & (np.hypot((xs - 15.5) / 10.4, (ys - 34) / 18.6) < 1.02) & (np.hypot((xs - 15.5) / 10.4, (ys - 34) / 18.6) > .93), LTH[4]); c.on(j & (xs < 8) & (ys < 40) & (ys > 20), LTH[3])
    for (x, y) in ((7, 15), (22, 15)):
        disc(c, x + 1, y, 1.8, 1.8, BRS[2]); c.px(x, y - 1, BRS[3])
    c.r(20, 47, 23, 50, HAY[3]); c.r(21, 46, 22, 46, HAY[4])
    # the bridle
    S_ = lambda P, a, b: [bar(c, p, q, 1, a, b) for p, q in zip(P, P[1:])]
    S_([(41, 12), (35, 20), (34, 33), (37, 44)], LTH[3], LTH[4]); S_([(41, 12), (47, 20), (48, 33), (45, 44)], LTH[2], LTH[3]); c.r(34, 21, 48, 23, OUT); c.r(35, 22, 47, 22, LTH[4]); c.r(34, 34, 48, 36, OUT); c.r(35, 35, 47, 35, LTH[4])
    c.r(36, 44, 46, 46, OUT); c.r(37, 45, 45, 45, IRN[5])
    for x in (36, 46):
        k = np.hypot(xs - x, ys - 46); c.on((k < 4.2) & (k > 1.4), OUT); c.on((k < 3.3) & (k > 2.1), IRN[4]); c.px(x - 1, 43, IRN[5])
    S_([(35, 49), (38, 57), (45, 57), (47, 49)], LTH[2], LTH[3])
    # the halter, blue rope with a red knot, a tag on it
    B_ = ('#3f6f94', '#7aa8c4')
    S_([(58, 12), (53, 19), (54, 31), (60, 36), (64, 29), (63, 18), (58, 12)], *B_); S_([(54, 25), (64, 25)], *B_); c.r(59, 36, 60, 53, OUT); c.r(60, 36, 60, 52, B_[0]); c.r(58, 34, 62, 38, OUT); c.r(59, 35, 61, 37, RED[3]); c.r(56, 39, 63, 46, OUT); c.r(57, 40, 62, 45, CRM[3]); c.r(58, 42, 61, 42, RED[2])
    # rope, coiled and hung by its own tie, the end hanging
    for r, s in ((8.8, 0), (6.4, 1)):
        k = np.hypot((xs - 77.5) / r, (ys - 29) / (r * 1.75)); m = np.abs(k - 1) < 1.5 / r; c.on(m, OUT); m = np.abs(k - 1) < .85 / r; c.on(m, HAY[2]); c.on(m & ((xs + ys + s) % 4 == 0), HAY[1]); c.on(m & (xs < 74) & ((xs + ys + s) % 4 == 2), HAY[4])
    c.r(74, 13, 81, 19, OUT); c.r(75, 14, 80, 18, HAY[3]); c.r(75, 14, 80, 14, HAY[4]); c.r(75, 16, 80, 16, HAY[1]); c.r(75, 18, 80, 18, HAY[1]); bar(c, (79, 42), (82, 55), 2, HAY[2], HAY[4]); c.r(81, 55, 84, 58, OUT); c.r(82, 56, 83, 57, HAY[4])
    return c


def slate():
    """what's in and what it costs, in chalk: an ear, a cob, a hen, strokes for coins. A ledge with the chalk. Canvas 52 x 44"""
    w, h = 52, 44
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(24, 0, 26, 4, OUT); c.r(1, 3, 50, 42, OUT); c.r(2, 4, 49, 41, SGE[3]); c.r(2, 4, 49, 4, SGE[5]); c.r(2, 4, 2, 41, SGE[4]); c.r(49, 5, 49, 41, SGE[1]); c.r(5, 7, 46, 38, OUT); c.r(6, 8, 45, 37, '#333b42'); c.r(6, 8, 45, 8, '#262d33')
    W_ = '#dcdcd0'
    c.grid(8, 9, '..w.w..\n.ww.ww.\n..w.w..\n.ww.ww.\n..www..\n...w...\n..w....\n.w.....', {'w': '#e6d9a8'})                    # oats
    c.grid(8, 18, '...y...\n..yoy..\n..oyo..\n..yoy..\ng.oyo.g\ngg.y.gg\n.ggygg.\n..ggg..', {'y': '#f0cc50', 'o': '#c89030', 'g': '#8cb87c'})                 # a cob in its leaves
    c.grid(7, 27, '.......r..\nt.....rwwo\ntt...www..\nwwwwwwww..\n.wwwwwww..\n..wwwww...\n...o.o....', {'w': '#f4eee0', 'r': '#e0604c', 't': '#cfc8b8', 'o': '#f0a848'})                # a hen
    for (y, n) in ((11, 3), (19, 2), (28, 5)):
        for q in range(n):
            c.r(30 + q * 3, y, 30 + q * 3, y + 5, W_)
        if n == 5:
            for q in range(13):
                c.px(29 + q, y + 5 - q // 3, W_)
    c.r(6, 36, 45, 37, '#262d33'); c.r(3, 38, 48, 43, OUT); c.r(4, 39, 47, 42, SGE[3]); c.r(4, 39, 47, 39, SGE[5]); c.r(33, 36, 40, 39, OUT); c.r(34, 37, 39, 38, '#f4f0e0'); c.r(34, 38, 39, 38, '#c8c4b4')        # a ledge, the chalk on it
    return c


def lantern(lit=False):
    """a barn lantern with a guard round its glass, on an iron arm. Nothing else burns in here, and never the hay. Canvas 28 x 46"""
    w, h = 28, 46
    c = Cv(w, h)
    c.r(1, 3, 4, 20, OUT); c.r(2, 4, 3, 19, IRN[3]); c.r(2, 4, 2, 19, IRN[4]); c.r(3, 6, 17, 9, OUT); c.r(4, 7, 16, 8, IRN[3]); c.r(4, 7, 16, 7, IRN[4]); bar(c, (4, 17), (11, 9), 1, IRN[3]); c.r(14, 9, 16, 15, OUT); c.px(15, 10, IRN[4]); c.px(15, 12, IRN[4])
    c.r(11, 14, 20, 17, OUT); c.r(12, 15, 19, 16, RED[3]); c.r(12, 15, 15, 15, RED[4]); c.r(9, 17, 22, 21, OUT); c.r(10, 18, 21, 20, RED[2]); c.r(10, 18, 14, 18, RED[4])
    k = ell(w, h, 15.5, 28, 7, 8.4) & rect(w, h, 0, 21, 27, 35); c.on(k, OUT); j = ell(w, h, 15.5, 28, 5.8, 7.6) & rect(w, h, 0, 22, 27, 34); c.on(j, '#ffcf6e' if lit else '#a8bcb8'); c.r(12, 23, 13, 31, '#fff0b8' if lit else '#e8f4ee')
    c.r(15, 28, 16, 33, '#fffbe0' if lit else '#5a4a34'); lit and c.r(15, 26, 15, 27, '#ff9a3c')
    c.r(9, 27, 22, 27, IRN[1]); c.r(15, 21, 15, 24, IRN[1]); c.r(8, 24, 8, 34, IRN[1]); c.r(23, 24, 23, 34, IRN[1])
    c.r(9, 34, 22, 41, OUT); c.r(10, 35, 21, 40, RED[2]); c.r(10, 35, 12, 40, RED[4]); c.r(20, 35, 21, 40, RED[0]); c.r(17, 36, 19, 38, OUT); c.px(18, 37, BRS[3])
    return c


def stood(c, x0, y0, lit):
    """the same lantern off its arm, set down somewhere: its handle fallen to one side"""
    a = lantern(lit).a[14:42, 8:24]; m = a[..., 3] > 0
    c.r(x0 + 2, y0 + 1, x0 + 3, y0 + 4, IRN[3]); c.a[y0:y0 + 28, x0:x0 + 16][m] = a[m]
    for q in range(12):
        c.px(x0 + 2 + q, y0 - int(round(4 * np.sin(q / 11. * np.pi))), OUT if q % 11 else IRN[3])


def lamp(lit=False):
    """the other one, on the floor by the blanket, so that nobody has to lie there in the dark. Canvas 24 x 42, foot (12, 38)"""
    c = Cv(24, 42); stood(c, 4, 11, lit); return c


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h)
    K.planks(c, fl, FLR, seed=47, hs=(14, 13, 15, 12, 14), long=(90, 180))
    K.wear(c, fl, [[(7.5, 9), (7.8, 6.6), (10.6, 5.5), (11.6, 5.2)], [(7.8, 6.4), (6.6, 3.2), (5, 2.2)]], '#c4aa84', .16, 12)
    not night and K.sun(c, fl, WIN, .2, .75)
    f = Cv(c.w, c.h)                                                                                        # chaff, where it's carried
    for (x, z, rx, rz, n, s) in ((1.7, 1.9, 2.1, 1.2, 230, 1), (4.3, 5.0, 1.5, .5, 60, 2), (10.4, 8.1, 1.8, .6, 120, 3), (2.6, 3.2, 1.4, .8, 70, 4), (6.6, 6.4, 1.5, .7, 26, 5), (8.8, 4.7, .9, .4, 20, 6)):
        straws(f, ell(c.w, c.h, 12 + x * 32, 100 + z * 32, rx * 32, rz * 32) & fl, n, s, (1, 1, 2, 2, 3))
    m = f.a[..., 3] > 0; m = m & fl; c.a[m] = f.a[m]
    # the wall: boards from the saw, limewashed over the girt and the barn's green under it, no two one width
    rng = np.random.default_rng(12)
    W_ = ['#6f6453', '#9a8d74', '#bdae90', '#d2c4a5', '#e4d9bd']
    x, i = 12, 0
    while x < c.w - 12:
        n = int(rng.integers(9, 16)); e = min(c.w - 13, x + n - 1)
        a, b = W_[(3, 2, 3, 3)[i % 4]], SGE[(2, 2, 3, 2, 1)[i % 5]]
        c.r(x, 8, e, 58, a); c.r(x, 62, e, 99, b); c.r(x, 8, x, 99, OUT if i % 5 == 0 else W_[0]); c.r(x, 62, x, 99, SGE[0]); c.r(x + 1, 8, x + 1, 58, W_[4]); c.r(x + 1, 62, x + 1, 99, SGE[3] if b != SGE[3] else SGE[4])
        for _ in range(2):
            u, v = x + int(rng.integers(3, 8)), int(rng.integers(16, 46)); c.r(u, v, u, v + int(rng.integers(4, 11)), W_[1] if a == W_[2] else W_[2])
        u, v = x + int(rng.integers(3, 8)), int(rng.integers(66, 84)); c.r(u, v, u, v + 7, SGE[1] if b != SGE[1] else SGE[0])
        if i % 4 == 1:                                                                                       # a knot; the green rubbed off to the wood
            c.r(x + 4, 30 + i % 13, x + 6, 32 + i % 13, W_[1]); c.px(x + 5, 31 + i % 13, W_[0]); c.r(x + 3, 86, x + 7, 92, PIN[2]); c.r(x + 3, 86, x + 3, 92, PIN[3])
        x += n; i += 1
    c.r(12, 8, c.w - 13, 12, M(W_[1], W_[0], .5)); c.r(12, 13, c.w - 13, 15, W_[1])
    c.r(12, 56, c.w - 13, 63, OUT); c.r(12, 57, c.w - 13, 62, PIN[2]); c.r(12, 57, c.w - 13, 57, PIN[4]); c.r(12, 61, c.w - 13, 62, PIN[1])                                        # the girt
    for q in range(20, c.w - 20, 71):
        c.r(q, 59, q + 22, 59, PIN[1])
    c.r(12, 95, c.w - 13, 99, OUT); c.r(12, 96, c.w - 13, 98, PIN[1]); c.r(12, 96, c.w - 13, 96, PIN[2])
    # posts, pegged, with braces to the beam
    for (q, s) in ((3.32, 1), (7.12, -1), (9.72, 0), (14.72, 0)):
        x = K.px_(q)
        for d in ((-1, 1) if s == 0 and q < 14 else (s,) if s else ()):
            for t in range(20):
                c.r(x + d * (6 + t) - 1, 8 + 20 - t, x + d * (6 + t) + 1, 8 + 27 - t, OUT)
            for t in range(20):
                c.r(x + d * (6 + t) - 1, 8 + 21 - t, x + d * (6 + t) + 1, 8 + 26 - t, PIN[2]); c.px(x + d * (6 + t), 8 + 21 - t, PIN[4])
        c.r(x - 6, 8, x + 6, 99, OUT); c.r(x - 5, 8, x + 5, 98, PIN[2]); c.r(x - 5, 8, x - 4, 98, PIN[4]); c.r(x + 4, 8, x + 5, 98, PIN[1]); c.r(x - 1, 20, x - 1, 44, PIN[1]); c.r(x + 1, 66, x + 1, 90, PIN[1]); c.r(x - 5, 8, x + 5, 12, PIN[1])
        for y in (32, 60):
            c.r(x - 1, y, x + 1, y + 2, OUT); c.px(x, y + 1, PIN[4])
    # the window: four panes, dust in the corners, a feed sack for a curtain, a jar of nails on the sill
    x = K.px_(WIN[0]); A = ('#141b2c', '#1f2b48', '#30406a') if night else ('#9cb8b4', '#c4dad0', '#eef6e2')
    c.r(x - 20, 16, x + 20, 55, OUT); c.r(x - 19, 17, x + 19, 54, CRM[2]); c.r(x - 19, 17, x + 19, 17, CRM[3]); c.r(x - 19, 17, x - 19, 54, CRM[3]); c.r(x + 18, 18, x + 19, 54, CRM[1]); c.r(x - 16, 20, x + 16, 52, OUT)
    for (a, b) in ((x - 15, 21), (x + 1, 21), (x - 15, 37), (x + 1, 37)):
        c.r(a, b, a + 14, b + 14, A[1]); c.r(a, b + 12, a + 14, b + 14, A[0]); c.r(a, b + 10, a + 2, b + 14, A[0]); c.r(a + 12, b + 9, a + 14, b + 14, A[0])
        for t in range(7):
            c.r(a + 9 - t, b + 1 + t, a + 11 - t, b + 1 + t, A[2])
    c.r(x - 16, 35, x + 16, 36, CRM[1]); c.r(x, 20, x, 52, CRM[1])
    k = poly(c.w, c.h, [(x - 18, 18), (x + 18, 18), (x + 18, 27), (x + 10, 30), (x, 27), (x - 9, 30), (x - 18, 26)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SCK[3]); c.on(j & (ys < 21), SCK[5]); c.on(j & ((xs - x) % 9 == 0), SCK[2]); c.r(x - 5, 22, x + 4, 24, RED[2])
    c.r(x - 23, 54, x + 23, 59, OUT); c.r(x - 22, 55, x + 22, 57, CRM[2]); c.r(x - 22, 55, x + 22, 55, CRM[3]); c.r(x - 22, 58, x + 22, 58, CRM[0])
    c.r(x + 10, 46, x + 17, 55, OUT); c.r(x + 11, 48, x + 16, 54, '#8a9c98'); c.r(x + 11, 50, x + 16, 54, IRN[2]); c.px(x + 12, 51, IRN[5]); c.px(x + 14, 53, IRN[4]); c.r(x + 11, 48, x + 11, 53, '#dce8e0')
    # hay, hanging out of the loft over the ladder
    rng = np.random.default_rng(5)
    for u in range(14, K.px_(3.1)):
        n = int(6 + 5 * np.sin(u * .19) + 3 * np.sin(u * .53) + rng.integers(0, 5) - max(0, (u - 90) * .45))
        if n > 0:
            c.r(u, 7, u, 8 + n, HAY[int(rng.choice([1, 2, 2, 3]))]); c.px(u, 9 + n, HAY[0]); u % 3 == 0 and c.r(u, 8, u, 8 + n // 2, HAY[4])
    c.r(13, 6, K.px_(3.15), 7, OUT)
    # his own door, at the back: red boards, a cream brace, a thumb latch, a horseshoe over it
    x = K.px_(13.4)
    c.r(x - 18, 18, x + 18, 99, OUT); c.r(x - 17, 19, x + 17, 99, CRM[2]); c.r(x - 17, 19, x + 17, 19, CRM[3]); c.r(x - 17, 19, x - 17, 98, CRM[3]); c.r(x + 16, 20, x + 17, 98, CRM[1]); c.r(x - 14, 22, x + 14, 99, OUT); c.r(x - 13, 23, x + 13, 97, RED[2])
    for q in range(x - 13, x + 13, 7):
        c.r(q, 23, q, 97, RED[0]); c.r(q + 1, 23, q + 1, 97, RED[3])
    for t in range(27):
        y = 88 - int(t * 1.9); c.r(x - 13 + t, y - 3, x - 13 + t, y + 4, OUT)
    for t in range(27):
        y = 88 - int(t * 1.9); c.r(x - 13 + t, y - 2, x - 13 + t, y + 3, CRM[2]); c.px(x - 13 + t, y - 2, CRM[3])
    for y in (28, 86):
        c.r(x - 13, y, x + 13, y + 7, OUT); c.r(x - 13, y + 1, x + 13, y + 6, CRM[2]); c.r(x - 13, y + 1, x + 13, y + 1, CRM[3]); c.r(x - 13, y + 6, x + 13, y + 6, CRM[0])
    c.r(x + 7, 56, x + 12, 66, OUT); c.r(x + 8, 57, x + 11, 65, IRN[3]); c.r(x + 8, 57, x + 8, 65, IRN[5]); c.r(x + 5, 60, x + 9, 62, OUT); c.r(x + 6, 61, x + 9, 61, IRN[5]); c.r(x - 13, 98, x + 13, 99, '#c8843a' if night else '#17131a')
    k = np.hypot((xs - x) / 5.6, (ys - 13) / 6.2); m = (k < 1) & (k > .45) & ~((ys < 11) & (np.abs(xs - x) < 2)); c.on(m, OUT); c.on((k < .88) & (k > .6) & ~((ys < 11) & (np.abs(xs - x) < 3)), IRN[4])
    for (nm, a, y) in (('tack', K.px_(8.42) - 42, 16), ('slate', 24, 19), ('lantern', K.px_(3.32) + 5, 15), ('lantern', K.px_(14.05) - 2, 13)):
        nm = nm + '_n' if night and nm + '_n' in WALLP else nm
        hang(c, WALLP[nm](), a, y, .7)
    K.frame(c, DOOR, [OUT, '#4a4034', '#74664e', '#a0906c'])
    return c


FEET = {'bins': (64, 74), 'drawers': (50, 105), 'counter': (62, 73), 'counter_n': (62, 73), 'lamp': (12, 38), 'lamp_n': (12, 38), 'scale': (31, 88), 'saddle': (40, 77), 'chicks': (33, 70), 'chicks_n': (33, 70), 'eggs': (25, 59), 'roots': (43, 50), 'pails': (36, 59), 'truck': (33, 78),
        'pallet': (52, 63), 'tools': (25, 97), 'ladder': (20, 117), 'blanket': (40, 34), 'blanket_f': (40, 50), 'bowl': (14, 15), 'sack': (22, 46), 'bales': (34, 44), 'barrel_apples': (15, 35)}


def _load(n):
    from PIL import Image
    a = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../spr/v3/%s.png' % n)).convert('RGBA')).copy()
    q = Cv(a.shape[1], a.shape[0]); q.a[:] = a
    return q


MAKE = {'bins': bins, 'drawers': drawers, 'counter': counter, 'counter_n': lambda: counter(True), 'lamp': lamp, 'lamp_n': lambda: lamp(True), 'scale': scale, 'saddle': saddle, 'chicks': chicks, 'chicks_n': lambda: chicks(True), 'eggs': eggs, 'roots': roots, 'pails': pails, 'truck': truck, 'pallet': pallet,
        'tools': tools, 'ladder': ladder, 'blanket': blanket, 'blanket_f': lambda: blanket(1), 'bowl': bowl, 'sack': sack, 'bales': lambda: _load('bales'), 'barrel_apples': lambda: _load('barrel_apples')}
WALLP = {'tack': tack, 'slate': slate, 'lantern': lantern, 'lantern_n': lambda: lantern(True)}
SAME = {'bales': 'bales', 'barrel_apples': 'barrel_apples'}                                   # they stand out of doors too (decision 151)
FLAT = ()
DECO = ('blanket',)                                                                                          # (its front holds the box for both)
BOX = {'lamp': (-.28, -.25, .28, 0), 'bins': (-1.85, -.5, 1.85, 0), 'drawers': (-1.4, -.4, 1.4, 0), 'counter': (-1.8, -.6, 1.8, 0), 'scale': (-.85, -.45, .85, 0), 'saddle': (-1.05, -.4, 1.05, 0), 'chicks': (-.95, -.6, 1.2, 0), 'eggs': (-.6, -.4, .6, 0),
       'roots': (-1.2, -.5, 1.2, 0), 'pails': (-1, -.4, .7, 0), 'truck': (-.8, -.45, .8, 0), 'pallet': (-1.5, -.55, 1.45, 0), 'tools': (-.55, -.4, .55, 0), 'ladder': (-.45, -.25, .45, 0), 'bales': (-1, -.5, 1.05, 0),
       'barrel_apples': (-.42, -.35, .42, 0), 'blanket_f': (-.98, -.7, .9, .02)}
PLACE = [('bales', 1.05, 1.2), ('ladder', 2.66, .4), ('bins', 5.22, 1.0), ('drawers', 11.2, .62), ('scale', 8.35, 2.45), ('saddle', 13.7, 2.95), ('counter', 11.4, 4.4), ('pails', 1.2, 3.15), ('chicks', 4.1, 4.6),
         ('eggs', 6.35, 4.6), ('truck', 1.2, 5.75), ('pallet', 1.95, 8.35), ('tools', 14.2, 6.05), ('barrel_apples', 14.45, 7.2), ('roots', 13.45, 8.55), ('bales', 10.3, 7.95), ('blanket', 6.2, 7.22), ('blanket_f', 6.2, 7.72), ('lamp', 4.4, 7.55)]
KEY, PIC, PRE, HER = 'shop_feed', 'room_feed', 'fe_', (8.4, 6.6)
SPOTS = {'the counter': (11.4, 5.2), 'Ezra': (11.4, 3.4), 'Ezra by the hen, 10b': (11.75, 3.45), 'Ezra by the sacks, 10b': (8.7, 3.75), 'Ezra by Tuck, 10b': (7.7, 7.4), 'you, 10b': (10.6, 5.1), 'you, by the door, 10b': (8.7, 7.3), 'the bins': (6.6, 3.0),
         'the chicks': (5.1, 5.4), 'browse, the chicks': (4.9, 5.6), 'browse, the saddle': (14.2, 4.2), 'the bowl for Tuck': (6.2, 8.4), 'his door': (13.4, .85), 'the roots': (12.6, 7.3), 'the pallet': (2.6, 7.4)}
GLOW = [(3.85, -1.65, 0, 150, (255, 206, 124), .6), (14.5, -1.7, 0, 150, (255, 206, 124), .6), (4.27, 4.6, 40, 105, (255, 176, 96), .75), (10.2, -.6, 0, 130, (255, 206, 130), .35), (12.85, 4.4, 14, 235, (255, 206, 124), .74), (4.4, 7.55, 14, 175, (255, 206, 124), .7), (7.6, 6.4, 0, 330, (226, 188, 136), .3)]
EXTRA = "folk:{browse:[[6.6,3],[4.9,5.6],[14.2,4.2]],spots:{ezra:[11.4,3.4]}}"

K.roomy(MAKE, FEET, ('counter', 'counter_n', 'lamp', 'lamp_n', 'scale', 'saddle', 'chicks', 'chicks_n', 'eggs', 'pails', 'truck', 'pallet', 'tools', 'bowl', 'sack', 'blanket', 'blanket_f'))
