#!/usr/bin/env python3
"""vehicles.py: every vehicle of the valley is one solid model (vehicles_f.py), seen by the game's own camera and set down in game pixels.
A pace is 32 px along the page; what lies flat is drawn KZ as deep as it is long, what stands is drawn at its full height; light from the upper left.
No smoothing anywhere: a pixel is one step of one material's ramp, a line is one pixel, the outline lies outside.
Car space: x to the front, y to its right side, z up, in px. Yaw: 0 the nose to the right of the page, 90 down the page, 180 left, 270 up."""
import json
import math
import os
import sys
import numpy as np
from PIL import Image

KZ = .75
L = np.array([-.5, .38, .78])
STEPS = (-.2, .25, .66, .9)                                                                  # where the light goes from one step of the ramp to the next


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


class Model:
    """faces: convex, flat, seen from outside anticlockwise or not, no matter (n says which way they look)"""
    def __init__(s, mats, out='#1c0f14'):
        s.mats = {k: [rgb(c) for c in v] for k, v in mats.items()}
        s.out = rgb(out)
        s.f, s.l, s.wheels, s.inside, s.glints, s.text, s.sets = [], [], [], [], [], [], {}
        s.names, s.cuts, s.on, s.far = [], [], None, None
        s.fix = {}                                                                           # the hand's own px: {yaw: [(x, y, material or None, step)]}, set after every build
        s.dash = None                                                                        # the dashboard: how high it stands in the windscreen, its paint, top and front
        s.seats, s.turns = {}, (45, 135, 247.5, 315)                                          # each cushion; and where a figure's picture changes (E S W N)
        s.at, s.show = {}, {}                                                                             # who is seen where, turn by turn: the middle of the head in the car, {yaw: (x, y, z)}, and the one opening it shows in, [(from, to, pane)]

    def face(s, P, mat, part, n=None, bias=0, lift=0, cut=None, inside=False, two=False, c=None, tone=None):
        P = np.asarray(P, float)
        if n is None:
            n = np.zeros(3)
            for i in range(len(P)):
                n += np.cross(P[i], P[(i + 1) % len(P)])
        n = np.asarray(n, float)
        k = np.linalg.norm(n)
        if k < 1e-9:
            return
        n = n / k
        if c is not None and np.dot(P.mean(0) - np.asarray(c, float), n) < 0:                # c: a point inside the body: the face looks away from it
            n = -n
        if part not in s.names:
            s.names.append(part)
        (s.inside if inside else s.f).append(dict(P=P, n=n, mat=mat, part=s.names.index(part), bias=bias, lift=lift, cut=cut, two=two, tone=tone, set=s.on, far=s.far))

    def name(s, part):
        if part not in s.names:
            s.names.append(part)
        return s.names.index(part)

    def line(s, p, q, mat, tone, bias=1.4, n=None, lit=None, near=None, of=(0, 1)):
        s.l.append(dict(of=of, lit=lit, near=near, p=np.array(p, float), q=np.array(q, float), mat=mat, tone=tone, bias=bias, n=None if n is None else np.array(n, float), set=s.on))

    def lines(s, P, mat, tone, bias=1.4, n=None, shut=False, **k):
        P = list(P) + (list(P[:1]) if shut else [])
        c = np.cumsum([0] + [math.dist(a, b) for a, b in zip(P, P[1:])])
        for i, (a, b) in enumerate(zip(P, P[1:])):
            s.line(a, b, mat, tone, bias, n, of=(c[i] / c[-1], c[i + 1] / c[-1]), **k)         # (of: which part of the whole line this piece is)

    def loft(s, rings, strips, part, caps=('', ''), cut=None, both=True):
        """rings: [(x, [(y, z)...])], the right half from the sill up to the middle; strips: (mat, bias) for each step of the ring"""
        c = np.array([np.mean([r[0] for r in rings]), 0 if both else np.mean([p[0] for r in rings for p in r[1]]), np.mean([p[1] for r in rings for p in r[1]])])
        for sg in ((1, -1) if both else (1,)):
            R = [[(x, sg * y, z) for y, z in q] for x, q in rings]
            for i in range(len(R) - 1):
                for j in range(len(R[0]) - 1):
                    st = strips[j]
                    if st is None:
                        continue
                    A = [R[i][j], R[i + 1][j], R[i + 1][j + 1], R[i][j + 1]]
                    n = np.cross(np.subtract(A[2], A[0]), np.subtract(A[3], A[1]))
                    m = np.mean(A, 0)
                    if np.dot(n, m - np.array([m[0], c[1], c[2] - 6 if both else c[2]])) < 0:
                        n = -n
                    ct = cut if len(st) < 3 else st[2]
                    s.face([A[0], A[1], A[2]], st[0], part, n, st[1], cut=ct)
                    s.face([A[0], A[2], A[3]], st[0], part, n, st[1], cut=ct)
            for e, w in ((0, caps[0]), (-1, caps[1])):
                if w:
                    x = rings[e][0]
                    q = rings[e][1]
                    zz = min(p[1] for p in q)
                    for j in range(len(q) - 1):
                        s.face([(x, sg * q[j][0], q[j][1]), (x, sg * q[j + 1][0], q[j + 1][1]), (x, 0 if both else q[0][0], q[j + 1][1]), (x, 0 if both else q[0][0], max(zz, q[j][1]))],
                               w, part, (1 if (rings[e][0] > c[0]) else -1, 0, 0))

    def box(s, a, b, mat, part, bias=0, top=None, inside=False, no=''):
        (x0, y0, z0), (x1, y1, z1) = a, b
        for k, P, n in (('N', [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], (0, -1, 0)), ('S', [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], (0, 1, 0)),
                        ('W', [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], (-1, 0, 0)), ('E', [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], (1, 0, 0)),
                        ('T', [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], (0, 0, 1))):
            if k not in no:
                s.face(P, top if k == 'T' and top else mat, part, n, bias, inside=inside)

    def ball(s, c, r, mat, part, sq=.8, ribs=0, N=14, M=7):
        c = np.asarray(c, float)

        def at(i, j):
            a, b = 2 * math.pi * i / N, -math.pi / 2 + math.pi * j / M
            k = 1 - (.1 if ribs and i % 2 else 0)
            return np.array([math.cos(a) * math.cos(b) * r * k, math.sin(a) * math.cos(b) * r * k, math.sin(b) * r * sq])
        for i in range(N):
            for j in range(M):
                Q = [at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)]
                n = np.mean(Q, 0)
                for T in ((0, 1, 2), (0, 2, 3)):
                    s.face([c + Q[t] for t in T], mat, part, n / np.array([1, 1, sq]))

    def disc(s, c, ax, r, mat, part, n=20, r0=0, bias=0, lift=0, tone=None, both=False):
        """a round plate standing across the axis ax"""
        c, ax = np.asarray(c, float), np.asarray(ax, float)
        u = np.cross(ax, (0, 0, 1.))
        u /= np.linalg.norm(u)
        v = np.cross(u, ax)
        P = [c + r * (math.cos(2 * math.pi * (i + .5) / n) * u + math.sin(2 * math.pi * (i + .5) / n) * v) for i in range(n)]   # it stands on a flat, not on a point
        s.face(P, mat, part, ax, bias, lift, tone=tone, two=both)

    def tube(s, a, b, r, mat, part, n=14, r1=None, bias=0):
        a, b = np.asarray(a, float), np.asarray(b, float)
        ax = (b - a) / np.linalg.norm(b - a)
        u = np.cross(ax, (0, 0, 1.) if abs(ax[2]) < .9 else (1., 0, 0))
        u /= np.linalg.norm(u)
        v = np.cross(u, ax)
        r1 = r if r1 is None else r1
        for i in range(n):
            t, w = 2 * math.pi * (i + .5) / n, 2 * math.pi * (i + 1.5) / n
            d, e = math.cos(t) * u + math.sin(t) * v, math.cos(w) * u + math.sin(w) * v
            s.face([a + r * d, b + r1 * d, b + r1 * e, a + r * e], mat, part, d + e, bias)


def open_door(m, sg, deg, x0, x1, z0, zb, zr, y0, yr, xr, parts, win, skin):
    """the door on the side sg (1 right, -1 left) stands open by deg: x0..x1 along the side (its hinge at x1, in front), z0 the sill, zb the belt, zr under the roof;
    y0 how far out the side is, yr at the roof; xr where the leaf's front edge is at the roof; win its window as (x, z); skin(m, f, part): what is painted on it"""
    front = lambda z: np.where(z < zb, x1, x1 + (xr - x1) * (z - zb) / (zr - zb))
    hole = lambda c: (c[..., 1] * sg > yr - 6) & (c[..., 0] > x0) & (c[..., 0] < front(c[..., 2])) & (c[..., 2] > z0) & (c[..., 2] < zr)
    ids = [m.names.index(p) for p in parts]
    for f in m.f:
        if f['part'] in ids:
            f['cut'] = (lambda a: (lambda c: hole(c) | a(c)))(f['cut']) if f['cut'] is not None else hole
    keep = []
    for l in m.l:                                                                            # and the lines that were drawn on it
        c = (l['p'] + l['q']) / 2
        if not (c[1] * sg > yr - 6 and x0 - 1 <= c[0] <= x1 + 1 and z0 - .5 <= c[2] <= zr + 1.2 and max(l['p'][0], l['q'][0]) <= x1 + 1.5 and min(l['p'][0], l['q'][0]) >= x0 - 1.5):
            keep.append(l)
    m.l = keep
    m.text = [t for t in m.text if t[3] != sg]
    m.f = [f for f in m.f if f['part'] not in [m.names.index(p) for p in parts if p.startswith('pane')]]
    a = math.radians(deg)

    def T(P):
        P = np.asarray(P, float) - (x1, sg * y0, 0)
        c, q = math.cos(a), math.sin(a) * sg
        return np.stack([P[..., 0] * c + P[..., 1] * q, -P[..., 0] * q + P[..., 1] * c, P[..., 2]], -1) + (x1, sg * y0, 0)
    n0 = T([(x1, sg * (y0 + 1), 0)])[0] - T([(x1, sg * y0, 0)])[0]
    yz = lambda z: y0 if z < zb else y0 + (yr - y0) * (z - zb) / (zr - zb)
    for f in m.inside:                                                                       # what is seen in the opening
        if f['mat'] != 'open' and not (f['mat'] == 'black' and abs(f['n'][1]) > .5 and f['P'][0][1] * sg > 0):
            m.f.append(dict(f, part=m.name('inn'), cut=lambda c: c[..., 2] > zb + 9))
    q = lambda P, d=0: T([(x, sg * (yz(z) - d), z) for x, z in P])
    m.face(q([(x0, z0), (x1, z0), (x1, zb), (x0, zb)]), 'body', 'leaf', n0)
    m.face(q([(x0, z0), (x1, z0), (x1, zb), (x0, zb)], 2.2), skin, 'leaf', -n0, bias=0)
    m.face(np.array([T((x0, sg * y0, z0)), T((x0, sg * (y0 - 2.2), z0)), T((x0, sg * (y0 - 2.2), zb)), T((x0, sg * y0, zb))]), 'body', 'leaf', T((x0 - 1, sg * y0, 0)) - T((x0, sg * y0, 0)), two=True)
    m.face(np.array([T((x0, sg * y0, zb)), T((x0, sg * (y0 - 2.2), zb)), T((x1, sg * (y0 - 2.2), zb)), T((x1, sg * y0, zb))]), 'body', 'leaf', (0, 0, 1), bias=1)
    F = [(x0 + 1, zb), (x0 + 1, zr - .5), (float(front(np.array(zr))), zr - .5), (x1 - 1, zb)]
    m.face(q(F, 1), 'glass', 'paneleaf', n0, two=True)
    for i in range(3):
        P = q([F[i], F[i + 1]], 1)
        m.line(P[0], P[1], 'body', 3, 2)
        m.line(P[0] + (0, 0, -1), P[1] + (0, 0, -1), 'body', 2, 2)
    return q, n0


# ---------------------------------------------------------------- the camera
class Shot:
    def __init__(s, model, yaw, W=176, H=176, ax=88, ay=110, steer=0, spin=0, sets=(), only=None, glide=0):
        s.m, s.yaw, s.W, s.H, s.ax, s.ay, s.sets = model, yaw, W, H, ax, ay, sets
        a = math.radians(yaw)
        s.R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        s.steer, s.spin, s.glide = steer, spin, glide
        s.clear()

    def clear(s):
        s.z = np.full((s.H, s.W), -1e9)
        s.mat = np.full((s.H, s.W), -1, int)
        s.tone = np.zeros((s.H, s.W), int)
        s.part = np.full((s.H, s.W), -1, int)
        s.car = np.zeros((s.H, s.W, 3))
        s.nrm = np.zeros((s.H, s.W, 3))
        s.keys = list(s.m.mats)

    def pt(s, P):
        P = np.asarray(P, float)
        w = getattr(s.m, 'warp', None)                                                       # what a hand bends: vehicles_f.py, bent
        q = (w(P, s.R[0, 0], s.R[1, 0]) if w else P) @ s.R.T
        return np.stack([q[..., 0] + s.ax, q[..., 1] * KZ - q[..., 2] + s.ay, q[..., 1] + q[..., 2] * KZ], -1)

    def shade(s, n, bias, tone=None):
        if tone is not None:
            return tone
        d = float(np.dot(s.R @ n, L))
        return int(np.clip(1 + sum(d > t for t in STEPS) + bias, 1, 5))

    def poly(s, f, off=(0, 0)):
        if f.get('set') and f['set'] not in s.sets:
            return None
        n = s.R @ f['n']
        if f.get('far') is not None and (s.R @ np.array([0, f['far'], 0.]))[1] < -.45:         # a mirror on the far side: nobody sees it over the roof
            return None
        if f.get('low') is not None and abs(s.R[0, 0]) > .98 and f['low'] * s.R[0, 0] < .5:     # a bumper from the side: its near corner, never a board as long as the car is wide
            return None
        if not f['two'] and n[1] + n[2] * KZ <= .02:
            return None
        Q = s.pt(f['P'])
        Q[:, 0] += off[0]
        Q[:, 1] += off[1]
        x0, x1 = max(0, int(Q[:, 0].min()) - 1), min(s.W, int(Q[:, 0].max()) + 2)
        y0, y1 = max(0, int(Q[:, 1].min()) - 1), min(s.H, int(Q[:, 1].max()) + 2)
        if x0 >= x1 or y0 >= y1:
            return None
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        area = sum(Q[i, 0] * Q[(i + 1) % len(Q), 1] - Q[(i + 1) % len(Q), 0] * Q[i, 1] for i in range(len(Q)))
        if abs(area) < .05:
            return None
        sg = 1 if area > 0 else -1
        ok = np.ones(X.shape, bool)
        for i in range(len(Q)):
            a, b = Q[i], Q[(i + 1) % len(Q)]
            ok &= sg * ((b[0] - a[0]) * (Y - a[1]) - (b[1] - a[1]) * (X - a[0])) >= -1e-6
        if not ok.any():
            return None
        A = np.c_[Q[:, :2], np.ones(len(Q))]
        co = np.linalg.lstsq(A, np.c_[Q[:, 2], f['P']], rcond=None)[0]                        # depth and car space, both flat over a flat face
        V = X[..., None] * co[0] + Y[..., None] * co[1] + co[2]
        return (slice(y0, y1), slice(x0, x1)), ok, V[..., 0] + f['lift'], V[..., 1:]

    def draw(s, faces, off=(0, 0)):
        for f in faces:
            r = s.poly(f, off)
            if r is None:
                continue
            w, ok, d, c = r
            if f['cut'] is not None:
                ok = ok & ~f['cut'](c)
            ok = ok & (d > s.z[w])
            s.z[w][ok] = d[ok]
            s.mat[w][ok] = s.keys.index(f['mat'])
            if s.glide and f['tone'] is None:                                                # in small turns: a side doesn't change its step of light all at once, the light glides along it, slanting, for some six degrees
                e = float(np.dot(s.R @ f['n'], L)) + .035 * np.clip((c[..., 0] + 1.3 * (c[..., 2] - 20)) / 64, -1, 1)
                s.tone[w][ok] = np.clip(1 + sum((e > t).astype(int) for t in STEPS) + f['bias'], 1, 5)[ok]
            else:
                s.tone[w][ok] = s.shade(f['n'], f['bias'], f['tone'])
            s.part[w][ok] = f['part']
            s.car[w][ok] = c[ok]
            s.nrm[w][ok] = f['n']

    def stroke(s, l, off=(0, 0)):
        if l['set'] and l['set'] not in s.sets or l.get('low') is not None and abs(s.R[0, 0]) > .98 and l['low'] * s.R[0, 0] < .5:
            return
        far, x_ = 1, None                                                                    # how much of the line is there: none ever comes or goes whole from one turn to the next, it grows from one end over about eight degrees
        if l['n'] is not None:
            if abs(l['n'][1]) > .9 * np.linalg.norm(l['n']):                                 # a flank seen too narrow for lines: they would only be dashes. They draw back along the car to the end that is nearer
                w = (abs(s.R[0, 0]) - .3) / .14
                if w <= 0:
                    return
                if w < 1:
                    e = 1 if s.R[1, 0] > 0 else -1
                    x_ = lambda x: x * e >= 64 - 128 * w
            n = s.R @ l['n']
            if n[1] + n[2] * KZ <= .02:
                return
            if l['near'] and not l['near'][0] <= n[1] / math.hypot(n[0], n[1]) <= l['near'][1]:   # how squarely the face looks at us: fine bars only where there is room for them
                return
        if l['lit'] is not None:                                                             # an edge that looks up and left, into the light
            far = (np.dot(s.R @ np.asarray(l['lit'], float), (-.55, -.83, 0)) - .18) / .14
            if far <= 0:
                return
        u0, u1 = l.get('of', (0, 1))
        a, b = s.pt(l['p']), s.pt(l['q'])
        a[:2] += off
        b[:2] += off
        k = int(max(abs(math.floor(b[0]) - math.floor(a[0])), abs(math.floor(b[1]) - math.floor(a[1])), 0))
        for i in range(k + 1):
            t = i / k if k else .5
            if u0 + (u1 - u0) * t > far or x_ and not x_(l['p'][0] + (l['q'][0] - l['p'][0]) * t):
                continue
            p = a + (b - a) * t
            x, y = int(math.floor(p[0])), int(math.floor(p[1]))
            if 0 <= x < s.W and 0 <= y < s.H and p[2] + l['bias'] >= s.z[y, x] and s.mat[y, x] >= 0:
                if l['mat']:
                    s.mat[y, x] = s.keys.index(l['mat'])
                    s.tone[y, x] = l['tone'] if l['tone'] < 9 else 0
                else:                                                                        # no material: the paint that is there, so many steps lighter or darker
                    if not hasattr(s, 'plain'):
                        s.plain = s.tone.copy()
                    s.tone[y, x] = int(np.clip(min(s.plain[y, x], 4) + l['tone'], 0, 5))      # (from the plain paint: where two seams meet it is no darker)

    def image(s):
        a = np.zeros((s.H, s.W, 4), np.uint8)
        for i, k in enumerate(s.keys):
            r = np.array(s.m.mats[k], np.uint8)
            q = s.mat == i
            a[q, :3] = r[np.clip(s.tone[q], 0, len(r) - 1)]
            a[q, 3] = 255
        return a


def dil(m):
    p = np.pad(m, 1)
    return p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]


def shift(m, dx, dy, fill=0):
    o = np.full_like(m, fill)
    H, W = m.shape[:2]
    o[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = m[max(-dy, 0):H + min(-dy, 0), max(-dx, 0):W + min(-dx, 0)]
    return o


def wheel(m, c, r, w, side, steer, spin, kind, part):
    """a wheel standing on the ground at c, its outer face to the side (1 right, -1 left)"""
    c = np.asarray(c, float)
    a = math.radians(steer)
    ax = np.array([-math.sin(a), math.cos(a), 0]) * side
    fw = np.array([math.cos(a), math.sin(a), 0])
    i, o = c - ax * w, c
    m.tube(i, o, r, 'tyre', part, 28)
    m.disc(o, ax, r, 'tyre', part, 28, bias=0)
    m.disc(i, -ax, r, 'tyre', part, 28, bias=-1)
    k = kind
    m.disc(o, ax, r - 1.6, 'tyre', part, 28, lift=.2, bias=-1)
    if not k.get('bare'):
        m.disc(o, ax, k['rim'] + 1.2, k.get('ring', k['mat']), part, 26, lift=.4, tone=k.get('rt', 2))
    m.disc(o, ax, k['rim'] + (.6 if k.get('bare') else 0), k['mat'], part, 24, lift=.7, tone=3 if k.get('bare') else None)
    n = k['holes']
    up = np.array([0, 0, 1.])
    for j in range(n):
        t = 2 * math.pi * (j - spin) / n + .4
        d, e = math.cos(t) * fw + math.sin(t) * up, -math.sin(t) * fw + math.cos(t) * up
        q = k['hole']
        m.face([o + d * (k['at'] - q) - e * q * .7, o + d * (k['at'] - q) + e * q * .7, o + d * (k['at'] + q) + e * q * 1.2, o + d * (k['at'] + q) - e * q * 1.2], k['mat'], part, ax, lift=.9, tone=1)
    m.disc(o, ax, k['hub'], k.get('hubmat', k['mat']), part, 12, lift=1.1, tone=k.get('ht'))


FLAT = .2                                                                                    # nearer to straight up or down than this the body is closed over the wheels: there is no arch to be seen,
SEEN = .02                                                                                   # and a side wheel shows only where it stands out beside the body; nearer than this not at all (src/vehicles3.js: the same)


def plain(kind, cs):
    """a wheel seen narrow: tyre, rim and hub, no holes"""
    return dict(kind, holes=0, bare=1) if abs(cs) < .62 else kind


def treads(m, cs, sn):
    """seen from an end: the two tyres under that end of it, dark, down on the ground. On the side we don't see it stays as long as the end is seen"""
    k = Model({})
    k.mats, k.names = m.mats, m.names
    e, n = (m.ends[0], 1) if sn > 0 else (m.ends[1], -1)
    X, ax, y0, y1 = e
    for sg in (1, -1):
        if abs(cs) < FLAT:
            t = 1.
        elif sg * cs > 0:                                                                    # on the side we see the wheel stands there itself: its tread comes forward to the bumper as the wheel goes in behind the body
            t = min(1, (FLAT + .1 - abs(cs)) / .1)
        else:
            t = min(1, max(0, (abs(sn) - .70) / .16))
        if t <= 0:
            continue
        x = ax + (X - ax) * t
        P = [(y0, 13), (y0, 1.4), (y0 + 1.4, 0), (y1 - 1.4, 0), (y1, 1.4), (y1, 13)]
        k.face([(x, sg * y, z) for y, z in P], 'tyre', 'tread%d' % sg, (n, 0, 0), tone=2)
        k.face([(x + .2 * n, sg * y, z) for y, z in ((y0, 13), (y0, 1.4), (y0 + 1.6, 0), (y0 + 2.4, 0), (y0 + 2.4, 13))], 'tyre', 'tread%d' % sg, (n, 0, 0), tone=1 if sg * n < 0 else 3, lift=.3)
        k.face([(x + .2 * n, sg * y, z) for y, z in ((y1, 13), (y1, 1.4), (y1 - 1.6, 0), (y1 - 2.4, 0), (y1 - 2.4, 13))], 'tyre', 'tread%d' % sg, (n, 0, 0), tone=3 if sg * n < 0 else 1, lift=.3)
        k.face([(x - 12 * n, sg * y1, 1.4), (x, sg * y1, 1.4), (x, sg * y1, 13), (x - 12 * n, sg * y1, 13)], 'tyre', 'tread%d' % sg, (0, sg, 0), tone=1)
        k.face([(x - 12 * n, sg * y0, 1.4), (x, sg * y0, 1.4), (x, sg * y0, 13), (x - 12 * n, sg * y0, 13)], 'tyre', 'tread%d' % sg, (0, -sg, 0), tone=1)
    return k.f


def render(model, yaw, steer=0, spin=0, sets=(), raw=False, wheels=True, lit=(), **kw):
    """one picture: (H, W, 4), and the shot with all it knows of each pixel"""
    s = Shot(model, yaw, sets=sets, **kw)
    cs, sn = s.R[0, 0], s.R[1, 0]
    flat = abs(cs) < FLAT
    s.draw([dict(f, cut=None) for f in model.f] if flat else model.f)                          # (no wheel to be seen: no arch)
    if getattr(model, 'ends', None):
        s.draw(treads(model, cs, sn))
    k = Model({}, '#000000')
    k.mats, k.names = model.mats, model.names
    for (x, y, r, w, front, kind) in (model.wheels if wheels and not flat else ()):                                           # each wheel is set down so that its middle falls on the middle of a pixel: all of them the same circle
        k.f = []
        side = 1 if y > 0 else -1
        p = s.pt([x, y, r])
        off = (math.floor(p[0]) + .5 - p[0], math.floor(p[1]) + .5 - p[1])
        wheel(k, (x, y, kind.get('z', r)), r, w, side, (steer if front else 0) + kind.get('cant', 0), spin, plain(kind, cs), 'wheel%d%d' % (x > 0, side > 0))
        s.draw(k.f, off)
    if wheels and flat and abs(cs) > SEEN:                                                   # seen from an end: what stands out of the closed body beside it, column by column as it turns (src/vehicles3.js lays the wheels under the body)
        g = Shot(model, yaw, sets=sets, **kw)
        for (x, y, r, w, front, kind) in model.wheels:
            k.f = []
            p = g.pt([x, y, r])
            wheel(k, (x, y, kind.get('z', r)), r, w, 1 if y > 0 else -1, (steer if front else 0) + kind.get('cant', 0), spin, plain(kind, cs), 'wheel%d%d' % (x > 0, y > 0))
            g.draw(k.f, (math.floor(p[0]) + .5 - p[0], math.floor(p[1]) + .5 - p[1]))
        q = (s.mat < 0) & (g.mat >= 0)
        for n in ('z', 'mat', 'tone', 'part', 'car', 'nrm'):
            getattr(s, n)[q] = getattr(g, n)[q]
    if not wheels and not flat and 'well' in model.names:                                    # whatever of the body lies behind a wheel is a hole too: the wheel is laid under it later
        g = Shot(model, yaw, sets=sets, **kw)
        k.f = []
        for (x, y, r, w, front, kind) in model.wheels:
            wheel(k, (x, y, kind.get('z', r)), r + .5, w, 1 if y > 0 else -1, 0, 0, kind, 'ghost')
        g.draw(k.f)
        q = (s.mat >= 0) & (g.z > s.z) & (s.car[..., 2] < 2 * model.wheels[0][2] + .8)       # (never a floor or a bonnet above it)
        s.mat[q], s.tone[q], s.part[q] = s.keys.index('black'), 1, model.names.index('well')
    base = s.part.copy()
    for mt, pn, e in getattr(model, 'soft', ()):                                             # a large plain top: the half of it toward the upper left one soft step lighter
        q = (s.mat == s.keys.index(mt)) & (s.tone == 4) & (s.part == model.names.index(pn)) & (s.nrm[..., 2] > .96) & (e * s.car[..., 0] >= 0)
        if q.sum() > 60:
            yy, xx = np.nonzero(q)
            u = (xx - xx.min()) / (xx.max() - xx.min()) + (yy - yy.min()) / (yy.max() - yy.min())
            o = u < .82
            s.tone[yy[o], xx[o]] = 6
    for l in model.l:
        s.stroke(l)
    G = s.keys.index('glass') if 'glass' in s.keys else -9
    s.lens = s.part != -7
    glass = s.mat == G
    s.pane = np.where(glass, base, -1)
    if glass.any():
        i = Shot(model, yaw, sets=sets, **kw)
        i.draw(model.inside)
        s.inn = i
        hit = i.mat >= 0
        seat = hit & np.isin(i.mat, [s.keys.index(q) for q in ('seat', 'who') if q in s.keys])
        s.tone[glass] = 1                                                                    # one navy in every pane at every turn, and in it, half a step lighter, the back of a seat
        s.tone[glass & seat] = 6
        thin = np.zeros_like(glass)
        for pt in np.unique(base[glass]):                                                    # the sky in each pane: one slanting bar, two px and one
            q = glass & (base == pt)
            yy, xx = np.nonzero(q)
            w, h = xx.max() - xx.min() + 1, yy.max() - yy.min() + 1
            if min(w, h) < 7 or q.sum() < 44:                                                # a pane seen from its edge: glass, no rubber, no bar; and no other tone than it had
                s.tone[q] = 1
                thin |= q
                continue
            u = (xx - xx.min()) + (yy - yy.min()) * .5
            f0 = (w + h * .5) * (.16 + .14 * min(1, max(0, (w - 24) / 14)))                   # (it slides across the wider pane, it doesn't leap)
            for lo, hi, tn in ((0, 3, 4), (4, 5, 3)) if w > 19 else ((0, 2, 4),):
                o = (u >= f0 + lo) & (u < f0 + hi)
                s.mat[yy[o], xx[o]] = G
                s.tone[yy[o], xx[o]] = tn
        out = glass & ~(shift(glass, 1, 0) & shift(glass, -1, 0) & shift(glass, 0, 1) & shift(glass, 0, -1)) & ~thin
        s.mat[out] = s.keys.index('gum')                                                     # its rubber: one px, dark, at every turn the same
        s.tone[out] = 1
    if glass.any() and model.dash:                                                           # the dashboard, along the foot of the windscreen: its top edge lit, its front dark. It is before whoever sits there
        h, mt, hi, lo = model.dash
        q = (s.mat == G) & (base == model.names.index('panefront')) & (s.car[..., 2] < h)
        s.tone[q] = np.where(shift(q, 0, 1), lo, hi)[q]
        s.mat[q] = s.keys.index(mt)
    # a softer line where one thing stands in front of another: the thing behind takes the dark of its own paint
    on = s.mat >= 0
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        z2, m2, p2 = shift(s.z, dx, dy, -1e9), shift(on, dx, dy, False), shift(s.part, dx, dy, -1)
        e = on & m2 & (p2 != s.part) & (z2 > s.z + model.gap)
        s.tone[e] = 0
    model.wear and model.wear(s)
    clean(s, base)
    lone(s, ('body',))
    q = lambda m: s.mat == s.keys.index(m)
    if 'head' in lit:                                                                        # lamps by night, and the red ones when it brakes
        s.tone[q('lamp')] = np.where(s.tone[q('lamp')] >= 4, 5, 4)
        s.tone[q('tail') & s.lens] = 3
    if 'brake' in lit:
        s.tone[q('tail') & s.lens] = np.where(s.tone[q('tail') & s.lens] >= 4, 5, 4)
    for t in model.text:
        letters(s, *t)
    for x, y, mt, tn in model.fix.get(int(round(yaw)) % 360, ()):                             # the hand's own px at this turn (vehicles_f.py)
        s.mat[y, x], s.tone[y, x] = (s.keys.index(mt), tn) if mt else (-1, 0)
    on = s.mat >= 0
    if raw:
        return s
    s.well = np.zeros_like(on)
    if not wheels and 'well' in model.names:                                                 # without its wheels the arches are holes: the wheels are laid under
        s.well = on & (base == model.names.index('well'))
        on = on & ~s.well
        s.mat[s.well] = -1
    a = s.image()
    o = dil(on) & ~on
    a[o] = model.out + (255,)
    s.on = on
    s.doorway = (s.part == model.names.index('inn')) & (s.mat >= 0) if 'inn' in model.names else np.zeros_like(on)
    s.glass = glass & (s.mat == G)                                                            # (the sky in the pane too: it never lies across a face)
    return a, s


def clean(s, base):
    """what a hand would rub out: a px that sticks out of the shape alone, a notch one px wide in its edge, a lone px in a plain plane"""
    nb = lambda m, f=0: [shift(m, dx, dy, f) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    for _ in range(2):
        on = s.mat >= 0
        n = sum(q.astype(int) for q in nb(on, False))
        s.mat[on & (n <= 1)] = -1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            f = ~on & (n >= 3) & shift(on, dx, dy, False) & (s.mat < 0)
            s.mat[f], s.tone[f], base[f] = shift(s.mat, dx, dy, -1)[f], shift(s.tone, dx, dy)[f], shift(base, dx, dy, -1)[f]
    while True:
        on = s.mat >= 0
        q = on & (sum(q.astype(int) for q in nb(on, False)) <= 1)
        if not q.any():
            break
        s.mat[q] = -1
    v = s.mat * 10 + s.tone
    N = nb(v, -99)
    q = (N[0] == N[1]) & (N[1] == N[2]) & (N[2] == N[3]) & (N[0] != v) & (N[0] >= 0) & (N[0] // 10 == s.mat) & ~np.any([shift(v, x, y, -99) == v for x in (1, -1) for y in (1, -1)], 0) & np.isin(s.mat, [s.keys.index(k) for k in ('body', 'cream', 'wood', 'chr', 'mud') if k in s.keys])
    s.mat[q], s.tone[q] = N[0][q] // 10, N[0][q] % 10


def lone(s, mats):
    """one px of the paint among four of something else (between a lamp and its rim): it takes theirs"""
    for k in mats:
        i = s.keys.index(k)
        N = [shift(s.mat, dx, dy, -1) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        T = [shift(s.tone, dx, dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        q = (s.mat == i) & np.all([(n != i) & (n >= 0) for n in N], 0) & (N[0] == N[1])
        s.mat[q], s.tone[q] = N[0][q], T[0][q]
    D = [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y]                           # and a line one px long is no line
    q = (s.mat >= 0) & (s.tone == 0) & np.all([(shift(s.mat, *d, -1) >= 0) & (shift(s.tone, *d) > 0) for d in D], 0) & np.all([shift(s.mat, *d, -1) == s.mat for d in D if not (d[0] and d[1])], 0)
    s.tone[q] = np.min([shift(s.tone, *d) for d in D if not (d[0] and d[1])], 0)[q]


def along(K, yaw):
    """a table by turns, {yaw: (x, y, z)}: softly from each entry to the next, all the way round"""
    K = sorted((float(k), v) for k, v in K.items())
    K = [(K[-1][0] - 360, K[-1][1])] + K + [(K[0][0] + 360, K[0][1])]
    yaw %= 360
    for (p, u), (q, v) in zip(K, K[1:]):
        if p <= yaw <= q:
            w = (yaw - p) / (q - p)
            w = w * w * (3 - 2 * w)
            return [i + (j - i) * w for i, j in zip(u, v)]


def spot(s, who):
    """where the middle of a head is on the picture, and how far down the ground it sits. A seat drawn at its true place reads wrong: it lies far behind the glass, and as the car turns the head wanders from
    one side of the windscreen to the other. So everybody has a place for each turn (vehicles_f.py, m.at): close behind their own half of the windscreen, close behind their own side window, and never on the other side"""
    x, y, z = along(s.m.at[who], s.yaw)
    cs, sn = s.R[0, 0], s.R[1, 0]
    g = x * sn + y * cs
    return x * cs - y * sn, g * KZ - z, g


def shown(m, who, yaw):
    """the one opening a head shows in at this turn (an index of m.names), or None: nobody is seen. Never the face in one window and the hair in the next: that reads as two people"""
    return next((m.names.index(p) for a, b, p in m.show[who] if (yaw - a) % 360 < (b - a) % 360), None)


def seat(s, who, shut=None):
    """who sits where ('driver', 'beside'): the pixels he can be seen at in this turn, each with its opening (shown() says which of them counts), and the middle of his head from the foot point. He is never moved to be seen better: every clear pane
    (and the doorway, when a door is open) shows what is behind it, and what a roof, a pillar or the back of the seat covers is covered.
    shut: the same turn with the door shut: whatever lies deeper now is seen through the opening"""
    m = s.m
    x, y, g = spot(s, who)
    x0 = m.seats[who][0]                                                                     # (through the glass only what stands behind him in the car can cover him, never the cushion he sits on)
    d = g + (g * KZ - (np.arange(s.H)[:, None] + .5 - s.ay)) * KZ                             # how near he is, standing upright at his place
    K = s.keys.index('seat') if 'seat' in s.keys else -9
    back = lambda i: (i.mat == K) & (i.z > d + 7)
    leaf = s.pane == m.names.index('paneleaf') if 'paneleaf' in m.names else np.zeros_like(s.glass)
    q = s.glass & ~leaf & ~(back(s.inn) & (s.inn.car[..., 0] < x0)) if s.glass.any() else np.zeros_like(s.doorway)
    way = s.doorway | (s.z < shut.z - 4) & (s.mat >= 0) & (s.part != m.names.index('leaf')) & ~leaf & ~s.glass if shut is not None else s.doorway
    return np.where(way & ~back(s), WAY, np.where(q, s.pane, -1)), (int(math.floor(x + .5)), int(math.floor(y + .5)))


WAY = 9999                                                                                  # the open doorway, among the panes
FACE = dict(E=(-1, 8), S=(-6, 6), W=(-8, 1), N=(-8, 8))                                      # the columns of the face (from behind: of the head) about the middle of the head; its rows are -4 to 8
SHOW = .1                                                                                   # less of a face than this and nobody is seen at all


def shares(o, xy, d, ax=88, ay=110):
    """how much of the face each opening shows. o: seat()'s picture of the openings"""
    a, b = FACE[d]
    q = o[ay + xy[1] - 4:ay + xy[1] + 9, ax + xy[0] + a:ax + xy[0] + b + 1]
    return {int(k): (q == k).sum() / (13 * (b - a + 1)) for k in np.unique(q) if k >= 0}


def openings(J, k, im, S_, i):
    """for one seat: which openings its head is seen in, turn by turn, read from the finished sheet"""
    for t in range(J[k]['n']):
        e, q = J[k]['seat'][i][t], J[k]['c'].get('g%d' % i, [0] * J[k]['n'])[t]
        if not e or not q:
            yield t, e, None, []
            continue
        g = np.zeros((S_[t].H, S_[t].W), bool)
        g[110 + q[5]:110 + q[5] + q[3], 88 + q[4]:88 + q[4] + q[2]] = im[q[1]:q[1] + q[3], q[0]:q[0] + q[2], 3] > 0
        o = np.where(g, S_[t].pane, -1)
        b = o[max(0, 110 + e[1] - 11):110 + e[1] + 10, max(0, 88 + e[0] - 13):88 + e[0] + 14]
        yield t, e, o, [int(v) for v in np.unique(b) if v >= 0]


def side(J, k, im, S_):
    """whoever sits in it stays on ONE side, the driver on the car's left, and is seen there: through his own half of the windscreen or his own front window, never the other half, never a window behind;
    in the windscreen the middle of his head keeps to the same place in the pane (never past the pane's middle, never under the pillar), and where the opening changes he goes behind the pillar and comes out of it, he doesn't leap"""
    m, N, bad = next(iter(S_.values())).m if isinstance(S_, dict) else S_[0].m, J[k]['n'], []
    front = [n for n in m.names if n in ('panefront', 'paneF1', 'paneF-1')]
    W = np.ptp(np.concatenate([f['P'][:, 1] for f in m.f if m.names[f['part']] in front]))
    for i, who in enumerate(m.seats):
        sg, was, first = (-1, 1)[i], None, None
        L = list(openings(J, k, im, S_, i))
        for t, e, o, p in L + L[:1]:
            if not p:
                was = was and (was[0], was[1], was[2], was[3] + 1)
                continue
            n, u = m.names[p[0]], None
            if n in front:                                                                   # how far across the glass, read from the car's own measure of the pane it is seen in
                yy, xx = np.nonzero(o == p[0])
                co = np.linalg.lstsq(np.c_[xx, yy, np.ones(len(xx))], S_[t].car[yy, xx, 1], rcond=None)[0]
                u = .5 + sg * float(np.dot(co, (88 + e[0], 110 + e[1], 1))) / W
                if n == 'paneF%d' % -sg and len(front) > 1:
                    bad.append((who, t, 'is seen through the other half of the windscreen'))
                elif not .5 <= round(u, 2) <= 1.05:
                    bad.append((who, t, 'sits at .%02d of the windscreen towards their side' % round(max(0, u) * 100)))
            elif n not in ('pane0%d' % sg, 'pane%d' % sg) or 'pane0%d' % sg in m.names and n != 'pane0%d' % sg:
                bad.append((who, t, 'is seen through ' + n))
            if was and was[3] * 360 / N < 30:                                                # (whoever was out of sight for longer comes back wherever it is)
                if u is not None and was[1] is not None and abs(u - was[1]) > .06 * was[3] * 48 / N + (.025 if N > 48 else 0):
                    bad.append((who, t, 'wanders across the windscreen by .%02d' % round(abs(u - was[1]) * 100)))
                if n != was[0]:
                    d = math.dist(e, was[2])
                    if d > 4 * was[3]:
                        bad.append((who, t, 'leaps %d px as the opening changes' % d))
            was = (n, u, e, 1)
    return bad


def split(J, k, im, S_):
    """what shown() promises, measured on the finished sheet: no turn shows a head in two openings or hair without a face, and no opening is come back to. S_: every turn's Shot"""
    m, N, bad, F_ = S_[0].m, J[k]['n'], [], J[k]['face']
    for i, who in enumerate(('driver', 'beside')):
        run = []
        for t, e, o, p in openings(J, k, im, S_, i):
            if o is None:
                run.append(None)
                continue
            if len(p) > 1:
                bad.append((who, t, 'shows in %d openings: %s' % (len(p), ', '.join(m.names[v] for v in p))))
            elif max(shares(o, e, F_[t]).values(), default=0) < SHOW:
                bad.append((who, t, 'hair or a shoulder without a face'))
            run.append(p[0] if p else None)
        r = [v for t, v in enumerate(run) if v != run[t - 1]]
        bad += [(who, run.index(v), 'comes back to ' + m.names[v]) for v in set(r) if v is not None and r.count(v) > 1]
    return bad


def faces(m, N):
    """which of a figure's four pictures sits there at each turn: it changes where a pillar crosses the face"""
    a, b, c, d = m.turns
    return ''.join('E' if y < a or y >= d else 'S' if y < b else 'W' if y < c else 'N' for y in (t * 360 / N for t in range(N)))


def leaps(J, k):
    """a head must keep its place: from one turn to the next no further than its seat goes in the car itself, and never more than 1 px off it. J: veh.json"""
    import vehicles_f as F
    m, N, bad = F.MAKE[k](), J[k]['n'], []
    for i, who in enumerate(m.seats):
        P = [spot(Shot(m, t * 360 / N), who)[:2] for t in range(N)]
        for c in ((0, 2) if any(e and len(e) == 4 for e in J[k]['seat'][i]) else (0,)):        # (the first table had two places a turn)
            H = [e[c:c + 2] if e else None for e in J[k]['seat'][i]]
            for t in range(N):
                a, b, u = H[t - 1], H[t], (t - 1) % N
                if not b:
                    bad.append((who, t, 'has no place'))
                    continue
                if math.dist(b, P[t]) > 1:
                    bad.append((who, t, '%.0f px off its seat' % math.dist(b, P[t])))
                if a and max(abs(b[0] - a[0]) - abs(P[t][0] - P[u][0]), abs(b[1] - a[1]) - abs(P[t][1] - P[u][1])) > 1:
                    bad.append((who, t, 'leaps from turn %d by %+d,%+d' % (u, b[0] - a[0], b[1] - a[1])))
    return bad


def patch(a, b):
    """what is different in b: laid over a it gives b"""
    o = b.copy()
    o[(a == b).all(-1)] = 0
    return o


GLYPH = {'C': ('.##', '#..', '#..', '#..', '.##'), 'O': ('.#.', '#.#', '#.#', '#.#', '.#.'), 'Y': ('#.#', '#.#', '.#.', '.#.', '.#.'), 'L': ('#..', '#..', '#..', '#..', '###'),
         'E': ('###', '#..', '##.', '#..', '###'), "'": ('#', '#', '.', '.', '.'), 'S': ('.##', '#..', '.#.', '..#', '##.'), 'P': ('##.', '#.#', '##.', '#..', '#..'),
         'R': ('##.', '#.#', '##.', '#.#', '#.#'), 'U': ('#.#', '#.#', '#.#', '#.#', '###'), 'I': ('#', '#', '#', '#', '#'), 'T': ('###', '.#.', '.#.', '.#.', '.#.')}
THIN = {'C': ('##', '#.', '#.', '#.', '##'), 'O': ('.#.', '#.#', '#.#', '#.#', '.#.'), 'Y': ('#.#', '#.#', '.#.', '.#.', '.#.'), 'L': ('#.', '#.', '#.', '#.', '##'), 'E': ('##', '#.', '##', '#.', '##'),
        "'": ('#', '.', '.', '.', '.'), 'S': ('##', '#.', '##', '.#', '##'), 'P': ('##', '##', '#.', '#.', '#.'), 'R': ('##', '##', '#.', '##', '##'), 'U': ('##', '##', '##', '##', '##'),
        'I': ('#', '#', '#', '#', '#'), 'T': ('##', '.#', '.#', '.#', '.#')}

GLYPH.update({'m': ('#...#', '##.##', '#####', '#.#.#', '#...#', '#...#', '#...#'),'a': ('.##.', '#..#', '#..#', '####', '#..#', '#..#', '#..#'),'i': ('#', '#', '#', '#', '#', '#', '#'),'l': ('#...', '#...', '#...', '#...', '#...', '#...', '####'),
             'b': ('###.', '#..#', '#..#', '###.', '#..#', '#..#', '###.'),'r': ('###.', '#..#', '#..#', '###.', '##..', '#.#.', '#..#'),'e': ('####', '#...', '#...', '###.', '#...', '#...', '####'),'d': ('###.', '#..#', '#..#', '#..#', '#..#', '#..#', '###.'),
             '*': ('....#....', '....#....', '...###...', '#########', '.#######.', '..#####..', '..#####..', '.###.###.', '.#.....#.')})                                # small letters stand for tall ones, 7 px
THIN.update({'m': ('#.#', '###', '###', '#.#', '#.#', '#.#', '#.#'),'a': ('.#.', '#.#', '#.#', '###', '#.#', '#.#', '#.#'),'i': ('#',)*7,'l': ('#.', '#.', '#.', '#.', '#.', '#.', '##'),
             'b': ('##.', '#.#', '#.#', '##.', '#.#', '#.#', '##.'),'r': ('##.', '#.#', '#.#', '##.', '##.', '#.#', '#.#'),'e': ('##', '#.', '#.', '##', '#.', '#.', '##'),'d': ('##.', '#.#', '#.#', '#.#', '#.#', '#.#', '##.'),
            '*': ('..#..', '#####', '.###.', '.#.#.', '.....')})
SLIM = {'*': ('.#.', '###', '.#.', '#.#')}                                                      # what is left of a star on a flank fifteen degrees off straight


def letters(s, word, c, half, side, mat):
    """a word on a door: each letter whole and upright, hung on the slant of the door; where the door is seen too narrow, thinner letters, and then none"""
    n = s.R @ np.array([0, side, 0])
    w = abs(s.R[0, 0]) * 2 * half
    if n[1] <= .05:
        return
    for F, g in ((GLYPH, 1), (THIN, 1), (SLIM, 1), (THIN, 0)):
        if any(ch not in F for ch in word):
            continue
        W = sum(len(F[ch][0]) + g for ch in word) - g
        if W <= w + .6:
            break
    else:
        return
    if (THIN, 0) == (F, g):
        return
    m = s.pt(c)
    sl = (s.pt(np.add(c, getattr(s.m, 'along', (1, 0, 0)))) - m)
    k = sl[1] / sl[0] if abs(sl[0]) > 1e-6 else 0
    x = int(round(m[0] - W / 2))
    if F is SLIM:                                                                            # pushed in from the edge until all of it is on the paint
        on = lambda d: sum(0 <= x + d + i < s.W and s.part[int(m[1]), x + d + i] == s.part[int(m[1]), int(m[0])] for i in range(W))
        x += max((0, -1, 1, -2, 2, -3, 3), key=lambda d: (on(d), -abs(d)))
    q = s.keys.index(mat)
    p0 = s.part[int(m[1]), int(m[0])]
    for ch in word:
        gl = F[ch]
        y = int(math.floor(m[1] + k * (x + len(gl[0]) / 2 - m[0]) - len(gl) // 2))
        for j, r in enumerate(gl):
            for i, v in enumerate(r):
                if v == '#' and 0 <= y + j < s.H and 0 <= x + i < s.W and s.part[y + j, x + i] == p0:
                    s.mat[y + j, x + i] = q
                    s.tone[y + j, x + i] = 3
        x += len(gl[0]) + g


def shadow(model, yaw, W=176, H=176, ax=88, ay=110, dx=5, dy=1):
    """the ground under it: the plan of the car, a little to the lower right of it, its corners round; 2 the dark, 1 its softer edge. src/vehicles3.js reckons the same"""
    x0, x1, w = model.plan
    X, Y = np.meshgrid(np.arange(W) + .5, np.arange(H) + .5)
    u, v = X - ax - dx, (Y - ay - dy) / KZ
    a = math.radians(yaw)
    p, q = u * math.cos(a) + v * math.sin(a), -u * math.sin(a) + v * math.cos(a)
    m = np.zeros((H, W), int)
    for g, t in ((2, 1), (-1, 2)):
        ex = np.maximum(np.abs(p - (x0 + x1) / 2) - (x1 - x0) / 2 - g + 9, 0)
        ey = np.maximum(np.abs(q) - w - g + 9, 0)
        m[np.hypot(ex, ey) <= 9] = t
    return m


# ---------------------------------------------------------------- the sheet
def wheel_cell(model, turn, spin, N, q):
    """one wheel alone, its face to the right of the way it rolls; the same picture serves the left side, half a turn on"""
    k = Model({})
    k.mats, k.names = model.mats, []
    s = Shot(k, turn * 360 / N, 40, 40, 20, 20)
    x, y, r, w, f, kind = q
    p = s.pt([0, 0, r])
    wheel(k, (0, 0, r), r, w, 1, 0, spin / 4, plain(kind, s.R[0, 0]), 'w')
    s.draw(k.f, (20.5 - p[0], 20.5 - p[1]))
    clean(s, s.part.copy())
    on = s.mat >= 0
    a = s.image()
    a[dil(on) & ~on] = model.out + (255,)
    return a


def sheet(make, N=48, doors=(0, 90, 180, 270), load=None, turns=None):
    """all of one vehicle on one picture and the table that says where: {k: [[sx, sy, w, h, x, y] a turn]}, x and y from its foot point"""
    m = make()
    C, seats, O = {}, {}, {}
    T = list(range(N)) if turns is None else list(turns)
    for t in T:
        y = t * 360 / N
        a, s = render(m, y, wheels=False)
        C['b', t] = a
        w = np.zeros_like(a)
        w[s.well] = rgb_(m.mats['black'][1])
        C['u', t] = w
        C['h', t] = patch(a, render(m, y, wheels=False, lit=('head',))[0])
        C['r', t] = patch(a, render(m, y, wheels=False, lit=('brake',))[0])
        if load:
            C['l', t] = patch(a, render(load(), y, wheels=False)[0])
        for i, who in enumerate(m.seats):
            o, q = seat(s, who)
            O['g%d' % i, t] = o
            seats['%d,%d' % (t, i)] = list(q)
        if round(y) in doors:
            for sg in (1, -1):
                if s.R[0, 0] * sg < -.3:                                                     # a door on the side away from us stays hidden behind the car: over the roof it would look like a flag
                    continue
                for j, d in enumerate((34, 66)):
                    b, z = render(make(door=(sg, d)), y, wheels=False)
                    C['d%d%d' % (sg > 0, j), t] = patch(a, b)
                    for i, who in enumerate(m.seats):
                        O['e%d%d%d' % (i, sg > 0, j), t] = seat(z, who, s)[0]
                    if j:
                        g = np.zeros_like(a)
                        g[z.doorway] = (255, 255, 255, 255)
                        C['o%d' % (sg > 0), t] = g
    fc = faces(m, N)
    for i in range(len(m.seats)):
        P = {t: shown(m, list(m.seats)[i], t * 360 / N) for t in T}
        for (k, t), o in O.items():
            if k[1] != str(i):
                continue
            p = P[t]
            if k[0] == 'e':                                                                  # a door is open: the doorway, if that shows more of the face than the pane he was behind
                q = shares(o, seats['%d,%d' % (t, i)], fc[t])
                p = WAY if q.get(WAY, 0) >= max(SHOW, q.get(p, 0)) else p if q.get(p, 0) >= SHOW else None
            g = np.zeros(o.shape + (4,), np.uint8)
            g[o == (-7 if p is None else p)] = (255, 255, 255, 255)
            C[k, t] = g
    for t in range(N):
        for j in range(4):
            C['w%d' % j, t] = wheel_cell(m, t, j, N, m.wheels[0])
    out, tab = pack(C)
    return m, out, tab, seats, C


def fine(make, N, arcs, doors=(), W=144, all_=0):
    """the arcs that are driven in a scene, in small turns, on a sheet of their own: the body, its wells, its brake lamps and whoever sits in it at every turn of N that lies in an arc; and the wheels in W turns all round.
    all_: both seats and its head lamps too, and what lies on its bed is part of its body (Caitlyn's truck, on its way out of the yard with two in it)"""
    m = make()
    C, seats, beside = {}, {}, {}
    fc = faces(m, N)
    for t in range(N):
        y = t * 360 / N
        if not any((y - a) % 360 <= b - a for a, b in arcs):
            continue
        a, s = render(m, y, wheels=False, glide=1)
        C['b', t] = a
        w = np.zeros_like(a)
        w[s.well] = rgb_(m.mats['black'][1])
        C['u', t] = w
        C['r', t] = patch(a, render(m, y, wheels=False, lit=('brake',), glide=1)[0])
        if all_ or not m.seats:                                                              # (the mail van and the bread truck: nobody is seen in them, but they drive by lamplight too)
            C['h', t] = patch(a, render(m, y, wheels=False, lit=('head',), glide=1)[0])
        if not m.seats:
            continue
        for i, who in ((1, 'beside'), (0, 'driver')) if all_ else ((0, 'driver'),):
            o, q = seat(s, who)
            (beside if i else seats)[t] = list(q)
            p = shown(m, who, y)
            g = np.zeros_like(a)
            g[o == (-7 if p is None else p)] = (255, 255, 255, 255)
            C['g%d' % i, t] = g
        for sg in (1, -1):                                                                   # (where it stops for somebody to get out)
            for j, d in enumerate((34, 66)) if (t, sg) in doors else ():
                c, z = render(make(door=(sg, d)), y, wheels=False, glide=1)
                C['d%d%d' % (sg > 0, j), t] = patch(a, c)
                o = seat(z, 'driver', s)[0]
                h = shares(o, q, fc[t])
                w = WAY if h.get(WAY, 0) >= max(SHOW, h.get(p, 0)) else p if h.get(p, 0) >= SHOW else -7
                g = np.zeros_like(a)
                g[o == w] = (255, 255, 255, 255)
                C['e0%d%d' % (sg > 0, j), t] = g
                if j:
                    g = np.zeros_like(a)
                    g[z.doorway] = (255, 255, 255, 255)
                    C['o%d' % (sg > 0), t] = g
    for t in range(W):
        for j in range(4):
            C['w%d' % j, t] = wheel_cell(m, t, j, W, m.wheels[0])
    out, tab = pack(C)
    return m, out, tab, [seats, beside], fc


def rgb_(c):
    return tuple(c) + (255,)


SHEETS = {'red': (48, None), 'coyle': (48, 'coyle_full'), 'tow': (24, None), 'van': (24, None), 'bread': (24, None), 'cruiser': (24, None)}                                   # turns, and the same thing with its load on


# the arcs that are driven in a scene (src/cut3scenes.js: drive_in's ramp, road_home's road), one degree a picture: turns, arcs, and at which turns a door opens and on which side.
# Another step or another way: count first (red, 0 to 90: 1 degree 131 KB and 7 MB in the memory, 1.5 degrees 98 KB and 5 MB, where the nose goes 1.7 px and by rounding sometimes 3)
# The mail van and the bread truck drive in play: two degrees, on a sheet that is fetched when one of them starts its engine
FINE = {('red', 'in'): (360, [(0, 90)], (), 144), ('red', 'home'): (360, [(132, 228)], [(t, -1) for t in range(166, 174)], 144),
        ('van', 'play'): (180, [(84, 232)], (), 72), ('bread', 'play'): (180, [(84, 232)], (), 72), ('coyle', 'out'): (180, [(66, 184)], (), 72)}
FULL = {('coyle', 'out'): 'coyle_full'}                                                      # (never without its load: out of the yard, down the lane and along the road, src/story3.js, st3TruckWay)


STILL = {'sedan': 8, 'wagon': 8, 'coupe': 8, 'sedan_x': 8, 'wagon_x': 8, 'coupe_x': 8, 'tow_up': -2, 'tow_up_boots': -2, 'red_x': 8, 'cruiser_up': -2}   # what only stands there: its turns (-2: the second of two, no other)


def still(make, N, grass):
    """a thing that stands: one whole picture a turn, and nothing that moves"""
    C = {}
    for t in range(abs(N)):
        if N < 0 and t != 1:
            continue
        m = make()
        a, s = render(m, t * 360 / abs(N))
        if grass:                                                                            # up through it and round it: blades of two or three px along its foot
            on = a[..., 3] > 0
            for x in range(4, 172):
                yy = np.nonzero(on[:, x])[0]
                h = float(F_hsh(x * 1.7, t * 9.1, 4))
                if len(yy) and h > .58 and yy.max() > 90:
                    y0, n = yy.max() + 1, 2 + int((h - .58) * 11)
                    for j in range(n):
                        a[y0 - j, x] = rgb_(rgb(GRASS[min(3, j * 4 // n)]))
        C['b', t] = a
    return m, C


GRASS = ['#2c3a1c', '#465a26', '#6a7c34', '#93984a']


def F_hsh(a, b, k=0):
    import vehicles_f as F
    return F.hsh(a, b, k)


def pack(C):
    """pictures side by side on one sheet, each once, and where each lies"""
    box, tab = [], {}
    for k, a in C.items():
        yy, xx = np.nonzero(a[..., 3])
        o = (20, 20) if k[0][0] == 'w' else (88, 110)
        if len(yy):
            box.append((yy.max() - yy.min() + 1, xx.max() - xx.min() + 1, k, a[yy.min():yy.max() + 1, xx.min():xx.max() + 1], xx.min() - o[0], yy.min() - o[1]))
    box.sort(key=lambda b: (-b[0], -b[1], str(b[2])))
    W, x, y, h, seen = 1200, 0, 0, 0, {}
    out = np.zeros((4000, W, 4), np.uint8)
    for bh, bw, k, a, dx, dy in box:
        key = (bh, bw, a.tobytes())
        if key not in seen:
            if x + bw > W:
                x, y, h = 0, y + h, 0
            h = max(h, bh)
            out[y:y + bh, x:x + bw] = a
            seen[key] = (x, y)
            x += bw
        tab.setdefault(k[0], {})[k[1]] = [int(v) for v in seen[key] + (bw, bh, dx, dy)]
    out = out[:y + h]
    return out[:, :np.nonzero(out[..., 3].any(0))[0].max() + 1], tab


def indexed(o):
    """a sheet as a picture of few colours, each kept exactly"""
    v = (o[..., 0].astype(int) << 16) | (o[..., 1].astype(int) << 8) | o[..., 2]
    v[o[..., 3] == 0] = -1
    u, ix = np.unique(v, return_inverse=True)
    assert len(u) <= 256 and u[0] == -1
    im = Image.fromarray(ix.reshape(v.shape).astype(np.uint8), 'P')
    im.putpalette([0, 0, 0] + [int(c) for q in u[1:] for c in (q >> 16, q >> 8 & 255, q & 255)])
    return im


def lay(T, C_, k, t, W=176, H=176):
    """a cell of the table set back on an empty picture, as the game sets it"""
    out = np.zeros((H, W, 4), np.uint8)
    q = T[k][t]
    if q:
        x, y, w, h, dx, dy = q
        out[110 + dy:110 + dy + h, 88 + dx:88 + dx + w] = C_[y:y + h, x:x + w]
    return out


def over(*L):
    a = L[0].copy()
    for b in L[1:]:
        m = b[..., 3] > 0
        a[m] = b[m]
    return a


def rolling(m, T, o, t, N):
    """its wheels as src/vehicles3.js lays them, straight and at rest"""
    a = t / N * 2 * math.pi
    c, q = math.cos(a), math.sin(a)
    for x, y, r, w, f, kind in () if abs(c) < SEEN else sorted(m.wheels, key=lambda w: w[0] * q + w[1] * c):
        L = np.zeros((176, 176, 4), np.uint8)
        sx, sy, w_, h, dx, dy = T['w0'][(t + (0 if y > 0 else N // 2)) % N]
        X, Y = 88 + math.floor(x * c - y * q) + dx, 110 + math.floor((x * q + y * c) * KZ - r) + dy
        L[Y:Y + h, X:X + w_] = o[sy:sy + h, sx:sx + w_]
        yield L


def install(root, only=None):
    import vehicles_f as F
    out, J = os.path.join(root, 'spr/v3'), {}
    f = os.path.join(out, 'veh.json')
    if os.path.exists(f):
        J = json.load(open(f))
    for k, (N, full) in SHEETS.items():
        if only and k not in only:
            continue
        m, o, tab, seats, C = sheet(F.MAKE[k], N, load=full and F.MAKE[full], doors=(0, 90, 180, 270) if k in ('red', 'coyle') else ())
        T = {n: [c.get(t) or 0 for t in range(N)] for n, c in tab.items()}
        T.update({n: [0] * N for n in ('g0', 'g1') if n not in T})                               # (nobody is seen in it: its windows stay dark)
        far = 0
        for t in range(0, N, 5):                                                             # what the game puts together is what the model shows
            whole = render(F.MAKE[k](), t * 360 / N)[0]
            a = over(lay(T, o, 'u', t), *rolling(m, T, o, t, N), lay(T, o, 'b', t))
            d = (a != whole).any(-1).sum() / (whole[..., 3] > 0).sum() * 100
            far = max(far, d)
            assert d < 4, (k, t, d)
        print(k, 'put together from its sheet it is the model with its wheels on: at most %.1f px in the hundred differ' % far, flush=True)
        indexed(o).save(os.path.join(out, 'veh_%s.png' % k), optimize=True, transparency=0)
        J[k] = dict(n=N, plan=m.plan, wh=[[x, y, r, int(f), round(2 * math.pi * r / q['holes'], 2)] for x, y, r, w, f, q in m.wheels], c=T,
                    seat=[[seats.get('%d,%d' % (t, i), 0) for t in range(N)] for i in (0, 1)], face=faces(m, N))
        json.dump(J, open(f, 'w'), separators=(',', ':'))                                    # (with its sheet, never later)
    for (k, p), (N, arcs, doors, W) in FINE.items():
        if only and k not in only and '%s_%s' % (k, p) not in only:
            continue
        m, o, tab, seats, fc = fine(F.MAKE[FULL.get((k, p), k)], N, arcs, doors, W, (k, p) in FULL)
        indexed(o).save(os.path.join(out, 'veh_%s_%s.png' % (k, p)), optimize=True, transparency=0)
        json.dump(dict(dict(full=1) if (k, p) in FULL else {}, n=N, wn=W, plan=m.plan, wh=J[k]['wh'], c=tab, seat=seats, face=fc), open(os.path.join(out, 'veh_%s_%s.json' % (k, p)), 'w'), separators=(',', ':'))
        print('veh_%s_%s' % (k, p), len(tab['b']), 'turns, %d x %d' % o.shape[1::-1])
    for k, N in STILL.items():
        if only and k not in only:
            continue
        m, C = still(F.MAKE[k], N, k.endswith('_x') and k != 'red_x')
        o, tab = pack(C)
        indexed(o).save(os.path.join(out, 'veh_%s.png' % k), optimize=True, transparency=0)
        n = abs(N)
        J[k] = dict(n=n, plan=m.plan, wh=[], c=dict(b=[tab['b'].get(t) or 0 for t in range(n)], u=[0] * n), still=1)
        json.dump(J, open(f, 'w'), separators=(',', ':'))
    for n in ['veh_%s.png' % k for k in list(SHEETS) + list(STILL)] + ['veh.json']:
        p = os.path.join(out, n)
        os.path.exists(p) and print(n, os.path.getsize(p) // 1024, 'KB')


def check(root=None):
    import vehicles_f as F
    bad = []
    D = os.path.join(root or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'), 'spr/v3')
    J = json.load(open(os.path.join(D, 'veh.json')))

    def t(c, s):
        print(('ok    ' if c else 'FAIL  ') + s)
        c or bad.append(s)
    def kink(A):
        """how much of the shape's edge moves from one turn to the next, at most, in the hundred of its ground: a picture that doesn't belong between its neighbours moves far more"""
        M = [q[..., 3] > 0 for q in A]
        return max((M[i] ^ M[i - 1]).sum() / M[i].sum() * 100 for i in range(len(M)))
    for k, (N, full) in SHEETS.items():
        A, S_ = zip(*[render(F.MAKE[full or k](), i * 360 / N) for i in range(N)])
        A = list(A)
        t(all((render(F.MAKE[full or k](), i * 360 / N)[0] == A[i]).all() for i in (0, 9, N * 5 // 8)), k + ': drawn twice, the same to the pixel')
        t(all(set(np.unique(a[..., 3])) <= {0, 255} for a in A), k + ': nothing half clear')
        t(all(not (a[0, :, 3].any() or a[-1, :, 3].any() or a[:, 0, 3].any() or a[:, -1, 3].any()) for a in A), k + ': nothing cut off by its canvas')
        out = tuple(F.MAKE[k]().out)
        n = 0
        for a in A:                                                                          # the shape inside its outline
            m = (a[..., 3] > 0) & dil((a[..., 3] > 0) & (a[..., :3] != out).any(-1)) & (a[..., :3] != out).any(-1)
            n += int((m & (sum(shift(a[..., 3] > 0, x, y, False).astype(int) for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))) <= 1)).sum())
        t(n == 0, k + ': no px sticks out of it alone (%d)' % n)
        q = kink(A)
        w = [kink(A[:j] + [A[(j + N // 8) % N]] + A[j + 1:]) for j in range(0, N, 5)]            # the control: a picture 45 degrees off put in at one turn
        t(q < min(w) * .7, k + ': no picture jumps out of the turn: at most %.1f in the hundred moves, and a wrong one put in anywhere would move %.1f or more' % (q, min(w)))
        q = split(J, k, np.array(Image.open(os.path.join(D, 'veh_%s.png' % k)).convert('RGBA')), S_)
        t(not q, k + ': every head in one opening alone, and none is come back to' + (' (%d faults, the first: %s)' % (len(q), '; '.join('%s, turn %d %s' % w for w in q[:4])) if q else ''))
        q = side(J, k, np.array(Image.open(os.path.join(D, 'veh_%s.png' % k)).convert('RGBA')), S_)
        t(not q, k + ': whoever sits in it stays on their own side of it, all the way round' + (' (%d faults, the first: %s)' % (len(q), '; '.join('%s, turn %d %s' % w for w in q[:4])) if q else ''))
    for k in SHEETS:
        q = leaps(J, k)
        t(not q, k + ': whoever sits in it keeps their place in every turn, both seats' + (' (%d faults, the first: %s)' % (len(q), '; '.join('%s, turn %d %s' % w for w in q[:4])) if q else ''))
    for (k, p), (N, arcs, _, _) in FINE.items():                                                   # the arcs that are driven, in small turns
        n, mk = 'veh_%s_%s' % (k, p), F.MAKE[FULL.get((k, p), k)]
        T, im = json.load(open(os.path.join(D, n + '.json'))), np.array(Image.open(os.path.join(D, n + '.png')).convert('RGBA'))
        ts = sorted(int(i) for i in T['c']['b'])
        S_, W = {}, {}
        for i in ts:
            S_[i] = render(mk(), i * 360 / N, wheels=False, glide=1)
            W[i] = render(mk(), i * 360 / N, glide=1)[0]
            S_[i] = S_[i][1] if (S_[i][0] == lay({'b': {i: T['c']['b'][str(i)]}}, im, 'b', i)).all() else None
        t(all(S_.values()) and len(ts) == sum(any((i * 360 / N - a) % 360 <= b - a for a, b in arcs) for i in range(N)), n + ': every turn of its arcs is there (%d), and is what the model shows' % len(ts))
        q = [(int((W[i] != W[i - 1]).any(-1).sum()), i) for i in ts if i - 1 in W]
        md = sorted(q)[len(q) // 2][0]
        t(max(q)[0] < (1.3 if N >= 360 else 1.4) * md, n + ': nothing comes or goes at once: a turn changes %d px, and none more than %d (turn %d)' % ((md,) + max(q)))
        P = [(x, y, z) for x in (m0 for m0 in T['plan'][:2]) for y in (-T['plan'][2], T['plan'][2]) for z in (12, 24)]
        q = max(np.abs(np.floor(S_[i].pt(P)[:, :2]) - np.floor(S_[i - 1].pt(P)[:, :2])).max() for i in ts if i - 1 in S_)
        t(q <= (2 if N >= 360 else 3), n + ': from turn to turn no corner of it goes further than %s px (%d)' % ('two' if N >= 360 else 'three', q))
        if not mk().seats:
            continue
        J2 = {k: dict(n=N, seat=[[T['seat'][j].get(str(i)) for i in range(N)] for j in (0, 1)], c={g: [T['c'].get(g, {}).get(str(i), 0) for i in range(N)] for g in ('g0', 'g1')})}
        q = side(J2, k, im, S_)
        t(not q, n + ': whoever drives stays on their own side' + (' (%d faults, the first: %s)' % (len(q), '; '.join('%s, turn %d %s' % w for w in q[:4])) if q else ''))
    for k, N in STILL.items():
        A = list(still(F.MAKE[k], N, k.endswith('_x') and k != 'red_x')[1].values())
        t(all(set(np.unique(a[..., 3])) <= {0, 255} for a in A) and all(not (a[0, :, 3].any() or a[-1, :, 3].any() or a[:, 0, 3].any() or a[:, -1, 3].any()) for a in A), k + ': nothing half clear, nothing cut off by its canvas')
    print('FAILED' if bad else '%d ok, 0 failed' % (8 * len(SHEETS) + 4 * len(FINE) - sum(k in ('van', 'bread') for k, _ in FINE) + len(STILL)))
    return not bad


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    sys.dont_write_bytecode = True
    sys.modules['vehicles'] = sys.modules['__main__']
    if sys.argv[1] == 'check':
        sys.exit(0 if check(*sys.argv[2:3]) else 1)
    install(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')), sys.argv[2:])
