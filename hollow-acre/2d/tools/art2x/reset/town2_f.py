#!/usr/bin/env python3
"""town2_f.py: the rest of the town, house by house. First the parts any house is made of (a roof of its own shingles, a window, a door, a chimney, a foot of stone), then
the houses: each has its own shape, its own colour and the trade of whoever lives there on the outside of it. Light from the top left, one warm outline, 1 px = 1 game px.
Every house: name(lit_=False); lit_ = the night picture, its lamps turned low."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
import yard_f as Y
import yard3_f as W
import town_f as T
import street_f as S
import street2_f as S2
import street3_f as S3
import farm_f as F
import signs_f as G
from farm_f import Cv, M, OUT, OAK, CRM, IRN, STN, WTH, BRN, SHG, TNR, RST, DRK, HAY, OXR, grid, nz, rect, ell, poly, weeds, upright
import house3 as H
HS = H
S.CALM = .25

GLS, RED, GRN, MOS, SLT, PUM = T.GLS, T.RED, T.GRN, T.MOS, S.SLT, T.PUM
DIM = S.DIM
FLD = ['#413c44', '#605a5e', '#837b77', '#a39a8d', '#c0b7a2', '#dcd3ba']                 # fieldstone, warm grey
SHA = ['#31252a', '#4c3a39', '#6b524a', '#896c5c', '#a58871', '#c0a588']                 # shakes, brown gone silver
MUS = ['#5a3a22', '#8a5e2a', '#b98838', '#d6a94e', '#e8c777', '#f5dfa2']                 # the school's boards: mustard
CED = ['#4a2a22', '#764631', '#a06745', '#c08a5c', '#d8ab79', '#ecca9c']                 # cedar, oiled
SBL = ['#1f2c3a', '#31485c', '#4a6a80', '#6b8ea0', '#93b2bb', '#c0d4d2']                 # slate blue paint
FRN = ['#1f2c22', '#33462f', '#4d6440', '#6b8354', '#8ea26e', '#b5c293']                 # a green roof
HAR = ['#25323f', '#3c5164', '#587387', '#7994a3', '#9fb6bb', '#c8d6d0']                 # the bait shop's shingles: harbour blue


# ---------------------------------------------------------------- the parts of a house
def shingles(c, k, R, seed, tone, course=8, wide=(7, 9, 11, 13), worn=.035, grow=0):
    """a roof or a wall of shingles in level courses, every one its own: tone(x, y) says how much light falls there, as a step of R"""
    ys, xs = np.nonzero(k)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    rng = np.random.default_rng(seed)
    n = nz(c.w, c.h, 26, seed) + .5 * nz(c.w, c.h, 11, seed + 1)
    y = y0
    row = 0
    base = course
    while y <= y1:
        if grow:                                                                          # a roof that leans toward you: small courses at the ridge, tall ones at the gutter
            course = max(4, int(round(base * (1 - grow / 2. + grow * (y - y0) / float(y1 - y0)))))
        x = x0 - int(rng.integers(0, 9))
        while x <= x1:
            L = int(rng.choice(wide))
            xm, ym = min(c.w - 1, max(0, x + L // 2)), min(c.h - 1, y + course // 2)
            t = tone(xm, ym) + n[ym, xm] * .62 + (rng.random() < worn) * .8 - (rng.random() < worn) * .9
            t = int(np.clip(round(t), 1, 5))
            dy = int(rng.random() < .22)
            b = k & rect(c.w, c.h, max(0, x), y, min(c.w - 1, max(0, x + L - 1)), min(c.h - 1, y + course - 1 + dy)) if x + L > 0 else None
            if b is not None and b.any():
                c.on(b, R[t])
                c.r(max(0, x), y, max(0, x + L - 1), y, M(R[t], R[max(0, t - 1)], .6), b)
                c.r(max(0, x), y + course - 1 + dy, max(0, x + L - 1), y + course - 1 + dy, R[max(0, t - 2)], b)
                c.r(max(0, x + L - 1), y + 1, max(0, x + L - 1), y + course - 1, R[max(0, t - 1)], b)
            x += L
        y += course
        row += 1


def shade(c, k, deep=.72):
    S2.shade(c, k, deep)


def win(c, x0, y0, x1, y1, R, lit_, bars=(1, 1), sill=True, curtain=None, shut=None, hood=False):
    """a window: (x0, y0) to (x1, y1) is its glass. R: its paint. bars: how many up and down, how many across. curtain: a ramp; shut: a ramp, two shutters"""
    if shut:
        for a, z, sd in ((x0 - 15, x0 - 5, 0), (x1 + 5, x1 + 15, 1)):
            c.box(a, y0 - 3, z, y1 + 3, shut[3 if not sd else 2])
            c.r(a + 1, y0 - 2, a + 1, y1 + 2, shut[4 if not sd else 3])
            c.r(z - 1, y0 - 2, z - 1, y1 + 2, shut[1])
            for y in range(y0 + 1, y1, 3):
                if abs(y - (y0 + y1) // 2) > 2:
                    c.r(a + 3, y, z - 3, y, shut[1])
                    c.r(a + 3, y + 1, z - 3, y + 1, shut[4 if not sd else 3])
    c.box(x0 - 4, y0 - 4, x1 + 4, y1 + 4, R[3])
    c.r(x0 - 3, y0 - 3, x1 + 3, y0 - 3, R[4])
    c.r(x0 - 3, y0 - 3, x0 - 3, y1 + 3, R[4])
    c.r(x1 + 3, y0 - 2, x1 + 3, y1 + 3, R[2])
    c.r(x0 - 1, y0 - 1, x1 + 1, y1 + 1, OUT)
    g = S.pane(c, x0, y0, x1, y1, lit_)
    if curtain:
        cu = [M(q, DIM[2], .45) for q in curtain] if lit_ else curtain
        w = (x1 - x0) // 3
        for q in range(y1 - y0 + 1):
            d = int(round(w * max(.30, 1 - .85 * (q / (y1 - y0)) ** .8)))
            c.r(x0, y0 + q, x0 + d, y0 + q, cu[3], g)
            c.r(x1 - d, y0 + q, x1, y0 + q, cu[2], g)
            c.px(x0 + d, y0 + q, cu[1], g)
            c.px(x1 - d, y0 + q, cu[1], g)
            if q % 2 == 0 and d > 4:
                c.px(x0 + d // 2, y0 + q, cu[2], g)
                c.px(x1 - d // 2, y0 + q, cu[1], g)
        c.r(x0, y0, x1, y0 + 1, cu[2], g)
    for i in range(bars[0]):
        x = x0 + int(round((x1 - x0 + 1) * (i + 1) / (bars[0] + 1))) - 1
        c.r(x, y0, x + 1, y1, R[3])
        c.r(x + 1, y0, x + 1, y1, R[1])
    for i in range(bars[1]):
        y = y0 + int(round((y1 - y0 + 1) * (i + 1) / (bars[1] + 1))) - 1
        c.r(x0, y, x1, y + 1, R[3])
        c.r(x0, y + 1, x1, y + 1, R[1])
    if sill:
        c.box(x0 - 7, y1 + 4, x1 + 7, y1 + 8, R[3])
        c.r(x0 - 6, y1 + 5, x1 + 6, y1 + 5, R[4])
        c.r(x0 - 6, y1 + 7, x1 + 6, y1 + 7, R[1])
    if hood:
        c.box(x0 - 7, y0 - 9, x1 + 7, y0 - 4, R[3])
        c.r(x0 - 6, y0 - 8, x1 + 6, y0 - 8, R[4])
        c.r(x0 - 6, y0 - 5, x1 + 6, y0 - 5, R[1])
    return g


def _planks(c, a, z, t, foot, R, wd=5):
    for i, x in enumerate(range(a, z + 1, wd)):
        c.r(x, t, min(z, x + wd - 1), foot - 1, R[3 if i % 3 else 4])
        c.r(x, t, x, foot - 1, R[5 if len(R) > 5 and i < 2 else 4])
        c.r(min(z, x + wd - 1), t, min(z, x + wd - 1), foot - 1, R[1])


def _sunk(c, x0, y0, x1, y1, R):
    c.r(x0, y0, x1, y1, R[2])
    c.r(x0, y0, x1, y0, R[0])
    c.r(x0, y0, x0, y1, R[1])
    c.r(x0 + 1, y1, x1, y1, R[4])
    c.r(x1, y0 + 1, x1, y1, R[4])


def _cross(c, a, z, t, foot, w, h, R, lit_):
    """boards held by two ledges and a brace"""
    _planks(c, a, z, t, foot, R)
    y0, y1 = t + 7, foot - 13
    for i in range(y1 - y0):
        x = z - 3 - int(round((w - 7) * i / float(y1 - y0)))
        c.r(x - 1, y0 + i, x + 3, y0 + i, R[4])
        c.px(x + 3, y0 + i, R[1])
        c.px(x - 2, y0 + i, R[1])
    for y in (y0, y1):
        c.r(a, y - 1, z, y + 5, R[1])
        c.r(a, y, z, y + 4, R[4])
        c.r(a, y, z, y, R[-1])
        for x in (a + 2, a + w // 2, z - 3):
            c.px(x, y + 2, IRN[0])


def _shop(c, a, z, t, foot, w, h, R, lit_):
    """one tall pane over a kick plate, a brass bar across: a shop's"""
    c.r(a + 2, t + 3, z - 2, foot - 15, OUT)
    S.pane(c, a + 3, t + 4, z - 3, foot - 16, lit_)
    c.r(a + 1, foot - 31, z - 1, foot - 29, T.GLD[2])
    c.r(a + 1, foot - 31, z - 1, foot - 31, T.GLD[3])
    _sunk(c, a + 3, foot - 12, z - 3, foot - 4, R)


def _six(c, a, z, t, foot, w, h, R, lit_):
    """six panels, no glass: a front door"""
    m = (a + z) // 2
    for y0, y1 in ((t + 4, t + 11), (t + 15, t + 15 + h * 3 // 10), (t + 19 + h * 3 // 10, foot - 4)):
        for x0, x1 in ((a + 3, m - 2), (m + 1, z - 3)):
            _sunk(c, x0, y0, x1, y1, R)


def _porthole(c, a, z, t, foot, w, h, R, lit_):
    """upright boards and a round light, off a boat"""
    _planks(c, a, z, t, foot, R, 6)
    k = ell(c.w, c.h, (a + z) / 2., t + 15, 7.5, 7.5)
    c.on(k, OUT)
    c.on(ell(c.w, c.h, (a + z) / 2., t + 15, 6.5, 6.5), T.GLD[2])
    c.on(ell(c.w, c.h, (a + z) / 2. - .6, t + 14.4, 6, 6) & ~ell(c.w, c.h, (a + z) / 2. + .4, t + 15.4, 5.6, 5.6), T.GLD[3])
    S.pane(c, int((a + z) / 2. - 4), t + 11, int((a + z) / 2. + 4), t + 19, lit_)
    for y in (t + 30, foot - 9):
        c.r(a, y, a + w * 2 // 3, y + 2, IRN[2])
        c.r(a, y, a + w * 2 // 3, y, IRN[4])


def _dutch(c, a, z, t, foot, w, h, R, lit_):
    """cut in two across the middle, a shelf on the lower half, four small lights above"""
    y = t + h * 46 // 100
    c.r(a + 2, t + 4, z - 2, y - 6, OUT)
    S.pane(c, a + 3, t + 5, z - 3, y - 7, lit_)
    m = (a + z) // 2
    c.r(m, t + 5, m + 1, y - 7, R[4])
    c.r(a + 3, (t + y) // 2 - 1, z - 3, (t + y) // 2, R[4])
    c.r(a - 1, y - 2, z + 1, y + 1, R[4])
    c.r(a - 1, y - 2, z + 1, y - 2, R[-1])
    c.r(a - 1, y + 2, z + 1, y + 2, OUT)
    _sunk(c, a + 3, y + 6, z - 3, foot - 5, R)
    for i in range(min(z - a - 8, foot - y - 14)):
        c.r(a + 5 + i, y + 8 + i, a + 6 + i, y + 8 + i, R[1])


def _office(c, a, z, t, foot, w, h, R, lit_):
    """a flat door, a square light at the height of the eyes, a slot for letters"""
    c.r(a + 5, t + 7, z - 5, t + 20, OUT)
    S.pane(c, a + 6, t + 8, z - 6, t + 19, lit_)
    c.r(a + 5, t + 30, z - 8, t + 32, T.GLD[1])
    c.r(a + 5, t + 30, z - 8, t + 30, T.GLD[3])
    c.r(a + 1, foot - 7, z - 1, foot - 2, IRN[3])
    c.r(a + 1, foot - 7, z - 1, foot - 7, IRN[4])


DOORS = {'cross': _cross, 'shop': _shop, 'six': _six, 'porthole': _porthole, 'dutch': _dutch, 'office': _office}


def door(c, cx, foot, w, h, R, F_, lit_, kind='panel', hand=1):
    """a door in its frame, w x h px, its foot on `foot`. R: its paint, F_: the frame's. kind: 'panel' (two lights over panels), 'plank' (boards and straps), 'half' (glass above)"""
    a, z, t = cx - w // 2, cx - w // 2 + w - 1, foot - h
    c.box(a - 5, t - 5, z + 5, foot, F_[3])
    c.r(a - 4, t - 4, z + 4, t - 4, F_[4])
    c.r(a - 4, t - 4, a - 4, foot - 1, F_[4])
    c.r(z + 3, t - 3, z + 4, foot - 1, F_[2])
    c.box(a - 1, t - 1, z + 1, foot, R[3])
    c.r(a, t, z, t, R[4])
    c.r(a, t, a, foot - 1, R[4])
    c.r(z, t, z, foot - 1, R[1])
    if kind in DOORS:
        DOORS[kind](c, a, z, t, foot, w, h, R, lit_)
    elif kind == 'plank':
        for q in range(1, 4):
            x = a + q * w // 4
            c.r(x, t + 1, x, foot - 1, R[1])
            c.r(x + 1, t + 1, x + 1, foot - 1, R[4] if q < 2 else R[3])
        for y in (t + 8, foot - 13):
            c.r(a, y - 1, a + w * 2 // 3 + 1, y + 3, R[1])
            c.r(a, y, a + w * 2 // 3, y + 2, IRN[2])
            c.r(a, y, a + w * 2 // 3, y, IRN[4])
            for x in range(a + 2, a + w * 2 // 3, 5):
                c.px(x, y + 1, IRN[0])
    else:
        gh = h * (5 if kind == 'half' else 3) // 10
        n = 2 if kind == 'panel' else 3
        gw = (w - 6 - (n - 1) * 2) // n
        for q in range(n):
            x = a + 3 + q * (gw + 2)
            c.r(x - 1, t + 4, x + gw, t + 5 + gh, OUT)
            S.pane(c, x, t + 5, x + gw - 1, t + 4 + gh, lit_)
        if kind == 'half':
            c.r(a + 2, t + 5 + gh // 2, z - 2, t + 5 + gh // 2, R[3])
        for q in range(2):
            x0, x1 = (a + 3, a + w // 2 - 2) if q == 0 else (a + w // 2 + 1, z - 3)
            y0, y1 = t + gh + 10, foot - 5
            c.r(x0, y0, x1, y1, R[2])
            c.r(x0, y0, x1, y0, R[1])
            c.r(x0, y0, x0, y1, R[1])
            c.r(x0 + 1, y1, x1, y1, R[4])
    x = z - 5 if hand > 0 else a + 3
    y = foot - h * 45 // 100
    c.r(x, y, x + 2, y + 5, OUT)
    c.r(x, y, x + 1, y + 4, T.GLD[2])
    c.px(x, y, T.GLD[3])


def step(c, x0, x1, y, n=1, R=STN, deep=5):
    for q in range(n):
        c.box(x0 - q * 5, y + q * deep, x1 + q * 5, y + q * deep + deep, R[3])
        c.r(x0 - q * 5 + 1, y + q * deep + 1, x1 + q * 5 - 1, y + q * deep + 1, R[5])
        c.r(x0 - q * 5 + 1, y + q * deep + deep - 1, x1 + q * 5 - 1, y + q * deep + deep - 1, R[1])


def footing(c, x0, x1, y0, y1, R, seed):
    k = rect(c.w, c.h, x0, y0, x1, y1)
    rng = np.random.default_rng(seed)
    c.on(k, R[2])
    x = x0
    while x <= x1:
        L = int(rng.integers(10, 19))
        t = int(rng.choice([2, 3, 3, 4])) - (x > x0 + (x1 - x0) * .75)
        c.r(x, y0, x + L - 2, y1, R[max(1, t)], k)
        c.r(x, y0 + 1, x + L - 2, y0 + 1, R[min(5, t + 1)], k)
        c.r(x, y1, x + L - 2, y1, R[max(0, t - 1)], k)
        c.r(x + L - 1, y0, x + L - 1, y1, R[0], k)
        x += L
    c.r(x0, y0, x1, y0, OUT)


def chimney(c, x0, x1, y0, y1, R, seed, pots=1, brick=True):
    k = rect(c.w, c.h, x0, y0, x1, y1)
    if brick:
        T.brick(c, k, seed, 7)
    else:
        S3.rubble(c, k, R, seed, course=7)
    ys, xs = grid(c.w, c.h)
    shade(c, k & (xs > x0 + (x1 - x0) * .62), .68)
    shade(c, k & (ys < y0 + 12) & (nz(c.w, c.h, 7, seed) > -.1), .72)
    c.r(x0 - 1, y0, x0 - 1, y1, OUT)
    c.r(x1 + 1, y0, x1 + 1, y1, OUT)
    c.box(x0 - 3, y0 - 5, x1 + 3, y0, R[3])
    c.r(x0 - 2, y0 - 4, x1 + 2, y0 - 4, R[5])
    c.r(x0 - 2, y0 - 1, x1 + 2, y0 - 1, R[1])
    w = (x1 - x0 + 1) / pots
    for q in range(pots):
        x = int(x0 + w * (q + .5)) - 4
        c.box(x, y0 - 13, x + 8, y0 - 5, RED[2])
        c.r(x + 1, y0 - 12, x + 2, y0 - 6, RED[4])
        c.r(x + 7, y0 - 12, x + 7, y0 - 6, RED[1])
        c.r(x + 1, y0 - 12, x + 7, y0 - 12, '#1d1512')


def eave(c, x0, x1, y, R, wall=None, deep=8, roof=None):
    c.r(x0, y, x1, y + 4, OUT)
    c.r(x0 + 1, y + 1, x1 - 1, y + 3, R[3])
    c.r(x0 + 1, y + 1, x1 - 1, y + 1, R[4])
    c.r(x0 + 1, y + 3, x1 - 1, y + 3, R[1])
    if roof:
        H.butts(c, x0, x1, y - 1, roof, int(x0 + y))
        y += 1
    if wall is not None:
        ys, _ = grid(c.w, c.h)
        H.under_eave(c, wall, y + 5, deep + 4, int(x0 + y))


def corner(c, x, y0, y1, R, right=False):
    c.r(x, y0, x + 5, y1, R[3 if not right else 2])
    c.r(x, y0, x + 1, y1, R[4 if not right else 3])
    c.r(x + 5, y0, x + 5, y1, R[1])


def dormer(c, cx, base, hw, R, wall, trim, lit_, seed, up=30):
    """a little gable standing on the roof: base = where its wall meets the slope"""
    w, h = c.w, c.h
    ys, xs = grid(w, h)
    k = rect(w, h, cx - hw + 4, base - up, cx + hw - 4, base)
    gy = base - up - 2
    k |= poly(w, h, [(cx - hw + 4, base - up), (cx, gy - hw + 4), (cx + hw - 4, base - up)])
    t = Cv(w, h)
    S.boards(t, k, wall, seed, step=5)
    t.on(k & (ys < gy - hw + 14 + np.abs(xs - cx)), wall[2])
    W.ring_out(t)
    win(t, cx - 6, base - up + 4, cx + 5, base - 8, trim, lit_, sill=False)
    c.over(t)
    for q in range(hw + 2):                                                                 # its two rakes, shingled over
        for s_ in (-1, 1):
            x = cx + s_ * q
            y = gy - hw + 1 + q
            c.r(x, y - 5, x, y + 3, OUT)
            c.r(x, y - 4, x, y - 1, R[4 if s_ < 0 else 2])
            c.px(x, y - 4, R[5 if s_ < 0 else 3])
            c.r(x, y, x, y + 2, trim[4 if s_ < 0 else 2])


def lantern(c, x, y, lit_):
    c.grid(x - 3, y, "..ooo..\n.o...o.\nooooooo\n.oiiio.\n.oabao.\n.oabao.\n.oaaao.\nooooooo\n.oiiio.", {'o': OUT, 'i': IRN[3], 'a': '#e9a53c' if lit_ else '#8a9aa0', 'b': '#fff0b4' if lit_ else '#c9d6d2'})


def tidy(f, lit_, n, seed_c=9.0):
    """few colours, and the same ones by day and by night"""
    a, b = f(False), f(True)
    ref = Cv(a.w * 2, a.h)
    ref.a[:, :a.w], ref.a[:, a.w:] = a.a, b.a
    c = b if lit_ else a
    Y.tidy(ref, [c], seed_c)
    return c


# ---------------------------------------------------------------- Silas's
def silas(lit_=False):
    """the gravedigger's cottage: fieldstone, a low roof of silver shakes, a lean-to at its side where three stones wait for their names. Canvas 252 x 214, foot (122, 202)"""
    return tidy(_silas, lit_, 70)


def _silas(lit_):
    w, h, cx, Gd = 252, 214, 122, 201
    c = Cv(w, h)
    ys, xs = grid(w, h)
    chimney(c, 44, 66, 22, 70, FLD, 201, brick=False)
    a, z, ev = 28, 186, 116
    wl = rect(w, h, a, ev, z, Gd)
    S3.rubble(c, wl, FLD, 202, course=10)
    H.turn(c, wl, z, 22, 972, course=10)
    c.r(a - 1, ev, a - 1, Gd, OUT)
    c.r(z + 1, ev, z + 1, Gd, OUT)
    # the roof: one slope, sagging a little in the middle
    sag = lambda x: 3 * np.sin(np.clip((x - 40) / 134, 0, 1) * np.pi)
    rf = poly(w, h, [(42, 46), (172, 46), (196, ev), (18, ev)]) & (ys >= 46 + sag(xs))
    shingles(c, rf, SHA, 203, lambda x, y: 3.7 - (x - 30) / 120 - (y > ev - 14) * .5, course=9)
    k = rf & ~np.roll(rf, 1, 0)
    c.on(k | np.roll(k, 1, 0) & rf, SHA[5])
    ms = nz(w, h, 9, 204)
    for (x0, r) in ((34, 15), (84, 6), (182, 8)):
        k = rf & (np.hypot((xs - x0) / 1.8, ys - ev) < r + 3 * ms)
        c.on(k, '#5d6a34')
        c.on(k & (nz(w, h, 4, 205) > .2), '#77853e')
        c.on(k & ~np.roll(k, 1, 0), '#98a350')
    t = Cv(w, h)
    t.on(rf, OUT)
    c.on(Y.edge(rf), OUT)
    dormer(c, 142, 104, 19, SHA, WTH, WTH, lit_, 206)
    eave(c, 16, 198, ev, WTH, wl)
    # quoins, the door, the windows
    for q, y in enumerate(range(ev + 6, Gd - 4, 11)):
        L = 14 if q % 2 else 9
        for x0, x1 in ((a, a + L), (z - L, z)):
            c.r(x0, y, x1, y + 9, FLD[4 if x0 == a else 3])
            c.r(x0, y, x1, y, FLD[5 if x0 == a else 4])
            c.r(x0, y + 9, x1, y + 9, FLD[1])
            c.r(x1 if x0 == a else x0, y, x1 if x0 == a else x0, y + 9, FLD[1])
    c.r(cx - 22, 142, cx + 22, 147, OUT)                                                             # a stone over the door, a year cut in it
    c.r(cx - 21, 138, cx + 21, 146, FLD[4])
    c.r(cx - 21, 138, cx + 21, 138, FLD[5])
    c.r(cx - 22, 137, cx + 22, 137, OUT)
    c.r(cx - 21, 146, cx + 21, 146, FLD[2])
    n = sum(G.wide(q) + 2 for q in 'SEXTON') - 2                                                   # cut into it, long ago
    x = cx - n // 2
    for q in 'SEXTON':
        c.grid(x + 1, 140, G.LET[q].strip('\n'), {'b': FLD[5]})
        c.grid(x, 139, G.LET[q].strip('\n'), {'b': FLD[0]})
        x += G.wide(q) + 2
    door(c, cx, Gd, 26, 48, FRN, WTH, lit_, 'plank')
    win(c, 50, 150, 78, 178, WTH, lit_, bars=(2, 1), curtain=None)
    win(c, 156, 152, 172, 178, WTH, lit_, bars=(1, 1))
    if lit_:
        c.grid(62, 170, "..y..\n..Y..\n.www.\n.www.\n.www.\n.www.\n.www.", {'y': '#fff0b4', 'Y': '#fbd27a', 'w': CRM[3]})
    else:
        c.grid(62, 172, "..o..\n.www.\n.www.\n.www.\n.www.", {'o': OUT, 'w': CRM[3]})
    c.r(62, 177, 66, 178, OUT)
    footing(c, a - 2, z + 2, Gd - 5, Gd, FLD, 207)
    step(c, cx - 19, cx + 19, Gd - 4, 1, FLD, 7)
    lantern(c, cx + 28, 152, lit_)
    c.r(cx + 28, 149, cx + 28, 151, OUT)
    # the lean-to
    t = Cv(w, h)
    x0, x1 = z + 2, z + 58
    t.r(x0, 140, x1 - 6, Gd - 1, DRK)
    for x in range(x0 + 5, x1 - 6, 8):
        t.r(x, 140, x, Gd - 1, '#29222b')
    t.r(x0, 140, x1, 152, '#0f0d13')
    W.ring_out(t)
    for i, (x, hh, R, top) in enumerate(((x0 + 2, 34, STN, 0), (x0 + 19, 40, FLD, 1), (x0 + 35, 30, SLT, 0))):        # three stones, nothing on them yet
        k = rect(w, h, x, Gd - hh + 7, x + 14, Gd) | (ell(w, h, x + 7, Gd - hh + 7, 7.5, 7) if top else rect(w, h, x + 1, Gd - hh + 5, x + 13, Gd))
        s = Cv(w, h)
        s.on(k, R[3])
        s.on(k & (xs < x + 3), R[5])
        s.on(k & (xs > x + 11), R[1])
        s.on(k & ~np.roll(k, 1, 0), R[5])
        s.r(x + 4, Gd - hh + 13, x + 9, Gd - hh + 13, R[2]) if i == 1 else None
        s.r(x + 4, Gd - hh + 14, x + 7, Gd - hh + 14, R[1]) if i == 1 else None
        W.ring_out(s)
        t.over(s)
    c.over(t)
    k = poly(w, h, [(z - 2, 126), (z + 60, 141), (z + 60, 146), (z - 2, 134)])
    c.on(k, SHA[3])
    c.on(k & (ys < 126 + (xs - z + 2) * .24 + 2), SHA[5])
    c.on(k & (ys > 131 + (xs - z + 2) * .2), SHA[1])
    for x in range(z + 4, z + 60, 9):
        c.on(k & (xs == x), SHA[1])
    c.on(Y.edge(k), OUT)
    c.r(x1 - 6, 146, x1 - 2, Gd, WTH[3])
    c.r(x1 - 6, 146, x1 - 5, Gd, WTH[5])
    c.r(x1 - 2, 146, x1 - 2, Gd, WTH[1])
    c.r(x1 - 7, 146, x1 - 7, Gd, OUT)
    c.r(x1 - 1, 146, x1 - 1, Gd, OUT)
    W.ring_out(c)
    t = Cv(w, h)                                                                                    # his spade, by the door
    F.spade(t, 95, Gd + 1, tall=46)
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, 30, 100)
    S.under(c, Gd + 1, 146, 240)
    S.shrub(c, 38, Gd + 2, 14, 16, 208)
    weeds(c, Gd + 3, ((50, 88), (150, 184), (196, 232)), 209)
    return c


# ---------------------------------------------------------------- the school
def leafpic(c, x, y, v):
    c.grid(x, y, ("..a..\n.aaa.\naabaa\n.aba.\n..b..", ".a.a.\naaaaa\n.aba.\n.aba.\n..b..", ".oo..\nppppp\npPpPp\nppppp\n.ppp.")[v % 3], {'a': ('#c9532e', '#d99a34', '#a8842c')[v % 3], 'b': '#7a3a20', 'p': PUM[2], 'P': PUM[1], 'o': '#5c7030'})


def school(lit_=False):
    """the schoolhouse: mustard boards, a green roof, a bell over it, paper leaves in every window. Canvas 304 x 296, foot (152, 284)"""
    return tidy(_school, lit_, 72)


def _school(lit_):
    w, h, cx, Gd = 304, 296, 152, 283
    c = Cv(w, h)
    ys, xs = grid(w, h)
    half, fall, ay = 138, 90, 104
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wl = rect(w, h, cx - 122, ay, cx + 122, Gd) & (ys > line)
    S.boards(c, wl, MUS, 221, step=6)
    H.turn(c, wl, cx + 116, 18, 931, course=6)
    shade(c, wl & (ys <= line + 14), .76)
    corner(c, cx - 122, 184, Gd, CRM + [CRM[4]])
    corner(c, cx + 117, 184, Gd, CRM + [CRM[4]], True)
    # a belt of trim under the gable, the year in a painted round
    c.box(cx - 122, 190, cx + 122, 196, CRM[3])
    c.r(cx - 121, 191, cx + 121, 191, CRM[4])
    c.r(cx - 121, 195, cx + 121, 195, CRM[1])
    k = ell(w, h, cx, 150, 21, 21)
    c.on(k, OUT)
    k = ell(w, h, cx, 150, 20, 20)
    c.on(k, CRM[3])
    c.on(k & (xs + ys < cx + 150 - 12), CRM[4])
    k = ell(w, h, cx, 150, 16.4, 16.4)
    c.on(k, OUT)
    k = ell(w, h, cx, 150, 15.4, 15.4)
    c.on(k, GRN[2])
    c.on(k & (xs + ys > cx + 150 + 10), GRN[1])
    n = sum(G.wide(q) + 1 for q in '1887') - 1
    x = cx - n // 2
    for q in '1887':
        c.grid(x + 1, 148, G.LET[q].strip('\n'), {'b': GRN[0]})
        c.grid(x, 147, G.LET[q].strip('\n'), {'b': CRM[4]})
        x += G.wide(q) + 1
    # the windows: tall, twelve lights each, paper leaves on the glass
    for i, x0 in enumerate((cx - 110, cx - 75, cx + 55, cx + 90)):
        win(c, x0, 212, x0 + 20, 254, CRM + [CRM[4]], lit_, bars=(1, 2), hood=True)
        for j, (dx, dy) in enumerate(((2, 3), (13, 17), (3, 32))):
            if i in (0, 2) and (i + j) % 4 != 3:
                leafpic(c, x0 + dx, 212 + dy, i + j)
        g = rect(w, h, x0, 212, x0 + 20, 254)
        cr = [M(q, DIM[2], .4) for q in CRM] if lit_ else CRM
        if i == 1:                                                                                        # a blind, let down crooked
            for q in range(21):
                c.r(x0 + q, 212, x0 + q, 230 + q // 7, cr[3], g)
                c.r(x0 + q, 230 + q // 7, x0 + q, 231 + q // 7, cr[1], g)
            c.r(x0, 212, x0 + 20, 213, cr[1], g)
            c.r(x0 + 10, 233, x0 + 10, 238, cr[4], g)
        if i == 3:                                                                                        # the globe on its stand, and three books
            t = Cv(w, h)
            t.on(ell(w, h, x0 + 7, 243, 5, 5), '#5f8f9c')
            t.on(ell(w, h, x0 + 5, 242, 2.4, 3), '#a8b06a')
            t.on(ell(w, h, x0 + 9, 245, 1.8, 2), '#a8b06a')
            t.r(x0 + 6, 249, x0 + 8, 254, OAK[3])
            for q, col in enumerate(('#a8443a', '#c99b3a', '#4e6a80')):
                t.r(x0 + 14 + q * 2, 245 + q % 2, x0 + 15 + q * 2, 254, col)
            W.ring_out(t)
            t.a[~g] = 0
            c.over(t)
    # the bell in its cote, set back on the ridge
    m = S.gable_roof(c, cx, ay, half, fall, 34, FRN, 222)
    S.rakes(c, cx, ay, half, fall, 5, CRM, FRN)
    b0, b1 = 34, 92
    bk = poly(w, h, [(cx - 24, 78), (cx + 24, 78), (cx + 24, 109), (cx, 93), (cx - 24, 109)])                 # it stands astride the ridge
    H.dim(c, poly(w, h, [(cx + 24, 96), (cx + 44, 112), (cx + 44, 126), (cx + 24, 112)]) & c.m, .9)
    c.on(bk, MUS[3])
    for y in range(81, 109, 4):
        c.r(cx - 23, y, cx + 23, y, MUS[2], bk)
        c.r(cx - 23, y + 1, cx - 2, y + 1, MUS[4], bk)
    H.turn(c, bk, cx + 24, 16, 941, course=4, d=.8)
    c.on(Y.edge(bk), OUT)
    c.box(cx - 27, 74, cx + 27, 79, CRM[3])
    c.r(cx - 26, 75, cx + 26, 75, CRM[4])
    c.r(cx - 26, 78, cx + 26, 78, CRM[1])
    c.r(cx - 20, 44, cx + 20, 74, '#1d2230')
    for x in (cx - 21, cx + 15):
        c.box(x, 40, x + 6, 74, CRM[3])
        c.r(x + 1, 41, x + 1, 73, CRM[4])
        c.r(x + 5, 41, x + 5, 73, CRM[1])
    k = rect(w, h, cx - 14, 40, cx + 14, 50) & (((xs - cx) / 14.5) ** 2 + ((ys - 51) / 9) ** 2 > 1)
    c.on(k, CRM[2])
    c.r(cx - 13, 47, cx + 13, 48, OAK[2])                                                               # the bell
    c.grid(cx - 9, 48, "........oo.........\n.......oggo........\n......ogghdo.......\n.....oghggddo......\n.....oghgdddo......\n.....oghgdddo......\n....oghggdddeo.....\n....oghggdddeo.....\n...oghgggddddeo....\n...oghgggddddeo....\n..ohhgggggddddeo...\n..ooooooooooooooo..\n........oeo........\n........ooo........".replace('...................', ''), {'o': OUT, 'h': T.GLD[3], 'g': T.GLD[2], 'd': T.GLD[1], 'e': T.GLD[0]})
    k = poly(w, h, [(cx - 30, 42), (cx + 30, 42), (cx + 4, 15), (cx - 4, 15)])
    shingles(c, k, FRN, 223, lambda x, y: 3.9 if x < cx else 2.2, course=7)
    c.on(Y.edge(k), OUT)
    c.r(cx - 30, 42, cx + 30, 43, OUT)
    H.vane(c, cx, 9, T.GLD, IRN, 15)
    # the porch: two posts, a small gable with SCHOOL on it, both doors
    door(c, cx - 14, Gd - 9, 25, 54, GRN, CRM + [CRM[4]], lit_, 'half')
    door(c, cx + 13, Gd - 9, 25, 54, GRN, CRM + [CRM[4]], lit_, 'half', hand=-1)
    c.r(cx - 1, Gd - 63, cx - 1, Gd - 9, OUT)
    t = Cv(w, h)
    for x in (cx - 41, cx + 36):
        t.r(x, 224, x + 5, Gd - 9, CRM[3])
        t.r(x, 224, x + 1, Gd - 9, CRM[4])
        t.r(x + 4, 224, x + 5, Gd - 9, CRM[1])
        t.r(x - 1, 222, x + 6, 225, CRM[4])
    k = poly(w, h, [(cx - 43, 222), (cx + 43, 222), (cx, 200)])
    t.on(k, MUS[3])
    t.on(k & (ys < 198 + np.abs(xs - cx) * .54 + 6), MUS[2])
    t.r(cx - 43, 207, cx + 43, 222, T.GRN[2])
    t.r(cx - 43, 207, cx + 43, 208, T.GRN[4])
    t.r(cx - 43, 220, cx + 43, 222, T.GRN[1])
    W.ring_out(t)
    c.over(t)
    T.word(c, cx - T.width('SCHOOL') // 2, 211, 'SCHOOL', CRM[4], T.GRN[0])
    for q in range(48):
        for s_ in (-1, 1):
            x, y = cx + s_ * q, 187 + int(q * .42)
            c.r(x, y - 1, x, y + 8, OUT)
            c.r(x, y, x, y + 4, FRN[4 if s_ < 0 else 2])
            c.px(x, y, FRN[5 if s_ < 0 else 3])
            c.r(x, y + 5, x, y + 7, CRM[4 if s_ < 0 else 2])
    footing(c, cx - 124, cx + 124, Gd - 9, Gd, STN, 224)
    step(c, cx - 40, cx + 40, Gd - 9, 2, STN, 5)
    W.ring_out(c)
    S.under(c, Gd + 1, cx - 122, cx - 66)
    S.under(c, Gd + 1, cx + 68, cx + 122)
    for (x, rx, hi, sd) in ((cx - 110, 13, 13, 225), (cx - 86, 11, 10, 226), (cx + 90, 12, 12, 227), (cx + 112, 13, 15, 228)):
        S.shrub(c, x, Gd + 2, rx, hi, sd)
    return c


# ---------------------------------------------------------------- Nell's
def nell(lit_=False):
    """the joiner's: the workshop below with its doors slid open, a home of cedar shingles over it, a saw for a sign. Canvas 236 x 256, foot (118, 244)"""
    return tidy(_nell, lit_, 74)


def _nell(lit_):
    w, h, cx, Gd = 236, 256, 118, 243
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z, ev, fl = 24, 212, 98, 166
    chimney(c, 172, 194, 26, 70, STN, 241, brick=True)
    # below: broad boards; above: shingles, a hand's breadth further out
    lo = rect(w, h, a + 4, fl, z - 4, Gd)
    upright(c, lo, WTH, 242, step=9)
    up = rect(w, h, a, ev, z, fl - 5)
    shingles(c, up, CED, 243, lambda x, y: 3.2 - (x > z - 24) * .9, course=8, wide=(6, 7, 8, 9), worn=.05)
    c.r(a - 1, ev, a - 1, fl, OUT)
    c.r(z + 1, ev, z + 1, fl, OUT)
    for x in (a + 3, z - 3):
        c.r(x, fl, x, Gd, OUT)
    shade(c, lo & (ys < fl + 9), .62)
    # the roof
    rf = poly(w, h, [(34, 34), (202, 34), (222, ev), (14, ev)])
    shingles(c, rf, SBL, 244, lambda x, y: 3.9 - (x - 30) / 110 - (y > ev - 12) * .4, course=9)
    k = rf & ~np.roll(rf, 1, 0)
    c.on(k | np.roll(k, 1, 0) & rf, SBL[5])
    c.on(Y.edge(rf), OUT)
    dormer(c, 76, 86, 20, SBL, CED, CRM + [CRM[4]], lit_, 245)
    eave(c, 12, 224, ev, CRM, up, roof=SBL)
    CR = CRM + [CRM[4]]
    corner(c, a, ev + 5, fl - 5, CR)
    corner(c, z - 5, ev + 5, fl - 5, CR, True)
    # upstairs: two windows with boxes of late flowers, the sign between them
    for x0 in (44, 160):
        win(c, x0, 116, x0 + 32, 142, CR, lit_, bars=(2, 1), curtain=[OUT, SBL[2], SBL[4], '#dfe6df'], sill=False)
        c.box(x0 - 6, 147, x0 + 38, 155, OAK[3])
        c.r(x0 - 5, 148, x0 + 37, 148, OAK[5])
        c.r(x0 - 5, 154, x0 + 37, 154, OAK[1])
        rng = np.random.default_rng(x0)
        for x in range(x0 - 5, x0 + 38, 3):
            y = 146 - int(rng.integers(0, 4))
            c.r(x, y, x + 2, 148, MOS[int(rng.integers(0, 3))])
            if rng.random() < .6:
                q = ('#d8553c', '#f0a040', '#f4d27a')[int(rng.integers(0, 3))]
                c.r(x, y - 1, x + 1, y, q)
    for x in (cx - 26, cx + 24):
        c.r(x, 113, x + 1, 120, IRN[1])
    c.box(cx - 32, 120, cx + 32, 135, SBL[2])
    c.r(cx - 31, 121, cx + 31, 121, SBL[4])
    c.r(cx - 31, 134, cx + 31, 134, SBL[1])
    T.word(c, cx - T.width('HARTLEY') // 2, 124, 'HARTLEY', CRM[4], SBL[0])
    c.grid(cx - 27, 139, "ooooooo........................................ooooo...\noiiiiiiiooooooooooooooooooooooooooooooooooooooowwwwwo..\noijjiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiowvvvwwo.\noijjjjjiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiowvoovwo.\n.oojjjjjjjjjjjjjjjjjjiiiiiiiiiiiiiiiiiiiiiiiiiiowvoovwo.\n...oojojojojojojjjjjjjjjjjjjjjjjjiiiiiiiiiiiiiiowvvvwo..\n.....o.o.o.o.o.ojojojojojojojjjjjjjjjjjjjjjjjjjowwwwo...\n................o.o.o.o.o.o.ojojojojojojojojojojoooo....\n.............................o.o.o.o.o.o.o.o.o.o........",
           {'o': OUT, 'i': IRN[4], 'j': IRN[3], 'w': OAK[4], 'v': OAK[3]})
    # the great beam between the floors, its ends showing
    c.box(a - 4, fl - 6, z + 4, fl, OAK[2])
    c.r(a - 3, fl - 5, z + 3, fl - 5, OAK[4])
    c.r(a - 3, fl - 1, z + 3, fl - 1, OAK[1])
    for x in range(a + 4, z - 4, 22):
        c.box(x, fl, x + 6, fl + 5, OAK[3])
        c.r(x + 1, fl + 1, x + 1, fl + 4, OAK[5])
    # the workshop, open to the street
    x0, x1, y0 = 34, 96, fl + 12
    c.box(x0, y0, x1, Gd - 4, DRK)
    k = rect(w, h, x0 + 1, y0 + 1, x1 - 1, Gd - 5)
    ins = lambda q: M(q, '#e8a64c', .28) if lit_ else M(q, DRK, .35)
    for y in range(y0 + 6, Gd - 14, 7):                                                                   # its back wall
        c.r(x0 + 1, y, x1 - 1, y + 5, ins('#4a352c'), k)
    c.r(x0 + 1, Gd - 14, x1 - 1, Gd - 5, ins('#7d6048'))
    shade(c, k & (ys < y0 + 8), .55)
    c.grid(x0 + 6, y0 + 9, "wwo......................\nwowiiiiiiiiiiiiiiiiiiiiii\nwowjiiiiiiiiiiiiiiiijjj..\nwwojjjjjjjjjjj...........", {'o': DRK, 'i': ins(IRN[4]), 'j': ins(IRN[2]), 'w': ins(OAK[4])})
    for i, x in enumerate((x0 + 38, x0 + 44, x0 + 50)):                                                      # chisels in a rack
        c.r(x, y0 + 8, x + 1, y0 + 12, ins(OAK[4]))
        c.r(x, y0 + 13, x + 1, y0 + 18, ins(IRN[4]))
    c.r(x0 + 36, y0 + 13, x0 + 54, y0 + 14, ins(OAK[2]))
    c.box(x0 + 5, Gd - 29, x1 - 7, Gd - 24, ins(OAK[4]), DRK)                                                  # the bench, a chair half made on it
    c.r(x0 + 6, Gd - 28, x1 - 8, Gd - 28, ins(OAK[5]))
    for x in (x0 + 9, x1 - 14):
        c.box(x, Gd - 24, x + 4, Gd - 7, ins(OAK[3]), DRK)
    c.r(x0 + 13, Gd - 13, x1 - 14, Gd - 12, ins(OAK[2]))
    P = ins(OAK[5]), ins(OAK[3])
    for x in (x0 + 17, x0 + 31):
        c.r(x, Gd - 52, x + 1, Gd - 30, P[0])
    for y in (Gd - 51, Gd - 46, Gd - 40):
        c.r(x0 + 17, y, x0 + 32, y + 1, P[1] if y > Gd - 50 else P[0])
    c.r(x0 + 17, Gd - 37, x0 + 34, Gd - 35, P[0])
    c.r(x0 + 34, Gd - 37, x0 + 34, Gd - 30, P[1])
    c.grid(x0 + 41, Gd - 35, "...oo.....\n..owwo.oo.\nooiiwwowwo\nwwwwwwwwwo\nvvvvvvvvvo", {'o': DRK, 'w': ins(OAK[4]), 'v': ins(OAK[2]), 'i': ins(IRN[4])})
    for (x, y) in ((x0 + 8, Gd - 7), (x0 + 14, Gd - 8), (x0 + 24, Gd - 7), (x0 + 30, Gd - 9), (x0 + 40, Gd - 7), (x0 + 47, Gd - 8)):
        c.grid(x, y, ".ab\naba", {'a': ins('#f0d8a0'), 'b': ins('#c9a066')})
    if lit_:                                                                                                # a lamp over the bench
        c.r(x0 + 30, y0 + 1, x0 + 30, y0 + 5, OUT)
        c.grid(x0 + 26, y0 + 5, "...ooo...\n..obbbo..\n.oyyyyyo.\n..YYYYY..", {'o': OUT, 'b': SBL[2], 'y': '#fff0b4', 'Y': '#fbd27a'})
    c.box(x0 - 6, y0 - 8, 120 - 14, y0 - 4, IRN[2])                                                           # the rail and the one door pushed along it, before the wall
    c.r(x0 - 5, y0 - 7, 120 - 15, y0 - 7, IRN[4])
    c.box(x0 - 5, y0 - 5, x0 + 9, Gd - 4, SBL[2])
    c.r(x0 - 4, y0 - 4, x0 - 4, Gd - 5, SBL[4])
    c.r(x0 - 4, y0 - 4, x0 + 8, y0 - 4, SBL[4])
    for x in (x0, x0 + 4):
        c.r(x, y0 - 3, x, Gd - 5, SBL[1])
    for y in (y0 + 8, Gd - 22):
        c.r(x0 - 4, y, x0 + 8, y + 3, SBL[3])
        c.r(x0 - 4, y + 4, x0 + 8, y + 4, SBL[0])
    # her own door, a window with the finished one in it, boards leaned at the corner
    door(c, cx + 5, Gd - 4, 27, 54, SBL, CR, False, 'six')
    win(c, 151, fl + 22, 182, Gd - 24, CR, lit_, bars=(1, 0))
    k = lambda q: M(q, DIM[2], .3) if lit_ else M(q, GLS[1], .25)
    for x in (158, 172):
        c.r(x, Gd - 50, x + 1, Gd - 24, k(OAK[4]))
    for y in (Gd - 49, Gd - 45):
        c.r(158, y, 173, y + 1, k(OAK[4]))
    c.r(156, Gd - 38, 175, Gd - 36, k(OAK[5]))
    c.r(156, Gd - 35, 175, Gd - 35, k(OAK[2]))
    footing(c, a + 2, z - 2, Gd - 4, Gd, STN, 246)
    step(c, cx - 14, cx + 24, Gd - 3, 1, STN, 6)
    lantern(c, cx + 27, fl + 20, lit_)
    W.ring_out(c)
    t = Cv(w, h)
    for i, (x, hh, q) in enumerate(((200, 86, 4), (206, 74, 3), (211, 92, 5), (217, 66, 4))):
        for y in range(hh):
            X = x - (1 if y > hh * .45 else 0)                                               # straight boards, stood up on end: one step in their whole length
            t.r(X, Gd - y, X + 4, Gd - y, OAK[q])
            t.px(X, Gd - y, OAK[min(5, q + 1)])
            t.px(X + 4, Gd - y, OAK[1])
            t.px(X + 5, Gd - y, OUT)
    W.ring_out(t)
    c.over(t)
    S.under(c, Gd + 1, 30, 100)
    S.under(c, Gd + 1, 146, 222)
    weeds(c, Gd + 3, ((28, 40), (144, 170), (178, 196), (214, 226)), 247)
    return c


# ---------------------------------------------------------------- Otto's
def bait(lit_=False):
    """the bait shop: a tall narrow shack of blue shingles, a net loft in its gable where Otto sleeps, floats and nets on its wall. Canvas 220 x 236, foot (106, 224).
    By night only the loft is lit"""
    return tidy(_bait, lit_, 74)


def _bait(lit_):
    w, h, cx, Gd = 220, 236, 106, 223
    c = Cv(w, h)
    ys, xs = grid(w, h)
    half, fall, ay = 88, 82, 46
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wl = rect(w, h, cx - 74, ay, cx + 74, Gd) & (ys > line)
    shingles(c, wl, HAR, 261, lambda x, y: 3.0 - (x > cx + 56) * .8 - (y > Gd - 14) * .5, course=7, wide=(6, 7, 8, 10), worn=.06)
    shade(c, wl & (ys <= line + 13), .70)
    CR = CRM + [CRM[4]]
    corner(c, cx - 74, 118, Gd, CR)
    corner(c, cx + 69, 118, Gd, CR, True)
    # a pipe, then the roof
    c.box(cx + 38, 34, cx + 46, 92, IRN[2])
    c.r(cx + 39, 35, cx + 40, 92, IRN[4])
    c.r(cx + 45, 35, cx + 45, 92, IRN[1])
    for y in (52, 70):
        c.r(cx + 38, y, cx + 46, y, IRN[1])
    c.box(cx + 34, 26, cx + 50, 33, IRN[3])
    c.r(cx + 35, 27, cx + 49, 27, '#c3c8cc')
    S.gable_roof(c, cx, ay, half, fall, 28, SHA, 262)
    S.rakes(c, cx, ay, half, fall, 5, CRM, SHA)
    # the loft: his window, a beam and a block over it for hauling nets
    win(c, cx - 15, 90, cx + 14, 116, CR, lit_, bars=(1, 1), curtain=[OUT, RED[1], RED[3], RED[4]])
    if lit_:
        c.on(rect(w, h, cx - 15, 92, cx + 14, 116) & (np.abs(ys - 105) > 0) & (c.a[..., 0] == Y.rgb(DIM[2])[0]) & (c.a[..., 1] == Y.rgb(DIM[2])[1]), DIM[3])
    c.box(cx - 4, 62, cx + 3, 80, OAK[3])
    c.r(cx - 3, 63, cx - 3, 79, OAK[5])
    c.grid(cx - 5, 77, "..ooooo..\n.oiiiiio.\noijjojjio\noijooojio\noijjojjio\n.oiiiiio.\n..ooooo..", {'o': OUT, 'i': IRN[4], 'j': IRN[2]})
    # the sign: a fish, and what's for sale
    c.box(cx - 46, 128, cx + 46, 146, OAK[3])
    c.r(cx - 45, 129, cx + 45, 129, OAK[5])
    c.r(cx - 45, 145, cx + 45, 145, OAK[1])
    x = cx - 39
    for ch in 'BAIT':
        c.grid(x + 1, 135, G.LET[ch].strip('\n'), {'b': OAK[0]})
        c.grid(x, 134, G.LET[ch].strip('\n'), {'b': CRM[4]})
        x += G.wide(ch) + 2
    c.grid(cx - 4, 131, "...............ooooooo...........\noo.........ooooghhhhhhoooo.......\noghoo....oogghhhhhhhhhhhhhoo.....\n.oghhoooogghhhhhhhhhhhhhohhhoo...\n..oghhhhhhhhhhhhhhhhhhhhhhhhhho..\n..oggggghhhhhhhhhhhhhhhhhhhhooo..\n.oggoooogggghhhhhhhhhhhhhhhoo....\noggo....ooggggghhhhhhhhhooo......\nooo.......ooooogggggoooo.........\n...............ooooo.............",
           {'o': OUT, 'g': TNR[2], 'h': TNR[4]})
    # the door, and a hatch with its board let down for a counter
    door(c, cx, Gd - 5, 26, 56, OXR, CR, False, 'panel')
    x0, x1, y0, y1 = cx + 27, cx + 62, 160, 186
    win(c, x0, y0, x1, y1, CR, False, bars=(0, 0), sill=False)
    for i, (x, q) in enumerate(((x0 + 5, '#d8553c'), (x0 + 12, '#f0c04c'), (x0 + 19, '#6fb0a0'), (x0 + 27, '#e8e0c8'))):               # lures, on their threads
        L = (7, 11, 6, 9)[i]
        c.r(x, y0, x, y0 + L, CRM[2])
        c.r(x - 1, y0 + L, x + 1, y0 + L + 4, q)
        c.px(x + 1, y0 + L + 4, OUT)
        c.px(x, y0 + L + 5, IRN[4])
    c.box(x0 - 7, y1 + 5, x1 + 6, y1 + 10, WTH[4])
    c.r(x0 - 6, y1 + 6, x1 + 5, y1 + 6, WTH[5])
    for x in (x0 - 2, x1 - 1):
        c.box(x, y1 + 10, x + 3, y1 + 18, WTH[2])
    c.grid(x0 + 2, y1 - 3, ".ooooooo.\noiiiiiiio\nojjjjjjjo\n.oijjjio.\n.oijjjio.\n.oijjjio.\n.oijjjio.\n.ooooooo.", {'o': OUT, 'i': IRN[4], 'j': IRN[3]})                                             # a pail of worms, a tin
    c.box(x0 + 17, y1 - 2, x0 + 26, y1 + 4, RED[2])
    c.r(x0 + 18, y1 - 1, x0 + 25, y1 - 1, RED[4])
    # a net on the wall, its floats along the top
    t = Cv(w, h)
    sag = lambda u: 12 * np.sin(u * 2 * np.pi) if u < .5 else 8 * np.sin((u - .5) * 2 * np.pi)              # hung from three nails: it sags twice, and drags at the hem
    knot = {}
    for r_ in range(7):
        for j in range(7):
            u = min(1., max(0., (j + (r_ % 2) * .5) / 6.))
            knot[r_, j] = (cx - 65 + u * 40 + (.5 - u) * r_ * 1.2, 155 + sag(u) * (1 - r_ * .07) + r_ * 6 + (2 if r_ == 6 and j % 2 else 0))
    for off, col in ((1, HAR[1]), (0, '#d9c9a0')):
        for (r_, j), (x0_, y0_) in knot.items():
            for q in ((r_ + 1, j), (r_ + 1, j - 1 if r_ % 2 == 0 else j + 1)):
                if q in knot:
                    x1_, y1_ = knot[q]
                    n_ = int(max(abs(x1_ - x0_), abs(y1_ - y0_), 1))
                    for e_ in range(n_ + 1):
                        c.px(int(round(x0_ + (x1_ - x0_) * e_ / n_)) + off, int(round(y0_ + (y1_ - y0_) * e_ / n_)) + off, col)
        for e_ in range(41):
            c.px(cx - 65 + e_ + off, int(round(155 + sag(e_ / 40.))) + off, col)
    for i, x in enumerate((cx - 65, cx - 55, cx - 45, cx - 35, cx - 26)):
        u1 = (x - cx + 66) / 42.
        y = int(153 + (13 * np.sin(u1 * 2 * np.pi) if u1 < .5 else 9 * np.sin((u1 - .5) * 2 * np.pi)))
        c.grid(x - 3, y - 2, ".ooooo.\nohhffdo\nohfffdo\noffffdo\noffdddo\n.ooooo.", {'o': OUT, 'h': ('#f0a080', '#fbe6a8')[i % 2], 'f': ('#c9452e', '#e0a83c')[i % 2], 'd': ('#7a2a2c', '#97702c')[i % 2]})
    footing(c, cx - 76, cx + 76, Gd - 5, Gd, STN, 263)
    step(c, cx - 20, cx + 20, Gd - 5, 1, WTH, 8)
    lantern(c, cx - 21, 158, False)
    W.ring_out(c)
    # out on the ground: rods in a cask, two pots
    t = Cv(w, h)
    for (x0, lean, top, reel) in ((187, -7, 108, 168), (194, 2, 98, 172), (200, 10, 114, 166)):              # straight cane, thick at the hand, its tip bent by the line
        n_ = 198 - top
        for q in range(n_):
            y = 198 - q
            x = x0 + int(lean * q / n_ + (1.6 if lean > 0 else -1.6) * max(0, (q - n_ * .82) / (n_ * .18)) ** 2)
            t.px(x, y, OAK[5] if q % 17 else OAK[2])
            if q < n_ * .55:
                t.px(x + 1, y, OAK[2])
            if y in (reel, reel - 1, reel - 2):
                t.r(x - 3, y, x - 1, y, IRN[4 if y == reel - 2 else 3])
    W.ring_out(t)
    c.over(t)
    b = F.barrel()
    b.a[:8] = 0
    c.over(b, 176, Gd - 34)
    p = Cv(40, 30)
    ys2, xs2 = grid(40, 30)
    k = (((xs2 - 18) / 17) ** 2 + ((ys2 - 27) / 21) ** 2 <= 1) & (ys2 <= 27)
    p.on(k, '#3a2c2a')
    p.on(k & (((xs2 + ys2) % 6 < 1) | ((xs2 - ys2) % 6 < 1)), '#c9b88e')
    for x in (3, 13, 23, 33):
        p.r(x, 6, x + 1, 27, OAK[3], k)
        p.r(x, 6, x, 27, OAK[5], k)
    p.r(0, 25, 39, 27, OAK[3], k)
    p.r(0, 25, 39, 25, OAK[5], k)
    W.ring_out(p)
    c.over(p, 10, Gd - 27)
    S.under(c, Gd + 1, cx - 74, cx - 26)
    S.under(c, Gd + 1, cx + 26, cx + 70)
    weeds(c, Gd + 3, ((cx - 60, cx - 26), (cx + 26, cx + 66), (4, 10)), 264)
    return c


FEET = {'silas': (122, 202), 'school': (152, 284), 'nell': (122, 244), 'bait': (106, 224)}
MAKE = {'silas': silas, 'school': school, 'nell': nell, 'bait': bait}
