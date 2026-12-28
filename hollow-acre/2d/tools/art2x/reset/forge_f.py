"""forge_f.py: the forge from inside. Gideon's: one fire, one anvil, everything he owns on nails, and a calendar with only Tuesdays in it.

15 paces by 9. roomkit_f.py gives the beam and the side walls; every piece of furniture and everything on the wall is drawn here by itself: its own silhouette, its own iron,
stone, oak or hide, its own wear. Light from the upper left; the fire lights what stands about it.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
import farm_f as FA
import street3_f as ST3
from garage_f import bar, disc, hang                                                                 # a bar with a lit edge and a round with an outline: lines, not furniture

Cv, M, OUT, grid, rect, ell, poly, edge = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge
BRS = K.BRS
FLR = ['#2c2524', '#463d39', '#5f554e', '#766a5f', '#94877a']                                   # the flags
FLOORC = '#5f554e'
STN = ['#282731', '#3f3e4a', '#575762', '#72737b', '#909195', '#b2b2ad']                       # the valley's grey stone, as outside
SOOT = '#17141a'
IRN = ['#17161d', '#2a2a34', '#42444f', '#626671', '#8c9299', '#c2c8c6']                         # worked iron
OAK = ['#291812', '#46291d', '#66402b', '#875a3b', '#a97c50', '#cba271']                         # old oak, smoked
HID = ['#3a1f18', '#5e3424', '#844c32', '#a86c46', '#c99466', '#e4be90']                         # hide
FIR = ['#6a1c14', '#b03418', '#e8602a', '#ff9a3c', '#ffd470', '#fff4c4']                         # the fire
WP, DP, DOOR, WIN = 15, 9, 7.5, (5.35, 9.75)


def stones(c, S, tone=0):
    """fieldstones one by one: (x0, y0, x1, y1, which grey, corners knocked off: 1 upper left, 2 upper right, 4 lower right, 8 lower left)"""
    for (x0, y0, x1, y1, q, k) in S:
        q = max(1, min(4, q + tone))
        c.r(x0, y0, x1, y1, STN[q])
        c.r(x0, y0, x1, y0, STN[min(5, q + 1)]); c.r(x0, y0, x0, y1, M(STN[q], STN[min(5, q + 1)], .6))
        c.r(x0, y1, x1, y1, STN[q - 1]); c.r(x1, y0 + 1, x1, y1, M(STN[q - 1], STN[q], .4))
        for (b, x, y) in ((1, x0, y0), (2, x1, y0), (4, x1, y1), (8, x0, y1)):
            if k & b:
                c.px(x, y, STN[0])
        if x1 - x0 > 9:
            c.r(x0 + 3, y0 + 3, x0 + 5, y0 + 3, STN[q - 1]); c.px(x1 - 3, y0 + 2, STN[min(5, q + 1)])


def hearth(fire=1, pull=0, iron=False):
    """the hearth. Fieldstone to the waist, a trough of coal, a hood of riveted plate gone blue and brown at its lip. The big bellows on the left, a pole over the top to work them by,
    and its chain and grip on the right, worn to the shape of one hand. fire 0 cold, 1 by day, 2 blown up. pull: how far the grip has been
    drawn down, px (smith_t.PULL): the pole tips on its pivot behind the hood and lifts the upper board. iron: Gideon's bar left in the coals, his tongs on it. Canvas 134 x 138, foot (72, 131)"""
    lift = pull // 2
    w, h, F = 134, 138, 131
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # the pole that works the bellows, on its pivot behind the hood: it goes in under the one side and comes out over the other
    bar(c, (12, 62 - lift), (124, 24 + pull), 3, OAK[3], OAK[5], OAK[1])
    # the bellows' frame
    for x in (6, 34):
        c.box(x, 56, x + 5, F - 4, OAK[2]); c.r(x + 1, 57, x + 1, F - 5, OAK[4]); c.r(x + 4, 57, x + 4, F - 5, OAK[1])
    c.r(3, F - 7, 42, F - 3, OUT); c.r(4, F - 6, 41, F - 5, OAK[3]); c.r(4, F - 4, 41, F - 4, OAK[1])
    c.r(3, 100, 42, 104, OUT); c.r(4, 101, 41, 103, OAK[2]); c.r(4, 101, 41, 101, OAK[4])
    # the bellows, from the side: two boards shut like a jaw round a hide pleated four times, and the iron nose of it in the hearth's own cheek
    BEL = ['#331416', '#5a2422', '#84382e', '#b4604a']                                                       # oxblood hide: nothing like the boards
    ty, by = (lambda x: 66 - lift + (x - 2) * (9 + lift) / 38.), (lambda x: 99 - (x - 2) * 14 / 38.)
    for x in range(3, 43):
        a, e = ty(x), by(x)
        for y in range(int(a), int(e) + 1):
            v = (y - a) / max(1., e - a) * 3
            n, u = int(v), v % 1
            if x < 6 + int(5 * abs(u - .5) * 2) and 0 < v < 3:                                                      # (its open end goes in and out: the folds)
                continue
            c.px(x, y, OUT if u < .12 or x < 7 + int(5 * abs(u - .5) * 2) else BEL[3] if u < .3 else BEL[2] if u < .56 else BEL[1] if u < .8 else BEL[0])
    for (g, w0, q) in ((ty, 4, 1), (by, 4, 0)):
        bar(c, (3, int(round(g(3))) - 2 * q), (43, int(round(g(43))) - 2 * q), w0, OAK[3], OAK[5], OAK[1])
        for x in range(6, 42, 6):
            c.px(x, int(round(g(x))) - 2 * q + 1, BRS[3])
    c.on(poly(w, h, [(42, 73), (47, 76), (56, 76), (56, 83), (47, 83), (42, 87)]), OUT)
    # a strap from the pole to the upper board
    c.r(20, 58 - lift, 23, 68 - lift, OUT); c.r(21, 59 - lift, 22, 67 - lift, IRN[4]); c.r(21, 59 - lift, 21, 67 - lift, IRN[5])
    # the masonry: a waist-high block, an arch under it for ash and kindling
    c.r(44, 86, 113, F, OUT)
    c.r(45, 87, 112, F - 1, STN[0])
    stones(c, ((46, 97, 56, 105, 3, 1), (58, 97, 71, 104, 4, 0), (73, 97, 83, 105, 3, 2), (85, 97, 98, 104, 3, 0), (100, 97, 111, 105, 2, 2),
               (46, 107, 53, 117, 4, 8), (55, 107, 63, 113, 2, 1), (102, 107, 111, 115, 2, 2), (92, 106, 100, 114, 3, 1),
               (46, 119, 57, 129, 3, 1), (59, 116, 63, 129, 3, 0), (94, 116, 99, 129, 2, 0), (101, 117, 111, 129, 2, 4), (55, 115, 57, 117, 3, 0)))
    for (a, y0, e, y1, q) in ((64, 108, 68, 114, 3), (67, 105, 74, 110, 4), (75, 104, 81, 109, 4), (82, 105, 88, 110, 3), (88, 108, 92, 114, 3)):       # the arch stones
        c.r(a, y0, e, y1, OUT); c.r(a + 1, y0 + 1, e - 1, y1 - 1, STN[q]); c.r(a + 1, y0 + 1, e - 1, y0 + 1, STN[q + 1])
    c.on(ell(w, h, 78.5, F - 4, 14.4, 16.4) & rect(w, h, 64, 108, 93, F - 1), OUT); c.on(ell(w, h, 78.5, F - 3, 13.4, 14.4) & rect(w, h, 65, 110, 92, F - 1), SOOT)
    for (x0, y0, x1, y1, q) in ((67, 122, 86, 124, 3), (70, 125, 90, 127, 2), (66, 127, 84, 129, 4)):                                             # split kindling in it
        c.r(x0, y0, x1, y1, OUT); c.r(x0 + 1, y0, x1 - 1, y1 - 1, OAK[q]); c.r(x1 - 2, y0, x1 - 1, y1 - 1, OAK[5])
    # the trough's stone lip: long slabs, burnt pale before the fire, worn hollow where irons are drawn across it
    c.r(41, 86, 116, 97, OUT)
    for (a, e, q) in ((42, 63, 4), (65, 92, 5), (94, 115, 4)):
        c.r(a, 87, e, 95, STN[q - 1]); c.r(a, 87, e, 88, STN[q]); c.r(a, 94, e, 95, STN[q - 2]); c.r(a, 87, a, 94, STN[q])
    c.r(68, 87, 88, 88, '#a08a80' if fire else STN[3]); c.r(72, 87, 84, 87, SOOT); c.r(70, 90, 82, 90, STN[3]); c.r(98, 91, 104, 91, STN[2]); c.r(48, 92, 53, 92, STN[2])
    # the back of it, black; the two cheeks that carry the hood
    c.r(47, 56, 110, 86, OUT); c.r(48, 56, 109, 86, SOOT)
    if fire:                                                                                                  # what the fire does to the back wall
        c.on(ell(w, h, 79, 78, 25, 19) & rect(w, h, 48, 57, 109, 86), '#2e1a1c'); c.on(ell(w, h, 79, 80, 18, 15) & rect(w, h, 48, 57, 109, 86), '#4a211c')
    else:
        c.r(60, 60, 98, 70, '#221c20'); c.r(66, 58, 92, 64, '#2b2226')
    stones(c, ((48, 58, 56, 65, 3, 1), (48, 67, 55, 75, 4, 8), (48, 77, 57, 85, 3, 1), (102, 58, 109, 66, 2, 2), (101, 68, 109, 74, 2, 0), (103, 76, 109, 85, 1, 4)))
    if fire:                                                                                                  # and to the cheeks: the side that looks at it is lit, and warm
        for k, q in ((rect(w, h, 54, 60, 57, 85), .5), (rect(w, h, 101, 60, 104, 85), .5), (rect(w, h, 51, 60, 53, 85), .25), (rect(w, h, 105, 60, 106, 85), .25)):
            for col in np.unique(c.a[k][:, :3], axis=0):
                if int(col.sum()) > 200:
                    c.on(k & (c.a[..., :3] == col).all(-1), M('#%02x%02x%02x' % tuple(col), '#e07a40', q))
    # the bellows' nose: an iron pipe let into the cheek, a plate round it
    c.r(43, 77, 52, 82, OUT); c.r(43, 78, 51, 81, IRN[3]); c.r(43, 78, 51, 78, IRN[5]); c.r(43, 81, 51, 81, IRN[1]); c.box(51, 74, 55, 85, IRN[2]); c.r(52, 75, 52, 84, IRN[4]); c.px(53, 76, IRN[5]); c.px(53, 83, IRN[5])
    # the coal, and what the fire's doing in it
    co = poly(w, h, [(58, 86), (62, 80), (70, 76), (78, 74), (87, 76), (96, 80), (100, 86)])
    c.on(co, OUT); c.on(co & ~edge(co), '#24212a')
    for (x, y) in ((63, 83), (67, 80), (72, 78), (90, 79), (94, 82), (97, 84), (61, 85), (86, 77)):
        c.r(x, y, x + 1, y, '#4e4c5a')
    if fire:
        f = poly(w, h, [(66, 86), (69, 80), (78, 76), (88, 80), (92, 86)])
        c.on(f, FIR[1]); c.on(poly(w, h, [(69, 86), (72, 81), (78, 78), (85, 81), (88, 86)]), FIR[2]); c.on(poly(w, h, [(73, 86), (75, 82), (79, 80), (82, 83), (84, 86)]), FIR[4])
        for (x, y) in ((67, 84), (71, 82), (76, 79), (85, 82), (89, 85), (80, 84), (74, 85)):                    # lumps not caught yet
            c.r(x, y, x + 1, y, '#3a1c1c')
        for (x, y) in ((78, 83), (81, 85), (76, 84)):
            c.r(x, y, x + 1, y, FIR[5])
        c.r(68, 88, 88, 88, '#c07848'); c.r(73, 88, 83, 88, '#e8a060')
        T = [(71, 79, 6), (76, 77, 10), (81, 78, 7), (86, 81, 4)] if fire == 1 else [(69, 81, 9), (73, 78, 15), (78, 77, 20), (83, 78, 14), (88, 81, 8)]
        for (x, y, n) in T:                                                                                     # tongues, each leaning its own way
            d = 1 if x < 78 else -1
            for t in range(n):
                hw = max(0, int(round((1 - t / n) * (2.4 if n > 6 else 1.4))))
                X = x + (d if t > n * .55 else 0)
                c.r(X - hw, y - t, X + hw, y - t, FIR[2] if t > n * .7 else FIR[3])
                if hw > 0 and t < n * .6:
                    c.r(X - hw + 1, y - t, X + hw - 1, y - t, FIR[4] if t > n * .3 else FIR[5])
        c.px(74, 63, FIR[3]); c.px(84, 60, FIR[2])
    else:
        c.r(70, 80, 86, 82, '#6e6a70'); c.r(73, 78, 82, 79, '#8a868a'); c.r(66, 84, 90, 85, '#56525c')                # ash
    # a poker left in it
    for k in range(14):
        c.r(92 + k, 77 + k, 95 + k, 77 + k, OUT); c.px(93 + k, 77 + k, FIR[2] if fire and k < 3 else IRN[5]); c.px(94 + k, 77 + k, FIR[1] if fire and k < 3 else IRN[3])
    disc(c, 108, 92, 2, 2, IRN[4]); c.px(108, 92, OUT); c.px(107, 91, IRN[5])
    # the hood: three plates, riveted; smoke-black at the lip, blue and straw where the heat stops
    H = poly(w, h, [(60, 0), (98, 0), (98, 16), (115, 50), (43, 50), (60, 16)])
    c.on(H, OUT); i = H & ~edge(H)
    c.on(i, IRN[2]); c.on(i & (xs * 34 + (ys - 16) * 17 < 60 * 34 + 9 * 34), IRN[3]); c.on(i & (xs > 98 - 6 + np.clip(ys - 16, 0, 40) * .5), IRN[1])
    c.on(i & (xs < 63) & (ys < 17), IRN[4]); c.on(i & (ys < 17) & (xs > 62) & (xs < 67), IRN[3])
    sl = i & (ys > 16) & (np.abs(xs - (62.5 - (ys - 16) * .5)) < 1.2); c.on(sl, IRN[5])
    for (x0, x1, k) in ((71, 66, 0), (87, 92, 1)):                                                                # seams with their rivets
        for y in range(1, 50):
            x = int(round(x0 + (x1 - x0) * max(0, y - 16) / 34.)); c.px(x, y, IRN[0]); c.px(x + 1, y, IRN[4])
            if y % 6 == 3:
                c.r(x - 2, y, x - 2, y, IRN[5]); c.px(x - 2, y + 1, IRN[0])
    c.r(61, 15, 97, 17, IRN[0]); c.r(61, 14, 97, 14, IRN[4])
    c.on(i & (ys > 38), M(IRN[2], '#5a4a4c', .6)); c.on(i & (ys > 41), '#4a3438'); c.on(i & (ys > 38) & (xs * 34 + (ys - 16) * 17 < 60 * 34 + 9 * 34), '#7a5c50'); c.on(i & (ys == 38), '#51607a'); c.on(i & (ys == 39), '#5e5470')
    c.r(40, 49, 118, 57, OUT); c.r(41, 50, 117, 55, IRN[2]); c.r(41, 50, 117, 50, IRN[5]); c.r(41, 51, 117, 51, IRN[3]); c.r(41, 55, 117, 55, '#7a3a26' if fire else IRN[1])
    for x in range(45, 116, 10):
        c.px(x, 52, IRN[5]); c.px(x, 53, IRN[0])
    # S for nothing: a horseshoe over the lip, a row of hooks with tongs too hot to put away
    for (x, n) in ((52, 9), (106, 12)):
        c.r(x, 56, x + 1, 56 + n, OUT); c.px(x, 57, IRN[4])
    # its chain, and the grip worn to one hand
    if iron:                                                                                                  # the bar he heats, its cold end over the lip, the tongs shut on it
        for (y, q) in ((79, 5), (80, 5), (81, 5), (82, 4), (83, 4), (84, 3), (85, 3), (86, 2), (87, 1)):
            c.r(77, y, 80, y, OUT); c.r(78, y, 79, y, FIR[q])
        c.r(76, 88, 81, 93, OUT); c.r(77, 88, 77, 92, IRN[4]); c.r(80, 88, 80, 92, IRN[4]); c.r(78, 88, 79, 90, IRN[2])
        for (x, d) in ((77, -1), (80, 1)):
            for k in range(9):
                X = x + d * (k // 5)
                c.r(X - 1, 93 + k, X + 1, 93 + k, OUT)
            for k in range(8):
                c.px(x + d * (k // 5), 93 + k, IRN[5] if d < 0 else IRN[4])
    for y in range(28 + pull, 104 + pull, 4):
        c.r(119, y, 122, y + 4, OUT); c.r(120, y + 1, 121, y + 3, IRN[4] if (y // 4) % 2 else IRN[3]); c.px(120, y + 1, IRN[5])
    p = pull
    c.box(114, 104 + p, 127, 109 + p, OAK[4]); c.r(115, 105 + p, 126, 105 + p, OAK[5]); c.r(118, 106 + p, 123, 107 + p, HID[4]); c.r(115, 108 + p, 126, 108 + p, OAK[2])
    return c


def tub():
    """the quench: half a brandy cask in three hoops, the top one slipped, its water black with a skin of scale, tongs laid across the rim. Clear of it, on its own feet, a crate with
    rope ears and the hooks he's made hung over its edge, red with rust: nobody ever fetched them. Canvas 98 x 52, foot (38, 47)"""
    c = Cv(98, 52)
    F = 47
    ys, xs = grid(98, 52)
    # the cask: staves, each its own brown, bellied
    b = poly(98, 52, [(4, 14), (59, 14), (58, 30), (55, F - 3), (8, F - 3), (5, 30)]) | ell(98, 52, 31.5, F - 4, 23.6, 4.4)
    b &= rect(98, 52, 0, 12, 60, F)
    c.on(b, OUT); i = b & ~edge(b)
    st = (4, 9, 15, 22, 28, 35, 42, 48, 54, 60)
    tone = (4, 4, 3, 4, 3, 3, 2, 2, 1)
    for n, (a, e) in enumerate(zip(st, st[1:])):
        k = i & (xs >= a) & (xs < e); c.on(k, OAK[tone[n]]); c.on(i & (xs == a), OAK[max(0, tone[n] - 2)]); c.on(i & (xs == a + 1), OAK[min(5, tone[n] + 1)])
    for (x, y, n) in ((12, 26, 6), (25, 34, 5), (33, 24, 7), (38, 36, 4), (19, 38, 4), (45, 27, 6)):
        c.on(i & rect(98, 52, x, y, x, y + n), OAK[1])
    c.on(i & (ys > F - 6), M(OAK[1], '#3a3a34', .4)); c.r(12, F - 5, 18, F - 5, '#5c6a44'); c.r(40, F - 4, 47, F - 4, '#4c5a3c')      # where it sweats, green
    for (y, t, rust) in ((18, 1, 0), (29, 0, 1), (39, 0, 0)):                                                   # hoops
        for x in range(4, 60):
            d = int(round(3.4 * max(0, 1 - ((x - 31.5) / 28.) ** 2) ** .5)) + (1 if t and x > 34 else 0)
            for v, q in ((0, 4), (1, 3), (2, 2), (3, None)):
                if b[min(51, y + d + v - 1), x]:
                    q2 = OUT if q is None else IRN[min(5, q + (1 if x < 16 else 0 if x < 40 else -1))]
                    c.px(x, y + d + v - 1, q2)
        if rust:
            c.r(36, y + 4, 43, y + 4, '#7c4428'); c.r(38, y + 3, 40, y + 3, '#a4623a')
    # its rim and the water
    R = lambda rx, ry, y=13: ell(98, 52, 31.5, y, rx, ry)
    c.on(R(28.3, 8.3), OUT); c.on(R(27.3, 7.3), OAK[4]); c.on(R(27.3, 7.3) & (ys > 14) & (xs > 30), OAK[3]); c.on(R(27.3, 7.3) & (ys < 11) & (xs < 26), OAK[5])
    for x in (9, 15, 22, 29, 36, 43, 50):
        c.on(R(27.3, 7.3) & ~R(24.3, 5.5, 13.4) & (xs == x), OAK[1])
    c.on(R(24.3, 5.5, 13.4), OUT); w = R(23.3, 4.4, 14.4) & R(24.3, 5.5, 13.4)
    c.on(w, '#1a2430'); c.on(w & (ys > 15), '#26384a'); c.r(12, 14, 19, 14, '#4c6a7c'); c.r(14, 13, 17, 13, '#86a4ae'); c.r(35, 17, 43, 17, '#4c6a7c')
    # one pair of tongs, shut, across the rim: the reins together, the rivet, the mouth out over the edge
    bar(c, (7, 20), (43, 8), 2, IRN[4], IRN[5]); disc(c, 45, 7, 2, 2, IRN[3]); c.px(44, 6, IRN[5])
    c.r(46, 3, 55, 6, OUT); c.r(47, 4, 54, 5, IRN[4]); c.r(47, 4, 54, 4, IRN[5]); c.r(46, 8, 55, 10, OUT); c.r(47, 9, 54, 9, IRN[4]); c.r(48, 7, 53, 7, SOOT)
    # the crate: three boards and two battens, a hand's breadth from the tub
    X = 65
    c.r(X - 1, 21, X + 28, F, OUT)
    c.r(X, 22, X + 27, 27, SOOT); c.r(X, 22, X + 27, 23, OAK[2]); c.r(X, 22, X + 27, 22, OAK[4]); c.r(X, 22, X + 1, 27, OAK[3]); c.r(X + 26, 22, X + 27, 27, OAK[1])
    for (y, h, q) in ((28, 5, 3), (34, 5, 2), (40, 5, 3)):
        c.r(X, y, X + 27, y + h, OAK[q]); c.r(X, y, X + 27, y, OAK[q + 2] if y == 28 else OAK[q + 1]); c.r(X, y + h, X + 27, y + h, OAK[0]); c.r(X + 7 + y % 9, y + 3, X + 13 + y % 9, y + 3, OAK[q - 1])
    for x in (X, X + 24):
        c.r(x, 28, x + 3, F - 1, OAK[4]); c.r(x + 3, 28, x + 3, F - 1, OAK[1]); c.px(x + 1, 30, SOOT); c.px(x + 1, 42, SOOT)
    c.r(X, F - 1, X + 27, F - 1, OAK[0])
    # the hooks over its edge: an eye to hang by, a shank, a big open point
    RU = ('#5a2a1c', '#9c5230', '#cc8050')
    for x in (X + 6, X + 12, X + 18):
        c.grid(x, 23, '.kkk..\nkLiik.\nkiKik.\nkLiik.\n.kLk..\n.kLk..\n.kLk..\n.kLk.k\n.kLkkL\n.kLiiL\n..kiik\n...kk.', {'k': OUT, 'K': SOOT, 'L': RU[2], 'i': RU[1]})
    return c


def anvil():
    """his anvil: the one that stands before the door in summer, without the hammer on it, which is in his hand"""
    return ST3.anvil(False)


def bench():
    """the bench things wait on: an oak slab on two pegged trestles, a leg vice clamped to its right end with its jaws open, a tray of rivets, a ring he's shrunk for a barrel and a wire
    brush at the back. The middle's kept clear. Canvas 88 x 54, foot (38, 48)"""
    c = Cv(88, 54)
    F = 48
    ys, xs = grid(88, 54)
    for (x, d) in ((10, -4), (56, 4)):                                                                       # the far legs, a rail between
        bar(c, (x + 2, 28), (x + 2 - d, F - 6), 4, OAK[1], OAK[2])
    c.r(16, 32, 52, 36, SOOT)
    c.r(9, 37, 62, 41, OUT); c.r(10, 38, 61, 40, OAK[2]); c.r(10, 38, 61, 38, OAK[3])
    for (x, d) in ((5, 3), (59, -3)):
        bar(c, (x + d, 28), (x, F - 1), 5, OAK[3], OAK[4], OAK[1])
        c.r(x + d // 2, 37, x + d // 2 + 6, 41, OUT); c.r(x + d // 2 + 1, 38, x + d // 2 + 5, 40, OAK[4]); c.px(x + d // 2 + 3, 39, OAK[1])
    # a bucket of tallow under it
    c.on(poly(88, 54, [(27, 34), (42, 34), (40, 46), (29, 46)]), OUT); c.on(poly(88, 54, [(28, 35), (41, 35), (39, 45), (30, 45)]), IRN[3]); c.r(29, 36, 30, 44, IRN[4]); c.r(38, 36, 39, 44, IRN[1]); c.r(28, 34, 41, 35, '#c8b88c'); c.r(28, 34, 34, 34, '#e8dcb8'); c.r(29, 39, 40, 39, IRN[1])
    # the slab: one thickness of a tree, its front edge hewn flat
    t = poly(88, 54, [(3, 14), (64, 14), (66, 26), (66, 32), (0, 32), (0, 26)])
    c.on(t, OUT); i = t & ~edge(t)
    c.on(i, OAK[3]); c.on(i & (ys < 16), OAK[4]); c.on(i & (ys == 26), OAK[5]); c.on(i & (ys > 26), OAK[2]); c.on(i & (ys > 30), OAK[1])
    for (x, y, n) in ((26, 17, 16), (8, 23, 22), (38, 22, 18), (30, 24, 12), (50, 18, 8), (24, 20, 9)):
        c.r(x, y, x + n, y, OAK[2])
    for (x, n) in ((8, 14), (30, 9), (45, 12)):
        c.r(x, 28 + x % 2, x + n, 28 + x % 2, OAK[1])
    c.on(ell(88, 54, 44, 20, 3.2, 1.6), OAK[2]); c.on(ell(88, 54, 44, 20, 1.6, .8), OAK[1])                      # a knot
    # the tray of rivets, three sorts
    c.r(5, 9, 22, 19, OUT); c.r(6, 10, 21, 18, IRN[3]); c.r(6, 10, 21, 10, IRN[5]); c.r(6, 18, 21, 18, IRN[2]); c.r(5, 20, 23, 20, OAK[1])
    for (x, q, u) in ((7, '#a4623a', '#cc8050'), (12, IRN[2], IRN[5]), (17, '#94703a', '#d8b46c')):
        c.r(x, 12, x + 3, 16, SOOT); c.r(x, 14, x + 3, 16, q); c.px(x + 1, 13, u); c.px(x + 3, 14, u); c.px(x, 15, u)
    # a ring lying at the back: thick, lit on its top, its own shade in and under it
    e = lambda y, a, b: ell(88, 54, 31.5, y, a, b)
    c.on(e(17, 6.4, 3.6), OAK[1]); c.on(e(15, 6.4, 3.6), OUT); c.on(e(15, 5.4, 2.6), IRN[3]); c.on(e(14.4, 5.4, 2.4) & e(15, 5.4, 2.6), IRN[5]); c.on(e(15.4, 3.6, 1.6), OUT); c.on(e(16, 2.8, .8), OAK[2])
    # the wire brush
    c.r(43, 14, 58, 14, OAK[1]); c.r(42, 9, 57, 12, OUT); c.r(43, 10, 56, 11, OAK[5]); c.r(51, 11, 56, 11, OAK[4]); c.r(50, 13, 56, 15, OUT)
    for x in range(51, 56):
        c.r(x, 13, x, 14, IRN[4 if x % 2 else 2])
    # the leg vice: a strap round the bench's end, the standing jaw with its leg to the floor, the moving jaw hinged low, a screw through both and its handle
    c.r(54, 26, 69, 31, OUT); c.r(55, 27, 69, 30, IRN[3]); c.r(55, 27, 69, 27, IRN[5]); c.px(57, 29, SOOT); c.px(62, 29, SOOT)
    v = poly(88, 54, [(66, 5), (71, 5), (71, 12), (72, 16), (72, F), (67, F), (67, 16), (66, 12)]); c.on(v, OUT); i = v & ~edge(v)
    c.on(i, IRN[3]); c.on(i & ~np.roll(i, 1, 1), IRN[5]); c.on(i & (ys < 9), IRN[4]); c.r(67, 6, 70, 6, IRN[5]); c.on(i & ~np.roll(i, -1, 1) & (ys > 12), IRN[1])
    v = poly(88, 54, [(75, 5), (80, 5), (80, 13), (78, 22), (75, 32), (73, 36), (71, 36), (71, 32), (74, 22), (75, 13)]); c.on(v, OUT); i = v & ~edge(v)
    c.on(i, IRN[3]); c.on(i & ~np.roll(i, 1, 1), IRN[4]); c.r(76, 6, 79, 6, IRN[5]); c.on(i & ~np.roll(i, -1, 1) & (ys > 10), IRN[1])
    disc(c, 71.5, 35, 2, 2, IRN[4]); c.px(71, 34, IRN[5])
    c.r(72, 16, 75, 20, OUT); c.r(72, 17, 74, 19, IRN[4]); c.r(72, 17, 74, 17, IRN[5]); c.r(79, 15, 83, 21, OUT); c.r(79, 16, 82, 20, IRN[4]); c.r(79, 16, 82, 16, IRN[5]); c.r(79, 20, 82, 20, IRN[2])
    c.r(82, 9, 85, 27, OUT); c.r(83, 10, 84, 26, IRN[4]); c.r(83, 10, 83, 26, IRN[5]); c.r(81, 8, 86, 11, OUT); c.r(82, 9, 85, 10, IRN[4]); c.r(81, 25, 86, 28, OUT); c.r(82, 26, 85, 27, IRN[4])
    c.r(65, F - 1, 74, F, OUT)
    return c


def toolwall():
    """one bar, one shelf under it on straps, and thirty years of making the tool he needed: four tongs, no two of a length or a mouth, two hammers, punches in a drilled block, and a shoe
    too small for any horse. 84 x 54"""
    c = Cv(84, 54)
    P = {'k': OUT, 'L': IRN[5], 'i': IRN[4], 'd': IRN[3], 'D': IRN[2], 'r': '#f0f0ea', 'o': '#a4623a'}
    # the straps the shelf hangs by, from the rail
    for x in (52, 81):
        c.r(x - 1, 12, x + 1, 47, OUT); c.r(x, 13, x, 46, IRN[4])
    c.r(0, 9, 83, 14, OUT); c.r(1, 10, 82, 13, OAK[3]); c.r(1, 10, 82, 10, OAK[5]); c.r(1, 13, 82, 13, OAK[1])
    J = {'flat': 'kkk...kkk\nkik...kik\nkik...kik\nkik...kik\nkiik.kiik\n.kiikiik.\n..kiiik..',
         'wolf': '.kkk.kkk.\nkiiikiiik\nkikk.kkik\nkik...kik\nkiik.kiik\n.kiikiik.\n..kiiik..',
         'bent': '.........\nkkkkkkk..\nkiiiiiik.\nkkkkkkiik\n....kkiik\n..kkiiik.\n..kiiik..',
         'needle': '...kkk...\n...kik...\n...kik...\n..kikik..\n..kikik..\n..kikik..\n..kiiik..'}
    for (x, L, q, y) in ((3, 47, 'flat', 1), (15, 35, 'wolf', 2), (27, 53, 'bent', 2), (39, 29, 'needle', 1)):
        c.grid(x, y, J[q], P)
        c.r(x + 2, y + 7, x + 6, y + 10, OUT); c.r(x + 3, y + 7, x + 5, y + 9, IRN[4]); c.r(x + 3, y + 7, x + 4, y + 8, IRN[5])                                     # the rivet
        for v in range(y + 10, L + 1):                                                                       # the reins: they part, and hang side by side with air between
            s = 1 if v < y + 13 else 2 if v < y + 17 else 3
            for g in (4 - s, 4 + s):
                c.r(x + g - 1, v, x + g + 1, v, OUT)
        for v in range(y + 10, L):
            s = 1 if v < y + 13 else 2 if v < y + 17 else 3
            for g in (4 - s, 4 + s):
                c.px(x + g, v, IRN[4])
    for x in (6, 8, 18, 20, 30, 32, 42, 44):                                                                    # over the rail, their nails
        c.px(x, 10, IRN[5])
    # two hammers, head up: a cross pein, and a ball pein lower down
    c.r(58, 12, 61, 38, OUT); c.r(59, 13, 59, 37, OAK[5]); c.r(60, 13, 60, 37, OAK[4]); c.r(59, 32, 60, 36, '#5a2a24')
    c.on(poly(84, 54, [(54, 8), (57, 5), (64, 5), (65, 13), (57, 13)]), OUT); c.on(poly(84, 54, [(56, 8), (58, 6), (63, 6), (64, 12), (58, 12)]), IRN[3]); c.r(58, 6, 63, 6, IRN[5]); c.r(62, 7, 63, 12, IRN[4]); c.r(58, 11, 61, 12, IRN[2])
    c.r(72, 16, 75, 35, OUT); c.r(73, 17, 73, 34, OAK[5]); c.r(74, 17, 74, 34, OAK[4])
    c.r(71, 12, 78, 18, OUT); disc(c, 70, 15, 2, 2, IRN[4]); c.r(72, 13, 77, 17, IRN[3]); c.r(72, 13, 77, 13, IRN[5]); c.r(76, 14, 77, 17, IRN[4]); c.px(69, 14, IRN[5])
    # the shelf: punches in a block, the little shoe
    c.r(50, 46, 83, 50, OUT); c.r(51, 47, 82, 49, OAK[3]); c.r(51, 47, 82, 47, OAK[5]); c.r(51, 49, 82, 49, OAK[1])
    c.box(55, 41, 66, 46, OAK[2]); c.r(56, 42, 65, 42, OAK[4])
    for (x, h) in ((57, 3), (60, 5), (63, 4)):
        c.r(x - 1, 40 - h, x + 2, 41, OUT); c.r(x, 41 - h, x + 1, 42, IRN[4]); c.r(x, 41 - h, x, 42, IRN[5])
    c.grid(70, 38, '.kkkkkk.\nkLiiiidk\nkikkkkdk\nkLk..kdk\nkik..kdk\nkLk..kdk\nkikk.kdk\n.kk..kk.', P)
    return c


def counter():
    """where you ask: one ash log split down its length, the round side to you with the bark still on, strapped to three posts. On it what's finished: hinges in pairs, a boot scraper,
    a candle lantern of his own making, and a book of sums with a horseshoe nail through it. Canvas 108 x 68, foot (54, 62)"""
    return _counter(False)


def counter_n():
    return _counter(True)


def _counter(lit):
    c = Cv(108, 68)
    F = 62
    ys, xs = grid(108, 68)
    AS = ['#3a2a20', '#5c4634', '#80664a', '#a58a64', '#c8ac80', '#e4cda0']                                  # ash wood
    BK = ['#28231f', '#3f3731', '#5a5046', '#776b5c', '#968a76']                                            # its bark
    # three posts, two shored with flat stones; the dark behind
    c.r(10, 44, 98, 56, SOOT)
    for (x, k) in ((9, 1), (48, 0), (90, 1)):
        c.box(x, 42, x + 9, F - k * 4, AS[1]); c.r(x + 1, 43, x + 2, F - 1 - k * 4, AS[3]); c.r(x + 8, 43, x + 8, F - 1 - k * 4, AS[0]); c.r(x + 5, 46, x + 5, 55, AS[0])
        if k:
            c.on(poly(108, 68, [(x - 3, F - 3), (x + 1, F - 5), (x + 10, F - 5), (x + 12, F - 2), (x + 10, F), (x - 1, F)]), OUT); c.r(x - 1, F - 3, x + 10, F - 1, STN[3]); c.r(x, F - 4, x + 9, F - 4, STN[5]); c.r(x - 1, F - 1, x + 10, F - 1, STN[1])
    c.r(20, 53, 90, 56, OUT); c.r(21, 54, 89, 55, AS[1]); c.r(21, 54, 89, 54, AS[3])                             # the stretcher your boot finds
    c.r(58, 54, 74, 54, AS[5]); c.r(60, 55, 72, 55, AS[4])
    # the log: a swell in the middle, the bark left on
    b = poly(108, 68, [(3, 30), (30, 28), (58, 29), (84, 27), (104, 30), (105, 40), (98, 47), (70, 49), (40, 50), (12, 47), (3, 41)])
    c.on(b, OUT); i = b & ~edge(b)
    c.on(i, BK[2]); c.on(i & (ys < 35), BK[3]); c.on(i & (ys > 43), BK[1]); c.on(i & (ys > 46), BK[0])
    rng = np.random.default_rng(3)
    for y in range(31, 48, 3):                                                                               # bark in plates, broken where they broke
        x = 5 + int(rng.integers(0, 6))
        while x < 102:
            n = int(rng.integers(5, 13)); c.on(i & rect(108, 68, x, y + (x // 9) % 2, x + n, y + (x // 9) % 2), BK[max(0, 1 if y < 40 else 0)]); c.on(i & rect(108, 68, x, y + 1 + (x // 9) % 2, x + n - 2, y + 1 + (x // 9) % 2), BK[4 if y < 36 else 3 if y < 42 else 2]); x += n + int(rng.integers(2, 5))
    # iron straps round it, with his square nails
    for x in (22, 82):
        c.r(x, 28, x + 6, 49, OUT); c.r(x + 1, 28, x + 5, 48, IRN[2]); c.r(x + 1, 28, x + 1, 48, IRN[5]); c.r(x + 2, 28, x + 2, 48, IRN[3]); c.r(x + 5, 30, x + 5, 48, IRN[1])
        for y in (33, 41):
            c.r(x + 3, y, x + 4, y + 1, IRN[5]); c.px(x + 4, y + 2, IRN[0])
    # the split face: flat, oiled, its grain running the length, a long check stopped with an iron dog
    t = poly(108, 68, [(2, 18), (28, 15), (60, 16), (86, 14), (105, 17), (106, 27), (104, 31), (84, 29), (58, 31), (30, 30), (3, 32), (1, 27)])
    c.on(t, OUT); i = t & ~edge(t)
    c.on(i, AS[3]); c.on(i & (ys < 20), AS[4]); c.on(i & (ys > 27), AS[2]); c.on(i & ~np.roll(i, 1, 0), AS[5]); c.on(i & ~np.roll(i, -1, 0), AS[5])
    for (x, y, n) in ((6, 21, 22), (32, 19, 18), (55, 22, 26), (84, 20, 16), (10, 26, 30), (46, 27, 14), (66, 26, 22), (90, 25, 12)):
        c.r(x, y, x + n, y, AS[2]); c.px(x + n + 1, y + 1, AS[2])
    c.r(35, 24, 54, 24, AS[0]); c.r(38, 23, 46, 23, AS[1]); c.r(43, 21, 44, 26, OUT); c.r(43, 21, 43, 26, IRN[4])
    # finished: a strap hinge for a barn door, its barrel at the left; a shoe, nail holes and all
    if lit:                                                                                                  # what the candle lays on the wood
        for (rx, ry, u) in ((30, 9, .18), (19, 6, .3)):
            k = i & ell(108, 68, 90, 24, rx, ry)
            for col in np.unique(c.a[k][:, :3], axis=0):
                c.on(k & (c.a[..., :3] == col).all(-1), M('#%02x%02x%02x' % tuple(col), '#ffc060', u))
    c.on(poly(108, 68, [(27, 17), (32, 17), (55, 19), (55, 22), (32, 25), (27, 25)]), OUT); c.on(poly(108, 68, [(31, 18), (54, 20), (54, 21), (31, 24)]), IRN[3]); c.on(poly(108, 68, [(31, 18), (54, 20), (31, 19)]), IRN[5])
    c.r(26, 15, 31, 27, OUT); c.r(27, 16, 30, 26, IRN[4]); c.r(27, 16, 27, 26, IRN[5]); c.r(27, 19, 30, 19, IRN[1]); c.r(27, 23, 30, 23, IRN[1])
    for x in (35, 42, 49):
        c.px(x, 21, SOOT); c.px(x + 1, 21, SOOT)
    c.r(32, 26, 53, 26, AS[1])
    c.grid(62, 16, '...kkkkkkk...\n.kkLLLLLLLkk.\nkLLikkkkkiiik\nkLkk.....kkdk\nkik.......kdk\nkLkk.....kkdk\nkiiikk.kkiidk\n.kkkk...kkkk.', {'k': OUT, 'L': IRN[5], 'i': IRN[4], 'd': IRN[3]})
    c.r(64, 24, 66, 24, AS[1]); c.r(71, 24, 73, 24, AS[1])
    # the book
    c.on(poly(108, 68, [(8, 19), (20, 18), (21, 26), (9, 28)]), OUT); c.on(poly(108, 68, [(9, 20), (19, 19), (20, 25), (10, 27)]), '#3c4a42'); c.r(10, 20, 19, 20, '#64786a'); c.r(10, 26, 19, 26, '#e0d4b0'); c.r(14, 17, 15, 23, OUT); c.r(14, 17, 14, 22, IRN[5])
    # the lantern: four iron posts, horn panes, a ring
    x = 92
    c.r(x - 3, 0, x + 3, 3, OUT); c.r(x - 2, 1, x + 2, 2, SOOT); c.px(x - 2, 1, IRN[5]); c.px(x + 2, 1, IRN[3])
    c.on(poly(108, 68, [(x, 2), (x + 7, 9), (x - 7, 9)]), OUT); c.on(poly(108, 68, [(x, 4), (x + 5, 8), (x - 5, 8)]), IRN[3]); c.r(x - 3, 6, x - 1, 7, IRN[5])
    c.r(x - 6, 9, x + 6, 25, OUT); c.r(x - 5, 10, x + 5, 22, '#ffd27a' if lit else '#a08450'); c.r(x - 5, 10, x - 2, 22, '#ffe9ac' if lit else '#bfa468'); c.r(x, 9, x, 22, OUT)
    c.r(x - 1, 17, x + 1, 22, '#f8f0d4'); c.r(x, 13 if lit else 16, x, 16, '#fffbe8' if lit else SOOT); c.px(x, 14 if lit else 16, FIR[3] if lit else SOOT)
    c.r(x - 7, 23, x + 7, 26, OUT); c.r(x - 6, 24, x + 6, 25, IRN[3]); c.r(x - 6, 24, x + 6, 24, IRN[5])
    return c


def leather():
    """the leather corner: a cowhide over a beam on four legs, pale from the bark; clear of it a low cutting block with a round knife and a mallet, and a tailor's form on a turned leg
    wearing the jerkin he's been at since spring: dark boiled hide, a row of plates riveted down one side, chalk marks down the other. Canvas 92 x 72, foot (45, 66)"""
    w, h, F = 92, 72, 66
    c = Cv(w, h)
    ys, xs = grid(w, h)
    TAN = ['#7a4a2c', '#b07848', '#d8a468', '#efc88e', '#f8e2b8']                                            # hide out of the vat, not smoked yet
    # the trestle: legs that show on both sides of what hangs on it
    for (a, e, q) in (((8, 24), (10, F - 7), 1), ((37, 24), (36, F - 7), 1), ((5, 24), (3, F - 1), 2), ((41, 24), (43, F - 1), 2)):
        bar(c, a, e, 3, OAK[q], OAK[q + 2], OAK[q - 1])
    c.r(2, 17, 45, 25, OUT); c.r(3, 18, 44, 24, OAK[3]); c.r(3, 18, 44, 19, OAK[5]); c.r(3, 23, 44, 24, OAK[1]); disc(c, 4, 21, 3, 3, OAK[4]); c.px(4, 21, OAK[1])
    b = poly(w, h, [(10, 14), (20, 15), (35, 14), (36, 24), (35, 36), (37, 47), (33, 51), (29, 45), (23, 48), (17, 45), (13, 52), (8, 49), (10, 36), (9, 24)])
    c.on(b, OUT); i = b & ~edge(b)
    c.on(i, TAN[2]); c.on(i & (ys < 19), TAN[4]); c.on(i & (ys >= 19) & (ys < 23), TAN[3]); c.on(i & (xs > 31), TAN[1]); c.on(i & (ys > 43), TAN[1])
    for (P, q) in (([(16, 22), (15, 34), (17, 43)], 1), ([(24, 22), (25, 36), (23, 46)], 1), ([(17, 22), (16, 34), (18, 43)], 3), ([(25, 22), (26, 36), (24, 45)], 3)):
        for (a, e), (f, g) in zip(P, P[1:]):
            for t in range(g - e + 1):
                x = int(round(a + (f - a) * t / (g - e)))
                if i[e + t, x]:
                    c.px(x, e + t, TAN[q])
    # the cutting block: a slice of trunk on three pegs
    X = 54
    for x in (X - 9, X + 6, X - 1):
        c.box(x, 58, x + 3, F, OAK[1]); c.px(x + 1, 59, OAK[3])
    b = rect(w, h, X - 11, 52, X + 11, 59) | ell(w, h, X, 59, 11.4, 2.6)
    c.on(b, OUT); i = b & ~edge(b); c.on(i, '#5a4a40'); c.on(i & (xs < X - 6), '#76655a'); c.on(i & (xs > X + 6), '#40342e')
    c.on(ell(w, h, X, 52, 12.2, 5.2), OUT); c.on(ell(w, h, X, 52, 11.2, 4.2), '#b49a7c'); c.on(ell(w, h, X, 52, 7.6, 2.6) & ~ell(w, h, X, 52, 6.6, 1.9), '#8a7460')
    c.on(ell(w, h, X + 5, 52, 4, 3), OUT); c.on(ell(w, h, X + 5, 52, 3, 2) & (ys > 51), IRN[5]); c.r(X + 3, 50, X + 7, 51, OUT); c.r(X + 4, 45, X + 6, 50, OUT); c.r(X + 5, 46, X + 5, 50, OAK[4])      # the round knife
    c.r(X - 9, 43, X - 2, 48, OUT); c.r(X - 8, 44, X - 3, 47, OAK[4]); c.r(X - 8, 44, X - 3, 44, OAK[5]); c.r(X - 7, 48, X - 4, 52, OUT); c.r(X - 6, 48, X - 5, 51, OAK[3])      # the mallet, on its head
    # the form: a turned leg on three feet, a knob where a neck would be
    D = 75
    c.r(D - 2, 48, D + 1, F - 2, OUT); c.r(D - 1, 48, D - 1, F - 3, OAK[5]); c.r(D, 48, D, F - 3, OAK[3]); disc(c, D - .5, 54, 2.4, 2, OAK[4]); c.px(D - 2, 53, OAK[5])
    bar(c, (D - 1, 60), (D - 9, F - 2), 2, OAK[3], OAK[5]); bar(c, (D, 60), (D + 9, F - 2), 2, OAK[2], OAK[3])
    c.r(D - 3, 5, D + 2, 13, OUT); disc(c, D - .5, 6, 3, 3, OAK[4]); c.px(D - 2, 4, OAK[5]); c.px(D - 3, 5, OAK[5]); c.r(D - 2, 10, D + 1, 13, OAK[3]); c.r(D - 2, 10, D - 2, 13, OAK[5])
    # the jerkin on it: broad yoke, waisted, a skirt in four tails; nearly black beside the hide it came from
    JK = ['#241318', '#3c2022', '#58302c', '#784438']
    o = D - 60
    k = poly(w, h, [(o + x, y) for x, y in ((53, 13), (66, 13), (73, 17), (73, 24), (69, 26), (68, 33), (72, 49), (66, 50), (60, 48), (53, 50), (47, 49), (51, 33), (50, 26), (46, 24), (46, 17))])
    c.on(k, OUT); i = k & ~edge(k)
    c.on(i, JK[2]); c.on(i & (xs < o + 53), JK[3]); c.on(i & (xs > o + 66), JK[1]); c.on(i & (ys < 16), JK[3])
    c.r(o + 51, 33, o + 68, 35, OUT); c.r(o + 52, 34, o + 67, 34, HID[2]); c.r(o + 57, 32, o + 62, 36, OUT); c.r(o + 58, 33, o + 61, 35, BRS[2]); c.r(o + 59, 34, o + 60, 34, HID[0])
    c.r(o + 60, 14, o + 60, 32, JK[0]); c.r(o + 60, 36, o + 60, 47, JK[0]); c.r(o + 54, 38, o + 54, 48, JK[0]); c.r(o + 66, 38, o + 66, 48, JK[0]); c.r(o + 55, 38, o + 55, 48, JK[3])
    for (y, n) in ((17, 7), (21, 7), (25, 6), (29, 6)):                                                       # plates down the near side, lapped like slates
        c.r(o + 52, y, o + 52 + n, y + 4, OUT); c.r(o + 53, y, o + 51 + n, y + 3, IRN[3]); c.r(o + 53, y, o + 51 + n, y, IRN[5]); c.r(o + 53, y + 1, o + 53, y + 3, IRN[4])
    for (x, y) in ((63, 18), (66, 18), (63, 23), (66, 23), (63, 28), (66, 28)):                                  # chalk for the ones to come
        c.r(o + x, y, o + x + 1, y, '#e8e4d4')
    # what each of the three throws on the floor
    for (a, e) in ((3, 47), (X - 11, X + 13), (D - 10, D + 12)):
        floorshade(c, ell(w, h, (a + e) / 2, F, (e - a) / 2, 2.4))
    return c


def vane():
    """finished, and nobody's come for it: a weathervane for a barn, a running fox cut out of one plate, N and S cut out of the bar's own ends, stood in a stump to see if it turns.
    Canvas 54 x 82, foot (26, 76)"""
    w, h, F = 54, 82, 76
    c = Cv(w, h)
    ys, xs = grid(w, h)
    b = poly(w, h, [(13, 60), (38, 60), (41, F - 2), (45, F), (7, F), (11, F - 2)])
    c.on(b, OUT); i = b & ~edge(b); c.on(i, OAK[2]); c.on(i & (xs < 19), OAK[3]); c.on(i & (xs > 33), OAK[1])
    for (x, y, n) in ((14, 68, 5), (17, 64, 9), (21, 66, 4), (24, 65, 10), (29, 69, 5), (31, 64, 4), (35, 66, 8)):          # bark, as it split
        c.r(x, y, x, y + n, OAK[0]); c.px(x + (1 if n > 4 else -1), y + n // 2, OAK[0]); c.px(x + 1, y, OAK[4])
    c.on(ell(w, h, 25.5, 60, 13.4, 4.4), OUT); c.on(ell(w, h, 25.5, 60, 12.4, 3.4), OAK[5]); c.on(ell(w, h, 25.5, 60, 8.6, 2.2) & ~ell(w, h, 25.5, 60, 7.4, 1.5), OAK[3])
    # the spindle, a copper ball
    c.r(24, 24, 27, 60, OUT); c.r(25, 24, 25, 59, IRN[5]); c.r(26, 24, 26, 59, IRN[3])
    disc(c, 25.5, 51, 3.4, 3.4, '#a8623c'); c.on(ell(w, h, 24.4, 50, 1.6, 1.6), '#e0a070')
    # the bar and its two letters, one piece of iron; a curl on each side carries it from the spindle
    for d in (-1, 1):
        q = [(25.5 + d * u, v) for u, v in ((1, 46), (3, 46), (5, 44), (6, 42), (6, 39))]
        for (a, e), (f, g) in zip(q, q[1:]):
            bar(c, (int(a), e), (int(f), g), 1, IRN[4], IRN[4])
    c.r(8, 36, 43, 39, OUT); c.r(8, 37, 43, 38, IRN[3]); c.r(8, 37, 43, 37, IRN[5])
    P = {'L': IRN[5], 'i': IRN[4], 'k': OUT}
    c.grid(0, 32, 'kkkk.kkkk\nkLLkkkLik\nkLLLkkLik\nkLLLLkLik\nkLikLLLik\nkLikkLLik\nkLik.kLik\nkLik.kLik\nkLik.kLik\nkkkk.kkkk', P)
    c.grid(43, 32, '.kkkkkkk.\nkLLLLLLik\nkLLkkkkkk\nkLikkkkk.\nkLLLLLik.\n.kkkkkLik\nkkkkkkLik\nkLLLLLLik\nkLLLLLik.\n.kkkkkkk.', P)
    # the fox: one plate, nose left, legs gathered under it, its brush straight out behind
    f = (poly(w, h, [(2, 14), (8, 9), (9, 3), (12, 7), (15, 4), (16, 9), (21, 11), (17, 17), (10, 17), (5, 16)]) | poly(w, h, [(13, 10), (22, 9), (32, 10), (37, 13), (36, 18), (30, 19), (20, 19), (14, 18)])
         | poly(w, h, [(33, 11), (39, 8), (47, 6), (52, 8), (49, 12), (42, 15), (35, 16)]))
    for L in ([(16, 16), (14, 20), (19, 23)], [(20, 17), (19, 20), (23, 24)], [(34, 16), (36, 20), (31, 23)], [(31, 17), (31, 20), (28, 24)]):
        for (a, e), (p, q) in zip(L, L[1:]):
            n = max(abs(p - a), abs(q - e))
            for t in range(n + 1):
                x, y = int(round(a + (p - a) * t / n)), int(round(e + (q - e) * t / n)); f |= rect(w, h, x - 1, y - 1, x + 1, y + 1)
    f[25:] = False
    c.on(f, OUT); i = f & ~edge(f)
    up, dn = i & ~np.roll(i, 1, 0), i & ~np.roll(i, -1, 0)
    c.on(i, '#a85a38'); c.on(dn, '#5e2c20'); c.on(up, '#e0a070'); c.on(i & (xs > 47), '#e8c49c')
    c.px(10, 12, OUT); c.r(4, 14, 5, 14, OUT)
    return c


def calendar():
    """the calendar by the door: a leaf for each day, and whatever day it is, that one. 24 x 30"""
    c = Cv(24, 30)
    c.r(11, 0, 12, 2, IRN[5]); c.box(1, 2, 22, 28, OAK[2]); c.r(2, 3, 21, 3, OAK[4])
    c.box(4, 6, 19, 26, '#e6dcc0'); c.r(5, 7, 18, 7, '#f8f2de'); c.r(18, 8, 18, 25, '#c4b896'); c.r(5, 25, 18, 25, '#c4b896'); c.r(5, 7, 18, 9, '#a4382e'); c.r(7, 6, 8, 7, IRN[4]); c.r(15, 6, 16, 7, IRN[4])
    c.grid(6, 12, 'kkk.k.k.kkk\n.k..k.k.k..\n.k..k.k.kk.\n.k..k.k.k..\n.k..kkk.kkk', {'k': '#3a3038'}); c.r(8, 19, 15, 19, '#9a8c70'); c.r(8, 21, 13, 21, '#9a8c70'); c.on(poly(24, 30, [(15, 25), (18, 22), (18, 25)]), '#a89a78')
    return c


def shoes():
    """horseshoes down the wall, a nail each, by size: a plough horse, a cob gone to rust, a pony, and one for somebody's goat, for a joke. 20 x 58"""
    c = Cv(20, 58)
    P = {'k': OUT, 'L': IRN[5], 'i': IRN[4], 'd': IRN[3], 'n': SOOT, 'R': '#b07c5c', 'r': '#8a5a42', 'q': '#643c30'}
    c.grid(1, 0, """\
......kkkkk......
...kkkLLLLikkk...
..kLLLiiiiiidk...
.kLLinkkkkniiidk.
.kLnk.....kkndk..
kLik........kidk.
kLnk........kndk.
kLik........kidk.
kLnk........kndk.
.kLik......kidk..
.kLidk....kiddk..
..kkk......kkk...""", P)
    c.grid(3, 15, """\
....kkkkk....
..kkRRRrrkk..
.kRRrrrrrrqk.
.kRnkkkkknqk.
kRrk.....krqk
kRnk.....knqk
kRrk.....krqk
.kRrk...krqk.
.kRrqk.krrqk.
..kkk...kkk..""", P)
    c.grid(5, 29, """\
...kkkk...
.kkLLiikk.
.kLnkknik.
kLik..kidk
kLnk..kndk
kLik..kidk
.kLik.kdk.
..kk..kk..""", P)
    c.grid(6, 41, """\
..kkkk..
.kLiidk.
kLk..kdk
kLk..kdk
kLik.kdk
.kk..kk.""", P)
    for (x, y) in ((9, 1), (9, 16), (9, 30), (9, 42)):
        c.r(x, y, x + 1, y + 1, OUT); c.px(x, y, '#f0f0ea')
    return c


def window(c, q, night):
    """a small deep light in a thick wall: an iron bar up its middle, panes the size of a hand, smoke in the corners"""
    x = K.px_(q)
    c.r(x - 20, 17, x + 20, 62, OUT)
    stones(c, ((x - 19, 18, x - 9, 24, 3, 1), (x - 7, 18, x + 6, 24, 4, 0), (x + 8, 18, x + 19, 24, 3, 2)))                              # its head: three long stones
    c.r(x - 19, 26, x + 19, 61, STN[1]); c.r(x - 19, 26, x - 14, 61, STN[0]); c.r(x + 14, 26, x + 19, 58, STN[3]); c.r(x + 14, 26, x + 14, 58, STN[4]); c.on(poly(c.w, c.h, [(x - 14, 55), (x + 14, 55), (x + 19, 61), (x - 19, 61)]), STN[4])     # the splay, its lit cheek and its sill
    c.r(x - 13, 26, x + 13, 55, OUT)
    A = ('#0e1424', '#182238', '#273450') if night else ('#5f8290', '#8fb0b2', '#c4d8cc')
    for i in range(4):
        for j in range(4):
            a, b = x - 12 + i * 6 + (i > 1), 27 + j * 7
            c.r(a, b, a + 4, b + 5, A[1]); c.r(a, b + 4, a + 4, b + 5, A[0])
            for u in range(5):
                for v in range(6):
                    if (i * 6 + u) + (j * 7 + v) in (13, 14, 15, 19, 30, 31):
                        c.px(a + u, b + v, A[2])
            if i in (0, 3) or j == 0:
                c.px(a if i < 2 else a + 4, b, A[0]); c.px(a if i < 2 else a + 4, b + 1, A[0])
    c.r(x, 26, x, 55, IRN[2])


def flags(c, fl):
    """river flags, laid by eye: no two a size, dished where he stands, black round the fire"""
    rng = np.random.default_rng(23)
    ys, xs = grid(c.w, c.h)
    c.on(fl, FLR[0])
    y, i = 100, 0
    while y < c.h - 12:
        n = (15, 18, 14, 17, 19, 15)[i % 6]
        x = 12 - int(rng.integers(0, 22))
        while x < c.w - 12:
            L = int(rng.integers(19, 44))
            s = rect(c.w, c.h, max(12, x), y, x + L - 2, y + n - 2) & fl
            q = (FLR[2], M(FLR[1], FLR[2], .55), M(FLR[2], FLR[3], .4), FLR[2], M(FLR[2], '#5c6064', .35))[int(rng.integers(0, 5))]
            c.on(s, q)
            c.on(s & (ys == y), M(q, FLR[4], .4)); c.on(s & (xs == x), M(q, FLR[4], .25)); c.on(s & (ys == y + n - 2), M(q, FLR[0], .45)); c.on(s & (xs == x + L - 2), M(q, FLR[0], .3))
            for (a, b) in ((x, y), (x + L - 2, y), (x, y + n - 2), (x + L - 2, y + n - 2)):
                if rng.random() < .7 and 12 <= a < c.w - 12 and b < c.h - 12:
                    c.px(a, b, FLR[0])
            for _ in range(2):
                a, b, w = x + int(rng.integers(3, L - 6)), y + int(rng.integers(3, n - 4)), int(rng.integers(2, 8))
                c.on(s & rect(c.w, c.h, max(0, a), b, max(0, a + w), b), M(q, FLR[0], .3) if rng.random() < .6 else M(q, FLR[4], .35))
            if rng.random() < .08:                                                                          # one in twelve is cracked across
                a = x + L // 2
                K.crack(c, s, [(a, y), (a + 3, y + n // 2), (a + 1, y + n)], FLR[0])
            x += L
        y += n
        i += 1


def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    ys, xs = grid(c.w, c.h)
    flags(c, fl)
    # soot and clinker trodden out from the hearth, paler where feet go from the door to the counter and the bench
    K.wear(c, fl, [[(7.5, 9), (8.2, 7.2), (10.2, 5.6)], [(7.6, 8), (6.6, 5), (6.5, 2.2)]], '#a08f7c', .2, 13)
    soot = np.zeros((c.h, c.w))
    for (a, b, rx, ry, k) in ((2.6, 2.0, 104, 40, .6), (3.2, 4.2, 74, 32, .36), (4.9, 3.4, 60, 20, .3), (1.3, 6.1, 66, 18, .42)):          # each flag has taken its own share: no blots
        soot = np.maximum(soot, np.clip(1 - np.hypot((xs - K.px_(a)) / rx, (ys - 100 - b * 32) / ry), 0, 1) * k)
    soot *= .75 + .5 * np.kron(np.random.default_rng(5).random((c.h // 3 + 1, c.w // 11 + 1)), np.ones((3, 11)))[:c.h, :c.w]
    f = c.a[..., :3].astype(float); a = (soot * fl)[..., None]
    c.a[..., :3] = (f * (1 - a) + np.array([26, 22, 24]) * a).astype(np.uint8)
    rng = np.random.default_rng(9)
    for _ in range(46):                                                                                     # scale and clinker round the anvil
        a, b = int(rng.normal(116, 30)), int(rng.normal(216, 22))
        if 14 < a < c.w - 16 and 146 < b < c.h - 14:
            c.px(a, b, ('#17141a', '#8a8890', '#7c4a34')[int(rng.integers(0, 3))])
    f = c.a[..., :3].astype(float)
    if not night:                                                                                           # a hand's breadth of day through each light
        for q in WIN:
            for i in range(2):
                a = K.px_(q) - 12 + i * 13
                m = fl & (ys >= 108) & (ys < 134) & (xs >= a + (ys - 100) * .78) & (xs < a + 11 + (ys - 100) * .78) & ((ys - 108) % 8 < 7)
                f[m] = f[m] * .74 + np.array([250, 232, 190]) * .26
    d = np.hypot((xs - 88) / 62., (ys - 150) / 20.)                                                           # the fire on the flags before it
    a = np.clip(1 - d, 0, 1)[..., None] * (.5 if night else .34) * fl[..., None]
    f = f * (1 - a) + np.array([236, 120, 52]) * a
    c.a[..., :3] = np.clip(f, 0, 255).astype(np.uint8)
    # the wall: fieldstone in rough courses, some of them big enough to need two men
    K.wall(c, 0, WP, STN[:5], None, 'stone', None)
    f = c.a[..., :3].astype(float)                                                                           # smoke: up from the hearth and along under the beam
    w = (ys < 100) & (ys > 7) & (xs > 11) & (xs < c.w - 12)
    a = np.clip(1 - np.hypot((xs - 88) / 120., (ys - 30) / 92.), 0, 1) * .75 + np.clip((26 - ys) / 18., 0, 1) * .4
    a = np.clip(a, 0, .7) * w * (.86 + .14 * np.kron(rng.random((c.h // 7 + 1, c.w // 17 + 1)), np.ones((7, 17)))[:c.h, :c.w])
    f = f * (1 - a[..., None]) + np.array([24, 20, 26]) * a[..., None]
    c.a[..., :3] = f.astype(np.uint8)
    for q in WIN:
        window(c, q, night)
    x = K.px_(WIN[1])
    c.box(x - 8, 49, x + 1, 56, '#7a5a34'); c.r(x - 7, 50, x, 50, '#b48c54'); c.r(x + 4, 46, x + 8, 56, OUT); c.r(x + 5, 47, x + 7, 55, '#8fa6a2'); c.px(x + 5, 48, '#dfeae2'); c.r(x + 5, 52, x + 7, 55, '#5c3a24')     # a tin, a bottle
    for (nm, x, y) in (('toolwall', 208, 18), ('calendar', 392, 32), ('shoes', 470, 20)):
        hang(c, WALLP[nm](), x, y)
    # the back door: ledged oak he hung himself, strap hinges the width of the door, a ring for a latch. He lives behind it
    x = K.px_(13.4)
    c.r(x - 21, 14, x + 21, 99, OUT)
    stones(c, ((x - 20, 15, x - 6, 22, 3, 1), (x - 4, 15, x + 7, 22, 4, 0), (x + 9, 15, x + 20, 22, 3, 2), (x - 20, 24, x - 16, 40, 3, 0), (x - 20, 42, x - 16, 60, 4, 0), (x - 20, 62, x - 16, 78, 3, 0), (x - 20, 80, x - 16, 98, 2, 0), (x + 16, 24, x + 20, 44, 2, 0), (x + 16, 46, x + 20, 62, 3, 0), (x + 16, 64, x + 20, 98, 2, 0)))
    c.r(x - 14, 24, x + 14, 99, OUT)
    for i, (a, e, q) in enumerate(((-13, -7, 3), (-5, 1, 2), (3, 7, 3), (9, 13, 2))):
        c.r(x + a, 25, x + e, 97, OAK[q]); c.r(x + a, 25, x + a, 97, OAK[q + 1]); c.r(x + e, 25, x + e, 97, OAK[q - 1]); c.r(x + a + 2, 34 + i * 7, x + a + 2, 52 + i * 7, OAK[q - 1]); c.r(x + a, 25, x + e, 25, OAK[1])
    for y in (34, 80):
        c.r(x - 14, y, x + 10, y + 4, OUT); c.r(x - 13, y + 1, x + 8, y + 3, IRN[3]); c.r(x - 13, y + 1, x + 8, y + 1, IRN[5]); c.r(x + 8, y - 1, x + 11, y + 5, OUT); c.r(x + 9, y, x + 10, y + 4, IRN[4])
        for a in (-10, -4, 2):
            c.px(x + a, y + 2, SOOT)
    disc(c, x + 8, 61, 3, 3, IRN[4]); c.on(ell(c.w, c.h, x + 8, 61, 1.6, 1.6), OAK[2]); c.r(x + 7, 55, x + 9, 58, OUT); c.px(x + 8, 56, IRN[5])
    c.r(x - 14, 97, x + 14, 99, '#c8843a' if night else SOOT); c.r(x - 14, 98, x + 14, 99, OUT)
    K.frame(c, DOOR, [OUT, '#4e4a4c', '#6a6664', '#8c8880'], [OAK[0], OAK[0], OAK[1], OAK[2], OAK[3]])
    return c


def floorshade(c, m, a=96):
    """the dark a foot throws on the floor beside itself, where nothing is drawn"""
    k = m & ~c.m
    c.a[k] = (20, 12, 16, a)


FEET = {'hearth': (72, 131), 'hearth_n': (72, 131), 'hearth_cold': (72, 131), 'hearth_b0': (72, 131), 'hearth_b1': (72, 131), 'hearth_b2': (72, 131), 'anvil': (27, 43), 'counter': (54, 62), 'counter_n': (54, 62), 'tub': (38, 47), 'bench': (38, 48), 'vane': (26, 76), 'leather': (45, 66)}
MAKE = {'hearth': hearth, 'hearth_n': lambda: hearth(2), 'hearth_cold': lambda: hearth(0),
        'hearth_b0': lambda: hearth(1, 0, True), 'hearth_b1': lambda: hearth(2, 4, True), 'hearth_b2': lambda: hearth(2, 8, True),      # while Gideon works the bellows
        'anvil': anvil, 'counter': counter, 'counter_n': counter_n, 'tub': tub, 'bench': bench, 'vane': vane, 'leather': leather}
WALLP = {'toolwall': toolwall, 'calendar': calendar, 'shoes': shoes}
for _n, _f, _p in (('coal', ST3.coal, (39, 48)), ('grindstone', ST3.grindstone, (29, 56)), ('cartwheel', ST3.cartwheel, (28, 57)), ('firewood', FA.firewood, (31, 36)), ('barrel', FA.barrel, (17, 36))):
    MAKE[_n], FEET[_n] = _f, _p                                                                 # these stand outside already: the very same things, by their own names
SAME = {'coal': 'coal', 'grindstone': 'grindstone', 'cartwheel': 'cartwheel', 'firewood': 'firewood', 'barrel': 'barrel'}
FLAT = ()
DECO = ()
BOX = {'hearth': (-2.12, -.7, 1.3, 0), 'tub': (-.95, -.4, 1.72, 0), 'anvil': (-.5, -.35, .5, 0), 'bench': (-1.2, -.5, 1.18, 0), 'grindstone': (-.78, -.45, .75, 0), 'counter': (-1.62, -.6, 1.62, 0),
       'leather': (-1.35, -.5, 1.3, 0), 'vane': (-.55, -.4, .55, 0), 'coal': (-1.15, -.5, 1.15, 0), 'cartwheel': (-.8, -.3, .9, 0), 'firewood': (-.92, -.4, .92, 0), 'barrel': (-.45, -.4, .45, 0)}
PLACE = [('hearth', 2.2, 1.3), ('tub', 4.5, 3.1), ('anvil', 3.0, 3.9), ('bench', 6.6, 1.2), ('grindstone', 11.3, 1.35), ('counter', 10.4, 4.6), ('leather', 13.5, 5.8), ('vane', 12.75, 8.3), ('coal', 1.32, 5.95),
         ('firewood', 1.12, 7.7), ('cartwheel', 4.35, 8.35), ('barrel', 14.45, 1.25)]
KEY, PIC, PRE, HER = 'shop_forge', 'room_forge', 'fo_', (6.55, 2.35)
SPOTS = {'the fire': (2.8, 2.2), 'the bellows, scene': (3.5, 1.95), 'the tub': (4.5, 3.9), 'Gideon at the anvil': (3.2, 4.55), 'Gideon at the counter': (10.4, 3.6), 'the counter': (10.4, 5.4), 'the bench': (7.6, 2.2),
         'the leather': (13.6, 6.45), 'by the tub': (4.4, 4.2), 'the back door': (13.4, .8), 'you, scene': (5.3, 5.35), 'the vane': (11.6, 7.8), 'the wood': (2.5, 7.2)}
GLOW = [(2.45, 1.3, 48, 230, (255, 150, 72), .95), (11.6, 4.6, 50, 130, (255, 206, 130), .6), (7.5, 5.4, 0, 260, (220, 160, 116), .22)]
EXTRA = "as:{fo_hearth:'in_forgehearth',fo_tub:'in_quench'}"
K.roomy(MAKE, FEET, ('hearth', 'hearth_n', 'hearth_cold', 'hearth_b0', 'hearth_b1', 'hearth_b2', 'tub', 'bench', 'counter', 'counter_n', 'leather', 'vane'))
