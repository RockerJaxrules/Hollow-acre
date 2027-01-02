#!/usr/bin/env python3
"""yard3_f.py: the farmhouse yard, round 3. What rounds 1 and 2 passed is locked and stays in yard_f.py and yard2_f.py. Here, on
round 2's notes:
  oak(seed), bush(kind, seed)      leaves as four or five big masses, each a light cap, a body and a dark underside, with dark gaps
                                   between them; the leaf marks come last and few
  clump(size, seed), patch marks   grass as filled clumps of three sizes, no comb; pale tips on the lit side only
  stone(k), soil_tex(), woodpile(), fence_away()
The light, the outline and the palettes are yard_f.py's."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import yard_f as Y
import yard2_f as Z
from yard_f import Cv, M, rgb, OUT, edge, drop

BARK = Z.BARK

# ================================================================ leaves: the big masses first
RUSSET = [M(Y.PLU[1], Y.OXB[1], .55), M(Y.OXB[2], Y.PLU[2], .35), '#8c3a2a', '#b9532a', '#dc7a30', '#f0a045', '#f9c468']
GOLD = [M(Y.PLU[1], Y.OXB[2], .5), '#6f412e', '#9c602c', '#c68a30', '#e4b03e', '#f3cf60', '#fbe691']
GREEN = ['#282d35', '#37453a', '#4c5f3b', '#697d40', '#8b984a', '#adb158', '#cfca72']
STAMP = ["""
.ddd.
ddddd
ddddd
.dddd
..dd.
""", """
..dd.
.dddd
ddddd
dddd.
.dd..
""", """
.dd..
ddddd
dddddd
.dddd.
..d...
""", """
..dd..
dddddd
.ddddd
.dddd.
...d..
"""]
SMALL = ["""
.dd.
dddd
dddd
.d..
""", """
.dd.
dddd
.ddd
..d.
""", """
dd.
ddd
.dd
"""]
_p = lambda G: [np.array([(j, i) for j, r in enumerate(g.strip('\n').split('\n')) for i, ch in enumerate(r) if ch != '.']) for g in G]
STAMP, SMALL = _p(STAMP), _p(SMALL)


def leafy(region, step, shapes, rng, jit=.36, keep=1.0):
    """a region with a leafy edge: every leaf whose middle falls inside it, drawn whole. (mask, the leaves' own list)"""
    h, w = region.shape
    m = np.zeros((h, w), bool)
    L = []
    for j, y in enumerate(np.arange(0, h, step * .8)):
        for x in np.arange((j % 2) * step / 2, w, step):
            X, Y_ = int(round(x + rng.uniform(-jit, jit) * step)), int(round(y + rng.uniform(-jit, jit) * step))
            if not (0 <= X < w and 0 <= Y_ < h) or not region[Y_, X] or rng.random() > keep:
                continue
            s = shapes[int(rng.integers(0, len(shapes)))]
            q = s + (Y_ - 2, X - 2)
            q = q[(q[:, 0] >= 0) & (q[:, 0] < h) & (q[:, 1] >= 0) & (q[:, 1] < w)]
            m[q[:, 0], q[:, 1]] = True
            L.append(q)
    return m, L


def mass(c, lobes, ramp, rng, mark=.30, step=4.6, cast=(3, 4), shapes=None):
    """lobes, back to front: (x, y, rx, ry, tone, squeeze). Each one is one bundle of leaves with its own tone: a body, a light cap to the
    upper left with a lighter crown in it, a dark underside to the lower right, all three with leafy borders. It throws a dark gap on
    the bundles behind it. tone is the body's step in the ramp"""
    h, w = c.h, c.w
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    whole = np.zeros((h, w), bool)
    shapes = shapes or STAMP
    for q, (cx, cy, rx, ry, t) in enumerate(lobes):
        u, v = (xs - cx) / rx, (ys - cy) / ry
        th = np.arctan2(v, u)
        wob = (.035 * np.sin(th * 2 + q * 1.7) + .045 * np.sin(th * 5 + q * 2.9 + cx)) * (min(rx, ry) > 17)
        d = np.hypot(u, v) - wob
        body, _ = leafy(d < 1 - 2.4 / min(rx, ry), step, shapes, rng)
        body = ndi.binary_fill_holes(ndi.binary_closing(np.pad(body, 4), iterations=2))[4:-4, 4:-4]
        nz = np.sqrt(np.clip(1 - np.hypot(u, v) ** 2, 0, 1))
        l = -.56 * u - .74 * v + .62 * nz - .30 + .05 * np.sin(xs * .31 + q) + .05 * np.sin(ys * .37 + xs * .11)       # a ball, not a slope: the light is a cap
        # the gap: this bundle's shade on what is behind it
        g = np.zeros_like(body)
        for (dx, dy) in ((1, 1), (cast[0], cast[1]), (cast[0] - 1, cast[1] - 2), (0, 2), (-1, 1)):
            g |= np.roll(np.roll(body, dy, 0), dx, 1)
        g[:2] = 0
        c.on(g & whole & ~body, ramp[max(0, min(1, t - 2))])
        rim = edge(ndi.binary_dilation(body)) & whole & ~body
        c.on(rim & ((u * .56 + v * .74 > -.35) | (rng.random((h, w)) < .0)), ramp[0])                        # a line only where it turns from the light
        c.on(body, ramp[t])
        whole |= body
        dk, _ = leafy(body & (l < -.16), step, shapes, rng)
        c.on(dk & body, ramp[max(0, t - 1)])
        dd, _ = leafy(body & (l < -.62), step, shapes, rng)
        c.on(dd & body, ramp[max(0, t - 2)])
        lt, _ = leafy(body & (l > .34) & (d < .93), step, shapes, rng)
        c.on(lt & body, ramp[min(6, t + 1)])
        cp, _ = leafy(body & (l > .62) & (d < .90), step, SMALL, rng, keep=.9)
        c.on(cp & body, ramp[min(6, t + 2)])
        # the leaf marks: few, along the borders between the tones; the undersides of single leaves
        for _ in range(int(mark * rx * ry * .16)):
            a, r = rng.uniform(0, 6.283), rng.uniform(.1, .95)
            x, y = int(cx + np.cos(a) * r * rx), int(cy + np.sin(a) * r * ry)
            if not (2 <= x < w - 4 and 2 <= y < h - 4) or not body[y - 1:y + 3, x - 1:x + 4].all():
                continue
            z = l[y, x]
            k = t + (z > .34) + (z > .62) - (z < -.16) - (z < -.62)
            if z > .40 and rng.random() < .75:
                continue                                                                                # the light stays quiet
            for (i, j) in (((0, 0), (1, 1), (2, 1), (3, 0)), ((0, 1), (1, 1), (2, 0)), ((0, 0), (1, 1), (2, 1)))[int(rng.integers(0, 3))]:
                c.px(x + i, y + j, ramp[max(0, k - 1)])
    return whole


def ring_out(c):
    g = c.m
    p = np.pad(g, 1)
    c.on((p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~g, OUT)


OW, OH = Z.OW, Z.OH


def oak(seed=1):
    """the russet oak: a stout old tree. Five big bundles, the top ones in the sun and the low right ones in the crown's own shade, two or three
    small ones breaking the outline, dark between them where a limb shows. The seed moves the lean, the limbs, every bundle and the
    colour. Foot at (OW / 2, OH - 8)"""
    rng = np.random.default_rng(seed * 131 + 11)
    c = Cv(OW, OH)
    fx, fy = OW // 2, OH - 8
    lean = rng.uniform(-9, 9)
    top = fy - rng.uniform(38, 44)
    fork = fx + lean
    trunk = Cv(OW, OH)
    J = lambda a: rng.uniform(-a, a)
    cx, cy = fork * .75 + fx * .25, top - 46
    side = 1 if rng.random() < .5 else -1                                                              # which shoulder stands higher
    B = [(cx + 34 * side + J(5), cy - 15 + J(5), 34 + J(4), 28 + J(3), 3),                                   # back shoulder
         (cx - 10 * side + J(6), cy - 28 + J(4), 38 + J(4), 30 + J(3), 4),                                      # the top
         (cx - 42 + J(5), cy + 8 + J(6), 32 + J(4), 24 + J(3), 3),
         (cx + 42 + J(5), cy + 13 + J(6), 33 + J(4), 23 + J(3), 2),
         (cx + 2 + J(8), cy + 21 + J(4), 38 + J(4), 23 + J(2), 3)]
    S = []
    for i in range(int(rng.integers(3, 5))):
        a = rng.uniform(-3.0, .2) if i < 2 else rng.uniform(.3, 2.8)
        S.append((cx + np.cos(a) * 56, cy + np.sin(a) * 38 - 1, rng.uniform(11, 16), rng.uniform(9, 12), 3 if np.cos(a) * -.6 + np.sin(a) * -.8 > .1 else 2))
    fit = lambda b: (float(np.clip(b[0], b[2] + 4, OW - b[2] - 5)), max(b[1], b[3] + 4), b[2], b[3], b[4])
    P = []                                                                                              # sprays: single branches reaching out of the outline, more of them hanging below
    for i in range(9):
        a = rng.uniform(-3.3, .2) if i < 4 else rng.uniform(.2, 2.95)
        P.append((cx + np.cos(a) * 71, cy + np.sin(a) * 45 + 2, rng.uniform(6, 9), rng.uniform(5, 7), 3 if -.6 * np.cos(a) - .8 * np.sin(a) > 0 else 2 if np.cos(a) < .3 else 1))
    core_ = [(cx + J(3), cy + 2, 46, 27, 1)]                                                                # the crown's dark middle, seen in the gaps
    lobes = [fit(b) for b in P + S[:2] + core_ + B[:2] + S[2:] + B[2:]]
    for q, b in enumerate((B[2], B[3], B[1], B[0])):
        limb_ = [(fork, top + 8), (fork + (b[0] - fork) * .4, top + (b[1] - top) * .3), (b[0], b[1] + 4)]
        Z.limb(trunk, limb_, 5.2 if q < 2 else 4.2, 2, seed + q)
    ys, xs = np.mgrid[0:OH, 0:OW].astype(float)
    Z.bole(trunk, fx, fy, fork, top, seed)
    hue = rng.uniform(-.14, .24)
    alt = GOLD if hue > 0 else [RUSSET[0], Y.OXB[1], Y.OXB[2], Y.OXB[3], Y.OXB[4], RUSSET[4], RUSSET[5]]
    ramp = [M(a, b, abs(hue)) for a, b in zip(RUSSET, alt)]
    leaf = Cv(OW, OH)
    mass(leaf, lobes, ramp, rng)
    k = ndi.binary_opening(leaf.m, np.ones((3, 3)), iterations=2)
    lab, n = ndi.label(k)
    k = lab == 1 + int(np.argmax(ndi.sum(k, lab, range(1, n + 1))))
    leaf.a[~ndi.binary_dilation(k, iterations=4)] = 0                          # no leaf hangs in the air
    low = max(b[1] + b[3] for b in lobes)
    for k in (low + 14, low + 6):
        drop(trunk, trunk.m & (ys < k), [BARK], 1)
    ring_out(trunk)
    ring_out(leaf)
    c.over(trunk)
    c.over(leaf)
    return c


BUW, BUH = 56, 46


def bush(kind='gold', seed=1):
    """a bush: three round bundles leaning on each other, the biggest in the light, no two the same size, each round to the ground. Foot at
    (BUW / 2, BUH - 5)"""
    rng = np.random.default_rng(seed * 57 + 5)
    J = lambda a: rng.uniform(-a, a)
    s = 1 if seed % 2 else -1
    cx, cy = BUW / 2, 24
    r = [(cx, 31, 18, 9, 1), (cx + 2.5 * s + J(1.5), 18 + J(1), 17 + J(1), 14.5 + J(.8), 4), (cx - 12 * s + J(1), 28.5 + J(1), 13 + J(1), 11.5 + J(.6), 3 if s > 0 else 2), (cx + 8.5 * s + J(1.5), 30, 15 + J(1.2), 10.5, 3 if s < 0 else 2)]
    r = [(float(np.clip(x, a + 2, BUW - a - 3)), float(min(max(y, b + 2), BUH - 6 - b)), a, b, t) for (x, y, a, b, t) in r]
    c = Cv(BUW, BUH)
    mass(c, r, GOLD if kind == 'gold' else GREEN, rng, mark=.4, step=3.4, cast=(2, 2), shapes=SMALL)
    ring_out(c)
    return c


# ================================================================ grass
# root, the clump's body, the field, a blade in the light, a tip: a narrow range, so a thick drift stays under what stands on it
GR = ['#5b6338', '#6f763b', '#80843f', '#92924a', '#aca35a']
DRY = ['#66683a', '#81803f', '#969049', '#aea25a', '#c3b56d']
CW, CH = 40, 26


def clump(size=1, seed=0, dry=False):
    """one clump of grass: blades fanned from a short root line, filled between, leaning a little downwind. size 0 a sprig, 1 a tuft, 2 a
    clump, 3 a big one of two crowns. The left blades catch the light, a few tips pale; the right side and the root are a step down.
    Foot at (CW / 2, CH - 3)"""
    rng = np.random.default_rng(seed * 31 + size * 7 + 1)
    c = Cv(CW, CH)
    P = DRY if dry else GR
    crowns = [(0, 1.0)] if size < 3 else [(-rng.uniform(5, 7), rng.uniform(.7, .9)), (rng.uniform(3, 6), 1.0)]
    for (ox, f) in crowns:
        wd, ht, n = ((1.5, 5, 3), (3.4, 7.5, 6), (6.2, 10, 11), (7.6, 11.5, 13))[size]
        wd, ht = wd * f, ht * f * rng.uniform(.88, 1.1)
        lean, sag = rng.uniform(-.6, 1.9), rng.uniform(-.35, .35)
        B = []
        for i in range(n):
            u = (i + .5) / n * 2 - 1 + rng.uniform(-.12, .12)
            L = ht * (1 - .42 * abs(u) ** 1.5) * rng.uniform(.72, 1.06)
            B.append((abs(u) + rng.uniform(-.35, .35), u, L))
        by = CH - 3
        for (z, u, L) in sorted(B, key=lambda q: -q[1] * .4 - q[0]):                                      # back and right first
            x0 = CW / 2 + ox + u * wd
            bend = u * L * .45 + lean * (L / ht)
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


# ================================================================ the dirt and its stones
DR = ['#7a5743', '#9a7352', '#ba9168', '#c9a278', '#d9b88f']                      # under a lip, a rut, the yard, trodden, a rim in the sun: a clear step over the grass
STONES = ("""
...deee..
.ddddccc.
dddcccccb
dccccccbb
bccccbbba
.aaaaaaa.
""", """
..dee.
.ddccb
dcccbb
bccbba
.aaaa.
""", """
.dede...
dddcccc.
bccccbbb
.aaaaaa.
""", """
.dd.
dccb
.aa.
""", """
.ddd
dccb
bcba
.aa.
""", """
dcb
.a.
""", """
dc
""")
SPAL = [[Y.STON[1], Y.STON[2], Y.STON[3], Y.STON[4]], [M(Y.STON[1], DR[0], .5), M(Y.STON[2], DR[1], .5), M(Y.STON[3], DR[2], .45), M(Y.STON[4], DR[4], .4)], [M(Y.STON[1], '#5b5a48', .5), M(Y.STON[2], '#77755c', .5), M(Y.STON[3], '#94907a', .5), M(Y.STON[4], '#b3ad96', .5)]]


def stone(k, tint=0):
    c = Cv(11, 8)
    p = SPAL[tint]
    c.grid(1, 1, STONES[k], {'a': M(DR[0], p[0], .5), 'b': p[0], 'c': p[1], 'd': p[2], 'e': p[3]})
    return c


# ================================================================ tilled soil: round 2's ridges, broken by clods
SW, SH_ = Z.SW, Z.SH_
CLOD = ["""
..eedd...
.eeddddc.
eedddcccb
edddccccb
dcccccbba
.bbbbbaa.
..aaaaa..
""", """
.eedd..
eeddddc
edddccb
dccccbb
.bbbba.
..aaa..
""", """
..eed.
.edddc
edddcb
dcccba
.abaa.
""", """
.eed.
edddc
dccba
.aaa.
""", """
.ed.
eddc
bcba
.aa.
""", """
ed.
dcb
.a.
"""]


def soil_tex(wet=False):
    """the tilled ground, 10 squares by 8, seamless: ridges with a lit crest and a shaded trough, but no ridge runs on: every couple of squares it
    has slumped, its crest gone and clods the size of a fist lying across it. Clods of six shapes, thick where it broke"""
    P = Z.WE if wet else Z.SO
    rng = np.random.default_rng(19)
    hs = []
    while sum(hs) < SH_ - 15:
        hs.append(int(rng.integers(9, 15)))
    hs.append(SH_ - sum(hs))
    x = np.arange(SW)
    n = len(hs)
    B = [5 + sum(hs[:q]) + Z._per(x, SW, 2.0, 150 + q) + Z._per(x, SW // 5, .6, 190 + q) for q in range(n)]
    B.append(B[0] + SH_)
    top, br = [], []
    for q in range(n):
        t = np.zeros(SW)
        e = int(rng.integers(0, 9))
        a0 = e
        while a0 < SW + e:
            a1 = min(SW + e, a0 + int(rng.choice([6, 8, 11, 15, 20])))
            hi = rng.uniform(.4, 3.2)
            for X in range(a0, a1):
                u = (X - a0 + .5) / (a1 - a0) * 2 - 1
                t[X % SW] = hi * np.sqrt(max(0, 1 - abs(u) ** 1.8))
            a0 = a1
        b = np.zeros(SW)
        X = int(rng.integers(0, 60))
        while X < SW:
            w = int(rng.integers(12, 30))
            for k in range(w):
                b[(X + k) % SW] = 1
            X += w + int(rng.integers(26, 74))
        top.append(t)
        br.append(b)
    a = np.zeros((SH_, SW), int)
    crumb = ndi.gaussian_filter(rng.random((SH_, SW)) - .5, (.6, 2.2), mode='wrap') * 3
    pts = []
    for q in range(n):
        nx = (q + 1) % n
        for X in range(SW):
            y0, y1 = int(round(B[q][X] - top[q][X] + 1)), int(round(B[q + 1][X] - top[nx][X] + 1))
            h = y1 - y0
            bk, bn = br[q][X], br[nx][X]
            for y in range(y0, y1):
                p = y - y0
                t = 3 if p < 1 + (top[q][X] > 1.2) + (top[q][X] > 2.4) and not bk else 2
                if p >= h - 3 and not bn:
                    t = 1
                if p >= h - (2 if top[nx][X] > 1.8 else 1) and not bn:
                    t = 0
                if bn and p >= h - 1 and crumb[y % SH_, X] > .12:
                    t = 1
                a[y % SH_, X] = t
        X = 0
        while X < SW:                                                                                   # clods along every break
            if br[q][X]:
                pts.append((X + rng.uniform(-3, 3), B[q][X] + rng.uniform(-4, 3), int(rng.choice([0, 1, 1, 2, 2, 3, 3, 4]))))
                X += int(rng.integers(6, 13))
            X += 1
    for (cx, cy) in Y.scatter(rng, 46, SW, SH_, 20):
        pts.append((cx, cy, int(rng.choice([2, 3, 4, 4, 5, 5]))))
    for (cx, cy, k) in sorted(pts, key=lambda z: z[1]):
        for j, row in enumerate(CLOD[k].strip('\n').split('\n')):
            for i, ch in enumerate(row):
                if ch != '.':
                    a[(int(cy) + j) % SH_, (int(cx) + i) % SW] = {'e': 4, 'd': 3, 'c': 2, 'b': 1, 'a': 0}[ch]
    return np.array([rgb(c) for c in P], np.uint8)[a]


_ST3 = {}


def soil2(*a, **k):
    """round 2's square, cut from this round's texture"""
    old = Z.soil_tex, Z._ST
    Z.soil_tex, Z._ST = soil_tex, _ST3
    try:
        return Z.soil2(*a, **k)
    finally:
        Z.soil_tex, Z._ST = old


# ================================================================ his firewood
FACE = [['#7a5340', '#b08560', '#caa277', '#dfc296'], ['#6f4c3e', '#a37a5a', '#b98f69', '#cfab80'], ['#6d5145', '#967960', '#ad9174', '#c6ad8c'], ['#7a4a38', '#ab7550', '#c39064', '#d8ae80']]      # fresh, tan, weathered grey, red-hearted
BK = [M(Y.PLU[1], OUT, .3), '#4a3034', '#6a4640', '#8c6250', '#b0876a']


def log(c, x, y, r, face=0, split=None, ring=True):
    """a log end resting where it lies: a bark rim lit on its upper left, a face in one of four woods, a ring and a check. split: 'u' its flat side up,
    'd' down, 'l' / 'r' to a side, 'q' a quarter"""
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    dx, dy = xs - x, ys - y
    q = dx ** 2 + dy ** 2 <= r * r * 1.06
    q &= {None: np.ones_like(q), 'u': dy >= -.6, 'd': dy <= .6, 'l': dx >= -.6, 'r': dx <= .6, 'q': (dx >= -r * .4) & (dy >= -r * .4)}[split]
    F = FACE[face]
    i = edge(q)
    c.on(q, F[1])
    l = -.6 * dx - .8 * dy
    inn = q & ~i
    c.on(inn & (l > r * .25), F[2])
    c.on(inn & (l > r * .55), F[3])
    c.on(inn & (l < -r * .55), M(F[0], F[1], .55))
    if ring and r > 4.4:                                                                                 # the heart, and one broken ring under it
        h = M(F[0], F[1], .25)
        X, Y_ = int(round(x)), int(round(y))
        for (i_, j_) in ((0, 0), (1, 0), (0, 1), (1, 1)) + (((-2, 2), (-1, 3), (0, 3), (1, 3), (2, 2)) if split is None and (X + face) % 3 else ()):
            if 0 <= X + i_ < c.w and 0 <= Y_ + j_ < c.h and inn[Y_ + j_, X + i_]:
                c.px(X + i_, Y_ + j_, h)
    c.on(i, BK[0])
    c.on(i & (l > -r * .35), BK[1])
    c.on(i & (l > r * .45), BK[3])


def calm(c):
    """a pixel unlike all four of its neighbours joins the commonest of them: crumbs where two logs meet"""
    a = c.a[..., :3].astype(int)
    k = np.pad(a[..., 0] * 65536 + a[..., 1] * 256 + a[..., 2], 1, constant_values=-1)
    m = c.m
    for y, x in zip(*np.nonzero(m & ~edge(m))):
        v = k[y + 1, x + 1]
        q = [k[y, x + 1], k[y + 2, x + 1], k[y + 1, x], k[y + 1, x + 2]]
        if v not in q:
            z = max(set(q), key=q.count)
            c.a[y, x, :3] = (z >> 16, z >> 8 & 255, z & 255)
            k[y + 1, x + 1] = z


def woodpile():
    """split wood stacked between two stakes: every log lies in the notch of the two under it, small pieces wedged in the gaps, the top row rough,
    and one log waiting on the ground beside it. Canvas 74 x 50, foot row 44"""
    c = Cv(74, 50)
    body = Cv(74, 50)
    body.r(8, 17, 59, 44, BK[0])
    body.r(8, 17, 59, 19, BK[1])
    rng = np.random.default_rng(4)
    rows = [(39.2, [(12.8, 5.3), (23, 5.4), (33.2, 5.3), (43.2, 5.2), (53.4, 5.4)]),
            (30.6, [(9.6, 4), (17.9, 5.3), (28.1, 5.4), (38.3, 5.3), (48.3, 5.3), (57, 4)]),
            (22, [(12.8, 5.3), (23, 5.4), (33.2, 5.2), (43.3, 5.4), (53.4, 5.3)]),
            (14, [(18, 5), (28.2, 5.2), (48.4, 5)])]
    faces = [0, 1, 3, 0, 2, 1, 0, 2, 1, 0, 3, 1, 3, 0, 1, 0, 0, 1, 3]
    cut = {1: 'r', 13: 'l'}
    body.r(8, 17, 59, 44, BK[1])
    for (x, y, k) in ((25.5, 39, 0), (31, 22, 0)):                               # behind the split ones, a second piece
        log(body, x, y, 5, (k + int(x)) % 3, None, False)
    for (x, y, r, f) in ((17.9, 35.6, 2.6, 1), (28.1, 35.6, 2.4, 2), (38.3, 35.6, 2.6, 0), (48.3, 35.6, 2.6, 1), (23, 27, 2.5, 0), (33.2, 26.8, 2.4, 1), (43.2, 26.8, 2.6, 2), (17.9, 18.2, 2.5, 1), (28.1, 18, 2.4, 0), (38.3, 17.6, 3, 2), (48.3, 18, 2.4, 1), (53.4, 27, 2.6, 3), (12.8, 27, 2.4, 2)):
        log(body, x, y, r, f, None, False)                                                               # wedges in the notches
    i = 0
    for (y, R) in rows:
        for (x, r) in R:
            log(body, x, y + rng.uniform(-.3, .3), r, faces[i], None if r < 4 else cut.get(i))
            i += 1
    # the top row's logs run back: bark over their ends
    for (x, y, r) in ((18, 14, 4.8), (28, 14, 5), (48, 14, 4.8), (38, 21.5, 0)):
        if r:
            ys, xs = np.mgrid[0:50, 0:74].astype(float)
            b = (np.abs(xs - x) <= r) & (ys < y) & (ys >= y - 3 - np.sqrt(np.clip(r * r - (xs - x) ** 2, 0, None)) * .6) & ~((xs - x) ** 2 + (ys - y) ** 2 <= r * r * 1.06)
            body.on(b, BK[3])
            body.on(b & (xs < x - r * .45), BK[4])
            body.on(b & (xs > x + r * .35), BK[2])
            body.on(b & (np.abs(xs - x - 1) < .6) & (ys < y - 6), BK[2])
    calm(body)
    c.over(body)
    p = np.pad(c.m, 1)
    c.on((p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~c.m, OUT)
    c.on(edge(c.m) & (np.mgrid[0:50, 0:74][0] >= 44), OUT)
    for (x, y, h) in ((6, 45, 35), (62, 45, 32)):                                                       # the stakes
        c.box(x - 2, y - h, x + 2, y, BK[2])
        c.r(x - 1, y - h + 1, x - 1, y - 1, BK[4])
        c.r(x, y - h + 6, x, y - 12, BK[3])
        c.r(x + 1, y - h + 2, x + 1, y - 1, BK[1])
        c.r(x - 1, y - h + 1, x + 1, y - h + 1, FACE[0][3])
    return c


def loose_log():
    """a log on its side, its sawn end toward us: 24 x 13, foot row 11"""
    c = Cv(26, 14)
    for x in range(7, 24):
        c.r(x, 2, x, 11, BK[2])
        c.r(x, 2, x, 3, BK[4] if x % 7 else BK[3])
        c.r(x, 4, x, 6, BK[3])
        c.r(x, 9, x, 11, BK[1])
    for (x0, x1, y) in ((9, 15, 5), (14, 21, 8), (11, 13, 7), (17, 22, 4)):
        c.r(x0, y, x1, y, BK[1])
    c.r(23, 3, 23, 10, BK[2])
    c.r(24, 5, 24, 8, BK[1])
    c.a[1, :] = 0
    log(c, 6.5, 6.6, 5, 0)
    c.on(edge(c.m), OUT)
    return c


# ================================================================ the fence going away: the run across, turned
FEN = Y.FEN


def regrain(c, x, foot, seed):
    """the same post, its bark not the same: the grain between head and foot slid along and one check moved"""
    if seed:
        a = c.a[foot - 24:foot - 5, x + 3:x + 8].copy()
        a = np.roll(a, seed * 5, 0)
        if seed % 2:
            a = a[::-1]
        c.a[foot - 24:foot - 5, x + 3:x + 8] = a
        if seed == 2:                                                                                    # a knot
            c.grid(x + 4, foot - 17, 'bab\nabb\nbba', {'a': FEN[0], 'b': FEN[1]})
        if seed == 3:                                                                                    # a split down from the head
            c.r(x + 5, foot - 27, x + 5, foot - 20, FEN[0])
            c.r(x + 4, foot - 26, x + 4, foot - 21, FEN[4])
    return c


def fence_away():
    """the run going away, one post and its two rails up to the next post, two squares up: the high rail lit along its left, the low one
    showing past it on the right and in its shade. The posts are the run across's own. Canvas 18 x 102, post at x 4-13, foot row 99"""
    P = {}
    for name, s in (('v_a', 0), ('v_b', 1), ('v_c', 2)):
        c = Cv(18, 102)
        for y in range(36, 82):
            k = (y - 36) / 45
            b = .9 * np.sin(k * 3.1 + s * 2.1) * (1 if s != 1 else -1)
            for (x0, t, ya, yb) in ((8.2 - b * .5, 0, 37, 78), (4.6 + b, 1, 36, 76)):
                if not ya <= y <= yb:
                    continue
                X = int(round(x0))
                c.r(X, y, X + 5, y, OUT)
                c.r(X + 1, y, X + 1, y, FEN[4 if t else 2])
                c.r(X + 2, y, X + 3, y, FEN[3 if t and (y + 9 * s) % 31 > 8 else 2 if t else 1])
                c.r(X + 4, y, X + 4, y, FEN[1 if t else 0])
        Y.post_f(c, 4, 99)
        regrain(c, 4, 99, s + 1)
        P[name] = c
    return P


def fence_across():
    """the locked run across with its posts told apart: the rails and the wood are the lock's, only the grain of the post differs. A variant"""
    P = {k: v for k, v in Y.fence().items() if k[0] != 'v'}
    for q, (k, c) in enumerate(sorted(P.items())):
        regrain(c, 0, Y.FFOOT, q % 4)
    return P


# ================================================================ one small polish pass each, beside round 2's locks
def _loft3(w):
    """the loft window: the right curtain drawn well aside, a hand's breadth of dark behind it"""
    Z.loft2(w)
    x, y = 170, 80
    cu = [M(Y.WHT[1], Y.PLU[2], .3), M(Y.WHT[2], Y.PLU[3], .25), M(Y.WHT[3], Y.PLU[4], .15)]
    w.r(x + 12, y + 5, x + 18, y + 22, Y.GLASS[0])
    for q in range(18):
        x0 = x + 13 + int(round(4.2 * np.sin(min(q, 11) / 11 * np.pi / 2) - max(0, q - 11) * .45))                # it hangs, is caught low, and falls again
        w.r(x0, y + 5 + q, x + 18, y + 5 + q, cu[1])
        w.px(x0, y + 5 + q, cu[2])
        if x0 < x + 16:
            w.px(x + 16, y + 5 + q, cu[0])
    w.r(x + 16, y + 16, x + 18, y + 16, cu[0])
    w.r(x + 4, y + 13, x + 11, y + 13, Y.TRIM[2])
    w.r(x + 12, y + 13, x + 18, y + 13, Y.TRIM[2])


def house3():
    """round 2's house with its notes answered: a duller porch roof with few pale seams, lit treads over dark risers, the loft curtain drawn
    further aside. Nothing else moves"""
    old, Z.loft2 = Z.loft2, None
    try:
        def lf(w):
            Z.loft2 = old
            _loft3(w)
            Z.loft2 = lf
        Z.loft2 = lf
        L = Z.house2()
    finally:
        Z.loft2 = old
    b, f = L['back'], L['front']
    ys, xs = np.mgrid[0:Y.HH, 0:Y.HW]
    rgb_ = b.a[..., :3].astype(float)
    tin = b.m & (ys >= 95) & (ys <= 117) & (xs < 142) & (rgb_[..., 2] > rgb_[..., 0] + 2)
    lum = rgb_ @ np.array([.299, .587, .114])
    body = np.array(rgb(M(Y.TIN[2], Y.STON[2], .5)), float)
    keep = (xs // 9 % 4 == 1)
    v = rgb_ * .62 + body * .38
    pale = tin & (lum > 150) & ~keep
    v[pale] = np.array(rgb(M(Y.TIN[3], Y.STON[2], .45)), float)
    b.a[tin, :3] = np.round(v[tin]).astype(np.uint8)
    P = Z.PLANE
    xa, xb, y = 73, 109, Y.DECKF
    for q in (0, 1):
        ty = y + 3 + q * 7
        f.r(xa, ty, xb, ty, P[2])                                                                       # under the step above
        f.r(xa, ty + 1, xb, ty + 2, P[4])
        f.r(xa + 24 - 9 * q, ty + 1, xa + 24 - 9 * q, ty + 2, P[3])
        f.r(xa, ty + 3, xb, ty + 3, P[5])
        f.r(xa, ty + 4, xb, ty + 4, OUT)
        f.r(xa, ty + 5, xb, ty + 6, Y.DECK[1] if not q else Y.DECK[0])
        f.r(xa, ty + 5, xb, ty + 5, Y.DECK[0])
    w = Cv(Y.HW, Y.HH)
    for n in ('back', 'front', 'wing'):
        w.over(L[n])
    L['whole'] = w
    Y.tidy(w, [L[n] for n in ('back', 'front', 'wing', 'whole')], 6.5)
    return L


def house_shadow3():
    """round 2's shadow and the steps' own: a low wedge to their right"""
    a = Z.gable_shadow()
    ys, xs = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    k = (xs >= 112) & (xs <= 116 + (ys - 206) * .55) & (ys >= 205) & (ys <= 214) | (xs >= 74) & (xs <= 118) & (ys >= 213) & (ys <= 216 + (xs > 78))
    a[k & (a[..., 3] < 80), :] = (38, 26, 44, 80)
    return a


def well3():
    """round 2's well, its crank brought down the post, clear of the eave"""
    c = Z.well2()
    old = c.a[29:41, 60:].copy()
    ys, xs = np.mgrid[0:c.h, 0:c.w]
    hood = np.zeros((c.h, c.w), bool)
    rk = 13 + np.abs(xs - 34) * .56
    hood |= (ys <= rk + 4) & (np.abs(xs - 34) <= 34)
    c.a[(xs >= 60) & (ys >= 28) & (ys <= 41) & ~hood] = 0
    c.grid(59, 42, """
.oooooo.
ommmmnno
.oooomno
....omno
....omno
....ooooo
....oDddo
....ooooo
""", {'o': OUT, 'm': Y.IRN[3], 'n': Y.IRN[2], 'd': Y.DECK[3], 'D': Y.DECK[4]})
    return c


def block2():
    """round 2's block: the blade sunk in a dark cleft, the chips flat slivers lying one way"""
    c = Z.block()
    ys, xs = np.mgrid[0:50, 0:56].astype(float)
    lab, n = ndi.label(c.m, np.ones((3, 3)))
    big = 1 + int(np.argmax(ndi.sum(c.m, lab, range(1, n + 1))))
    c.a[lab != big] = 0
    P = lambda a, b: (20 + a * .42 + b * .86, 27 + a * .90 - b * .50)
    cl = Y.poly(56, 50, [P(4.4, -6.8), P(4.4, 7.2), P(6.4, 6.8), P(7.2, 0), P(6.4, -6.4)])
    c.on(cl & c.m & (ys < 35), OUT)
    lip = np.roll(cl, 1, 0) & ~cl & c.m & (ys < 35)
    c.on(lip, Z.END[3])
    for (x, y, g) in ((41, 43, 0), (2, 45, 1), (46, 39, 2), (36, 47, 1), (48, 45, 2)):
        c.grid(x, y, ('.ooo.\noqqwo\n.ooo.', 'oooo.\noqqwo\n.oooo', '.oo\noqo\noo.')[g], {'o': BK[1], 'q': Z.END[3], 'w': Z.END[1]})
    return c


def box2():
    """round 2's box: the arrow one painted shape across the boards, worn at its tail; the turnips heaped, turned different ways"""
    c = Z.box()
    ys, xs = np.mgrid[0:58, 0:60]
    W_ = [M(Y.WMID[2], Y.AUB[2], .4), M(Y.WMID[3], Y.AUB[3], .55), M(Y.WMID[4], Y.COP[4], .4), M(Y.WMID[5], Y.OCH[4], .4)]
    for i, (y, h) in enumerate(((29, 5), (35, 5), (41, 5))):                                                 # the boards clean again
        c.r(13, y, 47, y + h - 1, W_[(2, 1, 2)[i]])
        c.r(13, y, 47, y, W_[3])
        c.r(13, y + h - 1, 47, y + h - 1, W_[0])
        c.r(13, y + h, 47, y + h, OUT)
    ar = ((xs >= 17) & (xs <= 31) & (np.abs(ys - 37) <= 2)) | ((xs >= 31) & (xs <= 41) & (np.abs(ys - 37) <= (41 - xs) * .72))
    gap = (ys == 34) | (ys == 40)
    worn = (xs < 24) & ((xs * 3 + ys * 5) % 7 == 0)
    c.on(ar & ~worn, '#e3d2ac')
    c.on(ar & gap, '#a58c66')
    c.on(ar & (ys == 39) | ar & (ys == 36) & (xs < 20), '#cbb58c')
    g = {'o': OUT, 'g': Y.SMR[4], 'G': Y.SMR[3], 'v': '#8d5490', 'p': '#c9a5c0', 'u': '#93688f', 'w': '#efe3d2'}
    c.r(8, 19, 29, 27, Z.DARK2)
    c.r(41, 19, 51, 27, Z.DARK2)
    for x in range(8, 52):                                                                               # straw
        h_ = (2, 4, 3, 5, 3, 4, 2, 5, 4, 3)[x * 7 % 10]
        if not 29 < x < 42:
            c.r(x, 28 - h_, x, 28, [M(Y.OCH[2], W_[0], .4), Y.OCH[3], Y.OCH[4]][(x * 5) % 3])
    T = Z.TURNIP.strip('\n').split('\n')
    lean = '...g.g.G.\n..gGgGg..\n..GGGg...\n.ovvvoo..\novvvppuo.\nowwvvpuo.\nowwwwpuo.\n.owwwuo..\n..ooooo..'
    c.grid(19, 15, '\n'.join(T), g)                                                                    # the back one, then two leaning on it
    c.grid(12, 18, lean, g)
    c.grid(24, 19, '\n'.join(q[::-1] for q in lean.split('\n')), g)
    c.grid(43, 18, lean, g)
    c.r(8, 28, 51, 28, OUT)
    return c
