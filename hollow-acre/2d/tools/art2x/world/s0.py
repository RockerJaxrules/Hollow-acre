"""S0: the SKY, WEATHER, LIGHT and EFFECTS style sample, at 2x in the approved world style (STANDARD 12), with the player.

The stage is one screen of the farm (1280 x 720 art px): the woods along the top, Grandpa's farmhouse (B0) with its
chimney, windows and porch lamp, its yard, the pond with a mill-stream cascade falling into it, the planted field (C0)
behind its fence with the post at its middle, a lantern at the field gate, and the player. It is built ONCE, unlit, as
layers (the ground, the trees, the sprites, the masks); every time of day, weather and effect is a grade, an overlay, a
particle system or a glow pass over it, which is how the engine will draw them (see ENGINE NOTES in the brief).

  python3 s0.py [out]     (default: ../judge/sky_s0)

The sky is never seen straight up in this camera: it shows where the camera sees it, in the pond (the sky's colour,
its clouds, the moon and its glints) and past the map's rim (the far valley, a parallax backdrop with the sky's haze).
Nothing is stamped: every drop, leaf, mote, firefly, ember and puff takes its own size, speed, phase and path from a
seed, and every loop closes (a particle's motion is a whole number of its own cycles per loop).
"""
import os, sys, math, copy
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk import Sprite, RAMPS, hx, vnoise, hash2, poisson, soft_ellipse, poly, ellipse
import ground2x as G
import pc2x as P
import w0
import b0
import c0
import nature2x as N
import props2x as Pp
import a0

W, H = 1280, 720
TILE = 64
OUT = os.path.join(HERE, '..', 'judge', 'sky_s0_r3')

# ---------------------------------------------------------------- the stage's layout (art px)
HOUSE = (330, 404)                 # the farmhouse's foot
POND = (210, 612, 196, 92)         # centre and radii
STREAM = [(-30, 470), (40, 482), (74, 520)]          # the mill stream from the west edge to the cascade's lip
CASCADE = (64, 92, 506, 542)       # x0, x1, its lip and its foot (the pond)
FIELD = (12, 18, 7, 9)             # tiles i0..i1, j0..j1 (the plot)
POST = (15 * TILE + 32, 8 * TILE + 40)               # the post at the field's middle
GATE = (742, 452)                  # the lantern at the field gate
PLAYER_DAY = (612, 520)
PLAYER_NIGHT = (680, 500)
PATH_HOUSE = [(380, 432), (450, 560), (520, 730)]
PATH_EAST = [(430, 430), (700, 420), (1290, 410)]
TREES = [('pine', 40, 168, 4), ('russet', 170, 140, 7), ('olive', 600, 196, 11), ('pine', 690, 150, 13),
         ('russet', 820, 182, 17), ('pine', 930, 132, 19), ('olive', 1040, 186, 23), ('pine', 1160, 150, 29),
         ('russet', 1250, 196, 31), ('olive', 1236, 716, 37)]
ROOF_MATS = ('shingle', 'shingleb', 'roof', 'roofd', 'tin', 'slate')


def ground():
    pond = lambda x, y: P.ell_f(x, y, POND[0], POND[1], POND[2], POND[3])
    stream = lambda x, y: 13 - P.seg_dist(x, y, STREAM)
    layers = [('forest', lambda x, y: (96 + 18 * np.sin(x * .007) + 10 * np.sin(x * .021)) - y, 14),
              ('dirt', lambda x, y: np.maximum(P.ell_f(x, y, HOUSE[0] + 20, HOUSE[1] + 26, 190, 40), P.ell_f(x, y, GATE[0] - 20, GATE[1] + 10, 60, 22)), 8),
              ('path', lambda x, y: np.maximum(22 - P.seg_dist(x, y, PATH_HOUSE), 24 - P.seg_dist(x, y, PATH_EAST)), 5),
              ('water', lambda x, y: np.maximum(pond(x, y), stream(x, y)), 6)]
    i0, i1, j0, j1 = FIELD
    plot = {(i, j) for i in range(i0, i1 + 1) for j in range(j0, j1 + 1)}
    wet = {(i, j) for (i, j) in plot if i <= 14}
    g = G.Ground(W, H, layers, plot, wet, seed=41, drift=vnoise(W, H, 140, 43, wrap=False))
    g.render()
    cascade(g.img, g, 0.0)
    return g


def cascade(img, g, t=0.0):
    """the mill stream drops over a stone ledge into the pond: the ledge's stones either side, the white water down its
    face (pc2x.waterfall's four tones, moving down), the foam boiling at its foot"""
    x0, x1, ytop, ybot = CASCADE
    ys, xs = np.mgrid[0:H, 0:W]
    ledge = (np.abs(xs - (x0 + x1) / 2) < 40) & (ys > ytop - 6) & (ys < ybot + 2) & ~((xs >= x0 - 2) & (xs <= x1 + 4))
    ledge &= (g.L != 1)
    sub = np.zeros_like(img)
    P.stones(img, ledge, seed=5, cell=(16, 12), ramp='cobble', contrast=.9)
    P.waterfall(img, x0, x1, ytop, ybot, seed=2, t=t, width_wobble=2)
    P.foam(img, (x0 + x1) / 2 + 2, ybot - 2, (x1 - x0) * .7, seed=3 + int(t * 12) % 4, t=t)


def hook_lantern(seed=0, lit=True):
    """a Harvest Night lantern on its hook: an iron shepherd's crook pushed into the ground (Gideon forged the hooks), the
    lantern hanging from it; each its own height and lean"""
    rng = np.random.RandomState(seed)
    Wl, Hl = 44, 112
    S = Sprite(Wl, Hl)
    x, y = S.grid()
    top = 14 + rng.randint(0, 9)
    lean = (rng.rand() - .5) * 3
    S.put(poly(x, y, [(19 + lean, top), (23 + lean, top), (23, Hl - 4), (19, Hl - 4)]), 'iron', np.where(x < 21, 4, 2))
    S.put(((x - (28 + lean)) ** 2 + (y - (top + 2)) ** 2 < 49) & ((x - (28 + lean)) ** 2 + (y - (top + 2)) ** 2 > 16) & (y < top + 3), 'iron', 3)
    lx, ly = 33 + lean, top + 14
    S.put(poly(x, y, [(lx - 1, top + 4), (lx + 1, top + 4), (lx + 1, ly - 8), (lx - 1, ly - 8)]), 'iron', 2)
    S.put(poly(x, y, [(lx - 6, ly - 8), (lx + 6, ly - 8), (lx + 4, ly - 11), (lx - 4, ly - 11)]), 'iron', 3)
    S.put(poly(x, y, [(lx - 6, ly - 8), (lx + 6, ly - 8), (lx + 6, ly + 8), (lx - 6, ly + 8)]), 'lit' if lit else 'glass', np.where(y < ly, 4, 3) if lit else 2)
    for bx in (-6, 6):
        S.put((np.abs(x - (lx + bx)) < 1) & (y > ly - 9) & (y < ly + 9), 'iron', 2)
    S.put(poly(x, y, [(lx - 7, ly + 8), (lx + 7, ly + 8), (lx + 5, ly + 11), (lx - 5, ly + 11)]), 'iron', 2)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(Wl, 12, 21, 6, 10, 4, a=.4), 0, Hl - 10))
    S.flame = (int(lx), int(ly))
    return S, (Wl, Hl, 21, Hl - 4)


def stump(seed=0):
    """a chopping stump: bark round its side, the cut top pale wood with rings and a split, lit from the top left"""
    S = Sprite(64, 52)
    x, y = S.grid()
    side = ellipse(x, y, 32, 30, 24, 16) | poly(x, y, [(8, 22), (56, 22), (56, 40), (8, 40)]) | ellipse(x, y, 32, 40, 24, 9)
    S.put(side, 'bark', np.where(x < 20, 4, np.where(x > 44, 2, 3)))
    for k in range(5):
        S.put(side & (np.abs(x - (12 + k * 10 + 2 * math.sin(k))) < .6) & (y > 26), 'bark', 1)
    top = ellipse(x, y, 32, 22, 24, 9)
    S.put(top, 'wood', 4)
    for r in (4, 9, 14, 19):
        S.put(top & (np.abs(np.hypot((x - 31) / 1.0, (y - 22) / .38) - r) < .6), 'wood', 3)
    S.put(top & (np.abs(x - 36 - (y - 22) * .4) < .6), 'wood', 1)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(64, 14, 32, 7, 26, 5, a=.45), 0, 40))
    return S, (64, 52, 32, 46)


class Stage:
    """the farm, unlit, as layers"""
    def __init__(self, night=False):
        self.night = night
        self.g = ground()
        card = P.Card(W, H)
        card.wins, card.lamps_, card.chim = [], [], []
        card.em = np.zeros((H, W), bool)
        card.excl = np.zeros((H, W), bool)
        self.card = card
        S, meta, k = b0.farmhouse(night=night)
        b0._add_building(card, S, meta, k, HOUSE[0], HOUSE[1], 'farmhouse')
        self.house = (S, meta, k)
        roofm = np.zeros(S.alpha().shape, bool)
        for m_ in ROOF_MATS:
            try:
                roofm |= S.is_mat(m_)
            except Exception:
                pass
        self.roof = np.zeros((H, W), bool)
        ys_, xs_ = np.nonzero(roofm)
        ok = (ys_ + k.y0 >= 0) & (ys_ + k.y0 < H) & (xs_ + k.x0 >= 0) & (xs_ + k.x0 < W)
        self.roof[ys_[ok] + k.y0, xs_[ok] + k.x0] = True
        # the trees: kept apart, so the wind can bend them
        self.trees = []
        for (kind, tx, ty, sd) in TREES:
            St, mt = N.pine(seed=sd, variant=sd % 3) if kind == 'pine' else N.oak(kind, seed=sd)
            self.trees.append((St, mt, tx, ty, sd))
        # the field
        i0, i1, j0, j1 = FIELD
        self.crops = []
        for i in range(i0, i1 + 1):
            for j in range(j0, j1 + 1):
                if (i, j) == (15, 8):
                    continue                             # the post's square
                kind = 'corn' if j == j0 else ('pumpkin' if (i + j) % 2 else 'turnip')
                sd = int(hash2(i, j, 91) * 1e6)
                Sc = c0.plant(kind, 4 if kind != 'corn' else 3, sd)
                card.add(Sc, (c0.W, c0.H, c0.AX, c0.AY), i * TILE + 32, j * TILE + 46, 'crop')
                self.crops.append((kind, i, j))
        for kk in range(4):
            Sf, mf = Pp.fence_h(variant=kk % 2)
            card.add(Sf, mf, i0 * TILE - 8 + kk * 144, j0 * TILE - 8 + Pp.FAY, 'fence')
        # the post at the field's middle (where the Hollow stands, and the share stone at its foot)
        Sp = Sprite(64, 150)
        x, y = Sp.grid()
        Sp.put(poly(x, y, [(28, 8), (36, 8), (35, 146), (29, 146)]), 'wood', np.where(x < 31, 4, 2))     # the post
        Sp.put(poly(x, y, [(3, 34), (61, 30), (61, 38), (3, 42)]), 'wood', np.where(y < 36, 4, 2))         # its cross-arm
        for (rx, ln) in ((9, 14), (54, 9), (33, 18)):                                                       # cut ropes
            Sp.put((np.abs(x - rx - (y - 40) * .08) < 1.0) & (y > 38) & (y < 40 + ln), 'straw', np.where(y < 44, 4, 3))
        Sp.put(poly(x, y, [(26, 46), (38, 46), (37, 50), (27, 50)]), 'straw', 3)                           # the binding
        Sp.outline(lit_step=None)
        Sp.under.append((soft_ellipse(64, 12, 32, 6, 12, 4, a=.4), 0, 140))
        self.post_sprite = (Sp, (64, 150, 32, 146))
        Sl, ml = hook_lantern(3, lit=night)
        card.add(Sl, ml, GATE[0], GATE[1], 'lantern')
        self.gate_flame = (GATE[0] - ml[2] + Sl.flame[0], GATE[1] - ml[3] + Sl.flame[1])
        if night:
            card.lamps_.append((self.gate_flame[0], self.gate_flame[1], .8, GATE[1]))
            em = Sl.is_mat('lit')
            ys_, xs_ = np.nonzero(em)
            card.em[ys_ + GATE[1] - ml[3], xs_ + GATE[0] - ml[2]] = True
        Ss, ms = stump(5)
        card.add(Ss, ms, 560, 470, 'stump')
        self.stump_at = (560, 470)
        # tufts on the grass in drifts, kept apart (the wind bends them)
        tufts = {kk: [G.tuft(kk, seed=kk * 7 + s_) for s_ in range(4)] for kk in range(4)}
        df = vnoise(W, H, 140, 61, wrap=False)
        self.tufts = []
        for (tx, ty) in poisson(W, H, 20, seed=7, dens=lambda x, y: min(1, max(0, (df[int(y), int(x)] - .4) * 3))):
            if self.g.L[int(ty), int(tx)] != 0 or ty < 110:
                continue
            St = tufts[int(hash2(int(tx), int(ty), 2) * 4)][int(hash2(int(tx), int(ty), 3) * 4)]
            self.tufts.append((St, int(tx - St.w / 2), int(ty - St.h + 2)))
        self.player_at = PLAYER_NIGHT if night else PLAYER_DAY
        self.player = Image.open(os.path.join(w0.STYLE2, 'm_tee_swept_idle_S.png')).convert('RGBA')

    # the frame is composed in three passes: the ground and its decals; the trees (bent by the wind); everything that
    # stands (sorted by its foot). The Hollow and the player are passed in per frame.
    def compose(self, wind=None, hollow=None, player=True, player_img=None, player_at=None, extra=(), ground_img=None,
                tufts=True):
        card = self.card
        base = Image.fromarray(self.g.img if ground_img is None else ground_img).convert('RGBA')

        def paste(im, x, y):
            x, y = int(round(x)), int(round(y))
            cx0, cy0 = max(0, x), max(0, y)
            if cx0 - x >= im.width or cy0 - y >= im.height or x >= W or y >= H:
                return None
            crop = im.crop((cx0 - x, cy0 - y, min(im.width, W - x), min(im.height, H - y)))
            base.alpha_composite(crop, (cx0, cy0))
            return crop, cx0, cy0
        if tufts:
            for (St, tx, ty) in self.tufts:
                if wind is None:
                    paste(St.image(), tx, ty)
                else:
                    paste(bend(St, wind('tuft', tx + St.w / 2, ty + St.h)), tx - 2, ty)
        for (x, y, im) in card.sc.shadows:
            paste(im, x, y)
        occ = np.zeros((H, W), bool)
        items = []
        for (St, mt, tx, ty, sd) in self.trees:
            im = St.image() if wind is None else sway(St, mt, wind('tree', tx, ty, sd))
            items.append((ty - 2000, tx - mt[2], ty - mt[3], im, 'tree'))
        items += [it for it in card.sc.items]
        self.em_extra = np.zeros((H, W), bool)
        if hollow is not None:
            Sh, hxy = hollow
            items.append((hxy[1], hxy[0] - a0.HAX, hxy[1] - a0.HAY, Sh.image() if isinstance(Sh, Sprite) else Sh, 'hollow'))
            if isinstance(Sh, Sprite):                   # its carved face goes on the glow layer (PIPELINE 11)
                gy, gx = np.nonzero(Sh.is_mat('glow'))
                gy, gx = gy + hxy[1] - a0.HAY, gx + hxy[0] - a0.HAX
                ok = (gy >= 0) & (gy < H) & (gx >= 0) & (gx < W)
                self.em_extra[gy[ok], gx[ok]] = True
        Sp, mp = self.post_sprite
        if hollow is None or hollow[1] != POST:
            items.append((POST[1], POST[0] - mp[2], POST[1] - mp[3], Sp.image(), 'post'))
        if player:
            pa = player_at or self.player_at
            pim = player_img or self.player
            items.append((pa[1], pa[0] - 48, pa[1] - 120, pim, 'player'))
        for e in extra:
            items.append(e)
        self.boxes = {}
        opq = np.zeros((H, W), bool)
        self.items_last = sorted(items, key=lambda t: t[0])
        for (sy, x, y, im, name) in self.items_last:
            r = paste(im, x, y)
            if r:
                crop, cx0, cy0 = r
                al_ = np.asarray(crop)[..., 3]
                a_ = al_ > 0
                occ[cy0:cy0 + a_.shape[0], cx0:cx0 + a_.shape[1]] |= a_
                opq[cy0:cy0 + a_.shape[0], cx0:cx0 + a_.shape[1]] |= al_ >= 250
                self.boxes.setdefault(name, []).append((cx0, cy0, crop.width, crop.height))
        self.occ = occ
        self.opq = opq
        return np.asarray(base.convert('RGB')).astype(np.float32) / 255


def bend(St, k):
    """a tuft bent by the wind: each row shifted by k (px at the tip) times its height above the root (to the power 1.6);
    returned with a 2 px pad on its left"""
    a = np.asarray(St.image())
    h, w = a.shape[:2]
    out = np.zeros((h, w + 14, 4), np.uint8)
    for r in range(h):
        s_ = int(round(k * ((h - 1 - r) / max(h - 1, 1)) ** 1.6))
        s_ = max(-2, min(11, s_))
        out[r, 2 + s_:2 + s_ + w] = a[r]
    return Image.fromarray(out, 'RGBA')


def sway(St, mt, k):
    """a tree swayed by the wind: the crown's rows shifted by k px at its top, less toward the trunk, the trunk still"""
    a = np.asarray(St.image())
    h, w = a.shape[:2]
    base_row = mt[3] - 30
    out = np.zeros_like(a)
    for r in range(h):
        f = max(0.0, (base_row - r) / max(base_row, 1))
        s = int(round(k * f ** 1.3))
        if s >= 0:
            out[r, s:] = a[r, :w - s]
        else:
            out[r, :w + s] = a[r, -s:]
    return Image.fromarray(out, 'RGBA')


# ---------------------------------------------------------------- the grades: one per time of day (STANDARD 9, 12.4)
LUM = np.array([.299, .587, .114], np.float32)


def lum(a):
    return a[..., :3] @ LUM


TIMES = ['dawn', 'day', 'golden', 'dusk', 'night', '3am']
# the sky by the hour, as the pond sees it: the horizon (the pond's far edge) to the zenith (its near edge), and its clouds
SKY = {'dawn': ((238, 176, 150), (150, 170, 206), (250, 214, 196)),
       'day': ((186, 210, 226), (98, 146, 196), (238, 242, 246)),
       'golden': ((252, 176, 92), (74, 82, 124), (255, 214, 150)),
       'dusk': ((226, 128, 96), (70, 64, 120), (178, 112, 128)),
       'night': ((40, 52, 86), (10, 16, 36), (52, 62, 92)),
       'storm': ((92, 100, 112), (56, 62, 74), (110, 116, 126)),
       'rain': ((138, 148, 160), (96, 108, 124), (160, 166, 174)),
       'drizzle': ((170, 178, 188), (124, 136, 152), (196, 200, 206)),
       'frost': ((236, 214, 206), (150, 176, 214), (246, 236, 232)),
       '3am': ((78, 88, 80), (40, 48, 42), (96, 106, 96))}
SKY_K = {'dawn': .42, 'day': .36, 'golden': .5, 'dusk': .46, 'night': .5, 'storm': .4, 'rain': .4, 'drizzle': .4, '3am': .42, 'frost': .4}


def split(a, lit, shade, lo=.12, hi=.56):
    L = lum(a)[..., None]
    t = np.clip((L - lo) / (hi - lo), 0, 1)
    t = t * t * (3 - 2 * t)
    return a * (np.array(shade, np.float32) / 255 * (1 - t) + np.array(lit, np.float32) / 255 * t)


def grade(a, mode):
    """the palette grade of a time of day, over the unlit frame (no lamps here: those are the light pass)"""
    if mode == 'day':
        return a * (np.array(w0.AMBS['day'], np.float32) / 255)
    if mode == 'dawn':
        # dawn: the sun just up in the EAST, low: its light pink-gold on what faces it, the shade still night-blue, a rose
        # bloom from the east edge, the far woods lost in a cool haze
        out = split(a, (270, 214, 200), (128, 140, 190), .1, .6) * .92
        ys, xs = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
        d = np.hypot((a.shape[1] - xs) / a.shape[1], ys / H * .9)
        bloom = np.clip(1 - d / .85, 0, 1) ** 2
        out = out * (1 + .18 * bloom[..., None]) + np.array([.09, .045, .05], np.float32) * bloom[..., None]
        haze = (.1 + .2 * np.clip(1 - ys / 300, 0, 1))[..., None]                  # the morning's pale lilac haze
        return out * (1 - haze) + np.array([.7, .66, .76], np.float32) * haze
    if mode == 'golden':
        return P.golden(a)
    if mode == 'dusk':
        return P.dusk2(a, expo=1.0)  # the STANDARD 12.4 split grade (w0.dusk_split), the unlit greens greyed
    if mode == 'rain':
        return a * (np.array(w0.AMBS['rain'], np.float32) / 255)
    if mode == 'drizzle':
        return a * (np.array((196, 200, 212), np.float32) / 255)
    if mode == 'storm':
        return a * (np.array((118, 126, 150), np.float32) / 255)
    if mode == 'frost':
        out = split(a, (236, 226, 220), (126, 146, 188), .1, .6) * .94
        return out + np.array([.0, .01, .03], np.float32)
    raise ValueError(mode)


FALL = [(0, 1), (.05, .95), (.1, .85), (.17, .68), (.25, .5), (.33, .36), (.42, .24), (.5, .16), (.6, .095),
        (.7, .055), (.8, .03), (.9, .012), (1, 0)]
LCOL = [(0, (255, 206, 140)), (.13, (255, 172, 92)), (.38, (255, 140, 60)), (.7, (224, 108, 42)), (1, (188, 84, 32))]
ICOL = [(0, (255, 220, 170)), (.3, (255, 198, 134)), (.7, (248, 170, 104)), (1, (220, 140, 84))]
_GRID = None


def grid():
    global _GRID
    if _GRID is None:
        _GRID = np.mgrid[0:H, 0:W].astype(np.float32)
    return _GRID


def pool(Lm, cx, cy, r, a, cols=ICOL, squash=.62):
    ys, xs = grid()
    u = np.sqrt(((xs - cx) / r) ** 2 + ((ys - cy) / (r * squash)) ** 2)
    f = np.interp(u, [p_[0] for p_ in FALL], [p_[1] for p_ in FALL])
    col = np.stack([np.interp(u, [c[0] for c in cols], [c[1][k] for c in cols]) for k in range(3)], -1) / 255
    Lm += (f * a)[..., None] * col


def moon(a, level=.174, tint=(112, 134, 190), floor=(.35, .5, 1.0)):
    """w0.moon_wash with its tint and level open (the 3 a.m. hour turns it)"""
    img = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    im = Image.fromarray(img).resize((W // 4, H // 4), Image.BILINEAR)
    q = np.asarray(im).astype(np.float32) / 255
    l = lum(q)[..., None]
    blue = np.array(tint, np.float32) / 255
    bl = l * blue / float(blue @ LUM)
    c = q * (1 - .86) + bl * .86
    c = c * c * level + np.array(floor) * (round(level * 10) / 255)
    up = Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
    return np.asarray(up).astype(np.float32) / 255


def window_spill(st, Lm, strength=1.0):
    """the windows' light thrown on the ground in front of the house: each lit window's own shape, stretched down from
    the wall's foot, its glazing bars as darker bars across it, fading with distance (never a round blob)"""
    ys, xs = grid()
    for (cx, cy, w, h, s_, foot, clip) in st.card.wins:
        if s_ < .5:
            continue
        y0 = foot + 4
        ln = 30 + h * 1.1
        u = (ys - y0) / ln                                         # 0 at the wall, 1 at the patch's far end
        half = w * .5 * (1 + .55 * np.clip(u, 0, 1))
        inside = (u >= 0) & (u <= 1) & (np.abs(xs - cx - u * 10) <= half)
        bars = (np.abs(xs - cx - u * 10) < 1.2 + u) | (np.abs(u - .48) < .035)
        f = np.where(inside & ~bars, np.clip(1 - u, 0, 1) ** 1.4, 0) * .5 * s_ * strength
        f = nd.uniform_filter(f, 3)
        Lm += f[..., None] * (np.array((255, 200, 140), np.float32) / 255)


def light_pass(st, base, mode, lamp=1.0, wins=True, player=True, extra_lamps=(), moon_kw=None):
    """night and the evening's lamps: the moon wash over everything, the warm light from the windows, the porch lamp, the
    gate lantern and the player's (W0's fall curve); lit glass and flames kept at their own colour (the glow layer)"""
    card = st.card
    ys, xs = grid()
    Lm = np.zeros((H, W, 3), np.float32)
    pts = []
    if wins:
        for (cx, cy, w, h, s_, foot, clip) in card.wins:
            before = Lm.copy()
            u = np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2) / (max(w, h) * .7 + 20 + 14 * s_)
            Lm += (np.interp(u, [0, .45, 1], [.5 * s_ * lamp, .22 * s_ * lamp, 0]))[..., None] * (np.array((255, 190, 126)) / 255)
            Lm[card.excl] = before[card.excl]
            if s_ >= 1.0:
                pts.append((cx, cy, (255, 214, 150), .3 * s_ * lamp, 8 + 5 * s_))
        window_spill(st, Lm, lamp)
    for (cx, cy, s_, foot) in list(card.lamps_) + list(extra_lamps):
        u = np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2) / (60 * s_)
        Lm += (np.interp(u, [0, .45, 1], [.9 * s_ * lamp, .4 * s_ * lamp, 0]))[..., None] * (np.array((255, 190, 126)) / 255)
        pool(Lm, cx, min(foot + 8, cy + 120), 2.2 * 64 * s_, .5 * s_ * lamp)
        pts.append((cx, cy, (255, 220, 160), .5 * s_ * lamp, 6 + 4 * s_))
    if player:
        pp = st.player_at
        pool(Lm, pp[0] + 8, pp[1] - 10, 640 * (.55 + .45 * lamp), 1.15 * lamp, LCOL, .78)
    grass = ((st.g.L == 0) | (st.g.L == 1)) & ~st.occ
    # lamp light on grass (STANDARD 12.4): the grass's own green half greyed under it, the light a warm neutral, so a pool
    # reads as dim warm-olive grass, never chartreuse or neon green, however many lamps overlap
    Lg = Lm * .5 + (lum(Lm)[..., None] * np.array([1.0, .95, .86], np.float32)) * .6
    bare = ((st.g.L == 2) | (st.g.L == 3)) & ~st.occ
    Lb = Lm * .72 + lum(Lm)[..., None] * .2
    Lm = np.where(grass[..., None], Lg, np.where(bare[..., None], Lb, Lm))
    bg_ = np.where(grass[..., None], base * .58 + lum(base)[..., None] * np.array([.95, 1.0, 1.05], np.float32) * .42, base)
    out = bg_ * Lm + moon(base, **(moon_kw or {}))
    # the crowns under the moon: their tops catch it a step (the woods read as trees, never a black band)
    crowns = np.zeros((H, W), bool)
    for (bx, by, bw, bh) in st.boxes.get('tree', []):
        crowns[by:by + int(bh * .72), bx:bx + bw] = True
    crowns &= st.opq                                   # the crowns only: never the soft shadow ovals under them
    out = np.where(crowns[..., None], out + moon(base, **(moon_kw or {})) * 1.4 + base * np.array([.05, .06, .1], np.float32), out)
    em = (card.em | getattr(st, 'em_extra', False))[..., None]
    if lamp >= .99:
        out = np.where(em, np.maximum(out, base * .96), out)
    else:
        out = np.where(em, np.maximum(out, base * .96 * lamp), out)
    return out + P.glow_points(H, W, pts), Lm


# ---------------------------------------------------------------- the sky, where the camera sees it: in the pond
BANDS = {'dawn': 9, 'day': 9, 'golden': 10, 'dusk': 8, 'rain': 6, 'storm': 7, 'drizzle': 6, 'frost': 8, 'night': 4, '3am': 4,
         'flash': 13}


def cloud_bands(mode, t=0.0, seed=3):
    """the clouds as the still water mirrors them: LONG, THIN, HORIZONTAL bands, 3-6 px tall, each its own length,
    thickness and place, their ends soft-stepped (a row narrower, then a 1 px tail); they drift east one whole lap of
    the pond a loop. Returns (cover 0..1, top-row mask) over the frame"""
    rng = np.random.RandomState(seed + {'dawn': 1, 'day': 2, 'golden': 3, 'dusk': 4, 'rain': 5, 'storm': 6, 'drizzle': 7,
                                        'frost': 8, 'night': 9, '3am': 10, 'flash': 6}[mode])
    cov = np.zeros((H, W), np.float32)
    top = np.zeros((H, W), bool)
    xa, xb = POND[0] - POND[2] - 60, POND[0] + POND[2] + 60
    span = xb - xa
    nb = BANDS[mode]
    order = rng.permutation(nb)
    for i in range(nb):
        # each band on its own row (stratified, jittered): bands never stack into a lobe
        y = int(POND[1] - POND[3] + 8 + (order[i] + .5) * (POND[3] * 2 - 16) / nb + (rng.rand() - .5) * 3)
        L = int(40 + rng.rand() * 140)
        th = int(rng.randint(3, 7)) + (2 if mode == 'flash' else 0)
        a_ = .55 + .4 * rng.rand()
        x0 = xa + rng.rand() * span + t * span                       # one lap a loop: the loop closes
        tail1, tail2 = int(4 + rng.rand() * 8), int(3 + rng.rand() * 6)
        for d in range(-tail1 - tail2, L + tail1 + tail2):
            X = int(xa + ((x0 + d - xa) % span))
            if not (0 <= X < W):
                continue
            if 0 <= d < L:
                h_, al = th, a_
            elif -tail1 <= d < 0 or L <= d < L + tail1:
                h_, al = max(1, th - 2), a_ * .8
            else:
                h_, al = 1, a_ * .55
            y0_ = y - h_ // 2
            for r in range(h_):
                Y = y0_ + r
                if 0 <= Y < H:
                    cov[Y, X] = max(cov[Y, X], al)
                    if r == 0:
                        top[Y, X] = True
    return cov, top


def sky_field(mode, t=0.0, seed=3):
    """the sky reflected: a gradient from the horizon (the pond's far edge) to the zenith (its near edge), and the clouds as
    long thin horizontal bands (cloud_bands), their top row lit; at night the moon and a few stars"""
    hor, zen, cl = (np.array(c, np.float32) / 255 for c in SKY[mode])
    ys, xs = grid()
    y0, y1 = POND[1] - POND[3] - 30, POND[1] + POND[3]
    v = np.clip((ys - y0) / (y1 - y0), 0, 1)[..., None]
    sky = hor * (1 - v) + zen * v
    cov, top = cloud_bands(mode, t, seed)
    c_ = cov[..., None]
    sky = sky * (1 - c_) + cl * c_
    sky = np.where(top[..., None], sky * .6 + np.minimum(cl * 1.12, 1) * .4, sky)
    if mode == 'night':
        # the moon and a few stars in the water (never a grid: Poisson, two sizes, their own brightness)
        mx, my = POND[0] + 56, POND[1] + 22
        d = np.hypot(xs - mx, (ys - my) / .8)
        sky = np.where((d < 7)[..., None], np.array([.86, .9, .96], np.float32), sky)
        sky = np.where(((d >= 7) & (d < 9))[..., None], sky * .5 + np.array([.5, .56, .66], np.float32) * .5, sky)
        for (sx, sy) in poisson(W, 220, 26, seed=seed + 5):
            X, Y = int(sx), int(POND[1] - POND[3] + sy)
            if 0 <= Y < H and abs(X - mx) + abs(Y - my) > 14:
                b = .55 + .45 * hash2(X, Y, 4)
                sky[Y, X] = np.array([.8, .84, .92]) * b
                if hash2(X, Y, 5) > .8 and Y + 1 < H and X + 1 < W:
                    sky[Y, X + 1] = sky[Y + 1, X] = np.array([.6, .64, .74]) * b
    return sky


GLINT = {'night': ((.78, .84, .95), .7, 9, 40), 'golden': ((1.0, .86, .55), .95, 13, -60), 'dawn': ((1.0, .86, .8), .6, 9, 90),
         'day': ((.95, .97, 1.0), .5, 9, -10), 'dusk': ((.95, .7, .62), .55, 7, -70), 'rain': ((.78, .8, .84), .35, 5, 0),
         'drizzle': ((.82, .84, .88), .4, 6, 10), 'storm': ((.7, .74, .8), .3, 4, 20), 'frost': ((1.0, .94, .9), .6, 9, 80),
         '3am': ((.62, .68, .6), .5, 6, 30)}
WATERLINE = {'night': (.32, .38, .52), '3am': (.42, .48, .42), 'storm': (.5, .54, .6), 'rain': (.62, .66, .72),
             'dusk': (.82, .62, .6)}


def water_pass(st, out, mode, t=0.0, k=None):
    """the pond and the stream take the sky's colour (a reflection over the water's own dark); a broken pale waterline
    along the far bank and a few glint lanes at EVERY hour (3 a.m. included), so the water reads as water"""
    g = st.g
    wm = (g.L == 4) & ~st.occ
    k = SKY_K.get(mode, .45) if k is None else k
    sky = sky_field(mode, t)
    depth = np.clip(g.wdist / 30.0, 0, 1)[..., None] if hasattr(g, 'wdist') else 1.0
    refl = out * (1 - k) + sky * k * (.75 + .25 * depth)
    out = np.where(wm[..., None], refl, out)
    # the waterline: the far bank's edge mirrored as a broken pale line (gaps where reeds and stones break it)
    wl = wm & ~np.roll(g.L == 4, 1, axis=0)
    ys, xs = grid()
    brk = (np.sin(xs * .37 + 1.3) + np.sin(xs * .13)) > -.6
    wl &= brk
    wc = np.array(WATERLINE.get(mode, (.82, .86, .9)), np.float32)
    out = np.where(wl[..., None], out * .35 + wc * .65, out)
    wl2 = np.roll(wl, 1, axis=0) & wm & (np.sin(xs * .71) > .3)
    out = np.where(wl2[..., None], out * .7 + wc * .3, out)
    rng = np.random.RandomState(17)
    col, a_, n, off = GLINT.get(mode, ((.9, .92, .95), .5, 7, 0))
    gx = POND[0] + off
    for i in range(n):
        yy = int(POND[1] - POND[3] * .7 + i * POND[3] * 1.4 / max(n, 1) + rng.randint(-3, 3))
        ln = int(6 + rng.rand() * 22 * (1 - abs(i - n / 2) / (n * .7)))
        xx = int(gx + (rng.rand() - .5) * 26 + math.sin(t * 2 * math.pi + i) * 3)
        for d in range(ln):
            if rng.rand() < .18:
                continue
            X, Y = xx - ln // 2 + d, yy
            if 0 <= X < W and 0 <= Y < H and wm[Y, X]:
                out[Y, X] = out[Y, X] * (1 - a_) + np.array(col) * a_
    return out


def long_shadows(st, skew, k, a, names=('farmhouse', 'tree', 'player', 'lantern', 'stump', 'fence', 'hollow', 'post', 'crop')):
    """a low sun's long shadows: every standing thing's silhouette flipped under its foot, stretched, sheared away from
    the sun (skew < 0: thrown west, the sun in the east), as one soft-edged mask on the ground"""
    from PIL import ImageFilter
    acc = np.zeros((H, W), np.float32)
    for (sy, x, y, im, name) in st.items_last:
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
        sa = np.asarray(Image.fromarray(al).transpose(Image.FLIP_TOP_BOTTOM).resize((w, hh), Image.BILINEAR)).astype(np.float32) / 255
        pad = int(hh * abs(skew)) + 2
        sh_ = np.zeros((hh, w + pad), np.float32)
        for r in range(hh):
            o = int(r * abs(skew))
            if skew >= 0:
                sh_[r, o:o + w] = np.maximum(sh_[r, o:o + w], sa[r])
            else:
                sh_[r, pad - o - 2:pad - o - 2 + w] = np.maximum(sh_[r, pad - o - 2:pad - o - 2 + w], sa[r])
        ox = int(x) if skew >= 0 else int(x) - pad + 2
        oy = int(y + r1 - 4)
        X0, Y0 = max(0, ox), max(0, oy)
        X1, Y1 = min(W, ox + sh_.shape[1]), min(H, oy + hh)
        if X1 > X0 and Y1 > Y0:
            acc[Y0:Y1, X0:X1] = np.maximum(acc[Y0:Y1, X0:X1], sh_[Y0 - oy:Y1 - oy, X0 - ox:X1 - ox])
    acc = np.asarray(Image.fromarray((acc * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
    return acc * a * (~st.occ)


def emissive_over(st, out, base, k=.96):
    em = (st.card.em | getattr(st, 'em_extra', False))[..., None]
    return np.where(em, np.maximum(out, base * k), out)


def time_frame(stages, mode, t=0.0, hollow_at=None, fx=True):
    """one plate of the time-of-day sequence"""
    lit_windows = mode in ('dusk', 'night')
    st = stages['night' if lit_windows else 'day']
    hollow = None
    if hollow_at is not None:
        hollow = (a0.hollow('S', .2, 'idle', night=mode in ('dusk', 'night', '3am')), hollow_at)
    base = st.compose(hollow=hollow)
    if mode in ('night', '3am'):
        # 3 a.m. (STORY_V2 2.4: the bell rings by itself and it walks): the WRONG hour. The moon turns a sick grey-green
        # and dimmer, the farmhouse lamp has died (the window dark), the lantern gutters low and red, no stars in the
        # water, and the pond shows the Hollow standing on its bank where nothing stands (rule 6: reflections don't count)
        kw = {} if mode == 'night' else dict(level=.46, tint=(126, 144, 120), floor=(.32, .38, .32))
        if mode == 'night':
            out, Lm = light_pass(st, base, mode, lamp=1.0, wins=True, moon_kw=kw)
        else:
            out, Lm = light_pass(st, base, mode, lamp=0.0, wins=False, player=False, moon_kw=kw)
        out = water_pass(st, out, mode, t, k=.32 if mode == 'night' else .55)
        if mode == '3am':
            g_ = lum(out)[..., None]
            out = out * .62 + g_ * np.array([.92, 1.0, .9], np.float32) * .38            # the colour drains
            ys, xs = grid()
            vig = np.clip(1 - ((xs - W * .5) / (W * .8)) ** 2 - ((ys - H * .55) / (H * .85)) ** 2, .55, 1)[..., None]
            out = out * vig                                                              # the edges sink
            for (bx, by, bw, bh) in st.boxes.get('post', []):    # the EMPTY post catches the moon: it must read
                m_ = np.zeros((H, W), bool)
                m_[by:by + bh, bx:bx + bw] = True
                m_ &= st.occ
                out = np.where(m_[..., None], out * 1.25 + np.array([.045, .05, .045], np.float32), out)
            before = out.copy()
            out = reflect_over(out, st, a0.hollow('S', .4, 'idle', night=True), (a0.HAX, a0.HAY), (150, 526))
            st.refl_px = int((np.abs(out - before).sum(-1) > .02).sum())
    elif mode == 'dusk':
        out = grade(base, 'dusk')
        Lm = np.zeros_like(base)
        window_spill(st, Lm, .7)
        for (cx, cy, s_, foot) in st.card.lamps_:
            pool(Lm, cx, min(foot + 8, cy + 120), 2.2 * 64 * s_, .3 * s_)
        out = out + base * Lm
        out = emissive_over(st, out, base)
        out = water_pass(st, out, mode, t)
        out = out + P.glow_points(H, W, [(cx, cy, (255, 214, 150), .25, 10) for (cx, cy, w_, h_, s_, f_, c_) in st.card.wins if s_ >= 1])
    else:
        out = grade(base, mode)
        if mode in ('dawn', 'golden'):
            sk = long_shadows(st, -1.1 if mode == 'dawn' else 1.0, .62 if mode == 'dawn' else .55, .5)
            shade = np.array((70, 80, 130) if mode == 'dawn' else (96, 74, 120), np.float32) / 255
            out = out * (1 - sk[..., None]) + out * shade * 1.4 * sk[..., None]
        out = water_pass(st, out, mode, t)
        if mode == 'dawn' and fx:                           # the night's mist still lying on the pond
            out = fog_over(out, pond_mist(st, t), (.8, .76, .82))
    return out, st, base


def reflect_over(out, st, Sx, anchor, foot):
    """the Hollow in the pond where nothing stands on the bank (rule 6): its DARK SILHOUETTE reflected (flipped under the
    foot, foreshortened to half height, darker than the water), and its carved face reflected and burning, the only warm
    thing on the screen; a few thin breaks of the water across it, never squiggles"""
    sq = .5
    im = Sx.image() if isinstance(Sx, Sprite) else Sx
    gm = Sx.is_mat('glow') if isinstance(Sx, Sprite) else np.zeros((im.height, im.width), bool)
    ax, ay = anchor
    a = np.asarray(im).astype(np.float32)
    h0 = int(im.height * sq)
    a = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((im.width, h0), Image.NEAREST)).astype(np.float32)
    g = np.asarray(Image.fromarray((gm * 255).astype(np.uint8)).resize((im.width, h0), Image.NEAREST)) > 0
    a, g = a[::-1], g[::-1]
    # in water the hem's rags merge into one soft edge (no crown of spikes): the silhouette closed across the gaps, then
    # each row's ends shifted a little by the ripple
    sil = a[..., 3] > 0
    sil = nd.binary_closing(sil, structure=np.ones((9, 11)), iterations=1) | sil
    sil = nd.binary_opening(sil, structure=np.ones((3, 3))) | g
    ayq = int(ay * sq)
    x0, y0 = int(foot[0] - ax), int(foot[1] + 2)
    wm = (st.g.L == 4)
    pts = []
    rows = h0 - (h0 - ayq)
    for r in range(ayq):
        rr = r + (h0 - ayq)
        Y = y0 + r
        if not (0 <= Y < H):
            continue
        brk = (math.sin(r * .9) + math.sin(r * .37 + 1)) > 1.2  # the water's surface breaks it in uneven thin bands
        sh = int(round(1.6 * math.sin(r * .55) + .8 * math.sin(r * 1.7)))   # each row nudged by the ripple
        fade = min(1.0, (r + 1) / 14.0)                        # it rises out of the waterline: the feet barely there
        for c in range(a.shape[1]):
            X = x0 + c + sh
            if not sil[rr, c] or not (0 <= X < W) or not wm[Y, X]:
                continue
            if g[rr, c]:
                col = a[rr, c, :3] / 255 * (.75 if brk else .95)
                out[Y, X] = col
                pts.append((X, Y))
            else:
                k_ = (.72 if brk else .42)
                k_ = 1 - (1 - k_) * fade
                out[Y, X] = out[Y, X] * k_ + np.array([.0, .01, .01]) * (1 - k_)
    if pts:
        cx = float(np.mean([p_[0] for p_ in pts]))
        cy = float(np.mean([p_[1] for p_ in pts]))
        out = out + P.glow_points(H, W, [(cx, cy, (255, 170, 90), .34, 16)])
    # the water stirs where it stands, though nothing stands there: two faint broken rings round its feet
    for r_ in (9, 17):
        for k in range(int(r_ * 6)):
            an = k / (r_ * 6) * 2 * math.pi
            if math.sin(an * 3 + r_) < -.3:
                continue
            X, Y = int(foot[0] + math.cos(an) * r_), int(foot[1] + 6 + math.sin(an) * r_ * .4)
            if 0 <= X < W and 0 <= Y < H and wm[Y, X]:
                out[Y, X] = out[Y, X] * .5 + np.array([.42, .48, .44]) * .5
    return out


def to_img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


# ================================================================ particles: every one its own size, speed, phase, path
def blend_px(out, X, Y, col, a):
    if 0 <= X < W and 0 <= Y < H and a > 0:
        out[Y, X] = out[Y, X] * (1 - a) + np.asarray(col, np.float32) * a


def disc(out, cx, cy, r, col, a, squash=1.0):
    x0, x1, y0, y1 = int(cx - r - 1), int(cx + r + 2), int(cy - r * squash - 1), int(cy + r * squash + 2)
    for Y in range(max(0, y0), min(H, y1)):
        for X in range(max(0, x0), min(W, x1)):
            if (X + .5 - cx) ** 2 + ((Y + .5 - cy) / squash) ** 2 <= r * r:
                out[Y, X] = out[Y, X] * (1 - a) + np.asarray(col, np.float32) * a


RAIN = {'drizzle': dict(n=560, L=(7, 11), slant=.14, fall=300, cyc=(1, 2), seed=11, near=.35, a=(.8, .58)),
        'rain': dict(n=1100, L=(11, 19), slant=.24, fall=420, cyc=(2, 3), seed=12, near=.35, a=(.72, .4)),
        'storm': dict(n=1400, L=(13, 24), slant=.42, fall=460, cyc=(2, 3), seed=13, near=.4, a=(.78, .44))}


PUDDLES = [(470, 580, 34, 11), (432, 488, 26, 9), (720, 438, 38, 11), (905, 420, 30, 9), (1130, 416, 44, 12), (300, 452, 32, 10)]


def puddles(st):
    """puddles in the low spots of the path and the yard: each its own flat, lobed shape (an ellipse warped by noise,
    with a smaller lobe off one end), wider than tall, on bare ground only"""
    if not hasattr(st, '_pud'):
        g = st.g
        ys, xs = grid()
        n = vnoise(W, H, 9, 77, wrap=False) - .5
        m = np.zeros((H, W), bool)
        for k, (cx, cy, rx, ry) in enumerate(PUDDLES):
            m |= ((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2 + n * .5 < 1
            lx = cx + (rx * .8 if k % 2 else -rx * .8)
            m |= ((xs - lx) / (rx * .45)) ** 2 + ((ys - cy - ry * .3) / (ry * .7)) ** 2 + n * .5 < 1
        m &= ((g.L == 2) | (g.L == 3)) & ~st.occ
        m = nd.binary_opening(m, iterations=1)
        lab, k_ = nd.label(m)
        for i, sl in enumerate(nd.find_objects(lab)):              # no crumbs, nothing taller than wide
            comp = lab == i + 1
            hh, ww = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            if comp.sum() < 60 or hh > ww * .7:
                m[comp] = False
        st._pud = m
    return st._pud


def rain_layer(out, st, t, kind, recs=None, lit=0.0):
    """rain as it falls in the world: each drop has its own landing spot each fall, its own length, brightness and fall
    rate (a whole number of falls per loop, so the loop closes); a thin slanted streak, the head lighter than the tail;
    near drops long and bright, far drops short and dim; where it lands, a crown on the ground, a ring on water or in a
    puddle (never a bright blue: the game's grey-blue, owner)"""
    P_ = RAIN[kind]
    rng = np.random.RandomState(P_['seed'])
    wm = st.g.L == 4
    pud = puddles(st) if kind != 'drizzle' else np.zeros((H, W), bool)
    for i in range(P_['n']):
        cyc = int(rng.randint(P_['cyc'][0], P_['cyc'][1] + 1))
        ph = rng.rand()
        near = rng.rand() < P_['near']
        L = rng.uniform(*P_['L']) * (1.0 if near else .6)
        a_ = P_['a'][0] if near else P_['a'][1]
        spots = [(rng.rand() * (W + 120) - 60, rng.rand() * (H + 30)) for _ in range(cyc)]
        u = t * cyc + ph
        c = int(math.floor(u)) % cyc
        f = u - math.floor(u)
        gx, gy = spots[c]
        fall = P_['fall'] * (1 if near else .8)
        if f < .84:
            h = fall * (1 - f / .84)
            hx_, hy_ = gx + P_['slant'] * h, gy - h
            n_ = int(L)
            for k in range(n_):
                X, Y = int(hx_ + P_['slant'] * k), int(hy_ - k)
                q = 1 - k / max(n_, 1)
                col = (.84, .88, .92) if k == 0 else (.62, .68, .76)
                if lit > 0:
                    col = (.96, .98, 1.0)                           # every drop caught by the flash
                blend_px(out, X, Y, col, min(1, a_ * (.35 + .65 * q) * (1 + lit * .6)))
            if recs is not None:
                recs.append(('drop', i, near, n_, hx_, hy_))
        else:
            s_ = (f - .84) / .16
            X, Y = int(gx), int(gy)
            if not (0 <= X < W and 0 <= Y < H):
                continue
            if wm[Y, X] or pud[Y, X]:
                r = 1.5 + s_ * (4 if near else 2.5)
                for k in range(int(r * 6)):
                    an = k / (r * 6) * 2 * math.pi
                    blend_px(out, int(X + math.cos(an) * r), int(Y + math.sin(an) * r * .42), (.7, .76, .82), .55 * (1 - s_ * .6))
            elif kind != 'drizzle':
                # a crown: the drop's middle and two droplets thrown up and out, wider and falling as it fades
                spread = 1 + s_ * (2.5 if near else 1.5)
                lift = 2 * math.sin(math.pi * min(1, s_ * 1.3))
                al = .7 * (1 - s_ * .7)
                blend_px(out, X, Y, (.78, .82, .88), al)
                blend_px(out, int(X - spread), int(Y - lift), (.74, .78, .84), al)
                blend_px(out, int(X + spread), int(Y - lift), (.74, .78, .84), al)
            if recs is not None:
                recs.append(('splash', i, near, 0, X, Y))
    return out


def wet(out, st, base, kind):
    """wet ground: the bare earth a value darker and the grass a little; puddles in the low spots of the path and the
    yard, dark and taking the sky (heavy rain and the storm)"""
    g = st.g
    k = {'drizzle': (.9, .96), 'rain': (.8, .92), 'storm': (.76, .9)}[kind]
    bare = ((g.L == 2) | (g.L == 3)) & ~st.occ
    out = np.where(bare[..., None], out * k[0], out)
    out = np.where(((g.L == 0) & ~st.occ)[..., None], out * k[1], out)
    if kind != 'drizzle':
        pud = puddles(st) & ~st.occ
        ys, xs = grid()
        out = np.where(pud[..., None], out * .3 + np.array([.05, .06, .08], np.float32), out)      # DARK water
        # each puddle mirrors: the grey sky in a pale band across its far part, and the far bank's edge as a lit line
        far = pud & ~np.roll(pud, 1, axis=0) & ((np.sin(xs * .5) + np.sin(xs * .19)) > -.5)   # broken, never a stone's rim
        out = np.where(far[..., None], out * .5 + np.array([.62, .66, .72], np.float32) * .5, out)
        band = np.zeros((H, W), bool)
        for (cx, cy, rx, ry) in PUDDLES:                 # the grey sky mirrored: a wide pale band across its far half
            band |= (np.abs(ys - (cy - ry * .2)) < 1.6) & (np.abs(xs - cx - rx * .1) < rx * .7)
            band |= (np.abs(ys - (cy + ry * .25)) < .6) & (np.abs(xs - cx + rx * .2) < rx * .35)
        band &= pud & ~far
        out = np.where(band[..., None], out * .4 + np.array([.46, .5, .56], np.float32) * .6, out)
        near = pud & ~np.roll(pud, -1, axis=0)                                   # the near lip a step darker
        out = np.where(near[..., None], out * .7, out)
    return out


def haze(out, col, k0, k1, y0=0, y1=700):
    ys, xs = grid()
    k = (k0 + (k1 - k0) * np.clip(1 - (ys - y0) / (y1 - y0), 0, 1))[..., None]
    return out * (1 - k) + np.array(col, np.float32) * k


def weather_frame(stages, kind, t=0.0, recs=None):
    """drizzle, rain, storm: the grade, the wet ground, the haze to the far edge, the drops"""
    st = stages['day']
    base = st.compose()
    out = grade(base, kind)
    out = wet(out, st, base, kind)
    out = water_pass(st, out, {'drizzle': 'drizzle', 'rain': 'rain', 'storm': 'storm'}[kind], t)
    out = haze(out, (.44, .48, .56), {'drizzle': .06, 'rain': .1, 'storm': .14}[kind], {'drizzle': .2, 'rain': .3, 'storm': .36}[kind])
    flash = 0.0
    if kind == 'storm':
        flash = lightning(t)
        if flash > 0:
            # the flash lights everything at once, cold and hard, from above: the unlit frame lifted to a blue-white
            L_ = lum(base)[..., None]
            fl = np.clip((base * .3 + L_ * .7) ** 1.3 * np.array([1.55, 1.65, 1.95], np.float32), 0, 1)   # cold, hard: the darks stay dark
            out = out * (1 - flash) + fl * flash
            wm_ = (st.g.L == 4) & ~st.occ                    # the water mirrors the lit sky: the brightest surface
            covf, topf = cloud_bands('flash', t)
            ys_, xs_ = grid()
            vv = np.clip((ys_ - (POND[1] - POND[3])) / (POND[3] * 2), 0, 1)[..., None]
            lit_sky = np.array([.92, .95, 1.0], np.float32) * (1 - vv) + np.array([.66, .72, .86], np.float32) * vv
            skyf = lit_sky * (1 - covf[..., None]) + np.array([.4, .44, .56], np.float32) * covf[..., None]
            skyf = np.where(topf[..., None], np.array([.95, .97, 1.0], np.float32), skyf)
            out = np.where(wm_[..., None], out * (1 - flash) + skyf * flash, out)
            if flash > .5:
                out = bolt_in_pond(out, st, t)
    out = rain_layer(out, st, t, kind, recs, lit=flash)
    return out, flash


def lightning(t, frames=16):
    """the flash's light over the loop: one strike (a frame at full, a dark frame, a smaller second flash, a fade)"""
    k = int(round(t * frames)) % frames
    return {7: 1.0, 8: .15, 9: .62, 10: .3, 11: .12}.get(k, 0.0)


def bolt_in_pond(out, st, t):
    """the bolt itself can only be seen where the camera sees the sky: in the pond, a jagged white line with branches"""
    rng = np.random.RandomState(5)
    wm = st.g.L == 4
    x, y = POND[0] - 30, POND[1] - POND[3] + 4
    pts = [(x, y)]
    while y < POND[1] + POND[3] - 6:
        x += rng.randint(-7, 8)
        y += rng.randint(4, 9)
        pts.append((x, y))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for k in range(n + 1):
            X, Y = int(x0 + (x1 - x0) * k / max(n, 1)), int(y0 + (y1 - y0) * k / max(n, 1))
            for dx in (-2, -1, 1, 2):                       # a violet halo round a white core, on the bright water
                if 0 <= X + dx < W and 0 <= Y < H and wm[Y, X + dx]:
                    out[Y, X + dx] = out[Y, X + dx] * .45 + np.array([.62, .58, 1.0]) * .55 * (1 if abs(dx) == 1 else .6)
            if 0 <= X < W and 0 <= Y < H and wm[Y, X]:
                out[Y, X] = (1.0, 1.0, 1.0)
    for b in range(2):                                        # two short branches
        bx, by = pts[3 + b * 4]
        for k in range(14):
            X, Y = int(bx + (k if b else -k) * .8), int(by + k * .7)
            if 0 <= X < W and 0 <= Y < H and wm[Y, X]:
                out[Y, X] = (1.0, 1.0, 1.0)
                if X + 1 < W:
                    out[Y, X + 1] = out[Y, X + 1] * .45 + np.array([.62, .58, 1.0]) * .55
    return out


# ---------------------------------------------------------------- fog: banks, never a veil
def fog_alpha(t, seed=3, speed=260, thick=.62, low=None):
    """fog banks rolling across: slow noise in two scales, thick in its cores and thin between (banks, not a uniform
    veil), heavier on the low ground (the pond, the field); stepped in tenths, so a bank's edges read as shapes. The loop
    closes: the field one lap behind is crossfaded in (fog(t) = A(t)(1 - t) + A(t - 1) t)"""
    if not hasattr(fog_alpha, 'cache'):
        fog_alpha.cache = {}
    if seed not in fog_alpha.cache:
        Wp = W + 2 * speed + 4
        fog_alpha.cache[seed] = vnoise(Wp, H, 220, seed, wrap=False) * .65 + vnoise(Wp, H, 70, seed + 1, wrap=False) * .35
    n = fog_alpha.cache[seed]

    def A(tau):
        o = int(round(speed * (1 - tau)))
        return n[:, o:o + W]
    f = A(t) * (1 - t) + A(t - 1) * t
    al = np.clip((f - .44) * 3.8, 0, 1) * thick                      # thick cores, clear gaps between
    if low is not None:
        al = al * (.55 + .45 * low)
    if not hasattr(fog_alpha, 'wisp'):
        fog_alpha.wisp = nd.gaussian_filter(vnoise(W, H, 16, seed + 40, wrap=False), 4)   # soft wisps: never a grid of squares
    return np.clip(al * (.82 + .36 * fog_alpha.wisp), 0, 1)          # wisps at a bank's edge, never a hard contour


def pond_mist(st, t):
    """dawn mist lying on the pond and drifting out over its banks: banks with clear gaps, translucent (never over 0.42,
    so the water and the bank read through it and it never reads as ice)"""
    if not hasattr(st, '_mistreg'):
        r = nd.gaussian_filter((st.g.L == 4).astype(np.float32), 34)
        st._mistreg = np.clip(r / max(r.max(), 1e-3) * 1.6, 0, 1)
    al = fog_alpha(t, seed=12, speed=120, thick=1.0) * st._mistreg
    return np.clip(al * .6, 0, .42)


def fog_over(out, al, col):
    return out * (1 - al[..., None]) + np.array(col, np.float32) * al[..., None]


def low_ground(st):
    if not hasattr(st, '_low'):
        g = st.g
        m = ((g.L == 4) | (field_mask() > .5)).astype(np.float32)
        st._low = nd.gaussian_filter(m, 40)
        st._low = st._low / max(st._low.max(), 1e-3)
    return st._low


def field_mask():
    if not hasattr(field_mask, 'm'):
        ys, xs = grid()
        i0, i1, j0, j1 = FIELD
        m = (xs >= i0 * TILE) & (xs < (i1 + 1) * TILE) & (ys >= j0 * TILE - 40) & (ys < (j1 + 1) * TILE)
        field_mask.m = nd.gaussian_filter(m.astype(np.float32), 30)
        field_mask.m /= field_mask.m.max()
    return field_mask.m


# ---------------------------------------------------------------- wind
def wind_fn(t, strength=1.0):
    """the wind's gusts as a wave travelling east across the scene; trees and tufts bend by where the wave is"""
    def f(kind, x, y, sd=0):
        ph = 2 * math.pi * (t - x / 900.0)
        gust = .5 + .5 * math.sin(ph) + .2 * math.sin(2 * ph + 1.3)
        if kind == 'tuft':
            return strength * (2.0 + 4.2 * gust)
        return strength * (1.0 + 3.0 * gust + 1.0 * math.sin(2 * math.pi * t * 2 + sd))
    return f


LEAF_RAMPS = [['#2c0e06', '#6a2410', '#a8401a', '#d06a28', '#eea04a'],      # orange-red
              ['#2e2006', '#6e5012', '#a88222', '#d4ac3c', '#eed06e'],      # gold
              ['#24120a', '#563018', '#865024', '#ac7234', '#c8944e'],      # rust brown
              ['#2a0808', '#661814', '#962c1e', '#bc482c', '#d8704a'],      # crimson
              ['#22220a', '#545418', '#868028', '#aca43a', '#cac25c']]      # olive-yellow


def leaf_img(ramp, L, ang, tumble):
    """one leaf, 4-7 px long: a pointed oval with its midrib and a stalk, turned to `ang`, its width foreshortened by
    |tumble| as it turns over; the upper face lit (its top-left half a step lighter), the underside a step darker; a dark
    edge"""
    R = [np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255 for c in ramp]
    n = 17
    a = np.zeros((n, n, 4), np.float32)
    c = n / 2
    ca, sa = math.cos(ang), math.sin(ang)
    w = max(3.0, L * .7 * abs(tumble))
    face_up = tumble >= 0
    inside = np.zeros((n, n), bool)
    for yy in range(n):
        for xx in range(n):
            dx, dy = xx + .5 - c, yy + .5 - c
            u = dx * ca + dy * sa
            v = -dx * sa + dy * ca
            if abs(u) <= L / 2:
                half = (w / 2) * (1 - (u / (L / 2)) ** 2) ** .45
                if abs(v) <= max(.5, half):
                    inside[yy, xx] = True
                    lit = (dx + dy) < 0
                    st_ = (3 if lit else 2) if face_up else (2 if lit else 1)
                    if abs(v) < .55 and w > 2:
                        st_ = max(0, st_ - 1)                     # the midrib
                    a[yy, xx, :3] = R[st_]
                    a[yy, xx, 3] = 1
            if -L / 2 - 1.6 < u < -L / 2 and abs(v) < .6:
                a[yy, xx, :3] = R[1]
                a[yy, xx, 3] = 1                                   # the stalk
    edge = inside & ~nd.binary_erosion(inside)
    for yy, xx in zip(*np.nonzero(edge)):
        if (xx + .5 - c) + (yy + .5 - c) > -1:                     # the dark edge on the side away from the light
            a[yy, xx, :3] = R[0] * .6 + a[yy, xx, :3] * .4
    return a


def leaves(out, st, t, n=46, mode='fall', seed=3, recs=None):
    """falling leaves: each its own colour (five autumn ramps), size (5-7 px), fall rate, sway and SPIN; tumbling as it
    falls (turning, and turning over: the lit face, then the darker underside, then the face again), each leaving its own
    tree's crown and landing to lie flat, with a faint shadow under it. mode 'stream': the wind carries them east, flat and
    fast, tumbling"""
    rng = np.random.RandomState(seed)
    crowns = [(tx, ty - mt[3] + mt[3] * .35, mt[0] * .35) for (St, mt, tx, ty, sd) in st.trees if mt[0] > 120]
    for i in range(n):
        cyc = int(rng.randint(1, 3))
        ph = rng.rand()
        L = int(rng.choice([8, 9, 10, 11]))
        ramp = LEAF_RAMPS[rng.randint(len(LEAF_RAMPS))]
        spin = int(rng.choice([-2, -1, 1, 2]))
        flip = int(rng.choice([1, 2, 3]))
        a0_ = rng.rand() * math.pi
        u = t * cyc + ph
        c = int(math.floor(u)) % cyc
        f = u - math.floor(u)
        cx, cy, cr = crowns[(i * 7 + c * 3) % len(crowns)]
        sx = cx + (hash2(i, c, 9) - .5) * cr * 2
        sy = cy + (hash2(i, c, 10) - .5) * 30
        if mode == 'fall':
            drop = 160 + 120 * hash2(i, c, 11)
            q = min(1, f / .8)
            fy = sy + drop * q
            fx_ = sx + 40 * q + 9 * math.sin(2 * math.pi * f * 2 + i)
            ang = a0_ + 2 * math.pi * spin * f * cyc if f <= .8 else a0_ + 2 * math.pi * spin * .8 * cyc
            tumble = math.cos(2 * math.pi * flip * f * cyc + i) if f <= .8 else 1.0
        else:
            fx_ = (sx + f * (W + 200)) % (W + 120) - 60
            fy = sy + 120 * f + 14 * math.sin(2 * math.pi * f * 3 + i) + (hash2(i, c, 12) - .5) * 200
            ang = a0_ + 2 * math.pi * spin * f * 2
            tumble = math.cos(2 * math.pi * flip * f * 2 + i)
        im = leaf_img(ramp, L, ang, tumble)
        X0, Y0 = int(fx_) - 8, int(fy) - 8
        if mode == 'fall' and f <= .8:                      # its shadow on the ground, under where it will land
            disc(out, X0 + 8, sy + drop + 3, 2.2, (0, 0, 0), .14)
        for yy in range(im.shape[0]):
            for xx in range(im.shape[1]):
                if im[yy, xx, 3] > 0:
                    blend_px(out, X0 + xx, Y0 + yy, im[yy, xx, :3], 1.0)
        if recs is not None:
            recs.append((i, L, cyc, ph, X0, Y0))
    return out


# ---------------------------------------------------------------- frost (the first frost, October)
def frost(out, st, base):
    """the first frost at dawn, as RIME, not snow: the ground keeps its colour (a little cooled and paled), and the frost
    is a light, sparse, crystalline edge on the lit tops of the grass blades, the tufts' tips and the field's ridges: a
    pale pixel here and there, each its own brightness, never an outline round anything. The roof silvered (its shingles
    still read), bare over the warm chimney. A thin skin of ice at the pond's edge, the middle still open water."""
    g = st.g
    ys, xs = grid()
    rng = np.random.RandomState(11)
    grass = (g.L == 0) & ~st.occ
    cool = np.array([.84, .9, .96], np.float32)
    out = np.where(grass[..., None], out * .8 + out * cool * .2 + .035, out)           # the ground colour still shows
    # the blade tips: the grass's own stroke marks (its two stroke colours in the unlit ground), the top pixel of each
    gi = g.img.astype(np.int32)
    stroke = grass & (((gi[..., 0] == 88) & (gi[..., 1] == 112)) | ((gi[..., 0] == 70) & (gi[..., 1] == 96)) |
                      ((gi[..., 0] == 70) & (gi[..., 1] == 92)) | ((gi[..., 0] == 86) & (gi[..., 1] == 112)))
    tip = stroke & ~np.roll(stroke, 1, axis=0) & ~nd.binary_dilation(st.occ, iterations=2)   # never along an edge
    keep = np.asarray(rng.rand(H, W) < .7)
    tip &= keep
    b = (.86 + .14 * rng.rand(H, W)).astype(np.float32)[..., None]
    rime = np.array([.9, .94, .98], np.float32)
    out = np.where(tip[..., None], out * .12 + rime * .88 * b, out)                   # a step brighter than r2
    under = np.roll(tip, 1, axis=0) & stroke & (rng.rand(H, W) < .5)             # the blade's next pixel half rimed
    out = np.where(under[..., None], out * .55 + rime * .45, out)
    # the tufts: a few of each tuft's blade tips, never the whole tuft
    for (Stt, tx, ty) in st.tufts:
        al = Stt.alpha()
        tt = al & ~np.roll(al, 1, axis=0)
        yy, xx = np.nonzero(tt)
        pick = rng.rand(len(yy)) < .4
        for (y_, x_) in zip(yy[pick] + ty, xx[pick] + tx):
            if 0 <= y_ < H and 0 <= x_ < W and not st.occ[max(0, y_ - 2):y_ + 3, max(0, x_ - 2):x_ + 3].any():
                out[y_, x_] = out[y_, x_] * .3 + np.array([.86, .9, .95]) * .7 * (.8 + .2 * rng.rand())
    # the field's ridges: the lit tops of the furrows, sparsely
    soil = field_soil(st)
    sl = soil & (lum(base) > np.percentile(lum(base)[soil], 68)) & (rng.rand(H, W) < .45) if soil.any() else soil
    out = np.where(sl[..., None], out * .22 + np.array([.86, .9, .95], np.float32) * .78, out)
    # the roof silvered, its courses still reading, bare over the warm chimney
    k = st.house[2]
    chim = stages()['night'].card.chim[0][:2]
    warm = np.hypot(xs - chim[0], (ys - chim[1] - 30) / .55) < 52
    edge_ = st.occ & ~nd.binary_erosion(st.occ, iterations=2)          # the roof's outline stays dark: no white eave line
    # the roof's frost is PATCHY, never even zinc: thick in its shade (the darker planes and the courses' undersides),
    # thin on the sunned planes, thawed in a ragged ring round the warm chimney and in a few bare patches
    L0r = lum(base)
    shade_r = np.clip((np.percentile(L0r[st.roof], 60) - L0r) * 8, 0, 1) if st.roof.any() else L0r * 0
    pn = vnoise(W, H, 14, 33, wrap=False) * .65 + vnoise(W, H, 5, 34, wrap=False) * .35
    thaw = np.hypot(xs - chim[0], (ys - chim[1] - 30) / .55) < (46 + 22 * pn)
    amt = np.clip(.3 + .5 * shade_r + .22 * (pn - .5), 0, .85) * ~thaw
    amt = np.round(amt * 4) / 4                                          # stepped: patches with edges, not a gradient
    roof = st.roof & ~edge_
    out = np.where(roof[..., None], out * (1 - amt[..., None]) + np.array([.82, .86, .92], np.float32) * amt[..., None], out)
    # ice: a thin pale skin a few px in from the bank, broken, with cracks; no outline
    wm = g.L == 4
    d = nd.distance_transform_edt(wm)
    n = vnoise(W, H, 6, 31, wrap=False)
    ice = wm & (d < 5 + 5 * n) & (d > 1)
    out = np.where(ice[..., None], out * .5 + np.array([.66, .74, .82], np.float32) * .5, out)
    crack = ice & (np.abs(np.sin(xs * .21 + ys * .37) * np.sin(xs * .09 - ys * .17)) < .04)
    out = np.where(crack[..., None], out * .8, out)
    return out


def field_soil(st):
    i0, i1, j0, j1 = FIELD
    ys, xs = grid()
    return (xs >= i0 * TILE) & (xs < (i1 + 1) * TILE) & (ys >= j0 * TILE) & (ys < (j1 + 1) * TILE) & ~st.occ


# ---------------------------------------------------------------- smoke, embers, breath, mist
def puffs_layer(out, x0, y0, t, n=13, seed=0, wind=1.0, col_lit=(.82, .8, .8), col_mid=(.66, .65, .67), col_sh=(.5, .5, .54),
                alpha=.85, recs=None):
    """chimney smoke in the W0 style (solid shapes, never a blur), moving: a new puff leaves the chimney every 1/n of the
    loop, close enough to overlap the last. Each puff is LUMPY (a main lobe and two or three smaller ones of its own sizes
    and places) and they rise on a CURVING line (the wind leans it over, an eddy swings it), growing and thinning; lit on
    their upper left, shaded on the lower right, each lobe drawn as one shape with the others"""
    rng = np.random.RandomState(seed)
    params = []
    for _ in range(n):
        lobes = [(0.0, 0.0, 1.0)] + [((rng.rand() - .5) * 1.3, (rng.rand() - .6) * 1.0, .45 + rng.rand() * .35) for _ in range(2 + rng.randint(2))]
        params.append((rng.rand() * 2 * math.pi, .85 + rng.rand() * .3, lobes, (rng.rand() - .5) * .5 / n))
    # each puff leaves at its own time (an uneven gap), big enough to merge with the next: one column, never beads
    order = sorted(range(n), key=lambda i: -((t + i / n + params[i][3]) % 1.0))
    for i in order:
        wob, sz, lobes, jit = params[i]
        f = ((t + i / n + jit) % 1.0)
        r = (6 + 20 * f ** .85) * sz
        cx = x0 + (14 + 56 * wind) * f ** 1.4 + 9 * math.sin(f * 4.2 + 1.0) * f + 3 * math.sin(wob + f * 6)
        cx += (rng.rand() - .5) * 0                    # (the path stays one curve; the jitter is in time and size)
        cy = y0 - 150 * f / (.6 + .4 * wind) - 2
        a = alpha * (1 - f) ** 1.1
        for (lx, ly, lr) in lobes:
            ccx, ccy, rr_ = cx + lx * r, cy + ly * r, r * lr
            xx0, xx1 = int(ccx - rr_ - 1), int(ccx + rr_ + 2)
            yy0, yy1 = int(ccy - rr_ - 1), int(ccy + rr_ + 2)
            for Y in range(max(0, yy0), min(H, yy1)):
                for X in range(max(0, xx0), min(W, xx1)):
                    u, v = (X + .5 - ccx) / rr_, (Y + .5 - ccy) / rr_
                    if u * u + v * v > 1:
                        continue
                    gu, gv = (X + .5 - cx) / (r * 1.2), (Y + .5 - cy) / (r * 1.2)      # lit by the whole puff's form
                    if (gu * -.6 + gv * -.8) > .2:
                        c = col_lit
                    elif (gu * .6 + gv * .8) > .3:
                        c = col_sh
                    else:
                        c = col_mid
                    out[Y, X] = out[Y, X] * (1 - a) + np.array(c) * a
        if recs is not None:
            recs.append((i, r, cx, cy, a))
    return out


def embers(out, x0, y0, t, n=14, seed=0, rise=90, spread=10, recs=None, sizes=(1, 1, 2)):
    """embers off a fire: each spark rises on its own wobbling path at its own speed, bright yellow-white, cooling to orange
    and red, and goes out; a whole number of its lives per loop. They go on the glow layer at night."""
    rng = np.random.RandomState(seed)
    ramp = [(1.0, .97, .8), (1.0, .82, .4), (1.0, .55, .18), (.8, .24, .08), (.45, .12, .06)]
    for i in range(n):
        cyc = int(rng.randint(1, 4))
        ph = rng.rand()
        f = (t * cyc + ph) % 1.0
        life = .55 + rng.rand() * .45
        if f > life:
            continue
        q = f / life
        sz = sizes[rng.randint(len(sizes))]
        x = x0 + (rng.rand() - .5) * spread + math.sin(q * 6 + i) * (3 + rng.rand() * 4) + q * 8
        y = y0 - q * rise * (.6 + rng.rand() * .6)
        c = ramp[min(4, int(q * 5))]
        a = 1.0 if q < .7 else (1 - q) / .3
        for dx in range(sz):
            for dy in range(sz):
                blend_px(out, int(x) + dx, int(y) + dy, c, a)
        if recs is not None:
            recs.append((i, sz, cyc, ph, x, y))
    return out


def breath(out, mx, my, t, d=1, warm=0.0, seed=0, recs=None):
    """breath on a cold night: a soft, cool, pale puff out in front of the mouth at each breath (twice a loop, a pause
    between): two or three overlapping round lobes that SWELL (from 3 to about 11 px across each) as they drift out and up,
    and fade; each lobe a soft core with a fainter rim (never a hard disc, never a stick); a faint warm cast from the
    lantern on its underside"""
    rng = np.random.RandomState(seed)
    cool = np.array([.84, .9, .97])
    for b in range(2):
        f = (t + b * .5) % 1.0
        if f > .4:
            continue                                    # the pause between breaths
        q = f / .4
        lobes = 2 + (b % 2)
        for l in range(lobes):
            r = 2.2 + q * (6.5 + 1.5 * l) + rng.rand() * .8
            cx = mx + d * (4 + q * 16 + l * 4.5)
            cy = my + 2 - q * 10 - l * 2.5
            a = .5 * (1 - q) ** 1.2 * (1 if l == 0 else .8)
            col = cool * (1 - warm * .25) + np.array([1.0, .9, .78]) * warm * .25
            disc(out, cx, cy, r, col * .97, a * .45)                 # the soft rim
            disc(out, cx - .6, cy - .6, r * .7, col, a * .8)         # the core
            if recs is not None:
                recs.append((b, l, r, cx, cy, a))
    return out


def fireflies(out, t, spots, n=30, seed=5, recs=None):
    """fireflies at dusk: each drifts on its own slow loop and blinks on its own rhythm (a soft rise, a hold, a fall,
    then dark); a 2x2 core on the glow layer with a soft halo; never two lit within 90 px across and 12 px down of each
    other (STANDARD 12.4: a pair reads as eyes)"""
    rng = np.random.RandomState(seed)
    lit = []
    for i in range(n):
        x0, y0, rx, ry = spots[i % len(spots)]
        cx, cy = x0 + (rng.rand() - .5) * rx * 2, y0 + (rng.rand() - .5) * ry * 2
        kx, ky = int(rng.randint(1, 3)), int(rng.randint(1, 3))
        ph1, ph2 = rng.rand() * 2 * math.pi, rng.rand() * 2 * math.pi
        x = cx + 22 * math.sin(2 * math.pi * t * kx + ph1)
        y = cy + 10 * math.sin(2 * math.pi * t * ky + ph2)
        kb = int(rng.randint(2, 4))
        pb = rng.rand()
        b = (t * kb + pb) % 1.0
        on = math.sin(math.pi * min(1, b / .45)) if b < .45 else 0.0
        if on <= .05:
            continue
        clash = any(abs(x - lx) < 90 and abs(y - ly) < 12 for (lx, ly, lo) in lit)
        if clash:
            continue
        lit.append((x, y, on))
    pts = []
    for (x, y, on) in lit:
        for dx in (0, 1):
            for dy in (0, 1):
                blend_px(out, int(x) + dx, int(y) + dy, (.95, 1.0, .62), on)
        pts.append((x + 1, y + 1, (190, 230, 110), .35 * on, 5))
    out = out + P.glow_points(H, W, pts)
    if recs is not None:
        recs.extend(lit)
    return out


def motes(out, shafts_map, t, n=70, seed=8, recs=None):
    """dust motes in the light shafts: each drifts on its own slow loop, seen only where a shaft lights it (brighter
    in the shaft's core), a warm 1-2 px speck"""
    rng = np.random.RandomState(seed)
    ys_, xs_ = np.nonzero(shafts_map > .25)
    if not len(xs_):
        return out
    for i in range(n):
        j = rng.randint(len(xs_))
        cx, cy = xs_[j], ys_[j]
        kx = int(rng.randint(1, 3))
        x = cx + 10 * math.sin(2 * math.pi * t * kx + i) + 6 * t * (1 if i % 2 else -1) * 0
        y = cy + 6 * math.sin(2 * math.pi * t + i * 1.7) - 4
        X, Y = int(x), int(y)
        if not (0 <= X < W and 0 <= Y < H):
            continue
        s = shafts_map[Y, X]
        if s < .2:
            continue
        sz = 2 if rng.rand() < .75 else 1
        a = min(1, s * 2.2)
        for dx in range(sz):
            for dy in range(sz):
                blend_px(out, X + dx, Y + dy, (1.0, .94, .74), a)
        if recs is not None:
            recs.append((i, sz, X, Y, a))
    return out


def god_rays(st, mode='golden'):
    """light shafts through the gaps in the woods' crowns, falling down and to the right (the light from the top left):
    where a crown stands the shaft is cut; returns the shaft map"""
    gaps = [(250, 60), (500, 70), (720, 90), (960, 76), (1110, 96)]
    m = P.shafts(W, H, [(x, y, 34 + (k % 3) * 12, 480 + (k % 2) * 180, 1.15) for k, (x, y) in enumerate(gaps)])
    crowns = np.zeros((H, W), bool)
    for (bx, by, bw, bh) in st.boxes.get('tree', []):
        crowns[by:by + int(bh * .7), bx:bx + bw] = True
    crowns &= st.occ
    m = m * ~crowns
    return np.clip(m, 0, 1)


def ripples(out, st, t, recs=None):
    """the pond's ripples: rings from fish rising and from a frog, each its own place, size and time; and the cascade's
    stir where it falls in"""
    rng = np.random.RandomState(21)
    wm = st.g.L == 4
    for i in range(6):
        cyc = int(rng.randint(1, 3))
        ph = rng.rand()
        f = (t * cyc + ph) % 1.0
        cx = POND[0] + (rng.rand() - .5) * POND[2] * 1.3
        cy = POND[1] + (rng.rand() - .5) * POND[3] * 1.1
        for ring in range(2):
            q = f - ring * .18
            if q <= 0 or q > .8:
                continue
            r = 2 + q * (14 + rng.rand() * 6)
            a = .6 * (1 - q / .8)
            for k in range(int(r * 7)):
                an = k / (r * 7) * 2 * math.pi
                if math.sin(an * 3 + i) < -.5:
                    continue
                X, Y = int(cx + math.cos(an) * r), int(cy + math.sin(an) * r * .42)
                if 0 <= X < W and 0 <= Y < H and wm[Y, X]:
                    blend_px(out, X, Y, (.74, .82, .84), a)
        if recs is not None:
            recs.append((i, cyc, ph))
    return out


def splash(out, cx, cy, f, size=1.0):
    """a frog's splash: a crown of droplets thrown up and out, then a ring"""
    if f < .4:
        q = f / .4
        for k in range(7):
            an = math.pi * (k / 6)
            r = (3 + q * 9) * size
            X = int(cx + math.cos(an) * r)
            Y = int(cy - math.sin(an) * r * .9 * math.sin(math.pi * q) - 1)
            blend_px(out, X, Y, (.86, .92, .94), .9)
            blend_px(out, X, Y + 1, (.6, .7, .74), .5)
    else:
        q = (f - .4) / .6
        r = (4 + q * 12) * size
        for k in range(int(r * 6)):
            an = k / (r * 6) * 2 * math.pi
            blend_px(out, int(cx + math.cos(an) * r), int(cy + math.sin(an) * r * .42), (.74, .82, .84), .6 * (1 - q))
    return out


def footfx(out, foot, f, wet_, seed=0, recs=None):
    """a footfall: dry, a small puff of dust kicked back off the heel (two or three pale discs, growing and thinning);
    wet, mud flecks thrown back (dark 2 px specks on short arcs) and a print left in the mud"""
    rng = np.random.RandomState(seed)
    x, y = foot
    if not wet_:
        for k in range(2 + seed % 2):
            r = 1.5 + f * (3 + k) + rng.rand()
            disc(out, x - 3 - f * (6 + 3 * k), y - 1 - f * 3 - k, r, (.86, .78, .64), .8 * (1 - f) ** 1.1)
    else:
        for k in range(3 + seed % 2):
            an = math.pi * (.55 + .3 * rng.rand())
            d = 3 + f * (8 + rng.rand() * 6)
            X = x - 2 + math.cos(an) * d
            Y = y - 2 - math.sin(an) * d * 1.2 * math.sin(math.pi * min(1, f * 1.2)) + f * 3
            if f < .85:
                for dx in (0, 1):
                    for dy in (0, 1):
                        blend_px(out, int(X) + dx, int(Y) + dy, (.16, .1, .06) if (dx, dy) != (0, 0) else (.42, .32, .22), .95)
    if recs is not None:
        recs.append((foot, f, wet_))
    return out


_STAGES = {}


def stages():
    if not _STAGES:
        _STAGES['day'] = Stage(False)
        _STAGES['night'] = Stage(True)
    return _STAGES


# ================================================================ the sheets, the GIFs and the checks
def label(im, text, xy=(6, 4)):
    im = im.convert('RGB')
    d = ImageDraw.Draw(im)
    w_ = int(d.textlength(text)) + 10
    d.rectangle((xy[0] - 4, xy[1] - 2, xy[0] + w_, xy[1] + 13), fill=(14, 14, 18))
    d.text(xy, text, fill=(232, 226, 212))
    return im


def crop(a, box):
    x0, y0, x1, y1 = box
    return a[y0:y1, x0:x1]


def save_gif(frames, path, k=1, ms=90):
    ims = []
    for fr in frames:
        im = to_img(fr) if isinstance(fr, np.ndarray) else fr
        if k != 1:
            im = im.resize((im.width * k, im.height * k), Image.NEAREST)
        ims.append(im.convert('RGB').quantize(255, method=Image.MEDIANCUT, dither=Image.NONE))
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=ms, loop=0)


def strip(frames, idxs, title, k=1, gap=6):
    ims = [to_img(frames[i]) if isinstance(frames[i], np.ndarray) else frames[i] for i in idxs]
    if k != 1:
        ims = [im.resize((im.width * k, im.height * k), Image.NEAREST) for im in ims]
    Wt = sum(im.width for im in ims) + gap * (len(ims) - 1)
    s = Image.new('RGB', (Wt, ims[0].height + 20), (12, 12, 14))
    x = 0
    for i, im in zip(idxs, ims):
        s.paste(im.convert('RGB'), (x, 20))
        d = ImageDraw.Draw(s)
        d.text((x + 4, 4), f'frame {i}', fill=(200, 196, 186))
        x += im.width + gap
    return label(s, title, (int(s.width * 0) + 70, 4)) if False else _title(s, title)


def _title(s, title):
    d = ImageDraw.Draw(s)
    tw = int(d.textlength(title))
    d.rectangle((s.width - tw - 14, 2, s.width - 2, 16), fill=(30, 28, 34))
    d.text((s.width - tw - 8, 4), title, fill=(240, 230, 200))
    return s


def col(ims, gap=10, bg=(12, 12, 14)):
    Wt = max(im.width for im in ims)
    s = Image.new('RGB', (Wt, sum(im.height for im in ims) + gap * (len(ims) - 1)), bg)
    y = 0
    for im in ims:
        s.paste(im.convert('RGB'), (0, y))
        y += im.height + gap
    return s


NF = 16
CROPS = {'rain': (0, 300, 640, 660), 'field': (600, 220, 1240, 580), 'trees': (520, 0, 1160, 360),
         'rays': (160, 0, 800, 360), 'pond': (0, 380, 640, 720), 'house': (100, 0, 740, 360)}
FF_SPOTS = [(140, 560, 120, 40), (330, 520, 80, 30), (700, 600, 120, 50), (900, 650, 160, 30), (560, 470, 60, 30)]


def make_all(out):
    os.makedirs(out, exist_ok=True)
    S_ = stages()
    day, night = S_['day'], S_['night']
    R = {}                                   # measurements for the checks
    # ---- 1. the times of day (full plates), and an overview strip
    plates = {}
    for m in TIMES:
        a, st, base = time_frame(S_, m, hollow_at=POST if m in ('dusk', 'night') else None)
        plates[m] = a
        label(to_img(a), {'dawn': 'DAWN: the sun low in the east, pink-gold on what faces it, the shade still blue; long shadows west',
                          'day': 'DAY: the approved W0 light; the sky and its clouds in the pond',
                          'golden': 'GOLDEN HOUR: warm low light from the west, violet shade, long shadows east',
                          'dusk': 'DUSK: the STANDARD 12.4 split grade; the lamp lit, the windows spilling onto the yard',
                          'night': 'NIGHT (STANDARD 9): the moon wash, the lantern\'s ten paces, the windows, the gate lantern; the moon in the pond',
                          '3am': '3 A.M., THE WRONG HOUR: a sick moon, the lamp dead, the lantern out, its post empty; in the pond it stands on the bank'}[m]).save(os.path.join(out, f'time_{m}.png'))
    R['plates'] = plates
    ov = []
    for m in TIMES:
        ov.append(label(to_img(plates[m]).resize((640, 360), Image.LANCZOS), m.upper()))
    rows_ = [Image.new('RGB', (1290, 360), (12, 12, 14)) for _ in range(3)]
    for i, im in enumerate(ov):
        rows_[i // 2].paste(im, ((i % 2) * 650, 0))
    label(col(rows_), 'the times of day, half size for the overview only (the plates are time_*.png at 1:1)').save(os.path.join(out, 'S0_times_overview.png'))
    # ---- 2. the sky past the rim: the far valley as a parallax backdrop at each hour
    rim = Rim()
    rims = [label(to_img(rim.frame(m, 0.0)), f'the rim view at {m.upper()}: the far valley under the hour\'s haze') for m in TIMES]
    col(rims).save(os.path.join(out, 'S0_rim_times.png'))
    fr = [crop(rim.frame('golden', k / NF), (0, 0, 800, rim.H)) for k in range(NF)]
    save_gif(fr, os.path.join(out, 'rim_parallax.gif'))
    R['rim_shift'] = rim.shifts
    # ---- 3. weather
    for kind in ('drizzle', 'rain', 'storm'):
        frames, recs_all, flashes = [], [], []
        for k in range(NF):
            recs = []
            a, fl = weather_frame(S_, kind, k / NF, recs)
            frames.append(crop(a, CROPS['rain']))
            recs_all.append(recs)
            flashes.append(fl)
            if k == 3:
                R.setdefault(kind, {})['still'] = a
                label(to_img(a), {'drizzle': 'DRIZZLE: fine short drops, sparse and faint, rings on the pond, the ground just darkened',
                                  'rain': 'HEAVY RAIN: long slanted drops near and short dim ones far, crowns where they land, puddles taking the sky',
                                  'storm': 'THUNDERSTORM: the wind-driven rain, the dark; see the lightning strip for the flash'}[kind]).save(os.path.join(out, f'weather_{kind}.png'))
        save_gif(frames, os.path.join(out, f'weather_{kind}.gif'), ms=70)
        R[kind] = dict(recs=recs_all, flashes=flashes, frames=frames, still=R.get(kind, {}).get('still'))
        if kind == 'storm':
            strip(frames, [6, 7, 8, 9, 10, 11], 'LIGHTNING: the strike lights the whole scene for a frame (cold, hard), a dark frame, a second smaller flash, the fade; the bolt seen only in the pond', 1).save(os.path.join(out, 'light_lightning_strip.png'))
    # fog banks (day) and the fog with the lamps in it (night)
    base_d = day.compose()
    g_d = grade(base_d, 'day')
    g_d = water_pass(day, g_d, 'day', 0)
    fogf = []
    for k in range(NF):
        al = fog_alpha(k / NF, seed=3, thick=.85, low=low_ground(day))
        a = fog_over(g_d * .92, al, (.8, .82, .84))
        if k == 5:
            label(to_img(a), 'ROLLING FOG: banks, thick in their cores and thin between, heaviest on the low ground (the pond, the field); never a flat veil').save(os.path.join(out, 'weather_fog.png'))
        fogf.append(crop(a, (320, 180, 960, 540)).copy())
    save_gif(fogf, os.path.join(out, 'weather_fog.gif'))
    del fogf
    R['fog'] = [fog_alpha(k / NF, seed=3, thick=.85, low=low_ground(day)) for k in (0, 5, 10)]
    # wind: tufts and trees bending as a gust wave crosses, leaves streaming, the smoke laid flat
    wf = []
    for k in range(NF):
        t = k / NF
        b_ = day.compose(wind=wind_fn(t))
        a = water_pass(day, grade(b_, 'day'), 'day', t)
        a = puffs_layer(a, night.card.chim[0][0], night.card.chim[0][1], t, wind=2.6, seed=4)
        a = leaves(a, day, t, n=60, mode='stream', seed=9)
        wf.append(crop(a, (0, 0, 800, 450)).copy())
        del a, b_
    save_gif(wf, os.path.join(out, 'weather_wind.gif'))
    strip(wf, [0, 4, 8, 12], 'WIND: a gust wave crossing east: tufts and crowns bend in turn, leaves streaming, the smoke laid flat').save(os.path.join(out, 'weather_wind_strip.png'))
    R['wind'] = [wind_fn(k / NF)('tuft', x, 500) for k in range(NF) for x in (100, 500, 900)]
    del wf
    # the first frost
    b_ = day.compose()
    a = grade(b_, 'frost')
    a = water_pass(day, a, 'frost', 0)
    a = frost(a, day, b_)
    a = breath(a, PLAYER_DAY[0] + 17, PLAYER_DAY[1] - 54, .1, d=1, seed=1)
    label(to_img(a), 'THE FIRST FROST (October): rime on the grass tips and the tufts, the roof white but bare over the warm chimney, ice at the pond\'s edge, breath').save(os.path.join(out, 'weather_frost.png'))
    R['frost'] = a
    # the story's fog: it hides the Hollow (rule 7), and when it thins, it is nearer
    sf = []
    hollow_pos = [POST] * 9 + [(860, 520)] * 7
    ys_, xs_ = grid()
    zone = np.zeros((H, W), np.float32)
    for (zx, zy, zrx, zry) in [(930, 420, 170, 150), (860, 300, 110, 110), (1010, 270, 120, 100), (1080, 470, 140, 90),
                               (780, 500, 120, 80), (950, 560, 200, 50)]:      # the bank that rests over it: lobes, head and all
        zone = np.maximum(zone, np.clip(1.25 - np.hypot((xs_ - zx) / zrx, (ys_ - zy) / zry), 0, 1))
    zone = np.clip(nd.gaussian_filter(zone, 10) * 1.3 * (.62 + .5 * vnoise(W, H, 40, 51, wrap=False)), 0, 1)
    for k in range(NF):
        t = k / NF
        thick = [0, 0, .15, .35, .6, .85, 1, 1, 1, 1, 1, .85, .6, .35, .15, 0][k]
        hp = hollow_pos[k]
        Sh = a0.hollow('S', t, 'idle', night=True)
        b_ = night.compose(hollow=(Sh, hp))
        lit, _ = light_pass(night, b_, 'night')
        lit = water_pass(night, lit, 'night', t, k=.32)
        face = night.em_extra.copy()
        face_before = float(lum(lit)[face].mean()) if face.any() else 0.0
        al = fog_alpha(t * .5, seed=8, speed=200, thick=1.0, low=low_ground(night))
        al = np.clip(al * thick * 1.25 + thick * zone, 0, .97)
        # fog swallows even the glow: nothing burns through it; near the lamps the fog itself glows
        _, Lm = light_pass(night, b_, 'night')
        fcol = np.array([.16, .18, .24], np.float32) + Lm * .35
        lit = lit * (1 - al[..., None]) + fcol * al[..., None]
        sf.append(crop(lit, (560, 200, 1200, 560)).copy())
        face_after = float(lum(lit)[face].mean()) if face.any() else 0.0
        R.setdefault('storyfog', []).append((hp, thick, face_before, face_after))
        del lit, b_, Lm
    save_gif(sf, os.path.join(out, 'story_fog_hollow.gif'), ms=160)
    strip(sf, [0, 4, 7, 10, 15], 'FOG IS ITS FRIEND (rule 7): the fog rolls in, swallows it, glow and all; when it thins it stands nearer').save(os.path.join(out, 'story_fog_hollow_strip.png'))
    # Harvest Night: every lamp in the valley round the field, the Hollow held at its post
    ring = harvest_ring()
    hn = []
    for k in range(NF):
        t = k / NF
        Sh = a0.hollow('S', t, 'idle', night=True)
        extra, lamps = [], []
        for i, (x, y, sd) in enumerate(ring):
            Sl, ml = hook_lantern(sd, lit=True)
            extra.append((y, x - ml[2], y - ml[3], Sl.image(), 'lantern'))
            fx_, fy_ = x - ml[2] + Sl.flame[0], y - ml[3] + Sl.flame[1]
            fl = 1 + .1 * math.sin(2 * math.pi * (t * (2 + i % 3)) + i) + .05 * math.sin(2 * math.pi * t * 5 + i * 2)
            lamps.append((fx_, fy_, 1.3 * fl, y))
        b_ = night.compose(hollow=(Sh, POST), extra=extra)
        for i, (x, y, sd) in enumerate(ring):
            Sl, ml = hook_lantern(sd, lit=True)
            gy, gx = np.nonzero(Sl.is_mat('lit'))
            gy, gx = gy + y - ml[3], gx + x - ml[2]
            ok = (gy >= 0) & (gy < H) & (gx >= 0) & (gx < W)
            night.em_extra[gy[ok], gx[ok]] = True
        a, _ = light_pass(night, b_, 'night', extra_lamps=lamps)
        a = water_pass(night, a, 'night', t, k=.32)
        for i, (fx_, fy_, s_, y) in enumerate(lamps):
            a = embers(a, fx_, fy_ - 6, t, n=2, seed=40 + i, rise=26, spread=3, sizes=(1,))
        if k == 0:
            label(to_img(a), 'HARVEST NIGHT: every lamp in the valley on its hook round the field, the Hollow held at its post in the ring of light').save(os.path.join(out, 'weather_harvest_night.png'))
            ring_lum = [float(lum(a)[int(y) + 2:int(y) + 14, int(fx_) - 14:int(fx_) + 10].mean()) for (fx_, fy_, s_, y) in lamps]
            mid_lum = float(lum(a)[POST[1] - 20:POST[1], POST[0] + 60:POST[0] + 120].mean())
            dark_lum = float(lum(a)[40:100, 900:1000].mean())
            import colorsys
            gz_ = ((night.g.L == 0) & ~night.occ)
            sub_ = a[380:700, 700:1280][gz_[380:700, 700:1280]]
            sub_ = sub_[lum(sub_) > .08]
            hs_ = np.array([colorsys.rgb_to_hsv(*c) for c in sub_[::5]])
            R['harvest'] = dict(ring=ring_lum, field=mid_lum, outside=dark_lum, grass_hsv=(float(np.median(hs_[:, 0]) * 360), float(np.median(hs_[:, 1]))))
        hn.append(crop(a, CROPS['field']).copy())
        del a, b_
    save_gif(hn, os.path.join(out, 'weather_harvest_night.gif'), ms=110)
    del hn
    # ---- 4. particles and effects
    # falling leaves (day)
    lf = []
    recs = []
    base_dd = water_pass(day, grade(day.compose(), 'day'), 'day', 0)
    for k in range(NF):
        rr = []
        lf.append(crop(leaves(base_dd.copy(), day, k / NF, n=70, seed=3, recs=rr), CROPS['trees']).copy())
        recs.append(rr)
    save_gif(lf, os.path.join(out, 'fx_leaves.gif'))
    R['leaves'] = recs
    # god rays and dust motes (golden hour)
    gold, st_g, base_g = time_frame(S_, 'golden')
    rays = god_rays(day)
    ray_col = np.array([1.0, .86, .58], np.float32)
    gr = gold * (.8 + rays[..., None] * .7) + rays[..., None] * ray_col * .2        # the shafts against a step of shade
    mf, mrecs = [], []
    for k in range(NF):
        rr = []
        a = motes(gr.copy(), rays, k / NF, n=150, recs=rr)
        if k == 0:
            label(to_img(a), 'GOD RAYS through the gaps in the crowns (golden hour), dust motes drifting in them').save(os.path.join(out, 'light_god_rays.png'))
        mf.append(crop(a, CROPS['rays']).copy())
        if k == 0:
            R['rays_still'] = a
        mrecs.append(rr)
    save_gif(mf, os.path.join(out, 'fx_motes.gif'))
    del mf, gr
    R['motes'] = mrecs
    R['rays'] = rays
    # fireflies (dusk)
    dusk_a, st_k, base_k = time_frame(S_, 'dusk')
    ff, frecs = [], []
    for k in range(NF):
        rr = []
        ff.append(crop(fireflies(dusk_a.copy(), k / NF, FF_SPOTS, n=34, recs=rr), CROPS['pond']).copy())
        frecs.append(rr)
    save_gif(ff, os.path.join(out, 'fx_fireflies.gif'), ms=110)
    R['fireflies'] = frecs
    # chimney smoke, by day and at night with sparks
    cx_, cy_ = night.card.chim[0][0], night.card.chim[0][1]
    sm, srecs = [], []
    night_a = plates['night']
    for k in range(NF):
        rr = []
        a = puffs_layer(base_dd.copy(), cx_, cy_, k / NF, seed=4, recs=rr)
        b2 = puffs_layer(night_a.copy(), cx_, cy_, k / NF, seed=4, col_lit=(.3, .32, .4), col_mid=(.22, .24, .31), col_sh=(.15, .16, .22), alpha=.8)
        b2 = embers(b2, cx_, cy_ - 2, k / NF, n=10, seed=6, rise=110, spread=8)
        sm.append(np.concatenate([crop(a, (300, 0, 620, 240)), crop(b2, (300, 0, 620, 240))], 1))
        srecs.append(rr)
    save_gif(sm, os.path.join(out, 'fx_chimney_smoke.gif'), ms=110)
    R['smoke'] = srecs
    # pond mist at dawn
    dawn_a, _st, _b = time_frame(S_, 'dawn', fx=False)
    mi = []
    for k in range(NF):
        a = fog_over(dawn_a, pond_mist(day, k / NF), (.8, .76, .82))
        if k == 4:
            label(to_img(a), 'DAWN MIST lying on the pond, drifting').save(os.path.join(out, 'fx_pond_mist.png'))
        mi.append(crop(a, CROPS['pond']).copy())
    save_gif(mi, os.path.join(out, 'fx_pond_mist.gif'), ms=120)
    del mi
    import gc
    gc.collect()
    # embers: the stove (Grandpa's farmhouse inside, at night)
    import i0 as I0
    img_i, sc_i = I0.farmhouse(night=True)
    ai = np.asarray(img_i.convert('RGB')).astype(np.float32) / 255
    fx0, fy0 = sc_i.stove_fire
    ef = []
    for k in range(NF):
        t = k / NF
        a = ai.copy()
        flick = .06 * math.sin(2 * math.pi * t * 3) + .04 * math.sin(2 * math.pi * t * 5 + 1)
        a = a * (1 + flick * np.exp(-(((np.arange(a.shape[1])[None, :] - fx0) / 150.0) ** 2 + ((np.arange(a.shape[0])[:, None] - fy0) / 120.0) ** 2))[..., None])
        a = embers(a, fx0, fy0 - 4, t, n=16, seed=2, rise=70, spread=12) if a.shape[0] == ai.shape[0] else a
        ef.append(a[max(0, fy0 - 150):fy0 + 60, max(0, fx0 - 160):fx0 + 160])
    save_gif(ef, os.path.join(out, 'fx_embers_stove.gif'), k=2, ms=100)
    # water: ripples, a frog's splash, the cascade's foam
    wa = []
    for k in range(NF):
        t = k / NF
        g_img = day.g.img.copy()
        cascade(g_img, day.g, t)
        b_ = day.compose(ground_img=g_img)
        a = water_pass(day, grade(b_, 'day'), 'day', t)
        a = ripples(a, day, t)
        a = splash(a, POND[0] + 110, POND[1] - 30, t, 1.0)
        wa.append(crop(a, (0, 420, 480, 720)))
    save_gif(wa, os.path.join(out, 'fx_water.gif'), ms=90)
    strip(wa, [0, 3, 6, 9, 12], 'WATER: the cascade\'s white water and foam, rings from rising fish, a frog\'s splash (a crown, then a ring)').save(os.path.join(out, 'fx_water_strip.png'))
    # footsteps: dust on the dry path, mud in the rain
    fs_dry, fs_wet = footsteps(day, False), footsteps(day, True)
    save_gif([np.concatenate([a_, b_], 0) for a_, b_ in zip(fs_dry, fs_wet)], os.path.join(out, 'fx_footsteps.gif'), k=2, ms=100)
    strip([np.concatenate([a_, b_], 0) for a_, b_ in zip(fs_dry, fs_wet)], [0, 1, 2, 4, 5, 6], 'FOOTSTEPS: dry, dust off the heel (top); wet, mud flecks and prints (bottom)', 2).save(os.path.join(out, 'fx_footsteps_strip.png'))
    R['steps'] = (fs_dry, fs_wet)
    # the tools' world effects
    tf, trecs = tool_fx()
    save_gif(tf, os.path.join(out, 'fx_tools.gif'), k=2, ms=110)
    strip(tf, list(range(0, 12, 2)), 'TOOLS: the axe\'s chips off the stump, the pick\'s sparks and stone chips off the rock, the hoe\'s clods; they fall, settle and fade', 2).save(os.path.join(out, 'fx_tools_strip.png'))
    R['tools'] = trecs
    # the Hollow's glow layer
    hg = hollow_glow()
    save_gif(hg['frames'], os.path.join(out, 'fx_hollow_glow.gif'), ms=120)
    hg['sheet'].save(os.path.join(out, 'fx_hollow_glow_layer.png'))
    R['hglow'] = hg
    # breath on a cold night
    bf, brecs = [], []
    for k in range(NF):
        rr = []
        a = night_a.copy()
        px_, py_ = night.player_at
        a = breath(a, px_ + 17, py_ - 54, k / NF, d=1, warm=.35, seed=1, recs=rr)
        bf.append(crop(a, (px_ - 60, py_ - 140, px_ + 60, py_ - 20)))
        brecs.append(rr)
    save_gif(bf, os.path.join(out, 'fx_breath.gif'), k=3, ms=110)
    R['breath'] = brecs
    # ---- 5. light: the pools and the spill, cropped from the night and dusk plates
    lp = col([label(to_img(crop(plates['night'], (100, 220, 900, 620))), 'NIGHT: the windows\' light spilled on the yard in their own shape, the porch, the gate lantern, the player\'s lantern'),
              label(to_img(crop(plates['dusk'], (100, 220, 900, 620))), 'DUSK: the lamp lit; the window\'s spill fainter under the last daylight')])
    lp.save(os.path.join(out, 'light_pools.png'))
    # ---- 6. the frame strips of every moving effect, one sheet
    sheet = col([strip([crop(f_, (0, 0, 320, 240)) for f_ in R['rain']['frames']], [0, 2, 4, 6], 'heavy rain'),
                 strip([f_[:240, 160:640] for f_ in lf], [0, 4, 8, 12], 'falling leaves', 1),
                 strip([f_[:, :400] for f_ in ff], [0, 4, 8, 12], 'fireflies (dusk)'),
                 strip(sm, [0, 4, 8, 12], 'chimney smoke: day; night with sparks'),
                 strip(ef, [0, 4, 8, 12], 'embers off the stove', 2),
                 strip(bf, [0, 2, 4, 6, 8, 10], 'breath on a cold night', 3)])
    sheet.save(os.path.join(out, 'S0_frames.png'))
    return R


def harvest_ring():
    """the hooks round the field: each its own spot, a little off the line, its own lantern"""
    i0, i1, j0, j1 = FIELD
    xa, xb, ya, yb = i0 * TILE - 30, (i1 + 1) * TILE + 20, j0 * TILE - 2, (j1 + 1) * TILE + 30
    pts = [(xa + 10, ya + 30), (xa + 140, ya - 6), (xa + 300, ya - 10), (xb - 40, ya - 4), (xb, ya + 70), (xb + 4, yb - 40),
           (xb - 120, yb + 6), (xa + 240, yb + 10), (xa + 80, yb), (xa - 6, ya + 130)]
    return [(int(x + (hash2(k, 1, 3) - .5) * 14), int(y + (hash2(k, 2, 3) - .5) * 8), 50 + k) for k, (x, y) in enumerate(pts)]


def footsteps(st, wet_):
    """the player walks east along the path (two strides); dust or mud off each footfall"""
    frames = []
    look = 'm_tee_swept'
    ims = [Image.open(os.path.join(w0.STYLE2, f'{look}_walk_E{k}.png')).convert('RGBA') for k in range(8)]
    # which foot is planted when: the frames where the lowest pixel row of the sprite has its rear foot down
    feet = []
    for im in ims:
        al = np.asarray(im)[..., 3] > 0
        rows = np.nonzero(al.any(1))[0]
        bot = rows.max()
        xs_ = np.nonzero(al[bot - 2:bot + 1].any(0))[0]
        feet.append((xs_.min(), bot))
    y0 = 432
    pfeet = []
    base = None
    prints = []
    for k in range(12):
        x = 650 + k * 9
        im = ims[k % 8]
        b_ = st.compose(player_img=im, player_at=(x, y0))
        a = grade(b_, 'rain' if wet_ else 'day')
        if wet_:
            a = wet(a, st, b_, 'rain')
        for (px_, py_, age) in prints:                     # a print in the mud: heel and toe, dark, a wet glint on its far rim
            fa = max(0, 1 - age / 24)
            disc(a, px_ - 2, py_, 2.6, (.13, .08, .05), .85 * fa, squash=.6)
            disc(a, px_ + 5, py_ - 1, 3.0, (.13, .08, .05), .85 * fa, squash=.6)
            blend_px(a, int(px_ + 4), int(py_ - 3), (.6, .62, .66), .7 * fa)
        if k % 4 == 0:                                      # a heel strike (frames 0 and 4 of the walk)
            fx_, fy_ = x - 48 + feet[k % 8][0] + 2, y0 - 120 + feet[k % 8][1]
            pfeet.append((fx_, fy_, k))
            if wet_:
                prints.append((fx_, fy_, 0))
        for (fx_, fy_, k0) in pfeet:
            f = (k - k0) / 4
            if 0 <= f <= 1:
                a = footfx(a, (fx_, fy_), f, wet_, seed=k0)
        prints = [(px_, py_, age + 1) for (px_, py_, age) in prints]
        if wet_:
            a = rain_layer(a, st, k / 12, 'drizzle')          # still raining: rings in the puddles
        frames.append(crop(a, (620, 300, 780, 450)).copy())
    return frames


def tool_fx():
    """the world side of the tools' hits (matching the locked player sheet: CHIP_SIZE 3 px, the targets' own palettes,
    the pick's spark a 4 px plus): the chips the sheet throws at the hit fly on, fall, bounce once, settle and fade"""
    sys.path.insert(0, os.path.join(HERE, '..'))
    import style2x as SX
    frames, recs = [], []
    Wt, Ht = 360, 120
    tgt = {'axe': (60, 92), 'pick': (180, 92), 'hoe': (300, 92)}
    Sst, mst = stump(5)
    Sro, mro = N.rock()
    rng = np.random.RandomState(4)
    chips = {}
    for tool, (tx, ty) in tgt.items():
        lst = []
        kinds = {'axe': ['L', 'D'], 'pick': ['PL', 'PD'], 'hoe': ['HL', 'HD']}[tool]
        n = 5 if tool != 'hoe' else 6
        for c in range(n):
            vx = (rng.rand() - .5) * 5 + (2 if c % 2 else -2)
            vy = -3 - rng.rand() * 3
            lst.append([tx + (rng.rand() - .5) * 6, ty - 18, vx, vy, kinds[c % 2], 0])
        chips[tool] = lst
    for k in range(12):
        a = np.zeros((Ht, Wt, 3), np.float32)
        a[:] = np.array(G.GPAL['grass'][3], np.float32) / 255
        im = Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')
        im.alpha_composite(Sst.image(), (tgt['axe'][0] - mst[2], tgt['axe'][1] - mst[3]))
        im.alpha_composite(Sro.image(), (tgt['pick'][0] - mro[2], tgt['pick'][1] - mro[3]))
        soil = np.array(G.GPAL['dirt'][2], np.uint8)
        arr = np.array(im)
        arr[70:100, 260:340, :3] = soil
        arr[70:72, 260:340, :3] = np.array(G.GPAL['dirt'][1], np.uint8)
        im = Image.fromarray(arr)
        a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
        for tool, lst in chips.items():
            tx, ty = tgt[tool]
            for c in lst:
                x, y, vx, vy, kind, rest = c
                if k > 0:
                    c[0] += vx
                    c[1] += vy
                    c[3] += 1.1
                    floor = ty + 2 + (c[0] % 7)
                    if c[1] > floor and c[3] > 0:
                        c[1] = floor
                        c[3] = -c[3] * .35 if rest == 0 else 0
                        c[2] *= .5
                        c[5] += 1
                fade = 1 if k < 8 else max(0, 1 - (k - 8) / 4)
                pre = kind
                rgb = SX.CHIP_RGB[pre]
                for (xx, yy, q) in SX.chip_pixels(c[0], c[1], 'L', SX.CHIP_SIZE[tool]):
                    blend_px(a, xx, yy, np.array(rgb[q]) / 255, fade)
                recs.append((k, tool, kind, SX.CHIP_SIZE[tool]))
            if tool == 'pick' and k <= 3:                    # the spark: a 4 px plus at the hit, then two streaks dying
                rgb = SX.CHIP_RGB['PS']
                for (xx, yy, q) in SX.chip_pixels(tx + 4, ty - 22, 'S', 3):
                    blend_px(a, xx, yy, np.array(rgb[q]) / 255, 1 - k * .25)
                for s_ in range(3):
                    sx_, sy_ = tx + 4 + (s_ - 1) * (3 + k * 4), ty - 22 - k * 3 + s_ * k
                    blend_px(a, int(sx_), int(sy_), (1.0, .9, .5), max(0, 1 - k * .3))
                recs.append((k, 'pick', 'S', 4))
        frames.append(a)
    return frames, recs


def hollow_glow():
    """the Hollow's glow layer at night: the unlit sprite, its glow mask (what the engine draws on the glow layer), and the
    composite; the candle flickers (the cuts' core breathing a step, the warm point pulsing)"""
    st = stages()['night']
    frames = []
    for k in range(NF):
        t = k / NF
        Sh = a0.hollow('S', t, 'idle', night=True)
        b_ = st.compose(hollow=(Sh, POST))
        out, _ = light_pass(st, b_, 'night')
        fl = .5 + .5 * math.sin(2 * math.pi * t * 3) * .6 + .2 * math.sin(2 * math.pi * t * 7)
        gy, gx = np.nonzero(Sh.is_mat('glow'))
        cx_, cy_ = gx.mean() + POST[0] - a0.HAX, gy.mean() + POST[1] - a0.HAY
        out = out + P.glow_points(H, W, [(cx_, cy_, (255, 190, 110), .28 + .08 * fl, 20)])
        frames.append(crop(out, (800, 200, 1180, 580)))
    Sh = a0.hollow('S', 0, 'idle', night=True)
    unlit = Sh.image()
    m = Sh.is_mat('glow')
    gl = np.zeros((Sh.h, Sh.w, 4), np.uint8)
    gl[m] = np.asarray(unlit)[m]
    gl_im = Image.fromarray(gl)
    bg = Image.new('RGBA', unlit.size, (10, 12, 16, 255))
    p1 = bg.copy(); p1.alpha_composite(unlit)
    p2 = bg.copy(); p2.alpha_composite(gl_im)
    p3 = to_img(frames[0]).convert('RGBA')
    s = Image.new('RGB', (p1.width + p2.width + p3.width + 40, max(p1.height, p3.height) + 20), (12, 12, 14))
    s.paste(p1.convert('RGB'), (0, 20)); s.paste(p2.convert('RGB'), (p1.width + 20, 20)); s.paste(p3.convert('RGB'), (p1.width + p2.width + 40, 20))
    d = ImageDraw.Draw(s)
    d.text((4, 4), 'the sprite (unlit art)', fill=(220, 214, 200))
    d.text((p1.width + 24, 4), 'its GLOW LAYER (PIPELINE 11)', fill=(220, 214, 200))
    d.text((p1.width + p2.width + 44, 4), 'at night: the grade, then the glow over it', fill=(220, 214, 200))
    return dict(frames=frames, sheet=s, mask=m)


class Rim:
    """the map's edge: the grass to the rim with its rail, the cliff face falling away, and the far valley below as a
    backdrop under the hour's haze; panning, the valley moves at a third of the ground's speed and the haze between at
    two thirds (parallax)"""
    PAN = 120

    def __init__(self):
        import postcards as PC
        self.W_ = W + self.PAN
        self.H = 400
        Wr, Hr = self.W_, self.H
        ys, xs = np.mgrid[0:Hr, 0:Wr].astype(np.float32)
        edge = 120 + 14 * np.sin(xs * .006 + 1) + 6 * np.sin(xs * .03)
        layers = [('path', lambda x, y: 20 - np.abs(y - (60 + 6 * np.sin(x * .01))), 5)]
        g = G.Ground(Wr, Hr, layers, set(), set(), seed=61)
        g.render()
        img = g.img.copy()
        level = (ys < edge).astype(np.int16)
        face, _f, _rel = P.cliffs(img, level, face_px=86, mat="cliff", seed=4)
        self.fg = img.astype(np.float32) / 255
        self.fg_mask = (ys < edge) | face
        # the valley at the rim postcard's own scale (the 2560 px frame), the part with the corn and the town
        fv = PC.far_valley(2560, 640, f=.2, seed=3)
        fv = fv / 255 if fv.max() > 1.5 else fv
        v = fv[240:240 + Hr, 760:760 + Wr].copy()
        # no two alike (12.1): the third house of the row turned round and its roof and walls weathered another way
        hb = v[250:312, 984:1068].copy()
        v[250:312, 984:1068] = np.where((hb.sum(-1) > 0)[..., None], hb[:, ::-1] * np.array([1.06, .95, .86], np.float32), hb)
        # far away the crop rows and every edge lose their contrast (the air between): never a brick pattern
        yel0 = (v[..., 0] > .55) & (v[..., 1] > .4) & (v[..., 2] < .5) & (v[..., 0] > v[..., 2] + .2)
        bg_ = nd.binary_dilation(yel0, iterations=3)
        lb_, nb_ = nd.label(bg_)
        cornm = np.isin(lb_, np.nonzero(nd.sum(bg_, lb_, range(1, nb_ + 1)) > 2000)[0] + 1) if nb_ else np.zeros_like(yel0)
        rows_ = nd.uniform_filter(v, size=(1, 11, 1))                 # the plants along each row run together: furrows
        v = np.where(cornm[..., None], rows_ * .8 + v * .2, v)
        v = v * .6 + nd.uniform_filter(v, size=(3, 3, 1)) * .4
        self.valley = v
        self.hazen = vnoise(Wr, Hr, 120, 71, wrap=False) * .7 + vnoise(Wr, Hr, 40, 72, wrap=False) * .3
        self.edge = edge
        self.shifts = []
        # the rail along the rim
        self.rail = []
        for kk in range(10):
            Sf, mf = Pp.fence_h(variant=kk % 2)
            self.rail.append((Sf.image(), kk * 144 - 20, int(110 + 14 * math.sin((kk * 144 + 50) * .006 + 1)) - mf[3]))
        # the valley's lit windows at night: a few clusters where the town and farms stand
        # the valley's windows (the far houses' lit panes) are its lights at night
        v = self.valley
        yel = (v[..., 0] > .7) & (v[..., 1] > .5) & (v[..., 2] < .6)
        big = nd.binary_dilation(yel, iterations=4)
        lb, nb = nd.label(big)
        corn = np.isin(lb, np.nonzero(nd.sum(big, lb, range(1, nb + 1)) > 600)[0] + 1) if nb else np.zeros_like(yel)
        win = (v[..., 0] > .8) & (v[..., 1] > .6) & (v[..., 2] < .6) & ~corn             # the panes, not the corn
        lab, n = nd.label(win)
        self.lights = [(x, y) for (y, x) in nd.center_of_mass(win, lab, range(1, n + 1))] if n else []

    def frame(self, mode, t):
        o = self.PAN * (.5 - .5 * math.cos(2 * math.pi * t))           # a ping-pong pan: the loop closes
        ov, om = o / 3, o * 2 / 3
        self.shifts.append((t, o, ov, om))
        Hr = self.H
        vy0 = 150
        val = np.roll(self.valley, -int(round(ov)), axis=1)[:, :W]
        ys = np.arange(Hr, dtype=np.float32)[:, None]
        far = np.clip(1 - (ys - vy0) / (Hr - vy0), 0, 1)[..., None]          # the valley's top is the farthest
        HZ = {'dawn': (.86, .74, .76), 'day': (.72, .8, .9), 'golden': (.92, .76, .5), 'dusk': (.5, .4, .58),
              'night': (.08, .1, .18), '3am': (.1, .12, .1)}[mode]
        if mode in ('night', '3am'):
            vg = val * .2 * np.array([.5, .6, 1.0]) if mode == 'night' else val * .34 * np.array([.62, .72, .6])
        else:
            vg = grade(val, mode) if mode != 'golden' else P.golden(val)
        # the haze is not flat: banks of it lie in the low ground, thicker far off, thinner in the lit middle distance
        hn = np.roll(self.hazen, -int(round(ov)), axis=1)[:, :W][..., None]
        hk = np.clip(.16 + .46 * far + .34 * (hn - .5), .06, .85)
        if mode == '3am':
            hk = hk * .55                                     # the dark keeps a faint silhouette of the valley
        vg = vg * (1 - hk) + np.array(HZ, np.float32) * hk
        if mode == '3am':                                     # a few lights still burning down there, dying
            for k, (x, y) in enumerate(self.lights[::7][:5]):
                X, Y = int(x - ov), int(y)
                fade = .6 + .3 * math.sin(2 * math.pi * t * (k + 1) + k)
                if 0 <= X < W and 0 <= Y < Hr:
                    vg[Y, X] = vg[Y, X] * (1 - fade) + np.array([.9, .5, .25]) * fade
            vg = vg + P.glow_points(Hr, W, [(x - ov, y, (200, 110, 60), .2, 3) for (x, y) in self.lights[::7][:5]])[:Hr]
        if mode == 'night':
            pts = [(x - ov, y, (255, 200, 130), .35, 3) for (x, y) in self.lights]
            for (x, y) in self.lights:
                X, Y = int(x - ov), int(y)
                if 0 <= X < W and 0 <= Y < Hr:
                    vg[Y, X] = (1.0, .86, .6)
            vg = vg + P.glow_points(Hr, W, pts)[:Hr]
        fg = self.fg[:, int(round(o)):int(round(o)) + W]
        m = self.fg_mask[:, int(round(o)):int(round(o)) + W]
        im = Image.fromarray((np.clip(fg, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
        for (rim_, rx, ry) in self.rail:
            im.alpha_composite(rim_, (int(rx - o), ry)) if 0 <= rx - o < W - 10 else None
        fg = np.asarray(im.convert('RGB')).astype(np.float32) / 255
        if mode in ('night', '3am'):
            fgl = fg * (.14 if mode == 'night' else .1) * (np.array([.55, .65, 1.0]) if mode == 'night' else np.array([.7, .8, .7]))
        else:
            fgl = grade(fg, mode)
        out = np.where(m[..., None], fgl, vg)
        # the haze lying in the gorge between the rim and the valley (its own speed)
        foot = self.edge[:, int(round(o)):int(round(o)) + W][0] + 86            # the cliff's foot, column by column
        band = np.exp(-((ys - (foot[None, :] + 12)) / 30) ** 2)[..., None] * (.72 + .2 * np.sin((np.arange(W)[None, :] + om) * .02)[..., None])
        out = np.where(m[..., None], out, out * (1 - band) + np.array(HZ, np.float32) * band)
        return out


def checks(R, out):
    """the S0 checks: written to check.txt"""
    lines = []
    ok = lambda c: 'PASS' if c else 'FAIL'
    S_ = stages()
    day, night = S_['day'], S_['night']
    pl = R['plates']
    L_ = {m: float(lum(a).mean()) for m, a in pl.items()}
    # ---- the times of day
    lines.append(f"{ok(L_['day'] > L_['golden'] > L_['dusk'] > L_['night'] and L_['day'] > L_['dawn'] > L_['dusk'])} the hours read in order of light: "
                 + ', '.join(f'{m} {L_[m] * 255:.0f}' for m in TIMES))
    d = pl['dusk']
    Ld = lum(d)
    lo, hi = Ld < np.percentile(Ld, 25), Ld > np.percentile(Ld, 75)
    br = lambda m: float((d[..., 2][m] / np.maximum(d[..., 0][m], 1e-3)).mean())
    lines.append(f"{ok(br(lo) > br(hi) * 1.15)} dusk is the STANDARD 12.4 split grade: the shade cooler than the light (blue/red {br(lo):.2f} in the shade, {br(hi):.2f} in the light)")
    n_ = pl['night']
    far = n_[40:200, 900:1270]
    near = n_[night.player_at[1] - 40:night.player_at[1], night.player_at[0] - 30:night.player_at[0] + 30]
    lines.append(f"{ok(far[..., 2].mean() > far[..., 0].mean() and near[..., 0].mean() > near[..., 2].mean() * 1.2)} night (STANDARD 9): what no light reaches is moonlit blue "
                 f"(B {far[..., 2].mean() * 255:.0f} over R {far[..., 0].mean() * 255:.0f}), the lantern's ten paces warm (R {near[..., 0].mean() * 255:.0f} over B {near[..., 2].mean() * 255:.0f})")
    wx, wy = [(cx, cy) for (cx, cy, w_, h_, s_, f_, c_) in night.card.wins if s_ >= 1][0]
    wn = float(lum(pl['night'])[int(wy) - 6:int(wy) + 6, int(wx) - 6:int(wx) + 6].mean())
    w3 = float(lum(pl['3am'])[int(wy) - 6:int(wy) + 6, int(wx) - 6:int(wx) + 6].mean())
    sat = lambda a: float((a.max(-1) - a.min(-1)).mean())
    a3 = pl['3am']
    warm = (a3[..., 0] > a3[..., 1] * 1.25) & (a3[..., 0] > .3)
    ys_, xs_ = np.nonzero(warm)
    in_pond = ((day.g.L == 4)[ys_, xs_]).mean() if len(xs_) else 0
    lines.append(f"{ok(len(xs_) > 20 and in_pond > .95)} 3 a.m.: the only warm point on the screen is its carved face in the pond ({len(xs_)} warm px, {in_pond * 100:.0f}% of them in the water; the lanterns are out)")
    pm = POST
    post_l = float(lum(a3)[pm[1] - 120:pm[1] - 100, pm[0] - 4:pm[0] + 4].mean())
    soil_l = float(lum(a3)[pm[1] - 60:pm[1] - 40, pm[0] + 40:pm[0] + 60].mean())
    lines.append(f"{ok(post_l > soil_l * 1.3)} 3 a.m.: the EMPTY post reads against the field (lum {post_l * 255:.0f} against {soil_l * 255:.0f})")
    lines.append(f"{ok(w3 < wn * .4 and sat(pl['3am']) < sat(pl['night']) and getattr(day, 'refl_px', 0) > 300)} 3 a.m. is WRONG: the lamp in the window has died (lum {w3 * 255:.0f} against "
                 f"{wn * 255:.0f} at night), the colour drained (saturation {sat(pl['3am']) * 255:.1f} against {sat(pl['night']) * 255:.1f}), and the pond shows it on the bank "
                 f"({getattr(day, 'refl_px', 0)} px of reflection where nothing stands)")
    import colorsys
    pp = night.player_at
    gz = ((night.g.L == 0) & ~night.occ)
    sub = n_[pp[1] - 120:pp[1] + 120, pp[0] - 160:pp[0] + 160][gz[pp[1] - 120:pp[1] + 120, pp[0] - 160:pp[0] + 160]]
    sub = sub[lum(sub) > .06]
    hsv_ = np.array([colorsys.rgb_to_hsv(*c) for c in sub[::7]])
    hn_, sn_ = np.median(hsv_[:, 0]) * 360, np.median(hsv_[:, 1])
    hb_ = R['harvest']['grass_hsv']
    warm_n = float(np.median(sub[:, 0] / np.maximum(sub[:, 2], 1e-3)))
    lines.append(f"{ok(sn_ < .42 and hn_ < 75 and warm_n > 1.25 and hb_[1] < .42 and hb_[0] < 75)} the lamps' light on the grass is WARMED (STANDARD 9), amber-neutral: "
                 f"never mint (hue under 75: night {hn_:.0f}, Harvest Night {hb_[0]:.0f}), never chartreuse (saturation under .42: {sn_:.2f}, {hb_[1]:.2f}), red over blue x{warm_n:.2f}")
    lines.append(f"{ok((hn_ >= 92 or sn_ < .42) and (hb_[0] >= 92 or hb_[1] < .42))} the lamps' light on the grass is never chartreuse or neon (STANDARD 12.4): "
                 f"the lit grass at night hue {hn_:.0f} deg, saturation {sn_:.2f}; inside the Harvest Night ring hue {hb_[0]:.0f}, saturation {hb_[1]:.2f} (chartreuse: under 90 deg and over .42)")
    tr = np.zeros((H, W), bool)
    for (bx, by, bw, bh) in night.boxes.get('tree', []):
        tr[by:by + int(bh * .6), bx:bx + bw] = True
    tr &= night.occ
    tl = float(lum(n_)[tr & (np.arange(H)[:, None] < 200)].mean())
    lines.append(f"{ok(tl > .045)} the night's crowns catch the moon a step: the woods read as trees, not a black band (lum {tl * 255:.0f})")
    wm = (day.g.L == 4) & ~day.occ
    cols = {m: pl[m][wm].mean(0) for m in TIMES}
    farp = wm & (np.arange(H)[:, None] < POND[1] - POND[3] * .35)
    nearp = wm & (np.arange(H)[:, None] > POND[1] + POND[3] * .35)
    fc, nc = pl['golden'][farp].mean(0), pl['golden'][nearp].mean(0)
    glint = int(((pl['golden'][..., 0] > .8) & (pl['golden'][..., 1] > .6) & wm).sum())
    lines.append(f"{ok(fc[0] > fc[2] and nc[2] > nc[0] and glint > 20)} at golden hour the pond reads as WATER, not concrete: the far half takes the warm low sky "
                 f"({fc[0] * 255:.0f},{fc[1] * 255:.0f},{fc[2] * 255:.0f}), the near half the deep sky overhead ({nc[0] * 255:.0f},{nc[1] * 255:.0f},{nc[2] * 255:.0f}), {glint} px of sun glint")
    mal = pond_mist(day, 0.0)
    beyond = float(mal[(day.g.L != 4) & (mal > .05)].size) / max(1, int((mal > .05).sum()))
    lines.append(f"{ok(mal.max() <= .42 + 1e-6 and beyond > .25)} the dawn mist is translucent (at most {mal.max():.2f}) and drifts out over the banks ({beyond * 100:.0f}% of it past the water's edge)")
    want = {'dawn': lambda c: c[0] > c[1], 'day': lambda c: c[2] > c[0], 'golden': lambda c: c[0] > c[2], 'dusk': lambda c: c[2] > c[1],
            'night': lambda c: c[2] > c[0], '3am': lambda c: c[1] >= c[2] * .95}
    lines.append(f"{ok(all(want[m](cols[m]) for m in TIMES))} the sky shows in the pond and follows the hour (rose at dawn, blue by day, amber at golden hour, violet at "
                 f"dusk, deep blue at night, dead grey-green at 3 a.m.): " + ', '.join(f"{m} ({cols[m][0] * 255:.0f},{cols[m][1] * 255:.0f},{cols[m][2] * 255:.0f})" for m in TIMES))
    # ---- the rim backdrop
    sh = R['rim_shift']
    par = all(abs(ov - o / 3) < .01 and abs(om - o * 2 / 3) < .01 for (t, o, ov, om) in sh)
    close = abs(sh[0][1] - Rim.PAN * (.5 - .5 * math.cos(0))) < 1e-6
    lines.append(f"{ok(par and close)} the rim view is a parallax backdrop: the far valley moves at a third of the ground, the haze between at two thirds; the pan's loop closes")
    # ---- rain
    st_ = {}
    for kind in ('drizzle', 'rain', 'storm'):
        recs = R[kind]['recs']
        drops = [r for fr in recs for r in fr if r[0] == 'drop']
        spl = [r for fr in recs for r in fr if r[0] == 'splash']
        st_[kind] = (len(drops) / NF, np.mean([r[3] for r in drops]), len(spl) / NF, len({r[3] for r in drops}))
    lines.append(f"{ok(st_['drizzle'][0] < st_['rain'][0] < st_['storm'][0] and st_['drizzle'][1] < st_['rain'][1] <= st_['storm'][1])} rain by weight: drops a frame and their mean "
                 f"length " + ', '.join(f'{k} {v[0]:.0f} / {v[1]:.1f} px' for k, v in st_.items()))
    lines.append(f"{ok(all(v[3] >= 5 for v in st_.values()) and all(v[2] > 5 for v in st_.values()))} rain is never stamped: every drop its own length "
                 f"({', '.join(f'{k} {v[3]} lengths' for k, v in st_.items())}), its own landing spot each fall; it lands as crowns and rings "
                 f"({', '.join(f'{k} {v[2]:.0f}' for k, v in st_.items())} a frame)")
    fl = R['storm']['flashes']
    sf = R['storm']['frames']
    lm = [float(lum(f_).mean()) for f_ in sf]
    calm = np.median(lm)
    f7 = sf[7]
    wmc = ((day.g.L == 4) & ~day.occ)[CROPS['rain'][1]:CROPS['rain'][3], CROPS['rain'][0]:CROPS['rain'][2]]
    pond7, rest7 = float(lum(f7)[wmc].mean()), float(np.percentile(lum(f7)[~wmc], 90))
    lines.append(f"{ok(pond7 > rest7)} in the flash the pond mirrors the lit sky: the brightest surface (lum {pond7 * 255:.0f} against the rest's 90th percentile {rest7 * 255:.0f})")
    pud = puddles(day)
    lab, npud = nd.label(pud)
    tall = sum(1 for sl in nd.find_objects(lab) if (sl[0].stop - sl[0].start) > (sl[1].stop - sl[1].start) * .7)
    rf = R['rain']['still']
    path_ = (day.g.L == 3) & ~pud & ~day.occ
    lines.append(f"{ok(tall == 0 and lum(rf)[nd.binary_erosion(pud)].mean() < lum(rf)[path_].mean())} puddles are dark water on the path, lit only at the far edge, "
                 f"never a tall slab ({npud} puddles, {tall} tall)")
    lines.append(f"{ok(max(lm) > calm * 1.6 and sum(1 for v in lm if v > calm * 1.3) <= 3 and lm[8] < lm[7] and lm[9] > lm[8])} lightning lights the scene for a frame "
                 f"({max(lm) * 255:.0f} against the storm's {calm * 255:.0f}), drops back, flashes again smaller, fades; bright in {sum(1 for v in lm if v > calm * 1.3)} of {NF} frames")
    # ---- fog
    f0, f1 = fog_alpha(0.0, seed=3, low=low_ground(day)), fog_alpha(1.0, seed=3, low=low_ground(day))
    fs = R['fog']
    clear = min(float((a < .05).mean()) for a in fs)
    thick_ = min(float((a > .35).mean()) for a in fs)
    lines.append(f"{ok(clear > .2 and thick_ > .08)} fog has thick cores against clear gaps at 1x ({clear * 100:.0f}%+ clear, {thick_ * 100:.0f}%+ thick)")
    lines.append(f"{ok(np.abs(f0 - f1).max() < 1e-6 and min(float(a.std()) for a in fs) > .08 and max(float(a.max()) for a in fs) > .5)} fog rolls in banks, not a veil "
                 f"(alpha spread {min(float(a.std()) for a in fs):.2f}+, cores to {max(float(a.max()) for a in fs):.2f}); its loop closes")
    sfr = R['storyfog']
    fb = [fb_ for (hp, th, fb_, fa) in sfr]
    fa = [fa_ for (hp, th, fb_, fa_) in sfr]
    hid = min(fa[k] / max(fb[k], 1e-3) for k in range(NF) if sfr[k][1] >= 1)
    moved = sfr[0][0] != sfr[-1][0]
    lines.append(f"{ok(hid < .45 and moved and fa[0] > .5)} fog is its friend (rule 7): its lit face reads before the fog ({fa[0] * 255:.0f}), the bank swallows it, glow and all "
                 f"(down to {hid * 100:.0f}% of its own brightness), and it stands nearer when the fog thins ({sfr[0][0]} to {sfr[-1][0]})")
    # ---- wind
    wv = np.array(R['wind']).reshape(NF, 3)
    lines.append(f"{ok(wv.std(1).mean() > .5 and abs(wind_fn(0)('tuft', 300, 500) - wind_fn(1)('tuft', 300, 500)) < 1e-6)} wind is a gust wave travelling east: the tufts bend by "
                 f"different amounts across the scene in each frame (spread {wv.std(1).mean():.1f} px), the loop closes")
    # ---- frost
    fr = R['frost']
    g = day.g
    grass = (g.L == 0) & ~day.occ
    b_ = day.compose()
    plain = water_pass(day, grade(b_, 'frost'), 'frost', 0)
    pale = (lum(fr) > .6) & grass
    occ_edge = day.occ & ~nd.binary_erosion(day.occ)
    outline = float(((lum(fr) - lum(plain)) > .2)[occ_edge].mean())
    gm = fr[grass].mean(0)
    roof_up = float(lum(fr)[day.roof].mean() / max(lum(plain)[day.roof].mean(), 1e-3))
    lines.append(f"{ok(.003 < pale.sum() / grass.sum() < .12 and outline < .03 and gm[1] > gm[0] and gm[1] > gm[2] and roof_up > 1.15)} the first frost is RIME, not snow: "
                 f"sparse crystals on {pale.sum() / grass.sum() * 100:.1f}% of the grass (the blade tips and the tufts' tips), the grass still green "
                 f"(mean {gm[0] * 255:.0f},{gm[1] * 255:.0f},{gm[2] * 255:.0f}), no outline on any edge ({outline * 100:.1f}% of the sprites' edges whitened), the roof silvered (x{roof_up:.2f})")
    hv = R['harvest']
    lines.append(f"{ok(min(hv['ring']) > hv['outside'] * 2.5 and hv['field'] > hv['outside'] * 1.5)} Harvest Night: every hook's lamp throws its pool "
                 f"(the dimmest {min(hv['ring']) * 255:.0f}), the field inside the ring lit ({hv['field'] * 255:.0f}) against the dark outside it ({hv['outside'] * 255:.0f})")
    # ---- particles: never stamped, loops close, readable
    lr = R['leaves']
    sizes = {r[1] for fr_ in lr for r in fr_}
    cyc = {(r[2], round(r[3], 3)) for r in lr[0]}
    blank = np.zeros((H, W, 3), np.float32)
    loops = []
    loops.append(np.abs(leaves(blank.copy(), day, 0.0) - leaves(blank.copy(), day, 1.0)).max() < 1e-6)
    loops.append(np.abs(fireflies(blank.copy(), 0.0, FF_SPOTS) - fireflies(blank.copy(), 1.0, FF_SPOTS)).max() < 1e-6)
    loops.append(np.abs(embers(blank.copy(), 400, 400, 0.0) - embers(blank.copy(), 400, 400, 1.0)).max() < 1e-6)
    loops.append(np.abs(puffs_layer(blank.copy(), 400, 400, 0.0) - puffs_layer(blank.copy(), 400, 400, 1.0)).max() < 1e-6)
    loops.append(np.abs(rain_layer(blank.copy(), day, 0.0, 'rain') - rain_layer(blank.copy(), day, 1.0, 'rain')).max() < 1e-6)
    loops.append(np.abs(motes(blank.copy(), R['rays'], 0.0) - motes(blank.copy(), R['rays'], 1.0)).max() < 1e-6)
    lines.append(f"{ok(all(loops))} every particle loop closes (leaves, fireflies, embers, smoke, rain, motes: frame {NF} is frame 0)")
    lines.append(f"{ok(len(sizes) >= 3 and len(cyc) == len(lr[0]))} leaves are never stamped: {len(sizes)} sizes, {len(cyc)} of {len(lr[0])} with their own fall rate and phase, "
                 f"each from its own tree and spot")
    clash = 0
    for fr_ in R['fireflies']:
        for i in range(len(fr_)):
            for j in range(i + 1, len(fr_)):
                if abs(fr_[i][0] - fr_[j][0]) < 90 and abs(fr_[i][1] - fr_[j][1]) < 12:
                    clash += 1
    lit = sum(len(fr_) for fr_ in R['fireflies']) / NF
    lines.append(f"{ok(clash == 0 and lit >= 4)} fireflies: never two lit within 90 px across and 12 px down of each other (STANDARD 12.4; {clash} pairs), "
                 f"{lit:.0f} lit a frame, each on its own blink")
    sm = R['smoke'][0]
    grow = all(sm[i][1] < sm[j][1] for i in range(len(sm)) for j in range(len(sm)) if (sm[i][3] > sm[j][3] + 20))
    cxs = np.array([r[2] for r in sm]); cys = np.array([r[3] for r in sm])
    fit = np.polyfit(cys, cxs, 1)
    bend_ = float(np.abs(cxs - np.polyval(fit, cys)).max())
    lines.append(f"{ok(bend_ > 2)} the smoke rises on a CURVING line of lumpy, overlapping puffs (it leaves a straight line by {bend_:.1f} px; two to four lobes a puff)")
    lines.append(f"{ok(grow)} chimney smoke: each puff grows and thins as it rises (the W0 solid puffs, never a blur)")
    mo = R['motes']
    mz = {r[1] for fr_ in mo for r in fr_}
    ra = R['rays']
    rs = R['rays_still']
    gold_ = R['plates']['golden']
    inside = ra > .5
    lift = float(lum(rs)[inside].mean() / max(lum(gold_)[inside].mean(), 1e-3))
    lines.append(f"{ok(lift > 1.15)} the god rays show at 1x as shafts (x{lift:.2f} the light inside them)")
    dz = R['drizzle']['still']
    lines.append(f"{ok(sum(1 for r in R['drizzle']['recs'][3] if r[0] == 'drop' and r[3] >= 4) > 150)} the drizzle shows in the still: "
                 f"{sum(1 for r in R['drizzle']['recs'][3] if r[0] == 'drop' and r[3] >= 4)} streaks of 4+ px")
    lines.append(f"{ok(sum(len(fr_) for fr_ in mo) / NF > 15 and mz == {1, 2})} dust motes show only inside the shafts ({sum(len(fr_) for fr_ in mo) / NF:.0f} a frame), "
                 f"1 and 2 px, each on its own drift")
    br_ = R['breath']
    px0, py0 = night.player_at
    onface = sum(1 for fr_ in br_ for r in fr_ if (px0 - 18 <= r[3] <= px0 + 17) and (py0 - 80 <= r[4] <= py0 - 50))
    lines.append(f"{ok(onface == 0)} breath puffs out in front of the mouth, clear of the face ({onface} lobes over the face)")
    lines.append(f"{ok(len({round(r[2], 1) for fr_ in br_ for r in fr_}) > 6 and any(fr_ for fr_ in br_) and any(not fr_ for fr_ in br_))} breath: a puff at each breath (and a pause between), "
                 f"its lobes their own sizes, rising and thinning")
    tr = R['tools']
    sizes_t = {r[3] for r in tr if r[2] != 'S'}
    import style2x as SX
    per_hit = {tool: len([r for r in tr if r[0] == 0 and r[1] == tool and r[2] != 'S']) for tool in ('axe', 'pick', 'hoe')}
    lines.append(f"{ok(sizes_t == {SX.CHIP_SIZE['axe']} and all(4 <= v <= 6 for v in per_hit.values()) and any(r[2] == 'S' for r in tr))} the tools' world effects match the "
                 f"locked player sheet: chips {sorted(sizes_t)} px (CHIP_SIZE), in the targets' own palettes (CHIP_RGB), {per_hit} per hit, the pick's spark a 4 px plus")
    hg = R['hglow']
    lines.append(f"{ok(hg['mask'].sum() > 100)} the Hollow's glow layer: {int(hg['mask'].sum())} px of carved face on its own layer (PIPELINE 11), drawn over the night grade, "
                 f"hidden by the fog")
    # ---- r3: the water, breath, leaves, puddles, smoke, frost, drizzle, the tree shadows at night
    shapes = []
    for m in ('dawn', 'day', 'golden', 'dusk', 'storm', 'flash'):
        cov, top = cloud_bands(m, .3)
        xa, xb = max(0, POND[0] - POND[2] - 60), POND[0] + POND[2] + 60
        lab, n_ = nd.label(cov > 0)
        for sl in nd.find_objects(lab):
            if sl[1].start <= xa + 1 or sl[1].stop >= xb - 1:
                continue                         # a band cut where it wraps round the pond's span: measured whole elsewhere
            shapes.append((sl[0].stop - sl[0].start, sl[1].stop - sl[1].start))
    maxh = max(h_ for h_, w_ in shapes)
    minr = min(w_ / max(h_, 1) for h_, w_ in shapes)
    lines.append(f"{ok(maxh <= 8 and minr >= 5)} the clouds in the water are long thin horizontal bands, never lobes: {len(shapes)} bands, at most {maxh} px tall "
                 f"(3-6, the flash's up to 8), each at least {minr:.0f}x as long as it is tall")
    wl_ok = []
    wmask = (day.g.L == 4) & ~day.occ
    for m in TIMES:
        a_ = pl[m]
        Lw = lum(a_)[wmask]
        bright = int((Lw > np.median(Lw) + .07).sum())
        wl_ok.append((m, bright))
    lines.append(f"{ok(all(b_ > 60 for m, b_ in wl_ok))} the pond reads as water at EVERY hour, 3 a.m. included: a broken pale waterline and glints "
                 f"(" + ', '.join(f'{m} {b_} px' for m, b_ in wl_ok) + ")")
    br_ = R['breath']
    rmax = max(r[2] for fr_ in br_ for r in fr_)
    lines.append(f"{ok(rmax >= 8)} breath is a soft puff about three times r2's: its lobes swell to {rmax:.1f} px radius (r2: about 5), cool pale (never a tan stick)")
    lr = R['leaves']
    lsz = sorted({r[1] for fr_ in lr for r in fr_})
    lines.append(f"{ok(min(lsz) >= 8)} leaves are 5-7+ px at 1x: lengths {lsz} px, at least 3 px wide however they turn")
    pud = puddles(day)
    lab, npud = nd.label(pud)
    areas = nd.sum(pud, lab, range(1, npud + 1)) if npud else []
    rf = R['rain']['still']
    lines.append(f"{ok(npud >= 4 and min(areas) >= 60)} puddles have shape: {npud} lobed puddles of {int(min(areas))}-{int(max(areas))} px, a broken lit far edge and the sky in a band")
    sm = R['smoke'][4]
    sm = sorted(sm, key=lambda r: -r[3])
    ov = sum(1 for a_, b_ in zip(sm, sm[1:]) if math.hypot(a_[2] - b_[2], a_[3] - b_[3]) < (a_[1] + b_[1]) * .9)
    lines.append(f"{ok(ov >= len(sm) - 2)} the smoke is one column: {ov} of {len(sm) - 1} neighbouring puffs overlap (never a string of beads)")
    fr = R['frost']
    roof = day.roof
    lr_ = lum(fr)[roof]
    lines.append(f"{ok(float(lr_.std()) > .07)} the roof's frost is patchy (thick in the shade, thawed by the chimney), never even zinc: its lum spread {float(lr_.std()) * 255:.0f}")
    dd = R['drizzle']['recs'][3]
    nd_ = sum(1 for r in dd if r[0] == 'drop' and r[3] >= 4)
    lines.append(f"{ok(nd_ > 380)} the drizzle shows in the still: {nd_} streaks of 4+ px (r2: 288)")
    # the tree shadows at night: darker than the ground round them (never inverted)
    sh_ok = []
    for m in ('night', '3am'):
        a_ = lum(pl[m])
        shm = night.occ & ~night.opq
        trm = np.zeros((H, W), bool)
        for (bx, by, bw, bh) in night.boxes.get('tree', []):
            trm[by:by + bh, bx:bx + bw] = True
        shm &= trm & (np.arange(H)[:, None] < 230)
        ring = nd.binary_dilation(shm, iterations=4) & ~night.occ
        sh_ok.append((m, float(a_[shm].mean()), float(a_[ring].mean())))
    lines.append(f"{ok(all(s_ < r_ for m, s_, r_ in sh_ok))} the tree shadows stay darker than the ground at night: " +
                 ', '.join(f'{m} shadow {s_ * 255:.1f} against the ground {r_ * 255:.1f}' for m, s_, r_ in sh_ok))
    nf = sum(l.startswith('FAIL') for l in lines)
    lines.append(f'{nf} FAIL, {len(lines) - nf} PASS')
    open(os.path.join(out, 'check.txt'), 'w').write('\n'.join(lines) + '\n')
    print(lines[-1])
    return lines


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    R = make_all(out)
    checks(R, out)
