#!/usr/bin/env python3
"""bust_gent.py: WHAT THE MEN'S BUSTS SHARE since their fourth round (critics' points A to F solved once, for all of them).

  Man(ramps, mid, inner, gain)   the box of the women (bust_lady.Lady: .mass, .wedge, .lean) and: typed pixels lean with the head; .matt keeps a cloth
                                 from shining ({'jacket': (0.8, 0.4)}: past 0.8 steps over its middle only two fifths of the light are left)
  sleeve(f, name, S, E, W, ...)  A. D. one outline from shoulder to cuff: sloped shoulder, a corner at the elbow, tapering; wedge folds from the
                                 armpit and the crease of the elbow. No second round form at the elbow, so no disc of light on it
  hand(f, pose, side, at, deg)   the hands of the passed sheet (bust_arms.HANDS), a man's size, at any wrist; 'bar': closed over a bar that lies across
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
import bust_arms as A  # noqa: E402
import bust_face as F  # noqa: E402
from bust_lady import Lady  # noqa: E402
from bust_men import CH, CW, curve, oval, rgb, spline, tube  # noqa: E402,F401


class Man(Lady):
    matt = {}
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
    pts = [S - o * r0 * 0.95 + (0, -r0 * 0.40), S - o * r0 * 0.2 + (0, -r0 * 0.76), S + o * r0 * 0.56 + (0, -r0 * 0.54), S + o * r0 * 0.96 + (0, r0 * 0.12),
           S + u1 * l1 * 0.46 + n1 * r1, S + u1 * l1 * 0.8 + n1 * r2, E - u1 * r2 * 0.25 + n1 * r2, K, E + u2 * r2 * 0.3 + n2 * r2, E + u2 * l2 * 0.3 + n2 * r3 * 1.03, E + u2 * l2 * 0.68 + n2 * (r3 + r4) / 2, W + n2 * r4, W + n2 * r4,
           W - n2 * r4, W - n2 * r4, E + u2 * l2 * 0.68 - n2 * (r3 + r4) / 2, E + u2 * l2 * 0.36 - n2 * r3, C, C, S + u1 * l1 * 0.6 - n1 * r1 * 0.96, S + u1 * l1 * 0.26 - n1 * r0 * 0.9]
    if n1[0] * side < 0:                                      # it bends the other way: the outer line is the inner one
        raise ValueError('the elbow points inward')
    return [tuple(p) for p in pts], dict(S=S, E=E, W=W, K=K, C=C, u1=u1, u2=u2, n1=n1, n2=n2, l1=l1, l2=l2, r=r, A=S + u1 * l1 * 0.3 - n1 * r0 * 0.85)


def sleeve(f, name, S, E, W, side, mat, r=(10.6, 9.6, 9.0, 8.2, 6.6), on=None, lower=0.0, k=0.7, folds=1.0, cuff=None, group=None, body=None):
    """one arm in cloth. folds: how deep; cuff: (length, mat) a band at the wrist"""
    q, m = limb(S, E, W, side, r)
    s = -side
    f.form(name, spline(q), mat, k=k, lower=lower, group=group or name, cast=((s, 1, 1.0), (s, 3, 0.7)) if on else (), cast_on=on, body=body)
    S, E, W, K, C, A_, u1, u2, n1, n2, l1, l2 = (m[x] for x in ('S', 'E', 'W', 'K', 'C', 'A', 'u1', 'u2', 'n1', 'n2', 'l1', 'l2'))
    e = r[2]
    d = folds
    f.creases(name, [
        ([C, C + (K - C) * 0.34 + u2 * 1.2, C + (K - C) * 0.74], (2.4, 1.7, 0), 1.5 * d),                                  # from the crease to the corner
        ([C - u1 * 3, C - u1 * 7 + n1 * e * 0.7, C - u1 * 9 + n1 * e * 1.35], (1.9, 1.5, 0), 1.3 * d),                       # up over the upper arm
        ([C + u2 * 4, C + u2 * 8.4 + n2 * e * 0.55, C + u2 * 12 + n2 * e * 1.05], (1.7, 1.3, 0), 1.2 * d),                    # down the forearm
        ([C - u1 * 6 + n1 * 1, C - u1 * 11 + n1 * e * 0.7, C - u1 * 14 + n1 * e * 1.2], (0, 1.5, 0), -0.7 * d),
        ([C + (K - C) * 0.12 + u2 * 3.4, C + (K - C) * 0.5 + u2 * 4.4, C + (K - C) * 0.82 + u2 * 3], (0, 1.4, 0), -0.7 * d),
        ([A_, A_ + n1 * r[0] * 0.5 + u1 * 3, A_ + n1 * r[0] * 1.05 + u1 * 10], (2.3, 1.7, 0), 1.3 * d),                       # out of the armpit
        ([A_ + u1 * 7, A_ + n1 * r[0] * 0.5 + u1 * 12, A_ + n1 * r[0] * 0.9 + u1 * 18], (1.5, 1.1, 0), 0.9 * d),
        ([W - u2 * 5 - n2 * r[4], W - u2 * 7 - n2 * 1, W - u2 * 10 + n2 * r[4] * 0.6], (1.4, 1.0, 0), 0.9 * d)])
    if cuff:
        ln, cm = cuff
        f.form(name + '.cuff', tube([tuple(W - u2 * ln), tuple(W + u2 * 0.8)], (r[4] + 1.0, r[4] + 0.7), cap=False), cm, k=0.7, lower=lower - 0.1, cast=((round(u2[0]), round(u2[1]), 1.2),), cast_on=(on or []) + [name])
        f.cuffs[name + '.cuff'] = f.val.copy()
    return m


def recuff(f, name, lower=0.0, mat=None):
    """the cuff again, over the hand that has come after the sleeve"""
    i = [q for q in range(len(f.forms)) if f.forms[q]['name'] == name + '.cuff'][0]
    m = f.masks[name + '.cuff']
    f._put(name + '.cuff2', m, mat or f.forms[i]['mat'], f.cuffs[name + '.cuff'], name + '.cuff', (), None, 0.0, None)


def hang(f, SL, SR, mat, r=(10.6, 9.6, 9.0, 8.4, 7.2), out=7.0, on=None, folds=1.0, k=0.62):
    """the black clothes: both arms down, a little bent, hands below the frame"""
    for n, S, sd, low in (('armF', SR, 1, 0.5), ('armN', SL, -1, 0.0)):
        sleeve(f, n, S, (S[0] + sd * out, S[1] + 45), (S[0] + sd * (out - 6), S[1] + 92), sd, mat, r, on=on, lower=low, folds=folds, k=k)


# ---- hands -----------------------------------------------------------------------------------------------------------------------
# 'bar': the fingers come over a bar that lies across, the back of the hand on top; typed for the arm on the left, its wrist at (0, 0), pointing right
BAR = dict(back=[(-2, -4.6), (4, -8), (11, -9.6), (17.4, -8.4), (20.6, -4), (20.4, 1), (12, 2.4), (4, 3), (-2, 4)],
           fingers=[([(4.4, -1), (5, 4), (5.6, 8)], (2.4, 2.5, 2.0)), ([(9, -1.8), (9.6, 4.4), (9.8, 9.8)], (2.5, 2.6, 2.1)), ([(13.8, -2), (14.4, 4.2), (14.4, 9.8)], (2.5, 2.6, 2.1)), ([(18.4, -1.6), (19, 3.4), (18.8, 8.2)], (2.4, 2.4, 1.9))],
           knuckles=[(5, -3), (9.6, -3.8), (14.2, -4), (18.4, -3.2)])


def _place(side, at, deg, k):
    a = math.radians(deg)
    c, s = math.cos(a) * k, math.sin(a) * k
    return lambda q: [(at[0] - side * (c * x - s * y), at[1] + s * x + c * y) for x, y in q]


def hand(f, pose, side, at, deg=0.0, k=1.14, name=None, on=None, lower=0.0, skin='skin', cut=None, thumb=True, nails=None):
    """pose of bust_arms.HANDS or 'bar', 'fist' (round a shaft that stands up); at: his wrist; deg turns it (+: the fingers go down)"""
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
    d = BAR if pose == 'bar' else A.HANDS[pose]
    wx, wy = (0, 0) if pose == 'bar' else {'hip': (23.4, 180), 'curl': (51.4, 171), 'hug': (51.4, 171.4)}.get(pose, A.WRIST.get(pose))
    P0 = _place(sd, at, deg, k)
    P = lambda q: P0([(x - wx, y - wy) for x, y in q])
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
EYES['small'] = EYES['open']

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
