"""P1 step 5: the character maker's hairstyles in style 2 (src/custom.js LOOK_OPTS.style; wardrobe378.js makes each the layer
pl_hair_<id>), drawn on the style-2 heads with round 1's lock machinery (style2x.HC, hmass; hair2x's locks, tips and strokes).
Each style is a function of a frame (style2x draws it on that frame's head; hair2v.py renders it once per body, facing and pitch
and pastes it on every frame). Coordinates are the head's design space: front and back the face's middle at x 48, side on W's
(the face to the left, E mirrors it), the crown at y 36, the brows at about 49, the eyes 52-55, the jaw corner about 66.

The rules (STANDARD 6, LESSONS hair): each style its own silhouette at 1x in every facing, with its own back; the forehead shows
above the brows (a fringe ends 2-3 px over them, its lower edge uneven: no bowl cuts); side locks end behind the jaw corner;
clipped or shaved hair is short dark hair in uneven vertical runs, never skin; the shine is one broad band on the crown's upper
left (its own key); nothing stamped: each style draws its own lock shapes."""
import math
import numpy as np
import style2x as S
import hair2x as HX
from player2x import H, W, PX, PY, Part, poly_mask, n_dome

MAT = 's2_hairm'   # (the sample's colour; hair2v.py draws the layers in the hair slot's key set (b))
hmass, band_of, hole_front, hole_side = S.hmass, S.band_of, S.hole_front, S.hole_side

class HC(S.HC):
    """style2x's hair context, its shell measured in the head's own rows: when the head tips, the thick crown stays the crown and
    the brow keeps its thin layer (in the screen's rows the tipped brow took the crown's thickness and stood out like a cap's brim:
    b1 critic, the pixie on the axe hit)"""
    def shell(s, top, side, y_side=54.0, ramp=16.0):
        F = s.F; p = getattr(F, 'pitch', 0.0) or 0.0
        if not p and ramp == 16.0: return S.HC.shell(s, top, side, y_side)
        x = (W - PX - s.ox) if s.mir else (PX - s.ox); y = PY - s.hy   # (the screen back to the head's design space: unmirrored,
        a = math.radians(p); rx, ry = x - S.PIV[0], y - S.PIV[1]          # the offset off, the pitch turned back)
        yh = S.PIV[1] + rx * math.sin(a) + ry * math.cos(a)
        t = np.where(yh < y_side, side + (top - side) * np.clip((y_side - yh) / ramp, 0, 1), side)
        return s.skull | (s.dist <= t)
BATCHES = {'b1': ['buzz', 'crop', 'short', 'sidepart', 'slick', 'bangs', 'pixie', 'spiky', 'shaggy', 'mohawk'],
           'b2': ['swoop', 'curly', 'afro', 'wavy', 'bob', 'lob', 'mullet', 'topknot'],
           'b3': ['long', 'curlylong', 'halfup', 'ponytail', 'pigtails', 'bun', 'spacebuns', 'braids']}
HAT_FIT = {}   # style -> the note for the hats phase
SWING = {'lob': 62, 'mullet': 62, 'wavy': 60, 'long': 62, 'curlylong': 62, 'halfup': 62, 'ponytail': 50, 'pigtails': 60, 'braids': 60}   # long styles: the head's row below which the ends hang free and trail the head a
# frame (hair2v.ends_of: on turns, the walk and run, the swings; up to 2 px)

# the hairlines, front (the face under the line), side on (in front of and under it) and from behind (the nape)
HL_S = [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.6), (48, 43.6), (52, 43.8), (55.6, 44.4),
        (58.8, 45.6), (61.2, 48.0), (63.2, 51.2), (64.4, 55.0), (67, 56)]
HL_W = [(32.6, 45.6), (36.2, 45.0), (39.6, 44.6), (42.8, 45.4), (45.2, 47.6), (46.6, 51.6), (47.2, 55.6), (49.0, 55.8), (50.2, 52.8),
        (53.0, 51.6), (56.6, 51.8), (58.4, 54.0), (59.4, 58.0), (61.0, 60.8), (63.8, 62.0), (67, 62.4)]
NAPE = [(28, 58), (31, 62.4), (35, 65.6), (40, 67.6), (44, 68.4), (48, 68.8), (52, 68.4), (56, 67.6), (61, 65.6), (65, 62.4), (68, 58)]

def lockmass(c, m, origin, dtheta, swirl, keep, seed, **k):
    return hmass(c, m, origin, dtheta, swirl, keep, MAT, seed, **k)

def strokes(c, mask, seed=5, every=3.0, ln=(4, 6)):
    """short clipped hair: strokes a step darker at uneven spacing, length and phase per column (an even grid reads as a grille),
    each 4+ px so it survives the cluster clean-up; locked to the head in both directions (hair2x's ran on the screen's columns)"""
    rng = np.random.RandomState(seed + 17)
    on = rng.rand(W + 40) < 1.0 / max(1.5, every - 0.6); ph = rng.randint(0, 9, W + 40); L = rng.randint(ln[0], ln[1] + 1, W + 40); G = rng.randint(3, 7, W + 40)
    hx = (W - PX) - c.ox if c.mir else PX - c.ox   # (the head's own columns: E mirrors W's)
    lx = np.clip(np.floor(hx).astype(int) + 20, 0, W + 39); ly = np.floor(PY - c.hy).astype(int)
    st = on[lx] & (((ly + ph[lx]) % (L[lx] + G[lx])) < L[lx])
    return np.where(mask & st, -1, 0)

def stubble(c, m, seed, every=3.0, base=-1, z=50.6):
    """clipped or shaved hair: short dark hair, a step darker, in uneven vertical runs (LESSONS: never skin, never a grille)"""
    if m.sum() < 4: return
    pat = np.where(m, base, 0) + strokes(c, m, seed=seed, every=every)
    glob = c.nell(48 if not c.side else 51, 48, 20, 22, 0.8)
    p = Part('hair', m, MAT, n_dome(m, R=1.6, f=0.5) + glob, z, contour=1, mincl=4, pattern=pat, bias=0.1)
    p.nocontour = ('hair',); c.parts.append(p)

KEEP_W = [(18, 30.0), (34.6, 30.0), (34.6, 48.0), (18, 48.0)]   # side on, in the head's space: where the axe and pick head pass the brow
# on the lead (axe and pick W3 and E3, the level head), 2 px clear of it: no hair is drawn there (the tools are the owner's ruling)
def done(F, c):
    if c.side and not (getattr(F, 'pitch', 0.0) or 0.0):
        x = (W - PX - c.ox) if c.mir else (PX - c.ox); y = PY - c.hy
        ko = (x < KEEP_W[1][0]) & (y >= KEEP_W[0][1]) & (y <= KEEP_W[2][1])
        for p in c.parts: p.mask = p.mask & ~ko
        c.parts = [p for p in c.parts if p.mask.sum() >= 1]
    F.parts += c.parts

def jag(pts, amp=0.8, seed=1):
    """an uneven edge: every other point nudged up or down (a fringe's lower edge, LESSONS 1b r2b: no level bowl rim)"""
    rng = np.random.RandomState(seed)
    return [(x, y + (amp * (0.5 + 0.5 * rng.rand()) * (1 if i % 2 else -1) if 0 < i < len(pts) - 1 else 0)) for i, (x, y) in enumerate(pts)]

# ---------------------------------------------------------------- round 2: hand-placed clumps under one crisp shine (b1 critic: "two or
# three hand-shaped clumps under a crisp shine, not noisy stroke fields on one shell"; the shine "one crisp band lifted to the top steps,
# not a soft patch")
from scipy import ndimage as ndi
CROSS = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
HAIR_CAP = 4   # the hair's own light stops at the light step: the highlight step is the shine band's alone

def split(c, m, origin, seams, swirl=0.0, rscale=14.0, wig=None):
    """a mass cut into a few big clumps along hand-placed seams: angles (degrees) round `origin` in the head's space (0 to the
    screen's right facing S and N, toward the back of the head side on; -90 up), the seams curved by `swirl` (radians per rscale
    px). -> (clumps, r, th), the clumps in the seams' order"""
    ox, oy = c.hp(*origin); dx, dy = PX - ox, PY - oy
    r = np.hypot(dx, dy); th = np.degrees(np.arctan2(dy, dx * (-1 if c.mir else 1))) + np.degrees(swirl) * (r / rscale)
    if wig: th = th + wig[0] * np.sin(2 * np.pi * r / wig[1])   # (wig: S-curved seams, amp degrees, period px along the fall)
    s = sorted(seams); th = (th - s[0]) % 360 + s[0]
    out = []
    for k in range(len(s)):
        q = m & (th >= s[k]) & (th < (s[k + 1] if k + 1 < len(s) else s[0] + 360))
        if q.sum() >= 4: out.append(q)
    return out, r, th

def hang(c, pts, root, g=1.0, L=8.0):
    """points of a part that hangs free (a fringe's tips), turned back against the head's pitch about `root` so they fall with
    gravity instead of jutting like a brim when the head tips (b1 critic: the pixie's fringe on the axe hit): the root stays on the
    head, each point turned g of the way times its distance from the root over L (the tips all the way)"""
    p = getattr(c.F, 'pitch', 0.0) or 0.0
    if not p or not c.side: return pts
    out = []
    for x, y in pts:
        w = min(1.0, math.hypot(x - root[0], y - root[1]) / L); a = math.radians(p) * g * w; ca, sa = math.cos(a), math.sin(a)
        out.append((root[0] + (x - root[0]) * ca - (y - root[1]) * sa, root[1] + (x - root[0]) * sa + (y - root[1]) * ca))
    return out

def flat_front(c, m, t=1.2, y0=34.0, y1=50.0):
    """side on: the hair over the brow lies on it, at most t px in front of the skull's own front in each row (from y0 to y1), so
    when the head tips forward it does not stand out like a cap's brim (b1 critic: the pixie on the axe hit)"""
    if not c.side: return m
    sk = c.skull; out = m.copy()
    for y in range(H):
        xs = np.nonzero(sk[y])[0]
        if not len(xs) or not (y0 + c.hy <= y < y1 + c.hy): continue
        if not c.mir: out[y, :max(0, int(xs.min() - t))] = False
        else: out[y, int(xs.max() + t) + 1:] = False
    return out

def default_cmask(c):
    """where the creases between clumps show: toward their ends, the roots merging (cut all the way to one point they read as a
    melon's ribs)"""
    return c.below(47.0) if c.fac == 'N' else c.below(39.0) if c.fac == 'S' else (c.below(41.0) | (PX < c.X(44)) if not c.mir else c.below(41.0) | (PX > c.X(44)))

def put(c, lk, z=51.05, R=3.4, glob=None, under='auto', seed=1, bias=0.1, lb=0.02, crease=-2, extra=None, cmask=None, wd=0.45, dome_with=None, crease2=True, cap=None):
    """the clumps (z: over the ear's 51 side on; at 51.0 the paste's depth cut took the first clump for the ear's), each a rounded bundle over the head's volume, its own light capped at the light step; where a clump lies on the
    one before it a dark crease (one px, `crease` steps); `under` a step darker (the under-layer: blonde backs read flat
    without it); extra: a per-pixel pattern added (strands, a fade)"""
    g = glob if glob is not None else c.nell(48 if not c.side else 51, 48, 21, 23, 0.8)
    if isinstance(under, str):   # (the under-layer: the hair's lower ends, under the top's fall, a step darker in every facing)
        under = c.below(57.0) if c.fac == 'N' else c.below(59.0) if c.fac == 'S' else c.below(58.0) & ((PX > c.X(57)) if not c.mir else (PX < c.X(57)))
    rng = np.random.RandomState(seed + 7); low = np.zeros((H, W), bool); out = []
    for i, q in enumerate(lk):
        pat = np.zeros((H, W), int)
        if cmask is None: cmask = default_cmask(c)
        if i: pat = np.where(q & ndi.binary_dilation(low, structure=CROSS) & cmask, crease, pat)
        if under is not None: pat = np.where(q & under & (pat == 0), -1, pat)
        if extra is not None: pat = np.where(q & (pat == 0), extra, pat)
        p = Part('hair', q, MAT, n_dome(q | dome_with if dome_with is not None else q, R=R, f=0.9) * wd + g, z + i * 0.001, contour=1, mincl=3, pattern=pat,
                 bias=bias + rng.choice([-1.0, 0.0, 0.6]) * lb, cap=HAIR_CAP if cap is None else cap)
        p.nocontour = ('hair',); c.parts.append(p); low |= q; out.append((q, p))
    for i, (q, p) in enumerate(out):   # (the crease two px: the clump under it a step darker along it too, so it reads at 1x)
        hi = HX.union([q2 for q2, _ in out[i + 1:]]) if i + 1 < len(out) else None
        if hi is not None and crease and crease2: p.pattern = np.where(q & ndi.binary_dilation(hi, structure=CROSS) & cmask & (p.pattern == 0), -1, p.pattern)
    return [q for q, _ in out]

def arc(c, cx, cy, r, w, a0, a1, mask=None):
    """a crescent band: radius r about (cx, cy) in the head's space, w px thick at its middle tapering to its ends, between the
    angles a0 and a1 (the screen's: the light comes from the top left in every facing, so E does not mirror it)"""
    x0, y0 = c.hp(cx, cy); u, v = PX - x0, PY - y0; rr = np.hypot(u, v); a = np.degrees(np.arctan2(v, u))
    t = np.clip((a - a0) / max(1e-3, a1 - a0), 0, 1); half = 0.5 * w * np.sqrt(np.sin(np.pi * t))
    b = (a >= a0) & (a <= a1) & (np.abs(rr - r) <= half)
    return b & mask if mask is not None else b

def ray(c, origin, ang, w, r0, r1, taper=True):
    """a band along a direction from `origin` (the head's space; angles as split's): `w` px wide, from r0 to r1 px out, tapering
    to points at both ends (a shine along the comb lines)"""
    ox, oy = c.hp(*origin); dx, dy = PX - ox, PY - oy; r = np.hypot(dx, dy)
    th = np.degrees(np.arctan2(dy, dx * (-1 if c.mir else 1)))
    d = np.abs(((th - ang + 180) % 360) - 180) * np.pi / 180 * r
    t = np.clip((r - r0) / max(1e-3, r1 - r0), 0, 1); half = 0.5 * w * (np.sqrt(np.sin(np.pi * t)) if taper else 1)
    return (r >= r0) & (r <= r1) & (d <= half)

def shine(c, lk, band, z=51.05, step=5):
    """the shine: the band on each clump's visible part, a px in from its edges and creases, on the highlight step (its own key)"""
    for i, q in enumerate(lk):
        vis = q.copy()
        for q2 in lk[i + 1:]: vis &= ~q2
        m = band & ndi.binary_erosion(vis, structure=CROSS)
        if m.sum() < 2: continue
        p = Part('hair', m, MAT, n_dome(m, R=1.0, f=0.5), z + i * 0.001 + 0.0005, contour=0, mincl=2, pattern=np.where(m, 9, 0), cap=step)
        p.nocontour = ('hair',); c.parts.append(p)

def shine_one(c, lk, band, z=51.2, step=5, rim=None):
    """batch 2's shine: ONE crescent over all the clumps (not broken at each seam into short pieces that vanish at 1x), a px in from
    the hair's outline; rim: the row under its lower edge held at that step, so it reads as one crisp shape against the lit clumps"""
    vis = HX.union(lk); m = band & ndi.binary_erosion(vis, structure=CROSS)
    if m.sum() < 2: return
    p = Part('hair', m, MAT, n_dome(m, R=1.0, f=0.5), z, contour=0, mincl=2, pattern=np.where(m, 9, 0), cap=step)
    p.nocontour = ('hair',); c.parts.append(p)
    if rim:
        lo = np.roll(m, 1, axis=0) & ~m & vis   # (the row under the crescent's lower edge)
        if lo.sum() >= 2:
            q = Part('hair', lo, MAT, n_dome(lo, R=1.0, f=0.5), z - 0.0002, contour=0, mincl=1, pattern=np.where(lo, 9, 0), cap=rim)
            q.nocontour = ('hair',); c.parts.append(q)

def fade(c, m, y0, y1, seed=1, skin_from=None):
    """a clipper fade down a clipped area: from the top's own step at row y0 to two steps darker at y1, the bands dithered into each
    other (no hard ring: b1 critic, the side part's back); from skin_from the skin comes through in an ordered dither over 4 rows
    (75, 50, 25 % hair), locked to the head, then the skin alone"""
    y = PY - c.hy; t = np.clip((y - y0) / max(1.0, y1 - y0), 0, 1) * 2.0
    hx = ((W - PX) - c.ox if c.mir else PX - c.ox).astype(int); yy = np.floor(y).astype(int)
    bay = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) + 0.5) / 16.0
    th = bay[yy % 4, hx % 4]
    step = -(np.floor(t) + ((t - np.floor(t)) > th)).astype(int)
    keep = m.copy()
    if skin_from is not None:
        dens = 1.0 - np.clip((y - skin_from + 1) / 4.0, 0, 1)
        keep &= dens > th
    return keep, step

def specks(c, m, seed=1, every=4.0):
    """shaved skin: the skin itself, with dark hair-coloured specks (2 px runs down the head, locked to it) so it reads shaved at 1x"""
    hx = ((W - PX) - c.ox if c.mir else PX - c.ox).astype(int); yy = np.floor(PY - c.hy).astype(int)
    rng = np.random.RandomState(seed + 3); R = rng.rand(H + 60, W + 60)
    a = R[np.clip(yy + 30, 0, H + 59), np.clip(hx + 30, 0, W + 59)]; b = R[np.clip(yy + 29, 0, H + 59), np.clip(hx + 30, 0, W + 59)]
    on = m & (a < 1.0 / every) & ((hx + yy) % 2 == 0)
    on |= np.roll(on, 1, 0) & m   # (each speck a 2 px run down the head)
    if on.sum() < 2: return
    p = Part('hair', on, MAT, n_dome(m, R=2.0, f=0.5), 50.4, contour=0, mincl=1, pattern=np.where(on, 9, 0), cap=2)   # (the shadow step:
    # the deep step read as dirt at 1x)
    p.nocontour = ('hair',); c.parts.append(p)

def soft(c):
    """her softer temple line and nape (b1 critic: her buzz, crop and slick read as a young man's): a wisp curling down in front of
    each ear, and two at the nape"""
    if c.fac == 'S':
        return c.poly([(33.0, 46.6), (36.4, 47.4), (35.6, 51.6), (34.8, 55.4), (34.0, 58.0), (33.6, 53.6), (33.2, 50.0)]) | \
               c.poly([(63.0, 46.6), (59.6, 47.4), (60.4, 51.6), (61.2, 55.4), (62.0, 58.0), (62.4, 53.6), (62.8, 50.0)])   # (inside the cheek's
        # edge: on it they merged with the outline)
    if c.fac == 'N':
        return c.poly([(43.4, 63), (46.6, 63), (46.2, 68.4), (45.2, 70.6), (44.4, 67.6)]) | c.poly([(49.4, 63), (52.6, 63), (51.6, 67.6), (50.8, 70.6), (49.8, 68.4)])
    return c.poly([(45.4, 48.4), (47.6, 49.0), (47.4, 54.6), (46.4, 57.2), (45.6, 54.0)]) | c.poly([(60.0, 58.0), (62.6, 59.2), (63.4, 64.4), (62.2, 66.6), (61.2, 62.4)])

# ---------------------------------------------------------------- 1 Buzzed: inside the skull's own outline (0-1 px), two steps darker than
# the cuts with length, the temple corners squared and the ears' notches clear; hers a softer temple line and nape
def buzz(F):
    c = HC(F); f = F.body == 'f'
    if c.fac == 'S':
        line = ([(29, 55), (31.4, 54.6), (32.0, 50.4), (32.8, 47.4), (34.8, 45.6), (38.4, 44.8), (42.0, 44.4), (45, 44.2), (48, 44.0), (51, 44.2),
                 (54, 44.4), (57.6, 44.8), (61.2, 45.6), (63.2, 47.4), (64.0, 50.4), (64.6, 54.6), (67, 55)] if f else
                [(29, 54), (31.6, 53.6), (32.0, 48.8), (33.4, 46.6), (35.2, 46.6), (35.8, 44.6), (39.0, 44.2), (43, 44.0), (48, 43.8), (53, 44.0),
                 (57.0, 44.2), (60.2, 44.6), (60.8, 46.6), (62.6, 46.6), (64.0, 48.8), (64.4, 53.6), (67, 54)])
        m = c.shell(0.8, 0.4) & ~hole_front(c, line)
    elif c.fac == 'N':
        nape = ([(28, 56), (31, 60.0), (35, 63.0), (40, 65.0), (44, 66.6), (48, 68.0), (52, 66.6), (56, 65.0), (61, 63.0), (65, 60.0), (68, 56)] if f else
                [(28, 55), (31, 59.4), (33.6, 62.6), (36, 64.2), (60, 64.2), (62.4, 62.6), (65, 59.4), (68, 55)])
        m = c.shell(0.8, 0.4) & ~hole_front(c, nape)
    else:
        line = ([(33.4, 45.8), (36.8, 45.0), (40.0, 44.8), (42.8, 45.4), (44.8, 47.4), (46.0, 50.6), (46.6, 53.0), (48.0, 53.4), (49.8, 51.0),
                 (53.0, 50.0), (56.8, 50.2), (58.8, 52.6), (59.8, 56.6), (61.6, 60.0), (64.0, 62.0), (67, 63.0)] if f else
                [(33.0, 45.4), (36.4, 44.6), (39.8, 44.4), (42.8, 45.0), (44.6, 45.4), (45.2, 48.0), (46.2, 51.0), (46.8, 54.0), (48.6, 54.2),
                 (49.6, 51.0), (53.0, 49.6), (56.8, 49.8), (58.8, 52.4), (59.6, 56.6), (61.4, 59.4), (64.0, 60.4), (67, 60.6)])
        m = c.shell(0.8, 0.4) & ~hole_side(c, line)
    if f: m |= soft(c)
    lk = put(c, [m], R=2.0, bias=-0.1, lb=0.0, under=None, extra=strokes(c, m, seed=3, every=2.6) - 1)
    shine(c, lk, arc(c, 48 if not c.side else 52, 52, 13.0, 2.6, -150, -95), step=3)
    done(F, c)

# ---------------------------------------------------------------- 2 Short & neat (crop): a little volume on top (3-4 px), a short textured
# fringe of four tips over the forehead, the sides and nape clipped close
def crop(F):
    c = HC(F); f = F.body == 'f'
    if c.fac == 'S':
        m = c.shell(4.4, 0.6, 45.0, 7.0) & ~hole_front(c, [(29, 54), (31.4, 53.2), (32.4, 49.4), (33.8, 46.0), (35.6, 44.8), (37.8, 45.6), (40.0, 43.4), (42.6, 45.4),
                       (45.2, 43.0), (48.0, 45.2), (50.8, 42.8), (53.4, 44.8), (55.8, 42.8), (58.4, 44.4), (60.8, 44.4), (62.4, 46.4), (63.6, 50.2),
                       (64.6, 53.2), (67, 54)])   # (short: its tips at the top of the forehead, the swept cut's fringe hangs lower)
        top = m & (c.above(42.0) | c.poly([(36, 40), (60, 40), (60, 48), (36, 48)]))   # (the textured top and fringe; the temples cut short)
        lk, r, th = split(c, top, (48, 26), [-90, 44, 74, 100, 128])
        lk = HX.tips(c, lk, r, top, c.above(42), 1.6, 1.0, 21, th)
    elif c.fac == 'N':
        m = c.shell(4.4, 0.6, 45.0, 7.0) & ~hole_front(c, [(28, 50), (31.0, 53.0), (33.4, 57.0)] + jag(([(37, 60.4), (41, 62.4), (44.6, 63.4), (48, 64.0),
                                                               (51.4, 63.4), (55, 62.4), (59, 60.4)] if f else [(37, 59.8), (41, 61.8), (44.6, 62.8), (48, 63.2),
                                                               (51.4, 62.8), (55, 61.8), (59, 59.8)]), 1.2, 24) + [(62.6, 57.0), (65.0, 53.0), (68, 50)])
        # (round 4: short dark hair down to the nape, its line uneven, not level, the ears clear; hers rounder)
        m |= c.poly([(33.4, 41.0), (33.2, 33.2), (33.8, 32.0), (62.2, 32.0), (62.8, 33.2), (62.6, 41.0), (48, 44)])   # (square on BOTH sides:
        # level, apart from the side part's one-sided lift; the corners square out past the pick's head, which passes behind the top)   # (the top squared: a flat top
        # with square shoulders from behind, apart from the swept cut's and side part's domes)
        top = m & c.above(54.0)
        lk, r, th = split(c, top, (48, 30), [-90, 40, 76, 104, 140])
        lk = HX.tips(c, lk, r, top, c.above(46), 3.0, 2.0, 22, th)   # (ragged ends over the short band, no level edge)
    else:
        m = c.shell(4.4, 0.6, 45.0, 7.0) & ~hole_side(c, [(32.6, 46.4), (34.4, 44.6), (36.4, 46.6), (38.6, 44.2), (41.0, 45.8), (43.6, 44.4), (45.0, 46.4),
                       (45.8, 49.6), (46.6, 53.6), (48.4, 53.8), (49.6, 51.2), (53.0, 50.2), (56.8, 50.4), (58.6, 52.8), (59.6, 56.4), (60.6, 59.8),
                       (62.4, 58.8), (64.0, 61.6), (65.6, 60.0), (67, 61.4)])   # (the nape's line uneven)
        top = m & (c.above(42.0) | c.poly([(28, 30), (45, 30), (45, 47), (28, 47)]))
        lk, r, th = split(c, top, (60, 30), [-100, -30, 150, 175, 200])
        lk = HX.tips(c, lk, r, top, c.above(40), 1.6, 1.0, 23, th)
    top = HX.union(lk)   # (hers softer by the rounder nape, NAPE_F: wisps over the short temples read as scars side on)
    side = m & ~top   # (round 4: the sides, temples and back clipped SHORT, a band of short hair two steps darker than the top, inside the skull's
    # own outline, down to an uneven nape line: no bare skin, no dither (STANDARD 7: faded hair is short dark hair; round 3's skin fade read
    # as a beanie on a bald skull from behind); the top's ragged ends lie over it; front and side on it still narrows at the temples)
    if side.sum() > 4: put(c, [side], z=50.6, R=1.6, bias=0.1, lb=0.0, crease=0, under=None, extra=np.where(crop_strokes(c) & side, -1, -2),
                           dome_with=top)   # (two steps darker, its texture two or three long strokes a step lighter a side: short ones speckled at 1x)
    lk = put(c, lk, dome_with=side, bias=0.32)   # (the top a step lighter: on black its cool sheen, so the band still reads two steps under it)
    shine(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.2, -150, -70))
    done(F, c)
def crop_strokes(c):
    """the crop's band: two or three long strokes a side, along the clipped hair's fall (the head's space)"""
    if c.fac == 'N':
        lines = [((37.6, 53.0), (36.4, 60.0)), ((42.0, 54.4), (41.4, 62.0)), ((54.0, 54.4), (54.6, 62.0)), ((58.6, 53.0), (59.8, 60.0))]
    elif c.fac == 'S':
        lines = [((32.6, 46.0), (32.4, 51.0)), ((63.4, 46.0), (63.6, 51.0))]
    else:
        lines = [((51.6, 49.0), (54.6, 57.6)), ((56.4, 48.6), (59.6, 57.6)), ((61.0, 50.6), (63.0, 58.4))]
    m = np.zeros((H, W), bool)
    for a, b in lines: m |= S.cap_mask(c.hp(*a), c.hp(*b), 0.75, 0.75)
    return m

NAPE_F = [(28, 57), (31, 61.4), (35, 64.6), (40, 66.6), (44, 67.8), (48, 69.0), (52, 67.8), (56, 66.6), (61, 64.6), (65, 61.4), (68, 57)]   # (hers a
# softer nape: lower in the middle, rounded)

# ---------------------------------------------------------------- 3 Swept: the fullest short cut, its fringe LIFTED and swept to one side
# (round 3: a front of its own): front on a quiff rising over the left brow and sweeping out past the temple; side on a forward sweep over
# the brow's front; the sides fuller than the crop's (no fade) and the side part's
def short(F):
    c = HC(F)
    if c.fac == 'S':
        quiff = c.poly([(96 - x, y) for x, y in [(37.6, 44.6), (34.0, 46.4), (30.6, 46.6), (28.0, 44.4), (28.8, 40.4), (32.2, 36.0), (37.4, 31.6),
                        (44.0, 29.4), (50.6, 30.4), (56.0, 33.8), (52.6, 39.6), (45.0, 42.6)]])   # (to the wearer's left: the side part lifts to the right)
        m = ((c.shell(3.6, 2.2) & c.above(56.0)) | quiff) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.2, 52.2), (33.4, 49.6), (35.6, 47.0), (38.4, 45.4),
                       (42.0, 44.6), (46.0, 44.4), (50.0, 44.8), (54.0, 45.4), (57.4, 46.0), (60.2, 46.8), (62.6, 47.6), (63.4, 50.4), (64.4, 55.0), (67, 56)])
        lk, r, th = split(c, m, (36, 30), [-120, -12, 12, 32, 52, 80], swirl=-0.5)   # (every lock swept from the part to the right)
        lk = HX.tips(c, lk, r, m, c.above(40), 2.0, 1.0, 4, th)
    elif c.fac == 'N':
        m = c.shell(3.6, 2.2) & ~hole_front(c, [(28, 56)] + jag([(31, 60.0), (35, 62.6), (40, 64.2), (44, 64.8), (48, 65.0), (52, 64.8), (56, 64.2),
                       (61, 62.6), (65, 60.0)], 0.8, 2) + [(68, 56)])   # (tapered short at the nape: the bangs and shaggy hang lower)
        lk, r, th = split(c, m, (48, 26), [-90, 50, 74, 96, 118, 140])
        lk = HX.tips(c, lk, r, m, c.above(60), 1.8, 1.2, 2, th)
    else:
        if not c.mir:   # (W, the wearer's right: the part's side, the top combed up and over, away from it)
            sweep = c.poly([(37.0, 42.0), (37.0, 37.4), (39.6, 33.6), (44.0, 31.0), (50.0, 31.0), (48.0, 36.0), (42.0, 40.6)])
        else:           # (E, the wearer's left: the sweep coming forward over the brow's front, its tip at the brow's corner)
            sweep = c.poly([(36.4, 46.6), (35.0, 43.6), (35.0, 39.4), (36.8, 35.0), (40.6, 31.4), (46.0, 29.6), (52.0, 30.6), (50.0, 36.0), (44.0, 40.0),
                            (39.6, 44.0)])
        m = (c.shell(3.6, 2.2) | sweep) & ~hole_side(c, [(36.4, 47.2), (39.6, 45.8), (42.8, 46.6), (45.4, 49.0), (46.8, 52.6), (47.4, 56.4), (49.2, 56.6),
                       (50.4, 53.8), (53.0, 52.6), (56.6, 52.8), (58.4, 55.0), (59.4, 59.0), (61.0, 61.6), (63.8, 62.8), (67, 63)]) | sweep
        lk, r, th = split(c, m, (62, 34), [-110, -40, 20, 140, 160, 182, 204], swirl=-0.45)
        lk = HX.tips(c, lk, r, m, c.above(40) & ~sweep, 2.0, 1.0, 5, th)
    lk = put(c, lk)
    shine(c, lk, arc(c, 48 if not c.side else 51, 52, 15.4, 3.6, -155, -70))
    done(F, c)

# ---------------------------------------------------------------- 4 Side part: a hard part on the wearer's left, the top combed over into a
# lift of 3 px over the right brow (the silhouette higher on that side, front and back), the sides and back a graded clipper fade
def sidepart(F):
    c = HC(F); f = F.body == 'f'
    if c.fac == 'S':
        lift = c.poly([(56.4, 33.4), (52.0, 30.8), (46.0, 29.4), (40.6, 29.6), (36.0, 31.2), (32.6, 34.8), (31.4, 39.0), (33.0, 43.6), (40.0, 42.0), (52.0, 37.4)])
        # (round 3: the combed-over top swept up 4-5 px higher on the left than the part's side, so it shows at 1x; one smooth rise, no bump)
        m = (c.shell(2.8, 0.9) | lift) & ~hole_front(c, [(29, 54), (31.4, 53.2), (32.4, 49.0), (34.0, 45.8), (36.4, 44.6), (39.6, 45.2), (43.4, 44.4),
                       (47.4, 44.0), (51.4, 43.8), (54.6, 43.6), (56.4, 42.6), (58.8, 44.4), (61.4, 47.2), (63.4, 50.4), (64.6, 53.2), (67, 54)])
        m &= ~c.poly([(54.8, 44.6), (56.8, 44.6), (55.8, 31.0), (54.0, 31.0)])   # (the part: a line of skin back from the hairline)
        top = m & (c.above(47.0) | lift)
        big, r, th = split(c, top & (PX < c.X(55.6)), (57, 30), [100, 138, 162, 186, 300])
        big = HX.tips(c, big, r, top, c.above(43), 1.4, 0.8, 31, th)
        small, r2, th2 = split(c, top & (PX >= c.X(56.4)), (56, 30), [-90, 60])
        lk = small + big
    elif c.fac == 'N':
        lift = c.poly([(34.0, 35.4), (40.0, 33.4), (46.0, 32.4), (52.0, 32.0), (57.0, 32.2), (61.0, 33.4), (63.8, 36.0), (64.8, 39.4), (63.0, 43.6), (56.0, 42.0),
                       (44.0, 38.0)])   # (from behind lower and broad: the pick and hoe overhead pass just over it)
        m = (c.shell(2.8, 0.9) | lift) & ~hole_front(c, NAPE_F if f else [(28, 56), (31, 60.4), (35, 63.6), (40, 65.6), (44, 66.6), (48, 67.0),
                                                                         (52, 66.6), (56, 65.6), (61, 63.6), (65, 60.4), (68, 56)])
        m &= ~c.poly([(40.0, 30.6), (41.8, 30.6), (42.4, 39.0), (40.8, 39.0)])   # (the part's end at the crown)
        top = m & (c.above(50.0) | lift)
        big, r, th = split(c, top & (PX >= c.X(41.4)), (40, 30), [-80, 28, 52, 76, 110])
        big = HX.tips(c, big, r, top, c.above(45), 2.0, 1.4, 33, th)
        small, r2, th2 = split(c, top & (PX < c.X(40.6)), (41, 30), [-90, 80])
        lk = small + big
    else:
        lift = c.poly([(36.6, 41.0), (36.4, 36.0), (38.8, 32.0), (43.4, 29.6), (50.0, 29.6), (55.4, 31.8), (52.0, 36.4), (44.0, 38.4)])   # (the lift
        # rising over the front of the crown, behind the brow's line)
        m = (c.shell(2.8, 0.9) | lift) & ~hole_side(c, [(32.2, 44.8), (35.4, 44.2), (38.6, 44.8), (41.8, 44.2), (44.4, 45.6),
                       (45.8, 49.6), (46.6, 53.6), (48.4, 53.8), (49.6, 51.2), (53.0, 50.2), (56.8, 50.4), (58.6, 52.8), (59.6, 56.4), (61.4, 59.2), (64.0, 60.2), (67, 60.4)])
        top = m & (c.above(47.0) | lift | c.poly([(28, 30), (46, 30), (46, 47), (28, 47)]))
        if c.mir:   # (E: the wearer's left, the part's side: the part runs back from the brow's corner, the hair combed away from it)
            top &= ~c.poly([(39.0, 41.6), (40.0, 40.2), (57.0, 34.0), (57.4, 35.8)])   # (the part: a line of skin along the top)
            lk, r, th = split(c, top, (44, 40), [-150, -120, -84, -50, -12, 40])
        else:       # (W: the combed-over side, swept forward-up into the lift)
            lk, r, th = split(c, top, (62, 34), [-120, -60, 160, 182, 200])
        lk = HX.tips(c, lk, r, top, c.above(41), 1.4, 0.8, 34, th)
    top = HX.union(lk); clip = m & ~top
    keep, step = fade(c, clip, 47 if c.fac != 'N' else 49, 63 if c.fac != 'N' else 63, seed=8, skin_from=60 if c.fac != 'N' else 60)
    if keep.sum() > 4: put(c, [keep], z=50.6, R=1.6, bias=0.1, lb=0.0, crease=0, under=None, extra=step + strokes(c, keep, seed=7, every=3.4), dome_with=top)
    lk = put(c, lk, dome_with=clip)
    shine(c, lk, arc(c, 48 if not c.side else 51, 52, 14.6, 3.2, -155, -75))
    done(F, c)

# ---------------------------------------------------------------- 5 Slicked back: combed straight back from a high hairline, no fringe,
# smooth and glossy: long strips along the comb lines, the longest and crispest shine along them; a little ducktail at the nape
def slick(F):
    c = HC(F); f = F.body == 'f'
    if c.fac == 'S':
        m = c.shell(2.8, 1.4) & ~hole_front(c, [(29, 55), (31.6, 54.2), (32.6, 50.0), (34.6, 46.2), (37.6, 43.6), (41.4, 42.4), (45, 42.0), (48, 42.0),
                                                (51, 42.0), (54.6, 42.4), (58.4, 43.6), (61.4, 46.2), (63.4, 50.0), (64.4, 54.2), (67, 55)])
        if f: m |= soft(c)
        lk, r, th = split(c, m, (48, 90), [-122, -104, -95, -86, -76, -58])
        band = ray(c, (48, 90), -101.5, 3.0, 43, 56)
    elif c.fac == 'N':
        duck = c.poly([(42, 64), (54, 64), (51.4, 70.4), (48, 71.6), (44.6, 70.4)]) if not f else soft(c)
        m = (c.shell(2.8, 1.1) | duck) & ~hole_front(c, [(28, 57.6), (31, 61.4), (35, 64.2), (40, 66.2), (43, 67.0), (45.6, 70.6), (48, 71.8),
                                                         (50.4, 70.6), (53, 67.0), (56, 66.2), (61, 64.2), (65, 61.4), (68, 57.6)])   # (combed back over the
        # ears, full at the sides down to the nape, drawn in to a ducktail)
        lk, r, th = split(c, m, (48, 86), [-124, -106, -96, -84, -74, -56])
        band = ray(c, (48, 86), -100.5, 3.0, 26, 50)
    else:
        duck = c.poly([(58, 58), (64.6, 57.0), (67.8, 61.6), (68.8, 64.4), (66.2, 64.0), (62.0, 62.6)]) if not f else soft(c)
        m = (c.shell(2.6, 1.4) | c.ell(57.0, 39.6, 9.0, 5.0) | duck) & ~hole_side(c, [(33.4, 43.8), (36.6, 43.0), (40.0, 42.8), (43.0, 43.6),
                       (45.2, 45.8), (46.4, 49.6), (47.0, 53.4), (48.8, 53.6), (50.0, 51.0), (53.4, 50.2), (57.0, 50.6), (58.8, 53.2), (59.8, 56.8),
                       (61.6, 59.8), (63.0, 61.0), (66.4, 63.4), (69, 64.6)])
        lk, r, th = split(c, m, (10, 64), [-42, -31, -24, -17, -10, -2, 10])
        band = ray(c, (10, 64), -27.5, 3.0, 34, 58)
    lk = put(c, lk, R=4.0, lb=0.02)
    shine(c, lk, band & HX.union(lk))
    done(F, c)

# ---------------------------------------------------------------- 6 Fringe (bangs): a full fringe in five clumps, its lower edge uneven with the
# forehead showing between the tips (ending 2-3 px over the brows); the sides over the ears in layers, ending behind the jaw corner; the back to
# the nape in layered ends (b1 critic: side on it read as a helmet, a bowl cut)
def bangs(F):
    c = HC(F)
    if c.fac == 'S':
        side = c.poly([(30.2, 50), (29.2, 56), (29.6, 60.6), (31.0, 62.8), (32.4, 60.4), (33.6, 63.0), (34.6, 58.0), (34.6, 50)]) | \
               c.poly([(65.8, 50), (66.8, 56), (66.4, 60.6), (65.0, 62.8), (63.6, 60.4), (62.4, 63.0), (61.4, 58.0), (61.4, 50)])
        m = (c.shell(3.2, 2.4) | side) & ~hole_front(c, [(31.6, 64), (33.6, 56.0), (34.2, 50.8), (35.4, 48.4), (37.4, 47.6), (39.4, 44.2), (41.4, 47.6),
                       (43.4, 47.8), (45.6, 43.8), (47.6, 47.4), (49.8, 47.6), (52.2, 44.0), (54.4, 47.2), (56.6, 47.8), (58.6, 45.0), (60.0, 47.8),
                       (61.2, 48.4), (62.4, 51.0), (62.8, 56.0), (64.4, 64)])   # (four fringe clumps, the forehead showing in the V between each)
        lk, r, th = split(c, m, (48, 24), [-90, 40, 68, 89, 110, 140])
        lk = HX.tips(c, lk, r, m, c.above(43), 2.2, 1.0, 61, th)
    elif c.fac == 'N':
        m = (c.shell(3.2, 2.0) & ~c.poly([(64.0, 54), (80, 54), (80, 72), (63.0, 72)])) | c.poly([(30.6, 52), (65.4, 52), (65.4, 55.6), (63.8, 59.6),
                                        (63.2, 64.0), (62.4, 66.6), (60.6, 65.2), (58.0, 66.8), (55.0, 65.6),
                                        (52.0, 67.0), (48, 66.0), (44.0, 67.0), (41.0, 65.6), (38.0, 66.8), (35.4, 65.2), (33.0, 66.4), (30.4, 65.6), (30.2, 60)])   # (a
        # level hem in short steps, full to it at the sides: the slick's sides are close, the shaggy's hem flicks)
        lk, r, th = split(c, m, (48, 20), [-90, 60, 82, 101, 122])
        lk = HX.tips(c, lk, r, m, c.above(62), 1.6, 1.0, 62, th)
    else:
        m = (c.shell(3.2, 2.4) | c.poly([(48, 44), (64, 40), (68.4, 50), (68.8, 58), (68.0, 63.8), (66.2, 62.6), (64.6, 67.4), (62.0, 65.0),
                                         (59.6, 67.0), (57.6, 63.2), (55.6, 64.4), (55.0, 60.0)])) & \
            ~hole_side(c, [(32.4, 47.4), (34.2, 46.2), (35.8, 47.8), (37.8, 46.2), (39.8, 47.6), (41.8, 46.4), (43.6, 48.6), (45.0, 52.8), (47.2, 56.6),
                           (50.6, 59.2), (53.6, 60.6), (55.0, 63.0), (55.4, 128)])
        lk, r, th = split(c, m, (60, 26), [-150, -60, 20, 50, 80, 112, 140, 168])
        lk = HX.tips(c, lk, r, m, c.above(44), 2.0, 1.0, 63, th)
    lk = put(c, lk)
    shine(c, lk, arc(c, 48 if not c.side else 51, 52, 15.2, 3.4, -155, -70))
    done(F, c)

# ---------------------------------------------------------------- 7 Pixie: short, the ears clear, a tapered nape, and a long wispy fringe swept
# from a part on the left across to the right temple, its tips pointed; side on the wisps hang with gravity when the head tips (b1 critic: on
# the axe hit it jutted flat like a cap's brim)
def pixie(F):
    c = HC(F); f = F.body == 'f'
    if c.fac == 'S':
        fr = c.poly([(58.0, 37.0), (60.4, 41.4), (56.8, 43.2), (52.6, 44.4), (48.4, 45.4), (44.4, 46.4), (41.0, 47.8), (38.4, 49.6), (35.6, 52.4),
                     (33.0, 52.0), (32.8, 47.0), (36.0, 42.0), (43.0, 38.4), (50.0, 36.4)])
        m = (c.shell(2.4, 0.8) | fr) & ~hole_front(c, [(29, 54), (31.4, 53.4), (32.2, 50.0), (33.0, 47.8), (34.4, 52.6), (36.6, 49.0), (39.2, 49.4),
                       (41.4, 47.4), (44.0, 47.6), (46.4, 45.8), (49.4, 46.0), (52.4, 44.6), (55.6, 44.6), (58.6, 45.4), (61.0, 47.0), (62.8, 49.6),
                       (63.6, 51.0), (64.2, 53.4), (67, 54)])
        top = m & (c.above(47.5) | fr)
        lk, r, th = split(c, top, (60, 30), [100, 130, 150, 168, 196, 300], swirl=0.2)
        lk = HX.tips(c, lk, r, top, c.above(42), 2.6, 1.4, 71, th)
    elif c.fac == 'N':
        nape = c.poly([(41.0, 60), (55.0, 60), (52.6, 66.0), (50.4, 70.4), (48.6, 68.2), (47.2, 71.0), (45.4, 67.0), (43.4, 66.4)])
        m = (c.shell(3.0, 0.8) | nape) & ~hole_front(c, [(28, 51), (31.4, 53.0), (33.4, 56.2), (36.4, 58.6), (39.0, 61.0), (41.0, 64.6), (43.4, 66.8),
                       (45.4, 67.4), (47.2, 71.2), (48.6, 68.6), (50.4, 70.8), (52.6, 66.4), (55.0, 64.6), (57.0, 61.0), (59.6, 58.6), (62.6, 56.2),
                       (64.6, 53.0), (68, 51)])   # (the nape tapered to wisps in the middle, the sides above the ears short)
        lk, r, th = split(c, m, (48, 26), [-90, 52, 76, 92, 104, 128])
        lk = HX.tips(c, lk, r, m, c.above(58), 2.2, 1.4, 72, th)
    else:
        if c.mir:   # (E: the part's side, the fringe swept away: short over the temple)
            fr = c.poly(hang(c, [(42, 40), (37.0, 42.0), (34.2, 45.4), (35.6, 47.6), (38.6, 46.2), (41.0, 47.4), (44.6, 44.6)], (41, 40), 0.3, 7.0))
        else:       # (W: the fringe's long side, its wisps falling forward over the temple to the brow's end)
            fr = c.poly(hang(c, [(44, 38.0), (38.0, 39.0), (34.6, 41.8), (33.2, 44.6), (33.6, 47.0), (35.0, 45.6), (36.4, 47.4), (38.2, 45.4),
                              (40.2, 46.6), (42.4, 45.0), (46.0, 44.4)], (40, 38.6), 0.3, 9.0))   # (its tips 2 px over the brow)   # (lying on the forehead, the wisps pointing down)
        wisp = c.poly([(46.2, 49.0), (47.8, 49.6), (47.6, 55.8), (46.8, 57.0), (45.8, 53.4)])   # (the sideburn's wisp in front of the ear)
        nape = c.poly([(60.0, 56.0), (63.8, 57.6), (66.2, 61.8), (64.8, 65.6), (63.8, 63.2), (62.6, 66.4), (61.0, 61.6)])
        brow = c.poly([(20, 39.0), (41.0, 39.0), (41.0, 60), (20, 60)])   # (over the brow only the hanging fringe: the shell there jutted)
        m = ((c.shell(3.0, 0.8) & ~brow) | fr | wisp | nape) & ~hole_side(c, [(36.4, 46.4), (39.6, 45.4), (42.6, 46.0), (44.8, 47.6), (45.8, 49.0), (46.2, 49.2),
                       (47.8, 49.4), (49.6, 51.0), (53.0, 50.0), (56.8, 50.4), (58.6, 52.8), (59.8, 56.4), (60.6, 59.6), (61.2, 62.4), (61.8, 66.6), (62.6, 66.8),
                       (64.0, 64.2), (64.8, 66.0), (67, 62.0)]) | fr | wisp
        lk, r, th = split(c, m, (60, 32), [-110, -40, 30, 140, 160, 182, 205])
        lk = HX.tips(c, lk, r, m, c.above(41) & ~fr, 2.2, 1.4, 73, th)
    clip = m & ~HX.union(lk)
    if clip.sum() > 4: put(c, [clip], z=50.6, R=1.6, bias=0.0, lb=0.0, crease=0, under=None, extra=strokes(c, clip, seed=10) - 1)
    lk = put(c, lk)
    shine(c, lk, arc(c, 48 if not c.side else 51, 52, 14.6, 3.2, -155, -75))
    done(F, c)

# ---------------------------------------------------------------- 8 Spiky: a short base with tufts standing out round the top, each tuft its
# own clump
def spikes(c, base_y, items):
    """tufts: (x of the base's middle, its half-width, the tip's x and y), each a narrow wedge from the scalp out past it"""
    out = np.zeros((H, W), bool)
    for x, hw, tx, ty in items: out |= HX.tri(c, (x - hw, base_y(x)), (x + hw, base_y(x)), (tx, ty))
    return out

def tufts(c, m, items, base_y, centre):
    """the mass cut into one clump per tuft (the seams half-way between their bases, as angles round `centre`)"""
    ang = lambda x: math.degrees(math.atan2(base_y(x) - centre[1], (x - centre[0])))
    xs = [it[0] for it in items]; seams = [ang((xs[k] + xs[k + 1]) / 2) for k in range(len(xs) - 1)]
    seams = [ang(xs[0]) - 40] + seams + [ang(xs[-1]) + 40]
    lk, r, th = split(c, m, centre, seams)
    return lk

SPIKES_S = [(35.0, 3.6, 28.6, 37.0), (39.4, 4.0, 33.0, 28.6), (45.0, 3.4, 42.4, 24.6), (49.6, 2.8, 50.6, 27.4), (54.0, 3.8, 57.4, 24.2), (59.0, 3.6, 65.6, 31.6)]
TRIS_N = [((30.4, 49.0), (31.8, 42.6), (20.8, 45.4)), ((31.6, 43.4), (34.4, 38.0), (21.6, 33.0)), ((33.0, 39.4), (37.0, 36.6), (26.0, 28.6)),
          ((57.4, 36.4), (61.4, 38.2), (66.0, 27.4)), ((61.0, 38.0), (64.0, 43.0), (69.4, 31.0)),
          ((64.2, 43.4), (65.4, 49.0), (69.6, 47.6))]   # (from behind: tufts out at the sides, their bases along the skull, clear of the overhead
# tools; round 3 dropped the tall one in the middle, which lay along their hafts; three short tufts lie on the back of the crown instead)
SPIKES_W = [(40.4, 3.2, 38.4, 29.6), (43.6, 3.8, 40.2, 25.0), (49.0, 3.0, 48.6, 26.4), (53.6, 3.8, 57.0, 24.0), (58.8, 3.4, 65.0, 28.6), (63.0, 3.2, 70.6, 37.8)]
def spiky(F):
    c = HC(F)
    m0 = c.shell(2.0, 0.9)
    if c.fac in ('S', 'N'):
        crown = lambda x: 38.0 + 0.012 * (x - 48) ** 2; items = SPIKES_S
        hl = [(29, 54), (31.4, 53.2), (32.4, 49.2), (34.2, 45.8), (37.2, 44.6), (39.8, 45.4), (42.6, 44.0), (45.6, 45.0), (48.4, 43.8), (51.4, 44.8),
              (54.4, 43.8), (57.4, 45.0), (60.2, 45.4), (62.6, 48.2), (63.8, 51.2), (64.6, 53.2), (67, 54)] if c.fac == 'S' else \
             [(28, 56), (31, 60.4), (35, 63.6), (40, 65.6), (44, 66.6), (48, 67.0), (52, 66.6), (56, 65.6), (61, 63.6), (65, 60.4), (68, 56)]
        sp = spikes(c, crown, items) if c.fac == 'S' else HX.union([HX.tri(c, b0, b1, t) for b0, b1, t in TRIS_N])
        m = (m0 | sp) & ~hole_front(c, hl); centre = (48, 50)
        if c.fac == 'N': items = [((b0[0] + b1[0]) / 2, 0, 0, 0) for b0, b1, t in TRIS_N]; crown = lambda x: 40.0 + 0.02 * (x - 48) ** 2
    else:
        crown = lambda x: 37.0 + 0.010 * (x - 52) ** 2; items = SPIKES_W
        m = (m0 | spikes(c, crown, items)) & ~hole_side(c, [(32.4, 45.0), (35.4, 44.0), (38.4, 45.0), (41.6, 44.2), (44.4, 45.6), (45.8, 49.6), (46.6, 53.6),
                       (48.4, 53.8), (49.6, 51.2), (53.0, 50.2), (56.8, 50.4), (58.6, 52.8), (59.6, 56.4), (61.4, 59.2), (64.0, 60.2), (67, 60.4)]); centre = (51, 50)
    lk = put(c, tufts(c, m, items, crown, centre), cmask=c.below(29.0) & c.above(42.0), dome_with=m)
    if c.fac == 'N':   # (round 3: three short tufts lying on the back of the crown, pointing down and out at different angles, inside its
        # outline (clear of the overhead tools' path), so from behind it is not a smooth dome with a rim of spikes: each a lit point with
        # its shadow under it on the dome)
        tt = [HX.tri(c, b0, b1, t) & m for b0, b1, t in [((37.6, 39.6), (43.4, 37.8), (33.6, 48.6)), ((46.0, 38.2), (51.6, 38.8), (47.4, 49.4)),
                                                        ((54.4, 40.6), (59.8, 43.0), (61.4, 51.6))]]
        tt = [q for q in tt if q.sum() >= 4]; tu = HX.union(tt)
        below = (np.roll(tu, 1, 0) | np.roll(np.roll(tu, 1, 0), 1, 1) | np.roll(np.roll(tu, 1, 0), -1, 1)) & ~tu & m
        p = Part('hair', below, MAT, n_dome(m, R=2.0, f=0.5), 51.3, contour=0, mincl=2, pattern=np.where(below, -9, 0), cap=2)
        p.nocontour = ('hair',); c.parts.append(p)
        lk += put(c, tt, z=51.32, R=2.0, wd=0.6, crease=0, under=None, bias=0.3)
    shine(c, lk, arc(c, centre[0], 50, 13.4, 3.0, -160, -70))
    done(F, c)

# ---------------------------------------------------------------- 9 Shaggy: choppy layers with lift at the crown, a long fringe swept to one
# side and kept off the brows, and big flicks out at the collar (b1 critic: they must show at 1x, apart from the bob)
def shaggy(F):
    c = HC(F)
    if c.fac == 'S':
        side = c.poly([(30.4, 48), (29.2, 54), (29.4, 59.4), (30.4, 63.0), (30.6, 66.8), (31.6, 65.2), (32.6, 67.0), (33.8, 62.0), (34.6, 50)]) | \
               c.poly([(65.6, 48), (67.2, 54), (67.0, 59.4), (68.4, 63.4), (70.4, 66.2), (67.4, 66.0), (65.2, 64.6), (63.6, 66.8), (62.2, 62.0), (61.4, 50)])
        m = (c.shell(4.2, 3.0) | side) & ~hole_front(c, [(31.8, 68), (33.6, 58.0), (34.6, 51.0), (36.0, 47.4), (38.6, 46.4), (41.0, 47.6),
                       (43.6, 45.6), (46.4, 47.0), (49.2, 45.0), (52.4, 46.0), (55.4, 44.6), (58.2, 46.2), (60.4, 48.2), (61.6, 51.0), (62.4, 58.0), (64.2, 68)])
        lk, r, th = split(c, m, (58, 24), [-90, 30, 62, 88, 112, 136, 160], swirl=0.3)
        lk = HX.tips(c, lk, r, m, c.above(41) | c.below(60), 2.6, 1.8, 91, th)
    elif c.fac == 'N':
        m = (c.shell(4.2, 3.0) & ~c.poly([(65.6, 50), (80, 50), (80, 70), (63.0, 70), (63.0, 60)])) | c.poly([(29.6, 52), (66.0, 52), (66.0, 55.6), (64.4, 60.0), (63.4, 64.0), (63.0, 66.6), (62.6, 68.6),
                                        (60.4, 72.4), (56.6, 70.2), (52.4, 73.6), (48.4, 71.0), (44.2, 73.8), (40.0, 70.6), (35.6, 73.0), (31.8, 70.4),
                                        (27.0, 71.6), (21.6, 71.8), (23.8, 67.8), (27.2, 63.4), (28.4, 58)])   # (choppy ends to the collar, past
        # the fringe's level hem)
        lk, r, th = split(c, m, (48, 12), [-90, 54, 70, 84, 96, 110, 126])
        lk = HX.tips(c, lk, r, m, c.above(58) | (PX < c.X(30)) | (PX > c.X(66)), 2.6, 1.8, 92, th)
    else:
        m = (c.shell(4.2, 3.0) | c.poly([(48, 44), (64, 39), (69.0, 50), (69.4, 56), (69.6, 60.0), (72.6, 62.6), (75.2, 65.0), (70.8, 65.6), (66.6, 64.8),
                                          (62.6, 65.8), (59.6, 64.4), (57.0, 65.2), (55.0, 61.6)])) & \
            ~hole_side(c, jag([(31.6, 47.0), (34.6, 47.6), (37.4, 46.6), (40.6, 47.4), (43.2, 48.6)], 0.6, 93) + [(44.8, 52.4), (47.2, 56.4), (50.6, 59.4),
                           (53.8, 61.2), (55.8, 63.4), (56.8, 66.4), (57.4, 128)])
        lk, r, th = split(c, m, (58, 18), [-150, -60, 30, 54, 76, 100, 124, 150], swirl=-0.15)
        lk = HX.tips(c, lk, r, m, c.above(41) | (PX > c.X(69)) if not c.mir else c.above(41) | (PX < c.X(69)), 2.6, 1.8, 93, th)
    lk = put(c, lk)
    shine(c, lk, arc(c, 48 if not c.side else 51, 52, 15.8, 3.4, -155, -70))
    done(F, c)

# ---------------------------------------------------------------- 10 Mohawk: a crest from the forehead to the nape, narrow seen front and back
# (a fin edge on) and tall side on, its top ragged; the sides shaved: the skin with dark specks (b1 critic: one value with the crest, it read
# as a pompadour). Narrow front and back so a tool overhead crosses it with the tool showing either side, never sits on its tip
def segs(c, m, ys):
    """a crest cut across its length into clumps at the rows ys (the head's), each boundary slanted"""
    y = PY - c.hy; out = []; e = [-99] + list(ys) + [999]
    for k in range(len(e) - 1):
        q = m & (y >= e[k]) & (y < e[k + 1])
        if q.sum() >= 4: out.append(q)
    return out

FAN = [(43.6, 44.6), (43.0, 38.4), (40.6, 35.6), (39.2, 31.6), (39.6, 27.6), (42.0, 29.4), (43.4, 25.6), (45.4, 28.4), (47.0, 23.8), (48.8, 27.6),
       (50.6, 24.0), (52.2, 28.2), (54.0, 27.4), (55.2, 30.2), (57.0, 29.2), (56.8, 31.8), (55.2, 34.8), (53.0, 38.0), (52.4, 44.6)]
# (front and back: the crest's locks fanning out at the top, 16 px across, its top a row of points; an axe, pick or hoe overhead crosses it
# or sits behind its broad top, never on a tip; locks running UP, not banded across, so it reads as hair, not a handle)
def mohawk(F):
    c = HC(F)
    if c.fac == 'S':
        sh = c.shell(1.0, 0.6) & ~hole_front(c, [(29, 54), (31.4, 53.4), (32.4, 49.6), (34.0, 46.4), (36.8, 44.6), (40.4, 44.0), (44, 43.8), (48, 43.8),
                                                 (52, 43.8), (55.6, 44.0), (59.0, 44.8), (61.6, 47.2), (63.4, 50.4), (64.6, 53.4), (67, 54)])
        col = c.poly(FAN)
        lk, r, th = split(c, col, (48, 52), [-150, -114, -102, -92, -82, -72, -60, -30])   # (locks fanning up from the strip)
        band = ray(c, (48, 52), -103.0, 2.4, 10, 26)
    elif c.fac == 'N':
        sh = c.shell(1.0, 0.6) & ~hole_front(c, [(28, 56), (31, 60.4), (35, 63.4), (40, 65.4), (44, 66.2), (48, 66.6), (52, 66.2), (56, 65.4), (61, 63.4),
                                                 (65, 60.4), (68, 56)])
        col = c.poly([(43.6, 66.6), (43.0, 58.0), (44.2, 50.0), (43.4, 44.0)] + FAN[1:-1] + [(52.6, 44.0), (51.8, 50.0), (53.0, 58.0), (52.4, 66.6)])
        lk, r, th = split(c, col, (48, 60), [-150, -110, -100, -92, -84, -76, -66, -30])
        band = ray(c, (48, 60), -100.5, 2.4, 14, 34)
    else:
        sh = c.shell(1.0, 0.6) & ~hole_side(c, [(33.0, 45.4), (36.4, 44.6), (39.8, 44.4), (42.8, 45.0), (45.0, 47.0), (46.2, 50.6), (46.8, 54.0),
                       (48.6, 54.2), (49.8, 51.6), (53.0, 50.6), (56.8, 50.8), (58.6, 53.0), (59.6, 56.6), (61.4, 59.4), (64.0, 60.4), (67, 60.6)])
        fin = [(37.0, 44.8), (36.2, 40.4), (35.6, 35.0), (36.4, 29.6), (38.6, 23.2), (40.2, 28.6), (43.4, 24.6), (44.6, 29.6), (48.6, 26.6), (49.4, 31.0),
               (53.4, 29.2), (54.0, 33.0), (58.0, 32.6), (58.4, 36.0), (62.0, 36.4), (61.8, 39.6), (65.0, 41.6), (63.8, 44.6), (66.0, 48.0), (64.4, 50.6),
               (65.4, 55.0), (63.6, 57.2), (62.6, 52), (61.0, 43), (57, 38.6), (50, 37.0), (43, 37.8), (39.8, 40.4), (38.8, 45.0)]   # (STANDARD 7:
        # tallest over the brow, falling away in points over the crown to the nape)
        col = c.poly(fin)
        lk, r, th = split(c, col, (54, 52), [-170, -134, -112, -92, -72, -52, -30, 10])
        band = arc(c, 52, 50, 19.6, 2.6, -150, -80)
    sh &= ~col
    specks(c, sh & (c.above(50.0) if c.side else np.ones((H, W), bool)), seed=11, every=7.0 if c.fac != 'N' else 13.0)   # (from behind the
    # scalp is a wide area: sparser there)
    lk = put(c, lk, R=2.4, cmask=c.below(0.0), crease=-1, crease2=False, bias=0.16)   # (lighter than the wood of a haft)
    shine(c, lk, band & HX.union(lk))
    done(F, c)

# ================================================================ batch 2
def clumps(c, spec, region=None):
    """curl clumps: discs at hand-placed centres (x, y, r) in the head's space, later ones over earlier ones, each its own lock"""
    out = []
    for x, y, r in spec:
        m = c.ell(x, y, r, r * 0.92)
        if region is not None: m &= region
        if m.sum() >= 5: out.append(m)
    return out

def put_clumps(c, lk, z=51, seed=1, mat=MAT):
    """each clump a rounded ringlet bundle under one shine arc (LESSONS 1b: big clumps under one shine read as curls; even discs
    each outlined read as grapes): no outline between clumps, a dark crease under each where it lies over the next"""
    mm = HX.union(lk); cx = 47 if c.fac == 'S' else 49 if c.fac == 'N' else 50; band = band_of(c, cx, mm)
    g = c.nell(cx, 48, 22, 24, 0.7); rng = np.random.RandomState(seed)
    for i, q in enumerate(lk):
        lo = q & ~np.concatenate([q[1:], np.zeros((1, W), bool)])   # (its lowest row in each column: the crease)
        p = Part('hair', q, mat, n_dome(q, R=3.4, f=0.9) + g, z + i * 0.001, contour=1, mincl=4, pattern=np.where(lo, -2, np.where(q, band, 0)),
                 bias=0.1 + rng.choice([-1.0, 0.0, 0.6]) * 0.05)
        p.nocontour = ('hair',); c.parts.append(p)
    return mm

def ringlets(c, spec, region=None):
    """curls drawn out along the fall: tall rounded clumps (round on top, longer than wide)"""
    out = []
    for x, y, r in spec:
        m = c.ell(x, y, r * 0.85, r * 1.2)
        if region is not None: m &= region
        if m.sum() >= 5: out.append(m)
    return out

def ring(cx, cy, rx, ry, a0, a1, n, rad, jit=0.6, seed=1):
    rng = np.random.RandomState(seed); out = []
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * k / max(1, n - 1)); r = rad * (0.85 + 0.3 * rng.rand())
        out.append((cx + rx * math.cos(a) + jit * (rng.rand() - .5), cy + ry * math.sin(a) + jit * (rng.rand() - .5), r))
    return out

BIG_CAP = 3   # (batch 2: the clumps' own light a step lower again, so the one crescent stands two steps over them at 1x)
def bigput(c, lk, r, r0=7.0, **kw):
    """batch 2's clumps: two to five BIG locks, each with its own volume (lit on its top left), a dark crease two px wide along most of
    each seam (from r0 px out from where the locks part, so the roots merge), so each clump reads at 1x (the b1 r3 critique: still a
    smooth single-volume helmet)"""
    kw.setdefault('wd', 0.75); kw.setdefault('R', 4.6); kw.setdefault('lb', 0.06); kw.setdefault('cap', BIG_CAP)
    kw.setdefault('cmask', r > r0)
    return put(c, lk, crease=-2, crease2=True, **kw)

def bold(c, cx=None, cy=52, r=15.4, w=5.0):
    """batch 2's shine: one BOLD crescent (5 px at its middle, a long arc), the shape Stardew tells a cut by at 1x with its outline (the
    b1 r2 critique: the clumps and shine read too small at 1x)"""
    return arc(c, cx if cx is not None else (48 if not c.side else 51), cy, r, w, -165, -55)

SWOOP_SIDE = [(36.4, 48.6), (39.6, 47.0), (42.6, 46.8), (45.0, 48.8), (46.4, 52.2), (47.6, 56.0), (49.6, 58.6), (52.0, 59.4), (54.6, 60.0), (55.6, 63.0),
              (56.2, 128)]   # (side on the swoop's hair covers the ear's top and falls behind the jaw corner: the swept cut is short there)
SWOOP_BACK = lambda c: c.poly([(48, 44), (62, 40), (67.6, 50), (67.2, 56), (65.2, 60.0), (62.4, 62.6), (59.8, 62.0), (57.6, 63.6), (55.6, 61.0)])   # (the
# back short, tapered to the nape as from behind)
SWOOP_NAPE = lambda c: c.poly([(54.0, 65.6), (57.6, 67.0), (61.0, 66.2), (64.4, 63.6), (67.4, 60.2), (80, 59), (80, 100), (54, 100)])   # (side on the
# back tapers to the nape, as the V from behind: the fringe's back is full to the nape)
# ---- 11 Swoop: a long fringe swept from a part on the left across the forehead in one wave, its lowest point over the right brow (2 px
#      over it), the wave standing a little out over the right temple; the sides and back short
def swoop(F):
    c = HC(F)
    if c.fac == 'S':
        sw = c.poly([(57.6, 37.6), (60.2, 41.4), (57.0, 43.8), (52.0, 44.6), (47.0, 45.2), (42.6, 45.8), (39.2, 46.6), (36.2, 47.4), (32.6, 47.4),
                     (29.4, 45.6), (28.4, 42.4), (30.0, 39.0), (34.0, 35.8), (41.0, 33.0), (50.0, 32.6)])   # (the wave stands out over the right temple)
        m = (c.shell(3.4, 1.6) | sw) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.6, 50.4), (33.8, 48.4), (36.0, 47.6), (39.0, 47.4), (42.4, 46.6),
                     (46.0, 45.4), (49.6, 44.2), (53.0, 43.2), (56.2, 42.6), (58.8, 43.4), (61.0, 45.6), (62.8, 49.0), (63.8, 52.0), (64.6, 55.0), (67, 56)])
        # (one long diagonal: high at the part, the forehead clear there, down to its lowest point over the right brow)
        lk, r, th = split(c, m, (60, 30), [100, 128, 156, 300], swirl=0.55)
        lk = HX.tips(c, lk, r, m, c.above(44), 2.4, 1.4, 111, th)
    elif c.fac == 'N':   # (its own back: the long top swept over to the right in one wave that crests over the right temple, the
        # locks sweeping up to it from the left; the back tapered short to a point at the nape, the neck clear either side)
        crest = c.poly([(44.0, 31.0), (52.0, 28.2), (59.6, 28.4), (65.4, 31.6), (68.0, 37.0), (67.6, 42.6), (63.0, 40.0), (56.0, 36.0), (48.0, 34.0)])
        m = (c.shell(3.4, 2.0) | crest) & ~hole_front(c, [(28, 54), (30.4, 56.6), (33.6, 59.4)] + jag([(37.4, 61.6), (41.0, 63.6), (44.4, 65.6),
                     (48.0, 67.6), (51.6, 65.6), (55.0, 63.6), (58.6, 61.6)], 0.6, 112) + [(62.4, 59.4), (65.6, 56.6), (68, 54)])
        lk, r, th = split(c, m, (66, 34), [110, 140, 168, 300], swirl=0.6)
        lk = HX.tips(c, lk, r, m, c.above(60), 1.8, 1.2, 112, th)
    else:
        if c.mir:   # (E: the part's side, the hair combed up and away from it)
            lift = c.poly([(37.0, 44.0), (37.0, 38.6), (39.6, 34.0), (44.8, 30.4), (51.0, 30.0), (56.0, 32.6), (50.0, 37.0), (42.0, 41.0)])
            m = (c.shell(3.4, 2.6) | SWOOP_BACK(c) | lift) & ~hole_side(c, [(36.4, 47.2), (39.6, 46.2), (42.6, 46.8)] + SWOOP_SIDE[3:]) & ~SWOOP_NAPE(c)   # (the swept
            # top lifting away from the part)
            m |= c.poly([(37.4, 44.0), (37.6, 39.0), (40.0, 35.0), (44.4, 31.6), (50.0, 31.0), (52.0, 36.0), (44.0, 40.0), (40.0, 44.6)]) & ~hole_side(c, [(36.4, 46.4),
                           (39.6, 46.2), (42.6, 46.8), (45.0, 48.8), (46.4, 52.2), (47.2, 55.8), (49.0, 56.0), (50.2, 53.2), (53.0, 52.0), (56.6, 52.2),
                           (58.4, 54.4), (59.6, 58.4), (61.2, 61.2), (64.0, 62.6), (67, 63.0)])   # (the swept top lifting away from the part)
            lk, r, th = split(c, m, (46, 44), [-160, -100, -40, 60])
        else:       # (W: the wave over the brow, its tip curling down at the temple)
            wave = c.poly([(36.6, 50.6), (35.2, 47.4), (35.0, 44.0), (35.6, 40.0), (36.6, 37.6), (38.6, 34.8), (42.6, 32.0), (48.0, 31.6), (46.0, 36.0),
                           (41.6, 39.4), (39.0, 43.6), (38.6, 47.8)])   # (its upper front a px back: 2 px clear of the raised axe's and pick's heads)   # (the long fringe curving down over the brow's front to its lowest point: the swept cut's is combed up)
            m = (c.shell(3.4, 2.6) | wave | SWOOP_BACK(c)) & ~hole_side(c, SWOOP_SIDE) & ~SWOOP_NAPE(c) | wave
            lk, r, th = split(c, m, (62, 34), [-120, 20, 150, 186], swirl=-0.45)
        lk = HX.tips(c, lk, r, m, c.above(44), 2.4, 1.6, 113, th)
    lk = bigput(c, lk, r)
    shine_one(c, lk, bold(c))
    done(F, c)

# ---- 12 Curly: medium curls, the silhouette the clumps' bumps 3-4 px out, the fringe's curls ending over the brows, the sides behind
#      the jaw; each curl a round clump creased under, one shine broken across them (LESSONS 1b: big clumps under one shine read as curls,
#      even outlined discs as grapes)
def crescents(c, spec, mass, r0=0.55, r1=0.85, a0=10, a1=170):
    """curl marks: under each curl a dark crescent (its lower edge, the arc from a0 to a1 degrees, below its middle) on the one mass, so
    overlapping round curls read without each being its own outlined dome (a pine cone, grapes)"""
    pat = np.zeros((H, W), int)
    for x, y, r in spec:
        cx, cy = c.hp(x, y); u, v = PX - cx, PY - cy; rr = np.hypot(u / (r * 0.85), v / (r * 1.2)); a = np.degrees(np.arctan2(v, u))
        pat = np.where(mass & (rr > r0) & (rr < r1) & (a > a0) & (a < a1), -1, pat)
    return pat

def curl_put(c, spec, face, under_y=58.0, seed=1):
    lk = [q & ~face for q in ringlets(c, spec)]; lk = [q for q in lk if q.sum() >= 6]
    u = HX.union(lk); mass = ndi.binary_fill_holes(u | ndi.binary_closing(u, structure=np.ones((3, 3), bool))) & ~face   # (no pinholes or 1 px
    # slits between curls: each drew its own outlined ring)
    out = put(c, [mass], R=5.0, wd=0.5, under=c.below(under_y), seed=seed, extra=crescents(c, spec, mass, 0.45, 0.9))   # (each curl's crescent
    # 2 px wide, so it reads at 1x)
    return out, mass

def big_curls(c, spec, face, base=None, seed=1, clip=None, cap=BIG_CAP, under_mass=-1):
    """b2 r2 curls (the r1 critique: mottled noise under a soft broken light): a few BIG round clumps, listed back to front, each its
    own volume, lit on its top and a step darker on its underside (the lower rim), creased where it lies on the one behind; under them
    the mass they make, holes and slits closed, a step darker (the shadow between curls). -> (clumps, the mass)"""
    lk = [c.ell(x, y, rx, ry) & ~face & (clip if clip is not None else True) for x, y, rx, ry in spec]; lk = [q for q in lk if q.sum() >= 8]
    u = HX.union(lk) | (base if base is not None else np.zeros((H, W), bool))
    mass = ndi.binary_fill_holes(u | ndi.binary_closing(u, structure=np.ones((3, 3), bool))) & ~face
    put(c, [mass], z=51.03, R=4.0, wd=0.5, under=None, crease=0, bias=0.0, lb=0.0, extra=np.full((H, W), under_mass), cap=BIG_CAP)   # (over the
    # ear's 51: at 51.0 the paste's depth cut gave it to the ear)
    under = np.zeros((H, W), int)
    for (x, y, rx, ry), q in zip(spec, lk):
        cx, cy = c.hp(x, y); rr = np.hypot((PX - cx) / rx, (PY - cy) / ry)
        under = np.where(q & (rr > 0.62) & (PY > cy + 0.25 * ry), -1, under)   # (its underside: the lower rim a step down)
    out = put(c, lk, z=51.06, R=3.6, wd=0.9, under=None, crease=-2, crease2=True, cmask=np.ones((H, W), bool), extra=under, seed=seed, lb=0.08,
              cap=cap)
    return out, mass

def curly(F):
    c = HC(F)
    if c.fac == 'S':   # (a lumpy, uneven outline: seven clumps of different sizes, the fringe's two curls over the brows)
        spec = [(41.8, 35.0, 7.4, 7.6), (55.4, 34.6, 7.0, 7.4), (34.8, 43.6, 5.6, 6.2), (61.8, 42.4, 5.4, 6.0), (31.8, 51.4, 4.6, 6.4),
                (64.6, 52.2, 4.4, 6.2), (47.8, 44.6, 7.8, 3.8)]   # (the top two big curls with a dip between them on the middle line, where
        # the raised tools' heads pass: one curl there stood in a column with them)
        face = hole_front(c, [(31.2, 64), (32.0, 58.0), (33.0, 52.6), (34.6, 48.6), (37.6, 46.4), (41.0, 47.0), (44.0, 45.8), (47.4, 46.6), (50.6, 45.6),
                              (54.0, 46.6), (57.4, 46.0), (60.0, 47.8), (62.0, 51.0), (63.2, 56.0), (64.4, 64)])
    elif c.fac == 'N':   # (its own back: curls tumbling over the nape in three clumps, the hem uneven)
        spec = [(41.4, 34.0, 7.6, 8.0), (55.2, 34.0, 7.4, 8.0), (48.4, 32.6, 6.0, 7.4), (48.0, 47.0, 11.6, 7.4),
                (37.0, 59.4, 5.8, 5.6), (47.8, 63.0, 6.4, 5.8), (58.4, 60.2, 6.0, 5.2)]   # (the crown's three curls high and broad: a raised hoe
        # or axe behind them is hidden or crosses them, never peeks over a dip)
        face = c.below(69.6)
    else:   # (side on: the crown's curls, one over the ear, two tumbling down the back over the nape)
        spec = [(41.6, 38.6, 5.8, 4.8), (50.0, 33.4, 7.8, 6.0), (60.6, 36.6, 7.4, 6.8), (54.4, 48.2, 6.8, 6.4), (66.0, 46.6, 5.8, 7.0),
                (62.4, 57.8, 6.2, 5.8)]
        face = hole_side(c, [(33.4, 46.4), (36.2, 45.0), (39.0, 45.8), (41.8, 44.8), (44.4, 46.6), (45.8, 50.0), (47.6, 54.0), (50.6, 57.2), (54.0, 59.4),
                             (56.6, 61.0), (58.0, 63.6), (59.0, 128)])
    lk, mass = big_curls(c, spec, face, base=c.shell(2.6, 2.0) & ~face, seed=123)
    shine_one(c, lk, bold(c, cy=50, r=16.0))
    done(F, c)

# ---- 13 Afro: a big SMOOTH round mass with a scalloped edge (curly's outline is lumpy and uneven), balanced over the skull side on,
#      the forehead and the ears' lobes clear; nine round masses in it, each lit on top with a dark underside, one crescent over them
def scallops(c, cx, cy, rx, ry, n, r, a0=0, a1=360):
    return [c.ell(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n)), r, r)
            for k in range(n)]

def afro(F):
    c = HC(F)
    clip = None
    if c.fac in ('S', 'N'):
        cx, cy, rx, ry = 50.6, 42.2, 21.0, 16.2   # (front on as big as it is side on, well past curly's outline at the sides (b2 r2 critic: it
        # read as curly front on); its top a shallow crown over the middle, low enough that a raised axe or pick head behind it shows 6
        # rows and a third of its height, never a nub over the dome (b2 r3 critic): a wide round, its shoulders full)
        face = hole_front(c, [(30.4, 64), (31.6, 58.0), (32.6, 52.0), (34.6, 47.6), (38.0, 45.0), (42.0, 44.2), (48, 43.8), (54.0, 44.2), (58.0, 45.0),
                              (61.4, 47.6), (63.4, 52.0), (64.4, 58.0), (65.6, 64)]) if c.fac == 'S' else c.below(71.0)
        spec = [(50.2, 31.0, 8.6, 5.0), (37.0, 35.0, 7.4, 6.0), (63.6, 35.0, 7.4, 6.0), (31.6, 46.0, 5.4, 6.6), (68.4, 45.6, 5.8, 6.8),
                (43.0, 40.6, 7.4, 5.6), (57.4, 40.6, 7.4, 5.6)]
        spec += [(37.4, 55.4, 6.8, 6.2), (49.8, 53.4, 7.6, 6.4), (62.0, 55.4, 6.8, 6.2),
                 (40.0, 63.4, 5.8, 5.4), (49.6, 64.4, 6.2, 5.2), (59.2, 63.4, 5.8, 5.4)] if c.fac == 'N' else []   # (from behind the hem down
        # to curly's nape height in a row of scallops: a level dark band at the nape read as a cap; b2 r4 critic)
        if c.fac == 'S':   # (front on centred over the face (2 px left of the back's round: r3 sat to the right, lopsided); its left side
            # cut on a slant 2 px clear of the rod held upright beside the head as it leans toward it (the rod's power, 2-3 px left), the
            # top of that side reaching out past the rod's line, its lower part 2 px in from the club held there at the strike's wind-up)
            cx -= 2.0; spec = [(x - 2.0, y, a, b) for x, y, a, b in spec]
            face = face | c.poly([(0, 30), (21.0, 30), (24.4, 40), (28.4, 44.0), (29.2, 60), (0, 60)])
        else:
            face = face | c.poly([(96, 28), (72.0, 28), (69.6, 36), (69.6, 70), (96, 70)])   # (and its right edge 2 px clear of the rod held
            # upright there: the rod is on the wearer's right, the same side as front on)
    else:   # (side on round over the crown and the brow, centred over the skull: it tilted back and sat low, a bouffant (r3), then
        # sat swept back with 10 px clear before the raised axe (r4))
        cx, cy, rx, ry = 50.6, 41.4, 17.8, 16.6
        face = hole_side(c, [(36.4, 44.6), (39.0, 44.0), (41.8, 44.8), (44.4, 46.6), (45.8, 50.0), (47.6, 54.0), (50.6, 57.6), (54.0, 60.4), (57.0, 62.4),
                             (59.0, 64.6), (60.0, 128)])
        spec = [(49.6, 30.0, 8.4, 5.6), (60.6, 33.6, 7.0, 6.4), (39.8, 34.4, 6.4, 5.8), (66.0, 44.6, 5.2, 7.0), (52.4, 40.6, 7.6, 6.2),
                (61.0, 53.6, 6.6, 5.8), (49.0, 51.6, 5.8, 5.0), (41.6, 42.6, 5.0, 4.8)]
        face = face | c.poly([(0, 30), (36.0, 30), (37.4, 36), (37.4, 44.6), (0, 44.6)])   # (the brow's front where it was: the raised
        # axe's and pick's heads in the wind-up's last frame and the rod held up before the face pass 2 px in front of it)
    big = c.ell(cx, cy, rx, ry)
    if c.fac == 'S':   # (front on the outline a smooth round ringed with small even scallops, the clumps inside it: they poked out
        # unevenly, lumpy, curly's outline, with a dip at the top's middle; b2 r4 critic)
        edge = HX.union(scallops(c, cx, cy, rx - 0.5, ry - 0.5, 16, 2.3)) | big; clip = edge
    else:
        edge = HX.union(scallops(c, cx, cy, rx - 0.6, ry - 0.6, 13 if c.fac == 'N' else 8, 2.6, -30 if c.fac == 'N' else -105,
                                 210 if c.fac == 'N' else 105)) | big   # (the edge a ring of small even scallops on a smooth round;
        # from behind the top left smooth: a raised tool's corner peeked through a notch; side on the front over the brow smooth, 2 px
        # clear of the raised axe, pick and rod: a scallop there came 1 px off them)
    lk, mass = big_curls(c, spec, face, base=edge & ~face, seed=131, clip=clip, cap=BIG_CAP - 1, under_mass=0)   # (the curls' own light a step lower:
    # at 1x two or three lit curl tops read as shines; b2 r4 critic)
    shine_one(c, lk + [mass], arc(c, cx - 1.6, cy - 0.6, ry - 4.0, 5.0, -162, -100))   # (ONE bold crescent on the dome's upper left, reading at
    # 1x: a long band across the brow read as a pompadour)
    done(F, c)

def waves(c, m, y0=48.0, period=7.0, amp=2.4, k=6.0, phase=0.0):
    """wavy hair's crests: bands across the fall, a step lighter on each crest and a step darker in each trough, undulating along the
    head (locked to it); from the row y0 down"""
    hx = ((W - PX) - c.ox if c.mir else PX - c.ox); y = PY - c.hy
    w = np.sin(2 * np.pi * (y + phase + amp * np.sin(hx / k)) / period)
    return np.where(m & (y >= y0), np.where(w > 0.55, 1, np.where(w < -0.6, -1, 0)), 0)

def lock_waves(c, lk, y0, period=7.0):
    """the waves per lock, each lock's crests half a wave off its neighbour's (one band straight across the back read as a stacked
    helmet: the b2 r1 cold read)"""
    out = np.zeros((H, W), int)
    for i, q in enumerate(lk): out = np.where(q, waves(c, q, y0, period, phase=(i % 2) * period / 2), out)
    return out

# ---- 14 Wavy: chin-to-collar waves from a middle part, the locks swinging in S-curves (the seams curved), the sides behind the jaw
def wavy(F):
    c = HC(F)
    if c.fac == 'S':   # (a full top from the middle part, the sides swinging out in two waves and ending at the collar: the lob's
        # curtains are sleek and straight to the collarbone. Its right side (the screen's left) is tucked close, within 4 px of the head:
        # the club held up beside it at the strike's wind-up lay along a wave there)
        side = c.poly([(30.4, 50), (28.8, 55), (27.8, 60.4), (29.4, 63.6), (31.2, 67.8), (32.8, 70.0), (33.4, 68.6), (33.8, 66.0), (33.4, 60.0), (34.8, 54),
                       (34.8, 50)]) | \
               c.poly([(65.6, 50), (69.0, 55), (71.0, 60.4), (69.6, 64.6), (71.4, 69.0), (68.2, 71.4), (65.0, 69.4), (62.2, 66.0), (62.6, 60.0), (61.2, 54),
                       (61.2, 50)])
        m = (c.shell(4.0, 2.8) | side) & ~hole_front(c, [(31.6, 72), (33.8, 64.0), (34.0, 56.0), (34.8, 50.2), (37.2, 46.4), (41.0, 44.6), (45.4, 44.0),
                     (47.6, 43.0), (50.4, 44.0), (54.8, 44.6), (58.6, 46.4), (61.0, 50.2), (61.8, 56.0), (62.0, 64.0), (64.2, 72)])
        lk, r, th = split(c, m, (48, 26), [-90, 38, 74, 106, 142], swirl=0.9)
        lk = HX.tips(c, lk, r, m, c.above(56), 2.6, 1.8, 141, th)
    elif c.fac == 'N':   # (its own back: four wavy locks to the shoulders, the sides swinging out and in (not a bell flaring at the
        # hem), each lock ending in its own curled tip, the crests staggered lock to lock)
        m = c.shell(4.4, 2.6) | c.poly([(29.4, 48), (66.6, 48), (67.8, 53), (67.6, 58.0), (66.2, 62.0), (64.0, 65.0), (61.6, 67.6), (59.2, 71.0), (57.6, 76.6),
                                        (56.4, 79.6), (54.4, 80.6), (52.2, 82.0), (48.4, 80.8), (44.4, 82.0), (41.0, 80.6), (38.0, 81.4), (35.4, 79.8), (35.6, 71.0),
                                        (33.6, 67.6), (28.4, 66.0), (23.8, 62.6), (21.8, 58.0), (24.0, 52.6)])   # (the waves full over the left ear (the
        # screen's left from behind: the side that swings out front on, the screen's right there), tucked close over the right, swinging
        # in under them to the shoulders, a scalloped hem inside the head's width, each lock's end its own scallop: a bell is widest at
        # its hem. Under the ears 2 px clear of the club held down at the side at the strike's follow-through and of the rod)
        lk, r, th = split(c, m, (48, -10), [-90, 78, 85, 95, 102], wig=(2.4, 16.0))
        # (no tips trimmed: the scallops are the ends, and the hem stays over the collar, no gap at the neck for a tool to show through)
    else:
        m = (c.shell(3.6, 2.4) | c.poly([(48, 44), (64, 40), (71.4, 48.6), (69.0, 55.6), (73.8, 62.0), (70.4, 68.0), (74.4, 74.0), (71.4, 80.0), (65.6, 78.4),
                                          (62.0, 81.0), (58.6, 77.0), (56.6, 72.0), (55.0, 66.0)])) & \
            ~hole_side(c, [(32.8, 46.8), (36.4, 45.8), (39.8, 45.0), (42.8, 46.0), (45.0, 48.6), (46.6, 52.6), (48.6, 56.8), (51.6, 59.8), (54.4, 61.8),
                           (56.2, 64.4), (57.0, 67.0), (57.6, 128)])
        lk, r, th = split(c, m, (58, 22), [-150, 40, 90, 140], swirl=0.6)
        lk = HX.tips(c, lk, r, m, c.above(46), 2.6, 1.8, 143, th)
    lk = bigput(c, lk, r, under=c.below(68.0) if c.fac == 'N' else c.below(64.0) if c.fac == 'S' else 'auto', extra=None if c.fac == 'N' else waves(c, m, 50.0 if c.fac != 'S' else 54.0))   # (from behind the waves are the S-curved seams and the scalloped hem: bands across read as a stacked helmet)
    shine_one(c, lk, bold(c))
    done(F, c)

# ---- 15 Bob: chin length from a side part on the left, its ends rounded under and tucked behind the jaw corner (round 1's shape,
#      redrawn in clumps); a level hem, apart from the shaggy's flicks and the fringe's steps
def bob(F):
    c = HC(F)
    if c.fac == 'S':
        side = c.poly([(30.6, 52), (29.6, 60), (30.8, 65.6), (33.6, 69.2), (36.6, 70.4), (38.0, 64)]) | c.poly([(65.4, 52), (66.4, 60), (65.8, 66.4),
                      (63.4, 69.6), (59.4, 70.4), (58.0, 64)])
        m = ((c.shell(3.2, 2.4) & c.above(58)) | side) & ~(hole_front(c, [(31.8, 58), (32.4, 53.6), (34.0, 49.4), (37.0, 46.4), (41.0, 44.6), (45.4, 44.0),
                     (49.6, 42.6), (53.0, 43.0), (56.8, 45.0), (60.0, 48.6), (62.0, 53.2), (62.4, 58)]) & c.above(58))
        lk, r, th = split(c, m, (53, 28), [-60, 44, 92, 140], swirl=0.25)
        lk = HX.tips(c, lk, r, m, c.above(66), 1.4, 0.8, 151, th)
    elif c.fac == 'N':   # (its own back: the sides falling straight just clear of the head and turned under, not a bell; the hem
        # arching up to the nape, so the neck shows under the middle (stacked short at the nape, longer at the sides). The corners turn
        # well under, 2 px clear of the club held down at the side behind it)
        m = (c.shell(2.4, 2.0) | c.poly([(29.6, 46), (66.4, 46), (67.8, 52), (68.4, 58), (68.0, 61.0), (66.2, 63.6), (63.6, 66.0), (61.0, 67.6), (35.0, 67.6),
                                         (32.4, 66.0), (29.8, 63.6), (28.0, 61.0), (27.6, 58), (28.2, 52)])) & ~hole_front(c, [(22, 66.4), (27.6, 67.2), (31.0, 68.2), (35.0, 67.0),
                                         (39.2, 65.2), (43.6, 63.8), (48, 63.4), (52.4, 63.8), (56.8, 65.2), (61.0, 67.0), (65.0, 68.2), (68.4, 67.2), (74, 66.4)])
        # (the sides 2 px off the head and straight, not wider than the head's own widest: a bell bulges there)
        lk, r, th = split(c, m, (47, 18), [-90, 74, 92, 109], swirl=0.06)
        lk = HX.tips(c, lk, r, m, c.above(63), 1.6, 1.0, 152, th)   # (each clump's end its own: the hem broken, not one smooth band)
    else:   # (side on an A-line: rounded at the back and turned under at a short nape, the hem sloping down to a front lock that
        # curves forward over the jaw and cheek to the chin, framing the face (the fringe and shaggy end at the nape and behind the jaw,
        # wavy hangs down the back))
        m = (c.shell(3.2, 2.4) | c.poly([(50, 44), (64, 40), (69.0, 47), (71.0, 54), (71.0, 59.6), (69.2, 64.6), (65.6, 67.4), (60.8, 69.4), (56.6, 71.2), (55.2, 75.6), (51.6, 75.8),
                                         (49.6, 71.0)])) & \
            ~hole_side(c, [(33.0, 46.8), (36.6, 46.4), (40.0, 45.6), (43.2, 46.8), (45.6, 49.6), (46.8, 53.8), (48.6, 57.6), (50.6, 60.4), (52.4, 63.0),
                           (51.4, 65.4), (50.0, 68.4), (49.2, 72.0), (49.2, 128)])
        lk, r, th = split(c, m, (56, 30), [-140, 64, 84, 118], swirl=-0.15)   # (four clumps: the back's bulge, the lower back, the lock over the ear to the jaw, the top front)
        lk = HX.tips(c, lk, r, m, c.above(66), 1.4, 0.8, 153, th)
    lk = bigput(c, lk, r, under=None, lb=0.12)   # (no dark band at the hem: the turned-under ends shade on their own; the clumps a touch
    # apart in value so they read)
    shine_one(c, lk, bold(c))
    done(F, c)

# ---- 16 Lob: a long, straight bob to the collarbone from a middle part, the side curtains falling behind the jaw corner, straight ends
def lob(F):
    c = HC(F)
    if c.fac == 'S':
        side = c.poly([(65.4, 50), (66.4, 58), (66.6, 68), (67.0, 83.4), (63.4, 83.4), (63.2, 76.6), (63.0, 69.0), (62.4, 64.0), (61.6, 54.0), (61.2, 50)])
        m = (c.shell(2.6, 1.6) | side) & ~hole_front(c, [(32.0, 80), (33.6, 70.0), (33.8, 60.0), (34.6, 51.2), (36.6, 47.0), (40.6, 44.6), (45.0, 43.8),
                     (47.6, 42.6), (50.6, 43.8), (55.0, 44.6), (59.2, 47.0), (61.2, 51.2), (62.0, 60.0), (62.2, 70.0), (64.0, 80)])
        m &= ~c.poly([(16, 52.6), (29.6, 52.6), (32.4, 55.0), (33.6, 58.0), (33.6, 99), (16, 99)])   # (the wearer's right side tucked behind the
        # ear, its lobe showing: the club raised beside it at the wind-up lay along a curtain there; b2 r2 critic)
        lk, r, th = split(c, m, (48, 22), [-90, 52, 90, 128], swirl=0.05)
        lk = HX.tips(c, lk, r, m, c.above(72), 1.2, 0.8, 161, th)
        top = HX.union(lk)
        lo = [q & c.below(66) for q in lk]; lk = [q & c.above(66) for q in lk]   # (below the jaw the curtains fall in front of the shoulders,
        # under the arms: the rod held across them crosses them, showing them either side, not resting on their ends)
        lk = bigput(c, [q for q in lk if q.sum() >= 4], r)
        put(c, [q for q in lo if q.sum() >= 4], z=43.0, cmask=np.ones((H, W), bool))
    elif c.fac == 'N':
        m = c.shell(3.0, 1.6) | c.poly([(30.4, 52), (65.6, 52), (65.6, 58), (63.0, 63.0), (61.2, 66.6), (60.8, 70), (59.0, 73.6), (58.4, 79.0), (56.0, 80.8), (48, 81.2),
                                        (40.0, 80.8), (37.6, 79.0), (37.0, 73.6), (35.2, 70), (34.8, 66.6), (33.0, 63.0), (30.4, 58)])   # (sleek
        # and straight: the curtains fall straight from the head to the collarbone, a level hem; the wavy's swing out. Its ends at the
        # collarbone, the curtains falling close behind the jaw (2 px clear of the rod and the club where they pass the shoulders))
        lk, r, th = split(c, m, (48, 4), [-90, 78, 90, 102])
        lk = HX.tips(c, lk, r, m, c.above(75), 1.0, 0.6, 162, th)
        lk = bigput(c, lk, r, under=c.below(66))
    else:
        m = (c.shell(3.0, 1.4) | c.poly([(48, 44), (64, 40), (66.8, 50), (66.6, 62), (66.0, 70), (65.6, 80.4), (63.4, 80.6), (62.0, 78.6), (60.6, 72.0), (57.0, 66.0)])) & \
            ~hole_side(c, [(32.8, 46.4), (36.4, 45.4), (39.8, 44.6), (42.8, 45.6), (45.0, 48.2), (46.6, 52.4), (48.6, 56.8), (51.6, 60.0), (54.0, 63.0),
                           (55.4, 67.0), (55.8, 72.0), (56.2, 128)] if not c.mir else
                      [(32.8, 46.4), (36.4, 45.4), (39.8, 44.6), (42.8, 45.6), (45.0, 48.2), (46.6, 52.4), (48.6, 56.8), (50.6, 57.8), (52.6, 56.0),
                       (55.2, 55.4), (57.4, 56.8), (58.6, 59.4), (59.4, 62.6), (60.0, 128)])   # (facing E the wearer's right: tucked behind the ear,
                       # its lobe showing)
        lk, r, th = split(c, m, (60, 8), [-150, 66, 88, 120])
        lk = HX.tips(c, lk, r, m, c.above(71), 1.2, 0.8, 163, th)
        lo = [q & c.below(66) for q in lk]; lk = [q & c.above(66) for q in lk]
        lk = bigput(c, [q for q in lk if q.sum() >= 4], r)
        put(c, [q for q in lo if q.sum() >= 4], z=44.0, cmask=np.ones((H, W), bool))   # (side on, below the jaw it hangs down the back)
    shine_one(c, lk, bold(c))
    done(F, c)

# ---- 17 Mullet: short on top and at the sides (clipped, the ears clear), long at the back to the shoulders (behind the neck: from the
#      front it shows beside the neck)
def mullet(F):
    c = HC(F)
    if c.fac == 'S':
        tail = c.poly([(39.0, 62), (57.0, 62), (58.6, 70.0), (57.6, 77.0), (55.0, 75.6), (52.6, 77.6), (48.0, 76.0), (43.4, 77.6), (41.0, 75.6), (38.4, 77.0),
                       (37.4, 70.0)])   # (front on the long back shows only beside the neck, narrower than the shoulders)
        m = c.shell(3.0, 1.0) & ~hole_front(c, [(29, 54), (31.4, 53.2), (32.4, 49.4), (34.2, 46.2), (37.2, 44.6), (40.6, 45.0), (43.6, 44.0), (46.8, 44.8),
                     (50.0, 43.8), (53.2, 44.6), (56.4, 44.2), (59.4, 45.6), (61.8, 48.0), (63.4, 50.8), (64.6, 53.4), (67, 54)])
        top = m & c.above(48.0)
        lk, r, th = split(c, top, (48, 24), [-90, 62, 112])
        lk = HX.tips(c, lk, r, top, c.above(42), 1.8, 1.2, 171, th)
        clip = m & ~HX.union(lk)
        if clip.sum() > 4: put(c, [clip], z=50.6, R=1.6, bias=0.0, lb=0.0, crease=0, under=None, extra=strokes(c, clip, seed=171) - 1)
        put(c, [tail & ~c.skull], z=29.0, under=None, extra=np.full((H, W), -1), cmask=np.ones((H, W), bool))
        lk = bigput(c, lk, r)
    elif c.fac == 'N':   # (its own back: short and clipped over the ears (the ears clear, the clipped sides a dark band), the
        # long part a tail narrower than the head from the crown's back to the shoulders, its ends flicked out; the lob is full width)
        top = c.shell(2.6, 0.6) & c.above(52) & (np.abs(PX - c.X(48)) <= 11.5)
        clip = c.shell(1.0, 0.6) & c.above(56) & ~top
        tail = c.poly([(37.4, 50), (58.6, 50), (59.0, 56), (58.4, 62), (59.0, 68), (60.0, 73.4), (58.8, 78.4), (56.4, 78.2), (52.4, 79.4), (48, 78.6),
                       (43.6, 79.4), (39.6, 78.2), (36.4, 78.8), (34.6, 73.4), (35.6, 68), (37.0, 62), (36.6, 56)])   # (its flicked ends over the
                       # shirt, flush: a tool behind showed through the notches between them and the shoulders)
        if clip.sum() > 4: put(c, [clip], z=50.6, R=1.6, bias=0.1, lb=0.0, crease=0, under=None, extra=np.where(strokes(c, clip, seed=172, every=4.0, ln=(6, 9)) < 0, -1, -2))   # (long strokes: short ones speckle at 1x)
        m = top | tail
        lk, r, th = split(c, m, (48, 6), [-90, 80, 92, 102], wig=(2.0, 18.0))
        lk = HX.tips(c, lk, r, m, c.above(70), 1.0, 0.6, 172, th)
        lk = bigput(c, lk, r, under=c.below(68))
    else:
        m = (c.shell(3.0, 1.0) | c.poly([(56, 52), (64, 46), (67.4, 54), (68.2, 64), (68.0, 72), (70.2, 78.4), (66.0, 79.0), (62.6, 78.2), (61.0, 72.6),
                                          (59.4, 68.0), (58.6, 62)])) & ~hole_side(c, [(32.8, 45.0), (35.8, 44.0), (38.8, 44.4), (41.8, 44.0), (44.4, 45.6), (45.8, 49.6),
                     (46.6, 53.6), (48.4, 53.8), (49.6, 51.2), (53.0, 50.2), (56.0, 51.0), (57.4, 55.0), (57.8, 128)])
        lk, r, th = split(c, m, (58, 26), [-150, 30, 84, 140], swirl=-0.25)
        lk = HX.tips(c, lk, r, m, c.above(46), 1.4, 0.8, 173, th)
        lk = bigput(c, lk, r, under=c.below(62) & (PX > c.X(58)) if not c.mir else c.below(62) & (PX < c.X(58)))
    shine_one(c, lk, bold(c))
    done(F, c)

# ---- 18 Top knot: everything pulled up smooth into a round knot set high on the back of the crown, off-centre on the WEARER'S RIGHT
#      (b2 r2: on N a crown feature on the midline is boxed in by the locked overhead tools: the axe and pick heads, the hoe's blade and
#      every haft cross the midline over the crown, so a tall crown feature goes off-centre). It keeps that side in every facing: from
#      behind it stands clear over the dome's right shoulder (the screen's right), front on its top shows 3-4 px over the crown's left
#      shoulder (the screen's left), side on it is the near side's knot facing E and peeks over the crown from the far side facing W.
#      A dark wrap at its base, a lit crescent on its top, a shadow under it on the crown; from behind three long strokes sweep up to it.
TK_STROKES = [((36.0, 59.0), (45.0, 48.0), (54.6, 40.2)), ((48.0, 64.6), (52.8, 51.0), (57.0, 41.4)), ((62.4, 59.6), (62.0, 50.0), (60.8, 41.6))]
def tk_strokes(c):
    """the back's three long strokes, from the nape and the sides up to the knot (each two segments: a gentle curve)"""
    m = np.zeros((H, W), bool)
    for a, b_, d in TK_STROKES:
        m |= S.cap_mask(c.hp(*a), c.hp(*b_), 0.7, 0.7) | S.cap_mask(c.hp(*b_), c.hp(*d), 0.7, 0.55)
    return m

def topknot(F):
    c = HC(F)
    kz, wrap, shade, strokes_m = 52.2, None, None, None
    if c.fac == 'S':
        m = c.shell(1.2, 1.0) & ~hole_front(c, [(29, 54), (31.4, 52.4), (32.6, 48.4), (34.4, 44.8), (37.2, 42.4), (40.6, 41.2), (44, 40.6), (48, 40.4),
                                                (52, 40.6), (55.6, 41.2), (59.0, 42.4), (61.6, 45.0), (63.4, 48.6), (64.6, 52.4), (67, 54)])   # (a high
        # clean hairline, the forehead clear: everything swept back, no fringe)
        knot = c.ell(36.0, 37.4, 4.4, 4.2); kz = 49.4; org = (36.6, 38)   # (behind the crown: its top shows over the left shoulder, clear
        # of the raised axe's head and the pick's bars)
        strokes_m = np.zeros((H, W), bool)   # (front on three long strokes sweep up and back from the hairline toward the knot)
        for a, b_, d in (((44.0, 41.0), (40.6, 37.6), (38.0, 36.0)), ((50.6, 41.0), (45.0, 36.4), (40.0, 34.6)), ((57.0, 42.4), (50.0, 36.0), (42.4, 33.6))):
            strokes_m |= S.cap_mask(c.hp(*a), c.hp(*b_), 0.7, 0.7) | S.cap_mask(c.hp(*b_), c.hp(*d), 0.7, 0.5)
    elif c.fac == 'N':
        m = c.shell(1.0, 1.0) & ~hole_front(c, [(28, 54), (31, 58.0), (35, 61.6), (39.6, 63.8), (43.6, 64.6), (46.4, 66.2), (48, 67.0), (49.6, 66.2),
                                                (52.4, 64.6), (56.4, 63.8), (61, 61.6), (65, 58.0), (68, 54)])   # (all of it pulled up sleek: a natural
        # nape hairline, a soft point in the middle (a level line across read as a beanie's edge))
        knot = c.ell(60.0, 35.2, 5.0, 4.8); org = (60.0, 38)   # (bigger, its base sunk on the crown: on a thin stalk it read as a pompom)
        wrap = c.ell(59.6, 39.4, 4.4, 1.2) & ~knot; shade = c.ell(58.6, 41.6, 5.6, 1.8) & ~knot
        strokes_m = tk_strokes(c)
    else:
        m = c.shell(1.2, 1.0) & ~hole_side(c, [(33.0, 45.4), (36.4, 44.4), (39.8, 44.2), (42.8, 44.8), (45.0, 46.8), (46.2, 50.4), (46.8, 54.0),
                     (48.6, 54.2), (49.8, 51.6), (53.0, 50.6), (56.8, 50.8), (58.6, 53.0), (59.6, 56.6), (61.4, 59.4), (64.0, 60.4), (67, 60.6)])
        if c.mir:   # (E: the knot's own side, near us: the whole knot at the back of the crown)
            knot = c.ell(63.6, 36.0, 5.6, 5.2); org = (63, 37)
            wrap = c.ell(61.4, 40.2, 2.6, 3.2) & ~knot; shade = c.ell(59.2, 41.6, 2.8, 3.2) & ~knot
        else:       # (W: the far side, the knot behind the head: only its top over the crown)
            knot = c.ell(62.6, 35.2, 5.0, 4.8); kz = 49.4; org = (62, 37)
    base, r, th = split(c, m & ~knot, org, [-180, -100, -20, 60, 140])   # (combed up smooth: a few long strips to the knot)
    extra = np.zeros((H, W), int)
    if shade is not None: extra = np.where(shade, -1, extra)
    if strokes_m is not None: extra = np.where(strokes_m, -2, extra)
    lk = put(c, base, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, extra=extra, under=None)   # (no darker under-layer: pulled up, a dark
    # band at the nape read as a beanie's brim)
    kl, r2, th2 = split(c, knot, org, [-150, -60, 30, 120])   # (the knot: a twist of three or four clumps)
    kl = put(c, kl, z=kz, R=2.0, wd=0.8, cmask=np.ones((H, W), bool), under=None)
    if wrap is not None and wrap.sum() > 2:
        p = Part('hair', wrap, MAT, n_dome(wrap, R=1.2, f=0.6), 52.4, contour=1, mincl=3, pattern=np.where(wrap, -2, 0)); p.nocontour = (); c.parts.append(p)
    kx, ky = {'S': (36.0, 37.4), 'N': (60.0, 35.2)}.get(c.fac, (63.6, 36.0) if c.mir else (62.6, 35.2))
    shine_one(c, lk, arc(c, 48, 52, 15.0, 3.0, -150, -75)); shine(c, kl, arc(c, kx, ky + 1.0, 3.0, 1.6, -160, -60), z=kz)
    done(F, c)

# ================================================================ batch 3: the long and tied styles (b3 r1, drawn with batch 2's rules:
# two to five big clumps creased 2 px wide, their light capped at the base step, ONE crescent over them; each back its own cut; crown
# features off the middle line on the wearer's side where the raised tools cross it facing N (LESSONS P1f b2 r2), the same side of
# the head in every facing; long ends under the chin judged by BELOW_CHIN)
def behind(c, m, z=29.0, pat=-1, seed=1):
    """a mass behind the body (long hair below the jaw, a tail): the sprite keeps it, the frame cuts it where the neck, torso
    and arms are in front, so from the front it shows beside the neck and over the shoulders"""
    if m.sum() < 4: return
    p = Part('hair', m, MAT, n_dome(m, R=2.4, f=0.8) + c.nell(48 if not c.side else 52, 62, 22, 22, 0.8), z, contour=1, mincl=4, pattern=np.where(m, pat, 0),
             cap=BIG_CAP)
    p.nocontour = ('hair',); c.parts.append(p)

def tie(c, cx, cy, rx=2.4, ry=1.4, z=52.6):
    """a hair tie: a small dark band"""
    m = c.ell(cx, cy, rx, ry)
    p = Part('hair', m, MAT, n_dome(m, R=1.2, f=0.6), z, contour=1, mincl=3, pattern=np.where(m, -2, 0)); p.nocontour = (); c.parts.append(p)
    return m

def rope(c, pts, r, z=51.4, seed=1, braid=False, taper=0.35):
    """a tail or braid along points (x, y) in the head's space: a chain of rounded sections, each its own clump (lit on its top
    left, capped at the base step), a dark crease where one lies on the next; a braid's sections alternate a step lighter with a dark
    chevron each side (LESSONS: braids need a value step and stitches, or read as a rope). -> the whole mask"""
    out = np.zeros((H, W), bool); rng = np.random.RandomState(seed)
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]; rr = r * (1.0 - taper * k / max(1, len(pts) - 1))
        a, b = c.hp(x0, y0), c.hp(x1, y1); m = S.cap_mask(a, b, rr, rr * 0.92)
        lo = m & ~np.concatenate([m[1:], np.zeros((1, W), bool)])   # (its lower rim: the crease over the next, the chevron)
        pat = np.where(m, (1 if (braid and k % 2 == 0) else 0), 0); pat = np.where(lo, -2 if braid else -1, pat)
        p = Part('hair', m & ~out, MAT, n_dome(m, R=2.0, f=0.9) + c.nell(x0, y0, 10, 10, 0.6), z + k * 0.001, contour=1, mincl=3, pattern=pat,
                 bias=0.08 + rng.choice([-1.0, 0.0, 0.6]) * 0.04, cap=BIG_CAP)
        p.nocontour = ('hair',) if not braid else (); c.parts.append(p); out |= m
    return out

def knot_ball(c, cx, cy, rx, ry, z, org=None, wrap=None, shade=None):
    """a knot or bun: a round twist of three or four clumps, a lit crescent on its top, a dark wrap at its base, a shadow under it"""
    km = c.ell(cx, cy, rx, ry); kl, r2, th2 = split(c, km, org or (cx, cy + ry * 0.6), [-150, -60, 30, 120])
    n0 = len(c.parts)
    kl = put(c, kl, z=z, R=2.0 if rx < 5 else 2.8, wd=0.8, cmask=np.ones((H, W), bool), under=None, cap=BIG_CAP)
    for p in c.parts[n0:]: p.nocontour = ()   # (its outline shows over the hair it sits on: a knot is its own mass)
    if wrap is not None and wrap.sum() > 2:
        p = Part('hair', wrap & ~km, MAT, n_dome(wrap, R=1.2, f=0.6), z + 0.2, contour=1, mincl=3, pattern=np.where(wrap, -2, 0)); p.nocontour = (); c.parts.append(p)
    shine(c, kl, arc(c, cx, cy + 0.6, max(2.4, rx * 0.72), 1.6, -160, -60), z=z)
    return km

def curtains_S(c, y_end, x_out, x_in=34.4, z_low=43.0):
    """front on, the side curtains to y_end: beside the face down to the jaw, then in front of the shoulders, under the arms (the rod
    held across them crosses them, showing them either side); x_out their outer edge at the bottom"""
    l = c.poly([(30.6, 50), (29.6, 58), (29.4, 68), (x_out + 0.6, y_end - 8), (x_out, y_end - 1.0), (x_out + 2.4, y_end + 0.6), (x_in + 0.4, y_end - 0.4),
                (x_in, y_end - 8), (33.6, 64.0), (x_in, 54.0), (34.8, 50)])
    r = c.poly([(96 - x, y) for x, y in [(30.6, 50), (29.6, 58), (29.4, 68), (x_out + 0.6, y_end - 8), (x_out, y_end - 1.0), (x_out + 2.4, y_end + 0.6),
                                         (x_in + 0.4, y_end - 0.4), (x_in, y_end - 8), (33.6, 64.0), (x_in, 54.0), (34.8, 50)]])
    return l | r

FACE_LONG = [(32.0, 99), (33.6, 70.0), (33.8, 60.0), (34.6, 51.2), (36.6, 47.0), (40.6, 44.6), (45.0, 43.8), (47.6, 42.6), (50.6, 43.8), (55.0, 44.6),
             (59.2, 47.0), (61.2, 51.2), (62.0, 60.0), (62.2, 70.0), (64.0, 99)]
SIDE_FACE = [(32.8, 46.4), (36.4, 45.4), (39.8, 44.6), (42.8, 45.6), (45.0, 48.2), (46.6, 52.4), (48.6, 56.8), (51.6, 60.0), (54.0, 63.0), (55.4, 67.0),
             (55.8, 72.0), (56.2, 128)]

TUCK_S = [(16, 52.6), (29.6, 52.6), (32.4, 55.0), (33.6, 58.0), (33.6, 128), (16, 128)]
def long_S(c, y_end, x_out, seed, shell=(2.8, 1.8), tuck=True):
    """front on: a middle part, the curtains to y_end (below the jaw in front of the shoulders); the wearer's right side tucked
    behind the ear and the shoulder (the can, the rod and the club are held up on that side: a curtain there lay along them, the
    lob's lesson), hanging down the back; -> clumps"""
    m = (c.shell(*shell) | curtains_S(c, y_end, x_out)) & ~hole_front(c, FACE_LONG)
    if tuck: m &= ~c.poly(TUCK_S)   # (behind the shoulder it hangs down the back, hidden front on: a mass there showed beside the
    # neck, and the club raised behind the head at the strike's wind-up lay along it)
    lk, r, th = split(c, m, (48, 22), [-90, 52, 90, 128], swirl=0.05)
    lk = HX.tips(c, lk, r, m, c.above(y_end - 6), 1.2, 0.8, seed, th)
    lo = [q & c.below(66) for q in lk]; hi = [q & c.above(66) for q in lk]
    hi = bigput(c, [q for q in hi if q.sum() >= 4], r)
    bigput(c, [q for q in lo if q.sum() >= 4], r, z=43.0, cmask=np.ones((H, W), bool))
    return hi

def long_N(c, y_end, seed, crown=3.0, v=1.6, flare=0.0, narrow=0.0, flare_r=None):
    """from behind: straight curtains close behind the jaw (clear of the club held down at the side), down the back to y_end, a
    soft V at the hem; -> clumps, the mask, r"""
    f, n = flare, narrow; fr = flare if flare_r is None else flare_r   # (the wearer's right side, the screen's right: the club held down
    # at the side passes along it)
    m = c.shell(crown, 1.6) | c.poly([(30.4, 52), (65.6, 52), (65.6, 58), (63.0, 63.0), (60.6 - n, 66.6), (59.6 - n, 70), (57.8 - n, 73.6), (57.4 - n + fr * 0.5, 82),
                                      (57.2 - n + fr, y_end - 6), (55.2 - n + fr, y_end - 1.6), (48, y_end + v - 1.6), (40.8 + n - f, y_end - 1.6), (38.8 + n - f, y_end - 6),
                                      (38.6 + n - f * 0.5, 82), (38.2 + n, 73.6), (36.4 + n, 70), (35.4 + n, 66.6), (33.0, 63.0), (30.4, 58)])   # (below the shoulders a px in each side: the club held out at the
    # strike's wind-up reached just to its edge)
    lk, r, th = split(c, m, (48, 4), [-90, 79, 90, 101])
    lk = HX.tips(c, lk, r, m, c.above(y_end - 4), 1.0, 0.6, seed, th)
    return bigput(c, lk, r, under=c.below(66)), m, r

def long_side(c, y_end, seed, back=66.6):
    """side on: down the back to y_end, the inner edge back off the shoulder (the club held behind it at the strike crosses it)"""
    m = (c.shell(3.0, 1.4) | c.poly([(48, 44), (64, 40), (66.8, 50), (66.6, 62), (back - 0.2, 70), (back + 0.2, y_end - 1), (64.6, y_end), (62.6, y_end - 1.6),
                                      (60.6, 72.0), (57.0, 66.0)])) & ~hole_side(c, SIDE_FACE)
    lk, r, th = split(c, m, (60, 8), [-150, 66, 88, 120])
    lk = HX.tips(c, lk, r, m, c.above(y_end - 4), 1.2, 0.8, seed, th)
    lo = [q & c.below(66) for q in lk]; lk = [q & c.above(66) for q in lk]
    lk = bigput(c, [q for q in lk if q.sum() >= 4], r)
    bigput(c, [q for q in lo if q.sum() >= 4], r, z=44.0, cmask=np.ones((H, W), bool))   # (below the jaw it hangs down the back)
    return lk

# ---- 19 Long: straight from a middle part, past the shoulders to the shoulder blades; front on the curtains fall in front of the
#      shoulders, flaring a little over them (the lob's stop at the collarbone, close)
def long(F):
    c = HC(F)
    if c.fac == 'S': lk = long_S(c, 102.0, 23.6, 191, shell=(3.2, 2.0))   # (to the waist, flaring: the lob's collarbone length and the half up's
        # shoulder blades read alike at 1x)
    elif c.fac == 'N': lk, m, r = long_N(c, 104.0, 192, flare=3.0, flare_r=-2.0)
    else: lk = long_side(c, 104.0, 193, back=68.4)
    shine_one(c, lk, bold(c))
    done(F, c)

# ---- 20 Long curls: long ringlets to the chest in big round clumps, curly's crown, the curls tumbling down both sides front on and
#      down the back, the outline lumpy
def curlylong(F):
    c = HC(F)
    if c.fac == 'S':
        spec = [(41.8, 35.0, 7.4, 7.6), (55.4, 34.6, 7.0, 7.4), (34.8, 43.6, 5.6, 6.2), (61.8, 42.4, 5.4, 6.0), (47.8, 44.6, 7.8, 3.8),
                (65.0, 54.0, 4.6, 6.4), (65.8, 65.0, 5.0, 6.0), (65.2, 75.6, 4.8, 5.6), (64.4, 85.4, 4.4, 5.0)]   # (the wearer's right side's
        # ringlets tucked behind the ear and the shoulder: the can, the rod and the club are held up on that side)
        face = hole_front(c, [(32.4, 99), (34.0, 70.0), (33.4, 58.0), (34.6, 50.0), (37.6, 46.4), (41.0, 47.0), (44.0, 45.8), (47.4, 46.6), (50.6, 45.6),
                              (54.0, 46.6), (57.4, 46.0), (60.0, 47.8), (61.6, 50.0), (62.6, 58.0), (62.0, 70.0), (63.6, 99)]) | c.poly(TUCK_S)
    elif c.fac == 'N':   # (its own back: the crown's curls, then the ringlets tumbling down the back in a narrowing cascade, the hem uneven)
        spec = [(41.4, 34.0, 7.6, 8.0), (55.2, 34.0, 7.4, 8.0), (48.4, 32.6, 6.0, 7.4), (48.0, 47.0, 11.6, 7.4), (38.6, 58.6, 6.0, 6.0),
                (57.4, 58.6, 5.8, 6.0), (48.0, 62.0, 6.4, 6.0), (40.6, 70.6, 5.6, 5.6), (55.6, 70.6, 5.4, 5.6), (48.0, 76.0, 6.0, 5.6),
                (42.0, 83.0, 5.0, 5.2), (55.0, 83.4, 5.2, 5.2), (48.0, 87.0, 4.6, 4.4)]
        face = np.zeros((H, W), bool)
    else:
        spec = [(41.6, 38.6, 5.8, 4.8), (50.0, 33.4, 7.8, 6.0), (60.6, 36.6, 7.4, 6.8), (54.4, 48.2, 6.8, 6.4), (66.0, 46.6, 5.8, 7.0),
                (62.4, 57.8, 6.2, 5.8), (64.6, 68.0, 5.4, 5.8), (64.6, 77.6, 4.8, 5.4), (64.8, 86.6, 4.6, 5.0)]
        face = hole_side(c, [(33.4, 46.4), (36.2, 45.0), (39.0, 45.8), (41.8, 44.8), (44.4, 46.6), (45.8, 50.0), (47.6, 54.0), (50.6, 57.2), (54.0, 59.4),
                             (56.6, 61.6), (58.0, 64.0), (58.6, 128)])
    lk, mass = big_curls(c, spec, face, base=c.shell(2.6, 2.0) & ~face, seed=203)
    shine_one(c, lk, bold(c, cy=50, r=16.0))
    done(F, c)

# ---- 21 Half up: the long cut, its top half drawn back into a small knot on the back of the crown (on the head, under its top: no
#      crown feature), a tie under it; the rest loose to the shoulder blades
def halfup(F):
    c = HC(F)
    if c.fac == 'S':   # (front on the top drawn back from the face, the knot behind the head; the loose half hangs behind the
        # shoulders, showing beside the neck on the wearer's left: curtains in front read as the lob and the long cut)
        m = c.shell(2.4, 1.6) & ~hole_front(c, FACE_LONG) & ~c.poly(TUCK_S) & ~c.poly([(96 - x, y) for x, y in TUCK_S])
        lk, r, th = split(c, m, (48, 22), [-90, 52, 90, 128], swirl=0.05)
        lk = bigput(c, [q for q in lk if q.sum() >= 4], r)
        behind(c, c.poly([(62.4, 55.0), (66.6, 60.0), (67.0, 66.0), (62.0, 68.0), (60.4, 62.0)]), seed=211)
    elif c.fac == 'N':
        lk, m, r = long_N(c, 93.0, 212, crown=2.2, narrow=0.7, flare=0.0, flare_r=-1.2)
        knot_ball(c, 48.0, 41.4, 5.0, 4.2, 52.2, wrap=c.ell(48.0, 45.6, 3.2, 1.0), org=(48, 44))
        sweep = np.zeros((H, W), bool)   # (the top half drawn back: two long strokes from the temples to the knot)
        for a, b_ in (((31.6, 48.0), (44.4, 42.6)), ((64.4, 48.0), (51.6, 42.6))): sweep |= S.cap_mask(c.hp(*a), c.hp(*b_), 0.7, 0.6)
        p = Part('hair', sweep & m, MAT, n_dome(sweep, R=1.0, f=0.5), 51.3, contour=0, mincl=2, pattern=np.where(sweep, -9, 0), cap=2); p.nocontour = ('hair',); c.parts.append(p)
    else:
        lk = long_side(c, 96.0, 214, back=66.0)
        knot_ball(c, 64.2, 37.8, 5.0, 4.4, 52.2, wrap=c.ell(61.4, 40.4, 1.4, 2.2), org=(61, 40))
    shine_one(c, lk, bold(c))
    done(F, c)

# ---- 22 Ponytail: pulled back smooth to a tie on the back of the head (under the crown's top: no crown feature), the tail in three
#      clumps hanging to the shoulder blades; front on it shows only beside the neck
PT_S = [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.4), (48, 43.0), (52, 43.4), (55.6, 44.0), (58.8, 45.4),
        (61.2, 47.8), (63.2, 51.2), (64.4, 55.0), (67, 56)]
def ponytail(F):
    c = HC(F)
    tl = None
    if c.fac == 'S':
        m = c.shell(1.8, 1.2) & ~hole_front(c, PT_S)
        base, r, th = split(c, m, (48, 14), [-90, 60, 90, 120, 270])
        lk = put(c, base, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        # (front on the tail is wholly behind the head and neck)
    elif c.fac == 'N':
        m = c.shell(1.8, 1.2) & ~hole_front(c, [(28, 54), (31, 58.0), (35, 61.6), (39.6, 63.8), (43.6, 64.6), (46.4, 66.2), (48, 67.0), (49.6, 66.2),
                                                (52.4, 64.6), (56.4, 63.8), (61, 61.6), (65, 58.0), (68, 54)])
        base, r, th = split(c, m, (48, 46), [-180, -140, -100, -60, -20, 20, 60, 100, 140])   # (combed to the tie: strips converging on it)
        sweep = np.zeros((H, W), bool)
        for a, b_ in (((35.0, 58.0), (45.6, 47.0)), ((61.0, 58.0), (50.4, 47.0)), ((48.0, 34.0), (48.0, 43.0))): sweep |= S.cap_mask(c.hp(*a), c.hp(*b_), 0.7, 0.6)
        lk = put(c, base, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, extra=np.where(sweep, -2, 0), cap=BIG_CAP)
        tie(c, 48, 46.4, 2.6, 1.6)
        tl = rope(c, [(48, 47.6), (48.8, 56), (50.6, 64), (51.8, 72), (50.4, 80), (49.0, 86)], 5.4, z=52.2, seed=224, taper=0.42)   # (full
        # at the nape, tapering: a haft behind the back peeked 1-3 px through the notch between a thinner tail, the neck and the collar)
    else:
        m = c.shell(1.8, 1.2) & ~hole_side(c, HL_W)
        base, r, th = split(c, m, (65, 44), [-180, -120, -60, 0, 60, 120])
        lk = put(c, base, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        tie(c, 66.2, 44.2, 1.6, 2.4)
        tl = rope(c, [(68.0, 44.0), (71.0, 49), (72.4, 57), (72.2, 65), (71.0, 72), (70.0, 78.6)], 4.0, z=51.6, seed=226)   # (its lower half
        # a px back and its end 2 px up: the club behind the back at the strike's wind-up passed 1 px off it)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    if tl is not None: shine_one(c, [tl], ray(c, (48, 46) if not c.side else (68, 44), 92 if not c.side else 78, 2.2, 4, 18), z=52.4)
    done(F, c)

# ---- 23 Pigtails: a middle part, two tails tied low behind the ears, hanging behind the shoulders (front on they show beside the
#      neck; from behind two tails down the back, 2 px clear of the club held down at the side)
def pigtails(F):
    c = HC(F)
    tails = []
    if c.fac == 'S':
        m = c.shell(2.0, 1.4) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.6), (47.6, 42.4),
                                                (48.4, 42.4), (52, 43.8), (55.6, 44.4), (58.8, 45.6), (61.2, 48.0), (63.2, 51.2), (64.4, 55.0), (67, 56)])
        lk, r, th = split(c, m, (48, 20), [-90, 70, 90, 110]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        for x0, s in ((35.4, -1), (60.6, 1)):   # (the wearer's left tail brought forward over the shoulder, fuller toward its end; the
            # right one tied the same but hanging behind the shoulder, its tie and top showing beside the neck: the club raised beside
            # the face at the strike's wind-up lay along a tail there, the lob's lesson)
            if s < 0: continue   # (front on hidden: even a stub of it beside the neck lay along the club)
            tie(c, 64.2, 52.0, 2.4, 1.6, z=52.8)   # (tied high at the side of the head)
            tails.append(rope(c, [(64.6, 53.4), (66.2, 58.4), (66.8, 64.0), (66.6, 69.6), (66.2, 74.6), (65.8, 79.4)], 3.0, z=51.6, seed=232, taper=-0.2))
            # (across the chest under the axe held before it at the wind-up's start: a crossing, not its edge along the tail)
    elif c.fac == 'N':
        m = c.shell(2.0, 1.4) & ~hole_front(c, NAPE)
        part = c.poly([(47.6, 32), (48.4, 32), (48.4, 69), (47.6, 69)]) & c.skull
        ll, r1, _ = split(c, m & ~part & (PX < c.X(48)), (38, 60), [-150, -100, -50, 0, 60])
        rl, r2, _ = split(c, m & ~part & (PX >= c.X(48)), (58, 60), [-180, -130, -80, -30, 30])
        lk = put(c, ll + rl, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        for x0, s in ((39.0, -1), (57.0, 1)):   # (the wearer's left tail over the shoulder in front, from behind its tie and top
            # turning over the shoulder; the right one down the back)
            tie(c, x0, 61.2, 2.2, 1.6) if s > 0 else tie(c, 31.4, 52.0, 2.6, 1.8)
            if s < 0: tails.append(rope(c, [(31.0, 53.4), (28.6, 58.0), (29.4, 63.6), (32.4, 67.8)], 3.6, z=52.2, seed=236, taper=-0.2))
            else: tails.append(rope(c, [(x0, 62.6), (x0 - 1.7 - 0.7 * (F.body == 'f'), 68), (x0 - 3.0 - 0.8 * (F.body == 'f'), 74), (x0 - 3.4 - 0.4 * (F.body == 'f'), 80)], 3.6,
                                       z=52.2, seed=236, taper=-0.25))   # (hers a px in: her neck is narrower, a 1 px slit showed the haft)   # (down the
            # back toward the middle: the haft brought down behind the back after the hit passed 1 px off it)
    else:
        m = c.shell(2.0, 1.4) & ~hole_side(c, HL_W)
        lk, r, th = split(c, m, (62, 58), [-180, -120, -60, 0, 60]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        tie(c, 63.0, 60.2, 1.8, 1.8) if c.mir else tie(c, 65.6, 56.6, 2.6, 2.2)   # (W: tied high at the back, the tail arcing forward)
        if c.mir:   # (E, the wearer's right: the tail down the back)
            tails.append(rope(c, [(63.4, 61.6), (64.4, 65.8), (64.4, 70.4), (64.0, 74.8)], 3.8, z=51.6, seed=239, taper=-0.3))   # (full)
        else:   # (W, the wearer's left: brought forward over the shoulder, fuller toward its end, which ends over the chest above
            # the club held behind the back at the strike's wind-up)
            tails.append(rope(c, [(65.8, 58.0), (65.2, 61.6), (64.0, 64.4), (62.8, 66.0) if F.body == 'm' else (63.0, 65.0)], 3.8, z=51.6, seed=239, taper=0.0))   # (a
            # short full bunch, its end above the club raised behind the back at the strike's wind-up: hers sits a px higher)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done(F, c)

# ---- 24 Bun: pulled back smooth into a big round side bun low on the back of the head on the WEARER'S LEFT, at ear level (the top
#      knot's is high on the crown: a high bun read as the same knot side on): from behind beside the head's left side, front on
#      peeking beside the head on the screen's right, side on the near side's whole bun facing W and peeking behind facing E
def bun(F):
    c = HC(F)
    kz, wrap = 52.2, None
    if c.fac == 'S':
        m = c.shell(1.6, 1.2) & ~hole_front(c, HL_S)
        wisps = c.poly([(31.4, 50), (30.0, 56), (30.4, 62.4), (31.8, 60.0), (32.6, 54.0)]) | c.poly([(64.6, 50), (66.0, 56), (65.6, 62.4), (64.2, 60.0), (63.4, 54.0)])
        m = (m | wisps) & ~hole_front(c, [(29, 64), (32.6, 62.0), (33.0, 55.0), (34.2, 46.6), (37.0, 44.6), (48, 43.6), (59.0, 44.6), (61.8, 46.6), (63.0, 55.0),
                                           (63.4, 62.0), (67, 64)])
        cx, cy, rx, ry, kz = 64.6, 46.6, 6.0, 5.6, 49.4   # (peeking beside the head on the screen's right)
    elif c.fac == 'N':
        m = c.shell(1.0, 1.0) & ~hole_front(c, [(28, 54), (31, 58.0), (35, 61.6), (39.6, 63.8), (43.6, 64.6), (46.4, 66.2), (48, 67.0), (49.6, 66.2),
                                                (52.4, 64.6), (56.4, 63.8), (61, 61.6), (65, 58.0), (68, 54)])
        cx, cy, rx, ry = 31.4, 46.4, 7.4, 6.8; wrap = c.ell(35.2, 46.6, 1.2, 4.0)
    else:
        m = c.shell(1.2, 1.0) & ~hole_side(c, HL_W)
        if not c.mir: cx, cy, rx, ry = 65.0, 47.0, 6.8, 6.4; wrap = c.ell(61.6, 47.0, 1.2, 3.8)   # (W: its own side, near us)
        else: cx, cy, rx, ry, kz = 66.6, 45.6, 6.4, 6.0, 49.4      # (E: the far side, behind the head)
    km = c.ell(cx, cy, rx, ry)
    base, r, th = split(c, m & ~km, (cx, cy + 2), [-180, -100, -20, 60, 140])
    lk = put(c, base, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
    knot_ball(c, cx, cy, rx, ry, kz, wrap=wrap)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done(F, c)

# ---- 25 Space buns: a middle part and two round buns on the crown's sides, low and wide enough that the raised tools pass between
#      them (from behind and front on), the same two in every facing
def spacebuns(F):
    c = HC(F)
    if c.fac in ('S', 'N'):
        m = c.shell(1.6, 1.2) & ~hole_front(c, HL_S if c.fac == 'S' else NAPE)
        part = c.poly([(47.6, 32), (48.4, 32), (48.4, 46), (47.6, 46)]) & c.skull
        ll, _, _ = split(c, m & ~part & (PX < c.X(48)), (33, 38), [-150, -60, 30, 120])
        rl, _, _ = split(c, m & ~part & (PX >= c.X(48)), (63, 38), [-120, -30, 60, 150])
        lk = put(c, ll + rl, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        buns = [(31.8, 38.6), (64.2, 38.6)]
    else:
        m = c.shell(1.6, 1.2) & ~hole_side(c, HL_W)
        lk, r, th = split(c, m, (56, 34), [-180, -100, -20, 60, 140]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        buns = [(55.6, 33.4)]
    for x, y in buns: knot_ball(c, x, y, 5.2, 5.0, 52.2, wrap=c.ell(x + (1.6 if x < 48 else -1.6) if not c.side else x, y + 4.0, 2.8, 1.0))
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done(F, c)

# ---- 26 Braids: a middle part, two braids from behind the ears hanging in front of the shoulders to the chest (the pigtails hang
#      behind them), chevron stitches, a tie at each end; inside the shoulders, 2 px clear of the club raised at the side
def braids(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(2.0, 1.4) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.6), (47.6, 42.4),
                                                (48.4, 42.4), (52, 43.8), (55.6, 44.4), (58.8, 45.6), (61.2, 48.0), (63.2, 51.2), (64.4, 55.0), (67, 56)])
        lk, r, th = split(c, m, (48, 20), [-90, 70, 90, 110]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        # (the wearer's right braid behind the shoulder, hidden front on: the club raised beside the face lay along it, even along a
        # stub of it beside the neck; the lob's lesson)
        pts = [(62.4, 61.0), (63.8, 66), (64.8, 72), (64.8, 78), (64.4, 84), (64.0, 90)]   # (over the front of the shoulder, outside
        # the hands: across the chest the axe's and hoe's heads held before it at their wind-ups came along or 1 px off it)
        rope(c, pts, 2.6, z=52.6, seed=262, braid=True, taper=0.1)   # (the left from under the ear down in front of the shoulder, thin and long,
        # over the arm raised in the reach)
        tie(c, pts[-1][0], 91.6, 1.6, 1.2)
    elif c.fac == 'N':
        m = c.shell(2.0, 1.4) & ~hole_front(c, NAPE)
        m = m | (c.poly([(49.0, 60.0), (60.8, 57.6), (58.0, 64.6), (52.6, 66.8), (49.6, 64.0)]) & ~c.below(67.0))   # (the right side's hair
        # gathered down into the braid at the nape: a slit of neck between them showed the hoe's haft behind)
        part = c.poly([(47.6, 32), (48.4, 32), (48.4, 69), (47.6, 69)]) & c.skull
        ll, r1, _ = split(c, m & ~part & (PX < c.X(48)), (36, 58), [-150, -100, -50, 0, 60])
        rl, r2, _ = split(c, m & ~part & (PX >= c.X(48)), (60, 58), [-180, -130, -80, -30, 30])
        lk = put(c, ll + rl, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        tie(c, 33.6, 58.6, 1.6, 1.4)   # (the wearer's left braid falls in front of the shoulder: only its start shows)
        bp = [(60.4, 59.6), (57.2, 65), (55.0, 70), (54.0, 76), (53.4, 82), (53.0, 87)] if F.body == 'f' else \
             [(60.4, 59.6), (57.6, 65), (56.0, 70), (54.8, 76), (53.6, 82), (53.0, 87)]   # (his neck is a px wider)   # (the right one from behind the ear in to the
        # spine and down it: further out the hoe's haft showed in a 1 px slit beside it, the club hanging at the side and the rod's
        # butt below the hand came along it)
        rope(c, bp, 2.6, z=52.2, seed=266, braid=True, taper=0.1)
        tie(c, bp[-1][0], bp[-1][1] + 1.6, 1.6, 1.2)
    else:
        m = c.shell(2.0, 1.4) & ~hole_side(c, HL_W)
        lk, r, th = split(c, m, (60, 56), [-180, -120, -60, 0, 60]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        if not c.mir:   # (W, the wearer's left: the braid in front of the shoulder)
            rope(c, [(59.6, 58), (58.6, 63.4), (57.6, 68.6), (57.0, 73), (56.8, 76.4)], 2.8, z=51.6, seed=269, braid=True, taper=0.15)
            tie(c, 56.8, 78.0, 1.6, 1.2)   # (side on its end over the chest, above the club held behind the back at the strike's wind-up)   # (a px forward: the club held behind the back at the strike's wind-up came along its back edge)
        else:   # (E, the wearer's right: the braid down the back, behind the shoulder)
            rope(c, [(61.0, 58), (62.4, 64), (63.2, 70), (63.4, 76), (63.2, 82), (63.0, 88)], 2.8, z=44.0, seed=269, braid=True, taper=0.15)
            tie(c, 63.0, 89.6, 1.6, 1.2, z=44.2)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done(F, c)

for _f in (buzz, crop, short, sidepart, slick, bangs, pixie, spiky, shaggy, mohawk, swoop, curly, afro, wavy, bob, lob, mullet, topknot, long, curlylong,
           halfup, ponytail, pigtails, bun, spacebuns, braids): S.HAIRS[_f.__name__] = _f
HAT_FIT.update({
    'buzz': 'no volume: a hat sits on the skull itself; under the brim only the dark stubble at the temples, the sides and the nape',
    'crop': 'the textured top (3-4 px) is pressed under a hat; the fringe tips may show at the brow; the faded temples, sides and nape show under the brim',
    'short': 'the lifted quiff stands 6-7 px over the brow: a hat crushes it, so the brim sits 3 px higher or the quiff tucks under; the full sides show',
    'sidepart': 'the lift over the right brow (4-5 px over the rest) is pressed flat under a hat; the fade shows at the sides and back',
    'slick': 'smooth and close (2-3 px): a hat sits low; the ducktail (her wisps) shows behind under the brim',
    'bangs': 'the fringe shows under the brim at the front; the sides and back hang below the hat to the jaw and nape',
    'pixie': 'the swept fringe shows under the brim over the right temple; the tapered nape shows behind',
    'spiky': 'the tufts stand 6-12 px out: under a hat only the side tufts (behind) and the short base show; or a cap sits raised on them',
    'shaggy': 'full (4 px over the skull): the hat sits a step higher; the choppy ends and the collar flicks show under it',
    'mohawk': 'the crest stands 8-13 px over the brow, fanned at its top: no hat over it (a cap pushed back, or the crest hidden under a hat); the shaved sides show'})
