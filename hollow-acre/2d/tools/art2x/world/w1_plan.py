"""w1_plan: the drawn plan for W1 (LAYOUT_PLAN.md), in judge/world_w1/.

    python3 w1_plan.py <today's map paper png> <out dir>

plan_layout.png    the plan drawn over today's map paper (dimmed): districts with terrain edges, the hub, the roads kept,
                   bent and added, the anchors kept, the landmarks and the new points of interest, a legend.
plan_mapscreen_mock.png  the new map screen's look, drawn in pixels on the farm, the Crossroads and the town: parchment
                   in a timber frame, district fields, canopy masses, water ribbons, inked roads, place icons, banner names,
                   Grandpa's notes, the compass, the fog's edge.
The paper's frame is today's (map366.js): 34 px pad, 2.4 px a pace, from x -310, z -200.
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'px'))
import types
for _m in ('fontTools', 'fontTools.fontBuilder', 'fontTools.pens', 'fontTools.pens.ttGlyphPen'):   # only the TTF build needs it
    if _m not in sys.modules:
        try:
            __import__(_m)
        except ImportError:
            mod = types.ModuleType(_m)
            mod.FontBuilder = mod.TTGlyphPen = None
            sys.modules[_m] = mod
from pixfont import G as GLYPH

PAD, SC, X0, Z0 = 34, 2.4, -310, -200
P = lambda x, z: (PAD + (x - X0) * SC, PAD + (z - Z0) * SC)


def text(im, s, x, y, col, k=1, shadow=(20, 12, 8), bold=False):
    """the game's own pixel font (tools/px/pixfont.py), drawn glyph by glyph at a whole scale"""
    d = ImageDraw.Draw(im)
    cx = x
    for ch in s:
        g = GLYPH.get(ch) or GLYPH.get(ch.upper())
        if ch == ' ' or g is None:
            cx += 4 * k
            continue
        w = max(len(r) for r in g)
        for j, row in enumerate(g):
            for i, c in enumerate(row):
                if c == '#':
                    for dx in range(2 if bold else 1):
                        if shadow:
                            d.rectangle((cx + (i + dx) * k + k, y + j * k + k, cx + (i + dx + 1) * k - 1 + k, y + (j + 1) * k - 1 + k), fill=shadow)
                        d.rectangle((cx + (i + dx) * k, y + j * k, cx + (i + dx + 1) * k - 1, y + (j + 1) * k - 1), fill=col)
        cx += (w + 1 + (1 if bold else 0)) * k
    return cx


def text_w(s, k=1, bold=False):
    w = 0
    for ch in s:
        g = GLYPH.get(ch) or GLYPH.get(ch.upper())
        w += 4 * k if (ch == ' ' or g is None) else (max(len(r) for r in g) + 1 + (1 if bold else 0)) * k
    return w


def blob(cx, cz, rx, rz, seed, n=40, wob=.18):
    rng = np.random.RandomState(seed)
    ph = rng.rand(4) * 6
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi
        r = 1 + wob * (math.sin(a * 3 + ph[0]) * .6 + math.sin(a * 5 + ph[1]) * .3 + math.sin(a * 2 + ph[2]) * .5)
        pts.append(P(cx + math.cos(a) * rx * r, cz + math.sin(a) * rz * r))
    return pts


DISTRICTS = [   # name, centre, radii, colour, label at
    ('HOLLOW ACRE', (-12, -4), (40, 30), (120, 150, 70), (-40, -30)),
    ('MARROW HOLLOW', (47, 2), (30, 40), (196, 150, 90), (30, 30)),
    ('THE EAST ROAD', (150, -12), (70, 34), (70, 110, 60), (120, -44)),
    ('WICKHAM AND THE RIVER', (110, 70), (80, 40), (90, 140, 170), (70, 100)),
    ('THE NORTH', (-60, -130), (240, 60), (150, 150, 150), (-110, -170)),
    ('THE WEST', (-200, 60), (100, 140), (170, 120, 90), (-290, 80)),
    ('THE SOUTH', (40, 250), (190, 150), (210, 180, 90), (-30, 330)),
]
HUB = (16, 2)
ANCHORS = [(0, -9.4), (-30, 24.5), (-57, 1), (-24.5, -2.8), (-35, 12.4), (66.6, -37.2), (15, 5.5), (108, 14), (147, -30),
           (186, 16), (123, 53), (90, 49.5), (47, 72), (-25, 70), (20, 100), (-26, 88), (-140, -17), (-232, -27), (-292, -10.6),
           (-205, 52), (-176, 48), (-200, 193), (-236, 226), (-26, 196), (44, 150), (140, 205), (132, 207), (140, 246),
           (150, -150), (168, -139), (-30, -128), (-20, -104), (-215, -125), (-238, -98), (63.6, 375.6), (4.25, 334.4),
           (15, 185.5), (15, 287.5)]
LANDMARKS = [('water tower', (52, 4)), ('the lookout', (150, -150)), ('the falls', (-12, -40)), ('drowned steeple', (132, 207)),
             ('the dam', (140, 246)), ('windpump', (63.6, 375.6)), ('hollow tree', (108, 14)), ('maze watchtower (new)', (-26, 186)),
             ('station water tank (new)', (13, 0)), ('quarry crane (new)', (150, -34)), ("Old Marrow's chimneys", (-34, -122)),
             ('the Pine Rest sign', (-131, -11)), ('the white birches', (-215, -130)), ("Greyfield's chimney", (-205, 46))]
NEW_PATHS = {   # the seven new footpaths (dotted); closed at first marked with a gate
    'falls stair (closed at first)': [(-6, -14), (-10, -30), (-14, -48), (-20, -70), (-22, -100)],
    'ridge trail': [(-215, -98), (-150, -92), (-90, -96), (-30, -100), (40, -96), (100, -110), (150, -140)],
    'Fen boardwalk (closed at first)': [(-200, 70), (-210, 120), (-205, 160), (-200, 190)],
    'towpath': [(118, 58), (95, 75), (70, 92), (40, 100), (22, 102)],
    'dam walk (closed at first)': [(122, 178), (135, 230), (140, 246), (160, 250)],
    'hedgerow lane': [(20, 300), (0, 280), (-20, 250), (-26, 212)],
    'lake path': [(170, 8), (178, 36), (200, 32), (206, 6), (190, -4)],
}
CLOSED = {'falls stair (closed at first)', 'Fen boardwalk (closed at first)', 'dam walk (closed at first)'}
BENT = [  # roads re-routed to follow the ground (their ends unchanged)
    [(-74, -6), (-100, -12), (-130, -4), (-160, -14), (-200, -6), (-240, -18), (-292, -10)],                  # Route 9 West
    [(146, -24), (140, -60), (156, -95), (148, -125), (150, -150)],                                              # Lookout Road
    [(-150, -6), (-170, 20), (-196, 40), (-205, 60)],                                                            # Greyfield lane
    [(-205, 62), (-190, 110), (-212, 150), (-200, 190)],                                                         # the Fen road
    [(20, 130), (60, 150), (95, 170), (122, 178)],                                                               # to the reservoir
]
POIS = [(-110, 4), (-180, -24), (-240, 0), (-120, 40), (-60, 60), (-100, 90), (-260, 140), (-150, 160), (60, 300),
        (120, 320), (-40, 360), (160, 360), (-80, 230), (90, 120), (180, 110), (70, -80), (-100, -60), (-170, -60),
        (200, -80), (-40, 120), (100, -20), (30, 60)]


def plan_layout(paper, out):
    base = Image.open(paper).convert('RGB')
    a = np.asarray(base).astype(float)
    g = a.mean(-1, keepdims=True)
    dimmed = (a * .35 + g * .25 + 30).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(dimmed).convert('RGBA')
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for i, (name, c, r, col, lab) in enumerate(DISTRICTS):
        pts = blob(c[0], c[1], r[0], r[1], seed=i + 3)
        d.polygon(pts, fill=col + (70,))
        d.line(pts + [pts[0]], fill=(40, 26, 16, 230), width=3)
    im.alpha_composite(ov)
    d = ImageDraw.Draw(im)
    for pts in BENT:
        q = [P(*p) for p in pts]
        d.line(q, fill=(30, 20, 12), width=7)
        d.line(q, fill=(236, 200, 140), width=4)
    for name, pts in NEW_PATHS.items():
        q = [P(*p) for p in pts]
        for k in range(len(q) - 1):
            (x0, y0), (x1, y1) = q[k], q[k + 1]
            L = math.hypot(x1 - x0, y1 - y0)
            for t in np.arange(0, L, 9):
                xa, ya = x0 + (x1 - x0) * t / L, y0 + (y1 - y0) * t / L
                d.rectangle((xa - 2, ya - 2, xa + 2, ya + 2), fill=(30, 20, 12))
                d.rectangle((xa - 1, ya - 1, xa + 1, ya + 1), fill=(250, 244, 220))
        if name in CLOSED:
            xm, ym = q[len(q) // 2]
            d.rectangle((xm - 6, ym - 6, xm + 6, ym + 6), fill=(140, 30, 24), outline=(20, 10, 8))
            d.line((xm - 4, ym - 4, xm + 4, ym + 4), fill=(250, 230, 200), width=2)
            d.line((xm - 4, ym + 4, xm + 4, ym - 4), fill=(250, 230, 200), width=2)
    for (x, z) in ANCHORS:
        px, py = P(x, z)
        d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=(250, 246, 236), outline=(20, 12, 8), width=2)
    for (x, z) in POIS:
        px, py = P(x, z)
        d.polygon([(px, py - 6), (px + 6, py), (px, py + 6), (px - 6, py)], fill=(120, 200, 220), outline=(16, 20, 30))
    for name, (x, z) in LANDMARKS:
        px, py = P(x, z)
        star = [(px + 9 * math.cos(-math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else .45),
                 py + 9 * math.sin(-math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else .45)) for k in range(10)]
        d.polygon(star, fill=(246, 196, 70), outline=(30, 18, 8))
        text(im, name, int(px + 11), int(py - 4), (250, 226, 160), k=1)
    hx_, hy_ = P(*HUB)
    d.ellipse((hx_ - 16, hy_ - 16, hx_ + 16, hy_ + 16), outline=(250, 120, 60), width=4)
    text(im, 'THE CROSSROADS (HUB)', int(hx_ + 20), int(hy_ + 8), (255, 170, 110), k=2, bold=True)
    for (name, c, r, col, lab) in DISTRICTS:
        px, py = P(*lab)
        text(im, name, int(px), int(py), (255, 250, 236), k=2, bold=True)
    # the legend
    lw, lh = 470, 250
    L = Image.new('RGBA', (lw, lh), (34, 24, 16, 235))
    dl = ImageDraw.Draw(L)
    dl.rectangle((0, 0, lw - 1, lh - 1), outline=(140, 100, 60), width=3)
    y = 12
    text(L, 'W1 LAYOUT PLAN (over today\'s map)', 12, y, (250, 226, 160), k=2, bold=True)
    rows = [('district: one natural edge, one landmark, one secret', 'dist'), ('road bent to follow the ground (ends kept)', 'road'),
            ('new footpath', 'path'), ('closed at first: opens later', 'gate'), ('anchor kept exactly (quest, story, save)', 'anchor'),
            ('landmark seen from the next district', 'star'), ('new point of interest (fill the empty runs)', 'poi')]
    y += 34
    for label_, kind in rows:
        if kind == 'dist':
            dl.rectangle((14, y, 40, y + 14), fill=(120, 150, 70, 160), outline=(40, 26, 16), width=2)
        elif kind == 'road':
            dl.line((14, y + 7, 40, y + 7), fill=(30, 20, 12), width=7)
            dl.line((14, y + 7, 40, y + 7), fill=(236, 200, 140), width=4)
        elif kind == 'path':
            for xx in (16, 25, 34):
                dl.rectangle((xx - 2, y + 5, xx + 2, y + 9), fill=(30, 20, 12))
                dl.rectangle((xx - 1, y + 6, xx + 1, y + 8), fill=(250, 244, 220))
        elif kind == 'gate':
            dl.rectangle((21, y + 1, 33, y + 13), fill=(140, 30, 24), outline=(20, 10, 8))
        elif kind == 'anchor':
            dl.ellipse((23, y + 3, 31, y + 11), fill=(250, 246, 236), outline=(20, 12, 8), width=2)
        elif kind == 'star':
            dl.polygon([(27, y), (30, y + 5), (36, y + 6), (31, y + 10), (33, y + 15), (27, y + 12), (21, y + 15), (23, y + 10), (18, y + 6), (24, y + 5)], fill=(246, 196, 70), outline=(30, 18, 8))
        elif kind == 'poi':
            dl.polygon([(27, y + 1), (33, y + 7), (27, y + 13), (21, y + 7)], fill=(120, 200, 220), outline=(16, 20, 30))
        text(L, label_, 50, y + 3, (240, 230, 210), k=1)
        y += 26
    im.alpha_composite(L, (im.width - lw - 40, im.height - lh - 40))
    im.convert('RGB').save(os.path.join(out, 'plan_layout.png'))


# ---------------------------------------------------------------- the map screen mock (pixels, 4 px a pace, then shown at 2x)
def icon(kind):
    """small place icons, outlined and lit from the top left (the sprites' rules)"""
    O = (26, 16, 12)
    I = Image.new('RGBA', (22, 22), (0, 0, 0, 0))
    d = ImageDraw.Draw(I)
    if kind == 'shack':
        d.polygon([(2, 9), (11, 3), (20, 9)], fill=(58, 54, 62), outline=O)
        d.rectangle((4, 9, 18, 18), fill=(110, 108, 112), outline=O)
        d.rectangle((9, 12, 12, 18), fill=(48, 44, 52))
        d.line((4, 10, 4, 17), fill=(150, 146, 142))
        d.rectangle((14, 5, 16, 7), fill=(20, 16, 20))
    elif kind == 'church':
        d.rectangle((3, 10, 18, 19), fill=(186, 176, 150), outline=O)
        d.polygon([(2, 10), (10, 5), (19, 10)], fill=(82, 60, 66), outline=O)
        d.rectangle((8, 1, 12, 10), fill=(196, 186, 160), outline=O)
        d.polygon([(7, 2), (10, -3), (13, 2)], fill=(82, 60, 66), outline=O)
        d.rectangle((9, 13, 11, 19), fill=(60, 40, 30))
    elif kind == 'tower':
        d.ellipse((4, 1, 17, 9), fill=(120, 130, 136), outline=O)
        d.rectangle((5, 4, 16, 8), fill=(110, 120, 128))
        d.line((6, 9, 4, 20), fill=O, width=2)
        d.line((15, 9, 17, 20), fill=O, width=2)
        d.line((5, 14, 16, 14), fill=O)
    elif kind == 'station':
        d.rectangle((2, 12, 19, 16), fill=(150, 110, 70), outline=O)
        d.polygon([(1, 12), (10, 6), (20, 12)], fill=(120, 40, 40), outline=O)
        d.ellipse((14, 2, 20, 8), fill=(80, 84, 92), outline=O)
        d.line((2, 19, 19, 19), fill=O, width=2)
    elif kind == 'grave':
        for x in (3, 9, 15):
            d.rectangle((x, 9, x + 4, 17), fill=(150, 148, 150), outline=O)
            d.line((x + 1, 10, x + 1, 15), fill=(196, 194, 190))
    elif kind == 'store':
        d.rectangle((2, 8, 19, 19), fill=(150, 80, 60), outline=O)
        d.rectangle((2, 5, 19, 8), fill=(220, 200, 150), outline=O)
        d.rectangle((5, 11, 9, 15), fill=(250, 220, 140))
        d.rectangle((12, 12, 15, 19), fill=(60, 40, 30))
    return I


def tree_icon(kind):
    I = Image.new('RGBA', (9, 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(I)
    O = (22, 16, 12)
    if kind == 'pine':
        d.polygon([(4, 0), (8, 7), (0, 7)], fill=(36, 64, 48), outline=O)
        d.line((2, 6, 4, 2), fill=(70, 100, 66))
        d.rectangle((3, 8, 5, 9), fill=(70, 46, 30))
    else:
        c = (186, 84, 38) if kind == 'russet' else (92, 108, 46)
        d.ellipse((0, 0, 8, 7), fill=c, outline=O)
        d.point([(2, 2), (3, 2), (2, 3)], fill=tuple(min(255, v + 50) for v in c))
        d.rectangle((3, 7, 5, 9), fill=(70, 46, 30))
    return I


def mapscreen_mock(out):
    W, H = 620, 440
    K = 3.2                         # px a pace on the mock
    ox, oz = -78, -66               # the mock's top-left in the world
    Q = lambda x, z: ((x - ox) * K, (z - oz) * K)
    im = Image.new('RGBA', (W, H), (218, 196, 152, 255))
    d = ImageDraw.Draw(im)
    rng = np.random.RandomState(4)
    # paper: darker toward the edge, a coffee ring, fibre flecks in clumps
    a = np.asarray(im).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]
    e = np.clip(1 - np.minimum.reduce([xx, yy, W - xx, H - yy]) / 70, 0, 1)
    a[..., :3] = a[..., :3] * (1 - .25 * e[..., None]) + np.array([-6, -8, -14]) * e[..., None]
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    # districts: flat fields with their own quiet texture
    fields = [((-50, -30), (34, 26), (150, 168, 96)), ((47, 0), (28, 38), (206, 176, 128)), ((-10, 30), (30, 14), (196, 170, 96))]
    for i, (c, r, col) in enumerate(fields):
        pts = [Q(c[0] + math.cos(t) * r[0] * (1 + .12 * math.sin(t * 3 + i)), c[1] + math.sin(t) * r[1] * (1 + .12 * math.sin(t * 5 + i))) for t in np.linspace(0, 2 * math.pi, 48)]
        d.polygon(pts, fill=col, outline=(120, 90, 60))
    # furrows on the corn field
    for z in range(22, 40, 3):
        x0_, y0_ = Q(-34, z)
        x1_, y1_ = Q(14, z)
        d.line((x0_, y0_, x1_, y1_), fill=(170, 140, 74))
    # the woods: canopy masses (rows of small crowns) as walls, thinning inward
    trees = []
    # the woods as walls: crowns packed in staggered rows along the edges, thinning inward
    for (cx, cz, rx, rz, n) in [(-30, -58, 80, 10, 240), (62, -56, 42, 9, 110), (-74, 14, 8, 56, 120), (104, 40, 10, 44, 100)]:
        for k in range(n):
            u = rng.rand() ** 1.6
            x = cx + (rng.rand() - .5) * 2 * rx * (1 if rx > rz else u + .2)
            z = cz + (rng.rand() - .5) * 2 * rz * (1 if rz > rx else u + .2)
            trees.append((z, x, ['pine', 'olive', 'russet', 'olive'][int(rng.rand() * 4)]))
    for z, x, k in sorted(trees):
        px, py = Q(x, z)
        im.alpha_composite(tree_icon(k), (int(px), int(py)))
    d = ImageDraw.Draw(im)
    # water: the creek and the pond as ribbons with a light middle and a dark bank line
    creek = [Q(x, z) for (x, z) in [(-14, -66), (-16, -48), (-22, -20), (-24, -3), (-28, 14), (-30, 22)]]
    d.line(creek, fill=(36, 56, 70), width=9)
    d.line(creek, fill=(70, 120, 140), width=6)
    d.line(creek, fill=(140, 180, 186), width=1)
    pc = Q(-30, 24.5)
    d.ellipse((pc[0] - 26, pc[1] - 16, pc[0] + 26, pc[1] + 16), fill=(70, 120, 140), outline=(36, 56, 70), width=3)
    for k in range(5):
        xx_, yy_ = pc[0] - 16 + k * 7, pc[1] - 6 + (k % 2) * 7
        d.line((xx_, yy_, xx_ + 4, yy_), fill=(150, 190, 190))
    # roads: tan ribbons with dark ink edges (Route 9 and Mill Road wider), the railway black with ties
    def road(pts, w):
        q = [Q(*p) for p in pts]
        d.line(q, fill=(70, 48, 30), width=w + 4)
        d.line(q, fill=(234, 208, 160), width=w)
    road([(-78, -5), (-24, -4), (16, -3), (110, -6)], 9)
    road([(20, -3), (20, 70)], 8)
    road([(0, -9), (-2, -3)], 5)
    road([(40, -3), (40, 30), (64, 30)], 5)
    rl = [Q(15, -2), Q(15, 70)]
    d.line(rl, fill=(26, 20, 18), width=3)
    for z in range(-1, 70, 3):
        a_, b_ = Q(13.5, z), Q(16.5, z)
        d.line((a_[0], a_[1], b_[0], b_[1]), fill=(26, 20, 18))
    # the falls stair (a closed footpath): dashed with a gate mark
    for (x, z) in [(-8, -16), (-10, -24), (-12, -32), (-14, -40), (-16, -48)]:
        px, py = Q(x, z)
        d.rectangle((px - 2, py - 2, px + 2, py + 2), fill=(70, 48, 30))
        d.rectangle((px - 1, py - 1, px + 1, py + 1), fill=(250, 240, 220))
    gx, gy = Q(-12, -34)
    d.rectangle((gx + 6, gy - 5, gx + 16, gy + 5), fill=(140, 30, 24), outline=(26, 16, 12))
    # the town: blocks of roofs a few icons wide
    for (x, z) in [(26, -12), (34, -12), (44, -12), (54, -12), (64, -12), (30, 20), (40, 22), (52, 22), (62, 22), (30, 34), (60, 34)]:
        px, py = Q(x, z)
        d.rectangle((px, py, px + 16, py + 11), fill=(120, 70, 56), outline=(26, 16, 12))
        d.rectangle((px + 1, py + 1, px + 15, py + 4), fill=(150, 92, 70))
    for kind, (x, z) in [('shack', (0, -12)), ('station', (15, 3)), ('church', (50, -32)), ('grave', (62, -40)),
                         ('tower', (52, 2)), ('store', (28, -16))]:
        px, py = Q(x, z)
        im.alpha_composite(icon(kind), (int(px - 11), int(py - 11)))
    # the player and the goal
    px, py = Q(2, -2)
    d.polygon([(px, py - 7), (px + 6, py + 5), (px, py + 2), (px - 6, py + 5)], fill=(250, 240, 200), outline=(26, 16, 12))
    # names: district banners and place tags
    def banner(s, x, y):
        w = text_w(s, 2, True) + 16
        d.polygon([(x - 6, y - 4), (x + w + 6, y - 4), (x + w, y + 8), (x + w + 6, y + 20), (x - 6, y + 20), (x, y + 8)], fill=(122, 40, 32), outline=(40, 16, 12))
        text(im, s, x + 8, y + 1, (250, 236, 200), k=2, bold=True, shadow=(60, 18, 14))
    def tag(s, x, y):
        w = text_w(s, 1)
        d.rectangle((x - 3, y - 2, x + w + 2, y + 10), fill=(246, 232, 196), outline=(90, 62, 40))
        text(im, s, x, y, (50, 32, 20), k=1, shadow=None)
    banner('HOLLOW ACRE', 22, 236)
    banner('MARROW HOLLOW', 300, 300)
    tag("Grandpa's cabin", 205, 160)
    tag('Marrow Halt', 330, 206)
    tag('the church', 405, 74)
    tag('the pond', 100, 316)
    tag('the falls (closed)', 120, 64)
    # Grandpa's notes in the margin, and a red X where something happened
    text(im, "don't go in the corn after dark", 214, 404, (90, 30, 24), k=1, shadow=None)
    xx_, yy_ = Q(-6, 30)
    d.line((xx_ - 6, yy_ - 6, xx_ + 6, yy_ + 6), fill=(150, 26, 20), width=3)
    d.line((xx_ - 6, yy_ + 6, xx_ + 6, yy_ - 6), fill=(150, 26, 20), width=3)
    # the fog's edge on the right: blank paper with the surveyor's hatching past a torn, inked line
    fog = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fog)
    edge = [(540 + 14 * math.sin(y * .05) + 6 * math.sin(y * .17), y) for y in range(0, H + 4, 4)]
    fd.polygon(edge + [(W, H), (W, 0)], fill=(226, 206, 166, 255))
    for k in range(-H, W, 9):
        fd.line((k, 0, k + H, H), fill=(196, 172, 130, 255))
    mask = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask).polygon(edge + [(W, H), (W, 0)], fill=255)
    im.paste(fog, (0, 0), mask)
    d = ImageDraw.Draw(im)
    d.line(edge, fill=(90, 62, 40), width=2)
    # the compass
    cx_, cy_ = 584, 46
    d.ellipse((cx_ - 18, cy_ - 18, cx_ + 18, cy_ + 18), fill=(236, 218, 176), outline=(70, 48, 30), width=2)
    d.polygon([(cx_, cy_ - 16), (cx_ + 5, cy_), (cx_, cy_ + 16), (cx_ - 5, cy_)], fill=(122, 40, 32), outline=(40, 16, 12))
    text(im, 'N', cx_ - 3, cy_ - 31, (60, 30, 20), k=1, shadow=None)
    # the timber frame with iron corners
    fr = Image.new('RGBA', (W + 32, H + 32), (52, 34, 22, 255))
    fd = ImageDraw.Draw(fr)
    for k in range(0, W + 32, 22):
        fd.line((k, 2, k, 13), fill=(40, 26, 16))
        fd.line((k, H + 18, k, H + 29), fill=(40, 26, 16))
    fd.rectangle((0, 0, W + 31, H + 31), outline=(20, 12, 8), width=2)
    fd.rectangle((3, 3, W + 28, 5), fill=(86, 60, 38))
    for (x, y) in [(0, 0), (W + 12, 0), (0, H + 12), (W + 12, H + 12)]:
        fd.rectangle((x, y, x + 19, y + 19), fill=(60, 60, 66), outline=(16, 16, 20), width=2)
        fd.rectangle((x + 7, y + 7, x + 11, y + 11), fill=(120, 120, 126))
    fr.paste(im, (16, 16))
    big = fr.resize((fr.width * 2, fr.height * 2), Image.NEAREST)
    big.convert('RGB').save(os.path.join(out, 'plan_mapscreen_mock.png'))


if __name__ == '__main__':
    paper, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    plan_layout(paper, out)
    mapscreen_mock(out)
