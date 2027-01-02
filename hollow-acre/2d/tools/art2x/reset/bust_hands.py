#!/usr/bin/env python3
"""bust_hands.py: THE MEN'S HANDS for the talk-box busts, drawn once and used by all eight (after four critics: "pegs, combs, mittens, stumps").

A hand here is built the way it is made: a back that narrows to the wrist, four fingers of four lengths with their joints typed one by one, a thumb
that comes out of the ball of the hand and lies over what is held. Every piece of a finger is a plane of its own: what faces up and left is lit, what
turns under is dark; the knuckles are lit, a dark line lies between two fingers.

  put(f, pose, side, at, deg, k, name, on, cut, ...)   draws the hand and gives back a function that draws what must lie OVER the thing he holds
Poses (typed for the arm on the left of the picture: the wrist at (0, 0), the fingers to the right, the thumb above; side = 1 turns it over):
  grip   a fist round an upright stick, the thumb across it         hook   the same round a strap, the thumb behind it
  bar    closed over a bar that lies across, the thumb round it      rim    resting on a rim, the fingers hanging over it
  flat   laid flat                                                   lay    laid round something: the last joints go down over it
  under  under a book's edge, seen from the side of the forefinger, the thumb up in front
  pinch  thumb and forefinger hold something thin, the others are curled
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_men import CH, CW, oval, spline  # noqa: E402
import bust_lit as L  # noqa: E402

LX, LY, LZ = L.LIGHT
DEEP, RICH = 0.25, 1.35                                       # hands are browner than faces and run through more tones

# back: outline. digits, from the one furthest back to the one in front: (joints, half widths at the joints, how each piece is turned: + to the light, - under)
# thumb: the same. knuck: where the bones of the hand stand up. nail: (which digit, how wide)
POSES = {
    'grip': dict(
        back=[(-4, -4.8), (1, -5.4), (6, -8.2), (11, -10.2), (15, -8.4), (16, -2.4), (15, 3.0), (12, 7.4), (6, 7.8), (1, 5.4), (-4, 4.8)],
        digits=[([(10.4, 5.6), (16.2, 7.2), (18.0, 9.6)], (2.6, 2.7, 2.2), (-0.7, -1.9)), ([(12.6, 1.8), (20.0, 2.6), (21.8, 5.4)], (2.8, 3.0, 2.4), (-0.2, -1.8)),
                ([(13.2, -2.6), (21.6, -2.6), (23.6, 0.4)], (2.9, 3.1, 2.5), (0.1, -1.6)), ([(12.0, -7.0), (19.8, -7.6), (21.8, -4.6)], (2.9, 3.0, 2.4), (0.3, -1.3))],
        thumb=([(2.0, -3.6), (8.4, -10.0), (15.0, -12.8), (21.4, -12.0)], (3.2, 3.2, 3.0, 2.3), (-0.4, 0.2, 0.3)), nail=0.15,
        web=[(9, -8), (19, -9), (22, 1), (18, 7), (10, 6)],
        knuck=[(12.2, -6.8), (13.8, -2.6), (13.0, 1.8), (10.8, 5.2)], bones=[[(3, -0.6), (7, -2.4), (11, -4.4)], [(3, 1.8), (7.4, 1.4), (11.4, 0.2)]]),
    'bar': dict(
        back=[(-4, -4.8), (0.6, -6.4), (6, -9.8), (12, -12.4), (18, -12.8), (23.4, -10.6), (25.4, -6), (24.4, -1.4), (16, 0.6), (8, 2.4), (2, 5.2), (-4, 5.0)],
        digits=[([(6.8, -3.4), (6.0, 4.0), (8.2, 7.4)], (2.6, 2.7, 2.2), (-0.1, -1.6)), ([(11.8, -5.8), (11.2, 5.2), (13.0, 9.0)], (2.8, 3.0, 2.4), (0.1, -1.6)),
                ([(16.6, -7.0), (16.6, 6.2), (18.0, 10.2)], (2.9, 3.1, 2.4), (0.2, -1.6)), ([(21.4, -6.2), (22.0, 4.6), (22.6, 8.6)], (2.9, 3.0, 2.3), (0.0, -1.7))],
        thumb=([(20.6, -6.8), (27.8, -6.0), (30.8, -0.6), (28.8, 4.8)], (3.0, 3.2, 3.1, 2.4), (0.0, -0.4, -0.6)), nail=0.0,
        web=[(4, -4), (22, -7), (22, 4), (16, 6), (6, 4)],
        knuck=[(6.4, -3.6), (11.6, -6.2), (16.6, -7.4), (21.4, -6.8)], bones=[[(3, -2.0), (7, -5.6), (10.6, -8.0)], [(5, -5.4), (10, -8.8), (15, -10.2)]]),
    'rim': dict(
        back=[(-4, -5.0), (0.6, -6.8), (6, -9.4), (12, -11.6), (18, -11.8), (23.4, -9.6), (25.4, -5), (24.4, -0.6), (16, 1.0), (8, 2.6), (2, 5.0), (-4, 4.8)],
        digits=[([(6.8, -2.4), (5.8, 4.6), (6.2, 8.8)], (2.6, 2.6, 2.1), (-0.1, -0.9)), ([(11.8, -4.6), (11.0, 6.0), (11.8, 11.6)], (2.8, 2.9, 2.3), (0.1, -0.8)),
                ([(16.6, -5.6), (16.4, 6.4), (17.4, 12.8)], (2.9, 3.0, 2.4), (0.2, -0.8)), ([(21.4, -5.0), (22.4, 5.0), (23.6, 10.6)], (2.9, 2.9, 2.3), (0.0, -0.9))],
        thumb=([(20.0, -6.6), (27.0, -5.4), (31.8, -2.4), (34.8, 0.6)], (3.0, 3.1, 2.9, 2.3), (0.0, 0.1, -0.1)), nail=0.3, nails=(1, 2, 3),
        web=[(5, -3), (22, -6), (22, 4), (16, 5), (6, 4)],
        knuck=[(6.6, -2.8), (11.6, -5.0), (16.6, -6.0), (21.4, -5.4)], bones=[[(3, -2.0), (7, -5.0), (10.6, -7.2)], [(5, -5.2), (10, -8.2), (15, -9.2)]]),
    'flat': dict(
        back=[(-4, -4.8), (2, -5.6), (8, -8.4), (13.4, -9.4), (17.4, -7.2), (18.4, -1.6), (17, 4.0), (13, 8.2), (6, 7.8), (1, 5.4), (-4, 4.8)],
        digits=[([(11.6, 5.6), (18.4, 7.6), (23.4, 10.2)], (2.6, 2.5, 2.0), (-0.5, -0.9)), ([(14.2, 1.8), (22.8, 3.6), (28.6, 6.4)], (2.9, 2.8, 2.2), (-0.2, -0.6)),
                ([(15.2, -2.6), (24.6, -1.4), (31.0, 1.6)], (3.0, 2.9, 2.3), (0.1, -0.4)), ([(13.8, -6.6), (22.6, -7.0), (29.0, -4.8)], (3.0, 2.9, 2.3), (0.3, -0.2))],
        thumb=([(2.0, -3.4), (8.0, -10.0), (14.0, -13.8), (19.4, -15.4)], (3.2, 3.3, 3.0, 2.3), (-0.4, 0.1, 0.2)), nail=0.2, nails=(1, 2, 3),
        web=[(10, -7), (20, -8), (24, 0), (18, 8), (10, 6)],
        knuck=[(13.6, -6.8), (15.4, -2.6), (14.4, 1.8), (11.8, 5.6)], bones=[[(3, -0.6), (7.6, -2.6), (12, -4.4)], [(3, 1.6), (8, 1.2), (12.6, 0)]]),
    'lay': dict(
        back=[(-4, -4.8), (2, -5.6), (8, -8.4), (13.4, -9.4), (17.4, -7.2), (18.4, -1.6), (17, 4.0), (13, 8.2), (6, 7.8), (1, 5.4), (-4, 4.8)],
        digits=[([(11.6, 5.8), (17.6, 8.4), (19.0, 12.6)], (2.6, 2.7, 2.1), (-0.6, -1.6)), ([(14.2, 2.0), (22.4, 4.2), (24.6, 9.8)], (2.9, 3.0, 2.3), (-0.2, -1.4)),
                ([(15.2, -2.4), (25.0, -1.0), (28.4, 5.4)], (3.0, 3.1, 2.4), (0.1, -1.2)), ([(13.8, -6.8), (23.6, -6.6), (28.2, -1.0)], (3.0, 3.1, 2.4), (0.3, -0.8))],
        thumb=([(2.0, -3.4), (8.4, -10.0), (15.0, -13.2), (21.0, -13.0)], (3.2, 3.3, 3.0, 2.3), (-0.4, 0.1, 0.2)), nail=0.2, nails=(1, 2, 3),
        web=[(10, -7), (22, -8), (26, 3), (18, 9), (10, 6)],
        knuck=[(13.6, -6.8), (15.4, -2.6), (14.4, 1.8), (11.8, 5.6)], bones=[[(3, -0.6), (7.6, -2.6), (12, -4.4)], [(3, 1.6), (8, 1.2), (12.6, 0)]]),
    'under': dict(
        back=[(-4, -4.8), (2, -5.0), (8, -3.6), (13, -1.4), (15, 3), (14, 8.4), (9, 10.2), (3, 8.0), (-4, 5.0)],
        digits=[([(8.6, 7.8), (16.6, 11.8), (23.0, 10.8)], (2.6, 2.7, 2.1), (-1.2, -1.5)), ([(10.6, 5.6), (20.2, 8.4), (27.6, 6.4)], (2.8, 2.8, 2.2), (-0.7, -1.0)), ([(11.4, 1.8), (20.0, 3.8), (26.6, 2.4), (30.4, -0.8)], (3.0, 3.0, 2.8, 2.2), (-0.1, 0.0, 0.1))],
        thumb=([(3.0, -1.6), (8.8, -6.0), (13.4, -10.0), (15.8, -14.6)], (3.2, 3.4, 3.2, 2.5), (-0.2, 0.2, 0.3)), nail=0.1, nails=(),
        web=[(6, -3), (14, -4), (22, -1), (23, 9), (12, 10)],
        knuck=[(12.0, 1.0)], bones=[]),
    'pinch': dict(
        back=[(-4, -5.0), (2, -6.2), (8, -9.0), (13, -9.6), (16, -6.0), (15.4, 0.8), (13, 6.4), (8, 8.2), (2, 6.2), (-4, 5.0)],
        digits=[([(9.6, 5.6), (15.6, 8.8), (14.4, 13.0)], (2.5, 2.6, 2.0), (-0.7, -1.7)), ([(12.4, 2.0), (20.0, 4.6), (19.2, 9.8)], (2.7, 2.9, 2.2), (-0.3, -1.6)),
                ([(13.6, -2.2), (22.6, -0.6), (23.0, 5.0)], (2.9, 3.0, 2.3), (0.0, -1.4)), ([(12.8, -6.2), (21.6, -6.6), (27.2, -3.4)], (2.9, 3.0, 2.2), (0.2, -0.6))],
        thumb=([(2.4, -4.0), (9.0, -11.0), (17.0, -13.0), (24.4, -9.4)], (3.2, 3.3, 3.1, 2.3), (-0.4, 0.2, 0.0)), nail=0.2, nails=(),
        web=[(9, -9), (20, -10), (23, 2), (18, 9), (10, 7)],
        knuck=[(12.8, -6.4), (13.8, -2.2), (12.8, 1.8), (10.4, 5.4)], bones=[[(3, -0.6), (7, -2.4), (11, -4.4)], [(3, 1.8), (7.4, 1.4), (11.4, 0.2)]]),
}
POSES['hook'] = dict(POSES['grip'], thumb=([(3.0, -3.6), (9.6, -9.0), (16.0, -11.6), (24.4, -12.4)], (3.2, 3.2, 3.0, 2.4), (-0.4, 0.0, 0.1)))
for _p in ('flat', 'lay', 'rim'):                              # no claws: a tenth shorter, a little thicker
    POSES[_p]['digits'] = [([(q[0][0] + (x - q[0][0]) * 0.88, q[0][1] + (y - q[0][1]) * 0.88) for x, y in q], tuple(v * 1.07 + (0.15 if i else 0) for i, v in enumerate(w)), t) for q, w, t in POSES[_p]['digits']]
# the fingers are behind what he holds, the thumb lies on it
POSES['brim'] = dict(POSES['under'], thumb=([(2.4, -2.6), (9.6, -5.8), (17.0, -6.0), (23.0, -2.8)], (3.2, 3.4, 3.2, 2.5), (-0.3, 0.2, 0.2)), nail=0.2)


def _place(side, at, deg, k):
    a = math.radians(deg)
    c, s = math.cos(a) * k, math.sin(a) * k
    return lambda q: [(at[0] - side * (c * x - s * y), at[1] + s * x + c * y) for x, y in q]


def digit(f, name, pts, w, turn, skin, group, inner, lower=0.0, cast=(), cast_on=None, avoid=None, gain=None):
    """one finger: pieces between typed joints, a little thinner between them than at the joints; lit across its round, each piece by the way it is turned"""
    P = [np.array(p) for p in f._o(pts)]
    n = 4
    ys, xs = np.mgrid[0:CH * n, 0:CW * n]
    X, Y = (xs + 0.5) / n, (ys + 0.5) / n

    def rnd(X, Y):
        best = np.full(X.shape, 1e9)
        nx, ny, t_, wd = np.zeros(X.shape), np.zeros(X.shape), np.zeros(X.shape), np.ones(X.shape)
        for i, (a, b) in enumerate(zip(P, P[1:])):
            v = b - a
            l2 = float(v @ v) or 1.0
            t = np.clip(((X - a[0]) * v[0] + (Y - a[1]) * v[1]) / l2, 0, 1)
            dx, dy = X - a[0] - t * v[0], Y - a[1] - t * v[1]
            r = (w[i] + (w[i + 1] - w[i]) * t) * (1 - 0.09 * np.sin(np.pi * t))
            q = np.hypot(dx, dy) / r
            m = q < best
            best = np.where(m, q, best)
            nx, ny, t_, wd = np.where(m, dx / r, nx), np.where(m, dy / r, ny), np.where(m, i + t, t_), np.where(m, r, wd)
        return best, nx, ny, t_
    m = (rnd(X, Y)[0] <= 1.0).reshape(CH, n, CW, n).mean((1, 3)) >= 0.5
    if avoid:
        m &= ~f.where(avoid)
    q, nx, ny, t = rnd(f.X, f.Y)
    z = np.sqrt(np.clip(1 - 0.9 * np.clip(q, 0, 1) ** 2, 0, 1))
    v = 1.15 * (nx * LX + ny * LY) + z * LZ
    k = len(turn)
    tv = np.interp(t, [i + 0.5 for i in range(k)], turn) if k > 1 else turn[0]
    # a joint is a corner, not a bend: the change happens in the last third of a piece
    i = np.clip(t.astype(int), 0, k - 1)
    u = np.clip(t - i, 0, 1)
    tu = np.array(turn, float)
    nxt = tu[np.clip(i + 1, 0, k - 1)]
    tv = tu[i] + (nxt - tu[i]) * np.clip((u - 0.72) / 0.28, 0, 1) * 0.5
    prv = tu[np.clip(i - 1, 0, k - 1)]
    tv = np.where(u < 0.2, tv + (prv - tu[i]) * 0.5 * (1 - u / 0.2), tv)
    tone = f.mid[skin] - DEEP + (gain or f.gain.get(skin, 3.0) * RICH) * (v - LZ) + tv
    f._put(name, m, skin, tone, group, cast, cast_on, lower, inner)
    return m


def nail(f, name, pts, w, off, r):
    """a nail: a small pale shield at the end of the last piece, a soft line at its root. off: how far it lies toward the light"""
    (a, b), (x, y) = pts[-2], pts[-1]
    l = math.hypot(x - a, y - b) or 1.0
    u = ((x - a) / l, (y - b) / l)
    m = (-u[1], u[0]) if -u[1] * LX + u[0] * LY > 0 else (u[1], -u[0])
    c = (x + u[0] * w * 0.05 + m[0] * w * off, y + u[1] * w * 0.05 + m[1] * w * off)
    rot = math.degrees(math.atan2(u[1], u[0]))
    f.glow(name, (c[0] - u[0] * w * 0.95, c[1] - u[1] * w * 0.95), w * 0.55, w * 0.9, -0.9, rot)
    f.glow(name, c, w * 0.95, w * 0.75, 1.3, rot)


def put(f, pose, side, at, deg=0.0, k=1.0, name=None, on=None, lower=0.0, skin='skin', cut=None, thumb=True, nails=True, fat=1.0, show=None, behind=None, child=False):
    """fat: how thick his fingers are; show: which digits are seen (0 the little finger, 3 the forefinger), None: all; behind: the thumb goes behind these; child: small, round, smooth"""
    if child:
        fat = fat * 1.1
    d = POSES[pose]
    n = name or ('handN' if side < 0 else 'handF')
    P = _place(side, at, deg, k)
    r, on = f.ramps[skin], list(on or [])
    cut = cut or r[0]
    cst = ((0, 1, 1.4), (1, 2, 0.8))

    def back():
        f.form(n, spline(P(d['back'])), skin, k=0.6, lower=lower + DEEP, inner=cut, cast=cst, cast_on=on, gain=f.gain.get(skin, 3.0) * RICH)
        q = d['back']                                          # the side away from the light, and where it comes out of the sleeve
        lo = max(p[1] for p in q)
        f.plane(n, P([(-5, lo * 0.35), (4, lo * 0.5), (12, lo * 0.62), (14, lo + 3), (-5, lo + 3)]), -0.8, 0.7)
        for q in () if child else d.get('bones', []):
            f.fold(n, P(q), w=1.8, d=0.7, lip=0.5, ends=(0.2, 0.3))

    def fingers():
        N = len(d['digits'])
        if d.get('web'):                                       # the inside of the hand between them, in the dark
            f.form(n + '.w', spline(P(d['web'])), skin, k=0.2, lower=lower + 2.0, group=n, inner=cut, )
            f.form(n, spline(P(d['back'])), skin, k=0.6, lower=lower + DEEP, inner=cut, gain=f.gain.get(skin, 3.0) * RICH)
        for i, (q, w, t) in enumerate(d['digits']):
            if show is not None and i not in show:
                continue
            digit(f, '%s.f%d' % (n, i), P(q), [v * k * fat for v in w], t, skin, '%sf%d' % (n, i), cut, lower, ((0, 1, 0.7), (1, 1, 0.5)), ['%s.f%d' % (n, j) for j in range(i)] + on)
            (x, y), (u, v) = P(q)[0], P(q)[1]                  # it grows out of the back of the hand: no line round its root
            x, y = x + (u - x) * 0.05, y + (v - y) * 0.05
            c = (w[0] + 0.5) * k
            f.melt([(x - c, y - c), (x + c, y - c), (x + c, y + c), (x - c, y + c)])
        for q in () if child else d['knuck']:
            x, y = P([q])[0]
            f.glow([n] + ['%s.f%d' % (n, i) for i in range(N)], (x - 0.4, y - 0.5), 2.0 * k, 1.8 * k, 1.1)

    def thumb_(on2=None):
        q, w, t = d['thumb']
        digit(f, n + '.t', P(q), [v * k * fat for v in w], t, skin, n + 't', cut, lower, ((0, 1, 1.0), (1, 1, 0.8)), (on2 or on) + [n], avoid=behind)
        x, y = P(q)[0]
        c = 3.4 * k
        f.melt([(x - c, y - c), (x + c, y - c), (x + c, y + c), (x - c, y + c)])
        if nails and not behind and not child:
            nail(f, n + '.t', P(q), w[-1] * k, d['nail'], r)
    if behind and thumb:
        thumb_()
    back()
    fingers()
    for i in [i for i in d.get('nails', ()) if nails and not child and (show is None or i in show)]:
        nail(f, '%s.f%d' % (n, i), P(d['digits'][i][0]), d['digits'][i][1][-1] * k, 0.0, r)
    if thumb and not behind:
        thumb_()
    return thumb_


def clasped(f, at, k=1.0, on=None, cut=None, fat=1.0, skin='skin', under='hF', over='hN', gap=33.0, deg=(8, 6)):
    """folded hands: the far one lies under, the near one goes round it from the other side, the far thumb crosses over both. at: the near wrist"""
    on = list(on or [])
    far = put(f, 'lay', 1, (at[0] + gap * k, at[1] + 1.6 * k), deg[0], k * 0.97, name=under, on=on, cut=cut, fat=fat, lower=0.25, skin=skin, thumb=False, show=())
    put(f, 'lay', -1, at, deg[1], k, name=over, on=on + [under], cut=cut, fat=fat, skin=skin, thumb=False, show=(1, 2, 3))
    f.form(under + '.w', spline([(at[0] + x * k, at[1] + y * k) for x, y in ((7, -4), (12, -10), (gap - 12, -10), (gap - 7, -4), (gap / 2, 0))]), skin, k=0.2, lower=1.9, group=under + 'w', inner=cut or f.ramps[skin][0], clip=on + [under])
    q = [(at[0] + (gap - x) * k, at[1] + y * k) for x, y in ((4.4, -4.0), (11.0, -10.6), (18.0, -12.0), (23.6, -9.4))]
    digit(f, under + '.t', q, [v * k * fat for v in (3.2, 3.2, 2.9, 2.2)], (-0.4, 0.2, 0.1), skin, under + 't', cut or f.ramps[skin][0], 0.1, ((0, 1, 1.2), (1, 2, 0.8)), on + [under, over])
    nail(f, under + '.t', q, 2.2 * k * fat, 0.2, f.ramps[skin])
    x, y = q[0]
    f.melt([(x - 4, y - 4), (x + 5, y - 4), (x + 5, y + 5), (x - 4, y + 5)])
    q = [(at[0] + x * k, at[1] + y * k) for x, y in ((2.6, -4.2), (9.0, -10.4), (15.6, -13.6), (21.4, -13.0))]
    digit(f, over + '.t', q, [v * k * fat for v in (3.2, 3.3, 3.0, 2.3)], (-0.4, 0.2, 0.3), skin, over + 't', cut or f.ramps[skin][0], 0.0, ((0, 1, 1.2), (1, 2, 0.8)), on + [under, over])
    nail(f, over + '.t', q, 2.3 * k * fat, 0.2, f.ramps[skin])
    x, y = q[0]
    f.melt([(x - 5, y - 4), (x + 4, y - 4), (x + 4, y + 5), (x - 5, y + 5)])


def cap_in_hand(f, side, at, mat, deg=0.0, k=1.0, on=None, cut=None, fat=1.0, skin='skin', seams=True):
    """his cap held by its peak before him: seen from above, the seams run to the button, the peak in his hand, the thumb on it. at: his wrist"""
    on, r = list(on or []), f.ramps[mat]
    n = 'handN' if side < 0 else 'handF'
    over = put(f, 'brim', side, at, deg, k, on=on, cut=cut, fat=fat, skin=skin, thumb=False)
    P = _place(side, at, deg, k)
    f.form('cpk', spline(P([(13, -9), (19, -9.4), (23, -6), (24, 4), (22, 13), (17, 16), (13.6, 9), (11.6, 0)])), mat, k=0.5, lower=0.7, cast=((1, 1, 1.2), (2, 2, 0.8)), cast_on=on + [n])
    f.form('ccr', spline(P([(20.6, -8), (28, -12.4), (38, -13), (47, -9.6), (52, -2), (52.4, 7), (48, 14.6), (39, 18.6), (29, 18), (21.6, 13), (18.4, 3)])), mat, k=0.42, cast=((1, 1, 1.2), (2, 2, 0.8)), cast_on=on + [n, 'cpk'])
    b = (37, 1.6)
    if seams:
        for q in ([b, (31, -4), (26, -10.4)], [b, (42, -4.6), (45.6, -10)], [b, (45, 4), (51, 8)], [b, (36, 10), (34, 17.6)], [b, (28, 4), (19.6, 6)]):
            f.creases('ccr', [(P(q), (0.5, 0.7, 0.4), 1.0)])
    f.creases('ccr', [(P([(48, 10), (42, 13), (34, 13.6)]), (0, 1.8, 0), 0.9), (P([(25, -8), (32, -10.4), (40, -10)]), (0, 1.7, 0), -0.9)])
    f.form('cbt', oval(P([b])[0], 1.9 * k, 1.7 * k), mat, k=1.0, lower=-0.8, cast=((1, 1, 1.0),), cast_on=['ccr'])
    over(on + [n, 'cpk', 'ccr'])
