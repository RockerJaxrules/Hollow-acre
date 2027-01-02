"""sides_f.py: the same six pieces from the other sides they can be turned to (src/furnrot.js: S, E, N; west is east the other way round, only the desk has its own west)."""
from base import *
import bench_f as B
HN, WD = K.OAKS, K.WAL
BL5 = BLU + ['#c4dce4']


def flipped(c):
    o = Cv(c.w, c.h); o.a[:] = c.a[:, ::-1]; return o


def chair_E():
    """the rocking chair from its side. Canvas 64 x 66, foot (30, 59)"""
    w, h, F = 64, 66, 59
    c = Cv(w, h); ys, xs = grid(w, h); Q = OAK

    def runner(dx, dy, q):
        d1 = np.hypot((xs - 31 - dx) / 1.45, ys - (F - 22) - dy); k = (d1 < 24.2) & (np.hypot((xs - 31 - dx) / 1.45, ys - (F - 24.4) - dy) > 22) & (ys > F - 11 + dy); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[q]); q == 3 and c.on(j & ~np.roll(j, 1, 0), Q[5])
    runner(5, -6, 1)
    P(c, [(46, 38), (50, 38), (50, F - 9), (46, F - 9)], Q[1]); P(c, [(25, 36), (28, 36), (27, F - 9), (24, F - 9)], Q[1])
    # far post, crest seen from its end, the spindles between
    P(c, [(20, 4), (24, 4), (30, 40), (26, 40)], Q[2])
    for i in range(4):
        P(c, [(14 + i * 2, 10 - i), (16 + i * 2, 10 - i), (23 + i * 2, 40), (21 + i * 2, 40)], Q[(3, 4, 3, 2)[i]])
    j = P(c, [(8, 8), (15, 3), (22, 2), (25, 12), (18, 14), (11, 18)], Q[3]); c.on(j & ~np.roll(j, 1, 0), Q[5]); c.on(j & ~np.roll(np.roll(j, 2, 0), 0, 1) & (ys < 9), Q[5]); c.on(j & ~np.roll(j, -1, 0), Q[2]); c.r(15, 8, 18, 9, OUT); c.r(16, 10, 19, 10, Q[5])
    disc(c, 22, 3.4, 1.8, 1.8, Q[4]); c.px(21, 3, Q[5])
    # the seat, its cushion
    P(c, [(19, 42), (28, 37), (52, 37), (49, 46), (20, 47)], Q[3]); c.r(20, 44, 49, 48, OUT); c.r(21, 45, 48, 47, Q[4]); c.r(21, 47, 48, 47, Q[2]); c.r(21, 45, 48, 45, Q[5])
    k = poly(w, h, [(20, 40), (28, 34), (48, 34), (51, 37), (48, 44), (22, 45), (19, 43)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (ys < 37), RED[3]); c.on(j & (ys > 41), RED[1]); c.r(29, 35, 46, 35, RED[4], j); c.r(23, 41, 46, 41, RED[3], j)
    for (x, y) in ((29, 39), (36, 38), (43, 39)):
        c.px(x, y, RED[0]); c.px(x + 1, y, RED[1]); c.px(x, y - 1, RED[4])
    # near post, near legs
    j = P(c, [(7, 9), (12, 9), (21, 47), (19, F - 4), (14, F - 4), (16, 47)], Q[3]); c.on(j & ~np.roll(j, 1, 1), Q[5]); c.on(j & ~np.roll(j, -1, 1), Q[2]); disc(c, 9, 7, 2.4, 2.6, Q[4]); c.r(8, 5, 8, 6, Q[5]); c.px(10, 8, Q[2])
    for y in (18, 34):
        c.r(9 + (y - 9) * 9 // 38, y, 12 + (y - 9) * 9 // 38, y, Q[1])
    c.r(18, 50, 45, 53, OUT); c.r(18, 51, 45, 52, Q[3]); c.r(18, 51, 45, 51, Q[4]); c.r(30, 49, 35, 54, OUT); c.r(30, 50, 35, 53, Q[3]); c.r(30, 50, 35, 50, Q[5])
    c.r(42, 47, 46, F - 3, OUT); c.r(43, 47, 45, F - 3, Q[3]); c.r(43, 47, 43, F - 3, Q[5]); c.r(45, 47, 45, F - 3, Q[1]); c.r(43, 49, 45, 49, Q[1])
    runner(0, 0, 3)
    # the arm, its post
    c.r(42, 32, 46, 45, OUT); c.r(43, 33, 45, 44, Q[3]); c.r(43, 33, 43, 44, Q[5]); c.r(45, 33, 45, 44, Q[1]); c.r(43, 39, 45, 39, Q[1])
    k = poly(w, h, [(12, 25), (17, 25), (45, 27), (50, 29), (51, 32), (48, 34), (44, 33), (14, 30)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[4]); c.on(j & ~np.roll(j, 1, 0), Q[5]); c.on(j & ~np.roll(j, -1, 0), Q[2]); c.px(48, 31, Q[1])
    return c


def chair_N():
    """from behind: the crest, the spindles over the red of the cushion, the rockers coming this way. Canvas 48 x 66, foot (24, 59)"""
    w, h, F = 48, 66, 59
    c = Cv(w, h); ys, xs = grid(w, h); Q = OAK
    for m in (0, 1):                                                                                          # what shows of the arms, ahead of the back
        k = poly(w, h, [(2, 20), (6, 19), (9, 28), (9, 32), (4, 31), (2, 25)]); k = k[:, ::-1] if m else k; c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[3 - m]); c.on(j & ~np.roll(j, 1, 1), Q[4]); c.r(3 if not m else 40, 31, 7 if not m else 44, 44, OUT); c.r(4 if not m else 41, 32, 6 if not m else 43, 43, Q[1])
    c.r(12, 30, 35, 40, OUT); c.r(13, 31, 34, 38, RED[1]); c.r(13, 31, 34, 32, RED[2])
    for x in (15, 19, 23, 27, 31):
        c.r(x, 12, x + 2, 38, OUT); c.r(x + 1, 12, x + 1, 38, Q[3]); c.r(x, 20, x, 27, Q[4]); c.r(x + 1, 20, x + 1, 27, Q[3]); c.r(x + 2, 20, x + 2, 27, Q[1]); c.r(x - 1, 21, x - 1, 26, OUT)
    c.r(10, 37, 37, 43, OUT); c.r(11, 38, 36, 42, Q[3]); c.r(11, 38, 36, 38, Q[5]); c.r(11, 41, 36, 42, Q[2])
    k = poly(w, h, [(11, 9), (15, 6), (20, 4), (27, 4), (32, 6), (36, 9), (36, 16), (31, 15), (24, 14), (16, 15), (11, 16)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[3]); c.on(j & np.roll(~j, 1, 0), Q[5]); c.on(j & np.roll(~j, -1, 0), Q[2]); lines(c, j, Q[2], ((14, 18, 11), (28, 33, 11)))
    c.r(21, 9, 26, 10, OUT); c.r(21, 11, 26, 11, Q[5]); c.px(20, 10, OUT); c.px(27, 10, OUT)
    for m in (0, 1):
        k = poly(w, h, [(8, 46), (12, 46), (11, 56), (9, 61), (5, 65), (1, 65), (0, 62), (3, 61), (6, 57)]); k = k[:, ::-1] if m else k; c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[3]); c.on(j & ~np.roll(j, 1, 0), Q[5]); c.on(j & ~np.roll(j, 1, 1) & (ys < 61), Q[5])
    c.r(12, 48, 35, 51, OUT); c.r(12, 49, 35, 50, Q[3]); c.r(12, 49, 35, 49, Q[4])
    for x in (8, 35):
        c.r(x, 8, x + 4, F - 4, OUT); c.r(x + 1, 9, x + 3, F - 5, Q[3]); c.r(x + 1, 9, x + 1, F - 5, Q[5]); c.r(x + 3, 9, x + 3, F - 5, Q[2])
        for y in (15, 30, 45):
            c.r(x + 1, y, x + 3, y, Q[1])
        disc(c, x + 2, 5.6, 2, 2.2, Q[4]); c.px(x + 1, 5, Q[5]); c.px(x + 3, 7, Q[2])
    c.r(12, 34, 14, 36, OUT); c.r(12, 35, 14, 35, RED[3]); c.r(33, 34, 35, 36, OUT); c.r(33, 35, 35, 35, RED[3])                                                # the cushion's ties, knotted
    return c


def case_E():
    """the bookcase from its end: a framed panel, its head running away from you, a sliver of the books. Canvas 34 x 126, foot (17, 119)"""
    w, h, F, Q = 34, 126, 119, HN
    c = Cv(w, h); T = 28
    c.r(5, 32, 28, F - 3, OUT); c.r(6, 33, 27, F - 4, Q[3]); c.r(6, 33, 7, F - 4, Q[5]); c.r(8, 33, 8, F - 4, Q[4])
    for (y0, y1) in ((42, 70), (76, 108)):
        c.r(10, y0, 21, y1, OUT); c.r(11, y0 + 1, 20, y1 - 1, M(Q[2], Q[3], .55)); c.r(11, y0 + 1, 20, y0 + 1, Q[1]); c.r(11, y0 + 1, 11, y1 - 1, Q[1]); c.r(12, y1 - 1, 20, y1 - 1, Q[4]); grain(c, rect(w, h, 12, y0 + 3, 20, y1 - 3), Q[2], 5, y0, (3, 6))
        for (x, a, b) in ((14, y0 + 4, y0 + 17), (17, y0 + 9, y1 - 5)):
            c.r(x, a, x, b, Q[2])
    c.r(24, 38, 27, 100, OUT)                                                                                 # the open front, edge on
    y = 40
    for (n, q) in ((13, GRN), (11, PLU), (13, BL5), (12, RED)):
        c.r(25, y, 26, y + n - 1, q[2]); c.r(25, y, 25, y + n - 1, q[3]); c.r(25, y, 26, y, '#2a1812'); c.r(25, y + n, 27, y + n + 1, Q[5]); y += n + 2
    c.r(24, 101, 27, F - 4, Q[2])
    c.r(3, F - 6, 30, F, OUT); c.r(4, F - 5, 29, F - 1, Q[3]); c.r(4, F - 5, 29, F - 5, Q[5]); c.r(4, F - 2, 29, F - 1, Q[2])
    c.r(2, 3, 31, T + 3, OUT); c.r(3, 4, 30, T + 2, Q[4]); c.r(3, 4, 30, 4, Q[5]); c.r(3, 4, 3, T + 2, Q[5])
    for (x, a, b) in ((9, 8, 20), (15, 14, 27), (22, 6, 17), (26, 19, 28)):
        c.r(x, a, x, b, Q[3])
    c.r(2, T + 3, 31, T + 6, OUT); c.r(3, T + 4, 30, T + 5, Q[3]); c.r(3, T + 4, 30, T + 4, Q[5]); c.r(4, T + 6, 29, T + 8, OUT); c.r(5, T + 7, 28, T + 7, Q[2])
    return c


def case_N():
    """from behind: five pine boards nailed on, a batten, a number in blue chalk. Canvas 64 x 104, foot (32, 97)"""
    w, h, F, Q = 64, 104, 97, HN
    c = Cv(w, h)
    c.r(5, 12, 58, F - 3, OUT); c.r(6, 12, 57, F - 4, Q[3]); c.r(6, 13, 7, F - 4, Q[5]); c.r(56, 13, 57, F - 4, Q[1])
    x = 9
    for (n, q) in ((9, 3), (7, 2), (11, 3), (8, 3), (9, 2)):
        c.r(x, 15, x + n, F - 6, OUT); c.r(x + 1, 15, x + n, F - 6, PIN[q]); c.r(x + 1, 15, x + 1, F - 6, PIN[q + 1])
        for (d, a, b) in ((3, 20, 44), (n - 2, 40, 58), (4, 62, 86)):
            c.r(x + d, a + n, x + d, b, PIN[q - 1])
        for y in (19, 54, 86):
            c.px(x + n // 2 + 1, y, OUT)
        x += n
    c.r(54, 15, 54, F - 6, OUT); c.r(8, 48, 55, 53, OUT); c.r(9, 49, 54, 52, PIN[3]); c.r(9, 49, 54, 49, PIN[5]); c.r(9, 52, 54, 52, PIN[1]); c.px(13, 50, OUT); c.px(31, 51, OUT); c.px(50, 50, OUT)
    stamp(c, 34, 28, ('.a.aaa', 'aa...a', '.a..a.', '.a.a..', '.a.aaa'), {'a': BL5[4]})
    c.r(2, 3, 61, 9, OUT); c.r(3, 4, 60, 8, Q[4]); c.r(3, 4, 60, 4, Q[5]); lines(c, None, Q[3], ((8, 22, 6), (30, 41, 7), (46, 57, 6))); c.r(2, 9, 61, 12, OUT); c.r(3, 10, 60, 11, Q[3]); c.r(3, 10, 60, 10, Q[5]); c.r(4, 12, 59, 14, OUT); c.r(5, 13, 58, 13, Q[2])
    c.r(3, F - 6, 60, F, OUT); c.r(4, F - 5, 59, F - 1, Q[3]); c.r(4, F - 5, 59, F - 5, Q[5]); c.r(4, F - 2, 59, F - 1, Q[2])
    return c


LEGR = lambda y, F: [(y, 3), (y + 3, 3), (y + 4, 1), (y + 5, 2), (y + 7, 3), (y + 11, 1), (F - 4, 1), (F - 3, 2), (F, 1)]


def _lamp(c, x, y, lit):
    """the desk's lamp, its foot's middle at x, y"""
    w, h = c.w, c.h; ys, xs = grid(w, h); L = BRS[4] if len(BRS) > 4 else BRS[3]
    c.r(x - 5, y - 2, x + 4, y + 1, OUT); c.r(x - 4, y - 1, x + 3, y, BRS[2]); c.r(x - 4, y - 1, x, y - 1, L); c.r(x - 2, y - 5, x + 1, y - 2, OUT); c.r(x - 1, y - 5, x, y - 2, BRS[2])
    c.on(ell(w, h, x - .5, y - 7.5, 5.2, 4), OUT); c.on(ell(w, h, x - .5, y - 7.5, 4.2, 3), BRS[2]); c.r(x - 4, y - 9, x - 2, y - 8, BRS[3]); c.px(x - 3, y - 9, '#ffe9b0'); c.r(x - 4, y - 13, x + 3, y - 11, OUT); c.r(x - 3, y - 12, x + 2, y - 12, BRS[3])
    k = poly(w, h, [(a + x - 16, b + y - 40) for (a, b) in ((13, 27), (10, 23), (10, 20), (13, 16), (13, 8), (18, 8), (18, 16), (21, 20), (21, 23), (18, 27))]); c.on(k, OUT); i = k & ~edge(k)
    if lit:
        c.on(i, '#ffcf78'); c.on(i & (ys > y - 24), '#ffe6a4'); c.r(x - 1, y - 20, x, y - 15, '#fffbe8'); c.px(x - 1, y - 21, '#fffbe8')
    else:
        c.on(i, '#b7cbc8'); c.on(i & (xs < x - 1), '#e6f2ee'); c.r(x - 1, y - 17, x, y - 14, '#8a9c9c')


def _ink(c, x, y):
    c.r(x, y, x + 7, y + 7, OUT); c.r(x + 1, y + 2, x + 6, y + 6, BLU[1]); c.r(x + 1, y + 2, x + 1, y + 6, BLU[3]); c.r(x + 2, y + 1, x + 5, y + 1, IRN[1]); c.r(x + 6, y + 3, x + 6, y + 6, BLU[0]); c.grid(x + 2, y - 11, QUILL, {'O': OUT, 'w': PAP[4], 'v': '#b9c4c8', 'q': PAP[2]})


def _basket(c, x, y):
    w, h = c.w, c.h; ys, xs = grid(w, h)
    for (a, b, q) in ((1, -4, 3), (7, -6, 4), (12, -3, 2)):
        c.r(x + a, y + b + 1, x + a + 7, y + b + 4, OUT); c.r(x + a + 1, y + b, x + a + 6, y + b + 5, OUT); c.r(x + a + 1, y + b + 1, x + a + 6, y + b + 4, PAP[q]); c.px(x + a + 2, y + b + 3, PAP[1]); c.px(x + a + 4, y + b + 1, PAP[1]); c.r(x + a + 1, y + b + 1, x + a + 3, y + b + 1, PAP[4])
    P(c, [(x, y), (x + 20, y), (x + 17, y + 13), (x + 3, y + 13)], TAN[2]); j = poly(w, h, [(x + 1, y + 1), (x + 19, y + 1), (x + 16, y + 12), (x + 4, y + 12)]); c.on(j & ((xs // 2 + ys // 2) % 2 == 0), TAN[1]); c.on(j & (xs < x + 4), TAN[3]); c.r(x, y, x + 20, y + 2, OUT); c.r(x + 1, y + 1, x + 19, y + 1, TAN[4])


def desk_E(lit=False):
    """the desk with its front to the east: the pigeonholes stand on the left, the lamp near you, the drawers at the far end; under it the basket. Canvas 48 x 106, foot (24, 98)"""
    w, h, F, Q = 48, 106, 98, WD
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(8, 78, 42, F - 12, '#24130f')
    _basket(c, 13, F - 15)
    for x in (9, 40):
        turned(c, x, 79, F, 3, Q, LEGR(79, F)); c.r(x - 2, F, x + 2, F + 1, OUT)
    c.r(4, 22, 45, 74, OUT); c.r(5, 23, 44, 73, Q[4]); c.r(5, 23, 44, 23, Q[5]); c.r(44, 24, 44, 73, Q[3])          # the top
    for (x, a, b) in ((42, 28, 44), (18, 62, 71), (30, 66, 72), (41, 58, 70)):
        c.r(x, a, x, b, Q[3])
    c.r(20, 32, 41, 62, GRN[0]); c.r(21, 33, 40, 61, GRN[2]); c.r(21, 33, 40, 35, GRN[3]); c.r(21, 33, 40, 33, MUS[2]); c.r(21, 61, 40, 61, MUS[2]); c.r(21, 33, 21, 61, MUS[2]); c.r(40, 33, 40, 61, MUS[2])
    c.r(24, 39, 37, 55, OUT); c.r(25, 40, 36, 54, PAP[3]); c.r(25, 40, 36, 40, PAP[4])
    for (x, a, b) in ((34, 42, 52), (31, 42, 51), (28, 42, 47)):
        c.r(x, a, x, b, BLU[1])
    c.r(4, 73, 45, 79, OUT); c.r(5, 74, 44, 78, Q[3]); c.r(5, 74, 44, 74, Q[5]); c.r(5, 78, 44, 78, Q[2])
    c.r(4, 7, 16, 57, OUT); c.r(5, 8, 15, 56, Q[4]); c.r(5, 8, 15, 8, Q[5]); c.r(5, 8, 5, 56, Q[5]); c.r(10, 14, 10, 30, Q[3]); c.r(12, 34, 12, 50, Q[3]); c.r(14, 8, 15, 56, Q[3])             # the gallery: its top, its end
    c.r(4, 57, 16, 74, OUT); c.r(5, 58, 15, 73, Q[3]); c.r(5, 58, 15, 58, Q[5]); c.r(5, 58, 5, 73, Q[5]); c.r(7, 61, 13, 71, OUT); c.r(8, 62, 12, 70, Q[2]); c.r(8, 70, 12, 70, Q[4]); c.r(15, 59, 15, 73, Q[1])
    _ink(c, 33, 23); _lamp(c, 25, 70, lit)
    return c


def desk_W(lit=False):
    """its front to the west: the drawers' end is near you, the ink with it, the lamp at the far end. Canvas 48 x 106, foot (24, 98)"""
    w, h, F, Q = 48, 106, 98, WD
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(2, 22, 43, 74, OUT); c.r(3, 23, 42, 73, Q[4]); c.r(3, 23, 42, 23, Q[5]); c.r(3, 24, 3, 73, Q[5])
    for (x, a, b) in ((5, 28, 44), (28, 62, 71), (14, 66, 72), (6, 58, 70)):
        c.r(x, a, x, b, Q[3])
    c.r(6, 32, 27, 62, GRN[0]); c.r(7, 33, 26, 61, GRN[2]); c.r(7, 33, 26, 35, GRN[3]); c.r(7, 33, 26, 33, MUS[2]); c.r(7, 61, 26, 61, MUS[2]); c.r(7, 33, 7, 61, MUS[2]); c.r(26, 33, 26, 61, MUS[2])
    c.r(10, 39, 23, 55, OUT); c.r(11, 40, 22, 54, PAP[3]); c.r(11, 40, 22, 40, PAP[4])
    for (x, a, b) in ((13, 42, 52), (16, 42, 51), (19, 42, 47)):
        c.r(x, a, x, b, BLU[1])
    c.r(5, 78, 42, F, OUT); c.r(6, 79, 41, F - 1, Q[3]); c.r(6, 79, 7, F - 1, Q[5]); c.r(40, 79, 41, F - 1, Q[1]); c.r(11, 82, 36, F - 4, OUT); c.r(12, 83, 35, F - 5, Q[2]); c.r(12, 83, 35, 83, Q[1]); c.r(12, F - 5, 35, F - 5, Q[4]); lines(c, None, Q[3], ((15, 24, 87), (22, 32, 90))); c.r(4, 80, 4, F - 3, BRS[2]); c.r(3, 82, 3, 84, OUT); c.r(3, 88, 3, 90, OUT)
    c.r(2, 73, 43, 79, OUT); c.r(3, 74, 42, 78, Q[3]); c.r(3, 74, 42, 74, Q[5]); c.r(3, 78, 42, 78, Q[2])
    c.r(31, 7, 43, 57, OUT); c.r(32, 8, 42, 56, Q[4]); c.r(32, 8, 42, 8, Q[5]); c.r(32, 8, 32, 56, Q[5]); c.r(36, 14, 36, 30, Q[3]); c.r(38, 34, 38, 50, Q[3]); c.r(41, 8, 42, 56, Q[3])
    c.r(31, 57, 43, 74, OUT); c.r(32, 58, 42, 73, Q[3]); c.r(32, 58, 42, 58, Q[5]); c.r(32, 58, 32, 73, Q[5]); c.r(34, 61, 40, 71, OUT); c.r(35, 62, 39, 70, Q[2]); c.r(35, 70, 39, 70, Q[4]); c.r(42, 59, 42, 73, Q[1])
    _ink(c, 9, 64); o = Cv(w, h + 6); o.over(c, 0, 6); _lamp(o, 21, 37, lit)                                # (the glass is taller than the desk is deep)
    return o


def desk_N(lit=False):
    """from behind: the plain back of the gallery and of the drawers, the lamp's glass and the pen over it. Canvas 82 x 78, foot (41, 70)"""
    w, h, F, Q = 82, 78, 70, WD
    c = Cv(w, h)
    c.r(29, 47, 69, 60, '#24130f'); _basket(c, 42, 57)
    c.r(8, 14, 73, 40, OUT); c.r(9, 15, 72, 40, Q[2]); c.r(9, 15, 9, 40, Q[4]); c.r(72, 15, 72, 40, Q[1])
    for x0 in (12, 32, 52):
        c.r(x0, 18, x0 + 17, 36, OUT); c.r(x0 + 1, 19, x0 + 16, 35, Q[3]); c.r(x0 + 1, 19, x0 + 16, 19, Q[1]); c.r(x0 + 1, 19, x0 + 1, 35, Q[1]); c.r(x0 + 2, 35, x0 + 16, 35, Q[4]); lines(c, None, Q[2], ((x0 + 4, x0 + 11, 24 + x0 % 5), (x0 + 6, x0 + 14, 30 - x0 % 4)))
    c.r(6, 10, 75, 15, OUT); c.r(7, 11, 74, 13, Q[4]); c.r(7, 11, 74, 11, Q[5]); c.r(7, 14, 74, 14, Q[2]); lines(c, None, Q[3], ((20, 34, 12), (50, 64, 13)))
    c.r(2, 39, 79, 50, OUT); c.r(3, 40, 78, 49, Q[3]); c.r(3, 40, 78, 41, Q[4]); c.r(3, 42, 78, 42, Q[5]); c.r(3, 49, 78, 49, Q[2]); lines(c, None, Q[2], ((10, 30, 45), (44, 66, 46)))
    c.r(4, 50, 29, F, OUT); c.r(5, 51, 28, F - 1, Q[3]); c.r(5, 51, 5, F - 1, Q[5]); c.r(28, 51, 28, F - 1, Q[1]); c.r(8, 53, 25, F - 3, OUT); c.r(9, 54, 24, F - 4, Q[2]); c.r(9, F - 4, 24, F - 4, Q[4])
    c.r(29, 50, 78, 52, OUT); c.r(30, 51, 77, 51, Q[2])
    for x in (33, 74):
        turned(c, x, 51, F, 3, Q, LEGR(51, F)); c.r(x - 2, F, x + 2, F + 1, OUT)
    o = Cv(w, h + 8); _lamp(o, 66, 35, lit); o.grid(12, 9, QUILL, {'O': OUT, 'w': PAP[4], 'v': '#b9c4c8', 'q': PAP[2]}); o.over(c, 0, 8)
    return o


def _plate(c, x, y):
    w, h = c.w, c.h; ys, xs = grid(w, h)
    c.on(ell(w, h, x, y + 1, 8.6, 5.6), PIN[2]); c.on(ell(w, h, x, y, 8.4, 5.4), OUT); c.on(ell(w, h, x, y, 7.2, 4.2), PAP[4]); c.on(ell(w, h, x, y + .4, 5, 2.6), PAP[1]); c.on(ell(w, h, x, y + .8, 4.4, 2.2), PAP[3]); c.on(ell(w, h, x, y, 7.2, 4.2) & ~ell(w, h, x, y, 6.2, 3.4) & (xs > x), BLU[3])


def _bowl(c, x, y):
    w, h = c.w, c.h; ys, xs = grid(w, h); X = x - 42.5; Y = y - 23
    c.on(ell(w, h, x, y + 8, 11, 3.4), PAP[1]); k = ell(w, h, x, y, 11.4, 9.4) & (ys >= y); c.on(k, OUT); i = k & ~edge(k); c.on(i, BLU[1]); c.on(i & (xs < x - 4.5), BLU[2]); c.on(i & (ys < y + 3) & (xs < x - 6.5), BLU[3]); c.on(i & (ys == y + 4), PAP[3])
    c.on(ell(w, h, x, y, 11.4, 3.2), OUT); c.on(ell(w, h, x, y, 10.2, 2.2), BLU[0])
    for (a, b, q) in ((36, 20, RED), (47, 19, RED), (42, 21, GRN), (49, 22, MUS), (38, 22, MUS), (43, 17, RED)):
        a, b = int(a + X), int(b + Y); c.on(ell(w, h, a, b, 4, 4), OUT); c.on(ell(w, h, a, b, 3, 3), q[2]); c.on(ell(w, h, a - .8, b - .8, 1.6, 1.6), q[3]); c.px(a - 1, b - 2, q[4]); c.px(a, b - 3, OUT)
    c.on(ell(w, h, x, y, 11.4, 3.2) & (ys >= y + 1) & edge(ell(w, h, x, y, 11.4, 3.2)), OUT); c.on(ell(w, h, x, y + .6, 10.6, 3) & ~ell(w, h, x, y - .2, 10.6, 3) & (ys > y), BLU[3])


def _candle(c, x, y, lit):
    w, h = c.w, c.h
    c.on(ell(w, h, x, y + .5, 5, 2.4), OUT); c.on(ell(w, h, x, y + .2, 4, 1.4), BRS[2]); c.r(x - 3, y, x - 1, y, BRS[3]); c.r(x - 2, y - 12, x + 2, y, OUT); c.r(x - 1, y - 11, x + 1, y - 1, PAP[3]); c.r(x - 1, y - 11, x - 1, y - 1, PAP[4]); c.r(x + 1, y - 10, x + 1, y - 1, PAP[1]); c.r(x, y - 14, x, y - 12, OUT); c.r(x - 2, y - 3, x + 2, y - 3, BRS[2])
    if lit:
        c.grid(x - 3, y - 16, '..fff..\n..fgf..\n..ggf..\n...g...', {'f': '#ffb84c', 'g': '#fff6d8'}); c.r(x - 1, y - 11, x + 1, y - 9, '#ffeec0')


def table_E(lit=False):
    """the table turned lengthwise: one place at the far end, one near you, the runner across. Canvas 50 x 104, foot (25, 96)"""
    w, h, F = 50, 104, 96
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(9, 78, 40, 82, '#2c1a12')
    c.r(4, 14, 45, 73, OUT); c.r(5, 15, 44, 72, PIN[4]); c.r(5, 15, 44, 15, PIN[5]); c.r(5, 15, 5, 72, PIN[5]); c.r(44, 16, 44, 72, PIN[3])
    for x in (13, 21, 29, 37):
        c.r(x, 23, x, 65, PIN[2])
    for (x, a, b) in ((9, 27, 36), (17, 58, 64), (25, 25, 33), (33, 55, 63), (40, 26, 38), (41, 56, 62), (8, 55, 63)):
        c.r(x, a, x, b, PIN[3])
    c.r(5, 22, 44, 22, PIN[1]); c.r(5, 65, 44, 65, PIN[1]); 
    for x in (10, 24, 39):
        c.px(x, 19, PIN[1]); c.px(x, 69, PIN[1])
    c.r(3, 36, 46, 53, OUT); c.r(4, 37, 45, 52, PAP[3]); c.r(4, 37, 5, 52, PAP[2]); c.r(44, 37, 45, 52, PAP[2])
    for (y, q) in ((39, BLU[1]), (40, BLU[2]), (42, BLU[2]), (47, BLU[2]), (49, BLU[2]), (50, BLU[1])):
        c.r(4, y, 45, y, q)
    for y in range(37, 53, 2):
        c.px(3, y, PAP[3]); c.px(46, y, PAP[3])
    c.r(4, 72, 45, 77, OUT); c.r(5, 73, 44, 76, PIN[3]); c.r(5, 73, 44, 73, PIN[5]); c.r(5, 76, 44, 76, PIN[2])
    c.r(8, 77, 41, 82, OUT); c.r(9, 78, 40, 81, PIN[2]); c.r(9, 78, 40, 78, PIN[1])
    for x in (11, 38):
        c.r(x - 5, 77, x + 5, 82, OUT); c.r(x - 4, 78, x + 4, 82, PIN[3]); c.r(x - 4, 78, x - 3, 82, PIN[5]); c.r(x + 4, 78, x + 4, 82, PIN[1]); turned(c, x, 82, F, 3, PIN, [(82, 3), (83, 1), (84, 2), (86, 3), (90, 2), (93, 1), (94, 2), (F, 1)]); c.r(x - 2, F, x + 2, F + 1, OUT)
    _plate(c, 24, 26); _plate(c, 24, 62)
    for y in (24, 60):
        c.r(36, y - 3, 36, y + 6, STL[1]); c.r(36, y - 3, 36, y + 1, STL[4]); c.px(37, y - 2, STL[3])
    _bowl(c, 22.5, 41); _candle(c, 39, 45, lit)
    return c


def table_N(lit=False):
    """the other way about: the candle comes to the front. Canvas 86 x 68, foot (43, 60)"""
    c = B.table(None); _candle(c, 60, 33, lit); return c


def clock_E():
    """the clock from its side: a small window with cut work in the hood, the copper column at the front, plain boards below. Canvas 30 x 112, foot (15, 105)"""
    w, h, F, Q = 30, 112, 105, WAL
    c = Cv(w, h)
    c.r(4, 84, 25, F - 3, OUT); c.r(5, 85, 24, F - 4, Q[3]); c.r(5, 85, 6, F - 4, Q[5]); c.r(23, 85, 24, F - 4, Q[1]); c.r(9, 89, 20, 98, OUT); c.r(10, 90, 19, 97, Q[4]); c.r(10, 90, 19, 90, Q[2]); c.r(10, 90, 10, 97, Q[2]); c.r(11, 97, 19, 97, Q[5]); lines(c, None, Q[3], ((12, 17, 93), (13, 18, 95)))
    c.r(2, F - 5, 27, F, OUT); c.r(3, F - 4, 26, F - 1, Q[3]); c.r(3, F - 4, 26, F - 4, Q[5]); c.r(3, F - 1, 26, F - 1, Q[2]); clr(c, (10, F - 1, 19, F)); c.r(9, F - 2, 20, F - 2, OUT)
    c.r(7, 46, 23, 85, OUT); c.r(8, 47, 22, 84, Q[3]); c.r(8, 47, 9, 84, Q[5]); c.r(21, 47, 22, 84, Q[4]); c.r(20, 47, 20, 84, Q[1])
    for (x, a, b) in ((12, 50, 66), (15, 58, 78), (18, 52, 60), (13, 72, 80)):
        c.r(x, a, x, b, Q[2])
    c.r(5, 82, 25, 85, OUT); c.r(6, 83, 24, 84, Q[4]); c.r(6, 83, 24, 83, Q[5])
    c.r(3, 42, 27, 47, OUT); c.r(4, 43, 26, 46, Q[4]); c.r(4, 43, 26, 43, Q[5]); c.r(4, 46, 26, 46, Q[2])
    c.r(4, 19, 26, 43, OUT); c.r(5, 20, 25, 42, Q[3]); c.r(5, 20, 6, 42, Q[5]); c.r(9, 24, 17, 38, OUT); c.r(10, 25, 16, 37, '#1b2230')
    for (a, b) in ((10, 26), (13, 26), (16, 26), (11, 28), (15, 28), (13, 30), (10, 32), (16, 32), (11, 34), (15, 34), (13, 36)):
        c.r(a, b, a, b + 1, COP[2])
    c.r(12, 30, 14, 31, COP[3]); c.r(21, 20, 24, 42, OUT); c.r(22, 22, 23, 40, COP[2]); c.r(22, 22, 22, 40, COP[4]); c.r(21, 20, 24, 21, COP[3]); c.r(21, 41, 24, 42, COP[2])
    c.r(3, 12, 27, 16, OUT); c.r(4, 13, 26, 15, Q[4]); c.r(4, 13, 26, 13, Q[5]); c.r(2, 15, 28, 20, OUT); c.r(3, 16, 27, 19, Q[4]); c.r(3, 16, 27, 16, Q[5]); c.r(3, 19, 27, 19, Q[2])
    c.r(20, 6, 25, 15, OUT); c.r(21, 7, 24, 14, Q[4]); c.r(21, 7, 21, 14, Q[5]); c.r(24, 8, 24, 14, Q[2]); disc(c, 22.5, 5, 2.6, 2.8, COP[3]); c.r(21, 3, 22, 4, COP[5]); c.r(22, 0, 23, 2, OUT)
    return c


def clock_N():
    """from behind: two boards from top to foot and a little door for whoever has to set it going again. Canvas 40 x 110, foot (20, 103)"""
    w, h, F, Q = 40, 110, 103, WAL
    c = flipped(B.clock()); o = Cv(w, h); k = grid(w, h)[0] < 18; o.a[k] = c.a[k]; c = o
    c.r(4, 82, 35, F - 3, OUT); c.r(5, 83, 34, F - 4, Q[3]); c.r(5, 83, 6, F - 4, Q[5]); c.r(33, 83, 34, F - 4, Q[1]); c.r(2, 98, 37, F, OUT); c.r(3, 99, 36, F - 1, Q[3]); c.r(3, 99, 36, 99, Q[5]); c.r(3, F - 1, 36, F - 1, Q[2]); clr(c, (12, F - 1, 27, F)); c.r(11, F - 2, 28, F - 2, OUT)
    c.r(7, 40, 32, 83, OUT); c.r(8, 41, 31, 82, Q[3]); c.r(8, 41, 9, 82, Q[5]); c.r(30, 41, 31, 82, Q[1])
    c.r(4, 17, 35, 45, OUT); c.r(5, 18, 34, 44, Q[3]); c.r(5, 18, 6, 44, Q[5]); c.r(33, 18, 34, 44, Q[1]); c.r(3, 41, 36, 45, OUT); c.r(4, 42, 35, 44, Q[4]); c.r(4, 42, 35, 42, Q[5]); c.r(4, 44, 35, 44, Q[2])
    c.r(2, 13, 37, 18, OUT); c.r(3, 14, 36, 17, Q[3]); c.r(3, 14, 36, 14, Q[5]); c.r(3, 17, 36, 17, Q[2])
    c.r(11, 21, 28, 38, OUT); c.r(12, 22, 27, 37, Q[4]); c.r(12, 22, 27, 22, Q[5]); c.r(12, 22, 12, 37, Q[5]); c.r(27, 23, 27, 37, Q[2]); c.r(25, 29, 26, 31, COP[3]); c.r(13, 24, 14, 25, IRN[3]); c.r(13, 34, 14, 35, IRN[3]); lines(c, None, Q[3], ((16, 23, 27), (17, 24, 32)))
    c.r(19, 46, 20, 80, OUT); c.r(20, 46, 20, 80, Q[2]); c.r(21, 83, 21, 97, OUT)
    for (x, a, b) in ((13, 50, 68), (16, 60, 78), (25, 48, 62), (28, 66, 79), (12, 86, 95), (28, 85, 93)):
        c.r(x, a, x, b, Q[2])
    for (x, y) in ((11, 49), (28, 49), (11, 78), (24, 78), (8, 86), (31, 86)):
        c.px(x, y, OUT)
    return c


def piano_E(lit=False):
    """the piano with its keys to the east: the lid running away from you, the row of teeth beyond it, the plain end with its line of copper; the stool on its side of it. Canvas 78 x 124, foot (30, 116)"""
    w, h, F, Q = 78, 124, 116, EBN
    c = Cv(w, h); ys, xs = grid(w, h)
    c.r(8, 66, 42, F - 3, OUT)
    # the lower case, the end under the keys, the leg
    c.r(8, 60, 28, F - 4, OUT); c.r(9, 61, 27, F - 5, Q[2]); c.r(9, 61, 10, F - 5, Q[4]); c.r(12, 66, 25, F - 10, OUT); c.r(13, 67, 24, F - 11, Q[3]); c.r(13, 67, 24, 67, Q[1]); c.r(15, 69, 22, 69, COP[2]); c.r(15, F - 13, 22, F - 13, COP[2]); c.r(15, 69, 15, F - 13, COP[2]); c.r(22, 69, 22, F - 13, COP[1]); c.r(29, 90, 41, F - 5, '#1a1012')
    c.r(6, F - 7, 44, F, OUT); c.r(7, F - 6, 43, F - 1, Q[2]); c.r(7, F - 6, 43, F - 6, Q[5]); c.r(7, F - 5, 43, F - 5, Q[3])
    c.r(28, 30, 47, 78, OUT)                                                                                 # the keys, going away
    c.r(29, 31, 33, 77, Q[3]); c.r(34, 31, 43, 77, PAP[4]); c.r(44, 31, 46, 77, Q[4]); c.r(46, 31, 46, 77, Q[2]); c.r(43, 31, 43, 77, PAP[2]); c.r(34, 31, 34, 77, '#b0a488')
    for i, y in enumerate(range(33, 77, 2)):
        c.r(34, y, 43, y, PAP[1]); i % 7 in (0, 1, 3, 4, 5) and c.r(34, y, 39, y, OUT)
    c.r(40, 57, 43, 58, PAP[0]); c.r(28, 30, 47, 33, OUT); c.r(29, 31, 46, 32, Q[4]); c.r(28, 74, 47, 78, OUT); c.r(29, 75, 46, 77, Q[4]); c.r(29, 75, 46, 75, Q[5])
    c.r(28, 78, 47, 89, OUT); c.r(29, 79, 46, 88, Q[3]); c.r(29, 79, 46, 79, Q[5]); c.r(29, 87, 46, 88, Q[1]); c.r(31, 84, 44, 84, COP[2])
    turned(c, 41, 89, F - 1, 3, Q, [(89, 3), (92, 3), (93, 1), (95, 3), (101, 2), (106, 1), (110, 3), (F, 3)]); c.r(39, 94, 43, 94, COP[2]); c.r(38, F, 44, F + 1, OUT)
    # the upper case: a sliver of its front, its end, the lid
    c.r(24, 22, 31, 66, OUT); c.r(25, 23, 30, 65, Q[1])
    for (y0, y1) in ((25, 36), (54, 63)):
        c.r(27, y0, 29, y1, COP[1]); c.r(27, y0, 27, y1, COP[0]); c.px(28, y0 + 3, COP[3]); c.px(28, y0 + 7, COP[3])
    c.r(27, 39, 30, 51, OUT); c.r(28, 40, 30, 50, PAP[4]); c.r(28, 45, 30, 45, PAP[1])
    c.r(7, 56, 27, 82, OUT); c.r(8, 57, 26, 81, Q[2]); c.r(8, 57, 9, 81, Q[4]); c.r(25, 57, 26, 81, Q[1]); c.r(12, 64, 22, 78, OUT); c.r(13, 65, 21, 77, Q[3]); c.r(13, 65, 21, 65, Q[1]); c.r(14, 67, 20, 67, COP[2]); c.r(14, 75, 20, 75, COP[2]); c.r(14, 67, 14, 75, COP[2]); c.r(20, 67, 20, 75, COP[1]); c.r(8, 81, 26, 81, Q[4])
    c.r(4, 14, 29, 56, OUT); c.r(5, 15, 28, 55, Q[4]); c.r(5, 15, 28, 15, Q[5]); c.r(5, 15, 5, 55, Q[5])
    for (x, a, b) in ((10, 30, 46), (17, 34, 44), (23, 20, 30), (25, 44, 53)):
        c.r(x, a, x, b, Q[3])
    c.r(4, 55, 29, 62, OUT); c.r(5, 56, 28, 60, Q[3]); c.r(5, 56, 28, 56, Q[5]); c.r(5, 60, 28, 60, COP[2]); c.r(5, 61, 28, 61, Q[1])
    c.grid(9, 6, METRO, {'O': OUT, 'a': CHR[5], 'b': CHR[3], 'c': CHR[2], 'k': CHR[0], 'e': CHR[4], 'w': BRS[3], 'y': BRS[3]}); c.grid(8, 38, DRIED, {'O': OUT, 'r': RED[2], 'R': RED[4], 'y': MUS[2], 'Y': MUS[4], 't': PLU[3], 'g': GRN[2], 'w': BLU[3], 'b': BLU[2], 'd': BLU[1], 'c': BLU[1]})
    for y in (28, 57):                                                                                        # the candles on their arms
        c.r(31, y + 6, 33, y + 8, OUT); c.r(31, y + 7, 33, y + 7, BRS[3]); c.r(31, y - 4, 35, y + 6, OUT); c.r(32, y - 3, 34, y + 5, PAP[3]); c.r(32, y - 3, 32, y + 5, PAP[4]); c.r(34, y - 1, 34, y + 5, PAP[1]); c.r(33, y - 6, 33, y - 4, OUT); c.r(30, y + 5, 36, y + 6, OUT); c.r(31, y + 5, 35, y + 5, BRS[3])
        if lit:
            c.grid(31, y - 11, '..f..\n..f..\n.fgf.\n.ggf.\n.fgf.\n..g..', {'f': '#ffb84c', 'g': '#fff6d8'})
    # the stool, pushed back from it
    X, Y = 16, 13
    for (x0, x1) in ((40, 36), (53, 57)):
        bar(c, (x0 + X, 74 + Y), (x1 + X, 97), 2, Q[4], Q[5])
    c.r(44 + X, 72 + Y, 49 + X, 95, OUT); c.r(45 + X, 72 + Y, 48 + X, 94, Q[3]); c.r(45 + X, 72 + Y, 45 + X, 94, Q[5]); bar(c, (46 + X, 76 + Y), (46 + X, 99), 2, Q[4], Q[5])
    c.on(rect(w, h, 34 + X, 65 + Y, 59 + X, 71 + Y) | ell(w, h, 46.5 + X, 71 + Y, 13, 4), OUT); c.on(rect(w, h, 35 + X, 66 + Y, 58 + X, 70 + Y) | ell(w, h, 46.5 + X, 70.6 + Y, 11.8, 3.2), RED[1]); c.on(ell(w, h, 46.5 + X, 65 + Y, 13, 5), OUT); c.on(ell(w, h, 46.5 + X, 65 + Y, 11.8, 3.9), RED[2]); c.on(ell(w, h, 44 + X, 64 + Y, 7, 2), RED[3]); c.r(39 + X, 63 + Y, 43 + X, 63 + Y, RED[4]); c.px(46 + X, 66 + Y, RED[0])
    for x in range(35, 59, 2):
        c.px(x + X, (71 if 38 < x < 55 else 69) + Y, MUS[2])
    return c


def piano_N():
    """from behind: five posts, the sounding board between them, a maker's paper gone brown. Canvas 94 x 86, foot (47, 78)"""
    w, h, F, Q = 94, 86, 78, EBN
    c = Cv(w, h)
    c.r(8, 18, 85, F - 4, OUT); c.r(9, 19, 84, F - 5, OAK[2]); 
    for x in range(12, 84, 5):
        c.r(x, 19, x, F - 5, OAK[1])
    for y in (28, 44, 60):                                                                                    # the ribs, glued on
        c.r(9, y, 84, y + 3, OUT); c.r(9, y + 1, 84, y + 2, OAK[3]); c.r(9, y + 1, 84, y + 1, OAK[4])
    for x in (8, 26, 44, 62, 80):
        c.r(x, 18, x + 6, F - 4, OUT); c.r(x + 1, 19, x + 5, F - 5, Q[3]); c.r(x + 1, 19, x + 2, F - 5, Q[5]); c.r(x + 5, 19, x + 5, F - 5, Q[1])
        for y in (23, F - 12):
            c.px(x + 3, y, COP[4]); c.px(x + 4, y, COP[1])
    c.r(33, 33, 42, 42, OUT); c.r(34, 34, 41, 41, PAP[2]); c.r(35, 36, 40, 36, PAP[0]); c.r(35, 38, 39, 38, PAP[0]); c.r(34, 34, 41, 34, PAP[3])
    c.r(6, F - 7, 87, F, OUT); c.r(7, F - 6, 86, F - 1, Q[2]); c.r(7, F - 6, 86, F - 6, Q[5]); c.r(7, F - 5, 86, F - 5, Q[3])
    c.r(5, 12, 88, 19, OUT); c.r(6, 13, 87, 16, Q[4]); c.r(6, 13, 87, 13, Q[5]); c.r(6, 17, 87, 18, Q[2]); c.r(6, 17, 87, 17, COP[2]); lines(c, None, Q[5], ((20, 44, 14), (58, 70, 15)))
    c.grid(18, 1, METRO, {'O': OUT, 'a': CHR[4], 'b': CHR[3], 'c': CHR[2], 'k': CHR[3], 'e': CHR[4], 'w': CHR[3], 'y': CHR[3]}); c.grid(62, 1, DRIED, {'O': OUT, 'r': RED[2], 'R': RED[4], 'y': MUS[2], 'Y': MUS[4], 't': PLU[3], 'g': GRN[2], 'w': BLU[3], 'b': BLU[2], 'd': BLU[1], 'c': BLU[1]})
    return c


MAKE = {'chair_E': chair_E, 'chair_N': chair_N, 'case_E': case_E, 'case_N': case_N, 'desk_E': desk_E, 'desk_W': desk_W, 'desk_N': desk_N, 'table_E': table_E, 'table_N': table_N, 'clock_E': clock_E, 'clock_N': clock_N, 'piano_E': piano_E, 'piano_N': piano_N}
LIT = {'desk_E_n': lambda: desk_E(True), 'desk_W_n': lambda: desk_W(True), 'desk_N_n': lambda: desk_N(True), 'table_E_n': lambda: table_E(True), 'table_N_n': lambda: table_N(True), 'piano_E_n': lambda: piano_E(True)}
FEET = {'chair_E': (30, 59), 'chair_N': (24, 59), 'case_E': (17, 119), 'case_N': (32, 97), 'desk_E': (24, 98), 'desk_W': (24, 104), 'desk_N': (41, 78), 'table_E': (25, 96), 'table_N': (43, 60), 'clock_E': (15, 105), 'clock_N': (20, 103), 'piano_E': (30, 116), 'piano_N': (47, 78)}
closed(MAKE, FEET); closed(LIT, {})
