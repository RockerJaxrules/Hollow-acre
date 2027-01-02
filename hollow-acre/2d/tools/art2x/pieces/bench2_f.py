"""bench2_f.py: the other eight benches of the farm. Each one's trade must be plain at 1x from its outline alone."""
from base2 import *


def bench_lamp(lit=False):
    """Agnes's trade: dipped candles hang by their wicks from a rack, a brass lamp stands finished in the middle, the oil can by it, bare chimneys; red oil tin under. Canvas 92 x 92, foot (45, 86)"""
    w, h, F, Q = 92, 92, 86, CHR; c = Cv(w, h)
    for x in (16, 69): bx(c, x, 58, x + 5, F - 7, Q, 1)
    c.r(12, 62, 78, 72, DK)
    for x in (12, 74): bx(c, x, 7, x + 4, 49, Q, 3, v=1)                                                  # the rack
    bx(c, 7, 4, 83, 9, Q, 4, 5); c.r(8, 8, 82, 8, Q[2])
    for (x, l, R) in ((20, 19, CRM), (26, 21, CRM), (32, 17, RED), (54, 20, CRM), (60, 22, CRM), (66, 18, MUS)):
        c.r(x + 1, 10, x + 1, 13, CRM[2]); c.r(x - 1, 13, x + 3, 14 + l, OUT); c.r(x, 14, x + 2, 13 + l, up(R, 3)); c.r(x, 14, x, 13 + l, up(R, 4)); c.r(x + 2, 15, x + 2, 13 + l, up(R, 1 if R is not CRM else 2)); clr(c, (x - 1, 13, x - 1, 13), (x + 3, 13, x + 3, 13)); c.px(x + 1, 13, CRM[2])
    for x in (40, 48): c.r(x, 10, x, 14, CRM[2]); c.px(x, 15, OUT)
    leg(c, 9, 60, 7, F, Q); leg(c, 74, 60, 7, F, Q); bx(c, 7, 74, 83, 79, Q, 3, 4)                           # legs, shelf
    bx(c, 22, 63, 34, 75, RED, 2); c.r(23, 67, 33, 71, PAP[3]); c.grid(26, 67, '.a..\naba.\nabba\n.aa.', {'a': FIR[1], 'b': FIR[3]}); c.r(24, 61, 27, 63, OUT); c.r(25, 62, 26, 62, STL[4])
    bx(c, 44, 67, 68, 75, PIN, 3); c.r(45, 65, 67, 67, OUT)
    for x in range(46, 67, 3): c.r(x, 65, x + 1, 67, CRM[4]); c.px(x + 1, 67, CRM[2])
    slab(c, 13, 77, 46, 57, 7, 7, Q); bx(c, 36, 58, 54, 63, Q, 4); c.r(43, 60, 47, 61, OUT); c.r(44, 60, 46, 60, BRS[3])
    j = P(c, [(18, 45), (27, 45), (30, 54), (15, 54)], COP[2]); c.r(16, 52, 29, 53, COP[1], j); bar(c, (19, 46), (17, 53), 1, COP[4]); c.r(20, 42, 25, 45, OUT); c.r(21, 43, 24, 45, COP[4]); bar(c, (28, 49), (36, 40), 1, COP[3]); c.on(ell(w, h, 13.5, 49, 3.4, 3.6) & ~ell(w, h, 13.5, 49, 1.4, 1.6), OUT)  # the can
    oil(c, 45, 54, lit)
    for (x, t) in ((58, 35), (65, 39)):                                                                    # bare chimneys
        k = poly(w, h, [(x + 1, t), (x + 5, t), (x + 5, t + 6), (x + 7, t + 10), (x + 5, 52), (x + 1, 52), (x - 1, t + 10), (x + 1, t + 6)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, GLA[1]); c.r(x + 1, t + 2, x + 2, 50, GLA[2], i); c.r(x + 2, t, x + 4, t, GLA[0])
    bx(c, 73, 43, 81, 54, MUS, 3); c.r(74, 44, 80, 46, GLA[2]); c.r(75, 41, 79, 43, OUT); c.r(76, 42, 78, 42, OAK[3])                  # a jar of oil
    return c


def can(c, x, y, Q=STL):
    """the watering can, its foot on y, spout to the right"""
    bar(c, (x + 13, y - 4), (x + 21, y - 13), 2, Q[3], Q[4]); P(c, [(x + 18, y - 16), (x + 21, y - 18), (x + 25, y - 12), (x + 22, y - 11)], Q[4]); k = ell(c.w, c.h, x + 3, y - 10, 7.6, 7.6) & ~ell(c.w, c.h, x + 3, y - 10, 5.2, 5.2) & (grid(c.w, c.h)[1] < x + 7); c.on(k, OUT); c.on(k & ~edge(k), Q[3])
    j = P(c, [(x + 2, y - 12), (x + 13, y - 12), (x + 14, y), (x + 1, y)], Q[3]); c.r(x + 3, y - 11, x + 4, y - 1, Q[5], j); c.r(x + 11, y - 11, x + 13, y - 1, Q[2], j); c.r(x + 2, y - 5, x + 13, y - 5, Q[2], j); c.r(x + 2, y - 12, x + 9, y - 12, Q[1])


def bench_farm():
    """the potting bench, shutter green, worn to the pine at its edge: clay pots with what came up, a tray of seedlings, the can; seed sack and carrots under. Canvas 98 x 90, foot (48, 84)"""
    w, h, F, Q = 98, 90, 84, GRN; c = Cv(w, h)
    for x in (17, 74): bx(c, x, 58, x + 5, F - 7, Q, 1)
    c.r(12, 62, 84, 72, DK)
    for (y, q) in ((25, 2), (35, 1)): bx(c, 11, y, 85, y + 10, Q, q, 7)
    bx(c, 7, 20, 89, 25, Q, 3, 3); c.r(8, 24, 88, 24, Q[1])
    for (x, a, b, p) in ((12, 9, 9, 1), (25, 11, 9, 2), (39, 8, 8, 0), (62, 9, 9, 3), (75, 10, 9, 2)): pot(c, x, 20, a, b, p)
    c.r(38, 10, 48, 13, OUT); c.r(39, 11, 47, 12, TER[3]); c.r(39, 11, 43, 11, TER[4])                          # one in another
    c.r(22, 27, 24, 33, OUT); c.r(23, 28, 23, 32, RED[3]); c.grid(20, 33, 'OOOOOOO\nOwssszO\nOwssszO\n.OwszO.\n.OwszO.\n..OsO..\n...O...', {'O': OUT, 'w': STL[5], 's': STL[3], 'z': STL[1]})   # the trowel
    for (x, R, y) in ((36, TER, 28), (45, GRP, 29), (54, MUS, 28)): bx(c, x, y, x + 7, y + 10, PAP, 3); c.r(x + 2, y + 4, x + 5, y + 7, up(R, 2)); c.r(x + 2, y + 4, x + 2, y + 6, up(R, 3)); c.r(x + 3, y + 2, x + 4, y + 3, LEF[2])
    leg(c, 8, 60, 7, F, Q, 2); leg(c, 80, 60, 7, F, Q, 2); bx(c, 6, 74, 89, 79, Q, 2, 4)
    k = ell(w, h, 27, 71, 11, 7) & (grid(w, h)[0] < 76); c.on(k | ell(w, h, 27, 64, 4, 3), OUT); j = (k | ell(w, h, 27, 64, 4, 3)) & ~edge(k | ell(w, h, 27, 64, 4, 3)); c.on(j, TAN[3]); c.on(j & (grid(w, h)[1] < 23), TAN[4]); c.on(j & (grid(w, h)[1] > 32), TAN[2]); c.r(24, 65, 30, 66, RED[1]); c.r(25, 70, 29, 73, LEF[1]); c.px(27, 69, LEF[1])
    for x in range(48, 72, 5): bar(c, (x + 2, 66), (x + (x % 3) - 1, 61), 1, LEF[2], LEF[3]); c.r(x, 66, x + 4, 72, OUT); c.r(x + 1, 67, x + 3, 71, TER[3]); c.px(x + 1, 68, MUS[4]); c.px(x + 3, 70, TER[2])
    bx(c, 45, 69, 73, 75, PIN, 3, 2)
    slab(c, 11, 85, 45, 57, 7, 7, Q, 3); 
    for (a, b) in ((14, 23), (40, 46), (62, 77)): c.r(a, 57, b, 57, PIN[4]); c.r(a + 2, 58, b - 3, 58, PIN[3])                      # worn
    bx(c, 12, 46, 43, 55, PIN, 3); c.r(14, 47, 41, 51, '#3a2418')                                             # the tray
    for x in range(15, 42, 4):
        for (y, s) in ((47, 0), (50, 2)): c.r(x + s, y - 2, x + s, y, LEF[2]); c.px(x + s - 1, y - 3, LEF[4]); c.px(x + s + 1, y - 3, LEF[3])
    c.on(ell(w, h, 52, 53, 6, 2), '#3a2418'); can(c, 62, 55); return c


def bench_forge(lit=True):
    """a stone hearth breast high under a brick hood, the coals never quite out; the anvil on its stump, a bar on it still red, the hammer laid down. Canvas 104 x 106, foot (50, 98)"""
    w, h, F = 104, 106, 98; c = Cv(w, h); ys, xs = grid(w, h)
    c.r(9, 34, 60, 56, OUT); c.r(12, 36, 57, 55, '#1c1216'); lit and c.on(ell(w, h, 34, 54, 20, 15) & rect(w, h, 12, 38, 57, 55), '#4a1c1a')
    if lit:
        for (x, l, r) in ((22, 9, 3), (29, 15, 4), (37, 18, 5), (45, 11, 3)): flame(c, x, 53, l, r)
    for x in range(15, 55, 4): ov(c, x + 1, 54 + (x // 4) % 2, 2, 1.6, FIR if lit and (x // 4) % 3 else IRN, 1 if lit else 1)
    for x in (6, 57): bricks(c, x, 36, x + 7, 55, seed=x)
    k = poly(w, h, [(3, 40), (67, 40), (49, 15), (21, 15)]); t = Cv(w, h); bricks(t, 0, 12, 70, 42, seed=5); c.a[k] = t.a[k]; c.on(edge(k), OUT); c.on(k & ~edge(k) & (xs < 3 + (40 - ys) * .72 + 3), BRK[5]); c.on(k & ~edge(k) & (xs > 64 - (40 - ys) * .72), BRK[1])
    bricks(c, 23, 3, 47, 16, seed=3); bx(c, 20, 1, 50, 5, STN, 3); bx(c, 1, 37, 69, 43, OLD, 2, 4); bar(c, (12, 44), (12, 47), 1, IRN[4])
    bricks(c, 6, 60, 64, F, STN, 8, 13, 2); bx(c, 2, 54, 68, 61, STN, 3, 4); c.r(3, 55, 66, 55, STN[5]); j = arch(c, 25, 74, 45, F); lit and c.on(j & (ys > 90), FIR[0]); lit and c.on(j & (ys > 94), FIR[2])
    for (x, y) in ((28, 95), (34, 93), (40, 95)): ov(c, x, y, 2.4, 2, IRN, 1)
    bar(c, (13, 45), (11, 60), 1, IRN[4]); bar(c, (16, 45), (19, 60), 1, IRN[3]); disc(c, 14.5, 51, 1, 1, IRN[4])                     # tongs on the hood
    j = P(c, [(74, 78), (94, 78), (97, F), (71, F)], OAK[2]); c.r(73, 79, 76, F - 1, OAK[4], j); c.r(92, 79, 95, F - 1, OAK[1], j); lines(c, None, OAK[1], ((80, 80, 84), (80, 80, 85), (80, 80, 86), (86, 86, 90), (86, 86, 91), (83, 83, 93))); c.r(72, 84, 95, 87, OUT); c.r(73, 85, 95, 86, IRN[3]); c.on(ell(w, h, 84, 78, 10.5, 3), OUT); c.on(ell(w, h, 84, 78, 9.4, 2), OAK[4])
    j = P(c, [(73, 79), (76, 74), (79, 72), (79, 70), (90, 70), (90, 72), (93, 74), (96, 79)], IRN[2]); c.r(76, 74, 80, 78, IRN[3], j)
    j = P(c, [(60, 62), (70, 60), (98, 60), (98, 69), (90, 72), (78, 72), (72, 68), (66, 66)], IRN[3]); c.on(j & (ys < 63), STL[4]); c.r(68, 61, 97, 61, STL[5], j); c.on(j & (ys > 68), IRN[1])
    lit and (c.r(72, 58, 90, 60, OUT), c.r(73, 59, 89, 59, FIR[2]), c.r(80, 59, 89, 59, FIR[4])); bar(c, (86, 57), (102, 49), 1, OAK[4]); P(c, [(80, 54), (87, 51), (90, 57), (83, 60)], STL[2]); c.r(82, 55, 86, 55, STL[4]); return c


def bench_sew():
    """the treadle machine, black with its gold lines, Iris's blue cloth half through it; the form beside it wears a dress still in pins. Canvas 100 x 88, foot (40, 80)"""
    w, h, F, Q = 100, 88, 80, OAK; c = Cv(w, h); ys, xs = grid(w, h)
    bar(c, (84, 56), (84, F - 4), 2, OAK[3], OAK[5]); bar(c, (83, F - 5), (75, F), 1, OAK[4]); bar(c, (86, F - 5), (94, F), 1, OAK[2]); bar(c, (84, 9), (84, 14), 2, OAK[4]); disc(c, 85, 7, 2.4, 2.4, OAK[4])  # the form
    j = P(c, [(80, 13), (90, 13), (96, 18), (95, 28), (92, 34), (99, 60), (71, 60), (78, 34), (75, 28), (74, 18)], PLU[3]); c.on(j & (xs < 79), PLU[4]); c.on(j & (xs > 90), PLU[2]); c.on(j & (ys > 34) & ((xs - 84) * 10 // (ys + 1) % 2 == 0) & (xs > 78), PLU[2]); c.r(76, 33, 93, 35, MUS[3], j); c.r(72, 57, 98, 58, PLU[4], j); bar(c, (81, 14), (80, 32), 1, MUS[4]); bar(c, (90, 14), (91, 26), 1, MUS[4])
    for (x, y) in ((86, 20), (86, 26), (87, 42), (83, 50)): c.px(x, y, PAP[4])
    c.r(12, 57, 64, 66, DK)                                                                                # iron frame, treadle, wheel
    for (a, b) in (((10, 57), (16, F)), ((22, 57), (12, F)), ((62, 57), (56, F)), ((50, 57), (62, F))): bar(c, a, b, 2, IRN[2], IRN[4])
    c.on(ell(w, h, 46, 67, 10, 10) & ~ell(w, h, 46, 67, 6.6, 6.6), OUT); c.on(ell(w, h, 46, 67, 9, 9) & ~ell(w, h, 46, 67, 7.6, 7.6), IRN[4]); bar(c, (46, 58), (46, 76), 0, IRN[3]); bx(c, 20, 72, 50, 78, IRN, 3)
    for x in range(23, 49, 4): c.r(x, 74, x + 1, 76, IRN[1])
    bx(c, 8, F - 2, 18, F + 1, IRN, 3); bx(c, 54, F - 2, 66, F + 1, IRN, 3)
    slab(c, 9, 66, 42, 52, 6, 7, Q); bx(c, 54, 53, 69, 59, Q, 4); c.r(60, 55, 64, 56, OUT); c.r(61, 55, 63, 55, BRS[3])
    B5 = BL5; j = P(c, [(8, 44), (36, 42), (38, 48), (32, 53), (31, 72), (26, 69), (20, 73), (14, 70), (8, 73), (6, 54)], B5[2]); c.on(j & (ys < 47), B5[3])                      # the cloth
    for (x, a, b, q) in ((12, 53, 70, 1), (13, 53, 69, 3), (20, 54, 71, 1), (21, 54, 70, 3), (27, 53, 68, 1), (28, 53, 68, 3)): c.r(x, a, x, b, B5[q], j)
    for x in range(10, 36, 3): c.px(x, 49, PAP[4])
    I = ['#120f16', '#1d1922', '#2e2933', '#4a4450', '#84808a', '#c8c8cc']; bx(c, 26, 41, 62, 47, I, 2); c.r(28, 44, 60, 44, BRS[2])                                          # the machine
    j = P(c, [(29, 24), (33, 20), (56, 20), (60, 24), (60, 42), (50, 42), (49, 33), (46, 31), (37, 31), (36, 38), (30, 38)], I[2]); c.on(j & (ys < 23), I[4]); c.on(j & (xs < 32), I[3]); c.on(j & (xs > 57), I[1]); c.r(36, 26, 48, 26, BRS[2]); c.r(36, 27, 37, 28, BRS[3]); c.r(47, 25, 48, 28, BRS[3]); c.r(53, 28, 56, 37, BRS[2], j); c.r(54, 29, 55, 36, I[2], j)
    c.r(32, 38, 34, 43, OUT); c.r(33, 38, 33, 43, STL[5]); ov(c, 64, 29, 3.4, 6.4, IRN, 3); c.r(63, 27, 65, 31, OUT); c.px(64, 29, BRS[3])
    for (x, y, R) in ((40, 20, RED), (47, 20, GRN)): c.r(x, y - 8, x + 5, y, OUT); c.r(x + 1, y - 7, x + 4, y - 7, PIN[4]); c.r(x + 1, y - 6, x + 4, y - 2, up(R, 3)); c.r(x + 3, y - 6, x + 4, y - 2, up(R, 2)); c.r(x + 1, y - 1, x + 4, y - 1, PIN[3])
    return c


def bench_brew(lit=True):
    """a copper kettle wide as a wash tub, foam to its rim, the mash paddle standing in it; a sack of barley open beside it, hops over the edge. Canvas 98 x 92, foot (40, 86)"""
    w, h, F = 98, 92, 86; c = Cv(w, h); ys, xs = grid(w, h)
    bricks(c, 9, 60, 63, F, seed=8); bx(c, 5, 57, 67, 62, STN, 3); j = arch(c, 25, 68, 47, F); c.r(26, F - 2, 46, F - 1, FIR[0], j)
    if lit:
        for (x, l) in ((30, 9), (36, 13), (42, 8)): flame(c, x, F - 2, l, 3)
    bar(c, (27, F - 2), (45, F - 3), 1, OAK[2]); j = P(c, [(5, 28), (67, 28), (67, 42), (62, 53), (52, 60), (20, 60), (10, 53), (5, 42)], COP[3]); t = (xs - 5) / 62 + (ys - 28) / 90   # the kettle
    for (a, q) in ((0, 4), (.08, 5), (.16, 4), (.34, 3), (.62, 2), (.86, 1)): c.on(j & (t >= a), COP[q])
    c.on(j & (ys > 55), COP[1]); c.r(6, 45, 66, 45, COP[1], j); c.r(6, 46, 66, 46, COP[4], j & (t < .7))
    for x in range(8, 66, 5): c.px(x, 43, COP[5] if x < 30 else COP[3]); c.px(x, 44, COP[0])
    c.on(ell(w, h, 36, 28, 33, 8), OUT); c.on(ell(w, h, 36, 28, 32, 7), COP[4]); c.on(ell(w, h, 36, 28, 32, 7) & (xs > 44), COP[2]); c.on(ell(w, h, 36, 28.5, 29, 5.2), OUT); c.on(ell(w, h, 36, 29, 28, 4.4), MUS[2])
    for (x, y, r) in ((16, 28, 4), (24, 26, 5), (25, 30, 4), (33, 28, 5), (43, 26, 4), (50, 29, 5), (57, 28, 4), (41, 31, 4)): k = ell(w, h, x, y, r, 2.6); c.on(k, CRM[3]); c.on(k & (ys < y), CRM[4]); c.on(k & (ys > y + 1), CRM[1])
    for x in (2, 66): c.on(ell(w, h, x + 2, 40, 4.4, 5.4) & ~ell(w, h, x + 2, 40, 1.8, 2.8), OUT); c.on(ell(w, h, x + 2, 40, 3.4, 4.4) & ~ell(w, h, x + 2, 40, 2.6, 3.6), BRS[3])
    bar(c, (46, 28), (59, 5), 3, OAK[3], OAK[5], OAK[2]); P(c, [(56, 8), (59, 1), (67, 4), (64, 11)], OAK[4]); c.r(43, 28, 52, 29, CRM[4])                                        # the paddle
    k = ell(w, h, 80, 74, 13, 13) & (ys < F + 1) | rect(w, h, 70, 60, 91, 72); c.on(k, OUT); j = k & ~edge(k); c.on(j, TAN[3]); c.on(j & (xs < 73), TAN[4]); c.on(j & (xs > 87), TAN[1]); c.on(j & (xs > 84) & (xs < 88), TAN[2]); c.r(76, 73, 85, 74, BL5[1]); c.r(76, 76, 85, 77, BL5[1])     # barley
    c.on(ell(w, h, 80.5, 60, 13, 5), OUT); c.on(ell(w, h, 80.5, 60, 12, 4), TAN[4]); c.on(ell(w, h, 80.5, 59.5, 10, 3.4), MUS[3]); 
    for i in range(16): c.px(72 + (i * 7) % 18, 57 + (i * 3) % 5, MUS[4 if i % 2 else 1])
    for (x, y) in ((88, 62), (92, 68), (86, 69), (91, 75)): ov(c, x, y, 2.4, 3.2, LEF, 2); c.r(x - 1, y, x + 1, y, LEF[1])
    return c


def bench_press():
    """the screw comes down between two posts; the slatted basket is full, the juice runs off the lip into a pail. Canvas 84 x 98, foot (38, 90)"""
    w, h, F, Q = 84, 98, 90, OLD; c = Cv(w, h); ys, xs = grid(w, h); W_ = K.OAKS
    c.r(18, 28, 58, 78, '#00000000') if False else None
    for x in (7, 60): bx(c, x, 24, x + 8, 82, W_, 3, 5, v=1)
    c.on(ell(w, h, 38, 54, 18, 8), OUT)
    for (i, (x, y)) in enumerate([(20 + (a * 5 + b * 2) % 37, 46 + b * 3) for b in range(4) for a in range(7)]): ov(c, x, y, 1.9, 1.9, GRP, 2 + (i % 5 == 0))
    j = P(c, [(18, 54), (58, 54), (57, 78), (19, 78)], GRP[0])
    for x in range(19, 57, 5): c.r(x - 1, 54, x + 4, 78, OUT); c.r(x, 55, x + 2, 77, W_[4 if x < 30 else 3 if x < 48 else 2]); c.r(x, 55, x, 77, W_[5 if x < 40 else 4]); c.r(x + 3, 55, x + 3, 77, GRP[2]); c.r(x, 73 - x % 4, x + 2, 77, GRP[1] if x % 2 else GRP[2])
    for y in (58, 70): bx(c, 17, y, 59, y + 4, IRN, 3); c.r(18, y + 1, 34, y + 1, STL[4])
    bx(c, 25, 43, 51, 49, W_, 3, 3); bx(c, 29, 39, 47, 45, W_, 4)
    bx(c, 3, 14, 73, 25, W_, 3, 9); c.r(4, 23, 72, 23, W_[2]); bx(c, 28, 12, 48, 27, IRN, 2)
    c.r(33, 3, 43, 41, OUT); c.r(34, 3, 42, 40, STL[3])                                                     # the screw
    for y in range(4, 41, 3): c.r(34, y, 42, y, STL[1]); c.r(34, y + 1, 36, y + 1, STL[5]); c.r(41, y + 1, 42, y + 2, STL[2])
    bx(c, 28, 14, 48, 24, IRN, 3); c.px(31, 17, IRN[5]); c.px(45, 17, IRN[5]); c.px(31, 21, IRN[5]); c.px(45, 21, IRN[5])
    bx(c, 10, 2, 66, 7, IRN, 3); c.r(11, 3, 64, 3, STL[4]); bx(c, 7, 1, 17, 8, OAK, 4); bx(c, 59, 1, 69, 8, OAK, 3); ov(c, 38, 4, 4, 3, IRN, 3)
    bx(c, 12, 77, 64, 83, W_, 4, 4); c.r(20, 79, 58, 80, GRP[2]); c.r(20, 79, 40, 79, GRP[3]); bx(c, 2, 82, 74, F, W_, 2, 8)
    P(c, [(60, 78), (70, 80), (70, 84), (60, 84)], W_[4]); c.r(62, 80, 69, 81, GRP[3]); c.r(69, 80, 71, 88, GRP[2]); c.r(69, 81, 69, 88, GRP[4])                                    # lip, juice, pail
    j = P(c, [(61, 86), (81, 86), (79, 97), (63, 97)], STL[2]); c.r(63, 87, 65, 96, STL[4], j); c.r(76, 87, 80, 96, STL[1], j); c.on(ell(w, h, 71, 86, 10.5, 3.4), OUT); c.on(ell(w, h, 71, 86, 9.4, 2.4), STL[4]); c.on(ell(w, h, 71, 86.4, 8, 1.6), GRP[2]); c.r(69, 80, 71, 86, GRP[2]); c.r(69, 82, 69, 86, GRP[4])
    for (x, y) in ((4, 91), (8, 93), (13, 92)): ov(c, x, y, 1.9, 1.9, GRP, 2)
    return c


def bench_still(lit=True):
    """a copper pot round as an onion on its brick stove, the swan's neck over to the worm tub, a jug under the tap. Canvas 104 x 96, foot (50, 88)"""
    w, h, F = 104, 96, 88; c = Cv(w, h); ys, xs = grid(w, h)
    bricks(c, 6, 63, 48, F, seed=4); bx(c, 3, 60, 51, 65, STN, 3); arch(c, 18, 70, 36, F)
    if lit:
        for (x, l) in ((23, 8), (28, 12), (32, 7)): flame(c, x, F - 1, l, 2)
    pts = [(27, 15), (33, 9), (42, 7), (52, 9), (62, 15), (70, 24), (75, 34), (77, 44)]                      # the neck
    for r, q in ((3.6, None), (2.5, 3), (1.2, 4)):
        for (a, b) in zip(pts, pts[1:]):
            for i in range(13): t = i / 12; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; s = 1 - .25 * (x - 27) / 50; o = 0 if q != 4 else -.9; c.on(ell(w, h, x + o, y + o, r * s, r * s), OUT if q is None else COP[q])
    ov(c, 27, 46, 21, 16, COP, 3); c.on(ell(w, h, 27, 46, 21, 16) & (ys > 57), COP[1]); ov(c, 27, 23, 10, 8.4, COP, 3); P(c, [(20, 28), (34, 28), (37, 33), (17, 33)], COP[2]); c.r(19, 31, 35, 31, COP[4]); c.on(ell(w, h, 18, 39, 4, 5), COP[5]); c.r(8, 47, 46, 47, COP[1]); c.r(8, 48, 34, 48, COP[4])
    for x in range(10, 46, 5): c.px(x, 45, COP[0])
    disc(c, 37, 41, 4, 4, PAP[4]); c.on(ell(w, h, 37, 41, 4.4, 4.4) & ~ell(w, h, 37, 41, 3, 3), BRS[3]); bar(c, (37, 41), (39, 39), 0, RED[2])                                 # its gauge
    k = poly(w, h, [(61, 42), (97, 42), (100, 64), (97, F), (61, F), (58, 64)]); staves(c, k, OAK, 7, 0, 58, 100)
    for y in (50, 78): c.r(58, y, 100, y + 4, OUT, k); c.r(59, y + 1, 99, y + 3, IRN[3], k & ~edge(k)); c.r(60, y + 1, 74, y + 1, IRN[5], k & ~edge(k))
    c.on(ell(w, h, 79, 42, 19, 6), OUT); c.on(ell(w, h, 79, 42, 18, 5), OAK[4]); c.on(ell(w, h, 79, 42.4, 15.6, 3.8), BL5[1]); c.on(ell(w, h, 79, 42.6, 11, 2.6), COP[3]); c.on(ell(w, h, 79, 42.8, 9, 1.6), BL5[1]); c.r(86, 41, 92, 41, BL5[3]); bar(c, (76, 34), (77, 43), 2, COP[3], COP[4])
    bar(c, (50, 70), (60, 70), 2, COP[3], COP[4]); c.r(49, 70, 52, 73, OUT); c.r(50, 71, 51, 74, COP[3]); c.r(50, 75, 50, 76, '#dff0f4')                                            # tap, jug
    k = poly(w, h, [(48, 76), (54, 76), (54, 79), (58, 83), (58, 94), (44, 94), (44, 83), (48, 79)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, GLA[1]); c.on(i & (ys > 85), MUS[3]); c.on(i & (xs < 47), GLA[2]); c.r(45, 86, 46, 92, MUS[4], i); return c


def ham(c, x, y):
    j = P(c, [(x + 4, y), (x + 7, y), (x + 8, y + 6), (x + 13, y + 11), (x + 14, y + 18), (x + 10, y + 23), (x + 3, y + 23), (x, y + 18), (x, y + 11), (x + 3, y + 6)], MEA[2]); ys, xs = grid(c.w, c.h); c.on(j & (xs < x + 4) & (ys > y + 6), MEA[3]); c.on(j & (xs > x + 10), MEA[1]); c.on(j & (ys < y + 5), MEA[4]); c.r(x + 3, y + 14, x + 7, y + 20, MEA[4], j); c.r(x + 4, y + 15, x + 6, y + 18, MEA[3], j)


def bench_butcher(back=False):
    """a block of end grain two hands thick, dished with years; the cleaver stands in it, chops beside it; ham and sausages on the rail. Canvas 92 x 90, foot (45, 84)"""
    w, h, F, Q = 92, 90, 84, BEE; c = Cv(w, h); ys, xs = grid(w, h)
    for x in (10, 77): bx(c, x, 6, x + 4, 46, IRN, 3, v=1)
    bx(c, 7, 4, 84, 8, IRN, 3); c.r(8, 5, 82, 5, IRN[5])
    c.r(64 if back else 24, 8, 64 if back else 24, 11, OUT)
    ham(c, 58 if back else 18, 11); g_ = 18 if back else 0
    for (x, n) in ((40, 4), (46, 3), (52, 2), (58, 2)):                                                      # sausages, link under link
        x -= g_; c.r(x, 8, x, 12, OUT)
        for i in range(n): ov(c, x, 14 + i * 6, 1.7, 2.3, MEA, 2); c.px(x, 17 + i * 6, OUT)
    ov(c, 72, 14, 2, 2.4, CRM, 3); ov(c, 71, 19, 2.6, 2.6, CRM, 3); ov(c, 74, 23, 2.6, 2.6, CRM, 3); ov(c, 71, 27, 2.6, 2.6, CRM, 3)                                          # garlic
    for x in (18, 68): bx(c, x, 66, x + 7, F - 6, Q, 1)
    leg(c, 8, 68, 11, F, Q); leg(c, 72, 68, 11, F, Q); bx(c, 20, 73, 71, 78, Q, 2, 3)
    j = P(c, [(12, 38), (79, 38), (86, 52), (5, 52)], Q[4]); 
    for iy, y in enumerate(range(39, 52, 4)):                                                             # end grain, set like tiles
        for ix, x in enumerate(range(3, 90, 8)): (ix + iy) % 2 and c.r(x + iy % 2 * 3, y, x + 6 + iy % 2 * 3, y + 3, Q[3], j)
    c.on(j & (ys == 39), Q[5]); c.on(ell(w, h, 52, 46, 14, 4) & j, Q[3]); lines(c, j, Q[2], ((44, 50, 46), (55, 60, 48), (47, 52, 48)))
    bx(c, 5, 51, 86, 69, Q, 3)
    for i, x in enumerate(range(14, 84, 9)): c.r(x, 53, x, 67, Q[2]); c.r(x + 1, 53, x + 1, 67, Q[4]); c.r(x + 4, 56 + i % 3 * 2, x + 4, 62 + i % 3, Q[2])
    bx(c, 4, 62, 87, 66, IRN, 3); c.r(5, 63, 40, 63, IRN[5])
    o = c; c = Cv(w, h) if back else c; j = P(c, [(50, 27), (70, 23), (73, 37), (52, 45)], STL[3]); c.on(j & (ys < 29 - (xs - 50) // 6 + 2), STL[4]); c.on(edge(j) & (ys > 36), STL[5]); disc(c, 67, 27.5, 1, 1, OUT, None); bar(c, (71, 24), (83, 18), 3, CHR[2], CHR[4], CHR[1]); c.px(75, 24, BRS[3]); c.px(80, 21, BRS[3]); c.r(50, 45, 60, 45, Q[1])  # the cleaver
    if back: c.a[:] = c.a[:, ::-1].copy(); o.over(c, 0, 0); c = o
    if back: return c
    for (x, y) in ((16, 45), (27, 47)):                                                                   # two chops
        k = ell(w, h, x, y, 6.5, 4.6); c.on(k, OUT); c.on(k & ~edge(k), MEA[4]); c.on(ell(w, h, x + .6, y + .3, 4, 2.6), MEA[2]); c.r(x - 1, y - 1, x + 1, y - 1, MEA[3]); c.r(x - 7, y - 2, x - 4, y, OUT); c.r(x - 6, y - 1, x - 4, y - 1, PAP[4])
    j = P(c, [(30, 52), (46, 52), (47, 72), (39, 74), (29, 72)], PAP[3])                                   # his cloth
    for x in (33, 38, 43): c.r(x, 53, x, 72, BL5[2], j)
    c.r(29, 69, 46, 69, BL5[2], j); return c


def farm_N():
    """the potting bench from behind: two battens over the boards, the pots' backs. Foot (48, 84)"""
    w, h, F, Q = 98, 90, 84, GRN; c = Cv(w, h); leg(c, 11, 70, 7, F, Q, 2); leg(c, 80, 70, 7, F, Q, 2); c.r(18, 70, 80, 78, DK); bx(c, 18, 75, 80, 80, Q, 1)
    for i, y in enumerate((25, 36, 47, 58)): bx(c, 9, y, 89, y + 12, Q, (2, 1, 2, 2)[i], 8)
    for x in (18, 72): bx(c, x, 26, x + 8, 71, Q, 3, 4, v=1); [c.px(x + 4, y, OUT) for y in (31, 42, 53, 64)]
    c.r(40, 60, 52, 60, PIN[3]); c.r(43, 61, 49, 61, PIN[2]); bx(c, 7, 20, 91, 25, Q, 3, 3); c.r(8, 24, 90, 24, Q[1])
    for (x, a, b, p) in ((14, 10, 9, 2), (27, 9, 9, 3), (51, 8, 8, 0), (62, 11, 9, 2), (77, 9, 9, 1)): pot(c, x, 20, a, b, p)
    return c


def farm_E():
    """from its side: the back at the left with its pots in a row, the top with tray and can. Canvas 56 x 118, foot (26, 110)"""
    w, h, F, Q = 56, 118, 110, GRN; c = Cv(w, h); leg(c, 38, 84, 7, F, Q, 2); c.r(14, 84, 40, 100, DK); bx(c, 10, 100, 44, 105, Q, 2)
    bx(c, 20, 88, 36, 100, TAN, 3); c.r(25, 86, 31, 88, OUT); c.r(26, 87, 30, 88, RED[2]); c.r(26, 92, 30, 96, LEF[1])
    j = P(c, [(13, 36), (47, 36), (47, 79), (13, 79)], Q[3]); c.r(14, 37, 46, 37, Q[4]); [c.r(x, 40 + x % 5, x, 74 - x % 7, Q[2]) for x in (20, 29, 38, 44)]; bx(c, 13, 78, 47, 86, Q, 2, 3); c.r(24, 79, 38, 79, PIN[4])
    bx(c, 20, 58, 37, 76, PIN, 3); c.r(22, 60, 35, 73, '#3a2418')
    for y in (62, 66, 70, 74):
        for x in (24, 29, 33): c.r(x, y - 2, x, y, LEF[2]); c.px(x - 1, y - 3, LEF[4]); c.px(x + 1, y - 3, LEF[3])
    can(c, 23, 52); bx(c, 5, 26, 13, F, Q, 2, 5, v=1); c.r(6, 60, 12, 61, Q[1]); bx(c, 2, 18, 17, 60, Q, 3); c.r(3, 57, 16, 59, Q[1])
    for (y, p) in ((27, 2), (41, 3), (55, 1)): pot(c, 5, y, 9, 9, p)
    return c


def forge_N():
    """its back: no door, the soot over the stones; the anvil on the other hand. Foot (54, 98)"""
    w, h, F = 104, 106, 98; c = Cv(w, h); ys, xs = grid(w, h); f = bench_forge(); a = Cv(w, h); a.a[56:99, 68:] = f.a[56:99, 68:]
    a.a[:, :] = a.a[:, ::-1].copy(); c.over(a, 0, 0); k = poly(w, h, [(36, 40), (100, 40), (82, 15), (54, 15)]); t = Cv(w, h); bricks(t, 30, 12, 103, 42, seed=15); c.a[k] = t.a[k]; c.on(edge(k), OUT); bricks(c, 40, 40, 97, 56, seed=16)
    bricks(c, 56, 3, 80, 16, seed=13); bx(c, 53, 1, 83, 5, STN, 3); bx(c, 34, 37, 102, 43, OLD, 2, 4); bricks(c, 39, 60, 97, F, STN, 8, 13, 12); bx(c, 35, 54, 101, 61, STN, 3, 4); c.r(36, 55, 99, 55, STN[5])
    c.on(ell(w, h, 68, 74, 12, 9) & (c.a[..., :3] == np.array(K.C.Y.rgb(STN[3]))).all(-1), STN[2]); return c


def forge_E():
    """from its side: the flue runs up the back, the fire shows at the front edge; the anvil before it. Canvas 78 x 112, foot (28, 100)"""
    w, h, F = 78, 112, 100; c = Cv(w, h); ys, xs = grid(w, h); c.r(40, 38, 52, 58, '#1c1216'); c.r(40, 38, 52, 38, OUT); [flame(c, x, 56, l, 3) for (x, l) in ((44, 13), (49, 9))]
    bricks(c, 6, 38, 42, 58, seed=21); k = poly(w, h, [(4, 40), (56, 40), (30, 14), (6, 14)]); t = Cv(w, h); bricks(t, 0, 10, 60, 42, seed=22); c.a[k] = t.a[k]; c.on(edge(k), OUT); c.on(k & ~edge(k) & (xs > 53 - (40 - ys) * .98), BRK[1])
    bricks(c, 7, 3, 29, 16, seed=23); bx(c, 4, 1, 32, 5, STN, 3); bx(c, 2, 38, 58, 44, OLD, 2, 4); bricks(c, 5, 62, 53, F, STN, 8, 13, 24); bx(c, 2, 56, 57, 63, STN, 3, 4); c.r(3, 57, 55, 57, STN[5])
    for x in (46, 50): ov(c, x, 56, 2, 1.5, FIR, 2)
    a = Cv(w, h); f = bench_forge(); a.a[60:110, 38:76] = f.a[49:99, 66:104]; c.over(a, 0, 0); return c


def butcher_E():
    """from its side: the end of the block, the rail end on with the ham before the rest. Canvas 60 x 116, foot (28, 108)"""
    w, h, F, Q = 60, 116, 108, BEE; c = Cv(w, h); ys, xs = grid(w, h); bx(c, 9, 8, 13, 60, IRN, 3, v=1); j = P(c, [(10, 34), (46, 34), (46, 76), (10, 76)], Q[4])
    for iy, y in enumerate(range(35, 76, 6)):
        for ix, x in enumerate(range(6, 48, 8)): (ix + iy) % 2 and c.r(x + iy % 2 * 3, y, x + 6 + iy % 2 * 3, y + 5, Q[3], j)
    c.on(ell(w, h, 30, 54, 9, 11) & j, Q[3]); lines(c, j, Q[2], ((26, 31, 52), (30, 36, 56), (25, 29, 60)))
    k = ell(w, h, 37, 68, 6.5, 5); c.on(k, OUT); c.on(k & ~edge(k), MEA[4]); c.on(ell(w, h, 37.6, 68.3, 4, 2.8), MEA[2]); c.r(36, 67, 38, 67, MEA[3])
    j = P(c, [(25, 26), (40, 20), (44, 33), (29, 42)], STL[3]); c.on(j & (ys < 27), STL[4]); c.on(edge(j) & (ys > 36), STL[5]); bar(c, (41, 21), (52, 15), 3, CHR[2], CHR[4], CHR[1])
    for x in (12, 36): leg(c, x, 90, 9, F, Q)
    c.r(21, 92, 36, 100, DK); bx(c, 20, 97, 37, 102, Q, 2); bx(c, 10, 75, 47, 92, Q, 3); [(c.r(x, 77, x, 90, Q[2]), c.r(x + 1, 77, x + 1, 90, Q[4])) for x in (19, 28, 37)]; bx(c, 9, 85, 48, 89, IRN, 3)
    j = P(c, [(44, 74), (51, 75), (52, 92), (45, 94)], PAP[3]); c.r(47, 76, 47, 92, BL5[2], j); c.r(50, 76, 50, 92, BL5[2], j)
    bx(c, 8, 4, 14, 74, IRN, 3, v=1); bx(c, 6, 2, 16, 7, IRN, 3); [ov(c, 5, y, 2.6, 2.6, MEA, 2) for y in (17, 22, 27)]; ham(c, 13, 12); return c


MAKE = {'farm_E': farm_E, 'farm_N': farm_N, 'forge_E': forge_E, 'forge_N': forge_N, 'butcher_E': butcher_E, 'butcher_N': lambda: bench_butcher(True), 'bench_lamp': bench_lamp, 'bench_farm': bench_farm, 'bench_forge': bench_forge, 'bench_sew': bench_sew, 'bench_brew': bench_brew, 'bench_press': bench_press, 'bench_still': bench_still, 'bench_butcher': bench_butcher}
LIT = {'bench_lamp_n': lambda: bench_lamp(True)}
FEET = {'farm_E': (26, 110), 'farm_N': (48, 84), 'forge_E': (28, 100), 'forge_N': (54, 98), 'butcher_E': (28, 108), 'butcher_N': (45, 84), 'bench_lamp': (45, 86), 'bench_farm': (48, 84), 'bench_forge': (50, 98), 'bench_sew': (40, 80), 'bench_brew': (40, 86), 'bench_press': (38, 90), 'bench_still': (50, 88), 'bench_butcher': (45, 84)}
closed(MAKE, FEET); closed(LIT, {})
