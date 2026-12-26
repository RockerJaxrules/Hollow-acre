#!/usr/bin/env python3
"""A TALK-BOX BUST OUT OF TYPED SHAPES (docs/PORTRAITS_NEW.md): no light is worked out by a rule. Every form is an outline in the
cell's px with the step it starts from and typed planes on it (lit from the upper left); hair is locks (bust_locks.py); the face is
typed as pixels.

THE HEAD'S MEASURE (Face): the face is laid out from the front, both halves the same, and turned as one: a feature x px beside the
middle line of a face of half width R stands at R sin(x / R + turn). So the far eye is as much smaller as the turn makes it, both
eyes lie on one line, and nose, mouth and chin stand on the face's own middle line. Y runs down from the eye line.

  t = Typed(ramps)
  t.shape(name, outline, material, base, planes=[(step, outline)..], shadow=[(dx, dy, drop)..], line=None)
  t.px(text, letters, dx, dy)      rows 'y x0 letters' ('y0-y1': the row on each)
  t.hair(Hair)                     locks laid over what is there
  t.done()                         the silhouette's line, then the rgba
"""
import math

import numpy as np
from PIL import Image, ImageDraw

from bust_kit import limb
from bust_sketch import spline

CW, CH = 128, 200
LINE = '#2e1a01'


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def mask(pts, sharp=False):
    im = Image.new('1', (CW, CH), 0)
    ImageDraw.Draw(im).polygon([tuple(p) for p in (pts if sharp else spline(pts))], fill=1)
    return np.array(im, dtype=bool)


def moved(m, dx, dy):
    o = np.zeros_like(m)
    H, W = m.shape
    o[max(dy, 0):min(H, H + dy), max(dx, 0):min(W, W + dx)] = m[max(-dy, 0):min(H, H - dy), max(-dx, 0):min(W, W - dx)]
    return o


class Face:
    def __init__(self, cx, eye_y, R=19.0, turn=12.0, tilt=0.0):
        self.cx, self.ey, self.R, self.turn, self.tilt = cx, eye_y, R, math.radians(turn), math.radians(tilt)

    def x(self, x, deep=0.0):
        """a point x px beside the middle line, seen from the front (deep: how far it stands out of the face, a nose), as turned"""
        a = max(-math.pi / 2, min(math.pi / 2, x / self.R + self.turn))
        return self.R * math.sin(a) + deep * math.sin(self.turn)

    def at(self, x, y, deep=0.0):
        return self.put(self.x(x, deep), y)

    def put(self, x, y):
        """a point typed in the turned head's own px (0, 0: the head's axis on the eye line) in the cell"""
        c, s = math.cos(self.tilt), math.sin(self.tilt)
        return (self.cx + x * c - y * s, self.ey + x * s + y * c)

    def pts(self, q):
        return [self.put(*p) for p in q]


class Typed:
    def __init__(self, ramps, line=LINE):
        self.ramps = {k: [rgb(c) for c in v] for k, v in ramps.items()}
        self.line = rgb(line)
        self.mats = list(ramps)
        self.mat = np.full((CH, CW), -1, int)
        self.step = np.zeros((CH, CW), int)
        self.im = np.zeros((CH, CW, 4), np.uint8)
        self.m = {}

    def _show(self, m):
        for y, x in zip(*np.nonzero(m)):
            if self.mat[y, x] >= 0:
                self.im[y, x] = self.ramps[self.mats[self.mat[y, x]]][self.step[y, x]] + (255,)

    def drop(self, m, by=1, floor=0):
        """what lies under this mask goes by steps into the shade"""
        k = m & (self.mat >= 0)
        self.step[k] = np.maximum(self.step[k] - by, np.minimum(self.step[k], floor))
        self._show(k)

    def shape(self, name, pts, mat, base, planes=(), shadow=(), line=0, sharp=False, clip=None):
        """line: the step of its own ramp its edge takes where it lies over another form (None: no line)"""
        ms = [mask(q, sharp) for q in (pts if isinstance(pts[0], list) else [pts])]
        m = np.logical_or.reduce(ms)
        if clip is not None:
            m &= self.m[clip]
        for dx, dy, by in shadow:
            self.drop(moved(m, dx, dy) & ~m, by)
        under = self.im[..., 3] > 0
        self.mat[m], self.step[m] = self.mats.index(mat), base
        self.m[name] = m
        self.planes(name, planes)
        if line is not None:
            e = np.zeros_like(m)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                e |= m & ~moved(m, dx, dy) & moved(under & ~m, dx, dy)
            self.step[e] = line
        self._show(m)
        return m

    def planes(self, name, qs, sharp=False):
        own = self.m[name] & (self.mat >= 0)
        for st, q in qs:
            self.step[own & mask(q, sharp)] = st
        self._show(own)

    def px(self, text, let, dx=0, dy=0, only=None):
        for ln in text.strip('\n').split('\n'):
            ln = ln.split('|')[0].strip()
            if not ln:
                continue
            ys, x0, row = ln.split()
            y0, y1 = (int(v) for v in ys.split('/')) if '/' in ys else (int(ys), int(ys))
            for y in range(y0 + dy, y1 + dy + 1):
                for i, ch in enumerate(row):
                    x = int(x0) + i + dx
                    if ch not in '.' and 0 <= x < CW and 0 <= y < CH and (only is None or self.m[only][y, x]):
                        self.im[y, x] = rgb(let[ch]) + (255,)

    def finger(self, a, b, ra, rb, steps=(5, 4, 2), edge=0, mat='skin', tip=6):
        """one finger from its knuckle a to its tip b, ra and rb half as thick there: a light side, its tone, a shade side, a dark
        rim down and right where it lies on something"""
        m = limb(a, b, ra, rb)
        mt = self.mats.index(mat)
        rim = (moved(m, 0, 1) | moved(m, 1, 0)) & ~m
        self.mat[rim], self.step[rim] = mt, edge
        self.mat[m], self.step[m] = mt, steps[1]
        self.step[m & ~moved(m, 1, 1)] = steps[0]
        self.step[m & ~moved(m, -1, -1)] = steps[2]
        self._show(m | rim)
        if tip is not None:
            x, y = int(round(b[0])), int(round(b[1] - .6))
            self.im[y, x] = self.ramps[mat][tip] + (255,)
        return m

    def hair(self, h, skin='skin'):
        """locks over what is there: skin and cloth along their edge go a step into the shade"""
        self.drop(h.cast & (h.tone < 0))
        self.im = h.paint(self.im, line=False)
        m = h.tone >= 0
        self.mat[m] = -1
        self.m['hair%d' % len(self.m)] = m

    def done(self, crop=True):
        """the silhouette: one dark pixel all round, none where the cell cuts"""
        a = self.im
        f = a[..., 3] > 0
        e = np.zeros_like(f)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = moved(~f, dx, dy)
            e |= f & n
        a[e] = self.line + (255,)
        return a
