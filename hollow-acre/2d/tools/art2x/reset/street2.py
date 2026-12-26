#!/usr/bin/env python3
"""street2.py: Hollis's garage and Ezra's feed shop, stood where they stand: after round 1's fix pass. The garage at x 90 where Route 9 comes into town, on its own gravel;
the feed shop at x 184, the last house on Main Street, its pen beside it. The shade and the light are town.py's; the ground is town.py's too, but for the
gravel, the tar of Route 9 and the pen's earth.

  python3 street2.py show <dir> | check | export <dir>
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import yard as Q1
import yard_f as Y
import yard2_f as Z
import yard4_f as X4
import churchyard_f as F
import churchyard as CY
import town_f as T
import town as Q
import street_f as S1
import street as M1
import street2_f as S

I, piece, put, foot, field, M = Q.I, Q.piece, Q.put, Q.foot, Q.field, Y.M
GA = Q.Place('garage', 832, 560, 90, 30.6, 430, 300, (96, 58, 736, 418))
FE = Q.Place('feed', 832, 560, 184, 20.6, 416, 300, (166, 50, 806, 410))
HER = {'garage': (472, 366), 'feed': (420, 364)}
GRV = ['#4e473f', '#6a6055', '#7f7467', '#938878', '#a79b89', '#bdb19c']                 # Hollis's gravel
PEN = (188, 14.4, 194, 20.4)


def rows(p, sky='day', who=True):
    """(name, foot row, piece, canvas x, canvas y). sky: day, night"""
    lit_ = sky != 'day'
    A = []
    if p is GA:
        put(A, 'garage', piece('garage' + '_lit' * lit_, lambda: S.garage(lit_)), p.x0, p.y0, S.GDX, S.GFT)
        put(A, 'towtruck', piece('towtruck' if not lit_ else 'towtruck_alone', lambda: S.towtruck(not lit_)), 204, p.y0 + 26, 92, 104)
        put(A, 'drums', piece('drums', S.drums), p.x0 - 36, p.y0 + 11, 25, 41)
        put(A, 'tyres', piece('tyres', S.tyres), *p.at(95.2, 30.5), 28, 41)
        put(A, 'pump', piece('pump' + '_lit' * lit_, lambda: S.pump(lit_)), *p.at(96.7, 31.0), 19, 86)
        T_ = ((3, 152, 226), (6, 668, 214))
        B_ = (('gold', 2, 120, 262), ('green', 3, 724, 268), ('gold', 1, 610, 244))
    else:
        put(A, 'feed', piece('feed' + '_lit' * lit_, lambda: S.feed(lit_)), p.x0, p.y0, S.FDX, S.FFT)
        put(A, 'feedcart', piece('feedcart', S.feedcart), p.x0 + 140, p.y0 + 14, 30, 60)
        put(A, 'dogbed', piece('dogbed', S.dogbed), p.x0 + 71, p.y0 + 13, 54, 39)
        put(A, 'pumpkins', piece('pumpkins', T.pumpkins), p.x0 - 74, p.y0 + 11, 24, 30)
        put(A, 'planter', piece('planter', T.planter), *p.at(177.4, 21.5), piece('planter', T.planter).w // 2, foot(piece('planter', T.planter)))
        put(A, 'bales', piece('bales', S.bales), *p.at(189.9, 16.4), 34, 44)
        put(A, 'bale', piece('bale', lambda: S.bales(1)), *p.at(192.6, 17.4), 34, 44)
        put(A, 'trough', piece('trough', S.trough), *p.at(191.4, 19.3), 32, 29)
        for x in (179.0, 190.9):
            put(A, 'lamp', piece('lamp' + '_lit' * lit_, lambda: F.lamp(lit_)), *p.at(x, 22.5), F.LAMPX, F.LAMPF)
        K, V = piece_fences()
        x0, y0 = p.at(PEN[0], PEN[1])
        x1, y1 = p.at(PEN[2], PEN[3])
        for y in (y0, y1):
            for q, k in enumerate(('h_b', 'h_a', 'h_c')):
                c = K[k]
                A.append(('fence', y, c, x0 + 64 * q - 5 - (c.w in (80, 14)), y - Y.FFOOT))
            c = K['end']
            A.append(('fence', y, c, x1 - 5 - (c.w in (80, 14)), y - Y.FFOOT))
        for x in (x0, x1):
            for q, k in enumerate(('v_a', 'v_b')):
                A.append(('fence_v', y0 + 80 * (q + 1), V[k], x - 12, y0 + 80 * (q + 1) - X4.FBAY - 35))
        T_ = ((5, 224, 230),)
        B_ = (('gold', 3, 252, 276), ('green', 2, 196, 282))
    for (sd, x, y) in T_:
        put(A, 'oak', piece('oak%d' % sd, lambda: X4.oak(sd)), x, y, X4.OW // 2, X4.OH - 8)
    for (k, sd, x, y) in B_:
        put(A, 'bush', piece('bush_%s%d' % (k, sd), lambda: X4.bush(k, sd)), x, y, X4.BUW // 2, X4.BUH - 5)
    if who:
        x, y = HER[p.name]
        A.append(('her', y, CY._cv(np.asarray(Q1.her())), x - 24, y - 61))
        if lit_:
            A.append(('handlamp', y + .1, piece('handlamp', S1.handlamp), x + 9, y - 22))
    return A


_F = []


def piece_fences():
    if not _F:
        _F.append((X4.fence_across(), X4.fence_away()))
    return _F[0]


def lights(p, sky):
    a, b = HER[p.name]
    A = [(a + 14, b, 14, 58, 34, .62, {'soft': 1})]                                                                    # her own lantern: she can always be seen
    if p is GA:
        A += [(p.x0 - 76, p.y0 + 4, 104, 112, 62, .92, {'under': lambda ys, xs: (ys > p.y0 - S.GFT + 83 + S.arch(xs - p.x0 + S.GDX - S.AX)) & (np.abs(xs - p.x0 + S.GDX - S.AX) <= S.AR)})]
        A += [(p.at(96.7, 31)[0], p.at(96.7, 31)[1], 72, 40, 24, .40, {'soft': 1})]                                          # and the pump's globe, turned low
    else:                                                                                                # shut: the window, and what gets out between the doors
        A += [(p.x0 + 83, p.y0 + 6, 42, 74, 44, .74, {'soft': 1}), (p.x0, p.y0 + 2, 30, 34, 20, .50, {'soft': 1})]
        A += [(x_ + F.LAMPX, y_, 72, 92, 46, .46, {'soft': 1}) for (n, y_, c, x_, yy) in rows(p, sky, False) if n == 'lamp']
    return A


# town.py's shade and light ask for these by name; for the places before these it asks street.py
_rows, _lights = Q.rows, Q.lights
Q.rows = lambda p, sky='day', who=True: rows(p, sky, who) if p in (GA, FE) else _rows(p, sky, who)
Q.lights = lambda p, sky: lights(p, sky) if p in (GA, FE) else _lights(p, sky)
Q.UNLIT.update({'garage': ('garage', lambda: S.garage()), 'feed': ('feed', lambda: S.feed()), 'pump': ('pump', lambda: S.pump())})
Q.BURN.update({('feed', 'lamp'): .45, ('garage', 'pump'): .46})
Q.EMIT.update({'garage': S.burns_garage(), 'feed': S.burns_feed()})
Q.HOUSE.update({'garage': (18, 286), 'feed': (24, 248)})
Q.LONG.update({'garage': 40, 'feed': 44, 'towtruck': 18})
Q.FEET.update({'towtruck': 9, 'pump': 6, 'tyres': 8, 'drums': 6, 'feedcart': 6, 'dogbed': 5, 'bales': 12, 'bale': 10, 'trough': 8, 'fence_v': 12})


def ground_garage(p):
    """Route 9 coming in: grass, Hollis's gravel with two ruts out of the bay and a good deal of oil in it, the ragged edge of the tar"""
    w, h = p.w, p.h
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    rng = np.random.default_rng(91)
    e = 292 + field(w, h, 26, 92) * 9 + np.clip((np.abs(xs - 390) - 300) / 60, 0, 1) * 34                               # it narrows to a verge at either end
    ed = 366 + field(w, h, 30, 93) * 6 + field(w, h, 5, 94) * 3                                                 # the tar's edge has been breaking off for years
    hard = ys > e
    a = Q.grass(p, hard, 910)
    g = hard & (ys < ed)
    f = field(w, h, 60, 95) + .5 * field(w, h, 18, 96)
    a[g] = Y.rgb(GRV[3])
    a[g & (f > .22)] = Y.rgb(M(GRV[3], GRV[4], .55))
    a[g & (f < -.30)] = Y.rgb(M(GRV[3], GRV[2], .55))
    st = field(w, h, 34, 97)
    for _ in range(5200):                                                                                # stones: some in the light, some only their shade; fewest where wheels go
        x, y = int(rng.integers(1, w - 3)), int(rng.integers(284, 384))
        if not g[y, x] or rng.random() > .32 + .6 * (st[y, x] > .1):
            continue
        k = rng.random()
        if k < .36:
            a[y, x] = Y.rgb(GRV[2])
        elif k < .66:
            a[y, x] = Y.rgb(GRV[4])
        elif k < .90:
            a[y, x:x + 2] = Y.rgb(GRV[4])
            a[min(h - 1, y + 1), x:x + 2] = Y.rgb(GRV[2])
        else:
            a[y, x:x + 2] = Y.rgb(GRV[5])
            a[min(h - 1, y + 1), x:x + 3] = Y.rgb(GRV[1])
    for (cx, dx) in ((334, -.10), (372, -.10)):                                                                # out of the bay and away west
        c_ = cx + (ys - 300) * dx - np.clip(ys - 330, 0, None) ** 2 * .012
        k = g & (np.abs(xs - c_ + field(w, h, 9, 98) * 2) < 5.5) & (ys > 302)
        a[k & (field(w, h, 5, 99) > -.5)] = Y.rgb(M(GRV[3], GRV[2], .75))
        a[k & (np.abs(xs - c_ + field(w, h, 9, 98) * 2 - 5) < 1)] = Y.rgb(M(GRV[3], GRV[4], .8))
    for (cx, cy, rx, ry, n, sd) in ((346, 316, 13, 4, 6, 1), (604, 334, 7, 3, 3, 2)):                                       # oil: where it was drained, where one stood and dripped; no edge to it
        r = np.random.default_rng(800 + sd)
        k = np.zeros((h, w))
        for _ in range(n):
            a_, q = r.uniform(0, 6.28), r.uniform(.2, 1.1)
            k = np.maximum(k, 1 - np.hypot((xs - cx - np.cos(a_) * rx * q) / (rx * r.uniform(.3, .7)), (ys - cy - np.sin(a_) * ry * q) / (ry * r.uniform(.4, .8))))
        k += field(w, h, 3, 100 + sd) * .22
        a[g & (k > .02)] = Y.rgb(M(GRV[3], GRV[1], .45))
        a[g & (k > .38)] = Y.rgb(M(GRV[2], GRV[1], .75))
    for (x, y, n) in ((372, 322, 1), (381, 327, 2), (377, 333, 1), (390, 339, 2), (396, 347, 1), (408, 352, 1)):                    # and drips, away toward the road
        a[y, x:x + n + 1] = Y.rgb(M(GRV[2], GRV[1], .75))
    pad = (xs > 420) & (xs < 464) & (ys >= 300) & (ys < 311)                                                 # a slab at the office door
    a[pad] = Y.rgb(Q.WLK[4])
    a[pad & (ys < 302)] = Y.rgb(Q.WLK[5])
    a[pad & (ys > 308)] = Y.rgb(Q.WLK[1])
    tar = hard & (ys >= ed)
    t = field(w, h, 120, 101) * 1.6 + ndi.uniform_filter1d(field(w, h, 9, 102), 41, axis=1) * 1.2
    TA = Q.TAR
    a[tar] = Y.rgb(TA[3])
    a[tar & (t < -.3)] = Y.rgb(M(TA[3], TA[2], .4))
    wh = np.minimum(np.abs(ys - 412), np.abs(ys - 440)) + field(w, h, 60, 103) * 5 < 6
    a[tar & wh] = Y.rgb(M(TA[3], TA[4], .4))
    a[tar & (ys < ed + 1.5)] = Y.rgb(TA[5])
    a[tar & (ys >= ed + 1.5) & (ys < ed + 3)] = Y.rgb(TA[2])
    for q in range(110):
        x, y = int(rng.integers(4, w - 4)), int(rng.integers(374, h - 2))
        if tar[y, x] and not wh[y, x]:
            a[y, x:x + int(rng.integers(1, 3))] = Y.rgb(TA[5] if q % 3 else TA[1])
    for q in range(-1, 9):
        x0 = 30 + q * 104
        s = (xs >= x0) & (xs < x0 + 46) & (np.abs(ys - 476) < 1.6) & (field(w, h, 4, 104) > -.12)
        a[s] = Y.rgb('#a08848')
    for (x, y, n, s) in ((130, 384, 120, 4), (520, 392, 150, 5), (300, 402, 40, 6)):
        r = np.random.default_rng(700 + s)
        X, V = float(x), float(y)
        for q in range(n):
            if 0 <= X < w and tar[int(V), int(X)]:
                a[int(V), int(X)] = Y.rgb(TA[1])
            X, V = X + r.choice([1, 1, 0]), V + r.choice([-1, 0, 0, 1])
    Q.fringe(a, g, rng, .30)
    im = Image.fromarray(a).convert('RGBA')
    L = Q.clumps(p, ((96, 262, 300, 290, .9, 8), (570, 262, 830, 290, .9, 8), (270, 200, 300, 290, .7, 6)), hard | (np.abs(xs - 424) < 134) & (ys > 200) & (ys < 306), 920)
    weeds = Q.clumps(p, ((0, 362, 210, 370, .5, 4), (560, 362, 832, 370, .5, 4)), ~g | (np.abs(xs - 400) < 150), 921)                       # and what comes up through the gravel's far edge
    L += weeds[::2]
    L += Q.blown(((150, 372, 120, 6, 22), (640, 374, 120, 6, 26), (180, 280, 90, 22, 22), (660, 270, 90, 26, 24), (520, 330, 60, 14, 6)), 93, w, h)
    for (_, t, x, y) in sorted(L, key=lambda q: q[0]):
        Q.paste(im, t, x, y)
    return im


def ground_feed(p):
    """the end of Main Street, and the pen's earth, trodden"""
    im = Q.ground_store(p, 3000)
    a = np.asarray(im.convert('RGB')).copy()
    w, h = p.w, p.h
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    rng = np.random.default_rng(94)
    (x0, y0), (x1, y1) = p.at(PEN[0], PEN[1]), p.at(PEN[2], PEN[3])
    n = field(w, h, 14, 95) * 7 + field(w, h, 5, 96) * 3
    d = np.minimum(np.minimum(xs - x0, x1 - xs), np.minimum(ys - y0, y1 - 4 - ys)) + n
    k = d > 6
    D = X4.DR
    f = field(w, h, 44, 97) + .5 * field(w, h, 15, 98)
    a[k] = Y.rgb(M(D[2], D[1], .35))
    a[k & (f > .2)] = Y.rgb(D[2])
    a[k & (f < -.28)] = Y.rgb(D[1])
    a[k & (d < 8)] = Y.rgb(D[0])
    r = np.hypot((xs - 652) / 46, (ys - 264) / 15) + field(w, h, 10, 99) * .3                                         # mud, where they stand to drink
    a[k & (r < 1)] = Y.rgb(D[0])
    a[k & (r < .7)] = Y.rgb(M(D[0], '#4e3a30', .5))
    for _ in range(330):                                                                                 # prints, in twos
        x, y = int(rng.integers(x0, x1 - 4)), int(rng.integers(y0, y1 - 3))
        if k[y, x] and k[y, x + 3]:
            c = Y.rgb(D[0] if r[y, x] > 1 else '#4e3a30')
            a[y, x] = a[y + 1, x] = a[y, x + 2] = a[y + 1, x + 2] = c
    for _ in range(170):
        x, y = int(rng.integers(x0, x1 - 6)), int(rng.integers(y0, y1 - 3))
        if k[y, x] and k[y, x + 5]:
            a[y, x:x + int(rng.integers(2, 6))] = Y.rgb(S.HAY[int(rng.integers(2, 4))])
    Q.fringe(a, k, rng, .5)
    im = Image.fromarray(a).convert('RGBA')
    return im


def GROUND(p):
    if p.name not in Q._G:
        Q._G[p.name] = ground_garage(p) if p is GA else ground_feed(p)
    return Q._G[p.name].copy()


_ground = Q.GROUND
Q.GROUND = lambda p: GROUND(p) if p in (GA, FE) else _ground(p)
FRAMES = ((GA, 'day'), (GA, 'night'), (FE, 'day'), (FE, 'night'))


def pieces():
    """name: (piece, foot, note)"""
    a, b = (S.GDX, S.GFT), (S.FDX, S.FFT)
    return {'garage': (S.garage(), a, 'by day, the bay open'), 'garage_lit': (S.garage(True), a, "shut for the night: a lamp over the board, a light on inside, and somebody standing behind the doors"),
            'towtruck': (S.towtruck(), (92, 104), "its front up on the church's pew and two hymn boxes; Hollis's boots"), 'towtruck_alone': (S.towtruck(False), (92, 104), 'nobody under it'),
            'pump': (S.pump(), (19, 86), ''), 'pump_lit': (S.pump(True), (19, 86), 'its globe lit, turned low: from dusk'), 'tyres': (S.tyres(), (28, 41), ''), 'drums': (S.drums(), (25, 41), 'Wes sits on the red one'),
            'feed': (S.feed(), b, 'by day: a sack on the hoist, a hen on the counter'), 'feed_lit': (S.feed(True), b, 'by night, shut: a light between the doors and in the seed window, an owl on the sill of the loft'),
            'feedcart': (S.feedcart(), (30, 60), 'the two sacks that are paid for'), 'feedcart_empty': (S.feedcart(False), (30, 60), ''), 'bales': (S.bales(), (34, 44), ''), 'bale': (S.bales(1), (34, 44), ''),
            'dogbed': (S.dogbed(), (54, 39), "a dog's place by the door: his bed, his bone, his bowl full, his lead tied to the peg with the collar open"), 'dogbed_empty': (S.dogbed(False), (54, 39), 'the bowl empty'), 'trough': (S.trough(), (32, 29), '')}


def check():
    R = []

    def t(ok, s):
        R.append(bool(ok))
        print(('ok    ' if ok else 'FAIL  ') + s)
    P, P2 = pieces(), pieces()
    t(all((P[n][0].a == P2[n][0].a).all() for n in P), '%d pieces, drawn twice, the same to the pixel' % len(P))
    bad, out = [], np.array(Y.rgb(F.OUT))
    for n, (c, ft, _) in P.items():
        m = c.m
        if not (0 <= ft[0] < c.w and 0 <= ft[1] < c.h):
            bad.append(n + ' foot')
        if set(np.unique(c.a[..., 3])) - {0, 255}:
            bad.append(n + ' alpha')
        for q, e in (('top', c.a[0][m[0]]), ('left', c.a[:, 0][m[:, 0]]), ('right', c.a[:, -1][m[:, -1]]), ('foot', c.a[-1][m[-1]])):
            if len(e) and (e[:, :3] != out).any():
                bad.append(n + ' cut at the ' + q)
        e = Y.edge(m)
        e[ft[1] - 8:] = False
        s = (c.a[e][:, :3] == out).all(1).mean()
        if s < .93:
            bad.append('%s outline %.2f' % (n, s))
    t(not bad, 'feet, alpha, outlines, nothing cut off: %s' % (bad or 'all'))
    q = {n: len(np.unique(c.a[c.m][:, :3], axis=0)) for n, (c, _, _) in P.items()}
    big = {n: k for n, k in q.items() if k > (76 if n[:4] in ('gara', 'feed') and 'cart' not in n else 50 if n[:3] == 'tow' else 40)}
    t(not big, 'colours in a piece: %s %s' % (q, big and 'TOO MANY'))
    g = lambda c: c.a[..., :3] @ np.array([.299, .587, .114])
    a, f = g(P['garage'][0]), g(P['feed'][0])
    v = (a[56:84, 30:56].mean(), a[56:84, 112:130].mean())
    t(v[0] > 1.35 * v[1], "the garage's barrel turns from the light: %.0f, %.0f" % v)
    v = (f[52:70, 84:128].mean(), f[96:116, 30:52].mean(), f[52:70, 146:190].mean(), f[96:116, 222:244].mean())
    t(v[0] > v[1] > v[2] > v[3] and v[0] > 2 * v[3], "the feed shop's four slopes, no two in one light: %.0f, %.0f, %.0f, %.0f" % v)
    N = {p: np.asarray(view(p, 'night', False).convert('RGB')).astype(float) @ np.array([.299, .587, .114]) for p in (GA, FE)}
    at = lambda p, dx, dy, x0, y0, x1, y1: N[p][p.y0 - dy + y0:p.y0 - dy + y1, p.x0 - dx + x0:p.x0 - dx + x1]
    v = (at(GA, S.GDX, S.GFT, 70, 90, 84, 93).max(), at(GA, S.GDX, S.GFT, 78, 138, 94, 142).max(), at(GA, S.GDX, S.GFT, 40, 40, 110, 70).mean(), at(GA, S.GDX, S.GFT, 188, 152, 232, 174).mean())
    t(v[0] > v[1] > 3 * v[3] and v[2] < 30, 'at night by the garage: the lamp over the board %.0f, the doors\' glass %.0f, the roof over the lamp %.0f, the office %.0f' % v)
    lx, ly = FE.at(190.9, 22.5)
    v = (at(FE, S.FDX, S.FFT, 200, 194, 238, 224).max(), N[FE][ly - 84:ly - 60, lx - 8:lx + 9].max(), at(FE, S.FDX, S.FFT, 126, 133, 138, 148).mean(), at(FE, S.FDX, S.FFT, 60, 50, 200, 70).mean())
    t(v[0] > v[1] and v[2] < 60, 'at night by the feed shop: its window %.0f, the street lamp %.0f, the owl %.0f, the roof %.0f' % v)
    e = GA.pc(GA.x0 - 136, 0)[0], GA.pc(GA.x0 + 134, 0)[0]
    t(e[1] < 95 and e[0] > 85, 'the garage stands from %.1f to %.1f; the pump is at 96.7' % e)
    e = FE.pc(FE.x0 - 118, 0)[0], FE.pc(FE.x0 + 118, 0)[0]
    t(e[1] < PEN[0] and e[0] > 175, 'the feed shop stands from %.1f to %.1f; its pen begins at %d' % (*e, PEN[0]))
    step = {}
    for p_ in (GA, FE):
        W_ = np.zeros((p_.h, p_.w), bool)
        for (n, y, c, x, yy) in rows(p_, 'day', False):
            if n in ('garage', 'feed') or y < p_.y0:
                continue
            xs = np.nonzero(c.m[max(0, y - yy - 6):y - yy + 1].any(0))[0]
            W_[y - 6:y + 1, x + xs.min():x + xs.max() + 1] = True
        step[p_.name] = int(W_[p_.y0 + 2:p_.y0 + 60, p_.x0 - 13:p_.x0 + 14].sum())
    t(not any(step.values()), 'nothing stands before either door: %s' % step)
    print('%d ok, %d failed' % (sum(R), len(R) - sum(R)))
    return all(R)


BOX = {'garage': [-136, -60, 132, 0], 'garage_lit': [-136, -60, 132, 0], 'towtruck': [-88, -18, 84, 0], 'towtruck_alone': [-88, -18, 84, 0], 'pump': [-16, -8, 18, 0], 'pump_lit': [-16, -8, 18, 0], 'tyres': [-26, -12, 26, 0],
       'drums': [-22, -10, 21, 0], 'feed': [-112, -60, 112, 0], 'feed_lit': [-112, -60, 112, 0], 'feedcart': [-26, -10, 24, 0], 'feedcart_empty': [-26, -10, 24, 0], 'bales': [-31, -20, 34, 0], 'bale': [-16, -14, 18, 0], 'trough': [-28, -14, 29, 0], 'dogbed': [-22, -20, 40, 0], 'dogbed_empty': [-22, -20, 40, 0]}


def export(out):
    os.makedirs(out, exist_ok=True)
    J = {'about': "Hollis's garage and Ezra's feed shop, after round 1's fix pass: stand-ins. 1 px = 1 game px, 32 px a pace. foot = the point that stands at (x, z): the middle of the door. Places are in the valley's own paces.", 'pieces': {}, 'place': {}}
    for n, (c, ft, note) in pieces().items():
        I(c).save(os.path.join(out, n + '.png'))
        Image.fromarray(Z.moon(c, 1.0)).save(os.path.join(out, n + '_moon.png'))
        J['pieces'][n] = {'src': n + '.png', 'moon': n + '_moon.png', 'w': c.w, 'h': c.h, 'foot': list(ft), 'state': 'stand-in', **({'note': note} if note else {}), **({'box': BOX[n]} if n in BOX else {})}
    B = J['pieces']
    B['garage_lit']['light'] = {'at_px': [-77, -111], 'pool': {'at_px': [-76, 4], 'half_width_px': 112, 'half_depth_px': 62}, 'not_above_px': 90 - S.GFT, 'note': 'the lamp over the board: it must not light the barrel of the roof, only what is under its red edge. The row given is the simple way; mine follows the curve (street2_f.arch)'}
    B['feed_lit']['light'] = {'at_px': [83, -42], 'pool': {'at_px': [83, 6], 'half_width_px': 74, 'half_depth_px': 44}, 'note': 'the window is the light; the doors are shut, and only a line of it gets out between them: a second small pool at 0, 2, 34 x 20, about two thirds as strong. Both with soft edges'}
    B['pump_lit']['light'] = {'at_px': [0, -72], 'pool': {'at_px': [0, 0], 'half_width_px': 40, 'half_depth_px': 24}, 'note': 'low: under half the lamp over the board'}
    for p in (GA, FE):
        J['place'][p.name] = [[n] + p.pc(x + B[n]['foot'][0], y) for (n, y, c, x, yy) in rows(p, 'day', False) if n in B]
        GROUND(p).convert('RGB').save(os.path.join(out, 'ground_%s.png' % p.name))
    json.dump(J, open(os.path.join(out, 'street2.json'), 'w'), indent=1)
    print('%d pieces, %d files' % (len(B), len(os.listdir(out))))


def view(p, sky='day', who=True):
    return Q.grade(p, Q.compose(p, sky, who), sky, who)


def show(out):
    os.makedirs(out, exist_ok=True)
    for (p, sky) in FRAMES:
        view(p, sky).crop(p.frame).save(os.path.join(out, '%s_%s.png' % (p.name, sky)))


if __name__ == '__main__':
    if sys.argv[1] == 'show':
        show(sys.argv[2])
    elif sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    else:
        export(sys.argv[2])
