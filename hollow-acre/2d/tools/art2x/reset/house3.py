#!/usr/bin/env python3
"""house3.py: the second pass's kit, for every house: how a wall turns away from the light, stone slates that grow toward you, doors of nine kinds, tops for flat fronts,
rocks that aren't discs, and the colour of light and shade (grade). The light comes from the upper left."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from yard_f import OUT, rgb
from farm_f import nz, ell, poly, rect, M
from farm_f import grid as _grid
import yard3_f as W


def grid(w, h):
    ys, xs = _grid(w, h)
    return ys.astype(int), xs.astype(int)


def cool(col, k):
    """a colour in the shade: darker, and toward the blue of the sky that still lights it"""
    a = np.array(rgb(col) if isinstance(col, str) else col[:3], float)
    return a * (1 - .34 * k) * np.array([1 - .10 * k, 1 - .05 * k, 1 + .07 * k]) + np.array([4, 5, 16]) * k


def dim(c, k, d):
    """shade on what is already there: d 0 to 1; the outline stays"""
    a = c.a[..., :3].astype(float)
    k = k & c.m & ~(c.a[..., :3] == np.array(rgb(OUT))).all(-1)
    c.a[k, :3] = np.clip(a[k] * (1 - .34 * d) * np.array([1 - .10 * d, 1 - .05 * d, 1 + .07 * d]) + np.array([4, 5, 16]) * d, 0, 255).astype(np.uint8)


def turn(c, k, z, n, seed, course=0, d=.62):
    """a wall that turns from the light toward its right end z: stone by stone or board by board, never a ruled strip. course: the height of a row (0: upright boards of 5 px)"""
    ys, xs = grid(c.w, c.h)
    rng = np.random.default_rng(seed)
    if course:
        r = ys // course
        off = rng.integers(-n // 2, n // 2 + 1, c.h // course + 2)[r]
        off2 = rng.integers(-n // 4, n // 4 + 1, c.h // course + 2)[r]
        dim(c, k & (xs > z - n + off), d * .55)
        dim(c, k & (xs > z - n // 3 + off2), d * .6)
    else:
        b = (z - xs) // 5
        s = rng.random(c.w // 5 + 40)
        dim(c, k & (b >= 0) & (b < 2), d * .8)
        dim(c, k & (b >= 2) & (b < n // 5 + 1) & (s[np.clip(b, 0, len(s) - 1)] > .35), d * .5)


def under_eave(c, k, y, deep, seed, d=.95, step=7):
    """the shadow a roof throws on the wall below it: its lower edge is the roof's own ragged one"""
    ys, xs = grid(c.w, c.h)
    rng = np.random.default_rng(seed)
    j = rng.integers(-1, 3, c.w // step + 2)[xs // step]
    dim(c, k & (ys >= y) & (ys < y + deep + j), d)
    dim(c, k & (ys >= y) & (ys < y + deep // 2 + j // 2), d * .35)


def slates(c, k, R, rows, seed, tone, lap=2, wide=1.9):
    """stone slates, small at the ridge, large at the gutter: rows = [(top, height)...]. Each has a thick lower edge, a lit upper one and its own knocked corner"""
    ys, xs = np.nonzero(k)
    x0, x1 = xs.min(), xs.max()
    rng = np.random.default_rng(seed)
    n = nz(c.w, c.h, 34, seed)
    for y, h in rows:
        x = x0 - int(rng.integers(0, 8))
        while x <= x1:
            L = max(6, int(h * wide * rng.uniform(.62, 1.25)))
            xm, ym = min(c.w - 1, max(0, x + L // 2)), min(c.h - 1, y + h // 2)
            t = float(np.clip(tone(xm, ym) + n[ym, xm] * .7 + rng.choice([-.35, 0, 0, .3]), .6, 4.6))
            lo = R[int(t)]
            col = M(lo, R[min(5, int(t) + 1)], t - int(t))
            dy = int(rng.choice([0, 0, 1, 1, 2])) if h > 8 else int(rng.integers(0, 2))
            b = k & rect(c.w, c.h, max(0, x), y, min(c.w - 1, max(0, x + L - 1)), min(c.h - 1, y + h - 1 + dy))
            if b.any():
                c.on(b, col)
                c.r(max(0, x), y + h - lap + dy, max(0, x + L - 1), y + h - 1 + dy, M(R[max(0, int(t) - 2)], R[max(0, int(t) - 1)], .35), b)
                c.r(max(0, x), y, max(0, x + L - 2), y, M(col, R[max(0, int(t) - 1)], .7), b)
                c.r(max(0, x + 1), y + 1, max(0, x + L * 2 // 3), y + 1, M(col, R[min(5, int(t) + 1)], .75), b)
                c.r(max(0, x + L - 1), y, max(0, x + L - 1), y + h - 1, R[max(0, int(t) - 2)], b)
                if rng.random() < .3 and h > 7:
                    c.px(x, y + h - 1 + dy, R[0], b)
                    c.px(x + L - 2, y + h - 1 + dy, R[0], b)
            x += L
    return k


ROCKS = ["...ooooo...\n.oobbbaoo..\noobbaaaaaoo\nobbaaaaccco\nobaaaacccco\nooaccccddoo\n.oooooooo..", "....oooo.....\n..ooobbbooo..\n.obbbbaaaaoo.\noobbaaaaaacco\nobaaaaacccdco\nooaacccccddoo\n.ooooooooooo.",
         "..oooo...\n.oobbboo.\noobbaaaoo\nobaaaacco\noaacccddo\n.ooooooo.", "...oooooo..\n.ooobbbaaoo\noobbaaaacco\nobaaacccddo\n.oooooooooo"]


def rock(c, x, y, i, R, seed=0):
    """a rough stone as it was picked up, its shade beside it on what it lies on (x, y: its upper left)"""
    g = ROCKS[i % 4].split('\n')
    w, h = len(g[0]), len(g)
    dim(c, ell(c.w, c.h, x + w * .5 + 3, y + h - 1.5, w * .62, 3.2), .95)
    c.grid(x, y, ROCKS[i % 4], {'o': OUT, 'a': R[3], 'b': R[5], 'c': R[2], 'd': R[1]})


def tuft(c, x, y, seed, R):
    """a cushion of moss in a joint"""
    rng = np.random.default_rng(seed)
    for i in range(int(rng.integers(4, 8))):
        a, b = x + int(rng.integers(0, 7)), y + int(rng.integers(0, 3))
        c.r(a, b, a + int(rng.integers(1, 3)), b, R[int(rng.choice([1, 2, 2, 3]))], c.m)


# what a street's worth of colours does in the light: the bright end of every colour warmer, the dark end toward blue violet. One rule for every house, a colour at a time, so nothing blurs
def grade(a, k=1.0):
    b = a[..., :3].astype(float)
    L = (b @ np.array([.3, .59, .11]))[..., None] / 255
    lo, hi = np.clip((.42 - L) / .32, 0, 1) * k, np.clip((L - .56) / .4, 0, 1) * k
    o = (a[..., :3] == np.array(rgb(OUT))).all(-1)
    b = b * (1 - .13 * lo) + np.array([50, 44, 92]) * .13 * lo
    b = b * (1 + hi * np.array([.035, .012, -.07]))
    out = a.copy()
    out[..., :3] = np.clip(b, 0, 255).astype(np.uint8)
    out[o] = a[o]
    return out


def butts(c, x0, x1, y, R, seed, wide=(8, 13), deep=5):
    """the thick lower ends of a roof's last course, hanging over the wall: this edge is what makes a roof come toward you"""
    rng = np.random.default_rng(seed)
    x = x0
    while x < x1:
        q = min(x1, x + int(rng.integers(*wide)))
        d = int(rng.integers(0, 2))
        lv = min(4, len(R) - 2) - int(2.4 * (x - x0) / max(1, x1 - x0))
        c.r(x, y, q, y + deep + d, OUT)
        c.r(x + 1, y + 1, q - 1, y + deep - 1 + d, R[lv])
        c.r(x + 1, y + 1, q - 1, y + 1, R[lv + 1])
        c.r(x + 1, y + deep - 1 + d, q - 1, y + deep - 1 + d, R[max(0, lv - 2)])
        x = q


def flat(c, x0, x1, yb, yf, inset, R, seed, seam=0, lip=None):
    """a flat roof seen a little from above: its far lip, its surface, brighter where the light comes in; (x0, x1) at the front edge yf, drawn in by `inset` at the back edge yb"""
    k = poly(c.w, c.h, [(x0 + inset, yb), (x1 - inset, yb), (x1, yf), (x0, yf)])
    ys, xs = grid(c.w, c.h)
    n = nz(c.w, c.h, 18, seed) + .5 * nz(c.w, c.h, 6, seed + 1)
    c.on(k, R[3])
    c.on(k & (n - (xs - x0) / float(x1 - x0) * 1.4 > -.1), R[4])
    c.on(k & (n - (xs - x0) / float(x1 - x0) * 1.4 < -1.35), R[2])
    if seam:
        m = (x0 + x1) / 2.
        u = (xs - m) / (1 - inset * 2. / (x1 - x0) * (yf - ys) / float(yf - yb))
        c.on(k & (np.abs(((u / seam + .5) % 1) - .5) * seam < .6), R[2])
        c.on(k & (np.abs(((u / seam + .5) % 1) * seam - .5 * seam - 1.4) < .6), R[min(5, 5)] if len(R) > 5 else R[-1])
    L = lip or R
    c.r(x0 + inset - 2, yb - 4, x1 - inset + 2, yb, OUT)
    c.r(x0 + inset - 1, yb - 3, x1 - inset + 1, yb - 1, L[3])
    c.r(x0 + inset - 1, yb - 3, x1 - inset + 1, yb - 3, L[min(5, len(L) - 1)])
    dim(c, k & (ys <= yb + 3), .8)
    for y in range(yb, yf + 1):
        d = int(round(inset * (yf - y) / float(yf - yb)))
        c.r(x0 + d - 1, y, x0 + d, y, OUT)
        c.r(x1 - d, y, x1 - d + 1, y, OUT)
    return k


COCK = "...oo.......ooo.\n..oggo....ooggo.\n.oggggoooogggo..\noogghggggggggo..\n..oghhgggggdo...\n...oogggggdo....\n.....oogdoo.....\n.......oo......."


def vane(c, x, y, G_, I, foot):
    """a weathercock on its rod: (x, y) the middle of the bird's foot"""
    c.r(x - 1, y, x + 1, foot, OUT)
    c.r(x, y, x, foot, I[3])
    c.grid(x - 8, y - 7, COCK, {'o': OUT, 'g': G_[2], 'h': G_[3], 'd': G_[1]})
    c.grid(x - 9, y + 3, "oo.......o.......oo.\noggooooooIooooooogggo\noo.......o.......oo.".replace('I', 'g'), {'o': OUT, 'g': G_[2]})
