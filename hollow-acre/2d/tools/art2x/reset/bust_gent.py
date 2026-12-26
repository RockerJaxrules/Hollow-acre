#!/usr/bin/env python3
"""bust_gent.py: WHAT THE MEN'S BUSTS SHARE since their fourth round (critics' points A to F solved once, for all of them).

  Man(ramps, mid, inner, gain)   the box of the women (bust_lady.Lady: .mass, .wedge, .lean) and: typed pixels lean with the head; .matt keeps a cloth
                                 from shining ({'jacket': (0.8, 0.4)}: past 0.8 steps over its middle only two fifths of the light are left)
  sleeve(f, name, S, E, W, ...)  A. D. one outline from shoulder to cuff: sloped shoulder, a corner at the elbow, tapering; wedge folds from the
                                 armpit and the crease of the elbow. No second round form at the elbow, so no disc of light on it
  hand(f, pose, side, at, deg)   the hands of the passed arm sheet, kept here in a man's size, at any wrist; 'bar': closed over a bar that lies across
  hang(f, ...)                   both arms down in the black clothes, the hands below the frame
  f.slope, f.sway, f.lean        C. his stance: one shoulder lower, the chest beside the hips, the head to one side; all he wears goes along
  features(f, H, mood, ...)      E. eyes that smile (the lower lid goes up, the upper stays), mouths typed in sets of their own (H['mouths'])
Points are cell px (128 x 200); side: -1 the arm on the left of the picture, +1 the one on the right.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_face as F  # noqa: E402
from bust_face import both  # noqa: E402
from bust_lady import Lady  # noqa: E402
from bust_men import CH, CW, curve, oval, rgb, spline, tube  # noqa: E402,F401


class Man(Lady):
    matt = {}
    cloth = 'soft'                                            # how his sleeves fall: soft, stiff, slack, thin, knit (each man his own)
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.cuffs = {}
    turn = 0.0                                                # his face looks a little aside: the features move this far (px) toward that side

    slope = 0.0                                               # C. how much lower (px) the shoulder on the right of the picture hangs than the one on the left, halved
    sway = 0.0                                                # how far the chest stands beside the hips

    def _warp(self, p):
        w = min(max((176.0 - p[1]) / 66.0, 0.0), 1.0)
        return (p[0] + self.sway * w, p[1] + self.slope * (p[0] - 64.0) / 46.0 * w)

    def _o(self, pts):
        k, self.lean = self.lean, 0.0
        q = super()._o(pts)
        self.lean = k
        if self.slope or self.sway:
            q = [self._warp(p) for p in q]
        return [self._lean(p) for p in q] if k else q

    def glow(self, on, c, rx, ry, d, rot=0.0):
        p, at, k, sl, sw = self._o([c])[0], self.at, self.lean, self.slope, self.sway
        self.at, self.lean, self.slope, self.sway = (0.0, 0.0), 0.0, 0.0, 0.0
        super().glow(on, p, rx, ry, d, rot + k)
        self.at, self.lean, self.slope, self.sway = at, k, sl, sw

    def px(self, text, pal, on=None, dx=0, dy=0, c=None):
        """c: the middle of what is typed: it goes along with the leaning head as one piece, no pixel of it moved against the next"""
        if c is None and (self.slope or self.sway):
            r = [ln.split() for ln in text.strip().split('\n') if ln.strip()]
            c = (float(np.mean([int(q[1]) + len(q[2]) / 2 for q in r])), float(np.mean([int(q[0].lstrip('-').split('-')[0]) for q in r])))
        if c is not None and (self.lean or self.slope or self.sway):
            a, keep = self._o([c])[0], (self.lean, self.slope, self.sway)
            dx, dy = dx + int(round(a[0] - c[0] - self.at[0])), dy + int(round(a[1] - c[1] - self.at[1]))
            self.lean = self.slope = self.sway = 0.0
            self.px(text, pal, on, dx, dy)
            self.lean, self.slope, self.sway = keep
            return
        ok, dx, dy = self.where(on), dx + int(round(self.at[0])), dy + int(round(self.at[1]))
        k = math.tan(math.radians(self.lean))
        for ln in text.strip('\n').split('\n'):
            ln = ln.split('|')[0].strip()
            if not ln:
                continue
            ys, x0, row = ln.split()
            neg = ys.startswith('-')
            y0, y1 = (int(v) for v in ys.split('-')) if '-' in ys and not neg else (int(ys), int(ys))
            for y in range(y0 + dy, y1 + dy + 1):
                for i, ch in enumerate(row):
                    if ch == '-':
                        continue
                    x = int(x0) + dx + i
                    v = y + int(np.round((x - self.PIVOT[0]) * k))
                    u = x + int(np.round(-(v - self.PIVOT[1]) * k))
                    if 0 <= u < CW and 0 <= v < CH and ok[v, u]:
                        if ch == '~':
                            self.on[v, u] = False
                        else:
                            self.over[v, u], self.on[v, u] = rgb(pal[ch]), True

    def steps(self):
        keep = self.val.copy()
        for m, (a, k) in self.matt.items():
            t = self.mid[m] + a
            q = (self.mat == self.mats.index(m)) & (self.val > t)
            self.val[q] = t + (self.val[q] - t) * k
        st = super().steps()
        self.val = keep
        return st

    def creases(self, on, rows):
        """wedges of shadow and light: (points, half widths, how dark); < 0: a light one"""
        for p, w, d in rows:
            self.wedge(on, p, w, d)


def _u(a, b):
    v = np.array(b, float) - np.array(a, float)
    n = math.hypot(*v)
    return v / n, n


def limb(S, E, W, side, r):
    """one outline over a bent arm; r: half widths at shoulder, upper arm, elbow, forearm, wrist. Returns it and its landmarks"""
    S, E, W = (np.array(p, float) for p in (S, E, W))
    (u1, l1), (u2, l2) = _u(S, E), _u(E, W)
    n1 = np.array((-u1[1], u1[0]))
    b = float(n1 @ u2)
    s = (1 if n1[0] * side > 0 else -1) if abs(b) < 0.06 else (-1 if b > 0 else 1)
    n1, n2 = n1 * s, np.array((-u2[1], u2[0])) * s
    q = (n1 + n2) / max(1 + float(n1 @ n2), 0.62)
    K, C = E + q / math.hypot(*q) * r[2] * min(1.16, math.hypot(*q)), E - q * r[2] * 0.95
    o = np.array((side, 0.0))
    r0, r1, r2, r3, r4 = r
    t = max(l2 * 0.36, float((C - E) @ u2) + 2.5)               # at a sharp bend the inner line starts behind the crease, or the outline crosses itself
    t3 = max(l2 * 0.68, t + 2.0)
    pts = [S - o * r0 * 0.95 + (0, -r0 * 0.40), S - o * r0 * 0.2 + (0, -r0 * 0.76), S + o * r0 * 0.56 + (0, -r0 * 0.54), S + o * r0 * 0.96 + (0, r0 * 0.12),
           S + u1 * l1 * 0.46 + n1 * r1, S + u1 * l1 * 0.8 + n1 * r2, E - u1 * r2 * 0.25 + n1 * r2, K, E + u2 * r2 * 0.3 + n2 * r2, E + u2 * l2 * 0.3 + n2 * r3 * 1.03, E + u2 * l2 * 0.68 + n2 * (r3 + r4) / 2, W + n2 * r4, W + n2 * r4,
           W - n2 * r4, W - n2 * r4, E + u2 * t3 - n2 * (r3 + r4) / 2, E + u2 * t - n2 * r3, C, C, S + u1 * l1 * 0.6 - n1 * r1 * 0.96, S + u1 * l1 * 0.26 - n1 * r0 * 0.9]
    if n1[0] * side < 0:                                      # it bends the other way: the outer line is the inner one
        raise ValueError('the elbow points inward')
    return [tuple(p) for p in pts], dict(S=S, E=E, W=W, K=K, C=C, u1=u1, u2=u2, n1=n1, n2=n2, l1=l1, l2=l2, r=r, A=S + u1 * l1 * 0.3 - n1 * r0 * 0.85)


def sleeve(f, name, S, E, W, side, mat, r=(10.6, 9.6, 9.0, 8.2, 6.6), on=None, lower=0.0, k=0.7, folds=1.0, cuff=None, group=None, body=None, kind=None):
    """one arm in cloth. folds: how deep; cuff: (length, mat) a band at the wrist"""
    q, m = limb(S, E, W, side, r)
    s = -side
    f.form(name, spline(q), mat, k=k, lower=lower, group=group or name, cast=((s, 1, 1.0), (s, 3, 0.7)) if on else (), cast_on=on, body=body)
    S, E, W, K, C, A_, u1, u2, n1, n2, l1, l2 = (m[x] for x in ('S', 'E', 'W', 'K', 'C', 'A', 'u1', 'u2', 'n1', 'n2', 'l1', 'l2'))
    e, d, r0 = r[2], folds, r[0]
    crease = ([C, C + (K - C) * 0.34 + u2 * 1.2, C + (K - C) * 0.74], (2.4, 1.7, 0), 1.5 * d)
    rows = {
        # jacket cloth: three folds out of the elbow's crease, two out of the armpit
        'soft': [crease, ([C - u1 * 3, C - u1 * 7 + n1 * e * 0.7, C - u1 * 9 + n1 * e * 1.35], (1.9, 1.5, 0), 1.3 * d), ([C + u2 * 4, C + u2 * 8.4 + n2 * e * 0.55, C + u2 * 12 + n2 * e * 1.05], (1.7, 1.3, 0), 1.2 * d),
                 ([C - u1 * 6 + n1, C - u1 * 11 + n1 * e * 0.7, C - u1 * 14 + n1 * e * 1.2], (0, 1.5, 0), -0.7 * d), ([C + (K - C) * 0.12 + u2 * 3.4, C + (K - C) * 0.5 + u2 * 4.4, C + (K - C) * 0.82 + u2 * 3], (0, 1.4, 0), -0.7 * d),
                 ([A_, A_ + n1 * r0 * 0.5 + u1 * 3, A_ + n1 * r0 * 1.05 + u1 * 10], (2.3, 1.7, 0), 1.3 * d), ([A_ + u1 * 7, A_ + n1 * r0 * 0.5 + u1 * 12, A_ + n1 * r0 * 0.9 + u1 * 18], (1.5, 1.1, 0), 0.9 * d)],
        # heavy cloth: one long fold from the armpit down to the elbow, one flat break at the crease
        'stiff': [([C, C + (K - C) * 0.3 - u1 * 1.4, C + (K - C) * 0.6 - u1 * 2.6], (2.0, 1.5, 0), 1.2 * d), ([A_, A_ + n1 * r0 * 0.34 + u1 * l1 * 0.2, C - u1 * 9 + n1 * e * 0.9], (1.7, 1.5, 0), 1.0 * d),
                  ([E + u2 * l2 * 0.34 - n2 * e * 0.7, E + u2 * l2 * 0.56 - n2 * e * 0.1, E + u2 * l2 * 0.84 + n2 * 1.4], (1.6, 1.3, 0), 0.9 * d), ([S + u1 * l1 * 0.3 + n1 * r0 * 0.5, S + u1 * l1 * 0.5 + n1 * r0 * 0.55, S + u1 * l1 * 0.74 + n1 * r0 * 0.6], (0, 1.5, 0), -0.6 * d)],
        # a loose work shirt: it sags over the elbow and gathers above the cuff
        'slack': [([C, C + (K - C) * 0.4, C + (K - C) * 0.7 - u1], (1.8, 1.4, 0), 1.1 * d), ([S + u1 * l1 * 0.6 + n1 * r[1], S + u1 * l1 * 0.68 + n1 * 2, S + u1 * l1 * 0.66 - n1 * r[1] * 0.4], (1.9, 1.5, 0), 1.2 * d),
                  ([S + u1 * l1 * 0.8 + n1 * r[1], S + u1 * l1 * 0.88 + n1 * 3, S + u1 * l1 * 0.86 - n1 * 2], (1.6, 1.3, 0), 1.1 * d), ([W - u2 * 9 + n2 * r[4] * 1.1, W - u2 * 11, W - u2 * 14 - n2 * r[4] * 0.5], (1.8, 1.4, 0), 1.1 * d),
                  ([W - u2 * 15 - n2 * r[3], W - u2 * 16 - n2 * 1, W - u2 * 19 + n2 * r[3] * 0.5], (1.5, 1.2, 0), 0.9 * d), ([S + u1 * l1 * 0.71 + n1 * r[1] * 0.8, S + u1 * l1 * 0.76 + n1 * 3, S + u1 * l1 * 0.76], (0, 1.2, 0), -0.7 * d)],
        # a thin arm in a wide sleeve: the elbow's bone pushes the cloth out, a long straight pull on either side of it
        'thin': [([C, C + (K - C) * 0.5, C + (K - C) * 0.9], (1.5, 1.1, 0), 1.3 * d), ([K - u1 * 4, K - u1 * 12 - n1 * 3, K - u1 * 22 - n1 * 6], (0.6, 1.4, 0), 1.1 * d), ([K + u2 * 5 - n2 * 1.6, K + u2 * 12 - n2 * 4, K + u2 * 19 - n2 * 6], (0.5, 1.3, 0), 1.0 * d),
                 ([A_, A_ + n1 * r0 * 0.6 + u1 * 6, A_ + n1 * r0 * 1.1 + u1 * 15], (1.8, 1.3, 0), 1.1 * d), ([K - n1 * 2.6 - u1 * 6, K - n1 * 2.4, K - n1 * 2.4 + u2 * 6], (0, 1.4, 0), -0.8 * d)],
        # thick wool: two round rolls, nothing sharp
        'knit': [([C, C + (K - C) * 0.36, C + (K - C) * 0.66], (3.0, 2.2, 0), 1.0 * d), ([C - u1 * 8, C - u1 * 11 + n1 * e * 0.7, C - u1 * 10 + n1 * e * 1.3], (2.0, 2.0, 0), 0.8 * d), ([A_, A_ + n1 * r0 * 0.5 + u1 * 4, A_ + n1 * r0 * 0.9 + u1 * 9], (2.4, 1.8, 0), 0.9 * d),
                 ([C - u1 * 5 + n1 * 2, C - u1 * 6 + n1 * e * 0.8, C - u1 * 4 + n1 * e * 1.3], (0, 1.8, 0), -0.6 * d)]}[kind or f.cloth]
    f.creases(name, rows + ([([W - u2 * 5 - n2 * r[4], W - u2 * 7 - n2, W - u2 * 10 + n2 * r[4] * 0.6], (1.4, 1.0, 0), 0.9 * d)] if cuff and (kind or f.cloth) in ('soft', 'thin') else []))
    if cuff:
        ln, cm = cuff
        f.form(name + '.cuff', tube([tuple(W - u2 * ln), tuple(W + u2 * 0.8)], (r[4] + 1.0, r[4] + 0.7), cap=False), cm, k=0.7, lower=lower - 0.1, cast=((round(u2[0]), round(u2[1]), 1.2),), cast_on=(on or []) + [name])
        f.cuffs[name + '.cuff'] = f.val.copy()
    return m


def pocket(f, sleeve_, welt, mat, on, torso):
    """his hand is in his pocket: the coat closes over the sleeve below a typed slanting welt"""
    (x0, y0), (x1, y1) = welt[0], welt[-1]
    q = list(welt) + [(x1 + 3, y1 + 4), (x1 + 2, 210), (x1 + 2, 210), (x0 - 6, 210), (x0 - 6, 210), (x0 - 3, y0 + 3)]
    n = sleeve_ + '.pk'
    f.form(n, spline(q), mat, k=0.5, body=[spline(torso)], clip=[sleeve_] + list(on), group='torso', cast=((0, -1, 1.5), (0, -2, 0.7)), cast_on=[sleeve_])
    r = f.ramps[mat]
    f.ink([(x, y + 0.6) for x, y in welt], r[0], on=[n, sleeve_])
    f.ink([(x, y + 3.2) for x, y in welt], r[3], on=n)


def recuff(f, name, lower=0.0, mat=None):
    """the cuff again, over the hand that has come after the sleeve"""
    i = [q for q in range(len(f.forms)) if f.forms[q]['name'] == name + '.cuff'][0]
    m = f.masks[name + '.cuff']
    f._put(name + '.cuff2', m, mat or f.forms[i]['mat'], f.cuffs[name + '.cuff'], name + '.cuff', (), None, 0.0, None)


def hang(f, SL, SR, mat, r=(10.6, 9.6, 9.0, 8.4, 7.2), out=7.0, on=None, folds=1.0, k=0.62):
    """the black clothes: both arms down, a little bent, hands below the frame"""
    for n, S, sd, low in (('armF', SR, 1, 0.5), ('armN', SL, -1, 0.0)):
        sleeve(f, n, S, (S[0] + sd * out, S[1] + 45), (S[0] + sd * (out - 6), S[1] + 92), sd, mat, r, on=on, lower=low, folds=folds, k=k)


def wide(pts, k, dy=0.0):
    """typed for one skull, fitted to another: k times as broad about the middle line"""
    return [(64 + (x - 64) * k, y + dy) for x, y in pts]


# ---- hands -----------------------------------------------------------------------------------------------------------------------
# 'bar': the fingers come over a bar that lies across, the back of the hand on top; typed for the arm on the left, its wrist at (0, 0), pointing right
BAR = dict(back=[(-2, -4.6), (4, -8), (11, -9.6), (17.4, -8.4), (20.6, -4), (20.4, 1), (12, 2.4), (4, 3), (-2, 4)],
           fingers=[([(4.4, -1), (5, 4), (5.6, 8)], (2.4, 2.5, 2.0)), ([(9, -1.8), (9.6, 4.4), (9.8, 9.8)], (2.5, 2.6, 2.1)), ([(13.8, -2), (14.4, 4.2), (14.4, 9.8)], (2.5, 2.6, 2.1)), ([(18.4, -1.6), (19, 3.4), (18.8, 8.2)], (2.4, 2.4, 1.9))],
           knuckles=[(5, -3), (9.6, -3.8), (14.2, -4), (18.4, -3.2)])


# the hands, typed from the wrist at (0, 0), pointing right, the thumb above: a rounded back, four fingers (line, half widths), knuckles, thumb
PALMS = {
    'hold': dict(back=[(-3.0, -0.6), (-0.4, -5.0), (6.6, -7.0), (12.6, -5.6), (15.0, -1.0), (12.4, 4.6), (6.0, 7.0), (-0.6, 5.0)],
        fingers=[([(11.6, -4.4), (19.0, -6.2), (25.0, -5.2)], (2.3, 2.3, 1.6)), ([(12.4, -1.0), (20.0, -2.2), (27.0, -0.6)], (2.4, 2.3, 1.6)), ([(11.4, 2.6), (18.4, 2.0), (24.0, 3.8)], (2.3, 2.2, 1.5)), ([(8.8, 5.2), (14.4, 5.8), (18.6, 7.6)], (2.0, 1.9, 1.3))],
        lines=[], knuckles=[(12.4, -4.2), (13.0, -0.6), (11.4, 3.2)],
        thumb=([(1.6, -2.0), (6.4, -6.2), (12.0, -9.4)], (3.2, 2.6, 1.8))),
    'curl': dict(back=[(-2.8, -1.2), (0.6, -5.0), (7.9, -5.5), (13.5, -2.9), (14.9, 2.1), (11.2, 7.1), (4.4, 8.1), (-1.6, 4.8)],
        fingers=[([(12.3, -2.1), (16.9, -2.5), (20.0, -0.9)], (2.4, 2.4, 2.0)), ([(12.5, 1.6), (17.6, 1.9), (20.7, 3.8)], (2.4, 2.4, 2.0)), ([(10.8, 5.2), (15.5, 6.0), (18.1, 7.9)], (2.4, 2.4, 2.0)), ([(7.6, 7.5), (11.3, 9.2), (13.6, 11.3)], (2.4, 2.4, 2.0))],
        lines=[], knuckles=[(13.0, -1.5), (12.8, 2.1), (10.5, 5.5)],
        thumb=([(2.0, -1.6), (7.5, -4.7), (13.7, -6.7)], (3.2, 2.6, 1.8))),
    'hug': dict(back=[(-2.4, -1.9), (1.8, -4.7), (9.0, -3.4), (13.8, 0.5), (13.9, 5.7), (9.1, 9.6), (2.3, 8.9), (-2.7, 4.2)],
        fingers=[([(12.4, 1.1), (19.8, 2.8), (24.7, 6.3)], (2.3, 2.3, 1.6)), ([(11.6, 4.5), (18.9, 6.8), (24.5, 11.3)], (2.4, 2.3, 1.6)), ([(9.1, 7.3), (15.7, 9.9), (19.9, 13.9)], (2.3, 2.2, 1.5)), ([(5.6, 8.5), (10.4, 11.5), (13.4, 15.0)], (2.0, 1.9, 1.3))],
        lines=[], knuckles=[(13.0, 1.7), (11.9, 5.2), (8.8, 7.9)],
        thumb=([(2.3, -1.1), (8.5, -2.8), (14.9, -3.2)], (3.2, 2.6, 1.8))),
    'low': dict(back=[(-3.0, -0.6), (-0.4, -5.0), (6.6, -7.0), (12.6, -5.6), (15.0, -1.0), (12.4, 4.6), (6.0, 7.0), (-0.6, 5.0)],
        fingers=[([(11.6, -4.4), (19.0, -6.2), (25.0, -5.2)], (2.3, 2.3, 1.6)), ([(12.4, -1.0), (20.0, -2.2), (27.0, -0.6)], (2.4, 2.3, 1.6)), ([(11.4, 2.6), (18.4, 2.0), (24.0, 3.8)], (2.3, 2.2, 1.5)), ([(8.8, 5.2), (14.4, 5.8), (18.6, 7.6)], (2.0, 1.9, 1.3))],
        lines=[], knuckles=[(12.4, -4.2), (13.0, -0.6), (11.4, 3.2)],
        thumb=([(1.6, -2.0), (6.4, -6.2), (12.0, -9.4)], (3.2, 2.6, 1.8))),
    'hip': dict(back=[(1.2, -2.6), (4.2, -8.0), (9.6, -9.8), (15.6, -8.6), (19.0, -5.4), (18.6, 0.0), (15.0, 4.2), (8.6, 4.6), (3.6, 2.4)],
        fingers=[([(17.0, -6.0), (23.0, -4.2), (28.4, -0.6)], (2.3, 2.3, 1.6)), ([(17.0, -2.8), (23.2, -0.8), (28.2, 3.0)], (2.4, 2.3, 1.6)), ([(15.6, 0.2), (21.4, 2.4), (25.2, 6.0)], (2.3, 2.2, 1.5)), ([(13.0, 2.8), (17.6, 5.0), (20.8, 7.8)], (2.0, 1.9, 1.3))],
        lines=[[(19.2, -4.0), (23.6, -2.4), (27.6, 1.0)], [(18.6, -0.6), (23.0, 1.0), (26.0, 4.2)]], knuckles=[(16.4, -6.2), (16.6, -2.8), (15.0, 0.6)],
        thumb=([(8.6, -5.2), (13.6, -9.0), (17.6, -12.4)], (2.9, 2.8, 2.3))),
    'bar': BAR,
}


def _place(side, at, deg, k):
    a = math.radians(deg)
    c, s = math.cos(a) * k, math.sin(a) * k
    return lambda q: [(at[0] - side * (c * x - s * y), at[1] + s * x + c * y) for x, y in q]


def hand(f, pose, side, at, deg=0.0, k=1.14, name=None, on=None, lower=0.0, skin='skin', cut=None, thumb=True, nails=None):
    """pose of PALMS: 'hold', 'low', 'curl', 'hug', 'hip', 'bar', 'fist' (round a shaft that stands up); at: his wrist; deg turns it (+: the fingers go down)"""
    n, sd = name or ('handN' if side < 0 else 'handF'), side
    r = f.ramps[skin]
    cut = cut or r[0]
    cst = dict(cast=((0, 1, 1.3), (1, 2, 0.7)), cast_on=on) if on else {}
    if pose == 'fist':
        P = _place(sd, at, deg, k * 0.94)
        T = lambda q: P([(x - 43, y - 134) for x, y in q])
        f.form(n, spline(T([(41, 137), (41.6, 131), (44.6, 126.4), (48.6, 124), (52, 126), (55.4, 132.4), (55.8, 137), (52.6, 140), (47, 142)])), skin, k=0.7, lower=lower, inner=cut, **cst)
        fs = (([(53, 138.4), (56.8, 137.4), (59.6, 137)], (2.4, 2.4, 1.8)), ([(52, 134.8), (56.6, 133.2), (60, 132.6)], (2.7, 2.8, 2.1)), ([(50.6, 131), (55.4, 129), (59.2, 128.2)], (2.8, 2.9, 2.2)), ([(49, 127.4), (53, 125.4), (56.4, 124.6)], (2.7, 2.8, 2.1)))
        for i, (p, w) in enumerate(fs):
            f.form('%s.f%d' % (n, i), tube(T(p), [v * k * 0.88 for v in w]), skin, k=0.9, group='%sf%d' % (n, i), inner=cut, lower=lower, cast=((1, 1, 0.9),), cast_on=(on or []) + [n])
        if thumb:
            f.form(n + '.t', tube(T([(44, 130), (46, 124.6), (50, 121.8), (54.6, 122.6)]), [v * k * 0.88 for v in (3.2, 3.1, 2.8, 2.2)]), skin, k=0.9, group=n + 't', inner=cut, lower=lower, cast=((1, 1, 1.0),), cast_on=(on or []) + [n])
        for q in ((51.4, 127.4), (52.8, 131), (54, 134.8)):
            f.glow(n, T([q])[0], 1.7, 1.5, 0.8)
        return T
    d = PALMS[pose]
    P = _place(sd, at, deg, k)
    held = bool(d.get('lines'))
    for i, (q, w) in reversed(list(enumerate(d['fingers']))):
        f.form('%s.f%d' % (n, i), tube(P(q), [v * k for v in w]), skin, k=0.8, group=n if held else '%sf%d' % (n, i), inner=cut, lower=lower + 0.12 * i, cast=((0, 1, 0.5 if held else 0.9),) + cst.get('cast', ()), cast_on=['%s.f%d' % (n, j) for j in range(i + 1, 4)] + (on or []))
    f.form(n, spline(P(d['back'])), skin, k=0.6, lower=lower, inner=cut, **cst)
    for q in d.get('lines', []):
        f.ink(P(q), cut, on=[n] + ['%s.f%d' % (n, j) for j in range(4)])
    for q, w in d['fingers']:
        (x, y), (u, v) = P(q)[0], P(q)[1]
        x, y = x + (u - x) * 0.12, y + (v - y) * 0.12
        f.melt([(x - 2.4, y - 2.4), (x + 2.4, y - 2.4), (x + 2.4, y + 2.4), (x - 2.4, y + 2.4)])
    for q in d['knuckles']:
        f.glow(n, P([q])[0], 1.9, 1.7, 0.9)
    if thumb and d.get('thumb') and pose in ('hug', 'curl', 'hip'):
        th(f, P, d, n, skin, cut, k, on, lower)
    return lambda on2=None: th(f, P, d, n, skin, cut, k, on2 or on, lower)      # call it later: the thumb over what he holds


def th(f, P, d, n, skin, cut, k, on, lower):
    p, w = d['thumb']
    f.form(n + '.t', tube(P(p), [v * k for v in w]), skin, k=0.9, group=n + 't', inner=cut, lower=lower, cast=((0, 1, 1.0), (1, 1, 0.8)), cast_on=(on or []) + [n])
    x, y = P(p)[0]
    f.melt([(x - 4, y - 3), (x + 4, y - 3), (x + 4, y + 5), (x - 4, y + 5)])


# ---- faces -----------------------------------------------------------------------------------------------------------------------
# his left eye as typed (eleven columns, row 0: the pupil); the right one is its mirror. b lashes and lid line, i j J the iris dark to light, k pupil,
# w white, q its shade, 1 to 5 skin. warm: the lower lid goes up in a bow and the cheek stands under it; the upper lid stays where it was
EYES = {
    'open': {
        'neutral': """-4 ..2222222..
                      -3 .bbbbbbbbb.
                      -2 bbqiiiiiqbb
                      -1 bqwikkkiwqb
                       0 .wwikkkiww.
                       1 .wwjJJJjww.
                       2 ..1111111..""",
        'warm': """-4 ..2222222..
                   -3 .bbbbbbbbb.
                   -2 bbqiiiiiqbb
                   -1 bqwikkkiwqb
                    0 .wwjkJkjww.
                    1 ..1111111..
                    2 .144444441.
                    3 ..2222222..""",
        'worried': """-4 .....222222
                      -3 ...bbbbbbbb
                      -2 .bbiiiiiqbb
                      -1 bqwikkkiwqb
                       0 .wwikkkiww.
                       1 .wwjJJJjww.
                       2 ..1111111..""",
        'afraid': """-5 ..2222222..
                     -4 .bbbbbbbbb.
                     -3 bbqqqqqqqbb
                     -2 bwwwiiiwwwb
                     -1 bwwikkkiwwb
                      0 .wwikkkiww.
                      1 .wwwjJjwww.
                      2 ..qwwwwwq..
                      3 ...11111...""",
        'cold': """-3 .222222222.
                   -2 bbbbbbbbbb.
                   -1 bbqikkkibbb
                    0 .wwikkkiwqb
                    1 .2wjJJJjw2.
                    2 ...11111...""",
    },
    'heavy': {
        'neutral': """-4 ..1111111..
                      -3 .222222222.
                      -2 bbbbbbbbbbb
                      -1 bqqikkkiqqb
                       0 .wwikkkiww.
                       1 .2wjJJJjw2.
                       2 ..1111111..""",
        'warm': """-4 ..1111111..
                   -3 .333333333.
                   -2 bbbbbbbbbbb
                   -1 bqqikkkiqqb
                    0 .wwjkJkjww.
                    1 ..1111111..
                    2 .144444441.
                    3 ..2222222..""",
        'worried': """-4 ....1111111
                      -3 ...22bbbbbb
                      -2 .bbbbiiiqbb
                      -1 bqqikkkiwqb
                       0 .wwikkkiww.
                       1 .2wjJJJjw2.
                       2 ..1111111..""",
        'afraid': """-4 ..1111111..
                     -3 .bbbbbbbbb.
                     -2 bbqqiiiqqbb
                     -1 bwwikkkiwwb
                      0 .wwikkkiww.
                      1 .wwwJJJwww.
                      2 ..q11111q..""",
        'cold': """-3 .222222222.
                   -2 .333333333.
                   -1 bbbbbbbbbb.
                    0 .bqikkkibbb
                    1 .2wjJJJjw2.
                    2 ...11111...""",
    },
    'child': {
        'neutral': """-5 ...22222...
                      -4 ..bbbbbbb..
                      -3 .bbiiiiibb.
                      -2 bbiikkkiibb
                      -1 bqwikkkiwqb
                       0 .wwikkkiww.
                       1 .wwjkkkjww.
                       2 .2wjJJJjw2.
                       3 ...11111...""",
        'warm': """-5 ...22222...
                   -4 ..bbbbbbb..
                   -3 .bbiiiiibb.
                   -2 bbiikkkiibb
                   -1 bqwikkkiwqb
                    0 .wwjkkkjww.
                    1 .2wjJJJjw2.
                    2 ..2222222..""",
        'worried': """-5 .....222222
                      -4 ....bbbbbb.
                      -3 ..bbiiiibb.
                      -2 .biikkkiibb
                      -1 bqwikkkiwqb
                       0 .wwikkkiww.
                       1 .wwjkkkjww.
                       2 .2wjJJJjw2.
                       3 ...11111...""",
        'afraid': """-5 ..bbbbbbb..
                     -4 .bbqqqqqbb.
                     -3 bbwwiiiwwbb
                     -2 bwwikkkiwwb
                     -1 bwwikkkiwwb
                      0 .wwikkkiww.
                      1 .wwwjJjwww.
                      2 ..wwwwwww..
                      3 ...11111...""",
        'cold': """-4 ..2222222..
                   -3 .bbbbbbbb..
                   -2 bbbikkkibb.
                   -1 bqwikkkiwbb
                    0 .wwikkkiww.
                    1 .2wjJJJjw2.
                    2 ...22222...""",
    },
}
SHUT = """-2 ...bbbbb...
          -1 .bbb222bbb.
           0 bbb2...2bbb
           1 b....4....b
           3 ..2222222.."""
for _v in EYES.values():
    _v['laughing'] = SHUT
# 'small': an old man's or a stout man's, half as much white; 'young': a longer lid, a larger iris, no fold under it
EYES['small'] = {
    'neutral': """-3 ..2222222..
                  -2 ..bbbbbbb..
                  -1 .bqikkkiqb.
                   0 .bwikkkiwb.
                   1 ..wjJJJjw..
                   2 ...11111...""",
    'warm': """-3 ..2222222..
               -2 ..bbbbbbb..
               -1 .bqikkkiqb.
                0 .bwjkJkjwb.
                1 ..1111111..
                2 ..4444444..
                3 ...22222...""",
    'laughing': SHUT,
    'worried': """-3 ....222222.
                  -2 ...bbbbbbb.
                  -1 .bbikkkiqb.
                   0 .bwikkkiwb.
                   1 ..wjJJJjw..
                   2 ...11111...""",
    'afraid': """-4 ..2222222..
                 -3 ..bbbbbbb..
                 -2 .bqqqqqqqb.
                 -1 .bwikkkiwb.
                  0 .bwikkkiwb.
                  1 ..wwjJjww..
                  2 ...11111...""",
    'cold': """-2 .2222222...
               -1 .bbbbbbbb..
                0 ..bikkkibb.
                1 ..wjJJJjw..
                2 ...11111...""",
}
EYES['young'] = dict(EYES['open'], neutral="""-4 ..2222222..
                                              -3 ..bbbbbbbb.
                                              -2 .bbiiiiibbb
                                              -1 bbqikkkiqbb
                                               0 .wwikkkiww.
                                               1 .wwjkkkjww.
                                               2 ..wjJJJjw..
                                               3 ...22222...""")

# the mouths, on the middle line, row 0: where the lips meet. m the line, L l the lip and its shade, t teeth, u the dark, g the tongue. No two men laugh
# with the same one: 'broad' a wide row of teeth, 'round' an open O of a laugh, 'side' one corner higher, 'soft' an old man's, 'child' small
SMILE = {'neutral': """-1 l--------------l
                       0 -m------------m-
                       1 --mmmmmmmmmmmm--
                       2 ----LLLLLLLL----
                       3 -----llllll-----""",
         'warm': """-3 l--------------l
                    -2 mm------------mm
                    -1 -mm----------mm-
                    0 ---mmmmmmmmmm---
                    1 ----LLLLLLLL----
                    2 ----LLLLLLLL----
                    3 -----llllll-----""",
         'worried': """-1 ----mmmmmmm-----
                       0 --mm------mmmm--
                       1 -l---LLLLL----l-
                       2 -----lllll------""",
         'cold': """0 --mmmmmmmmmmmm--
                    1 -l--LLLLLLLL--l-
                    2 -----llllll-----"""}
PLAIN = dict(SMILE, neutral="""0 -mmmmmmmmmmmmm-
                               1 l---LLLLLLLL--l
                               2 -----llllll----""")
MOUTHS = {
    'broad': dict(SMILE, warm="""-3 l--------------l
                                 -2 mm------------mm
                                 -1 -mmmmmmmmmmmmmm-
                                  0 --mttttttttttm--
                                  1 ---mttttttttm---
                                  2 ----mLLLLLLm----
                                  3 -----llllll-----""",
                  laughing="""-4 m----------------m
                              -3 mm--------------mm
                              -2 -mmmmmmmmmmmmmmmm-
                              -1 -mttttttttttttttm-
                               0 --mttttttttttttm--
                               1 --muuuuuuuuuuuum--
                               2 ---muuggggggguum--
                               3 ----mgggggggggm---
                               4 -----mmmmmmmmm----
                               5 ------LLLLLLL-----""",
                  afraid="""-1 --mmmmmmmmmmmm--
                             0 -mttttttttttttm-
                             1 -mttttttttttttm-
                             2 --mmmmmmmmmmmm--
                             3 ----LLLLLLLL----"""),
    'round': dict(PLAIN, laughing="""-3 m------------m
                                     -2 mmmmmmmmmmmmmm
                                     -1 -mttttttttttm-
                                      0 -muuuuuuuuuum-
                                      1 -muuuuuuuuuum-
                                      2 --muuggggguum-
                                      3 --mugggggggm--
                                      4 ---mmgggggm---
                                      5 -----mmmmm----
                                      6 ------LLL-----""",
                  afraid="""-1 ----mmmmmm----
                             0 ---muuuuuum---
                             1 ---muuuuuum---
                             2 ---muuuuuum---
                             3 ----mggggm----
                             4 -----mmmm-----
                             5 -----LLLL-----"""),
    'side': dict(PLAIN, laughing="""-4 --------------mm
                                    -3 m-----------mmm-
                                    -2 mmm------mmmttm-
                                    -1 -mtmmmmmmttttm--
                                     0 -mttttttttttm---
                                     1 --muuuuuuuuum---
                                     2 ---mugggggum----
                                     3 ----mmmmmmm-----
                                     4 -----LLLLL------""",
                 afraid="""-1 ---mmmmmmmmm----
                            0 --mtttttttttm---
                            1 --muuuuuuuuumm--
                            2 ---muuuuuuuum---
                            3 ----mmmmmmmm----
                            4 -----LLLLL------"""),
    'soft': dict(PLAIN, laughing="""-3 l------------l
                                    -2 mm----------mm
                                    -1 -mmmmmmmmmmmm-
                                     0 --muttttttum--
                                     1 --muuuuuuuum--
                                     2 ---mggggggm---
                                     3 ----mmmmmm----
                                     4 -----LLLL-----""",
                 afraid="""0 ---mmmmmmm---
                            1 --muuuuuuum--
                            2 --muuuuuuum--
                            3 ---mmmmmmm---
                            4 ----LLLLL----"""),
    'child': dict(neutral="""0 l---------l
                             1 -mmmmmmmmm-
                             2 ---LLLLL---
                             3 ----lll----""",
                  warm="""-1 m----------m
                           0 mmmmmmmmmmmm
                           1 -mttttttttm-
                           2 --mLLLLLLm--
                           3 ----llll----""",
                  laughing="""-2 m----------m
                              -1 mmmmmmmmmmmm
                               0 -mttttttttm-
                               1 -muuuuuuuum-
                               2 --mggggggm--
                               3 ---mmmmmm---
                               4 ----LLLL----""",
                  worried="""0 ---mmmmm---
                             1 -mm-----mm-
                             2 ---LLLLL---""",
                  afraid="""-1 ---mmmm---
                             0 --muuuum--
                             1 --muuuum--
                             2 ---mggm---
                             3 ----mm----""",
                  cold="""1 -mmmmmmmm-
                           2 ---LLLL---"""),
}
# under a moustache: only what shows of the lower lip, and the open mouth
BEARD = {
    'neutral': """1 --mmmmmm--
                  2 --LLLLLL--
                  3 ---llll---""",
    'warm': """0 mm----------mm
               1 -mmttttttttmm-
               2 --mmttttttmm--
               3 ----LLLLLL----
               4 -----llll-----""",
    'laughing': """0 mmmmmmmmmmmm
                   1 -mttttttttm-
                   2 -muuuuuuuum-
                   3 --mggggggm--
                   4 ---mmmmmm---
                   5 ----LLLL----""",
    'worried': """1 ---mmmm---
                  2 -mmLLLLmm-
                  3 ---llll---""",
    'afraid': """1 --mmmmmm--
                 2 -muuuuuum-
                 3 -muuuuuum-
                 4 --mmmmmm--
                 5 ---LLLL---""",
    'cold': """1 --mmmmmm--
               2 ---LLLL---""",
}
MOUTHS['beard'] = BEARD


def _put(f, txt, x0, y0, pal, on, flip=False, mid=False):
    out, c = [], (x0 if mid else x0 + 5.5, y0)
    for y, row in F._rows(txt):
        r = (row[::-1] if flip else row).replace('.', '-')
        out.append('%d %d %s' % (y0 + y, x0 - (len(r) // 2 if mid else 0), r))
    f.px('\n'.join(out), pal, on=on, c=c)


def eyes(f, H, mood, pal):
    ex, ey, kind = H['ex'], H['ey'], EYES[H['lid']]
    _put(f, kind[mood], ex, ey, pal, 'face')
    _put(f, kind[mood], 127 - ex - 10, ey, pal, 'face', flip=True)
    if mood == 'laughing':
        return
    y = min(q for q, r in F._rows(kind[mood]) if 'k' in r)
    for x in (ex + 4, 127 - ex - 6):
        c = ((ex if x < 64 else 117 - ex) + 5.5, ey)
        f.px('%d %d W' % (ey + y, x), pal, on='face', c=c)
        if H['lid'] == 'child':
            f.px('%d %d W\n%d %d W' % (ey + y, x - 1, ey + y + 1, x - 1), pal, on='face', c=c)


def features(f, H, mood, pal, ramp, mouth_on='face'):
    """eyes, the marks of his age, the mouth; the cheeks go up with a smile"""
    x, y = f.at
    f.at = (x + f.turn, y)
    eyes(f, H, mood, pal)
    F.marks(f, H, mood, ramp)
    if mood in ('warm', 'laughing'):
        up = {'warm': 0.8, 'laughing': 1.1}[mood]
        for sx in (-1, 1):
            f.glow('face', (64 + sx * (64 - H['ex'] - 4.4), H['ey'] + 6.4), 5.6, 2.6, up, rot=-8 * sx)
            f.plane('face', [(64 + sx * 14, H['ey'] + 9.6), (64 + sx * 10, H['ey'] + 13), (64 + sx * 9, H['my'] - 1), (64 + sx * 13, H['my'] - 4)], -0.7, 0.6)
    if not H.get('stache'):
        _put(f, MOUTHS[H.get('mouths', 'broad')][mood], 64, int(H['my']), pal, mouth_on, mid=True)
    f.at = (x, y)


TIPS = {'neutral': 0, 'warm': -3.0, 'laughing': -4.0, 'worried': 1.4, 'afraid': 0.6, 'cold': 1.0}


def stache(f, H, mood, on=()):
    """the moustache: his left half typed from under the nose to its tip; the tips go up with a smile. One soft shadow under it, no line round it"""
    s = H['stache']
    n = len(s['pts']) - 1
    p = [(x, y + TIPS[mood] * (i / n) ** 1.3 - (0.8 if mood == 'laughing' else 0)) for i, (x, y) in enumerate(s['pts'])]
    for name, q, li in (('mF', F.mir(p), s['far']), ('mN', p, s['light'])):
        f.lock(name, q, s['w'], s['mat'], light=li, root=0.2, cast=((0, 1, 1.5), (1, 2, 0.8)), cast_on=['face', 'mF', 'beard'] + list(on), group=s.get('group', 'hair'))


def under(f, H, mood, pal, on='face'):
    """the mouth of a man with a moustache: drawn after beard and moustache"""
    _put(f, MOUTHS[H.get('mouths', 'beard')][mood], 64, int(H['my']), pal, on, mid=True)


GREY = ['#26252f', '#3b3a48', '#545362', '#6c6b7b', '#878696', '#a5a4b2']


def bare_man(H, ramps, mid, inner, gain, pal, mood='neutral', arms=None, lean=0.0, slope=0.0, sway=0.0, turn=0.0):
    """head and body before hair and clothes (a plain grey shirt), in his own stance. arms: ((S, E, W, r) near, (S, E, W, r) far)"""
    f = Man(dict(ramps, plain=GREY), dict(mid, plain=2.6), inner, dict(gain, plain=3.4))
    f.matt = {'plain': (0.9, 0.5)}
    f.at, f.slope, f.sway = H.get('at_body', (0, 0)), slope, sway
    f.form('torso', spline(H['torso']), 'plain', k=0.5)
    q, b = H.get('arms'), H.get('build', 1.0)
    if not arms:
        S = [q[0][0][0][0], q[1][0][0][0]] if q else [(26.6, 113.6), (100.6, 110.4)]
        arms = [((x, y), (x + d * 8 * b, y + 45 * b), (x + d * 3 * b, y + 88), [v * b for v in (10.6, 9.6, 9, 8.2, 7)]) for (x, y), d in zip(S, (-1, 1))]
    if arms:
        for n, sd, a in (('armF', 1, arms[1]), ('armN', -1, arms[0])):
            sleeve(f, n, a[0], a[1], a[2], sd, 'plain', a[3], on=['torso'], lower=0.4 if sd > 0 else 0)
    f.melt([(12, 94), (46, 94), (38, 108), (28, 114), (12, 114)])
    f.melt([(84, 94), (116, 94), (116, 112), (100, 114), (90, 108)])
    f.at, f.slope, f.lean = H.get('at_head', (0, 0)), 0.0, lean
    x, y = f.at
    f.form('neck', spline(both(H.get('neck', [(64, 78), (54.6, 78), (54, 94), (58, 102), (64, 105)]))), 'skin', k=0.45, lower=1.0)
    F.bare(f, H, mood, True, ['neck', 'torso'])
    s = H.get('stache')
    f.turn = turn
    features(f, dict(H, stache=None, mouths=H.get('mouths0', 'round') if s else H.get('mouths', 'round')), mood, pal, ramps['skin'])
    f.at = (x + turn, y)
    F.nose(f, H, ramps['skin'])
    F.brows(f, H, mood)
    f.at, f.lean = (0, 0), 0.0
    return f
