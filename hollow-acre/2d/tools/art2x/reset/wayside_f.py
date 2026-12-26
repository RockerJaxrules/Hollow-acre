#!/usr/bin/env python3
"""wayside_f.py: what stands by the roads, the water and the old places: grave markers, a hearth without its house, dry walls, a den of boughs, boats and nets, the fish stall,
Wickham's lamps and bell, Greyfield's gate, the mine's mouth and lift, a swing, a scale, garden beds. One art px to one game px, 32 to a pace, light from the upper left."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from town2_f import *
from homes_f import PLA, TAR
from road_f import text, wide
from wick_f import frame, lamp2, TIL, TIM, SIL, TRF
from country_f import apple, APL, AGR, applecrate

ROP = ['#5e4c30', '#8a7448', '#b39a66', '#d8c088']
CHR = ['#151318', '#24212a', '#38343e', '#544e58', '#77707a', '#9c949a']                 # burnt


def poly_on(c, pts, col):
    k = poly(c.w, c.h, pts)
    c.on(k, col)
    return k


def post(c, x, y0, y1, w=5, R=OAK, top=True):
    c.r(x, y0, x + w - 1, y1, R[3])
    c.r(x, y0, x + 1, y1, R[4])
    c.r(x + w - 1, y0, x + w - 1, y1, R[1])
    if w > 4:
        c.r(x + w - 2, y0, x + w - 2, y1, R[2])
    if top:
        c.r(x, y0, x + w - 1, y0, R[5])


def beam(c, x0, x1, y, w=4, R=OAK):
    c.r(x0, y, x1, y + w - 1, R[3])
    c.r(x0, y, x1, y, R[5])
    c.r(x0, y + w - 1, x1, y + w - 1, R[1])


def done(c, foot=None, spots=(), seed=1):
    W.ring_out(c)
    if foot is not None:
        weeds(c, foot, spots, seed)
    return c


# ---------------------------------------------------------------- old graves by the road
def marker_a():
    """two boards and a nail: a cross somebody made in one evening. Canvas 26 x 38, foot (13, 34)"""
    c = Cv(26, 38)
    post(c, 11, 4, 33, 5, WTH)
    beam(c, 4, 21, 11, 5, WTH)
    c.r(11, 11, 15, 15, WTH[3])
    c.px(13, 13, IRN[0])
    c.r(12, 20, 12, 27, WTH[2])
    c.r(11, 28, 15, 33, MOS[2])
    c.r(11, 28, 12, 31, MOS[3])
    return done(c, 35, ((4, 11), (15, 22)), 1)


def marker_b():
    """the same, going over; one arm has dropped at its end. Canvas 30 x 36, foot (14, 32)"""
    c = Cv(30, 36)
    for i in range(27):
        x = 11 + int(i * .26)
        c.r(x, 32 - i, x + 4, 32 - i, WTH[3])
        c.px(x, 32 - i, WTH[5])
        c.px(x + 4, 32 - i, WTH[1])
    for i in range(19):
        y = 10 + int(i * .34)
        c.r(6 + i, y, 6 + i, y + 4, WTH[3])
        c.px(6 + i, y, WTH[5])
        c.px(6 + i, y + 4, WTH[1])
    c.px(15, 15, IRN[0])
    c.r(11, 28, 15, 32, MOS[2])
    return done(c, 33, ((3, 10), (17, 25)), 2)


def marker_c():
    """a small stone, its words gone. Canvas 28 x 34, foot (14, 30)"""
    c = Cv(28, 34)
    ys, xs = grid(28, 34)
    k = (ell(28, 34, 14, 13, 8.5, 8.5) & (ys <= 13)) | rect(28, 34, 6, 13, 22, 29)
    c.on(k, STN[3])
    c.on(k & (xs > 17), STN[2])
    c.on(k & (nz(28, 34, 7, 3) > .55), STN[4])
    c.on(k & ~np.roll(k, 1, 0) | (k & ~np.roll(k, 1, 1)), STN[5])
    c.on(k & ~np.roll(k, -1, 1), STN[1])
    for y, a, z in ((13, 10, 18), (16, 9, 16), (19, 10, 17)):
        c.r(a, y, z, y, STN[1])
        c.r(a + 1, y + 1, z, y + 1, STN[4])
    c.grid(16, 22, "..o\n.o.\n.oo\no..\no..", {'o': STN[0]})
    c.r(6, 27, 12, 29, MOS[2])
    c.r(6, 26, 9, 27, MOS[3])
    return done(c, 31, ((2, 9), (19, 26)), 3)


# ---------------------------------------------------------------- a hearth without its house
def hearth():
    """the chimney that is left when the rest has burnt: fieldstone, its breast open, one iron pot still on the crane. Canvas 72 x 130, foot (36, 122)"""
    c = Cv(72, 130)
    ys, xs = grid(72, 130)
    prof = np.where(ys < 66, 13, np.where(ys < 82, 13 + (ys - 66) * .7, 25))
    k = (np.abs(xs - 36) <= prof) & (ys >= 9) & (ys <= 121)
    rag = 9 + (np.array([0, 3, 1, 6, 2, 8, 4, 1, 5, 9, 12, 7])[((xs // 3) % 12).astype(int)]) * (xs > 28)
    k &= ys >= rag
    S3.rubble(c, k, FLD, 21, course=8)
    shade(c, k & (xs > 36 + prof * .45), .78)
    f = nz(72, 130, 14, 22)
    c.on(k & (ys < 40) & (f > .3) & (c.a[..., 0] > 150), FLD[2])
    c.on(Y.edge(k), OUT)
    q = (ell(72, 130, 36, 94, 14, 10) & (ys <= 94)) | rect(72, 130, 22, 94, 50, 118)                          # its mouth
    c.on(ell(72, 130, 36, 93, 17, 13) & (ys <= 94) & ~q, FLD[4])
    for i in range(-14, 15, 5):
        c.r(36 + i, 80 + abs(i) // 3, 36 + i, 84 + abs(i) // 3, FLD[1], ell(72, 130, 36, 93, 17, 13) & ~q)
    c.on(q, OUT)
    q2 = (ell(72, 130, 36, 95, 13, 10) & (ys <= 95)) | rect(72, 130, 23, 95, 49, 117)
    c.on(q2, '#1b161c')
    c.on(q2 & (ys > 110), '#2c2428')
    for x in (28, 34, 41):
        c.r(x, 113, x + 5, 115, CHR[3])
        c.r(x, 113, x + 5, 113, CHR[4])
    c.r(26, 90, 40, 91, IRN[2], q2)                                                         # the crane and the pot
    c.r(38, 91, 38, 97, IRN[3], q2)
    c.on(ell(72, 130, 38, 102, 6, 5) & q2, IRN[2])
    c.r(32, 98, 44, 99, IRN[3], q2)
    c.px(34, 101, IRN[4])
    c.box(10, 117, 62, 122, FLD[3])                                                          # the hearthstone
    c.r(11, 118, 61, 118, FLD[5])
    c.r(40, 119, 40, 121, FLD[1])
    W.ring_out(c)
    t = Cv(72, 130)                                                                          # stones come down
    for (x, y, a, b) in ((9, 121, 6, 4), (17, 123, 4, 3), (62, 122, 6, 5), (53, 124, 4, 3)):
        kk = ell(72, 130, x, y - b, a, b)
        t.on(kk, FLD[3])
        t.on(kk & (xs + ys * 1.4 < x + (y - b) * 1.4 - 2), FLD[5])
        t.on(kk & (xs - x + (ys - y + b) * 1.4 > a * .5), FLD[1])
    W.ring_out(t)
    c.over(t)
    weeds(c, 125, ((8, 20), (26, 34), (46, 60)), 23)
    return c


def drywall(v=0):
    """a dry-stone wall, two paces of it, laid to run on: its left edge meets another's right. v=1: a stretch that has let go. Canvas 72 x 42, foot (0, 36)"""
    c = Cv(72, 42)
    ys, xs = grid(72, 42)
    rng = np.random.default_rng(31 + v)
    y1 = 35
    top = lambda x: 11 if not v else 11 + (14 * np.exp(-((x - 38) / 13.) ** 2))
    k = np.zeros((42, 72), bool)
    row, y = 0, y1
    while y > 12:
        hh = (7, 6, 6, 5)[min(3, row)]
        x = -int(rng.integers(0, 6)) if row % 2 else 0
        while x < 68:
            L = int(rng.integers(8, 15))
            if row == 0 and x + L > 60:
                L = 68 - x
            xm = min(67, max(0, x + L // 2))
            if y - hh + 1 >= top(xm) - 1:
                a, z = max(0, x), min(67, x + L - 1)
                if z > a:
                    t = int(rng.choice((2, 3, 3, 4)))
                    c.r(a, y - hh + 1, z, y, OUT)
                    c.r(a + (x > 0), y - hh + 2, z - (z < 67), y - 1, FLD[t])
                    c.r(a + (x > 0), y - hh + 2, z - (z < 67), y - hh + 2, FLD[min(5, t + 1)])
                    c.r(a + (x > 0), y - 1, z - (z < 67), y - 1, FLD[max(0, t - 1)])
                    if rng.random() < .3:
                        c.r(a + 2, y - hh + 2, a + 5, y - hh + 3, MOS[3])
            x += L
        y -= hh
        row += 1
    x = 0
    while x < 68:                                                                            # copes, on edge
        L = int(rng.integers(6, 10))
        ty = int(top(min(67, x + L // 2)))
        if ty < 15:
            kk = ell(72, 42, x + L / 2 - .5, ty + 1, L / 2, 5) & (ys <= ty + 3)
            c.on(kk, OUT)
            kk = ell(72, 42, x + L / 2 - .5, ty + 1, L / 2 - 1, 4) & (ys <= ty + 2)
            c.on(kk, FLD[3])
            c.on(kk & (ys < ty), FLD[5])
            c.on(kk & (xs > x + L * .7), FLD[2])
        x += L
    if v:
        t = Cv(72, 42)
        for (x, y, a, b) in ((27, 37, 5, 4), (38, 38, 6, 4), (48, 37, 5, 3)):
            kk = ell(72, 42, x, y - b, a, b)
            t.on(kk, FLD[3])
            t.on(kk & (ys < y - b), FLD[4])
            t.on(kk & (xs > x + 2), FLD[2])
        W.ring_out(t)
        c.over(t)
    k = c.m.copy()
    e = k & ~np.roll(k, 1, 0)
    c.on(np.roll(e, -1, 0) & ~k & (ys < 40), OUT)
    c.r(0, 36, 67, 36, OUT)
    weeds(c, 38, ((4, 14), (44, 58)), 33 + v)
    return c


def den():
    """boughs leaned on a ridge pole, bracken over them: it was somebody's. Canvas 100 x 72, foot (50, 65)"""
    c = Cv(100, 72)
    ys, xs = grid(100, 72)
    k = poly(100, 72, [(50, 6), (54, 6), (94, 64), (6, 64)])
    c.on(k, OAK[1])
    rng = np.random.default_rng(41)
    for i in range(26):
        x1 = 6 + i * 3.52
        x0 = 44 + i * .5
        R = (OAK, WTH, BRN)[int(rng.integers(0, 10)) // 4]
        R = OAK if R is BRN else R
        for q in range(-int(rng.integers(0, 4)), 60):
            y = 6 + q
            x = x0 + (x1 - x0) * q / 58.
            if 0 <= y < 65:
                X = int(round(x))
                c.r(X, y, X + 2, y, R[3 if i < 15 else 2])
                c.px(X, y, R[5 if i < 13 else 3])
                c.px(X + 2, y, R[1])
    q = poly(100, 72, [(47, 30), (53, 30), (62, 64), (36, 64)])
    c.on(q, OUT)
    q = poly(100, 72, [(48, 33), (52, 33), (60, 64), (38, 64)])
    c.on(q, '#17131b')
    c.on(q & (ys > 58), '#3a2e24')
    W.ring_out(c)
    t = Cv(100, 72)
    for i in range(70):                                                                      # bracken, gone rust
        y = int(rng.integers(14, 62))
        hw = (y - 6) * .68
        x = int(50 + rng.uniform(-hw, hw))
        if q[min(71, y), min(99, max(0, x))]:
            continue
        cc = (('#7a4a24', '#a8692e', '#cf9040'), ('#5e5a2a', '#84813a', '#aeb052'))[int(rng.random() < .35)]
        t.grid(x - 3, y, "..c....\n.bcb.b.\nabbbbba\n.a.a.a.", {'a': cc[0], 'b': cc[1], 'c': cc[2]}, c.m)
    c.over(t)
    weeds(c, 66, ((4, 18), (66, 80), (86, 96)), 42)
    return c


def swing():
    """two seats on chains; one of them hangs by the left chain only. Canvas 112 x 96, foot (56, 90)"""
    c = Cv(112, 96)
    for (x0, x1, y1, R) in ((22, 10, 89, IRN), (22, 32, 86, IRN), (90, 80, 86, IRN), (90, 102, 89, IRN)):
        frame(c, x0, 8, x1, y1, [IRN[0], IRN[1], IRN[2 if y1 == 86 else 3], IRN[3], IRN[4], IRN[4]], 4)
    c.box(14, 5, 98, 10, IRN[3])
    c.r(15, 6, 97, 6, IRN[4])
    c.r(15, 9, 97, 9, IRN[1])
    for x in (38, 52, 64):
        for y in range(11, 66):
            c.px(x + (y % 4 > 1), y, IRN[4] if y % 4 < 2 else IRN[1])
    for y in range(11, 60):
        c.px(78 + (y % 4 > 1), y, IRN[4] if y % 4 < 2 else IRN[1])
    W.ring_out(c)
    t = Cv(112, 96)
    t.r(36, 65, 55, 68, RED[3])
    t.r(36, 65, 55, 65, RED[4])
    t.r(36, 68, 55, 68, RED[1])
    for i in range(17):
        t.r(64 + i // 4, 65 + i, 67 + i // 4, 65 + i, RED[2])
        t.px(64 + i // 4, 65 + i, RED[4])
    W.ring_out(t)
    c.over(t)
    for x in (40, 66):
        c.r(x, 90, x + 14, 91, '#6b5a3a')
        c.r(x + 2, 89, x + 11, 89, '#7c6946')
    weeds(c, 92, ((4, 14), (26, 36), (78, 90), (98, 106)), 51)
    return c


# ---------------------------------------------------------------- the water's edge
def _hull(t, x0, x1, y0, y1, R, bow=1):
    """a boat's side: (x0..x1) along its rail, y0 the rail, y1 its keel"""
    ys, xs = grid(t.w, t.h)
    u = (xs - (x0 + x1) / 2.) / ((x1 - x0) / 2.)
    rail = y0 - 4 * np.abs(u) ** 2.5
    keel = y1 - (y1 - y0) * np.clip(np.abs(u), 0, 1) ** 4 * .85
    k = (np.abs(u) <= 1) & (ys >= rail) & (ys <= keel)
    t.on(k, R[3])
    t.on(k & (ys > keel - 5), R[2])
    for q in (.36, .68):
        t.on(k & (np.abs(ys - (rail + (keel - rail) * q)) < .55), R[1])
        t.on(k & (np.abs(ys - 1 - (rail + (keel - rail) * q)) < .55), R[4])
    t.on(k & (u > .72), R[2])
    t.on(k & (ys < rail + 2.6), OAK[4])
    t.on(k & (ys < rail + 1), OAK[5])
    return k, rail


def boat(afloat=False):
    """a punt drawn up on the bank, its oars shipped, a bailer in it. Afloat it lies five pixels deep and the water
    draws a line round it. Canvas 96 x 44, foot (48, 38)"""
    c = Cv(96, 44)
    ys, xs = grid(96, 44)
    u = (xs - 48) / 42.
    kin = (np.abs(u) < 1) & (ys > 9 - 4 * np.abs(u) ** 2.5 + 3 * np.abs(u)) & (ys < 20)                       # the far side, seen inside
    c.on(kin, HAR[1])
    c.on(kin & (ys < 12), OAK[3])
    c.on(kin & (ys > 15), '#2a3440')
    for x in (30, 60):
        c.r(x, 11, x + 6, 19, OAK[3])
        c.r(x, 11, x + 6, 11, OAK[5])
        c.r(x + 6, 11, x + 6, 19, OAK[1])
    _hull(c, 4, 92, 17, 37, HAR)
    W.ring_out(c)
    t = Cv(96, 44)
    for i in range(62):
        y = 15 - int(i * .13)
        t.r(18 + i, y, 18 + i, y + 1, OAK[4] if i < 48 else HAR[4])
        if i > 48:
            t.r(18 + i, y - 1, 18 + i, y + 2, CRM[3])
    W.ring_out(t)
    c.over(t)
    if afloat:
        low = np.where((c.a[..., 3] > 0).any(0), 43 - (c.a[::-1, :, 3] > 0).argmax(0), -1)
        c.a[ys > 33] = 0
        for x in range(96):
            y = min(33, low[x])
            if low[x] < 0 or (x * 7) % 23 in (3, 4):
                continue
            c.px(x, y, '#0f2c40')
            if (x * 5) % 31 > 6:
                c.px(x, y + 1, '#8fbccb')
        for x0, x1, y in ((10, 30, 37), (44, 74, 38), (80, 90, 36), (3, 9, 34)):
            c.r(x0, y, x1, y, '#5d92a8')
        return c
    weeds(c, 40, ((8, 20), (34, 46), (70, 86)), 61)
    return c


def nets():
    """a net hung to dry on two poles, its floats along the top. Canvas 92 x 76, foot (46, 70)"""
    c = Cv(92, 76)
    post(c, 6, 6, 69, 5)
    post(c, 81, 8, 69, 5)
    for x in range(8, 85):
        y = 12 + int(round(7 * np.sin((x - 8) / 76. * np.pi)))
        c.px(x, y, ROP[2])
        c.px(x, y + 1, ROP[0])
    W.ring_out(c)
    t = Cv(92, 76)
    ys, xs = grid(92, 76)
    tp = 13 + 7 * np.sin((xs - 8) / 76. * np.pi)
    lo = 52 + 5 * np.sin(xs / 7.) + 4 * np.sin(xs / 3.1)
    k = (xs > 11) & (xs < 80) & (ys > tp) & (ys < lo)
    sag = ys - tp
    m = (((xs + sag) % 6 < 1) | ((xs - sag) % 6 < 1)) & k
    t.on(m, ROP[1])
    t.on(m & (xs < 46), ROP[2])
    t.on(k & (np.abs(ys - lo) < 1.6), ROP[0])
    for x in range(14, 80, 9):
        y = int(13 + 7 * np.sin((x - 8) / 76. * np.pi))
        t.on(ell(92, 76, x, y + 1, 3, 3), OUT)
        t.on(ell(92, 76, x, y + 1, 2, 2), (RED[3], CRM[3])[x % 2])
    for x, y in ((30, 40), (52, 47)):                                                        # a leaf of weed left in it
        t.r(x, y, x, y + 7, MOS[3])
        t.r(x + 1, y + 2, x + 1, y + 5, MOS[2])
    c.over(t)
    weeds(c, 72, ((3, 16), (76, 90)), 62)
    return c


def eeltrap():
    """a lath pot with its mouth to you. Canvas 40 x 30, foot (20, 25)"""
    c = Cv(40, 30)
    ys, xs = grid(40, 30)
    k = rect(40, 30, 10, 7, 36, 24) & (ys > 7 + (np.abs(xs - 24) / 14.) ** 4 * 2)
    c.on(k, OAK[3])
    for y in range(8, 25, 4):
        c.r(10, y, 36, y, OAK[5], k)
        c.r(10, y + 1, 36, y + 2, OAK[4], k)
        c.r(10, y + 3, 36, y + 3, '#241c1c', k)
    for x in (18, 27, 35):
        c.r(x, 7, x + 1, 24, OAK[2], k)
        c.r(x, 7, x, 24, OAK[4], k)
    c.on(ell(40, 30, 10, 16, 6, 9), OAK[4])
    c.on(ell(40, 30, 10, 16, 5, 8), OAK[2])
    c.on(ell(40, 30, 10, 16, 4, 7), '#1c161a')
    for i in range(-6, 7, 3):
        c.r(6, 16 + i, 13, 16 + i, ROP[1], ell(40, 30, 10, 16, 4, 7))
    W.ring_out(c)
    t = Cv(40, 30)
    P_ = [(28, 6), (31, 3), (36, 4), (38, 9), (38, 24)]
    for (p, q) in zip(P_, P_[1:]):
        n = max(abs(q[0] - p[0]), abs(q[1] - p[1]))
        for i in range(n + 1):
            t.px(int(p[0] + (q[0] - p[0]) * i / n), int(p[1] + (q[1] - p[1]) * i / n), ROP[3])
    c.over(t)
    return c


def coil():
    """rope, coiled down on the boards. Canvas 34 x 22, foot (17, 18)"""
    c = Cv(34, 22)
    ys, xs = grid(34, 22)
    for i, (y, r_) in enumerate(((14, 13), (11, 12), (8, 11))):
        k = ell(34, 22, 16, y, r_, r_ * .42)
        c.on(k, ROP[1])
        c.on(k & (xs < 16 + (y - ys) * 2), ROP[2])
        c.on(k & ((xs + ys * 2) % 5 == 0), ROP[0])
        c.on(k & ~np.roll(k, 1, 0), ROP[3])
        c.on(k & ~np.roll(k, -1, 0), ROP[0])
    c.on(ell(34, 22, 16, 8, 5, 2), '#241c1c')
    for i in range(9):
        c.r(26 + i // 2, 14 + i // 2, 28 + i // 2, 15 + i // 2, ROP[2])
    return done(c)


def rack():
    """split fish on a rail, drying. Canvas 84 x 70, foot (42, 64)"""
    c = Cv(84, 70)
    for x in (8, 67):
        frame(c, x - 2, 63, x + 5, 6, OAK, 4)
        frame(c, x + 11, 63, x + 4, 6, OAK, 4)
    c.box(3, 10, 80, 14, OAK[3])
    c.r(4, 11, 79, 11, OAK[5])
    c.r(4, 13, 79, 13, OAK[1])
    W.ring_out(c)
    for i, x in enumerate(range(18, 68, 9)):
        t = Cv(84, 70)
        L = (26, 30, 22, 28, 25, 31)[i]
        t.r(x + 2, 11, x + 3, 17, ROP[2])
        for q in range(L):
            hw = (1.2 + 3 * np.sin(min(1, q / (L * .72)) * np.pi * .92)) if q < L * .76 else 1 + (q - L * .76) * .75
            hw = int(round(hw))
            t.r(x + 2 - hw, 17 + q, x + 3 + hw, 17 + q, (HAR[3], SIL[3])[i % 2])
            t.r(x + 2 - hw, 17 + q, x + 2 - hw // 2, 17 + q, (HAR[4], SIL[4])[i % 2])
            t.px(x + 3 + hw, 17 + q, HAR[1])
            if hw >= 3 and q % 4 == 1:
                t.r(x + 1, 17 + q, x + 3, 17 + q, '#c98a6a')
        W.ring_out(t)
        c.over(t)
    weeds(c, 66, ((4, 16), (66, 78)), 63)
    return c


def dock():
    """boards out over the water, seen from above: 62 px wide; it runs on into another. Canvas 70 x 140, its middle (35, 70). Flat."""
    c = Cv(70, 140)
    rng = np.random.default_rng(71)
    y = 2
    for x in (6, 58):
        c.r(x, 0, x + 5, 139, OAK[1])
    while y < 137:
        hh = 8
        j = int(rng.integers(0, 3))
        t = int(rng.choice((2, 3, 3, 3, 4)))
        a, z = 2 + j, 66 - int(rng.integers(0, 3))
        c.r(a, y, z, y + hh - 1, OUT)
        c.r(a + 1, y, z - 1, y + hh - 2, WTH[t])
        c.r(a + 1, y, z - 1, y, WTH[min(5, t + 1)])
        c.r(a + 1, y + hh - 2, z - 1, y + hh - 2, WTH[max(0, t - 1)])
        for x in (9, 60):
            c.px(x, y + 3, IRN[0])
        if rng.random() < .5:
            q = int(rng.integers(12, 44))
            c.r(q, y + 3, q + int(rng.integers(6, 14)), y + 3, WTH[max(0, t - 1)])
        y += hh
    W.ring_out(c)
    for x in (0, 62):                                                                        # mooring posts, three a side
        for y in (18, 66, 114):
            t = Cv(70, 140)
            t.on(ell(70, 140, x + 4, y, 3, 3), OAK[4])
            t.r(x + 1, y, x + 7, y + 10, OAK[3])
            t.r(x + 1, y, x + 2, y + 10, OAK[4])
            t.r(x + 7, y, x + 7, y + 10, OAK[1])
            t.on(ell(70, 140, x + 4, y, 3, 2), OAK[5])
            t.r(x + 1, y + 5, x + 7, y + 7, ROP[2])
            t.r(x + 1, y + 6, x + 7, y + 6, ROP[0])
            W.ring_out(t)
            c.over(t)
    return c


def halt_deck(edge=True):
    """a station's platform, seen from above, its front edge on posts, a white line along it: what the No. 9 stops at. Without its
    edge it is the row behind, whose boards run on under the next. Canvas 212 x 100, foot (106, 92). Flat."""
    c = Cv(212, 100)
    rng = np.random.default_rng(81)
    x = 1
    end = 80 if edge else 98
    c.r(0, 1, 211, 84 if edge else 99, WTH[1])
    while x < 211:                                                                           # boards run toward you
        ww = 9
        y = 1
        while y < end:
            L = int(rng.integers(26, 60))
            t = int(rng.choice((2, 3, 3, 3, 4)))
            z = min(end, y + L)
            q = min(210, x + ww - 2)
            c.r(x, y, q, z, WTH[t])
            c.r(x, y, x, z, WTH[min(5, t + 1)])
            c.r(q, y, q, z, WTH[max(0, t - 1)])
            c.r(x, z, q, z, WTH[0])
            c.px(x + 3, y + 2, IRN[0])
            c.px(x + 3, z - 2, IRN[0])
            y = z + 1
        x += ww
    if not edge:
        c.r(0, 0, 211, 0, OUT)
        c.r(0, 0, 0, 99, OUT)
        c.r(211, 0, 211, 99, OUT)
        return c
    f = nz(212, 100, 12, 82)
    ys, xs = grid(212, 100)
    ln = (ys >= 66) & (ys <= 71) & (xs > 0) & (xs < 211)
    c.on(ln & (f > -.55), CRM[3])
    c.on(ln & (f > .5), CRM[4])
    c.r(0, 80, 211, 86, OUT)
    c.r(0, 81, 211, 85, OAK[3])
    c.r(0, 81, 211, 81, OAK[5])
    c.r(0, 85, 211, 85, OAK[1])
    c.r(0, 87, 211, 95, '#1b161a')
    for x in range(8, 212, 32):
        c.box(x, 85, x + 7, 96, OAK[3])
        c.r(x + 1, 86, x + 2, 95, OAK[4])
        c.r(x + 6, 86, x + 6, 95, OAK[1])
    c.r(0, 0, 211, 0, OUT)
    c.r(0, 0, 0, 86, OUT)
    c.r(211, 0, 211, 86, OUT)
    weeds(c, 98, ((18, 30), (70, 84), (140, 152), (188, 202)), 83)
    return c


def stall():
    """the fish stall: a striped cloth, a tray of ice, a scale, FISH on the board. Canvas 108 x 100, foot (54, 94)"""
    c = Cv(108, 100)
    ys, xs = grid(108, 100)
    for x in (8, 95):
        post(c, x, 20, 93, 5)
    c.r(14, 32, 94, 62, '#2a2224')
    c.r(14, 32, 94, 36, '#1c161a')
    for i, (x, col) in enumerate(((24, HAR[3]), (36, SIL[3]), (72, HAR[3]), (84, SIL[3]))):   # what hangs at the back
        c.r(x, 36, x, 39, ROP[2])
        c.r(x - 2, 40, x + 2, 52, col)
        c.r(x - 2, 40, x - 1, 52, M(col, '#ffffff', .3))
        c.r(x - 3, 53, x + 3, 54, col)
    # the counter
    c.box(6, 62, 101, 93, OAK[2])
    for y in (68, 77, 86):
        c.r(7, y - 5, 100, y + 2, OAK[3])
        c.r(7, y - 5, 100, y - 5, OAK[4])
        c.r(7, y + 3, 100, y + 3, OAK[1])
    c.box(4, 58, 103, 64, OAK[4])
    c.r(5, 59, 102, 59, OAK[5])
    c.r(5, 63, 102, 63, OAK[1])
    c.box(10, 52, 74, 60, IRN[4])                                                            # ice, and what lies on it
    c.r(11, 53, 73, 59, '#dfeaea')
    c.on(rect(108, 100, 11, 53, 73, 59) & ((xs * 3 + ys * 5) % 7 < 2), '#b3cbd0')
    for i, x in enumerate((13, 28, 43, 58)):
        R = (HAR, OXR)[i % 2]
        c.grid(x, 52, "...bbbbb....c\n.bbbbbbbbb.cc\nbobaaaaaabbc.\n.aaaaaaaaaacc\n...aaaaa....c", {'a': R[4], 'b': R[2], 'c': R[2], 'o': '#fff6dc'})
    c.box(80, 44, 96, 58, SIL[3])                                                            # the scale
    c.on(ell(108, 100, 88, 50, 6, 6), CRM[4])
    c.on(ell(108, 100, 88, 50, 6, 6) & ~ell(108, 100, 88, 50, 5, 5), IRN[2])
    c.r(88, 46, 88, 50, RED[2])
    c.r(78, 41, 98, 43, IRN[4])
    # its cloth
    for i in range(12):
        x0, x1 = 3 + i * 8.6, 3 + (i + 1) * 8.6
        a0, a1 = 12 + i * 7.1, 12 + (i + 1) * 7.1
        k = poly(108, 100, [(a0, 6), (a1, 6), (x1, 28), (x0, 28)])
        R = CRM if i % 2 else VR
        c.on(k, R[4 if i < 8 else 3])
        kk = ell(108, 100, (x0 + x1) / 2 - .5, 28, 4.2, 6) & (ys >= 28)
        c.on(kk, R[3 if i < 8 else 2])
        c.on(kk & ~np.roll(kk, -1, 0), R[1])
    c.r(11, 5, 97, 6, CRM[4])
    c.box(40, 72, 68, 86, '#2c4a49')
    text(c, 54 - wide('FISH') // 2, 75, 'FISH', '#f2e6c0')
    W.ring_out(c)
    weeds(c, 96, ((2, 14), (48, 60), (92, 104)), 91)
    return c


VR = ['#1c3a38', '#2a5450', '#3c726a', '#549084', '#7db0a0', '#b0d0c0']


def wlamp(lit_=False):
    """Wickham's lamp: a ship's lantern on a driftwood post with rope round it. Canvas 40 x 96, foot (14, 90)"""
    c = Cv(40, 96)
    for y in range(8, 90):
        x = 11 + int(round(1.4 * np.sin(y / 13.)))
        c.r(x, y, x + 5, y, WTH[3])
        c.r(x, y, x + 1, y, WTH[5 if y % 11 else 4])
        c.r(x + 4, y, x + 5, y, WTH[1])
        if y % 17 == 5:
            c.r(x + 2, y, x + 3, y + 2, WTH[2])
    for y in (58, 61, 64, 67):
        c.r(10, y, 18, y + 1, ROP[3])
        c.r(10, y + 1, 18, y + 1, ROP[1])
    for i in range(18):
        y = 14 - int(3 * np.sin(i / 17. * np.pi / 2))
        c.r(14 + i, y, 14 + i, y + 2, WTH[4])
        c.px(14 + i, y + 2, WTH[2])
    W.ring_out(c)
    lamp2(c, 29, 14, lit_)
    c.r(9, 84, 11, 89, MOS[2])
    weeds(c, 92, ((4, 11), (18, 27)), 101)
    return c


def bell():
    """the river bell: green bronze under a lid of tiles, its rope tied off. Canvas 80 x 122, foot (40, 116)"""
    c = Cv(80, 122)
    ys, xs = grid(80, 122)
    c.box(12, 98, 67, 116, FLD[3])
    S3.rubble(c, rect(80, 122, 13, 99, 66, 115), FLD, 111, course=8)
    c.box(9, 94, 70, 99, FLD[4])
    c.r(10, 95, 69, 95, FLD[5])
    for x in (15, 58):
        post(c, x, 34, 94, 7, TIM[:], False)
    frame(c, 20, 52, 32, 40, TIM, 4)
    frame(c, 60, 52, 48, 40, TIM, 4)
    c.box(12, 34, 67, 40, TIM[3])
    c.r(13, 35, 66, 35, TIM[5])
    c.r(13, 39, 66, 39, TIM[1])
    k = poly(80, 122, [(24, 10), (56, 10), (76, 34), (4, 34)])
    shingles(c, k, TIL, 112, lambda x, y: 3.7 - x / 55, course=6, wide=(6, 7, 8))
    c.on(Y.edge(k), OUT)
    c.r(3, 34, 77, 36, OUT)
    c.r(4, 35, 76, 35, TIM[4])
    c.r(22, 8, 58, 11, OUT)
    c.r(23, 9, 57, 10, TIL[4])
    B = ['#16332e', '#24544a', '#3a7a69', '#5a9c86', '#8bbfa6', '#c4e0c8']
    pr = {}
    for y in range(44, 80):
        q = (y - 44) / 35.
        pr[y] = 7 + 6 * q + 8 * max(0, q - .62) ** 1.3 * 2.2 if y > 47 else 4 + (y - 44)
        hw = int(round(pr[y]))
        c.r(40 - hw, y, 40 + hw, y, B[2])
        c.r(40 - hw + 1, y, 40 - hw // 2, y, B[3])
        c.r(40 - int(hw * .75), y, 40 - int(hw * .55), y, B[5])
        c.r(40 + hw // 2, y, 40 + hw, y, B[1])
    for y in (54, 70):
        hw = int(round(pr[y]))
        c.r(40 - hw, y, 40 + hw, y, B[4])
        c.r(40 - hw, y + 1, 40 + hw, y + 1, B[0])
    c.r(37, 40, 43, 44, IRN[2])
    c.on(ell(80, 122, 40, 82, 3, 3), IRN[2])
    c.r(40, 84, 40, 92, ROP[2])
    W.ring_out(c)
    for i in range(24):
        c.px(41 + i, 90 - int(4 * np.sin(i / 23. * np.pi)) + (i > 18), ROP[3])
    c.r(63, 86, 66, 93, ROP[2])
    c.r(63, 88, 66, 88, ROP[0])
    c.r(63, 91, 66, 91, ROP[0])
    weeds(c, 118, ((6, 18), (60, 74)), 113)
    return c


# ---------------------------------------------------------------- Greyfield's gate
def gate():
    """two stone piers and their urns, iron between them higher than anybody climbs; the bow over it is bare, with four holes where a word was. Canvas 152 x 124, foot (76, 118)"""
    c = Cv(152, 124)
    ys, xs = grid(152, 124)
    G_ = ['#2a2b33', '#474953', '#686a70', '#8a8b8a', '#aaaaa2', '#c9c7b8']
    for q in range(-49, 50):                                                                 # the bow
        y = 26 - int(round(12 * np.sqrt(1 - (q / 52.) ** 2)))
        c.r(76 + q, y, 76 + q, y + 8, IRN[1])
        c.px(76 + q, y, IRN[4])
        c.px(76 + q, y + 1, IRN[3])
        c.r(76 + q, y + 7, 76 + q, y + 8, IRN[3])
    for q in (-24, -8, 8, 24):
        y = 26 - int(round(12 * np.sqrt(1 - (q / 52.) ** 2)))
        c.r(76 + q, y + 3, 76 + q + 1, y + 4, '#0f0e14')
    for s_ in (-1, 1):                                                                       # two leaves
        for i in range(8):
            x = 76 + s_ * (4 + i * 6)
            top = 40 - int(8 * np.cos(i / 7. * np.pi / 2))
            c.r(x, top, x + 1, 114, IRN[2])
            c.r(x, top, x, 114, IRN[4 if s_ < 0 else 3])
            c.grid(x - 1, top - 5, ".aa.\naaaa\n.bb.\n.bb.\nbbbb", {'a': IRN[4], 'b': IRN[2]})
        for y in (52, 78, 108):
            a, z = (76 - 48, 75) if s_ < 0 else (77, 76 + 48)
            c.r(a, y, z, y + 3, IRN[2])
            c.r(a, y, z, y, IRN[4])
            c.r(a, y + 3, z, y + 3, IRN[0])
        for i in range(3):                                                                   # rings between the rails
            x = 76 + s_ * (14 + i * 13)
            k = ell(152, 124, x, 67, 7, 9) & ~ell(152, 124, x, 67, 5, 7)
            c.on(k, IRN[3])
            c.on(k & (xs < x), IRN[4])
    k = ell(152, 124, 76, 82, 6, 6)                                                          # a chain, a lock the size of a loaf
    for i in range(-10, 11, 3):
        c.r(76 + i, 74 + abs(i) // 4, 77 + i, 75 + abs(i) // 4, IRN[4])
    c.r(70, 80, 82, 90, T.GLD[1])
    c.r(70, 80, 82, 80, T.GLD[3])
    c.r(70, 80, 71, 90, T.GLD[2])
    c.r(75, 83, 77, 87, OUT)
    W.ring_out(c)
    for x in (6, 122):
        t = Cv(152, 124)
        k = rect(152, 124, x, 30, x + 23, 117)
        S3.rubble(t, k, G_, 121 + x, course=10)
        shade(t, k & (xs > x + 16), .78)
        t.on(Y.edge(k), OUT)
        for (y0, y1, e) in ((24, 30, 3), (108, 118, 2)):
            t.box(x - e, y0, x + 23 + e, y1, G_[4])
            t.r(x - e + 1, y0 + 1, x + 22 + e, y0 + 1, G_[5])
            t.r(x - e + 1, y1 - 1, x + 22 + e, y1 - 1, G_[1])
        t.r(x + 5, 21, x + 18, 24, G_[3])                                                     # an urn
        t.r(x + 9, 17, x + 14, 21, G_[2])
        kk = ell(152, 124, x + 11.5, 11, 9, 7)
        t.on(kk, G_[3])
        t.on(kk & (xs < x + 9), G_[5])
        t.on(kk & (xs > x + 15), G_[1])
        t.r(x + 2, 5, x + 21, 7, G_[4])
        t.r(x + 2, 5, x + 21, 5, G_[5])
        W.ring_out(t)
        c.over(t)
    rng = np.random.default_rng(123)
    t = Cv(152, 124)                                                                         # ivy on the left pier
    for i in range(90):
        f_ = rng.random()
        x, y = 8 + int(rng.integers(0, 12) * (1 - f_ * .3)), 116 - int(f_ * 74)
        t.grid(x, y, ".a.\naab\n.b.", {'a': (MOS, TRF)[i % 2][3], 'b': MOS[1]}, c.m)
    c.over(t)
    weeds(c, 120, ((2, 14), (30, 44), (56, 70), (92, 108), (140, 150)), 124)
    return c


# ---------------------------------------------------------------- the quarry and the mine
def mineportal():
    """timber and stone round a dark hole; a board says MINE, another is nailed across. Canvas 112 x 108, foot (56, 102)"""
    c = Cv(112, 108)
    ys, xs = grid(112, 108)
    k = (ell(112, 108, 56, 62, 50, 54) & (ys <= 62)) | rect(112, 108, 6, 62, 106, 101)
    S3.rubble(c, k, FLD, 131, course=11)
    shade(c, k & (xs > 78), .78)
    shade(c, k & (ys < 20) & (xs > 50), .86)
    c.on(Y.edge(k), OUT)
    for x in range(12, 100, 7):                                                              # turf hangs over its brow
        y = 62 - int(54 * np.sqrt(max(0, 1 - ((x - 56) / 50.) ** 2)))
        c.grid(x - 3, y - 2, "..a..a..\n.aabaab.\naabbabba\n.b.bb.b.\n..b..b..", {'a': TRF[4 if x < 60 else 3], 'b': TRF[2]})
    c.box(26, 38, 85, 101, OAK[1])
    c.box(33, 46, 78, 101, '#0f0d13')
    for i, (x0, x1, y0) in enumerate(((38, 73, 54), (43, 68, 61))):                           # frame behind frame, going in
        c.r(x0, y0, x1, y0 + 2, ('#3a2e2a', '#241d20')[i])
        for x in (x0, x1 - 2):
            c.r(x, y0, x + 2, 100, ('#3a2e2a', '#241d20')[i])
    for x in (27, 79):
        c.box(x - 1, 42, x + 6, 101, OAK[3])
        c.r(x, 43, x + 1, 100, OAK[5])
        c.r(x + 5, 43, x + 5, 100, OAK[1])
    c.box(20, 34, 91, 44, OAK[3])
    c.r(21, 35, 90, 35, OAK[5])
    c.r(21, 43, 90, 43, OAK[1])
    for x in (24, 87):
        c.px(x, 38, IRN[0])
    c.box(38, 20, 73, 33, WTH[3])
    c.r(39, 21, 72, 21, WTH[5])
    c.r(39, 32, 72, 32, WTH[1])
    text(c, 56 - wide('MINE') // 2, 23, 'MINE', OAK[0])
    for i in range(52):                                                                      # the board across it
        y = 74 + int(i * .24)
        c.r(30 + i, y - 1, 30 + i, y + 7, OUT)
        c.r(30 + i, y, 30 + i, y + 6, WTH[3])
        c.px(30 + i, y, WTH[5])
        c.px(30 + i, y + 6, WTH[1])
    for x in (44, 64):                                                                       # rails come out of it
        c.r(x, 96, x + 1, 104, IRN[4])
        c.r(x + 2, 96, x + 2, 104, IRN[1])
    c.r(40, 101, 70, 103, OAK[2])
    W.ring_out(c)
    weeds(c, 104, ((4, 22), (90, 108)), 132)
    return c


def minelift():
    """the cage: a head frame of four timbers, a wheel, a barred box on one cable. Canvas 96 x 112, foot (48, 106)"""
    c = Cv(96, 112)
    ys, xs = grid(96, 112)
    c.r(24, 40, 72, 104, '#15121a')
    for x in (18, 71):
        c.box(x, 14, x + 7, 105, OAK[3])
        c.r(x + 1, 15, x + 2, 104, OAK[5])
        c.r(x + 6, 15, x + 6, 104, OAK[1])
    frame(c, 26, 34, 40, 18, OAK, 4)
    frame(c, 71, 34, 57, 18, OAK, 4)
    c.box(10, 8, 86, 16, OAK[3])
    c.r(11, 9, 85, 9, OAK[5])
    c.r(11, 15, 85, 15, OAK[1])
    k = ell(96, 112, 48, 26, 12, 12)                                                         # the wheel
    c.on(k, IRN[1])
    c.on(ell(96, 112, 48, 26, 11, 11), IRN[3])
    c.on(ell(96, 112, 48, 26, 8, 8), '#1a161e')
    for an in range(6):
        for r_ in range(9):
            c.px(int(round(48 + r_ * np.cos(an * np.pi / 3 + .3))), int(round(26 + r_ * np.sin(an * np.pi / 3 + .3))), IRN[4])
    c.on(ell(96, 112, 48, 26, 2, 2), IRN[4])
    c.r(47, 37, 48, 52, IRN[4])
    c.r(49, 37, 49, 52, IRN[0])
    c.box(28, 52, 67, 58, IRN[3])                                                            # the cage
    c.r(29, 53, 66, 53, IRN[4])
    c.r(29, 59, 66, 100, '#241e26')
    for x in range(29, 68, 5):
        c.r(x, 58, x + 1, 100, IRN[3])
        c.r(x + 1, 58, x + 1, 100, IRN[1])
    for y in (72, 88):
        c.r(29, y, 66, y + 1, IRN[4])
        c.r(29, y + 2, 66, y + 2, IRN[0])
    c.box(28, 99, 67, 104, IRN[3])
    c.r(29, 100, 66, 100, IRN[4])
    c.box(12, 102, 84, 108, STN[3])
    c.r(13, 103, 83, 103, STN[5])
    c.r(13, 107, 83, 107, STN[1])
    c.box(80, 56, 90, 78, IRN[2])                                                            # its lever
    c.r(81, 57, 89, 57, IRN[4])
    c.r(85, 48, 86, 66, IRN[4])
    c.r(83, 45, 88, 49, RED[3])
    c.r(84, 78, 86, 102, OAK[2])
    W.ring_out(c)
    weeds(c, 110, ((6, 18), (78, 92)), 133)
    return c


# ---------------------------------------------------------------- the orchard, the school yard, the gardens
def applescale():
    """a clock scale in its frame, a pan of apples on it. Canvas 60 x 82, foot (30, 76)"""
    c = Cv(60, 82)
    ys, xs = grid(60, 82)
    for x in (6, 48):
        post(c, x, 8, 75, 6)
    c.box(3, 5, 56, 11, OAK[3])
    c.r(4, 6, 55, 6, OAK[5])
    c.r(4, 10, 55, 10, OAK[1])
    c.r(29, 11, 30, 15, IRN[3])
    for r_, col in ((11, OUT), (10, T.GLD[2]), (8, CRM[4])):
        c.on(ell(60, 82, 30, 25, r_, r_), col)
    c.on(ell(60, 82, 30, 25, 10, 10) & ~ell(60, 82, 31, 26, 9, 9), T.GLD[3])
    for i in range(12):
        c.px(int(round(30 + 6.4 * np.sin(i * np.pi / 6))), int(round(25 - 6.4 * np.cos(i * np.pi / 6))), IRN[1])
    for i in range(6):
        c.px(30 + i, 25 - i // 3, RED[2])
    for s_ in (-1, 1):
        for i in range(18):
            c.px(30 + int(s_ * i * .8), 37 + i, IRN[4 if s_ < 0 else 2])
    k = ell(60, 82, 30, 55, 16, 6) & (ys >= 55)
    c.on(k, T.GLD[1])
    c.on(k & (xs < 26), T.GLD[2])
    c.r(14, 54, 46, 55, T.GLD[3])
    W.ring_out(c)
    t = Cv(60, 82)
    for i, (x, y, v) in enumerate(((18, 51, 0), (22, 50, 1), (26, 51, 0), (30, 50, 0), (34, 51, 2), (38, 50, 0), (24, 47, 0), (28, 47, 2), (32, 47, 0), (28, 44, 0))):
        apple(t, x, y, v)
    W.ring_out(t)
    c.over(t)
    c.box(8, 64, 51, 70, OAK[3])
    c.r(9, 65, 50, 65, OAK[5])
    weeds(c, 78, ((2, 12), (44, 56)), 141)
    return c


def applespill():
    """a bushel basket on its side and what ran out of it. Canvas 66 x 38, foot (33, 33)"""
    c = Cv(66, 38)
    ys, xs = grid(66, 38)
    k = poly(66, 38, [(5, 13), (26, 7), (30, 31), (8, 29)])
    c.on(k, OAK[3])
    c.on(k & ((xs * 2 + ys) % 6 < 2), OAK[4])
    c.on(k & ((xs - ys * 2) % 7 == 0), OAK[2])
    c.on(k & (ys > 25), OAK[2])
    c.on(ell(66, 38, 28, 19, 5, 13), OAK[5])
    c.on(ell(66, 38, 28, 19, 4, 12), '#2a1f1e')
    W.ring_out(c)
    t = Cv(66, 38)
    rng = np.random.default_rng(142)
    for (x, y) in ((25, 26), (26, 21), (30, 28), (31, 23), (35, 29), (36, 25), (40, 30), (43, 27), (47, 31), (53, 28), (58, 31), (34, 32)):
        apple(t, x, y - 1, int(rng.choice((0, 0, 0, 2, 1))))
    W.ring_out(t)
    c.over(t)
    weeds(c, 36, ((4, 14), (40, 52)), 143)
    return c


def bed(v=0):
    """a kitchen bed between boards: 0 carrots and leeks, 1 kale and beets. Flat, seen from above. Canvas 88 x 54, foot (44, 49)"""
    c = Cv(88, 54)
    c.box(2, 3, 85, 50, OAK[3])
    c.r(3, 4, 84, 4, OAK[5])
    c.r(3, 49, 84, 49, OAK[1])
    c.r(3, 4, 3, 48, OAK[4])
    c.box(6, 7, 81, 46, '#3a2a24')
    ys, xs = grid(88, 54)
    e = rect(88, 54, 7, 8, 80, 45)
    f = nz(88, 54, 5, 151 + v)
    c.on(e & (f > .5), '#543c30')
    c.on(e & (f < -.8), '#2a1e1c')
    rng = np.random.default_rng(152 + v)
    W.ring_out(c)
    t = Cv(88, 54)
    for j, y in enumerate((18, 30, 42)):
        t2 = Cv(88, 54)
        for x in range(12, 78, 9 if (j + v) % 2 else 11):
            x += int(rng.integers(-1, 2))
            if (j + v) % 2 == 0:
                if v == 0:                                                                    # carrots: feathers, an orange shoulder
                    t2.grid(x - 4, y - 9, "a..a..a..\n.a.ab.a..\n.ababab.a\n..babab..\n...bab...\n...oo....\n...od....", {'a': FRN[4], 'b': FRN[2], 'o': '#e8843a', 'd': '#a8501e'})
                else:                                                                         # beets
                    t2.grid(x - 4, y - 9, ".aa..aa..\naabaabaa.\n.abrabra.\n..brbr...\n...rr....\n..pppq...\n...pq....", {'a': GRN[3], 'b': GRN[1], 'r': '#a83a5c', 'p': '#8a2c4c', 'q': '#5c1c34'})
            else:
                if v == 0:                                                                    # leeks
                    t2.grid(x - 3, y - 11, "a.....a\n.a.a.a.\n.aabaa.\n..aba..\n..aba..\n...w...\n...w...\n...w...", {'a': FRN[4], 'b': FRN[2], 'w': '#e8e4cc'})
                else:                                                                         # kale
                    t2.grid(x - 4, y - 9, "..aba.a..\n.abaabab.\nabacaabba\nbacaacaab\n.bacacab.\n..bbabb..\n...wb....", {'a': '#5a8a72', 'b': '#33584a', 'c': '#8ab59a', 'w': '#d8d4b8'})
        W.ring_out(t2)
        t.over(t2)
    c.over(t)
    return c


def picket(v=0):
    """white pickets, two paces, laid to run on. Canvas 70 x 34, foot (0, 31)"""
    c = Cv(70, 34)
    for y in (13, 24):
        c.r(0, y, 63, y + 2, CRM[2])
        c.r(0, y, 63, y, CRM[3])
        c.r(0, y + 3, 63, y + 3, OUT)
        c.r(0, y - 1, 63, y - 1, OUT)
    for i, x in enumerate(range(1, 64, 8)):
        d = (0, 0, 1, 0, 0, 2, 0, 0)[i]
        c.r(x - 1, 6 + d, x + 5, 31, OUT)
        c.r(x, 6 + d, x + 4, 30, CRM[3])
        c.r(x, 6 + d, x, 30, CRM[4])
        c.r(x + 4, 6 + d, x + 4, 30, CRM[1])
        c.grid(x - 1, 2 + d, "...o...\n..oao..\n.oaabo.\noaaabbo", {'o': OUT, 'a': CRM[4], 'b': CRM[2]})
        c.r(x, 28, x + 4, 30, CRM[1])
    weeds(c, 33, ((10, 20), (40, 54)), 161)
    return c


def picket_v():
    """the same, going away: every picket stands before the next. Canvas 16 x 72, foot (7, 69)"""
    c = Cv(16, 72)
    for y in range(8, 70, 8):
        c.r(3, y - 1, 11, y + 22 if y + 22 < 70 else 69, OUT)
        c.r(4, y, 10, min(68, y + 21), CRM[3])
        c.r(4, y, 5, min(68, y + 21), CRM[4])
        c.r(9, y, 10, min(68, y + 21), CRM[1])
        c.grid(3, y - 4, "....o....\n...oao...\n..oaabo..\n.oaaabbo.", {'o': OUT, 'a': CRM[4], 'b': CRM[2]})
    return c


def obelisk():
    """an obelisk of the county's own stone, a bronze plate, candle ends on its foot. Canvas 68 x 122, foot (34, 115)"""
    c = Cv(68, 122)
    ys, xs = grid(68, 122)
    k = (np.abs(xs - 34) <= 8 + (ys - 14) * .085) & (ys >= 14) & (ys <= 92) | ((np.abs(xs - 34) <= (ys - 4) * .8) & (ys >= 4) & (ys < 14))
    c.on(k, STN[3])
    c.on(k & (xs < 31), STN[4])
    c.on(k & (xs > 38), STN[2])
    c.on(k & (nz(68, 122, 12, 171) > .8), STN[4])
    for y in (38, 66):
        c.r(20, y, 48, y, STN[1], k)
        c.r(20, y + 1, 48, y + 1, STN[5], k & (xs < 38))
    f = nz(68, 122, 7, 173) + (ys - 82) / 9. - (xs - 24) / 8.
    c.on(k & (f > .6), MOS[2])
    c.on(k & (f > 1.5), MOS[3])
    c.on(Y.edge(k), OUT)
    for (x0, x1, y0, y1) in ((16, 52, 92, 102), (9, 59, 102, 115)):
        c.box(x0, y0, x1, y1, STN[3])
        c.r(x0 + 1, y0 + 1, x1 - 1, y0 + 1, STN[5])
        c.r(x0 + 1, y1 - 1, x1 - 1, y1 - 1, STN[1])
        c.r(x1 - 6, y0 + 2, x1 - 1, y1 - 1, STN[2])
    c.box(25, 44, 43, 62, T.GLD[1])
    c.r(26, 45, 42, 45, T.GLD[3])
    for y in range(48, 60, 3):
        c.r(28, y, 40 - (y % 5), y, T.GLD[0])
    W.ring_out(c)
    t = Cv(68, 122)
    for x, q, col in ((18, 6, '#efe6cc'), (23, 4, '#efe6cc'), (44, 7, '#efe6cc'), (49, 4, '#c8553c')):
        t.r(x, 102 - q, x + 2, 101, col)
        t.px(x + 2, 101, '#a89a80')
        t.px(x + 1, 101 - q, OUT)
    W.ring_out(t)
    c.over(t)
    weeds(c, 117, ((3, 14), (28, 40), (54, 66)), 172)
    return c


def lanternline(lit_=False):
    """paper lanterns on a line between two poles, red, cream and gold. Canvas 144 x 124, foot (72, 118)"""
    c = Cv(144, 124)
    ys, xs = grid(144, 124)
    for x in (4, 134):
        post(c, x, 8, 117, 6)
        c.r(x, 60, x + 5, 61, ROP[2])
    P_ = [(x, 12 + int(round(15 * np.sin((x - 9) / 126. * np.pi)))) for x in range(9, 136)]
    for (x, y) in P_:
        c.px(x, y, ROP[1])
    W.ring_out(c)
    for i, x in enumerate(range(20, 132, 13)):
        y = 12 + int(round(15 * np.sin((x - 9) / 126. * np.pi))) + 8
        t = Cv(144, 124)
        rx, ry = ((5, 6), (6, 5), (4, 7))[i % 3]
        k = ell(144, 124, x, y, rx, ry)
        R = ((RED[2], RED[3], '#ff9a6a'), ('#b8892e', T.GLD[3], '#fff0b8'), ('#c8b48a', CRM[4], '#fff6d8'))[i % 3]
        t.on(k, R[1] if not lit_ else M(R[1], R[2], .6))
        t.on(k & (xs > x + 1), R[0] if not lit_ else R[1])
        if lit_:
            t.on(ell(144, 124, x, y, rx - 2.4, ry - 2.4), R[2])
        for q in range(-ry + 2, ry, 3):
            t.r(x - rx, y + q, x + rx, y + q, R[0], k)
        t.r(x - 2, y - ry - 1, x + 2, y - ry, OAK[1])
        t.r(x - 2, y + ry, x + 2, y + ry + 1, OAK[1])
        t.r(x, y + ry + 2, x, y + ry + 4, RED[2])
        W.ring_out(t)
        c.over(t)
    weeds(c, 120, ((0, 12), (130, 142)), 181)
    return c


def tarp():
    """a tarpaulin tied down, a stone on each corner. Canvas 80 x 48, foot (40, 42)"""
    c = Cv(80, 48)
    ys, xs = grid(80, 48)
    k = poly(80, 48, [(5, 40), (9, 24), (17, 11), (32, 7), (44, 12), (56, 8), (68, 14), (74, 28), (77, 40), (58, 43), (40, 41), (22, 44)])
    c.on(k, SBL[2])
    # what's under it: two humps, the light on their upper left, a deep fold between them
    for (cx, cy, rx, ry) in ((25, 26, 20, 18), (60, 27, 17, 17)):
        d = ((xs - cx + 5) / rx) ** 2 + ((ys - cy + 6) / ry) ** 2
        c.on(k & (d < .75), SBL[3])
        c.on(k & (d < .22), SBL[4])
    c.on(k & (np.abs(xs - 43 - (ys - 12) * .06) < 2.4), SBL[1])
    c.on(k & (xs > 69), SBL[1])
    for (x0, y0, x1, y1) in ((15, 41, 22, 22), (33, 42, 34, 24), (52, 42, 54, 26), (68, 41, 65, 25)):
        for i in range(y0 - y1):                                                             # the cloth falls in folds to its hem
            x = int(round(x0 + (x1 - x0) * i / (y0 - y1)))
            c.px(x, y0 - i, SBL[1], k)
            c.px(x - 1, y0 - i, SBL[4], k)
    for x in (12, 28, 46, 62, 73):
        c.px(x, 39, IRN[4], k)
        c.px(x, 40, OUT, k)
    for i in range(70):                                                                      # a rope over it all
        x, y = 5 + i, int(24 - 9 * np.sin(i / 69. * np.pi) + 2.5 * np.sin(i / 69. * 4 * np.pi))
        c.px(x, y, ROP[3], k)
        c.px(x, y + 1, SBL[1], k)
    W.ring_out(c)
    weeds(c, 45, ((2, 14), (64, 78)), 192)
    return c


def old_stone():
    """Old Marrow's: black, half as tall again as she is, narrow at the top, deep square letters from 1871. Under the last line, turf, and the top of one letter more, cut in half by the
    ground; src/chap7.js digs there, so its last six rows are plain turf. Canvas 64 x 112, foot (32, 106)"""
    c = Cv(64, 112)
    ys, xs = grid(64, 112)
    B = ['#0f0e14', '#1d1c25', '#2c2b37', '#3e3d4b', '#575665', '#787786']
    lean = (ys - 6) * .02
    hw = 13 + (ys - 5) * .105
    k = (np.abs(xs - 32 - lean + 1) <= hw) & (ys >= 5 + np.abs(xs - 30) * .22 + (xs > 38) * (xs - 38) * .5) & (ys <= 104)
    c.on(k, B[2])
    f = nz(64, 112, 20, 221)
    c.on(k & (f > .8), B[3])
    c.on(k & (f < -.7), B[1])
    c.on(k & (xs - 32 - lean > hw - 6), B[1])
    e = k & ~np.roll(k, 1, 1)
    c.on(e | np.roll(e, 1, 1) & k, B[4])
    e = k & ~np.roll(k, 1, 0)
    c.on(e, B[5])
    c.on(np.roll(e, 1, 0) & k, B[4])
    c.on(Y.edge(k), OUT)
    rng = np.random.default_rng(222)
    y = 16
    LN = ((3, 5), (3, 4), (3, 5), (2, 5), (2, 5))                                            # five sentences: how many rows each, how wide a word may be
    for n, (rows, ww) in enumerate(LN):
        for r_ in range(rows):
            half = 10 + (y - 5) * .095
            x, x1 = int(32 - half), int(32 + half - 2)
            while x < x1:
                L = min(x1 - x, int(rng.integers(2, ww + 1)) * 2)
                for q in range(x, x + L, 2):                                                 # letters: a cut and the light on its lower lip
                    v = int(rng.integers(0, 4))
                    c.grid(q, y, ("a.\na.\na.", "aa\na.\naa", "aa\n.a\n.a", "a.\naa\na.")[v], {'a': '#a9a49a' if n != 4 else '#c9c0a8'}, k)
                x += L + 2
            y += 5
        y += 3
    k2 = k & (ys > 82) & (nz(64, 112, 7, 223) > .55)                                         # lichen
    c.on(k2, '#5c6248')
    c.r(27, 96, 36, 97, '#c9c0a8', k)                                                        # the top of a letter: the ground has the rest
    c.r(27, 96, 28, 99, '#c9c0a8', k)
    c.r(35, 96, 36, 99, '#c9c0a8', k)
    W.ring_out(c)
    t = nz(64, 112, 5, 224)
    top = 99 + 1.5 * np.sin(xs / 3.1) + 4 * (np.abs(xs - 32) / 32.) ** 2
    g = (ys >= top) & (ys <= 111 - 5 * (np.abs(xs - 32) / 32.) ** 3) & (np.abs(xs - 32) < 31)
    c.on(g, TRF[2])
    c.on(g & (t > .5), TRF[3])
    c.on(g & (t < -.6), TRF[1])
    for x in range(4, 61, 4):
        y0 = int(99 + 1.5 * np.sin(x / 3.1) + 4 * (abs(x - 32) / 32.) ** 2)
        c.grid(x - 1, y0 - 3, "a..\na.b\nab.\nab.", {'a': TRF[4 if x < 34 else 3], 'b': TRF[2]})
    return c


def peat():
    """cut and stacked to dry. Canvas 54 x 40, foot (27, 35)"""
    c = Cv(54, 40)
    for r_ in range(4):
        for i in range(4 - r_):
            x, y = 3 + r_ * 6 + i * 12, 27 - r_ * 8
            q = (i + r_) % 3
            c.box(x, y, x + 11, y + 8, ('#4a3830', '#58432f', '#423028')[q])
            c.r(x + 1, y + 1, x + 10, y + 1, '#86684c')
            c.r(x + 1, y + 7, x + 10, y + 7, '#2c2020')
            c.r(x + 3 + q, y + 4, x + 6 + q, y + 4, '#2c2020')
    return done(c, 37, ((1, 10), (40, 52)), 201)


def oldwell():
    """a dry well, its lid of boards half off, a tin cup on a chain. Canvas 76 x 58, foot (38, 52)"""
    c = Cv(76, 58)
    ys, xs = grid(76, 58)
    k = (ell(76, 58, 38, 22, 31, 12) | rect(76, 58, 7, 22, 69, 40) | ell(76, 58, 38, 40, 31, 11))
    S3.rubble(c, k, FLD, 211, course=8)
    shade(c, k & (xs > 50), .76)
    c.on(k & (xs < 14) & (ys > 30), MOS[2])
    c.on(Y.edge(k), OUT)
    r_ = ell(76, 58, 38, 20, 32, 12)
    c.on(r_, OUT)
    r_ = ell(76, 58, 38, 20, 31, 11)
    c.on(r_, FLD[4])
    c.on(r_ & (xs + ys < 48), FLD[5])
    for i in range(12):
        an = i * np.pi / 6 + .2
        for q in range(20, 32):
            c.px(int(round(38 + q * np.cos(an))), int(round(20 + q * .36 * np.sin(an))), FLD[2], r_)
    c.on(ell(76, 58, 38, 21, 22, 7), OUT)
    c.on(ell(76, 58, 38, 22, 21, 6), '#0e0c12')
    W.ring_out(c)
    t = Cv(76, 58)
    for i in range(4):
        x = 38 + i * 9
        kk = poly(76, 58, [(x, 10 + i), (x + 8, 9 + i), (x + 6, 31 - i), (x - 3, 32 - i)])
        t.on(kk, WTH[3 - (i > 2)])
        t.on(kk & ~np.roll(kk, 1, 1), WTH[5])
        t.on(kk & ~np.roll(kk, -1, 1), WTH[1])
    for i in range(34):
        y = 16 + int(i * -.05)
        t.r(37 + i, y, 37 + i, y + 3, WTH[4])
        t.px(37 + i, y + 3, WTH[1])
    W.ring_out(t)
    c.over(t)
    weeds(c, 54, ((3, 16), (30, 42), (58, 72)), 212)
    return c


L = lambda f: (lambda lit_=False: f())
FEET = {'marker_a': (13, 34), 'marker_b': (14, 32), 'marker_c': (14, 30), 'hearth': (36, 122), 'drywall_a': (0, 36), 'drywall_b': (0, 36), 'den': (50, 65), 'swing': (56, 90),
        'boat': (48, 38), 'boat_w': (48, 38), 'nets': (46, 70), 'eeltrap': (20, 25), 'coil': (17, 18), 'rack': (42, 64), 'dock': (35, 70), 'halt_deck': (106, 92), 'halt_deck_b': (106, 92), 'stall': (54, 94), 'wlamp': (14, 90),
        'bell': (40, 116), 'gate_iron': (76, 118), 'mineportal': (56, 102), 'minelift': (48, 106), 'applescale': (30, 76), 'applespill': (33, 33), 'bed_a': (44, 49), 'bed_b': (44, 49),
        'picket': (0, 31), 'picket_v': (7, 69), 'obelisk': (34, 115), 'lanternline': (72, 118), 'tarp': (40, 42), 'peat': (27, 35), 'oldwell': (38, 52), 'old_stone': (32, 106)}
MAKE = {'marker_a': L(marker_a), 'marker_b': L(marker_b), 'marker_c': L(marker_c), 'hearth': L(hearth), 'drywall_a': L(lambda: drywall(0)), 'drywall_b': L(lambda: drywall(1)), 'den': L(den),
        'swing': L(swing), 'boat': L(boat), 'boat_w': L(lambda: boat(True)), 'nets': L(nets), 'eeltrap': L(eeltrap), 'coil': L(coil), 'rack': L(rack), 'dock': L(dock), 'halt_deck': L(halt_deck), 'halt_deck_b': L(lambda: halt_deck(False)), 'stall': L(stall), 'wlamp': wlamp,
        'bell': L(bell), 'gate_iron': L(gate), 'mineportal': L(mineportal), 'minelift': L(minelift), 'applescale': L(applescale), 'applespill': L(applespill), 'bed_a': L(lambda: bed(0)),
        'bed_b': L(lambda: bed(1)), 'picket': L(picket), 'picket_v': L(picket_v), 'obelisk': L(obelisk), 'lanternline': lanternline, 'tarp': L(tarp), 'peat': L(peat), 'oldwell': L(oldwell), 'old_stone': L(old_stone)}
