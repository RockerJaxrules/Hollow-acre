"""w1v2_render: paint the redesigned valley (w1v2_world) at any scale: the overview, close-ups and the map screen.

    python3 w1v2_render.py <out dir>

Everything is drawn from the world's data with the world standard's rules (STANDARD 12): one light from the top left, a
dark outline round what stands, ground quieter than what stands on it, nothing stamped (every tree and house drawn from its
own seed: its size, shape, hue). Elevation reads as terraces: a lit rim along each top edge and a stone face under every
drop, with stairs and ramps where the ways climb and the river falling over the edges. Noise that shapes borders is
sampled in world space, so the overview and every close-up are the same place.
"""
import os, sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wk import hash2, poly
import w1v2_world as Wd

# ---------------------------------------------------------------- palettes (map rendering, in the world's autumn tones)
GROUND = {
    'meadow': [(84, 104, 52), (74, 94, 46), (96, 114, 58)], 'farm': [(90, 110, 54), (78, 98, 48), (104, 122, 62)],
    'town': [(94, 106, 58), (82, 94, 50), (108, 118, 66)], 'ash': [(90, 82, 72), (72, 66, 60), (106, 96, 82)],
    'birch': [(112, 116, 70), (96, 102, 60), (130, 130, 80)], 'pine': [(56, 70, 48), (46, 58, 40), (66, 80, 54)],
    'oakwood': [(64, 74, 44), (54, 64, 38), (76, 86, 50)], 'fen': [(64, 66, 44), (52, 54, 38), (76, 76, 50)],
    'corn': [(152, 124, 62), (124, 98, 48), (178, 148, 76)], 'lowfield': [(126, 122, 70), (108, 106, 60), (144, 138, 80)],
    'greyfield': [(92, 98, 70), (80, 86, 62), (104, 108, 78)], 'dry': [(112, 104, 64), (96, 90, 56), (126, 116, 72)],
    'orchard': [(88, 108, 54), (76, 96, 48), (100, 118, 60)],
}
STONE = [(34, 30, 34), (52, 46, 50), (72, 64, 64), (94, 84, 80), (118, 106, 96), (146, 132, 112)]
WATER = [(16, 34, 46), (22, 48, 62), (30, 64, 78), (42, 84, 96), (78, 120, 126), (156, 186, 184)]
ROADC = {'road': ((146, 114, 74), (90, 66, 44), (166, 134, 88)), 'lane': ((138, 108, 70), (88, 64, 42), (156, 124, 82)),
         'path': ((126, 102, 68), (84, 64, 44), (140, 114, 76)), 'stair': ((120, 110, 98), (60, 52, 50), (150, 138, 120)),
         'board': ((112, 82, 54), (52, 36, 26), (138, 104, 68))}
ROOF = {'slate': [(30, 28, 36), (46, 44, 54), (62, 60, 72), (84, 82, 94)], 'rust': [(50, 26, 18), (86, 44, 26), (116, 62, 34), (146, 84, 46)],
        'red': [(46, 16, 16), (94, 34, 28), (126, 50, 36), (156, 74, 50)], 'brown': [(40, 26, 20), (72, 48, 34), (98, 68, 46), (124, 90, 60)],
        'tin': [(46, 50, 54), (80, 86, 90), (110, 116, 118), (146, 150, 148)], 'maroon': [(40, 14, 18), (76, 26, 32), (102, 38, 42), (130, 56, 56)],
        'white': [(54, 52, 50), (110, 106, 98), (150, 144, 132), (186, 178, 162)], 'teal': [(18, 40, 40), (34, 70, 68), (50, 96, 92), (74, 124, 116)],
        'barn': [(48, 14, 12), (98, 30, 24), (132, 44, 32), (164, 70, 48)], 'copper': [(30, 54, 46), (52, 92, 76), (74, 124, 100), (110, 156, 124)],
        'brick': [(54, 20, 16), (104, 42, 30), (138, 62, 42), (168, 90, 60)]}
WALL = [(26, 20, 18), (78, 68, 58), (110, 98, 82), (142, 128, 106)]
OUT = (22, 16, 14)
TREE = {   # crown ramps: deep, shade, base, light, highlight (foliage highlights stay under 75% value: STANDARD 12)
    'olive': [(20, 28, 14), (40, 54, 24), (62, 76, 32), (86, 98, 40), (112, 120, 52)],
    'russet': [(34, 12, 12), (92, 34, 26), (130, 54, 32), (164, 84, 42), (186, 116, 58)],
    'pine': [(10, 22, 20), (24, 50, 38), (38, 74, 52), (58, 98, 64), (86, 124, 76)],
    'birch': [(52, 54, 26), (104, 104, 50), (138, 136, 64), (170, 164, 82), (190, 182, 104)],
    'birchgold': [(60, 44, 16), (118, 90, 32), (156, 124, 44), (186, 152, 60), (190, 172, 90)],
    'willow': [(26, 34, 24), (58, 70, 44), (82, 94, 58), (106, 116, 72), (130, 136, 86)],
    'bush': [(26, 22, 14), (58, 54, 26), (84, 76, 34), (108, 98, 44), (128, 116, 56)],
    'apple': [(30, 18, 16), (70, 50, 30), (96, 72, 38), (122, 96, 48), (146, 118, 62)],
    'rot': [(26, 10, 10), (64, 24, 18), (92, 38, 24), (116, 58, 30), (134, 78, 40)],
}


# ---------------------------------------------------------------- world-space noise (the same at every scale)
def wnoise(x, y, cell, seed):
    fx, fy = x / cell, y / cell
    ix, iy = np.floor(fx).astype(np.int64), np.floor(fy).astype(np.int64)
    tx, ty = fx - ix, fy - iy
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    h = lambda a, b: hash2(a, b, seed)
    a, b, c, d = h(ix, iy), h(ix + 1, iy), h(ix, iy + 1), h(ix + 1, iy + 1)
    return (a * (1 - tx) + b * tx) * (1 - ty) + (c * (1 - tx) + d * tx) * ty


def seg_dist(x, y, pts):
    d = np.full(np.shape(x), 1e9)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        vx, vy = x1 - x0, y1 - y0
        L2 = vx * vx + vy * vy or 1
        t = np.clip(((x - x0) * vx + (y - y0) * vy) / L2, 0, 1)
        d = np.minimum(d, np.hypot(x - (x0 + t * vx), y - (y0 + t * vy)))
    return d


def river_dist(x, y, pts):
    """distance to a river polyline over its half width (negative inside)"""
    d = np.full(np.shape(x), 1e9)
    for ((x0, y0), w0), ((x1, y1), w1) in zip(pts[:-1], pts[1:]):
        vx, vy = x1 - x0, y1 - y0
        L2 = vx * vx + vy * vy or 1
        t = np.clip(((x - x0) * vx + (y - y0) * vy) / L2, 0, 1)
        w = w0 + (w1 - w0) * t
        d = np.minimum(d, np.hypot(x - (x0 + t * vx), y - (y0 + t * vy)) - w)
    return d


class World:
    def __init__(self, scale, box=(0, 0, Wd.W, Wd.H)):
        self.s = scale
        self.box = box
        x0, y0, x1, y1 = box
        self.Wp, self.Hp = int((x1 - x0) * scale), int((y1 - y0) * scale)
        ys, xs = np.mgrid[0:self.Hp, 0:self.Wp].astype(np.float64)
        self.X = x0 + (xs + .5) / scale
        self.Y = y0 + (ys + .5) / scale
        # borders wobble in world space
        self.XD = self.X + (wnoise(self.X, self.Y, 14, 15) - .5) * 6 + (wnoise(self.X, self.Y, 6, 11) - .5) * 2.4 + (wnoise(self.X, self.Y, 2, 12) - .5) * .7
        self.YD = self.Y + (wnoise(self.X, self.Y, 14, 16) - .5) * 6 + (wnoise(self.X, self.Y, 6, 13) - .5) * 2.4 + (wnoise(self.X, self.Y, 2, 14) - .5) * .7
        self.img = np.zeros((self.Hp, self.Wp, 3), np.float32)

    def inside(self, pts, wob=True):
        return poly(self.XD if wob else self.X, self.YD if wob else self.Y, pts)

    def px(self, x, y):
        return (x - self.box[0]) * self.s, (y - self.box[1]) * self.s

    # ------------------------------------------------------------ layers
    def fields(self):
        self.level = np.zeros((self.Hp, self.Wp), np.int8)
        for lv, pts in Wd.LEVELS:
            self.level[self.inside(pts)] = lv
        self.dist = np.full((self.Hp, self.Wp), 'meadow', object)
        self.dk = np.zeros((self.Hp, self.Wp), np.int8)
        for i, (k, pts) in enumerate(Wd.DISTRICTS):
            m = self.inside(pts)
            self.dk[m] = i
        rd = river_dist(self.X, self.Y, Wd.RIVER)
        for st in Wd.STREAMS:
            rd = np.minimum(rd, river_dist(self.X, self.Y, st))
        water = rd < 0
        for pts in Wd.LAKES:
            water |= self.inside(pts)
        # the Fen's black pools, scattered by world position
        fen = self.inside(dict(Wd.DISTRICTS)['fen'])
        pools = (wnoise(self.X, self.Y, getattr(self, 'POOL_CELL', 5), 31) > getattr(self, 'POOL_T', .66)) & fen
        water |= pools
        self.water = water
        self.pools = pools
        self.roads = {}
        for kind, pts in Wd.ROADS:
            self.roads.setdefault(kind, []).append(pts)

    def ground(self):
        img = self.img
        keys = [k for k, _ in Wd.DISTRICTS]
        for i, k in enumerate(keys):
            m = self.dk == i
            base, dark, light = (np.array(c, np.float32) for c in GROUND[k])
            img[m] = base
            # quiet marks by world position: short strokes one tone off, gathered by a slow field
            f = wnoise(self.X, self.Y, 9, 40 + i)
            g = hash2((self.X * 3).astype(np.int64), (self.Y * 3).astype(np.int64), 41 + i)
            if self.s < 8 and not getattr(self, 'NOSPECK', False):
                img[m & (g > .86) & (f > .45)] = dark
                img[m & (g < .06) & (f > .55)] = light
            if k == 'corn':
                rows = (np.floor(self.Y * 2.2 + .3 * np.sin(self.X * .8)) % 2) == 0
                img[m & rows] = dark
                img[m & ~rows & (g > .7)] = light
            if k == 'lowfield':
                fz = wnoise(self.X, self.Y, 14, 47)
                img[m & (fz > .58)] = np.array((104, 116, 58), np.float32)
            if k == 'ash':
                # burnt ground: soot where the fire sat longest, thin green coming back in drifts, never a flat slab
                sc = wnoise(self.X, self.Y, 4, 48) + (wnoise(self.X, self.Y, 1.3, 49) - .5) * .25
                img[m & (sc > .68)] = np.array((64, 56, 52), np.float32)
                rg = wnoise(self.X, self.Y, 7, 46) + (wnoise(self.X, self.Y, 1.6, 45) - .5) * .3
                img[m & (rg > .6) & (sc <= .68)] = np.array((92, 92, 62), np.float32)
                img[m & (rg > .7) & (sc <= .68)] = np.array((86, 96, 56), np.float32)
                if self.s >= 8:
                    img[m & (g > .9) & (sc <= .68)] = np.array((110, 100, 86), np.float32)
        # higher ground a touch lighter, the Fen's basin darker
        lv = self.level.astype(np.float32)
        img *= (1 + .045 * np.clip(lv, -1, 3))[..., None]
        img[self.level < 0] *= .9

    def fields_paint(self):
        X, Y = self.X, self.Y
        C = {'wheat': ((168, 138, 66), (140, 110, 50)), 'cabbage': ((70, 104, 56), (52, 80, 44)), 'fallow': ((98, 70, 46), (80, 56, 38)),
             'pasture': ((96, 118, 58), (86, 106, 52)), 'hay': ((150, 136, 74), (120, 108, 58))}
        for (x0, y0, x1, y1, k) in Wd.FIELDS:
            wob = (wnoise(X, Y, 3, 71) - .5) * 1.2
            m = (X > x0 + wob) & (X < x1 - wob) & (Y > y0 + wob) & (Y < y1 - wob)
            a, b = (np.array(c, np.float32) for c in C[k])
            rows = (np.floor(Y * (2.6 if k != 'pasture' else 1)) % 2 == 0) if k != 'pasture' else (wnoise(X, Y, 2, 72) > .55)
            self.img[m] = np.where(rows[m][:, None], a, b)
            e = m & ~nd.binary_erosion(m, iterations=max(1, int(self.s * .12)))
            self.img[e] = np.array((70, 52, 36), np.float32)
            if k == 'hay':
                bales = m & (hash2(np.floor(X * .7).astype(np.int64), np.floor(Y * .7).astype(np.int64), 73) > .9) & (((X * .7) % 1 - .5) ** 2 + ((Y * .7) % 1 - .5) ** 2 < .06)
                self.img[bales] = np.array((196, 170, 96), np.float32)

    def cliffs(self):
        """a stone face under every drop (1.2 tiles a level), a lit rim on every top edge, a shadow at every foot"""
        s, L = self.s, self.level
        fh = max(3, int(round(getattr(self, 'FACE', 1.7) * s)))       # a level is a tall drop: the face reads at every scale
        face = np.zeros(L.shape, np.int16)      # rows down the face from its top edge
        up = np.full(L.shape, -9, np.int8)
        for k in range(1, fh * 3 + 1):
            sh = np.full(L.shape, -9, np.int8)
            sh[k:] = L[:-k]
            drop = sh - L
            new = (drop > 0) & (face == 0) & (k <= fh * np.maximum(drop, 1))
            face[new] = k
            up[new] = sh[new]
        f = face > 0
        rel = face.astype(np.float32) / (fh * np.maximum(1, (up - L)).astype(np.float32))
        stone = np.array(STONE, np.float32)
        # the face: lit near its top, darker toward its foot, cut by vertical joints and broken by strata (by world position)
        joint = hash2(np.floor(self.X * 2.2 + (wnoise(self.X, self.Y, 2, 58) - .5) * 1.4).astype(np.int64), np.floor(self.Y / 3).astype(np.int64), 51)
        joint_edge = np.abs(((self.X * 2.2 + (wnoise(self.X, self.Y, 2, 58) - .5) * 1.4) % 1) - .5) > .5 - max(.04, .7 / s)
        strata = (((face / s) * 1.6 + (wnoise(self.X, self.Y, 3, 59) - .5) * .9) % 1) < max(.08, .9 / s)
        idx = np.where(rel < .14, 4, np.where(rel < .5, 3, np.where(rel < .82, 2, 1)))
        idx = np.where(joint > .62, np.maximum(idx - 1, 1), idx)
        self.img[f] = stone[idx[f]]
        if s >= 6:
            self.img[f & joint_edge & (rel > .1)] = stone[1]
            self.img[f & strata & (rel > .12)] = stone[np.maximum(idx - 1, 0)][f & strata & (rel > .12)]
        # the ground above hangs over the top of the face in a ragged grass lip, with its own dark underside
        H_, W_ = L.shape
        yy, xx = np.mgrid[0:H_, 0:W_]
        src = self.img[np.clip(yy - face, 0, H_ - 1), xx]
        lipk = np.maximum(1, (s * (.08 + .26 * wnoise(self.X, self.Y, .9, 60)))).astype(np.int16)
        lip = f & (face <= lipk)
        self.img[lip] = src[lip] * .9
        under = f & (face == lipk + 1)
        self.img[under] = stone[0] * .6 + self.img[under] * .4
        # the lit rim along the top edge, and the dark line and a soft shadow at the foot
        below = np.zeros_like(f); below[:-1] = f[1:]
        rim = below & ~f
        self.img[rim] = self.img[rim] * .7 + np.array((190, 184, 140), np.float32) * .3
        foot = np.zeros_like(f); foot[1:] = f[:-1]
        foot &= ~f
        self.img[foot] *= .6
        fs = np.zeros_like(foot)
        for k in range(1, max(2, int(s * .35)) + 1):
            fs[k:] |= foot[:-k]
        fs &= ~f & ~foot
        self.img[fs] *= .87
        # side edges: a thin dark line where higher ground meets lower to the left or right
        for dx in (1, -1):
            sh = np.roll(L, dx, axis=1)
            edge = (sh > L) & ~f
            self.img[edge] *= .8
        self.face = f
        self.face_rel = rel
        self.foot = foot

    def paint_water(self):
        w = self.water
        d = nd.distance_transform_edt(w) / self.s       # tiles from the shore
        P = np.array(WATER, np.float32)
        idx = np.where(d < .6, 3, np.where(d < 2.2, 2, 1))
        self.img[w] = P[idx[w]]
        self.wdist = d
        # the drowned village: its houses' walls and roof ridges seen under the water, dark with a pale top edge
        for (sx, sy, sw, sd_) in getattr(Wd, 'SUNK', []):
            r = w & (np.abs(self.X - sx) < sw / 2) & (self.Y > sy - sd_) & (self.Y < sy)
            if not r.any():
                continue
            self.img[r] = self.img[r] * .55 + P[0] * .45
            ridge = r & (np.abs(self.Y - (sy - sd_ * .62)) < max(.08, .8 / self.s))
            self.img[ridge] = self.img[ridge] * .6 + P[3] * .4
            top = r & (self.Y < sy - sd_ + max(.1, 1 / self.s))
            self.img[top] = self.img[top] * .5 + P[3] * .5
        # ripples in a few lanes (by world position)
        rip = w & (np.sin(self.Y * 2.6 + np.sin(self.X * .5) * 1.4 + wnoise(self.X, self.Y, 6, 50) * 4) > .93) & (hash2((self.X * 2).astype(np.int64), (self.Y * 2).astype(np.int64), 52) > .55)
        rip &= (wnoise(self.X, self.Y, 9, 49) > .42) | (d < 2.5)
        self.img[rip] = P[4]
        # the shore: a pale line where land is just above (the bank faces us), a dark band under it
        land = ~w
        up1 = np.zeros_like(w); up1[1:] = land[:-1]
        self.img[w & up1] = P[5] * .55 + self.img[w & up1] * .45
        nb = nd.binary_dilation(w, iterations=max(1, int(self.s * .25))) & land
        self.img[nb] *= .78
        # waterfalls: where the river crosses a face, white water down it; foam where it lands
        fall = self.face & nd.binary_dilation(w, iterations=max(1, int(self.s * .4)))
        rdl = river_dist(self.X, self.Y, Wd.RIVER)
        for st in Wd.STREAMS:
            rdl = np.minimum(rdl, river_dist(self.X, self.Y, st))
        fall &= rdl < .8
        streaks = hash2((self.X * self.s / 1.5).astype(np.int64), np.zeros(w.shape, np.int64), 53)
        self.img[fall] = np.where((streaks[fall] > .45)[:, None], P[5], P[4])
        foam = w & nd.binary_dilation(fall, iterations=max(1, int(self.s * .6)))
        self.img[foam & (hash2((self.X * 4).astype(np.int64), (self.Y * 4).astype(np.int64), 54) > .5)] = P[5]

    def paint_roads(self):
        s = self.s
        allr = [(k, pts) for k, pts in Wd.ROADS if k not in ('rail', 'ferry')]
        # a way that ends without meeting another fades into the grass rather than stopping in a round cap
        ends = {}
        for i, (k, pts) in enumerate(allr):
            if k in ('stair', 'board'):
                continue
            for e in (pts[0], pts[-1]):
                near = any(j != i and seg_dist(np.array([float(e[0])]), np.array([float(e[1])]), p2)[0] < 1.6 for j, (k2, p2) in enumerate(allr))
                if not near:
                    ends.setdefault(i, []).append(e)
        edgen = (wnoise(self.X, self.Y, 1.1, 56) - .5) * .5 + (wnoise(self.X, self.Y, .4, 57) - .5) * .22
        order = {'road': 0, 'lane': 1, 'path': 2, 'board': 3, 'stair': 4}
        for i, (kind, pts) in sorted(enumerate(allr), key=lambda t: order[t[1][0]]):
            if True:
                hw = {'road': 1.3, 'lane': .9, 'path': .55, 'board': .6, 'stair': .75}[kind]
                d = seg_dist(self.X, self.Y, pts)
                hwe = hw + (edgen * hw / 1.3 if kind not in ('stair', 'board') else 0)
                for e in ends.get(i, []):
                    de = np.hypot(self.X - e[0], self.Y - e[1])
                    hwe = hwe * np.clip(de / 2.4 + .1 + edgen * .6, 0, 1)
                m = d < hwe
                edge = (d >= hwe - max(.12, 1.2 / s)) & m
                base, dark, light = (np.array(c, np.float32) for c in ROADC[kind])
                over_water = m & self.water
                if kind == 'stair':
                    rungs = (np.floor(self.Y * 3) % 2 == 0)
                    self.img[m] = np.where(rungs[m][:, None], base, light)
                    self.img[m & (d >= hw - max(.1, 1 / s))] = dark
                else:
                    self.img[m & ~over_water] = base
                    self.img[edge & ~over_water] = dark
                    # worn middle: a lighter streak broken by noise; wheel ruts on the roads and lanes
                    mid = m & (d < hw * .25) & (wnoise(self.X, self.Y, 3, 55) > .5) & ~over_water
                    self.img[mid] = light
                    if kind in ('road', 'lane') and s >= 8:
                        rut = m & (np.abs(d - hw * .5) < max(.05, .6 / s)) & (wnoise(self.X, self.Y, 2, 54) > .35) & ~over_water
                        self.img[rut] = self.img[rut] * .86
                # where a way meets a drop it is cut into the face: a ramp (or steps on a path) between dark stone cheeks
                on_face = m & self.face & ~over_water
                if on_face.any():
                    rel = self.face_rel
                    self.img[on_face] = self.img[on_face] * (.92 - .16 * rel[on_face])[:, None]
                    if kind in ('path', 'stair') or s >= 8:
                        step = on_face & ((np.floor(self.Y * (3.2 if kind != 'road' else 2)) % 2) == 0)
                        self.img[step] *= .9 if kind in ('road', 'lane') else .8
                    cheek = self.face & ~m & (d < hwe + max(.18, 1.6 / s))
                    self.img[cheek] = np.array(STONE[0], np.float32)
                if kind == 'board':
                    gaps = m & (np.floor(self.Y * 4) % 3 == 0)
                    self.img[gaps] = dark
                # bridges: planks across water with dark rails along both sides
                if over_water.any():
                    plank = np.array((118, 86, 56), np.float32)
                    self.img[over_water] = plank
                    self.img[over_water & (np.floor((self.X + self.Y) * 4) % 3 == 0)] = plank * .8
                    rail = over_water & (d >= hw - max(.15, 1.5 / s))
                    self.img[rail] = np.array((46, 32, 22), np.float32)
        for pts in self.roads.get('rail', []):
            d = seg_dist(self.X, self.Y, pts)
            bw_ = getattr(self, 'RAILW', .7)
            bed = d < bw_
            self.img[bed & ~self.water] = np.array(getattr(self, 'RAILC', (84, 76, 70)), np.float32)
            ties = bed & (d < .55) & (np.floor((self.X + self.Y) * 2.4) % 2 == 0)
            self.img[ties] = np.array((70, 48, 34), np.float32)
            rails = bed & (np.abs(d - .32 * bw_ / .7) < max(.06, .7 / s))
            self.img[rails] = np.array((40, 40, 46), np.float32)
            on_face = bed & self.face & ~self.water
            self.img[on_face] = self.img[on_face] * (.92 - .16 * self.face_rel[on_face])[:, None]
            cheek = self.face & ~bed & (d < .7 + max(.18, 1.6 / s))
            self.img[cheek] = np.array(STONE[0], np.float32)
        for pts in self.roads.get('ferry', []):
            d = seg_dist(self.X, self.Y, pts)
            self.img[(d < .2) & (np.floor((self.X + self.Y) * 2) % 2 == 0)] = np.array((170, 190, 186), np.float32)

    # ------------------------------------------------------------ things that stand
    def to_image(self):
        return Image.fromarray(np.clip(self.img, 0, 255).astype(np.uint8)).convert('RGBA')

    def tree_points(self):
        if hasattr(Wd, '_TP'):
            return Wd._TP
        from wk import poisson
        pts = []
        clear = Wd.CLEAR
        for (mix, pg, dens) in Wd.WOODS:
            xs = [p[0] for p in pg]
            ys = [p[1] for p in pg]
            bx0, by0, bx1, by1 = min(xs), min(ys), max(xs), max(ys)
            P = poisson(bx1 - bx0, by1 - by0, 1.7, seed=int(bx0 * 7 + by0), dens=lambda x, y: dens)
            if not P:
                continue
            A = np.array(P) + [bx0, by0]
            XD = A[:, 0] + (wnoise(A[:, 0], A[:, 1], 14, 15) - .5) * 6 + (wnoise(A[:, 0], A[:, 1], 6, 11) - .5) * 2.4
            YD = A[:, 1] + (wnoise(A[:, 0], A[:, 1], 14, 16) - .5) * 6 + (wnoise(A[:, 0], A[:, 1], 6, 13) - .5) * 2.4
            inn = poly(XD, YD, pg)
            for (x, y), ok in zip(A, inn):
                if not ok or any(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < 1 for (cx, cy, rx, ry) in clear):
                    continue
                k = mix[int(hash2(int(x * 10), int(y * 10), 61) * len(mix))]
                pts.append((x, y, k))
        P = poisson(Wd.W, Wd.H, 3.2, seed=77, dens=lambda x, y: Wd.SCATTER * 5 * (wnoise(np.array(x), np.array(y), 12, 78) > .45))
        for (x, y) in P:
            k = ['olive', 'russet', 'bush', 'bush', 'olive'][int(hash2(int(x * 10), int(y * 10), 79) * 5)]
            pts.append((x, y, k))
        for hp in Wd.HEDGES:
            for (xa, ya), (xb, yb) in zip(hp[:-1], hp[1:]):
                L = math.hypot(xb - xa, yb - ya)
                for t in np.arange(0, L, 1.1):
                    x, y = xa + (xb - xa) * t / L + (hash2(int(t * 7), int(xa), 80) - .5) * .6, ya + (yb - ya) * t / L
                    if hash2(int(x * 10), int(y * 10), 81) < .85:
                        pts.append((x, y, 'bush' if hash2(int(x * 10), int(y * 10), 82) < .8 else 'olive'))
        # keep clear of roads, water and buildings
        A = np.array([(x, y) for x, y, k in pts])
        dmin = np.full(len(A), 1e9)
        for kind, rp in Wd.ROADS:
            dmin = np.minimum(dmin, seg_dist(A[:, 0], A[:, 1], rp) - {'road': 1.3, 'lane': .9, 'rail': .8}.get(kind, .6))
        rd = river_dist(A[:, 0], A[:, 1], Wd.RIVER)
        for st in Wd.STREAMS:
            rd = np.minimum(rd, river_dist(A[:, 0], A[:, 1], st))
        wet = np.zeros(len(A), bool)
        for pg in Wd.LAKES:
            wet |= poly(A[:, 0], A[:, 1], pg)
        keep = (dmin > .6) & (rd > .7) & ~wet
        for (k, bx, by, bw, bd, roof, lab) in Wd.B:
            if bw <= 0:
                continue
            keep &= ~((np.abs(A[:, 0] - bx) < bw / 2 + 1) & (A[:, 1] > by - bd - 1.5) & (A[:, 1] < by + 1.2))
        Wd._TP = [p for p, k_ in zip(pts, keep) if k_]
        return Wd._TP


# ---------------------------------------------------------------- icons: every one drawn from its own seed
def _ell(xx, yy, cx, cy, rx, ry):
    return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1


def tree_icon(kind, scale, seed):
    """a small lit tree: crowns as 3-6 overlapping clumps (or a pine's tiers, or a dead tree's bare limbs), lit top left,
    a dark outline; its size, shape and hue its own"""
    rng = np.random.RandomState(seed % (2 ** 31))
    r = max(2.2 if kind != 'bush' else 1.6, scale * ({'pine': .95, 'bush': .55}.get(kind, 1.15)) * (.8 + .45 * rng.rand()))
    Wt, Ht = int(r * 2.6) + 4, int(r * 3.6) + 4
    yy, xx = np.mgrid[0:Ht, 0:Wt].astype(np.float32) + .5
    cx, base = Wt / 2, Ht - 2
    col = np.zeros((Ht, Wt, 4), np.float32)
    m = np.zeros((Ht, Wt), bool)
    st = np.zeros((Ht, Wt), np.int8)
    hue = .92 + .16 * rng.rand()
    if kind in ('dead', 'burnt'):
        trunk = (np.abs(xx - cx) < max(.6, r * .14)) & (yy > base - r * 2.6) & (yy <= base)
        m |= trunk
        for k in range(4):
            a = -math.pi / 2 + (rng.rand() - .5) * 2.2
            L = r * (1.0 + rng.rand())
            y0 = base - r * (1.2 + rng.rand() * 1.2)
            for t in np.linspace(0, 1, int(L * 2) + 2):
                px_, py_ = cx + math.cos(a) * L * t, y0 + math.sin(a) * L * t
                m |= (np.abs(xx - px_) < max(.5, r * .08)) & (np.abs(yy - py_) < .7)
        st[m] = 2
        st[m & (xx < cx)] = 3
        ramp = [(28, 20, 18), (58, 44, 36), (84, 66, 52), (108, 88, 70), (130, 110, 88)]
        if kind == 'burnt':
            ramp = [(12, 10, 10), (26, 22, 22), (40, 34, 32), (58, 50, 46), (74, 64, 58)]
    elif kind == 'pine':
        tiers = 3 + rng.randint(2)
        top = base - r * (2.9 + .5 * rng.rand())
        for i in range(tiers):
            t = (i + 1) / tiers
            hem = top + (base - r * .4 - top) * t
            w_ = r * (.45 + .75 * t) * (.9 + .2 * rng.rand())
            apex = top if i == 0 else top + (base - r * .4 - top) * (i / tiers) - r * .5
            tri = (yy >= apex) & (yy <= hem) & (np.abs(xx - cx) <= w_ * (yy - apex) / max(1, hem - apex))
            m |= tri
            st[tri] = np.where(xx[tri] < cx - w_ * .15, 3, 2)
            st[tri & (yy > hem - max(1, r * .25))] = 1
            st[tri & (xx < cx - w_ * .3) & (yy < hem - r * .4)] = 4
        m |= (np.abs(xx - cx) < max(.6, r * .12)) & (yy > base - r * .5) & (yy <= base)
        ramp = TREE['pine']
    else:
        ramp = TREE.get(kind, TREE['olive'])
        n = 3 + rng.randint(4)
        crown_cy = base - r * (1.7 if kind != 'bush' else .9)
        bright = np.full((Ht, Wt), -9.0, np.float32)
        for k in range(n):
            a = rng.rand() * math.pi * 2
            rr = r * (.55 + .35 * rng.rand())
            ccx, ccy = cx + math.cos(a) * r * .55, crown_cy + math.sin(a) * r * .4 - (r * .2 if k == 0 else 0)
            mm = _ell(xx, yy, ccx, ccy, rr * 1.1, rr)
            nx, ny = (xx - ccx) / rr, (yy - ccy) / rr
            nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1))
            b = -.45 * nx - .62 * ny + .64 * nz - .12 * ((yy - crown_cy) / r)
            bright = np.where(mm & (b > bright - .05), b, bright)
            m |= mm
        st[m] = np.where(bright[m] < .1, 1, np.where(bright[m] < .45, 2, np.where(bright[m] < .8, 3, 4)))
        trunk = (np.abs(xx - cx) < max(.7, r * .16)) & (yy > crown_cy + r * .4) & (yy <= base) & ~m & (kind != 'bush')
        st[trunk] = 2
        m |= trunk
        if kind.startswith('birch'):
            tc = np.array([(70, 66, 60), (150, 146, 136), (196, 190, 178), (210, 204, 190)], np.float32)
        else:
            tc = np.array([(30, 20, 16), (70, 48, 34), (96, 66, 44), (120, 86, 58)], np.float32)
    R = np.array(ramp, np.float32) * hue
    out = np.zeros((Ht, Wt, 4), np.uint8)
    rgb = R[np.clip(st, 0, 4)]
    if kind not in ('dead', 'burnt', 'pine'):
        rgb[trunk] = tc[np.clip(st[trunk] + (xx[trunk] < cx).astype(np.int8), 0, 3)]
    if kind == 'apple':      # the orchard gone feral: a few red apples left in the crown, some gone brown
        fr = m & ~trunk & (rng.rand(*m.shape) < .05) & (st >= 2)
        rgb[fr] = np.where((rng.rand(int(fr.sum())) < .7)[:, None], np.array((176, 40, 30), np.float32), np.array((112, 60, 30), np.float32))
    # the outline: the silhouette's edge in the deepest step
    e = m & ~nd.binary_erosion(m)
    rgb[e] = np.array(OUT, np.float32) * .8 + R[0] * .2
    out[m, :3] = np.clip(rgb[m], 0, 255).astype(np.uint8)
    out[m, 3] = 255
    return Image.fromarray(out, 'RGBA'), (Wt / 2, base)


def tuft_icon(s, seed):
    rng = np.random.RandomState(seed)
    Wt, Ht = max(4, int(s * .7)), max(3, int(s * .45))
    a = np.zeros((Ht + 1, Wt + 1, 4), np.uint8)
    for i in range(max(3, Wt // 2)):
        x = int(1 + i * (Wt - 1) / max(1, Wt // 2 - 1))
        h = int(Ht * (.5 + .5 * rng.rand()))
        for y in range(Ht - h, Ht):
            a[y, x] = (74, 98, 46, 255) if x < Wt / 2 else (62, 84, 40, 255)
        a[Ht - h, x] = (104, 120, 56, 255)
    a[Ht - 1, 1:Wt] = (44, 60, 32, 255)
    return Image.fromarray(a, 'RGBA')


def _sprite(cells_fn, Wt, Ht, outline=True):
    a = np.zeros((Ht, Wt, 4), np.uint8)
    cells_fn(a)
    if outline:
        m = a[..., 3] > 0
        e = m & ~nd.binary_erosion(m, border_value=0)
        a[e, :3] = OUT
    return Image.fromarray(a, 'RGBA')


def decor_icon(kind, s, seed):
    """the small curated things a close view is dense with: flowers, stones, logs, stumps, mushrooms, ferns, reeds, lilies,
    leaf litter, rubble, new shoots, boulders under the cliffs. Each from its own seed; returns (image, anchor x, anchor y)"""
    rng = np.random.RandomState(seed % (2 ** 31))
    u = max(1, int(round(s / 10)))

    def ell(a, cx, cy, rx, ry, ramp, lit=True):
        Ht, Wt = a.shape[:2]
        yy, xx = np.mgrid[0:Ht, 0:Wt] + .5
        nx, ny = (xx - cx) / rx, (yy - cy) / ry
        m = nx * nx + ny * ny <= 1
        b = -.5 * nx - .7 * ny
        st = np.where(b > .45, 3, np.where(b > -.1, 2, np.where(b > -.6, 1, 0))) if lit else np.full(m.shape, 2)
        a[m, :3] = np.array(ramp)[st[m]]
        a[m, 3] = 255
    if kind == 'flowers':
        cols = [(226, 218, 196), (222, 184, 70), (156, 104, 168), (186, 70, 54), (206, 150, 170)]
        c = cols[rng.randint(len(cols))]
        Wt, Ht = int(s * 1.4) + 2, int(s * .8) + 2
        a = np.zeros((Ht, Wt, 4), np.uint8)
        for i in range(4 + rng.randint(6)):
            x, y = 1 + rng.randint(max(1, Wt - 2 - u)), 1 + rng.randint(max(1, Ht - 2 - u))
            a[y + u:y + 2 * u, x:x + u] = (52, 70, 34, 255)
            a[y:y + u, x:x + u] = c + (255,)
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 1, -1
    if kind == 'litter':
        Wt, Ht = int(s * 1.2) + 2, int(s * .7) + 2
        a = np.zeros((Ht, Wt, 4), np.uint8)
        for i in range(5 + rng.randint(6)):
            x, y = rng.randint(Wt - u), rng.randint(Ht - u)
            a[y:y + u, x:x + u * (1 + rng.randint(2))] = [(150, 66, 34), (172, 98, 40), (116, 50, 30), (160, 120, 56)][rng.randint(4)] + (255,)
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 1, -1
    if kind in ('rock', 'boulder'):
        rx = s * ((.3 + .25 * rng.rand()) if kind == 'rock' else (.6 + .4 * rng.rand()))
        ry = rx * (.62 + .15 * rng.rand())
        Wt, Ht = int(rx * 2) + 4, int(ry * 2.4) + 4
        a = np.zeros((Ht, Wt, 4), np.uint8)
        ramp = [STONE[1], STONE[2], STONE[3], STONE[4]] if rng.rand() < .7 else [(46, 40, 34), (72, 62, 52), (98, 86, 70), (124, 110, 90)]
        ell(a, Wt / 2, Ht - ry - 1.5, rx, ry, ramp)
        if kind == 'boulder' and rng.rand() < .6:
            ell(a, Wt / 2 + rx * .5, Ht - ry * .6 - 1.5, rx * .55, ry * .6, ramp)
        if rng.rand() < .4:    # moss on the top
            m = (a[..., 3] > 0) & (np.mgrid[0:Ht, 0:Wt][0] < Ht - ry * 1.5)
            a[m, :3] = (np.array(a[m, :3], np.float32) * .5 + np.array((80, 100, 44)) * .5).astype(np.uint8)
        m = a[..., 3] > 0
        e = m & ~nd.binary_erosion(m, border_value=0)
        a[e, :3] = OUT
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 2, None
    if kind == 'log':
        L, r = s * (1.1 + .9 * rng.rand()), max(2, s * (.2 + .08 * rng.rand()))
        Wt, Ht = int(L) + 4, int(r * 2) + 4
        a = np.zeros((Ht, Wt, 4), np.uint8)
        a[2:2 + int(r * 2), 2:2 + int(L)] = (92, 64, 42, 255)
        a[2:2 + max(1, int(r * .6)), 2:2 + int(L)] = (122, 90, 60, 255)
        a[2 + int(r * 1.4):2 + int(r * 2), 2:2 + int(L)] = (62, 42, 30, 255)
        ell(a, 2 + L - r * .5, 2 + r, r * .55, r, [(110, 84, 56), (150, 116, 78), (170, 136, 92), (186, 152, 104)], lit=False)
        if rng.rand() < .6:
            a[2:3 + u, 2 + int(L * .2):2 + int(L * .55)] = (84, 104, 46, 255)
        m = a[..., 3] > 0
        e = m & ~nd.binary_erosion(m, border_value=0)
        a[e, :3] = OUT
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 2, None
    if kind in ('stump', 'charred'):
        r = s * (.28 + .12 * rng.rand())
        Wt, Ht = int(r * 2) + 4, int(r * 2.4) + 4
        a = np.zeros((Ht, Wt, 4), np.uint8)
        body = (70, 48, 34) if kind == 'stump' else (40, 32, 30)
        a[int(r * .6) + 2:Ht - 2, 2:2 + int(r * 2)] = body + (255,)
        a[int(r * .6) + 2:Ht - 2, 2:2 + max(1, int(r * .6))] = tuple(int(v * 1.3) for v in body) + (255,)
        ell(a, Wt / 2, r * .6 + 2, r, r * .45, [(120, 92, 62), (150, 118, 80), (176, 144, 100), (190, 160, 114)] if kind == 'stump' else [(30, 24, 24), (50, 40, 36), (66, 56, 50), (80, 70, 60)], lit=False)
        m = a[..., 3] > 0
        e = m & ~nd.binary_erosion(m, border_value=0)
        a[e, :3] = OUT
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 2, None
    if kind == 'mushrooms':
        Wt, Ht = int(s * .9) + 4, int(s * .6) + 4
        a = np.zeros((Ht, Wt, 4), np.uint8)
        cap = [(150, 58, 40), (196, 176, 140), (170, 120, 70)][rng.randint(3)]
        for i in range(2 + rng.randint(3)):
            x, h = 1 + rng.randint(max(1, Wt - 3 * u - 1)), u * (2 + rng.randint(2))
            a[Ht - 1 - h:Ht - 1, x + u:x + 2 * u] = (214, 206, 186, 255)
            a[Ht - 1 - h - u:Ht - 1 - h + u, x:x + 3 * u] = cap + (255,)
            a[Ht - 1 - h - u, x:x + u] = (230, 214, 190, 255)
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 1, None
    if kind in ('fern', 'shoots'):
        Wt, Ht = int(s * 1.0) + 4, int(s * .8) + 4
        a = np.zeros((Ht, Wt, 4), np.uint8)
        cols = [(46, 70, 34), (70, 98, 44), (96, 124, 56)] if kind == 'fern' else [(70, 104, 44), (104, 136, 58), (136, 164, 74)]
        n = 5 + rng.randint(3) if kind == 'fern' else 2 + rng.randint(3)
        for i in range(n):
            ang = math.pi * (.15 + .7 * i / max(1, n - 1)) + (rng.rand() - .5) * .3
            L = (Ht - 3) * (.6 + .4 * rng.rand()) * (1 if kind == 'fern' else .6)
            for t in np.linspace(0, 1, int(L) + 2):
                x = Wt / 2 + math.cos(ang) * L * t * (1.1 if kind == 'fern' else .5)
                y = Ht - 2 - math.sin(ang) * L * t + (t * t * L * .35 if kind == 'fern' else 0)
                xi, yi = int(min(max(0, x), Wt - u)), int(min(max(0, y), Ht - u))
                a[yi:yi + u, xi:xi + u] = cols[0 if t < .3 else (1 if x > Wt / 2 else 2)] + (255,)
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 1, None
    if kind == 'reeds':
        Wt, Ht = int(s * 1.0) + 4, int(s * 1.3) + 4
        a = np.zeros((Ht, Wt, 4), np.uint8)
        for i in range(4 + rng.randint(4)):
            x, h = 2 + rng.randint(max(1, Wt - 4)), int(Ht * (.45 + .5 * rng.rand()))
            a[Ht - 1 - h:Ht - 1, x:x + u] = (78, 92, 46, 255) if i % 2 else (104, 112, 56, 255)
            if rng.rand() < .4:
                a[Ht - 1 - h:Ht - 1 - h + 3 * u, x:x + u + 1] = (92, 58, 34, 255)
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 1, None
    if kind == 'lily':
        Wt, Ht = int(s * .9) + 4, int(s * .5) + 4
        a = np.zeros((Ht, Wt, 4), np.uint8)
        ell(a, Wt / 2, Ht / 2, Wt / 2 - 2, Ht / 2 - 1.5, [(36, 66, 40), (52, 88, 46), (70, 108, 54), (90, 126, 62)])
        yy, xx = np.mgrid[0:Ht, 0:Wt]
        a[(np.abs(xx - Wt / 2 - (yy - Ht / 2) * .3) < u * .8) & (yy < Ht / 2), 3] = 0
        if rng.rand() < .3:
            a[int(Ht / 2) - u:int(Ht / 2) + u, int(Wt * .3):int(Wt * .3) + 2 * u] = (220, 200, 206, 255)
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 1, -1
    if kind == 'rubble':
        Wt, Ht = int(s * 1.4) + 4, int(s * .7) + 4
        a = np.zeros((Ht, Wt, 4), np.uint8)
        for i in range(3 + rng.randint(4)):
            rr = s * (.1 + .12 * rng.rand())
            ell(a, 2 + rr + rng.rand() * (Wt - 4 - 2 * rr), Ht - 2 - rr * .7 - rng.rand() * (Ht * .4), rr, rr * .7,
                [STONE[1], STONE[2], STONE[3], STONE[4]] if rng.rand() < .6 else [(40, 30, 26), (62, 46, 38), (86, 64, 50), (104, 80, 62)])
        m = a[..., 3] > 0
        e = m & ~nd.binary_erosion(m, border_value=0)
        a[e, :3] = OUT
        return Image.fromarray(a, 'RGBA'), Wt / 2, Ht - 2, None
    return None


def house_icon(w, d, roof, scale, seed, kind='house'):
    """a house in miniature, 3/4 from the front: a lit roof plane over a wall with a door and windows, its own proportions"""
    rng = np.random.RandomState(seed % (2 ** 31))
    s = scale
    Wp = max(5, int(w * s))
    wall_h = max(3, int(s * (1.0 + .25 * rng.rand()) * (1.4 if kind in ('hall', 'home', 'manor') else 1)))
    roof_h = max(3, int(d * s * .55))
    Hp = wall_h + roof_h + 3
    img = np.zeros((Hp, Wp + 2, 4), np.uint8)
    R = ROOF.get(roof, ROOF['slate'])
    # roof: a trapezoid, the front plane lit on its left, its right end a step darker
    for yy in range(roof_h):
        inset = int(round((roof_h - yy) * {'shack': .15, 'bridge': .12}.get(kind, .35)))
        for xx in range(1 + inset, Wp + 1 - inset):
            c = R[2] if xx < Wp * .62 else R[1]
            if yy == 0:
                c = R[3]
            if (yy % max(2, int(s * .5))) == 0 and yy:
                c = tuple(int(v * .86) for v in c)
            img[yy + 1, xx, :3] = c
            img[yy + 1, xx, 3] = 255
    # the wall
    for yy in range(roof_h, roof_h + wall_h):
        for xx in range(1, Wp + 1):
            c = WALL[2] if xx > 2 else WALL[3]
            if roof == 'brick':
                c = ROOF['brick'][2] if (yy + xx // 3) % 3 else ROOF['brick'][1]
            if roof in ('barn',):
                c = ROOF['barn'][2]
            img[yy + 1, xx, :3] = c
            img[yy + 1, xx, 3] = 255
    # clapboard lines at close scales, then the eave's shadow on the wall
    if s >= 10 and roof not in ('brick', 'barn'):
        for yy in range(roof_h + 2, roof_h + wall_h + 1, max(2, int(s * .22))):
            img[yy, 1:Wp + 1, :3] = (img[yy, 1:Wp + 1, :3] * .86).astype(np.uint8)
    img[roof_h + 1, 1:Wp + 1, :3] = (img[roof_h + 1, 1:Wp + 1, :3] * .6).astype(np.uint8)
    if kind == 'bridge':
        # the covered bridge's long side: upright boards, a dark slit of the inside showing under the eave
        for xx in range(1, Wp + 1, max(2, int(s * .3))):
            img[roof_h + 2:roof_h + wall_h + 1, xx, :3] = (img[roof_h + 2:roof_h + wall_h + 1, xx, :3] * .8).astype(np.uint8)
        img[roof_h + 2:roof_h + 2 + max(1, int(s * .22)), 3:Wp - 1, :3] = (24, 16, 14)
    elif s >= 6:
        dx = int(Wp * (.35 + .3 * rng.rand()))
        dh = max(2, int(wall_h * .6))
        img[roof_h + wall_h + 1 - dh:roof_h + wall_h + 1, dx:dx + max(1, int(s * .3)), :3] = (34, 26, 22)
        for k in range(max(1, int(w // 2))):
            wx = int(1 + (k + .5) * Wp / max(1, w // 2 + 1))
            if abs(wx - dx) < 2:
                continue
            wy = roof_h + 1 + max(1, int(wall_h * .25))
            ww, wh = max(1, int(s * .28)), max(1, int(s * .3))
            if s >= 10:
                img[wy - 1:wy + wh + 1, wx - 1:wx + ww + 1, :3] = (168, 154, 126)
                img[wy + wh + 1, wx - 1:wx + ww + 1, :3] = (70, 58, 48)
            img[wy:wy + wh, wx:wx + ww, :3] = (40, 44, 58) if rng.rand() < .75 else ((22, 18, 18) if rng.rand() < .5 else (170, 140, 80))
            if s >= 10 and ww >= 3:
                img[wy:wy + wh, wx + ww // 2, :3] = (168, 154, 126)
    if s >= 10:
        # shingle joints near the eaves, a chimney on the roof's right, window frames, a porch step
        for yy in range(2, roof_h, max(2, int(s * .3))):
            for xx in range(2 + (yy * 3) % 5, Wp, max(3, int(s * .5))):
                if img[yy + 1, xx, 3] and yy > roof_h * .5:
                    img[yy + 1, xx, :3] = (img[yy + 1, xx, :3] * .8).astype(np.uint8)
        if kind not in ('ruin', 'shack', 'bridge') and rng.rand() < .8:
            cx_ = int(Wp * (.7 + .15 * rng.rand()))
            ch = max(3, int(s * .7))
            img[1:1 + ch, cx_:cx_ + max(2, int(s * .3)), :3] = (110, 60, 46)
            img[1:1 + ch, cx_:cx_ + max(2, int(s * .3)), 3] = 255
        if kind == 'shack':
            hx_ = int(Wp * .62)
            img[roof_h // 3:roof_h // 3 + max(2, int(s * .35)), hx_:hx_ + max(3, int(s * .5)), :3] = (14, 10, 12)
        if kind != 'bridge':
            img[Hp - 2:Hp, max(1, int(Wp * .3)):int(Wp * .7), :3] = (118, 94, 66)
            img[Hp - 2:Hp, max(1, int(Wp * .3)):int(Wp * .7), 3] = 255
    a = img[..., 3] > 0
    e = a & ~nd.binary_erosion(a, border_value=0)
    img[e, :3] = OUT
    return Image.fromarray(img, 'RGBA')


class Painter:
    def __init__(self, world):
        self.w = world
        self.im = world.to_image()
        self.items = []     # (sort y, image, x, y)

    def place(self, im, x, y, ax, ay, sort=None):
        px_, py_ = self.w.px(x, y)
        self.items.append((y if sort is None else sort, im, int(round(px_ - ax)), int(round(py_ - ay))))

    def flush(self):
        for (sy, im, x, y) in sorted(self.items, key=lambda t: t[0]):
            if x > self.im.width or y > self.im.height or x + im.width < 0 or y + im.height < 0:
                continue
            cx0, cy0 = max(0, x), max(0, y)
            crop = im.crop((cx0 - x, cy0 - y, min(im.width, self.im.width - x), min(im.height, self.im.height - y)))
            self.im.alpha_composite(crop, (cx0, cy0))
        self.items = []

    def trees(self):
        w = self.w
        x0, y0, x1, y1 = w.box
        cache = {}
        for (x, y, k) in w.tree_points():
            if not (x0 - 3 <= x <= x1 + 3 and y0 - 2 <= y <= y1 + 6):
                continue
            sd = int(hash2(int(x * 10), int(y * 10), 62) * 1e6)
            key = (k, sd % 24) if w.s < 8 else (k, sd)
            if key not in cache:
                cache[key] = tree_icon(k, w.s, sd if w.s >= 8 else sd % 24 + 1)
            im, (ax, ay) = cache[key]
            self.place(im, x, y, ax, ay)

    def tufts(self):
        """at close scales, the grass's texture is small filled clumps gathered in drifts (STANDARD 12.2), by world position"""
        w = self.w
        if w.s < 8:
            return
        from wk import poisson
        x0, y0, x1, y1 = w.box
        cache = {}
        P = poisson(x1 - x0, y1 - y0, .9, seed=int(x0 * 3 + y0), dens=lambda x, y: float(wnoise(np.array(x + x0), np.array(y + y0), 7, 91) > .52) * .8)
        for (x, y) in P:
            X, Y = x + x0, y + y0
            ix, iy = int((X - x0) * w.s), int((Y - y0) * w.s)
            if not (0 <= ix < w.Wp and 0 <= iy < w.Hp) or w.water[iy, ix] or w.face[iy, ix]:
                continue
            k = Wd.DISTRICTS[w.dk[iy, ix]][0]
            if k in ('corn', 'ash', 'town') or self.on_road(X, Y):
                continue
            sd = int(hash2(int(X * 10), int(Y * 10), 92) * 6)
            if sd not in cache:
                cache[sd] = tuft_icon(w.s, sd)
            im = cache[sd]
            self.place(im, X, Y, im.width / 2, im.height - 1, sort=-1)

    def occupied(self):
        """where nothing small may be scattered: the ways, the faces, buildings and their yards, fields and plots"""
        if hasattr(self, '_occ'):
            return self._occ
        w = self.w
        occ = w.face.copy()
        for kind, pts in Wd.ROADS:
            if kind != 'ferry':
                occ |= seg_dist(w.X, w.Y, pts) < {'road': 1.8, 'lane': 1.4, 'rail': 1.2}.get(kind, 1.0)
        for (k, bx, by, bw, bd, roof, lab) in Wd.B:
            if bw <= 0 or k in ('hedges',):
                continue
            pad = 1.0 if k not in ('graves', 'quarry', 'ironfence', 'maze', 'orchardrows', 'cars') else .2
            occ |= (np.abs(w.X - bx) < bw / 2 + pad) & (w.Y > by - bd - 2.2) & (w.Y < by + 1.4)
        for (x, y, w_, d_, roof) in Wd.TOWN_FILL:
            occ |= (np.abs(w.X - x) < w_ / 2 + 1) & (w.Y > y - d_ - 2.2) & (w.Y < y + 1.4)
        for (x0, y0, x1, y1, k) in Wd.FIELDS:
            occ |= (w.X > x0 - .4) & (w.X < x1 + .4) & (w.Y > y0 - .4) & (w.Y < y1 + .4)
        for (fx, fy, fw, fd) in Wd.FOUNDATIONS:
            occ |= (np.abs(w.X - fx) < fw / 2 + .4) & (w.Y > fy - fd - .6) & (w.Y < fy + .4)
        self._occ = occ
        return occ

    def decor(self):
        """the dense, curated small things of a close view (STANDARD 12: nothing stamped): each spot drawn from its own
        seed, chosen by what ground it is on: flowers and stones in the meadows, logs, stumps, mushrooms and ferns in the
        woods, soot, rubble and new shoots on the burnt plateau, reeds on the banks, lilies on still water, boulders fallen
        under every cliff, leaves everywhere in drifts"""
        w = self.w
        if w.s < 8:
            return
        from wk import poisson
        x0, y0, x1, y1 = w.box
        occ = self.occupied()
        P = poisson(x1 - x0, y1 - y0, 1.05, seed=int(x0 * 5 + y0 * 3 + 7), dens=lambda x, y: .95)
        if not P:
            return
        A = np.array(P) + [x0, y0]
        wood = np.zeros(len(A), bool)
        for (mix, pg, dens) in Wd.WOODS:
            if dens >= .5:
                wood |= poly(A[:, 0], A[:, 1], pg)
        footn = nd.binary_dilation(w.foot, iterations=max(1, int(w.s * .7)))
        land_d = nd.distance_transform_edt(~w.water) / w.s
        cache = {}
        for (X, Y), inw in zip(A, wood):
            ix, iy = int((X - x0) * w.s), int((Y - y0) * w.s)
            if not (0 <= ix < w.Wp and 0 <= iy < w.Hp):
                continue
            h = hash2(int(X * 37), int(Y * 37), 95)
            fl = wnoise(np.array(X), np.array(Y), 5, 96)           # drifts: flowers and leaves gather, they are not sprinkled
            k = Wd.DISTRICTS[w.dk[iy, ix]][0]
            kind = None
            if w.water[iy, ix]:
                if w.wdist[iy, ix] < 1.6 and not w.pools[iy, ix] and h < .22 and fl > .45 and river_dist(np.array([X]), np.array([Y]), Wd.RIVER)[0] > .5:
                    kind = 'lily'
                elif w.pools[iy, ix] and h < .3:
                    kind = 'lily'
            elif occ[iy, ix]:
                continue
            elif footn[iy, ix] and h < .4:
                kind = 'boulder' if h < .22 else 'rock'
            elif land_d[iy, ix] < 1.3 and h < .55:
                kind = 'reeds'
            elif k == 'ash':
                kind = 'charred' if h < .035 else ('rubble' if h < .09 else ('shoots' if h < .3 and fl > .4 else ('litter' if h < .36 else None)))
            elif inw or k in ('pine', 'oakwood', 'birch'):
                kind = 'log' if h < .04 else ('stump' if h < .08 else ('mushrooms' if h < .16 else ('fern' if h < .4 else ('litter' if fl > .5 and h < .6 else None))))
            elif k == 'fen':
                kind = 'reeds' if h < .25 else ('stump' if h < .3 else ('mushrooms' if h < .36 else None))
            elif k in ('meadow', 'farm', 'dry', 'greyfield', 'lowfield', 'orchard', 'town'):
                if fl > .55 and h < (.5 if k != 'town' else .2):
                    kind = 'flowers' if k != 'dry' else 'litter'
                elif h < .05:
                    kind = 'rock'
                elif fl < .4 and h < .16 and k != 'town':
                    kind = 'litter'
            if kind is None:
                continue
            sd = int(hash2(int(X * 13), int(Y * 13), 97) * 1e6)
            key = (kind, sd % 40)
            if key not in cache:
                cache[key] = decor_icon(kind, w.s, sd % 40 + hash(kind) % 1000)
            im, ax, ay, sort = cache[key]
            self.place(im, X, Y, ax, ay, sort=sort if sort is None else -1 + Y * 1e-4)

    def lamps_fences(self):
        """street lamps; low picket fences in front of the town's houses (some, never all, each its own length and gate)"""
        w, s = self.w, self.w.s
        if s < 6:
            return
        u = max(1, int(s / 10))
        for (lx, ly) in getattr(Wd, 'LAMPS', []):
            Ht, Wt = int(s * 1.6) + 3, max(5, int(s * .5)) + 2
            a = np.zeros((Ht, Wt, 4), np.uint8)
            cx = Wt // 2
            a[int(s * .35):Ht - 1, cx - u // 2:cx - u // 2 + max(1, u), :] = (44, 40, 42, 255)
            a[1:int(s * .42), 1:Wt - 1] = (44, 40, 42, 255)
            a[2:int(s * .42) - 1, 2:Wt - 2] = (176, 160, 112, 255)
            a[Ht - 1 - u:Ht - 1, cx - u - 1:cx + u + 1] = (44, 40, 42, 255)
            m = a[..., 3] > 0
            e = m & ~nd.binary_erosion(m, border_value=0)
            a[e, :3] = OUT
            self.place(Image.fromarray(a, 'RGBA'), lx, ly, Wt / 2, Ht - 1)
        if s < 8:
            return
        road = np.zeros((w.Hp, w.Wp), bool)
        for kind, pts in Wd.ROADS:
            road |= seg_dist(w.X, w.Y, pts) < {'road': 1.4, 'lane': 1.0}.get(kind, .8)
        town = [(bx, by, bw) for (k, bx, by, bw, bd, roof, lab) in Wd.B if k == 'house'] + [(x, y, w_) for (x, y, w_, d_, r) in Wd.TOWN_FILL]
        for (bx, by, bw) in town:
            hs = hash2(int(bx * 10), int(by * 10), 98)
            if hs < .4:
                continue
            fy = by + .75
            xa, xb = bx - bw / 2 - .4 - hs * .4, bx + bw / 2 + .2 + hs * .5
            gate = bx - .4 + (hs - .7) * 2
            L = int((xb - xa) * s)
            Ht = int(s * .5) + 3
            a = np.zeros((Ht, L + 2, 4), np.uint8)
            col = (150, 130, 98) if hs < .8 else (176, 168, 150)
            for xp in range(L):
                X_ = xa + xp / s
                if abs(X_ - gate) < .5:
                    continue
                ix, iy = int((X_ - w.box[0]) * s), int((fy - w.box[1]) * s)
                if 0 <= ix < w.Wp and 0 <= iy < w.Hp and road[iy, ix]:
                    continue
                a[int(s * .18):int(s * .18) + u, xp + 1] = col + (255,)
                if xp % max(3, int(s * .3)) == 0 and hash2(int(X_ * 9), int(fy * 9), 99) > .12:   # a picket missing here and there
                    a[1:Ht - 1, xp + 1:xp + 1 + u] = col + (255,)
            m = a[..., 3] > 0
            if not m.any():
                continue
            e = m & ~nd.binary_erosion(m, border_value=0)
            a[e, :3] = tuple(int(v * .45) for v in col)
            self.place(Image.fromarray(a, 'RGBA'), xa, fy, 1, Ht - 1)

    def on_road(self, X, Y):
        if not hasattr(self, '_roadmask'):
            m = np.zeros((self.w.Hp, self.w.Wp), bool)
            for kind, pts in Wd.ROADS:
                m |= seg_dist(self.w.X, self.w.Y, pts) < 1.4
            self._roadmask = m
        ix, iy = int((X - self.w.box[0]) * self.w.s), int((Y - self.w.box[1]) * self.w.s)
        return self._roadmask[min(iy, self.w.Hp - 1), min(ix, self.w.Wp - 1)]

    def shadow(self, x, y, rx, ry, a=90):
        px_, py_ = self.w.px(x, y)
        R = int(rx * self.w.s) + 1
        Q = int(ry * self.w.s) + 1
        sh = np.zeros((2 * Q + 1, 2 * R + 1, 4), np.uint8)
        yy, xx = np.mgrid[-Q:Q + 1, -R:R + 1]
        sh[(xx / max(1, R)) ** 2 + (yy / max(1, Q)) ** 2 <= 1] = (40, 28, 30, a)
        self.im.alpha_composite(Image.fromarray(sh, 'RGBA'), (int(px_ - R + self.w.s * .3), int(py_ - Q)))

    def buildings(self):
        w, s = self.w, self.w.s
        g = np.asarray(self.im).copy()
        for (k, bx, by, bw, bd, roof, lab) in Wd.B:
            sd = int(hash2(int(bx * 10), int(by * 10), 63) * 1e6)
            self._roof = roof
            X, Y = w.px(bx, by)
            if k in ('plot', 'green', 'garden', 'orchardrows', 'maze', 'graves', 'quarry', 'ironfence', 'fence', 'cars', 'hedges',
                     'dolls', 'boats', 'dam', 'dock', 'yard', 'beds', 'reeds', 'square'):
                self.flat(k, bx, by, bw, bd, sd)
                continue
            if k == 'station':
                self.platform(bx, by)
            if k in ('house', 'shack', 'shed', 'hall', 'school', 'farmhouse', 'manor', 'garage', 'filling', 'motel', 'home', 'cabin',
                     'den', 'hut', 'barn', 'mill', 'ruin', 'station', 'church', 'chapel', 'bridge'):
                hk = 'shack' if k == 'shack' else k
                im = house_icon(bw, bd, roof or 'slate', s, sd, hk)
                self.shadow(bx, by + .2, bw * .55, .5)
                self.place(im, bx, by, im.width / 2, im.height - 1)
                ex = self.extra(k, bx, by, bw, bd, sd)
                continue
            self.extra(k, bx, by, bw, bd, sd)

    def platform(self, bx, by):
        """a station's platform: stone slabs along the line beside its building, a pale edge where you wait"""
        w = self.w
        img = np.asarray(self.im).astype(np.float32)
        X, Y = w.X, w.Y
        d = np.full(X.shape, 1e9)
        for kind, pts in Wd.ROADS:
            if kind == 'rail':
                d = np.minimum(d, seg_dist(X, Y, pts))
        m = (d > .72) & (d < 1.75) & (np.hypot(X - bx, Y - by) < 5) & ~w.water
        slab = np.floor((X + Y) * 2) % 2 == 0
        img[m, :3] = np.where(slab[m][:, None], (128, 120, 108), (116, 108, 98))
        img[m & (d < .85), :3] = (176, 160, 104)
        img[m & (d > 1.62), :3] = (70, 64, 60)
        self.im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGBA')

    def foundations(self):
        """Old Marrow's burnt houses: low broken stone walls round a sooted floor, each round its standing chimney"""
        w = self.w
        img = np.asarray(self.im).astype(np.float32)
        X, Y = w.X, w.Y
        for (fx, fy, fw, fd) in getattr(Wd, 'FOUNDATIONS', []):
            inner = (np.abs(X - fx) < fw / 2 - .35) & (Y > fy - fd + .35) & (Y < fy - .35)
            outer = (np.abs(X - fx) < fw / 2) & (Y > fy - fd) & (Y < fy)
            wall = outer & ~inner & (wnoise(X, Y, .8, int(fx * 7)) > .28)
            img[inner, :3] = img[inner, :3] * .55 + np.array((40, 34, 32)) * .45
            img[wall, :3] = np.array(STONE[3])
            img[wall & (Y > fy - .2), :3] = np.array(STONE[1])
            img[wall & (X < fx - fw / 2 + .12), :3] = np.array(STONE[4])
            beam = inner & (np.abs((X - fx) * .6 - (Y - fy + fd / 2)) < max(.06, .9 / w.s))
            img[beam, :3] = (30, 22, 20)
        self.im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGBA')

    def town_fill(self):
        for (x, y, w_, d_, roof) in Wd.TOWN_FILL:
            sd = int(hash2(int(x * 10), int(y * 10), 83) * 1e6)
            im = house_icon(w_, d_, roof, self.w.s, sd)
            self.shadow(x, y + .2, w_ * .55, .5)
            self.place(im, x, y, im.width / 2, im.height - 1)

    def extra(self, k, bx, by, bw, bd, sd):
        """the special things: towers, the steeple, the mill wheel, the chimneys, the hollow tree, the lookout..."""
        s = self.w.s * getattr(self, 'LMS', {}).get(k, 1)     # landmarks may be drawn larger on an overview
        rng = np.random.RandomState(sd)

        def draw(cells, x, y, ax, ay, sort=None):
            # cells: list of (x0, y0, x1, y1, colour) in px within a small canvas
            Wc = max(c[2] for c in cells) + 2
            Hc = max(c[3] for c in cells) + 2
            a = np.zeros((Hc, Wc, 4), np.uint8)
            for (cx0, cy0, cx1, cy1, col) in cells:
                a[cy0:cy1, cx0:cx1, :3] = col
                a[cy0:cy1, cx0:cx1, 3] = 255
            m = a[..., 3] > 0
            e = m & ~nd.binary_erosion(m, border_value=0)
            a[e, :3] = OUT
            self.place(Image.fromarray(a, 'RGBA'), x, y, ax if ax is not None else Wc / 2, Hc - 1, sort)
        u = max(1, int(s * .25))
        if k in ('church', 'chapel'):
            tw = max(3, int(s * .9))
            th = max(6, int(s * (3.4 if k == 'church' else 2.6)))
            roof = ROOF['copper' if k == 'chapel' else 'slate']
            cells = [(1, th // 3, tw + 1, th, WALL[3]), (1 + tw // 3, th // 3 + 2, 1 + tw - tw // 3, th // 3 + 4, (30, 26, 34))]
            for i in range(th // 3):
                ww = max(1, int(tw * i / max(1, th // 3)))
                cells.append((1 + tw // 2 - ww // 2, i, 1 + tw // 2 + (ww + 1) // 2 + 1, i + 1, roof[2] if i < th // 6 else roof[1]))
            draw(cells, bx - bw * .32, by - bd * .5, None, None, sort=by + .01)
        elif k == 'hall':
            tw = max(3, int(s * .8))
            draw([(1, 0, tw + 1, int(s * 1.6), WALL[3]), (1 + tw // 4, int(s * .4), 1 + tw - tw // 4, int(s * .4) + max(1, tw // 2), (210, 200, 170))],
                 bx, by - bd * .55, None, None, sort=by + .01)
        elif k == 'tower':
            h = int(s * 4)
            draw([(0, 0, int(s * 2), int(s * 1.2), (110, 118, 120)), (0, int(s * .2), int(s * 2), int(s * .5), (140, 146, 146)),
                  (u, int(s * 1.2), u * 2, h, (60, 56, 58)), (int(s * 2) - u * 2, int(s * 1.2), int(s * 2) - u, h, (60, 56, 58))], bx, by, None, None)
        elif k == 'tank':
            draw([(0, 0, int(s * 1.6), int(s * 1.1), (92, 70, 56)), (u, int(s * 1.1), u * 2, int(s * 2.4), (50, 40, 34)),
                  (int(s * 1.6) - u * 2, int(s * 1.1), int(s * 1.6) - u, int(s * 2.4), (50, 40, 34))], bx, by, None, None)
        elif k == 'lookout':
            h = int(s * 5)
            draw([(0, 0, int(s * 2), int(s * 1.1), (96, 70, 48)), (0, 0, int(s * 2), max(1, int(s * .3)), (60, 44, 30)),
                  (u, int(s * 1.1), u * 2, h, (70, 52, 38)), (int(s * 2) - u * 2, int(s * 1.1), int(s * 2) - u, h, (70, 52, 38)),
                  (u, int(s * 3), int(s * 2) - u, int(s * 3) + u, (70, 52, 38))], bx, by, None, None)
        elif k == 'watch':
            draw([(0, 0, int(s * 1.6), int(s * .9), (110, 84, 56)), (u, int(s * .9), u * 2, int(s * 3), (78, 58, 40)),
                  (int(s * 1.6) - u * 2, int(s * .9), int(s * 1.6) - u, int(s * 3), (78, 58, 40))], bx, by, None, None)
        elif k == 'windpump':
            r = max(2, int(s * .9))
            cells = [(r - u, r, r + u, int(s * 3.4), (70, 70, 76))]
            for a in range(0, 360, 45):
                xx, yy = r + math.cos(math.radians(a)) * r, r + math.sin(math.radians(a)) * r
                cells.append((int(min(r, xx)), int(min(r, yy)), int(max(r, xx)) + 1, int(max(r, yy)) + 1, (150, 146, 140)))
            draw(cells, bx, by, None, None)
        elif k == 'crane':
            draw([(int(s * .6), 0, int(s * .6) + u * 2, int(s * 4), (96, 64, 30)), (0, 0, int(s * 3), u * 2, (96, 64, 30)),
                  (int(s * 2.6), u * 2, int(s * 2.6) + u, int(s * 1.6), (40, 38, 40))], bx, by, None, None)
        elif k == 'mine':
            draw([(0, 0, int(s * 2), int(s * 1.4), (70, 52, 36)), (u, u, int(s * 2) - u, int(s * 1.4), (10, 8, 8))], bx, by, None, None)
        elif k == 'tunnel':
            draw([(0, 0, int(s * 4), int(s * 2.2), STONE[3]), (u * 2, u * 2, int(s * 4) - u * 2, int(s * 2.2), (8, 8, 10))], bx, by, None, None)
        elif k == 'steeple':
            # the drowned church's steeple standing out of the reservoir: a stone tower, louvred belfry, slate spire
            h = int(s * 4.6)
            tw = max(3, int(s * 1.3))
            sp = int(s * 2.0)
            cells = [(0, sp, tw, h, (124, 116, 104)), (0, sp, max(1, tw // 3), h, (146, 138, 122)),
                     (tw // 3, sp + int(s * .4), tw - tw // 3, sp + int(s * 1.1), (24, 22, 26)),
                     (0, h - max(1, int(s * .5)), tw, h, (70, 80, 84))]
            for i in range(sp):
                ww = max(1, int(tw * i / max(1, sp)))
                cells.append((tw // 2 - ww // 2, i, tw // 2 + (ww + 1) // 2 + 1, i + 1, (66, 64, 78) if i > sp * .2 else (84, 82, 96)))
            draw(cells, bx, by, None, None)
            if s >= 6:   # the water rings round its foot
                Rr = int(s * 1.6)
                a = np.zeros((Rr + 2, 2 * Rr + 2, 4), np.uint8)
                yy, xx = np.mgrid[0:Rr + 2, 0:2 * Rr + 2]
                d_ = np.hypot((xx - Rr) / Rr, (yy - Rr / 2) / (Rr / 2))
                a[(np.abs(d_ - .8) < .06) | (np.abs(d_ - .5) < .06)] = (130, 160, 162, 255)
                self.place(Image.fromarray(a, 'RGBA'), bx + .3 * (tw / s), by + .2, Rr, Rr / 2, sort=by - .01)
        elif k == 'drowned':
            draw([(0, int(s * .8), int(s * 3.4), int(s * 1.5), ROOF['slate'][1]), (int(s * .5), 0, int(s * 2.9), int(s * .9), ROOF['slate'][2]),
                  (int(s * .5), 0, int(s * 2.9), max(1, int(s * .2)), ROOF['slate'][3]), (int(s * 2.2), int(s * .2), int(s * 2.2) + max(1, u), int(s * .8), (14, 10, 12))],
                 bx, by, None, None)
        elif k == 'stall':
            # a market stall: a striped awning on two posts over a plank counter and its crates
            R_ = ROOF.get(getattr(self, '_roof', 'red'), ROOF['red'])
            Wc, aw = max(6, int(bw * s)), max(3, int(s * .55))
            cells = [(u, aw, u * 2, aw + int(s * .9), (70, 50, 34)), (Wc - u * 2, aw, Wc - u, aw + int(s * .9), (70, 50, 34)),
                     (0, aw + int(s * .45), Wc, aw + int(s * .7), (120, 90, 58))]
            for i in range(0, Wc, max(2, int(s * .3))):
                cells.append((i, 0, min(Wc, i + max(2, int(s * .3))), aw, R_[2] if (i // max(2, int(s * .3))) % 2 == 0 else (206, 192, 160)))
            cells.append((int(Wc * .2), aw + int(s * .2), int(Wc * .2) + max(2, int(s * .3)), aw + int(s * .45), (196, 110, 40)))
            draw(cells, bx, by, None, None)
        elif k == 'fountain':
            # the square's fountain, long dry: a stone basin with a skin of green rainwater and a broken column
            R_ = max(3, int(s * 2.1))
            Hc = int(R_ * 1.3) + int(s * 1.2) + 3
            a = np.zeros((Hc, 2 * R_ + 3, 4), np.uint8)
            yy, xx = np.mgrid[0:Hc, 0:2 * R_ + 3] + .5
            cy_ = Hc - R_ * .6 - 2
            e1 = ((xx - R_ - 1.5) / R_) ** 2 + ((yy - cy_) / (R_ * .6)) ** 2
            a[e1 <= 1] = (118, 110, 98, 255)
            a[(e1 <= 1) & (yy > cy_)] = (96, 90, 82, 255)
            e2 = ((xx - R_ - 1.5) / (R_ * .78)) ** 2 + ((yy - cy_ + R_ * .08) / (R_ * .44)) ** 2
            a[e2 <= 1] = (50, 66, 54, 255)
            a[(e2 <= 1) & (hash2(xx.astype(np.int64), yy.astype(np.int64), 86) > .8)] = (74, 92, 60, 255)
            cw = max(2, int(s * .4))
            top = int(cy_ - s * 1.1)
            a[top:int(cy_), R_ + 1 - cw // 2:R_ + 1 - cw // 2 + cw] = (150, 140, 124, 255)
            a[top:int(cy_), R_ + 1 - cw // 2 + cw - max(1, cw // 3):R_ + 1 - cw // 2 + cw] = (112, 104, 94, 255)
            a[top:top + max(1, int(s * .2)), R_ + 1 - cw // 2 + cw // 2:R_ + 1 - cw // 2 + cw] = 0    # its top broken off
            m = a[..., 3] > 0
            ed = m & ~nd.binary_erosion(m, border_value=0)
            a[ed, :3] = OUT
            self.place(Image.fromarray(a, 'RGBA'), bx, by, R_ + 1.5, Hc - 2)
        elif k == 'roofless':
            Wc = int(bw * s)
            Hc = int(s * 2.2)
            draw([(0, 0, Wc, Hc, (112, 104, 94)), (u * 2, u * 2, Wc - u * 2, Hc - u, (40, 34, 32)),
                  (Wc // 2 - u, int(Hc * .4), Wc // 2 + u, Hc - u, (150, 140, 120))], bx, by, None, None)
        elif k == 'chimney':
            draw([(0, 0, max(2, int(s * .7)), int(s * 2.2), STONE[3]), (0, 0, max(2, int(s * .7)), u, STONE[1])], bx, by, None, None)
        elif k == 'mill':
            r = max(2, int(s * 1.1))
            cells = [(r - u, 0, r + u, 2 * r, (70, 50, 34)), (0, r - u, 2 * r, r + u, (70, 50, 34))]
            draw(cells, bx - bw * .5 - .4, by - .2, None, None, sort=by + .02)
        elif k == 'hollowtree':
            im, (ax, ay) = tree_icon('russet', s * 1.9, sd)
            self.place(im, bx, by, ax, ay)
            if s >= 6:
                draw([(0, 0, max(2, int(s * .4)), max(3, int(s * .7)), (10, 6, 6))], bx + .2, by - .9, None, None, sort=by + .01)
        elif k == 'deadoak':
            im, (ax, ay) = tree_icon('dead', s * 1.6, sd)
            self.place(im, bx, by, ax, ay)
        elif k == 'well':
            draw([(0, int(s * .5), int(s), int(s * 1.1), STONE[3]), (u, 0, u * 2, int(s * .6), (70, 50, 34)),
                  (int(s) - u * 2, 0, int(s) - u, int(s * .6), (70, 50, 34)), (0, 0, int(s), u, (70, 50, 34))], bx, by, None, None)
        elif k == 'bell':
            draw([(0, 0, int(s * 1.4), u, (70, 50, 34)), (u, 0, u * 2, int(s * 1.6), (70, 50, 34)),
                  (int(s * 1.4) - u * 2, 0, int(s * 1.4) - u, int(s * 1.6), (70, 50, 34)), (int(s * .4), u, int(s), int(s * .9), (110, 96, 56))], bx, by, None, None)
        elif k == 'sign' or k == 'countyline':
            draw([(int(s * .4), 0, int(s * .4) + u, int(s * 1.4), (70, 50, 34)), (0, 0, int(s * 1.2), int(s * .5), (150, 130, 90))], bx, by, None, None)
        elif k == 'camp':
            draw([(0, int(s * .4), int(s * 1.6), int(s * 1.2), (120, 108, 80)), (int(s * .3), 0, int(s * 1.3), int(s * .45), (96, 86, 64))], bx, by, None, None)
        elif k == 'bigoak':
            im, (ax, ay) = tree_icon('russet', s * 2.2, 7)
            self.place(im, bx, by, ax, ay)
        elif k == 'woodpile':
            cells = [(0, 0, int(s * 2), int(s * .9), (96, 70, 46))]
            for i in range(int(s * 2) // max(2, int(s * .3))):
                xx = i * max(2, int(s * .3))
                cells.append((xx, int(s * .3), xx + max(1, int(s * .2)), int(s * .5), (150, 120, 80)))
            draw(cells, bx, by, None, None)
        elif k == 'scarecrow':
            draw([(int(s * .45), 0, int(s * .55) + 1, int(s * 1.6), (80, 58, 40)), (0, int(s * .45), int(s), int(s * .6), (80, 58, 40)),
                  (int(s * .2), int(s * .2), int(s * .8), int(s * .9), (120, 60, 40)), (int(s * .3), 0, int(s * .7), int(s * .3), (196, 112, 40))], bx, by, None, None)
        elif k == 'hay':
            for i in range(3):
                draw([(0, 0, int(s * .9), int(s * .7), (176, 150, 84)), (0, 0, int(s * .9), max(1, int(s * .2)), (204, 180, 108))],
                     bx - 1 + i * 1.1, by - (i % 2) * .5, None, None)
        elif k == 'plough':
            draw([(0, 0, int(s * 1.8), max(2, int(s * .4)), (60, 56, 60)), (int(s * 1.2), 0, int(s * 1.2) + u, int(s * .9), (80, 60, 40))], bx, by, None, None)

    def flat(self, k, bx, by, bw, bd, sd):
        """things laid on the ground: plots, the green, gardens, orchards, the maze, graves, the quarry, fences, cars, boats, the dam"""
        w = self.w
        img = np.asarray(self.im).astype(np.float32)
        X, Y = w.X, w.Y
        rect = (X > bx - bw / 2) & (X < bx + bw / 2) & (Y > by - bd) & (Y < by)
        rng = np.random.RandomState(sd)
        if k == 'plot':
            rows = (np.floor(Y * 3) % 2 == 0)
            img[rect, :3] = np.where(rows[rect][:, None], (86, 54, 34), (106, 70, 44))
            for j in range(int(bd)):
                for i in range(int(bw) // 2):
                    if rng.rand() < .5:
                        tx, ty = bx - bw / 2 + 1 + i * 2, by - bd + j + .6
                        m = ((X - tx) ** 2 + (Y - ty) ** 2) < .16
                        img[m, :3] = (70, 112, 44) if rng.rand() < .7 else (196, 110, 30)
        elif k == 'yard':
            e = ((X - bx) / (bw / 2)) ** 2 + ((Y - (by - bd / 2)) / (bd / 2)) ** 2 + (wnoise(X, Y, 2, 75) - .5) * .4 < 1
            img[e, :3] = np.where((wnoise(X, Y, 3, 76) > .55)[e][:, None], (124, 96, 64), (112, 86, 58))
        elif k == 'beds':
            m = (np.abs(X - bx) < bw / 2) & (Y > by - .7) & (Y < by)
            img[m, :3] = (82, 58, 40)
            fl = m & (hash2((X * 5).astype(np.int64), (Y * 5).astype(np.int64), 77) > .7)
            img[fl, :3] = np.where((hash2((X * 5).astype(np.int64), (Y * 3).astype(np.int64), 78) > .5)[fl][:, None], (196, 176, 150), (150, 96, 150))
        elif k == 'reeds':
            m = (np.abs(X - bx) < bw / 2) & (Y > by - bd) & (Y < by) & (np.floor(X * 6) % 2 == 0) & (hash2((X * 6).astype(np.int64), np.zeros_like(X, dtype=np.int64), 79) > .4)
            img[m, :3] = (90, 98, 52)
        elif k == 'green':
            g = rect & (((X - bx) / (bw / 2)) ** 2 + ((Y - (by - bd / 2)) / (bd / 2)) ** 2 < 1)
            img[g, :3] = img[g, :3] * .9 + np.array((110, 130, 66)) * .1 + 8
        elif k == 'garden':
            edge = rect & ~((X > bx - bw / 2 + .5) & (X < bx + bw / 2 - .5) & (Y > by - bd + .5) & (Y < by - .5))
            img[edge, :3] = (52, 72, 40)
            inner = rect & ~edge
            rows = inner & (np.floor(Y * 2) % 2 == 0)
            img[inner, :3] = (92, 70, 48)
            img[rows, :3] = (70, 92, 46)
            if w.s >= 8:
                gone = inner & (hash2(np.floor(X * 2).astype(np.int64), np.floor(Y * 2).astype(np.int64), 87) > .7)    # gone to seed
                img[gone, :3] = (110, 104, 62)
        elif k == 'square':
            # the town square: worn cobbles inside a kerb, weeds in the joints, a dry fountain in the middle
            cx, cy = bx, by - bd / 2
            se = (np.abs(X - cx) / (bw / 2)) ** 4 + (np.abs(Y - cy) / (bd / 2)) ** 4 + (wnoise(X, Y, 1.5, 88) - .5) * .12
            m = se < 1
            row = np.floor(Y * 2.6)
            off = (row % 2) * .5
            colm = np.floor(X * 2 + off)
            hv = hash2(colm.astype(np.int64), row.astype(np.int64), 89)
            base = np.where((hv > .72)[..., None], np.array((136, 126, 110)), np.where((hv < .25)[..., None], np.array((106, 98, 88)), np.array((122, 114, 100))))
            grass = ((X - cx) / (bw / 2 - 2.4)) ** 2 + ((Y - cy) / (bd / 2 - 1.7)) ** 2 + (wnoise(X, Y, 1.2, 83) - .5) * .15 < 1
            m &= ~grass
            img[m, :3] = base[m]
            img[grass, :3] = img[grass, :3] * .92 + np.array((112, 124, 64)) * .08 + 6
            if w.s >= 8:
                joint = m & ((((X * 2 + off) % 1) < .12) | (((Y * 2.6) % 1) < .16))
                img[joint, :3] = (86, 80, 74)
                weeds = joint & (wnoise(X, Y, 2, 90) > .64)
                img[weeds, :3] = (82, 100, 48)
            kerb = m & ~nd.binary_erosion(m | grass, iterations=max(1, int(w.s * .22)))
            img[kerb, :3] = (78, 72, 68)
        elif k == 'orchardrows':
            self.im = Image.fromarray(img.astype(np.uint8), 'RGBA')
            for j in range(int(bd // 3)):
                for i in range(int(bw // 3)):
                    tx, ty = bx - bw / 2 + 1.5 + i * 3 + (j % 2) * 1.5, by - bd + 2 + j * 3
                    im, (ax, ay) = tree_icon('russet' if (i + j) % 3 == 0 else 'olive', w.s * .7, int(tx * 100 + ty))
                    self.place(im, tx, ty, ax, ay)
            return
        elif k == 'maze':
            # a maze by a randomised depth-first walk on a 2-tile grid: its paths trodden earth between walls of tall corn
            nx_, ny_ = int(bw // 2), int(bd // 2)
            seen = np.zeros((ny_, nx_), bool)
            openE = np.zeros((ny_, nx_), bool)
            openS = np.zeros((ny_, nx_), bool)
            stack_ = [(0, 0)]
            seen[0, 0] = True
            while stack_:
                cxm, cym = stack_[-1]
                nb = [(cxm + dx, cym + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= cxm + dx < nx_ and 0 <= cym + dy < ny_ and not seen[cym + dy, cxm + dx]]
                if not nb:
                    stack_.pop()
                    continue
                nxm, nym = nb[int(rng.rand() * len(nb))]
                if nxm > cxm: openE[cym, cxm] = True
                if nxm < cxm: openE[nym, nxm] = True
                if nym > cym: openS[cym, cxm] = True
                if nym < cym: openS[nym, nxm] = True
                seen[nym, nxm] = True
                stack_.append((nxm, nym))
            lx, ly = X - (bx - bw / 2), Y - (by - bd)
            ci, cj = np.floor(lx / 2).astype(int), np.floor(ly / 2).astype(int)
            fx_, fy_ = lx / 2 - ci, ly / 2 - cj
            inside_ = rect & (ci >= 0) & (ci < nx_) & (cj >= 0) & (cj < ny_)
            ci_, cj_ = np.clip(ci, 0, nx_ - 1), np.clip(cj, 0, ny_ - 1)
            path = inside_ & (((fx_ > .25) & (fx_ < .75) & (fy_ > .25) & (fy_ < .75)) |
                              ((fx_ >= .75) & (fy_ > .25) & (fy_ < .75) & openE[cj_, ci_]) |
                              ((fy_ >= .75) & (fx_ > .25) & (fx_ < .75) & openS[cj_, ci_]))
            img[inside_ & ~path, :3] = (122, 96, 42)
            img[path, :3] = (150, 116, 70)
            ring = rect & (np.abs(np.hypot(X - bx, Y - (by - bd / 2)) - 2.2) < .35)
            img[ring, :3] = (60, 42, 28)
        elif k == 'graves' and w.s >= 8:
            # loose, crooked rows of stones, no two alike: round-topped, crosses, slabs, the odd tall obelisk; some leaning,
            # some mossed; a trodden path up the middle and a low iron rail round it
            path = rect & (np.abs(X - bx + (Y - by) * .1) < .5)
            img[path, :3] = img[path, :3] * .8 + np.array((120, 96, 66)) * .2
            ring = rect & ~((X > bx - bw / 2 + .12) & (X < bx + bw / 2 - .12) & (Y > by - bd + .12) & (Y < by - .12))
            img[ring & ~((np.abs(X - bx) < .6) & (Y > by - .5)), :3] = (36, 34, 40)
            self.im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGBA')
            s = w.s
            for j in range(int(bd // 1.4)):
                for i in range(int(bw // 1.3)):
                    tx = bx - bw / 2 + .7 + i * 1.3 + (rng.rand() - .5) * .4
                    ty = by - bd + 1.1 + j * 1.4 + (rng.rand() - .5) * .25
                    if abs(tx - bx) < .7 or rng.rand() < .12:
                        continue
                    sh = rng.randint(5)
                    gw, gh = max(3, int(s * (.42 + .15 * rng.rand()))), max(4, int(s * (.55 + .35 * rng.rand()) * (1.7 if sh == 4 else 1)))
                    a = np.zeros((gh + 3, gw + 4, 4), np.uint8)
                    col = np.array([(150, 144, 134), (128, 124, 120), (160, 150, 130), (112, 110, 112)][rng.randint(4)])
                    a[2:gh + 2, 2:gw + 2, :3] = col
                    a[2:gh + 2, 2:gw + 2, 3] = 255
                    if sh == 0:        # round top
                        a[2, 2, 3] = a[2, gw + 1, 3] = 0
                    elif sh == 1:      # a cross
                        a[2:gh + 2, 2:gw + 2, 3] = 0
                        a[2:gh + 2, 2 + gw // 3:2 + gw - gw // 3] = tuple(col) + (255,)
                        a[2 + gh // 4:2 + gh // 4 + max(1, gh // 5), 2:gw + 2] = tuple(col) + (255,)
                    elif sh == 4:      # an obelisk
                        for r_ in range(gh // 3):
                            a[2 + r_, 2:2 + gw, 3] = 0
                            ww = max(1, int(gw * r_ / max(1, gh // 3)))
                            a[2 + r_, 2 + gw // 2 - ww // 2:2 + gw // 2 + (ww + 1) // 2] = tuple(col) + (255,)
                    a[2:gh + 2, gw - max(0, gw // 3) + 2:gw + 2, :3] = (a[2:gh + 2, gw - max(0, gw // 3) + 2:gw + 2, :3] * .72).astype(np.uint8)
                    if rng.rand() < .35:
                        a[2:2 + max(1, gh // 3), 2:gw + 2, :3] = (a[2:2 + max(1, gh // 3), 2:gw + 2, :3] * .5 + np.array((70, 92, 42)) * .5).astype(np.uint8)
                    m = a[..., 3] > 0
                    ed = m & ~nd.binary_erosion(m, border_value=0)
                    a[ed, :3] = OUT
                    im = Image.fromarray(a, 'RGBA')
                    if rng.rand() < .3:
                        im = im.rotate((rng.rand() - .5) * 24, resample=Image.NEAREST, expand=True)
                    self.place(im, tx, ty, im.width / 2, im.height - 2)
            return
        elif k == 'graves':
            for j in range(int(bd // 1.5)):
                for i in range(int(bw // 1.4)):
                    tx, ty = bx - bw / 2 + .7 + i * 1.4 + rng.rand() * .2, by - bd + .8 + j * 1.5
                    m = (np.abs(X - tx) < .3) & (Y > ty - .55) & (Y < ty)
                    img[m, :3] = (150, 144, 136)
                    img[m & (X > tx + .1), :3] = (104, 98, 94)
                    img[(np.abs(X - tx) < .32) & (np.abs(Y - ty) < .07), :3] = OUT
        elif k == 'quarry':
            rr = np.hypot((X - bx) / (bw / 2), (Y - (by - bd / 2)) / (bd / 2)) + (wnoise(X, Y, 3, 74) - .5) * .35
            q = rr < 1
            band = np.floor(rr * 4)
            shade = np.where(band % 2 == 0, 0, 1)
            cols = np.array([(138, 126, 110), (112, 102, 90), (96, 88, 78), (80, 72, 66)], np.float32)
            img[q, :3] = cols[np.clip((band[q] + shade[q]).astype(int), 0, 3)]
            # the lip of each terrace lit, its face shaded
            lip = q & (np.abs(rr * 4 - np.round(rr * 4)) < .08)
            img[lip, :3] = (164, 150, 128)
            pond = rr < .22
            img[pond, :3] = WATER[1]
        elif k in ('ironfence', 'fence'):
            if k == 'fence':
                e = (np.abs(Y - by) < .12) & (np.abs(X - bx) < bw / 2)
                img[e, :3] = (70, 50, 34)
                posts = e & (np.floor(X) % 2 == 0)
                img[posts | ((np.abs(Y - by + .15) < .2) & (np.abs(X - bx) < bw / 2) & (np.abs(X % 2) < .12)), :3] = (52, 36, 24)
            else:
                ex = rect & ~((X > bx - bw / 2 + .2) & (X < bx + bw / 2 - .2) & (Y > by - bd + .2) & (Y < by - .2))
                img[ex & ~((np.abs(X - bx) < 1.2) & (Y > by - .4)), :3] = (36, 34, 40)
        elif k == 'cars':
            for i in range(9):
                tx, ty = bx - bw / 2 + 1 + rng.rand() * (bw - 2), by - bd + 1 + rng.rand() * (bd - 2)
                col = [(120, 40, 30), (60, 80, 100), (110, 100, 70), (80, 80, 80)][i % 4]
                m = (np.abs(X - tx) < .9) & (np.abs(Y - ty) < .5)
                img[m, :3] = col
                img[m & (Y < ty - .2), :3] = (40, 44, 52)
        elif k == 'boats':
            for i in range(3):
                tx, ty = bx - bw / 2 + 1 + i * 2, by - .5 - (i % 2) * .6
                m = ((X - tx) / 1.0) ** 2 + ((Y - ty) / .38) ** 2 < 1
                img[m, :3] = (96, 66, 42)
                img[m & (Y < ty - .1), :3] = (60, 40, 28)
        elif k == 'dam':
            # the dam: a lit walkway with a rail along its top, the stained downstream face under it, the spillway's white water
            m = (np.abs(X - bx) < bw / 2) & (Y > by - 1.2) & (Y < by + 1.8)
            top = m & (Y < by - .3)
            face = m & ~top
            img[top, :3] = (150, 146, 138)
            img[top & (Y < by - 1.0), :3] = (96, 92, 88)
            img[face, :3] = np.where((np.floor(X * 1.5) % 2 == 0)[face][:, None], (104, 100, 94), (96, 92, 88))
            stain = face & (wnoise(X, Y, 1.2, 84) > .6)
            img[stain, :3] = (76, 80, 70)
            img[face & (Y > by + 1.55), :3] = (52, 50, 50)
            img[(np.abs(Y - (by - .3)) < max(.05, .6 / w.s)) & m, :3] = (60, 58, 58)
            sl = m & (np.abs(X - bx) < 1.4) & (Y > by - .3)
            img[sl, :3] = np.where((hash2((X * w.s / 1.5).astype(np.int64), np.zeros(X.shape, np.int64), 85) > .45)[sl][:, None], (196, 214, 210), (150, 180, 180))
        elif k == 'dock':
            m = (np.abs(X - bx) < .5) & (Y > by - bd) & (Y < by + .4)
            img[m, :3] = (118, 86, 56)
        elif k == 'dolls':
            for i in range(7):
                tx, ty = bx - bw / 2 + rng.rand() * bw, by - bd + rng.rand() * bd
                m = (np.abs(X - tx) < .18) & (Y > ty - .4) & (Y < ty)
                img[m, :3] = (214, 196, 176)
        self.im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGBA')


def render(scale, box=(0, 0, Wd.W, Wd.H), trees=True):
    w = World(scale, box)
    w.fields()
    w.ground()
    w.fields_paint()
    w.cliffs()
    w.paint_water()
    w.paint_roads()
    p = Painter(w)
    p.foundations()
    p.buildings()
    p.town_fill()
    p.lamps_fences()
    p.tufts()
    p.decor()
    if trees:
        p.trees()
    p.flush()
    return p.im, w


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    im, w = render(4)
    im.convert('RGB').save(os.path.join(out, 'world_overview.png'))
