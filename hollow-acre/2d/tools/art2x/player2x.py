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

W, H = 96, 128
AX, AY = 48, 120
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sample')

# ---------------------------------------------------------------- palette: ramps [outline, deep, shadow, base, light, hi]
def hx(s): s = s.lstrip('#'); return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))
RAMPS = {
    'skin_f':  ['#4a2226', '#8a4840', '#b86e58', '#da9874', '#eeb890', '#f8d2ac'],
    'skin_m':  ['#3e1e1e', '#7a4034', '#a4604a', '#c6845e', '#dea478', '#ecbe94'],
    'hair_f':  ['#1c0c10', '#3a1616', '#5c241c', '#7e3622', '#a4502c', '#c87240'],
    'hair_m':  ['#140c0e', '#261818', '#3a2620', '#52382a', '#6e4e36', '#8c6a48'],
    'plaid':   ['#2a0c12', '#4e161a', '#72201e', '#963024', '#b84830', '#d26a40'],
    'denim':   ['#0e1020', '#1a2036', '#252e4c', '#334064', '#45577e', '#5c7096'],
    'leather': ['#140a0a', '#24140f', '#382016', '#4e2e1e', '#6a442a', '#86603e'],
    'base':    ['#18161c', '#2c2a32', '#403e48', '#57555e', '#706e76', '#8a8890'],
    'ochre':   ['#2a1608', '#4e2c0c', '#74460e', '#9a6418', '#be862a', '#d8a646'],
    'wash':    ['#10121e', '#1e2438', '#2c3652', '#3e4c6e', '#56688c', '#7488a8'],
    'canvas':  ['#2a2426', '#5e5652', '#8a8078', '#b4aa9c', '#d2c8b8', '#e8e0d0'],
    'olive':   ['#141a10', '#232c1a', '#334026', '#465634', '#5e7046', '#7a8c5c'],
    'brass':   ['#2a1a08', '#5a3c12', '#8a6420', '#b08a34', '#d0ae56', '#ecd488'],
}
# face colours (stamped, not shaded)
FACE = {'L': '#1a0e12', 'l': '#3a2020', 'W': '#e8e0d4', 'w': '#b8aca2', 'P': '#120a0e', 'G': '#fffaf0',
        'f1': '#2c3a1c', 'f2': '#4a6a2c', 'f3': '#7c9c46',      # female iris (moss green)
        'm1': '#1c2838', 'm2': '#3a5878', 'm3': '#6e8eaa',      # male iris (cold blue-grey)
        'r': '#9c4a46', 'R': '#c26a5c', 'k': '#d27a64', 'kf': '#d68a6c', 'km': '#bc7656'}        # lips, lip light, blush
MAT_ID = {k: i for i, k in enumerate(RAMPS)}
MAT_NAME = list(RAMPS)
CAP = {'skin_f': 4, 'skin_m': 4, 'plaid': 4, 'denim': 4, 'base': 4, 'ochre': 4, 'wash': 4, 'canvas': 5, 'olive': 4}   # top step allowed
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
def render(parts, stamps=(), casts=(), sil_outline=True):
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
                o[y, x] = 1 if (up or lf) and not (dn or rt) and idx[y, x] >= 3 else 0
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
    for sx, sy, rows, mirror in stamps:
        for r, row in enumerate(rows):
            if mirror: row = row[::-1]
            for c, ch in enumerate(row):
                if ch in ' .': continue
                yy, xx = sy + r, sx + c
                if not (0 <= yy < H and 0 <= xx < W): continue
                if ch.startswith('@'): continue
                col = FACE.get(ch)
                if col is None:   # material letter: '1'..'5' = ramp step of the pixel's own material
                    if ch.isdigit() and mat[yy, xx] >= 0: col = RAMPS[MAT_NAME[mat[yy, xx]]][int(ch)]
                    else: continue
                img[yy, xx] = (*hx(col), 255)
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
    def X(s, x): return W - x if s.mir else x
    def P(s, pts, dy=0): return [(s.X(x), y + dy) for x, y in pts]
    def add(s, *a, **k):
        p = Part(*a, **k); s.parts.append(p); return p

def mat_split(rules, default):
    """rules: list of (mask, mat) applied in order over the default"""
    def f(m):
        out = np.where(m, MAT_ID[default], -1)
        for mk, mt in rules: out = np.where(m & mk, MAT_ID[mt], out)
        return out
    return f

# ---- outfits: what covers which body zone
OUTFITS = {
    'base_f':  dict(top='base', top_kind='tee', hem=97, sleeve=0.45, bottom='base', bot_kind='knee', shoes='leather', belt=None),
    'base_m':  dict(top='base', top_kind='tee', hem=97, sleeve=0.45, bottom='base', bot_kind='knee', shoes='leather', belt=None),
    'plaid':   dict(top='plaid', top_kind='shirt', hem=96, sleeve=1.0, bottom='denim', bot_kind='long', shoes='leather', belt='leather', plaid=True, collar=True),
    'crop':    dict(top='ochre', top_kind='crop', hem=89, sleeve=0.22, bottom='wash', bot_kind='short', shoes='canvas', belt=None, scoop=True),
    'tee_m':   dict(top='olive', top_kind='tee', hem=97, sleeve=0.45, bottom='denim', bot_kind='long', shoes='leather', belt='leather'),
}

def body_dims(body):
    if body == 'f':
        return dict(sh=13.0, chest=12.5, waist=10.5, hip=13.0, arm_x=15.6, arm_r=(3.1, 2.7), leg_x=5.2, thigh=4.9, shin=3.7, jaw=5.5)
    return dict(sh=14.5, chest=14.0, waist=12.8, hip=12.8, arm_x=17.0, arm_r=(3.5, 3.1), leg_x=5.8, thigh=5.0, shin=4.2, jaw=8.0)

def plaid_pattern(ox, oy, mask):
    """tartan locked to the torso (moves with it, never re-sampled): dark bands every 8 px, a thin light thread between"""
    lx = (PX - ox).astype(int); ly = (PY - oy).astype(int)
    bx = (lx % 8) < 2; by = (ly % 8) < 2
    thr = ((lx % 8) == 5) & ~by
    p = np.zeros((H, W), int); p -= (bx | by).astype(int); p -= (bx & by).astype(int); p += thr.astype(int)
    return np.where(mask, p, 0)

# ---------------------------------------------------------------- front / back
def build_front(F, back=False):
    d = body_dims(F.body); o = F.outfit; skin = F.skin; dy = F.dy
    cx = 48.0
    # head (rows 36..76)
    jaw = d['jaw']
    rows = []
    for y in range(34, 78):
        yc = y + 0.5
        if yc < 56: hw = 18.6 * np.sqrt(max(0, 1 - ((yc - 56) / 20.5) ** 2))
        elif yc < 66: hw = 18.6 - (yc - 56) * 0.08
        else:
            t = min(1, (yc - 66) / 10.5)
            hw = jaw + (17.8 - jaw) * (np.sqrt(max(0, 1 - t ** 2)) if F.body == 'f' else (1 - t ** 3))
        rows.append((y, hw))
    left = [(cx - hw, y) for y, hw in rows if hw > 0.3]; right = [(cx + hw, y + 1) for y, hw in rows if hw > 0.3]
    head_pts = left + right[::-1]
    hm = poly_mask(head_pts)
    F.add('head', hm, skin, n_ell(cx + 2.5, 50, 24, 30, 0.45), 50, contour=2, bias=0.03)
    # ears
    if not back or True:
        for sgn in (-1, 1):
            em = ell_mask(cx + sgn * 18.4, 61.5, 2.6, 4.2) & ~hm
            F.add('ear', em, skin, n_ell(cx + sgn * 17.6, 61.5, 3.2, 4.2, 0.8), 49, contour=0)
    # neck
    nm = poly_mask([(cx - 5, 70), (cx + 5, 70), (cx + 5.5, 80), (cx - 5.5, 80)])
    F.add('neck', nm, skin, n_cap((cx, 70), (cx, 80), 5.5, 5.5, 0.6), 30, contour=0, bias=-0.35)
    # torso
    if F.body == 'f':
        tp = [(9, 77), (12.6, 78.6), (13.4, 81), (12.9, 84), (12.3, 88), (10.6, 92), (10.8, 95), (12.4, 98), (13.0, 101.5)]
    else:
        tp = [(10, 77), (14.0, 78.4), (14.8, 81), (14.2, 85), (13.4, 89), (12.8, 93), (12.7, 97), (12.8, 101.5)]
    torso_pts = [(cx - a, b + dy) for a, b in tp] + [(cx + a, b + dy) for a, b in tp[::-1]]
    tm = poly_mask(torso_pts)
    top, bot = o['top'], o['bottom']; hem = o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['top_kind'] == 'crop':
        rules = [(PY >= hem, skin), (PY >= 95 + dy, bot)]
    if o.get('belt'): rules.append(((PY >= 95.5 + dy) & (PY < 98.5 + dy), o['belt']))
    # neckline (skin showing at the collar)
    if o['top_kind'] == 'crop' and not back:
        neck_skin = poly_mask([(cx - 8.5, 76), (cx + 8.5, 76), (cx + 7.4, 80.2), (cx + 4.6, 82.8), (cx + 1.2, 85.0), (cx - 1.2, 85.0), (cx - 4.6, 82.8), (cx - 7.4, 80.2)])
        rules.insert(0, (neck_skin, skin))
    elif o['top_kind'] in ('tee', 'shirt') and not back:
        rules.insert(0, (poly_mask([(cx - 5.5, 76), (cx + 5.5, 76), (cx + 3, 80), (cx - 3, 80)]) if o['top_kind'] == 'tee' else poly_mask([(cx - 4, 76), (cx + 4, 76), (cx + 0.5, 81.5), (cx - 0.5, 81.5)]), skin))
    pat = plaid_pattern(cx - 1, 77 + dy, tm & (PY < hem)) if o.get('plaid') else None
    F.add('torso', tm, mat_split(rules, top), n_dome(tm, R=7, f=0.55), 40, contour=1, pattern=pat)
    # bust (female, front): two soft forms that shade from the one light; the top covers them
    if F.body == 'f' and not back:
        tn = n_dome(tm, R=7, f=0.55); tn = tn / np.maximum(1e-6, np.linalg.norm(tn, axis=0))
        for sgn in (-1, 1):
            bx, by = cx + sgn * 5.6, 86.4 + dy           # fullness sits low: the forms have weight
            bm = (ell_mask(bx, by, 6.3, 4.6) | ell_mask(bx - sgn * 0.6, by - 2.2, 5.4, 3.6)) & tm
            br = [(PY < 83.0 + dy, skin)] if o['top_kind'] == 'crop' else []
            nb = n_ell(bx, by - 1.2, 6.6, 5.8, 0.85); nb = nb / np.maximum(1e-6, np.linalg.norm(nb, axis=0))
            F.add('bust', bm, mat_split(br, top), 0.72 * nb + 0.28 * tn, 41, contour=0,
                  pattern=(plaid_pattern(cx - 1, 77 + dy, bm) if o.get('plaid') else None))
        F.casts.append((('bust',), 0, 1, ('torso',), 1))
        if o['top_kind'] == 'crop':   # the cleavage: one soft shadow line, never a hard streak
            F.stamps.append(('tok', int(cx) - 1, 81 + dy, [list(".2"), list("2."), list("2."), list(".2")], False))
    # arms (hang beside the torso), sleeves by length along the arm
    for sgn in (-1, 1):
        sx = cx + sgn * (d['arm_x'] - 1.6); ex = cx + sgn * (d['arm_x'] + 0.2); wx = cx + sgn * (d['arm_x'] + 0.4)
        s0, e0, w0 = (sx, 80.5 + dy), (ex, 91 + dy), (wx, 99.5 + dy)
        r0, r1 = d['arm_r']
        am = cap_mask(s0, e0, r0 + 0.3, r0) | cap_mask(e0, w0, r0 - 0.2, r1)
        sl = o['sleeve']
        F.add('arm', am, (lambda m, s=s0, w=w0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, skin)] if sl < 1 else [], top)(m)),
              n_limb([s0, e0, w0], [r0 + 0.3, r0, r1], 0.9), 45, contour=1)
        hm2 = ell_mask(wx, 102.6 + dy, 3.0, 3.4)
        F.add('hand', hm2, skin, n_ell(wx, 102.2 + dy, 3.2, 3.8, 0.9), 46, contour=1).nocontour = ('arm',)
    # legs
    bk = o['bot_kind']
    for sgn in (-1, 1):
        hx0 = cx + sgn * d['leg_x']; kx = cx + sgn * (d['leg_x'] + 0.1); ax = cx + sgn * (d['leg_x'] + 0.4)
        h0, k0, a0 = (hx0, 99 + dy), (kx, 107.5), (ax, 115.5)
        lm = cap_mask(h0, k0, d['thigh'], d['thigh'] - 0.4) | cap_mask(k0, a0, d['shin'], d['shin'] - 0.6)
        def legmat(m, h0=h0, a0=a0):
            t, _, _ = seg_param(h0, a0)
            if bk == 'long': return mat_split([], bot)(m)
            if bk == 'knee': return mat_split([(t > 0.47, skin)], bot)(m)
            return mat_split([(t > 0.2, skin)], bot)(m)
        nrm = n_limb([h0, k0, a0], [d['thigh'], d['thigh'] - 0.4, d['shin'] - 0.6], 0.8)
        F.add('leg', lm, legmat, nrm, 20 + (1 if sgn > 0 else 0), contour=1)
        # shoes
        if back:
            sm = ell_mask(ax, 118.6, 4.3, 3.0) | (ell_mask(ax, 117, 3.8, 2.4))
        else:
            sm = ell_mask(ax + sgn * 0.4, 118.4, 4.6, 3.2) | ell_mask(ax, 116.4, 3.6, 2.2)
        F.add('shoe', sm, o['shoes'], n_ell(ax, 116.5, 5, 5, 0.9), 25, contour=2)
    F.casts.append((('head', 'ear'), 1, 3, ('neck', 'torso', 'bust'), 1))
    F.casts.append((('arm', 'hand'), 1, 1, ('torso', 'bust'), 1))
    # the face
    if not back:
        face_front(F, cx)

def face_front(F, cx):
    f = F.body == 'f'; ir = 'f' if f else 'm'
    # eyes: 5x7, outer corner on the outside; drawn by hand
    E1, E2, E3 = ir + '1', ir + '2', ir + '3'
    # hand-typed: each cell one char; iris steps a/b/c mapped below
    if f:
        g = ["L.LLLL.",
             ".LLLLLL",
             "..WaaPG",
             "..WbPPb",
             "..wbbbc",
             "...ccc.",
             "......."]
    else:
        g = [".......",
             "..LLLLL",
             "..WaaPG",
             "..WbPPb",
             "..wbbbc",
             "...ccc.",
             "......."]
    m = {'a': E1, 'b': E2, 'c': E3}
    def tok(rows):
        return [[(m[ch] if ch in m else ch) for ch in r] for r in rows]
    eyeL_t = tok(g)
    F.stamps.append(('tok', int(cx - 13), 56, eyeL_t, False))
    F.stamps.append(('tok', 96 - int(cx - 13) - 7, 56, eyeL_t, True))
    # brows
    if f:
        bL = ["..ll.", ".ll..", "l...."]
        bL = [".lll..", "l....."]
    else:
        bL = [".llll.", "ll...."]
    F.stamps.append(('tok', int(cx - 13), 52, [list(r) for r in bL], False))
    F.stamps.append(('tok', 96 - int(cx - 13) - len(bL[0]), 52, [list(r) for r in bL], True))
    # nose: a soft shadow under the tip, right of centre (light from the left)
    F.stamps.append(('tok', int(cx), 65, [list(".2"), list("22")], False))
    # mouth
    if f:
        mo = [list(".rrrr."), list("..RR..")]
    else:
        mo = [list(".rrrr.")]
    F.stamps.append(('tok', int(cx - 3), 70, mo, False))
    # blush (warm cheek, two pixels wide, a soft cluster)
    k = 'kf' if f else 'km'; bl = [['.', k, k, '.'], [k, k, k, k]]
    F.stamps.append(('tok', int(cx - 14), 64, bl, False))
    F.stamps.append(('tok', 96 - int(cx - 14) - 4, 64, bl, True))

def stamp_render(F):
    st = []
    for kind, x, y, rows, mir in F.stamps:
        st.append((x, y, rows, mir))
    return st

# ---------------------------------------------------------------- render a figure
def draw(F):
    if F.facing in ('S', 'N'): build_front(F, back=F.facing == 'N')
    else: build_side(F)
    if F.hair: HAIRS[F.hair](F)
    return render2(F)

def render2(F):
    # stamps carry token lists (cells may be multi-char keys)
    st = []
    for kind, x, y, rows, mir in F.stamps:
        st.append((x, y, rows, mir))
    return render(F.parts, [(x, y, rows, mir) for x, y, rows, mir in st], F.casts)

# ---------------------------------------------------------------- side (W; E mirrors the geometry)
WALK = {   # per frame: body dy, near leg (hip->ankle x offsets, lift), far leg, near arm swing, far arm swing
    0: dict(dy=1, nl=(-8.5, 0), fl=(8.0, 1.5), na=1, fa=-1),
    1: dict(dy=-1, nl=(0.0, 0), fl=(3.2, 4.6), na=0.25, fa=-0.25),
    2: dict(dy=1, nl=(8.0, 1.5), fl=(-8.5, 0), na=-1, fa=1),
    3: dict(dy=-1, nl=(3.2, 4.6), fl=(0.0, 0), na=-0.25, fa=0.25),
}

def leg_ik(hip, ank, L1=8.8, L2=8.6, fwd=-1):
    """two-bone leg: the knee bends toward the facing (fwd -1 = left)"""
    dx, dy = ank[0] - hip[0], ank[1] - hip[1]; D = max(1e-3, np.hypot(dx, dy)); D2 = min(D, L1 + L2 - 0.01)
    a = (L1 * L1 - L2 * L2 + D2 * D2) / (2 * D2); hgt = np.sqrt(max(0, L1 * L1 - a * a))
    mx, my = hip[0] + a * dx / D, hip[1] + a * dy / D
    return (mx + fwd * hgt * dy / D, my - fwd * hgt * dx / D)

def build_side(F):
    d = body_dims(F.body); o = F.outfit; skin = F.skin
    kind, fi = F.frame
    wk = WALK[fi] if kind == 'walk' else dict(dy=0, nl=(0.5, 0), fl=(2.0, 0), na=0, fa=0)
    dy = wk['dy']; F.dy = dy
    X = F.X
    # head profile (facing left), hand-placed points
    hp = [(49, 36), (57, 37.5), (63, 41), (66.5, 47), (67.8, 54), (67, 61), (64.5, 67), (60, 72), (54, 75), (47, 76.6), (40, 77),
          (35.5, 76.2), (33, 74.5), (31.8, 72.5), (31.6, 70.5), (32.2, 69.2), (30.6, 67.8), (29.4, 66), (29.8, 64), (31, 62.5),
          (31, 58), (31.4, 52), (33.4, 45.5), (37.6, 40), (43, 37)]
    hm = poly_mask(F.P(hp, dy))
    F.add('head', hm, skin, n_ell(X(50.5), 50 + dy, 24, 30, 0.45), 50, contour=2, bias=0.03)
    em = ell_mask(X(53.5), 62 + dy, 3.0, 4.4)
    F.add('ear', em, skin, n_ell(X(53.0), 61.5 + dy, 3.2, 4.6, 0.9), 51, contour=2)
    nm = poly_mask(F.P([(43, 70), (54, 70), (55, 80), (42.5, 80)], dy))
    F.add('neck', nm, skin, n_cap((X(48.5), 70 + dy), (X(48.5), 80 + dy), 6, 6, 0.6), 30, contour=0, bias=-0.35)
    # torso
    if F.body == 'f':
        tp = [(42, 77), (53, 76.6), (56.6, 79), (57.6, 84), (56.6, 90), (56, 95), (57.8, 99), (57.8, 102), (40.2, 102), (40.4, 97),
              (41.4, 93.5), (40.8, 91.6), (38.4, 90.8), (36.6, 89.4), (35.9, 87.2), (36.4, 84.8), (37.8, 82.4), (39.8, 79.4)]
    else:
        tp = [(41, 77), (54, 76.6), (57.8, 79), (58.4, 85), (57, 92), (56.6, 97), (57.4, 102), (40, 102), (40.4, 96), (40, 90),
              (39.4, 84), (40, 79.6)]
    tm = poly_mask(F.P(tp, dy))
    top, bot = o['top'], o['bottom']; hem = o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['top_kind'] == 'crop': rules = [(PY >= hem, skin), (PY >= 95 + dy, bot)]
    if o.get('belt'): rules.append(((PY >= 95.5 + dy) & (PY < 98.5 + dy), o['belt']))
    if o['top_kind'] == 'crop':
        rules.insert(0, (poly_mask(F.P([(41, 76), (47, 76), (44.6, 80.6), (41, 83.6), (37.4, 84.2), (38, 79)], dy)), skin))
    pat = plaid_pattern(X(48) - 1, 77 + dy, tm & (PY < hem)) if o.get('plaid') else None
    F.add('torso', tm, mat_split(rules, top), n_dome(tm, R=7, f=0.55), 40, contour=1, pattern=pat)
    # legs: far leg behind (a step darker), near leg in front
    hip_n = (49.5, 98.5 + dy); hip_f = (51.0, 98.5 + dy)
    bk = o['bot_kind']
    for which, hip, (ox, lift), z, sh in (('far', hip_f, wk['fl'], 18, -1), ('near', hip_n, wk['nl'], 22, 0)):
        ank = (hip[0] + ox, 115.8 - lift)
        kn = leg_ik(hip, ank, fwd=-1)
        h0, k0, a0 = (X(hip[0]), hip[1]), (X(kn[0]), kn[1]), (X(ank[0]), ank[1])
        lm = cap_mask(h0, k0, d['thigh'], d['thigh'] - 0.5) | cap_mask(k0, a0, d['shin'] - 0.2, d['shin'] - 0.8)
        def legmat(m, h0=h0, k0=k0, a0=a0):
            t1, _, _ = seg_param(h0, k0); t2, _, _ = seg_param(k0, a0)
            on_shin = cap_mask(k0, a0, d['shin'] - 0.2, d['shin'] - 0.8) & ~cap_mask(h0, k0, d['thigh'], d['thigh'] - 0.5)
            tt = np.where(on_shin, 0.5 + 0.5 * t2, 0.5 * t1)
            if bk == 'long': return mat_split([], bot)(m)
            if bk == 'knee': return mat_split([(tt > 0.5, skin)], bot)(m)
            return mat_split([(tt > 0.22, skin)], bot)(m)
        nrm = n_limb([h0, k0, a0], [d['thigh'], d['thigh'] - 0.5, d['shin'] - 0.8], 0.8)
        F.add('leg_' + which, lm, legmat, nrm, z, contour=1, shift=sh)
        # shoe: heel at the ankle, toe forward (left); toe-off foot tips down
        heel = (ank[0] + 2.4, ank[1] + 2.6); toe = (ank[0] - 6.4, ank[1] + 3.2)
        if lift > 0.5 and ox > 0:   # back foot pushing off: heel up, toe down
            heel = (ank[0] + 2.4, ank[1] + 1.2); toe = (ank[0] - 5.4, ank[1] + 4.0)
        if lift > 2.5:              # passing foot: lifted behind, toe hanging
            heel = (ank[0] + 2.2, ank[1] + 1.6); toe = (ank[0] - 5.6, ank[1] + 3.6)
        if ox < -5:                 # front foot at contact: heel strike, toe up a touch
            heel = (ank[0] + 2.0, ank[1] + 3.0); toe = (ank[0] - 6.2, ank[1] + 2.0)
        sm = cap_mask((X(heel[0]), heel[1]), (X(toe[0]), toe[1]), 2.9, 2.5) | ell_mask(X(ank[0]), ank[1] + 0.8, 3.0, 2.6)
        F.add('shoe_' + which, sm, o['shoes'], n_cap((X(heel[0]), heel[1] - 1.5), (X(toe[0]), toe[1] - 1.5), 4, 3.5, 0.9), z + 1, contour=2, shift=sh)
    # arms: far arm behind the torso, near arm in front, swinging against the legs
    for which, swing, z, sh, sx in (('far', wk['fa'], 15, -1, 50.5), ('near', wk['na'], 46, 0, 49.0)):
        s0 = (sx, 80.5 + dy)
        ang = swing * 0.42
        e0 = (s0[0] + np.sin(ang) * 10.5, s0[1] + np.cos(ang) * 10.5)
        ang2 = ang * 1.25 + (-0.18 if swing < 0 else 0.0)
        w0 = (e0[0] + np.sin(ang2) * 8.6, e0[1] + np.cos(ang2) * 8.6)
        S0, E0, W0 = (X(s0[0]), s0[1]), (X(e0[0]), e0[1]), (X(w0[0]), w0[1])
        r0, r1 = d['arm_r']
        am = cap_mask(S0, E0, r0 + 0.3, r0) | cap_mask(E0, W0, r0 - 0.2, r1)
        sl = o['sleeve']
        mf = (lambda m, s=S0, w=W0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, skin)] if sl < 1 else [], top)(m))
        F.add('arm_' + which, am, mf, n_limb([S0, E0, W0], [r0 + 0.3, r0, r1], 0.9), z, contour=1, shift=sh)
        hc = (w0[0] + np.sin(ang2) * 2.6, w0[1] + np.cos(ang2) * 2.6)
        F.add('hand_' + which, ell_mask(X(hc[0]), hc[1], 2.9, 3.3), skin, n_ell(X(hc[0]), hc[1] - 0.4, 3.2, 3.8, 0.9), z + 1, contour=1, shift=sh).nocontour = ('arm_' + which,)
    F.casts.append((('head', 'ear'), 1 if not F.mir else -1, 3, ('neck', 'torso'), 1))
    F.casts.append((('arm_near', 'hand_near'), 1 if not F.mir else -1, 1, ('torso',), 1))
    face_side(F)

def face_side(F):
    f = F.body == 'f'; ir = 'f' if f else 'm'
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    if f:
        g = ["LLLL.", ".LLLL", "GPa..", "PPb..", "bbc..", ".cc..", "....."]
        g = ["LLLL", "LLLL", "PaW.", "PbW.", "bcw.", "cc.."]
    else:
        g = [".LLL", "LLLL", "PaW.", "PbW.", "bcw.", "cc.."]
    tok = [[(m[ch] if ch in m else ch) for ch in r] for r in g]
    dy = F.dy
    def sx(x, w): return (W - x - w) if F.mir else x
    F.stamps.append(('tok', sx(32, 4), 57 + dy, tok, F.mir))
    br = [".lll", "l..."] if f else ["llll", "l..."]
    F.stamps.append(('tok', sx(32, 4), 53 + dy, [list(r) for r in br], F.mir))
    mo = [list("rr")] if not f else [list("rr"), list("R.")]
    F.stamps.append(('tok', sx(32, 2), 70 + dy, mo, F.mir))
    k = 'kf' if f else 'km'
    F.stamps.append(('tok', sx(36, 4), 64 + dy, [['.', k, k, '.'], [k, k, k, k]], F.mir))

# ---------------------------------------------------------------- hair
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
        hm = poly_mask([(x, y + dy) for x, y in cap])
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
        for k, L in enumerate(locks):
            lm = poly_mask([(x, y + dy) for x, y in L]) & hm
            F.add('hair', lm, 'hair_f', n_dome(lm, R=4.5, f=0.9) + np.stack([np.zeros((H, W)), np.zeros((H, W)), np.zeros((H, W))]) + n_ell(48, 50 + dy, 24, 30, 0.8) * 0.9, 60 + k * 0.01, contour=1, mincl=4)
        # behind the head: the mass that shows beside the neck (front view)
        if fac == 'S':
            bm = poly_mask([(x, y + dy) for x, y in [(30, 60), (66, 60), (66.5, 80), (60, 81), (36, 81), (29.5, 80)]])
            F.add('hairback', bm, 'hair_f', n_ell(48, 64 + dy, 20, 18, 0.6), 29, contour=0, shift=-1)
        F.casts.append((('hair',), 1, 2, ('head',), 1))
        for p in F.parts:
            if p.name == 'hair': p.nocontour = ('hair',)
        # the shine: one broken arc across the crown, upper left (hand-placed pixels)
        shine = [(37, 40, "455"), (35, 41, "45"), (40, 39, "544"), (33, 43, "4"), (44, 37.6, "44")]
        if fac == 'S':
            F.stamps.append(('tok', 34, 40 + dy, [list("..4455"), list(".455.."), list("44....")], False))
            F.stamps.append(('tok', 46, 37 + dy, [list("445")], False))
            F.stamps.append(('tok', 60, 40 + dy, [list("44"), list(".44")], False))
        else:
            F.stamps.append(('tok', 36, 40 + dy, [list("..445"), list("4455."), list("4....")], False))
            F.stamps.append(('tok', 52, 39 + dy, [list("445"), list(".44")], False))
    else:
        X = F.X
        cap = [(30.4, 46), (33.4, 40), (38.6, 35.8), (45, 33.4), (52, 33), (59, 34.8), (64.6, 38.6), (68.4, 44.4), (70.4, 52), (70.6, 60),
               (70.4, 68), (69.8, 75), (68.6, 81.6), (65.4, 82.6), (63.4, 80.6), (60.4, 83), (57, 81.2), (53.8, 83.2), (50.6, 81.4),
               (47.6, 82.4), (45.4, 79.6), (44.6, 72), (44.6, 64), (43, 57.5), (40.4, 53.8), (37.4, 52.4), (35.4, 54.4), (33.6, 52.6),
               (31.2, 54), (30.2, 50.8)]
        hm = poly_mask(F.P(cap, dy))
        locks = [
            [(30.4, 46), (33.4, 40), (38.6, 35.8), (45, 33.4), (48, 34), (44, 39), (40.5, 46), (40.4, 53.8), (37.4, 52.4), (35.4, 54.4), (33.6, 52.6), (31.2, 54), (30.2, 50.8)],
            [(48, 34), (52, 33), (59, 34.8), (55, 40), (50.5, 48), (47.6, 58), (47.4, 70), (47.6, 82.4), (45.4, 79.6), (44.6, 72), (44.6, 64), (43, 57.5), (40.4, 53.8), (40.5, 46), (44, 39)],
            [(59, 34.8), (64.6, 38.6), (62, 44), (58.4, 52), (56.6, 64), (56.6, 76), (57, 81.2), (53.8, 83.2), (50.6, 81.4), (47.6, 82.4), (47.4, 70), (47.6, 58), (50.5, 48), (55, 40)],
            [(64.6, 38.6), (68.4, 44.4), (70.4, 52), (70.6, 60), (70.4, 68), (69.8, 75), (68.6, 81.6), (65.4, 82.6), (63.4, 80.6), (60.4, 83), (57, 81.2), (56.6, 76), (56.6, 64), (58.4, 52), (62, 44)],
        ]
        for k, L in enumerate(locks):
            lm = poly_mask(F.P(L, dy)) & hm
            F.add('hair', lm, 'hair_f', n_dome(lm, R=4.5, f=0.9) + n_ell(X(52), 50 + dy, 24, 30, 0.8) * 0.9, 60 + k * 0.01, contour=1, mincl=4)
        for p in F.parts:
            if p.name == 'hair': p.nocontour = ('hair',)
        F.casts.append((('hair',), 1 if not F.mir else -1, 2, ('head', 'neck', 'ear'), 1))
        sx = (lambda x, w: W - x - w) if F.mir else (lambda x, w: x)
        F.stamps.append(('tok', sx(37, 6), 38 + dy, [list("..4455"), list("4455.."), list("4.....")], F.mir))
        F.stamps.append(('tok', sx(51, 3), 36 + dy, [list("445")], F.mir))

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
        cm = poly_mask([(x, y + dy) for x, y in capp])
        F.add('fade', cm, 'hair_m', n_dome(cm, R=5, f=0.7) + n_ell(48, 52 + dy, 22, 26, 0.8), 58, contour=1, shift=-1, mincl=4)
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
            lm = poly_mask([(x, y + dy) for x, y in L])
            F.add('crest', lm, 'hair_m', n_dome(lm, R=3.2, f=1.0) + n_ell(48, 44 + dy, 14, 22, 0.8) * 0.8, 62 + k * 0.01, contour=1, mincl=3)
        for p in F.parts:
            if p.name in ('crest',): p.nocontour = ('crest',)
        F.casts.append((('crest', 'fade'), 1, 2, ('head',), 1))
        if fac == 'S':
            F.stamps.append(('tok', 46, 29 + dy, [list("..5"), list(".45"), list(".4."), list("44.")], False))
            F.stamps.append(('tok', 40, 33 + dy, [list(".4"), list("4."), list("4.")], False))
        else:
            F.stamps.append(('tok', 44, 32 + dy, [list("..4"), list(".44"), list("44.")], False))
    else:
        X = F.X
        capp = [(32.6, 48), (34, 42.6), (38, 38.4), (44, 36), (51, 35.2), (58, 36.4), (63.4, 40), (66.8, 45.6), (68, 52), (67.6, 59), (66, 64.6),
                (63, 69.6), (59.6, 71.4), (57, 70), (56.6, 66), (57.2, 58.4), (55.8, 55), (52, 54.4), (48.4, 57.6), (47, 60.6), (45, 60),
                (44.6, 54.4), (42, 51), (38.4, 50), (35, 51.6)]
        cm = poly_mask(F.P(capp, dy))
        F.add('fade', cm, 'hair_m', n_dome(cm, R=5, f=0.7) + n_ell(X(52), 52 + dy, 22, 26, 0.8), 58, contour=1, shift=-1, mincl=4)
        # crest in profile: every lock leans FORWARD (its tip over its front edge, a long slope behind it), tallest over the
        # brow, lower toward the crown. Mirrored geometry for E, so the tips always lead the way he faces.
        crest = [
            [(34.2, 46), (32.8, 40.2), (31.6, 35.2), (29.6, 30.6), (34.6, 32.2), (38.6, 40), (40, 46.4)],
            [(34.6, 32.2), (34.6, 27.2), (40.6, 31.4), (45, 40), (46.6, 45.8), (40, 46.4), (38.6, 40)],
            [(40.6, 31.4), (41.2, 27.8), (47, 32.4), (51.6, 40), (53, 45.4), (46.6, 45.8), (45, 40)],
            [(47, 32.4), (47.8, 30.2), (53.6, 34.6), (54.6, 33.4), (60, 38.2), (63.4, 42.8), (58, 45), (53, 45.4), (51.6, 40)],
        ]
        for k, L in enumerate(crest):
            lm = poly_mask(F.P(L, dy))
            F.add('crest', lm, 'hair_m', n_dome(lm, R=3.2, f=1.0) + n_ell(X(46), 44 + dy, 16, 22, 0.8) * 0.8, 62 - k * 0.01, contour=1, mincl=3)
        for p in F.parts:
            if p.name in ('crest',): p.nocontour = ('crest',)
        F.casts.append((('crest', 'fade'), 1 if not F.mir else -1, 2, ('head', 'ear'), 1))
        sx = (lambda x, w: W - x - w) if F.mir else (lambda x, w: x)
        F.stamps.append(('tok', sx(31, 4), 32 + dy, [list("45.."), list(".44."), list("..4.")], F.mir))
        F.stamps.append(('tok', sx(35, 4), 29 + dy, [list("5..."), list("44.."), list(".44.")], F.mir))
        F.stamps.append(('tok', sx(41, 4), 30 + dy, [list("4..."), list(".44."), list("..4.")], F.mir))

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
            dy = WALK[k]['dy']; a = side.crop((20, 24, 76, 72)); b = fr[4 + k].crop((20, 24 + dy, 76, 72 + dy))
            lock.append(sum(1 for pa, pb in zip(a.get_flattened_data(), b.get_flattened_data()) if pa != pb))
        print(f'{name:8s} colours {len(cols):3d}  stray px (no same-colour 8-neighbour) {iso:3d}, on skin fill {iso_skin}  head/hair diff vs idle per walk frame {lock}')

if __name__ == '__main__':
    if sys.argv[1:2] == ['check']: check()
    else: main(sys.argv[1:] or None)
