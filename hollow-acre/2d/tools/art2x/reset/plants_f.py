#!/usr/bin/env python3
"""plants_f.py: the valley's plants, redrawn for the new game (?v3=1): the broadleaves (maples gold, green and red, the green oak), then the
conifers, the dead oak, the birch and the apple. A tree is typed as a skeleton (its bole, its limbs and its roots, each a bent tapering
tube) and the masses of its crown (each x, y, half width, half height from the crown's middle); no two trees share a table, so no two share
an outline. Then: the wood as one piece of bark from the roots into the limbs; the crown in clumps of leaves, lit on their upper left, the
lower ones over the ones above, leaves only where two tones or two clumps meet; ragged gaps typed onto the limbs, so that a limb runs
through each from edge to edge; the crown's shade falling over the wood in leaf shapes. Every leaf is one of the hand-typed shapes of
yard4_f.LEAFSET, every colour one of each kind's own ramp. 1 art px = 1 game px, 32 px a tile, light from the top left.
Each tree comes as its own layers: the tree; the wind's two frames (whole clumps 1 px over with their outline: first the windward ones, then
the rest); its moonlight (a line along the upper left of each mass, a faint light over the leaves that face it); its shadow (soft on the
light side, darker where the roots stand) and its fallen leaves; its stump and its felled log with their shadows.
Read only here: yard_f, yard3_f, yard4_f (canvas, leaf shapes, the crown's light)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import yard_f as Y
import yard3_f as W
import yard4_f as X4

Cv, M, OUT = Y.Cv, Y.M, Y.OUT

# ================================================================ ramps (7 steps, deep to light: the shade sinks toward plum, the light stays under 90 %)
RAMP = {
    'maple_gold': ['#3b2a30', '#5e3d2c', '#8a5d2c', '#b4873a', '#cfa64c', '#dfc068', '#ebd898'],
    'maple_red': ['#381b29', '#55202c', '#77292d', '#963530', '#b14936', '#c86545', '#db8a5e'],
    'maple_green': ['#282d35', '#37453a', '#4c5f3b', '#697d40', '#8b984a', '#adb158', '#cfca72'],
    'oak_green': ['#262b30', '#31402f', '#435532', '#5b6d38', '#778443', '#949a50', '#b4b064'],
}
# the first turning on a green tree: whole clumps gone yellow (the maple) or russet (the oak), single leaves of it strewn round them
AUTUMN = {'maple_green': ['#38302f', '#55452f', '#7b6631', '#a48a3a', '#c2a648', '#d6bf60', '#e6d68c'],
          'oak_green': ['#33292d', '#4b352d', '#674a2e', '#856236', '#a27d42', '#ba9853', '#cfb36d']}
COOL = '#29304a'                       # what the underside of a crown leans toward: the cool of the sky under it
WOOD = ['#4e3427', '#7c573b', '#a67d55', '#c9a173', '#e2c697']                 # cut wood: the end of a log, the top of a stump
SHADE = (38, 26, 44)                   # the ground shadow's colour (the yard's oak_shade) and its strengths: where the roots stand, full, soft
SH_CORE, SH_A, SH_SOFT = 118, 84, 44
EDGE = (104, 128, 178)                 # the moon's light (the yard's put(edge=...)): white-blue, its strength as alpha
BARK = W.BARK                          # the yard's bark: plum-black, dark, base, light, the pale of a broken plate
BARKG = ['#2d2229', '#46383a', '#66554f', '#857267', '#a89584']                 # a maple's: greyer, smoother


# ================================================================ the wood
def curve(pts, n=9):
    """a line of points (x, y, half width) drawn through smoothly (Catmull-Rom). -> its fine points"""
    P = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        for t in np.arange(n) / n:
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    out.append(P[-2])
    q = np.array(out)
    q[:, 2] = np.maximum(q[:, 2], .55)
    return q


def timber(w, h, tubes, bark, seed, cleft=1.0, sink=(), sun=(.88, .55)):
    """the bole, its roots and its limbs as one piece: every tube a rounded ridge, the highest one showing; where one grows out of another
    the ridges run together; lit from the upper left in four tones; the bark's clefts run along each tube and on into the next. sink: how
    much lower a tube lies (a limb behind the bole). -> Cv"""
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    Zt = np.full((h, w), -9.)
    NX, NY, S, A, R, I = (np.zeros((h, w)) for _ in range(6))
    for q, pts in enumerate(tubes):
        c = curve(pts)
        run = 0.0
        lo = sink[q] if q < len(sink) else 0
        for a, b in zip(c, c[1:]):
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = np.hypot(dx, dy)
            if L < 1e-6:
                continue
            r = max(a[2], b[2]) + 1
            x0, x1 = int(max(0, min(a[0], b[0]) - r)), int(min(w, max(a[0], b[0]) + r + 2))
            y0, y1 = int(max(0, min(a[1], b[1]) - r)), int(min(h, max(a[1], b[1]) + r + 2))
            if x1 <= x0 or y1 <= y0:
                run += L
                continue
            X_, Y_ = xs[y0:y1, x0:x1], ys[y0:y1, x0:x1]
            t = np.clip(((X_ - a[0]) * dx + (Y_ - a[1]) * dy) / L ** 2, 0, 1)
            ox, oy = X_ - a[0] - t * dx, Y_ - a[1] - t * dy
            wd = a[2] + (b[2] - a[2]) * t
            d2 = ox * ox + oy * oy
            z = np.where(d2 <= wd * wd, np.sqrt(np.maximum(wd * wd - d2, 0)) - lo, -9)
            sl = (slice(y0, y1), slice(x0, x1))
            up = z > Zt[sl]
            for F, v in ((Zt, z), (NX, ox / wd), (NY, oy / wd), (S, (dx * oy - dy * ox) / L / wd), (A, run + t * L), (R, wd), (I, np.full(z.shape, q))):
                F[sl][up] = v[up]
            run += L
    m = Zt > -9
    k = ndi.gaussian_filter(m.astype(float), .8) + 1e-6
    nx, ny = ndi.gaussian_filter(np.where(m, NX, 0), .8) / k, ndi.gaussian_filter(np.where(m, NY, 0), .8) / k
    l = -sun[0] * nx - sun[1] * ny
    c = Cv(w, h)
    t = np.where(l > .52, 3, np.where(l > -.12, 2, np.where(l > -.58, 1, 0)))
    for q in range(4):
        c.on(m & (t == q), bark[q])
    rng = np.random.default_rng(seed + 900)
    for q, pts in enumerate(tubes):                                                # the clefts, each a wandering line with its right lip lit
        me = m & (I == q) & (R > 2.2)
        if not me.any():
            continue
        top_w, ln = max(p[2] for p in pts), A[me].max()
        for i in range(int(round(top_w * .85 * cleft)) + 1):
            s0 = rng.uniform(-.75, .8)
            a0 = rng.uniform(-8, ln * .8)
            run = me & (np.abs((S - s0 - .10 * np.sin(A * .21 + i * 2.1 + seed)) * R) < .60) & (A >= a0) & (A <= a0 + rng.uniform(9, 26))
            run &= np.sin(A * .55 + i * 1.7) > -.86                                 # it breaks
            c.on(run & (t >= 1), bark[0] if rng.random() < .35 else bark[1])
            c.on(run & (t <= 1), bark[0])
            c.on(np.roll(run, 1, 1) & me & ~run & (t >= 2), bark[4] if rng.random() < .4 else bark[3])
    return c


def roots(fx, fy, w, plan):
    """the root flare: plan = [(where it ends, x, y from the foot; its half width at the bole)], each a tube from inside the bole's foot
    running out over the ground and into it"""
    out = []
    for (ex, ey, r) in plan:
        sx = np.clip(ex * .28, -w * .55, w * .55)
        out.append([(fx + sx, fy - 11 - abs(ex) * .25, r * .8), (fx + sx + (ex - sx) * .35, fy - 4 + ey * .3, r), (fx + sx + (ex - sx) * .75, fy + ey * .75, r * .72),
                    (fx + ex, fy + ey, .9)])
    return out


def at_height(bole, up, fy):
    """the bole's own point (x, y, half width) that many px over the ground"""
    c = curve(bole)
    i = int(np.argmin(np.abs((fy - c[:, 1]) - up)))
    return c[i]


def limb_from(bole, fy, up, end, w0, bow=.5, w1=1.0, out=.0):
    """a limb that leaves the bole at that height and goes to end: it starts with the bole's own run, then turns away. bow: how far it climbs
    before it turns (.5 straight, 1 up first, 0 out first)"""
    x, y, r = at_height(bole, up, fy)
    x0, y0, _ = at_height(bole, max(0, up - 14), fy)
    ex, ey = end
    m1 = (x + (ex - x) * (.40 - .22 * (bow - .5)), y + (ey - y) * (.36 + .30 * (bow - .5)), w0 * .84 + w1 * .16)
    m2 = (x + (ex - x) * (.74 - .12 * (bow - .5)), y + (ey - y) * (.70 + .16 * (bow - .5)), w0 * .5 + w1 * .5)
    return [(x0, y0, min(w0 * .9, r)), (x, y, w0), m1, m2, (ex, ey, w1)]


def twig_from(limb, t, dx, dy, w0=1.6, w1=.6):
    c = curve(limb)
    x, y, r = c[int(t * (len(c) - 1))]
    return [(x, y, min(w0, r)), (x + dx * .5, y + dy * .6, (w0 + w1) / 2), (x + dx, y + dy, w1)]


# ================================================================ a crown in clumps
def _poisson(m, gap, rng):
    """points inside a mask, never nearer each other than gap"""
    ys, xs = np.nonzero(m)
    pts = np.zeros((0, 2))
    for i in rng.permutation(len(ys)):
        p = np.array([xs[i], ys[i]], float)
        if not len(pts) or np.min(np.hypot(*(pts - p).T)) >= gap:
            pts = np.vstack([pts, p])
    return pts


def ragged(h, w, gaps, seed=0):
    """the gaps in a crown: each (x, y, half length, half height, slant in degrees), three or four bites that run together along its slant, no
    two alike. -> mask"""
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    m = np.zeros((h, w), bool)
    for i, (gx, gy, rx, ry, rot) in enumerate(gaps):
        rng = np.random.default_rng(seed * 101 + i * 13 + 5)
        rx, ry = rx * 1.15 + 1, ry * 1.15 + 1
        a = np.radians(rot)
        for k, sz in ((-.62, .62), (-.05, 1.0), (.55, .74), (.95, .42)):
            cx = gx + np.cos(a) * rx * k * .8 + rng.uniform(-.18, .18) * rx
            cy = gy + np.sin(a) * rx * k * .8 + rng.uniform(-.28, .28) * ry
            u = ((xs - cx) * np.cos(a) + (ys - cy) * np.sin(a)) / (rx * .66 * sz + .8)
            v = (-(xs - cx) * np.sin(a) + (ys - cy) * np.cos(a)) / (ry * 1.25 * sz * rng.uniform(.8, 1.15) + .8)
            th = np.arctan2(v, u)
            m |= u * u + v * v <= (1 + .22 * np.sin(3 * th + rng.uniform(0, 6)) + .14 * np.sin(5 * th + rng.uniform(0, 6))) ** 2
    return m


def crown(w, h, lobes, ramp, rng, rad=(12, 10), gap=15.0, mix=(.75, .35), gaps=(), turn=None, seed=0, under=13.0, wob=.10, gain=3.0, mid=2.9,
          step=3.6, near=1.3, inner=.03, size=('mid', 'big'), tip=(-1.0, 1.4), one=True, fill=True, droop=.25, sag=.36, way=None):
    """the crown's leaves: clumps set inside the masses, each a rounded handful with a wavering edge, the lower ones over the ones above; each
    clump one tone or two by its light; leaves where two tones or two clumps meet and out of every rim. The lowest leaves lie in the crown's
    own cool shade, and so do the leaves over a gap; those under one catch the light. turn = dict(ramp, at=[(x, y, how far)], strew): the clumps
    round those points turned whole, single turned leaves among their neighbours. -> dict(leaf Cv without outline, own (whose clump each px
    is), tone, m, hole, l, P)"""
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    m0, lb, _, LV, lw = X4.crown_light(lobes, h, w)
    P = _poisson(ndi.binary_erosion(m0, iterations=int(rad[1] * .55)), gap, rng)
    P = P[np.argsort(P[:, 1] + rng.uniform(-2, 2, len(P)))]                       # the top ones first
    own, U, V = np.full((h, w), -1), np.zeros((h, w)), np.zeros((h, w))
    for q, (cx, cy) in enumerate(P):
        rx, ry = rad[0] * rng.uniform(.82, 1.2), rad[1] * rng.uniform(.82, 1.2)
        th = np.arctan2(ys - cy, xs - cx)
        f1, f2 = rng.uniform(0, 6.28, 2)
        k = 1 + wob * np.sin(3 * th + f1) + wob * .6 * np.sin(5 * th + f2)
        u, v = (xs - cx) / (rx * k), (ys - cy) / (ry * k)
        inn = u * u + v * v <= 1
        own[inn], U[inn], V[inn] = q, u[inn], v[inn]
    body = (own >= 0) | ndi.binary_erosion(m0, iterations=3)
    if fill:
        body = ndi.binary_fill_holes(body)
    hole = ragged(h, w, gaps, seed) & body
    m = body & ~hole
    near_q = ndi.distance_transform_edt(own < 0, return_distances=False, return_indices=True)
    own = np.where(body, own[near_q[0], near_q[1]], -1)
    nz = np.sqrt(np.clip(1 - U * U - V * V, 0, 1))
    l = mix[0] * lb + mix[1] * (-.48 * U - .72 * V + .30 * nz - .12)
    low = np.where(body.any(0), h - 1 - np.argmax(body[::-1], 0), 0).astype(float)      # each column's lowest leaf, evened out
    low = ndi.gaussian_filter1d(np.where(low > 0, low, low.max()), 3.0)[None, :]
    d = low - ys + 3.0 * np.sin(xs * .31 + seed) + 2.0 * np.sin(xs * .83)
    half = ys > (ys[body].min() + ys[body].max()) / 2
    uk = under * (.35 + .75 * np.clip((LV + .1) / .9, 0, 1))                       # not one level band: deep under the belly of each mass, thin where two meet
    und = body & (d < uk) & half
    l = np.where(und, l - sag * (1 - np.clip(d, 0, uk) / uk) ** .7, l)
    l = np.where(body & ~und, l - sag * .55 * np.clip((LV - .45) / .5, 0, 1) * np.clip((ys - ys[body].min()) / np.ptp(ys[body]) * 1.6 - .3, 0, 1), l)
    for r in range(1, 6):                                                          # over a gap the leaves' undersides, under it their tops
        l = l - .13 * np.roll(hole, -r, 0) + .05 * np.roll(hole, r, 0) * (r < 4)
    l = np.where(m, l, 0)
    return leafing(w, h, m, own, l, U, V, P, ramp, rng, hole=hole, und=und, lb=lb, turn=turn, gap=gap, gain=gain, mid=mid, step=step, near=near, inner=inner,
                   size=size, tip=tip, one=one, droop=droop, way=way)


def leafing(w, h, m, own, l, U, V, P, ramp, rng, hole=None, und=None, lb=None, turn=None, gap=15.0, gain=3.0, mid=2.9, step=3.6, near=1.3, inner=.03,
            size=('mid', 'big'), tip=(-1.0, 1.4), one=True, droop=.25, way=None, least=40):
    """the leaves of any masses: m where they are, own whose each px is, l the light on it, U, V where in its mass it lies, P the masses'
    middles; way = (dx, dy) fields, the way the needles run (else they fan out from each clump's middle). -> crown()'s dict"""
    hole = np.zeros((h, w), bool) if hole is None else hole
    und = np.zeros((h, w), bool) if und is None else und
    lb = l if lb is None else lb
    t = np.clip(mid + gain * l, 0, len(ramp) - 1.01)
    T = t.astype(int)
    # which clumps have turned
    turned = np.zeros(len(P) + 1, bool)
    strew = np.zeros(len(P) + 1)
    if turn:
        for (ax, ay, far) in turn['at']:
            dd = np.hypot(P[:, 0] - ax, P[:, 1] - ay)
            turned[:-1] |= dd < far
            turned[int(np.argmin(dd))] = True
        for q in range(len(P)):
            if not turned[q]:
                dd = np.min(np.hypot(P[turned[:-1], 0] - P[q, 0], P[turned[:-1], 1] - P[q, 1]))
                strew[q] = turn.get('strew', .5) * np.clip(1 - (dd - gap * .9) / (gap * 1.3), 0, 1)
    fld = ndi.gaussian_filter(np.random.default_rng(len(P) * 7 + w).normal(size=(h, w)), 1.9)
    tw = turned[own] & m & (fld / fld.std() > -.15)                                # turned leaves in handfuls, the green still showing between them
    R2 = turn['ramp'] if turn else ramp
    c = Cv(w, h)
    tone = np.full((h, w), -1)
    for q in range(len(ramp)):
        c.on(m & (T == q) & ~tw, ramp[q])
        c.on(m & (T == q) & tw, R2[q])
    tone[m] = T[m]
    who = np.where(m, own, -1)
    edge = np.zeros((h, w), bool)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        edge |= (T != np.roll(np.roll(T, dy, 0), dx, 1)) | (own != np.roll(np.roll(own, dy, 0), dx, 1))
    edge &= m
    dist = ndi.distance_transform_edt(~edge)
    soft = ndi.gaussian_filter(m.astype(float), 2.0)
    gy, gx = np.gradient(soft)
    L = []
    for j, y in enumerate(np.arange(0, h, step * .8)):
        for x in np.arange((j % 2) * step / 2, w, step):
            X, Y_ = int(round(x + rng.uniform(-.45, .45) * step)), int(round(y + rng.uniform(-.45, .45) * step))
            if not (0 <= X < w and 0 <= Y_ < h and m[Y_, X]):
                continue
            ins = dist[Y_, X] > near
            q = own[Y_, X]
            lone = strew[q] > 0 and rng.random() < strew[q] * .55                     # a single turned leaf among the green
            if ins and not lone and rng.random() > (inner if not turned[q] else .30):
                continue
            a = rng.uniform(-1.2, 1.2)
            L.append((t[Y_, X] + (.6 if lone else rng.choice((-.5, .5)) if not ins else .5) + rng.uniform(-.2, .2), Y_, X,
                      X4._dir(U[Y_, X] * .8 + a * .8, .45 + V[Y_, X] * .4 + rng.uniform(-.5, .5)) if way is None else
                      X4._dir(way[0][Y_, X] + a * .35, way[1][Y_, X] + rng.uniform(-.35, .35)), size[int(rng.integers(0, len(size)))], q, (turned[q] and rng.random() < .68) or lone, ins))
    e = m & ~ndi.binary_erosion(m)
    wide_hole = ndi.binary_dilation(hole, iterations=2)
    open_core = ndi.binary_erosion(hole, iterations=2)                               # no leaf hangs right across a gap
    ey, ex = np.nonzero(e)
    got = []
    for i in rng.permutation(len(ey)):
        if all((ey[i] - p) ** 2 + (ex[i] - q) ** 2 >= (step * .95) ** 2 for p, q in got):
            got.append((ey[i], ex[i]))
            g = np.hypot(gx[ey[i], ex[i]], gy[ey[i], ex[i]]) + 1e-6
            u, v = -gx[ey[i], ex[i]] / g, -gy[ey[i], ex[i]] / g                      # straight out of the crown, or into a gap
            a, o, q = rng.uniform(-1.1, 1.1), rng.uniform(*tip), own[ey[i], ex[i]]
            gapside = wide_hole[ey[i], ex[i]]                                        # into a gap only small ones, so that it stays open
            if gapside:
                o = rng.uniform(-1.5, .2)
            L.append((t[ey[i], ex[i]] + rng.uniform(-.2, .2), int(round(ey[i] + v * o)), int(round(ex[i] + u * o)),
                      X4._dir(u - v * a, v + u * a + droop) if way is None else X4._dir(way[0][ey[i], ex[i]] + u * .6, way[1][ey[i], ex[i]] + v * .6 + droop), size[0 if gapside else int(rng.random() < .6)], q, (turned[q] and rng.random() < .75) or rng.random() < strew[q] * .4, False))
    for (k, y, x, d_, s_, q, tn, ins) in sorted(L, key=lambda q: (int(q[0]), rng.random())):
        k = int(k)
        dk = 1 if rng.random() < (.60 if 2 <= k <= 3 else .35) and not ins else 0
        rp = R2 if tn else ramp
        for (j, i, b) in X4.LEAFSET[s_, d_]:
            if 0 <= y + j < h and 0 <= x + i < w and not open_core[y + j, x + i]:
                kk = int(np.clip(k - b * dk, 0, len(ramp) - 1))
                c.a[y + j, x + i] = Y.rgb(rp[kk]) + (255,)
                tone[y + j, x + i], who[y + j, x + i] = kk, q
    if one:
        X4.keep_one(c)
    lab, n = ndi.label(c.m, np.ones((3, 3)))
    sz = ndi.sum(c.m, lab, range(1, n + 1)) if n else []
    for i in range(n):
        if sz[i] < least:
            c.a[lab == i + 1] = 0
    cool = lambda rp: [M(r, COOL, .30) for r in rp]
    for rp in ((ramp,) if not turn else (ramp, R2)):
        _recolour(c, und, rp[:4], cool(rp)[:4])                                      # the underside: darker and cooler
    g = c.m
    return dict(leaf=c, own=np.where(g, who, -1), tone=np.where(g, tone, -1), m=g, hole=hole & ~g, l=l, P=P, U=U, V=V, lb=lb, ramp=ramp, cool=cool(ramp))


def _recolour(c, mask, src, dst):
    """every pixel of the canvas inside the mask that is src[k] becomes dst[k]"""
    a = c.a
    o = a.copy()
    for s, d in zip(src, dst):
        hit = mask & (o[..., 3] > 0) & np.all(o[..., :3] == np.array(Y.rgb(s)), -1)
        a[hit, :3] = Y.rgb(d)


def outlined(leaf, ramp):
    """the crown with its outline: the warm dark line where it turns from the light, the leaves' own dark where it faces it; only round its
    outside: a gap has no rim but the dark under the leaves over it"""
    c = Cv(leaf.w, leaf.h)
    c.a = leaf.a.copy()
    g = c.m
    lab, _ = ndi.label(np.pad(~g, 1, constant_values=True))
    sky = (lab == lab[0, 0])[1:-1, 1:-1]
    p = np.pad(g, 1)
    r = (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~g
    s = ndi.gaussian_filter(g.astype(float), 2.2)
    gy, gx = np.gradient(s)
    lit = (gx * .55 + gy * .83) / (np.hypot(gx, gy) + 1e-6)
    c.on(r & sky, OUT)
    c.on(r & sky & (lit > .20), M(ramp[0], OUT, .35))
    c.on(r & sky & (lit > .50), M(ramp[0], ramp[1], .60))
    c.on(r & ~sky & p[:-2, 1:-1], ramp[0])
    return c


def behind(cr, thick=.34, seed=0):
    """through a gap: the far side of the crown in the dark, hanging down from the gap's upper edge in ragged leaves; the rest is open"""
    h, w = cr['m'].shape
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    b = Cv(w, h)
    lab, n = ndi.label(ndi.binary_dilation(cr['hole'], iterations=2))
    ramp = cr['ramp']
    rng = np.random.default_rng(seed + 77)
    for i in range(1, n + 1):
        k = lab == i
        yy, xx = np.nonzero(k)
        x0, x1, y0, y1 = xx.min(), xx.max(), yy.min(), yy.max()
        f = (ys - y0) / max(1, y1 - y0) + .35 * np.sin(xs * .55 + rng.uniform(0, 6)) + .28 * (xs - (x0 + x1) / 2) / max(1, x1 - x0) * rng.choice((-1, 1))
        b.on(k & (f < thick), cr['cool'][0])
        b.on(k & (f < thick - .22) & (np.sin(xs * .8 + ys * .5) > .1), cr['cool'][1])
    ey, ex = np.nonzero(b.m & ~ndi.binary_erosion(b.m) & cr['hole'])
    for i in rng.permutation(len(ey))[:len(ey) // 4]:
        for (j, q, _) in X4.LEAFSET['mid', int(rng.choice((45, 90, 135)))]:
            b.px(ex[i] + q, ey[i] + j, cr['cool'][0])
    return b


def shaded(wood, cr, bark, reach=12, seed=0):
    """the crown's shade on the wood under it, in leaf shapes: a step darker for a hand's breadth under every leaf in front of it, two steps
    right under the hem, its lower edge typed leaves and a few loose ones, a fleck of sun or two inside"""
    m = cr['m']
    h, w = m.shape
    ys, xs = np.mgrid[0:h, 0:w]
    rng = np.random.default_rng(seed + 31)
    n = ndi.gaussian_filter(rng.random((h, w)), 2.4)
    n = (n - n.mean()) / (n.std() + 1e-9)
    a = np.zeros((h, w), bool)
    deep = a.copy()
    for r in range(1, reach + 7):
        s = np.roll(np.roll(m, r, 0), int(r * .35), 1)
        a |= s & (r <= reach + 3.0 * n)
        deep |= s & (r <= 4)
    e = a & ~ndi.binary_erosion(a) & wood.m
    ey, ex = np.nonzero(e)
    for i in rng.permutation(len(ey))[:max(3, len(ey) // 4)]:
        for (j, q, _) in X4.LEAFSET['big', int(rng.choice((45, 90, 135)))]:
            if 0 <= ey[i] + j < h and 0 <= ex[i] + q < w:
                a[ey[i] + j, ex[i] + q] = True
    yy, xx = np.nonzero(wood.m & ~a & np.roll(a, 6, 0))
    for i in rng.permutation(len(yy))[:4]:                                          # loose ones below
        for (j, q, _) in X4.LEAFSET['mid', int(rng.choice((45, 135)))]:
            a[min(h - 1, yy[i] + j), min(w - 1, xx[i] + q)] = True
    yy, xx = np.nonzero(wood.m & a & ~deep)
    for i in rng.permutation(len(yy))[:3]:                                          # sun through the leaves
        for (j, q, _) in X4.LEAFSET['mid', int(rng.choice((45, 135)))]:
            a[min(h - 1, yy[i] + j), min(w - 1, xx[i] + q)] = False
    Y.drop(wood, a & wood.m, [bark], 1)
    Y.drop(wood, deep & wood.m, [bark], 1)


# ================================================================ wind, moon
def lean(cr, phase, amp=3):
    """how far each clump goes to the right in a gust. phase 1: the crown's top leans amp px, its middle less, its hem not yet; phase 2: the hem
    follows, the top is already on its way back. Whole clumps, so that a clump keeps its leaves and its outline. -> px (h, w)"""
    m, P = cr['m'], cr['P']
    ys = np.nonzero(m)[0]
    y0, y1 = ys.min(), ys.max()
    f = np.clip(1 - (P[:, 1] - y0) / max(1, y1 - y0) * 1.12, 0, 1)                    # 1 the top, 0 the hem
    s = np.round(amp * f ** .85) if phase == 1 else np.round(amp * (.68 - .30 * f))
    return np.append(s, 0).astype(int)[cr['own']] * m


def carried(a, sh, fill=None):
    """a picture (h, w, 4) with each px carried sh px to the right, the px of the clump in front last; fill: what shows where a clump has left its neighbour"""
    b = np.zeros_like(a) if fill is None else fill.copy()
    for s in range(0, int(sh.max()) + 1):
        k = (sh == s) & (a[..., 3] > 0)
        k[:, a.shape[1] - s:] = False
        y, x = np.nonzero(k)
        b[y, x + s] = a[y, x]
    return b


def swayed(cr, phase, amp=3):
    """the crown in a gust. -> (its leaves, how far each px went)"""
    leaf, sh = cr['leaf'], lean(cr, phase, amp)
    m = cr['m']
    dark = np.zeros_like(leaf.a)                                                     # between two clumps that have parted: the shade there
    dark[m] = Y.rgb(cr['cool'][1]) + (255,)
    n = Cv(leaf.w, leaf.h)
    n.a = carried(leaf.a, sh)
    gap = ~n.m & m & ndi.binary_closing(np.pad(n.m, 4), np.ones((1, 5)))[4:-4, 4:-4] & ~cr['hole']
    n.a[gap] = dark[gap]
    return n, sh


def moonlit(img, cr=None, wood=None, seed=0):
    """what the moon adds at night (screened over the dark, times .27 far from a lamp): over the leaves that face it a faint light by their
    tone, so that a crown stands off the ground whatever its colour; along the upper left of each mass a line, whole from end to end; down
    the left of the bole a thinner one"""
    h, w = img.shape[:2]
    m = img[..., 3] > 0
    al = np.zeros((h, w))
    if cr is not None:
        g = cr['m']
        ton = cr['tone']
        want = np.array([5, 9, 15, 25, 36, 43, 47, 47.])[np.clip(ton, 0, 7)]          # the same moonlight on every kind, however dark its leaf
        v = (img[..., :3] / 255.) @ np.array([.3, .59, .11])
        have = v * (.24 + .76 * v) * 54 + 1                                          # what the game's night leaves of it by itself
        al = np.where(g, np.clip((want - have) / 34., 0, .74), 0)
        own = cr['own']
        up, le = np.roll(own, 1, 0), np.roll(own, 1, 1)
        s = ndi.gaussian_filter(g.astype(float), 1.6)
        gy, gx = np.gradient(s)
        f = (gx * .62 + gy * .78) / (np.hypot(gx, gy) + 1e-6)
        U, V = cr['U'], cr['V']
        rim = g & ((up < 0) | (le < 0) | (np.roll(up, 1, 1) < 0))
        near_gap = ndi.binary_dilation(cr['hole'], iterations=3)                    # no rim light in or round a gap
        out = rim & (f > .30) & ~near_gap
        inn = g & ~rim & ~near_gap & ((up != own) | (le != own)) & (-.62 * U - .78 * V > .60) & (ton >= 3) & (cr['lb'] > .02)
        lab, n = ndi.label(inn, np.ones((3, 3)))
        if n:
            sz = ndi.sum(inn, lab, range(1, n + 1))
            inn &= np.isin(lab, 1 + np.nonzero(np.array(sz) >= 6)[0])
        al = np.where(inn, .66, al)
        al = np.where(out, .95, al)
    if wood is not None:
        k = wood & m & ~(cr['m'] if cr is not None else False)
        p = np.pad(k, 1)
        e = k & ~p[1:-1, :-2]
        v = (img[..., :3] / 255.) @ np.array([.3, .59, .11])
        al = np.where(k & (al == 0), np.clip(.06 + .42 * v, .10, .30), al)          # the lit upper sides of the limbs a step above the rest
        al = np.where(e, .62, al)
    o = np.zeros((h, w, 4), np.uint8)
    o[..., :3] = EDGE
    o[..., 3] = np.round(255 * np.clip(al, 0, 1) * m)
    return o


# ================================================================ the ground under a tree
def touch(m):
    """the px that stand on the ground: each column's lowest px of a mask, as runs [x0, x1, y] (spr/v3/touch.json's form)"""
    runs, cur = [], None
    for x in range(m.shape[1]):
        col = np.nonzero(m[:, x])[0]
        if not len(col):
            cur = None
            continue
        y = int(col.max())
        if cur and cur[2] == y and cur[1] == x - 1:
            cur[1] = x
        else:
            cur = [x, x, y]
            runs.append(cur)
    lo = max(r[2] for r in runs)
    return [r for r in runs if r[2] >= lo - 5]


def shadow(m, wood, foot, size, sfoot, seed, flat=.30, over=(14, 5), open_=.40):
    """the tree's shade on the ground: its crown laid flat, down and to the right of the foot, broken where the sun comes through, its rim in
    leaves, soft on the side toward the light; the bole's own strip leading into it; darker close round the roots. -> RGBA (size)"""
    import yard2
    w, h = size
    fx, fy = foot
    gx, gy = sfoot
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    ys, xs = np.nonzero(m)
    cy = (ys.min() + ys.max()) / 2
    k = np.zeros((h, w), bool)
    X_, Y_ = np.round(xs - fx + gx + over[0]).astype(int), np.round((ys - cy) * flat + gy + over[1]).astype(int)
    ok = (X_ >= 3) & (X_ < w - 3) & (Y_ >= 2) & (Y_ < h - 3)
    k[Y_[ok], X_[ok]] = True
    k = ndi.binary_closing(k, iterations=2)
    n = yard2.field(w, h, 13, 61 + seed) + .6 * yard2.field(w, h, 5, 62 + seed)
    y0, y1, x0, x1 = *[f(np.nonzero(k)[0]) for f in (np.min, np.max)], *[f(np.nonzero(k)[1]) for f in (np.min, np.max)]
    u, v = (xx - (x0 + x1) / 2) / ((x1 - x0) / 2 + 1), (yy - (y0 + y1) / 2) / ((y1 - y0) / 2 + 1)      # its ends round off, never a straight side
    k &= np.abs(u) ** 2.2 + np.abs(v) ** 2.0 + .34 * n < 1.02
    d = ndi.distance_transform_edt(k)
    k &= ~((n * 1.0 > open_) & (d < 9)) & ~(n > open_ + .42)
    k = ndi.binary_opening(k, iterations=1)
    rng = np.random.default_rng(seed + 7)
    ey, ex = np.nonzero(k & ~ndi.binary_erosion(k))
    for i in rng.permutation(len(ey))[:len(ey) // 5]:
        for (j, q, _) in X4.LEAFSET['big', int(rng.choice((0, 45, 135, 180)))]:
            if 0 < ey[i] + j < h - 1 and 0 < ex[i] + q < w - 1:
                k[ey[i] + j, ex[i] + q] = True
    lab, nn = ndi.label(k)
    if nn:
        sz = ndi.sum(k, lab, range(1, nn + 1))
        k = np.isin(lab, 1 + np.nonzero(np.array(sz) >= 14)[0])
    g = ndi.gaussian_filter(k.astype(float), 2.0)
    gy_, gx_ = np.gradient(g)
    soft = k & ~ndi.binary_erosion(k, iterations=3) & ((gx_ * .6 + gy_ * .8) > .02)
    s = np.zeros((h, w, 4), np.uint8)
    s[..., :3] = SHADE
    s[..., 3] = np.where(k, SH_A, 0)
    s[soft, 3] = SH_SOFT
    c = contact(wood, foot, (w, h), sfoot)
    s[..., 3] = np.maximum(s[..., 3], c)
    return s


def contact(m, foot, size, sfoot, reach=5):
    """the dark close under what stands on the ground: a band along its lowest px, a little wider to the right. -> alpha"""
    w, h = size
    a = np.zeros((h, w), np.uint8)
    for (x0, x1, y) in touch(m):
        for x in range(x0, x1 + 1):
            X, Y_ = x - foot[0] + sfoot[0], y - foot[1] + sfoot[1]
            for r, dx, v in ((2, reach + 2, SH_SOFT), (1, reach, SH_A), (1, 2, SH_CORE)):
                for q in range(-1 if r == 1 else -2, dx + 1):
                    for j in range(-2, r + 1):
                        if 0 <= Y_ + j < h and 0 <= X + q < w:
                            a[Y_ + j, X + q] = max(a[Y_ + j, X + q], v)
    return a


def fallen(ramp, size, sfoot, seed, n=14, spread=(50, 15), at=(12, 5)):
    """a few of the tree's own leaves under it, in its mid and light tones: some by themselves, some in twos and threes. -> RGBA (size)"""
    rng = np.random.default_rng(seed * 7 + 41)
    c = Cv(*size)
    fx, fy = sfoot
    got = []
    for _ in range(n * 8):
        if len(got) >= n:
            break
        if got and rng.random() < .3:
            p = got[int(rng.integers(0, len(got)))]
            x, y = p[0] + int(rng.integers(-7, 8)), p[1] + int(rng.integers(-4, 5))
        else:
            a, r = rng.uniform(0, 6.283), rng.uniform(.15, 1) ** .6
            x, y = int(round(fx + at[0] + np.cos(a) * spread[0] * r)), int(round(fy + at[1] + np.sin(a) * spread[1] * r))
        if any(abs(x - p) < 4 and abs(y - q) < 3 for p, q in got) or abs(x - fx) < 15 and -8 < y - fy < 5 or not (4 < x < size[0] - 5 and 3 < y < size[1] - 4):
            continue
        got.append((x, y))
        k = int(rng.choice((2, 3, 4, 4, 5)))
        for (j, i, b) in X4.LEAFSET['mid' if rng.random() < .6 else 'dash', int(rng.integers(0, 8)) * 45]:
            c.px(x + i, y + j, ramp[max(0, k - b)])
    return c.a


# ================================================================ the broadleaves
# A tree's table: size of its canvas; bole = [(x from the foot, height, half width)] up into the crown; c = the crown's middle (x, height);
# mass = [(x, y, half width, half height)] from there; limbs = [(height it leaves the bole, x, y of its end from the crown's middle, half
# width, bow)]; twigs = [(limb, how far along it, dx, dy)]; roots = [(x, y, half width)]; gaps = [(x, y, half length, half height,
# slant)] each on a limb's way; turn = [(x, y, how far)] the clumps gone over first, on the green ones.
SHSIZE, SHFOOT = (236, 74), (96, 28)
TREES = {
    # ---- the gold maple: an egg with its point up; a broad one with a saddle in its top; a tall flame leaning right
    'maple_gold_a': dict(size=(176, 200), c=(2, 100), bole=[(0, 2, 7.6), (-1, 16, 6.6), (2, 34, 6.2), (3, 52, 5.0), (0, 78, 3.6), (4, 118, 1.6)],
        mass=[(2, -44, 24, 20), (-22, -26, 27, 21), (24, -20, 27, 22), (-36, 2, 27, 22), (38, 8, 26, 21), (2, 2, 34, 26), (-20, 26, 26, 17), (26, 28, 24, 15), (-46, 24, 15, 12)],
        limbs=[(36, -36, -8, 4.2, .6), (42, 38, -2, 4.6, .55), (56, -20, -34, 2.6, .5), (64, 24, -30, 2.4, .5), (30, 26, 22, 2.4, .4)], twigs=[(0, .5, -12, -4), (1, .55, 10, -13)],
        roots=[(-17, 0, 3.6), (16, -2, 3.2), (-9, 5, 3.0), (6, 6, 2.8)], gaps=[(21, 31, 12, 6, -38), (-22, 21, 7, 4.2, 30), (13, 9, 4.4, 3.4, 10)]),
    'maple_gold_b': dict(size=(188, 188), c=(-2, 92), bole=[(0, 2, 8.4), (1, 14, 7.2), (-2, 28, 6.8), (-9, 44, 5.0), (-20, 66, 3.6), (-28, 96, 1.6)],
        mass=[(-26, -34, 30, 22), (26, -40, 23, 18), (46, -16, 24, 20), (-52, -8, 22, 20), (-4, -8, 34, 24), (52, 10, 20, 14), (-38, 20, 24, 18), (12, 12, 30, 14), (-60, 16, 13, 11), (60, 24, 14, 10), (-22, 28, 14, 10)],
        limbs=[(27, 30, -26, 5.0, .6), (40, -46, 0, 2.8, .4), (24, 50, 6, 3.0, .35), (52, -6, -30, 2.4, .7)], twigs=[(0, .45, 12, -8), (0, .7, -8, -10), (2, .6, 6, -10)],
        roots=[(-14, 2, 3.4), (19, 0, 3.8), (5, 6, 3.0), (-8, 5, 2.8), (-22, -2, 2.4)], gaps=[(24, 13, 9, 4.6, -24), (-40, 12, 6, 3.6, 12), (-34, 17, 5.4, 2.6, 62), (-9, -2, 5, 4.5, 80)]),
    'maple_gold_c': dict(size=(160, 214), c=(9, 108), bole=[(0, 2, 6.8), (1, 18, 5.8), (0, 38, 5.4), (5, 60, 4.4), (10, 90, 3.0), (20, 140, 1.4)],
        mass=[(12, -56, 18, 18), (-4, -42, 21, 18), (-16, -34, 17, 15), (24, -34, 21, 20), (-12, -20, 27, 20), (-24, -4, 25, 20), (24, -4, 27, 23), (-32, 18, 20, 15), (4, 18, 26, 14), (37, 22, 18, 15), (20, 30, 14, 10)],
        limbs=[(40, -28, 4, 3.6, .55), (48, 32, 2, 3.8, .6), (70, -16, -28, 2.4, .5), (84, 28, -26, 2.2, .5), (34, 36, 26, 2.0, .3)], twigs=[(0, .55, -4, -12), (1, .5, 10, -4)],
        roots=[(-12, 0, 3.2), (16, 1, 3.4), (4, 6, 2.6), (-6, 4, 2.4)], gaps=[(-17, 22, 10, 4.8, 60), (20, 4, 6, 4.4, -55), (14, -13, 5.6, 3.8, -30)]),
    # ---- the green maple: a wide dome with an arm hanging right; a young narrow one; an old one open in storeys
    'maple_green_a': dict(size=(188, 186), c=(-2, 92), bole=[(0, 2, 8.0), (-1, 14, 6.8), (1, 30, 6.4), (8, 46, 5.0), (14, 68, 3.4), (12, 100, 1.4)],
        mass=[(0, -36, 36, 21), (-36, -20, 27, 22), (36, -22, 27, 21), (-48, 6, 23, 20), (50, 4, 22, 20), (0, 2, 38, 26), (-22, 26, 27, 14), (30, 24, 24, 14), (58, 30, 14, 11)],
        limbs=[(30, -44, -6, 4.8, .55), (44, 48, 4, 3.4, .45), (40, -18, -26, 3.0, .6), (58, 32, -24, 2.2, .5), (34, -30, 22, 2.2, .3)], twigs=[(0, .5, -4, -14), (1, .6, 4, -12), (0, .7, -10, 5)],
        roots=[(-19, 1, 3.6), (13, -1, 3.2), (7, 6, 3.0), (-9, 5, 2.6)], gaps=[(-31, 17, 11, 5.4, 48), (36, 4, 4.4, 3.6, -45)],
        turn=[(-50, -8, 15), (-34, -28, 6)]),
    'maple_green_b': dict(size=(128, 168), c=(3, 88), bole=[(0, 2, 5.2), (-1, 16, 4.4), (2, 40, 3.9), (4, 66, 3.0), (3, 112, 1.2)],
        mass=[(2, -40, 19, 18), (-13, -22, 23, 20), (17, -18, 22, 20), (-18, 2, 23, 20), (20, 6, 22, 19), (0, 20, 25, 14), (-26, 16, 12, 10)],
        limbs=[(38, -22, 4, 2.6, .6), (46, 24, 2, 2.8, .6), (62, -14, -20, 1.9, .5), (72, 16, -20, 1.8, .5)], twigs=[(1, .5, 9, 0)],
        roots=[(-11, 1, 2.6), (11, 0, 2.8), (3, 5, 2.2), (-5, 4, 2.0)], gaps=[(17, 15, 8, 4.8, -55), (-14, -6, 3.8, 3.4, 50), (-20, 16, 3.6, 2.8, 20)], turn=[(20, -32, 9), (30, -8, 10), (24, 14, 7), (-26, 12, 5)]),
    'maple_green_c': dict(size=(192, 204), c=(2, 104), bole=[(0, 2, 8.6), (2, 16, 7.4), (0, 36, 6.6), (-5, 58, 5.4), (0, 88, 3.8), (7, 138, 1.6)],
        mass=[(6, -50, 30, 16), (-36, -26, 29, 17), (38, -22, 29, 17), (0, -16, 24, 17), (-46, 10, 24, 14), (34, 16, 32, 15), (-8, 14, 25, 14), (62, 8, 14, 10), (-22, 28, 16, 9), (4, 26, 17, 10)],
        limbs=[(44, -46, -14, 4.4, .45), (50, 44, -10, 4.2, .45), (30, -48, 16, 3.2, .3), (34, 52, 20, 3.4, .3), (80, 24, -44, 2.2, .5), (86, -18, -42, 2.0, .5)],
        twigs=[(0, .6, -6, -11), (1, .62, 8, -10), (3, .6, 4, -10)], roots=[(-20, 1, 4.0), (18, 1, 3.8), (-7, 6, 3.2), (9, 6, 3.0), (27, -3, 2.4)],
        gaps=[(31, 1, 12, 3.8, -12), (-39, -7, 9, 3.4, 8)], turn=[(56, 12, 14), (34, 22, 8)]),
    # ---- the red maple: old, low and broad, one arm out left; wind-shaped, its right side flat; two stems with a cleft of sky between
    'maple_red_a': dict(size=(196, 180), c=(-6, 86), bole=[(0, 2, 9.2), (1, 12, 8.0), (-2, 24, 7.4), (4, 42, 5.2), (12, 62, 3.8), (8, 92, 1.6)],
        mass=[(-10, -36, 30, 21), (24, -30, 26, 20), (-38, -16, 26, 21), (46, -8, 23, 19), (0, -6, 34, 23), (-56, 8, 22, 16), (36, 16, 26, 16), (-20, 20, 28, 15), (-70, 24, 13, 10)],
        limbs=[(24, -52, 4, 5.6, .45), (40, 44, 0, 3.6, .5), (36, -24, -22, 3.2, .6), (28, 44, 18, 2.8, .3), (54, 30, -28, 2.0, .5)], twigs=[(0, .5, 2, -14), (0, .72, -4, -10), (1, .6, 8, -8)],
        roots=[(-21, 0, 4.2), (20, 0, 4.0), (-10, 6, 3.4), (8, 6, 3.4)], gaps=[(-38, 16, 11, 5, 42), (28, 14, 7, 5, -52), (-9, 8, 5, 4.6, 60)]),
    'maple_red_b': dict(size=(152, 212), c=(-4, 110), bole=[(0, 2, 6.8), (2, 18, 5.8), (2, 40, 5.2), (-3, 62, 4.4), (-4, 92, 3.0), (-9, 144, 1.4)],
        mass=[(-6, -54, 20, 18), (-22, -34, 24, 20), (12, -34, 24, 20), (-34, -10, 25, 22), (16, -8, 28, 23), (-34, 18, 22, 16), (6, 14, 26, 14), (34, 10, 18, 17), (-16, 24, 16, 11)],
        limbs=[(46, -36, 0, 3.8, .55), (40, 28, 6, 3.8, .55), (74, -24, -28, 2.4, .5), (82, 16, -28, 2.2, .5), (36, -30, 22, 2.0, .3)], twigs=[(0, .52, -10, -3), (1, .5, 3, -13)],
        roots=[(-15, 1, 3.4), (12, -1, 3.0), (5, 5, 2.8), (-6, 5, 2.8)], gaps=[(7, 4, 7.5, 5, -56), (-22, 19, 8.5, 4.6, 52), (-2, -20, 4, 4, 80)]),
    'maple_red_c': dict(size=(176, 190), c=(0, 92), bole=[(0, 2, 8.4), (-1, 12, 7.6), (-5, 24, 6.0), (-16, 44, 4.6), (-24, 70, 3.4), (-30, 112, 1.4)],
        mass=[(-34, -8, 25, 20), (-48, 10, 20, 15), (-24, 14, 21, 14), (-36, -26, 16, 12), (24, -44, 22, 18), (38, -26, 24, 19), (16, -22, 22, 19), (50, -4, 20, 16), (30, 4, 25, 17), (4, 14, 20, 13), (46, 22, 15, 11)],
        limbs=[(16, 30, -34, 5.4, .75), (44, -48, 10, 2.6, .4), (30, 4, 12, 2.0, .5)], twigs=[(0, .64, 14, -6), (0, .78, -7, -8), (1, .6, -2, -10), (0, .34, 37, -34, 3.2)],
        roots=[(-18, 1, 3.8), (17, 0, 3.8), (-7, 6, 3.0), (8, 5, 2.8)], gaps=[(18, 2, 7.5, 4.6, -62), (-26, 14, 6.5, 4.2, 75), (36, 8, 4.4, 3.4, 20)]),
    # ---- the oak: wide and flat-topped on long level limbs; lopsided, one great arm out left; old and squat, its crown broken open
    'oak_green_a': dict(size=(216, 172), c=(0, 84), wide=1, bole=[(0, 2, 12.0), (-1, 12, 10.6), (1, 24, 10.0), (-6, 40, 7.0), (-12, 60, 4.6), (-8, 86, 2.0)],
        mass=[(-66, 4, 27, 17), (-36, -18, 31, 21), (4, -28, 34, 21), (40, -20, 30, 20), (68, 2, 27, 17), (-14, 2, 30, 17), (28, 4, 29, 16), (-80, 20, 15, 10), (54, 20, 19, 10), (-44, 18, 19, 11)],
        limbs=[(24, -64, 2, 6.4, .35), (26, 62, 0, 6.6, .4), (34, 24, -18, 4.6, .6), (44, -36, -18, 3.4, .5), (20, 50, 18, 3.0, .2)],
        twigs=[(0, .48, -2, -13), (0, .66, -9, 6), (1, .5, 3, -14), (1, .70, 11, 3), (2, .6, -8, -8)], roots=[(-24, 0, 5.4), (23, 0, 5.2), (-13, 7, 4.4), (10, 8, 4.2), (31, -3, 2.8)],
        gaps=[(15, 3, 8, 5, -62), (-29, 9, 10, 5, 40), (50, -2, 4.4, 3.4, -40)], turn=[(62, -6, 16), (74, 8, 8)]),
    'oak_green_b': dict(size=(216, 176), c=(4, 86), wide=1, bole=[(0, 2, 11.4), (2, 14, 9.8), (6, 28, 8.8), (16, 46, 6.2), (22, 68, 4.2), (18, 96, 1.8)],
        mass=[(-58, 10, 27, 17), (-28, -8, 30, 22), (8, -26, 33, 22), (44, -10, 30, 22), (-4, 12, 30, 17), (40, 18, 25, 14), (-78, 22, 17, 11), (64, 8, 16, 13), (24, -40, 18, 12)],
        limbs=[(22, -66, 12, 6.6, .3), (30, -24, -14, 4.6, .6), (44, 48, 0, 4.4, .45), (62, 2, -30, 2.8, .6), (32, 44, 20, 2.8, .25)],
        twigs=[(0, .44, -4, -12), (0, .62, -10, -7), (0, .78, -6, 6), (2, .55, 4, -11)], roots=[(-22, 1, 5.0), (24, 0, 5.4), (8, 8, 4.4), (-12, 6, 4.0)],
        gaps=[(-16, 7, 9.5, 5.4, 64), (38, 12, 9, 4.8, -44), (9, -8, 5, 4, 70)], turn=[(-76, 18, 13), (-58, 4, 9)]),
    'oak_green_c': dict(size=(204, 200), c=(-3, 106), wide=1, bole=[(0, 2, 13.0), (0, 12, 11.6), (-3, 28, 10.4), (-1, 48, 7.8), (6, 72, 5.4), (0, 104, 2.4)],
        mass=[(-8, -46, 26, 18), (-42, -20, 28, 20), (22, -34, 28, 20), (50, -8, 27, 19), (-60, 6, 20, 14), (-10, -10, 32, 21), (26, 6, 29, 16), (64, 14, 15, 11), (-34, 18, 22, 11)],
        limbs=[(28, -52, -10, 6.6, .45), (33, 52, -2, 6.4, .4), (50, 22, -26, 4.2, .55), (42, -18, -30, 4.4, .65), (25, -52, 14, 3.4, .2)],
        twigs=[(0, .52, -2, -14), (0, .7, -10, 2), (1, .5, 6, -14), (1, .66, 4, 8)], roots=[(-26, 1, 5.8), (24, 1, 5.4), (-12, 8, 4.8), (11, 7, 4.6), (-34, -3, 2.8)],
        gaps=[(13, 6, 8, 4.8, -70), (-15, 4, 9, 4.8, 66), (43, 10, 8, 4.4, -38)], turn=[(38, -28, 11), (52, -10, 7), (24, -4, 5)]),
}


STYLE = {}                             # what a kind has of its own: bark, the size of its clumps, what is laid on its bole, its fruit


def broadleaf(kind, seed):
    """a broadleaf from its table. -> dict of its layers (img, wind, wind2, moon, shadow, leaves, foot, touch, ground_foot)"""
    name = '%s_%s' % (kind, 'abc'[seed - 1])
    d = TREES[name]
    st = STYLE.get(kind, {})
    w, h = d['size']
    fx, fy = w // 2, h - (16 if d.get('wide') else 12)
    sd = sum(ord(ch) * (i + 3) for i, ch in enumerate(name)) % 9973
    rng = np.random.default_rng(sd)
    wide = d.get('wide')
    bark = st.get('bark', BARK if wide else BARKG)
    cx, cy = fx + d['c'][0], fy - d['c'][1]
    bole = [(fx + x, fy - max(up, d['bole'][0][2] * .8), r) for (x, up, r) in d['bole']]
    limbs = [limb_from(bole, fy, up, (cx + ex, cy + ey), r, bow) for (up, ex, ey, r, bow) in d['limbs']]
    twigs = [twig_from(limbs[g[0]], *g[1:4], g[4] if len(g) > 4 else 2.2 if wide else st.get('twig', 1.8)) for g in d['twigs']]
    rts = roots(fx, fy, d['bole'][0][2], d['roots'])
    tubes = [bole] + limbs + twigs + rts
    sink = [0] + [1.0] * len(limbs) + [.5] * len(twigs) + [1.2] * len(rts)
    wd = timber(w, h, tubes, bark, sd, sink=sink, cleft=st.get('cleft', 1.0))
    if 'marks' in st:
        st['marks'](wd, bole, limbs, (fx, fy), sd)
    lobes = [(cx + x, cy + y, rx, ry) for (x, y, rx, ry) in d['mass']]
    gaps = [(cx + g[0], cy + g[1]) + tuple(g[2:]) for g in d['gaps']]
    if os.environ.get('GAPS'):                                                      # where the gaps have landed: for typing the table
        print(name, [(round(g[0] - cx), round(g[1] - cy)) for g in gaps], 'limbs', [[(round(p[0] - cx), round(p[1] - cy)) for p in curve(l)[14::5]] for l in limbs], 'bole', [(round(p[0] - cx), round(p[1] - cy)) for p in curve(bole)[20::5]])
    turn = dict(ramp=AUTUMN[kind], at=[(cx + x, cy + y, far) for (x, y, far) in d['turn']], strew=.6) if 'turn' in d and kind in AUTUMN else None
    ramp = RAMP[kind]
    cr = crown(w, h, lobes, ramp, rng, gaps=gaps, turn=turn, seed=sd, **(st.get('crown') or (dict(rad=(13, 10), gap=16.0) if wide else {})))
    fruit = st['fruit'](cr, sd) if 'fruit' in st else None
    out = finish(kind, wd, cr, bark, (fx, fy + (4 if wide else 2)), sd, fruit=fruit, **(st.get('ground') or (dict(open_=.85) if wide else {})))
    return out


def finish(kind, wd, cr, bark, foot, sd, fall=None, n=14, fruit=None, **sh):
    ramp = RAMP[kind]
    W.ring_out(wd)
    shaded(wd, cr, bark, seed=sd)
    bk = behind(cr, seed=sd)

    def put(leaf, sh=None):
        a, on = Cv(wd.w, wd.h), Cv(wd.w, wd.h)
        a.over(bk)
        a.over(wd)
        a.over(outlined(leaf, ramp))
        if fruit is not None:
            on.a = fruit['on'].a if sh is None else carried(fruit['on'].a, sh)
            a.over(on)
        X4.keep_one(a)
        return a.a
    img = put(cr['leaf'])
    wm = wd.m & ~cr['m']
    fall = fall or AUTUMN.get(kind, ramp)
    foot = list(foot)
    out = dict(img=img, wind=put(*swayed(cr, 1)), wind2=put(*swayed(cr, 2)), moon=moonlit(img, cr, wd.m, sd),
               foot=foot, touch=touch(wd.m), shadow=shadow(cr['m'], wd.m, foot, SHSIZE, SHFOOT, sd, **sh), leaves=fallen(fall, SHSIZE, SHFOOT, sd, n=n), ground_foot=list(SHFOOT))
    if fruit is not None:
        g = Cv(*SHSIZE)
        g.a = out['leaves']
        fruit['under'](g, SHFOOT)
    return out


def rngless(P, sd):
    """each clump's own small lag, so the gust's edge through a crown isn't a straight line"""
    return np.sin(P[:, 1] * .13 + sd) + .6 * np.sin(P[:, 1] * .31 + P[:, 0] * .07)


# ================================================================ stumps and felled logs
LOGS = {   # the bole each kind of wood leaves: stump = (half width, roots); log = its line (x, height over the ground, half width), limbs snapped off it
    'maple': dict(bark=BARKG, r=7.6, roots=[(-17, 0, 3.6), (16, -2, 3.2), (-9, 5, 3.0), (6, 6, 2.8)],
                  log=[(14, 10, 8.4), (34, 9, 7.6), (56, 10, 7.2), (78, 8, 6.4), (100, 6.5, 5.4), (114, 8, 4.4)],
                  limbs=[[(82, 11, 3.6), (90, 20, 3.0), (93, 27, 2.6)], [(48, 14, 2.6), (45, 21, 2.0)], [(103, 6, 2.8), (116, 1.5, 2.0)]]),
    'oak': dict(bark=BARK, r=12.0, roots=[(-24, 0, 5.4), (23, 0, 5.2), (-13, 7, 4.4), (10, 8, 4.2), (31, -3, 2.8)],
                log=[(18, 13, 12.2), (40, 12, 11.0), (64, 13.5, 10.4), (90, 11, 9.6), (112, 9, 7.4)],
                limbs=[[(84, 18, 5.2), (94, 29, 4.4), (104, 35, 3.6)], [(56, 21, 3.6), (52, 30, 2.8)], [(104, 9, 5.0), (122, 5, 3.2)]]),
}


def _cap(c, cx, cy, rx, ry, bark, seed, mask=None):
    """a sawn face: the bark's rim, the pale wood lit at its upper left, two rings off their middle, the heart, a check running out from it"""
    rng = np.random.default_rng(seed + 300)
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    th = np.arctan2(ys - cy, xs - cx)
    k = 1 + .05 * np.sin(3 * th + seed) + .03 * np.sin(5 * th)
    d = np.hypot((xs - cx) / rx, (ys - cy) / ry) / k
    c.on(d <= 1, bark[1])
    c.on((d <= 1) & ((ys - cy) / ry + .4 * (xs - cx) / rx < 0), bark[3])
    w_ = d <= (.84 if mask is None else mask)
    c.on(w_, WOOD[3])
    c.on(w_ & ((xs - cx) / rx + (ys - cy) / ry < -.35), WOOD[4])
    hx, hy = cx - rx * .12, cy - ry * .08                                             # the heart, a little off the middle
    e = np.hypot((xs - hx) / rx, (ys - hy) / ry)
    for r in (.56, .30):
        c.on(w_ & (np.abs(e - r) < .5 / min(rx, ry * 1.6)) & (np.sin(th * 2 + r * 20) > -.75), WOOD[2])
    c.on(e < .10, WOOD[1])
    a = rng.uniform(.3, 1.1)
    for t in np.linspace(.1, .82, 14):
        c.px(int(round(hx + np.cos(a) * rx * t * .9)), int(round(hy + np.sin(a) * ry * t * .9)), WOOD[1])


def stump(wood):
    """what is left when the tree is felled: the foot of its own bole with the same roots, the sawn top pale with rings. -> dict(img, moon,
    foot, touch, shadow, shadow_foot)"""
    d = LOGS[wood]
    r = d['r']
    slim = r < 9
    w, h = (76, 46) if slim else (100, 58)
    fx, fy = w // 2, h - (13 if slim else 17)
    up = 12 if slim else 14
    c = timber(w, h, [[(fx, fy - 1, r), (fx, fy - up * .5, r * .97), (fx + .5, fy - up - 8, r * .9)]] + roots(fx, fy, r, d['roots']), d['bark'], 7, sink=[0] + [1.2] * 5)
    top = fy - up
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    ry = max(3.2, r * .42)
    c.a[(ys < top) & (((xs - fx) / (r * .95)) ** 2 + ((ys - top) / ry) ** 2 > 1)] = 0
    if 'marks' in d:
        d['marks'](c, [(fx, fy, r), (fx, fy - up, r)], [], (fx, fy), 5)
    _cap(c, fx, top, r * .96, ry, d.get('rim', d['bark']), 3)
    W.ring_out(c)
    fy += 2 if slim else 4
    sh, sf = under_wood(c.m, (fx, fy))
    return dict(img=c.a, moon=moonlit(c.a, None, c.m), foot=[fx, fy], touch=touch(c.m), shadow=sh, shadow_foot=sf)


def felled(wood):
    """the tree on its side: its bole lying along the ground with a bend in it, the sawn end toward us at its left, its limbs snapped short with
    pale splinters, lit along the top. -> the same layers"""
    d = LOGS[wood]
    w, h = (132, 46) if d['r'] < 9 else (140, 62)
    gy = h - 9
    T = lambda pts: [(x, gy - up, r) for (x, up, r) in pts]
    c = timber(w, h, [T(d['log'])] + [T(q) for q in d['limbs']], d['bark'], 11, sink=[0] + [.6] * 3, sun=(.38, .92), cleft=1.3)
    if 'marks' in d:                                                                # a birch lying down: its dashes stand up across it
        ys, xs = np.mgrid[0:h, 0:w].astype(float)
        rng = np.random.default_rng(8)
        m0, x, c0 = c.m.copy(), 24.0, curve(T(d['log']))
        while x < d['log'][-1][0] - 4:
            i = int(np.argmin(np.abs(c0[:, 0] - x)))
            a, ln = c0[i, 1] + rng.uniform(-1, .5) * c0[i, 2], int(rng.integers(3, 8))
            for q in range(ln):
                if m0[int(min(h - 1, a + q)), int(x)]:
                    c.px(int(x), int(a + q), '#2f2a33')
            x += rng.uniform(4, 10)
    for q in d['limbs'] + [d['log'][-2:]]:                                          # each break: splinters of pale wood, ragged
        (ax, ay, _), (bx, by, br) = T(q)[-2:]
        L = np.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / L, (by - ay) / L
        for i, s in enumerate(np.arange(-br, br + .6, 1.0)):
            ln = (1, 0, 1, 2, 1, 0, 2, 1, 2, 0, 1, 1)[(i * 5 + int(bx)) % 12] - (abs(s) > br * .75)
            for t in range(-2, 4):
                X, Y_ = int(round(bx + ux * (t + br * .35) - uy * s)), int(round(by + uy * (t + br * .35) + ux * s))
                if 0 <= X < w and 0 <= Y_ < h:
                    if t < 0 or t <= ln and abs(s) > br * .8:
                        continue
                    if t <= ln:
                        c.px(X, Y_, WOOD[1 if s > br * .45 else 2 if s > -br * .2 or t == ln else 3])
                    else:
                        c.a[Y_, X] = 0
    x, up, r = d['log'][0]
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    c.a[(xs < x) & (((xs - x) / (r * .52)) ** 2 + ((ys - gy + up) / r) ** 2 > 1)] = 0          # the sawn face is the log's end: no bark beyond it
    _cap(c, x, gy - up, r * .52, r, d.get('rim', d['bark']), 5, mask=.90)
    lab, n = ndi.label(c.m, np.ones((3, 3)))
    if n > 1:
        c.a[lab != 1 + int(np.argmax(ndi.sum(c.m, lab, range(1, n + 1))))] = 0
    W.ring_out(c)
    foot = (w // 2, gy)
    sh, sf = under_wood(c.m, foot, lying=True)
    return dict(img=c.a, moon=moonlit(c.a, None, c.m), foot=list(foot), touch=touch(c.m), shadow=sh, shadow_foot=sf)


def under_wood(m, foot, lying=False):
    """the shade of a stump or a log: close and dark along what touches the ground, then a hand's breadth out to the right and down, soft at its
    end. -> RGBA, its foot"""
    h, w = m.shape
    a = np.zeros((h + 14, w + 24), np.uint8)
    H = np.where(m.any(0), h - np.argmax(m, 0), 0)
    for x in range(w):
        col = np.nonzero(m[:, x])[0]
        if not len(col) or col.max() < foot[1] - (12 if lying else 9):
            continue
        y = int(col.max())
        tall = min(14, y - col.min())
        for q in range(-1, tall // 2 + 3):                                           # out to the right and down, by its own height
            X, Y_ = x + 6 + q, y + 1 + int(q * .34)
            v = SH_A if q < tall // 2 - 1 else SH_SOFT
            for j in range(-4, 2):
                a[Y_ + j, X] = max(a[Y_ + j, X], v)
        for q in (-1, 0, 1):
            a[y + 1, x + 6 + q] = SH_CORE
        a[y + 2, x + 7] = max(a[y + 2, x + 7], SH_A)
    s = np.zeros(a.shape + (4,), np.uint8)
    s[..., :3] = SHADE
    s[..., 3] = a
    return s, [foot[0] + 6, foot[1]]


KINDS = {'maple_gold': broadleaf, 'maple_green': broadleaf, 'maple_red': broadleaf, 'oak_green': broadleaf}


# ================================================================ the conifers
RAMP['spruce'] = ['#1a2027', '#21302f', '#2b3f38', '#385040', '#4a6448', '#61794f', '#7f925d']      # a spruce's: dark, blue in its shade
RAMP['pine'] = ['#1d242a', '#273833', '#344b39', '#46603d', '#5e7746', '#79904f', '#9aa862']        # a pine's: a little warmer, its tops yellowish
BARKS = ['#2a2027', '#43333a', '#614b49', '#816459', '#a48875']                                    # a spruce's bark: red-grey scales
BARKR = [BARK[0], '#542f2b', '#7f4a35', '#a86c45', '#cf9763']                                      # a pine's upper bole: rust, where the old bark has scaled off
NEEDLES = ['#4a3728', '#5a4430', '#6c523a', '#7f6344', '#93754f', '#a5875c', '#b69a6c']            # what lies under a conifer: brown needles
# a spruce's table: its whorls from the top down, (height, how far its boughs reach left, right); bend = its top bent over, px
SPRUCES = {
    'a': dict(size=(136, 234), r=5.4, roots=[(-13, 0, 3.0), (12, 0, 3.0), (3, 5, 2.6), (-6, 4, 2.4)], bend=0,
              whorls=[(197, 4, 4), (188, 8, 7), (177, 12, 11), (165, 17, 13), (152, 19, 20), (139, 25, 21), (125, 26, 29), (110, 34, 27), (95, 34, 37), (79, 42, 35), (63, 42, 45), (46, 50, 42), (29, 46, 51)]),
    'b': dict(size=(146, 204), r=6.0, roots=[(-14, 1, 3.4), (15, -1, 3.2), (6, 6, 2.8), (-5, 5, 2.6)], bend=7,
              whorls=[(167, 4, 3), (158, 9, 6), (147, 15, 11), (134, 18, 19), (120, 28, 20), (104, 30, 33), (87, 41, 33), (69, 42, 47), (50, 54, 43), (30, 50, 55)]),
    'c': dict(size=(116, 178), r=4.4, roots=[(-10, 0, 2.6), (11, 1, 2.6), (2, 5, 2.2)], bend=-2,
              whorls=[(143, 4, 4), (134, 8, 8), (123, 14, 11), (110, 19, 17), (96, 25, 12), (81, 25, 27), (64, 35, 24), (46, 33, 38), (28, 40, 33)]),
}


def bough(ys, xs, x0, y0, reach, drop, wd, rng, front=False):
    """one bough: from the stem out and down, its tip curling up a little, needled twigs hanging off it like a fringe; front: one that comes
    toward us, a hanging fan. -> (where it is, how far out 0-1, how far down 0-1)"""
    p, ph = rng.uniform(4.2, 6.2), rng.uniform(0, 9)
    n = np.floor((xs + ph) / p)
    tooth = (1 - np.abs(((xs + ph) / p - n) * 2 - 1)) ** .8 * (.55 + .45 * np.sin(n * 2.4 + ph) ** 2)
    if front:
        u = (xs - x0) / reach
        k = np.clip(1 - u * u, 0, 1)
        top, bot = y0 - 2.5 + 5 * u * u, y0 + drop * k ** .55 + tooth * wd * .9 * (k > 0)
        return (np.abs(u) <= 1) & (ys >= top) & (ys <= bot), np.abs(u), np.clip((ys - top) / np.maximum(bot - top, 1), 0, 1)
    t = (xs - x0) / reach
    on = (t >= -.06) & (t <= 1)
    t = np.clip(t, 0, 1)
    yc = y0 + drop * t ** .8 - drop * .38 * t ** 4
    top = yc - 1.2 - wd * .30 * np.sin(np.pi * np.clip(t * .9 + .08, 0, 1)) - .8 * np.sin(xs * .9 + ph) ** 2
    bot = yc + .6 + wd * (.42 + .8 * tooth) * (1 - t ** 3.0) ** .8
    return on & (ys >= top) & (ys <= bot), t, np.clip((ys - top) / np.maximum(bot - top, 1), 0, 1)


def spruce(kind, seed):
    """a spruce from its table: every whorl its own boughs, two behind, one to each side, three toward us, the ones above hanging over the
    ones below; dark by the stem and under each fringe, lit along each bough's back, most of all on the left. -> dict of its layers"""
    d = SPRUCES['abc'[seed - 1]]
    w, h = d['size']
    fx, fy = w // 2, h - 12
    sd = 40 + seed * 7
    rng = np.random.default_rng(sd)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    tall = d['whorls'][0][0] + 9
    ax = lambda up: fx + d['bend'] * (np.clip(up / tall, 0, 1) ** 5) + 1.2 * np.sin(up * .03 + seed)
    stem = [(ax(0), fy - 4, d['r'])] + [(ax(u), fy - u, max(.8, d['r'] * (1 - u / tall) ** .8)) for u in (14, 40, 80, 120, tall - 22, tall - 2)]
    wd = timber(w, h, [stem] + roots(fx, fy, d['r'], d['roots']), BARKS, sd, sink=[0] + [1.0] * 5)
    own, U, V, l = np.full((h, w), -1), np.zeros((h, w)), np.zeros((h, w)), np.zeros((h, w))
    wx, wy = np.zeros((h, w)), np.ones((h, w))
    P = []
    base = max(max(q[1], q[2]) for q in d['whorls'])

    def lay(got, light, dx, dy, mid):
        k, t, v = got
        k &= ys < fy - 3
        own[k], U[k], V[k], l[k], wx[k], wy[k] = len(P), t[k], v[k], light(t, v)[k], dx, dy
        P.append(mid)
    # the leader: a bare tip with a few short needles
    for up, L, R in reversed(d['whorls']):
        x0, y0 = ax(up), fy - up
        g = .16 * (up / tall - .4)
        w0 = 3.5 + 5.2 * (max(L, R) / base) ** .8
        for s, r in ((-1, L * .72), (1, R * .72)):                                   # two behind, higher and in the dark
            lay(bough(ys, xs, x0, y0 - 2.5, s * r, r * .16 + 1, w0 * .8, rng), lambda t, v: -.45 - .3 * v + g, s, .4, (x0 + s * r * .6, y0))
        sway = 4.5 * min(1, max(L, R) / 30)                                          # no whorl level: each bough leaves the stem at its own height
        off = [rng.uniform(-1, 1) * sway for _ in range(5)]
        for s, r, o in ((-1, L, off[0]), (1, R, off[1])):
            r *= rng.uniform(.93, 1.05)
            lay(bough(ys, xs, x0, y0 + o, s * r, r * rng.uniform(.18, .44) + 2, w0 * rng.uniform(.85, 1.15), rng),
                lambda t, v: .52 - 1.0 * v - .62 * (1 - t) ** 2.0 - s * .34 + .16 * t + g, s, .55, (x0 + s * r * .6, y0 + r * .2))
        for s, r, o in ((1, R * rng.uniform(.42, .66), off[2]), (-1, L * rng.uniform(.46, .70), off[3])):
            lay(bough(ys, xs, x0 + s * 1.5, y0 + 1.5 + o, s * r, r * rng.uniform(.5, .8) + 2, w0 * .95, rng),
                lambda t, v: .56 - 1.0 * v - .34 * (1 - t) ** 2 - s * .28 + g, s, .9, (x0 + s * r * .6, y0 + r * .4))
        if L > 9:
            lay(bough(ys, xs, x0 + rng.uniform(-.16, .12) * (L + R), y0 + 1 + off[4], (L + R) * rng.uniform(.11, .19) + 2, (L + R) * rng.uniform(.13, .20) + 2, w0 * .8, rng, True),
                lambda t, v: .52 - .95 * v - .15 * t + g, 0, 1.0, (x0, y0 + 4))
    lead = (np.abs(xs - ax(tall)) < 1.2 + .8 * np.sin(ys * 1.3) ** 2) & (ys >= fy - tall - 2) & (ys < fy - tall + 14)
    lay((lead, np.zeros((h, w)), np.zeros((h, w))), lambda t, v: np.full((h, w), .25), 0, -1, (ax(tall), fy - tall))
    m = own >= 0
    l = np.where(m, l + .10 * ndi.gaussian_filter(rng.standard_normal((h, w)), 2.5) * 4, 0)
    cr = leafing(w, h, m, own, l, U * np.sign(xs - fx), V, np.array(P), RAMP[kind], rng, gain=3.0, mid=2.95, step=3.1, near=1.1, inner=.02,
                 size=('dash', 'mid'), tip=(-.8, .8), droop=.3, way=(wx, wy), least=12)
    cr['lb'] = np.where(m, .3, 0)
    return finish(kind, wd, cr, BARKS, (fx, fy + 2), sd, fall=NEEDLES, n=11, flat=.19, over=(12, 3), open_=.75)


KINDS['spruce'] = spruce


# ================================================================ the pine
# a pine's table: a broadleaf's, but its masses are pads: (x, y, half width, half height), each held by its own limb
PINES = {
    'a': dict(size=(164, 236), c=(4, 178), bole=[(0, 0, 6.4), (1, 24, 5.4), (-2, 60, 5.0), (3, 100, 4.6), (6, 140, 4.0), (1, 172, 3.0), (6, 200, 1.6)],
              mass=[(2, -28, 27, 10), (18, -22, 16, 8), (-34, -6, 24, 9), (-20, -10, 17, 8), (36, 4, 27, 10), (22, 0, 16, 8), (-28, 24, 22, 9), (-42, 27, 13, 7), (22, 36, 19, 8)],
              limbs=[(150, -34, -4, 2.8, .4), (144, 38, 6, 3.0, .45), (126, -32, 26, 2.8, .4), (116, 24, 38, 2.4, .4), (176, 14, -24, 1.8, .5)], stubs=[(84, 13, -2), (98, -10, -3)],
              roots=[(-15, 0, 3.4), (14, 0, 3.4), (4, 6, 3.0), (-7, 5, 2.6)]),
    'b': dict(size=(212, 214), c=(24, 158), bole=[(0, 0, 6.8), (-3, 20, 5.8), (-4, 50, 5.2), (4, 84, 4.8), (18, 116, 4.0), (28, 144, 3.0), (40, 172, 1.6)],
              mass=[(14, -27, 24, 10), (34, -19, 18, 8), (-14, -11, 17, 8), (-4, -6, 14, 7), (38, 1, 23, 9), (55, 8, 14, 7), (-26, 18, 19, 9), (-12, 23, 12, 6), (22, 27, 22, 8), (42, 32, 12, 6)],
              limbs=[(120, -20, 18, 3.0, .35), (128, 44, 4, 2.8, .4), (104, 30, 28, 2.8, .3), (142, -10, -8, 2.2, .4), (134, 6, 9, 1.8, .4)], stubs=[(66, -13, 2), (76, 11, -5)],
              roots=[(-18, 1, 3.8), (12, 0, 3.0), (-6, 6, 3.0), (5, 5, 2.8)]),
    'c': dict(size=(140, 198), c=(-2, 134), bole=[(0, 0, 5.2), (0, 22, 4.4), (2, 54, 4.2), (-2, 88, 3.6), (-1, 124, 2.8), (-3, 164, 1.4)],
              mass=[(-2, -34, 14, 10), (-15, -17, 17, 8), (12, -10, 18, 9), (-26, 5, 18, 8), (-10, 10, 14, 7), (24, 16, 22, 9), (38, 21, 11, 6), (-24, 32, 20, 8), (10, 40, 18, 7)],
              limbs=[(110, -24, 10, 2.4, .4), (104, 26, 16, 2.4, .4), (86, -28, 33, 2.4, .35), (82, 20, 38, 2.4, .35), (126, 14, -6, 1.8, .4)], stubs=[(62, 11, -2), (50, -9, 0)],
              roots=[(-12, 0, 2.8), (13, 1, 2.8), (2, 5, 2.4)]),
}


def pine(kind, seed):
    """a pine from its table: a long bare bole, grey-brown at its foot and rust where the old bark has scaled off, two dead stubs on it, its
    limbs holding flat pads of needles with sky between them, each pad lit along its top. -> dict of its layers"""
    d = PINES['abc'[seed - 1]]
    w, h = d['size']
    fx, fy = w // 2, h - 12
    sd = 170 + seed * 11
    rng = np.random.default_rng(sd)
    cx, cy = fx + d['c'][0], fy - d['c'][1]
    bl = [(fx + x, fy - max(up, 5), r) for (x, up, r) in d['bole']]
    limbs = [limb_from(bl, fy, up, (cx + x, cy + y), r, bow) for (up, x, y, r, bow) in d['limbs']]
    twigs = [twig_from(q, t, dx, dy, 1.4) for q in limbs for (t, dx, dy) in ((.62, 7 * np.sign(q[-1][0] - q[0][0]), -8), (.8, -5 * np.sign(q[-1][0] - q[0][0]), -8))]
    for (up, dx, dy) in d['stubs']:
        x, y, r = at_height(bl, up, fy)
        twigs.append([(x, y, 1.8), (x + dx * .6, y + dy * .6, 1.4), (x + dx, y + dy, .8)])
    rts = roots(fx, fy, d['bole'][0][2], d['roots'])
    wd = timber(w, h, [bl] + limbs + twigs + rts, BARK, sd, sink=[0] + [.8] * (len(limbs) + len(twigs)) + [1.2] * len(rts))
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    line = fy - d['bole'][2][1] * .9 + 7 * np.sin(xs * .9 + seed) + 5 * np.sin(xs * 2.3)     # the old bark ends in tongues, a few plates left above
    plates = ndi.gaussian_filter(rng.standard_normal((h, w)), (3.2, 1.1)) * 6
    up_ = (ys < line) & (plates < .55 + np.clip((line - ys) / 26, 0, 3))
    _recolour(wd, up_, BARK, BARKR)
    cr = crown(w, h, [(cx + x, cy + y, rx, ry) for (x, y, rx, ry) in d['mass']], RAMP[kind], rng, rad=(8.5, 5.6), gap=8.5, mix=(.55, .60), seed=sd, under=6.0, wob=.16, gain=3.0,
               mid=2.7, step=3.1, near=1.2, size=('dash', 'mid'), tip=(-.6, 1.6), one=False, fill=False, droop=-.45, sag=.55)
    shaded(wd, cr, BARKR, reach=9, seed=sd + 1)
    return finish(kind, wd, cr, BARK, (fx, fy + 2), sd, fall=NEEDLES, n=12, flat=.26, over=(16, 4), open_=.45)


KINDS['pine'] = pine


# ================================================================ the birch
RAMP['birch_gold'] = ['#45302f', '#6b4a30', '#946b33', '#b98f3c', '#d3ae4c', '#e3c969', '#efe09d']
RAMP['birch_green'] = ['#2b3338', '#3b5040', '#536b42', '#6f8747', '#90a152', '#b1b963', '#d0d088']
BARKW = ['#48434e', '#8b8892', '#bcb8b8', '#dad5cc', '#ebe7db']                                    # a birch's: white, violet-grey in its shade
AUTUMN['birch_green'] = RAMP['birch_gold']


def birch_marks(wd, bole, limbs, foot, sd):
    """what makes a birch: black dashes across its bole, never level with each other, a dark chevron over each limb, the rough black bark
    split up from its foot, and everything thinner than a thumb red-brown, not white"""
    rng = np.random.default_rng(sd + 3)
    h, w = wd.m.shape
    m0 = wd.m.copy()
    ink, soft = '#2f2a33', '#6d6873'
    c = curve(bole)
    top = c[:, 1].min()
    y, side = foot[1] - 10.0, 1
    while y > top + 6:
        i = int(np.argmin(np.abs(c[:, 1] - y)))
        x, r = c[i, 0], c[i, 2]
        if r > 1.3:
            ln = max(2, int(r * rng.uniform(.7, 1.5)))
            a = int(round(x + (rng.uniform(-r, r - ln * .6) if rng.random() < .5 else (r - ln + .5) if side > 0 else -r - .4)))
            for q in range(ln):
                yy = int(round(y + .18 * abs(q - ln / 2)))
                if m0[yy, min(w - 1, a + q)]:
                    wd.px(a + q, yy, ink)
                    if rng.random() < .28:
                        wd.px(a + q, yy + 1, soft)
            side = -side
        y -= rng.uniform(3.2, 8.5)
    for l in limbs:                                                                # the chevron where a limb leaves
        x, yy, r = l[1]
        for q in range(-3, 4):
            for t in range(2 - (abs(q) > 1)):
                X, Y_ = int(round(x + q)), int(round(yy + 1 + abs(q) * .8 + t))
                if 0 <= Y_ < h and m0[Y_, X]:
                    wd.px(X, Y_, ink)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    foot_ = m0 & (foot[1] - ys < 9 + 7 * np.sin(xs * 1.4 + sd) + 4 * np.sin(xs * 3.1))
    _recolour(wd, foot_, BARKW, ['#2a2530', '#3d3742', '#5b535c', '#7f757a', '#a0969a'])
    thin = np.zeros((h, w), bool)
    for l in limbs:
        for (x, yy, r) in curve(l)[14:]:
            if r < 1.9:
                thin |= (xs - x) ** 2 + (ys - yy) ** 2 <= (r + 1.2) ** 2
    _recolour(wd, thin & m0, BARKW, ['#2f2529', '#4d3737', '#6d4f49', '#8c6b5f', '#a88a7a'])


STYLE['birch_gold'] = STYLE['birch_green'] = dict(
    bark=BARKW, cleft=0.0, twig=1.2, marks=birch_marks, ground=dict(flat=.24, open_=.22, n=18),
    crown=dict(rad=(8.0, 7.2), gap=9.5, mix=(.60, .55), under=9.0, wob=.16, step=3.1, near=1.2, size=('dash', 'mid'), tip=(-.8, 1.8), droop=.65, one=False, fill=False, sag=.30, mid=3.0))
_BI = {   # its masses hang: narrow and longer than wide, sky between them
    'a': dict(size=(136, 220), c=(1, 134), bole=[(0, 0, 5.0), (1, 24, 4.4), (-2, 60, 4.0), (1, 96, 3.3), (3, 132, 2.4), (-1, 184, 1.0)],
              mass=[(-1, -46, 13, 15), (-13, -30, 15, 14), (13, -28, 15, 15), (-25, -8, 15, 17), (4, -10, 17, 15), (28, -6, 14, 17), (-33, 16, 11, 15), (-12, 14, 14, 13), (18, 16, 15, 14), (36, 20, 10, 14), (-22, 34, 9, 11), (28, 38, 9, 11), (-35, 32, 7, 10), (6, 28, 9, 9)],
              limbs=[(88, -30, 8, 2.2, .75), (96, 31, 10, 2.2, .75), (112, -22, -12, 1.8, .75), (120, 22, -10, 1.8, .75), (76, 26, 32, 1.6, .7), (140, -10, -32, 1.4, .7)], twigs=[(0, .6, -8, 4), (1, .6, 8, 5), (2, .6, -6, -6)],
              roots=[(-11, 0, 2.6), (11, 1, 2.8), (2, 5, 2.2)], gaps=[(9, 2, 7, 4.0, 70), (-21, 24, 4, 3.0, -60), (-9, -20, 3.6, 2.8, 30), (24, 12, 3.4, 3.0, 80)]),
    'b': dict(size=(150, 206), c=(4, 122), bole=[(0, 0, 5.4), (-2, 18, 4.4), (-8, 48, 3.8), (-12, 86, 3.0), (-9, 122, 2.0), (-14, 160, 1.0)],
              mass=[(-19, -34, 14, 13), (-32, -16, 14, 15), (-8, -16, 14, 14), (-40, 6, 13, 15), (-18, 6, 14, 13), (20, -40, 13, 14), (32, -22, 15, 15), (12, -20, 12, 13), (42, 2, 13, 16), (18, 2, 14, 14), (46, 24, 9, 12), (28, 24, 12, 11), (-36, 28, 9, 11), (2, 22, 11, 9)],
              limbs=[(14, 24, -34, 4.0, .85), (74, -36, 6, 2.0, .7), (92, -4, -10, 1.8, .7), (104, -28, -14, 1.6, .7)], twigs=[(0, .70, 14, -10), (1, .6, -6, 6)],
              roots=[(-14, 1, 2.8), (14, 0, 3.0), (3, 6, 2.6), (-5, 5, 2.2)], gaps=[(4, -6, 9, 4.4, 84), (-26, 14, 5, 3.0, -55)]),
    'c': dict(size=(124, 186), c=(5, 112), bole=[(0, 0, 4.4), (2, 20, 3.8), (7, 50, 3.4), (8, 84, 2.8), (3, 116, 1.8), (6, 152, 1.0)],
              mass=[(3, -38, 12, 13), (-9, -24, 14, 13), (14, -20, 13, 14), (-22, -4, 14, 14), (2, -4, 14, 13), (25, 0, 13, 15), (-28, 16, 10, 13), (-8, 16, 13, 12), (14, 20, 13, 13), (31, 24, 9, 12), (-18, 32, 9, 9), (-17, 24, 11, 10)],
              limbs=[(70, -24, 8, 2.0, .75), (78, 26, 10, 2.0, .75), (92, -16, -12, 1.6, .75), (98, 16, -12, 1.6, .75)], twigs=[(0, .6, -7, 5), (1, .62, 7, 5)],
              roots=[(-10, 1, 2.4), (10, 0, 2.4), (3, 5, 2.0)], gaps=[(-15, 6, 7, 3.8, -65), (15, -12, 3.6, 2.8, 60), (6, 22, 4.4, 2.8, 20)]),
}


def turned_over(d, seed, sx=-1.0, sy=1.0, j=4.0):
    """another tree of the same habit: the table turned left for right, stretched, every mass moved and resized a little, so that its outline is
    its own"""
    rng = np.random.default_rng(seed)
    J = lambda a: rng.uniform(-a, a)
    q = dict(d)
    q['c'] = (d['c'][0] * sx, d['c'][1] * sy)
    q['bole'] = [(x * sx + (J(2) if up > 20 else 0), up * sy, r) for (x, up, r) in d['bole']]
    q['mass'] = [(x * sx + J(j), y * sy + J(j), rx * rng.uniform(.86, 1.14), ry * rng.uniform(.88, 1.12)) for (x, y, rx, ry) in d['mass']]
    q['limbs'] = [(up * sy, x * sx, y * sy, r, bow) for (up, x, y, r, bow) in d['limbs']]
    q['twigs'] = [(i, t, dx * sx, dy) for (i, t, dx, dy) in d['twigs']]
    q['roots'] = [(x * sx, y, r) for (x, y, r) in d['roots']]
    q['gaps'] = [(x * sx, y * sy, rx, ry, -rot) for (x, y, rx, ry, rot) in d['gaps']]
    if 'turn' in d:
        q['turn'] = [(x * sx, y * sy, far) for (x, y, far) in d['turn']]
    q['size'] = (d['size'][0] + 8, int(d['size'][1] * max(1, sy)) + 12)
    return q


for _v in 'abc':
    TREES['birch_gold_' + _v] = _BI[_v]
for _v, _f, _s, _y in (('a', 'b', 21, 1.08), ('b', 'c', 22, 1.12), ('c', 'a', 23, .90)):
    TREES['birch_green_' + _v] = turned_over(_BI[_f], _s, sy=_y)
TREES['birch_green_a']['turn'], TREES['birch_green_b']['turn'], TREES['birch_green_c']['turn'] = [(-30, -26, 11)], [(20, 22, 9)], [(-26, 0, 12), (-34, 14, 6)]
KINDS['birch_gold'] = KINDS['birch_green'] = broadleaf


# ================================================================ the apple
RAMP['apple_green'] = ['#2a2f34', '#3b4a3b', '#51653e', '#6c8145', '#8a9a4e', '#a9b25f', '#c9ca80']
RAMP['apple_gold'] = ['#3d2c2f', '#624432', '#8a6234', '#ae843d', '#c8a14d', '#d9ba67', '#e7d294']
AUTUMN['apple_green'] = RAMP['apple_gold']
RAMP_APPLE = {'k': '#33232a', 'd': '#5f1f29', 'r': '#9c2f2e', 'l': '#cf5a43', 'h': '#eba07a'}
APPLES = ['.k..\nhlr.\nlrrd\n.rd.', '..k.\n.lr.\nhlrd\nlrrd\n.dd.', '.k.\nhlr\nlrd\n.d.']      # typed: three apples, lit at their upper left


def apples(cr, sd):
    """apples among the leaves, one here, two there, more of them low and toward the light; a few in the grass, one of them bitten brown"""
    rng = np.random.default_rng(sd + 71)
    m = ndi.binary_erosion(cr['m'], iterations=5) & ~ndi.binary_dilation(cr['hole'], iterations=3)
    h, w = m.shape
    ys, xs = np.nonzero(m)
    y0, y1 = ys.min(), ys.max()
    on, got = Cv(w, h), []
    want = int(rng.integers(11, 15))
    for i in rng.permutation(len(ys)):
        x, y = int(xs[i]), int(ys[i])
        k = (y - y0) / (y1 - y0)
        near = [np.hypot(x - p, y - q) for p, q in got]
        if rng.random() > .25 + .75 * k or near and (min(near) < 5.5 or 9 < min(near) < 15 or sum(n < 14 for n in near) > 1):
            continue
        got.append((x, y))
        on.px(x + 1, y - 1, RAMP_APPLE['k'])
        g = APPLES[int(rng.integers(0, 3))]
        for (dy, dx) in ((3, 1), (3, 2), (2, 3), (4, 1), (4, 2)):                   # its shade on the leaves under it
            if cr['tone'][min(h - 1, y + dy), min(w - 1, x + dx)] >= 0:
                on.px(x + dx, y + dy, cr['ramp'][max(0, cr['tone'][y + dy, x + dx] - 2)])
        on.grid(x, y, g, RAMP_APPLE)
        if len(got) >= want:
            break

    def under(c, foot):
        for q, (dx, dy) in enumerate(((-22, 4), (19, 9), (34, 2), (-33, 10), (27, 13))[:int(3 + sd % 3)]):
            x, y = foot[0] + dx + int(rng.integers(-4, 5)), foot[1] + dy
            c.grid(x, y, APPLES[2] if q % 2 else APPLES[0], dict(RAMP_APPLE, r='#7a4a33', l='#a06a45', h='#c08d5e') if q == 2 else RAMP_APPLE)
    return dict(on=on, under=under)


STYLE['apple_green'] = STYLE['apple_gold'] = dict(bark=['#2c2226', '#47383a', '#69534c', '#8b7060', '#ab9078'], fruit=apples, twig=1.6, ground=dict(n=10, flat=.27),
                                                  crown=dict(rad=(10, 8), gap=12.0, step=3.4, size=('mid', 'big'), under=10.0, droop=.35))
_AP = {   # low, wide and crooked, pruned open once and let go since
    'a': dict(size=(152, 140), c=(-2, 78), bole=[(0, 0, 6.8), (2, 12, 5.8), (-2, 26, 5.6), (-10, 40, 4.0), (-18, 58, 2.6), (-20, 80, 1.4)],
              mass=[(-4, -28, 24, 16), (-28, -14, 20, 17), (22, -18, 21, 17), (-40, 6, 17, 14), (2, -2, 26, 18), (38, 2, 18, 16), (-22, 18, 19, 11), (22, 18, 20, 11), (48, 16, 10, 8)],
              limbs=[(26, 30, 0, 4.0, .4), (34, -38, 6, 2.6, .35), (42, 6, -20, 2.4, .7), (24, 24, 20, 2.2, .15)], twigs=[(0, .55, 2, -12), (0, .75, 9, -3), (1, .6, -4, -9)],
              roots=[(-16, 0, 3.4), (14, 1, 3.4), (-4, 6, 2.8), (7, 5, 2.6)], gaps=[(15, 11, 10, 4.6, -28), (-26, -6, 4.0, 3.2, 40)]),
    'b': dict(size=(160, 132), c=(8, 72), bole=[(0, 0, 7.2), (-4, 10, 6.4), (-3, 22, 5.8), (6, 36, 4.4), (16, 52, 3.0), (20, 72, 1.4)],
              mass=[(8, -26, 22, 15), (30, -14, 20, 16), (-16, -16, 22, 16), (-38, -4, 18, 14), (44, 4, 16, 14), (6, 0, 24, 16), (-28, 14, 18, 10), (30, 16, 18, 11), (-52, 10, 11, 9)],
              limbs=[(20, -42, 2, 4.4, .3), (34, 38, 6, 2.8, .4), (30, -12, -14, 3.0, .7), (40, 10, -22, 2.0, .6)], twigs=[(0, .5, -2, -12), (0, .7, -9, -5), (1, .6, 5, -9)],
              roots=[(-17, 1, 3.6), (16, 0, 3.4), (3, 6, 3.0), (-7, 5, 2.6)], gaps=[(-24, 4, 11, 4.8, 22), (17, -21, 4.2, 2.8, 50)]),
    'c': dict(size=(136, 158), c=(0, 88), bole=[(0, 0, 6.0), (1, 14, 5.2), (5, 30, 4.8), (2, 48, 3.8), (-4, 68, 2.6), (0, 98, 1.2)],
              mass=[(0, -32, 19, 15), (-18, -18, 20, 16), (19, -14, 19, 17), (-28, 4, 18, 15), (4, 2, 22, 17), (31, 6, 16, 15), (-14, 20, 18, 11), (18, 20, 18, 11), (-36, 18, 10, 8)],
              limbs=[(34, -26, 4, 3.0, .5), (38, 28, 4, 3.2, .5), (54, 14, -18, 2.0, .6), (30, -14, 20, 2.0, .3)], twigs=[(0, .55, 3, -11), (1, .55, -3, -12)],
              roots=[(-13, 0, 3.0), (15, 1, 3.2), (2, 5, 2.6)], gaps=[(-14, 12, 9, 4.4, 48), (12, -10, 5, 3.6, -60), (24, 14, 3.6, 2.8, -20)]),
}
for _v in 'abc':
    TREES['apple_green_' + _v] = _AP[_v]
for _v, _f, _s, _y in (('a', 'c', 31, 1.04), ('b', 'a', 32, .94), ('c', 'b', 33, 1.10)):
    TREES['apple_gold_' + _v] = turned_over(_AP[_f], _s, sy=_y)
TREES['apple_green_a'] = dict(_AP['a'], turn=[(40, 2, 10)])
TREES['apple_green_c'] = dict(_AP['c'], turn=[(-22, -22, 9)])
KINDS['apple_green'] = KINDS['apple_gold'] = broadleaf


# ================================================================ the dead oak
DEAD = ['#2a2730', '#444049', '#635e65', '#85808a', '#aba6a9']                                    # dead wood: grey, going silver where the bark is off
RAMP['deadoak'] = RAMP['deadtree'] = ['#2f2a31', '#453c3f', '#5d5250', '#776a63', '#92857b', '#a99c90', '#c0b4a7']    # the scraps of bark under it
# its table: bole; limbs = lines of (x from the foot, height, half width), typed with their crooks; snap = which of them end broken; hollow and scar
# = (x, height) on the bole; fork = how thickly its limbs branch
DEADS = {
    'a': dict(size=(212, 206), bole=[(0, 8, 12.0), (1, 22, 10.2), (-1, 42, 9.4), (1, 60, 8.6), (3, 72, 6.0)],
              limbs=[[(-2, 52, 7.0), (-14, 74, 6.2), (-32, 88, 5.2), (-38, 108, 4.2), (-56, 124, 3.0), (-60, 146, 1.6)], [(4, 56, 6.8), (18, 76, 6.0), (24, 98, 5.0), (44, 112, 4.0), (50, 136, 2.8), (66, 152, 1.4)],
                     [(2, 66, 5.0), (4, 88, 4.4), (-4, 104, 3.8), (-2, 116, 3.4)], [(-30, 86, 3.6), (-50, 88, 3.0), (-66, 98, 2.0), (-78, 96, 1.0)], [(30, 100, 3.0), (54, 92, 2.4), (72, 100, 1.6), (84, 98, .9)]],
              snap=[2], hollow=(1, 38, 3.6, 5.6), scar=(5, 60, 12), roots=[(-25, 0, 5.4), (24, 0, 5.2), (-10, 7, 4.6), (11, 7, 4.4), (36, -3, 2.6)]),
    'b': dict(size=(212, 176), bole=[(0, 8, 12.6), (-2, 24, 11.0), (2, 46, 10.0), (6, 70, 9.4), (5, 88, 9.0)],
              limbs=[[(6, 60, 7.0), (24, 74, 6.2), (44, 74, 5.0), (58, 88, 4.0), (76, 86, 2.8), (86, 98, 1.4)], [(-2, 52, 4.4), (-20, 62, 3.6), (-30, 60, 3.2)], [(0, 78, 4.6), (-12, 94, 3.6), (-16, 112, 2.4), (-28, 124, 1.2)],
                     [(48, 76, 3.0), (54, 58, 2.2), (66, 50, 1.2)]],
              snap=[1], top=True, hollow=(3, 62, 4.4, 7.0), scar=(-5, 84, 20), roots=[(-27, 1, 5.8), (25, -1, 5.4), (6, 8, 5.0), (-12, 7, 4.4)]),
    'c': dict(size=(184, 224), bole=[(0, 8, 10.4), (3, 22, 8.8), (0, 46, 8.0), (-8, 72, 7.2), (-10, 96, 5.6), (-20, 120, 4.2), (-18, 146, 2.8), (-28, 168, 1.4)],
              limbs=[[(-4, 56, 5.0), (12, 78, 4.4), (30, 86, 3.8), (36, 106, 3.0), (54, 118, 2.0), (56, 134, 1.0)], [(-10, 86, 4.0), (-28, 94, 3.4), (-44, 90, 2.8), (-56, 102, 1.8), (-70, 102, .9)],
                     [(-10, 98, 3.8), (4, 118, 3.2), (2, 138, 2.4), (14, 156, 1.6), (12, 172, .9)], [(-20, 122, 2.8), (-38, 132, 2.2), (-44, 150, 1.4), (-56, 160, .8)], [(-2, 40, 3.6), (-16, 50, 3.0), (-22, 48, 2.8)]],
              snap=[4], hollow=(-2, 58, 3.2, 5.0), scar=(-9, 96, 30), roots=[(-20, 0, 4.6), (23, 1, 5.0), (-6, 7, 4.0), (10, 6, 3.8)]),
}


DEADS.update({   # small ones, dead before they were grown: thin, crooked, one leaning, one forked from the ground, one with its top gone
    'small_a': dict(size=(120, 140), bole=[(0, 6, 5.6), (1, 16, 4.6), (-3, 34, 4.0), (2, 54, 3.4), (-3, 76, 2.4), (3, 98, 1.4)],
                    limbs=[[(-2, 38, 2.6), (12, 52, 2.2), (18, 68, 1.6), (30, 78, .9)], [(1, 54, 2.4), (-14, 64, 1.9), (-26, 62, 1.4), (-34, 72, .8)], [(-2, 72, 1.8), (9, 84, 1.3), (12, 98, .8)]],
                    snap=[], hollow=(0, 26, 1.8, 3.0), scar=(3, 52, 32), roots=[(-13, 0, 2.8), (12, 1, 2.8), (3, 5, 2.4)], twig=(14, 1)),
    'small_b': dict(size=(124, 128), bole=[(0, 6, 6.2), (-3, 14, 5.2), (-10, 32, 3.8), (-12, 54, 3.0), (-22, 74, 2.0), (-20, 92, 1.0)],
                    limbs=[[(0, 14, 4.2), (9, 32, 3.4), (10, 50, 2.8), (22, 66, 2.0), (24, 84, 1.0)], [(10, 46, 2.2), (26, 48, 1.6), (36, 58, .9)], [(-11, 44, 2.2), (-26, 48, 1.7), (-30, 46, 1.5)]],
                    snap=[2], hollow=(-9, 34, 1.6, 2.6), scar=(-3, 60, 44), roots=[(-14, 1, 3.0), (13, 0, 3.0), (-3, 5, 2.4)], twig=(14, 1)),
    'small_c': dict(size=(112, 112), bole=[(0, 6, 6.4), (2, 18, 5.4), (6, 38, 4.8), (12, 56, 4.4)],
                    limbs=[[(5, 34, 2.8), (-8, 48, 2.3), (-12, 64, 1.7), (-24, 74, .9)], [(9, 46, 2.4), (24, 50, 1.8), (30, 62, 1.2), (40, 64, .8)]],
                    snap=[], top=True, hollow=(3, 28, 2.4, 3.8), scar=(-3, 50, 16), roots=[(-15, 0, 3.0), (13, 1, 3.0), (4, 5, 2.6)], twig=(14, 1)),
})


def _twigs(c, line, rng, ln, depth, out):
    """bare twigs off a limb's outer half, turn about, each forking once or twice, crooked, all of them reaching up and out"""
    q = curve(line)
    n = len(q)
    side = 1 if rng.random() < .5 else -1
    for t in np.arange(.42, 1.0, .13):
        i = min(n - 2, int((t + rng.uniform(-.04, .04)) * (n - 1)))
        x, y, r = q[i]
        a = np.arctan2(-(q[i + 1, 1] - y), q[i + 1, 0] - x) + side * rng.uniform(.5, .95)
        side = -side
        out.append(_twig(x, y, a, ln * rng.uniform(.6, 1.1) * (1.15 - .4 * t), rng, depth, out))
    x, y, _ = q[-1]
    a = np.arctan2(-(q[-1, 1] - q[-4, 1]), q[-1, 0] - q[-4, 0])
    for da in (-.4, .3):
        out.append(_twig(x, y, a + da, ln * .7, rng, depth, out))


def _twig(x, y, a, ln, rng, depth, out):
    p = [(x, y)]
    n = max(2, int(ln / 5))
    for i in range(n):
        a += rng.uniform(-.38, .38) + .10 * np.cos(a) * (1 if a < np.pi / 2 else -1) * 0 + (np.pi / 2 - a) * .06
        x, y = x + np.cos(a) * ln / n, y - np.sin(a) * ln / n
        p.append((x, y))
        if depth and i in (0, 1) and rng.random() < .75:
            out.append(_twig(x, y, a + rng.choice((-1, 1)) * rng.uniform(.5, .9), ln * rng.uniform(.4, .65), rng, depth - 1, out))
    return p


def deadoak(kind, seed):
    """a dead oak from its table: no leaf left, grey, silver along its light side where the bark has come away; crooked limbs out to bare
    twigs, some snapped with the pale wood showing; a hollow with a worn lip, and the scar the lightning left running down to the root. ->
    dict of its layers"""
    small = kind in ('deadtree', 'snag')
    d = DEADS[{'deadtree': 'small_', 'snag': 'snag_'}.get(kind, '') + 'abc'[seed - 1]]
    w, h = d['size']
    fx, fy = w // 2, h - (12 if small else 16)
    sd = 300 + seed * 17 + 100 * small
    rng = np.random.default_rng(sd)
    T = lambda L: [(fx + x, fy - up, r) for (x, up, r) in L]
    bl, limbs = T(d['bole']), [T(q) for q in d['limbs']]
    rts = roots(fx, fy, d['bole'][0][2], d['roots'])
    wd = timber(w, h, [bl] + limbs + rts, DEAD, sd, sink=[0] + [.8] * len(limbs) + [1.4] * len(rts), cleft=2.4)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    ends = [(limbs[q][-2], limbs[q][-1]) for q in d['snap']]
    for (ax, ay, _), (bx, by, br) in ends:                                          # broken: long splinters, the pale wood between them
        L = np.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / L, (by - ay) / L
        for i, s in enumerate(np.arange(-br - .5, br + .6, .8)):
            ln = (4, 1, 6, 2, 0, 5, 1, 3, 7, 2, 1, 4, 0, 3)[(i + int(bx)) % 14] * min(1.6, .5 + br / 6)
            for t in np.arange(-3, 13, .7):
                X, Y_ = int(round(bx + ux * t - uy * s)), int(round(by + uy * t + ux * s))
                if 0 <= X < w and 0 <= Y_ < h and (t > 0 or wd.m[Y_, X]):
                    if t > ln:
                        wd.a[Y_, X] = 0
                    elif t > -2 + (i % 3) and abs(s) < br - .6:
                        wd.px(X, Y_, WOOD[1 if s > br * .3 else 2 if (i + int(t)) % 3 else 3])
                    elif t > 0:
                        wd.px(X, Y_, DEAD[1 if s > 0 else 2])
    if d.get('top'):                                                                # the bole itself broken off: a shell of bark in crags, the torn wood standing up inside it
        bx, by, br = bl[-1]
        wd.a[(ys < by) & (np.abs(xs - bx) < br + 2) & (own_of(wd, limbs) < 0)] = 0
        front = (7, 9, 12, 8, 5, 3, 4, 1, 0, 2, 1, 4, 3, 6, 9, 7, 4, 6, 3, 2)          # typed, px over the break, left to right
        inner = (3, 5, 4, 9, 14, 11, 8, 13, 17, 12, 7, 9, 6, 4, 3, 5, 6, 2, 1, 0)
        n = int(2 * br) + 1
        for i in range(n):
            X = int(round(bx - br)) + i
            f, b = front[i * 20 // n], inner[i * 20 // n]
            tone = 3 if i < n * .28 else 2 if i < n * .58 else 1 if i < n * .85 else 0
            for q in range(b + 1):
                wd.px(X, int(by) - q, WOOD[0 if q < f + 2 else 1 if i > n * .55 or q % 5 == 4 else 2])
            if b > f:
                wd.px(X, int(by) - b, WOOD[3 if i < n * .6 else 2])
            for q in range(-3, f + 1):
                wd.px(X, int(by) - q, DEAD[tone])
            wd.px(X, int(by) - f, DEAD[min(4, tone + 1)])
    hx, hup, hw, hh = d['hollow']
    hx, hy = fx + hx, fy - hup
    g = np.hypot((xs - hx - .8 * np.sin(ys * .5)) / hw, (ys - hy) / hh)
    wd.on((g < 1.42) & wd.m, DEAD[1])
    wd.on((g < 1.42) & (g >= 1) & wd.m & ((xs - hx) / hw + (ys - hy) / hh * .9 > .5), DEAD[4])
    wd.on((g < 1) & wd.m, '#17131b')
    wd.on((g < 1) & (g > .6) & wd.m & (ys < hy) & (xs < hx), '#231d28')
    sx, s1, s0 = d['scar']                                                          # the scar: bare wood in one thin crooked run, its edges dark
    k = np.clip((s1 - (fy - ys)) / (s1 - s0), 0, 1)
    c = curve(bl)
    mid = np.interp(fy - ys, (fy - c[:, 1]), c[:, 0])
    sc = np.abs(xs - (mid + sx * (.5 + .5 * k)) - 1.6 * np.sin(ys * .21) - .8 * np.sin(ys * .7))
    on = wd.m & (fy - ys < s1) & (fy - ys > s0) & (g > 1.5)
    wd.on(on & (sc < 2.2), DEAD[1])
    wd.on(on & (sc < 1.3), WOOD[2])
    wd.on(on & (sc < 1.3) & (np.sin(ys * .9) > .55), WOOD[3])
    _keep(wd)
    out = []
    for q, l in enumerate(limbs + ([] if d.get('top') else [bl])):
        if q not in d['snap']:
            _twigs(wd, l, rng, *d.get('twig', (25, 2)), out)
    fine = Cv(w, h)
    for p in out:
        for i, (a, b) in enumerate(zip(p, p[1:])):
            n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
            for t in np.linspace(0, 1, n + 1):
                X, Y_ = int(round(a[0] + (b[0] - a[0]) * t)), int(round(a[1] + (b[1] - a[1]) * t))
                if 1 < X < w - 2 and 1 < Y_ < h - 2:
                    fine.px(X, Y_, DEAD[0] if i or t > .5 else DEAD[1])
                    if i == 0:
                        fine.px(X + 1, Y_, DEAD[0])
    solid = wd.m.copy()
    W.ring_out(wd)

    def put(dx):
        """the wind takes only the twigs: those on the windward side first"""
        a = Cv(w, h)
        f = fine.a.copy()
        if dx:
            side = xs < fx if dx == 1 else xs >= fx
            f = np.where((side & ~solid)[..., None], np.roll(fine.a, 1, 1), fine.a)
        t = Cv(w, h)
        t.a = f
        a.over(t)
        a.over(wd)
        return a.a
    img = put(0)
    lab, n = ndi.label(img[..., 3] > 0, np.ones((3, 3)))
    if n > 1:
        big = lab == 1 + int(np.argmax(ndi.sum(lab > 0, lab, range(1, n + 1))))
        fine.a[~big] = 0
        img = put(0)
    foot = (fx, fy + (2 if small else 4))
    sh = bare_shadow(img[..., 3] > 0, wd.m, foot)
    return dict(img=img, wind=put(1), wind2=put(2), moon=moonlit(img, None, img[..., 3] > 0), foot=list(foot), touch=touch(wd.m), shadow=sh,
                leaves=fallen(RAMP[kind], SHSIZE, SHFOOT, sd, n=8), ground_foot=list(SHFOOT))


def own_of(wd, limbs):
    """which of those limbs each px lies on, -1 none"""
    h, w = wd.m.shape
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    o = np.full((h, w), -1)
    for q, l in enumerate(limbs):
        for (x, y, r) in curve(l):
            o[(xs - x) ** 2 + (ys - y) ** 2 <= (r + .6) ** 2] = q
    return o


def _keep(c):
    lab, n = ndi.label(c.m, np.ones((3, 3)))
    if n > 1:
        c.a[lab != 1 + int(np.argmax(ndi.sum(c.m, lab, range(1, n + 1))))] = 0


def bare_shadow(m, wood, foot, flat=.24, lean=.34):
    """a bare tree's shade: the tree itself laid down over the grass to the right, its limbs and twigs as thin dark strokes"""
    w, h = SHSIZE
    a = np.zeros((h, w), np.uint8)
    ys, xs = np.nonzero(m)
    up = foot[1] - ys
    flat = min(flat, 37 / up.max())
    X_, Y_ = np.round(xs - foot[0] + SHFOOT[0] + up * lean).astype(int), np.round(SHFOOT[1] + 2 + up * flat * (.55 + .45 * np.sin(xs * .02))).astype(int)
    ok = (X_ > 2) & (X_ < w - 3) & (Y_ > 2) & (Y_ < h - 3) & (up > 2)
    a[Y_[ok], X_[ok]] = SH_A
    k = ndi.binary_opening(ndi.binary_closing(a > 0), iterations=1)
    a[(a > 0) & ~ndi.binary_dilation(k)] = SH_SOFT
    a = np.maximum(a, contact(wood, foot, (w, h), SHFOOT))
    s = np.zeros((h, w, 4), np.uint8)
    s[..., :3] = SHADE
    s[..., 3] = a
    return s


KINDS['deadoak'] = KINDS['deadtree'] = deadoak


# ================================================================ more colours of the same habits, and the other kinds' stumps and logs
RAMP['maple_orange'] = ['#3a2529', '#5e302b', '#8a412b', '#b05a30', '#cb773a', '#dc964f', '#ebb878']
RAMP['oak_russet'] = ['#33252b', '#4f322d', '#6f4430', '#8e5a36', '#aa7440', '#c18f55', '#d4ab74']
for _v, _f, _s, _y in (('a', 'maple_red_b', 41, .94), ('b', 'maple_gold_a', 42, 1.04), ('c', 'maple_red_a', 43, 1.06)):
    TREES['maple_orange_' + _v] = turned_over(TREES[_f], _s, sy=_y)
for _v, _f, _s, _y in (('a', 'oak_green_b', 51, 1.05), ('b', 'oak_green_c', 52, 1.10), ('c', 'oak_green_a', 53, .95)):
    TREES['oak_russet_' + _v] = turned_over(TREES[_f], _s, sy=_y)
KINDS['maple_orange'] = KINDS['oak_russet'] = broadleaf

LOGS['conifer'] = dict(bark=BARKS, r=5.8, roots=[(-14, 0, 3.2), (13, 0, 3.2), (4, 6, 2.8), (-7, 5, 2.4)],
                       log=[(12, 8, 6.6), (36, 7, 6.0), (62, 7.5, 5.4), (90, 6, 4.6), (118, 5, 3.6)],
                       limbs=[[(56, 11, 1.8), (62, 19, 1.4)], [(74, 11, 1.6), (72, 18, 1.2)], [(96, 8, 1.6), (104, 15, 1.2)]])
LOGS['birch'] = dict(bark=BARKW, rim=['#2f2a33', '#5b535c', '#8b8892', '#bcb8b8', '#dad5cc'], r=5.2, roots=[(-11, 0, 2.6), (11, 1, 2.8), (2, 5, 2.2)], marks=birch_marks,
                     log=[(12, 7.5, 6.0), (38, 6.5, 5.4), (64, 7.5, 5.0), (92, 6, 4.2), (116, 6.5, 3.2)],
                     limbs=[[(80, 9, 2.4), (90, 17, 2.0), (92, 23, 1.6)], [(50, 11, 1.8), (46, 17, 1.4)]])
LOGS['apple'] = dict(bark=STYLE['apple_green']['bark'], r=6.6, roots=[(-16, 0, 3.4), (14, 1, 3.4), (-4, 6, 2.8), (7, 5, 2.6)],
                     log=[(14, 9, 7.6), (32, 8, 6.8), (52, 10.5, 6.4), (72, 9, 5.2), (88, 12, 4.0)],
                     limbs=[[(56, 13, 4.0), (68, 21, 3.4), (84, 22, 2.6), (92, 28, 2.0)], [(40, 12, 3.0), (34, 20, 2.4)], [(78, 9, 2.8), (98, 5, 2.0)]])
LOGS['dead'] = dict(bark=DEAD, r=11.6, roots=[(-25, 0, 5.4), (24, 0, 5.2), (-10, 7, 4.6), (11, 7, 4.4), (36, -3, 2.6)],
                    log=[(18, 12.5, 11.6), (42, 11.5, 10.6), (68, 13, 9.6), (94, 10, 8.2), (114, 8, 6.0)],
                    limbs=[[(80, 17, 4.6), (92, 28, 3.8), (108, 32, 2.8), (114, 40, 1.8)], [(52, 20, 3.4), (46, 30, 2.6)], [(100, 9, 4.2), (124, 5, 2.4)]])
LOGS['deadsmall'] = dict(bark=DEAD, r=5.8, roots=[(-13, 0, 2.8), (12, 1, 2.8), (3, 5, 2.4)], log=[(12, 7.5, 6.0), (32, 6.5, 5.2), (52, 8.5, 4.6), (74, 6.5, 3.4), (88, 8, 2.4)],
                         limbs=[[(48, 11, 2.4), (58, 20, 1.9), (70, 24, 1.3)], [(68, 8, 1.8), (76, 17, 1.2)]])


# ================================================================ the bushes: leaves down to the ground, their stems showing under the hem
RAMP.update({
    'bush_green': ['#1f2c31', '#2c4437', '#3f6040', '#5a7d47', '#7a9a50', '#9cb25f', '#bfca7e'],
    'bush_gold': ['#3a2a2c', '#5f452f', '#896333', '#b08639', '#cda548', '#e0c164', '#eed991'],
    'bush_red': ['#35202c', '#57262f', '#7d3034', '#a13f38', '#bd5844', '#d17c5c', '#e2a481'],
    'elder': ['#232b30', '#364336', '#4f5d3a', '#70793f', '#93954a', '#b3ad60', '#cfc684'],
    'sumac': ['#3a1f2c', '#64262f', '#923231', '#bb4935', '#d66b3f', '#e59354', '#f0b97c'],
    'holly': ['#16242b', '#1e3936', '#2a5142', '#3c6b4c', '#578759', '#7da572', '#abc79b'],
    'juniper': ['#1c2834', '#283e48', '#395858', '#507366', '#6e8f78', '#90a98d', '#b6c4a8'],
})
AUTUMN['bush_green'] = RAMP['bush_gold']
AUTUMN['elder'] = RAMP['bush_gold']
BSIZE, BFOOT = (124, 44), (48, 18)                                                 # a bush's ground canvas: shadow, fallen leaves
BERRY = {'elder': ['#17131f', '#2b2238', '#4b3f5e'], 'holly': ['#5c1b26', '#a82c2f', '#e8806a']}

# size; mass = (x, y over the ground, rx, ry); stem = the tips the stems run to (x, up, half width); gaps; turn
BUSHES = {
    'bush_green_a': dict(size=(76, 60), mass=[(-13, 17, 15, 13), (6, 25, 17, 15), (19, 13, 12, 10), (-2, 11, 16, 9)], stem=[(-10, 18, 1.5), (3, 24, 1.8), (13, 15, 1.4)], gaps=[(9, 8, 4, 2.4, -20)], turn=[(20, 16, 9)]),
    'bush_green_b': dict(size=(90, 50), mass=[(-19, 12, 13, 11), (-3, 18, 15, 13), (16, 15, 15, 12), (28, 8, 8, 7)], stem=[(-15, 12, 1.4), (-2, 17, 1.7), (12, 16, 1.6), (22, 9, 1.2)], gaps=[(-9, 7, 3.4, 2.2, 15)], turn=[(-19, 15, 8)]),
    'bush_green_c': dict(size=(64, 68), mass=[(-7, 17, 13, 14), (5, 33, 13, 14), (11, 15, 11, 12), (-7, 28, 9, 9)], stem=[(-6, 18, 1.5), (3, 32, 1.8), (9, 14, 1.4)], gaps=[(2, 9, 3, 3.4, 10), (-9, 23, 2.8, 2, -30)], turn=[(5, 40, 8)]),
    'bush_gold_a': dict(size=(80, 56), mass=[(-17, 16, 14, 13), (1, 14, 15, 10), (15, 23, 15, 14), (24, 11, 9, 8)], stem=[(-13, 16, 1.5), (0, 14, 1.4), (11, 22, 1.8), (19, 11, 1.2)], gaps=[(-3, 7, 4, 2.2, 10)]),
    'bush_gold_b': dict(size=(66, 64), mass=[(-9, 24, 13, 13), (7, 33, 11, 11), (9, 17, 14, 13), (-13, 11, 9, 8)], stem=[(-7, 23, 1.7), (5, 32, 1.6), (9, 15, 1.4)], gaps=[(-2, 11, 3.4, 3, -25), (0, 28, 2.6, 2, 20)]),
    'bush_gold_c': dict(size=(88, 46), mass=[(-25, 9, 10, 8), (-10, 16, 14, 12), (9, 14, 14, 10), (25, 12, 12, 10)], stem=[(-19, 9, 1.2), (-8, 15, 1.7), (8, 13, 1.5), (20, 11, 1.4)], gaps=[(17, 6, 3.4, 2, -10)]),
    'bush_red_a': dict(size=(72, 62), mass=[(-10, 26, 14, 13), (9, 19, 15, 13), (-14, 13, 12, 10), (19, 10, 8, 8)], stem=[(-8, 25, 1.7), (7, 18, 1.6), (-12, 12, 1.3), (15, 9, 1.1)], gaps=[(-1, 9, 3.4, 2.6, 20)]),
    'bush_red_b': dict(size=(84, 52), mass=[(-22, 13, 12, 11), (-4, 14, 12, 9), (12, 21, 15, 13), (27, 9, 8, 7)], stem=[(-16, 13, 1.5), (-3, 13, 1.3), (9, 20, 1.8), (21, 9, 1.1)], gaps=[(4, 7, 3.8, 2.2, -15)]),
    'bush_red_c': dict(size=(66, 70), mass=[(3, 36, 12, 13), (-8, 21, 12, 13), (10, 19, 12, 13), (0, 11, 14, 8)], stem=[(2, 35, 1.7), (-6, 20, 1.5), (9, 18, 1.5)], gaps=[(1, 21, 2.6, 3.2, 25)]),
    'elder_a': dict(size=(88, 74), mass=[(-22, 28, 13, 9), (-5, 40, 14, 10), (14, 34, 14, 10), (28, 21, 10, 8), (-12, 17, 10, 7), (9, 18, 10, 7)], stem=[(-21, 29, 2.0), (-4, 40, 2.3), (13, 34, 2.1), (27, 21, 1.6)], gaps=[], turn=[(28, 22, 8)]),
    'elder_b': dict(size=(94, 64), mass=[(-29, 18, 11, 8), (-15, 32, 14, 10), (5, 34, 13, 9), (22, 25, 13, 9), (33, 13, 8, 6), (-3, 17, 11, 7)], stem=[(-28, 18, 1.6), (-14, 32, 2.2), (5, 34, 2.1), (22, 25, 1.9)], gaps=[], turn=[(-28, 20, 8)]),
    'elder_c': dict(size=(76, 80), mass=[(-16, 31, 12, 9), (2, 48, 13, 10), (17, 38, 12, 9), (20, 21, 9, 7), (-6, 18, 11, 7)], stem=[(-15, 31, 1.9), (1, 48, 2.4), (16, 38, 2.0), (19, 21, 1.5)], gaps=[], turn=[(2, 54, 8)]),
    'sumac_a': dict(size=(94, 78), mass=[(-25, 37, 13, 6.5), (-3, 50, 15, 7.5), (22, 41, 14, 7), (33, 24, 9, 5), (-14, 22, 10, 5)], stem=[(-24, 36, 1.7), (-3, 49, 2.0), (21, 40, 1.8), (32, 23, 1.2), (-13, 22, 1.1)], gaps=[]),
    'sumac_b': dict(size=(88, 68), mass=[(-20, 30, 13, 6.5), (3, 38, 14, 7), (25, 30, 12, 6), (-31, 15, 8, 4.5), (13, 18, 10, 5)], stem=[(-19, 29, 1.7), (3, 37, 1.9), (24, 29, 1.6), (-30, 15, 1.1), (12, 18, 1.1)], gaps=[]),
    'sumac_c': dict(size=(74, 88), mass=[(-16, 46, 13, 6.5), (9, 60, 14, 7), (20, 38, 11, 5.5), (-7, 28, 10, 5)], stem=[(-15, 45, 1.8), (8, 59, 2.1), (19, 37, 1.5), (-7, 28, 1.2)], gaps=[]),
    'holly_a': dict(size=(62, 80), mass=[(0, 50, 9, 13), (-6, 34, 13, 12), (8, 31, 13, 12), (-9, 17, 14, 11), (9, 15, 14, 11)], stem=[(0, 40, 2.4), (-7, 18, 1.4), (8, 18, 1.4)], gaps=[(1, 10, 3, 2.4, 0)]),
    'holly_b': dict(size=(74, 62), mass=[(-12, 27, 13, 13), (7, 32, 12, 12), (17, 17, 12, 11), (-16, 13, 13, 9), (2, 14, 15, 10)], stem=[(-10, 26, 1.8), (6, 30, 1.9), (15, 16, 1.4)], gaps=[(8, 8, 3.4, 2.4, -20)]),
    'holly_c': dict(size=(60, 70), mass=[(5, 41, 10, 12), (-5, 28, 12, 12), (10, 22, 12, 12), (-3, 13, 15, 10)], stem=[(4, 36, 2.1), (-5, 24, 1.5), (9, 18, 1.4)], gaps=[(-1, 21, 2.4, 2.8, 20)]),
    'juniper_a': dict(size=(98, 48), mass=[(-29, 10, 13, 8), (-11, 18, 15, 11), (9, 15, 15, 10), (28, 12, 14, 9)], stem=[(-20, 9, 1.4), (-6, 14, 1.8), (18, 10, 1.4)], gaps=[]),
    'juniper_b': dict(size=(88, 56), mass=[(-22, 14, 14, 10), (-6, 25, 12, 13), (12, 16, 15, 11), (28, 8, 10, 6)], stem=[(-14, 12, 1.4), (-4, 18, 1.8), (10, 12, 1.5)], gaps=[]),
    'juniper_c': dict(size=(106, 42), mass=[(-36, 8, 10, 6), (-18, 13, 14, 9), (3, 11, 14, 8), (22, 15, 13, 10), (37, 8, 9, 6)], stem=[(-22, 8, 1.4), (4, 10, 1.6), (18, 11, 1.4)], gaps=[]),
}
BSTYLE = {
    'bush': dict(crown=dict(rad=(9, 7.5), gap=10.5, under=8, step=3.4, size=('mid', 'mid', 'big'), tip=(-.8, 1.6)), bark=BARKG),
    'elder': dict(crown=dict(rad=(8.5, 6.5), gap=9.5, under=5, step=3.6, size=('mid', 'big'), tip=(-.6, 2.0), droop=.5, fill=False), bark=BARKG),
    'sumac': dict(crown=dict(rad=(9, 5), gap=9.5, under=4, step=3.2, size=('mid', 'big', 'big'), tip=(0, 2.8), droop=1.0, fill=False), bark=BARKG),
    'holly': dict(crown=dict(rad=(8, 7), gap=9.5, under=8, step=3.2, size=('mid', 'mid'), tip=(-.6, 1.6), gain=3.5), bark=BARKG),
    'juniper': dict(crown=dict(rad=(9, 7), gap=9.5, under=6, step=2.8, size=('dash', 'mid'), tip=(-.4, 2.4), wob=.16, droop=-.2), bark=BARKG),
}


def bush(kind, seed):
    """a bush from its table. -> its layers, as a tree's"""
    name = '%s_%s' % (kind, 'abc'[seed - 1])
    d, st = BUSHES[name], BSTYLE[kind.split('_')[0]]
    w, h = d['size'][0] + 12, d['size'][1] + 4
    fx, fy = w // 2, h - 8
    sd = sum(ord(ch) * (i + 3) for i, ch in enumerate(name)) % 9973
    rng = np.random.default_rng(sd)
    n = len(d['stem'])
    low = 3 if kind.startswith('bush') or kind == 'holly' else 0                     # their hem lies in the grass
    tubes = []
    for i, (x, up, r) in enumerate(sorted(d['stem'])):                               # the stems leave the ground a hand apart, each bowing outward on its way up
        x0 = (i - (n - 1) / 2) * (5.6 if n < 4 else 4.6)
        tubes.append([(fx + x0, fy - (0, 2, 1, 2)[i % 4], r + .35), (fx + x0 + (x - x0) * .22, fy - up * .34, r + .1), (fx + x0 + (x - x0) * .62, fy - up * .70, r), (fx + x, fy - up, max(.6, r * .6))])
    wd = timber(w, h, tubes, st['bark'], sd, sink=[0] * n)
    cr = crown(w, h, [(fx + x, fy - y + low, rx, ry) for (x, y, rx, ry) in d['mass']], RAMP[kind], rng, gaps=[(fx + g[0], fy - g[1] + low) + tuple(g[2:]) for g in d['gaps']], seed=sd, one=False,
               turn=dict(ramp=AUTUMN[kind], at=[(fx + x, fy - y + low, far) for (x, y, far) in d['turn']], strew=.6) if 'turn' in d else None,
               way=_up_and_out(w, h, fx, fy) if kind == 'juniper' else None, **st['crown'])
    ys, xs = np.mgrid[0:h, 0:w]                                                      # no leaf hangs under the ground; the hem is ragged, higher toward the ends
    hem = fy + 1.5 - 4.5 * np.clip(np.abs(xs - fx) / (w * .5), 0, 1) ** 1.5 + 1.3 * np.sin(xs * .55 + sd) + 1.2 * np.sin(xs * 1.37 + sd * .7)
    cr['leaf'].a[ys > hem] = 0
    for q in ('own', 'tone'):
        cr[q][ys > hem] = -1
    cr['m'] = cr['leaf'].m
    W.ring_out(wd)
    shaded(wd, cr, st['bark'], reach=6, seed=sd)
    bk = behind(cr, seed=sd)
    on = berries(kind, cr, sd) if kind in BERRY else cones(cr, [(fx + x, fy - y - ry * .7) for (x, y, rx, ry) in d['mass'] if rx > 10], sd) if kind == 'sumac' else None

    def put(leaf, sh=None):
        a, o2 = Cv(w, h), Cv(w, h)
        if on is not None:
            o2.a = on.a if sh is None else carried(on.a, sh)
        for q in (bk, wd, outlined(leaf, RAMP[kind]), o2):
            a.over(q)
        X4.keep_one(a)
        return a.a
    img = put(cr['leaf'])
    x = cr['P'][:, 0]
    foot = [fx, fy]
    ground = cr['m'] | wd.m
    fall = RAMP[kind] if kind not in ('holly', 'juniper') else None
    return dict(img=img, wind=put(*swayed(cr, 1, 2)), wind2=put(*swayed(cr, 2, 2)), moon=moonlit(img, cr, wd.m, sd), foot=foot, touch=touch(wd.m),
                shadow=shadow(cr['m'], wd.m, foot, BSIZE, BFOOT, sd, flat=.34, over=(8, 3), open_=.8), ground_foot=list(BFOOT),
                leaves=fallen(AUTUMN.get(kind, fall), BSIZE, BFOOT, sd, n=5, spread=(30, 8), at=(6, 4)) if fall else np.zeros((BSIZE[1], BSIZE[0], 4), np.uint8))


def _up_and_out(w, h, fx, fy):
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    dx, dy = (xs - fx) / (w * .30), -np.full((h, w), .75)
    n = np.hypot(dx, dy)
    return dx / n, dy / n


def berries(kind, cr, sd):
    """an elder's flat clusters of black berries hanging on red stalks, a holly's red ones close among the leaves"""
    rng = np.random.default_rng(sd + 5)
    c, m, (k, b, l) = Cv(cr['leaf'].w, cr['leaf'].h), cr['m'], BERRY[kind]
    ok = ndi.binary_erosion(m, iterations=3) & ~ndi.binary_dilation(cr['hole'], iterations=2)
    if kind == 'elder':
        ok &= (cr['V'] > .15) & (cr['V'] < .75) & (cr['tone'] >= 1)
    ys, xs = np.nonzero(ok)
    got = []
    for i in rng.permutation(len(ys)):
        if len(got) >= (6 if kind == 'elder' else 12):
            break
        y, x = ys[i], xs[i]
        if all((y - p) ** 2 + (x - q) ** 2 > (170 if kind == 'elder' else 72) for p, q in got):
            got.append((y, x))
            if kind == 'elder':
                for j, row in enumerate(('..r..', '.r.r.', 'lb.lb', 'bkbbk', '.kkk.')):          # typed: a flat cluster under its red stalks, lit from the left
                    for q, ch in enumerate(row):
                        if ch != '.':
                            c.px(x + q - 2, y + j, {'r': '#8a3a44', 'l': l, 'b': b, 'k': k}[ch])
            else:
                for (j, q, v) in (((0, 0, l), (0, 1, b), (1, 0, b), (1, 1, k)) if rng.random() < .5 else ((0, 0, b), (0, 1, k), (1, -1, l), (1, 0, b), (2, -1, k), (2, 0, k))):
                    c.px(x + q, y + j, v)
    return c


def cones(cr, at, sd):
    """a sumac's velvet cones standing in the middle of its heads of leaves"""
    c = Cv(cr['leaf'].w, cr['leaf'].h)
    for (x, y) in at:
        x, y = int(round(x)), int(round(y))
        for j, (a, b) in enumerate(((0, 0), (-1, 0), (-1, 1), (-2, 1), (-2, 1), (-2, 1), (-1, 1), (-1, 0))):
            for q in range(a, b + 1):
                c.px(x + q, y - 5 + j, '#d0604a' if q == a and j < 5 else '#9a3038' if (q + j) % 3 else '#6b2030')
    W.ring_out(c)
    return c


KINDS.update({k: bush for k in ('bush_green', 'bush_gold', 'bush_red', 'elder', 'sumac', 'holly', 'juniper')})


# ================================================================ what grows low: ferns, reeds, grasses, weeds, mushrooms; and the rocks
RAMP.update({
    'fern': ['#3a2a28', '#5e3f2b', '#855a30', '#a8773a', '#c49a4e', '#dcbc6e', '#ecd898'],
    'fern_green': ['#20302c', '#2f4a35', '#44683d', '#608647', '#83a354', '#a8bf68', '#c9d68c'],
    'reeds': ['#33302b', '#514a34', '#746a40', '#978a50', '#b5a765', '#cfc284', '#e4dba8'],
    'tgrass': ['#33402b', '#465932', '#5e7439', '#7a8e42', '#97a650', '#b5bd66', '#d2d488'],
    'tgold': ['#57462c', '#7a6233', '#9d803d', '#bb9c4c', '#d2b764', '#e4cd84', '#f0e0aa'],
    'weeds': ['#2b3129', '#3f4a31', '#5a6538', '#788243', '#969a52', '#b4b26c', '#d2cc94'],
    'mushroom': ['#3c1f22', '#642b28', '#8f3e2e', '#b65a3a', '#d07c50', '#e4a679', '#f2d2ae'],
    'mushroom_brown': ['#33262a', '#533a34', '#785440', '#9c7450', '#ba9468', '#d3b48a', '#e8d4b2'],
    'rock': ['#2b2733', '#433e4b', '#5d5863', '#79747b', '#959093', '#b1aca8', '#cdc8bd'],
    'outcrop': ['#2b2733', '#433e4b', '#5d5863', '#79747b', '#959093', '#b1aca8', '#cdc8bd'],
})
LSIZE, LFOOT = (72, 28), (28, 12)
MOSS = ['#2f3d2c', '#4a5c34', '#69793f', '#8b954e']


def _low(kind, draw, w, h, foot, seed, ring=None, flat=.34, sh=1.0, still=False, ground=(LSIZE, LFOOT), throw=.42, glow=.26):
    """the layers of a small thing: draw(lean) -> its picture with that much wind; its shadow is its own shape laid down to the right"""
    def full(lean):
        c = draw(lean)
        if ring:
            W.ring_out(c) if ring == 'out' else _ring(c, ring)
        return c
    c = full(0)
    _drop(c, foot[1])                                                              # no stray px in the air: what doesn't reach the ground goes
    m = c.m
    img = c.a
    w1, w2 = (img, img) if still else (_drop(full(1), foot[1]).a, _drop(full(2), foot[1]).a)
    (sw, sh_), (gx, gy) = ground
    s = np.zeros((sh_, sw, 4), np.uint8)
    s[..., :3] = SHADE
    k = np.zeros((sh_, sw), bool)
    ys, xs = np.nonzero(m)
    up = foot[1] - ys
    for f in np.arange(-.10, flat * .7, .05):                                       # laid out to the right and a little down, as the trees' shadows lie
        X, Y_ = np.round(xs - foot[0] + gx + np.maximum(up, 0) * throw).astype(int), np.round(gy + up * f + 1).astype(int)
        ok = (X > 1) & (X < sw - 2) & (Y_ > 1) & (Y_ < sh_ - 2)
        k[Y_[ok], X[ok]] = True
    k = ndi.binary_closing(np.pad(k, 3), iterations=2)[3:-3, 3:-3] | k
    if k.any():                                                                    # its ends round off
        yy, xx = np.mgrid[0:sh_, 0:sw].astype(float)
        (y0, y1), (x0, x1) = [(q.min(), q.max()) for q in np.nonzero(k)]
        k &= np.abs((xx - (x0 + x1) / 2) / ((x1 - x0) / 2 + 1)) ** 2.4 + np.abs((yy - (y0 + y1) / 2) / ((y1 - y0) / 2 + 1)) ** 2.4 + .10 * np.sin(xx * .9 + seed) + .08 * np.sin(xx * 2.1) < 1.0
    s[..., 3] = np.where(k, int(SH_A * sh), 0)
    edge = k & ~ndi.binary_erosion(k)
    s[edge, 3] = int(SH_SOFT * sh)
    s[..., 3] = np.maximum(s[..., 3], contact(m, foot, (sw, sh_), (gx, gy), reach=2))
    p = np.pad(m, 1)
    lum = (img[..., :3] / 255.) @ np.array([.3, .59, .11])
    al = np.where(m, np.clip(.03 + glow * lum, 0, .3), 0)
    al = np.where(m & (~p[:-2, 1:-1] | ~p[1:-1, :-2]) & (lum > .2), .55, al)
    mo = np.zeros((h, w, 4), np.uint8)
    mo[..., :3], mo[..., 3] = EDGE, np.round(255 * al)
    return dict(img=img, wind=w1, wind2=w2, moon=mo, foot=list(foot), touch=touch(m), shadow=s, leaves=np.zeros((sh_, sw, 4), np.uint8), ground_foot=[gx, gy])


def _drop(c, fy):
    lab, n = ndi.label(c.m, np.ones((3, 3)))
    for i in range(1, n + 1):
        if np.nonzero(lab == i)[0].max() < fy - 8:
            c.a[lab == i] = 0
    return c


def _ring(c, col):
    p = np.pad(c.m, 1)
    r = (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~c.m
    c.on(r, col)


def blade(c, pts, ramp, t0, t1, wide=0.0, lean=0.0):
    """one blade: a curve through pts, its tone from t0 at the root to t1 at the tip, wide px thick at the root; the wind bends it by the square of its height"""
    q = curve([(x, y, 1) for (x, y) in pts], 14 + int(abs(pts[-1][1] - pts[0][1]) * .8))
    n = len(q)
    y0 = pts[0][1]
    last = None
    for i, (x, y, _) in enumerate(q):
        f = i / max(1, n - 1)
        X, Y_ = int(round(x + lean * f * f)), int(round(y))
        if (X, Y_) == last:
            continue
        last = (X, Y_)
        k = int(np.clip(t0 + (t1 - t0) * f, 0, len(ramp) - 1))
        c.px(X, Y_, ramp[k])
        if wide * (1 - f) > .45:
            c.px(X + 1, Y_, ramp[max(0, k - 1)])


# a fern: its fronds, back ones first: (dx, dy of the tip, how far it rises before it bends over, tone)
FERNS = {
    'a': [(-10, -18, 5, 2), (9, -19, 5, 2), (-23, -9, 9, 2.4), (22, -10, 9, 2.4), (-18, 0, 8, 3.2), (17, 0, 8, 3.0), (-1, -14, 6, 3.4)],
    'b': [(4, -21, 3, 2.2), (-15, -16, 6, 2), (16, -15, 6, 2.2), (-24, -5, 9, 2.8), (22, -4, 9, 2.8), (-9, 1, 9, 3.4), (9, 0, 9, 3.4)],
    'c': [(-6, -20, 4, 2.2), (13, -16, 6, 2.2), (-21, -11, 8, 2.6), (24, -5, 9, 2.8), (-15, 1, 9, 3.4), (7, 1, 9, 3.4)],
}


def fern(kind, seed):
    v, ramp = 'abc'[seed - 1], RAMP[kind]
    w, h, fx, fy = 72, 44, 36, 38
    flip = -1 if kind == 'fern_green' else 1                                       # the green one's fronds are the brown one's the other way round, and longer

    def draw(lean):
        out = Cv(w, h)
        for i, (dx, dy, rise, tone) in enumerate(FERNS[v]):
            c = Cv(w, h)
            dx = dx * flip * (1.08 if flip < 0 else 1)
            dy, rise = (dy * 1.22 + (1 if dy > -4 else 0), rise + 1.5) if flip < 0 else (dy, rise)          # and stand up more
            wx = (0, 1.1, -.0)[lean] if (i % 2 == 0) else (0, 0, 1.1)[lean]
            tip = (fx + dx + wx, fy - 2 + dy)
            q = curve([(fx + dx * .05, fy - 1, 1), (fx + dx * .38, fy - 2 + dy * .62 - rise * .7, 1), (fx + dx * .75, fy - 2 + dy * .95 - rise * .45, 1), (tip[0], tip[1], 1)], 16)
            ln = np.hypot(np.diff(q[:, 0]), np.diff(q[:, 1])).cumsum()
            tot, s, side = ln[-1], 3.0, 1
            while s < tot - .6:                                                    # the leaflets, two and two, longest a third of the way along
                j = int(np.searchsorted(ln, s))
                x, y = q[j, 0], q[j, 1]
                tx, ty = q[min(j + 2, len(q) - 1), :2] - q[max(j - 2, 0), :2]
                n = np.hypot(tx, ty) + 1e-6
                tx, ty = tx / n, ty / n
                f = s / tot
                L = 5.0 * (1 - f) ** .7 * min(1, .25 + f * 2.4) + .8
                for sd in (-1, 1):
                    nx, ny = -ty * sd, tx * sd
                    lit = ny < 0                                                   # the leaflets on the upper side catch the light
                    for e in np.arange(.6, L, .7):
                        k = int(np.clip(tone + (1.2 if lit else -.6) + (.7 if e > L * .5 and lit else 0), 0, 6))
                        c.px(int(round(x + nx * e + tx * e * .55)), int(round(y + ny * e * .85 + ty * e * .55)), ramp[k])
                s += 2.7
            for (x, y, _) in q:
                c.px(int(round(x)), int(round(y)), ramp[int(np.clip(tone + .4, 0, 6))])
            _ring(c, ramp[0] if i > 3 else ramp[1])
            out.over(c)
        return out
    return _low(kind, draw, w, h, (fx, fy), seed, ring=ramp[0], sh=.9)


REEDS = {   # the stems: (x at the root, dx at the tip, height, 1 = with a brown head)
    'a': [(-9, -4, 30, 0), (-6, -2, 42, 1), (-3, -5, 34, 0), (-1, 1, 47, 1), (2, 3, 36, 0), (4, 2, 41, 1), (7, 6, 33, 0), (9, 5, 26, 0), (-11, -8, 20, 0), (0, -2, 24, 0)],
    'b': [(-12, -6, 27, 0), (-8, -3, 38, 1), (-5, 1, 31, 0), (-2, -3, 44, 1), (3, 2, 29, 0), (6, 4, 36, 1), (9, 7, 30, 0), (13, 7, 33, 1), (15, 10, 20, 0)],
    'c': [(-6, -7, 25, 0), (-4, -1, 45, 1), (0, 1, 37, 0), (2, 5, 40, 1), (5, 8, 28, 0), (-8, -9, 17, 0), (7, 3, 32, 0)],
}


def reeds(kind, seed):
    ramp = RAMP[kind]
    w, h, fx, fy = 72, 62, 34, 56

    def draw(lean):
        c = Cv(w, h)
        for i, (x, dx, up, head) in enumerate(sorted(REEDS['abc'[seed - 1]], key=lambda q: -q[2])):
            y = fy - (i * 7 % 3)
            le = (0, 1.4, 0)[lean] if x < 0 else (0, 0, 1.4)[lean]
            t = 2.0 + (i % 3) * .5
            if head:
                blade(c, [(fx + x, y), (fx + x + dx * .3, y - up * .5), (fx + x + dx, y - up)], ramp, t - 1, t + 1, 0, le)
                X, T0 = int(round(fx + x + dx * .86 + le * .8)), y - up + 3
                for j in range(9):                                                # typed: a cattail's brown head, lit down its left
                    for q, col in ((0, '#a0683c' if 0 < j < 7 else '#6f4228'), (1, '#6f4228' if 0 < j < 8 else '#4a2b22'), (2, '#4a2b22')):
                        if q < 2 or 0 < j < 8:
                            c.px(X - 1 + q, T0 + j, col)
            else:                                                                 # a long leaf: up, then over, its tip hanging
                blade(c, [(fx + x, y), (fx + x + dx * .25, y - up * .55), (fx + x + dx * .9, y - up), (fx + x + dx * 1.9, y - up * .82)], ramp, t - .8, t + 2.4, 1.0, le)
        c.on(ndi.binary_closing(np.pad(c.m, 3), np.ones((1, 4)))[3:-3, 3:-3] & ~c.m, ramp[0])       # the dark between the stems
        return c
    return _low(kind, draw, w, h, (fx, fy - 1), seed, ring=ramp[0], sh=.8)


def grass_tuft(kind, seed):
    """a stand of long grass: blades from one root, the outer ones bent over; the gold one with its seed heads"""
    ramp, rng = RAMP[kind], np.random.default_rng(700 + seed * 13 + len(kind))
    w, h, fx, fy = 48, 40, 24, 35
    n = 26 if kind == 'tgrass' else 22
    B = []
    for i in range(n):
        u = (i + rng.uniform(.1, .9)) / n * 2 - 1
        x = u * (9, 11, 7)[seed - 1] + rng.uniform(-1, 1)
        up = (24, 19, 28)[seed - 1] * (1 - .42 * abs(u) ** 1.5) * rng.uniform(.62, 1.05) * (1.0 if kind == 'tgrass' else 1.05)
        B.append((x, u * rng.uniform(3, 9) + rng.uniform(-1.5, 2.5), up, rng.uniform(0, 1.6), rng.random() < .55))
    B.sort(key=lambda b: -b[2])

    def draw(lean):
        c = Cv(w, h)
        for i, (x, dx, up, t, seedy) in enumerate(B):
            y = fy - int(round(3.2 * (x / (9, 11, 7)[seed - 1]) ** 2)) - (i * 5 % 3) + (1 if abs(x) < 4 else 0)
            le = (0, 1.3, 0)[lean] if x < 0 else (0, 0, 1.3)[lean]
            blade(c, [(fx + x, y), (fx + x + dx * .25, y - up * .55), (fx + x + dx, y - up)], ramp, .6 + t, 3.4 + t, .8 if i % 3 == 0 else 0, le)
            if kind == 'tgold' and seedy:
                X, Y_ = int(round(fx + x + dx + le)), int(round(y - up))
                for (j, q, k) in ((0, 0, 6), (1, 0, 5), (1, 1, 4), (2, -1, 6), (2, 0, 4), (3, 0, 5), (3, 1, 3), (4, -1, 4), (4, 0, 3)):
                    c.px(X + q, Y_ + j - 1, ramp[k])
        return c
    return _low(kind, draw, w, h, (fx, fy - 1), seed, sh=.55)


WEEDS = {   # typed plants: a: a dock gone to seed, b: a thistle with its down, c: a low rosette with two dead stalks
    'a': dict(stalks=[(-1, -4, 22, 1), (2, 5, 26, 1), (0, 1, 17, 1)], leaves=[(-13, -5, 3), (12, -4, 3), (-9, -10, 4), (10, -11, 4), (-6, -2, 4), (6, -1, 4)]),
    'b': dict(stalks=[(-1, -6, 19, 2), (0, 0, 27, 2), (1, 7, 21, 2)], leaves=[(-11, -8, 3), (11, -9, 3), (-12, -2, 4), (12, -1, 4), (0, -6, 4)]),
    'c': dict(stalks=[(-2, -7, 17, 1), (2, 4, 21, 2)], leaves=[(-15, -4, 3), (15, -3, 3), (-11, -9, 3), (10, -9, 3), (-8, 0, 4), (8, 1, 4), (0, -5, 5)]),
}


def weeds(kind, seed):
    ramp, d = RAMP[kind], WEEDS['abc'[seed - 1]]
    w, h, fx, fy = 46, 42, 23, 36

    def draw(lean):
        c = Cv(w, h)
        for i, (x, dx, up, head) in enumerate(d['stalks']):
            le = (0, 1.2, 0)[lean] if i % 2 == 0 else (0, 0, 1.2)[lean]
            pts = [(fx + x, fy - 1), (fx + x + dx * .35, fy - up * .5), (fx + x + dx, fy - up)]
            blade(c, pts, ramp, 1.2, 3.4, .5, le)
            if head == 1:                                                         # rust-brown seed up the last half of the stalk
                for j in range(2, int(up * .6)):
                    f = 1 - j / up
                    X = int(round(fx + x + dx * f ** 1.4 + le * f * f))
                    for q, col in ((-1, '#a8623c'), (0, '#7d4030'), (1, '#5b2c29')):
                        if (j * 3 + q * 2 + i) % 5 or q == 0:
                            c.px(X + q, fy - up + j - 1, col)
            else:                                                                 # the thistle's head: a green cup, white down
                X, Y_ = int(round(fx + x + dx + le)), fy - up
                for j, row in enumerate(('.w.w.', 'wWWw.', '.WWWw', '.ggd.', '.ddd.')):
                    for q, ch in enumerate(row):
                        if ch != '.':
                            c.px(X + q - 2, Y_ + j - 3, {'w': '#d8cdb8', 'W': '#efe7d2', 'g': '#7f8a4e', 'd': '#4d5a38'}[ch])
        for (dx, dy, t) in sorted(d['leaves'], key=lambda q: q[1]):                 # jagged leaves from the root, light above the rib, dark below
            o = Cv(w, h)
            q = curve([(fx + dx * .12, fy - 1, 1), (fx + dx * .5, fy - 3 + dy * .9 - 4, 1), (fx + dx * 1.15, fy - 2 + dy, 1)], 14)
            for i, (x, y, _) in enumerate(q):
                f = i / (len(q) - 1)
                b = 1.5 * np.sin(np.pi * min(1, f * .85 + .15)) + (.8 if i % 7 < 3 else 0) - .3
                for e in range(-int(round(b)), int(round(b)) + 1):
                    o.px(int(round(x)), int(round(y)) + e, ramp[int(np.clip(t + (1 if e < 0 else -1 if e > 0 else 0), 0, 6))])
                if i % 7 == 1 and .15 < f < .85:
                    o.px(int(round(x)), int(round(y - b - 1)), ramp[int(np.clip(t + 1, 0, 6))])
            _ring(o, ramp[1])
            c.over(o)
        return c
    return _low(kind, draw, w, h, (fx, fy), seed, ring=ramp[1], sh=.9)


MUSH = {'a': [(-6, 0, 9, 5, 4), (4, 1, 13, 7, 5), (11, 3, 6, 3.4, 2.6)], 'b': [(0, 1, 15, 8, 5.4), (-9, 3, 7, 4.2, 3), (9, 3, 5, 3.2, 2.4)], 'c': [(-8, 1, 11, 5.6, 4), (2, 3, 7, 4.4, 3.2), (8, 0, 10, 5, 4), (-2, -2, 13, 5.6, 4.2)]}

MUSH_B = {'a': [(-7, 1, 6, 7, 3), (4, 0, 8, 8.4, 3.4), (12, 3, 4, 4.4, 2)], 'b': [(-10, 2, 5, 5, 2.4), (-2, -1, 10, 7.6, 3.2), (8, 2, 6, 6.8, 2.8)], 'c': [(-3, 1, 5, 9, 3.4), (9, 2, 7, 5, 2.4), (6, -3, 11, 5.4, 2.8), (-12, 3, 3, 3.4, 1.8)]}   # flat caps on short stalks


def mushroom(kind, seed):
    """a few caps on pale stalks: (x, y, height, half width of the cap, its height)"""
    ramp = RAMP[kind]
    w, h, fx, fy = 46, 34, 22, 27

    def draw(lean):
        c = Cv(w, h)
        for (x, y, up, r, ch) in sorted((MUSH if kind == 'mushroom' else MUSH_B)['abc'[seed - 1]], key=lambda q: q[1]):
            o = Cv(w, h)
            sw = max(1, int(round(r * .34)))
            for j in range(int(up)):
                for q in range(-sw, sw + 1):
                    b = q + (1 if j == 0 and q == 0 else 0)
                    o.px(fx + x + q, fy + y - j, '#efe4cc' if b < 0 else '#d6c5a8' if b < sw else '#a08c7c')
            ty = fy + y - up
            for j in range(-int(ch) - 1, 3):
                for q in range(-int(r) - 1, int(r) + 2):
                    u, v = q / r, j / (ch if j < 0 else 2.0)
                    if u * u + v * v <= 1.0:
                        l = -.55 * u - .75 * (j / ch) - .1
                        k = int(np.clip(2.6 + 2.6 * l, 0, 6)) if j < 1 else 1
                        o.px(int(fx + x + q), int(ty + j), ramp[k] if j < 2 else '#c9b596')
            if kind == 'mushroom':                                                # typed: the pale flecks on a red cap
                for (a, b, z) in ((-.45, -.45, 1), (.15, -.7, 1), (.5, -.2, 0), (-.05, -.1, 0), (-.75, .0, 0)):
                    X, Y_ = int(round(fx + x + a * r)), int(round(ty + b * ch))
                    o.px(X, Y_, '#f6ead2')
                    if z and r > 5:
                        o.px(X + 1, Y_, '#e6d3b6')
            W.ring_out(o)
            c.over(o)
        return c
    return _low(kind, draw, w, h, (fx, fy + 2), seed, still=True)


# ---------------------------------------------------------------- rocks: solids cut by planes, seen from the game's slant, lit from the upper left
def _block(w, h, cx, base, rx, ry, rz, turn, seed, cuts=9, tilt=0.0):
    """one stone: an egg-ish solid (half sizes rx across, ry deep, rz up from the ground at screen row base) cut by planes. -> depth, face, normal (h, w)"""
    rng = np.random.default_rng(seed)
    N = [(np.cos(turn + a) * np.cos(e), np.sin(turn + a) * np.cos(e), np.sin(e)) for a, e in
         [(i * 2 * np.pi / 6 + rng.uniform(-.28, .28), rng.uniform(.02, .42)) for i in range(6)] + [(rng.uniform(0, 6.28), rng.uniform(.7, 1.05)) for _ in range(cuts - 7)]] + [(tilt, .10, 1.0)]
    N = np.array(N)
    N /= np.linalg.norm(N, axis=1)[:, None]
    D = np.array([rng.uniform(.80, .97) for _ in range(len(N) - 1)] + [rng.uniform(.74, .86)])
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    S, C = np.sin(.86), np.cos(.86)                                                # how far down the camera looks
    # a ray of the picture: screen (x, y) -> o + s * dir, in the stone's own measure
    ox, oy, oz = (xs - cx) / rx, np.zeros_like(xs), (base - ys) / C / rz
    dx, dy, dz = 0.0, C / ry, -S / rz                                              # into the picture: away (dy > 0 is up the screen) and down
    t0, t1, face = np.full((h, w), -1e9), np.full((h, w), 1e9), np.full((h, w), -1)
    ry_ = 1.0
    for i, (n, d) in enumerate(zip(np.vstack([N, [0, 0, -1]]), np.append(D, 0.0))):
        n = np.array([n[0], -n[1] * ry_, n[2]])                                    # n[1] > 0 looks toward us
        no, nd = n[0] * ox + n[1] * oy + n[2] * oz - d, n[1] * dy + n[2] * dz + n[0] * dx
        t = -no / (nd if abs(nd) > 1e-9 else 1e-9)
        if nd < 0:
            k = t > t0
            face[k], t0 = i, np.maximum(t0, t)
        else:
            t1 = np.minimum(t1, t)
    hit = (t0 < t1) & (face >= 0)
    nn = np.vstack([N, [0, 0, -1]])[face]
    return hit, np.where(hit, face, -1), nn


STONES = {   # the blocks of each, the back ones first: (x, y of its foot, half width, half depth, height, turn, seed)
    'rock_a': dict(size=(44, 34), blocks=[(-2, 0, 12, 8, 14, .8, 44), (10, 2, 5, 4, 5, .3, 7)], moss=.3),
    'rock_b': dict(size=(48, 32), blocks=[(-5, 0, 11, 8, 11, 1.1, 12), (10, 2, 6, 5, 6, .2, 5)], moss=.0),
    'rock_c': dict(size=(44, 38), blocks=[(3, -1, 11, 8, 17, .7, 21), (-9, 2, 6, 5, 7, .4, 9)], moss=.45),
    'outcrop_a': dict(size=(130, 90), blocks=[(-8, -5, 27, 17, 48, .35, 31), (25, -1, 20, 14, 29, .9, 14), (-34, 1, 14, 11, 21, .1, 8), (6, 6, 9, 7, 9, .6, 17)], moss=.35),
    'outcrop_b': dict(size=(140, 76), blocks=[(14, -6, 31, 18, 34, 1.3, 23), (-24, -2, 24, 15, 26, .5, 41), (42, 3, 12, 9, 13, .2, 6), (-46, 4, 9, 7, 9, .9, 19), (-4, 6, 8, 6, 7, .1, 27)], moss=.5),
    'outcrop_c': dict(size=(108, 96), blocks=[(10, -5, 21, 15, 58, .6, 52), (-16, -2, 20, 14, 38, 1.0, 37), (31, 2, 12, 9, 18, .4, 11), (-2, 6, 8, 6, 8, .2, 33)], moss=.25),
}


def stone(kind, seed):
    d, ramp = STONES['%s_%s' % (kind, 'abc'[seed - 1])], RAMP[kind]
    w, h = d['size'][0], d['size'][1] + 6
    fx, fy = w // 2, h - 18
    rng = np.random.default_rng(seed * 31 + len(kind))
    sun = np.array([-.52, .30, .80])                                               # from the left, a little toward us, above
    big = kind == 'outcrop'
    c = Cv(w, h)
    import yard2
    grain = yard2.field(w, h, 3, 90 + seed) * .6 + yard2.field(w, h, 9, 91 + seed) * .5
    for (x, y, rx, ry, rz, turn, sd) in d['blocks']:
        hit, face, nn = _block(w, h, fx + x, fy + y, rx, ry, rz, turn, sd, cuts=11 if big else 9)
        l = nn @ (sun / np.linalg.norm(sun))
        ys, xs = np.mgrid[0:h, 0:w]
        foot_ = np.clip((ys - (fy + y - rz * .35)) / (rz * .5), 0, 1)
        t = 1.75 + 4.3 * l - .9 * foot_ + grain * (.75 if big else .55)
        k = np.clip(t, 0, 6).astype(int)
        o = Cv(w, h)
        for q in range(7):
            o.on(hit & (k == q), ramp[q])
        fu, fl = np.roll(face, 1, 0), np.roll(face, 1, 1)
        arris = hit & (((fu != face) & (fu >= 0)) | ((fl != face) & (fl >= 0)))      # where two faces meet: a worn bright edge, broken here and there
        br = arris & (l > .15) & (grain > -.35)
        for q in range(7):
            o.on(br & (k == q), ramp[min(6, q + 1)])
        dk = arris & (l <= .15) & (grain > -.1)
        for q in range(7):
            o.on(dk & (k == q), ramp[max(0, q - 1)])
        for _ in range(3 if big else 1):                                           # cracks: a dark line down a face with a light lip on its right
            yy, xx = np.nonzero(ndi.binary_erosion(hit, iterations=4 if big else 3))
            if len(yy) == 0:
                continue
            i = int(rng.integers(0, len(yy)))
            X, Y_, dr = xx[i], yy[i], rng.choice((-1, 1))
            for s_ in range(int(rng.integers(5, 13)) if big else 4):
                if 0 <= Y_ < h and 0 <= X < w - 1 and hit[Y_, X]:
                    o.px(int(X), int(Y_), ramp[max(0, k[Y_, X] - 2)])
                    if hit[Y_, X + 1] and l[Y_, X] > 0:
                        o.px(int(X) + 1, int(Y_), ramp[min(6, k[Y_, X] + 1)])
                Y_ += 1
                X += dr * int(rng.random() < .45)
        if d['moss']:                                                              # moss on what looks up, thickest on the side away from the sun
            up = hit & (nn[..., 2] > .55) & (grain + .35 * (xs - fx - x) / rx > .55 - d['moss'] * 1.1)
            up = ndi.binary_opening(up)
            for q in range(4):
                o.on(up & (np.clip((t - 1.6) * .75, 0, 3).astype(int) == q), MOSS[q])
        W.ring_out(o)
        near_ = ndi.binary_dilation(o.m, iterations=2) & c.m & ~o.m                   # the shade a stone lays on the one behind it
        for q in range(6, 0, -1):
            c.on(near_ & (c.a[..., :3] == np.array(Y.rgb(ramp[q]))).all(-1), ramp[max(0, q - 2)])
        c.over(o)
    X4.keep_one(c)
    G = ((w + 56, 48), (w // 2, 26)) if big else (LSIZE, LFOOT)
    a = c.a
    return _low(kind, lambda lean: _asis(a), w, h, (fx, fy + max(b[1] for b in d['blocks']) - 1), seed, still=True, flat=.30, ground=G, throw=.62, glow=.07)


def _asis(a):
    c = Cv(a.shape[1], a.shape[0])
    c.a = a.copy()
    return c


KINDS.update(fern=fern, fern_green=fern, reeds=reeds, tgrass=grass_tuft, tgold=grass_tuft, weeds=weeds, mushroom=mushroom, mushroom_brown=mushroom, rock=stone, outcrop=stone)


# ================================================================ the fields in October: corn standing dry, broken stubble, ripe barley; the willow; a snag
RAMP.update({
    'corn': ['#3a3528', '#57502f', '#7a7139', '#9d9048', '#bba95c', '#d3c37b', '#e8dca6'],
    'cornstub': ['#3b2f28', '#5c4730', '#80663a', '#a08349', '#bb9f60', '#d2ba80', '#e6d5a8'],
    'barley': ['#54432c', '#785e33', '#9c7d3d', '#bc9a4c', '#d4b565', '#e6cd88', '#f3e4b2'],
    'willow': ['#26302f', '#374637', '#50603c', '#717c43', '#949a51', '#b4b567', '#d2cd8a'],
})
CORN = {   # the leaves: (height up the stalk, reach, how far it falls, tone); tassel; cob = (height, side)
    'a': dict(up=60, lean=2, leaves=[(10, -13, 4, 1.6), (17, 14, 6, 2.0), (25, -16, 5, 2.6), (32, 15, 7, 2.8), (40, -14, 5, 3.4), (47, 12, 4, 3.4)], cob=[(30, 1)]),
    'b': dict(up=66, lean=-3, leaves=[(9, 12, 5, 1.6), (18, -15, 7, 2.2), (27, 15, 6, 2.4), (36, -16, 6, 3.0), (44, 13, 6, 3.2), (52, -11, 3, 3.6)], cob=[(34, -1), (25, 1)]),
    'c': dict(up=53, lean=4, leaves=[(8, 13, 4, 1.8), (15, -14, 8, 2.0), (23, 16, 8, 2.6), (30, -15, 4, 3.0), (38, 14, 5, 3.4)], cob=[(24, -1)]),
}
STUB = {'a': [(-3, 22, 7, 5), (4, 13, 0, 0)], 'b': [(0, 27, -9, 6), (6, 9, 0, 0)], 'c': [(-4, 11, 0, 0), (2, 18, 8, 7), (7, 8, 0, 0)]}


def _leaf(c, x, y, dx, fall, ramp, t, le=0.0, wide=1.6):
    """a long corn leaf: up out of the stalk, over, its tip hanging; its rib light, its underside dark"""
    o = Cv(c.w, c.h)
    q = curve([(x, y, 1), (x + dx * .45, y - 7, 1), (x + dx * .85, y - 5 + fall * .4, 1), (x + dx * 1.05 + le, y + fall, 1)], 12)
    n = len(q) - 1
    for i, (a, b, _) in enumerate(q):
        f = i / n
        r = wide * np.sin(np.pi * min(1, f * .8 + .2)) ** .8
        for e in range(-int(round(r * .5)), int(round(r)) + 1):
            k = t + (1.2 if e < 0 or r < .6 else .4 if e == 0 else -1.0) - (.8 if f < .15 else 0) + (.6 if .3 < f < .7 else 0)
            o.px(int(round(a)), int(round(b)) + e, ramp[int(np.clip(k, 0, 6))])
    _ring(o, ramp[0])
    c.over(o)


def _stalk(c, pts, ramp, w=2):
    q = curve([(x, y, 1) for x, y in pts], 20)
    o = Cv(c.w, c.h)
    for i, (x, y, _) in enumerate(q):
        node = int(round(pts[0][1] - y)) % 9 == 4
        for e in range(w):
            o.px(int(round(x)) + e, int(round(y)), ramp[(5 if e == 0 else 3) - (2 if node else 0)])
    _ring(o, ramp[0])
    c.over(o)


def corn(kind, seed):
    d, ramp = CORN['abc'[seed - 1]], RAMP[kind]
    w, h, fx, fy = 56, 88, 28, 82
    at = lambda up: (fx + d['lean'] * (up / d['up']) ** 2, fy - up)

    def draw(lean):
        c = Cv(w, h)
        le = lambda i: (0, 1.3, 0)[lean] if i % 2 == 0 else (0, 0, 1.3)[lean]
        L = list(enumerate(d['leaves']))
        for i, (up, dx, fall, t) in L[::2]:
            _leaf(c, *at(up), dx, fall, ramp, t - .6, le(i))
        _stalk(c, [(fx, fy), at(d['up'] * .5), at(d['up'] - 6)], ramp)
        X, Y_ = at(d['up'] - 6)
        o = Cv(w, h)
        for (dx, up) in ((-6, 7), (-3, 11), (0, 13), (4, 11), (7, 6), (2, 8)):        # the tassel
            blade(o, [(X, Y_ + 2), (X + dx * .4, Y_ - up * .7), (X + dx, Y_ - up)], ramp, 2, 5.4, 0, le(1))
        c.over(o)
        for i, (up, dx, fall, t) in L[1::2]:
            _leaf(c, *at(up), dx, fall, ramp, t, le(i))
        for (up, sd) in d['cob']:                                                  # typed: a cob half out of its husk
            x, y = at(up)
            o = Cv(w, h)
            for j, row in enumerate(('..yY..', '.yYYo.', '.YyYo.', '.yYoo.', 'hYyYoh', 'hhYohd', 'hHhhdd', '.Hhhd.', '.hhdd.', '..hd..')):
                for q, ch in enumerate(row):
                    if ch != '.':
                        o.px(int(round(x)) + (q - 1 if sd > 0 else 2 - q - 2) + sd * 2 + (j < 5) * sd, int(round(y)) + j - 9,
                             {'y': '#f0cf6a', 'Y': '#dda940', 'o': '#b27a30', 'h': ramp[4], 'H': ramp[6], 'd': ramp[2]}[ch])
            _ring(o, ramp[0])
            c.over(o)
        return c
    return _low(kind, draw, w, h, (fx, fy), seed, sh=.8, glow=.20, flat=.20, throw=.34, ground=((84, 30), (32, 12)))


def cornstub(kind, seed):
    """what the reaper left: cut stalks, one broken over with its leaves hanging"""
    ramp = RAMP[kind]
    w, h, fx, fy = 44, 44, 22, 38

    def draw(lean):
        c = Cv(w, h)
        for (x, up, dx, fall) in STUB['abc'[seed - 1]]:
            if dx:
                _stalk(c, [(fx + x, fy), (fx + x + .5, fy - up * .6), (fx + x + 1, fy - up)], ramp)
                _stalk(c, [(fx + x + 1, fy - up), (fx + x + dx * .6, fy - up + 1), (fx + x + dx, fy - up + fall)], ramp, 1)
                _leaf(c, fx + x + 1, fy - up * .5, -dx * 1.1, 6, ramp, 1.8, (0, 1, 0)[lean], 1.3)
                _leaf(c, fx + x + 1, fy - up * .8, dx * 1.3, 8, ramp, 2.6, (0, 0, 1)[lean], 1.3)
            else:
                _stalk(c, [(fx + x, fy + 1), (fx + x, fy - up * .5), (fx + x + .5, fy - up)], ramp)
                for q in (0, 1):
                    c.px(int(fx + x + .5) + q, int(fy - up), '#eadcb0')
        return c
    return _low(kind, draw, w, h, (fx, fy), seed, sh=.8, glow=.20)


def barley(kind, seed):
    ramp, rng = RAMP[kind], np.random.default_rng(910 + seed * 17)
    w, h, fx, fy = 56, 62, 28, 56
    n = (21, 23, 18)[seed - 1]
    B = []
    for i in range(n):
        u = (i + rng.uniform(.2, .8)) / n * 2 - 1
        B.append((u * 11, u * 5 + rng.uniform(-1, 2), (43, 37, 47)[seed - 1] * (1 - .25 * u * u) * rng.uniform(.74, 1.04), rng.uniform(0, 1.3)))
    B.sort(key=lambda b: -b[2])

    def draw(lean):
        c = Cv(w, h)
        for i, (x, dx, up, t) in enumerate(B):
            y = fy - int(round(3 * (x / 11) ** 2)) - i % 2
            le = (0, 1.5, 0)[lean] if x < 0 else (0, 0, 1.5)[lean]
            tip = (fx + x + dx, y - up)
            blade(c, [(fx + x, y), (fx + x + dx * .3, y - up * .55), tip], ramp, .4 + t, 3.2 + t, .7 if i % 3 == 0 else 0, le)
            s = 1 if dx > -1 else -1                                                # the ear nods over, two rows of grain, its beard past it
            X, Y_ = tip[0] + le, tip[1]
            for j, row in enumerate(('6.', '65', '53', '64', '53', '42')):          # typed: the grains two and two, the ear bent over at its neck
                for q, ch in enumerate(row):
                    if ch != '.':
                        c.px(int(round(X + s * (j * .5 + q))), int(round(Y_ - 2 + j)), ramp[int(ch)])
            for q in range(3):                                                      # its beard
                c.px(int(round(X + s * (3.6 + q * .5))), int(round(Y_ + 4 + q)), ramp[5 - q])
                c.px(int(round(X + s * (2.4 + q * .8))), int(round(Y_ - 1 - q * .3)), ramp[4])
        return c
    return _low(kind, draw, w, h, (fx, fy), seed, sh=.7, glow=.16, flat=.20, throw=.34, ground=((84, 30), (30, 12)))


# a willow: a leaning bole, limbs that rise and fall over, and curtains of thin leaves nearly to the ground
WILLOWS = {
    'a': dict(size=(210, 210), c=(2, 108), bole=[(0, 0, 11.5), (-3, 18, 9.2), (-6, 40, 8.0), (-2, 58, 6.8)], limbs=[(42, -46, 18, 4.4, .7), (52, -14, 42, 4.6, .4), (54, 26, 34, 4.8, .5), (46, 54, 8, 4.0, .8)],
              hang=[(-62, 4, 13, 46), (-40, 24, 17, 52), (-17, 42, 18, 44), (10, 46, 19, 40), (35, 32, 18, 54), (58, 12, 14, 58), (-28, 12, 13, 34), (22, 14, 13, 30)], roots=[(-24, 1, 5.0), (22, 0, 5.0), (-8, 6, 4.2), (10, 6, 4.0)]),
    'b': dict(size=(214, 194), c=(10, 98), bole=[(0, 0, 11.0), (4, 16, 9.0), (12, 38, 7.8), (12, 52, 6.6)], limbs=[(38, -50, 16, 4.4, .7), (48, -18, 36, 4.4, .4), (48, 22, 38, 4.6, .4), (40, 50, 14, 4.4, .6)],
              hang=[(-66, 0, 12, 40), (-46, 20, 17, 56), (-22, 36, 18, 46), (6, 42, 18, 34), (32, 34, 18, 46), (54, 16, 15, 50), (-4, 14, 13, 26)], roots=[(-22, 0, 5.0), (24, 1, 5.0), (8, 6, 4.2), (-10, 5, 4.0)]),
    'c': dict(size=(188, 216), c=(-4, 114), bole=[(0, 0, 10.6), (-2, 20, 8.6), (2, 42, 7.4), (-2, 62, 6.2)], limbs=[(46, -40, 14, 4.2, .6), (56, -16, 40, 4.2, .3), (58, 18, 38, 4.4, .4), (48, 42, 12, 4.0, .7)],
              hang=[(-52, 6, 13, 58), (-32, 30, 16, 48), (-10, 46, 17, 40), (14, 44, 17, 48), (36, 26, 16, 62), (52, 6, 11, 46), (-20, 14, 12, 36), (20, 12, 12, 28)], roots=[(-21, 0, 4.8), (20, 1, 4.8), (4, 6, 4.0), (-9, 5, 3.6)]),
}


def willow(kind, seed):
    name = 'abc'[seed - 1]
    d, ramp = WILLOWS[name], RAMP[kind]
    w, h = d['size']
    fx, fy = w // 2, h - 16
    sd = 840 + seed * 19
    rng = np.random.default_rng(sd)
    cx, cy = fx + d['c'][0], fy - d['c'][1]
    bole = [(fx + x, fy - max(up, d['bole'][0][2] * .8), r) for (x, up, r) in d['bole']]
    limbs = [limb_from(bole, fy, up, (cx + ex, cy - ey), r, bow) for (up, ex, ey, r, bow) in d['limbs']]
    rts = roots(fx, fy, d['bole'][0][2], d['roots'])
    wd = timber(w, h, [bole] + limbs + rts, BARKG, sd, sink=[0] + [1.0] * len(limbs) + [1.2] * len(rts), cleft=1.5)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    own, U, V, l, P = np.full((h, w), -1), np.zeros((h, w)), np.zeros((h, w)), np.zeros((h, w)), []
    order = sorted(range(len(d['hang'])), key=lambda q: -d['hang'][q][1] + d['hang'][q][3] * -.0)
    n = 0
    for q in order:                                                                # each curtain is a few strands wide, every strand with its own length
        x, y, rx, ln = d['hang'][q]
        k = max(2, int(round(rx / 4.6)))
        for i in rng.permutation(k):
            u = (i + .5) / k * 2 - 1
            X, top = cx + x + u * rx * .9, cy - y - 9 * np.sqrt(max(0, 1 - u * u)) + 4
            L_ = (d['c'][1] - 14 + y) * (.36 + .50 * min(1, abs(x) / 62.) ** .8) * rng.uniform(.74, 1.06) * (.80 + ln / 240.)   # the outer ones nearly to the ground
            sway = rng.uniform(-3, 3) + (x / 60.) * 5
            v = (ys - top) / L_
            mid = X + sway * np.clip(v, 0, 1) ** 1.6
            r = rx / k * 1.22 * np.clip(1.15 - .55 * np.clip(v, 0, 1) ** 2, 0, 2) * np.sqrt(np.clip(np.where(v < .12, (v + .02) / .14, 1), 0, 1)) * (1 + .10 * np.sin(ys * .9 + i * 2 + q))
            inn = (v > 0) & (v < 1) & (np.abs(xs - mid) < r * np.where(v > .85, (1 - v) / .15 + .1, 1))
            uu = (xs - mid) / np.maximum(r, .1)
            own[inn], U[inn], V[inn] = n, uu[inn], (v[inn] * 2 - 1)
            depth = .30 if y > 25 else 0
            l[inn] = (.44 - .80 * v - .55 * uu + .34 * np.clip(y / 40., -.3, 1) - .05 - .22 * (x / 60.) + .10 * np.sin(ys * .35 + n))[inn] * .72
            P.append((X, top + L_ * .4))
            n += 1
    m = own >= 0
    P = np.array(P)
    way = (U * .30, np.full((h, w), 1.0))
    cr = leafing(w, h, m, own, l, U, V, P, ramp, rng, way=way, mid=2.8, gain=2.9, step=3.0, near=1.2, inner=.05, size=('dash', 'mid'), tip=(-.4, 2.2), droop=.8, least=14, one=False)
    out = finish(kind, wd, cr, BARKG, (fx, fy + 3), sd, n=10)
    X = Cv(w, h)
    for q in ('img', 'wind', 'wind2'):
        X.a = out[q].copy()
        X4.keep_one(X)
        out[q] = X.a.copy()
    return out


# a snag: a dead bole standing with its top gone (the great dead oak's own machinery, no limbs left but stubs)
DEADS.update({
    'snag_a': dict(size=(100, 150), bole=[(0, 6, 9.6), (1, 18, 7.8), (-3, 48, 7.0), (0, 80, 6.4), (3, 104, 5.8)], limbs=[[(-2, 62, 3.4), (-15, 74, 2.8), (-19, 84, 2.2)], [(1, 84, 3.0), (13, 90, 2.4), (22, 100, 1.4)]],
                   snap=[0], top=True, hollow=(-1, 70, 2.8, 4.6), scar=(4, 100, 30), roots=[(-19, 0, 4.4), (17, 1, 4.2), (4, 6, 3.6)], twig=(12, 1)),
    'snag_b': dict(size=(104, 122), bole=[(0, 6, 10.4), (-1, 16, 8.6), (4, 42, 7.8), (12, 74, 7.0)], limbs=[[(5, 46, 3.6), (19, 54, 3.0), (26, 53, 2.4)], [(8, 60, 2.6), (-6, 70, 2.0), (-13, 82, 1.2)]],
                   snap=[0], top=True, hollow=(4, 34, 3.2, 5.0), scar=(-3, 70, 16), roots=[(-20, 0, 4.6), (18, 0, 4.4), (-5, 6, 3.8)], twig=(12, 1)),
    'snag_c': dict(size=(96, 172), bole=[(0, 6, 8.8), (-2, 20, 7.2), (1, 56, 6.4), (-4, 92, 5.6), (-6, 124, 4.8)], limbs=[[(0, 50, 3.0), (12, 58, 2.4), (18, 57, 1.9)], [(-3, 86, 2.8), (-16, 94, 2.2), (-22, 108, 1.3)], [(-5, 104, 2.6), (8, 112, 1.9), (12, 124, 1.1)]],
                   snap=[0], top=True, hollow=(-1, 40, 2.6, 4.4), scar=(3, 118, 60), roots=[(-17, 1, 4.0), (16, 0, 4.0), (4, 5, 3.4)], twig=(12, 1)),
})
RAMP['snag'] = RAMP['deadoak']
KINDS.update(corn=corn, cornstub=cornstub, barley=barley, willow=willow, snag=deadoak)
LOGS['willow'] = dict(LOGS['maple'], roots=[(-18, 0, 3.8), (17, 1, 3.8), (4, 6, 3.0), (-8, 6, 2.8)], bark=BARKG)


# ================================================================ the player's own crops: nine kinds, four pictures each (seedling, young, nearly, ripe), a tile wide
CROPW = {'leaf': ['#1f3329', '#2d4b34', '#416a3c', '#5c8a45', '#80a853', '#a7c36c', '#cbd98f'], 'blue': ['#22363d', '#30525a', '#46746f', '#659585', '#8bb39d', '#b2ceb6', '#d8e6d2'],
         'late': ['#3b3526', '#58502d', '#7c7034', '#9e9040', '#bcaa55', '#d3c278', '#e6dba2'], 'post': ['#3a2a26', '#5a4030', '#7d5b3e', '#a07a52', '#c09c70']}
CROPS = ('turnip', 'carrot', 'potato', 'cabbage', 'pumpkin', 'barley', 'corn', 'hops', 'grapes')


def _broad(c, pts, wd, ramp, t, seed=0, jag=.0, le=0.0):
    """one broad leaf along a curve, wd px half wide at its middle: lit above its rib, dark below, the rib pale, its own dark edge"""
    o = Cv(c.w, c.h)
    q = curve([(x + le * (i / (len(pts) - 1)) ** 1.5, y, 1) for i, (x, y) in enumerate(pts)], 12)
    n = len(q) - 1
    for i, (x, y, _) in enumerate(q):
        f = i / n
        a, b = q[max(0, i - 1)][:2], q[min(n, i + 1)][:2]
        d = np.hypot(b[0] - a[0], b[1] - a[1]) + 1e-6
        nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        if ny > 0:
            nx, ny = -nx, -ny                                                      # the side that looks up
        r = wd * np.sin(np.pi * np.clip(f * .82 + .14, 0, 1)) ** .7 * (1 + jag * (1 if (i + seed) % 4 < 2 else -.6))
        for e in np.arange(-r, r + .01, .5):
            k = t + (1.0 if e > .4 else -1.0 if e < -.4 else 0) - (.9 if f < .2 else 0)
            o.px(int(round(x + nx * e)), int(round(y + ny * e)), ramp[int(np.clip(k, 0, 6))])
    for i, (x, y, _) in enumerate(q[1:-1]):
        o.px(int(round(x)), int(round(y)), ramp[int(np.clip(t + 1.6, 0, 6))])
    _ring(o, ramp[0])
    c.over(o)


def _typed(c, x, y, rows, pal):
    for j, r in enumerate(rows):
        for q, ch in enumerate(r):
            if ch != '.':
                c.px(int(round(x)) + q, int(round(y)) + j, pal[ch])


def _sprout(c, fx, fy, ramp, s=1.0, le=0.0):
    for q in (0, 1, 2, 3):
        c.px(fx, fy - q, ramp[2 if q < 2 else 4])
    _broad(c, [(fx, fy - 4), (fx - 3 * s, fy - 7 * s), (fx - 6 * s, fy - 6 * s)], 1.7 * s, ramp, 3.4, le=le)
    _broad(c, [(fx, fy - 4), (fx + 3 * s, fy - 8 * s), (fx + 6 * s, fy - 8 * s)], 1.7 * s, ramp, 4.0, le=le)


# rosettes: the leaves of each stage, back ones first: (dx, dy of the tip, half width, tone)
ROSE = {
    'turnip': {1: [(-8, -9, 1.9, 3), (8, -10, 1.9, 3.2), (-2, -13, 2.0, 3.6), (3, -6, 1.7, 4)], 2: [(-5, -18, 2.3, 2.6), (6, -17, 2.3, 2.8), (-12, -12, 2.3, 3.2), (12, -11, 2.3, 3.2), (0, -14, 2.3, 4)],
               3: [(-6, -22, 2.6, 2.4), (6, -23, 2.6, 2.6), (-13, -15, 2.6, 3), (13, -16, 2.6, 3), (-3, -17, 2.5, 3.8), (5, -13, 2.4, 4.2)]},
    'potato': {1: [(-9, -7, 2.3, 2.8), (9, -8, 2.3, 3), (0, -13, 2.4, 3.4), (-4, -5, 2.0, 4), (5, -4, 2.0, 4)], 2: [(-12, -12, 2.8, 2.4), (12, -13, 2.8, 2.6), (-4, -19, 2.8, 2.8), (6, -18, 2.6, 3), (-13, -4, 2.6, 3.4), (13, -4, 2.6, 3.4), (-5, -8, 2.6, 4), (5, -8, 2.6, 4.2)],
               3: [(-12, -9, 2.6, 2.6), (12, -10, 2.6, 2.8), (-3, -15, 2.6, 3), (7, -14, 2.4, 3.2), (-14, -2, 2.4, 3.4), (14, -2, 2.4, 3.6), (-4, -7, 2.4, 4)]},
    'cabbage': {1: [(-9, -6, 3.0, 2.8), (9, -7, 3.0, 3), (0, -12, 3.0, 3.4), (0, -3, 2.4, 4.2)], 2: [(-7, -15, 3.6, 2.4), (8, -15, 3.6, 2.6), (-13, -7, 3.6, 3), (13, -7, 3.6, 3), (-6, -1, 3.2, 3.8), (7, -1, 3.2, 3.8)],
                3: [(-8, -19, 4.2, 2.2), (9, -19, 4.2, 2.4), (-15, -10, 4.2, 2.8), (15, -10, 4.2, 2.8), (-11, -1, 3.8, 3.6), (11, -1, 3.8, 3.6)]},
}


def _ball(c, x, y, rx, ry, ramp, ribs=0, lift=0.0):
    """a round thing lit from the upper left: a root, a head, a pumpkin with its ribs"""
    o = Cv(c.w, c.h)
    for j in range(-int(ry) - 1, int(ry) + 2):
        for q in range(-int(rx) - 1, int(rx) + 2):
            u, v = q / rx, j / ry
            if u * u + v * v <= 1.0:
                nz = np.sqrt(1 - u * u - v * v)
                k = 2.6 + 2.9 * (-.52 * u - .62 * v + .45 * nz - .12) + lift
                if ribs:
                    s = np.arcsin(np.clip(u / np.sqrt(max(.02, 1 - v * v * .82)), -1, 1)) / np.pi * ribs + .5
                    k += -1.3 * (abs(s - round(s)) < .13) + .35 * (abs(s - np.floor(s) - .45) < .16)
                o.px(int(round(x + q)), int(round(y + j)), ramp[int(np.clip(k, 0, len(ramp) - 1))])
    W.ring_out(o)
    c.over(o)


PUMPK = {2: ['#26352a', '#384b2f', '#526536', '#71813f', '#929a4e', '#b2b466', '#cfcb88'], 3: ['#5a2320', '#8a3522', '#b84e24', '#d96e2c', '#ea9040', '#f3b25e', '#f9d48e']}
ROOT = {'turnip': ['#4c2a45', '#74405f', '#a0587c', '#c78aa0', '#e3c0c2', '#f1e2d8', '#faf3e6'], 'carrot': ['#6b2a1e', '#a5431f', '#cf6526', '#e88738', '#f3a857', '#f8c681', '#fbdfae']}


def crop(name, stage, lean=0):
    w, h, fx, fy = 52, 78, 26, 70
    c = Cv(w, h)
    L = CROPW['blue' if name == 'cabbage' else 'late' if (name, stage) in (('potato', 3),) else 'leaf']
    le = lambda i: (0, 1.2, 0)[lean] if i % 2 == 0 else (0, 0, 1.2)[lean]
    G = CROPW['leaf']
    if stage == 0 and name not in ('corn', 'barley'):
        _sprout(c, fx, fy, L, 1.15 if name == 'pumpkin' else 1.0 if name != 'carrot' else .8, le(0))
    elif name in ('turnip', 'potato', 'cabbage'):
        top = fy - (4 if (name, stage) == ('turnip', 3) else 1)
        for i, (dx, dy, r, t) in enumerate(ROSE[name][stage]):
            _broad(c, [(fx + dx * .1, top), (fx + dx * .55, top + dy * .75 - 1), (fx + dx, top + dy)], r, L, t, i, jag=.22 if name == 'turnip' else .10, le=le(i))
        if name == 'turnip' and stage > 1:
            r = (4.4, 6.2)[stage - 2]
            _ball(c, fx, fy - 1, r, r * .78, ROOT['turnip'][::1], lift=-.6)
            for q in range(-int(r) + 1, int(r)):
                if stage == 3:
                    c.px(fx + q, fy + 2 if abs(q) < r * .6 else fy + 1, '#f1e2d8' if q < 1 else '#cdb7b4')
        if name == 'potato' and stage == 2:                                        # typed: its flowers, white with a yellow eye
            for (x, y) in ((-6, -20), (4, -21), (11, -14)):
                _typed(c, fx + x, fy + y, ('.w.', 'wyw', '.v.'), {'w': '#f2ecf0', 'y': '#e9c050', 'v': '#c9b6d2'})
        if name == 'potato' and stage == 3:
            for (x, y, r) in ((-8, 0, 3.4), (6, 1, 4.0), (0, 2, 3.0)):
                _ball(c, fx + x, fy + y, r, r * .74, ['#4a3226', '#6d4b33', '#927047', '#b3905f', '#cdae7c', '#e0c99c', '#eedfbd'])
        if name == 'cabbage' and stage > 1:
            r = (5.0, 8.2)[stage - 2]
            _ball(c, fx, fy - (7, 9)[stage - 2], r, r * .84, ['#466a58', '#5f8a68', '#7fa87a', '#a2c190', '#c3d7a8', '#dce8c2', '#eef3da'])
            y0 = fy - (7, 9)[stage - 2]
            for s, a in ((-1, .9), (1, 1.0), (-1, .35)):                              # the veins of the leaf that wraps it
                blade(c, [(fx + 1, y0 + r * .7), (fx + s * r * .35 * a, y0), (fx + s * r * .62 * a, y0 - r * .5)], ['#eef3da'] * 2, 0, 1)
    elif name == 'carrot':
        n = (0, 5, 7, 9)[stage]
        H = (0, 13, 20, 25)[stage]
        for i in range(n):
            u = (i + .5) / n * 2 - 1
            up = H * (1 - .38 * u * u) * (1 if i % 2 else .88)
            q = curve([(fx + u, fy - 2, 1), (fx + u * 5, fy - up * .6, 1), (fx + u * (6 + H * .42) + le(i), fy - up, 1)], 9)
            for j, (x, y, _) in enumerate(q):
                f = j / (len(q) - 1)
                c.px(int(round(x)), int(round(y)), G[3])
                if f > .28 and j % 2 == 0:
                    r = 3.2 * np.sin(np.pi * min(1, .25 + f * .75)) + .6
                    for s in (-1, 1):
                        for e in np.arange(.8, r, .8):
                            c.px(int(round(x + s * e)), int(round(y - e * .7 + (1 if s > 0 else 0))), G[int(np.clip(3.2 + (1.3 if s < 0 else -.5) + f, 0, 6))])
        _ring(c, G[0])
        if stage > 1:
            _ball(c, fx, fy - 1, (3.0, 4.0)[stage - 2], (2.4, 3.2)[stage - 2], ROOT['carrot'])
    elif name == 'pumpkin':
        P_ = {1: [(-13, -5, 3.6, 2.8), (12, -7, 3.8, 3), (-3, -12, 4.0, 3.2), (4, -3, 3.2, 4)], 2: [(-15, -8, 3.8, 2.8), (13, -12, 3.8, 2.8), (-6, -14, 4.0, 3.2), (-14, 0, 3.2, 3.8)], 3: [(-16, -10, 3.8, 2.6), (15, -12, 3.6, 2.6), (-7, -18, 3.8, 2.8), (-16, 1, 3.2, 3.6)]}[stage]
        for i, (dx, dy, r, t) in enumerate(P_):
            _broad(c, [(fx + dx * .1, fy - 1), (fx + dx * .5, fy + dy * .9 - 3), (fx + dx, fy + dy)], r, G, t, i, jag=.16, le=le(i))
        if stage == 1:
            _typed(c, fx + 8, fy - 5, ('.y.y.', 'yYYy.', '.YOYy', '..yg.'), {'y': '#f4cf5e', 'Y': '#e9a93a', 'O': '#b8702a', 'g': G[3]})
        else:
            rx, ry = ((7.4, 5.6), (11.4, 9.0))[stage - 2]
            y0 = fy - ry + 2
            _ball(c, fx + 3, y0, rx, ry, PUMPK[stage], ribs=7)
            _typed(c, fx + 2, y0 - ry - 3, ('.sS.', '.sd.', 'ssd.', 'sSdd'), {'s': '#7f8a4a', 'S': '#a3a860', 'd': '#4b5632'})
    elif name == 'barley':
        ramp = [G, G, ['#33452c', '#486032', '#64803c', '#87a04c', '#a9ba64', '#c8cf86', '#e2e2ac'], RAMP['barley']][stage]
        n, up = (5, 11, 15, 16)[stage], (7, 15, 40, 43)[stage]
        rng = np.random.default_rng(60 + stage)
        for i in range(n):
            u = (i + .5) / n * 2 - 1
            hgt, x = up * rng.uniform(.74, 1.05) * (1 - .22 * u * u), fx + u * (3, 6, 9, 9)[stage]
            tip = (x + u * (3, 6, 5, 5)[stage] + rng.uniform(-1, 1), fy - hgt)
            blade(c, [(x, fy - int(2 * u * u)), (x + u, fy - hgt * .55), tip], ramp, 1.2 + rng.uniform(0, 1), 4.2 + rng.uniform(0, 1), .7 if i % 3 == 0 else 0, le(i))
            if stage > 1:
                s = 1 if u > -.1 else -1
                for j, row in enumerate(('6.', '65', '53', '64', '53', '42')):
                    for q, ch in enumerate(row):
                        if ch != '.':
                            c.px(int(round(tip[0] + le(i) + s * (j * (.5 if stage == 3 else .15) + q))), int(round(tip[1] - (2 if stage == 3 else 4) + j)), ramp[int(ch)])
                for q in range(4):
                    c.px(int(round(tip[0] + le(i) + s * (1 + q * .4))), int(round(tip[1] - (3 if stage == 3 else 5) - q * .8)), ramp[5])
        if stage < 2:
            _ring(c, ramp[0])
    elif name == 'corn':
        g = ['#26352a', '#38512f', '#527339', '#739348', '#98af5c', '#bcc97d', '#dce0aa']
        stage = min(stage, 2)
        up, n = (20, 40, 58)[stage], (4, 6, 7)[stage]
        A = [(i, (.16 + .72 * i / n) * up, (1 if i % 2 else -1) * (9 + (1 - abs(i / n - .45)) * 5)) for i in range(n)]
        for (i, a, dx) in A[::2]:
            _leaf(c, fx, fy - a, dx, 4 + (i % 3), g, 1.8 + i * .2, le(i), 1.9)
        _stalk(c, [(fx, fy), (fx + .5, fy - up * .5), (fx, fy - up * .92)], g)
        for (i, a, dx) in A[1::2]:
            _leaf(c, fx + 1, fy - a, dx, 4 + (i % 3), g, 2.4 + i * .2, le(i), 1.9)
        if stage == 0:
            _leaf(c, fx, fy - up * .9, 6, -2, g, 4, le(0), 1.6)
        if stage > 0:
            for (dx, u_) in ((-5, 5), (-2, 9), (1, 10), (4, 8), (6, 4))[:5 if stage == 2 else 3]:
                blade(c, [(fx, fy - up * .9), (fx + dx * .4, fy - up * .9 - u_ * .7), (fx + dx + le(1), fy - up * .9 - u_)], RAMP['corn'], 3, 5.6)
        if stage == 2:
            for (a, s) in ((30, 1), (22, -1)):
                rows = ('..rr..', '..yY..', '.yYYo.', '.YyYo.', 'hyYoo.', 'hYyYoh', 'hhYohd', 'hHhhdd', '.Hhhd.', '.hhdd.', '..hd..')
                o = Cv(w, h)
                _typed(o, fx + (2 if s > 0 else -6), fy - a - 10, [r[::s] for r in rows], {'r': '#a85a38', 'y': '#f3d673', 'Y': '#e2b248', 'o': '#b98434', 'h': g[4], 'H': g[6], 'd': g[2]})
                _ring(o, g[0])
                c.over(o)
    elif name in ('hops', 'grapes'):
        post, tall = CROPW['post'], (0, 30, 56, 58)[stage] if name == 'hops' else (0, 24, 38, 38)[stage]
        o = Cv(w, h)
        for y in range(tall):
            for q in range(3 if name == 'grapes' else 2):
                o.px(fx - 1 + q, fy - y, post[(3, 2, 1)[q] if (y * 7) % 11 else 1])
        if name == 'grapes' and stage > 1:                                         # the arm the vine lies on
            for x in range(-15, 16):
                for q in range(2):
                    o.px(fx + x, fy - tall + 3 + q, post[3 - 2 * q])
        _ring(o, post[0])
        c.over(o)
        rng = np.random.default_rng(5 + stage + len(name))
        if name == 'hops':
            for y in range(2, tall - 2):                                           # the bine winds up the pole, sunwise
                s = np.sin(y * .42)
                if np.cos(y * .42) > -.2:
                    c.px(int(round(fx + s * 2.6)), fy - y, G[4 if s < 0 else 2])
            for i, a in enumerate(np.arange(5, tall - 1, 5.2 if stage > 1 else 6)):
                s = 1 if i % 2 else -1
                r = (0, 7, 11, 12)[stage] * (1 - .35 * a / 60) * rng.uniform(.8, 1.1)
                _broad(c, [(fx, fy - a), (fx + s * r * .6, fy - a - 3), (fx + s * r, fy - a + 1)], 2.9, G, 2.6 + (i % 3) * .5, i, jag=.35, le=le(i))
                if stage == 3 and i > 0:                                           # typed: the cones, scales one over the other
                    _typed(c, fx + s * r * .55 - 2, fy - a + 2, ('.hh.', 'hlhd', 'lhdh', 'hldd', '.hd.', '..d.'), {'h': '#b9c56a', 'l': '#e0e39c', 'd': '#7c8c40'})
        else:
            if stage == 1:
                for i, (a, s, r) in enumerate(((22, 1, 10), (16, -1, 9), (8, -1, 6), (11, 1, 7))):
                    _broad(c, [(fx, fy - a), (fx + s * r * .6, fy - a - 3), (fx + s * r, fy - a)], 3.4, G, 3 + (i % 2) * .6, i, jag=.35, le=le(i))
            else:
                if stage == 3:                                                     # the bunches hang under the arm
                    for (x, d) in ((-11, 0), (-4, 2), (6, 1), (12, -1)):
                        o = Cv(w, h)
                        for j, (a, b) in enumerate(((-2, 2), (-3, 3), (-3, 2), (-2, 2), (-2, 1), (-1, 1), (0, 0))):
                            for q in range(a, b + 1):
                                k = (q + j * 2) % 3
                                o.px(fx + x + q, fy - tall + 7 + d + j, ('#9a78b8', '#6a4488', '#472a63')[k] if q < 1 else ('#6a4488', '#472a63', '#341d4b')[k])
                        _ring(o, '#26163a')
                        c.over(o)
                for i, (x, y, dx) in enumerate(((-13, 0, -5), (-8, -1, 5), (-3, 0, -6), (3, -1, 6), (8, 0, -5), (13, 0, 5), (-6, 3, -4), (5, 3, 5), (0, -3, 4))):
                    _broad(c, [(fx + x, fy - tall + 2 + y), (fx + x + dx * .6, fy - tall - 2 + y), (fx + x + dx, fy - tall + 1 + y + (i % 2) * 2)], 3.3, G, 2.6 + (i % 3) * .6, i, jag=.35, le=le(i))
                if stage == 2:
                    for x in (-10, 7):
                        _typed(c, fx + x, fy - tall + 6, ('gg.', 'glg', '.g.'), {'g': '#7d9a50', 'l': '#b9cc82'})
    return c


def crop_piece(name, stage):
    c = crop(name, stage)
    ground = _low('leaf', lambda lean: crop(name, stage, lean), c.w, c.h, (26, 70), stage, glow=.18)
    return ground


# loose pumpkins on a step or in a field, orange and white: (half width, half height, ribs, the stalk's lean, a small one beside it)
GOURD = {'a': (10.4, 8.2, 7, 1, None), 'b': (13.8, 6.8, 9, -1, None), 'c': (8.4, 9.2, 7, 1, (11, 2, 5.4, 4.4))}
GOURDW = {'a': (9.2, 6.4, 7, -1, None), 'b': (11.4, 8.8, 9, 1, (-12, 2, 5.0, 3.8)), 'c': (7.4, 7.4, 7, -1, None)}
RAMP['pumpkin'] = PUMPK[3]
RAMP['pumpkinwhite'] = ['#4a3f42', '#786a66', '#a5978a', '#c9bca6', '#e2d8c0', '#f2ebd8', '#fbf7ea']


def gourd(kind, seed):
    rx, ry, ribs, s, small = (GOURD if kind == 'pumpkin' else GOURDW)['abc'[seed - 1]]
    w, h, fx, fy = 56, 34, 27, 27
    c = Cv(w, h)
    for (x, y, a, b) in ([(small[0], small[1], small[2], small[3])] if small else []) + [(0, 0, rx, ry)]:
        o = Cv(w, h)
        _ball(o, fx + x, fy + y - b + 1, a, b, RAMP[kind], ribs=ribs)
        top = fy + y - 2 * b
        _typed(o, fx + x - 2, top - 2, [r[::s] for r in (('..sS', '.sSd', '.sd.', 'sSdd') if a > 6 else ('.sS.', '.sd.', '.sd.'))], {'s': '#7a7444', 'S': '#a59c62', 'd': '#4a432e'})
        k = Cv(w, h)
        k.a = o.a.copy()
        W.ring_out(k)
        stalk = k.m & ~o.m & (np.mgrid[0:h, 0:w][0] < top + 1)                         # the stalk's own dark edge; the fruit has its already
        o.a[stalk] = k.a[stalk]
        c.over(o)
    return _low(kind, lambda lean: _asis(c.a), w, h, (fx, fy + (2 if small else 1)), seed, still=True, flat=.30, glow=.07)


KINDS.update(pumpkin=gourd, pumpkinwhite=gourd)


def tree(kind, seed):
    return KINDS[kind](kind, seed)
