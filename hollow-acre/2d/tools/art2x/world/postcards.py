"""postcards: the valley's set pieces at the game's real 2x scale, in W0's approved style (W1 v3, deliverable b).

    python3 postcards.py <out dir> [names...]

Each postcard is one W0-sized frame: 2560 x 1536 art px (40 x 24 paces, two desktop screens across and two down). The
places and their order follow the new story (docs/STORY_V2.md):
  1 farm      Hollow Acre at golden hour: the farmhouse facing the Acre, the lamp lit, the scarecrow on its post, the corn
  2 falls     the falls off Old Marrow's plateau: the river dropping into spray, the falls stair under its rockfall, the quarry
  3 square    the town square at dusk, laid for the Harvest Supper under strings of lamps, Coyle's store on Main Street
  4 lake      Black Lake at dusk: the drowned spire, Nan's ferry house and dock, lanterns on the north shore
  5 fen       the Fen in mist: boardwalks over black water, white dead trees, lights that move, Greyfield Rest's gate
  6 rim       the drive in: Route 9 cresting the rim, the valley below in haze, the No. 9 on its viaduct
"""
import os, sys, math, copy
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wk import RAMPS, hx, vnoise, hash2, poisson, soft_ellipse, poly, Sprite, ellipse
import ground2x as G
import pc2x as P
import pcsprites as SP
import nature2x as N

W, H = P.PW, P.PH
TILE = 64
HERE = os.path.dirname(os.path.abspath(__file__))
STYLE2 = os.path.join(HERE, '..', 'style2', 'frames')


def tree_seed(x, y):
    return 1000 + int(hash2(int(x), int(y), 99) * 9e6)


def person(card, look, pose, x, y):
    im = Image.open(os.path.join(STYLE2, f'{look}_{pose}.png')).convert('RGBA')
    card.add_img(im, x, y, im.width // 2, im.height - 8, 'person')
    card.sc.shadows.append((int(x) - 18, int(y) - 4, Image.fromarray(soft_ellipse(36, 9, 18, 4.5, 15, 3.6, a=.5), 'RGBA')))


def add_tree(card, kind, x, y, dim=0):
    sd = tree_seed(x, y)
    if kind == 'pine':
        S, meta = N.pine(seed=sd, variant=sd % 3)
    elif kind == 'birch':
        S, meta = SP.birch(sd)
    elif kind in ('dead', 'burnt'):
        S, meta = SP.dead_tree(sd, burnt=kind == 'burnt')
    elif kind == 'bush':
        S, meta = N.bush(seed=sd)
    else:
        S, meta = N.oak(kind, seed=sd)
    if dim:
        import w0
        S = w0.dim(S, dim)
    card.add(S, meta, x, y, 'tree')


def woods_band(card, x0, x1, y0, y1, mix, seed, dens=.55, r=64, dim_back=True):
    """a stand of trees by a loose Poisson disc (never a row), back rows a step darker"""
    pts = poisson(x1 - x0, y1 - y0, r, seed=seed, dens=lambda x, y: dens)
    for (x, y) in sorted(pts, key=lambda p: p[1]):
        X, Y = x0 + x, y0 + y
        k = mix[int(hash2(int(X), int(Y), 7) * len(mix))]
        add_tree(card, k, X, Y, 1 if (dim_back and Y < y0 + (y1 - y0) * .45) else 0)


def corn_stalk(seed, h=None):
    """one corn plant at 2x, as broad as the 2x kit: a 5 px stalk lit on its left; 7-9 blades 6-8 px wide at the base,
    each a polygon arching out and down, lit along its upper edge with a dark underside; the tassel; an ear in its husk.
    Its own seed sets its height, lean, blade count, lengths and droop."""
    from PIL import ImageDraw as _D
    rng = np.random.RandomState(seed % (2 ** 31))
    h = h or int(170 + rng.rand() * 40)
    Wd = 120
    im = Image.new('RGBA', (Wd, h + 10), (0, 0, 0, 0))
    d = _D.Draw(im)
    Lf = [hx(c) for c in ['#3a2a10', '#6e5022', '#9c7830', '#be9840', '#d6b458', '#ead088']]
    St = [tuple(c) for c in RAMPS['straw']]
    cx = Wd // 2
    lean = (rng.rand() - .5) * .08
    top = 18
    d.polygon([(cx - 3 + lean * (h - top), top), (cx + 2 + lean * (h - top), top), (cx + 3, h + 6), (cx - 3, h + 6)], fill=St[2])
    d.line([(cx - 2 + lean * (h - top), top), (cx - 2, h + 6)], fill=St[4], width=2)
    blades = []
    n = 7 + rng.randint(3)
    for k in range(n):
        y0 = top + 14 + k * (h - 60) / n + rng.rand() * 8
        side = -1 if (k + rng.randint(2)) % 2 else 1
        L = 30 + rng.rand() * 22
        lift = 10 + rng.rand() * 12
        sag = 26 + rng.rand() * 16
        w0 = 6 + rng.rand() * 3
        blades.append((y0, side, L, lift, sag, w0))
    for (y0, side, L, lift, sag, w0) in blades:
        bx = cx + lean * (h - y0)
        pts_top, pts_bot = [], []
        for t in np.linspace(0, 1, 14):
            px = bx + side * t * L
            py = y0 - lift * t + sag * t * t
            w = w0 * (1 - t) ** .8 + .6
            pts_top.append((px, py - w / 2))
            pts_bot.append((px, py + w / 2))
        dark = y0 > h * .55
        body = Lf[3] if not dark else Lf[2]
        d.polygon(pts_top + pts_bot[::-1], fill=body, outline=Lf[1])
        d.line(pts_top[:10], fill=Lf[5] if not dark else Lf[4], width=1)
    for k in range(7):          # the tassel
        tx = cx + lean * (h - top) + (k - 3) * 2.2
        d.line([(tx, top), (tx + (k - 3) * .6, top - 10 - abs(3 - k) * -2 - rng.randint(4))], fill=Lf[5] if k % 2 else Lf[4], width=2)
    ey = int(h * .48 + rng.rand() * 14)
    d.ellipse((cx + 2, ey, cx + 11, ey + 26), fill=Lf[4], outline=Lf[1])
    d.line([(cx + 4, ey + 4), (cx + 4, ey + 22)], fill=Lf[5])
    return im


def corn_field(card, region, seed, row=46, col=34):
    """the corn: plants in rows, a little out of line. Rows go in bands of three, lighter and darker by turns (the wind
    lays some bands over so they catch the light); every seventh row is a walk of bare soil; failed plants leave gaps"""
    from PIL import ImageEnhance
    rng = np.random.RandomState(seed)
    x0, y0, x1, y1 = region
    for j, y in enumerate(range(y0, y1, row)):
        if j % 7 == 6:
            continue                                  # a walk between the bands
        off = (j % 2) * col / 2
        band = .8 if (j // 3) % 2 else 1.06
        gap_at = rng.rand() * (x1 - x0) + x0
        for x in np.arange(x0 + off, x1, col):
            X, Y = int(x + (rng.rand() - .5) * 6), int(y + (rng.rand() - .5) * 5)
            if not card.corn_mask(X, Y) or rng.rand() < .07 or abs(X - gap_at) < col * 1.2:
                continue
            im = corn_stalk(int(hash2(X, Y, 11) * 1e6))
            if band != 1:
                a = np.asarray(im).astype(np.float32)
                a[..., :3] *= band
                im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')
            card.add_img(im, X, Y, im.width // 2, im.height - 4, 'corn')


def scarecrow_hollow(seed=0):
    """the Hollow by day: a tall scarecrow on its post, a long burlap coat, a rotten pumpkin for a head, straw at the cuffs,
    its arms hung on the crossbar. Always still."""
    Wd, Ht = 150, 330
    S = Sprite(Wd, Ht)
    x, y = S.grid()
    S.put(SP._rect(x, y, 72, 20, 80, 318), 'wood', np.where(x < 75, 4, 2))
    S.put(SP._rect(x, y, 14, 96, 136, 104), 'wood', np.where(y < 99, 4, 2))
    # the coat hangs from its shoulders on the crossbar: it flares, it is open at the front (the pole and straw show
    # through), its folds run down from the shoulders, one patch, and the hem is torn into uneven tongues
    hem = [(30, 238), (38, 262), (46, 246), (54, 270), (62, 250), (70, 266), (74, 244)]
    hem2 = [(80, 244), (86, 268), (94, 250), (100, 272), (108, 252), (114, 264), (122, 238)]
    left = poly(x, y, [(40, 98), (74, 98), (74, 244)] + hem[::-1] + [(30, 238), (36, 170)])
    right = poly(x, y, [(80, 98), (114, 98), (118, 170), (122, 238)] + hem2[::-1] + [(80, 244)])
    for side, m in ((0, left), (1, right)):
        st = np.where(x < 58, 4, np.where(x > 100, 2, 3)) if side == 0 else np.where(x < 92, 3, 2)
        S.put(m, 'cloth', st)
        for fx in ((46, 60, 68) if side == 0 else (88, 100, 110)):          # folds
            fold = m & (np.abs(x - fx - (y - 100) * (.05 if side == 0 else -.05)) < 1.5) & (y > 112)
            S.put(fold, 'cloth', 1)
    S.put(SP._rect(x, y, 74, 98, 80, 250) & ~left & ~right, 'straw', 3)        # the gap: straw stuffing round the pole
    S.put(SP._rect(x, y, 52, 180, 66, 196), 'rope', 3)                         # a patch
    S.put(SP._rect(x, y, 52, 180, 66, 182) | SP._rect(x, y, 52, 194, 66, 196), 'rope', 1)
    for (x0_, d_) in ((10, 1), (114, -1)):                                     # sleeves hung over the bar, empty
        sl = poly(x, y, [(x0_, 96), (x0_ + 32, 96), (x0_ + 30, 112), (x0_ + 18 + 8 * d_, 136), (x0_ + 4, 128)])
        S.put(sl, 'cloth', np.where(y < 102, 4, 2))
    for k in range(5):
        S.put(SP._rect(x, y, 10 + k * 3 + (0 if k % 2 else 2), 124 + (k % 2) * 6, 12 + k * 3, 140 + (k % 3) * 5), 'straw', 3)
        S.put(SP._rect(x, y, 128 + k * 3, 124 + (k % 2) * 6, 130 + k * 3, 138 + (k % 3) * 6), 'straw', 3)
    S.put(SP._rect(x, y, 44, 150, 112, 156), 'rope', 2)                            # a cord tied round as a belt
    head = (((x - 76) / 30) ** 2 + ((y - 64) / 26) ** 2) <= 1
    S.put(head, 'pumpkin', np.where(x < 68, 3, np.where(x > 88, 1, 2)))
    S.put(head & (np.abs(x - 76) < 2), 'pumpkin', 1)
    S.put(head & ((np.abs(x - 62) < 2) | (np.abs(x - 90) < 2)), 'pumpkin', 1)
    S.put(SP._rect(x, y, 72, 34, 80, 42), 'leaf', 2)
    for ex in (64, 86):
        S.put(poly(x, y, [(ex - 6, 66), (ex + 6, 66), (ex, 56)]), 'pumpkin', 0)
    S.put(poly(x, y, [(62, 78), (90, 78), (86, 84), (66, 84)]), 'pumpkin', 0)
    S.outline(lit_step=None)
    return S, (Wd, Ht, 76, 318)


def mailbox():
    S = Sprite(60, 110)
    x, y = S.grid()
    S.put(SP._rect(x, y, 26, 40, 33, 104), 'wood', np.where(x < 29, 4, 2))
    S.put(SP._rect(x, y, 6, 18, 54, 44), 'iron', np.where(y < 24, 4, np.where(x > 46, 2, 3)))
    S.put(SP._rect(x, y, 6, 14, 54, 20), 'iron', 4)
    S.put(SP._rect(x, y, 50, 6, 54, 26), 'paint', 2)
    S.outline(lit_step=None)
    return S, (60, 110, 30, 102)


def crate(seed=0):
    S = Sprite(110, 100)
    x, y = S.grid()
    S.put(SP._rect(x, y, 8, 30, 102, 92), 'wood', np.where(x < 14, 4, np.where(x > 96, 2, 3)))
    S.put(SP._rect(x, y, 4, 20, 106, 34), 'wood', 4)
    for k in range(4):
        S.put(SP._rect(x, y, 8, 44 + k * 13, 102, 46 + k * 13), 'wood', 2)
    S.put(SP._rect(x, y, 30, 52, 80, 66), 'paper', 4)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(130, 30, 66, 12, 56, 8, a=.45), -10, 80))
    return S, (110, 100, 55, 92)


def grass_decor(card, grassmask, region, seed=0, flowers=True):
    """tufts in drifts, flower patches, ferns, pebbles and mushrooms: the dense small things, gathered, never sprinkled"""
    sc = card.sc
    tufts = {k: [G.tuft(k, seed=k * 7 + s_) for s_ in range(4)] for k in range(4)}
    dfield = vnoise(W, H, 140, seed + 31, wrap=False)
    ok = grassmask & region
    for (x, y) in poisson(W, H, 24, seed=seed + 6, dens=lambda x, y: min(1, max(0, (dfield[int(y), int(x)] - .42) * 3))):
        xi, yi = int(x), int(y)
        if not ok[yi, xi]:
            continue
        S = tufts[int(hash2(xi, yi, 2) * 4)][int(hash2(xi, yi, 3) * 4)]
        sc.decal(S, x - S.w / 2, y - S.h + 2)
    fl = [G.flower(0), G.flower(1)]
    pb = [G.pebble(k) for k in range(3)]
    mu = G.mushrooms()
    for (x, y) in poisson(W, H, 160, seed=seed + 8, dens=lambda x, y: .7):
        xi, yi = int(x), int(y)
        if not ok[yi, xi]:
            continue
        kind = hash2(xi, yi, 9)
        for k in range(3 + int(hash2(xi, yi, 10) * 4)):
            px_, py_ = x + (hash2(xi, k, 11) - .5) * 70, y + (hash2(yi, k, 12) - .5) * 34
            if 0 <= px_ < W - 20 and 0 <= py_ < H - 20 and ok[int(py_), int(px_)]:
                if kind < .45 and flowers:
                    sc.decal(fl[k % 2], px_ - 10, py_ - 26)
                elif kind < .75:
                    sc.decal(pb[k % 3], px_, py_)
                elif kind < .85 and k < 2:
                    sc.decal(mu, px_ - 13, py_ - 18)


# ---------------------------------------------------------------- 1. Hollow Acre at golden hour
def farm():
    card = P.Card()
    ACRE = (1180, 1080, 430, 230)          # the Acre: centre and radii (px)
    POST = (1180, 1010)
    HOUSE = (840, 600)
    lane = [(640, 640), (600, 760), (560, 900), (520, 1100), (470, 1300), (430, 1536)]
    bounds = [(ACRE[0] + math.cos(a) * (ACRE[2] + 40 + 18 * math.sin(a * 3 + 1) + 9 * math.sin(a * 7)),
               ACRE[1] + math.sin(a) * (ACRE[3] + 34 + 12 * math.sin(a * 4 + 2))) for a in np.linspace(0, 2 * math.pi, 64)]
    TILLED = {(i, j) for i in range(16, 26) for j in range(10, 13)} - {(16, 10), (25, 12)}
    TILLED = {(i, j) for i in range(2, 9) for j in range(9, 14)}
    WET = {(i, j) for (i, j) in TILLED if j <= 11}
    layers = [
        ('forest', lambda x, y: (200 + 30 * np.sin(x * .007) + 14 * np.sin(x * .023)) - y, 16),
        ('dirt', lambda x, y: np.maximum(P.ell_f(x, y, HOUSE[0] + 20, HOUSE[1] + 70, 300, 80), P.ell_f(x, y, 1620, 520, 90, 40)), 12),
        ('path', lambda x, y: np.maximum(np.maximum(26 - P.seg_dist(x, y, lane), 15 - P.seg_dist(x, y, bounds)),
                                         20 - P.seg_dist(x, y, [(HOUSE[0], HOUSE[1] + 40), (HOUSE[0] + 60, 760), (ACRE[0] - 200, 850)])), 5),
    ]
    g = G.Ground(W, H, layers, TILLED, WET, seed=21)
    g.render()
    img = g.img
    grass = g.L == 0
    P.remap(img, grass, G.GPAL['grass'], P.BIOME_GRASS['farm'])
    # the Acre: a low rise never ploughed: pale dry grass, lit on its upper left, a low bank on its near side
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    ang = np.arctan2(ys - ACRE[1], xs - ACRE[0])
    wob = 1 + .07 * np.sin(ang * 3 + 1) + .04 * np.sin(ang * 7 + 2)
    nx, ny = (xs - ACRE[0]) / (ACRE[2] * wob), (ys - ACRE[1]) / (ACRE[3] * wob)
    rr = nx * nx + ny * ny
    acre = rr < 1
    dry = [hx(c) for c in ['#2e2a18', '#6a6034', '#86784a', '#8e8050', '#988a58', '#b4a470']]
    P.remap(img, acre & grass, P.BIOME_GRASS['farm'], dry)
    hz = np.sqrt(np.clip(1 - rr, 0, 1))                  # the rise's height: a dome lit from the top left
    lam = np.clip(-(nx * .45 + ny * .62) * .9 + hz * .64, -1, 1)
    shade = np.where(acre, .8 + .38 * lam, 1)
    img[acre] = np.clip(img[acre] * shade[acre][:, None], 0, 255).astype(np.uint8)
    nz = vnoise(W, H, 18, 61, wrap=False)
    img[acre & (nz > .62)] = np.clip(img[acre & (nz > .62)] * 1.1, 0, 255).astype(np.uint8)
    img[acre & (nz < .3)] = (img[acre & (nz < .3)] * .9).astype(np.uint8)
    # the Acre's bank: a low earth face under its south rim, lit lip, roots and stones in it, a shadow at its foot
    La = np.where(acre, 1, 0).astype(np.int16)
    P.cliffs(img, La, face_px=30, mat='clay', seed=17)
    # the corn's ground: a dark furrowed earth under the stalks
    card.corn_mask = lambda X, Y: X > 1740 + 60 * math.sin(Y * .006) + (230 if Y < 700 else 0) and Y > 260 and ((X - ACRE[0]) / (ACRE[2] + 70)) ** 2 + ((Y - ACRE[1]) / (ACRE[3] + 60)) ** 2 > 1
    cm = (xs > 1716 + 60 * np.sin(ys * .006) + 200 * (ys < 556)) & (ys > 250) & (((xs - ACRE[0]) / (ACRE[2] + 50)) ** 2 + ((ys - ACRE[1]) / (ACRE[3] + 40)) ** 2 > 1)
    img[cm] = np.where((((ys[cm] // 30) % 2) == 0)[:, None], np.array((92, 70, 42), np.uint8), np.array((106, 82, 50), np.uint8))
    # the house, the oak, the shed, the barn, the well, the woodpile
    import house2x as Hs
    S, meta, glow = Hs.farmhouse(night=True)
    hx0, hy0 = card.add(S, meta, *HOUSE, 'house')
    lampwin = next((g_ for g_ in glow if g_[0] == 'window'), None)
    if lampwin:
        card.lamps.append((hx0 + lampwin[1], hy0 + lampwin[2] + 40, 260, .55, (255, 190, 120)))
        card.glows.append((hx0 + lampwin[1], hy0 + lampwin[2], (255, 200, 130), .9, 26))
    smoke_at = next(((hx0 + g_[1], hy0 + g_[2]) for g_ in glow if g_[0] == 'smoke'), (HOUSE[0] + 100, HOUSE[1] - 300))
    S, meta = N.oak('russet', 0)
    card.add(S, meta, 380, 690, 'oak')
    S, meta = SP.building(51, w=230, wall_h=120, roof_h=100, paint='board', roof='roof', gable='front', windows=0, door=True, chimney=False, damage=.6)
    card.add(S, meta, 1320, 560, 'shed')
    S, meta = SP.building(77, w=330, wall_h=150, roof_h=130, wall='board', paint='board', roof='roof', windows=1, door=True, chimney=False, damage=.5)
    card.add(S, meta, 1720, 470, 'barn')
    S, meta = SP.well()
    card.add(S, meta, 1080, 700, 'well')
    S, meta = SP.hay()
    card.add(S, meta, 1500, 640, 'hay')
    S, meta = SP.hay(1)
    card.add(S, meta, 1580, 662, 'hay')
    # the Acre: the post and the Hollow on it, the share stone, the eight boundary stones, the bounds path
    S, meta = scarecrow_hollow()
    card.add(S, meta, *POST, 'hollow')
    card.sc.shadows.append((POST[0] - 10, POST[1] - 14, Image.fromarray(soft_ellipse(420, 80, 220, 40, 210, 22, a=.45), 'RGBA')))
    S = P.stone_sprite(91, big=True, mat='stone')
    card.add(S, (S.w, S.h, S.w // 2, S.h - 4), POST[0] + 40, POST[1] + 30, 'share')
    for k in range(8):
        a = -math.pi / 2 + k * math.pi / 4
        S = P.stone_sprite(300 + k, big=False, mat='stone')
        card.add(S, (S.w, S.h, S.w // 2, S.h - 4), ACRE[0] + math.cos(a) * (ACRE[2] + 18), ACRE[1] + math.sin(a) * (ACRE[3] + 16), 'stone')
    # the field: tilled, crops in, a fence along its top
    import crops2x as C, props2x as Pp
    for (i, j) in sorted(TILLED):
        if j <= 12:
            stg = [3, 3, 2, 2, 1, 1, 0][i - 2] if j < 12 else 0
            S = C.pumpkin(stg) if j == 10 else C.turnip(stg)
            card.add(S, (C.W, C.H, C.AX, C.AY), i * TILE + 32, j * TILE + 46, 'crop')
    for k in range(4):
        S, meta = Pp.fence_h(variant=1 if k == 2 else 0)
        card.add(S, meta, 2 * TILE - 24 + k * 144, 9 * TILE - 22 + Pp.FAY, 'fence')
    # the corn: east of the Acre, touching it
    corn_field(card, (1700, 250, W + 20, H + 120), 5)
    # the woods behind the farm (a step darker at the back), with the light coming through
    woods_band(card, -40, W + 40, 60, 250, ['russet', 'olive', 'pine', 'olive', 'russet', 'pine'], 3, dens=.6, r=92)
    woods_band(card, -60, 220, 250, 1100, ['olive', 'pine', 'russet'], 4, dens=.4, r=120, dim_back=False)
    for (x, y) in [(260, 1210), (180, 1420), (1500, 1380)]:
        add_tree(card, 'russet' if x < 1000 else 'olive', x, y)
    for (x, y) in [(1000, 1300), (900, 1440), (420, 980)]:
        S, meta = N.bush(seed=tree_seed(x, y))
        card.add(S, meta, x, y, 'bush')
    S, meta = SP.sign(3)
    card.add(S, meta, 520, 1470, 'sign')
    S, meta = mailbox()
    card.add(S, meta, 380, 1500, 'mailbox')
    S, meta = crate(4)
    card.add(S, meta, 690, 760, 'box')
    for k, (x, y) in enumerate([(700, 610), (746, 622), (1000, 640), (1040, 660)]):
        S = C.pumpkin(3 if k % 2 == 0 else 2)
        card.add(S, (C.W, C.H, C.AX, C.AY), x, y + 40, 'pumpkin')
    # dry grass on the Acre, nobody mows it: tufts in its own straw colours, thick
    dryr = [hx(c) for c in ['#2e2a18', '#5e5430', '#86784a', '#a08e58', '#b8a46a', '#d0bc84']]
    dr = vnoise(W, H, 60, 17, wrap=False)
    for (x, y) in poisson(W, H, 13, seed=12, dens=lambda x, y: min(1, max(0, (dr[int(y), int(x)] - .3) * 2.2)) if ((x - ACRE[0]) / ACRE[2]) ** 2 + ((y - ACRE[1]) / ACRE[3]) ** 2 < .9 else 0):
        T = G.tuft(int(hash2(int(x), int(y), 5) * 4), seed=int(hash2(int(x), int(y), 6) * 20))
        arr = T.rgba() if hasattr(T, 'rgba') else np.asarray(T)
        arr = arr.copy()
        m = arr[..., 3] > 0
        src = np.array(RAMPS['gtuft'], np.float32) if 'gtuft' in RAMPS else np.array(RAMPS['leaf'], np.float32)
        P.remap(arr[..., :3], m, src, dryr)
        card.sc.decal(Image.fromarray(arr, 'RGBA'), x - arr.shape[1] / 2, y - arr.shape[0] + 2)
    # life: crows on the crossbar and lifting, rabbits by the field, a cat on the porch step, the player in the yard
    for (x, y, pose) in [(POST[0] - 52, POST[1] - 218, 'perch'), (POST[0] + 40, POST[1] - 218, 'perch'), (POST[0] + 130, POST[1] - 330, 'up'),
                         (POST[0] + 220, POST[1] - 420, 'down'), (POST[0] - 160, POST[1] - 380, 'up'), (1460, 380, 'down')]:
        S, meta = SP.crow(int(x), pose)
        card.add(S, meta, x, y, 'crow', sort=2000 if pose != 'perch' else POST[1] + 1)
    for (x, y) in [(640, 1000), (720, 1050)]:
        S, meta = SP.rabbit(x)
        card.add(S, meta, x, y, 'rabbit')
    S, meta = SP.cat(1)
    card.add(S, meta, HOUSE[0] - 70, HOUSE[1] + 6, 'cat')
    person(card, 'm_tee_swept_idle', 'S', 980, 820)
    card.player = (980, 820)
    S, meta = SP.deer(31, 'graze')
    card.add(S, meta, 1440, 1250, 'deer')
    S, meta = SP.deer(32, 'alert', flip=True)
    card.add(S, meta, 1590, 1320, 'deer')
    # the horror's life: something standing in the treeline behind the barn, too still; the crows on the bar all turned to it
    S, meta = SP.watcher(5, h=236)
    wx0, wy0 = card.add(S, meta, 1712, 720, 'watcher', sort=720)      # just inside the corn's edge, the stalks to its waist
    add_tree(card, 'russet', 172, 1096)
    for (ex, ey) in S.eyes:
        card.glows.append((wx0 + ex, wy0 + ey, (230, 210, 150), .3, 3))
    # decals: grass tufts in drifts, flowers at the Acre's foot (left alone: nobody mows it), leaves under the oak
    sc = card.sc
    tufts = {k: [G.tuft(k, seed=k * 7 + s) for s in range(4)] for k in range(4)}
    dfield = vnoise(W, H, 140, 31, wrap=False)
    for (x, y) in poisson(W, H, 26, seed=6, dens=lambda x, y: min(1, max(0, (dfield[int(y), int(x)] - .45) * 3))):
        xi, yi = int(x), int(y)
        if g.L[yi, xi] != 0 or cm[yi, xi]:
            continue
        S = tufts[int(hash2(xi, yi, 2) * 4)][int(hash2(xi, yi, 3) * 4)]
        sc.decal(S, x - S.w / 2, y - S.h + 2)
    fl = [G.flower(0), G.flower(1)]
    for k in range(40):
        a = k / 40 * 2 * math.pi + hash2(k, 1, 4)
        x, y = ACRE[0] + math.cos(a) * (ACRE[2] + 70 + hash2(k, 2, 4) * 50), ACRE[1] + math.sin(a) * (ACRE[3] + 60 + hash2(k, 3, 4) * 40)
        if 0 < x < W - 20 and 0 < y < H - 30 and g.L[int(y), int(x)] == 0 and not cm[int(y), int(x)]:
            sc.decal(fl[k % 2], x - 10, y - 26)
    lv = [G.leaf_decal(k, m, s) for k in range(4) for m in ('straw', 'bark', 'paint') for s in range(3)]
    for (x, y) in poisson(W, H, 5, seed=9, dens=lambda x, y: max(0, 1 - math.hypot((x - 410) / 170, (y - 700) / 50)) ** 1.4):
        S = lv[int(hash2(int(x), int(y), 4) * len(lv))]
        sc.decal(S, x - S.w / 2, y - S.h / 2)
    # compose and light: golden hour
    base = card.compose(img)
    # the wind across the corn: long soft bands of light running over the tops
    cz = (xs > 1690 + 60 * np.sin(ys * .006)) & (ys > 150)
    wave = np.sin(xs * .006 + ys * .011 + 2 * np.sin(xs * .002 + 1)) * .5 + .5
    base[cz] *= (.74 + .26 * wave[cz] ** 2)[:, None]
    out = P.golden(base) * 1.1
    sh = P.shafts(W, H, [(200, -80, 70, 1500, .16), (700, -120, 50, 1300, .12), (1300, -60, 60, 1200, .10)])
    out = out + sh[..., None] * np.array([1.0, .78, .45], np.float32) * (~card.occ * .6 + .4)[..., None]
    out = out + P.light_pools(out, card.lamps, H, W) * .5
    sm = P.smoke(W, H, smoke_at[0], smoke_at[1], n=9, seed=3, col=(176, 160, 150))
    out = P.over(out, sm)
    import fx2x as F
    im = P.to_img(out).convert('RGBA')
    F.falling_leaves(im, [(380, 690, 140, 200), (1180, 120, 300, 100)], n=28, t=.2)
    F.fireflies(im, [(1180, 1300, 320, 100), (600, 1200, 200, 80)], n=14, t=.3)
    a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    a = a + P.glow_points(H, W, card.glows)
    return P.to_img(a)


# ---------------------------------------------------------------- 2. the falls off Old Marrow's plateau, the stair, the quarry
def falls():
    card = P.Card()
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    LIP = lambda x: 380 + 26 * np.sin(x * .004 + 1) + 12 * np.sin(x * .013)
    RIV = [(1310, -20), (1296, 120), (1310, 260), (1300, 384)]
    OUT = [(1300, 720), (1380, 860), (1560, 980), (1800, 1080), (2100, 1200), (2600, 1300)]
    PIT = (560, 1120, 380, 230)
    layers = [
        ('dirt', lambda x, y: np.maximum(LIP(x) - y, np.minimum.reduce([x - 230, 920 - x, y - 900, 1320 - y]) * 1.0), 10),
        ('path', lambda x, y: np.maximum(np.maximum(22 - P.seg_dist(x, y, [(1500, 1536), (1560, 1240), (1640, 1020), (1700, 760)]),
                                                    18 - P.seg_dist(x, y, [(1560, 1240), (1200, 1180), (980, 1080)])),
                                         16 - P.seg_dist(x, y, [(1700, 300), (1900, 250), (2200, 240), (2600, 200)])), 5),
        ('water', lambda x, y: np.maximum.reduce([42 - P.seg_dist(x, y, RIV), P.ell_f(x, y, 1305, 790, 230, 92),
                                                  (60 - (y - 700) * .02) - P.seg_dist(x, y, OUT)]), 9),
    ]
    g = G.Ground(W, H, layers, set(), set(), seed=33)
    g.render()
    img = g.img
    top = ys < LIP(xs)
    P.remap(img, (g.L == 0) & ~top, G.GPAL['grass'], P.BIOME_GRASS['gorge'])
    mm = (g.L == 0) & ~top
    # calm the meadow: take out the big tonal patches (the blotches) but keep every blade; one slow drift instead
    fimg = img.astype(np.float32)
    soft = nd.gaussian_filter(fimg, (40, 40, 0))
    gmean = soft[mm].mean(0)
    drift = (vnoise(W, H, 700, 34, wrap=False) - .5) * 14
    calm = fimg - .85 * (soft - gmean) + drift[..., None]
    img[mm] = np.clip(calm[mm], 0, 255).astype(np.uint8)
    P.remap(img, (g.L == 2) & top, G.GPAL['dirt'], [hx(c) for c in ['#141214', '#2c2826', '#3e3836', '#46403c', '#504844', '#6a605a']])   # ash
    P.remap(img, (g.L == 0) & top, G.GPAL['grass'], P.BIOME_GRASS['ash'])
    pitm = (xs > 230) & (xs < 920) & (ys > 900) & (ys < 1320)
    P.remap(img, (g.L == 2) & pitm, G.GPAL['dirt'], [hx(c) for c in ['#24201c', '#4a443a', '#625a4c', '#6a6252', '#746a5a', '#8c8270']])   # quarry floor: grit, darker than the falls
    # the land's height: the plateau (3) over the valley (0), the quarry stepping down to -2
    L = np.zeros((H, W), np.int16)
    L[top] = 3
    Lq = np.zeros((H, W), np.int16)
    qn = vnoise(W, H, 70, 51, wrap=False) - .5
    ang = np.arctan2(ys - PIT[1], xs - PIT[0])
    # benches stepping down, cut square: each a rectangle a little skewed and chipped at its corners, set back from the
    # one above on its north side so its face shows
    for lv, (x0q, y0q, x1q, y1q) in ((-1, (250, 930, 900, 1300)), (-2, (330, 1010, 830, 1270)), (-3, (420, 1080, 740, 1250))):
        ch = 18 + 10 * qn
        m = (xs > x0q + (ys - y0q) * .04 + ch * (ys < y0q + 30)) & (xs < x1q - ch * (ys < y0q + 30)) & (ys > y0q + 6 * np.sin(xs * .02)) & (ys < y1q)
        Lq[m] = lv
    # each bench's floor is darker and cooler the deeper it lies: the light reaches less of it
    for lv, k_ in ((-1, .86), (-2, .7), (-3, .56)):
        mq = (Lq == lv) & pitm
        img[mq] = np.clip(img[mq].astype(np.float32) * np.array([k_, k_ * 1.01, k_ * 1.06]), 0, 255).astype(np.uint8)
    fq, faceq, relq = P.cliffs(img, Lq, face_px=64, mat='cliff', seed=5)
    f, face, rel = P.cliffs(img, L, face_px=108, mat='cliff', seed=4)
    # the quarry's faces in pale stone instead (recut by hand: the benches' joints are straighter)
    qf = fq & pitm
    face = np.where(qf, faceq, face)
    P.remap(img, qf, RAMPS['cliff'], [hx(c) for c in ['#2c2824', '#5a544a', '#837a6c', '#a39a88', '#c0b6a2', '#dcd2bc']])
    # cut stone: the same broken rock, a step darker and warmer, a few drill lines where blocks were split off
    img[qf] = np.clip(img[qf].astype(np.float32) * np.array([.92, .86, .74]), 0, 255).astype(np.uint8)   # the same broken rock, warmer
    drill = qf & (xs.astype(int) % 31 == 0) & (face % 26 > 4) & (face % 26 < 18)
    img[drill] = (img[drill] * .7).astype(np.uint8)
    # the lower faces are in the pit's shade too
    for lv, k_ in ((-2, .82), (-3, .68)):
        sh_ = qf & (Lq == lv)
        img[sh_] = np.clip(img[sh_].astype(np.float32) * k_, 0, 255).astype(np.uint8)
    # the south rims: you look over them, so each shows only as a lit lip with a band of shade just inside it
    for lv in (-1, -2, -3):
        mq = (Lq <= lv) & pitm
        south = mq & ~np.roll(mq, -8, axis=0)
        lipm = mq & ~np.roll(mq, -3, axis=0)
        img[south & ~lipm] = (img[south & ~lipm] * .62).astype(np.uint8)
        img[lipm] = np.clip(img[lipm].astype(np.float32) * 1.25 + 10, 0, 255).astype(np.uint8)
    # rainwater standing on the lowest bench: still, dark green, the far face reflected in it, a pale rim
    pond = (Lq == -3) & ~fq & (((xs - 590) / 150) ** 2 + ((ys - 1205) / 38) ** 2 + (vnoise(W, H, 60, 52, wrap=False) - .5) * .5 < 1)
    pc = np.array((30, 44, 40), np.float32) + (vnoise(W, H, 90, 53, wrap=False)[..., None] - .5) * 14
    img[pond] = pc[pond].astype(np.uint8)
    prim = nd.binary_dilation(pond, iterations=3) & ~pond
    img[prim] = np.clip(img[prim].astype(np.float32) * 1.2 + 8, 0, 255).astype(np.uint8)
    sheen = pond & (np.abs(ys - 1196 - 6 * np.sin(xs * .03)) < 1.5) & (hash2((xs // 24).astype(np.int64), np.zeros_like(xs, dtype=np.int64), 54) > .4)
    img[sheen] = np.array((96, 118, 120), np.uint8)
    # caves in the plateau's face, west of the falls
    P.cave(img, 640, LIP(640) + 300, 110, 150, 2)
    P.cave(img, 2240, LIP(2240) + 280, 80, 110, 3)
    # the falls: the river leaves the lip and drops 320 px into the pool
    x0, x1 = 1252, 1372
    P.waterfall(img, x0, x1, int(LIP(1310)) - 10, 744, seed=5)
    P.waterfall(img, 1384, 1414, int(LIP(1400)) + 40, 744, seed=8, width_wobble=3)     # a thin second fall from a ledge
    P.foam(img, 1312, 748, 150, seed=6)
    P.foam(img, 1400, 752, 40, seed=7)
    P.flow_streaks(img, g.L == 4, (1.0, .35), seed=9, density=.0006, mask=(ys > 820))
    for (cx_, cy_, r_) in [(1640, 1010, 18), (1150, 880, 12)]:
        P.ripple_ring(img, cx_, cy_, r_)
    # the falls stair: steps cut into the face beside the falls, buried halfway under a rockfall
    stair = [(1700, 760), (1640, 640), (1720, 520), (1680, LIP(1680) - 10)]
    sd = P.seg_dist(xs, ys, stair)
    st = (sd < 30) & (f | (ys > 700) & (ys < 780))
    rise = (ys.astype(int) % 14)
    stc = np.where((rise < 4)[..., None], np.array((150, 140, 124)), np.where((rise < 6)[..., None], np.array((96, 88, 80)), np.array((112, 104, 94))))
    img[st] = stc[st].astype(np.uint8)
    # the cut: dark cheeks either side, the east one deep in shadow, a lit lip on the west
    vx = np.zeros_like(xs)
    for (x0_, y0_), (x1_, y1_) in zip(stair[:-1], stair[1:]):
        pass
    cheek = f & (sd >= 30) & (sd < 44)
    img[cheek] = np.array((30, 26, 30), np.uint8)
    lip_ = f & (sd >= 44) & (sd < 47)
    img[lip_] = np.clip(img[lip_].astype(np.float32) * 1.3 + 12, 0, 255).astype(np.uint8)
    for k in range(14):
        S = P.stone_sprite(700 + k, big=k < 7, mat='cliff')
        t = .35 + .3 * hash2(k, 1, 3)
        bx_ = 1660 + (hash2(k, 2, 3) - .5) * 90
        card.add(S, (S.w, S.h, S.w // 2, S.h - 4), bx_, 600 + (hash2(k, 3, 3) - .2) * 90, 'rockfall')
    P.boulders(card, f & ~pitm, 26, seed=11, region=lambda x, y: abs(x - 1310) > 200)
    # the quarry: a crane on the rim, a cart track down, cut blocks stacked, Maud's hut
    S, meta = SP.building(91, w=260, wall_h=130, roof_h=110, wall='board', paint='board', roof='roof', windows=1, door=True, chimney=True, damage=.4)
    card.add(S, meta, 1020, 880, 'hut')
    crane = Sprite(300, 430)
    x_, y_ = crane.grid()
    mast = poly(x_, y_, [(56, 20), (66, 20), (70, 420), (52, 420)])
    crane.put(mast, 'wood', np.where(x_ < 60, 4, 2))
    crane.put(poly(x_, y_, [(62, 404), (68, 398), (270, 90), (264, 84)]), 'wood', 3)                 # the boom, angled up
    for (gx, gy) in ((4, 300), (150, 410)):                                                           # guy ropes
        crane.put(np.abs((y_ - 22) - (x_ - 61) * ((gy - 22) / (gx - 61 + 1e-3))) < 1.2 * ((x_ - 61) * (gx - 61) >= 0), 'rope', 2)
    crane.put(np.abs((y_ - 22) - (x_ - 61) * ((86 - 22) / (266 - 61))) < 1.2 * ((x_ > 61) & (x_ < 266)), 'rope', 2)
    crane.put(SP._rect(x_, y_, 265, 88, 267, 300), 'rope', 2)
    crane.put(SP._rect(x_, y_, 244, 300, 288, 336), 'stone', np.where(y_ < 306, 5, np.where(x_ > 280, 3, 4)))
    crane.put(SP._rect(x_, y_, 74, 376, 106, 404), 'iron', np.where(x_ < 80, 4, 2))                  # the winch
    crane.put(ellipse(x_, y_, 90, 390, 9, 9), 'iron', 3)
    crane.outline(lit_step=None)
    card.add(crane, (300, 430, 61, 420), 160, 900, 'crane')
    for k, (bx_, by_) in enumerate([(150, 930), (210, 960), (180, 900), (1100, 1000), (1150, 1010)]):
        blk = Sprite(70, 56)
        x_, y_ = blk.grid()
        blk.put(SP._rect(x_, y_, 4, 4, 66, 52), 'stone', np.where(y_ < 14, 5, np.where(x_ > 54, 3, 4)))
        blk.outline(lit_step=None)
        card.add(blk, (70, 56, 35, 50), bx_, by_, 'block')
    # burnt trees along the plateau's lip, a few pines on the ledges, the valley's trees below
    ash = top & (g.L != 4)
    nz = vnoise(W, H, 90, 41, wrap=False)
    img[ash & (nz > .62)] = (img[ash & (nz > .62)] * .72).astype(np.uint8)
    img[ash & (nz < .3)] = np.clip(img[ash & (nz < .3)].astype(np.float32) * np.array([.9, 1.25, .8]), 0, 255).astype(np.uint8)
    for (x, y) in poisson(W, 300, 95, seed=12, dens=lambda x, y: .6):
        if abs(x - 1310) > 120 and LIP(x) - y > 40:
            add_tree(card, 'burnt' if hash2(int(x), int(y), 3) < .75 else 'pine', x, y + 10, 1 if y < 150 else 0)
    for (x, y) in [(2000, 1400), (2300, 1100), (2460, 1480), (120, 1480), (200, 700), (2440, 760)]:
        add_tree(card, 'pine' if x > 1900 or x < 300 else 'olive', x, y)
    # life: a heron at the pool's edge, a deer drinking downstream, swallows round the spray
    S, meta = SP.heron(1)
    card.add(S, meta, 1080, 860, 'heron')
    S, meta = SP.deer(21, 'graze')
    card.add(S, meta, 1900, 1060, 'deer')
    S, meta = SP.deer(22, 'alert', flip=True)
    card.add(S, meta, 2060, 1110, 'deer')
    for k in range(7):          # swallows over the plateau's lip, away from the falling water
        S, meta = SP.crow(k + 50, 'up' if k % 2 else 'down')
        card.add(S, meta, 1720 + hash2(k, 1, 9) * 700, 70 + hash2(k, 2, 9) * 220, 'bird', sort=3000)
    person(card, 'f_crop_bob_idle', 'N', 1560, 1250)
    # the small things, in families: rocks, a log, bushes, ferns and flowers, so no screen of the meadow is empty
    clusters = [(180, 1430, 'rocks'), (420, 1300, 'log'), (760, 1460, 'bush'), (980, 1240, 'rocks'), (1240, 1440, 'flowers'),
                (1840, 1380, 'log'), (2160, 1300, 'rocks'), (2420, 1440, 'bush'), (2300, 1000, 'flowers'), (1980, 880, 'rocks'),
                (120, 1180, 'bush'), (700, 1360, 'flowers')]
    for i, (cx, cy, kind) in enumerate(clusters):
        if kind == 'rocks':
            for k in range(2 + i % 3):
                S_ = P.stone_sprite(900 + i * 7 + k, big=(k == 0))
                card.add(S_, (S_.w, S_.h, S_.w // 2, S_.h - 4), cx + (k * 30 - 30), cy + (k % 2) * 14, 'rock')
        elif kind == 'log':
            S_, meta_ = SP.log(40 + i)
            card.add(S_, meta_, cx, cy, 'log')
            card.sc.decal(G.mushrooms(), cx + 40, cy - 22)
        elif kind == 'bush':
            for k in range(2):
                S_, meta_ = N.bush(seed=tree_seed(cx + k * 50, cy))
                card.add(S_, meta_, cx + k * 70, cy + k * 10, 'bush')
        else:
            fl = [G.flower(0), G.flower(1)]
            for k in range(9):
                card.sc.decal(fl[k % 2], cx + (hash2(i, k, 1) - .5) * 160, cy + (hash2(i, k, 2) - .5) * 60 - 26)
    for k, (x, y) in enumerate([(1500, 1180), (1580, 1205), (1660, 1225)]):        # stepping stones across the stream
        S_ = P.stone_sprite(950 + k, big=True)
        card.add(S_, (S_.w, S_.h, S_.w // 2, S_.h - 4), x, y, 'step')
    # the horror's life: eyes in the dark of the west cave
    cx_, cy_ = 640, LIP(640) + 300 - 70
    card.glows += [(cx_ - 9, cy_, (240, 220, 160), .6, 3), (cx_ + 9, cy_, (240, 220, 160), .6, 3)]
    # compose, light (a clear morning after rain), the spray, a rainbow in it, shafts down the falls
    base = card.compose(img)
    out = P.split_grade(base, (276, 252, 214), (176, 184, 214), .1, .6) * 1.08
    mist = P.mist_layer(W, H, [(np.hypot((xs - 1310) / 1.4, ys - 740) < 300, (240, 246, 248), .95)], seed=3)
    out = P.over(out, mist)
    fog = P.mist_layer(W, H, [(ys < LIP(xs) - 40, (196, 196, 204), .35)], seed=8)
    out = P.over(out, fog)
    # the rainbow: a faint arc in the spray
    d = np.hypot(xs - 1310, (ys - 900) * 1.0)
    band = np.clip(1 - np.abs(d - 250) / 30, 0, 1) * np.clip((870 - ys) / 120, 0, 1) * np.clip((250 - np.abs(xs - 1310)) / 250, 0, 1) ** .5
    hue = np.clip((d - 220) / 60, 0, 1)                      # violet inside to red outside
    stops = np.array([[.55, .35, .85], [.3, .5, 1.0], [.4, .85, .5], [1.0, .95, .45], [1.0, .6, .3], [.95, .3, .3]])
    t6 = hue * 5
    i0 = np.clip(t6.astype(int), 0, 4)
    fr = (t6 - i0)[..., None]
    rb = stops[i0] * (1 - fr) + stops[i0 + 1] * fr
    out = out * (1 - band[..., None] * .18) + rb * band[..., None] * .3
    sh = P.shafts(W, H, [(1100, 0, 60, 1000, .14), (1400, 60, 40, 800, .1)])
    out = out + sh[..., None] * np.array([1.0, .95, .8], np.float32)
    out = out + P.glow_points(H, W, card.glows)
    return P.to_img(out)


def cobbles(img, mask, seed=0, scale=1.0):
    """worn cobbles: rounded stones in offset rows, each lit on its upper left with a dark joint round it; a few sunk,
    a few missing, moss and grass in the joints toward the edges"""
    H_, W_ = mask.shape
    ys, xs = np.mgrid[0:H_, 0:W_].astype(np.float32)
    rh, cw = 11 * scale, 14 * scale
    row = np.floor(ys / rh)
    off = (row % 2) * cw / 2 + hash2(row.astype(np.int64), np.zeros_like(row, dtype=np.int64), seed) * 6
    col = np.floor((xs + off) / cw)
    u = ((xs + off) / cw - col) - .5
    v = (ys / rh - row) - .5
    r = np.sqrt((u / .46) ** 2 + (v / .44) ** 2)
    tone = hash2(col.astype(np.int64), row.astype(np.int64), seed + 1)
    CR = np.array(RAMPS['cobble'], np.float32)
    st = np.where(r > 1, 0, np.where((u + v) < -.25, 4, np.where((u + v) > .3, 2, 3)))
    st = np.where((tone > .8) & (r <= 1), np.minimum(st + 1, 5), st)
    st = np.where((tone < .1) & (r <= 1), np.maximum(st - 1, 1), st)
    c = CR[np.clip(st, 0, 5)].astype(np.float32)
    patch = vnoise(W_, H_, 120, seed + 9, wrap=False)
    c *= (.92 + .22 * patch)[..., None]
    img[mask] = np.clip(c[mask] * 1.12, 0, 255).astype(np.uint8)
    joint = mask & (r > 1)
    nz = vnoise(W_, H_, 80, seed + 3, wrap=False)
    img[joint & (nz > .62)] = np.array((58, 74, 40), np.uint8)
    gone = mask & (hash2(col.astype(np.int64), row.astype(np.int64), seed + 4) < .02)
    img[gone] = np.array((70, 56, 42), np.uint8)


def lamp_string(out, pts, sag=60, n=18, col=(255, 206, 140), glows=None):
    """a string of lamps between two poles: a dark wire in a curve; bulbs unevenly spaced, of two sizes, warm white to
    amber, a few dead"""
    im = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    (x0, y0), (x1, y1) = pts
    line = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, 60)]
    d.line(line, fill=(26, 20, 18), width=2)
    rng = np.random.RandomState(int(x0 + y1))
    for k in range(1, n):
        t = (k + (rng.rand() - .5) * .5) / n
        bx, by = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t) + 6
        r = 2 if rng.rand() < .6 else 3
        dead = rng.rand() < .12
        c = (90, 70, 50) if dead else [(255, 236, 190), (255, 214, 150), (250, 190, 120)][rng.randint(3)]
        d.rectangle((bx - r, by - r + 1, bx + r, by + r + 3), fill=c, outline=(60, 40, 20))
        if glows is not None and not dead:
            glows.append((bx, by + 2, c, .3 + .2 * rng.rand(), 12 + 6 * rng.rand()))
    return np.asarray(im).astype(np.float32) / 255


def long_table(seed, w=640):
    """a trestle table laid for the Supper: a cloth, plates, bread, pies, pumpkins, candle lamps, benches either side"""
    rng = np.random.RandomState(seed)
    Ht = 130
    S = Sprite(w, Ht)
    x, y = S.grid()
    S.put(SP._rect(x, y, 0, 10, w, 30), 'wood', np.where(y < 14, 4, 3))                     # the back bench
    S.put(SP._rect(x, y, 6, 30, 14, 46) | SP._rect(x, y, w - 14, 30, w - 6, 46), 'wood', 2)
    S.put(SP._rect(x, y, 10, 40, w - 10, 84), 'linen', np.where(y < 44, 4, np.where(y > 74, 2, 3)))  # the cloth's top
    S.put(SP._rect(x, y, 10, 40, w - 10, 84) & ((x.astype(int) % 47) < 2), 'linen', 2)               # its folds
    S.put(SP._rect(x, y, 10, 84, w - 10, 98), 'linen', np.where(((x // 9) % 2) == 0, 1, 2))          # the hem hanging
    for k in range(int(w / 52)):
        px = 30 + k * 52 + rng.rand() * 8
        S.put((((x - px) / 11) ** 2 + ((y - 64) / 6) ** 2) <= 1, 'stone', 5)                   # a plate
        kind = rng.rand()
        if kind < .25:
            S.put((((x - px) / 9) ** 2 + ((y - 60) / 6) ** 2) <= 1, 'straw', np.where(y < 58, 5, 3))       # bread
        elif kind < .4:
            S.put((((x - px - 20) / 12) ** 2 + ((y - 58) / 8) ** 2) <= 1, 'pumpkin', np.where(x < px + 16, 4, 3))
        if k % 3 == 1:
            S.put(SP._rect(x, y, px + 22, 40, px + 28, 58), 'paper', 4)                         # a candle lamp
            S.put(SP._rect(x, y, px + 20, 36, px + 30, 42), 'lit', 4)
    S.put(SP._rect(x, y, 0, 100, w, 116), 'wood', np.where(y < 104, 4, 3))                     # the front bench
    S.put(SP._rect(x, y, 6, 116, 14, 128) | SP._rect(x, y, w - 14, 116, w - 6, 128), 'wood', 2)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(w + 40, 60, w / 2 + 20, 30, w * .52, 22, a=.45), -20, 80))
    return S, (w, Ht, w // 2, 124)


def planter(seed=0):
    """a half barrel of late flowers going over"""
    rng = np.random.RandomState(seed)
    S = Sprite(50, 64)
    x, y = S.grid()
    S.put(SP._rect(x, y, 6, 30, 44, 60), 'wood', np.where(x < 12, 4, np.where(x > 38, 2, 3)))
    S.put(SP._rect(x, y, 6, 36, 44, 39) | SP._rect(x, y, 6, 52, 44, 55), 'iron', 2)
    S.put(SP._rect(x, y, 6, 26, 44, 32), 'leaf', 2)
    for k in range(7):
        cx, cy = 10 + rng.rand() * 30, 10 + rng.rand() * 18
        S.put((((x - cx) / 4) ** 2 + ((y - cy) / 4) ** 2) <= 1, ['apple', 'pumpkin', 'paper', 'curtain'][k % 4], 4)
        S.put(SP._rect(x, y, cx - 1, cy + 3, cx + 1, 30), 'leaf', 2)
    S.outline(lit_step=None)
    return S, (50, 64, 25, 60)


def chalkboard(seed=0):
    S = Sprite(120, 170)
    x, y = S.grid()
    S.put(SP._rect(x, y, 14, 60, 22, 166) | SP._rect(x, y, 98, 60, 106, 166), 'wood', 3)
    S.put(SP._rect(x, y, 8, 8, 112, 110), 'wood', 3)
    S.put(SP._rect(x, y, 14, 14, 106, 104), 'slate', 1)
    for k in range(6):
        S.put(SP._rect(x, y, 22, 24 + k * 13, 22 + 30 + (k * 17) % 50, 27 + k * 13), 'paper', 4)
    S.outline(lit_step=None)
    return S, (120, 170, 60, 164)


# ---------------------------------------------------------------- 3. the town square at dusk, laid for the Harvest Supper
def square():
    card = P.Card()
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    STREET_Y = 600
    SQ = (430, 760, 2130, 1370)
    layers = [
        ('path', lambda x, y: np.maximum(48 - np.abs(y - STREET_Y - 10 * np.sin(x * .002)),
                                         110 - np.sqrt(np.maximum(0, np.maximum(SQ[0] + 110 - x, x - SQ[2] + 110)) ** 2 +
                                                       np.maximum(0, np.maximum(SQ[1] + 60 - y, y - SQ[3] + 110)) ** 2)), 5),
    ]
    g = G.Ground(W, H, layers, set(), set(), seed=44)
    g.render()
    img = g.img
    P.remap(img, g.L == 0, G.GPAL['grass'], P.BIOME_GRASS['town'])
    cob = g.L == 3
    # the walking lines across the square and down the street are worn smooth
    worn = np.clip(1 - np.minimum.reduce([np.abs(ys - STREET_Y) / 40, np.abs(xs - 1280) / 90, np.abs(ys - 1080) / 80]), 0, 1)
    P.stones(img, cob, seed=7, cell=(18, 13), worn=worn, contrast=.55)   # calmer, bigger setts: the people read over them
    kerb = cob & ~nd.binary_erosion(cob, iterations=6)
    img[kerb] = np.array((104, 96, 90), np.uint8)
    img[kerb & ~nd.binary_erosion(cob, iterations=2)] = np.array((60, 54, 52), np.uint8)
    # Church Hill behind the street on the right: a terrace with its face and a stair
    L = np.zeros((H, W), np.int16)
    hill = (xs > 1930) & (ys < 420 + 24 * np.sin(xs * .01))
    L[hill] = 1
    f, face, rel = P.cliffs(img, L, face_px=96, mat='cliff', seed=9)
    stair = (np.abs(xs - 2000) < 40) & f
    img[stair] = np.where((((ys[stair].astype(int)) // 12) % 2 == 0)[:, None], np.array((150, 140, 124), np.uint8), np.array((118, 108, 96), np.uint8))
    # Main Street: Agnes's, Coyle's store (the Coyles' rooms over it), the post office, Dunn's office, the hall; set back
    # by different depths (no common baseline), the set-back ones with a front yard and a low fence
    import props2x as Pp
    B = [(150, 'agnes', -40, dict(w=300, wall_h=150, roof_h=140, paint='paint', roof='roof', windows=2, porch=True)),
         (560, 'coyle', 0, dict(w=480, wall_h=210, roof_h=150, paint='paint', roof='slate', windows=3, sign=True, awning='curtain', shop=True, chimney=True)),
         (960, 'post', -60, dict(w=300, wall_h=160, roof_h=120, wall='brick', roof='slate', windows=2, sign=True)),
         (1310, 'dunn', -14, dict(w=320, wall_h=150, roof_h=120, paint='paint', roof='roof', windows=2, sign=True)),
         (1690, 'hall', -50, dict(w=380, wall_h=220, roof_h=150, wall='stone', roof='slate', windows=3, gable='front'))]
    for i, (bx, name, dy, kw) in enumerate(B):
        S, meta = SP.building(200 + i * 31, night=True, damage=.25, **kw)
        x0, y0 = card.add(S, meta, bx, STREET_Y - 70 + dy, name)
        for (lx, ly) in getattr(S, 'lights', []):
            card.glows.append((x0 + lx, y0 + ly, (255, 196, 120), .8, 30))
            card.lamps.append((x0 + lx, STREET_Y - 30, 220, .45, (255, 180, 110)))
        if dy < -30:
            for k in range(2):
                Sf, mf = Pp.fence_h(variant=k % 2)
                card.add(Sf, mf, bx - 150 + k * 150, STREET_Y - 56 + Pp.FAY, 'fence')
    # the church on the hill and its bell tower
    S, meta = SP.building(611, w=360, wall_h=200, roof_h=170, wall='stone', roof='slate', windows=2, gable='front', night=True, damage=.2)
    card.add(S, meta, 2330, 400, 'church')
    S, meta = SP.steeple(2, stain=False)
    card.add(S, meta, 2090, 404, 'tower', sort=406)
    for k, t in enumerate((.32, .46, .6, .74)):        # crows along the church's roof, every one turned the same way
        S, meta = SP.crow(300 + k, 'perch')
        card.add(S, meta, 2136 + 194 * t, 186 - 176 * t + 2, 'crow', sort=3000)
    # the square: the dry fountain, the long tables, the seating board, benches, planters, two young trees in tubs
    S, meta = SP.fountain(1, dry=True)
    card.add(S, meta, 1280, 1080, 'fountain')
    for (cx, cy, w_) in [(900, 890, 720), (1840, 950, 420), (700, 1240, 400), (1500, 1220, 600)]:     # laid where they fitted, not a grid
        S, meta = long_table(int(cx + cy), w_)
        card.add(S, meta, cx, cy, 'table')
    S, meta = chalkboard()
    card.add(S, meta, 1290, 800, 'board')
    for (x, y) in [(470, 770), (2090, 770), (470, 1390), (2090, 1390)]:
        S, meta = SP.lamp(int(x), lit=True)
        card.add(S, meta, x, y, 'lamp')
        card.lamps.append((x, y - 10, 300, .6, (255, 186, 110)))
        card.glows.append((x, y - 140, (255, 210, 150), 1.0, 22))
    add_tree(card, 'russet', 1090, 1452)
    add_tree(card, 'olive', 1700, 1476)
    for (x, y) in [(150, 1300), (2420, 1300)]:
        add_tree(card, 'russet' if x < 1000 else 'olive', x, y)
    for (bx, by, kw) in [(150, 1180, dict(w=280, wall_h=150, roof_h=120, paint='paint', roof='roof', windows=2)),
                         (2420, 1110, dict(w=280, wall_h=150, roof_h=120, wall='brick', roof='slate', windows=2))]:
        S, meta = SP.building(int(bx + by), night=True, damage=.3, **kw)
        x0, y0 = card.add(S, meta, bx, by, 'house')
        for (lx, ly) in getattr(S, 'lights', []):
            card.glows.append((x0 + lx, y0 + ly, (255, 196, 120), .8, 30))
    for (x, y) in [(620, 1460), (1940, 1460)]:
        S, meta = SP.bench(int(x))
        card.add(S, meta, x, y, 'bench')
    for (x, y) in [(500, 700), (2060, 700), (520, 1330), (2040, 1330)]:
        for k in range(3):
            S, meta = planter(int(x) + k)
            card.add(S, meta, x + k * 46 - 46, y + (k % 2) * 8, 'planter')
    S, meta = SP.stall(3, 'curtain')
    card.add(S, meta, 2390, 760, 'stall')
    for (look, pose, x, y) in [('f_plaid_bob_idle', 'S', 640, 1010), ('m_tee_swept_idle', 'E', 980, 1000), ('f_crop_bob_idle', 'W', 1560, 1000),
                               ('m_tee_swept_idle', 'N', 1900, 1080), ('f_plaid_bob_idle', 'S', 1340, 770), ('f_crop_bob_idle', 'S', 820, 660)]:
        person(card, look, pose, x, y)
    S, meta = SP.cat(2)
    card.add(S, meta, 660, 1300, 'cat')
    # the horror's life: in the dark gap between Agnes's and Coyle's, something stands where the lamps don't reach
    S, meta = SP.watcher(9, h=230)
    wx0, wy0 = card.add(S, meta, 330, 520, 'watcher', sort=500)
    for (ex, ey) in S.eyes:
        card.glows.append((wx0 + ex, wy0 + ey, (240, 220, 170), .45, 3))
    grass_decor(card, g.L == 0, ys > 0, seed=5, flowers=True)
    cast_shadows(card, {'agnes', 'coyle', 'post', 'dunn', 'hall', 'church', 'tower', 'house', 'fountain', 'table', 'board',
                        'lamp', 'stall', 'bench', 'planter', 'watcher', 'fence'})
    base = card.compose(img)
    out = P.dusk2(base)
    out = out + P.light_pools(out, card.lamps, H, W) * .55
    for (a_, b_, sag) in [((470, 640), (2090, 640), 70), ((470, 1150), (2090, 1150), 60), ((470, 640), (1280, 980), 50)]:
        out = lamp_string(out, (a_, b_), sag=sag, n=15, glows=card.glows)
    out = out + P.glow_points(H, W, card.glows)
    return P.to_img(out)


def cast_shadows(card, names, k=.26, skew=.55, a=.34, blur=3):
    """each named thing throws its own shadow down and to the right (the light is top left): its silhouette flipped
    under its foot, squashed, sheared away from the light, softened"""
    from PIL import ImageFilter
    for (sy, x, y, im, name) in list(card.sc.items):
        if name not in names:
            continue
        al = np.asarray(im)[..., 3]
        rows = np.nonzero(al.any(1))[0]
        if not len(rows):
            continue
        r0, r1 = rows[0], rows[-1]
        al = al[r0:r1 + 1]
        h, w = al.shape
        hh = max(2, int(h * k))
        sil = Image.fromarray(al).transpose(Image.FLIP_TOP_BOTTOM).resize((w, hh), Image.BILINEAR)
        sa = np.asarray(sil).astype(np.float32) / 255
        pad = int(hh * skew) + 2
        out = np.zeros((hh, w + pad), np.float32)
        for r in range(hh):
            sh = int(r * skew)
            out[r, sh:sh + w] = np.maximum(out[r, sh:sh + w], sa[r])
        rgba = np.zeros((hh, w + pad, 4), np.uint8)
        rgba[..., :3] = np.array((22, 18, 30), np.uint8)
        rgba[..., 3] = np.clip(out * a * 255, 0, 255).astype(np.uint8)
        shim = Image.fromarray(rgba, 'RGBA').filter(ImageFilter.GaussianBlur(blur))
        card.sc.shadows.append((x, y + r1 - 5, shim))


def reflect(card, S, meta, x, y, water, alpha=.4, depth=1.0):
    """a sprite's reflection in still water: flipped under its foot, broken into ripples, darker and cooler"""
    im = Image.fromarray(S.rgba(), 'RGBA') if hasattr(S, 'rgba') else S
    Wd, Ht, AX, AY = meta
    fl = np.asarray(im.transpose(Image.FLIP_TOP_BOTTOM)).astype(np.float32).copy()
    for r in range(fl.shape[0]):
        sh = int(round(3 * math.sin(r * .35) * min(1, r / 30)))
        fl[r] = np.roll(fl[r], sh, axis=0)
        if r % 5 == 4:
            fl[r, :, 3] *= .3
    fl[..., :3] = fl[..., :3] * np.array([.55, .6, .78])
    fl[..., 3] *= alpha * np.clip(1 - np.arange(fl.shape[0])[:, None] / (fl.shape[0] * depth), 0, 1)
    x0, y0 = int(x - AX), int(y + (Ht - AY))
    a = fl.astype(np.uint8)
    # only on water
    h_, w_ = a.shape[:2]
    ys0, xs0 = max(0, y0), max(0, x0)
    sub = water[ys0:y0 + h_, xs0:x0 + w_]
    a[ys0 - y0:ys0 - y0 + sub.shape[0], xs0 - x0:xs0 - x0 + sub.shape[1], 3] *= sub
    card.sc.decals.append((x0, y0, Image.fromarray(a, 'RGBA')))


def boat(seed=0, lantern=False, person_=False):
    """a rowing boat seen from above and the side: its own length, beam, paint (some bare wood) and oars"""
    rng = np.random.RandomState(seed)
    L = int(170 + rng.rand() * 70)
    S = Sprite(L + 50, 120)
    x, y = S.grid()
    cx = (L + 50) / 2
    by = 6 + rng.rand() * 6
    hull = (((x - cx) / (L / 2)) ** 2 + ((y - 70) / (26 + rng.rand() * 6)) ** 2 <= 1) & (y > 56)
    paint = ['wood', 'door', 'paint', 'jarr', 'wood'][rng.randint(5)]
    S.put(hull, paint, np.where(y < 66, 4, np.where(y > 84, 2, 3)))
    S.put(hull & (np.abs(y - 72) < 1.5), 'wood', 1)
    inside = (((x - cx) / (L / 2 - 12)) ** 2 + ((y - 64) / 13) ** 2 <= 1)
    S.put(inside, 'wood', 1)
    for k in range(1 + rng.randint(2)):
        tx = cx - L * .25 + k * L * .35
        S.put(SP._rect(x, y, tx, 56, tx + 6, 72), 'wood', 3)
    if rng.rand() < .7:                                          # an oar shipped across the thwarts
        S.put(poly(x, y, [(cx - L * .45, 52), (cx + L * .2, 62), (cx + L * .2, 64), (cx - L * .45, 54)]), 'wood', 4)
        S.put(ellipse(x, y, cx - L * .45, 53, 9, 3), 'wood', 4)
    if lantern:
        S.put(SP._rect(x, y, cx + L * .35, 6, cx + L * .35 + 3, 60), 'wood', 2)
        S.put(SP._rect(x, y, cx + L * .35 - 6, 10, cx + L * .35 + 10, 30), 'lit', 4)
    S.outline(lit_step=None)
    return S, (L + 50, 120, int(cx), 90)


# ---------------------------------------------------------------- 4. Black Lake at dusk: the drowned spire, Nan's ferry house
def lake():
    card = P.Card()
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    SHORE = lambda x: 430 + 40 * np.sin(x * .003 + 1) + 16 * np.sin(x * .011)
    layers = [
        ('water', lambda x, y: np.minimum.reduce([y - SHORE(x), -P.ell_f(x, y, 2620, 1500, 420, 300), -P.ell_f(x, y, -60, 1600, 820, 430)]), 9),
        ('path', lambda x, y: np.maximum(22 - P.seg_dist(x, y, [(-20, 260), (500, 300), (900, 330), (1400, 300), (2600, 250)]),
                                         18 - P.seg_dist(x, y, [(900, 330), (920, 420)])), 5),
        ('dirt', lambda x, y: P.ell_f(x, y, 900, 380, 260, 60), 10),
    ]
    g = G.Ground(W, H, layers, set(), set(), seed=55)
    g.render()
    img = g.img
    P.remap(img, g.L == 0, G.GPAL['grass'], P.BIOME_GRASS['lake'])
    water = g.L == 4
    # the drowned village under the water: walls and roof ridges, darker, a pale top edge where the light finds them
    WR = np.array(RAMPS['water'], np.float32)
    rngh = np.random.RandomState(14)
    for (cx, cy, w_, d_) in [(1400, 1060, 300, 140), (1900, 1180, 230, 110), (1240, 1320, 260, 100), (2140, 900, 190, 120),
                             (1700, 1380, 320, 90), (1060, 900, 170, 80)]:
        r = water & (np.abs(xs - cx) < w_ / 2) & (ys > cy - d_) & (ys < cy)
        if rngh.rand() < .4:                                     # a gable end, its roof a triangle
            r &= ~((ys < cy - d_ * .5) & (np.abs(xs - cx) > (ys - (cy - d_)) * (w_ / d_)))
        img[r] = (img[r] * .7 + WR[0] * .3).astype(np.uint8)
        ridge = r & (np.abs(ys - (cy - d_ * (.5 + .2 * rngh.rand()))) < 3)
        img[ridge] = (img[ridge] * .6 + WR[3] * .4).astype(np.uint8)
        top = r & (ys < cy - d_ + 4)
        img[top] = (img[top] * .55 + WR[3] * .45).astype(np.uint8)
        nwin = 1 + rngh.randint(4)
        for k in range(nwin):
            wx = int(cx - w_ / 2 + (k + 1) * w_ / (nwin + 1) + (rngh.rand() - .5) * 12)
            wm = r & (np.abs(xs - wx) < 6 + rngh.randint(6)) & (ys > cy - d_ * .45) & (ys < cy - d_ * (.15 + .1 * rngh.rand()))
            img[wm] = (img[wm] * .6).astype(np.uint8)
        if rngh.rand() < .5:                                     # a fallen-in part of the roof
            hole = r & (((xs - cx - (rngh.rand() - .5) * w_ * .5) / (w_ * .14)) ** 2 + ((ys - cy + d_ * .7) / (d_ * .14)) ** 2 < 1)
            img[hole] = (img[hole] * .55).astype(np.uint8)
    # the sky's last light lying on the water in a band, and wind lanes
    band = np.exp(-((ys - 760) / 220) ** 2) * water
    img[:] = np.clip(img.astype(np.float32) + band[..., None] * np.array([60, 34, 40]), 0, 255).astype(np.uint8)
    # glints: rare, in a few wind lanes under the last of the sky (never spread evenly)
    rng = np.random.RandomState(31)
    for (ly, lean, n) in [(720, .03, 12), (790, -.02, 9), (1180, .02, 7)]:
        for k in range(n):
            gx = int(700 + rng.rand() * 1500)
            gy = int(ly + (gx - 1200) * lean + (rng.rand() - .5) * 18)
            ln = 6 + int(rng.rand() * 22)
            for d_ in range(ln):
                if 0 <= gy < H and 0 <= gx + d_ < W and water[gy, gx + d_]:
                    img[gy, gx + d_] = (200, 190, 200) if d_ < ln - 3 else (150, 150, 176)
    # something long and pale under the surface, beside the ferry's line: only its outline shows
    nz_ = vnoise(W, H, 40, 77, wrap=False) - .5
    blobf = ((xs - 1500) / 200) ** 2 + ((ys - 1190 - 14 * np.sin(xs * .02)) / 34) ** 2 + nz_ * .9
    sub = water & (blobf < 1)
    k_ = np.clip(1 - blobf, 0, 1) ** .6
    img[sub] = (img[sub].astype(np.float32) * (1 - .35 * k_[sub][:, None])).astype(np.uint8)
    for (bx_, by_, r_) in [(1420, 1170, 8), (1560, 1200, 6), (1610, 1180, 4)]:
        P.ripple_ring(img, bx_, by_, r_, col=(130, 150, 160))
    # the spire in the water, with its reflection; the roof ridges that break the surface
    S, meta = SP.steeple(1)
    card.add(S, meta, 1640, 1000, 'spire')
    reflect(card, S, meta, 1640, 1000, water, alpha=.5)
    for (cx, cy) in [(1380, 1062), (1900, 1182)]:
        rr_ = Sprite(240, 50)
        x_, y_ = rr_.grid()
        rr_.put(poly(x_, y_, [(4, 46), (40, 8), (200, 8), (236, 46)]), 'slate', np.where(x_ < 100, 3, 2))
        rr_.put(SP._rect(x_, y_, 40, 8, 200, 12), 'slate', 4)
        rr_.outline(lit_step=None)
        card.add(rr_, (240, 50, 120, 46), cx, cy - 100, 'roof')
    for (cx, cy, r_) in [(1640, 1004, 70), (1640, 1004, 110), (1380, 966, 40)]:
        P.ripple_ring(img, cx, cy, r_, col=(120, 150, 160))
    # Nan's ferry house on the north shore, the dock, the boats, the ferry going out with its lamp
    S, meta = SP.building(901, w=360, wall_h=170, roof_h=150, paint='paint', roof='roof', windows=2, door=True, chimney=True, porch=True, night=True, damage=.35)
    hx0, hy0 = card.add(S, meta, 700, 360, 'ferryhouse')
    for (lx, ly) in getattr(S, 'lights', []):
        card.glows.append((hx0 + lx, hy0 + ly, (255, 196, 120), .8, 30))
    card.smoke = [(hx0 + S.chimney[0], hy0 + S.chimney[1])] if hasattr(S, 'chimney') else []
    dock = (np.abs(xs - 920) < 34) & (ys > 380) & (ys < 760)
    img[dock] = np.where(((ys[dock].astype(int) // 14) % 2 == 0)[:, None], np.array((128, 94, 60), np.uint8), np.array((104, 76, 50), np.uint8))
    img[dock & (np.abs(xs - 920) > 31)] = np.array((50, 34, 24), np.uint8)
    for py in range(420, 780, 80):
        for px in (884, 956):
            S, meta = SP.post_sprite(py)
            card.add(S, meta, px, py + 10, 'post')
    for (bx_, by_, ln) in [(1060, 620, False), (1050, 720, False)]:
        S, meta = boat(int(bx_ + by_), ln)
        card.add(S, meta, bx_, by_, 'boat')
    S, meta = boat(7, True)
    card.add(S, meta, 1250, 850, 'ferry')
    card.glows.append((1250 + 68, 850 - 70, (255, 200, 120), .9, 26))
    card.lamps.append((1320, 860, 180, .45, (255, 180, 110)))
    person(card, 'f_plaid_bob_idle', 'E', 1210, 830)
    # the Lantern Dance's lanterns on posts along the north shore
    rngl = np.random.RandomState(22)
    xl = 120
    k = 0
    while xl < 2540:
        k += 1
        x = int(xl)
        xl += 150 + rngl.rand() * 170                      # irregular spacing
        if rngl.rand() < .12:
            continue                                       # a post with its lamp gone
        y = int(SHORE(x) - 30 - rngl.rand() * 14)
        lit = rngl.rand() > .18
        S, meta = SP.lamp(k, lit=lit)
        card.add(S, meta, x, y, 'lantern')
        if not lit:
            continue
        card.glows.append((x, y - 142, (255, 206, 140), .9, 20))
        card.lamps.append((x, y + 10, 200, .5, (255, 180, 110)))
        for d in range(0, 160, 6):
            yy, xx = y + 40 + d, x + int(4 * math.sin(d * .3))
            if 0 <= yy < H and 0 <= xx < W and water[yy, xx]:
                img[yy, max(0, xx - 3):xx + 3] = np.clip(img[yy, max(0, xx - 3):xx + 3].astype(np.float32) + 90 * (1 - d / 160), 0, 255).astype(np.uint8)
    # paper lanterns set on the water, drifting out from the shore
    rng = np.random.RandomState(12)
    for k in range(12):
        t_ = k / 11
        x = 940 + t_ * 900 + (rng.rand() - .5) * 160 + 120 * math.sin(t_ * 5)
        y = 560 + t_ * 360 + (rng.rand() - .5) * 90
        if not water[int(y), int(x)]:
            continue
        sz = .7 + .5 * rng.rand()
        lw_, lh_ = int(18 * sz), int(14 * sz)
        lt = Sprite(30, 30)
        x_, y_ = lt.grid()
        lt.put(SP._rect(x_, y_, 15 - lw_ // 2, 24 - lh_, 15 + lw_ // 2, 24), 'paper', np.where(y_ < 24 - lh_ + 4, 5, 4))
        lt.put(SP._rect(x_, y_, 13 - lw_ // 2, 22, 17 + lw_ // 2, 26), 'wood', 2)
        lt.outline(lit_step=None)
        card.add(lt, (30, 30, 15, 26), x, y, 'paperlantern')
        card.glows.append((x, y - 10, (255, 196, 120), .3 + .5 * rng.rand(), 9 + 7 * sz))
        for d in range(0, 50, 4):
            yy = int(y + 6 + d)
            if yy < H:
                img[yy, int(x) - 2:int(x) + 2] = np.clip(img[yy, int(x) - 2:int(x) + 2].astype(np.float32) + 70 * (1 - d / 50), 0, 255).astype(np.uint8)
    for (x, y) in [(2380, 1350), (2480, 1260), (2300, 1460), (180, 1460), (420, 1500)]:
        add_tree(card, 'willow', x, y)
    # the near shore, bottom left: reeds in clumps, rock families, a log run into the water, a boat pulled up, lilies off it
    for k, (x, y) in enumerate([(560, 1240), (620, 1268), (760, 1300), (300, 1200), (880, 1380), (980, 1440)]):
        S_ = G.reeds(seed=20 + k)
        card.add(S_, (S_.w, S_.h, 10, 33), x, y, 'reeds')
    for i, (cx, cy) in enumerate([(120, 1300), (700, 1420), (360, 1380)]):
        for k in range(2 + i % 2):
            S_ = P.stone_sprite(1200 + i * 5 + k, big=(k == 0))
            card.add(S_, (S_.w, S_.h, S_.w // 2, S_.h - 4), cx + k * 34 - 20, cy + (k % 2) * 12, 'rock')
    S_, meta_ = SP.log(77, L=220)
    card.add(S_, meta_, 820, 1260, 'log')
    S_, meta_ = boat(11)
    card.add(S_, meta_, 470, 1290, 'boat')
    lil2 = [G.lily(k) for k in range(3)]
    for (x, y) in poisson(W, H, 26, seed=17, dens=lambda x, y: .9 if (water[int(y), int(x)] and ((x - 900) / 360) ** 2 + ((y - 1200) / 120) ** 2 < 1) else 0):
        card.sc.decal(lil2[int(hash2(int(x), int(y), 8) * 3)], x - 7, y - 4)
    # the horror's life: something in the far treeline, too still; a pair of eyes further along
    # it stands out on the open water, over the drowned village, up to its shins and quite still: a dark shape against
    # the lit water, its reflection under it, one ring spreading from its legs
    wxs = 330
    col_ = np.nonzero(water[900:1300, wxs])[0]
    wys = 900 + int(col_[0]) + 50 if len(col_) else 1080
    S_, meta_ = SP.watcher(12, h=220)
    wx0, wy0 = card.add(S_, meta_, wxs, wys, 'watcher', sort=wys)
    reflect(card, S_, meta_, wxs, wys - 4, water, alpha=.45, depth=.8)
    P.ripple_ring(img, wxs, wys, 26)
    sa = np.zeros((16, 44, 4), np.uint8)                                           # the water over its shins, drawn over its feet
    sa[..., :3] = img[wys - 12:wys + 4, wxs - 22:wxs + 22]
    sa[..., 3] = 255 * (((np.arange(44)[None, :] - 22) / 22) ** 2 + ((np.arange(16)[:, None] - 12) / 8) ** 2 < 1.2)
    card.add_img(Image.fromarray(sa, 'RGBA'), wxs, wys + 4, 22, 16, 'shins', sort=wys + 1)
    add_tree(card, 'willow', 2262, 1352)
    for (ex, ey) in S_.eyes:
        card.glows.append((wx0 + ex, wy0 + ey, (240, 220, 170), .4, 3))
    card.glows += [(352, 236, (230, 200, 150), .4, 3), (366, 236, (230, 200, 150), .4, 3)]
    # willows and reeds on the shore, a heron, fish rising
    for (x, y) in [(120, 380), (380, 300), (1500, 330), (1900, 290), (2300, 330), (2480, 420)]:
        add_tree(card, 'willow' if x % 2 == 0 else 'olive', x, y)
    for k, (x, y) in enumerate([(300, 470), (360, 500), (1420, 470), (2050, 460), (2200, 500), (1650, 470)]):
        S = G.reeds(seed=k)
        card.add(S, (S.w, S.h, 10, 33), x, y, 'reeds')
    lil = [G.lily(k) for k in range(3)]
    for (x, y) in poisson(W, H, 40, seed=16, dens=lambda x, y: .8 if (water[int(y), int(x)] and g.wdist[int(y), int(x)] < 90 and y < 700) else 0):
        card.sc.decal(lil[int(hash2(int(x), int(y), 8) * 3)], x - 7, y - 4)
    S, meta = SP.heron(3)
    card.add(S, meta, 2120, 520, 'heron')
    for (cx, cy, r_) in [(560, 960, 22), (2250, 1240, 30), (900, 1300, 18), (1960, 760, 16)]:
        P.ripple_ring(img, cx, cy, r_, col=(140, 170, 176))
    for k in range(5):
        S, meta = SP.crow(k + 90, 'up' if k % 2 else 'down')
        card.add(S, meta, 1500 + k * 120, 120 + (k % 3) * 60, 'bird', sort=3000)
    # compose; dusk; lamps; the mist low on the water
    base = card.compose(img)
    out = P.dusk2(base)
    out = out + P.light_pools(out, card.lamps, H, W) * .6
    mist = P.mist_layer(W, H, [(water & (np.abs(ys - 1150) < 260), (186, 176, 206), .3)], seed=5)
    out = P.over(out, mist)
    for (sx_, sy_) in card.smoke:
        out = P.over(out, P.smoke(W, H, sx_, sy_, n=8, seed=int(sx_), col=(120, 110, 128)))
    out = out + P.glow_points(H, W, card.glows)
    return P.to_img(out)


# ---------------------------------------------------------------- 5. the Fen in mist: boardwalks, white dead trees, lights that move
def fen():
    card = P.Card()
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    isl = vnoise(W, H, 170, 71, wrap=False) * .7 + vnoise(W, H, 60, 72, wrap=False) * .3
    WALK = [(-40, 1420), (380, 1220), (300, 980), (760, 820), (700, 600), (1180, 470), (1700, 520), (2100, 330), (2620, 300)]
    layers = [
        ('water', lambda x, y: (.56 - isl[np.clip(y.astype(int), 0, H - 1), np.clip(x.astype(int), 0, W - 1)]) * 400 - np.clip(360 - y, 0, 400) * .9, 9),
        ('dirt', lambda x, y: P.ell_f(x, y, 300, 110, 420, 120), 10),
    ]
    g = G.Ground(W, H, layers, set(), set(), seed=66)
    g.render()
    img = g.img
    P.remap(img, g.L == 0, G.GPAL['grass'], P.BIOME_GRASS['marsh'])
    water = g.L == 4
    P.remap(img, water, G.GPAL['water'], [hx(c) for c in ['#081010', '#121e1c', '#1a2a28', '#223430', '#2e4440', '#6a8078']])
    # the boardwalk on its posts, a stretch of it broken and gone
    bw, posts = SP.boardwalk_decal(WALK, width=70, seed=3, W=W, H=H)
    gap = P.seg_dist(xs, ys, [(1180, 470), (1320, 482)]) < 40
    bw[gap, 3] = 0
    card.sc.decals.insert(0, (0, 0, Image.fromarray(bw, 'RGBA')))
    for (px, py) in posts:
        if 0 < px < W and 0 < py < H:
            S, meta = SP.post_sprite(int(px * 7 + py))
            card.add(S, meta, px, py + 20, 'post')
    # Greyfield Rest at the Fen's edge: a brick wall, the iron gate chained, the house behind it in the mist (adults only)
    S, meta = SP.building(1201, w=520, wall_h=210, roof_h=160, wall='brick', roof='slate', windows=4, door=True, chimney=True, damage=.5)
    card.add(S, meta, 330, 170, 'rest')
    wall = (ys > 196) & (ys < 236) & (xs < 760) & ~((xs > 290) & (xs < 380))
    img[wall] = np.where((((ys[wall].astype(int) - 196) // 10 + (xs[wall].astype(int) // 22)) % 2 == 0)[:, None], np.array((126, 58, 42), np.uint8), np.array((104, 46, 34), np.uint8))
    img[wall & (ys < 200)] = np.array((150, 140, 128), np.uint8)
    gate = Sprite(110, 150)
    x_, y_ = gate.grid()
    for k in range(8):
        gate.put(SP._rect(x_, y_, 8 + k * 12, 20 + (k % 2) * 6, 11 + k * 12, 146), 'iron', 3)
        gate.put(poly(x_, y_, [(6 + k * 12, 20 + (k % 2) * 6), (9.5 + k * 12, 8 + (k % 2) * 6), (13 + k * 12, 20 + (k % 2) * 6)]), 'iron', 4)
    gate.put(SP._rect(x_, y_, 4, 60, 106, 66) | SP._rect(x_, y_, 4, 120, 106, 126), 'iron', 2)
    for k in range(9):           # the chain round the bars
        gate.put((((x_ - 50 - k * 2) / 5) ** 2 + ((y_ - 80 - k * 4) / 3) ** 2) <= 1, 'iron', 4)
    gate.put(SP._rect(x_, y_, 42, 110, 60, 128), 'iron', 1)       # the padlock
    gate.outline(lit_step=None)
    card.add(gate, (110, 150, 55, 146), 335, 246, 'gate')
    # the cutter's hut on stilts, far off in the mist
    S, meta = SP.building(1301, w=240, wall_h=120, roof_h=110, wall='board', paint='board', roof='roof', windows=1, door=True, chimney=True, night=True, damage=.6)
    hx0, hy0 = card.add(S, meta, 2240, 250, 'hut')
    for k in range(4):
        S2, meta2 = SP.post_sprite(k, h=70)
        card.add(S2, meta2, 2140 + k * 66, 320, 'stilt')
    for (lx, ly) in getattr(S, 'lights', []):
        card.glows.append((hx0 + lx, hy0 + ly, (255, 210, 140), 1.1, 26))
    # white dead trees standing in the water and on the peat, reeds in clumps, lilies, a heron, frogs
    rng = np.random.RandomState(4)
    for (x, y) in poisson(W, H - 300, 290, seed=8, dens=lambda x, y: .6):
        X, Y = x, y + 300
        if P.seg_dist(np.array([X]), np.array([Y]), WALK)[0] < 90:
            continue
        sd = tree_seed(X, Y)
        S, meta = SP.dead_tree(sd, bone=True)
        card.add(S, meta, X, Y, 'tree')
        if water[min(H - 1, int(Y) + 8), int(X)]:
            reflect(card, S, meta, X, Y, water, alpha=.35)
    for k, (x, y) in enumerate(poisson(W, H, 110, seed=9, dens=lambda x, y: .45)):
        if y > 260 and (water[int(y), int(x)] or g.wdist[int(y), int(x)] < 30 if False else True):
            S = G.reeds(seed=k)
            card.add(S, (S.w, S.h, 10, 33), x, y, 'reeds')
    # no cookie-cutter rims: in places the peat shelves gently into the water as mud and sedge instead of dropping at a
    # dark bank, and the bank itself comes and goes
    dl = nd.distance_transform_edt(water)
    nzs = vnoise(W, H, 46, 93, wrap=False)
    shelf = water & (dl < 22) & (nzs > .48)
    t_ = np.clip(dl / 22, 0, 1)[..., None]
    mud = np.array((58, 62, 46), np.float32) * (1 - t_) + img.astype(np.float32) * t_
    img[shelf] = mud[shelf].astype(np.uint8)
    land = ~water
    dl2 = nd.distance_transform_edt(land)
    sedge = land & (dl2 < 8) & (nzs > .55) & (hash2((xs // 3).astype(np.int64), (ys // 3).astype(np.int64), 94) > .5)
    img[sedge] = (img[sedge].astype(np.float32) * .72).astype(np.uint8)
    # water cues: a pale sheen of sky on the open water in patches, the far banks' waterline lit, logs and stumps
    shn = vnoise(W, H, 120, 88, wrap=False)
    sheen = water & (shn > .55)
    k_ = np.clip((shn - .55) * 4, 0, 1)[sheen][:, None] * .4
    img[sheen] = (img[sheen].astype(np.float32) * (1 - k_) + np.array([84, 104, 104]) * k_).astype(np.uint8)
    up1 = np.zeros_like(water); up1[2:] = ~water[:-2]
    wl = water & up1 & (vnoise(W, H, 14, 89, wrap=False) > .35)
    img[wl] = np.array((96, 118, 112), np.uint8)
    vnoise_l = vnoise(W, H, 90, 91, wrap=False)
    for i, (x, y) in enumerate([(1380, 1260), (560, 560), (2040, 1050)]):
        S_, m_ = SP.log(60 + i)
        card.add(S_, m_, x, y, 'log')
    lil = [G.lily(k) for k in range(3)]
    for (x, y) in poisson(W, H, 22, seed=16, dens=lambda x, y: .85 if (water[int(y), int(x)] and g.wdist[int(y), int(x)] < 70 and vnoise_l[int(y), int(x)] > .5) else 0):
        card.sc.decal(lil[int(hash2(int(x), int(y), 8) * 3)], x - 7, y - 4)
    S, meta = SP.heron(5)
    card.add(S, meta, 1560, 980, 'heron')
    for (x, y) in [(620, 1080), (1880, 760), (2240, 1300)]:
        S, meta = SP.frog(int(x))
        card.add(S, meta, x, y, 'frog')
    person(card, 'm_tee_swept_idle', 'N', 300, 1000)
    # compose; an overcast light, cold; mist in banks; the lights over the water
    base = card.compose(img)
    out = P.split_grade(base, (226, 236, 230), (150, 170, 176), .08, .55) * 1.02
    # the fog: banks and clear holes, never one even blur; thickest over the far water, thin where you stand, and lying
    # across Greyfield Rest's wall so the brick goes cold and grey in it
    # banks lie flat: the noise is stretched along the ground, so they are long low drifts with clear water between
    n1 = np.asarray(Image.fromarray((vnoise(W // 3, H, 110, 61, wrap=False) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    n2 = vnoise(W, H, 90, 62, wrap=False)
    bank = np.clip((n1 * .8 + n2 * .2 - .45) * 3.2, 0, 1)
    dens = .06 + .5 * bank
    dens *= np.clip(.55 + .7 * (1 - ys / H), 0, 1.25)                              # thicker toward the far side
    near = np.hypot(xs - 300, ys - 1000)
    dens *= np.clip(near / 520, .3, 1)                                              # thin where you stand
    dens = np.where((xs < 820) & (ys < 330), np.maximum(dens, .5), dens)
    dens = nd.gaussian_filter(dens, 22)
    fogc = np.array([.70, .76, .75], np.float32)
    out = out * (1 - dens[..., None]) + fogc * dens[..., None]
    wisps = [(x, y, (190, 255, 214), .9, 10) for (x, y) in [(980, 700), (1240, 860), (1520, 640), (1900, 1120), (2280, 900), (700, 1300), (1700, 1360)]]
    for (ex, ey) in [(1120, 1020), (2300, 640)]:        # eyes low among the dead trees, and the same eyes in the water
        for dy in (0, 46):
            a_ = .55 if dy == 0 else .25
            wisps += [(ex - 8, ey + dy, (230, 230, 170), a_, 3), (ex + 8, ey + dy, (230, 230, 170), a_, 3)]
    out = out + P.glow_points(H, W, card.glows + wisps)
    return P.to_img(out)


def train(n=4, lit=True):
    """the No. 9 seen from above and the side: a black engine with its stack and lamp, then carriages in Company maroon,
    their windows lit"""
    Wd = 150 + n * 190
    S = Sprite(Wd, 110)
    x, y = S.grid()
    S.put(SP._rect(x, y, 4, 40, 150, 96), 'iron', np.where(y < 46, 3, np.where(y > 88, 0, 1)))
    S.put(SP._rect(x, y, 90, 18, 146, 70), 'iron', np.where(y < 24, 3, 1))
    S.put(SP._rect(x, y, 20, 14, 36, 42), 'iron', 2)
    S.put(SP._rect(x, y, 4, 56, 14, 70), 'lit', 4)
    for wx in (30, 70, 110):
        S.put((((x - wx) / 14) ** 2 + ((y - 96) / 12) ** 2) <= 1, 'iron', 0)
    for k in range(n):
        x0 = 156 + k * 190
        S.put(SP._rect(x, y, x0, 30, x0 + 182, 94), 'brick', np.where(y < 36, 4, np.where(y > 86, 1, 2)))
        S.put(SP._rect(x, y, x0 - 4, 22, x0 + 186, 32), 'slate', np.where(y < 26, 4, 2))
        for j in range(6):
            S.put(SP._rect(x, y, x0 + 12 + j * 28, 46, x0 + 30 + j * 28, 64), 'lit' if lit else 'glass', 4 if lit else 2)
        for wx in (x0 + 30, x0 + 152):
            S.put((((x - wx) / 12) ** 2 + ((y - 98) / 9) ** 2) <= 1, 'iron', 0)
    S.outline(lit_step=None)
    return S, (Wd, 110, Wd // 2, 100)


def car(seed=0):
    S = Sprite(190, 100)
    x, y = S.grid()
    S.put(SP._rect(x, y, 8, 44, 182, 82), 'paint', np.where(y < 50, 4, np.where(y > 74, 2, 3)))
    S.put(poly(x, y, [(40, 46), (60, 18), (136, 18), (156, 46)]), 'paint', np.where(y < 24, 4, 3))
    S.put(poly(x, y, [(48, 44), (64, 24), (94, 24), (94, 44)]) | poly(x, y, [(100, 44), (100, 24), (132, 24), (148, 44)]), 'glass', 3)
    S.put(SP._rect(x, y, 4, 56, 16, 66) | SP._rect(x, y, 174, 56, 186, 66), 'trim', 4)
    for wx in (46, 146):
        S.put((((x - wx) / 17) ** 2 + ((y - 84) / 13) ** 2) <= 1, 'iron', 0)
        S.put((((x - wx) / 7) ** 2 + ((y - 84) / 5) ** 2) <= 1, 'iron', 3)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(220, 40, 110, 18, 96, 12, a=.5), -14, 74))
    return S, (190, 100, 95, 94)


def viaduct(w=480, h=430):
    """a stone viaduct: dressed courses each block its own tone, voussoirs fanned round each arch, a lit parapet, moss and
    water stains running down from the deck, the piers darker toward their feet"""
    S = Sprite(w, h)
    x, y = S.grid()
    S.put(SP._rect(x, y, 0, 0, w, 40), 'stone', np.where(y < 6, 5, np.where(y > 34, 2, 4)))
    bh = ((y - 40) % 18).astype(int)
    row = ((y - 40) // 18).astype(int)
    col = ((x + (row % 2) * 14) // 28).astype(int)
    tone = hash2(col, row, 77)
    st = np.where(tone > .88, 4, np.where(tone < .1, 2, 3))
    st = np.where(y > h * .7, np.maximum(st - 1, 1), st)
    S.put(SP._rect(x, y, 0, 40, w, h), 'stone', st)
    S.put(SP._rect(x, y, 0, 40, w, h) & ((bh == 17) | (((x + (row % 2) * 14) % 28) < 1)), 'stone', 1)
    stain = (hash2((x // 6).astype(int), np.zeros_like(x, dtype=int), 78) > .86) & (y > 40) & (y < 40 + 140 * hash2((x // 6).astype(int), np.ones_like(x, dtype=int), 79))
    S.put(stain, 'stone', 1)
    moss = (y > 36) & (y < 52) & (hash2((x // 3).astype(int), (y // 3).astype(int), 80) > .55)
    S.put(moss, 'moss', 3)
    n = 3
    for i in range(n):
        cx = (i + .5) * w / n
        ax_, ay_ = w / n * .36, h * .78
        arch = (((x - cx) / ax_) ** 2 + ((y - h) / ay_) ** 2) < 1
        ring = ((((x - cx) / (ax_ + 14)) ** 2 + ((y - h) / (ay_ + 14)) ** 2) < 1) & ~arch & (y > 40)
        vous = ((np.arctan2(y - h, x - cx) * 9 / np.pi) % 1) < .12
        S.put(ring, 'stone', np.where(vous, 2, np.where(x < cx, 5, 4)))
        S.mat[arch & (y > 40)] = -1          # the gorge shows through the arches
    S.put(SP._rect(x, y, 0, 0, 6, h), 'stone', 4)
    S.outline(lit_step=None)
    return S, (w, h, w // 2, h - 2)


def far_valley(Wf, Hf, f=.2, seed=3):
    """the valley seen from the rim, drawn with the 2x kit and EVERY far thing at one factor f of its near size (trees,
    houses, the steeple, the corn plants, the roads and fields are laid out at that same scale): woods massed into
    stands with open fields between them, the corn as massed plants in rows, the farm and the town, the river and the
    lake. Returns float RGB, Wf x Hf. Composed at 2.5x the final size, then shrunk, so it stays crisp."""
    up = 2.5
    VW, VH = int(Wf * up), int(Hf * up)
    sc_ = f * up                                   # a near-size sprite is drawn at this size on the work canvas
    ys, xs = np.mgrid[0:VH, 0:VW].astype(np.float32)
    img = np.zeros((VH, VW, 3), np.float32)
    G0 = np.array(P.BIOME_GRASS['vista'], np.float32)
    z = vnoise(VW, VH, 300, seed, wrap=False)
    img[:] = G0[3]
    img[z > .58] = G0[4]
    img[z < .35] = G0[2]
    U = lambda v: v * VW / 2560                      # layout in the final frame's px, scaled to the work canvas
    # open fields between the woods: irregular patches following the land (a Voronoi of field seeds, warped), each its
    # own crop, tone and row direction, hedged along its borders with a darker line of bushes
    from scipy.spatial import cKDTree
    rng = np.random.RandomState(seed)
    open_ = vnoise(VW, VH, 260, seed + 7, wrap=False) <= .5
    seeds = np.array([(rng.rand() * VW, rng.rand() * VH) for _ in range(70)])
    wx = xs + (vnoise(VW, VH, 140, seed + 21, wrap=False) - .5) * 160
    wy = ys + (vnoise(VW, VH, 140, seed + 22, wrap=False) - .5) * 160
    d2, idx = cKDTree(seeds).query(np.stack([wx.ravel(), wy.ravel()], 1), k=2)
    idx = idx[:, 0].reshape(VH, VW)
    edge_d = (d2[:, 1] - d2[:, 0]).reshape(VH, VW)
    crops = [((150, 128, 66), (138, 118, 60)), ((96, 74, 48), (88, 68, 44)), ((112, 126, 62), (104, 118, 58)),
             ((140, 122, 70), (130, 114, 64)), ((120, 132, 70), (112, 124, 64)), ((88, 104, 56), (82, 98, 52))]
    fields = []
    fm_all = np.zeros((VH, VW), bool)
    tex = vnoise(VW, VH, 40, seed + 12, wrap=False)
    for i in range(len(seeds)):
        if rng.rand() < .35:
            continue                                            # a meadow, not a field
        m = (idx == i) & open_
        if not m.any():
            continue
        c1, c2 = crops[rng.randint(len(crops))]
        col = np.array(c1, np.float32) * (.94 + .12 * tex[m])[:, None]
        if rng.rand() < .4:                                     # ploughed or drilled: broad soft furrows along the land
            ang = rng.rand() * np.pi
            rowp = 9 * sc_ * 2.5
            rr = ((xs[m] * np.cos(ang) + ys[m] * np.sin(ang) + 20 * np.sin(ys[m] * .004)) % rowp) < rowp * .45
            col = np.where(rr[:, None], col, np.array(c2, np.float32) * (.94 + .12 * tex[m])[:, None])
        img[m] = col
        fm_all |= m
    # hedgerows: a line of bushes along every field border, broken here and there, with a hedge tree now and then
    hw_ = 5 * sc_ * 2.5
    hedge = fm_all & (edge_d < hw_) & (hash2((xs // 40).astype(np.int64), (ys // 40).astype(np.int64), 34) > .12)
    hb = hash2((xs // 7).astype(np.int64), (ys // 7).astype(np.int64), 33)
    img[hedge] = np.array((46, 60, 34), np.float32)
    img[hedge & (hb > .45)] = np.array((62, 78, 42), np.float32)
    img[hedge & (hb > .82)] = np.array((84, 98, 52), np.float32)
    hy_, hx_ = np.nonzero(hedge[::60, ::60])
    hedge_trees = [(int(a) * 60, int(b) * 60) for a, b in zip(hx_, hy_) if hash2(int(a), int(b), 35) > .72]
    fields.append(fm_all & ~hedge)
    fieldm = np.any(fields, axis=0)
    # the river and the lake, the roads
    RIV = [U(p) for p in []]
    RIV = [(U(2100), -10), (U(2020), U(160)), (U(1900), U(330)), (U(1830), U(520)), (U(1700), U(720)), (U(1580), U(1000)), (U(1500), U(1200))]
    d = P.seg_dist(xs, ys, RIV)
    river = d < (18 + 3 * np.sin(ys * .01)) * sc_ * 1.6
    lake = ((xs - U(2420)) / U(380)) ** 2 + ((ys - U(900)) / U(240)) ** 2 < 1
    water = river | lake
    dist = nd.distance_transform_edt(water)
    sheen = vnoise(VW, VH, 200, seed + 51, wrap=False)
    wcol = np.array((66, 84, 108), np.float32) * (.9 + .22 * sheen)[..., None]       # far water holds the sky, darker than the haze
    img[water] = wcol[water]
    img[water & (dist < 4 * sc_)] = np.array((70, 84, 96), np.float32)                # the dark margin under the bank
    gl = water & (dist > 20 * sc_) & (np.abs(((ys + 30 * np.sin(xs * .003)) % 90) - 45) < 2) & (hash2((xs // 60).astype(np.int64), (ys // 90).astype(np.int64), 52) > .6)
    img[gl] = np.array((128, 146, 170), np.float32)                                    # wind lanes of sky
    bank = nd.binary_dilation(water, iterations=max(1, int(3 * sc_))) & ~water
    img[bank] = img[bank] * .7
    roads = [[(U(-20), U(780)), (U(300), U(700)), (U(600), U(560)), (U(820), U(470))], [(U(820), U(470)), (U(1200), U(640)), (U(1600), U(620)), (U(1740), U(520))],
             [(U(820), U(470)), (U(850), U(200))], [(U(1740), U(520)), (U(2100), U(380)), (U(2600), U(360))]]
    roadm = np.zeros(xs.shape, bool)
    for pts in roads:
        dd = P.seg_dist(xs, ys, pts)
        rw = 14 * sc_
        img[(dd < rw) & ~water] = np.array((150, 118, 76), np.float32)
        img[(dd < rw) & (dd > rw - 2 * sc_) & ~water] = np.array((104, 80, 52), np.float32)
        roadm |= dd < rw * 2
    # the Acre's bare rise and the square
    acre = ((xs - U(1000)) / U(120)) ** 2 + ((ys - U(560)) / U(70)) ** 2 < 1
    img[acre] = np.array((150, 142, 88), np.float32) * (1.05 - .15 * ((ys[acre] - U(560)) / U(70)))[:, None]
    sq = ((xs - U(1690)) / U(110)) ** 2 + ((ys - U(470)) / U(60)) ** 2 < 1
    img[sq & ~water] = np.array((124, 116, 104), np.float32)
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
    items = []
    cache = {}

    def put(key, make, x, y):
        if key not in cache:
            S, meta = make()[:2]
            im = Image.fromarray(S.rgba(), 'RGBA') if hasattr(S, 'rgba') else S
            Wd, Ht, AX, AY = meta
            im = im.resize((max(1, int(im.width * sc_)), max(1, int(im.height * sc_))), Image.LANCZOS)
            cache[key] = (im, AX * sc_, AY * sc_)
        im, ax, ay = cache[key]
        items.append((y, im, int(x - ax), int(y - ay)))
    # the corn: an irregular field following the land, hedged, its plants in gold rows at the same factor as everything
    # else (the near rows are 46 px apart, so 9 px here), every plant a tuft lit on top and dark below, soil between
    cz = vnoise(VW, VH, 300, seed + 61, wrap=False) - .5
    corn = (((xs - U(1300)) / U(250)) ** 2 + ((ys - U(450)) / U(200)) ** 2 + cz * .9 < 1) & ~acre & ~roadm & ~water
    img_c = np.array(base).astype(np.float32)
    rp = 46 * sc_                                                           # row pitch on the work canvas
    cp = 34 * sc_                                                           # plant pitch along a row
    ry = ys + 30 * np.sin(xs * .002 + 1) + (vnoise(VW, VH, 400, seed + 67, wrap=False) - .5) * 60   # rows follow the land
    rk = (ry // rp).astype(np.int64)
    ph = (ry % rp) / rp
    jx = hash2(rk, np.zeros_like(rk), 62) * cp
    pk = ((xs + jx) // cp).astype(np.int64)
    pp = ((xs + jx) % cp) / cp
    # each row one ridge of plants touching: a scalloped lit top (a crown per plant), the body gold, its foot in shadow,
    # a thin dark soil line between rows; a dark leaf tick here and there
    bump = np.sin(pp * np.pi) * (.6 + .4 * hash2(rk, pk, 63))
    top = .22 - .14 * bump
    ridge = (ph > top) & (ph < .8)
    ridge &= ~((hash2(rk, pk, 64) < .05) & (np.abs(pp - .5) < .3))            # a missing plant here and there
    wave = .88 + .28 * vnoise(VW, VH, 160, seed + 31, wrap=False)
    soil = np.array((70, 54, 34), np.float32)
    lit = np.array((214, 178, 88), np.float32)
    midc = np.array((176, 140, 64), np.float32)
    dark = np.array((116, 88, 42), np.float32)
    rel_ = (ph - top) / (.8 - top)
    cc = np.where((rel_ < .28)[..., None], lit, np.where((rel_ < .7)[..., None], midc, dark))
    tick = ridge & (np.abs(pp - (.3 + .4 * hash2(rk, pk, 66))) < .04) & (rel_ > .45) & (rel_ < .8) & (hash2(rk, pk, 67) > .7)
    cc = np.where(tick[..., None], dark, cc)
    cc = np.where(ridge[..., None], cc * wave[..., None], soil * (.85 + .2 * wave[..., None]))
    img_c[corn, :3] = cc[corn]
    ch = corn & ~nd.binary_erosion(corn, iterations=int(5 * sc_ * 2.5))
    img_c[ch, :3] = np.array((50, 64, 36), np.float32)
    img_c[ch & (hash2((xs // 7).astype(np.int64), (ys // 7).astype(np.int64), 65) > .5), :3] = np.array((66, 82, 44), np.float32)
    base = Image.fromarray(np.clip(img_c, 0, 255).astype(np.uint8), 'RGBA')
    # woods massed into stands (a slow field), each tree its own kind and seed among a dozen per kind, none on fields,
    # roads, water, the Acre, the corn or the town
    wood = vnoise(VW, VH, 260, seed + 7, wrap=False)
    town = ((xs - U(1700)) / U(260)) ** 2 + ((ys - U(480)) / U(150)) ** 2 < 1
    blocked = fieldm | water | roadm | acre | corn | town
    stand = (wood > .57) & ~blocked
    stand = nd.binary_erosion(stand, iterations=int(10 * sc_))
    canopy = np.array((40, 52, 32), np.float32) * (.85 + .3 * vnoise(VW, VH, 30, seed + 71, wrap=False))[..., None]
    img_c = np.array(base).astype(np.float32)
    img_c[stand, :3] = canopy[stand]
    base = Image.fromarray(np.clip(img_c, 0, 255).astype(np.uint8), 'RGBA')
    for (x, y) in poisson(VW, VH, max(6, 48 * sc_), seed=seed + 4, dens=lambda x, y: .95 if wood[int(y), int(x)] > .55 else (.03 if wood[int(y), int(x)] > .4 else 0)):
        if blocked[int(y), int(x)]:
            continue
        r = hash2(int(x), int(y), 6)
        kind = 'pine' if r < .3 else ('olive' if r < .82 else 'russet')
        k = int(hash2(int(x), int(y), 9) * 10)

        def mk(kind=kind, k=k):
            sd = 7000 + k * 977 + len(kind)
            return N.pine(seed=sd, variant=sd % 3) if kind == 'pine' else N.oak(kind, seed=sd)
        put((kind, k), mk, x, y)
    for (x, y) in hedge_trees:                                           # a hedge tree now and then along the field borders
        if water[y, x] or roadm[y, x] or corn[y, x] or town[y, x]:
            continue
        kind = 'olive' if hash2(x, y, 36) < .7 else 'pine'
        k = int(hash2(x, y, 37) * 10)
        put((kind, k), lambda kind=kind, k=k: (N.pine(seed=7000 + k * 977 + 4, variant=k % 3) if kind == 'pine' else N.oak(kind, seed=7000 + k * 977 + 5)), x, y)
    # the farm, and the town round its square with the church and its steeple
    import house2x as Hs
    put(('farmhouse',), lambda: Hs.farmhouse(night=True)[:2], U(940), U(520))
    put(('barn',), lambda: SP.building(77, w=330, wall_h=150, roof_h=130, wall='board', paint='board', roof='roof', windows=1, door=True, chimney=False, damage=.5), U(880), U(500))
    for i, (x, y) in enumerate([(1560, 400), (1640, 390), (1720, 380), (1800, 395), (1600, 560), (1690, 575), (1790, 560), (1860, 470), (1530, 480)]):
        kw = dict(w=int(260 + (i * 37) % 160), wall_h=int(140 + (i * 23) % 60), roof_h=int(110 + (i * 17) % 40),
                  wall=['clap', 'brick', 'clap', 'stone'][i % 4], roof=['slate', 'roof', 'slate', 'roof'][i % 4], windows=2, night=True, damage=.2)
        put(('house', i), lambda kw=kw, i=i: SP.building(400 + i * 13, **kw), U(x), U(y))
    put(('steeple',), lambda: SP.steeple(4, stain=False), U(1760), U(330))
    put(('church',), lambda: SP.building(611, w=360, wall_h=200, roof_h=170, wall='stone', roof='slate', windows=2, gable='front', night=True, damage=.2), U(1850), U(330))
    put(('spire',), lambda: SP.steeple(1), U(2420), U(900))
    for (y, im, x, yy) in sorted(items, key=lambda t: t[0]):
        if x < VW and yy < VH and x + im.width > 0 and yy + im.height > 0:
            cx0, cy0 = max(0, x), max(0, yy)
            crop = im.crop((cx0 - x, cy0 - yy, min(im.width, VW - x), min(im.height, VH - yy)))
            base.alpha_composite(crop, (cx0, cy0))
    small = np.asarray(base.convert('RGB').resize((Wf, Hf), Image.LANCZOS)).astype(np.float32)
    # distance: colour drains with the haze, reds first and toward a grey-brown (never pink); then the land goes
    # lighter and cooler in soft bands the further it lies from the rim (down the frame)
    red = np.clip((small[..., 0:1] - 1.35 * small[..., 1:2]) / 30, 0, 1)
    gb = np.array([104, 98, 82], np.float32) * (small.mean(-1, keepdims=True) / 95)
    small = small * (1 - .8 * red) + gb * .8 * red
    g = small.mean(-1, keepdims=True)
    small = small * .86 + g * .14
    yy = np.arange(Hf, dtype=np.float32)[:, None, None] / Hf
    band = np.floor(yy * 4 + (vnoise(Wf, Hf, 220, seed + 41, wrap=False)[..., None] - .5) * .9) / 4
    band = np.clip(band, 0, 1)
    k = .32 * band[..., 0]
    mean = small.mean((0, 1), keepdims=True)
    small = small * (1 - .25 * band) + mean * .25 * band                    # less contrast further off
    small = small * (1 - k[..., None]) + np.array([172, 186, 206], np.float32) * k[..., None]
    return small


# ---------------------------------------------------------------- 6. the drive in: over the rim, the valley below, the No. 9 on its viaduct
def rim():
    card = P.Card()
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    EDGE = lambda x: 560 + 40 * np.sin(x * .004 + 2) + 18 * np.sin(x * .017)
    NOTCH = [(1760, 1600), (1800, 300), (1860, 210), (2140, 210), (2200, 300), (2230, 1600)]
    ROAD = [(-40, 300), (400, 330), (800, 420), (1060, 470), (1180, 500)]
    RAMP = [(1180, 500), (1060, 640), (900, 800), (780, 900)]
    layers = [
        ('path', lambda x, y: np.maximum(30 - P.seg_dist(x, y, ROAD), P.ell_f(x, y, 1200, 520, 150, 46)), 5),
        ('dirt', lambda x, y: P.ell_f(x, y, 1180, 520, 220, 70) - 6, 8),
    ]
    g = G.Ground(W, H, layers, set(), set(), seed=77)
    g.render()
    img = g.img
    P.remap(img, g.L == 0, G.GPAL['grass'], [hx(c) for c in ['#141e18', '#2a3c2c', '#344834', '#384c36', '#3e523a', '#5a6c4c']])
    # the valley far below: the overview painted at 6 px a pace, the farm, the Acre, the corn, the town, the river
    VT = 520                                                           # the far valley fills the frame below this row
    fv = far_valley(W, H - VT, f=.2)
    vb = np.zeros((H, W, 3), np.float32)
    vb[VT:] = fv
    # under the viaduct: a gorge. Its walls fall away into haze; no far ground shows above the haze line
    gorge = poly(xs, ys, NOTCH) & (ys < EDGE(xs) + 300)
    gz = np.clip((ys - 640) / 200, 0, 1) ** 1.6
    deep = np.array([22, 26, 34], np.float32) * (1 - gz[..., None]) + np.array([140, 154, 178], np.float32) * gz[..., None]
    # its walls: broken rock falling away on both sides, lit on the west wall, in shade on the east, lost in the haze below
    xl, xr = 1810 + (ys - 210) * .04, 2190 - (ys - 210) * .04
    Rk = np.array(RAMPS['cliff'], np.float32)
    facet = nd.gaussian_filter(hash2((xs // 14).astype(np.int64), (ys // 22).astype(np.int64), 21).astype(np.float32), 3)
    lw = (xs < xl + 90 - (ys - 210) * .12)
    rw = (xs > xr - 90 + (ys - 210) * .12)
    wallc = np.where(lw[..., None], Rk[np.clip((3 + (facet > .6) - (facet < .25)).astype(int), 0, 5)], Rk[np.clip((2 + (facet > .7) - (facet < .3)).astype(int), 0, 5)])
    fade = np.clip(1 - (ys - 260) / 300, 0, 1)[..., None] * .8
    gcol = np.where((lw | rw)[..., None], wallc * fade + deep * (1 - fade), deep)
    gcol = nd.gaussian_filter(gcol, (6, 26, 0))                       # no hard vertical bands under the arches
    vb[gorge] = gcol[gorge]
    # the drop's haze: the cliff's foot sinks into a thick cool band, so the near and the far never touch; the valley
    # itself is shaded toward that haze, thinning with distance down the frame
    vb = vb * .85 + np.array([170, 184, 206], np.float32) * .15         # the air between you and the valley
    low = (ys > EDGE(xs)) | poly(xs, ys, NOTCH)
    img[low] = np.clip(vb[low], 0, 255).astype(np.uint8)
    L = np.where(low, 0, 1).astype(np.int16)
    f, face, rel = P.cliffs(img, L, face_px=250, mat='cliff', seed=12)
    # the gorge's two walls, seen from above: rock falling away on each side of the notch into the haze
    for (sgn, xe) in ((-1, 1800), (1, 2200)):
        wall = poly(xs, ys, NOTCH) & (np.abs(xs - (xe + sgn * -1 * 0)) < 70) & (ys < EDGE(xs) + 300)
        wall &= ((xs - xe) * sgn < 0) & ((xs - xe) * sgn > -70)
        sh = np.clip(((xs - xe) * -sgn) / 70, 0, 1)
        Rk = np.array(RAMPS['cliff'], np.float32)
        tone = np.where(sgn < 0, 3, 2) - (sh > .5)
        cw = np.clip(1 - (ys - 220) / 520, 0, 1)
        col = Rk[np.clip(tone + (hash2((xs // 9).astype(np.int64), (ys // 16).astype(np.int64), 9) > .6), 0, 5).astype(int)]
        col = nd.gaussian_filter(col, (10, 5, 0))                     # seen through the arches: soft, no blocks or bands
        img[wall] = (col[wall] * cw[wall, None] + img[wall] * (1 - cw[wall, None])).astype(np.uint8)
    # the gorge's back wall fades down into the deep, with no hard foot under the viaduct
    nt = poly(xs, ys, NOTCH) & (ys > 290) & (ys < EDGE(xs) + 300)             # the face and its foot shadow both
    tb = np.clip((ys - 290) / 170, 0, 1)[..., None]
    vbs = nd.gaussian_filter(vb, (4, 12, 0))
    img[nt] = (img[nt] * (1 - tb[nt]) + vbs[nt] * tb[nt]).astype(np.uint8)
    # Route 9 down the face: a ramp cut into it, between dark cheeks
    sd = P.seg_dist(xs, ys, RAMP)
    rm = (sd < 30) & f & ~(ys < EDGE(xs) - 4)
    down = np.clip(rel, 0, 1)
    rc = np.array([124, 96, 64], np.float32) * (1 - .35 * down[..., None])
    img[rm] = rc[rm].astype(np.uint8)
    img[rm & ((ys.astype(int) // 10) % 3 == 0)] = (img[rm & ((ys.astype(int) // 10) % 3 == 0)] * .85).astype(np.uint8)
    cheek = f & (sd >= 30) & (sd < 46)
    img[cheek] = np.array(RAMPS['cliff'][0], np.uint8)
    lipr = f & (sd >= 46) & (sd < 49)
    img[lipr] = np.clip(img[lipr].astype(np.float32) * 1.3 + 14, 0, 255).astype(np.uint8)
    inner = rm & (sd > 24)
    img[inner] = (img[inner] * .7).astype(np.uint8)

    # the viaduct over the notch, the No. 9 on it, its smoke
    S, meta = viaduct(520, 600)
    card.add(S, meta, 1995, 820, 'viaduct')
    S, meta = train(5, True)
    card.add(S, meta, 2000, 230, 'train', sort=700)
    for k in range(6):
        card.glows.append((2000 - S.w // 2 + 156 + k * 190 + 90, 180, (255, 200, 130), .35, 60))
    rail = (np.abs(ys - 228) < 14) & ~low
    img[rail] = np.where(((xs[rail].astype(int) // 16) % 2 == 0)[:, None], np.array((70, 52, 38), np.uint8), np.array((84, 76, 70), np.uint8))
    img[(np.abs(ys - 222) < 2) & ~low] = np.array((40, 40, 46), np.uint8)
    img[(np.abs(ys - 234) < 2) & ~low] = np.array((40, 40, 46), np.uint8)
    # the pull-off at the edge: a rail fence, a sign, the car, you looking down
    for k in range(7):
        S_, meta_ = SP.post_sprite(k, h=46)
        card.add(S_, meta_, 1010 + k * 60, EDGE(1010 + k * 60) - 12, 'post')
    fence = (np.abs(ys - (EDGE(xs) - 30)) < 3) & (xs > 1004) & (xs < 1376)
    img[fence] = np.array((120, 90, 60), np.uint8)
    S, meta = car(1)
    card.add(S, meta, 1290, 470, 'car')
    S, meta = SP.sign(5)
    card.add(S, meta, 900, 470, 'sign')
    person(card, 'm_tee_swept_idle', 'S', 1180, 540)
    # pines along the rim, framing it; crows; deer at the wood's edge
    for (x, y) in poisson(W, 300, 120, seed=21, dens=lambda x, y: .6):
        if abs(x - 1200) > 380 and not (1700 < x < 2300):
            add_tree(card, 'pine' if hash2(int(x), int(y), 3) < .7 else 'russet', x, y + 60, 1 if y < 120 else 0)
    for (x, y) in [(60, 500), (180, 420), (2380, 520), (2480, 430), (700, 480)]:
        add_tree(card, 'pine', x, y)
    S, meta = SP.deer(9)
    card.add(S, meta, 560, 440, 'deer')
    for k in range(5):                                                # crows riding the air over the drop, wings spread
        S, meta = SP.crow(k + 200, 'up')
        card.add(S, meta, 600 + hash2(k, 1, 7) * 1200, 760 + hash2(k, 2, 7) * 500, 'bird', sort=3000)
    grass_decor(card, g.L == 0, ~low, seed=33)
    # compose; a clear morning after rain; mist lying in the valley; shafts; the train's smoke
    base = card.compose(img)
    out = P.split_grade(base, (276, 246, 200), (168, 170, 204), .1, .6) * 1.05
    # the haze of the drop, laid after the light so it stays cool: thickest at the cliff's foot (its lower half and the
    # ramp's end go down into it), thinning down the valley; soft banks of mist moving in it
    foot_y = EDGE(xs) + 250
    hz = np.clip(1 - np.abs(ys - foot_y) / np.where(ys < foot_y, 150, 260), 0, 1) ** 1.4 * .8
    hz = np.where(ys > foot_y, np.maximum(hz, .08), hz) * (low | f)
    gz_ = poly(xs, ys, NOTCH) & (ys < foot_y + 60)
    hz = np.where(gz_, hz * np.clip((ys - 560) / 300, .1, 1), hz)                 # the gorge stays dark down to the haze
    hz = nd.gaussian_filter(hz, 10) * (.85 + .3 * vnoise(W, H, 180, 41, wrap=False))
    out = out * (1 - hz[..., None]) + np.array([.66, .72, .82], np.float32) * hz[..., None]
    mist = P.mist_layer(W, H, [((ys > foot_y - 60) & (ys < foot_y + 240) & low & ~(poly(xs, ys, NOTCH) & (ys < foot_y + 40)), (220, 226, 236), .35)], seed=4)
    out = P.over(out, mist)
    sh = P.shafts(W, H, [(300, -100, 80, 1700, .14), (900, -60, 60, 1600, .12), (1500, 0, 70, 1500, .1)])
    out = out + sh[..., None] * np.array([1.0, .9, .7], np.float32)
    out = P.over(out, P.smoke(W, H, 1600, 200, n=12, seed=5, col=(200, 196, 196), rise=180, drift=-420))
    out = out + P.glow_points(H, W, card.glows)
    return P.to_img(out)


CARDS = {'farm': farm, 'falls': falls, 'square': square, 'lake': lake, 'fen': fen, 'rim': rim}

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    names = sys.argv[2:] or list(CARDS)
    for n in names:
        im = CARDS[n]()
        im.save(os.path.join(out, f'postcard_{n}.png'))
        print(n, im.size)
