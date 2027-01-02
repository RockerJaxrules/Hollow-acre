"""bench_f.py: the two benches of the farm and what comes off the carpenter's: each its own drawing, its own wood, its own wear.
1 art px = 1 game px; light from the upper left. The picture in the list is the same drawing, taken down by pics.py."""
from base import *


# ---------------------------------------------------------------- the carpenter's bench
def bench_furn():
    """new beech, square legs. A planed board stands in the front vice; the plane is where it stopped, a long shaving still hanging out of it; the saw is
    stuck in the board that sticks out over the end. Canvas 98 x 80, foot (43, 71)"""
    w, h, F = 98, 80, 71
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (13, 63):                                                                                        # the far legs
        c.box(x, 50, x + 6, F - 7, BEE[1])
    c.r(12, 51, 70, 62, '#2a1a14')
    # what lies on the shelf: three lengths of pine, the glue pot
    c.r(9, 61, 73, 67, OUT); c.r(10, 62, 72, 63, BEE[3]); c.r(10, 64, 72, 66, BEE[1]); c.r(10, 62, 72, 62, BEE[4])
    for (x0, x1, y, q) in ((31, 62, 58, PIN), (33, 60, 55, CHR), (30, 57, 52, PIN)):
        c.r(x0, y, x1, y + 3, OUT); c.r(x0 + 1, y + 1, x1 - 1, y + 2, q[3]); c.r(x0 + 1, y + 1, x1 - 5, y + 1, q[4]); c.r(x1 - 3, y + 1, x1 - 1, y + 2, q[5]); c.px(x1 - 2, y + 2, q[2])
    c.r(20, 53, 28, 61, OUT); c.r(21, 54, 27, 60, IRN[2]); c.r(21, 54, 22, 60, IRN[4]); c.r(21, 54, 27, 54, '#d8a04c'); c.r(26, 55, 27, 60, IRN[1])
    # front legs
    for x in (8, 66):
        c.box(x, 49, x + 8, F, BEE[3]); c.r(x + 1, 50, x + 2, F - 1, BEE[5]); c.r(x + 7, 50, x + 7, F - 1, BEE[1]); c.r(x + 6, 50, x + 6, F - 1, BEE[2]); c.r(x + 1, F - 1, x + 7, F - 1, BEE[1]); c.r(x + 4, 56, x + 4, 63, BEE[2])
        c.r(x + 1, 50, x + 7, 52, BEE[1])
    # the slab
    j = P(c, [(10, 31), (72, 31), (78, 44), (4, 44)], BEE[4]); c.on(j & (ys == 32), BEE[5]); lines(c, j, BEE[3], ((12, 30, 35), (34, 70, 34), (9, 16, 39), (44, 74, 42), (20, 33, 41), (36, 47, 38)))
    c.r(4, 43, 78, 51, OUT); c.r(5, 44, 77, 50, BEE[3]); c.r(5, 44, 77, 44, BEE[5]); c.r(5, 49, 77, 50, BEE[2]); lines(c, None, BEE[2], ((34, 52, 47), (58, 73, 46), (36, 44, 45)))
    for x in (40, 50, 60):                                                                                   # dog holes, one with its dog up
        c.r(x, 46, x + 1, 48, BEE[0]); c.px(x, 49, BEE[4])
    # the piece on the bench, out over the end
    c.r(34, 35, 91, 42, OUT); c.r(35, 36, 90, 38, CHR[4]); c.r(35, 36, 90, 36, CHR[5]); c.r(35, 39, 90, 41, CHR[2]); c.r(35, 39, 90, 39, CHR[3]); c.r(88, 39, 90, 41, CHR[4]); c.px(89, 40, CHR[2])
    lines(c, None, CHR[3], ((60, 72, 37), (38, 42, 38)))
    # the plane where it stopped, its shaving still hanging out of it
    c.grid(41, 24, PLANE, {'O': OUT, 's': STL[5], 'S': STL[3], 'z': STL[1], 'r': CHR[4], 'R': CHR[2], 'w': WAL[3], 'l': OAK[5], 't': OAK[4], 'd': OAK[3], 'e': OAK[2]})
    c.grid(37, 19, SHAVE, {'o': SHV[0], 'b': SHV[1], 'c': SHV[3]})
    # the front vice, and the board that stands in it: plain, planed on this side, the pencil's line for the next cut
    c.r(16, 11, 29, 48, OUT); c.r(17, 12, 28, 48, PIN[4]); c.r(17, 12, 28, 13, PIN[5]); c.r(17, 14, 28, 14, PIN[2]); c.r(17, 15, 18, 48, PIN[5]); c.r(27, 15, 28, 48, PIN[2])
    for (x, y0, y1) in ((20, 18, 30), (21, 30, 43), (24, 16, 22), (24, 27, 41), (26, 20, 34)):
        c.r(x, y0, x, y1, PIN[3])
    disc(c, 23, 25, .8, 1.4, PIN[2], None); c.r(17, 36, 28, 36, '#5f7290')
    c.r(12, 44, 33, 57, OUT); c.r(13, 45, 32, 56, OAK[3]); c.r(13, 45, 32, 45, OAK[5]); c.r(13, 45, 13, 56, OAK[5]); c.r(13, 54, 32, 56, OAK[2]); c.r(31, 46, 32, 56, OAK[2]); lines(c, None, OAK[2], ((16, 24, 48), (20, 29, 52)))
    disc(c, 22, 51, 3.4, 3.4, OAK[4]); c.r(20, 49, 21, 49, OAK[5]); c.px(20, 50, OAK[5]); c.r(24, 53, 25, 53, OAK[2]); bar(c, (24, 41), (21, 62), 1, IRN[4]); disc(c, 24, 42, 1.2, 1.2, IRN[5]); disc(c, 21, 62, 1.2, 1.2, IRN[4])
    # the saw
    j = P(c, [(81, 14), (91, 15), (82, 52), (77, 51)], STL[3]); c.on(j & (xs - (81 - (ys - 14) * .11) < 2.4), STL[5]); c.on(j & (xs - (91 - (ys - 15) * .243) > -2), STL[2])
    for y in range(21, 51, 3):
        c.px(int(round(91 - (y - 15) * .243)) + 1, y, OUT)
    c.grid(80, 3, SAWGRIP, {'O': OUT, 'S': STL[4], 'a': OAK[5], 'b': OAK[3], 'c': OAK[2], 'p': BRS[3]})
    heap(c, 36, 73, 13, 5, 4)
    # what has come off it
    for (x, y, s) in ((36, 40, 1), (66, 31, 0), (33, 31, 2), (52, 70, 2), (59, 72, 1), (17, 73, 1), (77, 69, 2), (81, 72, 0), (89, 70, 1)):
        curl(c, x, y, s)
    return c


# ---------------------------------------------------------------- his bench
def in_bench():
    """Grandpa's: a slab gone grey, a back of barn boards with his tools on it, each on its own nail; the hatchet's place is painted round and empty. The iron vice he bolted on
    himself, his glasses on last year's plan, a coffee can of brushes, one drawer front from another drawer, his boots under it. Canvas 106 x 92, foot (53, 84)"""
    w, h, F = 106, 92, 84
    c = Cv(w, h); ys, xs = grid(w, h)
    # the back: four boards, not one the length of another
    for (y, x0, x1, q) in ((3, 19, 92, 3), (13, 17, 93, 2), (23, 18, 93, 3), (33, 18, 92, 2)):
        c.r(x0, y, x1, y + 11, OUT); c.r(x0 + 1, y + 1, x1 - 1, y + 10, OLD[q]); c.r(x0 + 1, y + 1, x1 - 1, y + 1, OLD[q + 1]); c.r(x0 + 1, y + 10, x1 - 1, y + 10, OLD[q - 1]); c.r(x1 - 1, y + 2, x1 - 1, y + 10, OLD[q - 1])
        grain(c, rect(w, h, x0 + 2, y + 3, x1 - 3, y + 9), OLD[q - 1], 9, y); grain(c, rect(w, h, x0 + 2, y + 3, x1 - 3, y + 9), M(OLD[q], OLD[q + 1], .5), 6, y + 40)
    for x in (24, 88):                                                                                        # the battens' nails
        for y in (6, 17, 27, 37):
            c.px(x, y, OUT); c.px(x + 1, y, OLD[1])
    key = {'O': OUT, 'w': STL[5], 's': STL[3], 'z': STL[1], 'a': OAK[5], 'b': OAK[3], 'c': OAK[1], 'o': PAP[2]}

    def shade(x, y, g, dx=1, dy=2):                                                                           # what hangs throws a thin shade on the boards
        rows = g.strip('\n').split('\n')
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                ch not in '. ' and c.px(x + i + dx, y + j + dy, OLD[1])
    for (g, x, y) in ((HSAW, 22, 8), (HAMMER, 56, 7), (SPANNER, 27, 22), (BRACE, 82, 6)):
        shade(x, y, g); c.grid(x, y, g, key)
    c.grid(68, 8, HATCHET, dict(key, f=M(OLD[1], OLD[2], .5))); c.px(77, 6, IRN[4])
    for (x, q) in ((38, RED), (44, BLU), (50, OAK)):                                                          # three chisels in their rail
        c.r(x, 21, x + 3, 28, OUT); c.r(x + 1, 22, x + 2, 28, q[2]); c.r(x + 1, 22, x + 1, 27, q[3]); c.r(x + 1, 32, x + 2, 38, OUT); c.r(x + 1, 32, x + 1, 37, STL[4]); c.r(x + 2, 32, x + 2, 36, STL[2])
    c.r(35, 28, 56, 32, OUT); c.r(36, 29, 55, 31, OLD[4]); c.r(36, 29, 55, 29, OLD[5]); c.r(36, 31, 55, 31, OLD[2])
    # legs and what is under it
    for x in (18, 80):
        c.box(x, 62, x + 6, F - 8, OLD[1])
    c.r(16, 62, 90, 74, '#22150f')
    c.r(14, 73, 92, 79, OUT); c.r(15, 74, 91, 75, OLD[3]); c.r(15, 74, 91, 74, OLD[4]); c.r(15, 76, 91, 78, OLD[2])
    c.r(25, 62, 46, 74, OUT); c.r(26, 65, 45, 73, RED[1]); c.r(26, 65, 45, 65, RED[3]); c.r(26, 63, 45, 64, RED[2]); c.r(26, 63, 45, 63, RED[3]); c.r(26, 66, 26, 73, RED[2]); c.r(44, 66, 45, 73, RED[0]); c.r(33, 61, 38, 61, OUT); c.r(34, 66, 37, 68, OUT); c.r(35, 67, 36, 67, BRS[3])
    for (x, q) in ((52, 0), (61, 1)):                                                                          # his boots
        c.r(x, 62, x + 6, 74, OUT); c.r(x + 1, 63, x + 5, 73, WAL[2]); c.r(x + 1, 63, x + 2, 71, WAL[4]); c.r(x, 63, x + 6, 63, WAL[1]); c.r(x + 1, 70, x + 8, 74, OUT); c.r(x + 1, 70, x + 7, 72, WAL[2]); c.r(x + 1, 70, x + 6, 70, WAL[4]); c.r(x + 1, 73, x + 7, 73, OLD[1])
    c.r(72, 64, 79, 74, OUT); c.r(73, 65, 78, 73, STL[2]); c.r(73, 65, 73, 73, STL[4]); c.r(73, 65, 78, 65, STL[4]); c.r(73, 68, 78, 70, PAP[2]); c.r(78, 66, 78, 73, STL[1])
    for x in (12, 86):
        c.box(x, 58, x + 9, F, OLD[3]); c.r(x + 1, 59, x + 2, F - 1, OLD[5]); c.r(x + 8, 59, x + 8, F - 1, OLD[1]); c.r(x + 7, 59, x + 7, F - 1, OLD[2]); c.r(x + 1, F - 1, x + 8, F - 1, OLD[1]); c.r(x + 1, 60, x + 8, 61, OLD[1]); c.r(x + 5, 64, x + 5, 72, OLD[2])
    for y in (66, 70, 75):                                                                                    # somebody was measured against this one
        c.r(90, y, 93, y, OUT); c.r(90, y + 1, 93, y + 1, OLD[4])
    # the slab
    j = P(c, [(16, 42), (94, 42), (100, 54), (10, 54)], OLD[4]); c.on(j & (ys == 43), OLD[5]); c.r(17, 43, 93, 43, OLD[3]); lines(c, j, OLD[3], ((20, 52, 46), (60, 88, 45), (14, 34, 50), (46, 78, 49), (70, 94, 52), (24, 48, 52)))
    c.on(ell(w, h, 40, 49, 7, 2.2) & j, OLD[3]); c.on(ell(w, h, 40, 49, 4, 1) & j, OLD[2])
    c.r(10, 53, 100, 62, OUT); c.r(11, 54, 99, 61, OLD[3]); c.r(11, 54, 99, 54, OLD[5]); c.r(11, 60, 99, 61, OLD[1]); lines(c, None, OLD[2], ((32, 44, 57), (14, 24, 58), (86, 96, 57)))
    for (x0, x1, q) in ((36, 56, OLD), (62, 82, CHR)):
        c.r(x0, 55, x1, 63, OUT); c.r(x0 + 1, 56, x1 - 1, 62, q[3]); c.r(x0 + 1, 56, x1 - 1, 56, q[4]); c.r(x0 + 1, 62, x1 - 1, 62, q[2]); c.r((x0 + x1) // 2 - 2, 58, (x0 + x1) // 2 + 2, 60, OUT); c.r((x0 + x1) // 2 - 1, 59, (x0 + x1) // 2 + 1, 59, BRS[3])
    # the plan and his glasses; the can; a mug
    P(c, [(42, 43), (64, 43), (67, 51), (43, 51)], PAP[3]); lines(c, None, BLU[2], ((46, 55, 45), (46, 60, 47), (47, 53, 49))); c.r(63, 49, 65, 50, PAP[1])
    c.r(55, 47, 64, 47, OUT); 
    for x in (54, 60):
        c.r(x, 46, x + 4, 49, OUT); c.r(x + 1, 47, x + 3, 48, '#cfe4e4'); c.px(x + 1, 47, '#ffffff')
    for (x, y, q) in ((79, 31, OAK), (83, 29, CHR), (87, 32, OAK)):                                            # brushes
        c.r(x, y, x + 3, 44, OUT); c.r(x + 1, y + 4, x + 2, 44, q[3]); c.r(x + 1, y + 1, x + 2, y + 3, PAP[1] if q is OAK else IRN[2]); c.r(x + 1, y + 4, x + 2, y + 4, STL[2])
    c.r(77, 38, 91, 50, OUT); c.r(78, 39, 90, 49, RED[2]); c.r(78, 39, 79, 49, RED[4]); c.r(88, 39, 90, 49, RED[1]); c.r(78, 39, 90, 39, STL[4]); c.r(78, 42, 90, 45, PAP[2]); c.r(78, 42, 79, 45, PAP[4]); c.r(82, 43, 86, 44, RED[1]); c.r(76, 51, 92, 51, OLD[2])
    # the vice
    c.r(5, 50, 24, 56, OUT); c.r(6, 51, 23, 55, IRN[3]); c.r(6, 51, 23, 51, IRN[5]); c.r(6, 55, 23, 55, IRN[1])
    c.r(17, 37, 26, 52, OUT); c.r(18, 38, 25, 51, IRN[3]); c.r(18, 38, 19, 51, IRN[4]); c.r(18, 38, 25, 38, IRN[5]); c.r(24, 39, 25, 51, IRN[2]); c.r(18, 39, 18, 43, STL[4])
    c.r(5, 37, 13, 50, OUT); c.r(6, 38, 12, 50, IRN[3]); c.r(6, 38, 7, 50, IRN[5]); c.r(11, 39, 12, 50, IRN[2]); c.r(6, 38, 12, 38, IRN[5]); c.r(12, 39, 12, 43, STL[4])
    c.r(13, 45, 17, 49, OUT); c.r(13, 46, 17, 48, STL[3]); c.r(13, 46, 17, 46, STL[5])
    c.r(1, 45, 5, 49, OUT); c.r(2, 46, 5, 48, IRN[4]); bar(c, (2, 39), (2, 56), 1, STL[3]); disc(c, 2, 39, 1.2, 1.2, IRN[5]); disc(c, 2, 56, 1.2, 1.2, IRN[4])
    return c


# ---------------------------------------------------------------- the rocking chair
SPN = [(0, 1), (3, 1), (6, 2), (10, 1), (99, 1)]


def chair_S():
    """a rocking chair of oak, off the lathe: five spindles under a crest with a tulip cut through it, arms that end in a scroll, a red cushion tied on by its corners.
    Canvas 48 x 66, foot (24, 59)"""
    w, h, F = 48, 66, 59
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (13, 31):                                                                                        # the far ends of the rockers, the far legs
        c.r(x, 44, x + 3, F - 6, OUT); c.r(x + 1, 44, x + 2, F - 6, OAK[1])
    c.r(14, 47, 33, 50, OUT); c.r(15, 48, 32, 49, OAK[1])
    # the back: spindles behind the cushion, the posts, the crest
    for x in (15, 19, 23, 27, 31):
        c.r(x, 12, x + 2, 36, OUT); c.r(x + 1, 12, x + 1, 36, OAK[3]); c.r(x, 20, x, 27, OAK[4]); c.r(x + 1, 20, x + 1, 27, OAK[3]); c.r(x + 2, 20, x + 2, 27, OAK[1]); c.r(x - 1, 21, x - 1, 26, OUT); c.r(x + 1, 19, x + 1, 19, OAK[2]); c.r(x + 1, 28, x + 1, 28, OAK[2])
    for x in (8, 35):
        c.r(x, 8, x + 4, 40, OUT); c.r(x + 1, 9, x + 3, 40, OAK[3]); c.r(x + 1, 9, x + 1, 40, OAK[5]); c.r(x + 3, 9, x + 3, 40, OAK[2]); c.r(x + 1, 15, x + 3, 15, OAK[1]); c.r(x + 1, 30, x + 3, 30, OAK[1])
        disc(c, x + 2, 5.6, 2, 2.2, OAK[4]); c.px(x + 1, 5, OAK[5]); c.px(x + 3, 7, OAK[2])
    k = poly(w, h, [(11, 9), (15, 6), (20, 4), (27, 4), (32, 6), (36, 9), (36, 16), (31, 15), (24, 14), (16, 15), (11, 16)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & np.roll(~j, 1, 0), OAK[5]); c.on(j & np.roll(~j, -1, 0), OAK[2]); lines(c, j, OAK[3], ((14, 18, 10), (28, 33, 11)))
    c.r(21, 9, 26, 10, OUT); c.r(21, 11, 26, 11, OAK[5]); c.r(20, 10, 20, 10, OUT); c.r(27, 10, 27, 10, OUT)
    # the seat and its cushion
    c.on(poly(w, h, [(10, 36), (37, 36), (41, 47), (6, 47)]), OUT); c.on(poly(w, h, [(11, 37), (36, 37), (40, 46), (7, 46)]), OAK[3]); c.r(7, 45, 40, 47, OUT); c.r(7, 45, 40, 46, OAK[4]); c.r(7, 46, 40, 46, OAK[2])
    k = poly(w, h, [(13, 34), (34, 34), (37, 38), (38, 43), (36, 45), (11, 45), (9, 43), (10, 38)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (ys < 37), RED[3]); c.on(j & (ys > 41), RED[1]); c.r(13, 35, 32, 35, RED[4]); c.r(11, 41, 36, 41, RED[3])
    for (x, y) in ((17, 38), (24, 39), (31, 38)):                                                              # its buttons
        c.px(x, y, RED[0]); c.px(x + 1, y, RED[1]); c.px(x, y - 1, RED[4])
    for x in (11, 34):                                                                                       # the ties
        c.r(x, 31, x + 2, 33, OUT); c.r(x, 32, x + 2, 32, RED[3])
    # the arms, coming forward, and their posts
    for (x, s_) in ((2, 1), (39, 0)):
        c.r(x + 1, 33, x + 5, 47, OUT); c.r(x + 2, 34, x + 4, 47, OAK[3]); c.r(x + 2, 34, x + 2, 47, OAK[5]); c.r(x + 4, 34, x + 4, 47, OAK[1]); c.r(x + 2, 40, x + 4, 40, OAK[1])
        k = poly(w, h, [(x + 3 + s_ * 3 - 2, 23), (x + 4 + s_ * 3, 23), (x + 6, 32), (x + 6, 36), (x, 36), (x, 32)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys < 34) & np.roll(~j, 1, 1), OAK[5]); c.on(j & (ys > 33), OAK[2]); c.r(x + 1, 33, x + 5, 33, OAK[5])
        c.px(x + 3, 35, OAK[1])
    # front legs, the round between them, the rockers
    for m in (0, 1):                                                                                          # the rockers run out before the legs and curl up, a little apart
        k = poly(w, h, [(8, 44), (12, 44), (11, 55), (9, 60), (5, 64), (1, 64), (0, 61), (3, 60), (6, 56)]); k = k[:, ::-1] if m else k; c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & ~np.roll(j, 1, 0), OAK[5]); c.on(j & ~np.roll(j, 1, 1) & (ys < 61), OAK[5]); c.on(j & (ys == 62), OAK[2] if m else OAK[3])
    for x in (7, 36):
        c.r(x, 47, x + 4, F - 4, OUT); c.r(x + 1, 48, x + 3, F - 5, OAK[3]); c.r(x + 1, 48, x + 1, F - 5, OAK[5]); c.r(x + 3, 48, x + 3, F - 5, OAK[1]); c.r(x + 1, 50, x + 3, 50, OAK[1])
    c.r(12, 50, 35, 53, OUT); c.r(12, 51, 35, 52, OAK[3]); c.r(12, 51, 35, 51, OAK[4]); c.r(21, 49, 26, 54, OUT); c.r(21, 50, 26, 53, OAK[3]); c.r(21, 50, 26, 50, OAK[5]); c.r(21, 53, 26, 53, OAK[2])
    return c


# ---------------------------------------------------------------- the bookcase
def case():
    """Grandpa's books, off the floor at last: a case of honey oak with a moulded head, four boards, two drawers under. A fox's skull he found by the creek, a jar of marbles, somebody's
    picture turned a little to the wall; a gap where one is out. Canvas 64 x 104, foot (32, 97)"""
    w, h, F = 64, 104, 97
    Q = K.OAKS; c = Cv(w, h)
    c.r(5, 12, 58, F - 3, OUT); c.r(6, 12, 57, F - 4, Q[3]); c.r(6, 13, 7, F - 4, Q[5]); c.r(56, 13, 57, F - 4, Q[1]); c.r(8, 13, 8, F - 4, Q[4]); c.r(55, 13, 55, F - 4, Q[2])
    c.r(10, 15, 53, 77, OUT); c.r(11, 16, 52, 76, '#2a1812')                                                     # the hollow
    # the head: its top seen from above, a cove, a bead
    c.r(2, 3, 61, 9, OUT); c.r(3, 4, 60, 8, Q[4]); c.r(3, 4, 60, 4, Q[5]); lines(c, None, Q[3], ((8, 22, 6), (30, 41, 7), (46, 57, 6))); c.r(2, 9, 61, 12, OUT); c.r(3, 10, 60, 11, Q[3]); c.r(3, 10, 60, 10, Q[5]); c.r(4, 12, 59, 14, OUT); c.r(5, 13, 58, 13, Q[2])
    # the boards
    S_ = (31, 46, 61, 76)
    for y in S_:
        c.r(10, y, 53, y + 3, OUT); c.r(11, y + 1, 52, y + 1, Q[5]); c.r(11, y + 2, 52, y + 2, Q[3]); y < 76 and c.r(11, y + 3, 52, y + 5, '#1c100c')
    # first board
    x = 11
    for (a, b, q, d) in ((4, 12, GRN, 1), (3, 10, TAN, 0), (4, 13, RED, 3), (4, 11, RED, 1), (3, 12, BLU + ['#c4dce4'], 0)):
        x = book(c, x, 30, a, b, q, d)
    c.grid(38, 22, SKULL, {'O': OUT, 'a': PAP[4], 'b': PAP[2], 'c': PAP[0]}); 
    c.grid(31, 19, LEAN, {'O': OUT, 'p': MUS[3], 'q': MUS[2], 'g': MUS[0]})
    # second
    y = 45
    for (x0, L, q, n) in ((12, 14, PLU, 3), (13, 12, MUS, 2), (12, 11, BLU + ['#c4dce4'], 2)):
        y = lying(c, x0, y, L, q, n)
    x = 30
    for (a, b, q, d) in ((4, 11, TAN, 2), (4, 13, PLU, 3), (3, 10, GRN, 0), (5, 12, MUS, 1), (3, 11, RED, 0), (3, 13, BLU + ['#c4dce4'], 1)):
        x = book(c, x, 45, a, b, q, d)
    # third: a jar of marbles between two lots
    x = 11
    for (a, b, q, d) in ((5, 13, BLU + ['#c4dce4'], 3), (3, 11, GRN, 0), (3, 12, TAN, 1)):
        x = book(c, x, 60, a, b, q, d)
    c.r(25, 50, 33, 60, OUT); c.r(26, 52, 32, 59, '#8fb0b0'); c.r(26, 52, 26, 59, '#d8ece8'); c.r(26, 51, 32, 51, IRN[4])
    for (a, b, q) in ((27, 57, RED[3]), (29, 58, MUS[3]), (31, 57, BLU[2]), (28, 59, GRN[3]), (30, 55, PAP[4]), (31, 59, RED[2]), (28, 55, BLU[3])):
        c.px(a, b, q)
    x = 36
    for (a, b, q, d) in ((4, 12, RED, 2), (4, 10, MUS, 0), (3, 13, PLU, 1), (4, 12, GRN, 3)):
        x = book(c, x, 60, a, b, q, d)
    # fourth: the tall ones; a picture
    x = 11
    for (a, b, q, d) in ((5, 12, TAN, 3), (4, 13, RED, 1), (4, 11, PLU, 2), (3, 13, GRN, 1), (4, 12, MUS, 3)):
        x = book(c, x, 75, a, b, q, d)
    c.grid(36, 64, PHOTO, {'O': OUT, 'a': Q[5], 'b': Q[3], 'c': Q[2], 'e': PAP[1], 's': '#c89a70', 'w': WAL[2]})
    # the drawers, the foot
    for x0 in (10, 32):
        c.r(x0, 80, x0 + 21, 89, OUT); c.r(x0 + 1, 81, x0 + 20, 88, Q[3]); c.r(x0 + 1, 81, x0 + 20, 81, Q[5]); c.r(x0 + 1, 81, x0 + 1, 88, Q[4]); c.r(x0 + 1, 88, x0 + 20, 88, Q[2]); lines(c, None, Q[2], ((x0 + 3, x0 + 8, 84), (x0 + 13, x0 + 18, 86))); disc(c, x0 + 10.5, 85, 1.2, 1.2, BRS[3]); c.px(x0 + 10, 84, BRS[4] if len(BRS) > 4 else '#ffe6a0')
    c.r(3, F - 6, 60, F, OUT); c.r(4, F - 5, 59, F - 1, Q[3]); c.r(4, F - 5, 59, F - 5, Q[5]); c.r(4, F - 2, 59, F - 1, Q[2]); c.r(24, F - 1, 39, F, OUT); clr(c, (25, F, 38, F))
    return c


# ---------------------------------------------------------------- the writing desk
def desk(lit=False):
    """a walnut desk for one person: pigeonholes at the back, green leather let into the top, a letter begun; three drawers one side, two turned legs the other, and between them the
    basket with the letters that weren't sent. Canvas 82 x 78, foot (41, 70)"""
    w, h, F = 82, 78, 70
    Q = K.WAL; c = Cv(w, h); ys, xs = grid(w, h)
    c.r(12, 47, 52, 60, '#24130f'); c.r(9, 47, 12, F - 7, OUT); c.r(10, 47, 11, F - 7, Q[1])                    # the dark under it, the far leg
    # the gallery
    c.r(8, 14, 73, 32, OUT); c.r(9, 15, 72, 31, Q[3]); c.r(9, 15, 9, 31, Q[5]); c.r(72, 15, 72, 31, Q[1])
    c.r(6, 10, 75, 15, OUT); c.r(7, 11, 74, 13, Q[4]); c.r(7, 11, 74, 11, Q[5]); c.r(7, 14, 74, 14, Q[2]); lines(c, None, Q[3], ((20, 34, 12), (50, 64, 13)))
    for (x0, x1) in ((11, 23), (25, 33), (49, 57), (59, 70)):
        c.r(x0, 17, x1, 30, OUT); c.r(x0 + 1, 18, x1 - 1, 30, '#26140f')
    for (x0, n, q) in ((26, 5, PAP), (52, 4, PAP)):                                                           # letters that came
        for i in range(n):
            c.r(x0 + i + i // 2, 20 + (i * 2) % 3, x0 + i + i // 2, 30, q[(3, 2, 4, 1, 3)[i]])
    lying(c, 60, 30, 9, RED, 2); lying(c, 61, 27, 8, BLU + ['#c4dce4'], 2); lying(c, 60, 24, 7, TAN, 2)
    c.r(35, 17, 47, 30, OUT); 
    for y in (18, 24):
        c.r(36, y, 46, y + 5, Q[4]); c.r(36, y, 46, y, Q[5]); c.r(36, y + 5, 46, y + 5, Q[2]); c.r(40, y + 2, 42, y + 3, BRS[3]); c.px(42, y + 3, BRS[1])
    c.r(36, 23, 46, 23, OUT)
    # the top
    j = P(c, [(7, 31), (74, 31), (79, 45), (2, 45)], Q[4]); c.on(j & (ys == 32), Q[3]); lines(c, j, Q[3], ((8, 18, 40), (62, 74, 42), (10, 15, 36), (64, 71, 36)))
    k = poly(w, h, [(23, 33), (57, 33), (60, 43), (20, 43)]); c.on(k, GRN[0]); i = k & ~edge(k); c.on(i, GRN[2]); c.on(i & ~edge(i) & (ys < 36), GRN[3]); c.on(edge(i), MUS[2]); 
    k = poly(w, h, [(33, 34), (48, 34), (50, 42), (32, 42)]); c.on(k, OUT); i = k & ~edge(k); c.on(k & (ys < 42) & (ys > 33), PAP[3]); lines(c, None, BLU[1], ((36, 45, 36), (35, 44, 38), (35, 40, 40)))
    c.r(2, 45, 79, 50, OUT); c.r(3, 46, 78, 49, Q[3]); c.r(3, 46, 78, 46, Q[5]); c.r(3, 49, 78, 49, Q[2])
    # the ink, the pen in it
    c.r(63, 33, 70, 40, OUT); c.r(64, 35, 69, 39, BLU[1]); c.r(64, 35, 64, 39, BLU[3]); c.r(65, 34, 68, 34, IRN[1]); c.r(69, 36, 69, 39, BLU[0]); c.grid(65, 22, QUILL, {'O': OUT, 'w': PAP[4], 'v': '#b9c4c8', 'q': PAP[2]})
    # the lamp
    c.r(11, 38, 20, 41, OUT); c.r(12, 39, 19, 40, BRS[2]); c.r(12, 39, 16, 39, BRS[4] if len(BRS) > 4 else BRS[3]); c.r(14, 35, 17, 38, OUT); c.r(15, 35, 16, 38, BRS[2])
    c.on(ell(w, h, 15.5, 32.5, 5.2, 4), OUT); c.on(ell(w, h, 15.5, 32.5, 4.2, 3), BRS[2]); c.r(12, 31, 14, 32, BRS[3]); c.px(13, 31, '#ffe9b0'); c.r(12, 27, 19, 29, OUT); c.r(13, 28, 18, 28, BRS[3])
    k = poly(w, h, [(13, 27), (10, 23), (10, 20), (13, 16), (13, 8), (18, 8), (18, 16), (21, 20), (21, 23), (18, 27)]); c.on(k, OUT); i = k & ~edge(k)
    if lit:
        c.on(i, '#ffcf78'); c.on(i & (ys > 16), '#ffe6a4'); c.r(15, 20, 16, 25, '#fffbe8'); c.px(15, 19, '#fffbe8')
    else:
        c.on(i, '#b7cbc8'); c.on(i & (xs < 15), '#e6f2ee'); c.r(15, 23, 16, 26, '#8a9c9c'); c.px(16, 22, '#8a9c9c')
    # three drawers on the right
    c.r(52, 50, 77, F, OUT); c.r(53, 51, 76, F - 1, Q[2]); c.r(53, 51, 53, F - 1, Q[4])
    for y in (51, 57, 63):
        c.r(54, y, 75, y + 5, OUT); c.r(55, y + 1, 74, y + 4, Q[3]); c.r(55, y + 1, 74, y + 1, Q[5]); c.r(55, y + 4, 74, y + 4, Q[2]); c.r(62, y + 2, 67, y + 3, OUT); c.r(63, y + 2, 66, y + 2, BRS[3])
    c.r(76, 51, 76, F - 1, Q[1])
    # the legs on the left, the basket
    for (x, y, q) in ((21, 53, 3), (27, 51, 4), (32, 54, 2)):                                                  # paper, crushed
        c.r(x, y + 1, x + 7, y + 4, OUT); c.r(x + 1, y, x + 6, y + 5, OUT); c.r(x + 1, y + 1, x + 6, y + 4, PAP[q]); c.px(x + 2, y + 3, PAP[1]); c.px(x + 4, y + 1, PAP[1]); c.px(x + 5, y + 3, PAP[0]); c.r(x + 1, y + 1, x + 3, y + 1, PAP[4])
    P(c, [(20, 57), (40, 57), (37, F), (23, F)], TAN[2]); j = poly(w, h, [(21, 58), (39, 58), (36, F - 1), (24, F - 1)])
    c.on(j & ((xs // 2 + ys // 2) % 2 == 0), TAN[1]); c.on(j & (xs < 24), TAN[3]); c.r(20, 57, 40, 59, OUT); c.r(21, 58, 39, 58, TAN[4])
    c.r(3, 50, 51, 52, OUT); c.r(4, 51, 50, 51, Q[2])
    turned(c, 7, 51, F, 3, Q, [(51, 3), (54, 3), (55, 1), (56, 2), (58, 3), (62, 1), (66, 1), (67, 2), (F, 1)])
    turned(c, 48, 51, F, 3, Q, [(51, 3), (54, 3), (55, 1), (56, 2), (58, 3), (62, 1), (66, 1), (67, 2), (F, 1)])
    c.r(5, F, 9, F + 1, OUT); c.r(46, F, 50, F + 1, OUT)
    return c


# ---------------------------------------------------------------- the dining table
def table(lit=False):
    """a pine table for two, or for guests if anyone comes: boards with a cross piece at either end, four turned legs, a blue striped runner; two places laid, a bowl of apples, a candle.
    Canvas 86 x 68, foot (43, 60)"""
    w, h, F = 86, 68, 60
    c = Cv(w, h); ys, xs = grid(w, h)
    leg = [(38, 3), (44, 3), (45, 1), (46, 2), (48, 3), (52, 2), (55, 1), (56, 2), (58, 2), (F, 1)]
    for x in (17, 68):
        c.r(x - 2, 40, x + 2, F - 7, OUT); c.r(x - 1, 40, x + 1, F - 8, PIN[1])
    c.r(12, 40, 73, 47, '#2c1a12')
    # the top
    j = P(c, [(8, 12), (77, 12), (83, 36), (2, 36)], PIN[4]); c.on(j & (ys == 13), PIN[5])
    for y in (18, 24, 30):                                                                                    # the boards
        c.on(j & (ys == y) & (xs > 14) & (xs < 71), PIN[2])
    grain(c, j & (ys > 14), PIN[3], 26, 11, (5, 14))
    for s_ in (0, 1):                                                                                         # the cross pieces, pegged
        a = [(16, 12), (12, 36)] if not s_ else [(69, 12), (73, 36)]; n = 23
        for t in range(24):
            x = round(a[0][0] + (a[1][0] - a[0][0]) * t / n); c.px(x, 12 + t, PIN[1])
    c.px(9, 20, PIN[1]); c.px(7, 29, PIN[1]); c.px(76, 20, PIN[1]); c.px(78, 29, PIN[1])
    c.r(2, 36, 83, 41, OUT); c.r(3, 37, 82, 40, PIN[3]); c.r(3, 37, 82, 37, PIN[5]); c.r(3, 40, 82, 40, PIN[2])
    c.r(8, 41, 77, 46, OUT); c.r(9, 42, 76, 45, PIN[2]); c.r(9, 42, 76, 42, PIN[1])
    for x in (12, 73):
        c.r(x - 5, 41, x + 5, 46, OUT); c.r(x - 4, 42, x + 4, 46, PIN[3]); c.r(x - 4, 42, x - 3, 46, PIN[5]); c.r(x + 4, 42, x + 4, 46, PIN[1]); turned(c, x, 46, F, 3, PIN, [(46, 3), (47, 1), (48, 2), (50, 3), (54, 2), (57, 1), (58, 2), (F, 1)]); c.r(x - 2, F, x + 2, F + 1, OUT)
    # the runner: across the middle and over the front edge
    k = poly(w, h, [(33, 13), (52, 13), (54, 36), (54, 47), (31, 47), (31, 36)]); c.on(k, OUT); i = k & ~edge(k); i = i | (k & (ys == 13) & (xs > 33) & (xs < 52)); c.on(i, PAP[3]); c.on(i & (ys > 36), PAP[2]); c.on(i & (ys == 37), PAP[1])
    for (d, q) in ((2, BLU[1]), (3, BLU[2]), (5, BLU[2])):
        for y in range(13, 46):
            f = min(1, (y - 13) / 23); x0 = round(33 - 2 * f); x1 = round(52 + 2 * f); (y != 12) and (c.px(x0 + d, y, q), c.px(x1 - d, y, q))
    for x in range(32, 54, 2):
        c.px(x, 47, PAP[3]); c.px(x, 48, OUT); c.px(x + 1, 47, OUT)
    # two places
    for (x, y) in ((21, 25), (64, 25)):
        c.on(ell(w, h, x, y + 1, 8.6, 5.6), PIN[2]); c.on(ell(w, h, x, y, 8.4, 5.4), OUT); c.on(ell(w, h, x, y, 7.2, 4.2), PAP[4]); c.on(ell(w, h, x, y + .4, 5, 2.6), PAP[1]); c.on(ell(w, h, x, y + .8, 4.4, 2.2), PAP[3]); c.on(ell(w, h, x, y, 7.2, 4.2) & ~ell(w, h, x, y, 6.2, 3.4) & (xs > x), BLU[3])
    for (x, y) in ((11, 20), (74, 20)):
        c.r(x, y, x, y + 9, STL[1]); c.r(x, y, x, y + 4, STL[4]); c.px(x + 1, y + 1, STL[3]); c.px(x + 1, y + 2, STL[3]); c.px(x + 1, y + 9, PIN[2])
    # the bowl
    c.on(ell(w, h, 42.5, 31, 11, 3.4), PAP[1]); k = ell(w, h, 42.5, 23, 11.4, 9.4) & (ys >= 23); c.on(k, OUT); i = k & ~edge(k); c.on(i, BLU[1]); c.on(i & (xs < 38), BLU[2]); c.on(i & (ys < 26) & (xs < 36), BLU[3]); c.r(34, 27, 50, 27, PAP[3], i)
    c.on(ell(w, h, 42.5, 23, 11.4, 3.2), OUT); c.on(ell(w, h, 42.5, 23, 10.2, 2.2), BLU[0])
    for (x, y, q) in ((36, 20, RED), (47, 19, RED), (42, 21, GRN), (49, 22, MUS), (38, 22, MUS), (43, 17, RED)):
        c.on(ell(w, h, x, y, 4, 4), OUT); c.on(ell(w, h, x, y, 3, 3), q[2]); c.on(ell(w, h, x - .8, y - .8, 1.6, 1.6), q[3]); c.px(x - 1, y - 2, q[4]); c.px(x, y - 3, OUT)
    k = ell(w, h, 42.5, 23, 11.4, 3.2) & (ys >= 24); c.on(k & edge(ell(w, h, 42.5, 23, 11.4, 3.2)), OUT); c.on(ell(w, h, 42.5, 23.6, 10.6, 3) & ~ell(w, h, 42.5, 22.8, 10.6, 3) & (ys > 23), BLU[3])
    if lit is None:                                                                                           # (seen from behind it stands elsewhere: sides_f.py)
        return c
    # the candle
    c.on(ell(w, h, 26, 16.5, 5, 2.4), OUT); c.on(ell(w, h, 26, 16.2, 4, 1.4), BRS[2]); c.r(23, 16, 25, 16, BRS[3]); c.r(24, 4, 28, 16, OUT); c.r(25, 5, 27, 15, PAP[3]); c.r(25, 5, 25, 15, PAP[4]); c.r(27, 6, 27, 15, PAP[1]); c.r(26, 2, 26, 4, OUT); c.r(24, 13, 28, 13, BRS[2]); c.px(27, 4, PAP[4])
    if lit:
        c.grid(23, 0, '..fff..\n..fgf..\n..ggf..\n...g...', {'f': '#ffb84c', 'g': '#fff6d8'}); c.r(25, 5, 27, 7, '#ffeec0')
    return c


# ---------------------------------------------------------------- the grandfather clock
def clock():
    """a tall clock of walnut with a copper face: a swan's neck over the hood, two weights and a copper bob behind the glass. It runs a little behind. Canvas 40 x 110, foot (20, 103)"""
    w, h, F = 40, 110, 103
    Q = WAL; c = Cv(w, h); ys, xs = grid(w, h)
    # the foot
    c.r(4, 82, 35, F - 3, OUT); c.r(5, 83, 34, F - 4, Q[3]); c.r(5, 83, 6, F - 4, Q[5]); c.r(33, 83, 34, F - 4, Q[1]); c.r(10, 87, 29, 96, OUT); c.r(11, 88, 28, 95, Q[4]); c.r(11, 88, 28, 88, Q[2]); c.r(11, 88, 11, 95, Q[2]); c.r(12, 95, 28, 95, Q[5]); lines(c, None, Q[3], ((14, 22, 90), (18, 26, 92), (13, 19, 93)))
    c.r(2, 98, 37, F, OUT); c.r(3, 99, 36, F - 1, Q[3]); c.r(3, 99, 36, 99, Q[5]); c.r(3, F - 1, 36, F - 1, Q[2]); clr(c, (12, F - 1, 27, F)); c.r(11, F - 2, 28, F - 2, OUT); c.r(11, F - 2, 11, F, OUT); c.r(28, F - 2, 28, F, OUT)
    # the waist
    c.r(7, 44, 32, 83, OUT); c.r(8, 45, 31, 82, Q[3]); c.r(8, 45, 9, 82, Q[5]); c.r(30, 45, 31, 82, Q[1])
    c.r(5, 80, 34, 83, OUT); c.r(6, 81, 33, 82, Q[4]); c.r(6, 81, 33, 81, Q[5])
    k = rect(w, h, 11, 53, 28, 78) | ell(w, h, 19.5, 54, 8.8, 6.6); c.on(k, OUT); i = k & ~edge(k); c.on(i, Q[4]); i = i & ~edge(i); c.on(i, OUT); i = i & ~edge(i); c.on(i, '#1b2230')
    for (x, y) in ((16, 62), (23, 66)):                                                                       # the weights on their cords
        c.r(x, 52, x, y, COP[2], i); c.r(x - 1, y, x + 1, y + 6, COP[3], i); c.r(x - 1, y, x - 1, y + 6, COP[4], i); c.r(x + 1, y, x + 1, y + 6, COP[1], i)
    c.r(19, 50, 20, 70, COP[2], i); c.r(19, 50, 19, 70, COP[4], i); disc(c, 19.5, 71.5, 3.4, 3.4, COP[3]); c.r(18, 69, 19, 70, COP[5]); c.px(17, 71, COP[4]); c.r(21, 74, 22, 74, COP[1])
    for t in range(9):                                                                                        # light on the glass
        c.px(15 + t // 3, 60 - t, '#5f7a94', i); c.px(24 + t // 3, 77 - t, '#3c5068', i)
    c.r(9, 66, 10, 68, BRS[3])
    # the hood
    c.r(3, 40, 36, 45, OUT); c.r(4, 41, 35, 44, Q[4]); c.r(4, 41, 35, 41, Q[5]); c.r(4, 44, 35, 44, Q[2])
    c.r(4, 17, 35, 41, OUT); c.r(5, 18, 34, 40, Q[3])
    for x in (5, 31):                                                                                         # its columns
        c.r(x, 18, x + 3, 40, OUT); c.r(x + 1, 20, x + 2, 38, COP[2]); c.r(x + 1, 20, x + 1, 38, COP[4]); c.r(x, 18, x + 3, 19, COP[3]); c.r(x, 39, x + 3, 40, COP[2])
    c.on(ell(w, h, 19.5, 29, 11.4, 11.4), OUT); c.on(ell(w, h, 19.5, 29, 10.2, 10.2), COP[3]); c.on(ell(w, h, 19.5, 29, 10.2, 10.2) & ~ell(w, h, 20.3, 29.8, 10, 10), COP[5]); c.on(ell(w, h, 19.5, 29, 10.2, 10.2) & ~ell(w, h, 18.7, 28.2, 10, 10), COP[1])
    c.on(ell(w, h, 19.5, 29, 8.4, 8.4), OUT); c.on(ell(w, h, 19.5, 29, 7.8, 7.8), PAP[3]); c.on(ell(w, h, 19.5, 29, 7.8, 7.8) & ~ell(w, h, 19.9, 29.6, 7.6, 7.6), PAP[1])
    for (a, b, d, e) in ((19, 22, 20, 23), (19, 35, 20, 36), (12, 29, 13, 29), (26, 29, 27, 29), (15, 24, 15, 24), (24, 24, 24, 24), (15, 34, 15, 34), (24, 34, 24, 34)):
        c.r(a, b, d, e, WAL[1])
    c.r(19, 24, 20, 29, OUT); c.r(16, 27, 19, 27, OUT); c.r(17, 28, 20, 28, OUT) if False else None; c.r(15, 26, 17, 27, OUT); c.r(18, 28, 19, 29, OUT); c.r(19, 28, 20, 29, COP[1])
    # its top: two horns that lean to one another, a copper ball
    c.r(2, 13, 37, 18, OUT); c.r(3, 14, 36, 17, Q[4]); c.r(3, 14, 36, 14, Q[5]); c.r(3, 17, 36, 17, Q[2])
    HORN = '''
.....OOOOO.....
...OOaaabbOO...
..OabbbbbbbbO..
.OabbccOOObbbO.
.OabcOO...OcbO.
OabbO......OOO.
OabbO..........
ObbbbOO........
ObbbbbbOOOO....'''
    rows = [r for r in HORN.strip('\n').split('\n')]; key = {'O': OUT, 'a': Q[5], 'b': Q[4], 'c': Q[2]}
    c.grid(3, 5, '\n'.join(rows), key); c.grid(22, 5, '\n'.join(r[::-1] for r in rows), dict(key, a=Q[4], b=Q[3]))
    c.r(18, 9, 21, 14, OUT); c.r(19, 10, 20, 14, Q[4]); disc(c, 19.5, 6, 2.6, 2.8, COP[3]); c.r(18, 4, 19, 5, COP[5]); c.r(19, 1, 20, 3, OUT)
    return c


# ---------------------------------------------------------------- the upright piano
def piano(lit=False):
    """an upright in black pear wood with a copper line let into it: a music desk with a tune on it, two brass arms with candles, a metronome and a dried bunch on the lid, one key that went
    down and stayed. The stool is red plush. Canvas 94 x 92, foot (47, 84)"""
    w, h, F = 94, 92, 78
    Q = EBN; c = Cv(w, h); ys, xs = grid(w, h)
    # the case below
    c.r(8, 56, 85, F - 4, OUT); c.r(9, 57, 84, F - 5, Q[2]); c.r(16, 59, 77, F - 8, OUT); c.r(17, 60, 76, F - 9, Q[3]); c.r(17, 60, 76, 60, Q[1]); c.r(17, F - 9, 76, F - 9, Q[4]); c.r(19, 62, 74, 62, COP[2]); c.r(19, F - 11, 74, F - 11, COP[2]); c.r(19, 62, 19, F - 11, COP[2]); c.r(74, 62, 74, F - 11, COP[1])
    c.r(6, F - 7, 87, F, OUT); c.r(7, F - 6, 86, F - 1, Q[2]); c.r(7, F - 6, 86, F - 6, Q[5]); c.r(7, F - 5, 86, F - 5, Q[3])
    # the case above, the lid
    c.r(9, 18, 84, 48, OUT); c.r(10, 19, 83, 47, Q[2]); c.r(10, 19, 11, 47, Q[4]); c.r(82, 19, 83, 47, Q[1])
    for (x0, x1) in ((13, 31), (62, 80)):                                                                     # two panels of cut work over copper silk
        c.r(x0, 23, x1, 43, OUT); c.r(x0 + 1, 24, x1 - 1, 42, COP[1]); k = rect(w, h, x0 + 1, 24, x1 - 1, 42)
        c.on(k & ((np.abs((xs - x0 - 1) % 6 - 3) + np.abs((ys - 24) % 6 - 3)) % 4 == 0), Q[1]); c.on(k & ((xs - x0 - 1) % 6 == 3) & ((ys - 24) % 6 == 3), COP[3]); c.r(x0 + 1, 24, x1 - 1, 24, '#3a1a14')
    c.r(33, 22, 60, 45, OUT); c.r(34, 23, 59, 44, Q[3]); c.r(34, 23, 59, 23, Q[5]); c.r(34, 24, 34, 44, Q[4]); c.r(35, 44, 59, 44, Q[1])
    P(c, [(37, 26), (46, 25), (46, 41), (37, 42)], PAP[3]); P(c, [(47, 25), (56, 26), (56, 42), (47, 41)], PAP[4]); c.r(46, 26, 47, 41, PAP[1])
    for (x, y0) in ((39, 29), (39, 34), (49, 29), (49, 34), (39, 38)):                                         # the tune
        c.r(x, y0, x + 5, y0, PAP[0]); c.r(x, y0 + 2, x + 5, y0 + 2, PAP[0]); c.px(x + 1, y0 + 1, OUT); c.px(x + 4, y0, OUT); c.px(x + 4, y0 - 1, OUT)
    c.r(33, 43, 60, 46, OUT); c.r(34, 44, 59, 45, Q[4]); c.r(34, 44, 59, 44, Q[5])
    c.r(5, 12, 88, 19, OUT); c.r(6, 13, 87, 16, Q[4]); c.r(6, 13, 87, 13, Q[5]); c.r(6, 17, 87, 18, Q[2]); c.r(6, 17, 87, 17, COP[2]); lines(c, None, Q[5], ((20, 44, 14), (58, 70, 15)))
    # the keys
    c.r(5, 45, 88, 58, OUT); c.r(6, 46, 87, 48, Q[3]); c.r(6, 46, 87, 46, Q[5])
    c.r(6, 48, 11, 56, Q[4]); c.r(6, 48, 11, 48, Q[5]); c.r(82, 48, 87, 56, Q[3]); c.r(82, 48, 87, 48, Q[5]); c.r(12, 48, 81, 55, OUT)
    for i, x in enumerate(range(13, 81, 3)):
        c.r(x, 48, x + 1, 54, PAP[4] if i != 8 else PAP[1]); c.r(x, 54, x + 1, 54, PAP[2]); c.r(x + 2, 48, x + 2, 54, PAP[1])
        i % 7 in (0, 1, 3, 4, 5) and i < 22 and c.r(x + 2, 48, x + 3, 51, OUT)
    c.r(13 + 8 * 3, 52, 14 + 8 * 3, 54, PAP[0]); c.r(13, 48, 80, 48, '#b0a488')
    c.r(5, 56, 88, 60, OUT); c.r(6, 57, 87, 59, Q[3]); c.r(6, 57, 87, 57, Q[5]); c.r(6, 59, 87, 59, Q[1])
    # the legs under the keys
    for x in (10, 80):
        turned(c, x, 60, F - 1, 3, Q, [(60, 3), (62, 3), (63, 1), (65, 3), (69, 2), (73, 1), (75, 3), (F, 3)]); c.r(x - 2, 63, x + 2, 63, COP[2]); c.r(x - 3, F, x + 3, F + 1, OUT)
    # candles on their arms
    for (x, d) in ((22, 1), (71, -1)):
        c.r(x - 1, 36, x + 1, 40, OUT); c.px(x, 37, BRS[3]); c.r(min(x, x), 34, x, 36, BRS[2]); c.on(ell(w, h, x, 33, 4, 2), OUT); c.on(ell(w, h, x, 32.8, 3, 1), BRS[3]); c.r(x - 2, 22, x + 2, 32, OUT); c.r(x - 1, 23, x + 1, 31, PAP[3]); c.r(x - 1, 23, x - 1, 31, PAP[4]); c.r(x + 1, 25, x + 1, 31, PAP[1]); c.r(x, 20, x, 22, OUT)
        if lit:
            c.grid(x - 2, 15, '..f..\n..f..\n.fgf.\n.ggf.\n.fgf.\n..g..', {'f': '#ffb84c', 'g': '#fff6d8'})
    # on the lid: the metronome, a jar of dried heads
    c.grid(61, 1, METRO, {'O': OUT, 'a': CHR[5], 'b': CHR[3], 'c': CHR[2], 'k': CHR[0], 'e': CHR[4], 'w': BRS[3], 'y': BRS[3]})
    c.grid(17, 1, DRIED, {'O': OUT, 'r': RED[2], 'R': RED[4], 'y': MUS[2], 'Y': MUS[4], 't': PLU[3], 'g': GRN[2], 'w': BLU[3], 'b': BLU[2], 'd': BLU[1], 'c': BLU[1]})
    # the stool
    for (x0, x1) in ((40, 36), (53, 57)):
        bar(c, (x0, 74), (x1, F + 6), 2, Q[4], Q[5])
    c.r(44, 72, 49, F + 3, OUT); c.r(45, 72, 48, F + 2, Q[3]); c.r(45, 72, 45, F + 2, Q[5]); bar(c, (46, 76), (46, F + 7), 2, Q[4], Q[5])
    c.on(rect(w, h, 34, 65, 59, 71) | ell(w, h, 46.5, 71, 13, 4), OUT); c.on(rect(w, h, 35, 66, 58, 70) | ell(w, h, 46.5, 70.6, 11.8, 3.2), RED[1]); c.on(ell(w, h, 46.5, 65, 13, 5), OUT); c.on(ell(w, h, 46.5, 65, 11.8, 3.9), RED[2]); c.on(ell(w, h, 44, 64, 7, 2), RED[3]); c.r(39, 63, 43, 63, RED[4]); c.px(46, 66, RED[0])
    for x in range(35, 59, 2):
        c.px(x, 71 if 38 < x < 55 else 69, MUS[2])
    return c


MAKE = {'bench_furn': bench_furn, 'in_bench': in_bench, 'chair_S': chair_S, 'case': case, 'desk': desk, 'desk_n': lambda: desk(True), 'table': table, 'table_n': lambda: table(True), 'clock': clock, 'piano': piano, 'piano_n': lambda: piano(True)}
FEET = {'bench_furn': (43, 71), 'in_bench': (53, 84), 'chair_S': (24, 59), 'case': (32, 97), 'desk': (41, 70), 'desk_n': (41, 70), 'table': (43, 60), 'table_n': (43, 60), 'clock': (20, 103), 'piano': (47, 84), 'piano_n': (47, 84)}
closed(MAKE, FEET)
