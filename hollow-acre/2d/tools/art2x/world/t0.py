"""t0: the No. 9 TRAIN style sample (T0) at the game's 2x scale in the approved world style (STANDARD 12), with the player
for scale.

    python3 t0.py [out dir]        (default ../judge/train_t0_full; the lean judge folder is made by t0_pack.py)

The cars follow the approved rebuild plan v6 (tools/n9/rebuild_plan_v6.html, NOTES.md) and the new story (STORY_V2 7):
a car is 18 x 3 tiles (a 1-tile vestibule at each end, 16 tiles of car), the furnished floor 2.5 tiles deep and the last
half tile the cut-away near wall; walkways 0.75 tile or more and always clear; tall things only against the back wall;
one window per section, compartment or cabin; a clerestory strip of deck lights; a heating pipe along the near wall,
number plates, a communication cord, two enamel notices and a vestibule (side doors, steam cock, gangway door) in every
car. Trains run left: the front is on the left and the place numbers rise to the right.

The cars drawn (car numbers and places from the plan's single running sequence):
    car 14  THIRD compartment coach     8 compartments of 1.5 tiles, slatted benches of 4, berths 209-240
    car 13  THIRD open-section sleeper  8 sections + 8 near bays, curtained berths 185-208; berth 197 (E.H.)
    car 30  SECOND coach                6 compartments of 2 tiles, padded benches of 3, places 499-504
    car 50  FIRST sleeper               5 cabins of 2.5 tiles (sofa-berth, armchair, washstand), cabins 598-602
    car 56  FIRST dining car            kitchen 2.6 tiles, pantry 1.85 tiles, 6 bays: 36 seats, white cloths, silver
    car 4   MAIL and sorting car        letter cases, sorting table, pouch racks, the catcher arm, the dead letters

Furniture is BUILT IN 3D AT ONE VOXEL A PIXEL and seen exactly as the game sees everything (screen x = x, screen y =
z - h: tops seen whole, fronts facing the camera, the side faces edge-on), so a bench across the car shows its iron end
frame at the aisle end, its slatted seat and raked back running up the screen, and every piece occludes the next one
correctly. Each piece is split into layers (the body, then the sitters, then the parts nearer the camera) so people sit
IN the seats. Every seat lists its sit points; every berth its lie point.
"""
import os, sys, math, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk import Sprite, RAMPS, hx, poly, ellipse, soft_ellipse, hash2, shifted_ramp, vnoise, poisson
import int2x as I            # noqa: registers the interior ramps (brass, enamel, linen, castiron, plush...)
import i0

T = 64
OUT = os.path.join(HERE, '..', 'judge', 'train_t0_full')

for k, v in {
    # THIRD: 6-8 browns, grey and buff; iron and enamel
    'matchb': ['#170f0a', '#2f2117', '#493424', '#634832', '#7e5f43', '#9a7a58'],      # varnished matchboard, darkened
    'board3': ['#141210', '#29231d', '#3f362c', '#56493a', '#6e5f4b', '#89785f'],      # bare floorboards, grey-brown
    'slat3': ['#1a110a', '#352417', '#523a25', '#715236', '#916c48', '#b08b62'],       # the bench slats, the seat plane pale
    'soot': ['#121110', '#26231e', '#3c372f', '#544d41', '#6d6554', '#887e69'],         # a sooted buff ceiling
    'buff': ['#1a1610', '#36301f', '#544b33', '#736848', '#93875f', '#b2a67c'],          # buff cotton, sacking
    'blank3': ['#121216', '#24242a', '#36363c', '#4a4a4e', '#605e60', '#7a7676'],        # a grey Company blanket
    'cur3a': ['#16120c', '#30281a', '#4c4029', '#6a5a3a', '#88764e', '#a69566'],         # striped cotton: the buff
    'cur3b': ['#120e0c', '#261c16', '#3a2a20', '#4e3a2b', '#644c38', '#7c6048'],         # and the brown stripe
    # SECOND: plus bottle green and brass
    'teak': ['#160b05', '#2e180b', '#4a2813', '#683b1c', '#865129', '#a26a39'],
    'bgreen': ['#07100b', '#0e2016', '#163222', '#20462f', '#2d5d40', '#417857'],
    'cream2': ['#1a1812', '#383324', '#5a5239', '#7f7451', '#a2966b', '#c2b68a'],
    'lino': ['#160e0b', '#2e1d15', '#47301f', '#61422a', '#7b5636', '#966d45'],
    'moq2': ['#08120c', '#112419', '#1b3826', '#274e35', '#356646', '#4c805c'],         # green plush moquette
    # FIRST: plus claret and gold
    'mahog': ['#130608', '#290d0e', '#431714', '#5f241b', '#7c3426', '#994836'],
    'claret': ['#150409', '#300912', '#4e101c', '#701a27', '#922a33', '#b04446'],
    'gold': ['#2a1a04', '#573808', '#896012', '#b48a22', '#d8b23c', '#f4d878'],
    'etched': ['#1a1e22', '#363e44', '#5a6468', '#83908e', '#acb6b0', '#d6ddd4'],
    'carpet1': ['#120408', '#26090f', '#3e1018', '#571a22', '#70262d', '#8a353a'],
    'tlinen': ['#26262c', '#4e5056', '#7c7c80', '#a8a6a2', '#cecac0', '#eeeadc'],      # white table linen
    'silver': ['#16181c', '#33373d', '#5a6066', '#888e94', '#b4babe', '#e0e4e6'],
    # MAIL
    'rpo': ['#0f110f', '#20251e', '#343b2f', '#495140', '#5f6853', '#79826a'],          # Post Office drab plank
    'oak': ['#1a120a', '#35271a', '#53402c', '#715a3f', '#907652', '#ae9369'],          # letter cases, sorting table
    'sack': ['#15130e', '#2d291e', '#48412f', '#645b43', '#817659', '#9d9372'],          # canvas mail sacks
    'letter': ['#2a2620', '#4e483c', '#7a7260', '#a49a84', '#c8bea6', '#e6dec6'],
    # the car body outside (Company maroon) and the night glass
    'livery': ['#12060a', '#260b12', '#3e121a', '#561c22', '#6e282c', '#88383a'],
    'yline': ['#2a2008', '#5a4410', '#8c6c1c', '#b89430', '#d8b84c', '#f0d878'],
    'flame': ['#4a1c06', '#9a4a10', '#e08a24', '#ffc050', '#ffe49a', '#fffbe8'],
    'skin2': ['#2a140e', '#5a2e20', '#8a4c34', '#b46e4c', '#d89470', '#f0b894'],
    # hair, chosen to stand apart from the panels behind in greyscale
    'hblack': ['#060506', '#0e0c0e', '#181418', '#221e22', '#2e2a30', '#403a42'],
    'hflax': ['#2a2010', '#5c4a26', '#8e7644', '#b89e62', '#d6be82', '#ecdcaa'],
    'hauburn': ['#1c0806', '#401408', '#6c240e', '#94381a', '#b85428', '#d0743c'],
    'hwhite': ['#3a3a40', '#6c6c72', '#9c9c9e', '#c2c0bc', '#dedcd6', '#f2f0e8'],
    'hgrey': ['#1c1c1e', '#3c3c40', '#626266', '#8a8a8c', '#acacaa', '#cac8c2'],
    'hgold': ['#2a1806', '#5a3810', '#8c5c1c', '#b8822e', '#d8a646', '#eec874'],
}.items():
    RAMPS[k] = [hx(c) for c in v]

# ---------------------------------------------------------------- the car's frame (art px at 2x)
CT = 18                    # tiles long
L = CT * T                 # 1152 px
DEPTH = 160                # the furnished floor, 2.5 tiles
NW = 32                    # the near wall's cut band, half a tile
WALL = 124                 # the back wall's face: floor to cornice
UP = 170                   # the back wall, the deck, the clerestory and the roof's band above the floor line
SILL, GTOP = 46, 98        # the window glass (the plan's 21 and 49 px at 1x, raised 2 px for the waist rail)
M, END, GW = 18, 14, 22    # margin, the end walls' band, the gangway bellows beyond
CW = L + 2 * (M + END + GW)
CH = M + UP + DEPTH + NW + M
FX0 = M + GW + END         # screen x of the car's x = 0 (the front vestibule's left)
FY0 = M + UP               # screen y of the floor line (the back wall's foot)


def R_(x, y, x0, y0, x1, y1):
    return (x >= x0) & (x < x1) & (y >= y0) & (y < y1)


def sx(x):
    return FX0 + x


def sy(z, h=0):
    return FY0 + z - h


# ---------------------------------------------------------------- pieces built in 3D, one voxel a pixel
class Vox:
    """a piece in 3D: x along the car (right), z toward the camera (down the screen), h up; seen with screen x = x and
    screen y = z - h. The visible face at a pixel is the voxel nearest the camera (the largest z + h); it shows its top
    step if nothing is above it, else its front step. A left edge open to the light is a step lighter, a right edge a
    step darker, a foot a step darker. Parts are layers: part 0 the body, higher parts nearer things split off so a
    sitter can be drawn between them."""

    def __init__(self, W, D, H):
        self.W, self.D, self.H = int(W), int(D), int(H)
        sh = (self.W, self.D, self.H)
        self.m = np.full(sh, -1, np.int16)
        self.tp = np.zeros(sh, np.int8)
        self.fr = np.zeros(sh, np.int8)
        self.pt = np.zeros(sh, np.int8)
        self.mats = []
        x, z, h = np.ogrid[0:self.W, 0:self.D, 0:self.H]
        self.x, self.z, self.h = x + .5, z + .5, h + .5

    def mid(self, name):
        if name not in self.mats:
            self.mats.append(name)
        return self.mats.index(name)

    def put(self, mask, mat, top, front=None, part=0):
        sh = self.m.shape
        mask = np.broadcast_to(mask, sh)
        if not mask.any():
            return mask
        self.m[mask] = self.mid(mat)
        self.tp[mask] = np.broadcast_to(np.asarray(top, np.int8), sh)[mask]
        self.fr[mask] = np.broadcast_to(np.asarray(top if front is None else front, np.int8), sh)[mask]
        self.pt[mask] = part
        return mask

    def rng(self, x0, x1, z0, z1, h0, h1):
        return ((self.x >= x0) & (self.x < x1)) & ((self.z >= z0) & (self.z < z1)) & ((self.h >= h0) & (self.h < h1))

    def box(self, x0, x1, z0, z1, h0, h1, mat, top=4, front=3, part=0):
        return self.put(self.rng(x0, x1, z0, z1, h0, h1), mat, top, front, part)

    def cut(self, mask):
        self.m[np.broadcast_to(mask, self.m.shape)] = -1

    def render(self, contour=True):
        """the piece's picture: a Sprite (W x D+H), with arrays key (z + h of the visible voxel), part and top (face)"""
        W, D, H = self.W, self.D, self.H
        xs, zs, hs = np.nonzero(self.m >= 0)
        mm = self.m[xs, zs, hs]
        above = np.ones(len(xs), bool)
        k = hs < H - 1
        above[k] = self.m[xs[k], zs[k], hs[k] + 1] < 0
        st = np.where(above, self.tp[xs, zs, hs], self.fr[xs, zs, hs]).astype(np.int16)
        lft = np.ones(len(xs), bool)
        k = xs > 0
        lft[k] = self.m[xs[k] - 1, zs[k], hs[k]] < 0
        rgt = np.ones(len(xs), bool)
        k = xs < W - 1
        rgt[k] = self.m[xs[k] + 1, zs[k], hs[k]] < 0
        bck = np.ones(len(xs), bool)
        k = zs > 0
        bck[k] = self.m[xs[k], zs[k] - 1, hs[k]] < 0
        live = st >= 2                                   # details drawn dark keep their step
        st = np.where(live & above & (lft | bck), st + 1, st)
        st = np.where(live & ~above & rgt, st - 1, st)
        st = np.where(live & ~above & (hs < 2), st - 1, st)
        st = np.clip(st, 0, 5)
        Y = zs - hs + (H - 1)
        key = zs + hs
        o = np.argsort(key, kind='stable')
        S = Sprite(W, D + H)
        S.mats = list(self.mats)
        S.mat[Y[o], xs[o]] = mm[o]
        S.st[Y[o], xs[o]] = st[o]
        KEY = np.full((D + H, W), -1, np.int32)
        KEY[Y[o], xs[o]] = key[o]
        PART = np.full((D + H, W), -1, np.int8)
        PART[Y[o], xs[o]] = self.pt[xs, zs, hs][o]
        TOP = np.zeros((D + H, W), bool)
        TOP[Y[o], xs[o]] = above[o]
        for _ in range(2):                         # no dither: a steep curve's top/front alternation is flattened
            st_ = S.st.astype(np.int16)
            m_ = S.mat
            up, dn = np.roll(st_, 1, 0), np.roll(st_, -1, 0)
            lf, rt = np.roll(st_, 1, 1), np.roll(st_, -1, 1)
            same = (np.roll(m_, 1, 0) == m_) & (np.roll(m_, -1, 0) == m_) & (np.roll(m_, 1, 1) == m_) & (np.roll(m_, -1, 1) == m_)
            iso = same & (m_ >= 0) & (up == dn) & (lf == rt) & (up == lf) & (up != st_)
            S.st[iso] = up[iso]
            iso2 = same & (m_ >= 0) & (((up == dn) & (up != st_) & (lf == st_) & (rt == st_)) == False) & \
                   (((up == dn) & (lf == rt) & (up != lf)))                  # a true 1-px checker: take the larger tone
            S.st[iso2] = np.maximum(up, lf)[iso2]
        if contour:
            # where a nearer surface overlaps a farther one by more than a few px of depth: a dark line on the near edge
            A = KEY >= 0
            for (dy, dx) in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nb = np.roll(np.roll(KEY, dy, 0), dx, 1)
                e = A & (nb >= 0) & (KEY - nb > 7)
                S.st[e] = np.minimum(S.st[e], 1)
        S.outline(lit_step=None)
        S.key, S.part, S.top = KEY, PART, TOP
        return S


def split(S, parts):
    """the layers of a rendered piece: one Sprite per list of part ids"""
    out = []
    for ps in parts:
        L_ = Sprite(S.w, S.h)
        L_.mats = list(S.mats)
        m = np.isin(S.part, ps) & (S.mat >= 0)
        L_.mat[m] = S.mat[m]
        L_.st[m] = S.st[m]
        out.append(L_)
    return out


class Piece:
    """a placed piece: its layers with their sort keys (screen y), at car coords (x, z) of its (0, 0) floor corner"""

    def __init__(self, V, x, z, layers=((0,),), sorts=None, name='piece', shadow=True, contour=True):
        self.S = V.render(contour=contour)
        self.V = V
        self.x, self.z = x, z
        self.X0, self.Y0 = sx(x), sy(z, V.H - 1)
        self.layers = split(self.S, layers) if len(layers) > 1 or layers[0] != (0,) else [self.S]
        if sorts is None:
            sorts = [sy(z + V.D)] * len(self.layers)
        self.sorts = sorts
        self.name = name
        self.shadow = shadow
        self.seats = []          # (x, z, h_seat, facing) in car coords
        self.lies = []
        self.lips = [(x + xe, z + z0, z + z1, sg) for (xe, z0, z1, sg) in getattr(V, 'lip', [])]


def vox_piece(V, x, z, name, layers=((0,),), sorts=None, **kw):
    return Piece(V, x, z, layers, sorts, name, **kw)


# ---------------------------------------------------------------- tiny pixel numerals for plates (3 x 5)
DIG = {'0': ['111', '101', '101', '101', '111'], '1': ['010', '110', '010', '010', '111'], '2': ['111', '001', '111', '100', '111'],
       '3': ['111', '001', '011', '001', '111'], '4': ['101', '101', '111', '001', '001'], '5': ['111', '100', '111', '001', '111'],
       '6': ['111', '100', '111', '101', '111'], '7': ['111', '001', '010', '010', '010'], '8': ['111', '101', '111', '101', '111'],
       '9': ['111', '101', '111', '001', '111'], 'E': ['111', '100', '110', '100', '111'], 'H': ['101', '101', '111', '101', '101'],
       '.': ['000', '000', '000', '000', '010'], ' ': ['000', '000', '000', '000', '000'], '-': ['000', '000', '111', '000', '000'],
       'N': ['101', '111', '111', '111', '101'], 'O': ['111', '101', '101', '101', '111'], 'C': ['111', '100', '100', '100', '111'],
       'A': ['010', '101', '111', '101', '101'], 'R': ['110', '101', '110', '101', '101'], 'D': ['110', '101', '101', '101', '110'],
       'L': ['100', '100', '100', '100', '111'], 'T': ['111', '010', '010', '010', '010'], 'I': ['111', '010', '010', '010', '111'],
       'S': ['111', '100', '111', '001', '111'], 'U': ['101', '101', '101', '101', '111'], 'V': ['101', '101', '101', '101', '010'],
       'M': ['101', '111', '111', '101', '101'], 'P': ['111', '101', '111', '100', '100'], 'Y': ['101', '101', '010', '010', '010'],
       'G': ['111', '100', '101', '101', '111'], 'K': ['101', '110', '100', '110', '101'], 'B': ['110', '101', '110', '101', '110'],
       'F': ['111', '100', '110', '100', '100'], 'W': ['101', '101', '111', '111', '101'], '/': ['001', '001', '010', '100', '100'],
       '·': ['000', '000', '010', '000', '000'], 'X': ['101', '101', '010', '101', '101'], '&': ['010', '100', '010', '101', '011']}


def text_mask(s, scale=1):
    w = len(s) * 4 - 1
    m = np.zeros((5, max(w, 1)), bool)
    for i, ch in enumerate(s):
        g = DIG.get(ch.upper(), DIG[' '])
        for r in range(5):
            for c in range(3):
                if g[r][c] == '1':
                    m[r, i * 4 + c] = True
    if scale > 1:
        m = np.kron(m, np.ones((scale, scale), bool))
    return m


def stamp_text(S, s, x0, y0, mat, step):
    m = text_mask(s)
    for (r, c) in zip(*np.nonzero(m)):
        S.px(int(x0 + c), int(y0 + r), mat, step)


def vox_text(V, s, x0, z, h0, mat, step, part=0):
    """raised characters on a front face at depth z, their bottom row at height h0"""
    m = text_mask(s)
    for (r, c) in zip(*np.nonzero(m)):
        V.box(x0 + c, x0 + c + 1, z, z + 1, h0 + 4 - r, h0 + 5 - r, mat, step, step, part)


# ---------------------------------------------------------------- people: the style-2 frames, varied for passengers
_FCACHE = {}
_orig_frame = i0.frame


def _hsv(a):
    rgb = a[..., :3].astype(np.float32) / 255
    mx, mn = rgb.max(-1), rgb.min(-1)
    d = mx - mn + 1e-6
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    s = np.where(mx > 0, d / (mx + 1e-6), 0)
    return h, s, mx


COATS = [('cloth', 'wool brown'), ('blank3', 'grey'), ('iron', 'black'), ('cur3b', 'brown'), ('bgreen', 'green'),
         ('livery', 'maroon'), ('buff', 'buff'), ('quiltb', 'navy')]


def variant_frame(look, pose, facing, v):
    """a passenger: the look's frame dressed for 1905: the top a coat or a blouse in period colours with long sleeves
    (the arms and any bare midriff covered), the trousers or skirt dark, grey hair for the old ones, and a hat.
    v = (coat ramp, trouser ramp, grey hair, hat kind)"""
    key = (look, pose, facing, v)
    if key in _FCACHE:
        return _FCACHE[key]
    im = _orig_frame(look, pose, facing)
    if v is None:
        return im
    a = np.asarray(im).copy()
    coat, trou, grey, hat = v[:4]
    hair_r = v[4] if len(v) > 4 else None
    skin_t = v[5] if len(v) > 5 else None
    beard = v[6] if len(v) > 6 else None
    htone = v[7] if len(v) > 7 else None                               # the hat's tone, set against the panel behind
    op = a[..., 3] > 0
    hh, ss, vv = _hsv(a)
    lumv = (a[..., :3].astype(np.float32) @ np.array([.3, .55, .15])) / 255
    rows = np.arange(a.shape[0])[:, None].repeat(a.shape[1], 1)
    skin = (hh > 5) & (hh < 40) & (ss > .2) & (ss < .66) & (vv > .74)
    dark = lumv < .09
    eye = (a[..., 2].astype(int) > a[..., 0].astype(int) + 15) & (rows > 44) & (rows < 62)

    def remap(m, ramp, lo=.08, hi=.62, shift=0):
        Rr = np.array(RAMPS[ramp], np.uint8)
        idx = np.clip(((lumv - lo) / (hi - lo) * 5).round().astype(int) + shift, 1, 5)
        a[m, :3] = Rr[idx[m]]
    remap(op & (rows >= 70) & (rows < 101) & ~skin & ~dark, coat)
    sleeve = op & skin & (rows >= 75) & (rows < 95)                      # long sleeves, no bare midriff
    Rr = np.array(RAMPS[coat], np.uint8)
    a[sleeve, :3] = Rr[np.where(lumv[sleeve] > .45, 3, 2)]
    if trou:
        blue = (hh > 180) & (hh < 260) & (ss > .15)
        remap(op & (rows >= 98) & (rows < 122) & blue, trou, shift=-1)
    hairm = op & (rows < 72) & ~skin & ~eye & (lumv >= .09) & ~((rows > 44) & (rows < 62) & (lumv > .7)) & (rows < 74)
    hairm &= ~((rows >= 70) & (hh > 90))                      # (the collar, not the hair)
    if hair_r:
        Rh = np.array(RAMPS[hair_r], np.uint8)
        idx = np.clip(((lumv - .08) / .5 * 5).round().astype(int), 1, 5)
        a[hairm, :3] = Rh[idx[hairm]]
        # a lit rim along the hair's upper-left edge (the lamp or the window behind): dark hair stands off dark wood
        opq = a[..., 3] > 0
        up_ = np.zeros_like(opq); up_[1:] = opq[:-1]
        lf_ = np.zeros_like(opq); lf_[:, 1:] = opq[:, :-1]
        edge_ = hairm & ~(up_ & lf_)
        edge2 = hairm & ~edge_ & (np.roll(edge_, 1, 0) | np.roll(edge_, 1, 1))
        rim = np.array(RAMPS['hgrey' if hair_r == 'hblack' else hair_r], np.uint8)
        a[edge2, :3] = rim[4 if hair_r == 'hblack' else 5]
    if skin_t:
        k_ = {'ruddy': (1.02, .88, .84), 'olive': (.86, .78, .62), 'brown': (.66, .52, .42), 'dark': (.5, .38, .32),
              'fair': (1.04, 1.0, .98)}[skin_t]
        sk = op & skin
        a[sk, :3] = np.clip(a[sk, :3].astype(np.float32) * np.array(k_), 0, 255).astype(np.uint8)
    if beard and hair_r:
        Rh = np.array(RAMPS[hair_r], np.uint8)
        sk = op & skin
        ys_s, xs_s = np.nonzero(sk & (rows < 80))
        if len(ys_s):
            chin = int(np.percentile(ys_s[ys_s < 78], 98)) if (ys_s < 78).any() else 74
            bm = sk & (rows >= chin - (7 if beard == 'full' else 2)) & (rows <= chin)
            if facing in ('E', 'W'):
                cxh = xs_s.mean()
                bm &= ((np.arange(a.shape[1])[None, :] - cxh) * (1 if facing == 'E' else -1)) > -6
            a[bm, :3] = Rh[np.where(rows[bm] % 2 == 0, 2, 3)]
    if hat == 'scarf':                      # a Third woman's headscarf over the hair
        hair = op & (rows < 70) & ~skin & ~dark & ~eye & ~((rows > 44) & (rows < 60) & (lumv > .7))
        sc_ = 'iron' if ((htone == 'dark') if htone else (len(v) > 4 and v[4] == 'hblack')) else ['buff', 'letter'][sum(map(ord, str(v))) % 2]
        Rs = np.array(RAMPS[sc_], np.uint8)
        idx = np.clip((lumv * 7).round().astype(int) + 2, 3, 5) if sc_ != 'iron' else np.clip((lumv * 4).round().astype(int), 1, 2)
        a[hair, :3] = Rs[idx[hair]]
        hat = None
        grey = False
    if grey and not hair_r:
        hair = op & (rows < 66) & ~skin & ~dark & ~eye
        Rg = np.array(RAMPS['letter'], np.uint8)
        idx = np.clip((lumv * 6.5).round().astype(int), 1, 5)
        a[hair, :3] = Rg[idx[hair]]
    if hat:
        ys_, xs_ = np.nonzero(op)
        ty = int(ys_.min())
        cols = xs_[ys_ < ty + 8]
        hx0, hx1 = int(cols.min()), int(cols.max())
        cx = (hx0 + hx1) / 2
        w = (hx1 - hx0) / 2
        dark_ = (htone == 'dark') if htone else hair_r in ('hblack', None)
        ramp = {'cap': 'iron' if dark_ else 'buff', 'bowler': 'iron' if dark_ else 'buff',
                'brim': (['claret', 'quiltb'][sum(map(ord, str(v))) % 2] if dark_ else 'letter'), 'straw': 'straw'}[hat]
        Rr = np.array(RAMPS[ramp], np.uint8)
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
        lo_, hi_, sh_ = (1, 2, -1) if ramp == 'iron' and hat != 'bowler' else ((3, 5, 1) if ramp in ('buff', 'letter', 'straw') else (0, 5, 0))

        def put(m, st):
            st = np.clip((st[m] if np.ndim(st) else np.full(int(m.sum()), st)) + sh_, lo_, hi_)
            a[m, :3] = Rr[st]
            a[m, 3] = 255
        if hat == 'cap':                    # a flat cap: a soft crown over the top of the head, the peak to the front
            crown = (((xx - cx) / (w + 1.5)) ** 2 + ((yy - ty - 6) / 7) ** 2 <= 1) & (yy < ty + 8)
            put(crown, np.where(xx < cx - w * .3, 4, np.where(xx > cx + w * .4, 2, 3)))
            put(crown & (yy >= ty + 7), np.full(a.shape[:2], 1))
            if facing in ('E', 'W'):
                sg = 1 if facing == 'E' else -1
                pk = (np.abs(yy - ty - 7) < 1.2) & ((xx - cx) * sg > w - 2) & ((xx - cx) * sg < w + 6)
                put(pk, np.full(a.shape[:2], 2))
            elif facing == 'S':
                put((np.abs(yy - ty - 8) < 1) & (np.abs(xx - cx) < w - 1), np.full(a.shape[:2], 2))
        elif hat == 'bowler':               # a bowler: a round crown, a narrow curled brim
            crown = (((xx - cx) / (w - 2)) ** 2 + ((yy - ty - 2) / 9) ** 2 <= 1) & (yy < ty + 4)
            put(crown, np.where((xx < cx - 2) & (yy < ty - 1), 3, 2))
            put((np.abs(yy - ty - 4) < 1.2) & (np.abs(xx - cx) < w + 2), np.where(xx < cx, 3, 2))
            put((np.abs(yy - ty - 5.5) < .6) & (np.abs(xx - cx) < w + 2), np.full(a.shape[:2], 1))
        else:                               # a woman's hat: a brim, a low crown, a ribbon and a feather
            brim = (((xx - cx) / (w + 4)) ** 2 + ((yy - ty - 3) / 2.6) ** 2 <= 1)
            crown = (((xx - cx) / (w - 4)) ** 2 + ((yy - ty) / 5) ** 2 <= 1) & (yy < ty + 2)
            put(brim, np.where(xx < cx, 4, 3))
            put((np.abs(yy - ty - 5) < .7) & (np.abs(xx - cx) < w + 3), np.full(a.shape[:2], 1))
            put(crown, np.where(xx < cx - 2, 4, 3))
            put(crown & (yy >= ty) & (yy < ty + 2), np.full(a.shape[:2], 1))
            if hat == 'brim':
                fx = cx + (w - 2) * (1 if facing != 'W' else -1)
                feather = (np.abs(xx - fx - (yy - ty) * .5) < 1.2) & (yy > ty - 9) & (yy < ty)
                a[feather, :3] = np.array(RAMPS['letter'][4], np.uint8)
                a[feather, 3] = 255
    out = Image.fromarray(a, 'RGBA')
    _FCACHE[key] = out
    return out


_CUR = {'v': None}


def _frame(look, pose, facing):
    return variant_frame(look, pose, facing, _CUR['v'])


i0.frame = _frame
_orig_jeans = i0.jeans_colours


def _jeans(im):
    base, shoe = _orig_jeans(im)
    return base, np.array([46, 30, 24], np.float32)


i0.jeans_colours = _jeans
LOOKS = ['m_tee_swept', 'f_crop_bob', 'f_plaid_bob']


def passenger(k, cls='third'):
    """the k-th passenger's look and dress, by class: Third in browns, greys and buff, caps and bonnets; the dearer
    classes in darker cloth and better hats"""
    r = np.random.RandomState(1000 + k)
    look = LOOKS[k % 3]
    if cls == 'third':
        coat = ['cloth', 'blank3', 'cur3b', 'buff', 'iron', 'matchb'][r.randint(6)]
        trou = ['blank3', 'iron', 'cur3b', 'cloth'][r.randint(4)]
        hat = ([None, 'cap', 'cap', 'bowler'] if look == 'm_tee_swept' else ['scarf', 'scarf', 'straw', None])[r.randint(4)]
    elif cls == 'second':
        coat = ['iron', 'quiltb', 'bgreen', 'cloth', 'blank3'][r.randint(5)]
        trou = ['iron', 'blank3', 'quiltb'][r.randint(3)]
        hat = (['bowler', None, 'bowler'] if look == 'm_tee_swept' else ['brim', None, 'brim'])[r.randint(3)]
    else:
        coat = ['iron', 'claret', 'quiltb', 'livery'][r.randint(4)]
        trou = ['iron', 'iron', 'blank3'][r.randint(3)]
        hat = (['bowler', None] if look == 'm_tee_swept' else ['brim', None])[r.randint(2)]
    hairs = {'third': ['hblack', 'hflax', 'hwhite', 'hgrey', 'hgold', 'hblack'],
             'second': ['hblack', 'hflax', 'hgrey', 'hwhite', 'hgold'],
             'first': ['hflax', 'hauburn', 'hwhite', 'hgrey', 'hgold', 'hflax']}[cls if cls in ('second', 'first') else 'third']
    hair = hairs[r.randint(len(hairs))]
    skin = ['fair', None, 'ruddy', 'olive', 'brown', 'dark', None, 'ruddy'][r.randint(8)]
    beard = (['full', 'mous', None, None][r.randint(4)]) if look == 'm_tee_swept' else None
    return look, (coat, trou, hair in ('hgrey', 'hwhite'), hat, hair, skin, beard)


class Crowd:
    """people placed in a car: (kind, img, x0, y0, sort)"""

    def __init__(self):
        self.items = []


def sit_img(look, v, facing, h_seat, feet_dz=0):
    """the player (or a passenger) sitting: an RGBA image and its offset from the hip point (screen), for a seat whose top
    is h_seat above the floor; E and W sit in profile (thighs forward, shins hanging), S faces the camera, N away"""
    _CUR['v'] = v
    Wd, Ht, AX, AY = 60, 110, 30, 104
    info = dict(seat_y=AY - h_seat, hip_x=AX, over=None, facing=facing)
    im, (ox, oy) = i0.sitter(look, facing, info, (Wd, Ht, AX, AY))
    _CUR['v'] = None
    # the canvas's (0, 0) is at (hip_x - AX - ox, floor_y - AY - oy) relative to the hip point's floor (x, floor y)
    return im, (-AX - ox, -AY - oy)


def stand_img(look, v, facing, pose='idle', n=None):
    _CUR['v'] = v
    nm = facing if n is None else f'{facing}{n}'
    im = i0.frame(look, pose, nm)
    _CUR['v'] = None
    return im


def lie_head(look, v, rot=0):
    _CUR['v'] = v
    h = i0.sleeper_head(look)
    _CUR['v'] = None
    if rot:
        h = Image.fromarray(np.rot90(np.asarray(h), rot).copy(), 'RGBA')
    return h


# ---------------------------------------------------------------- the classes: what each one's shell is made of
CLASS = {
    'third':  dict(floor='boards', wall='matchb', dado='matchb', frieze='matchb', trim='matchb', deck='soot', cler='plain',
                   metal='iron', glass_w=46, lining=None, runner=None, curtain=None),
    'sleep3': dict(floor='boards', wall='matchb', dado='matchb', frieze='matchb', trim='matchb', deck='soot', cler='plain',
                   metal='iron', glass_w=46, lining=None, runner=None, curtain=None),
    'second': dict(floor='lino', wall='cream2', dado='bgreen', frieze='cream2', trim='teak', deck='cream2', cler='vent',
                   metal='brass', glass_w=58, lining='yline', runner='moq2', curtain='blind'),
    'first':  dict(floor='carpet', wall='mahog', dado='mahog', frieze='mahog', trim='mahog', deck='cream2', cler='amber',
                   metal='brass', glass_w=66, lining='gold', runner='claret', curtain='velvet'),
    'dining': dict(floor='carpet', wall='mahog', dado='mahog', frieze='mahog', trim='mahog', deck='cream2', cler='amber',
                   metal='brass', glass_w=60, lining='gold', runner=None, curtain='velvet'),
    'mail':   dict(floor='boards', wall='rpo', dado='rpo', frieze='rpo', trim='oak', deck='soot', cler='plain',
                   metal='iron', glass_w=30, lining=None, runner=None, curtain=None),
}


class Car:
    """one car: its class, its number, its windows (car x of each window's centre), its pieces, people and lamps"""

    def __init__(self, cls, number, title, seed=0):
        self.cls, self.number, self.title, self.seed = cls, number, title, seed
        self.K = CLASS[cls]
        self.windows = []          # (x centre, glass width, kind)
        self.near_windows = []     # x centres of the near wall's windows
        self.deck_lights = None
        self.pieces = []
        self.people = []           # (img, X0, Y0, sort, name)
        self.decals = []           # (img, X0, Y0) drawn on the floor before the pieces
        self.walls = []            # 2D wall decals (img, X0, Y0) drawn on the back wall
        self.lamps = []            # dict(x, z, h, lit, focal, bay=(x0, x1), r, col, glass=[(X, Y)...])
        self.walk = []             # walkways (x0, x1, z0, z1), car coords: nothing may stand on them
        self.seats = []            # sit points (x, z, h, facing, piece name)
        self.lies = []             # lie points (x, z, h, piece name)
        self.notes = []
        self.door_gap = (56, 112)  # the gangway door's z range in the end walls
        self.wornlane = None
        self.blinds_down = set()   # windows with the blind down (night)
        self._heads = []

    # ------------------------------------------------------------ the shell
    def shell(self, night=False):
        K = self.K
        S = Sprite(CW, CH)
        x, y = S.grid()
        X = x - FX0                                     # car x
        Hh = FY0 - y                                    # height above the floor line on the back wall
        Z = y - FY0                                     # depth on the floor
        rng = np.random.RandomState(self.seed)
        inside = (X >= 0) & (X < L)
        vest = inside & ((X < T) | (X >= L - T))
        body = inside & ~vest
        floor = inside & (Z >= 0) & (Z < DEPTH)
        # ---- the floor
        if K['floor'] == 'boards':
            BH = 10
            bi = (Z // BH).astype(int)
            off = (hash2(bi, np.zeros_like(bi), self.seed + 1) * 300).astype(int)
            seglen = 150 + (hash2(bi, np.ones_like(bi), self.seed + 2) * 140).astype(int)
            seg = ((X + off) // seglen).astype(int)
            tone = hash2(bi, seg, self.seed + 3)
            st = np.where(tone > .82, 4, np.where(tone < .14, 2, 3))
            by = Z % BH
            st = np.where(by < 1, np.minimum(st + 1, 5), st)
            st = np.where(by >= BH - 1, 1, st)
            st = np.where((((X + off) % seglen) < 1) & (by < BH - 1), 1, st)
            S.put(floor & body, 'board3', st)
            grit = floor & body & (hash2(X.astype(int), Z.astype(int), self.seed + 4) > .985)
            S.put(grit, 'board3', 1)
            nails = floor & body & ((((X + off) % seglen) > 4) & (((X + off) % seglen) < 6)) & (by > 3) & (by < 5)
            S.put(nails, 'board3', 1)
            if self.wornlane is not None:                # the lane the feet have worn pale and smooth
                z0, z1 = self.wornlane
                d = np.abs(Z - (z0 + z1) / 2) / ((z1 - z0) / 2)
                grain = hash2(((X + off) // 26).astype(int), (Z // 2).astype(int), self.seed + 9)
                lane = floor & body & (grain < np.clip(1.25 - d, 0, 1)) & (st > 1)
                S.put(lane, 'board3', np.clip(st + 1, 2, 5))
        elif K['floor'] == 'lino':
            q = ((X // 8) + (Z // 8)) % 2 == 0
            st = np.where(q, 3, 3)
            st = np.where(((X % 16) < 1) | ((Z % 16) < 1), 2, st)
            st = np.where((((X + 8) % 16) < 2) & (((Z + 8) % 16) < 2), 4, st)
            S.put(floor & body, 'lino', st)
        else:
            u, v = (X % 24) - 12, (Z % 24) - 12
            dia = (np.abs(u) + np.abs(v)) < 7
            dot = (np.abs(u) + np.abs(v)) < 2
            st = np.where(dia, 3, 2)
            st = np.where(dot, 4, st)
            st = np.where((np.abs(np.abs(u) + np.abs(v) - 9) < .8), 1, st)
            S.put(floor & body, 'carpet1', st)
            S.put(floor & body & (dot & ((X // 24 + Z // 24) % 2 == 0)), 'gold', 2)
            bord = floor & body & ((Z < 8) | (Z >= DEPTH - 8))
            S.put(bord, 'carpet1', np.where((Z == 2) | (Z == DEPTH - 3), 4, 1))
        for (zx0, zx1, zz0, zz1, kind) in getattr(self, 'floor_zones', []):
            zm = floor & (X >= zx0) & (X < zx1) & (Z >= zz0) & (Z < zz1)
            if kind == 'tiles':
                q = (((X // 10) + (Z // 10)) % 2 == 0)
                S.put(zm, 'enamel', np.where(((X % 10) < 1) | ((Z % 10) < 1), 2, np.where(q, 4, 3)))
            elif kind == 'boards':
                S.put(zm, 'board3', np.where((Z % 10) < 1, 1, np.where(((X + (Z // 10) * 37) % 140) < 1, 1, 3)))
        if K['runner'] and self.wornlane is not None:
            z0, z1 = self.wornlane
            rn = floor & body & (Z >= z0 + 4) & (Z < z1 - 4)
            motif = (((X + 24) % 48) < 2) & (np.abs(Z - (z0 + z1) / 2) < 2)
            S.put(rn, K['runner'], np.where((Z < z0 + 6) | (Z >= z1 - 6), 4, np.where(motif, 4, 3)))
            S.put(floor & body & ((np.abs(Z - (z0 + 7)) < .6) | (np.abs(Z - (z1 - 8)) < .6)), 'gold' if K['lining'] == 'gold' else 'brass', 3)
        # the vestibules' floors: iron chequer plate
        vf = floor & vest
        u, v = (X % 10), (Z % 10)
        chq = ((np.abs(u - 5) + np.abs(v - 5)) < 2.2) & (((X // 10 + Z // 10) % 2) == 0)
        S.put(vf, 'iron', np.where(chq, 4, 2))
        S.put(vf & ((Z % 10) < 1), 'iron', 1)
        # ---- the back wall's face: dado, waist rail, the window zone, the window head, frieze, cornice
        face = inside & (Hh >= 0) & (Hh < WALL)
        wall = K['wall']
        if wall == 'matchb':
            bx = X % 8
            wst = np.where(bx < 1, 1, np.where(bx < 2, 4, 3))
            tone = hash2((X // 8).astype(int), np.zeros_like(X, dtype=int), self.seed + 7)
            wst = np.where((tone > .8) & (wst == 3), 4, np.where((tone < .15) & (wst == 3), 2, wst))
            S.put(face, 'matchb', wst)
            soot = face & (vnoise(CW, CH, 30, self.seed + 8, wrap=False) * np.clip((Hh - 60) / 60, 0, 1) > .45)
            S.put(soot, 'matchb', np.maximum(wst - 1, 1))
        elif wall == 'rpo':
            bx = X % 12
            S.put(face, 'rpo', np.where(bx < 1, 1, np.where(bx < 2, 4, 3)))
        elif wall == 'cream2':
            S.put(face, 'cream2', 3)
        else:
            S.put(face, 'mahog', 3)
        # the dado (below the sill) as the class's panels
        dado = face & (Hh < SILL - 6)
        if K['dado'] == 'bgreen':
            pw = 40
            u = (X % pw)
            pan = dado & (u > 4) & (u < pw - 4) & (Hh > 10) & (Hh < SILL - 12)
            S.put(dado, 'bgreen', 2)
            S.put(pan, 'bgreen', 3)
            S.put(dado & ((np.abs(u - 4.5) < .6) | (np.abs(Hh - (SILL - 12.5)) < .6)) & ~pan.astype(bool) & (Hh > 9) & (Hh < SILL - 11), 'brass', 3)
            S.put(pan & ((np.abs(u - 5.5) < .6) | (np.abs(Hh - (SILL - 13.5)) < .6)), 'bgreen', 4)
        elif K['dado'] == 'mahog':
            pw = 44
            u = (X % pw)
            pan = dado & (u > 5) & (u < pw - 5) & (Hh > 10) & (Hh < SILL - 12)
            S.put(dado, 'mahog', 2)
            inner = pan & (u > 8) & (u < pw - 8) & (Hh > 13) & (Hh < SILL - 15)
            S.put(pan, 'mahog', np.where((u < 7) | (Hh > SILL - 14), 4, np.where((u > pw - 7) | (Hh < 12), 1, 3)))
            S.put(inner, 'mahog', np.where(((X * 3 + Hh * 7) % 17) < 2, 4, 3))
            S.put(dado & (np.abs(Hh - (SILL - 9)) < .6), 'gold', 3)
        # skirting and the contact line
        S.put(face & (Hh < 7), K['trim'], np.where(Hh > 5, 4, 2))
        S.put(face & (Hh < 1.2), 'band', 1)
        # the waist rail / sill
        S.put(face & (Hh >= SILL - 6) & (Hh < SILL), K['trim'], np.where(Hh >= SILL - 2, 5, np.where(Hh < SILL - 5, 2, 3)))
        # the frieze above the windows and the cornice
        fz = face & (Hh >= GTOP + 6) & (Hh < WALL - 6)
        if K['frieze'] == 'cream2':
            S.put(fz, 'cream2', 4)
            S.put(fz & (np.abs(Hh - (GTOP + 12)) < .6), 'bgreen', 2)
            S.put(fz & (np.abs(Hh - (WALL - 10)) < .6), 'brass', 3)
        elif K['frieze'] == 'mahog':
            S.put(fz, 'mahog', 2)
            S.put(fz & (((X + Hh * 2) % 14) < 2) & (Hh > GTOP + 9) & (Hh < WALL - 9), 'mahog', 4)       # carving
            S.put(fz & ((np.abs(Hh - (GTOP + 8)) < .6) | (np.abs(Hh - (WALL - 8)) < .6)), 'gold', 4)
        S.put(face & (Hh >= WALL - 6), K['trim'], np.where(Hh >= WALL - 2, 4, np.where(Hh < WALL - 5, 1, 3)))
        S.put(face & (Hh >= GTOP) & (Hh < GTOP + 6), K['trim'], np.where(Hh >= GTOP + 4, 4, 2))       # the window head rail
        if self.cls != 'mail':                                        # the communication cord, on its eyelets
            cord = face & (X >= T) & (X < L - T) & (np.abs(Hh - (WALL - 9)) < .6)
            S.put(cord, 'rope', 4)
            S.put(face & (X >= T) & (X < L - T) & ((X % 64) < 2) & (np.abs(Hh - (WALL - 9)) < 1.6), K['metal'], 4)
        # ---- the deck (the low roof's slope) and the clerestory with its deck lights
        deck = inside & (Hh >= WALL) & (Hh < WALL + 12)
        S.put(deck, K['deck'], np.where(Hh < WALL + 2, 2, np.where(Hh < WALL + 6, 3, 4)))
        if self.cls in ('third', 'sleep3', 'mail'):
            sootd = deck & (vnoise(CW, CH, 18, self.seed + 12, wrap=False) > .55)
            S.put(sootd, K['deck'], 2)
        else:
            S.put(deck & (np.abs(Hh - (WALL + 8)) < .6), 'gold' if K['lining'] == 'gold' else 'bgreen', 3)
        cler = inside & (Hh >= WALL + 12) & (Hh < UP - 10)
        S.put(cler, K['trim'], np.where(Hh >= UP - 13, 4, 3))
        self.deck_rects = []
        pitch = 48
        for k in range(1, L // pitch):
            cx_ = k * pitch
            if cx_ < T or cx_ > L - T:
                continue
            gx0, gx1 = cx_ - 9, cx_ + 9
            gy1, gy0 = WALL + 15, UP - 15
            dl = cler & (X >= gx0) & (X < gx1) & (Hh >= gy1) & (Hh < gy0)
            S.put(cler & (X >= gx0 - 2) & (X < gx1 + 2) & (Hh >= gy1 - 2) & (Hh < gy0 + 2), K['trim'], 2)
            if K['cler'] == 'amber':
                S.put(dl, 'gold' if (k % 2) else 'jarg', np.where(X < cx_, 3, 2) if night else np.where(X < cx_, 5, 4))
                S.put(dl & ((np.abs(X - cx_) < .6) | (np.abs(Hh - (gy0 + gy1) / 2) < .6)), K['trim'], 1)
            else:
                S.put(dl, 'glass', np.where(Hh > (gy0 + gy1) / 2, 2, 1) if night else 0)
                self.deck_rects.append((sx(gx0), FY0 - gy0, sx(gx1), FY0 - gy1))
                if K['cler'] == 'plain' and hash2(k, 3, self.seed) > .8:          # a cracked, sooted light
                    S.put(dl & (np.abs((X - gx0) - (Hh - gy1) * 1.2) < .7), 'band', 2)
        topb = inside & (Hh >= UP - 10) & (Hh < UP)
        S.put(topb, 'band', np.where(Hh < UP - 8, 4, 2))
        # ---- the windows
        self.glass = np.zeros((CH, CW), bool)
        self.win_rects = []
        for (wcx, gw, kind) in self.windows:
            gx0, gx1 = wcx - gw // 2, wcx + gw - gw // 2
            fr = face & (X >= gx0 - 4) & (X < gx1 + 4) & (Hh >= SILL - 1) & (Hh < GTOP + 3)
            S.put(fr, K['trim'], np.where(X < gx0 - 2, 4, np.where(X >= gx1 + 2, 2, 3)))
            g = face & (X >= gx0) & (X < gx1) & (Hh >= SILL + 1) & (Hh < GTOP - 1)
            S.put(g, 'glass', 1)
            self.glass |= g
            if kind == 'sash':                       # Third: a plain sash, its meeting rail across
                S.put(face & (X >= gx0) & (X < gx1) & (np.abs(Hh - (SILL + 26)) < 1.5), K['trim'], 3)
                self.glass &= ~(face & (X >= gx0) & (X < gx1) & (np.abs(Hh - (SILL + 26)) < 1.5))
            elif kind == 'drop':                     # Second: a drop light with a leather strap
                strap = face & (np.abs(X - wcx) < 2) & (Hh >= SILL - 10) & (Hh < SILL + 6)
                S.put(strap, 'cloth', np.where(X < wcx, 3, 2))
                S.put(face & (np.abs(X - wcx) < 1.2) & (Hh >= SILL - 8) & (Hh < SILL - 4), 'brass', 4)
            elif kind == 'plate':                    # First: plate glass with a toplight of etched glass
                tl = face & (X >= gx0) & (X < gx1) & (Hh >= GTOP - 13) & (Hh < GTOP - 1)
                S.put(tl, 'etched', np.where(((X + Hh) % 6) < 2, 3, 2) if night else np.where(((X + Hh) % 6) < 2, 5, 4))
                S.put(face & (X >= gx0) & (X < gx1) & (np.abs(Hh - (GTOP - 14)) < 1), K['trim'], 3)
                self.glass &= ~tl
            elif kind == 'frost':                    # the mail car: small frosted lights
                S.put(g, 'etched', 3 if not night else 1)
                self.glass &= ~g
            # the sill's lit top
            S.put(face & (X >= gx0 - 6) & (X < gx1 + 6) & (Hh >= SILL - 4) & (Hh < SILL - 1), K['trim'], 5)
            self.win_rects.append((sx(gx0), FY0 - GTOP + 1, sx(gx1), FY0 - SILL - 1))
        # ---- the vestibules: a side door in the back wall at each end (a drop light in it), the gangway door's gap
        self.door_glass = []
        for vx in (0, L - T):
            d = face & (X >= vx + 10) & (X < vx + T - 10) & (Hh < WALL - 14)
            S.put(d, K['trim'] if self.cls != 'mail' else 'rpo', np.where(X < vx + 13, 4, np.where(X >= vx + T - 13, 2, 3)))
            S.put(face & (X >= vx + 16) & (X < vx + T - 16) & (Hh >= 10) & (Hh < 40), K['trim'] if self.cls != 'mail' else 'rpo', 2)
            g = face & (X >= vx + 16) & (X < vx + T - 16) & (Hh >= 52) & (Hh < 96)
            S.put(g, 'glass', 1)
            self.glass |= g
            self.door_glass.append((sx(vx + 16), FY0 - 96, sx(vx + T - 16), FY0 - 52))
            S.put(face & (X >= vx + T - 20) & (X < vx + T - 16) & (Hh >= 44) & (Hh < 48), 'brass', 4)     # the handle
        # ---- the end walls (bands), the gangway doors through them, the bellows beyond
        for (bx0, bx1, side) in ((FX0 - END, FX0, -1), (FX0 + L, FX0 + L + END, 1)):
            band = R_(x, y, bx0, FY0 - UP, bx1, FY0 + DEPTH + NW)
            S.put(band, 'band', np.where((x >= bx1 - 3) & (side < 0) | (x < bx0 + 3) & (side > 0), 4, 2))
            dz0, dz1 = self.door_gap
            gap = R_(x, y, bx0, FY0 + dz0, bx1, FY0 + dz1)
            S.put(gap, 'iron', np.where(((x.astype(int) + y.astype(int)) % 6) < 3, 2, 1))
            S.put(R_(x, y, bx0, FY0 + dz0 - 3, bx1, FY0 + dz0) | R_(x, y, bx0, FY0 + dz1, bx1, FY0 + dz1 + 3), K['trim'], 3)
            gx0_ = bx0 - GW if side < 0 else bx1
            bell = R_(x, y, gx0_, FY0 + dz0 - 6, gx0_ + GW, FY0 + dz1 + 6)
            S.put(bell, 'iron', np.where(((x.astype(int)) % 5) < 2, 2, 1))           # the bellows' folds
            S.put(bell & ((y < FY0 + dz0 - 3) | (y >= FY0 + dz1 + 3)), 'iron', 0)
        # ---- the near wall's cut band: its cut top, the car's side in the class's livery, the solebar
        nb = inside & (Z >= DEPTH) & (Z < DEPTH + NW)
        S.put(nb & (Z < DEPTH + 8), K['trim'] if self.cls != 'mail' else 'rpo', np.where(Z < DEPTH + 2, 5, np.where(Z >= DEPTH + 6, 2, 4)))
        S.put(nb & (Z >= DEPTH + 8) & (Z < DEPTH + 26), 'livery', np.where(Z < DEPTH + 10, 4, 3))
        if K['lining'] == 'yline':
            S.put(nb & (np.abs(Z - (DEPTH + 13)) < .6), 'yline', 4)
        elif K['lining'] == 'gold':
            S.put(nb & (np.abs(Z - (DEPTH + 13)) < 1.1), 'gold', 4)
        S.put(nb & (Z >= DEPTH + 26), 'iron', np.where(Z < DEPTH + 28, 2, 1))
        self.near_glass = []
        for ncx in self.near_windows:
            g = nb & (np.abs(X - ncx) < self.K['glass_w'] / 2) & (Z >= DEPTH + 2) & (Z < DEPTH + 6)
            S.put(g, 'glass', 1 if night else 4)
            self.near_glass.append(ncx)
        for vx in (0, L - T):                        # the near side doors at the vestibules: a gap, the step below
            g = inside & (X >= vx + 12) & (X < vx + T - 12) & (Z >= DEPTH) & (Z < DEPTH + NW)
            S.put(g, 'iron', np.where(Z < DEPTH + 10, 3, np.where(Z < DEPTH + 20, 1, 2)))
            S.put(g & (np.abs(Z - (DEPTH + 20)) < 1), 'iron', 4)
        # the heating pipe along the near wall, on its brackets
        pipe = body & (Z >= DEPTH - 7) & (Z < DEPTH - 1)
        S.put(pipe, 'iron', np.where(Z < DEPTH - 5, 4, np.where(Z < DEPTH - 3, 3, 2)))
        S.put(body & ((X % 64) < 3) & (Z >= DEPTH - 8) & (Z < DEPTH), 'iron', 1)
        S.outline(lit_step=None, only=floor | face)
        self.floor_mask = floor
        self.face_mask = face | deck | cler
        return S


# ---------------------------------------------------------------- the pieces, by the luxury ladder
def wear(V, seed, mats, n=3, r=3.0, d=-1):
    """each piece its own wear (never stamped): n small patches on the named materials' tops, a step darker (a rubbed
    nap, a stain) or lighter (worn pale), placed by the piece's seed"""
    rr = np.random.RandomState(seed + 9001)
    ids = [V.mats.index(m) for m in mats if m in V.mats]
    if not ids:
        return V
    sel = np.isin(V.m, ids)
    xs_, zs_, hs_ = np.nonzero(sel)
    if not len(xs_):
        return V
    for k in range(n):
        i = rr.randint(len(xs_))
        cx, cz = xs_[i], zs_[i]
        rx = r * rr.uniform(.7, 1.6)
        m = sel & (((V.x - cx) / rx) ** 2 + ((V.z - cz) / (r * rr.uniform(.7, 1.6))) ** 2 <= 1)
        dd = d if d != 0 else (1 if rr.rand() < .5 else -1)
        V.tp[m] = np.clip(V.tp[m] + dd, 1, 5)
        V.fr[m] = np.clip(V.fr[m] + dd, 1, 5)
    return V


def flipx(V):
    V.m, V.tp, V.fr, V.pt = V.m[::-1].copy(), V.tp[::-1].copy(), V.fr[::-1].copy(), V.pt[::-1].copy()
    return V


def bench3(zlen, facing='E', seed=0, worn=True, back_top=46):
    """THIRD: the slatted bench across the car, seen from its aisle end, by the owner's bench rule: ONE bright seat plane
    (the palest wood, its slats only hairlines, never gaps), a separate darker back with a gap under it and a dark seam
    between it and the seat, a solid shadow under the seat lip on the floor (Piece.lips), the iron end frame (two legs, the
    seat rail, the raked back standard, two bolts). Seat top 26 px, back 46 px (the plan's 22 at 1x), 24 px a person.
    Parts: 0 the body, 1 the near end frame."""
    W, H = 32, 48
    V = Vox(W, zlen, H)
    x, z, h = V.x, V.z, V.h
    wood = 'slat3'
    rr = np.random.RandomState(seed)
    # the seat: one bright plane, slat hairlines a step down, the bearer dark under it
    seat = (x >= 11) & (x < 31) & (z >= 3) & (z < zlen - 3) & (h >= 22) & (h < 26)
    hair = (np.abs(((x - 11) % 5) - 4.5) < .5) & (x < 30)
    V.put(seat, wood, np.where(hair, 4, 5), np.where(h >= 25, 3, 2))
    V.box(11, 31, 3, zlen - 3, 18, 22, wood, 1, 1)                      # the bearer, in shadow under the seat
    V.box(29, 31, 3, zlen - 3, 16, 22, wood, 1, 1)                      # the dark band under the front lip
    # the back: one raked board pair a step darker, its foot clear of the seat (a gap under it)
    lean = np.clip((h - 30) / 16, 0, 1) * 4
    back = (x >= 4 - lean + 2) & (x < 9 - lean + 2) & (z >= 3) & (z < zlen - 3) & (h >= 30) & (h < back_top)
    V.put(back, wood, np.where(np.abs(h - (30 + back_top) / 2) < .6, 2, 3), 2)
    V.put(back & (h >= back_top - 2), wood, 4, 3)                       # the back's top rail catches the light
    # the end frames: iron, at both ends and one in the middle of a long bench
    ends = [(0, 3, 0), (zlen - 3, zlen, 1)]
    if zlen > 70:
        ends.append((zlen / 2 - 1.5, zlen / 2 + 1.5, 0))
    for (z0, z1, part) in ends:
        fr = (z >= z0) & (z < z1)
        leg_f = (x >= 26) & (x < 30) & (h < 22)
        leg_r = (x >= 7) & (x < 11) & (h < 22)
        rail = (x >= 7) & (x < 31) & (h >= 18) & (h < 22)
        lean_ = np.clip((h - 22) / 24, 0, 1) * 5
        stand = (x >= 6 - lean_) & (x < 10 - lean_) & (h >= 18) & (h < back_top + 1)
        foot = (h < 2) & (((x >= 5) & (x < 13)) | ((x >= 24) & (x < 32)))
        V.put(fr & (leg_f | leg_r | rail | stand | foot), 'castiron', 3, 2, part)
        V.put(fr & (x >= 27) & (x < 29) & (h >= 2) & (h < 16), 'castiron', 3, 3, part)
        if part == 1:
            for bx in (14, 23):
                V.box(bx, bx + 2, z1 - 1, z1, 19, 21, 'iron', 5, 5, part)
    if worn:                                                            # worn paler where people sit; a knot, a split
        wear(V, seed, [wood], n=4, r=2.5, d=-1)
        zz = rr.randint(10, max(11, zlen - 20))
        V.put(seat & (h >= 25) & (np.abs(x - 20) < 1) & (z >= zz) & (z < zz + 10), wood, 3, 3)
    V.lip = [(31, 3, zlen - 3, 1)]                                       # the shadow under the lip, on the floor
    if facing == 'W':
        flipx(V)
        V.lip = [(W - 31, 3, zlen - 3, -1)]
    return V


def partition(zlen, top=118, mat='matchb', thick=6, door=None):
    """a wall across the car between compartments, seen end on: a thin full-height pier, its lit edge moulded"""
    V = Vox(thick + 2, zlen, top + 1)
    x, z, h = V.x, V.z, V.h
    V.box(1, thick + 1, 0, zlen, 0, top, mat, 3, 3)
    V.put((x < 2.5) & (h < top), mat, 4, 4)
    V.put((z >= zlen - 2) & (V.m >= 0), mat, 4, 4)
    if door:
        dz0, dz1, dh = door
        V.cut((z >= dz0) & (z < dz1) & (h < dh))
    return V


def corridor_wall(xlen, zw=8, hs=26, doors=(), mat='matchb', door_mat=None, plates=(), metal='iron', glass='glass',
                  closed=(), post_h=64):
    """the wall between the compartments and the corridor, cut down to a stub (the plan's 13 px at 1x) so every
    compartment shows; at each door the posts stand taller, the sliding door either shut (its lower panel and the cut
    edge of its glass) or slid open into the wall; a number plate beside each door. Parts: 0 everything"""
    V = Vox(xlen, zw + 2, post_h + 2)
    x, z, h = V.x, V.z, V.h
    V.box(0, xlen, 0, zw, 0, hs, mat, 4, 3)
    V.put((h >= hs - 2) & (h < hs) & (V.m >= 0), mat, 5, 4)                  # the cut top, lit
    V.put((z >= zw - 1) & (h < 4) & (V.m >= 0), mat, 2, 2)                    # the skirting
    for i, (dx0, dx1) in enumerate(doors):
        V.cut((x >= dx0) & (x < dx1) & (h < hs + 2))
        for (px0, px1) in ((dx0 - 3, dx0), (dx1, dx1 + 3)):
            V.box(px0, px1, 0, zw, 0, post_h, door_mat or mat, 4, 3)
            V.box(px0, px0 + 1, zw - 1, zw, 2, post_h - 2, door_mat or mat, 5, 5)
        if i in closed:
            V.box(dx0, dx1, 2, 6, 0, hs - 2, door_mat or mat, 4, 3)
            V.box(dx0 + 1, dx1 - 1, 2, 6, hs - 2, hs, glass, 4, 3)
            V.box(dx1 - 6, dx1 - 4, 6, 7, 10, 14, metal, 5, 4)
        else:
            V.box(dx1 + 3, dx1 + (dx1 - dx0) - 2, 1, 4, hs, hs + 3, door_mat or mat, 4, 3)     # the open door's top edge
    for (px0, txt) in plates:                                                   # the number plates, brass on the stub
        w = len(txt) * 4 + 3
        V.box(px0, px0 + w, zw, zw + 1, 9, 18, 'brass', 4, 4)
        vox_text(V, txt, px0 + 2, zw + 1, 11, 'brass', 1)
        V.box(px0, px0 + w, zw, zw + 1, 17, 18, 'brass', 5, 5)
    return V


def lavatory(xlen, zlen, wall_mat='matchb', door_x=(14, 44), hs=26, cls='third', plate='VACANT'):
    """an enclosed lavatory at the car's end: its corridor wall cut to the stub with a door (a VACANT/ENGAGED slide), the
    pan with its wooden seat and a tip-up basin inside, a frosted light in the back wall above"""
    V = Vox(xlen, zlen + 1, 70)
    x, z, h = V.x, V.z, V.h
    V.box(0, xlen, zlen - 8, zlen, 0, hs, wall_mat, 4, 3)
    V.put((z >= zlen - 8) & (h >= hs - 2) & (h < hs) & (V.m >= 0), wall_mat, 5, 4)
    d0, d1 = door_x
    V.box(d0, d1, zlen - 6, zlen - 2, 0, hs, wall_mat, 3, 3)
    V.box(d0 + 4, d1 - 4, zlen - 2, zlen, 12, 18, 'enamel', 5, 5)          # the slide plate
    V.box(d0 + 5, d0 + 5 + (d1 - d0 - 10) * .5, zlen - 1, zlen, 13, 17, 'cloth' if plate == 'ENGAGED' else 'moq2', 3, 3)
    for px0 in (d0 - 3, d1):
        V.box(px0, px0 + 3, zlen - 8, zlen, 0, 60, wall_mat, 4, 3)
    # the pan and its seat, the basin on its bracket
    cx = xlen * .45
    V.put((((x - cx) / 9) ** 2 + ((z - 22) / 11) ** 2 <= 1) & (h < 16), 'enamel', 4, 3)
    ring = (((x - cx) / 10) ** 2 + ((z - 22) / 12) ** 2 <= 1) & (((x - cx) / 6) ** 2 + ((z - 22) / 7) ** 2 > 1) & (h >= 16) & (h < 18)
    V.put(ring, 'wood' if cls == 'third' else 'mahog', 4, 3)
    V.put((((x - cx) / 6) ** 2 + ((z - 22) / 7) ** 2 <= 1) & (h >= 14) & (h < 16), 'glass', 1, 1)
    V.box(xlen - 20, xlen - 4, 2, 14, 30, 34, 'enamel', 5, 4)
    V.box(xlen - 17, xlen - 7, 4, 11, 31, 34, 'glass', 2, 2)
    V.box(xlen - 14, xlen - 11, 0, 3, 34, 40, 'brass' if cls != 'third' else 'iron', 4, 3)
    return V


def rack(xlen, h0=106, depth=18, kind='slat', seed=0, load=True):
    """the luggage rack above the windows on its brackets: THIRD wooden slats on iron, SECOND brass with a string net,
    FIRST brass with a polished rail; the passengers' luggage on it (carpet bags, bundles, boxes, a basket), each its own
    size and stuff"""
    rr = np.random.RandomState(seed)
    V = Vox(xlen, depth + 2, h0 + 30)
    x, z, h = V.x, V.z, V.h
    if kind == 'slat':
        for i in range(4):
            V.box(2, xlen - 2, 1 + i * 4.4, 4 + i * 4.4, h0, h0 + 2, 'slat3', 4, 3)
        for bx in (4, xlen // 2, xlen - 8):
            V.box(bx, bx + 3, 0, depth, h0 - 3, h0, 'castiron', 3, 2)
            V.put((x >= bx) & (x < bx + 3) & (z < 2) & (h >= h0 - 12) & (h < h0), 'castiron', 3, 2)
    else:
        rail = 'brass'
        V.box(2, xlen - 2, depth - 2, depth, h0, h0 + 3, rail, 5, 4)
        V.box(2, xlen - 2, 0, 2, h0, h0 + 3, rail, 4, 3)
        net = (x >= 2) & (x < xlen - 2) & (z >= 2) & (z < depth - 2) & (h >= h0) & (h < h0 + 1) & ((((x + z) % 4) < 1) | (((x - z) % 4) < 1))
        V.put(net, 'buff' if kind == 'net' else 'claret', 3, 2)
        for bx in (4, xlen // 2, xlen - 8):
            V.box(bx, bx + 2, 0, depth, h0 - 2, h0, rail, 4, 3)
    if load:
        cx = 6 + rr.randint(8)
        while cx < xlen - 18:
            kind_ = rr.randint(5)
            w = [22, 16, 18, 14, 20][kind_] + rr.randint(-3, 4)
            if cx + w > xlen - 4:
                break
            top = h0 + 2
            if kind_ == 0:      # a carpet bag: a rounded box, its frame and clasp, the handle arched over it
                hb_ = 10
                m = (x >= cx) & (x < cx + w) & (z >= 4) & (z < depth - 3) & (h >= top) & \
                    (h < top + hb_ + 3 * np.sqrt(np.clip(1 - ((z - depth / 2) / (depth / 2 - 3)) ** 2, 0, 1)))
                pat = ((x.astype(int) // 3 + h.astype(int) // 3 + z.astype(int) // 3) % 2 == 0)
                V.put(m, ['cloth', 'curtain', 'quiltc'][rr.randint(3)], np.where(pat, 4, 3), np.where(pat, 3, 2))
                V.put(m & (np.abs(z - depth / 2) < 1), 'brass', 4, 4)
                hd = (np.abs(np.hypot(x - cx - w / 2, (h - top - hb_ - 2) * 1.4) - 5) < 1) & (h > top + hb_ + 2) & (np.abs(z - depth / 2) < 1)
                V.put(hd, 'cloth', 2, 2)
            elif kind_ == 1:    # a bundle tied with string
                m = (((x - cx - w / 2) / (w / 2)) ** 2 + ((z - depth / 2) / (depth / 2 - 2)) ** 2 + ((h - top) / 9) ** 2 <= 1) & (h >= top)
                V.put(m, 'buff', 4, 3)
                V.put(m & (np.abs(x - cx - w / 2) < .7), 'cur3b', 2, 2)
            elif kind_ == 2:    # a pasteboard box, strapped
                V.box(cx, cx + w, 3, depth - 2, top, top + 10, 'paper', 4, 3)
                V.box(cx + w // 2, cx + w // 2 + 2, 3, depth - 2, top, top + 10.5, 'cloth', 3, 2)
            elif kind_ == 3:    # a basket with a lid
                V.box(cx, cx + w, 4, depth - 3, top, top + 9, 'straw', np.where((z.astype(int) % 4) == 0, 3, 4),
                      np.where((h.astype(int) % 3) == 0, 2, 3))
                V.box(cx - 1, cx + w + 1, 3, depth - 2, top + 9, top + 11, 'straw', 4, 3)
            else:               # a small trunk
                V.box(cx, cx + w, 3, depth - 2, top, top + 11, ['wood', 'cloth', 'iron'][rr.randint(3)], 3, 2)
                V.box(cx, cx + w, 3, depth - 2, top + 5, top + 6, 'brass', 4, 3)
            cx += w + 2 + rr.randint(10)
    return V


def stove3(seed=0, night=False):
    """THIRD: the coal stove at the rear: a cast-iron drum on legs, its door with a mica window, the pipe up through the
    deck, a kettle on top, a coal box and a fender"""
    V = Vox(52, 44, 128)
    x, z, h = V.x, V.z, V.h
    cx, cz = 20, 18
    r = np.hypot(x - cx, (z - cz) * 1.1)
    drum = (r < 13) & (h >= 6) & (h < 46)
    shade = np.where(x < cx - 4, 4, np.where(x > cx + 6, 2, 3))
    V.put(drum, 'castiron', 4, shade)
    V.put(drum & ((h.astype(int) % 8) < 1), 'castiron', 2, 1)
    V.put((r < 14) & (h >= 44) & (h < 48), 'castiron', 4, 3)
    for (lx, lz) in ((cx - 9, cz + 8), (cx + 8, cz + 8), (cx, cz - 10)):
        V.box(lx - 2, lx + 2, lz - 2, lz + 2, 0, 6, 'castiron', 3, 2)
    V.box(cx - 6, cx + 6, cz + 10, cz + 13, 14, 28, 'castiron', 3, 2)            # the door
    V.box(cx - 4, cx + 4, cz + 13, cz + 14, 17, 25, 'flame' if night else 'castiron', 3 if night else 1, 3 if night else 1)
    pipe = (np.hypot(x - cx, (z - cz + 6) * 1.1) < 4) & (h >= 48)
    V.put(pipe, 'castiron', 3, np.where(x < cx - 1, 3, 2))
    V.put(pipe & ((h.astype(int) % 24) < 2), 'castiron', 4, 4)
    k = (np.hypot(x - cx - 4, (z - cz - 2) * 1.2) < 6) & (h >= 48) & (h < 56)
    V.put(k, 'can', 4, np.where(x < cx + 3, 4, 3))
    V.box(cx + 9, cx + 13, cz, cz + 2, 52, 54, 'can', 4, 3)                     # the kettle's spout
    # the coal box, the fender
    V.box(36, 50, 18, 40, 0, 16, 'castiron', 2, 2)
    V.put((x >= 38) & (x < 48) & (z >= 20) & (z < 38) & (h >= 14) & (h < 17) & (hash2(x.astype(int), z.astype(int), 3) > .3), 'iron', 3, 2)
    V.box(4, 36, 38, 40, 0, 4, 'brass' if False else 'castiron', 3, 2)
    return V


def luggage_pile(seed=0, w=60, d=50):
    """THIRD: the luggage pile by the stove (a hiding place): trunks, a tin box, carpet bags, a sack, a crate"""
    rr = np.random.RandomState(seed)
    V = Vox(w, d, 70)
    x, z, h = V.x, V.z, V.h
    V.box(2, 40, 4, 30, 0, 22, 'wood', 3, 3)
    V.box(2, 40, 4, 30, 9, 11, 'iron', 3, 2)
    V.box(2, 40, 4, 30, 20, 22, 'wood', 4, 3)
    V.box(8, 34, 8, 26, 22, 36, 'cloth', 4, 3)
    V.box(8, 34, 8, 26, 28, 29, 'brass', 4, 3)
    m = (((x - 48) / 10) ** 2 + ((z - 30) / 12) ** 2 + ((h - 0) / 26) ** 2 <= 1)
    V.put(m, 'sack', 4, 3)
    V.put(m & (h > 20) & (h < 22), 'rope', 3, 2)
    V.box(20, 46, 30, d - 2, 0, 16, 'can', 4, 3)
    V.box(20, 46, 30, d - 2, 13, 14, 'can', 5, 5)
    m2 = (((x - 14) / 12) ** 2 + ((z - 40) / 8) ** 2 + ((h - 0) / 14) ** 2 <= 1)
    V.put(m2, 'curtain', np.where((x.astype(int) // 3 + h.astype(int) // 3) % 2 == 0, 4, 3), 2)
    return V


def water_can(seed=0):
    """THIRD: the water can on its bracket with a tin cup on a chain"""
    V = Vox(20, 14, 70)
    x, z, h = V.x, V.z, V.h
    V.box(4, 16, 0, 10, 40, 62, 'can', 4, np.where(x < 8, 4, 3))
    V.box(3, 17, 0, 11, 60, 63, 'can', 5, 4)
    V.box(8, 10, 10, 12, 44, 48, 'brass', 4, 3)
    V.box(6, 12, 0, 8, 36, 40, 'iron', 3, 2)
    for k in range(5):
        V.box(12 + k * .4, 13 + k * .4, 9, 10, 40 - k * 3, 42 - k * 3, 'iron', 4, 4)
    V.box(13, 18, 6, 11, 24, 30, 'can', 4, 3)
    return V


def oil_lamp3(lit=False, seed=0):
    """THIRD: the oil bracket lamp: an iron arm, a tin reflector against the wall, a brass font, a glass chimney with its
    flame (the brightest pixel when lit); soot on the wall above it. 2D, on the back wall. Returns (Sprite, flame px)"""
    S = Sprite(22, 34)
    x, y = S.grid()
    S.put(R_(x, y, 4, 2, 18, 20), 'can', np.where(x < 7, 4, 3))                  # the reflector
    S.put(R_(x, y, 5, 3, 17, 4), 'can', 5)
    S.put(R_(x, y, 9, 24, 13, 30), 'iron', 2)                                      # the arm
    S.put(ellipse(x, y, 11, 23, 6, 4), 'brass', np.where(x < 10, 5, 3))            # the font
    S.put(R_(x, y, 8, 9, 14, 20), 'glass', np.where(x < 10, 4, 3))                 # the chimney
    S.put(R_(x, y, 9, 6, 13, 9), 'iron', 3)
    fl = R_(x, y, 10, 13, 12, 19)
    if lit:
        S.put(fl, 'flame', 5)
        S.put(R_(x, y, 9, 12, 13, 13) | R_(x, y, 9, 18, 13, 19), 'flame', 4)
    else:
        S.put(R_(x, y, 10, 17, 12, 19), 'iron', 1)
    S.outline(lit_step=None)
    if lit:
        S.put(fl, 'flame', 5)
    return S, [(11, 16)]


def notice(text1, text2='', w=None, kind='enamel'):
    """an enamel notice: white plate, blue rim, dark lettering in the plan's 3 x 5 numerals"""
    w = w or max(len(text1), len(text2)) * 4 + 7
    h = 9 if not text2 else 15
    S = Sprite(w, h)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, h), 'enamel', 5)
    S.put(R_(x, y, 0, 0, w, h) & ((x < 1.5) | (x >= w - 1.5) | (y < 1.5) | (y >= h - 1.5)), 'quiltb', 3)
    stamp_text(S, text1, (w - (len(text1) * 4 - 1)) // 2, 2, 'quiltb', 1)
    if text2:
        stamp_text(S, text2, (w - (len(text2) * 4 - 1)) // 2, 8, 'quiltb', 1)
    for (cx, cy) in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3)):
        S.px(cx, cy, 'iron', 2)
    S.outline(lit_step=None)
    return S


def plate_board(text, mat='brass', ink='iron'):
    w = len(text) * 4 + 5
    S = Sprite(w, 9)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, 9), mat, np.where(y < 2, 5, 4))
    stamp_text(S, text, 3, 2, ink, 1)
    S.outline(lit_step=None)
    return S


# ---------------------------------------------------------------- placing things in a car
def place(car, V, x, z, name, layers=((0,),), sorts=None, solid=True, shadow=True, contour=True):
    P = Piece(V, x, z, layers, sorts, name, shadow=shadow, contour=contour)
    P.solid = solid
    car.pieces.append(P)
    return P


def wall_decal(car, S, x, h_top, name='decal', emit=None):
    """a 2D thing on the back wall, its top-left at car x and height h_top"""
    im = S.image() if hasattr(S, 'image') else S
    car.walls.append((im, sx(x), FY0 - h_top, name, emit))


def unique(car, look, v, facing):
    """no two passengers in a car alike: a repeat gets another coat"""
    used = car.__dict__.setdefault('_used', set())
    order = ['cloth', 'blank3', 'iron', 'cur3b', 'bgreen', 'livery', 'buff', 'quiltb', 'claret', 'matchb', 'moq2']
    k = 0
    while v is not None and (look, v, facing) in used and k < 30:
        c = order[(order.index(v[0]) + 1) % len(order)] if v[0] in order else order[k % len(order)]
        v = (c, v[1], v[2], v[3]) + tuple(v[4:])
        k += 1
    used.add((look, v, facing))
    return v


def against(car, v, X, Y, w=24, h=12):
    """dress a passenger's head against what is behind it (every head stands apart from the panels in greyscale, no
    brown hair on brown wood) without greying the train: before dark wood, dark hair with a lit rim (the lamp or the
    window behind), flax or gold hair, or a light cap, hat or headscarf; before a light panel or a window, dark hair or
    a dark hat. White and grey heads are capped at about one in five"""
    if v is None or len(v) < 5:
        return v
    if not hasattr(car, '_shell_lum'):
        sh = np.asarray(car.shell(False).image().convert('RGB')).astype(np.float32) / 255
        car._shell_lum = sh @ np.array([.3, .55, .15], np.float32)
    Y0, X0 = max(0, int(Y)), max(0, int(X - w / 2))
    bg = float(car._shell_lum[Y0:Y0 + h, X0:X0 + w].mean())
    coat, trou, grey, hat, hair, skin, beard, ht = (tuple(v) + (None,) * 8)[:8]
    rr = np.random.RandomState(abs(hash((coat, hair, skin, int(X)))) % 2 ** 31)
    cnt = car.__dict__.setdefault('_hair_count', [0, 0])                 # (heads, white or grey)
    wg_ok = (cnt[1] + 1) <= max(1, (cnt[0] + 1) // 5)
    if bg <= .3:                                                        # dark wood
        r_ = rr.rand()
        if r_ < .4:
            hair, hat, ht = 'hblack', (hat if hat in ('cap', 'scarf', 'brim', 'straw') and rr.rand() < .3 else None), 'light'
        elif r_ < .65:
            hair, hat, ht = ['hflax', 'hgold'][rr.randint(2)], None if hat == 'bowler' else hat, 'light'
        elif r_ < .9 or not wg_ok:
            hat = hat if hat in ('cap', 'straw', 'scarf', 'brim') else ('cap' if beard is not None or rr.rand() < .5 else 'scarf')
            hair = hair if hair not in ('hwhite', 'hgrey') else 'hblack'
            ht = 'light'
        else:
            hair, hat, ht = ['hwhite', 'hgrey'][rr.randint(2)], None, 'light'
    else:                                                               # a light panel or a window
        r_ = rr.rand()
        if r_ < .35:
            hair, hat, ht = 'hblack', None, 'dark'
        elif r_ < .65:
            hair, hat, ht = 'hauburn', None, 'dark'
        else:
            hat = hat if hat in ('cap', 'bowler', 'brim', 'scarf') else 'bowler'
            hair = hair if hair not in ('hwhite', 'hgrey') or wg_ok else 'hblack'
            ht = 'dark'
    grey = hair in ('hgrey', 'hwhite')
    cnt[0] += 1
    cnt[1] += int(grey)
    return (coat, trou, grey, hat, hair, skin, beard, ht)


def slumped(im, facing):
    """a passenger dozing upright: the eyes shut, the head dropped forward over the chest"""
    a = np.asarray(im).copy()
    ys_, xs_ = np.nonzero(a[..., 3])
    top = ys_.min()
    # the eyes shut: the whites and the iris under the brow filled with the skin beside them, one dark lid line
    rgb = a[..., :3].astype(int)
    lum = rgb.sum(-1)
    band = slice(top + 10, top + 32)
    wh = np.zeros(a.shape[:2], bool)
    wh[band] = (lum[band] > 600) & (a[band][..., 3] > 0)
    if wh.any():
        wy, wx = np.nonzero(wh)
        y0e, y1e, x0e, x1e = wy.min() - 1, wy.max() + 2, wx.min() - 2, wx.max() + 3
        skin_c = None
        for yy in range(y1e, y1e + 4):
            for xx in range(x0e, x1e):
                c = rgb[yy, xx]
                if a[yy, xx, 3] and c[0] > 150 and c[0] > c[2] + 40:
                    skin_c = c
                    break
            if skin_c is not None:
                break
        if skin_c is not None:
            for yy in range(y0e, y1e):
                for xx in range(x0e, x1e):
                    c = rgb[yy, xx]
                    if a[yy, xx, 3] and not (c[0] > 150 and c[0] > c[2] + 40) and (lum[yy, xx] > 600 or abs(int(c[2]) - int(c[0])) > 10):
                        a[yy, xx, :3] = skin_c
            a[(y0e + y1e) // 2, x0e + 1:x1e - 1, :3] = (60, 28, 22)
    head = a[top:top + 44].copy()
    a[top:top + 44] = 0
    sg = 1 if facing == 'E' else (-1 if facing == 'W' else 0)
    sh = np.roll(head, 3 * sg, axis=1)
    y0 = top + 4
    reg = a[y0:y0 + 44]
    a[y0:y0 + 44] = np.where(sh[:reg.shape[0], ..., 3:4] > 0, sh[:reg.shape[0]], reg)
    return Image.fromarray(a, 'RGBA')


def person_sit(car, look, v, facing, x, z, h_seat, sort=None, name='passenger', seat=True, _redo=None, slump=False):
    if _redo is None:
        v = against(car, v, sx(x), sy(z) - h_seat - 70)
        v = unique(car, look, v, facing)
        car.__dict__.setdefault('_pargs', []).append(('sit', look, v, facing, x, z, h_seat, sort, name, slump))
    else:
        v = _redo
    im, (dx, dy) = sit_img(look, v, facing, h_seat)
    if slump:
        im = slumped(im, facing)
    fx = {'E': 17, 'W': -17, 'S': 0, 'N': 0}[facing]                   # the feet's contact shadow on the floor
    fz = {'S': 6, 'N': -4}.get(facing, 0)
    sh = Image.fromarray(soft_ellipse(30, 12, 15, 6, 11, 3.5, a=.78), 'RGBA')
    car.decals.append((sh, sx(x + fx) - 15, sy(z + fz) - 6))
    car.__dict__.setdefault('sit_shadows', []).append((x + fx, z + fz))
    X0, Y0 = sx(x) + dx, sy(z) + dy
    car.people.append((im, X0, Y0, sy(z) + .3 if sort is None else sort, name, (x, z)))


def person_stand(car, look, v, facing, x, z, name='player', pose='idle', n=None, _redo=None):
    if _redo is None:
        v = against(car, v, sx(x), sy(z) - 88)
        v = unique(car, look, v, facing)
        car.__dict__.setdefault('_pargs', []).append(('stand', look, v, facing, x, z, name, pose, n))
    else:
        v = _redo
    im = stand_img(look, v, facing, pose, n)
    car.people.append((im, sx(x) - im.width // 2, sy(z) - i0.FEET, sy(z) + .5, name, (x, z)))
    car.decals.append((Image.fromarray(soft_ellipse(40, 12, 20, 6, 15, 4, a=.45), 'RGBA'), sx(x) - 20, sy(z) - 6))


def refine_heads(car, night=False, thr=.09, passes=4, scen=None, grime=0.0):
    for k in range(passes):
        car._used2 = set()
        car._seen_v = set()
        _refine(car, night, thr, scen, k, grime)
    return car


def _refine(car, night=False, thr=.09, scen=None, k_pass=0, grime=0.0):
    """after a first composition, any passenger whose hair or hat sinks into what is actually behind it (a bench, a
    partition, a window, not only the wall) is dressed the other way (dark for light) and the car's people rebuilt"""
    if night or not getattr(car, '_pargs', None):
        return car
    a = compose(car, False)
    lit = light(car, a, 'day', scen, grime=grime) if scen is not None else a
    lumd = lit @ np.array([.3, .55, .15], np.float32)
    lumb = car.bg_nopeople @ np.array([.3, .55, .15], np.float32)
    if scen is not None:                                               # the panels behind, lit the same way
        ida, car_idmap = car.idmap, car.idmap
        gs_ = car.glass_seen
        car.glass_seen = car.glass_bg
        bl = light(car, car.bg_nopeople, 'day', scen, grime=grime)
        car.glass_seen = gs_
        lumb = bl @ np.array([.3, .55, .15], np.float32)
        car.idmap = car_idmap
    keep = [p for p in car.people if p[4] not in ('passenger', 'waiter', 'clerk')]
    sit_sh = list(getattr(car, 'sit_shadows', []))
    car.people = keep
    car.decals = [d for d in car.decals if d[0].size not in ((30, 12), (40, 12))]
    for p_ in keep:                                                    # the kept (the player, the sleepers) keep shadows
        if p_[4] == 'player':
            x_, z_ = p_[5]
            car.decals.append((Image.fromarray(soft_ellipse(40, 12, 20, 6, 15, 4, a=.45), 'RGBA'), sx(x_) - 20, sy(z_) - 6))
    car.sit_shadows = []
    newargs = []
    for args in car._pargs:
        kind, look, v = args[0], args[1], args[2]
        if args[6 if kind == 'stand' else 8] == 'player' or v is None:
            continue
        if kind == 'sit':
            _, look, v, facing, x, z, h_seat, sort, name, slump = args
            im, (dx, dy) = sit_img(look, v, facing, h_seat)
            if slump:
                im = slumped(im, facing)
            X0, Y0 = sx(x) + dx, sy(z) + dy
        else:
            _, look, v, facing, x, z, name, pose, n = args
            im = stand_img(look, v, facing, pose, n)
            X0, Y0 = sx(x) - im.width // 2, sy(z) - i0.FEET
        idx = [i for i, it in enumerate(car.items) if it[4] == args[8 if kind == 'sit' else 6] and it[1] == X0 and it[2] == Y0]
        al = np.asarray(im)[..., 3] > 0
        ys_, xs_ = np.nonzero(al)
        hm = al & (np.arange(al.shape[0])[:, None] < ys_.min() + 12)
        hy, hx_ = np.nonzero(hm)
        Y, X = hy + int(Y0), hx_ + int(X0)
        ok = (Y >= 0) & (Y < CH) & (X >= 0) & (X < CW)
        Y, X = Y[ok], X[ok]
        if idx:                                                        # only where this head is seen, not under another
            vis = car.idmap[Y, X] == idx[0]
            Y, X = Y[vis], X[vis]
        if len(Y) < 12:
            pass
        elif abs(float(lumd[Y, X].mean()) - float(lumb[Y, X].mean())) < thr:
            bgv = float(lumb[Y, X].mean())
            hv = float(lumd[Y, X].mean())
            c = list((tuple(v) + (None,) * 8)[:8])
            if k_pass >= 2:                                           # still lost: bare-headed, white or black
                c[3] = None
                c[4], c[2], c[7] = ('hflax', False, 'light') if bgv < .42 else ('hblack', False, 'dark')
            elif (abs(bgv - .14) > abs(bgv - .6)) if k_pass == 0 else (hv > bgv - .02 and c[7] != 'dark'):
                c[4], c[3], c[2], c[7] = 'hblack', ('bowler' if look == 'm_tee_swept' else None), False, 'dark'
            else:
                c[3], c[2], c[7] = ('cap' if look == 'm_tee_swept' else 'scarf'), False, 'light'
            v = tuple(c)
            used = car.__dict__.setdefault('_used2', set())
            order = ['cloth', 'blank3', 'iron', 'cur3b', 'bgreen', 'livery', 'buff', 'quiltb', 'claret', 'matchb', 'moq2']
            j = 0
            while (look, v, facing) in used and j < 11:
                v = (order[(order.index(v[0]) + 1) % len(order)] if v[0] in order else order[j],) + tuple(v[1:])
                j += 1
        car.__dict__.setdefault('_used2', set()).add((look, v, facing))
        while (look, v, facing) in car.__dict__.setdefault('_seen_v', set()):
            order = ['cloth', 'blank3', 'iron', 'cur3b', 'bgreen', 'livery', 'buff', 'quiltb', 'claret', 'matchb', 'moq2']
            v = (order[(order.index(v[0]) + 1) % len(order)] if v[0] in order else 'cloth',) + tuple(v[1:])
        car._seen_v.add((look, v, facing))
        if kind == 'sit':
            person_sit(car, look, v, facing, x, z, h_seat, sort, name, _redo=v, slump=slump)
            newargs.append(('sit', look, v, facing, x, z, h_seat, sort, name, slump))
        else:
            person_stand(car, look, v, facing, x, z, name, pose, n, _redo=v)
            newargs.append(('stand', look, v, facing, x, z, name, pose, n))
    car._pargs = [a for a in car._pargs if a[2] is None or (a[6 if a[0] == 'stand' else 8] == 'player')] + newargs
    return car


def compose(car, night=False):
    """the shell, the pieces' contact shadows, the wall things, then every layer and person by its sort; returns the
    unlit picture (float RGB) and remembers the emissive pixels"""
    shell = car.shell(night)
    base = Image.new('RGBA', (CW, CH), (0, 0, 0, 255))
    base.alpha_composite(shell.image())
    a = np.asarray(base).astype(np.float32)[..., :3] / 255
    # contact shadows: each piece's footprint, offset down and right (the light is from the top left), soft, on the floor
    sh = np.zeros((CH, CW), np.float32)
    for P in car.pieces:
        if not P.shadow:
            continue
        fp = (P.V.m >= 0).any(axis=2).T.astype(np.float32)           # (D, W) in z, x
        lowfp = (P.V.m[:, :, :30] >= 0).any(axis=2).T.astype(np.float32)
        fp = np.maximum(fp * .55, lowfp)
        y0, x0 = sy(P.z) + 3, sx(P.x) + 3
        y1, x1 = min(CH, y0 + fp.shape[0]), min(CW, x0 + fp.shape[1])
        sh[y0:y1, x0:x1] = np.maximum(sh[y0:y1, x0:x1], fp[:y1 - y0, :x1 - x0])
    sh = nd.gaussian_filter(sh, 2.2)
    a = np.where(car.floor_mask[..., None], a * (1 - .42 * sh[..., None]), a)
    sh = np.zeros((CH, CW), np.float32)
    for P in car.pieces:                                               # the shadow under each seat's lip
        for (xe, z0, z1, sg) in P.lips:
            for k in range(10):
                X = int(sx(xe + sg * k))
                if 0 <= X < CW:
                    y0, y1 = int(sy(z0)), int(sy(z1))
                    sh[y0:y1, X] = np.maximum(sh[y0:y1, X], .62 * (1 - k / 10) ** .7)
    a = np.where(car.floor_mask[..., None], a * (1 - sh[..., None]), a)
    img = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    for (im, X0, Y0) in car.decals:
        img.alpha_composite(im, (int(X0), int(Y0)))
    emit = np.zeros((CH, CW), bool)
    cover = np.zeros((CH, CW), bool)                                   # what stands in front of the glass
    for (im, X0, Y0, name, em) in car.walls:
        img.alpha_composite(im, (int(X0), int(Y0)))
        al_ = np.asarray(im)[..., 3] > 0
        x0_, y0_ = int(X0), int(Y0)
        ys_, xs_ = np.nonzero(al_)
        ok_ = (ys_ + y0_ >= 0) & (ys_ + y0_ < CH) & (xs_ + x0_ >= 0) & (xs_ + x0_ < CW)
        cover[ys_[ok_] + y0_, xs_[ok_] + x0_] = True
        if em:                                                     # every pixel of the lamp's lit glass is emissive
            fl = np.array(RAMPS['flame'], np.int16)[3:]
            arr = np.asarray(im).astype(np.int16)
            m = (arr[..., 3] > 0) & (np.abs(arr[..., None, :3] - fl[None, None]).sum(-1).min(-1) < 4)
            ys_, xs_ = np.nonzero(m)
            ok = (Y0 + ys_ >= 0) & (Y0 + ys_ < CH) & (X0 + xs_ >= 0) & (X0 + xs_ < CW)
            emit[(Y0 + ys_[ok]).astype(int), (X0 + xs_[ok]).astype(int)] = True
    items = []
    for P in car.pieces:
        for L_, s in zip(P.layers, P.sorts):
            items.append((s, P.X0, P.Y0, L_.image(), P.name, (P.x + P.V.W / 2, P.z + P.V.D * .5), P.V.W > 90))
    for (im, X0, Y0, s, name, anc) in car.people:
        items.append((s, X0, Y0, im, name, anc, False))
    items.sort(key=lambda t: t[0])
    idmap = np.full((CH, CW), -1, np.int32)
    for i, (s, X0, Y0, im, name, anc, wide) in enumerate(items):
        cx0, cy0 = max(0, int(X0)), max(0, int(Y0))
        crop = im.crop((cx0 - int(X0), cy0 - int(Y0), min(im.width, CW - int(X0)), min(im.height, CH - int(Y0))))
        img.alpha_composite(crop, (cx0, cy0))
        al = np.asarray(crop)[..., 3] > 0
        idmap[cy0:cy0 + al.shape[0], cx0:cx0 + al.shape[1]][al] = i
    car.items = items
    car.idmap = idmap
    car.glass_seen = car.glass & ~cover & (idmap < 0)
    car.glass_bg = car.glass & ~cover
    # the same picture without its people: the panels behind every head, for the value-contrast check
    bgi = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    for (im, X0, Y0, name, em) in car.walls:
        bgi.alpha_composite(im, (int(X0), int(Y0)))
    for (s_, X0, Y0, im, name, anc, wide) in items:
        if any(name == p[4] and im is p[0] for p in car.people):
            continue
        cx0, cy0 = max(0, int(X0)), max(0, int(Y0))
        bgi.alpha_composite(im.crop((cx0 - int(X0), cy0 - int(Y0), min(im.width, CW - int(X0)), min(im.height, CH - int(Y0)))), (cx0, cy0))
    car.bg_nopeople = np.asarray(bgi.convert('RGB')).astype(np.float32) / 255
    car.emit = emit
    return np.asarray(img.convert('RGB')).astype(np.float32) / 255


# ---------------------------------------------------------------- the scenery outside: five layers, one strip
SKYC = {'day': ((186, 210, 226), (98, 146, 196), (238, 242, 246)),           # S0's locked sky (s0.SKY), copied by value
        'night': ((40, 52, 86), (10, 16, 36), (52, 62, 92))}                  # so this module needs no S0 stage
SPEED = {'sky': .6, 'ridge': 5.4, 'valley': 9.0, 'treesA': 37.5, 'trees': 45.0, 'poles': 540.0}   # px/s at 2x (the plan x 2)
PERIOD = {'sky': 2160, 'ridge': 2160, 'valley': 2160, 'treesA': 180, 'trees': 216, 'poles': 1296}
LOOP = 4.8      # s: a whole number of laps for the near layers (trees 1, poles 2); the far layers hold still in the GIF


def _valley_band(cache_dir):
    """the locked valley (the rim postcard's far_valley, the same drawing) as a far band: its fields, woods and the town
    squeezed into a strip seen nearly edge-on from the rim line, hazed"""
    f = os.path.join(cache_dir, 'valley_band.npy')
    if os.path.exists(f):
        return np.load(f)
    import postcards as PC
    fv = PC.far_valley(2560, 640, f=.2, seed=3)
    fv = fv / 255 if fv.max() > 1.5 else fv
    band = fv[180:560]                                     # the valley floor: woods, fields, corn, the town
    im = Image.fromarray((np.clip(band, 0, 1) * 255).astype(np.uint8))
    im = im.resize((PERIOD['valley'], 40), Image.BOX)
    out = np.asarray(im).astype(np.float32) / 255
    os.makedirs(cache_dir, exist_ok=True)
    np.save(f, out)
    return out


class Scenery:
    """what the windows see, in the car frame's screen rows (the floor line up to the roof band): the sky (S0's locked
    colours and thin cloud bands), the valley's far rim, the valley below it (the rim postcard's own drawing), a band
    of trees on the slope below the line, and the telegraph poles and wires close by. Each layer moves at its own speed
    (the plan's 270 / 27 / 2.7 px/s at 1x); the train runs left, so the world slides right."""

    def __init__(self, mode='day', seed=3, halt=False, cache_dir=None):
        self.mode, self.seed, self.halt = mode, seed, halt
        Hs = UP + 4
        self.y0 = FY0 - UP
        self.Hs = Hs
        hrow = UP - np.arange(Hs)[:, None].astype(np.float32)            # height above the floor line, per row
        self.hrow = hrow
        hor, zen, cl = (np.array(c, np.float32) / 255 for c in SKYC[mode])
        HOR = 76                                                          # the far rim's line, through the panes
        v = np.clip((hrow - HOR) / (UP - HOR), 0, 1)
        self.sky = hor * (1 - v[..., None]) + zen * v[..., None]          # (Hs, 1, 3)
        rr = np.random.RandomState(seed)
        Pw = PERIOD['sky']
        cov = np.zeros((Hs, Pw), np.float32)
        nb = 6 if mode == 'day' else 3
        for i in range(nb):                                               # thin horizontal cloud bands (S0's rule)
            yb = int(rr.uniform(8, UP - HOR - 6))
            Lb = int(rr.uniform(60, 220))
            th = rr.randint(2, 5)
            x0 = rr.randint(Pw)
            for d in range(-14, Lb + 14):
                X = (x0 + d) % Pw
                hh = th if 0 <= d < Lb else 1
                for r in range(hh):
                    cov[yb + r, X] = max(cov[yb + r, X], (.7 if 0 <= d < Lb else .4) * (1 if r else 1.0))
        self.cloud = cov
        self.cl = cl
        # the far rim: a long ridge line, hazed toward the sky
        Pr = PERIOD['ridge']
        xr = np.arange(Pr)
        rh = HOR + 4 + 6 * np.sin(xr * 2 * np.pi / Pr * 3 + 1) + 3 * np.sin(xr * 2 * np.pi / Pr * 11) + 2 * np.sin(xr * 2 * np.pi / Pr * 29)
        self.ridge_h = rh
        cdir = cache_dir or os.path.join(OUT, 'cache')
        self.valley = _valley_band(cdir)                                  # (40, Pv, 3)
        # the trees on the slope below the line, at two depths (the farther smaller, hazed, slower): pines and broad
        # trees in stands with gaps, each its own height; the two strips' periods differ, so together they repeat only
        # every 1080 px
        for (name, lo, hi, base, haze_) in (('treesA', 12, 24, SILL - 4, .35), ('trees', 22, 42, SILL - 14, 0)):
            Pt = PERIOD[name]
            T_ = np.zeros((Hs, Pt, 4), np.float32)
            xs = 0
            tr = np.random.RandomState(seed + 5 + len(name))
            while xs < Pt - 12:
                if tr.rand() < .25:
                    xs += tr.randint(20, 60)
                    continue
                kind = 'pine' if tr.rand() < .6 else ('olive' if tr.rand() < .6 else 'russet')
                th_ = tr.randint(lo, hi)
                tw = th_ * (.42 if kind == 'pine' else .7)
                self._tree(T_, xs + tw / 2, base, th_, tw, kind, tr)
                xs += int(tw * tr.uniform(.45, .9))
            if haze_:
                hzc = np.array(SKYC[mode][0], np.float32) / 255
                T_[..., :3] = T_[..., :3] * (1 - haze_) + hzc * haze_ * (T_[..., 3:4] > 0)
            setattr(self, name, T_)
        # the poles and wires
        Pp = PERIOD['poles']
        Pl = np.zeros((Hs, Pp, 4), np.float32)
        self.pole_x = [210, 860]
        for px_ in self.pole_x:
            for X in range(px_ - 3, px_ + 3):
                for row in range(Hs):
                    hh = UP - row
                    if 20 < hh < 132:
                        lit = 1.0 if X < px_ - 1 else (.75 if X < px_ + 1 else .55)
                        Pl[row, X % Pp] = (.36 * lit, .26 * lit, .18 * lit, 1)
            for X in range(px_ - 16, px_ + 17):                              # the crossarm and its glass insulators
                for row in range(Hs):
                    hh = UP - row
                    if 124 <= hh < 128:
                        Pl[row, X % Pp] = (.32, .23, .16, 1)
                    if 128 <= hh < 131 and (abs(X - px_ + 12) < 2 or abs(X - px_ - 12) < 2):
                        Pl[row, X % Pp] = (.5, .66, .6, 1)
        for k in range(len(self.pole_x)):                                   # the wires sag between the poles
            a_, b_ = self.pole_x[k], self.pole_x[(k + 1) % len(self.pole_x)] + (Pp if k == len(self.pole_x) - 1 else 0)
            for wi, off in enumerate((-12, 12)):
                for X in range(a_ + off, b_ + off):
                    t_ = (X - a_ - off) / (b_ - a_)
                    hh = 129 - 34 * 4 * t_ * (1 - t_) - wi * 2
                    row = int(round(UP - hh))
                    if 0 <= row < Hs:
                        Pl[row, X % Pp] = (.12, .1, .1, .9)
        self.poles = Pl
        self.HOR = HOR

    def _tree(self, T_, cx, base, th, tw, kind, tr):
        R = np.array(RAMPS[kind], np.float32) / 255
        Hs = self.Hs
        for X in range(int(cx - tw / 2) - 1, int(cx + tw / 2) + 2):
            for hh in range(int(base), int(base + th)):
                u = (X - cx) / (tw / 2)
                vv = (hh - base) / th
                if kind == 'pine':
                    half = (1 - vv) * (.85 + .15 * math.sin(vv * 22))
                    if vv < .08:
                        ok = abs(u) < .12
                    else:
                        ok = abs(u) < half
                else:
                    ok = (u ** 2 + ((vv - .55) / .45) ** 2) <= 1 + .15 * math.sin(X * 1.7 + hh)
                    if vv < .3:
                        ok = ok or (abs(u) < .1)
                if not ok:
                    continue
                row = int(round(UP - hh))
                if not (0 <= row < Hs):
                    continue
                st = 3 if u < -.2 else (2 if u < .35 else 1)
                if vv > .85 and u < 0:
                    st = 4
                if vv < .3 and kind != 'pine' and abs(u) < .1:
                    T_[row, X % T_.shape[1]] = (*(np.array(RAMPS['bark'][2]) / 255), 1)
                    continue
                T_[row, X % T_.shape[1]] = (*R[st], 1)

    def frame(self, t=0.0, lamp_reflect=None, t_far=None):
        """the outside for the whole car frame at time t: (CH, CW, 3) float, valid in the rows the glass covers
        (t_far: the far layers' own time; the GIF holds them at 0 so its loop closes)"""
        Hs = self.Hs
        Xs = np.arange(CW) - FX0
        tn = t
        t = t if t_far is None else t_far
        def take(layer, speed, period):
            idx = ((Xs - speed * t).round().astype(int)) % period
            return layer[:, idx]
        sky = np.repeat(self.sky, CW, axis=1)
        cov = take(self.cloud, SPEED['sky'], PERIOD['sky'])[..., None]
        out = sky * (1 - cov) + self.cl * cov
        if self.mode == 'night':
            st_ = poisson(CW, Hs, 22, seed=self.seed + 9)
            for (px_, py_) in st_:
                X, Y = int(px_), int(py_)
                if self.hrow[Y, 0] > self.HOR + 10:
                    b = .5 + .5 * hash2(X, Y, 4)
                    out[Y, X] = np.array([.78, .82, .9]) * b
            mxs = FX0 + 520 + SPEED['ridge'] * t
            mrow = UP - 88
            yy, xx = np.mgrid[0:Hs, 0:CW]
            d = np.hypot(xx - mxs, (yy - mrow))
            out = np.where((d < 7)[..., None], np.array([.88, .9, .94]), out)
            out = np.where(((d >= 7) & (d < 9))[..., None], out * .5 + np.array([.4, .46, .58]) * .5, out)
        # the far rim
        ridx = ((Xs - SPEED['ridge'] * t).round().astype(int)) % PERIOD['ridge']
        rh = self.ridge_h[ridx][None, :]
        hrow = self.hrow
        hor = np.array(SKYC[self.mode][0], np.float32) / 255
        if self.mode == 'day':
            rc = np.array([.47, .54, .63]) * .65 + hor * .35
            rim = np.array([.6, .66, .74])
        else:
            rc = np.array([.07, .09, .14])
            rim = np.array([.26, .32, .44])
        ridge = hrow < rh
        out = np.where(ridge[..., None], rc, out)
        out = np.where(((hrow < rh) & (hrow >= rh - 1))[..., None], rim, out)
        # the valley below the far rim
        vb = self.valley
        vidx = ((Xs - SPEED['valley'] * t).round().astype(int)) % vb.shape[1]
        top = self.HOR - 4
        rows = np.clip(((top - hrow) / (top - (SILL - 2)) * (vb.shape[0] - 1)).round().astype(int), 0, vb.shape[0] - 1)
        vv = vb[rows[:, 0]][:, vidx]
        haze = np.clip(1 - (top - hrow) / 30, 0, 1)[..., None] * .55 + .15
        if self.mode == 'day':
            vcol = vv * (1 - haze) + (hor * .9 + .06) * haze
        else:
            vcol = vv * .1 + np.array([.03, .04, .07]) * .9
        valley = (hrow < top) & ~(hrow >= rh)
        out = np.where((hrow < top)[..., None], vcol, out)
        if self.mode == 'night':                                         # farm windows down in the valley
            lt = np.random.RandomState(self.seed + 11)
            for k in range(14):
                lx = int((lt.randint(PERIOD['valley']) + SPEED['valley'] * t) % PERIOD['valley'])
                lh = lt.uniform(SILL + 4, top - 4)
                for X in (lx + FX0, lx + FX0 - PERIOD['valley'], lx + FX0 + PERIOD['valley']):
                    row = int(UP - lh)
                    if 0 <= X < CW and 0 <= row < Hs:
                        out[row, X] = (.98, .76, .42)
                        if lt.rand() < .5 and X + 1 < CW:
                            out[row, X + 1] = (.7, .5, .3)
        # the Unlit Halt: a dead spur running off into the dark with one lamp far away (night 4)
        if self.halt:
            hx0 = FX0 + 560 + SPEED['valley'] * t
            for k in range(140):
                for side in (0, 5):
                    X = int(hx0 + k * 1.6 + side)
                    hh = (SILL + 2) + k * .19
                    row = int(round(UP - hh))
                    if 0 <= X < CW and 0 <= row < Hs and hh < top - 2:
                        out[row, X] = (.2, .22, .28) if self.mode == 'night' else (.3, .26, .22)
            lxh = int(hx0 + 140 * 1.6 + 10)
            lhh = SILL + 2 + 140 * .19 + 3
            row = int(UP - lhh)
            if 0 <= lxh < CW:
                for (dx, dy, c) in ((0, 0, (1, .86, .55)), (0, -1, (.9, .62, .3)), (0, 1, (.5, .36, .2)), (0, 2, (.3, .22, .16)), (0, 3, (.3, .22, .16))):
                    if 0 <= row + dy < Hs and 0 <= lxh + dx < CW:
                        out[row + dy, lxh + dx] = c
        # trees and poles
        for name, layer in (('treesA', self.treesA), ('trees', self.trees), ('poles', self.poles)):
            idx = ((Xs - SPEED[name] * tn).round().astype(int)) % PERIOD[name]
            L_ = layer[:, idx]
            al = L_[..., 3:4]
            col = L_[..., :3]
            if self.mode == 'night':
                col = col * np.array([.12, .13, .2]) + .01
            out = out * (1 - al) + col * al
        full = np.zeros((CH, CW, 3), np.float32)
        full[self.y0:self.y0 + Hs] = out[:min(Hs, CH - self.y0)]
        return full


# ---------------------------------------------------------------- light
FALL = [(0, 1), (.1, .92), (.25, .7), (.42, .44), (.6, .22), (.8, .08), (1, 0)]
STEPS = np.array([0, .22, .5, 1.0])


def lamp(car, x, z, h, lit=False, focal=False, bay=None, rw=34, rx=70, ry=60, zp=60, col=(255, 196, 120), s=1.0, kind='oil',
         spill=None, walls=False, R=140):
    """a lamp: where it hangs, its bay (the light stops at the partitions), its floor pool, and where its light spills
    out through an open door onto the corridor (x0, x1, z0)"""
    bay = bay or (x - 60, x + 60)
    car.lamps.append(dict(x=x, z=z, h=h, lit=lit, focal=focal, bay=bay, rw=rw, rx=max(rx, (bay[1] - bay[0]) * .62), ry=max(ry, 80),
                          zp=zp, col=col, s=s, kind=kind, spill=spill, walls=walls, R=R))



def glass_pass(car, out, a, mode, scen, t=0.0, t_far=None, grime=0.0):
    """the windows: the world outside at its own light, the glass a little dull (and grimy in Third); at night the one
    lit lamp's flame doubled small in the nearest pane"""
    if scen is None:
        return out
    ys, xs = np.mgrid[0:CH, 0:CW].astype(np.float32)
    sc = scen.frame(t, t_far=t_far)
    g = getattr(car, 'glass_seen', car.glass).copy()                 # only the glass nothing stands in front of
    if mode == 'day':
        dull = sc * .9 + .03
        if grime:
            gn = vnoise(CW, CH, 12, car.seed + 31, wrap=False)
            dull = dull * (1 - grime * gn[..., None]) + np.array([.42, .38, .3]) * grime * gn[..., None]
    else:
        dull = sc * .85
        for lp in car.lamps:
            if not lp['lit']:
                continue
            lx, ly = sx(lp['x']), sy(lp['z'], lp['h'])
            near = sorted(car.win_rects, key=lambda r: abs((r[0] + r[2]) / 2 - lx))[:1]
            for (X0, Y0, X1, Y1) in near:
                rx_ = int(X0 + (X1 - X0) * (.25 if (X0 + X1) / 2 > lx else .75))
                ry_ = int(Y0 + 12)
                k = np.zeros((CH, CW), np.float32)
                k[ry_:ry_ + 4, rx_:rx_ + 2] = .9                        # the flame, small and doubled in the glass
                k[ry_ - 2:ry_ + 7, rx_ - 2:rx_ + 4] = np.maximum(k[ry_ - 2:ry_ + 7, rx_ - 2:rx_ + 4], .22)
                dull = dull + k[..., None] * np.array([1.0, .72, .38])
    out = np.where(g[..., None], dull, out)
    for (X0, Y0, X1, Y1) in getattr(car, 'deck_rects', []):
        m = (xs >= X0) & (xs < X1) & (ys >= Y0) & (ys < Y1)
        out = np.where(m[..., None], sc * (.8 if mode == 'day' else .7), out)
    if mode == 'night' and getattr(car, 'ghoul_glass', False):
        X0, Y0, X1, Y1 = car.door_glass[1]
        cx_, top_ = (X0 + X1) / 2 + 2, Y0 + 12
        u = (xs - cx_)
        v = ys - top_
        head = (u / 7) ** 2 + ((v - 7) / 8) ** 2 <= 1
        shoulders = (v > 12) & (np.abs(u) < 9 + (v - 12) * 1.2)
        sil = (head | shoulders) & (xs >= X0) & (xs < X1) & (ys >= Y0) & (ys < Y1)
        out = np.where(sil[..., None], out * .25 + np.array([.02, .02, .03]), out)
        for ex in (-3, 2):
            m = (np.abs(xs - (cx_ + ex)) < 1) & (np.abs(ys - (top_ + 6)) < .6)
            out = np.where(m[..., None], np.array([.78, .74, .52]), out)
    if mode == 'night':
        out = np.where(car.emit[..., None], a, out)
    return out


def light_bg(car, mode, scen, grime=0.0):
    """the car without its people, lit, its windows showing the world (what stands behind every head)"""
    gs_ = car.glass_seen
    car.glass_seen = car.glass_bg
    out = light(car, car.bg_nopeople, mode, scen, grime=grime)
    car.glass_seen = gs_
    return out


def light(car, a, mode, scen=None, t=0.0, grime=0.0, glass=True):
    """day: the sun through the back windows lying on the floor and the seats in slanted pools with the glazing bars'
    shadows, the near windows' light along the corridor; night (the plan's night-horror state: lamps out but one): a dark
    cool ambient, the one lit lamp lifting only its own bay's wall and floor in hard steps, a faint moon through the
    glass; the windows show the world outside at its own light; lamp glass is the brightest pixel"""
    ys, xs = np.mgrid[0:CH, 0:CW].astype(np.float32)
    Xc = xs - FX0
    if mode == 'day':
        amb = np.array([.92, .89, .84], np.float32)
        Lw = np.zeros((CH, CW), np.float32)
        for (X0, Y0, X1, Y1) in car.win_rects:
            v = ys - FY0
            u = xs - (X0 + v * .3)
            pool = (u > -2) & (u < (X1 - X0) + 3) & (v > 1) & (v < 118)
            bar = np.abs(u - (X1 - X0) / 2) < 1.5 if car.cls in ('second', 'first', 'dining') else (np.abs(v - 52) < 2.5)
            k = np.clip(1 - v / 128, 0, 1) * pool * np.where(bar, .3, 1)
            Lw += nd.gaussian_filter(k.astype(np.float32), 1.0) * .62
        for ncx in car.near_glass:
            v = (FY0 + DEPTH) - ys
            u = xs - sx(ncx)
            pool = (np.abs(u - v * .2) < car.K['glass_w'] / 2 + 2) & (v > 0) & (v < 46)
            Lw += nd.gaussian_filter((pool * np.clip(1 - v / 52, 0, 1)).astype(np.float32), 1.2) * .3
        Lw = np.minimum(Lw, .8)
        out = a * amb * (1 + Lw[..., None] * np.array([.95, .82, .58], np.float32))
        back = (ys < FY0) & (ys > FY0 - WALL)                      # the window wall is against the light: a step down
        out = np.where(back[..., None] & ~car.glass[..., None], out * .9, out)
    else:
        # the night (r3): each lamp's pool is ONE rough ellipse round the lamp, falling off along the W0 curve in four
        # flat bands across the wall, the floor and everything on them alike (never cut at furniture, partitions or the
        # ceiling); its top stays under the cornice, so no pool is a floor-to-ceiling column; the open door's spill lies
        # on the corridor floor in the same bands
        amb = np.array([.2, .2, .3], np.float32)
        Lt = np.zeros((CH, CW, 3), np.float32)
        lvl = np.zeros((CH, CW), np.float32)
        ids = car.idmap
        isit = ids >= 0
        Zp = ys - FY0
        Hh = FY0 - ys
        Zi = np.where(isit, np.array([it[5][1] for it in car.items] + [0], np.float32)[ids], Zp)
        room = car.floor_mask | ((ys < FY0) & (Hh < WALL) & (Xc >= 0) & (Xc < L)) | isit
        EDGE = np.array([.38, .62, .82, 1.0], np.float32)
        LEV = np.array([1.0, .66, .4, .2, 0.0], np.float32)
        focal_x = None
        for li, lp in enumerate(car.lamps):
            if not lp['lit']:
                continue
            lx_ = sx(lp['x'])
            lh = lp['h']
            if lp['focal']:
                focal_x = lp['x']
            rx = lp.get('R', 140) * 1.35 if not lp.get('walls') else max(170, (lp['bay'][1] - lp['bay'][0]) * 1.6)
            top_y = FY0 - (WALL * .85 - 4)                                # the pool's top: under the cornice
            cy = FY0 - lh                                                # centred on the lamp: it falls off from there
            ry_up = max(8, cy - top_y)
            ry_dn = lp.get('ry_dn', 215)
            dx = (xs - lx_) / rx
            dy = (ys - cy) / np.where(ys < cy, ry_up, ry_dn)
            ang = np.arctan2(dy, dx)
            rough = 1 + .06 * np.sin(ang * 3 + car.seed + li) + .04 * np.sin(ang * 5 + 2 * car.seed) \
                + .025 * np.sin(ang * 9 + 3 * car.seed)
            d = np.sqrt(dx ** 2 + dy ** 2) * rough
            band = np.searchsorted(EDGE, d)
            band = np.where(room, band, 4)
            band = np.where((ys < FY0) & (Hh > WALL * .85) & ~isit, 4, band)     # never the top of the wall
            lv = LEV[np.clip(band, 0, 4)] * lp['s']
            Lt += lv[..., None] * (np.array(lp['col'], np.float32) / 255)
            lvl = np.maximum(lvl, lv)
        # far from the focal light the car sinks darker (fear), but floors and the near benches stay a step off black
        far = np.clip((np.abs(Xc - focal_x) - 260) / 360, 0, 1) if focal_x is not None else 0
        near = np.clip((Zi - 60) / 100, 0, 1)
        ambm = amb * ((1 - .3 * far) * (1 + .22 * near))[..., None]
        lum_ = (a @ np.array([.299, .587, .114], np.float32))[..., None]
        ag = a * .45 + lum_ * .55                                   # lit things are warmed: green goes olive, not mint
        litk = np.clip(lvl / .4, 0, 1)[..., None]                    # in the light, the blue ambient gives way
        out = a * ambm * (1 - .7 * litk) + ag * Lt * 1.4
        pale = (lvl == 0) & (lum_[..., 0] > .6)                      # cloths and linen out of the light: dim grey-lilac
        out = np.where(pale[..., None], lum_ * np.array([.21, .2, .27], np.float32), out)
        mx = out.max(-1, keepdims=True)                              # the lamp glass stays the brightest pixel
        out = np.where(mx > .84, out * (.84 / np.maximum(mx, 1e-6)), out)
        car.light_map = lvl
        car.room_mask = room
        for (X0, Y0, X1, Y1) in car.win_rects:                      # the moon, cool and faint, through the glass
            v = ys - FY0
            u = xs - (X0 + v * .3)
            pool = (u > -2) & (u < (X1 - X0) + 3) & (v > 1) & (v < 100)
            k = nd.gaussian_filter((pool * np.clip(1 - v / 110, 0, 1)).astype(np.float32), 2)
            out += a * k[..., None] * np.array([.05, .07, .13], np.float32)
    car.lit_base = out.copy()
    if glass:
        out = glass_pass(car, out, a, mode, scen, t, grime=grime)
    elif mode == 'night':
        out = np.where(car.emit[..., None], a, out)
    return out


def to_img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


# ---------------------------------------------------------------- sleepers (voxels) and their heads
def body_under(V, x0, x1, z0, z1, h0, mat='blank3', part=0, pillow=None, sheet=None):
    """a sleeper under a blanket along the berth, the head end at z0: the shoulders' rise, the long low body, the feet
    tenting the blanket at the end; the blanket turned down at the shoulders (over a sheet in the dearer classes) and
    its folds a step darker; a pillow (or a rolled coat) under the head"""
    x, z, h = V.x, V.z, V.h
    cx = (x0 + x1) / 2
    rx = (x1 - x0) / 2
    zs = z0 + 12
    u = (z - zs) / max(1, (z1 - zs))
    prof = 7 + 2 * np.exp(-((u - .08) / .12) ** 2) - 2 * np.clip(u - .5, 0, .5) + 4 * np.exp(-((u - .97) / .05) ** 2)
    nx = (x - cx) / rx
    m = (np.abs(nx) <= 1) & (z >= zs) & (z < z1) & (h >= h0) & (h < h0 + prof * np.sqrt(np.clip(1 - nx ** 2, 0, 1)) + 1)
    V.put(m, mat, np.where(nx < -.35, 4, np.where(nx < .35, 3, 2)), 2, part)
    V.put(m & ((((z.astype(int) * 2 + (x.astype(int) // 2)) % 13) == 0)), mat, 2, 1, part)
    edge = m & (z >= zs) & (z < zs + 3)
    V.put(edge, sheet or mat, 5, 4, part)
    if pillow:
        pz0, pz1, pm = pillow
        pm_ = (((x - cx) / (rx + 3)) ** 2 + ((z - (pz0 + pz1) / 2) / ((pz1 - pz0) / 2)) ** 2 + ((h - h0) / 6) ** 2 <= 1) & (h >= h0)
        V.put(pm_, pm, np.where((x - cx) / (rx + 3) < -.2, 5, 4), 3, part)
        V.put(pm_ & (np.abs(z - pz1 + 1.5) < 1), pm, 3, 2, part)          # the pillow's dent under the head
    return m


def seat_prop(V, cx, zc, h0, kind, rr, part=0):
    """something left on an empty seat: a bundle, a basket, a folded coat, a newspaper"""
    x, z, h = V.x, V.z, V.h
    if kind == 'bundle':
        m = (((x - cx) / 8) ** 2 + ((z - zc) / 9) ** 2 + ((h - h0) / 9) ** 2 <= 1) & (h >= h0)
        V.put(m, 'buff', np.where(x < cx - 2, 5, 4), 3, part)
        V.put(m & (np.abs(z - zc) < .7), 'cur3b', 2, 2, part)
    elif kind == 'basket':
        V.put((np.abs(x - cx) < 7) & (np.abs(z - zc) < 8) & (h >= h0) & (h < h0 + 9), 'straw',
              np.where((z.astype(int) % 4) == 0, 3, 4), np.where((h.astype(int) % 3) == 0, 2, 3), part)
        V.put((np.abs(x - cx) < 1) & (np.abs(z - zc) < 8) & (h >= h0 + 9) & (h < h0 + 14), 'straw', 4, 3, part)
        V.put((np.abs(x - cx) < 6) & (np.abs(z - zc) < 7) & (h >= h0 + 8) & (h < h0 + 9), 'cloth', 4, 3, part)
    elif kind == 'coat':
        V.put((np.abs(x - cx) < 9) & (np.abs(z - zc) < 10) & (h >= h0) & (h < h0 + 4), rr.choice(['cloth', 'blank3', 'iron']),
              np.where((z.astype(int) % 6) == 0, 2, 3), 2, part)
    else:
        V.put((np.abs(x - cx) < 7) & (np.abs(z - zc) < 9) & (h >= h0) & (h < h0 + 1), 'paper', np.where((z.astype(int) % 3) == 0, 3, 5), 4, part)


def shut_eyes(im):
    """eyes closed on a front-facing frame: the eye boxes under the lash row filled with the face's skin, one dark curved
    line for each closed lid"""
    a = np.asarray(im).copy()
    rgb = a[..., :3].astype(int)
    lum = rgb.sum(-1)
    op = a[..., 3] > 0
    W_ = a.shape[1]
    c0, c1 = W_ // 2 - 16, W_ // 2 + 16
    wr = [r for r in range(44, 64) if ((lum[r, c0:c1] > 600) & op[r, c0:c1]).sum() >= 2]
    lash = (min(wr) - 1) if wr else 51
    wcols = np.zeros(c1 - c0, bool)
    for r in wr:
        wcols |= (lum[r, c0:c1] > 600) & op[r, c0:c1]
    row = nd.binary_dilation(wcols, iterations=3) | ((lum[lash, c0:c1] < 130) & op[lash, c0:c1] & nd.binary_dilation(wcols, iterations=5))
    from collections import Counter
    sk = Counter(tuple(rgb[r, c]) for r in range(lash + 7, lash + 9) for c in range(c0, c1) if op[r, c]).most_common(1)[0][0]
    sk = np.array(sk)
    runs, cur = [], None
    for i, d in enumerate(row):
        if d and cur is None:
            cur = i
        if not d and cur is not None:
            runs.append((cur + c0, i - 1 + c0)); cur = None
    if cur is not None:
        runs.append((cur + c0, c1 - 1))
    for (r0, r1) in runs:
        if r1 - r0 < 3:
            continue
        for r in range(lash, lash + 7):
            for c in range(r0 - 1, r1 + 2):
                if op[r, c] and np.abs(rgb[r, c] - sk).sum() > 40:
                    a[r, c, :3] = sk
        for c in range(r0, r1 + 1):
            rr_ = lash + 3 if r0 + 1 <= c <= r1 - 1 else lash + 2
            a[rr_, c, :3] = (60, 28, 22)
    return Image.fromarray(a, 'RGBA')


def head_img(look, v):
    """the sleeper's head and neck, eyes shut, cropped from the idle frame (hats off in bed)"""
    if v is not None:
        v = (v[0], v[1], v[2], 'scarf' if v[3] == 'scarf' else None) + tuple(v[4:])
    _CUR['v'] = v
    im = i0.frame(look, 'idle', 'S')
    _CUR['v'] = None
    im = shut_eyes(im)
    return im.crop((0, 28, im.width, 76))


def add_head(car, look, v, x, z, h, sort, rot=0):
    im = head_img(look, v)
    if rot:
        im = Image.fromarray(np.rot90(np.asarray(im), rot).copy(), 'RGBA')
    a = np.asarray(im)
    ys_, xs_ = np.nonzero(a[..., 3])
    cx = (xs_.min() + xs_.max()) / 2
    cy = 28 if not rot else (ys_.min() + ys_.max()) / 2
    car.people.append((im, sx(x) - cx, sy(z, h) - cy, sort, 'sleeper', (x, z + 30)))


# ---------------------------------------------------------------- a compartment (Third or Second): benches, people
def compartment(car, x0, w, k, cls, night, seed, fill, comp_d=96, bench_fn=None, sit_h=26, uppers=False, props=True,
                hip_off=14):
    """one compartment at car x0, w wide: a bench against each partition facing in (four to a Third bench, three to a
    Second), the passengers sat with room between them (no two side by side so every one reads), things left on the
    empty seats; by night the benches made down as berths with their sleepers, an upper let down on its chains where
    someone sleeps above"""
    rr = np.random.RandomState(seed)
    n_per = 4 if cls == 'third' else 3
    zs = [(i + .5) * comp_d / n_per for i in range(n_per)]
    pats = ([(0, 2), (1, 3), (0, 3), (1,), (2,), (0, 2), (1, 3)] if n_per == 4 else [(0, 2), (1,), (0,), (2,), (0, 2)])
    benches = []
    for side, facing in ((0, 'E'), (1, 'W')):
        V = bench_fn(comp_d, facing, seed + side) if bench_fn else bench3(comp_d, facing, seed + side)
        bx = x0 + 2 if side == 0 else x0 + w - V.W - 2
        seat_x0, seat_x1 = (9, V.W - 1) if facing == 'E' else (1, V.W - 9)
        up_here = night and uppers and (side == (k % 2))
        if night:
            up = Vox(V.W, comp_d, 118)
            up.m[:, :, :V.H] = V.m
            up.tp[:, :, :V.H] = V.tp
            up.fr[:, :, :V.H] = V.fr
            up.pt[:, :, :V.H] = V.pt
            up.mats = list(V.mats)
            V = up
            blank = 'blank3' if cls == 'third' else 'moq2'
            pill = 'buff' if cls == 'third' else 'linen'
            sheet = None if cls == 'third' else 'linen'
            if rr.rand() < .9:
                body_under(V, seat_x0 + 4, seat_x1 - 4, 4, comp_d - 6, sit_h, blank, 0, pillow=(3, 19, pill), sheet=sheet)
                if not up_here:
                    car._heads.append((passenger(int(rr.randint(10 ** 5)), cls), bx + (seat_x0 + seat_x1) / 2, 10, sit_h + 7, sy(comp_d) - .4))
            if up_here:
                ub0, ub1 = (3, V.W - 1) if facing == 'E' else (1, V.W - 3)
                V.box(ub0, ub1, 2, comp_d - 2, 72, 76, 'slat3' if cls == 'third' else 'teak', 4, 3)
                V.box(ub0, ub1, comp_d - 3, comp_d - 2, 68, 76, 'castiron', 3, 2)
                for t_ in np.linspace(0, 1, 48):                         # the chain, from the board's corner to the wall
                    cx_ = (ub1 - 2) + ((ub0 + 1) - (ub1 - 2)) * t_ if facing == 'E' else (ub0 + 1) + ((ub1 - 2) - (ub0 + 1)) * t_
                    V.box(cx_, cx_ + 1, comp_d - 4, comp_d - 3, 76 + 40 * t_, 77 + 40 * t_, 'iron', 4, 4)
                body_under(V, ub0 + 2, ub1 - 2, 4, comp_d - 6, 76, blank, 0, pillow=(4, 18, pill), sheet=sheet)
                car._heads.append((passenger(int(rr.randint(10 ** 5)), cls), bx + (ub0 + ub1) / 2, 10, 83, sy(comp_d) + .2))
        P_ = None
        seats = []
        for i, zc in enumerate(zs):
            hipx = bx + (V.W - hip_off if facing == 'W' else hip_off)
            seats.append((hipx, zc, sit_h, facing, i))
        if not night:
            pat = pats[rr.randint(len(pats))] if rr.rand() < fill else ()
            room_left = (3 if k % 3 == 0 else 2) - car.__dict__.setdefault('_comp_count', {}).get(k, 0)
            pat = tuple(pat[:max(0, min(len(pat), room_left, 2 if side == 0 else 1))])
            for (hx_, zc, hs_, fc, i) in seats:
                if i in pat:
                    look, v = passenger(int(rr.randint(10 ** 5)), cls)
                    slump = (k % 3 == 1) and i == pat[0]                    # one dozing, slumped, in every few
                    person_sit(car, look, v, fc, hx_, zc, hs_, sort=sy(zc) + .3, slump=slump)
                    car._comp_count[k] = car._comp_count.get(k, 0) + 1
                elif props and rr.rand() < .55:
                    seat_prop(V, (seat_x0 + seat_x1) / 2, zc, sit_h, ['bundle', 'basket', 'coat', 'paper'][rr.randint(4)], rr)
        P_ = place(car, V, bx, 0, f'bench_{k}_{side}', layers=((0,), (1,)), sorts=[sy(0) + .2, sy(comp_d) - .5])
        for (hx_, zc, hs_, fc, i) in seats:
            car.seats.append((hx_, zc, hs_, fc, P_.name))
        if night:
            car.lies.append((bx + V.W / 2, comp_d / 2, sit_h, P_.name))
            if up_here:
                car.lies.append((bx + V.W / 2, comp_d / 2, 76, P_.name))
        benches.append((P_, seats))
    return benches


def finish_heads(car):
    for hd in car._heads:
        ((look, v), x, z, h, sort) = hd[:5]
        add_head(car, look, v, x, z, h, sort, rot=hd[5] if len(hd) > 5 else 0)
    car._heads = []


def steam_cock(x0=0):
    """the vestibule's steam cock: the heating pipe rising out of the floor to a valve with a wheel"""
    V = Vox(18, 14, 30)
    V.box(6, 10, 4, 8, 0, 18, 'castiron', 3, 2)
    V.box(3, 13, 3, 9, 18, 22, 'brass', 4, 3)
    x, z, h = V.x, V.z, V.h
    wheel = (np.abs(np.hypot(x - 8, z - 6) - 5) < 1.2) & (h >= 24) & (h < 26)
    V.put(wheel, 'iron', 4, 3)
    V.box(7, 9, 5, 7, 22, 25, 'iron', 3, 2)
    return V


def vestibule(car, end, seed=0):
    """a vestibule: the steam cock in its corner, the car's number board over the side door and its place range"""
    vx = 0 if end == 'front' else L - T
    place(car, steam_cock(), vx + 4, 4, 'steam_cock', sorts=[sy(18)])
    wall_decal(car, plate_board(f'CAR {car.number}'), vx + 12, WALL - 6, 'car_board')
    if getattr(car, 'range_txt', None):
        txt = car.range_txt[0 if end == 'front' else 1]
        if txt:
            wall_decal(car, plate_board(txt, 'enamel', 'quiltb'), vx + 32 - (len(txt) * 4 + 5) // 2, 50, 'range_board')


# ---------------------------------------------------------------- car 14: THIRD, the compartment coach
def car_third(night=False, look='m_tee_swept'):
    """THIRD compartment coach, car 14 (berths 209-240): a lavatory at each end; 8 compartments 1.5 tiles long, a
    slatted bench of four against each partition (a berth by night, an upper let down on chains above it); the side
    corridor 0.875 tile wide behind a wall cut to a stub, sliding doors with number plates; the coal stove, coal box and
    the luggage pile (a hiding place) at the rear; bare boards worn pale down the corridor; matchboard, iron, enamel, an
    oil lamp on every second pier, one tin cup on a chain. By day it is full: eight to a compartment, bundles on the
    racks. By night the lamps are out but one."""
    car = Car('third', 14, 'Third, compartment coach', seed=14)
    car.range_txt = ('185-208', '241-272')
    car.wornlane = (104, 152)
    comps = [128 + 96 * k for k in range(8)]
    car.windows = [(96, 24, 'frost')] + [(x0 + 48, 46, 'sash') for x0 in comps] + [(960, 46, 'sash'), (1056, 24, 'frost')]
    car.near_windows = [x0 + 48 for x0 in comps] + [960]
    car.walk = [(T, L - T, 106, 150)]
    place(car, lavatory(64, 104, 'matchb', door_x=(16, 46)), 64, 0, 'lavatory_front', sorts=[sy(104)])
    place(car, lavatory(64, 104, 'matchb', door_x=(16, 46), plate='ENGAGED'), 1024, 0, 'lavatory_rear', sorts=[sy(104)])
    for k, x0 in enumerate(comps + [896]):
        place(car, partition(96), x0 - 4, 0, f'partition_{k}', sorts=[sy(0) + .1])
    place(car, partition(104), 1020, 0, 'partition_lav', sorts=[sy(0) + .1])
    place(car, partition(104), 124, 0, 'partition_lavf', sorts=[sy(0) + .1])
    fills = [.9, 1.0, .75, .9, 1.0, .85, .7, .95]
    for k, x0 in enumerate(comps):
        compartment(car, x0, 96, k, 'third', night, 140 + k * 7, fills[k], uppers=k in (1, 3, 6))
        place(car, rack(62, seed=300 + k, load=not night or k % 2 == 0), x0 + 28, 0, f'rack_{k}', sorts=[sy(0)], shadow=False)
        if k % 2 == 0:
            lit = night and k == 4
            S_, fl = oil_lamp3(lit=lit)
            wall_decal(car, S_, x0 + 6, 100, f'lamp_{k}', emit=fl if lit else None)
            lamp(car, x0 + 17, 2, 84, walls=True, lit=lit, focal=lit, bay=(x0, x0 + 96), rw=40, rx=56, ry=70, zp=60,
                 spill=(x0 - 64 + 30 + 62, x0 - 64 + 66 + 62, 104) if lit else None)
    # the corridor wall, its doors and plates
    doors = [(x0 - 64 + 30, x0 - 64 + 66) for x0 in comps]
    plates = [(x0 - 64 + 6, str(209 + 4 * k)) for k, x0 in enumerate(comps)]
    closed = set(range(8)) if night else {1, 6}
    place(car, corridor_wall(896 - 64 + 4, doors=doors, plates=plates, closed=closed), 64 + 64 - 2, 96, 'corridor_wall',
          sorts=[sy(104) + .1])
    # the rear: the stove, its coal box, the luggage pile; the water can on the wall by the front lavatory
    place(car, stove3(night=night), 904, 2, 'stove', sorts=[sy(46)])
    place(car, luggage_pile(5), 950, 40, 'luggage_pile', sorts=[sy(90)])
    place(car, water_can(), 1000, 0, 'water_can', sorts=[sy(14)])
    wall_decal(car, notice('NO SPITTING'), 990, 112, 'notice1')
    wall_decal(car, notice('PULL CORD', 'TO STOP'), 70, 112, 'notice2')
    vestibule(car, 'front')
    vestibule(car, 'rear')
    if night:
        finish_heads(car)
        person_stand(car, look, None, 'S', 566, 124)
    else:
        person_stand(car, look, None, 'S', 664, 130)
        lk, v = passenger(7, 'third')
        person_stand(car, lk, v, 'S', 330, 132, name='passenger')
    return car


# ---------------------------------------------------------------- SECOND and FIRST seats, and the fittings
def plush(V, m, mat, cx, cz, ch, rx, rz, rh, part=0, base=0.0):
    """shade a soft volume as a dome lit from the top left: its tops by the slope, its front a step down"""
    x, z, h = V.x, V.z, V.h
    nx = (x - cx) / max(rx, 1)
    nz = (z - cz) / max(rz, 1)
    nh = (h - ch) / max(rh, 1)
    bt = -.55 * nx - .4 * nz + .3 + base
    top = np.where(bt > .6, 5, np.where(bt > .15, 4, np.where(bt > -.35, 3, 2)))
    bf = -.55 * nx + .3 * nh + base
    front = np.where(bf > .35, 4, np.where(bf > -.25, 3, 2))
    V.put(m, mat, top, front, part)


def bench2(zlen, facing='E', seed=0):
    """SECOND: the padded bench of three: a teak base and end panel (no iron), three seat cushions each its own soft dome
    with a dark seam between them, the back padded and buttoned in a diamond under a thick lit top roll, an arm at the aisle
    end, a brass footrest bar. Seat top 28 px, 28 px a person. Parts: 0 the body, 1 the near end panel and arm"""
    W, H = 34, 60
    V = Vox(W, zlen, H)
    x, z, h = V.x, V.z, V.h
    V.box(10, 33, 2, zlen - 2, 0, 20, 'teak', 3, 2)
    n = 3
    cl = (zlen - 6) / n
    for i in range(n):
        z0, z1 = 3 + i * cl + .5, 3 + (i + 1) * cl - .5
        cz = (z0 + z1) / 2
        cush = (x >= 10) & (x < 33) & (z >= z0) & (z < z1) & (h >= 20) & \
               (h < 25 + 3 * np.sqrt(np.clip(1 - ((z - cz) / (cl / 2)) ** 2, 0, 1)) * np.sqrt(np.clip(1 - ((x - 21) / 12) ** 2, 0, 1)))
        plush(V, cush, 'moq2', 18, cz - cl * .2, 28, 13, cl / 2, 6, base=.15)
        V.put(cush & (x >= 31), 'moq2', 4, 3)                            # the piped front edge
    lean = np.clip((h - 28) / 22, 0, 1) * 5
    back = (x >= 4 - lean + 2) & (x < 10 - lean + 2) & (z >= 3) & (z < zlen - 3) & (h >= 27) & (h < 50)
    V.put(back, 'moq2', 3, 2)
    for zc in np.arange(10, zlen - 6, 13):                               # buttons in a diamond, each its own tuft
        for j, hc in enumerate((33, 41)):
            zz_ = zc + (6 if j else 0)
            V.put((np.abs(z - zz_) < 1) & (np.abs(h - hc) < 1) & back, 'moq2', 1, 1)
            V.put((np.abs(z - zz_) < 3) & (np.abs(z - zz_) >= 1) & (np.abs(h - hc) < 1) & back, 'moq2', 4, 3)
    roll = (np.hypot(x - 4.5, h - 52) < 5) & (z >= 3) & (z < zlen - 3)
    V.put(roll, 'moq2', np.where((x < 5) & (h > 54), 5, 4), np.where(h > 52, 3, 2))
    V.put(roll & (np.abs(x - 3.5) < 1) & (h > 55), 'moq2', 5, 4)        # the roll's lit crest
    V.box(0, 3, 0, zlen, 0, 58, 'teak', 3, 2)
    V.cut((x >= 10) & (x < 12) & (h >= 20) & (h < 27) & (z >= 3) & (z < zlen - 3))      # the gap under the back
    # the near end: a teak end panel up to a padded arm
    V.box(4, 33, zlen - 3, zlen, 0, 34, 'teak', 4, 3, part=1)
    V.put((x >= 6) & (x < 31) & (z >= zlen - 3) & (h >= 6) & (h < 28) & ~((x >= 8) & (x < 29) & (h >= 8) & (h < 26)), 'teak', 4, 4, part=1)
    arm = (x >= 6) & (x < 33) & (z >= zlen - 7) & (z < zlen) & (h >= 34) & (h < 38)
    plush(V, arm, 'moq2', 14, zlen - 4, 37, 14, 4, 2, part=1, base=.25)
    V.box(26, 34, 2, zlen - 2, 3, 5, 'brass', 4, 4)
    wear(V, seed, ['moq2'], n=3, r=4, d=-1)
    V.lip = [(33, 3, zlen - 3, 1)]
    if facing == 'W':
        flipx(V)
        V.lip = [(W - 33, 3, zlen - 3, -1)]
    return V


def bench3s(zlen, facing='E', seed=0):
    """THIRD open-section bench: the slatted bench, two to a bench"""
    return bench3(zlen, facing, seed)


def sofa1(zlen=96, facing='E', seed=0, made=False):
    """FIRST: the sofa-berth across the cabin: a mahogany frame with a carved end, the seat and back in buttoned claret
    plush (deep buttons, every tuft its own dome), a gold lace band along the back's top, an arm at the aisle end with a
    scrolled front. Back 58 px (29 at 1x), seat top 30. By night made up: a sheet, the claret coverlet, a pillow.
    Parts: 0 the body, 1 the near arm"""
    W, H = 40, 64
    V = Vox(W, zlen, H)
    x, z, h = V.x, V.z, V.h
    V.box(10, 39, 2, zlen - 2, 0, 18, 'mahog', 3, 2)
    V.put((x >= 10) & (x < 39) & (z >= zlen - 3) & (z < zlen - 2) & (h >= 4) & (h < 14), 'mahog', 4, 4)
    V.box(12, 37, zlen - 2, zlen - 1, 6, 12, 'gold', 4, 3)
    seat = (x >= 9) & (x < 39) & (z >= 3) & (z < zlen - 3) & (h >= 18) & (h < 30 - 3 * np.clip((x - 34) / 5, 0, 1))
    plush(V, seat, 'claret', 20, zlen / 2, 30, 15, zlen / 2, 8, base=.1)
    lean = np.clip((h - 30) / 28, 0, 1) * 6
    back = (x >= 2 - lean + 3) & (x < 12 - lean + 3) & (z >= 3) & (z < zlen - 3) & (h >= 28) & (h < 58)
    plush(V, back, 'claret', 7, zlen / 2, 44, 6, zlen / 2, 16, base=0)
    for zc in np.arange(8, zlen - 4, 10):                                    # deep buttons in a diamond
        for i, hc in enumerate((36, 44, 52)):
            zz = zc + (5 if i % 2 else 0)
            V.put((np.abs(z - zz) < 1) & (np.abs(h - hc) < 1) & back, 'claret', 1, 1)
    V.put((z >= 3) & (z < zlen - 3) & (h >= 56) & (h < 59) & (x >= 0) & (x < 9), 'linen', 5, 4)     # the lace band
    V.put((z >= 3) & (z < zlen - 3) & (h >= 55) & (h < 56) & (x >= 0) & (x < 9) & ((z.astype(int) % 3) == 0), 'linen', 3, 3)
    V.box(0, 4, 0, zlen, 0, 60, 'mahog', 3, 2)
    V.box(0, 4, 0, zlen, 58, 61, 'gold', 4, 4)
    # the arm at the aisle end
    arm = (x >= 5) & (x < 39) & (z >= zlen - 8) & (z < zlen) & (h >= 18) & (h < 38)
    V.put(arm, 'mahog', 3, 3, 1)
    armtop = (x >= 5) & (x < 40) & (z >= zlen - 9) & (z < zlen) & (h >= 36) & (h < 41)
    plush(V, armtop, 'claret', 16, zlen - 5, 40, 18, 5, 3, part=1, base=.25)
    sc_ = (np.hypot(x - 36, h - 34) < 5) & (z >= zlen - 1) & (z < zlen)
    V.put(sc_, 'gold', 4, 4, 1)
    V.put((np.hypot(x - 36, h - 34) < 2) & (z >= zlen - 1), 'mahog', 1, 1, 1)
    if made:
        bed = (x >= 9) & (x < 39) & (z >= 6) & (z < zlen - 9) & (h >= 30) & (h < 34)
        V.put(bed, 'linen', 5, 4)
        cov = (x >= 9) & (x < 40) & (z >= 26) & (z < zlen - 9) & (h >= 33) & (h < 36)
        plush(V, cov, 'claret', 22, zlen / 2, 36, 16, zlen / 2, 2, base=.15)
        V.put((x >= 9) & (x < 40) & (z >= 26) & (z < 29) & (h >= 33) & (h < 37), 'linen', 5, 5)
        pil = (((x - 24) / 13) ** 2 + ((z - 14) / 7) ** 2 + ((h - 33) / 5) ** 2 <= 1) & (h >= 33)
        plush(V, pil, 'linen', 22, 13, 35, 13, 7, 4, base=.3)
    wear(V, seed, ['claret'], n=3, r=4, d=-1)
    V.lip = [(39, 3, zlen - 9, 1)]
    if facing == 'W':
        flipx(V)
        V.lip = [(W - 39, 3, zlen - 9, -1)]
    return V


def armchair1(facing='S', seed=0, worn=False):
    """FIRST: the buttoned armchair (redrawn first: the owner's 'plush chairs' note): a mahogany frame on short turned legs
    with brass castor cups, a deep seat cushion with piping, the back buttoned in a diamond up to a carved top rail with a
    gold line, a lace antimacassar over the top, rolled arms with scrolled fronts. Built facing S; E and W are the same
    chair turned. Back 58, seat top 30, 34 px across the seat. Parts: 0 back and seat, 1 the arms and front"""
    W, D, H = 54, 44, 64
    V = Vox(W, D, H)
    x, z, h = V.x, V.z, V.h
    cx = W / 2
    for (lx, lz) in ((6, 6), (W - 10, 6), (6, D - 8), (W - 10, D - 8)):          # legs and castor cups
        V.box(lx, lx + 4, lz, lz + 4, 2, 12, 'mahog', 3, np.where(V.x < lx + 1.5, 4, 2))
        V.box(lx - .5, lx + 4.5, lz - .5, lz + 4.5, 0, 2, 'brass', 4, 4)
    V.box(4, W - 4, 4, D - 4, 12, 18, 'mahog', 3, 3)                          # the seat rail
    V.box(5, W - 5, D - 5, D - 4, 15, 17, 'gold', 4, 4)
    V.put((x >= 5) & (x < W - 5) & (z >= D - 4) & (z < D - 3) & (h >= 10) & (h < 15) & ((x.astype(int) % 3) == 0), 'gold', 3, 3)
    seat = (x >= 10) & (x < W - 10) & (z >= 10) & (z < D - 4) & (h >= 18) & (h < 30 - 3 * np.clip((z - (D - 8)) / 4, 0, 1))
    plush(V, seat, 'claret', cx - 4, D / 2, 30, 17, 14, 8, base=.15)
    V.put((x >= 10) & (x < W - 10) & (z >= D - 5) & (z < D - 4) & (h >= 24) & (h < 28), 'claret', 5, 5)    # piping
    lean = np.clip((h - 28) / 30, 0, 1) * 7
    back = (x >= 8) & (x < W - 8) & (z >= 3 - lean + 4) & (z < 12 - lean + 4) & (h >= 26) & (h < 56)
    back &= ((x - cx) / (W / 2 - 8)) ** 2 + (np.clip(h - 46, 0, None) / 14) ** 2 <= 1
    plush(V, back, 'claret', cx - 6, 8, 42, W / 2 - 8, 6, 16, base=-.05)
    for i, hc in enumerate((34, 42, 50)):
        for k in range(-2, 3):
            bx = cx + k * 8 + (4 if i % 2 else 0)
            if abs(bx - cx) < W / 2 - 12:
                V.put((np.abs(x - bx) < 1) & (np.abs(h - hc) < 1) & back, 'claret', 1, 1)
    rail = (x >= 8) & (x < W - 8) & (z >= 0) & (z < 6) & (h >= 54) & (h < 60) & (((x - cx) / (W / 2 - 8)) ** 2 + ((h - 54) / 7) ** 2 <= 1)
    V.put(rail, 'mahog', 4, 3)
    V.put(rail & (h >= 58), 'gold', 5, 4)
    lace = (x >= 16) & (x < W - 16) & (z >= 3) & (z < 9) & (h >= 47) & (h < 57) & back.any() if False else \
        (x >= 16) & (x < W - 16) & (z >= 3) & (z < 10) & (h >= 47) & (h < 56)
    V.put(lace & (V.m >= 0), 'linen', np.where(((x.astype(int) + h.astype(int)) % 3) == 0, 4, 5), np.where(((x.astype(int) + h.astype(int)) % 3) == 0, 3, 4))
    V.put((x >= 16) & (x < W - 16) & (z >= 3) & (z < 10) & (np.abs(h - 47) < .6) & ((x.astype(int) % 2) == 0) & (V.m >= 0), 'linen', 2, 2)
    for (ax0, ax1) in ((2, 11), (W - 11, W - 2)):                              # rolled arms with scrolled fronts
        arm = (x >= ax0) & (x < ax1) & (z >= 6) & (z < D - 2) & (h >= 16) & (h < 36)
        V.put(arm, 'claret', 3, 2, 1)
        roll = (np.hypot(x - (ax0 + ax1) / 2, h - 36) < 5) & (z >= 6) & (z < D - 2)
        plush(V, roll, 'claret', (ax0 + ax1) / 2 - 2, D / 2, 38, 5, D / 2, 4, part=1, base=.2)
        V.put((np.hypot(x - (ax0 + ax1) / 2, h - 36) < 4) & (z >= D - 3) & (z < D - 2), 'claret', 3, 3, 1)
        V.put((np.hypot(x - (ax0 + ax1) / 2, h - 36) < 1.5) & (z >= D - 3) & (z < D - 2), 'gold', 4, 4, 1)
    wear(V, seed, ['claret'], n=3, r=3, d=-1)
    return V


def turn(V, facing):
    """the same chair turned: S as built, N from behind, E and W side on (x and z swapped)"""
    if facing == 'S':
        return V
    W, D, H = V.W, V.D, V.H
    if facing == 'N':
        out = Vox(W, D, H)
        out.mats = list(V.mats)
        for a in ('m', 'tp', 'fr', 'pt'):
            setattr(out, a, getattr(V, a)[::-1, ::-1].copy())
        return out
    out = Vox(D, W, H)
    out.mats = list(V.mats)
    for a in ('m', 'tp', 'fr', 'pt'):
        arr = np.transpose(getattr(V, a), (1, 0, 2))           # (D, W, H): x <- z, z <- x
        arr = arr[::-1] if facing == 'W' else arr               # E faces +x: its back at small x
        if facing == 'E':
            arr = arr[:, ::-1]
        setattr(out, a, arr.copy())
    return out


def gas_lamp(globes=1, lit=False, mat='brass', etched=False):
    """SECOND one gas globe on a brass bracket, FIRST two etched globes; lit, the mantle the brightest pixel. 2D on the
    back wall. Returns (Sprite, emissive points)"""
    W_ = 22 if globes == 1 else 40
    S = Sprite(W_, 30)
    x, y = S.grid()
    em = []
    S.put(R_(x, y, W_ / 2 - 2, 20, W_ / 2 + 2, 30), mat, 3)
    S.put(R_(x, y, W_ / 2 - 5, 27, W_ / 2 + 5, 30), mat, 4)
    cxs = [W_ / 2] if globes == 1 else [9, W_ - 9]
    if globes == 2:
        S.put(R_(x, y, 9, 18, W_ - 9, 21), mat, np.where(x < W_ / 2, 4, 3))
    for c in cxs:
        g = ellipse(x, y, c, 11, 7, 8)
        if lit:
            S.put(g, 'flame', np.where(ellipse(x, y, c - 1, 10, 3, 4), 5, 4))
            em.append((c, 11))
        else:
            S.put(g, 'etched', np.where(x < c - 2, 4, 3) if etched else np.where(x < c - 2, 4, np.where(x > c + 3, 2, 3)))
        S.put(R_(x, y, c - 3, 1, c + 3, 3), mat, 4)
        S.put(R_(x, y, c - 2, 18, c + 2, 21), mat, 3)
        if etched and not lit:
            S.put(g & (((x + y) % 4) < 1), 'etched', 2)
    S.outline(lit_step=None)
    if lit:
        for c in cxs:
            S.put(ellipse(x, y, c - 1, 10, 3, 4), 'flame', 5)
    return S, em


def mirror_frame(w=26, h=34, mat='teak', gilt=False):
    S = Sprite(w, h)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, h), mat, np.where((x < 2) | (y < 2), 4, 2))
    S.put(R_(x, y, 3, 3, w - 3, h - 3), 'glass', np.where((x - 3) + (y - 3) * .5 < 8, 4, np.where((x + y) % 9 < 2, 3, 2)))
    if gilt:
        S.put(R_(x, y, 1, 1, w - 1, h - 1) & ~R_(x, y, 2, 2, w - 2, h - 2), 'gold', 4)
    S.outline(lit_step=None)
    return S


def framed_view(w=30, h=20, seed=0, mat='teak'):
    """a framed railway view (a print of the line: a ridge, the viaduct's arches)"""
    S = Sprite(w, h)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, h), mat, np.where((x < 2) | (y < 2), 4, 2))
    S.put(R_(x, y, 3, 3, w - 3, h - 3), 'paper', 4)
    ridge = R_(x, y, 3, 3, w - 3, h - 3) & (y > 9 + 2 * np.sin(x * .4 + seed))
    S.put(ridge, 'paper', 2)
    if seed % 2 == 0:
        S.put(R_(x, y, 6, 11, w - 6, 13), 'paper', 1)
        for k in range(3):
            S.put(ellipse(x, y, 9 + k * 6, h - 3, 2, 3) & (y > 13), 'paper', 4)
    S.outline(lit_step=None)
    return S


def blind(w, down=False):
    """SECOND's window blind on its brass roller: rolled up by day with its pull, drawn down at night"""
    hh = 56 if down else 8
    S = Sprite(w + 6, hh + 6)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w + 6, 5), 'brass', np.where(y < 2, 5, 3))
    S.put(R_(x, y, 3, 5, w + 3, hh), 'buff', np.where((y.astype(int) % 6) < 1, 3, 4) if down else np.where(y < 7, 4, 3))
    S.put(R_(x, y, w / 2 + 1, hh, w / 2 + 5, hh + 4), 'cloth', 3)
    S.outline(lit_step=None)
    return S


def velvet_curtains(w, drawn=False):
    """FIRST's claret velvet curtains with a gold-fringed pelmet: tied back by day, drawn at night"""
    S = Sprite(w + 24, 70)
    x, y = S.grid()
    pel = R_(x, y, 0, 0, w + 24, 9)
    S.put(pel, 'claret', np.where(y < 3, 4, 3))
    S.put(R_(x, y, 0, 9, w + 24, 11) & ((x.astype(int) % 3) < 2), 'gold', 4)
    if drawn:
        c = R_(x, y, 4, 9, w + 20, 66)
        S.put(c, 'claret', np.where(((x.astype(int) + 2) % 8) < 2, 4, np.where(((x.astype(int) + 2) % 8) > 5, 2, 3)))
    else:
        for (c0, sgn) in ((2, 1), (w + 10, -1)):
            yy = y - 9
            wid = 12 - 5 * np.clip((yy - 24) / 14, 0, 1) * (yy < 40) + 4 * np.clip((yy - 40) / 16, 0, 1)
            c = (yy >= 0) & (yy < 58) & (((x - c0) if sgn > 0 else (c0 + 12 - x)) >= 0) & (((x - c0) if sgn > 0 else (c0 + 12 - x)) < wid)
            S.put(c, 'claret', np.where(((x.astype(int)) % 5) < 2, 4, 3))
            S.put(c & (np.abs(yy - 30) < 1.5), 'gold', 4)
    S.outline(lit_step=None)
    return S


def washstand1():
    """FIRST: the washstand: a mahogany cabinet, a marble top with a fold-down enamel basin, brass taps, a splashback"""
    V = Vox(40, 28, 70)
    x, z, h = V.x, V.z, V.h
    V.box(2, 38, 2, 26, 0, 34, 'mahog', 3, 3)
    V.put((x >= 5) & (x < 35) & (z >= 25) & (z < 26) & (h >= 4) & (h < 30) & ~((x >= 7) & (x < 33) & (h >= 6) & (h < 28)), 'mahog', 4, 4)
    V.box(18, 22, 26, 27, 16, 18, 'brass', 5, 5)
    V.box(0, 40, 0, 28, 34, 37, 'etched', 5, 4)                              # marble
    bas = (np.hypot(x - 20, (z - 15) * 1.2) < 10) & (h >= 34) & (h < 38)
    V.put(bas, 'enamel', 5, 4)
    V.put((np.hypot(x - 20, (z - 15) * 1.2) < 7) & (h >= 36) & (h < 38), 'enamel', 3, 3)
    V.put((np.hypot(x - 20, (z - 15) * 1.2) < 1.5) & (h >= 36) & (h < 38), 'iron', 2, 2)
    V.box(0, 40, 0, 4, 37, 56, 'mahog', 3, 3)
    V.box(14, 17, 1, 9, 37, 44, 'brass', 4, 3)
    V.box(23, 26, 1, 9, 37, 44, 'brass', 4, 3)
    return V


def wardrobe1(D=34, H=110, seed=0):
    V = Vox(40, D, H + 2)
    V.box(1, 39, 0, D, 0, H, 'mahog', 3, 3)
    x, z, h = V.x, V.z, V.h
    V.put((z >= D - 1) & (h >= 6) & (h < H - 8) & (np.abs(x - 20) < .6), 'mahog', 1, 1)
    V.put((z >= D - 1) & (((h >= 6) & (h < 8)) | ((h >= H - 10) & (h < H - 8))) & (x >= 4) & (x < 36), 'mahog', 4, 4)
    V.box(1, 39, D - 2, D, H - 4, H, 'gold', 4, 4)
    V.box(0, 40, 0, D + 1, H - 2, H + 1, 'mahog', 4, 3)
    V.box(16, 18, D, D + 1, 52, 58, 'brass', 5, 5)
    V.box(22, 24, D, D + 1, 52, 58, 'brass', 5, 5)
    if seed % 2:                                                            # a door left ajar, its edge lit
        V.box(20, 22, D, D + 2, 8, H - 10, 'mahog', 4, 5)
    wear(V, seed, ['mahog'], n=2, r=3, d=1)
    return V


def heater2(D=60, kind='baker'):
    """the attendant's Baker heater: a tall cast-iron drum with a brass expansion tank above, its pipes"""
    V = Vox(40, D, 120)
    x, z, h = V.x, V.z, V.h
    r = np.hypot(x - 20, (z - 22) * 1.1)
    V.put((r < 14) & (h < 70), 'castiron', 4, np.where(x < 14, 4, np.where(x > 26, 2, 3)))
    V.put((r < 14) & (h < 70) & ((h.astype(int) % 10) < 1), 'castiron', 2, 1)
    V.put((np.hypot(x - 20, (z - 18) * 1.1) < 9) & (h >= 70) & (h < 92), 'brass', 4, np.where(x < 17, 5, 3))
    V.box(18, 22, 10, 14, 92, 118, 'castiron', 3, 2)
    return V


# ---------------------------------------------------------------- car 30: SECOND, the compartment coach
def car_second(night=False, look='m_tee_swept'):
    """SECOND coach, car 30 (compartments 499-504): 6 compartments of 2 tiles, a padded bench of three against each
    partition (two berths by day, two uppers let down by night), a fold table under the window; lino, a green runner,
    painted panels with brass lines, bottle green and brass; each compartment has a brass rack with a string net, a
    mirror, two framed views, one gas globe and a blind on a strap; sliding doors with plain glass and number plates;
    the attendant's pantry (the Baker heater, the linen, the bell board) and a lavatory at each end"""
    car = Car('second', 30, 'Second, compartment coach', seed=30)
    car.range_txt = ('493-498', '505-510')
    car.wornlane = (104, 156)
    comps = [128 + 128 * k for k in range(6)]
    car.windows = [(96, 24, 'frost')] + [(x0 + 64, 58, 'drop') for x0 in comps] + [(960, 40, 'drop'), (1056, 24, 'frost')]
    car.near_windows = [x0 + 64 for x0 in comps] + [960]
    car.walk = [(T, L - T, 106, 150)]
    place(car, lavatory(64, 104, 'teak', door_x=(16, 46), cls='second'), 64, 0, 'lavatory_front', sorts=[sy(104)])
    place(car, lavatory(64, 104, 'teak', door_x=(16, 46), cls='second', plate='ENGAGED'), 1024, 0, 'lavatory_rear', sorts=[sy(104)])
    for k, x0 in enumerate(comps + [896]):
        place(car, partition(96, mat='teak'), x0 - 4, 0, f'partition_{k}', sorts=[sy(0) + .1])
    for xp in (124, 1020):
        place(car, partition(104, mat='teak'), xp, 0, f'partition_e{xp}', sorts=[sy(0) + .1])
    focal = 3
    for k, x0 in enumerate(comps):
        compartment(car, x0, 128, k, 'second', night, 600 + k * 11, [.9, .7, .8, 1, .6, .8][k], bench_fn=bench2, sit_h=28,
                    uppers=night, hip_off=17)
        # the fold table under the window
        V = Vox(30, 22, 34)
        V.box(0, 30, 0, 20, 30, 33, 'teak', 4, 3)
        V.box(13, 17, 0, 4, 12, 30, 'brass', 3, 2)
        rt = np.random.RandomState(70 + k)
        for j in range(rt.randint(1, 3) if not night else rt.randint(0, 2)):     # each table its own things
            kind_ = rt.randint(4)
            tx_ = rt.randint(3, 20)
            if kind_ == 0:
                V.box(tx_, tx_ + 6, 6, 12, 33, 38, 'enamel', 5, 4)          # a cup
            elif kind_ == 1:
                V.box(tx_, tx_ + 12, 3, 17, 33, 34, 'paper', 5, 4)          # a newspaper
                V.box(tx_ + 2, tx_ + 10, 6, 7, 34, 34.5, 'paper', 2, 2)
            elif kind_ == 2:
                V.box(tx_, tx_ + 4, 8, 12, 33, 44, 'jarg', 4, 3)            # a bottle
            else:
                V.box(tx_, tx_ + 9, 5, 15, 33, 36, 'book1', 4, 3)           # a book
        place(car, V, x0 + 49, 0, f'table_{k}', sorts=[sy(22)])
        place(car, rack(84, kind='net', seed=500 + k, load=not night or k % 2 == 1), x0 + 22, 0, f'rack_{k}', sorts=[sy(0)], shadow=False)
        wall_decal(car, framed_view(28, 16, k), x0 + 6, 116, 'view')
        wall_decal(car, framed_view(28, 16, k + 1), x0 + 94, 116, 'view')
        wall_decal(car, mirror_frame(22, 30, 'teak'), x0 + 8, 92, 'mirror')
        lit = night and k == focal
        S_, em = gas_lamp(1, lit)
        wall_decal(car, S_, x0 + 4, 92, f'lamp_{k}', emit=em if lit else None)
        lamp(car, x0 + 15, 2, 80, walls=True, lit=lit, focal=lit, bay=(x0, x0 + 128), rw=46, rx=70, ry=72, zp=60, col=(255, 206, 138),
             spill=(x0 + 40 + 62 - 64, x0 + 80 + 62 - 64, 104) if lit else None)
        if night and k != focal:
            wall_decal(car, blind(58, down=True), x0 + 64 - 32, GTOP + 2, 'blind')
        else:
            wall_decal(car, blind(58, down=False), x0 + 64 - 32, GTOP + 2, 'blind')
    doors = [(x0 - 64 + 40, x0 - 64 + 80) for x0 in comps]
    plates = [(x0 - 64 + 10, str(499 + k)) for k, x0 in enumerate(comps)]
    closed = (set(range(6)) - {focal}) if night else {0, 4}
    place(car, corridor_wall(896 - 64 + 4, doors=doors, plates=plates, closed=closed, mat='teak', metal='brass'), 126, 96,
          'corridor_wall', sorts=[sy(104) + .1])
    # the attendant's pantry: the Baker heater, the linen press, the bell board
    place(car, heater2(), 904, 4, 'heater', sorts=[sy(50)])
    V = Vox(70, 40, 100)
    V.box(0, 70, 0, 36, 0, 92, 'teak', 3, 3)
    V.box(4, 66, 34, 36, 8, 88, 'teak', 3, 3)
    for k in range(5):
        V.box(6, 64, 36, 37, 12 + k * 15, 13 + k * 15, 'teak', 2, 2)
        V.box(8, 62, 30, 36, 14 + k * 15, 24 + k * 15, 'linen', 5, 4)
    place(car, V, 948, 0, 'linen_press', sorts=[sy(40)])
    bb = Sprite(30, 20)
    xx, yy = bb.grid()
    bb.put(R_(xx, yy, 0, 0, 30, 20), 'teak', np.where(yy < 2, 4, 3))
    for i in range(6):
        bb.put(R_(xx, yy, 3 + (i % 3) * 9, 4 + (i // 3) * 8, 9 + (i % 3) * 9, 9 + (i // 3) * 8), 'enamel', 5 if i != 2 else 3)
    bb.outline(lit_step=None)
    wall_decal(car, bb, 952, 112, 'bell_board')
    wall_decal(car, notice('NO SMOKING'), 70, 112, 'notice1')
    wall_decal(car, notice('PULL CORD', 'TO STOP'), 990, 112, 'notice2')
    vestibule(car, 'front')
    vestibule(car, 'rear')
    if night:
        finish_heads(car)
        person_stand(car, look, None, 'S', 128 + 128 * focal + 60, 124)
    else:
        person_stand(car, look, None, 'S', 600, 130)
    return car


# ---------------------------------------------------------------- car 50: FIRST, the sleeper of five cabins
def car_first(night=False, look='m_tee_swept'):
    """FIRST sleeper, car 50 (cabins 598-602): 5 cabins of 2.5 tiles; each has the sofa-berth across the car (an upper
    folds above it), the buttoned armchair, the washstand with its mirror, the wardrobe niche, the etched-glass sliding
    door and a two-globe gas lamp; mahogany panels with gold lines, claret velvet, a patterned carpet with a border and a
    claret runner down the corridor; the steward's pantry and a lavatory at each end"""
    car = Car('first', 50, 'First, sleeper of five cabins', seed=50)
    car.range_txt = ('593-597', '603-607')
    car.wornlane = (104, 156)
    cabs = [128 + 160 * k for k in range(5)]
    car.windows = [(96, 24, 'frost')] + [(x0 + 84, 66, 'plate') for x0 in cabs] + [(976, 40, 'plate'), (1056, 24, 'frost')]
    car.near_windows = [x0 + 84 for x0 in cabs]
    car.walk = [(T, L - T, 106, 150)]
    place(car, lavatory(64, 104, 'mahog', door_x=(16, 46), cls='first'), 64, 0, 'lavatory_front', sorts=[sy(104)])
    place(car, lavatory(64, 104, 'mahog', door_x=(16, 46), cls='first', plate='ENGAGED'), 1024, 0, 'lavatory_rear', sorts=[sy(104)])
    for k, x0 in enumerate(cabs + [928]):
        place(car, partition(96, mat='mahog'), x0 - 4, 0, f'partition_{k}', sorts=[sy(0) + .1])
    for xp in (124, 1020):
        place(car, partition(104, mat='mahog'), xp, 0, f'partition_e{xp}', sorts=[sy(0) + .1])
    focal = 2
    rr = np.random.RandomState(50)
    for k, x0 in enumerate(cabs):
        V = sofa1(96, 'E', seed=k, made=night)
        P = place(car, V, x0 + 2, 0, f'sofa_{k}', layers=((0,), (1,)), sorts=[sy(0) + .2, sy(96) - .5])
        for zc in (20, 52, 84):
            car.seats.append((x0 + 2 + 18, zc, 30, 'E', P.name))
        if night:
            car.lies.append((x0 + 22, 48, 30, P.name))
            if k != 1:
                car._heads.append((passenger(int(rr.randint(10 ** 5)), 'first'), x0 + 26, 9, 37, sy(96) - .4))
        A = armchair1(seed=k)
        PA = place(car, A, x0 + 58, 2, f'armchair_{k}', layers=((0,), (1,)), sorts=[sy(2) + .2, sy(46)])
        car.seats.append((x0 + 58 + 27, 26, 30, 'S', PA.name))
        WS = washstand1()
        xw, zw_, hw = WS.x, WS.z, WS.h
        if k % 2 == 0:                                                 # each cabin its own things
            WS.put((np.hypot(xw - 32, (zw_ - 8) * 1.2) < 3) & (hw >= 37) & (hw < 46), 'etched', 4, 3)
            for (fx_, fz_, fh_, fm) in ((31, 7, 48, 'claret'), (34, 9, 47, 'gold'), (30, 9, 46, 'claret')):
                WS.put((np.hypot(xw - fx_, zw_ - fz_) < 2.2) & (np.abs(hw - fh_) < 2), fm, 5, 4)
        else:
            WS.box(26, 36, 4, 12, 37, 39, 'silver', 5, 4)                 # a brush and a comb on a tray
            WS.box(28, 34, 6, 8, 39, 41, 'mahog', 4, 3)
        wear(WS, 40 + k, ['mahog'], n=3, r=3, d=0)
        place(car, WS, x0 + 116, 0, f'washstand_{k}', sorts=[sy(28)])
        if k in (0, 3):                                                # a steamer trunk, strapped
            TK = Vox(44, 26, 30)
            TK.box(0, 44, 0, 24, 0, 24, 'cloth' if k == 0 else 'iron', 3, 2)
            TK.box(0, 44, 0, 24, 24, 27, 'cloth' if k == 0 else 'iron', 4, 3)
            for bx_ in (10, 32):
                TK.box(bx_, bx_ + 3, 0, 25, 0, 27.5, 'cur3b', 3, 2)
            TK.box(20, 24, 24, 25, 16, 20, 'brass', 5, 5)
            wear(TK, k, ['cloth' if k == 0 else 'iron'], n=3, r=3, d=0)
            place(car, TK, x0 + 60, 62, f'trunk_{k}', sorts=[sy(86)])
        if k in (1, 4) and not night:                                  # a hat box
            HB = Vox(24, 24, 22)
            HB.put((np.hypot(HB.x - 12, (HB.z - 12) * 1.1) < 11) & (HB.h < 16), 'quiltb' if k == 1 else 'claret', 4,
                   np.where(HB.x < 9, 4, 3))
            HB.put((np.hypot(HB.x - 12, (HB.z - 12) * 1.1) < 11.5) & (HB.h >= 13) & (HB.h < 16), 'quiltb' if k == 1 else 'claret', 5, 4)
            HB.put((np.hypot(HB.x - 12, (HB.z - 12) * 1.1) < 11.5) & (HB.h >= 13) & (HB.h < 14), 'gold', 4, 4)
            wear(HB, k, ['quiltb' if k == 1 else 'claret'], n=2, r=3, d=-1)
            place(car, HB, x0 + 70, 66, f'hatbox_{k}', sorts=[sy(90)])
        place(car, wardrobe1(30, 104, seed=k), x0 + 116, 62, f'wardrobe_{k}', sorts=[sy(92)])
        wall_decal(car, mirror_frame(26, 34, 'mahog', gilt=True), x0 + 123, 100, 'mirror')
        lit = night and k == focal
        S_, em = gas_lamp(2, lit, etched=True)
        lamp_decal = (S_, x0 + 4, 104, f'lamp_{k}', em if lit else None)
        lamp(car, x0 + 24, 2, 90, walls=True, lit=lit, focal=lit, bay=(x0, x0 + 160), rw=56, rx=90, ry=80, zp=58, col=(255, 226, 176), s=1.1,
             spill=(x0 + 62, x0 + 98, 104) if lit else None)
        wall_decal(car, velvet_curtains(66, drawn=night and k != focal), x0 + 84 - 45, GTOP + 12, 'curtains')
        wall_decal(car, lamp_decal[0], lamp_decal[1], lamp_decal[2], lamp_decal[3], emit=lamp_decal[4])
        if not night:
            if k in (0, 3):
                lk, v = passenger(5000 + k, 'first')
                person_sit(car, lk, v, 'S', x0 + 58 + 27, 26, 30, sort=sy(26) + .3)
            if k in (1, 4):
                lk, v = passenger(5100 + k, 'first')
                person_sit(car, lk, v, 'E', x0 + 20, 36, 30, sort=sy(36) + .3)
    doors = [(x0 - 64 + 64, x0 - 64 + 100) for x0 in cabs]
    plates = [(x0 - 64 + 40, str(598 + k)) for k, x0 in enumerate(cabs)]
    closed = (set(range(5)) - {focal}) if night else {2}
    place(car, corridor_wall(928 - 64 + 4, doors=doors, plates=plates, closed=closed, mat='mahog', metal='brass', glass='etched'),
          126, 96, 'corridor_wall', sorts=[sy(104) + .1])
    place(car, heater2(), 936, 4, 'heater', sorts=[sy(50)])
    V = Vox(44, 36, 60)
    V.box(0, 44, 0, 32, 0, 34, 'mahog', 3, 3)
    V.box(0, 44, 0, 32, 34, 36, 'gold', 4, 4)
    V.box(6, 18, 6, 16, 36, 50, 'silver', 5, 4)
    V.box(24, 38, 8, 18, 36, 40, 'silver', 4, 3)
    place(car, V, 976, 0, 'steward_cabinet', sorts=[sy(36)])
    wall_decal(car, notice('BELL FOR', 'STEWARD'), 70, 112, 'notice1')
    wall_decal(car, notice('PULL CORD', 'TO STOP'), 978, 112, 'notice2')
    vestibule(car, 'front')
    vestibule(car, 'rear')
    if night:
        finish_heads(car)
        person_stand(car, look, None, 'N', 128 + 160 * focal + 82, 128)
    else:
        person_stand(car, look, None, 'S', 700, 130)
    return car


# ---------------------------------------------------------------- car 13: THIRD, the open-section sleeper (berth 197)
def curtain3(xlen, hb=122, state='shut', seed=0, sway=0.0, cut=None, gap=None):
    """THIRD's striped cotton berth curtain on its rod: shut (hanging in folds to the floor, the stripes running down,
    the hem a step dark), half (one side drawn back and tied, the berth showing), open (bunched at both ends and tied
    with a cord, flaring to the floor). Each its own: the fold spacing, the droop of the hem, the stripes' phase and the
    sway come from its seed. A vertical plane along x, facing the camera. cut: a near bay's cut-away height"""
    rr = np.random.RandomState(seed)
    top = hb if cut is None else cut
    V = Vox(xlen, 7, top + 3)
    x, z, h = V.x, V.z, V.h
    V.box(0, xlen, 1, 3, top - 1, top + 1, 'iron', 4, 3)                   # the rod
    ring = rr.randint(8, 12)
    for rx_ in range(2 + rr.randint(4), xlen, ring):
        V.box(rx_, rx_ + 2, 1, 3, top - 3, top - 1, 'brass', 4, 4)         # the rings
    period = rr.uniform(7, 11)
    phase = rr.rand() * 6
    sph = rr.randint(0, 5)
    droop = rr.uniform(1, 5)
    tie_h = rr.uniform(52, 70) if cut is None else top * .55

    def cloth(m, ph, fl=1.0):
        shade = np.where(np.cos(ph) > .5, 4, np.where(np.cos(ph) > -.4, 3, 2))
        stripe = (((x.astype(int) + sph) // 5) % 3) == 0
        V.put(m & ~stripe, 'cur3a', shade, shade)
        V.put(m & stripe, 'cur3b', shade, shade)
        V.put(m & (h < 3 + droop * .4), 'cur3b', 1, 1)                     # the hem

    if state == 'open' or state == 'half':
        ends = ((0, 9, 1), (xlen - 9, xlen, -1)) if state == 'open' else (((0, 10, 1),) if seed % 2 else ((xlen - 10, xlen, -1),))
        for (a_, b_, sg) in ends:
            w_ = b_ - a_
            cx = (a_ + b_) / 2
            # bunched: narrow at the tie, flaring above and to the floor below; deep folds
            half = np.where(h > tie_h, w_ / 2 * (.55 + .45 * np.clip((h - tie_h) / 30, 0, 1)),
                            w_ / 2 * (.5 + .7 * np.clip((tie_h - h) / tie_h, 0, 1)))
            m = (np.abs(x - cx) < half) & (z >= 1) & (z < 6) & (h < top - 3)
            cloth(m, (x - a_) * 2 * np.pi / 4 + phase)
            V.put(m & (np.abs(h - tie_h) < 1.6), 'rope', 4, 4)              # the tie
        if state == 'half':                                                 # the rest still hangs, drawn to one side
            a2, b2 = (10, xlen) if seed % 2 else (0, xlen - 10)
            ph = x * 2 * np.pi / period + phase
            zf = 2.5 + 1.3 * np.sin(ph)
            hem = 3 + droop * (1 - np.abs((x - (a2 + b2) / 2) / ((b2 - a2) / 2))) * .8
            m = (x >= a2 + (b2 - a2) * .55) & (x < b2) & (np.abs(z - zf) < 1.2) & (h >= hem) & (h < top - 3) if seed % 2 else \
                (x >= a2) & (x < a2 + (b2 - a2) * .45) & (np.abs(z - zf) < 1.2) & (h >= hem) & (h < top - 3)
            cloth(m, ph)
        return V
    ph = x * 2 * np.pi / period + phase
    zf = 2.5 + 1.3 * np.sin(ph) + sway * (1 - h / top) * 2
    hem = 2 + droop * np.abs(np.sin(x * np.pi / xlen * rr.uniform(.8, 1.6) + rr.rand())) + sway * (1 - x / xlen)
    m = (np.abs(z - zf) < 1.2) & (h >= hem) & (h < top - 3)
    if gap:
        m &= ~((x >= gap[0]) & (x < gap[1]))
    cloth(m, ph)
    if cut is not None:
        V.put(m & (h >= top - 5), 'cur3a', 5, 4)
    return V


def made_berth(w=76, d=40, seed=0, state='folded', h0=26, hair='hblack', coat='cloth'):
    """a lower berth made up: the ticking mattress, a squared pillow with the dent of a head, and either the blanket
    folded at the foot (made, waiting) or a sleeper under it: the blanket turned down at the shoulder in a fold, an
    arm in its sleeve lying over it, the hair on the pillow, a boot sticking out at the foot"""
    rr = np.random.RandomState(seed)
    V = Vox(w, d, h0 + 18)
    x, z, h = V.x, V.z, V.h
    tick = (x.astype(int) % 5) == 0
    V.put((x >= 0) & (x < w) & (z >= 2) & (z < d - 2) & (h >= h0) & (h < h0 + 4), 'cur3a', np.where(tick, 3, 4), 3)
    V.put((x >= 0) & (x < w) & (z >= d - 3) & (z < d - 2) & (h >= h0) & (h < h0 + 4), 'cur3b', 2, 2)
    pil = (x >= 3) & (x < 19) & (z >= 5) & (z < d - 6) & (h >= h0 + 4) & (h < h0 + 8)
    V.put(pil, 'buff', np.where(x < 7, 5, 4), np.where(z > d - 9, 3, 4))
    V.put(pil & (np.abs(x - 11) < 3) & (np.abs(z - d / 2 + 1) < 5) & (h >= h0 + 7), 'buff', 3, 3)          # the dent
    if state == 'folded':
        V.box(w - 26, w - 3, 6, d - 6, h0 + 4, h0 + 9, 'blank3', np.where(V.z < 10, 5, 4), 3)
        V.box(w - 26, w - 3, 6, d - 6, h0 + 6, h0 + 7, 'blank3', 2, 2)                # the fold line
        V.box(w - 26, w - 3, d - 7, d - 6, h0 + 4, h0 + 9, 'blank3', 3, 3)
        return V
    # a sleeper on the side, toward the wall: the blanket's long shape, its turned-down edge, an arm, a boot
    u_ = (x - 20) / (w - 26)
    prof = 6 + 3 * np.exp(-((u_ - .15) / .14) ** 2) + 2 * np.exp(-((u_ - .6) / .12) ** 2)
    nz_ = (z - d / 2) / (d / 2 - 5)
    body = (u_ >= 0) & (u_ < 1) & (np.abs(nz_) < 1) & (h >= h0 + 4) & (h < h0 + 4 + prof * np.sqrt(np.clip(1 - nz_ ** 2, 0, 1)))
    V.put(body, 'blank3', np.where(nz_ < -.3, 5, np.where(nz_ < .35, 4, 3)), 3)
    V.put(body & (np.abs(x - 22) < 1.5), 'buff', 5, 4)                     # the sheet turned down at the shoulder
    V.put(body & (np.abs(x - (36 + 14 * nz_)) < .7), 'blank3', 2, 2)      # a fold across it
    hairm = (((x - 13) / 5) ** 2 + ((z - d / 2 + 1) / 6) ** 2 + ((h - h0 - 9) / 3) ** 2 <= 1) & (h >= h0 + 7)
    V.put(hairm, hair, 3, 2)
    if rr.rand() < .7:                                                     # an arm in its sleeve over the blanket
        arm = (np.abs(z - (d / 2 + 6 - (x - 24) * .25)) < 2) & (x >= 24) & (x < 44) & (h >= h0 + 9) & (h < h0 + 12)
        V.put(arm, coat, 4, 3)
        V.put((np.abs(z - (d / 2 + 1)) < 2) & (x >= 43) & (x < 47) & (h >= h0 + 9) & (h < h0 + 12), 'skin2', 4, 3)
    if state == 'boot' or rr.rand() < .4:                                  # a boot out from under at the foot
        V.box(w - 6, w, d / 2 + 2, d / 2 + 8, h0 + 4, h0 + 10, 'cloth', 3, 2)
        V.box(w - 3, w, d / 2 + 2, d / 2 + 8, h0 + 4, h0 + 7, 'iron', 2, 1)
    return V


def bedroll(w=30, seed=0):
    """a rolled berth: the grey blanket and the ticking mattress rolled and strapped"""
    rr = np.random.RandomState(seed)
    V = Vox(w, 16, 16)
    x, z, h = V.x, V.z, V.h
    r = np.hypot(z - 8, h - 7)
    m = (r < 7) & (x >= 1) & (x < w - 1)
    V.put(m, 'blank3', np.where(z < 6, 4, 3), np.where(r < 3, 2, np.where(z < 7, 3, 2)))
    V.put(m & (x < 3), 'buff', 4, np.where(np.abs(r - 4) < 1, 2, 4))
    for sx_ in (w * .3, w * .7):
        V.put((r < 7.6) & (np.abs(x - sx_) < 1.2), 'cloth', 3, 2)
    return V


def step_stool():
    V = Vox(16, 18, 22)
    V.box(1, 15, 1, 17, 18, 21, 'slat3', 5, 4)
    V.box(2, 4, 2, 16, 0, 18, 'slat3', 3, 2)
    V.box(12, 14, 2, 16, 0, 18, 'slat3', 3, 2)
    V.box(2, 14, 8, 10, 8, 10, 'slat3', 4, 3)
    return V


def boots(seed=0):
    V = Vox(18, 14, 12)
    x, z, h = V.x, V.z, V.h
    for (bx, bz, lean) in ((2, 2, 0), (9, 5, 1)):
        V.box(bx, bx + 6, bz, bz + 5, 0, 10 - lean * 3, 'cloth', 3, np.where(V.x < bx + 2, 3, 2))
        V.box(bx, bx + 6, bz + 3, bz + 8, 0, 3, 'cloth', 3, 2)
    return V


def section3(x0, w=96, k=0, night=False, open_=False, seed=0, d=62, berth_no=None):
    """one open section on the back side: two slatted benches facing over a fold table under the window by day; by
    night the seats pulled together into the lower berth (a ticking mattress, a grey blanket) and the upper let down on
    its chains above"""
    rr = np.random.RandomState(seed)
    V = Vox(w, d + 2, 126)
    x, z, h = V.x, V.z, V.h
    for side, facing in ((0, 'E'), (1, 'W')):
        B = bench3(d, facing, seed + side)
        bx = 1 if side == 0 else w - B.W - 1
        V.m[bx:bx + B.W, :d, :B.H] = np.where(B.m >= 0, B.m + 0, V.m[bx:bx + B.W, :d, :B.H])
        sub = B.m >= 0
        for a in ('tp', 'fr', 'pt'):
            getattr(V, a)[bx:bx + B.W, :d, :B.H][sub] = getattr(B, a)[sub]
        V.mats = list(B.mats) if not V.mats else V.mats
    # (the benches share one material list: both were built the same way)
    if not night:
        V.box(w / 2 - 15, w / 2 + 15, 0, 18, 30, 33, 'slat3', 4, 3)           # the fold table under the window
        V.box(w / 2 - 2, w / 2 + 2, 0, 3, 14, 30, 'castiron', 3, 2)
        # the upper berth folded up against the wall above the window, on its chains
        V.box(6, w - 6, 0, 5, 100, 124, 'slat3', 3, 3)
        V.put((x >= 8) & (x < w - 8) & (z >= 4) & (z < 5) & (h >= 102) & (h < 122) & ((x.astype(int) % 9) < 1), 'slat3', 2, 2)
        for cx_ in (8, w - 9):
            V.box(cx_, cx_ + 1, 4, 6, 92, 100, 'iron', 4, 4)
        for sx_ in (w * .28, w * .7):                                      # its leather straps, buckled, hanging
            V.box(sx_, sx_ + 4, 5, 7, 80, 104, 'buff', 4, 3)
            V.box(sx_, sx_ + 4, 5, 8, 90, 93, 'brass', 5, 5)
        if open_:                                                          # left made up from the night: a lower berth
            V.cut((x >= w / 2 - 15) & (x < w / 2 + 15) & (z < 18) & (h >= 30) & (h < 34))
            MB = made_berth(w - 14, d - 6, seed=seed, state='folded')
            V.m[7:7 + MB.W, 3:3 + MB.D, :MB.H] = np.where(MB.m >= 0, MB.m + 1000, V.m[7:7 + MB.W, 3:3 + MB.D, :MB.H])
            for mi, mname in enumerate(MB.mats):
                sel = V.m == mi + 1000
                V.m[sel] = V.mid(mname)
            sub = MB.m >= 0
            for a_ in ('tp', 'fr', 'pt'):
                getattr(V, a_)[7:7 + MB.W, 3:3 + MB.D, :MB.H][sub] = getattr(MB, a_)[sub]
    else:
        V.box(8, w - 8, 3, d - 3, 26, 30, 'buff', np.where(((x.astype(int)) % 6) < 1, 3, 4), 3)     # the mattress, ticking
        V.box(5, w - 5, 2, d - 2, 78, 82, 'slat3', 4, 3)                         # the upper, let down
        for cx_ in (6, w - 7):
            V.box(cx_, cx_ + 1, d - 4, d - 3, 82, 124, 'iron', 4, 4)
    return V


def car_sleeper(night=False, look='m_tee_swept'):
    """THIRD open-section sleeper, car 13 (berths 185-208; 197 is section 5's back lower, scratched E.H. in its panel):
    a lavatory at the front; 8 sections of 1.5 tiles on the back side, each two slatted benches over a fold table with an
    upper berth folded against the wall above; 8 bench bays on the near side (a lower berth only); the aisle down the
    middle, 0.75 tile, always clear; the coal stove, coal box, kettle and luggage at the rear; striped cotton curtains,
    shut at night (every berth a hiding place). By night the lamps are out but the one by 197, and outside the window
    the dead spur of the Unlit Halt runs off into the dark to its one far lamp"""
    car = Car('sleep3', 13, 'Third, open-section sleeper', seed=13)
    car.range_txt = ('161-184', '209-240')
    car.wornlane = (64, 112)
    secs = [128 + 96 * k for k in range(8)]
    car.windows = [(96, 24, 'frost')] + [(x0 + 48, 46, 'sash') for x0 in secs] + [(960, 46, 'sash')]
    car.near_windows = [x0 + 48 for x0 in secs]
    car.walk = [(T, L - T, 66, 110)]
    car.door_gap = (64, 112)
    place(car, lavatory(64, 62, 'matchb', door_x=(14, 44)), 64, 0, 'lavatory', sorts=[sy(62)])
    place(car, partition(62), 124, 0, 'partition_lav', sorts=[sy(0) + .1])
    rr = np.random.RandomState(13)
    k197 = 4
    for k, x0 in enumerate(secs):
        n0 = 185 + 3 * k
        V = section3(x0, k=k, night=night, seed=700 + k, open_=(not night and k in (1, 3, 6)))
        if night:
            if k != k197:
                if rr.rand() < .85:
                    body_under(V, 10, 86, 2, 60, 30, 'blank3', 0, pillow=(4, 18, 'buff')) if False else None
            else:
                V.box(10, 86, 6, 56, 30, 33, 'blank3', 4, 3)              # 197: made up, waiting, the blanket turned back
                V.box(10, 86, 6, 20, 33, 34, 'buff', 5, 4)
        P = place(car, V, x0, 0, f'section_{k}', sorts=[sy(0) + .2])
        for (bx_, fc) in ((x0 + 15, 'E'), (x0 + 96 - 15, 'W')):
            for zc in (16, 46):
                car.seats.append((bx_, zc, 26, fc, P.name))
        car.lies.append((x0 + 48, 30, 30, P.name))
        car.lies.append((x0 + 48, 30, 82, P.name))
        # the near bay: two short benches facing (backs lower: the near half stays low), a lower berth by night
        made_day = (not night) and k in (0, 3, 5)
        for side, facing in ((0, 'E'), (1, 'W')):
            B = bench3(46, facing, 800 + k * 2 + side, back_top=38)
            bx = x0 + 2 if side == 0 else x0 + 96 - B.W - 2
            PB = place(car, B, bx, 114, f'bay_{k}_{side}', layers=((0,), (1,)), sorts=[sy(114) + .2, sy(160) - .5])
            for zc in (126, 148):
                car.seats.append((bx + (B.W - 14 if facing == 'W' else 14), zc, 26, facing, PB.name))
        car.lies.append((x0 + 48, 136, 30, f'bay_berth_{k}'))
        if made_day:                                                       # left made up: pillow, folded blanket
            place(car, wear(made_berth(84, 40, seed=950 + k, state='folded'), 990 + k, ['blank3', 'cur3a', 'buff'], n=3, r=3, d=0),
                  x0 + 6, 116, f'bay_berth_{k}', sorts=[sy(156)])
        if night:
            near_state = ['shut', 'half', 'shut', 'open', 'shut', 'half', 'half', 'shut'][k]
            hair_ = ['hblack', 'hflax', 'hwhite', 'hblack', 'hgold', 'hflax', 'hblack', 'hgrey'][k]
            st_ = 'folded' if near_state == 'open' else ('boot' if k in (1, 6) else 'sleeper')
            MB = made_berth(84, 40, seed=960 + k, state=st_, hair=hair_, coat=['cloth', 'quiltb', 'iron', 'buff'][k % 4])
            wear(MB, 970 + k, ['blank3', 'cur3a'], n=3, r=3, d=0)
            place(car, MB, x0 + 6, 116, f'bay_berth_{k}', sorts=[sy(156)])
            # the near bay's curtain, seen through the cut-away wall: in folds to the floor, each its own
            place(car, curtain3(92, 0, near_state, seed=40 + k * 3, cut=44, sway=(.6 if k % 3 == 2 else 0)), x0 + 2, 152,
                  f'near_curtain_{k}', sorts=[sy(160) + .1], shadow=False)
            if k in (2, 4):                                                # boots left out under the berth
                place(car, boots(k), x0 + (60 if k == 2 else 20), 146, f'boots_{k}', sorts=[sy(160) + .2])
            if k == 5:                                                     # a coat hung on the rod's end
                CV = Vox(14, 8, 46)
                cm = (np.abs(CV.x - 7) < 3 + (46 - CV.h) * .12) & (CV.z >= 1) & (CV.z < 6) & (CV.h > 6) & (CV.h < 44)
                CV.put(cm, 'cloth', 3, np.where(CV.x < 6, 3, 2))
                CV.put(cm & (np.abs(CV.x - 7) < .6) & (CV.h < 36), 'cloth', 1, 1)
                place(car, CV, x0 + 88, 151, f'coat_{k}', sorts=[sy(160) + .3])
        # the section's curtain on the aisle edge: shut at night (197 open, one drawn half back), tied back by day
        if night:
            st = 'open' if k == k197 else ('half' if k == 6 else 'shut')
        else:
            st = 'open'
        place(car, curtain3(96, 122, st, seed=k * 7 + (3 if night else 1), sway=(.8 if k % 3 == 1 else 0)), x0, 58,
              f'curtain_{k}', sorts=[sy(64)], shadow=False)
        if (night and k == 2) or (not night and k in (2, 5)):            # the upper's ladder, hooked on
            LV = Vox(14, 8, 84)
            for lx_ in (1, 11):
                LV.box(lx_, lx_ + 2, 2, 4, 0, 82, 'slat3', 5, np.where(LV.x < lx_ + 1, 5, 4))
            for rh in range(10, 80, 12):
                LV.box(1, 13, 2, 4, rh, rh + 2, 'slat3', 5, 5)
            LV.box(0, 14, 0, 3, 80, 84, 'iron', 4, 3)
            wear(LV, 60 + k, ['slat3'], n=2, r=2, d=-1)
            place(car, LV, x0 + 70, 56, 'ladder', sorts=[sy(65)])
        if not night and k in (0, 2, 4, 7):                                 # the bedding rolled at the window end
            BR = wear(bedroll(30, seed=k), 70 + k, ['blank3'], n=3, r=3, d=0)
            RV = Vox(30, 16, 44)
            RV.m[:, :, 26:42] = BR.m[:, :, :16]
            RV.tp[:, :, 26:42] = BR.tp[:, :, :16]
            RV.fr[:, :, 26:42] = BR.fr[:, :, :16]
            RV.mats = list(BR.mats)
            place(car, RV, x0 + (12 if k % 4 == 0 else 54), 3, f'bedroll_{k}', sorts=[sy(18)])
        # the berth plates over each section: back lower and upper
        wall_decal(car, plate_board(f'{n0}', 'brass'), x0 + 8, 98 + 0, 'plate')
        wall_decal(car, plate_board(f'{n0 + 1}', 'brass'), x0 + 70, 98 + 0, 'plate')
        if k % 2 == 1 or k == k197:
            lit = night and k == k197
            S_, fl = oil_lamp3(lit=lit)
            wall_decal(car, S_, x0 + 88, 92, f'lamp_{k}', emit=fl if lit else None)
            lamp(car, x0 + 99, 2, 78, lit=lit, focal=lit, bay=(x0 - 10, x0 + 120), rw=46, rx=70, ry=80, zp=70,
                 spill=(x0 + 10, x0 + 86, 62) if lit else None)
    # E.H., scratched into 197's panel (the dado under its window): two letters cut through the varnish
    eh = Sprite(13, 7)
    stamp_text(eh, 'E.H', 0, 1, 'matchb', 5)
    for (yy, xx) in zip(*np.nonzero(eh.mat >= 0)):
        if hash2(int(xx), int(yy), 7) > .7:
            eh.st[yy, xx] = 4
    wall_decal(car, eh, secs[k197] + 41, 26, 'EH')
    # the rear: stove, coal box, kettle, the luggage pile; racks above
    place(car, stove3(night=night), 904, 2, 'stove', sorts=[sy(46)])
    place(car, luggage_pile(9, w=64, d=56), 1004, 2, 'luggage_pile', sorts=[sy(58)])
    place(car, luggage_pile(11, w=60, d=44), 960, 114, 'luggage_near', sorts=[sy(158)])
    place(car, rack(120, seed=9), 960, 0, 'rack_rear', sorts=[sy(0)], shadow=False)
    place(car, water_can(), 70, 114, 'water_can', sorts=[sy(128)])
    wall_decal(car, notice('NO SPITTING'), 1000, 112, 'notice1')
    wall_decal(car, notice('LAMPS OUT', '11 PM'), 132, 116, 'notice2')
    vestibule(car, 'front')
    vestibule(car, 'rear')
    if night:
        finish_heads(car)
        person_stand(car, look, None, 'N', secs[k197] + 48, 96)
        car.ghoul_glass = True
    else:
        for (k, side, zc, seedp) in ((0, 0, 16, 1), (1, 1, 46, 2), (2, 0, 46, 3), (3, 1, 16, 4), (5, 0, 16, 5), (6, 1, 46, 6),
                                     (7, 0, 16, 8), (1, 0, 136, 9), (5, 1, 148, 10), (6, 0, 126, 11)):
            x0 = secs[k]
            fc = 'E' if side == 0 else 'W'
            lk, v = passenger(9000 + seedp, 'third')
            person_sit(car, lk, v, fc, x0 + (15 if side == 0 else 81), zc, 26, sort=sy(zc) + .3)
        person_stand(car, look, None, 'S', secs[k197] + 52, 92)
    return car


# ---------------------------------------------------------------- the dining car's pieces
def dining_chair(facing='E', seed=0, cls='first'):
    """FIRST's dining chair: a mahogany frame on turned legs, the seat and the back upholstered in claret with a row of
    brass nails, a carved top rail; side on (it faces along the car). Seat top 28, back 54. Parts: 0 all"""
    W, D, H = 30, 26, 58
    V = Vox(W, D, H)
    x, z, h = V.x, V.z, V.h
    wood, cloth = ('mahog', 'claret') if cls == 'first' else ('teak', 'moq2')
    for (lx, lz) in ((4, 3), (24, 3), (4, D - 6), (24, D - 6)):
        V.box(lx, lx + 3, lz, lz + 3, 0, 22, wood, 3, np.where(V.x < lx + 1, 4, 2))
    V.box(3, 28, 2, D - 2, 20, 23, wood, 3, 3)
    seat = (x >= 4) & (x < 28) & (z >= 3) & (z < D - 3) & (h >= 22) & (h < 28)
    plush(V, seat, cloth, 14, D / 2, 28, 12, D / 2, 4, base=.15)
    V.put((x >= 4) & (x < 28) & (z >= D - 4) & (z < D - 3) & (h >= 23) & (h < 25) & ((x.astype(int) % 3) == 0), 'brass', 5, 5)
    lean = np.clip((h - 28) / 26, 0, 1) * 4
    back = (x >= 1 - lean + 3) & (x < 7 - lean + 3) & (z >= 3) & (z < D - 3) & (h >= 26) & (h < 52)
    plush(V, back, cloth, 3, D / 2, 40, 4, D / 2, 12)
    V.box(0, 5, 2, D - 2, 50, 55, wood, 4, 3)
    V.box(1, 4, 2, 5, 0, 54, wood, 3, 2)
    V.box(1, 4, D - 5, D - 2, 0, 54, wood, 3, 2)
    wear(V, seed, [cloth], n=2, r=2.5, d=0)
    if facing == 'W':
        flipx(V)
    return V


def dining_table(seats=4, night=False, laid=True, seed=0, lamp_lit=False, tray=False, state=None):
    """a dining table hinged under the window on its pedestal. state: 'laid' (a white cloth a step down from paper
    white, its fall and pressed folds, silver at each place, a cruet, a bud vase), 'bare' (the mahogany top with its
    fiddle rail, the cloths folded in a stack on it), 'used' (a crumpled cloth with a stain and a napkin thrown down).
    A table of four runs 64 px into the car, a table of two 40"""
    state = state or ('laid' if laid else 'bare')
    D = 60 if seats == 4 else 40
    V = Vox(40, D + 2, 48)
    x, z, h = V.x, V.z, V.h
    rr = np.random.RandomState(seed)
    V.box(17, 23, D / 2 - 3, D / 2 + 3, 0, 30, 'mahog', 3, np.where(V.x < 19, 4, 2))
    V.box(10, 30, D / 2 - 8, D / 2 + 8, 0, 3, 'mahog', 3, 2)
    if state == 'bare':
        V.box(2, 38, 1, D, 30, 32, 'mahog', 4, 3)
        V.box(2, 38, 1, D, 32, 33, 'mahog', 3, 3)
        V.box(3, 37, 2, D - 1, 32, 33, 'mahog', 4, 3)
        V.box(2, 38, D - 1, D, 32, 34, 'brass', 4, 4)                                  # the fiddle rail
        if rr.rand() < .7:                                                              # the cloths folded in a stack
            for k in range(rr.randint(2, 5)):
                V.box(10 + k, 30 - k, 8 + k * .5, 24 - k * .5, 33 + k * 2, 35 + k * 2, 'tlinen', 4, np.where(V.z > 22, 2, 3))
        wear(V, seed + 400, ['mahog'], n=3, r=3, d=0)
        return V
    V.box(2, 38, 1, D, 30, 32, 'tlinen', 4, 3)
    V.box(2, 38, D - 1, D, 22, 32, 'tlinen', 3, np.where(((V.x.astype(int)) % 9) < 1, 2, 3))
    V.put((x >= 2) & (x < 38) & (z >= 1) & (z < D) & (h >= 31) & (h < 32) & ((np.abs(x - 20) < .6) | (np.abs(z - D / 2) < .6)), 'tlinen', 3, 3)
    if rr.rand() < .5:                                                                  # a stain, its own shape
        cx_, cz_ = rr.uniform(8, 32), rr.uniform(6, D - 6)
        V.put((((x - cx_) / rr.uniform(2, 4)) ** 2 + ((z - cz_) / rr.uniform(2, 3)) ** 2 <= 1) & (h >= 31) & (h < 32), 'tlinen', 2, 2)
    if state == 'used':                                                                 # crumpled, a napkin thrown down
        bump = (hash2((x // 4).astype(int), (z // 4).astype(int), seed) > .5) & (h >= 31) & (h < 33) & (x >= 3) & (x < 37) & (z >= 2) & (z < D - 1)
        V.put(bump, 'tlinen', 4, 3)
        V.put(bump & (hash2((x // 4).astype(int), (z // 4).astype(int), seed + 1) > .6) & (h >= 32), 'tlinen', 2, 2)
        V.box(22, 30, D * .3, D * .3 + 7, 32, 35, 'tlinen', 4, 3)
        V.box(8, 13, D * .6, D * .6 + 5, 32, 36, 'enamel', 4, 3)                          # a cup left
        laid = False
    if state == 'laid':
        places = [(9, D * .25), (31, D * .25), (9, D * .75), (31, D * .75)] if seats == 4 else [(9, D / 2), (31, D / 2)]
        for (px_, pz) in places:
            V.put((np.hypot(x - px_, (z - pz) * 1.1) < 5) & (h >= 32) & (h < 33), 'tlinen', 4, 4)          # the plate
            V.put((np.hypot(x - px_, (z - pz) * 1.1) < 3) & (h >= 32) & (h < 33.5), 'tlinen', 3, 3)
            for dz in (-7, 7):
                V.box(px_ - 3, px_ + 3, pz + dz, pz + dz + 1, 32, 33, 'silver', 5, 4)                   # knife, fork
            V.box(px_ + (5 if px_ < 20 else -7), px_ + (7 if px_ < 20 else -5), pz - 2, pz, 32, 37, 'etched', 5, 4)   # glass
        V.box(18, 22, D / 2 - 3, D / 2 + 1, 32, 38, 'silver', 5, 4)                                    # the cruet
        V.box(19, 21, D / 2 + 3, D / 2 + 5, 32, 40, 'etched', 4, 3)                                    # the bud vase
        V.box(18, 22, D / 2 + 3, D / 2 + 5, 40, 43, 'claret' if rr.rand() < .6 else 'gold', 5, 4)
        for k in range(rr.randint(1, 4)):                                      # a napkin, a roll, a cup: each its own
            px_, pz = places[rr.randint(len(places))]
            V.box(px_ - 2, px_ + 2, pz - 2 + k, pz + 2 + k, 33, 34 + rr.randint(3), ['tlinen', 'straw', 'enamel'][rr.randint(3)], 5, 4)
    if tray:
        V.box(8, 32, D / 2 - 10, D / 2 + 10, 32, 34, 'silver', 5, 4)
        V.put((np.hypot(x - 20, (z - D / 2) * 1.2) < 5) & (h >= 34) & (h < 41), 'silver', 4, 3)
        V.box(19, 21, D / 2 - 1, D / 2 + 1, 41, 43, 'silver', 5, 5)
    return V


def table_lamp(lit=False):
    """the little shaded table lamp (a candle under a silk shade) by the window: the dining car's lamps"""
    S = Sprite(12, 20)
    x, y = S.grid()
    S.put(R_(x, y, 5, 8, 7, 18), 'silver', np.where(x < 6, 5, 3))
    S.put(R_(x, y, 3, 17, 9, 20), 'silver', 4)
    S.put(poly(x, y, [(2, 9), (10, 9), (8, 2), (4, 2)]), 'claret' if not lit else 'flame', np.where(x < 6, 4, 3))
    em = []
    if lit:
        S.put(R_(x, y, 5, 6, 7, 10), 'flame', 5)
        em = [(6, 7)]
    S.outline(lit_step=None)
    if lit:
        S.put(R_(x, y, 5, 6, 7, 9), 'flame', 5)
    return S, em


def kitchen_range(w=96, night=False):
    """the galley range: a long cast-iron range with its rail, the oven doors, the plates with pots and a kettle, the
    hood and flue above"""
    V = Vox(w, 40, 126)
    x, z, h = V.x, V.z, V.h
    V.box(2, w - 2, 4, 36, 0, 34, 'castiron', 3, 3)
    for k in range(3):
        V.box(6 + k * (w - 12) / 3, 4 + (k + 1) * (w - 12) / 3, 35, 36, 6, 26, 'castiron', 2, 2)
        V.box(10 + k * (w - 12) / 3, 14 + k * (w - 12) / 3, 36, 37, 14, 18, 'brass', 4, 4)
    V.box(0, w, 34, 38, 28, 31, 'brass', 5, 4)                                        # the rail
    V.box(2, w - 2, 4, 36, 34, 36, 'castiron', 4, 3)
    for (pcx, pr, ph) in ((18, 8, 12), (44, 7, 9), (72, 9, 14)):
        V.put((np.hypot(x - pcx, (z - 18) * 1.1) < pr) & (h >= 36) & (h < 36 + ph), 'can' if pcx != 44 else 'copper',
              4, np.where(x < pcx - 2, 4, 3))
    V.box(0, w, 0, 26, 88, 104, 'castiron', 3, 2)                                     # the hood
    V.box(w / 2 - 5, w / 2 + 5, 4, 14, 104, 126, 'castiron', 3, 2)
    if night:
        V.box(10, 22, 36, 37, 6, 10, 'flame', 2, 2)
    return V


def sink_unit(w=60):
    V = Vox(w, 34, 60)
    V.box(1, w - 1, 2, 32, 0, 34, 'teak', 3, 3)
    V.box(0, w, 0, 34, 34, 36, 'can', 5, 4)
    for cx_ in (w * .3, w * .72):
        V.box(cx_ - 10, cx_ + 10, 6, 26, 30, 36, 'can', 2, 2)
        V.box(cx_ - 1, cx_ + 1, 0, 10, 36, 46, 'brass', 4, 3)
    V.box(4, w - 4, 0, 4, 40, 58, 'teak', 3, 3)                                       # the dish rack
    for k in range(8):
        V.box(6 + k * (w - 12) / 8, 8 + k * (w - 12) / 8, 2, 10, 42, 54, 'tlinen', 5, 4)
    return V


def icebox(w=40):
    V = Vox(w, 34, 80)
    V.box(1, w - 1, 0, 32, 0, 74, 'oak', 3, 3)
    x, z, h = V.x, V.z, V.h
    V.put((z >= 31) & (np.abs(h - 40) < .6) & (x > 3) & (x < w - 3), 'oak', 1, 1)
    V.box(w - 8, w - 5, 32, 33, 50, 56, 'brass', 5, 5)
    V.box(w - 8, w - 5, 32, 33, 22, 28, 'brass', 5, 5)
    return V


def urn(night=False):
    """the pantry's coffee urn: a tall copper drum with a brass tap and lid on a stand"""
    V = Vox(30, 30, 70)
    x, z, h = V.x, V.z, V.h
    V.box(2, 28, 2, 28, 0, 30, 'teak', 3, 3)
    r = np.hypot(x - 15, (z - 15) * 1.1)
    V.put((r < 10) & (h >= 30) & (h < 58), 'copper', 4, np.where(x < 11, 5, np.where(x > 19, 2, 3)))
    V.put((r < 7) & (h >= 58) & (h < 63), 'brass', 5, 4)
    V.box(14, 16, 24, 28, 36, 40, 'brass', 5, 5)
    return V


def glass_rack(w=80):
    """the pantry's glass racks on the back wall: shelves with stemmed glasses upside down and a bar to stop them"""
    S = Sprite(w, 46)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, 46), 'mahog', 2)
    for r in range(3):
        y0 = 4 + r * 14
        S.put(R_(x, y, 2, y0 + 10, w - 2, y0 + 12), 'mahog', 4)
        S.put(R_(x, y, 2, y0 + 5, w - 2, y0 + 6), 'brass', 4)
        for k in range(int((w - 6) / 7)):
            gx = 5 + k * 7
            S.put(R_(x, y, gx, y0 + 2, gx + 4, y0 + 8) | R_(x, y, gx + 1.5, y0 + 8, gx + 2.5, y0 + 10), 'etched', np.where(x < gx + 2, 5, 3))
    S.outline(lit_step=None)
    return S


def desk(w=48, mat='oak'):
    V = Vox(w, 34, 60)
    V.box(1, w - 1, 0, 32, 0, 32, mat, 3, 3)
    V.box(0, w, 0, 34, 32, 34, mat, 4, 3)
    x, z, h = V.x, V.z, V.h
    V.put((z >= 31) & (np.abs(h - 24) < .6) & (x > 3) & (x < w - 3), mat, 1, 1)
    V.box(4, w - 4, 0, 6, 34, 56, mat, 3, 3)                                          # pigeonholes at the back
    for k in range(4):
        V.box(6 + k * (w - 12) / 4, 4 + (k + 1) * (w - 12) / 4, 5, 6, 38, 52, 'band', 1, 1)
        V.box(7 + k * (w - 12) / 4, 9 + k * (w - 12) / 4, 4, 6, 40, 46, 'letter', 5, 4)
    V.box(10, 30, 12, 26, 34, 35, 'letter', 5, 4)                                    # a ledger, open
    V.box(19.5, 20.5, 12, 26, 34, 35.5, 'letter', 2, 2)
    return V


def stool(mat='oak'):
    V = Vox(22, 22, 30)
    V.box(9, 13, 9, 13, 0, 24, 'castiron', 3, 2)
    x, z, h = V.x, V.z, V.h
    V.put((np.hypot(x - 11, (z - 11) * 1.1) < 10) & (h >= 24) & (h < 28), mat, 4, 3)
    V.put((np.hypot(x - 11, (z - 11) * 1.1) < 9) & (h < 2), 'castiron', 3, 2)
    return V


# ---------------------------------------------------------------- car 56: FIRST dining car
def car_dining(night=False, look='m_tee_swept'):
    """FIRST dining car, car 56: the galley at the front (the range under its hood, twin sinks with a dish rack, the
    icebox), the pantry (the coffee urn, the glass racks, the steward's desk), a side passage past both; the saloon of 6
    bays 1.5 tiles apart, tables of four under the windows and tables of two on the near side (36 seats), upholstered
    claret chairs, white cloths, silver and a little shaded lamp on every table; mahogany, etched glass, two-globe gas
    lamps. By night: laid for breakfast and dark, but one table lamp burning where something has set a tray down"""
    car = Car('dining', 56, 'First, dining car', seed=56)
    car.range_txt = ('', '')
    car.wornlane = None
    car.floor_zones = [(64, 348, 0, 104, 'tiles'), (64, 352, 104, 160, 'boards')]
    bays = [352 + 96 * b for b in range(6)]
    car.windows = [(196, 30, 'frost'), (300, 36, 'plate')] + [(x0 + 48, 60, 'plate') for x0 in bays] + [(1000, 40, 'plate')]
    car.near_windows = [x0 + 48 for x0 in bays] + [150, 300]
    car.walk = [(T, 352, 114, 154), (352, L - T, 66, 110)]
    # the galley and the pantry, their stub wall to the side passage, their partitions
    place(car, kitchen_range(96, night), 66, 0, 'range', sorts=[sy(40)])
    place(car, sink_unit(60), 168, 0, 'sinks', sorts=[sy(34)])
    place(car, icebox(40), 68, 58, 'icebox', sorts=[sy(92)])
    place(car, urn(night), 236, 2, 'urn', sorts=[sy(32)])
    place(car, desk(48, 'mahog'), 290, 62, 'steward_desk', sorts=[sy(96)])
    if night:                                                          # the steward's lamp, out
        S_, fl = oil_lamp3(lit=False)
        wall_decal(car, S_, 303, 70, 'steward_lamp')
    wall_decal(car, glass_rack(70), 264, 112, 'glass_rack')
    for xp, d in ((228, 104), (346, 104)):
        place(car, partition(d, mat='mahog'), xp, 0, f'partition_{xp}', sorts=[sy(0) + .1])
    place(car, corridor_wall(286, doors=[(70, 104), (200, 234)], plates=[], closed={0} if night else set(), mat='mahog',
                             metal='brass', glass='etched'), 64, 104, 'galley_wall', sorts=[sy(112) + .1])
    # the saloon
    rr = np.random.RandomState(56)
    focal_bay = 3
    for b, x0 in enumerate(bays):
        for (tz, seats_, dz) in ((0, 4, 62), (116, 2, 42)):
            tray = night and b == focal_bay and tz == 0
            if night:
                st_ = 'laid' if tray else ('used' if (b, tz) == (1, 0) else 'bare')
            else:
                st_ = {(0, 0): 'laid', (2, 0): 'laid', (4, 0): 'laid', (5, 0): 'used', (1, 116): 'laid', (3, 116): 'laid'}.get((b, tz), 'bare')
            T_ = dining_table(seats_, night, True, seed=b * 2 + (tz > 0), tray=tray, state=st_)
            place(car, T_, x0 + 28, tz, f'table_{b}_{seats_}', sorts=[sy(tz + T_.D)])
            zs_ = (4, 32) if seats_ == 4 else (tz + 7,)
            for zc in zs_:
                for (cx_, fc) in ((x0 + 2, 'E'), (x0 + 64, 'W')):
                    C = dining_chair(fc, seed=b * 10 + seats_ + (fc == 'W') * 3 + zc)
                    zc0 = zc if seats_ == 4 else zc
                    PC = place(car, C, cx_, zc0, f'chair_{b}_{seats_}_{fc}_{zc}', sorts=[sy(zc0) + .1])
                    hip = cx_ + (14 if fc == 'E' else 16)
                    car.seats.append((hip, zc0 + 13, 28, fc, PC.name))
            if tz == 0:
                lit = night and b == focal_bay
                S_, em = table_lamp(lit)
                wall_decal(car, S_, x0 + 43, 52, f'tlamp_{b}', emit=em if lit else None)
                if lit:
                    lamp(car, x0 + 48, 30, 40, lit=True, focal=True, bay=(x0 - 40, x0 + 136), rw=40, rx=70, ry=70, zp=60,
                         col=(255, 210, 150), s=1.15, R=150)
        if b % 2 == 1:
            S_, em = gas_lamp(2, False, etched=True)
            wall_decal(car, S_, x0 - 20, 122, f'gas_{b}')
        wall_decal(car, velvet_curtains(60, drawn=False), x0 + 48 - 42, GTOP + 12, 'curtains')
    # the rear: the sideboard with the silver, the linen cupboard
    V = Vox(150, 36, 70)
    V.box(0, 150, 0, 32, 0, 36, 'mahog', 3, 3)
    V.box(0, 150, 0, 34, 36, 38, 'etched', 5, 4)
    for k in range(5):
        V.box(6 + k * 29, 30 + k * 29, 31, 32, 6, 30, 'mahog', 4, 4)
        V.box(16 + k * 29, 20 + k * 29, 32, 33, 18, 20, 'brass', 5, 5)
    for k in range(6):
        V.box(10 + k * 22, 20 + k * 22, 8, 22, 38, 41 + (k % 3) * 3, 'silver', 5, 4)
    place(car, V, 932, 0, 'sideboard', sorts=[sy(36)])
    V = Vox(90, 40, 46)
    V.box(0, 90, 0, 36, 0, 40, 'mahog', 3, 3)
    V.box(0, 90, 0, 38, 40, 42, 'mahog', 4, 3)
    V.box(0, 90, 36, 38, 38, 42, 'gold', 4, 4)
    for k in range(3):
        V.box(6 + k * 28, 30 + k * 28, 36, 37, 6, 34, 'mahog', 4, 4)
        V.box(16 + k * 28, 20 + k * 28, 37, 38, 20, 22, 'brass', 5, 5)
    place(car, V, 960, 116, 'linen_cupboard', sorts=[sy(156)])
    wall_decal(car, notice('LUNCHEON', '12.30'), 1010, 112, 'notice1')
    wall_decal(car, notice('NO SMOKING'), 70, 124, 'notice2')
    vestibule(car, 'front')
    vestibule(car, 'rear')
    if night:
        person_stand(car, look, None, 'N', bays[focal_bay] + 48, 92)
    else:
        diners = [(0, 'E', 4), (2, 'W', 32), (4, 'E', 32), (3, 'W', 123)]
        for i, (b, fc, zc) in enumerate(diners):
            x0 = bays[b]
            lk, v = passenger(7000 + i, 'first')
            v = (v[0], v[1], v[2], None)                              # hats off at table
            person_sit(car, lk, v, fc, x0 + (16 if fc == 'E' else 80), zc + 13, 28, sort=sy(zc + 13) + .3)
        lk, v = passenger(7100, 'second')
        person_stand(car, lk, ('tlinen', 'iron', False, None, 'hblack', 'olive', None), 'W', 560, 96, name='waiter')
        person_stand(car, look, None, 'S', 820, 100)
    return car


# ---------------------------------------------------------------- car 4: the MAIL and sorting car
def letter_cases(w, seed=0, dead=False):
    """the letter cases: pigeonholes in oak along the back wall, every hole its own fullness (a few letters standing
    in it, a bundle, empty); the route labels on the rail. 2D on the back wall"""
    rr = np.random.RandomState(seed)
    H_ = 84
    S = Sprite(w, H_)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, H_), 'oak', 3)
    cw, ch = 11, 10
    for r in range(7):
        for c in range(int((w - 4) // cw)):
            X0, Y0 = 3 + c * cw, 4 + r * ch
            S.put(R_(x, y, X0, Y0, X0 + cw - 2, Y0 + ch - 2), 'band', 1)
            n = rr.choice([0, 0, 1, 2, 3, 4, 6])
            for k in range(n):
                lx = X0 + 1 + k
                S.put(R_(x, y, lx, Y0 + 2 + (k % 2), lx + 1, Y0 + ch - 2), 'letter', 5 if k % 2 == 0 else 3)
            if r == 0 or True:
                S.put(R_(x, y, X0, Y0 + ch - 2, X0 + cw - 2, Y0 + ch - 1), 'oak', 5)
    S.put(R_(x, y, 0, 0, w, 3), 'oak', 4)
    S.outline(lit_step=None)
    return S


def sorting_table(w):
    V = Vox(w, 34, 44)
    x, z, h = V.x, V.z, V.h
    V.box(0, w, 4, 32, 34, 37, 'oak', 5, 4)
    V.box(0, w, 30, 32, 30, 34, 'oak', 3, 2)
    for lx in np.arange(6, w - 4, 60):
        V.box(lx, lx + 4, 8, 12, 0, 34, 'castiron', 3, 2)
        V.box(lx, lx + 4, 26, 30, 0, 34, 'castiron', 3, 2)
    rr = np.random.RandomState(3)
    for k in range(int(w / 9)):                                     # letters dumped on the table, a few bundles
        lx, lz = rr.uniform(2, w - 10), rr.uniform(6, 26)
        V.box(lx, lx + 7, lz, lz + 4, 37, 38, 'letter', 5 if rr.rand() < .5 else 4, 3)
    for lx in (30, 120, 200):
        V.box(lx, lx + 12, 14, 22, 37, 41, 'letter', 4, 3)
        V.box(lx + 5, lx + 7, 14, 22, 37, 41.5, 'cloth', 3, 2)
    return V


def pouch_rack(w, n=5, seed=0, h_top=72, d=40):
    """the pouch rack: an iron frame with hooks along its top rail; canvas sacks hang open from it, each its own
    fullness, slumped; the stencilled ones"""
    rr = np.random.RandomState(seed)
    V = Vox(w, d, h_top + 4)
    x, z, h = V.x, V.z, V.h
    V.box(0, w, d / 2 - 2, d / 2 + 2, h_top - 3, h_top, 'castiron', 3, 2)
    for px_ in (1, w - 4):
        V.box(px_, px_ + 3, d / 2 - 2, d / 2 + 2, 0, h_top, 'castiron', 3, 2)
    xs_ = np.cumsum(rr.uniform(.75, 1.25, n))
    xs_ = (xs_ - xs_[0] * .5) / (xs_[-1] + xs_[0] * .5) * w                  # uneven spacing along the rail
    for k in range(n):
        cx_ = xs_[k]
        full = rr.uniform(.3, 1)
        top = h_top - 4
        bot = 4 + (1 - full) * 30
        r_ = w / n / 2 - 2 + rr.uniform(-2, 2)
        lean = rr.uniform(-.35, .35)                                    # each slumps its own way
        hh_ = (h - bot) / (top - bot)
        cxh = cx_ + lean * (top - h) * .35
        rad = r_ * (.5 + .5 * np.sin(np.clip(hh_, 0, 1) * np.pi * .9 + .2) * full)
        m = (np.hypot(x - cxh, (z - d / 2) * 1.2) < rad) & (h >= bot) & (h < top)
        V.put(m, 'sack', np.where(x < cxh - r_ * .3, 4, 3), np.where(x < cxh - r_ * .3, 4, np.where(x > cxh + r_ * .4, 2, 3)))
        state = rr.randint(3)
        if state == 0:                                                   # open: the dark mouth under the hook
            V.put(m & (h >= top - 3), 'band', 1, 1)
        elif state == 1:                                                 # tied with a cord
            V.put(m & (np.abs(h - top + 5) < 1.2), 'rope', 3, 3)
        else:                                                            # a brass-tagged pouch
            V.put(m & (np.abs(h - top + 9) < 2.5) & (np.abs(x - cxh) < 2.5), 'brass', 4, 4)
    return V


def sack_pile(w=180, d=46, seed=0, dead=True):
    """the dead letters: sacks heaped on the floor (a hiding place), one stencilled DEAD LETTER, bundles of letters
    spilled from it, one tied with red string (Grandma's, to Elias)"""
    rr = np.random.RandomState(seed)
    V = Vox(w, d, 44)
    x, z, h = V.x, V.z, V.h
    for k in range(9):
        cx_, cz_ = rr.uniform(16, w - 16), rr.uniform(14, d - 12)
        rx_, rz_, rh_ = rr.uniform(14, 22), rr.uniform(10, 14), rr.uniform(14, 26)
        m = ((x - cx_) / rx_) ** 2 + ((z - cz_) / rz_) ** 2 + (h / rh_) ** 2 <= 1
        V.put(m & (V.m < 0), 'sack', np.where(x < cx_ - rx_ * .3, 4, 3), np.where(x < cx_ - rx_ * .3, 4, np.where(x > cx_ + rx_ * .4, 2, 3)))
    if dead:
        V.box(60, 108, d - 4, d - 2, 4, 20, 'sack', 4, 4)
        vox_text(V, 'DEAD', 62, d - 2, 13, 'iron', 1)
        vox_text(V, 'LETTER', 62 + 22, d - 2, 13, 'iron', 1) if False else vox_text(V, 'LETTER', 82, d - 2, 6, 'iron', 1)
        for k in range(7):
            lx, lz = 110 + rr.uniform(0, 40), d - rr.uniform(2, 12)
            V.box(lx, lx + 7, lz - 4, lz, 0, 1, 'letter', 5 if k % 2 else 4, 3)
        V.box(118, 130, d - 14, d - 6, 0, 5, 'letter', 4, 3)              # the bundle, tied with red string
        V.box(123, 125, d - 14, d - 6, 0, 5.5, 'berry', 3, 3)
        V.box(118, 130, d - 11, d - 10, 0, 5.5, 'berry', 3, 3)
    return V


def catcher_arm(folded=True):
    """the mail catcher at the side door: an iron arm on a pivot post, folded back against the door frame"""
    S = Sprite(16, 70)
    x, y = S.grid()
    S.put(R_(x, y, 6, 0, 10, 70), 'castiron', np.where(x < 7, 4, 2))
    S.put(R_(x, y, 3, 6, 13, 10) | R_(x, y, 3, 60, 13, 64), 'castiron', 3)
    S.put(poly(x, y, [(10, 14), (15, 18), (15, 52), (10, 56)]), 'castiron', 3)
    S.outline(lit_step=None)
    return S


def car_mail(night=False, look='m_tee_swept'):
    """the MAIL and sorting car, car 4: the letter cases along the back wall with the sorting table in front of them
    (the mail game), the pouch racks of hanging sacks, the side door with the catcher arm folded by it, the stove and
    the clerk's desk at the rear; on the near side the dead-letter sacks (a hiding place) and more sacks by the racks;
    Post Office drab, oak, iron, canvas. By night one lamp burns at the clerk's desk"""
    car = Car('mail', 4, 'Mail and sorting car', seed=4)
    car.range_txt = ('', '')
    car.wornlane = (64, 112)
    car.windows = [(960, 30, 'frost'), (1092 - 70, 26, 'frost')]
    car.near_windows = [400, 760]
    car.walk = [(T, L - T, 66, 110)]
    wall_decal(car, letter_cases(560, 4), 72, 118, 'letter_cases')
    wall_decal(car, letter_cases(200, 5), 640, 118, 'letter_cases2')
    place(car, sorting_table(448), 96, 26, 'sorting_table', sorts=[sy(60)])
    for k, xs_ in enumerate((96, 200, 300, 400, 500)):
        place(car, stool(), xs_, 70 - 4, f'stool_{k}', sorts=[sy(88)]) if False else None
    place(car, pouch_rack(260, 6, seed=1), 600, 6, 'pouch_rack', sorts=[sy(46)])
    place(car, pouch_rack(200, 5, seed=2, h_top=44), 660, 114, 'pouch_rack_near', sorts=[sy(154)])
    place(car, sack_pile(190, 46, seed=4), 92, 114, 'dead_letters', sorts=[sy(160)])
    # the side door in the back wall (the catcher's door), the arm folded by it
    door = Sprite(64, WALL - 10)
    xx, yy = door.grid()
    door.put(R_(xx, yy, 0, 0, 64, WALL - 10), 'rpo', np.where(xx < 3, 4, np.where(xx > 60, 2, 3)))
    door.put(R_(xx, yy, 30, 0, 34, WALL - 10), 'rpo', 1)
    door.put(R_(xx, yy, 6, 20, 26, 46) | R_(xx, yy, 38, 20, 58, 46), 'etched', 3)
    door.outline(lit_step=None)
    wall_decal(car, door, 870, WALL - 4, 'side_door')
    wall_decal(car, catcher_arm(), 940, 100, 'catcher_arm')
    place(car, stove3(night=night), 962, 2, 'stove', sorts=[sy(46)])
    place(car, desk(56, 'oak'), 1028, 2, 'clerk_desk', sorts=[sy(36)])
    C = turn(dining_chair('E', cls='second'), 'N') if False else dining_chair('E', cls='second')
    PC = place(car, C, 1030, 36, 'clerk_chair', sorts=[sy(36) + .1])
    car.seats.append((1044, 49, 28, 'E', PC.name))
    for (lx, lit) in ((200, False), (420, False), (1064, night)):
        S_, fl = oil_lamp3(lit=lit)
        wall_decal(car, S_, lx - 11, 124 if lx < 900 else 66, f'lamp_{lx}', emit=fl if lit else None)
        pass
        if lit and lx == 1064:
            lamp(car, lx, 2, 50, lit=True, focal=True, bay=(900, 1088), rw=50, rx=80, ry=80, zp=40, R=210)
    wall_decal(car, notice('NO ADMITTANCE'), 1000, 116, 'notice1')
    wall_decal(car, notice('PULL CORD', 'TO STOP'), 760, 128 - 4, 'notice2') if False else None
    wall_decal(car, plate_board('DEAD LETTER OFFICE', 'enamel', 'quiltb'), 100, 26, 'dlo') if False else None
    vestibule(car, 'front')
    vestibule(car, 'rear')
    if night:
        person_stand(car, look, None, 'W', 1000, 120)
    else:
        lk, v = passenger(8000, 'second')
        person_stand(car, lk, ('rpo', 'iron', True, 'cap', 'hwhite', 'ruddy', 'full'), 'N', 300, 72, name='clerk')
        lk, v = passenger(8001, 'second')
        person_stand(car, lk, ('rpo', 'iron', False, None, 'hblack', 'brown', None), 'N', 470, 72, name='clerk')
        person_stand(car, look, None, 'S', 240, 108)
    return car
