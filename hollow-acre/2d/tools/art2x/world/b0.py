"""b0: the BUILDING EXTERIORS style sample, at 2x, in the approved W0 style and the STANDARD 12 world rules.

    python3 b0.py <out dir>

Five buildings, each in the story's state (STORY_V2), each with its owner's personality and the run-down horror mood:
  - Grandpa's farmhouse (the lamp in the window that faces the Acre, the porch, his empty chair) and his shed, its door
    open on his workbench;
  - Coyle's General Store: the shop window, the sign, the porch and its light, the corkboard, the stair to the Coyles'
    rooms above;
  - the church on Church Hill with its bell tower;
  - Agnes's house: one ordinary town house, kept;
  - the Fen cutter's hut on its stilts over black water (the district building).

The rules for every building (STANDARD 12.1 and 12.3): nothing stamped (every window, door and roof composed from parts and
seeded, none the same as another), neglect read from the outline first (a sagging ridge, an uneven eave, a lifted
shingle), each roof with one lit block at its upper left, a cast shadow down and to the right, the story props, and at
night one lit focal window. The craft is the farmhouse's (house2x): roofs the biggest mass lit by their planes and quiet in
the middle, eaves casting solid shadows on the wall, materials read by their own marks (clapboard lips, brick bond, board
and batten, slate courses), outlines in each material's darkest step.
"""
import os, sys, math, copy, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
from wk import Sprite, RAMPS, hx, poly, ellipse, soft_ellipse, shifted_ramp, hash2, vnoise, poisson
import house2x as Hs
from house2x import rect

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- new ramps (outline, deep, shadow, base, light, highlight)
RAMPS['whitew'] = [hx(c) for c in ['#16141a', '#3a3a40', '#6a6a6c', '#908e8a', '#b4b0a6', '#d2ccbe']]     # old whitewash
RAMPS['dblue'] = [hx(c) for c in ['#0e1218', '#1e2834', '#2e3e4e', '#405466', '#566c7c', '#7a8c94']]      # dusty blue clapboard
RAMPS['sage'] = [hx(c) for c in ['#0e140e', '#1e2a1e', '#2e3e2c', '#40523a', '#56684a', '#788a64']]       # shutter green
RAMPS['oxred'] = [hx(c) for c in ['#160a0a', '#341412', '#521e18', '#6e2a1e', '#8a3c28', '#a8563a']]      # oxide red paint
RAMPS['tin'] = [hx(c) for c in ['#121216', '#262830', '#3c4048', '#545a60', '#70767a', '#9aa0a0']]        # galvanised tin
RAMPS['rust'] = [hx(c) for c in ['#140a06', '#2e160c', '#4c2412', '#6a3418', '#8a4a22', '#a86a36']]
RAMPS['tar'] = [hx(c) for c in ['#0a0a0c', '#16161a', '#222226', '#2e2e32', '#3c3c40', '#56565a']]        # tarpaper
RAMPS['brass'] = [hx(c) for c in ['#1a1206', '#3c2a0e', '#6a4c18', '#9a7226', '#c89a3c', '#ecd27a']]
RAMPS['awnr'] = [hx(c) for c in ['#1a0a0c', '#3a1416', '#5a1e1e', '#7a2a26', '#963c30', '#b25a44']]       # faded awning red
RAMPS['awnw'] = [hx(c) for c in ['#1a1814', '#3c3830', '#6a6454', '#8e8670', '#aca48a', '#c8c0a4']]       # its cream stripe
RAMPS['sglass'] = [hx(c) for c in ['#0a0810', '#1c1430', '#2e2250', '#46306a', '#6a4880', '#9a70a0']]     # stained glass, violet
RAMPS['sglassr'] = [hx(c) for c in ['#100808', '#2e1010', '#521a16', '#7a2a1c', '#a04428', '#c87040']]    # stained glass, red
RAMPS['sglassg'] = [hx(c) for c in ['#080e0a', '#122218', '#1c3826', '#2a5034', '#3e6c44', '#62905a']]    # stained glass, green
RAMPS['crepe'] = [hx(c) for c in ['#060608', '#0e0e12', '#18181e', '#22222a', '#30303a', '#46464e']]      # mourning crepe
RAMPS['water2'] = [hx(c) for c in ['#060a0a', '#0e1616', '#162222', '#1e2e2c', '#2c403c', '#56706a']]     # Fen water
RAMPS['peat'] = [hx(c) for c in ['#0e0a08', '#1e1510', '#2e2018', '#3e2c20', '#523a2a', '#6c4e38']]
RAMPS.setdefault('apple', [hx(c) for c in ['#1c0808', '#3e0e0e', '#661812', '#8e2418', '#b23a22', '#d6603a']])
RAMPS.setdefault('linen', [hx(c) for c in ['#18161a', '#3a3838', '#6a6660', '#928c80', '#b4ac9c', '#d4cab6']])


def line(S, x0, y0, x1, y1, mat, st, w=1, lock=False):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for k in range(n + 1):
        t = k / n
        px_, py_ = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        for d in range(w):
            S.px(int(round(px_)) + (d if abs(y1 - y0) > abs(x1 - x0) else 0), int(round(py_)) + (0 if abs(y1 - y0) > abs(x1 - x0) else d), mat, st, lock=lock)


def text_mask(txt, W, H, x, y, size=1, font=None):
    """a hand-lettered sign's letters as a mask (PIL's bitmap font, each stroke 1 art px, `size` px per font px)"""
    im = Image.new('L', (W // size + 1, H // size + 1), 0)
    d = ImageDraw.Draw(im)
    d.text((x // size, y // size), txt, fill=255, font=font or ImageFont.load_default())
    a = np.asarray(im) > 100
    if size > 1:
        a = np.kron(a, np.ones((size, size), bool))
    return a[:H, :W]


def text_w(txt, size=1):
    f = ImageFont.load_default()
    b = f.getbbox(txt)
    return (b[2] - b[0]) * size


# ---------------------------------------------------------------- the kit
class Kit(Hs.House):
    """house2x's craft, generalised: clapboard, brick, board and batten, roofs with a sagging ridge, windows and doors
    composed from parts and seeded, porches, foundations, the cast shadow"""

    def __init__(self, W, H, AX, AY, night=False, seed=0):
        self.W, self.H, self.AX, self.AY = W, H, AX, AY
        self.night = night
        self.seed = seed
        self.rng = np.random.RandomState(seed)
        S = self.S = Sprite(W, H)
        self.x, self.y = S.grid()
        self.glow = []
        self.wall = np.zeros((H, W), bool)
        self.windows = []        # (name, x, y, w, h): for the checks
        self.doors = []
        self.roofs = []          # (name, mask, ridge pts)
        self.focal = None

    # ------------------------------------------------------------ walls
    def clap(self, X0, Y0, X1, Y1, mat, board=8, peel=0, joints=.3):
        S, x, y, rng = self.S, self.x, self.y, self.rng
        wall = rect(x, y, X0, Y0, X1, Y1)
        by = ((y - Y0) % board).astype(int)
        st = np.where(by == 0, 4, np.where(by >= board - 2, 2, 3))
        st = np.where(by == board - 1, 1, st)
        S.put(wall, mat, st)
        for row in range(int((Y1 - Y0) // board)):
            yy = Y0 + row * board
            for k in range(2):
                if rng.rand() < joints:
                    jx = int(X0 + 20 + rng.rand() * (X1 - X0 - 40))
                    for d in range(1, board - 1):
                        S.px(jx, yy + d, mat, 1, lock=False)
                        S.px(jx - 1, yy + d, mat, 4 if d < board - 2 else 2, lock=False)
        # peeled paint: each patch a run of three to five boards whose paint has come away along the board edges, so its
        # top and bottom follow the seams and its ends are ragged but roughly in line (one flat area of grey wood, the
        # boards' own lips and seams running through it); the paint's broken edge lit along the top and left end
        for k in range(peel):
            n_ = 3 + rng.randint(3)
            r0 = int(rng.rand() * max(1, (Y1 - Y0) // board - n_))
            xa = X0 + 16 + rng.rand() * (X1 - X0 - 90)
            ln = 30 + rng.rand() * 40
            m = np.zeros(x.shape, bool)
            for i in range(n_):
                yy = Y0 + (r0 + i) * board
                taper = 1 - abs(i - (n_ - 1) / 2) / n_            # longest in the middle boards
                a_ = xa + rng.rand() * 5 + (1 - taper) * 8
                b_ = xa + ln * (.6 + .4 * taper) + rng.rand() * 5
                rag = (hash2(((y.astype(int) - yy) // 2), np.full_like(x.astype(int), k * 7 + i), 330) * 3).astype(int)
                m |= rect(x, y, a_ + rag, yy, b_ - rag, yy + board) & wall
            S.put(m, 'board', np.where(by == 0, 4, np.where(by >= board - 2, 2, 3)))
            S.st[m & (by == board - 1)] = 1
            lf = np.zeros_like(m); lf[:, 1:] = m[:, :-1]
            rt = np.zeros_like(m); rt[:, :-1] = m[:, 1:]
            dn = np.zeros_like(m); dn[:-1] = m[1:]
            S.put(wall & ~m & (rt | dn), mat, 4)            # the paint's edge left of and above the patch, catching the light
            S.put(wall & ~m & lf & ~rt, mat, 1)             # and its shadow at the patch's right end
        self.wall |= wall
        return wall

    def brick(self, X0, Y0, X1, Y1, mat='brick', bw=18, bh=8, seed=0):
        S, x, y = self.S, self.x, self.y
        wall = rect(x, y, X0, Y0, X1, Y1)
        row = ((y - Y0) // bh).astype(int)
        col = ((x - X0 + (row % 2) * (bw // 2)) // bw).astype(int)
        by = ((y - Y0) % bh).astype(int)
        bx = ((x - X0 + (row % 2) * (bw // 2)) % bw).astype(int)
        tone = hash2(col, row, 300 + seed)
        dist = np.minimum.reduce([x - X0, X1 - x, y - Y0, Y1 - y])
        busy = (dist < 26) | (vnoise(self.W, self.H, 40, 300 + seed, wrap=False) > .72)
        st = np.where(busy, np.where(tone > .86, 4, np.where(tone < .16, 2, 3)), np.where(tone > .97, 4, np.where(tone < .03, 2, 3)))
        st = np.where(by == 0, np.minimum(st + 1, 5), st)
        st = np.where(by == bh - 1, 1, np.where(bx == bw - 1, np.where(busy, 1, 2), st))
        S.put(wall, mat, st)
        # spalled bricks (the face gone, the darker core showing), and soot from the stove's flue
        sp = wall & busy & (hash2(col, row, 310 + seed) < .03) & (by > 0) & (by < bh - 1) & (bx < bw - 1)
        S.st[sp] = 1
        self.wall |= wall
        return wall

    def batten(self, X0, Y0, X1, Y1, mat='board', pitch=14, seed=0):
        S, x, y = self.S, self.x, self.y
        wall = rect(x, y, X0, Y0, X1, Y1)
        bx = ((x - X0) % pitch).astype(int)
        col = ((x - X0) // pitch).astype(int)
        tone = hash2(col, np.zeros_like(col), 320 + seed)
        st = np.where(tone > .8, 4, np.where(tone < .2, 2, 3))
        st = np.where(bx < 3, np.where(bx == 0, 4, 3), st)                      # the batten, lit on its left
        st = np.where(bx == 3, 1, st)
        st = np.where((y > Y1 - 14) & (bx > 3), np.maximum(st - 1, 1), st)       # damp at the foot
        S.put(wall, mat, st)
        self.wall |= wall
        return wall

    def corner(self, X0, X1, Y0, Y1, mat='trim'):
        S, x, y = self.S, self.x, self.y
        S.put(rect(x, y, X0, Y0, X1, Y1), mat, np.where(x < X0 + 2, 4, np.where(x >= X1 - 2, 2, 3)))

    def foundation(self, X0, X1, Y0, Y1, mat='stone', moss=True):
        S, x, y, rng = self.S, self.x, self.y, self.rng
        m_all = rect(x, y, X0, Y0, X1, Y1)
        S.put(m_all, mat, 1)
        rows = max(1, int((Y1 - Y0) // 11))
        hh = (Y1 - Y0) / rows
        for r in range(rows):
            ya, yb = Y0 + r * hh, Y0 + (r + 1) * hh
            xx = X0 + (r * 9) % 17
            while xx < X1:
                w = int(14 + rng.rand() * 18)
                xb = min(X1, xx + w)
                m = rect(x, y, xx + 1, ya + 1, xb - 1, yb - 1)
                tone = [2, 3, 3, 4][int(rng.rand() * 4)]
                st = np.full(x.shape, tone, np.int8)
                st[(y < ya + 2)] = min(5, tone + 1)
                st[(x >= xb - 3)] = max(1, tone - 1)
                st[(y >= yb - 2)] = max(1, tone - 1)
                S.put(m, mat, st)
                xx = xb
        if moss:
            for k in range(3 + rng.randint(3)):
                cx = X0 + 10 + rng.rand() * (X1 - X0 - 20)
                mm = ellipse(x, y, cx, Y1 - 3, 6 + rng.rand() * 10, 3 + rng.rand() * 2) & m_all
                S.put(mm, 'moss', np.where(y < Y1 - 4, 4, 3))

    def eave_shadow(self, eave_y, x0, x1, rows=8):
        """the eave's solid shadow on the wall below it: three rows in the wall's darkest step, then a step lighter"""
        S, x, y = self.S, self.x, self.y
        ey = eave_y(x) if callable(eave_y) else np.full(x.shape, float(eave_y))
        for k in range(rows):
            m = (np.abs(y - (ey + k + .5)) < .5) & self.wall & (x >= x0) & (x < x1)
            if k < 3:
                S.st[m] = 1
            elif k < 6:
                S.st[m] = np.minimum(S.st[m], 2)

    # ------------------------------------------------------------ roofs
    def sag_field(self, XL, XR, RY, EY, dip=4.0, end=0.0, end_side=1, tip=0.0):
        """how far each pixel of a roof drops: the ridge dips toward its middle where the timbers have given (most at the
        ridge, less at the eave), one end sags further, and the whole ridge tips a little"""
        x, y = self.x, self.y
        t = np.clip((x - XL) / max(1, XR - XL), 0, 1)
        taper = np.clip((EY - y) / max(1, EY - RY), 0, 1) * .75 + .25
        d = dip * np.sin(t * np.pi) * taper
        e = end * (np.clip((t - .7) / .3, 0, 1) if end_side > 0 else np.clip((.3 - t) / .3, 0, 1)) ** 1.5
        return d + e + tip * (t - .5)

    def shingles(self, plane, mat, EY, sag, base=3, course=10, seed=0, lit_block=None, joints_near=22, weather=.1):
        """courses parallel to the eave with a dark line under each, joints only near the plane's edges, quiet middles; the
        odd weathered shingle a step darker; one lit block at the upper left, its right edge stepping with the courses"""
        S, x, y = self.S, self.x, self.y
        rng = np.random.RandomState(seed)
        yy = y - sag
        c = ((EY - yy) % course)
        st = np.where(c >= course - 1, max(1, base - 2), base)
        S.put(plane, mat, st)
        if lit_block is not None:
            bx, by_ = lit_block
            crs = ((EY - yy) // course).astype(int)
            blk = plane & (c < course - 1) & (yy < by_) & (x < bx + 9 * (crs % 3))
            S.st[blk] = min(5, base + 1)
            S.st[blk & (yy < by_ - (by_ - yy[plane].min()) * .55) & (x < bx - 30)] = min(5, base + 2)   # its brightest corner
        dist_e = nd.distance_transform_edt(plane)
        near = dist_e < joints_near
        edge_band = dist_e < course * 1.6
        ys_, xs_ = np.nonzero(plane)
        if not len(xs_):
            return
        xa0, xa1 = xs_.min(), xs_.max()
        for k in range(0, int((EY - (ys_.min() - 10)) // course) + 2):
            yb = EY - k * course
            xx = xa0 + (k * 7) % 17
            while xx < xa1:
                w = 12 + int(rng.rand() * 12)
                xa, xx = xx, xx + w
                drk = rng.rand() < weather * 2.5
                if drk:              # weathered shingles only along the eave and the ridge, where the water and the wind work
                    m = plane & (x >= xa) & (x < xx) & (yy > yb - course + 1) & (yy <= yb - 1) & edge_band
                    S.st[m] = np.maximum(1, S.st[m] - 1)
                col_ = (np.abs(x - xx) < .5) & (yy > yb - course + 1) & (yy <= yb - 1) & plane & near
                S.st[col_] = np.maximum(1, S.st[col_] - 1)

    def ridge_pts(self, plane):
        """the roof's top edge, column by column (for the sag check)"""
        cols = np.nonzero(plane.any(0))[0]
        return [(int(c), int(np.argmax(plane[:, c]))) for c in cols]

    def moss_eave(self, front, EY, sag, xs_, rx=(8, 12), ry=(3, 4.5)):
        from nature2x import clump
        rng = self.rng
        for cx in xs_:
            r1 = rx[0] + rng.rand() * (rx[1] - rx[0])
            r2 = ry[0] + rng.rand() * (ry[1] - ry[0])
            cy = EY - r2 - 1 + sag[int(EY) - 2, int(cx)]
            clump(self.S, cx, cy, r1 * 1.5, r2 * 1.2, 'moss', bias=.1, seed=int(cx) + self.seed, leaf=(2.6, 2.0), gap=3.2, clip=front)

    def hole(self, front, pts, mat, battens=()):
        S, x, y = self.S, self.x, self.y
        h = poly(x, y, pts) & front
        S.put(h, mat, 0)
        for bty in battens:
            S.put(h & (np.abs(y - bty) < 1.5), 'wood', np.where(y < bty, 4, 2))
        rim = nd.binary_dilation(h, iterations=2) & ~h & front
        cy = np.mean([p[1] for p in pts])
        S.st[rim & (y < cy)] = 1
        S.st[rim & (y >= cy)] = 4

    # ------------------------------------------------------------ openings
    def win(self, name, X, Y, w, h, frame='trim', cols=2, rows=2, lit=False, focal=False, curtain=None, cmat='curtain',
            boards=(), crack=False, lamp=False, arch=False, stained=None, shutters=None, box=None, lace=False, sil=None,
            dim=1.0, sill=True, refl=None):
        """a window composed from parts: frame (lit top and left), glass with one reflected-sky block whose place is
        seeded, muntins (cols x rows panes), curtains (side, colour, tie-back), lace, a lamp on the sill inside, boards, a
        crack, shutters (one may hang), a flower box, an arched head or stained panes; lit at night or dark"""
        S, x, y, rng = self.S, self.x, self.y, self.rng
        night = self.night
        gl = rect(x, y, X, Y, X + w, Y + h)
        fr = rect(x, y, X - 5, Y - 5, X + w + 5, Y + h + 5)
        if arch:
            r = w / 2
            cx = X + w / 2
            gl = (gl & (y >= Y + r)) | (((x - cx) / r) ** 2 + ((y - (Y + r)) / r) ** 2 <= 1) & (y < Y + r) & (x >= X) & (x < X + w)
            fr = rect(x, y, X - 5, Y + r, X + w + 5, Y + h + 5) | ((((x - cx) / (r + 5)) ** 2 + ((y - (Y + r)) / (r + 5)) ** 2 <= 1) & (y < Y + r))
        S.put(fr & ~gl, frame, np.where((x < X - 2) | (y < Y - 2), 4, np.where((x >= X + w + 2) | (y >= Y + h + 2), 2, 3)))
        if stained is not None:
            # leaded panes of coloured glass: a diamond lattice, each pane its own colour from the window's set
            # a few big panes: a border in one colour, the field split in three or four tall panes, a roundel in the arch
            nwin = len(self.windows)
            rows_ = 3 + (nwin % 2)
            ph = h / rows_
            pr = ((y - Y) // ph).astype(int)
            pc = (x >= X + w / 2).astype(int)
            k = ((pr * 2 + pc + nwin) % len(stained))
            border = gl & ~nd.binary_erosion(gl, iterations=5)
            for i, m_ in enumerate(stained):
                pm = gl & ~border & (k == i)
                st_ = np.where(y < Y + h * .5, 5, 4) if lit else np.where(x < X + w / 2, 3, 2)
                S.put(pm, m_, st_)
            S.put(border, stained[(nwin + 1) % len(stained)], 4 if lit else 2)
            rx_, ry_ = X + w / 2, Y + w / 2
            rnd = ((x - rx_) ** 2 + (y - ry_) ** 2 <= (w * .22) ** 2) & gl
            S.put(rnd, stained[(nwin + 2) % len(stained)], 5 if lit else 3)
            inner = nd.binary_erosion(gl, iterations=5)
            lead = gl & ~rnd & (((((y - Y) % ph) < 1) & inner) | ((np.abs(x - (X + w / 2)) < 1) & inner) |
                                (inner & ~nd.binary_erosion(inner)))
            lead |= gl & (np.abs(np.hypot(x - rx_, y - ry_) - w * .22) < .8)
            S.put(lead, 'iron', 1)
        elif lit:
            top_, bot_ = (5, 4) if focal else ((4, 3) if dim >= .8 else ((3, 2) if dim >= .5 else (2, 1)))
            S.put(gl, 'lit', np.where(y < Y + h * .45, top_, bot_))
        else:
            st = np.full(x.shape, 2, np.int8)
            st[(y < Y + h * .45)] = 3
            ro = refl if refl is not None else .15 + rng.rand() * .25
            rf = gl & ((x - X) + (y - Y) * .9 < w * (ro + .3)) & ((x - X) + (y - Y) * .9 > w * ro)
            st[rf] = 4
            S.put(gl, 'glass', st)
        if lace:
            # lace as a few solid shapes: a pale panel over the upper glass, a scalloped hem, two or three small blocks of
            # its pattern a step darker (never a dither)
            hem = Y + h * .52
            sc_r = max(3.0, w / 8)
            scal = ((((x - X) % (2 * sc_r)) - sc_r) ** 2 + (y - hem) ** 2 <= sc_r ** 2) & (y >= hem)
            panel = gl & ((y < hem) | scal)
            S.put(panel, 'linen', 4 if not lit else 5)
            S.put(panel & (np.abs(y - hem) < 1) & ~scal, 'linen', 3 if not lit else 4)
            for j in range(2 + (w > 50)):
                bx_ = X + w * (.22 + .28 * j) + rng.rand() * 3
                by_ = Y + h * (.16 + .12 * (j % 2))
                S.put(gl & (np.abs(x - bx_) + np.abs(y - by_) * 1.3 < 3.2), 'linen', 3 if not lit else 4)
        if curtain:
            side, depth = curtain
            sides = ['L', 'R'] if side == 'B' else [side]
            for sd in sides:
                cm = gl & ((x < X + depth + 3 * np.clip((y - Y - h * .55) / (h * .45), 0, 1) * (-1)) if sd == 'L' else (x >= X + w - depth - 3 * np.clip((y - Y - h * .55) / (h * .45), 0, 1) * (-1)))
                fold = ((x.astype(int) - X) % 4 == 0)
                S.put(cm, cmat, np.where(fold, 1 if not lit else 2, 2 if not lit else 3))
                tie = cm & (np.abs(y - (Y + h * .55)) < 1.5)
                S.put(tie, 'paper', 3)
        if lamp:
            # an oil lamp on the inside sill: a round brass font, a glass chimney, its flame (by day only its shape)
            lx, ly = X + w * (.62 if lamp is True else lamp), Y + h - 2
            S.put(ellipse(x, y, lx, ly - 5, 6, 4.5) & gl, 'brass', np.where(x < lx - 1, 4 if not lit else 5, 2 if not lit else 3))
            S.put(rect(x, y, lx - 2, ly - 12, lx + 2, ly - 8) & gl, 'brass', 2 if not lit else 4)
            ch = (((x - lx) / 4) ** 2 + ((y - (ly - 18)) / 7) ** 2 <= 1) & gl
            S.put(ch, 'lit' if lit else 'glass', 5 if lit else 4)
            if lit:
                S.put(ellipse(x, y, lx, ly - 18, 1.6, 3) & gl, 'lit', 5)
        if sil is not None:
            # a shape seen against the lit glass (a figure, a cat, a hanging plant): drawn dark into the light
            S.put(sil & gl, 'lit' if lit else 'glass', 1 if lit else 1)
        # muntins
        mx = np.zeros(x.shape, bool)
        for i in range(1, cols):
            mx |= np.abs(x - (X + w * i / cols)) < 1.2
        for j in range(1, rows):
            mx |= np.abs(y - (Y + h * j / rows)) < 1.2
        if stained is None:
            S.put(gl & mx, frame, 3)
        if crack:
            pts = [(X + w * .7, Y + 2), (X + w * .6, Y + h * .3), (X + w * .75, Y + h * .45), (X + w * .62, Y + h * .7)]
            for i in range(len(pts) - 1):
                line(S, *pts[i], *pts[i + 1], 'lit' if lit else 'glass', 5)
        if sill:
            S.put(rect(x, y, X - 8, Y + h + 5, X + w + 8, Y + h + 9), frame, np.where(y < Y + h + 7, 4, 2))
            sh = rect(x, y, X - 7, Y + h + 9, X + w + 9, Y + h + 12) & self.wall
            S.st[sh] = 1
            for sx_, ln in [(X + 3 + rng.rand() * 4, 10 + rng.rand() * 12), (X + w - 6 - rng.rand() * 4, 14 + rng.rand() * 14)]:
                m = rect(x, y, int(sx_), Y + h + 12, int(sx_) + 2, Y + h + 12 + ln) & self.wall
                S.st[m] = np.maximum(1, S.st[m] - 1)
        if shutters:
            mat, hang = shutters
            for sd in (-1, 1):
                sx0 = X - 5 - 16 if sd < 0 else X + w + 5
                if hang == sd:     # this one has lost its lower hinge: it hangs from the top one, swung out and down
                    sm = poly(x, y, [(sx0 + 2, Y - 2), (sx0 + 17, Y + 2), (sx0 + 26, Y + h + 6), (sx0 + 10, Y + h + 4)])
                else:
                    sm = rect(x, y, sx0, Y - 4, sx0 + 16, Y + h + 4)
                lv = ((y.astype(int) - Y) % 6 < 2)
                S.put(sm, mat, np.where(lv, 2, np.where(x < sx0 + 3, 4, 3)))
        if box:
            # a flower box under the sill: late flowers going over, a few dead heads
            bm = rect(x, y, X - 6, Y + h + 9, X + w + 6, Y + h + 21)
            S.put(bm, 'wood', np.where(y < Y + h + 11, 4, np.where(x > X + w, 2, 3)))
            for k in range(int(w / 7)):
                fx = X - 3 + k * 7 + rng.rand() * 4
                fy = Y + h + 7 - rng.rand() * 6
                fm = box[k % len(box)]
                S.put(ellipse(x, y, fx, fy, 3.2, 2.6), fm, np.where(y < fy - .5, 4, 3))
                S.put(rect(x, y, fx - .5, fy + 2, fx + 1, Y + h + 10), 'moss', 3)
        for (bx0, by0, bx1, by1, bw) in boards:
            L = math.hypot(bx1 - bx0, by1 - by0)
            ux, uy = (bx1 - bx0) / L, (by1 - by0) / L
            sd = (x - bx0) * uy - (y - by0) * ux
            t = (x - bx0) * ux + (y - by0) * uy
            m = (np.abs(sd) <= bw / 2) & (t >= 0) & (t <= L)
            m &= ~((t > L - 6) & (sd > 0))
            S.put(m, 'wood', np.where(sd < -bw / 2 + 1.2, 4, np.where(sd > bw / 2 - 1.2, 1, 3)))
            for tn in (3.5, L - 9):
                S.px(int(bx0 + ux * tn), int(by0 + uy * tn), 'iron', 4)
        if lit:
            self.glow.append(('window', X + w / 2, Y + h / 2, w, h, (1.6 if focal else .8) * dim))
        if focal:
            self.focal = name
        self.windows.append((name, X - 8, Y - 6, w + 16, h + 22))

    def door(self, name, X, Y, w, h, mat='door', style='plank', frame='trim', glass=None, knob='copper', worn=True,
             lit_glass=False, panels=2, pitch=11, lit_step=2):
        S, x, y, rng = self.S, self.x, self.y, self.rng
        S.put(rect(x, y, X - 6, Y - 6, X + w + 6, Y + h), frame, np.where(x < X - 3, 4, np.where(x >= X + w + 3, 2, 3)))
        d = rect(x, y, X, Y, X + w, Y + h)
        if style == 'plank':
            pl = ((x - X) % pitch).astype(int)
            st = np.where(pl == 0, 1, np.where(pl == 1, 4, 3))
            st = np.where(x >= X + w - 6, np.maximum(1, st - 1), st)
            S.put(d, mat, st)
            for by_ in (Y + h * .22, Y + h * .72):                  # ledges across
                S.put(rect(x, y, X + 1, by_, X + w - 1, by_ + 5), mat, np.where(y < by_ + 1.5, 4, 2))
        else:   # panelled: stiles and rails, sunk panels lit on their lower right edge (the light falls in from the top left)
            S.put(d, mat, 3)
            S.put(d & (x >= X + w - 5), mat, 2)
            ph = (h - 18 - (panels - 1) * 8) / panels
            for j in range(panels):
                py0 = Y + 8 + j * (ph + 8)
                for (px0, px1) in ((X + 6, X + w / 2 - 3), (X + w / 2 + 3, X + w - 6)):
                    pm = rect(x, y, px0, py0, px1, py0 + ph)
                    S.put(pm, mat, 2)
                    S.put(pm & ((x < px0 + 2) | (y < py0 + 2)), mat, 1)
                    S.put(pm & ((x >= px1 - 2) | (y >= py0 + ph - 2)), mat, 4)
        if glass:
            gx0, gy0, gx1, gy1 = glass
            gm = rect(x, y, gx0, gy0, gx1, gy1)
            if self.night and lit_glass:
                S.put(gm, 'lit', lit_step)
                self.glow.append(('door', (gx0 + gx1) / 2, (gy0 + gy1) / 2, gx1 - gx0, gy1 - gy0, .25 * (lit_step - 1)))
            else:
                S.put(gm, 'glass', np.where(y < gy0 + (gy1 - gy0) * .45, 3, 2))
            S.put(gm & ((np.abs(x - (gx0 + gx1) / 2) < 1) | (np.abs(y - (gy0 + gy1) / 2) < 1)), mat, 1)
        if worn:
            wm = d & (y > Y + h - 9) & (x > X + 4) & (x < X + w - 12)
            S.put(wm, 'wood', np.where(y > Y + h - 3, 2, 3))
            S.put(d & (y >= Y + h - 2), 'wood', 1)
        kx, ky = int(X + w - 9), int(Y + h * .52)
        for (dx, dy, s_) in [(0, 0, 4), (1, 0, 5), (0, 1, 3), (1, 1, 2), (0, 2, 1), (1, 2, 1)]:
            S.px(kx + dx, ky + dy, knob, s_)
        self.doors.append((name, X - 6, Y - 6, w + 12, h + 6))
        return d

    # ------------------------------------------------------------ the cast shadow: down and to the right
    def cast_shadow(self, base_y, reach=.16, drop=14, a=105, foot_only_below=True, extra=None):
        """the building's silhouette, sheared away from the light (top left): each row moves right in proportion to its
        height above the foot, and the whole drops a little, so the shadow lies on the ground to the right of the walls
        and under the foundation; its colour is the scene's shadow plum, solid with a soft rim"""
        A = self.S.alpha()
        if extra is not None:
            A = A | extra
        H, W = A.shape
        sh = np.zeros((H, W), bool)
        for r in range(H):
            if not A[r].any():
                continue
            hgt = max(0, base_y - r)
            dx = int(round(hgt * reach))
            yy = r + drop
            if yy >= H:
                continue
            row = np.zeros(W, bool)
            if dx < W:
                row[dx:] = A[r, :W - dx]
            sh[yy] |= row
        sh &= (np.arange(H)[:, None] > base_y - (base_y * reach * 4))
        soft = nd.gaussian_filter(sh.astype(np.float32), 1.2)
        out = np.zeros((H, W, 4), np.uint8)
        out[..., :3] = (0x32, 0x21, 0x25)
        out[..., 3] = np.clip(soft * a, 0, 255).astype(np.uint8)
        self.S.under.append((out, 0, 0))
        self.shadow = soft

    def prop(self, mask):
        """remember a prop drawn over the building (a crate, a chair, a basket, a trap) so it gets its own outline"""
        if not hasattr(self, 'props'):
            self.props = []
        self.props.append(mask.copy())
        return mask

    def finish(self, melt_mats=None):
        S = self.S
        S.melt(3, mats=melt_mats or ['moss', 'wood', 'board'])
        for m in getattr(self, 'props', []):
            e = m & ~nd.binary_erosion(m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
            S.st[e & (S.mat >= 0)] = 0
        S.outline()
        return S


# ================================================================ 1. Grandpa's farmhouse
class Farmhouse(Hs.House):
    """today's cabin's identity kept (a hip roof, the dormer, the chimney on the right, yellow clapboard, the green door
    under its porch roof), in the story's state: Elias is a week dead. The right window faces the Acre, and the lamp
    stands in it; the left window's curtains are drawn; a black crepe bow on the door and his note under it (Kick the
    stove. E.); his chair on the porch, empty, a blanket folded on it; the gutter come away at one end; the stove cold by
    day (no smoke)"""

    def roof(self):
        S, x, y = self.S, self.x, self.y
        EY, RY = 214, 80
        EL, ER, RL, RR = 18, 454, 134, 362
        t = np.clip((x - RL) / (RR - RL), 0, 1)
        taper = np.clip((EY - y) / (EY - RY), 0, 1)
        sag = np.clip((x - 360) / 94, 0, 1) ** 1.6 * 5 + 7.5 * np.sin(t * np.pi) * (.3 + .7 * taper) + 1.5 * (t - .5)
        self._sag_field = sag
        yy = y - sag
        outline = poly(x, yy, [(EL, EY), (RL, RY), (RR, RY), (ER, EY), (ER, EY + 7), (EL, EY + 7)])
        front = poly(x, yy, [(EL, EY), (RL, RY), (RR, RY), (ER, EY)])
        lhip = poly(x, yy, [(EL, EY), (RL, RY), (EL + 92, EY)])
        rhip = poly(x, yy, [(RR, RY), (ER, EY), (ER - 86, EY)])
        fascia = outline & ~front
        st = np.full(x.shape, 3, np.int8)
        st[lhip] = 4
        st[rhip] = 2
        cy = ((EY - yy) % 10)
        st = np.where(front & (cy >= 9), np.maximum(1, st - 1), st)
        # one lit block at the upper left of the front plane, its right edge stepping with the courses
        course = ((EY - yy) // 10).astype(int)
        blk = front & ~lhip & ~rhip & (cy < 9) & (yy < 150) & (x < 196 + 7 * (course % 3))
        st[blk] = 4
        S.put(front, 'roof', st)
        nd_edge = nd.distance_transform_edt(front)
        near = nd_edge < 22
        rng = np.random.RandomState(11)
        for c in range(0, 14):
            yb = EY - c * 10
            xx = EL + (c * 7) % 17
            while xx < ER:
                w = 12 + int(rng.rand() * 12)
                x_a, xx = xx, xx + w
                dark = rng.rand() < .22
                if dark:            # weathered shingles only along the eave, the hips and the ridge; the middle stays quiet
                    m = front & (x >= x_a) & (x < xx) & (yy > yb - 9) & (yy <= yb - 1) & (nd_edge < 16)
                    S.st[m] = np.maximum(1, S.st[m] - 1)
                col_ = (np.abs(x - xx) < .5) & (yy > yb - 9) & (yy <= yb - 1) & front & near
                S.st[col_] = np.maximum(1, S.st[col_] - 1)
        for (ax_, ay_, bx_, by_, s_) in [(RL, RY, EL, EY, 5), (RR, RY, ER, EY, 1)]:
            n = int(max(abs(bx_ - ax_), abs(by_ - ay_)))
            for k in range(n):
                tt = k / n
                px_, py_ = ax_ + (bx_ - ax_) * tt, ay_ + (by_ - ay_) * tt
                for dx in (0, 1):
                    xi = int(round(px_)) + dx
                    yi = int(round(py_ + sag[int(round(py_)), min(self.W - 1, xi)]))
                    if 0 <= xi < self.W and 0 <= yi < self.H:
                        S.px(xi, yi, 'roof', s_ if dx == 0 else 3, lock=False)
        S.put(poly(x, yy, [(RL, RY - 3), (RR, RY - 3), (RR, RY + 1), (RL, RY + 1)]), 'roof', 4)
        S.put(poly(x, yy, [(RL, RY + 1), (RR, RY + 1), (RR, RY + 3), (RL, RY + 3)]) & front, 'roof', 2)
        S.put(fascia, 'wood', np.where((y - sag) >= EY + 5, 2, 1))
        for k in range(8):
            row = (np.round(EY + 7 + sag).astype(int) + k)
            m = (y == row) & self.wall
            if k < 3:
                S.st[m] = 1
            elif k < 6:
                S.st[m] = np.minimum(S.st[m], 2)
        self.front, self.rhip, self.sag = front, rhip, sag
        self.EY, self.RY, self.EL, self.ER, self.RL, self.RR = EY, RY, EL, ER, RL, RR

    def gutter(self):
        """the gutter along the eave, come away at its right end and hanging, a stain where the water falls"""
        S, x, y = self.S, self.x, self.y
        sag = self.sag
        for xi in range(24, 452):
            yb = int(round(self.EY + 7 + sag[self.EY, xi]))
            drop = 0 if xi < 380 else int((xi - 380) ** 1.5 / 22)
            for d in range(4):
                S.px(xi, yb + drop + d, 'tin', 4 if d == 0 else (3 if d < 3 else 1), lock=False)
        # the downpipe at the left corner, and the stain under the hanging end
        S.put(rect(x, y, 30, 222, 35, 346), 'tin', np.where(x < 32, 4, 2))
        st = rect(x, y, 410, 230, 418, 344) & self.wall
        S.st[st] = np.maximum(1, S.st[st] - 1)

    def lamp_window(self):
        """the right window, facing the Acre: its curtains tied right back so the light gets out; the lamp on the sill"""
        S, x, y = self.S, self.x, self.y
        X, Y, w, h = 328, 236, 46, 52
        n = self.night
        self.night = False
        self.window(X, Y, w, h)
        self.night = n
        gl = rect(x, y, X, Y, X + w, Y + h)
        lit = self.night
        if lit:                                   # the room behind lit by the lamp: warm glass, brightest round the flame
            S.put(gl, 'lit', np.where(y < Y + h * .5, 4, 3))
        # the curtains, tied back hard to the frame
        for sd in (-1, 1):
            cm = gl & ((x < X + 6) if sd < 0 else (x >= X + w - 6)) & (y < Y + h * .7)
            S.put(cm, 'curtain', np.where(((x.astype(int) - X) % 3) == 0, 1, 2 if not lit else 3))
        # the muntins again over the lit glass
        if lit:
            S.put(gl & ((np.abs(x - (X + w / 2)) < 1.5) | (np.abs(y - (Y + h / 2)) < 1.5)), 'trim', 2)
        # the lamp on the sill, a hurricane lamp: a foot, a short stem, the round brass font, its collar, then the glass
        # chimney (a bulb and a narrow neck). By day the glass is pale against the dark room; at night the lamp is a dark
        # shape against its own light, the chimney the brightest thing on the farm
        lx, ly = X + w * .5, Y + h - 1
        lamp = np.zeros(x.shape, bool)
        foot = ellipse(x, y, lx, ly - 1.5, 6, 1.8) & gl
        stem = rect(x, y, lx - 1.5, ly - 6, lx + 1.5, ly - 2) & gl
        font = ellipse(x, y, lx, ly - 10, 6.5, 4.2) & gl
        collar = rect(x, y, lx - 3, ly - 16, lx + 3, ly - 13) & gl
        bulb = ellipse(x, y, lx, ly - 23, 5, 7.5) & gl
        neck = rect(x, y, lx - 2, ly - 36, lx + 2, ly - 29) & gl
        if not lit:
            for (m_, st_) in ((foot, 3), (stem, 2), (font, None), (collar, 2)):
                S.put(m_, 'brass', np.where(x < lx - 1, 4, 2) if st_ is None else st_)
            S.put(bulb | neck, 'linen', np.where(x < lx - 1.5, 5, np.where(x > lx + 2, 2, 4)))
            S.put(ellipse(x, y, lx, ly - 21, 1.2, 2.5) & gl, 'wood', 2)                     # the wick, unlit
        else:
            for m_ in (foot, stem, font, collar):
                S.put(m_, 'brass', np.where(y < ly - 12, 3, 1))
            S.put(bulb | neck, 'lit', 5)
            S.put(ellipse(x, y, lx, ly - 22, 1.8, 3.5) & gl, 'lit', 5)
            self.glow.append(('window', X + w / 2, Y + h / 2, w, h, 2.2))
        for m_ in (foot | stem | font | collar, bulb | neck):
            if not hasattr(self, 'props'):
                self.props = []
            self.props.append(m_)
        self.focal_box = (X - 8, Y - 6, w + 16, h + 22)

    def door_bits(self):
        """the black crepe bow on the door, its tails; his note under it; the porch light dark (nobody to light it)"""
        S, x, y = self.S, self.x, self.y
        cx = 236
        bow = ellipse(x, y, cx - 7, 262, 6, 4) | ellipse(x, y, cx + 7, 262, 6, 4) | ellipse(x, y, cx, 262, 3, 3)
        S.put(bow, 'crepe', np.where(y < 261, 4, 2))
        for (a, b) in ((cx - 2, cx - 9), (cx + 2, cx + 8)):
            S.put(poly(x, y, [(a - 2, 264), (a + 2, 264), (b + 2, 286), (b - 2, 288)]), 'crepe', 2)
        nm = rect(x, y, cx - 9, 292, cx + 9, 312)
        S.put(nm, 'paper', np.where(x < cx - 7, 4, np.where(y > 309, 2, 3)))
        S.put(poly(x, y, [(cx + 5, 312), (cx + 9, 312), (cx + 9, 308)]), 'paper', 1)
        for (ly, l0, l1) in [(297, cx - 6, cx + 2), (300, cx - 6, cx + 5), (304, cx - 1, cx + 4)]:
            S.put(rect(x, y, l0, ly, l1, ly + 1) & (x.astype(int) % 3 != 0), 'paper', 1)
        S.px(cx, 294, 'iron', 4)

    def chair(self):
        """his rocking chair on the porch, left of the door, empty, seen as the house is: the seat a lit plane, the back's
        curved top rail on two turned posts with three thin spindles, arms, front legs on curved rockers; a blanket folded
        over the right arm"""
        S, x, y = self.S, self.x, self.y
        parts = []
        # the rockers: one shallow curved runner, lit along its top
        for k_ in range(2):
            rk = (np.abs(y - (336 - .008 * (x - 193) ** 2 - k_)) < 1) & (x > 172) & (x < 214)
            S.put(rk, 'wood', 4 if k_ else 2)
            parts.append(rk)
        for (a, b) in ((179, 177), (206, 208)):                                                 # front legs
            m = poly(x, y, [(a, 306), (a + 2, 306), (b + 2, 334), (b, 334)])
            S.put(m, 'wood', np.where(x < (a + b) / 2 + .5, 4, 2))
            parts.append(m)
        for px0 in (182, 202):                                                                  # the back posts, turned tops
            m = rect(x, y, px0, 264, px0 + 2, 298)
            S.put(m, 'wood', np.where(x < px0 + 1, 4, 2))
            S.put(ellipse(x, y, px0 + 1, 263, 1.8, 1.8), 'wood', 4)
            parts.append(m)
        top = (np.abs(y - (268 - 5 * np.sin(np.clip((x - 181) / 24, 0, 1) * np.pi))) < 1.8) & (x > 180) & (x < 206)
        S.put(top, 'wood', np.where(y < 268 - 5 * np.sin(np.clip((x - 181) / 24, 0, 1) * np.pi), 5, 3))
        parts.append(top)
        for sx_ in (187, 192, 197):                                                             # spindles
            m = rect(x, y, sx_, 270 - (3 if sx_ == 192 else 2), sx_ + 1, 297)
            S.put(m, 'wood', 3)
            parts.append(m)
        seat = poly(x, y, [(180, 297), (205, 297), (209, 305), (176, 305)])
        S.put(seat, 'wood', np.where(y < 299, 5, 4))
        S.put(rect(x, y, 176, 305, 210, 308), 'wood', 2)
        parts += [seat, rect(x, y, 176, 305, 210, 308)]
        for (a0, a1) in ((175, 184), (201, 211)):                                               # arms and their supports
            S.put(rect(x, y, a0, 283, a1, 286), 'wood', np.where(y < 284, 5, 3))
            S.put(rect(x, y, a0 + (1 if a0 < 190 else 7), 286, a0 + (3 if a0 < 190 else 9), 297), 'wood', 2)
            parts.append(rect(x, y, a0, 283, a1, 297))
        bl = poly(x, y, [(202, 280), (213, 281), (214, 306), (210, 312), (203, 309)])           # the blanket over the arm
        S.put(bl, 'curtain', np.where(((x.astype(int) - 202) % 4) == 0, 2, np.where(x < 205, 4, 3)))
        S.put(bl & (y > 308), 'curtain', 2)
        parts.append(bl)
        if not hasattr(self, 'props'):
            self.props = []
        self.props.append(np.any(parts, axis=0))

    def build(self):
        self.walls()
        self.foundation()
        self.roof()
        self.chimney()
        self.roof_damage()
        n = self.night
        self.night = False
        self.dormer()                           # upstairs is dark
        self.night = n
        # the left window: curtains drawn across (a house in mourning); a crack in one pane; at night the lamp's light
        # comes through the cloth, dim and warm
        n = self.night
        self.night = False
        self.window(98, 236, 46, 52, curtain=('L', 23), crack=True)
        S, x, y = self.S, self.x, self.y
        gl = rect(x, y, 98, 236, 144, 288)
        S.put(gl & (x >= 121), 'curtain', np.where(((x.astype(int) - 121) % 4) == 0, 1, 2))
        if n:
            S.put(gl & ~(np.abs(x - 121) < 1.5) & ~(np.abs(y - 262) < 1.5), 'curtain', np.where(((x.astype(int) - 98) % 4) == 0, 3, 4))
            self.glow.append(('window', 121, 262, 46, 52, .35))
        self.door_porch()                       # the porch lantern stays dark: nobody lights it now
        self.night = n
        self.lamp_window()
        self.door_bits()
        self.chair()
        self.gutter()
        self.ivy()
        if not self.night:
            self.glow = [g for g in self.glow if g[0] != 'smoke']
        S.under.append((soft_ellipse(self.W, self.H, self.AX + 14, 364, 230, 12, a=.45, hard=.8), 0, 0))
        S.melt(3, mats=['moss', 'paint', 'wood', 'roof'])
        for m in getattr(self, 'props', []):
            e = m & ~nd.binary_erosion(m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
            S.st[e & (S.mat >= 0)] = 0
        S.outline()
        self.glow_mask = self.wall.copy()
        k = Kit.__new__(Kit)
        k.S = S
        Kit.cast_shadow(k, 346, reach=.12, drop=10)
        self.shadow = k.shadow
        self.windows = [('farm_left', 90, 230, 62, 74), ('farm_lamp', 320, 230, 62, 74), ('farm_dormer', 211, 140, 50, 56)]
        self.doors = [('farm_door', 208, 244, 56, 96)]
        rp = [(c, int(np.argmax(self.front[:, c]))) for c in range(self.RL + 6, self.RR - 6)]
        self.roofs = [('farm_roof', self.front, rp)]
        self.focal = 'farm_lamp'
        return S


RAMPS['tin'] = RAMPS['tin']


def farmhouse(night=False):
    h = Farmhouse(night)
    S = h.build()
    return S, (h.W, h.H, h.AX, h.AY), h


# ================================================================ 1b. his shed, the door open on his workbench
def shed(night=False):
    """board and batten under a lean-to roof of tin sheets (one lifted, rust in streaks); the door stands open on his
    bench: the vise, a pegboard with each tool's shape painted on it, two tools still hanging and the rest gone to the
    town (Gideon's sharpening), a jar of nails; a chopping block outside with the axe in it, his saw on a horse"""
    W, H, AX, AY = 300, 280, 150, 262
    k = Kit(W, H, AX, AY, night, seed=41)
    S, x, y = k.S, k.x, k.y
    X0, X1, Y0, Y1 = 34, 266, 112, 250
    k.batten(X0, Y0, X1, Y1, mat=shifted_ramp('board', 41), pitch=15, seed=41)
    k.corner(X0, X0 + 8, Y0, Y1, 'board')
    k.corner(X1 - 8, X1, Y0, Y1, 'board')
    # the door opening (left of centre) and the dark inside, the bench seen through it
    DX0, DX1, DY0 = 70, 150, 140
    inside = rect(x, y, DX0, DY0, DX1, Y1)
    S.put(inside, 'wood', 0)
    S.put(rect(x, y, DX0, DY0, DX1, DY0 + 64), 'board', 1)                          # the back wall, deep in shade
    peg = rect(x, y, DX0 + 8, DY0 + 10, DX1 - 8, DY0 + 54)
    S.put(peg, 'wood', np.where(((x.astype(int) % 5 == 0) & (y.astype(int) % 5 == 0)), 1, 2))
    # the tools' painted outlines on the pegboard: a saw, a hammer, a square, pliers; the hammer and the square still hang
    for (pts, there) in [([(DX0 + 12, DY0 + 16), (DX0 + 40, DY0 + 16), (DX0 + 40, DY0 + 24), (DX0 + 12, DY0 + 28)], False),
                         ([(DX0 + 48, DY0 + 14), (DX0 + 52, DY0 + 14), (DX0 + 52, DY0 + 40), (DX0 + 48, DY0 + 40)], True),
                         ([(DX0 + 58, DY0 + 14), (DX0 + 70, DY0 + 14), (DX0 + 70, DY0 + 17), (DX0 + 61, DY0 + 17), (DX0 + 61, DY0 + 40), (DX0 + 58, DY0 + 40)], True),
                         ([(DX0 + 16, DY0 + 34), (DX0 + 22, DY0 + 34), (DX0 + 26, DY0 + 48), (DX0 + 20, DY0 + 48)], False)]:
        m = poly(x, y, pts)
        if there:
            S.put(m, 'iron', np.where(x < pts[0][0] + 2, 4, 2))
        else:
            S.put(m & ~nd.binary_erosion(m), 'paper', 2)           # only the painted outline: the tool is gone
    S.put(rect(x, y, DX0 + 47, DY0 + 12, DX0 + 53, DY0 + 18), 'wood', 4)        # the hammer's head is wood-handled: a lit handle top
    # the bench: a thick top lit along its front edge, a vise at its right end, a jar, shavings
    S.put(rect(x, y, DX0 + 2, DY0 + 62, DX1 - 2, DY0 + 70), 'wood', np.where(y < DY0 + 64, 5, 3))
    S.put(rect(x, y, DX0 + 2, DY0 + 70, DX1 - 2, DY0 + 74), 'wood', 1)
    S.put(rect(x, y, DX1 - 18, DY0 + 54, DX1 - 4, DY0 + 64), 'iron', np.where(x < DX1 - 15, 4, 2))
    S.put(ellipse(x, y, DX0 + 22, DY0 + 56, 5, 7), 'glass', np.where(x < DX0 + 21, 4, 2))
    S.put(ellipse(x, y, DX0 + 22, DY0 + 60, 4, 3), 'iron', 3)
    for (lx_, ly_) in ((DX0 + 10, Y1 - 12), (DX0 + 34, Y1 - 8), (DX0 + 50, Y1 - 6)):
        S.put(ellipse(x, y, lx_, ly_, 4, 2), 'wood', 4)                        # shavings on the floor
    # the door, swung open against the wall on the left: its edge and a strip of its face, the hinge straps
    S.put(rect(x, y, DX0 - 26, DY0 + 2, DX0 - 2, Y1 - 2), shifted_ramp('board', 42), np.where(x < DX0 - 22, 4, np.where(((x.astype(int)) % 8) == 0, 1, 3)))
    S.put(rect(x, y, DX0 - 26, DY0 + 18, DX0 - 2, DY0 + 22) | rect(x, y, DX0 - 26, Y1 - 30, DX0 - 2, Y1 - 26), 'iron', 2)
    S.put(rect(x, y, DX0 - 4, DY0, DX0, Y1), 'board', 4)                      # the jamb
    S.put(rect(x, y, DX1, DY0, DX1 + 4, Y1), 'board', 2)
    S.put(rect(x, y, DX0 - 4, DY0 - 5, DX1 + 4, DY0), 'board', np.where(y < DY0 - 3, 4, 2))
    k.doors.append(('shed_door', DX0 - 26, DY0 - 5, DX1 - DX0 + 30, Y1 - DY0 + 5))
    # a small window on the right, cobwebbed, one pane out
    k.win('shed_win', 192, 150, 40, 34, frame='board', cols=2, rows=2, refl=.4)
    S.put(rect(x, y, 213, 151, 232, 166), 'glass', 0)
    for (a, b, c_, d_) in [(193, 151, 203, 161), (193, 160, 211, 151)]:
        line(S, a, b, c_, d_, 'linen', 3)
    # the lean-to roof of tin sheets: corrugations (lit ridge, dark trough), overlapping sheets, rust streaks, one lifted
    EY, RY = 116, 40
    sag = k.sag_field(20, 280, RY, EY, dip=6.5, end=3.0, end_side=-1, tip=-2.0)
    yy = y - sag
    plane = poly(x, yy, [(16, EY), (24, RY), (276, RY - 8), (284, EY - 4)])
    cor = ((x.astype(int) - 16) % 8)
    st = np.where(cor < 2, 4, np.where(cor < 5, 3, 2))
    sheet = ((x.astype(int) - 16) // 64)
    st = np.where((x.astype(int) - 16) % 64 < 2, 1, st)
    S.put(plane, shifted_ramp('tin', 43), st)
    # rust where water sits and runs: a band along the eave; under some nails a short rust bead and then a thin stain run
    # down the trough, 1 px, the tin a step darker (not orange bars)
    ccol = ((x.astype(int) - 16) // 8)
    nail_rows = [RY + 18, RY + 46]
    rust = plane & (yy > EY - 8 - 5 * hash2(ccol, np.zeros_like(ccol), 46))
    S.put(rust, 'rust', np.where(cor < 2, 3, 2))
    for nr in nail_rows:
        for c_ in range(0, 34):
            if hash2(c_, nr, 48) < .55:
                continue
            tx_ = 16 + c_ * 8 + 4
            ln = 8 + 22 * hash2(c_, nr, 47) ** 2
            bead = plane & (np.abs(x - tx_) < 1) & (yy >= nr) & (yy < nr + 3)
            run = plane & (np.abs(x - tx_) < .6) & (yy >= nr + 3) & (yy < nr + ln)
            S.put(bead, 'rust', 2)
            S.st[run] = np.maximum(1, S.st[run] - 1)
    for nr in nail_rows:
        nails = plane & (np.abs(yy - nr) < 1) & ((x.astype(int) - 16) % 16 == 1)
        S.put(nails, 'iron', 1)
    lb = plane & (x > 196) & (x < 262) & (yy < RY + 22)
    S.st[lb] = np.minimum(5, S.st[lb] + 1)                                    # the lifted sheet catches the light
    lift = poly(x, y, [(196, RY - 6), (262, RY - 16), (264, RY - 10), (198, RY)])
    S.put(lift, 'tin', np.where(((x.astype(int) - 16) % 8) < 2, 5, 3))
    blk = plane & (yy < RY + 30) & (x < 90)
    S.st[blk] = np.minimum(5, S.st[blk] + 1)                                  # the lit block, upper left
    S.put(rect(x, yy, 14, EY, 286, EY + 6) & (x < 286), 'wood', np.where(yy >= EY + 4, 2, 1))
    k.eave_shadow(lambda xx: EY + 6 + sag[EY, np.clip(xx.astype(int), 0, W - 1)], 0, W)
    k.roofs.append(('shed_roof', plane, k.ridge_pts(plane)))
    k.foundation(30, 270, 248, 260, moss=True)
    k.cast_shadow(258, reach=.14, drop=8)
    k.finish(['moss', 'wood'])
    return S, (W, H, AX, AY), k


# ================================================================ 2. Coyle's General Store
def store(night=False):
    """Caitlyn's store, the town's front room: red brick below with two big display windows and a glass door, the Coyles'
    rooms above in sage clapboard, the stair climbing the front on the right to their door. The sign, hand-lettered and
    flaking; the awning faded and torn in one panel; the porch light on its gooseneck over the door; the corkboard by the
    door, job notices pinned over older posters gone yellow; crates of produce, the oil cans and a hand-chalked board (LAMP
    OIL, the town buys a lot of it); the bench. Upstairs: Caitlyn's window with lace, Everett's with his map taped to the
    glass, Tobias's with a paper moon. At night the store's lamps are the warmest thing on Main Street"""
    W, H, AX, AY = 728, 560, 364, 540
    k = Kit(W, H, AX, AY, night, seed=52)
    S, x, y, rng = k.S, k.x, k.y, k.rng
    X0, X1 = 40, 660
    UY0, GY0, GY1 = 176, 300, 520
    up = shifted_ramp('sage', 52)
    k.clap(X0, UY0, X1, GY0, up, board=8, peel=5, joints=.35)
    k.corner(X0, X0 + 8, UY0, GY0, 'trim')
    k.corner(X1 - 8, X1, UY0, GY0, 'trim')
    k.brick(X0, GY0, X1, GY1, mat=shifted_ramp('brick', 53), bw=20, bh=8, seed=53)
    # a belt course between the floors (the sign sits on it), lit on top
    S.put(rect(x, y, X0 - 4, GY0 - 4, X1 + 4, GY0 + 4), 'stone', np.where(y < GY0 - 2, 4, np.where(y >= GY0 + 2, 2, 3)))
    # the roof: side gabled, slate, its front plane over the upper floor; the ridge dips, the right end sags more
    EY, RY = UY0 + 4, 70
    sag = k.sag_field(20, 680, RY, EY, dip=9.0, end=4.0, end_side=1, tip=1.5)
    yy = y - sag
    plane = poly(x, yy, [(18, EY), (40, RY), (660, RY), (682, EY)])
    k.shingles(plane, shifted_ramp('slate', 54), EY, sag, base=3, course=10, seed=54, lit_block=(300, RY + 64), weather=.12)
    k.S.put(poly(x, yy, [(40, RY - 4), (660, RY - 4), (660, RY), (40, RY)]), 'slate', 4)          # the ridge cap
    for (ra, rb, s_) in [(14, 22, 4), (678, 686, 1)]:                                            # rake boards at the ends
        S.put(poly(x, yy, [(ra, EY + 6), (ra + 22, RY - 4), (rb + 22, RY - 4), (rb, EY + 6)]) & (x < 60) if ra < 100 else
              poly(x, yy, [(ra, EY + 6), (ra - 22, RY - 4), (rb - 22, RY - 4), (rb, EY + 6)]) & (x > 640), 'trim', s_)
    S.put(rect(x, yy, 14, EY, 686, EY + 6), 'wood', np.where(yy >= EY + 4, 2, 1))
    k.hole(plane, [(470, 112), (494, 108), (500, 122), (478, 128)], 'slate', battens=(116, 123))
    S.put(poly(x, y, [(300, RY - 2), (316, RY - 10), (320, RY - 6), (304, RY + 1)]), 'slate', 4)  # a slate lifted past the ridge
    k.moss_eave(plane, EY, sag, [60, 150, 236, 352, 420, 560, 640])
    k.eave_shadow(lambda xx: EY + 6 + sag[EY, np.clip(xx.astype(int), 0, W - 1)], X0, X1)
    k.roofs.append(('store_roof', plane, k.ridge_pts(plane)))
    # the chimney (the stove's), on the left
    cx0 = 120
    cm = rect(x, y, cx0, 38, cx0 + 34, 108 + sag[100, cx0])
    row = ((y - 38) // 6).astype(int)
    bx_ = ((x - cx0 + (row % 2) * 6) % 12).astype(int)
    S.put(cm, 'brick', np.where(((y - 38) % 6) == 5, 1, np.where(bx_ == 11, 1, np.where(x < cx0 + 4, 4, np.where(x > cx0 + 26, 2, 3)))))
    S.put(rect(x, y, cx0 - 4, 32, cx0 + 38, 38), 'stone', np.where(y < 34, 4, 3))
    k.glow.append(('smoke', cx0 + 17, 28))
    # upstairs: three windows, each its own
    lit_up = night
    k.win('store_up_caitlyn', 92, 208, 44, 56, frame='trim', cols=2, rows=3, lace=True, curtain=('B', 7), cmat=shifted_ramp('curtain', 61), refl=.2)
    everett = None
    k.win('store_up_everett', 256, 210, 44, 54, frame='trim', cols=2, rows=2, lit=lit_up, dim=.6, refl=.35, box=None)
    # Everett's map taped to the inside of his glass: a pale sheet with ink lines, one corner curled; a paper star beside it
    mp = rect(x, y, 262, 218, 288, 240)
    S.put(mp, 'paper', np.where(x < 264, 4, 3) if not lit_up else 5)
    for (a, b, c_, d_) in [(264, 236, 272, 226), (272, 226, 282, 230), (282, 230, 286, 222), (266, 222, 270, 238)]:
        line(S, a, b, c_, d_, 'paper', 1)
    S.put(poly(x, y, [(285, 240), (288, 240), (288, 237)]), 'paper', 2)
    star = poly(x, y, [(294, 246), (296, 251), (301, 251), (297, 254), (299, 259), (294, 256), (289, 259), (291, 254), (287, 251), (292, 251)])
    S.put(star, 'paper', 5 if lit_up else 4)
    k.win('store_up_tobias', 420, 210, 40, 52, frame='trim', cols=2, rows=2, curtain=('R', 10), cmat=shifted_ramp('curtain', 63), refl=.25)
    moon = ellipse(x, y, 432, 228, 7, 7) & ~ellipse(x, y, 436, 226, 6, 6)
    S.put(moon, 'paper', 4)
    # the upper door at the stair's head, and its little landing on brackets
    k.door('store_updoor', 600, 206, 40, 94, mat=shifted_ramp('door', 64), style='panel', panels=2, worn=False)
    # the sign on the belt course: a board, its paint flaking, the letters cream on oxblood
    sx0, sx1, sy0, sy1 = 110, 430, 306, 336
    S.put(rect(x, y, sx0, sy0, sx1, sy1), 'oxred', np.where(y < sy0 + 3, 4, np.where(y >= sy1 - 3, 2, 3)))
    S.put(rect(x, y, sx0 - 4, sy0 - 2, sx1 + 4, sy0 + 1) | rect(x, y, sx0 - 4, sy1 - 1, sx1 + 4, sy1 + 2), 'trim', np.where(y < sy0, 4, 2))
    # set word by word so the spaces hold, and the apostrophe drawn as a mark of its own
    words = ['COYLE', 'S', 'GENERAL', 'STORE']
    gaps = [7, 12, 12, 0]
    tw = sum(text_w(wd, 2) for wd in words) + sum(gaps)
    cx_ = (sx0 + sx1) // 2 - tw // 2
    letters = np.zeros((H, W), bool)
    for wd, gp in zip(words, gaps):
        letters |= text_mask(wd, W, H, cx_, sy0 + 5, size=2)
        if wd == 'COYLE':
            ax_ = cx_ + text_w(wd, 2) + 2
            letters |= rect(x, y, ax_, sy0 + 9, ax_ + 2, sy0 + 15)
        cx_ += text_w(wd, 2) + gp
    flake = hash2((x // 3).astype(int), (y // 3).astype(int), 66) < .1
    S.put(letters & ~flake, 'awnw', 5)
    S.put(letters & flake, 'awnw', 3)                                   # worn, not gone: the letters still read
    peel = rect(x, y, sx0, sy0, sx1, sy1) & (vnoise(W, H, 12, 67, wrap=False) > .74)
    S.put(peel & ~letters, 'wood', 3)
    # the awning over the windows and the door: faded stripes, a scalloped valance, the third panel torn and hanging
    ax0, ax1, ay0, ay1 = 56, 520, 344, 376
    stripe = (((x - ax0) // 22) % 2 == 0)
    aw = rect(x, y, ax0, ay0, ax1, ay1)
    dip = 3 * np.sin(np.clip((x - ax0) / (ax1 - ax0), 0, 1) * np.pi)
    aw = (x >= ax0) & (x < ax1) & (y >= ay0) & (y < ay1 + dip)
    S.put(aw & stripe, 'awnr', np.where(y < ay0 + 6, 4, np.where(y > ay1 - 4 + dip, 2, 3)))
    S.put(aw & ~stripe, 'awnw', np.where(y < ay0 + 6, 4, np.where(y > ay1 - 4 + dip, 2, 3)))
    sc_ = (y >= ay1 + dip) & (y < ay1 + dip + 7) & (x >= ax0) & (x < ax1) & ((((x - ax0) % 11) - 5.5) ** 2 / 30 + (y - ay1 - dip) / 7 < 1)
    S.put(sc_ & stripe, 'awnr', 2)
    S.put(sc_ & ~stripe, 'awnw', 2)
    tear = poly(x, y, [(ax0 + 66, ay0 + 10), (ax0 + 86, ay0 + 8), (ax0 + 84, ay1 + 26), (ax0 + 76, ay1 + 18), (ax0 + 70, ay1 + 30)])
    S.put(tear & ~aw, 'awnw', 2)
    S.put(aw & poly(x, y, [(ax0 + 66, ay0 + 10), (ax0 + 86, ay0 + 8), (ax0 + 88, ay1), (ax0 + 64, ay1)]), 'wood', 0)
    for bx in (ax0 + 4, ax1 - 10):                                                    # iron brackets
        line(S, bx, ay0 - 8, bx + 4, ay1, 'iron', 2, w=2)
    S.put(rect(x, y, ax0 - 2, ay0 - 4, ax1 + 2, ay0), 'iron', 2)
    # the shopfront below the awning: two display windows, the door, a kick-plate of boards under each window
    k.wall &= ~rect(x, y, 0, 0, W, ay1 + 8)
    k.wall |= rect(x, y, X0, ay1 + 8, X1, GY1) | rect(x, y, X0, UY0, X1, GY0)
    lit_sh = night
    dwx, dwy, dww, dwh = 64, 388, 144, 92
    k.win('store_display_left', dwx, dwy, dww, dwh, frame=shifted_ramp('wood', 70), cols=4, rows=1, lit=lit_sh, focal=lit_sh,
          refl=.18, sill=True)
    # what's in it: lamps for sale on a shelf, oil cans, a card in Caitlyn's hand (LAMP OIL)
    S.put(rect(x, y, dwx + 2, dwy + 56, dwx + dww - 2, dwy + 60), 'wood', 4 if not lit_sh else 2)
    for i, lx in enumerate((dwx + 16, dwx + 46, dwx + 98, dwx + 126)):
        S.put(ellipse(x, y, lx, dwy + 50, 7, 5), 'brass', np.where(x < lx - 1, 5, 3) if lit_sh else np.where(x < lx - 1, 4, 2))
        S.put(((((x - lx) / 4.5) ** 2 + ((y - (dwy + 36)) / 8) ** 2) <= 1), 'glass' if not lit_sh else 'lit', 4 if not lit_sh else 5)
    for i, cx_ in enumerate((dwx + 64, dwx + 80)):                                   # oil cans, square, with spouts
        S.put(rect(x, y, cx_ - 7, dwy + 64, cx_ + 7, dwy + 88), 'oxred' if i == 0 else 'sage', np.where(x < cx_ - 4, 4, 2))
        S.put(rect(x, y, cx_ + 3, dwy + 58, cx_ + 5, dwy + 64), 'iron', 3)
    cd = rect(x, y, dwx + 90, dwy + 64, dwx + 142, dwy + 89)
    S.put(cd, 'paper', np.where(x < dwx + 92, 5, 4))
    S.put(text_mask('LAMP OIL', W, H, dwx + 93, dwy + 64, 1) & cd, 'oxred', 2)
    S.put(text_mask('5c a pint', W, H, dwx + 92, dwy + 75, 1) & cd, 'iron', 1)
    if lit_sh:
        S.put(rect(x, y, dwx + 2, dwy + 60, dwx + dww - 2, dwy + dwh), 'lit', np.where(rect(x, y, dwx + 56, dwy + 62, dwx + 88, dwy + dwh), 2, 4)) if False else None
    # the right display: jars, a pyramid of cans, a pumpkin, a cracked pane taped in an X
    rwx, rwy, rww, rwh = 352, 388, 128, 92
    k.win('store_display_right', rwx, rwy, rww, rwh, frame=shifted_ramp('wood', 71), cols=3, rows=1, lit=False, refl=.3)
    for i in range(4):
        jx = rwx + 12 + i * 15
        S.put(rect(x, y, jx - 5, rwy + 44, jx + 5, rwy + 60), 'glass', np.where(x < jx - 3, 4, 3))
        S.put(rect(x, y, jx - 5, rwy + 52, jx + 5, rwy + 60), ['berry', 'apple', 'pumpkin', 'olive'][i], 3)
        S.put(rect(x, y, jx - 5, rwy + 41, jx + 5, rwy + 44), 'tin', 4)
    for r_, n_ in ((0, 4), (1, 3), (2, 2), (3, 1)):
        for j in range(n_):
            cx_ = rwx + 80 + j * 10 + r_ * 5
            cy_ = rwy + 82 - r_ * 10
            S.put(rect(x, y, cx_ - 4, cy_ - 9, cx_ + 4, cy_), 'tin', np.where(x < cx_ - 2, 4, 2))
            S.put(rect(x, y, cx_ - 4, cy_ - 7, cx_ + 4, cy_ - 3), 'oxred', 3)
    S.put(ellipse(x, y, rwx + 30, rwy + 80, 12, 9), 'pumpkin', np.where(x < rwx + 26, 4, 3))
    line(S, rwx + 92, rwy + 4, rwx + 124, rwy + 30, 'paper', 4, w=2)
    line(S, rwx + 92, rwy + 30, rwx + 124, rwy + 4, 'paper', 4, w=2)
    # the door: glass in its upper half, a card hung in it, worn at the foot; the porch light over it on a gooseneck
    DX, DY, DW, DH = 226, 404, 64, 116
    k.door('store_door', DX, DY, DW, DH, mat=shifted_ramp('door', 72), style='panel', panels=1, glass=(DX + 8, DY + 10, DX + DW - 8, DY + 58),
           lit_glass=True, lit_step=2)
    S.put(rect(x, y, DX + 18, DY + 30, DX + 47, DY + 43), 'paper', np.where(x < DX + 20, 5, 4))
    S.put(text_mask('OPEN', W, H, DX + 21, DY + 30, 1) & rect(x, y, DX + 18, DY + 30, DX + 47, DY + 43), 'oxred', 2)
    line(S, DX + 32, DY + 14, DX + 22, DY + 30, 'iron', 2)
    line(S, DX + 32, DY + 14, DX + 43, DY + 30, 'iron', 2)
    gx_, gy_ = DX + DW // 2, DY - 22
    line(S, gx_, ay0 - 2, gx_, gy_, 'iron', 2, w=2)
    S.put(poly(x, y, [(gx_ - 12, gy_ + 6), (gx_ + 12, gy_ + 6), (gx_ + 6, gy_ - 2), (gx_ - 6, gy_ - 2)]), 'iron', np.where(x < gx_ - 4, 4, 2))
    S.put(ellipse(x, y, gx_, gy_ + 8, 4, 3), 'lit' if night else 'glass', 3 if night else 4)
    if night:
        k.glow.append(('lamp', gx_, gy_ + 8, .45))
    # the corkboard by the door: cork in a frame, notices pinned over older posters (their yellowed edges show)
    cbx, cby = 300, 412
    S.put(rect(x, y, cbx, cby, cbx + 44, cby + 56), 'wood', np.where((x < cbx + 2) | (y < cby + 2), 4, 2))
    S.put(rect(x, y, cbx + 3, cby + 3, cbx + 41, cby + 53), 'peat', np.where(((x.astype(int) + y.astype(int)) % 3) == 0, 3, 4))
    for (a, b, c_, d_, s_) in [(cbx + 5, cby + 6, cbx + 21, cby + 26, 2), (cbx + 22, cby + 4, cbx + 39, cby + 22, 2),
                               (cbx + 8, cby + 28, cbx + 26, cby + 50, 2)]:
        S.put(rect(x, y, a, b, c_, d_), 'paper', s_)                                       # the old posters, yellowed
    for (a, b, c_, d_) in [(cbx + 7, cby + 9, cbx + 19, cby + 21), (cbx + 25, cby + 8, cbx + 37, cby + 18), (cbx + 12, cby + 32, cbx + 25, cby + 46),
                           (cbx + 28, cby + 28, cbx + 39, cby + 40)]:
        S.put(rect(x, y, a, b, c_, d_), 'paper', np.where(x < a + 2, 5, 4))                 # this week's jobs over them
        for ly in range(b + 3, d_ - 2, 3):
            S.put(rect(x, y, a + 2, ly, c_ - 2 - (ly * 3) % 5, ly + 1), 'iron', 2)
        S.px((a + c_) // 2, b + 1, 'oxred', 4)
    # the narrow back window under the stair, and the stair itself climbing the front to the Coyles' door
    k.win('store_stairwin', 560, 400, 28, 56, frame='trim', cols=1, rows=2, refl=.5)
    lx0, lx1, ly0 = 590, 700, 300                                                     # the landing
    S.put(rect(x, y, lx0, ly0, lx1, ly0 + 8), 'wood', np.where(y < ly0 + 2, 5, np.where(y >= ly0 + 6, 1, 3)))
    for px0 in (lx0 + 4, lx1 - 10):
        S.put(rect(x, y, px0, ly0 + 8, px0 + 6, GY1 if px0 > 680 else ly0 + 40), 'wood', np.where(x < px0 + 2, 4, 2))
    line(S, lx0 + 6, ly0 + 40, lx0 + 40, ly0 + 8, 'wood', 2, w=3)                      # the bracket under the landing
    steps = 14
    for i in range(steps):
        t0 = i / steps
        sy_ = int(GY1 - 2 - (GY1 - ly0 - 8) * t0)
        sx_ = int(712 - 50 * t0)
        S.put(rect(x, y, sx_ - 46, sy_ - 3, sx_, sy_), 'wood', np.where(y < sy_ - 2, 5, 3))       # tread, lit nose
        S.put(rect(x, y, sx_ - 46, sy_, sx_, sy_ + 12), 'wood', 1)                                # the dark riser below
    st_ = poly(x, y, [(712, GY1), (720, GY1), (670, ly0 + 8), (662, ly0 + 8)])                   # the outer stringer
    S.put(st_, 'wood', np.where(x > 716 - (GY1 - y) * .2, 2, 3))
    line(S, 722, GY1 - 50, 668, ly0 - 40, 'wood', 4, w=3)                                      # the handrail
    for i in range(0, steps, 2):
        t0 = i / steps
        bx = int(717 - 50 * t0)
        by_ = int(GY1 - 2 - (GY1 - ly0 - 8) * t0)
        S.put(rect(x, y, bx, by_ - 46, bx + 3, by_), 'wood', np.where(x == bx, 4, 2))
    S.put(rect(x, y, lx1 - 2, ly0 - 40, lx1 + 2, ly0), 'wood', 3)
    line(S, lx0 + 2, ly0 - 40, lx1, ly0 - 40, 'wood', 4, w=3)                                   # the landing's rail
    # the porch: a boardwalk the length of the front, its planks' ends, two steps down at the door
    S.put(rect(x, y, 24, GY1, 724, GY1 + 12), 'wood', np.where(y < GY1 + 2, 5, np.where(((x.astype(int) - 24) % 23) == 0, 1, 3)))
    S.put(rect(x, y, 24, GY1 + 12, 724, GY1 + 16), 'wood', 1)
    for i, (sx0_, sx1_, sy0_) in enumerate([(206, 310, GY1 + 16), (200, 316, GY1 + 24)]):
        S.put(rect(x, y, sx0_, sy0_, sx1_, sy0_ + 8), 'wood', np.where(y < sy0_ + 2, 4, np.where(y >= sy0_ + 6, 1, 2)))
    # on the porch: crates of pumpkins and apples by the left window, a barrel with brooms, the bench, the chalkboard
    for (cx_, mat_, n_) in ((50, 'pumpkin', 3), (92, 'apple', 5)):
        cr = rect(x, y, cx_ - 18, GY1 - 30, cx_ + 18, GY1)
        S.put(cr, 'wood', np.where(((y.astype(int) - GY1) % 8) == 0, 2, np.where(x < cx_ - 15, 4, 3)))
        k.prop(cr)
        for j in range(n_):
            fx = cx_ - 12 + j * (24 / max(1, n_ - 1)) + (rk_ := (hash2(j, cx_, 81) - .5) * 3)
            r_ = (8 if mat_ == 'pumpkin' else 5) * (.85 + .3 * hash2(j, cx_, 82))
            fy_ = GY1 - 31 - hash2(j, cx_, 83) * 3
            fm = ellipse(x, y, fx, fy_, r_, r_ * .8)
            S.put(fm, mat_, np.where(x < fx - 2, 4, np.where(y > fy_ + 2, 2, 3)))
            k.prop(fm)
    k.prop(rect(x, y, 512, GY1 - 36, 552, GY1))
    S.put(rect(x, y, 512, GY1 - 18, 552, GY1 - 14), 'wood', 4)                                  # the bench
    for lx_ in (516, 546):
        S.put(rect(x, y, lx_, GY1 - 14, lx_ + 3, GY1), 'wood', 2)
    S.put(rect(x, y, 512, GY1 - 36, 552, GY1 - 32), 'wood', 3)
    for lx_ in (514, 548):
        S.put(rect(x, y, lx_, GY1 - 36, lx_ + 2, GY1 - 18), 'wood', 2)
    cbx2 = 160                                                                                  # the chalkboard sign on the steps' left
    S.put(poly(x, y, [(cbx2, GY1 + 28), (cbx2 + 6, GY1 - 34), (cbx2 + 38, GY1 - 34), (cbx2 + 44, GY1 + 28)]) & ~poly(x, y, [(cbx2 + 5, GY1 + 24), (cbx2 + 10, GY1 - 30), (cbx2 + 34, GY1 - 30), (cbx2 + 39, GY1 + 24)]), 'wood', 3)
    S.put(poly(x, y, [(cbx2 + 5, GY1 + 22), (cbx2 + 10, GY1 - 30), (cbx2 + 34, GY1 - 30), (cbx2 + 39, GY1 + 22)]), 'slate', 1)
    k.prop(poly(x, y, [(cbx2, GY1 + 28), (cbx2 + 6, GY1 - 34), (cbx2 + 38, GY1 - 34), (cbx2 + 44, GY1 + 28)]))
    S.put(text_mask('OIL', W, H, cbx2 + 13, GY1 - 30, 1) | text_mask('SEED', W, H, cbx2 + 11, GY1 - 17, 1) | text_mask('TEA', W, H, cbx2 + 13, GY1 - 4, 1), 'linen', 4)
    k.foundation(36, 664, GY1 - 4, GY1, moss=False)
    k.cast_shadow(GY1 + 16, reach=.1, drop=10)
    k.finish(['moss', 'wood'])
    return S, (W, H, AX, AY), k


# ================================================================ 3. the church on Church Hill
def church(night=False):
    """the town's church, where the name is drawn: a whitewashed front gable gone grey where the wash has flaked, slate
    planes sagging along their rakes, the bell tower in front with its clock stopped at three, the bell dark in the belfry,
    the spire leaning, its cross askew. Tall windows of leaded glass (one pane out and boarded), the double doors of
    oxblood under an arch with their iron straps, three worn steps, the noticeboard (the Harvest Supper). At night one
    window is lit: Hale at work in the vestry"""
    W, H, AX, AY = 728, 840, 364, 822
    k = Kit(W, H, AX, AY, night, seed=73)
    S, x, y, rng = k.S, k.x, k.y, k.rng
    wash = shifted_ramp('whitew', 73)
    EY, GY = 600, 800
    # the roof planes either side of the gable, slate, courses running front to back (parallel to the eaves), sagging
    # in the middle of each rake
    for side in (-1, 1):
        ex = 364 + side * 344
        t = np.clip((x - ex) / (364 - ex), 0, 1)
        sag = 7.0 * np.sin(t * np.pi)
        yy = y - sag
        plane = poly(x, yy, [(ex, EY + 12), (364, 412), (364, 318), (ex, EY - 78)])
        mat = shifted_ramp('slate', 74 + side)
        # courses run along the eave line seen here, the front rake: rows parallel to it, stepping back up the plane, a
        # dark line under each; joints staggered along each row, only near the plane's edges; the middles quiet
        slope = (412 - (EY + 12)) / (364 - ex)
        back = (EY + 12 + (x - ex) * slope) - yy                    # how far up the plane from the front rake
        course = (back // 12).astype(int)
        cpos = back % 12
        base = 4 if side < 0 else 2
        st = np.where(cpos < 1.2, max(1, base - 2), base)
        dist_e = nd.distance_transform_edt(plane)
        along = np.abs(x - ex) + (course % 2) * 11
        joint = ((along % 22) < 1) & (dist_e < 26) & (cpos >= 1.2)
        st = np.where(joint, max(1, base - 1), st)
        if side < 0:
            blk = (x < 220) & (yy < EY - 24 - (x - 24) * .62)         # the lit block at the plane's upper left
            st = np.where(blk & (cpos >= 1.2), 5, st)
        weather = (hash2(course, (along // 22).astype(int), 75 + side) < .18) & (dist_e < 20) & (cpos >= 1.2)
        st = np.where(weather, np.maximum(1, st - 1), st)
        S.put(plane, mat, st)
        # the rake boards along the front edge, and the eave's edge
        rk = poly(x, yy, [(ex, EY + 12), (364, 412), (364, 420), (ex, EY + 20)])
        S.put(rk, 'trim', 4 if side < 0 else 2)
        k.roofs.append((f'church_roof_{"l" if side < 0 else "r"}', plane, k.ridge_pts(plane)))
        k.church_sag = sag
    # missing slates: dark gaps with battens on the right plane, a scatter on the left
    k.hole(np.ones((H, W), bool) & (S.mat >= 0), [(560, 470), (590, 462), (596, 486), (566, 494)], 'slate', battens=(474, 484))
    k.hole(np.ones((H, W), bool) & (S.mat >= 0), [(128, 506), (146, 498), (150, 512), (132, 518)], 'slate', battens=(508,))
    # the gable face and the front wall: whitewashed clapboard, the wash flaked to grey boards in patches
    gable = poly(x, y, [(64, EY + 4), (364, 424), (664, EY + 4)])
    by = ((y - 424) % 9).astype(int)
    S.put(gable, wash, np.where(by == 0, 4, np.where(by >= 7, 2, 3)))
    S.st[gable & (by == 8)] = 1
    k.wall |= gable
    k.clap(64, EY + 4, 664, GY, wash, board=9, peel=9, joints=.3)
    for (px0, py0, pw, ph) in [(150, 470, 60, 24), (520, 520, 70, 30)]:
        pm = gable & (vnoise(W, H, 10, int(px0), wrap=False) > .5) & rect(x, y, px0, py0, px0 + pw, py0 + ph)
        S.put(pm, 'board', np.where(by == 0, 4, np.where(by >= 7, 2, 3)))
    # the rakes' shadow on the gable
    for side in (-1, 1):
        ex = 364 + side * 300
        sh_ = gable & (np.abs((y - 424) - (np.abs(x - 364)) * (176 / 300)) < 7) & (y > 424 + np.abs(x - 364) * (176 / 300))
        S.st[sh_] = 1
    k.corner(64, 72, EY + 4, GY, 'trim')
    k.corner(656, 664, EY + 4, GY, 'trim')
    # tall leaded windows, two each side, each its own glass; one with a pane out and boarded
    stained_sets = [['sglass', 'sglassr', 'glass'], ['sglassg', 'sglass', 'glass'], ['sglassr', 'sglassg', 'glass'], ['sglass', 'sglassg', 'sglassr']]
    for i, (wx_, focal) in enumerate([(104, False), (196, False), (486, night), (578, False)]):
        k.win(f'church_win{i}', wx_, 636, 48, 104, frame='trim', arch=True, stained=stained_sets[i], lit=focal, focal=focal)
    k.win('church_gable', 336, 480, 0, 0, sill=False) if False else None
    S, x, y = k.S, k.x, k.y
    bx0 = 202
    line(S, bx0 - 6, 662, bx0 + 50, 702, 'wood', 3, w=6)                       # the board over the broken pane
    S.put(rect(x, y, bx0 + 8, 676, bx0 + 22, 690), 'sglass', 0)
    # the noticeboard right of the tower: the Supper's notice
    nbx, nby = 446, 660
    S.put(rect(x, y, nbx, nby, nbx + 30, nby + 40), 'wood', np.where((x < nbx + 2) | (y < nby + 2), 4, 2))
    S.put(rect(x, y, nbx + 3, nby + 3, nbx + 27, nby + 37), 'paper', np.where(x < nbx + 5, 5, 4))
    for ly in range(nby + 8, nby + 34, 4):
        S.put(rect(x, y, nbx + 6, ly, nbx + 24 - (ly * 7) % 6, ly + 1), 'iron', 2)
    S.put(rect(x, y, nbx + 6, nby + 5, nbx + 24, nby + 7), 'oxred', 3)
    # the bell tower: whitewashed boards, corner posts, a clock stopped at three, the belfry, the spire
    TX0, TX1 = 300, 428
    k.clap(TX0, 330, TX1, GY, shifted_ramp('whitew', 76), board=9, peel=3, joints=.25)
    k.corner(TX0, TX0 + 9, 330, GY, 'trim')
    k.corner(TX1 - 9, TX1, 330, GY, 'trim')
    S.put(rect(x, y, TX0 - 6, 556, TX1 + 6, 566), 'trim', np.where(y < 559, 4, 2))            # belt between the stages
    S.put(rect(x, y, TX0 - 4, 562, TX1 + 4, 568) & k.wall, 'trim', 1)
    # the clock: a pale face, numerals as ticks, the hands at three; a crack across the face
    ccx, ccy = 364, 480
    S.put(ellipse(x, y, ccx, ccy, 26, 26), 'trim', np.where(x + y < ccx + ccy - 10, 4, 2))
    S.put(ellipse(x, y, ccx, ccy, 21, 21), 'linen', np.where(x + y < ccx + ccy - 14, 5, 4))
    for h_ in range(12):
        a = h_ * math.pi / 6
        S.put(ellipse(x, y, ccx + math.sin(a) * 17, ccy - math.cos(a) * 17, 1.4, 1.4), 'iron', 1)
    line(S, ccx, ccy, ccx, ccy - 15, 'iron', 1, w=2)
    line(S, ccx, ccy, ccx + 11, ccy, 'iron', 1, w=2)
    line(S, ccx - 18, ccy - 8, ccx + 4, ccy + 18, 'iron', 2)
    # the belfry: two arched openings with louvres, the bell dark inside the left one, a rope down
    S.put(rect(x, y, TX0 - 8, 322, TX1 + 8, 332), 'trim', np.where(y < 325, 5, 2))
    for (ox0, ox1) in ((TX0 + 16, TX0 + 56), (TX1 - 56, TX1 - 16)):
        r_ = (ox1 - ox0) / 2
        opn = (rect(x, y, ox0, 360, ox1, 420)) | ((((x - (ox0 + r_)) / r_) ** 2 + ((y - 360) / r_) ** 2 <= 1) & (y < 360))
        S.put(opn, 'slate', 0)
        S.put(nd.binary_dilation(opn, iterations=3) & ~opn, 'trim', np.where(x < ox0 + r_, 4, 2))
        for ly in range(358, 420, 9):
            lm = opn & (y >= ly) & (y < ly + 4) & (x > ox0 + (6 if ox0 < 364 else 0))
            S.put(lm, 'wood', np.where(y < ly + 1.5, 3, 1))
    bcx = TX0 + 36
    bell = poly(x, y, [(bcx - 8, 352), (bcx + 8, 352), (bcx + 12, 372), (bcx + 16, 382), (bcx - 16, 382), (bcx - 12, 372)])
    S.put(bell, 'brass', np.where(x < bcx - 4, 3, 1))
    S.put(rect(x, y, bcx - 16, 380, bcx + 16, 383), 'brass', 4)
    line(S, bcx + 6, 384, bcx + 2, 420, 'rope', 2)
    S.put(rect(x, y, TX0 - 4, 420, TX1 + 4, 428), 'trim', np.where(y < 422, 4, 2))
    # the spire: slate, octagonal (a lit left face, a mid face, a dark right face), leaning a little east; a cross askew
    lean = 20
    for (a0, a1, st_) in ((-64, -22, 4), (-22, 22, 3), (22, 64, 1)):
        sp = poly(x, y, [(364 + a0, 324), (364 + a1, 324), (364 + lean + a1 * .05, 70), (364 + lean + a0 * .05, 70)])
        sp &= poly(x, y, [(300, 324), (364 + lean, 64), (428, 324)])
        cr = (((324 - y) % 14) < 1.2)
        S.put(sp, shifted_ramp('slate', 77), np.where(cr, max(1, st_ - 1), st_))
    S.put(poly(x, y, [(292, 326), (436, 326), (432, 318), (296, 318)]), 'trim', 3)
    for (a, b) in [(364 + lean, 70), (364 + lean + 2, 30)]:
        pass
    line(S, 364 + lean, 66, 364 + lean + 9, 30, 'iron', 2, w=3)
    line(S, 364 + lean - 10, 48, 364 + lean + 17, 38, 'iron', 2, w=3)
    S.put(poly(x, y, [(380, 214), (392, 208), (394, 214), (382, 220)]), 'slate', 0)           # a slate gone from the spire
    # the doors in the tower's foot: an arch of stone, two oxblood leaves with iron straps
    DX0, DX1, DY0 = 328, 400, 690
    arch_o = (rect(x, y, DX0 - 10, DY0 + 20, DX1 + 10, GY)) | ((((x - 364) / 46) ** 2 + ((y - (DY0 + 20)) / 46) ** 2 <= 1) & (y < DY0 + 20))
    S.put(arch_o, 'stone', np.where(x < 340, 4, 3))
    vs = ((np.arctan2(y - (DY0 + 20), x - 364) * 6 / math.pi) % 1) < .12
    S.put(arch_o & vs & (y < DY0 + 20), 'stone', 1)
    leaf = (rect(x, y, DX0, DY0 + 20, DX1, GY)) | ((((x - 364) / 36) ** 2 + ((y - (DY0 + 20)) / 36) ** 2 <= 1) & (y < DY0 + 20))
    pl = ((x - DX0) % 9).astype(int)
    S.put(leaf, shifted_ramp('oxred', 78), np.where(pl == 0, 1, np.where(pl == 1, 4, np.where(x > 392, 2, 3))))
    S.put(leaf & (np.abs(x - 364) < 1.5), 'oxred', 0)
    for sy_ in (DY0 + 30, GY - 24):
        S.put(rect(x, y, DX0 + 2, sy_, DX1 - 2, sy_ + 4) & leaf, 'iron', np.where(y < sy_ + 1, 3, 1))
    for rx_ in (358, 370):
        S.put(ellipse(x, y, rx_, DY0 + 70, 3, 3), 'iron', 4)
    k.doors.append(('church_door', DX0 - 10, DY0 - 26, DX1 - DX0 + 20, GY - DY0 + 26))
    # the stone foundation and the steps, the middle of each worn into a dip
    k.foundation(56, 672, GY, GY + 14, moss=True)
    for i, (sx0_, sx1_, sy0_) in enumerate([(318, 410, GY), (306, 422, GY + 8), (296, 432, GY + 16)]):
        stp = rect(x, y, sx0_, sy0_, sx1_, sy0_ + 8)
        dipm = stp & (np.abs(x - 364) < 22) & (y < sy0_ + 3)
        S.put(stp, 'stone', np.where(y < sy0_ + 2, 5, np.where(y >= sy0_ + 6, 1, 3)))
        S.put(dipm, 'stone', 3)
    k.wall &= ~rect(x, y, 0, 0, W, 330)
    k.eave_shadow(lambda xx: 332 + 0 * xx, TX0, TX1)
    k.cast_shadow(GY + 14, reach=.08, drop=12)
    k.finish(['moss', 'wood'])
    return S, (W, H, AX, AY), k


# ================================================================ 4. Agnes's house: one ordinary town house, kept
def townhouse(night=False):
    """Agnes's house on Main Street: two storeys of dusty blue clapboard, kept as well as an old woman can keep it. A cross
    gable with fish-scale shingles, white trim, green shutters (one hangs from a hinge), lace in every window, geraniums in
    the boxes. Her porch runs the width of the house; the porch light is lit every dusk (she teaches you the keeping), her
    swing hangs at the end, and the kindling basket by the door is empty (Grandpa owed her kindling before frost). Her lamp
    stands in the parlour window; her cat sits in the gable window"""
    W, H, AX, AY = 472, 470, 236, 452
    k = Kit(W, H, AX, AY, night, seed=91)
    S, x, y, rng = k.S, k.x, k.y, k.rng
    X0, X1, UY0, GY0, GY1 = 40, 432, 196, 304, 432
    blue = shifted_ramp('dblue', 91)
    k.clap(X0, UY0, X1, GY1, blue, board=8, peel=2, joints=.3)
    k.corner(X0, X0 + 8, UY0, GY1, 'trim')
    k.corner(X1 - 8, X1, UY0, GY1, 'trim')
    # the main roof (side gable), dark slate; the ridge dips in the middle
    EY, RY = UY0 + 2, 84
    sag = k.sag_field(20, 452, RY, EY, dip=7.0, end=2.0, end_side=-1, tip=-1.0)
    yy = y - sag
    plane = poly(x, yy, [(18, EY), (40, RY), (432, RY), (454, EY)])
    k.shingles(plane, shifted_ramp('slate', 92), EY, sag, base=3, course=10, seed=92, lit_block=(186, RY + 58), weather=.08)
    S.put(poly(x, yy, [(40, RY - 4), (432, RY - 4), (432, RY), (40, RY)]), 'slate', 4)
    S.put(rect(x, yy, 14, EY, 458, EY + 6), 'wood', np.where(yy >= EY + 4, 2, 1))
    # the chimney at the left end
    cx0 = 74
    S.put(rect(x, y, cx0, 44, cx0 + 30, 104 + sag[100, cx0]), 'brick', np.where(((y.astype(int) - 44) % 6) == 5, 1, np.where(x < cx0 + 4, 4, np.where(x > cx0 + 23, 2, 3))))
    S.put(rect(x, y, cx0 - 4, 38, cx0 + 34, 44), 'stone', np.where(y < 40, 4, 3))
    k.glow.append(('smoke', cx0 + 15, 34))
    # the cross gable over the right bay: its own roof planes (lit left, dark right), fish-scale shingles in its face
    gx0, gx1, gap_ = 248, 438, 92
    gm = (gx0 + gx1) / 2
    lft = poly(x, y, [(gx0 - 10, EY + 6), (gm, gap_), (gm, gap_ + 10), (gx0, EY + 6)])
    rgt = poly(x, y, [(gm, gap_), (gx1 + 10, EY + 6), (gx1, EY + 6), (gm, gap_ + 10)])
    face = poly(x, y, [(gx0 + 4, EY + 6), (gm, gap_ + 12), (gx1 - 4, EY + 6)])
    row = ((y - gap_) // 7).astype(int)
    sc = ((((x - gm + (row % 2) * 5) % 10) - 5) ** 2 / 25 + ((y - gap_) % 7) / 7)
    S.put(face, shifted_ramp('dblue', 93), np.where(sc > 1.0, 1, np.where(((y - gap_) % 7) < 2, 4, 3)))
    S.put(lft, 'slate', np.where(((x + y) % 11) < 1, 3, 4))
    S.put(rgt, 'slate', np.where(((x - y) % 11) < 1, 1, 2))
    S.put(poly(x, y, [(gx0 - 10, EY + 6), (gm, gap_), (gm, gap_ + 4), (gx0 - 6, EY + 6)]), 'trim', 4)
    S.put(poly(x, y, [(gm, gap_), (gx1 + 10, EY + 6), (gx1 + 6, EY + 6), (gm, gap_ + 4)]), 'trim', 2)
    k.wall |= face
    k.roofs.append(('agnes_roof', plane | lft | rgt, k.ridge_pts(plane)))
    k.moss_eave(plane & (x < gx0 - 10), EY, sag, [44, 120, 200])
    k.eave_shadow(lambda xx: EY + 6 + sag[EY, np.clip(xx.astype(int), 0, W - 1)], X0, gx0)
    # upstairs: her bedroom window with shutters (the right one hangs), and the gable window with the cat on its sill
    k.win('agnes_up', 96, 222, 44, 56, frame='trim', cols=2, rows=3, lace=True, shutters=(shifted_ramp('sage', 94), 1), refl=.3)
    k.win('agnes_gable', 320, 130, 46, 44, frame='trim', cols=2, rows=2, lace=False, curtain=('B', 6), cmat=shifted_ramp('curtain', 95), refl=.45)
    # her cat on the inside sill: a ginger cat sitting in profile, facing the street, its tail round its paws
    haunch = ellipse(x, y, 349, 164, 8, 8)
    chest = ellipse(x, y, 341, 162, 5.5, 8)
    head = ellipse(x, y, 337, 150, 5.5, 5)
    ears = poly(x, y, [(332, 147), (333, 140), (336, 146)]) | poly(x, y, [(338, 145), (340, 140), (342, 147)])
    tail = (np.abs(np.hypot(x - 346, y - 169) - 9) < 1.4) & (y > 169) & (x < 356)
    cat = (haunch | chest | head | ears | tail) & rect(x, y, 320, 130, 366, 174)
    stripes = ((x.astype(int) + (y.astype(int) // 2)) % 5 == 0) & haunch & (y < 165)
    S.put(cat, 'pumpkin', np.where((x - 337) + (y - 146) * 1.2 < 6, 4, np.where((x > 350) | (y > 168), 2, 3)))
    S.put(stripes, 'pumpkin', 2)
    S.put(ellipse(x, y, 333, 152, 2.5, 1.8) & head, 'pumpkin', 5)                              # the muzzle
    S.px(335, 149, 'olive', 5)
    k.prop(cat)
    # the porch: a hipped roof on turned posts the width of the house, its ceiling's shadow on the wall
    PY0, PY1 = 300, 318
    psag = 3 * np.sin(np.clip((x - 30) / 412, 0, 1) * np.pi)
    pr = (x >= 26) & (x < 446) & (y - psag >= PY0) & (y - psag < PY1)
    S.put(pr, 'slate', np.where(((y - psag - PY0) % 5) >= 4, 1, np.where(x < 120, 4, 3)))
    S.put((x >= 24) & (x < 448) & (y - psag >= PY1) & (y - psag < PY1 + 5), 'trim', np.where(y - psag < PY1 + 2, 4, 2))
    k.eave_shadow(lambda xx: PY1 + 5 + 3 * np.sin(np.clip((xx - 30) / 412, 0, 1) * np.pi), X0, X1, rows=10)
    # ground floor: the parlour window with her lamp (the focal at night), the door with its glass, the right window
    k.win('agnes_parlour', 74, 346, 64, 58, frame='trim', cols=2, rows=2, lace=True, lamp=.3, lit=night, focal=night,
          box=['apple', 'apple', 'paper'], refl=.2)
    k.door('agnes_door', 206, 334, 48, 98, mat=shifted_ramp('oxred', 96), style='panel', panels=2, glass=(214, 342, 246, 368), lit_glass=night)
    k.win('agnes_right', 300, 350, 52, 54, frame='trim', cols=2, rows=2, lace=True, curtain=('L', 8), cmat=shifted_ramp('curtain', 97),
          lit=night, dim=.45, box=['apple', 'pumpkin', 'paper'], refl=.35)
    # the porch light by the door: a glass lantern on a bracket, lit at dusk
    plx, ply = 270, 350
    S.put(rect(x, y, plx - 1, ply - 10, plx + 1, ply - 4), 'iron', 2)
    S.put(rect(x, y, plx - 6, ply - 4, plx + 6, ply - 1), 'iron', 3)
    S.put(rect(x, y, plx - 5, ply - 1, plx + 5, ply + 13), 'lit' if night else 'glass', 3 if night else np.where(x < plx - 2, 4, 3))
    S.put(rect(x, y, plx - 6, ply + 13, plx + 6, ply + 16), 'iron', 2)
    if night:
        k.glow.append(('lamp', plx, ply + 6, .4))
    # posts, the rail and its balusters (all there: she keeps it), the deck and the steps
    for px0 in (30, 148, 300, 434):
        S.put(rect(x, y, px0, PY1 + 5, px0 + 8, GY1 + 4), 'trim', np.where(x < px0 + 2, 4, np.where(x >= px0 + 6, 2, 3)))
        for ty_ in (PY1 + 12, GY1 - 30):
            S.put(rect(x, y, px0 - 1, ty_, px0 + 9, ty_ + 3), 'trim', 4)            # turned rings
    for (ra, rb) in [(38, 148), (156, 198), (262, 300), (308, 352)]:
        S.put(rect(x, y, ra, GY1 - 34, rb, GY1 - 30), 'trim', np.where(y < GY1 - 33, 5, 3))
        for bx in range(ra + 5, rb - 3, 9):
            S.put(rect(x, y, bx, GY1 - 30, bx + 3, GY1), 'trim', np.where(x == bx, 4, np.where(x == bx + 2, 2, 3)))
    S.put(rect(x, y, 24, GY1, 448, GY1 + 8), 'wood', np.where(y < GY1 + 2, 4, np.where(((x.astype(int) - 24) % 19) == 0, 1, 3)))
    # her swing at the right end, on two chains from the porch ceiling
    # (the rail stops short of it, so it hangs clear: a slatted seat and back with arms, four chains up to the porch
    # ceiling, at rest a little askew, the deck showing under it)
    swx0, swx1, swy = 358, 426, GY1 - 24
    tilt = lambda xx: (xx - swx0) / (swx1 - swx0) * 3
    sw = np.zeros(x.shape, bool)
    seat = (x >= swx0) & (x < swx1) & (y >= swy + tilt(x)) & (y < swy + 6 + tilt(x))
    S.put(seat, 'wood', np.where(y < swy + 2 + tilt(x), 5, np.where(y >= swy + 5 + tilt(x), 2, 4)))
    back = (x >= swx0 + 2) & (x < swx1 - 2) & (y >= swy - 26 + tilt(x)) & (y < swy + tilt(x))
    slat = ((x.astype(int) - swx0) % 7) < 4
    S.put(back & slat, 'wood', np.where(x < swx0 + 6, 4, 3))
    S.put((x >= swx0) & (x < swx1) & (np.abs(y - (swy - 27 + tilt(x))) < 2), 'wood', 4)           # the top rail
    for ax_ in (swx0, swx1 - 4):                                                                  # arms
        S.put(rect(x, y, ax_, swy - 12 + tilt(ax_), ax_ + 4, swy + tilt(ax_)), 'wood', 3)
        S.put(rect(x, y, ax_ - 1, swy - 14 + tilt(ax_), ax_ + 5, swy - 11 + tilt(ax_)), 'wood', 5)
    sw |= seat | back | rect(x, y, swx0 - 1, swy - 29, swx1 + 1, swy + 9)
    for (cxs, cyb) in ((swx0 + 1, swy - 12), (swx1 - 2, swy - 12 + 3), (swx0 + 2, swy - 27), (swx1 - 3, swy - 24)):
        for cy_ in range(PY1 + 6, int(cyb), 3):
            S.px(int(cxs + (cy_ - PY1) * .0), cy_, 'iron', 3 if cy_ % 6 else 1)
    k.prop(seat | back)
    # the empty kindling basket by the door, and her broom
    bask = ellipse(x, y, 180, GY1 - 8, 13, 8) & (y > GY1 - 14)
    S.put(bask, 'straw', np.where(((y.astype(int) - GY1) % 4) == 0, 2, np.where(x < 174, 4, 3)))
    S.put(ellipse(x, y, 180, GY1 - 14, 13, 3.5), 'straw', 1)
    S.put(ellipse(x, y, 180, GY1 - 14, 13, 3.5) & ~ellipse(x, y, 180, GY1 - 14, 11, 2.2), 'straw', 4)   # its rim, empty inside
    k.prop(bask | ellipse(x, y, 180, GY1 - 14, 13, 3.5))
    line(S, 196, GY1 - 70, 190, GY1 - 12, 'wood', 3, w=2)
    brm = poly(x, y, [(184, GY1 - 13), (196, GY1 - 13), (202, GY1), (180, GY1)])
    S.put(brm, 'straw', np.where(x < 188, 4, 3))
    k.prop(brm)
    k.foundation(36, 436, GY1 + 4, GY1 + 18, mat='brick', moss=True)
    for i, (sx0_, sx1_, sy0_) in enumerate([(196, 264, GY1 + 6), (190, 270, GY1 + 14)]):
        S.put(rect(x, y, sx0_, sy0_, sx1_, sy0_ + 8), 'wood', np.where(y < sy0_ + 2, 4, np.where(y >= sy0_ + 6, 1, 2)))
    k.cast_shadow(GY1 + 18, reach=.1, drop=10)
    k.finish(['moss', 'wood'])
    return S, (W, H, AX, AY), k


# ================================================================ 5. the Fen cutter's hut on its stilts (the district building)
def stilt_hut(night=False):
    """the peat cutter's hut out on the Fen, in the same 3/4 view as the town: a deck of planks seen from above (lit on
    top, deep enough for the hut to stand on its back half), carried on the hut's own crooked poles, braced, one leaning,
    slime and wet dark at the waterline. Mismatched grey boards patched with tarpaper and a tin sheet under a steep front
    gable of tarpaper, gone soft in the middle; a stovepipe with its rain cap. On the deck: turves of peat stacked to dry,
    eel traps of dark wicker hung from the eave, a net on a pole, the lantern at the corner, a reed charm on the door. A
    ladder down to the water at the right. Its one window, lit at night, is the brightest thing on the Fen"""
    W, H, AX, AY = 380, 460, 190, 442
    k = Kit(W, H, AX, AY, night, seed=111)
    S, x, y, rng = k.S, k.x, k.y, k.rng
    DX0, DX1, DT, DF = 26, 354, 300, 346          # the deck: left, right, its back edge (top surface), its front edge
    # the poles under the deck: the back row first (in the deck's shadow, standing in the water further back), then the
    # front row, each a crooked pole of two bends, 5 px thick, lit on its left
    def pole(px_, top, foot, lean, bend, dark=0, wid=5):
        pts = [(px_, top), (px_ + bend, (top + foot) / 2), (px_ + lean, foot)]
        m = np.zeros(x.shape, bool)
        for (ax_, ay_), (bx_, by_) in zip(pts[:-1], pts[1:]):
            t = np.clip((y - ay_) / max(1, by_ - ay_), 0, 1)
            cx_ = ax_ + (bx_ - ax_) * t
            m |= (np.abs(x - cx_) <= wid / 2) & (y >= ay_) & (y <= by_)
        cxm = np.interp(y, [p[1] for p in pts], [p[0] for p in pts])
        st = np.where(x < cxm - 1, 4, np.where(x > cxm + 1, 1, 2)) - dark
        S.put(m, 'wood', np.maximum(st, 1))
        wet = m & (y > foot - 22)
        S.st[wet] = np.maximum(1, S.st[wet] - 1)
        S.put(m & (y > foot - 26) & (y < foot - 20), 'moss', 2 if dark else 3)      # the slime line at the water
        return m
    for (px_, lean, bend) in [(64, -2, 2), (150, 3, -2), (244, 1, 3), (322, -3, 1)]:
        pole(px_, DF, AY - 46, lean, bend, dark=1, wid=4)
    S.put(rect(x, y, DX0 + 6, DF + 8, DX1 - 6, DF + 14), 'wood', 0)                # the underside's dark, just under the beam
    poles = [(40, -2, 2), (114, 2, -3), (204, 16, 4), (278, -1, 2), (340, 3, -1)]  # the middle one leans
    for (px_, lean, bend) in poles:
        pole(px_, DF + 6, AY, lean, bend)
    # braces: diagonal timbers between the front poles, one snapped and hanging
    for (a, b, snap) in [(0, 1, False), (1, 2, True), (3, 4, False)]:
        (pa, la, _), (pb, lb, _) = poles[a], poles[b]
        if snap:
            line(S, pa + 2, DF + 16, pa + 30, DF + 40, 'wood', 2, w=3)
        else:
            line(S, pa + 2, DF + 16, pb + lb * .7 - 2, AY - 22, 'wood', 2, w=3)
            line(S, pa + la * .7 + 2, AY - 22, pb - 2, DF + 16, 'wood', 1, w=2)
    # ripples at each foot
    for (px_, lean, _) in poles:
        fx_ = px_ + lean
        S.put((np.abs(((x - fx_) / 9) ** 2 + ((y - AY - 1) / 2.5) ** 2 - 1) < .25) & (y > AY - 1), 'glass', 4)
    # the deck: planks running across, seen from above, each its own tone, lit on its top lip; one gone
    deck = rect(x, y, DX0, DT, DX1, DF)
    row = ((y - DT) // 7).astype(int)
    seg = ((x + (row % 3) * 37) // 96).astype(int)
    tone = hash2(row, seg, 115)
    st = np.where(tone > .78, 5, np.where(tone < .2, 3, 4))
    st = np.where(((y - DT) % 7) < 1, np.minimum(st + 1, 5), st)
    st = np.where(((y - DT) % 7) >= 6, 2, st)
    st = np.where(((x + (row % 3) * 37) % 96) < 1, 2, st)
    S.put(deck, shifted_ramp('wood', 116), st)
    gone = deck & (row == 4) & (x > 198) & (x < 236)
    S.put(gone, 'wood', 0)
    S.put(rect(x, y, DX0, DF, DX1, DF + 8), 'wood', np.where(y < DF + 2, 3, 2))   # the beam's face, plank ends on it
    for ex_ in range(DX0 + 6, DX1, 18):
        S.put(rect(x, y, ex_, DF + 1, ex_ + 1, DF + 8), 'wood', 1)
    S.put(rect(x, y, DX0, DT, DX0 + 3, DF + 8) | rect(x, y, DX1 - 3, DT, DX1, DF + 8), 'wood', 2)
    # the hut on the deck's back half: mismatched boards, patches of tarpaper and a tin sheet
    X0, X1, Y0, Y1 = 66, 300, 184, DT + 6
    wall = rect(x, y, X0, Y0, X1, Y1)
    bxs = [X0]
    while bxs[-1] < X1:
        bxs.append(bxs[-1] + 10 + int(rng.rand() * 12))
    bi = np.searchsorted(np.array(bxs), x, side='right') - 1
    tone = hash2(bi, np.zeros_like(bi), 112)
    bst = np.where(tone > .75, 4, np.where(tone < .25, 2, 3))
    edge_ = np.isin(x.astype(int), bxs)
    bmat = shifted_ramp('board', 112)
    S.put(wall, bmat, np.where(edge_, 1, bst))
    S.put(wall & np.isin(x.astype(int), [b + 1 for b in bxs]), bmat, 4)
    S.put(wall & (y > Y1 - 12), bmat, np.where(edge_, 1, np.maximum(bst - 1, 1)))     # damp at the foot
    k.wall |= wall
    tarp = rect(x, y, 78, 206, 132, 272)
    S.put(tarp, 'tar', np.where(((y.astype(int) - 206) % 16) == 0, 4, np.where(x > 126, 2, 3)))
    for (tx_, ty_) in [(80, 208), (130, 208), (80, 270), (130, 270)]:
        S.px(tx_, ty_, 'iron', 4)
    tin = rect(x, y, 246, 252, 290, 300)
    S.put(tin, 'tin', np.where(((x.astype(int) - 246) % 6) < 2, 4, 2))
    S.put(tin & (y > 288), 'rust', 2)
    k.door('hut_door', 146, 208, 44, 96, mat=shifted_ramp('board', 113), style='plank', frame='board', pitch=9, worn=True, knob='iron')
    S.put((np.abs(x - 168) < 1) & (y > 216) & (y < 224), 'rope', 2)                   # the reed charm on the door
    for d_ in range(-6, 7, 3):
        line(S, 168, 224, 168 + d_, 246, 'straw', 3 if d_ < 0 else 2)
    S.put(ellipse(x, y, 168, 226, 4, 3), 'straw', 4)
    k.prop(rect(x, y, 160, 220, 177, 248) & ((S.mat == S.mid('straw')) | (S.mat == S.mid('rope'))))
    k.win('hut_window', 214, 222, 40, 36, frame='board', cols=2, rows=2, lit=night, focal=night, curtain=('L', 8),
          cmat=shifted_ramp('curtain', 114), refl=.3)
    # the roof: a steep front gable of tarpaper, the left plane lit and the right a full step darker, its laps running
    # along the rakes; gone soft in the middle of each rake; a tin patch; moss where it holds water
    apx, apy = 183, 58
    EYL = Y0 + 4
    for side in (-1, 1):
        ex = apx + side * 150
        t = np.clip((x - ex) / (apx - ex), 0, 1)
        sag = 6.0 * np.sin(t * np.pi)
        yy = y - sag
        plane = poly(x, yy, [(ex, EYL), (apx, apy), (apx, apy + 22), (ex, EYL + 10)]) if False else poly(x, yy, [(ex, EYL + 8), (apx, apy), (apx + side * 4, apy), (ex + side * 4, EYL + 8)])
        k.church_sag = sag
    # (the gable seen from the front: its face is the wall's top, its two planes rise to the ridge going back)
    gable = poly(x, y, [(X0, Y0), (apx, apy + 30), (X1, Y0)])
    gby = ((y - (apy + 30)) % 9).astype(int)
    S.put(gable, bmat, np.where(gby == 0, 4, np.where(gby >= 7, 2, 3)))
    S.st[gable & (gby == 8)] = 1
    k.wall |= gable
    roofs = []
    for side in (-1, 1):
        ex = apx + side * 152
        t = np.clip((x - ex) / (apx - ex), 0, 1)
        sag = 7.0 * np.sin(t * np.pi)
        yy = y - sag
        plane = poly(x, yy, [(ex, Y0 + 10), (apx, apy + 26), (apx, apy - 30), (ex, Y0 - 56)])
        base = 4 if side < 0 else 2
        # laps along the rake: lines parallel to the front rake, every 12 px back from it
        rake_d = ((y - (Y0 + 10)) - (x - ex) * ((apy + 26 - (Y0 + 10)) / (apx - ex)))
        lap = ((-rake_d) % 12)
        st_ = np.where(lap < 1.5, base - 2, np.where(lap < 3.5, base + 1, base))
        if side < 0:
            blk = plane & (x < 110) & (rake_d < -34)
            st_ = np.where(blk & (lap >= 1.5), 5, st_)
        S.put(plane, 'tar', np.clip(st_, 1, 5))
        rk = poly(x, yy, [(ex, Y0 + 10), (apx, apy + 26), (apx, apy + 32), (ex, Y0 + 16)])
        S.put(rk, 'board', 4 if side < 0 else 2)
        roofs.append(plane)
        k.roofs.append((f'hut_roof_{"l" if side < 0 else "r"}', plane, k.ridge_pts(plane)))
    patch = poly(x, y, [(222, 110), (262, 118), (258, 150), (218, 142)]) & roofs[1]
    S.put(patch, 'tin', np.where(((x.astype(int) - 218) % 7) < 2, 3, 2))
    S.put(patch & (y > 140), 'rust', 2)
    tear = poly(x, y, [(96, 132), (118, 122), (114, 138)]) & roofs[0]
    S.put(tear, 'wood', 1)
    from nature2x import clump
    for (cx, cy, rx_, ry_) in [(70, 186, 12, 4), (120, 158, 10, 4), (300, 190, 12, 4), (250, 154, 9, 3.5)]:
        clump(S, cx, cy, rx_, ry_, 'moss', bias=.05, seed=int(cx + cy), leaf=(2.6, 2.0), gap=3.2, clip=roofs[0] | roofs[1])
    k.eave_shadow(lambda xx: Y0 + 2 + 0 * xx, X0, X1)
    # the stovepipe through the right plane, with its rain cap
    S.put(rect(x, y, 262, 40, 271, 128), 'iron', np.where(x < 264, 4, 2))
    S.put(poly(x, y, [(254, 42), (280, 42), (274, 32), (260, 32)]), 'iron', np.where(x < 264, 4, 2))
    for ry_ in (60, 90):
        S.put(rect(x, y, 261, ry_, 272, ry_ + 2), 'iron', 1)
    k.glow.append(('smoke', 267, 26))
    # eel traps of dark wicker hung from the eave on the left: cones with their weave and a lit rim
    for (tx_, tl) in [(92, 40), (112, 32)]:
        line(S, tx_, Y0 + 6, tx_, Y0 + 14, 'rope', 2)
        cone = poly(x, y, [(tx_ - 8, Y0 + 14), (tx_ + 8, Y0 + 14), (tx_ + 2, Y0 + 14 + tl), (tx_ - 2, Y0 + 14 + tl)])
        weave = (((y.astype(int) - Y0) % 5) == 0) | (((x.astype(int) - tx_ + y.astype(int)) % 6) == 0)
        S.put(cone, 'peat', np.where(weave, 1, np.where(x < tx_ - 2, 4, 3)))
        S.put(cone & (y < Y0 + 16), 'peat', 5)
        k.prop(cone)
    # turves of peat stacked to dry at the deck's front left: dark brick-shaped turves, each its own size, laid criss-cross
    # in a loose heap
    turves = []
    for j in range(3):
        n_ = 4 - j
        for i in range(n_):
            tw = 12 + int(rng.rand() * 6)
            th_ = 7 + int(rng.rand() * 3)
            px_ = 34 + i * 15 + j * 7 + int(rng.rand() * 4)
            py_ = DF - 4 - j * 8 - int(rng.rand() * 2)
            if (i + j) % 2:
                tw, th_ = th_ + 2, 8
            m = rect(x, y, px_, py_ - th_, px_ + tw, py_)
            S.put(m, 'peat', np.where(y < py_ - th_ + 2, 4, np.where(x > px_ + tw - 3, 1, 2)))
            turves.append(m)
    for m in turves:
        k.prop(m)
    # the net on its pole at the right corner, and the lantern on its own pole at the front corner
    line(S, 344, DF - 2, 338, 150, 'wood', 3, w=3)
    net = poly(x, y, [(318, 158), (340, 154), (338, 238), (322, 232), (316, 200)])
    S.put(net & ((((x.astype(int) + y.astype(int)) % 5) == 0) | (((x.astype(int) - y.astype(int)) % 5) == 0)), 'rope', 2)
    S.put(rect(x, y, 30, 216, 33, DF - 2), 'wood', 3)
    S.put(rect(x, y, 24, 216, 40, 219), 'iron', 2)
    lant = rect(x, y, 26, 220, 38, 236)
    S.put(lant, 'lit' if night else 'glass', 3 if night else 3)
    S.put(rect(x, y, 25, 236, 39, 239), 'iron', 2)
    k.prop(lant)
    if night:
        k.glow.append(('lamp', 32, 228, .35))
    # the ladder from the deck's front edge down to the water at the right
    for lx_ in (316, 330):
        line(S, lx_, DF, lx_ + 6, AY - 8, 'wood', 3, w=2)
    for r_ in range(6):
        ry_ = DF + 12 + r_ * 14
        line(S, 316 + (ry_ - DF) * .066, ry_, 332 + (ry_ - DF) * .066, ry_, 'wood', 4)
    k.cast_shadow(DF + 8, reach=.12, drop=8, a=70)
    k.finish(['moss', 'wood'])
    return S, (W, H, AX, AY), k


# ================================================================ the plates: each building on its own ground, the player
import ground2x as G
import pc2x as P
import w0
from wk import soft_ellipse as _se

PL_DAY = os.path.join(w0.STYLE2, 'm_tee_swept_idle_S.png')


def _tufts(card, ok, seed, W, H, dens=.55, flowers=True):
    tufts = {kk: [G.tuft(kk, seed=kk * 7 + s_) for s_ in range(4)] for kk in range(4)}
    dfield = vnoise(W, H, 120, seed + 31, wrap=False)
    for (x, y) in poisson(W, H, 22, seed=seed + 6, dens=lambda x, y: min(1, max(0, (dfield[int(y), int(x)] - .4) * 3)) * dens):
        xi, yi = int(x), int(y)
        if not ok[yi, xi]:
            continue
        S = tufts[int(hash2(xi, yi, 2) * 4)][int(hash2(xi, yi, 3) * 4)]
        card.sc.decal(S, x - S.w / 2, y - S.h + 2)
    if flowers:
        fl = [G.flower(0), G.flower(1)]
        for (x, y) in poisson(W, H, 150, seed=seed + 8, dens=lambda x, y: .6):
            for kk in range(3):
                px_, py_ = x + (hash2(int(x), kk, 11) - .5) * 50, y + (hash2(int(y), kk, 12) - .5) * 24
                if 0 <= px_ < W - 20 and 0 <= py_ < H - 26 and ok[int(py_), int(px_)]:
                    card.sc.decal(fl[kk % 2], px_ - 10, py_ - 26)


def _player(card, x, y):
    im = Image.open(PL_DAY).convert('RGBA')
    card.add_img(im, x, y, 48, 120, 'player')
    card.sc.shadows.append((int(x) - 18, int(y) - 4, Image.fromarray(_se(36, 9, 18, 4.5, 15, 3.6, a=.5), 'RGBA')))
    card.player = (x, y)


def _add_building(card, S, meta, k, x, y, name, sort=None):
    x0, y0 = card.add(S, meta, x, y, name, sort=sort)
    # what glows of itself at night: lit glass, flames, lit stained panes
    em = S.is_mat('lit') & (S.st >= 3)
    for m_ in ('sglass', 'sglassr', 'sglassg'):
        em |= S.is_mat(m_) & (S.st >= 4)
    ys_, xs_ = np.nonzero(em)
    for (yy_, xx_) in zip(ys_ + y0, xs_ + x0):
        if 0 <= yy_ < card.H and 0 <= xx_ < card.W:
            card.em[yy_, xx_] = True
    # a window's halo stays on the walls and the ground: never on the roof, the eaves or the porch roof
    gm = getattr(k, 'glow_mask', None)
    if gm is None:
        gm = getattr(k, 'wall', np.zeros(S.alpha().shape, bool))
    ex_ = S.alpha() & ~gm
    ys_, xs_ = np.nonzero(ex_)
    ok_ = (ys_ + y0 >= 0) & (ys_ + y0 < card.H) & (xs_ + x0 >= 0) & (xs_ + x0 < card.W)
    card.excl[ys_[ok_] + y0, xs_[ok_] + x0] = True
    for g in getattr(k, 'glow', []):
        if g[0] in ('window', 'door'):
            strength = g[5] if len(g) > 5 else .8
            card.wins.append((x0 + g[1], y0 + g[2], g[3], g[4], strength, y, 0))
        elif g[0] == 'lamp':
            card.lamps_.append((x0 + g[1], y0 + g[2], g[3] if len(g) > 3 else 1.0, y))
        elif g[0] == 'smoke':
            card.chim.append((x0 + g[1], y0 + g[2], name))
    k.x0, k.y0 = x0, y0
    return x0, y0


def crow_b0(seed, pose='hunch'):
    """a crow perched on a roof edge, facing left (north, the way they all turn): its own size, tail, beak and pose
    (hunched, looking up, preening, wings half open)"""
    rng = np.random.RandomState(seed)
    W, H = 64, 52
    S = Sprite(W, H)
    x, y = S.grid()
    s_ = .85 + rng.rand() * .3
    cx, cy = 34, 34
    body = ellipse(x, y, cx, cy, 13 * s_, (9 if pose != 'hunch' else 11) * s_, rot=-.25 if pose != 'look' else -.45)
    hx_, hy_ = cx - 12 * s_, cy - (9 if pose == 'hunch' else 13 if pose == 'look' else 10) * s_
    if pose == 'preen':
        hx_, hy_ = cx + 4, cy - 10 * s_
    head = ellipse(x, y, hx_, hy_, 6 * s_, 5.5 * s_)
    tl = 10 + rng.rand() * 8
    tail = poly(x, y, [(cx + 9 * s_, cy + 1), (cx + 9 * s_ + tl, cy + 8 + rng.rand() * 4), (cx + 7 * s_ + tl, cy + 12), (cx + 6 * s_, cy + 6)])
    beak_dir = -1 if pose != 'preen' else 1
    bx_ = hx_ + beak_dir * 5 * s_
    beak = poly(x, y, [(bx_, hy_ - 1.5), (bx_ + beak_dir * (7 + rng.rand() * 3), hy_ + (1 if pose != 'look' else -2)), (bx_, hy_ + 2)])
    S.put(body | tail, 'feather', np.where(y < cy - 3, 3, 2))
    S.put(head, 'feather', np.where(y < hy_ - 1, 4, 3))
    S.put(beak, 'iron', 4)
    if pose == 'wings':
        wing = poly(x, y, [(cx - 4, cy - 4), (cx + 6, cy - 22), (cx + 18, cy - 18), (cx + 12, cy - 2)])
        S.put(wing, 'feather', np.where(x < cx + 6, 3, 1))
    else:
        S.put(ellipse(x, y, cx + 2, cy, 9 * s_, 5 * s_) & body, 'feather', 1)           # the folded wing
    S.px(int(hx_ - 2 * beak_dir * -1), int(hy_ - 1), 'paper', 5)
    for lx_ in (cx - 3, cx + 3):
        S.put(rect(x, y, lx_, cy + 8 * s_, lx_ + 1.5, H - 4), 'iron', 1)
    S.outline()
    return S, (W, H, 34, H - 4)


def headstone(seed):
    """a headstone: round-topped, a cross, a square slab leaning, or a low marker; its own size and stone, moss at its
    foot, lichen in a patch, a chip off its edge"""
    rng = np.random.RandomState(seed)
    kind = ['round', 'cross', 'slab', 'low'][seed % 4]
    W, H = 60, 80
    S = Sprite(W, H)
    x, y = S.grid()
    lean = (rng.rand() - .5) * .22 + (.18 if kind == 'slab' else 0)
    xx = x - (H - 6 - y) * lean
    w_ = {'round': 26, 'cross': 10, 'slab': 30, 'low': 32}[kind] * (.9 + rng.rand() * .25)
    h_ = {'round': 46, 'cross': 56, 'slab': 40, 'low': 20}[kind] * (.9 + rng.rand() * .2)
    cx = 30
    base_y = H - 6
    if kind == 'round':
        m = rect(xx, y, cx - w_ / 2, base_y - h_ + w_ / 2, cx + w_ / 2, base_y) | ellipse(xx, y, cx, base_y - h_ + w_ / 2, w_ / 2, w_ / 2)
    elif kind == 'cross':
        m = rect(xx, y, cx - w_ / 2, base_y - h_, cx + w_ / 2, base_y) | rect(xx, y, cx - w_ * 1.6, base_y - h_ * .78, cx + w_ * 1.6, base_y - h_ * .62)
    elif kind == 'slab':
        m = rect(xx, y, cx - w_ / 2, base_y - h_, cx + w_ / 2, base_y) & ~poly(xx, y, [(cx + w_ / 2 - 8, base_y - h_), (cx + w_ / 2, base_y - h_), (cx + w_ / 2, base_y - h_ + 7)])
    else:
        m = rect(xx, y, cx - w_ / 2, base_y - h_, cx + w_ / 2, base_y) | ellipse(xx, y, cx, base_y - h_, w_ / 2, 4)
    mat = shifted_ramp('stone', 600 + seed)
    S.put(m, mat, np.where(xx < cx - w_ * .25, 4, np.where(xx > cx + w_ * .3, 2, 3)))
    lich = m & (vnoise(W, H, 6, 610 + seed, wrap=False) > .7)
    S.put(lich, 'moss', 4)
    S.put(m & (y > base_y - 4), 'moss', 3)
    if kind in ('round', 'slab'):
        for ly in range(int(base_y - h_ + 12), int(base_y - 8), 5):
            S.put(rect(xx, y, cx - w_ / 2 + 5, ly, cx + w_ / 2 - 6 - (ly % 7), ly + 1) & m, mat, 1)
    S.outline()
    return S, (W, H, cx, base_y)


def jetty(x_end, deck_y, L=300, drop=150):
    """a raised walk on poles over the water: planks across it (each its own tone, one gone), poles down into the water
    with their slime line, braces between them; anchored at its right end, at the foot of its poles"""
    W, H = L, drop + 20
    S = Sprite(W, H)
    x, y = S.grid()
    top = 4
    pk = (x // 12).astype(int)
    tone = hash2(pk, np.zeros_like(pk), 501)
    st = np.where(tone > .75, 4, np.where(tone < .25, 2, 3))
    st = np.where((x.astype(int) % 12) == 0, 1, st)
    deck = rect(x, y, 0, top, W, top + 12)
    S.put(deck & ~((pk == 9) & True), 'wood', np.where(y < top + 2, np.minimum(st + 1, 5), st))
    S.put(rect(x, y, 0, top + 12, W, top + 16), 'wood', 1)
    for px_ in range(20, W, 70):
        lean = (hash2(px_, 1, 502) - .5) * 6
        pm = poly(x, y, [(px_ - 3, top + 16), (px_ + 3, top + 16), (px_ + 3 + lean, drop), (px_ - 3 + lean, drop)])
        S.put(pm, 'wood', np.where(x < px_ - 1, 4, 2))
        S.put(pm & (y > drop - 24) & (y < drop - 18), 'moss', 3)
    for px_ in range(20, W - 70, 140):
        line(S, px_ + 2, top + 20, px_ + 68, drop - 30, 'wood', 2, w=2)
    S.outline()
    return S, (W, H, W, drop)


def plate(which, night=False):
    """one building on its ground with the player for scale; returns (image, info)"""
    card = P.Card(W=0, H=0) if False else None
    W, H = {'farmhouse': (1200, 600), 'store': (960, 660), 'church': (1000, 940), 'townhouse': (820, 600), 'stilt_hut': (760, 560)}[which]
    card = P.Card(W, H)
    card.wins, card.lamps_, card.chim = [], [], []
    card.em = np.zeros((H, W), bool)
    card.excl = np.zeros((H, W), bool)
    ks = {}
    if which == 'farmhouse':
        fx, fy = 470, 470
        layers = [('dirt', lambda x, y: np.maximum(np.maximum(P.ell_f(x, y, fx, fy + 30, 170, 40), 26 - P.seg_dist(x, y, [(fx, fy + 30), (fx + 60, H + 20)])),
                                                   24 - P.seg_dist(x, y, [(fx + 120, fy + 40), (W + 40, fy + 70)])), 8)]
    elif which == 'store':
        fx, fy = 470, 560
        layers = [('path', lambda x, y: 70 - np.abs(y - (fy + 72) - 6 * np.sin(x * .01)), 6)]
    elif which == 'church':
        fx, fy = 470, 864
        layers = [('path', lambda x, y: np.maximum(30 - P.seg_dist(x, y, [(fx, fy + 20), (fx - 30, H + 20)]), P.ell_f(x, y, fx, fy + 24, 110, 26)), 5)]
    elif which == 'townhouse':
        fx, fy = 380, 490
        layers = [('path', lambda x, y: np.maximum(24 - P.seg_dist(x, y, [(fx, fy + 20), (fx, H + 20)]), 50 - np.abs(y - (H - 30))), 5)]
    else:
        fx, fy = 450, 530
        # black water over most of the plate; the bank a low strip along the top and a spit on the left, its edge a gentle
        # line (a low lit lip at ground level, never a ridge climbing the frame)
        top = lambda x: 150 + 16 * np.sin(x * .008 + 1)
        spit = lambda x, y: ((((x + 10) / 175) ** 2 + ((y - 290) / 200) ** 2) - 1) * 140
        layers = [('water', lambda x, y: np.minimum(y - top(x), spit(x, y)), 4)]
    g = G.Ground(W, H, layers, set(), set(), seed={'farmhouse': 3, 'store': 5, 'church': 7, 'townhouse': 9}.get(which, 11))
    g.render()
    img = g.img
    if which == 'store':
        # Main Street: packed dirt with two ruts, the boardwalk's shadow line
        for ry in (fy + 60, fy + 92):
            rut = (np.abs(g.ys - ry - 4 * np.sin(g.xs * .013)) < 3) & (g.L == 3)
            img[rut] = (img[rut] * .82).astype(np.uint8)
    if which == 'stilt_hut':
        P.remap(img, g.L == 4, G.GPAL['water'], [hx(c) for c in ['#081010', '#121e1c', '#1a2a28', '#223430', '#2e4440', '#6a8078']])
        P.remap(img, g.L == 0, G.GPAL['grass'], P.BIOME_GRASS['marsh'])
    S, meta, k = {'farmhouse': farmhouse, 'store': store, 'church': church, 'townhouse': townhouse, 'stilt_hut': stilt_hut}[which](night=night)
    _add_building(card, S, meta, k, fx, fy, which)
    ks[which] = k
    if which == 'farmhouse':
        S2, m2, k2 = shed(night=night)
        _add_building(card, S2, m2, k2, fx + 470, fy - 60, 'shed')
        ks['shed'] = k2
        # his chopping block with the axe in it, by the shed; a woodpile against the house's left wall
        import nature2x as N
        for (tx, ty, kind, sd) in [(80, 300, 'russet', 3), (1130, 250, 'olive', 9), (40, 620, 'pine', 21)]:
            St, mt = N.pine(seed=sd, variant=sd % 3) if kind == 'pine' else N.oak(kind, seed=sd)
            card.add(St, mt, tx, ty, 'tree')
        _player(card, *((fx + 120, fy + 92) if not night else (fx - 360, fy + 100)))
    elif which == 'store':
        _player(card, *((fx - 150, fy + 70) if not night else (fx - 400, fy + 84)))
    elif which == 'church':
        import pcsprites as SP
        # crows along the right rake, each its own bird and pose, unevenly spaced, every one turned the same way (north)
        x0c, y0c = ks['church'].x0, ks['church'].y0
        for kk, (t, pose) in enumerate([(.3, 'hunch'), (.41, 'look'), (.47, 'preen'), (.71, 'wings')]):
            Sc, mc = crow_b0(500 + kk * 13, pose)
            rx_ = x0c + 364 + 344 * t
            ry_ = y0c + 413 + 200 * t
            card.add(Sc, mc, rx_, ry_, 'crow', sort=5000)
        # headstones beside the church, each its own shape, size and lean, unevenly set
        for (hx_, hy_, sd) in [(880, 700, 1), (958, 742, 2), (905, 836, 3), (990, 870, 4)]:
            Sh, mh = headstone(sd)
            card.add(Sh, mh, hx_, hy_, 'stone')
        _player(card, *((fx - 120, fy + 60) if not night else (fx - 400, fy + 50)))
    elif which == 'townhouse':
        import props2x as Pp
        for kk in range(2):
            Sf, mf = Pp.fence_h(variant=kk)
            card.add(Sf, mf, fx - 300 + kk * 144, fy + 48 + Pp.FAY, 'fence')
        _player(card, *((fx + 150, fy + 74) if not night else (fx - 320, fy + 90)))
    else:
        # the punt tied at the foot of the ladder; reeds in clumps along the bank's edge
        import postcards as PC
        Sb, mb = PC.boat(7)
        card.add(Sb, mb, fx + 150, fy + 30, 'boat')
        for (rx, ry) in [(176, 300), (190, 420), (330, 158), (600, 166), (700, 150), (186, 460)]:
            Sr = G.reeds(seed=int(rx))
            card.add(Sr, (Sr.w, Sr.h, 10, 33), rx, ry, 'reeds')
        PC.reflect(card, S, meta, fx, fy - 2, g.L == 4, alpha=.35)
        _player(card, *((110, 360) if not night else (80, 250)))
    _tufts(card, (g.L == 0), 5, W, H, flowers=which in ('townhouse', 'church', 'farmhouse'))
    base = card.compose(img)
    if night:
        out = night_light(card, base, W, H)
    else:
        out = base * (np.array(w0.AMBS['day'], np.float32) / 255)
        for (cx, cy, name) in card.chim:
            if name in ('store', 'townhouse', 'stilt_hut'):          # the lived-in houses smoke; Grandpa's stove is cold
                out = P.over(out, puffs(W, H, cx, cy, seed=int(cx)))
    return P.to_img(out), dict(card=card, ks=ks, W=W, H=H, ground=g)


def puffs(W, H, x0, y0, seed=0, n=6):
    """chimney smoke as solid round puffs (the W0 style, never a blur): each puff a disc in three greys, lit on its upper
    left, shaded on its lower right, outlined faintly; they grow, drift east and thin as they rise"""
    rng = np.random.RandomState(seed)
    out = np.zeros((H, W, 4), np.float32)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy, r = float(x0), float(y0), 5.0
    for i in range(n):
        u, v = (xs - cx) / r, (ys - cy) / r
        d = u * u + v * v
        disc = d <= 1
        lit = (u * -.6 + v * -.8) > .25
        shade = (u * .6 + v * .8) > .35
        col = np.where(lit[..., None], np.array([.80, .79, .78]), np.where(shade[..., None], np.array([.52, .52, .54]), np.array([.66, .65, .66])))
        rim = disc & (d > .78) & ((u * .6 + v * .8) > 0)
        col = np.where(rim[..., None], np.array([.40, .40, .43]), col)
        a = .86 - .11 * i
        m = disc & (out[..., 3] < a)
        out[m, :3] = col[m] * 255
        out[m, 3] = a
        cx += 7 + rng.rand() * 6
        cy -= r * 1.35 + 2
        r *= 1.22 + rng.rand() * .1
    return out


def night_light(card, base, W, H):
    """STANDARD 9 and 12.4: the moon wash over everything, and the warm light from the lamps and windows (W0's fall
    curve), each window glowing and throwing a pool on the ground below it; the focal window the brightest"""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    Lm = np.zeros((H, W, 3), np.float32)
    FALL = [(0, 1), (.05, .95), (.1, .85), (.17, .68), (.25, .5), (.33, .36), (.42, .24), (.5, .16), (.6, .095),
            (.7, .055), (.8, .03), (.9, .012), (1, 0)]
    ICOL = [(0, (255, 220, 170)), (.3, (255, 198, 134)), (.7, (248, 170, 104)), (1, (220, 140, 84))]

    def pool(cx, cy, r, a, squash=.6):
        u = np.sqrt(((xs - cx) / r) ** 2 + ((ys - cy) / (r * squash)) ** 2)
        f = np.interp(u, [p_[0] for p_ in FALL], [p_[1] for p_ in FALL])
        col = np.stack([np.interp(u, [c[0] for c in ICOL], [c[1][kk] for c in ICOL]) for kk in range(3)], -1) / 255
        Lm[:] += (f * a)[..., None] * col

    def glow(cx, cy, r, a):
        u = np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2) / r
        f = np.interp(u, [0, .45, 1], [a, a * .45, 0])
        Lm[:] += f[..., None] * (np.array((255, 190, 126)) / 255)
    pts = []
    for (cx, cy, w, h, s_, foot, clip) in card.wins:
        before = Lm.copy()
        glow(cx, cy, max(w, h) * .7 + 20 + 14 * s_, .5 * s_)
        Lm[card.excl] = before[card.excl]                      # no halo climbing onto the roof
        pool(cx, foot + 10, (1.0 + .5 * s_) * 64, .32 * s_)
        if s_ >= 1.0:                                          # only the focal light blooms; the others stay soft
            pts.append((cx, cy, (255, 214, 150), .3 * s_, 8 + 5 * s_))
    for (cx, cy, s_, foot) in card.lamps_:
        glow(cx, cy, 60 * s_, .9 * s_)
        pool(cx, min(foot + 8, cy + 120), 2.2 * 64 * s_, .5 * s_)
        pts.append((cx, cy, (255, 220, 160), .5 * s_, 6 + 4 * s_))
    pp = getattr(card, 'player', None)
    if pp is not None:                     # the lantern at the player's hip (W0: ten paces, a flame's fall)
        LCOL = [(0, (255, 206, 140)), (.13, (255, 172, 92)), (.38, (255, 140, 60)), (.7, (224, 108, 42)), (1, (188, 84, 32))]
        u = np.sqrt(((xs - pp[0] - 8) / 640) ** 2 + ((ys - pp[1] + 10) / (640 * .78)) ** 2)
        f = np.interp(u, [p_[0] for p_ in FALL], [p_[1] for p_ in FALL])
        col = np.stack([np.interp(u, [c[0] for c in LCOL], [c[1][kk] for c in LCOL]) for kk in range(3)], -1) / 255
        Lm[:] += (f * 1.15)[..., None] * col
    a = base
    out = a * Lm + w0.moon_wash((np.clip(a, 0, 1) * 255).astype(np.uint8))
    em = card.em[..., None]
    out = np.where(em, np.maximum(out, a * .96), out)
    out = out + P.glow_points(H, W, pts)
    return out


# ================================================================ the sheets and the checks
import today2x as T

NAMES = [('farmhouse', "Grandpa's farmhouse and his shed"), ('store', "Coyle's General Store"), ('church', 'the church on Church Hill'),
         ('townhouse', "Agnes's house (an ordinary town house)"), ('stilt_hut', "the Fen cutter's hut (the district building)")]
TODAY = {'farmhouse': ['cabin', 'shed'], 'store': ['store'], 'church': ['church'], 'townhouse': ['house_a'], 'stilt_hut': ['rg_hut']}


def label(im, text, xy=(6, 4)):
    d = ImageDraw.Draw(im)
    x, y = xy
    w = 7 * len(text) + 8
    d.rectangle((x - 3, y - 2, x + w, y + 12), fill=(16, 14, 18))
    d.text((x, y), text, fill=(232, 222, 200))
    return im


def side(ims, gap=20, bg=(12, 12, 14)):
    W = sum(i.width for i in ims) + gap * (len(ims) - 1)
    H = max(i.height for i in ims)
    s = Image.new('RGB', (W, H), bg)
    x = 0
    for i in ims:
        s.paste(i.convert('RGB'), (x, 0))
        x += i.width + gap
    return s


def stack(ims, gap=20, bg=(12, 12, 14)):
    W = max(i.width for i in ims)
    H = sum(i.height for i in ims) + gap * (len(ims) - 1)
    s = Image.new('RGB', (W, H), bg)
    y = 0
    for i in ims:
        s.paste(i.convert('RGB'), (0, y))
        y += i.height + gap
    return s


def lift(im):
    a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    return Image.fromarray((np.clip(a ** .45 * 1.1, 0, 1) * 255).astype(np.uint8))


def today_plate(which, night=False):
    """today's sprites (1x art doubled) on a plain grass plate with today's player, laid out as the new plate is"""
    W, H = {'farmhouse': (1200, 600), 'store': (960, 660), 'church': (1000, 940), 'townhouse': (820, 600), 'stilt_hut': (760, 560)}[which]
    fx, fy = {'farmhouse': (470, 470), 'store': (470, 560), 'church': (470, 864), 'townhouse': (380, 490), 'stilt_hut': (420, 450)}[which]
    bg = Image.new('RGBA', (W, H), (70, 88, 46, 255))
    tex = T.tex('grass')
    a = np.zeros((H, W, 3), np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    a[:] = tex[yy % 384, xx % 384]
    bg = Image.fromarray(a).convert('RGBA')
    names = TODAY[which]
    spots = [(fx, fy), (fx + 470, fy - 60)]
    spr_m = np.zeros((H, W), bool)
    for n, (px_, py_) in zip(names, spots):
        dim_, _, _ = T.spr(n)
        im, ax, ay = T.spr(n + ('_n' if night and (n + '_n') in T._j else ''))
        bg.alpha_composite(im, (int(px_ - ax), int(py_ - ay)))
        # today's lit windows are what its night sprite changes from its day sprite
        a_n, a_d = np.asarray(im).astype(int), np.asarray(dim_.resize(im.size)).astype(int)
        al = (np.abs(a_n[..., :3] - a_d[..., :3]).sum(-1) > 30) & (a_n[..., 3] > 0) if night else (a_n[..., 3] > 0)
        x0_, y0_ = int(px_ - ax), int(py_ - ay)
        ys_, xs_ = np.nonzero(al)
        ok_ = (ys_ + y0_ >= 0) & (ys_ + y0_ < H) & (xs_ + x0_ >= 0) & (xs_ + x0_ < W)
        spr_m[ys_[ok_] + y0_, xs_[ok_] + x0_] = True
    pl = Image.open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'farmer.png')).convert('RGBA').crop((0, 640, 48, 704)).resize((96, 128), Image.NEAREST)
    pxy = {'farmhouse': (fx + 120, fy + 92), 'store': (fx - 150, fy + 70), 'church': (fx - 120, fy + 60), 'townhouse': (fx + 150, fy + 74),
           'stilt_hut': (fx - 210, fy - 104)}[which]
    bg.alpha_composite(pl, (int(pxy[0] - 48), int(pxy[1] - 120)))
    if night:
        arr = np.asarray(bg.convert('RGB')).astype(np.float32) / 255
        out = w0.moon_wash((arr * 255).astype(np.uint8))
        lit = np.asarray(bg.convert('RGB')).astype(np.float32) / 255
        # today's _n sprites carry their lit windows in their own pixels: keep the warm ones as they are
        warm = (lit[..., 0] > .6) & (lit[..., 0] > lit[..., 2] * 1.4) & spr_m
        out[warm] = lit[warm]
        bg = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    return bg


def checks(res, out):
    """the B0 rules, tested: scale against the player, nothing stamped (windows, doors, roofs), sagging ridges, cast
    shadows down and right, a focal window at night, outlines"""
    lines = []
    ok = lambda c: 'PASS' if c else 'FAIL'
    CH = 88                                     # the style-2 player's character height (art px)
    allwin, alldoor, allroof = [], [], []
    for which, title in NAMES:
        for kname, k in res[which]['day']['ks'].items():
            S = k.S
            im = np.asarray(S.image()).astype(np.float32)
            for (n, x, y, w, h) in getattr(k, 'windows', []):
                allwin.append((n, im[max(0, y):y + h, max(0, x):x + w]))
            for (n, x, y, w, h) in getattr(k, 'doors', []):
                alldoor.append((n, im[max(0, y):y + h, max(0, x):x + w]))
                lines.append(f'{ok(h - 6 >= CH * 1.02)} {n}: door opening {h - 6} px tall, the player {CH} px ({(h - 6) / CH:.2f}x)')
            for (n, mask, rp) in getattr(k, 'roofs', []):
                allroof.append((n, mask, im))
                if rp is None:
                    rp = [(c, int(np.argmax(mask[:, c]))) for c in np.nonzero(mask.any(0))[0]]
                cs = np.array([p[0] for p in rp], np.float32)
                ys = np.array([p[1] for p in rp], np.float32)
                sel = (cs > cs.min() + (cs.max() - cs.min()) * .15) & (cs < cs.max() - (cs.max() - cs.min()) * .15)
                if sel.sum() > 10:
                    A = np.vstack([cs[sel], np.ones(sel.sum())]).T
                    coef, *_ = np.linalg.lstsq(A, ys[sel], rcond=None)
                    resid = np.abs(ys[sel] - A @ coef).max()
                    lines.append(f'{ok(resid >= 2.0)} {n}: the ridge is not ruled (largest departure from a straight line {resid:.1f} px)')
                # the lit block: the roof's upper-left quarter brighter than the rest of it
                ys_, xs_ = np.nonzero(mask)
                lum = im[..., :3].mean(-1)
                ul = mask & (np.arange(mask.shape[1])[None, :] < xs_.min() + (xs_.max() - xs_.min()) * .45) & (np.arange(mask.shape[0])[:, None] < ys_.min() + (ys_.max() - ys_.min()) * .6)
                rest = mask & ~ul
                if ul.any() and rest.any() and not n.endswith('_r'):     # (the shaded plane of a pair has no lit block)
                    lines.append(f'{ok(lum[ul].mean() >= lum[rest].mean() + 8)} {n}: a lit block at its upper left you can see ({lum[ul].mean():.0f} against {lum[rest].mean():.0f}; at least 8 brighter)')
            # the cast shadow: its weight lies right of and below the walls'
            sh = getattr(k, 'shadow', None)
            if sh is not None:
                A = S.alpha()
                yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]
                only = (sh > .3) & ~A
                if only.any():
                    dx = xx[only].mean() - xx[A].mean()
                    dy = yy[only].mean() - yy[A].mean()
                    lines.append(f'{ok(dx > 0 and dy > 0)} {kname}: the cast shadow falls down and right (its centre {dx:+.0f}, {dy:+.0f} px from the building\'s)')
            # no dithering (the owner; METHOD): count 2x2 checkerboards inside one material, and how many of them touch
            # another (a dithered field, not a lone crossing of two lines)
            st, mt = S.st.astype(int), S.mat.astype(int)
            a_, b_, c_, d_ = st[:-1, :-1], st[:-1, 1:], st[1:, :-1], st[1:, 1:]
            same = (mt[:-1, :-1] == mt[:-1, 1:]) & (mt[:-1, :-1] == mt[1:, :-1]) & (mt[:-1, :-1] == mt[1:, 1:]) & (mt[:-1, :-1] >= 0)
            chk = same & (a_ == d_) & (b_ == c_) & (a_ != b_)
            # a dithered field is a checkerboard at least 3x3 (four checker cells in a square); a diagonal line is not
            field = chk[:-1, :-1] & chk[:-1, 1:] & chk[1:, :-1] & chk[1:, 1:]
            lines.append(f'{ok(field.sum() <= 4)} {kname}: no dithered fields (3x3 checkerboards found: {int(field.sum())}, at most 4)')
            # outlines: the silhouette's edge in a dark step
            A = S.alpha()
            edge = A & ~nd.binary_erosion(A)
            el = im[..., :3].mean(-1)[edge]
            lines.append(f'{ok((el < 70).mean() > .9)} {kname}: outlined in each material\'s darkest step ({(el < 70).mean() * 100:.0f}% of the edge dark)')
        # night: one focal window, the brightest light on the building
        kn = res[which]['night']['ks'][which]
        srcs = []                         # every light the building shows at night: windows, door glass, porch lamps
        for g in kn.glow:
            if g[0] in ('window', 'door'):
                srcs.append((g[0], g[5] if len(g) > 5 else .8))
            elif g[0] == 'lamp':
                srcs.append(('lamp', g[3] if len(g) > 3 else 1.0))
        if srcs:
            st_ = sorted([v for _, v in srcs], reverse=True)
            one = len(st_) == 1 or st_[0] >= 1.5 * st_[1]
            kinds = ', '.join(f'{kd} {v:.2f}' for kd, v in sorted(srcs, key=lambda t: -t[1]))
            lines.append(f'{ok(one and kn.focal is not None)} {which}: one light at night, the focal ({kn.focal}) at least 1.5x every other source ({kinds})')
    # nothing stamped: every pair of windows (and of doors) differs inside
    def diffpairs(items, what, thr):
        worst = (1e9, None, None)
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                a, b = items[i][1], items[j][1]
                if a.size == 0 or b.size == 0:
                    continue
                A_ = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((32, 32), Image.BILINEAR)).astype(np.float32)
                B_ = np.asarray(Image.fromarray(b.astype(np.uint8)).resize((32, 32), Image.BILINEAR)).astype(np.float32)
                d = np.abs(A_[..., :3] - B_[..., :3]).mean()
                if d < worst[0]:
                    worst = (d, items[i][0], items[j][0])
        lines.append(f'{ok(worst[0] >= thr)} no two {what} alike: {len(items)} {what}, the closest pair ({worst[1]}, {worst[2]}) differs by {worst[0]:.1f} on average (at least {thr})')
    diffpairs(allwin, 'windows', 8)
    diffpairs(alldoor, 'doors', 8)
    # roofs: each its own shape and colour
    sig = []
    for (n, mask, im) in allroof:
        ys_, xs_ = np.nonzero(mask)
        col = im[mask][:, :3].mean(0)
        sig.append((n, (xs_.max() - xs_.min()) / max(1, ys_.max() - ys_.min()), col))
    worst = 1e9
    for i in range(len(sig)):
        for j in range(i + 1, len(sig)):
            if sig[i][0].split('_')[0] == sig[j][0].split('_')[0]:
                continue
            d = abs(sig[i][1] - sig[j][1]) * 20 + np.abs(sig[i][2] - sig[j][2]).mean()
            worst = min(worst, d)
    lines.append(f'{ok(worst >= 6)} no two roofs alike across the buildings (shape and colour, the closest pair {worst:.1f})')
    nf = sum(1 for l in lines if l.startswith('FAIL'))
    lines.append(f'{nf} FAIL, {len(lines) - nf} PASS')
    open(os.path.join(out, 'check.txt'), 'w').write('\n'.join(lines) + '\n')
    print(lines[-1])
    return lines


def details(res, out):
    """3x crops of each building's story details, boxes given on the building's own sprite (so they follow the plate)"""
    crops = [('the lamp in the window, facing the Acre (day)', 'farmhouse', 'farmhouse', 'day', (300, 200, 420, 310)),
             ('the lamp at night', 'farmhouse', 'farmhouse', 'night', (300, 200, 420, 310)),
             ('the door: the crepe bow and his note; his chair', 'farmhouse', 'farmhouse', 'day', (160, 220, 310, 350)),
             ('the shed: his bench, the tools gone', 'farmhouse', 'shed', 'day', (40, 120, 200, 262)),
             ('the sign, the corkboard, the shop windows', 'store', 'store', 'day', (56, 296, 520, 470)),
             ("upstairs: Caitlyn's lace, Everett's map, Tobias's moon", 'store', 'store', 'day', (80, 196, 470, 290)),
             ('the stair to the rooms above', 'store', 'store', 'day', (560, 190, 728, 545)),
             ('the belfry, the clock stopped at three', 'church', 'church', 'day', (286, 330, 444, 520)),
             ("Agnes's porch: the lamp, the kindling basket, the swing", 'townhouse', 'townhouse', 'day', (60, 300, 440, 452)),
             ("the cutter's hut: the charm, the eel traps, the window, the deck", 'stilt_hut', 'stilt_hut', 'day', (20, 170, 360, 360))]
    ims = []
    for (n, which, kname, mode, (a_, b_, c_, d_)) in crops:
        k = res[which][mode]['ks'][kname]
        box = (k.x0 + a_, k.y0 + b_, k.x0 + c_, k.y0 + d_)
        im = res[which][mode]['img'].crop(box)
        ims.append(label(im.resize((im.width * 3, im.height * 3), Image.NEAREST), f'{n} (3x)'))
    rows = []
    for i in range(0, len(ims), 2):
        rows.append(side(ims[i:i + 2]))
    stack(rows).save(os.path.join(out, 'details_3x.png'))


def main(out):
    os.makedirs(out, exist_ok=True)
    res = {}
    for which, title in NAMES:
        res[which] = {}
        for mode in ('day', 'night'):
            im, info = plate(which, mode == 'night')
            res[which][mode] = dict(img=im, ks=info['ks'])
            im.save(os.path.join(out, f'{which}_{mode}.png'))
        side([label(res[which]['day']['img'].copy(), f'NEW {title}: day (1:1, 2x art)'), label(res[which]['night']['img'].copy(), 'NEW: night')]).save(os.path.join(out, f'{which}_day_night.png'))
        td, tn = today_plate(which), today_plate(which, True)
        stack([side([label(td, f'TODAY: {", ".join(TODAY[which])} (1x art doubled), today\'s player'), label(res[which]['day']['img'].copy(), 'NEW 2x, the style-2 player')]),
               side([label(tn, 'TODAY at night (moon wash, its own lit windows)'), label(res[which]['night']['img'].copy(), 'NEW at night')])]
              ).save(os.path.join(out, f'today_vs_new_{which}.png'))
        label(lift(res[which]['night']['img'].copy()), 'NEW night lifted (gamma .45) for inspection only').save(os.path.join(out, f'{which}_night_lifted.png'))
        print(which)
    # the five on one sheet, day and night
    for mode in ('day', 'night'):
        ims = [label(res[w][mode]['img'].copy(), t) for (w, t) in NAMES]
        stack([side(ims[:2]), side(ims[2:4]), side(ims[4:])]).save(os.path.join(out, f'B0_{mode}.png'))
    details(res, out)
    checks(res, out)
    return res


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'judge', 'buildings_b0'))
