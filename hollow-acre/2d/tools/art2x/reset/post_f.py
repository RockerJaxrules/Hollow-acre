"""post_f.py: the post office from inside. June's: a wall of pigeonholes, a brass grille with one window in it, a canary, her bicycle by the door, and in the corner under the
stairs the one box she never empties, the letters with nowhere to go. Iris lodges up the stairs.

12 paces by 7, drawn with roomkit_f.py. Every shape is typed here.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K

Cv, M, OUT, grid, rect, ell, poly, say, W = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.say, K.W
IRN, BRS, TIN, OAK, WAL, CRM, RED, MUS, SGE = K.IRN, K.BRS, K.TIN, K.OAKS, K.WAL, K.CRM, K.RED, K.MUS, K.SGE
NAV = ['#1a2436', '#293a54', '#3b5372', '#56728f', '#83a0b4']                                 # the post's own blue
PAL = ['#8c9076', '#a9ae8e', '#c3c7a4', '#d6d8b8', '#e8e8d0']                                 # her walls
HON = ['#5e422a', '#8a6340', '#ad8054', '#c09466', '#d3aa7c']                                 # the boards
WP, DP, DOOR, WIN = 12, 7, 4, (2.05,)
STEP, SZ = 8.3, 1.2                                                                         # where the stairs' wall stands forward, and how far
WALLS = [(STEP - .16, 0, 12, SZ)]


def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    K.planks(c, fl, HON, seed=23, hs=(9, 10, 9, 11, 9))
    K.wear(c, fl, [[(4, 7), (4.2, 5.4), (7.4, 4.4)], [(4, 5.4), (3.2, 3), (2.2, 1.9)], [(3.2, 3), (5, 2.2), (9.4, 2.2)]], '#ead0a4', .3, 11)
    if not night:
        K.sun(c, fl, WIN, .34)
    K.wall(c, 0, STEP, PAL, NAV)
    K.window(c, 2.05, NAV, night)
    # the valley on the wall: the river, the roads, a pin for every house that still has a letter box, thread between
    x, y = K.px_(3.5), 20
    c.box(x - 24, y, x + 23, y + 38, CRM[2], WAL[1])
    c.r(x - 23, y + 1, x + 22, y + 1, CRM[4])
    for i in range(37):
        a = int(5 * np.sin(i / 6.))
        c.r(x - 4 + a, y + 1 + i, x - 1 + a, y + 1 + i, '#7ea0a8')
    for (a, b, n) in ((-22, 24, 17), (3, 12, 18)):
        c.r(x + a, y + b, x + a + n, y + b, MUS[0])
    c.r(x + 8, y + 12, x + 8, y + 34, MUS[0])
    for (a, b) in ((-18, 8), (-14, 30), (-10, 17), (6, 7), (12, 18), (17, 27), (10, 31), (18, 9)):
        c.r(x + a, y + b, x + a + 1, y + b + 1, RED[2])
        c.px(x + a, y + b + 2, OUT)
    K.crack(c, c.m, [(x - 17, y + 9), (x - 9, y + 18), (x + 7, y + 8), (x + 13, y + 19), (x + 18, y + 28)], RED[1])
    c.r(x - 16, y + 34, x - 6, y + 34, IRN[2])
    K.lamp(c, K.px_(4.47), 46, night)
    # a rail with her blue cap and coat, and the clock the whole street sets its own by
    x = K.px_(7.95) - 2
    c.on(ell(c.w, c.h, x, 30, 10, 10), OUT)
    c.on(ell(c.w, c.h, x, 30, 9, 9), BRS[2])
    c.on(ell(c.w, c.h, x, 30, 7, 7), CRM[4])
    for (a, b) in ((0, -6), (0, 6), (-6, 0), (6, 0)):
        c.px(x + a, 30 + b, OUT)
    c.r(x, 26, x, 30, OUT)
    c.r(x, 30, x + 4, 30, OUT)
    # ---- the wall under the stairs, and the stairs going up behind it
    K.wall(c, STEP, WP, PAL, NAV, z=SZ)
    K.side(c, STEP, None, SZ)
    t = int(SZ * 32)
    a, b = K.px_(8.72), K.px_(10.12)
    c.r(a - 4, 14 + t, b + 4, 99 + t, OUT)
    c.r(a - 3, 15 + t, b + 3, 99 + t, OAK[3])
    c.r(a - 3, 15 + t, b + 3, 16 + t, OAK[5])
    c.r(a - 3, 15 + t, a - 2, 99 + t, OAK[4])
    c.r(a, 19 + t, b, 99 + t, OUT)
    for i in range(9):                                                                                 # nine steps, each darker
        y = 91 + t - i * 9
        f = max(0, 1 - i * .13)
        c.r(a + 1, y, b - 1, y + 7, M('#120c12', OAK[2], f))
        c.r(a + 1, y, b - 1, y + 2, M('#120c12', OAK[4], f))
        c.r(a + 15, y, b - 13, y + 2, M('#120c12', RED[1], f))                                             # a strip of carpet
        c.r(a + 15, y + 3, b - 13, y + 7, M('#120c12', RED[0], f))
    c.r(b + 8, 30 + t, b + 24, 43 + t, OUT)                                                              # the lodger's own card, and her bell
    c.r(b + 9, 31 + t, b + 23, 42 + t, CRM[3])
    say(c, b + 16, 34 + t, 'IRIS', IRN[1])
    c.on(ell(c.w, c.h, b + 16, 50 + t, 3, 3), OUT)
    c.on(ell(c.w, c.h, b + 16, 50 + t, 2, 2), BRS[3])
    K.lamp(c, b + 40, 46 + t, night)
    K.frame(c, DOOR, [OUT, '#6a665e', '#8a857a', '#aaa596'])
    return c


# ---------------------------------------------------------------- behind the counter
def pigeon():
    """the sorting case: sixty holes, four still empty every night, and a drawer for the odd ones. Canvas 100 x 100, foot (50, 94)"""
    c = Cv(100, 100)
    F = 94
    K.ST.case(c, 5, 6, 94, 60, OAK)
    c.r(4, 6, 95, 6, OAK[5])
    k = 0
    for j in range(5):
        for i in range(10):
            x, y = 9 + i * 8 + (1 if i > 4 else 0), 13 + j * 9
            c.r(x, y, x + 6, y + 7, '#2a1a16')
            c.r(x, y + 7, x + 6, y + 7, OAK[4])
            c.r(x + 7, y, x + 7, y + 7, OAK[2])
            k += 1
            if k in (7, 23, 24, 41):
                continue
            n = 2 + (k * 5) % 4
            for q in range(n):
                c.r(x + 1, y + 6 - q, x + 4 + (k + q) % 3, y + 6 - q, (CRM[4], CRM[2], '#d8b98a', '#a9bcc8')[(k + q * 3) % 4])
            if k % 9 == 0:
                c.r(x + 2, y + 3, x + 3, y + 4, RED[1])
    K.block(c, 3, 58, 68, 96, F, OAK)
    for i in range(4):                                                                                  # drawers with brass cups
        a = 7 + i * 22
        K.panel(c, a, 73, a + 19, 82, OAK)
        K.panel(c, a, 85, a + 19, 92, OAK)
        for y in (77, 88):
            c.r(a + 7, y, a + 12, y + 1, BRS[2])
            c.r(a + 7, y, a + 12, y, BRS[3])
    # what she's in the middle of: two tied bundles, a stamp and its pad
    for (x, K_) in ((12, CRM), (27, ['#7c5c34', '#a98450', '#c9a468', '#deC088'.lower(), '#ecd4a4'])):
        c.box(x, 54, x + 12, 62, K_[2])
        c.r(x + 1, 55, x + 11, 55, K_[4])
        c.r(x + 1, 58, x + 11, 58, K_[1])
        c.r(x + 6, 54, x + 6, 62, RED[1])
    c.box(76, 58, 87, 62, NAV[1])
    c.box(79, 51, 83, 58, WAL[3])
    c.r(80, 52, 80, 57, WAL[5])
    return c


def counter():
    """the long counter: blue panels, an oak top, her scales, stamps, three trays, a lamp with a green shade; the grille on its front edge is its own picture, so that her hands are behind it.
    Canvas 192 x 96, foot (96, 90)"""
    c = Cv(192, 96)
    F = 90
    K.block(c, 3, 44, 58, 188, F, [NAV[0], NAV[1], NAV[2], OAK[3], OAK[4], OAK[5]], 1)
    c.r(3, 59, 188, F - 1, NAV[1])
    c.r(3, 59, 188, 61, NAV[0])
    c.r(4, 62, 187, 62, NAV[2])
    for i in range(7):
        K.panel(c, 8 + i * 26, 66, 8 + i * 26 + 21, F - 6, NAV)
    c.r(3, F - 3, 188, F - 1, NAV[0])
    c.r(3, F, 188, F, OUT)
    for x in (3, 188):
        c.r(x, 58, x, F, OUT)
    # scales
    c.box(12, 40, 34, 46, IRN[2])
    c.r(13, 41, 33, 41, IRN[4])
    c.r(22, 26, 24, 40, OUT)
    c.r(23, 27, 23, 40, BRS[2])
    c.box(9, 26, 37, 28, BRS[2])
    c.r(5, 30, 17, 33, OUT)
    c.r(6, 30, 16, 32, BRS[3])
    c.r(29, 32, 41, 35, OUT)
    c.r(30, 32, 40, 34, BRS[3])
    c.box(7, 23, 14, 30, '#c9a468')
    c.r(8, 24, 13, 24, '#ecd4a4')
    c.r(10, 24, 11, 29, RED[1])
    c.box(32, 28, 37, 32, IRN[3])
    # the bell, before the scales
    c.on(ell(192, 96, 24, 53, 5, 4), OUT); c.on(ell(192, 96, 24, 52, 4, 3), BRS[3]); c.px(24, 48, OUT)
    # a sheet of stamps; her three trays, each with its round's letters (work_f.py: june sorts into them)
    for j in range(2):
        for i in range(4):
            c.r(51 + i * 5, 46 + j * 5, 54 + i * 5, 49 + j * 5, (RED[2], NAV[3], SGE[2], MUS[2])[(i + j) % 4])
    for i in range(3): tray(c, 75 + i * 7, 45, i)
    # the lamp with the green shade
    c.box(163, 46, 177, 50, BRS[2])
    c.r(164, 47, 176, 47, BRS[3])
    c.r(169, 32, 171, 46, OUT)
    c.r(170, 32, 170, 45, BRS[3])
    c.on(poly(192, 96, [(163, 22), (177, 22), (184, 33), (156, 33)]), OUT)
    c.on(poly(192, 96, [(164, 23), (176, 23), (182, 32), (158, 32)]), '#2f6a4a')
    c.on(poly(192, 96, [(164, 23), (168, 23), (163, 31), (158, 31)]), '#5c9a70')
    c.r(158, 32, 182, 32, '#e8d890')
    return c


def tray(c, x, y, i, front=False):
    """one of the three sorting trays, 8 wide, 9 high, side by side: letters on edge in it, a brass plate on its front"""
    if not front:
        c.r(x, y, x + 7, y + 8, OUT); c.r(x + 1, y + 1, x + 6, y + 4, '#2a1a16')
        for q in range(2 + i % 2): c.r(x + 1 + q, y + 3 - q, x + 5 + q // 2, y + 3 - q, (CRM[4], '#d8b98a', CRM[2])[(q + i) % 3])
    c.r(x, y + 4, x + 7, y + 8, OUT); c.r(x + 1, y + 5, x + 6, y + 7, OAK[2]); c.r(x + 1, y + 5, x + 6, y + 5, OAK[4]); c.r(x + 3, y + 6, x + 4, y + 6, BRS[3])


def grille():
    """the brass grille on the counter's front edge: one window in it, wide enough to see her sort, a sill worn bright. Canvas 192 x 96, foot (96, 90): laid on the counter"""
    c = Cv(192, 96); a, b = 38, 154
    c.box(a, 8, b, 12, BRS[2]); c.r(a + 1, 9, b - 1, 9, BRS[3])
    for x in list(range(a + 6, 72, 6)) + list(range(126, b - 2, 6)): c.r(x, 12, x + 1, 56, OUT); c.r(x, 12, x, 56, BRS[2])
    for y in (26, 41): c.r(a, y, 72, y, BRS[1]); c.r(121, y, b, y, BRS[1])
    for x in (a - 1, b - 2): c.box(x, 5, x + 4, 57, BRS[2]); c.r(x + 1, 6, x + 1, 56, BRS[3])                 # its two posts
    c.box(70, 12, 73, 56, BRS[2]); c.box(120, 12, 123, 56, BRS[2]); c.r(74, 12, 119, 13, BRS[2]); c.px(74, 14, BRS[2]); c.px(119, 14, BRS[2])
    c.box(72, 54, 121, 58, BRS[3]); c.r(73, 55, 120, 55, '#fbe9a8')
    c.box(85, 0, 109, 9, NAV[2]); c.r(86, 1, 108, 1, NAV[3]); say(c, 97, 3, 'IN', CRM[4]); return c        # over it, one word


def dead():
    """the box she never empties, on a small table: letters tied in black, sorted by hand of writing. Canvas 50 x 66, foot (25, 61)"""
    c = Cv(50, 66)
    F = 61
    for x in (6, 39):
        c.box(x, 40, x + 4, F, WAL[2])
        c.r(x + 1, 41, x + 1, F - 1, WAL[4])
    c.box(3, 34, 46, 41, WAL[3])
    c.r(4, 35, 45, 35, WAL[5])
    c.r(4, 40, 45, 40, WAL[1])
    c.r(11, 50, 38, 52, OUT)
    c.r(11, 51, 38, 51, WAL[3])
    c.box(8, 18, 41, 36, OAK[2])
    c.r(9, 19, 9, 35, OAK[4])
    c.r(9, 35, 40, 35, OAK[1])
    c.r(9, 26, 40, 26, OAK[1])
    for i, (x, h) in enumerate(((10, 8), (15, 11), (20, 7), (25, 12), (30, 9), (35, 10))):                     # they stand up out of it
        c.box(x, 18 - h, x + 5, 20, (CRM[3], CRM[1], '#d8b98a', CRM[4], '#a9bcc8', CRM[2])[i])
        c.r(x + 1, 21 - h, x + 4, 21 - h, IRN[3])
        c.r(x + 1, 24 - h, x + 3, 24 - h, IRN[3])
    c.r(9, 17, 40, 18, '#1c1620')
    c.box(17, 26, 32, 33, CRM[3])
    c.r(20, 29, 29, 29, IRN[1])
    c.r(20, 31, 26, 31, IRN[1])
    return c


# ---------------------------------------------------------------- this side of it
def desk():
    """where you write: a sloped top, ink that's mostly rust, a pen on a chain, a blotter. Canvas 66 x 52, foot (33, 47)"""
    c = Cv(66, 52)
    F = 47
    for x in (5, 56):
        c.box(x, 30, x + 4, F, OAK[2])
        c.r(x + 1, 31, x + 1, F - 1, OAK[4])
    c.r(10, 40, 56, 42, OUT)
    c.r(10, 41, 56, 41, OAK[3])
    c.box(3, 24, 62, 33, OAK[2])
    c.r(4, 25, 61, 25, OAK[1])
    K.panel(c, 21, 27, 44, 31, OAK)
    c.r(31, 29, 34, 29, BRS[3])
    c.box(2, 9, 63, 25, OAK[4])
    c.r(3, 10, 62, 10, OAK[5])
    c.r(3, 24, 62, 24, OAK[3])
    c.box(19, 12, 42, 23, SGE[1], SGE[0])
    c.box(23, 13, 36, 22, CRM[4], CRM[0])
    for y in (15, 17, 19):
        c.r(25, y, 34 - (y % 4), y, NAV[3])
    c.box(8, 5, 14, 13, '#3a2a34')
    c.r(9, 6, 9, 12, '#7a6070')
    c.r(9, 4, 13, 5, BRS[2])
    c.r(12, 0, 12, 5, CRM[3])
    c.r(13, 0, 13, 3, CRM[1])
    c.r(46, 20, 57, 20, IRN[2])
    for i in range(5):
        c.px(47 + i * 2, 22 + (i % 2), IRN[4])
    c.box(50, 7, 58, 15, CRM[3])
    c.r(51, 8, 57, 8, CRM[4])
    c.r(52, 11, 56, 11, RED[1])
    return c


def stove(lit=False):
    """a small round stove and its pipe. Canvas 40 x 130, foot (20, 124)"""
    c = Cv(40, 130)
    F = 124
    c.box(16, 3, 23, 88, IRN[2])
    c.r(17, 4, 18, 87, IRN[4])
    c.r(22, 4, 22, 87, IRN[1])
    for y in (30, 62):
        c.box(15, y, 24, y + 3, IRN[3])
    for x in (8, 28):
        c.r(x, F - 6, x + 3, F, OUT)
        c.r(x + 1, F - 6, x + 1, F - 1, IRN[3])
    c.on(poly(40, 130, [(9, 92), (30, 92), (34, 102), (32, 119), (7, 119), (5, 102)]), OUT)
    c.on(poly(40, 130, [(10, 93), (29, 93), (33, 102), (31, 118), (8, 118), (6, 102)]), IRN[2])
    c.on(poly(40, 130, [(10, 93), (14, 93), (11, 102), (12, 118), (8, 118), (6, 102)]), IRN[4])
    c.box(4, 88, 35, 93, IRN[3])
    c.r(5, 89, 34, 89, IRN[4])
    c.box(14, 101, 26, 112, IRN[1])
    for x in range(16, 26, 3):
        c.r(x, 103, x + 1, 110, K.FLM[2] if lit else IRN[0])
        if lit:
            c.r(x, 106, x + 1, 109, K.FLM[1])
    c.grid(20, 77, """\
....kkk...
...k...k..
..kkkkkkk.
.khbbbbbak
kkhbbbbbak
.khbbbbak.
..kkkkkk..""", {'k': OUT, 'h': '#c8d8e0', 'b': NAV[3], 'a': NAV[2]})
    return c


def cage(cover=False):
    """a canary on a stand; after dark there's a cloth over it. Canvas 40 x 96, foot (20, 90)"""
    c = Cv(40, 96)
    F = 90
    c.on(ell(40, 96, 20, F - 2, 11, 4), OUT)
    c.on(ell(40, 96, 20, F - 3, 10, 3), WAL[3])
    c.r(18, 44, 21, F - 4, OUT)
    c.r(19, 44, 20, F - 4, BRS[2])
    c.r(19, 44, 19, F - 4, BRS[3])
    c.on(ell(40, 96, 19.5, 20, 14, 14) | rect(40, 96, 6, 20, 33, 41), OUT)
    if cover:
        c.on(ell(40, 96, 19.5, 20, 13, 13) | rect(40, 96, 7, 20, 32, 42), NAV[2])
        for x in (9, 14, 20, 26, 31):
            c.r(x, 14 + abs(x - 20) // 2, x, 42, NAV[1])
            c.r(x + 1, 16 + abs(x - 20) // 2, x + 1, 41, NAV[3])
        c.r(7, 42, 32, 42, MUS[1])
    else:
        c.on(ell(40, 96, 19.5, 20, 13, 13) | rect(40, 96, 7, 20, 32, 38), '#4a4238')
        for x in range(8, 33, 4):
            c.r(x, 20 - int(12 * (1 - ((x - 19.5) / 13.5) ** 2) ** .5), x, 38, BRS[3])
        for y in (20, 30):
            c.r(6, y, 33, y, BRS[2])
        c.box(5, 38, 34, 43, BRS[2])
        c.r(6, 39, 33, 39, BRS[3])
        c.r(11, 31, 28, 31, WAL[4])
        c.grid(15, 21, """\
..yyy....
.yYYky...
oyYYYy...
.yYYYYyy.
..yYYYYyy
...yyy.yy
...k.k...""", {'y': '#d8a020', 'Y': '#ffd84a', 'k': OUT, 'o': '#e8702c'})
    c.r(18, 2, 21, 7, OUT)
    c.r(19, 3, 20, 6, BRS[3])
    return c


def bike():
    """her bicycle, on its stand: blue, a basket in front, a bag over the back wheel. Canvas 80 x 62, foot (40, 56)"""
    c = Cv(80, 62)
    F = 56
    ys, xs = grid(80, 62)
    for cx in (16, 61):
        r = np.hypot(xs - cx, ys - (F - 13))
        c.on((r < 14) & (r > 10.4), OUT)
        c.on((r < 12.8) & (r > 11.4), IRN[3])
        for (a, b) in ((0, 1), (1, 0), (.7, .7), (.7, -.7)):
            for t in range(-10, 11):
                c.px(int(round(cx + a * t)), int(round(F - 13 + b * t)), IRN[4])
        c.on(r < 2.2, OUT)
    def tube(x0, y0, x1, y1, a, b):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for q in (((0, 0, 4), OUT), ((1, 0, 2), a)):
            (dx, _, wd), col = q
            for t in range(n + 1):
                x, y = x0 + (x1 - x0) * t / n, y0 + (y1 - y0) * t / n
                if abs(x1 - x0) > abs(y1 - y0):
                    c.r(int(round(x)), int(round(y)) - wd // 2, int(round(x)), int(round(y)) - wd // 2 + wd - 1, col)
                else:
                    c.r(int(round(x)) - wd // 2, int(round(y)), int(round(x)) - wd // 2 + wd - 1, int(round(y)), col)
    for (p, q) in (((16, 43), (30, 24)), ((16, 43), (36, 43)), ((36, 43), (28, 18)), ((30, 26), (54, 22)), ((36, 43), (54, 24)), ((61, 43), (53, 14))):
        tube(*p, *q, NAV[3], NAV[4])
    c.on(ell(80, 62, 36, 43, 4, 4), OUT)
    c.on(ell(80, 62, 36, 43, 2.6, 2.6), BRS[2])
    c.r(38, 47, 44, 49, OUT)
    c.box(21, 13, 34, 18, WAL[2])                                                                       # the saddle
    c.r(22, 14, 33, 14, WAL[4])
    c.box(45, 10, 56, 13, IRN[4])                                                                        # the bars
    c.box(43, 9, 47, 14, WAL[2])
    c.box(56, 16, 76, 30, OAK[4])                                                                        # the basket, with the afternoon's letters
    for y in range(18, 30, 3):
        c.r(57, y, 75, y, OAK[2])
    for x in range(58, 76, 4):
        c.r(x, 17, x, 29, OAK[3])
    for (x, h) in ((58, 6), (64, 8), (70, 5)):
        c.box(x, 16 - h, x + 5, 17, CRM[3 + (x % 2)])
        c.px(x + 4, 18 - h, RED[1])
    c.box(4, 21, 24, 38, '#8a6a42')                                                                       # the bag
    c.r(5, 22, 23, 22, '#c09a66')
    c.r(5, 27, 23, 27, '#5e4428')
    c.box(12, 26, 16, 30, BRS[3])
    c.r(33, 46, 31, 56, OUT)
    c.r(30, 47, 31, 56, IRN[3])
    return c


def sacks():
    """two mail sacks, one open. Canvas 62 x 52, foot (31, 46)"""
    c = Cv(62, 52)
    F = 46
    S = ['#6e6250', '#948670', '#b4a68c', '#cdc0a4', '#e2d8c0']
    for (x, w, h, op) in ((3, 29, 33, 0), (28, 31, 27, 1)):
        P = [(x + 3, F), (x, F - 8), (x + 3, F - h + 8), (x + 8, F - h + 3), (x + w - 9, F - h + 3), (x + w - 4, F - h + 8), (x + w - 1, F - 8), (x + w - 4, F)]
        m = poly(62, 52, P)
        c.on(m, OUT)
        q = np.zeros_like(m)
        q[1:-1, 1:-1] = m[1:-1, 1:-1] & m[:-2, 1:-1] & m[2:, 1:-1] & m[1:-1, :-2] & m[1:-1, 2:]
        ys, xs = grid(62, 52)
        c.on(q, S[2])
        c.on(q & (xs < x + 5), S[4])
        c.on(q & (xs >= x + 5) & (xs < x + 9), S[3])
        c.on(q & (xs > x + w - 8), S[1])
        c.on(q & (ys > F - 3), S[1])
        c.r(x + 8, F - 18, x + w - 9, F - 17, NAV[2])
        c.r(x + 8, F - 13, x + w - 9, F - 12, NAV[2])
        if op:
            for (a, h2) in ((36, 8), (41, 11), (46, 7)):
                c.box(a, F - 24 - h2, a + 6, F - 22, CRM[3])
                c.px(a + 5, F - 22 - h2, RED[1])
            c.r(x + 7, F - 25, x + w - 8, F - 23, OUT)
            c.r(x + 8, F - 24, x + w - 9, F - 24, S[4])
        else:
            c.box(x + 9, F - h - 4, x + w - 10, F - h + 3, S[3])
            c.r(x + 8, F - h + 2, x + w - 9, F - h + 3, RED[1])
    return c


def parcels():
    """what's waiting to be fetched: brown paper, string, one in a hat box. Canvas 70 x 62, foot (35, 56)"""
    c = Cv(70, 62)
    F = 56
    B = ['#6a4c2c', '#8f6b40', '#b48c58', '#cda66e', '#e4c48e']

    def box(x, y, w, h, Q, tie=RED[1], d=6):
        c.box(x, y - h, x + w, y, Q[2])
        c.r(x + 1, y - h + 1, x + 1, y - 1, Q[3])
        c.r(x + w - 1, y - h + 1, x + w - 1, y - 1, Q[1])
        c.box(x, y - h - d, x + w, y - h, Q[4])
        c.r(x + 1, y - h - 1, x + w - 1, y - h - 1, Q[3])
        m = x + w // 2
        c.r(m, y - h - d + 1, m, y - 1, tie)
        c.r(x + 1, y - h // 2, x + w - 1, y - h // 2, tie)
    box(3, F, 35, 21, B)
    box(41, F, 25, 15, [NAV[0], NAV[1], NAV[2], NAV[3], NAV[4]], CRM[3])
    box(8, F - 25, 25, 13, [CRM[0], CRM[1], CRM[2], CRM[3], CRM[4]], RED[1], 5)
    c.on(ell(70, 62, 54, 33, 11, 5), OUT)                                                                  # the hat box
    c.r(43, 24, 65, 33, OUT)
    c.r(44, 24, 64, 33, '#a86a74')
    c.r(44, 24, 47, 33, '#c88c94')
    c.r(61, 24, 64, 33, '#80484e')
    c.on(ell(70, 62, 54, 33, 10, 4) & ~rect(70, 62, 0, 0, 69, 32), '#a86a74')
    c.on(ell(70, 62, 54, 24, 12, 5), OUT)
    c.on(ell(70, 62, 54, 23.5, 11, 4), '#d8a0a6')
    c.r(53, 20, 55, 28, CRM[4])
    c.box(14, 38, 22, 42, CRM[4])
    c.r(16, 40, 20, 40, IRN[2])
    return c


def postbox():
    """the box you drop them in: a blue pillar with a slot and the hours on a card. Canvas 38 x 72, foot (19, 66)"""
    c = Cv(38, 72)
    F = 66
    c.box(5, F - 6, 32, F, NAV[0])
    c.r(6, F - 5, 31, F - 5, NAV[2])
    c.box(6, 18, 31, F - 5, NAV[2])
    c.r(7, 19, 9, F - 6, NAV[3])
    c.r(28, 19, 30, F - 6, NAV[1])
    c.on(ell(38, 72, 18.5, 17, 14, 8), OUT)
    c.on(ell(38, 72, 18.5, 16, 13, 7), NAV[3])
    c.on(ell(38, 72, 15, 13, 7, 3), NAV[4])
    c.r(4, 18, 33, 21, OUT)
    c.r(5, 19, 32, 20, NAV[3])
    c.box(10, 25, 27, 30, BRS[2])
    c.r(12, 27, 25, 28, OUT)
    c.r(14, 24, 22, 27, CRM[4])
    c.box(12, 35, 25, 47, CRM[3])
    for y in (38, 41, 44):
        c.r(14, y, 23 - (y % 3), y, IRN[2])
    c.on(ell(38, 72, 18.5, 54, 2.4, 2.4), OUT)
    c.on(ell(38, 72, 18.5, 54, 1.4, 1.4), BRS[3])
    return c


def runner():
    """a strip of blue drugget from the door to the grille's window, a mustard edge. Canvas 54 x 100, foot (27, 98)"""
    c = Cv(54, 84)
    c.box(2, 2, 51, 81, MUS[1])
    c.r(3, 3, 50, 3, MUS[2])
    c.r(6, 6, 47, 77, NAV[1])
    c.r(8, 8, 45, 75, NAV[2])
    for y in range(9, 75, 3):
        for x in range(9 + (y % 2), 45, 4):
            c.px(x, y, NAV[1])
    for y in range(18, 72, 16):
        c.grid(23, y, "..y..\n.yYy.\nyYrYy\n.yYy.\n..y..", {'y': MUS[1], 'Y': MUS[2], 'r': RED[2]})
    for y in range(24, 62):
        for x in range(17, 39):
            if (x // 5 * 3 + y * 5) % 11 < 2 and abs(x - 27) + abs(y - 42) // 3 < 10:
                c.px(x, y, M(NAV[2], NAV[3], .5))
    for x in range(3, 51, 3):
        c.px(x, 82, CRM[1])
        c.px(x, 1, CRM[1])
    return c


FEET = {'pigeon': (50, 94), 'counter': (96, 90), 'grille': (96, 90), 'dead': (25, 61), 'desk': (33, 47), 'stove': (20, 124), 'stove_n': (20, 124), 'cage': (20, 90), 'cage_n': (20, 90), 'bike': (40, 56),
        'sacks': (31, 46), 'parcels': (35, 56), 'postbox': (19, 66), 'runner': (27, 81)}
MAKE = {'pigeon': pigeon, 'counter': counter, 'grille': grille, 'dead': dead, 'desk': desk, 'stove': stove, 'stove_n': lambda: stove(True), 'cage': cage, 'cage_n': lambda: cage(True), 'bike': bike,
        'sacks': sacks, 'parcels': parcels, 'postbox': postbox, 'runner': runner}
FLAT = ('runner',)
BOX = {'pigeon': (-1.45, -.4, 1.45, 0), 'counter': (-2.92, -.55, 2.92, 0), 'dead': (-.68, -.4, .68, 0), 'desk': (-.95, -.45, .95, 0), 'stove': (-.5, -.5, .5, 0), 'cage': (-.3, -.25, .3, 0),
       'bike': (-1.15, -.25, 1.15, 0), 'sacks': (-.9, -.45, .9, 0), 'parcels': (-1.02, -.5, 1.02, 0), 'postbox': (-.46, -.4, .46, 0)}
PLACE = [('stove', .6, .85), ('desk', 2.12, .95), ('pigeon', 6.1, .62), ('dead', 11.1, 1.85), ('counter', 8.35, 4.0), ('grille', 8.35, 4.01), ('cage', 11.55, 5.15), ('postbox', 2.55, 6.6), ('runner', 4.0, 6.85),
         ('bike', 1.35, 4.6), ('sacks', 7.1, 6.55), ('parcels', 9.9, 6.6)]
KEY, PIC, PRE, HER = 'home_june', 'room_post', 'po_', (4.6, 5.2)
SPOTS = {'where you write': (2.12, 1.75), 'June': (8.38, 3.1), 'the stairs': (9.4, 1.9), 'the box': (11.1, 2.5), 'the window': (8.4, 4.5), 'the parcels': (9.9, 5.4), 'the canary': (11.0, 5.6), 'the sacks': (6.2, 5.6),
         'the post box': (3.4, 6.0), 'the stove': (.75, 1.5)}
WAKE = {'June': (8.38, 3.1), 'you': (8.5, 4.9)}
GLOW = [(.6, .85, 16, 100, (255, 150, 70), .6), (4.45, -1.75, 0, 170, (255, 206, 130), .6), (11.6, -.55, 0, 150, (255, 206, 130), .55), (10.65, 3.9, 56, 130, (240, 230, 150), .55)]
EXTRA = "as:{po_desk:'in_table'},home:{june:[8.38,3.2]},gone:[[2.5,3.73]]"

K.roomy(MAKE, FEET, ('counter', 'desk'))
