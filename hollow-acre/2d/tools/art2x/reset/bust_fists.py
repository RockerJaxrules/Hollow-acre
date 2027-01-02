#!/usr/bin/env python3
"""bust_fists.py: THE MEN'S HANDS, big and simple. Every hand is laid out in the picture's own pixels for one man and one thing (in his own file, HANDS);
this file only knows how a piece of a hand is painted.

Measured on good portraits of this size: a fist is a bit over half as wide as the face, a finger is four pixels and a line, three tones and the line are
enough, no nails, no veins; the knuckles are one lit step; at least one hand is in a pocket or half behind what it holds.

  slab(f, n, outline)          the back of the hand, a cuff's worth of wrist with it
  fin(f, n, pts, w, turn)      a finger: pieces between its joints, each a step lighter or darker (turn); no line where it grows out of the back
  gap(f, on, pts)              a dark cut between two fingers that are drawn as one shape
Light: the edge toward the upper left is a step lighter, the edge away from it a step darker, nothing in between.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_men import CH, CW, spline  # noqa: E402
import bust_lit as L  # noqa: E402

U = (-0.62, -0.78)                                              # where the light comes from
BASE = 3.0


def _reach(m, d, n=9):
    """how many pixels from here to the edge of the shape in the direction d"""
    r = np.full(m.shape, float(n))
    for i in range(n * 2, 0, -1):
        t = i / 2.0
        r = np.where(L.shift(m, int(round(-d[0] * t)), int(round(-d[1] * t))), r, t)
    return np.where(m, r, 0)


def cel(m, lit=2.0, shade=1.6, base=BASE):
    a, b = _reach(m, U), _reach(m, (-U[0], -U[1]))
    t = np.full(m.shape, base)
    t[b <= shade] = base - 1
    t[a <= lit] = base + 1
    t[(a <= lit) & (b <= shade * 0.6)] = base
    return t


def _set(f, n, m, t, group, cut, cast, on):
    f._put(n, m, 'skin', t, group, cast, list(on), 0.0, cut)


def slab(f, n, outline, on=(), cut=None, lit=2.4, shade=2.6, base=BASE, cast=((0, 1, 1.4), (1, 2, 0.9)), group=None, straight=False, minus=None):
    """the back of the hand. minus: names it goes behind"""
    p = f._o(outline)
    m = f.cover([p if straight else spline(p)]) >= 0.5
    if minus:
        m &= ~f.where(minus)
    arm = 'armF' if n in ('handF', 'palm', 'hF', 'fhand') else 'armN'
    m &= ~np.isin(f.own, [i for i, q in enumerate(f.forms) if q['name'] == arm])      # it comes out of the cuff, nothing of it lies on the sleeve behind
    _set(f, n, m, cel(m, lit, shade, base), group or n, cut, cast, on)
    return m


def fin(f, n, pts, w, turn=(0, -1), on=(), cut=None, lit=1.6, shade=1.4, base=BASE, cast=((0, 1, 1.2),), root=3.4, tip=True, group=None, minus=None, kn=1.0):
    """a finger along its joints; w: half width (one, or one per joint); turn: what each piece adds. root: how far round its first joint no line is drawn"""
    P = [np.array(q, float) for q in f._o(pts)]
    w = [w] * len(P) if isinstance(w, (int, float)) else list(w)
    n4 = 4
    ys, xs = np.mgrid[0:CH * n4, 0:CW * n4]

    def near(X, Y):
        best, pc = np.full(X.shape, 1e9), np.zeros(X.shape, int)
        for i, (a, b) in enumerate(zip(P, P[1:])):
            v = b - a
            t = ((X - a[0]) * v[0] + (Y - a[1]) * v[1]) / (float(v @ v) or 1.0)
            last = i == len(P) - 2
            if last and not tip:
                t = np.where(t > 1, 9, t)
            t = np.clip(t, 0, 9 if last and not tip else 1)
            q = np.hypot(X - a[0] - t * v[0], Y - a[1] - t * v[1]) / (w[i] + (w[i + 1] - w[i]) * np.clip(t, 0, 1))
            m = q < best
            best, pc = np.where(m, q, best), np.where(m, i, pc)
        return best, pc
    m = (near((xs + 0.5) / n4, (ys + 0.5) / n4)[0] <= 1).reshape(CH, n4, CW, n4).mean((1, 3)) >= 0.5
    if minus:
        m &= ~f.where(minus)
    pc = near(f.X, f.Y)[1]
    t = cel(m, lit, shade, base) + np.array(list(turn) + [turn[-1]] * 4, float)[pc]
    _set(f, n, m, t, group or n, cut, cast, on)
    if kn and len(P) > 1:                                       # one lit step where the finger leaves the back of the hand
        v = (P[1] - P[0]) / (np.hypot(*(P[1] - P[0])) or 1.0)
        c = P[0] + v * 2.2 + np.array(U) * w[0] * 0.35
        q = (np.hypot(f.X - c[0], f.Y - c[1]) < 1.5) & m
        f.val[q] = np.maximum(f.val[q], base + kn)
    if root:
        x, y = pts[0]
        f.melt([(x - root, y - root), (x + root, y - root), (x + root, y + root), (x - root, y + root)])
    return m


def dot(f, on, cells, lv=1.0):
    """single pixels a step lighter or darker: 'x,y' pairs or runs (x0, x1, y)"""
    ok = f.where([on] if isinstance(on, str) else on)
    dx, dy = int(round(f.at[0])), int(round(f.at[1]))
    for c in cells:
        x0, x1, y = (c[0], c[0], c[1]) if len(c) == 2 else c
        for x in range(x0 + dx, x1 + dx + 1):
            if 0 <= x < CW and 0 <= y + dy < CH and ok[y + dy, x]:
                f.val[y + dy, x] += lv


def gap(f, on, pts, col):
    f.ink(pts, col, on=on, straight=True)


def frame(at, deg, side=1):
    """a hand's own axes: a goes from the wrist to the fingers, b across it, away from the thumb. deg: how the hand points (0: to the right, side -1: to the left), + down"""
    import math
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return lambda q: [(at[0] + side * (a * c - b * s), at[1] + a * s + b * c) for a, b in q]


def fingers(f, n, rows, w, turn=(0, -1), on=(), root=2.4, **k):
    """one after the other, the later over the earlier; w one for all or one each; every row its joints"""
    for i, q in enumerate(rows):
        fin(f, '%s.f%d' % (n, i), q, w[i] if isinstance(w, list) else w, turn, on=list(on) + [n], root=root, **k)


def purl(f, on, poly, d=0.7, pitch=4):
    """knitting shows only here: small v-stitches inside a typed outline (at a fold, at an edge)"""
    m = f.where(on) & (f.cover([spline(f._o(poly))]) >= 0.5)
    x, y = f.X.astype(int), f.Y.astype(int)
    f.val -= np.where(m & ((y + abs(x % pitch - pitch // 2)) % 3 == 0), d, 0)


def cap_held(f, n, mat, dome, band, peak, on=(), seam=(), button=None):
    """a cap as he wore it, seen from the front, hanging from his hand: the dome, its band, the peak below it. All three typed"""
    c = dict(cast=((1, 1, 1.2), (2, 2, 0.8)), cast_on=list(on))
    f.form(n + '.p', spline(peak), mat, k=0.5, lower=0.9, group=n + 'p', **c)
    f.form(n, spline(dome), mat, k=0.5, lower=-0.3, **c)
    f.form(n + '.b', spline(band), mat, k=0.3, lower=0.8, group=n + 'b')
    r = f.ramps[mat]
    for q in seam:
        f.creases(n, [(q, (0.5, 0.8, 0.4), 1.1)])
    f.ink([(x, y - 1.4) for x, y in peak[1:4]], [r[3], r[4], r[3]], on=n + '.p')
    if button:
        f.form(n + '.k', [(button[0] + a, button[1] + b) for a, b in ((-1.6, -1), (0, -1.8), (1.6, -1), (1.8, 1), (-1.8, 1))], mat, k=0.8, lower=-0.6)



def ribs(f, on, lines, d=0.9):
    """a ribbed jumper: thin lines a step darker, each typed by its run; they go round the body and with the folds"""
    from bust_men import along, curve
    ok = f.where(on)
    for q in lines:
        dist = along(curve(f._o(q)), f.X, f.Y)
        f.val -= np.where(ok & (dist[0] < 0.55) & (dist[1] > 0) & (dist[1] < 1), d, 0)
