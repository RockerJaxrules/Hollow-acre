"""The tools' 32 px inventory icons in style 2 (P1 step 4, P1e): close-ups of the same designs the player holds (style2x's
TOOL_HEADS and HELD profiles), cropped to the head and the upper handle (LESSONS 1a-TOOLS), drawn with style 2's renderer: the
bold outline, the shared light from the top left, the tool's own materials (the wood's grain and leather wrap, the metal's
edge glint). Every icon is 64x64 (the 2x art of a 32 px icon) in the game's tool palette:
  - the axe, pick and hoe in the iron's five steps (TOOL_PAL s b m l e): the game recolours them per grade at run time
    (src/toolfx.js gradeIcon: the greys ranked by lightness onto the grade's ramp);
  - the can in tin's greens (its first grade; the game recolours its greens);
  - the rod in the bamboo's ramp (its first level; the game recolours its wood);
  - the weapons in their own metal (benches.js: the sickle copper, the machete iron, the forged blade steel; the club oak).

  python3 icons2x.py              -> spr/hd/icon32_<tool>.png
  python3 icons2x.py judge DIR    -> also DIR/icons_today_new.png, DIR/icons_grades.png and the checks (icons_check.txt)
"""
import os, sys, math, colorsys
os.environ.setdefault('ART2X_H', '168')
import numpy as np
from PIL import Image, ImageDraw
import pl2x
pl2x.setup()
S = pl2x.S; X2 = S.X2
from player2x import H, W, PX, PY, poly_mask, cap_mask, ell_mask, n_cap, n_dome, Part

HERE = os.path.dirname(os.path.abspath(__file__))
TWO_D = os.path.normpath(os.path.join(HERE, '..', '..'))
TP = pl2x.TOOL_PAL
OX, OY = 16, 16   # where the 64x64 icon sits in the render canvas
SLOT = (0x3a, 0x24, 0x14)   # the inventory slot's background (src/econ.js .slot), and its frame's rings
SLOT_RING = ((0x1a, 0x0e, 0x06), (0x8a, 0x5a, 0x2a), (0x5a, 0x38, 0x18))
# the grades as the game draws them in 2x (src/toolfx.js: METAL, then METAL2 over it; read only)
IRON = [TP[k] for k in 'sbmle']
GRADES = {'iron': IRON,
          'rust': [(36, 12, 12), (72, 22, 18), (110, 36, 24), (148, 60, 34), (190, 104, 62)],
          'copper': [(96, 44, 28), (150, 74, 44), (206, 112, 70), (240, 160, 118), (255, 218, 190)],
          'steel': [(20, 26, 44), (38, 52, 80), (72, 94, 132), (132, 160, 204), (250, 252, 255)],
          'glass': [(4, 10, 12), (8, 28, 30), (18, 58, 60), (64, 160, 150), (220, 255, 244)],
          'tin': [(30, 54, 40), (52, 86, 64), (84, 120, 92), (128, 162, 132), (214, 230, 216)]}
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
    def draw(s, centre=True):
        """the icon: the render, cut to a 64x64 window centred on what it drew"""
        a = np.array(S.bolden(X2.render(s.parts, [], [], bold=True)))
        if not centre: return a[OY:OY + 64, OX:OX + 64]
        ys, xs = np.nonzero(a[..., 3] > 0); cx, cy = (xs.min() + xs.max() + 1) // 2, (ys.min() + ys.max() + 1) // 2
        x0, y0 = max(0, cx - 32), max(0, cy - 32); out = np.zeros((64, 64, 4), np.uint8); c = a[y0:y0 + 64, x0:x0 + 64]
        out[:c.shape[0], :c.shape[1]] = c; return out

def haft(I, b0, b1, r0, r1, z=10.0, wrap=True, grain=True):
    """a wooden haft from its butt (b0) to its head end (b1): lit on the light's side, the grain's streaks, a leather wrap at the butt"""
    m = cap_mask(b0, b1, r0, r1); L = math.dist(b0, b1); ex, ey = (b1[0] - b0[0]) / L, (b1[1] - b0[1]) / L
    sa = (PX - b0[0]) * ex + (PY - b0[1]) * ey; sd = (PX - b0[0]) * ey - (PY - b0[1]) * ex
    pat = np.zeros((H, W), int)
    if grain: pat = np.where(m & ((np.floor(sa * 0.6) % 5) < 1) & (sd > 0.3), -1, pat)
    if wrap: pat = np.where(m & (sa < 11), np.where(np.floor(sa) % 3 == 0, -3, -2), pat)
    I.add('haft', m, 's2_wood', n_cap(b0, b1, r0, r1, 0.9), z, pattern=pat)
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
        elif sh == 'cap': (a0, b0), (a1, b1), r0, r1 = geo; m = cap_mask(P(a0, b0), P(a1, b1), r0 * k, r1 * k)
        else: (a0, b0), ra, rb = geo; c = P(a0, b0); m = ell_mask(c[0], c[1], ra * k, rb * k)
        pat = None; nm = n_dome(m, R=2.4 * k, f=0.9) if mat == 's2_steel' else n_dome(m, R=1.8 * k, f=0.9)
        if mat == 's2_steel' and H_.get('edge'):
            from scipy import ndimage as ndi
            ring = m & ~ndi.binary_erosion(m, iterations=1); pat = np.where(ring, 1, 0)
        if name == 'blade' and H_.get('flat'): nm = np.stack([np.full((H, W), -0.3), np.full((H, W), -0.4), np.ones((H, W))]) * m
        if name == 'grip':
            pat = np.where(m, -1, 0) if H_.get('dark_grip') else None
            ex, ey = ux, uy; sa = (PX - gx) * ex + (PY - gy) * ey   # (the grip's leather wrap: bands)
            pat = np.where(m & (np.floor(sa / k) % 2 == 0), -2, pat if pat is not None else 0)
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

def make(kind):
    """one tool's icon (64x64 RGBA array) in its base grade"""
    if kind == 'axe': a = side_tool('axe', (8, 58), 50, 42, 2.4).draw()
    elif kind == 'pick': a = side_tool('pick', (8, 58), 47, 44, 3.7).draw()
    elif kind == 'hoe': a = side_tool('hoe', (9, 58), 52, 38, 3.4).draw()
    if kind in ('axe', 'pick', 'hoe'): a = swap(a, [IRON[0]], [IRON[1]])   # (no deepest step: the game's run-time regrade passes it over, so
    # it stayed iron on the steel and glass icons)
    elif kind == 'can':
        I = held_tool('can', (24, 17), -90, 2.4)   # (an arched carrying handle over its back, as a can's icon has)
        ring = ell_mask(OX + 29, OY + 16, 10.5, 8.5) & ~ell_mask(OX + 29, OY + 16, 7.2, 5.2) & (PY < OY + 19)
        I.add('canhandle2', ring, 's2_steel', n_dome(ring, R=2.0, f=0.9), 9.5); a = I.draw()
        a = swap(a, [IRON[4]], [IRON[3]])   # (its brightest step a light one: the game regrades the can's greens, and tin's palest is too grey)
        a = swap(a, IRON, GRADES['tin'])
        a[..., :3] = np.where((a[..., 3:4] > 0) & np.all(a[..., :3] == TP['K'], -1, keepdims=True), np.array(GRADES['tin'][0]) // 2, a[..., :3])
    elif kind == 'rod': a = rod_icon()
    elif kind == 'club': a = held_tool('club', (10, 55), 47, 2.45).draw()
    elif kind == 'sickle': a = held_tool('sickle', (11, 56), 52, 2.3).draw(); a = swap(a, IRON, GRADES['copper'])
    elif kind == 'machete': a = held_tool('machete', (9, 56), 46, 2.35).draw()
    elif kind == 'blade': a = held_tool('blade', (10, 56), 45, 2.5).draw(); a = swap(a, IRON, GRADES['steel'])
    return a

def regrade(a, kind, grade):
    """the game's run-time recolour of a tool's icon for a grade (src/toolfx.js gradeIcon, 2x): the metal's greys (the can's greens,
    the rod's wood) ranked by lightness onto the grade's five steps"""
    if kind not in TIER or (grade == 'iron') or (kind == 'can' and grade == 'tin'): return a
    def pick(r, g, b):
        h, s_, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255); h *= 360
        if kind == 'can': return 80 < h < 170 and s_ > .15 and v > .05
        if kind == 'rod': return 15 < h < 45 and s_ > .3 and v > .2
        return s_ < .21 and v > .28
    cols = {}
    for c in {tuple(int(x) for x in p[:3]) for p in a[a[..., 3] > 0]}:
        if pick(*c): cols[c] = .3 * c[0] + .59 * c[1] + .11 * c[2]
    if not cols: return a
    lo, hi = min(cols.values()), max(cols.values()); ramp = rod_ramp(ROD_NAMES.index(grade) + 1) if kind == 'rod' else GRADES[grade]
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
    out = []; allowed_fixed = {TP[k] for k in 'KDMLghi'} | {(236, 236, 230), (236, 232, 224), (200, 60, 44)}
    for kind, a in icons.items():
        al = a[..., 3] > 0; ys, xs = np.nonzero(al); w, h = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        mg = min(xs.min(), ys.min(), 63 - xs.max(), 63 - ys.max())
        out.append(('icon-size', 'PASS' if max(w, h) >= 48 and mg >= 1 else 'FAIL', f'{kind}: {w}x{h} px of the 64 (want 48+ on its long side, 1+ px of margin: {mg})'))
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
            ramp = set(rod_ramp(ROD_NAMES.index(gr) + 1)) if kind == 'rod' else set(GRADES.get(gr, IRON)) if gr in GRADES else set()
            extra = {c for c in cols if c not in ramp and c not in allowed_fixed and c != tuple(np.array(GRADES['tin'][0]) // 2)}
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
    return out

def label(im, text, xy, col=(236, 230, 210, 255)): ImageDraw.Draw(im).text(xy, text, fill=col)

def sheet_today_new(icons, today_dir):
    """today's icons against the new ones, each on the slot at 1x (as the toolbar shows them), 2x and 4x"""
    rows = []
    for kind in FILES:
        old = np.array(Image.open(os.path.join(today_dir, FILES[kind] + '.png')).convert('RGBA'))
        cells = [on_slot(old, 1), on_slot(icons[kind], 1), on_slot(old, 2), on_slot(icons[kind], 2), on_slot(old, 4), on_slot(icons[kind], 4)]
        hgt = max(c.height for c in cells) + 16; row = Image.new('RGBA', (sum(c.width + 10 for c in cells) + 90, hgt), (24, 22, 20, 255))
        label(row, kind, (4, 4)); x = 90
        for j, c in enumerate(cells):
            row.alpha_composite(c, (x, 14)); label(row, ('today ' if j % 2 == 0 else 'new ') + '%dx' % (1, 1, 2, 2, 4, 4)[j], (x, 2)); x += c.width + 10
        rows.append(row)
    out = Image.new('RGBA', (max(r.width for r in rows), sum(r.height + 6 for r in rows) + 20), (24, 22, 20, 255))
    label(out, 'P1e: the 32 px icons, today (phase 1a) against style 2, on the inventory slot at 1x (the art at 32 px), 2x and 4x', (4, 4)); y = 20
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
            ramp = GRADES[g]; panel = Image.new('RGBA', (4 * 112, 160), (78, 74, 52, 255))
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

def main(judge=None):
    icons = {k: make(k) for k in FILES}
    if os.environ.get('ICON_OUT'): [Image.fromarray(a, 'RGBA').save(os.path.join(os.environ['ICON_OUT'], FILES[k] + '.png')) for k, a in icons.items()]
    else: [Image.fromarray(a, 'RGBA').save(os.path.join(TWO_D, 'spr', 'hd', FILES[k] + '.png')) for k, a in icons.items()]
    if not judge: return icons
    os.makedirs(judge, exist_ok=True)
    today = os.environ.get('ICONS_TODAY', os.path.join(judge, 'today'))
    sheet_today_new(icons, today).save(os.path.join(judge, 'icons_today_new.png'))
    sheet_grades(icons).save(os.path.join(judge, 'icons_grades.png'))
    for b_ in ('m', 'f'): sheet_held(body=b_).save(os.path.join(judge, f'held_grades_{b_}.png'))
    rows = checks(icons)
    with open(os.path.join(judge, 'icons_check.txt'), 'w') as f: f.write('\n'.join(f'{v} {k}: {d}' for k, v, d in rows) + '\n')
    for k in FILES: Image.fromarray(icons[k], 'RGBA').save(os.path.join(judge, FILES[k] + '.png'))
    return icons

if __name__ == '__main__':
    main(sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == 'judge' else None)
