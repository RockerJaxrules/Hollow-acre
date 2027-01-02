#!/usr/bin/env python3
"""rules.py: the shared art rules as code (SH_PARITY_PLAN.md §6 F3), so every generator finishes its art the same way.

Every function takes an RGBA image (H x W x 4 uint8 numpy array) and, where it needs one, a material-index map (H x W int;
-1 = no material) and returns a NEW array (the input is never changed).

    outline(img, mat=None, ramps=None, skin=())      1 px dark warm brown silhouette outline (#2e1a01), lightened on lit edges
    inner_lines(img, mat, ramps=None, parts=None, z=None, hard=())   lines where materials or parts overlap
    melt_clusters(img, min_size=3, mat=None, protect=None)            clusters under min_size melt into a neighbour
    drop_shadow(img, opacity=.32, ...)               a soft, semi-transparent ground shadow under the sprite (as Sun Haven's)
    LIGHT_DIR, LIGHT_2D, dome_light(mask), step_for(b), shade(mask, ramp)   the one key light, from the top left
    grade_night(img), grade_lantern(img, side), grade_wet(img)        the light grades: no halo rims, beads as 2-3 px clusters
    value_sep_check(img, mat, min_dv=.14, night=False)                touching materials kept apart in grey

Material ramps are the six-step lists of ramps.py (outline, deep, shadow, base, light, highlight); `ramps` maps a material
index to its ramp. The rules follow STANDARD.md §3-§5 and §9 and Sun Haven's measured look (sh_targets.json).
"""
import math
import numpy as np
from scipy import ndimage as ndi

OUTLINE = (0x2e, 0x1a, 0x01)          # Sun Haven's outline brown (the library's commonest edge colour), never black
LIGHT_DIR = (-0.45, -0.62, 0.64)      # STANDARD §5: one light, top left, slightly in front
LIGHT_2D = (LIGHT_DIR[0] / math.hypot(LIGHT_DIR[0], LIGHT_DIR[1]), LIGHT_DIR[1] / math.hypot(LIGHT_DIR[0], LIGHT_DIR[1]))
light_dir = LIGHT_DIR                 # (the name the plan uses)
STEP_EDGES = [(0.08, 1), (0.40, 2), (0.80, 3), (0.95, 4)]   # brightness -> ramp step (STANDARD §5): deep, shadow, base, light
MOON_BLUE = (112, 134, 190)           # night362.js: the moonlit grade's colour blend (Purkinje shift), at .86
LANTERN = [(0, (255, 206, 140)), (.13, (255, 172, 92)), (.38, (255, 140, 60)), (.7, (224, 108, 42)), (1, (188, 84, 32))]  # night362 NIGHT_LCOL

N4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
N8 = N4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


# ------------------------------------------------------------------------------------------------ helpers
def _shift(m, dy, dx, fill):
    out = np.full_like(m, fill)
    H, W = m.shape[:2]
    ys, yd = (slice(0, H - dy), slice(dy, H)) if dy >= 0 else (slice(-dy, H), slice(0, H + dy))
    xs, xd = (slice(0, W - dx), slice(dx, W)) if dx >= 0 else (slice(-dx, W), slice(0, W + dx))
    out[yd, xd] = m[ys, xs]
    return out


def opaque(img):
    return img[..., 3] >= 128


def ring(mask):
    """the mask's own edge: pixels with a 4-neighbour outside it (or outside the canvas)"""
    inner = mask.copy()
    for dy, dx in N4:
        inner &= _shift(mask, dy, dx, False)
    return mask & ~inner


def luma(rgb):
    rgb = np.asarray(rgb, float)
    return 0.3 * rgb[..., 0] + 0.59 * rgb[..., 1] + 0.11 * rgb[..., 2]


def _lab(rgb):
    c = np.asarray(rgb, float) / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def value(rgb):
    """CIE L*/100 of sRGB colours: the grey a moon grade leaves"""
    return _lab(rgb)[..., 0] / 100.0


def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


# ------------------------------------------------------------------------------------------------ the light
def dome_light(mask, height=None):
    """brightness 0..1 of a shape lit as one volume from the top left: the shape is raised into a dome (its distance to the
    edge), its normals dotted with LIGHT_DIR. Outside the mask: 0."""
    d = ndi.distance_transform_edt(mask).astype(float)
    if not mask.any():
        return d
    hmax = height or max(1.0, d.max())
    z = np.sqrt(np.clip(1 - (1 - np.clip(d / hmax, 0, 1)) ** 2, 0, 1)) * hmax      # a rounded profile, not a cone
    gy, gx = np.gradient(z)
    n = np.stack([-gx, -gy, np.ones_like(z)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    L = np.array(LIGHT_DIR) / np.linalg.norm(LIGHT_DIR)
    b = np.clip((n * L).sum(-1), 0, 1)
    b = (b - b[mask].min()) / max(1e-6, b[mask].max() - b[mask].min())
    return np.where(mask, b, 0.0)


def step_for(b):
    """STANDARD §5's table: brightness -> ramp step index (1 deep, 2 shadow, 3 base, 4 light, 5 highlight)"""
    b = np.asarray(b, float)
    out = np.full(b.shape, 5)
    for edge, st in reversed(STEP_EDGES):
        out = np.where(b < edge, st, out)
    return out


def shade(mask, ramp, highlight=False, bias=0.0):
    """fill a mask with a ramp's steps by dome_light (cloth and skin stop at the light step: highlight=False)"""
    st = step_for(np.clip(dome_light(mask) + bias, 0, 1))
    if not highlight:
        st = np.minimum(st, 4)
    out = np.zeros(mask.shape + (4,), np.uint8)
    R = np.array(ramp, np.uint8)
    out[mask, :3] = R[st[mask]]
    out[mask, 3] = 255
    return out


# ------------------------------------------------------------------------------------------------ outline
def lit_edges(mask):
    """edge pixels open only to the top or the left (STANDARD §4: where the light hits)"""
    e = ring(mask)
    up, left = ~_shift(mask, 1, 0, False), ~_shift(mask, 0, 1, False)
    down, right = ~_shift(mask, -1, 0, False), ~_shift(mask, 0, -1, False)
    return e & (up | left) & ~down & ~right


def outline(img, mat=None, ramps=None, skin=(), colour=OUTLINE, mode='inside', lit_mix=0.5):
    """the 1 px silhouette outline in Sun Haven's dark warm brown. mode 'inside' recolours the shape's own edge pixels;
    'outside' adds a ring round it (the sprite grows by 1 px). On lit edges (open only to the top or left) the outline is
    lightened: to the material's deep step when ramps are given (STANDARD §4), else lit_mix of the way to the pixel's own
    colour; skin materials (ids in `skin`) always keep the dark outline, so faces and hands read at 1x."""
    out = img.copy()
    m = opaque(img)
    if mode == 'outside':
        grow = np.zeros_like(m)
        for dy, dx in N4:
            grow |= _shift(m, dy, dx, False)
        edge = grow & ~m
        src = np.full(m.shape + (2,), -1)
        for dy, dx in N4:                                     # each new pixel takes the material of a neighbour it borders
            sh = _shift(np.indices(m.shape).transpose(1, 2, 0), dy, dx, -1)
            ok = edge & _shift(m, dy, dx, False) & (src[..., 0] < 0)
            src[ok] = sh[ok]
        newm = m | edge
        lit = lit_edges(newm) & edge
        out[edge, :3] = colour
        out[edge, 3] = 255
        ys, xs = np.nonzero(lit)
        for y, x in zip(ys, xs):
            sy, sx = src[y, x]
            if sy < 0:
                continue
            k = int(mat[sy, sx]) if mat is not None else -1
            if k in skin:
                continue
            tgt = tuple(ramps[k][1]) if ramps is not None and k in ramps else tuple(int(v) for v in img[sy, sx, :3])
            out[y, x, :3] = tgt if ramps is not None and k in ramps else mix(colour, tgt, lit_mix)
        return out
    edge = ring(m)
    lit = lit_edges(m)
    orig = img[..., :3].copy()
    out[edge, :3] = colour
    ys, xs = np.nonzero(lit)
    for y, x in zip(ys, xs):
        k = int(mat[y, x]) if mat is not None else -1
        if k in skin:
            continue
        if ramps is not None and k in ramps:
            out[y, x, :3] = ramps[k][1]
        else:
            out[y, x, :3] = mix(colour, tuple(int(v) for v in orig[y, x]), lit_mix)
    return out


def inner_lines(img, mat, ramps=None, parts=None, z=None, hard=(), colour=OUTLINE):
    """1 px inner contours where materials or parts overlap (STANDARD §4). The line goes on the FRONT part's edge: z maps a
    part (or material, if no parts map) to its depth, bigger = in front (default: the bigger id is in front). Where two
    parts of the SAME material meet, the line takes the material's deep step; a different material, or a pair listed in
    `hard` (e.g. the jaw over the neck), takes the outline colour. Parts of one material that should not get a line (locks of
    one hairstyle, segments of one limb) simply share a part id."""
    out = img.copy()
    m = opaque(img)
    P = parts if parts is not None else mat
    zz = (lambda p: z.get(int(p), int(p))) if z else (lambda p: int(p))
    H, W = P.shape
    hardset = {frozenset(h) for h in hard}
    for dy, dx in N4:
        nb = _shift(P, dy, dx, -1)
        nbm = _shift(mat, dy, dx, -1)
        cand = m & (P >= 0) & (nb >= 0) & (nb != P)
        ys, xs = np.nonzero(cand)
        for y, x in zip(ys, xs):
            p, q = P[y, x], nb[y, x]
            if zz(p) <= zz(q):
                continue                                     # this pixel is the back part's: the front one draws the line
            a, b = int(mat[y, x]), int(nbm[y, x])
            if a == b and frozenset((int(p), int(q))) not in hardset and ramps is not None and a in ramps:
                out[y, x, :3] = ramps[a][1]
            else:
                out[y, x, :3] = colour
    return out


# ------------------------------------------------------------------------------------------------ clusters
def melt_clusters(img, min_size=3, mat=None, protect=None, keep=(OUTLINE,), passes=4):
    """recolour every run of one colour (8-connected) smaller than min_size into the commonest neighbouring colour (of the
    same material when a map is given), so nothing speckles in motion (STANDARD §1: 5 px on skin, 3 px elsewhere at 2x).
    protect: a bool mask of pixels left alone (a deliberate glint); keep: colours never melted (the outline)."""
    out = img.copy()
    m = opaque(img)
    prot = protect if protect is not None else np.zeros_like(m)
    keepk = {(c[0] << 16) | (c[1] << 8) | c[2] for c in keep}
    st = np.ones((3, 3))
    for _ in range(passes):
        rgb = out[..., :3].astype(np.int64)
        key = np.where(m, (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2], -1)
        changed = False
        for k in np.unique(key[m]):
            if k in keepk:
                continue
            lab, n = ndi.label(key == k, st)
            if n == 0:
                continue
            sizes = np.bincount(lab.ravel())[1:]
            for i in np.nonzero(sizes < min_size)[0]:
                comp = lab == i + 1
                if (comp & prot).any():
                    continue
                ring_ = ndi.binary_dilation(comp, st) & ~comp & m
                if mat is not None:
                    mm = int(mat[comp][0])
                    same = ring_ & (mat == mm)
                    if same.any():
                        ring_ = same
                nk = key[ring_]
                nk = nk[(nk >= 0) & ~np.isin(nk, list(keepk))]
                if not len(nk):
                    continue
                vals, cnt = np.unique(nk, return_counts=True)
                c = int(vals[np.argmax(cnt)])
                out[comp, 0], out[comp, 1], out[comp, 2] = (c >> 16) & 255, (c >> 8) & 255, c & 255
                changed = True
        if not changed:
            break
    return out


# ------------------------------------------------------------------------------------------------ drop shadow
def drop_shadow(img, opacity=0.32, width=0.9, squash=0.32, soft=0.55, colour=(26, 14, 30), pad=True):
    """a soft, semi-transparent ellipse under the sprite's feet, as Sun Haven's in-game shadows are (never a hard pixel shape).
    width: the ellipse's width against the sprite's bottom span; squash: its height over its width; soft: the share of the
    radius that fades. Drawn BEHIND the sprite; pad=True adds rows below so the shadow is not cut off."""
    m = opaque(img)
    if not m.any():
        return img.copy()
    ys, xs = np.nonzero(m)
    y1 = ys.max()
    foot = xs[ys >= y1 - max(2, (y1 - ys.min()) // 6)]
    cx = (foot.min() + foot.max()) / 2
    rx = max(3.0, width * (0.75 * (xs.max() - xs.min() + 1) + 0.25 * (foot.max() - foot.min() + 1)) / 2 + 1)
    ry = max(2.0, rx * squash)
    cy = y1 + 0.5 + 0.3 * ry                                   # a little below the feet, as if on the ground
    extra = int(math.ceil(cy + ry - img.shape[0])) + 1 if pad else 0
    extra = max(0, extra)
    H, W = img.shape[:2]
    base = np.zeros((H + extra, W, 4), np.uint8)
    base[:H] = img
    yy, xx = np.mgrid[0:H + extra, 0:W]
    r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    a = np.clip((1 - r) / max(1e-6, soft), 0, 1) ** 1.5 * opacity            # a smooth fade: many alpha levels, no hard edge
    sh = np.zeros_like(base)
    sh[..., :3] = colour
    sh[..., 3] = np.round(a * 255).astype(np.uint8)
    # the sprite over its shadow
    fa = base[..., 3:4].astype(float) / 255
    ba = sh[..., 3:4].astype(float) / 255
    oa = fa + ba * (1 - fa)
    oc = np.where(oa > 0, (base[..., :3] * fa + sh[..., :3] * ba * (1 - fa)) / np.maximum(oa, 1e-6), 0)
    out = np.concatenate([np.round(oc), np.round(oa * 255)], -1).astype(np.uint8)
    out[base[..., 3] == 255] = base[base[..., 3] == 255]
    return out


# ------------------------------------------------------------------------------------------------ the light grades
def _setlum(c, l):
    """W3C 'color' blend helpers: give colour c the luminosity l (both 0..1 floats, arrays)"""
    d = l - (0.3 * c[..., 0] + 0.59 * c[..., 1] + 0.11 * c[..., 2])
    c = c + d[..., None]
    L = 0.3 * c[..., 0] + 0.59 * c[..., 1] + 0.11 * c[..., 2]
    n, x = c.min(-1), c.max(-1)
    c = np.where((n < 0)[..., None], L[..., None] + (c - L[..., None]) * (L / np.maximum(L - n, 1e-6))[..., None], c)
    c = np.where((x > 1)[..., None], L[..., None] + (c - L[..., None]) * ((1 - L) / np.maximum(x - L, 1e-6))[..., None], c)
    return np.clip(c, 0, 1)


def grade_night(img, moon=1.0, gain=1.0):
    """the moonlit grade, as the game makes it (night362.js): the colour blended 86 % to a cold blue at its own luminosity,
    squared (only big pale shapes survive), dimmed to the moon's level. gain brightens the result for a readable check sheet
    (gain 1 = the full moon's own level before the engine dims it). Per pixel only: no halo, no rim, alpha unchanged."""
    out = img.copy()
    c = img[..., :3].astype(float) / 255
    l = 0.3 * c[..., 0] + 0.59 * c[..., 1] + 0.11 * c[..., 2]
    blue = np.broadcast_to(np.array(MOON_BLUE, float) / 255, c.shape)
    g = 0.86 * _setlum(blue.copy(), l) + 0.14 * c
    g = g * g * moon * gain
    out[..., :3] = np.round(np.clip(g, 0, 1) * 255).astype(np.uint8)
    return out


def _lantern_colour(t):
    t = float(np.clip(t, 0, 1))
    for (a, ca), (b, cb) in zip(LANTERN, LANTERN[1:]):
        if t <= b:
            return mix(ca, cb, (t - a) / (b - a))
    return LANTERN[-1][1]


def grade_lantern(img, side='left', reach=None, strength=1.25, moon=0.55, at=None):
    """a lantern beside the sprite (side 'left' or 'right', or at=(x, y)): what it reaches keeps its real colours, warmed
    amber, falling off like a flame (bright close, a long faint tail); what it doesn't is moonlit (grade_night). The light is
    a multiply on each pixel, so the dark outline stays dark: no halo rim round the silhouette; the side facing the lantern is
    lit more (the shape as one volume, dome_light), never a bright ring."""
    m = opaque(img)
    H, W = m.shape
    ys, xs = np.nonzero(m) if m.any() else (np.array([H // 2]), np.array([W // 2]))
    if at is None:
        cy = (ys.min() + ys.max()) / 2
        at = (xs.min() - 0.25 * (xs.max() - xs.min() + 1) - 2, cy) if side == 'left' else (xs.max() + 0.25 * (xs.max() - xs.min() + 1) + 2, cy)
    reach = reach or 1.6 * max(xs.max() - xs.min() + 1, ys.max() - ys.min() + 1)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.hypot(xx - at[0], yy - at[1]) / reach
    k = 1 / (1 + 9 * d * d) * np.clip(1.2 - d, 0, 1)                     # bright close, quickly dimmer, a faint tail
    # facing: the volume's normal against the direction to the lantern (in the picture plane, a little in front)
    dist = ndi.distance_transform_edt(m).astype(float)
    hmax = max(1.0, dist.max())
    z = np.sqrt(np.clip(1 - (1 - np.clip(dist / hmax, 0, 1)) ** 2, 0, 1)) * hmax
    gy, gx = np.gradient(z)
    n = np.stack([-gx, -gy, np.ones_like(z)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    lv = np.stack([at[0] - xx, at[1] - yy, np.full_like(xx, 0.6 * reach, dtype=float)], -1).astype(float)
    lv /= np.linalg.norm(lv, axis=-1, keepdims=True)
    face = np.clip((n * lv).sum(-1), 0, 1)
    k = k * (0.45 + 0.55 * face) * strength
    lc = np.zeros((H, W, 3))
    tq = np.clip(d, 0, 1)
    for i, t in enumerate(np.linspace(0, 1, 33)):
        sel = (tq >= t - 1 / 64) & (tq < t + 1 / 64)
        lc[sel] = _lantern_colour(t)
    c = img[..., :3].astype(float)
    lit = c * (lc / 255) * k[..., None]
    night = grade_night(img, moon=moon)[..., :3].astype(float)
    out = img.copy()
    out[..., :3] = np.round(np.clip(lit + night * (1 - np.clip(k, 0, 1))[..., None] * 1.0, 0, 255)).astype(np.uint8)
    return out


def grade_wet(img, mat=None, density=0.012, seed=0, darken=0.84, bead=None, protect=None):
    """rain on a sprite: a little darker and richer, with bright beads of water on the surfaces facing the light. Beads are
    always 2-3 px clusters (a pair or a small L), never a single pixel, never on the outline or the silhouette edge (no halo
    rim), and never touching each other."""
    out = img.copy()
    m = opaque(img)
    c = img[..., :3].astype(float)
    lab = _lab(c)
    lab[..., 0] *= darken
    lab[..., 1:] *= 1.08
    out[..., :3] = np.where(m[..., None], np.round(_lab_to_rgb(lab)), img[..., :3]).astype(np.uint8)
    rng = np.random.default_rng(seed)
    edge = ring(m)
    dark = value(img[..., :3]) < 0.16                          # the outline and lines: no beads
    ok = m & ~edge & ~dark & ~(protect if protect is not None else np.zeros_like(m))
    ok &= ~ring(ok)                                            # a 1 px margin inside the edge
    b = dome_light(m)
    ok &= b >= 0.55                                            # surfaces facing the light
    taken = np.zeros_like(m)
    shapes = [[(0, 0), (0, 1)], [(0, 0), (1, 0)], [(0, 0), (0, 1), (1, 0)], [(0, 0), (0, 1), (1, 1)]]
    cand = np.argwhere(ok)
    rng.shuffle(cand)
    want = int(density * m.sum())
    placed = []
    for y, x in cand:
        if len(placed) >= want:
            break
        shp = shapes[rng.integers(len(shapes))]
        pts = [(y + dy, x + dx) for dy, dx in shp]
        if not all(0 <= py < m.shape[0] and 0 <= px < m.shape[1] and ok[py, px] for py, px in pts):
            continue
        if any(taken[max(0, py - 1):py + 2, max(0, px - 1):px + 2].any() for py, px in pts):
            continue                                           # beads never touch
        base = tuple(int(v) for v in out[y, x, :3])
        col = bead or mix(base, (246, 240, 226), 0.62)
        for k_, (py, px) in enumerate(pts):
            out[py, px, :3] = col if k_ == 0 else mix(col, base, 0.25)
            taken[py, px] = True
        placed.append(pts)
    return out


def _lab_to_rgb(lab):
    fy = (lab[..., 0] + 16) / 116
    fx, fz = fy + lab[..., 1] / 500, fy - lab[..., 2] / 200
    f = np.stack([fx, fy, fz], -1)
    xyz = np.where(f ** 3 > 216 / 24389, f ** 3, (116 * f - 16) / (24389 / 27)) * np.array([0.95047, 1.0, 1.08883])
    Mi = np.array([[3.2404542, -1.5371385, -0.4985314], [-0.9692660, 1.8760108, 0.0415560], [0.0556434, -0.2040259, 1.0572252]])
    c = np.clip(xyz @ Mi.T, 0, 1)
    c = np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)
    return np.clip(c * 255, 0, 255)


# ------------------------------------------------------------------------------------------------ value separation
def value_sep_check(img, mat, min_dv=0.14, night=False, min_contact=3, ignore=()):
    """do touching materials stay apart in grey? (STANDARD §3: hair, top and skin at least two value steps apart where they
    touch, so they survive the moon grade.) For each pair of materials touching (directly, or across a 1 px line) along at
    least min_contact px, compares their median values (L*/100; on the moon-graded image when night=True). Returns
    {'ok': bool, 'pairs': [(a, b, dv, contact, ok)], 'worst': dv or None}."""
    src = grade_night(img, gain=2.2) if night else img
    V = value(src[..., :3])
    m = opaque(img) & (mat >= 0)
    for k in ignore:
        m &= mat != k
    ids = [int(k) for k in np.unique(mat[m])]
    med = {k: float(np.median(V[m & (mat == k)])) for k in ids}
    M = np.where(m, mat, -1)
    contact = {}

    def add(A, B):
        ok = (A >= 0) & (B >= 0) & (A != B)
        for a, b in zip(A[ok].ravel(), B[ok].ravel()):
            key = (min(a, b), max(a, b))
            contact[key] = contact.get(key, 0) + 1
    add(M[:, :-1], M[:, 1:])
    add(M[:-1, :], M[1:, :])
    gap = ~m
    add(np.where(gap[:, 1:-1], M[:, :-2], -1), M[:, 2:])
    add(np.where(gap[1:-1, :], M[:-2, :], -1), M[2:, :])
    pairs = []
    for (a, b), c in sorted(contact.items()):
        if c < min_contact:
            continue
        dv = abs(med[a] - med[b])
        pairs.append((int(a), int(b), round(dv, 3), int(c), dv >= min_dv))
    return {'ok': all(p[4] for p in pairs), 'pairs': pairs, 'worst': min((p[2] for p in pairs), default=None)}
