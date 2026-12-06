"""house2x: the farmhouse exterior ('cabin', 236x187 at 1x -> 472x374, anchor 236,356) at the 2x standard, run down.

The same house as today's (its identity is kept: hip roof, centre dormer, chimney on the right, clapboard, two windows, the
green door under a porch roof, a stone foundation), redrawn in the code-drawn ("math") method approved for buildings, with
the lessons for buildings: the roof is the biggest mass, lit by its planes (the left hip a step lighter, the right hip dark),
quiet in the middle with its detail at the eaves, hips and rakes; neglect read from the outline first (a sagging eave, a
lifted shingle) and from materials (missing shingles over grey battens, peeled paint in big flat patches, boards over a
window, moss where water sits, rain stains under the sills); every eave casts a solid shadow onto the wall in the wall's
own dark steps.
"""
import math
import numpy as np
from wk import Sprite, RAMPS, hx, poly, ellipse, step_of, ell_normal, bright, soft_ellipse
from scipy import ndimage as nd

RAMPS['trim'] = [hx(c) for c in ['#16120e', '#34302a', '#5a5448', '#7e7666', '#9e9480', '#bcb096']]   # old off-white
RAMPS['lit'] = [hx(c) for c in ['#3a1c0c', '#8a4a18', '#c87a2c', '#eea848', '#fcd27a', '#fff0c0']]    # a lit window (night)
RAMPS['siding'] = RAMPS['paint']
RAMPS['board'] = [hx(c) for c in ['#141218', '#28262c', '#3e3c42', '#55535a', '#6e6b6e', '#8e8984']]    # weathered grey boards
RAMPS['slate'] = [hx(c) for c in ['#0e0c10', '#1a1820', '#28262e', '#36343c', '#48464e', '#625e64']]    # old dark shingles
RAMPS['paper'] = [hx(c) for c in ['#2a2418', '#5a5038', '#8a7c58', '#b0a27a', '#ccbe94', '#e0d4ac']]


def rect(x, y, x0, y0, x1, y1):
    return (x >= x0) & (x < x1) & (y >= y0) & (y < y1)


class House:
    W, H, AX, AY = 472, 374, 236, 356

    def __init__(self, night=False):
        self.night = night
        S = self.S = Sprite(self.W, self.H)
        self.x, self.y = S.grid()
        self.glow = []      # (x, y, r) lights for the night pass

    # ------------------------------------------------------------ walls
    def walls(self):
        S, x, y = self.S, self.x, self.y
        X0, X1, Y0, Y1 = 44, 428, 206, 346
        wall = rect(x, y, X0, Y0, X1, Y1)
        # clapboard: 8 px boards, each with a lit lip on top, a body, a shade row and a dark seam under it
        by = ((y - Y0) % 8).astype(int)
        st = np.where(by == 0, 4, np.where(by >= 6, 2, 3))
        st = np.where(by == 7, 1, st)
        S.put(wall, 'paint', st)
        # butt joints, staggered, few: a dark 1 px cut with a lit pixel left of it
        rng = np.random.RandomState(7)
        for row in range((Y1 - Y0) // 8):
            yy = Y0 + row * 8
            for k in range(2):
                jx = int(X0 + 30 + rng.rand() * (X1 - X0 - 60))
                if rng.rand() < .30:
                    for d in range(1, 7):
                        S.px(jx, yy + d, 'paint', 1, lock=False)
                        S.px(jx - 1, yy + d, 'paint', 4 if d < 6 else 2, lock=False)
        # peeled paint: big flat patches over 2-4 boards with staggered ends, the grey wood under the paint
        for (px0, row0, rows, lens) in [(66, 3, 3, [38, 52, 30]), (300, 9, 4, [26, 44, 50, 22]), (150, 13, 2, [34, 20]),
                                         (380, 2, 2, [22, 34])]:
            for i in range(rows):
                yy = Y0 + (row0 + i) * 8
                x0 = px0 + (i * 7) % 13 - 4
                m = rect(x, y, x0, yy, x0 + lens[i], yy + 8)
                S.put(m & wall, 'wood', np.where(by == 0, 4, np.where(by >= 6, 2, 3)) * 1 + 0)
                S.st[m & wall & (by == 7)] = 1
                # the paint's broken edge: a lit lip of paint at the patch's left end
                S.put(m & wall & (x < x0 + 1), 'paint', 4)
        # corner boards (trim), lit on the left
        for (cx0, cx1) in [(X0, X0 + 8), (X1 - 8, X1)]:
            m = rect(x, y, cx0, Y0, cx1, Y1)
            S.put(m, 'trim', np.where(x < cx0 + 2, 4, np.where(x >= cx1 - 2, 2, 3)))
        self.wall = wall
        self.WX0, self.WX1, self.WY0, self.WY1 = X0, X1, Y0, Y1

    def foundation(self):
        S, x, y = self.S, self.x, self.y
        Y0, Y1 = 344, 366
        rng = np.random.RandomState(3)
        m_all = rect(x, y, 38, Y0, 434, Y1)
        S.put(m_all, 'stone', 1)
        for row, (ya, yb) in enumerate([(Y0, Y0 + 11), (Y0 + 11, Y1)]):
            xx = 38 + (row * 9)
            while xx < 434:
                w = int(14 + rng.rand() * 16)
                xb = min(434, xx + w)
                m = rect(x, y, xx + 1, ya + 1, xb - 1, yb - 1)
                tone = [2, 3, 3, 4][int(rng.rand() * 4)]
                st = np.full(x.shape, tone, np.int8)
                st[(y < ya + 2)] = min(5, tone + 1)
                st[(x >= xb - 3)] = max(1, tone - 1)
                st[(y >= yb - 2)] = max(1, tone - 1)
                S.put(m, 'stone', st)
                xx = xb
        # moss clumps at the foot, along the shaded courses
        for (cx, cy, rx, ry) in [(70, 361, 12, 4), (140, 362, 8, 3), (318, 360, 14, 5), (400, 362, 10, 4), (420, 352, 6, 4)]:
            mm = ellipse(x, y, cx, cy, rx, ry) & m_all
            S.put(mm, 'moss', np.where(y < cy - 1, 4, 3))

    # ------------------------------------------------------------ roof
    def roof(self):
        S, x, y = self.S, self.x, self.y
        EY, RY = 214, 80                  # eave line, ridge line
        EL, ER, RL, RR = 18, 454, 134, 362
        sag = np.clip((x - 360) / 94, 0, 1) ** 1.6 * 5     # the right end of the eave sags 5 px
        yy = y - sag
        outline = poly(x, yy, [(EL, EY), (RL, RY), (RR, RY), (ER, EY), (ER, EY + 7), (EL, EY + 7)])
        front = poly(x, yy, [(EL, EY), (RL, RY), (RR, RY), (ER, EY)])
        lhip = poly(x, yy, [(EL, EY), (RL, RY), (EL + 92, EY)])
        rhip = poly(x, yy, [(RR, RY), (ER, EY), (ER - 86, EY)])
        fascia = outline & ~front
        # planes: the front mid, one block-shaped lighter step at its upper left; the left hip a step lighter; the right hip dark
        st = np.full(x.shape, 3, np.int8)
        st[front & (x < 250) & (yy < 150) & (x - RL < (150 - yy) * 1.2 + 80)] = 3
        st[lhip] = 4
        st[rhip] = 2
        # courses: rows of shingles 10 px tall parallel to the eave; a dark line under each course, quiet middles
        cy = ((EY - yy) % 10)
        st = np.where(front & (cy >= 9), np.maximum(1, st - 1), st)
        S.put(front, 'roof', st)
        # shingle joints only near the edges (eaves, hips and the ridge), staggered by course; the middles stay quiet, with
        # the odd weathered shingle a step darker
        near = nd.distance_transform_edt(front) < 22
        rng = np.random.RandomState(11)
        for c in range(0, 14):
            yb = EY - c * 10
            xx = EL + (c * 7) % 17
            while xx < ER:
                w = 12 + int(rng.rand() * 12)
                x_a, xx = xx, xx + w
                dark = rng.rand() < .10
                for d in range(1, 10):
                    for xi in range(x_a, min(xx, self.W)):
                        py = int(yb - d + sag[0, xi])
                        if not (0 <= py < self.H and front[py, xi]):
                            continue
                        if dark and d < 9:
                            S.px(xi, py, 'roof', max(1, S.st[py, xi] - 1), lock=False)
                    py = int(yb - d + sag[0, min(self.W - 1, xx)])
                    if 0 <= xx < self.W and 0 <= py < self.H and front[py, xx] and near[py, xx] and d < 9:
                        S.px(xx, py, 'roof', max(1, S.st[py, xx] - 1), lock=False)
                        if d == 1 and xx - 1 >= 0 and front[py, xx - 1]:
                            S.px(xx - 1, py, 'roof', min(5, S.st[py, xx - 1] + 1), lock=False)
        # hip lines: a lit ridge cap down the left hip, a dark one down the right
        for (ax_, ay_, bx_, by_, s_) in [(RL, RY, EL, EY, 5), (RR, RY, ER, EY, 1)]:
            n = int(max(abs(bx_ - ax_), abs(by_ - ay_)))
            for k in range(n):
                t = k / n
                px_, py_ = ax_ + (bx_ - ax_) * t, ay_ + (by_ - ay_) * t
                for dx in (0, 1):
                    xi = int(round(px_)) + dx
                    yi = int(round(py_ + sag[0, min(self.W - 1, xi)]))
                    if 0 <= xi < self.W and 0 <= yi < self.H:
                        S.px(xi, yi, 'roof', s_ if dx == 0 else 3, lock=False)
        # the ridge cap: a lit band
        S.put(rect(x, yy, RL, RY - 3, RR, RY + 1), 'roof', 4)
        S.put(rect(x, yy, RL, RY + 1, RR, RY + 3), 'roof', 2)
        # the eave's underside and fascia: dark, its lit lower lip
        S.put(fascia, 'wood', np.where((y - sag) >= EY + 5, 2, 1))
        # a cast shadow from the eave onto the wall: 3 rows in the wall's darkest steps, then a step lighter, then one more
        for k in range(8):
            row = (np.round(EY + 7 + sag).astype(int) + k)
            m = (y == row) & self.wall
            if k < 3:
                S.st[m] = 1
            elif k < 6:
                S.st[m] = np.minimum(S.st[m], 2)
        self.front, self.rhip, self.sag = front, rhip, sag
        self.EY, self.RY, self.EL, self.ER, self.RL, self.RR = EY, RY, EL, ER, RL, RR

    def roof_damage(self):
        """missing shingles over grey battens, a lifted shingle past the ridge, moss along the eaves"""
        S, x, y = self.S, self.x, self.y
        yy = y - self.sag
        # a hole: dark plum loft with two lit grey battens across it, its upper shingle edge casting a dark line
        hole = poly(x, yy, [(286, 150), (318, 148), (322, 168), (300, 172), (284, 166)])
        S.put(hole, 'roof', 0)
        for bty in (155, 164):
            S.put(hole & (np.abs(yy - bty) < 1.5), 'wood', np.where(yy < bty, 4, 2))
        rim = nd.binary_dilation(hole, iterations=2) & ~hole & self.front
        S.st[rim & (yy < 160)] = 1
        S.st[rim & (yy >= 160)] = 4
        # a second, smaller gap on the left hip
        hole2 = poly(x, yy, [(92, 182), (110, 181), (112, 190), (94, 192)])
        S.put(hole2, 'roof', 0)
        S.put(hole2 & (np.abs(yy - 186) < 1.2), 'wood', 3)
        # a shingle lifted past the ridge line (the outline breaks)
        S.put(poly(x, y, [(206, 79), (222, 70), (226, 74), (211, 82)]), 'roof', 4)
        S.put(poly(x, y, [(211, 82), (226, 74), (227, 77), (213, 84)]), 'roof', 1)
        # moss: lumpy clumps along the lowest courses (where water sits), round the dormer's foot and the chimney's; each lit
        # on its top left with a shaded underside
        from nature2x import clump
        rng = np.random.RandomState(5)
        spots = [(40, 6, 4), (78, 9, 3.5), (150, 7, 3.5), (196, 12, 4.5), (272, 10, 4), (330, 8, 3.5), (404, 9, 4), (436, 6, 3)]
        for (cx, rx, ry) in spots:
            cy = self.EY - ry - 1 + self.sag[0, int(cx)]
            clump(S, cx, cy, rx * 1.6, ry * 1.2, 'moss', bias=.1, seed=int(cx), leaf=(2.6, 2.0), gap=3.2, clip=self.front)
        for (cx, cy, rx, ry) in [(214, 194, 13, 4.5), (260, 195, 10, 4), (318, 127, 7, 3.5), (366, 129, 7, 3.5)]:
            clump(S, cx, cy, rx, ry, 'moss', bias=.1, seed=int(cx + cy), leaf=(2.6, 2.0), gap=3.2, clip=self.front)

    def chimney(self):
        S, x, y = self.S, self.x, self.y
        X0, X1, Y0, Y1 = 322, 362, 66, 126
        m = rect(x, y, X0, Y0, X1, Y1)
        S.put(m, 'brick', 3)
        # brick courses 6 px, offset by half a brick each row; lit left, dark right face
        row = ((y - Y0) // 6).astype(int)
        bx_ = ((x - X0 + (row % 2) * 6) % 12).astype(int)
        st = np.where(((y - Y0) % 6) == 5, 1, np.where(bx_ == 11, 1, np.where(((y - Y0) % 6) == 0, 4, 3)))
        st = np.where(x >= X1 - 10, np.maximum(1, st - 1), st)
        st = np.where(x < X0 + 3, np.minimum(5, st + 1), st)
        S.put(m, 'brick', st)
        # a missing brick
        S.put(rect(x, y, 330, 96, 341, 101), 'brick', 0)
        # the cap: a stone slab wider than the stack, soot round the flue
        S.put(rect(x, y, X0 - 4, Y0 - 6, X1 + 4, Y0), 'stone', np.where(y < Y0 - 4, 4, np.where(x > X1 - 4, 2, 3)))
        S.put(rect(x, y, 330, Y0 - 9, 354, Y0 - 6), 'stone', 1)
        S.put(rect(x, y, X0, Y0, X1, Y0 + 5) & (np.abs(x - 342) < 12), 'brick', 1)
        # the stack's shadow on the roof (down and right)
        sh = poly(x, y - self.sag, [(X1, 100), (X1 + 18, 112), (X1 + 18, 132), (X1, 126)]) & self.front
        S.st[sh] = np.maximum(1, S.st[sh] - 1)
        self.glow.append(('smoke', 342, Y0 - 10))

    def dormer(self):
        S, x, y = self.S, self.x, self.y
        cx = 236
        body = rect(x, y, cx - 30, 132, cx + 30, 198)
        S.put(body, 'paint', np.where(((y - 132) % 8) == 7, 1, np.where(((y - 132) % 8) == 0, 4, 3)))
        S.put(body & (x >= cx + 24), 'paint', 2)
        # its little gable roof, lit left, dark right, with a sagging rake
        gl = poly(x, y, [(cx - 40, 140), (cx, 102), (cx, 110), (cx - 32, 142)])
        gr = poly(x, y, [(cx, 102), (cx + 40, 140), (cx + 32, 142), (cx, 110)])
        S.put(gl, 'roof', np.where(((x + y) % 9) == 0, 3, 4))
        S.put(gr, 'roof', np.where(((x - y) % 9) == 0, 1, 2))
        S.put(poly(x, y, [(cx - 32, 142), (cx, 110), (cx + 32, 142)]) & ~gl & ~gr, 'trim', 3)
        tri = poly(x, y, [(cx - 26, 138), (cx, 114), (cx + 26, 138)])
        S.put(tri, 'paint', 2)
        # the window: frame, dark glass, and boarded half up (a board nailed across, tilted, split at its end)
        self.window(cx - 17, 146, 34, 38, boards=[(cx - 24, 158, cx + 24, 168, 6)], crack=True)
        # its eave shadow
        S.st[body & (y < 150) & (y > 142)] = np.minimum(S.st[body & (y < 150) & (y > 142)], 1)

    # ------------------------------------------------------------ openings
    FRAME = 'trim'

    def window(self, X, Y, w, h, boards=(), crack=False, curtain=None):
        S, x, y = self.S, self.x, self.y
        fr = rect(x, y, X - 5, Y - 5, X + w + 5, Y + h + 5)
        S.put(fr, self.FRAME, np.where((x < X - 2) | (y < Y - 2), 4, np.where((x >= X + w + 2) | (y >= Y + h + 2), 2, 3)))
        gl = rect(x, y, X, Y, X + w, Y + h)
        # dark glass by day: a deep body, a cool reflected sky block high on the left (one shape, not stripes)
        st = np.full(x.shape, 2, np.int8)
        st[(y < Y + h * .45)] = 3
        refl = gl & ((x - X) + (y - Y) * .9 < w * .55) & ((x - X) + (y - Y) * .9 > w * .25)
        st[refl] = 4
        S.put(gl, 'lit' if self.night else 'glass', st if not self.night else np.where(y < Y + h * .5, 4, 3))
        if self.night:
            self.glow.append(('window', X + w / 2, Y + h / 2, w, h))
        if curtain:
            side, depth = curtain
            cm = gl & ((x < X + depth) if side == 'L' else (x >= X + w - depth))
            torn = gl & (x < X + depth + 6) & (x >= X + depth) & (y < Y + h * .35) if side == 'L' else np.zeros_like(gl)
            torn = torn | (gl & (x >= X + w - depth - 5) & (x < X + w - depth) & (y > Y + h * .55)) if side == 'R' else torn
            S.put(cm | torn, 'curtain', np.where(((x - X) % 4) == 0, 1, 2))
        # muntins: a cross, the trim's mid
        S.put(gl & ((np.abs(x - (X + w / 2)) < 1.5) | (np.abs(y - (Y + h / 2)) < 1.5)), self.FRAME, 3)
        # the sill: a lit ledge wider than the frame, with a shadow under it on the wall
        S.put(rect(x, y, X - 8, Y + h + 5, X + w + 8, Y + h + 9), self.FRAME, np.where(y < Y + h + 7, 4, 2))
        sh = rect(x, y, X - 7, Y + h + 9, X + w + 9, Y + h + 12) & self.wall
        S.st[sh] = 1
        # rain stains running down from the sill, one step darker, 1-2 px wide
        for sx_, ln in [(X + 3, 16), (X + w - 6, 22), (X + w * .5, 10)]:
            m = rect(x, y, int(sx_), Y + h + 12, int(sx_) + 2, Y + h + 12 + ln) & self.wall
            S.st[m] = np.maximum(1, S.st[m] - 1)
        if crack:
            pts = [(X + w * .7, Y + 2), (X + w * .6, Y + h * .3), (X + w * .75, Y + h * .45), (X + w * .62, Y + h * .7)]
            for i in range(len(pts) - 1):
                (x0, y0), (x1, y1) = pts[i], pts[i + 1]
                n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
                for k in range(n + 1):
                    t = k / n
                    S.px(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t), 'lit' if self.night else 'glass', 5)
        for (bx0, by0, bx1, by1, bw) in boards:
            L = math.hypot(bx1 - bx0, by1 - by0)
            ux, uy = (bx1 - bx0) / L, (by1 - by0) / L
            sd = (x - bx0) * uy - (y - by0) * ux
            t = (x - bx0) * ux + (y - by0) * uy
            m = (np.abs(sd) <= bw / 2) & (t >= 0) & (t <= L)
            # split end: the last 6 px lose their lower half
            m &= ~((t > L - 6) & (sd > 0))
            S.put(m, 'wood', np.where(sd < -bw / 2 + 1.2, 4, np.where(sd > bw / 2 - 1.2, 1, 3)))
            for tn in (3.5, L - 9):
                nx_, ny_ = int(bx0 + ux * tn), int(by0 + uy * tn)
                S.px(nx_, ny_, 'iron', 4)
                S.px(nx_ + 1, ny_ + 1, 'iron', 1)

    def door_porch(self):
        S, x, y = self.S, self.x, self.y
        cx = 236
        DX0, DX1, DY0, DY1 = cx - 22, cx + 22, 250, 340
        # frame
        S.put(rect(x, y, DX0 - 6, DY0 - 6, DX1 + 6, DY1), 'trim', np.where(x < DX0 - 3, 4, np.where(x >= DX1 + 3, 2, 3)))
        # the door: dark green planks, worn to wood at its foot and edge, a 4-pane window, a brass knob
        d = rect(x, y, DX0, DY0, DX1, DY1)
        pl = ((x - DX0) % 11).astype(int)
        st = np.where(pl == 0, 1, np.where(pl == 1, 4, 3))
        st = np.where(x >= DX1 - 6, np.maximum(1, st - 1), st)
        S.put(d, 'door', st)
        worn = d & (((y > DY1 - 9) & (x > DX0 + 4) & (x < DX1 - 12)) | ((x < DX0 + 3) & (y > 300) & (y < 318)))
        S.put(worn, 'wood', np.where(y > DY1 - 3, 2, 3))
        S.put(d & (y >= DY1 - 2), 'wood', 1)
        dw = rect(x, y, DX0 + 9, DY0 + 10, DX1 - 9, DY0 + 30)
        S.put(dw, 'lit' if self.night else 'glass', np.where(self.night, 4, np.where(y < DY0 + 18, 3, 2)))
        S.put(dw & ((np.abs(x - cx) < 1) | (np.abs(y - (DY0 + 20)) < 1)), 'door', 1)
        S.put(rect(x, y, DX0 + 7, DY0 + 8, DX1 - 7, DY0 + 10) | rect(x, y, DX0 + 7, DY0 + 30, DX1 - 7, DY0 + 32), 'door', 2)
        for (kx, ky, s_) in [(DX1 - 9, 298, 4), (DX1 - 8, 298, 5), (DX1 - 9, 299, 3), (DX1 - 8, 299, 2), (DX1 - 9, 300, 1), (DX1 - 8, 300, 1)]:
            S.px(kx, ky, 'copper', s_)
        # the porch roof: a shed roof on two posts, mossy, casting its shadow on the door
        pr = poly(x, y, [(168, 222), (304, 222), (310, 236), (162, 236)])
        S.put(pr, 'roof', np.where(((y - 222) % 5) == 4, 2, np.where(x > 290, 2, 3)))
        S.put(rect(x, y, 162, 236, 310, 241), 'wood', np.where(y >= 239, 2, 1))
        mo = (ellipse(x, y, 190, 224, 16, 4) | ellipse(x, y, 268, 225, 13, 4) | ellipse(x, y, 236, 223, 9, 3)) & pr
        S.put(mo, 'moss', np.where(y < 223, 4, 3))
        sh = rect(x, y, DX0 - 6, 241, DX1 + 6, 252)
        S.st[sh & (S.mat >= 0)] = np.maximum(1, S.st[sh & (S.mat >= 0)] - 2)
        # posts
        for px0 in (170, 296):
            m = rect(x, y, px0, 241, px0 + 7, 346)
            S.put(m, 'trim', np.where(x < px0 + 2, 4, np.where(x >= px0 + 5, 2, 3)))
            S.put(rect(x, y, px0 - 1, 340, px0 + 8, 346), 'trim', 2)
        # the railing between each post and the door frame: a top rail and balusters, one broken
        for (ra, rb) in [(177, DX0 - 6), (DX1 + 6, 296)]:
            S.put(rect(x, y, ra, 306, rb, 310), 'trim', np.where(y < 307, 4, 2))
            for bx in range(ra + 4, rb - 2, 7):
                if ra < 200 and abs(bx - (ra + 18)) < 2:
                    S.put(rect(x, y, bx, 322, bx + 3, 338), 'trim', 3)      # the broken one: only its foot stands
                    S.put(rect(x, y, bx + 1, 319, bx + 3, 322), 'trim', 2)
                    continue
                S.put(rect(x, y, bx, 310, bx + 3, 338), 'trim', np.where(x == bx, 4, np.where(x == bx + 2, 2, 3)))
        # the deck and the steps (wood), the step's lit nose and dark riser
        S.put(rect(x, y, 164, 338, 308, 346), 'wood', np.where(y < 340, 4, np.where(((x - 164) % 13) == 0, 1, 3)))
        for i, (sx0, sx1, sy0) in enumerate([(196, 276, 346), (190, 282, 356)]):
            S.put(rect(x, y, sx0, sy0, sx1, sy0 + 10), 'wood', np.where(y < sy0 + 3, 4, np.where(y >= sy0 + 8, 1, 2)))
            S.put(rect(x, y, sx0, sy0, sx0 + 2, sy0 + 10) | rect(x, y, sx1 - 2, sy0, sx1, sy0 + 10), 'wood', 1)
        # the wall lantern by the door (iron cage, glass; lit at night)
        L0x, L0y = DX1 + 18, 262
        S.put(rect(x, y, L0x, L0y, L0x + 10, L0y + 16), 'iron', 1)
        S.put(rect(x, y, L0x + 2, L0y + 3, L0x + 8, L0y + 13), 'lit' if self.night else 'glass', 4 if self.night else 3)
        S.put(rect(x, y, L0x - 1, L0y - 3, L0x + 11, L0y), 'iron', np.where(x < L0x + 3, 4, 2))
        S.put(rect(x, y, L0x + 4, L0y - 7, L0x + 6, L0y - 3), 'iron', 2)
        if self.night:
            self.glow.append(('lamp', L0x + 5, L0y + 8))

    def ivy(self):
        """ivy up the left corner board to the eave, turning russet in autumn; leaves in small 3-lobe clusters"""
        S, x, y = self.S, self.x, self.y
        rng = np.random.RandomState(9)
        pts = []
        px_, py_ = 52.0, 344.0
        while py_ > 214:
            pts.append((px_, py_))
            px_ += math.sin(py_ * .07) * 1.8 + (rng.rand() - .5) * 1.2
            py_ -= 2.2
        for (vx, vy) in pts:
            S.px(int(vx), int(vy), 'bark', 2, lock=False)
            S.px(int(vx), int(vy) + 1, 'bark', 2, lock=False)
        from nature2x import clump
        for i, (vx, vy) in enumerate(pts[::3]):
            side = 1 if i % 2 else -1
            lx, ly = vx + side * (3 + rng.rand() * 3), vy - rng.rand() * 3
            mat = 'olive' if (vy > 250 or rng.rand() < .5) else 'russet'
            r = 4.5 + rng.rand() * 2.5 if vy > 236 else 3.5
            clump(S, lx, ly, r, r * .8, mat, bias=-.02, seed=i + 40, leaf=(2.4, 1.9), gap=2.8)

    # ------------------------------------------------------------ build
    def build(self):
        self.walls()
        self.foundation()
        self.roof()
        self.chimney()
        self.roof_damage()
        self.dormer()
        self.window(98, 236, 46, 52, curtain=('L', 10))
        self.window(328, 236, 46, 52, boards=[(318, 246, 382, 274, 7), (322, 282, 384, 252, 7)], crack=True)
        self.door_porch()
        self.ivy()
        S = self.S
        S.under.append((soft_ellipse(self.W, self.H, self.AX + 14, 364, 230, 12, a=.45, hard=.8), 0, 0))
        S.melt(3, mats=['moss', 'paint', 'wood', 'roof'])
        S.outline()
        return S


class Shack(House):
    FRAME = 'board'
    """Grandpa's cabin as the farm starts ('cabin_s0', 191x164 at 1x -> 382x328, anchor 191,310): a side-gabled shack of grey
    boards under dark shingles, a hole in the roof, the left window boarded, the right one broken, claw marks in the door and
    the note nailed to it, a little porch roof on two posts, a stone foundation with weeds"""
    W, H, AX, AY = 382, 328, 191, 310

    def walls(self):
        S, x, y = self.S, self.x, self.y
        X0, X1, Y0, Y1 = 44, 340, 168, 298
        wall = rect(x, y, X0, Y0, X1, Y1)
        by = ((y - Y0) % 9).astype(int)
        st = np.where(by == 0, 4, np.where(by >= 7, 2, 3))
        st = np.where(by == 8, 1, st)
        S.put(wall, 'board', st)
        rng = np.random.RandomState(17)
        # boards of different ages: a few whole boards a step darker (replaced, or wet), one sprung at its end, one gone
        for (row, xa, xb, d) in [(2, 60, 150, -1), (6, 250, 336, -1), (9, 48, 120, -1), (11, 270, 330, 1)]:
            yy = Y0 + row * 9
            m = rect(x, y, xa, yy, xb, yy + 9) & wall
            S.st[m] = np.clip(S.st[m] + d, 1, 5)
        gone = rect(x, y, 112, Y0 + 13 * 9 + 1, 150, Y0 + 13 * 9 + 8)
        S.put(gone, 'board', 0)
        S.put(rect(x, y, 112, Y0 + 13 * 9 + 1, 150, Y0 + 13 * 9 + 3), 'board', 1)
        for row in range((Y1 - Y0) // 9):
            yy = Y0 + row * 9
            jx = int(X0 + 20 + rng.rand() * (X1 - X0 - 40))
            if rng.rand() < .45:
                for d in range(1, 8):
                    S.px(jx, yy + d, 'board', 1, lock=False)
                    S.px(jx - 1, yy + d, 'board', 4, lock=False)
        # rot and damp: the lowest two courses a step darker, moss in clumps along the foot
        low = wall & (y >= Y1 - 16)
        S.st[low] = np.maximum(1, S.st[low] - 1)
        for (cx, cy, rx, ry) in [(70, Y1 - 3, 16, 4), (196, Y1 - 2, 10, 3), (318, Y1 - 4, 14, 5)]:
            mm = ellipse(x, y, cx, cy, rx, ry) & wall
            S.put(mm, 'moss', np.where(y < cy - 1, 4, 3))
        for (cx0, cx1) in [(X0, X0 + 9), (X1 - 9, X1)]:
            m = rect(x, y, cx0, Y0, cx1, Y1)
            S.put(m, 'board', np.where(x < cx0 + 2, 5, np.where(x >= cx1 - 3, 1, 3)))
        self.wall = wall

    def foundation(self):
        S, x, y = self.S, self.x, self.y
        Y0, Y1 = 296, 318
        rng = np.random.RandomState(3)
        m_all = rect(x, y, 36, Y0, 348, Y1)
        S.put(m_all, 'stone', 1)
        for row, (ya, yb) in enumerate([(Y0, Y0 + 11), (Y0 + 11, Y1)]):
            xx = 36 + (row * 9)
            while xx < 348:
                w = int(14 + rng.rand() * 16)
                xb = min(348, xx + w)
                m = rect(x, y, xx + 1, ya + 1, xb - 1, yb - 1)
                tone = [2, 3, 3, 4][int(rng.rand() * 4)]
                st = np.full(x.shape, tone, np.int8)
                st[(y < ya + 2)] = min(5, tone + 1)
                st[(x >= xb - 3)] = max(1, tone - 1)
                st[(y >= yb - 2)] = max(1, tone - 1)
                S.put(m, 'stone', st)
                xx = xb
        # weeds up the foundation (the shack's own), and a missing stone
        S.put(rect(x, y, 300, Y0 + 12, 318, Y1 - 1), 'stone', 0)
        from nature2x import clump
        for (cx, cy, rx, ry) in [(52, 314, 12, 7), (112, 315, 9, 5), (276, 314, 11, 6), (336, 313, 9, 6)]:
            clump(S, cx, cy, rx, ry, 'moss', bias=-.05, seed=int(cx), leaf=(2.0, 3.2), gap=3.0, tilt=.15)

    def roof(self):
        S, x, y = self.S, self.x, self.y
        EY, RY = 184, 78
        X0, X1 = 20, 360
        # the right end sags 3 px (the whole plane, eave and ridge), and the eave is uneven (+-1 px along its length)
        sag = np.round(3.0 * np.clip((x - 220) / 140, 0, 1) ** 1.4 * (.55 + .45 * np.clip((y - RY) / (EY - RY), 0, 1))
                       + np.where(np.abs(y - EY) < 12, np.round(np.sin(x * .09) * .7 + np.sin(x * .23 + 1) * .5), 0))
        sag = sag + np.round(3.0 * np.exp(-((x - 190) / 62.0) ** 2) * np.clip((RY + 40 - y) / 40, 0, 1))
        yy = y - sag
        main = rect(x, yy, X0, RY, X1, EY)
        S.put(main, 'slate', 3)
        # the right bay is its own lower section, a step darker and sagging more
        right = rect(x, yy, 294, RY + 6, X1, EY + 4)
        # courses 10 px: a dark line under each, quiet middles; joints near the eaves, the rakes and the ridge
        c = ((EY - yy) % 10)
        st = np.where(c >= 9, 1, 3)
        S.put(main | right, 'slate', st)
        # one block-shaped lighter step on the upper left of the plane (the light), nothing banded
        # one lit block at the upper left, its right edge stepping with the courses (no straight split)
        course = ((EY - yy) // 10).astype(int)
        blk = main & (c < 9) & (yy < 136) & (x < 96 + 7 * (course % 3) + 2 * (course - 5))
        S.st[blk] = 4
        near = nd.distance_transform_edt(main | right) < 20
        rng = np.random.RandomState(21)
        for k in range(11):
            yb = EY - k * 10
            xx = X0 + (k * 9) % 19
            while xx < X1:
                w = 12 + int(rng.rand() * 12)
                xa, xx = xx, xx + w
                for d in range(1, 9):
                    py = int(round(yb - d + sag[int(max(0, min(self.H - 1, yb - d))), min(self.W - 1, xx)]))
                    if 0 <= xx < self.W and 0 <= py < self.H and (main | right)[py, xx] and near[py, xx]:
                        S.px(xx, py, 'slate', 1, lock=False)
                if rng.rand() < .09:
                    m = (main | right) & (x >= xa) & (x < xx) & (yy > yb - 9) & (yy <= yb - 1)
                    S.st[m] = np.maximum(1, S.st[m] - 1)
        # ridge cap, lit; rake boards at the gable ends; the eave's dark underside
        S.put(rect(x, yy, X0, RY - 4, X1 - 66, RY), 'slate', np.where(y < RY - 2, 5, 4))
        S.put(rect(x, y, 294, RY + 2, X1, RY + 6), 'slate', 3)
        for (ra, rb) in [(X0 - 2, X0 + 4), (X1 - 4, X1 + 2)]:
            S.put(rect(x, yy, ra, RY - 4, rb, EY + 6), 'slate', np.where(x < ra + 2, 4, 1))
        S.put(rect(x, yy, X0 - 2, EY, X1 + 2, EY + 6), 'wood', np.where(yy >= EY + 4, 2, 1))
        S.put(rect(x, y, 294, EY + 4, X1 + 2, EY + 10), 'wood', np.where(y >= EY + 8, 2, 1))
        # the eave's shadow on the wall
        for k in range(8):
            m = (y == EY + 6 + k) & self.wall
            S.st[m] = 1 if k < 3 else np.minimum(S.st[m], 2) if k < 6 else S.st[m]
        self.front = main | right
        self.sag = np.zeros_like(x)
        self.EY = EY

    def roof_damage(self):
        S, x, y = self.S, self.x, self.y
        hole = poly(x, y, [(230, 110), (238, 104), (241, 109), (249, 100), (254, 107), (262, 103), (264, 109), (275, 106),
                           (271, 115), (278, 121), (268, 124), (270, 132), (258, 128), (252, 135), (247, 127), (236, 131),
                           (238, 122), (229, 118)])
        S.put(hole, 'slate', 0)
        for (bty, bx0, bx1) in [(113, 236, 274), (125, 240, 268)]:
            S.put(hole & (np.abs(y - bty) < 1.5) & (x > bx0) & (x < bx1), 'wood', np.where(y < bty, 4, 2))
        rim = nd.binary_dilation(hole, iterations=2) & ~hole & self.front
        S.st[rim & (y < 120)] = 1
        S.st[rim & (y >= 120)] = 4
        # the lifted shingle past the ridge line, and a broken one hanging at the eave
        S.put(poly(x, y, [(240, 75), (258, 66), (264, 70), (246, 79)]), 'slate', 4)
        S.put(poly(x, y, [(246, 79), (264, 70), (265, 73), (248, 82)]), 'slate', 1)
        S.put(poly(x, y, [(84, 184), (98, 184), (96, 196), (86, 194)]), 'slate', 2)
        from nature2x import clump
        for (cx, rx, ry) in [(40, 8, 3.5), (110, 10, 4), (180, 7, 3), (250, 12, 4.5), (330, 9, 4)]:
            clump(S, cx, 182 - ry, rx * 1.5, ry * 1.2, 'moss', bias=.1, seed=int(cx) + 3, leaf=(2.6, 2.0), gap=3.2, clip=self.front)
        for (cx, cy, rx, ry) in [(232, 146, 10, 4), (284, 120, 6, 8), (222, 112, 5, 6)]:
            clump(S, cx, cy, rx, ry, 'moss', bias=.1, seed=int(cx + cy), leaf=(2.6, 2.0), gap=3.2, clip=self.front)

    def chimney(self):
        pass

    def dormer(self):
        pass

    def door_porch(self):
        S, x, y = self.S, self.x, self.y
        cx = 191
        DX0, DX1, DY0, DY1 = cx - 30, cx + 30, 196, 296
        S.put(rect(x, y, DX0 - 6, DY0 - 6, DX1 + 6, DY1), 'board', np.where(x < DX0 - 3, 4, np.where(x >= DX1 + 3, 1, 2)))
        d = rect(x, y, DX0, DY0, DX1, DY1)
        pl = ((x - DX0) % 12).astype(int)
        st = np.where(pl == 0, 1, np.where(pl == 1, 4, 3))
        st = np.where(x >= DX1 - 6, np.maximum(1, st - 1), st)
        S.put(d, 'board', st)
        S.put(rect(x, y, DX0, DY0 + 40, DX1, DY0 + 44) | rect(x, y, DX0, DY1 - 22, DX1, DY1 - 18), 'board', np.where(y % 4 == 0, 4, 2))
        dw = rect(x, y, cx - 13, DY0 + 10, cx + 13, DY0 + 30)
        S.put(dw, 'lit' if self.night else 'glass', np.where(self.night, 4, np.where(y < DY0 + 18, 3, 2)))
        S.put(dw & ((np.abs(x - cx) < 1) | (np.abs(y - (DY0 + 20)) < 1)), 'board', 1)
        for (kx, ky, s_) in [(DX1 - 9, 246, 4), (DX1 - 8, 246, 5), (DX1 - 9, 247, 3), (DX1 - 8, 247, 2), (DX1 - 9, 248, 1), (DX1 - 8, 248, 1)]:
            S.px(kx, ky, 'iron', s_)
        # claw marks: four gouges raked down and across the lower door, each a dark groove with a pale torn lip on its left
        for k in range(4):
            x0, y0 = cx - 18 + k * 7, 252 + k * 2
            for t in range(22):
                gx, gy = int(x0 + t * .45), int(y0 + t)
                S.px(gx, gy, 'board', 0)
                S.px(gx - 1, gy, 'board', 5)
                if t > 3 and t < 18:
                    S.px(gx + 1, gy, 'board', 1)
        # the note nailed to the door: old paper, a curled corner, a few strokes of writing, a nail
        nm = rect(x, y, cx - 8, DY0 + 38, cx + 8, DY0 + 58)
        S.put(nm, 'paper', np.where(x < cx - 6, 4, np.where(y > DY0 + 55, 2, 3)))
        S.put(poly(x, y, [(cx + 4, DY0 + 58), (cx + 8, DY0 + 58), (cx + 8, DY0 + 54)]), 'paper', 1)
        for (ly, l0, l1) in [(DY0 + 44, cx - 5, cx + 4), (DY0 + 47, cx - 5, cx + 5), (DY0 + 50, cx - 5, cx + 1)]:
            S.put(rect(x, y, l0, ly, l1, ly + 1) & (x % 3 != 0), 'paper', 1)
        S.px(cx, DY0 + 40, 'iron', 4)
        S.px(cx, DY0 + 41, 'iron', 1)
        # the porch: a shed roof on two posts, mossy, its shadow over the door
        pr = poly(x, y, [(124, 176), (258, 176), (262, 188), (120, 188)])
        S.put(pr, 'slate', np.where(((y - 176) % 5) == 4, 1, np.where(x > 240, 2, 3)))
        S.put(rect(x, y, 120, 188, 262, 193), 'wood', np.where(y >= 191, 2, 1))
        sh = rect(x, y, DX0 - 6, 193, DX1 + 6, 202) & (S.mat >= 0)
        S.st[sh] = np.maximum(1, S.st[sh] - 2)
        for px0 in (134, 242):
            m = rect(x, y, px0, 193, px0 + 7, 298)
            S.put(m, 'board', np.where(x < px0 + 2, 4, np.where(x >= px0 + 5, 1, 3)))
        # a rail and two balusters each side; the left rail has dropped at one end
        for (ra, rb, drop) in [(141, DX0 - 6, 6), (DX1 + 6, 242, 0)]:
            t = np.clip((x - ra) / max(1, rb - ra), 0, 1)
            ry_ = 262 + drop * t
            S.put((x >= ra) & (x < rb) & (y >= ry_) & (y < ry_ + 4), 'board', np.where(y < ry_ + 1.5, 4, 2))
            for bx in (ra + 5, rb - 8):
                S.put(rect(x, y, bx, 266, bx + 3, 292), 'board', np.where(x == bx, 4, np.where(x == bx + 2, 1, 3)))
        # the step: newer timber, warmer and lighter than the grey (a mend), lit nose, dark riser
        S.put(rect(x, y, 140, 292, 244, 300), 'wood', np.where(y < 294, 5, np.where(((x - 140) % 17) == 0, 1, 4)))
        S.put(rect(x, y, 150, 300, 234, 310), 'wood', np.where(y < 302, 4, np.where(y >= 308, 1, 2)))

    def build(self):
        self.walls()
        self.roof()
        self.foundation()
        self.roof_damage()
        # the left window boarded up (boards wider than the frame, one tilted, a split end, nails); the right one broken
        self.window(72, 202, 48, 54, boards=[(64, 214, 128, 210, 8), (62, 236, 130, 244, 8)])
        self.window(262, 202, 48, 54, crack=True, curtain=('R', 9))
        S, x, y = self.S, self.x, self.y
        # the broken pane: a jagged hole with a dark room behind it
        # the broken pane: a star-shaped hole with shards left standing in the frame, each shard's edge catching the light
        cx_, cy_ = 275, 216
        pts = []
        for k, (ang, r) in enumerate([(0, 10), (35, 4), (70, 9), (110, 3.5), (150, 10), (190, 4), (230, 8), (265, 3), (300, 9), (330, 4.5)]):
            a = math.radians(ang)
            pts.append((cx_ + math.cos(a) * r * 1.1, cy_ + math.sin(a) * r))
        hole = poly(x, y, pts) & rect(x, y, 263, 203, 287, 229)
        S.put(hole, 'lit' if self.night else 'glass', 5 if self.night else 0)
        rim = nd.binary_dilation(hole) & ~hole & rect(x, y, 263, 203, 287, 229)
        S.put(rim, 'lit' if self.night else 'glass', 3 if self.night else 5)
        self.door_porch()
        S.under.append((soft_ellipse(self.W, self.H, self.AX + 12, 318, 186, 11, a=.45, hard=.8), 0, 0))
        # the cast shadow, down and to the right (the light is top left): off the right wall and under the foundation
        sh = np.zeros((self.H, self.W, 4), np.uint8)
        sh[..., :3] = (0x32, 0x21, 0x25)
        m = poly(x, y, [(338, 188), (360, 186), (381, 214), (381, 326), (40, 326), (36, 318), (340, 318)])
        sh[m, 3] = 105
        S.under.append((sh, 0, 0))
        S.melt(3, mats=['moss', 'board', 'wood', 'slate'])
        S.outline()
        return S


def shack(night=False):
    h = Shack(night)
    S = h.build()
    return S, (h.W, h.H, h.AX, h.AY), h.glow


def farmhouse(night=False):
    h = House(night)
    S = h.build()
    return S, (h.W, h.H, h.AX, h.AY), h.glow


if __name__ == '__main__':
    import sys
    from PIL import Image
    S, meta, glow = (shack if 'shack' in sys.argv else farmhouse)(night='night' in sys.argv)
    im = S.image()
    bg = Image.new('RGBA', im.size, (70, 88, 46, 255))
    bg.alpha_composite(im)
    bg.resize((im.width * 2, im.height * 2), Image.NEAREST).save(sys.argv[1])
