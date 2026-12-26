#!/usr/bin/env python3
"""HAIR AS LOCKS, typed by hand from an empty canvas, for the talk-box busts (docs/PORTRAITS_NEW.md, stage 4).

No light is worked out here. A lock is typed as its two edges from root to tip; what lies on it is typed in the lock's own
measure: u across (0 its left edge, 1 its right), t along (0 the root, 1 the tip). So a strand's dark line and a light turn
with the lock. What the reference does, counted: one main tone on about 60 parts in 100; five or six locks fan out from ONE
point, the parting; between them a dark line of one pixel, two at the root, that fades before the tip; light ONLY where the
lock bends, 8 to 14 px long, 2 to 3 wide, a hot core of 3 to 5; single curved tips.

  h = Hair(W, H, ramp, tips)          ramp: seven tones, dark to light (3 is THE TONE); tips: the same for dyed ends, or None
  h.lock(left, right, dark=[(t, u)..], lite=[(t, u)..], lines=[(u0, u1, t0, t1, tone, w)..], lights=[(u, t0, t1, w)..])
  h.back(points, tone)                the hair behind the neck, one flat dark
  h.paint(rgba)                       laid over a bust; the outline is one pixel of the silhouette's line
"""
import math

import numpy as np
from PIL import Image, ImageDraw

from bust_sketch import spline, curve

NONE = -1


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def smooth(pts, n=80):
    """a typed row of points as a smooth line of n points, evenly spaced along its length"""
    p = np.array(curve(pts), float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]


class Hair:
    def __init__(self, W, H, ramp, tips=None, line='#2e1a01', fade=14.0, strand=3.0):
        self.W, self.H = W, H
        self.ramp, self.tips, self.line, self.fade = [rgb(c) for c in ramp], tips and [rgb(c) for c in tips], rgb(line), fade
        self.tone = np.full((H, W), NONE, int)
        self.melt = None                           # or two typed ramps: the hair a third and two thirds dyed
        self.strand = strand                       # how much earlier or later each strand's colour begins, px
        self.dye = np.zeros((H, W), int)          # 0 hair, 1 and 2 the melt, 3 the dyed end
        self.mine = np.full((H, W), NONE, int)       # which lock a pixel belongs to
        self.cast = np.zeros((H, W), bool)          # where hair throws its shadow on what isn't hair
        self.behind = np.full((H, W), NONE, int)     # hair that lies behind her body
        self.n = 0

    def _in(self, x, y):
        return 0 <= x < self.W and 0 <= y < self.H

    def back(self, pts, tone=1, sharp=False, behind=True):
        im = Image.new('1', (self.W, self.H), 0)
        ImageDraw.Draw(im).polygon(pts if sharp else spline(pts), fill=1)
        m = np.array(im, dtype=bool)
        if behind:
            self.behind = np.where(m, tone, self.behind)
            return m
        self.tone[m], self.mine[m], self.dye[m] = tone, self.n, 0
        self.n += 1
        return m

    def lock(self, left, right, dark=((0, .86), (.3, .74), (.7, .70), (1, .6)), lite=(), lines=(), lights=(), base=3, dye=True,
             shadow=2, gap=(1, 0), tone_dark=2):
        """gap: the tone of its line on the left and on the right edge (None: no line there); shadow: how far it darkens
        the hair behind it on the side away from the light"""
        W, H = self.W, self.H
        A, B = smooth(left), smooth(right)
        poly = [tuple(p) for p in A] + [tuple(p) for p in B[::-1]]
        im = Image.new('1', (W, H), 0)
        ImageDraw.Draw(im).polygon(poly, fill=1)
        m = np.array(im, dtype=bool)
        # each pixel's place in the lock
        U, V, D = np.zeros((H, W)), np.zeros((H, W)), np.full((H, W), 1e9)
        mid = (A + B) / 2
        ln = float(np.hypot(*np.diff(mid, axis=0).T).sum())
        ys, xs = np.nonzero(m)
        us, ts = np.linspace(0, 1, 41), np.linspace(0, 1, 80)
        pts = A[None] * (1 - us[:, None, None]) + B[None] * us[:, None, None]           # u, t, xy
        flat = pts.reshape(-1, 2)
        for y, x in zip(ys, xs):
            k = int(np.argmin((flat[:, 0] - x) ** 2 + (flat[:, 1] - y) ** 2))
            U[y, x], V[y, x] = us[k // 80], ts[k % 80]
        # what is behind it takes its shadow (down and right)
        hid = self.tone >= 0
        for k in range(1, shadow + 1):
            sh = np.zeros((H, W), bool)
            sh[min(k, H):, k:] = m[:H - k, :W - k]
            sh |= np.roll(m, k, axis=1) & (np.arange(W) >= k)
            hit = sh & ~m & hid
            self.tone[hit] = np.minimum(self.tone[hit], 1 if k == 1 else 2)
        c = np.zeros((H, W), bool)
        c[2:, 1:] = m[:-2, :-1]
        self.cast = (self.cast | c) & ~m
        me = self.n
        self.n += 1
        t = np.full((H, W), base)
        S_ = np.linspace(0, 1, 80)

        def at(u, s):
            f = min(max(s, 0), 1) * 79
            i = min(int(f), 78)
            a, b = A[i] + (A[i + 1] - A[i]) * (f - i), B[i] + (B[i + 1] - B[i]) * (f - i)
            return a * (1 - u) + b * u

        def area(q):
            im = Image.new('1', (W, H), 0)
            ImageDraw.Draw(im).polygon([(round(x), round(y)) for x, y in q], fill=1)
            return np.array(im, dtype=bool) & m

        def side(us_, far):
            """the part of the lock between a typed line (t, u) and one of its edges"""
            uu = np.interp(S_, [q[0] for q in us_], [q[1] for q in us_])
            on = [i for i in range(80) if abs(uu[i] - far) > .02]
            if len(on) < 2:
                return np.zeros((H, W), bool)
            return area([at(uu[i], S_[i]) for i in on] + [at(far, S_[i]) for i in on[::-1]])
        t[side(dark, 1)] = tone_dark
        if lite:
            t[side(lite, 0)] = base + 1
        self.tone[m], self.mine[m], self.dye[m] = t[m], me, 0

        def lens(u0, u1, t0, t1, w):
            """a long tapered mark along the lock: w px at its belly, a point at both ends"""
            n = 24
            P, Q = [], []
            for i in range(n + 1):
                f = i / n
                p = at(u0 + (u1 - u0) * f, t0 + (t1 - t0) * f)
                a = at(1, t0 + (t1 - t0) * f) - at(0, t0 + (t1 - t0) * f)
                a = a / (np.hypot(*a) + 1e-6)
                r = max(w - 1, 0) / 2 * math.sin(math.pi * f) ** .6
                P.append(p - a * r)
                Q.append(p + a * r)
            im = Image.new('1', (W, H), 0)
            d = ImageDraw.Draw(im)
            d.line([(round(x), round(y)) for x, y in P], fill=1)
            d.line([(round(x), round(y)) for x, y in Q], fill=1)
            d.polygon([(round(x), round(y)) for x, y in P + Q[::-1]], fill=1)
            return np.array(im, dtype=bool) & (self.mine == me)
        for u0, u1, t0, t1, tone, w in lines:
            self.tone[lens(u0, u1, t0, t1, w)] = tone
        for u, t0, t1, w in lights:              # each light: a long lens, its core a third of it
            self.tone[lens(u, u, t0, t1, w)] = 5
            if w >= 2:
                d = (t1 - t0) * .3
                self.tone[lens(u, u, t0 + d, t1 - d, w - 1)] = 6
        # its edges
        for side, tn in ((-1, gap[0]), (1, gap[1])):
            if tn is None:
                continue
            for y, x in zip(ys, xs):
                xx = x + side
                if not self._in(xx, y) or m[y, xx]:
                    continue
                if (U[y, x] < .5) == (side < 0) and V[y, x] < .97 and self.tone[y, xx] >= 0:
                    self.tone[y, x] = min(self.tone[y, x], tn)
        # the dyed end: it fades in over the last px of the lock, each strand a little earlier or later than the next
        if dye and self.tips:
            left_px = (1 - V) * ln + self.strand * np.sin(U * 9.0 + me)
            for lim, d in ((self.fade * 1.5, 1), (self.fade * 1.1, 2), (self.fade * .75, 3)):
                self.dye[m & (left_px < lim)] = d
        return m

    def rgb_of(self, y, x):
        t, d = self.tone[y, x], self.dye[y, x]
        a = np.array(self.ramp[t], float)
        if d and self.tips:
            if d < 3 and self.melt:                # typed tones for the melt, where a mixture of the two would be mud
                return rgb(self.melt[d - 1][t])
            a += (np.array(self.tips[t], float) - a) * d / 3.0
        return tuple(int(round(v)) for v in a)

    def paint(self, rgba, line=True):
        """laid over a bust (rgba). The silhouette's line goes round it where nothing lies behind"""
        H, W = self.H, self.W
        out = rgba.copy()
        for y, x in zip(*np.nonzero((self.behind >= 0) & (rgba[..., 3] == 0))):
            out[y, x] = self.ramp[self.behind[y, x]] + (255,)
        m = self.tone >= 0
        full = m | (rgba[..., 3] > 0) | (self.behind >= 0)
        for y, x in zip(*np.nonzero(m)):
            out[y, x] = self.rgb_of(y, x) + (255,)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if line else ():
                if self._in(x + dx, y + dy) and not full[y + dy, x + dx]:
                    out[y, x] = (self.line if self.dye[y, x] < 2 else self.tips[0]) + (255,)
                    break
        return out
