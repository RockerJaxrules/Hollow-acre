#!/usr/bin/env python3
"""bounds_f.py: what still stood in old pictures by the roads and far out: the eight boundary stones and the share stone, Wickham's notice board, the tables outside the tavern, two
scarecrows, the tree with the dolls, the fire lookout. One art px to one game px, 32 to a pace, light from the upper left."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from wayside_f import *

PAP = '#faf2dc'
BUR = ['#4e3c28', '#7a5f3e', '#a3835a', '#c8aa7a', '#e4cd9e']                            # sacking
RUST = ['#6a341e', '#96502a']
BLK = ['#121118', '#1e1d28', '#2e2d3c', '#444356', '#5f5e74']                            # a Sunday coat


def bound(n):
    """one of the eight stones round the hollow: set by hand, its count cut in it as strokes, five to a row. No two lean, wear or moss alike. Canvas 44 x 62, foot (21, 56)"""
    w, h = 44, 62
    c = Cv(w, h)
    ys, xs = grid(w, h)
    rng = np.random.default_rng(300 + n)
    lean = (-2, 1, 0, 3, -1, 2, -3, 1)[n - 1]
    top = (8, 6, 10, 7, 5, 9, 6, 8)[n - 1]
    u = xs - 21 - lean * (56 - ys) / 48.
    hw = 11.5 + (ys - top) * .055 + nz(w, h, 7, 40 + n) * .9
    crown = top + (np.abs(u) / 12.) ** 2.4 * 6 + ((u > 4) * 4 if n in (3, 6) else 0) + ((u < -5) * 3 if n == 7 else 0)
    face = (np.abs(u) < hw) & (ys >= crown) & (ys <= 56)
    side = face & (u > hw - 4)
    c.on(face, STN[3])
    f = nz(w, h, 6, 60 + n)
    c.on(face & (f > .25), STN[4])
    c.on(face & (f < -.45), STN[2])
    c.on(side, STN[2])
    c.on(side & (f < -.1), STN[1])
    c.on(face & ((ys - crown) < 2), STN[5])
    c.on(face & (u < -hw + 2), STN[5])
    c.on(face & (ys > 53), STN[2])

    def cut(x, y, L):
        for k in range(L):
            X = int(round(x + lean * (56 - (y + k)) / 48.))
            c.px(X, y + k, STN[0])
            c.px(X + 1, y + k, STN[5])
    rows = [n] if n <= 5 else [5, n - 5]
    for r, m in enumerate(rows):
        x0 = 21 - (m * 4 - 2) // 2 - 1
        for k in range(m):
            cut(x0 + k * 4, 20 + r * 14 + int(rng.integers(0, 2)), 9 + int(rng.integers(0, 2)))
    g = nz(w, h, 5, 90 + n) + (ys - 38) * .045 - (u + 4) * .02
    ms = face & (g > .62)
    c.on(ms, MOS[2])
    c.on(ms & (np.roll(~ms, 1, 0) | (f > .3)), MOS[3])
    c.on(ms & np.roll(~ms, -1, 0), MOS[1])
    for _ in range(3):                                                                       # lichen
        a, b = int(rng.integers(12, 30)), int(rng.integers(12, 46))
        if face[b, a] and face[b, a + 2]:
            c.r(a, b, a + 1, b + 1, '#b8a55e')
            c.px(a + 2, b, '#d4c27a')
    return done(c, 58, ((5, 14), (26, 37)), 300 + n)


def share():
    """the share stone: a flat slab in the grass, worn hollow where nine families put down what they brought. Lies flat. Canvas 52 x 30, foot (26, 19)"""
    c = Cv(52, 30)
    ys, xs = grid(52, 30)
    f = nz(52, 30, 6, 8)
    u, v = (xs - 25.5) / 23.5, (ys - 12) / 10.
    d = np.abs(u) ** 2.7 + np.abs(v) ** 2.7 + f * .07
    top = d < 1
    c.on((np.abs(u) ** 2.7 + np.abs((ys - 17) / 10.) ** 2.7 + f * .07 < 1) & ~top, STN[1])
    c.on(top, STN[4])
    c.on(top & (f > .4), STN[5])
    c.on(top & (f < -.4), STN[3])
    k = ((xs - 25) / 13.) ** 2 + ((ys - 12) / 5.5) ** 2 + f * .12
    c.on(k < 1, STN[3])
    c.on(k < .55, STN[2])
    c.on((k < 1) & (k > .74) & (ys < 11), STN[1])
    c.on((k < 1.25) & (k > 1) & (ys > 13), STN[5])
    c.on(top & (v < -.72), STN[5])
    for x, y in ((8, 9), (40, 15), (34, 4), (15, 19)):                                       # moss in its low places
        m = ell(52, 30, x, y, 4, 2) & top
        c.on(m, MOS[2])
        c.on(m & ~np.roll(m, 1, 0), MOS[3])
    W.ring_out(c)
    weeds(c, 27, ((2, 10), (40, 50)), 77)
    return c


def noticeboard():
    """Wickham's notice board: two posts, a small tiled roof, and what the river people pin up: hand bills, a tide table, somebody lost. Canvas 84 x 80, foot (42, 75)"""
    c = Cv(84, 80)
    ys, xs = grid(84, 80)
    for x in (10, 68):
        post(c, x, 14, 74, 6, WTH)
        c.r(x - 1, 70, x + 6, 74, STN[3])
        c.r(x - 1, 70, x + 6, 70, STN[5])
    c.box(12, 20, 71, 56, TRF[1])
    c.r(14, 22, 69, 54, '#6b4b34')
    b = rect(84, 80, 14, 22, 69, 54)
    c.on(b & (nz(84, 80, 4, 9) > .3), '#7a583d')
    c.on(b & (ys == 22), '#3c281f')
    c.on(b & (ys == 23), '#523626')
    c.r(12, 20, 71, 20, TRF[3])
    c.r(12, 56, 71, 57, OAK[1])

    def paper(x, y, w, h, col, ink, pin='#b13a32', head=None, curl=False):
        c.r(x + 1, y + 1, x + w, y + h, '#3c281f')
        c.r(x, y, x + w - 1, y + h - 1, col)
        c.r(x, y + h - 1, x + w - 1, y + h - 1, M(col, '#8a7448', .4))
        if head:
            c.r(x + 1, y + 2, x + w - 2, y + 4, head)
        for k, yy in enumerate(range(y + (6 if head else 3), y + h - 2, 2)):
            c.r(x + 2, yy, x + w - 3 - (k * 5 % 4), yy, ink)
        if curl:
            c.r(x + w - 3, y + h - 3, x + w - 1, y + h - 1, '#6b4b34')
            c.px(x + w - 3, y + h - 3, PAP)
        c.px(x + w // 2, y, pin)
    paper(17, 25, 13, 17, CRM[4], '#6d6257', head='#2f5a62')
    paper(34, 24, 15, 19, PAP, '#8a7d70')
    c.r(37, 27, 45, 35, '#4b4750')                                                           # a face somebody looks for
    c.on(ell(84, 80, 41, 30, 2.4, 3), '#c9b7a4')
    c.r(38, 33, 44, 35, '#c9b7a4')
    c.r(38, 34, 44, 35, '#7c7078')
    paper(53, 25, 14, 12, '#d8b86a', '#6a4c26')
    paper(19, 45, 16, 8, CRM[3], '#6d6257', pin='#3d6a8a')
    paper(52, 40, 12, 13, CRM[4], '#7c7078', curl=True, head='#8f3a30')
    c.r(39, 46, 45, 47, CRM[3])                                                              # torn off, its pin left
    c.px(42, 45, '#b13a32')
    # its roof: two courses of the town's green tiles
    k = poly(84, 80, [(12, 5), (71, 5), (80, 18), (3, 18)])
    c.on(k, TRF[2])
    for y, sh in ((9, 0), (13, 3), (17, 0)):
        c.on(k & (ys == y), TRF[0])
        for x in range(3 + sh, 82, 6):
            c.on(k & (xs == x) & (ys < y) & (ys > y - 4), TRF[1])
    c.on(k & (ys < 7), TRF[4])
    c.on(k & (nz(84, 80, 5, 3) > .5) & (ys % 4 != 1), TRF[3])
    c.r(3, 18, 80, 19, OAK[2])
    c.r(3, 18, 80, 18, OAK[4])
    W.ring_out(c)
    weeds(c, 76, ((4, 22), (62, 80)), 55)
    return c


def table(cloth=False):
    """a trestle table outside the tavern: bare boards and what was left on them, or a checked cloth with a lantern and a pie. Canvas 72 x 52, foot (36, 46)"""
    c = Cv(72, 52)
    ys, xs = grid(72, 52)
    for x in (10, 54):
        for i in range(18):                                                                  # its legs: a cross of two at each end
            c.r(x + int(i * .4), 28 + i, x + 3 + int(i * .4), 28 + i, OAK[3 if x < 30 else 2])
            c.r(x + 7 - int(i * .4), 28 + i, x + 9 - int(i * .4), 28 + i, OAK[2 if x < 30 else 1])
    beam(c, 14, 58, 36, 3)
    c.box(3, 13, 68, 27, OAK[4])
    for y in (16, 20, 24):
        c.r(4, y, 67, y, OAK[2])
        c.r(4, y + 1, 67, y + 1, OAK[5])
    for x, y in ((18, 14), (47, 18), (30, 22), (60, 23)):
        c.r(x, y, x + 5, y, OAK[3])
    c.r(3, 26, 68, 29, OAK[3])
    c.r(3, 26, 68, 26, OAK[5])
    c.r(3, 29, 68, 29, OAK[1])
    if cloth:
        k = rect(72, 52, 12, 12, 59, 25)
        dr = (xs >= 12) & (xs <= 59) & (ys > 25) & (ys <= 34 + np.where((xs // 6) % 2 == 0, 1, 0))
        for m, a, b in ((k, PAP, RED[3]), (dr, CRM[3], RED[2])):
            c.on(m, a)
            c.on(m & ((xs // 4) % 2 == 0), M(a, b, .45))
            c.on(m & ((ys // 3) % 2 == 0), M(a, b, .45))
            c.on(m & ((ys // 3) % 2 == 0) & ((xs // 4) % 2 == 0), b)
        c.on(dr & (ys == 26), PAP)
        c.on(dr & ~np.roll(dr, -1, 0), RED[1])
        c.box(17, 7, 25, 19, IRN[2])                                                         # a lantern, not lit
        c.r(19, 10, 23, 16, '#94765a')
        c.r(19, 10, 20, 16, '#c0a07a')
        c.r(18, 5, 24, 6, IRN[3])
        c.r(21, 2, 21, 4, IRN[1])
        c.on(ell(72, 52, 40, 18, 8, 4), IRN[3])                                              # a pie, a slice gone
        c.on(ell(72, 52, 40, 17, 7, 3), '#b87a3c')
        c.on(ell(72, 52, 40, 16, 6, 2), '#dba45a')
        c.on(poly(72, 52, [(41, 16), (47, 18), (43, 21)]), '#6a2a34')
        c.px(38, 16, '#7a4420')
        c.px(41, 15, '#7a4420')
    else:
        for x, y in ((15, 12), (41, 15), (53, 10)):                                          # enamel mugs, a blue rim
            c.box(x, y, x + 5, y + 6, PAP)
            c.r(x + 1, y + 1, x + 1, y + 5, '#ffffff')
            c.r(x + 4, y + 1, x + 4, y + 5, CRM[2])
            c.r(x, y, x + 5, y, HAR[2])
            c.r(x + 1, y + 1, x + 4, y + 1, '#4a2c1c')
            c.grid(x + 6, y + 2, "aa.\n..a\naa.", {'a': CRM[3]})
        c.r(27, 17, 35, 22, CRM[4])                                                          # cards, face down, and one turned up
        c.r(28, 18, 34, 21, HAR[2])
        c.r(30, 20, 35, 24, PAP)
        c.px(32, 22, RED[2])
    W.ring_out(c)
    weeds(c, 47, ((8, 20), (52, 66)), 31)
    return c


def scare(k):
    """a scarecrow. The first is a sack with a stitched smile in a farmer's coat; the second wears a Sunday coat, and hangs its head like someone tired; the third has a pail for a hat. Canvas 72 x 98, foot (36, 92)"""
    w, h = 72, 98
    c = Cv(w, h)
    ys, xs = grid(w, h)
    rng = np.random.default_rng(17 + k)
    post(c, 34, 14, 92, 5, WTH)
    c.r(34, 86, 38, 92, WTH[1])
    ay = 36
    beam(c, 6, 65, ay, 4, WTH)
    sun = k == 1
    G = ['#23333c', '#33505c', '#48707c', '#6a95a0', '#94b8bc'] if not k else BLK if k == 1 else ['#4a2f1a', '#7a4c22', '#a86c2c', '#c98d3e', '#e3b464']
    # what hangs from the arms: sleeves, their ends open, straw out of them
    for s_ in (-1, 1):
        a, b = (9, 27) if s_ < 0 else (45, 63)
        dro = 4 if sun else 1
        for x in range(a, b + 1):
            e = abs(x - 36) / 27.
            y0, y1 = 33 + int(e * dro), 43 + int(e * (dro + 5))
            c.r(x, y0, x, y1, G[2 if s_ < 0 else 1])
            c.px(x, y0, G[4 if s_ < 0 else 3])
            c.r(x, y1 - 1, x, y1, G[0])
        for i in range(9):
            x = (a - 1 - i % 4) if s_ < 0 else (b + 1 + i % 4)
            c.r(x, 36 + i + dro, x, 38 + i + dro, ('#c89a3e', '#e6c063', '#94702c')[i % 3])
    # the body
    hem = 70 if not sun else 78
    bw = np.where(ys < 40, 9 + (ys - 32) * .5, 13 + (ys - 40) * (.05 if not sun else .09))
    B = (np.abs(xs - 36) < bw) & (ys >= 32) & (ys < hem + ((xs * 5) % 7 < 3) * 3 - ((xs * 3) % 11 < 2) * 3)
    c.on(B, G[2])
    c.on(B & (xs < 28), G[3])
    c.on(B & (xs > 44), G[1])
    c.on(B & (np.abs(xs - 24) < 1), G[4])
    c.on(B & ((xs == 31) | (xs == 42)) & (ys > 46), G[1])
    c.on(B & ~np.roll(B, -2, 0), G[0])
    if not sun:
        for x, y, q, col in ((26, 58, 6, '#a9683a'), (41, 47, 5, '#7c8a4c')):                # patches
            c.r(x, y, x + q, y + q, col)
            for i in range(0, q + 1, 2):
                for a, b in ((x + i, y - 1), (x + i, y + q + 1), (x - 1, y + i), (x + q + 1, y + i)):
                    c.px(a, b, CRM[4])
        c.r(24, 64, 48, 66, ROP[2])                                                          # a rope for a belt
        c.r(24, 64, 48, 64, ROP[3])
        c.r(38, 67, 39, 74, ROP[1])
        c.r(35, 38, 36, 62, G[0])
        for y in (42, 49, 56):
            c.r(37, y, 38, y + 1, CRM[4])
    else:
        c.on(poly(w, h, [(31, 32), (41, 32), (36, 50)]), CRM[3])                             # a shirt front that was white
        c.on(poly(w, h, [(35, 34), (38, 34), (38, 48), (36, 50), (34, 48)]), BLK[0])
        c.on(poly(w, h, [(27, 32), (32, 32), (35, 52), (30, 46)]), G[3])
        c.on(poly(w, h, [(45, 32), (40, 32), (37, 52), (42, 46)]), G[1])
        for y in (55, 62, 69):
            c.r(37, y, 38, y + 1, IRN[4])
        c.box(46, 40, 50, 44, CRM[4])                                                        # a paper flower
        c.px(48, 42, RED[2])
    for i in range(16):                                                                      # straw below
        x = 25 + i + int(rng.integers(0, 7))
        c.r(x, hem - 2, x, hem + 3 + int(rng.integers(0, 6)), ('#c89a3e', '#e6c063', '#94702c')[i % 3])
    post(c, 34, hem + 4, 92, 5, WTH, False)
    # its head
    hy, hx = (21, 36) if not sun else (25, 33)
    H = ell(w, h, hx, hy, 10, 11)
    c.on(H, BUR[3])
    c.on(H & (xs > hx + 3), BUR[2])
    c.on(H & (xs < hx - 4) & (ys < hy + 2), BUR[4])
    c.on(H & (ys > hy + 7), BUR[1])
    c.on(H & ((xs + ys) % 5 == 0) & (nz(w, h, 4, 4 + k) > 0), BUR[2])
    c.r(hx - 5, hy + 10, hx + 5, hy + 12, ROP[2])
    c.r(hx - 5, hy + 10, hx + 5, hy + 10, ROP[3])
    c.r(hx + 2, hy + 13, hx + 3, hy + 17, ROP[1])
    if not sun:
        for x in (hx - 5, hx + 3):                                                           # button eyes, one a size too large
            c.box(x - 1, hy - 3, x + 2 + (x > hx), hy + (1 if x > hx else 0), '#3a2a34')
            c.px(x, hy - 2, '#8a7a90')
        for i, x in enumerate(range(hx - 6, hx + 7, 2)):                                     # the smile: one thread, seven stitches
            y = hy + 4 + (1, 2, 3, 3, 3, 2, 1)[i]
            c.r(x, y, x + 1, y, '#4a2c22')
            c.r(x, y - 1, x, y + 1, '#4a2c22')
        if k == 2:                                                                           # the pail, its handle under the chin
            c.on(poly(w, h, [(25, 15), (47, 15), (44, 2), (28, 2)]), IRN[2])
            c.on(poly(w, h, [(27, 14), (33, 14), (34, 3), (29, 3)]), IRN[4])
            c.r(42, 3, 44, 14, IRN[1])
            c.r(24, 14, 48, 16, IRN[3])
            c.r(24, 16, 48, 16, IRN[1])
            c.r(29, 7, 44, 7, IRN[1])
            for q in range(15):
                c.px(25 - (1 if 3 < q < 11 else 0), 17 + q, IRN[1])
            c.r(39, 9, 42, 12, RUST[1])
            c.r(40, 11, 41, 14, RUST[0])
        else:
            c.on(ell(w, h, 36, 13, 19, 4), '#94702c')
            c.on(ell(w, h, 36, 12, 19, 3), '#d8ac50')
            c.on(ell(w, h, 34, 11, 16, 2), '#eccb7c')
            c.on(ell(w, h, 36, 8, 9, 6) & (ys < 12), '#d8ac50')
            c.on(ell(w, h, 33, 8, 5, 5) & (ys < 12), '#eccb7c')
            c.on(ell(w, h, 43, 8, 3, 5) & (ys < 12), '#a87e34')
            c.r(27, 10, 45, 12, RED[2])
            c.r(27, 10, 45, 10, RED[3])
            for x in (19, 24, 50, 54):
                c.px(x, 15, '#94702c')
                c.px(x + 1, 16, '#94702c')
    else:
        for x in (hx - 5, hx + 2):                                                           # no eyes: two seams, sewn shut
            c.r(x - 1, hy + 1, x + 3, hy + 1, '#4a2c22')
            for i in (0, 2):
                c.r(x + i, hy, x + i, hy + 2, '#4a2c22')
        c.r(hx - 3, hy + 6, hx + 3, hy + 6, '#6a4a36')
        c.on(ell(w, h, hx, hy - 6, 16, 3), BLK[1])
        c.r(hx - 15, hy - 7, hx + 12, hy - 7, BLK[3])
        c.on(rect(w, h, hx - 9, hy - 17, hx + 9, hy - 7), BLK[2])
        c.on(rect(w, h, hx - 9, hy - 17, hx - 6, hy - 7), BLK[4])
        c.on(rect(w, h, hx + 5, hy - 17, hx + 9, hy - 7), BLK[1])
        c.r(hx - 8, hy - 18, hx + 8, hy - 18, BLK[3])
        c.r(hx - 9, hy - 10, hx + 9, hy - 8, '#5c2430')
    W.ring_out(c)
    weeds(c, 93, ((26, 34), (38, 46)), 70 + k)
    return c


def firewatch(lit_=False):
    """the fire lookout on Thorne's side of the hollow: a hut with windows all round on four splayed legs, a stair that turns five times inside them. Canvas 150 x 356, foot (75, 348)"""
    w, h, cx, gd = 150, 356, 75, 347
    c = Cv(w, h)
    ys, xs = grid(w, h)
    t1 = 112
    lx = lambda s_, y: cx + s_ * (36 + (y - t1) * 28 / (gd - t1))
    bx = lambda s_, y: cx + s_ * (22 + (y - t1) * 18 / (gd - t1))

    def ln(p, q, wd, R, i):
        n = int(max(abs(q[0] - p[0]), abs(q[1] - p[1]))) or 1
        for e in range(n + 1):
            x, y = int(round(p[0] + (q[0] - p[0]) * e / n)), int(round(p[1] + (q[1] - p[1]) * e / n))
            if abs(q[0] - p[0]) > abs(q[1] - p[1]):
                c.r(x, y, x, y + wd - 1, R[i])
                c.px(x, y, R[min(5, i + 1)])
            else:
                c.r(x, y, x + wd - 1, y, R[i])
                c.px(x, y, R[min(5, i + 1)])
    LV = [t1 + 6, 164, 212, 262, 312]
    for s_ in (-1, 1):
        ln((bx(s_, t1), t1), (bx(s_, gd - 14), gd - 14), 5, OAK, 1)
    for y in LV[1:]:
        ln((bx(-1, y), y - 4), (bx(1, y), y - 4), 3, OAK, 1)
    for i, (y0, y1) in enumerate(zip(LV, LV[1:] + [gd - 2])):                                # the stair: one flight to each storey
        s_ = 1 if i % 2 else -1
        a, b = (cx - s_ * 17, y0 + 2), (cx + s_ * 17, y1 - 2)
        for e in range(0, 15):
            x, y = int(a[0] + (b[0] - a[0]) * e / 14), int(a[1] + (b[1] - a[1]) * e / 14)
            c.r(x - 4, y, x + 4, y + 1, OAK[4])
            c.r(x - 4, y + 2, x + 4, y + 2, OAK[1])
        for d in (-6, 5):
            ln((a[0] + d, a[1] - 10), (b[0] + d, b[1] - 10), 2, WTH, 3)
        c.box(int(b[0]) - 9, y1 - 2, int(b[0]) + 8, y1 + 2, OAK[3])
    for y0, y1 in zip(LV, LV[1:] + [gd - 10]):
        ln((lx(-1, y0), y0), (lx(1, y1), y1), 3, OAK, 3)
        ln((lx(1, y0), y0), (lx(-1, y1), y1), 3, OAK, 2)
    for y in LV:
        x0, x1 = int(lx(-1, y)), int(lx(1, y))
        c.box(x0 - 3, y - 3, x1 + 3, y + 3, OAK[3])
        c.r(x0 - 2, y - 2, x1 + 2, y - 2, OAK[5])
        c.r(x0 - 2, y + 2, x1 + 2, y + 2, OAK[1])
        for x in (x0, x1):
            c.px(x, y, IRN[3])
    for s_ in (-1, 1):
        for y in range(t1, gd - 5):
            x = int(round(lx(s_, y)))
            c.r(x - 5, y, x + 4, y, OUT)
        for y in range(t1, gd - 5):
            x = int(round(lx(s_, y)))
            c.r(x - 4, y, x + 3, y, OAK[3])
            c.r(x - 4, y, x - 3, y, OAK[5])
            c.r(x + 2, y, x + 3, y, OAK[1])
            if (y * 7) % 31 == 0:
                c.r(x - 1, y, x, y + 5, OAK[2])
        x = int(lx(s_, gd))
        c.box(x - 9, gd - 9, x + 8, gd, STN[3])
        c.r(x - 8, gd - 8, x + 7, gd - 8, STN[5])
        c.r(x + 4, gd - 7, x + 7, gd - 1, STN[1])
    # the walk round it, and its rail
    c.box(18, t1 - 6, 131, t1 + 3, OAK[3])
    c.r(19, t1 - 5, 130, t1 - 4, OAK[5])
    c.r(19, t1 + 2, 130, t1 + 2, OAK[1])
    for x in range(24, 130, 9):
        c.r(x, t1 - 3, x, t1 + 1, OAK[2])
    # the hut
    c.box(32, 48, 117, t1 - 6, SPR_[2])
    for y in range(80, t1 - 6, 6):
        c.r(33, y, 116, y + 4, SPR_[3])
        c.r(33, y, 116, y, SPR_[4])
        c.r(33, y + 5, 116, y + 5, SPR_[1])
    c.r(108, 49, 116, t1 - 7, SPR_[1])
    c.r(33, 50, 116, 54, SPR_[1])
    gl = GLASS if not lit_ else None
    for x in (36, 56, 76, 96):
        c.box(x, 55, x + 17, 77, CRM[3])
        c.r(x + 2, 57, x + 15, 75, '#26323e' if not lit_ else '#c98b46')
        if lit_:
            c.r(x + 2, 57, x + 15, 63, '#a8682e')
            c.r(x + 4, 66, x + 13, 72, '#ecb868')
        else:
            for i in range(5):
                c.r(x + 4 + i, 71 - i * 3, x + 5 + i, 73 - i * 3, '#5d7684')
        c.r(x + 8, 57, x + 9, 75, CRM[2])
        c.r(x + 2, 66, x + 15, 66, CRM[2])
        c.r(x, 78, x + 17, 79, CRM[4])
    c.r(82, 68, 87, 75, '#1d1a22')                                                           # the back of a chair and a long glass on its stand
    c.r(60, 64, 67, 65, '#1d1a22')
    c.r(63, 66, 63, 75, '#1d1a22')
    for x in range(20, 131, 11):                                                             # rail
        c.r(x, t1 - 24, x + 2, t1 - 6, OAK[4])
        c.r(x + 2, t1 - 24, x + 2, t1 - 6, OAK[2])
    c.r(18, t1 - 26, 131, t1 - 23, OAK[4])
    c.r(18, t1 - 26, 131, t1 - 26, OAK[5])
    c.r(18, t1 - 23, 131, t1 - 23, OAK[1])
    c.r(18, t1 - 16, 131, t1 - 15, OAK[3])
    # its hat
    k = poly(w, h, [(75, 8), (132, 48), (17, 48)])
    c.on(k, OXR[2])
    c.on(k & (xs < 75 - (ys - 8) * .3), OXR[3])
    c.on(k & (xs > 75 + (ys - 8) * .75), OXR[1])
    for y in range(14, 48, 6):
        c.on(k & (ys == y), OXR[0])
        c.on(k & (ys == y + 1), OXR[4] if y < 30 else OXR[3])
        for x in range(17 + (y % 12) // 2, 134, 9):
            c.on(k & (xs == x) & (ys > y) & (ys < y + 6), OXR[1])
    c.r(15, 48, 134, 50, OAK[2])
    c.r(15, 48, 134, 48, OAK[4])
    c.box(72, 4, 77, 9, IRN[2])
    c.r(74, 2, 75, 4, IRN[3])
    W.ring_out(c)
    weeds(c, 350, ((2, 20), (54, 70), (124, 146)), 41)
    return c


def dolltree(k=0):
    """a dead tree somebody has hung with dolls, all of them facing the path. The trees are our own dead ones (plants_f.py). Foot as that picture's"""
    from PIL import Image
    p = os.path.join(HERE, '../../../spr/v3/plants/%s.png' % ('deadoak_b', 'deadtree_b')[k])
    a = np.asarray(Image.open(p).convert('RGBA'))
    h, w = a.shape[:2]
    c = Cv(w, h)
    c.a[...] = a
    solid = a[..., 3] > 0
    HAIR = ('#7a4a2a', '#2c2430', '#c9a24a', '#8f3a30', '#5a4a44')
    DRS = (RED, HAR, CRM, VR, OXR)
    n = 3 * k
    cols = [int(w * f) for f in ((.16, .3, .44, .62, .74, .86), (.1, .24, .38, .66, .82, .93))[k]]
    for i, x in enumerate(cols):
        hit = [y for y in range(int(h * .2), int(h * .62)) if solid[y, x] and not solid[min(h - 1, y + 1):min(h - 1, y + 9), x].any()]
        if not hit:
            continue
        y = hit[-1]
        L = (9, 16, 11, 20, 8, 13)[i]
        c.r(x, y, x, y + L, ROP[2])
        y += L
        R, H = DRS[n % 5], HAIR[n % 5]
        c.on(ell(w, h, x, y + 4, 4, 4), H)                                                   # hair, a china face, a dress, two legs
        c.on(ell(w, h, x, y + 5, 3, 3), '#e8d6c2')
        c.px(x - 1, y + 5, '#1c161a')
        c.px(x + 1, y + 5, '#1c161a' if n != 2 else '#e8d6c2')
        for k in range(10):
            q = 2 + k * .42
            c.r(int(x - q), y + 9 + k, int(x + q), y + 9 + k, R[3])
            c.px(int(x - q), y + 9 + k, R[4])
            c.px(int(x + q), y + 9 + k, R[1])
        c.r(x - 6, y + 11, x - 3, y + 11, '#e8d6c2')
        c.r(x + 3, y + 11, x + 6, y + 11, '#cbb6a2')
        c.r(x - 2, y + 19, x - 2, y + 22, '#e8d6c2')
        if n != 3:
            c.r(x + 2, y + 19, x + 2, y + 22, '#cbb6a2')
        n += 1
    W.ring_out(c)
    return c



def workbench():
    """the workbench in the yard, under no roof: thick boards on two trestles, a vice at its end, a board with saw, hammer and plane, a box of nails, shavings. Canvas 100 x 76, foot (50, 71)"""
    c = Cv(100, 76)
    ys, xs = grid(100, 76)
    c.box(16, 4, 83, 38, WTH[3])                                                             # the tool board
    for y in (12, 20, 28, 36):
        c.r(17, y, 82, y, WTH[1])
        c.r(17, y + 1, 82, y + 1, WTH[4])
    c.r(16, 4, 83, 5, WTH[5])
    c.r(16, 4, 17, 38, WTH[4])
    c.r(82, 4, 83, 38, WTH[2])
    k = poly(100, 76, [(22, 13), (46, 17), (46, 20), (22, 24)])                              # a hand saw
    c.on(k, IRN[4])
    c.on(k & (ys < 16), '#c9ced2')
    for x in range(23, 46, 3):
        c.px(x, 24 - (x - 22) // 6, IRN[2])
    c.on(ell(100, 76, 49, 18, 4, 5) & ~ell(100, 76, 49, 18, 1.6, 2.4), OXR[3])
    c.r(57, 10, 63, 13, IRN[3])                                                              # a hammer, a square, a drawknife
    c.r(57, 10, 63, 10, IRN[4])
    c.r(59, 14, 60, 29, OAK[4])
    c.r(60, 14, 60, 29, OAK[2])
    c.r(68, 9, 69, 27, IRN[4])
    c.r(68, 26, 78, 27, IRN[4])
    c.r(69, 10, 69, 25, IRN[2])
    c.r(74, 9, 76, 18, OXR[3])
    c.r(75, 19, 75, 23, IRN[3])
    for x in (12, 80):                                                                       # its legs
        c.box(x, 49, x + 7, 71, OAK[3])
        c.r(x + 1, 50, x + 2, 70, OAK[5])
        c.r(x + 6, 50, x + 6, 70, OAK[1])
    c.r(20, 52, 79, 60, '#4a3a30')
    c.box(19, 60, 80, 63, OAK[2])
    c.r(20, 60, 79, 60, OAK[4])
    c.box(26, 52, 42, 60, OXR[2])                                                            # what's kept under it
    c.r(27, 53, 41, 53, OXR[4])
    c.r(32, 51, 36, 52, IRN[2])
    c.box(52, 53, 70, 60, OAK[4])
    c.r(53, 55, 69, 55, OAK[2])
    c.box(5, 38, 94, 50, OAK[4])                                                             # the top
    c.r(6, 39, 93, 39, OAK[5])
    c.r(6, 42, 93, 42, OAK[3])
    c.r(6, 45, 93, 45, OAK[2])
    c.r(6, 46, 93, 46, OAK[5])
    c.r(6, 49, 93, 49, OAK[1])
    c.r(66, 40, 72, 41, OAK[2])
    c.box(0 + 2, 34, 14, 41, IRN[2])                                                         # the vice
    c.r(3, 35, 13, 35, IRN[4])
    c.r(7, 41, 9, 47, IRN[1])
    c.r(3, 46, 12, 47, IRN[3])
    c.box(28, 34, 44, 40, OAK[3])                                                            # a plane, its blade up, and what came out of it
    c.r(29, 35, 43, 35, OAK[5])
    c.r(34, 30, 36, 35, IRN[4])
    c.on(ell(100, 76, 41, 32, 2, 2.5), OAK[2])
    for x, y in ((48, 40), (52, 43), (57, 40), (46, 44)):
        c.on(ell(100, 76, x, y, 2.4, 1.8) & ~ell(100, 76, x + .6, y + .4, 1.1, .8), PAP if x % 2 else OAK[5])
    c.box(76, 35, 88, 41, HAR[2])                                                            # a tin of nails
    c.r(77, 35, 87, 36, IRN[1])
    for x in (78, 81, 83, 86):
        c.r(x, 33, x, 36, IRN[4])
    W.ring_out(c)
    weeds(c, 72, ((8, 24), (76, 94)), 19)
    return c


def ninenames():
    """Lower Marrow's stone: a broad slab with nine names cut deep, three by three, and at its foot the place where a tenth was chiselled out. Canvas 96 x 84, foot (48, 78)"""
    w, h = 96, 84
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.box(6, 68, 89, 78, STN[3])
    c.r(7, 69, 88, 70, STN[5])
    c.r(7, 76, 88, 77, STN[1])
    f = nz(w, h, 7, 12)
    k = (xs >= 14) & (xs <= 81) & (ys >= 8 + ((xs - 47.5) / 34.) ** 2 * 7) & (ys <= 68)
    c.on(k, STN[3])
    c.on(k & (f > .3), STN[4])
    c.on(k & (f < -.5), STN[2])
    c.on(k & ~np.roll(k, 2, 0), STN[5])
    c.on(k & (xs < 16), STN[5])
    c.on(k & (xs > 77), STN[1])
    c.on(k & (xs > 76) & (xs < 78), STN[2])
    rng = np.random.default_rng(5)
    for r in range(3):
        for q in range(3):
            x, y = 20 + q * 19, 20 + r * 10
            L = (13, 15, 11, 14, 12, 15, 12, 14, 13)[r * 3 + q]
            i = 0
            while i < L:                                                                     # letters too small to read, each a cut of its own
                m = int(rng.integers(1, 3))
                c.r(x + i, y, x + i + m - 1, y + 4, STN[0])
                c.r(x + i, y + 5, x + i + m - 1, y + 5, STN[5])
                if m > 1:
                    c.px(x + i + 1, y + int(rng.integers(1, 4)), STN[3])
                i += m + 1
    s = rect(w, h, 34, 51, 61, 60) & (np.abs((ys - 55.5) / 5.5) ** 3 + np.abs((xs - 47.5) / 14.5) ** 3 + f * .3 < 1.05)  # the tenth
    c.on(s, STN[1])
    c.on(s & ((xs * 2 + ys * 3) % 7 < 2), STN[4])
    c.on(s & ((xs * 5 + ys * 2) % 11 < 2), STN[0])
    c.on(s & ~np.roll(s, -1, 0), STN[5])
    g = nz(w, h, 6, 21) + (ys - 50) * .05 - (xs - 30) * .012
    m = (k | rect(w, h, 6, 68, 89, 78)) & (g > .95) & ~s
    c.on(m, MOS[2])
    c.on(m & np.roll(~m, 1, 0), MOS[3])
    c.on(m & np.roll(~m, -1, 0), MOS[1])
    W.ring_out(c)
    weeds(c, 79, ((6, 26), (40, 52), (70, 90)), 44)
    return c


GLASS = ['#26323e', '#5d7684']
SPR_ = SPRUCE = ['#2b2320', '#4a3a30', '#665040', '#836a54', '#a0866a', '#bda486']
FEET = dict([('bound_%d' % n, (21, 56)) for n in range(1, 9)], dolltree=(106, 164), dolltree_b=(62, 118), workbench=(50, 71), ninenames=(48, 78), scare_c=(36, 92), share=(26, 19), noticeboard=(42, 75), trestle=(36, 46), trestle_b=(36, 46), scare_a=(36, 92), scare_b=(36, 92), firewatch=(75, 348))
MAKE = dict([('bound_%d' % n, L(lambda n=n: bound(n))) for n in range(1, 9)], share=L(share), noticeboard=L(noticeboard), trestle=L(table), trestle_b=L(lambda: table(True)),
            scare_a=L(lambda: scare(0)), scare_b=L(lambda: scare(1)), firewatch=firewatch, scare_c=L(lambda: scare(2)), dolltree=L(dolltree), dolltree_b=L(lambda: dolltree(1)), workbench=L(workbench),
            ninenames=L(ninenames))
