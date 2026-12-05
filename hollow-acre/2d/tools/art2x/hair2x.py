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
RAMPS['hair_s'] = [_o[3], _f[1], _f[2], _f[3], _f[4], _f[4]]
RAMPS['hair_d'] = [_o[3], _f[0], _f[1], _f[2], _f[3], _f[3]]     # the same hair a step down (under-layers, shaved sides)
for k in ('hair_s', 'hair_d'):
    if k not in MAT_ID: MAT_ID[k] = len(MAT_NAME); MAT_NAME.append(k)
CAP['hair_s'] = 4; CAP['hair_d'] = 4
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
        bj = bias + (rng.choice([-1.0, 0.0, 0.6]) * lb if lb else 0.0)
        p = Part(name, m, mat, nrm, z + i * 0.001, contour=1, mincl=4, pattern=(np.where(m, band, 0) if band is not None else None), bias=bj, shift=shift)
        p.nocontour = HAIR_NAMES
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

def fade_strokes(c, mask, seed=5, every=3, ln=(3, 4)):
    """short faded hair: uneven vertical strokes a step darker, locked to the head (never noise)"""
    lx = np.floor(PX).astype(int); ly = np.floor(PY - c.hy).astype(int)
    ph = (lx * 7 + seed) % 5; L = ln[0] + (lx * 3 + seed) % (ln[1] - ln[0] + 1)
    st = ((lx % every) == (seed % every)) & (((ly + ph) % (L + 3)) < L)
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
    diff = (A != B).any(-1) & (B[..., 3] > 0)
    spr = np.where(diff[..., None], B, 0).astype(np.uint8)
    return dict(rgba=spr, z=np.where(diff, z, -1e9), kind=np.where(diff, kind, -1), skull=c.skull)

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
    return out

def phase_of(R, c):
    return 0   # sway phases come with the long styles

def build_sheet(style, body, src, row0, sprites, infos):
    nrows = 29 if row0 == 0 else 4
    sh = np.zeros((nrows * 128, 9 * 96, 4), np.uint8)
    for (R, c), inf in sorted(infos.items()):
        sp = sprites[(inf['fac'], phase_of(R, c))]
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

NAPE = [(30, 51), (33.4, 55.2), (36.6, 58.4), (40.4, 60.6), (44, 61.8), (48, 62.2), (52, 61.8), (55.8, 60.6), (59.6, 58.4), (62.8, 55.2), (66, 51)]
NAPE_W = [(53.2, 45.0), (54.6, 46.4), (55.4, 50), (56.2, 54), (57.4, 57.4), (59.0, 59.8), (61.0, 61.2), (64, 61.6)]   # behind the ear, down the nape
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

# ---- 1 Swept (the default): the top grown longer and swept from a part on the right across the brow; ears half covered
@style
def st_short(c):
    if c.fac == 'S':
        m = c.shell(3.0, 1.6) & c.above(48.6)
        m &= ~hole_s(c, [(31, 48.6), (34.6, 47.4), (35.6, 44.2), (37.2, 41.4), (40, 40.0), (44, 39.8), (48, 40.2), (51.6, 40.8), (54.6, 41.8),
                         (57, 43.0), (58.8, 44.4), (60.4, 46.4), (61.6, 48.4), (65, 48.6)])
        finish(c, m, (38, 24), 13, 0.35, keep=c.above(37), seed=4)
    elif c.fac == 'N':
        finish(c, short_back(c, 3.0, 1.6, 2, ears=False), (50, 36), 22, 0.25, keep=c.above(50), seed=2)
    else:
        m = c.shell(3.0, 1.6)
        m &= ~hole_w(c, [(35.4, 39.8), (39.6, 40.0), (42.4, 40.8), (44.6, 42.6), (45.6, 45.2), (46.2, 48.8), (47.6, 49.0), (48.2, 46.8),
                         (49.6, 46.2), (53.0, 46.0), (54.6, 47.4), (55.2, 50.6), (55.8, 54.4), (57.0, 57.6), (58.8, 59.8), (61.0, 61.0), (64, 61.6)])
        finish(c, m, (56, 30), 15, -0.3, keep=c.above(36), seed=5)

# ---- 2 Short & neat: a close crop, a straight high hairline with a short textured front, tapered sides, ears clear
@style
def st_crop(c):
    if c.fac == 'S':
        m = c.shell(1.9, 1.0) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
        mm = finish(c, m & (c.above(41.6) | c.poly([(38, 37), (58, 37), (58, 41.6), (38, 41.6)])), (48, 30), 20, 0.0, keep=c.above(37.4),
                    taper=1.2, tjit=0.8, seed=3)
    elif c.fac == 'N':
        m = short_back(c, 1.9, 1.0, 4)
        mm = finish(c, m & c.above(50), (49, 38), 26, 0.15, keep=c.above(45), taper=1.0, tjit=0.6, seed=6)
    else:
        m = c.shell(1.9, 1.0) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
        mm = finish(c, m & (c.above(42) | c.poly([(30, 30), (44, 30), (44, 43), (30, 43)])), (56, 31), 17, -0.2, keep=c.above(35),
                    taper=1.2, tjit=0.8, seed=8)
    split_fade(c, m, mm, 2)

# ---- 3 Side part: a hard part on the left, the top combed over to the right with a lift at the front; short sides, ears clear
@style
def st_sidepart(c):
    if c.fac == 'S':
        m = (c.shell(2.6, 1.2) | c.ell(42.0, 35.6, 7.4, 4.2) & c.below(30.2)) & c.above(46.6) & ~c.ears
        m &= ~hole_s(c, [(31, 46.0), (34.6, 45.4), (35.8, 42.8), (37.4, 40.2), (40.0, 38.8), (44, 38.2), (48, 38.2), (51.6, 38.6),
                         (54.4, 38.6), (55.6, 38.0), (57.6, 39.6), (59.8, 42.4), (61.2, 45.2), (65, 46.0)])
        part = c.cap((55.2, 38.8), (53.6, 33.8), 0.6) & c.skull
        big = m & ~part & (PX < c.X(54.6)); small = m & ~part & ~big
        mm = finish(c, big, (60, 26), 14, 0.45, keep=c.above(36), taper=1.6, seed=11)
        mm |= finish(c, small, (52, 28), 30, -0.2, keep=c.above(36), taper=1.0, seed=12, ring=None)
        split_fade(c, m & ~part, mm, 3)
    elif c.fac == 'N':
        m = short_back(c, 2.8, 1.2, 5)
        mm = finish(c, m & c.above(53), (45, 35), 20, -0.25, keep=c.above(48), taper=1.4, tjit=1.0, seed=13)
        split_fade(c, m, mm, 5)
    else:
        m = (c.shell(2.6, 1.2) | c.ell(41.4, 36.0, 3.6, 2.8)) & ~c.ears & ~hole_w(c, [(35.6, 38.2)] + FRONT_W[1:] + EAR_W + NAPE_W)
        top = m & (c.above(44) | c.poly([(30, 30), (45, 30), (45, 45), (30, 45)]))
        if c.fac == 'W':   # the part is on the left: seen only when the left side faces the camera, the top combed over, the rest down
            over = top & c.poly([(30, 20), (70, 20), (70, 34.0), (53.6, 34.2), (42.0, 36.6), (30, 37.4)])
            mm = finish(c, over, (60, 42), 16, 0.3, keep=c.above(40), taper=1.2, seed=14)
            mm |= finish(c, top & ~over, (47, 31), 15, -0.3, keep=c.above(37.6), taper=1.4, seed=15, ring=None)
        else:
            mm = finish(c, top, (52, 26), 14, -0.4, keep=c.above(36), taper=1.4, seed=16)
        split_fade(c, m, mm, 6)

# ---- 4 Fringe: a choppy fringe to just above the brows, the sides to the jaw over the ears, the back to the collar
@style
def st_bangs(c):
    if c.fac == 'S':
        m = (c.shell(3.0, 2.0) | c.ell(48, 47, 15.4, 15.0)) & c.above(61.6)
        m &= ~hole_s(c, [(31, 61.6), (33.6, 61.0), (34.6, 55.0), (35.2, 49.4), (36.2, 46.0), (38.2, 43.6), (41.0, 43.8), (43.6, 43.0),
                         (46.2, 43.8), (48.8, 42.8), (51.4, 43.6), (54.0, 43.0), (56.6, 43.8), (58.8, 43.4), (60.6, 46.0), (61.4, 49.4),
                         (62.0, 55.0), (62.8, 61.0), (65, 61.6)])
        finish(c, m, (48, 25), 12, 0.0, keep=c.above(39), taper=2.6, tjit=1.6, seed=21)
        bk = c.ell(48, 52, 15.2, 13.0) & c.above(65.0)
        add_locks(c, locks_of(c, bk, (48, 30), 9, 0.0, seed=22)[0], 29, c.nell(48, 54, 14, 13, 0.6), R=2.0, mat='hair_d', name='hback', lb=0.05)
    elif c.fac == 'N':
        m = (c.shell(3.0, 2.0) | c.ell(48, 48.6, 15.4, 17.0)) & c.above(65.6)
        finish(c, m, (49, 33), 13, 0.1, keep=c.above(52), taper=2.6, tjit=1.8, seed=23)
    else:
        m = (c.shell(3.0, 2.0) | c.ell(54.6, 48.6, 10.6, 17.0)) & c.above(65.4)
        m &= ~hole_w(c, [(34.2, 43.4), (37.6, 43.8), (40.2, 43.0), (42.2, 44.2), (43.4, 47.6), (44.2, 52.4), (45.2, 57.0), (46.8, 60.4),
                         (48.6, 62.6), (50.2, 66)])
        finish(c, m, (55, 28), 13, -0.15, keep=c.above(38), taper=2.6, tjit=1.6, seed=24)

# ---- 5 Shaggy: layered and messy, volume at the crown, a long uneven fringe, flicked ends past the jaw and on the collar
@style
def st_shaggy(c):
    if c.fac == 'S':
        m = (c.shell(3.8, 2.6) | c.ell(48, 47.6, 17.6, 16.6)) & c.above(64.0)
        m &= ~hole_s(c, [(30, 64.0), (32.8, 63.0), (33.8, 56.0), (34.6, 50.0), (35.8, 46.2), (37.8, 43.2), (40.4, 44.6), (42.6, 42.4),
                         (45.0, 43.4), (47.2, 41.8), (49.6, 43.0), (52.4, 41.6), (55.0, 43.8), (57.4, 42.6), (59.6, 44.6), (61.2, 48.0),
                         (62.0, 54.0), (63.2, 63.0), (66, 64.0)])
        add_locks(c, locks_of(c, m, (48, 26), 20, 0.1, seed=31)[0], 50.5, glob_n(c), R=2.2, mat='hair_d', name='hside', lb=0.05)
        finish(c, m & c.above(61.0), (47, 26), 11, -0.15, keep=c.above(38), taper=3.4, tjit=2.6, seed=32)
        bk = c.ell(48, 53, 15.6, 13.4) & c.above(66.8)
        add_locks(c, locks_of(c, bk, (48, 30), 9, 0.0, seed=33)[0], 29, c.nell(48, 54, 14, 13, 0.6), R=2.0, mat='hair_d', name='hback', lb=0.05)
    elif c.fac == 'N':
        m = (c.shell(3.8, 2.6) | c.ell(48, 49.4, 16.8, 18.4)) & c.above(67.6)
        add_locks(c, locks_of(c, m, (49, 33), 20, 0.1, seed=34)[0], 50.5, glob_n(c), R=2.2, mat='hair_d', name='hside', lb=0.05)
        finish(c, m & c.above(64.6), (49, 33), 11, 0.2, keep=c.above(50), taper=3.4, tjit=2.6, seed=35)
    else:
        m = (c.shell(3.8, 2.6) | c.ell(55.0, 49.4, 11.6, 18.2)) & c.above(67.6)
        m &= ~hole_w(c, [(33.4, 43.2), (36.6, 44.6), (39.0, 42.6), (41.6, 43.8), (43.2, 47.0), (43.8, 52.4), (44.6, 57.4), (46.0, 61.6),
                         (47.6, 64.2), (49.6, 68)])
        add_locks(c, locks_of(c, m, (55, 28), 20, -0.1, seed=36)[0], 50.5, glob_n(c), R=2.2, mat='hair_d', name='hside', lb=0.05)
        finish(c, m & c.above(64.6), (55, 28), 11, -0.25, keep=c.above(37), taper=3.4, tjit=2.6, seed=37)

# ---- 6 Spiky: short sides, the top worked up into chunky clumps that stand out from the crown and lean forward at the front
#   (base point 0, base point 1, tip): the bases overlap so the notches stay shallow (deep notches read as a crown)
SPIKES = {'S': [((36.0, 42.4), (43.0, 36.0), (33.6, 35.2)), ((39.8, 37.6), (47.4, 33.8), (40.6, 28.4)), ((44.6, 34.4), (52.0, 34.2), (47.8, 25.6)),
                ((48.8, 34.0), (56.4, 37.4), (55.6, 27.6)), ((53.2, 36.2), (60.2, 42.4), (62.4, 34.4))],
          'N': [((36.0, 42.4), (43.0, 36.0), (33.8, 35.6)), ((39.8, 37.6), (47.4, 33.8), (41.0, 28.8)), ((44.6, 34.4), (52.0, 34.2), (48.4, 26.2)),
                ((48.8, 34.0), (56.4, 37.4), (55.4, 28.2)), ((53.2, 36.2), (60.2, 42.4), (62.2, 34.8))],
          'W': [((37.0, 41.0), (43.0, 35.4), (32.6, 31.8)), ((40.8, 36.4), (48.0, 33.0), (38.6, 26.0)), ((45.4, 33.4), (53.0, 33.6), (46.0, 24.4)),
                ((50.6, 33.2), (58.0, 36.4), (54.4, 25.6)), ((55.6, 35.0), (61.6, 41.0), (61.6, 29.0)), ((59.6, 39.0), (63.4, 46.4), (66.6, 37.0))]}
@style
def st_spiky(c):
    if c.fac == 'S': m = c.shell(1.8, 1.0) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
    elif c.fac == 'N': m = short_back(c, 1.8, 1.0, 7)
    else: m = c.shell(1.8, 1.0) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
    sp = SPIKES['W' if c.side else c.fac]
    lk = []
    for b0, b1, t in sp:
        dx, dy = b1[0] - b0[0], b1[1] - b0[1]
        q = c.poly([(b0[0], b0[1] + 3.0), b0, t, (t[0] + dx * 0.22, t[1] + 1.4 + dy * 0.1), b1, (b1[0], b1[1] + 3.0)])
        lk.append(q)
    lk = [q & ~union(lk[i + 1:]) | q for i, q in enumerate(lk)]
    top = m & (c.above(40) if not c.side else (c.above(41) | c.poly([(30, 30), (44, 30), (44, 43), (30, 43)])))
    mm = finish(c, top, (48 if not c.side else 54, 40), 24, 0.0, keep=c.above(36), taper=1.2, ring=None, seed=41, z=50.9)
    split_fade(c, m, mm | union(lk), 7)
    cx, cy = SHINE_C[c.fac]
    add_locks(c, lk, 51.2, glob_n(c, 0.6), R=2.2, band=shine(c, cx, cy - 3, 14, 14, 0.66, 0.9, union(lk)), lb=0.08, seed=43)

# ---- 7 Buzzed: a clipper cut, one short dark layer of hair over the whole scalp, a soft hairline, ears clear
@style
def st_buzz(c):
    if c.fac == 'S':
        m = c.shell(1.0, 0.7) & c.above(47) & ~c.ears & ~hole_s(c, [(31, 46.6), (34.6, 45.8), (35.8, 43.0), (37.4, 40.8), (39.8, 40.0),
                         (42.0, 40.4), (44.4, 39.4), (48, 39.0), (51.6, 39.4), (54.0, 40.4), (56.2, 40.0), (58.6, 40.8), (60.2, 43.0), (61.4, 45.8), (65, 46.6)])
    elif c.fac == 'N':
        m = short_back(c, 1.0, 0.7, 8, nape=[(30, 50), (34, 55.2), (38, 58.4), (42.4, 60.2), (45.6, 59.8), (48, 61.0), (50.4, 59.8),
                                             (53.6, 60.2), (58, 58.4), (62, 55.2), (66, 50)])
    else:
        m = c.shell(1.0, 0.7) & ~c.ears & ~hole_w(c, [(36.0, 39.6), (39.4, 40.0), (42.0, 40.6), (44.4, 42.0), (45.6, 44.6), (46.0, 46.8),
                         (47.4, 46.8), (48.0, 45.4)] + NAPE_W[:1] + NAPE_W)
    cx, cy = SHINE_C[c.fac]
    pat = fade_strokes(c, m, seed=3, every=3) + shine(c, cx, cy, 15, 15, 0.70, 0.86, m)
    p = Part('hair', m, 'hair_d', n_dome(m, R=2.2, f=0.9) + glob_n(c), 51, contour=1, mincl=4, pattern=pat)
    p.nocontour = HAIR_NAMES; c.parts.append(p)

# ---- 8 Mohawk: the sides clipped to a dark shadow of hair, one tall crest from the brow to the nape, its locks leaning forward
def _fin_w():
    """the crest side on, facing left: one ridge standing tall from the brow to the crown and down the back of the head; shallow
    notches (about 1.6 px), each lock's tip over its front edge with the slope behind it, the brow lock tallest"""
    tips = [(36.0, 24.4), (40.6, 25.2), (45.2, 25.8), (49.8, 26.6), (54.4, 27.8), (58.6, 29.6), (62.2, 32.4), (64.8, 36.2)]
    top = []
    for x, y in tips: top += [(x, y), (x + 3.8, y + 2.4)]
    return top + [(66.8, 42.0), (67.0, 48.0), (65.8, 54.0), (62.8, 59.4), (60.4, 58.8), (62.0, 52.0), (62.2, 46.0), (60.6, 40.4),
                  (56.6, 36.2), (51.0, 34.2), (46.0, 34.4), (42.0, 36.4), (39.8, 39.0), (38.6, 39.4), (37.8, 34.6), (36.8, 29.4)]
FIN_W = _fin_w()
@style
def st_mohawk(c):
    if c.fac == 'S': sh = c.shell(0.7, 0.5) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
    elif c.fac == 'N': sh = short_back(c, 0.7, 0.5, 9, nape=[(30, 50), (34, 55.2), (38, 58.2), (43, 59.6), (48, 60.0), (53, 59.6), (58, 58.2), (62, 55.2), (66, 50)])
    else: sh = c.shell(0.7, 0.5) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
    if not c.side:
        # end on: one column, the brow lock tallest, a softly notched top
        col = c.poly([(43.6, 41), (43.4, 33), (43.6, 28.4), (44.2, 25.8), (45.4, 24.2), (47.0, 23.6), (48.2, 24.2), (49.4, 23.4), (51.0, 24.0),
                      (52.0, 25.6), (52.6, 28.4), (52.8, 33), (52.6, 41)])
        if c.fac == 'N': col |= c.poly([(44.2, 38), (52.0, 38), (52.4, 50), (51.6, 58.8), (48, 60.0), (44.6, 58.8), (43.8, 50)])
        else: col &= ~hole_s(c, [(30, 41.0), (43, 41.0), (45, 39.8), (48, 39.2), (51, 39.8), (53, 41.0), (66, 41.0)])
        lx = PX - c.X(48)
        lk = [col & (lx < -1.6), col & (lx >= -1.6) & (lx < 1.8), col & (lx >= 1.8)]
        glob = c.nell(48, 36, 7.5, 16, 0.9)
    else:
        col = c.poly(FIN_W)
        sx = (PX if not c.mir else W - PX) - 0.42 * (PY - 30 - c.hy)   # seams slant back from each notch
        edges = [x - 0.42 * (y - 30) for x, y in FIN_W[1:15:2]] + [99]
        k = np.searchsorted(np.array(edges), sx)
        lk = [col & (k == i) for i in range(len(edges))]
        glob = c.nell(48, 36, 15, 13, 0.85)
    sh &= ~col
    p = Part('hshave', sh, 'hair_d', n_dome(sh, R=2.0, f=0.9) + glob_n(c), 50.6, contour=1, mincl=4, shift=-1,
             pattern=fade_strokes(c, sh, seed=6, every=3))
    p.nocontour = HAIR_NAMES; c.parts.append(p)
    lk = [q for q in lk if q.sum() >= 4]
    cx = 47 if not c.side else 49
    add_locks(c, lk, 51.2, glob, R=2.4, band=shine(c, cx, 37, 9 if not c.side else 14, 14, 0.55, 0.9, col), lb=0.06, seed=51, name='hcrest', bias=0.08)

# ---- 9 Top knot: everything pulled up smooth into a knot on the crown, a wrap at its base, ears clear
@style
def st_topknot(c):
    if c.fac == 'S': m = c.shell(1.6, 1.0) & c.above(47) & ~c.ears & ~hole_s(c, FRONT_S)
    elif c.fac == 'N': m = short_back(c, 1.6, 1.0, 10)
    else: m = c.shell(1.6, 1.0) & ~c.ears & ~hole_w(c, FRONT_W + EAR_W + NAPE_W)
    kx, ky, krx, kry = (48.4, 28.4, 5.8, 4.8) if not c.side else (54.6, 28.8, 5.2, 5.0)
    finish(c, m, (kx, ky + 2), 16, 0.0, keep=c.above(80), ring=(0.66, 0.84), seed=61, lb=0.05)
    knot = c.ell(kx, ky, krx, kry)
    wraps = locks_of(c, knot, (kx, ky), 120, 1.1, jit=0.1, seed=62, rscale=5.0)[0]
    add_locks(c, wraps, 51.6, c.nell(kx, ky, krx + 1, kry + 1, 0.9), R=2.0, name='hknot', lb=0.05, seed=63,
              band=shine(c, kx + 1.0, ky + 1.0, krx, kry, 0.45, 0.9, knot, ang=(-175, -80)))
    tie = c.ell(kx, ky + kry - 0.2, krx * 0.72, 1.3) & ~knot & c.above(ky + kry + 2) | (c.ell(kx, ky + kry, krx * 0.7, 1.2) & knot & c.below(ky + kry - 0.8))
    add_locks(c, [tie], 51.7, c.nell(kx, ky + kry, krx, 2.0, 0.6), R=1.0, mat='hair_d', name='htie', lb=0, shift=-1)

# ---- 10 Curly: tight curls in clusters, full at the crown, covering the ears to the jaw, a curled fringe; the outline is the curls'
def _ring(cx, cy, rx, ry, a0, a1, n):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]
@style
def st_curly(c):
    if c.fac in ('S', 'N'):
        cen = _ring(48, 46.6, 14.2, 15.0, 160, 380, 11) + _ring(48, 45, 7.6, 8.6, 200, 340, 5) + [(48, 38)]
        if c.fac == 'S':
            cen += [(40.0, 43.2), (45.4, 42.4), (50.8, 42.4), (56.2, 43.2), (34.2, 52.0), (61.8, 52.0), (35.2, 58.0), (60.8, 58.0)]
            face = hole_s(c, [(34, 64), (37.0, 60.4), (36.6, 55.0), (36.4, 50.0), (37.0, 47.0), (38.6, 45.6), (42.0, 45.0), (48, 44.8),
                              (54, 45.0), (57.4, 45.6), (59.0, 47.0), (59.6, 50.0), (59.4, 55.0), (59.0, 60.4), (62, 64)])
        else:
            cen += [(38, 56), (43.4, 58.6), (48, 59.4), (52.6, 58.6), (58, 56), (41, 51), (48, 52), (55, 51), (34.6, 59.0), (61.4, 59.0)]
            face = c.below(62.6)
    else:
        cen = _ring(50, 46.6, 14.4, 15.0, 175, 420, 12) + _ring(51.4, 45, 7.6, 8.4, 200, 360, 5) + [(52, 52), (56, 55.6), (58.6, 59.4)]
        cen += [(37.6, 42.0), (40.6, 39.6), (52.6, 60.0), (56.6, 61.6)]
        face = hole_w(c, [(33.0, 44.2), (36.6, 45.0), (40.2, 44.4), (42.6, 46.2), (44.0, 49.4), (45.0, 54.0), (46.6, 59.0), (48.6, 62.0), (50.0, 66)])
    lk = [q & ~face for q in curls(c, cen, 3.9, np.ones((H, W), bool), seed=71)]
    lk = [q for q in lk if q.sum() >= 5]
    mm = union(lk)
    fill = (mm | c.shell(3.0, 2.0) & ~face) & ~(c.below(63) if c.fac != 'N' else c.below(63.4))
    add_locks(c, [fill], 50.4, glob_n(c), R=1.6, mat='hair_d', name='hside', lb=0)
    add_locks(c, lk, 51, glob_n(c, 0.6), R=3.2, wdome=1.0, lb=0.06, seed=72)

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
    styles = list(STYLES) if args[0] == 'all' else args[0].split(',')
    bodies = [a for a in args[1:] if a in ('f', 'm')] or ['m', 'f']
    for st in styles:
        for b in bodies:
            make(st, b); print('wrote', st, b)

if __name__ == '__main__':
    main(sys.argv[1:])
