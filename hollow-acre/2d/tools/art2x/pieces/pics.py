"""the pictures of the list, 32 x 32, taken down from the very drawings (bench_f.py): each cell takes the colour most of it has, the line round it is closed again,
and what gets lost at that size is set by hand (TOUCH). python3 pics.py out.png"""
import sys
from base import *
from PIL import Image
import bench_f as B
import sides_f as SD
TOUCH = {}
BL5 = BLU + ['#c4dce4']; WD = K.WAL; HN = K.OAKS


def t_furn(c):
    clr(c, (0, 0, 31, 31))
    c.r(5, 21, 22, 25, '#2a1a14'); c.r(4, 26, 22, 28, OUT); c.r(5, 27, 21, 27, BEE[3]); c.r(12, 22, 20, 24, OUT); c.r(12, 22, 19, 22, PIN[4]); c.r(12, 24, 19, 24, CHR[3]); c.r(20, 22, 20, 22, PIN[5])
    for x in (2, 20):
        c.box(x, 20, x + 4, 30, BEE[3]); c.r(x + 1, 21, x + 1, 29, BEE[5]); c.r(x + 3, 21, x + 3, 29, BEE[1])
    c.on(poly(32, 32, [(4, 14), (23, 14), (25, 18), (2, 18)]), OUT); c.r(4, 15, 23, 17, BEE[4]); c.r(1, 17, 26, 21, OUT); c.r(2, 18, 25, 20, BEE[3]); c.r(2, 18, 25, 18, BEE[5]); c.r(2, 20, 25, 20, BEE[2]); c.px(17, 19, BEE[0]); c.px(21, 19, BEE[0])
    c.r(11, 13, 30, 17, OUT); c.r(12, 14, 29, 15, CHR[4]); c.r(12, 14, 29, 14, CHR[5]); c.r(12, 16, 29, 16, CHR[2]); c.px(29, 15, CHR[5])
    c.grid(12, 5, """...OO......
..OSsO..O..
..OSsO.OrO.
..OSsO.ORO.
OOOSsOOORO.
OlllllllllO
OttttttttdO
.OOOOOOOOO.""", {'O': OUT, 's': STL[3], 'S': STL[5], 'r': CHR[4], 'R': CHR[2], 'l': OAK[5], 't': OAK[4], 'd': OAK[2]})
    c.r(4, 3, 9, 18, OUT); c.r(5, 4, 8, 18, PIN[4]); c.r(5, 4, 8, 4, PIN[5]); c.r(5, 5, 8, 5, PIN[2]); c.r(5, 6, 5, 18, PIN[5]); c.r(8, 6, 8, 18, PIN[2]); c.r(6, 9, 6, 13, PIN[3]); c.r(5, 15, 8, 15, '#5f7290')
    c.r(1, 17, 12, 23, OUT); c.r(2, 18, 11, 22, OAK[3]); c.r(2, 18, 11, 18, OAK[5]); c.r(2, 22, 11, 22, OAK[2]); c.on(ell(32, 32, 6.5, 20, 2, 2), OAK[4]); c.r(7, 16, 7, 24, IRN[4]); c.r(8, 16, 8, 24, OUT); c.r(6, 16, 6, 16, OUT); c.r(6, 24, 7, 24, OUT)
    k = poly(32, 32, [(25, 4), (30, 5), (27, 22), (24, 22)]); c.on(k, OUT); c.on(k & ~edge(k), STL[3]); c.on(k & ~edge(k) & ~np.roll(k & ~edge(k), 1, 1), STL[5])
    c.grid(23, 0, """..OOOO..
.OabbbO.
OabOObcO
OOO.ObcO
.OOOObcO
OabbbbO.
OabbccO.""", {'O': OUT, 'a': OAK[5], 'b': OAK[3], 'c': OAK[2]})
    for (x, y, q) in ((8, 30, 2), (10, 29, 1), (11, 30, 3), (13, 30, 1), (14, 29, 2), (16, 30, 2), (27, 30, 1), (28, 29, 3), (29, 30, 2)):
        c.px(x, y, SHV[q])


def t_work(c):
    clr(c, (0, 0, 31, 31))
    c.r(5, 1, 28, 16, OUT)
    for (y, q) in ((2, 3), (6, 2), (10, 3)):
        c.r(6, y, 27, y + 2, OLD[q]); c.r(6, y, 27, y, OLD[q + 1])
    c.r(6, 13, 27, 14, OLD[1])
    c.r(7, 3, 14, 3, STL[5]); c.r(8, 4, 14, 4, STL[3]); c.r(7, 5, 14, 5, OUT); c.r(15, 2, 17, 5, OAK[3]); c.r(15, 2, 17, 2, OAK[5]); c.px(16, 4, OUT); c.r(18, 3, 18, 5, OUT)
    c.r(20, 3, 22, 3, STL[5]); c.r(20, 4, 22, 4, OUT); c.r(21, 4, 21, 9, OAK[4]); c.r(22, 5, 22, 9, OUT); c.r(25, 3, 25, 8, PAP[2]); c.r(24, 3, 26, 4, PAP[2])
    c.r(8, 7, 8, 12, STL[4]); c.r(7, 7, 7, 8, STL[4]); c.r(9, 7, 9, 8, STL[4]); c.r(9, 9, 9, 12, OUT)
    for (x, q) in ((12, RED), (14, BL5), (16, OAK)):
        c.r(x, 7, x, 9, q[3]); c.r(x, 11, x, 12, STL[4]); c.r(x + 1, 7, x + 1, 12, OUT)
    c.r(11, 10, 18, 10, OLD[5])
    c.r(6, 21, 27, 27, '#22150f'); c.r(5, 27, 28, 29, OUT); c.r(5, 28, 28, 28, OLD[3]); c.r(9, 22, 16, 27, OUT); c.r(10, 23, 15, 26, RED[1]); c.r(10, 23, 15, 23, RED[3]); c.px(12, 24, BRS[3])
    for x in (18, 21):
        c.r(x, 22, x + 1, 26, WAL[4]); c.px(x + 2, 26, WAL[3]); c.r(x, 22, x + 1, 22, WAL[2])
    for x in (4, 25):
        c.box(x, 20, x + 4, 30, OLD[3]); c.r(x + 1, 21, x + 1, 29, OLD[5]); c.r(x + 3, 21, x + 3, 29, OLD[1])
    c.on(poly(32, 32, [(4, 14), (28, 14), (31, 18), (2, 18)]), OUT); c.r(5, 15, 28, 17, OLD[4]); c.r(4, 17, 29, 17, OLD[4]); c.r(1, 18, 31, 21, OUT); c.r(2, 18, 30, 20, OLD[3]); c.r(2, 18, 30, 18, OLD[5]); c.r(2, 20, 30, 20, OLD[2])
    c.r(19, 18, 25, 21, OUT); c.r(20, 19, 24, 20, CHR[3]); c.r(20, 19, 24, 19, CHR[4]); c.px(22, 20, BRS[3]); c.r(11, 18, 17, 21, OUT); c.r(12, 19, 16, 20, OLD[4]); c.px(14, 20, BRS[3])
    c.r(12, 15, 18, 17, PAP[4]); c.r(13, 16, 15, 16, BLU[2]); c.r(17, 16, 18, 16, OUT)
    c.r(22, 9, 27, 16, OUT); c.r(23, 11, 26, 15, RED[2]); c.r(23, 11, 23, 15, RED[4]); c.r(23, 13, 26, 13, PAP[3]); c.r(23, 9, 23, 10, OAK[4]); c.r(25, 8, 25, 10, CHR[4]); c.r(24, 8, 24, 8, OUT); c.r(26, 8, 26, 9, OUT); c.px(25, 7, OUT)
    c.r(0, 11, 4, 20, OUT); c.r(5, 11, 9, 20, OUT); c.r(1, 12, 3, 19, IRN[3]); c.r(1, 12, 1, 19, IRN[5]); c.r(6, 12, 8, 19, IRN[3]); c.r(6, 12, 6, 19, IRN[5]); c.r(4, 15, 5, 16, STL[4]); c.r(1, 18, 8, 19, IRN[2]); c.r(1, 18, 8, 18, IRN[4]); c.r(4, 11, 5, 13, '#5a4030'); clr(c, (4, 10, 4, 13))


def t_chair(c):
    """from its side: the side view is the one that rocks"""
    Q = OAK; clr(c, (0, 0, 31, 31)); ys, xs = grid(32, 32); k = (np.hypot((xs - 15.5) / 1.5, ys - 19.6) < 11.4) & (np.hypot((xs - 15.5) / 1.5, ys - 17.6) > 10.6) & (ys > 23); c.on(k, OUT); j = k & ~edge(k); c.on(j, Q[3]); c.on(j & ~np.roll(j, 1, 0), Q[5])
    for (a, b) in (((9, 3), (13, 18)), ((11, 2), (15, 18))): bar(c, a, b, 1, Q[3])
    P(c, [(4, 3), (8, 1), (11, 1), (12, 6), (6, 8)], Q[4]); c.r(6, 3, 9, 3, Q[5]); bar(c, (4, 4), (8, 20), 2, Q[3], Q[5]); bar(c, (8, 20), (7, 27), 2, Q[3], Q[5]); bar(c, (22, 20), (22, 27), 2, Q[3], Q[5]); c.r(10, 24, 21, 25, OUT); c.r(10, 24, 21, 24, Q[3])
    c.r(8, 19, 25, 22, OUT); c.r(9, 20, 24, 21, Q[4]); c.r(9, 21, 24, 21, Q[2]); k = poly(32, 32, [(10, 16), (23, 16), (25, 19), (9, 20)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (ys < 18), RED[4]); c.r(14, 18, 14, 18, RED[0]); c.r(19, 18, 19, 18, RED[0])
    c.r(20, 13, 23, 19, OUT); c.r(21, 13, 22, 19, Q[3]); c.r(21, 13, 21, 19, Q[5]); c.r(6, 10, 25, 14, OUT); c.r(7, 11, 24, 13, Q[4]); c.r(7, 11, 24, 11, Q[5]); c.r(7, 13, 24, 13, Q[2]); clr(c, (25, 10, 25, 10), (25, 14, 25, 14))


def t_case(c):
    Q = HN; clr(c, (0, 0, 31, 31)); c.r(6, 4, 25, 29, OUT); c.r(7, 4, 24, 28, Q[3]); c.r(7, 4, 7, 28, Q[5]); c.r(24, 4, 24, 28, Q[1]); c.r(5, 0, 26, 3, OUT); c.r(6, 1, 25, 2, Q[4]); c.r(6, 1, 25, 1, Q[5]); c.r(9, 5, 22, 22, '#2a1812'); c.r(8, 4, 23, 4, OUT); c.r(8, 5, 8, 22, OUT); c.r(23, 5, 23, 22, OUT)
    R = {'r': RED, 'b': BL5, 'g': GRN, 'm': MUS, 'p': PLU, 't': TAN}
    for (y, hh, row) in ((9, 4, 'gtrb..'), (14, 4, '...pmr'), (19, 4, 'btg.rm'), (24, 0, '')):                    # four books a board, two dots each
        x = 9
        for i, ch in enumerate(row):
            if ch in R:
                h = (4, 3, 4, 3, 4, 3)[i]; c.r(x, y - h + 1, x, y, R[ch][3]); c.r(x + 1, y - h + 1, x + 1, y, R[ch][1]); c.px(x, y - h + 1, R[ch][4])
            x += 2 if i % 2 else 3
        y < 24 and c.r(9, y + 1, 22, y + 1, Q[5])
    c.r(19, 7, 21, 8, PAP[4]); c.px(19, 8, OUT); c.r(19, 9, 20, 9, PAP[2]); c.px(20, 8, PAP[2])                    # the skull
    c.r(9, 14, 13, 14, PLU[3]); c.r(9, 13, 12, 13, MUS[3]); c.r(9, 12, 13, 12, BLU[3])
    c.r(16, 17, 17, 19, '#8fb0b0'); c.px(16, 17, '#d8ece8'); c.px(17, 19, RED[3])
    c.r(8, 21, 23, 26, OUT); c.r(9, 22, 15, 25, Q[4]); c.r(17, 22, 22, 25, Q[4]); c.r(9, 22, 15, 22, Q[5]); c.r(17, 22, 22, 22, Q[5]); c.r(9, 25, 22, 25, Q[2]); c.r(16, 22, 16, 25, OUT); c.r(12, 23, 12, 24, BRS[3]); c.r(19, 23, 19, 24, BRS[3])
    c.r(5, 27, 26, 31, OUT); c.r(6, 28, 25, 30, Q[3]); c.r(6, 28, 25, 28, Q[5]); c.r(6, 30, 25, 30, Q[2]); clr(c, (11, 31, 20, 31)); c.r(10, 30, 21, 30, OUT)


def t_desk(c):
    Q = WD; clr(c, (0, 0, 31, 31)); c.r(3, 6, 28, 14, OUT); c.r(4, 7, 27, 8, Q[4]); c.r(4, 7, 27, 7, Q[5]); c.r(4, 9, 27, 13, Q[3]); c.r(4, 9, 27, 9, OUT)
    c.r(10, 10, 13, 13, '#26140f'); c.r(19, 10, 22, 13, '#26140f'); c.r(24, 10, 26, 13, '#26140f'); c.r(11, 10, 11, 13, PAP[4]); c.r(13, 11, 13, 13, PAP[2]); c.r(20, 11, 20, 13, PAP[4]); c.r(22, 10, 22, 13, PAP[2])
    c.r(15, 10, 17, 11, Q[5]); c.r(15, 12, 17, 13, Q[4]); c.px(16, 11, BRS[3]); c.px(16, 13, BRS[3]); c.r(14, 10, 14, 13, OUT); c.r(18, 10, 18, 13, OUT)
    c.r(2, 13, 29, 19, OUT); c.r(3, 14, 28, 18, Q[4]); c.r(9, 14, 22, 17, GRN[2]); c.r(9, 14, 22, 14, GRN[3]); c.r(8, 14, 8, 17, MUS[2]); c.r(23, 14, 23, 17, MUS[2]); c.r(8, 18, 23, 18, MUS[2]); c.r(13, 14, 18, 17, PAP[4]); c.r(14, 15, 17, 15, BLU[1]); c.r(14, 17, 16, 17, BLU[1])
    c.r(0, 19, 31, 22, OUT); c.r(1, 19, 30, 21, Q[3]); c.r(1, 19, 30, 19, Q[5]); c.r(1, 21, 30, 21, Q[2])
    c.r(4, 22, 19, 25, '#24130f'); c.r(1, 21, 4, 30, OUT); c.r(2, 22, 3, 29, Q[3]); c.r(2, 22, 2, 29, Q[5]); c.r(1, 25, 1, 26, Q[1]) if False else None; c.r(17, 22, 20, 30, OUT); c.r(18, 22, 19, 29, Q[3]); c.r(18, 22, 18, 29, Q[5])
    c.r(20, 22, 30, 30, OUT)
    for y in (22, 25, 28):
        c.r(21, y, 29, y + 1, Q[3]); c.r(21, y, 29, y, Q[5]); c.r(24, y, 26, y, BRS[3]); c.r(24, y + 1, 26, y + 1, Q[1])
    c.r(7, 24, 15, 30, OUT); c.r(8, 25, 14, 29, TAN[2]); c.r(8, 25, 14, 25, TAN[4])
    for (x, y) in ((9, 27), (11, 27), (13, 27), (10, 28), (12, 28), (9, 29), (11, 29), (13, 29)):
        c.px(x, y, TAN[1])
    c.r(9, 22, 13, 24, OUT); c.r(9, 23, 10, 24, PAP[4]); c.r(12, 23, 13, 24, PAP[3]); clr(c, (7, 30, 7, 30), (15, 30, 15, 30))
    c.r(4, 2, 8, 9, OUT); c.r(5, 2, 7, 9, '#cfe2de'); c.r(5, 2, 5, 9, '#f2fbf8'); c.r(4, 5, 8, 8, '#cfe2de'); c.r(4, 5, 5, 8, '#f2fbf8'); c.r(3, 5, 3, 8, OUT); c.r(9, 5, 9, 8, OUT); c.r(5, 1, 7, 1, OUT); c.r(4, 9, 8, 15, OUT); c.r(5, 10, 7, 10, BRS[2]); c.r(4, 11, 8, 13, BRS[2]); c.r(5, 11, 6, 12, BRS[3]); c.r(3, 11, 3, 13, OUT); c.r(9, 11, 9, 13, OUT); c.r(4, 16, 8, 16, BRS[2]); c.r(6, 14, 6, 15, BRS[3])
    c.r(24, 13, 28, 18, OUT); c.r(25, 14, 27, 17, BLU[2]); c.r(25, 14, 25, 17, BLU[3]); c.grid(25, 5, """...OO
..OwO
.OwwO
.OwO.
OwvO.
OwO..
OqO..
OqO..""", {'O': OUT, 'w': PAP[4], 'v': '#b9c4c8', 'q': PAP[2]})


def t_table(c):
    Q = PIN; clr(c, (0, 0, 31, 31)); c.r(5, 21, 26, 24, OUT); c.r(5, 22, 26, 23, Q[1])
    for x in (3, 25):
        c.r(x - 1, 20, x + 4, 30, OUT); c.r(x, 21, x + 3, 23, Q[3]); c.r(x, 21, x, 23, Q[5]); c.r(x, 25, x + 3, 27, Q[3]); c.r(x, 25, x, 27, Q[5]); c.r(x + 3, 21, x + 3, 27, Q[1]); c.r(x + 1, 28, x + 2, 29, Q[3]); clr(c, (x - 1, 28, x - 1, 31), (x + 4, 28, x + 4, 31)); c.r(x, 28, x, 30, OUT); c.r(x + 3, 28, x + 3, 30, OUT)
    c.on(poly(32, 32, [(3, 7), (28, 7), (31, 19), (0, 19)]), OUT); k = poly(32, 32, [(3, 7), (28, 7), (31, 19), (0, 19)]); i = k & ~edge(k); c.on(i, Q[4]); ys, xs = grid(32, 32); c.on(i & (ys == 8), Q[5]); c.on(i & (ys == 12) & (xs > 5) & (xs < 26), Q[3]); c.on(i & (ys == 16) & (xs > 5) & (xs < 26), Q[3]); c.r(4, 10, 4, 13, Q[2]); c.r(3, 14, 3, 18, Q[2]); c.r(27, 10, 27, 13, Q[2]); c.r(28, 14, 28, 18, Q[2])
    c.r(0, 18, 31, 21, OUT); c.r(1, 18, 30, 20, Q[3]); c.r(1, 18, 30, 18, Q[5]); c.r(1, 20, 30, 20, Q[2])
    c.r(11, 7, 20, 24, OUT); c.r(12, 8, 19, 23, PAP[4]); c.r(13, 8, 13, 23, BLU[2]); c.r(18, 8, 18, 23, BLU[2]); c.r(12, 19, 19, 19, PAP[2]); 
    for x in (13, 15, 17, 19):
        clr(c, (x, 24, x, 24))
    for x in (6.5, 24.5):
        c.on(ell(32, 32, x, 13.5, 4, 3), OUT); c.on(ell(32, 32, x, 13.5, 3, 2), PAP[4]); c.on(ell(32, 32, x, 14, 1.6, .9), PAP[1])
    k = ell(32, 32, 15.5, 13, 6, 5) & (ys >= 13); c.on(k, OUT); c.on(k & ~edge(k), BLU[1]); c.r(11, 14, 13, 15, BLU[3]); c.r(12, 16, 17, 16, BLU[2]); c.r(10, 12, 21, 13, OUT)
    for (x, y, q) in ((12, 11, MUS), (19, 11, GRN), (15, 9, RED)):
        c.r(x - 2, y - 1, x + 2, y + 1, OUT); c.r(x - 1, y - 2, x + 1, y + 2, OUT); c.r(x - 1, y - 1, x + 1, y + 1, q[2]); c.px(x - 1, y - 1, q[4])
    c.r(10, 13, 21, 13, OUT); c.r(11, 13, 20, 13, BLU[3])
    c.r(8, 1, 10, 9, OUT); c.r(9, 2, 9, 8, PAP[4]); c.r(7, 9, 11, 10, OUT); c.r(8, 9, 10, 9, BRS[3]); c.px(8, 1, '#000000') if False else None; clr(c, (8, 1, 8, 1), (10, 1, 10, 1)); c.px(9, 1, OUT)


def t_clock(c):
    Q = WAL; clr(c, (0, 0, 31, 31)); c.r(8, 28, 23, 31, OUT); c.r(9, 29, 22, 30, Q[4]); c.r(9, 30, 22, 30, Q[2]); clr(c, (13, 31, 18, 31)); c.r(9, 24, 22, 28, OUT); c.r(10, 25, 21, 28, Q[3]); c.r(10, 25, 10, 28, Q[5]); c.r(21, 25, 21, 28, Q[1]); c.r(12, 26, 19, 27, Q[4])
    c.r(10, 13, 21, 24, OUT); c.r(11, 14, 20, 23, Q[3]); c.r(11, 14, 11, 23, Q[5]); c.r(20, 14, 20, 23, Q[1]); c.r(13, 14, 18, 23, OUT); c.r(14, 15, 17, 22, '#1b2230'); c.r(16, 14, 16, 20, COP[3]); c.r(14, 15, 14, 18, COP[4]); c.r(15, 20, 17, 22, COP[3]); c.px(15, 20, COP[5]); c.px(17, 22, COP[1])
    c.r(8, 3, 23, 14, OUT); c.r(9, 4, 22, 12, Q[3]); c.r(9, 4, 22, 4, Q[5]); c.r(9, 5, 9, 12, COP[4]); c.r(22, 5, 22, 12, COP[2]); c.r(9, 13, 22, 13, Q[4]); c.r(8, 13, 8, 13, OUT)
    c.on(ell(32, 32, 15.5, 8.5, 5.2, 5.2), OUT); c.on(ell(32, 32, 15.5, 8.5, 4.3, 4.3), COP[3]); c.on(ell(32, 32, 15.5, 8.5, 3.3, 3.3), PAP[4]); c.r(15, 6, 15, 9, OUT); c.r(13, 8, 15, 8, OUT); c.r(12, 6, 13, 6, COP[5]); c.px(17, 11, PAP[1]); c.px(18, 10, PAP[1])
    c.grid(8, 0, """..OOO.OO.OOO..
.OaabOccOabbO.
OabOOOccOOObbO
OaaaaaaaaaaabO""", {'O': OUT, 'a': Q[5], 'b': Q[4], 'c': COP[4]}); c.px(15, 0, COP[5]); c.px(22, 3, OUT); c.r(8, 3, 21, 3, Q[4]); c.r(8, 3, 23, 3, OUT)


def t_piano(c):
    Q = EBN; clr(c, (0, 0, 31, 31)); c.r(3, 21, 28, 28, OUT); c.r(4, 21, 27, 27, Q[2]); c.r(7, 23, 24, 25, Q[3]); c.r(7, 23, 24, 23, COP[2]); c.r(1, 26, 30, 29, OUT); c.r(2, 27, 29, 28, Q[3]); c.r(2, 27, 29, 27, Q[5])
    c.r(2, 7, 29, 17, OUT); c.r(3, 8, 28, 16, Q[2]); c.r(3, 8, 3, 16, Q[4])
    for x in (4, 21):
        c.r(x, 9, x + 6, 15, OUT); c.r(x + 1, 10, x + 5, 14, COP[1]); 
        for (a, b) in ((1, 10), (3, 12), (5, 10), (1, 14), (5, 14)):
            c.px(x + a, b, COP[3])
    c.r(12, 9, 19, 15, OUT); c.r(13, 10, 18, 14, PAP[4]); c.r(15, 10, 15, 14, PAP[1]); c.r(13, 11, 14, 11, PAP[0]); c.r(13, 13, 14, 13, PAP[0]); c.r(16, 11, 17, 11, PAP[0]); c.r(16, 13, 18, 13, PAP[0])
    c.r(0, 4, 31, 8, OUT); c.r(1, 5, 30, 7, Q[4]); c.r(1, 5, 30, 5, Q[5]); c.r(1, 7, 30, 7, COP[2])
    c.r(0, 16, 31, 22, OUT); c.r(1, 17, 3, 20, Q[5]); c.r(28, 17, 30, 20, Q[4]); c.r(4, 17, 27, 20, PAP[4]); c.r(4, 20, 27, 20, PAP[2])
    for i, x in enumerate(range(5, 27, 2)):
        i % 7 not in (2, 6) and c.r(x, 17, x, 18, OUT)
    c.r(1, 21, 30, 21, Q[4])
    for x in (2, 26):
        c.r(x, 22, x + 3, 29, OUT); c.r(x + 1, 22, x + 2, 28, Q[4]); c.r(x + 1, 22, x + 1, 28, Q[5])
    for x in (7, 24):
        c.r(x - 1, 8, x + 1, 14, OUT); c.r(x, 9, x, 13, PAP[4]); c.px(x, 14, BRS[3])
    c.grid(3, 0, """.OrO.Oy.
OyOgOgrO
.OgbbO..
..OwbO..
..OwbO..""", {'O': OUT, 'r': RED[3], 'y': MUS[3], 'g': GRN[2], 'b': BLU[2], 'w': BLU[3]}); c.r(5, 5, 8, 5, OUT)
    c.grid(22, 0, """..OO..
.OabO.
.OawO.
OawbcO
OabbcO""", {'O': OUT, 'a': CHR[5], 'b': CHR[3], 'c': CHR[2], 'w': BRS[3]}); c.r(22, 5, 27, 5, OUT)
    c.r(10, 21, 21, 26, OUT); c.r(11, 22, 20, 23, RED[2]); c.r(12, 22, 16, 22, RED[4]); c.r(11, 24, 20, 25, RED[1]); clr(c, (10, 21, 10, 21), (21, 21, 21, 21)); c.r(10, 21, 10, 21, OUT)
    c.r(15, 26, 16, 30, Q[5]); c.r(14, 26, 14, 30, OUT); c.r(17, 26, 17, 30, OUT); c.r(14, 31, 17, 31, OUT); bar(c, (12, 27), (10, 30), 1, Q[5]); bar(c, (19, 27), (21, 30), 1, Q[4])


TOUCH = {'bench_furn': t_furn, 'in_bench': t_work, 'chair_S': t_chair, 'case': t_case, 'desk': t_desk, 'table': t_table, 'clock': t_clock, 'piano': t_piano}


def down(c, box=30, crop=None, dark=.55, pop=1.35):
    a = c.a; ys, xs = np.nonzero(a[..., 3]); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    if crop: x0, y0, x1, y1 = crop
    s = max((x1 - x0) / box, (y1 - y0) / box); W, H = int(round((x1 - x0) / s)), int(round((y1 - y0) / s)); sx, sy = (x1 - x0) / W, (y1 - y0) / H
    out = np.zeros((H, W, 4), np.uint8); o = np.array(K.C.Y.rgb(OUT))
    for j in range(H):
        for i in range(W):
            votes = {}; cov = 0
            for y in range(int(y0 + j * sy), min(a.shape[0], int(np.ceil(y0 + (j + 1) * sy)))):
                for x in range(int(x0 + i * sx), min(a.shape[1], int(np.ceil(x0 + (i + 1) * sx)))):
                    wt = max(0, min(y + 1, y0 + (j + 1) * sy) - max(y, y0 + j * sy)) * max(0, min(x + 1, x0 + (i + 1) * sx) - max(x, x0 + i * sx))
                    if a[y, x, 3]:
                        cov += wt; q = tuple(int(v) for v in a[y, x, :3]); sat = max(q) - min(q); lum = sum(q) / 3
                        votes[q] = votes.get(q, 0) + wt * (dark if (np.array(q) == o).all() else pop if lum > 185 or sat > 110 else 1)
            if cov >= .5 * sx * sy: out[j, i] = max(votes, key=votes.get) + (255,)
    # the line round it, closed on the outside
    P_ = np.zeros((34, 34, 4), np.uint8); oy, ox = 33 - H - (1 if H < 31 else 0), (34 - W) // 2; P_[oy:oy + H, ox:ox + W] = out; m = P_[..., 3] > 0
    n = np.zeros_like(m); n[1:] |= m[:-1]; n[:-1] |= m[1:]; n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]
    isO = (P_[..., :3] == o).all(-1) & m; e = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))
    grow = n & ~m & ~(np.roll(isO, 1, 0) | np.roll(isO, -1, 0) | np.roll(isO, 1, 1) | np.roll(isO, -1, 1)); P_[grow] = tuple(o) + (255,)
    return P_[1:33, 1:33]


CROP = {}


def pic(n):
    c = Cv(32, 32); c.a[:] = down((SD.MAKE['chair_E'] if n == 'chair_S' else B.MAKE[n])(), 28 if n not in ('piano', 'in_bench', 'desk', 'table', 'bench_furn') else 30, CROP.get(n)); n in TOUCH and TOUCH[n](c); return c


NAMES = ['bench_furn', 'in_bench', 'chair_S', 'case', 'desk', 'table', 'clock', 'piano']
if __name__ == '__main__':
    k = 6; S_ = Image.new('RGB', (4 * 32 * k + 40, 2 * 32 * k + 80), (226, 200, 150))
    for i, n in enumerate(NAMES):
        im = to_im(pic(n)); q = im.resize((32 * k, 32 * k), 0); S_.paste(q, (8 + i % 4 * (32 * k + 8), 8 + i // 4 * (32 * k + 8)), q); S_.paste(im, (8 + i * 40, 2 * 32 * k + 36), im)
    S_.save(sys.argv[1])
