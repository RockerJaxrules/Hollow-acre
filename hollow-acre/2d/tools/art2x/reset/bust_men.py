#!/usr/bin/env python3
"""bust_men.py: the shared brush box of the MEN's talk-box busts (bust_otto.py, bust_silas.py ...: one file a man).

It grew out of bust_lit.py (volumes lit from the upper left) after two rounds of critics said of the lit forms "what a
rule made". So here a volume is only the ground, and everything one looks at is typed on it as a stroke with a shape:

  form    an outline (or a tube along a line) in a material; its round ground tone comes from its own cushion
  fold    ONE crease of cloth: a sharp edge along a typed line, dark on one side and falling away softly, a lit lip on
          the other; it tapers to nothing at both ends. Two steps deep, broad: never a thin hard glint
  plane   a typed patch one step (or part of one) lighter or darker, for the planes of a face
  lock    ONE lock of hair or beard: a tapering ribbon with its own light side, dark side and one typed light
  rib     the ribs of knitted wool: creases side by side that follow the round of what is under them
  ink     a typed line one pixel wide in chosen tones; px: typed pixels, row by row
  cast    a form's shadow on what is behind it

Tones are kept as fractions and set to the ramp's steps at the very end, so a soft edge becomes one thin step between
two broad ones. Wool may be set in a checker where two steps meet (dith). The line: one pixel of dark brown round the
figure and wherever one form lies over another, with no doubled corner. Every outline, ramp and pixel is ours.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bust_sketch import spline, curve, oval, limb  # noqa: E402,F401
import bust_lit as L  # noqa: E402

CW, CH = 128, 200
GROUND = '#3e3c46'
LINE = '#2a1a10'
MOODS = ('neutral', 'warm', 'laughing', 'worried', 'afraid', 'cold')
MOON = 0.75
LX, LY, LZ = L.LIGHT
rgb = L.rgb


def along(pts, X, Y):
    """for every point: its distance to a typed line, how far along it lies (0..1), and on which side (+1: to the
    right of the way the line runs, as seen on the screen)"""
    best = np.full(X.shape, 1e9)
    t_, sd = np.zeros(X.shape), np.ones(X.shape)
    seg = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    tot, acc = sum(seg) or 1.0, 0.0
    for (ax, ay), (bx, by), l in zip(pts, pts[1:], seg):
        if l < 1e-9:
            continue
        vx, vy = (bx - ax) / l, (by - ay) / l
        s = np.clip((X - ax) * vx + (Y - ay) * vy, 0, l)
        px, py = X - (ax + s * vx), Y - (ay + s * vy)
        d = np.hypot(px, py)
        n = d < best
        best = np.where(n, d, best)
        t_ = np.where(n, (acc + s) / tot, t_)
        sd = np.where(n, np.where(vx * py - vy * px >= 0, 1.0, -1.0), sd)
        acc += l
    return best, t_, sd


def tube(pts, w, n=10, cap=True):
    """the outline of a band along a curve: w = half widths, spread evenly over its length (0 at an end: a point)"""
    P = curve(pts, n)
    seg = np.r_[0, np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])])]
    ts = seg / (seg[-1] or 1)
    ws = np.interp(ts, np.linspace(0, 1, len(w)), w) if len(w) < 3 else smooth(ts, w)
    left, right = [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(i - 1, 0)], P[min(i + 1, len(P) - 1)]
        l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / l, (b[0] - a[0]) / l
        left.append((x + nx * ws[i], y + ny * ws[i]))
        right.append((x - nx * ws[i], y - ny * ws[i]))

    def end(p, q, r):                       # a round cap from side to side past the end p (q: the point before it)
        if r < 0.6 or not cap:
            return []
        a = math.atan2(p[1] - q[1], p[0] - q[0])
        return [(p[0] + r * math.cos(a + math.pi / 2 - math.pi * k / 8), p[1] + r * math.sin(a + math.pi / 2 - math.pi * k / 8)) for k in range(1, 8)]
    return left + end(P[-1], P[-2], ws[-1]) + right[::-1] + end(P[0], P[1], ws[0])


def smooth(ts, w):
    """typed values spread evenly over 0..1, joined by a smooth curve that never leaves their range"""
    w = np.asarray(w, float)
    x = ts * (len(w) - 1)
    i = np.clip(x.astype(int), 0, len(w) - 2)
    f = x - i
    f = f * f * (3 - 2 * f) * 0.5 + f * 0.5
    return w[i] * (1 - f) + w[i + 1] * f


def bell(t, a, b):
    """0 at both ends of 0..1, 1 between a and 1 - b, soft"""
    f = np.clip(np.minimum(t / max(a, 1e-6), (1 - t) / max(b, 1e-6)), 0, 1)
    return f * f * (3 - 2 * f)


class Fig:
    def __init__(self, ramps, mid, inner=None, gain=None, dith=None, line=LINE):
        """mid: the step a surface that faces us squarely takes; gain: how many steps it runs through as it turns"""
        self.ramps, self.mid, self.gain, self.dith = ramps, mid, gain or {}, dith or {}
        self.inner, self.line = inner or {}, line
        self.mats = list(ramps)
        self.own = -np.ones((CH, CW), int)
        self.mat = -np.ones((CH, CW), int)
        self.val = np.zeros((CH, CW))
        self.forms, self.masks, self.ks = [], {}, []
        self.over, self.on = np.zeros((CH, CW, 3), np.uint8), np.zeros((CH, CW), bool)
        ys, xs = np.mgrid[0:CH, 0:CW]
        self.X, self.Y = xs + 0.5, ys + 0.5
        self.extra = np.zeros((CH, CW), np.int8)            # typed ink: 1 + index in self.inks
        self.inks = []
        self.flat = []                                       # the same shapes for the sketch
        self.at = (0.0, 0.0)                                 # where what is typed next is moved to (a head set lower on its neck)
        self.sq = None
        self.open = np.zeros((CH, CW), bool)                 # here one form runs into the next: no line between them

    def _o(self, pts):
        dx, dy = self.at
        if self.sq:                                          # a hat set lower: everything typed is drawn together toward one row
            y0, s = self.sq
            return [(x + dx, y0 + (y - y0) * s + dy) for x, y in pts]
        return [(x + dx, y + dy) for x, y in pts]

    # ---- masks
    def cover(self, polys, soft=0.0):
        im = Image.new('1', (CW * 4, CH * 4), 0)
        d = ImageDraw.Draw(im)
        for p in polys:
            d.polygon([(x * 4, y * 4) for x, y in p], fill=1)
        a = np.array(im, float)
        if soft:
            a = ndimage.gaussian_filter(a, soft * 4)
        return a.reshape(CH, 4, CW, 4).mean((1, 3))

    def where(self, names):
        if names is None:
            return self.own >= 0
        names = [names] if isinstance(names, str) else names
        ok = [i for i, f in enumerate(self.forms) if any(f['name'] == n or f['name'].startswith(n + '.') for n in names)]
        return np.isin(self.own, ok)

    # ---- forms
    def _put(self, name, m, mat, tone, group, cast, cast_on, lower, inner):
        for dx, dy, d in cast:
            sm = L.shift(m, dx, dy) & ~m & (self.own >= 0)
            if cast_on is not None:
                sm &= self.where(cast_on)
            self.val[sm] -= d
        i = len(self.forms)
        self.forms.append(dict(name=name, mat=mat, group=group or name, inner=inner))
        self.own[m], self.mat[m], self.val[m] = i, self.mats.index(mat), (tone - lower)[m]
        self.extra[m] = 0
        self.on[m] = False
        self.masks[name] = m

    def form(self, name, polys, mat, k=1.0, group=None, cast=(), cast_on=None, lower=0.0, clip=None, inner=None, bumps=(), gain=None, body=None):
        """body: other outlines whose round this form takes (a pocket on a coat)"""
        polys = [polys] if isinstance(polys[0][0], (int, float)) else polys
        polys, body = [self._o(p) for p in polys], [self._o(p) for p in body] if body else None
        m = self.cover(polys) >= 0.5
        if clip:
            m &= self.where(clip)
        mss = L.mask_of(body or polys, CW, CH, 2)
        h = k * L.inflate(mss, 2)
        if bumps:
            ys, xs = np.mgrid[0:CH * 2, 0:CW * 2]
            for b in bumps:
                h = h + b((xs + 0.5) / 2, (ys + 0.5) / 2)
        h = ndimage.gaussian_filter(h, 1.0)
        gy, gx = np.gradient(h)
        gx, gy = gx * 2, gy * 2
        v = (-gx * LX - gy * LY + LZ) / np.sqrt(gx * gx + gy * gy + 1)
        v = np.where(mss, v, np.nan).reshape(CH, 2, CW, 2)
        with np.errstate(all='ignore'):
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter('ignore')
                v = np.nanmean(v, (1, 3))
        bad = np.isnan(v)
        if (bad & m).any():
            v = v[tuple(ndimage.distance_transform_edt(bad, return_distances=False, return_indices=True))]
        tone = self.mid[mat] + (gain or self.gain.get(mat, 4.0)) * (np.nan_to_num(v) - LZ)
        self._put(name, m, mat, tone, group, cast, cast_on, lower, inner)
        self.flat.append((polys, mat))
        return m

    def lock(self, name, pts, w, mat, light=(0.35, 0.16, 1.2), group=None, cast=((1, 1, 1.4),), cast_on=None, lower=0.0, inner=None, root=0.0, tip=0.0, gain=None, clip=None):
        """one lock. light: (where along it its one light lies, half its length, how strong), typed for each lock;
        root, tip: how much darker it is where it comes out and at its point"""
        pts = self._o(pts)
        poly = tube(pts, w)
        m = self.cover([poly]) >= 0.5
        if clip:
            m &= self.where(clip)
        P = curve(pts)
        d, t, sd = along(P, self.X, self.Y)
        ww = np.maximum(smooth(t, w) if len(w) > 2 else np.interp(t, (0, 1), w), 0.8)
        u = np.clip(d / ww, 0, 1) * sd
        gx, gy = np.gradient(np.array(P), axis=0).T
        n = np.hypot(gx, gy) + 1e-9
        idx = np.clip((t * (len(P) - 1)).round().astype(int), 0, len(P) - 1)
        nx, ny = -(gy / n)[idx], (gx / n)[idx]                # the way to its right side
        v = 0.92 * u * (nx * LX + ny * LY) + np.sqrt(1 - 0.85 * u * u) * LZ
        tone = self.mid[mat] + (gain or self.gain.get(mat, 4.0)) * (v - LZ)
        tone -= root * np.clip(1 - t / 0.3, 0, 1) + tip * np.clip((t - 0.7) / 0.3, 0, 1)
        if light:
            lit = -np.sign(nx * LX + ny * LY) * u              # < 0: its side toward the light
            c, h, a = light
            tone += a * np.clip(1 - ((t - c - 0.05 * lit) / h) ** 2, 0, 1) * np.clip(1 - ((lit + 0.32) / 0.55) ** 2, 0, 1)
        self._put(name, m, mat, tone, group, cast, cast_on, lower, inner)
        self.flat.append(([poly], mat))
        return m

    def melt(self, poly):
        """no line between two forms inside this outline (a shoulder runs into the chest)"""
        self.open |= self.cover([self._o(poly)]) >= 0.5

    # ---- strokes on what is there
    def fold(self, on, pts, w=5.0, d=1.8, lip=0.7, lw=None, side=1, ends=(0.3, 0.4)):
        P = curve(self._o(pts))
        dist, t, sd = along(P, self.X, self.Y)
        e = bell(t, *ends)
        u = dist * sd * side
        ww, l2 = w * (0.3 + 0.7 * e), (lw or w * 0.7) * (0.3 + 0.7 * e)
        end = np.clip(1 - np.where((t <= 0) | (t >= 1), dist, 0) / 1.5, 0, 1)
        dark = np.where(u >= 0, np.clip(1 - u / ww, 0, 1) ** 0.8, 0)
        lit = np.where(u < 0, np.clip(1 + u / l2, 0, 1), 0)
        self.val += np.where(self.where(on), (lip * lit - d * dark) * e * end, 0)

    def plane(self, on, poly, d, soft=0.6):
        self.val += np.where(self.where(on), d * self.cover([spline(self._o(poly))], soft), 0)

    def glow(self, on, c, rx, ry, d, rot=0.0):
        a = math.radians(rot)
        dx, dy = self.X - c[0] - self.at[0], self.Y - c[1] - self.at[1]
        q = ((dx * math.cos(a) + dy * math.sin(a)) / rx) ** 2 + ((-dx * math.sin(a) + dy * math.cos(a)) / ry) ** 2
        self.val += np.where(self.where(on), d * np.clip(1 - q, 0, 1), 0)

    def dye(self, on, poly, mat, soft=0.0):
        """the same tones in another material (a ruddy cheek)"""
        m = self.where(on) & (self.cover([spline(self._o(poly))], soft) >= 0.5)
        self.mat[m] = self.mats.index(mat)

    def weft(self, on, line, pitch=9.0, w=1.6, d=0.9, dye=None, across=True):
        """a woven check that turns with the cloth: stripes along a typed line (an arm's, a chest's) and across it.
        dye: the material the crossings take (a second colour of the same weave)"""
        P = curve(self._o(line))
        dist, t, sd = along(P, self.X, self.Y)
        L_ = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:]))
        a, b = (dist * sd + 60 * pitch) % pitch < w, (t * L_) % pitch < w
        # past its ends the line runs on straight
        (x0, y0), (x1, y1) = P[-2], P[-1]
        l = math.hypot(x1 - x0, y1 - y0) or 1
        s = (self.X - x1) * (x1 - x0) / l + (self.Y - y1) * (y1 - y0) / l
        b = np.where(s > 0, (L_ + s) % pitch < w, b)
        ok = self.where(on)
        self.val -= np.where(ok, d * (a.astype(float) + (b if across else 0)), 0)
        if dye:
            self.mat[ok & a & b] = self.mats.index(dye)

    def ink(self, pts, cols=LINE, on=None, straight=False):
        """a typed line, one pixel wide, no doubled corner. cols: one colour, or several spread along it"""
        pts = self._o(pts)
        P = pts if straight else curve(pts, 14)
        cells = []
        for (ax, ay), (bx, by) in zip(P, P[1:]):
            k = max(2, int(3 * max(abs(bx - ax), abs(by - ay))) + 1)
            for j in range(k):
                c = (int(math.floor(ax + (bx - ax) * j / k)), int(math.floor(ay + (by - ay) * j / k)))
                if not cells or cells[-1] != c:
                    cells.append(c)
        i = 1
        while i < len(cells) - 1:
            a, b, c = cells[i - 1], cells[i], cells[i + 1]
            if abs(a[0] - c[0]) == 1 and abs(a[1] - c[1]) == 1 and (b[0] in (a[0], c[0]) and b[1] in (a[1], c[1])):
                del cells[i]
            else:
                i += 1
        cols = [cols] if isinstance(cols, str) else cols
        ok = self.where(on)
        for j, (x, y) in enumerate(cells):
            if 0 <= x < CW and 0 <= y < CH and ok[y, x]:
                self.over[y, x] = rgb(cols[min(len(cols) - 1, j * len(cols) // len(cells))])
                self.on[y, x] = True

    def px(self, text, pal, on=None, dx=0, dy=0):
        """typed pixels: 'y x0 letters' or 'y0-y1 x0 letters'; '-' leaves what is there, '~' takes typed ink away"""
        ok, dx, dy = self.where(on), dx + int(self.at[0]), dy + int(self.at[1])
        for ln in text.strip('\n').split('\n'):
            ln = ln.split('|')[0].strip()
            if not ln:
                continue
            ys, x0, row = ln.split()
            y0, y1 = (int(v) for v in ys.split('-')) if '-' in ys else (int(ys), int(ys))
            for y in range(y0 + dy, y1 + dy + 1):
                for i, ch in enumerate(row):
                    x = int(x0) + dx + i
                    if ch == '-' or not (0 <= x < CW and 0 <= y < CH) or not ok[y, x]:
                        continue
                    if ch == '~':
                        self.on[y, x] = False
                    else:
                        self.over[y, x] = rgb(pal[ch])
                        self.on[y, x] = True

    # ---- the picture
    def steps(self):
        chk = ((self.X + self.Y).astype(int) % 2) - 0.5
        n = np.array([len(self.ramps[m]) for m in self.mats])[self.mat]
        di = np.array([self.dith.get(m, 0.0) for m in self.mats])[self.mat]
        st = np.clip(np.floor(self.val + 0.5), 0, n - 1).astype(int)
        edge = np.zeros(st.shape, bool)                      # wool: a checker only where two tones meet, one pixel to each side
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            edge |= (np.roll(st, (dy, dx), (0, 1)) != st) & (np.roll(self.own, (dy, dx), (0, 1)) == self.own)
        di = np.where(edge, di, 0)
        st = np.where(edge, np.clip(np.floor(self.val + 0.5 + di * chk), 0, n - 1).astype(int), st)
        for _ in range(2):                                   # no loose pixel where nothing is woven
            same = np.zeros(st.shape, int)
            nb = []
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                s2, m2 = np.roll(st, (dy, dx), (0, 1)), np.roll(self.mat, (dy, dx), (0, 1))
                ok = m2 == self.mat
                same += ok & (s2 == st)
                nb.append(np.where(ok, s2, -1))
            nb = np.sort(np.stack(nb), 0)
            lone = (same == 0) & (di == 0) & (nb[2] >= 0)
            st = np.where(lone, nb[2], st)
        return st

    def lines(self):
        own = self.own
        grp = {g: i for i, g in enumerate({f['group'] for f in self.forms})}
        g = np.append(np.array([grp[f['group']] for f in self.forms]), -1)[own]
        p = np.pad(own, 1, constant_values=-9)
        pg = np.pad(g, 1, constant_values=-9)
        outer, inner = np.zeros(own.shape, bool), np.zeros(own.shape, bool)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nb = p[1 + dy:CH + 1 + dy, 1 + dx:CW + 1 + dx]
            ng = pg[1 + dy:CH + 1 + dy, 1 + dx:CW + 1 + dx]
            outer |= (own >= 0) & (nb == -1)
            inner |= (own >= 0) & (nb >= 0) & (own > nb) & (g != ng)
        inner &= ~outer & ~self.open
        ln = outer | inner

        def at(y, x):
            return 0 <= y < CH and 0 <= x < CW and ln[y, x]
        for y, x in zip(*np.nonzero(ln)):                    # a doubled corner goes back to its form
            for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                iy, ix = y - dy, x - dx
                if at(y, x + dx) and at(y + dy, x) and 0 <= iy < CH and 0 <= ix < CW and own[iy, ix] == own[y, x] and not ln[iy, ix] \
                        and own[y, ix] == own[y, x] and own[iy, x] == own[y, x] and not ln[y, ix] and not ln[iy, x]:
                    ln[y, x] = False
                    break
        return outer & ln, inner & ln

    def render(self):
        im = np.zeros((CH, CW, 4), np.uint8)
        st = self.steps()
        for i, m in enumerate(self.mats):
            pal = np.array([rgb(c) + (255,) for c in self.ramps[m]], np.uint8)
            q = (self.mat == i) & (self.own >= 0)
            im[q] = pal[st[q]]
        outer, inner = self.lines()
        for i, f in enumerate(self.forms):
            im[inner & (self.own == i)] = rgb(f['inner'] or self.inner.get(f['mat'], self.line)) + (255,)
        im[outer] = rgb(self.line) + (255,)
        on = self.on & ~outer & (self.own >= 0)
        im[on, :3], im[on, 3] = self.over[on], 255
        return im

    def sketch(self, k=4):
        """the drawing: the same shapes flat, one line round each, the features as typed"""
        im = Image.new('RGB', (CW * k, CH * k), GROUND)
        d = ImageDraw.Draw(im)
        for polys, mat in self.flat:
            for p in polys:
                q = [(x * k, y * k) for x, y in p]
                d.polygon(q, fill=self.ramps[mat][int(round(self.mid[mat]))])
                d.line(q + q[:1], fill=self.line, width=3, joint='curve')
        a = np.array(im)
        big = np.kron(self.on, np.ones((k, k), bool))
        a[big] = np.kron(self.over, np.ones((k, k, 1), np.uint8))[big]
        return Image.fromarray(a)


# ---- the hands of the passed arm and hand sheet (bust_arms.py), for a man: a fifth broader, in this box's light.
# Each is typed along its own axis: x from the wrist to the fingertips, y across, the thumb's side above. One plane for the back, ONE shape for
# four closed fingers with two dividing lines on it, the little finger shorter, the thumb seen or behind something.
PAWS = {
    'flat': dict(back=[(-1, -4.4), (4, -6.4), (10, -7.2), (14.6, -5.6), (15.6, 0), (13.4, 5), (7, 6.4), (0, 5)],
                 fingers=[(12.6, -7), (19, -6.4), (25.4, -4), (27.6, -1.4), (26.6, 1), (24.6, 2.2), (24, 4.2), (20, 6), (14.6, 6.4), (10.6, 5.4)],
                 lines=[[(15.6, -2.8), (21, -2), (26.4, 0.2)], [(14.8, 1.8), (19.6, 2.6), (24, 3.2)]], thumb=[(4, -4.6), (9.6, -8.4), (15.6, -9.8)], tw=(2.7, 2.7, 1.9)),
    # the fingers go round something that stands across the hand: a strap, a shaft, a lapel
    'curl': dict(back=[(-1, -5), (4, -7), (10, -8), (14, -6.6), (15, 0), (13.4, 6), (7, 7.2), (0, 5.4)],
                 fingers=[(11.6, -8), (17.4, -8), (20.8, -5), (21.6, -0.6), (20.8, 4), (18, 7.4), (13.4, 7.8), (10.6, 5.6)],
                 lines=[[(13.6, -3), (17.6, -3.4), (21, -2.8)], [(13.4, 2.4), (17.4, 2.6), (20.6, 3)]], thumb=[(4.4, -5), (9.4, -10), (15.4, -11.6)], tw=(3, 2.9, 2.1)),
    # the hand comes along a bar and closes over it: the bar runs on the line y = 0, the fingers hang down in front of it
    'grip': dict(back=[(-1, -6.4), (5, -9.4), (12, -10), (18.4, -8), (21.4, -3), (20.6, 1.4), (12, 2.8), (4, 3), (-1, 3.4)],
                 fingers=[(2.4, 0), (11, -1.6), (21, -2.6), (22.4, 2.6), (21.4, 7.4), (17.6, 10.6), (11.6, 11.4), (6, 9.8), (2.8, 6)],
                 lines=[[(9, 1), (9.4, 6), (9.2, 11)], [(15.4, 0.4), (16, 6), (15.6, 10.6)]], thumb=None, tw=None),
}


def paw(f, name, pose, at, rot=0.0, s=(1.0, 1.0), flip=False, on=None, lower=0.0, thumb=True, skin='skin', sk0=None, cast=((0, 1, 1.4), (1, 2, 0.8))):
    """a hand of the sheet at the wrist `at`; rot: the way it points, in degrees (0: to the right, 90: down); flip: its thumb on the other side of that line"""
    d, a = PAWS[pose], math.radians(rot)
    ca, sa, k = math.cos(a), math.sin(a), -1 if flip else 1

    def P(q):
        return [(at[0] + x * s[0] * ca - k * y * s[1] * sa, at[1] + x * s[0] * sa + k * y * s[1] * ca) for x, y in q]
    r, on = f.ramps[skin], list(on or [])
    sk0 = sk0 or r[0]
    f.form(name, spline(P(d['fingers'])), skin, k=0.6, group=name, inner=sk0, lower=lower, cast=cast, cast_on=on)
    fg = name + '.back'
    for q in d['lines']:                                     # each finger is round: a shade below its line, a light above the next
        f.fold(name, P(q), w=2.6, d=0.9, lip=0.9, side=1, ends=(0.02, 0.02))
    f.form(fg, spline(P(d['back'])), skin, k=0.55, group=name, inner=sk0, lower=lower - 0.15)
    for q in d['lines']:
        f.ink(P(q), [r[1], sk0, sk0], on=name)
    n = d['lines'][0][0], d['lines'][1][0]
    if pose == 'grip':
        kn = [(5.4, -1.6), ((n[0][0] + n[1][0]) / 2, -2.6), (18.6, -2.4)]
    else:
        kn = [(n[0][0] - 1, n[0][1] - 2.4), ((n[0][0] + n[1][0]) / 2 - 1, (n[0][1] + n[1][1]) / 2), (n[1][0] - 1, n[1][1] + 2.2)]
    for x, y in P(kn):                                       # the knuckles
        f.glow(name, (x, y), 2.0, 1.6, 1.0)
    if thumb and d['thumb']:
        f.form(name + '.th', tube(P(d['thumb']), [w * min(abs(v) for v in s) for w in d['tw']]), skin, k=0.9, group=name + 't', inner=sk0, lower=lower, cast=cast, cast_on=on + [name])
    return P


def clasped(f, at, s=(1.15, 1.1), on=None, skin='skin', sk0=None):
    """two folded hands, their middle at `at`: the right one of the picture under, the left one closed over it, one thumb across the other"""
    def P(q):
        return [(at[0] + x * s[0], at[1] + y * s[1]) for x, y in q]
    r, on = f.ramps[skin], list(on or [])
    sk0 = sk0 or r[0]
    c = dict(inner=sk0, cast=((0, 1, 1.4), (0, 2, 0.8)))
    f.form('claspR', spline(P([(15, -3), (10, -7.6), (3, -8), (-3, -4), (-5, 3), (-2, 9), (5, 11), (11, 8), (15, 3.6)])), skin, k=0.6, group='claspR', lower=0.6, cast_on=on, **c)
    f.form('claspL', spline(P([(-3, -6), (4, -5), (10, -1.6), (12.4, 2), (11.6, 5), (8.6, 6), (7, 8.6), (2, 9.4), (-4, 8)])), skin, k=0.6, group='claspL', cast_on=on + ['claspR'], **c)
    for q in ([(1, -0.8), (6, 0.4), (11.4, 3)], [(0, 3.8), (4, 5), (8.4, 6.4)]):
        f.fold('claspL', P(q), w=2.6, d=0.9, lip=0.9, ends=(0.02, 0.02))
    f.form('claspL.back', spline(P([(-14, -1), (-10.6, -6), (-4.6, -7.4), (0, -5), (2, 0), (0, 5.6), (-5, 8), (-11, 6), (-14, 4)])), skin, k=0.55, group='claspL', lower=-0.15, cast_on=on, **c)
    for q in ([(1, -0.8), (6, 0.4), (11.4, 3)], [(0, 3.8), (4, 5), (8.4, 6.4)]):
        f.ink(P(q), [r[1], sk0, sk0], on='claspL')
    for n, q, w in (('claspR.th', [(9, -6.6), (5, -9.6), (0.4, -10.6)], (2.5, 2.4, 1.9)), ('claspL.th', [(-8, -5), (-3, -7.6), (2.4, -7.6)], (2.8, 2.6, 2.0))):
        f.form(n, tube(P(q), w), skin, k=0.9, group=n, cast_on=on + ['claspR', 'claspL'], **c)
    for x, y in P([(0, -3.6), (1, 1.4), (-1, 5.6)]):
        f.glow('claspL', (x, y), 2.0, 1.6, 1.0)


def bone(f, on, at, side=-1):
    """a bare elbow is a corner with a bone on it: a light, and a shade below it"""
    f.glow(on, at, 3.0, 2.6, 1.3)
    f.glow(on, (at[0] - side * 1.6, at[1] + 4.6), 4.0, 2.2, -1.3)


def arm_down(f, name, S, side, mat, r=(11, 10.6, 7.8), skin='skin', cuff=True, out=0.0, lower=0.0):
    """an arm hanging at his side (the mourning clothes): shoulder, elbow, wrist, the hand cut by the frame below the wrist.
    side: -1 his near arm (the picture's left), +1 the far one"""
    x, y = S
    ex, ey = x + side * (8 + out), y + 46
    f.form(name + '.up', tube([S, (x + side * 4.6, y + 16), (x + side * (7 + out), y + 32), (ex, ey)], (r[0], r[0] * 1.02, r[1], r[1])), mat, group=name, lower=lower)
    f.form(name + '.low', tube([(ex, ey - 4), (ex + side * 0.6, ey + 13), (ex - side * 2, 189)], (r[1], r[1] * 0.93, r[2])), mat, group=name, lower=lower)
    f.fold(name, [(x - side * 6, y + 10), (x - side * 1, y + 18), (x + side * 7, y + 22)], w=6, d=1.5, lip=0.7, side=side, ends=(0.1, 0.7))
    f.fold(name, [(ex - side * 11, ey - 2), (ex - side * 3, ey + 4), (ex + side * 6, ey + 4)], w=6, d=1.7, lip=0.8, side=side, ends=(0.1, 0.6))
    f.fold(name, [(ex - side * 10, ey + 10), (ex - side * 3, ey + 15), (ex + side * 6, ey + 14)], w=5, d=1.3, lip=0.6, side=side, ends=(0.1, 0.6))
    hx = ex - side * 2.4
    f.form(name + '.hand', spline([(hx - 6, 192), (hx + 6, 192), (hx + 8, 199), (hx + 7, 212), (hx - 7, 212), (hx - 8, 199)]), skin, k=0.8, group=name + 'h', lower=lower)
    f.ink([(hx - side * 2, 195), (hx - side * 4.4, 202)], f.ramps[skin][1], on=name + '.hand')
    if cuff:
        f.form(name + '.cuff', tube([(hx + side * 0.6, 185), (hx, 193)], (r[2] + 0.8, r[2] + 0.5), cap=False), mat, group=name + 'c', cast=((0, 1, 1.0),), cast_on=name + '.hand', lower=lower)


def cli(g):
    """what every man's file can do: sketch <out> [refs], look <out> [k x0 y0 x1 y1 face wear], measures, judge <folder>, install"""
    cmd, a = (sys.argv[1] if len(sys.argv) > 1 else 'measures'), sys.argv[2:]
    build = g['build']
    if cmd == 'measures':
        print(g['MEASURES'])
    elif cmd == 'sketch':
        f = build()
        row([f.sketch(2), up(f.render(), 2)] + [up(ref(p), 2) for p in a[1:]], 12).save(a[0])
    elif cmd == 'look':
        im = build(*a[6:]).render()
        k, x0, y0, x1, y1 = [int(v) for v in a[1:6]] if len(a) > 5 else (4, 0, 0, 128, 200)
        row([up(im[y0:y1, x0:x1], k), up(im, 1)]).save(a[0])
    elif cmd == 'judge':
        judge(a[0], build().render(), g['PID'], g['NAME'], g['SAYS'], BRIEF % (g['WHO'], g['NAME']), g['HEADBOX'])
    elif cmd == 'install':
        install(g['PID'], build)


BRIEF = '''Portraits for the talk box of a 2D pixel-art farming game with a horror story. A portrait stands, unframed, on the talk box while the
person speaks; one art pixel is 2 to 4 screen pixels. The game is dark at night and its people are drawn to be good to look at.

This one: %s
The name on the talk box is %s.

In the folder: piece_k and piece_x, two portraits of him, and other pieces of other people; every one at 1x and 3x on the same
ground. piece_k also at night, in grey, its face at 6x, and in the talk box on frames of the game (box_*: ignore the scenery).

Look cold, one piece at a time, first at 1x, then at 3x. For every piece: a score out of 10 for LOOK (would you like to meet him; is he a
person) and one for CRAFT (drawing, light, cloth, hands, line). Then the three things that hurt each piece most, with x and y in
the art's own pixels and what you would do there. Say BLOCKING for anything that must not ship: a deformed limb or face, a thing
nobody holds, a face that is ugly by accident, clothing or skin that looks like wet leather, plastic or a sore. Last: which pieces
would you put in the same game.
'''


# ---- sheets ----------------------------------------------------------------------------------------------------------------
def on_ground(a, g=GROUND):
    im = Image.new('RGBA', (a.shape[1], a.shape[0]), g)
    im.alpha_composite(Image.fromarray(a))
    return im.convert('RGB')


def row(ims, gap=8, g=GROUND):
    H = max(i.height for i in ims)
    sh = Image.new('RGB', (sum(i.width for i in ims) + gap * (len(ims) + 1), H + 2 * gap), g)
    x = gap
    for i in ims:
        sh.paste(i, (x, gap + H - i.height))
        x += i.width + gap
    return sh


def ref(path):
    r = Image.open(path).convert('RGBA')
    return np.array(r.crop(r.getbbox()))


def up(a, k):
    im = a if isinstance(a, Image.Image) else on_ground(a)
    return im.resize((im.width * k, im.height * k), Image.NEAREST)


def moon(a, lift=()):
    """a bust at night: three quarters of the game's moon grade, as the first artist's; lift: colours kept a little up"""
    import bust as B
    n = B.night(a).astype(float)
    out = a.astype(float) + (n - a.astype(float)) * MOON
    for c in lift:                                           # a colour, or (a colour, how much): a light that burns keeps its own glow
        c, d = c if isinstance(c, tuple) else (c, (14.0, 15.0, 24.0))
        out[np.all(a[..., :3] == np.array(rgb(c)), -1), :3] += d
    out[..., 3] = a[..., 3]
    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def six(build, **kw):
    return np.concatenate([build(face=m, **kw).render() for m in MOODS], 1)


def install(pid, build, mourning=True):
    """spr/v3/portraits/<id>.png and _night, _mourning, _mourning_night (768 x 200: neutral, warm, laughing, worried, afraid, cold)"""
    out = os.path.join(HERE, '..', '..', '..', 'spr', 'v3', 'portraits')
    os.makedirs(out, exist_ok=True)
    day = six(build)
    lift = getattr(build, 'lift', ())
    done = {'': day, '_night': moon(day, lift)}
    if mourning:
        done['_mourning'] = six(build, wear='mourning')
        done['_mourning_night'] = moon(done['_mourning'], lift)
    for k, a in done.items():
        assert a.shape == (CH, CW * 6, 4), a.shape
        p = os.path.join(out, pid + k + '.png')
        Image.fromarray(a).save(p + '.tmp', format='PNG', optimize=True)      # whole or not at all
        os.replace(p + '.tmp', p)
    print('installed', pid, sorted(done))


def judge_set(out, men, who):
    """several men in one critics' folder, from the installed sheets: piece_k<n> new, piece_x<n> today's; no names anywhere"""
    import bust as B
    os.makedirs(out, exist_ok=True)
    src, dark = os.path.join(HERE, '..', '..', '..', 'spr', 'v3', 'portraits'), '#10121e'
    for i, pid in enumerate(men, 1):
        sh = {k: np.array(Image.open(os.path.join(src, pid + k + '.png')).convert('RGBA')) for k in ('', '_night', '_mourning')}
        a, n, m = [sh[k][:, :CW] for k in ('', '_night', '_mourning')]
        old = B.today(pid, 'neutral')
        for k in (1, 3):
            row([up(a, k)]).save(os.path.join(out, 'piece_k%d_%dx.png' % (i, k)))
            row([up(old, k)]).save(os.path.join(out, 'piece_x%d_%dx.png' % (i, k)))
        row([on_ground(n, dark).resize((CW * 3, CH * 3), Image.NEAREST)], g=dark).save(os.path.join(out, 'piece_k%d_night_3x.png' % i))
        row([up(m, 3)]).save(os.path.join(out, 'piece_k%d_black_3x.png' % i))
        row([up(B.grey(a), 3)]).save(os.path.join(out, 'piece_k%d_grey_3x.png' % i))
        row([up(sh[''][8:112, CW * j + 28:CW * j + 100], 3) for j in range(6)], 4).save(os.path.join(out, 'piece_k%d_faces_3x.png' % i))
    row([up(np.array(Image.open(os.path.join(src, p + '.png')).convert('RGBA'))[:, :CW], 2) for p in men]).save(os.path.join(out, 'all_k_2x.png'))
    open(os.path.join(out, 'brief.txt'), 'w').write((BRIEF_SET % '\n'.join('  %d: %s' % (i, w) for i, w in enumerate(who, 1))).strip() + '\n')
    print('wrote', out, len(os.listdir(out)), 'files')


BRIEF_SET = '''Portraits for the talk box of a 2D pixel-art farming game with a horror story. A portrait stands, unframed, on the talk box while the
person speaks; one art pixel is 2 to 4 screen pixels. The game is dark at night and its people are drawn to be good to look at.

The men, by number:
%s

In the folder, for each number: piece_k and piece_x, two portraits of the same man at 1x and 3x on the same ground; piece_k also at
night, in grey, in the black clothes of a funeral, and its six faces (neutral, warm, laughing, worried, afraid, cold). all_k_2x: the
men side by side. There may be other pieces of other people.

Look cold, one piece at a time, first at 1x, then at 3x. For every piece: a score out of 10 for LOOK (would you like to meet him; is he a
person) and one for CRAFT (drawing, light, cloth, hands, line). Then the three things that hurt each piece most, with x and y in
the art's own pixels and what you would do there. Say of each face of the six whether it says what it should. Say BLOCKING for anything
that must not ship: a deformed limb or face, a thing nobody holds, a face that is ugly by accident, clothing or skin that looks like wet
leather, plastic or a sore. Last: which pieces would you put in the same game.
'''


def judge(out, a, pid, name, line, brief, head):
    """the critics' folder, read cold: piece_k is this bust, piece_x today's portrait; no labels, no names"""
    import bust as B
    import bust_f as BF
    os.makedirs(out, exist_ok=True)
    dark = '#10121e'
    x0, y0, x1, y1 = head
    today = B.today(pid, 'neutral')
    for k in (1, 3):
        row([up(a, k)]).save(os.path.join(out, 'piece_k_%dx.png' % k))
        row([up(today, k)]).save(os.path.join(out, 'piece_x_%dx.png' % k))
    row([on_ground(moon(a), dark).resize((CW * 3, CH * 3), Image.NEAREST)], g=dark).save(os.path.join(out, 'piece_k_night_3x.png'))
    row([up(a[y0:y1, x0:x1], 6)]).save(os.path.join(out, 'piece_k_face_6x.png'))
    row([up(B.grey(a), 3)]).save(os.path.join(out, 'piece_k_grey_3x.png'))
    src = os.path.join(os.path.dirname(os.path.abspath(out)), B.STILLS)
    for n, (still, v) in sorted(B.stills(src).items()):
        dpr = v.get('dpr', 1)
        args = ([q * dpr for q in v['box']], v['su'] * dpr, name, line)
        kw = dict(fs=v.get('fs', 18), ns=v.get('ns', 15), pad=tuple(v.get('pad', (14, 12))))
        day = B.lit(a, tuple(v['light'])) if v.get('light') else a
        B.chat_box(still, *args, day, BF.CHAT_SCALE[n] * dpr, **kw).save(os.path.join(out, 'piece_k_box_%s_day.png' % n))
        fr = Image.fromarray(B.night(np.array(still.convert('RGBA'))))
        B.chat_box(fr, *args, moon(a), BF.CHAT_SCALE[n] * dpr, **kw).save(os.path.join(out, 'piece_k_box_%s_night.png' % n))
    open(os.path.join(out, 'brief.txt'), 'w').write(brief.strip() + '\n')
    print('wrote', out, len(os.listdir(out)), 'files')
