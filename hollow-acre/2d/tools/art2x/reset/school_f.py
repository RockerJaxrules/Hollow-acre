"""school_f.py: the schoolroom. Cora Vance has taught in it since she stopped sitting in it: six desks of three makes, a stove with a rail round it, a table for what children bring
in from the hedge, and a slate as wide as a cart.

13 paces by 7. roomkit_f.py gives the beam, the side walls and the boards of the floor; every piece of furniture and everything on the wall is drawn here by itself. Light from the
upper left. Children come here: nothing in this room is meant to frighten anybody.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge, a round with an outline, a thin shade on the wall: lines, not furniture

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#54331f', '#805634', '#a27147', '#b98a58', '#d4a873']                                   # pine boards, scrubbed on Saturdays
FLOORC = '#a27147'
MAP = ['#5a3820', '#8a5c34', '#b98448', '#d8a662', '#f0ca8a']                                   # maple: the small desks
CHR = ['#34140f', '#5c261c', '#83392a', '#a8533a', '#cc7c56']                                   # cherry: hers
PIN = ['#5e3e22', '#93673a', '#c0914f', '#dcb372', '#f2d79c']                                   # pine
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']                        # cast iron
PAP = ['#a89a78', '#cdbf98', '#e6dab6', '#f8f0d8']
CRM = ['#8a7a5c', '#b3a27c', '#d3c49c', '#e4d7b2', '#f2e9cc']                                   # the wall above the rail
RED = ['#3a1917', '#5e2a24', '#7e3c31', '#99523f', '#b97256']                                   # and under it: what was left over from painting the outside
WP, DP, DOOR, WIN = 13, 7, 6.5, (3.5, 10.05)


def tone(c, k, col, a):
    """what's there already, taken a step towards another colour"""
    for q in np.unique(c.a[k][:, :3], axis=0):
        c.on(k & (c.a[..., :3] == q).all(-1) & c.m, M('#%02x%02x%02x' % tuple(q), col, a))


# ---------------------------------------------------------------- where they sit
def desk1(v=0):
    """the good kind, out of a catalogue: cast iron sides with a scroll in them, a sloped maple lid, an inkwell let into its top edge, a seat on a stalk. Somebody's copybook is on it;
    on the other (v 1) a paper boat, and a fish cut in the lid. Canvas 40 x 50, foot (20, 45)"""
    c = Cv(40, 50)
    F = 45
    ys, xs = grid(40, 50)
    c.r(8, 22, 31, 33, '#1c1418')                                                                        # the dark under it
    # the box: a slot for books, two in it
    c.r(4, 20, 35, 30, OUT); c.r(5, 21, 34, 29, MAP[1]); c.r(7, 22, 32, 27, '#241614')
    c.r(9, 23, 20, 27, OUT); c.r(10, 24, 19, 25, '#8c3b34'); c.r(10, 26, 19, 26, PAP[2]); c.r(22, 25, 30, 27, OUT); c.r(23, 26, 29, 26, '#d8b04c')
    c.r(5, 28, 34, 29, MAP[2])
    # the iron: a side each, an S in it, a foot screwed to the floor
    for (x, d) in ((4, 1), (35, -1)):
        a, b = (x, x + 4) if d > 0 else (x - 4, x)
        c.r(a, 28, b, F, OUT); c.r(a + 1, 28, b - 1, F - 1, IRN[2]); c.r(a + 1, 28, a + 1, F - 1, IRN[4])
        bar(c, (x + d * 9 - (d < 0), 31), (x + d * 4 - (d < 0), 37), 2, IRN[3], IRN[4])                          # one stay, corner to corner
        c.r(min(x - d, x + d * 8), F - 3, max(x - d, x + d * 8), F, OUT); c.r(min(x, x + d * 7), F - 2, max(x, x + d * 7), F - 1, IRN[3]); c.r(min(x, x + d * 7), F - 2, max(x, x + d * 7), F - 2, IRN[4])
    # the lid: a flat strip at the back, then down towards you
    t = poly(40, 50, [(6, 3), (33, 3), (37, 21), (2, 21)]); c.on(t, OUT); i = t & ~edge(t)
    c.on(i, MAP[3]); c.on(i & (ys < 8), MAP[2]); c.on(i & (ys == 4), MAP[4]); c.on(i & (ys == 8), MAP[1]); c.on(i & (ys == 9), MAP[4]); c.on(i & (xs > 32) & (ys > 9), MAP[2]); c.on(i & (ys == 20), MAP[4])
    for (x, y, n) in ((7, 12, 6), (26, 17, 7), (6, 17, 4)):
        c.r(x, y, x + n, y, MAP[2])
    c.r(10, 6, 21, 6, MAP[1])                                                                             # the groove for a pen
    disc(c, 29, 5.5, 2.4, 1.6, IRN[4]); c.r(28, 5, 30, 5, '#1a2236')
    if v:
        c.grid(24, 12, '.ooo..o\noo.oooo\n.oooo.o\n......', {'o': MAP[1]})
        c.grid(6, 5, '......kk......\n.....kwpk.....\n....kwwppk....\n....kwwppk....\n...kwwwpppk...\n...kwwwpppk...\nkkkkkkkkkkkkkk\nkwwwwwwwwwwppk\n.kwwwwwwwwppk.\n..kwwwwwwppk..\n...kkkkkkkk...', {'k': OUT, 'w': PAP[3], 'p': PAP[1]}); c.r(9, 16, 17, 16, MAP[1])
    else:
        # the copybook, open
        b = poly(40, 50, [(10, 11), (19, 10), (20, 11), (28, 11), (29, 18), (20, 18), (19, 18), (8, 18)]); c.on(b, OUT); i = b & ~edge(b); c.on(i, PAP[3]); c.on(i & (xs == 19), PAP[1]); c.on(i & (ys == 17), PAP[2])
        for y in (13, 15):
            c.r(12, y, 16, y, '#6f86a8'); c.r(22, y, 26 - (y == 15) * 2, y, '#6f86a8')
    # the seat: a flat board on one iron arm, a round foot to it
    c.r(18, 31, 21, F, OUT); c.r(19, 31, 19, F - 1, IRN[4]); c.r(20, 31, 20, F - 1, IRN[2]); c.on(ell(40, 50, 19.5, F, 6.4, 2.4), OUT); c.on(ell(40, 50, 19.5, F - .4, 5.4, 1.4), IRN[3]); c.r(16, F - 1, 19, F - 1, IRN[5])
    s = poly(40, 50, [(12, 32), (27, 32), (30, 38), (30, 41), (9, 41), (9, 38)]); c.on(s, OUT); i = s & ~edge(s); c.on(i, PIN[3]); c.on(i & (ys == 33), PIN[4]); c.on(i & (ys == 38), PIN[4]); c.on(i & (ys > 38), PIN[1]); c.r(14, 36, 24, 36, PIN[2])
    return c


def desk2(v=0):
    """the old kind: a box on four square legs that somebody's grandfather nailed up, its lid gone dark and cut about: a game of noughts and crosses, a heart. A jam jar of pencils, a
    three-legged stool; or (v 1) a ladder of owners' marks and five conkers in a row. Canvas 42 x 54, foot (21, 49)"""
    c = Cv(42, 54)
    F = 49
    ys, xs = grid(42, 54)
    O = ['#33201a', '#5a3a28', '#7e5638', '#9d7149', '#bf9465']
    for x in (7, 31):
        c.box(x, 26, x + 4, F - 4, O[0]); c.r(x + 1, 27, x + 1, F - 5, O[1])
    c.r(9, 28, 33, 36, '#1c1418')
    for x in (3, 34):
        c.box(x, 28, x + 5, F, O[2]); c.r(x + 1, 29, x + 1, F - 1, O[4]); c.r(x + 4, 29, x + 4, F - 1, O[1]); c.r(x + 1, F - 2, x + 4, F - 1, O[1])
    c.r(8, 40, 34, 43, OUT); c.r(9, 41, 33, 42, O[2]); c.r(9, 41, 33, 41, O[3])                               # the bar your boots go on, worn hollow
    c.r(16, 41, 26, 41, O[4])
    c.r(2, 23, 39, 33, OUT); c.r(3, 24, 38, 32, O[2]); c.r(3, 24, 38, 24, O[1]); c.r(3, 32, 38, 32, O[1]); c.r(5, 28, 14, 28, O[1]); c.r(24, 30, 35, 30, O[1])
    c.r(18, 27, 23, 30, OUT); c.r(19, 28, 22, 29, BRS[2]); c.px(19, 28, BRS[3])                             # a hasp
    t = poly(42, 54, [(5, 7), (36, 7), (40, 24), (1, 24)]); c.on(t, OUT); i = t & ~edge(t)
    c.on(i, O[3]); c.on(i & (ys < 12), O[2]); c.on(i & (ys == 8), O[4]); c.on(i & (ys == 12), O[1]); c.on(i & (ys == 13), O[4]); c.on(i & (ys == 23), O[4]); c.on(i & (xs > 34) & (ys > 13), O[2])
    for (x, y, n) in ((5, 20, 5), (27, 21, 8), (28, 15, 6)):
        c.r(x, y, x + n, y, O[2])
    if v:
        for k, y in enumerate((15, 17, 19, 21)):                                                             # every owner's mark, one under the other
            c.r(8 - k // 2, y, 11 + (3, 1, 4, 2)[k], y, O[1]); c.px(16 - k, y, O[1])
        for k in range(5):
            x = 19 + k * 4; c.on(ell(42, 54, x, 17 - k % 2, 2.4, 2.4), OUT); c.on(ell(42, 54, x, 17 - k % 2, 1.4, 1.4), '#8a3a20'); c.px(x - 1, 16 - k % 2, '#e09468'); c.px(x, 18 - k % 2, '#d8b888')
        c.r(8, 5, 20, 11, OUT); c.r(9, 6, 19, 8, '#4c7258'); c.r(9, 6, 19, 6, '#8cb08c'); c.r(9, 9, 19, 10, PAP[2]); c.r(9, 10, 19, 10, PAP[0]); c.r(11, 7, 14, 7, '#e4c468')       # a reader, shut
    else:
        for x in (11, 15):                                                                                     # noughts and crosses
            c.r(x, 14, x, 22, O[1])
        for y in (16, 19):
            c.r(8, y, 18, y, O[1])
        for (x, y) in ((9, 14), (13, 17), (17, 20)):
            c.px(x, y, O[1]); c.px(x + 1, y + 1, O[1]); c.px(x + 1, y, O[1])
        c.grid(23, 16, 'o.o\nooo\n.o.', {'o': O[1]})
        # a jam jar of pencils
        for (x, y, q) in ((28, 3, '#d8a02c'), (30, 2, '#b43c34'), (32, 4, '#4a7a9c')):
            c.r(x - 1, y - 1, x + 1, 9, OUT)
        for (x, y, q) in ((28, 3, '#d8a02c'), (30, 2, '#b43c34'), (32, 4, '#4a7a9c')):
            c.r(x, y, x, 9, q); c.px(x, y, PAP[2])
        c.r(27, 8, 33, 14, OUT); c.r(28, 9, 32, 13, '#8fb0b0'); c.r(28, 9, 28, 13, '#d4e6e0'); c.r(32, 9, 32, 13, '#5f8488')
    # the stool
    for (a, e) in (((15, 42), (12, F)), ((26, 42), (29, F)), ((21, 42), (21, F + 1))):
        bar(c, a, e, 2, PIN[2], PIN[3])
    c.on(ell(42, 54, 21, 41, 9.6, 3.4), OUT); c.on(ell(42, 54, 21, 39, 9.6, 3.6), OUT); c.on(ell(42, 54, 21, 41, 8.6, 2.2), PIN[1]); c.on(ell(42, 54, 21, 39, 8.6, 2.6), PIN[3]); c.on(ell(42, 54, 19.6, 38.4, 5.4, 1.2), PIN[4])
    return c


def desk3(v=0):
    """the long one, for two who can be trusted to sit together: an iron end each side with one long foot, a birch board hung between them to sit on, gone pale in two places. A slate with
    a flower on one half and a copybook on the other; or (v 1) a picture book and a slate with a boat. A line's scratched down the middle by agreement. Canvas 74 x 56, foot (37, 50)"""
    c = Cv(74, 56)
    F = 50
    ys, xs = grid(74, 56)
    BI = ['#8c6c44', '#c4a478', '#e2c898', '#f2e0b8', '#fdf3d8']
    # the box: two slots for books
    c.r(9, 26, 64, 33, '#1c1418')
    c.r(6, 20, 67, 29, OUT); c.r(7, 21, 66, 28, MAP[1]); c.r(10, 22, 35, 26, '#241614'); c.r(38, 22, 63, 26, '#241614'); c.r(7, 27, 66, 28, MAP[2])
    for (x, n, q, l) in ((13, 13, '#4c7258', '#86a878'), (43, 11, '#5a76a4', '#90acd0')):
        c.r(x, 23, x + n, 26, OUT); c.r(x + 1, 24, x + n - 1, 24, l); c.r(x + 1, 25, x + n - 1, 25, q)
    # the iron: a side, a foot that runs forward, and that's all there is on the floor
    for (x, s) in ((5, 1), (64, -1)):
        c.r(x, 28, x + 4, F - 3, OUT); c.r(x + 1, 28, x + 3, F - 3, IRN[2]); c.r(x + 1, 28, x + 1, F - 3, IRN[4])
        a = x - (0 if s > 0 else 5); c.r(a - 1, F - 4, a + 10, F, OUT); c.r(a, F - 3, a + 9, F - 1, IRN[3]); c.r(a, F - 3, a + 9, F - 3, IRN[5]); c.r(a, F - 1, a + 9, F - 1, IRN[1])
    # the lid
    t = poly(74, 56, [(8, 3), (65, 3), (69, 21), (4, 21)]); c.on(t, OUT); i = t & ~edge(t)
    c.on(i, MAP[3]); c.on(i & (ys < 8), MAP[2]); c.on(i & (ys == 4), MAP[4]); c.on(i & (ys == 8), MAP[1]); c.on(i & (ys == 9), MAP[4]); c.on(i & (xs > 64) & (ys > 9), MAP[2]); c.on(i & (ys == 20), MAP[4])
    for (x, y, n) in ((60, 13, 5), (8, 17, 3), (30, 11, 4), (41, 18, 3)):
        c.r(x, y, x + n, y, MAP[2])
    for y in range(9, 20):
        if y not in (12, 17):
            c.px(36 + (y > 14), y, MAP[1])                                                                 # my half, your half
    for x in (31, 60):
        disc(c, x, 5.5, 2.4, 1.6, IRN[4]); c.r(x - 1, 5, x + 1, 5, '#1a2236')

    def slate(x, rows, pal):
        s = poly(74, 56, [(x + 2, 7), (x + 19, 7), (x + 20, 19), (x, 19)]); c.on(s, OUT); c.on(s & ~edge(s), PIN[3]); s = poly(74, 56, [(x + 4, 9), (x + 17, 9), (x + 18, 17), (x + 3, 17)]); c.on(s, '#2b3338'); c.r(x + 4, 9, x + 17, 9, '#1a2024'); c.grid(x + 7, 10, rows, pal)

    def book(x, l, r):
        b = poly(74, 56, [(x + 2, 11), (x + 10, 10), (x + 11, 10), (x + 19, 11), (x + 21, 18), (x + 11, 18), (x + 10, 18), (x, 18)]); c.on(b, OUT); i = b & ~edge(b); c.on(i, PAP[3]); c.on(i & (xs == x + 10), PAP[1]); c.on(i & (ys == 17), PAP[2]); l(x + 3); r(x + 13)

    def lines(x):
        for y in (12, 14, 16):
            c.r(x, y, x + 5 - (y == 16) * 2, y, '#6f86a8')

    def picture(x):
        c.r(x, 12, x + 5, 16, '#8cc0d0'); c.r(x, 15, x + 5, 16, '#6f9a54'); c.r(x + 1, 13, x + 2, 15, '#c04838'); c.px(x + 4, 12, '#f0c850')
    if v:
        book(10, picture, lines); slate(41, '...w...\n..ww...\n.www...\n...w...\nwwwwwww\n.wwwww.\nb.bb.bb', {'w': '#f0e6e0', 'b': '#88b0c8'})
    else:
        slate(11, '..w.w..\n.wwwww.\n..wyw..\n.wwwww.\n..wgw..\n...g...\n..gg...', {'w': '#f0e6e0', 'y': '#f0c850', 'g': '#8cc090'}); book(41, lines, lines)
    # the board you both sit on: paler, lower, in front, a hollow each
    for x in (9, 61):
        c.r(x, 37, x + 3, 41, OUT); c.r(x + 1, 38, x + 2, 40, IRN[3])
    s = poly(74, 56, [(14, 34), (59, 34), (63, 41), (63, 45), (10, 45), (10, 41)]); c.on(s, OUT); i = s & ~edge(s); c.on(i, BI[2]); c.on(i & (ys == 35), BI[3]); c.on(i & (ys == 41), BI[4]); c.on(i & (ys > 41), BI[0]); c.on(i & (ys == 42), BI[1])
    for x in (24, 49):
        c.on(ell(74, 56, x, 38, 8.4, 2), BI[1]); c.on(ell(74, 56, x, 38.7, 7.4, 1.3), BI[3])
    return c


def hers():
    """Miss Vance's desk: cherry, three panels to the front of it, turned feet, squared by herself every morning. The register, shut, a brass bell with a black handle, an ink pad, an inkstand, and one red
    apple that is never the same apple. Canvas 76 x 64, foot (38, 58)"""
    c = Cv(76, 64)
    F = 58
    ys, xs = grid(76, 64)
    # feet: bun-shaped
    for x in (8, 67):
        c.r(x - 3, F - 7, x + 3, F - 4, OUT); disc(c, x, F - 3, 3, 2.4, CHR[2]); c.r(x - 2, F - 5, x, F - 4, CHR[4])
    c.r(12, F - 7, 63, F - 2, '#1c1014')
    # the front: a frame round three raised panels, a plinth
    c.r(4, 27, 71, F - 5, OUT); c.r(5, 28, 70, F - 6, CHR[2]); c.r(5, 28, 70, 29, CHR[0]); c.r(5, 28, 5, F - 6, CHR[4]); c.r(70, 30, 70, F - 6, CHR[1])
    for (a, b) in ((9, 25), (29, 46), (50, 66)):
        c.r(a, 31, b, 47, CHR[0]); c.r(a + 1, 32, b, 47, CHR[1]); c.r(a + 2, 33, b - 1, 46, CHR[3]); c.r(a + 2, 33, b - 1, 33, CHR[4]); c.r(a + 2, 33, a + 2, 46, CHR[4]); c.r(b - 1, 34, b - 1, 46, CHR[2]); c.r(a + 3, 46, b - 1, 46, CHR[2])
    for (x, y, n) in ((33, 37, 6), (37, 41, 7), (55, 36, 4), (53, 40, 9), (58, 43, 5)):                       # each its own board
        c.r(x, y, x + n, y, CHR[2])
    c.r(9, 30, 25, 48, CHR[0])                                                                               # the left one's two drawers
    for y in (31, 40):
        c.r(9, y, 25, y + 7, CHR[3]); c.r(9, y, 25, y, CHR[4]); c.r(9, y, 9, y + 7, CHR[4]); c.r(9, y + 7, 25, y + 7, CHR[1]); c.r(15, y + 2, 19, y + 5, OUT); c.r(16, y + 3, 18, y + 4, BRS[2]); c.r(16, y + 3, 17, y + 3, BRS[3])
    c.r(12, 45, 14, 45, CHR[2])
    c.r(3, 49, 72, 53, OUT); c.r(4, 50, 71, 52, CHR[2]); c.r(4, 50, 71, 50, CHR[4]); c.r(4, 52, 71, 52, CHR[1])
    # the top
    t = poly(76, 64, [(6, 13), (69, 13), (74, 26), (74, 29), (1, 29), (1, 26)]); c.on(t, OUT); i = t & ~edge(t)
    c.on(i, CHR[3]); c.on(i & (ys == 14), CHR[4]); c.on(i & (ys == 26), CHR[4]); c.on(i & (ys > 26), CHR[1]); c.on(i & (xs > 66) & (ys < 26), CHR[2])
    for (x, y, n) in ((8, 23, 11), (36, 24, 18), (57, 17, 7)):
        c.r(x, y, x + n, y, CHR[2])
    # the bell, behind; before it the ink pad for her stamp (she stands at the other side and stamps the library books: work_f.py cora, who has the books and the stamp)
    c.r(24, 0, 28, 9, OUT); c.r(25, 1, 27, 8, '#2a2024'); c.r(25, 1, 25, 7, '#6a5a58'); c.r(24, 6, 28, 8, OUT); c.r(25, 7, 27, 7, BRS[3])
    b = poly(76, 64, [(24, 8), (28, 8), (30, 14), (32, 18), (32, 20), (20, 20), (20, 18), (22, 14)]); c.on(b, OUT); i = b & ~edge(b); c.on(i, BRS[2]); c.on(i & (xs < 25), BRS[3]); c.r(23, 12, 23, 17, '#fff0b0'); c.on(i & (xs > 28), BRS[1]); c.r(21, 19, 31, 19, BRS[3]); c.r(22, 21, 32, 21, CHR[1])
    c.r(23, 22, 31, 25, OUT); c.r(24, 23, 30, 24, '#7a2a3a'); c.r(24, 23, 30, 23, '#3a3c44')
    # the inkstand and a pen in it
    c.r(50, 13, 58, 19, OUT); c.r(51, 14, 57, 18, '#3c5a72'); c.r(51, 14, 57, 14, '#8ab0c0'); c.r(51, 15, 51, 18, '#8ab0c0'); c.r(52, 13, 56, 14, '#141a26')
    c.grid(53, 1, '......kkk.\n....kkwwwk\n...kwwwwk.\n..kwwwpwk.\n..kwwpwk..\n.kwwpwwk..\n.kwpwwk...\n.kpwkk....\n.kpk......\n.kk.......\nkpk.......\nkpk.......\n.k........', {'k': OUT, 'w': PAP[3], 'p': PAP[0]})          # the quill, bent over by its own weight
    # the register, shut, its ribbon out of it: what is done goes on top of it
    c.r(51, 20, 63, 25, OUT); c.r(52, 21, 62, 23, '#5a3a22'); c.r(52, 21, 62, 21, '#8a5c34'); c.r(52, 24, 62, 24, PAP[3]); c.r(60, 24, 61, 26, '#b03a34')
    # the apple
    c.r(64, 24, 70, 24, CHR[1]); disc(c, 67, 20.6, 3.2, 3.2, '#c23a30'); c.r(65, 19, 66, 20, '#f0a088'); c.r(68, 22, 69, 23, '#8a2224'); c.r(67, 15, 67, 17, OUT); c.r(68, 14, 70, 16, OUT); c.r(68, 15, 69, 15, '#6f9a4c')
    return c


def globe():
    """the world on a stand: paper over plaster, the seas gone the green of old bottles, a brass ring from pole to pole, a thumb-worn place where the children look for themselves.
    Canvas 38 x 62, foot (19, 57)"""
    c = Cv(38, 62)
    F = 57
    ys, xs = grid(38, 62)
    # three feet and a turned column
    bar(c, (17, 48), (7, F - 1), 3, CHR[2], CHR[4]); bar(c, (20, 48), (30, F - 1), 3, CHR[2], CHR[3]); bar(c, (18, 48), (18, F), 3, CHR[3], CHR[4], CHR[1])
    for (x, y) in ((3, F - 3), (29, F - 3), (16, F - 1)):                                                    # three toes, flat on the floor
        c.r(x, y, x + 6, y + 3, OUT); c.r(x + 1, y + 1, x + 5, y + 2, CHR[3]); c.r(x + 1, y + 1, x + 4, y + 1, CHR[4])
    c.r(16, 32, 21, 50, OUT); c.r(17, 32, 17, 49, CHR[4]); c.r(18, 32, 19, 49, CHR[3]); c.r(20, 32, 20, 49, CHR[1])
    for (y, r) in ((38, 3.6), (45, 4.2)):
        c.on(ell(38, 62, 18.5, y, r + 1, 2.9), OUT); c.on(ell(38, 62, 18.5, y, r, 1.9), CHR[3]); c.r(int(18.5 - r) + 1, y - 1, 18, y - 1, CHR[4])
    # the ring behind it, held at the bottom
    r = np.hypot(xs - 18.5, ys - 16.5)
    c.on((r < 16.4) & (r > 12.6), OUT); c.on((r < 15.4) & (r > 13.6), BRS[2]); c.on((r < 15.4) & (r > 13.6) & (xs + ys < 30), BRS[3]); c.on((r < 15.4) & (r > 13.6) & (xs + ys > 42), BRS[1])
    # the ball
    c.on(r < 13, OUT); b = r < 12
    SEA = ['#2f6266', '#46868a', '#69a8a4', '#a2d0c4']
    c.on(b, SEA[1]); c.on(b & (np.hypot(xs - 14.5, ys - 12) < 9.4), SEA[2]); c.on(b & (np.hypot(xs - 14.5, ys - 12.5) > 10.8), SEA[0])
    L = (poly(38, 62, [(9, 8), (15, 6), (18, 9), (15, 13), (13, 12), (14, 17), (10, 15), (8, 12)]) | poly(38, 62, [(12, 18), (17, 18), (18, 22), (15, 27), (13, 23)]) | poly(38, 62, [(21, 8), (27, 9), (30, 15), (27, 18), (24, 15), (22, 17), (20, 12)]) | poly(38, 62, [(23, 21), (27, 20), (27, 24), (24, 25)]))
    c.on(b & L, '#c9a05a'); c.on(b & L & (np.hypot(xs - 14.5, ys - 12) < 9.4), '#e6c680'); c.on(b & L & (np.hypot(xs - 14.5, ys - 12.5) > 10.8), '#946f3c')
    c.r(12, 6, 14, 6, SEA[3]); c.px(11, 7, SEA[3]); c.r(12, 10, 13, 10, PAP[3])
    # its axis, a knob at each end of it
    for (x, y) in ((11, 3), (26, 30)):
        c.r(x - 1, y, x + 2, y + 1, OUT); c.r(x, y - 1, x + 1, y + 2, OUT); c.r(x, y, x + 1, y + 1, BRS[2]); c.px(x, y, '#fff0b8')
    return c


def primers():
    """the primers: a low pine case, two shelves, every book in it older than its reader. On the top a jar of marbles with a card on it, and a tin pencil box. Canvas 62 x 62, foot (31, 57)"""
    c = Cv(62, 62)
    F = 57
    ys, xs = grid(62, 62)
    c.r(3, 19, 58, F, OUT); c.r(4, 20, 57, F - 1, PIN[2]); c.r(4, 20, 4, F - 1, PIN[4]); c.r(57, 20, 57, F - 1, PIN[1])
    c.r(7, 23, 54, 51, '#2a1a16')
    c.r(6, 36, 55, 39, OUT); c.r(7, 37, 54, 38, PIN[2]); c.r(7, 37, 54, 37, PIN[4])
    c.r(4, 52, 57, F - 1, PIN[2]); c.r(4, 52, 57, 52, PIN[4]); c.r(4, F - 1, 57, F - 1, PIN[1]); c.r(14, 54, 30, 54, PIN[1])
    # the books: thick and thin, some leaning on the next, a gap where one's out
    C_ = {'r': ('#6e2a28', '#a2443a', '#cf7a62'), 'b': ('#2c4260', '#4a6c92', '#84a6c0'), 'g': ('#2e4a38', '#4c7452', '#86a878'), 'y': ('#7a5a24', '#c09038', '#ecc870'), 'n': ('#4a3022', '#7c5434', '#ac8258'), 'c': ('#8a7c60', '#cabc94', '#f0e6c8')}
    for (y, row) in ((36, 'r5a b4d g3a c4c L7g y5b n4a r3d .1a b5a g3b c3e'), (52, 'n4d y3a b4e .1a r5b g5a c4c n3a L7r y4c b3d r4a')):
        x = 8
        for q in row.split():
            if q[0] == 'L':                                                                                # one that leans on the next
                d, m, l = C_[q[2]]; k = poly(62, 62, [(x - 1, y - 1), (x + 3, y - 1), (x + 7, y - 10), (x + 3, y - 12)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, m); c.on(i & ~np.roll(k & ~edge(k), 1, 1), l); x += 8; continue
            w, h = int(q[1]), {'a': 11, 'b': 9, 'c': 10, 'd': 7, 'e': 12}[q[2]]
            if q[0] != '.' and x + w < 54:
                d, m, l = C_[q[0]]
                c.r(x - 1, y - h - 1, x + w, y - 1, OUT); c.r(x, y - h, x + w - 1, y - 1, m); c.r(x, y - h, x, y - 1, l); c.r(x + w - 1, y - h, x + w - 1, y - 1, d)
                if w > 3:
                    c.r(x + 1, y - h + 2, x + w - 2, y - h + 2, l); c.r(x + 1, y - 3, x + w - 2, y - 3, d)
                x += w + 1
            else:
                x += w + 1
    # its top
    t = poly(62, 62, [(5, 12), (56, 12), (60, 19), (60, 21), (1, 21), (1, 19)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, PIN[3]); c.on(i & (ys == 13), PIN[4]); c.on(i & (ys > 18), PIN[1]); c.on(i & (ys == 18), PIN[4])
    # the marbles: a big jar, two thirds full, a label tied to its neck
    c.r(7, 1, 23, 18, OUT); c.r(8, 5, 22, 17, '#c2d8d0'); c.r(7, 1, 23, 4, OUT); c.r(8, 2, 22, 3, '#8f969d'); c.r(8, 2, 22, 2, '#c4cac8')
    for k, (x, y) in enumerate(((8, 15), (11, 15), (14, 15), (17, 15), (20, 15), (9, 12), (12, 12), (15, 12), (18, 12), (11, 9), (14, 9), (17, 9))):
        q = ('#3f74b4', '#c8443c', '#e4b03c', '#4c8c58', '#3f74b4', '#e07c3c', '#8a5a9c', '#4c8c58', '#c8443c', '#e4b03c', '#3f74b4', '#e07c3c')[k]
        c.r(x, y, x + 2, y + 2, M(q, '#201018', .35)); c.r(x, y, x + 1, y + 1, q); c.px(x, y, M(q, '#ffffff', .65))
    c.r(8, 5, 8, 14, '#eef8f2'); c.r(21, 5, 22, 11, '#9cb8b0')
    c.r(11, 7, 19, 12, OUT); c.r(12, 8, 18, 11, PAP[3]); c.r(13, 9, 17, 9, '#6a5a4a'); c.r(13, 10, 15, 10, '#6a5a4a'); c.r(8, 5, 22, 5, PAP[1])          # its card, tied flat to the front of it
    # the pencil box
    c.r(32, 9, 53, 17, OUT); c.r(33, 10, 52, 12, '#d86a4c'); c.r(33, 10, 52, 10, '#f0a07c'); c.r(33, 13, 52, 16, '#a23c30'); c.r(33, 13, 52, 13, OUT); c.r(41, 12, 44, 14, OUT); c.r(42, 13, 43, 13, BRS[3])
    return c


def nature():
    """the table for whatever comes in from the hedge: a nest with three blue eggs that the bird had left, a jam jar with a sprig of the hedge in it, a cone, a toadstool drawn before it
    was put out again, a feather. White paint, chipped to the green before it. Canvas 76 x 58, foot (38, 53)"""
    c = Cv(76, 58)
    F = 53
    ys, xs = grid(76, 58)
    W = ['#5e6a5e', '#98a290', '#c6cab4', '#e4e4d0', '#f8f6e8']
    G = '#6f8f6c'
    for x in (12, 60):
        c.r(x, 30, x + 4, F - 5, OUT); c.r(x + 1, 30, x + 3, F - 6, W[0])
    c.r(12, 32, 63, 38, '#231a1a')
    for (x, g) in ((5, 41), (66, 46)):                                                                       # turned legs
        c.r(x - 1, 32, x + 5, F, OUT); c.r(x, 32, x + 4, F - 1, W[2]); c.r(x, 32, x, F - 1, W[4]); c.r(x + 4, 32, x + 4, F - 1, W[1])
        c.r(x, 38, x + 4, 38, W[0]); c.r(x, 40, x + 4, 40, W[0]); c.r(x, F - 6, x + 4, F - 6, W[0]); c.grid(x + 1, g, 'g.\ngg\n.g\ngg' if x < 30 else '.g\ngg\ng.', {'g': G})
    c.r(3, 27, 72, 34, OUT); c.r(4, 28, 71, 33, W[2]); c.r(4, 28, 71, 28, W[1]); c.r(4, 33, 71, 33, W[1])
    c.r(29, 28, 46, 33, W[1]); c.r(30, 29, 45, 32, W[3]); c.r(36, 30, 39, 31, OUT); c.r(37, 30, 38, 30, BRS[3]); c.grid(11, 29, '.gg...\nggggg.\n.gg.gg', {'g': G}); c.grid(57, 30, '..gg.g.\n.ggggg.\n...gg..', {'g': G})
    t = poly(76, 58, [(6, 13), (69, 13), (74, 25), (74, 28), (1, 28), (1, 25)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, W[3]); c.on(i & (ys == 14), W[4]); c.on(i & (ys == 25), W[4]); c.on(i & (ys > 25), W[1]); c.on(i & (xs > 68) & (ys < 25), W[2])
    c.grid(6, 25, '..g...\ngggg.g\n.gg...', {'g': G}); c.grid(50, 26, '.gg.ggg\n...gg..', {'g': G}); c.r(27, 23, 38, 23, W[2]); c.r(58, 16, 65, 16, W[2])
    # the nest
    NS = ['#3c2818', '#6e4c2c', '#9c7444', '#c8a068']
    c.on(ell(76, 58, 17, 24, 11, 1.8), W[1]); c.on(ell(76, 58, 16.5, 18, 11.4, 6.2), OUT); c.on(ell(76, 58, 16.5, 18, 10.4, 5.2), NS[2])
    for (x, y, n, q) in ((8, 19, 6, 1), (15, 21, 8, 1), (10, 22, 4, 0), (19, 19, 5, 3), (7, 17, 3, 3), (22, 20, 3, 0), (12, 20, 4, 3), (17, 22, 4, 3)):
        c.r(x, y, x + n, y, NS[q])
    c.on(ell(76, 58, 16.5, 15.4, 8.4, 3.4), NS[0]); c.on(ell(76, 58, 16.5, 16.4, 7.4, 2.4), NS[1])
    for (x, y) in ((12, 15), (17, 14), (21, 15)):
        c.on(ell(76, 58, x, y, 2.9, 2.5), OUT); c.on(ell(76, 58, x, y, 2, 1.7), '#6cb4c0'); c.r(x - 1, y - 1, x, y - 1, '#c4ecec')
    c.r(7, 13, 9, 13, NS[2]); c.r(24, 12, 26, 12, NS[2])                                                       # straws that won't lie down
    # the jar: a sprig of the hedge in water, hips on it
    c.r(33, 6, 44, 24, OUT); c.r(34, 7, 43, 23, '#a9c6bf'); c.r(34, 7, 35, 23, '#e2f2ec'); c.r(43, 8, 43, 23, '#6f9490'); c.r(34, 17, 43, 17, '#d8eeea'); c.r(36, 18, 42, 23, '#88b0ac'); c.r(32, 6, 45, 8, OUT); c.r(33, 7, 44, 7, '#d8eeea')
    for (a, e) in (((38, 22), (38, 8)), ((38, 10), (34, 3)), ((39, 10), (43, 2))):
        n = max(abs(a[0] - e[0]), abs(a[1] - e[1]))
        for k in range(n + 1):
            c.px(round(a[0] + (e[0] - a[0]) * k / n), round(a[1] + (e[1] - a[1]) * k / n), '#5a3c22')
    for (x, y, l) in ((30, 3, 1), (36, 0, 0), (40, 4, 1), (45, 3, 0), (33, 6, 0)):                             # leaves
        c.r(x - 1, y, x + 4, y + 1, OUT); c.r(x, y - 1, x + 3, y + 2, OUT); c.r(x, y, x + 3, y + 1, '#4f7e3e'); c.r(x + l, y, x + 1 + l, y, '#86b45c')
    for (x, y) in ((34, 1), (43, 1), (39, 7)):                                                                # hips
        c.r(x - 1, y, x + 2, y + 1, OUT); c.r(x, y - 1, x + 1, y + 2, OUT); c.r(x, y, x + 1, y + 1, '#c8443c'); c.px(x, y, '#f0a088')
    # the cone, the toadstool, the feather
    k = ell(76, 58, 52, 19, 4, 5.4); c.on(ell(76, 58, 52, 19, 5, 6.4), OUT); c.on(k, '#7a5030')
    for y in range(14, 25, 3):
        for x in range(47 + (y // 3) % 2 * 2, 58, 4):
            if k[y, x]:
                c.px(x, y, '#c0905c'); c.px(x + 1, y, '#c0905c') if k[y, x + 1] else None; c.px(x, y + 1, '#4a2e1e') if k[y + 1, x] else None
    c.r(62, 18, 66, 24, OUT); c.r(63, 18, 65, 23, PAP[2]); c.r(63, 18, 63, 23, PAP[3])
    k = ell(76, 58, 64, 17, 5.4, 5.4) & (ys < 19); c.on(k, OUT); k = ell(76, 58, 64, 17, 4.4, 4.4) & (ys < 18); c.on(k, '#b0603c'); c.on(k & (xs < 63) & (ys < 16), '#dc9466'); c.r(61, 17, 67, 17, '#7c3c2a')
    for t_ in range(14):
        c.px(24 + t_, 25 - t_ // 7, '#4c5a78' if t_ < 10 else PAP[3])
    return c


def abacus():
    """for sums you can push about: a beech frame on two feet, six wires, ten wooden beads to a wire, each wire's its own colour and nobody has ever put them all back. Canvas 52 x 62, foot (26, 57)"""
    c = Cv(52, 62)
    F = 57
    B = ['#6a4426', '#a87444', '#d0a068', '#eccb96']
    for x in (4, 41):                                                                                       # feet, set across
        c.on(poly(52, 62, [(x - 2, F - 5), (x + 8, F - 5), (x + 10, F), (x - 4, F)]), OUT); c.r(x - 1, F - 4, x + 7, F - 3, B[3]); c.r(x - 2, F - 2, x + 8, F - 1, B[1])
    c.r(6, 48, 45, 52, OUT); c.r(7, 49, 44, 51, B[1]); c.r(7, 49, 44, 49, B[2])
    S_ = ((3, '#c8443c'), (7, '#e4a838'), (5, '#4a7ab0'), (2, '#5c9654'), (8, '#d87840'), (4, '#ece2c4'))
    for r, (n, q) in enumerate(S_):                                                                         # n to the left, the others pushed over; between them the bare wire
        y = 12 + r * 6; c.r(8, y, 43, y, '#b4babc')
        for x in [8 + i * 3 for i in range(n)] + [40 - i * 3 for i in range(9 - n)]:
            c.r(x, y - 1, x + 3, y + 1, OUT); c.r(x + 1, y - 2, x + 2, y + 2, OUT)
        for x in [8 + i * 3 for i in range(n)] + [40 - i * 3 for i in range(9 - n)]:
            c.r(x + 1, y - 1, x + 2, y + 1, q); c.px(x + 1, y - 1, M(q, '#ffffff', .6)); c.r(x + 1, y + 1, x + 2, y + 1, M(q, '#201018', .4))
    for x in (4, 43):
        c.r(x, 6, x + 4, F - 4, OUT); c.r(x + 1, 6, x + 3, F - 5, B[2]); c.r(x + 1, 6, x + 1, F - 5, B[3]); c.r(x + 3, 6, x + 3, F - 5, B[1])
    c.r(2, 2, 49, 8, OUT); c.r(3, 3, 48, 4, B[3]); c.r(3, 5, 48, 7, B[2]); c.r(3, 7, 48, 7, B[1]); c.r(20, 5, 28, 5, B[1])
    return c


def boots():
    """a bench to sit on while somebody does up your laces, and what's come off by the door: red boots, brown boots, blue galoshes; a dinner tin on it. Canvas 76 x 48, foot (38, 43)"""
    c = Cv(76, 48)
    F = 43
    ys, xs = grid(76, 48)
    SH = [M(FLOORC, '#2a1712', a) for a in (.72, .58, .42, .26)]                                          # its shade on the boards, thinner as it comes out
    for (y0, y1, q) in ((22, 27, 0), (28, 31, 1), (32, 34, 2), (35, 36, 3)):
        c.r(10, y0, 65, y1, SH[q])
    c.on(rect(76, 48, 10, 37, 65, 37) & (xs % 2 == 0), SH[3])
    for x in (12, 59):
        c.r(x, 24, x + 4, F - 8, OUT); c.r(x + 1, 24, x + 3, F - 9, PIN[0])
    for x in (5, 66):
        c.r(x, 22, x + 5, F, OUT); c.r(x + 1, 23, x + 4, F - 1, PIN[2]); c.r(x + 1, 23, x + 1, F - 1, PIN[4]); c.r(x + 4, 23, x + 4, F - 1, PIN[1])
    t = poly(76, 48, [(7, 9), (68, 9), (73, 20), (73, 24), (2, 24), (2, 20)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, PIN[3]); c.on(i & (ys == 10), PIN[4]); c.on(i & (ys == 20), PIN[4]); c.on(i & (ys > 20), PIN[1]); c.on(i & (xs > 67) & (ys < 20), PIN[2])
    c.r(5, 15, 70, 15, PIN[2]); c.r(12, 12, 27, 12, PIN[2]); c.r(18, 18, 36, 18, PIN[2]); c.r(62, 17, 67, 17, PIN[2])

    def boot(x, k, h, cuff=None):
        c.r(x, F - h, x + 6, F, OUT); c.r(x, F - 5, x + 9, F, OUT)
        c.r(x + 1, F - h + 1, x + 5, F - 1, k[1]); c.r(x + 1, F - h + 1, x + 1, F - 2, k[2]); c.r(x + 5, F - 4, x + 8, F - 2, k[1]); c.r(x + 6, F - 4, x + 7, F - 4, k[2]); c.r(x + 1, F - 1, x + 8, F - 1, k[0])
        if cuff:
            c.r(x + 1, F - h + 1, x + 5, F - h + 2, cuff)
    RD, BR, BL = ('#6e1e20', '#b8382f', '#e47860'), ('#3c2418', '#7a4a2c', '#b0784a'), ('#2c4260', '#4a6c92', '#90b0cc')
    boot(13, RD, 12, PAP[2]); boot(20, RD, 12, PAP[2])
    boot(31, BR, 9); boot(38, BR, 9)
    boot(48, BL, 7); boot(55, BL, 7)
    # the dinner tin, its lid's wire up
    c.r(45, 18, 63, 18, PIN[1]); c.r(48, 2, 59, 4, OUT); c.r(49, 3, 58, 3, IRN[4]); c.r(48, 3, 49, 7, OUT); c.r(58, 3, 59, 7, OUT)
    c.r(45, 6, 62, 17, OUT); c.r(46, 7, 61, 10, '#6f98a8'); c.r(46, 7, 61, 7, '#b8d4d8'); c.r(46, 11, 61, 11, OUT); c.r(46, 12, 61, 16, '#48707f'); c.r(46, 12, 46, 16, '#8ab0bc'); c.r(52, 11, 55, 13, BRS[3])
    return c


def stove(lit=False):
    """the stove: a tall square one, cast with diamonds on its door, a window of mica over them, a kettle on it for damp mittens to steam beside; round its feet a low iron kerb
    with a brass rail along the top, as far in as anybody under twelve may go. Canvas 58 x 130, foot (29, 124)"""
    c = Cv(58, 130)
    F = 124
    ys, xs = grid(58, 130)
    BK = ['#15141a', '#26262f', '#3b3d48', '#565b66', '#7e858d', '#b4bbbc']
    # the pipe, a damper in it, a collar at the wall's top
    c.r(33, 0, 43, 70, OUT); c.r(34, 1, 42, 69, BK[2]); c.r(34, 1, 34, 69, BK[3]); c.r(35, 1, 36, 69, BK[4]); c.r(41, 1, 42, 69, BK[1])
    for y in (22, 48):
        c.r(32, y, 44, y + 4, OUT); c.r(33, y + 1, 43, y + 3, BK[3]); c.r(34, y + 1, 36, y + 3, BK[5]); c.r(41, y + 1, 43, y + 3, BK[1])
    c.r(43, 57, 47, 59, OUT); c.r(43, 58, 47, 58, BK[4]); c.r(46, 54, 50, 62, OUT); c.r(47, 55, 49, 61, BK[3]); c.r(47, 55, 47, 61, BK[5])          # the damper's key, flat
    c.r(28, 0, 48, 5, OUT); c.r(29, 1, 47, 4, BK[3]); c.r(29, 1, 47, 1, BK[4]); c.r(30, 2, 35, 3, BK[5]); c.r(44, 2, 47, 4, BK[1]); c.r(31, 5, 45, 7, OUT); c.r(32, 6, 44, 6, BK[2])          # and the plate where it goes up through
    # the top: a plate, a ring, the kettle
    t = poly(58, 130, [(13, 66), (45, 66), (49, 74), (49, 78), (9, 78), (9, 74)]); c.on(t, OUT); i = t & ~edge(t); c.on(i, BK[2]); c.on(i & (ys == 67), BK[4]); c.on(i & (ys == 74), BK[5]); c.on(i & (ys > 74), BK[1])
    c.r(33, 66, 43, 70, OUT); c.r(34, 66, 42, 69, BK[3]); c.r(35, 66, 36, 69, BK[5])
    k = ell(58, 130, 21, 66, 8.4, 6.4) | rect(58, 130, 13, 67, 29, 71); c.on(k, OUT); i = ell(58, 130, 21, 66, 7.4, 5.4) | rect(58, 130, 14, 67, 28, 70); c.on(i, '#5a86a0'); c.on(i & (xs < 17), '#8fb8c8'); c.on(i & (xs > 25), '#3c6078'); c.r(16, 63, 17, 66, '#e0f0f0'); c.r(15, 70, 27, 70, '#34526a')
    c.r(17, 60, 25, 61, OUT); c.r(18, 60, 24, 60, '#8fb8c8'); disc(c, 21, 58, 1.2, 1.2, '#20242e')
    c.on(poly(58, 130, [(14, 66), (9, 60), (6, 61), (12, 70)]), OUT); c.on(poly(58, 130, [(13, 66), (9, 61), (7, 62), (12, 68)]), '#5a86a0')
    c.r(13, 52, 14, 62, OUT); c.r(28, 52, 29, 62, OUT); c.r(14, 50, 28, 53, OUT); c.r(15, 51, 27, 52, '#8a5a34'); c.r(15, 51, 27, 51, '#bc8a58')                       # its bail and wooden grip
    # the body
    c.r(11, 78, 47, 110, OUT); c.r(12, 79, 46, 109, BK[2]); c.r(12, 79, 12, 109, BK[4]); c.r(13, 79, 13, 109, BK[3]); c.r(45, 79, 46, 109, BK[1]); c.r(12, 79, 46, 80, BK[0])
    c.r(16, 82, 42, 106, OUT); c.r(17, 83, 41, 105, BK[2]); c.r(17, 83, 41, 83, BK[4]); c.r(17, 83, 17, 105, BK[4]); c.r(41, 84, 41, 105, BK[1])
    for (a, b) in ((19, 24), (26, 32), (34, 39)):                                                             # mica, three lights with round tops
        c.r(a - 1, 86, b + 1, 95, OUT); c.r(a, 85, b, 85, OUT); q = ('#ffb648', '#ff7e30', '#ffe49c') if lit else ('#9c5a34', '#6e3a28', '#c88850')
        c.r(a, 87, b, 94, q[0]); c.r(a + 1, 86, b - 1, 86, q[0]); c.r(a, 92, b, 94, q[1]); c.r(a + 1, 88, a + 2, 90, q[2])
    c.r(18, 98, 36, 103, BK[1]); c.r(19, 99, 35, 102, BK[3]); c.r(19, 99, 35, 99, BK[4])                          # a band of cast diamonds
    for x in (22, 27, 32):
        c.grid(x - 2, 98, '..o..\n.ooo.\nooooo\n.ooo.\n..o..', {'o': BK[1]}); c.r(x - 1, 100, x + 1, 100, BK[4]); c.px(x, 99, BK[5])
    c.r(38, 97, 41, 101, OUT); c.r(39, 98, 40, 100, BRS[3])
    for x in (14, 40):                                                                                        # bowed legs
        c.on(poly(58, 130, [(x, 109), (x + 5, 109), (x + (4 if x < 30 else 7), F - 5), (x + (-3 if x < 30 else 1), F - 5)]), OUT); c.r(x + 1, 110, x + 2, F - 7, BK[4])
    c.r(18, 110, 40, F - 5, '#1a1216')
    if lit:
        c.r(20, 112, 38, 112, '#8a4a28')
    # the kerb: brass along its top, its two ends running back to the wall
    for P in ([(1, 113), (7, 103), (11, 103), (6, 113)], [(56, 113), (50, 103), (46, 103), (51, 113)]):
        q = poly(58, 130, P); c.on(q, OUT); c.on(q & ~edge(q), BRS[2] if P[0][0] < 9 else BRS[1])
    c.r(1, 111, 56, F, OUT); c.r(2, 115, 55, F - 1, BK[2]); c.r(2, 115, 55, 115, BK[0]); c.r(2, 116, 2, F - 1, BK[4]); c.r(2, F - 1, 55, F - 1, BK[1])
    for x in range(6, 47, 10):
        c.r(x, 117, x + 5, 121, BK[1]); c.r(x, 117, x + 5, 117, BK[0]); c.r(x + 2, 118, x + 3, 120, BK[4])
    c.r(2, 112, 55, 114, BRS[2]); c.r(2, 112, 55, 112, BRS[3]); c.r(8, 112, 18, 112, '#fff0b8'); c.r(2, 114, 55, 114, BRS[1])
    if lit:                                                                                                  # what the fire lends to the iron round it
        W_ = '#e8803c'
        c.r(17, 84, 17, 104, M(BK[4], W_, .6)); c.r(41, 84, 41, 105, M(BK[1], W_, .45)); c.r(18, 97, 36, 97, M(BK[2], W_, .5)); c.r(19, 99, 35, 99, M(BK[4], W_, .4)); c.r(12, 79, 12, 109, M(BK[4], W_, .25)); c.r(17, 112, 41, 112, '#ffd890'); c.r(14, 116, 44, 116, M(BK[2], W_, .55))
    return c


# ---------------------------------------------------------------- on the walls
def board():
    """the slate: two sheets of it in an ash frame, washed on Fridays and never quite black. What's on it is the game's to say, so there's only where the cloth went round. On the ledge three
    chalks, a felt duster, a sponge. 104 x 50"""
    w, h = 104, 50
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(0, 0, w - 1, 42, OUT); c.r(1, 1, w - 2, 41, PIN[2]); c.r(1, 1, w - 2, 1, PIN[4]); c.r(1, 1, 1, 41, PIN[4]); c.r(1, 40, w - 2, 41, PIN[1]); c.r(w - 2, 2, w - 2, 41, PIN[1])
    c.r(4, 4, w - 5, 38, OUT); s = rect(w, h, 5, 5, w - 6, 37)
    SL = ['#1d2529', '#273136', '#313d42', '#3e4c50']
    c.on(s, SL[1])
    for (x, y, rx, ry) in ((26, 18, 18, 9), (62, 26, 26, 10), (86, 14, 11, 6), (36, 32, 20, 5)):                  # where the cloth went
        d = np.hypot((xs - x) / rx, (ys - y) / ry) + .1 * np.sin(xs / 5. + y)
        c.on(s & (d < 1), SL[2]); c.on(s & (d < .62) & ((ys * 2 + xs // 9) % 7 < 2), SL[3])
    c.on(s & (ys < 7), SL[0]); c.on(s & (xs < 7), SL[0]); c.on(s & (xs == 52), SL[0]); c.on(s & (xs == 53), SL[2])
    for x in (4, 97):                                                                                       # brass at the corners
        for y in (3, 37):
            c.r(x - 2, y - 1, x + 4, y + 3, OUT); c.r(x - 1, y, x + 3, y + 2, BRS[2]); c.r(x - 1, y, x + 3, y, BRS[3])
    # the ledge
    c.r(2, 41, w - 3, 47, OUT); c.r(3, 42, w - 4, 44, PIN[3]); c.r(3, 42, w - 4, 42, PIN[4]); c.r(3, 45, w - 4, 46, PIN[1])
    for (x, n, q) in ((14, 6, '#f8f4e8'), (24, 4, '#f0d060'), (31, 5, '#e89aa0')):
        c.r(x - 1, 40, x + n, 43, OUT); c.r(x, 41, x + n - 1, 42, q); c.r(x, 42, x + n - 1, 42, M(q, '#5a4a4a', .3))
    c.r(62, 37, 76, 43, OUT); c.r(63, 38, 75, 39, PIN[2]); c.r(63, 38, 75, 38, PIN[4]); c.r(63, 40, 75, 42, '#7c7470'); c.r(63, 40, 75, 40, '#a8a098')
    c.r(84, 39, 92, 43, OUT); c.r(85, 40, 91, 42, '#d8b05c'); c.r(85, 40, 89, 40, '#f0d48c'); c.px(90, 41, '#a47c38'); c.px(87, 42, '#a47c38')
    return c


def pegs():
    """a peg each and a card over it with a name on, and what hangs there today: a small red coat with toggles, a yellow oilskin, a satchel, a striped scarf and a
    green knitted hat. 84 x 44"""
    c = Cv(84, 44)
    ys, xs = grid(84, 44)
    c.r(0, 1, 83, 14, OUT); c.r(1, 2, 82, 13, PIN[2]); c.r(1, 2, 82, 2, PIN[4]); c.r(1, 13, 82, 13, PIN[1]); c.r(20, 10, 33, 10, PIN[1]); c.r(50, 7, 60, 7, PIN[1])
    X = (10, 28, 44, 59, 74)
    for k, x in enumerate(X):
        c.r(x - 4, 3, x + 4, 7, OUT); c.r(x - 3, 4, x + 3, 6, PAP[3]); c.r(x - 2, 5, x + (2, 1, 2, 0, 1)[k], 5, ('#a83c34', '#4a6a94', '#4c7a50', '#8a5a94', '#c07c2c')[k])
    # the red coat: short, square, hung by its loop
    b = poly(84, 44, [(8, 12), (12, 12), (17, 17), (20, 30), (16, 31), (16, 37), (4, 37), (4, 31), (0, 30), (3, 17)]); c.on(b, OUT); i = b & ~edge(b)
    c.on(i, '#b23a32'); c.on(i & (xs < 6), '#dc6a54'); c.on(i & (xs > 14), '#7e2426'); c.r(4, 22, 4, 30, OUT); c.r(16, 22, 16, 30, OUT); c.r(10, 16, 10, 36, '#7e2426'); c.r(5, 35, 15, 36, '#7e2426')
    c.on(poly(84, 44, [(6, 13), (14, 13), (12, 18), (8, 18)]), '#7e2426'); c.r(7, 13, 9, 14, '#dc6a54')
    for y in (21, 26, 31):
        c.r(8, y, 12, y, PAP[2]); c.px(12, y, PAP[0])
    # the oilskin: a cape, no sleeves to it
    b = poly(84, 44, [(26, 12), (30, 12), (35, 20), (38, 32), (36, 35), (20, 35), (18, 32), (21, 20)]); c.on(b, OUT); i = b & ~edge(b)
    c.on(i, '#dca62e'); c.on(i & (xs < 24), '#f6d468'); c.on(i & (xs > 32), '#a8741e'); c.r(28, 16, 28, 32, '#a8741e'); c.r(25, 22, 25, 32, '#f6d468'); c.px(29, 20, OUT); c.px(29, 26, OUT)
    # the satchel, by its strap
    c.r(40, 13, 41, 24, OUT); c.r(47, 13, 48, 24, OUT); c.r(41, 12, 47, 13, OUT); c.r(41, 13, 41, 23, '#8a5632'); c.r(47, 13, 47, 23, '#8a5632')
    c.r(37, 22, 51, 34, OUT); c.r(38, 23, 50, 33, '#8a5632'); c.r(38, 23, 50, 28, '#aa7244'); c.r(38, 23, 50, 23, '#d49c68'); c.r(38, 29, 50, 29, '#5a3420')
    for x in (41, 46):
        c.r(x, 26, x + 1, 31, '#5a3420'); c.r(x, 30, x + 1, 30, BRS[3])
    # a scarf thrown over the fourth: a fold at the peg, a long end and a short one; on the fifth a hat
    for (x0, x1, y1, o) in ((59, 64, 39, 0), (54, 59, 31, 2)):
        c.r(x0, 14, x1, y1, OUT)
        for y in range(14, y1):
            q = '#4f86a4' if ((y + o) // 4) % 2 else PAP[3]; c.r(x0 + 1, y, x1 - 1, y, q); c.px(x1 - 1, y, M(q, '#3a2a3a', .3))
        for x in range(x0 + 1, x1, 2):
            c.r(x, y1, x, y1 + 2, OUT); c.px(x, y1 + 1, PAP[2])
    c.on(poly(84, 44, [(56, 11), (62, 11), (65, 15), (63, 18), (55, 18), (53, 15)]), OUT); c.on(poly(84, 44, [(57, 12), (61, 12), (64, 15), (62, 17), (56, 17), (54, 15)]), '#4f86a4'); c.r(56, 13, 59, 13, '#8fbcd0'); c.r(57, 16, 63, 16, '#34607a'); c.r(59, 14, 61, 14, PAP[3])
    c.on(poly(84, 44, [(69, 14), (79, 14), (82, 25), (66, 25)]), OUT); b = poly(84, 44, [(70, 15), (78, 15), (81, 24), (67, 24)]); c.on(b, '#5a8a54'); c.on(b & (xs < 71), '#8cb87c'); c.on(b & (xs > 77), '#3c6440')
    for x in (73, 76):
        c.r(x, 16, x, 22, '#3c6440')
    c.r(65, 23, 83, 28, OUT); c.r(66, 24, 82, 27, PAP[3]); c.r(66, 27, 82, 27, PAP[1])
    for x in range(68, 82, 3):
        c.r(x, 24, x, 26, PAP[1])
    for x in X:                                                                                              # and the pegs, each through its loop
        c.r(x - 2, 9, x + 1, 13, OUT); c.r(x - 1, 10, x, 12, PIN[4]); c.px(x, 12, PIN[2])
    return c


def drawings():
    """a line of string, wooden pegs, and this week's best: a house with a very big sun, a cat, a whale, a flower taller than the house. 96 x 30"""
    c = Cv(96, 30)
    for x in range(1, 95):                                                                                    # the string, sagging between two nails
        y = int(round(2 + 4 * (1 - ((x - 47.5) / 47.) ** 2)))
        c.px(x, y, '#e8dcb8'); c.px(x, y + 1, '#7a6a50')
    c.r(0, 1, 1, 3, OUT); c.r(94, 1, 95, 3, OUT)
    Q = {'w': PAP[3], 'k': OUT, 'y': '#f0b830', 'r': '#cc4438', 'b': '#4c84bc', 'g': '#5a9a50', 'o': '#e08038', 'n': '#8a5a34', 'p': '#d878a0', 'd': '#3a3a48', 'l': '#a8d0e4'}
    A = ('wwwwwwwwwwwwwwyyy\nwwwwwwwwwwwwwwyyy\nwwwwrwwwwwwwwwwwy\nwwwrrrwwwwwwywwyw\nwwrrrrrwwwwywwwww\nwrrrrrrrwwwwwwwww\nwwbbbbbwwwwwwwwww\nwwbybbbwwwwwwwwww\nwwbbbnbwwwwwwwwww\nwwbbbnbwwwwwwwwww\nggggggggggggggggg\ngwggwggwggwgggwgg',
         'wwwwwwwwwwwwwww\nwwowwwowwwwwwww\nwwooooowwwwwwow\nwwodododwwwwwoo\nwwooooowwwwwwwo\nwwwoooooooooowo\nwwwwoooooooooow\nwwwwooooooooowww\nwwwwowowwwowoww\nwwwwowowwwowoww\nwwwwwwwwwwwwwww\nwwwwwwwwwwwwwww',
         'wwwwwwwwwlwlwwwww\nwwwwwwwwwwlwwwwww\nwbwwwwwwwwlwwwwww\nbbbwwwwbbbbbbwwww\nwbbwwbbbbbbbbbwww\nwwbbbbbbbbbbbdbww\nwwwbbbbbbbbbbbbww\nwwwwbbbbbbbwwwwww\nllwwllllwwllllwwl\nwwllwwwwllwwwwllw\nwwwwwwwwwwwwwwwww\nwwwwwwwwwwwwwwwww',
         'wwwwwppwwwwwwww\nwwwpppppppwwwww\nwwwppyyyppwwwww\nwwppyyyyyppwwww\nwwwppyyyppwwwww\nwwwpppppppwwwww\nwwwwwpgpwwwwwww\nwwwwwwgwwwwwwww\nwwwggwgwggwwwww\nwwwwgggggwwwwww\nwwwwwwgwwwwwrww\nggggggggggggbgg')
    for (x, dy, s) in ((5, 2, 0), (28, 1, 1), (49, 1, 2), (73, 2, 3)):
        rows = A[s].split('\n'); w = max(len(r) for r in rows); y = int(round(2 + 4 * (1 - ((x + w / 2 - 47.5) / 47.) ** 2))) + dy
        c.r(x - 2, y, x + w + 1, y + 17, OUT); c.r(x - 1, y + 1, x + w, y + 16, PAP[3]); c.r(x - 1, y + 16, x + w, y + 16, PAP[1]); c.r(x + w, y + 1, x + w, y + 16, PAP[2])
        c.grid(x, y + 3, A[s], dict(Q))
        for p in (x + 1, x + w - 3):
            c.r(p - 1, y - 2, p + 2, y + 3, OUT); c.r(p, y - 1, p, y + 2, PIN[4]); c.r(p + 1, y - 1, p + 1, y + 2, PIN[2])
    return c


def lamp(lit=False):
    """a schoolhouse lamp: a brass cup on a chain, a globe of milk glass with one painted ring. 26 x 34"""
    c = Cv(26, 34)
    ys, xs = grid(26, 34)
    for y in range(0, 9, 3):
        c.r(12, y, 13, y + 2, OUT); c.px(12 + (y // 3) % 2, y + 1, BRS[3])
    c.on(poly(26, 34, [(9, 9), (16, 9), (19, 15), (6, 15)]), OUT); c.on(poly(26, 34, [(10, 10), (15, 10), (17, 14), (8, 14)]), BRS[2]); c.r(9, 11, 10, 14, BRS[3])
    g = ell(26, 34, 12.5, 23, 11.4, 9.4) & (ys > 14); c.on(g, OUT); i = ell(26, 34, 12.5, 23, 10.4, 8.4) & (ys > 14)
    q = ('#ffe9b0', '#fffbe6', '#f0c878') if lit else ('#e2ddcc', '#faf8ec', '#b8b09c')
    c.on(i, q[0]); c.on(i & (np.hypot(xs - 9.5, (ys - 20) * 1.2) < 6), q[1]); c.on(i & (np.hypot(xs - 10.5, (ys - 20.5) * 1.2) > 11.4), q[2])
    c.on(i & (ys == 26), '#a8443a'); c.on(i & (ys == 28), '#a8443a' if not lit else '#c86848')
    return c


def win(c, q, night, blind):
    """a schoolroom window: tall, white, nine panes and a hopper over them that lets the chalk out, a roller blind at the height the last tall child left it; paper stars stuck on by those who
    can reach the second row"""
    x = K.px_(q)
    W = ['#8a8470', '#beb69c', '#e0d9c0', '#f6f1de']
    A = ('#10182a', '#18243e', '#263656') if night else ('#7fb0bc', '#a8d0d0', '#dcf0e4')
    c.r(x - 23, 12, x + 23, 63, OUT); c.r(x - 22, 13, x + 22, 62, W[1]); c.r(x - 22, 13, x + 22, 13, W[3]); c.r(x - 22, 13, x - 22, 62, W[3]); c.r(x - 21, 14, x + 21, 15, W[2]); c.r(x - 21, 14, x - 20, 62, W[2])
    c.r(x - 18, 16, x + 18, 61, OUT); c.r(x - 17, 17, x + 17, 60, W[2])
    for j, (a, b) in enumerate(((18, 25), (29, 38), (40, 49), (51, 60))):
        for i in range(3):
            u = x - 16 + i * 11
            c.r(u, a, u + 10 - (i < 2), b, A[1])
            for v in range(a, b + 1):
                for t in range(10):
                    if (i * 11 + t + v) % 47 in (0, 1, 2, 3, 7, 8):
                        c.px(u + t, v, A[2])
            c.r(u, b, u + 9, b, A[0])
    c.r(x - 17, 26, x + 17, 28, W[1]); c.r(x - 17, 26, x + 17, 26, W[3]); c.r(x - 1, 27, x + 1, 27, BRS[2])
    # the blind
    c.r(x - 18, 16, x + 18, blind + 1, OUT); c.r(x - 17, 17, x + 17, blind, '#c8b078' if not night else '#8f8264'); c.r(x - 17, 17, x + 17, 18, '#e8d49c' if not night else '#a89a76'); c.r(x - 17, blind - 1, x + 17, blind, '#96804c'); c.r(x, blind + 1, x, blind + 4, PAP[2]); disc(c, x, blind + 6, 1.4, 1.4, PAP[2])
    # the sill, deep enough for a row of beans on wet paper
    c.r(x - 25, 62, x + 25, 67, OUT); c.r(x - 24, 63, x + 24, 65, W[3]); c.r(x - 24, 65, x + 24, 66, W[1])


def star(c, x, y, q):
    c.grid(x - 3, y - 3, '...o...\n..oso..\nooosooo\n.osssо.\n..sss..\n.os.so.\n.o...o.'.replace('о', 'o'), {'o': q, 's': M(q, '#ffffff', .4)})


def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h)
    K.planks(c, fl, FLR, seed=21)
    K.wear(c, fl, [[(6.5, 7), (6.5, 5), (6.6, 1.4)], [(6.5, 2.6), (4.8, 2.4), (1.8, 1.9)], [(6.6, 2.3), (8.4, 2.6)]], '#e2c494', .17, 12)
    for (a, z, rx, ry, col, f, s) in ((2.9, 4.6, 9, 3, '#3c3a5c', .34, 1), (9.7, 6.4, 7, 3, '#3c3a5c', .3, 2), (5.0, 1.5, 24, 6, '#4a3226', .4, 4)):           # ink, twice; the floor before the stove
        K.stain(c, fl, a, z, rx, ry, col, f, s)
    f = c.a[..., :3].astype(float)                                                                          # chalk under the slate, trodden about
    d = np.hypot((xs - K.px_(7.4)) / 66., (ys - 108) / 12.); n = np.kron(np.random.default_rng(6).random((c.h, c.w // 6 + 1)), np.ones((1, 6)))[:c.h, :c.w]
    a = (np.clip(1 - d, 0, 1) * .5 * (n > .3))[..., None] * fl[..., None]
    f = f * (1 - a) + np.array([240, 232, 212]) * a
    if not night:                                                                                           # noon through nine panes
        for q in WIN:
            for i in range(3):
                for j in range(3):
                    x, y = K.px_(q) - 16 + i * 11, 108 + j * 14
                    m = fl & (ys >= y) & (ys < y + 12) & (xs >= x + (ys - 100) * .78) & (xs < x + 9 + (ys - 100) * .78)
                    f[m] = f[m] * .66 + np.array([255, 238, 188]) * .34
    c.a[..., :3] = np.clip(f, 0, 255).astype(np.uint8)
    K.wall(c, 0, WP, CRM, RED, 'boards', 'bead')
    win(c, WIN[0], night, 24); win(c, WIN[1], night, 21)
    for (q, x, y, k) in ((0, -11, 44, '#d8a02c'), (0, 11, 55, '#b43c34'), (1, 0, 44, '#4a7a9c'), (1, -11, 55, '#d8a02c')):
        star(c, K.px_(WIN[q]) + x, y, k)
    for i, (dx, h) in enumerate(((-17, 6), (-7, 9), (4, 4), (14, 11))):                                       # beans, four, none the same height
        x = K.px_(WIN[0]) + dx
        for y in range(h):
            c.px(x + (y // 3) % 2, 55 - y, '#5a9a50'); c.px(x + 1 + (y // 3) % 2, 55 - y, OUT) if y % 3 == 0 else None
        c.r(x - 2, 55 - h, x, 56 - h, '#86c06c'); c.r(x + 1, 54 - h, x + 3, 55 - h, '#5a9a50')
        c.r(x - 3, 55, x + 4, 63, OUT); c.r(x - 2, 56, x + 3, 62, '#a9c6bf' if not night else '#50627a'); c.r(x - 2, 56, x - 2, 62, '#e8f4ee' if not night else '#7a8ca4'); c.r(x - 1, 59, x + 3, 62, PAP[2] if not night else '#8a8478')
    # what hangs
    for (nm, x, y) in (('pegs', 15, 46), ('board', 199, 41), ('drawings', 203, 10), ('lamp', 42, 8), ('lamp', 383, 8)):
        nm = nm + '_n' if night and nm + '_n' in WALLP else nm
        hang(c, WALLP[nm](), x, y, .62)
    K.frame(c, DOOR, [OUT, '#5a5450', '#847c72', '#b0a690'])
    return c


FEET = {'desk1': (20, 45), 'desk1b': (20, 45), 'desk2': (21, 49), 'desk2b': (21, 49), 'desk3': (37, 50), 'desk3b': (37, 50), 'hers': (38, 58), 'globe': (19, 57), 'primers': (31, 57), 'nature': (38, 53), 'abacus': (26, 57), 'boots': (38, 43), 'stove': (29, 124), 'stove_n': (29, 124)}
MAKE = {'desk1': desk1, 'desk1b': lambda: desk1(1), 'desk2': desk2, 'desk2b': lambda: desk2(1), 'desk3': desk3, 'desk3b': lambda: desk3(1), 'hers': hers, 'globe': globe, 'primers': primers, 'nature': nature, 'abacus': abacus, 'boots': boots, 'stove': stove, 'stove_n': lambda: stove(True)}
WALLP = {'board': board, 'pegs': pegs, 'drawings': drawings, 'lamp': lamp, 'lamp_n': lambda: lamp(True)}
FLAT = ()
DECO = ()
BOX = {'desk1': (-.56, -.6, .56, .02), 'desk2': (-.6, -.62, .6, .02), 'desk3': (-1.05, -.6, 1.05, .02), 'hers': (-1.1, -.55, 1.1, 0), 'globe': (-.4, -.35, .4, 0), 'primers': (-.88, -.4, .88, 0), 'nature': (-1.12, -.5, 1.12, 0),
       'abacus': (-.74, -.35, .74, 0), 'boots': (-1.06, -.4, 1.06, 0), 'stove': (-.88, -.62, .88, 0), 'stove_n': (-.88, -.62, .88, 0)}
BOX.update({n + 'b': BOX[n] for n in ('desk1', 'desk2', 'desk3')})
PLACE = [('stove', 5.0, 1.0), ('boots', 1.4, .7), ('primers', 12.05, .7), ('hers', 9.85, 1.95), ('globe', 8.1, 2.1), ('desk1', 2.95, 4.2), ('desk2', 4.65, 4.2), ('desk3', 9.1, 4.2), ('desk3b', 3.8, 5.95),
         ('desk2b', 8.3, 6.0), ('desk1b', 10.0, 5.95), ('nature', 1.25, 3.1), ('abacus', 12.1, 4.0)]
KEY, PIC, PRE, HER = 'school', 'room_school', 'sc_', (6.6, 3.3)
SPOTS = {'the slate': (7.45, .75), 'Cora': (6.4, 1.6), 'her desk': (9.9, 2.6), 'the primers': (12.0, 1.4), 'the pegs': (1.4, 1.4), 'the stove': (5.0, 1.7), 'a desk': (2.95, 4.78), 'the long desk': (9.1, 4.78), 'the back row': (3.8, 6.42), 'the nature table': (1.3, 3.9), 'the abacus': (12.1, 4.7)}
GLOW = [(1.35, -2.2, 0, 170, (255, 226, 170), .7), (12.0, -2.2, 0, 190, (255, 226, 170), .75), (5.0, 1.0, 34, 96, (255, 146, 70), .6), (6.5, 4.6, 0, 250, (224, 190, 150), .3)]
EXTRA = """folk:{browse:[[2.95,4.78],[4.65,4.78],[9.1,4.78],[3.8,6.42],[8.3,6.45],[10,6.42],[1.3,3.75],[12.05,1.4]],spots:{cora:[6.4,1.6]}},move:[[4.3,.6,7.45,.75]]"""

K.roomy(MAKE, FEET, ('nature', 'desk2', 'desk2b', 'abacus', 'stove', 'stove_n'))
