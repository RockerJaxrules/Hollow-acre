"""rest_f.py: Greyfield Rest from inside, in one room for now: where the Company kept the people it sent for. Grown-ups, all of them, and nothing here says otherwise.
"It isn't a house. It's a waiting room." It is dry and swept and nothing is broken. What's wrong with it is that everything is the same, and there is so much of it.

1 art px = 1 game px, 32 px a pace. The room is 14 paces by 8; its picture is 472 x 368, the floor's top left corner at (12, 100). Light from the upper left, through the
window. Every shape is typed here.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import yard_f as Y
import yard3_f as W
import town_f as T

Cv, M, OUT, poly = Y.Cv, Y.M, Y.OUT, Y.poly
nz, grid, rect, ell = T.nz, T.grid, T.rect, T.ell
OAK, BRS, CRM, RED, IRN, GLS = T.OAK, T.BRS, T.CRM, T.RED, T.IRN, T.GLS
WAL = ['#777461', '#9d9a80', '#b9b699', '#cbc8ab', '#dbd8bd']                                  # the wall: a cream that has been washed too often
DAD = ['#1e2d2a', '#2b403a', '#3a564c', '#4b6c5e', '#66877a']                                  # the Company's green, to the height of a shoulder
FLR = ['#4f4038', '#6e5a4c', '#8b7461', '#a08972', '#b39c83', '#c6b196']                        # scrubbed boards
RUN = ['#3c1f22', '#552c2c', '#6d3a36', '#824c43', '#a8785c']                                  # a strip of red carpet, where they walked
SHT = ['#8d93a0', '#b3b8bf', '#d3d6d6', '#eceae0', '#fbf8ee']                                  # sheets
BLK = ['#26303f', '#364357', '#485870', '#5f7189', '#7f90a4']                                  # Company blankets
TIN = ['#4c545c', '#7f8a90', '#b4bfc2', '#e6eded']
W_, H_, X0, Y0 = 472, 368, 12, 100                                                         # the room's picture; where its floor begins

TINY = dict(zip('ACDEGHIKNORSTWX', (
    ('.b.', 'b.b', 'bbb', 'b.b', 'b.b'), ('bb', 'b.', 'b.', 'b.', 'bb'), ('bb.', 'b.b', 'b.b', 'b.b', 'bb.'), ('bb', 'b.', 'bb', 'b.', 'bb'), ('bbb', 'b..', 'b.b', 'b.b', 'bbb'), ('b.b', 'b.b', 'bbb', 'b.b', 'b.b'),
    ('b', 'b', 'b', 'b', 'b'), ('b.b', 'b.b', 'bb.', 'b.b', 'b.b'), ('b..b', 'bb.b', 'b.bb', 'b..b', 'b..b'), ('bbb', 'b.b', 'b.b', 'b.b', 'bbb'), ('bb.', 'b.b', 'bb.', 'b.b', 'b.b'), ('bbb', 'b..', 'bbb', '..b', 'bbb'),
    ('bbb', '.b.', '.b.', '.b.', '.b.'), ('b...b', 'b...b', 'b.b.b', 'bb.bb', 'b...b'), ('b.b', 'b.b', '.b.', 'b.b', 'b.b'))))


def say(c, cx, y, s, ink):
    """small painted letters, 5 px tall, in the middle of cx"""
    wd = sum(3 if ch == ' ' else len(TINY[ch][0]) + 1 for ch in s) - 1
    x = cx - wd // 2
    for ch in s:
        if ch == ' ':
            x += 3
            continue
        c.grid(x, y, '\n'.join(TINY[ch]), {'b': ink})
        x += len(TINY[ch][0]) + 1


def shades(c, mask, ref, to):
    """the shade something throws on a wall: whatever stands there, a step darker"""
    a = c.a[..., :3].astype(float)
    k = mask & c.m
    c.a[k, :3] = (a[k] * ref + np.array(Y.rgb(to)) * (1 - ref)).astype(np.uint8)


# ---------------------------------------------------------------- the room itself
HOOKS = (96, 62, 78)                                                                      # the first hook's x; the two rails
BOOTH = (300, 390)
DOOR = (398, 432)


def hook_at(n):
    """hook n of the seventy-two (1 to 72): two rows of thirty-six"""
    return HOOKS[0] + ((n - 1) % 36) * 5, HOOKS[1 + (n - 1) // 36]


def room(night=False):
    """the shell: walls, floor, and what hangs on the wall. night: the window dark and no sun on the boards"""
    w, h = W_, H_
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # ---- the floor
    fl = rect(w, h, X0, Y0, 459, 355)
    c.on(fl, FLR[3])
    rng = np.random.default_rng(311)
    for i, y in enumerate(range(Y0, 356, 9)):
        x = X0 - int(rng.integers(0, 60))
        while x < 460:
            L = int(rng.integers(70, 118))
            k = rect(w, h, max(X0, x), y, min(459, x + L - 1), min(355, y + 8))
            c.on(k, (FLR[3], M(FLR[2], FLR[3], .62), M(FLR[3], FLR[4], .38), FLR[3])[int(rng.integers(0, 4))])
            c.on(k & (ys == y), M(FLR[3], FLR[4], .6))
            for _ in range(2):                                                                         # a little grain: it's been scrubbed
                a, b = x + int(rng.integers(6, L - 20)), y + int(rng.integers(3, 7))
                c.r(max(X0, a), b, min(459, a + int(rng.integers(7, 18))), b, FLR[2], fl)
            c.on(k & (ys == y + 8), M(FLR[1], FLR[2], .55))
            if X0 < x:
                c.r(x, y, x, min(355, y + 8), FLR[1], fl)
            x += L
    # the way from the door to the hooks: a strip of the Company's red, and worn where they all walked
    ln = rect(w, h, 214, Y0 + 18, 257, 355)
    c.on(ln, RUN[2])
    f = nz(w, h, 34, 312) * 6 + nz(w, h, 9, 313) * 2.5
    c.on(ln & (((xs - 235.5) / 1.0 + f) ** 2 < 100 - (ys < Y0 + 60) * 30), M(RUN[2], RUN[3], .7))
    c.on(ln & (((xs - 235.5) + f * .8) ** 2 < 24) & (ys > Y0 + 50), RUN[3])
    c.on(ln & (ys % 4 == 0) & ((xs // 2 + ys // 4) % 2 == 0), M(RUN[1], RUN[2], .5))                         # its weave
    for a in (217, 254):
        c.r(a, Y0 + 21, a, 355, RUN[4])
        c.r(a - 1 if a < 230 else a + 1, Y0 + 20, a - 1 if a < 230 else a + 1, 355, RUN[0])
    c.r(217, Y0 + 21, 254, Y0 + 21, RUN[4])
    c.r(216, Y0 + 20, 255, Y0 + 20, RUN[0])
    c.r(214, Y0 + 18, 257, Y0 + 18, RUN[3])
    c.r(214, Y0 + 18, 214, 355, RUN[1])
    c.r(257, Y0 + 18, 257, 355, RUN[0])
    c.r(258, Y0 + 20, 258, 355, FLR[1])
    # it's a deep room and it has one window: the far side of the floor is a tone down
    k = fl & ~ln & (xs + (ys - Y0) * .55 > 372 + nz(w, h, 40, 316) * 5)
    shades(c, k, .88, '#3a2c34')
    # ---- the back wall
    c.r(0, 0, w - 1, 99, WAL[3])
    c.on(rect(w, h, X0, 8, 459, 57) & (xs + (ys - 8) * .4 > 300), M(WAL[2], WAL[3], .5))
    c.r(X0, 8, 459, 13, WAL[1])                                                                        # the shade under the ceiling
    c.r(X0, 14, 459, 15, WAL[2])
    c.r(X0, 57, 459, 95, DAD[2])
    for x in range(X0, 460, 8):
        c.r(x, 59, x, 95, DAD[1])
        c.r(x + 1, 59, x + 1, 95, M(DAD[2], DAD[3], .5))
    c.r(X0, 54, 459, 58, DAD[3])
    c.r(X0, 54, 459, 54, DAD[4])
    c.r(X0, 58, 459, 58, DAD[0])
    c.r(X0, 94, 459, 99, DAD[1])                                                                        # the skirting
    c.r(X0, 94, 459, 94, DAD[3])
    c.r(X0, 99, 459, 99, OUT)
    # ---- the ceiling's edge, the side walls and the wall nearest us, from above
    c.r(0, 0, w - 1, 7, DAD[1])
    c.r(0, 0, w - 1, 1, DAD[0])
    c.r(0, 6, w - 1, 6, DAD[3])
    c.r(0, 7, w - 1, 7, OUT)
    for (a, z, q) in ((0, 11, 11), (460, 471, 460)):
        c.r(a, 0, z, h - 1, DAD[1])
        c.r(a + 3, 3, a + 5, h - 1, DAD[2])
        c.r(q, 7, q, h - 1, OUT)
    c.r(0, 356, w - 1, h - 1, DAD[1])
    c.r(0, 356, w - 1, 356, OUT)
    c.r(0, 357, w - 1, 358, DAD[3])
    c.r(214, 356, 257, h - 1, RUN[1])                                                                     # the way in
    c.r(214, 356, 214, h - 1, OUT)
    c.r(257, 356, 257, h - 1, OUT)
    c.r(217, 362, 254, 363, BRS[1])
    c.r(217, 362, 254, 362, BRS[2])
    # ---- the hooks: seventy-two, two rows, a painted number over each
    for y in HOOKS[1:]:
        c.box(92, y - 1, 277, y + 5, OAK[3])
        c.r(93, y, 276, y, OAK[5])
        c.r(93, y + 4, 276, y + 4, OAK[2])
        c.r(93, y + 6, 277, y + 6, DAD[0])
    for n in range(1, 73):
        x, y = hook_at(n)
        on = n == 44
        c.r(x, y + 1, x + 1, y + 1, CRM[4])
        c.r(x + 1, y + 6, x + 2, y + 9, DAD[0])
        c.r(x, y + 3, x, y + 7, '#fff2b8' if on else IRN[4])
        c.px(x + 1, y + 8, BRS[3] if on else IRN[4])
        c.px(x + 2, y + 7, BRS[2] if on else IRN[3])
        if on:                                                                                         # forty-four is worn bright
            c.px(x + 1, y + 3, BRS[2])
        if n > 69:                                                                                      # and a brass tag still hangs on each of the last three
            c.r(x, y + 10, x + 2, y + 12, BRS[2])
            c.px(x, y + 10, BRS[3])
            c.px(x + 2, y + 12, BRS[1])
    # ---- over them: the window, what they were promised, the clock, the slate
    c.box(99, 13, 135, 52, CRM[2])
    c.r(100, 14, 134, 14, CRM[4])
    c.r(133, 15, 134, 51, CRM[1])
    c.r(102, 16, 132, 48, OUT)
    for (a, z) in ((103, 116), (118, 131)):
        c.r(a, 17, z, 31, '#26304a' if night else '#bcd9e4')
        c.r(a, 33, z, 47, '#2e3546' if night else '#dfe6de')                                                # the lower panes are painted over: there's daylight, and no view
        if not night:
            c.on(rect(w, h, a, 17, z, 31) & (np.abs(xs - a + ys - 26) < 3), '#e8f4f6')
        for x in range(a, z + 1, 3):
            c.r(x, 33 + x % 2, x, 47, '#363e50' if night else '#cdd6d0')
    c.r(98, 50, 136, 53, CRM[3])
    c.r(98, 53, 136, 53, CRM[1])
    c.box(143, 13, 180, 51, OAK[2])                                                                    # HANDS WANTED, in a frame
    c.r(144, 14, 179, 14, OAK[4])
    c.r(146, 16, 177, 48, '#efe3c2')
    c.r(175, 16, 177, 48, '#d9caa4')
    say(c, 161, 18, 'HANDS', '#6e2424')
    say(c, 161, 24, 'WANTED', '#6e2424')
    c.r(150, 31, 172, 31, '#8a7a5e')
    c.grid(153, 32, "......aa......\n.....abba.....\n....abbbba....\n...abbbbbba...\n....bcbbcb....\n....bbddbb....\nggggbbddbbgggg", {'a': '#8a4a3a', 'b': '#c9a878', 'c': '#4a3a34', 'd': '#6a4a34', 'g': '#8a9a58'})    # a house, and an acre
    for y, a, z in ((41, 150, 172), (43, 152, 170), (45, 149, 173)):
        c.r(a, y, z, y, '#9c8d6c')
    d = np.hypot(xs - 204, ys - 32)                                                                    # the clock: round, and stopped at two
    c.on(d < 14.5, OUT)
    c.on(d < 13.5, OAK[2])
    c.on((d < 13.5) & (xs + ys < 230), OAK[4])
    c.on(d < 10.8, OAK[0])
    c.on(d < 10.2, '#f3ecd6')
    c.on((d < 10.2) & (xs + ys > 243), '#ddd3b8')
    for k in range(12):
        a = k / 6 * np.pi
        c.px(int(round(204 + 8.6 * np.sin(a))), int(round(32 - 8.6 * np.cos(a))), '#4a3a34')
    c.r(204, 25, 204, 32, OUT)
    for x, y in ((205, 31), (206, 31), (207, 30), (208, 30), (209, 29)):
        c.px(x, y, OUT)
    c.px(204, 32, RED[2])
    c.box(224, 14, 287, 49, OAK[3])                                                                    # the slate, wiped clean, and you can still read it
    c.r(225, 15, 286, 15, OAK[5])
    c.r(227, 17, 284, 46, '#262f33')
    c.on(rect(w, h, 227, 17, 284, 46) & (nz(w, h, 11, 315) + np.sin((xs + ys * .4) * .12) * .6 > .55), '#313c40')
    say(c, 255, 22, 'CAKE ON', '#6f7c7e')
    say(c, 255, 30, 'THE NIGHT', '#6f7c7e')
    for (dx, dy, k) in ((2, 1, '#465256'),):
        g = Cv(w, h)
        say(g, 255 + dx, 38 + dy, 'CAKE ON', k)                                                              # under it, the last time, and the time before
        c.over(g)
    c.r(232, 47, 240, 48, '#e9e6da')
    # ---- the office: a ticket window, and what it always said
    a, z = BOOTH
    c.box(a, 9, z, 99, OAK[2])
    c.r(a + 1, 10, z - 1, 10, OAK[4])
    c.r(a + 1, 10, a + 2, 98, OAK[3])
    c.box(a + 4, 13, z - 4, 31, '#22303a')
    c.r(a + 5, 14, z - 5, 14, '#35505c')
    say(c, (a + z) // 2, 16, 'NEXT TRAIN', '#efe3c2')
    say(c, (a + z) // 2, 24, 'TONIGHT', '#f0c866')
    c.box(a + 10, 36, z - 10, 78, '#14141c')
    c.r(a + 11, 37, z - 11, 77, '#1f1c26')
    for y in (51, 62):                                                                                 # behind it, in the dark, pigeonholes, and a paper in one
        c.r(a + 14, y, z - 14, y, '#3a3038')
    for x in range(a + 21, z - 14, 8):
        c.r(x, 44, x, 73, '#302832')
    c.r(a + 30, 58, a + 34, 61, '#8a836e')
    c.r(a + 11, 37, z - 11, 43, OAK[3])                                                                  # the shutter, not quite up
    for y in (38, 40, 42):
        c.r(a + 11, y, z - 11, y, OAK[1])
    c.r(a + 11, 43, z - 11, 43, OAK[5])
    for x in range(a + 15, z - 11, 7):                                                                   # brass bars, with a gap to pass things through
        c.r(x, 44, x, 70, BRS[1])
        c.r(x, 44, x, 70, BRS[2] if x < a + 50 else BRS[1])
    c.r(a + 11, 70, z - 11, 71, BRS[2])
    c.r(a + 11, 70, a + 50, 70, BRS[3])
    for x in (a + 6, a + 48):                                                                            # its panels, under the counter
        c.box(x, 88, x + 36, 97, OAK[2], OAK[1])
    # ---- the door at the far end: there's a pane in it, and somebody has painted that over
    a, z = DOOR
    c.box(a, 14, z, 99, CRM[1])
    c.r(a + 1, 15, z - 1, 15, CRM[3])
    c.box(a + 4, 19, z - 4, 99, DAD[2])
    c.r(a + 5, 20, a + 5, 98, DAD[4])
    c.r(z - 5, 20, z - 5, 98, DAD[1])
    c.box(a + 8, 25, z - 8, 55, '#d9d9cc')
    for x in range(a + 9, z - 8, 2):
        c.r(x, 26 + (x * 7) % 5, x, 50 + (x * 5) % 4, '#eceadd')
    c.r(z - 10, 26, z - 9, 54, '#bdbfb4')
    c.box(a + 8, 64, z - 8, 92, DAD[2], DAD[1])
    c.r(a + 9, 92, z - 8, 92, DAD[4])
    c.r(z - 8, 58, z - 7, 60, BRS[3])
    c.r(z - 8, 60, z - 7, 61, BRS[1])
    c.box(439, 30, 454, 44, BRS[1])                                                                     # Guests will be called by name. Please have your coat ready
    c.r(440, 31, 453, 31, BRS[3])
    c.r(441, 33, 452, 42, '#f1ead2')
    for y in (35, 37, 40):
        c.r(443, y, 450, y, '#7a6d58')
    # ---- light
    for k in (rect(w, h, 101, 53, 139, 56), rect(w, h, 181, 16, 183, 53), rect(w, h, 146, 52, 183, 53), rect(w, h, 288, 17, 290, 51), rect(w, h, 227, 50, 290, 51), rect(w, h, 391, 12, 394, 98), rect(w, h, 433, 17, 436, 98)):
        shades(c, k, .72, '#2a2430')
    k = ell(w, h, 208, 36, 14, 14) & ~(d < 14.5)
    shades(c, k & (ys < 54), .78, '#2a2430')
    if not night:                                                                                       # the sun, through the panes that aren't painted, and through those that are
        for (u, v) in ((96, 112), (114, 130)):
            for (t0, t1, st) in ((106, 126, .30), (129, 156, .52)):
                k = (ys >= t0) & (ys < t1) & (xs >= u + (ys - 100) * .4) & (xs < v + (ys - 100) * .4) & fl
                f = c.a[..., :3].astype(float)
                c.a[k, :3] = np.clip(f[k] * (1 - st * .5) + np.array([255, 238, 196]) * st * .5 + 6, 0, 255).astype(np.uint8)
    return c


# ---------------------------------------------------------------- what stands in it
LW, LH, LX, LF = 80, 104, 40, 98


def linen():
    """the linen shelves: sheets folded to the ceiling, every fold the same way. On the left, at the bottom, one pile stands out a little, and there's a draught behind it.
    Canvas 80 x 104, foot (40, 98)"""
    w, h = LW, LH
    c = Cv(w, h)
    c.box(4, 4, 75, LF, OAK[2])
    c.r(5, 5, 74, 7, OAK[4])
    c.r(5, 5, 74, 5, OAK[5])
    c.r(7, 9, 72, LF - 2, OAK[0])
    rng = np.random.default_rng(320)
    for i, y in enumerate((9, 27, 45, 63, 81)):                                                          # five shelves
        b = y + 15
        for j, x in enumerate((8, 30, 52)):
            gap = i == 4 and j == 0
            n = 5 if not (i, j) in ((1, 2), (3, 0)) else 4
            for q in range(n):
                a = b - 3 - q * 3
                dx = 2 if gap else (0, 1, 0, 0, 1)[(i * 3 + j + q) % 5]
                K = SHT if (i + j) % 3 != 2 else ['#7f8794', '#a4aeb8', '#c3ccd2', '#dfe4e4', '#eef0ec']
                c.r(x + dx, a, x + dx + 18, a + 2, K[3] if q < n - 1 else K[4])
                c.r(x + dx, a + 2, x + dx + 18, a + 2, K[1])
                c.r(x + dx + 16, a, x + dx + 18, a + 1, K[2])
                c.px(x + dx, a + 1, K[4])
                if q % 2 == 0 and j == 1:
                    c.r(x + dx + 8, a, x + dx + 9, a + 1, '#a86a5a')                                        # the Company's thread
        c.r(7, b, 72, b + 2, OAK[3])
        c.r(7, b, 72, b, OAK[5])
        c.r(7, b + 2, 72, b + 2, OAK[1])
    for x in (28, 50):
        c.r(x, 9, x + 1, LF - 3, OAK[2])
        c.r(x, 9, x, LF - 3, OAK[3])
    # the draught: the back of the lowest shelf on the left isn't there, and a corner of a sheet lifts in it
    c.r(8, 81, 10, 95, '#0c0a10')
    c.r(8, 81, 27, 82, '#0c0a10')
    c.grid(22, 82, "...hh.\n..hhb.\nhhhbb.\nhhbba.\n.bba..\n..a...", {'h': SHT[4], 'b': SHT[2], 'a': SHT[1]})
    c.r(5, LF - 2, 74, LF - 1, OAK[1])
    c.r(72, 9, 74, LF - 2, OAK[1])
    Y.tidy(c, [c], 5)
    return c


KW, KH, KX, KF = 100, 40, 50, 36


def counter():
    """the ledge of the ticket window and the drawer under it. It stands against the office's front, its top at the foot of the bars. Canvas 100 x 40, foot (50, 36)"""
    w, h = KW, KH
    c = Cv(w, h)
    c.box(4, 6, 95, 13, OAK[4])
    c.r(5, 7, 94, 7, OAK[5])
    c.r(5, 12, 94, 12, OAK[2])
    c.on(ell(w, h, 50, 10, 13, 2.4), OAK[5])                                                              # worn hollow where the papers were pushed across
    c.on(ell(w, h, 50, 9, 11, 1.4), OAK[3])
    c.box(8, 13, 91, KF, OAK[3])
    c.r(9, 14, 90, 15, OAK[1])
    c.r(9, 16, 10, KF - 1, OAK[4])
    c.r(88, 16, 90, KF - 1, OAK[2])
    c.box(34, 17, 65, 27, OAK[4], OAK[0])                                                                # the drawer
    c.r(35, 18, 64, 18, OAK[5])
    c.r(35, 26, 64, 26, OAK[2])
    c.r(46, 21, 53, 23, OUT)
    c.r(47, 21, 52, 22, BRS[2])
    c.r(47, 21, 49, 21, BRS[3])
    for x in (13, 69):
        c.box(x, 18, x + 17, KF - 4, OAK[3], OAK[1])
        c.r(x + 1, KF - 4, x + 17, KF - 4, OAK[4])
    c.r(9, KF - 2, 90, KF - 1, OAK[1])
    c.grid(20, 4, "..oo...\n.obbo..\nobhbbo.\nobbbco.\nooooooo", {'o': OUT, 'b': BRS[2], 'h': BRS[3], 'c': BRS[1]})                      # a bell, to ring
    c.grid(70, 5, "ooooooo\nopppppo\nopppqqo\nooooooo", {'o': OUT, 'p': '#efe3c2', 'q': '#c9b98e'})
    return c


BW, BH, BX, BF = 34, 84, 17, 79


def bed(ninth=False):
    """one of the twelve: iron, a grown-up's length, made so tight you could write on it. A blanket folded on the foot of it and a tin mug on that. ninth: a pair of a man's
    boots under it, laced, side by side, and his days scratched on the post, in fives. Canvas 34 x 84, foot (17, 79)"""
    w, h, FT = BW, BH, BF
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # the head: rails and five bars, a number on a plate
    c.r(4, 3, 29, 4, IRN[3])
    c.r(4, 3, 29, 3, IRN[4])
    for x in (9, 13, 20, 24):
        c.r(x, 5, x, 13, IRN[2])
    c.box(14, 5, 19, 9, '#efe9d6', IRN[1])
    c.px(16, 7, '#7a3030')
    c.px(17, 7, '#7a3030')
    for x in (3, 28):
        c.r(x, 2, x + 2, FT - 6, IRN[2])
        c.r(x, 2, x, FT - 6, IRN[4])
        c.r(x + 2, 2, x + 2, FT - 6, IRN[1])
    # mattress, sheet, pillow, blanket
    c.r(5, 12, 28, 63, SHT[3])
    c.box(7, 12, 26, 21, SHT[4], SHT[1])
    c.r(8, 19, 25, 20, SHT[3])
    c.r(24, 14, 25, 19, SHT[2])
    c.r(12, 15, 15, 15, SHT[3])
    c.r(5, 22, 28, 22, SHT[1])
    c.r(5, 23, 28, 27, SHT[4])                                                                          # the sheet, turned down
    c.r(5, 27, 28, 27, SHT[1])
    c.r(5, 28, 28, 63, BLK[2])
    c.r(5, 28, 6, 63, BLK[3])
    c.r(26, 28, 28, 63, BLK[1])
    c.r(5, 28, 28, 28, BLK[1])
    for y in (33, 36):                                                                                  # the Company's stripes
        c.r(5, y, 28, y + 1, '#8c4a40')
        c.r(26, y, 28, y + 1, '#6e3834')
    c.r(5, 60, 28, 63, BLK[1])
    c.r(10, 45, 23, 56, BLK[0])                                                                          # the other blanket, folded
    c.r(9, 44, 22, 55, BLK[3])
    c.r(9, 44, 22, 45, BLK[4])
    c.r(9, 49, 22, 49, BLK[1])
    c.r(9, 53, 22, 53, BLK[1])
    c.r(20, 46, 22, 55, BLK[2])
    c.r(15, 46, 16, 55, '#8c4a40')
    c.grid(12, 43, ".ooooo...\nohddddoo.\nohhbbaoao\nohbbbao.o\nohbbbaoao\n.obbaoo..\n..ooo....", {'o': '#39414a', 'h': TIN[3], 'b': TIN[2], 'a': TIN[1], 'd': TIN[0]})
    # the foot: lower, nearer, and over the bed
    c.r(3, 60, 30, 61, IRN[4])
    c.r(3, 62, 30, 62, IRN[2])
    for x in (9, 14, 19, 24):
        c.r(x, 63, x, 70, IRN[3])
    c.r(5, 64, 28, 70, BLK[0], (c.a[..., 3] == 0))
    c.r(3, 71, 30, 72, IRN[3])
    c.r(3, 72, 30, 72, IRN[1])
    for x in (2, 28):
        c.r(x, 58, x + 3, FT, IRN[2])
        c.r(x, 58, x, FT, IRN[4])
        c.r(x + 3, 58, x + 3, FT, IRN[1])
        c.r(x, 57, x + 3, 58, BRS[2])
        c.px(x, 57, BRS[3])
    dk = rect(w, h, 6, 73, 27, 77)
    c.on(dk, '#2a2228')
    if ninth:
        c.grid(8, 70, "..oooo...oooo..\n..obbbo.obbbo..\n..ohbbo.ohbbo..\n..ohlbo.ohlbo..\n.oohbbo.ohbboo.\nohhlbbo.ohlbbbo\nohbbbbo.ohbbbbo\nookkkko.okkkkoo", {'o': '#140f10', 'b': '#5a3c2a', 'h': '#94694a', 'l': '#c9b892', 'k': '#2a1c16'})
        for y in (61, 65, 69):                                                                          # in fives
            c.r(29, y, 31, y, '#e6eaec')
            c.px(30, y + 1, '#e6eaec')
            c.px(29, y + 2, '#c3cace')
    W.ring_out(c)
    return c


# ---- the supper table, laid for twelve
TW, TH, TX, TF = 164, 72, 82, 66
SEATS = tuple(28 + i * 22 for i in range(6))


def table12():
    """a long table under one white cloth, twelve places, everything square to everything else. Nothing to eat on it. Canvas 164 x 72, foot (82, 66)"""
    w, h, FT = TW, TH, TF
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (16, 144):
        c.r(x - 2, 44, x + 3, FT, OAK[2])
        c.r(x - 2, 44, x - 1, FT, OAK[4])
        c.r(x + 3, 44, x + 3, FT, OAK[1])
    tp = rect(w, h, 6, 10, 157, 44)
    c.on(tp, SHT[3])
    c.on(tp & (xs + (ys - 10) * .7 > 122), M(SHT[2], SHT[3], .55))
    c.on(tp & (ys < 12), SHT[4])
    for x in (44, 82, 120):
        c.r(x, 10, x, 44, M(SHT[2], SHT[3], .4))
    c.r(6, 27, 157, 27, M(SHT[2], SHT[3], .4))
    for x in range(6, 158):
        d = 9 + int(round(1.2 * np.sin(x * .42) + .8 * np.sin(x * .17 + 2)))
        f = np.sin(x * .42 + .6)
        c.r(x, 45, x, 45 + d, SHT[2] if f > -.3 else SHT[1])
        c.px(x, 45, SHT[4])
        c.px(x, 45 + d, SHT[0])
        c.px(x, 43 + d, '#8c4a40')
    for i, x in enumerate(SEATS):
        x -= 3
        for (y, near) in ((13, 0), (34, 1)):
            c.r(x - 3, y + 7, x + 5, y + 7, SHT[1])                                                          # the plate
            c.r(x + 5, y + 2, x + 6, y + 6, SHT[1])
            c.grid(x - 5, y, "...ooooo...\n.oohhhhhoo.\nohhbbbbbeao\nohbbbbbbbao\nohbbbbbbeao\n.oehbbeaao.\n...ooooo...", {'o': '#6c7681', 'a': '#93a0aa', 'e': '#c3cbcc', 'h': '#ffffff', 'b': '#f0f1ec'})
            c.r(x - 7, y, x - 7, y + 6, TIN[1])                                                              # a knife
            c.px(x - 7, y + 6, OAK[0])
            m = y + 8 if not near else y - 6
            c.r(x + 7, m + 5, x + 12, m + 5, SHT[1])
            c.grid(x + 5, m, ".hhhh..\nhddddao\nohbbaoo\nohbba.o\nohbbaoo\n.oooo..", {'o': '#59636c', 'h': TIN[3], 'b': TIN[2], 'a': TIN[1], 'd': '#3a444c'})            # a tin mug
    W.ring_out(c)
    return c


CHW, CHH, CHX, CHF = 24, 44, 12, 40


def _chair(back=True):
    """a bentwood chair. back: seen from behind, drawn up to the near side of the table. Otherwise from in front, on the far side: only its back shows over the cloth"""
    c = Cv(CHW, CHH)
    if back:
        for x in (4, 17):
            c.r(x, 8, x + 2, CHF, OAK[2])
            c.r(x, 8, x, CHF, OAK[4])
            c.r(x + 2, 20, x + 2, CHF, OAK[1])
        c.r(4, 5, 19, 9, OAK[4])
        c.r(5, 4, 18, 4, OAK[5])
        c.r(4, 9, 19, 9, OAK[2])
        c.r(7, 10, 16, 21, OAK[0])
        c.r(9, 10, 14, 21, OAK[3])
        c.r(9, 10, 9, 21, OAK[4])
        c.r(14, 10, 14, 21, OAK[2])
        c.r(4, 22, 19, 26, OAK[3])
        c.r(4, 22, 19, 22, OAK[5])
        c.r(4, 26, 19, 26, OAK[1])
        c.r(7, 32, 16, 33, OAK[1])
        c.r(7, 32, 16, 32, OAK[3])
    else:
        for x in (4, 17):
            c.r(x, 8, x + 2, CHF, OAK[1])
            c.r(x, 8, x, 24, OAK[3])
        c.r(4, 5, 19, 9, OAK[3])
        c.r(5, 4, 18, 4, OAK[5])
        c.r(4, 9, 19, 9, OAK[1])
        c.r(7, 10, 16, 21, OAK[0])
        c.r(9, 10, 14, 21, OAK[2])
        c.r(9, 10, 9, 21, OAK[3])
        c.r(3, 22, 20, 28, OAK[4])
        c.r(3, 22, 20, 22, OAK[5])
        c.r(3, 28, 20, 29, OAK[1])
    W.ring_out(c)
    return c


def chairs(far=True):
    """six in a row on the far side of the table; or five on the near side, and a place where the sixth has been pulled out. Canvas 164 x 44, foot (82, 40)"""
    c = Cv(TW, CHH)
    for i, x in enumerate(SEATS):
        if not far and i == OUT_AT:
            continue
        c.over(_chair(not far), x - CHX, 0)
    return c


OUT_AT = 4


def chair_out():
    """the one that has been pulled out, and turned a little, as if somebody had just got up. Canvas 40 x 48, foot (20, 43)"""
    w, h, FT = 40, 48, 43
    c = Cv(w, h)
    c.on(poly(w, h, [(8, 24), (26, 21), (32, 29), (15, 33)]), OAK[4])                                       # the seat, turned
    c.on(poly(w, h, [(8, 24), (26, 21), (27, 22), (9, 25)]), OAK[5])
    c.on(poly(w, h, [(8, 24), (15, 33), (15, 36), (8, 27)]), OAK[2])
    c.on(poly(w, h, [(15, 33), (32, 29), (32, 32), (15, 36)]), OAK[3])
    for (x, y0, y1, k) in ((8, 27, 37, 2), (15, 35, 43, 3), (30, 30, 39, 2), (25, 32, 34, 1)):
        c.r(x, y0, x + 2, y1, OAK[k])
        c.r(x + 2, y0, x + 2, y1, OAK[1])
    for (x, y) in ((8, 7), (15, 15)):                                                                   # its back, on the left
        c.r(x, y, x + 2, y + 20, OAK[3])
        c.r(x, y, x, y + 20, OAK[5])
        c.r(x + 2, y, x + 2, y + 20, OAK[1])
    c.on(poly(w, h, [(8, 4), (11, 4), (18, 12), (18, 18), (15, 17), (8, 9)]), OAK[4])
    c.on(poly(w, h, [(8, 4), (11, 4), (18, 12), (16, 12)]), OAK[5])
    c.on(poly(w, h, [(10, 15), (16, 22), (16, 24), (10, 17)]), OAK[3])
    W.ring_out(c)
    return c


def bench():
    """a station's bench, slatted. Canvas 72 x 38, foot (36, 34)"""
    w, h, FT = 72, 38, 34
    c = Cv(w, h)
    for x in (6, 62):
        c.r(x, 8, x + 3, FT, IRN[2])
        c.r(x, 8, x, FT, IRN[4])
        c.r(x + 3, 8, x + 3, FT, IRN[1])
    for y in (4, 9, 14):
        c.r(4, y, 67, y + 3, OAK[3])
        c.r(4, y, 67, y, OAK[5])
        c.r(4, y + 3, 67, y + 3, OAK[1])
    for y in (19, 22, 25):
        c.r(4, y, 67, y + 2, OAK[4])
        c.r(4, y, 67, y, OAK[5])
        c.r(4, y + 2, 67, y + 2, OAK[2])
    c.r(4, 28, 67, 29, OAK[1])
    c.r(35, 28, 37, FT, IRN[1])
    W.ring_out(c)
    return c


def halltable(wedge=False):
    """a small table by the front door. wedge: the cedar wedge on it, standing on its end. Canvas 36 x 38, foot (18, 34)"""
    w, h, FT = 36, 38, 34
    c = Cv(w, h)
    for x in (5, 28):
        c.r(x, 18, x + 2, FT, OAK[2])
        c.r(x, 18, x, FT, OAK[4])
    c.r(3, 9, 32, 17, OAK[4])
    c.r(3, 9, 32, 9, OAK[5])
    c.r(3, 18, 32, 21, OAK[2])
    c.r(3, 18, 32, 18, OAK[1])
    c.r(16, 19, 19, 20, BRS[2])
    c.r(24, 11, 30, 15, SHT[3])
    c.r(24, 15, 30, 15, SHT[1])
    if wedge:
        c.r(13, 14, 18, 14, OAK[2])
        c.grid(9, 2, "..oo..\n.ohbo.\n.ohbo.\n.ohbo.\nohhbbo\nohhbbo\nohhbbo\nohhbbo\nohhbbo\nohhbbo\noccaao\noooooo", {'o': OUT, 'h': '#e2a06a', 'b': '#c47a48', 'c': '#a4603a', 'a': '#8a4c30'})
    W.ring_out(c)
    return c


# ---------------------------------------------------------------- where it all stands: (picture, x, z) in paces from the floor's top left corner
PLACE = [('linen', 1.4, .15), ('counter', 10.41, .25), ('bench', 5.0, 1.05), ('bench', 5.0, 2.35), ('chairs_far', 3.0, 4.55), ('supper', 3.0, 5.95), ('chairs_near', 3.0, 6.6), ('chair_out', 4.3, 7.25), ('halltable', 5.62, 7.72)]
PLACE += [('bed_boots' if (r, i) == (1, 2) else 'bed', 8.38 + i, (3.95, 7.1)[r]) for r in range(2) for i in range(6)]
FEET = {'linen': (LX, LF), 'counter': (KX, KF), 'bed': (BX, BF), 'bed_boots': (BX, BF), 'supper': (TX, TF), 'chairs_far': (TX, CHF), 'chairs_near': (TX, CHF), 'chair_out': (20, 43), 'bench': (36, 34), 'halltable': (18, 34), 'halltable_wedge': (18, 34)}
MAKE = {'linen': linen, 'counter': counter, 'bed': bed, 'bed_boots': lambda: bed(True), 'supper': table12, 'chairs_far': lambda: chairs(True), 'chairs_near': lambda: chairs(False), 'chair_out': chair_out, 'bench': bench, 'halltable': halltable,
        'halltable_wedge': lambda: halltable(True)}
