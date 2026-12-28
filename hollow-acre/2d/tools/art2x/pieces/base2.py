"""what part 2 shares on top of base.py: the short box, paint and stone ramps, fire, bricks, barrels, pots, the lamp itself"""
from base import *
import math
TER = ['#5a2418', '#8e3f26', '#b95c38', '#d98256', '#f0ac80']; FIR = ['#93301f', '#cf4f2a', '#ee7f3e', '#fbb45c', '#ffe9a4']
STN = ['#23222c', '#3c3c48', '#585a66', '#787b84', '#9a9d9f', '#c2c3be']; BRK = ['#331b22', '#552a2c', '#743b36', '#8d4f43', '#a56755', '#bd8468']
LEF = ['#23401f', '#3c6a2c', '#5f9440', '#8fbe5c', '#c0dc88']; GRP = ['#2a1636', '#4a2660', '#6e3d8a', '#9a68b4', '#c8a0d8']; MEA = ['#5e1c22', '#96343a', '#c4584e', '#e08a78', '#f6d8c4']
BL5 = BLU + ['#c4dce4']; CRM = ['#8a7a58', '#b8a67c', '#dccb9e', '#f0e4c0', '#fbf5de']; DK = '#22150f'; GLA = ['#8a9c9c', '#b7cbc8', '#e6f2ee']
BARE.extend(K.C.Y.rgb(q) for q in FIR[1:])


def up(Q, i):
    return Q[max(0, min(len(Q) - 1, i))]


def bx(c, x0, y0, x1, y1, Q, q=3, g=0, v=0):
    """a board or a box: line, face, lit head and left side, dark foot and right side; g strokes of grain, v = the grain stands"""
    c.r(x0, y0, x1, y1, OUT); c.r(x0 + 1, y0 + 1, x1 - 1, y1 - 1, up(Q, q)); w, h = x1 - x0, y1 - y0
    if h > 4 or v: c.r(x1 - 1, y0 + 1, x1 - 1, y1 - 1, up(Q, q - 1)); 
    if h > 3: c.r(x0 + 1, y1 - 1, x1 - 1, y1 - 1, up(Q, q - 1))
    c.r(x0 + 1, y0 + 1, x0 + 1, y1 - (2 if h > 3 else 1), up(Q, q + 1)); c.r(x0 + 1, y0 + 1, x1 - 2, y0 + 1, up(Q, q + 2 if len(Q) > 5 else q + 1))
    if g and w > 9 and h > 4:
        if v:
            rng = np.random.default_rng(x0 * 7 + y0)
            for i in range(g):
                x = int(rng.integers(x0 + 3, x1 - 1)); y = int(rng.integers(y0 + 2, max(y0 + 3, y1 - 5))); c.r(x, y, x, min(y1 - 2, y + int(rng.integers(3, 9))), up(Q, q - 1))
        else:
            grain(c, rect(c.w, c.h, x0 + 2, y0 + 2, x1 - 2, y1 - 2), up(Q, q - 1), g, x0 + y0)


def leg(c, x, y0, w, y1, Q, q=3):
    bx(c, x, y0, x + w, y1, Q, q, v=1); c.r(x + 1, y0, x + w - 1, y0 + 2, up(Q, q - 2)); c.r(x + 1, y1 - 1, x + w - 1, y1 - 1, up(Q, q - 2))


def slab(c, x0, x1, y0, y1, d, f, Q, q=4, g=8):
    """a table top seen from a little above: far edge x0..x1 at y0, near edge d wider each side at y1, front f high"""
    j = P(c, [(x0, y0), (x1, y0), (x1 + d, y1), (x0 - d, y1)], up(Q, q)); ys, xs = grid(c.w, c.h); c.on(j & (ys == y0 + 1), up(Q, q + 1)); grain(c, j & (ys > y0 + 2), up(Q, q - 1), g, x0 + y1)
    bx(c, x0 - d, y1 - 1, x1 + d, y1 + f, Q, q - 1, g // 2); return j


def ov(c, x, y, rx, ry, Q, q=2, line=OUT):
    """a round thing: lit from the upper left, dark below right"""
    k = ell(c.w, c.h, x, y, rx + .25, ry + .25); line and c.on(ell(c.w, c.h, x, y, rx + 1.25, ry + 1.25), line); ys, xs = grid(c.w, c.h); d = ((xs - x) / max(rx, 1) + (ys - y) / max(ry, 1))
    c.on(k, up(Q, q)); c.on(k & (d > .62), up(Q, q - 1)); c.on(k & (d < -.5), up(Q, q + 1)); c.on(k & (d < -.95) & (d > -1.35), up(Q, q + 2)); return k


def bricks(c, x0, y0, x1, y1, Q=BRK, h=5, w=9, seed=1):
    c.r(x0, y0, x1, y1, OUT); rng = np.random.default_rng(seed); i = 0
    for y in range(y0 + 1, y1, h):
        x = x0 + 1 - (i % 2) * (w // 2); i += 1
        while x < x1:
            e = x + w + int(rng.integers(-1, 2)); q = int(rng.choice([2, 3, 3, 4])); a, b = max(x, x0 + 1), min(e - 2, x1 - 1); yb = min(y + h - 2, y1 - 1)
            if b >= a:
                c.r(a, y, b, yb, Q[q]); c.r(a, y, b, y, Q[q + 1]); yb > y + 1 and c.r(a, yb, b, yb, Q[q - 1])
            b < x1 - 1 and c.r(e - 1, y, e - 1, yb, Q[0])
            x = e
        y + h - 1 < y1 and c.r(x0 + 1, y + h - 1, x1 - 1, y + h - 1, Q[0])


def flame(c, x, y, h, w=3):
    for (q, s) in ((1, 1), (2, .78), (3, .56), (4, .3)):
        for i in range(int(h * s) + 1):
            t = i / max(1, h * s); r = w * s * math.sin(math.pi * min(1, .28 + t * .72)) ** .8; o = math.sin(t * 5 + x) * 1.1 * t; c.r(int(round(x + o - r)), y - i, int(round(x + o + r)), y - i, FIR[q])


def arch(c, x0, y0, x1, y1, col=DK):
    """a fire door: dark, round at its head"""
    k = rect(c.w, c.h, x0, y0 + 3, x1, y1) | ell(c.w, c.h, (x0 + x1) / 2, y0 + 5, (x1 - x0) / 2 + .3, 5); c.on(k, OUT); j = k & ~edge(k); c.on(j, col); c.r(x0 + 1, y1, x1 - 1, y1, col); return j


def staves(c, k, Q, n=6, lie=0, x0=0, x1=1):
    """barrel wood over the mask k: n staves, round from the light; lie = it lies on its side"""
    ys, xs = grid(c.w, c.h); t = ((ys if lie else xs) - x0) / max(1, x1 - x0); c.on(k, OUT); j = k & ~edge(k); C_ = [up(Q, i) for i in ((4, 4, 3, 3, 2, 1) if not lie else (4, 5, 4, 3, 2, 1))]
    for i, q in enumerate(C_): c.on(j & (t >= i / 6) & (t <= (i + 1.01) / 6), q)
    for i in range(1, n):
        p = int(round(x0 + (x1 - x0) * i / n)); c.on(j & ((ys if lie else xs) == p), up(Q, 1 if i < n - 1 else 0))
    return j


def pot(c, x, y, w=8, h=8, plant=0):
    """a clay pot standing on y, w wide; plant 1 sprout, 2 bushy, 3 a flower"""
    if plant:
        m = x + w // 2; t = y - h
        for (dx, dy, q) in {1: ((0, 1, 2), (0, 2, 2), (0, 3, 2), (-1, 4, 3), (-2, 5, 3), (1, 4, 2), (2, 5, 2), (0, 4, 2)), 2: tuple((a, b, 3 if a + (7 - b) < 3 else 2 if (a * b) % 3 else 1) for a in range(-3, 4) for b in range(1, 7) if abs(a) + abs(b - 3.5) < 4.6), 3: ((0, 1, 2), (0, 2, 2), (0, 3, 2), (0, 4, 2), (-1, 3, 3), (1, 2, 1))}[plant]:
            c.px(m + dx, t - dy, LEF[q])
        plant == 3 and disc(c, m, t - 6, 1.6, 1.6, RED[3])
        b = np.zeros((c.h, c.w), bool); b[max(0, t - 9):t, max(0, x - 3):x + w + 4] = True; k = b & c.m; n = np.roll(k, 1, 0) | np.roll(k, -1, 0) | np.roll(k, 1, 1) | np.roll(k, -1, 1); c.on(n & b & ~c.m, OUT)
    j = P(c, [(x + 1, y - h + 2), (x + w - 1, y - h + 2), (x + w - 2, y), (x + 2, y)], TER[2]); c.r(x + 2, y - h + 3, x + 2, y - 1, TER[3], j); c.r(x + w - 2, y - h + 3, x + w - 2, y - 1, TER[1], j)
    c.r(x, y - h, x + w, y - h + 3, OUT); c.r(x + 1, y - h + 1, x + w - 1, y - h + 2, TER[3]); c.r(x + 1, y - h + 1, x + w // 2, y - h + 1, TER[4]); c.r(x + w - 1, y - h + 1, x + w - 1, y - h + 2, TER[1])


def oil(c, x, y, lit=False, t=0):
    """the oil lamp itself, brass, its foot on y; t taller by so much"""
    ys, xs = grid(c.w, c.h); c.r(x - 6, y - 3, x + 6, y, OUT); c.r(x - 5, y - 2, x + 5, y - 1, BRS[2]); c.r(x - 5, y - 2, x + 1, y - 2, BRS[3]); c.r(x + 4, y - 1, x + 5, y - 1, BRS[1]); c.r(x - 2, y - 6, x + 2, y - 3, OUT); c.r(x - 1, y - 6, x + 1, y - 3, BRS[2]); c.px(x - 1, y - 4, BRS[3])
    ov(c, x, y - 9, 6, 3.4, BRS[:4], 2); c.px(x - 3, y - 11, '#ffe9b0'); c.r(x - 4, y - 15, x + 4, y - 13, OUT); c.r(x - 3, y - 14, x + 3, y - 14, BRS[3]); c.r(x + 5, y - 14, x + 6, y - 14, OUT)
    k = poly(c.w, c.h, [(x - 3, y - 15), (x - 5, y - 19), (x - 5, y - 22), (x - 3, y - 26), (x - 3, y - 31 - t), (x + 3, y - 31 - t), (x + 3, y - 26), (x + 5, y - 22), (x + 5, y - 19), (x + 3, y - 15)]); c.on(k, OUT); i = k & ~edge(k)
    if lit: c.on(i, '#ffcf78'); c.on(i & (ys > y - 26), '#ffe6a4'); c.r(x - 1, y - 21, x + 1, y - 16, '#fffbe8'); c.r(x, y - 23, x, y - 22, '#fffbe8')
    else: c.on(i, GLA[1]); c.on(i & (xs < x - 1), GLA[2]); c.r(x, y - 18, x, y - 16, GLA[0]); c.px(x, y - 19, PAP[4])


def fit(c, w=32, h=32):
    """the list picture is the drawing itself, set in the middle of its cell"""
    m = c.m; ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; o = Cv(w, h); a, b = y1 - y0, x1 - x0
    if a > h or b > w: print('too big for the cell', b, a)
    y0 += max(0, a - h); a = min(a, h); b = min(b, w); Y, X = (h - a + 1) // 2, (w - b) // 2; o.a[Y:Y + a, X:X + b] = c.a[y0:y0 + a, x0:x0 + b]; return o
