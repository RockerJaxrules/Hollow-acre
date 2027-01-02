"""w0: the W0 world style sample, a farm-edge vignette at the game's 2x scale, built from the 2x ground and sprites at their
game sizes, in DAY, DUSK, NIGHT and RAIN, beside TODAY (the same layout drawn with today's art).

    python3 w0.py <out dir> [--ground] [--fast]

The scene is 40 x 24 paces (2560 x 1536 art px at 2x): two desktop screens across and two down (a desktop screen shows
640 x 360 game px, 1280 x 720 art px at 2x; a phone held upright 390 x 844 game px, so the scene is about 3 x 2 phone
screens). The farm is a clearing in the woods: Grandpa's shack (cabin_s0) with its oak, the yard, the lane, the plot with
its fence, the pond, a rocky patch with an ore node, the woods closing in on the top and the right.
"""
import sys, os, math, json, copy
import numpy as np
from PIL import Image
from wk import RAMPS, hx, vnoise, hash2, poisson, soft_ellipse
import ground2x as G

TILE = 64
SW, SH = 40 * TILE, 24 * TILE
HERE = os.path.dirname(os.path.abspath(__file__))
REPO2D = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
STYLE2 = os.path.join(HERE, '..', 'style2', 'frames')


def seg_dist(x, y, pts):
    d = np.full(np.shape(x), 1e9)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        vx, vy = x1 - x0, y1 - y0
        L2 = vx * vx + vy * vy
        t = np.clip(((x - x0) * vx + (y - y0) * vy) / L2, 0, 1)
        d = np.minimum(d, np.hypot(x - (x0 + t * vx), y - (y0 + t * vy)))
    return d


def ell_f(x, y, cx, cy, rx, ry):
    return (1 - np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)) * min(rx, ry)


# ---------------------------------------------------------------- the layout (art px; a pace is 64)
HOUSE = (720, 712)            # Grandpa's shack: the middle of its foot
OAK = (296, 770)
BUSH = [(1030, 724), (1150, 560), (1800, 560), (110, 980)]
ROCK = [(1960, 1200), (2060, 1262), (1090, 1190)]
ORE = [(2010, 1150)]
PLAYER = (1010, 940)
PLAYER_NIGHT = (1480, 866)      # at night the player has walked up to the plot with the lantern
PATH_MAIN = [(720, 712), (722, 820), (760, 890), (860, 930), (1300, 948), (1700, 940), (2100, 952), (2600, 944)]
PATH_SOUTH = [(1210, 948), (1236, 1120), (1210, 1300), (1228, 1600)]
TILLED = {(i, j) for i in range(19, 27) for j in range(9, 13)}
WET = {(i, j) for (i, j) in TILLED if i <= 22}
CROPS = {}
for k, i in enumerate(range(19, 27)):
    CROPS[(i, 9)] = ('turnip', [3, 3, 2, 2, 1, 1, 0, 0][k])
    CROPS[(i, 10)] = ('pumpkin', [3, 3, 2, 2, 1, 1, 0, 0][k])
    if k in (2, 3, 6):
        CROPS[(i, 11)] = ('turnip', 0)
FENCE_Y = 9 * TILE - 22         # the fence along the plot's north side
FENCE_X = [19 * TILE - 24 + k * 144 for k in range(4)]
POND_FIREFLIES = [(560, 1180, 300, 90), (900, 1060, 160, 60), (300, 980, 160, 60), (1700, 330, 300, 50),
                  (2200, 700, 60, 200), (1500, 1250, 200, 80)]
EYES = [(2420, 905), (1505, 196)]


HOLE_SPOTS = [(-6, 184, .8), (9, 204, .7), (-10, 198, .9), (4, 178, .75), (-3, 210, .65), (11, 188, .85), (-8, 172, .7)]


def tree_seed(x, y):
    return 1000 + int(hash2(int(x), int(y), 99) * 9e6)


def trees():
    """the woods round the clearing and the trees in it: (kind, x, y, seed, dimmed, hole). Spacing comes from a Poisson
    disc (clumps and gaps, never a row) with the front row staggered in depth. Every tree is its own composite, seeded by
    its world position (owner: "All trees should not have a hole in them and look identical"). Knotholes are dealt out
    here: at most one tree in six of a species, never two within 600 px, never the same spot on the trunk twice (the farm
    oak's hollow counts)."""
    rng = np.random.RandomState(21)
    out = []
    OAKS = [7, 11, 15]
    def kind_at(i):
        return ['pine', 'olive', 'pine', 'russet', 'olive', 'pine', 'olive'][int(rng.rand() * 7)]
    back = sorted(poisson(2620, 96, 62, seed=3, dens=lambda x, y: .5), key=lambda p: p[0])
    front = [p for p in sorted(poisson(2300, 54, 86, seed=4, dens=lambda x, y: .55), key=lambda p: p[0])]
    right = [p for p in poisson(300, 1300, 70, seed=5, dens=lambda x, y: .5)]
    for i, (x, yy) in enumerate(back):
        k = kind_at(i)
        out.append((k, int(x) - 20, int(100 + yy), (i % 3) if k == 'pine' else OAKS[i % 3], True))
    for i, (x, yy) in enumerate(front):
        if rng.rand() < .10:
            continue                                     # a gap in the edge
        k = kind_at(i)
        out.append((k, int(x) + 40, int(212 + yy * 2.3), (i + 1) % 3 if k == 'pine' else OAKS[(i + 1) % 3], False))
    for i, (xx, y) in enumerate(right):
        y = int(y + 300)
        if abs(y - 944) < 100:
            continue                                     # the lane's mouth into the woods stays open
        k = kind_at(i)
        out.append((k, int(2310 + xx * .9), y, (i + 2) % 3 if k == 'pine' else OAKS[(i + 2) % 3], False))
    for i, (yy, xx) in enumerate(poisson(1260, 44, 56, seed=8, dens=lambda x, y: .55)):
        y = int(yy + 290)
        if abs(y - 944) < 96:
            continue
        x = int(2268 + 30 * math.sin(y * .008) + 12 * math.sin(y * .03) + xx)
        k = ['olive', 'pine', 'russet', 'olive', 'pine'][i % 5]
        out.append((k, x, y, i % 3 if k == 'pine' else [7, 11, 15][i % 3], False))
    out.append(('olive', 1010, 1400, 11, False))
    out.append(('russet', 1990, 840, 15, False))
    # every tree its own seed (its world position), then the knotholes
    out = [(k, x, y, tree_seed(x, y), d) for (k, x, y, s, d) in out]
    holed = [(OAK[0], OAK[1])]          # the farm oak's hollow
    used = {(7, 196)}
    rng_h = np.random.RandomState(5)
    res = []
    count = {}
    total = {}
    for (k, x, y, s, d) in out:
        total[k] = total.get(k, 0) + 1
    for (k, x, y, s, d) in sorted(out, key=lambda t: (t[1], t[2])):
        hole = None
        if k != 'pine' and count.get(k, 0) + (1 if k == 'russet' else 0) < total[k] // 6 and rng_h.rand() < .3 \
                and all(math.hypot(x - hx_, y - hy_) > 600 for (hx_, hy_) in holed):
            spot = next((p for p in HOLE_SPOTS if (p[0], p[1]) not in used), None)
            if spot:
                hole = spot
                used.add((spot[0], spot[1]))
                holed.append((x, y))
                count[k] = count.get(k, 0) + 1
        res.append((k, x, y, s, d, hole))
    return res


def layers():
    return [
        ('forest', lambda x, y: np.maximum((250 + 26 * np.sin(x * .006) + 14 * np.sin(x * .021 + 1)) - y,
                                           x - (2270 + 30 * np.sin(y * .008) + 12 * np.sin(y * .03))), 16),
        ('dirt', lambda x, y: np.maximum(ell_f(x, y, 720, 772, 230, 70), ell_f(x, y, 2010, 1212, 130, 60) * .8), 12),
        ('path', lambda x, y: np.maximum(24 - seg_dist(x, y, PATH_MAIN), 21 - seg_dist(x, y, PATH_SOUTH)), 5),
        ('water', lambda x, y: np.maximum.reduce([ell_f(x, y, 560, 1252, 330, 170), ell_f(x, y, 330, 1196, 150, 104),
                                                  ell_f(x, y, 790, 1322, 200, 120)]), 9),
    ]


def drift_field():
    return vnoise(SW, SH, 140, 31, wrap=False)


def build_ground():
    g = G.Ground(SW, SH, layers(), TILLED, WET, drift=drift_field())
    g.render()
    lane = g.L == 3
    d = seg_dist(g.xs + .5, g.ys + .5, PATH_MAIN)
    # which side of the centre line: the sign of the cross product with the nearest segment's direction, found cheaply
    # by comparing distances to the line shifted up and down
    side = np.sign(seg_dist(g.xs + .5, g.ys - 2.5, PATH_MAIN) - seg_dist(g.xs + .5, g.ys + 3.5, PATH_MAIN))
    brk = (np.sin(g.xs * .07) + np.sin(g.xs * .023 + 1) * .8) > -.9
    wob = 1.4 * np.sin(g.xs * .043 + 1) + .9 * np.sin(g.xs * .11) + .6 * side
    rut = lane & (np.abs(d - (8.0 + wob)) < 1.4 + .4 * np.sin(g.xs * .07)) & brk & (d < 20)
    g.img[rut] = G.GPAL['path'][1]
    g.img[lane & (np.abs(d - (10.2 + wob)) < .6) & brk & (side > 0) & (d < 20) & (np.sin(g.xs * .09) > -.2)] = G.GPAL['path'][5]
    ds = seg_dist(g.xs + .5, g.ys + .5, PATH_SOUTH)
    g.img[lane & (ds < 4) & (np.sin(g.ys * .05) > -.6)] = G.GPAL['path'][4]
    return g


# ---------------------------------------------------------------- the scene
class Scene:
    def __init__(self):
        self.items = []      # (sort y, x, y, rgba image, name)
        self.shadows = []    # (x, y, rgba)
        self.decals = []     # (x, y, rgba): flat on the ground, under everything that stands
        self.glows = []      # night lights: (kind, x, y, ...)

    def add(self, S, meta, ax, ay, name, sort=None):
        W, H, AX, AY = meta
        x0, y0 = int(round(ax - AX)), int(round(ay - AY))
        for (u, ux, uy) in S.under:
            self.shadows.append((x0 + ux, y0 + uy, Image.fromarray(u, 'RGBA')))
        im = Image.fromarray(S.rgba(), 'RGBA')
        self.items.append((ay if sort is None else sort, x0, y0, im, name))
        return x0, y0

    def add_img(self, im, ax, ay, AX, AY, name, sort=None):
        self.items.append((ay if sort is None else sort, int(round(ax - AX)), int(round(ay - AY)), im, name))

    def decal(self, S, x, y):
        self.decals.append((int(x), int(y), Image.fromarray(S.rgba(), 'RGBA') if not isinstance(S, Image.Image) else S))


def dim(S, k=1):
    """a step darker everywhere but the outline (a tree further back in the woods)"""
    m = (S.mat >= 0) & (S.st > 0)
    S.st[m] = np.maximum(1, S.st[m] - k)
    return S


_CACHE = {}


def cached(key, fn):
    if key not in _CACHE:
        _CACHE[key] = fn()
    return _CACHE[key]


def build_new(night=False):
    import nature2x as N, house2x as Hs, crops2x as C, props2x as Pp
    sc = Scene()
    for (kind, x, y, seed, dm, hole) in trees():
        S, meta = cached(('t', kind, seed), lambda: N.pine(seed=seed, variant=seed % 3) if kind == 'pine' else N.oak(kind, seed=seed, hole=hole))
        S = copy.deepcopy(S)
        sc.add(dim(S, 1) if dm else S, meta, x, y, 'woods' if (dm or y < 300 or x > 2280) else 'tree')
    S, meta, glow = Hs.shack(night=night)
    hx0, hy0 = sc.add(S, meta, *HOUSE, 'farmhouse')
    sc.glows += [(g[0], hx0 + g[1], hy0 + g[2]) + tuple(g[3:]) for g in glow]
    S, meta = N.oak('russet', 0)
    sc.add(S, meta, *OAK, 'oak')
    for k, (x, y) in enumerate(BUSH):
        S, meta = N.bush(seed=tree_seed(x, y))
        sc.add(S, meta, x, y, 'bush')
    for (x, y) in ROCK:
        S, meta = N.rock()
        sc.add(S, meta, x, y, 'rock')
    for (x, y) in ORE:
        S, meta = N.ore()
        sc.add(S, meta, x, y, 'ore')
    for k, fx in enumerate(FENCE_X):
        S, meta = Pp.fence_h(variant=1 if k == 2 else 0)
        sc.add(S, meta, fx, FENCE_Y + Pp.FAY, 'fence')
    S, meta = Pp.fence_end()
    sc.add(S, meta, FENCE_X[-1] + 144, FENCE_Y + Pp.FAY, 'fence')
    for (i, j), (kind, stg) in CROPS.items():
        S = C.turnip(stg) if kind == 'turnip' else C.pumpkin(stg)
        sc.add(S, (C.W, C.H, C.AX, C.AY), i * TILE + 32, j * TILE + 46, 'crop')
    pl = Image.open(os.path.join(STYLE2, 'm_tee_swept_idle_S.png')).convert('RGBA')
    pp = PLAYER_NIGHT if night else PLAYER
    sc.player = pp
    sc.add_img(pl, pp[0], pp[1], 48, 120, 'player')
    sc.shadows.append((pp[0] - 18, pp[1] - 4, Image.fromarray(soft_ellipse(36, 9, 18, 4.5, 15, 3.6, a=.5), 'RGBA')))
    return sc


def tuft_points(clump, L, occupied):
    """grass clumps in drifts as a cluster process, never a packed disc (packed, they settle into brick rows): parents
    spread through each drift by a loose Poisson disc, each with one to four clumps round it at 7-20 px, so groups and plain
    grass alternate in a drift's core; near a drift's edge the parents thin out and carry a single clump. Sizes are graded by
    the drift (wide and tall clumps at its core, small ones at its rim)."""
    H, W = L.shape
    rng = np.random.RandomState(17)
    out = []
    for (px_, py_) in poisson(W, H, 30, seed=6, dens=lambda x, y: min(1, max(0, (clump[int(y), int(x)] - .5) * 3.6))):
        c = clump[int(py_), int(px_)]
        n = 1 if c < .58 else (1 + int(rng.rand() * 2) if c < .66 else 2 + int(rng.rand() * 4))
        kids = []
        for k in range(n):
            for _ in range(8):
                a, r = rng.rand() * 2 * math.pi, (0 if k == 0 else 7 + rng.rand() * 13)
                x, y = px_ + math.cos(a) * r * 1.3, py_ + math.sin(a) * r * .8
                if all((x - qx) ** 2 + ((y - qy) * 1.4) ** 2 > 64 for (qx, qy) in kids):
                    kids.append((x, y))
                    break
        for (x, y) in kids:
            xi, yi = int(x), int(y)
            if not (0 <= xi < W and 0 <= yi < H) or L[yi, xi] != 0 or occupied[yi, xi] or yi < 240:
                continue
            cc = clump[yi, xi]
            size = (1 if rng.rand() < .55 else 3) if cc > .68 else ((0 if rng.rand() < .7 else 3) if cc > .56 else 2)
            out.append((x, y, size))
    return out


def scatter_decals(sc, g):
    """every distinct ground mark by world position: tufts gathered by a slow field, flowers in a few clusters, leaf drifts
    under the oak, pebbles in small groups, toadstools by roots, lily pads and reeds on the pond"""
    L = g.L
    H, W = L.shape
    clump = drift_field()
    occupied = np.zeros((H, W), bool)
    for (_, x0, y0, im, name) in sc.items:
        if name in ('farmhouse',):
            occupied[max(0, y0 + 160):y0 + im.height, max(0, x0):x0 + im.width] = True
    tufts = {k: [G.tuft(k, seed=k * 7 + s) for s in range(4)] for k in range(4)}
    for (x, y, size) in tuft_points(clump, L, occupied):
        S = tufts[size][int(hash2(int(x), int(y), 3) * 4)]
        sc.decal(S, x - S.w / 2, y - S.h + 2)
    sc.tuft_pts = [(x, y) for (x, y, s) in tuft_points(clump, L, occupied)]
    fl = [G.flower(0), G.flower(1)]
    for (cx, cy, kind) in [(1500, 1120, 0), (1580, 1160, 0), (1920, 1380, 1), (1990, 1350, 1), (150, 900, 0), (2200, 760, 1),
                           (1050, 1450, 0), (1700, 380, 1), (480, 470, 0), (980, 640, 1)]:
        for k in range(3):
            x, y = cx + (hash2(cx, k, 1) - .5) * 70, cy + (hash2(cy, k, 2) - .5) * 40
            if L[int(y), int(x)] == 0:
                sc.decal(fl[kind], x - 10, y - 26)
    lv = {s: [G.leaf_decal(k, m, s) for k in range(4) for m in ('straw', 'bark', 'straw', 'bark', 'paint')] for s in range(3)}
    ox, oy = OAK
    drift = lambda x, y: max(0, 1 - math.hypot((x - ox - 30) / 130, (y - oy - 6) / 44)) + .7 * max(0, 1 - math.hypot((x - ox + 90) / 60, (y - oy + 2) / 24))
    for (x, y) in poisson(W, H, 4, seed=9, dens=lambda x, y: min(1, drift(x, y) * 1.8) ** 1.6):
        xi, yi = int(x), int(y)
        if L[yi, xi] in (0, 2, 3):
            d = drift(x, y)
            s = 2 if (d > .55 and hash2(xi, yi, 6) < .6) else (1 if d > .3 else 0)
            S = lv[s][int(hash2(xi, yi, 4) * len(lv[s]))]
            sc.decal(S, x - S.w / 2, y - S.h / 2)
    for (cx, cy) in [(980, 905), (1420, 980), (640, 860), (1990, 900)]:
        for (x, y) in poisson(W, H, 6, seed=cx, dens=lambda x, y: min(1, 2 * max(0, 1 - math.hypot((x - cx) / 34, (y - cy) / 12)))):
            s = 1 if hash2(int(x), int(y), 9) < .5 else 0
            sc.decal(lv[s][int(hash2(int(x), int(y), 5) * len(lv[s]))], x - 4, y - 3)
    pb = [G.pebble(k) for k in range(3)]
    for k in range(40):     # stones at the lane's edges: a few, in ones and twos
        t = hash2(k, 3, 41)
        seg = int(t * (len(PATH_MAIN) - 2))
        (x0, y0), (x1, y1) = PATH_MAIN[seg], PATH_MAIN[seg + 1]
        u = hash2(k, 4, 42)
        px_, py_ = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        L_ = math.hypot(x1 - x0, y1 - y0) or 1
        s_ = 1 if hash2(k, 5, 43) < .5 else -1
        sx_, sy_ = px_ + -(y1 - y0) / L_ * 21 * s_, py_ + (x1 - x0) / L_ * 21 * s_
        if 0 < sx_ < W - 10 and 0 < sy_ < H - 10 and hash2(k, 6, 44) < .55:
            sc.decal(pb[int(hash2(k, 7, 45) * 3)], sx_, sy_)
            if hash2(k, 8, 46) < .35:
                sc.decal(pb[2], sx_ + 7, sy_ + 3)
    for (x, y) in [(1240, 1060), (1248, 1066), (1196, 1150),
                   (1938, 1236), (2070, 1220), (1990, 1250), (1915, 1196), (2090, 1172), (1100, 1206), (1112, 1212)]:
        sc.decal(pb[int(hash2(x, y, 7) * 3)], x, y)
    mu = G.mushrooms()
    for (x, y) in [(OAK[0] + 44, OAK[1] + 4), (OAK[0] - 64, OAK[1] - 2), (1180, 290), (1030, 1404)]:
        sc.decal(mu, x - 13, y - 18)
    lil = [G.lily(k) for k in range(3)]
    for (x, y) in poisson(W, H, 46, seed=16, dens=lambda x, y: .9 if (L[int(y), int(x)] == 4 and 24 < g.wdist[int(y), int(x)] < 70) else 0):
        sc.decal(lil[int(hash2(int(x), int(y), 8) * 3)], x - 7, y - 4)
    for k, (x, y) in enumerate([(272, 1238), (300, 1290), (420, 1380), (880, 1390), (960, 1310), (240, 1180)]):
        S = G.reeds(seed=k)
        sc.add(S, (S.w, S.h, 10, 33), x, y, 'reeds')


# ---------------------------------------------------------------- light (the engine's rules: main.js, night362.js)
AMBS = {'day': (255, 252, 244), 'dusk': (219, 161, 135), 'dusk_flat': (219, 161, 135), 'rain': (150, 160, 182), 'night': (0, 0, 0)}


def light_map(sc, mode, W, H):
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    Lm = np.zeros((H, W, 3), np.float32)
    Lm[:] = np.array(AMBS[mode], np.float32) / 255
    if mode == 'night':
        FALL = [(0, 1), (.05, .95), (.1, .85), (.17, .68), (.25, .5), (.33, .36), (.42, .24), (.5, .16), (.6, .095),
                (.7, .055), (.8, .03), (.9, .012), (1, 0)]
        LCOL = [(0, (255, 206, 140)), (.13, (255, 172, 92)), (.38, (255, 140, 60)), (.7, (224, 108, 42)), (1, (188, 84, 32))]
        ICOL = [(0, (255, 220, 170)), (.3, (255, 198, 134)), (.7, (248, 170, 104)), (1, (220, 140, 84))]

        def pool(cx, cy, r, a, cols, squash=.78):
            u = np.sqrt(((xs - cx) / r) ** 2 + ((ys - cy) / (r * squash)) ** 2)
            f = np.interp(u, [p[0] for p in FALL], [p[1] for p in FALL])
            col = np.stack([np.interp(u, [c[0] for c in cols], [c[1][k] for c in cols]) for k in range(3)], -1) / 255
            Lm[:] += (f * a)[..., None] * col

        def glow(cx, cy, r, col, a):
            u = np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2) / r
            f = np.interp(u, [0, .45, 1], [a, a * .45, 0])
            Lm[:] += f[..., None] * (np.array(col) / 255)
        pp = getattr(sc, 'player', PLAYER)
        pool(pp[0] + 8, pp[1] - 10, 10 * TILE, 1.15, LCOL)        # the lantern at the hip, 10 paces, a flame's fall
        for gl in sc.glows:
            if gl[0] == 'window':
                _, cx, cy, w, h = gl
                glow(cx, cy, 40, (255, 190, 126), 1.0)
                pool(cx, HOUSE[1] + 14, 1.5 * TILE, .5, ICOL, .55)
    return Lm


def moon_wash(img, level=.174):
    """night362.js nightMoonGrab: quarter size (soft), its colour replaced by a cold blue at its own brightness, squared,
    dimmed to the moon's level (a full moon, eyes used to the dark), never quite black"""
    im = Image.fromarray(img).resize((img.shape[1] // 4, img.shape[0] // 4), Image.BILINEAR)
    a = np.asarray(im).astype(np.float32) / 255
    l = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    blue = np.array([112, 134, 190], np.float32) / 255
    bl = l * blue / (.299 * blue[0] + .587 * blue[1] + .114 * blue[2])
    c = a * (1 - .86) + bl * .86
    c = c * c * level + np.array([.35, .5, 1.0]) * (round(level * 10) / 255)
    up = Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).resize((img.shape[1], img.shape[0]), Image.BILINEAR)
    return np.asarray(up).astype(np.float32) / 255


def unlit(sc, ground_img):
    W, H = SW, SH
    base = Image.fromarray(ground_img).convert('RGBA')
    for (x, y, im) in sc.decals:
        base.alpha_composite(im, (max(0, x), max(0, y))) if (x >= 0 and y >= 0 and x + im.width <= W and y + im.height <= H) else None
    for (x, y, im) in sc.shadows:
        cx0, cy0 = max(0, x), max(0, y)
        crop = im.crop((cx0 - x, cy0 - y, min(im.width, W - x), min(im.height, H - y)))
        base.alpha_composite(crop, (cx0, cy0))
    occ = np.zeros((H, W), bool)
    for (sy, x, y, im, name) in sorted(sc.items, key=lambda t: t[0]):
        cx0, cy0 = max(0, x), max(0, y)
        if cx0 - x >= im.width or cy0 - y >= im.height or x >= W or y >= H:
            continue
        crop = im.crop((cx0 - x, cy0 - y, min(im.width, W - x), min(im.height, H - y)))
        base.alpha_composite(crop, (cx0, cy0))
        a_ = np.asarray(crop)[..., 3] > 0
        occ[cy0:cy0 + a_.shape[0], cx0:cx0 + a_.shape[1]] |= a_
    sc.occ = occ
    return base


# The dusk split grade (prototype for the engine; STANDARD 12): what the light reaches goes warm, what it doesn't goes violet,
# instead of one flat amber multiply that yellows everything alike. L is the unlit pixel's luminance (0-1).
DUSK_LIT = np.array([242, 178, 124], np.float32) / 255
DUSK_SHADE = np.array([132, 116, 172], np.float32) / 255


def dusk_split(a, lo=.14, hi=.56):
    L = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    t = np.clip((L - lo) / (hi - lo), 0, 1)
    t = t * t * (3 - 2 * t)
    return a * (DUSK_SHADE * (1 - t) + DUSK_LIT * t)


def light(sc, base, mode, after=None):
    a = np.asarray(base.convert('RGB')).astype(np.float32) / 255
    if mode == 'dusk':
        out = dusk_split(a)
    else:
        out = a * light_map(sc, mode, SW, SH)
    if mode == 'night':
        out = out + moon_wash((a * 255).astype(np.uint8))
    if mode == 'rain':
        # a grey-blue haze, thicker toward the far (top) edge and the woods: the distance goes soft in the rain
        ys = np.arange(SH, dtype=np.float32)[:, None, None]
        k = .10 + .22 * np.clip(1 - ys / 700, 0, 1)
        out = out * (1 - k) + np.array([.44, .48, .56], np.float32) * k
    img = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    if after:
        after(img)
    return img


# ---------------------------------------------------------------- the variants
def leaf_trees():
    return [(OAK[0], OAK[1], 140, 200), (1990, 840, 120, 190), (1010, 1400, 120, 190)] + \
           [(x, y, 110, 180) for (k, x, y, s, d, h) in trees() if k == 'russet' and not d][:3]


def variant(sc, ground, mode, t=0.0):
    global _GROUND
    _GROUND = ground
    import fx2x as F
    base = unlit(sc, ground.img)
    if mode in ('day', 'dusk', 'dusk_flat'):
        F.falling_leaves(base, leaf_trees(), n=40 if mode == 'day' else 22, t=t)
    if mode == 'rain':
        F.rain(base, ground.L == 4, t=t)

    def after(img):
        if mode.startswith('dusk'):
            F.fireflies(img, POND_FIREFLIES, n=38, t=t)
        if mode == 'night':
            F.eyes(img, EYES)
            F.moon_water(img, ground.L == 4, ground.wdist, ground.waterline, occ=getattr(sc, 'occ', None))
    return light(sc, base, mode, after)


def main(out, fast=False):
    os.makedirs(out, exist_ok=True)
    g = build_ground()
    day = build_new(False)
    scatter_decals(day, g)
    night = build_new(True)
    night.decals = day.decals
    night.items += [it for it in day.items if it[4] == 'reeds']
    res = {}
    for mode, sc in [('day', day), ('dusk', day), ('dusk_flat', day), ('rain', day), ('night', night)]:
        res[mode] = variant(sc, g, mode)
        res[mode].convert('RGB').save(os.path.join(out, f'NEW_{mode}.png'))
    import today2x
    T = today2x.build_today(g)
    for mode in ('day', 'night'):
        im = today2x.variant(T, g, mode)
        im.convert('RGB').save(os.path.join(out, f'TODAY_{mode}.png'))
        res['today_' + mode] = im
    return g, day, night, res


if __name__ == '__main__':
    out = sys.argv[1]
    if '--ground' in sys.argv:
        os.makedirs(out, exist_ok=True)
        Image.fromarray(build_ground().img).save(os.path.join(out, 'ground.png'))
        sys.exit(0)
    main(out)
