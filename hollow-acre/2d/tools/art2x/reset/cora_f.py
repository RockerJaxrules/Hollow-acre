"""cora_f.py: Cora Vance's house: a teacher who counts. The paper on her walls is ruled like an exercise book; forty years of report cards lie in forty holes; the quilt is a hundred square, the runner a
hopscotch. A settle nobody sleeps on, until somebody does.

13 paces by 8. roomkit_f.py gives the beam and the side walls; every piece is drawn here by itself. Light from the upper left; by night the range, the lamp on her desk, the lamp on the bookcase.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
from garage_f import bar, disc, hang                                                                 # lines, not furniture: a bar with a lit edge, a round with an outline, a thin shade on the wall
from carp_f import P, grain, stamp                                                                   # an outlined shape in one colour, strokes along the wood, small things dot by dot
from fenn_f import bx                                                                                # a flat face with an outline
from vale_f import cloth, drape

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#6a4226', '#94663c', '#b4844e', '#c89c62', '#e0be88']                                   # oak blocks, waxed
FLOORC = '#b4844e'
PAGE = ['#c8bc9c', '#e4dabc', '#f2ead0', '#fbf6e4']                                             # her wallpaper, ruled
SCH = ['#1a3a34', '#2a5a4c', '#3e7a66', '#649c82', '#9cc8aa']                                   # school green
OAK = ['#2c1a12', '#5c3820', '#8a5a34', '#b27e4a', '#d2a268', '#ecca98']
WAL = ['#24130e', '#48281c', '#6e4030', '#925a40', '#b67c58', '#d8a680']                        # her desk: walnut
IRN = ['#17161a', '#2c2b32', '#46464f', '#666872', '#93979d', '#c8cccb']
CRM = ['#a08c72', '#cbb898', '#e6d8ba', '#f5ecd6', '#fffaf0']
RED = ['#5a1a1e', '#96302e', '#c44838', '#e07a58', '#f4ac8c']
BLU = ['#1e3050', '#34547c', '#5480a8', '#86aecb', '#c0dae2']
MUS = ['#74480e', '#a87420', '#d4a038', '#eec468', '#fae4a2']
GRN = ['#24421e', '#3e6830', '#649048', '#92b864', '#c4d894']
ROS = ['#6e2844', '#a2446a', '#c86c8c', '#e298ae', '#f6c8d2']
WHT = ['#a49c90', '#cdc5b6', '#e8e2d4', '#f8f4ea', '#ffffff']
CML = ['#5e3e22', '#8e6238', '#b88850', '#d8ae74', '#f0d2a0']                                   # camel, wicker, brown paper
SLT = ['#1c2426', '#2a3638', '#3a484a', '#546466', '#8a9a98']                                   # a board's face
ABC = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', (r.split() for r in '.b. b.b bbb b.b b.b|bb. b.b bb. b.b bb.|.bb b.. b.. b.. .bb|bb. b.b b.b b.b bb.|bbb b.. bb. b.. bbb|bbb b.. bb. b.. b..|.bb b.. b.b b.b .bb|b.b b.b bbb b.b b.b|bbb .b. .b. .b. bbb|..b ..b ..b b.b .b.|b.b b.b bb. b.b b.b|b.. b.. b.. b.. bbb|b...b bb.bb b.b.b b...b b...b|b..b bb.b b.bb b..b b..b|.b. b.b b.b b.b .b.|bb. b.b bb. b.. b..|.b. b.b b.b bbb .bb|bb. b.b bb. b.b b.b|.bb b.. .b. ..b bb.|bbb .b. .b. .b. .b.|b.b b.b b.b b.b bbb|b.b b.b b.b b.b .b.|b...b b...b b.b.b bb.bb b...b|b.b b.b .b. b.b b.b|b.b b.b .b. .b. .b.|bbb ..b .b. b.. bbb'.split('|'))))
WP, DP, DOOR, WIN = 13, 8, 6.5, (8.6,)
NUM = {'0': ('bbb', 'b.b', 'b.b', 'b.b', 'bbb'), '1': ('.b.', 'bb.', '.b.', '.b.', 'bbb'), '2': ('bbb', '..b', 'bbb', 'b..', 'bbb'), '3': ('bbb', '..b', '.bb', '..b', 'bbb'), '4': ('b.b', 'b.b', 'bbb', '..b', '..b'), '5': ('bbb', 'b..', 'bbb', '..b', 'bbb'),
       '6': ('bbb', 'b..', 'bbb', 'b.b', 'bbb'), '7': ('bbb', '..b', '..b', '.b.', '.b.'), '8': ('bbb', 'b.b', 'bbb', 'b.b', 'bbb'), '9': ('bbb', 'b.b', 'bbb', '..b', 'bbb'), '+': ('...', '.b.', 'bbb', '.b.', '...'), '=': ('...', 'bbb', '...', 'bbb', '...')}


def num(c, x, y, s, ink):
    for q in s:
        stamp(c, x, y, NUM[q], {'b': ink}); x += 4


def apple(c, x, y, r=2.4, q=RED):
    disc(c, x, y, r, r * .92, q[2]); c.px(int(x) - 1, int(y) - 1, q[4]); c.px(int(x) + 1, int(y) + 1, q[1]); c.px(int(x), int(y - r - 1), OAK[1])


# ---------------------------------------------------------------- along the back
def range_(lit=False):
    """a small enamel range, cream and green, a kettle on it for one, her plates in a rack above. Canvas 60 x 134, foot (30, 126): its top to her hip"""
    w, h, F = 60, 134, 126
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 30
    c.r(9, 2, 18, T - 6, OUT); c.r(10, 2, 17, T - 6, IRN[2]); c.r(10, 2, 11, T - 6, IRN[4]); c.r(16, 2, 17, T - 6, IRN[1]); c.r(7, 1, 20, 6, OUT); c.r(8, 2, 19, 5, IRN[3]); c.r(8, 2, 12, 2, IRN[5]); c.r(8, 50, 19, 53, OUT); c.r(9, 51, 18, 52, IRN[3]); c.r(9, 51, 11, 51, IRN[5])                 # the pipe
    c.r(25, 74, 56, 77, OUT); c.r(26, 75, 55, 76, SCH[2]); c.r(26, 75, 55, 75, SCH[4]); c.r(25, 58, 56, 60, OUT); c.r(26, 59, 55, 59, SCH[3])                                                                                       # the rack: a rail, a shelf
    for x, s in ((27, 1), (54, -1)):
        [c.r(min(x, x + s * (5 - d)), 78 + d, max(x, x + s * (5 - d)), 78 + d, OUT) for d in range(5)]; c.r(min(x + s, x + s * 3), 78, max(x + s, x + s * 3), 78, SCH[3]); c.px(x + s, 79, SCH[3])
    for x, q in ((31, BLU), (40, RED), (49, BLU)):                                                                    # three plates on edge
        c.on(ell(w, h, x, 67, 5.6, 6.6), OUT); c.on(ell(w, h, x, 67, 4.6, 5.6), WHT[3]); c.on(np.abs(np.hypot((xs - x) / 4.6, (ys - 67) / 5.6) - .78) < .13, q[2]); c.on(ell(w, h, x - 1, 65, 1.6, 1.8), WHT[4])
    for x, q in ((30, MUS), (39, SCH), (48, ROS)):                                                                    # cups on hooks
        c.px(x + 2, 78, IRN[4]); c.r(x, 79, x + 5, 84, OUT); c.r(x + 1, 80, x + 4, 83, q[2]); c.r(x + 1, 80, x + 1, 83, q[4]); c.r(x + 1, 80, x + 4, 80, q[3]); c.r(x + 6, 80, x + 6, 82, OUT)
    for x in (9, 45):
        c.r(x, F - 5, x + 5, F, OUT); c.r(x + 1, F - 5, x + 4, F - 1, SCH[1]); c.r(x + 1, F - 5, x + 1, F - 1, SCH[3])
    k = poly(w, h, [(9, T - 9), (50, T - 9), (55, T), (4, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, IRN[2]); c.on(j & (ys < T - 6), IRN[3])                                                                                  # the hob
    for x in (18, 40):
        c.on(ell(w, h, x, T - 4, 8, 3), IRN[1]); c.on(ell(w, h, x, T - 4.4, 7, 2.2), IRN[3])
    c.r(4, T, 55, F - 4, OUT); c.r(5, T + 1, 54, F - 5, CRM[2]); c.r(5, T + 1, 54, T + 4, SCH[2]); c.r(5, T + 1, 54, T + 1, SCH[4]); c.r(5, T + 5, 54, T + 5, CRM[0]); c.r(5, T + 6, 6, F - 5, CRM[4]); c.r(52, T + 6, 54, F - 5, CRM[1]); c.r(5, F - 6, 54, F - 5, SCH[1]); c.r(2, T + 1, 57, T + 3, OUT); c.r(3, T + 2, 56, T + 2, BRS[3])      # a brass rail to dry things on
    c.r(9, T + 8, 23, F - 8, OUT); c.r(10, T + 9, 22, F - 9, IRN[2]); c.r(10, T + 9, 22, T + 9, IRN[4]); c.r(12, T + 11, 20, F - 11, '#ff9a3c' if lit else '#4a1e18'); lit and c.r(12, F - 13, 20, F - 11, '#ffe08a'); lit or [c.px(x, F - 11, '#e8803c') for x in (13, 16, 19)]; [c.r(x, T + 11, x, F - 11, IRN[1]) for x in (14, 17)]                                                    # the fire
    bx(c, 27, T + 8, 50, F - 8, CRM, 3); c.r(29, T + 10, 48, T + 10, CRM[1]); c.r(36, T + 12, 43, T + 14, OUT); c.r(37, T + 13, 42, T + 13, BRS[3]); disc(c, 39.5, T + 18, 2, 1.6, WHT[3], SCH[1]); c.px(39, T + 17, RED[2])                                                                                    # the oven, its dial
    k = ell(w, h, 40, T - 8, 7.4, 5.4) | rect(w, h, 34, T - 6, 46, T - 3); c.on(k, OUT); j = k & ~edge(k); c.on(j, SCH[2]); c.on(j & (xs + ys < 40 + T - 11), SCH[4]); c.on(j & (xs > 43), SCH[1]); bar(c, (46, T - 6), (51, T - 11), 1, SCH[2], SCH[4]); c.r(38, T - 15, 42, T - 13, OUT); c.r(39, T - 14, 41, T - 13, BRS[2]); [c.px(int(round(40 + 6 * np.cos(a))), int(round(T - 12 - 6 * np.sin(a))), OUT) for a in np.linspace(.35, 2.8, 26)]                  # the kettle
    j = cloth(c, [(8, T + 1), (22, T + 1), (22, T + 14), (8, T + 14)], [ROS[0], '#d8d0c4', '#efe9de', '#fbf8f0', '#ffffff'], ((15, T + 4, 15, T + 13),), 1, 1) if not lit else None; j is not None and c.on(j & ((ys - T) % 4 == 0), RED[3]); j is not None and c.on(j & ((xs - 8) % 4 == 0), RED[3])                                                                       # a checked cloth over the rail while the fire's low
    return c


def holes():
    """report cards in neat stacks, a stack a year, forty holes; the oldest is hers, and it's been out again. Canvas 86 x 88, foot (43, 80): higher than she reaches"""
    w, h, F = 86, 88, 80
    c = Cv(w, h); T = 16; c.r(5, T, 80, F, OUT); c.r(6, T + 1, 79, F - 1, OAK[3]); c.r(6, T + 1, 7, F - 1, OAK[5]); c.r(78, T + 1, 79, F - 1, OAK[1]); c.r(2, T - 3, 83, T + 2, OUT); c.r(3, T - 2, 82, T, OAK[4]); c.r(3, T - 2, 82, T - 2, OAK[5]); c.r(3, T + 1, 82, T + 1, OAK[2]); rng = np.random.default_rng(19)
    PC = (PAGE[2], PAGE[3], '#efe0b8', '#e4d0a0', '#d8c090'); PAP_ = ('#e4d0a0', '#fbf0d0')
    for r in range(5):
        for k in range(8):
            x, y = 9 + k * 8 + k // 2, T + 5 + r * 11; a = r * 8 + k; c.r(x, y, x + 8, y + 10, OUT); c.r(x + 1, y + 1, x + 7, y + 9, '#4a2e1e'); c.r(x + 1, y + 1, x + 7, y + 1, '#2e1a12'); n = {3: 0, 12: 0, 22: 0, 29: 0, 37: 0, 6: 9, 17: 9, 26: 8, 34: 9, 9: 0, 31: 0}.get(a, 2 + int(rng.integers(0, 5))); p = PC[min(4, a // 8)]
            if a in (9, 31):                                                                                        # somebody's gloves; a map rolled up
                stamp(c, x + 1, y + 3, ('.r.r...', 'rRrRr.r', 'rRRRrrR', '.RRRrRr', '.rRRr.r', '.wwww..'), {'r': RED[1], 'R': RED[2], 'w': WHT[3]}) if a == 9 else (c.on(ell(w, h, x + 4, y + 6, 3, 3), PAP_[0]), c.on(ell(w, h, x + 4, y + 6, 2.2, 2.2), PAP_[1]), c.px(x + 4, y + 6, OUT))
            if n == 0:
                c.r(x + 1, y + 9, x + 7, y + 9, '#6a4632'); continue
            c.r(x + 1, y + 10 - n, x + 7, y + 9, p); [c.r(x + 1, v, x + 7, v, M(p, OAK[2], .35)) for v in range(y + 11 - n, y + 10, 2)]; c.r(x + 1, y + 10 - n, x + 6, y + 10 - n, M(p, '#ffffff', .6)); q = (RED, BLU, SCH, MUS, ROS)[(a // 5) % 5]; c.r(x + 4, y + 10 - n, x + 4, y + 9, q[2]); c.px(x + 3, y + 10 - n, q[3]); c.px(x + 5, y + 10 - n, q[3])     # tied with a ribbon
    c.r(5, F - 6, 80, F, OUT); c.r(6, F - 5, 79, F - 1, OAK[2]); c.r(6, F - 5, 79, F - 5, OAK[4]); grain(c, rect(w, h, 8, F - 4, 76, F - 2), OAK[1], 6, 3, (6, 16))
    # on top: the handbell, a cup for spelling, an owl somebody stuffed, a globe of wool? no: an hourglass
    c.on(ell(w, h, 16, T - 5, 6, 2.2), OUT); P(c, [(12, T - 11), (19, T - 11), (22, T - 4), (10, T - 4)], BRS[2]); c.r(13, T - 10, 14, T - 5, BRS[3]); c.r(18, T - 9, 20, T - 5, BRS[1]); c.r(14, T - 15, 17, T - 11, OUT); c.r(15, T - 14, 16, T - 11, WAL[4])
    c.r(30, T - 5, 38, T - 3, OUT); c.r(31, T - 4, 37, T - 4, WAL[3]); P(c, [(30, T - 14), (38, T - 14), (36, T - 8), (32, T - 8)], MUS[3]); c.r(33, T - 8, 35, T - 5, OUT); c.r(34, T - 8, 34, T - 5, MUS[2]); c.r(32, T - 13, 32, T - 10, MUS[4]); [c.px(x, y, OUT) for x, y in ((28, T - 13), (28, T - 12), (29, T - 11), (40, T - 13), (40, T - 12), (39, T - 11))]
    for y in (T - 14, T - 4):
        c.r(50, y, 58, y + 1, OUT); c.r(51, y, 57, y, WAL[4])
    P(c, [(51, T - 12), (57, T - 12), (55, T - 8), (57, T - 4), (51, T - 4), (53, T - 8)], '#d4e6e4'); c.r(53, T - 5, 55, T - 4, MUS[3]); c.px(54, T - 6, MUS[3]); c.r(53, T - 11, 55, T - 11, MUS[3]); c.r(50, T - 13, 50, T - 4, WAL[3]); c.r(58, T - 13, 58, T - 4, WAL[2])
    bx(c, 64, T - 12, 79, T - 3, [CML[0], CML[1], CML[2], CML[3], CML[4]], 2); c.r(63, T - 13, 80, T - 10, OUT); c.r(64, T - 12, 79, T - 11, CML[3]); c.r(71, T - 9, 73, T - 4, RED[2]); return c


def board():
    """the board she practises on, on its easel: a sum, and the goose she does with her two hands. Canvas 60 x 72, foot (30, 64): to her hat"""
    w, h, F = 60, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h)
    bar(c, (30, 5), (31, F - 6), 2, OAK[2], OAK[3]); bar(c, (24, 4), (9, F - 1), 2, OAK[3], OAK[5], OAK[1]); bar(c, (34, 4), (49, F - 1), 2, OAK[3], OAK[4], OAK[1]); c.r(16, F - 14, 44, F - 11, OUT); c.r(17, F - 13, 43, F - 12, OAK[3]); c.r(17, F - 13, 43, F - 13, OAK[4])
    c.r(7, 9, 52, 41, OUT); c.r(8, 10, 51, 40, OAK[3]); c.r(8, 10, 51, 10, OAK[5]); c.r(8, 10, 8, 40, OAK[5]); c.r(51, 11, 51, 40, OAK[1]); c.r(8, 40, 51, 40, OAK[1]); c.r(10, 12, 49, 38, OUT); c.r(11, 13, 48, 37, SLT[2]); g = rect(w, h, 11, 13, 48, 37); c.on(g & (np.abs((xs - 34) * .5 + ys - 24) < 5), M(SLT[2], SLT[3], .35)); c.on(g & (ys > 35), SLT[1])
    num(c, 14, 16, '12+7=19', WHT[3]); c.r(38, 23, 44, 23, WHT[2])
    stamp(c, 15, 24, ('...bbb.........', '..b...b........', 'bbb.b.b........', '..b..b.........', '...b..b.....b.b', '...b...bbbbb.b.', '....b.......b..', '.....b.....b...', '......bbbbb....', '.......b.b.....', '......bb.bb....'), {'b': WHT[3]})
    c.r(5, 42, 54, 45, OUT); c.r(6, 43, 53, 44, OAK[4]); c.r(6, 43, 53, 43, OAK[5]); c.r(14, 41, 18, 42, WHT[4]); c.r(22, 41, 24, 42, ROS[3]); c.r(27, 41, 30, 42, MUS[3]); c.r(38, 39, 47, 42, OUT); c.r(39, 40, 46, 40, CML[3]); c.r(39, 41, 46, 41, WHT[1]); return c


def pane(cover=False, night=False):
    """her window's glass as the shell has it; from the fourth chapter, after dark, a second blackboard stands across it, a subtraction
    wiped off it; in the eighth it's been turned round, and the room has its back (what it says is for outside). Canvas 66 x 50, foot (33, 86)"""
    w, h = 66, 50
    c = Cv(w, h)
    if not cover:
        s = SHELL[night] if night in SHELL else SHELL.setdefault(night, shell(night)); x0 = K.px_(WIN[0]) - 33; c.a[4:40, 8:58] = s.a[18:54, x0 + 8:x0 + 58]; return c
    if cover == 'slate':
        ys, xs = grid(w, h); c.r(3, 1, 62, 46, OUT); c.r(4, 2, 61, 45, OAK[3]); c.r(4, 2, 61, 2, OAK[5]); c.r(4, 2, 4, 45, OAK[5]); c.r(61, 3, 61, 45, OAK[1]); c.r(4, 45, 61, 45, OAK[1]); c.r(7, 5, 58, 42, OUT); c.r(8, 6, 57, 41, SLT[2]); g = rect(w, h, 8, 6, 57, 41); c.on(g & (np.abs((xs - 40) * .5 + ys - 22) < 6), M(SLT[2], SLT[3], .3)); c.on(g & (ys > 39), SLT[1])
        k = g & (np.hypot((xs - 33) / 19., (ys - 23 + (xs - 33) * .12) / 7.5) < 1); c.on(k, M(SLT[2], SLT[4], .26)); c.on(k & ((ys * 2 + xs // 5) % 7 < 2), M(SLT[2], SLT[4], .5)); c.on(k & (xs > 43) & ((xs + ys) % 3 == 0), SLT[2]);       # wiped with a sleeve
        num(c, 16, 12, '19', M(SLT[3], SLT[4], .55)); c.r(11, 34, 22, 34, WHT[1]); num(c, 48, 33, '19', WHT[3]); return c
    c.r(3, 1, 62, 46, OUT); c.r(4, 2, 61, 45, OAK[2]); [c.r(x, 2, x, 45, OAK[1]) for x in range(13, 60, 10)]; c.r(4, 2, 61, 2, OAK[4]); c.r(4, 2, 4, 45, OAK[4]); [c.r(x, 2, x, 45, OAK[3]) for x in range(14, 60, 10)]
    for y in (9, 34):
        c.r(3, y, 62, y + 5, OUT); c.r(4, y + 1, 61, y + 4, OAK[3]); c.r(4, y + 1, 61, y + 1, OAK[5]); [c.px(x, y + 2, IRN[4]) for x in (8, 23, 42, 57)]
    c.r(26, 20, 39, 26, WHT[0]); c.r(27, 21, 38, 25, OAK[2]); num(c, 29, 21, '19', WHT[2]); return c


def low():
    """the low bookcase: readers by the dozen, thin, in their colours, and on it what's been brought to her: a nest, shells, leaves in a jar, a lamp of milk glass. Canvas 66 x 70, foot (33, 62)"""
    return _low(False)


def _low(lit):
    w, h, F = 66, 70, 62
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 29
    c.r(5, T, 60, F, OUT); c.r(6, T + 1, 59, F - 1, SCH[2]); c.r(6, T + 1, 7, F - 1, SCH[4]); c.r(58, T + 1, 59, F - 1, SCH[0]); c.r(9, T + 3, 56, F - 5, '#1c1a1c'); k = poly(w, h, [(6, T - 7), (59, T - 7), (62, T), (3, T)]); c.on(k, OUT); c.on(k & ~edge(k), SCH[3]); c.r(3, T, 62, T + 3, OUT); c.r(4, T + 1, 61, T + 2, SCH[2]); c.r(4, T + 1, 61, T + 1, SCH[4])
    Q = (RED, BLU, MUS, SCH, ROS, CML, GRN); i = 0
    for y in (T + 14, F - 5):
        x = 10
        while x < 55:
            n = (8, 9, 7, 9, 8)[i % 5]; q = Q[(i // 6 + (y > T + 20) * 3) % 7]; a = 2 + (i % 7 == 3)
            if i in (9, 27):                                                                                           # one leant
                bar(c, (x + 3, y - n), (x, y - 1), 2, q[2], q[4]); x += 6; i += 1; continue
            c.r(x, y - n, x + a, y, OUT); c.r(x + 1, y - n + 1, x + a - 1, y - 1, q[2] if i % 3 else q[3]); c.px(x + 1, y - n + 3, WHT[3]); x += a; i += 1
        y < F - 6 and (c.r(8, y, 57, y + 3, OUT), c.r(9, y + 1, 56, y + 1, SCH[3]), c.r(9, y + 2, 56, y + 2, SCH[1]))
    c.r(5, F - 4, 60, F, OUT); c.r(6, F - 3, 59, F - 1, SCH[1]); c.r(6, F - 3, 59, F - 3, SCH[3])
    c.on(ell(w, h, 13, T - 5, 6.4, 3.2), OUT); c.on(ell(w, h, 13, T - 5, 5.4, 2.3), CML[1]); c.on(ell(w, h, 13, T - 6, 4, 1.4), CML[0]); [c.px(x, y, CML[3]) for x, y in ((8, T - 5), (10, T - 3), (14, T - 3), (17, T - 4), (12, T - 4), (16, T - 6), (9, T - 7))]; [c.r(x, T - 7, x + 1, T - 6, BLU[4]) for x in (11, 14)]                                    # a nest, two eggs
    c.r(23, T - 14, 30, T - 3, OUT); c.r(24, T - 13, 29, T - 4, '#c8dede'); c.r(24, T - 8, 29, T - 4, '#94bcc4'); c.r(24, T - 13, 24, T - 5, WHT[4])                                                                                                       # leaves, in a jar
    for (x, y, q) in ((22, T - 22, RED), (27, T - 27, MUS), (32, T - 21, RED), (24, T - 18, MUS), (30, T - 17, GRN)):
        bar(c, (27, T - 13), (x + 1, y + 3), 0, OAK[1]); [c.px(int(round(27 + (x + 1 - 27) * t)), int(round(T - 13 + (y + 3 - T + 13) * t)), OAK[1]) for t in np.linspace(0, 1, 14)]; k = poly(w, h, [(x - 2, y + 1), (x + 1, y - 3), (x + 4, y + 1), (x + 3, y + 5), (x, y + 5)]); c.on(k, OUT); c.on(k & ~edge(k), q[2]); c.r(x, y - 1, x + 1, y, q[3])
    for x, y, q in ((37, T - 4, ROS), (42, T - 3, CRM)):                                                              # shells
        k = ell(w, h, x, y, 2.8, 2.4) & (ys <= y + 1); c.on(k, OUT); c.on(ell(w, h, x, y, 1.9, 1.6) & (ys <= y), q[3]); c.px(x, y - 1, q[4])
    c.on(ell(w, h, 53, T - 3, 5, 2), OUT); c.on(ell(w, h, 53, T - 3.3, 4, 1.2), BRS[2]); c.r(51, T - 9, 55, T - 4, OUT); c.r(52, T - 8, 54, T - 4, BRS[2]); c.r(52, T - 8, 52, T - 4, BRS[3]); k = ell(w, h, 53, T - 14, 6.4, 6); c.on(k, OUT); j = k & ~edge(k); c.on(j, '#ffeab0' if lit else WHT[3]); c.on(j & (xs + ys < 53 + T - 18), WHT[4]); c.on(j & (xs + ys > 53 + T - 9), '#f0c070' if lit else WHT[1]); c.r(51, T - 22, 55, T - 19, OUT); c.r(52, T - 21, 54, T - 20, '#ffd98a' if lit else '#d4e4e2')
    return c


# ---------------------------------------------------------------- the middle
def desk(lit=False):
    """where she marks: eleven done, eight to do, the register open between them, red ink, an apple somebody left. Canvas 66 x 66, foot (33, 58): its edge to her hip"""
    w, h, F = 66, 66, 58
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 26
    c.r(20, T + 4, 45, F - 8, OUT); c.r(21, T + 5, 44, F - 9, WAL[1]); c.r(21, T + 5, 44, T + 6, WAL[0])                                                                                                                       # the board between, in its own shade
    for x in (5, 43):
        c.r(x, T + 4, x + 17, F, OUT); c.r(x + 1, T + 5, x + 16, F - 1, WAL[2]); c.r(x + 1, T + 5, x + 1, F - 1, WAL[4])
        for y, n in ((T + 6, 6), (T + 12, 6), (T + 18, 7)):
            c.r(x + 2, y, x + 15, y + n - 1, WAL[0]); c.r(x + 3, y, x + 14, y + n - 2, WAL[3]); c.r(x + 3, y, x + 14, y, WAL[4]); c.r(x + 7, y + 2, x + 10, y + 3, BRS[2]); c.px(x + 7, y + 2, BRS[3])
    k = poly(w, h, [(7, T - 13), (58, T - 13), (62, T), (3, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WAL[4]); c.on(j & (ys < T - 11), WAL[5]); c.on(poly(w, h, [(12, T - 11), (53, T - 11), (56, T - 2), (9, T - 2)]), SCH[1]); c.on(poly(w, h, [(13, T - 10), (52, T - 10), (55, T - 3), (10, T - 3)]), SCH[2]); c.r(3, T, 62, T + 4, OUT); c.r(4, T + 1, 61, T + 3, WAL[3]); c.r(4, T + 1, 61, T + 1, WAL[5])
    for i in range(11):                                                                                               # eleven, marked
        y = T - 5 - i * 2; x = 8 + (i * 5 % 3); q = (BLU, RED, BLU, GRN)[i % 4]; c.r(x, y - 1, x + 12, y + 1, OUT); c.r(x + 1, y, x + 11, y, q[2]); c.px(x + 11, y, WHT[3])
    k = poly(w, h, [(25, T - 11), (43, T - 11), (45, T - 3), (23, T - 3)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (np.abs(xs - 34) < 1), WHT[0]); [c.on(j & (ys == y) & (xs % 3 > 0) & (xs < 32), BLU[2]) for y in (T - 9, T - 7, T - 5)]; [stamp(c, x, y, ('..a', 'a.a', '.a.'), {'a': RED[2]}) for x, y in ((36, T - 10), (40, T - 10), (37, T - 6), (41, T - 6))]      # the register, ticks in it
    c.r(47, T - 6, 51, T - 3, OUT); c.r(48, T - 5, 50, T - 4, RED[2]); c.r(48, T - 7, 50, T - 7, IRN[1]); bar(c, (50, T - 8), (54, T - 14), 0, OUT); [c.px(50 + d // 2, T - 8 - d, WHT[4]) for d in range(0, 9)]                                                                     # red ink, a pen in it
    apple(c, 57, T - 4)
    c.on(ell(w, h, 51, T - 14, 4.6, 1.8), OUT); c.on(ell(w, h, 51, T - 14.3, 3.6, 1), BRS[2]); c.r(50, T - 23, 52, T - 15, OUT); c.r(51, T - 23, 51, T - 15, BRS[3]); k = poly(w, h, [(42, T - 23), (45, T - 28), (57, T - 28), (60, T - 23)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SCH[3] if lit else SCH[2]); c.on(j & (ys < T - 26), SCH[4]); c.on(j & (xs > 55), SCH[1]); lit and c.r(44, T - 23, 58, T - 23, '#ffe9a0')      # the lamp with the green shade
    return c


def chair():
    """a ladder-back, and her cardigan over it by the shoulders, the elbow gone. Canvas 38 x 46, foot (19, 38)"""
    w, h, F = 38, 46, 38
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (9, 25):
        c.r(x, 5, x + 3, F - 4, OUT); c.r(x + 1, 6, x + 2, F - 4, OAK[3]); c.r(x + 1, 6, x + 1, F - 4, OAK[5])
    for y in (7, 13, 19):
        c.r(12, y, 25, y + 3, OUT); c.r(13, y + 1, 24, y + 2, OAK[3]); c.r(13, y + 1, 24, y + 1, OAK[5])
    k = poly(w, h, [(10, 21), (27, 21), (30, 27), (7, 27)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CML[3]); c.on(j & ((xs + ys) % 3 == 0), CML[2]); c.r(7, 27, 30, 30, OUT); c.r(8, 28, 29, 29, OAK[3]); c.r(8, 28, 29, 28, OAK[5])                              # a rush seat
    for x in (7, 27):
        c.r(x, 28, x + 3, F, OUT); c.r(x + 1, 29, x + 2, F - 1, OAK[3]); c.r(x + 1, 29, x + 1, F - 1, OAK[5])
    c.r(10, 33, 27, 35, OUT); c.r(11, 34, 26, 34, OAK[2])
    k = cloth(c, [(6, 12), (7, 6), (11, 3), (15, 3), (19, 10), (23, 3), (27, 3), (31, 6), (32, 12), (30, 21), (25, 23), (19, 22), (13, 23), (8, 21)], ROS, ((12, 10, 11, 22), (26, 10, 27, 22)), 2, 2); c.on(poly(w, h, [(16, 3), (22, 3), (19, 9)]), OUT); c.r(18, 3, 20, 4, ROS[1]); c.r(18, 5, 20, 5, ROS[1])      # both fronts from the collar down, buttoned
    [c.px(19, y, OUT) for y in range(10, 22)]; [c.px(20, y, WHT[4]) for y in (12, 15, 18)]; c.on(k & (ys > 19) & (xs % 2 == 0), ROS[1]); c.r(14, 4, 15, 5, ROS[4]); c.r(23, 4, 24, 5, ROS[4]); c.r(10, 15, 14, 15, ROS[1]); c.r(10, 16, 14, 16, ROS[3])
    cloth(c, [(28, 5), (32, 6), (35, 14), (35, 28), (31, 28), (30, 18), (28, 12)], ROS, ((33, 14, 33, 27),), 1, 1); c.r(32, 26, 34, 26, ROS[1]); c.r(32, 17, 34, 20, CML[2]); c.px(32, 17, CML[3]); return c      # one sleeve hanging, a patch on its elbow                                         # one sleeve hanging, a leather patch on its elbow


def globe():
    """the world on a foot of turned oak. It's a different day, somewhere. Canvas 36 x 46, foot (18, 38)"""
    w, h, F = 36, 46, 38
    c = Cv(w, h); ys, xs = grid(w, h); xs = xs + 0; ys = ys - 1; bar(c, (17, 22), (17, F - 5), 2, OAK[3], OAK[5], OAK[1]); c.r(15, 27, 21, 29, OUT); c.r(16, 28, 20, 28, OAK[4]); [bar(c, (17, F - 7), q, 2, OAK[2], OAK[4]) for q in ((9, F - 1), (26, F - 1))]; bar(c, (17, F - 7), (17, F + 1), 2, OAK[3], OAK[5], OAK[1])
    k = np.abs(np.hypot(xs - 17.5, ys - 13) - 12.6) < 1.4; c.on(k & ((xs > 17) | (ys > 18)), OUT); c.on((np.abs(np.hypot(xs - 17.5, ys - 13) - 12.6) < .7) & ((xs > 18) | (ys > 19)), BRS[3])
    k = ell(w, h, 17.5, 13, 10.6, 10.6); c.on(k, OUT); j = ell(w, h, 17.5, 13, 9.6, 9.6); c.on(j, BLU[2]); c.on(j & (xs + ys < 23), BLU[3]); c.on(j & (xs + ys > 38), BLU[1])
    for p in ([(10, 7), (15, 4), (19, 7), (16, 12), (18, 16), (15, 20), (12, 14), (9, 12)], [(21, 6), (26, 9), (27, 15), (23, 18), (21, 13)]):
        m = poly(w, h, p) & j; c.on(m, GRN[2]); c.on(m & (xs + ys < 23), GRN[3]); c.on(m & (xs > 24), GRN[1])
    [c.on(j & (np.abs(ys - 13 - s - .02 * (xs - 17.5) ** 2) < .5) & (xs % 2 == 0), BLU[4]) for s in (-5, 1, 6)]; c.r(12, 5, 13, 6, WHT[4]); c.px(11, 7, WHT[4]); return c


def frame_():
    """the counting frame, as big as a child: ten to a wire, and nineteen pushed over. Canvas 58 x 52, foot (29, 44)"""
    w, h, F = 58, 52, 44
    c = Cv(w, h)
    for x in (5, 49):
        c.r(x, 4, x + 3, F, OUT); c.r(x + 1, 5, x + 2, F - 1, OAK[3]); c.r(x + 1, 5, x + 1, F - 1, OAK[5]); P(c, [(x - 3, F), (x - 1, F - 4), (x + 4, F - 4), (x + 6, F)], OAK[3])
    c.r(4, 3, 53, 7, OUT); c.r(5, 4, 52, 6, OAK[3]); c.r(5, 4, 52, 4, OAK[5]); c.r(8, F - 8, 49, F - 5, OUT); c.r(9, F - 7, 48, F - 6, OAK[3]); c.r(9, F - 7, 48, F - 7, OAK[4])
    for i, q in enumerate((RED, MUS, BLU, SCH, ROS)):
        y = 11 + i * 5; c.r(9, y, 48, y, IRN[3]); c.r(9, y + 1, 48, y + 1, IRN[1]); n = (10, 9, 0, 0, 0)[i]
        for b in range(10):                                                                                           # each bead three wide, a dark line between it and the next
            x = 48 - (n - b) * 3 + 1 if b < n else 10 + (b - n) * 3; c.r(x - 1, y - 1, x + 2, y + 1, OUT); c.r(x, y - 2, x + 1, y + 2, OUT) ; c.r(x, y - 1, x + 1, y + 1, q[2]); c.px(x, y - 1, q[4]); c.px(x + 1, y + 1, q[1])
    return c


def tea():
    """a round table, a cloth to the edge of it, tea for one, eleven apples. Canvas 48 x 50, foot (24, 42)"""
    w, h, F = 48, 50, 42
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 24
    c.r(21, T + 6, 26, F - 6, OUT); c.r(22, T + 6, 25, F - 6, OAK[3]); c.r(22, T + 6, 22, F - 6, OAK[5]); [bar(c, (23, F - 8), q, 2, OAK[2], OAK[4]) for q in ((13, F - 1), (34, F - 1))]; bar(c, (22, F - 8), (22, F + 1), 3, OAK[3], OAK[5], OAK[1])
    k = ell(w, h, 23.5, T + 4, 20.6, 7.4) | (rect(w, h, 3, T - 1, 44, T + 4)); c.on(k, OUT)
    for x in range(4, 44):                                                                                            # a white cloth with a green stripe, hanging a hand's breadth
        e = T + 4 + 6.6 * np.sqrt(max(0, 1 - ((x - 23.5) / 20.) ** 2)) + .8 * np.sin(x * .9); q = np.cos(x * .9); c.r(x, T - 1, x, int(e), WHT[3] if q > .3 else WHT[1] if q < -.6 else WHT[2]); c.r(x, int(e) - 2, x, int(e) - 1, SCH[3] if q > -.3 else SCH[2])
    c.on(ell(w, h, 23.5, T - 1, 20.6, 7), OUT); c.on(ell(w, h, 23.5, T - 1, 19.8, 6.3), WHT[3]); c.on(ell(w, h, 18, T - 2.6, 12, 3.6), WHT[4]); m = np.abs(np.hypot((xs - 23.5) / 19.8, (ys - T + 1) / 6.3) - .86) < .06; c.on(m, SCH[3])
    k = ell(w, h, 13, T - 4, 9, 3.6) | (ell(w, h, 13, T - 4, 7.6, 6.4) & (ys > T - 4)); c.on(k, OUT); j = k & ~edge(k); c.on(j, BLU[2]); c.on(j & (xs < 9), BLU[4]); c.on(j & (xs > 18), BLU[1])                                                              # the apples: four, four, three
    [(c.on(ell(w, h, x, y, 2.1, 2.1), OUT), c.r(x - 1, y - 1, x + 1, y + 1, (GRN if i in (1, 6, 8) else RED)[2]), c.px(x - 1, y - 1, (GRN if i in (1, 6, 8) else RED)[4]), c.px(x + 1, y + 1, (GRN if i in (1, 6, 8) else RED)[1])) for i, (x, y) in enumerate(((12, T - 10), (9, T - 9), (16, T - 9), (6, T - 7), (19, T - 7), (10, T - 7), (14, T - 7), (8, T - 5), (12, T - 5), (16, T - 5), (18, T - 5)))]; k = ell(w, h, 13, T - 4, 9, 3.6) | (ell(w, h, 13, T - 4, 7.6, 6.4) & (ys > T - 4)); k &= ys > T - 5; c.on(k, OUT); j = k & ~edge(k); c.on(j, BLU[2]); c.on(j & (xs < 9), BLU[4]); c.on(j & (xs > 18), BLU[1])
    stamp(c, 26, T - 13, ('........OO.......', '.......OttO......', '.....OOOOOOO.....', '..OOObbbbbbOO..OO', '.ObOObBBbbbbO.ObO', 'ObO.ObBbbbbbOOObO', 'ObO.ObbbbbbbbbbO.', 'ObO.ObbbbbbbdbO..', '.ObOObbbbbbddO...', '..OOOObbbbddO....', '......OOOOOO.....'), {'O': OUT, 'b': OAK[2], 'B': OAK[5], 'd': OAK[1], 't': OAK[4]})      # a brown pot
    c.on(ell(w, h, 27, T + 2, 4.6, 1.8), OUT); c.on(ell(w, h, 27, T + 1.8, 3.6, 1), WHT[1]); c.r(25, T - 2, 29, T + 1, OUT); c.r(26, T - 1, 28, T, ROS[3]); c.r(26, T - 1, 28, T - 1, '#8a5432'); c.px(30, T - 1, OUT); return c


def wicker():
    """like a woman in a story: a basket chair with a green cushion. Canvas 48 x 46, foot (22, 38)"""
    w, h, F = 48, 46, 38
    c = Cv(w, h); ys, xs = grid(w, h); w_ = lambda k: (c.on(k, CML[2]), c.on(k & ((xs // 2 + ys) % 3 == 0), CML[1]), c.on(k & ((xs // 2 + ys) % 3 == 1) & (xs % 2 == 0), CML[3]))
    for x in (8, 32):
        c.r(x, F - 6, x + 3, F, OUT); c.r(x + 1, F - 6, x + 2, F - 1, CML[1]); c.r(x + 1, F - 6, x + 1, F - 1, CML[3])
    k = poly(w, h, [(7, 22), (7, 12), (11, 5), (17, 2), (26, 2), (32, 5), (36, 12), (36, 22), (33, 26), (10, 26)]); c.on(k, OUT); j = k & ~edge(k); w_(j); c.on(j & ~np.roll(j, 2, 0), CML[4]); c.on(j & (xs > 33), CML[1])                                        # the back, round
    k = poly(w, h, [(12, 10), (16, 7), (27, 7), (31, 10), (31, 22), (12, 22)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SCH[2]); c.on(j & (ys < 10), SCH[4]); c.on(j & (xs < 15), SCH[3]); c.on(j & (xs > 28), SCH[1]); [c.px(x, y, SCH[1]) for x, y in ((18, 13), (25, 13), (21, 17))]; [c.px(x - 1, y - 1, SCH[4]) for x, y in ((18, 13), (25, 13), (21, 17))]
    k = poly(w, h, [(9, 21), (34, 21), (36, 27), (7, 27)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SCH[3]); c.on(j & (ys < 23), SCH[4]); c.on(j & (ys > 25), SCH[2])
    k = poly(w, h, [(6, 27), (37, 27), (35, F - 3), (8, F - 3)]); c.on(k, OUT); j = k & ~edge(k); w_(j); c.on(j & (ys < 29), CML[4]); c.on(j & (xs > 33), CML[1])                                                                                   # its skirt
    for x0, x1 in ((2, 9), (34, 41)):                                                                                 # arms, rolled
        k = poly(w, h, [(x0 + 1, 17), (x1 - 1, 17), (x1, 20), (x1 - 1, 32), (x0 + 1, 32), (x0, 20)]); c.on(k, OUT); j = k & ~edge(k); w_(j); c.on(j & (ys < 20), CML[4]); c.on(j & (xs == x1 - 1), CML[0])
    return c


def paint(cards=False):
    """the long table: nineteen paper lanterns want making by the twenty-first, paste, paint. In the eleventh chapter it's place cards, a hundred and thirteen; it's handwriting practice. Canvas 80 x 58,
    foot (40, 50)"""
    w, h, F = 80, 58, 50
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 25; sh = lambda x0, x1, y: c.r(x0, y, x1, y, OAK[2])
    for x in (7, 68):
        c.r(x, T + 4, x + 5, F, OUT); c.r(x + 1, T + 4, x + 4, F - 1, OAK[3]); c.r(x + 1, T + 4, x + 1, F - 1, OAK[5]); c.r(x + 4, T + 4, x + 4, F - 1, OAK[1]); c.r(x - 1, T + 12, x + 6, T + 14, OUT); c.r(x, T + 13, x + 5, T + 13, OAK[4])
    c.r(13, F - 9, 67, F - 6, OUT); c.r(14, F - 8, 66, F - 7, OAK[2]); c.r(14, F - 8, 66, F - 8, OAK[3]); k = poly(w, h, [(7, T - 13), (72, T - 13), (76, T), (3, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[4]); c.on(j & (ys < T - 11), OAK[5]); grain(c, j & (ys > T - 10), OAK[3], 14, 5, (6, 14)); c.r(3, T, 76, T + 5, OUT); c.r(4, T + 1, 75, T + 4, OAK[3]); c.r(4, T + 1, 75, T + 1, OAK[5]); c.r(4, T + 4, 75, T + 4, OAK[1])
    if cards:
        def tent(x, y, n=9, q=OUT):                                                                                   # a card folded so that it stands, one name on it
            P(c, [(x, y), (x + 2, y - 6), (x + n + 1, y - 6), (x + n - 1, y)], WHT[4]); P(c, [(x + n - 1, y), (x + n + 1, y - 6), (x + n + 3, y)], WHT[1]); c.r(x + 3, y - 3, x + n - 3 - (x % 3), y - 3, q); c.px(x + 3, y - 4, q); c.r(x, y + 1, x + n + 3, y + 1, OAK[2])
        for x, n, y, L in ((9, 6, T - 5, (0, 1, 0, 2, 1, 0)), (62, 9, T - 4, (0, 0, 1, -1, 0, 1, 2, 0, 1)), (12, 2, T - 1, (1, 0))):     # flat ones, in piles that nobody squared
            sh(x, x + 11, y + 1); [(c.r(x + d, y - i * 2 - 2, x + d + 9, y - i * 2, OUT), c.r(x + d + 1, y - i * 2 - 1, x + d + 8, y - i * 2 - 1, WHT[3 if i % 2 else 2])) for i, d in enumerate(L[:n])]; d = L[n - 1]; c.r(x + d, y - n * 2 - 2, x + d + 9, y - n * 2 + 1, OUT); c.r(x + d + 1, y - n * 2 - 1, x + d + 8, y - n * 2, WHT[4]); c.r(x + d + 3, y - n * 2, x + d + 6, y - n * 2, BLU[1])
        tent(22, T - 6, 9, BLU[1]); tent(36, T - 7, 9, RED[1])                                                         # two stand
        P(c, [(27, T - 1), (28, T - 5), (40, T - 5), (40, T - 1)], WHT[4]); c.r(30, T - 3, 33, T - 3, BLU[1]); c.px(30, T - 4, BLU[1]); c.r(27, T, 41, T, OAK[2]); c.r(43, T - 3, 52, T - 1, OUT); c.r(44, T - 2, 50, T - 2, MUS[3]); c.px(51, T - 2, WHT[3])      # and one's half a name, the pencil beside it
        sh(50, 60, T - 4); c.r(51, T - 12, 58, T - 5, OUT); c.r(52, T - 11, 57, T - 6, '#d4e4e2'); c.r(52, T - 9, 57, T - 6, WHT[3]); c.r(52, T - 8, 57, T - 7, BLU[2]); c.r(50, T - 14, 59, T - 12, OUT); c.r(51, T - 13, 58, T - 13, IRN[4]); bar(c, (55, T - 14), (58, T - 20), 1, OAK[4], OAK[5]); return c      # the glue
    sh(9, 31, T - 1); lantern(c, 9, T - 13, RED); lantern(c, 20, T - 12, MUS)
    P(c, [(35, T - 10), (49, T - 10), (51, T - 3), (34, T - 3)], WHT[3]); [c.r(x, T - 9, x, T - 4, SCH[2]) for x in (38, 42, 46)]; [c.r(x, T - 9, x, T - 4, SCH[4]) for x in (39, 43, 47)]; c.r(35, T - 3, 50, T - 3, WHT[1]); sh(35, 51, T - 2)                                                                                          # one that's still flat, cut to its folds
    sh(54, 72, T - 3)
    for x, q in ((54, RED), (60, BLU), (66, MUS)):                                                                    # paint, a brush in one
        c.r(x, T - 10, x + 4, T - 4, OUT); c.r(x + 1, T - 9, x + 3, T - 5, '#d4e4e2'); c.r(x + 1, T - 7, x + 3, T - 5, q[2]); c.px(x + 1, T - 9, WHT[4])
    bar(c, (62, T - 10), (65, T - 17), 1, OAK[4]); c.r(65, T - 19, 67, T - 17, BLU[2])
    lantern(c, 50, T + 6, BLU, 1); c.r(54, T + 1, 54, T + 2, OUT); return c                                              # one hangs from a nail in the table's edge


def tree(rope=False):
    """by the door: her camel coat by its loop, her hat with the leaf in it, an umbrella by its crook. In the seventh chapter a rope with nineteen knots hangs there: they walk in on it, for the fog. Canvas 48 x 72, foot (20, 64)"""
    w, h, F = 48, 72, 64
    c = Cv(w, h); ys, xs = grid(w, h); bar(c, (19, 3), (19, F - 4), 2, WAL[3], WAL[5], WAL[1]); [bar(c, (19, F - 9), q, 2, WAL[2], WAL[4]) for q in ((8, F - 1), (31, F - 1))]; bar(c, (19, F - 9), (19, F + 1), 2, WAL[3], WAL[5], WAL[1])
    for s in (-1, 1):                                                                                                 # bent arms, a knob at the end of each
        for d in range(11):
            X, Y = 20 + s * (2 + d), int(round(15 - 4 * np.sin(d * .3))); c.r(X, Y - 1, X + 1, Y + 1, OUT); c.px(X, Y, WAL[4])
        disc(c, 20 + s * 13, 14, 1.6, 1.6, WAL[4])
    cloth(c, [(3, 20), (7, 19), (7, 36), (6, 40), (2, 40), (1, 36)], CML, ((4, 24, 3, 38),), 1, 2); cloth(c, [(14, 19), (18, 21), (19, 35), (18, 39), (14, 39), (13, 34)], CML, ((16, 26, 16, 38),), 1, 2); c.r(2, 38, 5, 39, CML[1]); c.r(15, 37, 17, 38, CML[1])      # two sleeves, hanging
    cloth(c, [(4, 19), (8, 16), (12, 16), (16, 19), (17, 42), (11, 43), (10, 42), (3, 43)], CML, ((6, 30, 5, 41),), 2, 2); P(c, [(7, 16), (13, 16), (14, 20), (11, 25), (10, 25), (6, 20)], CML[3]); c.r(10, 17, 10, 42, CML[0]); [c.px(12, y, WAL[1]) for y in (28, 33, 38)]; c.r(4, 34, 7, 34, CML[0]); c.r(13, 34, 15, 34, CML[0]); c.r(9, 13, 9, 15, OUT)
    c.on(ell(w, h, 20, 7, 9.4, 3), OUT); c.on(ell(w, h, 20, 6.6, 8.4, 2), SCH[2]); k = ell(w, h, 20, 5, 5.4, 3.4); k[:1] = False; c.on(k, OUT); c.on(ell(w, h, 20, 5.4, 4.4, 2.4), SCH[2]); c.r(17, 4, 19, 5, SCH[4]); c.r(16, 6, 24, 6, RED[2]); c.px(24, 4, MUS[3]); c.px(25, 3, MUS[3])
    if rope:
        L = [(34 - 4.6 * np.cos(np.pi * t) * (1 + .25 * np.sin(np.pi * t)), 14 + 34 * (1 - abs(2 * t - 1) ** 3.2)) for t in np.linspace(0, 1, 400)]; E_ = [(30.5 - i * .12, 15 + i) for i in range(12)]
        for X, Y in L + E_:
            c.on(np.hypot(xs - X, ys - Y) < 1.8, OUT)
        for X, Y in L + E_:
            c.px(int(round(X)), int(round(Y)), CML[4] if int(round(Y + X)) % 3 else CML[2])
        D = np.concatenate([[0], np.cumsum(np.hypot(np.diff([q[0] for q in L]), np.diff([q[1] for q in L])))])
        for X, Y in [L[int(np.searchsorted(D, v))] for v in range(8, int(D[-1]) - 4, 10)] + [E_[-1]]:                    # its knots, of the same rope, thick enough to hold on to
            c.on(ell(w, h, X, Y, 2.7, 2.4), OUT); c.on(ell(w, h, X, Y, 1.6, 1.3), CML[3]); c.px(int(round(X)) - 1, int(round(Y)) - 1, CML[4])
        c.r(29, 11, 33, 16, OUT); [c.r(30, y, 32, y, CML[4 - y % 2 * 2]) for y in range(12, 16)]; return c      # turned round the arm
    for a in np.linspace(-.5, 3.3, 30):                                                                               # the crook, over the arm
        c.on(np.hypot(xs - 32.5 - 3 * np.cos(a), ys - 13 + 3.4 * np.sin(a)) < 1.5, OUT)
    c.r(34, 13, 37, 23, OUT); c.r(35, 13, 36, 22, WAL[4]); [c.px(int(round(32.5 + 3 * np.cos(a))), int(round(13 - 3.4 * np.sin(a))), WAL[5]) for a in np.linspace(-.4, 3.2, 24)]
    k = poly(w, h, [(32, 23), (39, 23), (40, 27), (37, 45), (34, 45), (31, 27)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (xs < 34), RED[3]); c.on(j & (xs > 37), RED[1]); bar(c, (35, 25), (35, 44), 0, RED[1]); [c.r(35, y, 35, y, RED[1]) for y in range(24, 44)]; c.r(31, 32, 39, 34, OUT); c.r(33, 33, 38, 33, MUS[3]); c.r(35, 45, 36, 50, OUT); c.px(35, 46, IRN[4]); c.px(35, 47, IRN[4]); return c


def bed():
    """brass, narrow, and the quilt is a hundred square: ten by ten, the squares themselves in red, corner to corner. A nightcap, a book. Canvas 58 x 108, foot (29, 100)"""
    w, h, F = 58, 108, 100
    c = Cv(w, h); ys, xs = grid(w, h)
    for x in (4, 51):
        c.r(x, 14, x + 3, 50, OUT); c.r(x + 1, 15, x + 2, 50, BRS[2]); c.r(x + 1, 15, x + 1, 50, BRS[3]); disc(c, x + 1.5, 12, 2.4, 2.4, BRS[2]); c.px(x + 1, 11, BRS[3])
    for a in np.linspace(0, np.pi, 90):                                                                               # the head: a hoop, a lower hoop, six uprights
        for r, q in ((1.7, OUT),):
            c.on(np.hypot(xs - 29 - 23 * np.cos(a), ys - 18 + 12 * np.sin(a)) < r, q)
    [c.r(x, 11, x + 2, 40, OUT) for x in (13, 21, 28, 35, 43)]; [c.r(x + 1, 10, x + 1, 40, BRS[2]) for x in (13, 21, 28, 35, 43)]; c.r(6, 21, 52, 24, OUT); c.r(7, 22, 51, 23, BRS[2]); c.r(7, 22, 51, 22, BRS[3])
    for a in np.linspace(0, np.pi, 90):
        c.px(int(round(29 + 23 * np.cos(a))), int(round(18 - 12 * np.sin(a))), BRS[3] if a > 1.2 else BRS[2])
    c.r(5, 34, 52, F - 7, OUT); c.r(6, 35, 51, F - 8, WHT[2])
    k = poly(w, h, [(10, 34), (13, 28), (44, 28), (48, 34), (47, 42), (44, 45), (13, 45), (10, 42)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (ys < 32), WHT[4]); c.on(j & ((ys > 41) | (xs > 44)), WHT[1]); c.on(ell(w, h, 29, 37, 11, 2.6), WHT[2])
    x0, y0, e = 6, 49, F - 24; k = poly(w, h, [(4, 47), (53, 47), (54, e), (55, F - 9), (45, F - 6), (30, F - 9), (15, F - 6), (3, F - 9), (3, e)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SCH[2]); n = 0
    for r in range(6):                                                                                                # what shows of ten rows
        for q in range(10):
            a, b = 5 + q * 5 - (q > 4) * 1, 49 + r * 5; col = RED[2] if r + 2 == q else (CRM[3], BLU[3], CRM[2], MUS[3], CRM[3], SCH[4], ROS[3])[((r + 3) * (q + 1)) % 7]; c.r(a, b, a + 3, b + 3, col); c.r(a, b, a + 3, b, M(col, '#ffffff', .4)); c.r(a + 3, b + 1, a + 3, b + 3, M(col, '#3a2430', .2))
    c.on(j & (ys > e + 3), SCH[2]); c.on(j & (ys > e + 3) & (xs < 9), SCH[3]); c.on(j & (ys > e + 3) & (xs > 47), SCH[1]); [c.on(j & (ys > e + 5) & (np.abs(xs - x) < 1), SCH[1]) for x in (17, 31, 45)]; [c.on(j & (ys > e + 5) & (np.abs(xs - x + 3) < 1), SCH[3]) for x in (17, 31)]; c.r(4, e + 3, 53, e + 3, SCH[4]); c.on(j & np.roll(edge(k), -2, 0) & (ys > e + 8), MUS[2])
    c.r(5, 43, 52, 48, OUT); c.r(6, 44, 51, 47, WHT[3]); c.r(6, 44, 51, 44, WHT[4]); [c.px(x, 46, BLU[3]) for x in range(8, 50, 2)]
    c.on(poly(w, h, [(33, 60), (47, 57), (49, 66), (35, 68)]), SCH[1]); k = poly(w, h, [(31, 58), (44, 55), (47, 63), (34, 66)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, RED[2]); c.on(j & (ys < 58), RED[3]); c.on(j & (xs < 34), RED[1]); P(c, [(34, 66), (47, 63), (47, 65), (34, 68)], WHT[3]); [c.r(x, y, x + 4, y, MUS[3]) for x, y in ((37, 60), (38, 61))]                                                             # a book, open
    for x in (4, 49):
        c.r(x, F - 14, x + 4, F, OUT); c.r(x + 1, F - 13, x + 3, F - 1, BRS[2]); c.r(x + 1, F - 13, x + 1, F - 1, BRS[3]); disc(c, x + 2, F - 15, 2.4, 2.4, BRS[2]); c.px(x + 1, F - 16, BRS[3])
    c.r(8, F - 5, 49, F - 3, OUT); c.r(9, F - 4, 48, F - 4, BRS[2]); return c


def settle(his=False):
    """a settle under the shelf of forty years: costumes, a paper crown, a box marked with a mitten: what nobody's collected. After the ring it's somebody's bed: a blanket slept in, a pillow with a dent, a flashlight, a jar.
    Canvas 82 x 56, foot (41, 48)"""
    w, h, F = 82, 56, 48
    c = Cv(w, h); ys, xs = grid(w, h); T = F - 15
    c.r(6, T - 19, 75, T + 1, OUT); c.r(7, T - 18, 74, T, SCH[2]); [c.r(x, T - 15, x, T, SCH[1]) for x in range(15, 74, 9)]; [c.r(x + 1, T - 15, x + 1, T, SCH[3]) for x in range(15, 72, 9)]; c.r(5, T - 21, 76, T - 17, OUT); c.r(6, T - 20, 75, T - 18, SCH[3]); c.r(6, T - 20, 75, T - 20, SCH[4])
    c.r(4, T, 77, F, OUT); c.r(5, T + 1, 76, F - 1, SCH[2]); c.r(5, T + 1, 76, T + 1, SCH[4]); [bx(c, x, T + 4, x + 21, F - 3, SCH, 2) for x in (7, 30, 53)]
    if his:
        c.r(8, T - 4, 73, T + 2, OUT); c.r(9, T - 3, 72, T + 1, WHT[3]); c.r(9, T - 3, 72, T - 3, WHT[4]); c.r(9, T + 1, 72, T + 1, WHT[1])
        k = poly(w, h, [(8, T - 1), (8, T - 9), (11, T - 13), (24, T - 12), (28, T - 9), (28, T - 2), (24, T)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (ys < T - 9), WHT[4]); c.on(j & (ys > T - 3), WHT[1]); d = np.hypot((xs - 18) / 6., (ys - T + 6) / 3.); c.on(d < 1, WHT[1]); c.on((d < 1) & (ys < T - 6), WHT[0]); c.on((d < .72) & (ys > T - 7), WHT[2])      # the pillow, and where a head's been
        k = poly(w, h, [(34, T - 2), (39, T - 6), (47, T - 4), (56, T - 7), (65, T - 5), (73, T - 5), (73, F - 5), (68, F - 3), (62, F - 6), (56, F - 3), (50, F - 6), (44, F - 3), (38, F - 6), (34, F - 5)]); c.on(k, OUT); j = k & ~edge(k); top = ys < T + 1; c.on(j, BLU[2]); c.on(j & top, BLU[3])      # the blanket, thrown back, hanging down in front
        c.on(j & (np.abs((xs + (T - ys) * .5 * top) % 11 - 2) < 1), RED[2]); c.on(j & (np.abs((ys - T) % 7 - 3) < .6), MUS[2]); c.on(j & (ys == T + 1), BLU[4])
        for x0, y0, x1, y1 in ((43, T + 2, 44, F - 5), (50, T + 3, 50, F - 8), (56, T + 2, 57, F - 5), (62, T + 3, 62, F - 8), (68, T + 2, 68, F - 5), (48, T - 4, 45, T), (61, T - 5, 58, T)):
            for y in range(y0, y1 + 1):
                x = int(round(x0 + (x1 - x0) * (y - y0) / float(max(1, y1 - y0)))); j[y, x] and (c.px(x, y, BLU[1]), c.px(x - 1, y, BLU[3]))
        k = poly(w, h, [(33, T - 1), (38, T - 6), (43, T - 5), (39, T), (40, F - 7), (36, F - 5), (32, F - 7)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, WHT[3]); c.on(j & (xs > 37), WHT[2]); c.on(j & (ys < T - 1), WHT[4])                       # its edge turned over
        stamp(c, 60, T - 9, ('.OOOOOOO.OOO', 'OrRRRRRROyyO', 'OrRRRRRROyyO', '.OOOOOOO.OOO'), {'O': OUT, 'R': RED[2], 'r': RED[3], 'y': '#fbeaa8'})                                                                                # the flashlight, out
        for x in (10, 19):                                                                                            # his shoes, side by side, laces in
            stamp(c, x, F - 5, ('.OOO....', 'OwOwO...', 'OaaaaOO.', 'ObaawaaO', 'ObbbbbbO', 'OssssssO', '.OOOOOO.'), {'O': OUT, 'a': WAL[4], 'b': WAL[3], 'w': WHT[3], 's': WHT[1]})
        c.r(62, T - 29, 69, T - 21, OUT); c.r(63, T - 28, 68, T - 22, '#d4e6e4'); [c.r(x, y, x + 1, y + 1, q[2]) for x, y, q in ((63, T - 23, BLU), (66, T - 23, RED), (65, T - 25, GRN), (63, T - 26, MUS))]; c.r(62, T - 30, 69, T - 29, OUT); c.r(63, T - 30, 68, T - 30, BRS[3])      # a jar of marbles; he's lost two already
    else:
        k = poly(w, h, [(8, T - 2), (9, T - 13), (28, T - 13), (29, T - 2)]); bx(c, 9, T - 12, 29, T + 1, CML, 3); c.r(8, T - 14, 30, T - 11, OUT); c.r(9, T - 13, 29, T - 12, CML[4]); stamp(c, 15, T - 9, ('.aa...', '.aa.a.', '.aaaaa', '.aaaa.', '.aaa..', '.aaa..'), {'a': RED[2]}); cloth(c, [(23, T - 16), (30, T - 15), (31, T - 6), (28, T - 5), (27, T - 11), (22, T - 12)], ROS, (), 1, 1)            # LOST, with a mitten on it
        for i, q in enumerate((ROS, BLU, WHT, MUS, SCH)):                                                                 # costumes, folded
            y = T - 1 - i * 3; c.r(34 + i % 2, y - 2, 52 - i % 3, y + 1, OUT); c.r(35 + i % 2, y - 1, 51 - i % 3, y, q[2] if q is not WHT else q[3]); c.r(35 + i % 2, y - 1, 49 - i % 3, y - 1, q[4])
        P(c, [(36, T - 16), (36, T - 23), (39, T - 19), (43, T - 25), (47, T - 19), (50, T - 23), (50, T - 16)], MUS[3]); c.r(37, T - 17, 49, T - 17, MUS[1]); [c.px(x, T - 19, RED[2]) for x in (39, 43, 47)]                                                              # a paper crown
        c.on(ell(w, h, 63, T + 1.5, 9.4, 3.4), OUT); c.on(ell(w, h, 63, T + 1, 8.4, 2.4), MUS[2]); c.on(ell(w, h, 61, T + .4, 6, 1.3), MUS[3]); c.px(63, T + 1, MUS[1])      # and a round cushion for whoever's waiting
    for x in (2, 74):                                                                                                 # its ends
        k = poly(w, h, [(x, F), (x, T - 13), (x + 2, T - 16), (x + 5, T - 13), (x + 5, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, SCH[3] if x < 9 else SCH[2]); c.on(j & (xs == x + 1), SCH[4])
    return c


def puppets():
    """indoor play: a fox, a goose and a very good Dr. Ashby out of a sock look over the rim; the goose has an arm out. Canvas 42 x 46, foot (21, 38)"""
    w, h, F = 42, 46, 38
    c = Cv(w, h); ys, xs = grid(w, h); K_ = {'O': OUT, 'f': '#d8743a', 'F': '#f0a060', 'd': '#a84c24', 'w': WHT[4], 'v': WHT[2], 'y': MUS[3], 'Y': MUS[2], 's': IRN[4], 'S': IRN[5], 'z': IRN[3], 'g': BLU[4], 'r': RED[2], 'b': BLU[2], 'B': BLU[3], 'n': BLU[1], 'k': SCH[2], 'K': SCH[3]}
    stamp(c, 15, 1, ('...OOOOO....', '..OSSssszO..', '.OSSsssszzO.', '.OSssssszzO.', 'OOOOOsOOOOO.', 'OgwOOsOgwOO.', 'OgggOsOgggO.', '.OOOsssOOOO.', '.OSssOssszO.', '.OSsrrrsszO.', '..OSssszzO..', '..OkKkkkkO..', '..OkKkkkkO..', '..OkKkkkkO..', '..OkKkkkkO..', '..OkKkkkkO..', '..OkKkkkkO..', '..OkKkkkkO..'), K_)
    stamp(c, 3, 5, ('.O.......O...', 'OfO.....OfO..', 'OFfO...OfdO..', 'OFffOOOffdO..', 'OFffffffffO..', 'OFfOfffOfdO..', 'OwwfffffwwO..', '.OwwwOwwwO...', '..OwwwwwO....', '..OrrrrrO....', '..OrRrrrO....'.replace('R', 'r'), '..OrrrrrO....', '..OrrrrrO....', '..OrrrrrO....', '..OrrrrrO....'), K_)
    stamp(c, 27, 6, ('...OOOOO..', '..OwwwwwO.', '..OwwwwvO.', 'OOOwOwwvO.', 'OyyywwwvO.', 'OYYYwwwvO.', '.OOOwwvvO.', '...OwwvO..', '...OwwvO..', '..OBbbbnO.', '.OBbbbbnO.', '.OBbbbbnO.', '.OBbbbbnO.'), K_)
    k = poly(w, h, [(5, 22), (36, 22), (33, F), (8, F)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, CML[2]); c.on(j & (((xs // 2 + ys // 2) % 2) == 0), CML[3]); c.on(j & (xs < 9), CML[4]); c.on(j & (xs > 31), CML[1]); c.r(4, 20, 37, 23, OUT); c.r(5, 21, 36, 22, CML[3]); c.r(5, 21, 16, 21, CML[4])
    stamp(c, 26, 18, ('.OOOOO.', 'OBbbbnO', 'OBbbbnO', 'OBbbnO.', 'OBbbnO.', 'OBbbnO.', 'OBbbnO.', 'OvvvvO.', 'OwwwvO.', 'OwwwvO.', '.OOOO..'), K_); return c                                               # one sleeve over the rim, a white mitt at the end of it


def hop():
    """a runner for the way in, woven as a hopscotch, one to eight; you can't not. Canvas 46 x 98, foot (23, 95)"""
    w, h = 46, 98
    c = Cv(w, h); ys, xs = grid(w, h); weave = lambda k, a, b: (c.on(k, a), c.on(k & (ys % 2 == 0) & ((xs + ys) % 4 < 2), b))
    c.r(1, 3, 44, 94, OUT); weave(rect(w, h, 2, 4, 43, 93), SCH[1], M(SCH[1], SCH[0], .5)); weave(rect(w, h, 5, 7, 40, 90), SCH[2], M(SCH[2], SCH[1], .45)); [c.r(x, y, x, y + 1, CML[4]) for y in (1, 95) for x in range(2, 44, 3)]
    y = 91
    for row in ('1', '2', '34', '5', '67', '8'):
        n = 14; a = [16] if len(row) == 1 else [8, 24]
        for x, q in zip(a, row):
            Q = (RED, MUS, BLU, ROS)[int(q) % 4]; weave(rect(w, h, x, y - n + 1, x + 14, y - 1), Q[2], M(Q[2], Q[1], .4)); [c.px(u, v, CRM[2]) for u in range(x, x + 15) for v in (y - n + 1, y - 1) if u % 3]; [c.px(u, v, CRM[2]) for v in range(y - n + 1, y) for u in (x, x + 14) if v % 3]; num(c, x + 6, y - n + 5, q, CRM[4])
        y -= n
    return c


# ---------------------------------------------------------------- what hangs on the wall
def abc():
    """the rug: the alphabet all the way round it, for people who can't sit still, and in the middle a goose. Canvas 118 x 62, foot (59, 48)"""
    w, h = 118, 62
    c = Cv(w, h); ys, xs = grid(w, h); c.r(3, 1, 114, 60, OUT); c.r(4, 2, 113, 59, RED[1]); c.r(5, 3, 112, 58, RED[2]); c.r(15, 13, 102, 48, OUT); c.r(16, 14, 101, 47, CRM[2]); c.r(18, 16, 99, 45, SCH[2]); c.r(19, 17, 98, 44, SCH[1])
    [c.r(x, y, x + 1, y, CRM[3]) for x in (1, 115) for y in range(2, 60, 3)]; c.on(rect(w, h, 19, 17, 98, 44) & ((xs + ys) % 6 == 0) & ((xs - ys) % 6 == 0), SCH[2])
    A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; pos = [(9 + i * 11, 5) for i in range(10)] + [(106, 15), (106, 24), (106, 33)] + [(108 - i * 11, 51) for i in range(10)] + [(8, 42), (8, 33), (8, 24)]
    for a, (x, y) in zip(A, pos):
        g = ABC[a] if a != 'V' else ('b...b', 'b...b', '.b.b.', '.b.b.', '..b..'); x -= a == 'V'; [(c.px(x + i + 1, y + j + 1, RED[1]), c.px(x + i, y + j, CRM[4] if (i + j) % 2 else CRM[2])) for j, row in enumerate(g) for i, q in enumerate(row) if q not in '. ']
    c.on(ell(w, h, 59, 34, 13, 7), CRM[3]); c.on(ell(w, h, 59, 32, 11, 5) & (ys < 33), CRM[4]); c.on(poly(w, h, [(69, 33), (78, 26), (74, 37), (66, 40)]), CRM[3]); c.on(poly(w, h, [(42, 20), (48, 20), (50, 27), (55, 31), (50, 38), (45, 31)]), CRM[3]); [c.r(x, y, x + 1, y, CRM[4]) for x, y in ((43, 22), (44, 24), (44, 26), (45, 28), (46, 30))]; c.on(ell(w, h, 45, 20, 4, 3.4), CRM[4]); c.on(poly(w, h, [(41, 20), (35, 22), (41, 23)]), MUS[2]); c.px(44, 19, OUT); [c.px(x, y, CRM[1]) for x, y in ((58, 34), (59, 35), (60, 35), (61, 35), (62, 34), (63, 33), (64, 32), (56, 37), (57, 38), (58, 38))]; [c.r(x, 41, x, 43, MUS[2]) for x in (56, 62)]; [c.r(x - 2, 43, x, 43, MUS[2]) for x in (56, 62)]
    c.a[17:45, 19:99] = c.a[17:45, 19:99][:, ::-1].copy(); return c                                                  # (looking at the tea table)


def _desk1(c, x, F, box=False):
    """one of the first school's own desks, for one: a lid that slopes to you on two brass hinges, a level strip behind it with the inkwell and a groove, turned legs, a rail for the feet. 34 wide"""
    w, h = c.w, c.h; ys, xs = grid(w, h); T = F - 20
    for u, d in ((x + 5, 5), (x + 26, 5)):                                                                             # the legs behind
        c.r(u, T, u + 3, F - d, OUT); c.r(u + 1, T, u + 2, F - d - 1, OAK[1])
    for u in (x + 1, x + 29):
        c.r(u, T + 4, u + 4, F, OUT); c.r(u + 1, T + 4, u + 3, F - 1, OAK[3]); c.r(u + 1, T + 4, u + 1, F - 1, OAK[5]); c.r(u, F - 9, u + 4, F - 9, OUT); c.r(u + 1, F - 8, u + 3, F - 8, OAK[4])
    c.r(x + 5, F - 6, x + 29, F - 4, OUT); c.r(x + 6, F - 5, x + 28, F - 5, OAK[3])
    c.r(x + 1, T, x + 33, T + 6, OUT); c.r(x + 2, T + 1, x + 32, T + 5, OAK[2]); c.r(x + 2, T + 5, x + 32, T + 5, OAK[1])                                                                                                         # the well under the lid
    k = poly(w, h, [(x + 3, T - 13), (x + 31, T - 13), (x + 32, T - 9), (x + 2, T - 9)]); c.on(k, OUT); c.on(k & ~edge(k), OAK[4])
    k = poly(w, h, [(x + 2, T - 9), (x + 32, T - 9), (x + 34, T + 1), (x, T + 1)]); c.on(k, OUT); j = k & ~edge(k); c.on(j, OAK[3]); c.on(j & (ys < T - 7), OAK[4]); c.r(x, T + 1, x + 34, T + 3, OUT); c.r(x + 1, T + 2, x + 33, T + 2, OAK[5])             # the lid, its lip in the light
    for u in (x + 7, x + 25):
        c.r(u, T - 10, u + 3, T - 7, OUT); c.r(u + 1, T - 9, u + 2, T - 8, BRS[3])
    c.on(ell(w, h, x + 27.5, T - 11, 2.4, 1.2), OUT); c.r(x + 27, T - 11, x + 28, T - 11, BLU[1]); c.r(x + 8, T - 11, x + 20, T - 11, OAK[1])
    return T


def lantern(c, x, y, q, s=0):
    """a paper lantern 9 wide, its top at y: a wire handle, two black hoops, ribs that follow the belly"""
    ys, xs = grid(c.w, c.h); [c.px(int(round(x + 4 + 4 * np.cos(a))), int(round(y - 1 - 4 * np.sin(a))), IRN[1]) for a in np.linspace(.1, 3.04, 16)]
    k = ell(c.w, c.h, x + 4, y + 5, 5.4, 5.2); c.on(k, OUT); j = k & ~edge(k); c.on(j, q[2]); c.on(j & (xs < x + 3), q[3]); c.on(j & (np.hypot(xs - x - 2, (ys - y - 3) * .8) < 1.6), q[4]); c.on(j & (xs > x + 6), q[1])
    for d in (0, 3, 6):
        [c.px(u, y + 2 + d + (abs(u - x - 4) < 3), q[1]) for u in range(x + 1, x + 8)]
    c.r(x + 1, y - 1, x + 7, y + 1, OUT); c.r(x + 2, y, x + 6, y, OAK[3]); c.r(x + 2, y + 10, x + 6, y + 11, OUT); s and c.r(x + 4, y + 12, x + 4, y + 14, q[3])


def pupil():
    """two of the first school's desks, side by side: on one forty years of initials and a reader left open, on the other a pencil box. Canvas 80 x 48, foot (40, 40)"""
    w, h, F = 80, 48, 40
    c = Cv(w, h); T = _desk1(c, 3, F); [stamp(c, x, y, s, {'a': OAK[1]}) for x, y, s in ((8, T - 4, ('a.a', 'aaa', 'a.a')), (28, T - 5, ('.a.', 'aaa', 'a.a')), (31, T - 2, ('aa', 'a.', 'aa')))]; P(c, [(14, T - 6), (20, T - 5), (26, T - 6), (27, T), (20, T), (13, T)], WHT[3]); c.r(20, T - 5, 20, T - 1, WHT[0]); [c.r(x, y, x + 3, y, BLU[3]) for x in (15, 22) for y in (T - 4, T - 2)]; c.r(12, T - 12, 16, T - 12, MUS[3]); c.px(17, T - 12, OUT)
    T = _desk1(c, 41, F); [stamp(c, x, y, s, {'a': OAK[1]}) for x, y, s in ((45, T - 3, ('aaa', '.a.', '.a.')), (68, T - 5, ('a.a', '.a.', 'a.a')))]; c.r(51, T - 9, 66, T - 1, OUT); c.r(52, T - 8, 65, T - 6, RED[3]); c.r(52, T - 8, 65, T - 8, RED[4]); c.r(52, T - 5, 65, T - 2, RED[2]); c.r(64, T - 5, 65, T - 2, RED[1]); c.r(58, T - 6, 59, T - 4, BRS[3]); return c


def line_():
    """on a string, with pegs: the train that's everybody, a house with nine lamps, a goose, and you. You have very long arms. It's a compliment. Canvas 104 x 38"""
    w, h = 104, 38
    c = Cv(w, h); ys, xs = grid(w, h); Y = lambda x: 4 + 3.4 * np.sin(np.pi * x / 104.)
    [c.px(x, int(round(Y(x))), CML[1]) for x in range(1, 103)]; c.r(0 + 1, 2, 2, 5, IRN[3]); c.r(101, 2, 102, 5, IRN[3])
    for x, n, a in ((7, 21, 20), (31, 19, 24), (54, 18, 21), (76, 21, 26)):
        y = int(Y(x + n / 2.)); c.r(x, y, x + n, y + a, OUT); c.r(x + 1, y + 1, x + n - 1, y + a - 1, WHT[3]); c.r(x + n - 1, y + 2, x + n - 1, y + a - 1, WHT[1]); c.r(x + 1, y + a - 1, x + n - 1, y + a - 1, WHT[1])
        for u in (x + 3, x + n - 4):
            c.r(u, y - 2, u + 1, y + 3, OAK[4]); c.px(u, y - 2, OAK[5])
    [(c.r(x, 15, x + 3, 19, q[2]), c.px(x + 1, 13, '#e8b898'), c.px(x + 2, 13, '#e8b898'), c.px(x, 20, OUT), c.px(x + 3, 20, OUT)) for x, q in ((9, RED), (14, BLU), (19, GRN), (23, MUS))]; c.r(9, 21, 26, 21, OAK[2])                                                             # the train
    P(c, [(35, 18), (40, 13), (46, 18)], RED[2]); c.r(36, 19, 45, 27, BLU[2]); [c.r(x, y, x + 1, y + 1, MUS[3]) for x in (37, 40, 43) for y in (20, 23, 26)]
    c.on(ell(w, h, 64, 20, 5, 3.4), IRN[4]); c.r(59, 13, 60, 19, IRN[4]); c.r(57, 13, 58, 13, MUS[2]); c.px(60, 13, OUT); c.r(63, 23, 63, 25, MUS[2]); c.r(66, 23, 66, 25, MUS[2])                                                                                      # a very good goose
    c.r(85, 12, 88, 15, '#eebc9c'); c.r(84, 11, 89, 11, RED[2]); c.r(85, 16, 88, 24, BLU[2]); c.r(85, 25, 85, 29, WAL[2]); c.r(88, 25, 88, 29, WAL[2]); c.r(78, 17, 95, 17, RED[2]); c.r(78, 18, 78, 27, RED[2]); c.r(95, 18, 95, 27, RED[2]); c.px(86, 13, OUT); c.px(88, 13, OUT); return c


def boys():
    """an old photograph: her father, and the one who was ten, in his cap, shoulder to shoulder. Canvas 26 x 22: 20 high"""
    w, h = 26, 22
    c = Cv(w, h); bx(c, 1, 1, 24, 20, WAL, 3); c.r(3, 3, 22, 18, OUT); c.r(4, 4, 21, 17, '#dccca8'); c.r(4, 4, 12, 9, '#e8dcbc'); c.r(4, 14, 21, 17, '#b8a47c')
    stamp(c, 4, 5, BOYS, {'h': '#4e3a28', 'H': '#7a5e42', 'f': '#f6e6c4', 's': '#cdb088', 'e': '#6e5640', 'm': '#b08e68', 'c': '#5e4a34', 'C': '#86684a', 'j': '#5c4c38', 'J': '#7c684c', 'w': '#fbf2da', 'k': '#8a7654', 'K': '#a8926c'}); return c


def clock():
    """the old school clock, right to the minute: four, and nobody's stopped. Canvas 24 x 36"""
    w, h = 24, 36
    c = Cv(w, h); ys, xs = grid(w, h); bx(c, 7, 18, 16, 33, WAL, 3); c.r(9, 21, 14, 30, OUT); c.r(10, 22, 13, 29, '#caa868'); disc(c, 11.5, 27, 1.6, 1.6, BRS[3]); c.r(11, 20, 11, 25, BRS[2]); disc(c, 11.5, 11.5, 10, 10, WAL[3]); c.on(ell(w, h, 9, 8, 7, 7) & ~ell(w, h, 11.5, 11.5, 8.4, 8.4) & ell(w, h, 11.5, 11.5, 10, 10), WAL[5]); disc(c, 11.5, 11.5, 7.4, 7.4, CRM[4])
    [c.px(int(round(11.5 + 6.2 * np.sin(a))), int(round(11.5 - 6.2 * np.cos(a))), WAL[1] if i % 3 == 0 else CRM[0]) for i, a in enumerate(np.linspace(0, 2 * np.pi, 13))]; c.r(11, 6, 11, 11, OUT); stamp(c, 11, 11, ('OO..', '.OOO', '..OO'), {'O': OUT}); return c


def leaf(slate=False):
    """a month of days with nineteen in it ringed, its corner lifting. After the seventh chapter the first teacher's own slate hangs there instead. Canvas 28 x 32, foot (14, 78): hangs on the wall"""
    w, h = 28, 32
    c = Cv(w, h); ys, xs = grid(w, h)
    if slate:
        for s in (-1, 1):                                                                                             # a cord from its two corners to the nail
            for d in range(9):
                X = int(round(13.5 + s * (.5 + d))); c.r(X, 3 + d * 6 // 8, X, 4 + d * 6 // 8, CML[1]); c.px(X, 3 + d * 6 // 8, CML[3])
        c.r(12, 1, 15, 4, OUT); c.r(13, 2, 14, 3, IRN[4]); bx(c, 2, 9, 25, 30, OAK, 3); c.r(5, 12, 22, 27, OUT); c.r(6, 13, 21, 26, SLT[2]); c.r(6, 13, 21, 13, SLT[1]); [c.r(x, y, x + n, y, SLT[4]) for x, y, n in ((8, 15, 4), (14, 15, 5), (8, 18, 7), (17, 18, 2), (8, 21, 3), (13, 21, 6))]; c.r(8, 24, 15, 24, WHT[3]); return c
    c.r(4, 6, 23, 28, OUT); c.r(5, 7, 22, 11, RED[2]); c.r(5, 7, 22, 7, RED[3]); c.r(5, 12, 22, 27, WHT[3]); [(c.r(x, 4, x + 1, 8, OUT), c.px(x, 5, IRN[5]), c.px(x, 6, IRN[4])) for x in (8, 18)]; [c.r(7 + i * 3, 14 + r * 3, 8 + i * 3, 14 + r * 3, M(WHT[2], WHT[1], .7)) for r in range(4) for i in range(5)]
    [c.px(x, y, RED[2]) for x, y in ((12, 19), (13, 18), (14, 18), (15, 19), (16, 20), (15, 21), (14, 22), (13, 22), (12, 21), (11, 20))]; c.r(13, 20, 14, 20, OAK[2])
    c.on(poly(w, h, [(16, 28), (23, 21), (23, 28)]), OUT); c.on(poly(w, h, [(18, 27), (22, 23), (22, 27)]), WHT[0]); k = poly(w, h, [(15, 28), (16, 22), (23, 20)]); c.on(k, OUT); c.on(k & ~edge(k), WHT[1]); return c


BOYS = ('..................', '....hhh...........', '...hHHhh.....cc...', '...hffsh....cCCc..', '...ffffs....CffC..', '...fefes....ffss..', '...fffss....fefe..', '....fmfs....ffss..', '....fss......fs...', '.jjJwwjjj...kwwk..', 'jJJJwjjjjj.kKwkkk.', 'jJJjjjjjjjkKKkkkkk', 'jJjjjjjjjjkKkkkkkk')


# ---------------------------------------------------------------- the room
def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c); ys, xs = grid(c.w, c.h); a, b = 12, c.w - 13; rng = np.random.default_rng(51)
    for j in range(0, 17):                                                                                            # oak blocks, five to a square, one square lying, the next standing
        for i in range(0, 27):
            x, y = 12 + i * 16, 100 + j * 16; up = (i + j) % 2
            for s in range(4):
                q = M(FLR[2], (FLR[1], FLR[3], FLR[3], FLR[2])[int(rng.integers(0, 4))], .1 + .3 * rng.random()); k = (rect(c.w, c.h, x + s * 4, y, x + s * 4 + 3, y + 15) if up else rect(c.w, c.h, x, y + s * 4, x + 15, y + s * 4 + 3)) & fl; c.on(k, q)
                c.on(k & ((xs == x + s * 4 + 3) if up else (ys == y + s * 4 + 3)), M(q, FLR[1], .55)); c.on(k & ((xs == x + s * 4) if up else (ys == y + s * 4)), M(q, FLR[4], .22))
            c.on(rect(c.w, c.h, x, y + 15, x + 15, y + 15) & fl, M(FLR[1], FLR[2], .3)); c.on(rect(c.w, c.h, x + 15, y, x + 15, y + 15) & fl, M(FLR[1], FLR[2], .3))
    K.wear(c, fl, [[(6.5, 8), (6.5, 5), (6.2, 2.4), (2, 2.2)], [(6.2, 2.4), (9.6, 2.2)]], '#f2dcae', .24, 12); not night and K.sun(c, fl, WIN, .26, .1)
    c.r(a, 8, b, 99, PAGE[2]); c.r(a, 8, b, 11, SCH[0]); c.r(a, 12, b, 15, SCH[2]); c.r(a, 12, b, 12, SCH[4]); c.r(a, 15, b, 15, SCH[1])                                                          # the paper: a page, ruled, a red margin down it
    [c.r(a, y, b, y, '#c4d2d6') for y in range(21, 62, 5)]; [c.r(x, 16, x, 61, '#e2a498') for x in (a + 72, a + 74)]; c.on(rect(c.w, c.h, a, 16, b, 18), PAGE[1])
    for x in range(a, b + 1, 26):                                                                                     # panels under the rail, school green
        c.r(x, 67, min(b, x + 25), 93, SCH[2]); c.r(x + 3, 70, min(b, x + 22), 90, SCH[1]); c.r(x + 4, 71, min(b, x + 22), 90, SCH[2]); c.r(x + 4, 90, min(b, x + 22), 90, SCH[3]); c.r(min(b, x + 22), 71, min(b, x + 22), 90, SCH[3]); c.r(x, 67, x, 93, SCH[1])
    c.r(a, 62, b, 67, OUT); c.r(a, 63, b, 66, SCH[3]); c.r(a, 63, b, 63, SCH[4]); c.r(a, 66, b, 66, SCH[1]); c.r(a, 92, b, 99, OUT); c.r(a, 93, b, 98, SCH[1]); c.r(a, 93, b, 93, SCH[3]); c.r(a, 100, b, 101, FLR[0], fl)
    # the window: the school across the way, its bell, and who's on the step
    x0 = K.px_(WIN[0]) - 29; x1 = x0 + 58; S_ = ('#131a2b', '#1c2842', '#2c3c62') if night else ('#9ccada', '#c6e2e4', '#f6faf2'); T = (lambda d, n: n) if night else (lambda d, n: d)
    c.r(x0, 14, x1, 60, OUT); c.r(x0 + 1, 15, x1 - 1, 59, CRM[3]); c.r(x0 + 1, 15, x1 - 1, 15, CRM[4]); c.r(x0 + 1, 15, x0 + 1, 59, CRM[4]); g = rect(c.w, c.h, x0 + 5, 19, x1 - 5, 53); c.r(x0 + 4, 18, x1 - 4, 54, OUT); c.on(g, S_[1]); c.on(g & (ys < 27), S_[0]); night or c.on(g & (np.hypot((xs - x0 - 16) / 9., (ys - 26) / 2.6) < 1), S_[2]); c.on(g & (ys > 47), T('#86ac74', '#18242e')); c.on(g & (np.hypot((xs - x0 - 10) / 8., (ys - 42) / 8.) < 1), T('#c88a3c', '#2a2430')); c.on(g & (np.hypot((xs - x0 - 8) / 5., (ys - 40) / 4.) < 1), T('#e6b45c', '#363040'))
    X = x0 + 35; c.on(g & rect(c.w, c.h, X - 12, 39, X + 14, 50), T('#e6bc58', '#3a3a48')); c.on(g & rect(c.w, c.h, X + 11, 39, X + 14, 50), T('#c89a40', '#2c2c3a')); c.on(g & poly(c.w, c.h, [(X - 15, 40), (X + 1, 29), (X + 17, 40)]), T('#4a7c5c', '#1c3034')); c.on(g & rect(c.w, c.h, X - 2, 24, X + 4, 31), T('#f2e8cc', '#454a5c')); c.on(g & rect(c.w, c.h, X, 26, X + 2, 29), T('#c89a30', '#6a5430')); c.on(g & poly(c.w, c.h, [(X - 4, 25), (X + 1, 20), (X + 6, 25)]), T('#3c6a4e', '#16262a')); [c.on(g & rect(c.w, c.h, X + d, 43, X + d + 3, 46), T('#5c7c94', '#ffcf6c')) for d in (-9, 8)]; c.on(g & rect(c.w, c.h, X - 1, 43, X + 3, 50), T('#8a3e30', '#241c26'))
    [c.on(g & rect(c.w, c.h, x, 48, x, 53), T('#f6f2e6', '#4a5068')) for x in range(x0 + 6, x1 - 4, 4)]; c.on(g & (ys == 50), T('#f6f2e6', '#4a5068'))
    night or c.on(g & (np.abs(xs - x0 - 12 - (56 - ys) * .5) < 1.2), '#ecf6f4'); c.r(x0 + 28, 18, x0 + 30, 54, OUT); c.r(x0 + 29, 18, x0 + 29, 54, CRM[4]); c.r(x0 + 4, 35, x1 - 4, 37, OUT); c.r(x0 + 5, 36, x1 - 5, 36, CRM[4])
    for x in range(x0 - 1, x1 + 2):                                                                                   # a short curtain, red checks
        e = 24 + int(round(1.2 * np.sin((x - x0) * .8))); [c.px(x, y, OUT if y == e else (RED[2] if (x // 3 + y // 3) % 2 and True else WHT[3]) if (x // 3) % 2 or (y // 3) % 2 else RED[3]) for y in range(13, e + 1)]
    c.r(x0 - 4, 11, x1 + 4, 13, OUT); c.r(x0 - 3, 12, x1 + 3, 12, BRS[3]); c.r(x0 - 3, 58, x1 + 3, 62, OUT); c.r(x0 - 2, 59, x1 + 2, 61, CRM[3]); c.r(x0 - 2, 59, x1 + 2, 59, CRM[4])
    hang(c, line_(), 143, 18, .76); hang(c, clock(), 340, 17, .76); hang(c, boys(), 372, 22, .76)
    K.frame(c, DOOR, [OUT, SCH[0], SCH[1], SCH[3]])
    return c


SHELL = {}
FEET = {'range': (30, 126), 'range_n': (30, 126), 'holes': (43, 80), 'board': (30, 64), 'window': (33, 86), 'window_n': (33, 86), 'window_board': (33, 86), 'window_slate': (33, 86), 'low': (33, 62), 'low_n': (33, 62), 'desk': (33, 58), 'desk_n': (33, 58), 'chair': (19, 38), 'globe': (18, 38), 'frame': (29, 44), 'tea': (24, 42), 'wicker': (22, 38),
        'paint': (40, 50), 'paint_cards': (40, 50), 'tree': (20, 64), 'tree_rope': (20, 64), 'bed': (29, 100), 'settle': (41, 48), 'settle_his': (41, 48), 'puppets': (21, 38), 'hop': (23, 95), 'leaf': (14, 78), 'leaf_slate': (14, 78), 'abc': (59, 48), 'pupil': (40, 40)}
MAKE = {'range': range_, 'range_n': lambda: range_(True), 'holes': holes, 'board': board, 'window': pane, 'window_n': lambda: pane(False, True), 'window_board': lambda: pane(True), 'window_slate': lambda: pane('slate'), 'low': low, 'low_n': lambda: _low(True), 'desk': desk, 'desk_n': lambda: desk(True), 'chair': chair, 'globe': globe, 'frame': frame_, 'tea': tea, 'wicker': wicker,
        'paint': paint, 'paint_cards': lambda: paint(True), 'tree': tree, 'tree_rope': lambda: tree(True), 'bed': bed, 'settle': settle, 'settle_his': lambda: settle(True), 'puppets': puppets, 'hop': hop, 'abc': abc, 'pupil': pupil, 'leaf': leaf, 'leaf_slate': lambda: leaf(True)}
WALLP = {'line': line_, 'boys': boys, 'clock': clock}
FLAT = ('hop', 'abc', 'leaf', 'leaf_slate')
DECO = ('window', 'window_n', 'window_board', 'window_slate')      # (the game draws no night picture of a flat thing)
BOX = {'range': (-.82, -.5, .82, 0), 'holes': (-1.2, -.45, 1.2, 0), 'board': (-.7, -.35, .7, 0), 'low': (-.92, -.42, .92, 0), 'desk': (-.95, -.55, .95, 0), 'chair': (-.36, -.32, .36, 0), 'globe': (-.4, -.35, .4, 0), 'frame': (-.8, -.3, .8, 0), 'tea': (-.62, -.5, .62, 0), 'wicker': (-.62, -.42, .62, 0), 'paint': (-1.15, -.6, 1.15, 0),
       'tree': (-.42, -.35, .42, 0), 'bed': (-.82, -2.05, .82, 0), 'settle': (-1.2, -.5, 1.2, 0), 'puppets': (-.4, -.32, .4, 0), 'pupil': (-1.05, -.5, 1.05, 0)}
PLACE = [('window', 8.6, .0), ('leaf', 3.45, -.45), ('range', 1.05, .85), ('holes', 5.35, .75), ('low', 8.45, .72), ('board', 10.4, 1.0), ('bed', 12.05, 2.95), ('desk', 2.6, 4.35), ('chair', 2.6, 3.25), ('globe', 4.45, 3.95), ('abc', 9.5, 4.6), ('wicker', 8.65, 3.8), ('tea', 10.3, 3.9),
         ('frame', 4.35, 5.95), ('hop', 6.5, 7.75), ('puppets', 4.65, 7.6), ('settle', 11.6, 5.95), ('paint', 1.95, 7.55), ('tree', 8.55, 7.6), ('pupil', 11.35, 7.7)]
KEY, PIC, PRE, HER = 'home_cora', 'room_cora', 'cv_', (6.5, 4.6)
SPOTS = {'Cora': (3.9, 2.2), 'the report cards': (5.35, 1.35), 'the range': (1.05, 1.45), 'the board': (10.3, 1.7), 'the bookcase': (8.6, 1.4), 'the desk': (2.75, 4.9), 'the wicker chair': (8.65, 4.35), 'the bed': (10.8, 2.5), 'the settle': (11.3, 6.3), 'the long table': (2.2, 6.55), 'the counting frame': (5.0, 6.4), 'the coat tree': (7.8, 7.0), 'the pupils’ desk': (11.35, 6.75)}
GLOW = [(1.05, .85, 20, 160, (255, 158, 84), .8), (3.3, 4.35, 48, 165, (255, 208, 136), .84), (9.3, .72, 42, 165, (255, 214, 150), .84), (6.6, 5.2, 0, 290, (214, 184, 150), .28)]
_C = "typeof cp3Ch==='function'&&cp3Ch()"
EXTRA = ("home:{cora:[3.9,2.2]},seat:{cv_wicker:{f:'S',lift:2},cv_chair:{f:'S',lift:2}},\n  when:[['cv_window','cv_window_slate',()=>isNight()&&%s>=4&&cp3Ch()<=7],['cv_window','cv_window_board',()=>isNight()&&%s===8],['cv_paint','cv_paint_cards',()=>%s===11],['cv_tree','cv_tree_rope',()=>%s===7],"
         "\n   ['cv_settle','cv_settle_his',()=>%s>=14],['cv_leaf','cv_leaf_slate',()=>%s>=8]]" % ((_C,) * 6))
