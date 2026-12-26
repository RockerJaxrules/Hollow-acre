#!/usr/bin/env python3
"""halt_f.py: Marrow Halt up on the rim (the station house, the signal box, the signal), and the one empty house in the town, shut up and opened again.
One art px to one game px, 32 to a pace, light from the upper left."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from town2_f import *
from homes_f import PLA, TAR
from civic_f import bricks
from road_f import text, wide
from wick_f import CR, roof, ridge, rakes, frame, lamp2, TIM, SIL
from wayside_f import post, beam
import house3 as H

MRN = ['#2a1520', '#4a2230', '#6e3340', '#8e4a50', '#ad6b66', '#cf9a8a']                 # railway maroon, faded
BUF = ['#5a4a34', '#84704c', '#ab9468', '#cbb688', '#e0d0a6', '#f0e6c4']                 # and buff
DST = ['#333f45', '#546468', '#768587', '#97a49f', '#bac3b6', '#dadccb']                 # a blue house nobody has painted for years
PLM = ['#2b1d2c', '#46304a', '#63476a', '#826488', '#a48aa6', '#c9b6c6']                 # its shutters


def halt(lit_=False):
    """the station house at Marrow Halt: buff boards and maroon posts under one deep roof, a ticket window with its blind down, a clock stopped at two, a bench for a dozen. lit_: its stove
    and its lamp burn again. Canvas 300 x 214, foot (150, 202)"""
    return tidy(_halt, lit_, 78)


def _halt(lit_):
    w, h, cx, Gd = 300, 214, 150, 201
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ev = 40, 260, 96
    chimney(c, 206, 224, 22, 60, STN, 701, brick=True)
    k = rect(w, h, a, ev, z, Gd - 9)
    upright(c, k, BUF, 702, step=8)
    lo = k & (ys > 156)
    c.on(lo, MRN[2])
    for x in range(a, z, 8):
        c.r(x, 157, x, Gd - 9, MRN[1], lo)
        c.r(x + 1, 157, x + 1, Gd - 9, MRN[3], lo)
    c.r(a, 153, z, 157, OUT)
    c.r(a, 154, z, 156, MRN[3])
    c.r(a, 154, z, 154, MRN[4])
    H.turn(c, k, z, 24, 942, course=0)
    c.r(a - 1, ev, a - 1, Gd, OUT)
    c.r(z + 1, ev, z + 1, Gd, OUT)
    # one deep roof, out over the platform on brackets
    roof(c, [(74, 46), (226, 46), (292, ev), (8, ev)], SBL, 703, 46, (3.1, 230, 80))
    kk = poly(w, h, [(74, 46), (226, 46), (292, ev), (8, ev)])
    for (x, y) in ((96, 70), (104, 78), (232, 86)):
        c.r(x, y, x + 8, y + 6, '#1b1a24', kk)
    ridge(c, 71, 229, 45, SBL)
    for x in range(8, 293, 8):                                                               # a cut edge of boards hung from the eave
        c.r(x, ev + 4, x + 7, ev + 10, OUT)
        c.r(x, ev + 4, x + 6, ev + 9, MRN[3 if x < 220 else 2])
        c.r(x, ev + 4, x, ev + 9, MRN[4])
        c.r(x + 2, ev + 10, x + 4, ev + 11, OUT)
        c.r(x + 2, ev + 10, x + 4, ev + 10, MRN[3 if x < 220 else 2])
    c.r(7, ev, 293, ev + 4, OUT)
    c.r(8, ev + 1, 292, ev + 3, CRM[3])
    c.r(8, ev + 1, 292, ev + 1, CRM[4])
    shade(c, k & (ys < ev + 30), .64)
    # the name, on the roof's edge
    n = wide('MARROW HALT', 2) + 20
    c.box(cx - n // 2, 62, cx + n // 2, 86, MRN[1])
    c.r(cx - n // 2 + 1, 63, cx + n // 2 - 1, 63, MRN[3])
    c.r(cx - n // 2 + 1, 85, cx + n // 2 - 1, 85, MRN[0])
    text(c, cx - wide('MARROW HALT', 2) // 2, 67, 'MARROW HALT', CRM[4], MRN[0], 2)
    # the door, the ticket window with its blind, the waiting room's window
    door(c, cx, Gd - 9, 30, 56, MRN, CR, lit_, 'half')
    win(c, 58, 130, 88, 150, CR, lit_, bars=(1, 0))
    if not lit_:
        g = rect(w, h, 58, 130, 88, 150)
        c.r(58, 130, 88, 142, '#a39a80', g)
        c.r(58, 142, 88, 142, '#5a5448', g)
        c.r(73, 143, 73, 145, '#c9b27c', g)
    s = 'TICKETS'
    c.box(73 - wide(s) // 2 - 4, 112, 73 + wide(s) // 2 + 4, 124, MRN[1])
    text(c, 73 - wide(s) // 2, 114, s, CRM[4])
    c.box(54, 155, 92, 160, OAK[3])
    c.r(55, 156, 91, 156, OAK[5])
    win(c, 206, 122, 242, 150, CR, lit_, bars=(2, 1))
    # the clock: two o'clock, as it is everywhere
    t = Cv(w, h)
    for r_, col in ((9, IRN[2]), (8, CRM[4] if not lit_ else '#fbe8b4')):
        t.on(ell(w, h, 150, 118, r_, r_), col)
    for i in range(12):
        t.px(int(round(150 + 6 * np.sin(i * np.pi / 6))), int(round(118 - 6 * np.cos(i * np.pi / 6))), IRN[1])
    t.r(150, 113, 150, 118, OUT)
    for i in range(4):
        t.px(150 + i, 118 - i // 2, OUT)
    W.ring_out(t)
    c.over(t)
    # the platform's edge it stands on, and posts under the deep eave
    c.box(a - 22, Gd - 9, z + 22, Gd - 4, WTH[3])
    c.r(a - 21, Gd - 8, z + 21, Gd - 8, WTH[5])
    c.box(a - 18, Gd - 4, z + 18, Gd, DRK)
    for x in range(a - 14, z + 18, 24):
        c.r(x, Gd - 4, x + 5, Gd, WTH[2])
    for x in (a - 16, 110, 184, z + 10):
        c.box(x, ev + 4, x + 6, Gd - 9, MRN[3])
        c.r(x + 1, ev + 5, x + 1, Gd - 10, MRN[4])
        c.r(x + 5, ev + 5, x + 5, Gd - 10, MRN[1])
        for s_ in (-1, 1):
            for q in range(12):
                X = x - 1 - q if s_ < 0 else x + 7 + q
                y = ev + 24 - q
                c.r(X, y - 1, X, y + 3, OUT)
                c.r(X, y, X, y + 2, MRN[3 if s_ > 0 else 4])
    # the bench, long enough for a dozen (what fits of it), leaves blown under it
    t = Cv(w, h)
    x0, x1 = 196, 256
    for y in (Gd - 32, Gd - 26):
        t.r(x0, y, x1, y + 3, OAK[3])
        t.r(x0, y, x1, y, OAK[4])
        t.r(x0, y + 3, x1, y + 3, OAK[1])
    t.r(x0 - 2, Gd - 20, x1 + 2, Gd - 17, OAK[4])
    t.r(x0 - 2, Gd - 17, x1 + 2, Gd - 17, OAK[2])
    for x in (x0 + 2, (x0 + x1) // 2, x1 - 4):
        t.r(x, Gd - 32, x + 2, Gd - 9, IRN[2])
    W.ring_out(t)
    c.over(t)
    lamp2(c, 128, ev + 12, lit_)
    step(c, cx - 22, cx + 22, Gd - 9, 2, WTH, 5)
    W.ring_out(c)
    S.under(c, Gd + 1, a - 16, cx - 30)
    S.under(c, Gd + 1, cx + 30, z + 16)
    weeds(c, Gd + 3, ((16, 34), (62, 90), (100, 114), (190, 214), (250, 286)), 704)
    return c


def signalbox(lit_=False):
    """a brick foot with its door, a glass room on it where the levers are, a stair up the side. Canvas 172 x 226, foot (76, 214)"""
    return tidy(_signalbox, lit_, 76)


def _signalbox(lit_):
    w, h, cx, Gd = 172, 226, 76, 213
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z = 22, 130
    k = rect(w, h, a, 136, z, Gd)
    bricks(c, k, OXR, 711)
    H.turn(c, k, z, 16, 945, course=6)
    shade(c, k & (ys < 148), .62)
    c.r(a - 1, 60, a - 1, Gd, OUT)
    c.r(z + 1, 60, z + 1, Gd, OUT)
    # the glass room
    c.box(a - 6, 76, z + 6, 136, BUF[3])
    c.r(a - 5, 77, z + 5, 77, BUF[4])
    for y in (120, 127):
        c.r(a - 5, y, z + 5, y + 5, BUF[3 if y < 125 else 2])
        c.r(a - 5, y, z + 5, y, BUF[4])
        c.r(a - 5, y + 6, z + 5, y + 6, BUF[1])
    gl = rect(w, h, a - 1, 82, z + 1, 116)
    c.on(gl, OUT)
    gl = rect(w, h, a, 83, z, 115)
    c.on(gl, '#94603e' if lit_ else GLS[1])
    if lit_:
        c.on(gl & (np.hypot(xs - cx, (ys - 92) * 1.4) < 34), '#c58a4c')
    else:
        c.on(gl & ((xs + ys) % 46 < 7) & (ys < 108), GLS[2])
    m = lambda v: M(v, '#94603e', .25) if lit_ else M(v, GLS[1], .35)
    for i, x in enumerate(range(44, 112, 8)):                                                # the levers: one pulled
        lean = 6 if i == 5 else 0
        for q in range(26):
            c.r(x + lean * q // 26, 115 - q, x + 1 + lean * q // 26, 115 - q, m(IRN[4] if i != 5 else '#e8e0c8'), gl)
        c.r(x + lean - 1, 87, x + lean + 2, 91, m(('#3f6f8c', '#c8442f', '#c99b3a')[i % 3]), gl)
    c.r(36, 112, 116, 115, m(IRN[2]), gl)
    c.r(24, 104, 34, 115, m(OAK[3]), gl)                                                     # the bell in its box, on a shelf
    c.on(ell(w, h, 29, 100, 4, 4) & gl & (ys <= 101), m(T.GLD[2]))
    for x in range(a, z + 1, 27):
        c.r(x - 1, 82, x + 2, 116, OUT if x in (a,) else BUF[1])
        c.r(x, 82, x + 1, 116, BUF[4])
    c.r(a, 98, z, 99, BUF[4])
    c.r(a, 100, z, 100, BUF[1])
    c.box(a - 9, 134, z + 9, 140, MRN[3])
    c.r(a - 8, 135, z + 8, 135, MRN[4])
    # its roof, a finial at each end
    roof(c, [(38, 38), (114, 38), (146, 74), (6, 74)], SBL, 712, 38, (3.2, 120, 60))
    ridge(c, 35, 117, 37, SBL)
    for x in (37, 115):
        c.r(x - 1, 24, x + 1, 36, MRN[3])
        c.on(ell(w, h, x, 24, 3, 3), MRN[4])
    eave(c, 4, 148, 74, CRM)
    c.box(46, 52, 106, 66, MRN[1])
    text(c, 76 - wide('RIM BOX') // 2, 55, 'RIM BOX', CRM[4])
    # the door in the brick, a window by it
    door(c, cx, Gd - 5, 27, 54, MRN, CR, lit_, 'plank')
    win(c, 32, 168, 50, 190, CR, lit_, bars=(1, 1))
    lantern(c, cx + 22, 162, lit_)
    footing(c, a, z, Gd - 3, Gd, STN, 713)
    step(c, cx - 19, cx + 19, Gd - 5, 1, STN, 6)
    W.ring_out(c)
    # the stair, going up along the end wall
    t = Cv(w, h)
    for i in range(13):
        x, y = 164 - i * 3, Gd - 6 - i * 6
        t.r(x - 12, y, x, y + 2, WTH[4])
        t.r(x - 12, y + 2, x, y + 2, WTH[1])
        if i % 4 == 0:
            t.r(x - 1, y - 24, x, y, MRN[3])
    for i in range(76):
        x, y = 164 - i // 2, Gd - i
        t.r(x - 13, y, x - 12, y, WTH[2])
        t.r(x, y, x + 1, y, WTH[3])
        t.r(x, y - 24, x + 1, y - 23, MRN[4])
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, a, cx - 22)
    S.under(c, Gd + 1, cx + 22, z)
    weeds(c, Gd + 3, ((18, 32), (44, 54), (100, 120), (140, 168)), 714)
    return c


def signal(lit_=False):
    """the arm at the south end: down to stop, and at night its red eye. Canvas 56 x 176, foot (20, 168)"""
    c = Cv(56, 176)
    ys, xs = grid(56, 176)
    c.r(16, 14, 23, 162, WTH[4])
    c.r(16, 14, 17, 162, '#e8e4d4')
    c.r(22, 14, 23, 162, WTH[1])
    for y in range(20, 160, 26):
        c.r(16, y, 23, y, WTH[2])
    c.r(12, 160, 27, 168, IRN[2])
    c.r(12, 160, 27, 160, IRN[4])
    for y in range(56, 160, 7):                                                              # a ladder up its back
        c.r(24, y, 32, y, IRN[3])
    c.r(32, 52, 33, 164, IRN[2])
    c.on(ell(56, 176, 19, 10, 4, 5), IRN[3])
    c.r(26, 24, 52, 33, RED[2])
    c.r(26, 24, 52, 24, RED[4])
    c.r(26, 33, 52, 33, RED[1])
    c.r(44, 24, 47, 33, CRM[4])
    c.r(18, 20, 27, 38, IRN[2])
    for y, on, off in ((24, '#ff4a34', '#8a2a26'), (34, '#2e4a3c', '#3c6a50')):
        k = ell(56, 176, 13, y + 1, 4, 4)
        c.on(ell(56, 176, 13, y + 1, 5, 5), IRN[2])
        c.on(k, on if lit_ else off)
        c.px(12, y, '#ffd8c0' if lit_ and y == 24 else '#d8a898' if y == 24 else '#8ab89a')
    W.ring_out(c)
    weeds(c, 170, ((6, 14), (26, 38)), 721)
    return c


# ---------------------------------------------------------------- the empty house
def empty(lit_=False):
    """it stays, and nobody lives in it: every shutter closed, the porch full of leaves, a swing seat hung from one hook. Pencil marks up the side of the door frame.
    Canvas 252 x 236, foot (126, 224)"""
    return tidy(lambda l: _empty(False, False), False, 78)


def empty_open(lit_=False):
    """the same house, opened up again: shutters back, curtains, a swept step, flowers, smoke to come. The same canvas, the same foot"""
    return tidy(lambda l: _empty(True, l), lit_, 82)


def _empty(op, lit_):
    w, h, cx, Gd = 252, 236, 126, 223
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ev = 34, 218, 110
    chimney(c, 58, 78, 26, 72, STN, 731, brick=False)
    k = rect(w, h, a, ev, z, Gd - 8)
    S.boards(c, k, DST, 732, step=6)
    if not op:
        f = nz(w, h, 9, 733)
        kk = k & (f > .9)
        c.on(kk, WTH[3])
        c.on(kk & ((ys - ev) % 6 == 0), WTH[2])
    H.turn(c, k, z, 24, 975, course=6)
    c.r(a - 1, ev, a - 1, Gd, OUT)
    c.r(z + 1, ev, z + 1, Gd, OUT)
    corner(c, a, ev, Gd - 8, CR)
    corner(c, z - 5, ev, Gd - 8, CR, True)
    rf = roof(c, [(62, 44), (190, 44), (z + 14, ev), (a - 14, ev)], SHA, 734, 44, (3.4, 190, 90))
    if not op:
        for (x, y) in ((120, 60), (128, 68), (178, 92), (86, 100)):
            c.r(x, y, x + 8, y + 6, '#241c20', rf)
    c.on(Y.edge(rf), OUT)
    ridge(c, 59, 193, 43, SHA)
    eave(c, a - 15, z + 15, ev, CRM, k)

    def shutters(x0, y0, x1, y1, sill=True):
        if op:
            win(c, x0, y0, x1, y1, CR, lit_, bars=(1, 1), sill=sill, curtain=[OUT, T.GLD[1], '#e6c27a', '#f6e6bc'], shut=PLM)
            return
        c.box(x0 - 4, y0 - 4, x1 + 4, y1 + 4, CR[3])
        c.r(x0 - 3, y0 - 3, x1 + 3, y0 - 3, CR[4])
        mid = (x0 + x1) // 2
        for (p, q, v) in ((x0 - 1, mid, 3), (mid + 1, x1 + 1, 2)):
            c.box(p, y0 - 1, q, y1 + 1, PLM[v])
            c.r(p + 1, y0, p + 1, y1, PLM[v + 1])
            for y in range(y0 + 3, y1 - 1, 3):
                if abs(y - (y0 + y1) // 2) > 2:
                    c.r(p + 3, y, q - 2, y, PLM[1])
                    c.r(p + 3, y + 1, q - 2, y + 1, PLM[v + 1])
        if sill:
            c.box(x0 - 7, y1 + 4, x1 + 7, y1 + 8, CR[3])
            c.r(x0 - 6, y1 + 5, x1 + 6, y1 + 5, CR[4])
    # a wide gable over the door with one window in it
    t = Cv(w, h)
    k3 = poly(w, h, [(cx - 34, 74), (cx, 40), (cx + 34, 74), (cx + 34, 128), (cx - 34, 128)])
    S.boards(t, k3, DST, 736, step=6)
    shade(t, k3 & (ys < 40 + np.abs(xs - cx) + 14), .74)
    t.on(Y.edge(k3), OUT)
    c.over(t)
    rakes(c, cx, 32, 44, SHA, CRM)
    shutters(cx - 13, 82, cx + 12, 112)
    # the porch: three bays, its roof, the door deep in it
    foot = Gd - 8
    shade(c, rect(w, h, a, 134, z, foot) & k & (ys < 158), .66)
    door(c, cx, foot, 28, 56, PLM, CR, lit_ and op, 'panel')
    for i, y in enumerate((172, 178, 183, 189, 194)):                                        # heights, up the frame
        c.r(cx + 16, y, cx + (18 if i % 2 else 19), y, '#6a5a50')
    for x in (52, 172):
        shutters(x, 166, x + 28, 196)
    k4 = poly(w, h, [(a + 2, 124), (z - 2, 124), (z + 10, 140), (a - 10, 140)])
    c.on(k4, TNR[3])
    for x in range(a - 10, z + 11, 9):
        for y in range(124, 141):
            X = int(round(cx + (x - cx) * (.9 + .1 * (y - 124) / 16)))
            c.px(X, y, TNR[1], k4)
            c.px(X + 1, y, TNR[5], k4)
    c.on(k4 & (xs > 190), TNR[2])
    if not op:
        c.on(k4 & (nz(w, h, 8, 737) > .7), RST[1])
    c.on(Y.edge(k4), OUT)
    c.r(a - 11, 140, z + 11, 146, OUT)
    c.r(a - 10, 141, z + 10, 145, CRM[3])
    c.r(a - 10, 141, z + 10, 141, CRM[4])
    c.r(a - 10, 145, z + 10, 145, CRM[1])
    for x in (a - 6, 92, 154, z):
        c.box(x, 146, x + 6, foot, CRM[3])
        c.r(x + 1, 147, x + 1, foot - 1, CRM[4])
        c.r(x + 5, 147, x + 5, foot - 1, CRM[1])
    c.box(a - 10, foot, z + 10, foot + 4, WTH[3])
    c.r(a - 9, foot + 1, z + 9, foot + 1, WTH[5])
    c.box(a - 6, foot + 4, z + 6, Gd, DRK)
    for x in range(a - 4, z + 6, 4):
        c.r(x, foot + 5, x, Gd - 1, CRM[2 if op else 1])
    step(c, cx - 22, cx + 22, foot + 1, 2, WTH, 4)
    W.ring_out(c)
    rng = np.random.default_rng(738)
    if op:
        lamp2(c, cx - 26, 146, lit_)
        t = Cv(w, h)
        for x in (cx - 34, cx + 26):                                                         # a pot each side of the step
            t.r(x, Gd - 10, x + 9, Gd, '#a85a38')
            t.r(x, Gd - 10, x + 9, Gd - 9, '#cf7f54')
            t.r(x + 8, Gd - 8, x + 9, Gd, '#7a3c26')
            for i in range(14):
                X, Y_ = x + int(rng.integers(-2, 11)), Gd - 12 - int(rng.integers(0, 8))
                t.grid(X, Y_, ".a.\naba\n.a.", {'a': (T.GLD[3], '#e07a4a', '#f2e0b0')[i % 3], 'b': '#a8501e'} if i % 2 else {'a': GRN[3], 'b': GRN[2]})
        W.ring_out(t)
        c.over(t)
    else:
        t = Cv(w, h)                                                                         # the swing seat, down at one end
        for q in range(16):
            t.px(181, 147 + q * 3, IRN[4])
            t.px(181, 148 + q * 3, IRN[2])
        for i in range(34):
            y = Gd - 28 + int(i * .42)
            t.r(178 + i, y - 11, 178 + i, y - 8, WTH[3])
            t.r(178 + i, y, 178 + i, y + 3, WTH[4])
            t.px(178 + i, y + 3, WTH[1])
        W.ring_out(t)
        c.over(t)
        for i in range(60):                                                                  # leaves against the door and along the boards
            x = int(cx + rng.normal(0, 34))
            y = foot + 2 - int(abs(rng.normal(0, 2.6)))
            if a < x < z:
                c.grid(x, y, ".a\nab", {'a': ('#c8742e', '#a8482a', '#d8a040')[i % 3], 'b': '#6a3a22'})
        t = Cv(w, h)                                                                         # creeper up the left post and over the porch roof
        for i in range(150):
            f_ = rng.random()
            y = Gd - 6 - int(f_ * 104)
            x = a - 6 + int(rng.normal(2, 4 + 9 * max(0, f_ - .6))) + int(max(0, f_ - .7) * 60 * rng.random())
            if 4 < x < 90:
                t.grid(x, y, ".a.\naab\n.b.", {'a': (MOS[3], OXR[3], MOS[2])[i % 3], 'b': (MOS[1], OXR[1])[i % 3 == 1]})
        W.ring_out(t)
        c.over(t)
    S.under(c, Gd + 1, a - 4, cx - 34)
    S.under(c, Gd + 1, cx + 34, z + 4)
    if not op:
        S.shrub(c, 226, Gd + 2, 15, 15, 739)
    weeds(c, Gd + 3, ((14, 30), (66, 88), (158, 176), (226, 246)) if not op else ((14, 24), (70, 80), (228, 238)), 740)
    return c


FEET = {'halt': (150, 202), 'signalbox': (76, 214), 'signal': (20, 168), 'empty': (126, 224), 'empty_open': (126, 224)}
MAKE = {'halt': halt, 'signalbox': signalbox, 'signal': signal, 'empty': empty, 'empty_open': empty_open}
