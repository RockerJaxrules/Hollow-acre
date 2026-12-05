"""Hollow Acre, art standard 2x: the player, drawn in code ("math" method, tools/px/METHOD.md).

Every body part is a shape placed by hand (polygon points, ellipses, tapered limbs) on a skeleton that is fixed per facing.
One light (top-left-front) shades each part as a volume, the result is stepped into the material's ramp, clusters under
the minimum size are melted into their neighbours (no flicker), parts get contour lines where they overlap, and the
silhouette gets a selective outline. Face features are hand-typed grids stamped last.

  python3 player2x.py            -> sample/ (PNGs, .pxg grids, sheets)
Frame 96x128 art px, anchor 48,120 (feet). One art px = half a game unit (tiles: 32 units = 64 art px).
"""
import os, sys, json
import numpy as np
from PIL import Image

W, H = 96, int(os.environ.get('ART2X_H', '128'))   # ART2X_H: a taller canvas, for the v2 sheet's tool cells (they reach 40 px
                                                  # below the body's frame: pl2x renders at 168 and crops the bodies to 128)
AX, AY = 48, 120
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sample')

# ---------------------------------------------------------------- palette: ramps [outline, deep, shadow, base, light, hi]
def hx(s): s = s.lstrip('#'); return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))
RAMPS = {
    'skin_f':  ['#2c1418', '#8a4840', '#b86e58', '#da9874', '#eeb890', '#f8d2ac'],
    'skin_m':  ['#26120f', '#7a4034', '#a4604a', '#c6845e', '#dea478', '#ecbe94'],
    'hair_f':  ['#1e0c0c', '#4c1e14', '#7c3618', '#a8501f', '#cc7436', '#e69a58'],
    'hair_m':  ['#140c0e', '#261818', '#3a2620', '#52382a', '#6e4e36', '#8c6a48'],
    'plaid':   ['#220a10', '#401218', '#5e1a1c', '#7e2420', '#a03a2a', '#bc5634'],
    'denim':   ['#0e1020', '#1a2036', '#252e4c', '#334064', '#45577e', '#5c7096'],
    'leather': ['#140a0a', '#24140f', '#382016', '#4e2e1e', '#6a442a', '#86603e'],
    'base':    ['#18161c', '#2c2a32', '#403e48', '#57555e', '#706e76', '#8a8890'],
    'ochre':   ['#2a1608', '#4e2c0c', '#74460e', '#9a6418', '#be862a', '#d8a646'],
    'wash':    ['#141828', '#28304a', '#3a4666', '#4e5e84', '#6a7ca0', '#8a9cbc'],
    'moss':    ['#101a0e', '#1c2a16', '#2a3c20', '#3a4e2a', '#50663a', '#6a8250'],
    'khaki':   ['#1e2014', '#3a3c24', '#56583a', '#727250', '#8e8c66', '#a8a680'],
    'mustard': ['#1e1206', '#3c240c', '#5c3a12', '#7e5418', '#a07028', '#bc8c3c'],
    'sole':    ['#0c0606', '#140a0a', '#24140f', '#382016', '#4e2e1e', '#6a442a'],
    'canvas':  ['#2a2426', '#5e5652', '#8a8078', '#b4aa9c', '#d2c8b8', '#e8e0d0'],
    'olive':   ['#141a10', '#232c1a', '#334026', '#465634', '#5e7046', '#7a8c5c'],
    'rubber':  ['#140e10', '#261c1e', '#3a2e2e', '#524444', '#6c5c5a', '#867472'],
    'crepe':   ['#2a2426', '#7a7068', '#a0968a', '#c4baac', '#dcd2c2', '#ece4d4'],
    'brass':   ['#2a1a08', '#5a3c12', '#8a6420', '#b08a34', '#d0ae56', '#ecd488'],
}
# face colours (stamped, not shaded)
FACE = {'L': '#1a0e12', 'l': '#3a2020', 'W': '#e8e0d4', 'w': '#b8aca2', 'P': '#120a0e', 'G': '#fffaf0',
        'f1': '#2c3a1c', 'f2': '#4a6a2c', 'f3': '#7c9c46',      # female iris (moss green)
        'm1': '#1c2838', 'm2': '#3a5878', 'm3': '#6e8eaa',      # male iris (cold blue-grey)
        'r': '#9c4a46', 'R': '#c26a5c', 'k': '#d27a64', 'kf': '#d68a6c', 'km': '#bc7656', 'st': '#a06e52', 'st2': '#86583f'}        # lips, lip light, blush
MAT_ID = {k: i for i, k in enumerate(RAMPS)}
MAT_NAME = list(RAMPS)
CAP = {'skin_f': 4, 'skin_m': 4, 'plaid': 4, 'denim': 4, 'base': 4, 'ochre': 4, 'wash': 4, 'canvas': 5, 'olive': 4, 'moss': 4, 'khaki': 4, 'mustard': 4, 'sole': 4}
FLOOR = {'moss': 2}   # lowest step inside a material (a plain weave: no deep blots)   # top step allowed
MINCL = {'skin_f': 5, 'skin_m': 5}   # minimum cluster size per material (skin: no flicker); others 3

LIGHT = np.array([-0.45, -0.62, 0.64]); LIGHT = LIGHT / np.linalg.norm(LIGHT)
TH = [0.08, 0.40, 0.80, 0.95]     # I below TH[0] deep(1), TH[1] shadow(2), TH[2] base(3), TH[3] light(4), else hi(5)

YY, XX = np.mgrid[0:H, 0:W].astype(float)
PX, PY = XX + 0.5, YY + 0.5

# ---------------------------------------------------------------- shapes
def poly_mask(pts):
    pts = np.array(pts, float); m = np.zeros((H, W), bool); n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % n]
        if y1 == y2: continue
        c = ((PY >= min(y1, y2)) & (PY < max(y1, y2)))
        xi = x1 + (PY - y1) * (x2 - x1) / (y2 - y1)
        m ^= c & (PX < xi)
    return m

def ell_mask(cx, cy, rx, ry):
    return ((PX - cx) / rx) ** 2 + ((PY - cy) / ry) ** 2 <= 1.0

def seg_param(p0, p1):
    p0 = np.array(p0, float); p1 = np.array(p1, float); d = p1 - p0; L2 = max(1e-6, d @ d)
    t = np.clip(((PX - p0[0]) * d[0] + (PY - p0[1]) * d[1]) / L2, 0, 1)
    cx = p0[0] + t * d[0]; cy = p0[1] + t * d[1]
    return t, PX - cx, PY - cy

def cap_mask(p0, p1, r0, r1=None):
    r1 = r0 if r1 is None else r1; t, dx, dy = seg_param(p0, p1); r = r0 + (r1 - r0) * t
    return (dx * dx + dy * dy) <= r * r

def n_ell(cx, cy, rx, ry, f=1.0):
    u = (PX - cx) / rx; v = (PY - cy) / ry; w = np.sqrt(np.clip(1 - u * u - v * v, 0.02, 1))
    return np.stack([u * f, v * f, w])

def n_cap(p0, p1, r0, r1=None, f=1.0):
    r1 = r0 if r1 is None else r1; t, dx, dy = seg_param(p0, p1); r = r0 + (r1 - r0) * t
    u = dx / r; v = dy / r; w = np.sqrt(np.clip(1 - u * u - v * v, 0.02, 1))
    return np.stack([u * f, v * f, w])

def n_limb(pts, radii, f=0.9, lift=0.12):
    """a bent limb as one tube: across-the-tube normal from the nearer segment, no end caps inside (no seam at the elbow)"""
    best = np.full((H, W), 1e9); u = np.zeros((H, W))
    for (p0, p1), (r0, r1) in zip(zip(pts[:-1], pts[1:]), zip(radii[:-1], radii[1:])):
        t, dx, dy = seg_param(p0, p1); r = r0 + (r1 - r0) * t; dist = np.hypot(dx, dy) / r
        d = np.array(p1, float) - np.array(p0, float); L = max(1e-6, np.hypot(*d)); nx, ny = -d[1] / L, d[0] / L
        side = (dx * nx + dy * ny) / r
        sel = dist < best; best = np.where(sel, dist, best); u = np.where(sel, side, u)
        last = (p0, p1, r1)
    u = np.clip(u, -1, 1); w = np.sqrt(np.clip(1 - u * u, 0.02, 1))
    return np.stack([u * f, np.full((H, W), -lift), w])

def n_dome(mask, R=6.0, f=1.0, tilt=(0, 0)):
    """height from the distance to the edge (a rounded slab), normal from its slope"""
    ys, xs = np.nonzero(mask)
    if len(xs) == 0: return np.zeros((3, H, W))
    pad = np.pad(mask, 1); edge = pad[1:-1, 1:-1] & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
    ey, ex = np.nonzero(edge)
    d = np.full((H, W), 0.0)
    if len(ex):
        dd = np.sqrt((xs[:, None] - ex[None, :]) ** 2 + (ys[:, None] - ey[None, :]) ** 2).min(1) + 0.5
        d[ys, xs] = dd
    s = np.clip(d / R, 0, 1); h = R * np.sqrt(1 - (1 - s) ** 2); h[~mask] = 0
    gx = np.zeros_like(h); gy = np.zeros_like(h)
    gx[:, 1:-1] = (h[:, 2:] - h[:, :-2]) / 2; gy[1:-1, :] = (h[2:, :] - h[:-2, :]) / 2
    n = np.stack([-gx * f + tilt[0], -gy * f + tilt[1], np.ones_like(h)])
    return n

class Part:
    def __init__(s, name, mask, mat, normal, z, contour=1, shift=0, bias=0.0, cap=None, pattern=None, mincl=None):
        s.name, s.mask, s.mat, s.normal, s.z = name, mask, mat, normal, z
        s.contour, s.shift, s.bias, s.cap, s.pattern, s.mincl = contour, shift, bias, cap, pattern, mincl

# ---------------------------------------------------------------- the renderer
def render(parts, stamps=(), casts=(), sil_outline=True, bold=False, stamp_skip=()):
    """bold: the silhouette's outline is the outline step all round (the chibi style's bold dark line), never the lighter lit edge.
    stamp_skip: parts the face and chest marks never paint over (what lies in front of them: a tool, the hands holding it)"""
    mat = np.full((H, W), -1); idx = np.zeros((H, W), int); pid = np.full((H, W), -1); lock = np.zeros((H, W), bool)
    order = sorted(range(len(parts)), key=lambda i: parts[i].z)
    for i in order:
        p = parts[i]; m = p.mask
        if not m.any(): continue
        n = p.normal; n = n / np.maximum(1e-6, np.linalg.norm(n, axis=0))
        I = n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2] + p.bias
        k = np.where(I < TH[0], 1, np.where(I < TH[1], 2, np.where(I < TH[2], 3, np.where(I < TH[3], 4, 5))))
        mm = p.mat(m) if callable(p.mat) else np.where(m, MAT_ID[p.mat], -1)
        k = k + p.shift
        if p.pattern is not None: k = k + p.pattern
        capv = np.vectorize(lambda q: CAP.get(MAT_NAME[q], 5) if q >= 0 else 5)(mm) if True else 5
        if p.cap is not None: capv = np.minimum(capv, p.cap)
        k = np.clip(k, 1, capv)
        flo = np.vectorize(lambda q: FLOOR.get(MAT_NAME[q], 1) if q >= 0 else 1)(mm); k = np.maximum(k, flo)
        sel = m & (mm >= 0)
        mat[sel] = mm[sel]; idx[sel] = k[sel]; pid[sel] = i
    # cast shadows: caster mask shifted, darkens receiver pixels one step
    for cname, dx, dy, recv, steps in casts:
        cm = np.zeros((H, W), bool)
        for i, p in enumerate(parts):
            if p.name in cname: cm |= (pid == i)
        sh = np.zeros_like(cm)
        ys, xs = np.nonzero(cm); ys2, xs2 = ys + dy, xs + dx; ok = (ys2 >= 0) & (ys2 < H) & (xs2 >= 0) & (xs2 < W)
        sh[ys2[ok], xs2[ok]] = True
        rm = np.zeros((H, W), bool)
        for i, p in enumerate(parts):
            if p.name in recv: rm |= (pid == i)
        rm &= sh & ~cm
        idx[rm] = np.maximum(1, idx[rm] - steps)
    # melt clusters under the minimum size into the neighbour majority (same part)
    for _ in range(2):
        seen = np.zeros((H, W), bool)
        for y in range(H):
            for x in range(W):
                if pid[y, x] < 0 or seen[y, x]: continue
                q = [(y, x)]; comp = []; seen[y, x] = True; P0, K0 = pid[y, x], idx[y, x]
                while q:
                    cy, cx = q.pop(); comp.append((cy, cx))
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < H and 0 <= nx < W and not seen[ny, nx] and pid[ny, nx] == P0 and idx[ny, nx] == K0 and mat[ny, nx] == mat[y, x]:
                            seen[ny, nx] = True; q.append((ny, nx))
                pp = parts[P0]; mn = pp.mincl or MINCL.get(MAT_NAME[mat[y, x]], 3)
                if len(comp) >= mn: continue
                votes = {}
                for cy, cx in comp:
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < H and 0 <= nx < W and pid[ny, nx] == P0 and idx[ny, nx] != K0 and mat[ny, nx] == mat[y, x]:
                            votes[idx[ny, nx]] = votes.get(idx[ny, nx], 0) + 1
                if votes:
                    nk = max(votes, key=votes.get)
                    for cy, cx in comp: idx[cy, cx] = nk
    # contours: a part's edge pixels over a part behind it
    out_idx = idx.copy()
    for y in range(H):
        for x in range(W):
            i = pid[y, x]
            if i < 0: continue
            p = parts[i]
            if not p.contour: continue
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < H and 0 <= nx < W:
                    j = pid[ny, nx]
                    if j >= 0 and j != i and parts[j].z < p.z and parts[j].name not in getattr(p, 'nocontour', ()):
                        out_idx[y, x] = 0 if p.contour == 2 else max(1, min(idx[y, x], 1 if idx[y, x] <= 3 else 2))
                        break
    idx = out_idx
    # silhouette: selective outline (lighter where the light hits: top and left)
    if sil_outline:
        filled = pid >= 0; o = idx.copy()
        for y in range(H):
            for x in range(W):
                if not filled[y, x]: continue
                up = y == 0 or not filled[y - 1, x]; lf = x == 0 or not filled[y, x - 1]
                dn = y == H - 1 or not filled[y + 1, x]; rt = x == W - 1 or not filled[y, x + 1]
                if not (up or lf or dn or rt): continue
                o[y, x] = 1 if not bold and (up or lf) and not (dn or rt) and idx[y, x] >= 3 and not MAT_NAME[mat[y, x]].startswith('skin') else 0
        idx = o
    # despeckle: a pixel with no same-colour 8-neighbour takes its neighbours' most common step (no lone pixels to flicker)
    for y in range(H):
        for x in range(W):
            if mat[y, x] < 0: continue
            nb = [(mat[y + j, x + i], idx[y + j, x + i]) for i in (-1, 0, 1) for j in (-1, 0, 1)
                  if (i or j) and 0 <= y + j < H and 0 <= x + i < W and mat[y + j, x + i] >= 0]
            if (mat[y, x], idx[y, x]) in nb: continue
            same = [k for m_, k in nb if m_ == mat[y, x]]
            if same: idx[y, x] = max(set(same), key=same.count)
    img = np.zeros((H, W, 4), np.uint8)
    for y in range(H):
        for x in range(W):
            if mat[y, x] < 0: continue
            c = hx(RAMPS[MAT_NAME[mat[y, x]]][idx[y, x]]); img[y, x] = (*c, 255)
    names = [p.name for p in parts]
    for st in stamps:
        sx, sy, rows, mirror = st[:4]; only = st[4] if len(st) > 4 else None   # only: paint just where that part shows
        for r, row in enumerate(rows):
            if mirror: row = row[::-1]
            for c, ch in enumerate(row):
                if ch in ' .': continue
                yy, xx = sy + r, sx + c
                if not (0 <= yy < H and 0 <= xx < W): continue
                if only and (pid[yy, xx] < 0 or names[pid[yy, xx]] != only): continue
                if stamp_skip and pid[yy, xx] >= 0 and names[pid[yy, xx]] in stamp_skip: continue
                if ch.startswith('@'): continue
                if ch == '~':   # stubble: the pixel's own (shaded) skin mixed a third toward the hair
                    if mat[yy, xx] >= 0 and MAT_NAME[mat[yy, xx]].startswith('skin') and idx[yy, xx] > 0:
                        c0 = img[yy, xx][:3].astype(float); hcol = np.array(hx(RAMPS['hair_m'][2]), float)
                        img[yy, xx] = (*[int(v) for v in c0 * 0.68 + hcol * 0.32], 255)
                    continue
                col = FACE.get(ch)
                if col is None:   # material letter: '1'..'5' = ramp step of the pixel's own material
                    if ch.isdigit() and mat[yy, xx] >= 0: col = RAMPS[MAT_NAME[mat[yy, xx]]][int(ch)]
                    else: continue
                img[yy, xx] = (*hx(col), 255)
    # after the stamps: a skin pixel the stamps left alone with no same-colour 8-neighbour takes its neighbours' colour
    skin_cols = {hx(c) for k in RAMPS if k.startswith('skin') for c in RAMPS[k][2:]}
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            c = tuple(int(v) for v in img[y, x][:3])
            if img[y, x][3] == 0 or c not in skin_cols: continue
            nb = [tuple(int(v) for v in img[y + j, x + i][:3]) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and img[y + j, x + i][3]]
            if c in nb or not nb: continue
            img[y, x][:3] = max(set(nb), key=nb.count)
    return Image.fromarray(img, 'RGBA')

# ---------------------------------------------------------------- the figure
class Fig:
    """skeleton + outfit -> parts. facing S, N, W (E is W's geometry mirrored, then lit from the same top-left)."""
    def __init__(s, body, facing, frame=('idle', 0), outfit=None, hair=None):
        s.body, s.facing, s.frame, s.outfit, s.hair = body, facing, frame, outfit or {}, hair
        s.mir = facing == 'E'
        s.skin = 'skin_f' if body == 'f' else 'skin_m'
        s.parts = []; s.stamps = []; s.casts = []
        s.dy = 0
        s.hy = HEAD_UP[body]
    def X(s, x): return W - x if s.mir else x
    def P(s, pts, dy=0): return [(s.X(x), y + dy) for x, y in pts]
    def add(s, *a, **k):
        p = Part(*a, **k); s.parts.append(p); return p

def sole_of(mat_name):
    """shoes get a sole: the lowest 2 rows of each column, dark rubber under leather, pale crepe under canvas"""
    sole = 'crepe' if mat_name == 'canvas' else 'sole'
    def f(m):
        out = np.where(m, MAT_ID[mat_name], -1)
        for x in range(W):
            ys = np.nonzero(m[:, x])[0]
            if len(ys): out[ys[ys >= ys.max() - 1], x] = MAT_ID[sole]
        return out
    return f

def shine_band(cx, cy, rx, ry, r0, r1, hm, side=-1):
    """the crown's shine: a band on the lit upper left, locked to the head (no flicker); lock edges break it up"""
    u = (PX - cx) / rx; v = (PY - cy) / ry; rr = np.hypot(u, v)
    lit = (v < -0.3) & ((u * side) > -0.5)
    return np.where(hm & (rr > r0) & (rr < r1) & lit, 1, 0)

def mat_split(rules, default):
    """rules: list of (mask, mat) applied in order over the default"""
    def f(m):
        out = np.where(m, MAT_ID[default], -1)
        for mk, mt in rules: out = np.where(m & mk, MAT_ID[mt], out)
        return out
    return f

# ---- outfits: what covers which body zone (rows in the frame; the body's bob is added)
OUTFITS = {
    'base_f':  dict(top='base', top_kind='tee', hem=84, sleeve=0.36, bottom='base', bot_kind='knee', shoes='leather', belt=None),
    'base_m':  dict(top='base', top_kind='tee', hem=84, sleeve=0.36, bottom='base', bot_kind='knee', shoes='leather', belt=None),
    'plaid':   dict(top='plaid', top_kind='shirt', hem=83.5, sleeve=1.0, bottom='denim', bot_kind='long', shoes='leather', belt='leather', plaid=True),
    'crop':    dict(top='moss', top_kind='crop', hem=81, sleeve=0.16, bottom='wash', bot_kind='short', shoes='canvas', belt=None),
    'tee_m':   dict(top='mustard', top_kind='tee', hem=84.5, sleeve=0.36, bottom='denim', bot_kind='long', shoes='leather', belt='leather'),
}

def body_dims(body):
    if body == 'f':
        return dict(arm_x=14.8, arm_r=(2.8, 2.3), leg_x=5.6, thigh=5.2, shin=3.4)
    return dict(arm_x=17.2, arm_r=(3.2, 2.7), leg_x=6.0, thigh=5.0, shin=3.8)

def plaid_pattern(ox, oy, mask):
    """tartan locked to the torso (moves with it, never re-sampled): dark bands every 7 px, a thin light thread between"""
    lx = np.floor(PX - ox).astype(int); ly = np.floor(PY - oy).astype(int)
    bx = (lx % 7) < 2; by = (ly % 7) < 2
    thr = ((lx % 7) == 4) & ~by
    p = np.zeros((H, W), int); p -= (bx | by).astype(int); p -= (bx & by).astype(int); p += thr.astype(int)
    return np.where(mask, p, 0)

def fade_pattern(ox, oy, mask):
    """short faded hair: uneven vertical strokes 3-4 px long in the darker step, locked to the head (never noise)"""
    lx = np.floor(PX - ox).astype(int); ly = np.floor(PY - oy).astype(int)
    ph = (lx * 7) % 5; ln = 3 + (lx * 3) % 2
    stroke = ((lx % 3) == 0) & (((ly + ph) % (ln + 3)) < ln)
    return np.where(mask & stroke, -1, 0)

# head: front skull outline as half-widths by row (adult: the jaw tapers to a defined chin)
HEAD_F = {'f': [(32.6, 0), (33, 3.5), (34, 6.4), (35, 8.2), (36, 9.5), (38, 11.2), (40, 12.3), (42, 13.0), (44, 13.4), (46, 13.6), (48, 13.6),
                (50, 13.4), (52, 13.0), (54, 12.3), (56, 11.3), (58, 9.8), (60, 7.9), (61.5, 6.2), (62.6, 4.6), (63.3, 2.6)],
          'm': [(32.6, 0), (33, 3.6), (34, 6.2), (35, 8.0), (36, 9.3), (38, 10.9), (40, 11.9), (42, 12.4), (44, 12.7), (46, 12.8), (48, 12.8),
                (50, 12.7), (52, 12.6), (54, 12.4), (56, 12.2), (58, 11.8), (59.5, 11.2), (60.8, 10.0), (62, 8.2), (63, 6.6), (63.8, 5.4),
                (64.4, 5.0), (64.8, 3.2)]}
HEAD_UP = {'f': 0, 'm': -2}   # his head sits 2 px higher: 2-3 px of neck show under the jaw
# old (round 1) head space -> new head space, for the hair shapes drawn in round 1
def TX(x): return 48 + (x - 48) * 0.70
def TY(y): return 33 + (y - 36) * 0.72
def TS(L): return [(49 + (x - 48) * 0.72, TY(y)) for x, y in L]

# ---------------------------------------------------------------- front / back
def build_front(F, back=False):
    d = body_dims(F.body); o = F.outfit; skin = F.skin; dy = F.dy
    cx = 48.0
    prof = HEAD_F[F.body]
    hy = F.hy
    head_pts = [(cx - hw, y + hy) for y, hw in prof] + [(cx + hw, y + hy) for y, hw in prof[::-1]]
    hm = poly_mask(head_pts)
    F.headmask = hm
    F.add('head', hm, skin, n_ell(cx + 2.0, 47 + hy, 17, 21, 0.45) if not back else n_ell(cx - 3.0, 40 + hy, 15, 18, 0.55), 50, contour=2, bias=0.04)
    for sgn in (-1, 1):   # ears: solid shapes (a ring reads as a "0")
        ex = max(hw for _, hw in prof)
        em = ell_mask(cx + sgn * ex, 49.6 + hy, 1.9, 3.3) & ~hm
        F.add('ear', em, skin, n_ell(cx + sgn * (ex - 0.6), 49.4 + hy, 2.4, 3.4, 0.6), 49, contour=0)
    nw = 3.9 if F.body == 'f' else 5.0
    nm = poly_mask([(cx - nw, 57), (cx + nw, 57), (cx + nw + 0.4, 67), (cx - nw - 0.4, 67)])
    F.add('neck', nm, skin, n_cap((cx, 57), (cx, 67), nw + 0.4, nw + 0.4, 0.6), 30, contour=0, bias=-0.3)
    # torso: shoulders 65, waist 80, hips 88, crotch 92
    if F.body == 'f':
        tp = [(8.0, 64.6), (11.6, 65.8), (13.2, 67.6), (13.0, 70), (12.4, 73), (11.8, 76), (10.2, 79), (9.8, 81), (10.8, 84), (12.6, 87), (13.4, 89.6), (13.4, 92.4)]
    else:
        tp = [(9.2, 64.6), (14.0, 65.6), (15.8, 67.6), (15.6, 70.5), (14.8, 74), (13.8, 78), (12.8, 81), (12.6, 85), (12.6, 92.4)]
    tm = poly_mask([(cx - a, b + dy) for a, b in tp] + [(cx + a, b + dy) for a, b in tp[::-1]])
    if o['bot_kind'] == 'short':   # shorts, not a skirt: the crotch splits the two legs
        tm &= ~poly_mask([(cx - 1.6, 93), (cx - 0.5, 89.4 + dy), (cx + 0.5, 89.4 + dy), (cx + 1.6, 93)])
    top, bot = o['top'], o['bottom']; hem = o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['top_kind'] == 'crop': rules = [(PY >= hem, skin), (PY >= 84 + dy, bot)]
    if o.get('belt'): rules.append(((PY >= hem) & (PY < hem + 2.2), o['belt']))
    if not back:
        if o['top_kind'] == 'crop':
            rules.insert(0, (poly_mask([(cx - 7.6, 64.2), (cx + 7.6, 64.2), (cx + 6.4, 68), (cx + 4.0, 70.6), (cx + 1.0, 72.4), (cx - 1.0, 72.4),
                                        (cx - 4.0, 70.6), (cx - 6.4, 68)]), skin))
        elif o['top_kind'] == 'tee':
            rules.insert(0, (poly_mask([(cx - 5, 64.2), (cx + 5, 64.2), (cx + 2.8, 67.4), (cx - 2.8, 67.4)]), skin))
        else:
            rules.insert(0, (poly_mask([(cx - 4, 64.2), (cx + 4, 64.2), (cx + 0.6, 69.4), (cx - 0.6, 69.4)]), skin))
    pat = None
    if o.get('plaid'): pat = plaid_pattern(cx - 0.5, 65 + dy, tm & (PY < hem))
    if o['top_kind'] == 'crop':   # a ribbed hem: the last two rows a step darker
        pat = np.where(tm & (PY >= hem - 2) & (PY < hem), -1, 0)
    F.add('torso', tm, mat_split(rules, top), n_dome(tm, R=7, f=0.55), 40, contour=1, pattern=pat)
    if o['top_kind'] == 'shirt' and not back:   # collar wings either side of the V, a placket line
        for sgn in (-1, 1):
            cm = poly_mask([(cx + sgn * 0.6, 69.4), (cx + sgn * 5.2, 64.0), (cx + sgn * 7.0, 65.6), (cx + sgn * 2.6, 70.0)])
            F.add('collar', cm, top, n_ell(cx + sgn * 3.5, 66, 6, 6, 0.4), 42, contour=1, bias=0.25)
        F.stamps.append(('tok', int(cx), 70 + dy, [['1']] * 13, False))
    if F.body == 'f' and not back:   # the bust: large, natural, the fullness low, soft forms blended into the chest
        tn = n_dome(tm, R=7, f=0.55); tn = tn / np.maximum(1e-6, np.linalg.norm(tn, axis=0))
        for sgn in (-1, 1):
            bx, by = cx + sgn * 5.2, 74.4 + dy
            bm = (ell_mask(bx, by, 5.8, 4.3) | ell_mask(bx - sgn * 0.5, by - 2.2, 5.0, 3.2)) & tm
            br = [(PY < 70.9 + dy, skin)] if o['top_kind'] == 'crop' else []
            nb = n_ell(bx, by - 1.0, 6.0, 5.4, 0.85 if o['top_kind'] != 'crop' else 0.6); nb = nb / np.maximum(1e-6, np.linalg.norm(nb, axis=0))
            F.add('bust', bm, mat_split(br, top), 0.72 * nb + 0.28 * tn, 41, contour=0,
                  pattern=(plaid_pattern(cx - 0.5, 65 + dy, bm) if o.get('plaid') else None))
        F.casts.append((('bust',), 0, 1, ('torso',), 1))
        if o['top_kind'] == 'crop':   # the cleavage: one soft shadow line, never a hard streak
            F.stamps.append(('tok', int(cx) - 1, 68 + dy, [list(".2"), list("2."), list("2."), list(".2")], False))
    for sgn in (-1, 1):   # arms hang beside the torso; sleeves by length along the arm
        s0 = (cx + sgn * (d['arm_x'] - 1.6), 67.6 + dy); e0 = (cx + sgn * (d['arm_x'] + 0.2), 78.6 + dy); w0 = (cx + sgn * (d['arm_x'] + 0.4), 88.6 + dy)
        r0, r1 = d['arm_r']
        am = cap_mask(s0, e0, r0 + 0.3, r0) | cap_mask(e0, w0, r0 - 0.2, r1)
        sl = o['sleeve']
        F.add('arm', am, (lambda m, s=s0, w=w0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, skin)] if sl < 1 else [], top)(m)),
              n_limb([s0, e0, w0], [r0 + 0.3, r0, r1], 0.9), 45, contour=1)
        F.add('hand', ell_mask(w0[0], 91.8 + dy, 2.6, 3.2), skin, n_ell(w0[0], 91.4 + dy, 2.9, 3.6, 0.9), 46, contour=1).nocontour = ('arm',)
    bk = o['bot_kind']
    for sgn in (-1, 1):
        h0 = (cx + sgn * d['leg_x'], 87.5 + dy); k0 = (cx + sgn * (d['leg_x'] + 0.1), 101.5); a0 = (cx + sgn * (d['leg_x'] + 0.5), 114.5)
        lm = cap_mask(h0, k0, d['thigh'], d['thigh'] - 0.8) | cap_mask(k0, a0, d['shin'] + 0.3, d['shin'] - 0.5)
        def legmat(m, h0=h0, a0=a0):
            t, _, _ = seg_param(h0, a0)
            if bk == 'long': return mat_split([], bot)(m)
            if bk == 'knee': return mat_split([(t > 0.5, skin)], bot)(m)
            return mat_split([(t > 0.25, skin)], bot)(m)
        tl, _, _ = seg_param(h0, a0)
        lpat = np.where(lm & (tl > 0.19) & (tl <= 0.25), -1, 0) if bk == 'short' else None   # each leg opening hemmed
        F.add('leg', lm, legmat, n_limb([h0, k0, a0], [d['thigh'], d['thigh'] - 0.8, d['shin'] - 0.5], 0.8), 20 + (1 if sgn > 0 else 0), contour=1, pattern=lpat)
        ax = a0[0]
        sm = (ell_mask(ax, 118.6, 4.2, 2.9) | ell_mask(ax, 116.8, 3.5, 2.3)) if back else (ell_mask(ax + sgn * 0.4, 118.4, 4.4, 3.0) | ell_mask(ax, 116.2, 3.4, 2.2))
        F.add('shoe', sm, sole_of(o['shoes']), n_ell(ax, 116.5, 5, 5, 0.9), 25, contour=2)
    F.casts.append((('head', 'ear'), 1, 2, ('neck', 'torso', 'bust', 'collar'), 1))
    F.casts.append((('arm', 'hand'), 1, 1, ('torso', 'bust'), 1))
    if not back: face_front(F, cx)

def face_front(F, cx):
    """an adult face: eyes at half the head's height, one eye-width apart; a nose, a mouth, a jaw"""
    f = F.body == 'f'; ir = 'f' if f else 'm'
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    tok = lambda rows: [[(m[ch] if ch in m else ch) for ch in r] for r in rows]
    g = ["LLLLL.", "LLaPGL", ".WbPbw", "..ccc."] if f else [".LLLL.", ".LaPGL", ".WbPbw", "..ccc."]
    F.stamps.append(('tok', 39, 47 + F.dy + F.hy, tok(g), False))
    F.stamps.append(('tok', 96 - 39 - 6, 47 + F.dy + F.hy, tok(g), True))
    bL = ["..lll.", ".l...."] if f else [".lllll", "llllll"]   # his: thick and straight
    by = 44 if f else 43
    F.stamps.append(('tok', 39, by + F.dy + F.hy, tok(bL), False))
    F.stamps.append(('tok', 96 - 39 - 6, by + F.dy + F.hy, tok(bL), True))
    F.stamps.append(('tok', 48, 51 + F.dy + F.hy, [list(".2"), list(".2"), list("22")], False))           # nose: shade on the right
    F.stamps.append(('tok', 46, 57 + F.dy + F.hy, [list("rrrr")] + ([list(".RR.")] if f else []), False))   # mouth
    if f:
        k = 'kf'; bl = [[k, k, '.'], [k, k, k]]
        F.stamps.append(('tok', 37, 52 + F.dy, bl, False)); F.stamps.append(('tok', 96 - 37 - 3, 52 + F.dy, bl, True))
    else:   # the cheekbone's shadow on the shaded side, and stubble: one soft shade along the jaw (never dots)
        F.stamps.append(('tok', 57, 51 + F.dy + F.hy, [list("2."), list("22"), list(".2"), list(".2")], False))
        stubble(F, F.headmask, 56.5 + F.hy, (45, 51, 54.5 + F.hy, 56.5 + F.hy))

def stubble(F, hm, y0, mouth):
    """stubble: one soft shade in a band along the jaw and over the chin (2 px in from the outline), never a mask or dots"""
    pad = np.pad(hm, 1); inner = hm & pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:]
    pad2 = np.pad(inner, 3); deep = inner.copy()
    for i in range(-3, 4):
        for j in range(-3, 4):
            if i * i + j * j <= 9: deep &= pad2[3 + j:3 + j + H, 3 + i:3 + i + W]
    mx0, mx1, my0, my1 = mouth
    m = inner & ~deep & (PY >= y0 + 1) & ~((PX >= mx0) & (PX < mx1) & (PY >= my0) & (PY < my1))
    pm = np.pad(m, 1); nb = sum(pm[1 + j:1 + j + H, 1 + i:1 + i + W].astype(int) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j)
    m |= inner & (nb >= 5) & (PY >= y0)   # no lone skin pixel left inside the band
    ys, xs = np.nonzero(m)
    for y, x in zip(ys, xs):
        F.stamps.append(('tok', int(x), int(y), [['~']], False))

def draw(F):
    if F.facing in ('S', 'N'): build_front(F, back=F.facing == 'N')
    else: build_side(F)
    if F.hair:
        d0 = F.dy; F.dy = d0 + F.hy; HAIRS[F.hair](F); F.dy = d0
    return render(F.parts, [(x, y, rows, mir) for kind, x, y, rows, mir in F.stamps], F.casts)

# ---------------------------------------------------------------- side (W; E mirrors the geometry and is lit again)
WALK = {   # per frame: body dy, near leg (ankle x offset from the hip, lift), far leg, near arm swing, far arm swing
    0: dict(dy=1, nl=(-10.0, 0), fl=(9.6, 1.8), na=1, fa=-1),
    1: dict(dy=-1, nl=(-2.4, 0), fl=(7.4, 5.0), na=0.25, fa=-0.25),
    2: dict(dy=1, nl=(9.6, 1.8), fl=(-10.0, 0), na=-1, fa=1),
    3: dict(dy=-1, nl=(7.4, 5.0), fl=(-2.4, 0), na=-0.25, fa=0.25),
}

def leg_ik(hip, ank, L1=14.2, L2=13.9, fwd=-1):
    """two-bone leg: the knee bends toward the facing (fwd -1 = left)"""
    dx, dy = ank[0] - hip[0], ank[1] - hip[1]; D = max(1e-3, np.hypot(dx, dy)); D2 = min(D, L1 + L2 - 0.01)
    a = (L1 * L1 - L2 * L2 + D2 * D2) / (2 * D2); hgt = np.sqrt(max(0, L1 * L1 - a * a))
    mx, my = hip[0] + a * dx / D, hip[1] + a * dy / D
    return (mx + fwd * hgt * dy / D, my - fwd * hgt * dx / D)

def build_side(F):
    d = body_dims(F.body); o = F.outfit; skin = F.skin
    kind, fi = F.frame
    wk = WALK[fi] if kind == 'walk' else dict(dy=0, nl=(0.0, 0), fl=(1.6, 0), na=0, fa=0)
    dy = wk['dy']; F.dy = dy
    X = F.X
    hp = [(48, 32.6), (54.6, 33.4), (59.4, 36), (62.2, 40), (63.2, 45), (62.8, 50), (61.4, 54.4), (58.6, 58.2), (55, 60.6), (50.6, 62.4),
          (46, 63.4), (42.4, 63.8), (40.6, 63.1), (39.8, 61.8), (40.0, 60.4), (39.4, 59.4), (39.0, 58.3), (39.4, 57.3), (38.8, 56.3),
          (37.6, 55.3), (36.4, 54.0), (36.9, 52.4), (37.7, 51.0), (37.6, 49.2), (37.4, 47.0), (37.9, 43.0), (40.0, 38.2), (43.4, 34.6)]
    if F.body == 'm':
        hp = [(48, 32.6), (54.6, 33.4), (59.4, 36), (62.2, 40), (63.2, 45), (62.8, 50), (61.6, 54.6), (59.4, 58.6), (56, 61.2), (51, 63.2),
              (46, 64.0), (42.4, 64.2), (40.4, 63.6), (39.6, 62.2), (39.8, 60.6), (39.2, 59.6), (38.9, 58.4), (39.3, 57.4), (38.6, 56.4),
              (37.4, 55.4), (36.2, 54.0), (36.8, 52.4), (37.6, 51.0), (37.4, 49.2), (37.0, 46.6), (37.6, 43.0), (39.8, 38.2), (43.4, 34.6)]
    hy = F.hy
    hm = poly_mask(F.P(hp, dy + hy)); F.headmask = hm
    F.add('head', hm, skin, n_ell(X(45), 47 + dy + hy, 17, 21, 0.4), 50, contour=2, bias=0.06 + (0.06 if F.mir else 0))
    F.add('ear', ell_mask(X(51.4), 49.6 + dy + hy, 2.2, 3.3), skin, n_ell(X(51.0), 49.2 + dy + hy, 2.6, 3.6, 0.7), 51, contour=0)
    nm = poly_mask(F.P([(44.5, 57), (52, 57), (53.2, 67), (43.6, 67)], dy))
    F.add('neck', nm, skin, n_cap((X(48.5), 57 + dy), (X(48.5), 67 + dy), 5, 5, 0.6), 30, contour=0, bias=-0.3)
    if F.body == 'f':
        tp = [(43, 65), (51.5, 64.6), (54.6, 66.6), (55.6, 71), (54.8, 77), (54, 82), (55.8, 86.5), (56, 92.4), (41.6, 92.4), (41.8, 87),
              (42.6, 83), (42.4, 80.6), (40.6, 79.6), (38.8, 78.2), (37.8, 75.8), (38.1, 73.2), (39.4, 70.4), (41.4, 67.4)]
    else:
        tp = [(42.4, 65), (52, 64.6), (55.6, 66.6), (56.4, 72), (55.2, 79), (54.6, 85), (55.2, 92.4), (41.6, 92.4), (41.8, 86), (41.2, 79),
              (40.6, 72), (41.2, 67.4)]
    tm = poly_mask(F.P(tp, dy))
    top, bot = o['top'], o['bottom']; hem = o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['top_kind'] == 'crop': rules = [(PY >= hem, skin), (PY >= 84 + dy, bot)]
    if o.get('belt'): rules.append(((PY >= hem) & (PY < hem + 2.2), o['belt']))
    if o['top_kind'] == 'crop':
        rules.insert(0, (poly_mask(F.P([(43, 64.2), (48, 64.2), (45.6, 68.6), (42, 71.4), (39.0, 72.0), (39.8, 68)], dy)), skin))
    pat = plaid_pattern(X(48) - 0.5, 65 + dy, tm & (PY < hem)) if o.get('plaid') else None
    if o['top_kind'] == 'crop': pat = np.where(tm & (PY >= hem - 2) & (PY < hem), -1, 0)
    F.add('torso', tm, mat_split(rules, top), n_dome(tm, R=7, f=0.55), 40, contour=1, pattern=pat)
    bk = o['bot_kind']
    for which, hipx, (ox, lift), z, sh in (('far', 50.2, wk['fl'], 18, -1), ('near', 48.6, wk['nl'], 22, 0)):
        hip = (hipx, 87.6 + dy); ank = (hip[0] + ox, 115.4 - lift)
        kn = leg_ik(hip, ank, fwd=-1)
        h0, k0, a0 = (X(hip[0]), hip[1]), (X(kn[0]), kn[1]), (X(ank[0]), ank[1])
        th, sn = d['thigh'] - 0.4, d['shin']
        lm = cap_mask(h0, k0, th, th - 0.8) | cap_mask(k0, a0, sn, sn - 0.6)
        def legmat(m, h0=h0, k0=k0, a0=a0, th=th, sn=sn):
            t1, _, _ = seg_param(h0, k0); t2, _, _ = seg_param(k0, a0)
            on_shin = cap_mask(k0, a0, sn, sn - 0.6) & ~cap_mask(h0, k0, th, th - 0.8)
            tt = np.where(on_shin, 0.5 + 0.5 * t2, 0.5 * t1)
            if bk == 'long': return mat_split([], bot)(m)
            if bk == 'knee': return mat_split([(tt > 0.5, skin)], bot)(m)
            return mat_split([(tt > 0.25, skin)], bot)(m)
        lpat = None
        if bk == 'short':
            t1, _, _ = seg_param(h0, k0); lpat = np.where(lm & (0.5 * t1 > 0.19) & (0.5 * t1 <= 0.25), -1, 0)
        F.add('leg_' + which, lm, legmat, n_limb([h0, k0, a0], [th, th - 0.8, sn - 0.6], 0.8), z, contour=1, shift=sh, pattern=lpat)
        heel = (ank[0] + 2.4, ank[1] + 2.6); toe = (ank[0] - 6.2, ank[1] + 3.2)
        if lift > 0.5 and ox > 0 and lift < 2.5: heel = (ank[0] + 2.4, ank[1] + 1.2); toe = (ank[0] - 5.4, ank[1] + 4.0)
        if lift > 2.5: heel = (ank[0] + 2.4, ank[1] + 0.8); toe = (ank[0] - 4.6, ank[1] + 4.2)   # heel up, toe hanging
        if ox < -5: heel = (ank[0] + 2.0, ank[1] + 3.0); toe = (ank[0] - 6.2, ank[1] + 2.0)
        sm = cap_mask((X(heel[0]), heel[1]), (X(toe[0]), toe[1]), 2.8, 2.4) | ell_mask(X(ank[0]), ank[1] + 0.8, 2.9, 2.5)
        F.add('shoe_' + which, sm, sole_of(o['shoes']), n_cap((X(heel[0]), heel[1] - 1.5), (X(toe[0]), toe[1] - 1.5), 4, 3.5, 0.9), z + 1, contour=2, shift=sh)
    for which, swing, z, sh, sx in (('far', wk['fa'], 15, -1, 50.2), ('near', wk['na'], 46, 0, 48.6)):
        s0 = (sx, 67.8 + dy); ang = swing * 0.42
        e0 = (s0[0] + np.sin(ang) * 11.0, s0[1] + np.cos(ang) * 11.0)
        ang2 = ang * 1.25 + (-0.18 if swing < 0 else 0.0)
        w0 = (e0[0] + np.sin(ang2) * 9.6, e0[1] + np.cos(ang2) * 9.6)
        S0, E0, W0 = (X(s0[0]), s0[1]), (X(e0[0]), e0[1]), (X(w0[0]), w0[1])
        r0, r1 = d['arm_r']
        am = cap_mask(S0, E0, r0 + 0.3, r0) | cap_mask(E0, W0, r0 - 0.2, r1)
        sl = o['sleeve']
        mf = (lambda m, s=S0, w=W0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, skin)] if sl < 1 else [], top)(m))
        F.add('arm_' + which, am, mf, n_limb([S0, E0, W0], [r0 + 0.3, r0, r1], 0.9), z, contour=1, shift=sh)
        hc = (w0[0] + np.sin(ang2) * 2.6, w0[1] + np.cos(ang2) * 2.6)
        F.add('hand_' + which, ell_mask(X(hc[0]), hc[1], 2.5, 3.1), skin, n_ell(X(hc[0]), hc[1] - 0.4, 2.8, 3.5, 0.9), z + 1, contour=1, shift=sh).nocontour = ('arm_' + which,)
    F.casts.append((('head', 'ear'), 1 if not F.mir else -1, 2, ('neck', 'torso'), 1))
    F.casts.append((('arm_near', 'hand_near'), 1 if not F.mir else -1, 1, ('torso',), 1))
    face_side(F)

def face_side(F):
    f = F.body == 'f'; ir = 'f' if f else 'm'
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    g = ["...L", "LLLL", "PaW.", "bcw."] if f else ["....", ".LLL", "PaW.", "bcw."]
    tok = [[(m[ch] if ch in m else ch) for ch in r] for r in g]
    dy = F.dy + F.hy
    def sx(x, w): return (W - x - w) if F.mir else x
    F.stamps.append(('tok', sx(38, 4), 46 + dy, tok, F.mir))
    if not f:
        stubble(F, F.headmask & ((PX < F.X(52)) if not F.mir else (PX >= F.X(52))), 57 + dy, (min(F.X(38), F.X(41)), max(F.X(38), F.X(41)) + 1, 57.5 + dy, 59.5 + dy))
    br = [".lll"] if f else ["llll", "llll"]
    F.stamps.append(('tok', sx(38, 4), 44 + dy, [list(r) for r in br], F.mir))
    F.stamps.append(('tok', sx(39, 2), 58 + dy, [list("rr")] + ([list("R.")] if f else []), F.mir))
    if f: F.stamps.append(('tok', sx(41, 3), 52 + dy, [['kf', 'kf', '.'], ['kf', 'kf', 'kf']], F.mir))

# ---------------------------------------------------------------- hair (round 1 shapes, carried into the adult head space)
def hair_lob(F):
    """female: a jaw-to-shoulder bob, side part on her right, fringe swept across"""
    dy = F.dy; fac = F.facing
    if fac in ('S', 'N'):
        cx = 48
        cap = [(48, 32.6), (55, 33.4), (61, 36), (65.6, 40.6), (68.4, 47), (69.6, 54), (69.8, 62), (70.2, 70), (70.6, 76.5), (69.2, 80.6),
               (67.2, 81.6), (65.8, 79.6), (64.4, 81.4), (62.4, 79.2), (61.4, 74), (62.2, 66), (62.4, 58), (61, 51.5), (58.6, 49),
               (56, 50.6), (53.2, 48.8), (50.6, 51), (47, 50.4), (43.6, 53.4), (40, 52.2), (37.4, 54.6), (35.6, 54), (34.2, 59),
               (34, 66), (34.6, 74), (35.6, 79.2), (33.6, 81.6), (32.2, 79.6), (30.6, 81.8), (28.4, 80.8), (26.6, 77), (26.2, 70),
               (26.4, 62), (26.6, 54), (27.8, 47), (30.6, 40.6), (35, 36), (41, 33.4)]
        if fac == 'N':
            cap = [(48, 32.6), (55, 33.4), (61, 36), (65.6, 40.6), (68.4, 47), (69.6, 54), (69.8, 62), (70.2, 70), (70.6, 76.5), (69.4, 81),
                   (66.6, 82.4), (64.6, 80.6), (61.6, 82.8), (58.4, 81), (55, 83.2), (51.6, 81.4), (48, 83.4), (44.4, 81.4), (41, 83.2),
                   (37.6, 81), (34.4, 82.8), (31.4, 80.6), (28.6, 82.4), (26.6, 81), (26.2, 70), (26.4, 62), (26.6, 54), (27.8, 47),
                   (30.6, 40.6), (35, 36), (41, 33.4)]
        hm = poly_mask([(TX(x), TY(y) + dy) for x, y in cap])
        # locks: split the mass into strands so it shades as bundles
        locks = []
        if fac == 'S':
            locks = [  # (polygon) each a bundle
                [(26.4, 54), (27.8, 47), (30.6, 40.6), (35, 36), (41, 33.4), (44, 34), (38, 41), (34, 49), (32.6, 60), (33.6, 72), (35.6, 79.2), (33.6, 81.6), (32.2, 79.6), (30.6, 81.8), (28.4, 80.8), (26.6, 77), (26.2, 70), (26.4, 62)],
                [(44, 34), (48, 32.6), (55, 33.4), (52, 38), (46, 44), (41, 51), (40, 52.2), (37.4, 54.6), (35.6, 54), (34, 49), (38, 41)],
                [(55, 33.4), (61, 36), (60, 41), (57, 46), (56, 50.6), (53.2, 48.8), (50.6, 51), (47, 50.4), (43.6, 53.4), (40, 52.2), (41, 51), (46, 44), (52, 38)],
                [(61, 36), (65.6, 40.6), (68.4, 47), (69.6, 54), (69.8, 62), (70.2, 70), (70.6, 76.5), (69.2, 80.6), (67.2, 81.6), (65.8, 79.6), (64.4, 81.4), (62.4, 79.2), (61.4, 74), (62.2, 66), (62.4, 58), (61, 51.5), (58.6, 49), (56, 50.6), (57, 46), (60, 41)],
            ]
        else:
            locks = [
                [(26.2, 70), (26.4, 62), (26.6, 54), (27.8, 47), (30.6, 40.6), (35, 36), (41, 33.4), (44, 34), (39, 44), (36.5, 58), (36.2, 72), (37.6, 81), (34.4, 82.8), (31.4, 80.6), (28.6, 82.4), (26.6, 81)],
                [(44, 34), (48, 32.6), (52, 33.2), (50, 44), (48.8, 60), (48, 83.4), (44.4, 81.4), (41, 83.2), (37.6, 81), (36.2, 72), (36.5, 58), (39, 44)],
                [(52, 33.2), (55, 33.4), (61, 36), (60.4, 44), (59.8, 60), (60, 72), (61.6, 82.8), (58.4, 81), (55, 83.2), (51.6, 81.4), (48, 83.4), (48.8, 60), (50, 44)],
                [(61, 36), (65.6, 40.6), (68.4, 47), (69.6, 54), (69.8, 62), (70.2, 70), (70.6, 76.5), (69.4, 81), (66.6, 82.4), (64.6, 80.6), (61.6, 82.8), (60, 72), (59.8, 60), (60.4, 44)],
            ]
        band = shine_band(47.3, 46 + dy, 15, 16, 0.70, 0.86, hm)
        for k, L in enumerate(locks):
            lm = poly_mask([(TX(x), TY(y) + dy) for x, y in L]) & hm
            F.add('hair', lm, 'hair_f', n_dome(lm, R=3.4, f=0.9) + n_ell(48, 43 + dy, 17, 22, 0.8) * 0.9, 60 + k * 0.01, contour=1, mincl=4, pattern=band)
        # behind the head: the mass that shows beside the neck (front view)
        if fac == 'S':
            bm = poly_mask([(TX(x), TY(y) + dy) for x, y in [(30, 60), (66, 60), (66.5, 80), (60, 81), (36, 81), (29.5, 80)]])
            F.add('hairback', bm, 'hair_f', n_ell(48, 53 + dy, 14, 13, 0.6), 29, contour=0, shift=-1)
        F.casts.append((('hair',), 1, 2, ('head',), 1))
        for p in F.parts:
            if p.name == 'hair': p.nocontour = ('hair',)
        # the shine: one broken arc across the crown, upper left (hand-placed pixels)
        shine = [(37, 40, "455"), (35, 41, "45"), (40, 39, "544"), (33, 43, "4"), (44, 37.6, "44")]
        if fac == 'S':
            F.stamps.append(('tok', 38, 36 + dy, [list("..4455"), list(".455.."), list("44....")], False))
            F.stamps.append(('tok', 47, 34 + dy, [list("445")], False))
            F.stamps.append(('tok', 56, 36 + dy, [list("44"), list(".44")], False))
        else:
            F.stamps.append(('tok', 40, 36 + dy, [list("..445"), list("4455."), list("4....")], False))
            F.stamps.append(('tok', 51, 35 + dy, [list("445"), list(".44")], False))
    else:
        X = F.X
        cap = [(30.4, 46), (33.4, 40), (38.6, 35.8), (45, 33.4), (52, 33), (59, 34.8), (64.6, 38.6), (68.4, 44.4), (70.4, 52), (70.6, 60),
               (70.4, 68), (69.8, 75), (68.6, 81.6), (65.4, 82.6), (63.4, 80.6), (60.4, 83), (57, 81.2), (53.8, 83.2), (50.6, 81.4),
               (47.6, 82.4), (45.4, 79.6), (44.6, 72), (44.6, 64), (43, 57.5), (40.4, 53.8), (37.4, 52.4), (35.4, 54.4), (33.6, 52.6),
               (31.2, 54), (30.2, 50.8)]
        hm = poly_mask(F.P(TS(cap), dy))
        locks = [
            [(30.4, 46), (33.4, 40), (38.6, 35.8), (45, 33.4), (48, 34), (44, 39), (40.5, 46), (40.4, 53.8), (37.4, 52.4), (35.4, 54.4), (33.6, 52.6), (31.2, 54), (30.2, 50.8)],
            [(48, 34), (52, 33), (59, 34.8), (55, 40), (50.5, 48), (47.6, 58), (47.4, 70), (47.6, 82.4), (45.4, 79.6), (44.6, 72), (44.6, 64), (43, 57.5), (40.4, 53.8), (40.5, 46), (44, 39)],
            [(59, 34.8), (64.6, 38.6), (62, 44), (58.4, 52), (56.6, 64), (56.6, 76), (57, 81.2), (53.8, 83.2), (50.6, 81.4), (47.6, 82.4), (47.4, 70), (47.6, 58), (50.5, 48), (55, 40)],
            [(64.6, 38.6), (68.4, 44.4), (70.4, 52), (70.6, 60), (70.4, 68), (69.8, 75), (68.6, 81.6), (65.4, 82.6), (63.4, 80.6), (60.4, 83), (57, 81.2), (56.6, 76), (56.6, 64), (58.4, 52), (62, 44)],
        ]
        band = shine_band(X(51), 46 + dy, 15, 16, 0.70, 0.86, hm, side=(1 if F.mir else -1))
        for k, L in enumerate(locks):
            lm = poly_mask(F.P(TS(L), dy)) & hm
            F.add('hair', lm, 'hair_f', n_dome(lm, R=3.4, f=0.9) + n_ell(X(52), 43 + dy, 17, 22, 0.8) * 0.9, 60 + k * 0.01, contour=1, mincl=4, pattern=band)
        for p in F.parts:
            if p.name == 'hair': p.nocontour = ('hair',)
        F.casts.append((('hair',), 1 if not F.mir else -1, 2, ('head', 'neck', 'ear'), 1))
        sx = (lambda x, w: W - x - w) if F.mir else (lambda x, w: x)
        F.stamps.append(('tok', sx(41, 6), 34 + dy, [list("..4455"), list("4455.."), list("4.....")], F.mir))
        F.stamps.append(('tok', sx(51, 3), 33 + dy, [list("445")], F.mir))

def hair_hawk(F):
    """male: a faux hawk. Short faded sides (short dark hair, never bare skin), a crest down the middle of the top whose
    spikes lead toward where he faces: up and forward over the brow, lower toward the crown."""
    dy = F.dy; fac = F.facing
    if fac in ('S', 'N'):
        # faded sides + top cap
        if fac == 'S':
            capp = [(29.8, 56), (29.6, 50), (31, 44.6), (34.4, 39.6), (40, 36), (48, 34.6), (56, 36), (61.6, 39.6), (65, 44.6), (66.4, 50),
                    (66.2, 56), (64.6, 57.4), (63.2, 52), (60.2, 48.6), (56, 47.6), (52, 48.4), (48, 47.2), (44, 48.4), (40, 47.6),
                    (35.8, 48.6), (32.8, 52), (31.4, 57.4)]
        else:
            capp = [(29.8, 62), (29.6, 50), (31, 44.6), (34.4, 39.6), (40, 36), (48, 34.6), (56, 36), (61.6, 39.6), (65, 44.6), (66.4, 50),
                    (66.2, 62), (64.4, 67.6), (60, 71.2), (55, 72.8), (52, 71.6), (48, 73), (44, 71.6), (41, 72.8), (36, 71.2), (31.6, 67.6)]
        cm = poly_mask([(TX(x), TY(y) + dy) for x, y in capp])
        F.add('fade', cm, 'hair_m', n_dome(cm, R=3.8, f=0.7) + n_ell(48, 44.5 + dy, 15.5, 19, 0.8), 58, contour=1, shift=-1, mincl=3, pattern=fade_pattern(48, 33 + dy, cm))
        # the crest: one ridge in three locks, shallow notches (deep ones read as a crown); the middle lock tallest
        if fac == 'S':
            crest = [
                [(39.4, 47.6), (38.8, 40), (39.6, 35), (41.2, 31.6), (42.8, 30.6), (44.2, 32.6), (44.6, 40), (44.4, 47.8)],
                [(44.2, 32.6), (45.6, 29.4), (48.2, 25.8), (50.2, 28.8), (51.6, 31.4), (51.6, 40), (51.8, 47.6), (44.4, 47.8), (44.6, 40)],
                [(51.6, 31.4), (53.6, 30), (55.4, 30.8), (56.6, 34.6), (57.2, 40), (56.6, 47.6), (51.8, 47.6), (51.6, 40)],
            ]
        else:
            crest = [
                [(42, 36), (42.6, 31.6), (44.6, 29.6), (46.4, 31.2), (48.2, 27.8), (48.4, 40), (48, 62), (44, 56), (42.6, 46)],
                [(48.2, 27.8), (50, 31), (51.8, 29.8), (53.6, 32), (54, 36), (53.4, 46), (52, 56), (48, 62), (48.4, 40)],
            ]
        for k, L in enumerate(crest):
            lm = poly_mask([(TX(x), TY(y) + dy) for x, y in L])
            F.add('crest', lm, 'hair_m', n_dome(lm, R=2.6, f=1.0) + n_ell(48, 39 + dy, 10, 16, 0.8) * 0.8, 62 + k * 0.01, contour=1, mincl=3)
        for p in F.parts:
            if p.name in ('crest',): p.nocontour = ('crest',)
        F.casts.append((('crest', 'fade'), 1, 2, ('head',), 1))
        if fac == 'S':
            F.stamps.append(('tok', 47, 28 + dy, [list("..5"), list(".45"), list(".4."), list("44.")], False))
            F.stamps.append(('tok', 42, 31 + dy, [list(".4"), list("4."), list("4.")], False))
        else:
            F.stamps.append(('tok', 45, 30 + dy, [list("..4"), list(".44"), list("44.")], False))
    else:
        X = F.X
        capp = [(32.6, 48), (34, 42.6), (38, 38.4), (44, 36), (51, 35.2), (58, 36.4), (63.4, 40), (66.8, 45.6), (68, 52), (67.6, 59), (66, 64.6),
                (63, 69.6), (59.6, 71.4), (57, 70), (56.6, 66), (57.2, 58.4), (55.8, 55), (52, 54.4), (48.4, 57.6), (47, 60.6), (45, 60),
                (44.6, 54.4), (42, 51), (38.4, 50), (35, 51.6)]
        cm = poly_mask(F.P(TS(capp), dy))
        F.add('fade', cm, 'hair_m', n_dome(cm, R=3.8, f=0.7) + n_ell(X(52), 44.5 + dy, 16, 19, 0.8), 58, contour=1, shift=-1, mincl=3, pattern=fade_pattern(48, 33 + dy, cm))
        # crest in profile: every lock leans FORWARD (its tip over its front edge, a long slope behind it), tallest over the
        # brow, lower toward the crown. Mirrored geometry for E, so the tips always lead the way he faces.
        crest = [
            [(34.2, 46), (32.8, 40.2), (31.6, 35.2), (29.4, 30.0), (32.4, 30.4), (33.4, 27.4), (36.4, 28.6), (38.4, 27.2), (42.2, 29.4),
             (44.2, 28.8), (46.2, 30.4), (48.6, 45.8), (40, 46.4)],
            [(46.2, 30.4), (48.4, 31.6), (50.6, 31.2), (55, 34.4), (57, 34.2), (60.6, 38.2), (63.4, 42.8), (58, 45), (48.6, 45.8)],
        ]
        for k, L in enumerate(crest):
            lm = poly_mask(F.P(TS(L), dy))
            F.add('crest', lm, 'hair_m', n_dome(lm, R=2.6, f=1.0) + n_ell(X(47.5), 39 + dy, 11.5, 16, 0.8) * 0.8, 62 - k * 0.01, contour=1, mincl=3)
        for p in F.parts:
            if p.name in ('crest',): p.nocontour = ('crest',)
        F.casts.append((('crest', 'fade'), 1 if not F.mir else -1, 2, ('head', 'ear'), 1))
        sx = (lambda x, w: W - x - w) if F.mir else (lambda x, w: x)
        F.stamps.append(('tok', sx(37, 6), 29 + dy, [list("45...."), list(".444.."), list("...44.")], F.mir))
        F.stamps.append(('tok', sx(44, 5), 31 + dy, [list("44..."), list("..44."), list("....4")], F.mir))


HAIRS = {'lob': hair_lob, 'hawk': hair_hawk}

# ---------------------------------------------------------------- outputs
def frame(body, facing, outfit, hair, kind='idle', fi=0):
    F = Fig(body, facing, (kind, fi), OUTFITS[outfit], hair)
    if kind == 'walk' and facing in ('W', 'E'): pass
    return draw(F)

SETS = [   # name, body, outfit, hair
    ('f_base', 'f', 'base_f', None),
    ('m_base', 'm', 'base_m', None),
    ('f_plaid', 'f', 'plaid', 'lob'),
    ('f_crop', 'f', 'crop', 'lob'),
    ('m_hawk', 'm', 'tee_m', 'hawk'),
]
COLS = [('idle', 'S', 0), ('idle', 'W', 0), ('idle', 'N', 0), ('idle', 'E', 0), ('walk', 'W', 0), ('walk', 'W', 1), ('walk', 'W', 2), ('walk', 'W', 3)]

def to_pxg(im, name, path):
    chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!$%&*+=?@^~<>()[]{}|;:,/'
    px = im.load(); pal = {}; rows = []
    for y in range(im.height):
        r = ''
        for x in range(im.width):
            c = px[x, y]
            if c[3] == 0: r += '.'; continue
            if c[:3] not in pal: pal[c[:3]] = chars[len(pal)]
            r += pal[c[:3]]
        rows.append(r)
    with open(path, 'w') as f:
        f.write(f'name {name}\nanchor {AX} {AY}\n')
        for c, ch in pal.items(): f.write(f'pal {ch} #{c[0]:02x}{c[1]:02x}{c[2]:02x}\n')
        f.write('grid\n' + '\n'.join(rows) + '\nend\n')

def main(only=None):
    os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True); os.makedirs(os.path.join(OUT, 'grids'), exist_ok=True)
    sheets = {}
    for name, body, outfit, hair in SETS:
        if only and name not in only: continue
        sh = Image.new('RGBA', (W * len(COLS), H), (0, 0, 0, 0))
        for c, (kind, fac, fi) in enumerate(COLS):
            im = frame(body, fac, outfit, hair, kind, fi)
            sh.alpha_composite(im, (c * W, 0))
            fn = f'{name}_{kind}_{fac}{fi if kind == "walk" else ""}'
            im.save(os.path.join(OUT, 'frames', fn + '.png'))
            to_pxg(im, fn, os.path.join(OUT, 'grids', fn + '.pxg'))
        sh.save(os.path.join(OUT, name + '_sheet.png')); sheets[name] = sh
        meta = {'fw': W, 'fh': H, 'ax': AX, 'ay': AY, 'scale': 0.5,
                'clips': {'idle': {'S': [0, 1], 'W': [0, 1], 'N': [0, 1], 'E': [0, 1]}, 'walk': {'W': [0, 4]}},
                'cols': [f'{k}_{f}{i if k == "walk" else ""}' for k, f, i in COLS]}
        json.dump(meta, open(os.path.join(OUT, name + '_sheet.json'), 'w'))
    return sheets

def check():
    """the mechanical checks from STANDARD.md: colours, isolated pixels (skin must have none), and the anti-flicker lock:
    the head and hair of every walk frame must equal the idle side head moved by the bob, pixel for pixel"""
    sys.path.insert(0, os.path.join(HERE, '..', 'px')); import grid
    skin = {hx(c) for k in ('skin_f', 'skin_m') for c in RAMPS[k]}
    for name, body, outfit, hair in SETS:
        sh = Image.open(os.path.join(OUT, name + '_sheet.png')).convert('RGBA')
        fr = [sh.crop((i * W, 0, i * W + W, H)) for i in range(len(COLS))]
        cols = set(); iso = 0; iso_skin = 0
        fill_skin = {hx(c) for k in ('skin_f', 'skin_m') for c in RAMPS[k][2:]}
        for f in fr:
            q = f.load()
            for y in range(H):
                for x in range(W):
                    c = q[x, y]
                    if not c[3]: continue
                    if any(0 <= x + i < W and 0 <= y + j < H and (i or j) and q[x + i, y + j] == c for i in (-1, 0, 1) for j in (-1, 0, 1)): continue
                    iso += 1; iso_skin += c[:3] in fill_skin
            cols |= {c[1][:3] for c in f.getcolors(99999) if c[1][3]}
        lock = []
        side = fr[1]
        for k in range(4):
            dy = WALK[k]['dy']; a = side.crop((20, 20, 76, 63)); b = fr[4 + k].crop((20, 20 + dy, 76, 63 + dy))
            lock.append(sum(1 for pa, pb in zip(a.get_flattened_data(), b.get_flattened_data()) if pa != pb))
        print(f'{name:8s} colours {len(cols):3d}  stray px (no same-colour 8-neighbour) {iso:3d}, on skin fill {iso_skin}  head/hair diff vs idle per walk frame {lock}')

if __name__ == '__main__':
    if sys.argv[1:2] == ['check']: check()
    else: main(sys.argv[1:] or None)
