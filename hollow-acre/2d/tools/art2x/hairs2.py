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
import player2x as X2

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

# per-clip shapes (b3 r2 ruling, PIPELINE 10.6b, STANDARD 7's notes): a raised arm pushes the hair on its side back, so a style may
# hang a length differently per clip. The key is the clip's: VARIANT[style](clip) -> a key (no entry: one shape for every clip).
# hair2v draws one sprite per facing, pitch, lag AND key, so within a clip the layer is still one block (drift 0 px); the shape
# changes only where a clip starts, the frame the whole pose changes.
RIGHT_UP = ('can', 'rod', 'strike')   # the right-hand tools: the can, the rod and the club are held on the wearer's right
# (b3 r3: the right length goes behind only in the clips and facings where the tool check needs it; with a can hanging low and
# no raised arm the change had no reason to it): measured with both in front, the frames that failed
BACK_AT = {'pigtails': {('rod', 'S'), ('rod', 'N'), ('strike', 'S'), ('strike', 'N'), ('strike', 'E')},   # (the can passes in every facing)
           'braids': {('can', 'S'), ('rod', 'S'), ('rod', 'N'), ('strike', 'S'), ('strike', 'N')}}   # (the can held out to pour meets the right braid's end
# front on; in front, the club raised beside the face at the strike lay along the right braid's start under the ear, wherever it hung;
# b3 r3 polish: at the rod's power front on the right braid hung parallel to the rod 1-2 px outside it, so it goes behind there too)
CLUB_AT = {'braids': {('strike', 'S')}}   # (and there the club's handle crosses the jaw's corner under the ear at the wind-up and lead, where the
# tied start shows in the can's clip: moved in clear of it, it sat on the cheek; so at the strike front on the right braid's root is the
# off-centre part alone)
def right_back(style):
    """pigtails and braids: both lengths hang in front of the shoulders where nothing raised on the right needs the room; in the
    clips and facings where the right-hand tool would meet it (BACK_AT) the right one hangs behind the shoulder, its root
    still showing"""
    return lambda clip, fac=None: ('back_club' if (clip, fac) in CLUB_AT.get(style, ()) else 'back') if (clip, fac) in BACK_AT[style] else 'front'
VARIANT = {'pigtails': right_back('pigtails'), 'braids': right_back('braids')}
def variant(style, clip, fac=None):
    f = VARIANT.get(style); return f(clip, fac) if f and clip else None
def clip_of(F):
    """the clip whose shape a drawing is for: hair2v sets F.hclip (its sprite is drawn on the head of the first frame with that
    pitch, which may be another clip's); else the frame's own"""
    c = getattr(F, 'hclip', None)
    if c: return c
    fr = getattr(F, 'frame', None)
    return fr[0] if isinstance(fr, tuple) else 'idle'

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

def fade(c, m, y0, y1, seed=1, skin_from=None, snap=False):
    """a clipper fade down a clipped area: from the top's own step at row y0 to two steps darker at y1, the bands dithered into each
    other (no hard ring: b1 critic, the side part's back); from skin_from the skin comes through in an ordered dither over 4 rows
    (75, 50, 25 % hair), locked to the head, then the skin alone"""
    y = PY - c.hy; t = np.clip((y - y0) / max(1.0, y1 - y0), 0, 1) * 2.0
    hx = ((W - PX) - c.ox if c.mir else PX - c.ox).astype(int); yy = np.floor(y).astype(int)
    if snap:   # (batch 4: the dither's phase on the head's whole-pixel offset, as the paste moves it: with the fractional offset the per-frame
        # drawing and the pasted sprite took another phase on a tipped head, 6 px apart; the locked styles keep the old phase)
        hx = ((W - PX) - round(c.ox) if c.mir else PX - round(c.ox)).astype(int); yy = np.floor(PY - round(c.hy)).astype(int)
        y = PY - round(c.hy); t = np.clip((y - y0) / max(1.0, y1 - y0), 0, 1) * 2.0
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

def flecks(c, m, seed=1, every=7.0, z=50.62, step=3):
    """clipped hair's few lighter flecks (b4 r3: the shaved side as the buzz): short 2 px runs down the head a step over the clipped hair, at
    the base step, sparse and locked to the head's whole-pixel offset (as the paste moves it)"""
    hx = ((W - PX) - round(c.ox) if c.mir else PX - round(c.ox)).astype(int); yy = np.floor(PY - round(c.hy)).astype(int)
    rng = np.random.RandomState(seed + 3); R = rng.rand(H + 60, W + 60)
    a = R[np.clip(yy + 30, 0, H + 59), np.clip(hx + 30, 0, W + 59)]
    on = m & (a < 1.0 / every) & ((hx + yy) % 2 == 0) & ndi.binary_erosion(m, structure=CROSS)
    on |= np.roll(on, 1, 0) & m
    if on.sum() < 2: return
    p = Part('hair', on, MAT, n_dome(m, R=2.0, f=0.5), z, contour=0, mincl=1, pattern=np.where(on, 9, 0), cap=step)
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
                        (43.2, 29.6), (49.0, 31.6), (56.0, 33.8), (52.6, 39.6), (45.0, 42.6)]])   # (to the wearer's left: the side part lifts to the right;
        # the polish: its peak 0.8 px and its inner end 1.6 px further toward the wearer's left, so the axe's head raised over the middle at
        # the wind-up and the frame after no longer sits on the lift's middle, one column with it: the stack check)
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
        # (the polish left his hoe's N1 sliver: the blade's end, 3 px beside the neck under a 1 px slit between two ends; the slit closed,
        # a notch, or that end longer each cut the axe's, pick's or hoe's ends beside the neck in other low frames into new slivers)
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
# (the polish after the beards left it as locked: the hoe's blade seen edge on lies across the fan's middle at its N wind-up and the
# frame after, its right end poking 3 px out of the fan's side; filling the two left notches hid the 1 px slivers there, but then the
# blade, hidden along the fan but for its poking end, lay along it (a kiss), and a taller or lower fan breaks the axe's N1 (wholly hidden)
# and N2 (7+ rows of its head) views. It needs a redrawn fan, not a polish: PIPELINE 10.6b's polish notes)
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

# ---------------------------------------------------------------- b3 r2: each length its own segment (the r1 critic: one bubble segment
# stamped on the ponytail, the pigtails and the ringlets read alike). A length is drawn along a path in the head's space, on the screen:
#   the pigtails' soft bunch: lengthwise locks fanning from the tie, swelling to the end and flaring there into ragged tips;
#   the ponytail: long lengthwise locks, smooth, tapering to one point, a slow S in its fall;
#   the braids: a plait, lobes from each side in turn meeting at the middle (a herringbone of dark creases), a tie and a tuft;
#   the ringlets: a corkscrew, its twists diagonal bands across the column, each lit above its crease.
def path_field(c, pts, ext0=0.0, ext1=0.0):
    """a path (x, y) in the head's space, on the screen: per px the distance along it from its first point (s) and across it
    (d, signed: + to the screen's right of a path running down), from its nearest point; the first segment runs on ext0 px
    before its start and the last ext1 px past its end. -> (s, d, L)"""
    P = [c.hp(x, y) for x, y in pts]; n = len(P) - 1
    best = np.full((H, W), 1e9); s = np.zeros((H, W)); d = np.zeros((H, W)); acc = 0.0
    for k in range(n):
        (x0, y0), (x1, y1) = P[k], P[k + 1]; L = max(1e-6, math.hypot(x1 - x0, y1 - y0)); ux, uy = (x1 - x0) / L, (y1 - y0) / L
        t = (PX - x0) * ux + (PY - y0) * uy
        tc = np.clip(t, -ext0 if k == 0 else 0.0, L + ext1 if k == n - 1 else L)
        qx, qy = PX - (x0 + tc * ux), PY - (y0 + tc * uy); dist = np.hypot(qx, qy)
        b = dist < best - 1e-9
        best = np.where(b, dist, best); s = np.where(b, acc + tc, s); d = np.where(b, np.where(qx * uy - qy * ux >= 0, dist, -dist), d)
        acc += L
    return s, d, acc

def ribbon(c, pts, hw, ext0=0.0):
    """the px within hw(s) of the path (hw: [(fraction of its length, half width)]) -> (mask, s, d, L, w)"""
    s, d, L = path_field(c, pts, ext0, 0.0)
    w = np.interp(np.clip(s / L, 0, 1), [q for q, _ in hw], [v for _, v in hw])
    return (np.abs(d) <= w) & (s >= -ext0) & (s <= L), s, d, L, w

def lpart(c, m, z, pat, nrm=None, bias=0.08, cap=BIG_CAP, mincl=3, nocontour=('hair',)):
    if m.sum() < 2: return None
    p = Part('hair', m, MAT, nrm if nrm is not None else n_dome(m, R=2.4, f=0.9), z, contour=1, mincl=mincl, pattern=np.where(m, pat, 0), bias=bias, cap=cap)
    p.nocontour = nocontour; c.parts.append(p); return p

def bunch(c, pts, hw, z=51.6, seed=1, nl=3, ntips=3, notch=2.4, crease_from=0.4, under_from=0.74, lit=True):
    """a pigtail: a soft bunch from its tie, swelling to the end and flaring there; nl lengthwise locks fanning from the tie (their
    seams creased toward the end, the roots merging), the end cut into ntips ragged tips, the lower end a step darker; lit: its upper
    left lock's top on the light step (so it reads on the near-black dye too). -> the mask"""
    m, s, d, L, w = ribbon(c, pts, hw)
    u = np.clip((d / np.maximum(w, 0.6) + 1) / 2, 0, 0.999)
    rng = np.random.RandomState(seed); k = np.floor(u * ntips).astype(int); fr = u * ntips - k - 0.5
    jit = rng.rand(ntips) * 1.4; jit[ntips // 2] *= 0.3   # (the middle tip the longest)
    m &= s <= L - notch * 2 * np.abs(fr) - jit[k]
    tube = n_dome(m, R=max(v for _, v in hw), f=0.9)
    lk = [m & (np.floor(u * nl) == j) for j in range(nl)]; lk = [q for q in lk if q.sum() >= 3]
    from scipy import ndimage as ndi
    for j, q in enumerate(lk):
        pat = np.where(s > under_from * L, -1, 0)
        if j + 1 < len(lk):   # (the seam with the next lock, creased toward the end)
            pat = np.where(q & ndi.binary_dilation(lk[j + 1], structure=CROSS) & (s > crease_from * L), -2, pat)
        if lit and j == 0: pat = np.where(q & (s > 0.12 * L) & (s < 0.42 * L) & (u > 0.10), 1, pat)
        lpart(c, q, z + j * 0.001, pat, n_dome(q, R=2.0, f=0.9) * 0.6 + tube, bias=0.06 + 0.06 * (j == 0), cap=BIG_CAP + (1 if lit and j == 0 else 0))
    return m

def tail_locks(c, pts, hw, z=52.2, seed=1, nl=2, crease_from=0.3, under_from=0.62):
    """the ponytail's tail: smooth lengthwise locks tapering to one point (no sections), a dark seam between them down most of
    its length, the lower end a step darker; its upper left a band on the light step. -> the mask"""
    m, s, d, L, w = ribbon(c, pts, hw)
    u = np.clip((d / np.maximum(w, 0.6) + 1) / 2, 0, 0.999)
    tube = n_dome(m, R=max(v for _, v in hw), f=0.9)
    from scipy import ndimage as ndi
    lk = [m & (np.floor(u * nl) == j) for j in range(nl)]; lk = [q for q in lk if q.sum() >= 3]
    for j, q in enumerate(lk):
        pat = np.where(s > under_from * L, -1, 0)
        if j + 1 < len(lk): pat = np.where(q & ndi.binary_dilation(lk[j + 1], structure=CROSS) & (s > crease_from * L), -2, pat)
        if j == 0: pat = np.where(q & (s > 0.08 * L) & (s < 0.5 * L) & (u > 0.12) & (u < 0.42), 1, pat)
        lpart(c, q, z + j * 0.001, pat, n_dome(q, R=2.6, f=0.9) * 0.5 + tube, bias=0.08 + 0.05 * (j == 0), cap=BIG_CAP + (1 if j == 0 else 0))
    return m

def plait(c, pts, r, z=51.6, seed=1, sec=4.2, lean=0.9, tie_at=None, tuft=2.6, zt=None):
    """a braid: lobes from each side in turn meeting at the middle, each lit on its top, its lower edge a dark crease running down
    from the middle to the side (a herringbone), the left lobes a touch lighter (the light comes from the top left); a tie at its
    end and a small flared tuft under it. -> the braid's mask"""
    m, s, d, L, w = ribbon(c, pts, [(0, r), (1, r * 0.86)])
    m &= s <= L
    side = d >= 0; ph = (s - lean * np.abs(d) + np.where(side, sec / 2, 0.0)) / sec; k = np.floor(ph).astype(int); fr = ph - k
    from scipy import ndimage as ndi
    n = 0
    for sd in (False, True):
        for kk in np.unique(k[m & (side == sd)]):
            q = m & (side == sd) & (k == kk)
            if q.sum() < 2: continue
            pat = np.where(fr > 1.0 - 1.15 / sec, -2, 0)   # (its lower edge: the crease, two steps down)
            pat = np.where(np.abs(d) < 0.55, np.minimum(pat, -1), pat)   # (the middle seam, where the lobes meet)
            pat = np.where((fr < 0.46) & (d < 0.35 * r) & (np.abs(d) > 0.4) & (pat == 0), 9, pat)   # (b3 r3 polish: its own lit top left, on the
            # light step, so every lobe reads on the near-black and blonde dyes)
            lpart(c, q, z + n * 0.0005, pat, n_dome(q, R=1.6, f=0.9) * 0.5 + n_dome(m, R=r, f=0.9), bias=0.10 if not sd else 0.0,
                  cap=BIG_CAP + 1, mincl=2, nocontour=())   # (each lobe outlined: on blonde the plait melted into the hair behind it)
            n += 1
    if tie_at is None: return m
    (x1, y1) = pts[-1]; (x0, y0) = pts[-2]; L2 = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L2, (y1 - y0) / L2
    tx, ty = x1 + ux * 0.6, y1 + uy * 0.6
    tm = c.ell(tx, ty, r * 0.78, 1.1)
    p = Part('hair', tm, MAT, n_dome(tm, R=1.2, f=0.6), (zt or z) + 0.05, contour=1, mincl=2, pattern=np.where(tm, -2, 0)); p.nocontour = (); c.parts.append(p)
    tf = bunch(c, [(tx + ux * 0.8, ty + uy * 0.8), (tx + ux * (1.0 + tuft), ty + uy * (1.0 + tuft))], [(0, r * 0.55), (1, r * 0.95)], z=(zt or z) + 0.02,
               seed=seed + 5, nl=1, ntips=2, notch=0.9, crease_from=2, under_from=2, lit=False)
    return m | tm | tf

def corkscrew(c, pts, r, z=51.06, seed=1, period=6.4, slant=0.7, amp=0.22, under=0, crease=-2, bias=0.04):
    """a ringlet: a spring of curl seen from the side, its lobes bulging out on alternate sides down the column (a wavy, lumpy
    outline), each twist a band slanting across it from one lobe to the next, lit on its upper part (on the light step: it keeps
    the twists on the near-black dye), its lower edge a dark crease; its end a rounded curl. -> (mask, [twists])"""
    s, d, L = path_field(c, pts, 0.0, 0.0)
    ph = s / period; side = np.where(d < 0, 0.25, 0.75)
    w = r * np.interp(np.clip(s / L, 0, 1), [0, 0.85, 1], [1, 1, 0.8]) * (1 - amp + 2 * amp * np.maximum(0, np.cos(2 * np.pi * (ph - side))))
    m = (np.abs(d) <= w) & (s >= 0) & (s <= L + 0.5)
    tw_ph = (s + slant * d) / period; k = np.floor(tw_ph).astype(int); fr = tw_ph - k
    tw = []
    for kk in np.unique(k[m]):
        q = m & (k == kk)
        if q.sum() < 2: continue
        pat = np.where(fr > 0.78, crease, np.where((fr < 0.30) & (d < 0.6 * r), 1, 0)) + under
        tw.append(lpart(c, q, z + len(tw) * 0.0005, pat, n_dome(q, R=2.2, f=0.9) * 0.5 + n_dome(m, R=r, f=0.9), bias=bias, cap=BIG_CAP + 1, mincl=2))
    return m, tw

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

def back_locks(c, m, paths, y_top, seed=1, under=0.86, bias=(0.18, 0.02, 0.12, -0.02, 0.14, 0.06, 0.10), lit=(), crease_from=0.22):
    """b3 r2 (the r1 critic: the long and half-up backs were flat sheets with one value step): the hanging part of a long back, the
    px of m under the head's row y_top, cut into BIG lengthwise clumps, each px to the nearest of the hand-placed paths (so the
    seams curve with them and the outline stays the locked one). Each clump its own volume lit on its top left and a touch apart in
    value from its neighbours, its own lower end a step darker (the ends staggered, never a level band across the back), a dark
    crease 2 px wide down each seam from crease_from of the way down (the roots merging); lit: clumps whose upper left side gets a
    short band on the light step (so they keep apart on the near-black dye). -> the clumps"""
    low = m & (c.below(y_top) if not isinstance(y_top, np.ndarray) else ~y_top)   # (y_top: a row, or the mask of the part above)
    best = np.full((H, W), 1e9); idx = np.full((H, W), -1); SS = []; DD = []; LL = []
    for k, (pts, hw) in enumerate(paths):
        s_, d_, L_ = path_field(c, pts, 8.0, 0.0); q = np.abs(d_) / hw
        b_ = q < best; best = np.where(b_, q, best); idx = np.where(b_, k, idx); SS.append(s_); DD.append(d_ / hw); LL.append(L_)
    from scipy import ndimage as ndi
    lk = [low & (idx == k) for k in range(len(paths))]
    out = []
    for k, q in enumerate(lk):
        if q.sum() < 6: continue
        s_, u_, L_ = SS[k], DD[k], LL[k]; pat = np.where(s_ > under * L_, -1, 0)
        for j, q2 in enumerate(lk):   # (the seam with each later clump: this side of it creased two px, the px on the seam two steps)
            if j <= k or q2.sum() < 6: continue
            near2 = q & ndi.binary_dilation(q2, structure=CROSS, iterations=2) & (s_ > crease_from * L_)
            near1 = q & ndi.binary_dilation(q2, structure=CROSS) & (s_ > crease_from * L_)
            pat = np.where(near1, -2, np.where(near2, np.minimum(pat, -1), pat))
        if k in lit: pat = np.where(q & (u_ < -0.15) & (u_ > -0.75) & (s_ > 0.10 * L_) & (s_ < 0.42 * L_) & (pat == 0), 1, pat)
        lpart(c, q, 51.06 + k * 0.001, pat, n_dome(q, R=4.6, f=0.9) * 0.75 + c.nell(48 if not c.side else 52, 66, 24, 30, 0.6), bias=bias[k % len(bias)],
              cap=BIG_CAP + (1 if k in lit else 0))
        out.append(q)
    return out

LONG_N_LOCKS = [([(48.4, 36.0), (48.6, 52.0), (48.4, 70.0), (48.2, 88.0), (48.0, 106.0)], 4.4),    # (the middle one, under the others)
                ([(38.0, 40.0), (34.4, 54.0), (35.6, 66.0), (36.4, 80.0), (36.2, 92.0), (37.4, 102.0)], 3.6),   # (the outer left: the hem flares there)
                ([(58.0, 40.0), (62.0, 54.0), (60.6, 64.0), (58.2, 74.0), (56.8, 86.0), (55.8, 96.0)], 3.2),    # (the outer right: narrow, where the
                # club and the rod's butt pass)
                ([(44.0, 37.0), (41.6, 50.0), (41.8, 66.0), (42.2, 82.0), (42.6, 104.0)], 4.0),
                ([(52.8, 37.0), (55.0, 50.0), (54.8, 66.0), (54.2, 82.0), (53.6, 102.0)], 3.8)]
def long_N(c, y_end, seed, crown=3.0, v=1.6, flare=0.0, narrow=0.0, flare_r=None, locks=None, y_top=43.0, lit=(1, 3), top_org=(48, 30), top_seams=(-90, 60, 120),
           top_poly=None, tips_k=(1.0, 0.6)):
    """from behind: straight curtains close behind the jaw (clear of the club held down at the side), down the back to y_end, a
    soft V at the hem; the crown in two clumps, the hanging part in big lengthwise clumps (back_locks); -> clumps, the mask, r"""
    f, n = flare, narrow; fr = flare if flare_r is None else flare_r   # (the wearer's right side, the screen's right: the club held down
    # at the side passes along it)
    m = c.shell(crown, 1.6) | c.poly([(30.4, 52), (65.6, 52), (65.6, 58), (63.0, 63.0), (60.6 - n, 66.6), (59.6 - n, 70), (57.8 - n, 73.6), (57.4 - n + fr * 0.5, 82),
                                      (57.2 - n + fr, y_end - 6), (55.2 - n + fr, y_end - 1.6), (48, y_end + v - 1.6), (40.8 + n - f, y_end - 1.6), (38.8 + n - f, y_end - 6),
                                      (38.6 + n - f * 0.5, 82), (38.2 + n, 73.6), (36.4 + n, 70), (35.4 + n, 66.6), (33.0, 63.0), (30.4, 58)])   # (below the shoulders a px in each side: the club held out at the
    # strike's wind-up reached just to its edge)
    lk, r, th = split(c, m, (48, 4), [-90, 79, 90, 101])
    lk = HX.tips(c, lk, r, m, c.above(y_end - 4), tips_k[0], tips_k[1], seed, th)   # (tips_k: the waist's blunt hem, b5)
    m = HX.union(lk)   # (the locked outline, its ragged hem)
    top = m & (c.above(y_top) if top_poly is None else c.poly(top_poly))   # (top_poly: the half up's drawn-back top, its lower edge rising to the knot)
    tl, r2, _ = split(c, top, top_org, list(top_seams))   # (the crown: two clumps parting from the crown's back)
    tl = bigput(c, [q for q in tl if q.sum() >= 4], r2, under=None)
    back_locks(c, m, locks or LONG_N_LOCKS, y_top if top_poly is None else top, seed=seed, lit=lit)
    return tl, m, r

def long_side(c, y_end, seed, back=66.6, sheet=None, tips_k=(1.2, 0.8)):
    """side on: down the back to y_end, the inner edge back off the shoulder (the club held behind it at the strike crosses it); sheet: the
    hanging part's own outline (the waist length's heavy blunt sheet) instead of the strip"""
    hang_ = sheet or [(48, 44), (64, 40), (66.8, 50), (66.6, 62), (back - 0.2, 70), (back + 0.2, y_end - 1), (64.6, y_end), (62.6, y_end - 1.6),
                      (60.6, 72.0), (57.0, 66.0)]
    m = (c.shell(3.0, 1.4) | c.poly(hang_)) & ~hole_side(c, SIDE_FACE)
    lk, r, th = split(c, m, (60, 8), [-150, 66, 88, 120])
    lk = HX.tips(c, lk, r, m, c.above(y_end - 4), tips_k[0], tips_k[1], seed, th)
    lo = [q & c.below(66) for q in lk]; lk = [q & c.above(66) for q in lk]
    lk = bigput(c, [q for q in lk if q.sum() >= 4], r)
    if sheet is None: bigput(c, [q for q in lo if q.sum() >= 4], r, z=44.0, cmask=np.ones((H, W), bool))   # (below the jaw it hangs down the back)
    else:   # (the waist's sheet: lengthwise clumps lit on their top left, no under-layer step: one dark strap read as a slab)
        low = HX.union(lo); sp, _, _ = split(c, low, (54, 40), [40, 62, 72, 82, 200])
        bigput(c, [q for q in sp if q.sum() >= 4], r, z=44.0, under=c.below(y_end - 5), bias=0.2, cmask=np.ones((H, W), bool))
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

# ---- 20 Long curls (b3 r2): curly's crown and long ringlets, each ringlet a corkscrew column (its twists diagonal bands, lit above
#      each crease: the ponytail's and the pigtails' segments are their own); front on they fall over the left shoulder, from behind a
#      low crown of three curls (r1's high crown left a 1-4 row nub of the raised axe and pick heads over it: low, the heads show
#      clearly) over four big ringlets with an uneven hem, 5-7 big shapes in all (r1: a dozen equal lit clumps), each ringlet's
#      twists lit on the light step so the back keeps its clumps on the near-black dye
CL_S_RING = [[(66.4, 49.0), (68.0, 60.0), (68.0, 72.0), (67.0, 89.0)]]
CL_N_RING = [([(40.6, 42.0), (38.0, 52.0), (34.4, 62.0), (32.6, 72.0), (33.0, 81.0)], 4.6), ([(45.4, 44.0), (44.0, 54.0), (42.8, 66.0), (43.0, 77.0), (43.8, 87.0)], 4.6),
             ([(52.4, 45.0), (52.0, 54.0), (52.6, 65.0), (52.2, 75.0), (51.6, 83.0)], 4.6)]
# (three ringlets fanning out to the wearer's left from inside the crown, the outer one over the shoulder, the hem uneven and short of the
# half up's straight lengths; the wearer's right side close, where the rod and the club pass)
CL_W_RING = [[(64.4, 56.0), (66.2, 66.0), (66.4, 77.0), (66.0, 90.0)]]
def curlylong(F):
    c = HC(F)
    if c.fac == 'S':
        spec = [(41.8, 35.0, 7.4, 7.6), (55.4, 34.6, 7.0, 7.4), (34.8, 43.6, 5.6, 6.2), (61.8, 42.4, 5.4, 6.0), (47.8, 44.6, 7.8, 3.8)]
        face = hole_front(c, [(32.4, 99), (34.0, 70.0), (33.4, 58.0), (34.6, 50.0), (37.6, 46.4), (41.0, 47.0), (44.0, 45.8), (47.4, 46.6), (50.6, 45.6),
                              (54.0, 46.6), (57.4, 46.0), (60.0, 47.8), (61.6, 50.0), (62.6, 58.0), (62.0, 70.0), (63.6, 99)]) | c.poly(TUCK_S)
        rings = [(pts, 4.6) for pts in CL_S_RING]   # (the wearer's right side's ringlets tucked behind the ear and the shoulder: the can,
        # the rod and the club are held up on that side)
    elif c.fac == 'N':
        spec = [(41.4, 40.6, 7.6, 7.0), (55.2, 40.6, 7.4, 7.0), (48.4, 39.2, 6.0, 6.2)]   # (b3 r3: the crown low and broad, three dark curl
        # clumps under one thin crescent; the ringlets start under them, so no level seam where they begin (r2 read as a hat: a pale slab
        # lit to the top step over a level row of ringlet tops))
        face = np.zeros((H, W), bool); rings = CL_N_RING
    else:
        spec = [(41.6, 38.6, 5.8, 4.8), (50.0, 33.4, 7.8, 6.0), (60.6, 36.6, 7.4, 6.8), (54.4, 48.2, 6.8, 6.4), (66.0, 46.6, 5.8, 7.0),
                (62.4, 57.8, 6.2, 5.8)]
        face = hole_side(c, [(33.4, 46.4), (36.2, 45.0), (39.0, 45.8), (41.8, 44.8), (44.4, 46.6), (45.8, 50.0), (47.6, 54.0), (50.6, 57.2), (54.0, 59.4),
                             (56.6, 61.6), (58.0, 64.0), (58.6, 128)])
        rings = [(pts, 4.4) for pts in CL_W_RING]
    lk, mass = big_curls(c, spec, face, base=c.shell(2.6, 2.0) & ~face, seed=203)
    if c.fac == 'N':   # (b3 r3 polish: the middle crown curl's top lit like the others' (dark all over it read as a bun on the crown))
        x0, y0, rx0, ry0 = spec[-1]; top = c.ell(x0 - 0.8, y0 - 1.4, rx0 * 0.72, ry0 * 0.62) & ndi.binary_erosion(lk[-1], structure=CROSS) & c.above(y0 + 0.4)
        lpart(c, top, 51.07, np.full((H, W), 9), n_dome(top, R=2.0, f=0.6), cap=BIG_CAP)
    for k, (pts, r) in enumerate(rings):   # (each ringlet a corkscrew over the mass, the outer ones first; from behind under the crown's curls,
        # which they start inside; its creases one step down, not two: on blonde the deep step beside the lit twists read olive)
        corkscrew(c, pts, r, z=(51.045 if c.fac == 'N' else 51.065) + k * 0.002, seed=205 + k, crease=-1, bias=0.12)
    shine_one(c, lk, {'N': lambda: arc(c, 42, 46, 11.0, 2.6, -160, -95), 'S': lambda: arc(c, 48, 50, 16.0, 2.8, -158, -62)}.get(c.fac, lambda: bold(c, cy=50, r=16.0))())
    # (from behind one thin crescent; front on one crisp crescent 3 px at its middle: the bold 5 px band read as a headband)
    done(F, c)

# ---- 21 Half up (b3 r2): the long cut's top half drawn back off the face to a small knot OFF the middle line, on the WEARER'S LEFT on
#      the crown's shoulder (r1 set it on the middle line and from behind the raised tools' heads rested on it: the top knot's
#      lesson, b2 r2); the rest loose to the shoulder blades. Front on (r1 read as a short cut) the left lengths hang in front of the
#      shoulder from under the drawn-back top, a dark line where the top lies over them, long strokes sweep up and back from the
#      hairline and the knot peeks past the crown on the screen's right; the right lengths tucked behind the shoulder (the can, rod
#      and club are raised there). From behind the top is combed across to the knot, the loose lengths below in big clumps
HU_N = (34.6, 41.6)   # the knot from behind (the screen's left: the wearer's left); front on it mirrors to the screen's right
HU_N_LOCKS = [([(48.4, 50.0), (48.4, 66.0), (48.2, 80.0), (48.0, 95.0)], 4.4),
              ([(36.0, 52.0), (36.0, 64.0), (37.6, 76.0), (38.8, 90.0)], 3.6),
              ([(60.0, 52.0), (60.2, 62.0), (58.0, 72.0), (56.6, 88.0)], 3.2),
              ([(42.2, 50.0), (42.4, 66.0), (42.8, 80.0), (43.2, 94.0)], 4.0),
              ([(54.6, 50.0), (54.4, 66.0), (54.0, 80.0), (53.8, 93.0)], 3.8)]
def halfup(F):
    c = HC(F)
    if c.fac == 'S':
        m = (c.shell(2.4, 1.6) | curtains_S(c, 94.0, 26.4)) & ~hole_front(c, FACE_LONG) & ~c.poly(TUCK_S)   # (the wearer's right tucked behind)
        top = m & c.above(51.0); low = m & ~top
        tl, r, th = split(c, top, (63.0, 40.0), [-200, -170, -146, -120, -60])   # (the top combed up and back toward the knot)
        sweep = np.zeros((H, W), bool)
        for a_, b_ in (((38.4, 45.6), (52.0, 37.4)), ((45.6, 44.0), (56.6, 38.6))): sweep |= S.cap_mask(c.hp(*a_), c.hp(*b_), 0.7, 0.55)
        tl = bigput(c, [q for q in tl if q.sum() >= 4], r, under=None, extra=np.where(sweep, -2, 0))
        ll, r2, th2 = split(c, low, (66, 50), [60, 82, 96, 130], swirl=0.05)   # (the left lengths: lengthwise clumps falling from under the top)
        ll = HX.tips(c, ll, r2, low, c.above(82), 1.2, 0.8, 211, th2)
        edge = low & ndi.binary_dilation(top, structure=CROSS, iterations=2)   # (where the drawn-back top lies over them: a dark line)
        hi = [q & c.above(66) for q in ll]; lo = [q & c.below(66) for q in ll]
        bigput(c, [q for q in hi if q.sum() >= 4], r2, extra=np.where(edge, -2, 0))
        bigput(c, [q for q in lo if q.sum() >= 4], r2, z=43.0, cmask=np.ones((H, W), bool), bias=0.16)   # (lit a touch: on blonde the lower
        # lengths in the dark steps read khaki)
        knot_ball(c, 96 - HU_N[0], HU_N[1], 4.8, 4.4, 49.0, org=(96 - HU_N[0] - 1.5, HU_N[1] + 3.0))   # (behind the head: it peeks past the crown)
        lk = tl
    elif c.fac == 'N':   # (b3 r3: the drawn-back top one smooth mass gathered to the knot, its lower edge rising to it, thin strokes converging
        # on it; r2's two long strokes and the wedges between seams across the back of the head read as the bands of a wrap)
        top_poly = [(18, 18), (78, 18), (78, 55.0), (64.0, 55.4), (56.0, 53.6), (48.0, 51.0), (41.6, 48.4), (37.0, 46.6), (18, 46.0)]
        lk, m, r = long_N(c, 93.0, 212, crown=2.2, narrow=0.7, flare=0.0, flare_r=-1.2, locks=HU_N_LOCKS, y_top=51.0, lit=(1, 3),
                          top_org=(HU_N[0] + 2.0, HU_N[1] + 2.0), top_seams=(-30, 60), top_poly=top_poly)
        knot_ball(c, HU_N[0], HU_N[1], 4.8, 4.4, 52.2, wrap=c.ell(HU_N[0] + 3.6, HU_N[1] + 1.2, 1.0, 3.0), org=(HU_N[0] + 2.0, HU_N[1] + 2.0))
        sweep = np.zeros((H, W), bool)   # (thin strokes from round the top's edge, curving in to the knot, each thinning toward it)
        for a_, b_, d_ in (((52.0, 35.8), (44.6, 37.0), (39.4, 39.6)), ((60.4, 39.6), (50.0, 40.6), (40.2, 42.0)), ((64.0, 47.6), (53.0, 45.4), (40.4, 43.8)),
                           ((58.6, 53.2), (49.6, 48.6), (40.0, 45.4))):
            sweep |= S.cap_mask(c.hp(*a_), c.hp(*b_), 0.6, 0.55) | S.cap_mask(c.hp(*b_), c.hp(*d_), 0.55, 0.3)
        p = Part('hair', sweep & c.poly(top_poly) & m & ~c.ell(HU_N[0], HU_N[1], 5.2, 4.8), MAT, n_dome(sweep, R=1.0, f=0.5), 51.3, contour=0, mincl=2,
                 pattern=np.where(sweep, -1, 0), cap=BIG_CAP)
        p.nocontour = ('hair',); c.parts.append(p)
    else:
        lk = long_side(c, 96.0, 214, back=66.0)
        if not c.mir: knot_ball(c, 64.8, 38.4, 5.0, 4.6, 52.2, wrap=c.ell(61.4, 40.2, 1.2, 2.6), org=(62.0, 41.0))   # (W: its
        # own side, at the back of the crown)
        else: knot_ball(c, 66.0, 38.0, 4.8, 4.4, 49.4, org=(64.4, 41.0))   # (E: the far side, behind the head: it peeks past it)
    shine_one(c, lk, bold(c))
    done(F, c)

# ---- 22 Ponytail: pulled back smooth to a tie on the back of the head (under the crown's top: no crown feature), the tail in three
#      clumps hanging to the shoulder blades; front on it shows only beside the neck
PT_S = [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.4), (48, 43.0), (52, 43.4), (55.6, 44.0), (58.8, 45.4),
        (61.2, 47.8), (63.2, 51.2), (64.4, 55.0), (67, 56)]
PT_N = [(43.0, 47.6), (41.6, 55.0), (40.6, 63.0), (40.6, 71.0), (41.4, 79.0), (42.8, 86.4)]   # from behind: full at the nape, a slow S
PT_TIE = (43.0, 46.6)   # b3 r3: from behind the tie and the tail sit off the middle on the wearer's left (on the middle line the raised tool's
# head, the tie and the tail stacked on one vertical and the tail read as the handle: the haft-line check); side on the offset across
# the head is only depth, the tail hangs from the back of the head as before
PT_W = [(67.6, 44.4), (70.6, 49.0), (72.2, 57.0), (72.0, 65.0), (70.8, 74.0), (69.0, 86.0)]   # (to the shoulder blades as from behind:
# the club held behind the back at the strike's wind-up crosses it, where r1's shorter tip ended on it)   # side on: from the tie at the back of the head
def ponytail(F):
    """b3 r2: from behind no line down the crown's middle (a light seam there sat under every raised head and read as the tool's
    handle, the lesson of b1 r3): the hair combed to the tie in strips from both sides, the tie, and the tail its own shape: two long
    smooth locks tapering to one point with a slow S in the fall (the r1 tail was the pigtails' and ringlets' chain of bubbles)"""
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
        base, r, th = split(c, m, (PT_TIE[0], 46), [-180, -132, -40, 0, 50, 130])   # (combed to the tie: strips converging on it from the
        # sides and the crown, no seam on the middle line)
        sweep = np.zeros((H, W), bool)
        for a_, b_ in (((33.6, 57.0), (40.6, 47.6)), ((60.0, 59.0), (45.6, 47.6))):
            sweep |= S.cap_mask(c.hp(*a_), c.hp(*b_), 0.7, 0.6)
        lk = put(c, base, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, extra=np.where(sweep, -2, 0), cap=BIG_CAP)
        tl = tail_locks(c, PT_N, [(0, 3.6), (0.18, 4.6), (0.55, 4.4), (0.78, 3.7), (0.92, 2.0), (1.0, 0.7)], z=52.2, seed=224)   # (full at the nape: a haft
        # behind the back peeked 1-3 px through the notch between a thinner tail, the neck and the collar)
        tie(c, PT_TIE[0], 46.6, 2.8, 1.6)
    else:
        m = c.shell(1.8, 1.2) & ~hole_side(c, HL_W)
        base, r, th = split(c, m, (65, 44), [-180, -120, -60, 0, 60, 120])
        lk = put(c, base, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        tl = tail_locks(c, PT_W, [(0, 2.6), (0.2, 3.6), (0.6, 3.2), (0.88, 1.8), (1.0, 0.7)], z=51.6, seed=226)   # (its lower half a px back and
        # its end 2 px up: the club behind the back at the strike's wind-up passed 1 px off it)
        tie(c, 66.4, 44.2, 1.6, 2.6)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done(F, c)

# ---- 23 Pigtails (b3 r2): a middle part and two soft bunches tied HIGH at the sides of the head (a bump in the outline on each
#      side, at the same height), swelling to the chest and flaring at their ends into ragged tips (the braids are thin segmented
#      plaits with tied ends). Per clip (VARIANT, the r2 ruling): where nothing is raised on the wearer's right (the moves, the axe,
#      the pick, the hoe) both hang in front of the shoulders, so the pair reads at once; in the right-hand tool clips (the can, the
#      rod, the club) the right one hangs behind the shoulder, its gathered root and tie still showing front on, 2 px inside the
#      rod's line. One length in every facing: to the chest front on, side on and down the back
PIG_ROOT = (63.4, 39.6)   # (b3 r3: a px higher and in, so the club raised beside the face keeps 2+ px off the right one front on)   # front on the wearer's left (the screen's right): the gathered root's middle; the right one mirrors it
PIG_HW = [(0, 2.0), (0.14, 3.2), (0.45, 3.7), (0.8, 4.1), (1.0, 4.7)]
PIG_S = [(64.6, 42.4), (68.2, 48.0), (70.6, 56.0), (71.0, 66.0), (70.2, 76.0), (69.4, 85.0)]   # (springing out from the tie, then falling)
PIG_W = [(60.4, 42.6), (61.4, 49.0), (61.2, 58.0), (58.4, 68.0), (54.8, 76.0), (52.0, 85.0)]   # side on, the near one, over the front
# of the shoulder
PIG_W_BACK = [(60.4, 42.6), (62.4, 49.0), (63.6, 58.0), (63.4, 68.0), (62.4, 77.0), (61.8, 91.0)]   # (a little longer, hanging free: the
# club held behind the back at the strike's lead crosses it instead of meeting its end)   # side on, the near one down the back
PIG_N_BACK = [(64.6, 42.4), (64.6, 50.0), (61.2, 57.0), (57.0, 64.0), (54.2, 72.0), (53.0, 85.0)]   # (across the back of the head's lower
# right to the nape, then down beside the spine: clear of the rod raised on that side and the club)   # from behind, the right one down the
# back toward the spine
mx = lambda pts: [(96 - x, y) for x, y in pts]

def pig_root(c, x, y, z=52.8, tie_dx=0.0):
    """the gathered root: a knob of hair standing out of the head (the bump in the outline), the tie a dark band under it"""
    kn = c.ell(x, y, 3.0, 2.6)   # (b3 r3: a bump of 2-3 px at 1x, its top on the light step, so the root reads where the length is behind)
    lpart(c, kn, z, np.where(c.above(y - 0.2), 1, np.where(c.below(y + 1.2), -1, 0)), n_dome(kn, R=2.2, f=0.9) + c.nell(x, y - 2, 6, 6, 0.6), bias=0.16,
          nocontour=(), cap=BIG_CAP + 1)
    tm = c.ell(x + tie_dx, y + 1.7, 2.3, 0.9)   # (the tie across the knob's foot, inside its outline)
    p = Part('hair', tm, MAT, n_dome(tm, R=1.2, f=0.6), z + 0.1, contour=1, mincl=2, pattern=np.where(tm, -2, 0)); p.nocontour = (); c.parts.append(p)

def split_z(c, n0, y, z):
    """the parts drawn since n0: their px under the head's row y moved to depth z (a length going behind the body)"""
    for p in list(c.parts[n0:]):
        lo = p.mask & c.below(y)
        if lo.any():
            q = Part('hair', lo, p.mat, p.normal, z + (p.z - int(p.z)) * 0.1, contour=p.contour, mincl=p.mincl, pattern=p.pattern, bias=p.bias, cap=p.cap)
            q.nocontour = p.nocontour; c.parts.append(q); p.mask = p.mask & ~lo

def pigtails(F):
    c = HC(F); back = variant('pigtails', clip_of(F), c.fac) == 'back'
    if c.fac == 'S':
        m = c.shell(2.0, 1.4) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.6), (47.4, 42.6),
                                                (48.6, 42.6), (52, 43.8), (55.6, 44.4), (58.8, 45.6), (61.2, 48.0), (63.2, 51.2), (64.4, 55.0), (67, 56)])
        part = c.poly([(47.5, 39.0), (48.5, 39.0), (48.6, 43.4), (47.4, 43.4)])
        ll, _, _ = split(c, m & ~part & (PX < c.X(48)), (96 - PIG_ROOT[0], PIG_ROOT[1]), [-150, -110, -60, 0, 60])
        rl, _, _ = split(c, m & ~part & (PX >= c.X(48)), PIG_ROOT, [-180, -120, -70, -30, 30])
        lk = put(c, ll + rl, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP,
                 extra=np.where(c.poly([(47.0, 36.0), (49.0, 36.0), (49.0, 43.0), (47.0, 43.0)]), -1, 0))   # (the part: a dark seam over the top, skin at the hairline)
        bunch(c, PIG_S, PIG_HW, z=51.6, seed=231)   # (the wearer's left: over the front of the shoulder, outside the hands)
        if not back: bunch(c, mx(PIG_S), PIG_HW, z=51.6, seed=232)
        pig_root(c, *PIG_ROOT); pig_root(c, 96 - PIG_ROOT[0], PIG_ROOT[1])
    elif c.fac == 'N':
        m = c.shell(2.0, 1.4) & ~hole_front(c, NAPE)
        ll, _, _ = split(c, m & (PX < c.X(48)), (96 - PIG_ROOT[0], PIG_ROOT[1]), [-60, -22, 18, 52, 100])   # (each half combed to its tie: the
        rl, _, _ = split(c, m & (PX >= c.X(48)), PIG_ROOT, [-120, -158, 162, 128, 80])                      # seams fan from it, none straight across)
        lk = put(c, ll + rl, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP,
                 extra=np.where(c.poly([(47.4, 52.0), (48.6, 52.0), (48.6, 66.0), (47.4, 66.0)]), -2, 0))   # (the part: a dark seam low on the back
        # of the head only; the crown under the raised tools whole: a line down the crown's middle read as the tool's handle)
        n0 = len(c.parts); bunch(c, mx(PIG_S), PIG_HW, z=29.0, seed=233)   # (the wearer's left, the screen's left from behind: over the front of
        # the shoulder, its top beside the head and neck)
        if not back: bunch(c, PIG_S, PIG_HW, z=29.0, seed=234)
        else:
            bunch(c, PIG_N_BACK, PIG_HW, z=52.2, seed=234)   # (the right one down the back toward the spine)
        pig_root(c, 96 - PIG_ROOT[0], PIG_ROOT[1]); pig_root(c, *PIG_ROOT)
    else:
        m = c.shell(2.0, 1.4) & ~hole_side(c, HL_W)
        lk, r, th = split(c, m, (61, 47), [-180, -120, -60, 0, 60]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        rx, ry = 60.0, 39.6
        if c.mir and back:   # (E, the wearer's right in the right-hand clips: down the back, behind the shoulder; under the nape it goes
            # behind the neck and body)
            n0 = len(c.parts); bunch(c, PIG_W_BACK, PIG_HW, z=52.2, seed=239); split_z(c, n0, 60.0, 29.0)
        else:   # (the near one over the front of the shoulder: W always, E where nothing is raised on the right)
            bunch(c, PIG_W, PIG_HW, z=51.6, seed=239)
        pig_root(c, rx, ry)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done(F, c)

# ---- 24 Bun (b3 r2): pulled back smooth into a big round side bun on the WEARER'S LEFT at temple height, low on the side of the
#      head (r1 sat it at the crown's corner and from behind and side on it read as the top knot): from behind it covers the left
#      ear, side on it is the whole bun behind the ear facing W and peeks past the back of the head facing E, front on it peeks
#      beside the head behind the ear on the screen's right. Where the bun lies behind the head the shell is kept whole (cut away
#      there, the bare skull showed through as a pale disc beside it facing E)
def bun(F):
    c = HC(F)
    kz, wrap, cut = 52.2, None, True
    if c.fac == 'S':
        m = c.shell(1.6, 1.2) & ~hole_front(c, HL_S)
        wisps = c.poly([(31.4, 50), (30.0, 56), (30.4, 62.4), (31.8, 60.0), (32.6, 54.0)]) | c.poly([(64.6, 50), (66.0, 56), (65.6, 62.4), (64.2, 60.0), (63.4, 54.0)])
        m = (m | wisps) & ~hole_front(c, [(29, 64), (32.6, 62.0), (33.0, 55.0), (34.2, 46.6), (37.0, 44.6), (48, 43.6), (59.0, 44.6), (61.8, 46.6), (63.0, 55.0),
                                           (63.4, 62.0), (67, 64)])
        cx, cy, rx, ry, kz, cut = 66.0, 51.6, 6.2, 6.0, 48.6, False   # (behind the head and the ear: it peeks round them on the screen's right)
    elif c.fac == 'N':
        m = c.shell(1.0, 1.0) & ~hole_front(c, [(28, 54), (31, 58.0), (35, 61.6), (39.6, 63.8), (43.6, 64.6), (46.4, 66.2), (48, 67.0), (49.6, 66.2),
                                                (52.4, 64.6), (56.4, 63.8), (61, 61.6), (65, 58.0), (68, 54)])
        cx, cy, rx, ry = 30.0, 53.0, 7.8, 7.2; wrap = c.ell(36.2, 53.2, 1.2, 4.4)
    else:
        m = c.shell(1.2, 1.0) & ~hole_side(c, HL_W)
        if not c.mir: cx, cy, rx, ry = 63.8, 52.6, 6.8, 6.4; wrap = c.ell(58.6, 52.8, 1.2, 4.0)   # (W: its own side, near us, behind the ear)
        else: cx, cy, rx, ry, kz, cut = 67.0, 52.6, 6.4, 6.0, 49.4, False   # (E: the far side, behind the head: it peeks past the back of it)
    km = c.ell(cx, cy, rx, ry)
    base, r, th = split(c, m & ~km if cut else m, (cx, cy + 1), [-180, -110, -40, 30, 100])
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
        buns = [(31.8, 38.6), (64.2, 38.6)] if c.fac == 'N' else [(32.8, 38.6), (63.2, 38.6)]   # (the polish: front on a px in, so the left
        # one (the wearer's right) keeps 3+ px off the club raised beside the face at the strike's wind-up, where it passed about 2 px off)
    else:
        m = c.shell(1.6, 1.2) & ~hole_side(c, HL_W)
        lk, r, th = split(c, m, (56, 34), [-180, -100, -20, 60, 140]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        buns = [(55.6, 33.4)]
    for x, y in buns: knot_ball(c, x, y, 5.2, 5.0, 52.2, wrap=c.ell(x + (1.6 if x < 48 else -1.6) if not c.side else x, y + 4.0, 2.8, 1.0))
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done(F, c)

# ---- 26 Braids (b3 r2): a middle part and two braids from under the ears to the chest: thin plaits, lobes from each side in turn
#      (a herringbone of dark creases), each ended by a dark tie and a small flared tuft (the pigtails are soft bunches tied high).
#      Per clip (VARIANT): both in front of the shoulders where nothing is raised on the wearer's right; in the can, rod and club
#      clips the right one hangs behind the shoulder, its root and a tie at it peeking out under the ear front on, 2 px inside the
#      rod's line. One length in every facing
BR_S = [(62.6, 60.2), (64.0, 66.0), (64.8, 72.0), (64.9, 78.0), (64.6, 84.0), (64.2, 89.4)]   # front on the wearer's left, over the
# front of the shoulder, outside the hands (across the chest the axe's and hoe's heads held at their wind-ups touched it)
BR_W = [(59.4, 58.4), (57.6, 63.6), (54.2, 69.0), (50.6, 74.6), (48.8, 80.6), (48.2, 87.6)]   # side on, the near one over the front of
# the shoulder
BR_E_BACK = [(61.0, 58.0), (62.4, 64.0), (63.2, 70.0), (63.4, 76.0), (63.2, 82.0), (63.0, 88.0)]
BR_PART = 53.0   # b3 r3: the part from behind, 5 px off the middle on the wearer's right (on the middle line it ran on under the raised
# tools' heads like the haft: LESSONS b1 r3); front on it mirrors to 43
BR_N_L = [(37.4, 53.6), (34.6, 59.0), (32.6, 65.0), (32.0, 71.0), (32.6, 76.6)]   # from behind the wearer's left: from the nape's side over the
# top of the shoulder (it goes on down the front), drawn over the back of the head and the shoulder so it shows in every clip
def braids(F):
    c = HC(F); vk = variant('braids', clip_of(F), c.fac); back = vk in ('back', 'back_club')
    if c.fac == 'S':
        pf = 96 - BR_PART   # (front on the part on the screen's left: the wearer's right, as from behind)
        m = c.shell(2.0, 1.4) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (pf - 0.6, 43.0), (pf + 0.6, 43.0),
                                                (48, 43.4), (52, 43.8), (55.6, 44.4), (58.8, 45.6), (61.2, 48.0), (63.2, 51.2), (64.4, 55.0), (67, 56)])
        part = c.poly([(pf - 0.5, 39.4), (pf + 0.5, 39.4), (pf + 0.6, 43.8), (pf - 0.4, 43.8)])   # (skin at the hairline, a dark seam over the top)
        ll, _, _ = split(c, m & ~part & (PX < c.X(pf)), (36, 62), [-150, -100, -60, -20, 60])
        rl, _, _ = split(c, m & ~part & (PX >= c.X(pf)), (60, 62), [-180, -130, -95, -60, -30, 30])
        lk = put(c, ll + rl, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP,
                 extra=np.where(c.poly([(pf - 1, 36.0), (pf + 1, 36.0), (pf + 1, 43.0), (pf - 1, 43.0)]), -1, 0))
        plait(c, BR_S, 2.6, z=52.6, seed=262, tie_at=True)
        if not back: plait(c, mx(BR_S), 2.6, z=52.6, seed=263, tie_at=True)
        else:   # (the right one behind the shoulder: its tied start shows under the ear, a bump of 2-3 px at 1x, lit on top)
            if vk == 'back': plait(c, [(34.0, 58.8), (32.8, 63.4)], 2.8, z=52.6, seed=263, tie_at=True, tuft=1.2)   # (2 px off the rod's grip at
            # its power and the can's arm)
    elif c.fac == 'N':
        m = c.shell(2.0, 1.4) & ~hole_front(c, NAPE)
        if back: m = m | (c.poly([(49.0, 60.0), (60.8, 57.6), (58.0, 64.6), (52.6, 66.8), (49.6, 64.0)]) & ~c.below(67.0))   # (the right side's hair
        # gathered down into the braid at the nape: a slit of neck between them showed the hoe's haft behind)
        ll, _, _ = split(c, m & (PX < c.X(BR_PART)), (37, 56), [-150, -114, -80, -48, -18, 40])   # (each half combed down to its braid)
        rl, _, _ = split(c, m & (PX >= c.X(BR_PART)), (60, 56), [-30, -70, -110, 140])
        lk = put(c, ll + rl, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP,
                 extra=np.where(c.poly([(BR_PART - 0.6, 44.0), (BR_PART + 0.6, 44.0), (BR_PART + 0.6, 66.0), (BR_PART - 0.6, 66.0)]), -2, 0))
        plait(c, BR_N_L, 2.6, z=52.4, seed=264)   # (the wearer's left, over the shoulder: visible in every clip)
        if not back: plait(c, mx(BR_N_L), 2.6, z=52.4, seed=265)
        else:
            bp = [(60.4, 59.6), (57.2, 65), (55.0, 70), (54.0, 76), (53.4, 82), (53.0, 87)] if F.body == 'f' else \
                 [(60.4, 59.6), (57.6, 65), (56.0, 70), (54.8, 76), (53.6, 82), (53.0, 87)]   # (in to the spine and down it, hers a px in)
            plait(c, bp, 2.6, z=52.2, seed=266, tie_at=True)
    else:
        m = c.shell(2.0, 1.4) & ~hole_side(c, HL_W)
        lk, r, th = split(c, m, (60, 56), [-180, -120, -60, 0, 60]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        if c.mir and back: plait(c, BR_E_BACK, 2.6, z=44.0, seed=269, tie_at=True)   # (E in the right-hand clips: down the back)
        else: plait(c, BR_W, 2.6, z=51.6, seed=269, tie_at=True)   # (the near one over the front of the shoulder)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done(F, c)

# ================================================================ the beards (P1f step 5b; PIPELINE 10.6b). src/custom.js LOOK_OPTS.beard,
# each the layer pl_beard_<id>: wardrobe378 draws it UNDER the hair (WD_Z beard 60, hair 65) and colours it from the beard slot (its
# default the hair's), so it is drawn in the hair slot's key set as a hairstyle is, ONCE per body, facing and pitch, and pasted
# (hair2v: no follow-through, 0 px drift). A beard is a face feature: facing S it rides the face's marks where they move on the head
# (ftilt, fturn: hair2v.face_shift), so the moustache never slides over the nose or the mouth. The face's marks are stamped on the
# base under the layer, so every beard leaves every mouth the face draws clear (the plain one, her lower lip, the hurt's grimace and
# O): the mouth reads. Facing N only a full beard's sides past the jaw show (behind the neck: the rest is hidden by the head).
BEARD_Z = 50.4   # over the head (50), under the ear side on (51)

class BC(HC):
    """a beard's context: the hair context with the face's own offset facing S (the head tipped or turned: the marks move on it)"""
    def __init__(s, F):
        lag = getattr(F, 'lag', (0, 0, 0)); F.lag = (0, 0) + tuple(lag[2:])   # (no follow-through: a beard is on the jaw)
        try: HC.__init__(s, F)
        finally: F.lag = lag
        s.fx, s.fy = (int(getattr(F, 'fturn', 0) or 0), int(getattr(F, 'ftilt', 0) or 0)) if F.fac == 'S' else (0, 0)
        s.sk = np.roll(np.roll(s.skull, s.fy, 0), s.fx, 1)   # (the head where the face sits on it)
        s.din = ndi.distance_transform_edt(s.sk); s.dout = ndi.distance_transform_edt(~s.sk)
    def hp(s, x, y):
        x2, y2 = HC.hp(s, x, y); return x2 + s.fx, y2 + s.fy
    def above(s, y): return PY < y + s.hy + s.fy
    def below(s, y): return PY >= y + s.hy + s.fy

def _tok(x, y, rows, mir=False):
    """a face stamp's pixels (the render's own placing: each row flipped when mirrored)"""
    m = np.zeros((H, W), bool)
    for r, row in enumerate(rows):
        row = row[::-1] if mir else row
        for k, ch in enumerate(row):
            if ch not in ' .' and 0 <= y + r < H and 0 <= x + k < W: m[y + r, x + k] = True
    return m

# every mouth the face draws (style2x face_marks and the side face): the plain one with her lower lip, the hurt's grimace and its O
MOUTHS_S = [(45, 64, ['.rrrrr', '..RRR.']), (45, 64, ['rrrrrr', 'rWWWWr', 'rrrrrr']), (46, 63, ['.LLL.', 'LrrrL', 'LrrrL', '.LLL.'])]
MOUTHS_W = [(38, 64, ['rrr', 'RR.']), (37, 63, ['rrrr', 'rWWr', 'rrrr']), (37, 63, ['.LL', 'Lrr', 'Lrr', '.LL'])]
NOSE_S = (48, 59, ['.n', 'nn'])
def mouth_zone(c):
    """the pixels any mouth takes where this frame's face puts it (side on placed as the face's stamps are: hstamp, its middle turned
    with the head and rounded), with the nose facing S: a beard leaves them clear"""
    F = c.F; m = np.zeros((H, W), bool)
    if c.fac == 'N': return m
    if c.fac == 'S':
        for x, y, rows in MOUTHS_S + [NOSE_S]: m |= _tok(x + F.hox + c.fx, y + F.hy + c.fy, rows)
        return m
    keep, anc = F.stamps, dict(F.anchor)
    try:
        for x, y, rows in MOUTHS_W:
            F.stamps = []; F.hstamp(x, y, [list(r) for r in rows]); st = F.stamps[0]; m |= _tok(st[1], st[2], st[3], st[4])
    finally: F.stamps, F.anchor = keep, anc
    return m

def keep_out(c):
    """the mouths and the nose, and a px of skin beside a mouth's corners (a beard's hair against the lips' corners read as the mouth's
    own end): what no beard covers"""
    m = mouth_zone(c); return m | np.roll(m, 1, 1) | np.roll(m, -1, 1)

def lit_steps(F):
    """the bald head's light steps (style2x's head part, as the render steps it): side on the cheek's shadow lies along the back of the
    jaw, and the stubble keeps off it (STANDARD 10b: merged with it, it read as a muzzle or a bruise)"""
    p = [q for q in F.parts if q.name == 'head'][0]; n = p.normal / np.maximum(1e-6, np.linalg.norm(p.normal, axis=0))
    I = n[0] * X2.LIGHT[0] + n[1] * X2.LIGHT[1] + n[2] * X2.LIGHT[2] + p.bias
    return np.where(I < X2.TH[0], 1, np.where(I < X2.TH[1], 2, np.where(I < X2.TH[2], 3, 4))) * p.mask

def beard_part(c, m, z=BEARD_Z, R=2.4, bias=0.06, pat=None, cap=HAIR_CAP, contour=1, mincl=3, glob=None):
    g = glob if glob is not None else c.nell(48 if not c.side else 50, 50, 20, 22, 0.8)
    p = Part('hair', m, MAT, n_dome(m, R=R, f=0.9) * 0.5 + g, z, contour=contour, mincl=mincl, pattern=pat, bias=bias, cap=cap)
    p.nocontour = ('hair',); c.parts.append(p); return p

def beard_glob(c):
    """the beard's own volume (the jaw's round under the face, not the skull's: on the skull's globe it all faced down, one dark mass)"""
    return c.nell(48, 62, 17, 13, 0.6) if c.fac in ('S', 'N') else c.nell(44, 63, 14, 12, 0.6)

def beard_clumps(c, lk, z=BEARD_Z, R=2.6, under=None, cmask=None, seed=1, bias=0.06):
    """a beard's big clumps (LESSONS b2: two to five, each lit over the face's one volume, a 2 px crease where one lies on the one
    before toward its end, the roots merging; the hair's own light capped at the light step), the under-layer a step darker"""
    return put(c, [q for q in lk if q.sum() >= 4], z=z, R=R, under=under if under is not None else np.zeros((H, W), bool),
               cmask=cmask if cmask is not None else np.ones((H, W), bool), seed=seed, bias=bias, lb=0.0, glob=beard_glob(c))

def lit_top(c, n0):
    """the parts drawn since n0 as one small mass: its top row a step lit, its underside two steps down, its ends a step down, no
    dark rim over the skin on top (one flat value read as a smudge)"""
    ps = c.parts[n0:]; m = HX.union([p.mask for p in ps])
    up = m & ~np.roll(m, 1, 0); dn = m & ~np.roll(m, -1, 0); sd = m & (~np.roll(m, 1, 1) | ~np.roll(m, -1, 1)) & ~up & ~dn
    for p in ps:
        p.contour = 0; p.pattern = (p.pattern if p.pattern is not None else 0) + np.where(up, 1, 0) + np.where(dn & ~up, -2, 0) + np.where(sd, -1, 0)

def beard_done(F, c):
    if c.fac == 'N': c.parts = []   # (from behind the head hides every beard: the full beard's corners past the jaw showed as 1-3 px
    # specks beside the neck and the raised shoulders, cut by them and the tools behind; hd_index lets a beard's N frames be empty)
    F.parts += c.parts

# ---- the full beard: from the sideburns (under a style's temples, so no gap opens between them) down the cheeks to a hem 4-5 px under
# the chin, a px or two past the jaw's outline below the ears (the ears stay clear); the moustache over the lip, the mouth open in it
FB_CHEEK_S = [(31.0, 51.6), (35.2, 51.6), (37.6, 54.8), (39.2, 57.6), (40.6, 59.8), (42.2, 61.2), (44.6, 60.8), (47.0, 60.8), (48.0, 61.4),
              (49.0, 61.4), (50.0, 60.8), (52.4, 60.8), (54.8, 61.2), (56.4, 59.8), (57.8, 57.6), (59.4, 54.8), (61.8, 51.6), (66.0, 51.6), (66.0, 80.0),
              (31.0, 80.0)]   # (r2: the sideburns a wedge 3-4 px wide narrowing upward, inward of the 2 px kept for the club: a thin
# stroke in front of the ear read as a helmet's chin strap)   # 
FB_HEM_S = {'m': [(35.4, 65.4), (35.8, 68.0), (37.4, 70.4), (39.8, 72.2), (42.2, 73.4), (44.2, 73.6), (45.8, 74.0), (47.2, 73.6), (48.6, 74.2),
                  (50.0, 73.6), (51.4, 74.0), (53.0, 73.6), (55.0, 73.4), (57.4, 72.2), (59.8, 70.4), (61.4, 68.0), (61.8, 65.4)],
            'f': [(39.0, 66.2), (38.8, 67.6), (39.8, 69.8), (41.0, 71.6), (43.2, 72.6), (44.8, 72.8), (46.2, 73.0), (47.4, 72.8), (48.6, 73.0),
                  (49.8, 72.8), (51.0, 73.0), (52.4, 72.8), (54.2, 72.8), (56.6, 71.6), (57.8, 69.8), (58.2, 67.6), (58.0, 66.2)]}   # (under the
# jaw a scalloped hem, its middle lock the lowest, 3-4 px under the chin; at the sides it starts at the jaw's corner: on the cheeks the
# beard keeps inside the face's outline, where the club and the rod pass the cheek raised on the wearer's right)
FB_SIDE = {'m': [(48.6, 52.0), (51.6, 52.0), (52.0, 60.4), (56.0, 61.6), (60.0, 63.2), (60.8, 63.4), (61.4, 66.4), (59.6, 69.4), (56.6, 71.6), (52.4, 73.6),
                 (48.6, 75.0), (45.8, 76.0), (43.6, 75.2), (41.8, 75.0), (40.0, 73.6), (38.2, 71.2), (37.4, 67.4), (37.6, 66.4), (36.6, 62.6),
                 (35.4, 62.0), (36.0, 60.8), (39.0, 60.8), (42.2, 60.6), (44.2, 59.6), (46.0, 57.4), (47.4, 54.8)],
           'f': [(48.6, 52.0), (51.6, 52.0), (52.0, 60.4), (55.8, 61.4), (59.6, 62.6), (60.2, 62.8), (60.6, 65.6), (58.8, 68.4), (55.8, 70.6), (51.8, 72.6),
                 (48.2, 74.0), (45.6, 75.2), (43.6, 74.6), (41.8, 74.4), (40.2, 73.0), (38.4, 70.8), (37.8, 67.2), (37.8, 66.2), (36.8, 62.6),
                 (35.6, 62.0), (36.2, 60.8), (39.0, 60.8), (42.2, 60.6), (44.2, 59.6), (46.0, 57.4), (47.4, 54.8)]}
def full_mask(c, f):
    if c.fac in ('S', 'N'):
        low = 66.0 if f == 'm' else 70.0   # (her jaw's corner is narrower: the club passes it a px off down to row 70)
        cheek = c.above(low) & ~c.poly(FB_HEM_S[F_(c)])
        return ((c.sk & ~(cheek & (c.din <= np.where(c.above(66.0), 3.0, 2.0)))) | c.poly(FB_HEM_S[F_(c)])) & c.poly(FB_CHEEK_S)   # (on the
        # cheeks inside the outline, the sideburns a px in from it: the club raised beside the face at the strike passes the face's
        # outline a px off it, diagonally)
    return c.poly(FB_SIDE[F_(c)])
def F_(c): return 'f' if c.F.body == 'f' else 'm'

def beard_full(F):
    c = BC(F); f = F_(c)
    m = full_mask(c, f) & ~keep_out(c)
    if c.fac == 'S':
        X = lambda x: c.hp(x, 0)[0]
        mo = m & c.above(66.6) & (PX >= X(41.8)) & (PX < X(55.4))   # (the moustache: over the lip, down beside the mouth's corners)
        lk, r, th = split(c, m & ~mo, (48.5, 46.0), [12, 58, 80, 100, 122], wig=(5.0, 9.0))   # (locks falling from the cheeks to the
        # chin, the seams curving: straight vertical seams read as boards)
        lk = sorted(lk, key=lambda q: -abs(np.nonzero(q)[1].mean() - X(48.5)))   # (the outer ones first: the middle lock lies over them)
        lk = beard_clumps(c, lk, under=c.below(72.0), cmask=c.below(68.0), seed=301)
        beard_clumps(c, [mo & (PX < X(48.5)), mo & (PX >= X(48.5))], z=BEARD_Z + 0.01, cmask=c.below(62.0), seed=304)
        top = c.sk & (c.din > 3.0) & ~m & ~c.poly(FB_CHEEK_S) & c.below(47.6) & c.above(51.6) & ((PX < X(38.0)) | (PX >= X(59.0)))
        stubble_part(c, top & c.below(49.6), STUBBLE_A[1], BEARD_Z - 0.01); stubble_part(c, top & c.above(49.6), STUBBLE_A[0], BEARD_Z - 0.01)
        # (the sideburns' tops end in the stubble's faint shade, no hard edge: under a style's temples it is hidden)
    elif c.fac != 'N':
        X = lambda x: c.X(x)
        front = (PX < X(43.0)) if not c.mir else (PX > X(43.0))
        mo = m & c.above(65.0) & front
        lk, r, th = split(c, m & ~mo, (54.0, 46.0), [60, 92, 112, 132, 250], wig=(5.0, 9.0))   # (from the sideburn down and forward)
        lk = sorted(lk, key=lambda q: -np.nonzero(q)[1].mean() if not c.mir else np.nonzero(q)[1].mean())   # (the back first, the chin over it)
        beard_clumps(c, lk, under=c.below(71.0), cmask=c.below(66.0), seed=303)
        beard_clumps(c, [mo], z=BEARD_Z + 0.01, seed=305)
    beard_done(F, c)

# ---- the moustache: a bar over the upper lip, under the nose, its ends drooping past the mouth's corners (a skin row between it and
# the mouth, so the mouth reads); side on it stands a px proud of the lip
MO_S = {'m': [(41.0, 64.6), (41.0, 62.6), (42.0, 61.4), (44.0, 60.9), (46.6, 60.9), (48.5, 61.5), (50.4, 60.9), (53.0, 60.9), (55.0, 61.4),
              (56.0, 62.6), (56.0, 64.6), (55.0, 65.8), (54.2, 63.0), (52.6, 62.8), (48.5, 63.0), (44.4, 62.8), (42.8, 63.0), (42.0, 65.8)],
        'f': [(41.6, 64.4), (41.6, 62.6), (42.6, 61.4), (44.4, 60.9), (46.6, 60.9), (48.5, 61.5), (50.4, 60.9), (52.6, 60.9), (54.4, 61.4),
              (55.4, 62.6), (55.4, 64.4), (54.6, 65.4), (53.8, 63.0), (52.4, 62.8), (48.5, 63.0), (44.6, 62.8), (43.2, 63.0), (42.4, 65.4)]}
MO_W = [(35.2, 62.9), (35.6, 61.6), (37.0, 60.9), (40.0, 60.9), (42.4, 61.2), (43.8, 62.4), (44.0, 64.0), (43.2, 65.6), (42.2, 64.0), (41.0, 62.9)]
def beard_moustache(F):
    c = BC(F)
    if c.fac == 'N': beard_done(F, c); return
    n0 = len(c.parts)
    if c.fac == 'S':
        m = c.poly(MO_S[F_(c)]) & ~keep_out(c)
        lk = beard_clumps(c, [m & (PX < c.hp(48.5, 0)[0]), m & (PX >= c.hp(48.5, 0)[0])], cmask=c.below(62.0), seed=311)
    else:
        m = c.poly(MO_W) & ~keep_out(c)
        lk = beard_clumps(c, [m], seed=312)
    lit_top(c, n0)
    beard_done(F, c)

# ---- the goatee: a pointed tuft on the chin under a bare lower lip, hanging 3 px past the chin (side on forward and down)
GT_S = {'m': [(44.2, 68.0), (52.8, 68.0), (54.6, 69.4), (54.6, 71.0), (53.0, 72.4), (51.0, 73.4), (49.4, 74.0), (48.5, 74.4), (47.6, 74.0),
              (46.0, 73.4), (44.0, 72.4), (42.4, 71.0), (42.4, 69.4)],
        'f': [(44.4, 69.0), (52.6, 69.0), (54.2, 70.0), (54.2, 70.8), (52.6, 72.2), (50.8, 73.2), (49.4, 73.8), (48.5, 74.2), (47.6, 73.8),
              (46.2, 73.2), (44.4, 72.2), (42.8, 70.8), (42.8, 69.4)]}   # (on the chin under a bare lower lip, from row 68: at the axe's and
# pick's lift front on the tool's head lies over the chin from there, so the tuft is wholly behind it; its point 2-3 px under the chin,
# clear of the haft's top at the axe's recover and the hoe's lead)
GT_W = {'m': [(38.4, 68.0), (43.2, 68.0), (45.0, 69.8), (45.2, 72.0), (43.8, 73.4), (41.8, 74.2), (40.4, 74.2), (39.2, 73.0), (38.6, 71.4), (38.4, 69.4)],
        'f': [(38.6, 69.0), (43.0, 69.0), (44.6, 69.8), (44.8, 71.6), (43.4, 73.0), (41.6, 73.8), (40.6, 73.8), (39.4, 72.6), (38.8, 71.2), (38.6, 69.4)]}
def beard_goatee(F):
    c = BC(F)
    if c.fac == 'N': beard_done(F, c); return
    m = c.poly((GT_S if c.fac == 'S' else GT_W)[F_(c)]) & ~keep_out(c); n0 = len(c.parts)
    if c.fac == 'S': lk = [m & (PX < c.hp(48.5, 0)[0]), m & (PX >= c.hp(48.5, 0)[0])]
    else: lk = [m & c.above(71.0), m & c.below(71.0)]
    beard_clumps(c, lk, under=c.below(73.0), cmask=c.below(70.0), seed=321)
    lit_top(c, n0)
    beard_done(F, c)

# ---- stubble (STANDARD 10b): its own layer, a SOFT SHADE, never specks, laid see-through over the skin in the hair's darkest step (r2:
# its deep step turned plum to a bruise and ginger and blonde to nothing; the outline step is near-black in every dye, a little of its
# hue, so each reads as stubble). A dense 2 px band along the jaw and the chin's outline, rising in front of the ear to the temple (under
# a style's temples, no bare gap), a faint shade over the whole chin to its outline and the upper lip, and above the band only 3-4 rows
# of shade fading out in two steps, no hard top edge (r1 filled the beard's area side on: one see-through patch read as dirt)
STUBBLE_A = (34, 62, 104)   # its opacity (of 255): the fade's top, the faint shade, the band
STUBBLE_STEP = 0            # the hair slot's step it is drawn in (the outline)
ST_LIP_S = [(42.4, 61.0), (47.6, 61.0), (48.0, 61.4), (49.0, 61.4), (49.4, 61.0), (54.6, 61.0), (54.6, 63.0), (42.4, 63.0)]
ST_LIP_W = [(36.4, 61.0), (42.6, 61.0), (43.2, 63.0), (36.4, 63.0)]
ST_CHIN_S = [(36.0, 66.0), (61.0, 66.0), (61.0, 76.0), (36.0, 76.0)]
ST_SIDE_W = [(49.6, 56.0), (51.6, 56.0), (51.8, 59.6), (55.0, 61.4), (59.6, 63.6), (60.8, 65.8), (58.6, 66.4), (54.4, 63.6), (50.8, 62.0),
             (49.4, 59.8)]   # side on the band in front of the ear and back under it to the jaw's corner, 2 px wide (the lock polish: it
# gathers at the jaw and tapers up: 1 px from row 56 (ST_SIDE_1), then the faint shade to the ear's top and the fade above, never a strap
# of even width up to the temple)
ST_SIDE_1 = [(50.6, 53.0), (51.6, 53.0), (51.6, 56.0), (50.6, 56.0)]
ST_SIDE_F = [(50.2, 50.4), (51.6, 50.4), (51.6, 53.0), (50.2, 53.0)]
ST_SIDE_T = [(50.2, 48.0), (51.6, 48.0), (51.6, 50.4), (50.2, 50.4)]
STUBBLE_CHIN_A = 92   # front on the chin's shade (the lock polish: at night her chin at the faint value read paler than the band round it,
# a pale muzzle; measured at night, the chin now sits within a few levels of the band and well under the bare skin)
def stubble_part(c, m, a, z):
    p = Part('hair', m, MAT, np.stack([np.zeros((H, W)), np.zeros((H, W)), np.ones((H, W))]), z, contour=0, mincl=1,
             pattern=np.full((H, W), -2), cap=HAIR_CAP)   # (flat: one step everywhere; hair2v draws it in STUBBLE_STEP's key)
    p.nocontour = ('hair',); p.alpha = int(a); p.inside = True; p.step = STUBBLE_STEP; c.parts.append(p)

def beard_stubble(F):
    c = BC(F)
    if c.fac == 'N': beard_done(F, c); return
    inner = c.sk & (c.din > 1.0) & ndi.binary_erosion(c.skull, structure=CROSS)   # (off the head's outline, where the face sits and where
    # the head is: hair2v's paste clips it to the frame's own head the same way)
    ko = keep_out(c)
    if c.fac == 'S':
        X = lambda x: c.hp(x, 0)[0]
        ein = np.where(c.above(66.0), 3.0, np.where((PX < X(41.0)) | (PX >= X(56.0)), 2.0, 1.0))   # (2 px in from the outline down the
        # cheeks, a px at the jaw's corners, where the club raised beside the face passes; on the chin's outline, where the pick's and
        # axe's heads at their lift cross a broad shade)
        temple = inner & c.below(47.6) & c.above(51.6) & (c.din > 3.0) & (c.din <= 5.0) & ((PX < X(38.0)) | (PX >= X(59.0)))   # (up to the
        # temple, under a style's sideburn: no bare skin between them)
        reg = (inner & (c.din > ein) & c.poly(FB_CHEEK_S) & ~ko) | temple
        band = reg & ((c.din <= ein + 2.0) | temple)
        faint = reg & ~band & (c.poly(ST_CHIN_S) | c.poly(ST_LIP_S))   # (the whole chin to its outline, and the upper lip)
        chin = faint & c.below(66.0)
        stubble_part(c, chin, STUBBLE_CHIN_A, BEARD_Z + 0.005); faint &= ~chin
        top = np.zeros((H, W), bool)
    else:
        side = c.poly(ST_SIDE_W) | c.poly(ST_SIDE_1)
        reg = inner & (c.poly(FB_SIDE[F_(c)]) | side | c.poly(ST_SIDE_F) | c.poly(ST_SIDE_T)) & ~ko
        band = reg & (((c.din <= 3.2) & ~c.above(60.0)) | side)
        faint = reg & ~band & (c.poly(ST_LIP_W) | c.poly(ST_SIDE_F))   # (the sideburn's top: the faint shade to the ear's top)
        top = reg & c.poly(ST_SIDE_T) & ~band   # (and its fade above)
    d = ndi.distance_transform_edt(~band)
    fade = reg & ~band & ~faint & ~top & (d <= 4.2) & ~(c.poly(ST_CHIN_S) & c.below(66.0) if c.fac == 'S' else np.zeros((H, W), bool))
    if c.fac != 'S': fade &= ~c.above(56.0)   # (side on no shade beside the 1 px strip: it tapers alone into the faint)
    stubble_part(c, top, STUBBLE_A[0], BEARD_Z)
    stubble_part(c, (faint | (fade & (d <= 2.2))) & ~band, STUBBLE_A[1], BEARD_Z)
    stubble_part(c, fade & (d > 2.2), STUBBLE_A[0], BEARD_Z)
    stubble_part(c, band, STUBBLE_A[2], BEARD_Z + 0.01)
    beard_done(F, c)

BEARDS = {'stubble': beard_stubble, 'moustache': beard_moustache, 'goatee': beard_goatee, 'full': beard_full}   # LOOK_OPTS.beard's ids
for _k, _f in BEARDS.items(): S.HAIRS['beard_' + _k] = _f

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

# ================================================================ batch 4 (P1 last: the wardrobe's 15 more styles, WARDROBE_ART in
# src/wardrobe_art378.js; each its own silhouette apart from its legacy style's, LESSONS P1f). The short and medium cuts first.
KEEP_W4 = (37.0, 22.0, 40.0)   # side on, in the head's space: batch 4's tall tops keep 2 px off the axe's and pick's head where it passes the
# FRONT TOP of the head on the lead (W3, E3: the head's top corner reaches x 35 over rows 24-38, above KEEP_W's brow)
def done4(F, c, keep=KEEP_W4):
    if c.side and not (getattr(F, 'pitch', 0.0) or 0.0):
        x = (W - PX - c.ox) if c.mir else (PX - c.ox); y = PY - c.hy
        ko = (x < keep[0]) & (y >= keep[1]) & (y < keep[2])
        for p in c.parts: p.mask = p.mask & ~ko
    done(F, c)

def clipped(c, m, seed, every=2.6, z=50.6, steps=-2):
    """clipped or buzzed hair inside the skull's own outline: short dark hair two steps under the top, in uneven vertical strokes a
    step lighter (LESSONS P1f b1 r4: on a one-step texture two or three long strokes, never many short ones)"""
    if m.sum() < 4: return []
    return put(c, [m], z=z, R=1.8, bias=0.0, lb=0.0, crease=0, under=None, extra=strokes(c, m, seed=seed, every=every) + steps + 1)

def shadow_under(c, top, m, z=50.65, step=-3):
    """the dark row a long top casts on the clipped hair under its edge (the disconnect: an undercut's top overhangs its sides)"""
    sh = m & ndi.binary_dilation(top, structure=CROSS, iterations=2) & ~top & np.roll(top, 2, 0)
    if sh.sum() >= 2: lpart(c, sh, z, step, bias=0.0, cap=2, mincl=2)

# ---- 27 Undercut (legacy: swept): a long top swept back and over to the wearer's left in three or four big clumps, its ends lying
#      over the clipped sides; the sides and back buzzed inside the skull's outline, a dark row under the top's edge (the disconnect)
UC_CLIP_S = [(29, 55), (31.4, 54.6), (32.0, 50.4), (32.8, 47.4), (34.8, 45.6), (38.4, 44.8), (42.0, 44.4), (45, 44.2), (48, 44.0), (51, 44.2),
             (54, 44.4), (57.6, 44.8), (61.2, 45.6), (63.2, 47.4), (64.0, 50.4), (64.6, 54.6), (67, 55)]
UC_NAPE = [(28, 55), (31, 59.4), (34.6, 62.8), (38.6, 64.6), (43, 65.6), (48, 66.2), (53, 65.6), (57.4, 64.6), (61.4, 62.8), (65, 59.4), (68, 55)]
UC_CLIP_W = [(33.0, 45.4), (36.4, 44.6), (39.8, 44.4), (42.8, 45.0), (44.6, 45.4), (45.2, 48.0), (46.2, 51.0), (46.8, 54.0), (48.6, 54.2),
             (49.6, 51.0), (53.0, 49.6), (56.8, 49.8), (58.8, 52.4), (59.6, 56.6), (61.4, 59.4), (64.0, 60.4), (67, 60.6)]
def undercut(F):
    c = HC(F)
    if c.fac == 'S':
        clip = c.shell(0.9, 0.5) & ~hole_front(c, UC_CLIP_S)
        top = c.poly([(32.6, 40.4), (32.0, 36.6), (34.2, 32.0), (38.6, 28.4), (44.6, 26.2), (50.6, 26.0), (56.6, 27.6), (61.6, 30.8), (65.0, 35.4),
                      (66.6, 40.4), (66.4, 44.6), (64.4, 44.0), (61.8, 43.4), (58.8, 43.2), (55.4, 43.2), (52.0, 42.4), (48.6, 41.6),
                      (45.0, 40.8), (41.6, 40.2), (38.4, 39.8), (35.0, 40.0)])   # (b4 r2, the critic: the top overhangs a px at both temples and stops
        # over them, so the clipped temples show under it on both sides and the outline steps in there, as side on)   # (swept over to the wearer's left, its front edge falling to
        # that side, its ends lying over the temple; on the part's side the clipped temple shows under it from row 41)
        lk, r, th = split(c, top, (38, 34), [-160, -40, -8, 20, 52, 90], swirl=0.5)
        lk = HX.tips(c, lk, r, top, c.above(41), 2.2, 1.2, 271, th)
    elif c.fac == 'N':
        clip = c.shell(0.3, 0.1) & ~hole_front(c, UC_NAPE)   # (lock polish: inside the skull's outline, so the outline steps in under the top)
        top = c.poly([(29.2, 47.0), (29.6, 41.0), (32.6, 35.6), (36.6, 31.4), (42.0, 29.0), (48.0, 28.4), (54.0, 29.0), (59.4, 31.4), (63.4, 35.6),
                      (66.4, 41.0), (66.8, 47.0), (63.0, 49.6), (60.0, 48.4), (56.6, 50.8), (53.0, 49.4), (49.4, 51.4), (45.6, 49.6), (42.0, 51.0),
                      (38.6, 49.0), (35.4, 50.2), (32.6, 48.4)])   # (the top's back ends ragged over the buzzed back, well above the nape)
        lk, r, th = split(c, top, (60, 32), [100, 130, 158, 186, 300], swirl=0.45)
        lk = HX.tips(c, lk, r, top, c.above(44), 2.4, 1.4, 272, th)
    else:
        clip = c.shell(0.9, 0.5) & ~hole_side(c, UC_CLIP_W)
        if not c.mir:   # (W, the wearer's left: the sweep's ends falling over the temple)
            top = c.poly([(36.0, 44.4), (35.0, 39.6), (36.0, 34.8), (39.6, 30.6), (45.2, 28.0), (52.0, 28.2), (58.6, 30.8), (63.6, 35.2), (66.4, 40.6),
                          (66.6, 46.0), (64.0, 47.0), (61.0, 45.4), (58.6, 47.8), (55.6, 46.4), (52.4, 49.6), (49.6, 48.0), (46.4, 50.6), (44.6, 47.0),
                          (41.6, 45.4), (38.8, 43.4)])
        else:           # (E, the wearer's right: the part's side, the top combed up and away, the clipped side bare under it)
            top = c.poly([(36.4, 43.4), (35.6, 38.6), (37.0, 33.8), (40.6, 30.2), (46.0, 28.0), (52.6, 28.2), (59.0, 30.8), (63.8, 35.2), (66.4, 40.6),
                          (66.4, 45.6), (63.6, 46.6), (60.6, 45.0), (57.4, 46.4), (54.2, 44.8), (50.6, 45.6), (47.2, 43.8), (43.6, 44.0), (40.2, 42.4)])
        lk, r, th = split(c, top, (40, 40), [-150, -60, -20, 10, 40, 120], swirl=-0.3)
        lk = HX.tips(c, lk, r, top, c.above(40), 2.2, 1.2, 273, th)
    top = HX.union(lk); clip &= ~top
    clipped(c, clip, 274)
    shadow_under(c, top, clip)
    lk = bigput(c, lk, r, bias=0.18)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 50, 17.0, 3.6, -160, -70))
    done4(F, c)

# ---- 28 Quiff (legacy: swept): the front brushed UP into a tall rounded quiff over the middle of the forehead, rolling back over the
#      crown; the sides and back short and tapered two steps darker to the nape (the swept cut's lift is to one side and low)
QF_S = [(32.6, 45.0), (31.6, 41.2), (31.8, 37.6), (33.0, 34.4), (35.2, 31.4), (38.2, 29.2), (41.8, 27.3), (45.6, 25.9), (49.4, 24.7), (53.2, 24.0), (56.8, 23.8), (59.8, 24.4), (62.4, 25.9), (64.4, 28.1), (65.6, 30.9), (65.6, 33.8), (64.6, 35.8), (63.0, 36.8), (63.2, 38.6), (63.8, 40.8), (62.8, 42.8), (61.0, 44.4), (58.6, 45.0), (55.6, 44.8), (52.6, 44.0), (49.4, 43.4), (46.0, 43.0), (42.4, 43.0), (38.8, 43.4), (35.4, 44.2)]
# (b4 r3, the critic: r2's narrow knob over the middle read as a top bun front on: the base as wide as the brow, the mass swept up from the
# wearer's right temple to a crest over the left brow, rolling forward and down over that side, its lip a px or two past the hairline there:
# the overhang, its underside dark with its shadow on the forehead)
QF_W = [(39.8, 45.2), (38.2, 43.2), (37.2, 40.0), (37.0, 36.0), (37.0, 31.0), (37.0, 28.4), (36.6, 27.0), (36.0, 26.4), (35.9, 25.6), (36.4, 24.9), (37.4, 24.0), (38.8, 23.0), (40.0, 22.4), (43.2, 22.9), (46.4, 23.8), (49.4, 25.1), (52.0, 27.0), (54.4, 29.5), (56.4, 32.2), (57.8, 35.0), (58.4, 37.4), (53.0, 38.0), (47.0, 39.6), (42.0, 42.2)]   # (b4 r3 lock polish, the critic's first fix: the
# crest's top rows come forward 2 px past the brow line and the top lower (to y 22.4: higher, the crest stood past
# the hats' cut reach, 14 px round the head and hat, and showed over the cap, the cowboy, the earmuffs' band); it read as a cone;
# the back slope a px or two lower, so the pair with the pompadour (0.79 side on) does not climb)
QF_KEEP = (37.0, 26.0, 40.0)   # (the quiff's own KEEP_W4: the axe's and pick's heads on the lead stand clear of the crest's lip above row 26,
# measured by the tool check; with the lip cut at row 22 the crest could not come forward)
QF_LIP = [(37.0, 28.4), (36.6, 27.0), (36.0, 26.4), (35.9, 25.6), (36.4, 24.9), (37.4, 24.0), (38.8, 23.0)]   # (b4 r3 lock polish: the forward-most point a third down the wall, the top's front corner rounded back over it, so the hats' cut, 14 px
# round the head and hat, still reaches the corner; the lip's points: on a head
# tipped forward they turn back with gravity, `hang`, or the reach's lean carried the lip out of the frame)
# (b4 r3: side on the front stands as a wall at the axe's and pick's lead (x 37,
# KEEP_W4) and rounds over at its top, the top highest toward the FRONT, rounding down to the crown (a curl forward past the wall stood out
# of the frame at the reach's lean): the faux hawk's fin runs on
# back with its spikes to the back of the head)
QF_N = [(54.0, 34.4), (50.0, 32.8), (46.0, 32.2), (42.4, 32.2), (39.2, 33.0), (36.6, 34.6), (34.6, 37.0), (33.4, 40.0), (33.4, 43.0), (40.0, 41.0), (48.0, 39.0)]
# (b4 r3: from behind the crest's back rises over the crown toward the wearer's left (the screen's left), the top sloping up to it with no notch
# (a round of its own there read as a bun), highest off the raised tools' column; with nothing of the crest from behind, the back read as the
# close cuts' dome)
def quiff(F):
    c = HC(F)
    if c.fac == 'S':
        q = c.poly(QF_S)
        m = ((c.shell(1.6, 0.5) | q) & ~hole_front(c, [(29, 52), (31.4, 51.4), (32.2, 49.6), (33.4, 46.6), (35.6, 44.4), (39.0, 43.4),
                       (43.0, 42.8), (48.0, 42.6), (53.0, 42.8), (57.0, 43.4), (60.4, 44.4), (62.6, 46.6), (63.8, 49.6), (64.6, 51.4), (67, 52)])) | q
        top = m & (q | c.above(38.0))
        lk, r, th = split(c, top, (40, 62), [-100, -70, -52, -36, -14], swirl=0.2)   # (four big clumps rising from the hairline, the seams bending
        # over to the wearer's left at the top: brushed up and rolled over to one side)
    elif c.fac == 'N':
        q = c.poly([(36.0, 37.0), (38.6, 34.0), (43.0, 32.6), (48.0, 32.2), (52.4, 32.8), (55.4, 35.0), (48, 39)])   # (low over the middle,
        # where the raised tools pass: no crown feature there)
        q |= c.poly(QF_N)
        sh = (c.shell(2.4, 0.4, 44.0, 8.0) & (PX <= c.X(50))) | c.shell(1.6, 0.4, 44.0, 8.0)   # (b4 r3: fuller on the crest's side, close on the
        # wearer's right: the crop's back is a box square at both top corners)
        m = (sh | q) & ~hole_front(c, [(28, 47.0), (30.8, 49.2), (33.4, 52.4), (36.0, 56.0)] + jag([(38.8, 59.0), (42.0, 61.0),
                       (45.6, 62.0), (48.0, 62.4), (50.4, 62.0), (54.0, 61.0), (57.2, 59.0)], 0.7, 281) + [(59.8, 56.0), (62.6, 52.4), (65.2, 49.2), (68, 47.0)])   # (b4 r3: a
        # tapered back, the short hair rounding up behind the ears to a narrow nape: the crop's back is square at its lower corners)
        top = m & (c.above(46.0) | c.poly([(34, 46), (38, 51.6), (42, 49.0), (46, 53.0), (50, 49.6), (54, 53.4), (58, 49.4), (62, 51.0), (62, 46)]))
        lk, r, th = split(c, top, (48, 34), [-90, 50, 82, 112, 144])   # (the top in three big clumps from the crown, ending ragged over the fade)
    else:
        lip = hang(c, QF_LIP, (37.0, 28.0), g=4.0, L=6.0)   # (g 3: at the reach's lean, pitch 8 with the head 29 px forward, the lip turns
        # back past the wall and the crest stays in the frame)
        q = c.poly(QF_W[:5] + lip + QF_W[5 + len(QF_LIP):])
        m = (c.shell(1.6, 0.5, 44.0, 8.0) | q) & ~hole_side(c, [(36.8, 45.6), (39.6, 44.6), (42.8, 45.4), (45.0, 47.4), (46.2, 50.6), (46.8, 54.0),
                       (48.6, 54.2), (49.8, 51.4), (53.0, 50.0), (56.8, 50.0), (58.8, 52.4), (59.6, 56.4), (61.4, 59.0), (64.0, 60.0), (67, 60.4)])
        top = m & (q | c.above(43.0))   # (the long top over the crown to the back, its ends ragged over the short sides: cut at the wedge's
        # edge it read as a separate piece)
        lk, r, th = split(c, top, (41, 49), [-140, -118, -104, -90, -62, 40], swirl=-0.30)   # (from the hairline: the clumps run up the wall and back
        # over the top, curling forward at their far ends)
    lk = HX.tips(c, lk, r, top, ~q if c.fac != 'N' else c.above(40), 1.6, 1.0, 282, th)
    top = HX.union(lk); side = m & ~top
    if side.sum() > 4 and c.fac != 'N':   # (b4 r2: a band two steps down, no dither: on the reach's frames the dither took another phase)
        put(c, [side], z=50.6, R=1.6, bias=0.05, lb=0.0, crease=0, under=None, extra=np.where(crop_strokes(c) & side, -1, -2), dome_with=top)
    elif side.sum() > 4:   # (b4 r2, the critic: from behind a dark cap with a level hem read as a beanie: the top's ragged ends over a dithered fade)
        keep, st = fade(c, side, 47.0, 62.0, seed=283, snap=True)
        put(c, [side], z=50.6, R=1.6, bias=0.1, lb=0.0, crease=0, under=None, extra=np.where(crop_strokes(c) & side, st + 1, st), dome_with=top)
    if c.fac == 'S':   # (the roll's underside, a step darker: its lowest rows over the forehead, deepest under the lip on the wearer's left)
        qq = c.poly(QF_S)
        roll_under = qq & ~np.roll(qq, 2, 0) & c.below(36.0) | (qq & ~np.roll(qq, 3, 0) & c.below(36.0) & (PX > c.X(50)))
    elif c.side:   # (side on: under the curl's lip at the front top, and the wall's foot at the brow)
        roll_under = c.poly([(34, 21.6), (40, 21.6), (40, 24.0), (34, 24.0)]) | c.poly([(33, 46), (33, 40), (41, 41), (45, 46)])
    else:
        roll_under = None
    lk = bigput(c, lk, r, bias=0.22, under=roll_under)
    shine_one(c, lk, arc(c, 54, 40, 15.0, 3.4, -175, -75) if c.fac == 'S' else arc(c, 50, 40, 17.0, 3.2, -165, -95) if c.side else arc(c, 48, 52, 15.0, 3.0, -150, -70))
    done4(F, c, keep=QF_KEEP)

# ---- 29 Pompadour (legacy: slicked back): a high smooth roll from a high hairline swept up and BACK over the whole top, glossy comb
#      lines and one long shine along them; the sides slicked flat, a ducktail at the nape (the slick's top is flat to the skull)
def pompadour(F):
    c = HC(F); f = F.body == 'f'
    if c.fac == 'S':
        roll = c.poly([(31.8, 46.0), (30.6, 40.0), (31.6, 34.0), (35.0, 29.4), (40.4, 26.6), (46.6, 25.4), (52.6, 25.8), (58.4, 27.8), (62.6, 31.6),
                       (65.0, 36.6), (65.4, 42.0), (64.4, 46.0), (60.0, 41.4), (53.6, 39.6), (48.0, 39.4), (42.0, 39.8), (36.4, 41.6)])
        m = (c.shell(2.2, 1.4) | roll) & ~hole_front(c, [(29, 55), (31.6, 54.2), (32.6, 50.0), (34.6, 46.2), (37.6, 43.0), (41.4, 41.6), (45, 41.2),
                                                         (48, 41.0), (51, 41.2), (54.6, 41.6), (58.4, 43.0), (61.4, 46.2), (63.4, 50.0), (64.4, 54.2), (67, 55)])
        if f: m |= soft(c)
        lk, r, th = split(c, m, (48, 70), [-128, -112, -101, -90, -79, -68, -52])
        band = ray(c, (48, 70), -100.0, 3.2, 34, 44)
    elif c.fac == 'N':
        duck = c.poly([(41, 62), (55, 62), (52.6, 70.2), (48, 74.0), (43.4, 70.2)]) if not f else soft(c) | c.poly([(44, 64), (52, 64), (50.2, 70.6), (48, 72.4), (45.8, 70.6)])
        roll = c.poly([(28.8, 47.0), (29.4, 41.0), (32.6, 36.0), (38.0, 33.2), (48.0, 32.2), (58.0, 33.2), (63.4, 36.0), (66.6, 41.0), (67.2, 47.0), (60, 46), (48, 44), (36, 46)])   # (low from behind:
        # the hoe's edge-on blade at its wind-up stands clear over it)
        m = (c.shell(2.2, 1.1) | roll) & ~hole_front(c, [(28, 57.6), (31, 61.4), (35, 64.2), (40, 66.2), (44, 67.4), (48, 68.0), (52, 67.4), (56, 66.2),
                                                         (61, 64.2), (65, 61.4), (68, 57.6)])   # (lock polish: no ducktail V; the nape broad, its ends ragged)
        m |= c.poly([(27.8, 50.0), (28.4, 58.0), (30.6, 62.4), (33.6, 60.6), (31.4, 54.0)]) | c.poly([(68.2, 50.0), (67.6, 58.0), (65.4, 62.4), (62.4, 60.6), (64.6, 54.0)])
        # (b4 r2, the critic: from behind the slick's ducktail, thin streaks reading as a pinecone: the sides swept back full past the ears, a
        # wider nape, and the back in four big clumps under one crescent)
        lk, r, th = split(c, m, (48, 26), [-90, 64, 84, 98, 118])   # (four broad clumps falling from the crown, the seams fanning down, never
        # meeting in a V at the nape: a scallop shell or a pinecone, the r1 backs' lesson)
        lk = HX.tips(c, lk, r, m, c.above(60), 2.4, 1.4, 296, th)
        lk = bigput(c, lk, r, r0=8.0, bias=0.14)
        shine_one(c, lk, arc(c, 48, 50, 15.4, 3.4, -158, -70))
        done4(F, c); return
    else:
        duck = c.poly([(58, 58), (64.6, 57.0), (67.8, 61.6), (68.8, 64.4), (66.2, 64.0), (62.0, 62.6)]) if not f else soft(c)
        roll = c.poly([(37.0, 44.6), (37.0, 40.0), (37.0, 35.0), (37.4, 30.4), (39.6, 27.2), (43.6, 25.6), (49.0, 25.6), (54.6, 27.4), (59.6, 30.4),
                       (63.0, 35.0), (56.0, 37.0), (48.0, 38.6), (41.6, 41.6)])
        m = (c.shell(2.4, 1.4) | roll | duck) & ~hole_side(c, [(36.6, 44.8), (39.6, 43.6), (43.0, 44.0), (45.2, 45.8), (46.4, 49.6), (47.0, 53.4),
                       (48.8, 53.6), (50.0, 51.0), (53.4, 50.2), (57.0, 50.6), (58.8, 53.2), (59.8, 56.8), (61.6, 59.8), (63.0, 61.0), (66.4, 63.4), (69, 64.6)])
        lk, r, th = split(c, m, (14, 70), [-50, -38, -29, -21, -13, -5, 8])
        band = ray(c, (14, 70), -36.0, 3.0, 40, 52)
    lk = put(c, lk, R=4.4, lb=0.02, bias=0.12)
    shine(c, lk, band & HX.union(lk))
    done4(F, c)

# ---- 30 Faux hawk (legacy: mohawk): a ridge of short spiky tufts pinched up along the middle from the brow to the crown, tallest over
#      the forehead, lower toward the back; the sides short dark clipped hair (not shaved: the mohawk's are skin)
FH_S = [(38.6, 44.0), (37.2, 40.0), (34.2, 33.6), (35.0, 30.4), (37.8, 31.0), (38.6, 27.4), (41.4, 29.2), (42.8, 25.2), (45.4, 28.0), (47.8, 23.6),
        (50.4, 28.0), (52.8, 25.2), (54.6, 29.2), (57.4, 27.4), (58.4, 31.0), (61.2, 30.4), (61.8, 33.6), (58.8, 40.0), (57.6, 44.0)]   # (front on a broad fan, its
# valleys too 5+ px over the skull, so the part over the crown is one mass 24+ px wide: narrower, or swept to one side, it stood on one
# column with the raised axe's and pick's heads at their wind-ups and the frame after: the stack check)
def fauxhawk(F):
    c = HC(F)
    if c.fac == 'S':
        clip = c.shell(1.0, 0.6) & ~hole_front(c, UC_CLIP_S)
        ridge = c.poly(FH_S) | (c.shell(3.2, 1.0, 46.0, 6.0) & c.poly([(39.0, 50), (39.0, 30), (57.0, 30), (57.0, 50)]) & ~hole_front(c, UC_CLIP_S))
        lk, r, th = split(c, ridge, (48, 50), [-160, -122, -106, -94, -82, -70, -56, -20])
        band = ray(c, (48, 50), -101.0, 2.6, 12, 24)
    elif c.fac == 'N':
        clip = c.shell(0.6, 0.4) & ~hole_front(c, UC_NAPE)
        ridge = c.poly([(42.4, 60.0), (41.6, 50.0), (41.0, 42.0), (40.4, 36.6), (41.6, 34.6), (43.0, 32.6), (45.0, 33.4), (46.6, 31.6), (48.4, 32.6),
                        (50.2, 31.6), (52.0, 33.2), (54.0, 32.8), (55.4, 34.8), (55.8, 36.6), (55.2, 42.0), (54.6, 50.0), (53.8, 60.0), (51.0, 63.4), (48.0, 64.0),
                        (45.0, 63.4)])   # (b4 r2, the critic: from behind a plain dome: a strip 14 px wide over sides faded two steps down, inside the
        # outline, no crest over the middle where the raised tools pass)   # (low from behind: its tufts within 4 px of the skull, so the raised
        # heads pass clear over them; the front's height shows front on and side on)   # (a broad tapering strip of tufts down the back: wider at the top
        # than the overhead tools' heads, so they cross it or sit behind its broad top)
        lk, r, th = split(c, ridge, (48, 66), [-160, -116, -102, -92, -82, -72, -60, -20])
        band = ray(c, (48, 66), -100.0, 2.6, 16, 32)
    else:
        clip = c.shell(1.0, 0.6) & ~hole_side(c, UC_CLIP_W)
        fin = [(37.4, 44.6), (36.0, 40.0), (35.0, 35.0), (35.6, 30.4), (37.6, 26.0), (40.2, 32.4), (42.6, 25.6), (45.0, 33.0), (48.0, 27.0), (49.8, 34.0),
               (53.0, 30.0), (54.4, 36.6), (57.6, 33.6), (58.6, 39.6), (61.6, 38.0), (61.4, 43.0), (64.0, 43.6), (62.0, 46.6), (63.6, 50.0), (61.0, 50.6),
               (58.0, 45.0), (54.0, 41.4), (48, 40.6), (43, 41.6), (40.4, 44.8)]
        ridge = c.poly(fin) | (c.shell(1.6, 1.0, 46.0, 6.0) & c.poly([(36, 46), (36, 30), (60, 30), (64, 48), (56, 50)]) & ~hole_side(c, UC_CLIP_W))
        lk, r, th = split(c, ridge, (56, 52), [-170, -136, -116, -98, -80, -60, -36, 10])
        band = arc(c, 52, 50, 19.0, 2.6, -150, -84)
    clip &= ~ridge
    if c.fac == 'N':   # (b4 r2: from behind the clipped back fades into the skin over the nape, so the strip stands alone: as one dome it read as the buzz)
        keep, st_ = fade(c, clip, 54.0, 64.0, seed=302, skin_from=57.0, snap=True); clip &= keep
    clipped(c, clip, 301)
    lk = put(c, lk, R=2.4, cmask=c.below(0.0), crease=-1, crease2=False, bias=0.16)
    shine(c, lk, band & HX.union(lk))
    done4(F, c)

# ---- 31 Receding (legacy: buzzed): the hairline gone far back at both temples (an M) with a thin forelock in the middle, the top thin
#      and close, the sides and back fuller (2-3 px) and a little unkempt over the ears and at the nape: wider at the ears than on top
def receding(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(1.4, 2.6, 50.0, 10.0) & ~hole_front(c, [(28.6, 56), (30.6, 55.6), (31.4, 50.6), (32.6, 46.4), (34.4, 43.0), (36.6, 40.6), (39.4, 39.4),
                       (42.2, 40.6), (44.8, 42.6), (48.0, 44.0), (51.2, 42.6), (53.8, 40.6), (56.6, 39.4), (59.4, 40.6), (61.6, 43.0), (63.4, 46.4),
                       (64.6, 50.6), (65.4, 55.6), (67.4, 56)])   # (the M: both temples bare to row 39, the forelock's point at 44)
        m |= c.poly([(29.0, 47.0), (31.0, 44.6), (32.6, 50.0), (31.6, 55.0), (29.2, 54.4)]) | c.poly([(67.0, 47.0), (65.0, 44.6), (63.4, 50.0), (64.4, 55.0), (66.8, 54.4)])
        lk, r, th = split(c, m, (48, 30), [-90, 30, 72, 108, 150])
        lk = HX.tips(c, lk, r, m, c.above(50), 1.8, 1.2, 311, th)
    elif c.fac == 'N':
        m = c.shell(1.2, 2.6, 48.0, 10.0) & ~hole_front(c, [(27.6, 56), (30.4, 60.6), (34.0, 64.0)] + jag([(38.0, 66.2), (42.0, 67.4), (45.0, 66.6),
                       (48.0, 68.0), (51.0, 66.6), (54.0, 67.4), (58.0, 66.2)], 1.2, 312) + [(62.0, 64.0), (65.6, 60.6), (68.4, 56)])
        m |= c.poly([(28.2, 50.0), (27.6, 56.0), (28.8, 62.0), (31.0, 65.6), (33.0, 62.0), (31.6, 56.0)]) | c.poly([(67.8, 50.0), (68.4, 56.0), (67.2, 62.0), (65.0, 65.6), (63.0, 62.0), (64.4, 56.0)])
        # (lock polish: fuller sides behind the ears straggling past the nape's corners, the horseshoe that's left: its own back, apart from the slick's)
        thin = c.ell(48.6, 40.0, 8.0, 4.6) & ~S.cap_mask(c.hp(46.0, 36.0), c.hp(47.6, 44.0), 0.7, 0.7)   # (lock polish: a clear patch, one strand
        # over it: a small one read as a part)
        m &= ~thin   # (b4 r2, the critic: a thinning crown, the scalp showing through at the top of the head with two strands over it)
        specks(c, thin & c.skull, seed=315, every=4.0)
        lk, r, th = split(c, m, (48, 28), [-90, 40, 70, 96, 122, 144])
        lk = HX.tips(c, lk, r, m, c.above(56), 2.0, 1.4, 313, th)
    else:
        m = c.shell(1.2, 2.6, 50.0, 10.0) & ~hole_side(c, [(40.0, 37.0), (43.6, 37.2), (46.6, 40.0), (48.6, 44.0), (49.4, 48.4), (49.0, 52.6), (50.6, 52.6),
                       (51.6, 49.6), (54.6, 48.6), (58.0, 49.2), (59.6, 52.4), (60.4, 56.6), (62.0, 60.0), (64.4, 61.6), (66.6, 64.0), (69, 64.6)])
        # (the temple bare well back from the brow: the hairline from the crown's front down past the ear's front)
        m &= ~c.poly([(20, 20), (40.6, 20), (40.6, 37.4), (36.0, 45.0), (20, 45)])
        lk, r, th = split(c, m, (56, 30), [-120, -40, 30, 100, 150, 190])
        lk = HX.tips(c, lk, r, m, c.above(52), 2.0, 1.4, 314, th)
    lk = put(c, lk, R=2.6, bias=0.04, lb=0.02)
    shine(c, lk, arc(c, 48 if not c.side else 53, 52, 16.0, 2.6, -150, -100), step=4)
    done4(F, c)

# ---- 32 Cornrows (legacy: crop): tight braided rows from the hairline straight back over the head to the nape, each row a plait of small
#      lobes, the scalp showing between the rows; short braided ends at the nape
CR_S = [[(48.0, 41.6), (48.0, 36.0), (48.0, 28.0)], [(42.2, 42.4), (41.8, 37.0), (43.6, 29.0)], [(53.8, 42.4), (54.2, 37.0), (52.4, 29.0)],
        [(36.8, 44.4), (35.8, 39.6), (39.0, 31.0)], [(59.2, 44.4), (60.2, 39.6), (57.0, 31.0)], [(33.2, 49.6), (32.0, 44.6), (34.6, 36.6)],
        [(62.8, 49.6), (64.0, 44.6), (61.4, 36.6)]]   # (b4 r3: the hairline an arch, highest over the middle, each row starting thin and
# curving in over the top toward the crown, as meridians on the dome: on one level line they read as a striped fringe)
# (b4 r3, the critic: the part lines carried across the top front on: seven rows from their
# own rounded ends on a hairline that follows the temples, each running on over the top to the outline, which scallops over it; the scalp
# between them, as from behind)
CR_N = [[(38.0, 34.6), (37.0, 42.0), (37.4, 52.0), (38.8, 61.0), (39.8, 65.4)], [(44.6, 32.6), (44.4, 41.0), (44.6, 52.0), (45.0, 62.0), (45.4, 67.0)],
        [(51.4, 32.6), (51.6, 41.0), (51.4, 52.0), (51.0, 62.0), (50.6, 67.0)], [(58.0, 34.6), (59.0, 42.0), (58.6, 52.0), (57.2, 61.0), (56.2, 65.4)],
        [(32.4, 40.0), (31.4, 46.0), (31.8, 53.0), (33.6, 59.0)], [(63.6, 40.0), (64.6, 46.0), (64.2, 53.0), (62.4, 59.0)]]   # (b4 r2: six rows 6-7 px
# apart, the scalp between them)
CR_W = [[(38.6, 38.0), (42.0, 33.6), (48.0, 31.6), (55.0, 32.6), (61.4, 36.0), (65.4, 41.6), (67.2, 48.6), (66.8, 56.0)],
        [(37.4, 43.6), (41.6, 38.6), (47.8, 37.0), (54.2, 37.6), (59.6, 41.0), (62.4, 46.0), (63.0, 52.6), (62.8, 60.4)],
        [(40.6, 46.6), (45.4, 43.2), (51.6, 42.4), (56.0, 44.0), (58.0, 47.4), (58.6, 52.0), (58.8, 58.0)],
        [(45.8, 53.0), (46.0, 49.6), (50.6, 48.2), (54.6, 48.6)]]   # (b4 r3, the critic: facing E the side read as plain hair: four rows along
# the side from the hairline back over the head and down behind the ear, about 5.5 px apart so the scalp shows between them; r2's five
# overlapped, and their lit edge, taken across the path, fell on the upper edge one way and the lower the other)
CR_BRAID = {'S': [(62.4, 58.0), (63.6, 66.0), (64.0, 73.0)], 'W': [(64.0, 60.0), (65.0, 67.0), (65.4, 74.0)], 'E': [(63.0, 59.0), (64.4, 63.6), (64.8, 67.4)],
            'N': [(34.0, 58.0), (33.2, 64.0), (32.8, 69.0), (32.8, 74.0)]}   # (b4 r3, the critic, STANDARD 7: the braided end behind the wearer's LEFT
# ear shows on its side in every facing: front on peeking past the jaw (the screen's right), facing W over the neck, facing E past the back of the
# neck on the far side (shorter there: the club held behind at the strike's wind-up lay along its end), from behind hanging from the left
# row's end (the screen's left))
CR_LINE = [(29, 55), (31.4, 54.6), (32.0, 50.4), (32.8, 47.4), (34.6, 45.4), (38.0, 44.0), (42.0, 43.4), (45, 43.2), (48, 43.0), (51, 43.2),
           (54, 43.4), (58.0, 44.0), (61.4, 45.4), (63.2, 47.4), (64.0, 50.4), (64.6, 54.6), (67, 55)]
def cornrow(c, pts, r, z, seed=1, sec=5.6, step=0):
    """one cornrow: a narrow raised row along the path, its edge toward the light (the screen's top left, in every facing) a step up and
    the far edge a step down, gentle chevron creases a step down on alternate sides (a plait seen from above), its front end rounded"""
    m, s_, d, L, w = ribbon(c, pts, [(0, r * 0.75), (0.1, r), (0.9, r), (1, r * 0.85)])
    m &= (s_ >= 0) & (s_ <= L)
    side = d >= 0; ph = (s_ + 0.7 * np.abs(d) + np.where(side, sec / 2, 0.0)) / sec; fr = ph - np.floor(ph)
    pat = np.where((fr > 1.0 - 1.1 / sec) & (np.abs(d) < 0.7 * r), -1, 0)
    lit = m & (~np.roll(m, 1, 0) | ~np.roll(m, 1, 1)); far = m & (~np.roll(m, -1, 0) | ~np.roll(m, -1, 1)) & ~lit
    pat = np.where(lit, 0 if c.side else 1, np.where(far, -1, pat))   # (side on the rows lie along the light: a lit top edge on each made them
    # pale, and at 1x they melted into the scalp between them; there they keep the base step, the scalp lighter)
    if step: pat = np.where(m, np.minimum(pat + step, 1), pat)   # (lock polish, N: the rows on the shaded side a step down, as the head's volume)
    lpart(c, m, z, pat, n_dome(m, R=r, f=0.9) * 0.6 + c.nell(48 if not c.side else 52, 46, 22, 22, 0.8), bias=0.14 if not c.side else 0.0,
          cap=BIG_CAP + 1, mincl=2)
    return m

def cornrows(F):
    c = HC(F)
    rows, r = (CR_S, 2.0) if c.fac == 'S' else (CR_N, 2.3) if c.fac == 'N' else (CR_W, 2.25)   # (lock polish, the critic: side on the scalp
    # between the rows was lit skin as wide as the rows, a hairnet on a bald head: the rows wider, the lines between them 1 px)
    allm = np.zeros((H, W), bool); n0 = len(c.parts)
    for k, pts in enumerate(rows):
        dn = -1 if c.fac == 'N' and pts[0][0] > 50.0 else 0   # (lock polish, the critic: from behind six equal tubes tiled as ribs: the rows on
        # the screen's right, the head's shaded side, a step down)
        allm |= cornrow(c, pts, r, z=51.2 + k * 0.01, seed=320 + k, step=dn)
    env = c.shell(2.4, 1.6) & ~(c.poly([(20, 60), (76, 60), (76, 128), (20, 128)]) if c.fac == 'S' else hole_front(c, UC_NAPE) if c.fac == 'N' else hole_side(c, UC_CLIP_W))
    # (b4 r2, the critic: rows flush on one level hairline read as a striped fringe, and inside a smooth round as a dome: the rows lie flat on
    # the skull, each standing a px or two proud so the outline scallops over it, their own rounded ends making the hairline)
    for p in c.parts[n0:]: p.mask = p.mask & env
    c.parts = c.parts[:n0] + [p for p in c.parts[n0:] if p.mask.sum() >= 2]; allm &= env
    if c.fac in 'SN':   # (front on the partings are the scalp under the roots, the hair's deep step (r2's): in skin they ran down into the
        # forehead and the rows read as a fringe hanging over it; from behind and side on the scalp itself, but over the very top from behind
        # the deep step too: a skin notch in the outline there showed the pick behind as a 1 px sliver)
        gap = (c.shell(0.4, 0.2) & ~hole_front(c, CR_LINE) if c.fac == 'S' else c.shell(1.4, 0.2) & c.above(38.6)) & ~allm
        if gap.sum() > 4: put(c, [gap], z=50.6, R=1.6, bias=-0.2, lb=0.0, crease=0, under=None, extra=np.where(gap, -3, 0), dome_with=allm)
    if c.side:   # (lock polish, the critic: side on the lines between the rows are the scalp in the skin's shadow step, 1 px, so they part the rows
        # without a pale hole at the top front; the skin's own material, so the game gives them the look's skin)
        gap = c.shell(2.0, 0.6) & ~hole_side(c, UC_CLIP_W) & env & ~allm
        if gap.sum() >= 2:
            p_ = Part('hair', gap, 's2_skin', n_dome(c.skull, R=8.0, f=0.6), 50.55, contour=0, mincl=1, pattern=np.where(gap, -2, 0), cap=2)
            p_.nocontour = ('hair',); c.parts.append(p_)
    br = CR_BRAID['E' if c.mir else c.fac]   # (the braided end behind the left ear, in every facing)
    allm |= plait(c, br, 2.0, z=51.4 if c.fac in 'WN' and not c.mir else 29.0, seed=334, sec=3.4, lean=0.6)   # (front on and facing E behind
    # the head and neck, so only what hangs past them shows; facing W and from behind over the neck)
    done4(F, c)

# ---- 33 Bowl cut (legacy: fringe): one smooth round from the crown with a LEVEL rim all round, the fringe 2-3 px over the brows, the rim
#      at the ears' tops side on and level across the back over a buzzed nape (the fringe's sides hang to the jaw in layers)
def bowl(F):
    c = HC(F)
    if c.fac == 'S':
        rim = c.poly([(28.4, 54.6), (28.0, 46.0), (29.4, 40.0), (33.0, 34.4), (38.6, 30.6), (44.6, 28.8), (51.4, 28.8), (57.4, 30.6), (63.0, 34.4),
                      (66.6, 40.0), (68.0, 46.0), (67.6, 54.6), (65.2, 53.8), (64.0, 49.0), (61.6, 47.4), (57.0, 47.0), (52.4, 46.6), (48.0, 46.8),
                      (43.6, 46.6), (39.0, 47.0), (34.4, 47.4), (32.0, 49.0), (30.8, 53.8)])
        m = rim
        lk, r, th = split(c, m, (48, 22), [-90, 50, 66, 82, 98, 114, 130])
    elif c.fac == 'N':
        m = c.poly([(27.8, 58.6), (27.6, 47.0), (29.2, 40.0), (33.0, 34.0), (38.6, 30.4), (44.6, 28.6), (51.4, 28.6), (57.4, 30.4), (63.0, 34.0),
                    (66.8, 40.0), (68.4, 47.0), (68.2, 58.6), (64.4, 58.0), (62.6, 60.6), (60.0, 58.4), (55.0, 58.8), (52.4, 61.0), (50.0, 58.6), (45.0, 58.2), (42.4, 60.8),
                    (40.0, 58.6), (35.0, 58.8), (32.4, 60.4), (30.6, 58.2)])   # (lock polish: a few ends break the level hem over the nape)
        nape = c.shell(0.8, 0.4) & ~hole_front(c, UC_NAPE) & ~m
        clipped(c, nape, 331)
        lk, r, th = split(c, m, (48, 20), [-90, 58, 74, 90, 106, 122])
    else:
        m = c.poly([(34.6, 46.2), (33.6, 41.0), (35.6, 35.4), (40.0, 31.0), (46.0, 28.4), (53.0, 28.2), (59.6, 30.6), (65.0, 35.0), (68.6, 41.0), (69.8, 48.0),
                    (69.6, 55.4), (66.0, 55.8), (62.0, 55.0), (59.0, 52.6), (56.0, 50.8), (52.6, 50.6), (49.0, 50.4), (45.0, 47.6), (40.6, 46.4), (37.0, 46.4)])
        m &= ~(c.poly([(20, 30), (34.8, 30), (34.8, 48), (20, 48)]))
        nape = c.shell(0.8, 0.4) & ~hole_side(c, UC_CLIP_W) & ~m & c.below(54.0)
        clipped(c, nape, 332)
        lk, r, th = split(c, m, (58, 22), [-120, 60, 80, 100, 120, 150, 200])
    lk = bigput(c, lk, r, r0=10.0, bias=0.14)
    rim_l = HX.union(lk) & ~np.roll(HX.union(lk), -2, 0)   # (the rim's lower edge: the ends turned under, a step darker)
    shine_one(c, lk, bold(c, cy=50, r=16.6, w=4.4))
    done4(F, c)

# ---- 34 Side shave (legacy: swoop): long hair from a deep part swept over to the wearer's LEFT and falling to the jaw on that side; the
#      wearer's right side shaved to the skull (the rod, the can and the club are all on the right: nothing long hangs there)
SS_HOLE_S = [(29, 62), (31.2, 60.4), (34.0, 58.6), (35.6, 55.4), (35.8, 50.6), (36.2, 47.4), (37.6, 45.2), (40.0, 44.2), (42.4, 43.8), (45, 43.8), (48, 44.0),
             (51, 44.2), (54, 44.4), (57.6, 44.8), (61.2, 45.6), (63.2, 47.4), (64.0, 50.4), (64.6, 54.6), (67, 55)]   # (front on: the clipped
# side's hairline runs down the temple to the ear, 3-4 px inside the skull's outline, outside the eye's corner)
def sideshave(F):
    c = HC(F)
    if c.fac == 'S':
        shave = c.shell(0.3, 0.2) & ~hole_front(c, SS_HOLE_S) & c.poly([(20, 20), (53.0, 20), (53.0, 34), (49.4, 60), (20, 60)])   # (under the long hair's ragged edge too, so no skin shows between; lock
        # polish, the critic's first fix: front on the clipped side was a 1-2 px sliver that read as an ordinary part: the part 3 px toward
        # the middle and a buzz band 3-4 px wide inside the skull's outline from it down the temple to the ear, the long hair's ragged edge
        # lying over it)
        sw = c.poly([(47.6, 31.0), (49.6, 28.6), (52.0, 27.6), (56.4, 28.4), (62.0, 31.6), (66.2, 37.0), (68.4, 44.0), (69.0, 52.0), (68.6, 60.0),
                     (67.6, 66.0), (66.6, 71.0), (64.4, 70.6), (63.2, 65.0), (62.6, 58.0), (61.4, 51.4), (59.0, 46.6), (55.6, 44.0), (52.4, 42.8),
                     (49.6, 43.2), (47.4, 41.6), (47.8, 39.6), (46.4, 37.4), (47.4, 35.0), (46.6, 33.0)])   # (b4 r2: the part 4 px further over, so front on the shaved temple and the
        # side of the top above it show as a shave, not a swoop)   # (over the forehead from the part, falling past the left temple
        # to the jaw, over the front of the shoulder)
        lk, r, th = split(c, sw, (38, 34), [-120, -6, 22, 48, 74, 160], swirl=0.6)
        lk = HX.tips(c, lk, r, sw, c.above(64), 2.4, 1.4, 341, th)
    elif c.fac == 'N':
        shave = c.shell(0.3, 0.2) & ~hole_front(c, UC_NAPE) & c.poly([(44.0, 20), (80, 20), (80, 70), (44.0, 70)])   # (lock polish, the critic:
        # from behind the clipped half kept the long hair's volume and read as shade: inside the skull's outline, the long side's edge standing
        # 2+ px proud of it)   # (b4 r3: all of the back the
        # long side leaves, to its edge: with a gap between, the bare skull showed as a pink strip)
        sw = c.poly([(57.6, 32.6), (54.6, 29.8), (51.0, 28.8), (45.0, 28.6), (39.0, 30.4), (33.6, 34.4), (29.6, 40.4), (27.6, 48.0), (27.0, 56.0),
                     (27.4, 64.0), (28.6, 69.0), (31.0, 72.0), (33.6, 69.4), (36.0, 70.6), (38.0, 67.0), (41.0, 68.0), (43.0, 64.6), (46.6, 64.0),
                     (50.0, 58.0), (53.4, 50.0), (56.0, 42.0), (58.0, 36.6)])   # (lock polish: its edge over the clipped half rounded and 2-3 px
        # proud of the skull, so the outline steps in where the clipped hair starts)   # (the long side from behind on the screen's left, the wearer's left)
        lk, r, th = split(c, sw, (58, 34), [100, 128, 150, 172, 196, 290], swirl=0.4)
        lk = HX.tips(c, lk, r, sw, c.above(60), 2.6, 1.6, 342, th)
    else:
        if not c.mir:   # (W, the wearer's left: the long side, covering the ear, to the jaw)
            shave = np.zeros((H, W), bool)
            sw = c.poly([(36.4, 44.6), (35.4, 39.4), (37.0, 34.0), (41.4, 29.8), (47.6, 27.8), (54.6, 28.4), (61.0, 31.6), (66.0, 37.0), (68.6, 44.0),
                         (69.6, 52.0), (69.4, 60.0), (68.6, 65.0), (67.0, 69.6), (64.4, 68.4), (61.6, 70.4), (59.0, 68.2), (56.6, 70.2), (55.0, 66.0),
                         (53.6, 60.0), (51.6, 54.4), (48.6, 50.4), (45.0, 47.6), (40.6, 45.6)])
            lk, r, th = split(c, sw, (40, 34), [-150, -30, 10, 40, 70, 100, 140], swirl=0.3)
            lk = HX.tips(c, lk, r, sw, c.above(60), 2.4, 1.4, 343, th)
        else:           # (E, the wearer's right: the shaved side, the long top swept over and away from it)
            shave = c.shell(0.3, 0.2) & ~hole_side(c, UC_CLIP_W) & c.below(35.0)   # (lock polish: inside the skull's outline, under the long top's edge)
            sw = c.poly([(37.4, 41.0), (37.6, 35.6), (40.6, 31.2), (46.0, 28.4), (53.0, 28.0), (59.6, 30.0), (64.6, 34.0), (67.6, 39.6), (68.6, 46.0),
                         (66.0, 45.0), (62.0, 40.4), (56.0, 37.6), (49.0, 36.6), (43.0, 37.6)])
            sw |= c.poly([(62.0, 44.0), (67.6, 44.0), (69.4, 52.0), (69.0, 60.0), (67.8, 67.0), (65.6, 72.0), (63.4, 68.0), (64.4, 60.0), (63.6, 52.0)])   # (the
            # long side's lengths from the far side, hanging behind the back of the head to the jaw)
            lk, r, th = split(c, sw, (40, 40), [-150, -60, -20, 20, 60, 120], swirl=-0.2)
            lk = HX.tips(c, lk, r, sw, c.above(60), 2.0, 1.2, 344, th)
    sw = HX.union(lk); shave &= ~sw
    if shave.sum() > 4:   # (b4 r3, the coordinator's ruling, STANDARD 7: a shaved side is SHORT DARK HAIR, the locked buzz cut's own treatment:
        # a step under the base with uneven strokes a step under that, lit over the head's volume as the buzz is, and a few lighter flecks;
        # no scalp, no pink or maroon. r2's skin with sparse specks read as a rash (E) and a wound (N); r1's band two steps down beside the
        # skin as a maroon wedge)
        edge_sh = shave & ndi.binary_dilation(sw, structure=CROSS)   # (the long hair's 1 px shadow on the buzz where it lies over it)
        put(c, [shave], z=50.6, R=2.0, bias=-0.1, lb=0.0, under=None, crease=0, extra=np.where(edge_sh, -2, -1))   # (the confirm's first fix:
        # the band FLAT in the buzz cut's two dark steps, no strokes (uneven strokes at the hairline read as loose wisps, a messy fringe), inside
        # a crisp hairline that follows the temple)
        flecks(c, shave & ~edge_sh, seed=346, every=12.0)   # (lock polish, the critic: thinner, so the silver dye does not mottle)
        rim = sw & ndi.binary_dilation(shave, structure=CROSS)
        if rim.sum() >= 2:   # (and a lit rim on the long hair's edge over it: with no step in light the two read as one surface)
            p_ = Part('hair', rim, MAT, n_dome(rim, R=1.0, f=0.5), 51.25, contour=0, mincl=1, pattern=np.where(rim, 9, 0), cap=4)
            p_.nocontour = ('hair',); c.parts.append(p_)
    lk = bigput(c, lk, r, bias=0.16)
    shine_one(c, lk, bold(c, cy=52, r=16.0, w=4.2))
    done4(F, c)

BATCHES['b4'] = ['undercut', 'quiff', 'pompadour', 'fauxhawk', 'receding', 'cornrows', 'bowl', 'sideshave']
for _f in (undercut, quiff, pompadour, fauxhawk, receding, cornrows, bowl, sideshave): S.HAIRS[_f.__name__] = _f

# ================================================================ batch 5: the long and tied styles (LESSONS P1f b3: the long-hair rules,
# BACK_AT, lag; the tied ones carry their tie in the acc slot, WARDROBE_ART's slots ["hair","acc"]: wardrobe378 wdMaps2 maps it to the
# look's head piece colour, `headacc`)
TIE_MAT = 's2_tie'   # (hair2v keys it to the acc slot's v2 ramp, key set (b); hair_parts leaves it, as it does not start with s2_hair)
def tie_acc(c, m, z=52.8):
    """a hair tie or band in the acc slot: a small solid band, lit on its top left, its outline the slot's own"""
    if m.sum() < 2: return m
    ys = np.nonzero(m)[0]; top = PY < ys.mean() + 0.5 if len(ys) else np.zeros((H, W), bool)
    p = Part('hair', m, TIE_MAT, np.stack([np.zeros((H, W)), np.zeros((H, W)), np.ones((H, W))]), z, contour=1, mincl=2,
             pattern=np.where(top, 1, 0), bias=0.0)   # (drill 2 critic: flat, its top a step lit: two of its ramp's steps, not five)
    p.nocontour = (); c.parts.append(p); return m

# ---- 35 Waist length (legacy: long): a blunt heavy fringe 2-3 px over the brows and straight lengths past the waist to the hips, a
#      LEVEL blunt hem, no flare (long: a middle part, flaring to a V at the waist)
WAIST_FRINGE_S = [(31.6, 52), (33.4, 47.6), (36.0, 46.6), (39.2, 47.2), (42.4, 46.4), (45.4, 47.0), (48.4, 46.2), (51.4, 47.0), (54.6, 46.4), (57.8, 47.2),
                  (60.4, 46.6), (62.6, 47.6), (64.4, 52)]
WAIST_END = 113.0   # (b5 r1, the coordinator: long-waist 0.93 and halfup-waist 0.89 from behind and side on: the waist length past the hips,
# clearly longer than the long cut's V at y 104 in every facing, front on its length past the hips at the side)
WAIST_TIPS = (0.3, 0.3)   # (the hem blunt and level: the long cut's ragged tips, 1-2 px, read as its V)
WAIST_FL = (-2.0, -3.0)   # (from behind: the flare on the wearer's left and right, as long_N's: none, the sheet hanging straight and heavy,
# its hem a touch in where the long cut's flares out)
WAIST_NARROW = 1.8   # (from behind straight and heavy, 2 px in each side of the long cut's flaring curtains)
WAIST_N_LOCKS = [(pts[:-1] + [(pts[-1][0], pts[-1][1] + WAIST_END - 102.0)], hw) for pts, hw in LONG_N_LOCKS]   # (the long cut's clumps run on to the hem)
def waist(F):
    c = HC(F)
    if c.fac == 'S':
        fr = c.shell(3.4, 2.2) & ~hole_front(c, [(29.0, 70), (31.0, 60)] + WAIST_FRINGE_S + [(65.0, 60), (67.0, 70)])
        m = (fr | curtains_S(c, WAIST_END, 25.0, x_in=33.0)) & ~c.poly(TUCK_S) & ~hole_front(c, [(32.0, 99), (33.6, 70.0), (33.8, 60.0), (34.4, 52.0), (34.6, 48.0),
                                                                                              (61.4, 48.0), (61.6, 52.0), (62.4, 60.0), (63.6, 70.0), (65.0, 99), (65.6, 104.0),
                                                                                              (67.2, 112.0), (67.2, 128.0)])
        # (the curtain's inner edge 2 px off the pick's and axe's lift, her body too; b5 r1: past the hips its inner edge goes out 2 px, clear of
        # the club swung low at the strike's settle)
        lk, r, th = split(c, m, (48, 22), [-90, 50, 72, 90, 108, 130], swirl=0.0)
        lo = [q & c.below(66) for q in lk]; hi = [q & c.above(66) for q in lk]
        hi = bigput(c, [q for q in hi if q.sum() >= 4], r)
        bigput(c, [q for q in lo if q.sum() >= 4], r, z=43.0, cmask=np.ones((H, W), bool), bias=0.22)
        tail_locks(c, [(65.6, 60.0), (67.4, 68.0), (68.2, 80.0), (68.6, 92.0), (68.8, 101.0), (69.0, WAIST_END - 4.0)], [(0, 2.4), (0.15, 2.8), (0.8, 2.8), (1.0, 2.4)], z=51.5, seed=351,
                   nl=2, crease_from=0.2, under_from=0.8)   # (the wearer's left length over the front of the shoulder to the waist, outside the
        # hands, its end blunt: behind the shoulder only its edge showed, a dark strap; b5 r1: past the hips, its end 4 px over the hem behind,
        # clear of the club swung low at the strike's settle)
        lk = hi
    elif c.fac == 'N': lk, m, r = long_N(c, WAIST_END + 1.0, 352, v=0.0, flare=WAIST_FL[0], flare_r=WAIST_FL[1], narrow=WAIST_NARROW, locks=WAIST_N_LOCKS, tips_k=WAIST_TIPS)   # (a blunt level hem, no V, no flare)
    else:
        e = WAIST_END + 1.0
        lk = long_side(c, e, 353, back=68.4, tips_k=WAIST_TIPS, sheet=[(48, 44), (64, 40), (67.2, 50), (67.8, 62), (68.8, 72), (69.4, 90.0), (69.6, e - 1.0), (69.0, e), (60.2, e),
                                                     (59.4, e - 1.0), (59.8, 100.0), (60.0, 90.0), (60.8, 80.0), (60.4, 72.0), (57.0, 66.0)])   # (b5 r1, own cold read: the long
        # cut's thin strip read as a dark slab side on: a heavy straight sheet to the hips, its hem blunt and level; its inner edge 3 px back
        # off the back over y 72-84, where the club held behind at the strike's wind-up came 1 px short of it)
        fr = c.poly([(34.0, 47.6), (34.0, 42.0), (36.6, 37.6), (42.0, 36.6), (44.0, 47.0), (40.0, 48.4), (36.6, 47.8)]) & ~hole_side(c, SIDE_FACE)   # (the
        # fringe's blunt front over the brow, 2 px off the axe's lead)
        lk += bigput(c, [fr], np.full((H, W), 9.0), bias=0.14, z=51.3)
    shine_one(c, lk, bold(c))
    done4(F, c)

# ---- 36 Lank (legacy: long; horror): flat, thin and greasy from a middle part, no lift at the crown, hanging straight close round the
#      face in a few separate strings, over the cheeks to the chest, the ends thin and uneven with gaps between them; the wearer's right
#      side tucked behind the ear over the cheek only (the rod, the can and the club are raised on that side)
class Snap:
    """the head's context with its points snapped to the head's whole-pixel offset: thin strands drawn on the fractional offset took
    another raster frame to frame (the per-frame drawing against the pasted sprite: hair-fit 21 px on the lank strings)"""
    def __init__(s, c):
        s.c = c; x, y = c.hp(48.0, 48.0); s.fx, s.fy = x - round(x), y - round(y)
    def hp(s, x, y):
        a, b = s.c.hp(x, y); return a - s.fx, b - s.fy
def strings(c, paths, hw0, z, seed, pat_end=-1, bias=0.02, low=None):
    """lank hair's separate strings: each a thin length along its path, tapering to a ragged point, its lower part a step darker, no
    light of its own (greasy: flat, the one shine above)"""
    out = np.zeros((H, W), bool); rng = np.random.RandomState(seed)
    for k, pts in enumerate(paths):
        w0 = hw0 * (0.85 + 0.3 * rng.rand())
        m, s_, d, L, w = ribbon(Snap(c), pts, [(0, w0), (0.6, w0 * 0.9), (0.9, w0 * 0.55), (1, 0.6)])
        m &= (s_ >= 0) & (s_ <= L) & ~out
        if m.sum() < 3: continue
        pat = np.where(s_ > 0.55 * L, pat_end, 0); nrm = n_dome(m, R=2.0, f=0.9) * 0.4 + c.nell(48 if not c.side else 52, 60, 24, 30, 0.6); b_ = bias + 0.04 * rng.rand()
        lo = m & c.below(low) if low else np.zeros((H, W), bool)   # (under the jaw it hangs behind the shoulders and arms, as the long styles' curtains)
        lpart(c, m & ~lo, z + k * 0.001, pat, nrm, bias=b_, cap=BIG_CAP)
        if lo.sum() >= 2: lpart(c, lo, 43.0 + k * 0.001, pat, nrm, bias=b_, cap=BIG_CAP)
        out |= m
    return out
LANK_S_L = [[(62.4, 50.0), (63.4, 60.0), (64.4, 70.0), (64.6, 80.0), (64.6, 87.0)], [(65.0, 51.0), (66.0, 60.0), (67.0, 70.0), (67.6, 82.0), (67.8, 90.0)]]
LANK_S_R = [[(35.6, 50.0), (34.8, 58.0), (34.4, 64.6)], [(33.0, 51.0), (32.2, 58.0), (31.8, 63.0)]]   # (over the cheek outside the eye: over the eye's
# corner the strings read as a bruise, and the face's marks moved them frame to frame)
def lank(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(1.6, 1.4) & ~hole_front(c, [(29, 70), (32.4, 60), (34.6, 50.4), (36.6, 46.0), (40.6, 44.2), (44.6, 43.4), (47.4, 42.4), (48.6, 42.4),
                                                (51.4, 43.4), (55.4, 44.2), (59.4, 46.0), (61.4, 50.4), (63.6, 60), (67, 70)])
        part = c.poly([(47.5, 37.0), (48.5, 37.0), (48.6, 42.6), (47.4, 42.6)])
        lk, r, th = split(c, m & ~part, (48, 30), [-90, 40, 70, 110, 140])
        lk = put(c, lk, R=3.0, under=None, bias=-0.04, cap=BIG_CAP)
        strings(c, LANK_S_L, 2.0, 51.3, 361, low=66.0)
        strings(c, LANK_S_R, 1.8, 51.3, 362)
    elif c.fac == 'N':
        m = c.shell(1.6, 1.2) | c.poly([(30.4, 52), (65.6, 52), (65.4, 60), (62.4, 66.0), (58.0, 72.0), (56.0, 82.0), (36.0, 84.0), (33.4, 76.0), (31.6, 66.0), (30.6, 60)])
        # (b5: a sheet to the shoulder blades, the strings only its ends: gaps higher up showed the hafts behind as slivers)   # (solid to row 74: a
        # haft behind showed in the gaps between the strings as a sliver)
        m &= ~hole_front(c, [(28, 70), (32, 70)]) 
        lk, r, th = split(c, m, (48, 26), [-90, 60, 78, 90, 102, 120])
        lk = put(c, lk, R=3.0, under=None, bias=-0.04, cap=BIG_CAP)
        ps = [[(35.0, 74.0), (34.6, 80.0), (35.0, 84.0)], [(39.6, 76.0), (39.4, 82.0), (39.8, 86.6)],
              [(46.4, 76.0), (46.6, 82.0), (46.4, 86.0)], [(52.6, 74.0), (52.8, 79.0), (52.6, 83.0)], [(57.0, 62.0), (57.2, 66.0), (57.0, 70.0)]]   # (their ends 3+ px
        # over the hoe's blade at its hit and the club at the strike's settle, from behind)
        strings(c, ps[:2], 2.6, 51.2, 363); strings(c, ps[2:3], 4.4, 51.21, 365); strings(c, ps[3:], 2.4, 51.22, 366)   # (the middle a broad string, no
        # gap where the hafts held down pass; the wearer's right short, clear of the rod's hand)
    else:
        m = c.shell(1.6, 1.4) & ~hole_side(c, [(34.4, 46.6), (37.4, 45.6), (40.6, 45.0), (43.6, 46.2), (46.0, 49.0), (47.0, 54.0), (47.6, 60.0), (48.4, 70.0), (48.6, 128)])
        lk, r, th = split(c, m, (60, 20), [-150, 40, 80, 120])
        lk = put(c, lk, R=3.0, under=None, bias=-0.04, cap=BIG_CAP)
        ps = [[(47.0, 52.0), (47.6, 60.0), (48.4, 70.0)], [(52.0, 56.0), (52.4, 66.0), (52.8, 75.0)], [(57.6, 58.0), (58.4, 68.0), (59.4, 80.0), (60.0, 91.0)],
              [(63.0, 56.0), (64.2, 66.0), (65.2, 78.0), (65.6, 92.0)], [(66.6, 52.0), (67.6, 62.0), (68.4, 70.0), (68.6, 77.0)]]
        ps = ps[1:] if c.mir else ps   # (E, the wearer's right: tucked behind the ear, nothing over the cheek's front)
        strings(c, ps, 2.2, 51.3, 364)
    shine_one(c, lk, arc(c, 48 if not c.side else 52, 52, 15.0, 2.0, -150, -95))
    done4(F, c)

# ---- 37 Side ponytail (legacy: ponytail): combed over from the right to ONE tie low on the wearer's left, behind the ear, the tail falling
#      over the front of the left shoulder to the chest (the right-hand tools never meet it); the tie in the acc slot
ST_ROOT = (64.4, 51.0)   # front on (the screen's right: the wearer's left)
ST_S = [(65.8, 53.6), (68.6, 58.0), (69.8, 66.0), (69.4, 75.0), (68.4, 83.6)]
ST_HW = [(0, 2.6), (0.18, 3.8), (0.5, 4.2), (0.8, 3.8), (1.0, 3.2)]
ST_W = [(58.6, 56.0), (56.6, 62.0), (52.8, 68.0), (49.6, 73.0), (48.4, 78.0)]   # side on, facing W (the wearer's left): over the front of the shoulder
ST_N = [(31.0, 55.0), (28.6, 60.0), (28.0, 68.0), (28.8, 77.0), (30.0, 86.0)]   # from behind (the screen's left: the wearer's left), over the shoulder
ST_E_NAPE = [(53.0, 58.0), (59.0, 57.0), (64.0, 59.0), (65.0, 63.0), (62.6, 66.6), (58.6, 68.4), (54.0, 67.4)]   # side on facing E (in W's space)
def sidetail(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(2.0, 1.4) & ~hole_front(c, PT_S)
        lk, r, th = split(c, m, ST_ROOT, [-180, -150, -120, -90, -60, 60], swirl=0.0)
        lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        bunch(c, ST_S, ST_HW, z=51.6, seed=371, nl=2, ntips=3, notch=1.8)
        tie_acc(c, c.ell(ST_ROOT[0] + 0.6, ST_ROOT[1] + 1.4, 2.0, 2.4))
    elif c.fac == 'N':
        m = c.shell(2.0, 1.4) & ~hole_front(c, NAPE)
        lk, r, th = split(c, m, (31.6, 52.0), [-60, -30, 0, 30, 60, 160])
        lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        bunch(c, ST_N, ST_HW, z=29.0, seed=372, nl=2, ntips=3, notch=1.8)
        tie_acc(c, c.ell(31.4, 54.4, 2.2, 2.2))
    else:
        m = c.shell(2.0, 1.4) & ~hole_side(c, HL_W)
        if c.mir: m |= c.shell(1.4, 1.4) & c.poly(ST_E_NAPE)   # (E, the far side's tie hidden: the hair from this side combed back and round
        # the nape to it, down to the hairline there: b5 r1, a plain cap read as the slick's and the space buns' backs, 0.86)
        lk, r, th = split(c, m, (58, 54) if not c.mir else (64, 64), [-180, -120, -60, 0, 60]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        if not c.mir:   # (W: its own side, near us: the tie behind the ear, the tail over the front of the shoulder)
            bunch(c, ST_W, ST_HW, z=51.6, seed=373, nl=2, ntips=3, notch=1.8)
            tie_acc(c, c.ell(58.8, 55.0, 2.4, 2.0))
        # (E: the far side: the head and neck hide it)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done4(F, c)

# ---- 38 Low ponytail (legacy: ponytail): smooth and low, the sides drawn back over the ears' tops to a tie at the NAPE, off the middle on
#      the wearer's right (off the raised tools' column), the tail hanging down the back to the shoulder blades (the ponytail is tied high at
#      the crown's back, the ears clear); the tie in the acc slot
LT_TIE = (55.2, 63.6)   # from behind (the screen's right of the middle: the wearer's RIGHT; b5 r1, the coordinator's ruling on ponytail-lowtail
# 0.90 from behind: on the wearer's left its tail hung in the ponytail's column, so the two backs differed only by the tie's height, inside
# the outline; 7 px off the middle as the braids' right one runs in the right-hand tool clips, clear of the raised tools' column; full
# enough to hide the hoe's haft end at N1, its end over the rod's butt at N8 (measured: 1.6 px in, the axe's haft at N3 stood on it; 2 px out,
# the hoe's blade at N4 and the rod at N1 met it))
LT_N = [(55.2, 65.2), (55.4, 70.0), (55.6, 74.0), (55.4, 78.0), (55.0, 80.6)]   # (7 px off the middle: 4 px off, the raised heads stood on its column)
LT_W = [(63.0, 64.6), (64.0, 68.0), (64.4, 72.0), (64.2, 75.0), (63.8, 77.0)]   # (b5: to the shoulder blades,
# over the club held behind the back at the strike's lead, y 80-85: down past it, the club lay along the tail)
def lowtail(F):
    c = HC(F)
    if c.fac == 'S':
        m = (c.shell(2.2, 2.2) | c.poly([(29.6, 48.0), (28.8, 54.0), (29.6, 60.0), (32.0, 62.0), (34.0, 56.0), (33.6, 48.0)]) |
             c.poly([(66.4, 48.0), (67.2, 54.0), (66.4, 60.0), (64.0, 62.0), (62.0, 56.0), (62.4, 48.0)])) & ~hole_front(c, [(31.0, 70), (33.4, 62), (34.0, 54.0)] + PT_S[3:-3] + [(62.0, 54.0), (62.6, 62), (65.0, 70)])
        lk, r, th = split(c, m, (48, 70), [-150, -120, -100, -80, -60, -30])
        lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
    elif c.fac == 'N':
        m = c.shell(2.2, 1.8) & ~hole_front(c, [(28, 58), (31, 62.0), (35, 64.6), (39.6, 65.6), (43.6, 66.4), (48, 66.8), (52.4, 66.4), (56.4, 65.6), (61, 64.6),
                                                (65, 62.0), (68, 58)])
        lk, r, th = split(c, m, LT_TIE, [-170, -140, -110, -80, -50, -20, 10])   # (combed down to the tie from the crown and the sides)
        lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        tail_locks(c, LT_N, [(0, 3.8), (0.16, 5.6), (0.5, 5.8), (0.8, 4.4), (1.0, 1.4)], z=52.2, seed=381, nl=3)   # (b5 r1, the coordinator:
        # the nape tail full under its tie, on the wearer's right of the spine, where the ponytail's falls narrow from the crown's back on
        # the left)
        tie_acc(c, c.ell(LT_TIE[0], LT_TIE[1] + 0.6, 3.4, 1.9))
    else:
        m = (c.shell(2.2, 1.8) | c.poly([(56, 54), (62, 56), (65.0, 62.0), (63.0, 66.0), (58.0, 62.0)])) & ~hole_side(c, [(32.6, 45.6), (36.2, 45.0), (39.6, 44.6),
                       (42.8, 45.4), (45.2, 47.6), (46.6, 51.6), (47.4, 56.0), (50.0, 57.0), (53.0, 56.6), (56.6, 57.4), (58.4, 60.0), (60.0, 63.0), (62.0, 65.0), (67, 66)])
        # (the hair over the ear's top, drawn back to the nape)
        lk, r, th = split(c, m, (62, 64), [-180, -150, -120, -90, -60, -20])
        lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        tail_locks(c, LT_W, [(0, 2.4), (0.2, 3.2), (0.6, 3.0), (0.88, 1.8), (1.0, 0.7)], z=51.6 if not c.mir else 51.6, seed=382)
        tie_acc(c, c.ell(62.6, 64.4, 1.8, 2.4))
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    done4(F, c)

# ---- 39 Plait (legacy: braids): ONE thick plait DOWN THE BACK (the coordinator's ruling, b5 r1: braids-plait 0.97 side on, two braids
#      versus one plait: the braids show both front on and from behind, the plait hangs down the back), from the nape a little to the
#      wearer's left (on the middle line the raised tools' heads and the plait stood on one vertical: the haft-line check, the ponytail's
#      b3 r3 lesson) to the small of the back, a tie in the acc slot and a tuft at its end; a middle part, the hair drawn back smooth behind
#      the ears. Front on only its top peeks out beside the neck; side on (both sides: it hangs at the back) it hangs behind the back
PL_N = [(41.4, 57.0), (40.8, 63.0), (40.8, 71.0), (40.8, 79.0), (40.2, 87.0), (39.6, 94.0)]   # from behind (the screen's left of the middle; its lower half a touch
# out, over the club's handle at the strike's settle (N5: it hides it) and 2+ px off its head; in toward the spine the axe's haft at N1 stood
# on it, the haft-line check)
PL_W = [(61.4, 58.0), (63.0, 64.0), (63.6, 72.0), (63.4, 80.0), (63.0, 88.0), (62.6, 95.0)]   # side on: from the nape down the back
PL_S = [(55.6, 59.0), (55.8, 66.0), (56.0, 73.0), (56.2, 80.0)]   # front on: behind the neck and the back (the body cuts it), its top
# peeking out between the neck and the shoulder on the screen's right
def zdown(c, n0, y, z):
    """split_z, dropping the parts it leaves empty"""
    split_z(c, n0, y, z); c.parts[n0:] = [p for p in c.parts[n0:] if p.mask.any()]
def plait1(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(2.0, 1.6) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.6), (47.4, 42.6),
                                                (48.6, 42.6), (52, 43.8), (55.6, 44.4), (58.8, 45.6), (61.2, 48.0), (63.2, 51.2), (64.4, 55.0), (67, 56)])
        lk, r, th = split(c, m, (48, 18), [-90, 60, 90, 120, 270])
        lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP,
                 extra=np.where(c.poly([(47.0, 36.0), (49.0, 36.0), (49.0, 43.0), (47.0, 43.0)]), -1, 0))
        plait(c, PL_S, 3.6, z=29.0, seed=391, sec=4.8)
    elif c.fac == 'N':
        m = c.shell(2.0, 1.4) & ~hole_front(c, NAPE)
        lk, r, th = split(c, m, (PL_N[0][0], 60.0), [-160, -120, -80, -40, 0, 40, 100])   # (combed down and in to the plait's start)
        lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        plait(c, PL_N, 3.6, z=52.4, seed=392, sec=4.8, tie_at=True, tuft=3.0)
    else:
        m = c.shell(2.0, 1.4) & ~hole_side(c, HL_W)
        lk, r, th = split(c, m, (62, 60), [-180, -120, -60, 0, 60]); lk = put(c, lk, R=4.0, cmask=np.zeros((H, W), bool), crease=-1, under=None, cap=BIG_CAP)
        n0 = len(c.parts); plait(c, PL_W, 3.2, z=51.6, seed=393, sec=4.6, tie_at=True, tuft=2.8)
        zdown(c, n0, 68.0, 44.0)   # (under the nape it hangs behind the back: the body and the arms in front of it)
    shine_one(c, lk, arc(c, 48 if not c.side else 51, 52, 15.0, 3.0, -150, -75))
    tie_layer(c)
    done4(F, c)
def tie_layer(c):
    """the plait's tie: plait() draws it in the hair; here it goes into the acc slot (the parts in the tie's colour step -2 small ellipses)"""
    for p in c.parts:
        if p.mat == MAT and p.mask.sum() <= 14 and getattr(p, 'pattern', None) is not None and (p.pattern[p.mask] == -2).all() and p.nocontour == ():
            p.mat = TIE_MAT; p.pattern = np.zeros((H, W), int)

# ---- 40 Locs (legacy: long curls): many rope-like locs from a crown of roots, hanging to the chest, each a round rope lit along its upper
#      left with faint ridges across it, uneven in length and a touch apart in tone; front on the right side's behind the shoulder
def locs_set(c, paths, r, z, seed, lit=True):
    out = np.zeros((H, W), bool); rng = np.random.RandomState(seed)
    for k, pts in enumerate(paths):
        rr = r * (0.85 + 0.3 * rng.rand())
        m, s_, d, L, w = ribbon(Snap(c), pts, [(0, rr), (0.85, rr * 0.95), (1, rr * 0.7)])
        m &= (s_ >= 0) & (s_ <= L)
        q = m & ~out
        if q.sum() < 3: continue
        rid = ((s_ + 0.6 * d) % 5.2) > 4.2   # (faint ridges across the rope)
        pat = np.where(rid, -1, 0)
        if lit: pat = np.where((d < -0.3 * rr) & (pat == 0) & (s_ < 0.7 * L), 1, pat)
        pat = np.where(s_ > 0.85 * L, -1, pat)
        lpart(c, q, z + k * 0.001, pat, n_dome(m, R=rr, f=0.9) * 0.7 + c.nell(48 if not c.side else 52, 56, 24, 30, 0.6), bias=(0.10 if k % 2 else -0.02), cap=BIG_CAP + 1)
        out |= m
    return out
LOC_S = [[(62.6, 46.0), (64.2, 56.0), (65.4, 66.0), (66.0, 75.0)], [(65.4, 46.0), (67.2, 56.0), (68.2, 68.0), (68.6, 78.0)],
         [(68.0, 48.0), (69.8, 58.0), (70.6, 70.0), (70.8, 80.0)], [(33.4, 47.0), (31.6, 56.0), (31.2, 64.0)]]
# (b5 r1: the wearer's left locs 2+ px off the eye's outer corner (hair-fit 8-17 px where the blink and the reach's tilted face re-drew the
# eye beside them) and their inner edge at x 63+ under the chin, clear of the axe's and pick's lift at y 69-73; on the wearer's right one
# loc, outside the eye (the club and the rod pass beside the face there, so it cannot move out; the inner one sat on the brow and the eye
# when the reach and the hurt tip the face 3 px)
# (b4 r2: off the eyes' corners: hair over an eye changed with the blink and the reach's tilted face, hair-fit 55 px; the ends 8+ px over the
# club at the strike's settle)
LOCS_TOP_N = 2.4   # (b5 r1: from behind the crown 0.6 px flatter, rope roots lying close: curlylong-locs 0.86, the curls' big crown its own)
LOC_N = [[(33.6, 50.0), (32.0, 60.0), (32.4, 72.0), (33.0, 81.0), (33.4, 88.2)], [(38.0, 52.0), (37.2, 62.0), (37.6, 74.0), (38.2, 88.0)],
         [(42.6, 53.0), (42.2, 64.0), (42.6, 76.0), (42.8, 85.0)], [(47.6, 54.0), (47.6, 66.0), (47.8, 78.0), (48.0, 90.0)],
         [(52.6, 53.0), (52.8, 60.0), (52.6, 66.0)], [(57.0, 52.0), (57.4, 58.0), (57.2, 64.0)], [(61.0, 50.0), (61.4, 55.0), (61.2, 60.0)]]   # (from behind the
# wearer's right short, where the rod's hand and the club pass; the left long; b5 r1: the one right of the middle shorter, to y 66, so the pick's haft
# shows whole through the gap at its N6 (to y 70 it showed 3 px, a sliver; to y 78 the hoe's blade at N4 met its end); b5 r1: the three
# the leftmost 6 px longer (curlylong-locs 0.86 from behind: the locs' long separate ropes, the curls' mass to the shoulders; the next two
# longer met the club's handle hanging at the strike's settle, N5))
LOC_W = [[(46.6, 50.0), (47.0, 58.0), (46.4, 66.0)], [(51.4, 54.0), (52.0, 64.0), (52.2, 74.0)], [(56.4, 56.0), (57.0, 66.0), (57.4, 76.0)],
         [(61.0, 55.0), (62.0, 66.0), (62.4, 77.0)], [(65.4, 52.0), (66.6, 62.0), (67.4, 70.0), (67.6, 76.0)]]   # (side on all over the club held
# behind the back at the strike's wind-up and lead: down past it, the locs and their gaps let it lie along them)   # (side on the ends clear of
# the club held behind the back at the strike's lead, y 80-85, or crossing it)
def locs(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(3.0, 2.0) & ~hole_front(c, [(29, 64), (31.6, 56.0), (33.0, 50.4), (35.0, 46.4), (38.4, 44.6), (42.6, 44.8), (45.6, 43.4), (48.0, 44.6),
                                                (50.6, 43.4), (53.6, 44.8), (57.6, 44.6), (61.0, 46.4), (63.0, 50.4), (64.4, 56.0), (67, 64)])
        roots = [[(x0, 30.0 + abs(x0 - 48) * 0.25), (x0 + (x0 - 48) * 0.18, 44.0)] for x0 in (38.0, 43.0, 48.0, 53.0, 58.0)]
        n0 = len(c.parts); top = locs_set(c, roots, 2.7, 51.2, 401)
        for p_ in c.parts[n0:]: p_.mask = p_.mask & m
        top &= m
        rest = m & ~top
        if rest.sum() > 4: put(c, [rest], R=3.0, under=None, bias=-0.1, crease=0, extra=np.where(rest, -1, 0), cap=BIG_CAP)
        locs_set(c, LOC_S, 2.5, 51.4, 402)
        lk = [top]
    elif c.fac == 'N':
        m = c.shell(LOCS_TOP_N, 2.0) & ~hole_front(c, NAPE)
        roots = [[(x0, 31.0 + abs(x0 - 48) * 0.2), (x0 + (x0 - 48) * 0.12, 54.0)] for x0 in (34.6, 39.6, 44.0, 48.4, 52.8, 57.2, 61.6)]
        n0 = len(c.parts); top = locs_set(c, roots, 2.6, 51.2, 403)
        for p_ in c.parts[n0:]: p_.mask = p_.mask & m
        top &= m
        rest = m & ~top
        if rest.sum() > 4: put(c, [rest], R=3.0, under=None, bias=-0.1, crease=0, extra=np.where(rest, -1, 0), cap=BIG_CAP)
        locs_set(c, LOC_N, 2.6, 51.3, 404)
        lk = [top]
    else:
        m = c.shell(3.0, 2.0) & ~hole_side(c, SIDE_FACE)
        roots = [[(38.0 + k * 5.2, 31.0 + k * 0.6), (40.0 + k * 5.6, 46.0 + k * 1.6)] for k in range(5)]
        n0 = len(c.parts); top = locs_set(c, roots, 2.6, 51.2, 405)
        for p_ in c.parts[n0:]: p_.mask = p_.mask & m
        top &= m
        rest = m & ~top
        if rest.sum() > 4: put(c, [rest], R=3.0, under=None, bias=-0.1, crease=0, extra=np.where(rest, -1, 0), cap=BIG_CAP)
        locs_set(c, LOC_W if not c.mir else LOC_W[1:], 2.5, 51.3, 406)
        lk = [top]
    shine_one(c, lk, arc(c, 48 if not c.side else 52, 52, 15.0, 2.4, -150, -90))
    done4(F, c)

# ---- 41 Gibson updo (legacy: bun): the hair swept UP all round into a big soft roll that frames the face (wide at the temples, full over
#      the forehead), gathered into a small knot high on the crown's back on the wearer's left; from behind the nape swept up smooth
GB_KNOT_N = (32.8, 40.2)   # from behind (the screen's left: the wearer's left), on the crown's shoulder, off the raised tools' column (b5 r1:
# 2 px higher and out, standing out of the outline: inside it the back read as the short cut's; higher, the pick's left point at its N2-N3
# passed 2 px off its top)
GB_NAPE = [(26, 50), (29, 52.0), (33, 54.6), (37.6, 56.6), (42.0, 58.0), (45.6, 59.6), (48, 61.0), (50.4, 59.6), (54.0, 58.0), (58.4, 56.6), (63, 54.6),
           (67, 52.0), (70, 50)]   # (from behind the hairline swept up: the nape bare under the roll, a short point at its middle)
def gibson(F):
    c = HC(F)
    if c.fac == 'S':
        roll = c.poly([(30.6, 53.0), (28.8, 47.0), (28.8, 40.4), (31.0, 34.4), (36.4, 30.4), (42.4, 28.4), (48.0, 28.0), (53.6, 28.4), (59.6, 30.4), (64.6, 34.4),
                       (67.4, 40.0), (67.6, 46.0), (65.4, 52.0), (63.0, 47.4), (59.0, 44.6), (54.0, 43.6), (48.0, 43.4), (42.0, 43.6), (37.0, 44.6), (33.0, 47.4)])
        lk, r, th = split(c, roll, (48, 50), [-180, -150, -120, -96, -72, -40, -10, 30], swirl=0.0)
        lk = bigput(c, lk, r, r0=4.0, bias=0.16, under=c.below(46.0))
        knot_ball(c, 57.0, 28.6, 5.6, 4.8, 50.2, wrap=c.ell(57.0, 32.8, 3.8, 1.0))   # (behind the crown, peeking past it on the screen's right)
    elif c.fac == 'N':   # (b5 r1, the coordinator: short-gibson 0.88 from behind: the roll full and round past the skull all round the back
        # of the head, the nape swept up bare under it (the short cut covers it), the knot standing out on the crown's shoulder)
        m = c.shell(3.4, 3.0, y_side=58.0) & ~hole_front(c, GB_NAPE)
        lk, r, th = split(c, m, GB_KNOT_N, [-30, 0, 30, 60, 90, 120, 150])   # (swept up to the knot: strokes rising from the nape)
        lk = bigput(c, lk, r, r0=6.0, bias=0.1, under=None)
        knot_ball(c, GB_KNOT_N[0], GB_KNOT_N[1], 5.4, 5.0, 52.4, wrap=c.ell(GB_KNOT_N[0] + 1.0, GB_KNOT_N[1] + 4.2, 3.6, 1.0))
    else:
        roll = c.poly([(35.6, 48.6), (34.6, 44.0), (35.6, 38.6), (38.6, 33.6), (43.6, 30.0), (50.0, 28.6), (56.6, 29.6), (62.0, 32.6), (66.0, 37.6), (68.2, 44.0),
                       (68.4, 51.0), (66.8, 57.0), (64.0, 61.6), (60.6, 63.0), (58.0, 60.0), (57.4, 54.0), (54.6, 50.4), (50.4, 49.6), (46.6, 48.6), (43.0, 46.6), (39.6, 47.4)])
        roll &= ~hole_side(c, [(36.0, 49.0), (39.6, 47.6), (43.0, 47.0), (45.6, 49.0), (47.0, 53.0), (49.0, 54.6), (50.6, 52.6), (53.6, 51.6), (56.6, 52.2), (58.0, 55.0), (59.0, 59.0), (61.0, 62.4), (67, 64)])
        lk, r, th = split(c, roll, (58, 58), [-180, -150, -120, -90, -60, -30, 10])
        lk = bigput(c, lk, r, r0=4.0, bias=0.14, under=None)
        if not c.mir: knot_ball(c, 57.0, 28.6, 5.6, 4.8, 52.4, wrap=c.ell(56.6, 32.8, 3.8, 1.0))   # (W: the wearer's left, its own side, on top of the crown's back)
        else: knot_ball(c, 60.6, 29.0, 4.4, 4.0, 50.2)   # (E: the far side, peeking over the crown)
    shine_one(c, lk, bold(c, cy=52, r=17.0, w=3.6))
    done4(F, c)

BATCHES['b5'] = ['waist', 'lank', 'sidetail', 'lowtail', 'plait', 'locs', 'gibson']
for _k, _f in (('waist', waist), ('lank', lank), ('sidetail', sidetail), ('lowtail', lowtail), ('plait', plait1), ('locs', locs), ('gibson', gibson)): S.HAIRS[_k] = _f
SWING.update({'waist': 62, 'lank': 60, 'sidetail': 58, 'lowtail': 62, 'plait': 60, 'locs': 60})

# ================================================================ beards 2 (P1 last: WARDROBE_ART's six more beards; the layers pl_beard_<id>,
# drawn as the four locked ones: hair2v's machinery, the mouth kept clear in every clip, nothing from behind)
CHIN_BARE_S = [(40.6, 60.0), (56.4, 60.0), (57.4, 66.0), (56.6, 72.0), (52.0, 77.0), (45.0, 77.0), (40.4, 72.0), (39.6, 66.0)]
# ---- mutton chops (legacy: full): broad bushy sideburns from the temples down the cheeks, flaring over the jaw's corners, joined by a
#      moustache over the lip; the chin bare (the full beard covers the chin to a hem under it)
def beard_mutton(F):
    c = BC(F); f = F_(c)
    if c.fac == 'N': beard_done(F, c); return
    m = full_mask(c, f) & ~keep_out(c)
    if c.fac == 'S':
        X = lambda x: c.hp(x, 0)[0]
        mo = c.poly(MO_S[f]) & ~keep_out(c)
        chops = m & ~c.poly([(41.4, 60.4), (55.6, 60.4), (56.6, 64.6), (55.4, 66.6), (56.2, 70.6), (53.0, 76.0), (44.0, 76.0), (40.8, 70.6), (41.6, 66.6), (40.4, 64.6)])
        chops &= ~(c.below(69.6) & (PX >= X(40.0)) & (PX < X(57.0)))
        lk, r, th = split(c, chops & ~mo, (48.5, 40.0), [12, 60, 120, 168], wig=(5.0, 9.0))
        beard_clumps(c, lk, under=c.below(66.0), cmask=c.below(60.0), seed=511)
        beard_clumps(c, [mo & (PX < X(48.5)), mo & (PX >= X(48.5))], z=BEARD_Z + 0.01, cmask=c.below(62.0), seed=512)
        top = c.sk & (c.din > 3.0) & ~m & ~c.poly(FB_CHEEK_S) & c.below(47.6) & c.above(51.6) & ((PX < X(38.0)) | (PX >= X(59.0)))
        stubble_part(c, top & c.below(49.6), STUBBLE_A[1], BEARD_Z - 0.01); stubble_part(c, top & c.above(49.6), STUBBLE_A[0], BEARD_Z - 0.01)
    else:
        X = lambda x: c.X(x)
        chin = (PX < X(46.0)) if not c.mir else (PX > X(46.0))
        chops = m & ~(chin & c.below(64.6))
        mo = c.poly(MO_W) & ~keep_out(c)
        lk, r, th = split(c, chops & ~mo, (54.0, 46.0), [60, 100, 140, 250], wig=(5.0, 9.0))
        beard_clumps(c, lk, under=c.below(66.0), cmask=c.below(62.0), seed=513)
        beard_clumps(c, [mo], z=BEARD_Z + 0.01, seed=514)
    beard_done(F, c)

# ---- walrus (legacy: moustache): a thick bushy brush from under the nose over the whole upper lip, wide past the mouth's corners and
#      drooping there, its lower edge a ragged comb of tips over the lip (the mouth itself kept clear: a skin row and the corners)
WA_S = {'m': [(38.6, 66.4), (38.4, 63.0), (39.6, 60.6), (42.0, 59.4), (45.0, 58.8), (48.5, 59.6), (52.0, 58.8), (55.0, 59.4), (57.4, 60.6), (58.6, 63.0),
              (58.4, 66.4), (57.0, 68.4), (56.0, 65.6), (55.0, 66.6), (54.2, 63.4), (52.6, 63.6), (51.0, 62.8), (49.6, 63.4), (48.5, 62.6), (47.4, 63.4),
              (46.0, 62.8), (44.4, 63.6), (42.8, 63.4), (42.0, 66.6), (41.0, 65.6), (40.0, 68.4)],
        'f': [(39.4, 66.0), (39.2, 63.0), (40.4, 60.6), (42.6, 59.6), (45.4, 59.0), (48.5, 59.8), (51.6, 59.0), (54.4, 59.6), (56.6, 60.6), (57.8, 63.0),
              (57.6, 66.0), (56.4, 67.8), (55.4, 65.2), (54.4, 66.2), (53.8, 63.4), (52.4, 63.6), (51.0, 62.8), (49.6, 63.4), (48.5, 62.6), (47.4, 63.4),
              (46.0, 62.8), (44.6, 63.6), (43.2, 63.4), (42.6, 66.2), (41.6, 65.2), (40.6, 67.8)]}
WA_W = [(34.4, 64.6), (34.0, 62.0), (35.4, 59.8), (38.0, 59.0), (41.6, 59.4), (43.8, 60.6), (45.0, 62.4), (44.8, 65.0), (43.6, 67.4), (42.6, 65.0),
        (41.4, 64.2), (40.0, 63.4), (38.6, 63.6), (37.0, 63.0), (35.6, 64.0)]
def beard_walrus(F):
    c = BC(F)
    if c.fac == 'N': beard_done(F, c); return
    n0 = len(c.parts)
    if c.fac == 'S':
        X = lambda x: c.hp(x, 0)[0]
        m = c.poly(WA_S[F_(c)]) & ~keep_out(c)
        lk, r, th = split(c, m, (48.5, 54.0), [10, 50, 75, 95, 105, 130, 170])   # (locks combed out and down from under the nose)
        beard_clumps(c, lk, cmask=c.below(61.0), seed=521, R=2.2)
    else:
        m = c.poly(WA_W) & ~keep_out(c)
        lk, r, th = split(c, m, (44.0, 56.0), [60, 110, 150, 250])
        beard_clumps(c, lk, cmask=c.below(61.0), seed=522, R=2.2)
    lit_top(c, n0)
    beard_done(F, c)

# ---- horseshoe (legacy: moustache): a moustache over the lip and two straight bars down past the mouth's corners to the jaw's line, an
#      upturned U round the mouth and the bare chin
HS_S = {'m': [(40.6, 72.6), (40.4, 63.0), (41.4, 61.2), (44.0, 60.6), (46.6, 60.6), (48.5, 61.2), (50.4, 60.6), (53.0, 60.6), (55.6, 61.2), (56.6, 63.0),
              (56.4, 72.6), (55.0, 73.2), (53.6, 72.6), (53.4, 63.4), (52.6, 62.8), (48.5, 63.0), (44.4, 62.8), (43.6, 63.4), (43.4, 72.6), (42.0, 73.2)],
        'f': [(41.2, 71.8), (41.0, 63.0), (42.0, 61.2), (44.4, 60.6), (46.6, 60.6), (48.5, 61.2), (50.4, 60.6), (52.6, 60.6), (55.0, 61.2), (56.0, 63.0),
              (55.8, 71.8), (54.6, 72.4), (53.4, 71.8), (53.2, 63.4), (52.4, 62.8), (48.5, 63.0), (44.6, 62.8), (43.8, 63.4), (43.6, 71.8), (42.4, 72.4)]}
HS_W = [(35.2, 62.9), (35.6, 61.6), (37.0, 60.9), (40.0, 60.9), (42.4, 61.2), (43.8, 62.4), (44.0, 66.0), (44.2, 70.4), (43.0, 72.4), (41.6, 71.0),
        (41.6, 66.0), (41.0, 63.0)]
def beard_horseshoe(F):
    c = BC(F)
    if c.fac == 'N': beard_done(F, c); return
    n0 = len(c.parts)
    if c.fac == 'S':
        X = lambda x: c.hp(x, 0)[0]
        m = c.poly(HS_S[F_(c)]) & ~keep_out(c)
        bar = m & c.below(63.4); mo = m & ~bar
        beard_clumps(c, [mo & (PX < X(48.5)), mo & (PX >= X(48.5)), bar & (PX < X(48.5)), bar & (PX >= X(48.5))], cmask=c.below(62.0), seed=531)
    else:
        m = c.poly(HS_W) & ~keep_out(c)
        beard_clumps(c, [m & c.above(63.0), m & c.below(63.0)], seed=532)
    lit_top(c, n0)
    beard_done(F, c)

# ---- long beard (legacy: full): the full beard grown long, from the sideburns over the cheeks and down over the chest to a rounded
#      point, in long locks combed down (the full beard's hem is 3-4 px under the chin)
LB_S = [(31.0, 51.6), (35.2, 51.6), (37.6, 54.8), (39.2, 57.6), (40.6, 59.8), (42.2, 61.2), (44.6, 60.8), (48.0, 61.4), (52.4, 60.8), (54.8, 61.2),
        (56.4, 59.8), (57.8, 57.6), (59.4, 54.8), (61.8, 51.6), (66.0, 51.6), (63.0, 70.0), (60.6, 76.0), (58.0, 81.0), (55.0, 84.6), (51.0, 86.6),
        (48.5, 87.6), (46.0, 86.6), (42.0, 84.6), (39.0, 81.0), (36.4, 76.0), (34.0, 70.0)]
LB_W = [(48.6, 52.0), (51.6, 52.0), (52.0, 60.4), (56.0, 61.6), (60.0, 63.2), (60.8, 66.0), (58.6, 70.0), (55.0, 75.0), (51.0, 80.0), (47.0, 84.0),
        (43.6, 86.6), (41.0, 86.4), (39.4, 82.0), (38.4, 76.0), (37.6, 70.0), (37.4, 66.4), (36.6, 62.6), (35.4, 62.0), (36.0, 60.8), (39.0, 60.8),
        (42.2, 60.6), (44.2, 59.6), (46.0, 57.4), (47.4, 54.8)]
def beard_long(F):
    c = BC(F); f = F_(c)
    if c.fac == 'N': beard_done(F, c); return
    if c.fac == 'S':
        X = lambda x: c.hp(x, 0)[0]
        m = ((full_mask(c, f) | (c.poly(LB_S) & c.below(66.0))) & c.poly(LB_S)) & ~keep_out(c)
        mo = m & c.above(66.6) & (PX >= X(41.8)) & (PX < X(55.4))
        lk, r, th = split(c, m & ~mo, (48.5, 40.0), [20, 64, 80, 92, 104, 116, 160], wig=(4.0, 11.0))
        lk = sorted(lk, key=lambda q: -abs(np.nonzero(q)[1].mean() - X(48.5)))
        beard_clumps(c, lk, under=c.below(80.0), cmask=c.below(68.0), seed=541)
        beard_clumps(c, [mo & (PX < X(48.5)), mo & (PX >= X(48.5))], z=BEARD_Z + 0.01, cmask=c.below(62.0), seed=542)
        top = c.sk & (c.din > 3.0) & ~m & ~c.poly(FB_CHEEK_S) & c.below(47.6) & c.above(51.6) & ((PX < X(38.0)) | (PX >= X(59.0)))
        stubble_part(c, top & c.below(49.6), STUBBLE_A[1], BEARD_Z - 0.01); stubble_part(c, top & c.above(49.6), STUBBLE_A[0], BEARD_Z - 0.01)
    else:
        X = lambda x: c.X(x)
        m = c.poly(LB_W) & ~keep_out(c)
        front = (PX < X(43.0)) if not c.mir else (PX > X(43.0))
        mo = m & c.above(65.0) & front
        lk, r, th = split(c, m & ~mo, (56.0, 46.0), [60, 96, 116, 136, 250], wig=(4.0, 11.0))
        lk = sorted(lk, key=lambda q: -np.nonzero(q)[1].mean() if not c.mir else np.nonzero(q)[1].mean())
        beard_clumps(c, lk, under=c.below(78.0), cmask=c.below(66.0), seed=543)
        beard_clumps(c, [mo], z=BEARD_Z + 0.01, seed=544)
    beard_done(F, c)

# ---- braided beard (legacy: full): a full beard on the jaw gathered under the chin into one thick plait hanging over the chest, a tie in
#      the acc slot near its end and a tuft under it (8+ px wide: a haft held up the middle crosses it, never lies along a strip)
def beard_braided(F):
    c = BC(F); f = F_(c)
    if c.fac == 'N': beard_done(F, c); return
    if c.fac == 'S':
        X = lambda x: c.hp(x, 0)[0]
        m = full_mask(c, f) & ~keep_out(c)
        mo = m & c.above(66.6) & (PX >= X(41.8)) & (PX < X(55.4))
        lk, r, th = split(c, m & ~mo, (48.5, 80.0), [-160, -128, -104, -90, -76, -52, -20])   # (combed in to the braid's root under the chin)
        lk = sorted(lk, key=lambda q: -abs(np.nonzero(q)[1].mean() - X(48.5)))
        beard_clumps(c, lk, under=c.below(72.0), cmask=c.below(66.0), seed=551)
        beard_clumps(c, [mo & (PX < X(48.5)), mo & (PX >= X(48.5))], z=BEARD_Z + 0.01, cmask=c.below(62.0), seed=552)
        n0 = len(c.parts); plait(c, [(48.5, 72.0), (48.5, 78.0), (48.6, 84.0)], 4.2, z=BEARD_Z + 0.02, seed=553, sec=4.4, tie_at=True, tuft=2.6)
        tie_layer(c)
        top = c.sk & (c.din > 3.0) & ~m & ~c.poly(FB_CHEEK_S) & c.below(47.6) & c.above(51.6) & ((PX < X(38.0)) | (PX >= X(59.0)))
        stubble_part(c, top & c.below(49.6), STUBBLE_A[1], BEARD_Z - 0.01); stubble_part(c, top & c.above(49.6), STUBBLE_A[0], BEARD_Z - 0.01)
    else:
        X = lambda x: c.X(x)
        m = c.poly(FB_SIDE[f]) & ~keep_out(c)
        front = (PX < X(43.0)) if not c.mir else (PX > X(43.0))
        mo = m & c.above(65.0) & front
        lk, r, th = split(c, m & ~mo, (54.0, 46.0), [60, 92, 112, 132, 250], wig=(5.0, 9.0))
        lk = sorted(lk, key=lambda q: -np.nonzero(q)[1].mean() if not c.mir else np.nonzero(q)[1].mean())
        beard_clumps(c, lk, under=c.below(71.0), cmask=c.below(66.0), seed=554)
        beard_clumps(c, [mo], z=BEARD_Z + 0.01, seed=555)
        plait(c, [(43.0, 73.0), (41.4, 78.0), (40.4, 84.0)], 3.6, z=BEARD_Z + 0.02, seed=556, sec=4.4, tie_at=True, tuft=2.6)
        tie_layer(c)
    beard_done(F, c)

# ---- scruffy (legacy: full; horror): an unkempt beard grown out unevenly: patchy clumps over a stubble shade, ragged edges with tips
#      pointing every way, the hem uneven (longer on one side), thin on the upper cheeks where the stubble shows through
def ragged(c, m, seed, amp=1.6, n=9):
    """a mask's lower and outer edge broken into uneven tips (shapes, not specks: each tip 2+ px)"""
    rng = np.random.RandomState(seed); ys, xs = np.nonzero(m)
    if not len(xs): return m
    out = m.copy(); x0, x1 = xs.min(), xs.max()
    for k in range(n):
        cx = x0 + (x1 - x0) * (k + 0.5) / n + rng.uniform(-1, 1); col = (np.abs(PX - cx) < 1.2 + 0.6 * rng.rand())
        bot = np.where(m & col)[0].max() if (m & col).any() else None
        if bot is None: continue
        L = int(1 + amp * 2 * rng.rand()); tip = col & (PY > bot) & (PY <= bot + L) & (np.abs(PX - cx) < 1.2 * (1 - (PY - bot) / (L + 1)) + 0.6)
        if rng.rand() < 0.35: out &= ~(col & (PY > bot - L) & (PY <= bot))   # (a short gap: uneven lengths)
        else: out |= tip
    return out
def beard_scruffy(F):
    c = BC(F); f = F_(c)
    if c.fac == 'N': beard_done(F, c); return
    ko = keep_out(c)
    if c.fac == 'S':
        X = lambda x: c.hp(x, 0)[0]
        m = full_mask(c, f) & ~ko
        m = ragged(c, m, 561, amp=1.8, n=11) & ~ko & c.poly([(28, 50), (68, 50), (68, 82), (28, 82)])
        thin = m & c.above(59.0) & ((PX < X(39.0)) | (PX >= X(58.0)))   # (the upper cheeks thin: the stubble shows through)
        hair = m & ~thin
        hair &= ~(c.poly([(36.6, 56.0), (39.0, 57.0), (38.6, 60.6), (36.4, 60.0)]) | c.poly([(58.6, 57.6), (60.6, 56.6), (60.8, 60.0), (58.8, 60.8)]))   # (two bare
        # patches on the cheeks, round: patchy)
        lk, r, th = split(c, hair, (48.5, 46.0), [14, 52, 70, 86, 98, 110, 126, 166], wig=(9.0, 6.0))
        lk = sorted(lk, key=lambda q: -abs(np.nonzero(q)[1].mean() - X(48.5)))
        beard_clumps(c, lk, under=c.below(70.0), cmask=c.below(62.0), seed=562, bias=0.0)
        stubble_part(c, thin | (full_mask(c, f) & ~m & ~ko & c.above(70.0)), STUBBLE_A[2], BEARD_Z - 0.01)
    else:
        m = ragged(c, c.poly(FB_SIDE[f]) & ~ko, 563, amp=1.6, n=8) & ~ko
        thin = m & c.above(59.0)
        lk, r, th = split(c, m & ~thin, (54.0, 46.0), [60, 90, 108, 126, 150, 250], wig=(9.0, 6.0))
        lk = sorted(lk, key=lambda q: -np.nonzero(q)[1].mean() if not c.mir else np.nonzero(q)[1].mean())
        beard_clumps(c, lk, under=c.below(70.0), cmask=c.below(62.0), seed=564, bias=0.0)
        stubble_part(c, thin, STUBBLE_A[2], BEARD_Z - 0.01)
    beard_done(F, c)

BEARDS2 = {'mutton': beard_mutton, 'walrus': beard_walrus, 'horseshoe': beard_horseshoe, 'long': beard_long, 'braided': beard_braided, 'scruffy': beard_scruffy}
for _k, _f in BEARDS2.items(): S.HAIRS['beard_' + _k] = _f
BATCHES_BEARD2 = ['beard_' + k for k in BEARDS2]

# ================================================================ the lock kit (PIPELINE 10.6c: the coordinator's ruling 2 after b5 r1, the drill,
# and the KIT RULE after drill 1): a dark under-mass off the skull, a few big pointed locks over it lit as tubes, shadow wedges where one lies
# over another, each mass lit ONCE (one broken shine band at the crown's upper left); the drill's side tail and locs, and batch 5 round 2
FLATN = np.stack([np.zeros((H, W)), np.zeros((H, W)), np.ones((H, W))])   # (a flat normal: the renderer's base step, 3)

class Kit:
    """a style painted step by step (the b5 r1 critic's general gap: a dark under-mass standing off the skull, a few big pointed locks over
    it, each lit as a tube with its own shine crescent, the locks casting a shadow wedge down and right where one lies over another).
    Each item: a mask and a step per px (1 deep .. 5 shine), its depth; emit() casts the shadows and adds the parts (flat normal,
    pattern = step - 3, so the steps are exactly the ones painted)"""
    def __init__(s, c, seam=False, seam_step=2): s.c = c; s.items = []; s.seam = seam; s.seam_step = seam_step
    def add(s, m, st, z, cast=True, mincl=1, mat=None, contour=1, clip=None, grp=None):
        if clip is not None: m = m & clip
        if m.sum() >= 2: s.items.append(dict(m=m.copy(), st=np.where(m, st, 0).astype(int), z=z, cast=cast, mincl=mincl, mat=mat or MAT, contour=contour, grp=grp))
        return m
    def emit(s, dx=1, dy=2, wedge=-1):
        it = sorted(s.items, key=lambda q: q['z'])
        for i, a in enumerate(it):
            for b in it[i + 1:]:
                if not b['cast'] or (a['grp'] is not None and a['grp'] == b['grp']): continue
                sh1 = np.roll(np.roll(b['m'], 1, 0), 1, 1) & a['m'] & ~b['m']   # (the contact: two steps down, a deep seam)
                sh = np.roll(np.roll(b['m'], dy, 0), dx, 1) & a['m'] & ~b['m'] & ~sh1
                a['st'] = np.where(sh1, np.maximum(1, a['st'] - 2), np.where(sh, np.maximum(1, a['st'] + wedge), a['st']))
                if s.seam:   # (and along every other edge of the lock over it, one step down: the locks part on their lit side too)
                    ed = ndi.binary_dilation(b['m'], structure=CROSS) & a['m'] & ~b['m'] & ~sh1 & ~sh
                    a['st'] = np.where(ed, np.maximum(1, np.minimum(a['st'], s.seam_step)), a['st'])
        for a in it:
            p = Part('hair', a['m'], a['mat'], FLATN, a['z'], contour=a['contour'], mincl=a['mincl'], pattern=np.where(a['m'], a['st'] - 3, 0), bias=0.0, cap=5)
            p.nocontour = ('hair',); s.c.parts.append(p)
        return HX.union([a['m'] for a in it]) if it else np.zeros((H, W), bool)

def keep4(c):
    """side on, in the head's space: where the axe's and pick's heads pass the brow on the lead (done4's KEEP_W4), kept clear at every
    pitch (done4 clears it only on the level head, so hair drawn there differs between the pasted sprite and the per-frame drawing)"""
    if not c.side: return np.zeros((H, W), bool)
    x = (W - PX - c.ox) if c.mir else (PX - c.ox); y = PY - c.hy
    return (x < KEEP_W4[0]) & (y >= KEEP_W4[1]) & (y < KEEP_W4[2])

BAND_DASHES = [False]   # (BANDS holds a style's own short shine dashes, laid whole, not broken on the twists)
BANDS = [None]   # (the current mass's one shine band: the style sets it before its locks)
LIT_ON = 0.50   # (the head's light over which a lock's lit edge takes the light step: the lower right stays in base and shadow)
def head_light(c):
    g = c.nell(48 if not c.side else 51, 44, 22, 26, 0.85); gn = g / np.maximum(1e-6, np.linalg.norm(g, axis=0))
    return gn[0] * LIGHTN[0] + gn[1] * LIGHTN[1] + gn[2] * LIGHTN[2]

def lit_mass(c, m, st, edge, band):
    """the drill r1 critic's KIT RULE: light each mass ONCE. A lock's lit edge takes the light step only where the head's one light
    reaches (LIT_ON); the shine is ONE band at the crown's upper left (band), on each lock it crosses a px in from that lock's edges,
    so it breaks at every seam; no other crescent (one on every lock read as stripes, a snail shell)"""
    st = np.where(edge & m & (head_light(c) > LIT_ON), 4, st)
    if band is not None:
        st = np.where(band & ndi.binary_erosion(m, structure=CROSS), 5, st)
    return st

def lit_sign(c, pts):
    """the side of a path (d's sign, path_field) the light (top left) falls on"""
    P = [c.hp(x, y) for x, y in pts]; ux, uy = P[-1][0] - P[0][0], P[-1][1] - P[0][1]
    return 1 if (-0.6 * uy + 0.8 * ux) > 0 else -1

LIGHTN = X2.LIGHT
SHT = [0.62, -0.20]; DBG = False
def plock(c, pts, hw, cres=(0.12, 0.55), cpos=0.45, cw=0.28, shade=0.38, tip=0.80, light=0.10, snap=True, lit=None, round_tip=False, glow=None, band=None):
    """a big pointed lock along pts (root to tip), half widths hw [(fraction, px)]: lit as a tube (the lit edge's band on the light
    step, the far third on the shadow step, the tip a step down) with ONE shine crescent along its lit side, thickest at its middle
    and tapering to points at both ends. -> (mask, steps)"""
    cc = Snap(c) if snap else c
    m, s, d, L, w = ribbon(cc, pts, hw)
    m &= (s >= 0) & (s <= L)
    if round_tip:
        x1, y1 = cc.hp(*pts[-1]); r1 = hw[-1][1]
        m |= (PX - x1) ** 2 + (PY - y1) ** 2 <= r1 * r1
        s = np.where(s > L, L, s)
    ls = lit if lit is not None else lit_sign(c, pts)
    a = d * ls / np.maximum(w, 0.6); t = np.clip(s / L, 0, 1)   # (a: +1 at the lit edge, -1 at the shaded one)
    st = np.full((H, W), 3)
    st = np.where(a < -shade, 2, st)
    st = np.where(a < -0.80, 1, st)   # (the far edge's last px the violet deep: the full ramp in every lock, drill 2 critic)
    st = np.where((t > tip) & (a < 0.5), np.minimum(st, 2), st)
    st = lit_mass(c, m, st, (a > light) & (t > 0.04) & (t < tip + 0.06), band if band is not None else BANDS[0])
    return m, st

def under(c, m, deep_edge=None, lit=0.55):
    """the under-mass: the deep (violet-dark) step where it shows between the locks, the shadow step on the dome's lit upper left"""
    g = c.nell(48 if not c.side else 51, 44, 22, 26, 0.85); gn = g / np.maximum(1e-6, np.linalg.norm(g, axis=0))
    I = gn[0] * LIGHTN[0] + gn[1] * LIGHTN[1] + gn[2] * LIGHTN[2]
    st = np.where(I > lit, 2, 1)
    if deep_edge is not None: st = np.where(deep_edge, 1, st)
    return st


# ---- the drill: side tail
ST_SHELL = (4.0, 2.6)
def sidetail_d(F):
    c = HC(F); K = Kit(c); BANDS[0] = None
    if c.fac == 'S':
        face = hole_front(c, [(29, 60), (31.0, 56.0), (31.8, 50.4), (33.6, 46.4), (36.6, 44.0), (40.6, 43.0), (44.6, 43.4), (48.4, 44.0), (52.0, 44.2), (55.6, 44.6),
                              (58.8, 45.8), (61.4, 48.0), (63.0, 51.0), (64.0, 55.0), (67, 58)])
        m = c.shell(*ST_SHELL) & ~face
        K.add(m, under(c, m, ndi.binary_dilation(face, iterations=1) & m), 51.0)
        BANDS[0] = arc(c, 47, 46, 14.0, 5.0, -170, -95)   # (drill 2 critic: on the crown, wide enough to reach the cream at 1x)
        # (the far side, combed back over the temple from the part)
        K.add(*plock(c, [(40.0, 29.0), (34.6, 32.6), (31.0, 39.0), (29.8, 46.0), (30.4, 53.0)], [(0, 3.0), (0.3, 4.0), (0.75, 3.0), (1, 0.4)]), 51.10, clip=m)
        # (the crown's big locks swept from the part over the top to the tie)
        K.add(*plock(c, [(42.0, 26.6), (50.0, 25.6), (58.0, 28.6), (63.4, 35.0), (66.0, 43.0), (66.2, 50.0)], [(0, 3.4), (0.3, 4.6), (0.75, 4.0), (1, 1.2)]), 51.12, clip=m)
        K.add(*plock(c, [(44.0, 31.0), (52.0, 32.0), (58.6, 36.0), (62.6, 42.6), (64.0, 49.0)], [(0, 3.0), (0.35, 4.2), (0.8, 3.4), (1, 1.0)]), 51.14, clip=m)
        # (the side-swept fringe: two pointed locks, the big one ending over the left brow 3 px above it)
        K.add(*plock(c, [(41.0, 30.0), (45.6, 35.6), (51.0, 40.6), (56.6, 44.0), (60.0, 45.6)], [(0, 3.2), (0.3, 4.6), (0.7, 3.6), (1, 0.3)]), 51.16, clip=c.shell(*ST_SHELL))
        K.add(*plock(c, [(38.6, 33.0), (40.2, 37.6), (41.6, 42.0), (42.6, 45.4)], [(0, 2.8), (0.4, 3.4), (1, 0.3)]), 51.15, clip=c.shell(*ST_SHELL))
        BANDS[0] = c.ell(68.4, 60.0, 5.0, 1.6)
        # (the tail: three locks from the tie over the front of the shoulder, flaring)
        K.add(*plock(c, [(65.2, 53.0), (67.6, 60.0), (69.2, 69.0), (69.4, 78.0), (68.6, 86.0)], [(0, 3.4), (0.25, 4.6), (0.7, 4.0), (1, 0.4)], cres=(0.08, 0.5), glow=1.3), 51.62)
        K.add(*plock(c, [(66.0, 53.4), (70.2, 59.0), (73.4, 66.0), (74.6, 74.0), (74.0, 80.0)], [(0, 2.6), (0.3, 3.6), (0.75, 3.0), (1, 0.4)], cres=(0.1, 0.5), glow=0.95), 51.60)
        K.add(*plock(c, [(64.6, 54.0), (65.0, 60.0), (64.6, 66.0), (63.6, 71.0)], [(0, 2.4), (0.4, 3.0), (1, 0.4)], cres=(0.1, 0.5), glow=0.8), 51.64)
        K.emit()
        tie_acc(c, c.ell(65.2, 52.6, 2.4, 2.6))
    elif c.fac == 'N':
        m = c.shell(*ST_SHELL) & ~hole_front(c, NAPE)
        K.add(m, under(c, m), 51.0)
        BANDS[0] = arc(c, 48, 46, 14.0, 5.0, -165, -100)
        T = (31.6, 54.0)
        K.add(*plock(c, [(52.0, 25.0), (44.0, 27.0), (37.0, 33.0), (33.0, 42.0), (31.8, 51.0)], [(0, 4.4), (0.35, 6.0), (0.8, 4.4), (1, 1.6)]), 51.12, clip=m)
        K.add(*plock(c, [(64.0, 33.0), (55.0, 40.0), (45.0, 47.0), (37.0, 52.0), (33.0, 54.0)], [(0, 4.6), (0.35, 6.2), (0.8, 4.2), (1, 1.6)]), 51.14, clip=m)
        K.add(*plock(c, [(65.0, 52.0), (57.0, 59.0), (46.0, 61.0), (38.0, 58.6), (33.6, 56.0)], [(0, 3.6), (0.4, 4.6), (1, 1.4)]), 51.13, clip=m)
        BANDS[0] = c.ell(27.6, 61.0, 4.6, 1.6)
        K.add(*plock(c, [(31.0, 56.0), (28.2, 62.0), (27.2, 70.0), (27.8, 79.0), (29.4, 87.0)], [(0, 3.4), (0.25, 4.6), (0.7, 4.0), (1, 0.4)], cres=(0.08, 0.5), glow=0.7), 29.02)
        K.add(*plock(c, [(30.0, 56.4), (25.6, 62.0), (23.0, 69.0), (22.4, 76.0), (23.4, 81.0)], [(0, 2.6), (0.3, 3.6), (0.75, 3.0), (1, 0.4)], cres=(0.1, 0.5), glow=0.4), 29.00)
        K.add(*plock(c, [(32.4, 56.4), (32.6, 62.0), (33.4, 68.0), (34.6, 73.0)], [(0, 2.4), (0.4, 3.0), (1, 0.4)], cres=(0.1, 0.5), glow=0.3), 29.04)
        K.emit()
        tie_acc(c, c.ell(31.4, 54.4, 2.6, 2.4))
    else:
        side = hole_side(c, HL_W)
        m = c.shell(*ST_SHELL) & ~side
        if c.mir: m |= c.shell(2.6, 2.6) & c.poly(ST_E_NAPE)
        K.add(m, under(c, m, ndi.binary_dilation(side, iterations=1) & m), 51.0)
        BANDS[0] = arc(c, 51, 46, 14.0, 5.0, -170, -95)
        if not c.mir:
            K.add(*plock(c, [(37.0, 33.0), (44.0, 27.0), (54.0, 26.4), (62.0, 32.0), (64.6, 42.0), (61.6, 52.0)], [(0, 3.0), (0.3, 4.6), (0.8, 3.6), (1, 1.4)]), 51.12, clip=m)
            K.add(*plock(c, [(35.6, 41.0), (42.0, 36.0), (50.0, 36.0), (56.0, 42.0), (59.0, 51.0)], [(0, 3.0), (0.35, 4.4), (0.8, 3.4), (1, 1.2)]), 51.14, clip=m)
            K.add(*plock(c, [(36.4, 46.0), (42.0, 45.0), (48.0, 47.0), (54.0, 50.0), (58.0, 53.6)], [(0, 2.4), (0.4, 3.4), (0.8, 2.6), (1, 1.0)]), 51.16, clip=m)
            K.add(*plock(c, [(66.0, 36.0), (67.6, 44.0), (66.0, 52.0), (61.6, 56.0)], [(0, 2.6), (0.4, 3.6), (1, 1.2)]), 51.10)
            BANDS[0] = c.ell(61.2, 62.0, 1.8, 3.0)
            K.add(*plock(c, [(59.4, 57.0), (61.4, 62.0), (61.6, 67.0), (58.6, 71.4), (54.0, 75.4), (49.6, 79.4)], [(0, 3.4), (0.25, 4.6), (0.7, 4.0), (1, 0.4)], cres=(0.08, 0.5), glow=1.3), 51.62)
            K.add(*plock(c, [(60.4, 57.4), (62.8, 62.6), (63.2, 68.0), (61.2, 73.0), (57.6, 77.4)], [(0, 2.6), (0.3, 3.4), (0.75, 2.8), (1, 0.4)], cres=(0.1, 0.5), glow=0.95), 51.60)
            K.add(*plock(c, [(58.4, 57.4), (60.0, 62.0), (59.8, 66.4), (57.6, 69.6)], [(0, 2.4), (0.4, 3.0), (1, 0.4)], cres=(0.1, 0.5), glow=0.8), 51.64)
            K.emit()
            tie_acc(c, c.ell(58.8, 55.0, 2.4, 2.2))
        else:
            K.add(*plock(c, [(37.0, 33.0), (44.0, 27.0), (54.0, 26.4), (62.0, 32.0), (65.6, 42.0), (64.0, 54.0)], [(0, 3.0), (0.3, 4.6), (0.8, 3.6), (1, 1.4)]), 51.12, clip=m)
            K.add(*plock(c, [(35.6, 41.0), (42.0, 36.0), (50.0, 36.0), (57.0, 42.0), (61.0, 52.0), (60.0, 62.0)], [(0, 3.0), (0.35, 4.4), (0.8, 3.4), (1, 1.2)]), 51.14, clip=m)
            K.add(*plock(c, [(36.4, 46.0), (42.0, 45.0), (48.0, 47.0), (53.0, 52.0), (56.0, 60.0), (57.0, 66.0)], [(0, 2.4), (0.4, 3.4), (0.8, 2.6), (1, 1.0)]), 51.16, clip=m)
            BANDS[0] = None   # (b5 drill r1 critic: facing E it read as a short crop: the far side's tie and the tail's tip peek out behind the nape)
            K.add(*plock(c, [(61.4, 57.0), (63.0, 61.0), (63.6, 64.8)], [(0, 2.8), (0.4, 3.0), (1, 0.6)]), 29.0)   # (short: the club held behind at the strike's wind-up passes under it)
            K.emit()
            tie_acc(c, c.ell(60.6, 56.6, 2.2, 2.4), z=29.5)
    done4(F, c)
S.HAIRS['sidetail_d'] = sidetail_d

# ---- the drill: locs
ROPE_SNAP = [True]
def loc_rope(c, pts, hw, z, K, clip=None, cres=(0.04, 0.26), glow=None, tipr=None, twist=5.0, seed=0, snap=None, dark=False):
    """a loc: a rope 3-4 px wide at 1x, lit as a tube (the far edge a step down and its last px deep), its lit side broken into short
    diagonal dashes (the twist: Sun Haven's locs read as a column of small lit segments), the shine on its top only (where it turns over
    the crown), a rounded tip a step down"""
    w0 = hw if not isinstance(hw, (int, float)) else [(0, hw * 0.9), (0.15, hw), (0.9, hw), (1, hw * 0.92)]
    sn = ROPE_SNAP[0] if snap is None else snap
    m, st = plock(c, pts, w0, cres=cres, cpos=0.45, cw=0.30, shade=0.25, tip=2.0, light=0.0, round_tip=True, glow=glow, snap=sn, band=np.zeros((H, W), bool))
    cc = Snap(c) if sn else c; s_, d_, L_ = path_field(cc, pts)
    ls = lit_sign(c, pts); w_ = np.interp(np.clip(s_ / L_, 0, 1), [q for q, _ in w0], [v for _, v in w0])
    a = d_ * ls / np.maximum(w_, 0.6)
    ph = (s_ + 0.7 * d_ * ls + seed * 2.9 + 1.3 * (seed % 3)) % twist   # (each rope's twists on their own phase: in step they lined up
    # across the ropes into rows, a ribbed sheet: drill r1 critic)
    on = ph < 0.62 * twist; HL = head_light(c)
    st = np.full((H, W), 3)
    st = np.where(a < -0.25, 2, st)
    est = np.where((HL > 0.10) & (not dark), 4, 3)                      # (the lit half: the light step where the head's light reaches;
    # dark: none, drill 2 critic: the crown-edge ropes lit end to end made one pale arc, a headband)
    st = np.where(a > 0.0, np.where(on, est, est - 1), st)              # (in short dashes down the rope: the twist)
    b_ = BANDS[0]
    if b_ is not None and not dark:
        st = np.where(b_ & ((on & (a > 0.0) & (st == 4)) if not BAND_DASHES[0] else (a > -0.4)), 5, st)   # (the one shine band, broken on
        # the twists it crosses; or the style's own short dashes, drill 2 critic: 3-4 offset dashes across the rope tops at the upper left)
    st = np.where(m & (a < -0.70), 1, st)                               # (the far edge's last px deep: a tube, not a ribbon)
    st = np.where(m & (a > 0.80) & (st > 2), 2, st)                     # (and its lit edge's last px a step down: dark between ropes)
    if dark: st = np.where(m, np.minimum(st, 2), st)                    # (in shade end to end: the crown's edge reads as hair, not a band)
    t_ = np.clip(s_ / L_, 0, 1); st = np.where(m & (t_ < 0.12), np.minimum(st, 2), st)   # (the top dark where it leaves the scalp: a lit
    # rounded cap on every rope's top read as a crest; rounded tips only at the bottom ends)
    x1, y1 = cc.hp(*pts[-1]); r = (tipr or w0[-1][1])
    st = np.where(m & ((PX - x1) ** 2 + (PY - y1) ** 2 <= (r + 0.6) ** 2) & (st >= 3), 3 - (a < 0.2), st)   # (the rounded tip in shade)
    return K.add(m, st, z, clip=clip)

def locs_d(F):
    c = HC(F); K = Kit(c, seam=True, seam_step=1); BANDS[0] = None; BAND_DASHES[0] = False   # (a 1 px deep gap along every rope over another)
    if c.fac == 'S':
        face = hole_front(c, [(29, 64), (31.6, 56.0), (33.0, 50.0), (35.0, 46.0), (38.6, 43.6), (42.6, 43.0), (46.0, 42.0), (48.0, 43.0),
                              (50.0, 42.0), (53.4, 43.0), (57.4, 43.6), (61.0, 46.0), (63.0, 50.0), (64.4, 56.0), (67, 64)])
        m = c.shell(4.2, 2.4) & ~face
        K.add(m, under(c, m, ndi.binary_dilation(face, iterations=1) & m, lit=2.0), 51.0)
        BANDS[0] = HX.union([c.ell(41.0, 35.6, 2.2, 1.0), c.ell(43.8, 32.0, 2.0, 1.0), c.ell(38.6, 40.4, 1.8, 1.0), c.ell(53.8, 35.2, 1.8, 0.9)]); BAND_DASHES[0] = True
        # (drill r1 critic: the ropes start AT the parting and run over the crown as separate tubes, dark gaps between them, the outer
        # ones behind and longest, the inner ones framing the face; the wearer's right (the screen's left) close, the rod's and club's side)
        pr = [(0, 2.1), (0.25, 2.6), (0.6, 2.9), (1, 2.7)]
        loc_rope(c, [(49.0, 27.0), (55.6, 27.6), (62.0, 31.6), (66.6, 39.0), (69.0, 49.0), (70.2, 60.0), (70.8, 72.0), (71.0, 80.0)], pr, 51.10, K, seed=0, dark=True)
        loc_rope(c, [(49.0, 32.2), (55.0, 33.2), (60.6, 37.6), (64.4, 44.8), (66.8, 54.0), (68.0, 66.0), (68.4, 76.0)], pr, 51.12, K, seed=1)
        loc_rope(c, [(49.0, 37.6), (54.0, 39.4), (58.8, 43.4), (62.0, 49.4), (63.8, 56.0), (64.8, 61.0)], pr, 51.14, K, seed=2)
        loc_rope(c, [(47.0, 27.0), (40.6, 27.6), (34.6, 31.6), (31.4, 38.0), (30.4, 45.0), (30.2, 51.0)], pr, 51.11, K, seed=3, dark=True)
        loc_rope(c, [(47.0, 32.2), (41.0, 33.6), (36.2, 37.8), (33.2, 44.0), (32.2, 51.0), (32.0, 58.0), (31.8, 63.0)], pr, 51.13, K, seed=4)
        K.emit()
    elif c.fac == 'N':
        m = c.shell(3.4, 2.8) & ~hole_front(c, NAPE)
        m |= c.poly([(33.0, 50.0), (62.0, 50.0), (58.0, 56.0), (52.0, 62.0), (50.0, 72.0), (38.0, 72.0), (34.0, 62.0)])   # (the hair behind the ropes at the nape:
        # the locs hang from one dense mass, so the rope tops never stand alone as a column under a raised tool's head)
        K.add(m, under(c, m, lit=2.0), 51.0)
        BANDS[0] = arc(c, 48, 50, 15.0, 7.0, -160, -112)
        rc = c.shell(3.4, 2.8) | c.below(50.0)
        roots = [(34.4, 50.0), (40.0, 52.6), (45.6, 53.6), (51.2, 53.6), (56.6, 52.6), (61.6, 50.0)]
        ends = [(34.0, 86.0), (38.4, 88.0), (44.4, 85.0), (51.0, 66.0), (55.6, 64.0), (61.0, 60.0)]
        for k, ((x0, y0), (x1, y1)) in enumerate(zip(roots, ends)):
            top = (48.0 + (x0 - 48.0) * 0.45, 32.0 + abs(x0 - 48) * 0.12)   # (splayed from the crown: drill r1 critic)
            mid = (x0 + (x0 - 48) * 0.18, 42.0)
            loc_rope(c, [top, mid, (x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2), (x1, y1)], [(0, 2.0), (0.3, 2.4 + 0.3 * (k % 3)), (1, 2.6 + 0.4 * ((k * 2) % 3))], 51.10 + 0.01 * (k % 2) + 0.001 * k, K, seed=k, clip=rc)
        K.emit()
    else:
        side = hole_side(c, SIDE_FACE)
        ko = keep4(c)
        m = c.shell(4.2, 2.8) & ~side & ~ko
        BANDS[0] = arc(c, 51, 50, 15.0, 7.0, -165, -105)
        P = [[(40.0, 30.0), (46.0, 36.0), (47.4, 44.0), (47.0, 54.0), (46.4, 66.0)], [(45.0, 28.0), (51.0, 34.0), (52.4, 44.0), (52.2, 56.0), (52.2, 74.0)],
             [(50.0, 27.0), (56.6, 32.0), (58.0, 42.0), (57.4, 56.0), (57.4, 76.0)], [(56.0, 28.0), (61.6, 34.0), (63.0, 44.0), (62.4, 58.0), (62.4, 77.0)],
             [(61.0, 31.0), (65.0, 38.0), (66.6, 48.0), (66.8, 62.0), (67.0, 74.0)]]
        if c.mir: P = P[1:]
        rs = [loc_rope(c, pts, [(0, 2.1), (0.3, 2.5), (1, 2.8 if k == 0 and not c.mir else (2.6, 3.3, 2.8, 3.2, 2.7)[k % 5])], 51.10 + 0.002 * k, K, seed=k, clip=~ko & (c.shell(4.2, 2.8) | c.below(50.0))) for k, pts in enumerate(P[::-1])]
        # (the under-mass only inside the ropes' own outline and on the skull: its shell edge, drawn on the head's fractional offset, read
        # a px apart between the pasted sprite and the per-frame drawing all down the back edge (hair-fit 25 px at the axe's lead))
        m &= ndi.binary_dilation(HX.union(rs), structure=CROSS) | c.skull
        K.add(m, under(c, m, ndi.binary_dilation(side, iterations=1) & m, lit=2.0), 51.0)
        K.emit()
    done4(F, c)
S.HAIRS['locs_d'] = locs_d

# ---- batch 5 round 2: the kit over each style's own mass (its silhouette, which the tool checks and the silhouette pairs passed in round 1)
def mass_of(F, fn):
    """what a round-1 style draws on F, by depth: {z: mask} (the front at 51, a length behind the body at its own depth: 43, 44, 29...),
    and the parts it draws in another material (a tie), unchanged"""
    n0 = len(F.parts); saved = list(F.parts); fn(F); new = F.parts[n0:]; F.parts[:] = saved
    out = {}; other = []
    for p in new:
        if p.mat != MAT: other.append(p); continue
        z = 51.0 if p.z >= 50 else float(math.floor(p.z))
        out[z] = out.get(z, np.zeros((H, W), bool)) | p.mask
    if 51.0 in out:
        for z in out:
            if z != 51.0: out[z] &= ~out[51.0]
    return out, other

def radial(c, K, m, origin, seams, z, swirl=0.0, tips=None, keep=None, seed=1, cres=(0.10, 0.50), cpos=0.45, cw=0.30, glow=0.0, tipdark=0.82, lit_all=None, band=None):
    """a mass cut into big locks along seams fanning from origin (split), each painted as plock paints a lock: lit as a tube across its
    width, its shine crescent along its lit side (the head's light deciding the step), the far side and the tip a step down; tips:
    (taper, jitter) cuts the ends into points (hair2x.tips) below `keep`. -> the locks"""
    lk, r, th = split(c, m, origin, seams, swirl)
    if tips: lk = HX.tips(c, lk, r, m, keep if keep is not None else np.zeros((H, W), bool), tips[0], tips[1], seed, th)
    ox, oy = c.hp(*origin); s_ = sorted(seams); out = []
    g = c.nell(48 if not c.side else 51, 44, 22, 26, 0.85); gn = g / np.maximum(1e-6, np.linalg.norm(g, axis=0))
    GI = gn[0] * LIGHTN[0] + gn[1] * LIGHTN[1] + gn[2] * LIGHTN[2]
    for k, q in enumerate(lk):
        if q.sum() < 4: continue
        tq = th[q]; t0, t1 = tq.min(), tq.max(); mid = (t0 + t1) / 2; span = max(1e-3, (t1 - t0) / 2)
        a = (th - mid) / span                                     # (-1 .. 1 across the lock, in its own angle)
        ang = math.radians(mid); ux, uy = math.cos(ang) * (-1 if c.mir else 1), math.sin(ang)
        # (th grows clockwise on the screen (y down; mirrored side on); its + side is the direction (-uy, ux) rotated: lit if that side
        # faces the light from the top left)
        px_, py_ = -uy, ux
        if c.mir: px_, py_ = uy, -ux
        if px_ * -0.6 + py_ * -0.8 < 0: a = -a                    # (a: +1 at the lit edge)
        rq = r[q]; t = np.clip((r - rq.min()) / max(1e-3, rq.max() - rq.min()), 0, 1)
        st = np.full((H, W), 3)
        st = np.where(a < -0.38, 2, st)
        st = np.where(t > tipdark, np.minimum(st, 2), st)
        st = lit_mass(c, q, st, (a > 0.1) & (t < tipdark + 0.05), band if band is not None else BANDS[0])
        K.add(q, st, z + k * 0.001); out.append(q)
    return out

def under_all(c, K, ms, lit=0.55):
    for z, m in ms.items(): K.add(m, under(c, m, lit=lit), z - 0.05)

def waist_d(F):
    c = HC(F); K = Kit(c)
    BANDS[0] = arc(c, 48 if not c.side else 51, 50, 17.0, 3.6, -165, -100)   # (the KIT RULE: the mass lit once, one broken band)
    if c.side:
        e = WAIST_END + 1.0
        sheet = [(48, 44), (64, 40), (67.2, 50), (67.8, 62), (68.8, 72), (69.4, 90.0), (69.6, e - 1.0), (69.0, e), (60.2, e), (59.4, e - 1.0),
                 (59.8, 100.0), (60.0, 90.0), (60.8, 80.0), (60.4, 72.0), (57.0, 66.0)]
        sheet = hang(c, sheet, (62.0, 62.0), g=1.0, L=10.0)   # (b5 r1 critic: in the bent hits the length hangs straight down from the nape)
        m = (c.shell(3.6, 1.8) | c.poly(sheet)) & ~hole_side(c, SIDE_FACE)
        fr = c.poly([(34.0, 47.6), (34.0, 42.0), (36.6, 37.6), (42.0, 36.6), (44.0, 47.0), (40.0, 48.4), (36.6, 47.8)]) & ~hole_side(c, SIDE_FACE)
        hi, lo = m & c.above(66), m & c.below(66)
        hi |= fr
        ms = {51.0: hi, 44.0: lo & ~hi}
        under_all(c, K, ms)
        radial(c, K, hi, (52, 18), [-60, 30, 58, 76, 92, 108, 124, 150, 250], 51.1)
        ox, oy = hang(c, [(62.0, 50.0)], (62.0, 62.0), g=1.0, L=10.0)[0]
        radial(c, K, ms[44.0], (ox, oy), [60, 80, 92, 104, 130], 44.1, tips=(2.6, 1.0), keep=c.above(e - 7), seed=354, glow=0.3)
    else:
        ms, other = mass_of(F, waist)
        under_all(c, K, ms)
        if c.fac == 'S':
            radial(c, K, ms[51.0] & c.above(66), (48, 16), [0, 26, 46, 62, 74, 84, 94, 104, 116, 132, 154, 180], 51.1, tips=(1.6, 0.8), keep=c.above(45.6), seed=351)
            if 51.0 in ms: radial(c, K, ms[51.0] & c.below(66), (66, 50), [60, 84, 100, 130], 51.5, glow=0.4)
            for z in ms:
                if z != 51.0: radial(c, K, ms[z], (48, 40), [40, 70, 80, 90, 100, 110, 140], z + 0.1)
        else:
            radial(c, K, ms[51.0], (48, 18), [40, 62, 72, 80, 88, 96, 104, 112, 122, 140], 51.1, tips=(2.0, 0.8), keep=c.above(WAIST_END - 6), seed=352, glow=0.2)
            for z in ms:
                if z != 51.0: radial(c, K, ms[z], (48, 20), [60, 75, 85, 95, 105, 120], z + 0.1)
        c.parts += other
    K.emit()
    done4(F, c)
S.HAIRS['waist_d'] = waist_d

def wet(c, lk, band, z=51.2):
    """lank's hard wet shine: one crisp crescent on the shine step with the row under it on the deep step (a hard edge, no soft light)"""
    shine_one(c, lk, band, z=z, rim=1)

def lank_d(F):
    c = HC(F); K = Kit(c)
    BANDS[0] = arc(c, 48 if not c.side else 51, 50, 17.0, 3.6, -165, -100)   # (the KIT RULE: the mass lit once, one broken band)
    tipped = [(0, 3.0), (0.55, 3.2), (0.85, 2.0), (1, 0.4)]
    if c.fac == 'S':
        m = c.shell(1.6, 1.4) & ~hole_front(c, [(29, 70), (32.4, 60), (34.6, 50.4), (36.6, 46.0), (40.6, 44.2), (44.6, 43.4), (47.4, 42.4), (48.6, 42.4),
                                                (51.4, 43.4), (55.4, 44.2), (59.4, 46.0), (61.4, 50.4), (63.6, 60), (67, 70)])
        part = c.poly([(47.5, 37.0), (48.5, 37.0), (48.6, 42.6), (47.4, 42.6)])
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m & ~part, (48, 30), [-90, 20, 50, 80, 100, 130, 160], 51.1)
        for k, pts in enumerate(LANK_S_L):
            mm, st = plock(c, [(x + 2.0, y) for x, y in pts], tipped, cres=(0.08, 0.4), glow=0.3)
            K.add(mm & c.above(66), st, 51.3 + k * 0.01, grp=('L', k)); K.add(mm & c.below(66), st, 43.0 + k * 0.01, grp=('L', k))
        for k, pts in enumerate(LANK_S_R): K.add(*plock(c, pts, [(0, 2.4), (0.6, 2.4), (1, 0.4)], cres=(0.08, 0.4)), 51.3 + k * 0.01)
    elif c.fac == 'N':
        m = c.shell(1.6, 1.2) | c.poly([(30.4, 52), (65.6, 52), (65.4, 60), (62.4, 66.0), (58.0, 72.0), (56.0, 82.0), (36.0, 84.0), (33.4, 76.0), (31.6, 66.0), (30.6, 60)])
        m &= ~hole_front(c, [(28, 70), (32, 70)])
        ps = [[(35.0, 66.0), (34.6, 78.0), (35.0, 84.0)], [(40.4, 68.0), (39.6, 80.0), (39.8, 86.6)], [(46.4, 68.0), (46.6, 80.0), (46.4, 86.0)],
              [(52.6, 66.0), (52.8, 76.0), (52.6, 83.0)], [(57.0, 58.0), (57.2, 66.0), (57.0, 70.0)]]
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m, (48, 26), [-90, 60, 72, 84, 96, 108, 120], 51.1)
        for k, pts in enumerate(ps): K.add(*plock(c, pts, [(0, 3.0), (0.5, 3.0), (1, 0.4)] if k != 2 else [(0, 4.2), (0.5, 4.0), (1, 0.6)], cres=(0.05, 0.3)), 51.2 + k * 0.002)
    else:
        m = c.shell(1.6, 1.4) & ~hole_side(c, [(34.4, 46.6), (37.4, 45.6), (40.6, 45.0), (43.6, 46.2), (46.0, 49.0), (47.0, 54.0), (47.6, 60.0), (48.4, 70.0), (48.6, 128)])
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m, (60, 20), [-150, 30, 60, 90, 120, 150], 51.1)
        ps = [[(47.0, 52.0), (47.6, 60.0), (48.4, 70.0)], [(52.0, 56.0), (52.4, 66.0), (52.8, 75.0)], [(57.6, 58.0), (58.4, 68.0), (59.4, 80.0), (60.0, 91.0)],
              [(63.0, 56.0), (64.2, 66.0), (65.2, 78.0), (65.6, 92.0)], [(66.6, 52.0), (67.6, 62.0), (68.4, 70.0), (68.6, 77.0)]]
        ps = ps[1:] if c.mir else ps
        for k, pts in enumerate(ps): K.add(*plock(c, pts, [(0, 2.2), (0.6, 2.2), (0.85, 1.4), (1, 0.4)], cres=(0.08, 0.4)), 51.3 + k * 0.002)   # (side on round 1's widths: the club held behind
        # at the strike passes between them; the 3 px clumps show front on and from behind)
    K.emit()
    wet(c, lk, arc(c, 48 if not c.side else 52, 52, 15.0, 2.4, -150, -95))
    done4(F, c)
S.HAIRS['lank_d'] = lank_d

def lowtail_d(F):
    c = HC(F); K = Kit(c)
    BANDS[0] = arc(c, 48 if not c.side else 51, 50, 17.0, 3.6, -165, -100)   # (the KIT RULE: the mass lit once, one broken band)
    if c.fac == 'S':
        m = (c.shell(2.6, 2.4) | c.poly([(29.6, 48.0), (28.8, 54.0), (29.6, 60.0), (32.0, 62.0), (34.0, 56.0), (33.6, 48.0)]) |
             c.poly([(66.4, 48.0), (67.2, 54.0), (66.4, 60.0), (64.0, 62.0), (62.0, 56.0), (62.4, 48.0)])) & ~hole_front(c, [(31.0, 70), (33.4, 62), (34.0, 54.0)] + PT_S[3:-3] + [(62.0, 54.0), (62.6, 62), (65.0, 70)])
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m, (48, 74), [-178, -150, -128, -108, -90, -72, -52, -30, -2], 51.1)   # (the sides swept back and down over the ears' tops)
        # (b5 r1 critic: front on the low tail showed nothing: its tie's bump and the tail's end peek out under the jaw on the wearer's right)
        K.add(*plock(c, [(41.0, 66.6), (40.4, 70.0), (39.8, 72.6)], [(0, 2.6), (0.5, 2.4), (1, 0.6)], cres=(0.1, 0.5), glow=0.5), 29.0)
        K.emit()
        tie_acc(c, c.ell(41.2, 66.8, 2.4, 1.7), z=29.5)
    elif c.fac == 'N':
        m = c.shell(2.6, 2.0) & ~hole_front(c, [(28, 58), (31, 62.0), (35, 64.6), (39.6, 65.6), (43.6, 66.4), (48, 66.8), (52.4, 66.4), (56.4, 65.6), (61, 64.6),
                                                (65, 62.0), (68, 58)])
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m, LT_TIE, [-170, -140, -110, -80, -50, -20, 10], 51.1)
        K.emit()
        tail_locks(c, LT_N, [(0, 3.8), (0.16, 5.6), (0.5, 5.8), (0.8, 4.4), (1.0, 1.4)], z=52.2, seed=381, nl=3)
        tie_acc(c, c.ell(LT_TIE[0], LT_TIE[1] + 0.6, 3.4, 1.9))
    else:
        m = (c.shell(2.6, 2.0) | c.poly([(56, 54), (62, 56), (65.0, 62.0), (63.0, 66.0), (58.0, 62.0)])) & ~hole_side(c, [(32.6, 45.6), (36.2, 45.0), (39.6, 44.6),
                       (42.8, 45.4), (45.2, 47.6), (46.6, 51.6), (47.4, 56.0), (50.0, 57.0), (53.0, 56.6), (56.6, 57.4), (58.4, 60.0), (60.0, 63.0), (62.0, 65.0), (67, 66)])
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m, (62, 64), [-180, -150, -125, -100, -75, -50, -20], 51.1)
        K.emit()
        tail_locks(c, LT_W, [(0, 2.4), (0.2, 3.2), (0.6, 3.0), (0.88, 1.8), (1.0, 0.7)], z=51.6, seed=382)
        tie_acc(c, c.ell(62.6, 64.4, 1.8, 2.4))
    done4(F, c)
S.HAIRS['lowtail_d'] = lowtail_d

def plait_d(F):
    c = HC(F); K = Kit(c)
    BANDS[0] = arc(c, 48 if not c.side else 51, 50, 17.0, 3.6, -165, -100)   # (the KIT RULE: the mass lit once, one broken band)
    if c.fac == 'S':
        m = c.shell(2.6, 1.8) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.6), (47.4, 42.6),
                                                (48.6, 42.6), (52, 43.8), (55.6, 44.4), (58.8, 45.6), (61.2, 48.0), (63.2, 51.2), (64.4, 55.0), (67, 56)])
        part = c.poly([(47.0, 36.0), (49.0, 36.0), (49.0, 43.0), (47.0, 43.0)])
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m & ~part, (48, 20), [-90, 10, 40, 64, 84, 96, 116, 140, 170], 51.1)
        K.emit()
        # (b5 r1 critic: the plait's root at the neck on the wearer's left, its first lobes and tie in front of the shoulder line)
        if PLAIT_TUCK(clip_of(F), 'S') == 'tuck': plait(c, PL_S, 3.6, z=29.0, seed=391, sec=4.8)
        else: plait(c, [(57.0, 60.0), (57.6, 66.0), (58.0, 72.0), (58.4, 80.0)], 3.8, z=29.0, seed=391, sec=4.8)
    elif c.fac == 'N':
        m = c.shell(2.6, 1.8) & ~hole_front(c, NAPE)
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m, (PL_N[0][0], 60.0), [-160, -125, -95, -65, -35, -5, 30, 100], 51.1)
        K.emit()
        plait(c, PL_N, 3.6, z=52.4, seed=392, sec=4.8, tie_at=True, tuft=3.0)
    else:
        m = c.shell(2.6, 1.8) & ~hole_side(c, HL_W)
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m, (62, 60), [-180, -150, -120, -90, -60, -25, 10, 60], 51.1)
        K.emit()
        n0 = len(c.parts); plait(c, PL_W, 3.2, z=51.6, seed=393, sec=4.6, tie_at=True, tuft=2.8)
        zdown(c, n0, 68.0, 44.0)
    tie_layer(c)
    done4(F, c)
S.HAIRS['plait_d'] = plait_d
PLAIT_TUCK = VARIANT['plait_d'] = lambda clip, fac=None: 'tuck' if clip in ('axe', 'pick') and fac == 'S' else 'out'

GB_NAPE_V = [(26, 50), (29.6, 53.6), (33.4, 57.0), (37.4, 60.0), (41.6, 62.8), (45.4, 65.0), (48, 66.4), (50.6, 65.0), (54.4, 62.8), (58.6, 60.0),
             (62.6, 57.0), (66.4, 53.6), (70, 50)]   # (b5 r1 critic: from behind the hair down to a point at the nape, swept up: a bare nape read as a cap)
def gibson_d(F):
    c = HC(F); K = Kit(c)
    BANDS[0] = arc(c, 48 if not c.side else 51, 50, 17.0, 3.6, -165, -100)   # (the KIT RULE: the mass lit once, one broken band)
    if c.fac == 'S':
        roll = c.poly([(30.6, 53.0), (28.8, 47.0), (28.8, 40.4), (31.0, 34.4), (36.4, 30.4), (42.4, 28.4), (48.0, 28.0), (53.6, 28.4), (59.6, 30.4), (64.6, 34.4),
                       (67.4, 40.0), (67.6, 46.0), (65.4, 52.0), (63.0, 47.4), (59.0, 44.6), (54.0, 43.6), (48.0, 43.4), (42.0, 43.6), (37.0, 44.6), (33.0, 47.4)])
        K.add(roll, under(c, roll), 51.0)
        lk = radial(c, K, roll, (48, 50), [-180, -156, -132, -110, -90, -70, -48, -24, 0], 51.1, cres=(0.35, 0.85), tipdark=2.0)
        K.emit()
        knot_ball(c, 57.0, 28.6, 5.6, 4.8, 50.2, wrap=c.ell(57.0, 32.8, 3.8, 1.0))
    elif c.fac == 'N':
        m = c.shell(3.4, 3.0, y_side=58.0) & ~hole_front(c, GB_NAPE_V)
        K.add(m, under(c, m), 51.0)
        lk = radial(c, K, m, GB_KNOT_N, [-30, 0, 25, 50, 75, 100, 125, 150], 51.1, cres=(0.4, 0.85), tipdark=2.0)
        K.emit()
        knot_ball(c, GB_KNOT_N[0], GB_KNOT_N[1], 5.4, 5.0, 52.4, wrap=c.ell(GB_KNOT_N[0] + 1.0, GB_KNOT_N[1] + 4.2, 3.6, 1.0))
    else:
        roll = c.poly([(35.6, 48.6), (34.6, 44.0), (35.6, 38.6), (38.6, 33.6), (43.6, 30.0), (50.0, 28.6), (56.6, 29.6), (62.0, 32.6), (66.0, 37.6), (68.2, 44.0),
                       (68.4, 51.0), (66.8, 57.0), (64.0, 61.6), (60.6, 63.0), (58.0, 60.0), (57.4, 54.0), (54.6, 50.4), (50.4, 49.6), (46.6, 48.6), (43.0, 46.6), (39.6, 47.4)])
        roll &= ~hole_side(c, [(36.0, 49.0), (39.6, 47.6), (43.0, 47.0), (45.6, 49.0), (47.0, 53.0), (49.0, 54.6), (50.6, 52.6), (53.6, 51.6), (56.6, 52.2), (58.0, 55.0), (59.0, 59.0), (61.0, 62.4), (67, 64)])
        K.add(roll, under(c, roll), 51.0)
        lk = radial(c, K, roll, (58, 58), [-180, -155, -130, -105, -80, -55, -30, 10], 51.1, cres=(0.35, 0.85), tipdark=2.0)
        K.emit()
        if not c.mir: knot_ball(c, 57.0, 28.6, 5.6, 4.8, 52.4, wrap=c.ell(56.6, 32.8, 3.8, 1.0))
        else: knot_ball(c, 60.6, 29.0, 4.4, 4.0, 50.2)
    done4(F, c)
S.HAIRS['gibson_d'] = gibson_d

# the drill's two styles take the names; batch 5 round 2's drafts stay as <style>_d until their full checks pass (round 1's functions
# stay: round 2's masses start from theirs, mass_of)
for _k in ('sidetail', 'locs'): S.HAIRS[_k] = globals()[_k + '_d']
