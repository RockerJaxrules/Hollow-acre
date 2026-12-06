"""ground2x: the 2x ground for W0: world textures, the edges between them, tilled soil tiles and decals by world position.

How the game draws ground today (engine.js groundPixels): 192 px textures sampled in world space, one per layer, blended
along irregular edges between paces. At 2x the same scheme holds with 384 px textures (`tex2_<layer>`), and this module
draws the edges the 2x way:
- grass stands a little higher than bare ground: on a dirt or path square below grass the bank's face shows (a few rows
  of dark earth under a lit grass lip with blades hanging over it); above it, blades poke up into the dirt;
- the pond is lower again: its north bank shows a clay face, a pale wavy line where it meets the water and a dark band
  of the bank's reflection; its south shore laps the grass lip; the water is darker where it is deep;
- tilled soil is dug in (a shaded top wall, a lit crumb rim at the foot), furrowed with a lit crest and a shaded trough,
  clods on the crests; watered soil is darker, cooler and catches a little sheen on its crests;
- every distinct mark (a tuft, a flower, a pebble, a leaf drift, a lily pad) is a decal placed by world position, never
  baked into a texture (LESSONS "Ground tiles": anything once per tile marks the repeat).
The textures themselves are quiet: big soft zones one step apart and small in-tone marks spaced by a Poisson disc.
"""
import math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from wk import RAMPS, vnoise, poisson, hash2, Sprite, ellipse, ell_normal, bright, step_of, poly, LIGHT

TEX = 384          # a 2x world texture: twice the game's 192
TILE = 64          # one pace at 2x


def rampa(name):
    return np.array(RAMPS[name], np.uint8)


# Ground palettes: close tones (a ground is quieter than what stands on it, so the sprites pop). Index meanings:
# 0 deep (edge shadows only), 1 mark, 2 dark zone, 3 base, 4 light zone, 5 lit tip.
GPAL = {
    'grass':  ['#22321e', '#3f582c', '#4b6633', '#4d6835', '#506b37', '#6c8042'],
    'dirt':   ['#2c1c14', '#6c4a2e', '#845e3b', '#8a643f', '#906942', '#a27a4e'],
    'path':   ['#3a2619', '#7c5c38', '#93704a', '#98754c', '#9e7a50', '#b08c5e'],
    'forest': ['#1a140e', '#2c2218', '#33281c', '#3a2e20', '#413424', '#4c3e2a'],
    'water':  ['#0a1820', '#10283a', '#163442', '#1c3e4c', '#28545e', '#7ea4a0'],
}
GPAL = {k: np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in v], np.uint8) for k, v in GPAL.items()}


def _mark(D, x, y, shape, val, W=TEX):
    for (dx, dy) in shape:
        D[(y + dy) % W, (x + dx) % W] = val


# small in-tone marks (2x): grass blades in twos and threes, crumbs, lying flakes; no lone pixels
BLADES = [[(0, 0), (0, 1), (2, 0), (2, 1), (1, 2), (1, 3)],                    # a 'v' of two blades meeting at the root
          [(0, 0), (0, 1), (2, 1), (2, 2), (4, 0), (4, 1), (1, 2), (3, 2), (2, 3)],
          [(0, 1), (1, 0), (1, 1), (2, 2), (3, 1), (3, 2)]]
CRUMBS = [[(0, 0), (1, 0), (0, 1), (1, 1)], [(0, 0), (1, 0), (2, 0), (1, 1)], [(0, 0), (1, 0), (2, 1), (1, 1), (3, 1)]]


def tex_marks(kind, seed, r=10, p=.8):
    """the periodic part of a 2x world texture (384 px, wraps): only small in-tone marks on a flat base (-1 = no mark).
    The big zones come from the world-position zone field, so the 384 px repeat has nothing large to show."""
    M = np.full((TEX, TEX), -1, np.int8)
    rng = np.random.RandomState(seed)
    for (px_, py_) in poisson(TEX, TEX, r, seed=seed + 7, wrap=True):
        if rng.rand() > p:
            continue
        x, y = int(px_), int(py_)
        if kind == 'grass':
            _mark(M, x, y, BLADES[int(rng.rand() * 3)], 1)
            if rng.rand() < .18:
                _mark(M, x + 1, y - 2, [(0, 0), (0, 1)], 5)
        elif kind == 'water':
            ln = int(4 + rng.rand() * 8)
            _mark(M, x, y, [(d, 0) for d in range(ln)], 4)
        else:
            sh = CRUMBS[int(rng.rand() * 3)]
            if rng.rand() < .6:
                _mark(M, x, y, sh, 1)
            else:
                _mark(M, x, y, sh, 5)
                _mark(M, x, y + 1, [(0, 1), (1, 1)], 1)
    return M


def zone_field(W, H, seed):
    """world-position zones: 2 = a darker zone, 3 = base, 4 = a lighter zone; lobed borders from smooth noise, wide and faint"""
    f = .6 * vnoise(W, H, 180, seed, wrap=False) + .3 * vnoise(W, H, 60, seed + 1, wrap=False) + .1 * vnoise(W, H, 20, seed + 2, wrap=False)
    f = (f - f.min()) / (f.max() - f.min())
    z = np.full((H, W), 3, np.int8)
    z[f < .34] = 2
    z[f > .64] = 4
    return z


# ---------------------------------------------------------------- tilled soil tiles (64 x 64), by neighbour and wetness
_RIDGES = None


def _ridges():
    global _RIDGES
    if _RIDGES is None:
        rng = np.random.RandomState(13)
        y, out = -40.0, []
        while y < 4000:
            out.append(y)
            y += 17 + rng.rand() * 8
        _RIDGES = np.array(out)
    return _RIDGES


def _ridge_line(k, wx):
    """ridge k's crest row along world x: its own wobble (amplitude, wavelength, phase), out of step with its neighbours"""
    YR = _ridges()
    a1, a2 = 1.0 + 1.8 * hash2(k, 1, 21), .6 + .9 * hash2(k, 2, 22)
    L1, L2 = 70 + 60 * hash2(k, 3, 23), 29 + 14 * hash2(k, 4, 24)
    p1, p2 = 6.28 * hash2(k, 5, 25), 6.28 * hash2(k, 6, 26)
    return YR[k] + a1 * np.sin(wx * 2 * math.pi / L1 + p1) + a2 * np.sin(wx * 2 * math.pi / L2 + p2)


def furrow_steps(wy, wx):
    """the furrows' steps at world rows wy and world columns wx (so every square joins its neighbours on every side): ridges
    at varied spacing, each with its own wobble and phase, the crest broken now and then (a clod sits at each break)"""
    YR = _ridges()
    wy, wx = np.asarray(wy, float), np.asarray(wx, float)
    k0 = np.clip(np.searchsorted(YR, wy, side='right') - 1, 1, len(YR) - 3)
    best_k, best_line = np.zeros(wy.shape, int), np.full(wy.shape, -1e9)
    for dk in (-1, 0, 1):
        k = k0 + dk
        line = _ridge_line(k, wx)
        take = (line <= wy) & (line > best_line)
        best_k = np.where(take, k, best_k)
        best_line = np.where(take, line, best_line)
    ph = wy - best_line
    st = np.where(ph < 2, 4, np.where(ph < 6, 3, np.where(ph < 10, 2, 3)))
    st = np.where((ph >= 10) & (ph < 11.5), 2, st)
    brk = np.sin(wx * (.031 + .02 * hash2(best_k, 7, 27)) + 6.28 * hash2(best_k, 8, 28)) > .82
    st = np.where((ph < 2) & brk, 3, st)
    return st.astype(np.int8)


def soil_tile(n, s, e, w, wet, tx=0, ty=0, steps=False):
    """n,s,e,w: whether that neighbour is tilled. tx,ty: the tile's world position (only for the clods' hash). The furrows'
    wobble is periodic in the tile, so ridges run on across tilled neighbours."""
    name = 'wet' if wet else 'soil'
    R = rampa(name)
    T = TILE
    ys, xs = np.mgrid[0:T, 0:T]
    # ridges at world rows: their spacing varies (17-25 px) from one to the next and runs on across every square; the wobble
    # along a ridge is periodic in a square (so squares side by side join) with its size set by the row
    YR = _ridges()
    st = furrow_steps(ty * T + ys, tx * T + xs)
    rng = np.random.RandomState(int(hash2(tx, ty, 9) * 1e6))
    # clods on the crests: lumps of two sizes lit top left, a shade under them, kept off the square's edges
    crest_rows = [int(r - ty * T) for r in YR if 3 <= r - ty * T < T - 6] * 2
    for kk in range(16):
        if not crest_rows:
            break
        cy = crest_rows[int(rng.rand() * len(crest_rows))] - 1 + int(rng.rand() * 2)
        cx = int(4 + rng.rand() * (T - 10))
        big = rng.rand() < .4
        shape = [(0, 0, 4), (1, 0, 4), (2, 0, 3), (0, 1, 3), (1, 1, 3), (2, 1, 2), (1, 2, 2), (2, 2, 1)] if not big else \
            [(1, 0, 4), (2, 0, 4), (0, 1, 4), (1, 1, 4), (2, 1, 3), (3, 1, 3), (0, 2, 3), (1, 2, 3), (2, 2, 2), (3, 2, 2), (1, 3, 1), (2, 3, 1)]
        for (dx, dy, v) in shape:
            if 0 <= cy + dy < T and 0 <= cx + dx < T:
                st[cy + dy, cx + dx] = v
    if wet:
        # a little sheen on the crests: short lit runs, the highlight step, a few per tile
        for k in range(5):
            cx, cy = int(4 + rng.rand() * (T - 12)), int(rng.rand() * T)
            cy = int(cy - ((cy + 2 * math.sin(cx * 2 * math.pi / T)) % (T / 3)))
            for d in range(3 + int(rng.rand() * 3)):
                if 3 <= cy % T < T - 3:
                    st[cy % T, cx + d] = 5
    # dug in: the edges toward untilled ground
    edge = np.zeros((T, T), bool)
    def wob(a, k):
        a = np.asarray(a, float)
        return (1.3 * np.sin(a * .083 + k) + .9 * np.sin(a * .197 + 2 * k) + .5 * np.sin(a * .41 + 3 * k) + .3).round().astype(int)
    wx_, wy_ = tx * T + xs, ty * T + ys
    if not n:
        d = ys - (2 + wob(wx_, 1))
        st = np.where(d < 0, -1, st)
        st = np.where((d >= 0) & (d < 4), 1, st)
        st = np.where((d >= 4) & (d < 6), 2, st)
    if not s:
        d = (T - 1 - ys) - (2 + wob(wx_, 2))
        st = np.where(d < 0, -1, st)
        st = np.where((d >= 0) & (d < 2), 5 if not wet else 4, st)
        st = np.where((d >= 2) & (d < 3), 4, st)
    if not w:
        d = xs - (2 + wob(wy_, 3))
        st = np.where(d < 0, -1, np.where((d >= 0) & (d < 3) & (st >= 0), np.minimum(st, 2), st))
        st = np.where((d >= 0) & (d < 1) & (st >= 0), 1, st)
    if not e:
        d = (T - 1 - xs) - (2 + wob(wy_, 4))
        st = np.where(d < 0, -1, np.where((d >= 0) & (d < 2) & (st >= 0), np.maximum(st, 4), st))
    out = np.zeros((T, T, 4), np.uint8)
    m = st >= 0
    out[m, :3] = R[np.clip(st[m], 0, 5)]
    out[m, 3] = 255
    return (out, st) if steps else out


# ---------------------------------------------------------------- decals: small sprites placed by world position
# a raised clump: darker root and shaded side, its lit side and tips lighter than the ground under it (#546832)
RAMPS['gtuft'] = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in ['#1e301c', '#30472c', '#405a30', '#526e38', '#64803e', '#7c9244']]


def tuft(kind=0, seed=0):
    """a filled grass clump (LESSONS ground: filled clumps read as grass, thin V tufts as speckle): a solid body of blades
    with a spiky top of blade tips, lit on its upper left, shaded on its right, a dark root row"""
    w, h = [(18, 12), (24, 15), (13, 9), (12, 17)][kind % 4]      # four shapes: middling, wide, small, tall
    S = Sprite(w + 2, h + 2)
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    cx, base = (w + 2) / 2, h
    m = np.zeros((S.h, S.w), bool)
    # the body: a low dome
    m |= ((x - cx) / (w / 2)) ** 2 + ((y - base) / (h * .55)) ** 2 <= 1
    # the blades over it: 7-12 tips, taller in the middle, leaning out
    nbl = [9, 12, 7, 8][kind % 4]
    for i in range(nbl):
        t = (i + .5) / nbl
        bx = 1 + t * w + (rng.rand() - .5) * 1.2
        top = base - h * (.6 + .4 * math.sin(t * math.pi)) - rng.rand() * 2
        lean = (t - .5) * 4 + (rng.rand() - .5) * 1.5
        for yy in range(int(top), base + 1):
            k = (yy - top) / max(1, base - top)
            xx = bx + lean * (1 - k)
            hw = .45 + k * 1.1
            m |= (np.abs(x - xx) <= hw) & (np.abs(y - yy - .5) <= .5)
    st = np.where(x < cx - w * .15, 5, 4)
    st = np.where(x > cx + w * .2, 3, st)
    st = np.where((y > base - h * .35) & (st >= 4), 3, st)
    st = np.where(y >= base - 1, 1, np.where(y >= base - 2, 2, st))
    S.put(m, 'gtuft', st)
    S.melt(2)
    return S


def flower(kind=0):
    """a wildflower clump: a leafy grass clump with a spray of five to seven small star heads on stems rising out of it
    (old-cream yarrow or dusty purple asters), heads at different heights so no three make a paw print"""
    S = tuft(0, seed=9 + kind)
    T = Sprite(S.w + 6, S.h + 14)
    T.mat[14:, 3:3 + S.w] = -1
    for m_ in S.mats:
        T.mid(m_)
    sub = S.mat >= 0
    T.mat[14:14 + S.h, 3:3 + S.w][sub] = np.array([T.mid(S.mats[v]) for v in S.mat[sub]])
    T.st[14:14 + S.h, 3:3 + S.w][sub] = S.st[sub]
    rng = np.random.RandomState(kind + 5)
    heads = [(5, 4), (9, 1), (13, 6), (17, 3), (8, 9), (15, 10), (11, 5)][:6 if kind else 7]
    for (hx_, hy_) in heads:
        hx_ += int(rng.rand() * 2)
        for yy in range(hy_ + 2, 18):
            T.px(hx_, yy, 'gtuft', 2, lock=False)
        mat = 'root' if kind == 0 else 'turnip'
        for (dx, dy, s_) in [(0, -1, 5), (-1, 0, 4), (0, 0, 5), (1, 0, 4), (0, 1, 3)]:
            T.px(hx_ + dx, hy_ + dy, mat, s_)
        if kind == 1:
            T.px(hx_, hy_, 'straw', 5)
    return T


def leaf_decal(kind=0, mat='russet', size=1):
    """a fallen leaf lying flat: a 5-7 px oval with a point, lit on its upper side, a dark midrib"""
    k = [.55, 1.0, 1.35][size]
    S = Sprite(int(11 * k) + 3, int(8 * k) + 3)
    x, y = S.grid()
    cx, cy = S.w / 2, S.h / 2
    a = [-.4, .3, .9, -1.0][kind % 4]
    m = ellipse(x, y, cx, cy, 4.4 * k, 2.6 * k, rot=a)
    # a pointed tip: the leaf narrows to one end
    m &= ~(((x - cx) * math.cos(a) + (y - cy) * math.sin(a) > 2.2 * k) & (np.abs(-(x - cx) * math.sin(a) + (y - cy) * math.cos(a)) > 1.2 * k))
    S.put(m, mat, np.where((y - cy) * math.cos(a) - (x - cx) * math.sin(a) < 0, 3, 2))
    e = m & ~nd.binary_erosion(m)
    S.st[e] = 1
    return S


def pebble(kind=0):
    """a two-tone pebble lit top left, on its own small shadow"""
    w, h = [(6, 4), (8, 5), (5, 3)][kind % 3]
    S = Sprite(w + 1, h + 1)
    x, y = S.grid()
    m = ellipse(x, y, w / 2, h / 2, w / 2, h / 2)
    S.put(m, 'stone', np.where((x - w / 2) + (y - h / 2) * 1.4 < 0, 4, 2))
    e = m & ~nd.binary_erosion(m)
    S.st[e & (y > h / 2)] = 1
    return S


def lily(kind=0):
    """a lily pad: a flat round leaf with its notch, lit rim on the top left, darker toward the water"""
    r = [5.5, 7, 4.5][kind % 3]
    S = Sprite(int(2 * r + 3), int(1.4 * r + 3))
    x, y = S.grid()
    cx, cy = S.w / 2, S.h / 2
    m = ellipse(x, y, cx, cy, r, r * .62)
    notch = (np.abs(np.arctan2(y - cy, x - cx) - (0.6 + kind)) < .28) & ((x - cx) ** 2 + (y - cy) ** 2 > 1)
    m &= ~notch
    S.put(m, 'olive', np.where((x - cx) + (y - cy) * 1.5 < -r * .4, 4, 3))
    e = m & ~nd.binary_erosion(m)
    S.st[e] = np.where((y < cy)[e] & ((x - cx) < r * .3)[e], 4, 1)
    return S


def reeds(seed=0):
    """a clump of reeds and two cattails at the water's edge"""
    S = Sprite(20, 34)
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    for i in range(6):
        bx = 3 + i * 2.6 + rng.rand()
        top = 4 + rng.rand() * 12
        lean = (rng.rand() - .5) * 4
        for yy in range(int(top), 33):
            k = (yy - top) / (33 - top)
            xx = bx + lean * (1 - k) ** 2
            S.put((np.abs(x - xx) <= .6 + .5 * k) & (np.abs(y - yy - .5) <= .5), 'olive', 4 if i % 2 == 0 else 3)
    for (cx, top) in [(7.5, 3), (13, 8)]:
        S.put(ellipse(x, y, cx, top + 4, 1.6, 3.6), 'bark', np.where(x < cx, 4, 2))
        S.put((np.abs(x - cx) < .6) & (y > top - 3) & (y < top), 'olive', 2)
    S.st[(y > 30) & S.alpha()] = 1
    S.outline(lit_step=2)
    return S


def mushrooms(seed=0):
    """two pale toadstools by the roots, big enough to read at play scale: a domed cap 12-15 px across, lit top left, a dark
    gill line under it, a pale stalk"""
    S = Sprite(30, 24)
    x, y = S.grid()
    for (cx, cy, r, hgt, lean) in [(10, 9, 7.5, 12, -1), (21, 14, 6.0, 8, 1)]:
        st_ = (np.abs(x - cx - lean * (y - cy) / hgt) <= 2.2) & (y >= cy) & (y < cy + hgt)
        S.put(st_, 'root', np.where(x < cx - .5, 5, np.where(x > cx + 1, 3, 4)))
        cap = ellipse(x, y, cx, cy, r, r * .62) & (y <= cy + 1)
        n, _ = ell_normal(x, y, cx - 1.5, cy - 2, r, r * .75)
        S.put(cap, 'clay', np.clip(step_of(bright(n) + .3), 3, 5))
        S.put(cap & (y > cy), 'clay', 1)
    S.melt(2)
    S.outline()
    return S


# ---------------------------------------------------------------- the scene's ground
class Ground:
    """layers as continuous fields over the scene (art px); a pixel takes the highest layer whose field is > 0"""

    def __init__(self, W, H, layers, tilled, wet, seed=5, drift=None):
        self.dfield = drift
        self.W, self.H = W, H
        ys, xs = np.mgrid[0:H, 0:W]
        self.xs, self.ys = xs, ys
        wob = vnoise(W, H, 24, seed, wrap=False) - .5
        wob2 = vnoise(W, H, 8, seed + 1, wrap=False) - .5
        self.L = np.zeros((H, W), np.int8)     # 0 grass, 1 forest floor, 2 dirt, 3 path, 4 water
        self.F = {}
        for i, (name, fn, amp) in enumerate(layers):
            f = fn(xs + .5, ys + .5) + amp * (wob * 1.0 + wob2 * .35)
            self.F[name] = f
            self.L[f > 0] = {'forest': 1, 'dirt': 2, 'path': 3, 'water': 4}[name]
        self.tilled, self.wet = tilled, wet

    def render(self):
        W, H, L = self.W, self.H, self.L
        marks = {'grass': tex_marks('grass', 1, 10, .5), 'dirt': tex_marks('dirt', 2, 12, .8),
                 'path': tex_marks('path', 3, 15, .5), 'forest': tex_marks('forest', 6, 8, .9),
                 'water': tex_marks('water', 4, 30, .5)}
        self.marks = marks
        img = np.zeros((H, W, 3), np.uint8)
        ST = np.zeros((H, W), np.int8)
        ty, tx_ = self.ys % TEX, self.xs % TEX
        zones = zone_field(W, H, 11)
        self.drift = .65 * vnoise(W, H, 150, 77, wrap=False) + .35 * vnoise(W, H, 46, 78, wrap=False)
        dryf = vnoise(W, H, 220, 41, wrap=False)
        for code, name in [(0, 'grass'), (1, 'forest'), (2, 'dirt'), (3, 'path'), (4, 'water')]:
            m = L == code
            st = zones.copy() if name != 'water' else np.full((H, W), 3, np.int8)
            mk = marks[name][ty, tx_]
            if name == 'grass':
                mk = np.full_like(mk, -1)          # the grass's marks are the world-position strokes below
            st = np.where(mk >= 0, np.where(mk == 1, np.minimum(st - 1, 2) if name != 'grass' else 1, mk), st)
            img[m] = GPAL[name][st[m]]
            if name == 'grass':
                img[m & (st == 1)] = (70, 96, 48)
                img[m & (st == 5)] = (86, 112, 58)
                dry = m & (st == 4) & (dryf > .5)
                img[dry] = (84, 104, 56)
            ST[m] = st[m]
        self.img, self.ST = img, ST
        self._strokes()
        self._edges()
        self._water_depth()
        self._soil()
        return self.img

    def _strokes(self):
        """a quiet layer of short blade strokes over the open grass, 2-4 px tall and one tone off the base, placed by
        world position (a loose Poisson disc), their density following the drift field: thick in a drift's core, thinning
        at its rim, none in the bare stretches"""
        H, W = self.L.shape
        f = self.dfield if self.dfield is not None else self.drift
        dark, lit = (70, 92, 46), (88, 112, 58)
        rng = np.random.RandomState(29)
        for (x, y) in poisson(W, H, 5.5, seed=31, dens=lambda x, y: min(1, max(0, (f[int(y), int(x)] - .38) * 3.0)) ** 1.3):
            xi, yi = int(x), int(y)
            if self.L[yi, xi] != 0:
                continue
            h = 2 + int(rng.rand() * 3)
            lean = rng.choice([-1, 0, 0, 1])
            for k in range(h):
                xx, yy = xi + (lean if k == h - 1 else 0), yi - k
                if 0 <= xx < W and 0 <= yy < H and self.L[yy, xx] == 0:
                    self.img[yy, xx] = lit if (k == h - 1 and rng.rand() < .35) else dark

    def _put(self, m, ramp, st):
        R = rampa(ramp)
        st = np.broadcast_to(st, m.shape)
        self.img[m] = R[np.clip(st[m], 0, 5)]

    def _edges(self):
        L, H, W = self.L, self.H, self.W
        grass = (L == 0)
        low = (L == 2) | (L == 3)       # bare ground: lower than the grass
        rng = np.random.RandomState(3)
        # the bank face under a grass edge: dark earth rows right under the lip, its height wobbling 3-6 px
        bank_h = (4.5 + 1.5 * np.sin(self.xs * .13) + np.sin(self.xs * .41)).round().astype(int)
        face = np.zeros((H, W), bool)
        dist_up = np.full((H, W), 99, np.int16)
        g = grass.copy()
        for k in range(1, 8):
            sh = np.zeros_like(g); sh[k:] = g[:-k]
            dist_up = np.where(sh & (dist_up == 99), k, dist_up)
        for code, ramp in [(2, 'dirt'), (3, 'path')]:
            m = (L == code) & (dist_up <= bank_h)
            self.img[m & (dist_up <= 2)] = GPAL['dirt'][0]
            self.img[m & (dist_up > 2)] = rampa('dirt')[2]
            face |= m
        # the grass lip: the last grass row over a bank, lit; blades hanging over the face
        below = np.zeros_like(grass); below[:-1] = low[1:]
        lip = grass & below
        self.img[lip] = GPAL['grass'][5]
        ys, xs = np.where(lip)
        for i in range(0, len(xs), 1):
            if hash2(xs[i], ys[i], 1) < .22:
                ln = 2 + int(hash2(xs[i], ys[i], 2) * 4)
                for d in range(1, ln + 1):
                    yy = ys[i] + d
                    for dx in ([0, 1] if d < ln - 1 else [0]):
                        if yy < H and xs[i] + dx < W and low[yy, xs[i] + dx]:
                            self.img[yy, xs[i] + dx] = GPAL['grass'][4 if d < 2 else 2]
        # the top edge of grass (bare ground above it): blades poke up into the dirt, each with a shadow pixel right of it
        above = np.zeros_like(grass); above[1:] = low[:-1]
        top = grass & above
        ys, xs = np.where(top)
        for i in range(len(xs)):
            if hash2(xs[i], ys[i], 4) < .28:
                ln = 2 + int(hash2(xs[i], ys[i], 5) * 3)
                for d in range(1, ln + 1):
                    yy = ys[i] - d
                    if yy >= 0 and low[yy, xs[i]]:
                        self.img[yy, xs[i]] = GPAL['grass'][5 if d == ln else 3]
                        if xs[i] + 1 < W and low[yy, xs[i] + 1] and d < ln:
                            self.img[yy, xs[i] + 1] = GPAL['dirt'][0]
        # side edges: a 1 px dark seam on the bare side
        for sgn in (1, -1):
            nb = np.roll(grass, sgn, axis=1)
            seam = low & nb & ~face
            self.img[seam] = rampa('dirt')[2]
        # the woods' floor meets the grass: a ragged dark band, no rim (LESSONS: a rim reads as a hole)
        fo = L == 1
        nbf = nd.binary_dilation(fo, iterations=3) & grass
        self.img[nbf] = GPAL['grass'][1]
        self.img[nd.binary_dilation(fo, iterations=1) & grass] = GPAL['grass'][0]

    def _water_depth(self):
        L, H, W = self.L, self.H, self.W
        water = L == 4
        land = ~water
        dist = nd.distance_transform_edt(water)
        R = rampa('water')
        # depth: shallow near the shore, deep in the middle, in smooth bands with a gentle wobble (no blobs)
        wob = (5 * np.sin(self.xs * .031 + self.ys * .011) + 3 * np.sin(self.ys * .07 + 1)).astype(float)
        P = GPAL['water']
        mid = water & (dist > 22 + wob)
        deep = water & (dist > 58 + wob)
        rip = water & (self.ST == 4)
        self.img[water & ~mid] = P[3]
        self.img[mid & ~deep] = P[2]
        self.img[deep] = P[1]
        self.img[rip & ~mid] = P[4]
        self.img[rip & mid & ~deep] = P[3]
        self.img[rip & deep] = P[2]
        # north bank (land above water): a clay face, the waterline's pale wavy line, the bank's dark reflection
        up = np.full((H, W), 99, np.int16)
        for k in range(1, 26):
            sh = np.zeros_like(land); sh[k:] = land[:-k]
            up = np.where(sh & (up == 99), k, up)
        face_h = (12 + 2.5 * np.sin(self.xs * .045) + 1.2 * np.sin(self.xs * .13 + 2)).round().astype(int)
        cf = water & (up <= face_h)
        self._put(cf & (up <= 2), 'clay', 3)
        self._put(cf & (up > 2) & (up <= face_h - 2), 'clay', 2)
        self._put(cf & (up > face_h - 2), 'clay', 1)
        wl = water & (up == face_h + 1)
        self.waterline = wl
        self.img[wl] = GPAL['water'][4]
        self.img[wl & (np.sin(self.xs * .21) + np.sin(self.xs * .07) > .4)] = GPAL['water'][5]
        refl = water & (up > face_h + 1) & (up <= face_h + 9 + (2 * np.sin(self.xs * .3)).round().astype(int))
        self.img[refl] = GPAL['water'][0]
        refl2 = water & (up > face_h + 9) & (up <= face_h + 14) & ~refl
        self.img[refl2] = GPAL['water'][1]
        # the grass lip over the north face (lit, with a dark line under it)
        lipn = land & (np.roll(water, -1, axis=0)) & (self.L == 0)
        self.img[lipn] = GPAL['grass'][5]
        # south shore (water above land): the land's lip laps the water; a dark band, then a lit foam line at the water
        dn = np.full((H, W), 99, np.int16)
        for k in range(1, 6):
            sh = np.zeros_like(land); sh[:-k] = land[k:]
            dn = np.where(sh & (dn == 99), k, dn)
        self.img[water & (dn == 1)] = GPAL['water'][4]
        self.img[water & (dn >= 2) & (dn <= 3) & (up > 30)] = GPAL['water'][2]
        # east and west shores: a thin clay face and a lit edge
        for sgn in (1, -1):
            nb = np.roll(land, sgn, axis=1) & water & (up > face_h) & (dn > 1)
            self._put(nb, 'clay', 2)
            nb2 = np.roll(np.roll(land, sgn, axis=1), sgn, axis=1) & water & ~nb & (up > face_h) & (dn > 1)
            self.img[nb2] = GPAL['water'][4]
        landlip = land & (self.L == 0) & (np.roll(water, 1, axis=0) | np.roll(water, 1, axis=1) | np.roll(water, -1, axis=1))
        self.img[landlip & ~lipn] = GPAL['grass'][1]
        # glints gathered in a few wind lanes (short pale dashes, varied length and lean), on open water only
        rng = np.random.RandomState(8)
        ys_, xs_ = np.where(water & (dist > 16))
        if len(xs_):
            x_lo, x_hi, y_lo, y_hi = xs_.min(), xs_.max(), ys_.min(), ys_.max()
            for lane in range(5):
                ly = y_lo + (lane + .5) / 5 * (y_hi - y_lo) + (rng.rand() - .5) * 20
                lean = (rng.rand() - .5) * .12
                for k in range(9):
                    gx = int(x_lo + rng.rand() * (x_hi - x_lo))
                    gy = int(ly + (gx - x_lo) * lean + (rng.rand() - .5) * 8)
                    ln = 3 + int(rng.rand() * 6)
                    for d in range(ln):
                        if 0 <= gy < H and 0 <= gx + d < W and water[gy, gx + d] and dist[gy, gx + d] > 12:
                            self.img[gy, gx + d] = GPAL['water'][5] if d < ln - 1 else GPAL['water'][4]
        # the near (south and east) shore: a lit line at the water's edge, broken where the reeds stand
        near = water & ((dn <= 2) | np.roll(land, -1, axis=1) | np.roll(land, -2, axis=1)) & (up > face_h + 14)
        self.img[near] = GPAL['water'][4]
        self.img[near & (np.sin(self.xs * .3 + self.ys * .2) > .55)] = GPAL['water'][5]
        self.water, self.wdist = water, dist

    def _soil(self):
        WR = rampa('wet')
        for (i, j) in self.tilled:
            nb = lambda di, dj: (i + di, j + dj) in self.tilled
            t, st = soil_tile(nb(0, -1), nb(0, 1), nb(1, 0), nb(-1, 0), (i, j) in self.wet, i, j, steps=True)
            x0, y0 = i * TILE, j * TILE
            a = t[..., 3] > 0
            img = t[..., :3].copy()
            if (i, j) not in self.wet:
                # a ragged band where the water soaked across from a watered neighbour (left or right), 3-14 px deep
                ys, xs = np.mgrid[0:TILE, 0:TILE]
                wy = (y0 + ys).astype(float)
                depth = 8 + 4 * np.sin(wy * .19 + i) + 2.5 * np.sin(wy * .53 + 2) + 1.5 * np.sin(wy * 1.3)
                soak = np.zeros((TILE, TILE), bool)
                if (i - 1, j) in self.wet:
                    soak |= xs < depth
                if (i + 1, j) in self.wet:
                    soak |= (TILE - 1 - xs) < depth
                if (i, j - 1) in self.wet:
                    soak |= ys < depth
                soak &= a
                img[soak] = WR[np.clip(st[soak], 0, 5)]
            self.img[y0:y0 + TILE, x0:x0 + TILE][a] = img[a]
            self.L[y0:y0 + TILE, x0:x0 + TILE][a] = 5
