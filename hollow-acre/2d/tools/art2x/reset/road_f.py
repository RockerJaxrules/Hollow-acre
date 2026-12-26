#!/usr/bin/env python3
"""road_f.py: what stands along Route 9 before the town: the Pine Rest and its sign, the county's sign, the telephone box, the cars that never got any further.
Light from the top left, one warm outline, 1 px = 1 game px. name(lit_=False): lit_ = its night picture."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
import yard_f as Y
import yard3_f as W
import town_f as T
import street_f as S
import signs_f as G
import town2_f as H
from farm_f import Cv, M, OUT, OAK, CRM, IRN, STN, WTH, TNR, RST, DRK, grid, nz, rect, ell, poly, weeds
from town2_f import shade, win, door, footing, tidy

GLS, RED, GRN, MOS = T.GLS, T.RED, T.GRN, T.MOS
CR = CRM + [CRM[4]]
PIT = ['#3d3a48', '#5f5d68', '#8a8580', '#b3ab98', '#d3c9ae', '#ebe2c6']                 # its stucco, once white
COR = ['#4a2328', '#7c3b35', '#ab5a47', '#c97d5f', '#dda182', '#efc7a6']                 # the stripe all round it: coral
TEL = ['#1c3338', '#2f5257', '#4a7a7a', '#6e9e97', '#9cc2b4', '#cbe0cf']                 # its doors
NEO = ['#5a1a24', '#a02c34', '#ff5a48', '#ffb09a']                                       # neon


def text(c, x, y, s, ink, under=None, k=1, gap=1):
    """my letters, k times as large"""
    for ch in s:
        if ch == ' ':
            x += 4 * k
            continue
        rows = G.LET[ch].strip('\n').split('\n')
        for q, col in (((1, under),) if under else ()) + ((0, ink),):
            for j, r in enumerate(rows):
                for i, b in enumerate(r):
                    if b == 'b':
                        c.r(x + i * k + q, y + j * k + q, x + i * k + k - 1 + q, y + j * k + k - 1 + q, col)
        x += (len(rows[0]) + gap) * k
    return x - gap * k


def wide(s, k=1, gap=1):
    return sum(4 * k if ch == ' ' else (G.wide(ch) + gap) * k for ch in s) - gap * k


# ---------------------------------------------------------------- the Pine Rest
MW, MH, MX, MF = 420, 196, 210, 184


def motel(lit_=False):
    """six rooms and an office under one low roof, letters on a frame over it. By night the letters burn but for one, the office has a lamp on and nobody in it, and there is
    a light behind the curtain of 6. Canvas 420 x 196, foot (210, 184)"""
    return tidy(_motel, lit_, 80)


def _motel(lit_):
    w, h, cx, Gd = MW, MH, MX, MF - 1
    c = Cv(w, h)
    ys, xs = grid(w, h)
    a, z = 20, w - 21
    # the letters over the roof, on their iron
    t = Cv(w, h)
    for x in range(cx - 66, cx + 68, 33):
        t.r(x, 10, x + 1, 60, IRN[2])
        for q in range(16):
            t.px(x + q, 44 + q, IRN[1])
    t.r(cx - 70, 14, cx + 70, 15, IRN[2])
    t.r(cx - 70, 40, cx + 70, 41, IRN[2])
    W.ring_out(t)
    c.over(t)
    x = cx - wide('MOTEL', 4, 2) // 2
    for i, ch in enumerate('MOTEL'):
        out = i == 2
        t = Cv(w, h)
        text(t, x, 14, ch, (NEO[2] if not out else NEO[0]) if lit_ else (COR[3] if not out else COR[2]), None, 4)
        W.ring_out(t)
        rows = G.LET[ch].strip('\n').split('\n')
        for j, r in enumerate(rows):                                                                 # the tube down the middle of every stroke, or the light on a tin letter's top edge
            for k_, b in enumerate(r):
                if b == 'b':
                    X, Y_ = x + k_ * 4, 14 + j * 4
                    if lit_ and not out:
                        t.r(X + 1, Y_ + 1, X + 2, Y_ + 2, NEO[3])
                    elif j == 0 or rows[j - 1][k_] != 'b':
                        t.r(X, Y_, X + 3, Y_, COR[5] if not out else COR[3])
        c.over(t)
        x += (len(rows[0]) + 2) * 4
    # the roof: old ribbed tin, falling this way, the coral board along its edge
    rf = poly(w, h, [(a + 6, 56), (z - 6, 56), (z + 10, 84), (a - 10, 84)])
    c.on(rf, TEL[2])
    n = nz(w, h, 30, 301)
    c.on(rf & (n > .12), M(TEL[2], TEL[3], .6))
    c.on(rf & (n < -.3), M(TEL[2], TEL[1], .5))
    for q in range(-26, 27):
        U = (xs - cx) / (1 + (ys - 56) * .0032)
        c.on(rf & (np.abs(U - q * 7.6) < .6), TEL[1])
        c.on(rf & (np.abs(U - q * 7.6 - 1.2) < .6), TEL[4] if q < 8 else TEL[3])
    k = rf & (nz(w, h, 8, 302) + (ys - 74) * .06 > .55)
    c.on(k, RST[1])
    c.on(k & (nz(w, h, 4, 303) > .2), RST[2])
    c.on(rf & (ys < 58), TEL[5])
    c.on(Y.edge(rf), OUT)
    c.box(a - 11, 84, z + 11, 94, COR[3])
    c.r(a - 10, 85, z + 10, 86, COR[4])
    c.r(a - 10, 92, z + 10, 93, COR[1])
    c.r(a - 10, 89, z + 10, 89, CRM[3])
    for x in (74, 231, 330):                                                                       # where the paint has let go
        c.r(x, 86, x + 9, 91, COR[2])
        c.r(x + 2, 88, x + 7, 90, WTH[3])
    # the wall
    wl = rect(w, h, a, 95, z, Gd - 5)
    c.on(wl, PIT[4])
    n = nz(w, h, 24, 304)
    c.on(wl & (n > .30), PIT[5])
    c.on(wl & (n < -.26), M(PIT[4], PIT[3], .6))
    c.on(wl & (ys > Gd - 26) & (nz(w, h, 9, 305) + (ys - Gd + 20) * .07 > .3), PIT[3])                   # damp, coming up
    shade(c, wl & (ys < 110), .66)
    shade(c, wl & (ys >= 110) & (ys < 116), .82)
    c.r(a, Gd - 18, z, Gd - 17, COR[2], wl)
    c.r(a - 1, 95, a - 1, Gd, OUT)
    c.r(z + 1, 95, z + 1, Gd, OUT)
    bay = 53
    for i in range(6):
        x0 = a + 2 + i * bay + (58 if i > 2 else 0)
        dx = x0 + 13
        R = (TEL, TEL, COR, TEL, TEL, H.OXR)[i]
        door(c, dx + 1, Gd - 5, 20, 47, R, CR, False, 'plank' if i == 9 else 'panel')
        c.box(dx - 9, Gd - 51, dx + 10, Gd - 30, R[3], R[3])                                             # a plain slab: a number, a lock
        c.r(dx - 9, Gd - 51, dx + 10, Gd - 51, R[4])
        c.r(dx - 9, Gd - 51, dx - 9, Gd - 30, R[4])
        c.r(dx + 10, Gd - 50, dx + 10, Gd - 30, R[1])
        text(c, dx - 1, Gd - 45, '123456'[i], T.GLD[3], R[0])
        wx = x0 + 34
        lt = lit_ and i == 5
        if i == 1:                                                                                  # 2 is boarded over
            win(c, wx, Gd - 46, wx + 13, Gd - 27, CR, False, bars=(0, 0), sill=False)
            for (y, q) in ((Gd - 47, 0), (Gd - 39, 1), (Gd - 32, 0)):
                c.box(wx - 6 + q * 2, y, wx + 18 + q, y + 5, WTH[3])
                c.r(wx - 5 + q * 2, y + 1, wx + 17 + q, y + 1, WTH[5])
                for x in (wx - 3 + q * 2, wx + 15 + q):
                    c.px(x, y + 3, IRN[0])
        else:
            win(c, wx, Gd - 46, wx + 13, Gd - 27, CR, lt, bars=(0, 0), sill=False, curtain=[OUT, ('#7a5a3a', '#4e6a5a', '#7a5a3a', '#6a4a52', '#4e6a5a', '#8a3a34')[i], ('#b58f5a', '#7c9a80', '#b58f5a', '#96707a', '#7c9a80', '#b85a48')[i], ('#cfae78', '#9ab59a', '#cfae78', '#b08e94', '#9ab59a', '#cf7a62')[i]])
            if i == 5:                                                                              # 6: drawn right across, and a light behind
                k = rect(w, h, wx, Gd - 46, wx + 13, Gd - 27)
                c.on(k, '#e8a64c' if lit_ else '#b85a48')
                for x in range(wx + 1, wx + 14, 4):
                    c.r(x, Gd - 46, x, Gd - 27, '#c8783a' if lit_ else '#8a3a34')
                    c.r(x + 1, Gd - 46, x + 1, Gd - 27, '#fbd27a' if lit_ else '#cf7a62')
                c.r(wx, Gd - 46, wx + 13, Gd - 45, '#c8783a' if lit_ else '#8a3a34')
        c.r(dx + 13, Gd - 40, dx + 15, Gd - 37, IRN[2])                                                     # the porch lights: dead, but for the one
        c.r(dx + 13, Gd - 39, dx + 15, Gd - 38, '#fff0b4' if lt else PIT[2])
    # the office
    o0 = a + 2 + 3 * bay
    c.box(o0 + 1, 100, o0 + 55, Gd - 5, COR[2])
    c.r(o0 + 2, 101, o0 + 54, 101, COR[4])
    c.box(o0 + 5, 103, o0 + 51, 114, TEL[1])
    c.r(o0 + 6, 104, o0 + 50, 104, TEL[3])
    text(c, o0 + 28 - wide('OFFICE') // 2, 105, 'OFFICE', CRM[4] if not lit_ else '#fff0b4', TEL[0])
    door(c, cx - 11, Gd - 5, 20, 53, TEL, CR, lit_, 'half')
    win(c, cx + 7, Gd - 50, cx + 21, Gd - 22, CR, lit_, bars=(0, 1))
    if lit_:
        c.grid(cx + 10, Gd - 34, "..bb.\n.bbbb\nbbbbb\n..o..\n..o..\n.ooo.", {'b': '#fff0b4', 'o': OUT})
    else:
        c.grid(cx + 10, Gd - 34, "..bb.\n.bbbb\nbbbbb\n..o..\n..o..\n.ooo.", {'b': TEL[3], 'o': OUT})
    # the walk, its posts, a chair, the ice box
    c.box(a - 6, Gd - 5, z + 6, Gd, STN[3])
    c.r(a - 5, Gd - 4, z + 5, Gd - 4, STN[5])
    c.r(a - 5, Gd - 1, z + 5, Gd - 1, STN[1])
    for x in range(a + 20, z, 41):
        c.r(x, Gd - 4, x, Gd - 1, STN[1])
    for x in (a - 2, a + bay * 2 - 2, o0 - 3, o0 + 57, o0 + 58 + bay * 2 - 4, z + 1):
        c.r(x - 1, 95, x + 3, Gd - 2, OUT)
        c.r(x, 95, x + 2, Gd - 2, COR[3])
        c.r(x, 95, x, Gd - 2, COR[5])
        c.r(x + 2, 95, x + 2, Gd - 2, COR[1])
        c.box(x - 2, Gd - 5, x + 4, Gd - 1, IRN[2])
    t = Cv(w, h)
    x = o0 - 28
    t.box(x, Gd - 32, x + 21, Gd - 1, PIT[4])                                                             # ICE
    t.r(x + 1, Gd - 31, x + 20, Gd - 30, PIT[5])
    t.r(x + 17, Gd - 30, x + 20, Gd - 2, PIT[2])
    t.r(x + 1, Gd - 14, x + 20, Gd - 14, PIT[1])
    text(t, x + 5, Gd - 26, 'ICE', '#3f7f9a')
    t.r(x + 15, Gd - 11, x + 16, Gd - 7, IRN[3])
    for (X, Y_) in ((x + 3, Gd - 6), (x + 9, Gd - 4), (x + 5, Gd - 9)):
        t.r(X, Y_, X + 2, Y_ + 1, RST[2])
    c.over(t)
    t = Cv(w, h)
    x = z - 30                                                                                        # a garden chair, by 6, turned to the road
    t.grid(x, Gd - 24, "..ccccccc..\n.cdcdcdcdc.\n.cdcdcdcdc.\n.cdcdcdcdc.\n.cdcdcdcdc.\n.cdcdcdcdc.\n.cccccccccii\ni.........ii\niieeeeeeeeii\n.eeeeeeeeee.\n.ddddddddd..\n.i.......i..\n.i.......i..\n.i.......i..\n.i.......i..\n.i.......i..\niii.....iii.", {'c': COR[4], 'd': COR[2], 'e': COR[3], 'i': IRN[3]})
    W.ring_out(t)
    c.over(t, 0, 2)
    W.ring_out(c)
    weeds(c, Gd + 2, ((a - 4, a + 14), (112, 122), (o0 + 62, o0 + 74), (z - 24, z - 14), (z, z + 8)), 306)
    return c


def motelsign(lit_=False):
    """the sign by the road: a pine, two words, NO VACANCY under them. Canvas 104 x 172, foot (52, 166)"""
    return tidy(_motelsign, lit_, 40)


def _motelsign(lit_):
    w, h, cx, Gd = 104, 172, 52, 166
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (cx - 24, cx + 19):
        c.box(x, 60, x + 5, Gd, IRN[2])
        c.r(x + 1, 61, x + 2, Gd - 1, IRN[4])
        c.r(x + 4, 61, x + 4, Gd - 1, IRN[1])
        c.box(x - 3, Gd - 5, x + 8, Gd, STN[3])
        c.r(x - 2, Gd - 4, x + 7, Gd - 4, STN[5])
    for q in range(38):                                                                              # a stay between them
        c.r(cx - 19 + q, 150 - q, cx - 19 + q, 151 - q, IRN[3])
    t = Cv(w, h)
    t.r(8, 16, 95, 66, GRN[2])
    k = rect(w, h, 8, 16, 95, 66)
    t.on(k & (nz(w, h, 16, 311) > .2), M(GRN[2], GRN[3], .35))
    t.on(k & (nz(w, h, 9, 312) < -.42), GRN[1])
    for (x0, y0, x1, y1, q) in ((8, 16, 95, 18, 4), (8, 16, 10, 66, 4), (8, 64, 95, 66, 1), (93, 18, 95, 66, 1)):
        t.r(x0, y0, x1, y1, GRN[q])
    W.ring_out(t)
    c.over(t)
    P = ('#3fae6a', '#2f8a58', '#8fe6a8') if lit_ else (GRN[3], M(GRN[2], GRN[1], .5), GRN[4])
    t = Cv(w, h)
    for i, (y, hw) in enumerate(((8, 9), (20, 13), (32, 17))):                                                # the pine, taller than its board
        for q in range(16):
            r = int(hw * (q + 2) / 17)
            t.r(24 - r, y + q, 24 + r, y + q, P[0])
            t.r(24 + r // 3, y + q, 24 + r, y + q, P[1])
            t.px(24 - r, y + q, P[2])
        t.r(24 - hw, y + 15, 24 + hw, y + 15, P[1])
    t.r(22, 48, 26, 57, OAK[2])
    t.r(22, 48, 23, 57, OAK[4])
    W.ring_out(t)
    c.over(t)
    ink, un = ('#fff0b4', '#a8662c') if lit_ else (CRM[4], GRN[0])
    text(c, 47, 23, 'PINE', ink, un, 2)
    text(c, 47, 42, 'REST', ink, un, 2)
    for x in range(14, 93, 6):                                                                        # bulbs along its foot, some of them gone
        on = lit_ and x % 5 not in (0, 3)
        c.r(x, 60, x + 1, 61, '#fff0b4' if on else CRM[1])
    c.box(cx - 36, 72, cx + 36, 87, '#241a22')
    c.r(cx - 35, 73, cx + 35, 73, '#4a3a42')
    text(c, cx - wide('NO VACANCY') // 2, 76, 'NO VACANCY', NEO[2] if lit_ else NEO[1], NEO[0])
    W.ring_out(c)
    weeds(c, Gd + 1, ((20, 27), (37, 41), (64, 69), (80, 85)), 313)
    return c


def countysign():
    """the county line. Somebody has been at the lower board. Canvas 116 x 100, foot (58, 95)"""
    w, h, cx, Gd = 116, 100, 58, 95
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for x in (cx - 38, cx + 32):
        c.box(x, 6, x + 7, Gd, WTH[3])
        c.r(x + 1, 7, x + 2, Gd - 1, WTH[5])
        c.r(x + 6, 7, x + 6, Gd - 1, WTH[1])
    b = Cv(w, h)
    k = rect(w, h, 6, 10, 109, 46)
    b.on(k, GRN[2])
    b.on(k & (nz(w, h, 14, 321) > .25), M(GRN[2], GRN[3], .4))
    b.on(k & (nz(w, h, 7, 322) < -.4), GRN[1])
    for (x0, y0, x1, y1, q) in ((6, 10, 109, 11, 4), (6, 10, 7, 46, 4), (6, 45, 109, 46, 1), (108, 12, 109, 46, 1)):
        b.r(x0, y0, x1, y1, GRN[q])
    for (x0, y0, x1, y1) in ((9, 13, 106, 13), (9, 43, 106, 43), (9, 13, 9, 43), (106, 13, 106, 43)):
        b.r(x0, y0, x1, y1, CRM[2])
    W.ring_out(b)
    text(b, cx - wide('LEAVING') // 2, 18, 'LEAVING', CRM[4], GRN[0])
    text(b, cx - wide('MARROW COUNTY') // 2, 30, 'MARROW COUNTY', CRM[4], GRN[0])
    c.over(b)
    b = Cv(w, h)
    b.r(18, 53, 97, 68, WTH[4])
    b.r(18, 53, 97, 53, WTH[5])
    b.r(18, 67, 97, 68, WTH[2])
    for (x0, x1, y) in ((22, 40, 57), (60, 78, 64), (80, 92, 58)):
        b.r(x0, y, x1, y, WTH[3])
    W.ring_out(b)
    x = cx - wide('COME BACK SOON') // 2
    text(b, x, 57, 'COME BACK SOON', '#4a3432')
    r = '#a02c34'                                                                                     # the o crossed out, an a over it, the paint still running when it dried
    b.grid(x + 5, 55, "......\nr....r\n.r..r.\n..rr..\n..rr..\n.r..r.\nr....r", {'r': r})
    b.grid(x + 6, 47, ".rr.\nr..r\nrrrr\nr..r\nr..r", {'r': r})
    c.over(b)
    for (X, y0, y1) in ((x + 5, 61, 72), (x + 10, 61, 69)):
        c.r(X, y0, X, y1, r)
        c.r(X, y1, X, y1 + 1, '#7a2029')
    for (x, y) in ((cx - 35, 15), (cx + 35, 15), (cx - 35, 40), (cx + 35, 40), (cx - 35, 60), (cx + 35, 60)):
        c.r(x, y, x + 1, y + 1, IRN[1])
        c.px(x, y, IRN[4])
    weeds(c, Gd + 1, ((cx - 42, cx - 36), (cx - 30, cx - 26), (cx + 28, cx + 34), (cx + 38, cx + 43)), 323)
    return c


def booth(lit_=False):
    """the telephone box, its receiver off the hook. Canvas 44 x 94, foot (22, 89)"""
    return tidy(_booth, lit_, 44)


def _booth(lit_):
    w, h, cx, Gd = 44, 94, 21, 89
    B = H.SBL
    c = Cv(w, h)
    c.box(cx - 16, 12, cx + 17, Gd - 3, B[2])
    c.r(cx - 15, 13, cx - 14, Gd - 4, B[4])
    c.r(cx + 15, 13, cx + 16, Gd - 4, B[1])
    c.box(cx - 19, 4, cx + 20, 16, B[3])                                                                   # its head, the word lit from behind
    c.r(cx - 18, 5, cx + 19, 5, B[5])
    c.r(cx - 18, 15, cx + 19, 15, B[1])
    c.r(cx - 16, 7, cx + 17, 14, '#fff0b4' if lit_ else CRM[3])
    text(c, cx + 1 - wide('PHONE') // 2, 7, 'PHONE', '#3a4a6a')
    g = rect(w, h, cx - 12, 20, cx + 13, Gd - 8)
    c.r(cx - 13, 19, cx + 14, Gd - 7, OUT)
    c.on(g, ('#7a6a4a' if lit_ else GLS[1]))
    ys, xs = grid(w, h)
    c.on(g & (ys < 26), ('#b89a5c' if lit_ else GLS[0]))
    if not lit_:
        for q in range(30):
            c.r(cx + 9 - q // 2, 22 + q, cx + 12 - q // 2, 22 + q, GLS[2], g)
    c.box(cx - 5, 34, cx + 5, 52, IRN[1])                                                                  # the telephone, its cord, the receiver hanging
    c.r(cx - 4, 35, cx + 4, 35, IRN[3])
    c.r(cx - 3, 37, cx + 3, 38, CRM[2])
    for (x, y) in ((cx - 2, 41), (cx, 41), (cx + 2, 41), (cx - 2, 43), (cx, 43), (cx + 2, 43), (cx - 2, 45), (cx, 45), (cx + 2, 45)):
        c.px(x, y, IRN[4])
    for q in range(16):
        c.px(cx + 7 + (1 if q % 4 < 2 else 0), 46 + q, IRN[3])
    c.grid(cx + 5, 61, "ooooo\noiiio\n.ooo.\n..io.\n..io.\n..io.\n.ooo.\noiiio\nooooo", {'o': OUT, 'i': IRN[2]})
    c.box(cx - 12, 56, cx + 2, 59, B[3])                                                                   # a shelf with the book's torn half on it
    c.grid(cx - 9, 53, "yyyyyy.\nywywywy\nyyyyyyy", {'y': '#d8b75a', 'w': '#a88a40'})
    for y in (31, 60):
        c.r(cx - 12, y, cx + 13, y + 1, B[3])
        c.r(cx - 12, y + 1, cx + 13, y + 1, B[1])
    c.r(cx, 20, cx + 1, Gd - 8, B[3])
    c.r(cx + 1, 20, cx + 1, Gd - 8, B[1])
    for (x, y) in ((cx + 4, 66), (cx + 8, 70), (cx + 5, 74), (cx + 10, 64)):                                     # one light broken
        c.px(x, y, '#dfe9ea')
        c.px(x + 1, y + 1, '#dfe9ea')
        c.px(x - 1, y + 1, '#a8b8c0')
    c.box(cx - 19, Gd - 4, cx + 20, Gd, STN[3])
    c.r(cx - 18, Gd - 3, cx + 19, Gd - 3, STN[5])
    W.ring_out(c)
    weeds(c, Gd + 1, ((3, 7), (36, 40)), 331)
    return c


# ---------------------------------------------------------------- the cars
KIND = {                                                                                        # each: its roof and glass from the front (left) to the back, over the axle line; where the wheels are; its paint
    'sedan': dict(top=[(4, -13), (8, -16), (33, -20), (46, -35), (52, -38), (78, -38), (84, -35), (96, -20), (117, -18), (121, -13)], glass=((48, 63), (67, 86)), wheels=(25, 98), R=['#1f2f2c', '#3a5048', '#5c766a', '#82998a', '#a9bba6', '#cdd8c0'], fin=False),
    'wagon': dict(top=[(4, -13), (7, -17), (32, -20), (45, -36), (51, -39), (108, -39), (115, -35), (119, -20), (121, -13)], glass=((47, 62), (66, 84), (88, 112)), wheels=(25, 97), R=['#402a22', '#6e4a34', '#9c7350', '#c29a6c', '#dcbd90', '#efdcb8'], wood=True),
    'coupe': dict(top=[(4, -12), (8, -16), (40, -19), (56, -33), (62, -35), (80, -34), (102, -21), (112, -24), (121, -24), (121, -13)], glass=((55, 72), (76, 92)), wheels=(24, 98), R=['#2c1820', '#54262c', '#803a38', '#a55648', '#c47c62', '#deaa88'], fin=True)}


def car(kind):
    """a car that gave out where it stands: nose left, its tyres down, rust along its foot, grass up through it. Canvas 134 x 66, foot (67, 60)"""
    K = KIND[kind]
    w, h, Gd = 134, 66, 60
    R = K['R']
    c = Cv(w, h)
    ys, xs = grid(w, h)
    ax = Gd - 11                                                                                     # the axle line
    ox = 5
    P = [(ox + x, ax + y) for x, y in K['top']]
    body = poly(w, h, P + [(ox + 122, ax - 6), (ox + 120, ax + 3), (ox + 5, ax + 3), (ox + 3, ax - 6)])
    b = Cv(w, h)
    b.on(body, R[3])
    b.on(body & (ys < ax - 17), R[4])
    b.on(body & (ys > ax - 9), R[2])
    b.on(body & (ys > ax - 1), R[1])
    e = body & ~np.roll(body, 2, 0)
    b.on(e, R[5])
    b.on(body & (np.abs(ys - (ax - 11)) < .6), R[5])                                                          # the crease along its side
    b.on(body & (np.abs(ys - (ax - 10)) < .6), R[1])
    if K.get('wood'):
        k = body & (ys > ax - 9) & (ys < ax - 1) & (xs > ox + 40) & (xs < ox + 116)
        b.on(k, OAK[2])
        b.on(k & (ys % 3 == 0), OAK[3])
        for q in range(ox + 40, ox + 118, 19):
            b.r(q, ax - 9, q + 1, ax - 2, OAK[4], body)
        b.r(ox + 40, ax - 9, ox + 116, ax - 9, OAK[5], body)
    # its glass: one light starred, one gone
    roof = np.interp(xs[0], [p[0] for p in P], [p[1] for p in P])
    for i, (g0, g1) in enumerate(K['glass']):
        g = (xs >= ox + g0) & (xs <= ox + g1) & (ys > roof[None, :] + 4) & (ys < ax - 20)
        go = Y.edge(np.pad(g, 1))[1:-1, 1:-1] | g
        b.on(go, OUT)
        g = g & ~Y.edge(g)
        dark = i == 1
        b.on(g, '#17131a' if dark else GLS[1])
        if not dark:
            b.on(g & (np.abs(xs + ys - (ox + g0 + 9 + ax - 27)) < 2.4), GLS[3])
            b.on(g & (np.abs(xs + ys - (ox + g0 + 16 + ax - 27)) < 1), GLS[2])
        else:                                                                                       # a seat's back, seen through where there's no glass
            b.on(g & (xs > ox + g1 - 9) & (ys > ax - 28), '#4a3a34')
            for q in range(ox + g0 + 1, ox + g1, 4):
                b.px(q, ax - 21, '#cfe0e0', go)
        if i == 0:
            x, y = ox + g0 + 8, ax - 26
            for (dx, dy) in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 1), (3, 2), (-2, 1), (-3, 1), (2, -2), (3, -3), (-2, -2), (1, 3), (0, 4)):
                b.px(x + dx, y + dy, '#dfe9ea', g)
    for g0, g1 in K['glass'][1:]:                                                                         # the seams of its doors, a handle
        for x in (ox + g0 - 3, ox + g1 + 2 if (g0, g1) == K['glass'][1] else ox + g0 - 3):
            b.r(x, ax - 19, x, ax + 1, R[1], body)
        b.r(ox + g0 + 2, ax - 15, ox + g0 + 6, ax - 14, '#c3c8cc')
    if K.get('fin'):
        b.r(ox + 100, ax - 20, ox + 120, ax - 20, R[5], body)
        b.r(ox + 104, ax - 15, ox + 119, ax - 14, '#c3c8cc', body)
    # rust, from the foot up and round the wheels
    rn = nz(w, h, 9, 341 + len(kind))
    k = body & (rn + (ys - ax + 6) * .085 > .36) & (b.a[..., 3] > 0) & (ys > ax - 14)
    b.on(k, RST[1])
    b.on(k & (nz(w, h, 4, 342) > .1), RST[2])
    b.on(k & (nz(w, h, 4, 343) > .48), RST[0])
    W.ring_out(b)
    # lamps, bumpers
    b.grid(ox + 3, ax - 13, ".ooo\nohhco\nohcco\nocccо\n.ooo".replace('о', 'o'), {'o': OUT, 'h': '#f6eed4', 'c': '#a9b4b8'})
    b.box(ox + 118, ax - 13, ox + 122, ax - 7, RED[2])
    b.px(ox + 119, ax - 12, RED[4])
    for (x0, x1) in ((ox - 2, ox + 10), (ox + 111, ox + 125)):
        b.box(x0, ax - 5, x1, ax - 1, IRN[3])
        b.r(x0 + 1, ax - 4, x1 - 1, ax - 4, '#c3c8cc')
        b.r(x0 + 1, ax - 2, x1 - 1, ax - 2, IRN[2])
    for wx in K['wheels']:                                                                               # the arches, and the wheels sunk on flat tyres
        x = ox + wx
        k = ((xs - x) / 13.5) ** 2 + ((ys - ax - 1) / 13) ** 2 <= 1
        b.on(k & body, '#17131a')
        k2 = ((xs - x) / 14.8) ** 2 + ((ys - ax - 1) / 14.3) ** 2 <= 1
        b.on(k2 & ~k & body & (ys < ax), R[4])
    c.over(b)
    for wx in K['wheels']:
        x = ox + wx
        t = Cv(w, h)
        k = (((xs - x) / 10.4) ** 2 + ((ys - ax) / 10.4) ** 2 <= 1) & (ys <= Gd - 1) | (np.abs(xs - x) <= 11) & (ys > Gd - 5) & (ys < Gd)
        t.on(k, '#2c2a33')
        t.on(k & (xs + ys < x + ax - 7), '#4a4854')
        k = ((xs - x) / 6) ** 2 + ((ys - ax) / 6) ** 2 <= 1
        t.on(k, IRN[3])
        t.on(k & (xs + ys < x + ax - 3), '#c3c8cc')
        t.on(k & (xs + ys > x + ax + 4), IRN[2])
        k = ((xs - x) / 2.2) ** 2 + ((ys - ax) / 2.2) ** 2 <= 1
        t.on(k, IRN[1])
        t.r(x - 4, ax + 2, x - 2, ax + 4, RST[1])
        W.ring_out(t)
        c.over(t)
    weeds(c, Gd + 1, ((2, 14), (22, 40), (46, 60), (66, 90), (94, 112), (116, 130)), 344)
    weeds(c, Gd, ((40, 58), (74, 92)), 345)
    return c


FEET = {'motel': (MX, MF), 'motelsign': (52, 166), 'countysign': (58, 95), 'booth': (22, 89), 'car_sedan': (67, 60), 'car_wagon': (67, 60), 'car_coupe': (67, 60)}
MAKE = {'motel': motel, 'motelsign': motelsign, 'countysign': lambda lit_=False: countysign(), 'booth': booth,
        'car_sedan': lambda lit_=False: car('sedan'), 'car_wagon': lambda lit_=False: car('wagon'), 'car_coupe': lambda lit_=False: car('coupe')}
