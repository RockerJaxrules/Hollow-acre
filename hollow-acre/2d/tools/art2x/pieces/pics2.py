"""pics2.py: the list pictures of part 2, 32 x 32. What fits the cell is the drawing itself (fit); what has a length or a height is the same function called shorter; the big ones are set by hand
from the same parts, places and ramps. A change to a piece must be made here too."""
import sys
from base2 import *
import bench2_f as B2, furn2_f as F2, small2_f as S2
C32 = lambda: Cv(32, 32)


def lg(c, x, y0, y1, Q, w=4, q=3): c.r(x, y0, x + w, y1, OUT); c.r(x + 1, y0, x + w - 1, y1 - 1, up(Q, q)); c.r(x + 1, y0, x + 1, y1 - 1, up(Q, q + 2)); c.r(x + w - 1, y0, x + w - 1, y1 - 1, up(Q, q - 2))


def top(c, y, Q, q=4, f=3, a=3, b=28, d=3): j = P(c, [(a, y), (b, y), (b + d, y + 4), (a - d, y + 4)], up(Q, q)); c.r(a + 1, y + 1, b - 1, y + 1, up(Q, q + 1), j); bx(c, a - d, y + 3, b + d, y + 3 + f, Q, q - 1)


def p_lamp():
    c = C32(); c.r(4, 22, 27, 28, DK); [lg(c, x, 1, 18, CHR, 3) for x in (2, 26)]; bx(c, 0, 0, 31, 3, CHR, 4)
    for (x, l, R) in ((7, 9, CRM), (10, 11, CRM), (21, 11, RED), (24, 9, CRM)): c.r(x - 1, 4, x + 1, 4 + l, OUT); c.r(x, 4, x, 3 + l, up(R, 4)); c.px(x, 3, CRM[2])
    [lg(c, x, 21, 31, CHR) for x in (1, 26)]; bx(c, 1, 26, 30, 29, CHR, 3); bx(c, 7, 22, 13, 27, RED, 2); c.px(10, 24, FIR[3]); bx(c, 16, 23, 24, 27, PIN, 3); top(c, 16, CHR, f=4); bx(c, 12, 19, 19, 22, CHR, 4); c.r(15, 20, 16, 20, BRS[3])
    c.r(13, 17, 19, 19, OUT); c.r(14, 18, 18, 18, BRS[3]); ov(c, 16, 14, 4, 2, BRS[:4], 2); c.px(14, 13, '#ffe9b0'); c.r(14, 4, 18, 11, OUT); c.r(13, 7, 19, 10, OUT); c.r(15, 5, 17, 10, GLA[1]); c.r(14, 8, 18, 9, GLA[1]); c.r(15, 5, 15, 10, GLA[2]); c.r(14, 8, 14, 9, GLA[2])
    P(c, [(6, 15), (10, 15), (11, 19), (5, 19)], COP[3]); c.px(7, 17, COP[5]); bx(c, 21, 14, 25, 19, MUS, 3); c.r(22, 15, 24, 15, GLA[2]); return c


def p_farm():
    c = C32(); bx(c, 2, 9, 29, 18, GRN, 1); c.r(3, 13, 28, 13, OUT); bx(c, 0, 6, 31, 9, GRN, 3); c.r(4, 22, 27, 28, DK)
    for (x, p) in ((2, 1), (12, 2), (23, 1)): c.r(x, 1, x + 6, 6, OUT); c.r(x + 1, 2, x + 5, 5, TER[2]); c.r(x + 1, 2, x + 5, 2, TER[4]); c.r(x + 1, 3, x + 1, 5, TER[3]); c.r(x + 2, 0, x + 4, 1, LEF[2]); c.px(x + 2, 0, LEF[4])
    [lg(c, x, 21, 31, GRN, q=2) for x in (1, 26)]; bx(c, 1, 27, 30, 30, GRN, 2); top(c, 15, GRN, 3, 4); c.r(4, 19, 9, 19, PIN[4]); ov(c, 10, 25, 3.4, 2.2, TAN, 3); c.px(10, 25, LEF[1]); [(c.r(x, 23, x + 2, 27, OUT), c.r(x + 1, 24, x + 1, 26, TER[3]), c.px(x + 1, 23, LEF[3])) for x in (17, 20, 23)]
    c.r(4, 14, 14, 18, OUT); c.r(5, 16, 13, 17, PIN[4]); [(c.r(x, 13, x, 15, LEF[2]), c.px(x, 12, LEF[4]), c.px(x + 1, 13, LEF[3])) for x in (5, 8, 11)]
    bar(c, (24, 15), (28, 11), 1, STL[4]); c.on(ell(32, 32, 18.5, 13, 3.6, 3.6) & ~ell(32, 32, 18.5, 13, 1.8, 1.8), OUT); c.r(18, 11, 24, 18, OUT); c.r(19, 12, 23, 17, STL[3]); c.r(19, 12, 19, 17, STL[5]); c.r(23, 12, 23, 17, STL[1]); return c


def p_forge():
    c = C32(); c.r(3, 13, 21, 21, OUT); c.r(5, 14, 19, 20, '#1c1216'); [flame(c, x, 20, l, 2) for (x, l) in ((8, 4), (12, 6), (16, 5))]; [bx(c, x, 13, x + 3, 21, BRK, 3) for x in (2, 19)]
    k = poly(32, 32, [(1, 13), (23, 13), (17, 4), (7, 4)]); t = C32(); bricks(t, 0, 2, 25, 14, h=3, w=5, seed=5); c.a[k] = t.a[k]; c.on(edge(k), OUT); bx(c, 7, 0, 17, 5, BRK, 4); c.r(8, 2, 16, 2, OUT); bx(c, 6, 0, 18, 2, STN, 3); bx(c, 0, 12, 24, 15, OLD, 3)
    bricks(c, 2, 22, 22, 31, STN, 4, 6, 3); bx(c, 0, 20, 24, 23, STN, 4); j = arch(c, 8, 24, 16, 31); c.r(9, 30, 15, 30, FIR[2]); c.r(10, 29, 13, 29, IRN[2])
    c.r(24, 25, 31, 31, OUT); c.r(25, 26, 30, 30, OAK[3]); c.r(25, 26, 25, 30, OAK[5]); c.r(25, 28, 30, 28, IRN[2]); P(c, [(19, 18), (31, 18), (31, 21), (29, 22), (31, 26), (24, 26), (26, 22), (22, 21)], IRN[3]); c.r(20, 19, 30, 19, STL[4]); c.r(25, 16, 31, 17, OUT); c.r(25, 17, 30, 17, FIR[3]); return c


def p_sew():
    c = C32(); [bar(c, a, b, 1, IRN[3], IRN[4]) for (a, b) in (((4, 22), (2, 30)), ((3, 22), (7, 30)), ((20, 22), (17, 30)), ((17, 22), (22, 30)))]; c.r(8, 26, 17, 29, OUT); c.r(9, 27, 16, 28, IRN[3]); c.on(ell(32, 32, 14, 25, 3.6, 3.6) & ~ell(32, 32, 14, 25, 1.6, 1.6), IRN[4])
    c.r(27, 19, 28, 30, OAK[3]); c.r(26, 19, 26, 30, OUT); c.r(29, 19, 29, 30, OUT); c.r(24, 30, 31, 31, OUT); j = P(c, [(25, 3), (30, 3), (31, 6), (30, 10), (31, 20), (23, 20), (25, 10), (24, 6)], PLU[3]); c.r(25, 4, 25, 19, PLU[4], j); c.r(29, 4, 30, 19, PLU[2], j); c.r(24, 10, 30, 11, MUS[3], j); c.r(26, 0, 29, 2, OUT); c.r(27, 1, 28, 1, OAK[4])
    top(c, 15, OAK, f=4, a=2, b=21, d=2); j = P(c, [(0, 15), (11, 15), (10, 26), (5, 25), (0, 27)], BL5[2]); c.r(1, 16, 10, 17, BL5[4], j); c.r(3, 18, 3, 25, BL5[1], j); c.r(7, 18, 7, 25, BL5[1], j)
    c.r(5, 13, 22, 16, OUT); c.r(6, 14, 21, 14, '#4a4450'); j = P(c, [(5, 5), (8, 3), (19, 3), (21, 5), (21, 14), (16, 14), (15, 9), (10, 9), (10, 12), (5, 12)], '#2e2933'); c.r(6, 4, 19, 4, '#a4a0aa', j); c.r(10, 7, 15, 7, BRS[3]); c.r(18, 8, 18, 12, BRS[2]); c.r(7, 12, 7, 15, STL[5]); ov(c, 22, 7, 1.4, 2.6, IRN, 4); bx(c, 11, 0, 14, 3, RED, 3); return c


def p_brew():
    c = C32(); ys, xs = grid(32, 32); bricks(c, 3, 21, 22, 31, h=4, w=6, seed=2); bx(c, 1, 20, 24, 23, STN, 3); arch(c, 8, 22, 17, 31); [flame(c, x, 30, l, 1.6) for (x, l) in ((10, 3), (13, 6), (15, 3))]
    j = P(c, [(1, 10), (24, 10), (24, 15), (21, 20), (17, 22), (8, 22), (4, 20), (1, 15)], COP[3]); [c.on(j & (xs + ys / 2 >= a), COP[q]) for (a, q) in ((8, 5), (11, 4), (15, 3), (23, 2), (29, 1))]; c.r(2, 17, 23, 17, COP[1], j)
    c.on(ell(32, 32, 12.5, 9.5, 12.4, 4), OUT); c.on(ell(32, 32, 12.5, 9.5, 11.4, 3), COP[4]); c.on(ell(32, 32, 12.5, 9.8, 9.8, 2.2), CRM[4]); c.r(6, 11, 11, 11, CRM[2]); c.r(14, 9, 18, 9, CRM[2]); [c.r(x, 13, x + 1, 15, BRS[3]) for x in (0, 24)]; bar(c, (16, 9), (21, 3), 2, OAK[4], OAK[5]); P(c, [(19, 4), (21, 0), (26, 1), (24, 6)], OAK[4])
    k = ell(32, 32, 27, 26, 5, 5.6) | rect(32, 32, 24, 19, 30, 24); c.on(k, OUT); i = k & ~edge(k); c.on(i, TAN[3]); c.on(i & (xs < 25), TAN[4]); c.on(i & (xs > 29), TAN[1]); c.r(24, 19, 30, 20, MUS[3]); c.r(25, 26, 28, 26, BL5[1]); ov(c, 30, 21, 1.2, 1.6, LEF, 2); ov(c, 29, 24, 1.2, 1.6, LEF, 3); return c


def p_press():
    c = C32(); W_ = K.OAKS; [lg(c, x, 8, 28, W_) for x in (3, 24)]; c.r(9, 15, 22, 25, OUT); [ov(c, x, y, 1, 1, GRP, 3) for (x, y) in ((9, 16), (12, 15), (20, 15), (23, 16))]
    for x in range(8, 23, 3): c.r(x - 1, 17, x + 2, 26, OUT); c.r(x, 17, x + 1, 25, W_[4 if x < 17 else 3]); c.r(x, 17, x, 25, W_[5]); c.r(x + 2, 17, x + 2, 25, GRP[2])
    [(c.r(6, y, 25, y + 2, OUT), c.r(7, y + 1, 24, y + 1, STL[3])) for y in (18, 23)]; bx(c, 10, 13, 21, 16, W_, 4); bx(c, 1, 5, 30, 10, W_, 3, 3); c.r(13, 1, 18, 13, OUT); c.r(14, 1, 17, 12, STL[4]); [c.r(14, y, 17, y, STL[1]) for y in (3, 11)]; bx(c, 11, 5, 20, 10, IRN, 3)
    bx(c, 4, 0, 27, 3, IRN, 4); bx(c, 2, 0, 7, 3, OAK, 4); bx(c, 24, 0, 29, 3, OAK, 4); bx(c, 5, 25, 26, 28, W_, 4); c.r(8, 26, 23, 26, GRP[3]); bx(c, 0, 27, 29, 31, W_, 3); c.r(25, 25, 27, 29, GRP[3]); P(c, [(23, 26), (31, 26), (30, 32), (24, 32)], STL[3]); c.r(24, 27, 30, 27, GRP[2]); c.r(25, 28, 25, 30, STL[5]); return c


def p_still():
    c = C32(); bricks(c, 1, 22, 16, 31, h=4, w=6, seed=4); bx(c, 0, 21, 17, 24, STN, 3); arch(c, 5, 23, 12, 31); [flame(c, x, 30, l, 1.4) for (x, l) in ((7, 3), (9, 5), (10, 3))]
    for (r, q) in ((2.2, OUT), (1.2, COP[3]), (.4, COP[5])):
        for (a, b) in zip(((9, 6), (12, 2), (17, 2), (22, 6)), ((12, 2), (17, 2), (22, 6), (25, 14))): [c.on(ell(32, 32, a[0] + (b[0] - a[0]) * i / 8, a[1] + (b[1] - a[1]) * i / 8, r, r), q) for i in range(9)]
    ov(c, 8.5, 16, 7.4, 5.4, COP, 3); c.r(2, 17, 15, 17, COP[1]); ov(c, 8.5, 8, 3.6, 3, COP, 3); disc(c, 12, 14, 1, 1, PAP[4]); k = poly(32, 32, [(19, 15), (31, 15), (31, 31), (19, 31)]); staves(c, k, OAK, 5, 0, 18, 32); [(c.r(19, y, 31, y + 2, OUT), c.r(20, y + 1, 30, y + 1, STL[3])) for y in (18, 27)]
    c.on(ell(32, 32, 25, 15, 6.6, 2.6), OUT); c.on(ell(32, 32, 25, 15, 5.6, 1.6), BL5[2]); c.r(24, 13, 26, 15, COP[3]); c.r(15, 24, 19, 31, OUT); c.r(16, 23, 18, 25, OUT); c.r(17, 24, 17, 25, GLA[2]); c.r(16, 26, 18, 30, MUS[3]); c.r(16, 26, 16, 30, MUS[4]); return c


def p_butcher():
    c = C32(); [c.r(x, 2, x + 2, 16, OUT) or c.r(x + 1, 2, x + 1, 16, IRN[4]) for x in (2, 27)]; bx(c, 0, 0, 31, 3, IRN, 4); j = P(c, [(7, 3), (9, 3), (12, 8), (12, 12), (9, 14), (6, 13), (4, 9)], MEA[2]); c.r(5, 9, 6, 11, MEA[3], j); c.r(7, 4, 8, 5, MEA[4]); [ov(c, x, y, 1.2, 1.6, MEA, 2) for (x, y) in ((16, 5), (19, 7), (22, 5))]
    [lg(c, x, 23, 31, BEE, 5) for x in (2, 24)]; j = P(c, [(3, 14), (28, 14), (31, 18), (0, 18)], BEE[4]); [c.r(x, 15 + (x // 4) % 2, x + 1, 16 + (x // 4) % 2, BEE[3], j) for x in range(3, 30, 4)]; bx(c, 0, 17, 31, 25, BEE, 3); [c.r(x, 19, x, 23, BEE[2]) for x in (6, 22, 26)]; c.r(0, 21, 31, 23, OUT); c.r(1, 22, 30, 22, IRN[4])
    P(c, [(15, 9), (24, 7), (25, 13), (16, 16)], STL[3]); c.r(16, 10, 22, 10, STL[5]); c.r(17, 14, 20, 14, STL[5]); bar(c, (25, 7), (30, 5), 1, CHR[3], CHR[4]); k = ell(32, 32, 7, 15.5, 3.4, 2.4); c.on(k, OUT); c.on(ell(32, 32, 7, 15.5, 2.4, 1.4), MEA[4]); c.r(6, 15, 8, 16, MEA[2]); c.r(11, 17, 17, 27, OUT); c.r(12, 18, 16, 26, PAP[4]); c.r(13, 18, 13, 26, BL5[2]); c.r(15, 18, 15, 26, BL5[2]); return c


def p_shelf():
    c = C32(); bx(c, 1, 11, 29, 31, PIN, 3); c.r(3, 13, 27, 29, DK)
    for (x, h_, R) in ((4, 5, RED), (6, 4, TAN), (8, 5, BL5), (10, 4, GRN), (12, 5, MUS)): c.r(x, 19 - h_, x, 19, up(R, 3)); c.r(x + 1, 19 - h_, x + 1, 19, up(R, 1))
    c.r(17, 18, 23, 19, GRN[3]); c.r(18, 16, 22, 17, RED[3]); [(c.r(x, 23, x + 2, 28, up(R, 3)), c.r(x, 23, x + 2, 23, STL[4]), c.r(x + 2, 24, x + 2, 28, up(R, 1))) for (x, R) in ((4, RED), (8, MUS), (12, GRN), (16, PLU))]; c.r(20, 25, 26, 28, TAN[3]); c.r(20, 24, 26, 24, BL5[3]); c.r(20, 26, 26, 26, TAN[2])
    c.r(2, 20, 28, 22, OUT); c.r(2, 21, 28, 21, PIN[4]); bx(c, 0, 29, 30, 31, PIN, 3); bx(c, 0, 8, 30, 12, PIN, 4); bx(c, 4, 5, 11, 8, BL5, 3); bx(c, 5, 3, 10, 6, RED, 2); bx(c, 14, 3, 18, 8, STL, 3); c.r(21, 4, 27, 8, OUT); c.r(22, 5, 26, 7, TER[2]); c.r(22, 5, 26, 5, TER[4]); ov(c, 24, 2, 2.6, 1.6, LEF, 2)
    [(ov(c, x, y, 1, 1, LEF, 2)) for (x, y) in ((29, 6), (30, 10), (29, 14), (30, 18))]; return c


def p_crates():
    c = C32()
    for (x, y0, x1, y, Q) in ((1, 18, 21, 31, OAK), (3, 7, 18, 18, PIN), (20, 21, 31, 31, BEE)):
        if Q is PIN: [ov(c, a, 5 + a % 2, 1.6, 1.6, RED if a != 11 else MUS, 3) for a in (6, 11, 15)]
        if Q is BEE: [(c.r(a, 13, a + 3, 22, OUT), c.r(a + 1, 14, a + 2, 21, GRN[3]), c.r(a + 1, 14, a + 2, 14, RED[3])) for a in (22, 26)]
        c.r(x, y0, x1, y, OUT); n = (y0 + y) // 2; [(c.r(x + 1, a, x1 - 1, b, Q[3]), c.r(x + 1, a, x1 - 1, a, Q[5])) for (a, b) in ((y0 + 1, n - 1), (n + 1, y - 1))]; [(c.r(a, y0 + 1, a + 1, y - 1, Q[4]), c.r(a + 1, y0 + 1, a + 1, y - 1, Q[1])) for a in (x + 2, x1 - 3)]
    c.r(9, 22, 9, 26, RED[1]); c.r(13, 22, 13, 26, RED[1]); c.r(10, 24, 12, 24, RED[1]); return c


def p_chess():
    c = C32(); Q = CHR; [bar(c, a, b, 2, Q[3], Q[5]) for (a, b) in (((14, 27), (7, 30)), ((17, 27), (23, 30)))]; turned(c, 15, 20, 30, 2, Q, [(20, 2), (23, 1), (25, 3), (27, 1), (30, 2)]); j = P(c, [(3, 7), (28, 7), (31, 18), (0, 18)], Q[3]); bx(c, 0, 17, 31, 21, Q, 3)
    c.on(poly(32, 32, [(5, 8), (26, 8), (28, 17), (3, 17)]), OUT)
    for r in range(4):
        for i in range(6): a = 5 - r // 2; w_ = 27 - 2 * a + 4; c.r(a + i * w_ // 6, 9 + r * 2, a + (i + 1) * w_ // 6 - 1, 10 + r * 2, PIN[5] if (r + i) % 2 else CHR[2])
    for (x, y, l, W_) in ((7, 10, 5, 0), (14, 10, 8, 0), (23, 11, 6, 0), (9, 17, 5, 1), (20, 17, 8, 1)): c.r(x - 1, y - l, x + 2, y, OUT); c.r(x, y - l + 1, x + 1, y - 1, (IRN[2], CRM[2])[W_]); c.r(x, y - l + 1, x, y - 1, (IRN[4], PAP[4])[W_])
    return c


def p_globe():
    c = C32(); Q = CHR; ys, xs = grid(32, 32); [bar(c, a, b, 1, Q[3], Q[5]) for (a, b) in (((7, 17), (5, 30)), ((24, 17), (26, 30)), ((15, 22), (15, 31)))]; bx(c, 6, 25, 25, 28, Q, 3); c.on(ell(32, 32, 15.5, 12, 12, 12), OUT); c.on(ell(32, 32, 15.5, 12, 11, 11), BRS[2]); c.on(ell(32, 32, 15.5, 12, 11, 11) & (xs + ys < 23), BRS[3]); F2.ball(c, 15.5, 12, 8, 'S')
    c.r(1, 15, 30, 19, OUT); c.r(2, 16, 29, 17, Q[4]); c.r(2, 16, 29, 16, Q[5]); c.r(2, 18, 29, 18, Q[2]); return c


def p_cradle():
    c = C32(); Q = K.OAKS; ys, xs = grid(32, 32); k = ell(32, 32, 15.5, 17, 16, 13.6) & ~ell(32, 32, 15.5, 14.4, 16, 13.4) & (ys > 23); c.on(k, OUT); [bx(c, x, 22, x + 3, 28, Q, 3) for x in (7, 21)]; c.on(k & ~edge(k), Q[4])
    j = P(c, [(3, 13), (30, 13), (27, 24), (6, 24)], Q[3]); c.r(4, 14, 29, 14, Q[5], j); [c.r(x, 15, x, 23, Q[1], j) for x in (11, 16, 21, 25)]; j = P(c, [(12, 9), (27, 10), (30, 13), (30, 16), (22, 17), (13, 16)], BL5[2])
    for iy, y in enumerate((10, 13)): [c.r(x, y, x + 2, y + 2, up((RED, CRM, BL5, MUS, GRN)[(ix * 2 + iy) % 5], 3), j) for ix, x in enumerate(range(12, 31, 3))]
    j = P(c, [(1, 5), (5, 1), (10, 1), (14, 4), (14, 15), (2, 15)], Q[3]); c.r(4, 2, 11, 3, Q[5], j); c.r(6, 4, 6, 14, Q[2], j); k = ell(32, 32, 12, 11, 3.6, 4.6) & j; c.on(k, OUT); ov(c, 12, 12, 2.2, 1.6, CRM, 4); return c


def p_larder():
    c = C32(); Q = CRM; bx(c, 5, 6, 23, 31, Q, 3); c.r(6, 8, 22, 18, OUT); c.r(7, 9, 21, 17, '#2c1a14'); c.r(7, 13, 21, 13, PIN[4]); P(c, [(7, 10), (11, 9), (12, 13), (7, 13)], MUS[4]); [(c.r(x, 10, x + 1, 12, up(R, 3)), c.px(x, 9, STL[4]), c.px(x + 1, 9, STL[4])) for (x, R) in ((14, RED), (17, GRN), (20, MUS))]
    [(ov(c, x, 16, 2, 1.2, OAK, 4)) for x in (10, 15)]; c.r(19, 15, 21, 17, STL[4]); [bx(c, x, 19, x + 8, 29, Q, 3) for x in (6, 14)]; [(c.r(x, 21, x + 4, 27, Q[2]), c.r(x + 1, 22, x + 4, 27, Q[4])) for x in (8, 16)]; c.px(13, 24, BRS[1]); c.px(15, 24, BRS[1]); bx(c, 4, 29, 24, 31, Q, 2); bx(c, 3, 4, 25, 8, Q, 4)
    j = P(c, [(22, 8), (29, 10), (29, 21), (22, 18)], Q[3]); [c.px(x, y, Q[0]) for x in (25, 27) for y in (12, 14, 16)]; bx(c, 5, 1, 13, 4, TAN, 3); [c.r(x, 0, x + 1, 1, CRM[4]) for x in (7, 10)]; bx(c, 16, 0, 21, 4, STL, 4); c.r(17, 2, 20, 2, BL5[1]); [ov(c, 4, y, 1.2, 1.2, TER, 3) for y in (11, 14, 17)]; return c


def p_dresser():
    c = C32(); Q = CHR; [lg(c, x, 27, 31, Q) for x in (2, 25)]; bx(c, 1, 13, 30, 29, Q, 2)
    for (a, y0, b, y1) in ((2, 14, 15, 18), (16, 14, 29, 18), (2, 19, 29, 23), (2, 24, 29, 28)): bx(c, a, y0, b, y1, Q, 3); [c.r(k, y0 + 2, k + 1, y0 + 2, BRS[3]) for k in (((a + b) // 2,) if b - a < 20 else (8, 22))]
    P(c, [(15, 18), (19, 18), (20, 23), (22, 24), (17, 25)], CRM[4]); c.r(16, 20, 18, 20, RED[2]); bx(c, 0, 9, 31, 13, Q, 4); c.r(8, 9, 24, 13, OUT); c.r(9, 10, 23, 12, CRM[4]); [c.px(x, 12, CRM[1]) for x in range(9, 24, 2)]
    bx(c, 2, 3, 8, 10, BRS[:4], 2); c.r(4, 5, 6, 8, PAP[3]); c.r(5, 6, 6, 8, WAL[3]); bx(c, 18, 5, 23, 11, BL5, 3); [ov(c, x, y, 1.5, 1.5, R, 3) for (x, y, R) in ((17, 3, PLU), (24, 3, PLU), (21, 1, MUS), (21, 4, RED))]; return c


def p_seedcab():
    c = C32(); Q = OAK; bx(c, 2, 7, 29, 30, Q, 2)
    for r in range(4):
        for i in range(4): x, y = 3 + i * 6 + i // 2, 9 + r * 5; bx(c, x, y, x + 6, y + 5, Q, 3); c.r(x + 1, y + 1, x + 5, y + 3, PAP[3]); c.r(x + 2, y + 2, x + 4, y + 3, up((RED, MUS, GRN, PLU, BL5)[(r * 3 + i * 2) % 5], 3)); c.px(x + 3, y + 1, LEF[2])
    bx(c, 0, 29, 31, 31, Q, 3); bx(c, 0, 5, 31, 9, Q, 4); c.r(10, 16, 21, 25, OUT); c.r(11, 17, 13, 20, PAP[4]); c.r(14, 16, 16, 20, RED[3]); c.r(17, 17, 20, 20, MUS[3]); c.r(14, 17, 14, 20, OUT); c.r(17, 17, 17, 20, OUT); bx(c, 9, 19, 22, 26, Q, 4); c.r(12, 21, 19, 23, PAP[4]); c.r(15, 21, 16, 23, F2.ORG[2]); c.r(14, 25, 17, 25, BRS[3])
    c.r(22, 1, 27, 5, OUT); c.r(23, 3, 26, 4, TER[3]); c.r(24, 0, 25, 2, LEF[3]); c.r(9, 1, 10, 5, OUT); c.r(3, 1, 16, 1, OUT); c.r(3, 0, 16, 0, BRS[3]); [(c.r(x, 2, x + 4, 3, OUT), c.r(x + 1, 2, x + 3, 2, BRS[3])) for x in (1, 14)]; c.r(7, 4, 12, 4, BRS[2]); return c


def lampic():
    c = Cv(20, 36); oil(c, 9, 33); return c


PIC = {'bench_lamp': p_lamp, 'bench_farm': p_farm, 'bench_forge': p_forge, 'bench_sew': p_sew, 'bench_brew': p_brew, 'bench_press': p_press, 'bench_still': p_still, 'bench_butcher': p_butcher, 'keg': lambda: fit(F2.keg()), 'cider': lambda: fit(F2.cider()), 'cask': lambda: fit(F2.cask(32, 11)),
       'shelf': p_shelf, 'rug': lambda: fit(F2.rug(16, 10)), 'pumpkin': lambda: fit(F2.pumpkin()), 'crates': p_crates, 'chess': p_chess, 'globe': p_globe, 'cradle': p_cradle, 'larder': p_larder, 'dresser': p_dresser, 'seedcab': p_seedcab, 'chest': lambda: fit(F2.chest(32)), 'bigchest': lambda: fit(F2.chest(32, True)),
       'oillamp': lambda: fit(lampic()), 'walllamp': lambda: fit(S2.walllamp()), 'post': lambda: fit(S2.post(32)), 'candles': lambda: fit(S2.candles(32)), 'bell': lambda: fit(S2.bell()), 'chimes': lambda: fit(S2.chimes(32)), 'rattle': lambda: fit(S2.rattle(32)), 'curtains': lambda: fit(S2.curtains(32, 31)), 'shutters': lambda: fit(S2.shutters(32, 31)), 'mcloth': lambda: fit(S2.mcloth())}


def pic(n):
    """its line closed inside the cell: a drawing's edge that is not dark gets the line on its own last pixel's neighbour, if there is room"""
    c = PIC[n](); no = (c.a[..., :3] == np.array(K.C.Y.rgb(OUT))).all(-1)
    for q in BARE: no |= (c.a[..., :3].astype(int) == np.array(q)).all(-1)
    b = np.pad(c.m & ~no, 1); c.on((b[:-2, 1:-1] | b[2:, 1:-1] | b[1:-1, :-2] | b[1:-1, 2:]) & ~c.m, OUT); return c


if __name__ == '__main__':
    from PIL import Image
    import pics; L = [to_im(pic(n)) for n in PIC] + [to_im(pics.pic(n)) for n in ('bench_furn', 'chair_S')]; k = 4; S_ = Image.new('RGB', (9 * 34 * k, 4 * 34 * k + 40), (226, 204, 156))
    for i, im in enumerate(L): q = im.resize((32 * k, 32 * k), 0); S_.paste(q, (i % 9 * 34 * k, i // 9 * 34 * k), q); S_.paste(im, (i * 34, 4 * 34 * k + 4), im)
    S_.save(sys.argv[1])
