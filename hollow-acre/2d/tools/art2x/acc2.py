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
        ex, ey = lx, ly
        cv.put(ring(ex, ey, 4.4, 4.0), 'metal', 3, Z_FACE); cv.put(ring(ex, ey, 4.4, 4.0) & (PY < ey - 1.5) & (PX < ex + 1), 'metal', 4, Z_FACE + 0.1)
        ch = line((ex - 2.6, ey + 3.4), (ex - 4.2, ey + 8.0)) | line((ex - 4.2, ey + 8.0), (ex - 4.8, G.bot + 3.0))   # the chain to the collar
        cv.put(ch & ~ring(ex, ey, 4.4, 4.0), 'metal', 2, Z_FACE - 0.1)
        g = np.zeros((H, W), bool); g[int(ey - 2), int(ex - 2)] = g[int(ey - 1), int(ex - 2)] = True; cv.put(g, 'lens', 5, Z_FACE + 0.2); return
    P = dict(round=(4.4, 4.0, 1.0), square=(4.6, 3.6, 1.0), shades=(4.6, 3.8, 1.0), cateye=(4.6, 3.6, 1.0), owl=(5.2, 4.8, 2.0),
             goggles=(5.0, 4.6, 2.0), welding=(4.6, 4.2, 1.0), thickframe=(4.8, 3.8, 2.0), mirror=(4.8, 3.8, 1.0))[kind]
    rxx, ryy, t = P
    for (ex, ey), sd in (((lx, ly), -1), ((rx_, ry_), 1)):
        if kind in ('square', 'thickframe', 'shades', 'mirror'):
            o = poly_mask([(ex - rxx, ey - ryy), (ex + rxx, ey - ryy), (ex + rxx, ey + ryy - 0.6), (ex + rxx - 1.2, ey + ryy), (ex - rxx + 1.2, ey + ryy), (ex - rxx, ey + ryy - 0.6)])
            inn = poly_mask([(ex - rxx + t, ey - ryy + (2 if kind == 'thickframe' else t)), (ex + rxx - t, ey - ryy + (2 if kind == 'thickframe' else t)), (ex + rxx - t, ey + ryy - t), (ex - rxx + t, ey + ryy - t)])
        elif kind == 'cateye':   # the outer top corners swept up and out
            ox = sd * (rxx + 1.6)
            o = poly_mask([(ex - sd * rxx, ey - ryy + 1.0), (ex + sd * 1.0, ey - ryy), (ex + ox, ey - ryy - 1.6), (ex + sd * rxx, ey + 0.4), (ex + sd * (rxx - 1.4), ey + ryy), (ex - sd * (rxx - 1.6), ey + ryy), (ex - sd * rxx, ey + 1.0)])
            inn = ndi.binary_erosion(o, structure=K8)
            inn &= ~((PY < ey - ryy + 2.0))   # (the top bar 2 px: the swept wing reads)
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
        cx = ex + sg * 1.6; cv.put(ring(cx, ey, 1.8, 4.0), 'metal', 3, Z_FACE); g = np.zeros((H, W), bool); g[int(ey - 2), int(round(cx))] = True; cv.put(g, 'lens', 5, Z_FACE + 0.1)
        cv.put(line((cx - sg * 0.6, ey + 3.6), (cx - sg * 2.4, G.bot + 3.0)), 'metal', 2, Z_FACE - 0.1); return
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
    if kind == 'cateye':   # the wing swept up at the lens's back top
        cv.put(line((cx - sg * w, ey - hh + 0.5), (cx - sg * (w + 1.4), ey - hh - 1.0)), 'frame', 3, Z_FACE + 0.1)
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
    """a metal hoop hanging from each earlobe the camera sees: a 1 px ring, its top-left arc lit, a glint"""
    cv = Canvas()
    for (x0, x1, y0, y1), sd in near_ears(G):
        cx = (x0 + x1 + 1) / 2.0 if not G.side else (x0 + 1.5 if G.sg < 0 else x1 - 0.5)
        r = ring(cx, y1 + 2.6, 2.0, 2.8); st = np.where(r, 3, -1).astype(np.int8)
        st[r & (PY < y1 + 2.4) & (PX < cx + 0.5)] = 4; st[r & (PY > y1 + 3.4) & (PX > cx - 0.5)] = 2
        g = r & (PY < y1 + 2.0) & (PX < cx) & (PX > cx - 1.6)
        if g.any(): ys, xs = np.nonzero(g); st[ys[0], xs[0]] = 5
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
    fx = (eb[0] + eb[1] + 1) / 2.0 + (0 if G.side else LEFT.get(G.fac, 0) * 0.5); fy = eb[2] - 1.0
    pet = np.zeros((H, W), bool)
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5; pet |= ell_mask(fx + 2.0 * math.cos(a), fy + 2.0 * math.sin(a), 1.6, 1.6)
    cv.put(solid(pet, base=3), 'acc', None, Z_HEAD)
    c = np.zeros((H, W), bool); c[int(fy), int(fx)] = True; cv.put(c, 'acc', 5, Z_HEAD + 0.1)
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

def headband(G):
    """a cloth band over the crown from ear to ear, a little behind the hairline, lit along its top"""
    cv = Canvas(); m = arc_band(G, depth=3, inset=3)
    st = np.where(m, 3, -1).astype(np.int8); st[m & ~sh(m, 0, 1)] = 4; cv.put(st, 'acc', None, Z_HEAD)
    edge = m & ~ndi.binary_erosion(m, structure=K8) & ~sh(m, 0, -1)   # (its lower edge the outline: it lies on the hair)
    cv.put(edge, 'acc', 0, Z_HEAD + 0.05); return cv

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

def antlers(G):
    """two antlers rising from the top of the head: a beam up and out, two tines; side on the near one whole and the far one behind it"""
    cv = Canvas()
    def antler(bx, by, sd, z, dark=False):
        m = cap_mask((bx, by), (bx + sd * 2.6, by - 6.0), 1.7, 1.3) | cap_mask((bx + sd * 2.6, by - 6.0), (bx + sd * 3.6, by - 11.5), 1.3, 0.9)
        m |= cap_mask((bx + sd * 2.0, by - 4.0), (bx + sd * 5.8, by - 6.8), 1.0, 0.7) | cap_mask((bx + sd * 3.0, by - 7.6), (bx + sd * 1.2, by - 11.0), 1.0, 0.7)
        cv.put(solid(m, base=2 if dark else 3, outline=True, lit=3 if dark else 4, shade=1 if dark else 2), 'acc', None, z)
    if not G.side:
        for sd in (-1, 1): bx = G.cx + sd * 6.5; antler(bx, hair_top(G, bx) + 2.0, sd, Z_HEAD)
    else:
        bx = G.cx - G.sg * 0.5; by = hair_top(G, bx) + 2.0
        antler(bx + G.sg * 2.0, by, -G.sg * 0.6, Z_FAR, dark=True); cv.clear(G.env(3) & (cv.z <= Z_FAR))   # (the far one: only what stands past the hair)
        antler(bx, by, G.sg * 0.8, Z_HEAD)
    return cv

def plaguemask(G):
    """a leather plague mask: the face's plate from the brows to the chin, round glass eyepieces over the eyes (gem, rimmed in acc2), a long
    beak over the nose and mouth (foreshortened front on; side on it reaches forward and curves down), a strap round the head (acc2)"""
    cv = Canvas()
    if G.fac == 'S':
        (lx, ly), (rx_, ry_) = G.eyes; cx = (lx + rx_) / 2.0; ey = (ly + ry_) / 2.0
        plate = G.head & (PY >= ey - 5.0)
        st = solid(plate, base=3, outline=False, lit=4, shade=2); st[plate & ~sh(plate, 0, 1)] = 1
        cv.put(st, 'acc', None, Z_FACE)
        for ex, eyy in G.eyes:
            cv.put(ring(ex, eyy, 3.6, 3.4), 'acc2', 1, Z_FACE + 0.1)
            gl = ell_mask(ex, eyy, 2.6, 2.4); st = np.where(gl, 2, -1).astype(np.int8); st[gl & (PY < eyy) & (PX < ex)] = 4
            st[int(eyy - 1), int(ex - 1)] = 5; cv.put(st, 'gem', None, Z_FACE + 0.1)
        beak = poly_mask([(cx - 4.2, ey + 0.6), (cx + 4.2, ey + 0.6), (cx + 1.4, G.bot + 5.0), (cx - 1.0, G.bot + 6.0)])
        st = solid(beak, base=3); st[(st > 0) & (PX > cx + 0.5)] = 2; st[(st > 0) & (PX < cx - 1.5)] = 4   # (a cone lit on its left)
        cv.put(st, 'acc', None, Z_FACE + 0.3)
        cv.put(hline(G.span(ey - 5)[0], G.span(ey - 5)[1], ey - 5.0) | hline(G.span(ey - 4)[0], G.span(ey - 4)[1], ey - 4.0), 'acc2', 2, Z_FACE + 0.05)
    elif G.side:
        (ex, ey) = G.eyes[0]; sg = G.sg; fx = G.front(ey)
        plate = G.head & (PY >= ey - 5.0) & (PX * sg > (G.cx - sg * 2.0) * sg)
        cv.put(solid(plate, base=3, outline=False, lit=4, shade=2), 'acc', None, Z_FACE)
        cv.put(ring(ex - sg * 0.6, ey, 2.4, 3.2), 'acc2', 1, Z_FACE + 0.1)
        gl = ell_mask(ex - sg * 0.6, ey, 1.4, 2.2); cv.put(np.where(gl, 3, -1).astype(np.int8), 'gem', None, Z_FACE + 0.1)
        bfx = G.front(ey + 3.0)
        beak = poly_mask([(bfx - sg * 1.0, ey + 1.0), (bfx + sg * 4.4, ey + 4.6), (bfx + sg * 5.0, ey + 8.6), (bfx + sg * 2.4, ey + 8.0), (bfx - sg * 1.0, ey + 10.0)])
        cv.put(solid(beak, base=3), 'acc', None, Z_FACE + 0.3)
        cv.put(line((ex - sg * 3.0, ey - 4.0), (G.back(ey - 2.0), ey - 2.0)), 'acc2', 2, Z_FACE + 0.05)
    else:
        y = G.ey - 3.0; env = G.env(3); xs = np.nonzero(env[int(y)])[0]
        if len(xs): cv.put(hline(xs.min(), xs.max(), y) | hline(xs.min(), xs.max(), y + 1), 'acc2', 2, Z_FACE)
    return cv

def porcelain(G):
    """a porcelain mask over the face: a pale plate from the brows to the chin with almond eye holes (the eyes show), painted lips and a
    tear under the wearer's left eye (acc2); side on its profile over the face's front and a ribbon to the back; from behind the ribbon"""
    cv = Canvas()
    if G.fac == 'S':
        (lx, ly), (rx_, ry_) = G.eyes; cx = (lx + rx_) / 2.0; ey = (ly + ry_) / 2.0
        plate = G.head & (PY >= ey - 6.0) & ~ndi.binary_erosion(~G.head, structure=K4, iterations=0)
        plate &= ndi.binary_erosion(G.head, structure=K4, iterations=1)
        holes = np.zeros((H, W), bool)
        for ex, eyy in G.eyes: holes |= ell_mask(ex, eyy, 3.4, 2.4)
        st = solid(plate, base=3, outline=False, lit=4, shade=2); st[plate & ~sh(plate, 0, 1)] = 1; st[holes] = -1
        st[ndi.binary_dilation(holes, structure=K4) & plate & ~holes] = 1
        cv.put(st, 'acc', None, Z_FACE)
        mo = G.mouth or (cx, ey + 10.0); lips = hline(mo[0] - 1.5, mo[0] + 1.5, mo[1]) | hline(mo[0] - 0.5, mo[0] + 0.5, mo[1] + 1)
        cv.put(lips, 'acc2', 3, Z_FACE + 0.1)
        tx, ty = G.eyes[1]; tear = np.zeros((H, W), bool); tear[int(ty + 3), int(tx)] = tear[int(ty + 4), int(tx)] = True
        cv.put(tear, 'acc2', 3, Z_FACE + 0.1)
    elif G.side:
        (ex, ey) = G.eyes[0]; sg = G.sg
        plate = G.head & (PY >= ey - 6.0) & (PX * sg > (ex - sg * 4.0) * sg)
        hole = ell_mask(ex, ey, 1.6, 2.2)
        st = solid(plate, base=3, outline=False, lit=4, shade=2); st[hole] = -1; st[ndi.binary_dilation(hole, structure=K4) & plate & ~hole] = 1
        cv.put(st, 'acc', None, Z_FACE)
        cv.put(line((ex - sg * 4.0, ey - 3.0), (G.back(ey - 2.0), ey - 2.0)), 'acc2', 2, Z_FACE)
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
def sprite(pid, body, F0):
    k = (pid, body, F0.fac, F0.pitch)
    if k in _SPR: return _SPR[k]
    F = S.build(body, F0.fac, F0.frame, 'base_' + body, None); G = Geo(F)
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

def layers(pid, body):
    """{(clip, facing, i): layer (FH x W)} for every frame"""
    setup(); ref = HV.pitch_ref(body); out = {}
    for (c, fac, i), F in HV.frames(body).items():
        sp = sprite(pid, body, ref[(fac, F.pitch)]); out[(c, fac, i)] = paste(pid, sp, F)[:FH].copy()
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
       'plaguemask': {'acc': '#a87e54', 'acc2': '#2a2018', 'gem': '#8ab0b0'}, 'porcelain': {'acc': '#cdc3a6', 'acc2': '#5a2a2a'}, 'clothmask': {'acc': '#5e6e7e'}}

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
        F0 = ref[(fac, F.pitch)]; sp = sprite(pid, body, F0); L = layer_of(pid, body, c, fac, i)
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

def report(pids):
    lines = []
    for pid in pids:
        for b in ('f', 'm'):
            n, bad = check_anchor(pid, b)
            lines.append(('PASS' if n and not bad else 'FAIL') + f' anchor {pid} {b}: {n} frames, the layer against its reference moved by '
                         + ('the eye anchors (pl2.json face.eye)' if PIECES[pid]['face'] else "the head's offset") + f'; off in {len(bad)} {bad[:3]}')
            bf = check_inframe(pid, b); lines.append(('PASS' if not bf else 'FAIL') + f' in-frame {pid} {b}: {len(bf)} frames touch the edge {bf[:3]}')
            t, bs = check_speckle(pid, b); lines.append(('PASS' if not t else 'NOTE') + f' speckle {pid} {b}: {t} lone px (glints left out; hand-placed and pasted whole, so they cannot flicker: a NOTE) {bs[:3]}')
            if pid in SIDE:
                tr = check_turn(pid, b); lines.append(('PASS' if all(x[2] for x in tr) else 'FAIL') + f' turned {pid} {b} (the wearer\'s {SIDE[pid]}): ' + '; '.join(f'{f} {w}' for f, w, _ in tr))
            nh = night_head(pid, b); badn = [f'{f} {g:.3f} edge {sh:.0%}' for f, g, sh in nh if g < 0.08 and sh < 0.6]
            trim = pid not in NIGHT_SMALL and is_trim(pid)
            lines.append(('PASS' if not badn else ('NOTE' if trim else 'FAIL')) + f' night {pid} {b}: {len(nh)} frames where it meets the skin (idle, walk 2, axe 2, sit; S W N E): '
                         f'0.08 apart, or a parting edge (0.08+ from both) along 60%+ of the contact; worst gap {min([g for _, g, _ in nh], default=0):.3f}'
                         + (' (a trim, no part 3 px thick: a NOTE under the band rule)' if trim and badn else '') + (f' ({"; ".join(badn[:4])})' if badn else ''))
        print(pid, flush=True)
    # can-fails: a 1 px shift must measure; a piece moved to the wrong side must fail
    keep = dict(_LD[('round', 'f')]); k0 = ('walk', 'S', 2); _LD[('round', 'f')][k0] = np.roll(keep[k0], 1, axis=1)
    n, bad = check_anchor('round', 'f'); _LD[('round', 'f')] = keep
    lines.append(('PASS' if bad else 'FAIL') + f' anchor-can-fail: the round glasses shifted 1 px on the walk S2 measure {bad[:1]}')
    # (round 1's 8 anchor FAILs) the monocle at the hurt's E2 pasted the old way, hair2v's clean-up over the whole sprite once a hand cuts it:
    # its glint 19 px from the hand recoloured, which the anchor check must read
    if ('monocle', 'f') in _LD:
        keepm = dict(_LD[('monocle', 'f')]); km = ('hurt', 'E', 2); Fm = HV.frames('f')[km]
        _LD[('monocle', 'f')][km] = paste('monocle', sprite('monocle', 'f', HV.pitch_ref('f')[('E', Fm.pitch)]), Fm, near_only=False)[:FH].copy()   # (the old whole-sprite clean-up, modelled here: hair2v's own is being fixed)
        n, bad = check_anchor('monocle', 'f'); _LD[('monocle', 'f')] = keepm
        lines.append(('PASS' if bad else 'FAIL') + f' paste-cleanup-can-fail: the monocle at the hurt E2 pasted with hair2v\'s whole-sprite clean-up reads off {bad[:1]}')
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
