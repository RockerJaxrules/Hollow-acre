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
RIME = (196, 216, 250)                 # on bare dead wood: colder and brighter, a rime of light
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


LAST = {}                              # the last wood asked for (season.py makes it again, bare)


def timber(w, h, tubes, bark, seed, cleft=1.0, sink=(), sun=(.88, .55)):
    """the bole, its roots and its limbs as one piece: every tube a rounded ridge, the highest one showing; where one grows out of another
    the ridges run together; lit from the upper left in four tones; the bark's clefts run along each tube and on into the next. sink: how
    much lower a tube lies (a limb behind the bole). -> Cv"""
    LAST.clear()
    LAST.update(tubes=tubes, bark=bark, seed=seed, cleft=cleft, sink=sink)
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


# how a tree holds on to the ground: nine feet, typed; each root (where it goes under, x in half widths of the bole, y in px; its half width at the
# bole, in the bole's own). One long runner, two only, a post that goes straight in, a fan to one side: no claw of even toes
FEET = [[(-2.9, 1, .44), (1.4, 3, .38), (.4, 5, .30)],
        [(-1.4, 2, .46), (2.2, -1, .40), (3.3, 2, .26)],
        [(1.5, 4, .46), (-1.5, 0, .36)],
        [(-2.1, 2, .44), (-1.3, -2, .28), (.8, 5, .36), (2.1, 0, .38), (3.0, -2, .24)],
        [(-1.2, 1, .40), (2.8, 2, .46)],
        [(-1.9, 3, .42), (-3.1, 0, .26), (1.2, 4, .44)],
        [(-1.2, 3, .34), (1.3, 1, .34)],
        [(2.0, 3, .48), (.1, 5, .34), (-1.7, 0, .42), (-2.7, -1, .24)],
        [(-2.4, -1, .40), (-1.0, 4, .40), (1.7, 1, .34)]]
FOOT_NO = [0]


def footing(name):
    """which foot the next tree gets: the three of a kind never the same one, neighbours in the list neither"""
    k = sum(ord(c) * (i * 2 + 1) for i, c in enumerate(name[:-1]))
    FOOT_NO[0] = (k * 4 + 'abc'.index(name[-1]) * 7) % 18


def roots(fx, fy, w, plan):
    """the root flare: each root a ridge down the bole's foot, out over the ground and into it. The foot is one of FEET, half of them turned
    over; plan: a stump's or a log's own typed one [(x, y, half width)], used when no foot is chosen"""
    n = FOOT_NO[0]
    if n is not None:
        q, s = FEET[n % 9], -1 if n >= 9 else 1
        plan = [(x * w * s * (1 if w > 7 else 1.12), y * min(1.25, w / 7.), r * w) for (x, y, r) in q]
    out = []
    for (ex, ey, r) in plan:
        sx = np.clip(ex * .34, -w * .62, w * .62)
        up = 9 + abs(ex) * .42
        out.append([(fx + sx * .8, fy - up, r * .55), (fx + sx + (ex - sx) * .22, fy - up * .42 + ey * .2, r * .95), (fx + sx + (ex - sx) * .60, fy - 1.5 + ey * .62, r * .78),
                    (fx + ex * .92, fy + ey, r * .42), (fx + ex * 1.04, fy + ey + 1.5, .6)])
    return out


GRASS = ['#4d5633', '#5b6338', '#6f763b', '#80843f', '#92924a']                   # the ground's own grass (spr/v3/clumps.png), its shaded blades first
TUFTS = ['..1..\n0.1..\n01.2.\n.0121\n.0110', '.2...\n.1..1\n.1.10\n10110', '...3.\n1..2.\n1.12.\n.101.', '.1.\n.10\n110', '1..\n1.2\n010', '....2.\n.2..1.\n.1.10.\n0.110.\n01011.', '2.\n10\n10']


def grounded(c, foot_y, bark, seed, tufts=True, deep=.34):
    """what stands in the ground, not on it: the lowest px of every root and of the bole's foot go under, by a third of their thickness, along a
    ragged line; no outline there; the bark darkens toward it; grass stands up in front, here thick, there none. -> the grass, its own Cv"""
    m = c.m.copy()
    h, w = m.shape
    rng = np.random.default_rng(seed + 4711)
    g = Cv(w, h)
    cols = []
    ns = ndi.gaussian_filter1d(rng.normal(size=w), 1.0)
    for x in range(w):
        y = np.nonzero(m[:, x])[0]
        if not len(y) or y.max() < foot_y - 9:
            continue
        b, t = y.max(), 0
        while b - t >= 0 and m[b - t, x] and t < 14:
            t += 1
        cols.append((x, b, t))
    if not cols:
        return g
    cut = {x: b - 1 - int(round(min(4.5, deep * t) + ns[x] * 1.3)) for (x, b, t) in cols}
    dark = {tuple(Y.rgb(bark[q + 1])): Y.rgb(bark[q]) for q in range(len(bark) - 1)}
    ink = Y.rgb(OUT)
    for x, b, t in cols:
        k = min(cut[x], b)
        c.a[k + 1:b + 1, x] = 0
        for q in range(0, 1 + int(rng.integers(1, 3))):
            if k - q >= 0 and c.a[k - q, x, 3]:
                p = tuple(int(v) for v in c.a[k - q, x, :3])
                if p in dark:
                    c.a[k - q, x, :3] = dark[p]
        near = c.a[max(0, foot_y - 7):, x]                                          # down here the outline is the bark's own dark, not ink
        near[(near[:, 3] > 0) & (near[:, :3] == ink).all(-1), :3] = Y.rgb(bark[0])
    lab, n = ndi.label(c.m, np.ones((3, 3)))
    if n > 1:
        c.a[lab != 1 + int(np.argmax(ndi.sum(c.m, lab, range(1, n + 1))))] = 0
    if tufts:
        xs = [x for x, b, t in cols if c.m[:, x].any()]
        x, x1 = min(xs) - 2, max(xs)
        while x <= x1 + 1:
            q = min(max(int(x) + 2, min(xs)), x1)
            y = cut.get(q)
            if y is not None:
                for j, row in enumerate(reversed(TUFTS[int(rng.integers(0, len(TUFTS)))].split('\n'))):
                    for i, ch in enumerate(row):
                        if ch != '.':
                            g.px(int(x) + i, y + 2 - j, GRASS[int(ch)])
            x += rng.choice((3, 4, 4, 5, 9, 12))
        lab, n = ndi.label(c.m | g.m, np.ones((3, 3)))                               # a tuft that stands clear of the wood is the field's, not the tree's
        yy, xx = np.nonzero(c.m)
        g.a[lab != lab[yy[0], xx[0]]] = 0
    return g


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
            size=('mid', 'big'), tip=(-1.0, 1.4), one=True, droop=.25, way=None, least=40, quiet=.45):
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
    calm = np.append(np.random.default_rng(len(P) * 3 + h).random(len(P)) < (quiet if gap > 11 else 0), False)     # clumps left plain: one tone runs into the next, no leaf between
    rimd = ndi.distance_transform_edt(m)
    for j, y in enumerate(np.arange(0, h, step * .8)):
        for x in np.arange((j % 2) * step / 2, w, step):
            X, Y_ = int(round(x + rng.uniform(-.45, .45) * step)), int(round(y + rng.uniform(-.45, .45) * step))
            if not (0 <= X < w and 0 <= Y_ < h and m[Y_, X]):
                continue
            ins = dist[Y_, X] > near
            q = own[Y_, X]
            if calm[q] and rimd[Y_, X] > 4 and rng.random() < .75:
                continue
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
def bent(a, foot_y, phase, amp=5, seed=0, power=1.5, tips=0.0):
    """a picture (h, w, 4) in a gust: it leans from its foot like a rod, amp px at its top; phase 2 is half way there and half way back, the lower
    parts already gone, the top trailing. Each px of the new picture is fetched from the old one, so nothing can open and no seam shows; where
    one px of lean ends and the next begins runs in a slow wave, so clumps go one after the other. The side away from the wind dips a px, the side toward it
    lifts. tips: what the outermost px, left and right, go further"""
    h, w = a.shape[:2]
    m = a[..., 3] > 0
    yy, xx = np.nonzero(m)
    top, x0, x1 = yy.min(), xx.min(), xx.max()
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    t = np.clip((foot_y - ys) / max(1, foot_y - top), 0, 1.05)
    u = np.clip((xs - (x0 + x1) / 2) / max(1, (x1 - x0) / 2), -1, 1)
    d = amp * (t ** power if phase == 1 else .62 * t ** (power * .72) - .10 * t ** 4)
    wave = np.sin(ys * .16 + xs * .05 + seed) + .7 * np.sin(xs * .11 - ys * .07 + seed * 1.7)
    d = d + (.34 * wave + tips * np.abs(u) ** 2) * np.clip(t * 3 - .5, 0, 1)
    dx = np.maximum(0, np.round(d)).astype(int)
    dy = np.round(u * (amp / 4.) * t * (.9 if phase == 1 else .45)).astype(int)
    Y_, X_ = np.arange(h)[:, None] - dy, np.arange(w)[None, :] - dx
    ok = (Y_ >= 0) & (Y_ < h) & (X_ >= 0)
    b = np.zeros_like(a)
    b[ok] = a[np.clip(Y_, 0, h - 1), np.clip(X_, 0, w - 1)][ok]
    return b


def moonlit(img, cr=None, wood=None, seed=0, bare=False, bole=.62, grass=None):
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
        big, thin = moonrim(k)
        v = (img[..., :3] / 255.) @ np.array([.3, .59, .11])
        al = np.where(k & (al == 0), np.clip(.06 + .42 * v, .10, .30), al)          # the lit upper sides of the limbs a step above the rest
        al = np.where(big, bole, al)
        if bare:                                                                   # dead wood has no crown to stand off the dark: a cold line along everything that faces the moon
            al = np.where(k & ~big & ~thin, np.clip(.10 + .42 * v, .14, .34), al)
            al = np.where(big, .95, al)
            al = np.where(thin, .74, al)
    if grass is not None:
        al[grass] = 0
    o = np.zeros((h, w, 4), np.uint8)
    o[..., :3] = EDGE
    if bare:
        o[al >= .6, :3] = RIME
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
    k &= ~((n * 1.0 > open_) & (d < 9))
    k = ndi.binary_closing(ndi.binary_opening(k, iterations=1), iterations=3)
    k = ndi.binary_fill_holes(k)                                                   # one piece: no slit, no window in it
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


def _blot(size, pts):
    """where any of these ellipses lies: (x, y, half width, half depth)"""
    w, h = size
    k = np.zeros((h, w), bool)
    for (x, y, rx, ry) in pts:
        y0, y1 = max(0, int(y - ry)), min(h - 1, int(y + ry) + 1)
        for Y_ in range(y0, y1 + 1):
            v = 1 - ((Y_ - y) / (ry + .35)) ** 2
            if v > 0:
                r = (rx + .35) * np.sqrt(v)
                k[Y_, max(0, int(np.ceil(x - r))):max(0, int(np.floor(x + r)) + 1)] = True
    return k


def contact(m, foot, size, sfoot, reach=5):
    """the dark close under what stands on the ground: round every point that touches it, before it and behind it, further on the side away from the light; thin where
    a root runs out. So the thing stands IN its shade, and no straight edge lies under it. -> alpha"""
    a = np.zeros((size[1], size[0]), np.uint8)
    runs = touch(m)
    xa, xb = min(r[0] for r in runs), max(r[1] for r in runs)
    P = [[], [], []]
    for (x0, x1, y) in runs:
        for x in range(x0, x1 + 1):
            X, Y_ = x - foot[0] + sfoot[0], y - foot[1] + sfoot[1]
            e = 1 - abs((x - xa) - (xb - xa) / 2.) / max(1., (xb - xa) / 2. + .5)        # 0 at the last root's tip, 1 in the middle
            z = .5 + .5 * np.sin(x * .9) * np.sin(x * .37 + 1)
            g = .35 + .65 * np.sqrt(max(0, e))
            P[0].append((X + 1.2 * g + .5, Y_ - .3, (2.2 + .45 * reach) * g + z, (1.3 + .20 * reach) * g + .7 * z))
            P[1].append((X + .8 * g, Y_ - .5, (1.0 + .32 * reach) * g + .6 * z, (.7 + .13 * reach) * g + .4 * z))
            P[2].append((X + .4, Y_ - .4, .9 * g + .3, .9 * g))
    for p, v in zip(P, (SH_SOFT, SH_A, SH_CORE)):
        a[_blot(size, p)] = v
    return a


def rolled(m, foot, size, sfoot, seed, throw=.42, fall=.15, deep=.34, most=4.2):
    """the shade of a low thing: each row of it is taken as round, a disc at its own height, and that disc's shade falls to the right and a little toward us. The
    lowest discs lie about the foot itself, so the shade begins round the thing and not below it. -> mask"""
    ys, xs = np.nonzero(m)
    base = foot[1]
    P = []
    for y in range(ys.min(), ys.max() + 1):
        x = np.nonzero(m[y])[0]
        if not len(x):
            continue
        for r in np.split(x, np.nonzero(np.diff(x) > 4)[0] + 1):
            up, c, rx = max(0, base - y), (r[0] + r[-1]) / 2., (r[-1] - r[0] + 1) / 2.
            ry = float(np.clip(rx * deep, .6, most))
            P.append((c - foot[0] + sfoot[0] + up * throw, sfoot[1] + up * fall - max(0, ry - 1.6) + 0, rx, ry))
    k = _blot(size, P)
    k = ndi.binary_closing(np.pad(k, 4), iterations=2)[4:-4, 4:-4] | k
    w, h = size
    import yard2
    n = yard2.field(w, h, 6, 31 + seed % 97)                                         # its rim: uneven, in soft bites, never a ruled line
    k &= ~((n > .75) & ~ndi.binary_erosion(k, iterations=1)) 
    lab, nn = ndi.label(k)
    if nn > 1:
        sz = ndi.sum(k, lab, range(1, nn + 1))
        k = np.isin(lab, 1 + np.nonzero(np.array(sz) >= 5)[0])
    k[:1], k[-1:], k[:, :1], k[:, -1:] = False, False, False, False
    return k


def moonrim(m, least=3):
    """the edge that faces the moon (upper left), as whole lines: its own slope is asked, not the steps of its px, so nothing dots down the right-hand side. -> the
    line on masses, the line on thin things"""
    p = np.pad(m, 1)
    edge = m & (~p[:-2, 1:-1] | ~p[1:-1, :-2])
    s = ndi.gaussian_filter(m.astype(float), 1.7)
    gy, gx = np.gradient(s)
    f = (gx * .66 + gy * .75) / (np.hypot(gx, gy) + 1e-6)
    thick = ndi.binary_dilation(ndi.binary_opening(m, np.ones((3, 3))), iterations=1) & m
    right = ~p[1:-1, 2:] | ~np.pad(m, 2)[2:-2, 4:]                                    # the last two px on the right are never lit on a mass
    a = edge & thick & (f > .28) & ~(right & (gx < .02))
    b = edge & ~thick & ~p[1:-1, :-2] & (f > -.2)
    out = []
    for q in (a, b):
        lab, n = ndi.label(q, np.ones((3, 3)))
        if n:
            q = q & np.isin(lab, 1 + np.nonzero(np.array(ndi.sum(q, lab, range(1, n + 1))) >= least)[0])
        out.append(q)
    return out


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
        if any(abs(x - p) < 4 and abs(y - q) < 3 or abs(x - p) < 5 and abs(y - q) < 14 and rng.random() < .85 for p, q in got) or abs(x - fx) < 15 and -8 < y - fy < 5 or not (4 < x < size[0] - 5 and 3 < y < size[1] - 4):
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
SHSIZE, SHFOOT = (320, 92), (130, 36)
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
        roots=[(-15, 1, 3.4), (12, -1, 3.0), (5, 5, 2.8), (-6, 5, 2.8)], gaps=[(9, 6, 5.0, 3.4, -56), (-22, 19, 8.5, 4.6, 52)]),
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


CAP = {}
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
    footing(name)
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
    out = finish(kind, wd, cr, bark, (fx, fy + (4 if wide else 2)), sd, fruit=fruit, amp=5 if h > 150 else 4, **(st.get('ground') or (dict(open_=.85) if wide else {})))
    return out


def finish(kind, wd, cr, bark, foot, sd, fall=None, n=14, fruit=None, amp=5, power=1.5, bole=.62, **sh):
    ramp = RAMP[kind]
    CAP.clear()                                                                    # (the winter's picture is made from the same wood and the same crown: season.py)
    CAP.update(wd=wd.a.copy(), cr=cr, bark=bark, foot=foot, sd=sd, fruit=fruit)
    W.ring_out(wd)
    gr = grounded(wd, foot[1] - 2, bark, sd)
    shaded(wd, cr, bark, seed=sd)
    bk = behind(cr, seed=sd)
    a = Cv(wd.w, wd.h)
    for q in (bk, wd, outlined(cr['leaf'], ramp)) + ((fruit['on'],) if fruit is not None else ()):
        a.over(q)
    X4.keep_one(a)
    thin = wd.m & ~a.m & (np.mgrid[0:wd.h, 0:wd.w][0] > foot[1] - 16)                   # a root's thin end is no leaf in the air
    a.a[thin] = wd.a[thin]
    low = gr.m & ~cr['m']
    gr.a[~low] = 0
    a.over(gr)
    img = a.a
    moon = moonlit(img, cr, wd.m & ~gr.m, sd, bole=bole, grass=gr.m)
    fall = fall or AUTUMN.get(kind, ramp)
    foot = list(foot)
    leaves = fallen(fall, SHSIZE, SHFOOT, sd, n=n)
    if fruit is not None:
        g = Cv(*SHSIZE)
        g.a = leaves
        fruit['under'](g, SHFOOT)
        leaves = g.a
    out = dict(img=img, moon=moon, foot=foot, touch=touch(wd.m), **trimmed(shadow(cr['m'], wd.m, foot, SHSIZE, SHFOOT, sd, **sh), leaves, SHFOOT))
    return blown(out, amp, sd, power)


def blown(d, amp, sd, power=1.5, tips=0.0):
    """a piece's two wind pictures, and the moonlight on each"""
    xx, w = np.nonzero(d['img'][..., 3])[1], d['img'].shape[1]
    n = int(max(0, xx.max() + amp * 1.3 + tips + 3 - w, 3 - xx.min()))
    if n:                                                                          # room to lean
        d['img'], d['moon'] = [np.pad(d[k], ((0, 0), (n, n), (0, 0))) for k in ('img', 'moon')]
        d['foot'], d['touch'] = [d['foot'][0] + n, d['foot'][1]], [[a + n, b + n, y] for a, b, y in d['touch']]
    fy = d['foot'][1]
    for q, l in ((1, 'wind'), (2, 'wind2')):
        d[l], d[l + '_moon'] = bent(d['img'], fy, q, amp, sd, power, tips), None
        al, me = d['moon'][..., 3], d['img'][..., 3:]                              # the moon layer goes along with its px: bent with the picture's own outline
        rgb, a = bent(np.dstack([d['moon'][..., :3], me]), fy, q, amp, sd, power, tips), bent(np.dstack([al, al, al, me]), fy, q, amp, sd, power, tips)
        d[l + '_moon'] = np.dstack([rgb[..., :3], np.where(a[..., 3] > 0, a[..., 0], 0)]).astype(np.uint8)
    return d


def trimmed(sh, lv, foot):
    """the ground's two layers cut down to what is on them, the foot kept inside. -> shadow, leaves, ground_foot"""
    y, x = np.nonzero((sh[..., 3] > 0) | (lv[..., 3] > 0))
    x0, x1, y0, y1 = max(0, min(x.min(), foot[0]) - 2), min(sh.shape[1], max(x.max(), foot[0]) + 3), max(0, min(y.min(), foot[1]) - 2), min(sh.shape[0], max(y.max(), foot[1]) + 3)
    return dict(shadow=sh[y0:y1, x0:x1].copy(), leaves=lv[y0:y1, x0:x1].copy(), ground_foot=[int(foot[0] - x0), int(foot[1] - y0)])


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
                limbs=[[(84, 18, 5.2), (94, 29, 4.4), (104, 35, 3.6)], [(56, 21, 3.6), (52, 30, 2.8)], [(96, 14, 3.4), (104, 23, 2.4)]]),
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


STUMPS = {   # each wood's own: foot = which of FEET; up = how high it was cut; tip = how much higher its left side stands (the saw came in slanting); more = what else is on it
    'maple': dict(foot=5, up=12, tip=2, more='hinge'), 'oak': dict(foot=3, up=15, tip=0, more='moss'), 'conifer': dict(foot=1, up=10, tip=0, more='sap'), 'birch': dict(foot=6, up=15, tip=-2, more='peel'),
    'apple': dict(foot=13, up=9, tip=2, more='shoots'), 'dead': dict(foot=16, up=13, tip=-3, more='rot'), 'deadsmall': dict(foot=10, up=9, tip=1, more='rot'), 'willow': dict(foot=7, up=13, tip=0, more='shoots')}


def stump(wood):
    """what is left when the tree is felled: the foot of its own bole, its roots in the grass, the sawn top pale with rings; one cut level, one
    slanting with the splinters of its hinge, one mossy, one hollow with rot, one already shooting again. -> dict(img, moon, foot, touch, shadow, shadow_foot)"""
    d, k = LOGS[wood], STUMPS[wood]
    r = d['r']
    slim = r < 9
    w, h = (84, 54) if slim else (112, 66)
    fx, fy = w // 2, h - (13 if slim else 17)
    up, tip, more = k['up'], k['tip'], k['more']
    was, FOOT_NO[0] = FOOT_NO[0], k['foot']
    rts = roots(fx, fy, r, None)
    FOOT_NO[0] = was
    c = timber(w, h, [[(fx, fy - 1, r), (fx, fy - up * .5, r * .97), (fx + .5, fy - up - 9, r * .9)]] + rts, d['bark'], 7 + len(wood), sink=[0] + [1.2] * 5)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    top = fy - up + tip * (xs - fx) / r                                              # the cut's middle line, slanting
    ry = max(3.2, r * .42)
    c.a[(ys < top) & (((xs - fx) / (r * .95)) ** 2 + ((ys - top) / ry) ** 2 > 1)] = 0
    if 'marks' in d:
        d['marks'](c, [(fx, fy, r), (fx, fy - up, r)], [], (fx, fy + 6), 5)
    if more == 'moss':
        n = ndi.gaussian_filter(np.random.default_rng(6).normal(size=(h, w)), 2.2)
        up_ = c.m & (n / n.std() > .1 + .10 * (fy - 4 - ys)) & (xs > fx - r * .2) & (ys > top + 3)
        for q in range(3):
            c.on(up_ & (np.clip((n / n.std()) * 1.2 + (ys < fy - 5) - .1 * (xs - fx), 0, 2).astype(int) == q), ('#2f3d2c', '#4a5c34', '#69793f')[q])
    o = Cv(w, h)                                                                     # the sawn face is drawn level and then tipped, column by column
    _cap(o, fx, fy - up, r * .96, ry, d.get('rim', d['bark']), 3)
    if more == 'rot':
        e = np.hypot((xs - fx - r * .12) / (r * .55), (ys - fy + up) / (ry * .58)) + .16 * np.sin(np.arctan2(ys - fy + up, xs - fx) * 5)
        o.on(e < 1.15, WOOD[0])
        o.on(e < .95, '#17131b')
        o.on((e < .95) & (e > .5) & (ys < fy - up) & (xs < fx), '#2d2126')
    for x in range(w):
        q = int(round(tip * (x - fx) / r))
        col = np.roll(o.a[:, x], q, 0)
        on = col[:, 3] > 0
        c.a[on, x] = col[on]
    if more == 'hinge':                                                              # the wood the saw never reached: it tore, and stands up in splinters
        for i, ln in enumerate((2, 5, 3, 7, 4, 6, 2, 3)):
            X = int(fx - 1 + i)
            y0 = int(round(fy - up + tip * (X - fx) / r - ry * .15))
            for q in range(ln):
                c.px(X, y0 - q, WOOD[1 if i % 3 == 2 else 4 if q == ln - 1 else 3 if i % 2 else 2])
    if more == 'peel':                                                               # a curl of white bark coming away on its right
        for q, (x0, x1) in enumerate(((0, 2), (0, 3), (1, 4), (2, 4), (2, 5), (3, 5))):
            for x in range(x0, x1):
                c.px(int(fx + r - 1 + x), fy - up + 4 + q, BARKW[4 if x == x0 else 3 if x < x1 - 1 else 1])
    W.ring_out(c)
    gr = grounded(c, fy, d['bark'], 90 + len(wood) * 7 + up)
    wd = c.m.copy()
    if more == 'shoots':                                                             # it isn't dead: thin rods from its edge, a few leaves on them
        lv = RAMP['willow' if wood == 'willow' else 'apple_green']
        for (x, dx, ln) in ((-r * .8, -4, 13), (-r * .5, -1, 17), (r * .9, 3, 10)):
            for q in range(ln):
                X, Y_ = int(round(fx + x + dx * (q / ln) ** 1.5)), int(round(fy - up + 2 + tip * x / r - q))
                c.px(X, Y_, '#5d4038' if q < ln * .7 else '#7a5a40')
                if q > 4 and q % 4 == 1:
                    s = 1 if q % 8 == 1 else -1
                    for (i, j, t) in ((1, 0, 3), (2, -1, 5), (2, 0, 3), (3, -1, 4)):
                        c.px(X + s * i, Y_ + j, lv[t])
    c.over(gr)
    fy += 2 if slim else 4
    sh, sf = under_wood(wd, (fx, fy))
    return dict(img=c.a, moon=moonlit(c.a, None, c.m & ~gr.m, grass=gr.m), foot=[fx, fy], touch=touch(wd), shadow=sh, shadow_foot=sf)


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
    gr = grounded(c, gy + 2, d['bark'], 31 + len(wood) * 5, deep=.10)
    wd = c.m.copy()
    c.over(gr)
    sh, sf = under_wood(wd, foot, lying=True)
    return dict(img=c.a, moon=moonlit(c.a, None, c.m & ~gr.m, grass=gr.m), foot=list(foot), touch=touch(wd), shadow=sh, shadow_foot=sf)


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
    footing(kind + '_' + 'abc'[seed - 1])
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
        k = len(P) // 7                                                              # what comes toward us: here one broad fan, there two small ones apart, on some tiers none
        for (mx, br, dp) in (((-.20, .15, .22), (.17, .10, .12)), ((.10, .19, .15),), (), ((-.08, .11, .24),), ((.22, .13, .18), (-.13, .08, .10)), ((-.24, .17, .14),))[(k * 5 + seed) % 6] if L > 9 else ():
            lay(bough(ys, xs, x0 + mx * (L + R), y0 + 1 + rng.uniform(-1, 1) * sway, (L + R) * br * rng.uniform(.8, 1.2) + 2, (L + R) * dp * rng.uniform(.8, 1.2) + 2, w0 * rng.uniform(.6, .95), rng, True),
                lambda t, v: .52 - .95 * v - .15 * t - mx * .5 + g, mx * 2, 1.0, (x0 + mx * (L + R), y0 + 4))
    lead = (np.abs(xs - ax(tall)) < 1.2 + .8 * np.sin(ys * 1.3) ** 2) & (ys >= fy - tall - 2) & (ys < fy - tall + 14)
    lay((lead, np.zeros((h, w)), np.zeros((h, w))), lambda t, v: np.full((h, w), .25), 0, -1, (ax(tall), fy - tall))
    m = own >= 0
    l = np.where(m, l + .10 * ndi.gaussian_filter(rng.standard_normal((h, w)), 2.5) * 4, 0)
    cr = leafing(w, h, m, own, l, U * np.sign(xs - fx), V, np.array(P), RAMP[kind], rng, gain=3.0, mid=2.95, step=3.1, near=1.1, inner=.02,
                 size=('dash', 'mid'), tip=(-.8, .8), droop=.3, way=(wx, wy), least=12)
    cr['lb'] = np.where(m, .3, 0)
    return finish(kind, wd, cr, BARKS, (fx, fy + 2), sd, fall=NEEDLES, n=11, flat=.19, over=(12, 3), open_=.75, amp=5 if seed < 3 else 4, power=1.9)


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
    footing(kind + '_' + 'abc'[seed - 1])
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
    return finish(kind, wd, cr, BARK, (fx, fy + 2), sd, fall=NEEDLES, n=12, flat=.26, over=(16, 4), open_=.6, power=1.7, bole=.85)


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
    for l in limbs:                                                                # a second stem is as white as the first and marked like it
        q = curve(l)
        if l[1][2] > 3:
            y = l[1][1] - 6.0
            while y > q[:, 1].min() + 4:
                i = int(np.argmin(np.abs(q[:, 1] - y)))
                x, r = q[i, 0], q[i, 2]
                ln = max(2, int(r * rng.uniform(.6, 1.4)))
                a = int(round(x + rng.uniform(-r, r - ln * .6)))
                for t in range(ln):
                    if m0[int(y), min(w - 1, a + t)]:
                        wd.px(a + t, int(y), ink)
                y -= rng.uniform(4, 9)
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
    bark=BARKW, cleft=0.0, twig=1.2, marks=birch_marks, ground=dict(flat=.24, open_=.5, n=16),
    crown=dict(rad=(8.0, 7.2), gap=9.5, mix=(.60, .55), under=9.0, wob=.16, step=3.1, near=1.2, size=('dash', 'mid'), tip=(-.8, 1.8), droop=.65, one=False, fill=False, sag=.30, mid=3.0))
_BI = {   # its masses hang: narrow and longer than wide, sky between them
    'a': dict(size=(136, 220), c=(1, 134), bole=[(0, 0, 5.0), (1, 24, 4.4), (-2, 60, 4.0), (1, 96, 3.3), (3, 132, 2.4), (-1, 184, 1.0)],
              mass=[(-1, -46, 13, 15), (-13, -30, 15, 14), (13, -28, 15, 15), (-25, -8, 15, 17), (4, -10, 17, 15), (28, -6, 14, 17), (-33, 16, 11, 15), (-12, 14, 14, 13), (18, 16, 15, 14), (36, 20, 10, 14), (-22, 34, 9, 11), (28, 38, 9, 11), (-35, 32, 7, 10), (6, 28, 9, 9)],
              limbs=[(88, -30, 8, 2.2, .75), (96, 31, 10, 2.2, .75), (112, -22, -12, 1.8, .75), (120, 22, -10, 1.8, .75), (76, 26, 32, 1.6, .7), (140, -10, -32, 1.4, .7)], twigs=[(0, .6, -8, 4), (1, .6, 8, 5), (2, .6, -6, -6)],
              roots=[(-11, 0, 2.6), (11, 1, 2.8), (2, 5, 2.2)], gaps=[(9, 2, 7, 4.0, 70), (-21, 24, 4, 3.0, -60), (-9, -20, 3.6, 2.8, 30), (24, 12, 3.4, 3.0, 80)]),
    'b': dict(size=(150, 206), c=(4, 122), bole=[(0, 0, 5.4), (-2, 18, 4.4), (-8, 48, 3.8), (-12, 86, 3.0), (-9, 122, 2.0), (-14, 160, 1.0)],
              mass=[(-19, -34, 14, 13), (-32, -16, 14, 15), (-8, -16, 14, 14), (-40, 6, 13, 15), (-18, 6, 14, 13), (20, -40, 13, 14), (32, -22, 15, 15), (12, -20, 12, 13), (42, 2, 13, 16), (18, 2, 14, 14), (46, 24, 9, 12), (28, 24, 12, 11), (-36, 28, 9, 11), (2, 22, 11, 9)],
              limbs=[(14, 24, -34, 4.0, .85), (74, -36, 6, 2.0, .7), (92, -4, -10, 1.8, .7), (104, -28, -14, 1.6, .7)], twigs=[(0, .70, 14, -10), (1, .6, -6, 6)],
              roots=[(-14, 1, 2.8), (14, 0, 3.0), (3, 6, 2.6), (-5, 5, 2.2)], gaps=[(-26, 14, 5, 3.0, -55)]),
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
              roots=[(-16, 0, 3.4), (14, 1, 3.4), (-4, 6, 2.8), (7, 5, 2.6)], gaps=[(-26, -6, 4.0, 3.2, 40)]),
    'b': dict(size=(160, 132), c=(8, 72), bole=[(0, 0, 7.2), (-4, 10, 6.4), (-3, 22, 5.8), (6, 36, 4.4), (16, 52, 3.0), (20, 72, 1.4)],
              mass=[(8, -26, 22, 15), (30, -14, 20, 16), (-16, -16, 22, 16), (-38, -4, 18, 14), (44, 4, 16, 14), (6, 0, 24, 16), (-28, 14, 18, 10), (30, 16, 18, 11), (-52, 10, 11, 9)],
              limbs=[(20, -42, 2, 4.4, .3), (34, 38, 6, 2.8, .4), (30, -12, -14, 3.0, .7), (40, 10, -22, 2.0, .6)], twigs=[(0, .5, -2, -12), (0, .7, -9, -5), (1, .6, 5, -9)],
              roots=[(-17, 1, 3.6), (16, 0, 3.4), (3, 6, 3.0), (-7, 5, 2.6)], gaps=[(17, -21, 4.2, 2.8, 50)]),
    'c': dict(size=(136, 158), c=(0, 88), bole=[(0, 0, 6.0), (1, 14, 5.2), (5, 30, 4.8), (2, 48, 3.8), (-4, 68, 2.6), (0, 98, 1.2)],
              mass=[(0, -32, 19, 15), (-18, -18, 20, 16), (19, -14, 19, 17), (-28, 4, 18, 15), (4, 2, 22, 17), (31, 6, 16, 15), (-14, 20, 18, 11), (18, 20, 18, 11), (-36, 18, 10, 8)],
              limbs=[(34, -26, 4, 3.0, .5), (38, 28, 4, 3.2, .5), (54, 14, -18, 2.0, .6), (30, -14, 20, 2.0, .3)], twigs=[(0, .55, 3, -11), (1, .55, -3, -12)],
              roots=[(-13, 0, 3.0), (15, 1, 3.2), (2, 5, 2.6)], gaps=[(12, -10, 5, 3.6, -60)]),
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


def _twigs(c, line, rng, ln, depth, out, taken=None):
    """bare twigs off a limb's outer half, turn about, each forking once or twice, crooked, all of them reaching up and out"""
    q = curve(line)
    n = len(q)
    side = 1 if rng.random() < .5 else -1
    for t in np.arange(.42, 1.0, .13):
        i = min(n - 2, int((t + rng.uniform(-.04, .04)) * (n - 1)))
        x, y, r = q[i]
        a = np.arctan2(-(q[i + 1, 1] - y), q[i + 1, 0] - x) + side * rng.uniform(.5, .95)
        side = -side
        _grow(x, y, a, ln * rng.uniform(.6, 1.1) * (1.15 - .4 * t), rng, depth, out, taken)
    x, y, _ = q[-1]
    a = np.arctan2(-(q[-1, 1] - q[-4, 1]), q[-1, 0] - q[-4, 0])
    for da in (-.4, .3):
        _grow(x, y, a + da, ln * .7, rng, depth, out, taken)


def _grow(x, y, a, ln, rng, depth, out, taken):
    """a twig with its forks, tried until none of them runs into another one: no loops, no knots"""
    for _ in range(14):
        new = []
        new.append(_twig(x, y, a + rng.uniform(-.3, .3), ln, rng, depth, new))
        px = set()
        for q, p in enumerate(new):
            for i, (e, f) in enumerate(zip(p, p[1:])):
                for t in np.linspace(0, 1, 6):
                    X, Y_ = e[0] + (f[0] - e[0]) * t, e[1] + (f[1] - e[1]) * t
                    if np.hypot(X - x, Y_ - y) > 4 and not (i == 0 and t < .6):
                        px.add((int(X) // 2, int(Y_) // 2))
        near = sum((X + i, Y_ + j) in taken for X, Y_ in px for i in (-1, 0, 1) for j in (-1, 0, 1))
        if near <= 1:
            out += new
            taken |= px
            return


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
    d = DEADS[{'deadtree': 'small_', 'snag': 'snag_', 'hollowtree': 'hollow_'}.get(kind, '') + 'abc'[seed - 1]]
    w, h = d['size']
    fx, fy = w // 2, h - (12 if small else 16)
    sd = 300 + seed * 17 + 100 * small
    footing(kind + '_' + 'abc'[seed - 1])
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
    wd.on((g < 1.42) & (g >= 1) & wd.m & ((ys - hy) / hh > .72) & (xs < hx + hw * .8), DEAD[3])                 # (only its lower lip is worn: a pale ring all round makes an eye of it)
    wd.on((g < 1) & wd.m, '#17131b')
    wd.on((g < 1) & (g > .6) & wd.m & (ys < hy) & (xs < hx), '#231d28')
    peel(wd, bl, fy, d['scar'], g > 1.5, sd)
    if 'more' in d:
        for q in d['more']:
            SNAGMORE[q[0]](wd, fx, fy, *q[1:])
    _keep(wd)
    out, taken = [], set()
    for q, l in enumerate(limbs + ([] if d.get('top') else [bl])):
        if q not in d['snap']:
            _twigs(wd, l, rng, *d.get('twig', (25, 2)), out, taken)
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
    for (X, Y_) in zip(*np.nonzero(wd.m)[::-1]):
        fine.a[Y_, X] = 0
    W.ring_out(wd)
    a = Cv(w, h)
    a.over(fine)
    a.over(wd)
    lab, n = ndi.label(a.m, np.ones((3, 3)))
    if n > 1:
        a.a[lab != 1 + int(np.argmax(ndi.sum(lab > 0, lab, range(1, n + 1))))] = 0
    wd.a[~a.m] = 0
    gr = grounded(wd, fy, DEAD, sd)
    a.a[max(0, fy - 9):] = np.where(wd.m[max(0, fy - 9):, :, None], wd.a[max(0, fy - 9):], 0)
    a.over(gr)
    img = a.a
    foot = (fx, fy + (2 if small else 4))
    sh = bare_shadow(img[..., 3] > 0, wd.m, foot)
    dm = moonlit(img, None, (img[..., 3] > 0) & ~gr.m, bare=True, grass=gr.m)
    out = dict(img=img, moon=dm, foot=list(foot), touch=touch(wd.m), **trimmed(sh, fallen(RAMP[kind], SHSIZE, SHFOOT, sd, n=8), SHFOOT))
    return blown(out, 3 if small else 4, sd, 2.4, tips=1.0)


def peel(c, bole, fy, scar, ok, sd):
    """where the bark has come away: a torn patch, wide here, a thread there, broken off and going on a little to the side; the wood under it pale and
    dry, its left lip light, its right one dark, a crack or two down it"""
    sx, s1, s0 = scar
    h, w = c.m.shape
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    up = fy - ys
    q = curve(bole)
    mid = np.interp(up[:, 0], fy - q[:, 1], q[:, 0])[:, None]
    rad = np.interp(up[:, 0], fy - q[:, 1], q[:, 2])[:, None]
    rng = np.random.default_rng(sd + 77)
    n1, n2, n3 = [ndi.gaussian_filter1d(rng.normal(size=h), s)[:, None] * s ** .5 * 1.9 for s in (7, 3, 1.2)]
    k = np.clip((s1 - up) / max(1, s1 - s0), 0, 1)
    at = mid + np.clip(sx / 6., -1, 1) * rad * .35 + n1 * 2.4
    wide = rad * .30 * (.7 + n2 * .9) * np.sin(np.pi * np.clip(k * .92 + .06, 0, 1)) ** .5 + n3 * .5
    d = xs - at
    on = c.m & ok & (up < s1) & (up > s0) & (np.abs(d) < wide) & (wide > .7)
    lip = c.m & ok & ~on & (np.roll(on, 1, 1))
    pale = [M(WOOD[1], DEAD[2], .55), M(WOOD[2], DEAD[3], .55), M(WOOD[3], DEAD[4], .60)]
    c.on(on, pale[1])
    c.on(on & (d < -wide * .3), pale[2])
    c.on(on & (d > wide * .45), pale[0])
    c.on(on & (np.abs(d - n2 * 1.4) < .5) & (n1 > -.4) & (np.sin(up * .37 + sd) > -.3), DEAD[1])
    c.on(lip, DEAD[0])


SNAGMORE = {}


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
    X_, Y_ = np.round(xs - foot[0] + SHFOOT[0] + up * lean).astype(int), np.round(SHFOOT[1] - 1 + up * flat * (.62 + .38 * np.sin(xs * .02))).astype(int)
    ok = (X_ > 2) & (X_ < w - 3) & (Y_ > 2) & (Y_ < h - 3)
    a[Y_[ok], X_[ok]] = SH_A
    k = ndi.binary_opening(ndi.binary_closing(a > 0), iterations=1)
    a[(a > 0) & ~ndi.binary_dilation(k)] = SH_SOFT
    a = np.maximum(a, contact(wood, foot, (w, h), SHFOOT))
    s = np.zeros((h, w, 4), np.uint8)
    s[..., :3] = SHADE
    s[..., 3] = a
    return s


def _shelf(c, fx, fy, x, up, side, size):
    """a bracket of fungus: half a plate grown out of the bark, seen a little from above: its top in rings (dark at the bark, ochre, a pale growing rim), a thick edge that
    thins toward the tip, dark pores and its shade on the bark below"""
    X, Y_, a, b = fx + x, fy - up, float(size), max(2.4, size * .40)
    deep = max(2, int(round(size * .26)))
    P_ = {}
    for q in range(-int(a * .30), size + 1):
        u = q / a
        e = b * np.sqrt(max(0, 1 - u * u)) * (1 + .10 * np.sin(q * 1.7 + size))
        if u < 0:
            e *= 1 + u * 1.6
        for v in range(-int(round(e * .62)), int(round(e)) + 1):
            r = np.hypot(u, v / b) + .05 * np.sin(q * 1.3 + v)
            P_[X + side * q, Y_ + v] = '#6a4c40' if r < .30 else '#8d6346' if r < .50 else '#74503f' if r < .60 else '#b08458' if r < .84 else '#e6d8b8' if v > 0 else '#cdb48c'
        t = int(round(deep * (1 - max(0, u) ** 2)))
        for v in range(1, t + 1):
            P_[X + side * q, Y_ + int(round(e)) + v] = '#c0a884' if v == 1 else '#6b5148' if v < t or t < 3 else '#46343a'
    for (X_, y_), col in P_.items():
        c.px(X_, y_, col)
    for q in range(-int(a * .30), int(a * .55)):                                    # its shade on the bark
        for v in range(3):
            y_ = Y_ + int(round(b * np.sqrt(max(0, 1 - (q / a) ** 2)))) + deep + 1 + v
            if (X + side * q, y_) not in P_ and c.m[y_, X + side * q]:
                c.px(X + side * q, y_, DEAD[0])


# a woodpecker's holes, typed: # the dark, o its upper left where the light gets in a little, l the worn lower lip, L where it catches the light
HOLES = {3: ('..aaa..', '.a#o#a.', 'a#o###b', 'a#####b', 'a#####l', 'a#####l', '.b###lL', '..lLLl.'), 1: ('.aa.', 'a##b', 'a##l', '.lL.'), 2: ('.aaa.', 'a#o#b', 'a###b', 'a###l', '.b#lL', '..lL.'),
         9: ('...aa...', '..a##a..', '.a##o#b.', '.a#o##b.', 'a#o###b.', 'a######b', 'a######b', '.a#####b', 'a######l', 'a######l', 'a#####lL', '.b####l.', '.a#+##l.', '..+#++l.', '...lLLl.')}      # 9: rotted out, higher than wide, crumbs of the wood in it


def _pecked(c, fx, fy, x, up, r):
    for j, row in enumerate(HOLES[r]):
        for q, ch in enumerate(row):
            if ch != '.' and c.m[fy - up - len(HOLES[r]) // 2 + j, fx + x + q - len(row) // 2]:
                c.px(fx + x + q - len(row) // 2, fy - up - len(HOLES[r]) // 2 + j, {'#': '#17131b', 'o': '#2f242b', 'a': DEAD[0], 'b': DEAD[1], 'l': DEAD[3], 'L': DEAD[4], '+': '#5d4038'}[ch])


def _plate(c, fx, fy, rows, x, up):
    """a plate of the old dark bark still hanging on: rows of (left, right) from its top down"""
    for j, (a, b) in enumerate(rows):
        for q in range(a, b + 1):
            if c.m[fy - up + j, fx + x + q]:
                c.px(fx + x + q, fy - up + j, '#6b5a50' if q == a or j == 0 else '#3a2f30' if q >= b - 1 or j == len(rows) - 1 else '#4f423f' if (q * 2 + j) % 7 else '#3a2f30')


def _burnt(c, fx, fy, x, up, ln, wd):
    """down the inside of the split: charred black, a wedge that narrows to a crack and wanders off; its lips scorched brown, one pale splinter left in it"""
    off = 0.0
    for j in range(ln):
        f = j / ln
        off += (.0, .3, .0, -.2, .5, .0, -.4, .0, .3, -.3)[(j // 2) % 10] * .7
        b0, b1 = -wd * (1 - f) ** 1.6 + off, wd * .8 * (1 - f) ** 1.3 + off + .4
        for q in range(int(round(b0)) - 1, int(round(b1)) + 2):
            if c.m[fy - up + j, fx + x + q]:
                lip = q < b0 or q > b1
                c.px(fx + x + q, fy - up + j, ('#4a3430' if q < b0 else DEAD[3]) if lip else '#17131b')
        if .15 < f < .5 and b1 - b0 > 3:
            c.px(fx + x + int(round(off + 1)), fy - up + j, '#8a6f5c' if f < .4 else '#5d4038')


SNAGMORE.update(shelf=_shelf, hole=_pecked, plate=_plate, burnt=_burnt)
KINDS['deadoak'] = KINDS['deadtree'] = deadoak


# ================================================================ more colours of the same habits, and the other kinds' stumps and logs
RAMP['maple_orange'] = ['#3a2529', '#5e302b', '#8a412b', '#b05a30', '#cb773a', '#dc964f', '#ebb878']
RAMP['oak_russet'] = ['#33252b', '#4f322d', '#6f4430', '#8e5a36', '#aa7440', '#c18f55', '#d4ab74']
for _v, _f, _s, _y in (('a', 'maple_red_b', 41, .94), ('b', 'maple_gold_a', 42, 1.04), ('c', 'maple_red_a', 43, 1.06)):
    TREES['maple_orange_' + _v] = turned_over(TREES[_f], _s, sy=_y)
for _v, _f, _s, _y in (('a', 'oak_green_b', 51, 1.05), ('b', 'oak_green_c', 52, 1.10), ('c', 'oak_green_a', 53, .95)):
    TREES['oak_russet_' + _v] = turned_over(TREES[_f], _s, sy=_y)
TREES['maple_orange_b']['limbs'] = TREES['maple_orange_b']['limbs'] + [(38, -44, 24, 2.8, .45)]
_o = TREES['oak_russet_b']                                                        # three great limbs, not a hand of five
_o['limbs'], _o['gaps'] = [(a, b, e, r + .8, q) for (a, b, e, r, q) in _o['limbs'] if abs(r - 3.4) > .1 and abs(r - 4.2) > .1], _o['gaps'][2:]
KINDS['maple_orange'] = KINDS['oak_russet'] = broadleaf

LOGS['conifer'] = dict(bark=BARKS, r=5.8, roots=[(-14, 0, 3.2), (13, 0, 3.2), (4, 6, 2.8), (-7, 5, 2.4)],
                       log=[(12, 8, 6.6), (36, 7, 6.0), (62, 7.5, 5.4), (90, 6, 4.6), (118, 5, 3.6)],
                       limbs=[[(56, 11, 1.8), (62, 19, 1.4)], [(74, 11, 1.6), (72, 18, 1.2)], [(96, 8, 1.6), (104, 15, 1.2)]])
LOGS['birch'] = dict(bark=BARKW, rim=['#2f2a33', '#5b535c', '#8b8892', '#bcb8b8', '#dad5cc'], r=5.2, roots=[(-11, 0, 2.6)], marks=birch_marks,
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
BSIZE, BFOOT = (190, 60), (80, 24)                                                 # a bush's ground canvas: shadow, fallen leaves
BERRY = {'elder': ['#17131f', '#2b2238', '#4b3f5e'], 'holly': ['#5c1b26', '#a82c2f', '#e8806a']}

# size; mass = (x, y over the ground, rx, ry); stem = the tips the stems run to (x, up, half width); gaps; turn
BUSHES = {
    'bush_green_a': dict(size=(76, 60), mass=[(-13, 17, 15, 13), (6, 25, 17, 15), (19, 13, 12, 10), (-2, 11, 16, 9)], stem=[(-10, 18, 1.5), (3, 24, 1.8), (13, 15, 1.4)], gaps=[(9, 8, 4, 2.4, -20)], turn=[(20, 16, 9)]),
    'bush_green_b': dict(size=(90, 50), mass=[(-19, 12, 13, 11), (-3, 18, 15, 13), (16, 15, 15, 12), (28, 8, 8, 7)], stem=[(-15, 12, 1.4), (-2, 17, 1.7), (12, 16, 1.6), (22, 9, 1.2)], gaps=[(-9, 7, 3.4, 2.2, 15)], turn=[(-19, 15, 8)]),
    'bush_green_c': dict(size=(64, 68), mass=[(-7, 17, 13, 14), (5, 33, 13, 14), (11, 15, 11, 12), (-7, 28, 9, 9)], stem=[(-6, 18, 1.5), (3, 32, 1.8), (9, 14, 1.4)], gaps=[], turn=[(5, 40, 8)]),
    'bush_gold_a': dict(size=(80, 56), mass=[(-17, 16, 14, 13), (1, 14, 15, 10), (15, 23, 15, 14), (24, 11, 9, 8)], stem=[(-13, 16, 1.5), (0, 14, 1.4), (11, 22, 1.8), (19, 11, 1.2)], gaps=[(-3, 7, 4, 2.2, 10)]),
    'bush_gold_b': dict(size=(66, 64), mass=[(-9, 24, 13, 13), (7, 33, 11, 11), (9, 17, 14, 13), (-13, 11, 9, 8)], stem=[(-7, 23, 1.7), (5, 32, 1.6), (9, 15, 1.4)], gaps=[]),
    'bush_gold_c': dict(size=(88, 46), mass=[(-25, 9, 10, 8), (-10, 16, 14, 12), (9, 14, 14, 10), (25, 12, 12, 10)], stem=[(-19, 9, 1.2), (-8, 15, 1.7), (8, 13, 1.5), (20, 11, 1.4)], gaps=[(17, 6, 3.4, 2, -10)]),
    'bush_red_a': dict(size=(72, 62), mass=[(-10, 26, 14, 13), (9, 19, 15, 13), (-14, 13, 12, 10), (19, 10, 8, 8)], stem=[(-8, 25, 1.7), (7, 18, 1.6), (-12, 12, 1.3), (15, 9, 1.1)], gaps=[(-1, 9, 3.4, 2.6, 20)]),
    'bush_red_b': dict(size=(84, 52), mass=[(-22, 13, 12, 11), (-4, 14, 12, 9), (12, 21, 15, 13), (27, 9, 8, 7)], stem=[(-16, 13, 1.5), (-3, 13, 1.3), (9, 20, 1.8), (21, 9, 1.1)], gaps=[(4, 7, 3.8, 2.2, -15)]),
    'bush_red_c': dict(size=(66, 70), mass=[(3, 36, 12, 13), (-8, 21, 12, 13), (10, 19, 12, 13), (0, 11, 14, 8)], stem=[(2, 35, 1.7), (-6, 20, 1.5), (9, 18, 1.5)], gaps=[]),
    'elder_a': dict(size=(88, 74), mass=[(-22, 28, 13, 9), (-5, 40, 14, 10), (14, 34, 14, 10), (28, 21, 10, 8), (-12, 17, 10, 7), (9, 18, 10, 7)], stem=[(-21, 29, 2.0), (-4, 40, 2.3), (13, 34, 2.1), (27, 21, 1.6)], gaps=[], turn=[(28, 22, 8)]),
    'elder_b': dict(size=(94, 64), mass=[(-29, 18, 11, 8), (-15, 32, 14, 10), (5, 34, 13, 9), (22, 25, 13, 9), (33, 13, 8, 6), (-3, 17, 11, 7)], stem=[(-28, 18, 1.6), (-14, 32, 2.2), (5, 34, 2.1), (22, 25, 1.9)], gaps=[], turn=[(-28, 20, 8)]),
    'elder_c': dict(size=(76, 80), mass=[(-16, 31, 12, 9), (2, 48, 13, 10), (17, 38, 12, 9), (20, 21, 9, 7), (-6, 18, 11, 7)], stem=[(-15, 31, 1.9), (1, 48, 2.4), (16, 38, 2.0), (19, 21, 1.5)], gaps=[], turn=[(2, 54, 8)]),
    'sumac_a': dict(size=(94, 78), mass=[(-25, 37, 13, 6.5), (-3, 50, 15, 7.5), (22, 41, 14, 7), (33, 24, 9, 5), (-14, 22, 10, 5)], stem=[(-24, 36, 1.7), (-3, 49, 2.0), (21, 40, 1.8), (32, 23, 1.2), (-13, 22, 1.1)], gaps=[]),
    'sumac_b': dict(size=(88, 68), mass=[(-20, 30, 13, 6.5), (3, 38, 14, 7), (25, 30, 12, 6), (-31, 15, 8, 4.5), (13, 18, 10, 5)], stem=[(-19, 29, 1.7), (3, 37, 1.9), (24, 29, 1.6), (-30, 15, 1.1), (12, 18, 1.1)], gaps=[]),
    'sumac_c': dict(size=(74, 88), mass=[(-16, 46, 13, 6.5), (9, 60, 14, 7), (20, 38, 11, 5.5), (-7, 28, 10, 5)], stem=[(-15, 45, 1.8), (8, 59, 2.1), (19, 37, 1.5), (-7, 28, 1.2)], gaps=[]),
    'holly_a': dict(size=(62, 80), mass=[(0, 50, 9, 13), (-6, 34, 13, 12), (8, 31, 13, 12), (-9, 17, 14, 11), (9, 15, 14, 11)], stem=[(0, 40, 2.4), (-7, 18, 1.4), (8, 18, 1.4)], gaps=[(1, 10, 3, 2.4, 0)]),
    'holly_b': dict(size=(74, 62), mass=[(-12, 27, 13, 13), (7, 32, 12, 12), (17, 17, 12, 11), (-16, 13, 13, 9), (2, 14, 15, 10)], stem=[(-10, 26, 1.8), (6, 30, 1.9), (15, 16, 1.4)], gaps=[(8, 8, 3.4, 2.4, -20)]),
    'holly_c': dict(size=(60, 70), mass=[(5, 41, 10, 12), (-5, 28, 12, 12), (10, 22, 12, 12), (-3, 13, 15, 10)], stem=[(4, 36, 2.1), (-5, 24, 1.5), (9, 18, 1.4)], gaps=[]),
    'juniper_a': dict(size=(98, 48), mass=[(-29, 10, 13, 8), (-11, 18, 15, 11), (9, 15, 15, 10), (28, 9, 14, 9), (-38, 5, 8, 5), (39, 5, 7, 5)], stem=[(-20, 9, 1.4), (-6, 14, 1.8), (18, 10, 1.4)], gaps=[]),
    'juniper_b': dict(size=(88, 56), mass=[(-22, 14, 14, 10), (-6, 25, 12, 13), (12, 16, 15, 11), (28, 6, 11, 6), (-31, 7, 9, 6)], stem=[(-14, 12, 1.4), (-4, 18, 1.8), (10, 12, 1.5)], gaps=[]),
    'juniper_c': dict(size=(106, 42), mass=[(-36, 5, 10, 6), (-18, 12, 14, 9), (3, 10, 14, 8), (22, 14, 13, 10), (37, 5, 9, 6)], stem=[(-22, 8, 1.4), (4, 10, 1.6), (18, 11, 1.4)], gaps=[]),
}
BSTYLE = {
    'bush': dict(crown=dict(rad=(9, 7.5), gap=10.5, under=8, step=3.4, size=('mid', 'mid', 'big'), tip=(-.8, 1.6)), bark=BARKG),
    'elder': dict(crown=dict(rad=(8.5, 6.5), gap=9.5, under=5, step=3.6, size=('mid', 'big'), tip=(-.6, 2.0), droop=.5, fill=False), bark=BARKG),
    'sumac': dict(crown=dict(rad=(9, 5), gap=9.5, under=4, step=3.2, size=('mid', 'big', 'big'), tip=(0, 2.8), droop=1.0, fill=False), bark=BARKG),
    'holly': dict(crown=dict(rad=(8, 7), gap=9.5, under=8, step=3.2, size=('mid', 'mid'), tip=(-.6, 1.6), gain=3.5), bark=BARKG),
    'juniper': dict(sunk=True, crown=dict(rad=(9, 7), gap=9.5, under=6, step=2.8, size=('dash', 'mid'), tip=(-.4, 2.4), wob=.16, droop=-.2), bark=BARKG),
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
    low = 3 if kind.startswith(('bush', 'hedge')) or kind in ('holly', 'juniper') else 0                     # their hem lies in the grass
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
    CAP.clear()
    CAP.update(wd=wd.a.copy(), cr=cr, bark=st['bark'], foot=(fx, fy), sd=sd, fruit=None)
    W.ring_out(wd)
    shaded(wd, cr, st['bark'], reach=6, seed=sd)
    bk = behind(cr, seed=sd)
    on = berries(kind, cr, sd) if kind in BERRY else cones(cr, [(fx + x, fy - y - ry * .7) for (x, y, rx, ry) in d['mass'] if rx > 10], sd) if kind == 'sumac' else None

    a = Cv(w, h)
    for q in (bk, wd, outlined(cr['leaf'], RAMP[kind])) + ((on,) if on is not None else ()):
        a.over(q)
    X4.keep_one(a)
    img = a.a
    foot = [fx, fy]
    ground = cr['m'] | wd.m
    fall = RAMP[kind] if kind not in ('holly', 'juniper') else None
    lv = fallen(AUTUMN.get(kind, fall), BSIZE, BFOOT, sd, n=5, spread=(30, 8), at=(6, 4)) if fall else np.zeros((BSIZE[1], BSIZE[0], 4), np.uint8)
    d = dict(img=img, moon=moonlit(img, cr, wd.m, sd), foot=foot, touch=touch(wd.m),
             **trimmed(under_bush(ground, wd.m, foot, sd), lv, BFOOT))
    return blown(d, 2 if kind.startswith('hedge') else 3, sd, 1.1, tips=0 if kind.startswith('hedge') else .8)


def under_bush(m, wood, foot, sd):
    """a bush's shade: its hem lies on the ground, so the shade begins at the hem and goes round it to the right"""
    k = rolled(m, foot, BSIZE, BFOOT, sd, throw=.36, fall=.13, deep=.40, most=6.5)
    s = np.zeros((BSIZE[1], BSIZE[0], 4), np.uint8)
    s[..., :3] = SHADE
    s[..., 3] = np.where(k, SH_A, 0)
    s[k & ~ndi.binary_erosion(k), 3] = SH_SOFT
    hem = m.copy()
    hem[:foot[1] - 5] = False
    s[..., 3] = np.maximum(s[..., 3], np.maximum(contact(hem, foot, BSIZE, BFOOT, reach=2), contact(wood, foot, BSIZE, BFOOT, reach=3)))
    return s


def _up_and_out(w, h, fx, fy):
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    dx, dy = (xs - fx) / (w * .30), -np.full((h, w), .75)
    n = np.hypot(dx, dy)
    return dx / n, dy / n


def berries(kind, cr, sd):
    """an elder's flat clusters of black berries hanging on red stalks, a holly's red ones close among the leaves: here a heavy bunch, there two or
    three, long stretches with none"""
    rng = np.random.default_rng(sd + 5)
    c, m, (k, b, l) = Cv(cr['leaf'].w, cr['leaf'].h), cr['m'], BERRY[kind]
    ok = ndi.binary_erosion(m, iterations=3) & ~ndi.binary_dilation(cr['hole'], iterations=2)
    if kind == 'elder':
        ok &= (cr['V'] > .15) & (cr['V'] < .75) & (cr['tone'] >= 1)
    ys, xs = np.nonzero(ok)
    got = []
    bunch = (('..r..r.', '.r.rr..', 'lb.lb.b', 'bkbbkbk', '.kbkbk.', '..kkk..'), ('.r.', 'lbb', 'bkk'), ('..r..', '.r.r.', 'lb.lb', 'bkbbk', '.kkk.'), ('r..', 'lb.', 'bkb', '.kk')) if kind == 'elder' else (
        ('.lb.', 'lbbk', 'bbkb', '.klb', '..bk'), ('lb', 'bk'), ('b.', '.l'), ('lb.', 'bkb', '.bk'), ('l',), ('.lb', 'lbk', '.k.'))      # typed, of unequal size
    want = (5 if kind == 'elder' else 9)
    for i in rng.permutation(len(ys)):
        if len(got) >= want:
            break
        y, x = ys[i], xs[i]
        n = len(got) % len(bunch)
        far = (15, 9, 13, 10)[n] if kind == 'elder' else (17, 6, 5, 11, 4, 12)[n]
        if all((y - p) ** 2 + (x - q) ** 2 > max(far, f) ** 2 for p, q, f in got):
            got.append((y, x, far))
            for j, row in enumerate(bunch[n]):
                for q, ch in enumerate(row[::1 if rng.random() < 2 else -1]):
                    if ch != '.':
                        c.px(x + q - len(row) // 2, y + j, {'r': '#8a3a44', 'l': l, 'b': b, 'k': k}[ch])
    return c


def cones(cr, at, sd):
    """a sumac's velvet cones standing in its heads of leaves: a big one, a small one, a pair; some heads have none, no two at the same height"""
    c = Cv(cr['leaf'].w, cr['leaf'].h)
    shape = (((0, 0), (-1, 0), (-1, 1), (-2, 1), (-2, 1), (-2, 1), (-1, 1), (-1, 0)), ((0, 0), (0, 0), (-1, 0), (-1, 0), (-1, 0)), ((0, 0), (-1, 0), (-1, 1), (-2, 1), (-2, 1), (-1, 1)))
    for n, (x, y) in enumerate(at):
        for (s, dx, dy) in (((0, -3, -2), (1, 4, 2)), ((2, 3, 1),), ((1, -5, 1),), ((2, 1, -1), (1, -4, 3)))[(n + sd) % 4]:
            X, Y_ = int(round(x)) + dx, int(round(y)) + dy
            o = Cv(c.w, c.h)
            for j, (a, b) in enumerate(shape[s]):
                for q in range(a, b + 1):
                    o.px(X + q, Y_ - 5 + j, '#d0604a' if q == a and j < 5 else '#9a3038' if (q + j) % 3 else '#6b2030')
            W.ring_out(o)
            c.over(o)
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
LSIZE, LFOOT = (110, 40), (44, 16)
MOSS = ['#2f3d2c', '#4a5c34', '#69793f', '#8b954e']


def _low(kind, draw, w, h, foot, seed, ring=None, flat=.34, sh=1.0, still=False, ground=(LSIZE, LFOOT), throw=.42, glow=.30, amp=3, soft=False, hot=()):
    """the layers of a small thing: draw(lean) -> its picture with that much wind; its shadow is its own shape laid down to the right"""
    def full(lean):
        c = draw(lean)
        if ring:
            W.ring_out(c) if ring == 'out' else _ring(c, ring, soft)
        return c
    c = full(0)
    _drop(c, foot[1])                                                              # no stray px in the air: what doesn't reach the ground goes
    m = c.m
    img = c.a
    w1, w2 = (img, img) if still else (_drop(full(1), foot[1]).a, _drop(full(2), foot[1]).a)       # drawn anew, bent: every blade by its own height
    (sw, sh_), (gx, gy) = ground
    s = np.zeros((sh_, sw, 4), np.uint8)
    s[..., :3] = SHADE
    k = rolled(m, foot, (sw, sh_), (gx, gy), seed + w, throw=throw, fall=flat * .5)
    s[..., 3] = np.where(k, int(SH_A * sh), 0)
    s[k & ~ndi.binary_erosion(k), 3] = int(SH_SOFT * sh)
    s[..., 3] = np.maximum(s[..., 3], contact(m, foot, (sw, sh_), (gx, gy), reach=2))

    def lit(a):
        k = a[..., 3] > 0
        big, thin = moonrim(k)
        lum = (a[..., :3] / 255.) @ np.array([.3, .59, .11])
        al = np.where(k, np.clip(.05 + glow * lum, 0, .34), 0)
        al = np.where(big & (lum > .16), .66, np.where(thin & (lum > .2), .46, al))
        tint = np.zeros((h, w, 3), np.uint8)
        tint[:] = EDGE
        if hot:                                                                    # what is ripe stands out of the dark by itself
            for q, much in hot.items():
                if isinstance(much, tuple):                                          # (it gives the light back in its own colour)
                    tint[k & (a[..., :3] == np.array(Y.rgb(q))).all(-1)] = much[1]
                    much = much[0]
                al = np.where(k & (a[..., :3] == np.array(Y.rgb(q))).all(-1), np.clip(np.maximum(al, .16 + .62 * lum) if much is None else much, 0, .95), al)
        mo = np.zeros((h, w, 4), np.uint8)
        mo[..., :3], mo[..., 3] = tint, np.round(255 * al)
        return mo
    d = dict(img=img, wind=w1, wind2=w2, moon=lit(img), foot=list(foot), touch=touch(m), **trimmed(s, np.zeros((sh_, sw, 4), np.uint8), (gx, gy)))
    if not still:
        d.update(wind_moon=lit(w1), wind2_moon=lit(w2))
    return d


def gust(lean, i, amp=3.0):
    """how far a blade's tip goes: in the full gust all of them, one a little more than the next; half way each at its own moment"""
    return (0, amp * (.85, 1.1, .95, 1.2, .8)[i % 5], amp * (.35, .7, .5, .2, .6)[i % 5])[lean]


def _drop(c, fy):
    lab, n = ndi.label(c.m, np.ones((3, 3)))
    for i in range(1, n + 1):
        if np.nonzero(lab == i)[0].max() < fy - 8:
            c.a[lab == i] = 0
    return c


def _ring(c, col, soft=False):
    """the outline; soft: only on the side away from the light, for thin leaves"""
    p = np.pad(c.m, 1)
    r = (p[:-2, 1:-1] | p[1:-1, :-2] | (p[2:, 1:-1] | p[1:-1, 2:]) & (not soft)) & ~c.m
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


# a fern: its fronds, back ones first: (dx, dy of the tip, how far it rises on its way, half width of the frond, tone)
FERNS = {
    'a': [(-4, -24, 1, 3.6, 1.4), (12, -21, 4, 3.6, 1.6), (-17, -17, 6, 3.8, 1.8), (24, -12, 9, 3.8, 2.0), (-27, -6, 11, 4.0, 2.2), (28, 0, 11, 4.0, 2.5), (-19, 4, 9, 4.0, 2.8), (4, -13, 4, 3.4, 2.6), (13, 5, 7, 4.0, 2.9)],
    'b': [(5, -26, 1, 3.6, 1.5), (-11, -21, 4, 3.6, 1.6), (18, -17, 6, 3.8, 1.8), (-25, -11, 9, 3.8, 2.0), (27, -5, 11, 4.0, 2.3), (-27, 1, 11, 4.0, 2.5), (20, 5, 8, 4.0, 2.8), (-9, 5, 7, 4.0, 2.9)],
    'c': [(-14, -20, 4, 3.6, 1.5), (3, -25, 1, 3.6, 1.6), (20, -17, 7, 3.8, 1.9), (-26, -8, 10, 3.8, 2.1), (28, -4, 11, 4.0, 2.3), (-21, 3, 10, 4.0, 2.7), (-3, -14, 3, 3.4, 2.5), (17, 5, 8, 4.0, 2.9)],
}
# last year's: every frond down, flat out over the grass in a heap, one on the other; (dx, dy of the tip, how high the heap lifts it, half width, tone);
# then the bare ribs that still stand: (x, height, lean, 1 = its tip rolled up dry)
BRACKEN = [RAMP['fern'], ['#443526', '#6d5735', '#957a48', '#b79b60', '#d0b87c', '#e4d29e', '#f2e6c0'], ['#2c2226', '#46322c', '#644734', '#80603f', '#9c7a50', '#b69566', '#ceb084']]      # rust, straw, the wet brown of the lowest
# dead bracken: its fronds, each its own line (from the root over its back to the tip), how long its leaflets hang, tone, which of the three browns; no star, no two heaps alike:
# a: two still up, one of them broken; b: laid over to the left by the wind, one up and curled in; c: a small heap
FALLEN = {
    'a': [([(1, -2), (10, -7), (20, -7), (31, 1)], 6.5, 2.0, 2), ([(-1, -2), (-5, -15), (-15, -19), (-31, -13)], 8.6, 2.4, 0), ([(2, -2), (4, -20), (12, -29), (25, -30)], 8.6, 3.0, 1), ([(0, 0), (-7, -3), (-15, -1), (-23, 4)], 5.6, 3.0, 0)],
    'b': [([(5, -1), (9, -12), (12, -22), (10, -33)], 5.6, 2.2, 2), ([(3, -1), (-1, -12), (-13, -18), (-31, -17)], 8.8, 2.6, 1), ([(4, -1), (-5, -6), (-17, -6), (-34, 2)], 7.4, 2.8, 0), ([(6, 0), (12, -3), (18, -1), (24, 4)], 5.0, 2.8, 2)],
    'c': [([(-2, -1), (-8, -7), (-16, -7), (-26, 0)], 6.6, 2.4, 2), ([(-1, -1), (3, -13), (11, -18), (25, -17)], 8.4, 2.8, 0), ([(0, 0), (6, -3), (13, -1), (19, 4)], 5.6, 3.4, 1)],
}


def bracken(c, q, ln, ramp, t, seed):
    """one dead frond: a hard rib, its leaflets two and two, a hand apart and air between them, long in the first third, short at the tip: the lower ones limp and
    hanging, the upper ones stiff, some gone, no two of a length"""
    rng = np.random.default_rng(seed + 60)
    d = np.append(0, np.hypot(np.diff(q[:, 0]), np.diff(q[:, 1])).cumsum())
    o, s, n = Cv(c.w, c.h), d[-1] * .24, 0
    P_ = []
    while s < d[-1] - 1:
        i = min(len(q) - 2, int(np.searchsorted(d, s)))
        v = q[i + 1, :2] - q[max(0, i - 1), :2]
        v = v / (np.hypot(*v) + 1e-6)
        f = (s / d[-1] - .24) / .76
        L = ln * min(1, .62 + f * 2.4) * (1 - f) ** .8 + 1.2
        for side in (1, -1):
            if rng.random() < .12:
                continue
            nx, ny = -v[1] * side, v[0] * side
            low = ny > 0
            l_ = L * rng.uniform(.70, 1.12) * (1 if low else .82)
            P_.append((q[i, 0], q[i, 1], nx + v[0] * .75, ny * .9 + v[1] * .75, l_, low, t + (.0 if low else 1.3) + rng.uniform(-.7, .7)))
        s += rng.uniform(3.2, 4.3)
    for (x, y, ux, uy, l_, low, k) in sorted(P_, key=lambda p: p[1]):
        for e in np.arange(.5, l_ + .1, .4):
            g = e / l_
            X, Y_ = x + ux * e, y + uy * e + (.42 * l_ * g * g if low else .10 * l_ * g * g)
            z = ramp[int(np.clip(round(k + .7 * g), 1, 6))]
            o.px(int(round(X)), int(round(Y_)), z)
            if g < .66:                                                              # broad toward its foot
                o.px(int(round(X)), int(round(Y_)) + 1, ramp[int(np.clip(round(k - 1), 1, 6))])
    _ring(o, ramp[0], soft=True)
    for i, (x, y, _) in enumerate(q):
        o.px(int(round(x)), int(round(y)), ramp[int(np.clip(round(t + 1.6), 0, 6))])
        if d[i] < d[-1] * .5:
            o.px(int(round(x)) + 1, int(round(y)) + (abs(q[-1, 0] - q[0, 0]) > 20) * 1, ramp[max(0, int(t) - 2)])
    c.over(o)


def frond(c, q, wd, ramp, tone, torn=0.0, seed=0, bare=.14):
    """one frond along the points q: a rib with its leaflets two and two, longest a third of the way out, each a px thick, slanting toward the tip, the
    dark of the frond showing between them; the upper ones in the light. torn: how many leaflets are gone; bare: how much of its foot is only stalk"""
    rng = np.random.default_rng(seed + 5)
    d = np.append(0, np.hypot(np.diff(q[:, 0]), np.diff(q[:, 1])).cumsum())
    tot = d[-1]
    o, web = Cv(c.w, c.h), Cv(c.w, c.h)
    s, n = tot * bare, 0
    while s < tot - .5:
        i = int(np.searchsorted(d, s))
        x, y = q[i, 0], q[i, 1]
        a, b = q[max(0, i - 2), :2], q[min(len(q) - 1, i + 2), :2]
        t = (b - a) / (np.hypot(*(b - a)) + 1e-6)
        f = (s / tot - bare) / (1 - bare)
        L = (wd + .8) * min(1, .30 + f * 2.6) * (1 - f) ** .62 + .6
        steep = abs(t[1])                                                            # a frond that points at us or away is seen narrower
        for sd in (-1, 1):
            if rng.random() < torn:
                continue
            nx, ny = -t[1] * sd, t[0] * sd
            up = ny < 0 or (abs(ny) < .25 and nx < 0)
            for e in np.arange(.7, L * (rng.uniform(.6, 1.05) if torn else 1), .5):
                X, Y_ = x + (nx + t[0] * .62) * e, y + (ny * .82 + t[1] * .62) * e + (.10 * e * e / max(1, L) if not up else 0)
                k = tone + (1.3 if up else -.1) + (.7 if e > L * .45 and up else 0) + .5 * f - (.6 if e < 1.4 else 0)
                o.px(int(round(X)), int(round(Y_)), ramp[int(np.clip(round(k), 1, 6))])
                if e < L - 1.3:
                    for (g, h) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        web.px(int(round(X)) + g, int(round(Y_)) + h, ramp[max(0, int(tone - 1.4))])
        s += 2.35
        n += 1
    for i, (x, y, _) in enumerate(q):
        o.px(int(round(x)), int(round(y)), ramp[int(np.clip(round(tone + (.2 if d[i] < tot * .25 else .9)), 1, 6))])
    web.over(o)
    return web


def fern(kind, seed):
    v, ramp = 'abc'[seed - 1], RAMP[kind]
    w, h, fx, fy = 78, 52, 38, 40
    P_ = lambda pts: curve([(x, y, 1) for x, y in pts], 16)

    def green(lean):
        out = Cv(w, h)
        ys, xs = np.mgrid[0:h, 0:w].astype(float)                                    # down in its middle it is dark
        out.on(np.hypot((xs - fx) / 9., (ys - fy + 5) / 6.) + .15 * np.sin(xs * 1.9) < 1, ramp[0])
        for i, (dx, dy, rise, wd, tone) in enumerate(FERNS[v]):
            le = gust(lean, i, 2.6) if dy < 0 else gust(lean, i, 1.2)
            x1, y1 = fx + dx + le, fy - 2 + dy
            q = P_([(fx + dx * .06, fy - 1), (fx + dx * .36 + le * .2, fy - 2 + dy * .55 - rise * .75), (fx + dx * .74 + le * .6, fy - 2 + dy * .92 - rise * .55), (x1, y1 + (1 if dy > 0 else 0))])
            o = frond(out, q, wd, ramp, tone, seed=i)
            _ring(o, ramp[0], True)
            out.over(o)
        return out

    def dead(lean):
        out = Cv(w, h)
        ys, xs = np.mgrid[0:h, 0:w].astype(float)                                    # the heap's own dark at its root
        for i, (a, b, c_, d_, k) in enumerate(((-8, 1, -1, -3, 2), (-6, 2, 3, -2, 3), (7, 2, 0, -3, 2), (8, 1, 2, 0, 3), (-3, 2, 5, 1, 4), (-9, 0, -5, -2, 3), (3, 3, 10, 2, 2), (-1, 0, 1, -4, 3))):      # last year's, gone to a brown mat round its foot: stalks crosswise
            blade(out, [(fx + a, fy + b), (fx + (a + c_) / 2., fy + (b + d_) / 2. - 1), (fx + c_, fy + d_)], BRACKEN[2], k, k + .6, .9)
        _ring(out, BRACKEN[2][1], True)
        for i, (pts, ln, tone, r) in enumerate(FALLEN[v]):
            le = gust(lean, i, 4.0 if pts[2][1] < -15 else 1.6)
            q = P_([(fx + x + le * (0, .15, .6, 1)[j], fy + y) for j, (x, y) in enumerate(pts)])
            bracken(out, q, ln, BRACKEN[r], tone, seed * 10 + i)
        if v == 'a':                                                                  # a rib that snapped, its end in the grass
            blade(out, [(fx + 7, fy), (fx + 9, fy - 8), (fx + 13, fy - 12)], BRACKEN[0], 2, 4, .8), blade(out, [(fx + 13, fy - 12), (fx + 17, fy - 7), (fx + 19, fy + 1)], BRACKEN[0], 3, 4)
        return out
    return _low(kind, green if kind == 'fern_green' else dead, w, h, (fx, fy + 1), seed, ring=ramp[0] if kind == 'fern_green' else None, soft=True, sh=.9, glow=.40)


REEDS = {   # the stems: (x at the root, dx at the tip, height, 1 = with a brown head)
    'a': [(-9, -4, 30, 0), (-6, -2, 42, 1), (-3, -5, 34, 0), (-1, 1, 47, 1), (2, 3, 36, 0), (4, 2, 41, 1), (7, 6, 33, 0), (9, 5, 26, 0), (-11, -8, 20, 0), (0, -2, 24, 0)],
    'b': [(-12, -6, 27, 0), (-8, -3, 38, 1), (-5, 1, 31, 0), (-2, -3, 44, 1), (1, 1, 34, 0), (4, 5, 27, 0), (7, 4, 37, 1), (10, 9, 28, 0), (-14, -9, 18, 0)],
    'c': [(-6, -7, 25, 0), (-4, -1, 45, 1), (0, 1, 37, 0), (2, 5, 40, 1), (5, 8, 28, 0), (-8, -9, 17, 0), (7, 3, 32, 0)],
}


def reeds(kind, seed):
    ramp = RAMP[kind]
    w, h, fx, fy = 72, 62, 34, 56

    def draw(lean):
        c = Cv(w, h)
        for i, (x, dx, up, head) in enumerate(sorted(REEDS['abc'[seed - 1]], key=lambda q: -q[2])):
            y = fy - (i * 7 % 3)
            le = gust(lean, i, 3.4)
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
        ys = np.mgrid[0:h, 0:w][0]
        c.on(ndi.binary_closing(np.pad(c.m, 3), np.ones((1, 3)))[3:-3, 3:-3] & ~c.m & (ys > fy - 10 + 3 * np.sin(np.mgrid[0:h, 0:w][1] * 1.3)), ramp[0])       # the dark between the stems, only down at their feet
        return c
    return _low(kind, draw, w, h, (fx, fy - 1), seed, ring=ramp[1], soft=True, sh=.8, glow=.42)


def grass_tuft(kind, seed):
    """a stand of long grass: blades from one root, the outer ones bent over; the gold one with its seed heads"""
    ramp, rng = RAMP[kind], np.random.default_rng(700 + seed * 13 + len(kind))
    w, h, fx, fy = 58, 42, 28, 35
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
            le = gust(lean, i, 3.2)
            blade(c, [(fx + x, y), (fx + x + dx * .25, y - up * .55), (fx + x + dx, y - up)], ramp, .6 + t, 3.4 + t, .8 if i % 3 == 0 else 0, le)
            if kind == 'tgold' and seedy:
                X, Y_ = int(round(fx + x + dx + le)), int(round(y - up))
                for (j, q, k) in ((0, 0, 6), (1, 0, 5), (1, 1, 4), (2, -1, 6), (2, 0, 4), (3, 0, 5), (3, 1, 3), (4, -1, 4), (4, 0, 3)):
                    c.px(X + q, Y_ + j - 1, ramp[k])
        return c
    return _low(kind, draw, w, h, (fx, fy - 1), seed, sh=.55)


WEEDS = {   # typed plants: a: a dock gone to seed, b: a thistle with its down, c: a low rosette with two dead stalks
    'a': dict(stalks=[(-1, -4, 22, 1), (2, 5, 26, 1), (0, 1, 17, 1)], leaves=[(-14, -3, 3), (9, -9, 3), (-7, -11, 4), (14, -2, 3), (4, 1, 4)]),
    'b': dict(stalks=[(-1, -6, 19, 2), (0, 0, 27, 2), (1, 7, 21, 2)], leaves=[(-9, -10, 3), (13, -5, 3), (-13, 0, 4), (6, 0, 4)]),
    'c': dict(stalks=[(-2, -7, 17, 1), (2, 4, 21, 2)], leaves=[(-16, -2, 3), (12, -8, 3), (-8, -9, 3), (16, 0, 4), (-9, 1, 4), (5, 1, 5)]),
}


def weeds(kind, seed):
    ramp, d = RAMP[kind], WEEDS['abc'[seed - 1]]
    w, h, fx, fy = 46, 42, 23, 36

    def draw(lean):
        c = Cv(w, h)
        for i, (x, dx, up, head) in enumerate(d['stalks']):
            le = gust(lean, i, 3.0)
            pts = [(fx + x, fy - 1), (fx + x + dx * .35, fy - up * .5), (fx + x + dx, fy - up)]
            blade(c, pts, ramp, 1.2, 3.4, .5, le)
            if head == 1:                                                         # dull brown seed up the last half of the stalk, in loose whorls
                for j in [t for t in range(0, int(up * .62)) if t % 4 != 3]:
                    f = 1 - j / up
                    X = int(round(fx + x + dx * f ** 1.4 + le * f * f))
                    for q, col in ((-1, '#9a7a4a'), (0, '#7b5c3c'), (1, '#5c4433')):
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
            _ring(o, ramp[1], True)
            c.over(o)
        return c
    return _low(kind, draw, w, h, (fx, fy), seed, ring=ramp[1], soft=True, sh=.9, glow=.40)


MUSH = {'a': [(-6, 0, 9, 5, 4), (4, 1, 13, 7, 5), (11, 3, 6, 3.4, 2.6)], 'b': [(0, 1, 15, 8, 5.4), (-9, 3, 7, 4.2, 3), (9, 3, 5, 3.2, 2.4)], 'c': [(-8, 1, 11, 5.6, 4), (2, 3, 7, 4.4, 3.2), (8, 0, 10, 5, 4), (-2, -2, 13, 5.6, 4.2)]}

MUSH_B = {'a': [(-7, 1, 6, 7, 3), (4, 0, 8, 8.4, 3.4), (12, 3, 4, 4.4, 2)], 'b': [(-10, 2, 5, 5, 2.4), (-2, -1, 10, 7.6, 3.2), (8, 2, 6, 6.8, 2.8)], 'c': [(-4, 1, 6, 8.4, 3.4), (10, 1, 9, 5.4, 2.6), (5, 4, 3, 3.6, 2.0), (-14, 3, 3, 3.0, 1.8)]}   # flat caps on short stalks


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
                    o.px(fx + x + q, fy + y - j, '#cdbb9c' if b < 0 else '#ad977c' if b < sw else '#7a675c')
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
    d = _low(kind, draw, w, h, (fx, fy + 2), seed, still=True)
    a, mo = d['img'], d['moon']
    v = (a[..., :3] / 255.) @ np.array([.3, .59, .11])
    warm = (a[..., 0].astype(int) - a[..., 2] > 40) & (a[..., 3] > 0)                   # the caps: a dark red goes black in the night by itself
    rest = (a[..., 3] > 0) & ~warm
    p = np.pad(a[..., 3] > 0, 1)
    top = warm & ~p[:-2, 1:-1] | (rest & (v < .3) & ~p[:-2, 1:-1])
    mo[top, :3] = RIME
    mo[..., 3] = np.where(top, 235, np.where(warm, np.clip(215 - v * 120, 100, 200), np.where(rest & (v > .5), 0, 20))) * (a[..., 3] > 0)
    return d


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
    _block.z = oz + np.where(hit, t0, 0) * dz                                        # how high over the ground each px of it is, 0-1
    nn = np.vstack([N, [0, 0, -1]])[face]
    return hit, np.where(hit, face, -1), nn


STONES = {   # the blocks of each, the back ones first: (x, y of its foot, half width, half depth, height, turn, seed)
    'rock_a': dict(size=(44, 34), blocks=[(-2, 0, 12, 8, 14, .8, 44), (10, 2, 5, 4, 5, .3, 7)], moss=.3),
    'rock_b': dict(size=(48, 32), blocks=[(-5, 0, 11, 8, 11, 1.1, 12), (10, 2, 6, 5, 6, .2, 5)], moss=.0),
    'rock_c': dict(size=(44, 38), blocks=[(3, -1, 11, 8, 17, .7, 21), (-9, 2, 6, 5, 7, .4, 9)], moss=.45),
    'outcrop_a': dict(size=(130, 90), blocks=[(-8, -5, 27, 17, 48, .35, 31), (25, -1, 20, 14, 29, 1.25, 63), (-34, 1, 14, 11, 21, .1, 8), (6, 6, 9, 7, 9, .6, 17)], moss=.35),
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
    rock_ = ramp
    for (x, y, rx, ry, rz, turn, sd, *lump) in d['blocks']:
        ramp = LUMP if lump else rock_                                               # a lump of the thing itself, lying before the rock it came out of
        hit, face, nn = _block(w, h, fx + x, fy + y, rx, ry, rz, turn, sd, cuts=11 if big else 9)
        l = nn @ (sun / np.linalg.norm(sun))
        ys, xs = np.mgrid[0:h, 0:w]
        foot_ = np.clip((ys - (fy + y - rz * .35)) / (rz * .5), 0, 1)
        t = 1.75 + 4.3 * l - .9 * foot_ + grain * (.75 if big else .55)
        if lump:
            t = 1.0 + 5.2 * l - .6 * foot_ + grain * .35
        k = np.clip(t, 0, 5 if lump else 6).astype(int)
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
        if lump:                                                                    # it glints where its edges catch the light
            gl = br & (l > .45) & (np.random.default_rng(sd).random((h, w)) < .30)
            o.on(gl, LUMP[6]), o.on(np.roll(gl, 1, 1) & hit & (k < 4), LUMP[5])
        elif ORE.get(kind):
            veined(kind, o, hit, nn, l, t, _block.z, sd, grain)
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
    ramp = rock_
    X4.keep_one(c)
    G = ((w + 90, 60), (w // 2 + 10, 30)) if big else (LSIZE, LFOOT)
    a = c.a
    return _low(kind, lambda lean: _asis(a), w, h, (fx, fy + max(b[1] for b in d['blocks']) - 1), seed, still=True, flat=.30, ground=G, throw=.62, glow=.07, hot=ORENIGHT.get(kind, ()))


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
    'a': dict(up=60, lean=2, leaves=[(9, -10, 9, 1.6), (17, 17, 11, 2.0), (26, -17, 2, 2.6), (33, 11, 13, 2.8), (41, -12, 9, 3.4), (47, 14, -1, 3.4)], cob=[(30, 1)]),
    'b': dict(up=66, lean=-3, leaves=[(8, 9, 7, 1.6), (18, -18, 8, 2.2), (27, 18, 0, 2.4), (36, -10, 15, 3.0), (44, 16, 9, 3.2), (52, -13, -3, 3.6)], cob=[(34, -1), (25, 1)]),
    'c': dict(up=53, lean=4, leaves=[(8, 15, 6, 1.8), (15, -9, 13, 2.0), (23, 10, 16, 2.6), (31, -19, 6, 3.0), (39, 13, 1, 3.4)], cob=[(24, -1)]),
}
def _leaf(c, x, y, dx, fall, ramp, t, le=0.0, wide=1.6):
    """a long corn leaf: up out of the stalk, over, its tip hanging; its rib light, its underside dark"""
    o = Cv(c.w, c.h)
    up = 7 if fall > 4 else 9                                                       # a leaf that hardly falls stands up stiff, one that falls far breaks over close to the stalk
    q = curve([(x, y, 1), (x + dx * .42 + le * .2, y - up, 1), (x + dx * (.85 if fall < 10 else .74) + le * .6, y - (5 if fall > 4 else 9) + fall * .4, 1), (x + dx * (1.05 if fall < 10 else .84) + le, y + fall, 1)], 14)
    n = len(q) - 1
    for i, (a, b, _) in enumerate(q):
        f = i / n
        r = wide * np.sin(np.pi * min(1, f * .8 + .2)) ** .8
        for e in range(-int(round(r * .5)), int(round(r)) + 1):
            k = t + (1.2 if e < 0 or r < .6 else .4 if e == 0 else -1.0) - (.8 if f < .15 else 0) + (.6 if .3 < f < .7 else 0)
            o.px(int(round(a)), int(round(b)) + e, ramp[int(np.clip(k, 0, 6))])
    _ring(o, ramp[1], True)
    c.over(o)


def _stalk(c, pts, ramp, w=2):
    q = curve([(x, y, 1) for x, y in pts], 20)
    o = Cv(c.w, c.h)
    for i, (x, y, _) in enumerate(q):
        node = int(round(pts[0][1] - y)) % 9 == 4
        for e in range(w):
            o.px(int(round(x)) + e, int(round(y)), ramp[(5 if e == 0 else 3 if e < w - 1 or w < 3 else 2) - ((2 if w < 3 else 1) if node else 0)])
    _ring(o, ramp[1], True)
    c.over(o)


def corn(kind, seed):
    d, ramp = CORN['abc'[seed - 1]], RAMP[kind]
    w, h, fx, fy = 56, 88, 28, 82
    at = lambda up: (fx + d['lean'] * (up / d['up']) ** 2, fy - up)

    def draw(lean):
        c = Cv(w, h)
        le = lambda i: gust(lean, i, 3.0)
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


PAPER = ['#43352b', '#6b5340', '#927654', '#b5976b', '#d1b888', '#e6d5ac', '#f5ecd0']                       # dead corn leaves: paper


def _paper(c, x, y, pts, wd, t, sway=0.0, seed=0):
    """a dead leaf: a ribbon of paper, out from its joint, bent over, hanging limp; it turns on itself on the way down, thin where one sees its edge, its other side
    dark after the turn; its tip torn"""
    n = len(pts)
    q = curve([(x, y, 1)] + [(x + a + sway * ((i + 1) / n) ** 1.6, y + b, 1) for i, (a, b) in enumerate(pts)], 14)
    o, m = Cv(c.w, c.h), len(q) - 1
    for i, (X, Y_, _) in enumerate(q):
        f = i / m
        w_ = np.cos(np.pi * (1.35 * f + .10 + .13 * (seed % 3)))
        r = max(.5, wd * .74 * (.25 + .85 * abs(w_)) * (1 - .75 * f ** 2) * min(1, .5 + f * 4))
        a, b = q[max(0, i - 1)], q[min(m, i + 1)]
        steep = abs(b[1] - a[1]) / (np.hypot(b[0] - a[0], b[1] - a[1]) + 1e-6)
        if f > .93 and i % 2:
            r *= .4
        for e in np.arange(-r, r + .01, .5):
            k = t + .9 + (.9 if w_ > 0 else -1.2) + (.9 if e < -r * .3 else -.7 if e > r * .4 else 0) - (.6 if f < .1 else 0)
            o.px(int(round(X + e * (.35 + .65 * steep))), int(round(Y_ + e * (1 - steep) * .8)), PAPER[int(np.clip(round(k), 1, 6))])
    _ring(o, PAPER[0], soft=True)
    c.over(o)


EAR = ('..hH...', '.hHHh..', '.HhHhd.', 'hHhHhhd', 'HhyYhhd', 'h.YyohH', 'H.yYo.h', '..Yyo..', '..yYo..', '...o...')            # an ear hanging tip down, its husk split and curling back


def _ear(c, x, y, s=1, rows=EAR):
    o = Cv(c.w, c.h)
    _typed(o, x - (3 if s > 0 else 3), y, [r[::s] for r in rows], {'h': PAPER[4], 'H': PAPER[6], 'd': PAPER[2], 'y': '#f3d673', 'Y': '#e2b248', 'o': '#a8762e'})
    _ring(o, PAPER[0])
    c.over(o)


def _snapped(c, x, y, ramp, w=3, torn=1):
    """the end of a stalk: cut (torn=0): one slanting stroke of the knife, the pith pale; torn: two splinters of the rind, unequal, a notch between them"""
    X, Y_ = int(round(x)), int(y)
    for q in range(w):
        if not torn:
            for j in range(w - q):
                c.px(X + q, Y_ - j, '#f0e4bc' if j == w - q - 1 else '#d8c594')
        else:
            up = (5, 0, 2)[q % 3]
            for j in range(up + 1):
                c.px(X + q, Y_ - j, '#e6d6a4' if q == 1 else ramp[5 if q == 0 else 3])


def _gripped(c, x, y, ramp, w=3):
    """a corn stalk's prop roots: short stiff feet that go out from its lowest joint into the ground"""
    for (a, b, k) in ((-1, -2, 4), (-2, -1, 3), (-3, 0, 2), (w, -2, 2), (w + 1, -1, 1), (w + 2, 0, 1), (0, 1, 2), (w - 1, 1, 1)):
        c.px(int(round(x)) + a, int(y) + b, ramp[k])


# what the binder left: a length of the row, its stalks cut a hand high, each by its own stroke. (x along the row, px toward us, height, lean, which cut)
STUBS = {
    'a': dict(row=(-20, 20), stubs=[(-16, -1, 9, -4.5, 1), (-8, 1, 20, 1.4, 1), (4, -2, 13, .4, 3), (12, 0, 15, 6.5, 1)],
              husk=[(-8, 9, -1, [(-6, -3), (-13, 2), (-17, 10)], 2.5, 2.6), (4, 5, 1, [(4, 1), (9, 4), (18, 6)], 2.4, 3.0)]),
    'b': dict(row=(-18, 21), stubs=[(-15, -1, 18, -5.0, 1), (-6, 1, 8, .6, 2), (3, 0, 15, .8, 3), (13, -1, 10, 4.0, 1)],
              husk=[(-15, 6, -1, [(-3, 1), (-6, 5), (-7, 9)], 2.2, 2.8), (3, 8, 1, [(6, -4), (12, 0), (15, 8)], 2.5, 3.0), (-6, 2, -1, [(-2, 3), (-7, 5), (-15, 5)], 2.2, 2.4)], cob=(4, 6)),
    'c': dict(row=(-21, 18), stubs=[(-18, 0, 13, -4.0, 1), (-9, -1, 8, .4, 3), (0, 1, 21, 1.6, 1), (11, -1, 11, 5.0, 2)],
              husk=[(0, 10, 1, [(7, -4), (14, 1), (17, 11)], 2.6, 2.8), (-9, 4, -1, [(-3, 0), (-6, 4), (-13, 6)], 2.2, 2.6)], down=(-14, 5, 5, 7)),
}


CUTS = {1: ('...rr', '.rPPr', 'rPPqr', 'rqqde', 'dddfg'), -1: ('rr...', 'rPPr.', 'rPPqr', 'erqqr', 'eedrr'), 2: ('..rrr', 'rrPPr', 'rPqqd', 'dddfg'), 0: ('r..r.', 'rP.qr', 'rPqqd', 'edqdg', 'eedfg'), 3: ('....r', 'r..rP', 'Pr.rq', 'rq.rd', 'eq.rd', 'eedfg', 'eedfg')}      # a stalk's end seen a little from above: the slanting oval of the cut; 0: torn; 3: split down its middle


def _cut(c, x, y, up, lean, cut, ramp):
    """one stub: round (light on its left, dark on its right), a joint in it, its cut a slanting oval of pale pith in a rim of rind"""
    o, joint, head = Cv(c.w, c.h), 3 if up < 9 else 4, CUTS[cut]
    n = up - len(head)
    for j in range(-1, up):
        X = int(np.floor(x + lean * max(0, j) / up + .5))
        for e in range(5):
            if j >= n:
                ch = head[len(head) - 1 - (j - n)][e]
                if ch == '.':
                    continue
                col = {'P': '#f6edce', 'q': '#e0cd9a', 'r': ramp[5], 'd': ramp[2], 'e': ramp[4], 'f': ramp[2], 'g': ramp[1]}[ch]
            else:
                k = (3, 4, 3 - (j + X) % 3 // 2, 2, 1)[e] - (1 if j < 2 and e < 4 else 0)     # (fibres down it)
                col = ramp[max(1, k - 1)] if j == joint else ramp[k + 1] if j == joint + 1 and e < 4 else ramp[k]
            o.px(X + e, int(y) - j, col)
    _ring(o, ramp[0], True), _ring(o, ramp[1])
    c.over(o)


def _heaped(c, x0, x1, y, at, seed, front):
    """the row's own earth, drawn up a little round each stub: a low bank, its upper edge lit, its lower edge ragged into the grass; front: the lip that lies before the stubs"""
    rng = np.random.default_rng(seed + 70)
    wob = ndi.gaussian_filter1d(rng.normal(size=200), 1.6) * 2.6
    for x in range(x0, x1 + 1):
        u = min(x - x0, x1 - x)
        end = min(1., (u + 1) / 5.)
        heap = max(max(0, 1 - ((x - s) / 4.6) ** 2) for s in at)
        top, low = (1.0 + 2.4 * heap) * end + wob[x + 60] * .3, (2.2 + 1.3 * heap) * end + wob[x + 130] * .5
        for j in range(int(np.floor(-top + .5)) + (3 + (heap < .3) if front else 0), int(np.floor(low + .5)) + 1):
            k = 1 if j > low - 1.2 else 3 if j < -top + 1.4 + heap else 2
            if not front and j < -top + 1.0 and wob[x + 20] > -.6:
                k = 4
            if (x * 7 + j * 13 + seed) % 11 == 0:
                k = max(0, k - 1)
            elif (x * 5 + j * 3 + seed) % 13 == 0:
                k = min(4, k + 1)
            c.px(c.w // 2 + x, int(y) + j, SOIL[k])


def cornstub(kind, seed):
    """a length of a cut row: four stubs a hand high in a low bank of earth, the husks gone to paper at their feet; b: a bare cob left lying, c: a stalk down before them"""
    ramp, d = RAMP[kind], STUBS['abc'[seed - 1]]
    w, h, fx, fy = 76, 48, 38, 35

    def draw(lean):
        c = Cv(w, h)
        at = [s[0] + 2 for s in d['stubs']]
        _heaped(c, *d['row'], fy, at, seed, False)
        g = lambda i, a=2.6: gust(lean, i, a)
        for (x, dy, up, le, cut) in sorted(d['stubs'], key=lambda s: s[1]):
            _cut(c, fx + x, fy + dy, up, le, cut, ramp)
            for (hx, hup, side, pts, wd, t) in d['husk']:                            # what is left of its leaves: out from the joint, over, down to the ground
                if abs(hx - x) < 2:
                    _paper(c, fx + hx + (4 if side > 0 else 0), fy + dy - hup, pts, wd, t, g(hx % 5), hx % 3)
            o = Cv(w, h)                                                             # the sheath still round its foot, split
            for (p, q, k) in (((-1, 0, 3), (-1, -1, 4), (-2, -2, 4), (-2, -3, 5)) if up > 7 else ()) + ((5, 0, 2), (5, -1, 3), (6, -2, 3)):
                o.px(fx + x + p, fy + dy + q - 1, PAPER[k])
            _ring(o, ramp[0], True)
            o.a[c.m & ~o.m] = 0
            c.over(o)
        _heaped(c, *d['row'], fy, at, seed, True)
        if 'down' in d:                                                              # a stalk that fell under the binder: joints in it, both ends cut
            x0, y0, x1, y1 = d['down']
            o = Cv(w, h)
            for i in range(22):
                X, Y_ = fx + x0 + i, fy + y0 + int(np.floor((y1 - y0) * i / 22. + .5))
                for e in range(3):
                    o.px(X, Y_ + e, '#e2cf9c' if i in (0, 21) and e < 2 else ramp[(5, 4, 2)[e] - (1 if i % 8 == 6 else 0)])
            _ring(o, ramp[0])
            c.over(o)
            _paper(c, fx + x0 + 14, fy + y0 + 2, [(4, -3), (9, -3), (14, 1)], 1.8, 3.0, 0, 1)
        if 'cob' in d:                                                               # an ear the crows have been at
            o = Cv(w, h)
            _typed(o, fx + d['cob'][0], fy + d['cob'][1] - 2, ('...yYy...', '.yYrYoyh.', 'yYoYrYohH', '.oyoYorhh', '...ooo.h.'), {'y': '#e8c860', 'Y': '#cf9c3e', 'o': '#a3702c', 'r': '#7c3f2a', 'h': PAPER[4], 'H': PAPER[6]})
            _ring(o, PAPER[0])
            c.over(o)
        return c
    return _low(kind, draw, w, h, (fx, fy + 2), seed, sh=.8, glow=.26, flat=.3, throw=.42, hot={'#f6edce': .74, '#e0cd9a': .50})


def barley(kind, seed):
    ramp, rng = RAMP[kind], np.random.default_rng(910 + seed * 17)
    w, h, fx, fy = 68, 64, 34, 56
    n = (21, 23, 18)[seed - 1]
    B = []
    for i in range(n):
        u = (i + rng.uniform(.2, .8)) / n * 2 - 1
        out = abs(u) > .72 and rng.random() < .75                                    # the outer ones lean right out, some of them down
        B.append((u * (9 if out else 11) + rng.uniform(-1, 1), u * (15 if out else 5) + rng.uniform(-1, 2), (43, 37, 47)[seed - 1] * (1 - (.45 if out else .22) * u * u) * rng.uniform(.70, 1.06), rng.uniform(0, 1.3)))
    B.sort(key=lambda b: -b[2])

    def draw(lean):
        c = Cv(w, h)
        for i, (x, dx, up, t) in enumerate(B):
            y = fy - int(round(4 * (x / 11) ** 2)) + (0, 1, -1, 2, 0, -2, 1)[i % 7]
            le = gust(lean, i, 3.4)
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


# a willow: its limbs climb and bend over, and from the back of each bend the long shoots spring outward, arch, and fall. falls = (x, height of the crest from
# the crown's middle; how far its shoots reach left, right; how long they hang; how many), the back ones first
WILLOWS = {
    'a': dict(size=(220, 214), c=(0, 112), bole=[(0, 0, 11.5), (-3, 18, 9.2), (-6, 40, 8.0), (-2, 58, 6.8)], limbs=[(42, -40, 30, 4.4, .7), (52, -10, 50, 4.6, .4), (54, 28, 42, 4.8, .5), (46, 50, 18, 4.0, .8)],
              falls=[(6, 60, -30, 26, 50, 9), (-22, 52, -30, 16, 64, 9), (34, 50, -14, 34, 62, 9), (-42, 34, -30, 12, 86, 8), (10, 46, -22, 24, 44, 8), (56, 28, -8, 28, 92, 8), (-14, 34, -18, 14, 40, 6), (34, 24, -14, 14, 58, 6)]),
    'b': dict(flip=True, size=(236, 190), c=(18, 96), bole=[(0, 0, 11.0), (5, 16, 9.0), (15, 36, 7.8), (18, 50, 6.6)], limbs=[(34, -44, 20, 4.8, .5), (48, 4, 30, 4.4, .4), (48, 40, 26, 4.6, .4), (40, 62, 2, 4.0, .6)],
              falls=[(12, 48, -34, 30, 46, 10), (44, 38, -14, 34, 56, 9), (-26, 34, -36, 14, 50, 9), (-52, 20, -26, 8, 78, 6), (18, 34, -20, 22, 34, 7), (66, 14, -6, 24, 74, 7), (46, 18, -12, 10, 44, 5)]),
    'c': dict(size=(190, 238), c=(-6, 138), bole=[(0, 0, 10.0), (-4, 24, 8.2), (-2, 52, 7.2), (-10, 80, 6.0)], limbs=[(56, 30, -4, 4.2, .7), (70, -24, 30, 4.0, .4), (74, 8, 56, 4.4, .35), (80, 32, 34, 3.4, .5)],
              falls=[(2, 66, -24, 22, 42, 8), (-20, 50, -26, 14, 72, 8), (26, 46, -10, 26, 104, 8), (-36, 26, -20, 8, 58, 5), (4, 44, -16, 18, 36, 7), (40, 14, -8, 18, 92, 6), (30, 2, -14, 8, 48, 4)]),
}


def willow(kind, seed):
    name = 'abc'[seed - 1]
    d, ramp = WILLOWS[name], RAMP[kind]
    if d.get('flip'):                                                               # typed leaning right, it leans left
        d = dict(d, c=(-d['c'][0], d['c'][1]), bole=[(-x, u, r) for x, u, r in d['bole']], limbs=[(u, -x, y, r, b) for u, x, y, r, b in d['limbs']], falls=[(-x, u, -b, -a, n, k) for x, u, a, b, n, k in d['falls']])
    footing(kind + '_' + name)
    w, h = d['size']
    fx, fy = w // 2, h - 16
    sd = 840 + seed * 19
    rng = np.random.default_rng(sd)
    cx, cy = fx + d['c'][0], fy - d['c'][1]
    bole = [(fx + x, fy - max(up, d['bole'][0][2] * .8), r) for (x, up, r) in d['bole']]
    limbs = [limb_from(bole, fy, up, (cx + ex, cy - ey), r, bow) for (up, ex, ey, r, bow) in d['limbs']]
    rts = roots(fx, fy, d['bole'][0][2], ())
    wd = timber(w, h, [bole] + limbs + rts, BARKG, sd, sink=[0] + [1.0] * len(limbs) + [1.2] * len(rts), cleft=1.5)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    own, U, V, l, P = np.full((h, w), -1), np.zeros((h, w)), np.zeros((h, w)), np.zeros((h, w)), []
    wx, wy = np.zeros((h, w)), np.ones((h, w))
    n = 0
    for f, (x, up, left, right, ln, many) in enumerate(d['falls']):
        X0, Y0 = cx + x, cy - up
        us = (np.arange(many) + rng.uniform(.2, .8, many)) / many * 2 - 1
        for u in us[np.argsort(-np.abs(us) + rng.uniform(-.3, .3, many))]:              # the outer ones behind, those that fall toward us in front
            reach = -u * left if u < 0 else u * right
            L_ = min(ln * rng.uniform(.62, 1.12), fy - 13 - Y0)                        # none quite as long as its neighbour, none on the ground
            hump = rng.uniform(3, 7) * abs(u)
            q = np.linspace(0, 1, int(L_ * 1.6) + 12)
            px = X0 + reach * (1 - (1 - np.clip(q * 1.9, 0, 1)) ** 2.2) + 1.6 * np.sin(q * 5 + n) * q + 3.0 * q * np.sign(reach) * abs(u)
            py = Y0 + 9 * u * u + 9 * u * u * np.clip(q * 2.4, 0, 1) ** 2 - hump * np.sin(np.pi * np.clip(q * 2.6, 0, 1)) + L_ * np.clip(q, 0, 1) ** 1.35
            r0 = rng.uniform(2.3, 4.2)
            depth = .20 - .44 * (f >= len(d['falls']) - 3) * (up < 48) * .5
            for i in range(len(q)):
                r = r0 * min(1, .45 + q[i] * 4) * (1.0 - .72 * max(0, q[i] - .55) / .45) * (1 + .16 * np.sin(i * .55 + n))
                a, b = int(np.floor(px[i] - r)), int(np.ceil(px[i] + r))
                y0, y1 = int(np.floor(py[i] - r * .7)), int(np.ceil(py[i] + r * .7))
                a, y0 = max(1, a), max(1, y0)
                X_, Y_ = xs[y0:y1 + 1, a:b + 1], ys[y0:y1 + 1, a:b + 1]
                inn = ((X_ - px[i]) / r) ** 2 + ((Y_ - py[i]) / (r * .7 + .3)) ** 2 <= 1
                j = min(len(q) - 1, i + 2)
                tx, ty = px[j] - px[max(0, j - 4)], py[j] - py[max(0, j - 4)] + .01
                g = np.hypot(tx, ty)
                sl = (slice(y0, y1 + 1), slice(a, b + 1))
                uu = (X_ - px[i]) / r
                val = (.56 - .92 * q[i] - .42 * uu - .20 * (px[i] - cx) / 60. + depth + .10 * np.sin(py[i] * .35 + n)) * .72
                for F, v in ((own, np.full(X_.shape, n)), (U, uu), (V, np.full(X_.shape, q[i] * 2 - 1)), (l, val), (wx, np.full(X_.shape, tx / g)), (wy, np.full(X_.shape, ty / g))):
                    F[sl][inn] = v[inn]
            P.append((X0 + reach * .8, Y0 + L_ * .4))
            n += 1
    m = own >= 0
    cr = leafing(w, h, m, own, l, U, V, np.array(P), ramp, rng, way=(wx, wy), mid=2.8, gain=2.9, step=3.0, near=1.2, inner=.04, size=('dash', 'mid'), tip=(-.4, 2.0), droop=.7, least=14, one=False)
    out = finish(kind, wd, cr, BARKG, (fx, fy + 3), sd, n=10, open_=.7)
    X = Cv(w, h)
    for q in ('img', 'wind', 'wind2'):
        X.a = out[q].copy()
        X4.keep_one(X)
        out[q] = X.a.copy()
    return out


# snags: three deaths. a: a tall spire, rotted hollow, the woodpeckers' house; b: split to its waist by lightning, the inside charred; c: a stout leaning
# stub with brackets of fungus, its old bark coming off in plates, its last limb a crooked arm
DEADS.update({
    'snag_a': dict(size=(104, 168), bole=[(0, 6, 8.4), (2, 22, 6.6), (0, 54, 5.8), (-4, 90, 5.0), (-5, 122, 4.2)], limbs=[[(1, 44, 2.8), (12, 52, 2.2), (17, 51, 1.8)], [(-3, 98, 2.4), (-15, 105, 1.9), (-20, 118, 1.2)]],
                   snap=[0], top=True, hollow=(-30, 300, 1, 1), scar=(4, 116, 62), roots=[(-17, 0, 4.0), (16, 1, 4.0)], twig=(12, 1),
                   more=[('hole', 0, 36, 9), ('hole', -3, 86, 3), ('hole', 2, 66, 2), ('hole', -1, 98, 1), ('plate', ((-4, 0), (-5, 1), (-5, 2), (-5, 2), (-5, 1), (-5, 2), (-5, 1), (-5, 0), (-4, 0), (-5, -1), (-5, -2)), 1, 24)]),
    'snag_b': dict(size=(116, 122), bole=[(0, 6, 10.6), (-1, 16, 9.0), (1, 34, 8.0), (1, 40, 5.0)], limbs=[[(-3, 32, 6.0), (-10, 52, 5.2), (-20, 74, 4.4), (-22, 88, 3.4)], [(4, 30, 5.6), (13, 44, 4.8), (22, 56, 4.0)], [(-14, 60, 2.6), (-28, 66, 2.0), (-34, 77, 1.1)]],
                   snap=[0, 1], hollow=(-30, 200, 1, 1), scar=(-6, 30, 12), roots=[(-20, 0, 4.6), (18, 0, 4.4)], twig=(12, 1), burnt=True,
                   more=[('burnt', 1, 46, 34, 4.6)]),
    'snag_c': dict(size=(108, 96), bole=[(0, 6, 11.4), (3, 16, 9.8), (9, 36, 9.0), (17, 58, 8.0)], limbs=[[(6, 32, 4.2), (-10, 42, 3.4), (-16, 54, 2.8), (-28, 56, 1.6)]],
                   snap=[], top=True, hollow=(-30, 300, 1, 1), scar=(-6, 26, 9), roots=[(-20, 0, 4.6), (18, 0, 4.4)], twig=(12, 1),
                   more=[('hole', 12, 44, 2), ('shelf', 20, 51, 1, 6), ('shelf', 15, 34, 1, 13), ('shelf', 13, 24, 1, 8), ('shelf', 4, 19, 1, 4), ('plate', ((-1, 3), (-2, 4), (-2, 5), (-2, 5), (-1, 6), (-1, 5), (0, 5), (0, 4), (0, 5), (1, 4), (1, 2)), 2, 30)]),
})
RAMP['snag'] = RAMP['deadoak']
KINDS.update(corn=corn, cornstub=cornstub, barley=barley, willow=willow, snag=deadoak)
LOGS['willow'] = dict(LOGS['maple'], roots=[(-18, 0, 3.8), (17, 1, 3.8), (4, 6, 3.0), (-8, 6, 2.8)], bark=BARKG)


# ================================================================ the player's own crops: nine kinds, four pictures each (seedling, young, nearly, ripe), a tile wide
CROPW = {'leaf': ['#1f3329', '#2d4b34', '#416a3c', '#5c8a45', '#80a853', '#a7c36c', '#cbd98f'], 'blue': ['#22363d', '#30525a', '#46746f', '#659585', '#8bb39d', '#b2ceb6', '#d8e6d2'],
         'late': ['#3b3526', '#58502d', '#7c7034', '#9e9040', '#bcaa55', '#d3c278', '#e6dba2'], 'post': ['#3a2a26', '#5a4030', '#7d5b3e', '#a07a52', '#c09c70']}
CROPS = ('turnip', 'carrot', 'potato', 'cabbage', 'pumpkin', 'barley', 'corn', 'hops', 'grapes')


def _typed(c, x, y, rows, pal):
    for j, r in enumerate(rows):
        for q, ch in enumerate(r):
            if ch != '.':
                c.px(int(round(x)) + q, int(round(y)) + j, pal[ch])


def lf(c, pts, wd, ramp, t, p=1.0, lobes=0, depth=0., rib=1.3, two=.9, up=.6, edge=1, blunt=.75, barb=0.0):
    """one leaf along a curve: wd = half its width at the widest (p > 1: further out), the half that faces the light a step up, the other a step down, the rib pale;
    lobes: how many a side, depth: how deep they are cut; barb: they point forward (a feather); edge: the ramp's step for its outline, None = none"""
    o = Cv(c.w, c.h) if edge is not None else c
    q = curve([(x, y, 1) for x, y in pts], 14)
    n = len(q) - 1
    for i, (x, y, _) in enumerate(q):
        f = i / n
        a, b = q[max(0, i - 1)], q[min(n, i + 1)]
        d = np.hypot(b[0] - a[0], b[1] - a[1]) + 1e-6
        ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
        nx, ny = -uy, ux
        if nx * -.62 + ny * -.78 < 0:
            nx, ny = -nx, -ny
        r = wd * max(0, np.sin(np.pi * min(1, .04 + .96 * f) ** p)) ** blunt
        if lobes:
            r *= 1 - depth * ((f * lobes) % 1)
        for e in np.arange(-r, r + .01, .5):
            k = t + (two if e > .45 else -two if e < -.45 else 0) + up * (f - .5)
            o.px(int(round(x + nx * e + ux * abs(e) * barb)), int(round(y + ny * e + uy * abs(e) * barb)), ramp[int(np.clip(round(k), 1 if edge is not None else 0, 6))])
    if rib:
        for i, (x, y, _) in enumerate(q[:int(n * .86)]):
            o.px(int(round(x)), int(round(y)), ramp[int(np.clip(round(t + rib), 0, 6))])
    if edge is not None:
        _ring(o, ramp[edge])
        c.over(o)


def palm(c, x, y, r, ang, ramp, t, fan=1.0, wide=.27, edge=0, n=3):
    """a leaf cut like a hand (hop, vine, pumpkin): the middle finger longest; ang: where it points, 0 = up, + = to the right"""
    o = Cv(c.w, c.h)
    L = [(s * fan * k, 1 - .17 * k) for k in ((2, 1) if n == 5 else (1,)) for s in (1, -1)] + [(0, 1.0)]
    for (da, ln) in L:
        a = ang + da
        lf(o, [(x, y), (x + np.sin(a) * r * ln * .55, y - np.cos(a) * r * ln * .55), (x + np.sin(a) * r * ln, y - np.cos(a) * r * ln)], r * wide, ramp, t + (.5 if np.sin(a) * -.6 + np.cos(a) * .8 > .4 else -.5), p=1.1, edge=None, rib=0, two=.5, up=.3)
    for (da, ln) in L:
        a = ang + da
        for q in np.arange(.8, r * ln * .72, .6):
            o.px(int(round(x + np.sin(a) * q)), int(round(y - np.cos(a) * q)), ramp[int(np.clip(round(t + 1.5), 0, 6))])
    _ring(o, ramp[edge])
    c.over(o)


SOIL = ['#4a322e', '#573c36', '#6b4a3c', '#805b45', '#986f51']                       # the field's own earth (valley3.js V3SOIL)


def earth(c, x, y, half, high, seed, crumbs=3, over=True):
    """a little earth drawn up in front of what grows in it: thick in the middle, uneven, lit on its left; single crumbs beside it"""
    rng = np.random.default_rng(seed + 900)
    if not over:                                                                    # round the plant's foot, never on its leaves
        o = Cv(c.w, c.h)
        earth(o, x, y, half, high, seed, crumbs)
        o.a[c.m] = 0
        return c.over(o)
    for q in range(-half, half + 1):
        u = q / (half + .6)
        t = int(round(high * (1 - u * u) + rng.uniform(-.7, .5)))
        for j in range(0, t + 1):
            k = 3 if j == t else 2 if j else 1
            if j == t and q < half * .3 and rng.random() < .5:
                k = 4
            c.px(x + q, y - j + (1 if abs(u) < .55 else 0), SOIL[k])
    for i in range(crumbs):
        q = int(rng.integers(half, half + 5)) * (1 if i % 2 else -1)
        c.px(x + q, y + int(rng.integers(-1, 2)), SOIL[4]), c.px(x + q + 1, y + 1, SOIL[1])


def sunk_in(o, x, y, r, seed):
    """what of a round thing the soil hides: its line bows toward us as the thing's own girth does, uneven, with crumbs lying against it"""
    rng = np.random.default_rng(seed + 77)
    for q in range(-int(r) - 3, int(r) + 4):
        u = min(1.0, abs(q) / (r + .8))
        cut = int(round(y + 1.2 - (.42 * r) * u ** 2.2 + rng.uniform(-.55, .55)))
        o.a[cut + 1:, x + q] = 0
        if o.a[cut, x + q, 3] or u < .97:
            o.px(x + q, cut + 1, SOIL[0] if u < .8 else SOIL[1])
            o.px(x + q, cut + 2, SOIL[(4, 3, 3, 2)[int(rng.integers(0, 4))]])
            if rng.random() < .3:
                o.px(x + q, cut + 1, SOIL[4]), o.px(x + q, cut + 2, SOIL[2])


def _ball(c, x, y, rx, ry, ramp, lift=0.0, sunk=None, ring=True):
    """a round thing lit from the upper left; sunk: nothing of it below that row"""
    o = Cv(c.w, c.h)
    for j in range(-int(ry) - 1, int(ry) + 2):
        for q in range(-int(rx) - 1, int(rx) + 2):
            u, v = q / rx, j / ry
            if u * u + v * v <= 1.0 and (sunk is None or y + j <= sunk):
                nz = np.sqrt(1 - u * u - v * v)
                o.px(int(round(x + q)), int(round(y + j)), ramp[int(np.clip(2.6 + 2.9 * (-.52 * u - .62 * v + .45 * nz - .12) + lift, 0, len(ramp) - 1))])
    if ring:
        W.ring_out(o)
    c.over(o)


PUMPK = {2: ['#26352a', '#384b2f', '#526536', '#71813f', '#929a4e', '#b2b466', '#cfcb88'], 3: ['#5a2320', '#8a3522', '#b84e24', '#d96e2c', '#ea9040', '#f3b25e', '#f9d48e']}
ROOT = {'turnip': ['#4c2a45', '#74405f', '#ab6f8c', '#d6b0bc', '#ecd6d3', '#f7ebe0', '#fffaf0'], 'carrot': ['#6b2a1e', '#a5431f', '#cf6526', '#ec8a34', '#f7ab52', '#fbc97d', '#fde4b0'],
        'tuber': ['#6a4024', '#a06a35', '#d09a52', '#ecc27a', '#f8dc9e', '#ffeec4', '#fff8e2']}
HEAD = ['#3d6256', '#5a8767', '#7fa87a', '#a6c592', '#c9dcab', '#e2edc6', '#f4f8e0']                      # a cabbage's heart
CONE = {'h': '#c3cf78', 'l': '#eaeeae', 'd': '#8a9a49', 'e': '#5b6b36'}
BERRIES = {2: {'a': '#c4d68c', 'k': '#86a356', 'b': '#56713e'}, 3: {'a': '#b99ae0', 'k': '#7a4fa6', 'b': '#472a68'}}
FLOWER = {'w': '#f6f0f4', 'y': '#eebf4c', 'v': '#c4b0d0', 'g': '#5c8a45'}
HOT = tuple(ROOT['turnip'][3:]) + tuple(ROOT['carrot'][2:]) + tuple(ROOT['tuber'][2:]) + tuple(HEAD[3:]) + tuple(CONE[q] for q in 'hl') + ('#d96e2c', '#ea9040', '#f3b25e', '#f9d48e', '#f3d673', '#e2b248')      # what is ripe: the moon finds it first


def _turnip(c, fx, fy, stage, G):
    if stage == 0:                                                                  # two heart-shaped seed leaves, flat over the soil
        for s, t in ((1, 3), (-1, 4)):
            lf(c, [(fx, fy - 1), (fx + s * 3, fy - 4), (fx + s * 7, fy - 5)], 2.5, G, t, p=1.35, edge=0)
        return earth(c, fx, fy, 3, 1, 1, 2)
    T = {1: [(-4, -13, 2.3, 2.4, 0), (6, -11, 2.3, 2.6, 1), (-10, -7, 2.3, 3.2, 1), (10, -4, 2.2, 3.0, 2), (0, -8, 2.2, 4, 0)],
         2: [(3, -21, 2.9, 2.2, 0), (-8, -18, 2.9, 2.6, 0), (12, -15, 2.9, 2.6, 1), (-14, -10, 2.8, 3.2, 1), (14, -7, 2.6, 3.0, 2), (-3, -13, 2.8, 3.8, 0)],
         3: [(-3, -28, 3.4, 2.0, 0), (9, -25, 3.3, 2.2, 0), (-13, -22, 3.3, 2.6, 0), (16, -17, 3.2, 2.6, 1), (-17, -12, 3.2, 3.2, 2), (18, -7, 2.8, 3.4, 3), (2, -19, 3.2, 3.6, 0)]}[stage]
    top = fy - (1, 1, 6, 9)[stage]
    if stage > 1:                                                                   # the root's shoulder: purple where the sun got at it, white below, the rest in the soil
        r = (0, 0, 5.6, 8.2)[stage]
        o = Cv(c.w, c.h)
        _ball(o, fx, fy - (0, 0, 1.2, 2)[stage], r, r * .86, ROOT['turnip'], sunk=fy + 2, ring=False)
        ys = np.mgrid[0:c.h, 0:c.w][0]
        xs = np.mgrid[0:c.h, 0:c.w][1]
        line = top + (0, 0, 3.2, 3.8)[stage] + 1.0 * np.sin(xs * 1.1 + 1) - .035 * (xs - fx) ** 2 * (1.6 if stage == 2 else 1)
        for q, z in ((6, 3), (5, 3), (4, 3), (3, 2), (2, 1), (1, 0)):
            o.on(o.m & (ys < line) & (o.a[..., :3] == np.array(Y.rgb(ROOT['turnip'][q]))).all(-1), ('#5a2f56', '#7d4070', '#a3588c', '#c77fab')[z])
        W.ring_out(o)
        sunk_in(o, fx, fy, r, stage)
        c.over(o)
        earth(c, fx, fy + 2, int(r), 0, stage, 4)
        for q in range(-2, 3):
            c.px(fx + q, top + (0 if abs(q) < 2 else 1), G[1])
    for i, (dx, dy, r, t, sag) in enumerate(T):                                     # leaves with torn sides, on bare stalks, no two alike
        y0 = top + (0 if stage > 1 else 0)
        lf(c, [(fx + dx * .06, y0), (fx + dx * .30, y0 + dy * .62), (fx + dx * .74, y0 + dy * 1.0), (fx + dx, y0 + dy + 1 + sag * 2.2)], r, YEL if stage == 3 and dx == 18 else G, t, p=1.55, lobes=(3, 4, 4)[stage - 1], depth=.42, barb=.35, edge=0)
    if stage == 1:
        earth(c, fx, fy, 3, 1, 4, 3)


CARROTG = ['#22382a', '#35542f', '#4e7636', '#6f9a42', '#96bb52', '#bdd56c', '#dcea9a']


def _plume(c, x, y, tip, wd, G, t):
    """a carrot's frond: a long bare stalk, then a feather: pairs of thin leaflets with air between them, long low down, short at the tip, each with a tooth of its own"""
    dx, dy = tip
    pts = [(x, y), (x + dx * .30, y + dy * .50), (x + dx * .70, y + dy * .94), (x + dx, y + dy + abs(dx) * .30)]
    q = curve([(a, b, 1) for a, b in pts], 16)
    n = len(q) - 1
    o = Cv(c.w, c.h)
    for i, (a, b, _) in enumerate(q):
        (c if i < n * .30 else o).px(int(round(a)), int(round(b)), G[int(np.clip(t + 1.4, 0, 6))])
    s, last = 0., -9.
    for i in range(1, n + 1):
        (a0, b0), (a, b) = q[i - 1][:2], q[i][:2]
        d = np.hypot(a - a0, b - b0) + 1e-6
        s += d
        if i < n * .34 or s - last < 3.5:
            continue
        last = s
        ux, uy = (a - a0) / d, (b - b0) / d
        f = (i / n - .34) / .66
        ln = wd * (1 - .66 * f) * (.75 if f < .08 else 1)
        for side in (1, -1):
            nx, ny = -uy * side * .80 + ux * .60, ux * side * .80 + uy * .60
            hi = nx * -.62 + ny * -.78 > .1
            for e in np.arange(.6, ln + .1, .5):
                X, Y_ = int(round(a + nx * e)), int(round(b + ny * e))
                k = int(np.clip(round(t + (.8 if hi else -.6) + (.9 if e > ln * .55 else 0)), 1, 6))
                o.px(X, Y_, G[k])
                if e < .82 * ln:                                          # broad in its middle
                    o.px(X, Y_ + 1, G[max(1, k - 1)])
    _ring(o, G[0], soft=True)
    c.over(o)


def _carrot(c, fx, fy, stage, G):
    if stage == 0:                                                                  # two threads, like grass that split, and the first tiny feather
        for (dx, dy, k) in ((-5, -7, 4), (5, -8, 3)):
            blade(c, [(fx, fy), (fx + dx * .2, fy + dy * .6), (fx + dx, fy + dy)], G, k, k + 1)
        _typed(c, fx - 1, fy - 9, ('.5.', '545', '.4.', '.3.', '.3.', '.3.', '.3.', '.3.', '.3.'), {q: G[int(q)] for q in '345'})
        _ring(c, G[0])
        return earth(c, fx, fy, 3, 1, 2, 2)
    T = {1: [(3, -15, 3.2, 2.6), (-9, -10, 3.2, 3), (10, -7, 3.0, 3)],
         2: [(-5, -23, 4.2, 2.2), (8, -20, 4.2, 2.4), (-14, -13, 4.0, 3), (15, -9, 3.8, 3), (1, -15, 3.8, 3.8)],
         3: [(4, -29, 5.0, 2.0), (-9, -25, 5.0, 2.2), (15, -21, 4.8, 2.6), (-18, -14, 4.6, 3), (19, -8, 4.2, 3), (-4, -17, 4.4, 3.8), (7, -12, 3.6, 3.8)]}[stage]
    top = fy - (0, 1, 3, 7)[stage]
    if stage > 1:
        r = (0, 0, 3.4, 5.8)[stage]
        _ball(c, fx, fy + (0, 0, 1, 1)[stage], r, r * (1.1 if stage == 2 else 1.32), ROOT['carrot'], sunk=fy + 2)
        sunk_in(c, fx, fy, r, 3)
        if stage == 3:
            for (x, y, n) in ((-3, -1, 3), (1, -3, 3), (2, 0, 2)):                    # the rings round a carrot's neck
                for q in range(n):
                    c.px(fx + x + q, fy + y, ROOT['carrot'][2])
        earth(c, fx, fy + 2, int(r), 0, stage + 5, 4)
        for q in range(-1, 2):
            c.px(fx + q, top, G[1])
    for i, (dx, dy, wd, t) in enumerate(T):
        _plume(c, fx + np.sign(dx) * ((abs(dx) > 6) + (abs(dx) > 12 and stage == 3)), top, (dx, dy), wd, YEL if stage == 3 and dx == 19 else G, t)
    if stage == 1:
        earth(c, fx, fy, 3, 1, 7, 3)


def _spray(c, x, y, tip, n, r, ramp, t, sag=0.0):
    """a potato's leaf: round leaflets in pairs along a stalk, the last one the biggest"""
    dx, dy = tip
    q = curve([(x, y, 1), (x + dx * .4, y + dy * .75, 1), (x + dx, y + dy + sag, 1)], 14)
    m = len(q) - 1
    o = Cv(c.w, c.h)
    for a, b, _ in q:
        o.px(int(round(a)), int(round(b)), ramp[int(np.clip(t, 0, 6))])
    _ring(o, ramp[0])
    c.over(o)
    for j in range(n):
        f = .42 + .42 * j / max(1, n - 1)
        a, b = q[int(f * m)][:2]
        for s in (1, -1):
            nx, ny = (-dy, dx) if s > 0 else (dy, -dx)
            d = np.hypot(nx, ny) + 1e-6
            nx, ny = nx / d, ny / d
            hi = nx * -.62 + ny * -.78 > 0
            lf(c, [(a, b), (a + nx * r * 1.0 + dx / d * 1.2, b + ny * r * .9 + dy / d * 1.2), (a + nx * r * 2.0 + dx / d * 2.4, b + ny * r * 1.7 + dy / d * 2.4)], r * .62, ramp, t + (.4 if hi else -.6), p=1.0, rib=0, two=.7, edge=0)
    a, b = q[-1][:2]
    a0, b0 = q[int(m * .8)][:2]
    d = np.hypot(a - a0, b - b0) + 1e-6
    lf(c, [(a0, b0), (a + (a - a0) / d * r * .6, b + (b - b0) / d * r * .6), (a + (a - a0) / d * r * 1.7, b + (b - b0) / d * r * 1.7)], r * .86, ramp, t + .4, p=1.0, rib=1.2, two=.9, edge=0)


def _potato(c, fx, fy, stage, G):
    if stage == 0:                                                                  # a tight whorl of round leaves pushing the soil up
        earth(c, fx, fy, 6, 2, 3, 4)
        for (dx, dy, r, t) in ((-3, -6, 2.0, 2.6), (3, -7, 2.0, 2.8), (-6, -3, 1.9, 3.4), (6, -3, 1.9, 3.2), (0, -3, 2.1, 4.2)):
            lf(c, [(fx, fy - 2), (fx + dx * .6, fy - 2 + dy * .6), (fx + dx, fy - 1 + dy)], r, G, t, p=1.2, rib=0, edge=0)
        return
    if stage < 3:
        if stage == 1:                                                              # its stems: thick, pale, seen under the leaves
            for (x, y) in ((-8, -8), (9, -7), (1, -12)):
                for q in (0, 1):
                    blade(c, [(fx + q, fy), (fx + x * .3 + q, fy + y * .6), (fx + x + q, fy + y)], ['#3f5b35', '#7f9d50', '#b6c97a'], 2 - q, 2 - q)
            _ring(c, G[0])
        T = {1: [(1, -15, 1, 2.8, 2.4, 0), (-10, -11, 1, 2.7, 3, 1), (11, -10, 1, 2.7, 3, 1)],
             2: [(-5, -20, 2, 3.0, 2.0, 0), (6, -19, 2, 3.0, 2.2, 0), (-13, -13, 2, 3.0, 2.8, 2), (13, -12, 2, 3.0, 2.8, 2), (0, -14, 1, 3.0, 3.4, 0), (-9, -5, 1, 2.8, 3.6, 2), (9, -5, 1, 2.8, 3.6, 2)]}[stage]
        if stage == 2:                                                              # its flowers stand over the leaves on a stalk of their own
            for (x, y) in ((-3, -26), (7, -24)):
                blade(c, [(fx, fy - 14), (fx + x * .8, fy + y * .8), (fx + x, fy + y + 1)], G, 3, 4)
        for (dx, dy, n, r, t, sag) in T:
            _spray(c, fx + np.sign(dx) * 1, fy - 1, (dx, dy), n, r, G, t, sag)
        if stage == 2:
            for (x, y) in ((-3, -26), (7, -24)):
                o = Cv(c.w, c.h)
                _typed(o, fx + x - 3, fy + y - 2, ('.ww....', 'wwww.w.', '.wywww.', 'wwwvyww', '.wv.wv.'), FLOWER)
                _ring(o, G[0])
                c.over(o)
        return earth(c, fx, fy, 5 + 2 * stage, 1 + stage // 2, 8, 4)
    D = ['#4a3a2a', '#6a5230', '#8c6f3c', '#ab8d4c', '#c4a862', '#d8c182', '#e8d8a8']
    M = CROPW['late']
    for (dx, dy, r, t, R_) in ((-13, -9, 2.6, 2.6, D), (12, -11, 2.6, 2.4, D), (3, -14, 2.6, 2.6, M), (-5, -12, 2.6, 3.2, G)):       # the tops have gone down: brown stalks fallen aside, two still green
        _spray(c, fx, fy - 5, (dx, dy), 1, r, R_, t, 5 if R_ is D else 2)
    earth(c, fx, fy + 1, 14, 6, 12, 6)                                              # the ridge has cracked open, dark inside
    for q in range(-8, 9):
        for j in range(0, 3 - abs(q) // 5):
            c.px(fx + q, fy - 2 + j - (q % 3 == 0), SOIL[0])
    for (x, y, rx, ry, in_) in ((-9, -4, 4.8, 3.8, 1), (7, -5, 4.4, 3.8, 1), (12, 0, 3.0, 2.4, 1), (-1, 0, 6.2, 4.2, 0)):     # three still half in the earth, the biggest rolled out in front, clean
        o = Cv(c.w, c.h)
        _ball(o, fx + x, fy + y, rx, ry, ROOT['tuber'], lift=.5 if not in_ else -.2)
        if in_:
            sunk_in(o, fx + x, fy + y + 1, rx, x + 20)
        else:
            for (p, q) in ((-3, -1), (2, 0), (0, 2), (4, -1)):                        # its eyes
                o.px(fx + x + p, fy + y + q, ROOT['tuber'][2])
        c.over(o)
    for q, h_ in ((-14, 1), (-13, 2), (-12, 1), (9, 1), (15, 1), (16, 1)):
        for j in range(h_):
            c.px(fx + q, fy + 2 - j, SOIL[3 if j == h_ - 1 else 2])


YEL = ['#2f3d33', '#4b5d3c', '#6e804a', '#929c58', '#b0b46c', '#ccca8a', '#e4e2b4']                        # a leaf going yellow


def _spoon(c, x, y, rx, ry, base, ramp, t, seed=0, veins=5, edge=0):
    """a cabbage leaf seen at a slant: a round cupped blade, its rim wavy and pale, its veins running out from where it is held"""
    o = Cv(c.w, c.h)
    bx, by = base
    yy, xx = np.mgrid[0:c.h, 0:c.w].astype(float)
    th = np.arctan2((yy - y) / ry, (xx - x) / rx)
    R = np.hypot((xx - x) / rx, (yy - y) / ry) / (1 + .05 * np.sin(5 * th + seed) + .035 * np.sin(8 * th + 2 * seed))
    k = t + 1.0 * (-.55 * (xx - x) / rx - .65 * (yy - y) / ry) + .5 * np.hypot(xx - bx, yy - by) / (rx + ry)
    m = R <= 1
    for q in range(7):
        o.on(m & (np.clip(np.round(k), 1, 6).astype(int) == q), ramp[q])
    a0 = np.arctan2(y - by, x - bx)
    ln = np.hypot(x - bx, y - by)
    for i in range(veins):
        a = a0 + (i - (veins - 1) / 2) * 1.5 / max(1, veins - 1)
        far = (ln + min(rx, ry)) * (1 if i == veins // 2 else .86)
        for e in np.arange(0, far, .6):
            X, Y_ = int(round(bx + np.cos(a) * e)), int(round(by + np.sin(a) * e * (1.0)))
            if 0 <= X < c.w and 0 <= Y_ < c.h and m[Y_, X] and R[Y_, X] < .86:
                o.px(X, Y_, ramp[int(np.clip(round(k[Y_, X] + (1.4 if i == veins // 2 else 1)), 1, 6))])
    rim = m & (R > .80) & ((xx - x) * -.55 / rx + (yy - y) * -.65 / ry > .15)
    o.on(rim, ramp[min(6, int(t) + 2)])
    _ring(o, ramp[edge])
    c.over(o)


def _cabbage(c, fx, fy, stage, B):
    if stage == 0:                                                                  # thick blue-green, three short spoons
        for (x, y, rx, ry, t) in ((5, -6, 3.4, 2.6, 2.6), (-5, -5, 3.6, 2.6, 3.4), (0, -3, 2.6, 2.2, 4)):
            _spoon(c, fx + x, fy + y, rx, ry, (fx, fy - 1), B, t, x, veins=1)
        return earth(c, fx, fy, 3, 1, 5, 2)
    if stage == 1:                                                                  # two big leaves, a smaller one behind, one gone down on the soil, a young one standing rolled in the middle
        for (x, y, rx, ry, t) in ((5, -13, 5.2, 4.0, 2.0), (-7, -10, 7.0, 5.2, 2.6), (11, -5, 6.2, 3.6, 2.4)):
            _spoon(c, fx + x, fy + y, rx, ry, (fx, fy - 4), B, t, x, veins=3, edge=1)
        lf(c, [(fx, fy - 2), (fx - 1, fy - 9), (fx + 1, fy - 15)], 2.6, B, 4.2, p=1.2, rib=1.6, edge=1)
        _spoon(c, fx - 4, fy - 2, 5.4, 3.0, (fx + 1, fy - 3), B, 3.2, 3, veins=3, edge=1)
        _ring(c, B[0])
        return earth(c, fx + 1, fy + 2, 5, 1, 6, 3, over=False)
    if stage == 2:                                                                  # it stands up and begins to close
        for (x, y, rx, ry, t) in ((5, -19, 8.0, 4.6, 1.7), (-9, -14, 6.8, 6.2, 2.3), (12, -10, 5.4, 6.0, 2.0)):
            _spoon(c, fx + x, fy + y, rx, ry, (fx, fy - 6), B, t, x, veins=5, edge=1)
        _heart(c, fx + 1, fy - 11, 6.6, 6.0)
        for (x, y, rx, ry, t) in ((-7, -3, 8.2, 4.4, 3.0), (7, -2, 6.0, 3.4, 2.6)):
            _spoon(c, fx + x, fy + y, rx, ry, (fx + x * .2, fy), B, t, x, veins=3, edge=1)
        _ring(c, B[0])
        return earth(c, fx, fy + 2, 7, 1, 6, 3, over=False)
    for (x, y, rx, ry, t) in ((-6, -21, 9.6, 5.0, 1.8), (8, -19, 7.4, 5.8, 1.5), (-13, -9, 6.0, 6.4, 2.6), (13, -8, 5.6, 7.2, 1.9)):
        _spoon(c, fx + x, fy + y, rx, ry, (fx, fy - 8), B, t, x, veins=5, edge=1)
    _heart(c, fx, fy - 12, 11.6, 10.4, folded=.42)
    for (x, y, rx, ry, t) in ((10, -2, 7.4, 3.8, 3.4), (-7, -1, 10.6, 4.6, 3.0)):               # the lowest two, folded back over the soil in front of it; the one on the right has begun to go yellow
        _spoon(c, fx + x, fy + y, rx, ry, (fx + x * .1, fy + 1), YEL if x > 0 else B, t, x, veins=3 if x > 0 else 5, edge=1)
    _ring(c, B[0])
    return earth(c, fx + 2, fy + 3, 9, 0, 6, 4, over=False)


def _heart(c, x, y, rx, ry, folded=0):
    """the closed heart: one ball, its veins running up from its foot and forking; folded: how far the next leaf still lies over its right shoulder"""
    o = Cv(c.w, c.h)
    _ball(o, x, y, rx, ry, HEAD, ring=False)
    m = o.m.copy()
    lum = lambda k: [Y.rgb(q) for q in HEAD].index(tuple(int(z) for z in k))
    def vein(pts, up):
        for (a, b, _) in curve([(x + u * rx, y + v * ry, 1) for u, v in pts], 9):
            X, Y_ = int(round(a)), int(round(b))
            if m[Y_, X]:
                o.px(X, Y_, HEAD[min(6, lum(o.a[Y_, X, :3]) + up)])
                if up > 1 and m[Y_, X + 1]:
                    o.px(X + 1, Y_, HEAD[max(1, lum(o.a[Y_, X + 1, :3]) - 1)])
    vein([(-.05, 1.0), (-.14, .25), (-.22, -.55)], 2)
    vein([(-.10, .55), (-.45, .15), (-.72, -.30)], 1)
    vein([(-.16, .10), (.12, -.25), (.24, -.68)], 1)
    _ring(o, HEAD[0])
    c.over(o)
    if folded:                                                                      # the leaf that hasn't quite let go of it: from the right, over the shoulder, its rim turned back
        o = Cv(c.w, c.h)
        yy, xx = np.mgrid[0:c.h, 0:c.w].astype(float)
        u, v = (xx - x) / rx, (yy - y) / ry
        k = (u * u + v * v < 1.12) & (u > folded + .34 * v * v + .10 * np.sin(v * 7))
        B = CROPW['blue']
        t = 4.4 - 1.5 * u - .9 * v
        for q in range(2, 6):
            o.on(k & (np.clip(np.round(t), 2, 5).astype(int) == q), B[q])
        rim_ = k & ~np.roll(k, 1, 1)
        o.on(rim_ | np.roll(rim_, 1, 1) & k & (v < 0), B[6])
        for (p, q) in (((1.02, .5), (.62, -.35)), ((1.0, .1), (.74, -.62))):
            for e in np.linspace(0, 1, 14):
                X, Y_ = int(round(x + (p[0] + (q[0] - p[0]) * e) * rx)), int(round(y + (p[1] + (q[1] - p[1]) * e) * ry))
                if k[Y_, X]:
                    o.px(X, Y_, B[5])
        _ring(o, B[1])
        c.over(o)


def _pumpkin(c, fx, fy, stage, G):
    if stage == 0:                                                                  # two thick seed leaves, bigger than anybody else's, the first real one between them
        lf(c, [(fx, fy - 1), (fx + 4, fy - 6), (fx + 10, fy - 6)], 3.0, G, 2.8, p=1.3, edge=0)
        lf(c, [(fx, fy - 1), (fx - 4, fy - 6), (fx - 10, fy - 5)], 3.0, G, 3.8, p=1.3, edge=0)
        palm(c, fx, fy - 4, 6, .1, G, 4, edge=0)
        return earth(c, fx, fy, 4, 1, 9, 3)
    V = ['#33452c', '#5c7a3c', '#87a04c']
    def vine(pts):
        q = curve([(fx + x, fy + y, 1) for x, y in pts], 12)
        for (a, b, _) in q:
            c.px(int(round(a)), int(round(b)), V[2]), c.px(int(round(a)), int(round(b)) + 1, V[1]), c.px(int(round(a)), int(round(b)) + 2, V[0])
    def bloom(x, y):
        o = Cv(c.w, c.h)
        _typed(o, fx + x - 4, fy + y - 5, ('...yyy...', '.yyYYYyy.', 'yYYYOYYYy', 'yYYOOOYYy', '.YYYOYYY.', '..YYYYY..', '...ggg...'), {'y': '#f8d868', 'Y': '#eeaa38', 'O': '#b8662a', 'g': G[3]})
        _ring(o, '#5a3a22')
        c.over(o)
    if stage == 1:
        vine([(-17, -2), (-7, -1), (2, -2), (17, -4)])
        for (x, y, r, a, t) in ((6, -4, 10, .5, 2.4), (-7, -4, 11, -.4, 3), (14, -3, 7, 1.3, 3.2)):
            palm(c, fx + x, fy + y, r, a, G, t, n=5, fan=1.0, wide=.25)
        bloom(0, 0)
        return
    if stage == 2:
        vine([(-19, -4), (-8, -1), (3, -2), (18, -2)])
        for (x, y, r, a, t) in ((-3, -9, 12, -.15, 2.2), (9, -8, 11, .75, 2.4), (-10, -5, 11, -1.0, 3)):
            palm(c, fx + x, fy + y, r, a, G, t, n=5, fan=1.0, wide=.25)
        bloom(-13, 1)
        _fruit(c, fx + 5, fy + 1, 7.0, 5.6, PUMPK[2], 5, 3)
        return
    vine([(-19, -3), (-12, -2), (-6, -8)])
    for (x, y, r, a, t) in ((-5, -14, 12, -.35, 2.2), (9, -13, 10, .6, 2.2), (-13, -6, 10, -1.2, 3)):
        palm(c, fx + x, fy + y, r, a, G, t, n=5, fan=1.0, wide=.25)
    _fruit(c, fx + 3, fy + 2, 13.0, 10.2, PUMPK[3], 7, 4)
    for (x, y) in ((-10, -1), (-11, -2), (-12, -3), (-13, -3), (-14, -2), (-13, -1)):          # a tendril
        c.px(fx + x - 3, fy + y + 1, V[2])
    palm(c, fx - 14, fy, 7, -.9, G, 3.6, n=5, fan=1.0, wide=.25)


def _fruit(c, x, base, rx, ry, ramp, ribs, seed):
    o = Cv(c.w, c.h)
    hx, hy = ribbed(o, x, base, rx, ry, ramp, ribs, tip=1.0, seed=seed)
    W.ring_out(o)
    k = Cv(c.w, c.h)
    _typed(k, int(round(hx)) - 2, int(round(hy)) - 4, ('.sS.', '.sSd', '.sd.', '.sd.', 'sSdd') if rx > 9 else ('.sS', '.sd', 'sSd'), {'s': '#7f8a4a', 'S': '#a3a860', 'd': '#4b5632'})
    W.ring_out(k)
    o.over(k)
    c.over(o)


def _barley(c, fx, fy, stage):
    G = CROPW['leaf']
    ramp = [['#33482f', '#4d6b38', '#6d9044', '#93b556', '#b6d070', '#d4e494', '#ecf4bc'], ['#2c4030', '#3f5b35', '#55773c', '#729648', '#92b358', '#b4cb72', '#d2de96'], ['#33452c', '#486032', '#64803c', '#87a04c', '#a9ba64', '#c8cf86', '#e2e2ac'], RAMP['barley']][stage]
    n, up = (4, 9, 12, 13)[stage], (9, 17, 28, 37)[stage]
    rng = np.random.default_rng(60 + stage)
    ears = []
    order = sorted(range(n), key=lambda i: -abs((i + .5) / n * 2 - 1) + rng.uniform(-.4, .4))
    for i in order:                                                                 # each from its own spot in the row, the front ones lower: the foot is no line
        u = (i + .5) / n * 2 - 1
        hgt, x = up * rng.uniform(.78, 1.05) * (1 - .24 * u * u), fx + u * (2, 6, 8, 9)[stage] + rng.uniform(-.8, .8)
        y0 = fy - (i * 5 % 7) * .75 + (1.5 if i % 3 == 1 else 0)
        tip = (x + u * (4, 6, 5, 5)[stage] + rng.uniform(-1, 1), fy - hgt)
        blade(c, [(x, y0), (x + u, fy - hgt * .55), tip], ramp, 1.0 + rng.uniform(0, 1), 4.2 + rng.uniform(0, 1), .9 if stage != 0 and i % 2 == 0 else 0)
        if stage > 0 and i % 3 != 2:                                                # a leaf bending off the straw
            s = 1 if u > 0 else -1
            blade(c, [(x + u * .4, y0 - hgt * .30), (x + s * 3 + u, y0 - hgt * .52), (x + s * (6 + 2 * (i % 2)), y0 - hgt * .40)], ramp, 2, 4, .8)
        if stage > 1:
            ears.append((tip, 1 if u > -.62 or i % 4 == 1 else -1, i) if stage == 3 else (tip, 1 if u > -.1 else -1, i))
    _ring(c, ramp[0])
    c.a[fy + 2:] = 0
    for (tx, ty), s, i in ears:
        o = Cv(c.w, c.h)
        drop = stage == 3
        for j in range(7 if drop else 6):                                          # the ear: two rows of grain; ripe it hangs over, heavy, its beard longer than itself
            ex, ey = (tx + s * (2.6 * np.sin(j * .36)), ty - 2 + j * .95 - 2.0 * np.sin(j * .5)) if drop else (tx + s * j * .12, ty - 5 + j)
            a = 1 if 0 < j < (6 if drop else 5) else 0
            for q in range(-a, 2):
                o.px(int(round(ex)) + q, int(round(ey)), ramp[6 if q <= 0 and j % 2 else 5 if q <= 0 else 3])
            if j % 2 == 0:
                for e in range(1, 6 if drop else 4):
                    o.px(int(round(ex + s * (e * (.8 if drop else .35) + 1))), int(round(ey + (e * .75 if drop else -e))), ramp[5])
        _ring(o, ramp[1])
        c.over(o)
    earth(c, fx, fy + 1, (3, 6, 8, 9)[stage], 1, 20 + stage, 4)


def _corn(c, fx, fy, stage):
    g = ['#26352a', '#38512f', '#527339', '#739348', '#98af5c', '#bcc97d', '#dce0aa']
    DRY = ['#453528', '#6b5236', '#8a6f45', '#a68a58', '#bfa36c', '#d4bb86', '#e8d6aa']
    if stage == 0:                                                                  # one rolled blade, straight up out of the soil, a second just leaving it
        lf(c, [(fx, fy - 3), (fx + 3, fy - 8), (fx + 7, fy - 10)], 1.2, g, 3, p=.8, rib=0, edge=0)
        lf(c, [(fx, fy - 2), (fx - 3, fy - 7), (fx - 6, fy - 8)], 1.2, g, 3.4, p=.8, rib=0, edge=0)
        lf(c, [(fx, fy), (fx, fy - 8), (fx, fy - 17)], 1.4, g, 4, p=.7, rib=0, edge=0)
        return earth(c, fx, fy, 3, 1, 14, 2)
    ripe = stage == 3
    up = (0, 24, 50, 58)[stage]
    # the leaves, back ones first: (how high it leaves the stalk, how far it goes, how high it rises, how far it hangs, half width, tone, dry)
    L = {1: [(5, -10, 6, 1, 1.9, 2.6, 0), (9, 11, 7, 2, 1.9, 2.8, 0), (15, -9, 8, -2, 1.9, 3.4, 0), (19, 8, 8, -4, 1.8, 3.6, 0)],
         2: [(10, 13, 7, 8, 2.2, 2.2, 0), (17, -14, 8, 6, 2.3, 2.4, 0), (31, 13, 8, 4, 2.2, 3.0, 0), (38, -12, 8, 1, 2.1, 3.4, 0), (24, 15, 6, 9, 2.2, 3.4, 0), (45, 8, 6, -2, 1.7, 3.6, 0)],
         3: [(26, 15, 7, 9, 2.4, 2.2, 0), (35, -14, 8, 7, 2.4, 2.2, 0), (16, 12, 5, 11, 2.2, 1.0, 1), (43, 13, 8, 4, 2.2, 3.2, 0), (50, -9, 6, 0, 1.9, 3.4, 0), (11, -13, 5, 9, 2.3, 1.4, 1)]}[stage]
    def lv(a, dx, rise, hang, r, t, dry):
        y = fy - a
        lf(c, [(fx, y), (fx + dx * .38, y - rise), (fx + dx * .78, y - rise * .7 + hang * .3), (fx + dx, y - rise * .2 + hang)], r, DRY if dry else g, t, p=.72, two=1.0, rib=1.4, edge=0, up=-.4)
    for q in L[:3 if stage != 1 else 2]:
        lv(*q)
    o = Cv(c.w, c.h)                                                                # the stalk, thick at the foot, three joints, each a little out of line
    for y in range(int(up * .94)):
        w_ = 3 if y < up * .45 and stage > 1 else 2
        x = fx - 1 + (0, 1, 0, -1)[min(3, int(y / (up * .3 + 1)))] * (stage > 1)
        S_ = DRY if ripe and y < 15 else g
        for q in range(w_):
            o.px(x + q, fy - y, S_[(5, 4, 2)[q if w_ == 3 else q * 2] - (1 if y < 3 else 0)])
        if stage > 1 and y in (12, 26, 40):
            for q in range(w_):
                o.px(x + q, fy - y, S_[1])
    _ring(o, (DRY if ripe else g)[0])
    c.over(o)
    for q in L[3 if stage != 1 else 2:]:
        lv(*q)
    if stage > 1:
        T_ = RAMP['corn'] if ripe else g
        o = Cv(c.w, c.h)
        for (dx, u_) in ((-7, 5), (-3, 9), (1, 11), (5, 8), (8, 4)):                  # the tassel, open like a hand when ripe
            blade(o, [(fx, fy - up * .9), (fx + dx * .5, fy - up * .9 - u_ * .8), (fx + dx * (1 if ripe else .6), fy - up * .9 - u_)], T_, 3, 5.6, .8 if ripe else 0)
        _ring(o, T_[0])
        c.over(o)
        for (a, s) in (((31, 1), (20, -1)) if not ripe else ((29, 1), (19, -1))):
            rows = ('.pp...', '.pPp..', '..hh..', '.hHhd.', '.hHhd.', '.hhhd.', '.hhhd.', '..hd..', '..hd..', '..d...') if not ripe else ('..rr...', '.rRr...', '.yYo...', 'yYyYo..', 'YyYyo..', 'yYyYoH.', 'YyYyoHh', 'HyYyHhd', 'HHyYHhd', 'hHHHhhd', '.hHhhd.', '..hhd..', '...d...')
            o = Cv(c.w, c.h)
            _typed(o, fx + (1 if s > 0 else -7 + (not ripe) * 1), fy - a - 10, [r[::s] for r in rows], {'p': '#d9a9a0', 'P': '#f0d3c0', 'r': '#8a4a34', 'R': '#b8704a', 'y': '#f3d673', 'Y': '#e2b248', 'o': '#b98434', 'h': g[4] if not ripe else DRY[4], 'H': g[6] if not ripe else DRY[6], 'd': g[2] if not ripe else DRY[2]})
            _ring(o, g[0] if not ripe else DRY[0])
            c.over(o)
    earth(c, fx, fy, 3 + stage, 1 + (stage > 1), 14 + stage, 4)


def _hops(c, fx, fy, stage, G):
    P_ = CROPW['post']
    tall = (27, 45, 64, 64)[stage]
    o = Cv(c.w, c.h)
    if stage == 0:                                                                  # a short stake, two leaves already holding it
        for y in range(tall):
            o.px(fx, fy - y, P_[4 if (y * 7) % 23 else 1]), o.px(fx + 1, fy - y, P_[2])
        _ring(o, P_[0])
        c.over(o)
        for y in range(2, 13):                                                      # already feeling its way up
            c.px(int(round(fx + .5 + 1.6 * np.sin(y * .5))), fy - y, G[4 if y % 3 else 2])
        palm(c, fx + 2, fy - 5, 6, 1.3, G, 2.8, fan=.8)
        palm(c, fx - 1, fy - 9, 6, -1.1, G, 3.8, fan=.8)
        return earth(c, fx, fy, 3, 1, 21, 2)
    for y in range(tall):                                                           # the pole: a peeled spruce top, seen where the leaves let it
        for q in range(3):
            o.px(fx - 1 + q, fy - y, P_[(4, 3, 1)[q]] if (y * 7 + q) % 23 else P_[1])
    o.px(fx, fy - tall, P_[4])
    _ring(o, P_[0])
    c.over(o)
    for y in range(2, tall - 7):                                                    # the bine goes round it, sunwise
        s = np.sin(y * .36)
        if np.cos(y * .36) > -.1:
            c.px(int(round(fx + s * 2.4)), fy - y, G[4 if s < .2 else 3]), c.px(int(round(fx + s * 2.4)), fy - y + 1, G[1])
    # (how high, side: where the leaf's stalk ends, its size, where it points, tone): big ones low and wide, small ones at the top, bare pole between the tufts
    big = {1: [(27, 3, 5, .9, 3.4), (20, -5, 7, -1.5, 3), (14, 5, 7, 1.6, 2.6), (8, -5, 8, -1.9, 3.4)],
           2: [(53, -2, 6, -.6, 3), (49, 4, 6, 1.1, 2.8), (43, -6, 8, -1.3, 3), (38, 6, 9, 1.5, 2.6), (35, -4, 7, -2.0, 3.8), (26, 5, 8, 1.2, 2.8), (23, -7, 11, -1.6, 2.8), (17, 7, 11, 1.8, 2.4), (14, -2, 8, -2.6, 3.8), (8, 4, 7, 2.4, 3.4)],
           3: [(53, -2, 6, -.6, 3), (50, 4, 6, 1.1, 2.6), (43, -7, 8, -1.2, 2.8), (39, 7, 9, 1.4, 2.4), (27, 6, 8, 1.1, 2.6), (24, -8, 11, -1.4, 2.6), (15, 8, 10, 1.7, 2.4), (10, -5, 8, -2.1, 3.4)]}[stage]
    for (a, x, r, ang, t) in big:
        for (p, q, _) in curve([(fx, fy - a - 1, 1), (fx + x * .6, fy - a - 1.5, 1), (fx + x, fy - a, 1)], 6):
            c.px(int(round(p)), int(round(q)), G[5]), c.px(int(round(p)), int(round(q)) + 1, G[2]), c.px(int(round(p)), int(round(q)) + 2, G[0])
        palm(c, fx + x, fy - a, r, ang, G, t, fan=.98, wide=.27, n=5 if r > 9 else 3)
        for e in (0, .3, .6):                                                       # the stalk runs on into the leaf
            c.px(int(round(fx + x * (.5 + e * .6))), int(round(fy - a - 1 + e)), G[5])
    if stage == 3:                                                                  # the cones: in threes and twos, each bunch on a stalk, papery scales one over the other, paler than any leaf
        C_ = {3: ('..hhd..', '.hlhhd.', 'hllhdhd', 'lhhdhhd', 'hllhhdd', '.lhhdd.', '.hhdhd.', '..hdd..', '...d...'), 2: ('.hhd.', 'hlhhd', 'llhdh', 'hhdhd', 'lhhdd', '.hdd.', '..d..'), 1: ('.hd', 'lhd', 'hdd', '.d.')}
        for (x, a, z) in ((-7, 46, 1), (9, 45, 2), (5, 40, 1), (-11, 37, 2), (-6, 34, 3), (12, 35, 3), (7, 31, 1), (1, 27, 2), (-14, 22, 2), (-9, 16, 3), (-3, 19, 1), (10, 21, 1), (14, 17, 2), (7, 13, 3), (2, 9, 1)):
            rows = C_[z]
            o = Cv(c.w, c.h)
            _typed(o, fx + x - len(rows[0]) // 2, fy - a, rows, CONE)
            _ring(o, CONE['e'])
            for q in (1, 2, 3):                                                       # each on its own thread
                o.px(fx + x - (q > 1 and x > 0) + (q > 1 and x < 0), fy - a - q, G[4])
            c.over(o)
    earth(c, fx, fy, 4, 1, 21 + stage, 3)


def _grapes(c, fx, fy, stage, G):
    P_, V = CROPW['post'], ['#33241f', '#523a2c', '#77573d', '#9c7a55', '#b8976c']
    if stage == 0:                                                                  # a cutting: a bare stick with two buds, one just open
        o = Cv(c.w, c.h)
        for y in range(12):
            x = fx + (0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1)[y]
            o.px(x, fy - y, V[4 if y % 4 else 2]), o.px(x + 1, fy - y, V[1])
        for (x, y) in ((-1, 7), (2, 4)):
            o.px(fx + x, fy - y, V[3])
        _ring(o, V[0])
        c.over(o)
        palm(c, fx + 1, fy - 11, 5, -.9, G, 4, fan=.9)
        lf(c, [(fx + 2, fy - 5), (fx + 4, fy - 7), (fx + 6, fy - 7)], 1.3, G, 3.4, rib=0, edge=0)
        return earth(c, fx, fy, 4, 2, 31, 2)
    wires = (20, 35)
    for up in wires:                                                                # from post to post, a little slack in the middle
        for x in range(-15, 16):
            c.px(fx + x, fy - up + int(round(1.2 * (1 - (x / 15.) ** 2))), '#6f6a6c' if x % 6 else '#4b474e')
    for x in (-16, 15):
        o = Cv(c.w, c.h)
        for y in range(41):
            for q in range(3):
                o.px(fx + x - 1 + q, fy - y, P_[(4, 3, 1)[q]] if (y * 5 + x + q) % 17 else P_[1])
        _ring(o, P_[0])
        c.over(o)
    o = Cv(c.w, c.h)
    top = (0, 20, 35, 35)[stage]
    for y in range(top):                                                            # the old vine, wrung round itself, thick at the foot
        x = fx + 1.6 * np.sin(y * .26 + .5)
        w_ = 4 if y < 9 else 3 if y < 20 else 2
        for q in range(w_):
            o.px(int(round(x)) - 1 + q, fy - y, V[(4, 3, 2, 1)[q if w_ == 4 else min(3, q + (1 if q else 0))]] if (y + 2 * q) % 6 else V[1])
    for up in wires[:1 if stage == 1 else 2]:                                         # its arms, laid along the wires
        for x in range(-12 if stage > 1 else -8, 13 if stage > 1 else 11):
            y = fy - up + int(round(1.2 * (1 - (x / 15.) ** 2))) + (1 if abs(x) < 3 else 0)
            o.px(fx + x, y, V[3]), o.px(fx + x, y + 1, V[1])
    _ring(o, V[0])
    c.over(o)
    L = {1: [(10, 21, 7, .9, 2.6), (4, 21, 7, .2, 3.4), (-1, 22, 6, -.3, 3.8), (-7, 20, 5, -1.6, 3), (1, 12, 5, 1.5, 3)],
         2: [(-12, 37, 8, -.7, 2.4), (11, 37, 8, .6, 2.2), (-3, 38, 8, -.1, 2.8), (5, 36, 7, 1.9, 3.4), (-8, 35, 7, -2.2, 3.4), (-11, 21, 7, -.9, 2.6), (10, 21, 7, 1.0, 2.6)],
         3: [(-12, 37, 8, -.7, 2.4), (11, 37, 8, .6, 2.2), (-3, 38, 8, -.1, 2.8), (12, 35, 6, 2.0, 3.4), (-6, 36, 6, -1.7, 3.6), (-12, 21, 7, -.8, 2.8), (11, 21, 6, .9, 2.6)]}[stage]
    for (x, up, r, a, t) in L:
        palm(c, fx + x, fy - up, r, a, G, t, fan=.92, wide=.27, n=5 if r > 7 else 3)
    if stage > 1:
        small = ('.ak.', 'akab', 'kabk', '.kb.', '.b..')
        broad_, long_, tiny = ('.ak.ak..', 'aakakabk', 'akabkakb', 'kakakkbb', '.kakbkb.', '..akkb..', '..kkb...', '...b....'), ('.akk.', 'aakkb', 'akabk', 'kakkb', 'akabb', '.kakb', '.akb.', '.kkb.', '..kb.', '..b..'), ('.ak.', 'aakb', 'kakb', '.kb.', '.b..')
        for (x, up, rows) in (((-10, 34, small), (0, 34, small), (9, 33, small), (-6, 19, small), (7, 19, small)) if stage == 2 else ((-9, 33, broad_), (1, 32, long_), (10, 33, tiny), (12, 27, tiny), (-7, 18, long_), (6, 18, broad_))):
            o = Cv(c.w, c.h)
            _typed(o, fx + x - len(rows[0]) // 2, fy - up + 2, rows, BERRIES[stage])
            _ring(o, '#26163a' if stage == 3 else G[0])
            c.over(o)
            for q in range(3):
                c.px(fx + x, fy - up + q, V[2])
    earth(c, fx, fy, 5, 1, 31 + stage, 3)


def crop(name, stage, lean=0):
    w, h, fx, fy = 52, 78, 26, 70
    c = Cv(w, h)
    G = CROPW['leaf']
    if name in ('barley', 'corn'):
        globals()['_' + name](c, fx, fy, stage)
    else:
        globals()['_' + name](c, fx, fy, stage, CROPW['blue'] if name == 'cabbage' else CARROTG if name == 'carrot' else G)
    return c


def crop_piece(name, stage):
    c = crop(name, stage)
    return _low('leaf', lambda lean: _asis(c.a), c.w, c.h, (26, 70), stage + 4 * CROPS.index(name), still=True, glow=.18, throw=.40, hot=dict({q: None for q in HOT}, **{BERRIES[3]['a']: .95, BERRIES[3]['k']: .62, BERRIES[3]['b']: .24}))


# loose pumpkins on a step or in a field, orange and white: (half width, half height, ribs, the stalk's lean, a small one beside it)
GOURD = {'a': (10.4, 8.2, 7, 1, None), 'b': (13.8, 6.8, 9, -1, None), 'c': (8.4, 9.2, 7, 1, (11, 2, 5.4, 4.4))}
GOURDW = {'a': (11.6, 6.4, 7, -1, None), 'b': (13.6, 7.4, 8, 1, (-15, 3, 5.6, 3.8)), 'c': (9.4, 6.6, 7, -1, None)}
RAMP['pumpkin'] = PUMPK[3]
RAMP['pumpkinwhite'] = ['#43424b', '#686a72', '#8f9190', '#b5b3a4', '#d3cdb6', '#e6dfc8', '#f3eedb']


def ribbed(o, x, base, rx, ry, ramp, ribs, tip=0.0, seed=0):
    """a pumpkin seen from the slant above: the ribs run from the hollow where the stalk sits, down over the front, each its own swelling with a dark groove
    beside it; the front ones wide, the outer ones narrow; it sits flat, a dent in its top; tip: how far it lolls over (px)"""
    rng = np.random.default_rng(seed + 17)
    cy = base - ry + .5
    hx, hy = x + tip, cy - ry * .62                                                   # the hollow
    th = np.linspace(-1, 1, ribs + 1) + np.append(np.append(0, rng.uniform(-.07, .07, ribs - 1)), 0)
    edge = np.sin(th * np.pi / 2)                                                     # where each groove crosses the widest row
    for j in range(-int(ry) - 2, int(ry) + 2):
        for q in range(-int(rx) - 2, int(rx) + 3):
            X, Y_ = x + q, cy + j
            v = j / ry
            half = rx * np.sqrt(max(0, 1 - abs(v) ** 2.3)) * (1 + .03 * np.sin(q * .9))
            if abs(q - tip * max(0, -v)) > half or v > .93:
                continue
            f = np.clip((Y_ - hy) / (cy - hy + .01), 0, None)                         # 0 at the hollow, 1 at the widest row, then in again under it
            wide = np.sin(min(1, f) * np.pi / 2) ** .75 if f <= 1 else 1 - .34 * ((f - 1) / (ry / max(1, cy - hy))) ** 2
            u = (X - hx - (x - hx) * min(1, f)) / (rx * max(.12, wide))
            if Y_ < hy - 1:                                                           # behind the hollow: the backs of the far ribs
                g, e, n = abs(((q - tip) / rx * 2.6 + 9.5) % 1 - .5) * 2, .1, 0
                k = 3.9 - .8 * (q / rx) - (1.3 if g < .22 else 0)
            else:
                n = int(np.clip(np.searchsorted(edge, np.clip(u, -.999, .999)) - 1, 0, ribs - 1))
                a, b = edge[n], edge[n + 1]
                e = (np.clip(u, -1, 1) - a) / (b - a)                                # across the rib, 0-1
                swell = np.sin(np.pi * np.clip(e, 0, 1))
                k = 2.4 - 1.7 * u - 1.5 * v + .9 * swell + (.8 if e < .45 and u < .5 else 0)
                if e < .5 / max(1.4, (b - a) * rx) + .02 or e > 1 - .4 / max(1.4, (b - a) * rx):
                    k -= 1.7
            o.px(int(round(X)), int(round(Y_)), ramp[int(np.clip(round(k), 0, 6))])
    for q in range(-2, 3):
        o.px(int(round(hx)) + q, int(round(hy)), ramp[1])
    return hx, hy


def gourd(kind, seed, size=None):
    rx, ry, ribs, s, small = size or (GOURD if kind == 'pumpkin' else GOURDW)['abc'[seed - 1]]
    w, h, fx, fy = 60, 44, 29, 36
    c = Cv(w, h)
    for n, (x, y, a, b) in enumerate(([(small[0], small[1], small[2], small[3])] if small else []) + [(0, 0, rx, ry)]):
        o = Cv(w, h)
        hx, hy = ribbed(o, fx + x, fy + y, a, b, RAMP[kind], ribs if a > 6 else 5, tip=(1.5, -2.0, .6)[seed - 1] * (a > 6), seed=seed + n)
        W.ring_out(o)
        k = Cv(w, h)
        _typed(k, int(round(hx)) - 2, int(round(hy)) - 4, [r[::s] for r in (('..sS', '.sSd', '.sd.', '.sd.', 'sSdd') if a > 6 else ('.sS.', '.sd.', '.sd.', '.sd.'))], {'s': '#7a7444', 'S': '#a59c62', 'd': '#4a432e'})
        W.ring_out(k)
        o.over(k)
        c.over(o)
    return _low(kind, lambda lean: _asis(c.a), w, h, (fx, fy + (2 if small else 1)), seed, still=True, flat=.30, glow=.07)


KINDS.update(pumpkin=gourd, pumpkinwhite=gourd)


# ================================================================ what else lies and stands about: hedges, creepers, ores, leaf drifts, stepping stones, carved pumpkins
RAMP.update({
    'hedge': ['#1d2a2c', '#293d36', '#39533d', '#4f6c44', '#6a854c', '#8a9e58', '#adb974'],
    'creeper': ['#341924', '#542129', '#7a2c2c', '#9e4032', '#bb5c3c', '#d07f4e', '#e2a878'],
    'ore_copper': ['#2b2733', '#403b46', '#58525c', '#726c72', '#8d8786', '#a9a298', '#c5bcae'], 'ore_iron': ['#2b2530', '#433a42', '#5b4f55', '#756769', '#8f807e', '#ab9b94', '#c6b7ac'],
    'ore_coal': ['#24222c', '#36343f', '#4a4853', '#615f69', '#7b7980', '#979599', '#b4b2b2'],
})
AUTUMN['hedge'] = AUTUMN['hedgev'] = ['#33282a', '#4a3a31', '#64503b', '#7d6746', '#968057', '#ae996e', '#c5b48a']            # a stretch that has died
RAMP['hedgev'] = RAMP['hedge']
BSTYLE['hedge'] = BSTYLE['hedgev'] = dict(crown=dict(rad=(8.5, 7), gap=10, under=9, step=3.3, size=('mid', 'mid', 'big'), tip=(-.8, 1.4)), bark=BARKG)
# a hedge nobody has cut for years: a length of it, 67 px from one to the next (the pieces reach over each other); a: bulging; b: thin at the foot, a dog's way through; c: a stretch dead
BUSHES.update({
    'hedge_a': dict(size=(104, 56), mass=[(-39, 11, 11, 10), (-31, 27, 11, 11), (-18, 24, 14, 17), (0, 21, 14, 16), (17, 26, 14, 17), (38, 13, 11, 12), (29, 24, 12, 13), (-26, 9, 14, 9), (-2, 9, 16, 9), (24, 9, 15, 9)], stem=[(-24, 20, 1.6), (-4, 20, 1.6), (18, 22, 1.8)], gaps=[]),
    'hedge_b': dict(size=(104, 56), mass=[(-39, 11, 11, 10), (-31, 27, 11, 11), (-19, 21, 13, 14), (-3, 27, 14, 14), (15, 26, 13, 14), (38, 13, 11, 12), (29, 24, 12, 13), (-30, 9, 13, 9), (31, 9, 13, 9), (-14, 12, 9, 7)], stem=[(-26, 18, 1.6), (-1, 26, 2.2), (6, 24, 1.8), (13, 25, 2.0)], gaps=[]),
    'hedge_c': dict(size=(104, 56), mass=[(-39, 11, 11, 10), (-31, 27, 11, 11), (-17, 27, 14, 16), (1, 20, 13, 13), (18, 21, 13, 15), (38, 13, 11, 12), (29, 24, 12, 13), (-24, 9, 15, 9), (1, 9, 14, 8), (24, 9, 15, 9)], stem=[(-20, 24, 1.8), (2, 20, 1.6), (18, 18, 1.6)], gaps=[], turn=[(4, 22, 13), (12, 12, 9)]),
    'hedgev_a': dict(size=(48, 66), mass=[(-1, 39, 13, 13), (-4, 25, 13, 14), (4, 22, 12, 14), (0, 9, 15, 10)], stem=[(-5, 20, 1.6), (5, 22, 1.6)], gaps=[]),
    'hedgev_b': dict(size=(48, 66), mass=[(2, 41, 12, 12), (-3, 28, 14, 13), (5, 18, 12, 14), (-3, 9, 14, 10)], stem=[(-5, 20, 1.6), (5, 22, 1.6)], gaps=[]),
    'hedgev_c': dict(size=(48, 66), mass=[(-2, 36, 14, 13), (4, 24, 12, 13), (-4, 17, 12, 13), (1, 8, 15, 9)], stem=[(-5, 20, 1.6), (5, 22, 1.6)], gaps=[], turn=[(6, 30, 9)]),
})


def hedge(kind, seed):
    d = bush(kind, seed)
    if kind == 'hedge' and seed == 2:                                                # the dog's way through: no light in it, the far leaves hang dark behind the stems
        for l in ('img', 'wind', 'wind2'):
            a, fx, fy = d[l], *d['foot']
            m = a[..., 3] > 0
            for x in range(fx - 28, fx + 30):
                y = np.nonzero(m[:, x])[0]
                if len(y):
                    for q in range(int(y.min()), fy + (0, 1, 0, -1, 1)[x % 5]):
                        if not m[q, x]:
                            a[q, x] = Y.rgb(RAMP[kind][1] if (x * 3 + q * 2) % 7 < 2 and q < fy - 5 else '#151d20') + (255,)
    if kind == 'hedge':                                                              # it hangs on its left end, as the old one did
        d['foot'] = [d['foot'][0] - 34, d['foot'][1]]
        gx = d['ground_foot'][0] - 34
        gh_, gw_ = d['shadow'].shape[:2]
        yy, xx = np.mgrid[0:gh_, 0:gw_]
        e = xx - gx - np.round(1.3 * (yy - d['ground_foot'][1]) + 1.6 * np.sin(yy * 1.7)).astype(int)
        d['shadow'][(e < 0) | (e >= 76)] = 0                 # one length's shade runs a hand into the next one's, thinner there; at the end of the hedge it simply thins out
        d['shadow'][..., 3] = np.where(e >= 67, np.minimum(d['shadow'][..., 3], SH_SOFT), d['shadow'][..., 3])
        d['ground_foot'] = [gx, d['ground_foot'][1]]
        d['touch'] = [[d['foot'][0], d['foot'][0] + 66, d['foot'][1]]]
    return d


# ---------------------------------------------------------------- a creeper up a wall: stems = lines of (x, height); masses of leaves where it has got a hold
CREEP = {
    'a': dict(stems=[[(-4, 0), (-9, 18), (-6, 40), (-14, 62), (-10, 86)], [(2, 0), (6, 22), (3, 44), (10, 66), (8, 92), (13, 99)], [(3, 44), (-2, 60), (0, 78)]],
              mass=[(-7, 8, 11, 7), (6, 12, 9, 9), (-9, 27, 9, 8), (4, 33, 9, 8), (-9, 50, 10, 8), (7, 55, 9, 10), (-13, 66, 8, 7), (0, 72, 7, 6), (9, 78, 8, 7), (-10, 84, 6, 5)]),
    'b': dict(stems=[[(0, 0), (-5, 16), (2, 36), (-3, 58), (6, 78)], [(2, 36), (14, 50), (16, 66)], [(-5, 16), (-16, 30), (-18, 52), (-13, 70)]],
              mass=[(-3, 9, 13, 8), (-10, 24, 9, 8), (3, 28, 9, 9), (13, 44, 8, 7), (-17, 42, 7, 9), (-1, 48, 9, 8), (15, 60, 6, 6), (2, 66, 7, 7), (-15, 62, 6, 5)]),
    'c': dict(stems=[[(-8, 0), (-10, 24), (-3, 46), (-8, 70), (-2, 96)], [(6, 0), (12, 16), (9, 36), (17, 54)], [(-3, 46), (8, 62), (10, 84)]],
              mass=[(-9, 7, 9, 7), (9, 8, 9, 8), (-10, 20, 8, 8), (10, 24, 8, 8), (-6, 40, 9, 8), (14, 44, 7, 7), (5, 58, 8, 6), (-7, 62, 8, 8), (10, 76, 6, 6), (-4, 82, 7, 7)]),
}


CREEPG = ['#2c2a26', '#4a4a30', '#6a6a3c', '#8c8848', '#aca45a', '#c8be78', '#e0d8a0']                          # a leaf that hasn't turned


def leafmoon(img, rim, glow=.34):
    """moonlight on single leaves: by their own tone, so that each keeps its shape, and a line on what faces the moon"""
    m = img[..., 3] > 0
    lum = (img[..., :3] / 255.) @ np.array([.3, .59, .11])
    big, thin = moonrim(m)
    al = np.where(m, np.clip(1.5 * glow * (lum - .16) * 1.9, 0, .62), 0)
    al = np.where((big | thin) & (lum > .18), np.maximum(al, rim), al)
    o = np.zeros(img.shape, np.uint8)
    o[..., :3], o[..., 3] = EDGE, np.round(255 * al)
    return o


HUNG = [('..cb.', '.ccba', 'cdcba', 'ccdba', '.cdba', '.ccd.', '..cb.', '..c..'), ('.cc..', 'cddb.', '.cdba', '.cdba', '..dba', '..cb.', '...b.'), ('..bb...', '.bccdc.', 'bcccddc', 'abbccbb', '.a..aa.')]        # a leaf folded along its rib; one seen by its edge; one tipped toward us, foreshortened


def _hung(c, x, y, which, left, ramp, t, big):
    rows = HUNG[which]
    if not big:
        rows = rows[:1] + rows[2:]
    o = Cv(c.w, c.h)
    for j, row in enumerate(rows):
        for q, ch in enumerate(row[::-1] if left else row):
            if ch != '.':
                o.px(int(round(x)) + q - len(row) // 2, int(round(y)) + j - 2, ramp[int(np.clip(round(t + {'a': -1.4, 'b': -.6, 'c': .5, 'd': 1.8}[ch]), 1, 6))])
    _ring(o, ramp[0])
    c.over(o)


def creeper(kind, seed):
    """a creeper gone red on a wall: stems one can follow from the ground up, feelers holding on, leaf by leaf along them, the wall seen between"""
    d, ramp = CREEP['abc'[seed - 1]], RAMP[kind]
    w, h, fx, fy = 66, 114, 33, 108
    sd = 1200 + seed * 23
    rng = np.random.default_rng(sd)
    tubes = [[(fx + x, fy - up, max(.7, 2.1 - 1.4 * i / (len(l) - 1))) for i, (x, up) in enumerate(l)] for l in d['stems']]
    a = Cv(w, h)
    grip, bk = Cv(w, h), ['#2a1d20', '#4a3632', '#6e5447', '#92745e', '#b0927a']
    for l in tubes:                                                                  # its feelers: a thread off to the side, forked, a dark pad at each end where it holds on
        c = curve(l)
        for t in np.arange(.12, .98, .11):
            x, y, r = c[int(t * (len(c) - 1))]
            s = rng.choice((-1, 1))
            for (u, v) in ((rng.uniform(3, 5), rng.uniform(1, 4)), (rng.uniform(5, 7), rng.uniform(-1, 1))):
                for q in np.linspace(0, 1, 8):
                    grip.px(int(round(x + s * u * q)), int(round(y - v * q)), bk[2])
                grip.px(int(round(x + s * u)), int(round(y - v)), bk[0])
    wd = timber(w, h, tubes, bk, sd, cleft=0)
    W.ring_out(wd)
    a.over(grip), a.over(wd)
    L = []
    for i, l in enumerate(tubes):                                                    # leaf by leaf along the stems, turn about, big and close low down, small and single higher up; here and there a bare yard
        c = curve(l)
        tall = l[0][1] - l[-1][1]
        s, last, bare = (1, -1, 1)[i], 1e9, (.40, .62, .50)[(i + seed) % 3]
        for j in range(len(c)):
            x, y, r = c[j]
            up = (fy - y) / 100.
            f = j / (len(c) - 1)
            if last - y < 4.6 + 3.2 * up or abs(f - bare) < .05 or i and f < .08:
                continue
            last, s = y, -s
            for n in range(3 if up < .28 else 2 if up < .55 else 1):
                L.append((x + s * (2.4 + 2.2 * n + rng.uniform(0, 2.6)), y + rng.uniform(-1.5, 1.5) - 3 * n, (8.6 - 3.6 * up) * rng.uniform(.80, 1.12), s * rng.uniform(1.5, 2.6), x, y, up))
    tone = np.zeros((h, w), bool)
    for (x, y, r, ang, sx, sy, up) in sorted(L, key=lambda q: -q[1] + rng.uniform(-4, 4)):      # the upper ones hang over the lower
        o = Cv(w, h)
        for q in np.linspace(0, 1, 6):
            o.px(int(round(sx + (x - sx) * q)), int(round(sy + (y - sy) * q)), ramp[1])
        a.over(o)
        o = Cv(w, h)
        rp = CREEPG if rng.random() < .13 and up < .5 else ramp
        side = rng.random()
        if side < .52:                                                               # more than half of them hang turned away: folded along the rib or seen by the edge, tip down
            _hung(o, x, y, 0 if side < .20 else 1 if side < .38 else 2, x < sx, rp, 3.0 + rng.uniform(-.8, .8), r > 6.4)
        else:
            palm(o, x, y, max(4.2, r), ang, rp, 3.1 - .5 * (up < .12) + rng.uniform(-.7, .9) + (.4 if x < sx else -.3), fan=.86, wide=.27, n=5 if r > 7 else 3)
        k = np.roll(np.roll(o.m, 1, 0), 1, 1) & ~o.m & ~np.roll(o.m, 1, 0)
        a.on(k & a.m, ramp[0])                                                       # each throws a line of shade on the next
        a.over(o)
    hem = np.mgrid[0:h, 0:w][0] > fy + 2
    a.a[hem] = 0
    lab, n = ndi.label(a.m, np.ones((3, 3)))
    if n > 1:
        a.a[lab != 1 + int(np.argmax(ndi.sum(a.m, lab, range(1, n + 1))))] = 0
    s = np.zeros((LSIZE[1], LSIZE[0], 4), np.uint8)
    s[..., :3] = SHADE
    low = a.m & (np.mgrid[0:h, 0:w][0] > fy - 12)
    s[..., 3] = contact(low, (fx, fy), LSIZE, LFOOT, reach=2)
    lay = a.a.copy()                                                                 # its shade on the wall behind it: two px off to the right and down, clear, so that any wall shows through
    ys = np.mgrid[0:h, 0:w][0]
    k = np.zeros((h, w), bool)
    for (u, v) in ((1, 1), (2, 2), (2, 3), (3, 3)):
        k |= np.roll(np.roll(a.m, v, 0), u, 1)
    k &= ~a.m & (ys < fy - 1)
    k[:, :1], k[:, -1:], k[:1] = False, False, False
    lay[k] = (30, 20, 34, 96)
    return dict(img=lay, wind=lay, wind2=lay, moon=leafmoon(a.a, .62, .48), foot=[fx, fy], touch=touch(a.m), **trimmed(s, np.zeros_like(s), LFOOT))


# ---------------------------------------------------------------- ores: the quarry's own rock with what it holds; the bands run across the faces
ORE = {'ore_copper': 1, 'ore_iron': 1}
STONES.update({
    'ore_copper_a': dict(size=(46, 34), blocks=[(-3, 0, 13, 9, 15, .5, 71), (11, 2, 6, 5, 7, .2, 72)], moss=0), 'ore_copper_b': dict(size=(46, 34), blocks=[(4, 0, 12, 9, 13, 1.2, 73), (-10, 2, 6, 5, 9, .9, 74)], moss=0),
    'ore_copper_c': dict(size=(46, 38), blocks=[(0, 0, 11, 8, 18, .8, 75), (9, 3, 6, 4, 5, .1, 76)], moss=0),
    'ore_iron_a': dict(size=(48, 36), blocks=[(-3, -2, 12, 8, 19, 1.0, 81), (9, 1, 8, 6, 10, .3, 88), (-12, 3, 5, 4, 5, .5, 82)], moss=0), 'ore_iron_b': dict(size=(48, 36), blocks=[(-5, 0, 11, 9, 18, .9, 83), (8, 1, 9, 7, 11, .4, 84)], moss=0),
    'ore_iron_c': dict(size=(50, 32), blocks=[(3, 0, 16, 9, 12, 1.4, 85), (-12, 2, 6, 5, 8, .3, 86)], moss=0),
})


LUMP = ['#0b0a10', '#15141c', '#22212c', '#343343', '#535269', '#8b8aa6', '#e4e4f4']                              # coal itself: black, blue where it shines
ORENIGHT = {'ore_coal': {LUMP[6]: 1.0, LUMP[5]: .70, LUMP[4]: .30, LUMP[3]: .10, LUMP[2]: 0.0, LUMP[1]: 0.0, LUMP[0]: 0.0},                       # by night: coal is a black hole with sparks in it,
            'ore_copper': {q: (v, (214, 150, 108)) for q, v in (('#6e3327', .16), ('#9c4e33', .34), ('#c07049', .56), ('#dd9a70', .80), ('#f7d3ae', 1.0))},      # copper gives the light back warm,
            'ore_iron': {q: (v, (170, 92, 70)) for q, v in (('#6b2f26', .20), ('#8f4430', .38), ('#b0603c', .56), ('#cd8357', .80))}}                    # iron as a dull red band
ORENIGHT['ore_copper'].update({'#2f5a58': (.34, (92, 176, 156)), '#48857c': (.60, (110, 200, 178)), '#7fb8a8': (.80, (150, 226, 204))})
STONES.update({
    'ore_coal_a': dict(size=(50, 36), blocks=[(-5, -4, 13, 8, 16, .7, 91), (6, 0, 9, 7, 10, 1.1, 192, 1), (-7, 2, 7, 5, 6, .3, 193, 1), (15, 3, 3.4, 3, 3, .3, 194, 1)], moss=0),
    'ore_coal_b': dict(size=(50, 38), blocks=[(6, -5, 12, 8, 18, .2, 93), (-6, 0, 11, 7, 11, .8, 195, 1), (8, 2, 6, 5, 5, .4, 196, 1)], moss=0),
    'ore_coal_c': dict(size=(52, 34), blocks=[(0, -4, 15, 8, 11, 1.0, 95), (-9, 1, 7, 6, 8, .5, 197, 1), (3, 2, 8, 6, 6, 1.3, 198, 1), (14, 2, 5, 4, 5, .2, 199, 1)], moss=0),
})


def veined(kind, o, hit, nn, l, t, z, sd, grain):
    """what a block holds, lying in its planes. copper: knots of metal, no two of a size, each lit like the round thing it is, green run down from under them; iron: rusty beds at
    one height right round the block, thick and thin, the rust washed down over the face below"""
    h, w = hit.shape
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    rng = np.random.default_rng(sd)
    if kind == 'ore_copper':
        C_, V_ = ['#43201f', '#6e3327', '#9c4e33', '#c07049', '#dd9a70', '#f7d3ae'], ['#2f5a58', '#48857c', '#7fb8a8']
        yy, xx = np.nonzero(ndi.binary_erosion(hit, iterations=3) & (nn[..., 2] < .93))
        got = []
        for i in rng.permutation(len(yy)):
            r = (5.4, 3.9, 3.0, 2.0)[len(got)]
            if all(np.hypot(yy[i] - a, xx[i] - b) > r + q + 2 for a, b, q in got):
                got.append((yy[i], xx[i], r))
                if len(got) == (4 if hit.sum() > 260 else 2):
                    break
        for n_, (y0, x0, r) in enumerate(got):                                       # a lump of metal broken out of the rock: corners, three or four flat faces, one of them green with age
            m0 = rng.integers(5, 7)
            A = np.sort((np.arange(m0) + rng.uniform(-.32, .32, m0)) * 2 * np.pi / m0 + rng.uniform(0, 1))
            D_ = r * rng.uniform(.70, 1.12, m0)
            u, v = xs - x0, (ys - y0) * 1.08
            m = hit.copy()
            for a, q in zip(A, D_):
                m &= u * np.cos(a) + v * np.sin(a) < q
            cx, cy = rng.uniform(-.9, .3), rng.uniform(-1.2, -.2)                   # where its faces meet
            f = np.argmax([(u - cx) * np.cos(a) + (v - cy) * np.sin(a) - .25 * q for a, q in zip(A, D_)], 0)
            lit = np.array([-.62 * np.cos(a) - .78 * np.sin(a) for a in A])
            k = np.clip(np.floor(2.3 + 2.0 * lit[f] + .5), 0, 4).astype(int)
            for q in range(6):
                o.on(m & (k == q), C_[q])
            edge = m & (f != np.roll(f, 1, 1)) & np.roll(m, 1, 1) & (k > 1)
            o.on(edge & (lit[f] > .1), C_[5] if r > 2.6 else C_[4])
            g_ = .55 if n_ % 2 else 1.1                                               # one green edge, on the side away from the light, and what the rain washed down from it
            old = m & (np.hypot(u + 1.5 * np.cos(g_), v + 1.5 * np.sin(g_)) > r * .74) & (np.abs(np.angle(np.exp(1j * (np.arctan2(v, u) - g_)))) < .75) & ~(np.roll(np.roll(m, -2, 0), -2, 1))
            o.on(old, V_[1]), o.on(old & ~np.roll(old, 1, 0), V_[2]), o.on(old & ~np.roll(old, -1, 0), V_[0])
            o.on((np.roll(m, 1, 0) | np.roll(m, 1, 1)) & ~m & hit & ((ys > y0 + r * .3) | (xs > x0 + r * .3)), '#2b2024')
            yo, xo = np.nonzero(old)
            for X in sorted(set(xo))[::2]:
                for q in range(1, int(rng.integers(2, 5))):
                    Y_ = int(yo[xo == X].max()) + q
                    if Y_ < h and hit[Y_, X] and not m[Y_, X]:
                        o.px(int(X), Y_, V_[1 if q == 1 else 0])
        return
    I_ = ['#401d1e', '#6b2f26', '#8f4430', '#b0603c', '#cd8357']
    dip = {81: .30, 83: -.16, 84: -.10, 85: .14}.get(sd, 0) / max(1, np.ptp(xs[hit])) if hit.any() else 0      # the beds dip to one side, no two rocks alike
    zz = z + .05 * grain + .03 * np.sin(xs * .6 + sd) + dip * (xs - xs[hit].mean())
    a = rng.uniform(-.05, .05)
    wash = np.zeros((h, w), bool)
    for (z0, b) in ((.40 + a, .13), (.72 + a, .05), (.13, .035)):
        m = hit & (np.abs(zz - z0) < b) & (nn[..., 2] < .93)
        k = 1.2 + 2.6 * l + grain * .5 + 1.0 * (zz > z0 + b * .45) - .9 * (zz < z0 - b * .5)
        for q in range(5):
            o.on(m & (np.clip(np.round(k), 0, 4).astype(int) == q), I_[q])
        o.on(np.roll(m, 1, 0) & ~m & hit & (nn[..., 2] < .93), '#2f2126')
        for x in range(w):                                                          # run down
            if rng.random() < .30:
                y = np.nonzero(m[:, x])[0]
                if len(y):
                    for j in range(1, int(rng.integers(2, 6))):
                        if y.max() + j < h and hit[y.max() + j, x]:
                            o.px(x, int(y.max()) + j, I_[1 if l[y.max() + j, x] < .3 else 2])
    top = hit & (nn[..., 2] >= .93) & (grain > .30)
    o.on(top, I_[3]), o.on(top & ~np.roll(top, 1, 0), I_[4])


# ---------------------------------------------------------------- flat things and single ones under the game's own names
MIXED = ('maple_gold', 'maple_orange', 'maple_red', 'oak_russet')


# single leaves, typed: 0 dark, 1 its shaded half, 2 its lit half, v the rib, s the stalk
LEAFS = {'maple': ('...2....', '2..22..1', '22222.11', '.222v111', '..22v11.', '.222v110', '...2v1..', '.....s..', '......s.'),
         'oak': ('.22..22...', '2222.222..', '.22222221.', 'svvvvvvvv0', '.11111111.', '1111.1110.', '.11...1...'),
         'birch': ('..222..', '.22221.', '222v111', '2vv1110', '.1111s.', '.....0s'),
         'roll': ('.222....', '22v2222.', '1vv1vv22', '01..11v2', '.0....11'),
         'boat': ('...2222', '.22vvv2', '22vv110', '1v1100.', '.100...'),
         'curl': ('.22...222', '1222222v1', '.1vvvv10.', '..0110...'),
         'small': ('.22..', '22211', '.2v11', '..v1.', '...s.')}


def _leaf_at(c, x, y, name, turn, ramp, k, shade=True):
    """one typed leaf, turned by quarters and mirrored, its own thin shade under it"""
    a = np.array([list(r) for r in LEAFS[name]])
    a = np.rot90(a, turn % 4)
    if turn > 3:
        a = a[:, ::-1]
    P_ = [(int(round(x)) + q - a.shape[1] // 2, int(round(y)) + j - a.shape[0] // 2, a[j, q]) for j in range(a.shape[0]) for q in range(a.shape[1]) if a[j, q] != '.']
    if shade:
        for (X, Y_, ch) in P_:
            for (u, v) in ((1, 1), (0, 1)):
                if 0 < X + u < c.w and 0 < Y_ + v < c.h:
                    c.px(X + u, Y_ + v, ramp[0])
    for (X, Y_, ch) in P_:
        if 0 < X < c.w and 0 < Y_ < c.h:
            c.px(X, Y_, ramp[int(np.clip(k + {'0': -2, '1': -1, '2': 0, 'v': 1, 's': -2}[ch], 0, 6))])


def drift(n):
    """leaves blown together: a handful, each one a leaf one can name, the lower ones darker, one or two lying apart. n = 0-3, the last the smallest"""
    w, h = 64, 34
    fx, fy = 32, 23
    # (x, y, which leaf, turn, whose colour, tone): typed, the lowest first
    # colour 4 = the maple's orange, for the curled ones that lie on top
    L = [[(-15, -5, 'oak', 0, 3, 2), (-3, -7, 'maple', 1, 2, 3), (8, -6, 'oak', 4, 3, 3), (-20, -1, 'maple', 3, 0, 3), (15, -3, 'maple', 6, 0, 3), (-10, -2, 'maple', 2, 0, 4), (1, -3, 'maple', 5, 2, 4), (-16, 3, 'oak', 1, 3, 3), (9, 1, 'maple', 0, 0, 4), (-6, 2, 'birch', 1, 0, 5), (17, 3, 'oak', 0, 3, 4),
          (2, 3, 'maple', 7, 1, 4), (-11, -5, 'roll', 0, 4, 5), (7, 5, 'boat', 0, 4, 4), (-9, 6, 'roll', 4, 1, 5), (26, 0, 'small', 3, 2, 4), (-26, 4, 'small', 0, 0, 5)],
         [(10, -8, 'maple', 5, 2, 3), (-10, -6, 'oak', 2, 3, 2), (1, -6, 'maple', 0, 0, 4), (18, -4, 'oak', 1, 3, 3), (-17, -2, 'maple', 3, 2, 4), (9, -2, 'maple', 6, 0, 4), (-6, -1, 'oak', 6, 3, 3), (3, 1, 'maple', 2, 2, 4), (15, 2, 'maple', 7, 0, 4), (-11, 3, 'maple', 1, 0, 5), (8, 4, 'oak', 4, 3, 4),
          (6, -5, 'roll', 4, 4, 5), (-3, 4, 'boat', 4, 4, 5), (21, 0, 'roll', 0, 1, 4), (-24, 3, 'birch', 2, 0, 5), (1, 8, 'small', 1, 2, 4)],
         [(-9, -6, 'maple', 0, 2, 3), (1, -6, 'oak', 5, 3, 2), (9, -4, 'maple', 7, 0, 3), (-4, -2, 'maple', 4, 0, 4), (6, 0, 'oak', 0, 3, 3), (-11, 0, 'oak', 2, 3, 4), (-1, 3, 'maple', 1, 2, 4), (12, 2, 'maple', 6, 0, 4), (3, -3, 'boat', 4, 4, 5), (-7, 4, 'roll', 0, 4, 4), (20, 5, 'small', 0, 0, 5), (-18, -3, 'birch', 3, 0, 5)],
         [(-7, -3, 'maple', 0, 0, 4), (2, -4, 'oak', 2, 3, 3), (-3, 1, 'maple', 6, 2, 4), (6, 1, 'maple', 3, 0, 4), (1, -1, 'roll', 0, 4, 5), (-11, 3, 'small', 4, 0, 5), (13, -3, 'boat', 0, 4, 4)]][n]
    c = Cv(w, h)
    for (x, y, name, turn, r, k) in L:
        _leaf_at(c, fx + x, fy - 3 + y, name, turn, RAMP[(MIXED + ('maple_orange',))[r]], k)
    return c.a, (fx, fy)


# a stepping stone's outline, typed as corners (x, y from its middle): five or six, no two stones alike
SLABS = [[(-13, -1), (-8, -7), (4, -8), (12, -4), (13, 2), (5, 6), (-7, 6)], [(-10, -5), (0, -8), (10, -6), (12, 0), (7, 6), (-5, 7), (-12, 2)], [(-14, -3), (-5, -7), (7, -6), (14, -1), (9, 5), (-3, 5), (-11, 4)],
         [(-9, -7), (3, -8), (11, -5), (11, 3), (4, 7), (-8, 6), (-12, 0)], [(-14, 0), (-10, -5), (2, -5), (9, -8), (14, -3), (12, 4), (0, 6), (-10, 5)], [(-8, -6), (6, -7), (10, -1), (13, 5), (2, 7), (-9, 5), (-11, -1)]]


# where the turf has crept over each: (which way from its middle, half its width, how far)
TURF = [[(1.9, 4, 3), (.5, 3, 3), (-2.4, 3, 2)], [(2.5, 4, 3), (1.1, 2, 2)], [(1.5, 5, 3), (-.7, 3, 2)], [(2.2, 3, 3), (.7, 4, 4), (-1.7, 3, 2)], [(1.0, 3, 2), (2.7, 4, 3)], [(1.7, 6, 3), (-2.7, 2, 2)]]


def slab(n):
    """a stepping stone: a flat worn slab let into the ground: one level face, one tone and a half; a lip a px thick on its near right side; the grass grows over its rim all round"""
    w, h = 38, 26
    fx, fy = 19, 13
    rng = np.random.default_rng(1600 + n)
    ramp = ['#34303a', '#4f4a50', '#6c6764', '#89837a', '#9f998b', '#b3ac9b', '#c9c2ae']
    from PIL import Image as _I, ImageDraw as _D
    i_ = _I.new('L', (w * 8, h * 8))
    _D.Draw(i_).polygon([((fx + x * 1.04 + .5) * 8, (fy + y * 1.04 + .5) * 8) for x, y in SLABS[n]], fill=255)
    face = ndi.gaussian_filter(np.asarray(i_).astype(float), 11).reshape(h, 8, w, 8).mean((1, 3)) > 128      # its corners worn round, its edge in long quiet steps
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    c = Cv(w, h)
    lip = np.roll(face, 1, 0) & ~face
    c.on(lip, ramp[1])
    g = ndi.gaussian_filter(rng.normal(size=(h, w)), (1.0, 2.2))
    g /= g.std()
    c.on(face, ramp[4])
    c.on(face & (g > .9), ramp[5]), c.on(face & (g < -1.1), ramp[3])                    # hardly any tone in it: it lies level
    inn = ndi.binary_erosion(face)
    c.on(face & ~inn & (((xs - fx) * .5 + (ys - fy)) < -3), ramp[6])
    c.on(face & ~inn & (((xs - fx) * .5 + (ys - fy)) > 3), ramp[3])
    x, y = float(fx + (3, -5, 6, -2, 5, 1)[n]), fy - 7.
    for q in range((8, 11, 6, 0, 13, 5)[n]):                                                    # a crack, from the rim in
        if face[int(y), int(x)]:
            c.px(int(x), int(y), ramp[2])
        x, y = x + rng.choice((-1, 0, 0, 1)) + (.4, .5, -.6, 0, -.5, .3)[n], y + 1
    if n == 3:                                                                       # one has a corner off, a little lower, the grass in the break
        k = face & ((xs - fx) * .8 + (ys - fy) > 8.5)
        c.on(k, ramp[3]), c.on(k & ~np.roll(k, 1, 1), ramp[1])
    if n in (1, 5):                                                                  # lichen
        k = face & (np.hypot((xs - fx - (6, -4)[n == 5]) / 3.4, (ys - fy + (2, -1)[n == 5]) / 1.9) + .25 * g < 1)
        c.on(k, '#9a9a6c'), c.on(k & ~np.roll(k, 1, 0), '#b4b184')
    # turf over the edge: two or three broad tongues of it, not a fringe: each a low mound of blades, the longest in its middle, most of it in front
    ey, ex = np.nonzero(face & ~inn)
    A = np.arctan2(ey - fy, ex - fx)
    for (a0, half, up) in TURF[n]:
        i = int(np.argmin(np.abs(np.angle(np.exp(1j * (A - a0))))))
        for q in range(-half, half + 1):
            x_ = int(ex[i]) + q
            col_ = np.nonzero(face[:, min(w - 1, max(0, x_))])[0]
            if not (1 < x_ < w - 2) or not len(col_):
                continue
            y_ = int(col_.max()) + 1 if np.sin(a0) > 0 else int(col_.min())
            t_ = int(round(up * (1 - (q / (half + 1.)) ** 2) + (0, .9, -.5, .5, -.9)[(q + n) % 5]))
            for e in range(-1, t_):
                c.px(x_, y_ - e, GRASS[min(3, 1 + (e > 0) + (e >= t_ - 1))])
    return c.a, (fx, fy)


# carved by hand and by nobody who meant well: # = cut out. One eye never like the other, the mouths cut deep and askew
FACES = {
    'a': ['##.............##.', '####.........#####', '.#####......######', '...###......#####.', '.............###..', '..................', '##..............##', '####...###....####', '.######.#.#######.', '..##############..', '....####..####....', '......#...##......'],
    'b': ['.##...............##....', '.#####..........####....', '...#####......####......', '.....###......##........', '........................', '#.....................#.', '###......#####......###.', '.######.########.#####..', '..##################....', '....#####...#####.......', '......##......#.........'],
    'c': ['..##.......##..', '.####.....####.', '#####.....#####', '####.......####', '##...........##', '......###......', '.....#####.....', '....###.###....', '....##...##....', '....#######....', '....#######....', '....##.####....', '.....#.###.....', '......###......', '.......##......'],
    's': ['##......##', '.###..###.', '..#....#..', '..........', '#........#', '####..####', '.########.', '..##..##..'],        # the small ones, for the field's own pumpkins: few cuts and big ones
    't': ['.##...##.', '###...###', '.#.....#.', '.........', '...###...', '..#####..', '..#####..', '...###...'],
}
CARVED = {'a': (14.6, 11.6, 9, 1, None), 'b': (17.6, 9.8, 11, -1, None), 'c': (11.6, 13.8, 7, 1, None)}
CARVEDW = {'a': (16.8, 9.2, 9, -1, None), 'b': (12.2, 12.8, 7, 1, None), 'c': (15.2, 10.6, 8, -1, None)}           # picked out for carving: bigger than the field's


def carve(c, x, y, face, ramp, squeeze=1.0, small=False):
    """cut a face into the pumpkin c, its middle at (x, y): inside it is dark, a candle end low in it that by day is no more than an ember; the cut's
    lower lip shows the flesh, its right side the thickness of the rind. -> the holes, how far down each px lies in them (0-1)"""
    rows = FACES[face]
    wd = len(rows[0])
    m = np.zeros((c.h, c.w), bool)
    for j, row in enumerate(rows):
        for q, ch in enumerate(row):
            X, Y_ = int(np.floor(x + (q - wd / 2 + .5) * squeeze + .5)), int(np.floor(y + j - len(rows) / 2. + .5))     # (floor: round() goes to the even px and leaves every second column out: bars)
            if ch == '#' and c.m[Y_, X]:
                m[Y_, X] = True
    yy = np.nonzero(m)[0]
    f = (np.mgrid[0:c.h, 0:c.w][0] - yy.min()) / max(1, np.ptp(yy))
    under = np.roll(m, 1, 0) & ~m & c.m
    side = np.roll(m, 1, 1) & ~m & c.m & ~under
    c.on(m, '#26101a')
    c.on(m & (f > .55), '#451a1a')
    c.on(m & (f > .78), '#7a3018' if not small else '#5c241a')
    c.on(m & ~np.roll(m, 1, 0), '#17090d')
    if small:
        under &= f > .5
    c.on(under, ramp[5])
    c.on(side, ramp[1])
    return m, f


def jack(kind, seed, squeeze=1.0, off=0.0):
    """a carved pumpkin. kind jack: one of CARVED; jackwhite: a pale one; jackfield, jackfieldwhite: the field's own pumpkin of that letter, all at once with a face
    in it. Its moonlight carries the candle: by night the face is what one sees. -> its layers"""
    v, white, field = 'abc'[seed - 1], kind.endswith('white'), kind.startswith('jackfield')
    T = (GOURDW if white else GOURD) if field else CARVEDW if white else CARVED
    d = gourd('pumpkinwhite' if white else 'pumpkin', seed, None if field else T[v])
    rx, ry = T[v][:2]
    c = Cv(d['img'].shape[1], d['img'].shape[0])
    c.a = d['img'].copy()
    face = ('t' if v == 'c' else 's') if field else {'a': 'b', 'b': 'c', 'c': 'a'}[v] if white else v      # (the pale ones: other pumpkins, other faces)
    m, f = carve(c, d['foot'][0] + off + (-1 if field and v == 'b' and not white else 0), d['foot'][1] - 1 - ry * (.86 if field else .84), face, RAMP['pumpkinwhite' if white else 'pumpkin'], squeeze, small=field)
    mo = d['moon'].copy()
    near, mid, wide = [ndi.binary_dilation(m, iterations=q) & ~m & c.m for q in (1, 3, 5)]      # the rind glows round the cuts, less and less
    mo[wide] = (200, 84, 28, 34)
    mo[mid] = (230, 104, 34, 72)
    mo[near] = (250, 124, 44, 130)
    for a, col in ((0, (255, 146, 46)), (.25, (255, 182, 66)), (.5, (255, 214, 98)), (.75, (255, 240, 160))):
        mo[m & (f >= a)] = col + (255,)
    return dict(d, img=c.a, wind=c.a, wind2=c.a, moon=mo)


RAMP['jack'], RAMP['jackwhite'] = RAMP['pumpkin'], RAMP['pumpkinwhite']
RAMP['jackfield'], RAMP['jackfieldwhite'] = RAMP['pumpkin'], RAMP['pumpkinwhite']


# ---------------------------------------------------------------- the hollow tree by the east road: one of its kind
PALE = ['#38363d', '#63615f', '#8b8980', '#b0ad9f', '#d2cdbb']                          # dead longer than the others: bleached
DEADS['hollow_a'] = dict(size=(184, 186), bole=[(0, 7, 14.4), (1, 20, 12.4), (0, 46, 11.4), (3, 72, 10.2), (6, 92, 9.0)],
                         limbs=[[(-3, 66, 6.0), (-18, 84, 4.4), (-26, 104, 3.2), (-44, 114, 2.1), (-48, 134, 1.0)], [(7, 74, 5.4), (24, 82, 3.8), (38, 78, 2.8), (48, 90, 1.8), (62, 90, .9)],
                                [(2, 84, 4.6), (-4, 106, 3.8), (6, 124, 3.0), (3, 138, 2.6)], [(-22, 94, 2.6), (-36, 88, 2.0), (-46, 94, 1.0)]],
                         snap=[2], top=True, hollow=(-30, 300, 1, 1), scar=(-6, 88, 66), roots=[(-29, 0, 6.0), (28, 0, 5.8), (-15, 8, 4.6), (16, 8, 4.4)], twig=(16, 2), more=[('door',)])
RAMP['hollowtree'] = RAMP['deadoak']


def _door(c, fx, fy):
    """the trunk split open like a door that stands ajar: its right side a slab swung outward, thick, its edge lit; dark inside at the top, lower down the wood
    laid bare and carved, the same few marks over and over"""
    prof = (0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 6, 6, 7, 7, 7, 6, 6, 6, 6, 5, 5, 5, 5, 4)      # half its width, from the top (54 px up) down
    marks = {21: (-4, 0), 22: (-4, -2, 0, 2), 23: (-4, -2, 0, 2), 24: (-4, -2, 0, 2, 4), 25: (-4, -2, 0, 1, 2), 26: (-4, -2, -1, 0, 2), 27: (-4, -3, -2, 0), 28: (-5,)}      # four strokes and one across
    for i, r in enumerate(prof):
        y, m = fy - 54 + i, int(round(fx - 1 + .9 * np.sin(i * .19)))
        for x in range(m - r, m + r + 1):
            if i > 35 + (2, 5, 3, 6, 4, 1, 5, 2)[(x - m) % 8]:                          # it runs out below in points, back into the bark
                continue
            u, floor_ = (x - m + r) / max(1., 2. * r), 36 - (3, 4, 4, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1, 1, 0)[min(14, x - m + 7)]
            if i >= floor_:                                                         # what has crumbled down inside, a loose heap against the left wall
                q = i - floor_
                col = ('#7a553c' if u < .5 else '#5e4030') if q == 0 else '#47302a' if (x * 5 + i * 3) % 7 else '#6a4936'
            elif (x - m) in marks.get(i, ()):                                        # somebody has been counting, on the back wall
                col = '#5c4840'
            else:                                                                    # the back of the hollow, just to be made out low down, its left side by the light that falls in
                col = '#17131b' if i < 21 + (3, 1, 2, 0, 1, 3, 2, 4)[(x - m) % 8] else '#251c22' if u > .55 else '#30252a'
            c.px(x, y, col if x < m + r - 1 or i >= floor_ else '#241c22')
        if i > 38:
            continue
        c.px(m - r - 1, y, DEAD[0]), c.px(m - r - 2, y, DEAD[4] if i % 7 else DEAD[3])                                             # the worn left lip
        for q in range(3 if 4 < i < 38 else 1):                                         # the slab's edge, then its face
            c.px(m + r + 1 + q, y, (DEAD[4], DEAD[3], DEAD[1])[q])
        if i < 19:                                                                      # its shade falls into the hole
            c.px(m + r, y, '#0f0c13')


SNAGMORE['door'] = _door


def hollowtree(kind, seed):
    d = deadoak(kind, seed)
    fx, fy = d['foot']
    for l in ('img', 'wind', 'wind2'):
        c = Cv(d[l].shape[1], d[l].shape[0])
        c.a = d[l].copy()
        for i in range(5):
            c.on((c.a[..., :3] == np.array(Y.rgb(DEAD[i]))).all(-1) & c.m, PALE[i])
        mo = d.get({'img': 'moon', 'wind': 'wind_moon', 'wind2': 'wind2_moon'}[l])
        yy, xx = np.mgrid[0:c.h, 0:c.w].astype(float)
        for (x, y, n, r_) in ((-11, 3, 7, 22), (-3, 5, 4, 15), (3, 4, 9, 26), (10, 5, 5, 16)):                            # four candles in the split's mouth, burnt down unevenly, wax run down them
            X, Y_ = fx + x, fy + y
            for j in range(n):
                c.px(X, Y_ - j, '#f6ecd0'), c.px(X + 1, Y_ - j, '#e0cda4'), c.px(X + 2, Y_ - j, '#a68e68')
            for (u, v, col) in ((-2, 1, '#3a2c2c'), (-1, 1, '#8f7a5a'), (0, 1, '#b39c74'), (1, 1, '#a08a66'), (2, 1, '#7c684e'), (3, 1, '#3a2c2c'), (4, 1, '#3a2c2c'), (4, 0, '#3a2c2c'), (0, 2, '#3a2c2c'), (1, 2, '#3a2c2c'), (2, 2, '#3a2c2c'), (3, 2, '#3a2c2c')):      # a pool of wax, dark round it
                c.px(X + u, Y_ + v, col)
            c.px(X - 1, Y_, '#e8dab8'), c.px(X + 3, Y_, '#a8946c'), c.px(X - 1, Y_ - n + 2, '#efe2c0'), c.px(X - 1, Y_ - n + 3, '#efe2c0'), c.px(X + 1, Y_ - n, '#3a2a20')
            F_ = ((1, 1, '#fff6c8'), (0, 1, '#ffd878'), (1, 2, '#fff0a8'), (0, 2, '#ffb040'), (2, 2, '#ffb040'), (1, 3, '#ffd060'), (1, 4, '#ff9a38'), (1, 5, '#e8702c'))
            for (u, v, col) in F_:
                c.px(X + u, Y_ - n - v, col)
            if mo is not None:
                g = np.hypot(xx - X - 1, (yy - Y_ + n + 2) * .8) / r_                      # their light on the bark and in the hollow: warm, and stronger than the moon
                on = c.m & (g < 1)
                a_ = (235 * np.clip(1 - g, 0, 1) ** 1.3).astype(int)
                up_ = on & (a_ > mo[..., 3])
                mo[up_, :3] = (255, 150, 62)
                mo[up_, 3] = a_[up_]
                for j in range(n):
                    mo[Y_ - j, X:X + 2] = (255, 206, 140, 235)
                for (u, v, col) in F_:
                    mo[Y_ - n - v, X + u] = (255, 240, 190, 255) if v < 4 else (255, 190, 100, 255)
        d[l] = c.a
    gx, gy = d['ground_foot']                                                        # under each candle a small dark round, longer to the right
    for (x, y) in ((-11, 3), (-3, 5), (3, 4), (10, 5)):
        for (rx, ry, off, v) in ((5.4, 2.4, 2.4, SH_A), (3.2, 1.5, 1.2, 150)):
            yy, xx = np.mgrid[0:d['shadow'].shape[0], 0:d['shadow'].shape[1]]
            on = ((xx - gx - x - 1 - off) / rx) ** 2 + ((yy - gy - y + (d['foot'][1] - fy) - .8) / ry) ** 2 < 1
            d['shadow'][on, :3], d['shadow'][on, 3] = SHADE, np.maximum(d['shadow'][on, 3], v)
    return d


# ---------------------------------------------------------------- the last of the ores, deep in the mine: clear crystals grown out of a block
RAMP['ore_gem'] = ['#2b2733', '#403b48', '#575361', '#706d7b', '#8b8996', '#a9a8b2', '#c6c6cc']
ORE['ore_gem'] = None
GEMC = ['#173a4c', '#1f6072', '#2f8f98', '#58bdb8', '#9be0d2', '#e2fbf0']
STONES.update({'ore_gem_a': dict(size=(46, 44), blocks=[(-2, 0, 13, 9, 9, .4, 61), (10, 3, 5, 4, 5, .9, 62)], moss=0), 'ore_gem_b': dict(size=(46, 44), blocks=[(3, 0, 12, 8, 10, 1.1, 63), (-9, 2, 6, 5, 6, .2, 64)], moss=0),
               'ore_gem_c': dict(size=(46, 44), blocks=[(0, 0, 14, 9, 7, .8, 65)], moss=0)})
GEMS = {'a': [(-6, 6, -.45, 12, 2.4), (6, 6, .5, 11, 2.2), (0, 7, .05, 20, 3.4), (-3, 3, -.75, 8, 1.8), (4, 2, .25, 9, 2.0)], 'b': [(9, 7, .55, 10, 2.0), (-1, 8, -.35, 17, 3.0), (5, 7, .15, 14, 2.6), (2, 3, -.1, 7, 1.8)],
        'c': [(-7, 5, -.6, 13, 2.6), (7, 5, .35, 17, 3.0), (0, 5, -.1, 11, 2.4), (3, 2, .7, 9, 1.8), (-3, 2, -.3, 6, 1.6)]}                    # (x, height it grows from, its lean, length, half width)


def gem(kind, seed):
    d = stone(kind, seed)
    h, w = d['img'].shape[:2]
    fx, fy = d['foot']
    c = Cv(w, h)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    mo = d['moon'].copy()
    for (x, up, lean, ln, r) in GEMS['abc'[seed - 1]]:
        ux, uy = np.sin(lean), -np.cos(lean)
        px_, py_ = xs - fx - x, ys - fy + up
        t, s = px_ * ux + py_ * uy, -px_ * uy + py_ * ux                               # along it, across it
        r, ln = r * 1.18, ln * 1.12
        on = (t > -1) & (t < ln) & (s > -np.minimum(r, (ln - t) * .95 + .2)) & (s < np.minimum(r, (ln - t) * .42)) & (ys < fy)          # its point: one long slope, one short
        o = Cv(w, h)
        tip = (t > ln - r * 2.2) & (s > r - (ln - t) * .9)
        k = np.where(s < -r * .3, 4, np.where(s < r * .35, 3, 1)) + 1.4 * tip * (s < r * .5) - (t < ln * .22)
        for q in range(6):
            o.on(on & (np.clip(k, 0, 5) == q), GEMC[q])
        o.on(on & (np.abs(s + r * .3) < .5) & (t > ln * .35), GEMC[5])
        W.ring_out(o)
        c.over(o)
        for q in range(-int(r) - 2, int(r) + 3):                                       # the rock closes round its foot in broken pieces
            X, Y_ = int(round(fx + x + q)), int(round(fy - up + 1 + abs(q) * .3))
            for j in range((2, 0, 1, 3, 1)[(q + 9) % 5]):
                if c.m[Y_ - j, X] or j == 0:
                    c.px(X, Y_ - j, RAMP['ore_gem'][(4, 3, 1)[min(2, j)] if q < 1 else 2])
        mo[on & (s < r * .35)] = (110, 220, 220, 120)
        mo[on & tip & (s < 0)] = (200, 255, 245, 230)
    a = Cv(w, h)
    a.a = d['img'].copy()
    a.over(c)
    a.on(c.m & (a.a[..., :3] == 0).all(-1), GEMC[0])
    return dict(d, img=a.a, wind=a.a, wind2=a.a, moon=mo)


def thing(name):
    """one picture under the game's own name. -> dict(img, moon, foot, touch, flat)"""
    k, _, n = name.rpartition('_')
    if k in ('leaves', 'stepstone'):
        a, foot = (drift if k == 'leaves' else slab)(int(n))
        return dict(img=a, moon=leafmoon(a, .50, .30) if k == 'leaves' else leafmoon(a, .10, .10), foot=list(foot), touch=[], flat=1)
    d = {'jack': lambda: jack('jack', 1), 'jack_b': lambda: jack('jack', 1), 'jack_b_e': lambda: jack('jack', 1, squeeze=.6, off=6.0)}[name]()
    return dict(img=d['img'], moon=d['moon'], foot=d['foot'], touch=d['touch'], flat=0, shadow=d['shadow'], ground_foot=d['ground_foot'])


THINGS = ['leaves_%d' % i for i in range(4)] + ['stepstone_%d' % i for i in range(6)] + ['jack_b', 'jack_b_e']
ONE = {'hollowtree'}                                                                   # kinds of which only one stands
KINDS.update(hollowtree=hollowtree, ore_gem=gem, hedge=hedge, hedgev=hedge, creeper=creeper, ore_copper=stone, ore_iron=stone, ore_coal=stone, jack=jack, jackwhite=jack, jackfield=jack, jackfieldwhite=jack)


# ================================================================ the other seasons (src/seasons.js: after the story the year turns: winter, spring, summer, fall)
# Spring and summer: the same leaves in other colours, typed ramps; the tool works out which colour becomes which (plants.py seasons). Winter: the leafy ones
# bare, their own limbs grown out to twigs through the room their crown had; the evergreens under snow; what is stiff and low with a cap of it.
SNOW = ['#7f8fb0', '#a9b7cf', '#cdd8e6', '#e8eff6', '#fbfdff']
BARE = ('maple_gold', 'maple_red', 'maple_green', 'maple_orange', 'oak_green', 'oak_russet', 'birch_gold', 'birch_green', 'apple_green', 'apple_gold', 'willow', 'bush_green', 'bush_gold', 'bush_red', 'elder', 'sumac')
EVER = ('spruce', 'pine', 'holly', 'juniper', 'hedge', 'hedgev')
_S = {                                                                               # summer, spring
    'maple_gold': (['#26383a', '#314f3d', '#43693f', '#5b8445', '#7a9d4f', '#9cb762', '#c3d183'], ['#384a35', '#4e673b', '#6c8641', '#8ba34b', '#a9bc5c', '#c5d077', '#dfe3a0']),
    'maple_orange': (['#24343a', '#2d493f', '#3c6240', '#527c43', '#6f964b', '#91b05c', '#b9ca7c'], ['#43442f', '#605f38', '#81803f', '#a19d4b', '#bcb760', '#d2cc7e', '#e7e1a8']),
    'maple_red': (['#2b2f38', '#38433c', '#4c5b3d', '#657542', '#838f4c', '#a3a95e', '#c6c580'], ['#4a2f33', '#6d4238', '#94593f', '#b4764a', '#c9965e', '#dab47d', '#eacfa6']),
    'maple_green': (['#20333a', '#284840', '#365f42', '#4a7845', '#66914c', '#88ab5b', '#b2c67b'], ['#33472f', '#476437', '#63823f', '#819f49', '#a0b858', '#bfcd73', '#dbe19c']),
    'oak_green': (['#1f2e33', '#294238', '#385839', '#4c6f3c', '#678646', '#879f55', '#aebb74'], ['#3f4531', '#5a6139', '#797f41', '#979b4b', '#b2b45d', '#cacb79', '#e1dfa2']),
    'oak_russet': (['#222f31', '#2f4435', '#415a37', '#58713c', '#748846', '#94a056', '#b9bc76'], ['#45422f', '#635d38', '#837b41', '#a1974c', '#b9b060', '#d0c87d', '#e5dda6']),
    'birch_gold': (['#2c3f38', '#3c583f', '#527443', '#6e8f4b', '#90a958', '#b2c26e', '#d5d994'], ['#48563b', '#647643', '#84964d', '#a2b25a', '#bcc86f', '#d4db8d', '#e9ebb5']),
    'birch_green': (['#293c39', '#37553f', '#4c7043', '#668b4a', '#87a556', '#aabf6b', '#cfd790'], ['#43533a', '#5e7242', '#7e924b', '#9caf57', '#b8c66b', '#d1d989', '#e7eab1']),
    'apple_green': (['#26373a', '#33503f', '#466a42', '#5f8447', '#7e9d51', '#a0b665', '#c6d087'], ['#4b5a43', '#6d7d58', '#94a077', '#d6b3ad', '#eccbc6', '#f7e2dd', '#fffaf6']),
    'apple_gold': (['#28363a', '#354e3f', '#496842', '#638247', '#839a51', '#a5b365', '#cacd87'], ['#4d5842', '#707a57', '#979d76', '#dcbcae', '#efd2c8', '#f8e6df', '#fffbf7']),
    'willow': (['#24352f', '#334a36', '#48633a', '#647c42', '#869650', '#aab068', '#cccb8c'], ['#3f4c31', '#5b6a39', '#7b8a42', '#9aa74e', '#b5be63', '#cfd381', '#e6e5a9']),
    'bush_green': (['#1d3033', '#274639', '#365e3f', '#4b7743', '#68904c', '#8aa95c', '#b3c47c'], ['#334531', '#48613a', '#648043', '#829d4e', '#a1b65f', '#c0cb7a', '#dce0a3']),
    'bush_gold': (['#26362f', '#365036', '#4d6b3b', '#698642', '#8b9f4e', '#aeb865', '#d0d18a'], ['#4a4b2e', '#6a6936', '#8c893f', '#aaa64b', '#c3be60', '#d8d37f', '#ebe6a9']),
    'bush_red': (['#27303a', '#334740', '#456042', '#5d7a47', '#7b9351', '#9dab63', '#c3c785'], ['#48362f', '#695039', '#8c6e44', '#a98c51', '#c0a866', '#d5c285', '#e8daad']),
    'elder': (['#212f33', '#2e4539', '#405d3c', '#577642', '#748f4c', '#96a85d', '#bcc37e'], ['#36472f', '#4d6338', '#6a8240', '#889f4b', '#a6b85c', '#c4cd78', '#dfe2a1']),
    'sumac': (['#23343a', '#2d4b41', '#3d6545', '#548049', '#739a53', '#97b466', '#bfce89'], ['#4b3f2f', '#6b5b38', '#8c7b42', '#a89a4d', '#c0b562', '#d5cc80', '#e9e1aa']),
    'fern_green': (['#1c3230', '#284a3b', '#396542', '#508046', '#6f9a4e', '#93b35e', '#bccd7f'], ['#33482f', '#4a6637', '#68873f', '#89a64a', '#a9bf5d', '#c7d279', '#e1e5a4']),
    'reeds': (['#243530', '#345036', '#4b6a3a', '#678443', '#889c50', '#acb469', '#cfcd8d'], ['#434a30', '#5f6839', '#7f8744', '#9da352', '#b8ba68', '#d0cf87', '#e6e2af']),
    'tgrass': (['#29402e', '#395b34', '#4f7639', '#6b9041', '#8ca94f', '#b0c067', '#d3d68c'], ['#3b5230', '#537137', '#72913f', '#92ae4b', '#b1c55e', '#cdd87c', '#e5e9a7']),
    'tgold': (['#4a4a2c', '#6a6833', '#8b873d', '#a9a24a', '#c3b95f', '#d9cd7e', '#ebdfa8'], ['#40522f', '#5b7037', '#7b8f40', '#9aab4d', '#b7c262', '#d1d580', '#e8e7aa']),
    'weeds': (['#25362d', '#364e34', '#4d683a', '#6a8344', '#8b9c52', '#aeb46b', '#cfcc90'], ['#37492e', '#4f6637', '#6d8541', '#8da24e', '#acba62', '#c9cf80', '#e3e3aa']),
    'creeper': (['#1c3034', '#264738', '#36603d', '#4c7a42', '#6a944c', '#8dae5e', '#b6c97f'], ['#47322f', '#5f5136', '#767240', '#92914b', '#aeae5f', '#c8c97d', '#e1e0a7']),
    'corn': (['#22372f', '#305236', '#456e3c', '#608a45', '#83a451', '#a9bd68', '#cfd68e'], ['#3a4f2f', '#527037', '#719040', '#92ad4c', '#b1c460', '#cdd77e', '#e6e8a9']),
    'barley': (None, ['#3d5130', '#577038', '#779041', '#97ac4e', '#b5c262', '#d0d580', '#e7e7ab']),
    'hedge': (['#1a2d2f', '#234338', '#31593d', '#456f42', '#60874a', '#81a058', '#a8ba75'], ['#253a30', '#355439', '#4b7040', '#678c49', '#88a755', '#abc06c', '#cdd691']),
}
_S['hedgev'] = _S['hedge']
OTHER = {'spring': {'fern': 'fern_green'}, 'summer': {'fern': 'fern_green'}, 'winter': {'fern_green': 'fern'}}      # what isn't there in that season, and what stands in its place
BLOOM = ['#d9bfa9', '#efe0cb', '#fffaf0']


def in_season(kind, seed, season):
    """the piece drawn again with that season's ramp; its fruit in flower in spring"""
    ramp = _S.get(kind, (None, None))[season == 'spring']
    if ramp is None:
        return None
    keep, kt = RAMP[kind], AUTUMN.get(kind)
    RAMP[kind] = ramp
    if kt is not None:
        AUTUMN[kind] = kt if kind in ('hedge', 'hedgev') else [M(c, ramp[min(6, i + 1)], .5) for i, c in enumerate(ramp)]
    try:
        d = tree(kind, seed)
    finally:
        RAMP[kind] = keep
        if kt is not None:
            AUTUMN[kind] = kt
    return d


def recolour(kind, season):
    """which colour becomes which in that season: read off the three pieces drawn both ways, px by px. -> [(from, to), ...]"""
    votes = {}
    for seed in (1, 2, 3):
        b = in_season(kind, seed, season)
        if b is None:
            return []
        a = tree(kind, seed)
        for l in ('img', 'wind'):
            m = a[l][..., 3] > 0
            for p, q in zip(map(tuple, a[l][m][:, :3]), map(tuple, b[l][m][:, :3])):
                votes.setdefault(p, {}).setdefault(q, 0)
                votes[p][q] += 1
    out = {p: max(v, key=v.get) for p, v in votes.items()}
    if season == 'spring' and kind.startswith(('apple', 'elder')):                    # in flower where the fruit was
        own = {tuple(Y.rgb(c)) for c in BARKG + BARK}
        for (r, g, b) in [tuple(int(c) for c in p) for p in out]:
            if r + g + b > 150 and tuple(int(c) for c in out[r, g, b]) == (r, g, b) and (r, g, b) not in own and (kind == 'elder' and b >= g or kind != 'elder' and (r > 1.45 * g or r > 150 and b < .6 * g)):
                s = r + g + b
                out[r, g, b] = tuple(Y.rgb(BLOOM[0 if s < 190 else 1 if s < 380 else 2]))
    return [('#%02x%02x%02x' % tuple(int(c) for c in p), '#%02x%02x%02x' % tuple(int(c) for c in q)) for p, q in sorted(out.items()) if p != q]


# ---------------------------------------------------------------- winter
def colonize(wood, room, sd, gap=7.0, step=3.0, reach=26, kill=5.5, bias=(0, -.18)):
    """limbs grown out into the room their crown had: each free spot draws the nearest wood toward it, a step at a time; how thick a bough is follows from how
    many twigs hang on it. -> nodes [x, y], their parents (-1: on the old wood), their half widths"""
    rng = np.random.default_rng(sd + 5)
    A = np.array(_poisson(ndi.binary_erosion(room, iterations=2), gap, rng), float)
    dt = ndi.distance_transform_edt(wood)
    ridge = wood & (dt >= ndi.maximum_filter(dt, 3) - .01) & ndi.binary_dilation(room, iterations=3)
    ys, xs = np.nonzero(ridge)
    N = [(float(x), float(y)) for x, y in zip(xs, ys)][::2]
    par, n0 = [-1] * len(N), len(N)
    cap = [float(dt[int(y), int(x)]) for x, y in N]
    if not N or not len(A):
        return N, par, cap, n0
    for _ in range(140):
        P_ = np.array(N)
        D = np.hypot(A[:, None, 0] - P_[None, :, 0], A[:, None, 1] - P_[None, :, 1])
        j = D.argmin(1)
        d = D[np.arange(len(A)), j]
        A, j, d = A[d > kill], j[d > kill], d[d > kill]
        if not len(A):
            break
        near = d < reach if (d < reach).any() else d < d.min() + 6
        grown = 0
        for i in np.unique(j[near]):
            v = A[near & (j == i)] - P_[i]
            u = (v / np.hypot(v[:, 0], v[:, 1])[:, None]).mean(0) + bias + rng.normal(0, .22, 2)
            u /= np.hypot(*u) + 1e-6
            q = P_[i] + u * step
            if np.hypot(P_[:, 0] - q[0], P_[:, 1] - q[1]).min() > step * .45:
                N.append((float(q[0]), float(q[1])))
                par.append(int(i))
                grown += 1
        if not grown:
            break
    r = np.zeros(len(N))
    s = np.zeros(len(N))
    for i in range(len(N) - 1, n0 - 1, -1):
        r[i] = max(.45, s[i] ** (1 / 2.1)) if s[i] else .45
        s[par[i]] += r[i] ** 2.1
    return N, par, [cap[i] if i < n0 else r[i] for i in range(len(N))], n0


def bank(c, foot, half, high=4, seed=0):
    """a low drift of snow against the foot of a thing"""
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    e = (xs - foot[0]) / half
    top = foot[1] + 1 - high * np.clip(1 - e * e, 0, 1) ** .7 - .8 * np.sin(xs * .6 + seed) * (np.abs(e) < .9)
    m = (np.abs(e) < 1) & (ys >= top) & (ys <= foot[1] + 2 - 2.0 * e * e)
    c.a[(ys > foot[1] + 2) & (np.abs(e) < 1.6)] = 0                                 # nothing sticks out below it
    c.on(m, SNOW[3])
    c.on(m & (ys < top + 1.2) & (xs < foot[0] + half * .5), SNOW[4])
    c.on(m & (ys > foot[1] + .2 - 1.5 * e * e) & (xs > foot[0] - half * .4), SNOW[2])


def lying(c, thick, seed, more=1):
    """snow lies along the top of whatever is wide enough to hold it"""
    m = c.m.copy()
    ys, xs = np.nonzero(m & ~np.roll(m, 1, 0))
    top = np.zeros_like(m)
    top[ys, xs] = True
    run = ndi.binary_opening(ndi.binary_dilation(top, np.ones((3, 1))), np.ones((1, 3))) & top & ndi.binary_dilation(thick, iterations=1)
    for (y, x) in zip(*np.nonzero(run)):
        c.px(x, y, SNOW[3 if (x + seed) % 5 else 2])
        for q in range(1, more + 1):
            if y - q > 0 and not m[y - q, x] and run[max(0, y - 1):y + 2, max(0, x - q)].any() and run[max(0, y - 1):y + 2, min(c.w - 1, x + q)].any():
                c.px(x, y - q, SNOW[4])


def bared(kind, seed):
    """a leafy piece in winter. -> its layers (no wind: there is nothing for it to take hold of)"""
    d = tree(kind, seed)
    cp, wood = dict(CAP), dict(LAST)
    bark, foot, sd = cp['bark'], cp['foot'], cp['sd']
    h, w = cp['wd'].shape[:2]
    rng = np.random.default_rng(sd + 9)
    tubes, limbs = [], []
    for i, l in enumerate(wood['tubes']):                                            # under the leaves the limbs were laid out straight and blunt: here each has its crooks and runs out thin
        up = l[0][1] - l[-1][1] > 6
        if up and (i or kind.split('_')[0] in ('bush', 'elder', 'sumac')):
            q = curve(l)[::3]
            t = np.linspace(0, 1, len(q))
            v = np.array([q[-1, 1] - q[0, 1], q[0, 0] - q[-1, 0]]) / (np.hypot(*(q[-1, :2] - q[0, :2])) + 1e-6)
            k = (np.sin(t * 7.5 + rng.uniform(0, 6)) + .6 * np.sin(t * 15 + rng.uniform(0, 6))) * np.minimum(t * 4, 1) * min(3.2, .045 * np.hypot(*(q[-1, :2] - q[0, :2])) + .5)
            l = [(x + v[0] * o, y + v[1] * o, max(.8, r * (1 - .72 * e ** 1.15))) for (x, y, r), o, e in zip(q, k, t)]
            limbs.append(l)
        tubes.append(l)
    wd = timber(w, h, tubes, wood['bark'], wood['seed'], cleft=wood['cleft'], sink=wood['sink'])
    st = STYLE.get(kind, {})
    if 'marks' in st:
        b = curve(tubes[0])
        clear = lambda p: np.min(np.hypot(b[:, 0] - p[0], b[:, 1] - p[1]) - b[:, 2]) > .6
        out = [[p for p in l if clear(p)] for l in limbs]
        st['marks'](wd, tubes[0], [l if len(l) > 2 else limbs[i] for i, l in enumerate(out)], (foot[0], foot[1] - 2), sd)
    cp['wd'] = wd.a.copy()
    shrub = kind in ('bush_green', 'bush_gold', 'bush_red', 'elder', 'sumac')
    room = cp['cr']['m']
    if shrub:
        room = room & (np.mgrid[0:h, 0:w][0] < foot[1] - 5)
    big = kind.startswith(('maple', 'oak'))
    N, par, r, n0 = colonize(wd.m, room, sd, gap=4.2 if shrub else 5.0, step=2.4 if shrub else 3.0, kill=3.4 if shrub else 4.2, bias=(0, .55) if kind == 'willow' else (0, -.3) if shrub or kind.startswith('birch') else (0, -.12))
    fine = Cv(w, h)
    order = sorted(range(n0, len(N)), key=lambda i: r[i])
    for i in order:
        (x0, y0), (x1, y1) = N[par[i]], N[i]
        q = min(r[i], 1.0 if shrub else 3.4)
        for t in np.linspace(0, 1, int(max(abs(x1 - x0), abs(y1 - y0)) * 1.5) + 2):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            if q < .78:
                fine.px(int(round(x)), int(round(y)), bark[1 if q > .5 else 0])
                continue
            for Y_ in range(int(y - q), int(y + q) + 2):
                for X in range(int(x - q), int(x + q) + 2):
                    e = np.hypot(X - x, Y_ - y)
                    if e <= q and 0 < X < w - 1 and 0 < Y_ < h - 1:
                        v = -((X - x) * .8 + (Y_ - y) * .6) / max(q, .8)
                        if not cp['wd'][Y_, X, 3]:
                            wd.px(X, Y_, bark[3 if v > .45 else 2 if v > -.2 else 1])
    twig = fine.m & ~wd.m
    fine.a[wd.m] = 0
    W.ring_out(wd)
    a = Cv(w, h)
    a.over(fine)
    a.over(wd)
    lab, k = ndi.label(a.m, np.ones((3, 3)))
    if k > 1:
        a.a[lab != 1 + int(np.argmax(ndi.sum(a.m, lab, range(1, k + 1))))] = 0
    thick = ndi.binary_opening(wd.m, np.ones((2, 2)))
    lying(a, thick & a.m, sd)
    m = a.m.copy()
    root = np.nonzero(cp['wd'][max(0, foot[1] - 6):foot[1] + 4, :, 3].any(0))[0]
    bank(a, foot, max(6 if shrub else 12, min(30, (root.max() - root.min()) * .56)), 2.5 if shrub else 4.5, sd)
    mo = moonlit(a.a, None, m, bare=True)
    snow = np.isin(a.a[..., 0], [Y.rgb(c)[0] for c in SNOW[2:]]) & (a.a[..., 2] > 225)
    mo[snow] = (150, 180, 235, 150)
    sh = bare_shadow(m, cp['wd'][..., 3] > 0, foot)
    t = trimmed(sh, np.zeros_like(sh), SHFOOT)
    return dict(img=a.a, moon=mo, foot=list(foot), touch=d['touch'] if d['img'].shape[1] == w else touch(cp['wd'][..., 3] > 0), shadow=t['shadow'], ground_foot=t['ground_foot'])


def snowed(kind, seed):
    """an evergreen in winter: snow on the upper side of every bough, the dark green under it"""
    tree(kind, seed)
    cp = dict(CAP)
    d = tree(kind, seed)
    tone, own = cp['cr']['tone'], cp['cr']['own']
    h, w = tone.shape
    n = (d['img'].shape[1] - w) // 2
    if n > 0:
        tone, own = np.pad(tone, ((0, 0), (n, n)), constant_values=-1), np.pad(own, ((0, 0), (n, n)), constant_values=-1)
    t = ndi.gaussian_filter(np.where(tone >= 0, tone, 0).astype(float), (.7, 1.3)) + .12 * np.sin(np.mgrid[0:h, 0:tone.shape[1]][1] * .9)
    c = Cv(d['img'].shape[1], h)
    c.a = d['img'].copy()
    leaf = (tone >= 0) & c.m
    edge = leaf & ~np.roll(c.m, 1, 0)
    q1, q2, q3 = np.quantile(t[leaf], (.58, .74, .90))
    on = leaf & ((t > q1) | ndi.binary_dilation(edge, np.ones((3, 1))) & (t > np.quantile(t[leaf], .30)))
    lab, k = ndi.label(on)
    sz = ndi.sum(on, lab, range(1, k + 1))
    on &= np.isin(lab, [i + 1 for i in range(k) if sz[i] >= 5])
    c.on(on, SNOW[2])
    c.on(on & (t > q2), SNOW[3])
    c.on(on & (t > q3), SNOW[4])
    c.on(on & ~np.roll(on, -1, 0), SNOW[1])                                          # each load's under edge in shade
    f = d['foot']
    if kind in ('spruce', 'pine'):
        bank(c, f, 13, 4.5, seed)
    mo = d['moon'].copy()
    mo[on & (t > q2)] = (150, 180, 235, 130)
    return dict(d, img=c.a, moon=mo)


STRAW = ['#4a4038', '#6a5c4c', '#8b7b62', '#a8987a', '#c1b294', '#d6caaf', '#e8dfca']


def capped(d, kind=None, soft=False):
    """anything low and stiff: a cap of snow by its flat tops, a little drift at its foot; soft (grass, ferns): bleached to straw, bent under it"""
    c = Cv(d['img'].shape[1], d['img'].shape[0])
    c.a = d['img'].copy()
    clear = (c.a[..., 3] > 0) & (c.a[..., 3] < 255)                                  # (a creeper's shade on its wall stays what it is)
    c.a[clear] = 0
    if soft:
        L = c.a[..., :3] @ np.array([.3, .59, .11])
        q = np.quantile(L[c.m], (.12, .3, .5, .7, .86, .96))
        k = np.searchsorted(q, L)
        for i in range(7):
            c.on(c.m & (k == i), STRAW[i])
    m = c.m.copy()
    h, w = m.shape
    y0 = np.where(m.any(0), m.argmax(0), h)
    s = np.zeros_like(m)
    for x in range(1, w - 1):
        if y0[x] < h:
            slope = max(abs(int(y0[x]) - int(y0[max(0, x - 2)])), abs(int(y0[x]) - int(y0[min(w - 1, x + 2)])))
            n = 1 if soft else (4 if slope <= 1 else 3 if slope <= 2 else 2 if slope <= 4 else 0)
            n = min(n, int(m[:, x].sum() * .4))
            s[y0[x]:y0[x] + n + (0 if soft else (x * 7 % 5 == 0)), x] = True
    s &= m
    c.on(s, SNOW[3])
    c.on(s & ~np.roll(s, 1, 0), SNOW[4])
    c.on(s & ~np.roll(s, -1, 0) & np.roll(s, 1, 0), SNOW[1 if not soft else 3])
    xs = np.nonzero(m[max(0, d['foot'][1] - 5):].any(0))[0]
    bank(c, [int((xs.min() + xs.max()) // 2), d['foot'][1]], max(4, (xs.max() - xs.min()) * .52), 2.2 if soft else 1.6, w)
    mo = d['moon'].copy() if d.get('moon') is not None else np.zeros_like(c.a)
    mo[s] = (150, 180, 235, 150)
    k = clear & ~c.m
    c.a[k] = d['img'][k]
    return dict(d, img=c.a, moon=mo)


def dusted(kind, seed):
    """a dead tree in winter: a line of snow along every limb that is wide enough for it, a drift at its foot"""
    d = tree(kind, seed)
    c = Cv(d['img'].shape[1], d['img'].shape[0])
    c.a = d['img'].copy()
    m = c.m.copy()
    lying(c, ndi.binary_opening(m, np.ones((2, 2))), seed)
    xs = np.nonzero(m[d['foot'][1] - 6:].any(0))[0]
    bank(c, [int((xs.min() + xs.max()) // 2), d['foot'][1]], max(8, min(30, (xs.max() - xs.min()) * .54)), 4, seed)
    mo = d['moon'].copy()
    snow = (c.a[..., 2] > 225) & (c.a != d['img']).any(-1)
    mo[snow] = (150, 180, 235, 150)
    return dict(d, img=c.a, moon=mo)


WINTERS = lambda: [k for k in KINDS if not k.startswith(('ore_', 'jack')) and k not in OTHER['winter']]      # (the ores also lie in the mine, where no snow falls)


def in_winter(kind, seed):
    if kind in ('deadoak', 'deadtree', 'snag', 'hollowtree'):
        return dusted(kind, seed)
    if kind in BARE:
        return bared(kind, seed)
    if kind in EVER:
        return snowed(kind, seed)
    soft = kind in ('tgrass', 'tgold', 'weeds', 'reeds', 'fern', 'corn', 'cornstub', 'barley', 'creeper')
    return capped(tree(kind, seed), kind, soft)


def tree(kind, seed):
    return KINDS[kind](kind, seed)
