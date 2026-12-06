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
from wk import RAMPS, hx, vnoise, hash2, poisson, soft_ellipse, poly, Sprite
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
    """one plant of autumn corn at 2x, chunky like every 2x sprite: a 4 px stalk lit on its left, six to eight leaves 3 px
    thick arching out and down (a lit top edge, a dark underside), a tassel, an ear in its husk; its own seed"""
    rng = np.random.RandomState(seed % (2 ** 31))
    h = h or int(150 + rng.rand() * 36)
    Wd = 96
    a = np.zeros((h + 8, Wd, 4), np.uint8)
    Lf = np.array([hx(c) for c in ['#3a2810', '#6e5022', '#9c7830', '#c09a40', '#d8b85a', '#ecd48a']], np.uint8)
    St = np.array(RAMPS['straw'], np.uint8)
    cx = Wd // 2
    lean = (rng.rand() - .5) * .06

    def put(x, y, c):
        if 0 <= x < Wd and 0 <= y < a.shape[0]:
            a[y, x, :3] = c
            a[y, x, 3] = 255
    for yy in range(16, h + 6):
        x = int(round(cx + lean * (h - yy)))
        for d, c in ((-2, St[4]), (-1, St[3]), (0, St[2]), (1, St[1])):
            put(x + d, yy, c)
    n = 6 + rng.randint(3)
    for k in range(n):
        y0 = int(30 + k * (h - 60) / n + rng.rand() * 10)
        side = -1 if (k + rng.randint(2)) % 2 else 1
        L = 24 + rng.rand() * 16
        lift = 8 + rng.rand() * 10
        sag = 22 + rng.rand() * 10
        dark = y0 > h * .55
        for t in np.linspace(0, 1, int(L * 1.4)):
            xx = int(round(cx + lean * (h - y0) + side * t * L))
            yy = int(round(y0 - lift * t + sag * t * t))
            th = 3 if t < .7 else 2
            for d in range(th):
                c = (Lf[4] if d == 0 else Lf[3]) if not dark else (Lf[3] if d == 0 else Lf[2])
                if t > .85:
                    c = Lf[2]
                put(xx, yy + d, c)
            put(xx, yy + th, Lf[1])
    for k in range(7):          # the tassel
        xx = int(cx + lean * h + (k - 3) * 2)
        top = 4 + abs(k - 3) * 3 + rng.randint(3)
        for yy in range(top, 18):
            put(xx, yy, Lf[5] if yy < top + 3 else Lf[4])
    ey = int(h * .45 + rng.rand() * 16)
    for yy in range(ey, ey + 20):
        for d, c in ((2, Lf[4]), (3, Lf[3]), (4, Lf[3]), (5, Lf[2]), (6, Lf[1])):
            put(cx + d, yy, c)
    m = a[..., 3] > 0
    dn = np.zeros_like(m); dn[:-1] = m[1:]
    e = m & ~dn
    a[e, :3] = (a[e, :3] * .55).astype(np.uint8)
    return Image.fromarray(a, 'RGBA')


def corn_field(card, region, seed, row=44, col=30):
    """the corn: stalks in rows by world position, a little out of line, gaps where a stalk failed"""
    rng = np.random.RandomState(seed)
    x0, y0, x1, y1 = region
    for j, y in enumerate(range(y0, y1, row)):
        off = (j % 2) * col / 2
        for x in np.arange(x0 + off, x1, col):
            X, Y = int(x + (rng.rand() - .5) * 6), int(y + (rng.rand() - .5) * 5)
            if not card.corn_mask(X, Y) or rng.rand() < .05:
                continue
            im = corn_stalk(int(hash2(X, Y, 11) * 1e6))
            card.add_img(im, X, Y, im.width // 2, im.height - 4, 'corn')


def scarecrow_hollow(seed=0):
    """the Hollow by day: a tall scarecrow on its post, a long burlap coat, a rotten pumpkin for a head, straw at the cuffs,
    its arms hung on the crossbar. Always still."""
    Wd, Ht = 150, 330
    S = Sprite(Wd, Ht)
    x, y = S.grid()
    S.put(SP._rect(x, y, 72, 20, 80, 318), 'wood', np.where(x < 75, 4, 2))
    S.put(SP._rect(x, y, 14, 96, 136, 104), 'wood', np.where(y < 99, 4, 2))
    coat = poly(x, y, [(48, 96), (104, 96), (110, 170), (116, 250), (100, 258), (92, 250), (80, 262), (66, 252), (54, 260), (38, 250), (44, 170)])
    st = np.where(x < 62, 4, np.where(x > 92, 2, 3))
    st = np.where((np.abs(x - 76) < 2) & (y > 110), 1, st)                       # the coat's front edge
    S.put(coat, 'cloth', st)
    for (x0_, d_) in ((18, 1), (106, -1)):                                         # the sleeves, hung along the bar
        sl = poly(x, y, [(x0_, 98), (x0_ + 30, 98), (x0_ + 30, 116), (x0_ + 16 + 6 * d_, 132), (x0_ + 2, 124)])
        S.put(sl, 'cloth', np.where(y < 104, 4, 2))
    for k in range(6):
        S.put(SP._rect(x, y, 14 + k * 3, 122 + (k % 2) * 4, 16 + k * 3, 134 + (k % 3) * 4), 'straw', 3)
        S.put(SP._rect(x, y, 116 + k * 3, 122 + (k % 2) * 4, 118 + k * 3, 132 + (k % 3) * 5), 'straw', 3)
        S.put(SP._rect(x, y, 50 + k * 10, 252, 53 + k * 10, 266 + (k % 3) * 5), 'straw', 2)
    S.put(SP._rect(x, y, 56, 150, 98, 158), 'rope', 2)                             # a cord for a belt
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
    bank = (rr >= 1) & (rr < 1.10) & (ny > .3)
    img[bank] = (img[bank] * .6).astype(np.uint8)
    # the corn's ground: a dark furrowed earth under the stalks
    card.corn_mask = lambda X, Y: X > 1720 + 60 * math.sin(Y * .006) and Y > 260 and ((X - ACRE[0]) / (ACRE[2] + 70)) ** 2 + ((Y - ACRE[1]) / (ACRE[3] + 60)) ** 2 > 1
    cm = (xs > 1700 + 60 * np.sin(ys * .006)) & (ys > 250) & (((xs - ACRE[0]) / (ACRE[2] + 50)) ** 2 + ((ys - ACRE[1]) / (ACRE[3] + 40)) ** 2 > 1)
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
    base[cz] *= (.86 + .3 * wave[cz] ** 2)[:, None]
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
        ('dirt', lambda x, y: np.maximum(LIP(x) - y, P.ell_f(x, y, PIT[0], PIT[1] - 20, PIT[2] + 30, PIT[3] + 20)), 10),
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
    P.remap(img, (g.L == 2) & top, G.GPAL['dirt'], [hx(c) for c in ['#141214', '#2c2826', '#3e3836', '#46403c', '#504844', '#6a605a']])   # ash
    P.remap(img, (g.L == 0) & top, G.GPAL['grass'], P.BIOME_GRASS['ash'])
    pitm = ((xs - PIT[0]) / (PIT[2] + 30)) ** 2 + ((ys - PIT[1] + 20) / (PIT[3] + 20)) ** 2 < 1
    P.remap(img, (g.L == 2) & pitm, G.GPAL['dirt'], [hx(c) for c in ['#3a3630', '#7a7266', '#a29a88', '#aaa290', '#b4ac98', '#cec6b0']])   # limestone
    # the land's height: the plateau (3) over the valley (0), the quarry stepping down to -2
    L = np.zeros((H, W), np.int16)
    L[top] = 3
    for lv, (sx, sy) in ((-1, (1.0, 1.0)), (-2, (.66, .62)), (-3, (.34, .3))):
        L[((xs - PIT[0]) / (PIT[2] * sx)) ** 2 + ((ys - PIT[1] - (1 - sy) * 60) / (PIT[3] * sy)) ** 2 < 1] = lv
    f, face, rel = P.cliffs(img, L, face_px=108, mat='cliff', seed=4)
    # the quarry's faces in pale stone instead (recut by hand: the benches' joints are straighter)
    qf = f & pitm
    P.remap(img, qf, RAMPS['cliff'], [hx(c) for c in ['#2c2824', '#5a544a', '#837a6c', '#a39a88', '#c0b6a2', '#dcd2bc']])
    # cut stone: straight benches with drill lines, pale where freshly cut
    QR = np.array([hx(c) for c in ['#2c2824', '#5a544a', '#837a6c', '#a39a88', '#c0b6a2', '#dcd2bc']], np.uint8)
    bench = (face % 26)
    qst = np.where(bench < 3, 5, np.where(bench > 22, 1, np.where(rel < .4, 4, 3)))
    qst = np.where((xs.astype(int) % 23 == 0) & (bench > 4) & (bench < 20), 2, qst)
    img[qf] = QR[qst[qf]]
    # caves in the plateau's face, west of the falls
    P.cave(img, 640, LIP(640) + 300, 110, 150, 2)
    P.cave(img, 2240, LIP(2240) + 280, 80, 110, 3)
    # the falls: the river leaves the lip and drops 320 px into the pool
    x0, x1 = 1252, 1372
    P.waterfall(img, x0, x1, int(LIP(1310)) - 10, 744, seed=5)
    P.waterfall(img, 1384, 1414, int(LIP(1400)) + 40, 744, seed=8, width_wobble=3)     # a thin second fall from a ledge
    P.foam(img, 1312, 748, 150, seed=6)
    P.foam(img, 1400, 752, 40, seed=7)
    P.flow_streaks(img, g.L == 4, (1.0, .35), seed=9, density=.004, mask=(ys > 820))
    for (cx_, cy_, r_) in [(1640, 1010, 18), (1150, 880, 12)]:
        P.ripple_ring(img, cx_, cy_, r_)
    # the falls stair: steps cut into the face beside the falls, buried halfway under a rockfall
    stair = [(1700, 760), (1640, 640), (1720, 520), (1680, LIP(1680) - 10)]
    sd = P.seg_dist(xs, ys, stair)
    st = (sd < 30) & (f | (ys > 700) & (ys < 780))
    steps = st & ((ys.astype(int) // 12) % 2 == 0)
    img[st] = np.array((118, 108, 96), np.uint8)
    img[steps] = np.array((146, 136, 120), np.uint8)
    img[st & (sd > 27)] = np.array((40, 34, 36), np.uint8)
    for k in range(14):
        S = P.stone_sprite(700 + k, big=k < 7, mat='cliff')
        t = .35 + .3 * hash2(k, 1, 3)
        bx_ = 1660 + (hash2(k, 2, 3) - .5) * 90
        card.add(S, (S.w, S.h, S.w // 2, S.h - 4), bx_, 600 + (hash2(k, 3, 3) - .2) * 90, 'rockfall')
    P.boulders(card, f & ~pitm, 26, seed=11, region=lambda x, y: abs(x - 1310) > 200)
    # the quarry: a crane on the rim, a cart track down, cut blocks stacked, Maud's hut
    S, meta = SP.building(91, w=260, wall_h=130, roof_h=110, wall='board', paint='board', roof='roof', windows=1, door=True, chimney=True, damage=.4)
    card.add(S, meta, 1020, 880, 'hut')
    crane = Sprite(260, 420)
    x_, y_ = crane.grid()
    crane.put(SP._rect(x_, y_, 40, 60, 56, 410), 'wood', np.where(x_ < 46, 4, 2))
    crane.put(SP._rect(x_, y_, 40, 54, 250, 68), 'wood', np.where(y_ < 58, 4, 3))
    for k in range(6):
        crane.put(np.abs((x_ - 56) - (y_ - 68) * .9 - k * 40) < 3, 'wood', 2)
    crane.put(SP._rect(x_, y_, 220, 68, 223, 250), 'rope', 2)
    crane.put(SP._rect(x_, y_, 204, 250, 240, 276), 'stone', 4)
    crane.put(SP._rect(x_, y_, 24, 396, 72, 412), 'stone', 3)
    crane.outline(lit_step=None)
    card.add(crane, (260, 420, 48, 410), 860, 960, 'crane')
    for k, (bx_, by_) in enumerate([(300, 930), (360, 950), (330, 900), (1100, 1000), (1150, 1010)]):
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
    S, meta = SP.deer(2)
    card.add(S, meta, 1900, 1060, 'deer')
    for k in range(7):
        S, meta = SP.crow(k + 50, 'up' if k % 2 else 'down')
        card.add(S, meta, 1100 + hash2(k, 1, 9) * 500, 420 + hash2(k, 2, 9) * 260, 'bird', sort=3000)
    person(card, 'f_crop_bob_idle', 'N', 1560, 1250)
    grass_decor(card, g.L == 0, ys > LIP(xs) + 340, seed=21)
    # compose, light (a clear morning after rain), the spray, a rainbow in it, shafts down the falls
    base = card.compose(img)
    out = P.split_grade(base, (276, 252, 214), (176, 184, 214), .1, .6) * 1.08
    mist = P.mist_layer(W, H, [(np.hypot((xs - 1310) / 1.4, ys - 740) < 300, (240, 246, 248), .95)], seed=3)
    out = P.over(out, mist)
    fog = P.mist_layer(W, H, [(ys < LIP(xs) - 40, (196, 196, 204), .35)], seed=8)
    out = P.over(out, fog)
    # the rainbow: a faint arc in the spray
    d = np.hypot(xs - 1310, (ys - 980) * 1.0)
    arc = np.clip(1 - np.abs(d - 300) / 24, 0, 1) * (ys < 900) * np.clip((260 - np.abs(xs - 1310)) / 260, 0, 1)
    hue = np.clip((d - 276) / 48, 0, 1)
    rb = np.stack([np.interp(hue, [0, .5, 1], [.9, .2, .3]), np.interp(hue, [0, .5, 1], [.3, .8, .4]), np.interp(hue, [0, .5, 1], [.2, .3, .9])], -1)
    out = out + rb * arc[..., None] * .22
    sh = P.shafts(W, H, [(1100, 0, 60, 1000, .14), (1400, 60, 40, 800, .1)])
    out = out + sh[..., None] * np.array([1.0, .95, .8], np.float32)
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
    """a string of lamps between two poles: a dark wire hanging in a curve, bulbs along it"""
    im = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    (x0, y0), (x1, y1) = pts
    line = []
    for t in np.linspace(0, 1, 60):
        line.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)))
    d.line(line, fill=(26, 20, 18), width=2)
    for k in range(1, n):
        t = k / n
        bx, by = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t) + 6
        d.rectangle((bx - 3, by - 2, bx + 3, by + 5), fill=(255, 226, 170), outline=(60, 40, 20))
        if glows is not None:
            glows.append((bx, by + 2, col, .55, 16))
    return np.asarray(im).astype(np.float32) / 255


def long_table(seed, w=640):
    """a trestle table laid for the Supper: a cloth, plates, bread, pies, pumpkins, candle lamps, benches either side"""
    rng = np.random.RandomState(seed)
    Ht = 130
    S = Sprite(w, Ht)
    x, y = S.grid()
    S.put(SP._rect(x, y, 0, 10, w, 30), 'wood', np.where(y < 14, 4, 3))                     # the back bench
    S.put(SP._rect(x, y, 6, 30, 14, 46) | SP._rect(x, y, w - 14, 30, w - 6, 46), 'wood', 2)
    S.put(SP._rect(x, y, 10, 40, w - 10, 92), 'canvas', np.where(y < 46, 5, np.where(y > 84, 3, 4)))  # the cloth
    S.put(SP._rect(x, y, 10, 88, w - 10, 96) & (((x // 14) % 2) == 0), 'canvas', 2)           # its hem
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
    SQ = (300, 700, 2260, 1420)
    layers = [
        ('path', lambda x, y: np.maximum(48 - np.abs(y - STREET_Y - 10 * np.sin(x * .002)),
                                         120 - np.sqrt(np.maximum(0, np.maximum(SQ[0] + 120 - x, x - SQ[2] + 120)) ** 2 +
                                                       np.maximum(0, np.maximum(SQ[1] + 60 - y, y - SQ[3] + 120)) ** 2)), 5),
        ('dirt', lambda x, y: P.ell_f(x, y, 2330, 300, 200, 90), 8),
    ]
    g = G.Ground(W, H, layers, set(), set(), seed=44)
    g.render()
    img = g.img
    P.remap(img, g.L == 0, G.GPAL['grass'], P.BIOME_GRASS['town'])
    cob = g.L == 3
    cobbles(img, cob, seed=7)
    kerb = cob & ~nd.binary_erosion(cob, iterations=6)
    img[kerb] = np.array((104, 96, 90), np.uint8)
    img[kerb & ~nd.binary_erosion(cob, iterations=2)] = np.array((60, 54, 52), np.uint8)
    # Church Hill behind the street on the right: a terrace with its face
    L = np.zeros((H, W), np.int16)
    hill = (xs > 1930 + 40 * np.sin(ys * .01)) & (ys < 420 + 24 * np.sin(xs * .01))
    L[hill] = 1
    f, face, rel = P.cliffs(img, L, face_px=96, mat='cliff', seed=9)
    stair = (np.abs(xs - 2000) < 40) & f
    img[stair] = np.where((((ys[stair].astype(int)) // 12) % 2 == 0)[:, None], np.array((150, 140, 124), np.uint8), np.array((118, 108, 96), np.uint8))
    # Main Street: Agnes's, Coyle's store (the Coyles' rooms over it), the post office, Dunn's office, the hall
    B = [(150, 'agnes', dict(w=300, wall_h=150, roof_h=140, paint='paint', roof='roof', windows=2, porch=True)),
         (560, 'coyle', dict(w=480, wall_h=210, roof_h=150, paint='paint', roof='slate', windows=3, sign=True, awning='curtain', shop=True, chimney=True)),
         (960, 'post', dict(w=300, wall_h=160, roof_h=120, wall='brick', roof='slate', windows=2, sign=True)),
         (1310, 'dunn', dict(w=320, wall_h=150, roof_h=120, paint='paint', roof='roof', windows=2, sign=True)),
         (1680, 'hall', dict(w=380, wall_h=220, roof_h=150, wall='stone', roof='slate', windows=3, gable='front'))]
    for i, (bx, name, kw) in enumerate(B):
        S, meta = SP.building(200 + i * 31, night=True, damage=.25, **kw)
        x0, y0 = card.add(S, meta, bx, STREET_Y - 70, name)
        for (lx, ly) in getattr(S, 'lights', []):
            card.glows.append((x0 + lx, y0 + ly, (255, 196, 120), .8, 30))
            card.lamps.append((x0 + lx, STREET_Y - 30, 220, .45, (255, 180, 110)))
        if hasattr(S, 'chimney'):
            card.smoke = getattr(card, 'smoke', []) + [(x0 + S.chimney[0], y0 + S.chimney[1])]
    # the church on the hill, its bell tower
    S, meta = SP.building(611, w=360, wall_h=200, roof_h=170, wall='stone', roof='slate', windows=2, gable='front', night=True, damage=.2)
    card.add(S, meta, 2330, 400, 'church')
    S, meta = SP.steeple(2, stain=False)
    card.add(S, meta, 2090, 404, 'tower', sort=406)
    # the square: the dry fountain, the long tables, benches, the seating board, planters with trees, lamp posts
    S, meta = SP.fountain(1)
    card.add(S, meta, 1280, 1080, 'fountain')
    for (cx, cy, w_) in [(720, 900, 700), (1840, 900, 700), (720, 1260, 640), (1840, 1260, 640)]:
        S, meta = long_table(int(cx + cy), w_)
        card.add(S, meta, cx, cy, 'table')
    S, meta = chalkboard()
    card.add(S, meta, 1290, 800, 'board')
    for (x, y) in [(380, 760), (2200, 760), (380, 1400), (2200, 1400)]:
        S, meta = SP.lamp(int(x), lit=True)
        card.add(S, meta, x, y, 'lamp')
        card.lamps.append((x, y - 10, 300, .6, (255, 186, 110)))
        card.glows.append((x, y - 140, (255, 210, 150), 1.0, 22))
    for (x, y) in [(150, 1300), (2420, 1250), (150, 900)]:
        add_tree(card, 'russet' if x < 1000 else 'olive', x, y)
    for (bx, by, kw) in [(150, 1180, dict(w=280, wall_h=150, roof_h=120, paint='paint', roof='roof', windows=2)),
                         (2420, 1110, dict(w=280, wall_h=150, roof_h=120, wall='brick', roof='slate', windows=2))]:
        S, meta = SP.building(int(bx + by), night=True, damage=.3, **kw)
        x0, y0 = card.add(S, meta, bx, by, 'house')
        for (lx, ly) in getattr(S, 'lights', []):
            card.glows.append((x0 + lx, y0 + ly, (255, 196, 120), .8, 30))
    for (x, y) in [(520, 1440), (2040, 1440), (1000, 1440), (1560, 1440)]:
        S, meta = SP.bench(int(x))
        card.add(S, meta, x, y, 'bench')
    for (x, y) in [(470, 700), (2090, 700)]:
        for k in range(3):
            S, meta = planter(int(x) + k)
            card.add(S, meta, x + k * 46 - 46, y + (k % 2) * 8, 'planter')
    S, meta = SP.stall(3, 'curtain')
    card.add(S, meta, 2390, 760, 'stall')
    # people: setting the tables, talking, a cat under a bench
    for (look, pose, x, y) in [('f_plaid_bob_idle', 'S', 560, 1010), ('m_tee_swept_idle', 'E', 980, 1000), ('f_crop_bob_idle', 'W', 1560, 1000),
                               ('m_tee_swept_idle', 'N', 1900, 1080), ('f_plaid_bob_idle', 'S', 1320, 760), ('f_crop_bob_idle', 'S', 820, 660)]:
        person(card, look, pose, x, y)
    S, meta = SP.cat(2)
    card.add(S, meta, 640, 1290, 'cat')
    for (x, y) in [(1100, 1380), (1180, 1400), (1460, 1390)]:
        S, meta = SP.crow(int(x), 'perch')
        card.add(S, meta, x, y, 'pigeon')
    grass_decor(card, g.L == 0, ys > 0, seed=5, flowers=True)
    # compose, dusk, the lamps, the strings of lamps over the tables, chimney smoke
    base = card.compose(img)
    import w0
    out = w0.dusk_split(base) * 1.05
    out = out + P.light_pools(out, card.lamps, H, W) * .7
    for (a_, b_) in [((380, 640), (2200, 640)), ((380, 640), (1280, 820)), ((2200, 640), (1280, 820)), ((380, 1240), (2200, 1240)),
                     ((380, 760), (2200, 760))]:
        out = lamp_string(out, (a_, b_), sag=70, n=22, glows=card.glows)
    for (sx_, sy_) in getattr(card, 'smoke', []):
        out = P.over(out, P.smoke(W, H, sx_, sy_, n=8, seed=int(sx_), col=(120, 110, 120)))
    out = out + P.glow_points(H, W, card.glows)
    return P.to_img(out)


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
    S = Sprite(220, 120)
    x, y = S.grid()
    hull = (((x - 110) / 100) ** 2 + ((y - 70) / 26) ** 2 <= 1) & (y > 56)
    S.put(hull, 'wood', np.where(y < 66, 4, np.where(y > 84, 2, 3)))
    inside = (((x - 110) / 88) ** 2 + ((y - 64) / 14) ** 2 <= 1)
    S.put(inside, 'wood', 1)
    S.put(SP._rect(x, y, 60, 56, 66, 72) | SP._rect(x, y, 150, 56, 156, 72), 'wood', 3)
    if lantern:
        S.put(SP._rect(x, y, 176, 6, 179, 60), 'wood', 2)
        S.put(SP._rect(x, y, 170, 10, 186, 30), 'lit', 4)
    S.outline(lit_step=None)
    return S, (220, 120, 110, 90)


# ---------------------------------------------------------------- 4. Black Lake at dusk: the drowned spire, Nan's ferry house
def lake():
    card = P.Card()
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    SHORE = lambda x: 430 + 40 * np.sin(x * .003 + 1) + 16 * np.sin(x * .011)
    layers = [
        ('water', lambda x, y: np.minimum(y - SHORE(x), -P.ell_f(x, y, 2620, 1500, 420, 300)), 9),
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
    for (cx, cy, w_, d_) in [(1400, 1060, 300, 140), (1900, 1180, 260, 120), (1240, 1320, 240, 110), (2140, 900, 220, 100),
                             (1700, 1380, 280, 100), (1060, 900, 200, 90)]:
        r = water & (np.abs(xs - cx) < w_ / 2) & (ys > cy - d_) & (ys < cy)
        img[r] = (img[r] * .7 + WR[0] * .3).astype(np.uint8)
        ridge = r & (np.abs(ys - (cy - d_ * .6)) < 3)
        img[ridge] = (img[ridge] * .6 + WR[3] * .4).astype(np.uint8)
        top = r & (ys < cy - d_ + 4)
        img[top] = (img[top] * .55 + WR[3] * .45).astype(np.uint8)
        for k in range(3):                          # windows, dark
            wx = int(cx - w_ / 2 + (k + 1) * w_ / 4)
            img[r & (np.abs(xs - wx) < 10) & (ys > cy - d_ * .45) & (ys < cy - d_ * .2)] = (img[r & (np.abs(xs - wx) < 10) & (ys > cy - d_ * .45) & (ys < cy - d_ * .2)] * .6).astype(np.uint8)
    # the sky's last light lying on the water in a band, and wind lanes
    band = np.exp(-((ys - 760) / 220) ** 2) * water
    img[:] = np.clip(img.astype(np.float32) + band[..., None] * np.array([60, 34, 40]), 0, 255).astype(np.uint8)
    P.flow_streaks(img, water, (1.0, .05), seed=2, density=.0004, mask=(np.sin(ys * .02) > .6))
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
    for k, x in enumerate(range(140, 2560, 210)):
        y = int(SHORE(x) - 30)
        S, meta = SP.lamp(k, lit=True)
        card.add(S, meta, x, y, 'lantern')
        card.glows.append((x, y - 142, (255, 206, 140), .9, 20))
        card.lamps.append((x, y + 10, 200, .5, (255, 180, 110)))
        # its streak of light on the water below
        for d in range(0, 160, 6):
            yy, xx = y + 40 + d, x + int(4 * math.sin(d * .3))
            if 0 <= yy < H and 0 <= xx < W and water[yy, xx]:
                img[yy, max(0, xx - 3):xx + 3] = np.clip(img[yy, max(0, xx - 3):xx + 3].astype(np.float32) + 90 * (1 - d / 160), 0, 255).astype(np.uint8)
    # paper lanterns set on the water, drifting out from the shore
    rng = np.random.RandomState(12)
    for k in range(16):
        x, y = 400 + rng.rand() * 1700, 560 + rng.rand() * 420
        if not water[int(y), int(x)]:
            continue
        lt = Sprite(30, 30)
        x_, y_ = lt.grid()
        lt.put(SP._rect(x_, y_, 6, 10, 24, 24), 'paper', np.where(y_ < 14, 5, 4))
        lt.put(SP._rect(x_, y_, 4, 22, 26, 26), 'wood', 2)
        lt.outline(lit_step=None)
        card.add(lt, (30, 30, 15, 26), x, y, 'paperlantern')
        card.glows.append((x, y - 10, (255, 196, 120), .7, 14))
        for d in range(0, 50, 4):
            yy = int(y + 6 + d)
            if yy < H:
                img[yy, int(x) - 2:int(x) + 2] = np.clip(img[yy, int(x) - 2:int(x) + 2].astype(np.float32) + 70 * (1 - d / 50), 0, 255).astype(np.uint8)
    for (x, y) in [(2380, 1350), (2480, 1260), (2300, 1460)]:
        add_tree(card, 'willow', x, y)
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
    import w0
    out = w0.dusk_split(base) * 1.08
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
    P.remap(img, water, G.GPAL['water'], [hx(c) for c in ['#060a0a', '#0c1614', '#122020', '#182826', '#22362e', '#5a7066']])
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
        card.glows.append((hx0 + lx, hy0 + ly, (220, 200, 140), .5, 24))
    # white dead trees standing in the water and on the peat, reeds in clumps, lilies, a heron, frogs
    rng = np.random.RandomState(4)
    for (x, y) in poisson(W, H - 300, 230, seed=8, dens=lambda x, y: .55):
        X, Y = x, y + 300
        if P.seg_dist(np.array([X]), np.array([Y]), WALK)[0] < 90:
            continue
        sd = tree_seed(X, Y)
        S, meta = SP.dead_tree(sd, bone=True)
        card.add(S, meta, X, Y, 'tree')
    for k, (x, y) in enumerate(poisson(W, H, 110, seed=9, dens=lambda x, y: .45)):
        if y > 260 and (water[int(y), int(x)] or g.wdist[int(y), int(x)] < 30 if False else True):
            S = G.reeds(seed=k)
            card.add(S, (S.w, S.h, 10, 33), x, y, 'reeds')
    lil = [G.lily(k) for k in range(3)]
    for (x, y) in poisson(W, H, 36, seed=16, dens=lambda x, y: .5 if water[int(y), int(x)] else 0):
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
    mist = P.mist_layer(W, H, [(ys > 0, (176, 192, 188), .62), (ys < 700, (196, 206, 204), .45)], seed=11)
    out = P.over(out, mist)
    wisps = [(x, y, (190, 255, 214), .9, 10) for (x, y) in [(980, 700), (1240, 860), (1520, 640), (1900, 1120), (2280, 900), (700, 1300), (1700, 1360)]]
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
    S = Sprite(w, h)
    x, y = S.grid()
    S.put(SP._rect(x, y, 0, 0, w, 40), 'stone', np.where(y < 6, 5, np.where(y > 34, 2, 4)))
    S.put(SP._rect(x, y, 0, 40, w, h), 'stone', 3)
    bh = ((y - 40) % 18).astype(int)
    col = ((x + ((y - 40) // 18 % 2) * 14) % 28).astype(int)
    S.put(SP._rect(x, y, 0, 40, w, h) & ((bh == 17) | (col == 27)), 'stone', 1)
    n = 3
    for i in range(n):
        cx = (i + .5) * w / n
        arch = (((x - cx) / (w / n * .36)) ** 2 + ((y - h) / (h * .78)) ** 2) < 1
        S.mat[arch & (y > 40)] = -1          # the valley shows through the arches
        ring = ((((x - cx) / (w / n * .36 + 8)) ** 2 + ((y - h) / (h * .78 + 8)) ** 2) < 1) & ~arch & (y > 40)
        S.put(ring, 'stone', 4)
    S.put(SP._rect(x, y, 0, 0, 6, h), 'stone', 4)
    S.outline(lit_step=None)
    return S, (w, h, w // 2, h - 2)


# ---------------------------------------------------------------- 6. the drive in: over the rim, the valley below, the No. 9 on its viaduct
def rim():
    card = P.Card()
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    EDGE = lambda x: 560 + 40 * np.sin(x * .004 + 2) + 18 * np.sin(x * .017)
    NOTCH = [(1760, 1600), (1800, 300), (1860, 210), (2140, 210), (2200, 300), (2230, 1600)]
    ROAD = [(-40, 300), (400, 330), (800, 420), (1060, 470), (1180, 500)]
    RAMP = [(1180, 500), (1000, 700), (700, 900), (500, 1100), (300, 1300), (100, 1560)]
    layers = [
        ('path', lambda x, y: np.maximum(30 - P.seg_dist(x, y, ROAD), P.ell_f(x, y, 1200, 520, 150, 46)), 5),
        ('dirt', lambda x, y: P.ell_f(x, y, 1180, 520, 220, 70) - 6, 8),
    ]
    g = G.Ground(W, H, layers, set(), set(), seed=77)
    g.render()
    img = g.img
    P.remap(img, g.L == 0, G.GPAL['grass'], [hx(c) for c in ['#141e18', '#2a3c2c', '#344834', '#384c36', '#3e523a', '#5a6c4c']])
    # the valley far below: the overview painted at 6 px a pace, the farm, the Acre, the corn, the town, the river
    import w1v3_render as V
    if not hasattr(V.W3, '_TP'):
        pass
    vb, _ = V.render3(6, (150, 190, 150 + W / 6, 190 + H / 6), overview=True)
    vb = np.asarray(vb.convert('RGB')).astype(np.float32)
    vb = vb * .78 + np.array([150, 160, 176]) * .22                        # the haze of the drop
    low = (ys > EDGE(xs)) | poly(xs, ys, NOTCH)
    img[low] = vb[low].astype(np.uint8)
    L = np.where(low, 0, 1).astype(np.int16)
    f, face, rel = P.cliffs(img, L, face_px=250, mat='cliff', seed=12)
    # Route 9 down the face: a ramp cut into it, between dark cheeks
    sd = P.seg_dist(xs, ys, RAMP)
    rm = (sd < 30) & (f | (ys < EDGE(xs) + 260)) & ~(ys < EDGE(xs) - 4)
    img[rm & f] = np.array((124, 96, 64), np.uint8)
    img[rm & f & ((ys.astype(int) // 10) % 3 == 0)] = np.array((104, 80, 54), np.uint8)
    img[(sd >= 30) & (sd < 40) & f] = np.array(RAMPS['cliff'][0], np.uint8)
    # the viaduct over the notch, the No. 9 on it, its smoke
    S, meta = viaduct(520, 470)
    card.add(S, meta, 1995, 690, 'viaduct')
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
    for k in range(9):
        S, meta = SP.crow(k + 200, 'up' if k % 2 else 'down')
        card.add(S, meta, 600 + hash2(k, 1, 7) * 1200, 760 + hash2(k, 2, 7) * 500, 'bird', sort=3000)
    grass_decor(card, g.L == 0, ~low, seed=33)
    # compose; a clear morning after rain; mist lying in the valley; shafts; the train's smoke
    base = card.compose(img)
    out = P.split_grade(base, (276, 246, 200), (168, 170, 204), .1, .6) * 1.05
    mist = P.mist_layer(W, H, [(low & ~f, (226, 228, 234), .5)], seed=4)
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
