#!/usr/bin/env python3
"""street3.py: the parsonage and Brannock's forge, stood where they stand: round 1 and its fix pass. The parsonage at x 142 on Church Hill, a flagged path from her step to
the lane; the forge at x 122 below the square, on its own cinders. The shade and the light are town.py's, and so is the grass.

  python3 street3.py show <dir> | check | export <dir>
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
import street2 as M2
import street3_f as S

I, piece, put, foot, field, M = Q.I, Q.piece, Q.put, Q.foot, Q.field, Y.M
PA = Q.Place('parsonage', 832, 560, 142, -30.2, 400, 318, (90, 74, 730, 434))
FO = Q.Place('forge', 832, 560, 122, 43.0, 410, 292, (90, 66, 730, 426))
FL = Q.Place('forge_late', 832, 560, 122, 43.0, 410, 292, (90, 66, 730, 426))                  # the same ground, a night he's still at it
MINE = (PA, FO, FL)
HER = {'parsonage': (452, 384), 'forge': (404, 362), 'forge_late': (446, 370)}


def rows(p, sky='day', who=True):
    """(name, foot row, piece, canvas x, canvas y). sky: day, night"""
    lit_ = sky != 'day'
    A = []
    if p is PA:
        put(A, 'parsonage', piece('parsonage' + '_lit' * lit_, lambda: S.parsonage(lit_)), p.x0, p.y0, S.PDX, S.PFT)
        put(A, 'clothesline', piece('clothesline', S.clothesline), *p.at(135.0, -29.5), 71, 72)
        put(A, 'herbs', piece('herbs', S.herbs), p.x0 - 113, p.y0 + 42, 43, 44)
        put(A, 'barrow', piece('barrow', S.barrow), p.x0 + 106, p.y0 + 20, 41, 49)
        for x, z in ((147, -28.4), (149.9, -28.4)):
            put(A, 'lamp', piece('lamp' + '_lit' * lit_, lambda: F.lamp(lit_)), *p.at(x, z), F.LAMPX, F.LAMPF)
        T_ = ((3, 176, 212), (5, 664, 218))
        B_ = (('green', 2, 208, 268), ('gold', 1, 232, 290), ('green', 3, 596, 296), ('gold', 3, 690, 306))
    else:
        if lit_ and p is FO:
            put(A, 'forge', piece('forge_shut_lit', lambda: S.forge('night')), p.x0, p.y0, S.RDX, S.RFT)
        else:                                                                                            # the same picture by day and on a late night: only the fire is brighter for the dark
            put(A, 'forge_open', piece('forge_up', lambda: S.forge('day', 2)), p.x0, p.y0, S.RDX, S.RFT)
        put(A, 'cartwheel', piece('cartwheel', S.cartwheel), p.x0 - 152, p.y0 + 10, 28, 57)
        put(A, 'tub', piece('tub', S.tub), p.x0 + 66, p.y0 + 13, 21, 37)
        put(A, 'coal', piece('coal', S.coal), p.x0 + 178, p.y0 + 6, 39, 48)
        put(A, 'anvil', piece('anvil', S.anvil), *p.at(125.8, 44.2), 26, 43)
        put(A, 'grindstone', piece('grindstone', S.grindstone), p.x0 - 92, p.y0 + 32, 29, 49)
        T_ = ((6, 170, 212), (2, 676, 204))
        B_ = (('gold', 2, 206, 262), ('green', 3, 634, 262))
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


def lights(p, sky):
    a, b = HER[p.name]
    A = [(a + 14, b, 14, 58, 34, .62, {'soft': 1})]                                                                    # her own lantern: she can always be seen
    if p is PA:                                                                                          # the kitchen; the oven, banked; the lamps in the lane turned down
        A += [(p.x0 + 60, p.y0 + 4, 52, 92, 50, .84, {'soft': 1, 'under': p.y0 - S.PFT + 148}), (p.x0 + 116, p.y0 + 2, 26, 34, 18, .42, {'soft': 1})]
        A += [(x_ + F.LAMPX, y_, 72, 84, 42, .40, {'soft': 1}) for (n, y_, c, x_, yy) in rows(p, sky, False) if n == 'lamp']
    elif p is FO:                                                                                        # shut: what gets out between the doors
        A += [(p.x0, p.y0 + 2, 34, 48, 26, .62, {'soft': 1})]
    else:                                                                                                # and the nights it's open, the whole road has it
        up = {'soft': 1, 'under': lambda ys, xs: np.where(np.abs(xs - p.x0) < 58, np.clip((ys - p.y0 + 124) / 60, 0, 1) ** 1.6, ys > p.y0 - np.where(np.abs(xs - p.x0) < 75, 80, 74))}      # it fades up the gable, and the eaves stop it on either side
        A += [(p.x0 + 6, p.y0 + 10, 34, 178, 88, .92, up), (p.x0 + 6, p.y0 + 4, 34, 104, 54, 1.35, up)]
    return A


# town.py's shade and light ask for these by name; for the places before these it asks street2.py
_rows, _lights = Q.rows, Q.lights
Q.rows = lambda p, sky='day', who=True: rows(p, sky, who) if p in MINE else _rows(p, sky, who)
Q.lights = lambda p, sky: lights(p, sky) if p in MINE else _lights(p, sky)
Q.UNLIT.update({'parsonage': ('parsonage', lambda: S.parsonage()), 'forge': ('forge_shut', lambda: S.forge('cold')), 'forge_open': ('forge', lambda: S.forge('day', 0))})
Q.BURN.update({('parsonage', 'lamp'): .42})
Q.EMIT.update({'parsonage': S.burns_parsonage(), 'forge': S.burns_forge('night'), 'forge_open': S.burns_forge()})
Q.HOUSE.update({'parsonage': (34, 232), 'forge': (26, 268), 'forge_open': (26, 268)})
Q.LONG.update({'parsonage': 44, 'forge': 40, 'forge_open': 40, 'clothesline': 14, 'barrow': 14, 'cartwheel': 20, 'coal': 14, 'herbs': 8})
Q.FEET.update({'barrow': 6, 'anvil': 8, 'tub': 8, 'coal': 10, 'cartwheel': 5, 'grindstone': 7, 'herbs': 12, 'clothesline': 3})


def ground_parsonage(p):
    """the hill's grass, and flags from her step down to the lane"""
    w, h = p.w, p.h
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    rng = np.random.default_rng(191)
    n = field(w, h, 22, 192) * 4 + field(w, h, 6, 193) * 2
    cx = p.x0 + 26 * np.clip((ys - p.y0 - 10) / 60, 0, 1) ** 2                                                # down from the step, easing toward the lane
    a_ = (np.abs(xs - cx) < 24 + n * .6) & (ys > p.y0 - 12) & (ys < p.y0 + 78)
    b_ = (xs > p.x0 + 4) & (np.abs(ys - (p.y0 + 84 + 10 * np.sin((xs - p.x0) / 130))) < 19 + n * .7)
    lane = a_ | b_
    a = Q.grass(p, lane, 1910)
    k = Q.flags(w, h, 194, (15, 21), (22, 38))
    Q.lay(a, lane, k, Q.WLK, 195, broad=60, joint=.9, chip=.4, moss=-.10)
    jn = (k != np.roll(k, 1, 0)) | (k != np.roll(k, 1, 1))
    g = lane & (jn | np.roll(jn, 1, 0)) & (field(w, h, 9, 196) > -.05)                                             # grass has the joints
    a[g] = Y.rgb(M(Q.GR[1], Q.GR[2], .4))
    worn = (np.hypot((xs - p.x0 - 118) / 40, (ys - p.y0 - 16) / 9) + n * .05 < 1) & ~lane                              # where she wheels it in, to the oven
    a[worn] = Y.rgb(X4.DR[1])
    a[worn & (field(w, h, 5, 197) > .1)] = Y.rgb(X4.DR[0])
    Q.fringe(a, lane | worn, rng, .55)
    im = Image.fromarray(a).convert('RGBA')
    L = Q.clumps(p, ((96, 300, 236, 330, .9, 8), (540, 300, 832, 340, .8, 10), (240, 196, 300, 300, .7, 6), (96, 400, 380, 434, .6, 8)), lane | worn | (np.abs(xs - p.x0) < 142) & (ys > 200) & (ys < p.y0 + 8) | (xs > 236) & (xs < 340) & (ys > 310) & (ys < 372), 1920)
    L += Q.blown(((190, 260, 90, 22, 26), (660, 270, 90, 26, 26), (500, 404, 120, 12, 20), (380, 352, 40, 14, 6)), 193, w, h)
    for (_, t, x, y) in sorted(L, key=lambda q: q[0]):
        Q.paste(im, t, x, y)
    return im


CIN = ['#3a322f', '#4e443d', '#64574b', '#7a6b5a', '#8f7e69', '#a4937a']                  # cinders trodden into earth


def ground_forge(p):
    """his yard: earth black with ninety years of cinders at the mouth, browner as it goes; clinker, scale, a horse's shoes; the lane along the foot of it"""
    w, h = p.w, p.h
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    rng = np.random.default_rng(291)
    n = field(w, h, 26, 292) * 12 + field(w, h, 8, 293) * 5
    e = np.hypot((xs - p.x0 - 14) / 250, (ys - p.y0 - 18) / 62)
    yard_ = (e + n * .012 < 1) & (ys > p.y0 - 24)
    lane = np.abs(ys - (p.y0 + 118 + 8 * np.sin(xs / 140))) < 24 + n * .5
    k = yard_ | lane | (np.abs(xs - p.x0 - 10 - (ys - p.y0) * .2) < 60 + n) & (ys > p.y0 + 30) & (ys < p.y0 + 110)
    a = Q.grass(p, k, 2910)
    D = X4.DR
    q = np.hypot((xs - p.x0) / 150, (ys - p.y0 + 4) / 52) + n * .010                                             # how far from the mouth
    f = field(w, h, 48, 294) + .5 * field(w, h, 17, 295)
    a[k] = Y.rgb(M(D[1], D[2], .5))
    a[k & (f > .30)] = Y.rgb(M(D[1], D[2], .72))
    a[k & (f < -.3)] = Y.rgb(M(D[1], D[2], .30))
    q += field(w, h, 13, 296) * .16 + field(w, h, 4, 297) * .13 + field(w, h, 2, 298) * .10                      # and no line where one stops and the other starts: it's walked out on boots
    for (lim, c) in ((1.30, M(CIN[4], D[1], .45)), (.86, M(CIN[3], CIN[2], .35)), (.40, M(CIN[2], CIN[1], .4))):
        a[k & (q < lim)] = Y.rgb(c)
    for _ in range(2100):                                                                                # clinker and scale, thick by the mouth
        x, y = int(rng.integers(2, w - 4)), int(rng.integers(p.y0 - 10, p.y0 + 100))
        if not k[y, x] or rng.random() > np.exp(-q[y, x] * 1.5) * 1.5:
            continue
        z = rng.random()
        if z < .5:
            a[y, x:x + 2] = Y.rgb(CIN[0])
        elif z < .85:
            a[y, x:x + 2] = Y.rgb(CIN[4])
            a[y + 1, x:x + 2] = Y.rgb(CIN[1])
        else:
            a[y, x] = Y.rgb('#8a5a3c')
    for (cx, s_) in ((p.x0 - 30, -1), (p.x0 + 34, 1)):                                                         # a cart's two ruts, in and out
        r = k & (np.abs(xs - cx - s_ * 4 - (ys - p.y0) * .14 - n * .2) < 2.4) & (ys > p.y0 + 34) & (ys < p.y0 + 116)
        a[r & (field(w, h, 5, 299 + s_) > -.35)] = Y.rgb(M(D[1], CIN[4], .5))
    Q.fringe(a, k, rng, .45)
    im = Image.fromarray(a).convert('RGBA')
    L = Q.clumps(p, ((96, 262, 262, 292, .9, 8), (560, 258, 832, 292, .9, 8), (96, 340, 240, 372, .7, 8), (560, 350, 832, 380, .7, 8)), k | (np.abs(xs - p.x0) < 134) & (ys > 180) & (ys < p.y0 + 6), 2920)
    L += Q.blown(((170, 256, 90, 22, 24), (680, 254, 90, 24, 24), (240, 408, 130, 10, 16), (610, 400, 120, 12, 18)), 293, w, h)
    for (_, t, x, y) in sorted(L, key=lambda r: r[0]):
        Q.paste(im, t, x, y)
    return im


def GROUND(p):
    n = 'forge' if p is FL else p.name
    if n not in Q._G:
        Q._G[n] = ground_parsonage(p) if p is PA else ground_forge(p)
    return Q._G[n].copy()


_ground = Q.GROUND
Q.GROUND = lambda p: GROUND(p) if p in MINE else _ground(p)
FRAMES = ((PA, 'day'), (PA, 'night'), (FO, 'day'), (FO, 'night'), (FL, 'night'))
frame_name = lambda p, sky: 'forge_late' if p is FL else '%s_%s' % (p.name, sky)


def pieces():
    """name: (piece, foot, note)"""
    a, b = (S.PDX, S.PFT), (S.RDX, S.RFT)
    over = ' Lay it over the house at the same foot'
    HOT = 'only the fire of the coals picture of the same name: draw it again after the dark is laid over the house, so it stays bright. By day it is not needed'
    return {'parsonage': (S.parsonage(), a, "by day: hymn books and his hat on the bench, Sunday's hymns on the board, a plate by itself under a red checked cloth, a pie on the sill"),
            'parsonage_front': (S.parsonage_front(), a, 'what goes before somebody standing on the porch.' + over),
            'parsonage_lit': (S.parsonage(True), a, 'by night: the kitchen lit, the oven banked, the plate set out on the step; upstairs, a curtain held back'),
            'parsonage_lit_front': (S.parsonage_front(True), a, 'the same, for parsonage_lit'),
            'forge': (S.forge('day', 0), b, 'open, both doors back, the coals black. He is his own sprite: he stands at the hearth with his back to you'),
            'forge_coals_low': (S.coals(1), b, 'the fire banked: the coals orange, and what they light.' + over), 'forge_coals_up': (S.coals(2), b, 'the fire up: his working day.' + over),
            'forge_coals_blown': (S.coals(3), b, 'while the bellows are on it.' + over),
            'forge_fire_low': (S.fire_only(1), b, HOT), 'forge_fire_up': (S.fire_only(2), b, HOT), 'forge_fire_blown': (S.fire_only(3), b, HOT), 'forge_shut_fire': (S.fire_only(1, 'night'), b, HOT),
            'forge_shut': (S.forge('night', 0), b, 'shut for the night, nothing showing'), 'forge_shut_glow': (S.coals(1, 'night'), b, 'the banked fire, between the doors and through the cracks.' + over),
            'clothesline': (S.clothesline(), (71, 72), "tea towels, her apron, his black coat"), 'barrow': (S.barrow(), (41, 49), 'the six pumpkins, once you have brought them'), 'barrow_empty': (S.barrow(False), (41, 49), ''),
            'herbs': (S.herbs(), (43, 44), 'brick to the front now, and it stands: no longer flat'), 'anvil': (S.anvil(), (26, 43), ''), 'tub': (S.tub(), (21, 37), 'the slack tub'), 'coal': (S.coal(), (39, 48), ''),
            'cartwheel': (S.cartwheel(), (28, 57), ''), 'grindstone': (S.grindstone(), (29, 49), '')}


BIG = ('parsonage', 'parsonage_front', 'parsonage_lit', 'parsonage_lit_front', 'forge', 'forge_shut')
OVER = {'parsonage_front': 'parsonage', 'parsonage_lit_front': 'parsonage_lit', 'forge_coals_low': 'forge', 'forge_coals_up': 'forge', 'forge_coals_blown': 'forge', 'forge_shut_glow': 'forge_shut', 'forge_fire_low': 'forge', 'forge_fire_up': 'forge', 'forge_fire_blown': 'forge', 'forge_shut_fire': 'forge_shut'}          # layers, and what they lie on
GLOW = [n for n in OVER if 'front' not in n]


def check():
    R = []

    def t(ok, s):
        R.append(bool(ok))
        print(('ok    ' if ok else 'FAIL  ') + s)
    P = pieces()
    S._FG.clear()
    P2 = pieces()
    t(all((P[n][0].a == P2[n][0].a).all() for n in P), '%d pieces, drawn twice, the same to the pixel' % len(P))
    bad, out = [], np.array(Y.rgb(F.OUT))
    for n, (c, ft, _) in P.items():
        if n in OVER:
            continue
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
        if s < (.80 if n == 'clothesline' else .93):                                                  # a rope and pegs have no line round them
            bad.append('%s outline %.2f' % (n, s))
    t(not bad, 'feet, alpha, outlines, nothing cut off: %s' % (bad or 'all'))
    ok = True
    for n, o in OVER.items():
        a, b = P[n][0], P[o][0]
        ok &= a.w == b.w and a.h == b.h and P[n][1] == P[o][1] and a.m.any() and not (a.m & ~b.m).any()
        if n not in GLOW:
            ok &= (a.a[a.m] == b.a[a.m]).all()
    a = S.forge('day', 0)
    a.over(P['forge_coals_up'][0])
    ok &= (a.a == S.forge('day', 2).a).all()
    t(ok, 'the layers: the same canvas and foot as the house, inside its outline; the porch front is the house to the pixel; coals over the cold forge make the lit one')
    q = {n: len(np.unique(c.a[c.m][:, :3], axis=0)) for n, (c, _, _) in P.items()}
    big = {n: k for n, k in q.items() if k > (76 if n in BIG else 40)}
    t(not big, 'colours in a piece: %s %s' % (q, big and 'TOO MANY'))
    g = lambda c: c.a[..., :3] @ np.array([.299, .587, .114])
    a, f, u = g(P['parsonage'][0]), g(P['forge'][0]), g(S.forge('day', 2))
    k = S.rect(S.PW, S.PH, 40, 52, 78, 88), S.rect(S.PW, S.PH, 160, 64, 172, 76), S.rect(S.PW, S.PH, 110, 88, 116, 102), S.rect(S.PW, S.PH, 102, 164, 112, 196)
    v = [a[q].mean() for q in k]
    t(v[0] > 1.15 * v[1] and v[2] > 1.25 * v[3], "the parsonage: the roof in the light %.0f, in the gable's shade %.0f; the wall in the light %.0f, under the porch %.0f" % tuple(v))
    h_ = S.rect(S.RW, S.RH, 141, 142, 170, 158)
    v = (f[70:102, 197:205].mean(), f[70:102, 240:247].mean()) + tuple(g(S.forge('day', q))[h_].mean() for q in range(4))
    t(v[0] > 1.5 * v[1] and v[3] > 1.3 * v[2] and v[4] > 1.3 * v[3] and v[5] > 1.2 * v[4], "the forge: its chimney's light side %.0f, its dark side %.0f; the hearth cold %.0f, banked %.0f, up %.0f, blown %.0f" % v)
    N = {p: np.asarray(view(p, 'night', False).convert('RGB')).astype(float) @ np.array([.299, .587, .114]) for p in MINE}
    at = lambda p, dx, dy, x0, y0, x1, y1: N[p][p.y0 - dy + y0:p.y0 - dy + y1, p.x0 - dx + x0:p.x0 - dx + x1]
    lx, ly = PA.at(147, -28.4)
    v = (at(PA, S.PDX, S.PFT, 176, 157, 208, 181).mean(), N[PA][ly - 84:ly - 60, lx - 8:lx + 9].mean(), at(PA, S.PDX, S.PFT, 59, 159, 81, 180).mean(), at(PA, S.PDX, S.PFT, 70, 46, 200, 90).mean())
    t(v[0] > 1.5 * v[1] and v[2] < 40 and v[3] < 40, "at night by the parsonage: the kitchen %.0f, the lamp in the lane %.0f, the study %.0f, the roof %.0f" % v)
    v = tuple(at(p, S.RDX, S.RFT, 98, 118, 178, 198).mean() for p in (FO, FL)) + (at(FL, S.RDX, S.RFT, 40, 72, 70, 110).mean(),)
    t(v[1] > 1.8 * v[0] and v[2] < 30, 'at night by the forge: the mouth shut %.0f, open %.0f; the roof over it %.0f' % v)
    e = PA.pc(PA.x0 - 108, 0)[0], PA.pc(PA.x0 + 138, 0)[0]
    t(e[0] > 138.2 and e[1] < 146.6, 'the parsonage stands from %.1f to %.1f: the hedge is at 137.6, the lamp at 147' % e)
    e = FO.pc(FO.x0 - 118, 0)[0], FO.pc(FO.x0 + 136, 0)[0]
    t(e[0] > 118 and e[1] < 126.6, 'the forge stands from %.1f to %.1f; the anvil is before it at 125.8, 44.2' % e)
    step = {}
    for p_ in (PA, FO):
        W_ = np.zeros((p_.h, p_.w), bool)
        for (n, y, c, x, yy) in rows(p_, 'day', False):
            if n in ('parsonage', 'forge', 'forge_open') or y < p_.y0:
                continue
            xs = np.nonzero(c.m[max(0, y - yy - 6):y - yy + 1].any(0))[0]
            W_[y - 6:y + 1, x + xs.min():x + xs.max() + 1] = True
        step[p_.name] = int(W_[p_.y0 + 2:p_.y0 + 60, p_.x0 - 20:p_.x0 + 21].sum())
    t(not any(step.values()), 'nothing stands before either door: %s' % step)
    print('%d ok, %d failed' % (sum(R), len(R) - sum(R)))
    return all(R)


BOX = {'parsonage': [-98, -60, 135, -14], 'parsonage_lit': [-98, -60, 135, -14], 'forge': [-112, -60, 130, 0], 'forge_shut': [-112, -60, 130, 0], 'clothesline': [-66, -4, 64, 0], 'barrow': [-34, -12, 18, 0],
       'barrow_empty': [-34, -12, 18, 0], 'herbs': [-39, -12, 37, 0], 'anvil': [-13, -10, 13, 0], 'tub': [-16, -10, 16, 0], 'coal': [-35, -14, 34, 0], 'cartwheel': [-24, -8, 28, 0], 'grindstone': [-24, -10, 24, 0]}


def export(out):
    os.makedirs(out, exist_ok=True)
    J = {'about': "the parsonage and Brannock's forge, after round 1's fix pass: the parsonage has passed, the forge is a stand-in. 1 px = 1 game px, 32 px a pace. foot = the point that stands at (x, z): the middle of the steps' foot, the middle of the forge's mouth. Places are in the valley's own paces.", 'pieces': {}, 'place': {}}
    P_ = pieces()
    for n, (c, ft, note) in P_.items():
        I(c).save(os.path.join(out, n + '.png'))
        if n not in OVER:
            Image.fromarray(Z.moon(c, 1.0)).save(os.path.join(out, n + '_moon.png'))
        J['pieces'][n] = {'src': n + '.png', **({} if n in OVER else {'moon': n + '_moon.png'}), 'w': c.w, 'h': c.h, 'foot': list(ft), 'state': 'passed' if n.startswith('parsonage') else 'stand-in', **({'note': note} if note else {}), **({'box': BOX[n]} if n in BOX else {})}
    B = J['pieces']
    for n in P_:
        if n.startswith(('parsonage', 'forge')):
            B[n]['fade_group'] = n.split('_')[0]
        if n in OVER:
            B[n]['over'] = OVER[n]
        if n in GLOW:
            B[n]['burns'] = 'fire' in n
    J['fade'] = "everything of one fade_group is one building: porch, oven chimney, sign, slate and boards are all in its one picture. Layers repeat pixels of the house under them, so draw the group to one canvas first and fade that; fading each layer by itself would leave the porch and the fire showing at 75%"
    B['parsonage']['porch'] = {'floor_px': [34 - S.PDX, S.DK0 - S.PFT, 232 - S.PDX, S.DKF - S.PFT], 'steps_px': [110 - S.PDX, S.DKF - S.PFT, 154 - S.PDX, 0], 'door_px': [115 - S.PDX, S.WL0 - S.PFT, 149 - S.PDX, S.WL0 - S.PFT], 'posts_x_px': [x - S.PDX for x in (44, 98, 166, 220)],
                               'note': "somebody on the porch stands between the wall (row 200 of the picture) and the floor's front edge (row 208); the posts, the beam and everything over it go before them"}
    B['parsonage_lit']['light'] = {'at_px': [60, -53], 'pool': {'at_px': [60, 4], 'half_width_px': 92, 'half_depth_px': 50}, 'not_above_px': 148 - S.PFT, 'note': "the kitchen, soft-edged, and the porch roof stops it; and the oven's door, low: 116, 2, 34 x 18, half as strong"}
    B['forge_shut']['light'] = {'at_px': [0, -34], 'pool': {'at_px': [0, 2], 'half_width_px': 48, 'half_depth_px': 26}, 'note': 'soft, what gets out between the doors'}
    B['forge']['leaves_px'] = {'left': [-73, 0, -50, 8], 'right': [50, 0, 73, 8], 'note': 'the open doors swing out this far past the foot line; nobody walks through them'}
    B['forge']['light'] = {'at_px': [6, -34], 'pool': {'at_px': [6, 10], 'half_width_px': 178, 'half_depth_px': 88}, 'not_above_px': -76, 'note': "with forge_coals_up over it. Soft-edged, and it should breathe with the bellows: about .6 of it for low, 1.2 for blown. The same picture serves the nights the story has him at it (chapters 4, 7, 8, 10, 11)"}
    for p in (PA, FO):
        J['place'][p.name] = [[n] + p.pc(x + B[n]['foot'][0], y) for (n, y, c, x, yy) in ((r[0].replace('_open', ''),) + tuple(r[1:]) for r in rows(p, 'day', False)) if n in B]
        GROUND(p).convert('RGB').save(os.path.join(out, 'ground_%s.png' % p.name))
    json.dump(J, open(os.path.join(out, 'street3.json'), 'w'), indent=1)
    print('%d pieces, %d files' % (len(B), len(os.listdir(out))))


def view(p, sky='day', who=True):
    return Q.grade(p, Q.compose(p, sky, who), sky, who)


def show(out):
    os.makedirs(out, exist_ok=True)
    for (p, sky) in FRAMES:
        view(p, sky).crop(p.frame).save(os.path.join(out, frame_name(p, sky) + '.png'))


if __name__ == '__main__':
    if sys.argv[1] == 'show':
        show(sys.argv[2])
    elif sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    else:
        export(sys.argv[2])
