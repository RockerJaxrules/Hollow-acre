"""The tools' 32 px inventory icons in style 2 (P1 step 4, P1e): close-ups of the same designs the player holds (style2x's
TOOL_HEADS and HELD profiles), cropped to the head and the upper handle (LESSONS 1a-TOOLS), drawn with style 2's renderer: the
bold outline, the shared light from the top left, the tool's own materials (the wood's grain and leather wrap, the metal's
edge glint). Every icon is 64x64 (the 2x art of a 32 px icon), its metal in the v2 grades (GRADES_V2, the same table as src/toolfx.js
METAL_V2, which only the v2 tool sheets and these icons use, behind ?hd=1):
  - the axe, pick and hoe in v2 iron's five steps: the game swaps them for the grade's five by exact colour at run time
    (src/toolfx.js gradeIcon, its 2x branch);
  - the can in v2 tin's five (its first grade), swapped the same way;
  - the rod in the bamboo's ramp (its first level; the game recolours its wood by lightness, as today);
  - the weapons in their own metal (benches.js: the sickle copper, the machete iron, the forged blade steel with a brass hilt;
    the club oak).
P1e r2 (the critic, icons 5/10): the forms of a pixel-art tool icon, not only the held profile's close-up: the axe an eye and a
poll, a waist and a flared, bearded bit with its facet; the pick two thin arms tapering to points; the hoe its broad face, a short
trapezoid, on a bent neck; the can a lit cylinder with its handle on its top; every metal head 4-5 value steps, a cheek shadow
and ONE glint; one clear wrap band on a haft, not stripes.

  python3 icons2x.py              -> spr/hd/icon32_<tool>.png
  python3 icons2x.py judge DIR [OLD]  -> also DIR/icons_today_new.png, DIR/icons_grades.png, the held grades and the checks
                                         (icons_check.txt); with OLD (the round before's folder) the old/new sheets
"""
import os, sys, math, colorsys
os.environ.setdefault('ART2X_H', '168')
import numpy as np
from PIL import Image, ImageDraw
import pl2x
pl2x.setup()
S = pl2x.S; X2 = S.X2
from player2x import RAMPS, MAT_ID, MAT_NAME, CAP
def _hx(c): return '#%02x%02x%02x' % c
RAMPS['s2_brass'] = [_hx(pl2x.TOOL_PAL['K']), _hx((122, 84, 30)), _hx((122, 84, 30)), _hx((192, 146, 58)), _hx((240, 206, 120)), _hx((240, 206, 120))]
if 's2_brass' not in MAT_ID: MAT_ID['s2_brass'] = len(MAT_NAME); MAT_NAME.append('s2_brass')
CAP['s2_brass'] = 4
from player2x import H, W, PX, PY, poly_mask, cap_mask, ell_mask, n_cap, n_dome, Part

HERE = os.path.dirname(os.path.abspath(__file__))
TWO_D = os.path.normpath(os.path.join(HERE, '..', '..'))
TP = pl2x.TOOL_PAL
OX, OY = 16, 16   # where the 64x64 icon sits in the render canvas
SLOT = (0x3a, 0x24, 0x14)   # the inventory slot's background (src/econ.js .slot), and its frame's rings
SLOT_RING = ((0x1a, 0x0e, 0x06), (0x8a, 0x5a, 0x2a), (0x5a, 0x38, 0x18))
IRON = [TP[k] for k in 'sbmle']   # (TOOL_PAL's iron: what style2x's renderer draws the metal in, and the v2 tool sheets keep)
# the v2 grades (P1e r2): each reads as its material at 1x (LESSONS: upgrade tiers): iron a neutral mid grey; steel darker, a
# slightly blue grey, with a white glint; rust a dark red-brown oxide, apart from the wood; copper a bright warm orange-pink
# with a hot glint; glass near-black with a hard mint glint; tin the can's sage. src/toolfx.js METAL_V2 is the same table (the
# 1x game's METAL and METAL2 are left as they are); test_ramp2.js checks they agree. Deep, shadow, middle, light, glint.
GRADES_V2 = {'iron': [(42, 42, 44), (82, 82, 84), (132, 132, 132), (184, 184, 180), (232, 232, 226), (126, 126, 128)],
             'steel': [(20, 24, 32), (38, 46, 60), (66, 80, 100), (112, 128, 150), (246, 250, 255), (66, 80, 100)],
             'rust': [(38, 12, 14), (76, 22, 22), (116, 38, 30), (158, 66, 46), (206, 122, 88), (70, 34, 20)],
             'copper': [(82, 30, 18), (150, 62, 34), (214, 110, 62), (246, 162, 104), (255, 232, 176), (214, 110, 62)],
             'glass': [(4, 8, 10), (10, 20, 24), (20, 38, 42), (78, 184, 156), (206, 255, 234), (20, 38, 42)],
             'tin': [(30, 54, 40), (52, 86, 64), (84, 120, 92), (128, 162, 132), (214, 230, 216), (84, 120, 92)]}
# (P1e polish: glass's light step a mint, so its lit edges read as the most precious tier, not blackened iron; a sixth key, the
# patch: an oxide patch on a rust head, drawn in iron's own patch grey, every other grade's middle step)
GRADES = GRADES_V2
BRASS = [(122, 84, 30), (192, 146, 58), (240, 206, 120)]   # (src/toolfx.js TOOL_PAL Y y j: the blade's hilt)
def js_table(path=None):
    """src/toolfx.js METAL_V2, read from the source: {grade: [s, b, m, l, e]}"""
    import re, json
    src = open(path or os.path.join(TWO_D, 'src', 'toolfx.js')).read(); m = re.search(r'const METAL_V2=(\{.*?\});', src, re.S)
    if not m: return None
    t = re.sub(r'(\w+):', r'"\1":', m.group(1)); d = json.loads(t)
    return {g: [tuple(v[k]) for k in 'sbmlep' if k in v] for g, v in d.items()}
ROD_COL = [((232, 196, 112), (166, 124, 52)), ((184, 170, 150), (104, 92, 80)), ((86, 128, 70), (44, 74, 40)), ((40, 88, 86), (8, 18, 22))]
ROD_NAMES = ['bamboo', 'ash', 'greenheart', 'glass']
def rod_ramp(lvl):
    lt, dk = ROD_COL[lvl - 1]; mix = lambda a, b, t: tuple(int(round(v + (w - v) * t)) for v, w in zip(a, b))
    return [mix(dk, (0, 0, 0), .45), dk, mix(dk, lt, .5), lt, mix(lt, (255, 255, 255), .35)]
TIER = {'hoe': ['rust', 'copper', 'steel', 'glass'], 'can': ['tin', 'copper', 'steel', 'glass'], 'pick': ['iron', 'steel', 'glass'],
        'axe': ['iron', 'steel', 'glass'], 'rod': ROD_NAMES}   # (src/econ.js TOOL_TIER; the rod's four levels)
WEAPON_GRADE = {'club': None, 'sickle': 'copper', 'machete': 'iron', 'blade': 'steel'}   # (an oak club: no metal)
FILES = {'axe': 'icon32_axe', 'pick': 'icon32_pick', 'hoe': 'icon32_hoe', 'can': 'icon32_can', 'rod': 'icon32_rod',
         'club': 'icon32_it_club', 'sickle': 'icon32_it_sickle', 'machete': 'icon32_it_machete', 'blade': 'icon32_blade'}

ICON_HAFT_R = 4.0   # the axe's, pick's and hoe's haft in the icon: 3 px of wood inside its outline at 1x (P1e polish)
FLAT = lambda m: np.stack([np.full((H, W), -0.2), np.full((H, W), 0.1), np.ones((H, W))]) * m   # (lit flat: the face one middle
# tone, so each value step is placed, not left to a dome's shading)
GRIP_K = 1.4   # the weapons' grips this much thicker in the icon (P1e polish: 3 px handles at 1x)

def swap(arr, frm, to):
    """exact colour swap (as the engine's grade swap)"""
    a = arr.copy()
    for f, t in zip(frm, to):
        m = (a[..., 0] == f[0]) & (a[..., 1] == f[1]) & (a[..., 2] == f[2]) & (a[..., 3] > 0); a[m, :3] = t
    return a

class Ico:
    """parts for one icon, in the render canvas"""
    def __init__(s): s.parts = []
    def add(s, name, m, mat, nm, z, pattern=None, contour=2):
        if m.any(): s.parts.append(Part(name, m, mat, nm, z, contour=contour, pattern=pattern))
    def draw(s, centre=True, head=None):
        """the icon: the render, cut to a 64x64 window centred on what it drew; head (part names): a close-up, the window set
        on the head at its upper right with the handle running out at the lower left (LESSONS 1a-TOOLS: crop to the head and
        upper handle; P1e polish: the heads fill the slot)"""
        a = np.array(S.bolden(X2.render(s.parts, [], [], bold=True)))
        if head:
            hm = np.zeros((H, W), bool)
            for p in s.parts:
                if p.name in head: hm |= p.mask
            ys, xs = np.nonzero(hm); x0, y0 = int(xs.max()) + 3 - 64, int(ys.min()) - 2
            out = np.zeros((64, 64, 4), np.uint8); c = a[max(0, y0):y0 + 64, max(0, x0):x0 + 64]
            out[max(0, -y0):max(0, -y0) + c.shape[0], max(0, -x0):max(0, -x0) + c.shape[1]] = c; return out
        if not centre: return a[OY:OY + 64, OX:OX + 64]
        ys, xs = np.nonzero(a[..., 3] > 0); cx, cy = (xs.min() + xs.max() + 1) // 2, (ys.min() + ys.max() + 1) // 2
        x0, y0 = max(0, cx - 32), max(0, cy - 32); out = np.zeros((64, 64, 4), np.uint8); c = a[y0:y0 + 64, x0:x0 + 64]
        out[:c.shape[0], :c.shape[1]] = c; return out

def haft(I, b0, b1, r0, r1, z=10.0, wrap=True, grain=True):
    """a wooden haft from its butt (b0) to its head end (b1): lit on the light's side, the grain's streaks, a leather wrap at the butt"""
    m = cap_mask(b0, b1, r0, r1); L = math.dist(b0, b1); ex, ey = (b1[0] - b0[0]) / L, (b1[1] - b0[1]) / L
    sa = (PX - b0[0]) * ex + (PY - b0[1]) * ey; sd = (PX - b0[0]) * ey - (PY - b0[1]) * ex
    r = max(r0, r1); pat = np.where(sd > 0.3 * r, 1, np.where(sd < -0.45 * r, -1, 0))   # (P1e polish: a value step across it, lit
    # down its upper side and shaded down its lower, so it carries weight as the crop icons' handles do)
    if grain: pat = np.where(m & ((np.floor(sa * 0.45) % 6) < 1) & (np.abs(sd) < 0.3 * r), -1, pat)
    if wrap: pat = np.where(m & (sa > 3.0) & (sa < 10.0), -2, pat)   # (one clear wrap band: stripes and grain were lost at 1x, P1e critic)
    I.add('haft', m, 's2_wood', FLAT(m), z, pattern=pat)
    return ex, ey

def side_tool(kind, grip, ang, L, k, wrap=True):
    """the axe, pick or hoe side on, as held (TOOL_HEADS[kind]['side']), scaled k: the haft from the icon's lower left up to
    the head at its upper right"""
    S.HEAD[0] = kind; H_ = S.TOOL_HEADS[kind]; I = Ico()
    ux, uy = math.cos(math.radians(ang)), -math.sin(math.radians(ang)); nx, ny = -uy, ux   # (the edge's side: the head's v, clockwise)
    if H_.get('edge_side_flip'): nx, ny = -nx, -ny
    gx, gy = grip[0] + OX, grip[1] + OY
    tip = (gx + L * ux, gy + L * uy); butt = (gx, gy)
    P2 = lambda u, v: (tip[0] + (u * ux + v * nx) * k, tip[1] + (u * uy + v * ny) * k)
    head = poly_mask([P2(u, v) for u, v in H_['side']]); edge = poly_mask([P2(u, v) for u, v in H_['edge']]) & head
    hr = 1.8 * k * 0.62
    haft(I, butt, (tip[0] + 0.8 * ux * k, tip[1] + 0.8 * uy * k), hr, hr, wrap=wrap)
    I.parts[-1].mask &= ~head
    mt = H_.get('mats', ('s2_wood', 's2_steel'))[1]
    I.add('axehead', head, mt, n_dome(head, R=2.8 * k * 0.7, f=0.9), 11.0, pattern=np.where(edge, 2, 0))
    return I

def held_tool(kind, grip, ang, k, roll=0.0):
    """a held tool's profile (HELD[kind]) scaled k, its main axis at ang (degrees, counter-clockwise from the right)"""
    H_ = S.HELD[kind]; I = Ico(); ux, uy = math.cos(math.radians(ang)), -math.sin(math.radians(ang)); nx, ny = -uy, ux
    gx, gy = grip[0] + OX, grip[1] + OY
    P = lambda a, b: (gx + (a * ux + b * nx) * k, gy + (a * uy + b * ny) * k)
    for name, sh, geo, mat, dz in H_['parts']:
        if name == 'canback': continue
        if sh == 'poly': m = poly_mask([P(a, b) for a, b in geo])
        elif sh == 'cap' and name != 'grip': (a0, b0), (a1, b1), r0, r1 = geo; m = cap_mask(P(a0, b0), P(a1, b1), r0 * k, r1 * k)
        elif name == 'grip': (a0, b0), (a1, b1), r0, r1 = geo; m = cap_mask(P(a0, b0), P(a1, b1), r0 * k * GRIP_K, r1 * k * GRIP_K)
        else: (a0, b0), ra, rb = geo; c = P(a0, b0); m = ell_mask(c[0], c[1], ra * k, rb * k)
        pat = None; nm = n_dome(m, R=2.4 * k, f=0.9) if mat == 's2_steel' else n_dome(m, R=1.8 * k, f=0.9)
        if mat == 's2_steel' and H_.get('edge'):
            from scipy import ndimage as ndi
            ring = m & ~ndi.binary_erosion(m, iterations=1); pat = np.where(ring, 1, 0)
        if name == 'blade' and H_.get('flat'): nm = np.stack([np.full((H, W), -0.3), np.full((H, W), -0.4), np.ones((H, W))]) * m
        if name == 'grip':   # (P1e polish: a cord wound over leather, each turn lit on top with a dark seam under it, and the
            # grip lit down its upper side: TODAY's wraps were richer than plain stripes)
            sa = (PX - gx) * ux + (PY - gy) * uy; sd = (PX - gx) * nx + (PY - gy) * ny; rr = geo[2] * k * GRIP_K
            ph = (sa + 0.7 * sd) / (1.15 * k) % 2.0
            pat = np.where(ph < 0.55, -2, np.where(ph < 1.5, 0, -1))
            pat = np.where(sd < -0.5 * rr, pat - 1, np.where((sd > 0.25 * rr) & (ph >= 0.55), pat + 1, pat))
            nm = FLAT(m)
        if name == 'blade' and H_.get('edgeline'):
            el = poly_mask([P(a, b) for a, b in H_['edgeline']]) & m; pat = np.where(el, 2, 0)
            if H_.get('spine'): sp = poly_mask([P(a, b) for a, b in H_['spine']]) & m & ~el; pat = np.where(sp, -1, pat)
        if name == 'club':   # (the club's wood: its grain, and the knob's end grain lit)
            sa = (PX - gx) * ux + (PY - gy) * uy; sd = (PX - gx) * nx + (PY - gy) * ny
            pat = np.where(m & ((np.floor(sa * 0.5) % 5) < 1) & (sd > 0.5), -1, 0)
            pat = np.where(m & (sa < 5 * k), np.where(np.floor(sa) % 3 == 0, -3, -2), pat)
        I.add(name, m, mat, nm, 10.0 + dz, pattern=pat)
    return I

def rod_icon():
    """the rod: its cork grip and reel low left, the shaft rising to the top right, the line hanging from the tip to a float"""
    I = Ico(); b0, b1 = (OX + 9.0, OY + 56.0), (OX + 56.0, OY + 7.0)
    L = math.dist(b0, b1); ex, ey = (b1[0] - b0[0]) / L, (b1[1] - b0[1]) / L
    m = cap_mask(b0, b1, 2.6, 1.1); I.add('haft', m, 's2_rod', n_cap(b0, b1, 2.6, 1.1, 0.9), 10.0)
    gr = cap_mask(b0, (b0[0] + 9 * ex, b0[1] + 9 * ey), 3.0, 3.0)   # (the cork grip: the leather-dark wrap's bands)
    sa = (PX - b0[0]) * ex + (PY - b0[1]) * ey
    I.add('grip', gr, 's2_wood', n_cap(b0, (b0[0] + 9 * ex, b0[1] + 9 * ey), 3.0, 3.0, 0.9), 10.5, pattern=np.where(np.floor(sa) % 3 == 0, -2, 0))
    rc = (b0[0] + 13 * ex + 3.2 * ey, b0[1] + 13 * ey - 3.2 * ex)   # (the reel under the shaft, by the upper hand)
    I.add('axehead', ell_mask(rc[0], rc[1], 4.2, 4.2), 's2_reel', n_dome(ell_mask(rc[0], rc[1], 4.2, 4.2), R=3.0, f=0.9), 11.0)
    a = I.draw(centre=False)
    a = swap(a, IRON, rod_ramp(1))
    d = Image.fromarray(a, 'RGBA'); g = ImageDraw.Draw(d)
    tx, ty = b1[0] - OX, b1[1] - OY
    g.line((tx + 1, ty + 1, tx + 1, 43), fill=(236, 236, 230, 255), width=1)   # (the line: the judge's stand-in colours, fixed)
    g.ellipse((tx - 1, 42, tx + 3, 47), fill=(236, 232, 224, 255), outline=TP['K'] + (255,)); g.rectangle((tx, 43, tx + 2, 44), fill=(200, 60, 44, 255))
    return np.array(d)


def axis(grip, ang):
    ux, uy = math.cos(math.radians(ang)), -math.sin(math.radians(ang)); return (grip[0] + OX, grip[1] + OY), (ux, uy), (-uy, ux)

def axe_icon():
    """the axe side on: the haft from the lower left, its end showing through the eye above the head; the poll a darker block
    behind the haft, the eye dark, a waist at the eye flaring to the bit, its heel bearded and in the cheek's shadow, the bevel's
    facet a light step along the curved edge, one glint at the toe (P1e r2 critic: a slab read as a cleaver)"""
    I = Ico(); (gx, gy), (ux, uy), (nx, ny) = axis((4, 68), 50); k = 3.0; L = 52.0; tx, ty = gx + L * ux, gy + L * uy
    P = lambda u, v: (tx + (u * ux + v * nx) * k, ty + (u * uy + v * ny) * k)
    prof = [(1.2, -4.4), (1.6, -1.0), (1.6, 1.4), (2.4, 5.0), (3.8, 8.6), (2.6, 10.1), (-0.6, 10.6), (-4.2, 10.7), (-7.8, 10.5), (-10.6, 10.0),
            (-11.6, 8.8), (-8.8, 6.2), (-6.2, 3.6), (-4.8, 1.4), (-4.8, -1.0), (-4.2, -4.4)]
    head = poly_mask([P(u, v) for u, v in prof])
    uu, vv = ((PX - tx) * ux + (PY - ty) * uy) / k, ((PX - tx) * nx + (PY - ty) * ny) / k
    haft(I, (gx, gy), P(3.4, 0.0), ICON_HAFT_R, ICON_HAFT_R); I.parts[-1].mask &= ~head
    pat = np.where(vv < -1.0, -1, 0)                                                               # the poll
    pat = np.where(((uu + 1.6) / 2.6) ** 2 + ((vv - 0.2) / 1.1) ** 2 < 1.0, -2, pat)                # the eye
    pat = np.where((vv > 1.4) & (vv < 7.4) & (uu < -3.4 - 0.55 * (vv - 1.4)), -1, pat)             # the cheek's shadow, at the heel
    pat = np.where(vv >= 8.2, 1, pat)                                                              # the bevel's facet (2-3 px at 1x)
    pat = np.where(head & (vv >= 8.0) & (uu > 0.8) & (uu < 2.8), 2, pat)                           # one glint, at the toe
    I.add('axehead', head, 's2_steel', FLAT(head), 11.0, pattern=pat)
    return I

def pick_icon():
    """the pick side on: two arms across the haft's end, each thin and tapering to a point, drooping toward the hands; a dark
    collar at the eye; the arms' tops lit, their undersides in shadow, one glint near a point (P1e r2 critic: one point and a
    short chisel read as a beak, or the sickle's hook)"""
    I = Ico(); (gx, gy), (ux, uy), (nx, ny) = axis((2, 70), 47); k = 3.15; L = 52.0; tx, ty = gx + L * ux, gy + L * uy
    P = lambda u, v: (tx + (u * ux + v * nx) * k, ty + (u * uy + v * ny) * k)
    haft(I, (gx, gy), P(1.2, 0.0), ICON_HAFT_R, ICON_HAFT_R)
    top, bot = [], []
    for i in range(41):
        v = -10.0 + i * 0.5; f = abs(v) / 10.0; cu = 0.3 - 2.8 * f ** 1.6; th = 2.3 * (1.0 - f) ** 0.75 + 0.18
        top.append((cu + th, v)); bot.append((cu - th, v))
    head = poly_mask([P(u, v) for u, v in top + bot[::-1]]); I.parts[-1].mask &= ~head
    uu, vv = ((PX - tx) * ux + (PY - ty) * uy) / k, ((PX - tx) * nx + (PY - ty) * ny) / k
    cu = 0.3 - 2.8 * np.clip(np.abs(vv) / 10.0, 0, 1) ** 1.6
    pat = np.where(uu > cu + 0.35, 1, np.where(uu < cu - 0.7, -1, 0))                              # the tops lit, the undersides dark
    pat = np.where(np.abs(vv) < 1.6, -2, pat)                                                      # the collar
    pat = np.where(head & (vv > 6.0) & (vv < 7.6) & (uu > cu + 0.2), 2, pat)                       # one glint
    I.add('axehead', head, 's2_steel', FLAT(head), 11.0, pattern=pat)
    return I

def hoe_icon():
    """the hoe, cropped to its blade and upper handle (P1e polish: the whole long hoe made its blade 7x5 px at 1x): the haft from
    the lower left; at its top a bent neck, forward and down, to the blade's broad face hung below it, a trapezoid wider at the
    cutting edge: a dark spine, a shadow under it, the face's middle tone with an oxide patch (only the rust grade shows it),
    the edge one light step with one glint (P1e r2 critic, the first fix: side on its blade read as an L bracket)"""
    I = Ico(); o = lambda x, y: (OX + x, OY + y)
    b0, b1 = o(-6.0, 74.0), o(25.0, 18.0)
    haft(I, b0, b1, ICON_HAFT_R, ICON_HAFT_R, wrap=False)
    neck = cap_mask(b1, o(29.0, 10.5), 2.4, 2.4) | cap_mask(o(29.0, 10.5), o(37.5, 9.0), 2.4, 2.4) | cap_mask(o(37.5, 9.0), o(42.0, 18.0), 2.4, 2.4)
    ys, y1 = OY + 18.0, OY + 36.0
    face = poly_mask([o(34.0, 18.0), o(53.0, 18.0), o(60.5, 36.0), o(27.0, 36.0)]); neck &= ~face
    I.parts[-1].mask &= ~(face | neck)
    pat = np.where(face & (PY < ys + 2.0), -2, 0)                                                  # the spine
    pat = np.where(face & (PY >= ys + 2.0) & (PY < ys + 5.0), -1, pat)                             # the shadow under it
    pat = np.where(face & (PY >= y1 - 3.5), 1, pat)                                                # the cutting edge
    pat = np.where(face & (PY >= y1 - 3.5) & (PX > OX + 48.0) & (PX < OX + 53.0), 2, pat)          # one glint
    I.add('neck', neck, 's2_steel', FLAT(neck), 10.8, pattern=np.where(neck & (PY < OY + 10.0), 1, 0))
    I.add('axehead', face, 's2_steel', FLAT(face), 11.0, pattern=pat)
    patch = face & (((PX - (OX + 36.0)) / 4.6) ** 2 + ((PY - (OY + 27.5)) / 3.2) ** 2 < 1.0) & ~(((PX - (OX + 38.5)) / 2.0) ** 2 + ((PY - (OY + 30.0)) / 1.6) ** 2 < 1.0)
    I.patch = patch   # (an oxide patch: iron's patch key, which only rust maps to a darker oxide)
    return I

def can_icon():
    """the can: its body a cylinder (lit down its left third with one glint, shaded to its right edge), the carrying handle
    arched over it and meeting its top at both ends, the spout to its rose (P1e r2 critic: the handle floated; the cylinder's
    shading was lost)"""
    I = held_tool('can', (24, 17), -90, 2.4)
    body = [p for p in I.parts if p.name == 'canbody'][0]
    ys, xs = np.nonzero(body.mask); x0, x1 = xs.min(), xs.max(); t = (PX - x0) / max(1, x1 - x0)
    pat = np.where(t < 0.12, 0, np.where(t < 0.34, 1, np.where(t < 0.6, 0, np.where(t < 0.85, -1, -2))))
    pat = np.where((t >= 0.24) & (t < 0.3) & (PY < ys.min() + 0.55 * (ys.max() - ys.min())), 2, pat)
    body.pattern = np.where(body.mask, pat, 0)
    top = ys.min(); cx = (x0 + x1) / 2.0; rx = (x1 - x0) * 0.36
    ring = ell_mask(cx, top + 1.0, rx, 11.0) & ~ell_mask(cx, top + 1.0, rx - 2.6, 8.4) & (PY < top + 2.0)
    I.add('canhandle2', ring, 's2_steel', n_dome(ring, R=2.0, f=0.9), 9.5)
    return I

def blade_icon():
    """the forged blade: the steel blade, its brass guard and pommel (P1e r2 critic: today's gold hilt read better), the grip wrapped"""
    I = held_tool('blade', (10, 56), 45, 2.5)
    for p in I.parts:
        if p.name == 'guard': p.mat = 's2_brass'
    (gx, gy), (ux, uy), _ = axis((10, 56), 45); pc = (gx - 4.6 * 2.5 * ux, gy - 4.6 * 2.5 * uy)
    pm = ell_mask(pc[0], pc[1], 2.6, 2.6); I.add('pommel', pm, 's2_brass', n_dome(pm, R=2.0, f=0.9), 10.6)
    return I

def make(kind):
    """one tool's icon (64x64 RGBA array) in its base grade, the metal in its v2 colours"""
    if kind == 'axe': a = swap(axe_icon().draw(head=('axehead',)), IRON, GRADES_V2['iron'])
    elif kind == 'pick': a = swap(pick_icon().draw(head=('axehead',)), IRON, GRADES_V2['iron'])
    elif kind == 'hoe':
        I = hoe_icon(); a = I.draw(head=('axehead', 'neck'))
        hm = np.zeros((H, W), bool)
        for p in I.parts:
            if p.name in ('axehead', 'neck'): hm |= p.mask
        ys, xs = np.nonzero(hm); x0, y0 = int(xs.max()) + 3 - 64, int(ys.min()) - 2
        pm = np.zeros((64, 64), bool); c = I.patch[max(0, y0):y0 + 64, max(0, x0):x0 + 64]; pm[max(0, -y0):max(0, -y0) + c.shape[0], max(0, -x0):max(0, -x0) + c.shape[1]] = c
        a = swap(a, IRON, GRADES_V2['iron'])
        face = pm & np.all(a[..., :3] == GRADES_V2['iron'][2], -1); a[face, :3] = GRADES_V2['iron'][5]
    elif kind == 'can': a = swap(can_icon().draw(), IRON, GRADES_V2['tin'])
    elif kind == 'rod': a = rod_icon()
    elif kind == 'club': a = held_tool('club', (10, 55), 47, 2.45).draw()
    elif kind == 'sickle': a = swap(held_tool('sickle', (11, 56), 52, 2.3).draw(), IRON, GRADES_V2['copper'])
    elif kind == 'machete': a = swap(held_tool('machete', (9, 56), 46, 2.35).draw(), IRON, GRADES_V2['iron'])
    elif kind == 'blade': a = swap(blade_icon().draw(), IRON, GRADES_V2['steel'])
    return a

def regrade(a, kind, grade):
    """the game's run-time recolour of a tool's icon for a grade (src/toolfx.js gradeIcon, its 2x branch): the axe's, pick's and
    hoe's v2 iron, the can's v2 tin, swapped for the grade's five by exact colour; the rod's wood ranked by lightness onto its
    level's ramp, as today"""
    if kind not in TIER: return a
    if kind != 'rod':
        base = GRADES_V2['tin' if kind == 'can' else 'iron']
        return a if GRADES_V2[grade] == base else swap(a, base, GRADES_V2[grade])
    if grade == 'bamboo': return a
    def pick(r, g, b):
        h, s_, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255); h *= 360
        return 15 < h < 45 and s_ > .3 and v > .2
    cols = {}
    for c in {tuple(int(x) for x in p[:3]) for p in a[a[..., 3] > 0]}:
        if pick(*c): cols[c] = .3 * c[0] + .59 * c[1] + .11 * c[2]
    if not cols: return a
    lo, hi = min(cols.values()), max(cols.values()); ramp = rod_ramp(ROD_NAMES.index(grade) + 1)
    out = a.copy()
    for c, L in cols.items():
        t = ramp[max(0, min(4, round((L - lo) / max(1, hi - lo) * 4)))]
        m = (a[..., 0] == c[0]) & (a[..., 1] == c[1]) & (a[..., 2] == c[2]) & (a[..., 3] > 0); out[m, :3] = t
    return out

def on_slot(a, scale):
    """an icon on the inventory slot at a scale (1: the 64x64 art shown at 32 px, as the slot shows it)"""
    im = Image.fromarray(a, 'RGBA'); s = 32 * scale; im = im.resize((s, s), Image.LANCZOS if scale == 1 else Image.NEAREST)
    pad = 6 * scale; bg = Image.new('RGBA', (s + 2 * pad, s + 2 * pad), SLOT + (255,)); d = ImageDraw.Draw(bg)
    for i, c in enumerate(SLOT_RING): d.rectangle((i * scale, i * scale, bg.width - 1 - i * scale, bg.height - 1 - i * scale), outline=c + (255,), width=scale)
    bg.alpha_composite(im, (pad, pad)); return bg

def checks(icons):
    """per icon: its size in the 64 px art, the outline (every edge pixel the outline's colour), the palette per grade; per tool:
    the grades apart (CIE76 delta E between their middle and light steps)"""
    out = []; allowed_fixed = {TP[k] for k in 'KDMLghi'} | {(236, 236, 230), (236, 232, 224), (200, 60, 44)} | set(BRASS)
    for kind, a in icons.items():
        al = a[..., 3] > 0; ys, xs = np.nonzero(al); w, h = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        wood = np.zeros_like(al)
        for k_ in 'KDML': wood |= np.all(a[..., :3] == TP[k_], -1)
        hy, hx = np.nonzero(al & ~wood) if (al & ~wood).any() else (ys, xs); mg = min(hx.min(), hy.min(), 63 - hx.max(), 63 - hy.max())   # (the head's margin: a close-up's
        # handle may run out of the slot at its corner, LESSONS 1a-TOOLS)
        out.append(('icon-size', 'PASS' if max(w, h) >= 48 and mg >= 1 else 'FAIL', f'{kind}: {w}x{h} px of the 64 (want 48+ on its long side, '
                    f'1+ px of margin round the head: {mg})'))
        pad = np.pad(al, 1); edge = al & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
        line = np.zeros_like(al)
        for c in ((236, 236, 230), (236, 232, 224), (200, 60, 44)): line |= np.all(a[..., :3] == c, -1)
        edge &= ~line
        ecols = a[edge][:, :3]; dark = (0.299 * ecols[:, 0] + 0.587 * ecols[:, 1] + 0.114 * ecols[:, 2]) < 60
        line = (ys := None) or 'line'
        frac = float(dark.mean())
        out.append(('icon-outline', 'PASS' if frac >= 0.9 else 'FAIL', f'{kind}: {100 * frac:.0f}% of the silhouette\'s edge is the dark outline (want 90%+; the fishing line and float aside)'))
        grades = TIER.get(kind, [WEAPON_GRADE.get(kind) or 'wood'])
        for gr in grades:
            g = regrade(a, kind, gr); cols = {tuple(int(x) for x in p[:3]) for p in g[g[..., 3] > 0]}
            ramp = set(rod_ramp(ROD_NAMES.index(gr) + 1)) if kind == 'rod' else set(GRADES_V2[gr]) if gr in GRADES_V2 else set()
            extra = {c for c in cols if c not in ramp and c not in allowed_fixed}
            out.append(('icon-palette', 'PASS' if not extra else 'FAIL', f'{kind} {gr}: {len(cols)} colours, all the wood\'s, the outline\'s and the grade\'s own five'
                        + (f'; {len(extra)} others: {sorted(extra)[:4]}' if extra else '')))
    def lab(c):
        c = [x / 255 for x in c]; c = [((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c]
        X = (.4124 * c[0] + .3576 * c[1] + .1805 * c[2]) / .95047; Y = .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; Z = (.0193 * c[0] + .1192 * c[1] + .9505 * c[2]) / 1.08883
        f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
        return (116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z)))
    for kind, tier in TIER.items():
        ramps = {g: (rod_ramp(ROD_NAMES.index(g) + 1) if kind == 'rod' else GRADES[g]) for g in tier}
        worst = None
        for i, g1 in enumerate(tier):
            for g2 in tier[i + 1:]:
                dE = sum(math.dist(lab(ramps[g1][k]), lab(ramps[g2][k])) for k in (1, 2, 3)) / 3.0   # (the metal's body: its shadow, middle
                # and light; the deepest step is near black and the glint near white for every metal by design)
                if worst is None or dE < worst[0]: worst = (dE, g1, g2)
        out.append(('grades-apart', 'PASS' if worst[0] >= 20 else 'FAIL', f'{kind}: the closest grades {worst[1]} and {worst[2]}, delta E {worst[0]:.1f} on average over '
                    'the shadow, middle and light steps (want 20+)'))
    for kind in ('axe', 'pick', 'hoe', 'can'):   # (every step of the metal used: 4-5 value steps on the head, P1e r2 critic)
        base = set(GRADES_V2['tin' if kind == 'can' else 'iron']); a = icons[kind]
        used = {tuple(int(x) for x in p[:3]) for p in a[a[..., 3] > 0]} & base
        out.append(('icon-steps', 'PASS' if len(used) >= 4 else 'FAIL', f'{kind}: {len(used)} of the metal\'s five value steps on the head (want 4+)'))
    js = js_table()
    if js is not None:
        bad = [g for g in GRADES_V2 if js.get(g) != GRADES_V2[g]] + [g for g in js if g not in GRADES_V2]
        out.append(('grades-v2-sync', 'PASS' if not bad else 'FAIL', f'GRADES_V2 here and src/toolfx.js METAL_V2: {len(GRADES_V2)} grades, '
                    + ('the same' if not bad else f'differ on {bad}')))
    else: out.append(('grades-v2-sync', 'FAIL', 'src/toolfx.js has no METAL_V2'))
    return out

def label(im, text, xy, col=(236, 230, 210, 255)): ImageDraw.Draw(im).text(xy, text, fill=col)

def side_by_side(old_png, new, title):
    """a judge sheet of the round before (its own png) beside this round's"""
    old = Image.open(old_png).convert('RGBA'); out = Image.new('RGBA', (old.width + new.width + 30, max(old.height, new.height) + 22), (24, 22, 20, 255))
    label(out, title, (4, 4)); label(out, 'old (round 1)', (4, 16)); label(out, 'new (round 2)', (old.width + 26, 16))
    out.alpha_composite(old, (0, 28)); out.alpha_composite(new, (old.width + 22, 28)); return out

def sheet_today_new(icons, today_dir, names=('today', 'new'), title=None):
    """today's icons against the new ones, each on the slot at 1x (as the toolbar shows them), 2x and 4x"""
    rows = []
    for kind in FILES:
        old = np.array(Image.open(os.path.join(today_dir, FILES[kind] + '.png')).convert('RGBA'))
        cells = [on_slot(old, 1), on_slot(icons[kind], 1), on_slot(old, 2), on_slot(icons[kind], 2), on_slot(old, 4), on_slot(icons[kind], 4)]
        hgt = max(c.height for c in cells) + 16; row = Image.new('RGBA', (sum(c.width + 10 for c in cells) + 90, hgt), (24, 22, 20, 255))
        label(row, kind, (4, 4)); x = 90
        for j, c in enumerate(cells):
            row.alpha_composite(c, (x, 14)); label(row, names[j % 2] + ' %dx' % (1, 1, 2, 2, 4, 4)[j], (x, 2)); x += c.width + 10
        rows.append(row)
    out = Image.new('RGBA', (max(r.width for r in rows), sum(r.height + 6 for r in rows) + 20), (24, 22, 20, 255))
    label(out, title or 'P1e: the 32 px icons, today (phase 1a) against style 2, on the inventory slot at 1x (the art at 32 px), 2x and 4x', (4, 4)); y = 20
    for r in rows: out.alpha_composite(r, (0, y)); y += r.height + 6
    return out

def sheet_grades(icons):
    """every tool in every grade the game gives it, as the game recolours it (gradeIcon), on the slot at 1x and 2x"""
    rows = []
    for kind in FILES:
        grades = TIER.get(kind, [WEAPON_GRADE.get(kind) or 'oak'])
        cells = []
        for g in grades:
            a = regrade(icons[kind], kind, g); cells.append((g, on_slot(a, 1), on_slot(a, 2)))
        row = Image.new('RGBA', (90 + sum(c[1].width + c[2].width + 24 for c in cells), max(c[2].height for c in cells) + 18), (24, 22, 20, 255))
        label(row, kind, (4, 4)); x = 90
        for g, c1, c2 in cells:
            label(row, g, (x, 2)); row.alpha_composite(c1, (x, 16)); row.alpha_composite(c2, (x + c1.width + 6, 16)); x += c1.width + c2.width + 24
        rows.append(row)
    out = Image.new('RGBA', (max(r.width for r in rows), sum(r.height + 6 for r in rows) + 20), (24, 22, 20, 255))
    label(out, 'P1e: every tool in every grade the game gives it (src/econ.js TOOL_TIER, the rod\'s levels, the weapons\' own metals), recoloured as the game does, 1x and 2x', (4, 4)); y = 20
    for r in rows: out.alpha_composite(r, (0, y)); y += r.height + 6
    return out

def sheet_held(kinds=('axe', 'pick', 'hoe'), body='m', outfit=None, hair=None):
    """the held tools in each grade on their hit frames (the engine swaps the iron's five for the grade's by exact colour), the
    four facings, staged on their targets"""
    from pl2x import frame, tool_layers, stage, TOX, CLIPS
    rows = []
    for kind in kinds:
        hi = [i for i, t in enumerate(S.SWING_FRAMES[kind]) if t.get('hit')][0]; cells = []
        for g in TIER[kind]:
            ramp = GRADES_V2[g]; panel = Image.new('RGBA', (4 * 112, 160), (78, 74, 52, 255))
            for j, fac in enumerate('SWNE'):
                F, im = frame(body, fac, kind, hi, outfit, hair); b_, l_, f_ = tool_layers(F, im, neutral=False)
                b_ = Image.fromarray(swap(np.array(b_), IRON, ramp), 'RGBA'); f_ = Image.fromarray(swap(np.array(f_), IRON, ramp), 'RGBA')
                st = stage(fac, b_, l_, f_, jolt=1, kind=kind)
                bg = Image.new('RGBA', st.size, (78, 74, 52, 255)); bg.alpha_composite(st)
                panel.alpha_composite(bg.crop((TOX - 8, 20, TOX + 104, 180)), (j * 112, 0))
            label(panel, f'{kind} {g}', (3, 3)); cells.append(panel)
        row = Image.new('RGBA', (sum(c.width + 8 for c in cells), 160), (24, 22, 20, 255)); x = 0
        for c in cells: row.alpha_composite(c, (x, 0)); x += c.width + 8
        rows.append(row)
    out = Image.new('RGBA', (max(r.width for r in rows), sum(r.height + 8 for r in rows) + 20), (24, 22, 20, 255))
    label(out, f'P1e: the held tools in each grade on the hit frame, S W N E, base {body} (the engine\'s grade swap by exact colour)', (4, 4)); y = 20
    for r in rows: out.alpha_composite(r, (0, y)); y += r.height + 8
    return out

def main(judge=None, old=None):
    """old: the round before's judge folder (its icons and sheets, for the old/new sheets)"""
    icons = {k: make(k) for k in FILES}
    if os.environ.get('ICON_OUT'): [Image.fromarray(a, 'RGBA').save(os.path.join(os.environ['ICON_OUT'], FILES[k] + '.png')) for k, a in icons.items()]
    else: [Image.fromarray(a, 'RGBA').save(os.path.join(TWO_D, 'spr', 'hd', FILES[k] + '.png')) for k, a in icons.items()]
    if not judge: return icons
    os.makedirs(judge, exist_ok=True)
    today = os.environ.get('ICONS_TODAY') or next(d for d in (os.path.join(old or judge, 'today'), os.path.join(HERE, 'judge', 'pl2_p1e_tools', 'today'))
                                                  if os.path.isdir(d))   # (today's phase-1a icons, kept in round 1's folder)
    sheet_today_new(icons, today).save(os.path.join(judge, 'icons_today_new.png'))
    gr = sheet_grades(icons); gr.save(os.path.join(judge, 'icons_grades.png'))
    held = {b_: sheet_held(body=b_) for b_ in ('m', 'f')}
    for b_, im in held.items(): im.save(os.path.join(judge, f'held_grades_{b_}.png'))
    if old:   # (P1e r2: the round before against this one)
        sheet_today_new(icons, old, ('old', 'new'), 'P1e r2: the 32 px icons, round 1 against round 2, on the slot at 1x, 2x and 4x').save(os.path.join(judge, 'icons_old_new.png'))
        side_by_side(os.path.join(old, 'icons_grades.png'), gr, 'P1e r2: every grade, round 1 (the 1x game\'s METAL2) against round 2 (METAL_V2)').save(os.path.join(judge, 'icons_grades_old_new.png'))
        for b_, im in held.items():
            side_by_side(os.path.join(old, f'held_grades_{b_}.png'), im, f'P1e r2: the held tools in each grade on the hit frame, base {b_}').save(os.path.join(judge, f'held_grades_{b_}_old_new.png'))
    rows = checks(icons)
    with open(os.path.join(judge, 'icons_check.txt'), 'w') as f: f.write('\n'.join(f'{v} {k}: {d}' for k, v, d in rows) + '\n')
    for k in FILES: Image.fromarray(icons[k], 'RGBA').save(os.path.join(judge, FILES[k] + '.png'))
    return icons

if __name__ == '__main__':
    main(sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == 'judge' else None, sys.argv[3] if len(sys.argv) > 3 else None)
