#!/usr/bin/env python3
"""kcore.py: the shared core of the Phase F4 material kits (SH_PARITY_PLAN.md §6 F4, §11).

A piece is built in Sun Haven's own three stages:

1. CONCEPT at 3x the final size (`Concept`): every pixel holds a material, a part and a continuous brightness from the
   piece's real geometry (a plank's face, a cylinder of stone, a crown's volume), lit by rules.LIGHT_DIR. No ramp yet.
2. REDUCE to our 2x world density (`reduce()`): each 3x3 block keeps its majority part and material and the mean brightness
   of that part, stepped into the master ramp (rules.step_for). The kits then place what must be hand-sized at the final
   density (grain, knots, nail heads, chips, leaf tips), since a 1 px detail cannot survive a downsample.
3. POLISH (`finish()` plus the drill's own polish pass): inner lines, the warm-brown outline lightened on lit edges, clusters
   under 3 px melted, then hand edits made with fresh eyes against the Sun Haven crop.

`Piece` stores a material id and a ramp STEP per pixel (0 outline .. 5 highlight), never a free colour, so the palette is
exactly the ramps the piece uses (ramps.py) and a season or tone is a ramp swap.

Everything here is drawn by our own code from the master ramps; Sun Haven is only studied and measured (never traced).
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'sh'))
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
from scipy import ndimage as ndi  # noqa: E402
import ramps as RP  # noqa: E402
import rules as R  # noqa: E402

OUTLINE, DEEP, SHADOW, BASE, LIGHT, HI = range(6)
L3 = np.array(R.LIGHT_DIR, float) / np.linalg.norm(R.LIGHT_DIR)


def hexrgb(s):
    s = s.lstrip('#')
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def ramp(family, name):
    """a master ramp as six rgb tuples (outline, deep, shadow, base, light, highlight)"""
    return [tuple(int(v) for v in c) for c in RP.ramp(family, name)]


def capped(rmp, step, max_value):
    """the ramp with every step from `step` up pulled under a CIE value (STANDARD 12.3: foliage highlights at most 75 %,
    reds 70 %, or the moon wash turns them snowy); the hue is kept, the colour mixed toward the step below"""
    out = list(rmp)
    for k in range(step, 6):
        c = out[k]
        if R.value(np.array([c], float))[0] > max_value:
            lo = out[k - 1]
            for t in np.linspace(0, 1, 41):
                m = tuple(int(round(lo[i] + (c[i] - lo[i]) * (1 - t))) for i in range(3))
                if R.value(np.array([m], float))[0] <= max_value:
                    out[k] = m
                    break
    return out


def rng(seed):
    return np.random.default_rng(seed)


# ------------------------------------------------------------------------------------------------ the final piece
class Piece:
    """a sprite at the final (2x world) density: material id, part id and ramp step per pixel"""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.mat = np.full((h, w), -1, int)
        self.part = np.full((h, w), -1, int)
        self.step = np.zeros((h, w), int)
        self.ramps = {}
        self.glint = np.zeros((h, w), bool)        # deliberate 1-2 px glints, protected from the cluster melt
        self.extra = {}                             # (y, x) -> rgb for the rare off-ramp pixel (a drop of water, a flame)

    def yx(self):
        return np.mgrid[0:self.h, 0:self.w]

    def add(self, mid, rmp):
        self.ramps[mid] = [tuple(int(v) for v in c) for c in rmp]
        return mid

    def fill(self, mask, mat, step, part=None):
        mask = mask & np.ones((self.h, self.w), bool)
        self.mat[mask] = mat
        self.step[mask] = step if np.isscalar(step) else np.asarray(step)[mask]
        if part is not None:
            self.part[mask] = part
        return mask

    def set(self, y, x, step, mat=None, glint=False):
        if 0 <= y < self.h and 0 <= x < self.w:
            if mat is not None:
                self.mat[y, x] = mat
            if self.mat[y, x] >= 0:
                self.step[y, x] = step
                self.glint[y, x] |= glint

    def nudge(self, mask, d, lo=1, hi=5):
        """step a region darker (d<0) or lighter (d>0), clamped"""
        m = mask & (self.mat >= 0)
        self.step[m] = np.clip(self.step[m] + d, lo, hi)

    def opaque(self):
        return self.mat >= 0

    def rgba(self):
        img = np.zeros((self.h, self.w, 4), np.uint8)
        for mid, rmp in self.ramps.items():
            m = self.mat == mid
            if m.any():
                img[m, :3] = np.array(rmp, np.uint8)[np.clip(self.step[m], 0, 5)]
                img[m, 3] = 255
        for (y, x), c in self.extra.items():
            img[y, x, :3] = c
            img[y, x, 3] = 255
        return img


# ------------------------------------------------------------------------------------------------ the concept stage
class Concept:
    """the concept at s x the final size: material, part and a continuous brightness per pixel"""

    def __init__(self, w, h, s=3):
        self.w, self.h, self.s = w, h, s
        self.W, self.H = w * s, h * s
        self.mat = np.full((self.H, self.W), -1, int)
        self.part = np.full((self.H, self.W), -1, int)
        self.b = np.zeros((self.H, self.W), float)
        self.z = np.full((self.H, self.W), -1e9)    # depth (bigger = nearer), for painting parts back to front
        yy, xx = np.mgrid[0:self.H, 0:self.W]
        self.Y = (yy + 0.5) / s                      # concept pixel centres in FINAL pixel units
        self.X = (xx + 0.5) / s

    def paint(self, mask, mat, part, bright, z=None):
        """paint where mask is true (and, when z is given, where this surface is nearer than what is there)"""
        m = mask.copy()
        if z is not None:
            zz = np.broadcast_to(z, m.shape)
            m &= zz >= self.z
            self.z[m] = zz[m]
        self.mat[m], self.part[m] = mat, part
        self.b[m] = np.broadcast_to(bright, m.shape)[m]
        return m


def lambert(nx, ny, nz, amb=0.18, k=1.0):
    """brightness of a surface normal under the key light (STANDARD §5), with an ambient floor"""
    n = np.stack([nx, ny, nz], -1).astype(float)
    n /= np.maximum(1e-6, np.linalg.norm(n, axis=-1, keepdims=True))
    d = np.clip((n * L3).sum(-1), 0, 1)
    return amb + (1 - amb) * d * k


def reduce(con, piece, step_range=None, edges=None):
    """concept -> piece: per s x s block the majority part (opaque when at least half covered), its material, and the mean
    brightness of that part's pixels stepped into the ramp (rules.step_for, or `edges` [(b, step), ...]); step_range maps a
    material to (lowest, highest) step"""
    s = con.s
    H, W = con.h, con.w
    P = con.part.reshape(H, s, W, s).transpose(0, 2, 1, 3).reshape(H, W, s * s)
    M = con.mat.reshape(H, s, W, s).transpose(0, 2, 1, 3).reshape(H, W, s * s)
    B = con.b.reshape(H, s, W, s).transpose(0, 2, 1, 3).reshape(H, W, s * s)
    bright = np.zeros((H, W))
    for y in range(H):
        for x in range(W):
            p = P[y, x]
            ok = p >= 0
            if ok.sum() * 2 < s * s:
                continue
            vals, cnt = np.unique(p[ok], return_counts=True)
            pk = vals[np.argmax(cnt)]
            sel = p == pk
            piece.part[y, x] = pk
            piece.mat[y, x] = M[y, x][sel][0]
            bright[y, x] = B[y, x][sel].mean()
    st = stepify(bright, edges)
    m = piece.mat >= 0
    piece.step[m] = st[m]
    if step_range:
        for mid, (lo, hi) in step_range.items():
            mm = piece.mat == mid
            piece.step[mm] = np.clip(piece.step[mm], lo, hi)
    return bright


def reduce_chars(grid, s, charmap, piece, parts=None):
    """a 3D blockout's banded grid at s x the final size (tools/px/blockout.py: one char per pixel, a ramp step letter
    per material, '' or '.' for empty) -> piece: per s x s block the majority char (opaque when at least half covered),
    mapped by charmap {char: (material, step)}; parts {material: part} sets the part ids"""
    H, W = piece.h, piece.w
    for y in range(H):
        for x in range(W):
            cell = [grid[y * s + j][x * s + i] for j in range(s) for i in range(s)]
            cell = [c for c in cell if c in charmap]
            if len(cell) * 2 < s * s:
                continue
            vals, cnt = np.unique(cell, return_counts=True)
            m, st = charmap[vals[np.argmax(cnt)]]
            piece.mat[y, x], piece.step[y, x] = m, st
            if parts:
                piece.part[y, x] = parts.get(m, -1)
    return piece


def stepify(b, edges=None):
    if edges is None:
        return R.step_for(np.clip(b, 0, 1))
    b = np.asarray(b, float)
    out = np.full(b.shape, edges[-1][1] + 1)
    for e, st in reversed(edges):
        out = np.where(b < e, st, out)
    return out


# ------------------------------------------------------------------------------------------------ the finish
def lift_lit_inner(img, pre, piece, z, parts):
    """an inner line on a raised part's edge that faces the light (the part behind it lies only above or to the left) is
    lifted back to the part's own lit colour: the selective outline of STANDARD §4 carried inside the piece, so a raised
    board's lit arris reads as catching the light against the darker board behind, as Sun Haven draws a raised rim"""
    out = img.copy()
    P = piece.part
    zz = np.vectorize(lambda p: (z or {}).get(int(p), int(p)))(P) if P.size else P
    H, W = P.shape
    behind = {}
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nb = np.full((H, W), -10 ** 9)
        sl_dst = (slice(max(0, -dy), H - max(0, dy)), slice(max(0, -dx), W - max(0, dx)))
        sl_src =(slice(max(0, dy), H + min(0, dy)), slice(max(0, dx), W + min(0, dx)))
        nbp = np.full((H, W), -1)
        nbp[sl_dst] = P[sl_src]
        nb[sl_dst] = zz[sl_src]
        behind[(dy, dx)] = (nbp >= 0) & (nbp != P) & (nb < zz)
    lit = behind[(-1, 0)] | behind[(0, -1)]
    dark = behind[(1, 0)] | behind[(0, 1)]
    m = np.isin(P, list(parts)) & lit & ~dark
    out[m] = pre[m]
    return out


def finish(piece, z=None, hard=(), inner=True, outline=True, melt=3, lit_mix=0.5, lit_inner=(), lit_step=None, no_inner=()):
    """rules, in order: inner lines where parts overlap (z: part -> depth, bigger in front; lit_inner: raised parts whose
    light-facing inner edge keeps its lit colour, see lift_lit_inner), the outline (lightened to the material's deep step on
    edges open to the top-left light; lit_step: lighten them to that step instead, e.g. SHADOW when the ramp's deep is a
    strong hue shift that would ring the top of the piece in violet; or a dict material -> step or rgb), and clusters under `melt` px melted into a neighbour of the same material (glints
    protected; no_inner: parts drawn without an inner contour of their own, e.g. near-black hardware). Returns RGBA."""
    img = piece.rgba()
    if inner:
        pre = img.copy()
        img = R.inner_lines(img, piece.mat, piece.ramps, parts=piece.part, z=z, hard=hard)
        if lit_inner:
            img = lift_lit_inner(img, pre, piece, z, lit_inner)
        if no_inner:                                   # parts that need no contour of their own (dark hardware)
            m = np.isin(piece.part, list(no_inner))
            img[m] = pre[m]
    if outline:
        rr = piece.ramps
        if lit_step is not None:
            pick = (lambda k, v: lit_step[k] if isinstance(lit_step.get(k, 1), tuple) else v[lit_step.get(k, 1)]) \
                if isinstance(lit_step, dict) else (lambda k, v: v[lit_step])
            rr = {k: [v[0], pick(k, v)] + list(v[2:]) for k, v in piece.ramps.items()}
        img = R.outline(img, piece.mat, rr, lit_mix=lit_mix)
    if melt:
        img = R.melt_clusters(img, melt, mat=piece.mat, protect=piece.glint)
    return img


def heavy_foot(img, colour=R.OUTLINE, sides=('bottom', 'right')):
    """a second outline pixel inside the silhouette on its shadow sides (bottom and right): at the game's scale Sun Haven's
    1 native px outline is 2 of our px, so a piece at our 2x density reads light-weighted beside it; doubling the line only
    where the light does not reach keeps the lit edges selective (STANDARD §4) and grounds the piece"""
    out = img.copy()
    m = img[..., 3] > 0
    add = np.zeros_like(m)
    if 'bottom' in sides:
        e = m & ~np.vstack([m[1:], np.zeros((1, m.shape[1]), bool)])
        add |= np.vstack([e[1:], np.zeros((1, m.shape[1]), bool)]) & m & ~e
    if 'right' in sides:
        e = m & ~np.hstack([m[:, 1:], np.zeros((m.shape[0], 1), bool)])
        add |= np.hstack([e[:, 1:], np.zeros((m.shape[0], 1), bool)]) & m & ~e
    out[add, :3] = colour
    return out


def contact_shadow(img, colour=(0x32, 0x21, 0x25), alpha=0.6, dx=3, dy=2, width=0.95, squash=0.28):
    """the contact shadow as a ground layer (LESSONS props r3: #322125 at 60 %, offset down and right, never a centred
    blur): a flat ellipse under the foot, pushed down-right, drawn BEHIND the sprite; the canvas grows to hold it. Measure
    the sprite WITHOUT it (shmeasure would count a 60 % layer as part of the sprite)."""
    m = img[..., 3] > 0
    ys, xs = np.nonzero(m)
    y1 = ys.max()
    band = xs[ys >= y1 - max(4, (y1 - ys.min()) // 8)]     # the piece's foot band (a stone lying in front must not pull it)
    cx = (np.percentile(band, 10) + np.percentile(band, 90)) / 2 + dx
    rx = width * (xs.max() - xs.min() + 1) / 2
    ry = max(2.0, rx * squash)
    pad = int(np.ceil(ry)) + dy + 2
    H, W = img.shape[:2]
    out = np.zeros((H + pad, W + dx + 2, 4), np.uint8)
    yy, xx = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    e = ((xx + 0.5 - cx) / rx) ** 2 + ((yy + 0.5 - (y1 + dy)) / ry) ** 2 <= 1
    out[e, :3] = colour
    out[e, 3] = int(round(alpha * 255))
    a = img[..., 3:4].astype(float) / 255
    sub = out[:H, :W]
    sub[..., :3] = (img[..., :3] * a + sub[..., :3] * (1 - a)).astype(np.uint8)
    sub[..., 3] = np.maximum(sub[..., 3], img[..., 3])
    return out


def from_rgba(piece, img):
    """write an RGBA result back into the piece's steps (each pixel matched to its material's nearest ramp step), so polish
    edits keep working in steps after the rules have run"""
    m = img[..., 3] > 0
    for mid, rmp in piece.ramps.items():
        mm = m & (piece.mat == mid)
        if not mm.any():
            continue
        c = img[mm, :3].astype(int)
        R_ = np.array(rmp, int)
        d = ((c[:, None, :] - R_[None, :, :]) ** 2).sum(-1)
        piece.step[mm] = d.argmin(1)
    return piece


def components(mask):
    lab, n = ndi.label(mask, np.ones((3, 3)))
    return lab, n


def ring(mask):
    return R.ring(mask)


def dist_in(mask):
    return ndi.distance_transform_edt(mask)


# ------------------------------------------------------------------------------------------------ files and sheets
def save(img, path, scale=1):
    im = Image.fromarray(img, 'RGBA')
    if scale != 1:
        im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    im.save(path)
    return path


def on_bg(img, bg=(58, 56, 62), pad=8, scale=1):
    """the piece on a flat background (the critic's sheets), enlarged by nearest neighbour"""
    h, w = img.shape[:2]
    out = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.uint8)
    out[..., :3] = bg
    out[..., 3] = 255
    a = img[..., 3:4].astype(float) / 255
    out[pad:pad + h, pad:pad + w, :3] = (img[..., :3] * a + out[pad:pad + h, pad:pad + w, :3] * (1 - a)).astype(np.uint8)
    if scale != 1:
        out = np.repeat(np.repeat(out, scale, 0), scale, 1)
    return out


def row(imgs, gap=8, bg=(58, 56, 62)):
    """images side by side, bottoms aligned"""
    H = max(i.shape[0] for i in imgs)
    W = sum(i.shape[1] for i in imgs) + gap * (len(imgs) - 1)
    out = np.zeros((H, W, 4), np.uint8)
    out[..., :3] = bg
    out[..., 3] = 255
    x = 0
    for i in imgs:
        h, w = i.shape[:2]
        a = i[..., 3:4].astype(float) / 255
        sl = out[H - h:H, x:x + w, :3]
        out[H - h:H, x:x + w, :3] = (i[..., :3] * a + sl * (1 - a)).astype(np.uint8)
        x += w + gap
    return out


def grey(img):
    out = img.copy()
    v = R.value(img[..., :3].reshape(-1, 3).astype(float)).reshape(img.shape[:2])
    g = np.clip(v * 255, 0, 255).astype(np.uint8)
    out[..., 0] = out[..., 1] = out[..., 2] = g
    return out
