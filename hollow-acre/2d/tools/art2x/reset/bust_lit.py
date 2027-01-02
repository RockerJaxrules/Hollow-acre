#!/usr/bin/env python3
"""THE LIT FORMS: a bust's sketch turned into volumes, lit, and set to its ramps' steps with hard edges. This is the
stage between the drawing (bust_sketch.py: curves, flat shapes) and the hand pass (typed pixels).

Why: beside the reference's busts at one scale, a bust of flat shapes with one shade each is a paper doll. Theirs turn
from light to dark in five to seven steps on every form. So every form of the drawing is given a volume here, by rule,
from my own outlines and on my own ramps:

  a FORM is one or more outlines (the cell's px), a material (a ramp, dark to light) and a volume:
    - its own roundness: the outline blown up like a cushion (a smooth surface that is zero on the outline and highest
      where the form is widest: a strip becomes a cylinder, a disc a dome, a lock a ribbon with a belly where it swells);
      `k` says how deep (1 a full round, 0.4 a shallow one)
    - typed BUMPS on it: a mound (a breast under cloth, a cheek, the ball of a nose, a hollow when its height is
      negative) or a ridge along a line (a collarbone, the bridge of a nose, a fold of cloth)
    - or the surface of another form (cloth lies on the body under it and turns with it)
  the LIGHT comes from the upper left, in front. A pixel's step is set by how far its surface faces the light
  (thresholds typed per material), so the steps have hard edges and follow the form
  HAIR has a second light: each lock has a typed flow line; where the strands turn across the light (the upper side of a
  belly, the slope of a wave that faces the light) lies a band of light ACROSS the lock. The pink grows up from a
  lock's point in long wedges and is shaded like the lock
  CAST SHADOWS: a form drawn in front throws its own shape, moved down and right, on what is behind it (hair on the
  forehead, the chin on the neck, a lock on the shoulder): the steps under it drop
  THE LINE, one pixel: dark brown round the silhouette; inside, a form's edge over another form takes a darker tone of
  its own material (skin over skin, cloth over skin); between two locks only on the side away from the light

What comes out is the base for the hand pass: clusters cleaned, edges stepped, the features typed.
"""
import math

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage, sparse
from scipy.sparse.linalg import spsolve

from bust_sketch import spline  # noqa: E402

SS = 2                                  # surfaces are worked out this many times finer than the cell
LIGHT = np.array([-0.50, -0.62, 0.60])
LIGHT = LIGHT / np.linalg.norm(LIGHT)
HALF = LIGHT + np.array([0.0, 0.0, 1.0])
HALF = HALF / np.linalg.norm(HALF)
GROUND = '#3e3c46'
LINE = '#2e1a01'
LINE_LIT = '#6b3a22'


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, t):
    A, B = rgb(a), rgb(b)
    return '#%02x%02x%02x' % tuple(int(round(A[i] + (B[i] - A[i]) * t)) for i in range(3))


def mask_of(polys, W, H, ss=1):
    im = Image.new('1', (W * ss, H * ss), 0)
    d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon([(x * ss, y * ss) for x, y in p], fill=1)
    return np.array(im, dtype=bool)


def inflate(mask, ss):
    """the cushion over a mask: u with (laplace u) = -1 inside and 0 on the edge, and its height sqrt(2u). Across a
    strip of half-width w that is exactly a circle's arc of radius w. In cell px"""
    ys, xs = np.nonzero(mask)
    if len(ys) == 0:
        return np.zeros(mask.shape)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    m = np.zeros((y1 - y0 + 2, x1 - x0 + 2), bool)
    m[1:-1, 1:-1] = mask[y0:y1, x0:x1]
    idx = -np.ones(m.shape, np.int64)
    n = int(m.sum())
    idx[m] = np.arange(n)
    rows, cols = [np.arange(n)], [np.arange(n)]
    vals = [np.full(n, 4.0)]
    for a, b in ((idx[:, :-1], idx[:, 1:]), (idx[:-1, :], idx[1:, :])):
        ok = (a >= 0) & (b >= 0)
        rows += [a[ok], b[ok]]
        cols += [b[ok], a[ok]]
        vals += [np.full(int(ok.sum()), -1.0)] * 2
    A = sparse.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    u = spsolve(A, np.ones(n))
    out = np.zeros(mask.shape)
    sub = np.zeros(m.shape)
    sub[m] = np.sqrt(np.maximum(2.0 * u, 0.0)) / ss
    out[y0:y1, x0:x1] = sub[1:-1, 1:-1]
    return out


def mound(c, rx, ry, h, rot=0.0, ry2=None, p=2.0):
    """a soft mound round c (a hollow when h < 0): h at the middle, falling to nothing at its rim with no crease.
    ry2: its lower half's own radius (a fuller underside when smaller)"""
    def f(X, Y):
        a = math.radians(rot)
        dx, dy = X - c[0], Y - c[1]
        u = dx * math.cos(a) + dy * math.sin(a)
        v = -dx * math.sin(a) + dy * math.cos(a)
        r = np.where(v > 0, ry2 if ry2 else ry, ry)
        q = (u / rx) ** 2 + (v / r) ** 2
        return h * np.clip(1.0 - q, 0.0, 1.0) ** p
    return f


def seg_dist(X, Y, pts):
    """distance to a line of points, and how far along it (0..1) the nearest point is"""
    best = np.full(X.shape, 1e9)
    along = np.zeros(X.shape)
    L = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    total = sum(L) or 1.0
    acc = 0.0
    for i in range(len(pts) - 1):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        vx, vy = bx - ax, by - ay
        ll = vx * vx + vy * vy or 1e-9
        t = np.clip(((X - ax) * vx + (Y - ay) * vy) / ll, 0.0, 1.0)
        d = np.hypot(X - (ax + t * vx), Y - (ay + t * vy))
        near = d < best
        best = np.where(near, d, best)
        along = np.where(near, (acc + t * L[i]) / total, along)
        acc += L[i]
    return best, along


def ridge(pts, r, h, p=2.0, ends=0.25):
    """a soft ridge along a line of points (a furrow when h < 0), r to each side, fading over its two ends"""
    def f(X, Y):
        d, s = seg_dist(X, Y, pts)
        fade = np.clip(np.minimum(s, 1.0 - s) / ends, 0.0, 1.0) if ends else 1.0
        return h * fade * np.clip(1.0 - (d / r) ** 2, 0.0, 1.0) ** p
    return f


def shift(m, dx, dy):
    out = np.zeros_like(m)
    H, W = m.shape
    ys0, ys1 = max(dy, 0), min(H + dy, H)
    xs0, xs1 = max(dx, 0), min(W + dx, W)
    out[ys0:ys1, xs0:xs1] = m[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    return out


class Scene:
    def __init__(self, W=128, H=200, ramps=None, inner=None, family=None):
        self.W, self.H = W, H
        self.ramps = ramps              # material -> colours, dark to light
        self.inner = inner or {}        # material -> the colour of its edge over another form
        self.family = family or {}      # material -> family ('hair' for blonde, melt and pink)
        self.mats = list(ramps)
        self.owner = -np.ones((H, W), np.int32)
        self.step = np.zeros((H, W), np.int32)
        self.mat = -np.ones((H, W), np.int32)
        self.forms = []
        self.heights = {}
        self.masks = {}
        self.over = np.zeros((H, W, 3), np.uint8)
        self.over_on = np.zeros((H, W), bool)
        ys, xs = np.mgrid[0:H * SS, 0:W * SS]
        self.X, self.Y = (xs + 0.5) / SS, (ys + 0.5) / SS

    # ---- one form -------------------------------------------------------------------------------------------------
    def add(self, name, polys, mat, k=1.0, bumps=(), on=None, thr=None, cast=(), cast_on=None, spine=None, pink=None,
            group=None, lower=0, cap=None, clip=None, bias=0.0, masks=None, wave=None):
        """paint one form over what is there.
        on: the name of the form whose surface this one lies on (cloth on a body); thr: its own thresholds;
        cast: [(dx, dy, drop)] its shadow on what is behind; cast_on: only on these forms;
        spine: its flow line (hair); pink: (length, [(u, more, half-width)]) the pink at its point;
        group: forms of one group draw no line between each other; lower: all its steps this much darker (it lies in
        shadow); cap: its lightest step; clip: the name of a form it may not leave; bias: added to how far it faces
        the light"""
        W, H = self.W, self.H
        if masks is not None:
            m1, mss = masks
        else:
            m1 = mask_of(polys, W, H, 1)
            mss = mask_of(polys, W, H, SS)
        if clip:
            m1 &= self.masks[clip][0]
            mss &= self.masks[clip][1]
        if on:
            h = self.heights[on].copy()
        else:
            h = k * inflate(mss, SS)
        for b in bumps:
            h = h + b(self.X, self.Y)
        self.heights[name] = h
        self.masks[name] = (m1, mss)
        hs = ndimage.gaussian_filter(h, 0.5 * SS)
        gy, gx = np.gradient(hs)
        gx, gy = gx * SS, gy * SS
        nz = 1.0 / np.sqrt(gx * gx + gy * gy + 1.0)
        v = (-gx * LIGHT[0] - gy * LIGHT[1] + LIGHT[2]) * nz + bias
        v1 = self._down(v, mss, m1)
        fam = self.family.get(mat, mat)
        matmap = np.full((H, W), self.mats.index(mat), np.int32)
        if spine is not None:
            spec, depth, u = self._flow(spine, mss, wave or (56.0, 30.0))
            s1 = self._down(spec, mss, m1)
            st = np.where(v1 < HAIR_THR[0], 1, np.where(v1 < HAIR_THR[1], 2, np.where(v1 < HAIR_THR[2], 3, 4)))
            st = np.where((s1 > HAIR_SPEC[0]) & (v1 > HAIR_THR[0]), np.maximum(st, 4), st)
            st = np.where((s1 > HAIR_SPEC[1]) & (v1 > HAIR_THR[1]), 5, st)
            if isinstance(pink, (int, float)):
                # the pink fades in over the lock's last `pink` px, straight across it (a little aslant), in three
                # zones: a third pink in the blonde, two thirds, then the pink itself. No wedge
                reach = pink * (1.0 - 0.14 * u)
                z = [self._down((depth < reach * f).astype(float), mss, m1) >= 0.5 for f in (1.0, 0.66, 0.34)]
                for zz, nm in zip(z, ('melt1', 'melt', 'pink')):
                    matmap = np.where(zz, self.mats.index(nm), matmap)
            elif pink:
                length, wedges = pink
                reach = length * (1.0 - 0.3 * np.abs(u))
                for uk, more, hw in wedges:
                    reach = np.maximum(reach, length + more * np.clip(1.0 - np.abs(u - uk) / hw, 0.0, 1.0))
                p1 = self._down((depth < reach).astype(float), mss, m1)
                q1 = self._down((depth < reach + 2.0).astype(float), mss, m1)
                matmap = np.where(p1 >= 0.5, self.mats.index('pink'), np.where(q1 >= 0.5, self.mats.index('melt'), matmap))
        else:
            t = thr or THR[fam]
            st = np.zeros((H, W), np.int32)
            for x in t:
                st += (v1 > x)
        st = st - lower
        if cap is not None:
            st = np.minimum(st, cap)
        st = np.clip(st, 0, len(self.ramps[mat]) - 1)
        i = len(self.forms)
        # its shadow on what is behind it
        if cast:
            drop = np.zeros((H, W), np.int32)
            for dx, dy, d in cast:
                sm = shift(m1, dx, dy) & ~m1 & (self.owner >= 0)
                if cast_on is not None:
                    ok = np.zeros((H, W), bool)
                    for nm in cast_on:
                        for j in self.ids(nm):
                            ok |= self.owner == j
                    sm &= ok
                drop = np.where(sm, np.maximum(drop, d), drop)
            self.step = np.maximum(self.step - drop, np.minimum(self.step, 1))
        self.owner[m1] = i
        self.step[m1] = st[m1]
        self.mat[m1] = matmap[m1]
        self.forms.append(dict(name=name, mat=mat, group=group or name))
        return m1

    def ids(self, name):
        """the forms of a name: itself, or its ribbons (name.0, name.1, ...)"""
        return [i for i, f in enumerate(self.forms) if f['name'] == name or f['name'].startswith(name + '.')]

    def _down(self, a, mss, m1):
        """a fine field as one value a cell pixel: the mean over the form's own part of the pixel"""
        H, W = self.H, self.W
        A = (a * mss).reshape(H, SS, W, SS).sum((1, 3))
        C = mss.reshape(H, SS, W, SS).sum((1, 3))
        out = np.where(C > 0, A / np.maximum(C, 1), np.nan)
        bad = np.isnan(out)
        if bad.all():
            return np.zeros((H, W))
        if (bad & m1).any():
            ind = ndimage.distance_transform_edt(bad, return_distances=False, return_indices=True)
            out = out[tuple(ind)]
        return np.nan_to_num(out)

    def locks(self, name, polys, spines, mat='hair', pink=None, cast=(), cast_on=None, lower=0, waves=None, k=1.0):
        """one big lock as ribbons side by side: each typed flow line takes the part of the lock nearest to it, and
        each part is a form of its own (a ribbon with a belly), painted in the order typed: the last lies on top, throws
        its shadow on the one before, and takes the line between them"""
        W, H = self.W, self.H
        m1 = mask_of(polys, W, H, 1)
        mss = mask_of(polys, W, H, SS)

        def nearest(X, Y):
            d = np.stack([seg_dist(X, Y, sp)[0] for sp in spines])
            return d.argmin(0)
        ys, xs = np.mgrid[0:H, 0:W]
        n1 = nearest(xs + 0.5, ys + 0.5)
        nss = nearest(self.X, self.Y)
        names = []
        for i, sp in enumerate(spines):
            nm = '%s.%d' % (name, i) if len(spines) > 1 else name
            a, b = m1 & (n1 == i), mss & (nss == i)
            if not a.any():
                continue
            self.add(nm, None, mat, k=k, spine=sp, pink=pink[i] if pink else None, lower=lower, masks=(a, b),
                     cast=list(cast) + ([(1, 1, 2), (2, 2, 1)] if names else []),
                     cast_on=(list(cast_on) + names) if cast_on is not None else None,
                     wave=waves[i] if waves else None)
            names.append(nm)
        return names

    def _flow(self, spine, mss, wave):
        """along a lock's flow line: the band of light ACROSS it, how far each point is from the lock's end along the
        line, and where it lies across the lock (-1..1). The band: a lock's strands rise and fall toward us in a slow
        wave along its length (wave = its length in px, and how far from the root its first crest lies); on each crest
        lies a band, a little longer where the lock runs down to the left (toward the light), and bent a little
        across the lock, like a smile"""
        pts = np.array(spine, float)
        seg = np.diff(pts, axis=0)
        L = np.hypot(seg[:, 0], seg[:, 1])
        acc = np.concatenate([[0.0], np.cumsum(L)])
        X, Y = self.X, self.Y
        ys, xs = np.nonzero(mss)
        px, py = X[ys, xs], Y[ys, xs]
        best = np.full(len(px), 1e9)
        fx = np.zeros(len(px))
        fy = np.zeros(len(px))
        arc = np.zeros(len(px))
        side = np.zeros(len(px))
        for i in range(len(seg)):
            ax, ay = pts[i]
            vx, vy = seg[i]
            ll = vx * vx + vy * vy or 1e-9
            t = np.clip(((px - ax) * vx + (py - ay) * vy) / ll, 0.0, 1.0)
            cx, cy = ax + t * vx, ay + t * vy
            d = np.hypot(px - cx, py - cy)
            near = d < best
            best = np.where(near, d, best)
            fx = np.where(near, vx / L[i], fx)
            fy = np.where(near, vy / L[i], fy)
            arc = np.where(near, acc[i] + t * L[i], arc)
            side = np.where(near, np.sign(vx * (py - cy) - vy * (px - cx)), side)
        edge = ndimage.distance_transform_edt(mss)[ys, xs] / SS
        uu = side * best / np.maximum(best + edge, 1e-6)
        lam, s0 = wave
        crest = np.clip(np.cos(2.0 * math.pi * (arc - s0 + HAIR_SMILE * uu * uu) / lam), 0.0, 1.0) ** HAIR_POWER
        sp = crest * (1.0 - 0.35 * fx)
        spec = np.zeros(mss.shape)
        depth = np.full(mss.shape, 1e9)
        u = np.zeros(mss.shape)
        spec[ys, xs] = sp
        depth[ys, xs] = acc[-1] - arc
        u[ys, xs] = uu
        return spec, depth, u

    # ---- flat marks over the forms (the features, before they are typed by hand) --------------------------------------
    def paint(self, mask, colour):
        self.over[mask] = rgb(colour)
        self.over_on |= mask

    def shade(self, mask, drop=1, on=None):
        """a typed shadow: the steps under a mask drop (a typed light when drop is negative: they rise, never past the
        ramp's last step but one)"""
        m = mask & (self.owner >= 0)
        if on is not None:
            ok = np.zeros(m.shape, bool)
            for nm in on:
                for j in self.ids(nm):
                    ok |= self.owner == j
            m &= ok
        if drop < 0:
            top = np.array([len(self.ramps[x]) - 1 for x in self.mats])[np.clip(self.mat, 0, None)]
            self.step = np.where(m, np.minimum(self.step - drop, np.maximum(self.step, top - 1)), self.step)
        else:
            self.step = np.where(m, np.maximum(self.step - drop, np.minimum(self.step, 1)), self.step)

    def planes(self, name, qs, base=None):
        """TYPED PLANES over the form of that name, in the cell's own px: (step, outline) each, painted in order; no light is
        worked out here. base: the step the whole form starts from"""
        own = np.isin(self.owner, self.ids(name))
        if base is not None:
            self.step[own] = base
        for st, q in qs:
            self.step[own & mask_of([spline(q)], self.W, self.H, 1)] = st

    def clean(self, passes=2):
        """no loose single pixels: a pixel whose step none of its four neighbours of the same material shares takes the
        step most of them have (the hand pass still steps the long edges; this only takes the specks out)"""
        H, W = self.H, self.W
        for _ in range(passes):
            st, mt = self.step, self.mat
            same = np.zeros((H, W), np.int32)
            votes = {}
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ns, nm = np.full((H, W), -9, np.int32), np.full((H, W), -9, np.int32)
                ys0, ys1 = max(-dy, 0), min(H - dy, H)
                xs0, xs1 = max(-dx, 0), min(W - dx, W)
                ns[ys0:ys1, xs0:xs1] = st[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx]
                nm[ys0:ys1, xs0:xs1] = mt[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx]
                ok = (nm == mt) & (self.owner >= 0)
                same += ok & (ns == st)
                votes[(dx, dy)] = np.where(ok, ns, -9)
            lone = (same == 0) & (self.owner >= 0)
            v = np.stack(list(votes.values()))
            n_ok = (v >= 0).sum(0)
            # the neighbours' most common step: with four votes, the median of the valid ones is near enough
            vs = np.sort(np.where(v >= 0, v, 99), axis=0)
            med = np.where(n_ok >= 3, vs[1], np.where(n_ok >= 1, vs[0], st))
            self.step = np.where(lone & (n_ok >= 2), med, st)

    # ---- the picture ----------------------------------------------------------------------------------------------
    def lines(self):
        """THE LINE: [(H, W) bool, colour] the silhouette's dark brown, and each material's own dark where its form's
        edge lies over another form. Then every doubled corner goes"""
        H, W = self.H, self.W
        own = self.owner
        grp = np.array([hash(f['group']) for f in self.forms] + [0])
        g = np.where(own >= 0, grp[own], 0)
        fam = [self.family.get(f['mat'], f['mat']) for f in self.forms]
        outer = np.zeros((H, W), bool)
        inner = np.zeros((H, W), bool)
        self.away = np.zeros((H, W), bool)              # the silhouette's pixels on the side away from the light
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb = np.full((H, W), -2, np.int32)                 # -2: beyond the cell (a cut: no line)
            ys0, ys1 = max(-dy, 0), min(H - dy, H)
            xs0, xs1 = max(-dx, 0), min(W - dx, W)
            nb[ys0:ys1, xs0:xs1] = own[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx]
            ng = np.where(nb >= 0, grp[np.clip(nb, 0, None)], 0)
            outer |= (own >= 0) & (nb == -1)
            if dx == 1 or dy == 1:
                self.away |= (own >= 0) & (nb == -1)
            front = (own >= 0) & (nb >= 0) & (own > nb) & (g != ng)
            if front.any():
                # between two locks: only on the side away from the light
                both_hair = np.zeros((H, W), bool)
                ys, xs = np.nonzero(front)
                a = np.array([fam[i] == 'hair' for i in own[ys, xs]])
                b = np.array([fam[i] == 'hair' for i in nb[ys, xs]])
                both_hair[ys, xs] = a & b
                front &= ~both_hair                 # no line between two locks: their gap is a shadow
                inner |= front
        inner &= ~outer
        line = outer | inner

        def L(y, x):
            return 0 <= x < W and 0 <= y < H and line[y, x]

        def same(y, x, o):
            return 0 <= x < W and 0 <= y < H and own[y, x] == o and not line[y, x]
        drop = []
        for y, x in zip(*np.nonzero(line)):
            o = own[y, x]
            for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                if L(y, x + dx) and L(y + dy, x) and same(y, x - dx, o) and same(y - dy, x, o) and same(y - dy, x - dx, o):
                    drop.append((y, x))
                    break
        for y, x in drop:
            outer[y, x] = inner[y, x] = False
        return outer, inner

    def render(self, lines=True, over=True):
        H, W = self.H, self.W
        im = np.zeros((H, W, 3), np.uint8)
        im[:] = rgb(GROUND)
        for mi, m in enumerate(self.mats):
            ramp = self.ramps[m]
            for s, col in enumerate(ramp):
                im[(self.mat == mi) & (self.step == s) & (self.owner >= 0)] = rgb(col)
        if lines:
            outer, inner = self.lines()
            for mi, m in enumerate(self.mats):
                im[inner & (self.mat == mi)] = rgb(self.inner.get(m, self.ramps[m][0]))
            im[outer] = rgb(LINE)
            # on skin the line is a step lighter where the light falls, and full dark on the shadow side
            sk = self.mats.index('skin') if 'skin' in self.mats else -1
            im[outer & ~self.away & (self.mat == sk)] = rgb(LINE_LIT)
        if over:
            im[self.over_on] = self.over[self.over_on]
        return Image.fromarray(im, 'RGB')


# the thresholds: how far a surface faces the light (-1..1; a surface that faces us squarely: 0.6) -> the step
THR = {
    'skin': [-0.30, 0.06, 0.36, 0.76, 0.93],           # deep, shade, half shade, THE SKIN, light, shine
    'hair': [-0.3, 0.1, 0.5],
    'top': [-0.15, 0.30, 0.63, 0.80, 0.93],
    'jeans': [-0.05, 0.35, 0.74, 0.93],
    'belt': [0.1, 0.5, 0.88],
}
HAIR_THR = (0.20, 0.52, 0.80)      # across a lock: its dark edge, its dark side, its middle, its light side #                # a lock's own shade side, its mid tone, its lit tone
HAIR_SPEC = (0.34, 0.90)                # the band across it, and the band's hot middle
HAIR_POWER = 18.0                       # how short a band is against the wave's length
HAIR_SMILE = 3.0                        # how far (px) a band's ends lie above its middle
