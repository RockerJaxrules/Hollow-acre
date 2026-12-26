#!/usr/bin/env python3
"""signs_f.py: what stands along the roads. Boards the game puts together itself, whatever they say (sign_bits: the board in one line and in two, its pointed ends, its
post; sign_letters: every letter), the two street names, a bench, a birdbath, Silas's coffins, a dustbin. 1 px = 1 game px, light from the top left."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
import yard_f as Y
import yard3_f as W
import town_f as T
import farm_f as F
from farm_f import Cv, M, OUT, OAK, CRM, IRN, STN, WTH, grid, nz, rect, ell, poly, weeds

L_ = {
    'B': "bbb.\nb..b\nb..b\nbbb.\nb..b\nb..b\nbbb.", 'D': "bbb.\nb..b\nb..b\nb..b\nb..b\nb..b\nbbb.", 'F': "bbbb\nb...\nb...\nbbb.\nb...\nb...\nb...", 'I': "b\nb\nb\nb\nb\nb\nb",
    'J': "...b\n...b\n...b\n...b\n...b\nb..b\n.bb.", 'K': "b..b\nb..b\nb.b.\nbb..\nb.b.\nb..b\nb..b", 'Q': ".bb.\nb..b\nb..b\nb..b\nb..b\nb.b.\n.b.b", 'V': "b...b\nb...b\nb...b\nb...b\n.b.b.\n.b.b.\n..b..",
    'X': "b..b\nb..b\n.bb.\n.bb.\n.bb.\nb..b\nb..b", 'Z': "bbbb\n...b\n..b.\n.b..\n.b..\nb...\nbbbb", '0': ".bb.\nb..b\nb..b\nb..b\nb..b\nb..b\n.bb.", '1': ".b\nbb\n.b\n.b\n.b\n.b\n.b",
    '2': ".bb.\nb..b\n...b\n..b.\n.b..\nb...\nbbbb", '3': "bbb.\n...b\n...b\n.bb.\n...b\n...b\nbbb.", '4': "b..b\nb..b\nb..b\nbbbb\n...b\n...b\n...b", '5': "bbbb\nb...\nbbb.\n...b\n...b\nb..b\n.bb.",
    '6': ".bb.\nb...\nb...\nbbb.\nb..b\nb..b\n.bb.", '7': "bbbb\n...b\n...b\n..b.\n..b.\n.b..\n.b..", '8': ".bb.\nb..b\nb..b\n.bb.\nb..b\nb..b\n.bb.", '9': ".bb.\nb..b\nb..b\n.bbb\n...b\n...b\n.bb.",
    '.': ".\n.\n.\n.\n.\n.\nb", '-': "...\n...\n...\nbbb\n...\n...\n...", '&': ".bb..\nb..b.\nb.b..\n.b...\nb.b.b\nb..b.\n.bb.b", '?': ".bb.\nb..b\n...b\n..b.\n.b..\n....\n.b..", '$': ".bbb\nb.b.\nb.b.\n.bb.\n.b.b\n.b.b\nbbb.",
    "'": "b\nb\n.\n.\n.\n.\n."}
LET = dict(T.LET)
LET.update(L_)
ORDER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-&?$'"
CW = 7                                                                                     # a letter's cell in the sheet: 7 wide, 9 tall
wide = lambda ch: len(LET[ch].strip('\n').split('\n')[0])


def sign_letters():
    """every letter in a cell of 7 x 9, cream with its own shadow"""
    c = Cv(CW * len(ORDER), 9)
    for i, ch in enumerate(ORDER):
        c.grid(i * CW + 1, 1, LET[ch].strip('\n'), {'b': OAK[0]})
        c.grid(i * CW, 0, LET[ch].strip('\n'), {'b': CRM[4]})
    return c


BW, H1, H2 = 160, 17, 27                                                                   # the board: its length in the sheet, its height with one line and with two


def _board(c, y, h, seed):
    k = rect(c.w, c.h, 0, y, BW - 1, y + h - 1)
    ys, xs = grid(c.w, c.h)
    c.on(k, OAK[3])
    n = nz(c.w, c.h, 20, seed)
    planks = (y,) if h == H1 else (y, y + 13)
    for q, p in enumerate(planks):
        e = (planks[q + 1] - 1) if q + 1 < len(planks) else y + h - 1
        kk = k & (ys >= p) & (ys <= e)
        c.on(kk & (ys == p + 1), OAK[5])
        c.on(kk & (ys == p + 2), OAK[4])
        c.on(kk & (ys >= e - 2), OAK[2])
        c.on(kk & (ys == e - 1), OAK[1])
        rng = np.random.default_rng(seed + q)
        x = 3
        while x < BW:                                                                         # its grain: long streaks, never under a letter's own height twice
            L = int(rng.integers(8, 20))
            yy = p + int(rng.choice([4, 6, 9, 10]))
            c.r(x, yy, x + L, yy, M(OAK[3], OAK[2], .55), kk)
            x += L + int(rng.integers(3, 12))
        if q + 1 < len(planks):
            c.on(k & (ys == e), OUT)


def sign_bits():
    """the sheet: x 0..159 the board (its first and last 8 px are its ends), x 164..175 an end cut to a point for the right, x 180..191 for the left; y 0 one line,
    y 20 two lines; y 50 the post, 10 x 56. The game cuts the board to the length the words need"""
    c = Cv(196, 110)
    ys, xs = grid(c.w, c.h)
    for y, h, sd in ((0, H1, 5), (20, H2, 9)):
        _board(c, y, h, sd)
        for x in (0, BW - 1):
            c.r(x, y, x, y + h - 1, OUT)
        c.r(1, y + 1, 1, y + h - 2, OAK[5])
        c.r(2, y + 1, 2, y + h - 2, OAK[4])
        c.r(BW - 2, y + 1, BW - 2, y + h - 2, OAK[1])
        for yy in (y, y + h - 1):
            c.r(0, yy, BW - 1, yy, OUT)
        for x in (4, BW - 6):                                                                   # a nail at each corner
            for yy in (y + 4, y + h - 6):
                c.r(x, yy, x + 1, yy + 1, IRN[1])
                c.px(x, yy, IRN[4])
        n = 12
        for i in range(n):                                                                     # the pointed ends: the same board, cut on the slant
            d = int(round(i * (h / 2 - 1) / (n - 1)))
            for (x0, sx) in ((164 + i, 40 + i), (191 - i, 60 - i)):
                for yy in range(y + d, y + h - d):
                    e = yy in (y + d, y + h - 1 - d) or i == n - 1
                    c.a[yy, x0] = c.a[yy, sx]
                    if e:
                        c.px(x0, yy, OUT)
                if d + 1 < h // 2 and i < n - 1:
                    c.px(x0, y + d + 1, OAK[5])
                    c.px(x0, y + h - 2 - d, OAK[1])
    c.box(0, 50, 9, 105, WTH[3])
    c.r(1, 51, 8, 51, WTH[5])
    c.r(1, 51, 2, 104, WTH[5])
    c.r(6, 52, 8, 104, WTH[1])
    c.r(4, 60, 4, 72, WTH[2])
    c.r(5, 84, 5, 96, WTH[2])
    for (x, h_) in ((-1, 2), (0, 5), (2, 3), (4, 4), (6, 3), (8, 5), (9, 2)):
        for q in range(h_):
            c.px(max(x, 0), 105 - q, ('#3f5a2c', '#557a38', '#7c9a48')[min(2, q * 3 // max(1, h_))])
    return c


def street(name):
    """a street's name on an iron post. Canvas 58 x 84, foot (29, 80)"""
    w, h, G, cx = 60, 84, 80, 29
    c = Cv(w, h)
    c.r(cx - 1, 6, cx + 1, G, IRN[3])
    c.r(cx - 1, 6, cx - 1, G, IRN[4])
    c.r(cx + 1, 6, cx + 1, G, IRN[1])
    c.r(cx - 1, 3, cx + 1, 5, IRN[4])
    for y in (G - 8, G - 2):
        c.r(cx - 3, y, cx + 3, G, IRN[2])
        c.r(cx - 3, y, cx - 2, G, IRN[4])
        c.r(cx + 3, y, cx + 3, G, IRN[1])
    W.ring_out(c)
    tw = sum(4 if ch == ' ' else wide(ch) + 1 for ch in name) - 1
    b = Cv(w, h)
    a, z = cx - tw // 2 - 5, cx - tw // 2 + tw + 4
    b.r(a, 9, z, 23, T.GRN[2])
    b.r(a, 9, z, 9, T.GRN[4])
    b.r(a, 9, a, 23, T.GRN[4])
    b.r(a, 22, z, 23, T.GRN[1])
    b.r(z, 10, z, 23, T.GRN[1])
    W.ring_out(b)
    x = cx - tw // 2
    for ch in name:
        if ch == ' ':
            x += 4
            continue
        b.grid(x + 1, 14, LET[ch].strip('\n'), {'b': T.GRN[0]})
        b.grid(x, 13, LET[ch].strip('\n'), {'b': CRM[4]})
        x += wide(ch) + 1
    c.over(b)
    weeds(c, G + 1, ((cx - 6, cx - 3), (cx + 4, cx + 7)), 111)
    return c


def bench():
    """a bench with a back, two iron ends. Canvas 72 x 48, foot (36, 43)"""
    w, h, G = 72, 48, 43
    c = Cv(w, h)
    for x in (12, 56):                                                                                    # the far legs
        c.r(x + 2, G - 12, x + 4, G - 5, IRN[1])
    for x in (9, 59):                                                                                      # the irons behind, that hold the back
        c.box(x, 1, x + 3, 22, IRN[2])
        c.r(x + 1, 2, x + 1, 21, IRN[4])
    for i, y in enumerate((4, 11)):                                                                        # the back's two boards
        c.box(4, y, 67, y + 5, OAK[3])
        c.r(5, y + 1, 66, y + 1, OAK[5])
        c.r(5, y + 4, 66, y + 4, OAK[1])
        c.r(18 + i * 20, y + 3, 30 + i * 18, y + 3, OAK[2])
        for x in (10, 60):
            c.px(x, y + 2, IRN[1])
            c.px(x + 1, y + 2, IRN[4])
    c.box(2, 20, 69, 25, OAK[4])                                                                             # the seat: its top, in the light, and its edge
    c.r(3, 21, 68, 21, OAK[5])
    c.r(3, 23, 68, 23, OAK[2])
    c.box(2, 25, 69, 30, OAK[3])
    c.r(3, 26, 68, 26, OAK[5])
    c.r(3, 29, 68, 29, OAK[1])
    for x0, x1 in ((22, 34), (44, 52)):
        c.r(x0, 28, x1, 28, OAK[2])
    for x in (6, 61):                                                                                      # arms, and legs under the seat, cast with a curl
        c.box(x, 13, x + 4, 16, IRN[3])
        c.r(x + 1, 14, x + 3, 14, IRN[4])
        c.box(x + 1, 16, x + 3, 21, IRN[2])
        c.r(x + 2, 17, x + 2, 20, IRN[4])
        c.box(x, 30, x + 4, G - 2, IRN[2])
        c.r(x + 1, 31, x + 1, G - 3, IRN[4])
        c.box(x - 2, G - 3, x + 6, G, IRN[2])
        c.r(x - 1, G - 2, x + 2, G - 2, IRN[4])
    return c


def birdbath():
    """a stone birdbath with rain in it and one gold leaf. Canvas 38 x 50, foot (19, 45)"""
    w, h, cx, G = 38, 50, 18.5, 45
    c = Cv(w, h)
    ys, xs = grid(w, h)
    u = (xs - cx)
    prof = np.interp(ys, [18, 21, 30, 36, 39], [7, 4.5, 3.6, 5, 8])
    k = (np.abs(u) <= prof) & (ys >= 18) & (ys <= 39)
    c.on(k, STN[3])
    c.on(k & (u < -prof * .2), STN[5])
    c.on(k & (u > prof * .35), STN[1])
    c.on(k & (ys < 21), STN[1])
    for y0, r in ((39, 9), (42, 12)):
        c.r(int(cx - r), y0, int(cx + r) + 1, G if y0 == 42 else 41, STN[3])
        c.r(int(cx - r), y0, int(cx + r) + 1, y0, STN[5])
        c.r(int(cx + r * .5), y0 + 1, int(cx + r) + 1, G if y0 == 42 else 41, STN[2])
        c.r(int(cx - r), G if y0 == 42 else 41, int(cx + r) + 1, G if y0 == 42 else 41, STN[1])
    bowl = ((xs - cx) / 16) ** 2 + ((ys - 9) / 11.5) ** 2 <= 1
    bowl &= ys >= 9
    c.on(bowl, STN[3])
    c.on(bowl & (u < -4), STN[4])
    c.on(bowl & (u > 5), STN[2])
    c.on(bowl & (ys > 17), STN[1])
    c.on(bowl & (nz(w, h, 6, 112) > .35) & (ys > 12) & (u < 6), '#77853e')
    k = ((xs - cx) / 17) ** 2 + ((ys - 9) / 6) ** 2 <= 1
    c.on(k, STN[5])
    c.on(k & (ys > 11), STN[4])
    k = ((xs - cx) / 13.8) ** 2 + ((ys - 9) / 4.2) ** 2 <= 1
    c.on(k, STN[0])
    k = ((xs - cx) / 13.2) ** 2 + ((ys - 9.6) / 3.6) ** 2 <= 1
    c.on(k, '#2f5a6c')
    c.on(k & (ys > 10), '#477d8c')
    c.r(10, 10, 15, 10, '#9fd0cf')
    c.r(13, 11, 21, 11, '#76adb2')
    W.ring_out(c)
    c.grid(20, 7, ".gg.\nhggo\n.oo.", {'g': '#e6a94a', 'h': '#f6d27c', 'o': '#a8662c'})
    weeds(c, G + 1, ((4, 9), (29, 34)), 113)
    return c


def _coffin(R, plate=True, ring=True):
    """one, stood on its foot and seen from the front. 26 x 50"""
    w, h = 26, 50
    c = Cv(w, h)
    p = poly(w, h, [(7, 1), (18, 1), (24, 13), (19, 48), (6, 48), (1, 13)])
    ys, xs = grid(w, h)
    c.on(p, R[2])
    q = poly(w, h, [(8, 3), (17, 3), (21, 13), (17, 45), (8, 45), (4, 13)])
    c.on(p & (xs < 9), R[4])
    c.on(p & (xs > 17), R[1])
    c.on(p & (ys < 3), R[5])
    c.on(q, R[3])
    for x in (10, 15):
        c.r(x, 4, x, 44, R[2], q)
    c.r(8, 4, 8, 44, R[4], q)
    if plate:
        c.r(12, 10, 13, 26, R[5])
        c.r(9, 14, 16, 15, R[5])
        c.r(12, 27, 13, 27, R[1])
        c.r(9, 16, 11, 16, R[1])
        c.r(14, 16, 16, 16, R[1])
    if ring:
        W.ring_out(c)
    return c


PIN = ['#3a2620', '#6c4a34', '#93694a', '#b88a60', '#d3aa7a', '#e8c89a']                 # new pine


def _lying(R, L=78):
    """one lying on its back, its long side to us: the lid from above, the shoulder a third of the way along, the side under it. L + 2 wide, 27 high"""
    w, h = L + 2, 27
    c = Cv(w, h)
    ys, xs = grid(w, h)
    lid = poly(w, h, [(3, 6), (24, 1), (L - 2, 5), (L - 2, 11), (24, 15), (3, 10)])
    side = poly(w, h, [(3, 10), (24, 15), (L - 2, 11), (L - 2, 19), (24, 25), (3, 19)])
    c.on(side, R[2])
    c.on(side & (xs < 24), R[3])
    c.on(side & (ys > np.interp(xs, [3, 24, L - 2], [16, 21, 16])), R[1])
    c.on(lid, R[4])
    c.on(lid & (ys < np.interp(xs, [3, 24, L - 2], [7.5, 2.5, 6.5])), R[5])
    c.on(np.abs(ys - np.interp(xs, [3, 24, L - 2], [8, 8, 8])) < .6, R[3]) if False else None
    c.r(9, 8, L - 8, 8, R[3], lid)
    e = np.abs(ys - np.interp(xs, [3, 24, L - 2], [10, 15, 11])) < .8
    c.on(e & (lid | side), OUT)
    for x in (32, 56):                                                                                   # rope handles
        y = int(np.interp(x, [24, L - 2], [17, 13])) + 1
        c.grid(x, y, "o......o\n.t....t.\n..tttt..", {'o': IRN[1], 't': '#d9c28e'})
    W.ring_out(c)
    return c


def coffins():
    """two of Silas's on trestles, airing: one in oak, done, a pine one with its lid not nailed yet. Canvas 100 x 66, foot (50, 61)"""
    w, h, G = 100, 66, 61
    c = Cv(w, h)

    def trestle(x, y0, y1):
        t = Cv(w, h)
        t.r(x - 4, y0, x + 13, y0 + 3, OAK[3])
        t.r(x - 4, y0, x + 13, y0, OAK[5])
        for (a, b) in ((x - 1, x - 5), (x + 9, x + 13)):
            n = y1 - y0 - 3
            for q in range(n):
                X = int(round(a + (b - a) * q / n))
                t.r(X, y0 + 4 + q, X + 2, y0 + 4 + q, OAK[2])
                t.px(X, y0 + 4 + q, OAK[4])
        t.r(x - 2, y0 + 4 + (y1 - y0) // 2, x + 11, y0 + 5 + (y1 - y0) // 2, OAK[1])
        W.ring_out(t)
        c.over(t)
    trestle(24, 26, 48)
    trestle(74, 26, 48)
    c.over(_lying(PIN), 14, 3)
    t = Cv(w, h)                                                                                         # its lid, a hand's breadth askew, and a hammer on it
    t.grid(46, 5, "ooooo.....\noiiiooooo.\noiiiwwwwwo\noiiiooooo.\nooooo.....", {'o': OUT, 'i': IRN[3], 'w': OAK[4]})
    c.over(t)
    trestle(14, 40, G)
    trestle(66, 40, G)
    c.over(_lying(OAK), 4, 17)
    for (x, y) in ((40, 60), (46, 62), (54, 60), (60, 62)):                                                 # shavings
        c.grid(x, y, ".a\naa", {'a': '#e8c89a'})
    weeds(c, G + 1, ((6, 12), (30, 36), (82, 90)), 114)
    return c


def coffin_lean():
    """the third, stood on its foot and leaned to the right against whatever is there. Canvas 36 x 60, foot (14, 54)"""
    w, h = 36, 60
    c = Cv(w, h)
    k = _coffin(OAK, ring=False)
    for y in range(k.h):                                                                                   # leaning: a pixel to the side in every seven
        c.a[y + 5, :] = 0
        d = int(round((k.h - 1 - y) / 7.0))
        row = k.a[y]
        x0 = 1 + d
        m = row[:, 3] > 0
        c.a[y + 5, x0:x0 + k.w][m] = row[m]
    W.ring_out(c)
    weeds(c, 56, ((3, 7), (17, 21)), 115)
    return c


def bin_():
    """a galvanised dustbin, its lid a little off. Canvas 32 x 44, foot (16, 40)"""
    w, h = 32, 44
    c = Cv(w, h)
    ys, xs = grid(w, h)
    u = (xs - 15.5) / 10.5
    b = 2.6 * np.sqrt(np.clip(1 - u * u, 0, 1))
    m = (np.abs(u) <= 1) & (ys >= 11) & (ys <= 37 + b)
    c.on(m, IRN[3])
    c.on(m & (u < -.3) & (u > -.8), IRN[4])
    c.on(m & (u < -.45) & (u > -.62), '#c3c8cc')
    c.on(m & (u > .35), IRN[2])
    c.on(m & (u > .78), IRN[1])
    for q in (-.1, .18, .5):
        c.on(m & (np.abs(u - q) < .05), IRN[1 if q > .3 else 2])
    for y0 in (17, 33):
        c.on(m & (np.abs(ys - (y0 + b)) < .6), '#c3c8cc')
        c.on(m & (np.abs(ys - (y0 + 1 + b)) < .6), IRN[1])
    for x in (3, 26):
        c.r(x, 20, x + 2, 25, IRN[2])
        c.r(x, 20, x + 2, 20, IRN[4])
    k = ((xs - 16.5) / 12.6) ** 2 + ((ys - 9 + (xs - 16) * .10) / 5.2) ** 2 <= 1
    c.on(k, IRN[3])
    c.on(k & (xs + ys * 1.5 < 25), IRN[4])
    c.on(k & (xs > 21), IRN[2])
    c.on(k & (ys > 11.4 - (xs - 16) * .1), IRN[1])
    W.ring_out(c)
    c.box(13, 1, 19, 5, IRN[2])
    c.r(14, 2, 18, 2, IRN[4])
    c.r(15, 4, 17, 4, IRN[1])
    return c


FEET = {'sign_church': (29, 80), 'sign_hill': (29, 80), 'bench': (36, 43), 'birdbath': (19, 45), 'coffins': (50, 61), 'coffin_lean': (14, 54), 'sign_main': (29, 80), 'bin': (16, 40)}
MAKE = {'sign_letters': sign_letters, 'sign_bits': sign_bits, 'sign_church': lambda: street('CHURCH ST'), 'sign_hill': lambda: street('HILL ST'), 'bench': bench, 'birdbath': birdbath, 'coffins': coffins, 'coffin_lean': coffin_lean, 'sign_main': lambda: street('MAIN ST'), 'bin': bin_}
