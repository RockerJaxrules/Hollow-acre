#!/usr/bin/env python3
"""ladders_f.py: the ladders one meets and climbs, and what they lean on (decision 224: none goes through the ground, a wall or a floor).

  nell_ladder     Nell's, against the farmhouse: seen from the front, its foot set out from the wall on two shoes, its top over the roof's edge
  nell_scaffold   her scaffold: four poles in front on their boards, four behind, two decks seen a little from above, a rail, a bucket on a rope
  mine_hole       the way down in the mine: broken floor round it, its far wall going down into the dark. Lies flat; foot = the middle of its far edge
  mine_hole_lip   the near edge of the same hole: what hides the legs of somebody on the ladder
  mine_ladder     the ladder in it: stands against the far edge, its tops over the floor. mine_ladder_in: what of it goes down the hole
  mine_shaft      the ladder one comes down by: out of a timbered hole over the back wall down to the floor

1 art px = 1 game px, 32 px a pace, light from the upper left. Every shape is typed here.   python3 ladders_f.py <dir>
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
import yard_f as Y
import yard3_f as W
import town_f as T

Cv, M, OUT, poly = Y.Cv, Y.M, Y.OUT, Y.poly
grid = T.grid
PIN = ['#3a2415', '#6b4526', '#96673a', '#bd8a50', '#d9ac6c', '#efcd92']          # new pine: Nell's
OLD = ['#22160f', '#3d2818', '#5b3d25', '#7c5836', '#9d7748', '#bd9861']          # the mine's own timber, a hundred years in the damp
IRN = ['#17161d', '#2c2d37', '#444752', '#646a75', '#8f969d', '#c4cac8']
ROK = ['#1b1517', '#2e2625', '#453a36', '#60524a', '#7d6c5f', '#9a8877']
DRT = ['#1c130d', '#2b1e14', '#3a2a1c', '#4b3826']


def rails(c, x0, x1, y0, y1, R, step=10, first=6, wd=3, rung=3, worn=True):
    """a ladder from the front: two rails x0 and x1 (their left px) from y0 down to y1, its rungs"""
    for x in (x0, x1):
        c.r(x, y0, x + wd - 1, y1, R[3])
        c.r(x, y0, x, y1, R[4])
        c.r(x + wd - 1, y0, x + wd - 1, y1, R[2])
        c.r(x, y0, x + wd - 1, y0, R[5])
    for y in range(y0 + first, y1 - 3, step):
        a, b = x0 + wd, x1 - 1
        c.r(a, y, b, y + rung - 1, R[3])
        c.r(a, y, b, y, R[5])
        c.r(a, y + rung - 1, b, y + rung - 1, R[1])
        c.r(a, y, a, y + rung - 1, R[1])                                            # the rail's shade on it
        if worn:
            c.r(a + 3, y, b - 3, y, M(R[5], '#ffffff', .25))                         # worn where feet go
        c.px(x0 + 1, y + 1, R[1]); c.px(x1 + 1, y + 1, R[1])                        # the pegs


def grain(c, x, y0, y1, R, seed):
    for k in range(y0 + 4, y1 - 4, 1):
        if (k * 7 + seed * 13) % 23 == 0:
            c.r(x + 1, k, x + 1, k + 2 + (k + seed) % 3, R[2])


def nell_ladder():
    """canvas 29 x 156, foot (14, 151): 146 px from shoe to top"""
    c = Cv(29, 156); t = Cv(29, 156)
    rails(t, 5, 21, 5, 149, PIN, 11, 7)
    for s, x in enumerate((5, 21)):
        grain(t, x, 5, 149, PIN, s)
    W.ring_out(t); c.over(t)
    for x in (3, 19):                                                                # its shoes: tarred wood, flat on the earth
        c.box(x, 148, x + 6, 152, IRN[2]); c.r(x + 1, 149, x + 5, 149, IRN[4]); c.r(x + 4, 150, x + 5, 151, IRN[1])
    for x in (4, 20):                                                                # sacking round the tops, so that they don't mark the paint
        c.box(x, 3, x + 4, 10, '#b9a27a'); c.r(x + 1, 4, x + 1, 9, '#dcc9a0'); c.r(x + 1, 7, x + 3, 7, '#7d6a4c')
    return c


SW, SH, SX, SF = 124, 178, 61, 172                                                   # the scaffold: its canvas, its middle, the foot of its front poles
DEEP = 14                                                                            # a deck is 14 px deep on the screen (.45 of a pace)
POLES = (8, 42, 76, 111)
LOW, HIGH = SF - 58, SF - 112                                                        # the front edge of each deck


def nell_scaffold():
    """canvas 124 x 178, foot (61, 172)"""
    c = Cv(SW, SH)

    def lay(fn):
        t = Cv(SW, SH); fn(t); W.ring_out(t); c.over(t)

    def pole(t, x, y0, y1, k):
        t.r(x - 2, y0, x + 1, y1, PIN[k]); t.r(x - 2, y0, x - 2, y1, PIN[k + 1]); t.r(x + 1, y0, x + 1, y1, PIN[k - 1]); t.r(x - 2, y0, x + 1, y0, PIN[min(5, k + 2)])

    def brace(t, x0, y0, x1, y1):
        n = abs(x1 - x0)
        for i in range(n + 1):
            y = int(round(y0 + (y1 - y0) * i / n)); x = x0 + (i if x1 > x0 else -i)
            t.r(x, y, x, y + 2, PIN[1]); t.px(x, y, PIN[2])
    # behind: the far poles, against the wall, and the braces between them
    for x in POLES:
        lay(lambda t: pole(t, x, 12, SF - DEEP, 1))
    lay(lambda t: (brace(t, POLES[0] + 2, LOW + 6, POLES[1] - 3, SF - DEEP - 6), brace(t, POLES[3] - 3, LOW + 6, POLES[2] + 2, SF - DEEP - 6)))

    def deck(t, y, joints, seed):
        """the boards from above, then their front edge at y"""
        x0, x1 = 2, SW - 7
        for i, (a, b) in enumerate(((y - DEEP, y - 10), (y - 9, y - 5), (y - 4, y - 1))):
            e = (i * 2 + seed) % 3                                                   # (no two boards sawn to the same length)
            t.r(x0 + e, a, x1 - e, b, PIN[4]); t.r(x0 + e, a, x1 - e, a, PIN[5]); t.r(x0, b, x1, b, PIN[1])
            j = joints[i]; t.r(j, a, j, b, PIN[1])
            for q in (j - 3, j + 3, x0 + 4, x1 - 4):
                t.px(q, a + 1, IRN[2])
            for k in range(x0 + 8 + i * 9 + seed * 5, x1 - 14, 29):
                t.r(k, a + 2, k + 9, a + 2, PIN[3])
        t.r(x0, y, x1, y + 4, PIN[1]); t.r(x0, y, x1, y, PIN[2]); t.r(x0, y + 4, x1, y + 4, PIN[0])
    lay(lambda t: deck(t, LOW, (54, 82, 38), 0))

    def shingles(t, x, y, n):                                                        # what she takes up with her: a bundle, tied
        for i in range(n):
            a = y - i * 2; e = (i == n - 1)
            t.r(x, a - 1, x + 17, a, '#5c2733'); t.r(x, a - 1, x + 17, a - 1, '#7c3744')
        t.r(x + 1, y - n * 2 - 2, x + 18, y - n * 2, '#8d4a55'); t.r(x + 1, y - n * 2 - 2, x + 18, y - n * 2 - 2, '#a8646c')
        for q in (x + 7, x + 13):
            t.r(q, y - n * 2 - 1, q, y - n * 2, '#5c2733')
        t.r(x + 4, y - n * 2 - 2, x + 4, y, '#d8c49a')
    lay(lambda t: shingles(t, 15, LOW - 3, 4))
    lay(lambda t: deck(t, HIGH, (30, 66, 90), 1))
    lay(lambda t: shingles(t, 50, HIGH - 3, 5))
    # in front: the near poles on their boards, lashed to both decks, and the rail
    for i, x in enumerate(POLES):
        c.box(x - 6, SF - 3, x + 5, SF + 1, PIN[2]); c.r(x - 5, SF - 2, x + 4, SF - 2, PIN[4])
        lay(lambda t: pole(t, x, 24, SF - 3, 3))
        grain(c, x - 2, 30, SF - 4, PIN, i)
        for y in (LOW + 1, HIGH + 1):                                                # rope, wound three times
            for q in (-1, 1, 3):
                c.r(x - 3, y + q, x + 2, y + q, '#d8c49a'); c.px(x - 3, y + q, '#efe0bd'); c.px(x + 2, y + q, '#8f7a52')
    lay(lambda t: (t.r(4, 32, SW - 9, 34, PIN[3]), t.r(4, 32, SW - 9, 32, PIN[5]), t.r(4, 34, SW - 9, 34, PIN[1])))
    for x in POLES:
        c.px(x - 1, 33, IRN[1])
    # a bucket of nails on a rope from the upper deck
    bx = 59
    c.r(bx, HIGH + 5, bx, HIGH + 28, '#d8c49a')
    c.grid(bx - 6, HIGH + 27, """
...ooooooo...
..o.......o..
.ooooooooooo.
.oeddnndndbo.
.ooooooooooo.
..oeddddcbo..
..oeddddcbo..
..oeddddcbo..
..oeeddcbbo..
...ooooooo...
""", {'o': OUT, 'e': IRN[5], 'd': IRN[4], 'c': IRN[3], 'b': IRN[2], 'n': '#d8c49a'})
    return c


HW, HH = 54, 40                                                                      # the hole: its far edge 6 px down, its near edge 31 px down the canvas


def _hole():
    ys, xs = grid(HW, HH)
    wob = np.array([0, 1, 1, 0, -1, -1, 0, 1, 2, 1, 0, 0, -1, 0, 1, 1, 0, -1, 0, 1, 1, 0, 0, -1, -1, 0, 1, 1])
    top = 9 + wob[(np.arange(HW) // 2) % 28] - 0
    bot = 30 + wob[(np.arange(HW) // 2 + 11) % 28]
    half = np.array([0] * HH)
    L = 8 + wob[(np.arange(HH) // 2 + 3) % 28]; R = HW - 9 + wob[(np.arange(HH) // 2 + 17) % 28]
    corner = (np.abs(xs - 26.5) / 20.5) ** 3.2 + (np.abs(ys - 19.5) / 12.5) ** 3.2 < 1.06
    return (ys >= top[None, :]) & (ys <= bot[None, :]) & (xs >= L[:, None]) & (xs <= R[:, None]) & corner


def _rim(c, hole, near):
    """the broken edge: stones and the ends of boards, those of the near half or those of the far half"""
    st = [(4, 12, 7, 5), (2, 19, 7, 6), (5, 26, 8, 6), (13, 30, 9, 6), (23, 32, 10, 5), (34, 31, 8, 6), (42, 26, 7, 6), (45, 18, 7, 6), (42, 11, 7, 5), (33, 5, 8, 5), (11, 5, 9, 5), (21, 4, 7, 4), (28, 3, 6, 4)]
    for i, (x, y, w, h) in enumerate(st):
        if (y >= 26) != near:
            continue
        t = Cv(HW, HH); k = 3 - i % 2
        t.r(x + 1, y, x + w - 2, y + h - 1, ROK[k]); t.r(x, y + 1, x + w - 1, y + h - 2, ROK[k]); t.r(x + 1, y, x + w - 3, y, ROK[k + 1]); t.r(x, y + 1, x, y + 2, ROK[k + 1])
        t.r(x + w - 2, y + 2, x + w - 1, y + h - 2, ROK[k - 1]); t.r(x + 2, y + h - 1, x + w - 2, y + h - 1, ROK[k - 2])
        if i % 3 == 0:
            t.px(x + 3, y + 2, ROK[k - 1]); t.px(x + 4, y + 2, ROK[k - 1])
        W.ring_out(t); c.over(t)


def mine_hole():
    """canvas 54 x 40, foot (27, 10): the middle of its far edge, where the ladder stands"""
    c = Cv(HW, HH); ys, xs = grid(HW, HH); hole = _hole()
    c.on(hole, '#050304')
    top = np.where(hole.any(0), hole.argmax(0), 99)
    d = ys - top[None, :]                                                            # the far wall of it: earth, a beam, rock, the dark
    for a, b, col in ((0, 2, DRT[3]), (2, 4, DRT[2]), (4, 6, ROK[2]), (6, 8, ROK[1]), (8, 11, '#120c0c')):
        c.on(hole & (d >= a) & (d < b), col)
    c.on(hole & (d >= 4) & (d < 7) & ((xs * 5 + ys * 3) % 17 < 2), ROK[1])
    c.on(hole & (d >= 2) & (d < 4) & ((xs * 7 + ys) % 11 == 0), DRT[3])
    _rim(c, hole, False); _rim(c, hole, True)
    return c


def mine_hole_lip():
    """the near stones alone, and nothing else of it: drawn again over whoever is on the ladder"""
    c = Cv(HW, HH); _rim(c, _hole(), True)
    return c


def mine_ladder():
    """canvas 26 x 62, foot (13, 34): 32 px of it stand over the floor; below the foot it goes down the far wall of the hole into the dark"""
    w, h = 26, 62; t = Cv(w, h)
    rails(t, 4, 19, 2, h - 3, OLD, 9, 6)
    W.ring_out(t)
    ys, xs = grid(w, h); a = t.a.astype(float)
    for y in range(h):                                                               # below the floor the light leaves it
        k = 1 if y < 36 else max(0, 1 - (y - 35) / 16)
        a[y, :, :3] = a[y, :, :3] * k + np.array([5, 3, 4]) * (1 - k)
    t.a = a.round().astype(np.uint8)
    t.a[54:] = 0
    return t


def mine_shaft():
    """canvas 44 x 118, foot (22, 112): the ladder one came down, out of a timbered hole over the back wall"""
    w, h = 44, 118; c = Cv(w, h)
    c.box(4, 1, 39, 22, '#050304')
    t = Cv(w, h); rails(t, 14, 27, 4, 110, OLD, 9, 5); W.ring_out(t)
    a = t.a.astype(float)
    for y in range(h):
        k = 1 if y > 24 else max(0, (y - 5) / 20)
        a[y, :, :3] = a[y, :, :3] * k + np.array([5, 3, 4]) * (1 - k)
    t.a = a.round().astype(np.uint8); c.over(t)
    for x, y0, y1 in ((1, 0, 24), (39, 0, 24)):                                      # the frame of the hole: two posts, a sill, a lintel
        c.box(x, y0, x + 4, y1, OLD[3]); c.r(x + 1, y0 + 1, x + 1, y1 - 1, OLD[4]); c.r(x + 3, y0 + 1, x + 3, y1 - 1, OLD[2])
    for y in (0, ):
        c.box(0, y, 43, y + 5, OLD[3]); c.r(1, y + 1, 42, y + 1, OLD[5]); c.r(1, y + 4, 42, y + 4, OLD[1])
        for x in (3, 40):
            c.px(x, y + 3, IRN[4])
    for x0, x1 in ((1, 13), (30, 42)):                                               # the sill, cut where the ladder comes through
        c.box(x0 - 1, 21, x1 + 1, 25, OLD[2]); c.r(x0, 22, x1, 22, OLD[4]); c.r(x0, 24, x1, 24, OLD[1])
    for x in (12, 25):                                                               # its feet on a board
        c.box(x, 109, x + 6, 113, OLD[2]); c.r(x + 1, 110, x + 5, 110, OLD[4])
    return c


FEET = {'nell_ladder': (14, 151), 'nell_scaffold': (SX, SF), 'mine_hole': (27, 10), 'mine_hole_lip': (27, 10), 'mine_ladder': (13, 34), 'mine_shaft': (22, 112)}
MAKE = {n: globals()[n] for n in FEET}

if __name__ == '__main__':
    from PIL import Image
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in MAKE.items():
        c = f(); Image.fromarray(c.a).save(os.path.join(out, n + '.png')); print(n, c.w, c.h, FEET[n])
