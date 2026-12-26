"""P1g batch 6: the glasses and the head and ear accessories on the player sheet v2 (CLOTHES2.md, batch 6; PIPELINE.md 10.6):
spr/hd/pl2_glasses_<id>[_<group>]_<m|f>.png and pl2_acc_<id>[...]: the layers pl_glasses_<id> and pl_acc_<id> the wardrobe already names.

Every piece here is RIGID ON THE HEAD (STANDARD 6.1), so it is drawn the way the hair and the hats are (hair2v.py): once per body, facing
and head pitch, on that facing's reference frame (hair2v.pitch_ref), and pasted on every frame at the head's whole-pixel offset, cut only
where the frame has a part of a higher depth in front (a hand at the face). The face's marks may move on the head facing S (the strike's
turn, a tipped head: hair2v.face_shift); the pieces worn ON the face (the glasses, the masks) ride them, as the beards do, so a lens
stays centred on its eye in every frame (the `face` check measures it against pl2.json's own eye anchors).

How they are drawn: hand-placed shapes in screen pixels from the reference frame's own anchors (F.anchor: each eye's middle, the mouth;
the head's and the ears' masks), never a flipped W: E is laid out from E's anchors and lit again from the top left. Each shape is solid
pixels in its slot's six v2 keys (key set b), so the maker's dyes reach every step: a frame or a band in its base step with a lit
top-left run (the light step) and a shaded bottom-right (the shadow step), a near-black outline only round the chunky pieces, a glint
in the highlight step. Thin lines (a 1 px rim, a chain) are held at one step: no cluster rule can melt them (this module paints, it does
not render).

Asymmetric pieces have a side on the body (STANDARD 7; the owner: "the low hawk goes the wrong way from the sideways view"): the
monocle on the wearer's RIGHT eye, the eyepatch, the bow and the flower on the wearer's LEFT. Facing S the wearer's right is the
screen's left; facing N it swaps; facing W the wearer's left side faces the camera (the right hand is the far one, style2x), facing E
the right side. A piece on the far side is hidden behind the head (cut by the head and the hair's envelope), except what stands past
them.

  python3 acc2.py run <id,...|all>      -> the layers cut into judge/_a2run/cache (local)
  python3 acc2.py layers <id,...> [OUT] -> the staged sheets (default judge/_a2run/layers; NOT spr/hd)
"""
import os, sys, math, pickle
os.environ.setdefault('ART2X_H', '168')
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import hair2v as HV
pl2x = HV.pl2x; S = HV.S
import player2x as X2
from player2x import H, W, PX, PY, poly_mask, ell_mask, cap_mask
import hd_index as HI

FACINGS, FH = pl2x.FACINGS, pl2x.FH
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.environ.get('ACC_RUN') or os.path.join(HERE, 'judge', '_a2run')   # (local, gitignored: caches and staged sheets)
K4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool); K8 = np.ones((3, 3), bool)

_SET = []
def setup():
    if _SET: return
    HV.setup(); _SET.append(1)

_KEY = {}
def key(slot, step):
    """a slot's v2 key colour at a step (0 outline .. 5 highlight), as (r, g, b)"""
    if slot not in _KEY: _KEY[slot] = [tuple(int(v) for v in c) for c in HI.ramp2(pl2x.SLOT[slot], HI.kind2(slot))]
    return _KEY[slot][step]

def sh(m, dx, dy):
    """m moved dx right, dy down (what falls off is lost)"""
    out = np.zeros_like(m); H_, W_ = m.shape
    ys, xs = slice(max(0, dy), H_ + min(0, dy)), slice(max(0, dx), W_ + min(0, dx))
    ys0, xs0 = slice(max(0, -dy), H_ + min(0, -dy)), slice(max(0, -dx), W_ + min(0, -dx))
    out[ys, xs] = m[ys0, xs0]; return out

def solid(m, base=3, outline=True, lit=4, shade=2):
    """a small solid shape's steps (-1 outside): its edge the outline (0) where outline, else its base; inside, the pixels whose top or
    left neighbour leaves the inside lit, whose bottom or right neighbour leaves it shaded (one light from the top left)"""
    st = np.full(m.shape, -1, np.int8)
    if not m.any(): return st
    inner = ndi.binary_erosion(m, structure=K4) if outline else m
    st[m] = 0 if outline else base; st[inner] = base
    top = inner & ~sh(inner, 0, 1); left = inner & ~sh(inner, 1, 0)
    bot = inner & ~sh(inner, 0, -1); right = inner & ~sh(inner, -1, 0)
    st[inner & (bot | right)] = shade; st[inner & (top | left)] = lit
    return st

def ring(cx, cy, rx, ry, t=1.0):
    """an ellipse's rim, t px thick (8-connected, never broken)"""
    o = ell_mask(cx, cy, rx, ry); i = ell_mask(cx, cy, max(0.1, rx - t), max(0.1, ry - t))
    return o & ~i

def bone(m, lit=4, base=3, shade=2):
    """(batch 6 round 2) a chunky shape's steps with a SELECTIVE outline (STANDARD 4): its edge open to the bottom or the right the outline
    (0), its edge open only to the top or the left the deep step (1), so it is not cut out against the light; inside, the top-left pixels
    lit, the bottom-right shaded"""
    st = np.full(m.shape, -1, np.int8)
    if not m.any(): return st
    inner = ndi.binary_erosion(m, structure=K4); edge = m & ~inner
    dark = edge & (~sh(m, 0, -1) | ~sh(m, -1, 0))   # (the pixel under it or right of it is outside)
    st[edge] = 1; st[dark] = 0; st[inner] = base
    top = inner & ~sh(inner, 0, 1); left = inner & ~sh(inner, 1, 0); bot = inner & ~sh(inner, 0, -1); right = inner & ~sh(inner, -1, 0)
    st[inner & (bot | right)] = shade; st[inner & (top | left)] = lit
    # where the shape is 1-2 px thin (a tine's end, a tip) there is no inside to light: its lit-side pixel takes the light step and a 1 px wide
    # pixel the base, so a tip ends in bone, not in a dark spike
    thin = edge & ~ndi.binary_dilation(inner, structure=K8)
    lo = ~sh(m, 1, 0) | ~sh(m, 0, 1); ro = ~sh(m, -1, 0) | ~sh(m, 0, -1)
    st[thin & lo & ~ro] = lit; st[thin & lo & ro] = base
    return st

def taper(pts, r0, r1):
    """a tube along the polyline pts, its radius tapering from r0 at the first point to r1 at the last (a beam, a tine, a beak)"""
    L = [0.0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    m = np.zeros((H, W), bool)
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        ra, rb = r0 + (r1 - r0) * L[k] / L[-1], r0 + (r1 - r0) * L[k + 1] / L[-1]
        m |= cap_mask(a, b, ra, rb)
    return m

def hline(x0, x1, y):
    m = np.zeros((H, W), bool); y = int(round(y))
    if 0 <= y < H: m[y, max(0, int(round(min(x0, x1)))):min(W, int(round(max(x0, x1))) + 1)] = True
    return m

def line(p0, p1):
    """a 1 px line, 8-connected (one pixel a step along its longer axis)"""
    m = np.zeros((H, W), bool); n = int(max(abs(p1[0] - p0[0]), abs(p1[1] - p0[1]))) + 1
    for k in range(n + 1):
        t = k / max(1, n); x, y = int(round(p0[0] + (p1[0] - p0[0]) * t)), int(round(p0[1] + (p1[1] - p0[1]) * t))
        if 0 <= x < W and 0 <= y < H: m[y, x] = True
    return m

class Canvas:
    """the piece as painted on one reference frame: rgba in key colours and a depth per pixel; a later paint at the same or a higher
    depth wins"""
    def __init__(s): s.rgba = np.zeros((H, W, 4), np.uint8); s.z = np.full((H, W), -1e9, np.float32)
    def put(s, m, slot, step, z):
        """m: a mask painted at one step, or a step map (-1 outside) when step is None"""
        st = m if step is None else np.where(m, step, -1).astype(np.int8)
        for k in range(6):
            sel = (st == k) & (z >= s.z)
            if sel.any(): s.rgba[sel] = key(slot, k) + (255,); s.z[sel] = z
    def clear(s, m): s.rgba[m] = 0; s.z[m] = -1e9

# ---------------------------------------------------------------- the reference frame's geometry
class Geo:
    """a reference frame's head: the eyes, the mouth, the head and ear masks, the side's sign"""
    def __init__(s, F):
        s.F = F; s.fac = F.fac; s.side = F.fac in ('W', 'E'); s.sg = -1 if F.fac == 'W' else 1   # (side on: the face's way on the screen)
        a = F.anchor; s.head = [p for p in F.parts if p.name == 'head'][0].mask; s.ears = [p.mask for p in F.parts if p.name == 'ear' and p.mask.any()]
        s.eyes = sorted(a['eyes'] if 'eyes' in a else ([a['eye']] if a.get('eye') else [])); s.mouth = a.get('mouth')
        ys, xs = np.nonzero(s.head); s.top, s.bot = int(ys.min()), int(ys.max()); s.cx = (xs.min() + xs.max() + 1) / 2.0
        s.ey = s.eyes[0][1] if s.eyes else (s.top + 18.5)
    def span(s, y):
        """the head's left and right x at row y (the bald skull)"""
        xs = np.nonzero(s.head[int(round(y))])[0]; return (int(xs.min()), int(xs.max())) if len(xs) else (int(s.cx), int(s.cx))
    def front(s, y):
        """side on: the face's front-most x at row y"""
        l, r = s.span(y); return l if s.sg < 0 else r
    def back(s, y):
        l, r = s.span(y); return r if s.sg < 0 else l
    def ear_box(s):
        e = s.ears[0] if s.ears else np.zeros((H, W), bool)
        ys, xs = np.nonzero(e); return (int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())) if len(xs) else None
    def env(s, grow=4):
        """the hair's envelope: the skull grown by a typical hair's thickness (what lies behind it on the far side is hidden)"""
        return ndi.binary_dilation(s.head, structure=K8, iterations=grow)

Z_FACE = 52.0     # over the face (the head 50, the ear 49), under a hand in front of the face
Z_EAR = 51.5     # (side on the near ear lies at 51, over the head)
Z_HEAD = 58.0     # head accessories: over the head, under a hand raised in front of it
Z_FAR = 49.5      # a far-side piece: under the head (cut by it), so only what stands past the head shows

# ---------------------------------------------------------------- the glasses (slots frame, lens; the monocle and welding specs metal)
def lens_glint(cv, cx, cy, rx, ry, slot='lens', step=5, n=2):
    """a clear lens: its glint, a short diagonal of `n` px in the lens's upper left (the eye shows through the rest)"""
    for k in range(n):
        x, y = int(round(cx - rx * 0.45 + k)), int(round(cy - ry * 0.45 - k * 0.0 + (k * 0)))
        m = np.zeros((H, W), bool)
        if 0 <= x < W and 0 <= y < H: m[y - (k if n > 1 else 0) + (n - 1) // 2 * 0, x] = True
        cv.put(m, slot, step, Z_FACE + 0.2)

def temple_S(cv, G, x_lens, y, side, slot='frame', step=1, z=Z_FACE):
    """facing S, a temple from a lens's outer edge to the head's edge (side -1 the screen's left)"""
    l, r = G.span(y)
    xe = l if side < 0 else r
    m = hline(x_lens, xe, y) & ~ndi.binary_erosion(G.head, structure=K4, iterations=0) | hline(x_lens, xe, y)
    cv.put(m, slot, step, z)

def glasses_front(cv, G, kind):
    """facing S: two lenses round the eyes (the eyes' own anchors), a bridge, the temples to the head's edge"""
    (lx, ly), (rx_, ry_) = G.eyes[0], G.eyes[1]; cy = (ly + ry_) / 2.0
    if kind == 'monocle':   # the wearer's right eye: the screen's left facing S
        # (round 2, the critic's 5: a 1 px ring vanished into the skin by moonlight, 0.003) a 2 px rim: a dark outer ring (the metal's outline
        # step, the night edge all round) and a gold inner ring lit along its top-left arc, shaded bottom-right; the glass a pale crescent on its
        # upper left with a 3 px diagonal glint (the eye shows through the rest); the chain from the rim's outer foot down to the collar
        ex, ey = lx, ly + 0.2; RX, RY = 4.9, 4.5
        outer = ring(ex, ey, RX, RY); inner = ring(ex, ey, RX - 1.0, RY - 1.0)
        st = np.where(inner, 3, -1).astype(np.int8); st[inner & (PY < ey - 0.8) & (PX < ex + 1.2)] = 4; st[inner & (PY > ey + 1.0) & (PX > ex - 0.8)] = 2
        st[outer] = 0; cv.put(st, 'metal', None, Z_FACE + 0.1)
        glass = ell_mask(ex, ey, RX - 2.0, RY - 2.0)
        cres = glass & ~ell_mask(ex + 1.2, ey + 1.2, RX - 2.0, RY - 2.0)   # (the lit crescent of the glass, upper left)
        cv.put(cres, 'lens', 4, Z_FACE + 0.15)
        g = np.zeros((H, W), bool)
        for k in range(3): g[int(round(ey - 2.0 + k)), int(round(ex - 1.0 - k))] = True
        cv.put(g & glass, 'lens', 5, Z_FACE + 0.2)
        ch = line((ex - 3.4, ey + 3.8), (ex - 4.6, ey + 8.0)) | line((ex - 4.6, ey + 8.0), (ex - 5.0, G.bot + 3.0))   # the chain to the collar
        cv.put(ch & ~ell_mask(ex, ey, RX, RY), 'metal', 1, Z_FACE - 0.1); return
    P = dict(round=(4.4, 4.0, 1.0), square=(4.6, 3.6, 1.0), shades=(4.6, 3.8, 1.0), cateye=(4.6, 3.6, 1.0), owl=(5.2, 4.8, 2.0),
             goggles=(5.0, 4.6, 2.0), welding=(4.6, 4.2, 1.0), thickframe=(4.8, 3.8, 2.0), mirror=(4.8, 3.8, 1.0))[kind]
    rxx, ryy, t = P
    for (ex, ey), sd in (((lx, ly), -1), ((rx_, ry_), 1)):
        if kind in ('square', 'thickframe', 'shades', 'mirror'):
            o = poly_mask([(ex - rxx, ey - ryy), (ex + rxx, ey - ryy), (ex + rxx, ey + ryy - 0.6), (ex + rxx - 1.2, ey + ryy), (ex - rxx + 1.2, ey + ryy), (ex - rxx, ey + ryy - 0.6)])
            inn = poly_mask([(ex - rxx + t, ey - ryy + (2 if kind == 'thickframe' else t)), (ex + rxx - t, ey - ryy + (2 if kind == 'thickframe' else t)), (ex + rxx - t, ey + ryy - t), (ex - rxx + t, ey + ryy - t)])
        elif kind == 'cateye':   # (round 2, the critic's 5.5: "the square's twin at 1x") the outer top corner swept UP and OUT into a
            # pointed wing 3 px past the lens and 3 rows over its top (the lock: its point 2 px, not a 1 px sliver); the top bar slants up toward it and is 2 px thick; the lens's bottom rounded
            # and narrower, so the frame is a tilted almond, never a box
            o = poly_mask([(ex - sd * (rxx - 0.2), ey - ryy + 1.6), (ex - sd * 1.0, ey - ryy + 0.6), (ex + sd * (rxx - 0.6), ey - ryy - 0.8),
                           (ex + sd * (rxx + 3.0), ey - ryy - 3.0), (ex + sd * (rxx + 3.2), ey - ryy - 1.4), (ex + sd * (rxx + 1.4), ey - 0.4), (ex + sd * (rxx - 0.8), ey + ryy - 0.8),
                           (ex + sd * 0.6, ey + ryy + 0.2), (ex - sd * (rxx - 1.6), ey + ryy - 0.6), (ex - sd * rxx, ey + 0.6)])
            inn = ell_mask(ex - sd * 0.2, ey + 0.4, rxx - 1.1, ryy - 1.0) & o
            inn &= ~sh(o & ~ndi.binary_erosion(o, structure=K4), 0, 1)   # (the top bar 2 px)
        else:
            o = ell_mask(ex, ey, rxx, ryy); inn = ell_mask(ex, ey, rxx - t, ryy - t)
        rim = o & ~inn
        if kind in ('shades', 'mirror', 'welding'):   # dark lenses filling the rim
            dark = 'frame' if kind == 'welding' else 'lens'
            st = np.where(inn, 1 if kind != 'mirror' else 2, -1).astype(np.int8)
            if kind == 'mirror':   # a reflective lens: lighter to the top, a highlight streak
                st[inn & (PY < ey - 0.5)] = 3; st[inn & (PY < ey - 2.0)] = 4
                st[inn & (np.abs((PX - ex) + (PY - ey) + 1.0) < 0.6)] = 5
            else:
                st[inn & (np.abs((PX - ex) + (PY - ey) + 1.5) < 0.6) & (PY < ey)] = 3   # a glint streak, upper left
            cv.put(st, dark, None, Z_FACE)
        if kind == 'goggles':   # work goggles: the glass filled (the lens colour, lighter to the top, a glint), so they read as goggles
            st = np.where(inn, 3, -1).astype(np.int8); st[inn & (PY < ey - 0.5)] = 4; st[inn & ~sh(inn, 0, -1)] = 2
            cv.put(st, 'lens', None, Z_FACE)
        rs = 'metal' if kind == 'welding' else 'frame'
        st = np.where(rim, 3 if t < 2 else 3, -1).astype(np.int8)
        st[rim & (PY < ey - 0.5) & (PX < ex + 0.5)] = 4   # (the rim's top-left arc lit, one run: a lit top row and a dark bottom row on a thick rim left lone px)
        cv.put(st, rs, None, Z_FACE + 0.1)
        if kind in ('round', 'square', 'cateye', 'owl', 'thickframe', 'goggles'):   # a clear lens's glint
            g = np.zeros((H, W), bool); gx, gy = int(round(ex - rxx * 0.4)), int(round(ey - ryy * 0.35))
            g[gy, gx] = True; g[gy + 1, gx - 1 if kind != 'goggles' else gx] = True
            cv.put(g & inn, 'lens', 5, Z_FACE + 0.2)
        if kind == 'welding':   # the side shield: a small mesh plate at the outer edge
            shm = poly_mask([(ex + sd * (rxx - 0.4), ey - 2.6), (ex + sd * (rxx + 2.0), ey - 1.8), (ex + sd * (rxx + 2.0), ey + 2.4), (ex + sd * (rxx - 0.4), ey + 3.0)]) & ~o
            cv.put(solid(shm, base=2, outline=False, lit=3, shade=1), 'metal', None, Z_FACE)
    # the bridge over the nose (an arch for the round kinds), and the temples to the head's edge
    xl_in, xr_in = lx + rxx - 0.5, rx_ - rxx + 0.5
    br = hline(xl_in, xr_in, cy - (2 if kind in ('round', 'owl', 'goggles') else 1.0))
    if kind in ('round', 'owl'): br |= hline(xl_in + 1, xr_in - 1, cy - 3.0) & ~hline(xl_in + 2, xr_in - 2, cy - 2.0) | (hline(xl_in, xl_in, cy - 2) | hline(xr_in, xr_in, cy - 2))
    if kind == 'goggles': br = hline(xl_in, xr_in, cy - 1.0) | hline(xl_in, xr_in, cy)
    cv.put(br, 'metal' if kind == 'welding' else 'frame', 3 if kind != 'goggles' else 2, Z_FACE + 0.05)
    for (ex, ey), sd in (((lx, ly), -1), ((rx_, ry_), 1)):
        yt = ey - (1.0 if kind not in ('goggles',) else 0.0); l, r = G.span(yt)
        xs, xe = (ex - sd * 0 + sd * rxx, l if sd < 0 else r)
        tm = hline(xs, xe, yt)
        if kind == 'goggles': tm = tm | hline(xs, xe, yt + 1)   # (the strap: 2 rows)
        cv.put(tm, 'metal' if kind == 'welding' else 'frame', 2 if kind != 'goggles' else 3, Z_FACE)

def glasses_side(cv, G, kind):
    """side on: the near lens just in front of the eye, seen edge on (a narrow oval whose back overlaps the face's edge), the temple back to
    the top of the ear"""
    (ex, ey) = G.eyes[0]; sg = G.sg; fx = G.front(ey)
    eb = G.ear_box(); ear_x = (eb[0] if sg < 0 else eb[1]) if eb else G.back(ey); ear_y = (eb[2] + 1) if eb else ey
    if kind == 'monocle':   # the monocle is on the wearer's right eye: the camera sees it facing E (the right side)
        if G.fac != 'E': return
        # (round 2) edge on: a 3 px wide oval, its outer ring the dark outline step, the gold inside it lit at the top, a glint on the glass
        cx = ex + sg * 1.6; o = ell_mask(cx, ey, 1.9, 4.6); inn = ndi.binary_erosion(o, structure=K4)
        st = np.where(o, 0, -1).astype(np.int8); st[inn] = 3; st[inn & (PY < ey - 1.0)] = 4; st[inn & (PY > ey + 1.5)] = 2
        cv.put(st, 'metal', None, Z_FACE + 0.1)
        g = np.zeros((H, W), bool); g[int(ey - 2), int(round(cx))] = g[int(ey - 1), int(round(cx))] = True; cv.put(g & inn, 'lens', 5, Z_FACE + 0.2)
        cv.put(line((cx - sg * 0.6, ey + 4.6), (cx - sg * 2.4, G.bot + 3.0)) & ~o, 'metal', 1, Z_FACE - 0.1); return
    w = dict(owl=2.4, goggles=2.6, thickframe=2.2, welding=2.0).get(kind, 1.8); hh = dict(owl=4.8, goggles=4.6, square=3.6, thickframe=3.8, cateye=3.6).get(kind, 4.0)
    cx = fx + sg * (w - 0.6)   # (the lens stands just in front of the face's edge at the eye row)
    o = ell_mask(cx, ey, w, hh) if kind not in ('square', 'thickframe', 'shades', 'mirror') else poly_mask([(cx - w, ey - hh), (cx + w, ey - hh), (cx + w, ey + hh - 0.6), (cx - w, ey + hh - 0.6)])
    inn = ndi.binary_erosion(o, structure=K4)
    if kind in ('shades', 'mirror', 'welding'):
        st = np.where(inn, 1, -1).astype(np.int8)
        if kind == 'mirror': st[inn & (PY < ey - 0.5)] = 3; st[inn & (PY < ey - 2)] = 4
        cv.put(st, 'frame' if kind == 'welding' else 'lens', None, Z_FACE)
    rim = o & ~inn; st = np.where(rim, 3, -1).astype(np.int8); st[rim & (PY < ey - 0.5)] = 4
    cv.put(st, 'metal' if kind == 'welding' else 'frame', None, Z_FACE + 0.1)
    if kind not in ('shades', 'mirror', 'welding'):
        g = np.zeros((H, W), bool); g[int(round(ey - hh * 0.4)), int(round(cx))] = True; cv.put(g & inn, 'lens', 5, Z_FACE + 0.2)
    if kind == 'cateye':   # (round 2) the wing swept up and back at the lens's back top: a filled point 3 rows over the lens, lit on top
        wg = poly_mask([(cx - sg * (w - 0.4), ey - hh + 0.2), (cx - sg * (w + 2.8), ey - hh - 2.6), (cx - sg * (w + 1.0), ey - hh + 2.0)]) & ~inn
        stw = np.where(wg, 3, -1).astype(np.int8); stw[wg & ~sh(wg, 0, 1)] = 4; stw[wg & ~sh(wg, 0, -1)] = 1
        cv.put(stw, 'frame', None, Z_FACE + 0.1)
    yt = ey - (1.0 if kind != 'goggles' else 0.0)
    xs = cx - sg * w; tm = hline(xs, ear_x, yt)
    if kind == 'goggles':   # the strap round to the back of the head, 2 rows
        tm = hline(xs, G.back(yt) - sg * 0, yt) | hline(xs, G.back(yt + 1), yt + 1)
        cv.put(tm, 'frame', 3, Z_FACE); cv.put(hline(xs, G.back(yt), yt), 'frame', 4, Z_FACE + 0.05)
        if kind == 'goggles':   # and the strap's band where it runs over the hair's envelope past the skull
            env = G.env(2) & ~G.head   # (only over the hair's nearest px: at 4 px past the skull it stood out past a short cut like a rod)
            cv.put((hline(G.back(yt), G.back(yt) - sg * -3, yt) | hline(G.back(yt + 1), G.back(yt + 1) - sg * -3, yt + 1)) & env, 'frame', 3, Z_FACE)
        return
    if kind == 'welding':   # the side shield
        shm = poly_mask([(xs - sg * 0.4, ey - 2.6), (xs - sg * 3.0, ey - 2.0), (xs - sg * 3.0, ey + 2.6), (xs - sg * 0.4, ey + 3.0)])
        cv.put(solid(shm, base=2, outline=False, lit=3, shade=1), 'metal', None, Z_FACE + 0.05)
    cv.put(tm, 'metal' if kind == 'welding' else 'frame', 2, Z_FACE)

def glasses_back(cv, G, kind):
    """facing N: only a strap shows (the goggles' band round the back of the head, over the hair's envelope)"""
    if kind != 'goggles': return
    y = G.top + 18.5; env = G.env(1)   # (batch 6 polish: at 2 px past the skull the strap ran 1-2 px past a short cut from behind)
    for k, st in ((0, 4), (1, 3)):
        m = np.zeros((H, W), bool); yy = int(round(y + k)); xs = np.nonzero(env[yy])[0]
        if len(xs): m[yy, xs.min():xs.max() + 1] = True
        cv.put(m, 'frame', st, Z_FACE)

def eyepatch(cv, G):
    """the wearer's LEFT eye (facing S the screen's right): a filled patch, the strap across the forehead to the far side of the head and
    round the temple. Side on the patch shows facing W (the left side toward the camera); facing E only the strap; from behind the strap"""
    if G.fac == 'S':
        ex, ey = G.eyes[1]
        pm = ell_mask(ex, ey + 0.4, 4.6, 4.2)
        cv.put(solid(pm, base=3, outline=True), 'frame', None, Z_FACE + 0.1)
        st1 = line((ex - 3.2, ey - 3.0), (G.span(ey - 9)[0], ey - 9.0)); st2 = line((ex + 4.0, ey - 0.6), (G.span(ey - 1)[1], ey - 1.0))
        cv.put(st1 | st2, 'frame', 1, Z_FACE)
    elif G.side:
        ex, ey = G.eyes[0]; sg = G.sg; fx = G.front(ey); bx = G.back(ey - 4)
        if G.fac == 'W':
            pm = poly_mask([(fx + sg * 0.6, ey - 3.6), (ex - sg * 3.0, ey - 3.8), (ex - sg * 3.4, ey + 3.4), (fx + sg * 0.6, ey + 3.2)])
            cv.put(solid(pm, base=3, outline=True), 'frame', None, Z_FACE + 0.1)
            cv.put(line((ex - sg * 3.0, ey - 2.0), (bx, ey - 5.0)), 'frame', 1, Z_FACE)
        else:   # facing E: the strap alone, across the temple (the patch is on the far eye)
            cv.put(line((fx - sg * 1.0, ey - 8.0), (bx, ey - 5.0)), 'frame', 1, Z_FACE)
    else:   # from behind: the strap across the back of the head, over the hair's envelope
        y = G.top + 16.0; env = G.env(2); xs = np.nonzero(env[int(y)])[0]
        if len(xs): cv.put(line((xs.min(), y - 1.0), (xs.max(), y + 2.0)), 'frame', 2, Z_FACE)

def blindfold(cv, G):
    """a band of cloth across both eyes (4 rows, the eyes' own row its middle), round the head over the hair at the sides and the back,
    knotted at the back with two short tails. Front on it spans the skull and a px past it (over the ears' line); side on it starts at the
    face's own front edge and runs back over the hair's envelope to the knot"""
    ey = G.ey; y0, y1 = int(round(ey - 2.0)), int(round(ey + 1.0)); env = G.env(3)
    band = np.zeros((H, W), bool)
    for y in range(y0, y1 + 1):
        if G.fac == 'S':
            l, r = G.span(y); band[y, l - 1:r + 2] = True
        elif G.fac == 'N':
            xs = np.nonzero(env[y])[0]
            if len(xs): band[y, xs.min():xs.max() + 1] = True
        else:
            xs = np.nonzero(env[y])[0]; fx = G.front(y)
            if len(xs): band[y, (fx if G.sg < 0 else xs.min()):((xs.max() if G.sg < 0 else fx) + 1)] = True
    if G.side:   # the knot at the back of the head, two short tails hanging from it
        bx = int(np.nonzero(env[int(ey)])[0].max() if G.sg < 0 else np.nonzero(env[int(ey)])[0].min()); d = -G.sg
        band |= ell_mask(bx + d * 0.6, ey - 0.5, 1.8, 2.0)
        for k in (0.0, 1.6): band |= ndi.binary_dilation(line((bx + d * (0.4 + k), ey + 1.5), (bx + d * (1.4 + 1.4 * k), ey + 6.0 - k)), structure=np.array([[1, 1]], bool))
    if not G.side:   # (batch 6 polish: bands follow the skull) a ring round the head seen a little from above: its nearest part, the middle front
        # (or the middle back facing N), lies a px lower on the screen than at the sides; a dead-straight strip read as pasted on
        xs_ = np.nonzero(band.any(0))[0]; hw = (xs_.max() - xs_.min()) / 2.0 if len(xs_) else 1.0; mid = band & (np.abs(PX - G.cx) < 0.55 * hw)
        band = (band & ~mid) | sh(mid, 0, 1)
    if G.fac == 'N':
        kx = G.cx; band |= ell_mask(kx, ey - 0.5, 2.2, 2.0)
        for d in (-1, 1): band |= ndi.binary_dilation(line((kx + d * 0.8, ey + 1.5), (kx + d * 2.4, ey + 6.5)), structure=np.array([[1, 1]], bool))
    cv.put(solid(band, base=3, outline=True), 'frame', None, Z_FACE + 0.1)

def glasses(kind):
    def draw(G):
        cv = Canvas()
        if kind == 'eyepatch': eyepatch(cv, G)
        elif kind == 'blindfold': blindfold(cv, G)
        elif G.fac == 'S': glasses_front(cv, G, kind)
        elif G.side: glasses_side(cv, G, kind)
        else: glasses_back(cv, G, kind)
        return cv
    return draw

# ---------------------------------------------------------------- the ear pieces (slot acc: the item's ear colour; the hoops metal)
def near_ears(G):
    """the ears the camera sees, as (box, side): front and back both, side on the near one (its mask is the only ear the head draws)"""
    out = []
    for e in G.ears:
        ys, xs = np.nonzero(e); out.append(((int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())), -1 if xs.mean() < G.cx else 1))
    return out

def earrings(G):
    """gold studs with a short drop at each earlobe the camera sees"""
    cv = Canvas()
    for (x0, x1, y0, y1), sd in near_ears(G):
        cx = int(round((x0 + x1) / 2.0)) if not G.side else (x0 + 1 if G.sg < 0 else x1 - 1)
        st = np.full((H, W), -1, np.int8)
        st[y1 - 1, cx] = 4; st[y1 - 1, cx + 1] = 3; st[y1, cx] = 3; st[y1, cx + 1] = 2; st[y1 + 1, cx] = 2; st[y1 + 2, cx] = 5   # (a stud, a drop and its glint)
        for yy, xx in ((y1 - 1, cx + 2), (y1, cx + 2), (y1 + 1, cx + 1), (y1 + 2, cx + 1), (y1 + 3, cx), (y1 + 1, cx - 1), (y1 + 2, cx - 1), (y1 - 2, cx), (y1 - 2, cx + 1), (y1 - 1, cx - 1), (y1, cx - 1)): st[yy, xx] = 0   # (batch 6 verdict) a dark edge down
        # its shade side and round the drop: by moonlight gold's steps sit on the skin's own (base 0.323 against 0.307, the highlight 0.074 over it), so only a dark step parts them
        cv.put(st, 'acc', None, Z_EAR)
    return cv

def hoops(G):
    """a metal hoop hanging from each earlobe the camera sees"""
    cv = Canvas()
    # (round 2, the critic's 5.5: "boxy", night 0.019) round, hung from the lobe; by moonlight gold sits on the skin's own value, so a dark edge
    # (the metal's outline step) hugs its outer side from the left round the bottom. (The lock) A lobe hoop hangs in the plane of the head's
    # side: front and back it is EDGE ON, a thin vertical oval 3 px across; side on it faces the camera, a 1 px ring with the skin through it
    # (a full dark rim made it a gold disc on the cheek: the dark edge now only along its lower arc). A lit glint (the highlight, 2 px) on its
    # upper left, for the night as well as the day
    for (x0, x1, y0, y1), sd in near_ears(G):
        cx = (x0 + x1 + 1) / 2.0 if not G.side else (x0 + 1.5 if G.sg < 0 else x1 - 0.5)
        cy = y1 + 3.6
        if not G.side:
            RX, RY = 1.45, 3.2
            r = ring(cx, cy, RX, RY); st = np.where(r, 3, -1).astype(np.int8)
            st[r & (PX < cx - 0.2)] = 4; st[r & (PX > cx + 0.2) & (PY > cy - 0.5)] = 2
            edge = ring(cx, cy, RX + 1.0, RY + 1.0) & ~ell_mask(cx, cy, RX, RY) & (((PX - cx) * -sd > -0.6) | (PY > cy + 1.0))   # (on its face side and under it:
            # where it meets the jaw's skin)
        else:
            RX = RY = 2.7
            r = ring(cx, cy, RX, RY); st = np.where(r, 3, -1).astype(np.int8)
            st[r & (PY < cy - 0.6) & (PX < cx + 0.6)] = 4; st[r & (PY > cy + 0.6) & (PX > cx - 0.6)] = 2
            edge = ring(cx, cy, RX + 1.0, RY + 1.0) & ~ell_mask(cx, cy, RX, RY) & (PY > cy - 0.4)
        g = r & (PY < cy - 0.4) & (PX < cx)
        if g.any():   # (the glint: the ring's upper-left pixel and the one under it on the ring)
            ys, xs = np.nonzero(g); k = int(np.argmin(ys * 2 + xs)); st[ys[k], xs[k]] = 5
            nb = [(ys[k] + 1, xs[k]), (ys[k], xs[k] + 1), (ys[k] + 1, xs[k] + 1)]
            for (yy, xx) in nb:
                if r[yy, xx]: st[yy, xx] = 5; break
        st[edge] = 0
        cv.put(st, 'metal', None, Z_EAR)
    return cv

# ---------------------------------------------------------------- the head accessories (slots acc, acc2, gem; the item's headacc colours)
LEFT = {'S': 1, 'N': -1}   # the wearer's left on the screen, front and back (facing W the left side faces the camera; facing E it is the far side)

def hair_top(G, x, grow=3):
    """the hair envelope's top row at column x (the skull grown by a hair's thickness)"""
    ys = np.nonzero(G.env(grow)[:, int(round(x))])[0]; return int(ys.min()) if len(ys) else G.top

def bow(G):
    """a hair bow on the wearer's LEFT, at the top of the head: two loops and a knot, two short tails"""
    cv = Canvas()
    if G.fac in LEFT:
        sd = LEFT[G.fac]; kx = G.cx + sd * 9.0; ky = hair_top(G, kx) + 2.0
        loops = ell_mask(kx - 3.2, ky - 0.6, 3.0, 2.4) | ell_mask(kx + 3.2, ky - 0.6, 3.0, 2.4)
        tails = poly_mask([(kx - 0.8, ky), (kx + 0.4, ky), (kx - 2.4, ky + 5.0), (kx - 3.6, ky + 4.6)]) | poly_mask([(kx - 0.4, ky), (kx + 0.8, ky), (kx + 3.2, ky + 4.4), (kx + 2.0, ky + 5.0)])
        cv.put(solid(loops | tails, base=3), 'acc', None, Z_HEAD)
        knot = ell_mask(kx, ky - 0.4, 1.6, 1.6); cv.put(solid(knot, base=3, outline=True, lit=4, shade=2), 'acc', None, Z_HEAD + 0.2)
        cv.put((loops & ~ndi.binary_erosion(loops, structure=K4, iterations=2) & ~ndi.binary_dilation(knot, structure=K8) & ndi.binary_erosion(loops, structure=K4)) & (PY > ky + 0.4), 'acc', 2, Z_HEAD + 0.1)
    else:   # side on: facing W the bow faces the camera, its loops one before the other over the head's top; facing E it is on the far side
        near = G.fac == 'W'; kx = G.cx - G.sg * 1.0; ky = hair_top(G, kx) + 1.0
        loops = ell_mask(kx - 1.6, ky - 1.0, 2.2, 2.4) | ell_mask(kx + 1.6, ky - 1.0, 2.2, 2.4)
        tails = poly_mask([(kx - 0.6, ky), (kx + 0.6, ky), (kx + 1.4 * -G.sg, ky + 4.6), (kx + 0.2 * -G.sg, ky + 4.8)])
        m = loops | tails
        if near: cv.put(solid(m, base=3), 'acc', None, Z_HEAD); cv.put(solid(ell_mask(kx, ky - 0.5, 1.4, 1.4), base=3), 'acc', None, Z_HEAD + 0.2)
        else:   # (the far side: what stands past the hair, only a piece of 4 px or more: a 1-2 px speck read as dirt)
            far = m & ~G.env(3)
            if far.sum() >= 4: cv.put(solid(far, base=2, lit=3, shade=1), 'acc', None, Z_FAR)
    return cv

def flower(G):
    """a flower over the wearer's LEFT ear: five petals round a light centre"""
    cv = Canvas()
    eb = None
    for (x0, x1, y0, y1), sd in near_ears(G):
        if (G.fac in LEFT and sd == LEFT[G.fac]) or (G.fac == 'W'): eb = (x0, x1, y0, y1)
    if eb is None:
        return cv
    # (round 2, the critic's 5.5: the petals did not read facing S) a bigger bloom, 9 px across, turned to the camera: five round petals, the
    # notch between each two cut into the outline and a deep line from it toward the middle, so each petal is its own lobe; each petal lit on
    # its top-left; a 2x2 pale heart (the highlight) ringed by the deep step
    fx = (eb[0] + eb[1] + 1) / 2.0 + (0 if G.side else LEFT.get(G.fac, 0) * 1.0); fy = eb[2] - 2.0
    if G.side: fx += -G.sg * 0.5
    pet = np.zeros((H, W), bool); RP, DP = 1.9, 2.7
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5; pet |= ell_mask(fx + DP * math.cos(a), fy + DP * math.sin(a), RP, RP)
    pet |= ell_mask(fx, fy, 2.2, 2.2)
    st = bone(pet)
    for k in range(5):   # the notches: a deep line from between two petals toward the heart
        a = -math.pi / 2 + (k + 0.5) * 2 * math.pi / 5
        nl = line((fx + 1.6 * math.cos(a), fy + 1.6 * math.sin(a)), (fx + 3.6 * math.cos(a), fy + 3.6 * math.sin(a))) & pet
        st[nl & (st > 0)] = 1
    hx, hy = int(round(fx - 0.5)), int(round(fy - 0.5)); hm = np.zeros((H, W), bool); hm[hy:hy + 2, hx:hx + 2] = True
    st[ndi.binary_dilation(hm, structure=K8) & pet & ~hm] = np.minimum(st[ndi.binary_dilation(hm, structure=K8) & pet & ~hm], 2)
    st[hm] = 5
    cv.put(st, 'acc', None, Z_HEAD)
    return cv

def arc_band(G, depth=3, inset=2, grow=3):
    """a band lying over the head (a headband, a crown's line): front and back the hair envelope's top contour from ear to ear, inset a
    few px and `depth` rows thick; side on from the top of the head down behind the ear"""
    env = G.env(grow); m = np.zeros((H, W), bool)
    if not G.side:
        y_ear = G.ey + 1.0
        for x in range(W):
            ys = np.nonzero(env[:, x])[0]
            if not len(ys) or ys.min() > y_ear: continue
            t = int(ys.min()) + inset; m[t:t + depth, x] = True
        m &= (PY < y_ear) & env
    else:
        eb = G.ear_box(); ex = (eb[0] + eb[1]) / 2.0 if eb else G.cx; xt = G.cx - G.sg * 1.5
        ln = line((xt, hair_top(G, xt) + inset), (ex - G.sg * 1.0, (eb[2] if eb else G.ey) - 1.0))
        m = ndi.binary_dilation(ln, structure=np.ones((1, depth), bool)) & env
    return m

HB_INSET = {'S': 2, 'N': 1}   # (round 2) rows the band lies under the skull's top: front on a little behind the hairline, from behind near the top
def skull_band(G, depth=3, inset=2):
    """(round 2) a band lying ON the head, following the skull: front and back the skull's own outline moved `inset` rows down at the crown
    (its sides stay the skull's sides), `depth` px thick, from the crown down to the ears' top; side on a meridian from the skull's top a
    little in front of the crown's middle down to the top of the ear, inside the skull. It never stands past the skull, so on every hair
    (1-7 px thick over the skull, 0 the buzz) it lies on the hair, and a hair's 1 px follow-through drop leaves no gap over it"""
    sk = G.head; eb = G.ear_box(); ytop = (eb[2] if eb else G.ey) + 0.5
    if not G.side:
        M = sk & sh(sk, 0, inset)
        m = M & ~ndi.binary_erosion(M, structure=K8, iterations=depth) & (PY < ytop)
    else:
        xt = G.cx + G.sg * 1.0; ex = ((eb[0] + eb[1]) / 2.0 - G.sg * 0.5) if eb else G.cx - G.sg * 3.0
        ln = line((xt, G.top + 1.0), (ex, ytop))
        m = ndi.binary_dilation(ln, structure=np.ones((1, depth), bool)) & ndi.binary_erosion(sk, structure=K4) & (PY < ytop)
    return m

def headband(G):
    """a cloth band over the crown from ear to ear, a little behind the hairline: (round 2, the critic's 5: a halo standing 1 px over her crown
    and past the head's sides) it lies on the skull's own outline, never past it: a lit top row (the light step), the base, its lower edge the
    outline where it lies on the hair"""
    cv = Canvas(); m = skull_band(G, depth=3, inset=HB_INSET.get(G.fac, 2))
    st = np.where(m, 3, -1).astype(np.int8)
    if not G.side:
        st[m & ~sh(m, 0, 1)] = 4; st[m & ~sh(m, 0, -1)] = 0   # (the lit top, the dark foot)
        st[m & ~sh(m, 1, 0) & (PX < G.cx) & (st == 3)] = 4; st[m & ~sh(m, -1, 0) & (PX > G.cx)] = 0   # (down the sides: the left edge lit, the right dark)
    else:
        st[m & ~sh(m, 1, 0)] = 4; st[m & ~sh(m, -1, 0)] = 0   # (its left edge lit, its right edge dark: one light from the top left)
        st[m & ~sh(m, 0, 1)] = 4
    cv.put(st, 'acc', None, Z_HEAD); return cv

def crown_line(G, drop=6.0):
    """a ring worn round the head over the hair (a crown): front and back a gentle arch across the hair `drop` rows under its top, from one
    side of the hair to the other; side on a near-level line from over the brow back to the back of the head, a little lower at the back"""
    env = G.env(2); m = np.zeros((H, W), bool); yt = hair_top(G, G.cx) + drop   # (batch 6 polish: on the hair, the skull grown 2 px, not 3)
    if not G.side:
        xs = np.nonzero(env[int(yt)])[0]
        if len(xs):
            hw = (xs.max() - xs.min()) / 2.0; cx = (xs.max() + xs.min()) / 2.0
            # (batch 6 polish: bands follow the skull) a ring seen a little from above dips toward its nearest part, the middle (round 1 arched up:
            # the far half of a ring seen from below)
            for x in range(xs.min(), xs.max() + 1): m[int(round(yt - 1.0 + 2.0 * (1 - ((x - cx) / max(1.0, hw)) ** 2))), x] = True
    else:
        xs = np.nonzero(env[int(yt)])[0]
        if len(xs):
            xf, xb = (xs.min(), xs.max()) if G.sg < 0 else (xs.max(), xs.min()); m = line((xf, yt), (xb, yt + 2.0))
    return m & env

def flowercrown(G):
    """a ring of small flowers round the head over the hair: petals (acc), leaves between them (acc2), light centres (gem)"""
    cv = Canvas(); line_ = crown_line(G)
    ys, xs = np.nonzero(line_)
    if not len(xs): return cv
    order = np.argsort(xs if not G.side else ys); pts = list(zip(xs[order], ys[order]))
    step = 5 if not G.side else 4; kk = 0
    for j in range(0, len(pts), step):
        x, y = pts[j]
        if kk % 2 == 0:
            pet = ell_mask(x - 1.2, y, 1.4, 1.4) | ell_mask(x + 1.2, y, 1.4, 1.4) | ell_mask(x, y - 1.2, 1.4, 1.4) | ell_mask(x, y + 1.0, 1.4, 1.2)
            cv.put(solid(pet, base=3), 'acc', None, Z_HEAD); c = np.zeros((H, W), bool); c[y, x] = True; cv.put(c, 'gem', 5, Z_HEAD + 0.1)
        else:
            lf = ell_mask(x, y, 2.0, 1.2); cv.put(solid(lf, base=3, outline=False, lit=4, shade=2), 'acc2', None, Z_HEAD - 0.1)
        kk += 1
    cv.put(line_, 'acc2', 2, Z_HEAD - 0.2)   # (the stems between them)
    return cv

# (round 2, the critic's 4, blocking: "insect antennae") deer antlers: each a bone beam 4 px wide at the burr tapering to 2 at the tip, lit along
# its top-left with a selective outline (the deep step where the light meets it, the outline under and right), a burr (a knobbly ring a step
# darker) where it meets the hair, and two tines rising off the beam's top and curving back. Front on and from behind the beams leave the
# skull's top sides and sweep OUT and up, so the tools raised over the crown pass between them 2+ px clear (CLEAR_TOOLS measures it: the axe's
# and the pick's heads lie over the crown from cx-12 to cx+13 at the wind-ups; facing S the rod's tip and facing N the rod's butt lie past
# cx+-25, so the antler lies between 16.5 and 22 px off the middle over the crown); side on they rise from the crown and sweep back, the far one behind it, three px further back. In (out, up) units from the burr's
# place: x = cx + side * out, y = skull top - up
ANT_BEAM = [(12.4, -3.2), (16.2, -1.4), (19.8, 2.6), (21.4, 8.0), (21.7, 13.4), (21.5, 18.6)]   # front on: the beam, out and up from the skull's top side
ANT_TINES = [[(19.4, 2.6), (17.9, 7.6), (18.0, 11.6)], [(21.4, 13.0), (19.6, 15.8), (18.8, 18.2)]]   # (above the burr's rows nothing nearer the middle than 16.5: the pick's bar, S2 and N2-3)
ANT_SIDE_BEAM = [(1.0, -1.6), (-0.4, 3.4), (-3.2, 7.8), (-6.6, 11.4), (-8.0, 15.2)]   # side on: (forward, up) from the crown's middle
ANT_SIDE_TINES = [[(-0.6, 3.0), (1.2, 7.6), (0.4, 10.6)], [(-3.4, 8.0), (-2.2, 12.4), (-3.2, 15.0)]]
def antlers(G):
    """two antlers rising from the top of the head (see ANT_BEAM)"""
    cv = Canvas(); top = G.top
    def antler(P, xy, z, dark=False):
        beam = taper([xy(*p) for p in P[0]], 2.4, 1.1)   # (the lock: every tine and point ends 2 px wide; 1 px ends read as a twig fork at 1x)
        tines = np.zeros((H, W), bool)
        for t in P[1]: tines |= taper([xy(*p) for p in t], 1.3, 1.05)
        m = beam | tines
        st = bone(m, lit=3 if dark else 4, base=2 if dark else 3, shade=1 if dark else 2)
        bx, by = xy(*P[0][0]); burr = ell_mask(bx, by - 0.4, 2.7, 1.8)
        for k in (-1.6, 0.0, 1.6): burr |= ell_mask(bx + k, by - 1.6, 0.7, 0.7)   # (its knobs along the top)
        sb = bone(burr, lit=3, base=2, shade=1)
        st[burr] = sb[burr]
        cv.put(st, 'acc', None, z)
    if not G.side:
        for sd in (-1, 1):   # (the lock: the two were exact mirrors) the wearer's LEFT antler's inner tine rises 1.5 px higher up its beam
            tn = ANT_TINES if sd != LEFT[G.fac] else [[(o, u + (1.5 if j else 0.0)) for j, (o, u) in enumerate(ANT_TINES[0])]] + ANT_TINES[1:]
            antler((ANT_BEAM, tn), lambda o, u, sd=sd: (G.cx + sd * o, top - u), Z_HEAD)
    else:
        f = lambda o, u, back=0.0: (G.cx + G.sg * (o - back), top - u)
        antler((ANT_SIDE_BEAM, ANT_SIDE_TINES), lambda o, u: (f(o, u, 1.0)[0], f(o, u)[1] - 2.0), Z_FAR, dark=True); cv.clear(G.env(2) & (cv.z <= Z_FAR))   # (the far one: only what stands past the hair)
        antler((ANT_SIDE_BEAM, ANT_SIDE_TINES), f, Z_HEAD)
    return cv

def face_plate(G, y0, back=None):
    """(round 2) the plate a mask lays over the face: front on the head from row y0 down, one px inside the head's outline at the sides (the
    outline stays the head's), its top following the brow; side on from the face's front edge back to `back` px in front of the ear"""
    m = G.head & (PY >= y0) & ndi.binary_erosion(G.head, structure=K4)
    if G.side:
        eb = G.ear_box(); ex0 = (eb[0] if G.sg < 0 else eb[1]) if eb else G.cx
        lim = ex0 + G.sg * (back if back is not None else 1.0)
        m &= (PX * G.sg >= lim * G.sg)
        # its back edge an arc (the cheek's curve: furthest back at the cheekbone, coming forward to the temple and the chin), so it reads as a
        # mask wrapped round the face's side, never a box on it
        fx = G.front(G.ey); ry = max(6.0, (G.bot - y0) / 2.0 + 1.0)
        m &= ell_mask(fx, y0 + ry - 0.5, abs(fx - lim) + 0.6, ry + 1.5)
    return m

def rim_steps(m, skin_side, base=3, lit=4, shade=2, rim=0):
    """a plate's steps: lit top-left, shaded bottom-right, and its edge where it meets the face (skin_side: the pixels outside it that are
    face) in the outline step: by moonlight a pale or mid plate sits on the skin's value, and this dark rim parts them (the night rule)"""
    st = solid(m, base=base, outline=False, lit=lit, shade=shade)
    edge = m & ndi.binary_dilation(skin_side & ~m, structure=K4)
    st[edge] = rim
    return st

def plaguemask(G):
    """a leather plague mask: the face's plate from the brows to the chin, round glass eyepieces over the eyes (gem, rimmed in acc2), a beak over
    the nose and mouth, a strap round the head (acc2). (round 2, the critic's 5.5: side on the beak was an 8 px stub where it should be longest,
    front on it ran past the chin; night 0.069 side on) Side on the beak is the longest thing on the head: 12 px from the face, curving down to
    its point, lit along its ridge, two nostril slits; front on it points at the camera, so it foreshortens to a short cone ending above the
    chin, its tip lit (nearest the light and the eye) with a cast shadow under it. The plate's edge against the face is the outline step"""
    cv = Canvas()
    if G.fac == 'S':
        (lx, ly), (rx_, ry_) = G.eyes; cx = (lx + rx_) / 2.0; ey = (ly + ry_) / 2.0
        plate = face_plate(G, ey - 5.0)
        st = rim_steps(plate, G.head)
        st[plate & ~sh(plate, 0, 1)] = 0   # (its top edge across the brow: the outline)
        cv.put(st, 'acc', None, Z_FACE)
        for ex, eyy in G.eyes:
            cv.put(ring(ex, eyy, 3.6, 3.4), 'acc2', 1, Z_FACE + 0.1)
            gl = ell_mask(ex, eyy, 2.6, 2.4); st = np.where(gl, 2, -1).astype(np.int8); st[gl & (PY < eyy) & (PX < ex)] = 4
            st[int(eyy - 1), int(ex - 1)] = 5; cv.put(st, 'gem', None, Z_FACE + 0.1)
        tip = G.mouth[1] + 1.5 if G.mouth else ey + 11.0
        beak = poly_mask([(cx - 4.0, ey + 1.2), (cx + 4.0, ey + 1.2), (cx + 2.2, tip - 2.0), (cx + 0.8, tip), (cx - 0.8, tip), (cx - 2.2, tip - 2.0)])
        st = bone(beak); st[(st >= 3) & (PX > cx + 0.6)] = 2; st[(st >= 2) & (PX < cx - 1.4) & (PY < tip - 2.5)] = 4
        st[beak & (PY > tip - 2.2) & (PX < cx + 0.6) & (st > 1)] = 4   # (the tip, nearest the camera, lit)
        for k in (-1, 1): st[int(round(ey + 3.0)), int(round(cx + k * 1.4 - 0.5))] = 1   # (the nostril slits)
        cv.put(st, 'acc', None, Z_FACE + 0.3)
        shd = sh(beak, 1, 2) & ~beak & plate; cv.put(shd & (PY > ey + 3.0), 'acc', 1, Z_FACE + 0.2)   # (its cast shadow on the plate, down and right)
        y5 = ey - 5.0; cv.put(hline(G.span(y5)[0], G.span(y5)[1], y5 - 1.0) | hline(G.span(y5 - 1)[0], G.span(y5 - 1)[1], y5 - 2.0), 'acc2', 2, Z_FACE + 0.05)
    elif G.side:
        (ex, ey) = G.eyes[0]; sg = G.sg; fx = G.front(ey)
        plate = face_plate(G, ey - 5.0, back=1.5)
        st = rim_steps(plate, G.head); st[plate & ~sh(plate, 0, 1)] = 0
        cv.put(st, 'acc', None, Z_FACE)
        cv.put(ring(ex - sg * 0.6, ey, 2.4, 3.2), 'acc2', 1, Z_FACE + 0.1)
        gl = ell_mask(ex - sg * 0.6, ey, 1.4, 2.2); stg = np.where(gl, 3, -1).astype(np.int8); stg[gl & (PY < ey - 0.5)] = 4; cv.put(stg, 'gem', None, Z_FACE + 0.1)
        bfx = G.front(ey + 2.0)
        # (the coordinator's ruling and the critic's lock fix) the beak turns with the head: tilted by the head's pitch about its root (a bowed
        # head points it down, a lifted one up). In the reach (side on) it is the full 12 px beak tilted a further G.beak_tilt down, ONE angle
        # for the whole clip from its first frame (STANDARD 7: a shape changes only on a clip's first frame), the least that keeps every px off
        # the cell's edge columns at the kneel (`beak_tilt`); never cropped by the cell's edge
        a = math.radians(getattr(G, 'pitch', 0.0) + getattr(G, 'beak_tilt', 0.0)); kk = 1.0; r0 = (-1.0, 4.6)
        def P(f, v):   # (forward f, down v) from the eye row, scaled about the root by kk, then turned forward-to-down by the pitch
            u, w = r0[0] + (f - r0[0]) * kk, r0[1] + (v - r0[1]) * kk; du, dv = u - r0[0], w - r0[1]
            u2, w2 = r0[0] + du * math.cos(a) - dv * math.sin(a), r0[1] + du * math.sin(a) + dv * math.cos(a)
            return (bfx + sg * u2, ey + w2)
        beak = taper([P(-1.0, 4.6), P(3.0, 4.8), P(7.0, 5.8), P(10.0, 7.6), P(12.0, 10.0)], 3.4, 0.7)
        beak &= ~(PY < ey + 1.0)
        st = bone(beak)
        st[beak & ~sh(beak, 0, 1)] = 1; st[sh(beak & ~sh(beak, 0, 1), 0, 1) & beak & (st >= 2)] = 4   # (the ridge's lit row under its top edge)
        for k in (2.0, 3.4):   # (the nostril slits)
            q = P(k, 5.6); st[int(round(q[1])), int(round(q[0]))] = 1 if beak[int(round(q[1])), int(round(q[0]))] else st[int(round(q[1])), int(round(q[0]))]
        cv.put(st, 'acc', None, Z_FACE + 0.3)
        cv.put(line((ex - sg * 3.0, ey - 5.0), (G.back(ey - 3.0), ey - 3.0)) | line((ex - sg * 3.0, ey - 4.0), (G.back(ey - 2.0), ey - 2.0)), 'acc2', 2, Z_FACE + 0.05)
    else:
        y = G.ey - 3.0; env = G.env(3); xs = np.nonzero(env[int(y)])[0]
        if len(xs): cv.put(hline(xs.min(), xs.max(), y) | hline(xs.min(), xs.max(), y + 1), 'acc2', 2, Z_FACE)
    return cv

def porcelain(G):
    """a porcelain mask over the face: a pale plate from the brows to the chin with almond eye holes (the eyes show), painted lips and a tear
    under the wearer's left eye (acc2); from behind the ribbon. (round 2, the critic's 5: it read as pale skin at 1x, night 0.027; side on a
    strip at the front) A cooler white plate with a dark rim (the outline step) wherever it meets the face, the eye holes shadowed (a deep
    ring, its upper lid a row thicker: the plate stands off the face); side on it WRAPS the face's side, from the profile back across the cheek
    to just before the ear, its back edge the rim, the ribbon from there round the head"""
    cv = Canvas()
    if G.fac == 'S':
        (lx, ly), (rx_, ry_) = G.eyes; cx = (lx + rx_) / 2.0; ey = (ly + ry_) / 2.0
        plate = face_plate(G, ey - 6.0)
        holes = np.zeros((H, W), bool)
        for ex, eyy in G.eyes: holes |= ell_mask(ex, eyy, 3.4, 2.4)
        plate &= ~holes
        st = rim_steps(plate, G.head | holes); st[plate & ~sh(plate, 0, 1)] = 0
        lid = plate & ndi.binary_dilation(holes, structure=K4) & ~(st == 0)
        st[lid] = 1; st[plate & sh(holes & ~sh(holes, 0, 1), 0, -1) & ~holes] = 1   # (the shadowed rims; the upper lid a row thicker)
        cv.put(st, 'acc', None, Z_FACE)
        mo = G.mouth or (cx, ey + 10.0); lips = hline(mo[0] - 1.5, mo[0] + 1.5, mo[1]) | hline(mo[0] - 0.5, mo[0] + 0.5, mo[1] + 1)
        cv.put(lips, 'acc2', 3, Z_FACE + 0.1)
        tx, ty = G.eyes[1]; tear = np.zeros((H, W), bool); tear[int(ty + 3), int(tx)] = tear[int(ty + 4), int(tx)] = True
        cv.put(tear, 'acc2', 3, Z_FACE + 0.1)
    elif G.side:
        (ex, ey) = G.eyes[0]; sg = G.sg
        plate = face_plate(G, ey - 6.0, back=1.0)
        hole = ell_mask(ex, ey, 1.8, 2.3); plate &= ~hole
        st = rim_steps(plate, G.head | hole); st[plate & ~sh(plate, 0, 1)] = 0
        st[plate & ndi.binary_dilation(hole, structure=K4) & (st != 0)] = 1
        cv.put(st, 'acc', None, Z_FACE)
        if G.mouth: cv.put(hline(G.mouth[0] - sg * 0.5, G.mouth[0] + sg * 1.0, G.mouth[1]) & plate, 'acc2', 3, Z_FACE + 0.1)
        eb = G.ear_box(); bx = ((eb[0] if sg < 0 else eb[1]) + sg * 1.0) if eb else G.cx   # (the plate's back edge, in front of the ear)
        cv.put(line((bx, ey - 3.0), (G.back(ey - 2.0), ey - 2.0)), 'acc2', 2, Z_FACE)
    else:
        y = G.ey - 2.0; env = G.env(3); xs = np.nonzero(env[int(y)])[0]
        if len(xs): cv.put(hline(xs.min(), xs.max(), y), 'acc2', 2, Z_FACE); cv.put(ell_mask(G.cx, y + 0.5, 1.6, 1.4), 'acc2', 3, Z_FACE + 0.1)
    return cv

def clothmask(G):
    """a cloth mask over the nose and mouth, from under the eyes to under the chin, two soft folds, loops to the ears"""
    cv = Canvas()
    if G.fac == 'S':
        (lx, ly), (rx_, ry_) = G.eyes; ey = (ly + ry_) / 2.0
        m = G.head & (PY >= ey + 4.0) & (PY < G.bot + 1.0); m = ndi.binary_erosion(m, structure=K4) | (m & (PY >= ey + 5.0) & ndi.binary_erosion(G.head, structure=K4))
        st = solid(m, base=3, outline=False, lit=4, shade=2)
        for k in (2.6, 5.2): st[m & (np.abs(PY - (ey + 4.0 + k)) < 0.5) & ndi.binary_erosion(m, structure=K4, iterations=2)] = 2   # (two soft folds)
        cv.put(st, 'acc', None, Z_FACE)
        for sd, (ex, eyy) in ((-1, G.eyes[0]), (1, G.eyes[1])):
            l, r = G.span(ey + 4.5); cv.put(hline(l, l + 1, ey + 4.0) if sd < 0 else hline(r - 1, r, ey + 4.0), 'acc', 2, Z_FACE)
    elif G.side:
        (ex, ey) = G.eyes[0]; sg = G.sg
        m = G.head & (PY >= ey + 4.0) & (PY < G.bot + 1.0) & (PX * sg > (ex - sg * 3.0) * sg)
        cv.put(solid(m, base=3, outline=False, lit=4, shade=2), 'acc', None, Z_FACE)
        eb = G.ear_box()
        if eb: cv.put(line((ex - sg * 3.0, ey + 4.5), ((eb[0] + eb[1]) / 2.0, eb[3] - 1.0)), 'acc', 2, Z_FACE)
    return cv

# the pieces: id -> (layer name, its slots (the keys it is drawn in), draw(Geo) -> Canvas, face-locked)
PIECES = {}
for k_, sl_ in (('round', ('frame', 'lens')), ('square', ('frame', 'lens')), ('shades', ('frame', 'lens')), ('monocle', ('metal', 'lens')),
                ('cateye', ('frame', 'lens')), ('owl', ('frame', 'lens')), ('goggles', ('frame', 'lens')), ('welding', ('frame', 'metal')),
                ('eyepatch', ('frame',)), ('thickframe', ('frame', 'lens')), ('mirror', ('frame', 'lens')), ('blindfold', ('frame',))):
    PIECES[k_] = dict(layer='glasses', slots=sl_, draw=glasses(k_), face=True)
GLASSES = list(PIECES)
for k_, sl_, fn_, face_ in (('earrings', ('acc',), earrings, False), ('hoops', ('metal',), hoops, False), ('bow', ('acc',), bow, False),
                            ('flower', ('acc',), flower, False), ('headband', ('acc',), headband, False), ('flowercrown', ('acc', 'acc2', 'gem'), flowercrown, False),
                            ('antlers', ('acc',), antlers, False), ('plaguemask', ('acc', 'acc2', 'gem'), plaguemask, True),
                            ('porcelain', ('acc', 'acc2'), porcelain, True), ('clothmask', ('acc',), clothmask, True)):
    PIECES[k_] = dict(layer='acc', slots=sl_, draw=(lambda fn: (lambda G: fn(G)))(fn_), face=face_)
HEAD_ACC = [k for k in PIECES if k not in GLASSES]

# ---------------------------------------------------------------- the sprite, the paste, the layers
_SPR = {}
def sprite(pid, body, F0, beak=0.0):
    k = (pid, body, F0.fac, F0.pitch) + ((beak,) if beak else ())
    if k in _SPR: return _SPR[k]
    F = S.build(body, F0.fac, F0.frame, 'base_' + body, None); G = Geo(F); G.pitch = float(F0.pitch); G.beak_tilt = beak
    cv = PIECES[pid]['draw'](G)
    out = dict(rgba=cv.rgba, z=np.where(cv.rgba[..., 3] > 0, cv.z, -1e9).astype(np.float32), kind=np.where(cv.rgba[..., 3] > 0, 0, -1).astype(np.int8),
               off=HV.off(F, lag=False))
    _SPR[k] = out
    return out

def paste(pid, sp, F, near_only=True):
    """the sprite on frame F at the head's offset (and, worn on the face facing S, the face's own shift), cut where a part with a higher
    depth is in front (a hand at the face); the tool is the game's own layer over it.
    (round 1's 8 anchor FAILs) hair2v.paste's clean-up ("where the frame cut it, no hair pixel is left alone") walks EVERY pixel of the
    sprite once any pixel is cut: on a painted piece it recoloured the glints and the single steps of diagonal edges 3-19 px from the hand
    (the masks at the hurt's covered face and the axe's wind-up, the monocle's glint at hurt E2), so the piece changed for that frame
    alone (a flicker), and the anchor check read it as the piece off its eye anchor. The anchor was right (the head's offset plus the
    face's shift equals pl2.json's eye delta in every frame). Here the clean-up runs only on the pixels beside the cut, where a hand can
    leave a sliver"""
    if PIECES[pid]['face'] and F.fac == 'S':
        fx, fy = HV.face_shift(F); sp = dict(sp, off=(sp['off'][0] - fx, sp['off'][1] - fy))
    out = HV.paste(sp, F, F.zk, None, cut=False)   # (moved, nothing cut: hair2v's clean-up does not run)
    (x, y), (x0, y0) = HV.off(F, lag=False), sp['off']; dx, dy = int(x - x0), int(y - y0)
    ys, xs = np.nonzero(sp['rgba'][..., 3]); y2, x2 = ys + dy, xs + dx
    ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W); ys, xs, y2, x2 = ys[ok], xs[ok], y2[ok], x2[ok]
    cutm = np.zeros((H, W), bool); cutm[y2, x2] = sp['z'][ys, xs] <= F.zk[0][y2, x2]   # (every painted pixel is kind 0: hair2v's rule, sz > fz)
    if not cutm.any(): return out
    out[cutm] = 0
    near = ndi.binary_dilation(cutm, structure=K8) & (out[..., 3] > 0) & ~cutm
    if not near_only: near = (out[..., 3] > 0) & ~cutm   # (the can-fail: hair2v's old clean-up over the whole sprite once anything is cut)
    k = out[..., 0].astype(int) << 16 | out[..., 1].astype(int) << 8 | out[..., 2]
    for yy, xx in zip(*np.nonzero(near)):   # (a lone pixel the cut left: its neighbours' colour where 2+ agree, else gone, as hair2v does)
        nb = [(yy + j, xx + i) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and 0 <= yy + j < H and 0 <= xx + i < W and out[yy + j, xx + i, 3]]
        if any(k[q] == k[yy, xx] for q in nb): continue
        hn = [k[q] for q in nb]
        if len(hn) >= 2:
            kk = max(set(hn), key=hn.count)
            if hn.count(kk) >= 2: out[yy, xx, :3] = ((kk >> 16) & 255, (kk >> 8) & 255, kk & 255); continue
        out[yy, xx] = 0
    return out

def paste_old(pid, sp, F):
    """(the can-fail's reference) the piece pasted the old way: hair2v's own paste with its whole-sprite clean-up (clean='whole'; its default is
    now the clean-up beside the cut, hats commit 1d85a1dd), cut by depth as acc2.paste cuts"""
    if PIECES[pid]['face'] and F.fac == 'S':
        fx, fy = HV.face_shift(F); sp = dict(sp, off=(sp['off'][0] - fx, sp['off'][1] - fy))
    return HV.paste(sp, F, F.zk, None, cut=True, clean='whole')

BEAK_PIECES = ('plaguemask',)   # (the coordinator's ruling) the pieces that reach far past the face side on
BEAK_TILTS = list(range(0, 82, 2))   # the reach's extra tilts tried, degrees down, least first
_BK = {}
def beak_tilt(pid, body):
    """(the critic's lock fix, amending the easing) the one extra tilt of the beak for the WHOLE reach clip side on, from its first frame: the
    least (by 2 degrees) that keeps every px off the cell's two edge columns in every reach frame, W and E. -> degrees"""
    key = (pid, body)
    if key in _BK: return _BK[key]
    ref = HV.pitch_ref(body); fr = HV.frames(body); got = BEAK_TILTS[-1]
    for t in BEAK_TILTS:
        ok = True
        for fac in ('W', 'E'):
            for i in range(pl2x.CLIPS['reach']['n']):
                F = fr[('reach', fac, i)]; a = paste(pid, sprite(pid, body, ref[(fac, F.pitch)], t), F)[:FH, :, 3] > 0
                if a[:, 0].any() or a[:, -1].any(): ok = False; break
            if not ok: break
        if ok: got = t; break
    _BK[key] = got
    return got

def beak_of(pid, body, c, fac, i):
    return beak_tilt(pid, body) if (pid in BEAK_PIECES and c == 'reach' and fac in ('W', 'E')) else 0.0

def layers(pid, body):
    """{(clip, facing, i): layer (FH x W)} for every frame"""
    setup(); ref = HV.pitch_ref(body); out = {}
    for (c, fac, i), F in HV.frames(body).items():
        sp = sprite(pid, body, ref[(fac, F.pitch)], beak_of(pid, body, c, fac, i)); out[(c, fac, i)] = paste(pid, sp, F)[:FH].copy()
    return out

def pkl(pid, body): return os.path.join(RUN, 'cache', f'a_{pid}_{body}.pkl')
def run(pids):
    os.makedirs(os.path.join(RUN, 'cache'), exist_ok=True)
    for b in ('f', 'm'):
        for pid in pids:
            pickle.dump(layers(pid, b), open(pkl(pid, b), 'wb')); print('cut', pid, b, flush=True)
_LD = {}
def layer_of(pid, body, c, fac, i):
    k = (pid, body)
    if k not in _LD: _LD[k] = pickle.load(open(pkl(pid, body), 'rb'))
    return _LD[k][(c, fac, i)]

def sheet_name(pid, g, body): return f'pl2_{PIECES[pid]["layer"]}_{pid}' + ('' if g == 'move' else '_' + g) + f'_{body}.png'
def write_layers(pids, out=None):
    out = out or os.path.join(RUN, 'layers'); os.makedirs(out, exist_ok=True)
    for pid in pids:
        for b in ('f', 'm'):
            for g, clips in pl2x.GROUPS.items():
                w, h = pl2x.group_size(g); shh = Image.new('RGBA', (w, h), (0, 0, 0, 0))
                for c in clips:
                    cl = pl2x.CLIPS[c]
                    for k, fac in enumerate(FACINGS):
                        for i in range(cl['n']): shh.alpha_composite(Image.fromarray(layer_of(pid, b, c, fac, i)), (i * W, (cl['row'] + k) * FH))
                shh.save(os.path.join(out, sheet_name(pid, g, b)), optimize=True)
    return out

# ---------------------------------------------------------------- first picks (the wardrobe's own defs; the legacy four take today's fixed colours)
DEF = {'round': {'frame': '#403a46', 'lens': '#c4d4e0'}, 'square': {'frame': '#403a46', 'lens': '#c4d4e0'}, 'shades': {'frame': '#221e26', 'lens': '#141016'},
       'monocle': {'metal': '#d6b052', 'lens': '#c8d6e2'}, 'cateye': {'frame': '#2a2228', 'lens': '#8a9aa4'}, 'owl': {'frame': '#3a2a24', 'lens': '#8a9aa4'},
       'goggles': {'frame': '#5a4a3a', 'lens': '#8ab0c0'}, 'welding': {'frame': '#3a3a40', 'metal': '#7a7a80'}, 'eyepatch': {'frame': '#1e1a1c'},
       'thickframe': {'frame': '#1e1c22', 'lens': '#8a9aa4'}, 'mirror': {'frame': '#26262a', 'lens': '#5a5e66'}, 'blindfold': {'frame': '#3a3438'},
       'earrings': {'acc': '#e6be46'}, 'hoops': {'metal': '#c8a84a'}, 'bow': {'acc': '#c83a5a'}, 'flower': {'acc': '#e86a8a'}, 'headband': {'acc': '#3a5a8a'},
       'flowercrown': {'acc': '#e07a90', 'acc2': '#4a7a3a', 'gem': '#f0d060'}, 'antlers': {'acc': '#c8b89a'},
       'plaguemask': {'acc': '#a87e54', 'acc2': '#2a2018', 'gem': '#8ab0b0'}, 'porcelain': {'acc': '#d6dad8', 'acc2': '#7a2a32'}, 'clothmask': {'acc': '#5e6e7e'}}

def recolour(a, cols):
    """a layer in its first picks, as the game maps each slot's keys step for step onto the colour's v2 ramp"""
    out = a.copy()
    for slot, hx_ in cols.items():
        base = HI.ramp2(pl2x.SLOT[slot], HI.kind2(slot)); to = HI.ramp2(X2.hx(hx_), 'cloth')
        for f, t in zip(base, to):
            m = (a[..., 0] == f[0]) & (a[..., 1] == f[1]) & (a[..., 2] == f[2]) & (a[..., 3] > 0); out[m, :3] = t
    return out

# ---------------------------------------------------------------- the checks (batch 6)
_PTS = []
def points():
    if not _PTS:
        import json; _PTS.append(json.load(open(os.path.join(pl2x.HD, 'pl2.json')))['points'])
    return _PTS[0]

def check_anchor(pid, body):
    """every frame's layer against its reference sprite moved by the frame's own anchor shift: for a piece worn on the face (the glasses,
    the masks) by pl2.json's eye line (face.eye) from the reference frame's, side on and front on (from behind the head's offset); for the
    rest by the head's whole-pixel offset. Counted where the frame cuts nothing (no part in front within 1 px). Returns (frames compared, the
    frames with a pixel off, the worst)"""
    ref = HV.pitch_ref(body); fr = HV.frames(body); P = points()[body]; n = 0; bad = []
    for (c, fac, i), F in fr.items():
        F0 = ref[(fac, F.pitch)]; sp = sprite(pid, body, F0, beak_of(pid, body, c, fac, i)); L = layer_of(pid, body, c, fac, i)
        c0, i0 = F0.frame
        if PIECES[pid]['face'] and fac != 'N':
            e1 = P[c][fac][i]['face']['eye']; e0 = P[c0][fac][i0]['face']['eye']
            dx, dy = int(round(e1[0] - e0[0])), int(round(e1[1] - e0[1]))
        else:
            (x, y), (x0, y0) = HV.off(F, lag=False), sp['off']; dx, dy = int(x - x0), int(y - y0)
        exp = np.zeros((H, W, 4), np.uint8); ys, xs = np.nonzero(sp['rgba'][..., 3]); y2, x2 = ys + dy, xs + dx
        ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W); exp[y2[ok], x2[ok]] = sp['rgba'][ys[ok], xs[ok]]; exp = exp[:FH]
        zf = F.zk[0][:FH]; zs = np.full((FH, W), -1e9, np.float32); zs[y2[ok & (y2 < FH)], x2[ok & (y2 < FH)]] = sp['z'][ys[ok & (y2 < FH)], xs[ok & (y2 < FH)]]
        clear = ~ndi.binary_dilation(zf > np.where(zs > -1e8, zs, 1e9) - 1e-3, structure=K8, iterations=2)
        d = int(((exp != L).any(-1) & clear).sum()); n += 1
        if d: bad.append((f'{c} {fac}{i}', d))
    return n, bad

def check_inframe(pid, body):
    """nothing on the frame's outer columns or rows"""
    bad = []
    for (c, fac, i), F in HV.frames(body).items():
        a = layer_of(pid, body, c, fac, i)[..., 3] > 0
        if a[:, 0].any() or a[:, -1].any() or a[0].any(): bad.append(f'{c} {fac}{i}')
    return bad

def check_speckle(pid, body, frames=(('idle', 0), ('walk', 2), ('axe', 2), ('sit', 0), ('hurt', 2))):
    """a pixel of the layer with no same-colour 8-neighbour that is not a glint (the highlight step): count, and the frames"""
    hi = {key(sl, 5) for sl in PIECES[pid]['slots']}; bad = []; tot = 0
    for c, i in frames:
        for fac in FACINGS:
            L = layer_of(pid, body, c, fac, i); a = L[..., 3] > 0; k = L[..., 0].astype(int) << 16 | L[..., 1].astype(int) << 8 | L[..., 2]
            lone = np.zeros_like(a)
            for y, x in zip(*np.nonzero(a)):
                if tuple(int(v) for v in L[y, x, :3]) in hi: continue
                nb = k[max(0, y - 1):y + 2, max(0, x - 1):x + 2]; am = a[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
                if int(((nb == k[y, x]) & am).sum()) <= 1: lone[y, x] = True
            if lone.any(): tot += int(lone.sum()); bad.append(f'{c} {fac}{i} {int(lone.sum())}')
    return tot, bad

SIDE = {'monocle': 'R', 'eyepatch': 'L', 'bow': 'L', 'flower': 'L'}   # the wearer's side an asymmetric piece is on
def check_turn(pid, body):
    """an asymmetric piece on its own side in every facing (STANDARD 7): front on its middle on the wearer's side of the head (the wearer's
    right is the screen's left facing S, the right facing N); side on its main part shown only where that side faces the camera (the left
    facing W, the right facing E). Returns [(facing, what, ok)]"""
    sd = SIDE[pid]; out = []
    for fac in FACINGS:
        F = HV.frames(body)[('idle', fac, 0)]; L = layer_of(pid, body, 'idle', fac, 0); a = L[..., 3] > 0; n = int(a.sum())
        cx = 48.0 + (F.hox if not F.mir else -F.hox)
        if fac == 'N' and pid in ('monocle', 'eyepatch'): out.append((fac, f'{n} px (a face piece: the back of the head shows its strap or nothing)', True)); continue
        if fac in ('S', 'N'):
            want = (-1 if sd == 'R' else 1) * (1 if fac == 'S' else -1)
            m = float(np.nonzero(a)[1].mean() + 0.5) if n else cx
            out.append((fac, f'middle {m - cx:+.1f} px from the head\'s middle, want {"+" if want > 0 else "-"}', n > 0 and (m - cx) * want > 2))
        else:
            near = (fac == 'W') == (sd == 'L'); other = 'E' if fac == 'W' else 'W'
            n2 = int((layer_of(pid, body, 'idle', other, 0)[..., 3] > 0).sum())
            out.append((fac, f'{n} px ({"near" if near else "far"} side; {other} {n2})', (n >= max(6, 2 * n2)) if near else (n2 >= max(6, 2 * n))))
    return out

def night_read(pid, body, frames=(('idle', 0), ('walk', 2))):
    """on the night plate, the piece's pixels against the skin's within 3 px of it (medians): a reading, the outline left out"""
    import clothes2 as C
    out = []
    for c, i in frames:
        for fac in FACINGS:
            L = recolour(layer_of(pid, body, c, fac, i), DEF[pid]); A = C.base_of(body, c, fac, i)['A'][:FH]; a = C.comp(A, L)
            nl = C.lum(C.night(a)); pm = (L[..., 3] > 0) & ~C.in_set(L, {key(sl, 0) for sl in PIECES[pid]['slots']})
            sk = C.in_set(A, C.keys_of(*C.SKIN_SLOTS)) & ~(L[..., 3] > 0) & ~C.in_set(A, C.outline_keys(C.SKIN_SLOTS))
            g = pm & ndi.binary_dilation(sk, K8, iterations=3); r = sk & ndi.binary_dilation(pm, K8, iterations=3)
            if g.sum() >= 6 and r.sum() >= 6: out.append((f'{c} {fac}{i}', abs(float(np.median(nl[g])) - float(np.median(nl[r])))))
    return out

NIGHT_SMALL = ('earrings', 'hoops', 'monocle')   # (the coordinator, batch 6 verdict) small metal pieces: never a trim's NOTE; a dark edge or a glint parts them
NIGHT_FRAMES = (('idle', 0), ('walk', 2), ('axe', 2), ('sit', 0))
def night_head(pid, body, cols=None):
    """(batch 6 verdict: night-skin is a FAIL for head pieces) per frame, on the night plate: the piece's fill within 3 px of the skin against that
    skin (medians, the outline left out), and the share of its contact with the skin (its pixels 4-beside a skin pixel, the outline counted) that
    has a parting pixel within 1 px: a pixel of the piece 0.08+ from both the skin's and the fill's medians (a dark edge, a lit glint).
    A frame passes at 0.08 apart or with that edge along 60%+. Returns [(frame, gap, share)] for the frames where it touches the skin"""
    import clothes2 as C
    out = []; K = np.ones((3, 3), bool); K4_ = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    for c, i in NIGHT_FRAMES:
        for fac in FACINGS:
            L = recolour(layer_of(pid, body, c, fac, i), cols or DEF[pid]); A = C.base_of(body, c, fac, i)['A'][:FH]; a = C.comp(A, L)
            nl = C.lum(C.night(a)); pa = L[..., 3] > 0; pm = pa & ~C.in_set(layer_of(pid, body, c, fac, i), {key(sl, 0) for sl in PIECES[pid]['slots']})
            sk = C.in_set(A, C.keys_of(*C.SKIN_SLOTS)) & ~pa & ~C.in_set(A, C.outline_keys(C.SKIN_SLOTS))
            g = pm & ndi.binary_dilation(sk, K, iterations=3); r = sk & ndi.binary_dilation(pm, K, iterations=3)
            if g.sum() < 6 or r.sum() < 6: continue
            fm, sm = float(np.median(nl[g])), float(np.median(nl[r])); gap = abs(fm - sm)
            contact = pa & ndi.binary_dilation(sk, K4_); edge = pa & (np.abs(nl - sm) >= 0.08) & (np.abs(nl - fm) >= 0.08)
            share = float((contact & ndi.binary_dilation(edge, K)).sum() / max(1, contact.sum()))
            out.append((f'{c} {fac}{i}', gap, share))
    return out

def is_trim(pid):
    """no 3x3 block of the piece's fill (its non-outline keys) in any idle facing, either body: a trim under the band rule"""
    import clothes2 as C
    fills = {key(sl, k) for sl in PIECES[pid]['slots'] for k in range(1, 6)}
    for b in ('f', 'm'):
        for fac in FACINGS:
            if ndi.binary_erosion(C.in_set(layer_of(pid, b, 'idle', fac, 0), fills), structure=np.ones((3, 3), bool)).any(): return False
    return True

CLEAR_PIECES = ('antlers',)   # (round 2) the pieces that stand off the head where a raised tool passes
CLEAR_GAP = 2
def check_clear(pid, body, layer=None):
    """(round 2, the antlers: "2 px clear of the axe wind-up") every tool clip, frame and facing: the piece's pixels against the tool's opaque
    pixels (its back and front parts as the game stacks them; the smear is translucent and left out), the empty pixels between them (the
    chessboard distance less 1). Returns (frames, [(frame, gap)] under CLEAR_GAP)"""
    import clothes2 as C
    n = 0; bad = []
    for c in pl2x.GROUPS:
        if c == 'move': continue
        for cl in pl2x.GROUPS[c]:
            for fac in FACINGS:
                for i in range(pl2x.CLIPS[cl]['n']):
                    L = (layer or layer_of)(pid, body, cl, fac, i); a = L[..., 3] > 0
                    if not a.any(): continue
                    rb = C.base_of(body, cl, fac, i); t = np.zeros((FH, W), bool)
                    for part in ('back', 'front'):
                        p = np.asarray(rb[part]); t |= p[:FH, pl2x.TOX:pl2x.TOX + W, 3] == 255
                    n += 1
                    if not t.any(): continue
                    d = ndi.distance_transform_cdt(~t, metric='chessboard')
                    g = int(d[a].min()) - 1
                    if g < CLEAR_GAP: bad.append((f'{cl} {fac}{i}', g))
    return n, bad

ON_HAIR = ('headband',)   # (round 2) the pieces that lie ON the hair
def check_on_hair(pid, body):
    """(round 2, the headband: "a halo") the piece's pixels standing past the figure (no base and no hair pixel under them), over every installed
    hair style, idle S W N E and the scare (hurt S2, where the hair's follow-through drops it a pixel). Returns (styles, [(style, frame, px)])"""
    import glob
    base = np.array(Image.open(os.path.join(pl2x.HD, f'pl2_base_{body}.png')).convert('RGBA'))[..., 3] > 0
    styles = sorted(os.path.basename(f)[9:-6] for f in glob.glob(os.path.join(pl2x.HD, f'pl2_hair_*_{body}.png')))
    styles = [s for s in styles if '_' not in s]   # (the move group's sheets)
    frames = [('idle', f, 0) for f in FACINGS] + [('hurt', 'S', 2)]
    bad = []
    for s in styles:
        hair = np.array(Image.open(os.path.join(pl2x.HD, f'pl2_hair_{s}_{body}.png')).convert('RGBA'))[..., 3] > 0
        for c, fac, i in frames:
            r = (pl2x.CLIPS[c]['row'] + FACINGS.index(fac)) * FH; x = i * W
            fig = base[r:r + FH, x:x + W] | hair[r:r + FH, x:x + W]
            L = layer_of(pid, body, c, fac, i)[..., 3] > 0
            k = int((L & ~fig).sum())
            if k: bad.append((s, f'{c} {fac}{i}', k))
    return len(styles), bad

def report(pids):
    lines = []
    for pid in pids:
        for b in ('f', 'm'):
            n, bad = check_anchor(pid, b)
            lines.append(('PASS' if n and not bad else 'FAIL') + f' anchor {pid} {b}: {n} frames, the layer against its reference moved by '
                         + ('the eye anchors (pl2.json face.eye)' if PIECES[pid]['face'] else "the head's offset") + f'; off in {len(bad)} {bad[:3]}')
            bf = check_inframe(pid, b); lines.append(('PASS' if not bf else 'FAIL') + f' in-frame {pid} {b}: {len(bf)} frames touch the edge {bf[:3]}')
            if pid in BEAK_PIECES:
                ec = [f'{c} {fac}{i}' for (c, fac, i) in HV.frames(b) if (lambda a: a[:, 0].any() or a[:, -1].any())(layer_of(pid, b, c, fac, i)[..., 3] > 0)]
                lines.append(('PASS' if not ec else 'FAIL') + f' edge-col {pid} {b}: no px in the cell\'s two edge columns in any frame ({len(HV.frames(b))}); the beak turns with the head\'s pitch '
                             f'and in the whole reach clip (from its first frame) the full beak is tilted a further {beak_tilt(pid, b)} degrees down, the least the cell needs; touching in {len(ec)} {ec[:3]}')
            t, bs = check_speckle(pid, b); lines.append(('PASS' if not t else 'NOTE') + f' speckle {pid} {b}: {t} lone px (glints left out; hand-placed and pasted whole, so they cannot flicker: a NOTE) {bs[:3]}')
            if pid in SIDE:
                tr = check_turn(pid, b); lines.append(('PASS' if all(x[2] for x in tr) else 'FAIL') + f' turned {pid} {b} (the wearer\'s {SIDE[pid]}): ' + '; '.join(f'{f} {w}' for f, w, _ in tr))
            if pid in CLEAR_PIECES:
                n, bc = check_clear(pid, b); worst = min([g for _, g in bc], default=None)
                lines.append(('PASS' if n and not bc else 'FAIL') + f' tool-clear {pid} {b}: {n} tool frames (every tool clip, frame and facing), the tool\'s opaque px '
                             f'{CLEAR_GAP}+ px clear of the piece; under it in {len(bc)} {bc[:4]}' + (f' (worst {worst})' if bc else ''))
            if pid in ON_HAIR:
                ns, bh = check_on_hair(pid, b)
                lines.append(('PASS' if ns and not bh else 'FAIL') + f' on-hair {pid} {b}: {ns} hair styles x idle S W N E and hurt S2, no pixel of it past the head and '
                             f'the hair (a halo); past it in {len(bh)} {bh[:4]}')
            nh = night_head(pid, b); badn = [f'{f} {g:.3f} edge {sh:.0%}' for f, g, sh in nh if g < 0.08 and sh < 0.6]
            trim = pid not in NIGHT_SMALL and is_trim(pid)
            lines.append(('PASS' if not badn else ('NOTE' if trim else 'FAIL')) + f' night {pid} {b}: {len(nh)} frames where it meets the skin (idle, walk 2, axe 2, sit; S W N E): '
                         f'0.08 apart, or a parting edge (0.08+ from both) along 60%+ of the contact; worst gap {min([g for _, g, _ in nh], default=0):.3f}'
                         + (' (a trim, no part 3 px thick: a NOTE under the band rule)' if trim and badn else '') + (f' ({"; ".join(badn[:4])})' if badn else ''))
        print(pid, flush=True)
    # can-fails: a 1 px shift must measure; a piece moved to the wrong side must fail
    for p_ in ('round', 'bow'): layer_of(p_, 'f', 'idle', 'S', 0)   # (the can-fails' pieces loaded, whatever the report covers)
    keep = dict(_LD[('round', 'f')]); k0 = ('walk', 'S', 2); _LD[('round', 'f')][k0] = np.roll(keep[k0], 1, axis=1)
    n, bad = check_anchor('round', 'f'); _LD[('round', 'f')] = keep
    lines.append(('PASS' if bad else 'FAIL') + f' anchor-can-fail: the round glasses shifted 1 px on the walk S2 measure {bad[:1]}')
    # (round 1's 8 anchor FAILs) a face piece at the scare pasted the old way, hair2v's clean-up over the whole sprite once a hand cuts it
    # (clean='whole'): pixels away from the hand recoloured, which the anchor check must read. (Round 2: the redrawn monocle has no lone pixel
    # for it to change, so the can-fail uses the installed cloth mask at the hurt S2, where it changes 4 px)
    layer_of('clothmask', 'f', 'idle', 'S', 0)
    keepm = dict(_LD[('clothmask', 'f')]); km = ('hurt', 'S', 2); Fm = HV.frames('f')[km]
    _LD[('clothmask', 'f')][km] = paste_old('clothmask', sprite('clothmask', 'f', HV.pitch_ref('f')[('S', Fm.pitch)]), Fm)[:FH].copy()
    n, bad = check_anchor('clothmask', 'f'); _LD[('clothmask', 'f')] = keepm
    lines.append(('PASS' if bad else 'FAIL') + f' paste-cleanup-can-fail: the cloth mask at the hurt S2 pasted with hair2v\'s whole-sprite clean-up (clean=\'whole\') reads off {bad[:1]}')
    if ('antlers', 'f') in _LD:   # (round 2) the clearance can-fail: round 1's antlers (beams 6.5 px off the middle) under the axe S2
        F2 = HV.frames('f')[('axe', 'S', 2)]; sp1 = {'rgba': np.zeros((H, W, 4), np.uint8), 'z': np.full((H, W), -1e9, np.float32), 'kind': np.full((H, W), -1, np.int8)}
        G2 = Geo(S.build('f', 'S', HV.pitch_ref('f')[('S', F2.pitch)].frame, 'base_f', None)); cv1 = Canvas()
        for sd in (-1, 1):
            bx = G2.cx + sd * 6.5; by = hair_top(G2, bx) + 2.0
            m1 = cap_mask((bx, by), (bx + sd * 2.6, by - 6.0), 1.7, 1.3) | cap_mask((bx + sd * 2.6, by - 6.0), (bx + sd * 3.6, by - 11.5), 1.3, 0.9)
            cv1.put(solid(m1), 'acc', None, Z_HEAD)
        sp1 = dict(rgba=cv1.rgba, z=np.where(cv1.rgba[..., 3] > 0, cv1.z, -1e9).astype(np.float32), kind=np.where(cv1.rgba[..., 3] > 0, 0, -1).astype(np.int8), off=HV.off(G2.F, lag=False))
        L1 = paste('antlers', sp1, F2)[:FH]
        n1, b1 = check_clear('antlers', 'f', layer=lambda p, b, c, f, i: L1 if (c, f, i) == ('axe', 'S', 2) else np.zeros((FH, W, 4), np.uint8))
        lines.append(('PASS' if b1 else 'FAIL') + f' tool-clear-can-fail: round 1\'s antler beams (6.5 px off the middle) at the axe S2 read under the gap {b1[:1]}')
    if ('headband', 'f') in _LD:   # (round 2) the halo can-fail: round 1's band (the skull grown 3 px) must stand past the figure
        keeph = dict(_LD[('headband', 'f')])
        for fac in FACINGS:
            Fh = HV.frames('f')[('idle', fac, 0)]; Gh = Geo(S.build('f', fac, HV.pitch_ref('f')[(fac, Fh.pitch)].frame, 'base_f', None))
            cvh = Canvas(); mh = arc_band(Gh, depth=3, inset=3); cvh.put(mh, 'acc', 3, Z_HEAD)
            sph = dict(rgba=cvh.rgba, z=np.where(cvh.rgba[..., 3] > 0, cvh.z, -1e9).astype(np.float32), kind=np.where(cvh.rgba[..., 3] > 0, 0, -1).astype(np.int8), off=HV.off(Gh.F, lag=False))
            _LD[('headband', 'f')][('idle', fac, 0)] = paste('headband', sph, Fh)[:FH].copy()
        ns, bh = check_on_hair('headband', 'f'); _LD[('headband', 'f')] = keeph
        lines.append(('PASS' if bh else 'FAIL') + f' on-hair-can-fail: round 1\'s headband (on the skull grown 3 px) stands past the figure in {len(bh)} style frames {bh[:2]}')
    keepb = dict(_LD[('bow', 'f')]); kb = ('idle', 'S', 0); _LD[('bow', 'f')][kb] = keepb[kb][:, ::-1].copy()
    tr = check_turn('bow', 'f'); _LD[('bow', 'f')] = keepb
    lines.append(('PASS' if not all(x[2] for x in tr) else 'FAIL') + f' turned-can-fail: the bow mirrored to the wearer\'s right facing S reads {tr[0][1]}')
    return lines

if __name__ == '__main__':
    setup(); a = sys.argv[1:]
    if a and a[0] == 'run': run(list(PIECES) if a[1] == 'all' else a[1].split(','))
    elif a and a[0] == 'layers': print(write_layers(a[1].split(','), a[2] if len(a) > 2 else None))
    elif a and a[0] == 'report':
        L = report(list(PIECES) if a[1] == 'all' else a[1].split(',')); open(a[2], 'w').write('\n'.join(L) + '\n')
        print('PASS', sum(l.startswith('PASS') for l in L), 'FAIL', sum(l.startswith('FAIL') for l in L), 'NOTE', sum(l.startswith('NOTE') for l in L))
