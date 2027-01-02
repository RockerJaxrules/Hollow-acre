"""Phase 1b: the player's hairstyles at 2x, fitted to both locked 1a heads (game2x.py), every clip, facing and tool sheet.

How a style is made ("math" method, tools/px/METHOD.md):
  - each style draws its masses per facing (S, W, N; E is W's geometry mirrored and lit again from the top left) in the head's
    own space: a shell round the skull, cut at the hairline, plus fringes, crests, knots and lengths drawn by hand;
  - the mass is split into locks along the hair's flow (from a crown or a part), each lock shaded as its own rounded bundle
    over the head's volume, one broken shine arc on the upper left, lock tips ragged at the free ends;
  - it is rendered ONCE per body and facing on the idle head, with the head under it, so the hair's contour, its cast shadow
    on the forehead and the head's outline under it come out right; the layer is what differs from the bare head;
  - every frame of every sheet pastes that one block on the face's whole-pixel offset (0 px drift against the eyes and brows), and
    cuts it where the frame puts a body part in front (a hand at the face, the near arm over long hair).
Colours are the hair slot's ramp (and the skin slot's for the forehead shadow), so the character maker's colours and the
second-colour dyes work.

  python3 hair2x.py <style,...|all> [f|m] [--only-sprites]   -> game/hair/pl_hair_<style>[_<tool>][_f].png
  python3 hair2x.py install <style,...>                       -> spr/hd/ (male = plain name, female = _f)
"""
import os, sys, json, math, shutil
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import player2x as X2
import game2x as G
import pose1x
from player2x import H, W, PX, PY, poly_mask, ell_mask, cap_mask, n_ell, n_dome, Part, RAMPS, MAT_ID, MAT_NAME, CAP

HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = os.path.join(HERE, 'game', 'hair')
HDD = os.path.normpath(os.path.join(HERE, '..', '..', 'spr', 'hd'))
CACHE = os.environ.get('HAIR2X_CACHE', os.path.join(HERE, 'game', 'hair', '.cache'))
REAL_RENDER = X2.render
TOOLS = ['axe', 'can', 'pick']          # head items have these tool sheets; the hoe and the rod use the plain sheet's rows 12-15

# ---------------------------------------------------------------- the hair slot's ramp: outline, deep, shadow, base, light, light
_f, _o = pose1x.SLOTS['hair']['fill'], pose1x.SLOTS['hair']['out']
RAMPS['hair_s'] = [_o[3], _f[0], _f[1], _f[2], _f[3], _f[4]]   # deep and shadow are the slot's two dark steps (the 'under' dye's)
RAMPS['hair_d'] = [_o[3], _f[0], _f[0], _f[1], _f[2], _f[2]]     # the under-layer (clipped sides, hair behind): the slot's dark steps
for k in ('hair_s', 'hair_d'):
    if k not in MAT_ID: MAT_ID[k] = len(MAT_NAME); MAT_NAME.append(k)
CAP['hair_s'] = 5; CAP['hair_d'] = 4
HAIR_BIAS = 0.16   # the mass sits on the slot's base (the swatch colour), mid in the shade, light only on the shine
X2.MINCL.update({'hair_s': 3, 'hair_d': 3})

# ---------------------------------------------------------------- the body frames: what the hair is pasted on
_CAP = []
def _capture(parts, stamps=(), casts=(), sil_outline=True):
    _CAP.append((parts, stamps, casts)); return None

def frames_of(body, src='pl_base', row0=0):
    """every frame of one body sheet: facing, the parts (masks and depths) and the face stamps"""
    P = pose1x.poses(src, row0=row0)
    grips = None
    if src != 'pl_base':
        grips = json.load(open(os.path.join(pose1x.TWO_D, 'spr', 'lpc', 'farmer_' + src.split('_')[-1] + '.json'))).get('tool')
    base = pose1x.poses('pl_base', rows={8, 9, 10, 11}); ref = {'NWSE'[i]: base[8 + i][0] for i in range(4)}
    out = {}
    G.render = _capture
    try:
        for R in sorted(P):
            clip, fac = pose1x.ROWS[R]
            for c, p in enumerate(P[R]):
                if p is None: continue
                p['clip'] = clip
                if grips and fac in grips and c < len(grips[fac]):
                    g0 = list(grips[fac][c]); a = G.TOOL2_ADJ.get(src.split('_')[-1], {}).get(fac, {}).get(c)
                    if a: g0[0] += a[0]; g0[1] += a[1]; g0[2] += a[2]
                    p['grip'] = g0
                _CAP.clear(); G.build(body, fac, p, ref[fac], tool_row=(row0 == 12 or clip == 'thrust'))
                out[(R, c)] = (fac,) + _CAP[0]
    finally:
        G.render = REAL_RENDER
    return out

KIND = {'head': 1, 'ear': 2}
def frame_maps(parts):
    """the depth and the kind of the front-most body part at each pixel"""
    z = np.full((H, W), -1e9, np.float32); kind = np.zeros((H, W), np.int8)
    for p in sorted(parts, key=lambda q: q.z):
        m = p.mask
        z[m] = p.z; kind[m] = KIND.get(p.name, 3)
    return z, kind

def head_box(parts):
    m = np.zeros((H, W), bool)
    for p in parts:
        if p.name == 'head': m |= p.mask
    ys, xs = np.nonzero(m)
    return m, (int(xs.min()), int(ys.min()))

def head_anchor(stamps):
    """the face's whole-pixel place: the head's first stamp (game2x puts every face stamp on round(offset))"""
    for st in stamps:
        if len(st) > 4 and st[4] == 'head': return (int(st[0]), int(st[1]))
    raise ValueError('no head stamp')

def sheet_info(body, src, row0):
    """cached per body sheet: per frame the facing, the head offset from the idle head and the depth maps"""
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, f'{body}_{src}_{row0}.npz')
    if os.path.exists(fn) and os.path.getmtime(fn) > max(os.path.getmtime(os.path.join(HERE, f)) for f in ('game2x.py', 'hair2x.py')):
        d = np.load(fn, allow_pickle=True); return d['info'].item()
    F = frames_of(body, src, row0)
    refs = refs_of(body)
    info = {}
    for (R, c), (fac, parts, stamps, casts) in F.items():
        hm, _ = head_box(parts)
        rm = refs[fac]['box'][0]
        (x0, y0), (rx0, ry0) = head_anchor(stamps), refs[fac]['anchor']
        dx, dy = x0 - rx0, y0 - ry0
        miss = int((np.roll(np.roll(rm, dy, 0), dx, 1) ^ hm).sum())
        z, kind = frame_maps(parts)
        info[(R, c)] = dict(fac=fac, dx=dx, dy=dy, miss=miss, z=z, kind=kind)
    np.savez_compressed(fn, info=np.array(info, dtype=object))
    return info

_REFS = {}
def refs_of(body):
    """the idle head per facing (frame 0 of the idle rows): its parts, face stamps and box"""
    if body in _REFS: return _REFS[body]
    F = frames_of(body, 'pl_base', 0)
    R = {}
    for i, fac in enumerate('NWSE'):
        fac_, parts, stamps, casts = F[(8 + i, 0)]
        hp = [p for p in parts if p.name in ('head', 'ear')]
        st = [s for s in stamps if len(s) > 4 and s[4] == 'head']
        R[fac] = dict(parts=hp, stamps=st, box=head_box(parts), anchor=head_anchor(stamps), all=parts)
    _REFS[body] = R
    return R

# ---------------------------------------------------------------- the hair context: shapes in the head's own space
class Ctx:
    def __init__(s, body, fac, phase=0):
        s.body, s.fac, s.phase = body, fac, phase
        s.mir = fac == 'E'; s.side = fac in ('W', 'E')
        s.hy = G.HEAD_UP[body]
        r = refs_of(body)[fac]
        s.skull = np.zeros((H, W), bool); s.ears = np.zeros((H, W), bool)
        for p in r['parts']:
            if p.name == 'head': s.skull |= p.mask
            else: s.ears |= p.mask
        s.dist = ndi.distance_transform_edt(~s.skull)
        s.parts = []; s.stamps = []; s.casts = []
    def X(s, x): return W - x if s.mir else x
    def P(s, pts, dy=0): return [(s.X(x), y + s.hy + dy) for x, y in pts]
    def poly(s, pts, dy=0): return poly_mask(s.P(pts, dy))
    def ell(s, cx, cy, rx, ry): return ell_mask(s.X(cx), cy + s.hy, rx, ry)
    def cap(s, p0, p1, r0, r1=None): return cap_mask((s.X(p0[0]), p0[1] + s.hy), (s.X(p1[0]), p1[1] + s.hy), r0, r1)
    def nell(s, cx, cy, rx, ry, f=0.8): return n_ell(s.X(cx), cy + s.hy, rx, ry, f)
    def shell(s, top, side, low=None, y_side=46.0):
        """the skull plus a layer of hair: `top` px thick at the crown easing to `side` px at row y_side (and `low` below)"""
        y = PY - s.hy
        t = np.where(y < y_side, side + (top - side) * np.clip((y_side - y) / 13.0, 0, 1), side if low is None else low)
        return s.skull | (s.dist <= t)
    def above(s, y): return PY < y + s.hy
    def below(s, y): return PY >= y + s.hy

def locks_of(c, mask, origin, dtheta=17.0, swirl=0.0, jit=0.35, seed=1, rscale=14.0):
    """split a mass into locks along its flow: angular bands round an origin (a crown or a part), seams curved by `swirl`
    (radians per rscale px), each seam's angle jittered so the locks have uneven widths"""
    ox, oy = c.X(origin[0]), origin[1] + c.hy
    dx, dy = PX - ox, PY - oy
    r = np.hypot(dx, dy)
    th = np.degrees(np.arctan2(dy, dx * (-1 if c.mir else 1)))
    th = th + np.degrees(swirl) * (r / rscale)
    rng = np.random.RandomState(seed)
    edges = [-360.0]; a = -360.0
    while a < 360.0:
        a += dtheta * (1.0 + jit * (rng.rand() * 2 - 1)); edges.append(a)
    k = np.searchsorted(np.array(edges), th)
    out = []
    for i in np.unique(k[mask]):
        m = mask & (k == i)
        if m.sum() >= 3: out.append(m)
    return out, r, th

def tips(c, locks, r, mask, keep, taper=2.2, jit=1.6, seed=3, th=None):
    """ragged lock ends: each lock's far end (away from the origin) comes to a point and the lengths vary; `keep` is where
    nothing is trimmed (the scalp side)"""
    rng = np.random.RandomState(seed)
    out = []
    for m in locks:
        rr = r[m]; rmax = rr.max()
        j = rng.rand() * jit
        if th is not None:
            t = th[m]; t0, t1 = t.min(), t.max(); u = np.zeros((H, W)); u[m] = np.abs((th[m] - (t0 + t1) / 2) / max(1e-3, (t1 - t0) / 2))
        else:
            u = np.zeros((H, W))
        cut = m & ~keep & (r > rmax - j - taper * u)
        mm = m & ~cut
        if mm.sum() >= 3: out.append(mm)
    return out

def add_locks(c, locks, z, glob, R=3.0, mat='hair_s', name='hair', band=None, wdome=1.0, bias=0.0, shift=0, lb=0.07, seed=1):
    """each lock its own rounded bundle over the head's volume; neighbouring locks a touch apart in value so they read as clumps"""
    rng = np.random.RandomState(seed + 101)
    for i, m in enumerate(locks):
        nrm = n_dome(m, R=R, f=0.9) * wdome + glob
        bj = bias + (rng.choice([-1.0, 0.0, 0.6]) * lb if lb else 0.0) + (HAIR_BIAS if mat == 'hair_s' else 0.0)
        p = Part(name, m, mat, nrm, z + i * 0.001, contour=1, mincl=4, pattern=(np.where(m, band, 0) if band is not None else None), bias=bj, shift=shift)
        p.nocontour = ('hknot',) if name == 'hknot' else HAIR_NAMES   # a knot is its own mass: its edge shows over the hair under it
        c.parts.append(p)

HAIR_NAMES = ('hair', 'hfront', 'hback', 'hcrest', 'hknot', 'hside', 'hshave', 'htie')

def union(ms):
    u = np.zeros((H, W), bool)
    for q in ms: u |= q
    return u

SHINE_C = {'S': (47, 45), 'N': (49, 45), 'W': (51, 45), 'E': (51, 45)}
def finish(c, m, origin, dtheta=14.0, swirl=0.0, keep=None, R=2.4, taper=2.4, tjit=1.8, seed=1, z=51, mat='hair_s', name='hair',
           ring=(0.70, 0.86), lb=0.07, glob=None, bias=0.0, rscale=14.0):
    """a hair mass: locks along the flow from `origin`, ragged tips away from `keep`, a shine arc, shaded bundles"""
    lk, r, th = locks_of(c, m, origin, dtheta, swirl, seed=seed, rscale=rscale)
    if keep is not None: lk = tips(c, lk, r, m, keep, taper, tjit, seed + 5, th)
    mm = union(lk)
    band = None
    if ring:
        cx, cy = SHINE_C[c.fac]; band = shine(c, cx, cy, 15, 15, ring[0], ring[1], mm)
    add_locks(c, lk, z, glob if glob is not None else glob_n(c), R=R, band=band, mat=mat, name=name, lb=lb, seed=seed, bias=bias)
    return mm

def shine(c, cx, cy, rx, ry, r0, r1, mask, ang=(-155, -55)):
    """one broken shine arc on the crown's upper left (+1 step), locked to the head"""
    u = (PX - c.X(cx)) / rx; v = (PY - (cy + c.hy)) / ry
    rr = np.hypot(u, v); a = np.degrees(np.arctan2(v, u * (-1 if c.mir else 1)))
    if c.mir: a = np.degrees(np.arctan2(v, -u))
    lit = (a > ang[0]) & (a < ang[1])
    if c.mir:   # E: the light still comes from the top left of the screen
        a2 = np.degrees(np.arctan2(v, u)); lit = (a2 > ang[0]) & (a2 < ang[1])
    return np.where(mask & (rr > r0) & (rr < r1) & lit, 1, 0)

def fade_strokes(c, mask, seed=5, every=3, ln=(4, 6)):
    """short clipped hair: vertical strokes a step darker at uneven spacing, length and phase (an even grid reads as a grille),
    locked to the head; each stroke at least 4 px so it survives the cluster clean-up"""
    rng = np.random.RandomState(seed + 17)
    on = rng.rand(W) < 1.0 / max(1.5, every - 0.6); ph = rng.randint(0, 9, W); L = rng.randint(ln[0], ln[1] + 1, W); G = rng.randint(3, 7, W)
    lx = np.floor(PX).astype(int); ly = np.floor(PY - c.hy).astype(int)
    st = on[lx] & (((ly + ph[lx]) % (L[lx] + G[lx])) < L[lx])
    return np.where(mask & st, -1, 0)

# ---------------------------------------------------------------- render one style on one head: the layer block
def sprite(style, body, fac, phase=0):
    c = Ctx(body, fac, phase)
    STYLES[style](c)
    ref = refs_of(body)[fac]
    hp = ref['parts']; st = [tuple(s) for s in ref['stamps']]
    A = np.array(REAL_RENDER(hp, st, []))
    casts = c.casts or [(HAIR_NAMES, -1 if fac == 'E' else 1, 2, ('head', 'ear'), 1)]
    B = np.array(REAL_RENDER(hp + c.parts, st + c.stamps, casts))
    z = np.full((H, W), -1e9, np.float32); kind = np.zeros((H, W), np.int8)
    for p in sorted(hp + c.parts, key=lambda q: q.z):
        z[p.mask] = p.z; kind[p.mask] = KIND.get(p.name, 0)
    hairpx = np.zeros((H, W), bool)
    for p in c.parts: hairpx |= p.mask
    hairpx &= (kind == 0) & (B[..., 3] > 0)
    key = B[..., 0].astype(int) << 16 | B[..., 1].astype(int) << 8 | B[..., 2]
    for y, x in zip(*np.nonzero(hairpx)):   # a lone hair pixel (no same-colour 8-neighbour) takes its hair neighbours' colour
        nb = [(y + j, x + i) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and 0 <= y + j < H and 0 <= x + i < W and B[y + j, x + i, 3]]
        if any(key[q] == key[y, x] for q in nb): continue
        hn = [key[q] for q in nb if hairpx[q]]
        if hn:
            k = max(set(hn), key=hn.count); B[y, x, :3] = ((k >> 16) & 255, (k >> 8) & 255, k & 255)
    diff = (A != B).any(-1) & (B[..., 3] > 0)
    spr = np.where(diff[..., None], B, 0).astype(np.uint8)
    out = dict(rgba=spr, z=np.where(diff, z, -1e9), kind=np.where(diff, kind, -1), skull=c.skull)
    if phase and style in SWAY: out = swing(out, SWAY[style] + c.hy, fac, phase)
    return out

def swing(sp, y0, fac, phase):
    """the hair below row y0 moves as one block (never single pixels): lifted 1 px when the head drops (phase 1) and dropped
    1 px when it rises (phase 2); side on it also trails 1 px behind the head while lifted"""
    y0 = int(round(y0)); dy = -1 if phase == 1 else 1
    dx = (1 if fac == 'W' else -1 if fac == 'E' else 0) if phase == 1 else 0
    live = sp['rgba'][..., 3] > 0
    sel = np.zeros((H, W), bool); sel[y0:] = live[y0:]
    o = {k: v.copy() for k, v in sp.items()}
    o['rgba'][sel] = 0; o['z'][sel] = -1e9; o['kind'][sel] = -1
    ys, xs = np.nonzero(sel); y2, x2 = ys + dy, xs + dx
    ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W)
    for k in ('rgba', 'z', 'kind'): o[k][y2[ok], x2[ok]] = sp[k][ys[ok], xs[ok]]
    if dy > 0:   # the row the band leaves keeps its first row (stretched, never a gap)
        x0 = np.nonzero(live[y0])[0]; x1 = x0 + dx; ok = (x1 >= 0) & (x1 < W)
        for k in ('rgba', 'z', 'kind'): o[k][y0, x1[ok]] = sp[k][y0, x0[ok]]
    return o

def paste(sp, inf):
    """the block on one frame: shifted by the head's offset, cut where the frame has a part in front"""
    out = np.zeros((H, W, 4), np.uint8)
    dx, dy = inf['dx'], inf['dy']
    ys, xs = np.nonzero(sp['rgba'][..., 3])
    y2, x2 = ys + dy, xs + dx
    ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W)
    ys, xs, y2, x2 = ys[ok], xs[ok], y2[ok], x2[ok]
    fz = inf['z'][y2, x2]; fk = inf['kind'][y2, x2]
    sz = sp['z'][ys, xs]; sk = sp['kind'][ys, xs]
    keep = np.where(sk == 0, sz > fz, fk == sk)
    out[y2[keep], x2[keep]] = sp['rgba'][ys[keep], xs[keep]]
    if (~keep).sum():   # where the frame cut the block, no hair pixel is left alone (it would flicker against the hand)
        hair = np.zeros((H, W), bool); hair[y2[keep & (sk == 0)], x2[keep & (sk == 0)]] = True
        key = out[..., 0].astype(int) << 16 | out[..., 1].astype(int) << 8 | out[..., 2]
        for y, x in zip(*np.nonzero(hair)):
            nb = [(y + j, x + i) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and 0 <= y + j < H and 0 <= x + i < W and out[y + j, x + i, 3]]
            if any(key[q] == key[y, x] for q in nb): continue
            hn = [key[q] for q in nb if hair[q]]
            if len(hn) >= 2:
                k = max(set(hn), key=hn.count); out[y, x, :3] = ((k >> 16) & 255, (k >> 8) & 255, k & 255)
            else:
                out[y, x] = 0   # a sliver between a hand and the head: what is under it shows
    return out

def phase_of(R, c, infos):
    """a style that really swings (a ponytail, long hair) has three drawings: at rest, lifted (the head drops: the ends lag
    up) and dropped (the head rises: the ends lag down). Only the walk and the run use them; every other clip rests."""
    if R > 7 or (R, 0) not in infos: return 0
    d = infos[(R, c)]['dy'] - infos[(R, 0)]['dy']
    return 1 if d > 0 else 2 if d < 0 else 0

def build_sheet(style, body, src, row0, sprites, infos):
    nrows = 29 if row0 == 0 else 4
    sh = np.zeros((nrows * 128, 9 * 96, 4), np.uint8)
    for (R, c), inf in sorted(infos.items()):
        ph = phase_of(R, c, infos)
        sp = sprites.get((inf['fac'], ph)) or sprites[(inf['fac'], 0)]
        sh[(R - row0) * 128:(R - row0 + 1) * 128, c * 96:(c + 1) * 96] = paste(sp, inf)
    return Image.fromarray(sh, 'RGBA')

def make(style, body):
    os.makedirs(OUTD, exist_ok=True)
    sprites = {}
    for fac in 'SWNE':
        for ph in PHASES.get(style, (0,)):
            sprites[(fac, ph)] = sprite(style, body, fac, ph)
    sfx = '_f' if body == 'f' else ''
    base = sheet_info(body, 'pl_base', 0)
    hoe = sheet_info(body, 'pl_base_hoe', 12)
    plain = {k: v for k, v in base.items() if not 12 <= k[0] <= 15}
    plain.update(hoe)   # the hoe and the rod draw the plain sheet's swing rows: they follow the hoe's head (as at 1x)
    build_sheet(style, body, 'pl_base', 0, sprites, plain).save(os.path.join(OUTD, f'pl_hair_{style}{sfx}.png'))
    for t in TOOLS:
        inf = sheet_info(body, 'pl_base_' + t, 12)
        build_sheet(style, body, 'pl_base_' + t, 12, sprites, inf).save(os.path.join(OUTD, f'pl_hair_{style}_{t}{sfx}.png'))
    return sprites

# ---------------------------------------------------------------- the styles
STYLES = {}
PHASES = {}
SWAY = {}   # style -> the row below which its long ends swing
def style(fn): STYLES[fn.__name__.replace('st_', '')] = fn; return fn

def glob_n(c, f=0.8):
    if c.fac == 'S': return c.nell(49, 44, 16, 19, f)
    if c.fac == 'N': return c.nell(47, 44, 16, 19, f)
    return c.nell(50, 43, 17, 19, f)

def hole_s(c, line, bot=96):
    """the face as seen from the front: everything under the hairline `line` (left to right)"""
    return c.poly(line + [(line[-1][0], bot), (line[0][0], bot)])

def hole_w(c, line):
    """the face side on (W; E mirrors it): everything in front of and under the hairline `line` (forehead to nape)"""
    return c.poly(line + [(line[-1][0], 96), (20, 96), (20, line[0][1])])

def tri(c, b0, b1, tip, tip2=None):
    """a lock or spike: two base points on the scalp and a tip (a 2-px tip when tip2 is given)"""
    pts = [b0, tip] + ([tip2] if tip2 else []) + [b1]
    return c.poly(pts)

def curls(c, centres, rad, region, seed=1):
    """curl clusters: discs at hand-placed centres, clipped to the region, later ones over earlier ones"""
    rng = np.random.RandomState(seed); out = []
    for (x, y) in centres:
        rr = rad * (0.9 + 0.25 * rng.rand())
        m = c.ell(x, y, rr, rr * 0.92) & region
        if m.sum() >= 4: out.append(m)
    return out

NAPE = [(30, 51), (33.4, 55.0), (36.6, 57.8), (40.4, 59.6), (44, 60.6), (48, 61.0), (52, 60.6), (55.8, 59.6), (59.6, 57.8), (62.8, 55.0), (66, 51)]
NAPE_W = [(53.4, 45.0), (54.8, 46.6), (55.8, 50.0), (56.6, 53.2), (57.8, 55.6), (59.8, 56.8), (62.4, 57.2), (66, 57.2)]   # behind the ear to the nape, ending
# above the skull's back corner: run down to the jaw corner, the back reads as a hood
EAR_W = [(46.2, 47.0), (47.4, 47.0), (48.0, 45.4), (50, 45.0)]                                                       # the sideburn and over the ear
FRONT_S = [(31, 46.4), (34.6, 45.6), (35.8, 43.0), (37.6, 40.4), (40.6, 39.0), (44, 38.6), (48, 38.8), (52, 38.6), (55.4, 39.0),
           (58.4, 40.4), (60.2, 43.0), (61.4, 45.6), (65, 46.4)]                                                     # a natural adult hairline
FRONT_W = [(35.8, 38.8), (39.4, 39.0), (42.2, 39.8), (44.4, 41.6), (45.6, 44.4)]

def short_back(c, top, side, seed, ears=True, nape=NAPE):
    m = c.shell(top, side) & ~hole_s(c, nape)
    return m & ~c.ears if ears else m

def split_fade(c, m, mm, seed):
    """what the top locks leave of a mass: the short (faded) sides, a step darker, in strokes"""
    side = m & ~mm
    if side.sum() >= 4:
        add_locks(c, [side], 50.8, glob_n(c), R=2.0, mat='hair_d', name='hside', band=fade_strokes(c, side, seed=seed), lb=0)

# ---- 1 Swept (the default): the fullest of the short cuts. The top grown long and swept from a part on the wearer's right
#      across the brow (it juts past the forehead side on), the ear tops covered, soft ends at the nape
@style
def st_short(c):
    if c.fac == 'S':
        m = c.shell(3.4, 2.0) & c.above(49.0)
        m &= ~hole_s(c, [(31, 49.0), (34.4, 48.0), (35.4, 44.4), (37.0, 41.2), (39.4, 39.4), (42.2, 39.8), (45.0, 38.6), (48.0, 39.6), (50.8, 39.0),
                         (53.6, 40.4), (56.2, 40.0), (58.2, 41.6), (59.8, 43.4), (60.8, 46.0), (61.8, 48.6), (65, 49.0)])
        finish(c, m, (38, 24), 17, 0.4, keep=c.above(37), taper=3.0, tjit=2.4, seed=4, lb=0.05, ring=(0.64, 0.88))
    elif c.fac == 'N':
        m = c.shell(3.4, 2.0) & ~hole_s(c, [(30, 52), (33.2, 56.0), (36.6, 58.6), (40.4, 60.4), (44, 61.4), (48, 61.8), (52, 61.4), (55.8, 60.4),
                                            (59.6, 58.6), (62.8, 56.0), (66, 52)])
        finish(c, m, (50, 36), 28, 0.25, keep=c.above(50), taper=2.6, tjit=2.0, seed=2, lb=0.05, ring=(0.64, 0.88))
    else:
        m = c.shell(3.4, 2.0) | c.ell(39.0, 37.4, 3.2, 2.6)
        m &= ~hole_w(c, [(33.4, 40.6), (36.4, 41.2), (39.6, 40.6), (42.4, 41.2), (44.6, 42.8), (45.6, 45.4), (46.2, 49.0), (47.6, 49.2), (48.2, 47.0),
                         (49.6, 46.4), (53.0, 46.2), (54.6, 47.6), (55.2, 50.8), (55.8, 53.8), (57.0, 56.2), (59.0, 57.6), (62.0, 58.0), (66, 58.0)])
        finish(c, m, (58, 30), 19, -0.35, keep=c.above(36), taper=3.0, tjit=2.4, seed=5, lb=0.05, ring=(0.64, 0.88))

# ---- 2 Short & neat: a close crop on the skull (barely past its outline), a short straight textured front, clipped sides
@style
def st_crop(c):
    if c.fac == 'S':
        m = c.shell(1.4, 0.7) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
        mm = finish(c, m & (c.above(41.6) | c.poly([(38, 37), (58, 37), (58, 41.6), (38, 41.6)])), (48, 30), 26, 0.0, keep=c.above(37.4),
                    taper=1.2, tjit=0.8, seed=3, lb=0.04)
    elif c.fac == 'N':
        m = short_back(c, 1.4, 0.7, 4)
        mm = finish(c, m & c.above(49), (49, 38), 34, 0.15, keep=c.above(45), taper=1.0, tjit=0.6, seed=6, lb=0.04)
    else:
        m = c.shell(1.4, 0.7) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
        mm = finish(c, m & (c.above(42) | c.poly([(30, 30), (44, 30), (44, 43), (30, 43)])), (56, 31), 24, -0.2, keep=c.above(35),
                    taper=1.2, tjit=0.8, seed=8, lb=0.04)
    split_fade(c, m, mm, 2)

# ---- 3 Side part: a hard part on the left, the top combed over to the right into a lift above the brow; flat clipped sides
@style
def st_sidepart(c):
    if c.fac == 'S':
        m = (c.shell(2.4, 0.9) | c.ell(42.0, 35.0, 7.6, 4.6) & c.below(29.4)) & c.above(46.6) & ~c.ears
        m &= ~hole_s(c, [(31, 46.0), (34.6, 45.4), (35.8, 42.8), (37.4, 40.2), (40.0, 38.8), (44, 38.2), (48, 38.2), (51.6, 38.6),
                         (54.4, 38.6), (55.6, 38.0), (57.6, 39.6), (59.8, 42.4), (61.2, 45.2), (65, 46.0)])
        part = c.cap((55.2, 38.8), (53.6, 33.8), 0.6) & c.skull
        big = m & ~part & (PX < c.X(54.6)); small = m & ~part & ~big
        mm = finish(c, big & c.above(43.4), (60, 26), 18, 0.5, keep=c.above(36), taper=1.6, seed=11, lb=0.04, ring=(0.62, 0.86))
        mm |= finish(c, small & c.above(43.4), (52, 28), 40, -0.2, keep=c.above(36), taper=1.0, seed=12, ring=None, lb=0.04)
        split_fade(c, m & ~part, mm, 3)
    elif c.fac == 'N':   # from behind the part shows on the left as the seam where the two sides are combed apart
        m = short_back(c, 2.4, 0.9, 5)
        top = m & c.above(51)
        mm = finish(c, top & (PX < 43.0), (40, 30), 30, -0.3, keep=c.above(47), taper=1.4, tjit=1.0, seed=13, lb=0.04, ring=None)
        mm |= finish(c, top & (PX >= 43.0), (46, 31), 26, 0.3, keep=c.above(47), taper=1.4, tjit=1.0, seed=17, lb=0.04)
        split_fade(c, m, mm, 5)
    else:
        m = (c.shell(2.4, 0.9) | c.ell(42.0, 33.6, 4.6, 3.6)) & ~c.ears & ~hole_w(c, [(35.2, 38.2)] + FRONT_W[1:] + EAR_W + NAPE_W)
        top = m & (c.above(43.6) | c.poly([(30, 30), (45, 30), (45, 44), (30, 44)]))
        if c.fac == 'W':   # the part is on the left: seen only when the left side faces the camera
            over = top & c.poly([(30, 20), (70, 20), (70, 34.0), (53.6, 34.2), (42.0, 36.6), (30, 37.4)])
            mm = finish(c, over, (60, 42), 22, 0.3, keep=c.above(40), taper=1.2, seed=14, lb=0.04, ring=(0.62, 0.86))
            mm |= finish(c, top & ~over, (47, 31), 20, -0.3, keep=c.above(37.6), taper=1.4, seed=15, ring=None, lb=0.04)
        else:
            mm = finish(c, top, (52, 26), 20, -0.4, keep=c.above(36), taper=1.4, seed=16, lb=0.04, ring=(0.62, 0.86))
        split_fade(c, m, mm, 6)

# ---- 4 Fringe: a blunt, slightly choppy fringe kept 2-3 px clear of the brows, a sleek rounded shape to the jaw corner whose
#      ends tuck BEHIND the jaw (the jaw and chin always show: STANDARD 2), the back to the collar
@style
def st_bangs(c):
    if c.fac == 'S':
        m = (c.shell(3.0, 2.0) | c.ell(48, 46.6, 15.2, 13.4)) & c.above(60.4)
        m &= ~hole_s(c, [(30, 52), (35.0, 52), (35.4, 48.4), (36.4, 45.0), (38.2, 41.6), (41.0, 41.8), (43.6, 41.0), (46.2, 41.8), (48.8, 40.8),
                         (51.4, 41.6), (54.0, 41.0), (56.6, 41.8), (58.4, 41.4), (60.0, 45.0), (60.8, 48.4), (61.2, 52), (66, 52)])
        finish_long(c, m, (48, 25), 15, 0.0, c.above(39), 51.0, seed=21, taper=2.2, tjit=1.4, R=2.8, lb=0.05, z_lo=49.5)
        back_hair(c, 64, w0=14.2, seed=21)
    elif c.fac == 'N':
        m = (c.shell(3.0, 2.0) | c.ell(48, 47.6, 15.0, 15.8)) & c.above(64.0)
        finish(c, m, (49, 33), 17, 0.1, keep=c.above(52), taper=2.2, tjit=1.4, seed=23, lb=0.05, R=2.8, ring=(0.64, 0.88))
    else:
        m = (c.shell(3.0, 2.0) | c.ell(54.6, 47.6, 10.4, 15.8)) & c.above(64.0)
        m &= ~hole_w(c, [(33.4, 41.2), (36.6, 41.6), (39.6, 41.0), (42.4, 42.0), (44.4, 44.8), (45.4, 49.0), (47.4, 53.6), (51.2, 56.8), (55.0, 58.4),
                         (57.4, 60.2), (58.6, 63.0), (59.4, 96)])
        finish(c, m, (62, -6), 6.5, 0.0, keep=c.above(38), taper=2.2, tjit=1.4, seed=24, lb=0.05, R=3.0, ring=(0.64, 0.88))

# ---- 5 Shaggy: choppy layers with lift at the crown, a long fringe parted to one side and kept off the brows, jagged ends
#      that tuck behind the jaw at the sides and flick out on the collar behind
@style
def st_shaggy(c):
    if c.fac == 'S':
        m = (c.shell(4.2, 2.8) | c.ell(48, 46.0, 17.4, 15.0)) & c.above(61.0)
        m &= ~hole_s(c, [(30, 50), (34.4, 50), (34.8, 47.0), (35.8, 44.0), (37.4, 41.0), (40.0, 41.8), (42.4, 39.8), (44.8, 41.4), (47.2, 40.4),
                         (49.4, 38.0), (51.6, 39.6), (54.4, 39.2), (56.8, 41.4), (58.8, 40.8), (60.4, 44.0), (61.4, 47.0), (61.8, 50), (66, 50)])
        add_locks(c, locks_of(c, m, (48, 26), 26, 0.1, seed=31)[0], 49.4, glob_n(c), R=2.6, mat='hair_d', name='hside', lb=0.04)
        finish_long(c, m & c.above(59.0), (50, 25), 17, -0.25, c.above(38), 50.0, seed=32, taper=4.0, tjit=3.2, R=2.8, lb=0.05, z_lo=49.5)
        bk = c.ell(48, 54, 16.0, 12.6) & c.above(66.8)
        bl = tips(c, locks_of(c, bk, (48, 30), 12, 0.0, seed=33)[0], np.hypot(PX - 48, PY - 30 - c.hy), bk, c.above(60), 3.6, 3.0, 34)
        add_locks(c, bl, 29, c.nell(48, 54, 14, 13, 0.6), R=2.0, mat='hair_d', name='hback', lb=0.05)
    elif c.fac == 'N':
        m = (c.shell(4.2, 2.8) | c.ell(48, 48.6, 17.0, 17.4)) & c.above(67.6)
        add_locks(c, locks_of(c, m, (49, 33), 26, 0.1, seed=34)[0], 50.5, glob_n(c), R=2.6, mat='hair_d', name='hside', lb=0.04)
        finish(c, m & c.above(65.0), (49, 32), 17, 0.25, keep=c.above(50), taper=4.0, tjit=3.2, seed=35, lb=0.05, R=2.8, ring=(0.64, 0.88))
    else:
        m = (c.shell(4.2, 2.8) | c.ell(55.4, 48.0, 11.4, 17.6)) & c.above(67.6)
        m &= ~hole_w(c, [(32.6, 41.4), (35.8, 42.4), (38.6, 40.6), (41.6, 41.8), (43.8, 44.6), (45.0, 48.4), (47.0, 53.0), (50.6, 56.4), (54.6, 58.4),
                         (57.4, 60.4), (58.8, 64.0), (59.6, 96)])
        add_locks(c, locks_of(c, m, (62, -6), 9, 0.0, seed=36)[0], 50.5, glob_n(c), R=2.6, mat='hair_d', name='hside', lb=0.04)
        finish(c, m & c.above(65.0), (64, -8), 6.5, -0.05, keep=c.above(37), taper=3.4, tjit=2.6, seed=37, lb=0.05, R=3.0, ring=(0.64, 0.88))

# ---- 6 Spiky: clipped sides, the top worked up into chunky clumps that stand out from the crown and lean forward at the front
SPIKES = {'S': [((36.4, 41.0), (43.0, 36.0), (34.0, 34.0)), ((39.8, 37.6), (47.4, 33.8), (40.6, 28.4)), ((44.6, 34.4), (52.0, 34.2), (47.8, 25.6)),
                ((48.8, 34.0), (56.4, 37.4), (55.6, 27.6)), ((53.2, 36.2), (59.8, 41.0), (62.0, 33.4))],
          'N': [((36.0, 42.4), (43.0, 36.0), (33.8, 35.6)), ((39.8, 37.6), (47.4, 33.8), (41.0, 28.8)), ((44.6, 34.4), (52.0, 34.2), (48.4, 26.2)),
                ((48.8, 34.0), (56.4, 37.4), (55.4, 28.2)), ((53.2, 36.2), (60.2, 42.4), (62.2, 34.8))],
          'W': [((37.0, 41.0), (43.0, 35.4), (32.6, 31.8)), ((40.8, 36.4), (48.0, 33.0), (38.6, 26.0)), ((45.4, 33.4), (53.0, 33.6), (46.0, 24.4)),
                ((50.6, 33.2), (58.0, 36.4), (54.4, 25.6)), ((55.6, 35.0), (61.6, 41.0), (61.6, 29.0)), ((59.6, 39.0), (63.4, 46.4), (66.6, 37.0))]}
@style
def st_spiky(c):
    if c.fac == 'S': m = c.shell(1.2, 0.6) & c.above(45.4) & ~c.ears & ~hole_s(c, [(31, 45.0), (34.6, 44.4), (35.8, 42.2), (37.6, 39.8), (40.6, 38.4),
                                                                                    (44, 38.0), (48, 38.2), (52, 38.0), (55.4, 38.4), (58.4, 39.8),
                                                                                    (60.2, 42.2), (61.4, 44.4), (65, 45.0)])
    elif c.fac == 'N': m = short_back(c, 1.2, 0.6, 7)
    else: m = c.shell(1.2, 0.6) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
    sp = SPIKES['W' if c.side else c.fac]
    lk = []
    for b0, b1, t in sp:
        dx, dy = b1[0] - b0[0], b1[1] - b0[1]
        lk.append(c.poly([(b0[0], b0[1] + 3.0), b0, t, (t[0] + dx * 0.22, t[1] + 1.4 + dy * 0.1), b1, (b1[0], b1[1] + 3.0)]))
    top = m & (c.above(40) if not c.side else (c.above(41) | c.poly([(30, 30), (44, 30), (44, 43), (30, 43)])))
    mm = finish(c, top, (48 if not c.side else 54, 40), 30, 0.0, keep=c.above(36), taper=1.2, ring=None, seed=41, z=50.9, lb=0.04)
    split_fade(c, m, mm | union(lk), 7)
    cx, cy = SHINE_C[c.fac]
    add_locks(c, lk, 51.2, glob_n(c, 0.6), R=2.4, band=shine(c, cx, cy - 3, 14, 14, 0.62, 0.9, union(lk)), lb=0.06, seed=43)

# ---- 7 Buzzed: clipped to the skull, no volume at all: a dark coat of short hair on the scalp, a soft hairline, ears clear
def scalp(c, hole):
    """the scalp inside a hairline, with at most half a pixel of lift (clipped hair sits ON the skull)"""
    return (c.skull | (c.dist <= 0.45) & c.above(40)) & ~c.ears & ~hole
@style
def st_buzz(c):
    if c.fac == 'S':
        m = scalp(c, hole_s(c, [(31, 46.6), (34.6, 45.8), (35.8, 43.0), (37.4, 40.8), (39.8, 40.0), (42.0, 40.4), (44.4, 39.4), (48, 39.0),
                               (51.6, 39.4), (54.0, 40.4), (56.2, 40.0), (58.6, 40.8), (60.2, 43.0), (61.4, 45.8), (65, 46.6)])) & c.above(47)
    elif c.fac == 'N':
        m = scalp(c, hole_s(c, [(30, 50), (34, 55.2), (38, 58.4), (42.4, 60.2), (45.6, 59.8), (48, 61.0), (50.4, 59.8), (53.6, 60.2), (58, 58.4),
                               (62, 55.2), (66, 50)]))
    else:
        m = scalp(c, hole_w(c, [(36.0, 39.6), (39.4, 40.0), (42.0, 40.6), (44.4, 42.0), (45.6, 44.6), (46.0, 46.8), (47.4, 46.8), (48.0, 45.4)]
                            + NAPE_W[:1] + NAPE_W))
    cx, cy = SHINE_C[c.fac]
    pat = fade_strokes(c, m, seed=3, every=3) + shine(c, cx, cy, 15, 15, 0.70, 0.88, m)
    p = Part('hair', m, 'hair_d', n_dome(m, R=1.4, f=0.5) + glob_n(c), 51, contour=1, mincl=4, pattern=pat)
    p.nocontour = HAIR_NAMES; c.parts.append(p)

# ---- 8 Mohawk: the sides clipped to a dark coat on the skull, one tall crest from the brow to the nape, its locks leaning forward
def _fin_w():
    """the crest side on, facing left: one ridge standing tall from the brow to the crown and down the back of the head; shallow
    notches (about 1.6 px), each lock's tip over its front edge with the slope behind it, the brow lock tallest"""
    tips_ = [(36.0, 24.4), (40.6, 25.2), (45.2, 25.8), (49.8, 26.6), (54.4, 27.8), (58.6, 29.6), (62.2, 32.4), (64.8, 36.2)]
    top = []
    for x, y in tips_: top += [(x, y), (x + 3.8, y + 2.4)]
    return top + [(65.0, 42.0), (65.2, 47.6), (64.0, 52.8), (61.4, 56.6), (59.8, 56.0), (61.6, 51.6), (62.0, 46.0), (60.6, 40.4),
                  (56.6, 36.2), (51.0, 34.2), (46.0, 34.4), (42.0, 36.4), (39.8, 39.0), (38.6, 39.4), (37.8, 34.6), (36.8, 29.4)]
FIN_W = _fin_w()
@style
def st_mohawk(c):
    if c.fac == 'S': sh = scalp(c, hole_s(c, FRONT_S)) & c.above(47)
    elif c.fac == 'N': sh = scalp(c, hole_s(c, [(30, 50), (34, 55.2), (38, 58.2), (43, 59.6), (48, 60.0), (53, 59.6), (58, 58.2), (62, 55.2), (66, 50)]))
    else: sh = scalp(c, hole_w(c, FRONT_W + EAR_W + NAPE_W))
    if not c.side:
        col = c.poly([(43.6, 41), (43.4, 33), (43.6, 28.4), (44.2, 25.8), (45.4, 24.2), (47.0, 23.6), (48.2, 24.2), (49.4, 23.4), (51.0, 24.0),
                      (52.0, 25.6), (52.6, 28.4), (52.8, 33), (52.6, 41)])
        if c.fac == 'N': col |= c.poly([(44.2, 38), (52.0, 38), (52.2, 50), (51.4, 57.6), (48, 58.6), (44.6, 57.6), (43.8, 50)])
        else: col &= ~hole_s(c, [(30, 41.0), (43, 41.0), (45, 39.8), (48, 39.2), (51, 39.8), (53, 41.0), (66, 41.0)])
        lx = PX - c.X(48)
        lk = [col & (lx < -1.6), col & (lx >= -1.6) & (lx < 1.8), col & (lx >= 1.8)]
        glob = c.nell(48, 36, 7.5, 16, 0.9)
    else:
        col = c.poly(FIN_W)
        sx = (PX if not c.mir else W - PX) - 0.42 * (PY - 30 - c.hy)
        edges = [x - 0.42 * (y - 30) for x, y in FIN_W[1:15:2]] + [99]
        k = np.searchsorted(np.array(edges), sx)
        lk = [col & (k == i) for i in range(len(edges))]
        glob = c.nell(48, 36, 15, 13, 0.85)
    sh &= ~col
    p = Part('hshave', sh, 'hair_d', n_dome(sh, R=1.4, f=0.5) + glob_n(c), 50.6, contour=1, mincl=4, pattern=fade_strokes(c, sh, seed=6, every=3))
    p.nocontour = HAIR_NAMES; c.parts.append(p)
    lk = [q for q in lk if q.sum() >= 4]
    cx = 47 if not c.side else 49
    add_locks(c, lk, 51.2, glob, R=2.4, band=shine(c, cx, 37, 9 if not c.side else 14, 14, 0.55, 0.9, col), lb=0.05, seed=51, name='hcrest', bias=0.04)

# ---- 9 Top knot: everything pulled up smooth into a knot on the crown, a wrap at its base, ears clear
@style
def st_topknot(c):
    if c.fac == 'S': m = c.shell(1.6, 1.0) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
    elif c.fac == 'N': m = short_back(c, 1.6, 1.0, 10)
    else: m = c.shell(1.6, 1.0) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
    kx, ky, krx, kry = (48.4, 28.4, 5.8, 4.8) if not c.side else (54.6, 28.8, 5.2, 5.0)
    finish(c, m, (kx, ky + 2), 20, 0.0, keep=c.above(80), ring=(0.64, 0.86), seed=61, lb=0.04)
    knot = c.ell(kx, ky, krx, kry)
    wraps = locks_of(c, knot, (kx, ky), 120, 1.1, jit=0.1, seed=62, rscale=5.0)[0]
    add_locks(c, wraps, 51.6, c.nell(kx, ky, krx + 1, kry + 1, 0.9), R=2.0, name='hknot', lb=0.05, seed=63,
              band=shine(c, kx + 1.0, ky + 1.0, krx, kry, 0.45, 0.9, knot, ang=(-175, -80)))
    tie = c.ell(kx, ky + kry - 0.2, krx * 0.72, 1.3) & ~knot & c.above(ky + kry + 2) | (c.ell(kx, ky + kry, krx * 0.7, 1.2) & knot & c.below(ky + kry - 0.8))
    add_locks(c, [tie], 51.7, c.nell(kx, ky + kry, krx, 2.0, 0.6), R=1.0, mat='hair_d', name='htie', lb=0, shift=-1)

# ---- 10 Curly: a rounded mass of big curl clumps (a few, not many) with one shine arc across the crown; it sits above the
#       brow (no overhang side on) and the side clumps tuck behind the jaw
def _ring(cx, cy, rx, ry, a0, a1, n):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]
def clumps(c, spec, region, crown=None):
    """curl clumps at hand-placed (x, y, r), later ones over earlier ones; with a crown each clump is a ringlet drawn out along
    the hair's fall from it (half again as long as it is wide), not a disc (discs read as grapes or cauliflower)"""
    out = []
    for x, y, r in spec:
        if crown is None or y < crown[1] + 2:   # on top the curls lie round (drawn out upward they read as tufts or horns)
            m = c.ell(x, y, r, r * 0.92) & region
        else:
            dx, dy = c.X(x) - c.X(crown[0]), y - crown[1]; L = max(1e-3, math.hypot(dx, dy)); ux, uy = dx / L, dy / L
            px, py = PX - c.X(x), PY - (y + c.hy)
            a = px * ux + py * uy; b = -px * uy + py * ux
            m = ((a / (r * 1.25)) ** 2 + (b / (r * 0.82)) ** 2 <= 1.0) & region
        if m.sum() >= 6: out.append(m)
    return out
@style
def st_curly(c):
    """each clump its own round curl with a crease where it overlaps the next (curls, not a cap); the silhouette is the clumps'
    bumps, about 4 px outside the skull; the fringe's clumps end at four heights above the brows"""
    if c.fac in ('S', 'N'):
        rr = [3.4, 4.4, 3.8, 4.8, 3.6, 4.2, 4.6, 3.6, 4.4, 3.8, 4.0]; dd = [0.6, -0.4, 0.8, -0.6, 0.4, 0.9, -0.2, 0.7, -0.5, 0.5, 0.2]
        spec = [(48 + (x - 48) * (1 + d / 12), 45.6 + (y - 45.6) * (1 + d / 12), r) for (x, y), r, d in zip(_ring(48, 45.6, 11.6, 12.4, 160, 380, 11), rr, dd)]
        spec += [(x, y, 4.2) for x, y in _ring(48, 42.6, 5.6, 6.2, 195, 345, 4)]
        if c.fac == 'S':
            spec += [(40.4, 39.6, 3.4), (45.4, 38.6, 3.6), (50.8, 39.4, 3.3), (55.8, 38.4, 3.5)]
            face = hole_s(c, [(30, 51), (35.6, 51), (35.8, 47.6), (37.0, 45.2), (40.0, 44.0), (44.0, 44.4), (48, 44.0), (52.0, 44.4), (56.0, 44.0),
                              (59.0, 45.2), (60.2, 47.6), (60.4, 51), (66, 51)])
            under = c.skull & c.above(40.6)
        else:
            spec += [(43.6, 49.4, 4.3), (52.4, 49.4, 4.3), (48.0, 46.4, 4.2), (40.4, 54.2, 4.0), (48.0, 55.4, 4.2), (55.6, 54.2, 4.0)]
            face = c.below(61.0); under = c.skull & c.above(58)
    else:
        spec = [(53.6, 31.6, 4.6), (59.6, 33.8, 4.0), (63.4, 39.4, 4.8), (64.8, 46.6, 4.2), (63.6, 53.0, 4.6), (58.8, 57.0, 3.8), (54.6, 55.4, 4.2),
                (47.4, 32.2, 3.6), (42.6, 35.0, 3.8), (55.0, 39.6, 4.6), (58.6, 46.0, 4.4), (51.8, 46.4, 3.6), (49.0, 39.0, 3.8)]
        face = hole_w(c, [(38.6, 36.0), (40.6, 37.6), (42.6, 40.2), (44.6, 43.6), (45.8, 47.0), (47.6, 51.2), (50.6, 54.6), (54.0, 57.0), (56.6, 58.6),
                          (58.6, 59.4), (62, 96)])
        under = c.skull & ~face
    crown = (48, 40) if not c.side else (53, 39)
    lk = [q & ~face for q in clumps(c, spec, np.ones((H, W), bool), crown=crown if c.fac != 'S' else None)]
    lk = [q for q in lk if q.sum() >= 6]
    mm = union(lk)
    fill = (mm | under & ~face) & ~c.below(61.4)
    cx, cy = SHINE_C[c.fac]
    band = shine(c, cx, cy, 15, 15, 0.68, 0.84, mm)
    def put(locks, z, seed):
        n0 = len(c.parts)
        add_locks(c, locks, z, glob_n(c, 0.6), R=3.0, wdome=1.0 if c.fac == 'S' else 1.3, lb=0.04, seed=seed, band=band, bias=-0.06)
        if c.fac == 'S':
            for p in c.parts[n0:]: p.nocontour = ('hside',)   # from the front a crease where one curl lies over the next
    if c.fac == 'S':   # below the ear the clumps lie behind the jaw
        add_locks(c, [fill & c.above(51)], 50.4, glob_n(c), R=1.6, mat='hair_d', name='hside', lb=0)
        add_locks(c, [fill & c.below(51)], 49.3, glob_n(c), R=1.6, mat='hair_d', name='hside', lb=0)
        put([q & c.above(51) for q in lk if (q & c.above(51)).sum() >= 4], 51, 72)
        put([q & c.below(51) for q in lk if (q & c.below(51)).sum() >= 4], 49.4, 73)
    else:
        add_locks(c, [fill], 50.4, glob_n(c), R=1.6, mat='hair_d', name='hside', lb=0)
        put(lk, 51, 72)

# ================================================================ batch 2: the longer styles
BANDS_S = [(52.0, 51, 'hair'), (66.0, 49.5, 'hside'), (999, 44, 'hfront')]   # front view: on the head, BEHIND the jaw, then over the chest
def add_split(c, locks, ysplit, glob, R=2.4, band=None, lb=0.07, seed=1, z_hi=51, z_lo=44, mat='hair_s', bias=0.0):
    """locks that run from the head down over the body: each lock shaded whole, then cut into depth bands by row. `ysplit` is
    one row (above: on the head at z_hi; below: over the torso and under the arms at z_lo) or a list of (row, depth, name)"""
    bands = ysplit if isinstance(ysplit, list) else [(ysplit, z_hi, 'hair'), (999, z_lo, 'hfront')]
    rng = np.random.RandomState(seed + 101)
    for i, m in enumerate(locks):
        nrm = n_dome(m, R=R, f=0.9) + glob
        bj = bias + rng.choice([-1.0, 0.0, 0.6]) * lb + (HAIR_BIAS if mat == 'hair_s' else 0.0)
        y0 = -999
        for y1, z, nm in bands:
            part = m & c.below(y0) & c.above(y1); y0 = y1
            if part.sum() < 1: continue
            p = Part(nm, part, mat, nrm, z + i * 0.001, contour=1, mincl=4, pattern=(np.where(part, band, 0) if band is not None else None), bias=bj)
            p.nocontour = HAIR_NAMES; c.parts.append(p)

def finish_long(c, m, origin, dtheta, swirl, keep, ysplit, seed, taper=2.6, tjit=2.0, R=2.4, lb=0.07, ring=(0.70, 0.86), z_lo=44, rscale=14.0):
    lk, r, th = locks_of(c, m, origin, dtheta, swirl, seed=seed, rscale=rscale)
    lk = tips(c, lk, r, m, keep, taper, tjit, seed + 5, th)
    mm = union(lk); band = None
    if ring:
        cx, cy = SHINE_C[c.fac]; band = shine(c, cx, cy, 15, 15, ring[0], ring[1], mm)
    add_split(c, lk, ysplit, glob_n(c), R=R, band=band, lb=lb, seed=seed, z_lo=z_lo)
    return mm

def mirror_pts(pts): return [(96 - x, y) for x, y in pts]

def back_hair(c, y1, w0=15.4, z=29, seed=0):
    """front view: the hair behind the neck and shoulders, seen beside the neck (a step darker)"""
    bk = c.poly([(48 - w0, 50), (48 + w0, 50), (48 + w0 + 1.2, y1 - 3), (48 + w0 - 2, y1), (48 - w0 + 2, y1), (48 - w0 - 1.2, y1 - 3)])
    add_locks(c, locks_of(c, bk, (48, 30), 9, 0.0, seed=seed + 7)[0], z, c.nell(48, 54, 14, 13, 0.6), R=2.0, mat='hair_d', name='hback', lb=0.05)

# ---- 11 Afro: a full rounded crown of tight curls, wider than the shoulders' half, the hairline showing at the brow
@style
def st_afro(c):
    if c.fac in ('S', 'N'):
        cen = _ring(48, 41.6, 16.6, 14.2, 150, 390, 12) + _ring(48, 40.4, 9.6, 8.0, 170, 370, 7) + [(48, 39.0)]
        cen += [(32.4, 51.6), (63.6, 51.6)]
        face = hole_s(c, [(31, 66), (34.8, 56.6), (35.6, 49.0), (36.6, 44.6), (38.8, 41.6), (42.4, 40.0), (48, 39.4), (53.6, 40.0), (57.2, 41.6),
                          (59.4, 44.6), (60.4, 49.0), (61.2, 56.6), (65, 66)]) if c.fac == 'S' else c.below(60)
    else:
        cen = _ring(52, 41.6, 16.0, 14.2, 160, 420, 13) + _ring(52.6, 40.4, 9.4, 8.0, 180, 400, 7) + [(53, 39.0)]
        face = hole_w(c, [(33.6, 41.6), (37.6, 41.0), (41.6, 41.4), (44.4, 43.8), (45.8, 47.6), (47.0, 52.0), (50.4, 54.2), (54.4, 56.6), (57.6, 60.0), (60, 64)])
    lk = [q & ~face for q in curls(c, cen, 4.3, np.ones((H, W), bool), seed=81)]
    lk = [q for q in lk if q.sum() >= 6]; mm = union(lk)
    add_locks(c, [(mm | c.shell(3.0, 2.0)) & ~face], 50.4, glob_n(c), R=1.6, mat='hair_d', name='hside', lb=0)
    cx, cy = (48, 41) if not c.side else (52, 41)
    add_locks(c, lk, 51, c.nell(cx, 40, 19, 17, 0.7), R=3.4, wdome=0.7, lb=0.05, seed=82, band=shine(c, cx, cy, 18, 16, 0.62, 0.84, mm))

# ---- 12 Wavy: long loose waves past the shoulders from a side part, the front locks over the collarbones
SWAY['wavy'] = 70
PHASES['wavy'] = (0, 1, 2)
def _wave(pts, amp=0.9, per=9.0, ph=0.0, y0=50):
    return [(x + (amp * math.sin((y - y0) / per * 2 * math.pi + ph) if y > y0 else 0), y) for x, y in pts]
@style
def st_wavy(c):
    if c.fac == 'S':
        L = _wave([(31.6, 44), (30.0, 52), (30.2, 60), (30.8, 68), (31.6, 74), (33.0, 78.6), (35.4, 80.4), (38.0, 79.0), (38.8, 73), (38.0, 66),
                   (36.6, 60), (36.0, 52)], ph=0.0)
        Rr = mirror_pts(_wave([(31.6, 44), (30.2, 52), (30.0, 60), (30.6, 68), (31.4, 74.6), (33.0, 79.4), (35.6, 81.0), (38.2, 79.4), (38.8, 73),
                               (37.8, 66), (36.6, 60), (36.0, 52)], ph=1.4))
        m = c.shell(3.0, 2.0) | c.poly(L) | c.poly(Rr)
        m &= ~hole_s(c, [(35.6, 70), (36.2, 60), (36.4, 52), (36.8, 47.2), (38.0, 43.4), (41.0, 41.6), (44.6, 40.8), (47.6, 41.6), (50.2, 40.2),
                         (53.4, 39.0), (56.6, 39.8), (58.8, 42.4), (59.8, 46.6), (59.8, 52), (59.8, 60), (60.4, 70)])
        finish_long(c, m, (50, 26), 17, 0.2, c.above(40), BANDS_S, seed=91)
        back_hair(c, 74, seed=91)
    elif c.fac == 'N':
        m = c.shell(3.0, 2.0) | c.poly(_wave([(32.4, 46), (63.6, 46), (65.0, 58), (64.6, 70), (63.2, 78), (60.6, 82.6), (48, 84.0), (35.4, 82.6),
                                             (32.8, 78), (31.4, 70), (31.0, 58)], amp=0.8, per=10))
        finish_long(c, m, (46, 32), 18, -0.15, c.above(52), 66.0, seed=92)
    else:
        m = c.shell(3.0, 2.0) | c.poly(_wave([(47, 40), (60, 36), (65.4, 46), (66.0, 58), (65.2, 70), (63.8, 78), (61.4, 82.6), (56.4, 82.4),
                                             (53.6, 77), (52.8, 70), (51.6, 63), (49.4, 58)], amp=0.9, per=10))
        m &= ~hole_w(c, [(35.4, 41.6), (39.4, 41.0), (42.4, 41.6), (44.8, 43.8), (46.2, 47.0), (47.2, 51.4), (48.4, 56.0), (50.2, 60.4), (51.8, 66), (52.6, 96)])
        finish_long(c, m, (54, 28), 18, -0.2, c.above(40), 66.0, seed=93)

# ---- 13 Bob: a sleek bob from a side part, no fringe, longer at the front; its ends tuck behind the jaw corner (the jaw shows)
@style
def st_bob(c):
    if c.fac == 'S':
        m = (c.shell(2.6, 1.8) | c.poly([(31.6, 44), (30.8, 52), (31.2, 58.6), (33.0, 61.6), (36.0, 62.4), (37.6, 60)]) |
             c.poly(mirror_pts([(31.6, 44), (30.8, 52), (31.2, 58.6), (33.0, 61.6), (36.0, 62.4), (37.6, 60)])))
        m &= ~(hole_s(c, [(35.6, 51), (36.0, 47.6), (37.2, 44.2), (39.6, 41.6), (43.0, 40.0), (46.6, 39.4), (50.4, 38.4), (53.6, 38.6),
                          (56.6, 40.4), (58.8, 43.6), (60.0, 47.6), (60.4, 51)]) & c.above(51))   # below the ear the ends lie behind the jaw
        finish_long(c, m, (52, 26), 17, 0.25, c.above(57), [(51.0, 51, 'hair'), (999, 49.5, 'hside')], seed=101, taper=1.2, tjit=0.8, R=2.8, lb=0.05,
                    ring=(0.64, 0.88))
        back_hair(c, 63, w0=14.6, seed=101)
    elif c.fac == 'N':
        m = c.shell(2.6, 1.8) | c.poly([(32.6, 46), (63.4, 46), (64.4, 55), (64.0, 60.4), (61.6, 62.8), (48, 63.2), (34.4, 62.8), (32.0, 60.4), (31.6, 55)])
        finish(c, m, (45, 32), 18, -0.15, keep=c.above(58), taper=1.2, tjit=0.8, seed=102, lb=0.05, R=2.8, ring=(0.64, 0.88))
    else:
        m = c.shell(2.6, 1.8) | c.poly([(47, 40), (60, 36), (65.0, 46), (65.2, 54), (64.2, 60.2), (61.0, 62.8), (55.0, 63.0), (49.6, 62.2), (46.8, 61.2)])
        m &= ~hole_w(c, [(35.2, 41.0), (39.4, 40.6), (42.2, 41.4), (44.2, 43.6), (45.2, 47.0), (46.2, 51.2), (48.6, 55.0), (52.2, 57.6), (55.4, 59.2),
                         (57.6, 61.0), (58.6, 63.4), (59.4, 96)])
        finish(c, m, (55, 28), 18, -0.2, keep=c.above(57) & ~c.poly([(28, 30), (44, 30), (44, 45), (28, 45)]), taper=1.2, tjit=0.8, seed=103, lb=0.05, R=3.0, ring=(0.64, 0.88))

# ---- 14 Long: straight hair to the middle of the back from a centre part, the front locks lying over the collarbones
SWAY['long'] = 72
PHASES['long'] = (0, 1, 2)
@style
def st_long(c):
    if c.fac == 'S':
        L = [(31.6, 44), (30.6, 52), (30.8, 60), (31.4, 68), (32.0, 75), (33.0, 79.6), (35.6, 80.8), (38.4, 79.8), (39.0, 74), (38.2, 66), (37.0, 60)]
        m = c.shell(2.8, 1.8) | c.poly(L) | c.poly(mirror_pts(L))
        m &= ~hole_s(c, [(36.4, 70), (36.6, 60), (36.6, 52), (37.0, 47.0), (38.2, 43.0), (41.0, 40.4), (44.8, 39.0), (47.6, 38.4), (48.4, 38.4),
                         (51.2, 39.0), (55.0, 40.4), (57.8, 43.0), (59.0, 47.0), (59.4, 52), (59.4, 60), (59.6, 70)])
        finish_long(c, m, (48, 24), 16, 0.0, c.above(40), BANDS_S, seed=111)
        back_hair(c, 76, seed=111)
    elif c.fac == 'N':
        m = c.shell(2.8, 1.8) | c.poly([(32.6, 46), (63.4, 46), (64.4, 58), (64.0, 72), (63.0, 82), (61.0, 86.4), (48, 87.6), (35.0, 86.4), (33.0, 82),
                                        (32.0, 72), (31.6, 58)])
        finish_long(c, m, (48, 30), 17, 0.0, c.above(52), 66.0, seed=112, taper=2.2)
    else:
        m = c.shell(2.8, 1.8) | c.poly([(47, 40), (60, 36), (65.0, 46), (65.4, 58), (64.8, 70), (63.6, 80), (62.0, 86.6), (57.0, 87.0), (54.2, 80),
                                        (53.0, 70), (51.8, 63), (49.4, 58)])
        m &= ~hole_w(c, [(35.6, 40.6), (39.4, 40.0), (42.4, 40.8), (44.8, 43.0), (46.2, 46.6), (47.2, 51.0), (48.4, 56.0), (50.2, 60.2), (51.8, 66), (52.6, 96)])
        finish_long(c, m, (54, 26), 18, -0.15, c.above(40), 66.0, seed=113)

# ---- 15 Ponytail: pulled back smooth to a tie at the back of the crown, the tail hanging to the shoulder blades
SWAY['ponytail'] = 52
PHASES['ponytail'] = (0, 1, 2)
@style
def st_ponytail(c):
    if c.fac == 'S': m = c.shell(1.8, 1.2) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
    elif c.fac == 'N': m = short_back(c, 1.8, 1.2, 11)
    else: m = c.shell(1.8, 1.2) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
    tie = (48, 40.4) if c.fac == 'N' else (61.6, 40.0) if c.side else None
    finish(c, m, tie or (48, 26), 15, 0.0, keep=c.above(80), ring=(0.66, 0.84), seed=121, lb=0.05)
    if c.fac == 'S':   # from the front only the tail's root shows over the crown, a step darker (it is behind the head)
        root = c.ell(48, 31.2, 4.0, 2.6) & ~c.shell(1.8, 1.2)
        add_locks(c, [root], 29, c.nell(48, 31, 5, 4, 0.7), R=1.6, mat='hair_d', name='hback', lb=0)
        return
    if c.fac == 'N':
        tail = c.poly([(44.6, 41.0), (51.4, 41.0), (53.2, 48), (53.0, 58), (52.2, 66), (50.4, 72.4), (48.4, 74.6), (46.0, 72.6), (44.2, 66),
                       (43.2, 58), (43.0, 48)])
        tl = locks_of(c, tail, (48, 34), 8, 0.0, seed=122)[0]
        tl = tips(c, tl, np.hypot(PX - 48, PY - 34 - c.hy), tail, c.above(66), 2.4, 1.6, 127)
        add_split(c, tl, 66.0, c.nell(48, 52, 6, 22, 0.8), R=2.2, lb=0.06, seed=123, z_hi=51.4)
        tie_m = c.ell(48, 41.4, 3.8, 1.4)
    else:
        tail = c.poly([(60.6, 39.0), (63.6, 38.6), (66.0, 43.0), (67.2, 50), (67.0, 58), (66.0, 66), (64.4, 72.4), (62.4, 74.0), (61.0, 70),
                       (61.2, 62), (61.4, 54), (60.4, 47), (59.6, 42)])
        tl = locks_of(c, tail, (58, 34), 9, -0.15, seed=124)[0]
        tl = tips(c, tl, np.hypot(PX - c.X(58), PY - 34 - c.hy), tail, c.above(66), 2.4, 1.6, 128)
        add_split(c, tl, 66.0, c.nell(62, 52, 6, 22, 0.8), R=2.2, lb=0.06, seed=125, z_hi=51.4)
        tie_m = c.ell(61.8, 40.6, 1.6, 2.6)
    add_locks(c, [tie_m], 51.8, c.nell(48, 40, 4, 3, 0.6), R=1.0, mat='hair_d', name='htie', lb=0, shift=-1)

# ---- 16 Pigtails: two low tails tied behind the ears, worn long over the front of the shoulders (an adult cut: low and loose)
SWAY['pigtails'] = 60
PHASES['pigtails'] = (0, 1, 2)
@style
def st_pigtails(c):
    if c.fac == 'S':
        m = c.shell(2.2, 1.6) & ~hole_s(c, [(31, 50), (34.2, 49.4), (35.6, 45.0), (37.6, 41.6), (40.6, 39.8), (44.4, 39.0), (47.6, 38.6), (48.4, 38.6),
                                            (51.6, 39.0), (55.4, 39.8), (58.4, 41.6), (60.4, 45.0), (61.8, 49.4), (65, 50)])
        finish(c, m, (48, 26), 13, 0.0, keep=c.above(80), seed=131)
        tails = []
        for sg in (-1, 1):
            X0 = lambda x: 48 + sg * (x - 48)
            tails.append(c.poly([(X0(35.4), 50.0), (X0(32.4), 50.6), (X0(30.8), 56), (X0(30.8), 64), (X0(31.8), 71), (X0(33.6), 75.6), (X0(35.6), 76.4),
                                 (X0(37.2), 72), (X0(37.8), 64), (X0(37.0), 56)]))
        tl = []
        for t in tails: tl += locks_of(c, t, (48, 40), 11, 0.0, seed=132)[0]
        add_split(c, tl, BANDS_S, c.nell(48, 60, 18, 18, 0.7), R=2.2, lb=0.06, seed=133)
        ties = c.ell(34.0, 51.0, 2.6, 1.3) | c.ell(62.0, 51.0, 2.6, 1.3)
        add_locks(c, [ties], 51.8, c.nell(48, 50, 16, 3, 0.6), R=1.0, mat='hair_d', name='htie', lb=0, shift=-1)
    elif c.fac == 'N':
        m = short_back(c, 2.2, 1.6, 12, nape=[(30, 51), (33.4, 55.2), (36.6, 57.4), (40.4, 58.4), (44, 59.2), (48, 59.6), (52, 59.2), (55.8, 58.4),
                                             (59.6, 57.4), (62.8, 55.2), (66, 51)])
        finish(c, m, (48, 34), 22, 0.0, keep=c.above(80), seed=134)
        for sg in (-1, 1):
            X0 = lambda x: 48 + sg * (x - 48)
            t = c.poly([(X0(37.6), 53.0), (X0(33.6), 53.6), (X0(32.4), 60), (X0(32.6), 68), (X0(33.8), 74.4), (X0(35.6), 76.0), (X0(37.6), 73.6),
                        (X0(38.6), 66), (X0(38.6), 58)])
            add_split(c, locks_of(c, t, (48, 40), 7, 0.0, seed=135 + sg)[0], 60, c.nell(48, 62, 18, 18, 0.7), R=2.2, lb=0.06, seed=136)
        ties = c.ell(35.6, 53.8, 2.6, 1.3) | c.ell(60.4, 53.8, 2.6, 1.3)
        add_locks(c, [ties], 51.8, c.nell(48, 53, 16, 3, 0.6), R=1.0, mat='hair_d', name='htie', lb=0, shift=-1)
    else:
        m = c.shell(2.2, 1.6) & ~hole_w(c, FRONT_W + [(46.2, 47.6), (47.6, 48.4), (48.4, 46.4), (50, 46.0), (53.2, 46.0), (54.4, 47.6), (55.0, 50.6),
                                                     (56.0, 54.4), (57.6, 57.0), (60, 58.6), (64, 59)])
        finish(c, m, (54, 30), 15, -0.2, keep=c.above(80), seed=137)
        t = c.poly([(55.6, 51.6), (59.8, 52.4), (60.6, 58), (60.0, 65), (58.6, 71), (56.6, 75.6), (54.6, 76.0), (54.0, 71), (54.6, 64), (55.0, 58)])
        add_split(c, locks_of(c, t, (57, 40), 11, 0.0, seed=138)[0], 66.0, c.nell(57, 60, 8, 18, 0.7), R=2.2, lb=0.06, seed=139, z_hi=51.2)
        add_locks(c, [c.ell(57.8, 52.8, 2.6, 1.3)], 51.8, c.nell(57, 52, 4, 3, 0.6), R=1.0, mat='hair_d', name='htie', lb=0, shift=-1)

# ---- 17 Bun: everything pulled back into a round bun at the back of the crown (lower and fuller than the top knot)
@style
def st_bun(c):
    if c.fac == 'S': m = c.shell(1.8, 1.2) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
    elif c.fac == 'N': m = short_back(c, 1.8, 1.2, 13)
    else: m = c.shell(1.8, 1.2) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
    kx, ky, krx, kry = {'S': (48, 31.0, 7.0, 4.6), 'N': (48, 40.6, 7.2, 6.4), 'W': (61.2, 39.4, 5.6, 6.6), 'E': (61.2, 39.4, 5.6, 6.6)}[c.fac]
    finish(c, m, (kx, ky), 16, 0.0, keep=c.above(80), ring=(0.66, 0.84), seed=141, lb=0.05)
    knot = c.ell(kx, ky, krx, kry)
    if c.fac == 'S':   # behind the head: only its top shows over the crown, a step darker
        add_locks(c, [knot & ~c.shell(1.8, 1.2)], 29, c.nell(kx, ky, krx + 1, kry + 1, 0.8), R=2.0, mat='hair_d', name='hback', lb=0)
        return
    wraps = locks_of(c, knot, (kx, ky), 90, 1.2, jit=0.12, seed=142, rscale=5.0)[0]
    add_locks(c, wraps, 51.6, c.nell(kx, ky, krx + 1, kry + 1, 0.9), R=2.2, name='hknot', lb=0.05, seed=143,
              band=shine(c, kx + 1.0, ky + 1.0, krx, kry, 0.45, 0.9, knot, ang=(-175, -80)))

# ---- 18 Space buns: two small twisted knots high on either side of the crown, short loose ends under them
@style
def st_spacebuns(c):
    if c.fac == 'S': m = c.shell(1.8, 1.2) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
    elif c.fac == 'N': m = short_back(c, 1.8, 1.2, 14)
    else: m = c.shell(1.8, 1.2) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
    finish(c, m, (48, 26), 16, 0.0, keep=c.above(80), ring=(0.66, 0.84), seed=151, lb=0.05)
    if c.side: K = [(51.6, 30.4, 4.4, 4.0, 51.6), (58.0, 32.6, 4.0, 3.8, 29)]
    else: K = [(39.2, 32.0, 4.4, 4.0, 51.6), (56.8, 32.0, 4.4, 4.0, 51.6)]
    for i, (kx, ky, rx, ry, z) in enumerate(K):
        knot = c.ell(kx, ky, rx, ry)
        if z < 50: knot &= ~c.shell(1.8, 1.2)
        wraps = locks_of(c, knot, (kx, ky), 120, 1.2, jit=0.1, seed=152 + i, rscale=4.0)[0]
        add_locks(c, wraps, z, c.nell(kx, ky, rx + 1, ry + 1, 0.9), R=1.8, name='hknot' if z > 50 else 'hback', lb=0.05, seed=153 + i,
                  mat='hair_s' if z > 50 else 'hair_d', band=shine(c, kx + 0.8, ky + 0.8, rx, ry, 0.45, 0.9, knot, ang=(-175, -80)) if z > 50 else None)

# ---- 19 Braids: a centre part and two long plaits, worn over the front of the shoulders (down the back from behind)
SWAY['braids'] = 70
PHASES['braids'] = (0, 1, 2)
def braid(c, x0, y0, y1, w=5.0, seed=0):
    """a plait: links 4 px tall, alternating leans, a deep crease between links (reads as a plait, not a band)"""
    links = []; y = y0; k = 0
    while y < y1:
        lean = 0.9 if k % 2 == 0 else -0.9
        links.append(c.poly([(x0 - w / 2 + lean, y), (x0 + w / 2 + lean, y), (x0 + w / 2 - lean * 0.4, y + 4.2), (x0 - w / 2 - lean * 0.4, y + 4.2)]))
        y += 3.6; k += 1; w *= 0.97
    return links
@style
def st_braids(c):
    if c.fac == 'S':
        m = c.shell(2.2, 1.6) & ~hole_s(c, [(31, 52), (34.4, 51.4), (35.6, 46.0), (37.6, 42.0), (40.8, 39.8), (44.8, 38.8), (47.6, 38.2), (48.4, 38.2),
                                            (51.2, 38.8), (55.2, 39.8), (58.4, 42.0), (60.4, 46.0), (61.6, 51.4), (65, 52)])
        finish(c, m, (48, 24), 12, 0.0, keep=c.above(80), seed=161)
        links = braid(c, 34.8, 50.0, 80.0, seed=1) + braid(c, 61.2, 50.0, 80.0, seed=2)
        ends = c.poly([(33.0, 80.6), (36.6, 80.6), (36.0, 84.0), (34.8, 85.0), (33.6, 84.0)]) | c.poly([(59.4, 80.6), (63.0, 80.6), (62.4, 84.0), (61.2, 85.0), (60.0, 84.0)])
    elif c.fac == 'N':
        m = c.shell(2.2, 1.6) | c.poly([(37.4, 52), (42.6, 57), (42.6, 60), (37.0, 58)]) | c.poly(mirror_pts([(37.4, 52), (42.6, 57), (42.6, 60), (37.0, 58)]))
        m &= ~hole_s(c, NAPE[:5] + [(44, 60.6), (48, 59.4), (52, 60.6)] + NAPE[6:])
        finish(c, m, (48, 32), 16, 0.0, keep=c.above(80), seed=162)
        links = braid(c, 42.2, 58.0, 82.0, seed=3) + braid(c, 53.8, 58.0, 82.0, seed=4)
        ends = c.poly([(40.4, 82.6), (44.0, 82.6), (43.4, 86.0), (42.2, 87.0), (41.0, 86.0)]) | c.poly([(52.0, 82.6), (55.6, 82.6), (55.0, 86.0), (53.8, 87.0), (52.6, 86.0)])
    else:
        m = c.shell(2.2, 1.6) & ~hole_w(c, FRONT_W + [(46.2, 47.6), (47.6, 48.4), (48.4, 46.4), (50, 46.0), (53.2, 46.0), (54.4, 47.6), (55.0, 50.6),
                                                     (56.0, 54.4), (57.6, 57.0), (60, 58.6), (64, 59)])
        finish(c, m, (54, 28), 15, -0.2, keep=c.above(80), seed=163)
        links = braid(c, 52.8, 50.0, 80.0, seed=5)
        ends = c.poly([(51.0, 80.6), (54.6, 80.6), (54.0, 84.0), (52.8, 85.0), (51.6, 84.0)])
    nrm_glob = c.nell(48, 66, 22, 22, 0.6)
    bands = BANDS_S if c.fac == 'S' else 66.0
    add_split(c, links, bands, nrm_glob, R=1.6, lb=0.0, seed=164, z_hi=51.2, bias=0.12)
    add_split(c, [ends], bands, nrm_glob, R=1.6, lb=0.0, seed=165, z_hi=51.2)
    ties = union([c.ell(*(p + (2.4, 1.2))) for p in ([(34.8, 80.6), (61.2, 80.6)] if c.fac == 'S' else [(42.2, 82.6), (53.8, 82.6)] if c.fac == 'N' else [(52.8, 80.6)])])
    add_split(c, [ties], bands, nrm_glob, R=1.0, lb=0.0, seed=166, z_hi=51.3, mat='hair_d')

# ---- 20 Pixie: close-clipped sides and nape (ears clear, the neck long), the top left long and swept from a part on the left
#       across the brow to the right temple, its ends kept off the brows
@style
def st_pixie(c):
    if c.fac == 'S':
        m = (c.shell(1.0, 0.6) | c.shell(3.2, 0.6) & c.above(42)) & c.above(47) & ~c.ears
        m &= ~hole_s(c, [(31, 46.4), (34.6, 45.6), (35.6, 43.6), (37.0, 42.2), (39.6, 41.4), (42.4, 41.8), (45.0, 40.6), (47.6, 41.2), (50.2, 39.6),
                         (52.8, 39.0), (55.4, 38.6), (58.2, 40.2), (60.2, 43.0), (61.4, 45.6), (65, 46.4)])
        top = m & (c.above(41.0) | c.poly([(35, 37), (54, 37), (54, 43.6), (35, 43.6)]))
        mm = finish(c, top, (60, 24), 18, -0.45, keep=c.above(38), taper=3.0, tjit=2.2, seed=171, lb=0.05, ring=(0.64, 0.88))
    elif c.fac == 'N':
        m = short_back(c, 3.0, 0.6, 15, nape=[(30, 47), (34, 51.6), (38, 54.6), (42.6, 56.2), (45.4, 55.6), (48, 57.4), (50.6, 55.6), (53.4, 56.2),
                                             (58, 54.6), (62, 51.6), (66, 47)])
        mm = finish(c, m & c.above(46), (50, 36), 24, 0.25, keep=c.above(42), taper=2.0, seed=172, lb=0.05, ring=(0.64, 0.88))
    else:
        m = (c.shell(1.0, 0.6) | c.shell(3.2, 0.6) & c.above(42) | c.ell(38.6, 38.4, 3.4, 2.4)) & ~c.ears
        m &= ~hole_w(c, [(33.6, 41.0), (36.6, 42.0), (39.6, 41.0), (42.4, 41.6), (44.6, 43.0), (45.6, 44.8), (46.2, 47.0), (47.4, 47.0), (48.0, 45.4),
                         (50, 45.0), (53.2, 45.0), (54.6, 46.4), (55.0, 49.0), (55.4, 52.6), (56.6, 54.6), (59.4, 55.8), (64, 56)])
        mm = finish(c, m & (c.above(43) | c.poly([(28, 30), (45, 30), (45, 44), (28, 44)])), (58, 30), 19, -0.35, keep=c.above(36), taper=3.0,
                    tjit=2.2, seed=173, lb=0.05, ring=(0.64, 0.88))
    split_fade(c, m, mm, 9)

# ---------------------------------------------------------------- the anti-flicker check (STANDARD 6)
def check(styles, bodies=('m', 'f')):
    """per style, body and sheet: the hair of every frame against the one block pasted on that frame's face, counted only where
    the frame has no body part in front (expect 0; swinging styles move only their band below SWAY, and only in the walk and
    run), and the lone pixels the layer puts into the frame composed on the body (no same-colour 8-neighbour)"""
    for st in styles:
        for b in bodies:
            sfx = '_f' if b == 'f' else ''
            sprites = {(fac, 0): sprite(st, b, fac) for fac in 'SWNE'}
            base = sheet_info(b, 'pl_base', 0); hoe = sheet_info(b, 'pl_base_hoe', 12)
            plain = {k: v for k, v in base.items() if not 12 <= k[0] <= 15}; plain.update(hoe)
            res = []
            bimg = {'': np.array(Image.open(os.path.join(HDD, 'pl_base' + sfx + '.png')).convert('RGBA'))}
            for t in TOOLS + ['hoe']: bimg['_' + t] = np.array(Image.open(os.path.join(HDD, f'pl_base_{t}{sfx}.png')).convert('RGBA'))
            for nm, src, row0, inf in [('', 'pl_base', 0, plain)] + [('_' + t, 'pl_base_' + t, 12, sheet_info(b, 'pl_base_' + t, 12)) for t in TOOLS]:
                a = np.array(Image.open(os.path.join(OUTD, f'pl_hair_{st}{nm}{sfx}.png')).convert('RGBA'))
                drift = 0; sway = 0; lone = 0
                for (R, cc), fi in inf.items():
                    fr = a[(R - row0) * H:(R - row0 + 1) * H, cc * W:(cc + 1) * W]
                    ref = paste(sprites[(fi['fac'], 0)], fi)
                    d = (fr != ref).any(-1)
                    if phase_of(R, cc, inf) and st in SWAY:
                        y0 = int(SWAY[st] + G.HEAD_UP[b] + fi['dy']) - 1
                        sway += int(d[y0:].sum()); d[y0:] = False
                    drift += int(d.sum())
                    bs = bimg['_hoe' if (nm == '' and 12 <= R <= 15) else nm]; br = R - (12 if (nm or 12 <= R <= 15) else 0)
                    comp = bs[br * H:(br + 1) * H, cc * W:(cc + 1) * W].copy(); hq = fr[..., 3] > 0; comp[hq] = fr[hq]
                    q = comp[..., 3] > 0; key = comp[..., 0].astype(int) << 16 | comp[..., 1].astype(int) << 8 | comp[..., 2]
                    pk = np.pad(key, 1, constant_values=-1); pq = np.pad(q, 1)
                    same = np.zeros_like(q)
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            if dx or dy: same |= pq[1 + dy:1 + dy + H, 1 + dx:1 + dx + W] & (pk[1 + dy:1 + dy + H, 1 + dx:1 + dx + W] == key)
                    lone += int((hq & ~same).sum())   # lone pixels the hair layer puts in the composed frame
                res.append(f'{nm or "plain"}: drift {drift}' + (f' (sway band {sway})' if sway else '') + f', lone px {lone}')
            print(f'{st:10s} {b}  ' + ';  '.join(res))

# ---------------------------------------------------------------- outputs
def main(args):
    if args and args[0] == 'install':
        for st in args[1].split(','):
            for sfx in ('', '_f'):
                for t in [''] + ['_' + x for x in TOOLS]:
                    n = f'pl_hair_{st}{t}{sfx}.png'
                    shutil.copy(os.path.join(OUTD, n), os.path.join(HDD, n))
            print('installed', st)
        return
    if args[0] == 'check':
        check(list(STYLES) if args[1] == 'all' else args[1].split(','), [a for a in args[2:] if a in ('f', 'm')] or ('m', 'f')); return
    styles = list(STYLES) if args[0] == 'all' else args[0].split(',')
    bodies = [a for a in args[1:] if a in ('f', 'm')] or ['m', 'f']
    for st in styles:
        for b in bodies:
            make(st, b); print('wrote', st, b)

if __name__ == '__main__':
    main(sys.argv[1:])
