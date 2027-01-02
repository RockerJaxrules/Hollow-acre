#!/usr/bin/env python3
"""homes_f.py: the houses off Main Street. The mill (its wheel, and the race that runs dry), Cora's cottage, Maud's hut at the quarry, the boathouse.
The parts are town2_f.py's. Every house: name(lit_=False); lit_ = the night picture, its lamps turned low."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from town2_f import *
from civic_f import bricks, LIV, LIM, VRD
import house3 as H
WSH, OXB, SAG = S2.WSH, S2.OXB, S2.SAG
BLUE = ['#1f3140', '#335062', '#4d7285', '#6f94a2', '#9bb8bd', '#c9dbd6']               # her door


def mill(lit_=False, turn=0.0):
    """the mill: a stone foot, boards limewashed over it, a hoist under the point of the roof, the wheel at its side. Canvas 304 x 268, foot (118, 256).
    turn: how far the wheel has gone round, in sixteenths"""
    return tidy(lambda q: _mill(q, turn), lit_, 74)


def waterwheel(c, X, Yc, turn, R=OAK):
    """seen from its flat side: two rims, eight spokes, sixteen boards; its lower third wet, and green where it is always wet"""
    w, h = c.w, c.h
    ys, xs = grid(w, h)
    dx, dy = xs - X, ys - Yc
    r = np.hypot(dx, dy)
    th = np.arctan2(dy, dx) / (2 * np.pi) * 16 - turn
    t = Cv(w, h)
    lit = -(dx + dy) / np.maximum(r, 1)                                                                  # which way that part of the rim looks: 1.4 = up to the light
    off = np.abs(((th + .5) % 1) - .5) * 2 * np.pi / 16 * r                                              # px beside the nearest board
    k = (r > 34) & (r < 49) & (off < 2.4)
    t.on(k, R[2])
    t.on(k & (lit > .3), R[3])
    sp = np.abs((((th / 2) + .5) % 1) - .5) * 2 * np.pi / 8 * r
    k = (r < 40) & (sp < 2.3)
    t.on(k, R[2])
    t.on(k & (sp < 2.3) & (lit > 0), R[3])
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)
    for a, b in ((40.5, 45.6), (28.5, 32.2)):
        k = (r >= a) & (r < b)
        t.on(k, R[3])
        t.on(k & (lit > .55), R[4])
        t.on(k & (lit < -.55), R[2])
        t.on(k & (r >= b - 1.3) & (lit > .2), R[5])
        t.on(k & (r < a + 1.2) & (lit > -.3), R[1])
    k = (r >= 40.5) & (r < 45.6) & (off < 1.0)                                                          # pegs
    t.on(k & (r > 42) & (r < 44), OUT)
    wet = dy > 24
    for a, b in ((40.5, 45.6), (28.5, 32.2)):
        k = (r >= a) & (r < b) & wet
        t.on(k, MOS[1])
        t.on(k & (nz(w, h, 5, 341) > .2), MOS[2])
    k = r < 7
    t.on(k, IRN[2])
    t.on(k & (dx + dy < -2), IRN[4])
    t.on(r < 2.6, OUT)
    W.ring_out(t)
    c.over(t)


def _mill(lit_, turn):
    w, h, cx, Gd = 304, 268, 118, 255
    c = Cv(w, h)
    ys, xs = grid(w, h)
    CR = CRM + [CRM[4]]
    a, z, ay, half, fall, fl = 30, 206, 56, 104, 96, 178
    chimney(c, 58, 78, 62, 120, STN, 340, brick=False)
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wl = rect(w, h, a, ay, z, fl) & (ys > line)
    S.boards(c, wl, WSH, 342, step=6)
    H.turn(c, wl, z, 22, 972, course=6)
    shade(c, wl & (ys <= line + 14), .74)
    c.r(a - 1, 130, a - 1, fl, OUT)
    c.r(z + 1, 130, z + 1, fl, OUT)
    corner(c, a, 134, fl - 4, CR)
    corner(c, z - 5, 134, fl - 4, CR, True)
    lo = rect(w, h, a - 2, fl, z + 2, Gd)
    S3.rubble(c, lo, FLD, 343, course=10)
    H.turn(c, lo, z, 20, 980, course=10)
    c.r(a - 3, fl, a - 3, Gd, OUT)
    c.r(z + 3, fl, z + 3, Gd, OUT)
    c.box(a - 5, fl - 5, z + 5, fl, OAK[2])                                                              # the great beam
    c.r(a - 4, fl - 4, z + 4, fl - 4, OAK[4])
    c.r(a - 4, fl - 1, z + 4, fl - 1, OAK[1])
    shade(c, lo & (ys < fl + 7), .62)
    S.gable_roof(c, cx, ay, half, fall, 32, OXB, 344)
    S.rakes(c, cx, ay, half, fall, 5, CRM, OXB)
    # upstairs: a window each side, the loft's doors between, the hoist's hood over them
    for i, x0 in enumerate((46, 164)):
        win(c, x0, 134, x0 + 24, 160, CR, lit_ and i == 0, bars=(1, 1), curtain=[OUT, OXB[2], OXB[4], '#ecd2b8'] if i == 0 else None)
    c.box(cx - 19, 122, cx + 19, 166, CRM[3])
    for s_ in (-1, 1):
        x0, x1 = (cx - 16, cx - 1) if s_ < 0 else (cx + 1, cx + 16)
        c.r(x0, 125, x1, 165, OXB[3])
        c.r(x0, 125, x0, 165, OXB[4])
        c.r(x1, 125, x1, 165, OXB[1])
        for x in (x0 + 5, x0 + 10):
            c.r(x, 125, x, 165, OXB[2])
        for y in (130, 156):
            c.r(x0, y, x1, y + 2, IRN[2])
            c.r(x0, y, x1, y, IRN[4])
    c.r(cx, 125, cx, 165, OUT)
    t = Cv(w, h)                                                                                          # the hood
    k = rect(w, h, cx - 17, 92, cx + 17, 112) | poly(w, h, [(cx - 17, 92), (cx + 17, 92), (cx, 74)])
    S.boards(t, k, WSH, 345, step=5)
    t.on(k & (ys < 82 + np.abs(xs - cx) * .9), WSH[2])
    t.r(cx - 7, 96, cx + 7, 112, '#241c20')
    t.r(cx - 1, 90, cx + 1, 112, OAK[3])
    W.ring_out(t)
    c.over(t)
    for q in range(24):
        for s_ in (-1, 1):
            x, y = cx + s_ * q, 69 + int(q * .95)
            c.r(x, y - 2, x, y + 5, OUT)
            c.r(x, y - 1, x, y + 2, OXB[4 if s_ < 0 else 2])
            c.px(x, y - 1, OXB[5 if s_ < 0 else 3])
            c.r(x, y + 3, x, y + 4, CRM[4 if s_ < 0 else 2])
    shade(c, rect(w, h, cx - 18, 114, cx + 18, 121), .6)
    c.r(cx, 112, cx, 140, '#c9b27c')                                                                      # the rope, a sack on it
    c.px(cx, 126, '#8a7448')
    c.grid(cx - 8, 138, "......oo.o......\n.....oHaao......\n......obo.......\n....oohaaoo.....\n...ohHaaaaao....\n..ohHaaaaaabo...\n..oHaaaaaaabo...\n..oHaaaaaabbo...\n..oaaaaaaabbo...\n..oaaaaaabbbo...\n..oaaaaabbbbo...\n...oabbbbbbo....\n....oooooooo....",
           {'o': OUT, 'H': HAY[4] if len(HAY) > 4 else '#f0deb0', 'h': '#f3e6c4', 'a': '#dcc79a', 'b': '#b59a6c'})
    # MILL, burnt into a board over the door
    c.box(cx - 24, fl + 3, cx + 24, fl + 17, OAK[3])
    c.r(cx - 23, fl + 4, cx + 23, fl + 4, OAK[5])
    c.r(cx - 23, fl + 16, cx + 23, fl + 16, OAK[1])
    T.word(c, cx - T.width('MILL') // 2, fl + 7, 'MILL', CRM[4], OAK[0])
    # below: the door in two leaves (the upper one is where he answers), a window, the old stone against the wall
    door(c, cx, Gd - 5, 32, 50, OXB, CR, lit_, 'plank')
    c.r(cx - 16, Gd - 31, cx + 15, Gd - 30, OUT)
    c.r(cx - 16, Gd - 29, cx + 15, Gd - 29, OXB[4])
    win(c, 48, 204, 78, 228, CR, lit_, bars=(2, 1))
    q = lambda v: M(v, DIM[2], .35) if lit_ else M(v, GLS[1], .3)
    c.grid(64, 215, "....o....\n....w....\n.ooooooo.\n.w..w..w.\nppp.w.ppp\n....w....\n..wwwww..", {'o': q(IRN[3]), 'w': q(IRN[4]), 'p': q(T.GLD[2])}, rect(w, h, 48, 204, 78, 228))        # his scale
    lantern(c, cx + 25, fl + 21, lit_)
    footing(c, a - 2, z + 2, Gd - 4, Gd, STN, 346)
    step(c, cx - 23, cx + 23, Gd - 5, 1, STN, 6)
    # the race: a stone trough, dry, last year's leaves in it
    c.box(196, 190, 286, Gd, DRK)
    bd = rect(w, h, 197, 214, 285, Gd - 1)                                                    # its bed: dried mud, cracked, stones that the water rolled, a green line where it used to stand
    c.on(bd, '#54433a')
    c.on(bd & (ys < 217 + 2 * np.sin(xs / 5.)), '#3b2f2f')
    for q in range(60):
        r_ = np.random.default_rng(q + 77)
        x, y = int(r_.integers(198, 280)), int(r_.integers(220, Gd - 3))
        c.r(x, y, x + int(r_.integers(1, 5)), y, ('#6f5a4a', '#3f322e', FLD[2], '#b0713a', '#c98f3c')[q % 5], bd)
        if q % 5 == 2:
            c.r(x, y - 1, x + 3, y - 1, FLD[4], bd)
    c.r(197, 206, 285, 207, MOS[1], rect(w, h, 197, 191, 285, Gd) & (nz(w, h, 5, 78) > -.2))
    k = rect(w, h, 280, 176, 296, Gd)
    S3.rubble(c, k, FLD, 347, course=9)
    H.turn(c, k, 296, 8, 912, course=9)
    c.box(277, 171, 299, 177, FLD[4])
    c.r(278, 172, 298, 172, FLD[5])
    c.r(279, 178, 279, Gd, OUT)
    c.r(297, 178, 297, Gd, OUT)
    # the flume that feeds it, boards on two legs, green along the joints
    c.box(202, 137, 299, 150, OAK[3])
    c.r(203, 138, 298, 138, OAK[5])
    c.r(203, 143, 298, 143, OAK[1])
    c.r(203, 144, 298, 144, OAK[4])
    c.r(203, 149, 298, 149, OAK[1])
    for x in (222, 246, 270):
        c.r(x, 138, x + 2, 149, OAK[2])
        c.px(x + 1, 140, OUT)
        c.px(x + 1, 147, OUT)
    f = nz(w, h, 7, 348)
    c.on(rect(w, h, 203, 144, 298, 149) & (f > .75), MOS[2])
    c.r(284, 151, 290, 170, OAK[2])
    c.r(284, 151, 285, 170, OAK[4])
    c.r(283, 151, 283, 170, OUT)
    c.r(291, 151, 291, 170, OUT)
    waterwheel(c, 240, 201, turn)
    k = rect(w, h, 194, 243, 296, Gd)                                                                     # the near wall of the race
    S3.rubble(c, k, FLD, 349, course=7)
    c.box(191, 238, 299, 244, FLD[4])
    c.r(192, 239, 298, 239, FLD[5])
    c.r(192, 243, 298, 243, FLD[1])
    c.r(193, 245, 193, Gd, OUT)
    c.r(297, 245, 297, Gd, OUT)
    W.ring_out(c)
    t = Cv(w, h)                                                                                          # a worn-out stone against the wall, and two sacks waiting
    k = ell(w, h, 166, Gd - 19, 20, 20)
    t.on(k, STN[3])
    t.on(k & (xs - 166 + ys - Gd + 19 < -12), STN[4])
    t.on(k & (xs - 166 + ys - Gd + 19 > 14), STN[2])
    r, th = np.hypot(xs - 166, ys - Gd + 19), np.arctan2(ys - Gd + 19, xs - 166)
    t.on(k & (np.abs(((th / (2 * np.pi) * 12 + r * .025) % 1) - .5) * r < 2.6) & (r > 8) & (r < 18), STN[2])
    t.on(ell(w, h, 166, Gd - 19, 5, 5), OUT)
    t.on(ell(w, h, 166, Gd - 19, 4, 4), DRK)
    W.ring_out(t)
    c.over(t)
    sk = F.sacks() if hasattr(F, 'sacks') else None
    if sk is not None:
        c.over(sk, 30, Gd - 42)
    S.under(c, Gd + 1, 28, 92)
    S.under(c, Gd + 1, 146, 298)
    weeds(c, Gd + 3, ((82, 92), (182, 196), (214, 232), (262, 276), (288, 300)), 350)
    return c


# ---------------------------------------------------------------- Cora's
THA = ['#4c3524', '#76552f', '#a07a3c', '#bf9a50', '#d8b96c', '#ecd593']                 # thatch, two winters old
PLA = ['#7d6a60', '#ab9883', '#cdbb9d', '#e2d4b6', '#f0e6cc', '#f8f1dd']                 # plaster


def thatch(c, k, seed, tone, cx, spread=.35):
    """straw, combed downward: long strands in three near tones, a darker comb line where each layer ends"""
    h, w = k.shape
    ys, xs = grid(w, h)
    rng = np.random.default_rng(seed)
    top = np.where(k.any(0), k.argmax(0), h)
    t = np.clip(np.round(tone(xs, ys) + .55 * nz(w, h, 26, seed)), 1, 4).astype(int)
    for i in range(6):
        c.on(k & (t == i), THA[i])
    n = int(k.sum() / 13)
    yy, xx = np.nonzero(k)
    pick = rng.integers(0, len(yy), n)
    for q in pick:
        y, x = int(yy[q]), int(xx[q])
        L, d = int(rng.integers(4, 11)), int(rng.choice((-1, 1)))
        v = max(0, min(5, t[y, x] + d))
        for i in range(L):
            c.px(int(round(x + (x - cx) / 90. * spread * i)), y + i, THA[v], k)
    for j in range(1, 4):                                                                                  # where one layer ends and the next comes out from under it
        for x in range(w):
            if top[x] < h:
                y = top[x] + int(j * 21 + 2 * np.sin(x / 9. + j))
                if (x + j) % 7 < 5:
                    c.px(x, y, THA[max(0, t[min(h - 1, y), x] - 2)], k)


def cottage(lit_=False):
    """Cora's: plaster and old beams under a thatch, a stack of marked books in the window, somebody's kite in the chimney. Canvas 236 x 222, foot (112, 210)"""
    return tidy(_cottage, lit_, 74)


def _cottage(lit_):
    w, h, cx, Gd = 236, 222, 112, 209
    c = Cv(w, h)
    ys, xs = grid(w, h)
    CR = CRM + [CRM[4]]
    a, z, ev = 30, 200, 124
    chimney(c, 164, 184, 26, 80, STN, 361, brick=False)
    k = rect(w, h, a, ev - 6, z, Gd)
    c.on(k, PLA[4])
    f = nz(w, h, 22, 362)
    c.on(k & (f > .6), PLA[5])
    c.on(k & (f < -.8), PLA[3])
    H.turn(c, k, z, 26, 961, course=9, d=.36)
    c.on(k & (ys > Gd - 14) & (f < .5), PLA[2])
    for (x, y, q) in ((92, 176, 0), (64, 190, 1), (190, 160, 0)):                                               # plaster gone from a corner, laths under it
        c.grid(x, y, "..aaaa..\n.abbbba.\nabbcbbba\n.abbbcba\n..aabba.\n....aa..", {'a': PLA[2], 'b': PLA[1], 'c': OAK[2]}, k)
    c.r(a - 1, ev - 6, a - 1, Gd, OUT)
    c.r(z + 1, ev - 6, z + 1, Gd, OUT)

    def beam(x0, y0, x1, y1, wd=6):
        n = int(max(abs(x1 - x0), abs(y1 - y0)))
        flat = abs(x1 - x0) >= abs(y1 - y0)
        P_ = [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n))) for i in range(n + 1)]
        for (x, y) in P_:
            if flat:
                c.r(x, y - 1, x, y + wd, OUT)
            else:
                c.r(x - 1, y, x + wd, y, OUT)
        for (x, y) in P_:
            if flat:
                c.r(x, y, x, y + wd - 1, BRN[2])
                c.px(x, y, BRN[4])
                c.px(x, y + wd - 1, BRN[1])
            else:
                c.r(x, y, x + wd - 1, y, BRN[2])
                c.px(x, y, BRN[4])
                c.px(x + wd - 1, y, BRN[1])
    for x in (a, 88, 133, z - 5):
        beam(x, ev, x, Gd, 6)
    beam(a, ev + 10, z, ev + 10, 6)
    beam(a + 6, Gd - 20, a + 24, Gd, 5)
    beam(z - 28, Gd, z - 8, Gd - 24, 5)
    beam(a, Gd - 6, z, Gd - 6, 5)
    shade(c, k & (ys < ev + 10), .62)
    # the thatch: thick, its lower edge cut in one long curve that lifts over the door
    low = lambda x: ev + 6 - 9 * np.exp(-((x - cx) / 22.) ** 2)
    rf = (ys > 48 + 8 * np.abs((xs - 115) / 80.) ** 4) & (ys <= low(xs)) & (np.abs(xs - 115) < 74 + (ys - 46) * .34) & (ys < 140)
    thatch(c, rf, 363, lambda x, y: 3.9 - (x - 30) / 95 - (y > low(x) - 10) * .8, 115)
    c.on(rf & (ys > low(xs) - 3), THA[1])
    c.on(rf & (ys > low(xs) - 8) & (ys <= low(xs) - 3) & ((xs * 2 + ys) % 5 == 0), THA[1])
    # its ridge: a cap of new straw, pinned with hazel in crosses, scalloped
    kr = rf & (ys < 64 + 3 * np.abs(np.sin(xs * np.pi / 17)) + 8 * np.abs((xs - 115) / 80.) ** 4)
    c.on(kr, THA[4])
    c.on(kr & (xs > 150), THA[3])
    c.on(kr & ~np.roll(kr, -1, 0) & rf, THA[1])
    c.on(kr & (((xs + ys) % 14 == 0) | ((xs - ys) % 14 == 0)) & (ys > 51), THA[1])
    c.on(kr & ~np.roll(rf, 1, 0), THA[5])
    c.on(Y.edge(rf), OUT)
    # an eye in the thatch: Edwin's window
    ex, ey = 62, 104
    q = ell(w, h, ex, ey, 26, 21) & (ys <= ey)
    c.on(ell(w, h, ex, ey + 1, 27, 23) & (ys <= ey + 1), OUT)
    c.on(q, THA[4])
    c.on(q & (xs > ex + 4), THA[3])
    c.on(q & ((xs - ex) ** 2 / 26. ** 2 + (ys - ey) ** 2 / 21. ** 2 > .84) & (xs < ex + 6), THA[5])
    q = ell(w, h, ex, ey, 20, 15) & (ys <= ey)
    c.on(q, OUT)
    q = ell(w, h, ex, ey, 19, 14) & (ys <= ey)
    c.on(q, PLA[3])
    win(c, ex - 8, ey - 10, ex + 8, ey - 1, CR, lit_, bars=(1, 0), sill=False)
    c.r(ex - 21, ey + 1, ex + 21, ey + 1, OUT)
    # her windows: the books she takes home on one sill, a globe on the other
    win(c, 47, 152, 77, 180, CR, lit_, bars=(2, 1), curtain=[OUT, GRN[1], GRN[3], '#c9d6a4'])
    win(c, 148, 152, 184, 180, CR, lit_, bars=(2, 1))
    m = lambda v: M(v, DIM[2], .35) if lit_ else M(v, GLS[1], .25)
    g = rect(w, h, 148, 152, 184, 180)
    c.grid(150, 170, ".aaaaaaaa..\n.bwwwwwwb..\naaaaaaaaaa.\nccccccccccc\ncwwwwwwwwwc\nccccccccccc\n.ddddddddd.\n.dwwwwwwwd.\n.ddddddddd.\neeeeeeeeeee\neeeeeeeeeee", {'a': m('#b8452f'), 'b': m('#b8452f'), 'w': m('#efe6cc'), 'c': m('#3f6f8c'), 'd': m('#c99b3a'), 'e': m('#5a7a4c')}, g)
    c.grid(167, 158, "....ooo....\n..oobbboo..\n.obggbbbbo.\n.obgggbbbo.\nobbbggbbbbo\nobbbbgbbggo\n.obbbbbggo.\n.obbbbbgbo.\n..oobbboo..\n....ooo....\n.....w.....\n....www....", {'o': m('#c99b3a'), 'b': m('#4f88a4'), 'g': m('#7d9a5a'), 'w': m('#8a6a48')}, g)
    for x in (148 + 11, 148 + 24):
        c.r(x, 152, x, 180, CRM[3])
        c.r(x + 1, 152, x + 1, 180, CRM[1])
    # the door: round lights, a wreath of leaves on it
    door(c, cx, Gd - 5, 27, 56, BLUE, CR, lit_, 'plank')
    for q_ in range(16):
        an = q_ * np.pi / 8
        x, y = cx + 7 * np.sin(an), Gd - 42 - 7 * np.cos(an)
        c.grid(int(round(x)) - 1, int(round(y)) - 1, ".a.\naab\n.b.", {'a': ('#d8713c', '#c9973c', '#a8443a')[q_ % 3], 'b': ('#9a4030', '#8a6a2a', '#6a2828')[q_ % 3]})
    c.grid(cx - 2, Gd - 36, "a.a\n.a.\na.a", {'a': '#e8d9b0'})
    lantern(c, cx + 21, 150, lit_)
    footing(c, a, z, Gd - 3, Gd, STN, 364)
    step(c, cx - 19, cx + 19, Gd - 5, 1, STN, 6)
    W.ring_out(c)
    # two pairs of boots
    t = Cv(w, h)
    for (x, y, q_) in ((137, Gd - 13, 1), (146, Gd - 13, 1), (158, Gd - 9, 0), (164, Gd - 9, 0)):
        if q_:
            t.grid(x, y, ".aab....\n.aab....\n.aab....\n.aab....\n.aaab...\n.aaaaab.\ncccccccc", {'a': '#5f7a52', 'b': '#3f5a3c', 'c': '#2a2622'})
        else:
            t.grid(x, y, "aab..\naab..\naaab.\naaaab\nccccc", {'a': '#d8a83c', 'b': '#a8741e', 'c': '#2a2622'})
    W.ring_out(t)
    c.over(t)
    # the kite, and its tail
    t = Cv(w, h)
    k = poly(w, h, [(208, 70), (219, 82), (205, 99), (198, 80)])
    t.on(k, RED[3])
    t.on(k & (xs - 208 > (ys - 70) * -.1), RED[2])
    t.on(k & (ys > 81), M(RED[3], '#f0c04c', .75))
    t.on(k & (ys > 81) & (xs - 208 > (ys - 70) * -.1), M(RED[2], '#c98a2c', .75))
    for i in range(28):
        t.px(int(round(208 - .1 * i)), 71 + i, OAK[1])
    t.r(199, 81, 218, 81, OAK[1])
    W.ring_out(t)
    c.over(t)
    P_ = [(205 + 4 * np.sin(i / 6.) + i * .1, 100 + i) for i in range(34)]
    for i, (x, y) in enumerate(P_):
        c.px(int(round(x)), int(y), '#e8d9b0')
        if i in (9, 20, 31):
            c.grid(int(round(x)) - 3, int(y) - 1, "oo...oo\noaoooao\noaaaaao\noaoooao\noo...oo", {'o': OUT, 'a': ('#f0c04c', '#d8553c')[i % 2]})
    S.under(c, Gd + 1, a, 88)
    S.under(c, Gd + 1, 134, z)
    S.shrub(c, 44, Gd + 2, 13, 14, 365)
    S.shrub(c, 68, Gd + 2, 11, 10, 366)
    S.shrub(c, 190, Gd + 2, 12, 13, 367)
    weeds(c, Gd + 3, ((82, 90), (170, 178), (204, 212)), 368)
    return c


# ---------------------------------------------------------------- Maud's
def hut(lit_=False):
    """the quarry hut: her own stone, a roof of tin sheets with stones on it, a hand crane with a block still in its chain. Canvas 268 x 196, foot (104, 184)"""
    return tidy(_hut, lit_, 72)


def _hut(lit_):
    w, h, cx, Gd = 268, 196, 104, 183
    c = Cv(w, h)
    ys, xs = grid(w, h)
    ASH = S3.ASH
    SLT = ['#272a3e', '#3d4459', '#586274', '#76828c', '#98a3a0', '#c2c5b0']                              # the slates: her quarry's own, blue in the shade and buff in the sun
    QRY = ['#3a2f3a', '#584c52', '#7d7068', '#a19179', '#bfae8d', '#d8c8a4']                              # the walls, a bed lower down
    CUT = ['#4a3f43', '#75675f', '#9c8c78', '#bfae92', '#d9cbab', '#efe5c8']                              # what she squared with the chisel
    CR = [WTH[0], WTH[1], WTH[2], WTH[4], WTH[5]]
    a, z, ev = 26, 178, 106
    wl = rect(w, h, a, ev, z, Gd)
    S3.rubble(c, wl, QRY, 371, course=13, base=3)
    rng = np.random.default_rng(377)
    for i in range(9):                                                                                       # a buff stone here and there among the blue
        x, y = int(rng.integers(a + 4, z - 20)), ev + 14 + 13 * int(rng.integers(0, 4))
        c.on(wl & rect(w, h, x, y, x + int(rng.integers(8, 14)), y + 9) & (nz(w, h, 4, 60 + i) > -.55), M(QRY[4], CUT[3], .4))
        c.r(x + 1, y, x + 7, y, CUT[4], wl)
    H.turn(c, wl, z, 22, 378, course=13, d=.5)
    for i, y in enumerate(range(ev + 9, Gd - 10, 13)):                                                        # the corners: long and short
        for x0, x1, q in ((a, a + (17 if i % 2 else 11), 3), (z - (11 if i % 2 else 17), z, 2)):
            c.box(x0, y, x1, y + 13, CUT[q])
            c.r(x0 + 1, y + 1, x1 - 1, y + 1, CUT[q + 1])
            c.r(x0 + 1, y + 12, x1 - 1, y + 12, CUT[q - 1])
    c.r(a - 1, ev, a - 1, Gd, OUT)
    c.r(z + 1, ev, z + 1, Gd, OUT)
    # the roof comes toward you: small slates at the ridge, slabs a man can hardly lift at the gutter
    c0, c = c, Cv(w, h)                                                                                       # (the roof on a sheet of its own, laid over the walls)
    rf = poly(w, h, [(46, 40), (158, 40), (194, 113), (10, 113)])
    rows, y = [], 40
    for q in (6, 7, 8, 9, 10, 11, 12, 13):
        rows.append((y, q))
        y += q
    ok = rf.copy()
    ok[113:118] |= ok[112:113] & (nz(w, h, 7, 380)[113:118] > -9)
    H.slates(c, ok & (ys < 117), SLT, rows, 381, lambda x, y: 4.5 - (y - 40) / 55. - (x - 20) / 165.)
    e = c.m & rf | (c.m & (ys >= 113) & (ys < 119) & (xs >= 10) & (xs <= 194))
    c.on(Y.edge(e), OUT)
    x = 10                                                                                                    # their thick front edges, hanging over the wall
    while x < 194:
        q = min(194, x + int(rng.integers(15, 27)))
        d = int(rng.integers(0, 2))
        lv = 4 if x < 80 else 3 if x < 140 else 2
        c.r(x, 111, q, 118 + d, OUT)
        c.r(x + 1, 112, q - 1, 117 + d, SLT[lv - 1])
        c.r(x + 1, 112, q - 1, 113, SLT[lv + 1])
        c.r(x + 1, 116 + d, q - 1, 117 + d, SLT[lv - 2])
        x = q
    c.r(44, 38, 160, 42, OUT)                                                                              # the ridge: a row of half round stones
    x = 45
    while x < 159:
        q = min(159, x + int(rng.integers(12, 17)))
        c.r(x, 39, q - 2, 41, SLT[4])
        c.r(x, 39, q - 3, 39, SLT[5])
        c.r(x, 41, q - 2, 41, SLT[2])
        x = q
    # one corner is mended with a sheet of tin, and three stones off the heap hold it down
    q = poly(w, h, [(116, 63), (160, 61), (172, 92), (119, 95)])
    H.dim(c, np.roll(np.roll(q, 3, 0), 3, 1) & ~q & rf, .9)
    c.on(q, S2.RST[2])
    ph = ((xs - 116 - (ys - 62) * .18 * ((xs - 116) / 44.)) / 5.4) % 1
    c.on(q & (ph > .66), S2.RST[1])
    c.on(q & (ph < .22), M(S2.RST[3], "#f0b070", .5))
    c.on(q & (nz(w, h, 9, 382) > .42), M(S2.RST[2], S2.TIN[3], .55))
    c.on(q & (nz(w, h, 9, 382) > .42) & (ph < .22), S2.TIN[4])
    c.on(Y.edge(q), OUT)
    H.rock(c, 119, 66, 1, SLT)
    H.rock(c, 153, 71, 0, SLT)
    H.rock(c, 132, 86, 3, SLT)
    for i, (x, y) in enumerate(((22, 104), (40, 86), (60, 107), (30, 97), (88, 72), (178, 106), (70, 58))):
        H.tuft(c, x, y, 390 + i, MOS)
    # the chimney, built like the wall; you look down on its cap
    ck = rect(w, h, 58, 20, 82, 62)
    H.dim(c, poly(w, h, [(83, 44), (100, 56), (100, 74), (83, 63)]) & rf, .95)
    S3.rubble(c, ck, QRY, 383, course=9)
    H.turn(c, ck, 82, 12, 384, course=9, d=.8)
    c.r(57, 20, 57, 62, OUT)
    c.r(83, 20, 83, 62, OUT)
    c.r(57, 63, 83, 63, OUT)
    c.box(54, 11, 86, 22, CUT[2])
    c.r(55, 12, 85, 17, CUT[4])
    c.r(55, 12, 85, 12, CUT[5])
    c.r(55, 18, 85, 18, CUT[3])
    c.box(63, 13, 77, 16, '#17131c')
    H.under_eave(c, ck, 23, 5, 385)
    c.a = np.roll(c.a, -6, 0)
    c0.over(c)
    c = c0
    H.under_eave(c, wl, 113, 13, 379)
    # her window: deep in the wall, one shutter; on the sill a bird she cut for nobody
    c.box(46, 132, 82, 161, CUT[3])
    c.r(47, 133, 81, 133, CUT[5])
    c.r(47, 134, 47, 160, CUT[4])
    c.r(50, 136, 78, 139, '#2a2433')
    win(c, 53, 140, 75, 156, CR, lit_, bars=(1, 1), sill=False)
    c.box(43, 161, 85, 167, CUT[4])
    c.r(44, 162, 84, 163, CUT[5])
    c.r(44, 166, 84, 166, CUT[1])
    c.grid(64, 153, ".oo.....\noaao....\nobaaoooo\n.oaaaaao\n..obbbo.\n...ooo..", {'o': OUT, 'a': CUT[5], 'b': CUT[3]})
    c.box(31, 136, 45, 160, BLUE[2])
    for x in (35, 40):
        c.r(x, 137, x, 159, BLUE[1])
        c.r(x + 1, 137, x + 1, 159, BLUE[4])
    c.r(32, 137, 32, 159, BLUE[4])
    for y in (141, 153):
        c.r(32, y, 44, y + 2, BLUE[3])
        c.r(32, y + 2, 44, y + 2, BLUE[0])
    # the door, a slab of oak under a lintel as long as a man, her three marks in it
    for i, y in enumerate(range(Gd - 57, Gd - 14, 13)):
        for x0, x1, q in ((cx - 27 + (4 if i % 2 else 0), cx - 14, 3), (cx + 14, cx + 27 - (4 if i % 2 else 0), 2)):
            c.box(x0, y, x1, y + 13, CUT[q])
            c.r(x0 + 1, y + 1, x1 - 1, y + 1, CUT[q + 2])
            c.r(x0 + 1, y + 12, x1 - 1, y + 12, CUT[q - 1])
    c.box(cx - 32, Gd - 69, cx + 32, Gd - 56, CUT[3])
    c.r(cx - 31, Gd - 68, cx + 31, Gd - 67, CUT[4])
    c.r(cx - 31, Gd - 68, cx + 20, Gd - 68, CUT[5])
    c.r(cx - 31, Gd - 57, cx + 31, Gd - 57, CUT[1])
    H.under_eave(c, rect(w, h, cx - 32, Gd - 69, cx + 32, Gd - 56), Gd - 69, 4, 386, d=.6)
    for x, g in ((cx - 13, "..a..\n..a..\n..a..\n.aaa.\n..a.."), (cx - 3, ".aaa.\na...a\na...a\na...a\n.aaa."), (cx + 8, ".....\n.....\naaaaa\n.....\n.....")):
        c.grid(x, Gd - 64, g, {'a': CUT[0]})
    door(c, cx, Gd - 4, 24, 48, OAK, CR, False, 'cross')
    H.dim(c, rect(w, h, cx - 12, Gd - 52, cx + 11, Gd - 49), .9)
    lantern(c, cx + 36, 126, lit_)
    c.r(cx + 33, 125, cx + 39, 125, IRN[1])
    step(c, cx - 24, cx + 24, Gd - 5, 1, CUT, 6)
    W.ring_out(c)
    # her tools against the wall, each at its own slant and with its own shade on the stone
    def stick(t, x0, y0, x1, y1, R_, wd=2):
        n_ = int(max(abs(x1 - x0), abs(y1 - y0)))
        for i in range(n_ + 1):
            x, y = int(round(x0 + (x1 - x0) * i / n_)), int(round(y0 + (y1 - y0) * i / n_))
            t.r(x, y, x + wd - 1, y, R_[3])
            t.px(x, y, R_[-1])
            t.px(x + wd - 1, y, R_[1])
    t = Cv(w, h)
    stick(t, 150, Gd - 2, 157, 143, OAK, 3)
    t.grid(147, 137, "......iiiiiiiiii......\n...iiijjjjjjjjjjiii...\n.iijjjjkkkkkkkkjjjjii.\niijkkk..........kkkjii\nik..................ki", {'i': IRN[4], 'j': IRN[3], 'k': IRN[1]})
    stick(t, 166, Gd - 2, 163, 150, IRN)
    stick(t, 172, Gd - 2, 168, 156, IRN)
    W.ring_out(t)
    H.dim(c, np.roll(np.roll(t.m, 2, 0), 4, 1) & wl, .9)
    c.over(t)
    # the crane: two legs and a boom, a winch, the chain, and the block that has hung in it since spring
    t = Cv(w, h)
    stick(t, 200, Gd - 1, 214, 84, OAK, 5)
    stick(t, 231, Gd - 1, 216, 84, OAK, 5)
    t.r(205, 150, 227, 154, OAK[2])
    t.r(205, 150, 227, 150, OAK[4])
    for i in range(54):
        x, y = 202 + i, int(round(104 - 40 * i / 53.))
        t.r(x, y, x, y + 5, OAK[3])
        t.px(x, y, OAK[5])
        t.r(x, y + 4, x, y + 5, OAK[1])
    t.r(206, 126, 224, 137, OAK[2])
    for y in range(126, 137, 3):
        t.r(206, y, 224, y, WTH[4])
        t.r(206, y + 1, 224, y + 1, WTH[2])
    t.r(203, 124, 205, 139, IRN[3])
    t.r(225, 124, 227, 139, IRN[2])
    t.grid(228, 126, "iii..\n..i..\n..i..\n..iii\n....i", {'i': IRN[4]})
    W.ring_out(t)
    c.over(t)
    for i in range(60):
        c.px(int(round(216 + 37 * i / 59)), int(round(126 - 58 * i / 59)), IRN[1])
    for y in range(70, 126, 4):
        c.grid(252, y, ".o.\no.o\no.o\n.o.", {'o': IRN[1]})
        c.px(252, y + 1, IRN[4])
    t = Cv(w, h)                                                                                               # a block: its top in the sun, its long side, its rough end
    t.on(poly(w, h, [(238, 134), (243, 129), (265, 129), (261, 134)]), CUT[5])
    t.r(238, 135, 261, 156, CUT[3])
    t.on(poly(w, h, [(262, 134), (265, 130), (265, 151), (262, 156)]), CUT[1])
    t.r(238, 154, 261, 156, CUT[2])
    for x, q in ((240, 7), (245, 9), (250, 6), (255, 8)):                                                      # half a drill hole each
        t.r(x, 135, x + 1, 135 + q, CUT[1])
        t.px(x + 2, 136, CUT[4])
    t.r(251, 125, 255, 129, IRN[3])
    t.r(247, 129, 248, 156, IRN[1])
    t.r(259, 129, 260, 156, IRN[1])
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)                                                                                               # what she has cut and nobody has come for: no two alike
    for x0, y0, x1, y1 in ((234, Gd - 10, 262, Gd), (240, Gd - 19, 257, Gd - 11)):
        t.on(poly(w, h, [(x0, y0), (x0 + 4, y0 - 4), (x1 + 3, y0 - 4), (x1, y0)]), CUT[5])
        t.r(x0, y0, x1, y1, CUT[3])
        t.r(x0, y1 - 1, x1, y1, CUT[2])
        t.on(poly(w, h, [(x1 + 1, y0), (x1 + 4, y0 - 4), (x1 + 4, y1 - 4), (x1 + 1, y1)]), CUT[1])
        for i in range(5):
            t.px(x0 + 3 + i * 4 + i % 2, y0 + 3 + (i * 5) % 4, CUT[4])
    W.ring_out(t)
    H.dim(t, rect(w, h, 236, Gd - 10, 262, Gd - 7), .7)
    c.over(t)
    S.under(c, Gd + 1, a, 78)
    S.under(c, Gd + 1, 130, z)
    for i, (x, y) in enumerate(((190, 184), (196, 182), (212, 185), (222, 183), (184, 186), (228, 186), (146, 187), (138, 186))):  # chips
        c.r(x, y, x + 1 + i % 2, y, CUT[4])
        c.r(x, y + 1, x + 2, y + 1, CUT[1])
    weeds(c, Gd + 3, ((30, 42), (56, 70), (174, 184), (204, 212)), 375)
    return c


# ---------------------------------------------------------------- the boathouse
TAR = ['#1d1a20', '#302b30', '#463e3e', '#5c5150', '#766a62', '#968a7a']                 # boards, tarred every spring


def boathouse(lit_=False):
    """Nan's: tarred boards over a slip, a boat hung under the side roof, crossed oars, the ferry's bell. Canvas 280 x 236, foot (112, 224)"""
    return tidy(_boathouse, lit_, 74)


def _boathouse(lit_):
    w, h, cx, Gd = 280, 236, 112, 223
    c = Cv(w, h)
    ys, xs = grid(w, h)
    CR = CRM + [CRM[4]]
    a, z, ay, half, fall = 34, 190, 50, 94, 84
    chimney(c, 46, 62, 60, 104, STN, 381, brick=False)
    # the side roof, on two posts, and what hangs under it
    c.box(z, 150, 268, Gd - 4, DRK)
    c.r(z + 1, 151, 267, Gd - 5, '#241c20')
    for x in range(z + 8, 267, 9):
        c.r(x, 151, x, Gd - 5, '#3a2c2a')
    for x in (258,):
        c.box(x, 146, x + 7, Gd, OAK[3])
        c.r(x + 1, 147, x + 1, Gd - 1, OAK[5])
        c.r(x + 6, 147, x + 6, Gd - 1, OAK[1])
    k = poly(w, h, [(z - 6, 126), (258, 132), (276, 152), (z - 6, 152)])
    shingles(c, k, SHA, 382, lambda x, y: 3.0 - (x - 190) / 110, course=8)
    c.on(Y.edge(k), OUT)
    c.r(z - 4, 152, 276, 155, OUT)
    c.r(z - 4, 153, 275, 154, CRM[3])
    # the house
    line = ay + S.slope(np.abs(xs - cx), half, fall)
    wl = rect(w, h, a, ay, z, Gd) & (ys > line)
    upright(c, wl, TAR, 383, step=10)
    H.turn(c, wl, z, 20, 915, course=0)
    shade(c, wl & (ys <= line + 14), .72)
    c.r(a - 1, 134, a - 1, Gd, OUT)
    c.r(z + 1, 134, z + 1, Gd, OUT)
    corner(c, a, 136, Gd, CR)
    corner(c, z - 5, 136, Gd, CR, True)
    S.gable_roof(c, cx, ay, half, fall, 30, SHA, 384)
    S.rakes(c, cx, ay, half, fall, 5, CRM, SHA)
    # the loft: Finn's window, the bell on its bracket
    win(c, cx - 15, 92, cx + 14, 120, CR, lit_, bars=(1, 1), curtain=[OUT, SBL[2], SBL[4], '#c8dfe0'])
    c.r(cx + 27, 98, cx + 44, 100, IRN[1])
    c.r(cx + 28, 98, cx + 44, 98, IRN[3])
    c.grid(cx + 34, 101, "....oo....\n...oggo...\n..oghggo..\n..oghgdo..\n..oghgdo..\n.oghggddo.\n.oghggddo.\noggggggddo\noooooooooo\n....oo....\n....oo....", {'o': OUT, 'g': T.GLD[2], 'h': T.GLD[3], 'd': T.GLD[1]})
    c.r(cx + 38, 112, cx + 38, 128, '#c9b27c')
    # crossed oars and FERRY under them
    t = Cv(w, h)
    for s_ in (-1, 1):
        for i in range(74):
            x, y = cx + s_ * (-37 + i), 133 + int(i * .26)
            if i < 16:
                t.r(x, y - 3, x, y + 3, RED[2] if i < 6 else CRM[3])
                t.px(x, y - 3, RED[4] if i < 6 else CRM[4])
            else:
                t.r(x, y - 1, x, y + 1, OAK[3])
                t.px(x, y - 1, OAK[5])
    W.ring_out(t)
    c.over(t)
    # the door and the window of the front room, nets to dry, the ring
    door(c, cx, Gd - 5, 27, 54, VRD, CR, lit_, 'porthole')
    win(c, 48, 176, 78, 202, CR, lit_, bars=(2, 1), curtain=[OUT, RED[1], RED[3], '#ecd2b8'])
    t = Cv(w, h)
    k = ell(w, h, 158, 186, 15, 15) & ~ell(w, h, 158, 186, 7.4, 7.4)
    t.on(k, CRM[4])
    t.on(k & (xs - 158 + ys - 186 > 9), CRM[2])
    an = np.arctan2(ys - 186, xs - 158)
    t.on(k & (np.abs(((an / (np.pi / 2)) % 1) - .5) < .17), RED[3])
    t.on(k & (np.abs(((an / (np.pi / 2)) % 1) - .5) < .17) & (xs - 158 + ys - 186 > 6), RED[2])
    W.ring_out(t)
    c.over(t)
    lantern(c, cx + 23, 172, lit_)
    footing(c, a, z, Gd - 3, Gd, STN, 385)
    step(c, cx - 21, cx + 21, Gd - 5, 1, OAK, 6)
    W.ring_out(c)
    # the boat: on two slings, its side to us
    t = Cv(w, h)
    for x in (204, 244):
        t.r(x, 154, x + 1, 176, '#c9b27c')
    u = (xs - 226) / 34.
    k = (np.abs(u) < 1) & (ys > 170 + 4 * u ** 2 * -1.4) & (ys < 194 - 10 * np.abs(u) ** 3)
    t.on(k, SBL[3])
    t.on(k & (ys > 180) & (ys < 187), CRM[3])
    t.on(k & (ys >= 187), RED[2])
    t.on(k & (ys < 174 - 5 * u ** 2), OAK[4])
    for y in (178, 184, 190):
        t.on(k & (np.abs(ys - y + 2 * u ** 2) < .6), M(SBL[1], OUT, .3))
    t.on(k & (xs > 246), SBL[2])
    W.ring_out(t)
    c.over(t)
    t = Cv(w, h)                                                                                              # a barrel, a coil of rope
    t.over(F.barrel(), 196, Gd - 36)
    k = ell(w, h, 246, Gd - 6, 12, 5)
    t.on(k, '#c9b27c')
    t.on(k & ((np.hypot((xs - 246), (ys - Gd + 6) * 2.4) % 4) < 1.2), '#8a7448')
    t.on(ell(w, h, 246, Gd - 7, 4, 1.6), DRK)
    c.over(t)
    S.under(c, Gd + 1, a, 90)
    S.under(c, Gd + 1, 134, 266)
    weeds(c, Gd + 3, ((38, 52), (74, 88), (142, 156), (180, 190), (264, 270)), 386)
    return c


FEET = {'mill': (118, 256), 'cottage': (112, 210), 'hut': (104, 184), 'boathouse': (112, 224)}
MAKE = {'mill': mill, 'cottage': cottage, 'hut': hut, 'boathouse': boathouse}
