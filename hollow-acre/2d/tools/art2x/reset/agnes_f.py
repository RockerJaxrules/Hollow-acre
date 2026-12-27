"""agnes_f.py: Agnes's house from inside. A kitchen in butter yellow with a table laid for two, a corner to sit in, and at the back Ruth's room: papered, polished, the bed
made. Agnes sleeps on the settle outside its door. One thing only she has: a doorframe with a girl's height penciled up it, and the pencil stops at nine.

1 art px = 1 game px, 32 px a pace. The house is 12 paces by 7; its picture is 408 x 336, the floor's top left corner at (12, 100). Two walls inside it are cut low, so you
can see over them. Light from the upper left. Every shape is typed here.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import cabin_f as C

Cv, M, OUT, nz, grid, rect, ell, shades = C.Cv, C.M, C.OUT, C.nz, C.grid, C.rect, C.ell, C.shades
IRN, BRS, TIN, W, TIM, SKY = C.IRN, C.BRS, C.TIN, C.W, C.TIM, C.SKY
BUT = ['#a8834a', '#c9a565', '#dcbd7d', '#e8cf97', '#f2e0b4']                                 # the kitchen's paper
TEA = ['#1e4448', '#2f6264', '#43807e', '#63a09a', '#94c2b8']                                 # the paint on her door, and on everything else she's painted
WHT = ['#8c8478', '#b4aa98', '#d2c8b4', '#e8e0cc', '#f8f2e2']                                 # white boards, washed every Monday
BLP = ['#76889a', '#8d9fae', '#a5b5bf', '#b8c6cb', '#ccd6d6']                                 # Ruth's paper
HNB = ['#4a2a1a', '#74452a', '#96603a', '#b27a4c', '#ca9764', '#e4bb88']                       # Ruth's floor, polished on her knees
PLB = ['#3f2a20', '#5e4030', '#775441', '#8b6650', '#a07a62']                                 # the same boards, walked on
LNO = ['#55615c', '#76837a', '#8f9484', '#a39a80', '#b8ae94']                                 # linoleum
WOD = ['#3a2018', '#5a3422', '#7c4c30', '#a06a42', '#c08c5c', '#deb482']
CRM = ['#a89470', '#cdbb94', '#e2d3b0', '#f3e9cf', '#fdf8e8']
RED, BLU, MUS, SGE, PLU, ROS = ['#6e2424', '#a23a30', '#cc6048'], ['#2c4258', '#466784', '#7396ae'], ['#8a5f1e', '#c08a30', '#e3b858'], ['#40543a', '#66804f', '#93a870'], ['#4a2c48', '#724868', '#9a7090'], ['#7a3a48', '#b0626c', '#d8939a']
FLM = ('#fff6d0', '#ffd66c', '#f09a34')
X0, Y0, W_, H_ = 12, 100, 408, 336
WP, DP, DOOR, WIN = 12, 7, 4, (2.5, 7.6)
PX, PZ = 5.6, 3.55                                                                          # the cut walls: one runs back from here, one runs right
GAP = (6.02, 7.3)                                                                           # her door
WALLS = [(5.44, 0, 5.8, 3.75), (5.44, 3.4, 6.14, 3.9), (7.18, 3.4, 12, 3.9), (5.44, 5.9, 5.8, 7)]


def px_(p):
    return X0 + int(round(p * 32))


def flame(c, x, y):
    c.grid(x - 1, y - 5, ".a.\n.a.\nbab\nbab\ncbc", {'a': FLM[0], 'b': FLM[1], 'c': FLM[2]})


def shell(night=False):
    w, h = W_, H_
    c = Cv(w, h)
    ys, xs = grid(w, h)
    x1, y1 = w - 13, 323
    rng = np.random.default_rng(17)
    fl = rect(w, h, X0, Y0, x1, y1)
    wx = px_(PX)
    # ---- the kitchen's linoleum: squares, rubbed through between the table, the stove and the door
    kit = fl & (xs < wx)
    c.on(kit, LNO[2])
    for j, y in enumerate(range(Y0, y1 + 1, 14)):
        for i, x in enumerate(range(X0 - 8, wx, 18)):
            k = rect(w, h, x, y, x + 17, y + 13) & kit
            a = (i + j) % 2
            c.on(k, LNO[1] if a else LNO[3])
            c.on(k & (ys == y), M(LNO[1] if a else LNO[3], '#ffffff', .12))
            c.on(k & (xs == x), M(LNO[1] if a else LNO[3], '#ffffff', .08))
            c.on(k & ((ys == y + 13) | (xs == x + 17)), LNO[0] if a else M(LNO[3], LNO[0], .45))
            for _ in range(2):
                u, v = x + int(rng.integers(2, 14)), y + int(rng.integers(2, 12))
                c.on(rect(w, h, u, v, u + int(rng.integers(1, 4)), v) & k, M(LNO[1] if a else LNO[3], LNO[0], .3))
    walk = np.full((h, w), 99.)
    for L in (((4, 7), (3.9, 5.4), (3.2, 2.4), (1.2, 1.5)), ((3.4, 2.4), (4.6, 1.2)), ((4, 5.2), (6.4, 5.2), (6.66, 3.4), (6.7, 2.2))):
        for (a, b), (e, f) in zip(L, L[1:]):
            ax, ay, bx, by = X0 + a * 32, Y0 + b * 32, X0 + e * 32, Y0 + f * 32
            u = np.clip(((xs - ax) * (bx - ax) + (ys - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            walk = np.minimum(walk, np.hypot(xs - ax - u * (bx - ax), ys - ay - u * (by - ay)))
    wr = kit & (walk + 3 * np.sin(xs / 5.) + 2 * np.sin(ys / 3.) < 10) & ((xs * 7 + ys * 13) % 11 < 8)
    f = c.a[..., :3].astype(float)
    c.a[wr, :3] = (f[wr] * .7 + np.array([196, 184, 152]) * .3).astype(np.uint8)
    # ---- the boards, the other side of the brass strip
    rt = fl & (xs >= wx)
    y, i = Y0, 0
    while y <= y1:
        K = HNB if y < px_(0) - X0 + Y0 + PZ * 32 else PLB
        n = (11, 12, 10, 12, 11)[i % 5]
        x = wx - int(rng.integers(0, 60))
        while x <= x1:
            L = int(rng.integers(56, 118))
            k = rect(w, h, max(wx, x), y, min(x1, x + L - 1), min(y1, y + n - 1))
            c.on(k, (K[3], M(K[2], K[3], .5), M(K[3], K[4], .35))[int(rng.integers(0, 3))])
            c.on(k & (ys == y), M(K[3], K[4], .7))
            for _ in range(3):
                a, b = x + int(rng.integers(4, L - 16)), y + int(rng.integers(2, n - 2))
                c.on(rect(w, h, a, b, a + int(rng.integers(6, 20)), b) & k, M(K[2], K[3], .35))
            if wx < x <= x1:
                c.on(rect(w, h, x, y, x, y + n - 1) & fl, K[1])
            x += L
        c.on(rect(w, h, wx, y + n - 1, x1, y + n - 1) & fl, K[1])
        y += n
        i += 1
    c.r(wx, px_(PZ) - X0 + Y0, wx, y1, BRS[2])
    c.r(wx + 1, px_(PZ) - X0 + Y0, wx + 1, y1, OUT)
    if not night:                                                                                    # the sun, through both windows; hers has the polish to lie on
        for q, s in ((WIN[0], .28), (WIN[1], .42)):
            cx = px_(q)
            for (u, v) in ((cx - 14, cx - 2), (cx + 1, cx + 13)):
                for (a, b) in ((106, 126), (129, 152)):
                    k = (ys >= a) & (ys < b) & (xs >= u + (ys - 100) * .78) & (xs < v + (ys - 100) * .78) & fl
                    f = c.a[..., :3].astype(float)
                    c.a[k, :3] = np.clip(f[k] * (1 - s) + np.array([255, 232, 172]) * s + 4, 0, 255).astype(np.uint8)
    # ---- the kitchen wall: butter yellow, a sprig in rows; boards under it in her teal
    zl, zr = wx - 5, wx + 5
    c.r(X0, 8, zl, 63, BUT[3])
    for j, y in enumerate(range(14, 64, 12)):
        for x in range(X0 + 6 + (j % 2) * 9, zl - 3, 18):
            c.grid(x - 2, y - 2, ".r.\nryr\n.r.\n.g.\ngg.", {'r': ROS[1], 'y': BUT[4], 'g': SGE[1]}, rect(w, h, X0, 8, zl, 63))
    for x in range(X0 + 15, zl, 18):
        c.r(x, 8, x, 63, BUT[4])
        c.r(x + 1, 8, x + 1, 63, BUT[2])
    c.r(X0, 8, zl, 12, BUT[1])
    c.r(X0, 13, zl, 15, BUT[2])
    c.r(X0, 64, zl, 93, TEA[2])
    for i, x in enumerate(range(X0, zl + 1, 8)):
        c.r(x, 68, x, 93, TEA[1])
        c.r(x + 1, 68, x + 1, 93, TEA[3])
    # ---- Ruth's: blue-gray, with rosebuds, and white boards
    c.r(zr, 8, x1, 63, BLP[3])
    for x in range(zr + 9, x1, 16):
        c.r(x, 8, x + 1, 63, BLP[4])
        c.r(x + 2, 8, x + 2, 63, BLP[2])
    for j, y in enumerate(range(15, 64, 11)):
        for x in range(zr + 2 + (j % 2) * 8, x1 - 2, 16):
            c.grid(x - 1, y - 2, ".r.\nrRr\n.g.\ng..", {'r': ROS[1], 'R': ROS[2], 'g': SGE[1]}, rect(w, h, zr, 8, x1, 63))
    c.r(zr, 8, x1, 12, BLP[1])
    c.r(zr, 13, x1, 15, BLP[2])
    c.r(zr, 64, x1, 93, WHT[3])
    for x in range(zr + 3, x1 + 1, 8):
        c.r(x, 68, x, 93, WHT[1])
        c.r(x + 1, 68, x + 1, 93, WHT[4])
    for (a, z, K) in ((X0, zl, TEA), (zr, x1, WHT)):
        c.r(a, 63, z, 66, K[3])
        c.r(a, 63, z, 63, K[4])
        c.r(a, 66, z, 66, K[0])
        c.r(a, 94, z, 98, K[2] if K is WHT else K[1])
        c.r(a, 94, z, 94, K[4] if K is WHT else K[3])
        c.r(a, 98, z, 98, K[1] if K is WHT else K[0])
    c.r(X0, 99, x1, 99, OUT)
    # ---- windows
    for q, F in ((WIN[0], TEA), (WIN[1], WHT)):
        cx = px_(q)
        C.window(c, cx, F, night)
        shades(c, rect(w, h, cx + 19, 20, cx + 21, 60) | rect(w, h, cx - 18, 66, cx + 23, 67), .74, '#3a2420')
    cx = px_(WIN[0])                                                                                  # a short check curtain across the kitchen's lower half
    c.r(cx - 16, 38, cx + 15, 38, BRS[2])
    for x in range(cx - 15, cx + 15):
        d = 55 - (1 if (x - cx) % 6 in (0, 5) else 0)
        for y in range(39, d + 1):
            a, b = ((x - cx) // 3) % 2, ((y - 39) // 3) % 2
            c.px(x, y, ('#fbf4e2', '#e8a89c', '#e8a89c', '#c45a4c')[a + b + (1 if a and b else 0)] if a + b < 2 else '#c45a4c')
    # her lamp, on the sill, lit for somebody
    x = cx - 7
    c.grid(x - 4, 43, """\
...kkk...
..k...k..
..kbbbk..
.kbbbbbk.
.kvvvvvk.
.kvGyvvk.
.kvGyvvk.
.kvGyvvk.
.kvvyvvk.
.kbbbbbk.
.kbhbbbk.
kbbbbbbbk
kkkkkkkkk
.........
.........
.........
.........
.........""", {'k': OUT, 'b': BRS[2], 'h': BRS[3], 'v': FLM[1] if night else '#a8bcbc', 'G': FLM[0] if night else '#e4f0ec', 'y': '#fffbe6' if night else CRM[2]})
    c.grid(cx + 4, 47, """\
..r.r...
.rRrRr..
.grrrg..
gGgGgGg.
.gGgGg..
.oooooo.
.ohbbao.
..obbao.
..oooo..""", {'r': ROS[1], 'R': ROS[2], 'g': SGE[1], 'G': SGE[0], 'o': '#4a2018', 'h': '#d8875c', 'b': '#b4603c', 'a': '#8a442c'})
    # ---- the calendar, with every day of every month crossed but one
    a = px_(.5)
    c.box(a - 8, 20, a + 9, 48, CRM[3], BUT[0])
    c.r(a - 7, 21, a + 8, 30, BLU[2])
    c.on(ell(w, h, a + 4, 25, 2, 2), MUS[2])
    c.on(rect(w, h, a - 7, 28, a + 8, 30), SGE[1])
    for y in range(33, 47, 3):
        for x in range(a - 5, a + 8, 3):
            c.px(x, y, IRN[2])
            c.px(x + 1, y + 1, IRN[2] if (x + y) % 2 else RED[1])
    c.box(a - 1, 39, a + 3, 43, CRM[4], RED[1])
    # ---- the wall between, where it meets the back
    c.r(zl + 1, 8, zr - 1, 99, OUT)
    c.r(zl + 2, 8, zr - 2, 99, TIM[2])
    c.r(zl + 2, 8, zl + 3, 99, TIM[4])
    c.r(zr - 3, 8, zr - 2, 99, TIM[1])
    # ---- and cut low: laths and plaster, seen from over it
    top = Y0
    zy = Y0 + int(PZ * 32)
    c.r(zl, top, zr, zy + 5, OUT)
    c.r(zl + 1, top, zr - 1, zy + 4, TIM[2])
    c.r(zl + 1, top, zl + 2, zy + 4, TIM[4])
    c.r(zr - 2, top, zr - 1, zy + 4, TIM[1])
    for y in range(top + 9, zy, 26):
        c.r(wx, y, wx, y + 13, TIM[1])
    for (a, z) in ((zl, px_(GAP[0])), (px_(GAP[1]), x1)):                                              # its top, and a white face high enough to be a wall
        e = z - (0 if z == x1 else 1)
        c.r(a, zy - 15, z, zy + 12, OUT)
        c.r(a + 1, zy - 14, e, zy - 7, TIM[2])
        c.r(a + 1, zy - 14, e, zy - 13, TIM[4])
        c.r(a + 1, zy - 7, e, zy - 7, TIM[1])
        c.r(a + 1, zy - 5, e, zy + 11, WHT[2])
        c.r(a + 1, zy - 5, e, zy - 4, WHT[4])
        c.r(a + 1, zy - 3, e, zy - 3, WHT[0])
        for x in range(a + 8, z - 2, 8):
            c.r(x, zy - 2, x, zy + 7, WHT[1])
            c.r(x + 1, zy - 2, x + 1, zy + 7, WHT[3])
        c.r(a + 1, zy + 8, e, zy + 11, WHT[1])
        c.r(a + 1, zy + 8, e, zy + 8, WHT[3])
        for x in range(a + 12, z - 14, 34):
            c.r(x, zy - 10, x + 14, zy - 10, TIM[1])
    c.r(zl + 1, zy - 14, zr - 1, zy - 13, TIM[2])
    c.r(px_(GAP[0]) + 1, zy - 5, px_(GAP[1]) - 1, zy + 11, M(HNB[2], HNB[3], .4))                       # the sill of her door, worn on one side only
    c.r(px_(GAP[0]) + 1, zy - 5, px_(GAP[1]) - 1, zy - 5, HNB[4])
    c.r(px_(GAP[0]) + 1, zy + 11, px_(GAP[1]) - 1, zy + 11, HNB[0])
    c.r(px_(GAP[0]) + 6, zy, px_(GAP[1]) - 10, zy + 5, HNB[4])
    # ---- the same wall again on this side of the opening, down to the front
    q = Y0 + int(5.9 * 32)
    c.r(zl, q - 15, zr, y1 + 1, OUT)
    c.r(zl + 1, q - 14, zr - 1, y1, TIM[2])
    c.r(zl + 1, q - 14, zl + 2, y1, TIM[4])
    c.r(zr - 2, q - 14, zr - 1, y1, TIM[1])
    c.r(zl + 1, q - 14, zr - 1, q - 13, TIM[4])
    for y in range(q - 4, y1 - 8, 22):
        c.r(wx, y, wx, y + 12, TIM[1])
    # ---- the beam, the side walls and the wall nearest us
    T_ = TIM
    c.r(0, 0, w - 1, 7, T_[2])
    c.r(0, 0, w - 1, 1, T_[1])
    c.r(0, 6, w - 1, 6, T_[4])
    c.r(0, 7, w - 1, 7, OUT)
    for x in range(9, w, 41):
        c.r(x, 3, min(w - 1, x + 17), 3, T_[1])
    for (a, z, q) in ((0, 11, 11), (w - 12, w - 1, w - 12)):
        c.r(a, 0, z, h - 1, T_[1])
        c.r(a + 3, 3, a + 8, h - 1, T_[2])
        c.r(a + 3, 3, a + 3, h - 1, T_[3])
        c.r(q, 7, q, h - 1, OUT)
        for y in range(23, h, 53):
            c.r(a + 5, y, a + 5, min(h - 1, y + 21), T_[1])
    c.r(0, 324, w - 1, h - 1, T_[1])
    c.r(0, 324, w - 1, 324, OUT)
    c.r(0, 325, w - 1, 327, T_[3])
    c.r(0, 325, w - 1, 325, T_[4])
    d = px_(DOOR)
    c.r(d - 22, 324, d + 21, h - 1, OUT)
    c.r(d - 21, 324, d + 20, h - 1, LNO[2])
    c.r(d - 21, 324, d + 20, 326, LNO[4])
    c.r(d - 21, 331, d + 20, h - 1, LNO[1])
    return c


# ---------------------------------------------------------------- the kitchen
def stove(lit=False):
    """her range: cream enamel, green edges, a pot of soup that's been on since the morning, and the kettle. Canvas 56 x 128, foot (28, 122)"""
    w, h, F = 56, 128, 122
    c = Cv(w, h)
    c.box(33, 4, 40, 66, IRN[2])                                                                       # the pipe
    c.r(34, 5, 35, 65, IRN[4])
    c.r(39, 5, 39, 65, IRN[1])
    for y in (22, 48):
        c.box(32, y, 41, y + 3, IRN[3])
    for x in (7, 45):                                                                                  # feet
        c.box(x, F - 6, x + 4, F, IRN[1])
    c.box(4, 76, 51, F - 5, CRM[2])
    c.r(5, 77, 50, 77, CRM[4])
    c.r(5, 77, 6, F - 6, CRM[3])
    c.r(49, 78, 50, F - 6, CRM[1])
    c.r(5, F - 8, 50, F - 6, SGE[1])
    c.r(5, F - 8, 50, F - 8, SGE[2])
    c.box(2, 68, 53, 75, IRN[2])                                                                        # the hob
    c.r(3, 69, 52, 69, IRN[4])
    c.r(3, 74, 52, 74, IRN[1])
    c.box(2, 60, 5, 68, CRM[2])
    c.box(2, 56, 53, 60, CRM[3])                                                                        # a plate shelf over the back
    c.r(3, 57, 52, 57, CRM[4])
    c.r(4, 59, 51, 59, CRM[1])
    c.box(50, 60, 53, 68, CRM[2])
    c.box(9, 81, 27, 95, CRM[3], CRM[0])                                                                # oven door
    c.r(10, 94, 26, 94, CRM[1])
    c.r(12, 84, 24, 84, IRN[3])
    c.r(12, 85, 24, 85, IRN[1])
    c.on(ell(w, h, 18, 89.5, 3, 2.6), SGE[1])
    c.box(31, 81, 46, 95, IRN[1])                                                                       # the firebox
    for x in range(33, 46, 3):
        c.r(x, 84, x + 1, 92, (FLM[2] if lit else IRN[0]))
        c.r(x, 87, x + 1, 90, (FLM[1] if lit else IRN[0]))
    c.r(32, 82, 45, 82, IRN[3])
    c.box(9, 99, 46, 109, CRM[3], CRM[0])
    c.r(10, 108, 45, 108, CRM[1])
    c.r(22, 103, 33, 103, IRN[3])
    c.r(22, 104, 33, 104, IRN[1])
    # the pot, in blue enamel, with its lid tipped for the steam
    c.box(6, 56, 26, 70, BLU[1])
    c.r(7, 57, 9, 69, BLU[2])
    c.r(23, 58, 25, 69, BLU[0])
    for (x, y) in ((12, 62), (17, 65), (20, 60), (14, 67), (10, 65)):
        c.px(x, y, '#c4d4dc')
    c.box(3, 60, 6, 63, BLU[0])
    c.box(26, 60, 29, 63, BLU[0])
    c.box(5, 52, 27, 56, BLU[2])
    c.r(6, 53, 26, 53, '#a8c4d4')
    c.box(14, 49, 18, 52, OUT)
    c.r(24, 47, 27, 51, WOD[4])
    c.r(26, 43, 29, 48, WOD[4])
    c.r(24, 47, 24, 51, WOD[2])
    # the kettle
    c.grid(33, 53, """\
.....kkkk......
....k....k.....
...k......k....
...k..kk..k....
....kkkkkk.....
...khhtttak....
..khtttttakkk..
..khtttttaktak.
.khttttttakkk..
.khttttttaak...
.khttttttaak...
.kttttttaaak...
.kktttttaakk...
..kkkkkkkkk....""", {'k': OUT, 'h': '#f4f6f2', 't': TIN[2], 'a': TIN[1]})
    # a cloth over the rail
    c.r(11, 84, 19, 84, CRM[4])
    c.box(12, 84, 20, 98, CRM[4], CRM[0])
    c.r(13, 90, 19, 91, RED[2])
    c.r(13, 94, 19, 95, RED[2])
    c.r(15, 85, 15, 97, CRM[2])
    W.ring_out(c)
    return c


def sink():
    """the stone sink under the window, a pump, a curtain on a string where the doors would be. Canvas 66 x 60, foot (33, 54)"""
    w, h, F = 66, 60, 54
    c = Cv(w, h)
    c.box(5, 26, 60, F, WHT[3])
    for i, x in enumerate(range(6, 60, 3)):                                                              # the skirt
        c.r(x, 30, x + 2, F - 2, ('#c45a4c', '#fbf4e2', '#e8a89c')[i % 3])
        c.r(x, 30, x, F - 2, ('#9c4238', '#ddd0b8', '#cc8478')[i % 3])
    for y in range(33, F - 2, 6):
        for i, x in enumerate(range(6, 60, 3)):
            if i % 3 != 1:
                c.r(x, y, x + 2, y + 1, '#fbf4e2' if i % 3 == 2 else '#e8a89c')
    c.r(6, F - 1, 59, F - 1, OUT)
    c.box(2, 18, 63, 28, WOD[3])
    c.r(3, 19, 62, 19, WOD[5])
    c.r(3, 27, 62, 27, WOD[1])
    c.box(15, 18, 43, 31, '#cfd2cc')
    c.r(16, 19, 42, 19, '#f0f2ec')
    c.r(18, 21, 40, 24, '#8d9a9c')
    c.r(18, 21, 40, 21, '#6a7678')
    c.r(20, 23, 34, 23, '#b8cace')
    c.r(16, 29, 42, 30, '#a8aca6')
    c.grid(37, 3, """\
...kkkk...
..kiiihk..
kkkikkikk.
kiik..kk..
kik...kik.
kik...kik.
kkk..kiik.
.....kiihk
.....kiihk
.....kiihk
.....kiihk
.....kiihk
.....kiihk
.....kiihk
....kiiiihk
....kkkkkkk""", {'k': OUT, 'i': IRN[2], 'h': IRN[4]})
    c.r(47, 2, 55, 3, OUT)
    c.r(48, 2, 54, 2, IRN[3])
    c.box(50, 15, 58, 21, SGE[2])                                                                       # a bar of soap, a brush, two beets
    c.r(51, 16, 57, 16, '#c4d4a0')
    c.on(ell(w, h, 8, 18, 4, 3.5), OUT)
    c.on(ell(w, h, 8, 18, 3, 2.5), PLU[1])
    c.px(7, 17, PLU[2])
    c.grid(5, 9, "g..g.\n.gg.g\n.gGg.\n..G..\n..G..\n..G..", {'g': SGE[1], 'G': SGE[2]})
    W.ring_out(c)
    return c


def dresser():
    """the dresser: six willow plates, and hooks with cups on them, all but one. Canvas 70 x 104, foot (35, 98)"""
    w, h, F = 70, 104, 98
    c = Cv(w, h)
    c.box(6, 8, 63, 60, TEA[1])                                                                        # the rack
    c.r(9, 11, 60, 59, TEA[0])
    c.box(3, 4, 66, 9, CRM[3])
    c.r(4, 5, 65, 5, CRM[4])
    c.r(4, 8, 65, 8, CRM[1])
    for x in (6, 60):
        c.box(x, 9, x + 3, 60, CRM[2])
        c.r(x + 1, 10, x + 1, 59, CRM[4])
    for y in (28, 46):
        c.box(6, y, 63, y + 2, CRM[2])
        c.r(7, y, 62, y, CRM[4])
    for (y, xs_) in ((20, (18, 35, 52)), (38, (18, 35, 52))):                                          # plates, on edge
        for x in xs_:
            c.on(ell(w, h, x, y, 7.4, 7.4), OUT)
            c.on(ell(w, h, x, y, 6.6, 6.6), '#eef2f0')
            c.on(ell(w, h, x, y, 6.6, 6.6) & ~ell(w, h, x, y, 5, 5), BLU[2])
            c.on(ell(w, h, x, y, 4.6, 4.6), '#eef2f0')
            c.grid(x - 3, y - 3, "..b.b..\n.bBb...\n..b..b.\n.b..bBb\n.bbbbb.\nb.b.b.b\n..bbb..", {'b': BLU[2], 'B': BLU[1]})
            c.px(x - 4, y - 4, '#ffffff')
    for i, x in enumerate((14, 23, 32, 41, 50, 57)):                                                    # cups
        c.px(x, 49, BRS[3])
        if i == 3:
            continue
        c.box(x - 3, 50, x + 2, 55, (CRM[4], ROS[2], CRM[4], CRM[4], SGE[2], ROS[2])[i])
        c.r(x - 2, 53, x + 1, 53, (BLU[2], ROS[0], BLU[2], BLU[2], SGE[0], ROS[0])[i])
    c.box(2, 60, 67, 66, WOD[3])                                                                        # the top
    c.r(3, 61, 66, 61, WOD[5])
    c.r(3, 65, 66, 65, WOD[1])
    c.box(4, 67, 65, F, CRM[2])
    c.r(5, 68, 5, F - 1, CRM[4])
    c.r(64, 68, 64, F - 1, CRM[1])
    for x in (8, 37):
        c.box(x, 70, x + 25, 77, CRM[3], CRM[0])
        c.r(x + 11, 73, x + 14, 74, BRS[2])
        c.box(x, 80, x + 25, F - 4, CRM[3], CRM[0])
        c.box(x + 3, 83, x + 22, F - 7, CRM[2], CRM[1])
        c.r(x + 1, F - 5, x + 24, F - 5, CRM[1])
    c.px(32, 87, BRS[3])
    c.px(38, 87, BRS[3])
    # on it: a brown teapot in its cozy, a pie under a cloth
    c.grid(9, 50, """\
......o.......
.....oro......
...oorrroo....
..orRrrRrro...
..orrRrrRro.oo
.oyyyyyyyyooro
.orRrrRrrRrro.
.orrRrrRrrro..
..oyyyyyyyo...
...ooooooo....""", {'o': OUT, 'r': PLU[1], 'R': PLU[2], 'y': MUS[2]})
    c.grid(40, 52, """\
.....oooooo.......
...oowwwwwwoo.....
..owwrwwrwwrwo....
.owrwwrwwrwwrwo...
.owwwwwwwwwwwwwo..
otttttttttttttto..
.otttttttttttto...
..oooooooooooo....""", {'o': OUT, 'w': CRM[4], 'r': RED[2], 't': TIN[2]})
    W.ring_out(c)
    return c


def table():
    """the kitchen table, laid for two. Every night. Canvas 68 x 60, foot (34, 54)"""
    w, h, F = 68, 60, 54
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(31, 36, 36, F - 4, OUT)
    c.r(32, 36, 35, F - 5, WOD[2])
    c.r(32, 36, 32, F - 5, WOD[4])
    c.grid(20, F - 6, """\
..........kkkkkkkk..........
.....kkkkkkmmmmmmkkkkkk.....
...kkhmmmmmmmmmmmmmmmmakk...
..khmmkkkkkkkkkkkkkkkkmmak..
..kkkk................kkkk..""", {'k': OUT, 'm': WOD[2], 'h': WOD[4], 'a': WOD[1]})
    m = ell(w, h, 33.5, 23, 31, 13)
    c.on(ell(w, h, 33.5, 27, 32, 14), OUT)
    c.on(ell(w, h, 33.5, 26, 31, 13.4) & ~m, WHT[2])
    for x in range(4, 66, 6):
        c.on(ell(w, h, 33.5, 26, 31, 13.4) & ~m & (xs == x), WHT[1])
    c.on(m, CRM[4])
    c.on(m & ~ell(w, h, 33.5, 23, 28, 11), '#dbe4e0')
    c.on(m & ~ell(w, h, 33.5, 23, 30, 12.2), CRM[2])
    c.on(ell(w, h, 37, 25, 24, 8) & m, M(CRM[4], CRM[3], .6))
    # two bowls, two spoons
    for x in (13, 53):
        c.on(ell(w, h, x, 24, 8, 4.6), OUT)
        c.on(ell(w, h, x, 23.6, 7, 3.8), '#eef2f0')
        c.on(ell(w, h, x, 23.6, 5.2, 2.6), '#c8843c')
        c.on(ell(w, h, x - 1.6, 23, 2, 1), '#e8b060')
        c.r(x - 7, 26, x + 7, 26, BLU[2], ell(w, h, x, 24, 7, 4))
    for (x, s) in ((23, 1), (43, 1)):
        c.r(x, 20, x, 28, TIN[1])
        c.r(x - 1, 18, x + 1, 20, TIN[2])
    # bread, a jug, and a candle
    c.grid(27, 23, """\
...oooooo....
.oohhbhhboo..
ohbbhbbhbbao.
obbbbbbbbbao.
.oaaaaaaaao..
okkkkkkkkkkko
.ooooooooooo.""", {'o': '#4a2814', 'h': '#f0c884', 'b': '#d09448', 'a': '#94602c', 'k': WOD[3]})
    c.box(31, 4, 34, 17, CRM[4])
    c.r(33, 5, 33, 16, CRM[1])
    c.box(28, 16, 37, 19, BLU[1])
    c.r(29, 17, 36, 17, BLU[2])
    c.px(32, 3, OUT)
    W.ring_out(c)
    return c


def table_n():
    c = table()
    flame(c, 32, 4)
    return c


def chair(turn='E', high=False):
    """a wheelback, painted teal; the other has a cushion and a big book on it, so whoever sits there can reach. Canvas 34 x 54, foot (17, 48)"""
    w, h, F = 34, 54, 48
    c = Cv(w, h)
    K = TEA
    # it faces right: the back is on the left
    for x in (7, 24):
        c.r(x, 30, x + 2, F, OUT)
        c.r(x + 1, 30, x + 1, F - 1, K[2 if x < 9 else 1])
    c.r(12, 30, 13, F - 5, OUT)
    c.r(20, 30, 21, F - 5, OUT)
    c.r(8, 39, 25, 40, OUT)
    c.r(9, 39, 24, 39, K[2])
    c.box(6, 26, 28, 31, K[2])
    c.r(7, 27, 27, 27, K[4])
    c.r(7, 30, 27, 30, K[1])
    c.box(5, 5, 9, 28, K[2])
    c.r(6, 6, 6, 27, K[4])
    c.r(8, 6, 8, 27, K[1])
    c.box(4, 3, 10, 9, K[3])
    c.r(5, 4, 9, 4, K[4])
    if high:
        c.box(9, 20, 27, 26, RED[1])                                                                 # the book
        c.r(10, 24, 26, 25, CRM[3])
        c.r(10, 21, 26, 21, RED[2])
        c.box(9, 15, 27, 20, ROS[1])                                                                 # the cushion
        c.r(10, 16, 26, 16, ROS[2])
        for x in range(12, 26, 4):
            c.px(x, 18, CRM[4])
    if turn == 'W':
        c.a = c.a[:, ::-1].copy()
    W.ring_out(c)
    return c


def mat():
    """a rag mat, by the front door. Canvas 60 x 28, foot (30, 24)"""
    w, h = 60, 28
    c = Cv(w, h)
    c.on(ell(w, h, 29.5, 13.5, 28, 11.5), OUT)
    ys, xs = grid(w, h)
    d = np.sqrt(((xs - 29.5) / 27.) ** 2 + ((ys - 13.5) / 10.6) ** 2)
    for i, k in enumerate((TEA[1], CRM[2], ROS[1], TEA[2], MUS[1], CRM[1], TEA[1])):
        c.on((d < 1 - i * .15), k)
        c.on((d < 1 - i * .15) & (d > .93 - i * .15) & ((xs + ys * 2) % 5 == 0), M(k, OUT, .35))
        c.on((d < 1 - i * .15) & ((xs * 3 + ys) % 7 == 0), M(k, '#ffffff', .18))
    return c


def bench():
    """where the lanterns get filled: a bench by the door, a can, a funnel, a tin of wicks, and three that aren't hers. Canvas 76 x 60, foot (38, 54)"""
    w, h, F = 76, 60, 54
    c = Cv(w, h)
    for x in (7, 64):
        C._post(c, x, 32, F, WOD, 4)
    c.box(6, 44, 69, 47, WOD[2])
    c.r(7, 45, 68, 45, WOD[3])
    c.box(3, 27, 72, 35, WOD[3])
    c.r(4, 28, 71, 28, WOD[5])
    c.r(4, 34, 71, 34, WOD[1])
    for (a, z, y) in ((18, 26, 31), (44, 55, 32)):                                                       # oil, soaked in
        c.r(a, y, z, y, WOD[1])
    for i, x in enumerate((7, 22, 57)):
        c.grid(x, 10, """\
....kkk....
...k...k...
..k.....k..
...kkkkk...
..kbbbbbk..
..kkkkkkk..
.kvGvvvvak.
.kvGvwvvak.
.kvGvwvvak.
.kvGvwvvak.
.kvvvwvvak.
.kkkkkkkkk.
.kbhbbbbak.
kbhbbbbbbak
kkkkkkkkkkk
...........
...........""", {'k': OUT, 'b': (BRS[2], IRN[3], RED[1])[i], 'h': (BRS[3], TIN[2], RED[2])[i], 'a': (BRS[1], IRN[2], RED[0])[i], 'v': '#93a8aa', 'G': '#dce8e4', 'w': CRM[4]})
    c.grid(37, 7, """\
......kk.....
.....k..k....
....kkkkkk...
kk..krrrrk...
.kk.krRrrk...
..kkkrRrrak..
...krrRrrrak.
...krRrrrrak.
...krRwwwrak.
...krRwwwrak.
...krRwwwrak.
...krRrrrrak.
...krRrrrrak.
...krrrrrrak.
...kaaaaaaak.
...kkkkkkkkk.
.............""", {'k': OUT, 'r': RED[1], 'R': RED[2], 'a': RED[0], 'w': CRM[3]})
    c.box(13, 38, 26, 44, TIN[1])                                                                          # wicks, matches
    c.r(14, 39, 25, 39, TIN[2])
    c.box(31, 39, 42, 44, MUS[1])
    c.r(32, 40, 41, 40, MUS[2])
    c.grid(48, 35, "...kkk.....\n..khhhkkk..\n.khwwwhhak.\n.khwwhhaak.\n.kkhhhaakk.\n..kkkkkkk..", {'k': OUT, 'h': CRM[3], 'w': CRM[4], 'a': CRM[1]})
    W.ring_out(c)
    return c


# ---------------------------------------------------------------- the corner she sits in
def settle():
    """the settle by Ruth's door. The quilt's folded and the pillow's got a dent in it: she's slept here since. Canvas 88 x 64, foot (44, 58)"""
    w, h, F = 88, 64, 58
    c = Cv(w, h)
    c.box(6, 12, 81, 42, WOD[2])                                                                          # the back
    c.box(4, 8, 83, 13, WOD[3])
    c.r(5, 9, 82, 9, WOD[5])
    for x in range(10, 80, 14):
        c.box(x, 16, x + 11, 36, WOD[1], WOD[0])
        c.r(x + 1, 17, x + 10, 17, M(WOD[1], WOD[2], .6))
        c.r(x + 10, 17, x + 10, 35, WOD[3])
    c.box(4, 34, 83, 44, SGE[1])                                                                          # a long cushion
    c.r(5, 35, 82, 36, SGE[2])
    c.r(5, 43, 82, 43, SGE[0])
    for x in range(12, 80, 13):
        c.px(x, 39, SGE[0])
        c.px(x + 1, 40, SGE[2])
    c.box(4, 45, 83, F - 2, WOD[2])
    c.r(5, 46, 82, 46, WOD[4])
    c.box(27, 49, 60, F - 4, WOD[2], WOD[1])
    c.r(42, 51, 45, 51, BRS[3])
    for x in (2, 80):                                                                                      # arms
        c.box(x, 24, x + 5, F, WOD[3])
        c.r(x + 1, 25, x + 1, F - 1, WOD[5])
        c.r(x + 4, 26, x + 4, F - 1, WOD[1])
        c.box(x - 1, 22, x + 6, 27, WOD[4])
        c.r(x, 23, x + 5, 23, WOD[5])
    c.on(ell(w, h, 19, 32, 11, 6.5), OUT)                                                                   # the pillow
    c.on(ell(w, h, 19, 32, 10, 5.5), WHT[3])
    c.on(ell(w, h, 17, 31, 7, 3.4), WHT[4])
    c.on(ell(w, h, 21, 32, 4, 2), WHT[2])
    # the quilt, folded in four
    for i in range(4):
        y = 37 - i * 4
        c.box(54, y - 3, 77, y, (BLU[1], ROS[1], CRM[2], BLU[2])[i])
        for x in range(56, 77, 5):
            c.r(x, y - 2, x + 2, y - 1, (CRM[3], CRM[3], ROS[1], CRM[4])[i])
        c.r(55, y - 3, 76, y - 3, M((BLU[1], ROS[1], CRM[2], BLU[2])[i], '#ffffff', .25))
    W.ring_out(c)
    return c


def chairbig():
    """her chair, with the shawl on it, the workbasket by it, and a white curtain she's turning up a hem on. Canvas 64 x 66, foot (28, 60)"""
    w, h, F = 64, 66, 60
    c = Cv(w, h)
    K = ROS
    c.on(ell(w, h, 27, 20, 19, 17), OUT)
    c.on(ell(w, h, 27, 20, 18, 16), K[1])
    c.r(9, 20, 45, 46, OUT)
    c.r(10, 20, 44, 45, K[1])
    c.on(ell(w, h, 23, 17, 12, 11), K[2])
    c.on(ell(w, h, 26, 21, 12, 11), K[1])
    for (x, y) in ((21, 16), (33, 16), (27, 24), (21, 31), (33, 31)):
        c.px(x, y, K[0])
        c.px(x - 1, y - 1, K[2])
    c.box(9, 38, 45, 50, K[1])                                                                             # the seat
    c.r(10, 39, 44, 41, K[2])
    c.r(10, 49, 44, 49, K[0])
    for x in (4, 42):                                                                                       # arms
        c.box(x, 27, x + 8, F - 4, K[1])
        c.r(x + 1, 28, x + 7, 30, K[2])
        c.r(x + 7, 31, x + 7, F - 5, K[0])
    c.box(12, 50, 42, F - 4, K[0])
    for x in (6, 45):
        c.box(x, F - 4, x + 3, F, WOD[1])
    # the shawl
    c.grid(14, 3, """\
...mmmmmmmmmmmmmmmmmmmmm....
..mMmmMmmMmmMmmMmmMmmMmmm...
.mmmMmmMmmMmmMmmMmmMmmMmmm..
.mMmmMmmMmmMmmMmmMmmMmmMmm..
.kmmMmmMmmMmmMmmMmmMmmMmmk..
..k.mmMmmMmmMmmMmmMmmMmk.k..
....k.mmMmmMmmMmmMmmMk.k....
......k.k.mMmmMmmMk.k.......
..........k.k.k.k...........""", {'m': MUS[1], 'M': MUS[2], 'k': MUS[0]})
    # the curtain, over the arm and down
    for x in range(11, 40):
        d = 52 + (1 if x % 5 < 2 else 0) - (0 if x < 34 else (x - 34))
        c.r(x, 37 + (x % 5 == 0), x, d, WHT[4] if x % 5 < 3 else WHT[3])
        c.px(x, d + 1, OUT)
        c.px(x, d - 2, ROS[2])
    c.r(11, 37, 39, 37, WHT[2])
    c.r(30, 41, 33, 44, TIN[2])
    c.r(33, 41, 34, 41, RED[1])
    # the basket
    c.grid(46, 41, """\
....kkkkkk.....
..kk......kk...
.k..rrbb....k..
.k.rRrbBbyy.k..
kkkkkkkkkkkkkk.
khohohohohohok.
kohohohohohoak.
khohohohohohok.
kohohohohohoak.
khohohohohohok.
.kaaaaaaaaaak..
..kkkkkkkkkk...""", {'k': OUT, 'h': WOD[5], 'o': WOD[3], 'a': WOD[1], 'r': RED[1], 'R': RED[2], 'b': BLU[1], 'B': BLU[2], 'y': MUS[2]})
    W.ring_out(c)
    return c


def bigrug():
    """the braided rug. Canvas 132 x 70, foot (66, 66)"""
    w, h = 132, 70
    c = Cv(w, h)
    ys, xs = grid(w, h)
    d = np.sqrt(((xs - 65.5) / 63.) ** 2 + ((ys - 34.5) / 32.) ** 2)
    c.on(d < 1.02, OUT)
    a = np.arctan2((ys - 34.5) * 2, xs - 65.5)
    for i, k in enumerate((TEA[1], MUS[1], CRM[1], ROS[0], TEA[2], CRM[2], ROS[1], TEA[1], MUS[1], CRM[1], TEA[2])):
        q = 1 - i * .088
        c.on(d < q, k)
        b = (d < q) & (d > q - .088)
        c.on(b & (np.mod(a * (26 - i * 2) / np.pi * (1 - i * .06) + i * .5, 1) < .3), M(k, OUT, .26))
        c.on(b & (np.mod(a * (26 - i * 2) / np.pi * (1 - i * .06) + i * .5, 1) > .72), M(k, '#ffffff', .16))
        c.on((d < q) & (d > q - .012), M(k, OUT, .5))
    return c


def radio():
    """a cabinet with the wireless on it, a lamp, and Ruth at the lake, squinting. Canvas 54 x 74, foot (27, 68)"""
    w, h, F = 54, 74, 68
    c = Cv(w, h)
    c.box(5, 38, 48, F - 3, WOD[2])
    c.r(6, 39, 6, F - 4, WOD[4])
    c.r(47, 39, 47, F - 4, WOD[1])
    c.box(3, 34, 50, 39, WOD[3])
    c.r(4, 35, 49, 35, WOD[5])
    for x in (9, 28):
        c.box(x, 43, x + 16, F - 7, WOD[1], WOD[0])
        c.r(x + 1, F - 8, x + 15, F - 8, WOD[3])
    c.px(24, 52, BRS[3])
    c.px(29, 52, BRS[3])
    for x in (6, 44):
        c.box(x, F - 4, x + 3, F, WOD[1])
    c.grid(4, 16, """\
...kkkkkkkkkkkkkkkk...
..khhhhhhhhhhhhhhhhk..
.khoooooooooooooooaak.
.koookkkkkkoobbbboaak.
.kookcbcbcbkobyyboaak.
.kookbcbcbckobyyboaak.
.kookcbcbcbkobbbboaak.
.kookbcbcbckoooooaaak.
.kookcbcbcbkowooowaak.
.kookbcbcbckokoookaak.
.kookcbcbcbkoooooaaak.
.koookkkkkkooooooaaak.
.kooooooooooooooooaak.
.kaaaaaaaaaaaaaaaaaak.
..kkkkkkkkkkkkkkkkkk..
.....................
.....................
.....................""", {'k': OUT, 'h': WOD[5], 'o': WOD[3], 'a': WOD[1], 'b': MUS[1], 'c': MUS[0], 'y': FLM[1], 'w': CRM[3]})
    c.box(28, 17, 46, 35, BRS[2])
    c.r(29, 18, 45, 18, BRS[3])
    c.r(30, 20, 44, 33, '#a8c0c4')
    c.r(30, 27, 44, 33, '#6c8c98')
    c.grid(33, 20, """\
...hhh...
..hhhhh..
..hsssh..
.hhsssh..
.hhsssh..
...rrr...
..rrrrr..
.s.rrr.s.
...rrr...
..rrrrr..
...s.s...
...s.s...
...s.s...
........."""[:-9], {'h': '#6a3a22', 's': '#ecc8a4', 'r': '#d8d0c0'})
    c.r(30, 21, 32, 24, '#dcecec')
    W.ring_out(c)
    return c


def fern():
    """a fern on a stand. Canvas 46 x 66, foot (23, 60)"""
    w, h, F = 46, 66, 60
    c = Cv(w, h)
    for x in (15, 28):
        c.r(x, 42, x + 2, F, OUT)
        c.r(x + 1, 42, x + 1, F - 1, WOD[3])
    c.box(12, 38, 33, 42, WOD[3])
    c.r(13, 39, 32, 39, WOD[5])
    c.r(16, 51, 29, 52, OUT)
    c.box(15, 26, 30, 38, BLU[1])
    c.r(16, 27, 18, 37, BLU[2])
    c.r(28, 27, 29, 37, BLU[0])
    c.r(17, 31, 28, 32, CRM[3])
    c.box(13, 23, 32, 27, BLU[2])
    ys, xs = grid(w, h)
    for i, (dx, dy, k) in enumerate(((-18, 2, 0), (18, 2, 0), (-15, -8, 1), (15, -8, 1), (-9, -15, 0), (9, -15, 0), (0, -19, 1), (-17, 10, 1), (17, 10, 1), (-5, -10, 2), (6, -9, 2))):
        n = 24
        for t in range(n + 1):
            u = t / float(n)
            x, y = 22.5 + dx * u, 24 + dy * u - 9 * np.sin(u * np.pi) * (1 if dy > -12 else .3)
            r = 3.2 * np.sin(np.pi * min(1, u * .9 + .12))
            K = (SGE[1], SGE[2], M(SGE[2], '#d8e4a0', .4))[k]
            for s in (-1, 1):
                for q in range(int(r) + 1):
                    X, Y = int(round(x + (0 if abs(dx) > abs(dy) else s * q))), int(round(y + (s * q if abs(dx) > abs(dy) else 0)))
                    if 1 <= X < w - 1 and 1 <= Y < h - 1 and (t % 2 or q == 0):
                        c.px(X, Y, SGE[0] if q == int(r) and s > 0 else K)
    W.ring_out(c)
    return c


# ---------------------------------------------------------------- Ruth's
def bed():
    """Ruth's bed: iron, painted white; the quilt pulled tight enough to bounce a penny. A rag doll's been set straight on it this morning. Canvas 52 x 94, foot (26, 88)"""
    w, h, F = 52, 94, 88
    c = Cv(w, h)
    I = WHT
    # the head
    for x in (5, 44):
        c.box(x, 6, x + 3, 34, I[3])
        c.r(x + 1, 7, x + 1, 33, I[4])
        c.on(ell(w, h, x + 1.5, 5, 3, 3), OUT)
        c.on(ell(w, h, x + 1.5, 5, 2, 2), BRS[2])
        c.px(x + 1, 4, BRS[3])
    c.box(8, 9, 44, 12, I[3])
    c.r(9, 10, 43, 10, I[4])
    c.box(8, 21, 44, 23, I[2])
    for x in range(14, 42, 7):
        c.r(x, 13, x + 2, 24, OUT)
        c.r(x + 1, 13, x + 1, 24, I[3])
    c.grid(20, 12, "...kkkkkkk...\n..kwwwwwwwk..\n.kwkkkkkkkwk.\nkwk..kwk..kwk\nkwk.kwwwk.kwk\nkwk..kwk..kwk\n.kwkkkkkkkwk.\n..kwwwwwwwk..\n...kkkkkkk...", {'k': OUT, 'w': I[3]})
    # the mattress
    c.box(6, 24, 46, 80, CRM[3])
    # pillow
    c.on(ell(w, h, 26, 30, 17, 7), OUT)
    c.on(ell(w, h, 26, 30, 16, 6), I[3])
    c.on(ell(w, h, 24, 28.6, 13, 4), I[4])
    for x in range(12, 41, 3):
        c.px(x, 35 if 16 < x < 36 else 34, ROS[2])
    # the quilt: stars in blue and cream and a rose here and there
    c.box(5, 37, 47, 82, CRM[3])
    for j, y in enumerate(range(41, 82, 10)):
        for i, x in enumerate(range(6, 46, 10)):
            K = (BLU[2], ROS[1], BLU[1], MUS[2])[(i * 2 + j * 3) % 4]
            k = rect(w, h, 6, 41, 46, 81)
            c.on(rect(w, h, x, y, x + 9, y + 9) & k, CRM[3] if (i + j) % 2 else '#dfe6e6')
            c.grid(x, y, """\
....aa....
....aA....
.aa.aA.aa.
..aAaAAa..
aaaAooAaaa
AAAAooAAAA
..aAAAAa..
.aA.aA.Aa.
....aA....
....AA....""", {'a': K, 'A': M(K, OUT, .22), 'o': CRM[4]}, k)
            c.on(rect(w, h, x + 9, y, x + 9, y + 9) & k, CRM[1])
            c.on(rect(w, h, x, y + 9, x + 9, y + 9) & k, CRM[1])
    c.box(5, 36, 47, 41, I[4])                                                                          # the sheet, turned down
    c.r(6, 40, 46, 40, I[2])
    for x in range(8, 46, 4):
        c.px(x, 38, ROS[2])
    # the doll
    c.grid(19, 23, """\
....kkkkkk....
...krrrrrrk...
..krrRrrRrrk..
..krsssssssk..
..krskssksk...
..krssssssk...
...kskssks k..
..kkksssskkk..
.kskddDddksk..
.ksskdDdkssk..
..kkkddDdkkk..
...kddDdddk...
...kdddDddk...
...kkskkskk...
....kskksk....
....kkkkkk....""".replace(' k..', 'kk..'), {'k': OUT, 'r': '#8a4426', 'R': '#b4663c', 's': '#f0d2ac', 'd': PLU[1], 'D': PLU[2]})
    # the foot rail
    for x in (3, 46):
        c.box(x, 70, x + 3, F, I[3])
        c.r(x + 1, 71, x + 1, F - 1, I[4])
        c.on(ell(w, h, x + 1.5, 69, 3, 3), OUT)
        c.on(ell(w, h, x + 1.5, 69, 2, 2), BRS[2])
        c.px(x + 1, 68, BRS[3])
    c.box(6, 73, 46, 76, I[3])
    c.r(7, 74, 45, 74, I[4])
    c.box(6, 82, 46, 84, I[2])
    for x in range(12, 42, 7):
        c.r(x, 77, x + 2, 82, OUT)
        c.r(x + 1, 77, x + 1, 82, I[3])
    W.ring_out(c)
    return c


def shelf():
    """a low white shelf: eleven books, a tin horse, a top, a box of beads, and a dolls' house with a lamp in its window. Canvas 58 x 84, foot (29, 78)"""
    w, h, F = 58, 84, 78
    c = Cv(w, h)
    I = WHT
    c.box(4, 44, 53, F, I[3])
    c.r(5, 45, 5, F - 1, I[4])
    for (a, b) in ((48, 60), (64, F - 3)):
        c.r(8, a, 49, b, OUT)
        c.r(8, a, 49, a + 1, '#33262a')
    x = 9
    for (n, t, k) in ((4, 11, RED), (3, 10, BLU), (5, 12, MUS), (3, 9, SGE), (4, 11, PLU), (4, 10, RED), (3, 11, TEA), (5, 9, BLU)):
        c.r(x, 60 - t, x + n - 1, 60, k[1])
        c.r(x, 60 - t, x, 60, k[2])
        c.r(x, 60 - t + 2, x + n - 1, 60 - t + 2, CRM[2])
        x += n + (0 if n != 5 else 1)
    c.grid(9, 65, """\
...nn.........
..nnnn..kkkkk.
..nnnnnnnnnnk.
....nnnnnnnn..
....nnrrrnnn..
....nn...nn...
....nn...nn...
...oo.ooo.oo..
...oo.ooo.oo..""", {'n': WOD[4], 'k': WOD[1], 'r': RED[1], 'o': MUS[1]})
    c.grid(28, 66, "...k...\n...k...\n.rrrrr.\nyyyyyyy\n.bbbbb.\n..bbb..\n...k...\n...k...", {'k': TIN[2], 'r': RED[2], 'y': MUS[2], 'b': BLU[2]})
    c.r(38, 68, 48, 74, ROS[1])
    c.r(38, 68, 48, 68, ROS[2])
    c.r(38, 71, 48, 71, ROS[0])
    c.box(2, 40, 55, 45, I[3])
    c.r(3, 41, 54, 41, I[4])
    c.r(3, 44, 54, 44, I[1])
    # the dolls' house: it's this house
    c.box(12, 21, 45, 40, CRM[3])
    c.r(13, 22, 14, 39, CRM[4])
    for y in range(8, 21):
        q = int(round((y - 7) * 1.25))
        c.r(28 - q - 3, y, 29 + q + 3, y, OUT)
        c.r(28 - q - 2, y, 29 + q + 2, y, PLU[1] if y % 3 else PLU[0])
        c.r(28 - q - 2, y, 28 - q, y, PLU[2])
    c.box(35, 5, 39, 14, '#9a7a68')
    c.r(12, 21, 45, 21, OUT)
    c.box(16, 25, 23, 32, BLU[1])
    c.r(17, 26, 18, 31, FLM[1])
    c.r(19, 26, 19, 31, CRM[4])
    c.box(35, 25, 42, 32, BLU[2])
    c.r(38, 26, 38, 31, CRM[4])
    c.box(26, 28, 32, 40, TEA[2])
    c.px(31, 34, BRS[3])
    c.box(26, 13, 31, 18, BLU[2])
    W.ring_out(c)
    return c


def coat():
    """a navy coat, brushed, on a hook no higher than the bed's head. Somebody of about nine. On the wall. Canvas 30 x 52, foot (15, 60)"""
    w, h = 30, 52
    c = Cv(w, h)
    c.box(3, 2, 26, 7, WHT[3])
    c.r(4, 3, 25, 3, WHT[4])
    for x in (7, 14, 21):
        c.r(x, 4, x + 1, 8, BRS[2])
        c.px(x, 4, BRS[3])
    c.grid(3, 7, """\
..........kkkk..........
........kknnnnkk........
......kknNnkknnnkk......
.....knNnnnccnnnnnk.....
....knNnnncccccnnnnk....
...kNnnkncccrccnknnnk...
...kNnnknnccrcnnknnnk...
...kNnnknnnrrnnnknnnk...
..kNnnnknnnrnnnnknnnnk..
..kNnnkNnynnnynnnknnnk..
..kNnnkNnnnnnnnnnknnnk..
..kNnnkNnnnnnnnnnknnnk..
..kNnnkNnynnnynnnknnnk..
..kNnnkNnnnnnnnnnknnnk..
..kNnnkNnnnnnnnnnknnnk..
..kNnkNnnynnnynnnnknnk..
..kwwkNnnnnnnnnnnnkwwk..
...kkkNnnnnnnnnnnnkkk...
.....kNkkkknnkkkknk.....
.....kNnnnnnnnnnnnk.....
.....kNnnynnnynnnnk.....
....kNnnnnnnnnnnnnnk....
....kNnnnnnnnnnnnnnk....
....kNnnnnnnnnnnnnnk....
....kNnnnnknnnnnnnnk....
....kNnnnnknnnnnnnnk....
....knnnnnknnnnnnnnk....
.....kkkkkkkkkkkkkk.....""", {'k': OUT, 'n': '#2c3a5c', 'N': '#4a5c86', 'y': MUS[2], 'c': '#c8b89a', 'r': RED[1], 'w': '#4a5c86'})
    c.a = c.a
    return c


def rug():
    """Ruth's rag rug. Canvas 86 x 46, foot (43, 42)"""
    w, h = 86, 46
    c = Cv(w, h)
    ys, xs = grid(w, h)
    d = np.sqrt(((xs - 42.5) / 40.) ** 2 + ((ys - 22.5) / 20.) ** 2)
    c.on(d < 1.04, OUT)
    for i, k in enumerate((ROS[1], CRM[2], BLU[1], CRM[2], ROS[0], MUS[1], BLU[1], CRM[2])):
        q = 1 - i * .125
        c.on(d < q, k)
        c.on((d < q) & ((xs * 3 + ys * 5) % 9 < 2), M(k, OUT, .2))
        c.on((d < q) & ((xs * 5 + ys * 2) % 11 == 0), M(k, '#ffffff', .25))
        c.on((d < q) & (d > q - .02), M(k, OUT, .45))
    return c


def curtain(kind=0):
    """what hangs at her window. 0: the one that wants washing; 1: the pole and its rings; 2: the clean one. On the wall. Canvas 52 x 56, foot (26, 86)"""
    w, h = 52, 56
    c = Cv(w, h)
    c.box(2, 1, 49, 4, WOD[3])
    c.r(3, 2, 48, 2, WOD[5])
    for x in (1, 48):
        c.box(x, 0, x + 2, 5, BRS[2])
    for x in range(6, 47, 5):
        c.px(x, 4, BRS[2])
        c.px(x, 5, BRS[1])
    if kind == 1:
        return c
    K = (['#8e8a86', '#b0aa9e', '#c8c2b2', '#d8d2c0'], None, ['#b4bcc4', '#dcdedc', '#f2f0e6', '#ffffff'])[kind]
    for s in (0, 1):
        for y in range(5, 52):
            n = 15 - (0 if y < 14 else min(7, (y - 14) // 3) if y < 34 else max(1, 7 - (y - 34) // 2))
            for i in range(n):
                f = K[(2, 3, 2, 1, 2, 3, 3, 1, 2, 3, 2, 1, 2, 3, 1)[i]]
                x = 4 + i if not s else 47 - i
                c.px(x, y, f)
            c.px(4 + n if not s else 47 - n, y, OUT if kind == 0 else '#7c7470')
            c.px(3 if not s else 48, y, OUT if kind == 0 else '#7c7470')
        n = 9
        x = 4 if not s else 39
        c.r(x, 33, x + 8, 34, ROS[1])                                                                   # tied back
        c.r(x, 33, x + 8, 33, ROS[2])
        c.r(4 if not s else 34, 49, 17 if not s else 47, 49, ROS[1 if kind == 0 else 2])
        c.r(3 if not s else 34, 52, 17 if not s else 48, 52, OUT if kind == 0 else '#7c7470')
    return c


def doorway():
    """her door, one piece: two posts, the lintel over them, a worn sill. On the right post a pencil line for every birthday, and the last of them isn't as high as the latch.
    Canvas 62 x 80, foot (31, 76): the posts stand on the foot of the cut wall and run into it"""
    w, h, F = 62, 80, 76
    c = Cv(w, h)
    for a in (6, 46):
        c.box(a, 8, a + 9, F, WHT[3])
        c.r(a + 1, 9, a + 2, F - 1, WHT[4])
        c.r(a + 8, 9, a + 8, F - 1, WHT[1])
        c.box(a - 1, F - 7, a + 10, F, WHT[3])
        c.r(a, F - 6, a, F - 1, WHT[4])
    c.box(3, 4, 58, 12, WHT[3])                                                                       # the lintel, proud of the posts on both sides
    c.r(4, 5, 57, 5, WHT[4])
    c.r(4, 11, 57, 11, WHT[1])
    c.r(16, 13, 45, 13, M(WHT[0], OUT, .4))
    c.box(1, 1, 60, 4, TIM[3])
    c.r(2, 2, 59, 2, TIM[4])
    for i, y in enumerate((60, 57, 54, 50, 47, 44, 41, 39, 37)):
        c.r(47, y, 51 + i % 2, y, '#4a4250')
        c.px(53, y, '#8a5a60')
    return c



FEET = {'stove': (28, 122), 'stove_n': (28, 122), 'sink': (33, 54), 'dresser': (35, 98), 'table': (34, 54), 'table_n': (34, 54), 'chair': (17, 48), 'chair_high': (17, 48), 'mat': (30, 24), 'bench': (38, 54), 'settle': (44, 58), 'armchair': (28, 60),
        'bigrug': (66, 66), 'radio': (27, 68), 'fern': (23, 60), 'bed': (26, 88), 'shelf': (29, 78), 'coat': (15, 60), 'rug': (43, 42), 'curtain': (26, 86), 'pole': (26, 86), 'curtain_clean': (26, 86), 'doorway': (31, 76)}
MAKE = {'stove': stove, 'stove_n': lambda: stove(True), 'sink': sink, 'dresser': dresser, 'table': table, 'table_n': table_n, 'chair': chair, 'chair_high': lambda: chair('W', True), 'mat': mat, 'bench': bench, 'settle': settle, 'armchair': chairbig,
        'bigrug': bigrug, 'radio': radio, 'fern': fern, 'bed': bed, 'shelf': shelf, 'coat': coat, 'rug': rug, 'curtain': curtain, 'pole': lambda: curtain(1), 'curtain_clean': lambda: curtain(2), 'doorway': doorway}
FLAT = ('mat', 'bigrug', 'coat', 'rug', 'curtain')
BOX = {'stove': (-.75, -.5, .75, 0), 'sink': (-.85, -.4, .85, 0), 'dresser': (-1, -.4, 1, 0), 'table': (-.9, -.6, .9, 0), 'chair': (-.32, -.25, .32, 0), 'chair_high': (-.32, -.25, .32, 0), 'bench': (-1.05, -.45, 1.05, 0), 'settle': (-1.25, -.5, 1.25, 0),
       'armchair': (-.75, -.5, .95, -.1), 'radio': (-.72, -.4, .72, 0), 'fern': (-.35, -.3, .35, 0), 'bed': (-.7, -2.2, .7, 0), 'shelf': (-.78, -.4, .78, 0)}
DECO = ('doorway',)                                                                             # open in the middle, so no solid of its own: the walls beside it stop you
PLACE = [('stove', .95, .95), ('sink', 2.55, .62), ('dresser', 4.42, .62), ('table', 2.35, 4.0), ('chair', .92, 4.02), ('chair_high', 3.78, 4.02), ('mat', 4, 6.8), ('bench', 1.25, 6.6),
         ('curtain', 7.6, -.45), ('coat', 9.98, -.45), ('shelf', 9.0, .62), ('rug', 8.3, 2.75), ('bed', 11.05, 2.85), ('doorway', 6.66, 3.9),
         ('settle', 9.2, 4.42), ('bigrug', 8.8, 6.45), ('armchair', 8.0, 6.36), ('radio', 11.2, 4.7), ('fern', 11.35, 6.6)]
KEY, PIC, PRE, HER = 'home_agnes', 'room_agnes', 'ag_', (6.66, 4.6)
WAKE = {'agnes': (6.4, 1.7), 'you': (7.6, 1.3), 'by the stove': (1.5, 2.1)}
SPOTS = {'at the curtain': (7.6, 1.3), 'Agnes, chapter 4': (6.4, 1.7), "Ruth's door": (6.66, 3.5), 'the bed': (9.9, 2.4), 'the shelf': (9.0, 1.0), 'the coat': (9.98, 1.0), 'the stove': (.95, 1.4), 'the sink': (2.55, 1.1), 'the dresser': (4.42, 1.1),
         'the table': (2.35, 4.4), 'the lanterns': (1.25, 5.75), 'the settle': (9.2, 4.85), 'the wireless': (11.2, 5.1), 'the chair': (8.0, 6.62), 'the front room': (5.2, 5.3), 'the opening': (5.6, 4.9)}
GLOW = [(.95, .95, 24, 110, (255, 150, 70), .6), (2.3, -1.3, 0, 100, (255, 206, 124), .55), (2.35, 4.0, 46, 170, (255, 206, 134), .62), (8.6, 5.4, 20, 190, (255, 190, 120), .34)]
# what the game needs to know besides: who stands where, what you can sit on, the curtain's three states (chapter 4)
EXTRA = """home:{agnes:[4.75,4.6]},gone:[[2.3,3.35]],seat:{ag_chair:{f:'E',dx:.04},ag_armchair:{f:'S',lift:2},ag_settle:{f:'S',at:[.1],lift:1}},
  when:[['ag_curtain','ag_pole',()=>typeof cp3S==='function'&&!!cp3S().q&&!!cp3S().q.ch4_agnes_hooks&&cp3S().q.ch4_agnes_hooks.i===3],
    ['ag_curtain','ag_curtain_clean',()=>typeof cp3S==='function'&&!!cp3S().done.ch4_agnes_hooks]]"""


import roomkit_f                                                                                # noqa: E402
roomkit_f.roomy(MAKE, FEET, ('table_n', 'settle', 'bed', 'curtain', 'pole', 'curtain_clean'))
