"""cabin_f.py: the farmhouse from inside. One old man lived here for thirty years and got up every evening to light a lamp: one bed, one plate, one cup, one chair,
the oil cans nobody threw away, a path worn into the boards between them, and on the wall the place where his coat hung.

1 art px = 1 game px, 32 px a pace. The floor's top left corner is at (12, 100). Light from the upper left, through the windows. Every shape is typed here.
A stage t is the house's own (houseup.js): 0 the first evening, 1 mended, 3 Nell's kitchen, 4 the hearth.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import yard_f as Y
import yard3_f as W
import town_f as T
import rest_f as R

Cv, M, OUT, poly = Y.Cv, Y.M, Y.OUT, Y.poly
nz, grid, rect, ell, shades = T.nz, T.grid, T.rect, T.ell, R.shades
IRN, BRS, TIN = T.IRN, T.BRS, R.TIN
PAP = ['#6e5433', '#8d6e42', '#a78650', '#b8965c', '#c8a96e']                                 # his mustard paper, thirty years of lamp smoke on it
FRS = ['#9a6f2c', '#c4943c', '#dcb04c', '#eac568', '#f6dc94']                                 # the same paper where nothing ever reached it
NEW = ['#a87c3a', '#d2a552', '#ecc874', '#f6d98c', '#fdebb4']                                 # the roll Nell found in the loft
WAI = ['#2e1d1c', '#452c26', '#5c3d30', '#73503c', '#8d674b']                                 # the boards under it
TIM = ['#1f1517', '#33221f', '#48312a', '#5f4334', '#7c5b43']                                 # beams, and the walls seen from above
FLR = ['#3c2822', '#573b2e', '#755340', '#8d684e', '#a5805f', '#c09b73']                       # the floor
PIN = ['#3a2420', '#5c3a2a', '#80543a', '#a2724a', '#c2925f', '#deb780']                       # what he made himself, out of pine
OLT = ['#3b4a4a', '#5a6e6a', '#7b8f86', '#9aaa9c', '#b9c2ae']                                 # his window paint, gone chalky
TEA = ['#143a42', '#1c5a5e', '#2b7a78', '#45968b', '#78bba9']                                 # the same colour out of a new tin
LIN = ['#7d7468', '#a69a86', '#cbbfa4', '#e4dabf', '#f6efd9']                                 # washed
DUL = ['#6a5f54', '#8b7f6c', '#a89b82', '#bdb096', '#cdc2a8']                                 # not washed
KIT = ['#7d7059', '#a89a7a', '#c4b592', '#d8caa8', '#ebdfc2']                                 # the boards Nell put up, limewashed
SKY = ['#5f8796', '#86aeb8', '#b4d3d6', '#dcecea']
OXB, BLU, CRM, MUS, GRN, PLU = ['#5a2830', '#7c3a3c', '#96504a'], ['#35475e', '#4b627c', '#667f97'], ['#a89470', '#cdbb94', '#e2d3b0'], ['#8a6330', '#b48640', '#cfa65c'], ['#3f5140', '#5a6e52', '#76896a'], ['#432f47', '#5d4460', '#775c78']
X0, Y0 = 12, 100

ROOM = {0: (6, 3, (1.4, 4.6)), 1: (6, 3, (1.4, 4.6)), 3: (12, 3, (1.4, 4.6, 7.22, 10.5)), 4: (12, 3, (1.4, 4.6, 7.22, 10.5))}      # paces across, the front door, the windows
BACK, HOOK = 92, 119                                                                       # the back door's middle; his hook
ROWS = (10, 9, 11, 10, 9, 10, 11, 9, 10, 10, 11, 9, 10, 10, 11, 9, 10, 10, 9, 14)              # the boards aren't all one width


def px_(p):
    return X0 + int(round(p * 32))


# ---------------------------------------------------------------- the wall
def paper(c, k, P, ink, x0=X0, y0=14, off=0):
    """striped paper with a sprig in every other stripe. k: where; P: its ramp; ink: (leaf, berry)"""
    ys, xs = grid(c.w, c.h)
    u = (xs - x0 + off) % 16
    c.on(k, P[3])
    c.on(k & (u >= 8), P[2])
    c.on(k & ((u == 8) | (u == 15)), M(P[1], P[2], .55))
    for i in range(-1, c.w // 16 + 2):
        for j in range(6):
            x, y = x0 - off + i * 16 + 3, y0 + 2 + j * 11 + (i % 2) * 5
            c.grid(x - 1, y, ".b..\n.l.l\nl.l.\n.ll.\n..l.", {'l': ink[0], 'b': ink[1]}, k)


def coat(w, h):
    """a man's long coat, hung by its collar: shoulders, two sleeves with a gap of old paper beside each, a skirt that flares"""
    ys, xs = grid(w, h)
    m = np.zeros((h, w), bool)
    for y in range(27, 69):
        if y < 30:
            L = ((-3, 3),)
        elif y < 34:
            q = min(12, 5 + (y - 30) * 3)
            L = ((-q, q),)
        elif y < 41:
            L = ((-12, 12),)
        elif y < 60:
            b = 6 if y < 50 else 7
            L = ((-13, -9 if y < 50 else -10), (-b, b), (9 if y < 50 else 10, 13))
            if y > 57:
                L = ((-12, -10), (-b, b), (10, 12))
        else:
            L = ((-8, 8),) if y < 66 else ((-9, 9),)
        for a, z in L:
            m[y, HOOK + a:HOOK + z + 1] = True
    return m


def window(c, cx, F, night, boarded=False):
    """a sash window: glass from cx-14 to cx+13, y 22 to 55, and a sill whose top is 38 px over the floor (the lamp's foot, keep3.js). F: its paint"""
    c.box(cx - 19, 17, cx + 18, 60, F[2])
    c.r(cx - 18, 18, cx + 17, 18, F[4])
    c.r(cx - 18, 18, cx - 18, 59, F[3])
    c.r(cx + 17, 19, cx + 17, 59, F[1])
    c.r(cx - 15, 21, cx + 14, 56, OUT)
    ys, xs = grid(c.w, c.h)
    for (a, z, b, d) in ((-14, -2, 22, 37), (1, 13, 22, 37), (-14, -2, 40, 55), (1, 13, 40, 55)):
        g = rect(c.w, c.h, cx + a, b, cx + z, d)
        if night:
            c.on(g, '#1b2136')
            c.on(g & (ys < b + 3), '#141828')
            c.on(g & (np.abs((xs - cx) + (ys - 38) - (a + 9)) < 1), '#2b3550')
        else:
            c.on(g, SKY[2] if F is TEA else SKY[1])
            c.on(g & (ys > d - 5), SKY[1] if F is TEA else SKY[0])
            s = (xs - cx - a) + (ys - b)
            c.on(g & (s > 9) & (s < 14), SKY[3] if F is TEA else SKY[2])
    c.r(cx - 1, 22, cx, 55, F[2])
    c.r(cx - 1, 22, cx - 1, 55, F[3])
    c.r(cx - 14, 38, cx + 13, 39, F[2])
    c.r(cx - 14, 38, cx + 13, 38, F[3])
    # the sill
    c.box(cx - 21, 60, cx + 20, 65, F[3])
    c.r(cx - 20, 61, cx + 19, 62, F[4])
    c.r(cx - 20, 64, cx + 19, 64, F[1])
    if F is OLT:                                                                             # bare wood where the paint let go
        for (x, y, n) in ((-18, 30, 4), (17, 41, 6), (-18, 52, 3)):
            c.r(cx + x, y, cx + x, y + n, PIN[2])
        for (x, n) in ((-16, 5), (3, 7), (14, 3)):
            c.r(cx + x, 61, cx + x + n, 61, PIN[3])


def curtain(c, cx, K, trim):
    """a thin pair on a string, pushed to the sides, inside the frame. K: its ramp"""
    c.r(cx - 16, 20, cx + 15, 20, BRS[1])
    for (a, s) in ((-15, 1), (14, -1)):
        for y in range(21, 57):
            n = 8 - (2 if 34 < y < 44 else 1 if 30 < y < 48 else 0) + (1 if y > 53 else 0)
            for i in range(n):
                x = cx + a + s * i
                c.px(x, y, (K[3], K[2], K[4], K[3], K[1], K[3], K[2], K[1], K[0])[i] if s > 0 else (K[1], K[2], K[3], K[1], K[2], K[3], K[1], K[2], K[0])[i])
        if trim:
            c.r(min(cx + a, cx + a + s * 7), 53, max(cx + a, cx + a + s * 7), 53, trim)
        c.r(min(cx + a, cx + a + s * 5), 39, max(cx + a, cx + a + s * 5), 39, trim or K[0])


def wall(c, t, night):
    w, h = c.w, c.h
    ys, xs = grid(w, h)
    x1 = w - X0 - 1
    rng = np.random.default_rng(71)
    old = min(x1, X0 + 191)                                                                  # his room is six paces; past it is what Nell built on
    top = rect(w, h, X0, 8, old, 69)
    paper(c, top, PAP, ('#7f7a48', '#9a6a44'))
    if t == 0:
        f = nz(w, h, 26, 701)
        c.on(top & (f > .9) & (ys < 40), M(PAP[2], PAP[1], .6))                                    # thirty years of smoke, near the ceiling
        c.on(rect(w, h, 170, 8, old, 69) & (f + (ys < 34) * .9 > .75), PAP[1])                      # and over the stove
    # the coat's place: the paper as it was when he bought it
    k = coat(w, h)
    dust = Y.edge(k) & ~rect(w, h, HOOK - 9, 67, HOOK + 9, 68)
    paper(c, k, FRS, (M(FRS[1], '#6f7f3e', .35), M(FRS[1], '#b4503a', .3)))
    c.on(k & (np.abs(xs - HOOK) <= 9), FRS[3])
    c.on(k & (np.abs(xs - HOOK) <= 7) & ((xs - HOOK) % 5 == 0) & (ys > 40), FRS[2])
    c.on(rect(w, h, HOOK - 14, 41, HOOK + 14, 59) & ~k & (np.abs(xs - HOOK) < 13), PAP[1])
    c.on(dust, M(FRS[1], FRS[2], .5))
    if t:                                                                                    # where the rain ran in there's a new length of paper, and it doesn't quite match
        k = rect(w, h, 134, 8, 184, 69)
        paper(c, k, NEW, ('#6f8f4a', '#c8503c'), off=3)
        c.r(134, 8, 134, 69, NEW[4])
        c.r(184, 8, 184, 69, NEW[1])
        c.r(185, 14, 185, 69, PAP[1])
    else:                                                                                    # the leak: a brown map with a hard edge, and a strip that has let go of the wall
        f = nz(w, h, 9, 702) * 2.6
        d = np.hypot((xs - 153) / 1.5, (ys - 4) / 1.1) + f
        k = top & (d < 14.5) & (xs > 134)
        c.on(k, M(PAP[1], PAP[2], .5))
        c.on(k & (d > 12.6), '#7b5a34')
        c.on(top & (d < 8) & (xs > 134), PAP[1])
        for (x, a, z) in ((136, 12, 24), (137, 35, 42), (136, 55, 66), (139, 12, 17)):
            c.r(x, a, x, z, '#7b5a34')
        c.on(poly(w, h, [(176, 8), (187, 8), (185, 25), (180, 29)]), '#8b7a68')                         # bare plaster
        c.on(poly(w, h, [(176, 8), (187, 8), (185, 25), (180, 29)]) & (xs + ys * .3 < 184), '#a08e78')
        c.on(poly(w, h, [(177, 24), (185, 22), (181, 38), (176, 34)]), '#d2bd90')                      # its own back, hanging
        c.on(Y.edge(poly(w, h, [(177, 24), (185, 22), (181, 38), (176, 34)])) & (xs > 180), PAP[0])
        for (x, y) in ((12, 8), (13, 8), (14, 8), (15, 8), (16, 8), (17, 8), (12, 9), (12, 10), (12, 11), (12, 12), (12, 13), (15, 9), (14, 10), (13, 12), (16, 9), (13, 11)):
            c.px(x, y + 5, '#cdc2a8')                                                                 # a web in the corner
    if x1 > old:                                                                             # what Nell built on: boards, limewashed over and painted under, and nobody's paper
        c.r(old + 1, 8, x1, 69, KIT[3])
        for i, x in enumerate(range(old + 5, x1 + 1, 12)):
            c.r(x, 8, x, 69, KIT[1])
            c.r(x + 1, 8, x + 1, 69, KIT[4])
            if i % 4 in (1, 2):
                c.r(x + 2, 8, min(x1, x + 11), 69, M(KIT[2], KIT[3], .5))
            y = 18 + (i * 17) % 34
            c.r(x + 6, y, x + 6, y + 6, KIT[2])
            c.px(x + 3, 13, KIT[1])
            c.px(x + 3, 65, KIT[1])
    c.r(X0, 8, x1, 11, PAP[0])                                                                  # the shade under the beam
    k = rect(w, h, X0, 12, x1, 14)
    shades(c, k, .62, '#3a2420')
    # the boards below
    c.r(X0, 70, old, 93, WAI[2])
    for i, x in enumerate(range(X0, old + 1, 9)):
        c.r(x, 73, x, 93, WAI[0])
        c.r(x + 1, 73, x + 1, 93, WAI[3])
        if i % 3 == 1:
            c.r(x + 2, 73, min(old, x + 8), 93, M(WAI[1], WAI[2], .55))
        y = 77 + (i * 5) % 11
        c.r(x + 4, y, x + 4, y + 4, WAI[1])
    c.r(X0, 69, old, 72, WAI[3])
    c.r(X0, 69, old, 69, WAI[4])
    c.r(X0, 72, old, 72, WAI[0])
    if x1 > old:
        c.r(old + 1, 70, x1, 93, TEA[1])
        for i, x in enumerate(range(old + 5, x1 + 1, 12)):
            c.r(x, 73, x, 93, TEA[0])
            c.r(x + 1, 73, x + 1, 93, TEA[2])
            if i % 3 == 0:
                c.r(x + 2, 73, min(x1, x + 11), 93, M(TEA[0], TEA[1], .3))
        c.r(old + 1, 69, x1, 72, TEA[2])
        c.r(old + 1, 69, x1, 69, TEA[3])
        c.r(old + 1, 72, x1, 72, TEA[0])
    c.r(X0, 94, x1, 98, WAI[1])
    c.r(X0, 94, x1, 94, WAI[3])
    c.r(X0, 99, x1, 99, OUT)
    if x1 > old:                                                                             # the corner post of the old house: the wall went, the post is holding up the roof
        c.box(old - 3, 8, old + 5, 99, TIM[3])
        c.r(old - 2, 8, old - 1, 98, TIM[4])
        c.r(old + 4, 8, old + 4, 98, TIM[2])
        for y in (22, 47, 80):
            c.r(old + 1, y, old + 1, y + 11, TIM[2])
        for y in (14, 90):
            c.px(old + 1, y, IRN[4])
        # where the stove was: a tin plate over the pipe's hole, and round it the paper it never let anyone see
        px = X0 + 172
        paper(c, rect(w, h, px + 4, 14, px + 13, 68), FRS, (M(FRS[1], '#6f7f3e', .35), M(FRS[1], '#b4503a', .3)))
        c.on(ell(w, h, px + 8, 24, 8, 8), OUT)
        c.on(ell(w, h, px + 8, 24, 7, 7), TIN[1])
        c.on(ell(w, h, px + 7, 23, 5, 5), TIN[2])
        c.on(ell(w, h, px + 8, 24, 2, 2), TIN[1])
        # the sheet of tin behind the stove
        c.box(px_(9.35) - 21, 30, px_(9.35) + 20, 94, TIN[1])
        c.r(px_(9.35) - 20, 31, px_(9.35) + 19, 31, TIN[2])
        c.r(px_(9.35), 31, px_(9.35), 93, TIN[0])
        c.r(px_(9.35) + 1, 31, px_(9.35) + 1, 93, TIN[2])
        for x in (-18, -4, 4, 17):
            for y in (34, 56, 78):
                c.px(px_(9.35) + x, y, TIN[0])
    # ---- the back door: he went out by it every night
    a, z = BACK - 14, BACK + 13
    D = OLT if t == 0 else TEA
    c.box(a, 17, z, 99, WAI[2])
    c.r(a + 1, 18, z - 1, 18, WAI[4])
    c.r(a + 1, 18, a + 1, 98, WAI[3])
    c.box(a + 3, 21, z - 3, 99, D[1] if t == 0 else D[2])
    if t == 0:
        c.r(a + 4, 22, z - 4, 98, M(D[1], D[2], .5))
    c.r(a + 4, 22, a + 4, 98, D[3])
    c.r(z - 4, 22, z - 4, 98, D[0])
    for x in (a + 10, a + 16):
        c.r(x, 50, x, 98, D[0] if t else D[1])
    c.box(a + 7, 26, z - 7, 45, '#1b2136' if night else (SKY[2] if t else SKY[1]))
    if not night:
        c.r(a + 8, 41, z - 8, 44, '#8fa07a' if t else '#75876c')
        c.on(rect(w, h, a + 8, 27, z - 8, 44) & (np.abs(xs - a - 8 + ys - 27 - 9) < 2), SKY[3])
    c.r(BACK, 26, BACK, 45, D[2])
    c.r(a + 7, 35, z - 7, 35, D[2])
    c.r(a + 4, 48, z - 4, 49, D[3])
    c.r(a + 4, 50, z - 4, 50, D[0])
    c.r(a + 4, 88, z - 4, 90, D[1])                                                               # the boot board, and what thirty years of boots did to it
    if t == 0:
        c.grid(a + 5, 90, '''
......b...........
..bb.bbb.....b....
.bbbbbbbb...bbb...
bbbkbbbbbb.bbbbb..
bbkkkbbbbbbbkbbbb.
bkkkkkbbbbbkkkbbbb
kkkkkkkkbkkkkkkkbb''', {'b': '#8a7660', 'k': PIN[2]})
    c.r(z - 8, 61, z - 5, 62, '#c9a35a')                                                             # the latch, bright where his thumb went
    c.r(z - 7, 63, z - 6, 66, BRS[1])
    c.px(z - 7, 61, BRS[3])
    c.r(a + 4, 98, z - 4, 98, D[0])
    # ---- the hook
    c.box(HOOK - 9, 21, HOOK + 8, 27, PIN[2])
    c.r(HOOK - 8, 22, HOOK + 7, 22, PIN[4])
    c.px(HOOK - 7, 24, PIN[0])
    c.px(HOOK + 6, 24, PIN[0])
    c.r(HOOK - 1, 23, HOOK, 25, IRN[2])
    c.r(HOOK - 1, 28, HOOK - 1, 31, IRN[1])
    c.r(HOOK, 26, HOOK, 31, IRN[3])
    c.r(HOOK + 1, 31, HOOK + 2, 32, IRN[3])
    c.px(HOOK + 3, 30, IRN[4])
    c.px(HOOK + 3, 29, IRN[4])
    # ---- the windows
    W_ = ROOM[t][2]
    F = OLT if t == 0 else TEA
    for i, x in enumerate(W_):
        cx = px_(x)
        window(c, cx, F, night)
        shades(c, rect(w, h, cx + 19, 20, cx + 21, 60) | rect(w, h, cx - 18, 66, cx + 23, 67), .7, '#3a2420')
    curtain(c, px_(W_[0]), DUL if t == 0 else LIN, None if t == 0 else '#6f86a0')
    if t:
        for x in W_[1:]:
            curtain(c, px_(x), LIN, '#6f86a0' if x < 6 else '#b4503a')
    else:
        cx = px_(W_[1])
        ck = '#cfdcd8' if not night else '#46506a'                                                    # cracked, and boarded with what was in the barn
        for (x, y) in ((4, 24), (5, 25), (5, 26), (6, 27), (7, 28), (7, 29), (8, 30), (9, 29), (10, 28), (6, 30), (5, 31), (9, 31), (10, 32), (11, 33)):
            c.px(cx + x, y, ck)
        for (y0, dy, l, r_) in ((25, 1, -25, 23), (43, -1, -23, 25)):
            for x in range(cx + l, cx + r_ + 1):
                y = y0 + int(round((x - cx - l) / (r_ - l) * dy))
                edge = x in (cx + l, cx + r_)
                c.r(x, y, x, y + 9, OUT)
                if not edge:
                    c.r(x, y + 1, x, y + 8, PIN[3])
                    c.px(x, y + 1, PIN[4])
                    c.r(x, y + 7, x, y + 8, PIN[2])
                    if (x * 5) % 17 < 9:
                        c.px(x, y + 4, PIN[2])
            for x in (cx + l + 4, cx + r_ - 4):
                yy = y0 + int(round((x - cx - l) / (r_ - l) * dy)) + 4
                c.px(x, yy, IRN[1])
                c.px(x - 1, yy - 1, IRN[4])
    shades(c, rect(w, h, BACK + 14, 22, BACK + 16, 98), .72, '#2a1a1c')
    shades(c, rect(w, h, HOOK - 7, 28, HOOK + 10, 28) & ~rect(w, h, HOOK - 1, 28, HOOK, 28), .7, '#3a2420')


# ---------------------------------------------------------------- the floor
WALKS = (((2.42, .15), (2.42, 1.4), (2.45, 3.3)), ((2.45, 1.7), (2.8, 2.9), (3.0, 4.4), (3.0, 6.0)), ((2.9, 3.0), (4.0, 2.0), (5.3, 1.5)))                     # bed, lamp, back door; the front door; the stove


def worn(w, h):
    """how much each px of the floor has been walked on, 0 to 1"""
    ys, xs = grid(w, h)
    d = np.full((h, w), 99.)
    for L in WALKS:
        for (a, b), (e, f) in zip(L, L[1:]):
            ax, ay, bx, by = X0 + a * 32, Y0 + b * 32, X0 + e * 32, Y0 + f * 32
            u = np.clip(((xs - ax) * (bx - ax) + (ys - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            d = np.minimum(d, np.hypot(xs - ax - u * (bx - ax), (ys - ay - u * (by - ay)) * 1.1))
    return np.clip(1 - d / 15, 0, 1)


def floor(c, t, night):
    w, h = c.w, c.h
    ys, xs = grid(w, h)
    x1, y1 = w - X0 - 1, Y0 + 191
    old = min(x1, X0 + 191)
    fl = rect(w, h, X0, Y0, x1, y1)
    c.on(fl, FLR[3])
    rng = np.random.default_rng(72)
    wr = worn(w, h)
    y = Y0
    for i, n in enumerate(ROWS):
        x = X0 - int(rng.integers(0, 60))
        while x <= x1:
            L = int(rng.integers(64, 122))
            k = rect(w, h, max(X0, x), y, min(x1, x + L - 1), min(y1, y + n - 1))
            c.on(k, (FLR[3], M(FLR[2], FLR[3], .5), M(FLR[3], FLR[4], .3), M(FLR[2], FLR[3], .8))[int(rng.integers(0, 4))])
            c.on(k & (ys == y), M(FLR[3], FLR[4], .55))
            if x1 > old:                                                                       # younger boards past the old wall: paler, and not walked on yet
                n2 = k & (xs > old)
                c.on(n2, M(FLR[4], FLR[3], (.35, .5, .25, .6)[(i + x) % 4]))
                c.on(n2 & (ys == y), M(FLR[4], FLR[5], .4))
            for _ in range(3):                                                                    # grain
                a, b = x + int(rng.integers(5, L - 18)), y + int(rng.integers(3, n - 2))
                c.r(max(X0, a), b, min(x1, a + int(rng.integers(6, 20))), b, M(FLR[2], FLR[3], .35), fl)
            if X0 < x <= x1:
                c.r(x, y, x, min(y1, y + n - 1), FLR[1], fl)
                for b in (y + 2, y + n - 4):                                                          # two nails each side of a joint
                    c.px(x - 3, b, FLR[1], fl)
                    c.px(x + 3, b, FLR[1], fl)
            x += L
        # thirty years of the same walk, in streaks along the boards
        for yy in range(y + 1, min(y1 + 1, y + n - 1)):
            s = int(rng.integers(0, 9))
            for a in range(X0 - s, x1 + 1, 9):
                m = wr[yy, min(w - 1, max(0, a + 4))]
                if m > .18 and rng.random() < m * 1.35:
                    c.r(max(X0, a), yy, min(x1, a + int(rng.integers(5, 13))), yy, M(FLR[4], FLR[5], .15) if m < .62 else M(FLR[4], FLR[5], .55), fl)
        c.r(X0, min(y1, y + n - 1), x1, min(y1, y + n - 1), FLR[1])
        y += n
    if x1 > old:                                                                             # the sill the old wall stood on
        c.r(old - 2, Y0, old + 3, y1, FLR[2])
        c.r(old - 2, Y0, old - 2, y1, FLR[1])
        c.r(old - 1, Y0, old - 1, y1, FLR[4])
        c.r(old + 3, Y0, old + 3, y1, FLR[1])
        for y in range(Y0 + 12, y1, 47):
            c.px(old + 1, y, FLR[0])
            c.r(old, y + 8, old, y + 22, FLR[1])
        # the stove's place, never walked on and never washed: four dents and a scorch
        k = rect(w, h, 168, Y0 + 14, 199, Y0 + 30)
        shades(c, k, .78, '#2a1a1c')
        for (a, b) in ((169, 128), (195, 128), (169, 115), (195, 115)):
            c.r(a, b, a + 3, b + 1, FLR[0])
        for (a, b, k_) in ((178, 133, 2), (184, 135, 3), (190, 132, 1), (175, 137, 1)):
            c.r(a, b, a + k_, b, FLR[0])
    if t == 3:                                                                                 # Nell's chalk, round where the hearth goes, and a cross so nobody puts anything there
        for (a, b, z, d) in ((175, 108, 224, 108), (175, 127, 224, 127), (175, 108, 175, 127), (224, 108, 224, 127)):
            for i in range(max(z - a, d - b) + 1):
                if i % 9 < 8:
                    c.px(a + (i if z > a else 0), b + (i if d > b else 0), '#e6ddcb')
        for i in range(-6, 7):
            c.px(199 + i, 117 + (i * 2) // 3, '#e6ddcb')
            c.px(199 + i, 117 - (i * 2) // 3, '#e6ddcb')
    if t == 0:                                                                                 # wet, under the leak
        d = np.hypot((xs - 130) / 19., (ys - 171) / 9.) + nz(w, h, 8, 703) * .3
        shades(c, fl & (d < 1), .62, '#3a2a30')
        shades(c, fl & (d < .78), .8, '#2a2030')
        for (a, b, k_) in ((118, 176, 4), (138, 177, 3), (142, 169, 3), (115, 169, 2)):                # what the pail didn't catch, and the light on it
            c.r(a, b, a + k_, b, M(SKY[1], FLR[3], .5))
    else:                                                                                      # and there, three new boards
        for (a, b, z, d) in ((106, 159, 136, 169), (112, 170, 139, 178), (103, 179, 134, 188)):
            c.r(a, b, z, d - 1, '#c79a68')
            c.r(a, b, z, b, '#dbb47e')
            c.r(a, d, z, d, FLR[1])
            c.r(a, b, a, d, FLR[1])
            c.r(z, b, z, d, FLR[1])
            for x in (a + 2, z - 2):
                c.px(x, b + 2, IRN[1])
                c.px(x, d - 2, IRN[1])
            c.r(a + 8, b + 4, a + 19, b + 4, '#b4875a')
    # the loose board by the stove: a finger's gap round it, and it has been up and down so often that its edge is pale. The rug lies over most of it
    c.r(143, 158, 160, 158, FLR[0])
    c.r(143, 158, 143, 169, FLR[0])
    c.r(144, 159, 160, 159, FLR[5])
    c.r(144, 169, 160, 169, FLR[0])
    return fl


def sun(c, t, fl):
    """what comes in through the glass, on the boards"""
    ys, xs = grid(c.w, c.h)
    P = []
    c1, c2 = px_(1.4), px_(4.6)
    for (u, v) in ((c1 - 7, c1 - 2), (c1 + 1, c1 + 7)):
        for (a, b, s) in ((106, 124, .8), (127, 146, 1.)):
            P.append((u, v, a, b, s))
    if t == 0:
        for (a, b) in ((107, 111), (120, 125), (138, 143)):                                               # window two: what gets past the boards
            P.append((c2 - 14, c2 + 13, a, b, .75))
    else:
        for (u, v) in ((c2 - 14, c2 - 2), (c2 + 1, c2 + 13)):
            for (a, b, s) in ((106, 124, .8), (127, 146, 1.)):
                P.append((u, v, a, b, s))
    for x in ROOM[t][2][2:]:
        q = px_(x)
        for (u, v) in ((q - 14, q - 2), (q + 1, q + 13)):
            for (a, b, s) in ((106, 124, .8), (127, 146, 1.)):
                P.append((u, v, a, b, s))
    for (u, v, a, b, s) in P:
        k = (ys >= a) & (ys < b) & (xs >= u + (ys - 100) * .78) & (xs < v + (ys - 100) * .78) & fl
        f = c.a[..., :3].astype(float)
        c.a[k, :3] = np.clip(f[k] * (1 - s * .32) + np.array([255, 226, 160]) * s * .32 + 4, 0, 255).astype(np.uint8)


def shell(t=0, night=False):
    """the walls, the floor and what never moves. night: the windows dark and no sun on the boards"""
    pw, door, _ = ROOM[t]
    w, h = pw * 32 + 24, 304
    c = Cv(w, h)
    fl = floor(c, t, night)
    ys, xs = grid(w, h)
    if not night:
        sun(c, t, fl)
    wall(c, t, night)
    # ---- the beam, the side walls and the wall nearest us, from above
    c.r(0, 0, w - 1, 7, TIM[2])
    c.r(0, 0, w - 1, 1, TIM[1])
    c.r(0, 6, w - 1, 6, TIM[4])
    c.r(0, 7, w - 1, 7, OUT)
    for x in range(9, w, 41):
        c.r(x, 3, min(w - 1, x + 17), 3, TIM[1])
    for (a, z, q) in ((0, 11, 11), (w - 12, w - 1, w - 12)):
        c.r(a, 0, z, h - 1, TIM[1])
        c.r(a + 3, 3, a + 8, h - 1, TIM[2])
        c.r(a + 3, 3, a + 3, h - 1, TIM[3])
        c.r(q, 7, q, h - 1, OUT)
        for y in range(23, h, 53):
            c.r(a + 5, y, a + 5, min(h - 1, y + 21), TIM[1])
    c.r(0, 292, w - 1, h - 1, TIM[1])
    c.r(0, 292, w - 1, 292, OUT)
    c.r(0, 293, w - 1, 295, TIM[3])
    c.r(0, 293, w - 1, 293, TIM[4])
    # ---- the way in: the step, hollowed
    d = px_(door)
    c.r(d - 21, 292, d + 20, h - 1, OUT)
    c.r(d - 20, 292, d + 19, h - 1, FLR[2])
    c.r(d - 20, 292, d + 19, 294, FLR[4])
    c.on(ell(w, h, d, 293, 13, 2.2) & rect(w, h, d - 20, 292, d + 19, 296), FLR[5])
    c.r(d - 20, 298, d + 19, 298, FLR[1])
    c.r(d - 20, 299, d + 19, h - 1, M(FLR[2], FLR[1], .5))
    return c


# ---------------------------------------------------------------- what stands in it. Each on its own canvas, its foot named in FEET
def _post(c, x, y0, y1, K, wd=3):
    c.r(x, y0, x + wd - 1, y1, K[3])
    c.r(x, y0, x, y1, K[4])
    c.r(x + wd - 1, y0, x + wd - 1, y1, K[1])


QUILT = ("ObCgO", "mPOcb", "cObmP", "gCPOc", "OmcbO", "bPgCm")


def bed():
    """his bed: pine, made to measure, for one. The quilt is somebody's work, older than he was. One pillow, and the hollow in it. Canvas 46 x 88, foot (23, 83)"""
    w, h, F = 46, 88, 83
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # the head: three boards between two posts
    hd = poly(w, h, [(7, 9), (15, 5), (30, 5), (38, 9), (38, 26), (7, 26)])
    c.on(hd, PIN[3])
    c.on(hd & (np.roll(hd, 1, 0) == 0), PIN[5])
    for y in (12, 18):
        c.r(7, y, 38, y, PIN[1])
        c.r(7, y + 1, 38, y + 1, PIN[4])
    c.r(12, 15, 19, 15, PIN[2])
    c.r(26, 9, 33, 9, PIN[2])
    for x in (4, 38):
        _post(c, x, 6, 30, PIN, 4)
        c.r(x, 3, x + 3, 6, PIN[4])
        c.px(x + 1, 3, PIN[5])
        c.r(x, 7, x + 3, 7, PIN[1])
    # the sheet, the pillow
    c.r(5, 24, 40, 70, DUL[2])
    c.r(5, 24, 40, 25, DUL[0])
    c.grid(8, 24, """\
..oooooooooooooooooooooooooo..
.ohhhhhhhhhhhhhhhhhhhhhhhhhho.
ohhhhhhhhhhhhhhhhhhhhhhhhhhhho
ohhbbbbbbbbbbbbbbbbbbbbbbbhhho
ohbbbbbbbbaaaaaaaabbbbbbbbbhbo
ohbbbbbbbadaaaaaaaabbbbbbbbbbo
ohbbbbbbbaaaaaaaaaahbbbbbbbbao
ohbbbbbbbbaaaaaaaahhbbbbbbbbao
ohbbbbbbbbbhhhhhhhbbbbbbbbbaao
obbbbbbbbbbbbbbbbbbbbbbbbbbaao
.oaaaaaaaaaaaaaaaaaaaaaaaaaao.
..oooooooooooooooooooooooooo..""", {'o': '#6b6258', 'h': LIN[4], 'b': LIN[3], 'a': LIN[2], 'd': LIN[1]})
    c.r(5, 37, 40, 41, LIN[3])
    c.r(5, 37, 40, 37, LIN[4])
    c.r(5, 41, 40, 41, LIN[1])
    c.r(24, 38, 30, 38, LIN[2])
    c.r(9, 40, 15, 40, LIN[2])
    # the quilt: five patches across, six down, no two rows the same
    HUE = {'O': OXB, 'b': BLU, 'c': CRM, 'C': ['#8a7a5c', '#b9a67e', '#cdbb94'], 'm': MUS, 'g': GRN, 'P': PLU}
    for j, row in enumerate(QUILT):
        for i, ch in enumerate(row):
            K = HUE[ch]
            x, y = 5 + i * 7, 42 + j * 6
            k = rect(w, h, x, y, min(40, x + 6), y + 5)
            c.on(k, K[1])
            c.r(x, y, min(40, x + 6), y, K[2])
            c.r(x, y, x, y + 5, K[2])
            c.r(x, y + 5, min(40, x + 6), y + 5, K[0])
            if (i + j) % 2 == 0:                                                                 # a cross-stitched middle on every other one
                c.r(x + 3, y + 2, x + 3, y + 3, K[2] if ch in 'cC' else CRM[1])
                c.px(x + 2, y + 2, K[2])
                c.px(x + 4, y + 3, K[2])
    for (a, b, z) in ((8, 56, 17), (24, 50, 34), (14, 65, 26)):                                         # it has settled into itself
        for i in range(z - a):
            y = b + i // 6
            shades(c, rect(w, h, a + i, y, a + i, y), .72, '#2a1a24')
    shades(c, rect(w, h, 37, 42, 40, 77), .74, '#2a1a30')
    shades(c, rect(w, h, 5, 66, 40, 69), .8, '#2a1a30')
    # the foot: lower, nearer
    c.r(5, 69, 40, 71, PIN[4])
    c.r(5, 69, 40, 69, PIN[5])
    c.r(5, 72, 40, 72, PIN[1])
    c.r(8, 73, 37, 79, PIN[3])
    c.r(8, 76, 37, 76, PIN[1])
    c.r(8, 77, 37, 77, PIN[4])
    c.r(8, 79, 37, 79, PIN[1])
    c.r(8, 80, 37, 81, PIN[0])
    for x in (4, 38):
        _post(c, x, 65, F, PIN, 4)
        c.r(x, 62, x + 3, 65, PIN[4])
        c.px(x + 1, 62, PIN[5])
        c.r(x, 66, x + 3, 66, PIN[1])
    W.ring_out(c)
    return c


def table():
    """a table with a scrubbed top and a drawer. Canvas 62 x 52, foot (31, 47)"""
    w, h, F = 62, 52, 47
    c = Cv(w, h)
    for x in (13, 46):                                                                         # the far legs
        c.r(x, 30, x + 2, F - 7, PIN[1])
    for x in (6, 52):
        _post(c, x, 30, F, PIN, 4)
    c.r(8, 32, 53, 35, PIN[2])                                                                   # the rail under it, and a drawer
    c.r(8, 32, 53, 32, PIN[0])
    c.r(24, 33, 37, 37, PIN[3])
    c.r(24, 33, 37, 33, PIN[4])
    c.r(24, 37, 37, 37, PIN[1])
    c.r(30, 35, 31, 35, BRS[2])
    for (a, b, K) in ((8, 13, 3), (14, 19, 4), (20, 24, 3), (25, 28, 4)):                                 # four boards
        c.r(4, a, 57, b, M(PIN[K], PIN[4], .5))
        c.r(4, a, 57, a, PIN[5] if a == 8 else M(PIN[4], PIN[5], .35))
        c.r(4, b, 57, b, PIN[3])
    for (x, y, n) in ((9, 11, 9), (34, 10, 14), (12, 17, 6), (40, 17, 10), (6, 22, 11), (44, 23, 8), (22, 27, 9)):
        c.r(x, y, x + n, y, PIN[3])
    c.r(4, 29, 57, 31, PIN[2])
    c.r(4, 29, 57, 29, PIN[4])
    c.r(4, 31, 57, 31, PIN[1])
    W.ring_out(c)
    return c


def cup():
    """his cup, the ring it left beside it, his pencil. It lies on the table, at the table's own foot. Canvas 62 x 52, foot (31, 47)"""
    c = Cv(62, 52)
    c.grid(42, 20, ".rrrr.\nr....r\nr....r\n.rrrr.", {'r': PIN[2]})
    c.grid(45, 11, """\
.ooooo...
ohhhhho..
ohdddaoo.
obhhhao.o
obbbbao.o
obbbbaoo.
obbbbao..
.ooooo...""", {'o': '#4a4038', 'h': '#fff7e6', 'b': '#e9dcc0', 'a': '#b5a286', 'd': '#5a3a26'})
    c.r(46, 19, 52, 19, PIN[2])
    c.r(37, 24, 43, 24, '#c98f3c')
    c.r(37, 25, 43, 25, PIN[2])
    c.px(44, 24, '#3a2a24')
    return c


def book(open_=False):
    """his order book: shut, with a red ribbon in it, or open at the last page. Laid on the table like the cup. Canvas 62 x 52, foot (31, 47)"""
    c = Cv(62, 52)
    if not open_:
        c.grid(14, 10, """\
.oooooooooooooooo.
ohhhhhhhhhhhhhhhho
ohbbbbbbbbbbbbbbao
ohbblllllllbbbbbao
ohbblllllllbbbbbao
ohbbbbbbbbbbbbbbao
ohbbbbbbbbbbbbrbao
ohbbbbbbbbbbbbrbao
ohbbbbbbbbbbbbrbao
oaaaaaaaaaaaaaraao
oppppppppppppprppo
oqqqqqqqqqqqqqrqqo
.ooooooooooooorro.
.............rr...""", {'o': '#20302c', 'h': '#6f9a80', 'b': '#47705a', 'a': '#30503f', 'l': '#e6d6ac', 'p': '#efe4c8', 'q': '#bdab88', 'r': '#b04238'})
    else:
        c.grid(10, 10, """\
..ooooooooooo.ooooooooooo..
.ohhhhhhhhhhhohhhhhhhhhhho.
ohhhhhhhhhhhaohhhhhhhhhhhho
ohllllllllhhaohhlllllllhhho
ohhhhhhhhhhhaohhhhhhhhhhhho
ohlllllllhhhaohhllllllllhho
ohhhhhhhhhhhaohhhhhhhhhhhho
ohllllllllhhaohhlllllhhhhho
ohhhhhhhhhhhaohhhhhhhhhhhho
ohlllllhhhhhaohhxxxxxxxxhho
ohhhhhhhhhhhaohhhhhhhhhhhho
oqqqqqqqqqqqaoqqqqqqqqqqqqo
okkkkkkkkkkkkokkkkkkkkkkkko
.ooooooooooooooooooooooooo.""", {'o': '#20302c', 'h': '#f3e9cf', 'a': '#c9b894', 'l': '#8d8272', 'x': '#7a2f2c', 'q': '#cdbc98', 'k': '#47705a'})
    return c


RSH = ['#6b5230', '#96774a', '#b89a62', '#d2b87e']                                               # rush, for the seats


def chair(turn='W'):
    """a ladder-back with a rush seat; he made it, and the back has been mended with wire. turn: which way whoever sits in it looks. Canvas 30 x 46, foot (15, 41)"""
    w, h, F = 30, 46, 41
    c = Cv(w, h)
    if turn in 'SN':
        far = turn == 'S'
        if far:                                                                              # its back is on the far side: we see the seat and what he leaned on
            for x in (5, 21):
                _post(c, x, 3, 26, PIN)
                c.r(x, 2, x + 2, 3, PIN[5])
            for y in (6, 12, 18):
                c.r(8, y, 20, y + 3, PIN[3])
                c.r(8, y, 20, y, PIN[4])
                c.r(8, y + 3, 20, y + 3, PIN[1])
        c.r(5, 22, 24, 32, RSH[2])
        for i in range(5):                                                                    # woven to the middle from four sides
            c.r(5 + i, 22 + i, 24 - i, 22 + i, RSH[3] if i % 2 == 0 else RSH[2])
            c.r(5 + i, 32 - i, 24 - i, 32 - i, RSH[1] if i % 2 == 0 else RSH[2])
            c.r(5 + i, 22 + i, 5 + i, 32 - i, RSH[2])
            c.r(24 - i, 22 + i, 24 - i, 32 - i, RSH[1])
        c.r(5, 33, 24, 34, PIN[2])
        for x in (5, 21):
            _post(c, x, 33, F, PIN)
        c.r(8, 37, 20, 38, PIN[2])
        c.r(8, 37, 20, 37, PIN[4])
        if not far:
            for x in (5, 21):
                _post(c, x, 12, F, PIN)
                c.r(x, 11, x + 2, 12, PIN[5])
            for y in (14, 20, 26):
                c.r(8, y, 20, y + 3, PIN[3])
                c.r(8, y, 20, y, PIN[5])
                c.r(8, y + 3, 20, y + 3, PIN[1])
            c.r(7, 20, 8, 23, IRN[4])
    else:
        # drawn looking W: the back on the right, turned a little to us so its rungs can be seen
        _post(c, 23, 4, 31, PIN)                                                                 # the far post
        c.r(23, 3, 25, 4, PIN[5])
        c.r(4, 21, 6, 30, PIN[1])
        for y in (5, 12, 19):                                                                     # three rungs, foreshortened, dark between them
            for i in range(3):
                c.r(20 + i, y + 3 - i, 20 + i, y + 6 - i, PIN[2])
                c.px(20 + i, y + 3 - i, PIN[4])
        c.r(3, 21, 21, 31, RSH[2])
        for i in range(5):
            c.r(3 + i, 21 + i, 21 - i, 21 + i, RSH[3] if i % 2 == 0 else RSH[2])
            c.r(3 + i, 31 - i, 21 - i, 31 - i, RSH[1] if i % 2 == 0 else RSH[2])
            c.r(21 - i, 21 + i, 21 - i, 31 - i, RSH[1])
        c.r(3, 32, 21, 33, PIN[2])
        _post(c, 3, 32, F, PIN)
        c.r(6, 36, 18, 37, PIN[2])
        c.r(6, 36, 18, 36, PIN[4])
        _post(c, 18, 7, F, PIN)
        c.r(18, 6, 20, 7, PIN[5])
        c.r(18, 23, 20, 24, IRN[4])
        if turn == 'E':
            m = c.a.copy()
            c.a = m[:, ::-1].copy()
    W.ring_out(c)
    return c


def stove(lit=False):
    """the stove: a small black range with one good foot, its pipe straight up the wall, a kettle that's never been off it. Canvas 44 x 130, foot (22, 125)"""
    w, h, F = 44, 130, 125
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # the pipe
    c.r(27, 3, 33, 94, IRN[2])
    c.r(28, 3, 29, 94, IRN[3])
    c.r(28, 3, 28, 94, IRN[4])
    c.r(32, 3, 33, 94, IRN[1])
    for y in (3, 33, 63):
        c.r(26, y, 34, y + 3, IRN[2])
        c.r(26, y, 34, y, IRN[4])
        c.r(26, y + 3, 34, y + 3, IRN[0])
    c.r(35, 48, 39, 49, IRN[3])                                                                    # the damper's handle
    c.r(38, 47, 39, 50, BRS[2])
    for (x, y, n) in ((30, 12, 9), (31, 41, 14), (30, 72, 8)):                                          # rust
        c.r(x, y, x, y + n, '#7a4a36')
    c.r(25, 91, 35, 94, IRN[1])
    c.r(25, 91, 35, 91, IRN[3])
    # the top
    c.r(4, 90, 39, 101, IRN[2])
    c.r(4, 90, 39, 90, IRN[4])
    c.r(4, 91, 4, 101, IRN[3])
    c.r(25, 88, 35, 94, IRN[1])
    c.r(27, 84, 33, 93, IRN[2])
    c.r(28, 84, 28, 92, IRN[4])
    c.on(ell(w, h, 13, 96, 7, 3.4), IRN[0])
    c.on(ell(w, h, 13, 96, 6, 2.6), IRN[1] if not lit else '#7a3a26')
    c.r(3, 101, 40, 103, IRN[3])
    c.r(3, 101, 40, 101, IRN[4])
    c.r(3, 103, 40, 103, IRN[0])
    # the body: a firebox door on the left, the oven's on the right
    c.r(5, 104, 38, 119, IRN[1])
    c.r(5, 104, 5, 119, IRN[3])
    c.r(38, 104, 38, 119, IRN[0])
    c.box(7, 105, 21, 117, IRN[2], IRN[0])
    c.r(8, 106, 20, 106, IRN[4])
    c.box(10, 108, 18, 113, '#ffb44a' if lit else '#1a1318', IRN[0])
    if lit:
        c.grid(11, 109, "ybhby.b\nyhhhybh\nbyhybyy\nrbybrbr", {'h': '#fff3c4', 'y': '#ffd873', 'b': '#ff9c3a', 'r': '#d8562a'})
    for x in (12, 14, 16):
        c.r(x, 108, x, 113, IRN[0])
    c.r(8, 115, 20, 115, '#e07a34' if lit else IRN[1])                                                  # the ash door's gap
    c.r(19, 110, 20, 112, IRN[4])
    c.box(24, 105, 36, 117, IRN[2], IRN[0])
    c.r(25, 106, 35, 106, IRN[4])
    c.r(26, 109, 34, 109, IRN[4])                                                                   # its rail
    c.r(26, 110, 34, 110, IRN[0])
    c.grid(28, 112, ".b.b.\nbb.bb\n.bbb.", {'b': IRN[1]})
    c.r(3, 119, 40, 120, IRN[2])
    c.r(3, 119, 40, 119, IRN[3])
    for x in (5, 34):
        c.r(x, 121, x + 4, F, IRN[2])
        c.r(x, 121, x, F, IRN[4])
        c.r(x + 4, 121, x + 4, F, IRN[0])
    c.r(33, F - 1, 40, F, '#8a4a3a')                                                                 # a brick where the other foot was
    c.r(33, F - 1, 40, F - 1, '#b06a50')
    # the kettle
    c.grid(5, 80, """\
.....ooooo.....
....o.....o....
...o..ooo..o...
...o.ohhho.o...
....ohbbbbo..oo
...ohbbbbbbooho
..ohhbbbbbbbbo.
..ohbbbbbbbaoo.
..ohbbbbbbbao..
..ohbbbbbbaao..
..oobbbbbaaoo..
...oooooooooo..""", {'o': IRN[0], 'h': '#93b0b4', 'b': '#4e6f78', 'a': '#33505a'})
    W.ring_out(c)
    return c


def washstand():
    """under the boarded window: a basin, one plate stood up to dry, one fork in a jar, a clock. Canvas 40 x 58, foot (20, 53)"""
    w, h, F = 40, 58, 53
    c = Cv(w, h)
    c.r(4, 34, 35, F, PIN[2])
    c.r(4, 34, 5, F, PIN[4])
    c.r(34, 34, 35, F, PIN[1])
    for x in (7, 21):
        c.box(x, 36, x + 11, F - 4, PIN[3], PIN[1])
        c.r(x + 1, 37, x + 10, 37, PIN[4])
        c.r(x + 9 if x < 20 else x + 2, 42, x + 10 if x < 20 else x + 3, 43, BRS[2])
    c.r(8, F - 2, 31, F, PIN[0])
    c.r(3, 21, 36, 30, PIN[4])
    c.r(3, 21, 36, 21, PIN[5])
    c.r(3, 31, 36, 33, PIN[2])
    c.r(3, 31, 36, 31, PIN[5])
    c.r(3, 33, 36, 33, PIN[1])
    c.r(3, 14, 36, 20, PIN[2])                                                                    # its back board
    c.r(3, 14, 36, 14, PIN[4])
    c.grid(3, 21, """\
..oooooooooooo..
.ohhhhhhhhhhhao.
ohssssssssssshao
obbwwwwwwwwwbbao
obbbwwwwwwwbbbao
.obbbbbbbbbbbao.
..obbbbbbbbaao..
...ooooooooo....""", {'o': '#3f5573', 'h': '#fdf8ea', 's': '#a7b6bb', 'w': '#7fa0a8', 'b': '#e6e0cf', 'a': '#b3ad9f'})
    c.grid(19, 13, """\
..oooo..
.ohhhho.
ohbbbbho
ohbccbbo
ohbccbbo
ohbbbbao
.obbbao.
..oooo..""", {'o': '#6a7480', 'h': '#ffffff', 'b': '#ece7d6', 'c': '#d2cbb8', 'a': '#b9b2a0'})                         # the plate
    c.r(20, 21, 27, 22, PIN[2])
    c.grid(27, 4, """\
...ooo...
..okkko..
.okhhhko.
okhfffhko
okffnffko
okffnnfko
okhfffhko
okkhhhkko
okkkkkkko
okbrrrbko
okbryrbko
okbrrrbko
okkkkkkko
ohhhhhhho
ooooooooo""", {'o': '#2a1a18', 'k': '#7a4630', 'h': '#a8683f', 'f': '#f6ecd0', 'n': '#2a2024', 'b': '#2a1c1c', 'r': '#4a2c22', 'y': BRS[2]})
    c.r(27, 19, 35, 20, PIN[1])
    c.grid(21, 24, "..k...\n.kk...\n.k....\nohhho.\nosbbo.\nosbbo.\nosbbo.\n.ooo..", {'k': '#8f9aa0', 'o': '#5b7078', 'h': '#dfeeee', 's': '#eef8f6', 'b': '#9fbcc0'})                                                     # one fork, in a jar
    c.r(14, 32, 20, 46, LIN[2])                                                                     # the towel over the edge
    c.r(14, 32, 15, 46, LIN[3])
    c.r(19, 33, 20, 46, LIN[1])
    c.r(14, 42, 20, 43, '#9a4a44')
    c.r(14, 46, 20, 46, LIN[0])
    W.ring_out(c)
    return c


def bowl():
    """TUCK, it says on the rim, if you get down on the floor. Canvas 18 x 12, foot (9, 9)"""
    c = Cv(18, 12)
    c.grid(2, 1, """\
..oooooooooo..
.ohhhhhhhhhao.
ohddddddddddao
ohhdrrdrrddhao
.ohhhhhhhhhao.
.obbbkbkbbbao.
..obbbbbbaao..
...oooooooo...""", {'o': '#2f363e', 'h': '#c3cdce', 'b': '#8f9ca2', 'a': '#5f6c74', 'd': '#39434b', 'k': '#5f6c74', 'r': '#8a6a4a'})
    return c


def bucket(full=True):
    """a pail under the leak. Canvas 26 x 28, foot (13, 23)"""
    c = Cv(26, 28)
    c.grid(4, 4, """\
....ooooooooo.....
..oohhhhhhhhhoo...
.ohhwwwwwwwwwhao..
.ohwwwsswwwwwwao..
.ohhwwwwwsswwhao..
.obhhhhhhhhhhaao..
.oobbbbbbbbbaaoo..
.ohbbbbbbbbbbaao..
..ohbbbbbbbbbao...
..okkkkkkkkkkko...
..ohbbbbbbbbbao...
..ohbbbbbbbbaao...
...ohbbbbbbbao....
...ohbbbbbbaao....
...oabbbbbaaao....
....oooooooooo....""", {'o': '#2f363e', 'h': TIN[3], 'b': '#98a6aa', 'a': '#6f7c82', 'w': '#52707c', 's': '#c4dde0', 'k': '#6f7c82'})
    c.grid(3, 5, "n................\nn...............n\nn...............n\nnn..............n\n.n.............nn", {'n': '#4c545c'})
    return c


RAG = ('#6a3436', '#a89470', '#4b627c', '#8a5a34', '#cdbb94', '#7c3a3c', '#5a6e52', '#b48640')


def rug():
    """a rag rug, plaited out of old shirts and wound flat. Canvas 62 x 32, foot (31, 27)"""
    w, h = 62, 32
    c = Cv(w, h)
    ys, xs = grid(w, h)
    d = np.hypot((xs - 30.5) / 27.5, (ys - 16) / 11.5)
    c.on(d <= 1.035, '#3a2424')
    for i, k in enumerate(RAG):
        r = 1 - i * .125
        c.on(d <= r - .0, k)
        a = np.arctan2((ys - 16) / 11.5, (xs - 30.5) / 27.5)
        c.on((d <= r) & (d > r - .125) & (np.floor(a * (10 - i) / np.pi * 2.2 + i * .5) % 3 == 0), M(k, '#f6efd9', .24))                 # the plait
        c.on((d <= r) & (d > r - .03), M(k, '#2a1a1c', .4))
    c.on((d < 1) & (ys > 16 + 9.6), M('#6a3436', '#2a1a1c', .35))
    for (x, y) in ((3, 12), (2, 17), (58, 20), (59, 15)):
        c.px(x, y, RAG[1])
    return c


def woodbox():
    """split logs in a crate, and the axe's work not all the same size. Canvas 42 x 42, foot (21, 37)"""
    w, h, F = 42, 42, 37
    c = Cv(w, h)
    c.r(6, 9, 35, 24, PIN[0])
    LOG = {'o': '#2a1a18', 'k': '#4a3228', 'b': '#6b4a38', 'h': '#8f6a4e', 'e': '#d6ac74', 'r': '#b08050', 'l': '#ecca92'}
    c.grid(7, 3, """\
......ooooooo...............
....ookkkkkkkoo...oooooo....
...ohhbbbbbbbkko.oleeerko...
..ohhhbbbbbbbbkoolerreerko..
..ohbbbbbbbbbkkooerrerreko..
...okkkkkkkkkkoo.oerreerko..
.ooooooookoooooooeeeerkko...
olllleeokolllleekooookkoooo.
olrrrreooolrrrrekobkollleko.
olreererolreeererkokolrrrreo
olreererolreeererkookolreeero
.orrrrro.orrrrrro.kkolrrrreo""", LOG)
    c.r(5, 15, 36, 17, PIN[1])
    for (a, b) in ((15, 21), (22, 28), (29, 35)):
        c.r(5, a, 36, b, PIN[3])
        c.r(5, a, 36, a, PIN[5] if a == 15 else PIN[4])
        c.r(5, b, 36, b, PIN[1])
    for (x, y, n) in ((9, 18, 10), (24, 19, 7), (12, 25, 13), (20, 32, 9), (8, 33, 6)):
        c.r(x, y, x + n, y, PIN[2])
    for x in (5, 33):
        _post(c, x, 14, F, PIN, 4)
        for y in (18, 25, 32):
            c.px(x + 1, y, IRN[1])
    c.r(9, 36, 32, F - 1, PIN[0])
    W.ring_out(c)
    return c


def cans():
    """thirty years of lamp oil. He bought the same tin every time: the last of them is still red, the first has nearly gone back to the ground. Canvas 56 x 52, foot (28, 46)"""
    w, h = 56, 52
    c = Cv(w, h)
    KS = (('#4a1c1e', '#8a2a28', '#b83c34', '#dc6a50', '#f3e6c4'), ('#4a2220', '#7c3a30', '#9c5042', '#b9705a', '#d8c8a4'), ('#42281f', '#6d4532', '#8a5c42', '#a67a58', '#b8a07a'), ('#3a2a24', '#5a463a', '#74604e', '#8c7862', '#8f8068'))

    def tin(x, y, k, wd=13, ht=17, sp=1):
        """x, y: the left of its foot"""
        o, d, b, l, p = KS[k]
        t = Cv(w, h)
        t.r(x, y - ht, x + wd - 1, y, b)
        t.r(x, y - ht, x + 1, y, l)
        t.r(x + wd - 3, y - ht, x + wd - 1, y, d)
        t.r(x, y - ht - 3, x + wd - 1, y - ht - 1, l)                                                   # the top, seen from above
        t.r(x, y - ht, x + wd - 1, y - ht, d)
        t.r(x, y, x + wd - 1, y, d)
        t.r(x + 2, y - ht + 5, x + wd - 4, y - 4, p)                                                       # the label, and the flame on it
        t.r(x + wd - 5, y - ht + 5, x + wd - 4, y - 4, M(p, d, .4))
        fx = x + wd // 2 - 1
        t.grid(fx - 1, y - ht + 6, ".f.\nff.\nfhf\n.f.", {'f': b if k < 2 else d, 'h': '#f0b048' if k < 2 else l})
        if sp > 0:                                                                                 # a spout, or a cap
            t.grid(x + wd - 5, y - ht - 8, "....s\n...ss\n..ss.\n.ss..\nsss..\nsss..", {'s': TIN[1] if k < 2 else '#7a5a46'})
        else:
            t.r(x + 3, y - ht - 5, x + 6, y - ht - 3, TIN[1] if k < 2 else '#7a5a46')
            t.r(x + 3, y - ht - 5, x + 5, y - ht - 5, TIN[2] if k < 2 else '#96705a')
        if k > 1:                                                                                  # rust, eating up from the foot
            for i in range(wd):
                n = 2 + (i * 7 + k * 3) % 5
                t.r(x + i, y - n, x + i, y, '#7a452c' if i % 3 else '#94573a')
        W.ring_out(t)
        c.over(t)
    tin(6, 27, 3, 12, 14, 0)
    tin(20, 25, 3, 12, 13, 1)
    tin(35, 27, 2, 13, 16, 0)
    tin(4, 45, 1, 13, 17, 1)
    tin(21, 44, 2, 12, 14, 0)
    tin(37, 46, 0, 13, 17, 1)
    return c


def mirror(cloth=True):
    """his mirror, on the wall. cloth: there's one over it, and it has slipped up at one corner, so you can see what it is. Canvas 28 x 48, foot (14, 67): it hangs"""
    w, h = 28, 48
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(5, 5, 22, 42, PIN[1])                                                                       # the frame
    c.r(5, 5, 6, 42, PIN[3])
    c.r(5, 41, 22, 42, PIN[2])
    c.r(8, 26, 19, 39, '#26344a')
    c.r(8, 26, 19, 39, '#3b5468')
    c.on(poly(w, h, [(8, 39), (8, 36), (17, 27), (19, 27), (19, 30), (10, 39)]), '#8fb4bc')
    c.r(20, 26, 20, 40, PIN[1])
    c.r(21, 5, 22, 42, PIN[2])
    if not cloth:
        c.r(7, 7, 20, 40, PIN[1])
        c.r(8, 8, 19, 39, '#4c6c7c')
        c.r(8, 30, 19, 39, '#3b5468')
        c.on(poly(w, h, [(8, 28), (8, 20), (19, 9), (19, 17)]), '#8fb4bc')
        c.on(poly(w, h, [(8, 33), (8, 31), (19, 20), (19, 22)]), '#73989f')
        c.r(5, 5, 22, 6, PIN[4])
        c.r(5, 5, 22, 5, PIN[5])
        c.r(5, 7, 6, 42, PIN[3])
        c.r(13, 2, 14, 4, IRN[2])
        c.r(17, 35, 18, 38, '#2f4456')                                                               # where the silver has gone
        c.px(16, 38, '#2f4456')
        W.ring_out(c)
        return c
    k = np.zeros((h, w), bool)
    for x in range(3, 25):
        k[3 + (1 if x < 5 or x > 22 else 0):(37, 38, 38, 37, 36, 36, 37, 36, 35, 34, 34, 35, 34, 33, 31, 30, 30, 29, 27, 26, 26, 25)[x - 3], x] = True
    K = ['#5b5148', '#7c7062', '#9b8d7a', '#b5a78f', '#cdc0a5']
    c.on(k, K[2])
    for x, q in zip(range(3, 25), (3, 4, 3, 1, 0, 2, 3, 4, 3, 2, 1, 0, 2, 3, 3, 1, 0, 2, 4, 3, 1, 0)):                       # folds
        c.on(k & (xs == x) & (ys > 8 + (x * 5) % 6), K[q])
    c.on(k & (ys < 6), K[4])
    c.on(k & (ys >= 6) & (ys < 8), K[3])
    c.on(k & (np.roll(k, -1, 0) == 0) & (ys > 20), K[0])
    c.px(5, 5, IRN[2])
    c.px(22, 5, IRN[2])
    W.ring_out(c)
    return c


# ---------------------------------------------------------------- what came with the kitchen
SAG = ['#24463f', '#34645a', '#4a8074', '#6d9f90', '#9cc4b2']                                       # Nell's paint for anything with a door


def counter():
    """the sink under the window, a pump to it, and room to roll dough. Canvas 74 x 66, foot (37, 60)"""
    w, h, F = 74, 66, 60
    c = Cv(w, h)
    c.r(5, 40, 68, F, SAG[2])
    c.r(5, 40, 5, F, SAG[4])
    c.r(68, 40, 68, F, SAG[0])
    c.r(8, F - 2, 65, F, '#1a1a1e')
    for (a, z) in ((7, 24), (50, 66)):                                                            # two doors
        c.box(a, 42, z, F - 4, SAG[3], SAG[1])
        c.r(a + 1, 43, z - 1, 43, SAG[4])
        c.box(a + 4, 46, z - 4, F - 8, SAG[2], SAG[1])
    c.r(22, 48, 23, 50, BRS[2])
    c.r(51, 48, 52, 50, BRS[2])
    for x in range(26, 49):                                                                       # and a curtain, for the pail
        q = (x * 5) % 7
        c.r(x, 41, x, F - 4 - (x % 5 == 2), (RCK[2], RCK[3], RCK[1], RCK[2], RCK[3], RCK[2], RCK[1])[q])
    c.r(26, 41, 48, 41, BRS[1])
    c.r(4, 22, 69, 36, '#d9b27a')                                                                 # the top
    c.r(4, 22, 69, 22, '#f0d3a0')
    for y in (27, 32):
        c.r(4, y, 69, y, '#c49a64')
    c.r(4, 37, 69, 39, '#a87c4c')
    c.r(4, 37, 69, 37, '#e2be88')
    c.r(4, 39, 69, 39, '#6e4a30')
    c.box(10, 24, 40, 35, '#f3eee0', '#6d7f86')                                                      # the sink
    c.r(12, 26, 38, 33, '#a9bcc0')
    c.r(12, 26, 38, 27, '#7f979e')
    c.r(13, 31, 37, 33, '#c6d5d6')
    c.px(25, 31, '#53666e')
    c.grid(19, 5, """\
.ooo........
ohhbo.......
obbbooooo...
.obbbbbbbo..
.ohboooobo..
.ohbo..obo..
.ohbo..oao..
.ohbo..ooo..
.ohbo.......
.ohbo.......
.ohbo.......
.ohbo.......
.ohbo.......
.ohbo.......
.ohbo.......
.ohbo.......
.ohbo.......
oohboo......
obbbbo......
oooooo......""", {'o': IRN[0], 'h': '#7fb0a2', 'b': '#3f7468', 'a': '#2f564e'})
    c.r(24, 25, 25, 30, '#e6f3f2')
    c.grid(45, 25, """\
.oooooooooo.
ohhhhhhhhhho
obbbbbbbbbbo
obbbbbbbbbbo
obbbbbbbbbbo
oaaaaaaaaaao
.oooooooooo.""", {'o': '#5a3a2a', 'h': '#f0cf98', 'b': '#dcb47c', 'a': '#b48850'})                           # a board, and half a loaf
    c.grid(46, 20, """\
..ooooo...
.ohhhhho..
ohhchhcbo.
ohbbbbbbao
obbbbbbbao
.oooooooo.""", {'o': '#5a2e18', 'h': '#e6ab62', 'b': '#c07f42', 'a': '#965a2e', 'c': '#f6d49a'})
    c.grid(59, 9, """\
..l..m....
.ll.mm.w..
.l..m..ww.
..l.m..w..
..l.m.w...
.oooooooo.
ohhhhhhhho
obbbbbbbao
obssssssao
obbbbbbbao
obbbbbbbao
obbbbbbbao
obbbbbbaao
.obbbbbao.
..oooooo..""", {'l': '#c49a64', 'm': '#a87c4c', 'w': '#dcb47c', 'o': '#3a3034', 'h': '#f3ead4', 'b': '#d8cbb0', 'a': '#a89a80', 's': '#4b627c'})                 # a crock of spoons
    W.ring_out(c)
    return c


RCK = ['#7a2f28', '#a44a3a', '#c86a4e', '#e39a74', '#f3d6b4']


def dresser():
    """a kitchen dresser: three shelves of plates that don't match, given by the whole town, and cups on hooks. Canvas 38 x 90, foot (19, 85)"""
    w, h, F = 38, 90, 85
    c = Cv(w, h)
    c.r(4, 6, 33, 56, SAG[1])
    c.r(6, 9, 31, 55, SAG[0])
    c.r(3, 4, 34, 8, SAG[3])
    c.r(3, 4, 34, 4, SAG[4])
    c.r(3, 8, 34, 8, SAG[1])
    c.r(4, 9, 5, 56, SAG[3])
    c.r(32, 9, 33, 56, SAG[1])
    PL = (('#f3eee0', '#4b627c'), ('#ece0c4', '#a44a3a'), ('#dfe8e4', '#5a6e52'), ('#f3eee0', '#b48640'), ('#e8d8c8', '#7c3a3c'), ('#dfe8e4', '#4b627c'))
    for j, y in enumerate((23, 38)):
        for i in range(3):
            b, r_ = PL[(j * 3 + i) % 6]
            c.grid(6 + i * 9, y - 10, ".ooooo..\nohhhhho.\nohrrrhao\nohrbrhao\nohrbrhao\nohrrrhao\nohhhhaao\n.oooooo.", {'o': '#1a2c2a', 'h': b, 'r': r_, 'b': b, 'a': M(b, '#5a5a5a', .3)})
        c.r(5, y - 2, 32, y, SAG[3])
        c.r(5, y - 2, 32, y - 2, SAG[4])
        c.r(5, y, 32, y, SAG[1])
    for i, k in enumerate((RCK[2], '#e6dcc4', BLU[2], MUS[2])):                                           # four cups. There was one
        x = 7 + i * 6
        c.r(x + 1, 41, x + 1, 42, BRS[2])
        c.grid(x, 43, "kkkk.\nkkkkk\nkkkkk\nkkkk.\ndddd.", {'k': k, 'd': M(k, '#2a2024', .4)})
    c.r(3, 52, 34, 58, '#d9b27a')
    c.r(3, 52, 34, 52, '#f0d3a0')
    c.r(3, 58, 34, 59, '#8a6040')
    c.grid(7, 46, "..ooo..\n.ollo..\n.oooo..\n.oppo..\noppppo.\noppphpo\n.ooooo.", {'o': '#3a2024', 'l': '#c49a64', 'p': '#a8443c', 'h': '#f0a088'})                       # jam
    c.grid(16, 47, ".oooo..\noddddo.\noggggo.\noggwgo.\noggggo.\n.oooo..", {'o': '#2a3024', 'd': '#c49a64', 'g': '#7a8f4a', 'w': '#c6d49a'})                                       # beans
    c.r(4, 60, 33, F, SAG[2])
    c.r(4, 60, 5, F, SAG[4])
    c.r(33, 60, 33, F, SAG[0])
    for x in (7, 20):
        c.box(x, 61, x + 11, 66, SAG[3], SAG[1])
        c.r(x + 5, 63, x + 6, 64, BRS[2])
        c.box(x, 68, x + 11, F - 4, SAG[3], SAG[1])
        c.r(x + 1, 69, x + 10, 69, SAG[4])
        c.box(x + 3, 71, x + 8, F - 7, SAG[2], SAG[1])
    c.r(7, F - 2, 30, F, '#1a1a1e')
    W.ring_out(c)
    return c


def worktable():
    """the kitchen's middle: a big square-legged table with a slab for a top, onions laid out on it to dry, a knife, a basket under. Canvas 84 x 62, foot (42, 56)"""
    w, h, F = 84, 62, 56
    c = Cv(w, h)
    for x in (11, 69):
        c.r(x, 34, x + 3, F - 8, PIN[1])
    c.r(8, 47, 75, 50, PIN[3])                                                                      # the shelf under it
    c.r(8, 47, 75, 47, PIN[4])
    c.r(8, 50, 75, 50, PIN[1])
    c.grid(16, 36, """\
...oooooooooooooooo...
..oghgoghhgoghgoghgo..
.ooggoogggoogggoggooo.
ohbhbhbhbhbhbhbhbhbhao
obababababababababbaao
ohbhbhbhbhbhbhbhbhbhao
obababababababababbaao
.ohbhbhbhbhbhbhbhbhao.
..oooooooooooooooooo..""", {'o': '#3a2418', 'g': '#a8553a', 'h': '#d89a5c', 'b': '#b87c42', 'a': '#8a5a30'})                    # potatoes, in a basket
    c.grid(46, 36, """\
...oooooooo.....
..ohhhhhhhho....
.ohbbbbbbbbao...
.obbbbbbbbbao...
.obbkkkkkbbao...
.obbbbbbbbbao...
.obbbbbbbbbao...
.obbbbbbbbaao...
..oooooooooo....""", {'o': '#3a2c24', 'h': '#efe2c6', 'b': '#d6c29a', 'a': '#a88f68', 'k': '#6a5a48'})                      # flour
    for x in (5, 73):
        c.r(x, 32, x + 5, F, PIN[3])
        c.r(x, 32, x, F, PIN[5])
        c.r(x + 5, 32, x + 5, F, PIN[1])
    c.r(3, 9, 80, 28, '#cfa56c')                                                                     # the slab
    c.r(3, 9, 80, 9, '#ecca92')
    for (y, k) in ((14, '#bd9058'), (19, '#bd9058'), (24, '#bd9058')):
        c.r(3, y, 80, y, k)
    for (x, y, n) in ((8, 12, 12), (30, 11, 9), (56, 13, 14), (14, 22, 10), (38, 26, 18), (66, 22, 9), (5, 26, 8)):
        c.r(x, y, x + n, y, '#c0955c')
    c.r(3, 29, 80, 33, PIN[3])
    c.r(3, 29, 80, 29, PIN[5])
    c.r(3, 33, 80, 33, PIN[1])
    ON = {'o': '#5a2e1c', 'h': '#f2c07a', 'b': '#d98f48', 'a': '#ac6230', 'g': '#8a9a4a', 'd': '#5c6e34'}
    for (x, y) in ((7, 13), (16, 12), (25, 13), (12, 18), (21, 18), (30, 18), (34, 12)):                       # onions, tops all one way
        c.r(x + 1, y + 7, x + 6, y + 7, '#a87c46')
        c.grid(x, y, "...gd..\n...dg..\n..obo..\n.ohbbo.\nohbbbao\nobbbbao\n.obbao.\n..ooo..", ON)
    c.grid(48, 13, """\
oooooooooooooo.
ohhhhhhhhhhhhho
obbbbbbbbbbbbbo
obbbbbbbbbbbbbo
obbbbbbbbbbbbbo
obbbbbbbbbbbbbo
oaaaaaaaaaaaaao
.oooooooooooooo""", {'o': '#5a3a2a', 'h': '#f3dcae', 'b': '#e4c48c', 'a': '#b48850'})                            # the chopping board
    c.grid(51, 15, ".oo.....\nohho.rr.\nobbaorbr\n.oo..rr.", {'o': '#5a2e1c', 'h': '#f8e4c4', 'b': '#ead0a0', 'a': '#c49a64', 'r': '#e8d8b8'})                 # one cut
    c.grid(58, 19, "kkkkssssss.\nkkk.ssssss.\n......sss..", {'k': '#4a2c22', 's': '#c9d3d6'})
    c.grid(67, 10, """\
.ooooooo..
ohhhhhhho.
ohwwwwwhao
ohhhhhhhao
obbbbbbbao
obbbbbbaao
.obbbbaao.
..oooooo..""", {'o': '#34506a', 'h': '#cfe0e6', 'w': '#f7f2e2', 'b': '#8fb0c0', 'a': '#5f8296'})                              # a bowl of milk
    W.ring_out(c)
    return c


def bench():
    """a low bench under the window, to take your boots off on. Two pairs under it now. Canvas 52 x 34, foot (26, 29)"""
    w, h, F = 52, 34, 29
    c = Cv(w, h)
    c.r(8, 17, 43, F - 2, PIN[0])
    c.grid(12, 17, ".ooo.ooo.\nohbo.ohbo\nohbo.ohbo\nohbo.ohbo\nohbbohbbo\nohbbohbbo\noooooooo.", {'o': '#1f1517', 'h': '#8a5c42', 'b': '#5a3a2c'})
    c.grid(28, 17, ".ooo.ooo.\nohbo.ohbo\nohbo.ohbo\nohbo.ohbo\nohbbohbbo\nohbbohbbo\noooooooo.", {'o': '#16241f', 'h': '#5f9484', 'b': '#34645a'})
    for x in (4, 43):
        c.r(x, 14, x + 4, F, PIN[3])
        c.r(x, 14, x, F, PIN[4])
        c.r(x + 4, 14, x + 4, F, PIN[1])
    c.r(3, 6, 48, 12, PIN[4])
    c.r(3, 6, 48, 6, PIN[5])
    c.r(3, 13, 48, 15, PIN[2])
    c.r(3, 15, 48, 15, PIN[1])
    c.r(6, 9, 20, 9, PIN[3])
    c.r(30, 11, 45, 11, PIN[3])
    c.grid(26, 3, """\
.oooooooooooooooo.
ohhhhhhhhhhhhhhhho
ohrrhbbhrrhbbhrrao
obbhrrhbbhrrhbbhao
ohrrhbbhrrhbbhrrao
oaaaaaaaaaaaaaaaao
.oooooooooooooooo.""", {'o': '#4a2420', 'h': RCK[3], 'r': RCK[1], 'b': '#e8dcc0', 'a': RCK[0]})                                  # a cushion
    W.ring_out(c)
    return c


def rocker():
    """a rocking chair, turned to the room. Ida's blanket over the back of it. Canvas 40 x 54, foot (20, 48)"""
    w, h, F = 40, 54, 48
    c = Cv(w, h)
    for x in (8, 28):                                                                             # the back
        c.r(x, 4, x + 3, 32, PIN[3])
        c.r(x, 4, x, 32, PIN[5])
        c.r(x + 3, 4, x + 3, 32, PIN[1])
        c.r(x, 2, x + 3, 4, PIN[5])
    c.r(12, 5, 27, 9, PIN[4])
    c.r(12, 5, 27, 5, PIN[5])
    c.r(12, 9, 27, 9, PIN[1])
    for x in (13, 18, 23):
        c.r(x, 10, x + 2, 24, PIN[3])
        c.r(x, 10, x, 24, PIN[4])
    for x in range(10, 30):                                                                         # the blanket
        q = (x - 10) % 5
        n = 21 + (0, 1, 1, 0, -1)[q]
        for y in range(4, n):
            k = (y - 4) % 8
            c.px(x, y, (BLU[2] if k < 3 else '#e8dcc0' if k < 5 else BLU[1] if k < 7 else RCK[2]) if q != 4 else (BLU[1] if k < 3 else '#c4b592' if k < 5 else BLU[0] if k < 7 else RCK[1]))
        if x % 2 == 0:
            c.r(x, n, x, n + 1, '#e8dcc0')
    c.r(8, 25, 31, 33, RSH[2])                                                                       # the seat
    c.r(8, 25, 31, 25, RSH[3])
    c.r(8, 33, 31, 35, PIN[2])
    c.r(8, 33, 31, 33, PIN[4])
    c.on(ell(w, h, 20, 28, 9, 3), RCK[2])
    c.on(ell(w, h, 20, 27, 8, 2), RCK[3])
    for x in (4, 32):                                                                             # the arms
        c.r(x, 18, x + 3, 21, PIN[4])
        c.r(x, 18, x + 3, 18, PIN[5])
        c.r(x + 1, 22, x + 2, 34, PIN[2])
        c.r(x, 21, x + 3, 24, PIN[4])
        c.r(x, 24, x + 3, 24, PIN[1])
    for x in (8, 29):
        c.r(x, 35, x + 2, 44, PIN[2])
        c.r(x, 35, x, 44, PIN[4])
    c.r(11, 40, 28, 41, PIN[2])
    for x in (5, 29):                                                                             # the rockers, end on
        c.grid(x, 42, "bh....\nbhh...\n.bhhh.\n..bhhh\n...bbh\n....bb", {'h': PIN[4], 'b': PIN[1]}) if x == 5 else c.grid(x, 42, "....hb\n...hhb\n.hhhb.\nhhhb..\nhbb...\nbb....", {'h': PIN[4], 'b': PIN[1]})
    c.r(9, 47, 30, F, PIN[1])
    c.r(9, 47, 30, 47, PIN[4])
    W.ring_out(c)
    return c


def bigrug():
    """a woven rug, a bought one, with a fringe. Canvas 104 x 62, foot (52, 57)"""
    w, h = 104, 62
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.box(6, 5, 97, 56, RCK[1], '#4a2420')
    c.r(9, 8, 94, 53, '#e0d0ac')
    c.r(11, 10, 92, 51, SAG[1])
    c.r(14, 13, 89, 48, RCK[1])
    k = rect(w, h, 14, 13, 89, 48)
    for (cx, cy) in ((32, 30.5), (52, 30.5), (72, 30.5)):
        d = np.abs(xs - cx) / 1. + np.abs(ys - cy) * 1.
        c.on(k & (d < 13), '#e0d0ac')
        c.on(k & (d < 11), SAG[2])
        c.on(k & (d < 7), MUS[1])
        c.on(k & (d < 4), RCK[0])
    for x in range(12, 92, 6):
        c.r(x, 11, x + 2, 11, MUS[2])
        c.r(x + 1, 50, x + 3, 50, MUS[1])
    c.on(rect(w, h, 6, 5, 97, 56) & ((ys % 2) == 0) & ((xs + ys // 2) % 4 == 0), M(RCK[0], SAG[0], .4))                    # the weave, and the wear of one winter
    for y in range(6, 56, 3):
        c.r(3, y, 5, y, '#d6c6a2')
        c.r(98, y, 100, y, '#bfae8a')
    return c


def wallshelf():
    """two shelves of tins and jars, on the wall. Canvas 34 x 44, foot (17, 40): its foot hangs on the wall's line"""
    w, h = 34, 44
    c = Cv(w, h)
    for y in (18, 36):
        c.r(3, y, 30, y + 2, '#d9b27a')
        c.r(3, y, 30, y, '#f0d3a0')
        c.r(3, y + 2, 30, y + 2, '#8a6040')
        for x in (6, 26):
            c.grid(x, y + 3, "kk\nk.", {'k': IRN[2]})
    J = lambda x, b, k, l, t_, n: (c.r(x, b - n, x + 5, b, k), c.r(x, b - n, x, b, M(k, '#ffffff', .4)), c.r(x + 5, b - n, x + 5, b, M(k, '#1a1a20', .4)), c.r(x, b - n - 2, x + 5, b - n - 1, t_), c.r(x + 1, b - n + 3, x + 4, b - n + 5, l))
    J(4, 17, '#8a3a34', '#f0dcb4', '#c49a64', 9)
    J(11, 17, '#5a7a4a', '#f0dcb4', '#c49a64', 7)
    J(18, 17, '#c8963c', '#f7ead0', '#c49a64', 10)
    J(25, 17, '#4b627c', '#f0dcb4', TIN[1], 8)
    J(5, 35, '#e6dcc4', '#a44a3a', TIN[1], 10)
    J(13, 35, '#e6dcc4', '#4b627c', TIN[1], 8)
    J(21, 35, '#6a4a34', '#f0dcb4', '#c49a64', 7)
    W.ring_out(c)
    return c


def braid():
    """onions, plaited and hung. Canvas 16 x 40, foot (8, 37)"""
    c = Cv(16, 40)
    c.r(7, 1, 8, 8, '#a89470')
    c.grid(5, 4, "g...g.\n.g.gg.\n.gggg.\n..gg..", {'g': '#9a8f4e'})
    ON = {'o': '#5a2e1c', 'h': '#f2c07a', 'b': '#d98f48', 'a': '#ac6230'}
    for (x, y) in ((5, 7), (2, 11), (8, 12), (5, 16), (2, 20), (8, 21), (5, 25), (3, 29), (8, 29)):
        c.grid(x, y, ".ooo.\nohhbo\nohbbo\nobbao\n.ooo.", ON)
    return c


def corner():
    """a sack of flour, a crate of turnips, a pumpkin. Canvas 60 x 50, foot (30, 45)"""
    w, h, F = 60, 50, 45
    c = Cv(w, h)
    t = Cv(w, h)
    k = poly(w, h, [(9, 9), (22, 8), (27, 16), (28, 38), (25, 42), (6, 42), (3, 37), (4, 16)])
    t.on(k, '#cbb48c')
    ys, xs = grid(w, h)
    t.on(k & (xs < 9), '#e2cda6')
    t.on(k & (xs > 22), '#a58c66')
    t.on(k & (ys > 38), '#a58c66')
    t.grid(10, 3, "..hbb...\n.hbbba..\nhbbbbba.\n.kkkkkk.\n..hbba..", {'h': '#e2cda6', 'b': '#cbb48c', 'a': '#a58c66', 'k': '#7a5a34'})
    t.r(9, 22, 21, 31, '#b89c70')
    t.grid(11, 24, "k.k.kk\nkkk.k.\nk.k.kk", {'k': '#7a4a34'})
    for (x, y, n) in ((7, 14, 7), (13, 13, 5), (19, 15, 6), (12, 34, 5)):
        t.r(x, y, x, y + n, '#b39a72')
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)
    t.r(30, 22, 55, 30, PIN[0])
    for (x, y) in ((31, 18), (39, 17), (47, 18), (35, 21), (43, 21)):
        t.grid(x, y, "..g.g..\n...g...\n..ppp..\n.phppq.\n.wwwwq.\n.wwwww.\n..www..", {'g': '#5f8a44', 'p': '#a85a7a', 'h': '#cf86a0', 'q': '#7a3a58', 'w': '#f0e6d6'})
    for y in (27, 33, 39):
        t.r(29, y, 56, y + 4, PIN[3])
        t.r(29, y, 56, y, PIN[5] if y == 27 else PIN[4])
        t.r(29, y + 4, 56, y + 4, PIN[1])
    for x in (29, 53):
        t.r(x, 26, x + 3, F - 1, PIN[4])
        t.r(x + 3, 26, x + 3, F - 1, PIN[1])
    W.ring_out(t)
    c.over(t)
    return c


STO = ['#2f2c36', '#4c4a54', '#6a6870', '#8a8788', '#aaa69e', '#cbc6b6']


def hearth(lit=False):
    """Nell's hearth, out of the field's own stones, on the spot where his stove stood. Two stockings' nails in the beam. Canvas 66 x 126, foot (33, 121)"""
    w, h, F = 66, 126, 121
    c = Cv(w, h)
    ys, xs = grid(w, h)
    body = rect(w, h, 16, 1, 49, 56) | rect(w, h, 8, 56, 57, F)
    c.on(body, STO[1])
    rng = np.random.default_rng(77)
    y, r = 1, 0
    while y < F:                                                                                   # fieldstone, no two the same
        n = (9, 8, 10, 7, 9, 11, 8)[r % 7]
        a, z = (16, 49) if y < 56 else (8, 57)
        x = a - int(rng.integers(0, 7))
        while x <= z:
            L = int(rng.integers(8, 16))
            k = rect(w, h, max(a, x), y, min(z, x + L - 2), min(F, y + n - 2)) & body
            for (u, v) in ((x, y), (x + L - 2, y), (x, y + n - 2), (x + L - 2, y + n - 2)):                                     # a corner off each
                if 0 <= u < w and 0 <= v < h:
                    k[v, u] = False
            q = int(rng.integers(0, 5))
            K = (STO[3], STO[2], M(STO[3], '#8a7258', .45), STO[4], M(STO[2], '#5a6a72', .4))[q]
            c.on(k, K)
            c.on(k & (np.roll(k, 1, 0) == 0), M(K, STO[5], .45))
            c.on(k & (np.roll(k, 1, 1) == 0), M(K, STO[5], .3))
            c.on(k & (np.roll(k, -1, 0) == 0), M(K, STO[0], .35))
            x += L
        y += n
        r += 1
    own = np.unique(c.a[body][:, :3], axis=0).astype(int)
    k = rect(w, h, 46, 1, 49, 55) | rect(w, h, 54, 62, 57, F)
    shades(c, k, .74, '#241f30')
    v = c.a[k][:, :3].astype(int)
    c.a[k, :3] = own[((v[:, None] - own[None]) ** 2).sum(-1).argmin(1)]
    # the beam
    c.r(6, 52, 59, 60, PIN[2])
    c.r(6, 52, 59, 53, PIN[4])
    c.r(6, 52, 59, 52, PIN[5])
    c.r(6, 60, 59, 60, PIN[0])
    for (x, y, n) in ((9, 56, 12), (30, 57, 9), (45, 55, 11)):
        c.r(x, y, x + n, y, PIN[1])
    for x in (18, 47):
        c.px(x, 57, IRN[4])
        c.px(x, 58, IRN[1])
    shades(c, rect(w, h, 8, 61, 57, 63), .6, '#1a1420')
    c.grid(17, 42, "..oo...\n.ohho..\n.oyyo..\nohyyyo.\nohyyyo.\n.oooo..\n..ob...\n.obbbo.\nobbbbbo\nooooooo", {'o': IRN[0], 'h': '#eef4ee', 'y': '#c6d6cf' if not lit else '#ffd873', 'b': BRS[2]})                               # a small lamp
    c.grid(38, 43, ".ooooooo.\nohhhhhhho\nohpppphho\nohpffphho\nohpffphho\nohppppkho\nohhhhkkho\nohhhhhhho\n.ooooooo.", {'o': PIN[0], 'h': '#b48640', 'p': '#e8dcc0', 'f': '#6a5a48', 'k': '#8a6330'})                           # Grandpa, in a frame
    # the fireplace: an arch, black inside
    op = rect(w, h, 16, 76, 49, 114) | ell(w, h, 32.5, 77, 17, 9)
    c.on(op & (ys > 66), OUT)
    in_ = rect(w, h, 18, 78, 47, 113) | ell(w, h, 32.5, 78, 15, 8)
    c.on(in_, '#1c1418')
    c.on(in_ & (ys > 92), '#2a1c1c' if not lit else '#5a2a1c')
    if lit:
        c.on(in_ & (ys > 100) & (np.abs(xs - 32) < 14), '#8a3a20')
    for x in range(17, 49, 5):                                                                        # its arch of brick
        y = 68 + int(round(((x - 32) / 9.) ** 2))
        c.box(x, y - 2, x + 4, y + 5, '#a05a44' if x % 2 else '#8d4f43', '#4a2a24')
        c.r(x + 1, y - 1, x + 3, y - 1, '#c07c60')
    c.grid(20, 98, """\
...oooooooooooooooo......
..okbbbbbbbbbbbbbbhoo....
.ookkkkkkkkkkkkkkkhreo...
oohhbbbbbbbbbbbbbbbooooo.
oerkkkkkkkkkkkkkkkkkkhreo
.oooooooooooooooooooooooo""", {'o': '#140f12', 'k': '#4a3228', 'b': '#6b4a38', 'h': '#8f6a4e', 'e': '#d6ac74', 'r': '#b08050'})
    for x in (19, 45):
        c.r(x, 93, x + 1, 110, IRN[2])
        c.px(x, 92, BRS[2])
        c.px(x + 1, 92, BRS[2])
        c.px(x, 93, IRN[4])
    if lit:
        c.grid(21, 81, """\
...........h...........
..........hh....r......
.....r....yyh...r......
.....r...hyyy..rr......
....rr...yyyy..byr.....
....bbr.hyyyyh.byb..r..
...rybb.yyhhyy.yyb.rr..
...ryyb.yhhhhyyyyb.rb..
..rbyybyyhhhhyyhyybrb..
..rbyyyyhhhhhhyhhyybbr.
..rbyhyyhhhhhhhhhyyybr.
.rbyyhhhhhhhhhhhhhyybb.
.rbyhhhhhhhhhhhhhhhyyb.
.rbyyhhhhhhhhhhhhhyybb.
..rbyyyhhhhhhhhhyyyybr.
..rrbbyyyyyyyyyyyybbr..
...rrbbbbbbbbbbbbbrr...""", {'r': '#c8442a', 'b': '#f0842e', 'y': '#ffc04a', 'h': '#fff0b4'})
        for (x, y) in ((24, 104), (31, 103), (38, 104), (28, 107), (40, 108)):
            c.r(x, y, x + 3, y, '#ffb04a')
    # the hearthstone: slate, and set level
    c.r(5, 114, 60, F, STO[2])
    c.r(5, 114, 60, 114, STO[5])
    c.r(5, 115, 60, 116, STO[3] if not lit else '#a87a58')
    c.r(5, F - 1, 60, F, STO[1])
    c.r(24, 115, 24, F - 1, STO[1])
    c.r(44, 115, 44, F - 1, STO[1])
    c.grid(51, 88, "...b...\n...b...\n...b.p.\n...b.p.\n...b.p.\n...b.p.\n...b.p.\n..bb.p.\n.sss.p.\n.sss.p.\nsssspp.\nsssspp.", {'b': PIN[3], 's': '#c49a64', 'p': IRN[3]})
    W.ring_out(c)
    return c


def hatch():
    """the way down to the cellar, once Nell has dug one: four boards in a frame, two strap hinges, a ring. Flat. Canvas 46 x 32, foot (23, 28)"""
    w, h = 46, 32
    c = Cv(w, h)
    c.box(1, 2, 44, 29, TIM[2])
    c.r(2, 3, 43, 3, TIM[4])
    c.r(2, 4, 2, 28, TIM[3])
    c.r(43, 4, 43, 28, TIM[1])
    c.r(2, 28, 43, 28, TIM[1])
    c.r(4, 5, 41, 26, OUT)
    for k, (a, b) in enumerate(((5, 9), (11, 15), (17, 20), (22, 25))):
        c.r(5, a, 40, b, FLR[3 if k % 2 else 4])
        c.r(5, a, 40, a, FLR[5 if k % 2 == 0 else 4])
        c.r(5, b, 40, b, FLR[2])
    for (x, y, n) in ((17, 7, 9), (28, 13, 8), (15, 18, 7), (24, 24, 10), (31, 8, 6)):
        c.r(x, y, x + n, y, FLR[2])
    for y in (8, 21):                                                                         # the hinges
        c.r(5, y, 14, y + 1, IRN[1])
        c.r(5, y, 13, y, IRN[3])
        c.px(15, y, IRN[1])
        for x in (7, 11):
            c.px(x, y + 1, IRN[4])
    c.grid(33, 12, """\
.kkkk.
klhhdk
kh..dk
kh..dk
kddddk
.kkkk.""", {'k': IRN[0], 'l': IRN[4], 'h': IRN[3], 'd': IRN[2]})
    return c


FEET = {'bed': (23, 83), 'table': (31, 47), 'cup': (31, 47), 'book': (31, 47), 'book_open': (31, 47), 'chair_S': (15, 41), 'chair_W': (15, 41), 'chair_N': (15, 41), 'chair_E': (15, 41), 'stove': (22, 125), 'stove_lit': (22, 125), 'washstand': (20, 53), 'bowl': (9, 9),
        'counter': (37, 60), 'dresser': (19, 85), 'worktable': (42, 56), 'bench': (26, 29), 'rocker': (20, 48), 'bigrug': (52, 57), 'wallshelf': (17, 75), 'braid': (8, 72), 'corner': (30, 45), 'hearth': (33, 121), 'hearth_lit': (33, 121),
        'bucket': (13, 20), 'rug': (31, 27), 'woodbox': (21, 37), 'cans': (28, 46), 'mirror': (14, 67), 'mirror_bare': (14, 67), 'hatch': (23, 28)}
MAKE = {'bed': bed, 'table': table, 'cup': cup, 'book': book, 'book_open': lambda: book(True), 'chair_S': lambda: chair('S'), 'chair_W': lambda: chair('W'), 'chair_N': lambda: chair('N'), 'chair_E': lambda: chair('E'), 'stove': stove, 'stove_lit': lambda: stove(True),
        'washstand': washstand, 'bowl': bowl, 'bucket': bucket, 'rug': rug, 'woodbox': woodbox, 'cans': cans, 'mirror': mirror, 'mirror_bare': lambda: mirror(False),
        'counter': counter, 'dresser': dresser, 'worktable': worktable, 'bench': bench, 'rocker': rocker, 'bigrug': bigrug, 'wallshelf': wallshelf, 'braid': braid, 'corner': corner, 'hearth': hearth, 'hearth_lit': lambda: hearth(True), 'hatch': hatch}
FLAT = ('hatch', 'rug', 'mirror', 'mirror_bare', 'bigrug', 'wallshelf', 'braid')
# (picture, x, z) in paces from the floor's top left corner. The mirror hangs, and its z is the wall's (night3.js looks for it there); the cup and the book lie on the table
OLD = [('bed', 1.4, 2.4), ('washstand', 4.08, .62), ('bowl', 4.64, .93), ('stove', 5.36, .95), ('rug', 5.0, 2.05), ('table', 4.2, 3.7), ('book', 4.2, 3.71), ('cup', 4.2, 3.71), ('chair_W', 5.5, 3.75), ('woodbox', 5.45, 5.35), ('cans', .95, 5.45)]
PLACE = {0: OLD + [('mirror', .45, -.45), ('bucket', 3.7, 2.3)], 1: OLD + [('mirror_bare', .45, -.45), ('chair_E', 2.95, 3.75)]}
MEN = [('mirror_bare', .45, -.45), ('chair_E', 2.95, 3.75)]
BIG = [('bed', 1.4, 2.4), ('washstand', 4.08, .62), ('table', 4.2, 3.7), ('book', 4.2, 3.71), ('cup', 4.2, 3.71), ('chair_W', 5.5, 3.75), ('cans', .95, 5.45), ('bowl', 8.63, .93), ('stove', 9.35, .95), ('bench', 7.22, .62), ('dresser', 8.35, .5), ('counter', 10.86, .95), ('wallshelf', 11.45, -.45),
       ('braid', 6.42, -.45), ('worktable', 9.45, 3.75), ('bigrug', 7.3, 5.4), ('rocker', 6.95, 4.65), ('woodbox', 11.4, 2.35), ('corner', 11.0, 5.45)]
PLACE[3] = BIG + MEN + [('rug', 5.0, 2.2)]
PLACE[4] = [q for q in BIG if q[0] not in ('braid', 'bench', 'woodbox')] + MEN + [('rug', 5.85, 2.2), ('hearth', 5.87, .85), ('woodbox', 7.31, .7), ('bench', 11.2, 2.3)]
