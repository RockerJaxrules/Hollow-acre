#!/usr/bin/env python3
"""plants_f.py: the valley's plants, redrawn for the new game (?v3=1): the trees first (the maples gold, green and red, the green oak), then
the shrubs, the grasses and crops, the rocks. A tree is drawn as its silhouette first, then the masses of light and shade in big clusters of
leaves, each lit on its upper left, the lower ones overlapping the ones above, then leaves only where two tones or two clusters meet and
standing out of the rim; the insides stay quiet. Every leaf is one of the hand-typed shapes of yard4_f.LEAFSET, every colour one of each
kind's own ramp. 1 art px = 1 game px, 32 px a tile, light from the top left, one warm outline round a crown.
Each tree comes as its own layers: the tree, the same tree with its outer clusters 1 px over (the wind's second frame), its moon edge, its
shadow (soft on the light side) and its fallen leaves (each its own layer, so leaves can lie on a path), its stump and its felled log.
Read only here: yard_f, yard2_f, yard3_f, yard4_f (their trunk, limb, leaf and moon-edge machinery)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import yard_f as Y
import yard2_f as Z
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
# the first turning: one cluster on a green tree gone yellow (the maple) or rust (the oak)
AUTUMN = {'maple_green': ['#3b2a30', '#5e3d2c', '#8a5d2c', '#b4873a', '#cfa64c', '#dfc068', '#ebd898'],
          'oak_green': ['#3f2129', '#5e2a2c', '#7e3a2b', '#9c5030', '#b86a38', '#cc8646', '#dca464']}
COOL = '#29304a'                       # what the underside of a crown leans toward: the cool of the sky under it
WOOD = ['#4e3427', '#7c573b', '#a67d55', '#c9a173', '#e2c697']                 # cut wood: the end of a log, the top of a stump
SHADE = (38, 26, 44)                   # the ground shadow's colour (the yard's oak_shade), and its two strengths
SH_A, SH_SOFT = 84, 44
EDGE = (104, 128, 178)                 # the moon's edge (the yard's put(edge=...)): white-blue, its strength as alpha


# ================================================================ a crown in clusters
def _poisson(m, gap, rng):
    """points inside a mask, never nearer each other than gap"""
    ys, xs = np.nonzero(m)
    pts = np.zeros((0, 2))
    for i in rng.permutation(len(ys)):
        p = np.array([xs[i], ys[i]], float)
        if not len(pts) or np.min(np.hypot(*(pts - p).T)) >= gap:
            pts = np.vstack([pts, p])
    return pts


def _cut(m, holes, xs, ys):
    """holes: ('hem', x, rx, ry) a notch up into the crown's hem where a limb goes in; ('in', x, y, rx, ry) a gap through it"""
    for h in holes:
        if h[0] == 'hem':
            _, hx, hrx, hry = h
            col = np.nonzero(m[:, int(round(hx))])[0]
            if not len(col):
                continue
            hy = col.max() + 1
        else:
            _, hx, hy, hrx, hry = h
        th = np.arctan2(ys - hy, xs - hx)
        k = 1 + .18 * np.sin(3 * th + hx)
        m = m & (((xs - hx) / (hrx * k)) ** 2 + ((ys - hy) / (hry * k)) ** 2 > 1)
    return m


def clusters(lobes, h, w, rng, rad=(10, 8), gap=13.0, wob=.10, mix=(.55, .50), holes=(), under=9.0):
    """the crown as handfuls of leaves: each a rounded clump a little wider than tall with a wavering edge, set inside the bundles, the
    lower ones overlapping the ones above (so each shows its lit top against the shaded underside behind it); no sky inside but where a gap
    is cut; the lowest rows of every column in the crown's own shade (its underside). -> (mask, light -1..1, U, V, clump number, the
    clumps' middles, the underside)"""
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    m0, lb, _, _, _ = X4.crown_light(lobes, h, w)
    P = _poisson(ndi.binary_erosion(m0, iterations=int(rad[1] * .55)), gap, rng)
    P = P[np.argsort(P[:, 1] + rng.uniform(-2, 2, len(P)))]                       # the top ones first
    own, U, V = np.full((h, w), -1), np.zeros((h, w)), np.zeros((h, w))
    for q, (cx, cy) in enumerate(P):
        rx, ry = rad[0] * rng.uniform(.85, 1.15), rad[1] * rng.uniform(.85, 1.15)
        th = np.arctan2(ys - cy, xs - cx)
        f1, f2 = rng.uniform(0, 6.28, 2)
        k = 1 + wob * np.sin(3 * th + f1) + wob * .6 * np.sin(5 * th + f2)
        u, v = (xs - cx) / (rx * k), (ys - cy) / (ry * k)
        inn = u * u + v * v <= 1
        own[inn], U[inn], V[inn] = q, u[inn], v[inn]
    inner = ndi.binary_erosion(m0, iterations=3)
    m = _cut(ndi.binary_fill_holes((own >= 0) | inner), holes, xs, ys)
    nz = np.sqrt(np.clip(1 - U * U - V * V, 0, 1))
    local = np.where(own >= 0, -.48 * U - .72 * V + .30 * nz - .12, -1.1)
    l = np.where(m, mix[0] * lb + mix[1] * local, 0)
    low = np.where(m.any(0), h - 1 - np.argmax(m[::-1], 0), 0)[None, :]            # each column's lowest leaf
    d = low - ys
    und = m & (d < under) & (ys > (ys[m].min() + ys[m].max()) / 2)
    l = np.where(und, l - .55 * (1 - d / under), l)
    return m, l, U, V, own, P, und


def leaves_on(c, m, l, U, V, ramp, rng, own=None, step=3.6, gain=3.0, mid=3.0, jit=.22, size=('mid', 'big'), calm=.5, tip=(-1.0, 1.2),
              inner=.12, near=2.5):
    """the masses flat, each one tone of the ramp by its light; then the leaves, only where two tones or two clumps meet (interlocking
    across the border, dark ones first and the lit ones over them), a few inside, and leaves stood out of the rim"""
    h, w = c.h, c.w
    t = np.clip(mid + gain * l, 0, len(ramp) - 1.01)
    T = t.astype(int)
    K = lambda k: ramp[int(np.clip(k, 0, len(ramp) - 1))]
    for q in range(len(ramp)):
        c.on(m & (T == q), ramp[q])
    edge = np.zeros((h, w), bool)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        d = (T != np.roll(np.roll(T, dy, 0), dx, 1))
        if own is not None:
            d |= own != np.roll(np.roll(own, dy, 0), dx, 1)
        edge |= d
    edge &= m
    dist = ndi.distance_transform_edt(~edge)
    L = []
    for j, y in enumerate(np.arange(0, h, step * .8)):
        for x in np.arange((j % 2) * step / 2, w, step):
            X, Y_ = int(round(x + rng.uniform(-.45, .45) * step)), int(round(y + rng.uniform(-.45, .45) * step))
            if not (0 <= X < w and 0 <= Y_ < h and m[Y_, X]):
                continue
            if dist[Y_, X] > near and rng.random() > inner:
                continue
            a = rng.uniform(-1.4, 1.4)
            L.append((t[Y_, X] + rng.uniform(-jit, jit) + rng.choice((-.5, .5)), Y_, X,
                      X4._dir(U[Y_, X] * .5 + a, .30 + V[Y_, X] * .25 + rng.uniform(-.55, .55)), size[int(rng.integers(0, len(size)))]))
    e = m & ~ndi.binary_erosion(m)
    ey, ex = np.nonzero(e)
    got = []
    for i in rng.permutation(len(ey)):
        if all((ey[i] - p) ** 2 + (ex[i] - q) ** 2 >= (step * .95) ** 2 for p, q in got):
            got.append((ey[i], ex[i]))
            u, v = U[ey[i], ex[i]], V[ey[i], ex[i]]
            a = rng.uniform(-1.3, 1.3)
            o = rng.uniform(*tip)
            L.append((t[ey[i], ex[i]] + rng.uniform(-jit, jit), int(round(ey[i] + v * o)), int(round(ex[i] + u * o)),
                      X4._dir(u - v * a, v + u * a + .25), size[int(rng.random() < .6)]))
    for (k, y, x, d, s_) in sorted(L, key=lambda q: (int(q[0]), rng.random())):
        k = int(k)
        under = 1 if (2 <= k <= 3 or rng.random() > calm) else 0
        for (j, i, b) in X4.LEAFSET[s_, d]:
            c.px(x + i, y + j, K(k - b * under))


def _recolour(c, mask, src, dst):
    """every pixel of the canvas inside the mask that is src[k] becomes dst[k]"""
    a = c.a
    for s, d in zip(src, dst):
        r = np.array(Y.rgb(s))
        hit = mask & (a[..., 3] > 0) & np.all(a[..., :3] == r, -1)
        a[hit, :3] = Y.rgb(d)


def crown(w, h, lobes, ramp, rng, rad=(12, 10), gap=15.0, mix=(.75, .35), holes=(), back=(), autumn=None, **k):
    """the crown's layers: the leaves in front; behind them, where a gap is cut through the front, a dark back of the crown with a smaller
    hole of sky in it (so a limb passes between leaves in front of it and leaves behind). autumn = (x, y, ramp): the cluster nearest that
    point turned. -> dict(leaf, back, m, P, under)"""
    leaf = Cv(w, h)
    m, l, U, V, own, P, und = clusters(lobes, h, w, rng, rad, gap, mix=mix, holes=holes)
    leaves_on(leaf, m, l, U, V, ramp, rng, own=own, **k)
    X4.keep_one(leaf)
    if autumn is not None:                                                          # the cluster nearest the point turned, its neighbours half way
        ax, ay, ar = autumn
        d = np.hypot(P[:, 0] - ax, P[:, 1] - ay)
        o = np.argsort(d)
        half = [M(a, b, .5) for a, b in zip(ramp, ar)]
        for q in o[1:3]:
            if d[q] < gap * 1.7:
                _recolour(leaf, ndi.binary_dilation(own == q, iterations=1), ramp, half)
        _recolour(leaf, ndi.binary_dilation(own == o[0], iterations=1), ramp + half, ar + ar)
    cool = [M(r, COOL, .30) for r in ramp]
    _recolour(leaf, und, ramp[:4], cool[:4])                                        # the underside: darker and cooler
    X4.leaf_ring(leaf, ramp)
    bk = None
    if back:
        ys, xs = np.mgrid[0:h, 0:w].astype(float)
        mb = ndi.binary_fill_holes(m | _cut(np.ones((h, w), bool), [], xs, ys) & ndi.binary_dilation(~m & ndi.binary_fill_holes(
            ndi.binary_closing(m, iterations=8)), iterations=0))
        mb = ndi.binary_closing(m, iterations=10) & ~m
        mb = _cut(ndi.binary_dilation(mb, iterations=1) & ndi.binary_closing(m, iterations=10), back, xs, ys)
        bk = Cv(w, h)
        bk.on(mb, ramp[1])
        bk.on(mb & (np.sin(xs * .9 + ys * .4) > .55), cool[1])
        bk.on(mb & ~ndi.binary_erosion(mb), ramp[0])
    return dict(leaf=leaf, back=bk, m=leaf.m, P=P, under=und)


def wind_frame(leaf, m, cy):
    """the wind's second frame: the crown's outer clusters (within 7 px of its edge, above its hem) 1 px to the right"""
    a = leaf.a
    edge = ndi.distance_transform_edt(m) <= 7
    ys = np.mgrid[0:a.shape[0], 0:a.shape[1]][0]
    out = edge & m & (ys < cy)
    b = a.copy()
    src = np.zeros_like(out)
    src[:, :-1] = out[:, :-1]
    b[:, 1:][src[:, :-1]] = a[:, :-1][src[:, :-1]]
    n = Cv(leaf.w, leaf.h)
    n.a = b
    return n


# ================================================================ the wood
BARK = W.BARK                                    # the yard's bark: plum-black, dark, base, light, the pale of a broken plate
BARKG = [M(Y.PLU[1], OUT, .3), '#433537', '#5f504c', '#7d6c63', '#a1907f']      # a maple's: greyer, smoother


def bole(c, fx, fy, tx, top, seed, w=9.0, flare=13.0, bark=None):
    """yard2_f.bole with its width and its flare given: a column that swells into its roots, the clefts in its bark running with its
    sides, its foot cut by the ground into three or four toes of different lengths. -> its mask"""
    B = bark or BARK
    rng = np.random.default_rng(seed + 900)
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    k = np.clip((fy - ys) / (fy - top), 0, 1.2)
    mid = fx + (tx - fx) * k ** .8 + 1.0 * np.sin(ys * .11 + seed)
    hw = w + flare * np.exp(-(fy + 1 - ys) / 6.0) + 2.0 * np.clip((top + 10 - ys) / 10, 0, 1)
    s_ = (xs - mid) / hw
    ph = rng.uniform(0, 6.28)
    foot = fy + 2.2 + 2.4 * np.sin(s_ * 5.2 + ph) - 5.0 * np.abs(s_) ** 2.5
    m = (np.abs(s_) <= 1) & (ys >= top - 2) & (ys <= foot)
    t = np.where(s_ < -.50, 3, np.where(s_ < .12, 2, np.where(s_ < .6, 1, 0)))
    for q in range(4):
        c.on(m & (t == q), B[q])
    cl = np.sort(rng.uniform(-.8, .85, 7))
    for i, s0 in enumerate(cl):
        y0 = rng.uniform(top, max(top + 1, fy - 14))
        y1 = y0 + rng.uniform(10, 26) if i % 3 else fy + 4
        at = np.abs((s_ - s0 - .05 * np.sin(ys * .35 + i)) * hw) < .62
        run = at & m & (ys >= y0) & (ys <= y1)
        c.on(run, B[0 if s0 > -.1 else 1])
        lip = np.roll(run, 1, 1) & m & ~run
        if s0 < .35:
            c.on(lip, B[4 if s0 < -.25 else 3 if s0 < .1 else 2])
    c.on(m & (ys > foot - 2) & (s_ > -.4), B[0])
    return m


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
    return [r for r in runs if r[2] >= lo - 3]


# ================================================================ the ground under a tree
def shadow(lobes, foot, size, seed):
    """the crown's shade on the ground: its lobes laid flat, down and a little to the right of the foot (the light comes from the top left),
    broken where the sun gets through, soft (half strength) on the side toward the light. -> RGBA (size), anchored at foot"""
    w, h = size
    fx, fy = foot
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    cx = np.mean([b[0] for b in lobes[:6]])
    f = np.full((h, w), -9.)
    for (bx, by, rx, ry) in lobes:
        ex, ey = fx + (bx - cx) * .9 + 12, fy + 3 + (by - lobes[0][1]) * .10
        f = np.maximum(f, 1 - ((xx - ex) / (rx * .95)) ** 2 - ((yy - ey) / max(5.0, ry * .36)) ** 2)
    import yard2
    n = yard2.field(w, h, 12, 61 + seed) + .6 * yard2.field(w, h, 5, 62 + seed)
    k = (f + n * .55 > .06) & ~((n > .38) & (f < .7))
    k = ndi.binary_opening(k, iterations=1)
    lab, nn = ndi.label(k)
    if nn:
        big = 1 + int(np.argmax(ndi.sum(k, lab, range(1, nn + 1))))
        k = lab == big
    s = np.zeros((h, w, 4), np.uint8)
    s[..., :3] = SHADE
    g = ndi.gaussian_filter(k.astype(float), 2.0)
    gy, gx = np.gradient(g)
    toward = (-gx * .6 - gy * .8) > .02                                           # its edge on the side the light comes from
    soft = k & ~ndi.binary_erosion(k, iterations=3) & toward
    s[..., 3] = np.where(k, SH_A, 0)
    s[soft, 3] = SH_SOFT
    return s


def fallen(ramp, foot, size, seed, n=14, spread=(46, 12)):
    """a few of the tree's own leaves under it, in its mid and light tones, never in a row. -> RGBA (size), anchored at foot"""
    rng = np.random.default_rng(seed * 7 + 41)
    c = Cv(*size)
    fx, fy = foot
    got = []
    for _ in range(n * 6):
        if len(got) >= n:
            break
        a = rng.uniform(0, 6.283)
        r = rng.uniform(.25, 1) ** .7
        x, y = int(round(fx + 10 + np.cos(a) * spread[0] * r)), int(round(fy + 2 + np.sin(a) * spread[1] * r))
        if any(abs(x - p) < 4 and abs(y - q) < 3 for p, q in got) or abs(x - fx) < 10 and abs(y - fy) < 4:
            continue
        got.append((x, y))
        k = int(rng.choice((3, 4, 4, 5)))
        sz = 'mid' if rng.random() < .6 else 'dash'
        for (j, i, b) in X4.LEAFSET[sz, int(rng.integers(0, 8)) * 45]:
            c.px(x + i, y + j, ramp[k - b])
    return c.a


def moon_edge(a, k=1.2, seed=0):
    """the moon's edge on a picture, already broken (yard3.edge_of on its silhouette): white-blue, its strength as alpha"""
    import yard3
    m = a[..., 3] > 0
    e = np.zeros(a.shape, np.uint8)
    e[..., :3] = EDGE
    e[..., 3] = np.round(255 * .52 * np.clip(yard3.edge_of(yard3.solid(m), k, seed), 0, 1))
    return e


# ================================================================ stumps and felled logs
def _cap(c, cx, cy, rx, ry, bark, seed):
    """a sawn top: the bark's rim, the pale wood, two rings, the heart, a check running out from it"""
    rng = np.random.default_rng(seed + 300)
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    d = ((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2
    c.on(d <= 1, bark[2])
    c.on(d <= .78, WOOD[3])
    c.on((d <= .78) & ((xs - cx) / rx + (ys - cy) / ry < -.3), WOOD[4])             # the lit side of the cut
    for r in (.42, .16):
        c.on((np.abs(d - r) < .07 * (1 + r)) & (d <= .78), WOOD[2])
    c.on(d <= .03, WOOD[1])
    a = rng.uniform(.3, 1.2)
    for t in np.linspace(.1, .95, 9):
        c.px(int(round(cx + np.cos(a) * rx * t * .85)), int(round(cy + np.sin(a) * ry * t * .85)), WOOD[1])
    c.on((d <= 1) & (d > .78) & ((ys - cy) < 0), bark[3])


def stump(kind, seed=1):
    """what is left when the tree is felled: a short drum of its own bark with its root flare, the sawn top pale with rings. -> dict(img,
    foot, touch)"""
    oak = kind.startswith('oak')
    w, fl, bark = (10.5, 13.0, BARK) if oak else (6.5, 9.0, BARKG)
    W_, H_ = 64, 40
    c = Cv(W_, H_)
    fx, fy = W_ // 2, H_ - 6
    top = fy - (12 if oak else 11)
    m = bole(c, fx, fy, fx, top, seed + 50, w=w, flare=fl, bark=bark)
    ys = np.mgrid[0:H_, 0:W_][0]
    rx = w + 2.2
    ry = max(3.0, rx * .40)
    c.a[(ys < top + 1) & m] = 0
    _cap(c, fx + .5, top + 1, rx, ry, bark, seed)
    W.ring_out(c)
    return dict(img=c.a, foot=[fx, fy], touch=touch(c.m))


def felled(kind, seed=1):
    """the tree on its side once it is down: its bole lying along the ground, the sawn end toward us at its left and pale, two limbs
    snapped short at the crown end, its bark lit along the top. -> dict(img, foot, touch)"""
    oak = kind.startswith('oak')
    r, ln, bark = (11.0, 88, BARK) if oak else (8.0, 80, BARKG)
    rng = np.random.default_rng(seed * 31 + (5 if oak else 9))
    W_, H_ = ln + 30, int(2 * r + 22)
    c = Cv(W_, H_)
    ys, xs = np.mgrid[0:H_, 0:W_].astype(float)
    x0, x1 = 12.0, 12.0 + ln
    cy = H_ - 6 - r
    rr = r * (1 - .25 * np.clip((xs - x0) / ln, 0, 1))                            # it narrows toward the crown end
    v = (ys - cy) / rr
    body = (xs >= x0) & (xs <= x1) & (np.abs(v) <= 1)
    t = np.where(v < -.55, 3, np.where(v < .05, 2, np.where(v < .55, 1, 0)))
    for q in range(4):
        c.on(body & (t == q), bark[q])
    for i in range(7):                                                             # the bark's clefts, running along it
        yv = rng.uniform(-.75, .7)
        a0, a1 = sorted(rng.uniform(x0 + 6, x1 - 4, 2))
        run = body & (np.abs(v - yv - .05 * np.sin(xs * .3 + i)) < .09) & (xs >= a0) & (xs <= a1 + 10)
        c.on(run, bark[0 if yv > -.1 else 1])
        c.on(np.roll(run, -1, 0) & body & ~run & (yv < .3), bark[4 if yv < -.4 else 3])
    for (bx, k) in ((x1 - 16 - rng.uniform(0, 8), 1.0), (x1 - 40 - rng.uniform(0, 10), .45)):   # a limb snapped short, and a stub
        L = Cv(W_, H_)
        Z.limb(L, [(bx, cy - r * .4), (bx + 9 * k, cy - (r + 6) * k - r * .4 * (1 - k)), (bx + 13 * k, cy - (r + 9) * k - r * .4 * (1 - k))],
               3.6 * (.8 + .2 * k), 2.4, seed + int(bx))
        c.over(L)
    end = Cv(W_, H_)                                                               # the sawn end, toward us
    _cap(end, x0 + 1, cy, r * .48, r, bark, seed)
    c.over(end)
    ck = (xs > x1 - 2) & body                                                      # the crown end: broken, not sawn
    c.a[ck & (np.sin(ys * 1.7) > 0)] = 0
    W.ring_out(c)
    fy = int(round(cy + r))
    return dict(img=c.a, foot=[int(x0 + ln / 2), fy], touch=touch(c.m))


def log_shadow(img, foot):
    """a felled log's shadow: a strip under it, down and to the right, soft at its left"""
    m = img[..., 3] > 0
    h, w = m.shape
    s = np.zeros((h + 6, w + 6, 4), np.uint8)
    s[..., :3] = SHADE
    k = np.zeros((h + 6, w + 6), bool)
    k[3:h + 3, 4:w + 4] = m
    k = ndi.binary_dilation(k, iterations=1)
    lowest = np.where(m.any(0), h - 1 - np.argmax(m[::-1], 0), 0)
    for x in range(w):
        if m[:, x].any():
            k[:lowest[x] + 2, x + 4] = False
    s[..., 3] = np.where(k, SH_A, 0)
    return s, [foot[0], foot[1]]


# ================================================================ the trees
TW, TH = 168, 196                 # a maple's canvas; its foot at (TW / 2, TH - 8)
SHW, SHH = 190, 70                # a shadow's and its fallen leaves' canvas; the tree's foot at (SHW // 2 - 14, 24)


def _ground(lobes, foot_tree, kind, seed):
    fx, fy = foot_tree
    sf = (SHW // 2 - 14, 24)
    lob = [(b[0] - fx + sf[0], b[1], b[2], b[3]) for b in lobes]
    fall = AUTUMN.get(kind, RAMP[kind])                                            # a green tree drops its turned leaves first
    return dict(shadow=shadow(lob, sf, (SHW, SHH), seed), leaves=fallen(fall, sf, (SHW, SHH), seed, n=10 if kind in AUTUMN else 14),
                ground_foot=list(sf))


def _assemble(kind, c, trunk, cr, bm, foot, seed, cy):
    ramp = RAMP[kind]
    W.ring_out(trunk)
    a = Cv(c.w, c.h)
    if cr['back'] is not None:
        a.over(cr['back'])
    a.over(trunk)
    a.over(cr['leaf'])
    b = Cv(c.w, c.h)
    if cr['back'] is not None:
        b.over(cr['back'])
    b.over(trunk)
    b.over(wind_frame(cr['leaf'], cr['m'], cy))
    return dict(img=a.a, wind=b.a, moon=moon_edge(a.a, 1.2, seed), foot=list(foot), touch=touch(bm))


def maple(kind='maple_gold', seed=1):
    """a maple: an upright crown taller than it is wide in three shapes (an egg, a round one with one shoulder high, a tall narrow one),
    one or two masses hanging lower; a short grey-brown bole with its root flare forking into limbs that go up into the crown, a gap where
    the sky shows between them, leaves in front of them and behind. -> dict of its layers (img, wind, moon, shadow, leaves, foot, touch)"""
    rng = np.random.default_rng(seed * 97 + 3)
    J = lambda a: rng.uniform(-a, a)
    c = Cv(TW, TH)
    fx, fy = TW // 2, TH - 8
    lean = J(5)
    top = fy - 36 - J(3)                          # where the bole forks
    fork = fx + lean
    cx, cy = fx + lean * .8, top - 54
    s = 1 if rng.random() < .5 else -1
    shape = (seed - 1) % 3
    if shape == 0:                                                                                # an egg, its point up
        B = [(cx + J(4), cy - 40 + J(3), 26 + J(3), 24 + J(2)),
             (cx - 24 * s + J(4), cy - 16 + J(4), 30 + J(3), 26 + J(2)),
             (cx + 24 * s + J(4), cy - 14 + J(4), 29 + J(3), 26 + J(2)),
             (cx - 32 + J(3), cy + 10 + J(3), 26 + J(3), 24 + J(2)),
             (cx + 33 + J(3), cy + 12 + J(3), 25 + J(3), 23 + J(2)),
             (cx + J(5), cy + 22 + J(3), 34 + J(3), 18 + J(2)),
             (cx - 34 * s + J(3), cy + 34 + J(2), 15 + J(2), 13 + J(2))]                          # a mass hanging lower
    elif shape == 1:                                                                              # round and broad, one shoulder high
        B = [(cx - 14 * s + J(3), cy - 34 + J(3), 32 + J(3), 24 + J(2)),
             (cx + 24 * s + J(3), cy - 24 + J(3), 26 + J(3), 22 + J(2)),
             (cx - 38 * s + J(3), cy - 4 + J(3), 26 + J(3), 26 + J(2)),
             (cx + 38 * s + J(3), cy + 2 + J(3), 27 + J(3), 25 + J(2)),
             (cx + J(4), cy + 2 + J(3), 34 + J(3), 26 + J(2)),
             (cx + 40 * s + J(3), cy + 30 + J(2), 16 + J(2), 13 + J(2)),
             (cx - 30 * s + J(3), cy + 26 + J(2), 15 + J(2), 12 + J(2))]
    else:                                                                                         # tall and narrow, leaning a little off its bole
        B = [(cx + 6 * s + J(3), cy - 46 + J(3), 22 + J(2), 22 + J(2)),
             (cx - 16 * s + J(3), cy - 24 + J(3), 26 + J(3), 24 + J(2)),
             (cx + 18 * s + J(3), cy - 18 + J(3), 25 + J(3), 24 + J(2)),
             (cx - 24 + J(3), cy + 6 + J(3), 25 + J(3), 24 + J(2)),
             (cx + 25 + J(3), cy + 8 + J(3), 24 + J(3), 23 + J(2)),
             (cx + J(4), cy + 22 + J(3), 30 + J(3), 18 + J(2)),
             (cx + 28 * s + J(3), cy + 34 + J(2), 14 + J(2), 12 + J(2))]
    S = []
    for i in range(5):
        a = -2.5 + i * 1.25 + J(.25)
        S.append((cx + np.cos(a) * 48, cy - 6 + np.sin(a) * 52, rng.uniform(9, 12), rng.uniform(8, 10)))
    fit = lambda b: (float(np.clip(b[0], b[2] + 5, TW - b[2] - 6)), max(b[1], b[3] + 5), b[2], b[3])
    lobes = [fit(b) for b in B + S]
    trunk = Cv(TW, TH)
    # two limbs up into the crown from the fork, one each way, and the stubs of two more
    up = [(fork - 20 * s, cy + 4), (fork + 16 * s, cy - 6), (fork - 34, cy + 22), (fork + 34, cy + 22)]
    for q, (bx, by) in enumerate(up):
        Z.limb(trunk, [(fork, top + 6), (fork + (bx - fork) * .35, top + (by - top) * .30), (bx, by)], 4.6 if q < 2 else 3.4, 1.8, seed + q)
    bm = bole(trunk, fx, fy, fork, top, seed, w=6.0, flare=11.0, bark=BARKG)
    # the gap: up the first limb, a third of the way into the crown; and a notch in the hem where the second goes in
    gx, gy = fork + (up[0][0] - fork) * .70, top + (up[0][1] - top) * .70
    holes = [('in', gx, gy, 12.0, 9.5), ('hem', fork + (up[1][0] - fork) * .30, 7.0, 7.5)]
    ramp = RAMP[kind]
    aut = None
    if kind in AUTUMN:
        tgt = [(cx - 30, cy - 20), (cx + 32, cy - 2), (cx - 22, cy + 18)][shape]
        aut = (tgt[0], tgt[1], AUTUMN[kind])
    cr = crown(TW, TH, lobes, ramp, rng, holes=holes, back=[('in', gx + 2, gy - 2, 7.0, 5.0)], autumn=aut)
    ys = np.mgrid[0:TH, 0:TW][0]
    low = max(b[1] + b[3] for b in lobes)
    for k in (low + 12, low + 5):
        Y.drop(trunk, trunk.m & (ys < k), [BARKG], 1)
    out = _assemble(kind, c, trunk, cr, bm, (fx, fy), seed, cy + 10)
    out.update(_ground(lobes, (fx, fy), kind, seed))
    return out


OW, OH = 184, 176                 # the oak's canvas; its foot at (OW / 2, OH - 8)


def oak(kind='oak_green', seed=1):
    """the green oak: a broad crown, wider than tall, in five or six masses that spread from one another, one or two hanging lower, notches
    in its hem where stout limbs go in; a short thick bole that forks low. -> dict of its layers"""
    rng = np.random.default_rng(seed * 113 + 7)
    J = lambda a: rng.uniform(-a, a)
    c = Cv(OW, OH)
    fx, fy = OW // 2, OH - 8
    lean = J(6)
    top = fy - 38 - J(3)
    fork = fx + lean
    cx, cy = fx + lean * .6, top - 40
    s = 1 if rng.random() < .5 else -1
    shape = (seed - 1) % 3
    if shape == 0:                                                                                # wide, its top two masses high
        B = [(cx - 50 + J(3), cy + 6 + J(3), 30 + J(3), 24 + J(2)), (cx - 16 * s + J(3), cy - 20 + J(3), 34 + J(3), 26 + J(2)),
             (cx + 24 * s + J(3), cy - 16 + J(3), 32 + J(3), 25 + J(2)), (cx + 54 + J(3), cy + 8 + J(3), 28 + J(3), 22 + J(2)),
             (cx - 22 + J(3), cy + 20 + J(2), 30 + J(2), 18 + J(2)), (cx + 26 + J(3), cy + 22 + J(2), 30 + J(2), 18 + J(2)),
             (cx + 56 * s + J(2), cy + 26 + J(2), 15 + J(2), 12 + J(2))]
    elif shape == 1:                                                                              # lopsided: a long arm out to one side
        B = [(cx - 56 * s + J(3), cy + 14 + J(3), 26 + J(3), 18 + J(2)), (cx - 26 * s + J(3), cy - 8 + J(3), 30 + J(3), 26 + J(2)),
             (cx + 8 * s + J(3), cy - 22 + J(3), 34 + J(3), 25 + J(2)), (cx + 42 * s + J(3), cy - 2 + J(3), 30 + J(3), 26 + J(2)),
             (cx - 6 + J(3), cy + 20 + J(2), 32 + J(2), 18 + J(2)), (cx + 34 * s + J(3), cy + 24 + J(2), 24 + J(2), 16 + J(2)),
             (cx - 62 * s + J(2), cy + 30 + J(2), 13 + J(2), 11 + J(2))]
    else:                                                                                         # a tall dome on a short bole, its top piled high
        B = [(cx - 34 + J(3), cy - 2 + J(3), 28 + J(3), 24 + J(2)), (cx - 4 * s + J(3), cy - 32 + J(3), 32 + J(3), 24 + J(2)),
             (cx + 34 + J(3), cy + J(3), 28 + J(3), 24 + J(2)), (cx - 40 + J(3), cy + 20 + J(3), 20 + J(3), 15 + J(2)),
             (cx - 8 + J(3), cy + 18 + J(2), 32 + J(2), 18 + J(2)), (cx + 32 + J(3), cy + 20 + J(2), 24 + J(2), 16 + J(2)),
             (cx + 20 * s + J(2), cy + 32 + J(2), 14 + J(2), 11 + J(2))]
    S = []
    rx_, ry_ = (52, 48) if shape == 2 else (66, 38)
    for i in range(7):
        a = -2.9 + i * .92 + J(.25)
        S.append((cx + np.cos(a) * rx_, cy - (8 if shape == 2 else 0) + np.sin(a) * ry_, rng.uniform(11, 15), rng.uniform(9, 12)))
    fit = lambda b: (float(np.clip(b[0], b[2] + 5, OW - b[2] - 6)), max(b[1], b[3] + 5), b[2], b[3])
    lobes = [fit(b) for b in B + S]
    trunk = Cv(OW, OH)
    pick = [B[0], B[3]] if rng.random() < .5 else [B[3], B[4]]                                    # two notches, each on a limb's way up
    holes = [('hem', fork + (q[0] - fork) * .55, 7.5, 8.5) for q in pick]
    for q, b in enumerate((B[0], B[3], B[4], B[5], B[1], B[2])):
        Z.limb(trunk, [(fork, top + 8), (fork + (b[0] - fork) * .45, top + (b[1] - top) * .25), (b[0], b[1] + 4)],
               6.0 if q < 2 else 5.0 if q < 4 else 4.0, 2.2, seed + q)
    bm = bole(trunk, fx, fy, fork, top, seed, w=10.5, flare=14)
    ramp = RAMP[kind]
    aut = None
    if kind in AUTUMN:
        tgt = [(cx + 40, cy - 10), (cx - 30, cy - 14), (cx - 44, cy + 10)][shape]
        aut = (tgt[0], tgt[1], AUTUMN[kind])
    cr = crown(OW, OH, lobes, ramp, rng, rad=(13, 10), gap=16.0, holes=holes, autumn=aut)
    ys = np.mgrid[0:OH, 0:OW][0]
    low = max(b[1] + b[3] for b in lobes)
    for k in (low + 12, low + 5):
        Y.drop(trunk, trunk.m & (ys < k), [BARK], 1)
    out = _assemble(kind, c, trunk, cr, bm, (fx, fy), seed, cy + 12)
    out.update(_ground(lobes, (fx, fy), kind, seed))
    return out


KINDS = {'maple_gold': maple, 'maple_green': maple, 'maple_red': maple, 'oak_green': oak}


def tree(kind, seed):
    return KINDS[kind](kind, seed)
