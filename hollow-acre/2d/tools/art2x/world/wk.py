"""wk: the world kit for Hollow Acre's 2x world art (W0 and the rollout after it).

Code-drawn pixel art in the pixel-artist method (tools/px/METHOD.md): every material is one hand-picked 6-step ramp
(outline, deep, shadow, base, light, highlight; shadows lean violet, lights lean warm yellow), shapes are placed by hand,
each part is lit as a volume from the one light (STANDARD.md section 5: top left, a little in front) and stepped into its
ramp, small islands are melted into their neighbours, and one dark outline goes round the whole object.

A Sprite holds a material index and a ramp step per pixel, so the clean-up and the outline work on the drawing, not on
colours. Nothing here adds noise to a pixel: every texture is a shape (a leaf, a board, a stone), placed by hand or by a
hashed position.
"""
import math
import numpy as np
from PIL import Image
from scipy import ndimage as nd

# ---------------------------------------------------------------- colour
def hx(s):
    s = s.lstrip('#')
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def lum(c):
    return .299 * c[0] + .587 * c[1] + .114 * c[2]


# The one light (STANDARD 5): x right, y down the picture, z toward the viewer.
LIGHT = np.array([-0.45, -0.62, 0.64])
LIGHT = LIGHT / np.linalg.norm(LIGHT)
TH = (0.08, 0.40, 0.80, 0.95)          # deep | shadow | base | light | highlight


def step_of(b):
    """brightness against the light -> ramp step 1..5 (deep, shadow, base, light, highlight)"""
    b = np.asarray(b)
    return (1 + (b >= TH[0]) + (b >= TH[1]) + (b >= TH[2]) + (b >= TH[3])).astype(np.int8)


# Every material's ramp: outline, deep, shadow, base, light, highlight. Hand-picked, hue-shifted (shadows toward violet,
# lights toward warm yellow), dark autumn: brick red, ochre, moss and olive, bruised denim, oxblood, chestnut.
RAMPS = {
    # ground
    'grass':   ['#141c12', '#24301c', '#34442a', '#46582e', '#5e6c34', '#7c8040'],
    'grass2':  ['#141c12', '#24301c', '#34442a', '#4e5e30', '#687236', '#868642'],   # a sunnier tone for zones
    'dirt':    ['#1c100e', '#341f18', '#4e3020', '#68442a', '#835a36', '#9e7448'],
    'path':    ['#1c100e', '#3a2419', '#573823', '#74502f', '#8e683e', '#a8824e'],
    'soil':    ['#140a0a', '#2a1612', '#3e2219', '#543020', '#6c422a', '#865838'],
    'wet':     ['#0e0808', '#1e1012', '#2c1818', '#3a2220', '#4c2e28', '#6e5048'],
    'water':   ['#081018', '#0e1e2a', '#16303c', '#204450', '#30606a', '#7ea4a0'],
    'clay':    ['#120a10', '#26141c', '#3a2026', '#52302e', '#6c4234', '#86583e'],
    # nature
    'russet':  ['#1c0a0c', '#3c1216', '#64201c', '#8a3420', '#a24a22', '#ad6430'],   # the lightest leaf under 70% value (moonlight)
    'olive':   ['#0e140c', '#1c2614', '#2e3a1a', '#44501e', '#5e6824', '#7e8030'],
    'pine':    ['#0a1412', '#14261e', '#1e3a2a', '#2c5236', '#426a40', '#66884c'],
    'bark':    ['#140a08', '#28160f', '#3e2418', '#563422', '#704830', '#8a6040'],
    'bushred': ['#1a080e', '#360e18', '#58181e', '#782422', '#903624', '#a65429'],
    'berry':   ['#1c0810', '#4a1020', '#8a1e2c', '#c43438', '#e8604a', '#f8a888'],
    'stone':   ['#121016', '#26222c', '#3c3640', '#565058', '#776e70', '#a09486'],
    'copper':  ['#200c08', '#4c1e10', '#7c3416', '#b05a22', '#d8883a', '#f6c47a'],
    'moss':    ['#0e1208', '#1a220e', '#283414', '#36441a', '#4a5620', '#626a28'],
    # wood and buildings
    'wood':    ['#160e0c', '#2c1e18', '#433024', '#5c4432', '#786044', '#967c58'],
    'fence':   ['#0e0806', '#22140e', '#352217', '#4a3121', '#6a4b32', '#a27e56'],   # weathered rails, a step darker than wood
    'paint':   ['#1a120c', '#36261a', '#54402a', '#705634', '#8c6e40', '#a8884e'],   # faded ochre siding
    'roof':    ['#120c0e', '#22161a', '#34222a', '#46302e', '#5c4034', '#76563e'],   # old cedar shingles
    'door':    ['#0a120e', '#142420', '#1e3a2e', '#2a4e3a', '#3c6448', '#58805a'],
    'glass':   ['#080a12', '#10141e', '#1a202c', '#262e3c', '#3a4658', '#7e98a8'],
    'brick':   ['#160a0a', '#2c1410', '#441e18', '#5c2a1e', '#763a26', '#925032'],
    'iron':    ['#0c0c10', '#1c1c22', '#2e2c34', '#423e46', '#5c5860', '#8e8a8c'],
    'rope':    ['#1a120c', '#36281a', '#54402a', '#6e5636', '#8c7046', '#a88a58'],
    'cloth':   ['#140a0a', '#2a1414', '#3e1e1c', '#5a2c24', '#76402e', '#94583a'],
    'curtain': ['#120a10', '#261420', '#3a1e2a', '#502a32', '#6a3a3c', '#865048'],
    # crops
    'leaf':    ['#0c160c', '#1a3214', '#2c521c', '#427026', '#66982f', '#a4ca5a'],
    'turnip':  ['#160a16', '#2e1230', '#4a1c46', '#6c2a5c', '#9a4a74', '#c47c92'],
    'root':    ['#1a1612', '#3a3028', '#625444', '#8e7c64', '#b8a684', '#dcd0ac'],
    'pumpkin': ['#1c0a06', '#4c1a08', '#8a3a0e', '#c45a14', '#e8802a', '#f8b048'],
    'pumpkg':  ['#0e140a', '#1e2a12', '#324018', '#4c5a20', '#68722a', '#8a8a38'],
    'straw':   ['#1a140a', '#3a2c14', '#5c4620', '#806230', '#a48242', '#c4a45a'],
}
RAMPS = {k: [hx(c) for c in v] for k, v in RAMPS.items()}


def ramp(name):
    return RAMPS[name]


def shifted_ramp(name, seed, hue=6.0, val=.06, sat=.08):
    """a per-thing copy of a ramp with a slight hue, saturation and value shift (one tree is never the same colour as the
    next), registered as '<name>#<seed>'; the steps keep their order and spacing"""
    import colorsys
    key = f'{name}#{seed}'
    if key in RAMPS:
        return key
    rng = np.random.RandomState(seed % (2 ** 31))
    dh, dv, ds = (rng.rand() - .5) * 2 * hue / 360, 1 + (rng.rand() - .5) * 2 * val, 1 + (rng.rand() - .5) * 2 * sat
    out = []
    for c in RAMPS[name]:
        h, s, v = colorsys.rgb_to_hsv(*[q / 255 for q in c])
        r, g, b = colorsys.hsv_to_rgb((h + dh) % 1, min(1, s * ds), min(1, v * dv))
        out.append((int(round(r * 255)), int(round(g * 255)), int(round(b * 255))))
    RAMPS[key] = out
    return key


# ---------------------------------------------------------------- smooth noise (only to shape zones and wobble edges)
def vnoise(w, h, cell, seed=0, wrap=True):
    """smooth value noise in 0..1 on a w x h grid, lattice spacing `cell`; wraps at w,h when wrap (w,h multiples of cell)"""
    rng = np.random.RandomState(seed)
    gw, gh = int(math.ceil(w / cell)), int(math.ceil(h / cell))
    g = rng.rand(gh + 1, gw + 1)
    if wrap:
        g[gh, :] = g[0, :]
        g[:, gw] = g[:, 0]
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    fx, fy = xs / cell, ys / cell
    ix, iy = np.floor(fx).astype(int), np.floor(fy).astype(int)
    tx, ty = fx - ix, fy - iy
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = g[iy, ix], g[iy, ix + 1]
    c, d = g[iy + 1, ix], g[iy + 1, ix + 1]
    return (a * (1 - tx) + b * tx) * (1 - ty) + (c * (1 - tx) + d * tx) * ty


def hash2(x, y, s=0):
    """a repeatable 0..1 hash of integer coordinates (world position)"""
    n = (np.int64(x) * 374761393 + np.int64(y) * 668265263 + np.int64(s) * 2147483647) & 0xffffffff
    n = (n ^ (n >> 13)) * 1274126177 & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffffff) / float(0xffffff)


def poisson(w, h, r, seed=0, k=24, dens=None, margin=0, wrap=False):
    """Poisson-disc points (min spacing r) over w x h; dens (callable x,y -> 0..1) thins them"""
    rng = np.random.RandomState(seed)
    pts = []
    cs = r / math.sqrt(2)
    gw, gh = int(w / cs) + 1, int(h / cs) + 1
    grid = -np.ones((gh, gw), int)
    for _ in range(int(w * h / (r * r) * 3)):
        x, y = rng.rand() * (w - 2 * margin) + margin, rng.rand() * (h - 2 * margin) + margin
        gx, gy = int(x / cs), int(y / cs)
        ok = True
        rng_j = range(gy - 2, gy + 3) if wrap else range(max(0, gy - 2), min(gh, gy + 3))
        rng_i = range(gx - 2, gx + 3) if wrap else range(max(0, gx - 2), min(gw, gx + 3))
        for j in rng_j:
            for i in rng_i:
                q = grid[j % gh, i % gw]
                if q < 0:
                    continue
                dx, dy = abs(pts[q][0] - x), abs(pts[q][1] - y)
                if wrap:
                    dx, dy = min(dx, w - dx), min(dy, h - dy)
                if dx * dx + dy * dy < r * r:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        if dens is not None and rng.rand() > dens(x, y):
            continue
        grid[gy, gx] = len(pts)
        pts.append((x, y))
    return pts


# ---------------------------------------------------------------- the sprite: material + step per pixel
class Sprite:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.mat = np.full((h, w), -1, np.int16)
        self.st = np.zeros((h, w), np.int8)
        self.mats = []
        self.over = []        # (rgba array, x, y): soft overlays drawn after (shadows under, glows on their own layer)
        self.under = []
        self.lock = np.zeros((h, w), bool)    # hand-placed pixels the clean-up must not touch

    def mid(self, name):
        if name not in self.mats:
            self.mats.append(name)
        return self.mats.index(name)

    def grid(self):
        ys, xs = np.mgrid[0:self.h, 0:self.w]
        return xs.astype(float) + .5, ys.astype(float) + .5

    def put(self, mask, mat, step, lock=False):
        m = self.mid(mat)
        mask = mask & (np.ones_like(mask) if True else mask)
        self.mat[mask] = m
        if np.ndim(step):
            self.st[mask] = np.asarray(step)[mask]
        else:
            self.st[mask] = step
        if lock:
            self.lock[mask] = True

    def px(self, x, y, mat, step, lock=True):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.mat[y, x] = self.mid(mat)
            self.st[y, x] = step
            if lock:
                self.lock[y, x] = True

    def alpha(self):
        return self.mat >= 0

    def is_mat(self, name):
        return self.mat == self.mid(name) if name in self.mats else np.zeros((self.h, self.w), bool)

    # -------- clean-up: melt islands smaller than n pixels into the step most common around them (same material)
    def melt(self, n=4, mats=None, passes=2):
        for _ in range(passes):
            changed = 0
            for mi, name in enumerate(self.mats):
                if mats and name not in mats:
                    continue
                M = self.mat == mi
                for s in range(6):
                    S = M & (self.st == s) & ~self.lock
                    if not S.any():
                        continue
                    lab, k = nd.label(S, structure=np.ones((3, 3)))
                    if k == 0:
                        continue
                    sizes = nd.sum(S, lab, range(1, k + 1))
                    for i, sz in enumerate(sizes):
                        if sz >= n:
                            continue
                        comp = lab == i + 1
                        ring = nd.binary_dilation(comp, structure=np.ones((3, 3))) & ~comp & M
                        if not ring.any():
                            continue
                        vals = self.st[ring]
                        best = np.bincount(vals, minlength=6).argmax()
                        if best != s:
                            self.st[comp] = best
                            changed += 1
            if not changed:
                break

    # -------- the outline: the edge of the silhouette in the darkest step of the material it touches
    def outline(self, lit_step=None, mats=None, only=None):
        A = self.alpha() if only is None else only
        out = np.zeros_like(A)
        edge = A & ~nd.binary_erosion(A, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]), border_value=0)
        if mats:
            keep = np.zeros_like(A)
            for m in mats:
                keep |= self.is_mat(m)
            edge &= keep
        st = np.zeros(A.shape, np.int8)
        if lit_step is not None:
            # an edge open only to the top or the left (the light's side) takes a lighter step
            up = np.zeros_like(A); up[1:] = A[:-1]
            lf = np.zeros_like(A); lf[:, 1:] = A[:, :-1]
            dn = np.zeros_like(A); dn[:-1] = A[1:]
            rt = np.zeros_like(A); rt[:, :-1] = A[:, 1:]
            lit = edge & dn & rt & (~up | ~lf)
            st[lit] = lit_step
        self.st[edge] = st[edge]
        return edge

    def contour(self, front, step=0, against=None):
        """an inner line where the front part overlaps something behind it: the front's edge pixels next to other opaque
        pixels (or only next to `against`)"""
        A = self.alpha()
        other = (A & ~front) if against is None else against
        nb = nd.binary_dilation(other, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
        e = front & nb & A
        self.st[e] = step
        return e

    # -------- to colours
    def rgba(self):
        out = np.zeros((self.h, self.w, 4), np.uint8)
        for mi, name in enumerate(self.mats):
            R = np.array(RAMPS[name], np.uint8)
            M = self.mat == mi
            out[M, :3] = R[np.clip(self.st[M], 0, 5)]
            out[M, 3] = 255
        return out

    def image(self, with_over=True):
        base = np.zeros((self.h, self.w, 4), np.uint8)
        im = Image.fromarray(base, 'RGBA')
        for a, x, y in self.under:
            im.alpha_composite(Image.fromarray(a, 'RGBA'), (x, y))
        im.alpha_composite(Image.fromarray(self.rgba(), 'RGBA'))
        if with_over:
            for a, x, y in self.over:
                im.alpha_composite(Image.fromarray(a, 'RGBA'), (x, y))
        return im


# ---------------------------------------------------------------- volumes (brightness against the light, -1..1)
def ell_normal(x, y, cx, cy, rx, ry):
    u, v = (x - cx) / rx, (y - cy) / ry
    r2 = u * u + v * v
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    n = np.stack([u, v, z], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    return n, r2 <= 1


def bright(n, amb=0.0, k=1.0):
    return (n @ LIGHT) * k + amb


def ellipse(x, y, cx, cy, rx, ry, rot=0.0):
    if rot:
        c, s = math.cos(rot), math.sin(rot)
        dx, dy = x - cx, y - cy
        u, v = dx * c + dy * s, -dx * s + dy * c
        return (u / rx) ** 2 + (v / ry) ** 2 <= 1
    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1


def poly(x, y, pts):
    """inside a polygon (even-odd), on pixel centres"""
    inside = np.zeros(x.shape, bool)
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        if y1 == y2:
            continue
        cond = ((y1 > y) != (y2 > y))
        xi = (x2 - x1) * (y - y1) / (y2 - y1 + 1e-12) + x1
        inside ^= cond & (x < xi)
    return inside


def soft_ellipse(w, h, cx, cy, rx, ry, rgb=(0x32, 0x21, 0x25), a=0.6, hard=0.7):
    """a soft contact shadow (#322125 at 60%, LPC): flat in the middle, eased off at the rim; 3 alpha levels, no gradient
    smear"""
    ys, xs = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xs + .5 - cx) / rx) ** 2 + ((ys + .5 - cy) / ry) ** 2)
    al = np.where(d <= hard, a, np.where(d <= (1 + hard) / 2, a * .66, np.where(d <= 1, a * .33, 0)))
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = rgb
    out[..., 3] = (al * 255).astype(np.uint8)
    return out


def save(img, path, scale=1):
    if scale != 1:
        img = img.resize((img.width * scale, img.height * scale), Image.NEAREST)
    img.save(path)
