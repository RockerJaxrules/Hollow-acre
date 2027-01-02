"""w1v3_render: paint the v3 valley (w1v3_world) as an illustrated world, the overview and its close views.

    python3 w1v3_render.py <out dir>

The ground, water, ways, trees and buildings are drawn by w1v2_render's machinery, pointed at the v3 data. This module adds
what makes it a picture rather than a plan:
- every district's own ground (palette and texture: ash and soot, leaf litter, needles, peat, rot and fungus, limestone,
  corn rows, cobbles);
- the islands;
- the caves in the Gorge's wall and the Sink's rotten pumpkins;
- gentle hills shaded under the light;
- cast shadows under every tree and off every cliff;
- the mist in the Fen, the Gorge and the Sink, and over the lake;
- the glows: embers in Old Marrow, wisps on the Fen, the town's windows and lamps;
- light shafts over the farm and the Gorge;
- a late-afternoon grade: warm in the light, violet in the shade;
- the world's edge going dark and into fog.
Landmarks are drawn larger than life on the overview, so you can find the lookout, the steeple, the windpump, the crane and
the spires from across the valley.
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wk import hash2, poly
import w1v2_render as R
import w1v3_world as W3
import pc2x as P_

R.Wd = W3            # the v2 machinery now draws the v3 valley
wnoise, seg_dist, river_dist = R.wnoise, R.seg_dist, R.river_dist

R.GROUND.update({
    'meadow': [(92, 112, 54), (80, 98, 46), (106, 124, 62)], 'farm': [(108, 130, 56), (94, 114, 48), (126, 146, 66)],
    'town': [(100, 110, 62), (86, 96, 54), (114, 122, 70)], 'ash': [(96, 90, 84), (74, 68, 64), (116, 108, 98)],
    'birch': [(150, 142, 104), (130, 122, 90), (172, 162, 120)], 'pine': [(44, 62, 52), (36, 52, 44), (56, 76, 62)],
    'gorge': [(80, 90, 84), (62, 72, 68), (98, 106, 96)], 'quarry': [(168, 158, 136), (144, 134, 116), (190, 180, 156)],
    'blacklake': [(62, 76, 46), (52, 64, 40), (76, 88, 52)], 'orchard': [(116, 100, 64), (98, 84, 54), (134, 114, 74)],
    'oakwood': [(66, 72, 40), (56, 62, 34), (80, 86, 46)], 'dry': [(142, 130, 84), (124, 112, 72), (160, 146, 98)],
    'greyfield': [(88, 104, 74), (76, 92, 64), (104, 118, 86)], 'fen': [(54, 66, 60), (44, 54, 50), (68, 80, 72)],
    'rot': [(72, 54, 42), (56, 42, 34), (90, 70, 50)], 'corn': [(172, 142, 70), (140, 112, 54), (194, 162, 84)],
    'drowned': [(86, 98, 76), (72, 84, 64), (100, 110, 86)], 'lowfield': [(144, 136, 86), (124, 116, 74), (160, 152, 100)],
    'rim': [(42, 56, 46), (34, 46, 38), (52, 66, 54)], 'valley': [(94, 112, 56), (82, 98, 48), (108, 124, 64)],
    'acre': [(132, 128, 78), (112, 108, 66), (150, 144, 92)], 'wickham': [(90, 104, 62), (78, 92, 54), (104, 116, 70)],
})
R.TREE.update({
    'birch': [(66, 62, 48), (132, 126, 96), (170, 162, 122), (202, 192, 148), (222, 212, 170)],
    'birchgold': [(72, 52, 22), (142, 110, 46), (182, 146, 64), (212, 178, 90), (228, 200, 124)],
})
R.STONE[:] = [(40, 36, 40), (64, 58, 60), (92, 84, 80), (120, 110, 100), (148, 136, 118), (178, 166, 140)]
LANDMARKS = {'lookout': 2.2, 'tower': 1.8, 'steeple': 1.8, 'windpump': 2.0, 'crane': 2.0, 'church': 1.7, 'chapel': 1.6,
             'watch': 1.9, 'deadoak': 1.6, 'hollowtree': 1.4, 'tank': 1.6, 'roofless': 1.3, 'chimney': 1.6, 'mill': 1.5,
             'cave': 1.0, 'bigoak': 1.3, 'post': 2.6, 'covenant': 1.6, 'stone': 1.5}


# ---------------------------------------------------------------- the ground of each biome
_ground_v2 = R.World.ground


def ground3(self):
    _ground_v2(self)
    img, X, Y, s = self.img, self.X, self.Y, self.s
    keys = [k for k, _ in W3.DISTRICTS]
    D = {k: self.dk == i for i, k in enumerate(keys)}
    for k in R.GROUND:
        D.setdefault(k, np.zeros(self.dk.shape, bool))
    n1, n2 = wnoise(X, Y, 6, 300), wnoise(X, Y, 1.7, 301)
    g = hash2((X * 3).astype(np.int64), (Y * 3).astype(np.int64), 302)
    # Old Marrow: soot where the fire sat longest, green coming back, and ember-warm ash in the hollows
    m = D['ash']
    img[m & (n1 + n2 * .3 > .8)] = (58, 52, 50)
    img[m & (wnoise(X, Y, 8, 303) > .68) & (n1 < .6)] = (82, 92, 56)
    if s >= 6:
        img[m & (g > .985)] = (120, 70, 40)
    # the Weeping Birches: pale leaf litter in drifts, flecks of gold
    m = D['birch']
    img[m & (n1 > .62)] = (176, 164, 118)
    if s >= 6:
        img[m & (g > .93)] = (196, 170, 96)
        img[m & (g < .04)] = (120, 116, 92)
    # Pine Ridge: needles, with brown drifts
    m = D['pine']
    img[m & (n1 > .64)] = (62, 60, 44)
    # the Gorge: bare slate, moss where it is wet
    m = D['gorge']
    img[m & (n1 > .58)] = (66, 92, 60)
    if s >= 6:
        img[m & (g > .9)] = (108, 114, 108)
    # the quarry: limestone in benches
    m = D['quarry']
    img[m & ((np.floor(Y * .9 + n1 * 2) % 3) == 0)] = (152, 142, 122)
    if s >= 6:
        img[m & (g > .94)] = (120, 70, 44)
    # the feral orchard: long grass gone rose and rust, windfalls
    m = D['orchard']
    img[m & (n1 > .6)] = (128, 88, 70)
    if s >= 6:
        img[m & (g > .975)] = (150, 40, 32)
    # Route 9 West: dry, with cracked bare patches
    m = D['dry']
    img[m & (n1 > .66)] = (166, 148, 104)
    img[m & (n1 > .66) & (n2 > .6)] = (128, 108, 78)
    # Greyfield: lawns gone to seed in old mowing stripes
    m = D['greyfield']
    img[m & ((np.floor(X * .5 + n2) % 2) == 0)] *= .95
    # the Fen: peat and moss
    m = D['fen']
    img[m & (n1 > .6)] = (62, 76, 52)
    img[m & (n1 < .3)] = (42, 44, 40)
    # the Rot Wood: rotten leaf mould, sickly green fungus in rings, dark wet patches
    m = D['rot']
    img[m & (n1 > .66)] = (96, 104, 52)
    img[m & (np.abs(n1 - .5) < .02)] = (150, 140, 90)
    img[m & (n1 < .3)] = (44, 32, 28)
    # the Deep Corn: a sea of it, the wind's long waves running across
    m = D['corn']
    wave = np.sin(X * .16 + Y * .05 + wnoise(X, Y, 20, 304) * 5)
    img[m] *= (1 + .06 * wave[m])[:, None]
    img[m & (wave > .97)] = (196, 166, 90)
    # the Low Fields and the lake's shore
    m = D['drowned']
    img[m & (n1 > .62)] = (98, 106, 78)
    # gentle hills: a slow height field shaded by the light from the top left (on open ground only)
    hf = self.level.astype(np.float32) * .0 + wnoise(X, Y, 34, 310) * 2.2 + wnoise(X, Y, 11, 311) * .7
    gy, gx = np.gradient(nd.gaussian_filter(hf, max(1, s * .6)))
    sh = np.clip(1 - (gx * -.45 + gy * -.62) * s * 2.2, .82, 1.16)
    img *= sh[..., None]


R.World.ground = ground3

_fields_v2 = R.World.fields


def fields3(self):
    _fields_v2(self)
    isl = np.zeros_like(self.water)
    for pg in W3.ISLANDS:
        isl |= self.inside(pg, wob=False)
    self.water &= ~isl
    self.islands = isl


def warp(x, y):
    """the big, slow warp that makes every district's and wood's border organic (paces)"""
    return (x + (wnoise(x, y, 55, 500) - .5) * 30 + (wnoise(x, y, 17, 501) - .5) * 10,
            y + (wnoise(x, y, 55, 502) - .5) * 30 + (wnoise(x, y, 17, 503) - .5) * 10)


def fields3(self):
    _fields_v2(self)
    # districts on the big warp (the levels keep the small wobble: the river and the ways must stay on their ground)
    XW, YW = warp(self.X, self.Y)
    self.dk[:] = 0
    for i, (k, pts) in enumerate(W3.DISTRICTS):
        if i:
            self.dk[poly(XW, YW, pts)] = i
    fen = self.dk == [k for k, _ in W3.DISTRICTS].index('fen')
    # the Fen's black pools: long, few, by world position
    pn = wnoise(self.X * .7, self.Y * 1.4, 7, 31)
    pools = (pn > .7) & fen & (self.level <= -1)
    self.water = (self.water & ~self.pools) | pools
    self.pools = pools
    isl = np.zeros_like(self.water)
    for pg in W3.ISLANDS:
        isl |= self.inside(pg, wob=False)
    self.water &= ~isl
    self.islands = isl


R.World.fields = fields3


def tree_points3(self):
    """trees by stratified sampling (one chance per cell, anywhere in it): fast, never a lattice. Woods are dense with
    ragged edges and small clearings; the open valley gets groves (by a slow field), a few lone trees, and nothing where
    a field, the corn, a street, water, a way, a building or a cliff is"""
    if hasattr(W3, '_TP'):
        return W3._TP
    rng = np.random.RandomState(7)
    out = []
    cell = 1.65
    gx, gy = np.meshgrid(np.arange(0, W3.W, cell), np.arange(0, W3.H, cell))
    X = (gx + rng.rand(*gx.shape) * cell).ravel()
    Y = (gy + rng.rand(*gy.shape) * cell).ravel()
    XW, YW = warp(X, Y)
    dens = np.zeros(len(X))
    kind = np.full(len(X), '', object)
    floor = poly(X + (wnoise(X, Y, 9, 516) - .5) * 8, Y + (wnoise(X, Y, 9, 517) - .5) * 8, W3.FLOOR)
    for wi, (mix, pg, d) in enumerate(W3.WOODS):
        inn = poly(XW, YW, pg)
        if wi == 0:
            inn &= ~floor          # the rim woods stop at the valley floor's ragged edge
        rag = .45 + .55 * np.clip((wnoise(X, Y, 8, 510) - .25) * 2.2, 0, 1)
        clr = wnoise(X, Y, 14, 511) > .2
        dd = d * rag * clr
        sel = inn                 # later woods override earlier ones (the rim woods are the first, the wilds cut into them)
        dens[sel] = dd[sel]
        pick = (hash2((X * 10).astype(np.int64), (Y * 10).astype(np.int64), 61) * len(mix)).astype(int)
        kind[sel] = np.array(mix, object)[pick[sel]]
    keys = [k for k, _ in W3.DISTRICTS]
    dk = np.zeros(len(X), int)
    for i, (k, pts) in enumerate(W3.DISTRICTS):
        if i:
            dk[poly(XW, YW, pts)] = i
    dname = np.array(keys, object)[dk]
    open_ = dens == 0
    grove = np.clip((wnoise(X, Y, 16, 512) - .66) * 5, 0, 1) * .8 + (hash2((X * 7).astype(np.int64), (Y * 7).astype(np.int64), 513) < .012)
    allow = ~np.isin(dname, ['corn', 'town', 'lowfield', 'quarry', 'acre'])
    sp = {'farm': ('russet', 'apple', 'olive', 'russet'), 'meadow': ('olive', 'russet', 'bush', 'olive', 'pine'),
          'valley': ('olive', 'russet', 'bush', 'olive', 'russet', 'pine'), 'wickham': ('willow', 'olive'), 'rim': ('pine', 'olive'),
          'dry': ('bush', 'dead', 'bush', 'olive'), 'greyfield': ('pine', 'dead', 'pine', 'bush'), 'drowned': ('willow', 'olive', 'willow'),
          'gorge': ('pine', 'pine', 'olive'), 'blacklake': ('russet', 'olive'), 'orchard': ('apple',), 'oakwood': ('russet', 'olive'),
          'fen': ('dead', 'willow'), 'rot': ('rot', 'dead'), 'ash': ('burnt', 'dead'), 'birch': ('birch', 'birchgold'), 'pine': ('pine',)}
    h = hash2((X * 13).astype(np.int64), (Y * 13).astype(np.int64), 514)
    sel = open_ & allow & (h < grove)
    for i in np.where(sel)[0]:
        mix = sp.get(dname[i], ('olive', 'russet'))
        kind[i] = mix[int(hash2(int(X[i] * 10), int(Y[i] * 10), 515) * len(mix))]
    keep = (kind != '') & ((dens == 0) | (rng.rand(len(X)) < dens))
    keep &= rng.rand(len(X)) < np.where(dens > 0, 1, 1)
    # nothing in the water, on a way, in a field, on a building, in a clearing or on a cliff's face
    rd = river_dist(X, Y, W3.RIVER)
    for st in W3.STREAMS:
        rd = np.minimum(rd, river_dist(X, Y, st))
    wet = np.zeros(len(X), bool)
    for pg in W3.LAKES:
        wet |= poly(X, Y, pg)
    isl = np.zeros(len(X), bool)
    for pg in W3.ISLANDS:
        isl |= poly(X, Y, pg)
    keep &= (rd > .8) & (~wet | isl)
    for kd, pts in W3.ROADS:
        keep &= seg_dist(X, Y, pts) > {'road': 2.2, 'lane': 1.7, 'rail': 1.6}.get(kd, 1.2)
    for (x0, y0, x1, y1, k) in W3.FIELDS:
        keep &= ~((X > x0 - 1) & (X < x1 + 1) & (Y > y0 - 1) & (Y < y1 + 1))
    for (k, bx, by, bw, bd, roof, lab) in W3.B:
        if bw > .5:
            keep &= ~((np.abs(X - bx) < bw / 2 + 1.2) & (Y > by - bd - 1.8) & (Y < by + 1.4))
    for (x, y, w_, d_, roof) in W3.TOWN_FILL:
        keep &= ~((np.abs(X - x) < w_ / 2 + 1.2) & (Y > y - d_ - 1.8) & (Y < y + 1.4))
    for (cx, cy, rx, ry) in W3.CLEAR:
        keep &= ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 > 1
    lev = np.zeros(len(X), int)
    for lv, pts in W3.LEVELS:
        lev[poly(X, Y, pts)] = lv
    # off the faces: no tree within a pace or two below a drop
    lev_up = np.zeros(len(X), int)
    for lv, pts in W3.LEVELS:
        lev_up[poly(X, Y - 2.6, pts)] = lv
    keep &= lev_up <= lev
    keep &= ~np.isin(dname, ['corn', 'acre']) | (dens > 0)
    W3._TP = [(float(x), float(y), str(k)) for x, y, k, ok in zip(X, Y, kind, keep) if ok]
    return W3._TP


R.World.tree_points = tree_points3

_cliffs_v2 = R.World.cliffs


def soften_borders(self):
    """biomes meet in a soft, painted transition a few paces wide, not a ruled line"""
    b = np.zeros(self.dk.shape, bool)
    b[1:] |= self.dk[1:] != self.dk[:-1]
    b[:, 1:] |= self.dk[:, 1:] != self.dk[:, :-1]
    zone = nd.binary_dilation(b, iterations=max(2, int(self.s * 3)))
    blur = nd.gaussian_filter(self.img, (self.s * 2.2, self.s * 2.2, 0))
    fz = nd.gaussian_filter(zone.astype(np.float32), self.s * 1.5)[..., None]
    self.img[:] = self.img * (1 - fz) + blur * fz
    # a slow light and dark over everything, as a painter's wash
    self.img *= (.92 + .16 * wnoise(self.X, self.Y, 28, 520))[..., None]


def cliffs3(self):
    soften_borders(self)
    _cliffs_v2(self)


R.World.cliffs = cliffs3

# ---------------------------------------------------------------- new things: caves, the Sink's pumpkins
_extra_v2 = R.Painter.extra


def extra3(self, k, bx, by, bw, bd, sd):
    s = self.w.s * getattr(self, 'LMS', {}).get(k, 1)
    if k == 'cave':
        Wc, Hc = max(4, int(bw * s)), max(4, int(bd * s * 1.2))
        a = np.zeros((Hc + 2, Wc + 2, 4), np.uint8)
        yy, xx = np.mgrid[0:Hc + 2, 0:Wc + 2] + .5
        arch = ((xx - (Wc + 2) / 2) / (Wc / 2)) ** 2 + ((yy - Hc * .55) / (Hc * .6)) ** 2 < 1
        arch &= yy < Hc + 1
        a[arch] = (60, 58, 60, 255)
        inner = ((xx - (Wc + 2) / 2) / (Wc / 2 - 1.2)) ** 2 + ((yy - Hc * .58) / (Hc * .6 - 1)) ** 2 < 1
        a[inner & arch] = (8, 8, 10, 255)
        self.place(Image.fromarray(a, 'RGBA'), bx, by, (Wc + 2) / 2, Hc)
        return
    if k == 'pumpkins':
        return
    u = max(1, int(s * .25))

    def cells_img(cells):
        Wc = max(c[2] for c in cells) + 2
        Hc = max(c[3] for c in cells) + 2
        a = np.zeros((Hc, Wc, 4), np.uint8)
        for (x0, y0, x1, y1, col) in cells:
            a[y0:y1, x0:x1, :3] = col
            a[y0:y1, x0:x1, 3] = 255
        m = a[..., 3] > 0
        e = m & ~nd.binary_erosion(m, border_value=0)
        a[e, :3] = R.OUT
        return Image.fromarray(a, 'RGBA'), Wc, Hc
    if k == 'post':          # the Hollow's post: a tall pole, a crossbar, a coat, a sack head (the Acre's scarecrow)
        h = int(s * 3.2)
        im, Wc, Hc = cells_img([(int(s * .9), 0, int(s * .9) + u * 2, h, (70, 50, 34)), (0, int(s * .9), int(s * 2), int(s * .9) + u * 2, (70, 50, 34)),
                                (int(s * .4), int(s * .8), int(s * 1.6), int(s * 2.2), (54, 40, 34)), (int(s * .6), int(s * .1), int(s * 1.4), int(s * .9), (150, 120, 80))])
        self.place(im, bx, by, Wc / 2, Hc - 1)
        return
    if k == 'stone':
        im, Wc, Hc = cells_img([(0, 0, max(2, int(s * .6)), max(2, int(s * .8)), (150, 144, 132)), (0, 0, max(2, int(s * .6)), max(1, u), (176, 170, 156))])
        self.place(im, bx, by, Wc / 2, Hc - 1)
        return
    if k == 'covenant':
        im, Wc, Hc = cells_img([(0, 0, int(s * 2.4), int(s * 3), (112, 106, 98)), (u, u, int(s * 2.4) - u, u * 2, (150, 142, 130)),
                                (u * 2, int(s * .9), int(s * 2.4) - u * 2, int(s * .9) + max(1, u // 2), (60, 56, 52)),
                                (u * 2, int(s * 1.5), int(s * 2.4) - u * 2, int(s * 1.5) + max(1, u // 2), (60, 56, 52))])
        self.place(im, bx, by, Wc / 2, Hc - 1)
        return
    if k == 'rockfall':
        rng = np.random.RandomState(sd)
        for i in range(7):
            S_ = R.decor_icon('boulder', s, sd + i) if s >= 4 else None
            if S_ is None:
                break
            im, ax, ay, _ = S_
            self.place(im, bx - bw / 2 + rng.rand() * bw, by - bd + rng.rand() * bd, ax, ay)
        return
    if k == 'gate':
        im, Wc, Hc = cells_img([(0, 0, u * 2, int(s * 1.6), (50, 50, 56)), (int(s * bw) - u * 2, 0, int(s * bw), int(s * 1.6), (50, 50, 56)),
                                (0, int(s * .3), int(s * bw), int(s * .3) + u, (60, 60, 66)), (0, int(s * 1.1), int(s * bw), int(s * 1.1) + u, (60, 60, 66))] +
                               [(int(i * s * .5), int(s * .3), int(i * s * .5) + max(1, u // 2), int(s * 1.2), (60, 60, 66)) for i in range(int(bw * 2))])
        self.place(im, bx, by, Wc / 2, Hc - 1)
        return
    if k == 'viaduct':      # stone arches carrying the rim line over the ravine
        Wc = int(bw * s)
        Hc = int(bd * s)
        a = np.zeros((Hc, Wc, 4), np.uint8)
        a[:, :, :3] = (118, 110, 100)
        a[:, :, 3] = 255
        a[:max(1, int(s * .6)), :, :3] = (150, 142, 128)
        n = max(2, int(bw / 5))
        yy, xx = np.mgrid[0:Hc, 0:Wc]
        for i in range(n):
            cx = (i + .5) * Wc / n
            arch = (((xx - cx) / (Wc / n * .36)) ** 2 + ((yy - Hc) / (Hc * .62)) ** 2 < 1)
            a[arch, :3] = (16, 18, 22)
        m = a[..., 3] > 0
        e = m & ~nd.binary_erosion(m, border_value=0)
        a[e, :3] = R.OUT
        self.place(Image.fromarray(a, 'RGBA'), bx, by, Wc / 2, Hc - 1)
        return
    return _extra_v2(self, k, bx, by, bw, bd, sd)


R.Painter.extra = extra3
_flat_v2 = R.Painter.flat


def flat3(self, k, bx, by, bw, bd, sd):
    if k == 'pumpkins':
        w = self.w
        img = np.asarray(self.im).astype(np.float32)
        X, Y = w.X, w.Y
        rng = np.random.RandomState(sd)
        vines = (np.abs(X - bx) < bw / 2) & (Y > by - bd) & (Y < by) & (np.abs(np.sin(X * 2.1 + np.sin(Y * 1.3) * 2)) < .18)
        img[vines, :3] = (52, 60, 30)
        for i in range(int(bw * bd * .5)):
            tx, ty = bx - bw / 2 + rng.rand() * bw, by - bd + rng.rand() * bd
            r = .3 + .25 * rng.rand()
            m = ((X - tx) / r) ** 2 + ((Y - ty) / (r * .75)) ** 2 < 1
            img[m, :3] = (150, 70, 24) if rng.rand() < .5 else (96, 46, 22)
            img[m & (Y < ty - r * .3), :3] = (178, 96, 36)
        self.im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGBA')
        return
    return _flat_v2(self, k, bx, by, bw, bd, sd)


R.Painter.flat = flat3
_buildings_v2 = R.Painter.buildings


def buildings3(self):
    # the Sink's pumpkins are laid flat on the ground
    keep = W3.B
    W3.B = [b for b in keep if b[0] != 'pumpkins']
    try:
        _buildings_v2(self)
    finally:
        W3.B = keep
    for b in keep:
        if b[0] == 'pumpkins':
            self.flat(*b[:5], int(hash2(int(b[1] * 10), int(b[2] * 10), 63) * 1e6))


R.Painter.buildings = buildings3


# ---------------------------------------------------------------- the canopy (the overview's woods as lit masses of crowns)
CANOPY_KINDS = ('olive', 'russet', 'pine', 'birch', 'birchgold', 'willow', 'apple', 'rot', 'bush')


def canopy(w, pts, img, illus=0, size=1.0):
    """paint the woods as a canopy of round crowns, each lit from the top left in our ramp's steps and outlined, the crowns
    further down (in front) overlapping the ones behind: woods read as volume, not as a carpet of dots"""
    s = w.s
    x0, y0 = w.box[:2]
    P = [(x, y, k) for (x, y, k) in pts if k in CANOPY_KINDS and x0 - 4 <= x <= w.box[2] + 4 and y0 - 2 <= y <= w.box[3] + 6]
    if illus:       # keep the big crowns off the ways and the rails, so the roads read through the woods
        Xa = np.array([p[0] for p in P]); Ya = np.array([p[1] for p in P])
        dmin = np.full(len(P), 1e9)
        for kd, pts_ in W3.ROADS:
            if kd != 'ferry':
                dmin = np.minimum(dmin, seg_dist(Xa, Ya + 1.2 * size, pts_))
        P = [p for p, d_ in zip(P, dmin) if d_ > 1.6 * size]
    if illus:       # one crown per few paces, drawn big: an illustrated map's woods, not every tree
        seen, Q = set(), []
        for (x, y, k) in P:
            c = (int(x / illus), int(y / illus))
            if c not in seen:
                seen.add(c)
                Q.append((x, y, k))
        P = Q
        # no polka dots: a crown standing alone in the open is dropped unless it has company (a few lone trees stay)
        if P:
            from scipy.spatial import cKDTree
            A = np.array([(p[0], p[1]) for p in P])
            cnt = np.array([len(c) for c in cKDTree(A).query_ball_point(A, illus * 2.1)])
            keep = (cnt >= 4) | (hash2((A[:, 0] * 10).astype(np.int64), (A[:, 1] * 10).astype(np.int64), 529) < .12)
            P = [p for p, k_ in zip(P, keep) if k_]
    if not P:
        return
    N = len(P)
    X = np.array([p[0] for p in P])
    Y = np.array([p[1] for p in P])
    K = [p[2] for p in P]
    hs = hash2((X * 10).astype(np.int64), (Y * 10).astype(np.int64), 530)
    rbase = np.array([{'pine': .82, 'bush': .62, 'birch': .84, 'birchgold': .9, 'willow': 1.25}.get(k, 1.12) for k in K])
    Rad = rbase * s * size * (.85 + .4 * hs)
    blobs = []            # (tree, cx, cy, rx, ry)
    isb = np.isin(np.array(K), ['birch', 'birchgold'])
    for j, (ox, oy, rr) in enumerate([(0, -1.05, 1.0), (-.42, -.8, .72), (.44, -.86, .7)]):
        jit = hash2((X * 10).astype(np.int64), (Y * 10).astype(np.int64), 531 + j) - .5
        cx = (X - x0) * s + ox * Rad + jit * Rad * .25
        cy = (Y - y0) * s + oy * Rad * np.where(np.array(K) == 'pine', 1.25, np.where(isb, 1.9, 1.0))
        rx = Rad * rr * np.where(np.array(K) == 'pine', .72, 1.0)
        ry = Rad * rr * np.where(np.array(K) == 'pine', 1.15, .86)
        blobs.append((np.arange(N), cx, cy, rx, ry))
    ti = np.concatenate([b[0] for b in blobs])
    bj = np.concatenate([np.full(N, j) for j in range(3)])
    cx = np.concatenate([b[1] for b in blobs])
    cy = np.concatenate([b[2] for b in blobs])
    rx = np.concatenate([b[3] for b in blobs])
    ry = np.concatenate([b[4] for b in blobs])
    M = int(np.ceil(Rad.max() * 1.2)) + 1
    oy_, ox_ = np.mgrid[-M:M + 1, -M:M + 1]
    ox_, oy_ = ox_.ravel(), oy_.ravel()
    H_, W_ = w.Hp, w.Wp
    key = np.full(H_ * W_, -1, np.int64)
    nb = len(ti)
    for c0 in range(0, nb, 6000):
        sl = slice(c0, c0 + 6000)
        px = np.round(cx[sl])[:, None] + ox_[None, :]
        py = np.round(cy[sl])[:, None] + oy_[None, :]
        dx = (px - cx[sl][:, None]) / rx[sl][:, None]
        dy = (py - cy[sl][:, None]) / ry[sl][:, None]
        inside = (dx * dx + dy * dy <= 1) & (px >= 0) & (px < W_) & (py >= 0) & (py < H_)
        bidx = np.broadcast_to(np.arange(c0, min(c0 + 6000, nb))[:, None], px.shape)
        # front to back: the tree whose foot is lower wins; within a tree the main blob loses to its side blobs at the rim
        order = (np.round(Y[ti[sl]] * 8).astype(np.int64) * 4 + np.where(bj[sl] == 0, 0, 1))[:, None]
        k_ = order * (nb + 1) + bidx
        lin = (py * W_ + px).astype(np.int64)
        np.maximum.at(key, lin[inside], np.broadcast_to(k_, px.shape)[inside])
    key = key.reshape(H_, W_)
    cov = key >= 0
    b = np.where(cov, key % (nb + 1), 0)
    t = ti[b]
    nx = (np.arange(W_)[None, :] - cx[b]) / rx[b]
    ny = (np.arange(H_)[:, None] - cy[b]) / ry[b]
    nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1))
    lum = -.45 * nx - .62 * ny + .64 * nz
    lum += (hash2(np.arange(W_)[None, :].repeat(H_, 0), np.arange(H_)[:, None].repeat(W_, 1), 532) - .5) * .22
    step = np.where(lum < .02, 1, np.where(lum < .42, 2, np.where(lum < .8, 3, 4)))
    ramps = np.array([R.TREE.get(k, R.TREE['olive']) for k in K], np.float32)       # N x 5 x 3
    ramps *= (.9 + .2 * hs)[:, None, None]
    col = ramps[t, np.clip(step, 0, 4)]
    # the outline: where the crown meets the ground, or a crown behind it
    edge = np.zeros_like(cov)
    for dy_, dx_ in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        nk = np.roll(np.roll(key, dy_, 0), dx_, 1)
        edge |= cov & ((nk < 0) | ((nk // (nb + 1)) < (key // (nb + 1)) - 2))
    kind_arr = np.array(K, object)
    apple = cov & (kind_arr[t] == 'apple') & (step >= 2) & (hash2(np.arange(W_)[None, :].repeat(H_, 0), np.arange(H_)[:, None].repeat(W_, 1), 533) < .07)
    col[apple] = (170, 40, 30)
    col[edge] = ramps[t[edge], 0] * .7 + np.array(R.OUT, np.float32) * .3
    # birches stand on white trunks under their small, high crowns
    for i in np.where(isb)[0]:
        fx, fy = int((X[i] - x0) * s), int((Y[i] - y0) * s)
        top = int(fy - Rad[i] * 1.2)
        for yy in range(max(0, top), min(H_, fy)):
            for xx in (fx - 1, fx):
                if 0 <= xx < W_ and not cov[yy, xx]:
                    img[yy, xx] = (214, 208, 192) if (xx == fx - 1) else (150, 146, 136)
                    if (yy * 7 + xx) % 9 == 0:
                        img[yy, xx] = (40, 36, 34)
    # the stand as one mass: the gaps between crowns inside a wood are the canopy's own shade, not ground showing through
    if illus:
        rr_ = max(2, int(np.median(Rad) * 1.3))
        dy_d, dx_d = np.mgrid[-rr_:rr_ + 1, -rr_:rr_ + 1]
        mass = nd.binary_closing(cov, structure=(dx_d ** 2 + dy_d ** 2) <= rr_ * rr_) & ~cov       # a round brush: no square holes
        shade = np.array((34, 44, 30), np.float32) * (.85 + .3 * (hash2(np.arange(W_)[None, :].repeat(H_, 0) // 3, np.arange(H_)[:, None].repeat(W_, 1) // 3, 534) - .5))[..., None]
        img[mass] = shade[mass]
    img[cov] = col[cov]
    w.canopy_cov = cov


# ---------------------------------------------------------------- the painterly passes
def tree_shadows(w):
    """a soft shadow down and to the right of every tree, so the woods sit on the ground and read as a canopy"""
    s = w.s
    acc = np.zeros((w.Hp, w.Wp), np.float32)
    x0, y0 = w.box[:2]
    for (x, y, k) in w.tree_points() if hasattr(w, 'tree_points') else []:
        ix, iy = int((x - x0 + .55) * s), int((y - y0 - .2) * s)
        if 0 <= ix < w.Wp and 0 <= iy < w.Hp:
            acc[iy, ix] += 1
    r = max(1.5, s * .95)
    acc = nd.gaussian_filter(acc, r) * (2 * math.pi * r * r)
    return np.clip(acc, 0, 1.6)


def cast_shadows(w):
    """high ground throws its shadow down and to the right onto low ground (the light is at the top left)"""
    L = w.level.astype(np.float32)
    sh = np.zeros_like(L)
    n = max(2, int(w.s * 2.4))
    for k in range(1, n + 1):
        dy, dx = k, k // 2
        shifted = np.full_like(L, -9)
        shifted[dy:, dx:] = L[:-dy or None, :-dx or None] if dx else L[:-dy or None, :]
        sh = np.maximum(sh, (shifted > L) * (1 - k / (n + 1)))
    return sh


def paint_passes(w):
    img = w.img
    trees = tree_shadows(w)
    land = ~w.water
    img[land] *= (1 - .32 * np.clip(trees[land], 0, 1))[:, None]
    cs = cast_shadows(w) * (~w.face)
    img *= (1 - .3 * cs)[..., None]
    # the water: darker in its middle, a band of reflected sky near the far (north) shores
    if w.water.any():
        d = w.wdist
        img[w.water] *= (1 - .18 * np.clip(d[w.water] / 6, 0, 1))[:, None]


def mist(img, w, mask, col, strength, cell=5, seed=0):
    X, Y = w.X, w.Y
    f = wnoise(X, Y, cell, 400 + seed) * .7 + wnoise(X, Y, cell / 3, 401 + seed) * .3
    a = np.clip((f - .38) * 2.2, 0, 1) * strength
    a = nd.gaussian_filter(a * mask.astype(np.float32), max(1, w.s * 1.5))
    img[:] = img * (1 - a[..., None]) + np.array(col, np.float32) * a[..., None]


def glows(w, out):
    """embers in Old Marrow, wisps over the Fen, windows and lamps in the town and at Wickham, the farm's window"""
    s = w.s
    G = np.zeros(out.shape[:2] + (3,), np.float32)
    x0, y0 = w.box[:2]
    pts = []
    keys = [k for k, _ in W3.DISTRICTS]
    rng = np.random.RandomState(4)
    for _ in range(20000):
        x, y = rng.rand() * W3.W, rng.rand() * W3.H
        ix, iy = int((x - x0) * s), int((y - y0) * s)
        if not (0 <= ix < w.Wp and 0 <= iy < w.Hp):
            continue
        k = keys[w.dk[iy, ix]]
        if k == 'ash' and rng.rand() < .012:
            pts.append((x, y, (255, 120, 40), .7, .5))
        elif k == 'fen' and not w.water[iy, ix] and rng.rand() < .006:
            pts.append((x, y, (190, 255, 210), .6, .8))
        elif k == 'rot' and rng.rand() < .004:
            pts.append((x, y, (255, 160, 60), .9, .45))       # a candle-eye in the dark wood
    for (k, bx, by, bw, bd, roof, lab) in W3.B:
        if k in ('house', 'hall', 'shack', 'chapel', 'farmhouse', 'home', 'motel', 'filling', 'hut', 'cabin'):
            for j in range(max(1, int(bw // 3))):
                if hash2(int(bx * 10) + j, int(by * 10), 5) < .6:
                    pts.append((bx - bw / 2 + (j + .7) * bw / max(1, bw // 3 + 1), by - .9, (255, 196, 120), .8, .9))
    for (x, y, *_r) in W3.TOWN_FILL:
        if hash2(int(x * 10), int(y * 10), 6) < .5:
            pts.append((x, y - .9, (255, 196, 120), .7, .8))
    for (x, y) in W3.LAMPS:
        pts.append((x, y - 1.2, (255, 206, 140), .9, 1.0))
    for (x, y, col, a, r) in pts:
        ix, iy = int((x - x0) * s), int((y - y0) * s)
        if 0 <= ix < w.Wp and 0 <= iy < w.Hp:
            G[iy, ix] += np.array(col, np.float32) / 255 * a
    halo = nd.gaussian_filter(G, (max(1, s * .9), max(1, s * .9), 0)) * (s * s * 2.2)
    core = nd.gaussian_filter(G, (max(.5, s * .25), max(.5, s * .25), 0)) * (s * 1.4)
    return halo * .55 + core


def shafts(w, out, centres):
    """soft light shafts falling from the top left"""
    H_, W_ = out.shape[:2]
    ys, xs = np.mgrid[0:H_, 0:W_].astype(np.float32)
    acc = np.zeros((H_, W_), np.float32)
    for (cx, cy, wid, ln, a) in centres:
        px_, py_ = (cx - w.box[0]) * w.s, (cy - w.box[1]) * w.s
        # along the light's direction (down and to the right)
        u = ((xs - px_) * .45 + (ys - py_) * .89)
        v = ((xs - px_) * .89 - (ys - py_) * .45)
        band = np.exp(-(v / (wid * w.s)) ** 2) * np.clip(1 - np.abs(u) / (ln * w.s), 0, 1)
        stripes = .6 + .4 * np.sin(v / (wid * w.s * .35))
        acc += band * stripes * a
    return acc


def grade(out, warm=1.0):
    """late afternoon: what the light reaches goes warm, what it doesn't goes violet (the dusk rule, softened)"""
    L = (.299 * out[..., 0] + .587 * out[..., 1] + .114 * out[..., 2])[..., None]
    t = np.clip((L - .12) / .5, 0, 1)
    t = t * t * (3 - 2 * t)
    lit = np.array([1.10, 1.0, .84], np.float32)
    shade = np.array([.86, .86, 1.04], np.float32)
    k = (shade * (1 - t) + lit * t)
    return out * (1 + (k - 1) * warm)


def vignette(out, w, fog=(30, 34, 40)):
    H_, W_ = out.shape[:2]
    ys, xs = np.mgrid[0:H_, 0:W_].astype(np.float32)
    d = np.minimum.reduce([xs, ys, W_ - 1 - xs, H_ - 1 - ys]) / (w.s * 26)
    e = np.clip(1 - d, 0, 1) ** 1.6
    n = wnoise(w.X, w.Y, 9, 420)
    e = np.clip(e * (.8 + .5 * n), 0, 1)
    out[:] = out * (1 - .62 * e[..., None]) + np.array(fog, np.float32) / 255 * (.42 * e[..., None])
    return out


def render3(scale, box=(0, 0, W3.W, W3.H), trees=True, overview=True):
    w = R.World(scale, box)
    if overview:
        w.FACE = 4.6          # an overview exaggerates the land's height, as an illustrated map does
        w.NOSPECK = True
        w.RAILW, w.RAILC = 1.5, (122, 110, 98)       # the No. 9's line reads round the rim
        hi = R.house_icon
        R.house_icon = lambda wd, d, roof, sc, sd, kind='house': hi(wd * 1.35, d * 1.35, roof, sc, sd, kind)
    w.fields()
    w.ground()
    w.fields_paint()
    w.cliffs()
    w.paint_water()
    w.paint_roads()
    paint_passes(w)
    allpts = w.tree_points()
    if overview:
        before = w.img.copy()
        canopy(w, allpts, w.img, illus=3.4, size=1.9)
        # the land's faces show through the crowns that overhang them, so the rim reads as a wall of rock, not a wreath
        fc = w.face & (w.level >= 1)
        w.img[fc] = before[fc]
        # and the rim's edge all round is bare rock: broken stone in a band along its inside, dark where it falls away
        lower = w.level < 3
        dd = nd.distance_transform_edt(~lower) / w.s
        band = (~lower) & (dd < 6.0) & (w.level == 3)          # wide enough to read as a rock rim at this scale
        img8 = np.clip(w.img, 0, 255).astype(np.uint8)
        P_.stones(img8, band, seed=12, cell=(max(4, int(w.s * 2.6)), max(3, int(w.s * 2))), ramp='cliff')
        w.img[band] = img8[band]
        w.img[band & (dd < 1.2)] *= .58
        w.img[band & (dd > 4.6)] = w.img[band & (dd > 4.6)] * .78 + np.array((60, 74, 48)) * .22
    p = R.Painter(w)
    if overview:
        p.LMS = LANDMARKS
    p.foundations()
    p.buildings()
    p.town_fill()
    p.lamps_fences()
    p.tufts()
    p.decor()
    if trees:
        if overview:      # the dead and the burnt stand bare: drawn as trees, fewer and bigger, like the crowns
            seen = set()
            for (x, y, k) in allpts:
                c = (int(x / 3.2), int(y / 3.2))
                if k in CANOPY_KINDS or c in seen:
                    continue
                seen.add(c)
                sd = int(hash2(int(x * 10), int(y * 10), 62) * 1e6)
                im_, (ax, ay) = R.tree_icon(k, w.s * 2.1, sd % 40 + 1)
                p.place(im_, x, y, ax, ay)
        else:
            p.trees()
    p.flush()
    if overview:
        R.house_icon = hi
    out = np.asarray(p.im.convert('RGB')).astype(np.float32) / 255
    keys = [k for k, _ in W3.DISTRICTS]
    D = lambda k: w.dk == keys.index(k)
    o = out * 255
    mist(o, w, D('fen'), (172, 188, 186), .45, 22, 1)
    mist(o, w, np.hypot(w.X - 383, w.Y - 134) < 26, (226, 232, 236), .6, 7, 2)          # the falls' spray
    mist(o, w, np.hypot(w.X - 196, w.Y - 544) < 28, (150, 160, 120), .45, 9, 3)          # the Sink's breath
    mist(o, w, D('ash'), (196, 196, 200), .3, 26, 6)                                    # Old Marrow's fog banks
    mist(o, w, w.water & (np.hypot(w.X - 518, w.Y - 476) < 34), (176, 184, 204), .25, 12, 4)
    mist(o, w, D('lowfield'), (214, 212, 196), .14, 30, 5)
    out = o / 255
    out = grade(out, .9)
    sh = shafts(w, out, [(250, 250, 8, 90, .10), (366, 96, 6, 70, .12), (420, 290, 8, 80, .06), (120, 130, 9, 90, .07), (500, 400, 9, 80, .05)])
    out = out + sh[..., None] * np.array([1.0, .86, .6], np.float32)
    out = out + glows(w, out)
    if overview:
        out = vignette(out, w)
    img = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
    return img, w


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    im, w = render3(3)
    im.save(os.path.join(out, 'world_overview.png'))
