"""pc2x: the postcard kit, for scenes at the game's real 2x scale in W0's approved style (STANDARD 12).

A postcard is 2560 x 1536 art px (40 x 24 paces: two desktop screens across and two down), like W0's sample. This module
adds what the valley's set pieces need on top of W0's kit (ground2x, nature2x, house2x, crops2x, props2x, fx2x):

- the land's height: cliff faces of stacked stone blocks, each block lit from the top left, with strata, a ragged grass
  lip hanging over the top, moss and drips, a soft shadow and fallen boulders at the foot, and caves;
- water that moves: waterfalls down a face (streaks, a white edge, foam and spray where they land), flow streaks on
  rivers, rings where fish rise;
- each biome's own ground (a palette moved onto W0's ground, so its texture is kept): ash, birch litter, peat, cobbles;
- mist banks, chimney smoke, light shafts;
- the light: golden hour, dusk, evening with lamps, an overcast marsh, a hazy vista; and the moving things (leaves,
  fireflies, wisps).
Nothing is stamped: every block, tree, critter and building takes its own seed from where it stands.
"""
import os, sys, math, copy
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wk import RAMPS, hx, vnoise, hash2, poisson, soft_ellipse, poly, Sprite
import ground2x as G

TILE = 64
PW, PH = 40 * TILE, 24 * TILE

for k, v in {
    'cliff': ['#120f14', '#272029', '#3a3139', '#51464a', '#6c5f5c', '#8c7d72'],      # the valley's stone: grey-brown, violet in shade
    'cliffw': ['#0e1216', '#1c242a', '#2c363a', '#3e4a4a', '#56625e', '#727e74'],     # wet gorge stone
    'birchbark': ['#1a1816', '#3a3632', '#7e7a70', '#b2aea2', '#d4d0c4', '#ece8dc'],
    'birchleaf': ['#2a2410', '#5a4e20', '#8e7c30', '#b49c44', '#d2ba62', '#e8d690'],
    'char': ['#080606', '#141010', '#201a18', '#2c2422', '#3a3230', '#4e4440'],
    'ember': ['#2a0a04', '#6a1a06', '#b03a0a', '#e8681a', '#ffa040', '#ffe0a0'],
    'cobble': ['#1c1818', '#36302e', '#4c4440', '#625852', '#7c7068', '#9a8c80'],
    'feather': ['#060608', '#0e0e12', '#18181e', '#24242c', '#363642', '#50505e'],
    'fur': ['#1a120c', '#3e2c1e', '#6a5038', '#8e7050', '#b0926c', '#ccb08a'],
    'deer': ['#1a0e08', '#46281a', '#744628', '#9a6236', '#bc824c', '#d4a26a'],
    'apple': ['#1c0606', '#4a0e0c', '#7e1a14', '#a8281c', '#c8442a', '#e07a4a'],
    'willow': ['#0e140c', '#1e2a18', '#2e3e22', '#40542c', '#587038', '#748c48'],
    'heron': ['#141618', '#2c3034', '#4a5056', '#6e767c', '#9aa2a6', '#c4cacc'],
    'bone': ['#121214', '#2a2a2c', '#4c4c4a', '#686662', '#807e76', '#98948a'],
    'linen': ['#18161a', '#3a3838', '#6a6660', '#928c80', '#b4ac9c', '#d4cab6'],
    'canvas': ['#1a1410', '#3a2e22', '#6a5640', '#94805e', '#b8a47e', '#d6c6a2'],
}.items():
    RAMPS[k] = [hx(c) for c in v]


# ---------------------------------------------------------------- small helpers
def seg_dist(x, y, pts):
    d = np.full(np.shape(x), 1e9)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        vx, vy = x1 - x0, y1 - y0
        L2 = vx * vx + vy * vy or 1
        t = np.clip(((x - x0) * vx + (y - y0) * vy) / L2, 0, 1)
        d = np.minimum(d, np.hypot(x - (x0 + t * vx), y - (y0 + t * vy)))
    return d


def ell_f(x, y, cx, cy, rx, ry):
    return (1 - np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)) * min(rx, ry)


def poly_f(x, y, pts, soft=14):
    """a signed field for a polygon: + inside (up to `soft` px), - outside"""
    inside = poly(x, y, pts)
    d_in = nd.distance_transform_edt(inside)
    d_out = nd.distance_transform_edt(~inside)
    return np.where(inside, np.minimum(d_in, soft), -np.minimum(d_out, soft))


def smooth_noise(W, H, cell, seed):
    return vnoise(W, H, cell, seed, wrap=False)


# ---------------------------------------------------------------- the biome's ground: W0's texture, its own palette
def remap(img, mask, src, dst):
    """move a region's colours from one ramp onto another, keeping every mark: an affine colour map fitted from the
    source ramp's six steps to the target's"""
    S = np.array([list(c) + [1] for c in src], np.float32)
    D = np.array(dst, np.float32)
    M, *_ = np.linalg.lstsq(S, D, rcond=None)
    a = img[mask].astype(np.float32)
    out = np.concatenate([a, np.ones((len(a), 1), np.float32)], 1) @ M
    img[mask] = np.clip(out, 0, 255).astype(np.uint8)


BIOME_GRASS = {
    'farm': ['#2a3a1c', '#4a6a2c', '#587a34', '#5c7e36', '#62843a', '#86a04e'],      # the home valley: warmer, greener
    'marsh': ['#141c1a', '#2a3a32', '#34463a', '#384a3e', '#3e5042', '#5a6c56'],     # peat and sedge, teal-grey
    'ash': ['#141214', '#2e2a2a', '#3a3634', '#403a38', '#48423e', '#5e5650'],       # burnt ground
    'town': ['#24301c', '#425a2c', '#4e6834', '#526c36', '#567038', '#748646'],
    'gorge': ['#18221c', '#30442e', '#3c5434', '#405836', '#465e3a', '#647a4c'],     # wet, mossy
    'lake': ['#1e2a1c', '#3a5030', '#465e36', '#4a6238', '#50683c', '#6c8248'],
    'vista': ['#26341e', '#46602e', '#527036', '#567438', '#5c7a3c', '#7e9450'],
}
BIOME_GRASS = {k: [hx(c) for c in v] for k, v in BIOME_GRASS.items()}


# ---------------------------------------------------------------- the land's height: stone faces
def cliffs(img, level, face_px=104, mat='cliff', seed=0, lip_from=None):
    """draw a stone face under every drop (face_px per level), on the lower ground just south of the edge. The face is
    stacked blocks in courses (each course 18-30 px, each block 26-80 px), every block lit on its top and left rows and
    dark on its bottom and right; joints dark; a ragged grass lip hangs over the top; moss and wet drips run down; the
    foot is dark with a soft shadow below. Returns the face mask and its depth (rows from the top edge)."""
    H, W = level.shape
    R = np.array(RAMPS[mat], np.float32)
    face = np.zeros((H, W), np.int16)
    up = np.zeros((H, W), np.int16)
    for k in range(1, face_px * 4 + 1):
        sh = np.full((H, W), -99, np.int16)
        sh[k:] = level[:-k]
        drop = sh - level
        new = (drop > 0) & (face == 0) & (k <= face_px * np.maximum(drop, 1))
        face[new] = k
        up[new] = drop[new]
    f = face > 0
    total = (face_px * np.maximum(up, 1)).astype(np.float32)
    rel = np.where(f, face / np.maximum(total, 1), 0)
    ys, xs = np.mgrid[0:H, 0:W]
    rng = np.random.RandomState(seed)
    # natural rock: irregular facets (a Voronoi of seeds stretched sideways), each a plane lit or turned from the light,
    # a lit top edge and a dark crack round it; bigger slabs high up, broken smaller toward the foot; ledges every so often
    from scipy.spatial import cKDTree
    fy, fx = np.where(f)
    out_st = np.zeros((H, W), np.int8)
    if len(fx):
        sx, sy = 1.0, 2.4                                   # columns: facets taller than wide, as weathered rock splits
        pts = []
        for gy in range(int(fy.min()) - 80, int(fy.max()) + 80, 52):
            for gx in range(-40, W + 40, 30):
                pts.append((gx + rng.rand() * 30, gy + rng.rand() * 52))
        pts = np.array(pts)
        tree = cKDTree(pts / [sx, sy])
        q = np.stack([fx / sx, fy / sy], 1)
        d2, idx = tree.query(q, k=2)
        own = idx[:, 0]
        edge = (d2[:, 1] - d2[:, 0]) < 1.2                    # the crack between two facets
        # only the cracks on a facet's shaded side (right and below) go dark; on its lit side the seam is a highlight
        nb = idx[:, 1]
        right_or_below = (pts[nb, 0] > pts[own, 0]) | (pts[nb, 1] > pts[own, 1])
        nrm = hash2(own, np.zeros_like(own), seed + 21)       # each facet's turn to the light
        relf = rel[fy, fx]
        base = np.where(relf < .12, 4, np.where(relf < .5, 3, np.where(relf < .85, 2, 1))).astype(np.int8)
        stf = base + np.where(nrm > .7, 1, np.where(nrm < .3, -1, 0))
        # the top of each facet catches the light: pixels whose upper neighbour belongs to another facet
        upq = np.stack([fx / sx, (fy - 2) / sy], 1)
        _, upi = tree.query(upq)
        top = (upi != own)
        stf = np.where(top & ~edge, np.minimum(stf + 1, 5), stf)
        stf = np.where(edge & right_or_below, np.maximum(stf - 2, 0), np.where(edge, np.minimum(stf + 1, 5), stf))
        out_st[fy, fx] = np.clip(stf, 0, 5)
    # ledges: a lit band with its shadow under it, every 60-90 px down a tall face
    brk = smooth_noise(W, H, 60, seed + 13) > .42
    lp = (face + 10 * np.sin(xs * .011 + seed)) % 118
    led = f & (lp > 4) & (lp < 9) & (rel > .2) & (rel < .85) & brk
    out_st[led] = np.minimum(out_st[led] + 2, 5)
    under_led = f & (lp >= 9) & (lp < 13) & (rel > .2) & (rel < .85) & brk
    out_st[under_led] = np.maximum(out_st[under_led] - 2, 0)
    col = R[np.clip(out_st, 0, 5)]
    img[f] = col[f]
    st = out_st
    # moss on the facets' upper surfaces high on the face, grass on the ledges, wet stains running down
    mossn = smooth_noise(W, H, 40, seed + 7)
    moss = f & (rel < .5) & (mossn > .58) & (st >= 3)
    MR = np.array(RAMPS['moss'], np.float32)
    img[moss] = MR[np.clip(st[moss], 0, 5)]
    ledg = led & (smooth_noise(W, H, 30, seed + 12) > .45)
    img[ledg] = MR[4]
    stain = f & (smooth_noise(W, 1, 1, 0).T[0:1] if False else f) & (hash2(xs // 4, np.zeros_like(xs), seed + 9) > .9) & (rel > .08)
    img[stain] = (img[stain] * .8).astype(np.uint8)
    # the top edge: a ragged grass lip hanging over the face, its underside dark
    lipk = (5 + 6 * smooth_noise(W, H, 9, seed + 10) + 3 * hash2(xs // 2, np.zeros_like(xs), seed + 11)).astype(np.int16)
    src = img[np.clip(ys - face, 0, H - 1), xs]
    lip = f & (face <= lipk)
    img[lip] = (src[lip].astype(np.float32) * .92).astype(np.uint8)
    under = f & (face > lipk) & (face <= lipk + 3)
    img[under] = (R[0] * .5 + img[under] * .5).astype(np.uint8)
    # the rim: the last row of high ground lit
    below = np.zeros_like(f); below[:-1] = f[1:]
    rim = below & ~f
    img[rim] = np.clip(img[rim].astype(np.float32) * 1.25 + 10, 0, 255).astype(np.uint8)
    # the foot: dark line, soft shadow onto the ground below
    foot = np.zeros_like(f); foot[1:] = f[:-1]
    foot &= ~f
    img[foot] = R[0]
    sh = np.zeros((H, W), np.float32)
    for k in range(1, 22):
        s2 = np.zeros_like(f); s2[k:] = foot[:-k]
        sh = np.maximum(sh, s2 * (1 - k / 22))
    sh *= ~f
    img[:] = (img * (1 - .42 * sh[..., None])).astype(np.uint8)
    # side ends of a face: where the high ground ends to the left or right, a lit or dark vertical edge
    for dx, k in ((1, 1.18), (-1, .7)):
        e = f & ~np.roll(f, dx, axis=1)
        img[e] = np.clip(img[e].astype(np.float32) * k, 0, 255).astype(np.uint8)
    return f, face, rel


def boulders(sc, face_mask, n, seed, mat='cliff', region=None):
    """fallen stone at the foot of a face, in families"""
    H, W = face_mask.shape
    foot = np.zeros_like(face_mask); foot[1:] = face_mask[:-1]
    foot &= ~face_mask
    ys, xs = np.where(foot)
    if not len(xs):
        return
    rng = np.random.RandomState(seed)
    for i in range(n):
        j = rng.randint(len(xs))
        x, y = xs[j], ys[j] + 6 + rng.randint(18)
        if region is not None and not region(x, y):
            continue
        for k in range(1 + rng.randint(3)):
            S = stone_sprite(int(hash2(x + k * 7, y, seed) * 1e6), big=(k == 0), mat=mat)
            sc.add(S, (S.w, S.h, S.w // 2, S.h - 4), x + (k * 22 - 18) * (1 if k % 2 else -1), y + k * 6, 'rock')


def stone_sprite(seed, big=True, mat='cliff'):
    rng = np.random.RandomState(seed % (2 ** 31))
    rx = (16 + 16 * rng.rand()) if big else (7 + 7 * rng.rand())
    ry = rx * (.6 + .15 * rng.rand())
    W_, H_ = int(rx * 2 + 6), int(ry * 2.3 + 8)
    S = Sprite(W_, H_)
    x, y = S.grid()
    cx, cy = W_ / 2, H_ - ry - 4
    # a faceted lump: an ellipse cut by two planes
    m = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
    m &= (y - cy) > -(ry * .85) + (x - cx) * (.3 * (rng.rand() - .5))
    nx, ny = (x - cx) / rx, (y - cy) / ry
    b = -.5 * nx - .8 * ny
    st = np.where(b > .5, 4, np.where(b > .05, 3, np.where(b > -.45, 2, 1)))
    st = np.where((ny < -.35) & m, 4, st)
    S.put(m, mat, st)
    if rng.rand() < .5:
        mm = m & (ny < -.2) & (hash2(x.astype(int) // 3, y.astype(int) // 3, seed % 999) > .4)
        S.put(mm, 'moss', np.where(ny < -.5, 4, 3))
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(W_ + 8, 14, (W_ + 8) / 2, 7, rx * 1.05, 5, a=.45), -4 + 6, H_ - 9))
    return S


def cave(img, x, y, w, h, seed=0):
    """a cave mouth cut into a face: a dark arch with a lit stone rim above and a shadowed sill"""
    H, W = img.shape[:2]
    ys, xs = np.mgrid[0:H, 0:W]
    arch = (((xs - x) / (w / 2)) ** 2 + ((ys - (y - h * .45)) / (h * .62)) ** 2 < 1) & (ys < y)
    rim = (((xs - x) / (w / 2 + 6)) ** 2 + ((ys - (y - h * .45)) / (h * .62 + 6)) ** 2 < 1) & (ys < y) & ~arch
    img[rim] = np.clip(img[rim].astype(np.float32) * 1.2 + 8, 0, 255).astype(np.uint8)
    img[arch] = (8, 7, 9)
    inner = arch & (ys > y - h * .3)
    img[inner & (hash2(xs // 2, ys // 2, seed) > .85)] = (20, 18, 20)


# ---------------------------------------------------------------- water that moves
def waterfall(img, x0, x1, ytop, ybot, seed=0, t=0.0, width_wobble=6):
    """white water down a face between x0 and x1: streaks of four tones moving down, a bright edge on the lit side,
    a darker core, foam boiling where it lands. Returns the foam's centre and size for the spray."""
    H, W = img.shape[:2]
    ys, xs = np.mgrid[0:H, 0:W]
    wob = width_wobble * np.sin(ys * .05 + seed) + 3 * np.sin(ys * .17)
    L = x0 + wob * .5
    Rr = x1 + wob * .5 + (ys - ytop) * .04
    m = (xs >= L) & (xs <= Rr) & (ys >= ytop) & (ys <= ybot)
    cols = np.array([(46, 72, 84), (92, 128, 136), (156, 186, 188), (214, 230, 228), (240, 248, 246)], np.float32)
    u = (xs - L) / np.maximum(Rr - L, 1)
    stream = hash2(np.floor(xs / 3).astype(np.int64), np.zeros_like(xs), seed)
    ph = (ys * (.06 + .05 * stream) - t * 9 + stream * 40)
    v = .5 + .5 * np.sin(ph) * (.6 + .4 * stream)
    idx = np.clip((v * 3.2 + (u < .18) * 1.3 - (np.abs(u - .55) < .2) * .6).astype(int), 0, 4)
    img[m] = cols[idx[m]]
    edge = m & ((xs - L) < 2.5)
    img[edge] = cols[4]
    rgt = m & ((Rr - xs) < 2)
    img[rgt] = cols[1]
    return ((x0 + x1) / 2, ybot, (x1 - x0) * .9)


def foam(img, cx, cy, rw, seed=0, t=0.0):
    H, W = img.shape[:2]
    rng = np.random.RandomState(seed)
    for k in range(int(rw * 1.6)):
        a = rng.rand() * 2 * math.pi
        r = rng.rand() ** .6
        x = cx + math.cos(a) * rw * r * 1.1
        y = cy + 6 + math.sin(a) * rw * .32 * r
        rr = 3 + rng.rand() * 7 * (1 - r * .6)
        yy, xx = np.ogrid[max(0, int(y - rr)):min(H, int(y + rr) + 1), max(0, int(x - rr)):min(W, int(x + rr) + 1)]
        m = ((xx - x) ** 2 + ((yy - y) * 1.4) ** 2) <= rr * rr
        sub = img[max(0, int(y - rr)):min(H, int(y + rr) + 1), max(0, int(x - rr)):min(W, int(x + rr) + 1)]
        sub[m] = (232, 242, 240) if rng.rand() < .7 else (186, 210, 210)


def flow_streaks(img, water, direction=(1.0, 0.0), seed=0, density=.0035, t=0.0, mask=None):
    """short pale streaks along the current"""
    H, W = img.shape[:2]
    rng = np.random.RandomState(seed)
    ys, xs = np.where(water if mask is None else (water & mask))
    if not len(xs):
        return
    n = int(len(xs) * density)
    dx, dy = direction
    for i in range(n):
        j = rng.randint(len(xs))
        x, y = xs[j], ys[j]
        ln = 6 + rng.randint(16)
        c = (150, 184, 186) if rng.rand() < .6 else (112, 148, 156)
        for d in range(ln):
            xx, yy = int(x + dx * (d + t * 20)), int(y + dy * (d + t * 20))
            if 0 <= xx < W and 0 <= yy < H and water[yy, xx]:
                img[yy, xx] = c


def ripple_ring(img, cx, cy, r, col=(150, 180, 186)):
    H, W = img.shape[:2]
    for a in np.linspace(0, 2 * math.pi, int(r * 5)):
        if math.sin(a * 3) > -.4:
            x, y = int(cx + math.cos(a) * r), int(cy + math.sin(a) * r * .42)
            if 0 <= x < W and 0 <= y < H:
                img[y, x] = col


# ---------------------------------------------------------------- the soft layers: mist, smoke, shafts, glow
def mist_layer(W, H, regions, seed=0, t=0.0):
    """mist banks: soft, slow noise, thick in their cores, never a uniform veil. regions: (mask or None, colour, alpha)"""
    out = np.zeros((H, W, 4), np.float32)
    for i, (mask, col, a) in enumerate(regions):
        n = .6 * smooth_noise(W, H, 260, seed + i) + .4 * smooth_noise(W, H, 90, seed + 10 + i)
        n = np.roll(n, int(t * 30), axis=1)
        al = np.clip((n - .42) * 2.4, 0, 1) * a
        if mask is not None:
            al *= nd.gaussian_filter(mask.astype(np.float32), 24)
        out[..., :3] = out[..., :3] * (1 - al[..., None]) + np.array(col, np.float32) * al[..., None]
        out[..., 3] = 1 - (1 - out[..., 3]) * (1 - al)
    return out


def smoke(W, H, x, y, n=9, seed=0, t=0.0, col=(150, 146, 150), rise=320, drift=140):
    """chimney smoke: puffs rising and leaning with the wind, growing and fading"""
    out = np.zeros((H, W, 4), np.float32)
    rng = np.random.RandomState(seed)
    for k in range(n):
        f = ((k + t) / n)
        px, py = x + drift * f ** 1.3 + (rng.rand() - .5) * 10, y - rise * f
        r = 8 + 34 * f
        a = .55 * (1 - f) ** 1.2
        yy, xx = np.ogrid[0:H, 0:W]
        g = np.exp(-(((xx - px) / r) ** 2 + ((yy - py) / (r * .8)) ** 2))
        al = g * a
        out[..., :3] = out[..., :3] * (1 - al[..., None]) + np.array(col, np.float32) * al[..., None]
        out[..., 3] = 1 - (1 - out[..., 3]) * (1 - al)
    return out


def shafts(W, H, specs):
    """light shafts from the top left: (x, y at the top, width, length, strength)"""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    acc = np.zeros((H, W), np.float32)
    for (x0, y0, w, ln, a) in specs:
        u = (xs - x0) * .42 + (ys - y0) * .91
        v = (xs - x0) * .91 - (ys - y0) * .42
        band = np.exp(-(v / w) ** 2) * np.clip(u / 120, 0, 1) * np.clip(1 - u / ln, 0, 1)
        acc += band * a * (.75 + .25 * np.sin(v / (w * .3)))
    return acc


def over(base, layer):
    """composite a float RGBA layer (0-255 colours, 0-1 alpha) over an RGB float image (0-1)"""
    a = layer[..., 3:4]
    return base * (1 - a) + layer[..., :3] / 255 * a


# ---------------------------------------------------------------- composing a postcard (as W0's, at any size)
class Card:
    def __init__(self, W=PW, H=PH):
        self.W, self.H = W, H
        import w0
        self.sc = w0.Scene()
        self.glows = []
        self.lamps = []        # (x, y, radius, strength, colour) light pools at dusk and in the evening

    def add(self, S, meta, x, y, name, sort=None):
        return self.sc.add(S, meta, x, y, name, sort)

    def add_img(self, im, x, y, ax, ay, name, sort=None):
        self.sc.add_img(im, x, y, ax, ay, name, sort)

    def compose(self, ground_img):
        W, H, sc = self.W, self.H, self.sc
        base = Image.fromarray(ground_img).convert('RGBA')

        def paste(im, x, y):
            cx0, cy0 = max(0, x), max(0, y)
            if cx0 - x >= im.width or cy0 - y >= im.height or x >= W or y >= H:
                return None
            crop = im.crop((cx0 - x, cy0 - y, min(im.width, W - x), min(im.height, H - y)))
            base.alpha_composite(crop, (cx0, cy0))
            return crop, cx0, cy0
        for (x, y, im) in sc.decals:
            paste(im, x, y)
        for (x, y, im) in sc.shadows:
            paste(im, x, y)
        occ = np.zeros((H, W), bool)
        for (sy, x, y, im, name) in sorted(sc.items, key=lambda t: t[0]):
            r = paste(im, x, y)
            if r:
                crop, cx0, cy0 = r
                a_ = np.asarray(crop)[..., 3] > 0
                occ[cy0:cy0 + a_.shape[0], cx0:cx0 + a_.shape[1]] |= a_
        self.occ = occ
        return np.asarray(base.convert('RGB')).astype(np.float32) / 255


# ---------------------------------------------------------------- the light
def split_grade(a, lit, shade, lo=.12, hi=.58):
    L = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    t = np.clip((L - lo) / (hi - lo), 0, 1)
    t = t * t * (3 - 2 * t)
    return a * (np.array(shade, np.float32) / 255 * (1 - t) + np.array(lit, np.float32) / 255 * t)


def golden(a):
    """golden hour: the light low and warm from the top left, the shade cool violet, a warm bloom in the light's corner"""
    out = split_grade(a, (268, 214, 150), (150, 128, 178), .1, .55)
    H, W = a.shape[:2]
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot(xs / W, ys / H * .8)
    bloom = np.clip(1 - d / .9, 0, 1) ** 2
    out = out * (1 + .22 * bloom[..., None]) + np.array([.10, .06, .0]) * bloom[..., None]
    return out


def dusk(a):
    import w0
    return w0.dusk_split(a)


def light_pools(out, lamps, H, W):
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    acc = np.zeros((H, W, 3), np.float32)
    for (x, y, r, s, col) in lamps:
        u = np.sqrt(((xs - x) / r) ** 2 + ((ys - y) / (r * .7)) ** 2)
        f = np.clip(1 - u, 0, 1) ** 1.8 * s
        acc += f[..., None] * (np.array(col, np.float32) / 255)
    return acc


def glow_points(H, W, pts):
    """small lights: (x, y, colour, strength, radius) -> additive RGB"""
    acc = np.zeros((H, W, 3), np.float32)
    for (x, y, col, a, r) in pts:
        x0, x1, y0, y1 = max(0, int(x - r * 3)), min(W, int(x + r * 3) + 1), max(0, int(y - r * 3)), min(H, int(y + r * 3) + 1)
        if x0 >= x1 or y0 >= y1:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        d2 = ((xx - x) ** 2 + (yy - y) ** 2) / (r * r)
        f = np.exp(-d2) * a + np.exp(-d2 * 12) * a * 1.5
        acc[y0:y1, x0:x1] += f[..., None] * (np.array(col, np.float32) / 255)
    return acc


def to_img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def dusk2(a, expo=1.42):
    """dusk as STANDARD 12.4 has it (the split grade), brighter than night, and what no light reaches loses its colour
    toward a cool grey (STANDARD 9), so the unlit grass is not left a saturated green"""
    import w0
    out = w0.dusk_split(np.clip(a * expo, 0, 1))
    L = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    t = np.clip((L - .1) / .45, 0, 1)
    g = (.299 * out[..., 0] + .587 * out[..., 1] + .114 * out[..., 2])[..., None]
    k = .38 * (1 - t)
    sky = np.array([.05, .03, .06], np.float32)          # the sky's last warmth still in the air
    out = out * (1 - k) + g * np.array([.9, .88, 1.08], np.float32) * k + sky
    # greens no lamp reaches go cool and grey (never mustard): the dusk takes the green first
    green = np.clip((a[..., 1:2] - a[..., 0:1]) * 8, 0, 1) * (1 - t)
    g2 = (.299 * out[..., 0] + .587 * out[..., 1] + .114 * out[..., 2])[..., None]
    return out * (1 - .55 * green) + g2 * np.array([.78, .9, 1.06], np.float32) * .55 * green


def stones(img, mask, seed=0, cell=(24, 18), ramp='cobble', worn=None, gap=1.3, contrast=1.0):
    """irregular laid stones (cobbles, flags): a Voronoi of jittered seeds, each stone its own size, tone and slight dome
    lit from the top left, dark joints only where the stone's edge turns from the light, moss and weeds in the joints by a
    slow field, the odd stone sunk or gone; `worn` (a 0-1 field) lightens and flattens where feet go"""
    from scipy.spatial import cKDTree
    H, W = mask.shape
    rng = np.random.RandomState(seed)
    ys, xs = np.where(mask)
    if not len(xs):
        return
    cw, ch = cell
    pts = []
    for gy in range(int(ys.min()) - ch, int(ys.max()) + ch, ch):
        for gx in range(int(xs.min()) - cw, int(xs.max()) + cw, cw):
            if rng.rand() < .28:
                continue                       # a dropped seed: its neighbours grow into one bigger stone
            pts.append((gx + rng.rand() * cw * .9, gy + rng.rand() * ch * .9))
    pts = np.array(pts)
    tree = cKDTree(pts)
    d2, idx = tree.query(np.stack([xs, ys], 1), k=2)
    own = idx[:, 0]
    rel = d2[:, 0] / np.maximum(d2[:, 0] + d2[:, 1], 1e-3) * 2         # 0 at the stone's middle, 1 at its edge
    dx, dy = (xs - pts[own, 0]) / cw, (ys - pts[own, 1]) / ch
    lit = -(dx * .5 + dy * .8)
    tone = hash2(own, np.zeros_like(own), seed + 1)
    R = np.array(RAMPS[ramp], np.float32)
    st = 3 + np.where(lit > .18, 1, np.where(lit < -.2, -1, 0)) + np.where(tone > .8, 1, np.where(tone < .18, -1, 0))
    edge = (d2[:, 1] - d2[:, 0]) < gap
    shade_side = (pts[idx[:, 1], 0] > pts[own, 0]) | (pts[idx[:, 1], 1] > pts[own, 1])
    st = np.where(edge & shade_side, 0, np.where(edge, np.maximum(st - 1, 1), st))
    col = R[np.clip(st, 0, 5)]
    if contrast < 1:                                                    # a calmer floor: tones pulled toward the base
        col = col * contrast + np.where(edge[:, None], R[2], R[3]) * (1 - contrast)
    if worn is not None:
        w = worn[ys, xs][:, None]
        col = col * (1 - .25 * w) + R[4] * .25 * w
    nz = smooth_noise(W, H, 90, seed + 3)[ys, xs]
    weed = edge & (nz > .6)
    col[weed] = np.array((70, 88, 44), np.float32)
    gone = hash2(own, np.ones_like(own), seed + 4) < .015
    col[gone & ~edge] = np.array((74, 60, 46), np.float32)
    img[ys, xs] = np.clip(col, 0, 255).astype(np.uint8)
