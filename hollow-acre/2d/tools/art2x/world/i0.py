"""i0: the interiors style sample (I0) at the game's 2x scale in W0's style, with the style-2 player for scale.

    python3 i0.py <out dir>

farmhouse_day.png, farmhouse_night.png   Grandpa's farmhouse, its main room, in the new story's first days: lived in and
                                         grieving (the lamp on the sill of the window that faces the Acre, the order book
                                         open on the table by a cold cup, one coat hook empty, his boots by the door, the
                                         bed made, the stove, an armchair worn to his shape, an empty dog's bed)
store_day.png, store_night.png           Coyle's General Store: Caitlyn's counter and till, shelves of goods, the
                                         corkboard of MISSING posters by the door, the stairs up to the Coyles' rooms,
                                         the back window toward the corn, lamps everywhere
furniture_sheet.png                      the pieces in their facings, and the player sitting on a chair (four facings),
                                         an armchair, a sofa and a bench, and lying in bed
farmhouse_today_vs_new.png               today's cabin room (the game's own art at 2x) beside the new one, day and night
check.txt                                the automated checks
"""
import os, sys, math, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wk import Sprite, RAMPS, hx, poly, ellipse, soft_ellipse, hash2, shifted_ramp, vnoise
import int2x as I

T = 64
HERE = os.path.dirname(os.path.abspath(__file__))
REPO2D = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
STYLE2 = os.path.join(HERE, '..', 'style2', 'frames')
for k, v in {'band': ['#060404', '#0e0a08', '#18120e', '#241a14', '#30241a', '#3e3022']}.items():
    RAMPS[k] = [hx(c) for c in v]

M, SB, TB, HW, FB = 40, 22, 20, 160, 30          # margin, side band, top band, back wall face, front band (px)


def R_(x, y, x0, y0, x1, y1):
    return (x >= x0) & (x < x1) & (y >= y0) & (y < y1)


# ---------------------------------------------------------------- the room's shell
class Room:
    """a room: a floor Wt x Dt tiles, with an optional alcove (a recess in the back wall: x0, x1 in tiles, depth in tiles),
    windows on the back wall, a door and windows in the front band; walls of the given ramps"""

    def __init__(self, Wt, Dt, wall='wallp', wainscot='wainsc', floor='floor', alcove=None, back_windows=(),
                 front_door=None, front_windows=(), wall_door=None, seed=0, wallpaper=True, board=14):
        self.Wt, self.Dt, self.alcove = Wt, Dt, alcove
        A = alcove[2] if alcove else 0
        self.A = A
        self.W = 2 * M + 2 * SB + Wt * T
        self.H = M + TB + HW + int((Dt + A) * T) + FB + M
        self.fx0 = M + SB
        self.fy0 = M + TB + HW + int(A * T)          # the main floor's top (the back wall's foot)
        self.wall, self.wainscot, self.floor, self.seed = wall, wainscot, floor, seed
        self.back_windows, self.front_door, self.front_windows, self.wall_door = back_windows, front_door, front_windows, wall_door
        self.wallpaper = wallpaper
        self.board = board
        self.worn = None
        self.wornmat = 'floorW'                                     # paler raw wood than the paint
        self.seglen = 90
        self.fbot = self.fy0 + Dt * T

    def px(self, tx, ty):
        return int(self.fx0 + tx * T), int(self.fy0 + ty * T)

    def floor_top(self, X):
        """the floor's top edge (px) at column X"""
        if self.alcove and self.fx0 + self.alcove[0] * T <= X < self.fx0 + self.alcove[1] * T:
            return self.fy0 - int(self.alcove[2] * T)
        return self.fy0

    def draw(self, night=False):
        W, H = self.W, self.H
        S = Sprite(W, H)
        x, y = S.grid()
        fx0, fx1 = self.fx0, self.fx0 + self.Wt * T
        fbot = self.fy0 + self.Dt * T
        top = np.vectorize(self.floor_top)(np.arange(W) + .5)[None, :].repeat(H, 0)
        floor = (x >= fx0) & (x < fx1) & (y >= top) & (y < fbot)
        # the floor: boards running across, 14 px, each its own tone, butt joints staggered, nails, a knot now and then
        BH = self.board
        bi = ((y - 0) // BH).astype(int)
        off = (hash2(bi, np.zeros_like(bi), self.seed + 1) * 140).astype(int)
        seg = ((x + off) // (self.seglen + (hash2(bi, np.ones_like(bi), self.seed + 2) * self.seglen * .8).astype(int))).astype(int)
        tone = hash2(bi, seg, self.seed + 3)
        st = np.where(tone > .8, 4, 3)
        st = np.where(tone < .12, 2, st)
        by = (y % BH)
        st = np.where((by < 1.5) & (tone > .5), np.minimum(st + 1, 5), st)
        st = np.where(by >= BH - 1, 1, st)
        jx = ((x + off) % (self.seglen + (hash2(bi, np.ones_like(bi), self.seed + 2) * self.seglen * .8).astype(int))) < 1.2
        st = np.where(jx & (by < BH - 1), 1, st)
        S.put(floor, self.floor, st)
        if self.worn is not None:                                   # bare wood where the feet go: the paint worn off
            d = self.worn(x, y)                                     # 0 on the lane's line, 1 at its edge
            grain = hash2(((x + off) // 22).astype(int), (y // 2).astype(int), self.seed + 9)   # wear breaks along the grain
            lane = floor & (grain < np.clip(1.35 - d, 0, 1)) & (st > 1)
            S.put(lane, self.wornmat, np.clip(st, 2, 4))
        nails = floor & (((x + off) % 90 > 3) & ((x + off) % 90 < 5)) & (by > BH // 2 - 1) & (by < BH // 2 + 1)
        S.put(nails, self.floor, 1)
        # the back wall's face above each column's floor top: wallpaper or boards, a picture rail, the wainscot, skirting
        face = (x >= fx0) & (x < fx1) & (y >= top - HW) & (y < top)
        rel = (y - (top - HW))
        if self.wallpaper:
            stripe = ((x // 22) % 2 == 0)
            motif = ((((x % 22) - 11) ** 2 + (((y + (x // 22 % 2) * 11) % 22) - 11) ** 2) < 6)
            wst = np.where(stripe, 3, 4)
            wst = np.where(motif, 2, wst)
        else:
            bxl = (x % 18)
            wst = np.where(bxl < 2, 4, np.where(bxl >= 17, 1, 3))
        stain = vnoise(W, H, 60, self.seed + 5, wrap=False) > .66                  # water stains, faded patches
        wst = np.where(stain & (wst > 1), wst - 1, wst)
        S.put(face & (rel < HW - 52), self.wall, wst)
        S.put(face & (rel >= HW - 58) & (rel < HW - 52), 'trim', np.where(rel < HW - 56, 4, 2))    # the chair rail
        wsc = face & (rel >= HW - 52) & (rel < HW - 8)
        bead = (x % 14)
        S.put(wsc, self.wainscot, np.where(bead < 2, 4, np.where(bead >= 13, 1, 3)))
        S.put(face & (rel >= HW - 8), self.wainscot, np.where(rel < HW - 6, 4, 2))                # skirting
        S.put(face & (rel >= HW - 1), 'band', 1)                                                  # the contact line
        # the alcove's side walls seen from above, as thin bands where the back wall steps
        if self.alcove:
            for ex in (fx0 + self.alcove[0] * T, fx0 + self.alcove[1] * T):
                m = R_(x, y, ex - 5, self.fy0 - HW - int(self.alcove[2] * T) - TB, ex + 5, self.fy0)
                if ex == fx0:
                    continue
                S.put(m, 'band', np.where(x < ex - 3, 4, 2))
        # bands: the top band over the back wall, the side bands, the front band
        topband = (x >= fx0 - SB) & (x < fx1 + SB) & (y >= top - HW - TB) & (y < top - HW)
        S.put(topband, 'band', np.where(y >= top - HW - 3, 4, 2))
        for (bx0, bx1) in ((fx0 - SB, fx0), (fx1, fx1 + SB)):
            sb = R_(x, y, bx0, M, bx1, fbot + FB) & (y >= top - HW - TB)
            S.put(sb, 'band', np.where((x >= bx1 - 3) & (bx0 < fx0) | (x < bx0 + 3) & (bx0 >= fx1), 4, 2))
        fb = R_(x, y, fx0 - SB, fbot, fx1 + SB, fbot + FB)
        S.put(fb, 'band', np.where(y < fbot + 3, 4, 2))
        # back windows: frame, four panes, a sill, curtains; day glass bright with a branch outside, night deep blue
        self.win_rects = []
        for (wx, ww, curtain) in self.back_windows:
            X0 = int(fx0 + wx * T - ww / 2)
            X1 = X0 + ww
            col_top = self.floor_top(X0 + 1)
            Y0, Y1 = col_top - HW + 26, col_top - HW + 98
            S.put(R_(x, y, X0 - 6, Y0 - 6, X1 + 6, Y1 + 6), 'trim', np.where(y < Y0 - 3, 4, 3))
            g = R_(x, y, X0, Y0, X1, Y1)
            if night:
                S.put(g, 'glass', np.where((x - X0) + (y - Y0) < 16, 3, 1))
            else:
                gd = ((y - Y0) / (Y1 - Y0))
                S.put(g, 'lit', np.where(gd < .45, 5, 4))
                branch = g & (np.abs((y - Y0) - 30 - (x - X0) * .25 - 6 * np.sin((x - X0) * .12)) < 1.6)
                S.put(branch, 'bark', 1)
            if curtain == 'shop':          # a shop window: six panes, a blind half drawn, no curtains
                for k in (1, 2):
                    S.put(R_(x, y, X0 + k * (X1 - X0) // 3 - 2, Y0, X0 + k * (X1 - X0) // 3 + 2, Y1), 'trim', 3)
                S.put(R_(x, y, X0, (Y0 + Y1) // 2 - 2, X1, (Y0 + Y1) // 2 + 2), 'trim', 3)
                S.put(R_(x, y, X0, Y0, X1, Y0 + 22), 'canvas', np.where(y < Y0 + 20, 4, 2))
                S.put(R_(x, y, (X0 + X1) // 2 - 3, Y0 + 22, (X0 + X1) // 2 + 3, Y0 + 26), 'brass', 4)
                curtain = None
            else:
                S.put(R_(x, y, (X0 + X1) // 2 - 2, Y0, (X0 + X1) // 2 + 2, Y1) | R_(x, y, X0, (Y0 + Y1) // 2 - 2, X1, (Y0 + Y1) // 2 + 2), 'trim', 3)
            S.put(R_(x, y, X0 - 10, Y1 + 4, X1 + 10, Y1 + 10), 'trim', np.where(y < Y1 + 6, 5, 2))    # the sill
            if curtain:
                for (cx0, cx1) in ((X0 - 10, X0 + 10), (X1 - 10, X1 + 10)):
                    c = R_(x, y, cx0, Y0 - 10, cx1, Y1 + 8)
                    S.put(c, curtain, np.where(((x - cx0) % 6) < 2, 4, np.where(((x - cx0) % 6) > 4, 2, 3)))
                S.put(R_(x, y, X0 - 14, Y0 - 13, X1 + 14, Y0 - 10), 'brass', 4)
            self.win_rects.append((X0, Y0, X1, Y1))
        # a doorway in the back wall (the store's stair goes up through it)
        if self.wall_door:
            dx0, dw = self.wall_door
            X0 = int(fx0 + dx0 * T)
            col_top = self.floor_top(X0 + 1)
            S.put(R_(x, y, X0 - 6, col_top - 128, X0 + dw + 6, col_top), 'trim', np.where(x < X0 - 3, 4, 3))
            S.put(R_(x, y, X0, col_top - 122, X0 + dw, col_top), 'band', 0)
        # the front door: a gap in the front band, a threshold, the porch's light beyond by day
        self.door_rect = None
        if self.front_door is not None:
            dcx, dw = self.front_door
            X0 = int(fx0 + dcx * T - dw / 2)
            S.put(R_(x, y, X0, fbot, X0 + dw, fbot + FB), self.floor, 2 if night else 4)
            S.put(R_(x, y, X0 - 4, fbot, X0, fbot + FB) | R_(x, y, X0 + dw, fbot, X0 + dw + 4, fbot + FB), 'trim', 3)
            S.put(R_(x, y, X0, fbot, X0 + dw, fbot + 4), 'stone', 3)
            self.door_rect = (X0, fbot, X0 + dw, fbot + FB)
        # windows in the front band: the glass seen edge-on as a slot, the sill inside it
        self.front_win = []
        for (wcx, ww) in self.front_windows:
            X0 = int(fx0 + wcx * T - ww / 2)
            S.put(R_(x, y, X0, fbot + 8, X0 + ww, fbot + 18), 'glass' if night else 'lit', 1 if night else 4)
            S.put(R_(x, y, X0 - 6, fbot - 2, X0 + ww + 6, fbot + 8), 'trim', np.where(y < fbot + 1, 5, 4))
            self.front_win.append((X0, fbot, X0 + ww))
        S.outline(lit_step=None, only=floor | face)
        self.floor_mask = floor
        self.face_mask = face
        self.fbot = fbot
        return S


# ---------------------------------------------------------------- composing a room
class Scene:
    def __init__(self, room, night=False):
        self.room = room
        self.night = night
        self.items = []          # (sort y, x, y, image, name, foot rect (x0, y0, x1, y1) or None)
        self.decals = []
        self.lights = []         # (x, y, radius, strength, colour)
        self.glows = []          # (x, y, colour, strength, radius)

    def add(self, S, meta, x, y, name='', foot=None, sort=None, over=None):
        Wd, Ht, AX, AY = meta
        im = S.image() if hasattr(S, 'image') else S
        x0, y0 = int(round(x - AX)), int(round(y - AY))
        self.items.append((y if sort is None else sort, x0, y0, im, name, foot))
        return x0, y0

    def add_img(self, im, x0, y0, sort, name=''):
        self.items.append((sort, int(x0), int(y0), im, name, None))

    def decal(self, S, meta, x, y):
        Wd, Ht, AX, AY = meta
        im = S.image() if hasattr(S, 'image') else S
        self.decals.append((int(x - AX), int(y - AY), im))

    def compose(self):
        R = self.room
        shell = R.draw(self.night)
        base = shell.image()
        bg = Image.new('RGBA', base.size, (0, 0, 0, 255))
        bg.alpha_composite(base)
        for (x0, y0, im) in self.decals:
            bg.alpha_composite(im, (int(x0), int(y0)))
        occ = np.zeros((R.H, R.W), bool)
        for (sy, x0, y0, im, name, foot) in sorted(self.items, key=lambda t: t[0]):
            cx0, cy0 = max(0, int(x0)), max(0, int(y0))
            crop = im.crop((cx0 - int(x0), cy0 - int(y0), min(im.width, R.W - int(x0)), min(im.height, R.H - int(y0))))
            bg.alpha_composite(crop, (cx0, cy0))
        self.img = np.asarray(bg.convert('RGB')).astype(np.float32) / 255
        return self.img


def light(sc, mode):
    """day: window light falling down and to the right onto the floor, warm; the door's light; the corners a little dark.
    night (lamp-lit): the room in a dark blue ambient, warm pools round every lamp and the stove, windows deep blue"""
    R = sc.room
    a = sc.img
    H_, W_ = a.shape[:2]
    ys, xs = np.mgrid[0:H_, 0:W_].astype(np.float32)
    inside = R.floor_mask | R.face_mask
    if mode == 'day':
        amb = np.array([.98, .95, .9], np.float32)
        L = np.zeros((H_, W_), np.float32)
        for (X0, Y0, X1, Y1) in R.win_rects:
            foot = R.floor_top((X0 + X1) / 2)
            v = ys - foot
            u = xs - (X0 + (v * .55))
            pool = (u > -4) & (u < (X1 - X0) + 8) & (v > 0) & (v < 190)
            bars = (np.abs(u - (X1 - X0) / 2) < 3) | (np.abs(v - 95) < 4)                    # the glazing bars' shadow
            k = np.clip(1 - v / 190, 0, 1) * pool * np.where(bars, .25, 1)
            L += nd.gaussian_filter(k.astype(np.float32), 2.5) * .6
            L += (((xs > X0) & (xs < X1) & (ys > Y0) & (ys < Y1)) * .4)
        if R.door_rect:
            X0, Y0, X1, Y1 = R.door_rect
            v = Y0 - ys
            pool = (xs > X0 - 10 + v * .2) & (xs < X1 + 10 + v * .2) & (v > 0) & (v < 140)
            L += nd.gaussian_filter((pool * np.clip(1 - v / 140, 0, 1)).astype(np.float32), 8) * .35
        d_wall = nd.distance_transform_edt(R.floor_mask)
        ao = np.clip(d_wall / 60, 0, 1) * .14 + .86
        ao = np.where(R.floor_mask, ao, 1)
        out = a * amb * ao[..., None] * (1 + L[..., None] * np.array([.9, .8, .55]))
    else:
        amb = np.array([.17, .18, .29], np.float32)
        FALL = [(0, 1), (.08, .92), (.18, .72), (.3, .5), (.45, .3), (.6, .16), (.75, .07), (.9, .02), (1, 0)]
        L = np.zeros((H_, W_, 3), np.float32)
        for (lx, ly, r, s, col) in sc.lights:
            u = np.sqrt(((xs - lx) / r) ** 2 + ((ys - ly) / (r * .8)) ** 2)
            f = np.interp(u, [p[0] for p in FALL], [p[1] for p in FALL]) * s
            L += f[..., None] * (np.array(col, np.float32) / 255)
        out = a * (amb + L * 1.25)
        for (X0, Y0, X1, Y1) in R.win_rects:                     # moonlight at the windows, cool and faint
            foot = R.floor_top((X0 + X1) / 2)
            v = ys - foot
            u = xs - (X0 + v * .55)
            pool = (u > -4) & (u < (X1 - X0) + 8) & (v > 0) & (v < 150)
            k = nd.gaussian_filter((pool * np.clip(1 - v / 150, 0, 1)).astype(np.float32), 6)
            out += a * k[..., None] * np.array([.12, .16, .3])
    out = np.where(inside[..., None] | (a.sum(-1) > 0)[..., None], out, 0)
    G = np.zeros((H_, W_, 3), np.float32)
    for (gx, gy, col, s, r) in (sc.glows if mode == 'night' else []):
        x0, x1, y0, y1 = max(0, int(gx - r * 3)), min(W_, int(gx + r * 3) + 1), max(0, int(gy - r * 3)), min(H_, int(gy + r * 3) + 1)
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        d2 = ((xx - gx) ** 2 + (yy - gy) ** 2) / (r * r)
        G[y0:y1, x0:x1] += (np.exp(-d2) * s)[..., None] * (np.array(col, np.float32) / 255)
    out = out + G
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))


# ---------------------------------------------------------------- the player: standing, sitting, lying
def frame(look, pose, facing):
    return Image.open(os.path.join(STYLE2, f'{look}_{pose}_{facing}.png')).convert('RGBA')


HIP = 99          # the frame's hip row (the belt)
FEET = 121


def standing(sc, look, facing, x, y, name='player'):
    im = frame(look, 'idle', facing)
    sc.add_img(im, x - im.width // 2, y - FEET, y, name)
    sh = Image.fromarray(soft_ellipse(40, 12, 20, 6, 16, 4, a=.5), 'RGBA')
    sc.decals.append((int(x - 20), int(y - 6), sh))


def jeans_colours(im):
    a = np.asarray(im)
    row = a[108]
    cols = [tuple(c[:3]) for c in row if c[3] > 0]
    from collections import Counter
    c = Counter(cols).most_common(3)
    base = np.array(c[0][0], np.float32)
    shoe = np.array([tuple(p[:3]) for p in a[118] if p[3] > 0][len([p for p in a[118] if p[3] > 0]) // 2], np.float32)
    return base, shoe


def sitter(look, facing, seat_info, chair_meta):
    """an RGBA image of the player sitting, the same size as the seat's canvas, to draw over it (then the seat's
    over-layer for a seat facing away). The hips go on the seat line; the shins hang in front of the seat"""
    Wd, Ht, AX, AY = chair_meta
    F = AY
    sy, hx = seat_info['seat_y'], seat_info['hip_x']
    fac = {'S': 'S', 'N': 'N', 'E': 'E', 'W': 'W'}[facing]
    im = frame(look, 'idle', fac)
    a = np.asarray(im).copy()
    out = np.zeros((Ht + 110, Wd + 80, 4), np.uint8)
    ox, oy = 40, 90                  # the out canvas's offset over the seat's canvas
    torso = a[:HIP + 5].copy()
    if facing in ('S', 'N'):
        torso = a[:105].copy()
    dy = int(sy - HIP) + oy
    dx = int(hx - im.width / 2) + ox
    if facing == 'S':
        # the thighs come toward us, so they are only a short band; the shins hang from the knee, short; the feet dangle
        th = np.repeat(a[105:106], 3, axis=0)
        legs = a[111:FEET + 1]
        stack = np.concatenate([torso, th, legs], 0)
        out[dy:dy + stack.shape[0], dx:dx + stack.shape[1]] = np.where(stack[..., 3:4] > 0, stack, out[dy:dy + stack.shape[0], dx:dx + stack.shape[1]])
    elif facing == 'N':
        out[dy:dy + torso.shape[0], dx:dx + torso.shape[1]] = np.where(torso[..., 3:4] > 0, torso, out[dy:dy + torso.shape[0], dx:dx + torso.shape[1]])
    else:
        t = torso
        out[dy:dy + t.shape[0], dx:dx + t.shape[1]] = np.where(t[..., 3:4] > 0, t, out[dy:dy + t.shape[0], dx:dx + t.shape[1]])
        jb, shoe = jeans_colours(im)
        sgn = 1 if facing == 'E' else -1
        hipx = int(hx + ox + (3 if facing == 'E' else -3))
        hy = int(sy + oy)
        knee_x = hipx + sgn * 18
        for xx in range(min(hipx, knee_x) - 4, max(hipx, knee_x) + 2):      # the thigh, sloping a little to the knee
            t_ = abs(xx - hipx) / 18
            yc = hy + int(round(2 * t_))
            half = 5 - int(round(1.2 * t_))                                   # it tapers from the hip to the knee
            for yy in range(yc - half, yc + half):
                c = jb * (1.18 if yy < yc - half + 2 else (.72 if yy > yc + half - 3 else 1))
                out[yy, xx, :3] = np.clip(c, 0, 255)
                out[yy, xx, 3] = 255
        for yy in range(hy - 2, hy + 8):                                     # the knee, round
            for xx in range(knee_x - 5, knee_x + 6):
                if ((xx - knee_x) / 5.5) ** 2 + ((yy - hy - 3) / 5) ** 2 <= 1:
                    out[yy, xx, :3] = np.clip(jb * (1.15 if yy < hy + 1 else 1), 0, 255)
                    out[yy, xx, 3] = 255
        floor_y = int(F + oy - 3)
        for yy in range(hy + 3, floor_y - 4):                                # the shin, angled back a little
            back = int(round(-sgn * 3 * (yy - hy) / max(1, floor_y - hy)))
            for xx in range(knee_x - 4 + back, knee_x + 4 + back):
                c = jb * (1.15 if (xx - knee_x - back) * sgn < -2 else (.75 if (xx - knee_x - back) * sgn > 1 else 1))
                out[yy, xx, :3] = np.clip(c, 0, 255)
                out[yy, xx, 3] = 255
        knee_x += -sgn * 3
        for yy in range(floor_y - 5, floor_y):                                # the shoe, pointing forward
            for xx in range(knee_x - 5 if sgn > 0 else knee_x - 9, knee_x + 9 if sgn > 0 else knee_x + 5):
                out[yy, xx, :3] = shoe if yy < floor_y - 1 else shoe * .4
                out[yy, xx, 3] = 255
        m = out[..., 3] > 0
        e = m & ~nd.binary_erosion(m, border_value=0)
        legs_zone = np.zeros_like(m)
        legs_zone[hy - 5:, :] = True
        out[e & legs_zone, :3] = (out[e & legs_zone, :3] * .35).astype(np.uint8)
    return Image.fromarray(out, 'RGBA'), (ox, oy)


def sleeper_head(look):
    """the player's head off the idle frame, eyes shut, for lying in bed"""
    im = frame(look, 'idle', 'S')
    a = np.asarray(im).copy()[30:86]
    rgb = a[..., :3].astype(int)
    eye = (rgb[..., 2] > rgb[..., 0] + 20) & (a[..., 3] > 0)
    skin = np.array([236, 170, 130], np.uint8)
    ys_, xs_ = np.where(eye)
    a[eye, :3] = skin
    if len(ys_):
        yb = ys_.max()
        for x_ in set(xs_):
            a[yb, x_, :3] = (60, 30, 24)
    return Image.fromarray(a, 'RGBA')


# ---------------------------------------------------------------- the scenes
def seat_with_sitter(sc, piece, look, x, y, name='seat'):
    """place a seat and the player sitting in it (the seat's over-layer, for a seat facing away, drawn over the sitter)"""
    S, meta, info = piece
    x0, y0 = sc.add(S, meta, x, y, name)
    sim, (ox, oy) = sitter(look, info['facing'], info, meta)
    sc.add_img(sim, x0 - ox, y0 - oy, y + .1, 'sitter')
    if info.get('over') is not None:
        sc.add_img(info['over'].image(), x0, y0, y + .2, 'over')
    return x0, y0


def loose_board(room, tx, ty):
    """one floorboard sprung: the whole board a step lighter than its neighbours with a nail head at each end, its right
    end lifted so its end grain shows, a dark gap under the lifted end and a sliver of shadow along its lower edge"""
    x0, y0 = room.px(tx, ty)
    BH = room.board
    y0 = int(y0 // BH * BH)
    L = 120
    S = Sprite(L + 12, BH + 14)
    x, y = S.grid()
    lift = np.clip((x - L * .55) / (L * .45), 0, 1) * 6
    board = (x < L) & (y >= 4 - lift) & (y < 4 + BH - 1 - lift)
    S.put(board, room.floor, np.where(y < 6 - lift, 5, 4))
    S.put(R_(x, y, 4, 4 + BH // 2, 7, 4 + BH // 2 + 2), 'iron', 2)
    S.put(R_(x, y, L - 10, 4 + BH // 2 - 6, L - 7, 4 + BH // 2 - 4), 'iron', 2)
    end = R_(x, y, L, 4 - 6, L + 4, 4 + BH - 1 - 6)
    S.put(end, 'wood', 3)
    gap = (x > L * .55) & (x < L + 4) & (y >= 4 + BH - 1 - lift) & (y < 4 + BH)
    S.put(gap, 'band', 0)
    S.put((x < L * .55) & (y == 4 + BH - 1), 'band', 1)
    S.outline(lit_step=None, only=end | gap)
    return S, (L + 12, BH + 14, 0, 0), (x0, y0 - 4)


def farmhouse(night=False, look='m_tee_swept'):
    room = Room(11, 7, wall='wallp', wainscot='wainsc', floor='floorF', alcove=(0, 3, 1.25),
                back_windows=[(6.2, 96, 'curtain')], front_door=(8.4, 74), front_windows=[(4.0, 92)], seed=3)
    sc = Scene(room, night)
    P = room.px
    # the bed nook: the bed made, his side turned down, a nightstand with a book left open, a photo over it
    S, meta, info = I.bed(5, W=112, L=136)
    ax_top = room.fy0 - int(1.25 * T)
    sc.add(S, meta, P(1.45, 0)[0], ax_top - 40 + meta[1] - 4, 'bed')
    S, meta, _ = I.nightstand(2)
    sc.add(S, meta, P(2.55, 0)[0], ax_top + 58, 'nightstand')
    S, meta, _ = I.frame_pic(1, kind='couple')
    sc.add(S, meta, P(1.45, 0)[0], ax_top - 104, 'photo', sort=-5)
    # the back wall: coat hooks (his hook empty), the window over the yard, the pantry shelves, the stove and its pipe
    S, meta, _ = I.coat_hooks(1, coats=('canvas', None, 'cloth'))
    sc.add(S, meta, P(4.25, 0)[0], room.fy0 - 38, 'hooks', sort=-5)
    S, meta, _ = I.calendar(1)
    sc.add(S, meta, P(7.25, 0)[0], room.fy0 - 84, 'calendar', sort=-5)
    S, meta, _ = I.shelves(4, w=112, h=176)
    sc.add(S, meta, P(8.2, 0)[0], room.fy0 + 14, 'shelves')
    S, meta, info = I.stove(1, night=night)
    sx0, sy0 = sc.add(S, meta, P(10.0, 0)[0], room.fy0 + 40, 'stove')
    sc.stove_fire = (sx0 + info['fire'][0], sy0 + info['fire'][1])
    S, meta, _ = I.woodbox(3)
    sc.add(S, meta, P(9.0, 2.4)[0], P(0, 2.4)[1], 'woodbox')
    S, meta, _ = I.dog_bed(1)
    sc.add(S, meta, P(10.25, 2.75)[0], P(0, 2.75)[1], 'dogbed')
    # the table group on the braided rug: the order book open by a cold cup, the funeral card, a jar of flowers going over
    S, meta, _ = I.braided_rug(2, w=280, h=150)
    sc.decal(S, meta, P(5.5, 3.7)[0], P(0, 3.7)[1])
    S, meta, info = I.table(7, w=150, d=60)
    tx0, ty0 = sc.add(S, meta, P(5.5, 3.6)[0], P(0, 3.6)[1], 'table')
    for (pfn, dx, dy, nm) in ((I.order_book, -14, 30, 'book'), (I.cup, 30, 24, 'cup'), (I.card, 52, 44, 'card'), (I.jar_flowers, -54, 28, 'flowers')):
        S2, m2, _ = pfn(1)
        sc.add(S2, m2, tx0 + 75 + dx, ty0 + dy, nm, sort=P(0, 3.6)[1] + .5)
    S2, m2, info2 = I.candlestick(9, lit=night)
    cx0_, cy0_ = sc.add(S2, m2, tx0 + 75 + 56, ty0 + 30, 'candle', sort=P(0, 3.6)[1] + .6)
    candle = (cx0_ + info2['light'][0], cy0_ + info2['light'][1])
    sc.add(*I.chair(11, 'S')[:2], P(5.2, 2.75)[0], P(0, 2.75)[1], 'chair')
    sc.add(*I.chair(12, 'E')[:2], P(4.05, 3.5)[0], P(0, 3.5)[1], 'chair')
    sc.add(*I.chair(13, 'N')[:2], P(5.9, 4.35)[0], P(0, 4.35)[1], 'chair')
    c3 = I.chair(13, 'N')
    if c3[2]['over'] is not None:
        sc.add_img(c3[2]['over'].image(), P(5.9, 4.35)[0] - c3[1][2], P(0, 4.35)[1] - c3[1][3], P(0, 4.35)[1] + .2)
    # his armchair by the stove, worn to his shape, a lamp table and a pipe on it
    S, meta, info = I.armchair(4, 'S')
    sc.add(S, meta, P(8.5, 3.55)[0], P(0, 3.55)[1], 'armchair')
    # by the door: his boots, still muddy; the lamp on the sill of the window that faces the Acre
    S, meta, _ = I.boots(1)
    sc.add(S, meta, P(9.3, 6.75)[0], P(0, 6.75)[1], 'boots')
    S, meta, info = I.oil_lamp(1, lit=night, font_mat='jara', tall=6)
    lx0, ly0 = sc.add(S, meta, P(4.0, 7)[0], room.fbot + 4, 'lamp', sort=room.fbot + 50)
    flame = (lx0 + info['light'][0], ly0 + info['light'][1])
    S, meta, _ = I.jar_flowers(2)
    sc.add(S, meta, P(4.0, 7)[0] + 34, room.fbot + 4, 'sillflowers', sort=room.fbot + 50)
    # the loose floorboard by the bed
    S, meta, (bx, by) = loose_board(room, .4, 1.55)
    sc.decals.append((bx, by, S.image()))
    # more of the life of the room, in clusters along the walls: a trunk at the bed's foot, a rag rug by the bed, the lamp
    # table by his chair with his pipe, a basket of turnips and the broom and bucket by the door, a stool by the stove
    S, meta, _ = I.trunk_box(2)
    sc.add(S, meta, P(.95, 1.15)[0], P(0, 1.15)[1], 'trunk')
    S, meta, _ = I.small_rug(3, w=110, h=50)
    sc.decal(S, meta, P(2.4, .35)[0], P(0, .35)[1])
    S, meta, info = I.side_table(4, lamp=False, lit=False)
    sc.add(S, meta, P(9.45, 3.4)[0], P(0, 3.4)[1], 'sidetable')
    S, meta, _ = I.small_rug(5, w=150, h=60, mat='quilt')
    sc.decal(S, meta, P(8.4, 6.55)[0], P(0, 6.55)[1])
    S, meta, _ = I.broom_bucket(1)
    sc.add(S, meta, P(10.3, 6.6)[0], P(0, 6.6)[1], 'broom')
    S, meta, _ = I.basket(2)
    sc.add(S, meta, P(7.15, .55)[0], P(0, .55)[1], 'basket')
    S, meta, info = I.stool(6)
    sc.add(S, meta, P(3.55, 2.6)[0], P(0, 2.6)[1], 'stool')
    S, meta, _ = I.washstand(1)
    sc.add(S, meta, P(.7, 4.3)[0], P(0, 4.3)[1], 'washstand')
    S, meta, _ = I.small_rug(8, w=130, h=56, mat='quiltm')
    sc.decal(S, meta, P(2.3, 6.0)[0], P(0, 6.0)[1])
    sc.add(*I.chair(14, 'E')[:2], P(1.7, 6.2)[0], P(0, 6.2)[1], 'chair')
    S, meta, _ = I.sewing_basket(2)
    sc.add(S, meta, P(2.55, 6.35)[0], P(0, 6.35)[1], 'basket2')
    S, meta, _ = I.frame_pic(3, w=34, h=40, kind='dog')
    sc.add(S, meta, P(.75, 6.9)[0], P(0, 6.9)[1], 'photo2')
    standing(sc, look, 'S', P(6.9, 5.4)[0], P(0, 5.4)[1])
    if night:
        sc.lights += [(flame[0], flame[1], 600, 1.35, (255, 196, 128)), (sc.stove_fire[0], sc.stove_fire[1] + 20, 260, .75, (255, 130, 60)),
                      (candle[0], candle[1], 230, .55, (255, 200, 130))]
        sc.glows += [(candle[0], candle[1], (255, 220, 150), .8, 6)]
        sc.glows += [(flame[0], flame[1], (255, 220, 150), 1.0, 9), (sc.stove_fire[0], sc.stove_fire[1], (255, 140, 60), .6, 16)]
    sc.focal = flame
    sc.compose()
    return light(sc, 'night' if night else 'day'), sc


def store(night=False, look='m_tee_swept'):
    room = Room(16, 9, wall='storewall', wainscot='wainsc', floor='floorS', back_windows=[(9.2, 128, 'shop')], board=22,
                front_door=(4.0, 80), front_windows=[(1.6, 84), (7.6, 96), (11.6, 96)], wall_door=(13.3, 74), seed=8, wallpaper=False)
    room.seglen = 190
    # the lane the feet wore, door to counter, bending round the display tables' end
    lanepts = [room.px(*q) for q in ((4.0, 9.2), (4.0, 5.6), (4.5, 4.7), (7.2, 3.5))]

    def worn(x, y):
        d = np.full(x.shape, 1e9)
        for (ax, ay), (bx, by) in zip(lanepts, lanepts[1:]):
            vx, vy = bx - ax, by - ay
            t = np.clip(((x - ax) * vx + (y - ay) * vy) / float(vx * vx + vy * vy), 0, 1)
            d = np.minimum(d, np.hypot(x - ax - t * vx, y - ay - t * vy))
        return d / (40 + 10 * np.sin(y * .02))
    room.worn = worn
    sc = Scene(room, night)
    P = room.px
    for (fn, tx, sd) in ((I.can_shelf, 1.1, 20), (I.bin_unit, 3.0, 21), (I.tool_rail, 4.95, 22), (I.cloth_shelf, 6.75, 23)):
        S, meta, _ = fn(sd)
        sc.add(S, meta, P(tx, 0)[0], room.fy0 + 16, 'shelf')
    S, meta, _ = I.can_shelf(31)
    sc.add(S, meta, P(11.5, 0)[0], room.fy0 + 16, 'shelf')
    S, meta, _ = I.wall_clock(1)
    sc.add(S, meta, P(8.0, 0)[0], room.fy0 - 70, 'clock', sort=-5)
    # the stair up to the Coyles' rooms, along the right wall, into the doorway at the back
    S, meta, _ = I.stairs(steps=14, w=92, rise=28)
    sc.add(S, meta, P(14.05, 5.2)[0], P(0, 5.2)[1], 'stairs')
    # Caitlyn's counter: the till, the scales, the candy jars, a bell; Caitlyn behind it (a stand-in figure)
    cx_, cy_ = P(7.4, 3.3)
    S, meta, info = I.counter(2, w=320, d=56)
    kx0, ky0 = sc.add(S, meta, cx_, cy_, 'counter')
    im = frame('f_plaid_bob', 'idle', 'S')
    sc.add_img(im, cx_ - 48 - 30, ky0 + 22 - FEET, cy_ - 60, 'caitlyn')
    for (pfn, dx, dy) in ((I.till, -60, 40), (I.scales, 70, 40), (I.candy_jars, -128, 38)):
        S2, m2, _ = pfn(1)
        sc.add(S2, m2, kx0 + 160 + dx, ky0 + dy, 'goods', sort=cy_ + .5)
    S2, m2, _ = I.order_book(3)
    sc.add(S2, m2, kx0 + 160 + 20, ky0 + 36, 'ledger', sort=cy_ + .5)
    S2, m2, _ = I.framed_photo(1)                       # hers alone: her and her sister, by the till
    sc.add(S2, m2, kx0 + 160 - 112, ky0 + 34, 'herphoto', sort=cy_ + .5)
    # the floor: barrels, crates of apples, sacks of feed, display tables of produce, a bench by the window
    for (tx, ty, c) in [(1.0, 3.2, 'apple'), (1.1, 4.3, None)]:
        S, meta, _ = I.barrel(int(tx * 10 + ty), contents=c)
        sc.add(S, meta, P(tx, ty)[0], P(0, ty)[1], 'barrel')
    for (tx, ty) in [(11.3, 3.6), (12.4, 3.9)]:
        S, meta, _ = I.crate(int(tx * 10), apples=True)
        sc.add(S, meta, P(tx, ty)[0], P(0, ty)[1], 'crate')
    S, meta, _ = I.sacks(2, n=3)
    sc.add(S, meta, P(1.5, 5.9)[0], P(0, 5.9)[1], 'sacks')
    # the gathering corner: its own pot-bellied stove, two chairs turned to it
    S, meta, info = I.pot_stove(5, night=night)
    sx0, sy0 = sc.add(S, meta, P(12.3, 7.7)[0], P(0, 7.7)[1], 'stove2')
    sc.store_fire = (sx0 + info['fire'][0], sy0 + info['fire'][1])
    sc.add(*I.chair(41, 'E')[:2], P(11.2, 7.9)[0], P(0, 7.9)[1], 'chair')
    sc.add(*I.chair(42, 'W')[:2], P(13.4, 7.95)[0], P(0, 7.95)[1], 'chair')
    S, meta, _ = I.barrel(44)
    sc.add(S, meta, P(.9, 8.3)[0], P(0, 8.3)[1], 'barrel')
    for (tx, ty, g) in [(6.2, 6.6, ('apple', 'pumpkin', 'turnip')), (9.0, 6.9, ('pumpkin', 'apple'))]:
        S, meta, _ = I.display_table(int(tx * 7), w=170, goods=g)
        sc.add(S, meta, P(tx, ty)[0], P(0, ty)[1], 'display')
    S, meta, _ = I.bench(3, 'S', w=140)
    sc.add(S, meta, P(7.6, 8.75)[0], P(0, 8.75)[1], 'bench')
    # more of the store, in clusters: crates stacked by the stair's foot, a pickle barrel by the counter, sacks of feed,
    # baskets of produce, a broom, a rocking chair by the stove, a second display of jars
    for (tx, ty, sd) in [(14.5, 8.75, 61), (13.65, 8.85, 62), (4.55, 3.75, 63)]:
        S, meta, _ = I.crate(sd, apples=sd != 62)
        sc.add(S, meta, P(tx, ty)[0], P(0, ty)[1], 'crate')
    S, meta, _ = I.barrel(65, contents='jarg')
    sc.add(S, meta, P(4.3, 3.0)[0], P(0, 3.0)[1], 'barrel')
    for (tx, ty, c) in [(10.25, 3.3, 'turnip'), (10.7, 3.5, 'pumpkin'), (2.3, 6.9, 'apple')]:
        S, meta, _ = I.basket(int(tx * 10), contents=c)
        sc.add(S, meta, P(tx, ty)[0], P(0, ty)[1], 'basket')
    S, meta, _ = I.sacks(7, n=2)
    sc.add(S, meta, P(14.8, 7.5)[0], P(0, 7.5)[1], 'sacks')
    S, meta, _ = I.sacks(66, n=2)
    sc.add(S, meta, P(.95, 2.0)[0], P(0, 2.0)[1], 'sacks')
    # the corkboard of MISSING posters by the door
    S, meta, _ = I.corkboard(4)
    sc.add(S, meta, P(2.3, 8.5)[0], P(0, 8.5)[1], 'corkboard')
    # lamps everywhere (the store keeps them all lit in ch. 10)
    # the lamps: oil lamps on iron brackets on the back wall between the fixtures, and the big brass lamp on the counter,
    # which at night is the brightest thing in the room (no beams: nothing ruled across the picture)
    lamps = []
    for k, tx in enumerate((10.45, 12.75)):
        S, meta, info = I.bracket_lamp(k, lit=night)
        x0, y0 = sc.add(S, meta, P(tx, 0)[0] - 6, room.fy0 - 70, 'bracketlamp', sort=-4)
        lamps.append((x0 + info['light'][0], y0 + info['light'][1], False))
    S, meta, info = I.counter_lamp(1, lit=night)
    x0, y0 = sc.add(S, meta, kx0 + 160 + 108, ky0 + 26, 'counterlamp', sort=cy_ + .6)
    lamps.append((x0 + info['light'][0], y0 + info['light'][1], True))
    for (tx, ty) in ((6.2, 6.6), (9.0, 6.9)):                       # a small lamp at the back of each display table
        S, meta, info = I.oil_lamp(int(tx * 10), lit=night, font_mat='jarg' if tx < 7 else 'glass', shade='enamel' if tx > 7 else None)
        x0, y0 = sc.add(S, meta, P(tx, ty)[0] + 70, P(0, ty)[1] - 46, 'tablelamp', sort=P(0, ty)[1] + .5)
        lamps.append((x0 + info['light'][0], y0 + info['light'][1], False))
    standing(sc, look, 'N', P(6.4, 4.9)[0], P(0, 4.9)[1])
    if night:
        for (lx, ly, big) in lamps:
            if big:
                sc.lights.append((lx, ly + 30, 500, 1.4, (255, 196, 128)))
                sc.glows.append((lx, ly, (255, 226, 160), 1.2, 12))
            else:
                sc.lights.append((lx, ly + 40, 240, .5, (255, 186, 120)))
                sc.glows.append((lx, ly, (255, 210, 140), .6, 7))
    if night:
        sc.lights.append((sc.store_fire[0], sc.store_fire[1] + 20, 240, .7, (255, 130, 60)))
        sc.glows.append((sc.store_fire[0], sc.store_fire[1], (255, 140, 60), .6, 16))
    sc.focal = [l for l in lamps if l[2]][0][:2]
    sc.compose()
    # the back window's view: the corn, its tassels gold by day, dark against the night
    return light(sc, 'night' if night else 'day'), sc


# ---------------------------------------------------------------- the furniture sheet
def furniture_sheet(look='m_tee_swept'):
    from w1_plan import text
    rows = [
        [('chair S', I.chair(21, 'S')), ('chair N', I.chair(22, 'N')), ('chair E', I.chair(23, 'E')), ('chair W', I.chair(24, 'W')),
         ('armchair S', I.armchair(25, 'S')), ('armchair N', I.armchair(26, 'N')), ('armchair E', I.armchair(27, 'E')), ('armchair W', I.armchair(28, 'W')),
         ('sofa S', I.sofa(29, 'S')), ('sofa N', I.sofa(30, 'N'))],
        [('bench S', I.bench(31, 'S')), ('bench E', I.bench(32, 'E')), ('bed', I.bed(33, W=112, L=136)), ('table', I.table(34)),
         ('round table', I.table(35, w=100, d=60, round_=True)), ('stove', I.stove(36)), ('oil lamp', I.oil_lamp(37, True)),
         ('shelves', I.shelves(38)), ('crate', I.crate(39)), ('barrel', I.barrel(40, contents='apple')), ('stool', I.stool(41))],
    ]
    sit_row = [('sit: chair S', I.chair(51, 'S')), ('sit: chair N', I.chair(52, 'N')), ('sit: chair E', I.chair(53, 'E')),
               ('sit: chair W', I.chair(54, 'W')), ('sit: armchair S', I.armchair(55, 'S')), ('sit: armchair N', I.armchair(56, 'N')),
               ('sit: armchair E', I.armchair(57, 'E')), ('sit: armchair W', I.armchair(60, 'W'))]
    sit_row2 = [('sit: sofa S', I.sofa(58, 'S')), ('sit: sofa N', I.sofa(62, 'N')), ('sit: sofa E', I.sofa(63, 'E')),
                ('sit: sofa W', I.sofa(64, 'W')), ('sit: bench S', I.bench(59, 'S')), ('sit: bench E', I.bench(65, 'E')),
                ('sit: bench W', I.bench(66, 'W'))]
    rug = I.braided_rug(3, w=230, h=130)
    PAD = 30
    W = 2400
    out = Image.new('RGBA', (W, 1600), (24, 18, 14, 255))
    # a floor strip under each row, so the pieces stand on boards
    fl = Room(36, 2, seed=5)
    y = 60
    for row in rows + [sit_row, sit_row2]:
        Hrow = max(p[1][1][1] for p in row) + 40
        S0 = fl.draw()
        strip = S0.image().crop((fl.fx0, fl.fy0, fl.fx0 + W, fl.fy0 + 128))
        out.alpha_composite(strip.resize((W, 70)), (0, y + Hrow - 50))
        x = PAD
        for (lab, (S, meta, info)) in row:
            Wd, Ht, AX, AY = meta
            if x + Wd > W - 20:
                break
            im = S.image()
            fy = y + Hrow - 20
            out.alpha_composite(im, (x, fy - AY))
            if lab.startswith('sit'):
                sim, (ox, oy) = sitter(look, info['facing'], info, meta)
                out.alpha_composite(sim, (x - ox, fy - AY - oy))
                if lab in ('sit: sofa S', 'sit: sofa N'):
                    info2 = dict(info, hip_x=info['hip_x'] - 52)
                    sim2, _ = sitter('f_plaid_bob', info['facing'], info2, meta)
                    out.alpha_composite(sim2, (x - ox, fy - AY - oy))
                if info.get('over') is not None:
                    out.alpha_composite(info['over'].image(), (x, fy - AY))
            elif info.get('over') is not None:
                out.alpha_composite(info['over'].image(), (x, fy - AY))
            text(out, lab, x, y + Hrow + 4, (232, 220, 196), k=1, shadow=None)
            x += Wd + PAD
        y += Hrow + 70
    # lying in bed, the rug, and the player standing for scale
    S, meta, info = I.bed(61, W=112, L=136)
    bx, by = 1640, y - 200
    out.alpha_composite(S.image(), (bx, by))
    head = sleeper_head(look)
    out.alpha_composite(head, (bx + info['pillow'][0] - head.width // 2, by + info['pillow'][1] - 30))
    out.alpha_composite(info['over'].image(), (bx, by))
    text(out, 'lie: bed', bx, by + meta[1] + 4, (232, 220, 196), k=1, shadow=None)
    S, meta, _ = rug
    out.alpha_composite(S.image(), (1800, y - 170))
    text(out, 'braided rug', 1800, y - 34, (232, 220, 196), k=1, shadow=None)
    pl = frame(look, 'idle', 'S')
    out.alpha_composite(pl, (2100, y - 200))
    text(out, 'player (88 px)', 2090, y - 60, (232, 220, 196), k=1, shadow=None)
    return out.crop((0, 0, W, y + 30)).convert('RGB')


# ---------------------------------------------------------------- the checks
def checks(scenes, out):
    """automated checks: scale against the player, outlines, palettes, lanes to everything you use, clutter density, the
    night's focal light, sitting, and nothing stamped"""
    lines, fails = [], 0

    def rec(ok, msg):
        nonlocal fails
        lines.append(('PASS ' if ok else 'FAIL ') + msg)
        fails += (not ok)
    PH = FEET - 33                     # the player's height in the frame (88 px)
    # 1. scale: every piece against the player, as the study sets it (fractions of the character's height)
    ch = I.chair(1, 'S')
    seat_h = ch[1][3] - ch[2]['seat_y']
    rec(.22 <= seat_h / PH <= .45, f'chair seat {seat_h} px over the floor = {seat_h / PH:.2f} of the player (0.22-0.45)')
    tb = I.table(1)
    top_h = tb[1][3] - tb[2]['top_y'][1]
    rec(.3 <= top_h / PH <= .55, f'table top {top_h} px = {top_h / PH:.2f} of the player (0.30-0.55)')
    co = I.counter(1)
    c_h = co[1][3] - co[2]['top'][1]
    rec(.45 <= c_h / PH <= .75, f'counter front {c_h} px = {c_h / PH:.2f} of the player (0.45-0.75)')
    bd = I.bed(1, W=112, L=136)
    rec(1.2 <= bd[1][1] / PH <= 2.4, f'bed {bd[1][1]} px long on screen = {bd[1][1] / PH:.2f} players (1.2-2.4, foreshortened)')
    rec(2.3 <= HW / T <= 3.0, f'back wall face {HW} px = {HW / T:.2f} tiles (2.3-3.0)')
    sh = I.shelves(1)
    rec(1.6 <= sh[1][1] / PH <= 2.3, f'shelves {sh[1][1]} px tall = {sh[1][1] / PH:.2f} players (1.6-2.3)')
    # 2. outlines and palettes: every piece's silhouette edge in its darkest steps; colours per piece under the cap
    pieces = {'chair': I.chair(1), 'armchair': I.armchair(1), 'sofa': I.sofa(1), 'bench': I.bench(1), 'bed': bd, 'table': tb,
              'stove': I.stove(1), 'lamp': I.oil_lamp(1), 'shelves': sh, 'crate': I.crate(1), 'barrel': I.barrel(1),
              'counter': co, 'till': I.till(1), 'corkboard': I.corkboard(1), 'stairs': I.stairs(), 'dog bed': I.dog_bed(1)}
    for nm, (S, meta, info) in pieces.items():
        A = S.alpha()
        e = A & ~nd.binary_erosion(A, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]), border_value=0)
        dark = (S.st[e] <= 1).mean() if e.any() else 0
        rgba = S.rgba()
        ncol = len(set(map(tuple, rgba[A][:, :3])))
        rec(dark >= .9 and ncol <= 64, f'{nm}: outline {dark * 100:.0f}% darkest steps, {ncol} colours (<= 64)')
    # 3. sitting: the sitter's hips land on the seat line for every facing
    for fac in ('S', 'N', 'E', 'W'):
        S, meta, info = I.chair(3, fac)
        sim, (ox, oy) = sitter('m_tee_swept', fac, info, meta)
        a = np.asarray(sim)[..., 3] > 0
        rows = np.where(a.any(1))[0]
        hip_row = info['seat_y'] + oy
        rec(rows.min() < hip_row < rows.max(), f'sit on chair {fac}: hips at row {info["seat_y"]} of the seat, the figure spans it')
    # 4. lanes, clutter and light, per room
    for (nm, sc) in scenes:
        R = sc.room
        cell = 16
        Hc, Wc = R.H // cell, R.W // cell
        free = np.zeros((Hc, Wc), bool)
        fm = R.floor_mask
        for j in range(Hc):
            for i in range(Wc):
                free[j, i] = fm[j * cell:(j + 1) * cell, i * cell:(i + 1) * cell].mean() > .9
        block = np.zeros_like(free)
        for (sy, x0, y0, im, name, foot) in sc.items:
            if name in ('player', 'sitter', 'over', 'hanglamp', 'caitlyn', 'photo', 'hooks', 'calendar', 'clock', 'book', 'cup', 'card',
                        'flowers', 'candle', 'goods', 'ledger', 'lamp', 'sillflowers'):
                continue
            a = np.asarray(im)[..., 3] > 0
            ys_, xs_ = np.where(a)
            if not len(ys_):
                continue
            fy = int(y0 + ys_.max())
            fx0, fx1 = int(x0 + xs_.min()), int(x0 + xs_.max())
            depth = 40 if name not in ('stairs',) else im.height - 20
            for j in range(max(0, (fy - depth) // cell), min(Hc, fy // cell + 1)):
                for i in range(max(0, fx0 // cell), min(Wc, fx1 // cell + 1)):
                    block[j, i] = True
        walk = free & ~block
        walk_agent = nd.binary_erosion(walk, iterations=1)                # a lane at least three cells (48 px) wide
        if R.door_rect:
            X0, Y0, X1, Y1 = R.door_rect
            start = ((Y0 - 20) // cell, (X0 + X1) // 2 // cell)
        else:
            start = (Hc - 3, Wc // 2)
        lab, n = nd.label(walk_agent)
        comp = lab[start] if lab[start] else lab[nd.distance_transform_edt(lab == 0, return_indices=True)[1][0][start], nd.distance_transform_edt(lab == 0, return_indices=True)[1][1][start]]
        reach = lab == comp
        unreached = []
        uses = [it for it in sc.items if it[4] in ('bed', 'stove', 'table', 'armchair', 'shelves', 'counter', 'corkboard', 'stairs', 'chair', 'stove2', 'display', 'woodbox', 'trunk')]
        for (sy, x0, y0, im, name, foot) in uses:
            a = np.asarray(im)[..., 3] > 0
            ys_, xs_ = np.where(a)
            fy, fx0, fx1 = int(y0 + ys_.max()), int(x0 + xs_.min()), int(x0 + xs_.max())
            near = np.zeros_like(reach)
            near[max(0, (fy - 60) // cell):min(Hc, (fy + 40) // cell), max(0, (fx0 - 40) // cell):min(Wc, (fx1 + 40) // cell)] = True
            if not (near & reach).any():
                unreached.append(name)
        rec(not unreached, f'{nm}: a lane 48 px wide from the door reaches everything you use' + (f' (not: {sorted(set(unreached))})' if unreached else ''))
        n_obj = len([it for it in sc.items if it[4] not in ('player', 'sitter', 'over', 'caitlyn')]) + len(sc.decals)
        tiles = R.floor_mask.sum() / (T * T)
        rec(1 / 4 <= n_obj / tiles <= 1 / 1, f'{nm}: {n_obj} things on {tiles:.0f} floor tiles = one per {tiles / n_obj:.1f} tiles (1-4)')
    for (nm, img, sc) in out:
        a = np.asarray(img).astype(np.float32).mean(-1)
        thr = np.percentile(a[a > 0], 99.5)
        ys_, xs_ = np.where(a >= thr)
        fx, fy = sc.focal
        d = np.hypot(xs_ - fx, ys_ - fy)
        lights = [(l[0], l[1]) for l in sc.lights]
        near_any = np.min([np.hypot(xs_ - lx, ys_ - ly) for (lx, ly) in lights], axis=0) if lights else d
        rec((near_any < 2.5 * T).mean() > .8, f'{nm}: the brightest 0.5% of the frame lies within 2.5 tiles of a lamp or the stove ({(near_any < 2.5 * T).mean() * 100:.0f}%)')
    # 5. nothing stamped: pieces of one kind in a room are not pixel-identical
    for (nm, sc) in scenes:
        seen, dup = {}, []
        for it in sc.items:
            if it[4] in ('player', 'sitter', 'over'):
                continue
            key = (it[4], np.asarray(it[3]).tobytes().__hash__())
            if key in seen:
                dup.append(it[4])
            seen[key] = 1
        rec(not dup, f'{nm}: no two pieces of a kind identical' + (f' (identical: {dup})' if dup else ''))
    lines.insert(0, f'{fails} FAIL, {len(lines) - fails} PASS')
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- TODAY: the game's own cabin room at 2x
def today_cabin(night=False, look='m_tee_swept'):
    objs = json.load(open(os.path.join(REPO2D, 'spr', 'lpc', 'objects.json')))
    furn = [['in_bed', 1.3, 2.6], ['in_shelf_books', 3.2, .62], ['in_clock', 4.3, .55], ['in_desk', 5.85, .95], ['in_stove', 7.9, .95],
            ['in_rug', 3.9, 4.1, 'flat'], ['in_table', 6.3, 3.5], ['in_chair', 5.2, 3.55], ['in_chair', 7.4, 3.55], ['in_cellar', 1.2, 5.4, 'flat'],
            ['in_mirror', 8.45, -.45, 'flat'], ['barrel', 8.4, 5.2]]

    def spr(name):
        nm = name + '_n' if night and (name + '_n') in objs else name
        m = objs[nm]
        return Image.open(os.path.join(REPO2D, m['src'])).convert('RGBA'), m
    shell, m = spr('room_cabin')
    side, top = m['side'], m['top']
    out = Image.new('RGBA', (shell.width, shell.height), (0, 0, 0, 255))
    out.alpha_composite(shell)
    items = []
    for f in furn:
        im, mm = spr(f[0])
        X, Y = side + f[1] * 32, top + f[2] * 32
        items.append((-1 if len(f) > 3 else Y, im, int(X - mm['ax']), int(Y - mm['ay'])))
    for (_, im, x, y) in sorted(items, key=lambda t: t[0]):
        out.alpha_composite(im, (x, y))
    big = out.resize((out.width * 2, out.height * 2), Image.NEAREST)
    pl = frame(look, 'idle', 'S')
    big.alpha_composite(pl, (int((side + 4.6 * 32) * 2 - 48), int((top + 4.9 * 32) * 2 - FEET)))
    return big.convert('RGB')


def main(out):
    os.makedirs(out, exist_ok=True)
    from w1_plan import text
    fd, scd = farmhouse(False)
    fn, scn = farmhouse(True)
    sd, ssd = store(False)
    sn, ssn = store(True)
    for nm, im in (('farmhouse_day', fd), ('farmhouse_night', fn), ('store_day', sd), ('store_night', sn)):
        im.save(os.path.join(out, nm + '.png'))
    furniture_sheet().save(os.path.join(out, 'furniture_sheet.png'))
    tdy, tnt = today_cabin(False), today_cabin(True)
    k = fd.height / tdy.height
    tdy = tdy.resize((int(tdy.width * k), fd.height), Image.NEAREST)
    tnt = tnt.resize((int(tnt.width * k), fd.height), Image.NEAREST)
    s = Image.new('RGB', (tdy.width + fd.width + 30, fd.height * 2 + 70), (18, 14, 12))
    s.paste(tdy, (0, 30)); s.paste(fd, (tdy.width + 30, 30))
    s.paste(tnt, (0, fd.height + 60)); s.paste(fn, (tdy.width + 30, fd.height + 60))
    text(s, "TODAY: the game's cabin room (its own art at 2x), day and night", 8, 10, (240, 226, 196), k=1, shadow=None)
    text(s, 'NEW: the farmhouse in the new story, same scale and player', tdy.width + 38, 10, (240, 226, 196), k=1, shadow=None)
    s.save(os.path.join(out, 'farmhouse_today_vs_new.png'))
    rep = checks([('farmhouse', scd), ('store', ssd)], [('farmhouse night', fn, scn), ('store night', sn, ssn)])
    open(os.path.join(out, 'check.txt'), 'w').write(rep)
    print(rep)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'judge', 'interiors_i0'))
