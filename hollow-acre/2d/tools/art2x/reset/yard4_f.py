#!/usr/bin/env python3
"""yard4_f.py: the farmhouse yard's pixels, ROUND 4. Only what round 3 left short of its bar is drawn here; the rest stays in yard3_f.py
and in the locks. Every pixel is typed or ruled by hand; 1 art px = 1 game px, 32 px a tile, light from the top left, one warm outline on
things and none on the ground."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import yard_f as Y
import yard2_f as Z
import yard3_f as W

Cv, M, rgb, OUT, FEN = Y.Cv, Y.M, Y.rgb, Y.OUT, Y.FEN

# ================================================================ the run going away: two rails, and the ground between them
_PST = [r for r in Y.POST.strip('\n').split('\n')]
_PAL = {'o': OUT, 'a': FEN[0], 'b': FEN[1], 'c': FEN[2], 'd': FEN[3], 'e': FEN[4]}


def post4(c, x, foot, tall=0, lean=0, seed=0, wide=0):
    """the run across's own post, up to two px taller or shorter, leaning a px or two, two px wider where a rail goes in at each side"""
    R = list(_PST)
    if wide:
        R = [r[:5] + r[5] * wide + r[5:] for r in R]
    mid = 14
    R = R[:mid] + [R[mid]] * tall + R[mid:] if tall > 0 else R[:mid] + R[mid - tall:] if tall < 0 else R
    t = Cv(c.w, c.h)
    n = len(R)
    t.grid(x, foot - n + 1, '\n'.join(R), _PAL)
    W.regrain(t, x + wide // 2, foot, seed)
    a = np.zeros_like(t.a)
    for y in range(max(0, foot - n), c.h):                                                                      # the lean: the head shifts, the foot stays
        d = int(round(lean * np.clip((foot - 6 - y) / 18, 0, 1)))
        a[y, max(0, d):c.w + min(0, d)] = t.a[y, max(0, -d):c.w - max(0, d)]
    t.a = a
    c.over(t)
    return t


FAW, FAX = 24, 6                                                                                                # canvas width, the post's left edge (12 px wide)
FBAY = 80


def fence_away(bay=FBAY):
    """a post and the two rails up to the next post, `bay` px further back. The high rail runs up the left in the light, the low one up the
    right, darker, and four to six px of ground show between. Each is cut off on the face of the far post, one high and one low, and goes in
    behind the near post's head. Canvas 24 x (bay + 38), post at x 6-17, foot row bay + 35"""
    P = {}
    F = bay + 35
    for name, s, tall, lean in (('v_a', 0, 0, 0), ('v_b', 1, 2, 1), ('v_c', 2, -2, -1)):
        c = Cv(FAW, bay + 38)
        far = F - bay
        wd, high = 5, {}
        for (xa, xb, ya, yb, t) in ((6.6, 4.0 + .9 * (s == 2), far - 20, F - 21, 1), (12.6, 14.4 - .9 * (s == 1), far - 8, F - 9, 0)):
            for y in range(ya, yb + 1):
                k = (y - ya) / (yb - ya)
                X = int(round(xa + (xb - xa) * k + .7 * np.sin(k * (5 + s) + s * 2 + t)))
                if t:
                    high[y] = X
                elif y > far:
                    X = max(X, high.get(y, 0) + wd + 3)                                                          # never less than three px of ground
                c.r(X, y, X + wd - 1, y, OUT)
                if y in (ya, yb):
                    continue
                g = y - far - (18, 34, 25)[s] - 9 * t
                P3 = (FEN[4], FEN[3], FEN[2]) if t else (FEN[2], FEN[1], FEN[1])
                for q in range(3):
                    c.px(X + 1 + q, y, P3[q])
                if y <= ya + 2:                                                                                 # the cut end, pale
                    for q in range(3):
                        c.px(X + 1 + q, y, FEN[4] if t else FEN[3])
                elif 0 <= g < 9 + 3 * s or 24 <= g < 29:                                                     # a check in the wood, off its middle
                    c.px(X + 2, y, FEN[2] if t else FEN[0])
        post4(c, FAX, F, tall, lean, s + 1, 2)
        P[name] = c
    return P


def fence_across():
    """the locked run across with the posts no longer cut to one height: h_b's two px taller and off plumb, h_c's shorter and leaning the other
    way, the end post a px over. The rails are the lock's own. A variant"""
    P = {}
    for q, (k, c) in enumerate(sorted(W.fence_across().items())):
        tall, lean = {'h_b': (2, 1), 'h_c': (-2, -1), 'end': (1, 1), 'h_down': (0, -1)}.get(k, (0, 0))
        if not (tall or lean):
            P[k] = c
            continue
        n = Cv(c.w + 2, c.h)                                                                                    # one px more at each side; post at x 1-10
        full = Cv(c.w, c.h)
        full.over(Y.fence()[k])
        post = Cv(c.w, c.h)
        Y.post_f(post, 0, Y.FFOOT)
        full.a[post.a[..., 3] > 0] = 0                                                                          # its rails alone, carried on behind the post
        for y in range(c.h):
            if full.a[y, 10, 3]:
                full.a[y, 2:10] = full.a[y, 11]
        n.over(full, 1, 0)
        post4(n, 1, Y.FFOOT, tall, lean, q % 4)
        P[k] = n
    return P


# ================================================================ leaves
# Eight ways a leaf can point, in two sizes: 'a' its lit half, 'b' its under half. Typed; the other four directions are these turned over.
_LV = {'big': {0: '.aab.\naaabb\n.bbb.', 45: 'aa...\naaab.\n.abb.\n..bbb', 90: '.a.\naab\naab\nabb\n.b.', 135: '...aa\n.aaab\n.abb.\nbb...'},
       'mid': {0: 'aab.\n.bbb', 45: 'aa.\nabb\n.bb', 90: 'a.\nab\nab\n.b', 135: '.aa\nabb\nbb.'},
       'dash': {0: 'aaa.\n..bb', 45: 'a..\nab.\n.bb', 90: 'a\na\nb', 135: '..a\n.ab\nbb.'}}


def _leafset():
    out = {}
    for size, D in _LV.items():
        for d, g in D.items():
            R = [list(r) for r in g.split('\n')]
            for flip in (0, 180):
                h, w = len(R), len(R[0])
                px = []
                for j in range(h):
                    for i in range(w):
                        ch = R[h - 1 - j][w - 1 - i] if flip else R[j][i]
                        if ch != '.':
                            px.append((j - h // 2, i - w // 2, 0 if (j < h / 2 if d != 90 else i < w / 2 and j < h - 1) else 1))     # lit from the top left whichever way it points
                out[size, d + flip] = px
    return out


LEAFSET = _leafset()


def _dir(dx, dy):
    return int(round(np.degrees(np.arctan2(dy, dx)) / 45)) % 8 * 45


def crown_light(lobes, h, w, hole=0.0, seed=0):
    """(where the crown is, how much light falls there -1..1, the way out from each bundle's middle). A lobe is (x, y, rx, ry). Each bundle is
    a ball; the crown is a ball too, so its low right side lies in its own shade; where one bundle passes behind another it goes dark"""
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    Z1, Z2 = np.full((h, w), -9.), np.full((h, w), -9.)
    U, V, N, who = np.zeros((h, w)), np.zeros((h, w)), np.zeros((h, w)), np.zeros((h, w), int)
    for q, (cx, cy, rx, ry) in enumerate(lobes):
        u, v = (xs - cx) / rx, (ys - cy) / ry
        r2 = u * u + v * v
        nz = np.sqrt(np.clip(1 - r2, 0, 1))
        z = np.where(r2 < 1, nz * min(rx, ry) + (cy + ry) * .10, -9)
        up = z > Z1
        Z2 = np.where(up, Z1, np.maximum(Z2, z))
        U, V, N, who = np.where(up, u, U), np.where(up, v, V), np.where(up, nz, N), np.where(up, q, who)
        Z1 = np.where(up, z, Z1)
    m = Z1 > -9
    x0, x1, y0, y1 = xs[m].min(), xs[m].max(), ys[m].min(), ys[m].max()
    gu, gv = (xs - (x0 + x1) / 2) / ((x1 - x0) / 2), (ys - (y0 + y1) / 2) / ((y1 - y0) / 2)
    local = -.50 * U - .66 * V + .50 * N - .16
    glob = -.42 * gu - .78 * gv
    l = .80 * local + .42 * glob
    gap = np.where((Z2 > -9) & m, np.exp(-(Z1 - Z2) / (1.6 + .05 * (x1 - x0))), 0)
    l = l - .42 * gap * (V > -.2) - .15 * gap
    return m, l, U, V, who


def leaves(c, lobes, ramp, rng, way='shingle', step=3.4, gain=2.7, mid=3.1, jit=.55, holes=0.0, size=('mid', 'big'), calm=.5, clump=0, tip=(-1.6, 1.5)):
    """a crown built of leaves and nothing else, dark ones first and the lit ones over them, so every border there is, between two tones or
    between the crown and the sky, is the shape of leaves"""
    h, w = c.h, c.w
    m, l, U, V, who = crown_light(lobes, h, w)
    if holes:
        n = Z_noise(w, h, 7, int(rng.integers(0, 999)))
        l = l - holes * np.clip((n - .22) * 4, 0, 1) * (l < .75)
    if clump:                                                                                                   # leaves grow in handfuls: each one a little ball of its own, lit on its upper left
        n = Z_noise(w, h, clump, int(rng.integers(0, 999)))
        gy, gx = np.gradient(ndi.gaussian_filter(n, 1.2))
        s = (gx * .6 + gy * .8) * clump
        l = l + np.clip(s, -.6, .6) * .50 + n * .12
    t = np.clip(mid + gain * l, 0, len(ramp) - 1.01)
    L = []
    for j, y in enumerate(np.arange(0, h, step * .8)):
        for x in np.arange((j % 2) * step / 2, w, step):
            X, Y_ = int(round(x + rng.uniform(-.45, .45) * step)), int(round(y + rng.uniform(-.45, .45) * step))
            if 0 <= X < w and 0 <= Y_ < h and m[Y_, X]:
                a = rng.uniform(-1.4, 1.4)                                                                       # they hang every way, a little more down and out than up and in: all of them out is a sea urchin
                L.append((t[Y_, X] + rng.uniform(-jit, jit), Y_, X, _dir(U[Y_, X] * .5 + a, .30 + V[Y_, X] * .25 + rng.uniform(-.55, .55)), size[int(rng.integers(0, len(size)))]))
    # the rim: leaves stood out of it, their tips outward
    e = m & ~ndi.binary_erosion(m)
    ey, ex = np.nonzero(e)
    got = []
    for i in rng.permutation(len(ey)):
        if all((ey[i] - p) ** 2 + (ex[i] - q) ** 2 >= (step * .95) ** 2 for p, q in got):
            got.append((ey[i], ex[i]))
            u, v = U[ey[i], ex[i]], V[ey[i], ex[i]]
            a = rng.uniform(-1.3, 1.3)
            o = rng.uniform(*tip)
            L.append((t[ey[i], ex[i]] + rng.uniform(-jit, jit), int(round(ey[i] + v * o)), int(round(ex[i] + u * o)), _dir(u - v * a, v + u * a + .25), size[int(rng.random() < (.5 if len(size) == 2 else .75))]))
    if way == 'rosette':                                                                                        # leaves in whorls: five round a dark eye
        L2 = []
        for (k, y, x, d, s) in L[::1]:
            if rng.random() < .30:
                r0 = rng.uniform(0, 6.283)
                L2.append((max(0, k - 1.6), y, x, d, 'mid'))
                for q in range(5):
                    b = r0 + q * 1.257
                    L2.append((k + .5 * (-np.cos(b) * .5 - np.sin(b) * .8), int(round(y + np.sin(b) * 2.4)), int(round(x + np.cos(b) * 2.8)), _dir(np.cos(b), np.sin(b)), 'mid'))
            else:
                L2.append((k - .6, y, x, d, s))
        L = L2
    c.on(ndi.binary_erosion(m, iterations=1), ramp[1])
    K = lambda k: ramp[int(np.clip(k, 0, len(ramp) - 1))]
    for (k, y, x, d, s) in sorted(L, key=lambda q: (int(q[0]) if way != 'pile' else 0, q[1] if way == 'pile' else rng.random())):
        if way == 'dash':
            s = 'dash' if s == 'mid' else 'mid'
        k = int(k)
        under = 1 if (2 <= k <= 3 or rng.random() > calm) else 0                                                 # the light and the shade stay quiet; the drawing is where they meet
        for (j, i, b) in LEAFSET[s, d]:
            c.px(x + i, y + j, K(k - b * under))
    return m


def Z_noise(w, h, step, seed):
    import yard2
    return yard2.field(w, h, step, seed)


def leaf_ring(c, ramp, seed=0):
    """the outline of a crown: the one warm outline where it turns from the light, the leaves' own dark where it faces it"""
    h, w = c.h, c.w
    g = c.m
    p = np.pad(g, 1)
    r = (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~g
    s = ndi.gaussian_filter(g.astype(float), 2.2)
    gy, gx = np.gradient(s)
    lit = (gx * .55 + gy * .83) / (np.hypot(gx, gy) + 1e-6)
    c.on(r, OUT)
    c.on(r & (lit > .35), M(ramp[0], OUT, .35))


OW, OH, BARK = W.OW, W.OH, W.BARK
OAKR = ['#47222e', '#672d2e', '#8a3b2b', '#ae502b', '#cb7031', '#de9143', '#eeb466']          # the oak's russet, a step quieter than the gable


def oak(seed=2, way='rosette', step=4.0, holes=.30, gain=2.5, mid=3.2, clump=13):
    """the russet oak, its crown built of leaves: the same stout trunk and five big bundles, the top ones in the sun, the low right ones in
    the crown's own shade, small ones breaking the outline. Foot at (OW / 2, OH - 8)"""
    rng = np.random.default_rng(seed * 131 + 11)
    c = Cv(OW, OH)
    fx, fy = OW // 2, OH - 8
    lean = rng.uniform(-9, 9)
    top = fy - rng.uniform(38, 44)
    fork = fx + lean
    trunk = Cv(OW, OH)
    J = lambda a: rng.uniform(-a, a)
    cx, cy = fork * .75 + fx * .25, top - 46
    side = 1 if rng.random() < .5 else -1
    B = [(cx + 34 * side + J(5), cy - 13 + J(5), 32 + J(4), 27 + J(3)),
         (cx - 10 * side + J(6), cy - 27 + J(4), 37 + J(4), 29 + J(3)),
         (cx - 43 + J(5), cy + 7 + J(6), 31 + J(4), 23 + J(3)),
         (cx + 42 + J(5), cy + 12 + J(6), 32 + J(4), 22 + J(3)),
         (cx + 1 + J(8), cy + 18 + J(4), 36 + J(4), 23 + J(2))]
    S = []
    for i in range(7):
        a = -2.9 + i * .92 + J(.3)
        S.append((cx + np.cos(a) * 60, cy + np.sin(a) * 38, rng.uniform(12, 17), rng.uniform(10, 13)))
    fit = lambda b: (float(np.clip(b[0], b[2] + 5, OW - b[2] - 6)), max(b[1], b[3] + 5), b[2], b[3])
    lobes = [fit(b) for b in B + S]
    for q, b in enumerate((B[2], B[3], B[1], B[0])):
        Z.limb(trunk, [(fork, top + 8), (fork + (b[0] - fork) * .4, top + (b[1] - top) * .3), (b[0], b[1] + 4)], 5.2 if q < 2 else 4.2, 2, seed + q)
    ys, xs = np.mgrid[0:OH, 0:OW].astype(float)
    Z.bole(trunk, fx, fy, fork, top, seed)
    hue = rng.uniform(-.14, .24)
    alt = W.GOLD if hue > 0 else [OAKR[0], Y.OXB[1], Y.OXB[2], Y.OXB[3], Y.OXB[4], OAKR[4], OAKR[5]]
    ramp = [M(a, b, abs(hue)) for a, b in zip(OAKR, alt)]
    leaf = Cv(OW, OH)
    leaves(leaf, lobes, ramp, rng, way=way, step=step, holes=holes, gain=gain, mid=mid, clump=clump)
    keep_one(leaf)
    low = max(b[1] + b[3] for b in lobes)
    for k in (low + 14, low + 6):
        Y.drop(trunk, trunk.m & (ys < k), [BARK], 1)
    W.ring_out(trunk)
    leaf_ring(leaf, ramp)
    c.over(trunk)
    c.over(leaf)
    return c


def keep_one(c):
    """one crown: no leaf hangs in the air"""
    k = ndi.binary_opening(c.m, np.ones((3, 3)), iterations=1)
    lab, n = ndi.label(k)
    k = lab == 1 + int(np.argmax(ndi.sum(k, lab, range(1, n + 1))))
    near = ndi.binary_dilation(k, iterations=3) & c.m
    lab, n = ndi.label(near)
    big = 1 + int(np.argmax(ndi.sum(near, lab, range(1, n + 1))))
    c.a[lab != big] = 0


BUW, BUH = 56, 46
GOLDR = ['#343c30', '#4c5633', '#747a38', '#ab973b', '#d3ae40', '#e9c95a', '#f5e28e']                             # a shrub gone yellow: green still in its shade, or it is a heap of straw
GREENR = ['#272f33', '#364637', '#4b5f3a', '#677b3f', '#87954a', '#a7ac58', '#c6c272']


def bush(kind='gold', seed=1, step=4.1, holes=.15, gain=2.9, mid=2.85, clump=0):
    """a bush of the same leaves: one crown in the light, two lower bundles leaning out from under it, its hem in its own shade and in the
    grass. Foot at (BUW / 2, BUH - 5)"""
    rng = np.random.default_rng(seed * 57 + 5)
    J = lambda a: rng.uniform(-a, a)
    s = 1 if seed % 2 else -1
    cx = BUW / 2
    r = [(cx + 3 * s + J(1.5), 17.5 + J(1), 14 + J(1), 12.5 + J(.8)), (cx - 12.5 * s + J(1), 26.5 + J(1), 11 + J(1), 10 + J(.6)), (cx + 11 * s + J(1.5), 28.5, 12.5 + J(1.2), 9.5), (cx - 1, 32, 15, 7)]
    r = [(float(np.clip(x, a + 3, BUW - a - 4)), float(min(max(y, b + 3), BUH - 7 - b)), a, b) for (x, y, a, b) in r]
    c = Cv(BUW, BUH)
    R = GOLDR if kind == 'gold' else GREENR
    mid += .35 * (kind == 'gold')
    leaves(c, r, R, rng, way='shingle', step=step, holes=holes, gain=gain, mid=mid, clump=clump, tip=(-1.0, 2.2), size=('mid', 'big', 'big'), jit=.75)
    keep_one(c)
    ys = np.mgrid[0:BUH, 0:BUW][0]
    f = BUH - 6
    wob = np.round(1.6 * np.sin(np.arange(BUW) * .55 + seed) + 1.2 * np.sin(np.arange(BUW) * 1.3 + seed * 2))[None, :]
    Y.drop(c, c.m & (ys > f - 5 + wob), [R], 1)                                                                 # the hem in shade
    Y.drop(c, c.m & (ys > f - 1 + wob), [R], 1)
    leaf_ring(c, R)
    for i in range(9):                                                                                          # and in the grass: blades up over it
        x = int(cx - 19 + i * 4.8 + rng.uniform(-1.5, 1.5))
        n = int(rng.integers(3, 7))
        y0 = int(min(BUH - 3, np.nonzero(c.m[:, min(BUW - 1, max(0, x))])[0].max() + 1)) if c.m[:, min(BUW - 1, max(0, x))].any() else BUH - 5
        dx = rng.uniform(-.5, .5)
        for q in range(n):
            c.px(int(round(x + dx * q)), y0 - q, W.GR[1 if q < n - 2 else 3])
    return c


# ================================================================ his firewood: big and small, split and whole
WFACE = [['#6e4836', '#9a7150', '#b38a60', '#cda778'], ['#64443a', '#8e694e', '#a57e5b', '#c09a70'], ['#5c443c', '#856a55', '#9c7f64', '#b69879'], ['#6c4034', '#96643f', '#ae7c4e', '#c89964']]
BK, DARK = W.BK, '#2c1a20'
EDGE = Y.edge


def billet(c, x, y, r, f=0, cut=None, tone=0):
    """one piece of firewood, its sawn end toward us. cut: None whole; an angle, split in half with its flat side turned that way; ('q', angle) a
    quarter, its corner pointing that way. The bark is dark, the split side bare and pale, the end a flat face with one light cap"""
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    dx, dy = xs - x, ys - y
    q = dx ** 2 + dy ** 2 <= r * r
    bare = np.zeros_like(q)
    if cut is not None:
        for a in ([cut] if not isinstance(cut, tuple) else [cut[1] - 48, cut[1] + 48]):
            n = np.cos(np.radians(a)) * dx + np.sin(np.radians(a)) * dy
            q &= n <= .12 * r
            bare |= n > .12 * r - 1.15
    F = WFACE[f]
    i = EDGE(q)
    l = (-.6 * dx - .8 * dy) / r
    c.on(q, F[1] if tone == 0 else M(F[1], F[0], .5))
    inn = q & ~i
    if tone == 0:
        c.on(inn & (l > .22), F[2])
        c.on(inn & (l > .60), F[3])
    c.on(inn & (l < -.45), M(F[0], F[1], .5))
    if r >= 5 and cut is None:                                                                                   # rings on the big ones only, broken; a check from the heart
        d = np.hypot(dx + .4, dy + .3)
        a = np.degrees(np.arctan2(dy, dx))
        c.on(inn & (np.abs(d - r * .56) < .5) & (a > -30) & (a < 150), M(F[0], F[1], .45))
        c.on(inn & (d < 1.1), M(F[0], F[1], .2))
        k = (int(x * 3 + y) % 3) * 50 - 160
        for t in np.arange(r * .45, r - .8, .7):                                                                 # it opens at the bark, not at the heart: from the heart it is a clock's hand
            c.px(int(round(x + np.cos(np.radians(k)) * t)), int(round(y + np.sin(np.radians(k)) * t)), F[0])
    elif cut is not None and r >= 5:                                                                             # a split one: the rings cross it
        d = np.hypot(dx, dy)
        c.on(inn & (np.abs(d - r * .6) < .5) & (l < .5), M(F[0], F[1], .5))
    c.on(i, BK[1])
    c.on(i & (l > -.1), BK[2])
    c.on(i & (l > .5), BK[3])
    if cut is not None:
        c.on(i & bare & (l > -.5), F[3] if tone == 0 else F[2])
        c.on(i & bare & (l <= -.5), F[1])


PILE = [                                                    # x wanted, radius, wood, cut. Dropped in this order, each to the lowest place it fits
    (15, 7.2, 0, None), (31, 5.6, 1, None), (45, 7.8, 3, None), (56, 4.4, 1, None), (23, 3.0, 1, None), (37, 2.8, 0, None),
    (56, 5.6, 2, -80), (24, 6.6, 0, 80), (36, 5.8, 1, None), (10, 5.0, 1, -100), (47, 3.0, 1, None), (18, 5.0, 3, None), (29, 3.2, 0, None),
    (50, 6.6, 0, -90), (41, 4.2, 1, None), (10, 5.4, 0, -80), (28, 6.0, 1, None), (57, 3.4, 3, None), (20, 4.6, 0, ('q', -90)), (37, 5.2, 3, None),
    (48, 5.6, 1, None), (12, 3.2, 2, None), (57, 4.2, 0, -100), (20, 3.0, 1, None), (43, 2.8, 0, None), (14, 5.4, 1, None), (27, 5.0, 0, -95),
    (52, 4.6, 3, None), (35, 3.4, 1, None), (42, 4.4, 2, None)]


def _shape(x, y, r, cut, grow=0.0):
    ys, xs = np.mgrid[0:50, 0:74].astype(float)
    dx, dy = xs - x, ys - y
    q = dx ** 2 + dy ** 2 <= (r + grow) ** 2
    for a in ([] if cut is None else [cut] if not isinstance(cut, tuple) else [cut[1] - 48, cut[1] + 48]):
        q &= np.cos(np.radians(a)) * dx + np.sin(np.radians(a)) * dy <= .12 * r + grow
    return q


_PILED = []


def piled():
    """where every piece comes to rest: the lowest place it fits between the stakes, near where it was wanted"""
    if _PILED:
        return _PILED
    occ = np.zeros((50, 74), bool)
    occ[45:] = occ[:, :8] = occ[:, 60:] = True
    for (want, r, f, cut) in PILE:
        best = None
        for x in np.arange(max(8.0, want - 9), min(60.0, want + 9), .5):
            for y in np.arange(48.0, 8.0 + r * .6, -.5):
                q = _shape(x, y, r, cut)
                if (q & occ).sum() <= 1:
                    v = y + (r if cut is None else 0) - .30 * abs(x - want)
                    if best is None or v > best[0]:
                        best = (v, x, y, q)
                    break
        if best and best[2] - r > 5:
            occ |= best[3]
            _PILED.append((best[1], best[2], r, f, cut))
    return _PILED


def woodpile():
    """firewood stacked between two stakes the way it came off the block: thick butts at the bottom, limbs and split halves on top of them, no
    two rows alike, black between the pieces. Canvas 74 x 50, foot row 44"""
    c, body = Cv(74, 50), Cv(74, 50)
    got = piled()
    ys, xs = np.mgrid[0:50, 0:74].astype(float)
    solid = np.zeros((50, 74), bool)
    for (x, y, r, f, cut) in got:
        solid |= _shape(x, y, r, cut, .5)
    top = np.array([np.nonzero(solid[:, x])[0].min() if solid[:, x].any() else 50 for x in range(74)])
    fill = (ys >= ndi.maximum_filter1d(top, 3)[None, :]) & (ys <= 44) & (xs >= 8) & (xs <= 59)
    body.on(fill, DARK)                                                                                           # no daylight through it
    for (x, y, r, f, cut) in sorted(got, key=lambda q: q[1]):
        if not any(abs(p - x) < r * .9 and q < y - 2 for (p, q, s, _, _) in got) and cut is None:                  # nothing on it: its bark shows, running back
            b = ((xs - x) / r) ** 2 + ((ys - y + 3) / r) ** 2 <= 1
            b &= (ys < y) & (body.a[..., 3] == 0)
            body.on(b, BK[2])
            body.on(b & (xs < x), BK[3])
    for (x, y, r, f, cut) in sorted(got, key=lambda q: q[1]):
        billet(body, x, y, r, f, cut)
    W.calm(body)
    c.over(body)
    W.ring_out(c)
    c.on(EDGE(c.m) & (ys >= 44), OUT)
    c.a[46:] = 0
    for (x, y, h) in ((6, 45, 37), (62, 45, 33)):                                                                 # the stakes
        c.box(x - 2, y - h, x + 2, y, BK[2])
        c.r(x - 1, y - h + 1, x - 1, y - 1, BK[4])
        c.r(x, y - h + 6, x, y - 12, BK[3])
        c.r(x + 1, y - h + 2, x + 1, y - 1, BK[1])
        c.r(x - 1, y - h + 1, x + 1, y - h + 1, WFACE[0][3])
    return c


def loose_log():
    """round 3's loose log with its end in the pile's own wood"""
    c = W.loose_log()
    billet(c, 6.5, 6.6, 5.4, 1)
    c.on(EDGE(c.m), OUT)
    return c


# ================================================================ the ground: one pass more
GR, CW, CH = W.GR, W.CW, W.CH
DR = ['#73563f', '#937252', '#b2906a', '#c0a07c', '#d2b690']                      # the dirt, less peach


def clump(size=1, seed=0, dry=False):
    """one clump of grass: blades fanned from a short root line, filled between, leaning its own way: every one of them downwind reads as combed. size 0 a sprig, 1 a tuft, 2 a
    clump, 3 a big one of two crowns. The left blades catch the light, a few tips pale; the right side and the root are a step down.
    Foot at (CW / 2, CH - 3)"""
    rng = np.random.default_rng(seed * 31 + size * 7 + 1)
    c = Cv(CW, CH)
    P = W.DRY if dry else GR
    crowns = [(0, 1.0)] if size < 3 else [(-rng.uniform(5, 7), rng.uniform(.7, .9)), (rng.uniform(3, 6), 1.0)]
    for (ox, f) in crowns:
        wd, ht, n = ((1.5, 5, 3), (3.4, 7.5, 6), (6.2, 10, 11), (7.6, 11.5, 13))[size]
        wd, ht = wd * f, ht * f * rng.uniform(.88, 1.1)
        lean, sag = rng.uniform(-1.9, 1.9), rng.uniform(-.35, .35)
        B = []
        for i in range(n):
            u = (i + .5) / n * 2 - 1 + rng.uniform(-.12, .12)
            L = ht * (1 - .42 * abs(u) ** 1.5) * rng.uniform(.72, 1.06)
            B.append((abs(u) + rng.uniform(-.35, .35), u, L))
        by = CH - 3
        for (z, u, L) in sorted(B, key=lambda q: -q[1] * .4 - q[0]):                                      # back and right first
            x0 = CW / 2 + ox + u * wd
            bend = u * L * .45 + lean * (L / ht) + rng.uniform(-.7, .7)
            t = 3 if u < -.15 and rng.random() < .75 else 2 if u < .45 else 1
            y0 = by + 1 - round((0, 1, 2.6, 2.6)[size] * abs(u - sag) ** 1.6)
            wide = 1 if L > 6.5 else 0
            for s_ in np.linspace(0, 1, int(L * 2.2) + 2):
                x, y = x0 + bend * s_ ** 1.7, y0 - L * s_ * (1 - .10 * s_ * abs(u))
                k = 0 if s_ < .20 else 1 if s_ < .42 else max(1, t - 1) if s_ < .62 else t
                X, Y_ = int(round(x)), int(round(y))
                c.px(X, Y_, P[k])
                if wide and s_ < .72:
                    c.px(X + 1, Y_, P[max(0, k - (1 if u > -.2 else 0))])
            if u < .1 and L > 5 and rng.random() < .42:
                c.px(X, Y_, P[4])
    return c


def soil_tex(wet=False):
    """the tilled ground, 10 squares by 8, seamless. A furrow is a ridge with the sun on it, not a line: from a dark trough up a shaded foot to a
    broad crest of lit clods, over it and down again, every border between them ragged as crumbled earth, no two ridges as high, here and
    there one slumped across the trough"""
    P = Z.WE if wet else Z.SO
    rng = np.random.default_rng(23)
    SW, SH_ = Z.SW, Z.SH_
    n = 20                                                                                                      # sixteen px a ridge, give or take
    base = np.array([q * 16 + rng.uniform(-2, 2) for q in range(n)])
    x = np.arange(SW)
    B = np.array([base[q] + Z._per(x, SW, 2.3, 250 + q) + Z._per(x, SW // 5, .9, 290 + q) for q in range(n)])
    B = np.vstack([B, B[:1] + SH_])
    wrap = lambda s, k: ndi.gaussian_filter(rng.random((SH_, SW)) - .5, s, mode='wrap') * k
    crumb = wrap((.8, 1.1), 3.6)
    clod = wrap((2.0, 2.8), 9)
    slump = np.array([Z._per(x, SW, .5, 330 + q) + Z._per(x, SW // 2, .45, 360 + q) for q in range(n + 1)])
    slump[n] = slump[0]
    a = np.zeros((SH_, SW), int)
    fill = np.zeros((n + 1, SW), bool)                                                                           # where crumbs have rolled into a trough: every hand's breadth or two
    for q in range(n):
        X = int(rng.integers(0, 20))
        while X < SW:
            fill[q, X:X + int(rng.integers(3, 8))] = True
            X += int(rng.integers(13, 27))
    fill[n] = fill[0]
    for q in range(n):
        for X in range(SW):
            y0, y1 = int(round(B[q][X])), int(round(B[q + 1][X]))
            h = y1 - y0
            low = np.clip(slump[q][X] - .12, 0, .6)
            for y in range(y0, y1):
                yy = y % SH_
                p = (y - y0 + .5) / h + crumb[yy, X] * .16 + clod[yy, X] * .17
                # 0 the ridge's far foot in the trough, .30 its crest, .8 its near side going down
                e = 0 if p < .07 else 1 if p < .17 else 2 if p < .26 else 3 if p < .52 - low * .3 else 2 if p < .76 else 1 if p < .92 else 0
                if e == 3 and clod[yy, X] > .30 and p < .44:
                    e = 4
                if e == 0 and (low > .16 or fill[q + (p > .5), X]):                                 # a trough half filled: it is not a line ruled across the bed
                    e = 1
                if low > .3 and e == 1:
                    e = 2
                a[yy, X] = e
    for q in range(n):                                                                                          # clods along the crests: six shapes, a few to a square
        X = float(rng.uniform(0, 14))
        while X < SW - 4:
            k = int(rng.choice([0, 1, 2, 2, 3, 3, 4, 5, 5]))
            yy = B[q][int(X)] + 16 * rng.uniform(-.05, .62)
            for j, row in enumerate(W.CLOD[k].strip('\n').split('\n')):
                for i, ch in enumerate(row):
                    if ch != '.':
                        a[(int(yy) + j) % SH_, (int(X) + i) % SW] = {'e': 4, 'd': 3, 'c': 3, 'b': 2, 'a': 1}[ch]
            X += rng.uniform(11, 34)
    return np.array([rgb(c) for c in P], np.uint8)[a]


_ST4 = {}


def soil2(*a, **k):
    """round 2's square, cut from this round's texture"""
    old = Z.soil_tex, Z._ST
    Z.soil_tex, Z._ST = soil_tex, _ST4
    try:
        return Z.soil2(*a, **k)
    finally:
        Z.soil_tex, Z._ST = old


# ================================================================ corrections beside the locks
def house4():
    """the locked house with two things put down where they stand: the rocker on the deck behind the rail, its runners seen between the balusters,
    and the boots on the open boards beside the door"""
    old = Z.ROCKER, Z.BOOTS
    Z.ROCKER, Z.BOOTS = '.', '.'
    try:
        L = W.house3()
    finally:
        Z.ROCKER, Z.BOOTS = old
    b = L['back']
    P = Z.PLANE
    b.r(29, 184, 50, 186, P[1])                                                                                   # its shade on the boards
    b.r(32, 187, 52, 187, P[2])
    b.grid(26, 162, Z.ROCKER, {'o': OUT, 'e': Y.DECK[4], 'd': Y.DECK[3], 'c': Y.DECK[1], 'b': Y.DECK[0]})
    b.r(99, 183, 110, 184, P[2])
    b.r(101, 185, 109, 185, P[2])
    b.grid(98, 176, Z.BOOTS, {'o': OUT, 'e': '#a87850', 'd': '#7e5238', 'c': '#5e3b2e', 'b': '#432a28'})
    w = Cv(Y.HW, Y.HH)
    for n in ('back', 'front', 'wing'):
        w.over(L[n])
    L['whole'] = w
    Y.tidy(w, [L[n] for n in ('back', 'front', 'wing', 'whole')], 6.5)
    return L


def well4():
    """the locked well with its crank on the drum's own axle: out through the post at the drum's height, down, and the grip"""
    c = Z.well2()
    ys, xs = np.mgrid[0:c.h, 0:c.w]
    hood = (ys <= 13 + np.abs(xs - 34) * .56 + 4) & (np.abs(xs - 34) <= 34)
    c.a[(xs >= 60) & (ys >= 28) & (ys <= 41) & ~hood] = 0
    t = Cv(c.w, c.h)
    t.grid(59, 33, """
oooooo....
ommmmno...
ommmmno...
ooooomno..
....omno..
....omno..
....omno..
....omnoooo
....omnDDdo
....ooDDddo
.....oooooo
""", {'o': OUT, 'm': Y.IRN[3], 'n': Y.IRN[2], 'd': Y.DECK[3], 'D': Y.DECK[4]})
    k = t.m & ~c.m
    c.a[k] = t.a[k]
    return c


def block3():
    """the locked block, its chips pale splinters on the ground with no plum round them"""
    c = W.block2()
    ys, xs = np.mgrid[0:c.h, 0:c.w]
    lab, n = ndi.label(c.m, np.ones((3, 3)))
    c.a[lab != 1 + int(np.argmax(ndi.sum(c.m, lab, range(1, n + 1))))] = 0
    P = {'q': '#ecd6a4', 'w': '#cfab74', 'k': '#6d5a3a'}
    for (x, y, g) in ((41, 43, 0), (3, 45, 1), (46, 39, 2), (37, 47, 1), (48, 45, 2), (7, 42, 2), (45, 48, 0)):
        c.grid(x, y, ('.qq.\nqqww\n.kkk', 'qqq.\n.wwk\n....', '.q\nqw\nkk')[g], P)
    return c
