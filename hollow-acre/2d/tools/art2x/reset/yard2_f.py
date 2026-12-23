#!/usr/bin/env python3
"""yard2_f.py: the farmhouse yard, round 2. What round 1 passed stays in yard_f.py, untouched and locked (locked/yard_*_r1): the
house, the well and the fence's run across. Here:
  oak(seed), bush(kind, seed)          foliage: one crown lit once, its light carried by leaf marks
  woodpile(), block(), box()           his unfinished work, and the shipping box
  tuft(k), drift marks, stones, ruts   the ground's strewn pieces (the textures under them are flat)
  soil2, fence_away()                  redrawn on the critics' notes
  house2(), well2(), moon()            polish variants beside their locks, and the cold edge that keeps a shape readable at night
The light, the outline and the palettes are yard_f.py's."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import core as C
import yard_f as Y
from yard_f import Cv, M, rgb, OUT, edge, drop, shakes, grid_of

R = C.ramp


# ================================================================ foliage
RUSSET = [M(Y.PLU[1], Y.OXB[1], .6), M(Y.OXB[2], Y.PLU[2], .25), '#8a3d2c', '#b5552b', '#d97b33', '#f0a848']      # violet dark to October gold
GOLD = [M(Y.PLU[1], Y.OXB[2], .55), '#7a4a2c', '#a8702c', '#cf9a34', '#eabf4c', '#f8dd80']
GREEN = ['#2b3036', '#3c4a34', '#55633a', '#74803f', '#97994a', '#c0b45e']
BARK = [M(Y.PLU[1], OUT, .3), '#4a3034', '#6a4640', '#8c6250', '#b0876a']
MARK = ["""
..dd.dd..
.dddddddd
dddddddd.
ddddddddd
.dcddcddc
..c.dc.c.
....c....
""", """
.dd..dd.
dddddddd
.dddddddd
dddddddc
.dcddcd.
.c.cd.c.
...c....
""", """
...ddd..
.dddddd.
ddddddddd
.ddddddcd
ddcddcdc.
.c.dc.c..
...c.....
""", """
.dd.dd.
ddddddd
.dddddd
ddcddc.
.c.dc..
...c...
""", """
.dd..
ddddd
.dcdc
..c..
""", """
..dd.
ddddd
dcdc.
.c...
""", """
.d.d
dddd
.cd.
"""]
MARKS = [[(i, j, ch) for j, r in enumerate(g.strip('\n').split('\n')) for i, ch in enumerate(r) if ch != '.'] for g in MARK]


def crown(w, h, lobes, seed, ramp, dens=1.0, light=(-.52, -.66, .54), glob=None, cut=None):
    """a leaf mass. lobes: (x, y, rx, ry, depth): each a rounded clump; the whole crown is one form lit once from the top left
    (glob = its own x, y, rx, ry) and each lobe turns a little inside it. The tone at a spot is the two together, in six steps;
    leaf marks carry it, back ones first, hanging over what is under them. Where a lobe goes behind another there is a dark
    crease, not a line round every leaf"""
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    z = np.full((h, w), -1e9)
    who = np.full((h, w), -1)
    nx, ny = np.zeros((h, w)), np.zeros((h, w))
    for n, (cx, cy, rx, ry, dp) in enumerate(lobes):
        q = ((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2
        zz = np.where(q < 1, dp + np.sqrt(np.clip(1 - q, 0, 1)) * min(rx, ry), -1e9)
        k = zz > z
        z[k], who[k] = zz[k], n
        nx[k], ny[k] = ((xs - cx) / rx)[k], ((ys - cy) / ry)[k]
    m = who >= 0
    gx, gy, gw, gh = glob
    u, v = (xs - gx) / gw, (ys - gy) / gh
    lg = -light[0] * -u - light[1] * -v
    l = .50 * (light[0] * u + light[1] * v) + .56 * (light[0] * nx + light[1] * ny) + .24
    # the crease where one clump passes behind the next, on the shaded side of the front one's edge
    cr = np.zeros((h, w), bool)
    for dx, dy in ((-1, 0), (0, -1), (-1, -1), (-2, -1), (-1, -2), (-2, -2), (-3, -2)):
        q = np.roll(np.roll(z, -dy, 0), -dx, 1)
        cr |= m & (q - z > 4)
    c = Cv(w, h)
    st = np.clip(np.digitize(l, (-.26, -.02, .30, .58, .84)), 0, 5)
    m = ndi.binary_fill_holes(ndi.binary_closing(np.pad(m, 6), iterations=4))[6:-6, 6:-6]                      # no sky through the middle of it
    c.on(m, ramp[0])
    c.on(m & (st >= 2), ramp[1])

    def lay(step, shapes, lift, keep, seed_):
        r = np.random.default_rng(seed_)
        pts = []
        for j, y in enumerate(np.arange(-2, h, step * .72)):
            for x in np.arange(-2 + (j % 2) * step / 2, w, step):
                X, Y_ = x + r.uniform(-.34, .34) * step, y + r.uniform(-.3, .3) * step
                xi, yi = int(round(X)), int(round(Y_))
                if 0 <= xi < w and 0 <= yi < h and m[yi, xi] and r.random() < keep:
                    pts.append((lobes[who[yi, xi]][4], Y_, X, int(r.integers(0, len(shapes))), r.random()))
        for (_, Y_, X, k, q) in sorted(pts):                                                        # back clumps first, and down each clump
            xi, yi = int(round(X)), int(round(Y_))
            t = int(st[yi, xi]) + lift
            if cr[yi, xi]:
                t = min(t, 1)
            t += (q > .86) - (q < .12)
            t = int(np.clip(t, 0, 5))
            sp = shapes[k]
            ox = max(i for i, _, _ in sp) // 2
            for (i, j, ch) in sp:
                c.px(xi + i - ox, yi + j - 2, ramp[t] if ch == 'd' else ramp[max(0, t - 1)])
    lay(6.4 / dens, MARKS[:4], 0, .96, seed + 1)
    lay(6.6 / dens, MARKS[4:], 0, .55, seed + 2)
    lay(9.0 / dens, MARKS[6:], 1, .40, seed + 3)                                                       # the sun on a leaf here and there
    return c, m, st


def ring_out(c):
    """one outline outside the leaves, its lit side a step lighter than the rest"""
    g = c.m
    p = np.pad(g, 1)
    r = (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~g
    c.on(r, OUT)


def limb(c, pts, wa, wb, seed=0):
    """a trunk or a limb: a bent tube, lit down its left, bark in long broken plates"""
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    best = np.full((c.h, c.w), 1e9)
    side = np.zeros((c.h, c.w))
    wid = np.ones((c.h, c.w))
    along = np.zeros((c.h, c.w))
    tot = sum(np.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
    run = 0
    for a, b in zip(pts, pts[1:]):
        L_ = np.hypot(b[0] - a[0], b[1] - a[1])
        t = np.clip(((xs - a[0]) * (b[0] - a[0]) + (ys - a[1]) * (b[1] - a[1])) / L_ ** 2, 0, 1)
        px, py = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
        d = np.hypot(xs - px, ys - py)
        w = wa + (wb - wa) * (run + t * L_) / tot
        k = d / w < best / wid
        best[k], wid[k] = d[k], w[k]
        side[k] = ((xs - px) / w)[k]
        along[k] = (run + t * L_)[k]
        run += L_
    m = best <= wid
    t = np.where(side < -.55, 3, np.where(side < .15, 2, np.where(side < .62, 1, 0)))
    for q in range(4):
        c.on(m & (t == q), BARK[q])
    c.on(m & (side < -.62) & (np.sin(along * .55 + seed) > -.2), BARK[4])
    n = int(wa)
    for _ in range(n * 2):                                                                             # plates: a dark cleft with a lit lip on its right
        s0, a0, ln = rng.uniform(-.75, .7), rng.uniform(0, tot), rng.uniform(5, 13)
        for y in range(int(a0), int(min(tot, a0 + ln))):
            k = m & (np.abs(along - y) < .6) & (np.abs(side * wid - (s0 * wid + .9 * np.sin(y * .5 + seed))) < .55)
            tt = 1 if s0 < .1 else 0
            c.on(k, BARK[tt])
            k2 = np.roll(k, 1, 1) & m
            if s0 < .15:
                c.on(k2, BARK[3])
    return m


def bole(c, fx, fy, tx, top, seed):
    """the trunk: a column that swells into its roots, the clefts in its bark running with its sides, its foot cut by the ground
    into three or four toes of different lengths"""
    rng = np.random.default_rng(seed + 900)
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    k = np.clip((fy - ys) / (fy - top), 0, 1.2)
    mid = fx + (tx - fx) * k ** .8 + 1.2 * np.sin(ys * .11 + seed)
    hw = 9 + 13 * np.exp(-(fy + 1 - ys) / 6.5) + 2.5 * np.clip((top + 10 - ys) / 10, 0, 1)
    s = (xs - mid) / hw
    ph = rng.uniform(0, 6.28)
    foot = fy + 2.2 + 2.6 * np.sin(s * 5.2 + ph) - 5.5 * np.abs(s) ** 2.5
    m = (np.abs(s) <= 1) & (ys >= top - 2) & (ys <= foot)
    t = np.where(s < -.50, 3, np.where(s < .12, 2, np.where(s < .6, 1, 0)))
    for q in range(4):
        c.on(m & (t == q), BARK[q])
    cl = np.sort(rng.uniform(-.8, .85, 9))
    for i, s0 in enumerate(cl):
        y0 = rng.uniform(top, fy - 14)
        y1 = y0 + rng.uniform(12, 30) if i % 3 else fy + 4                                                  # every third runs into the roots
        at = np.abs((s - s0 - .05 * np.sin(ys * .35 + i)) * hw) < .62
        run = at & m & (ys >= y0) & (ys <= y1)
        c.on(run, BARK[0 if s0 > -.1 else 1])
        lip = np.roll(run, 1, 1) & m & ~run
        if s0 < .35:
            c.on(lip, BARK[4 if s0 < -.25 else 3 if s0 < .1 else 2])
    for (sx, sy, r) in ((rng.uniform(-.5, 0), rng.uniform(top + 18, fy - 20), 1), (rng.uniform(-.7, -.4), rng.uniform(top + 8, fy - 26), 1)):   # a plate broken pale
        k2 = m & (np.abs(s - sx) < .14) & (np.abs(ys - sy) < 5)
        c.on(k2, BARK[4])
    c.on(m & (ys > foot - 2) & (s > -.4), BARK[0])
    return m


OW, OH = 176, 184


def oak(seed=1):
    """the russet oak: a stout old tree, wider than tall. The seed moves its lean, its fork, its limbs, its clumps and its
    colour; nothing is flipped and there is no knothole. Foot at (OW / 2, OH - 8)"""
    rng = np.random.default_rng(seed * 101 + 7)
    c = Cv(OW, OH)
    fx, fy = OW // 2, OH - 8
    lean = rng.uniform(-10, 10)
    top = fy - rng.uniform(44, 50)
    fork = fx + lean
    # limbs, behind the leaves and showing through them
    ends = []
    for s, (dx, dy) in enumerate(((-44, -34), (40, -40), (-14, -58), (22, -62))):
        e = (fork + dx + rng.uniform(-9, 9), top + dy + rng.uniform(-8, 8))
        ends.append(e)
    trunk = Cv(OW, OH)
    for q, e in enumerate(ends):
        mid = (fork + (e[0] - fork) * .45, top + (e[1] - top) * .35 - 3)
        limb(trunk, [(fork, top + 8), mid, e], 5.4 if q < 2 else 4.2, 2, seed + q)
    ys, xs = np.mgrid[0:OH, 0:OW].astype(float)
    bole(trunk, fx, fy, fork, top, seed)
    # clumps: a ring of big ones round a middle, three or four small at the rim
    cx, cy = fork * .7 + fx * .3 + rng.uniform(-3, 3), top - 47
    W2, H2 = 72 + rng.uniform(-4, 5), 54 + rng.uniform(-3, 4)
    lobes = []
    n = int(rng.integers(9, 11))
    ph = rng.uniform(0, 6.28)
    for i in range(n):
        a = ph + i * 2 * np.pi / n + rng.uniform(-.2, .2)
        r = rng.uniform(.62, .78)
        lobes.append((cx + np.cos(a) * W2 * r, cy + np.sin(a) * H2 * r, rng.uniform(18, 27), rng.uniform(14, 20), 8 + 16 * np.sin(a) + rng.uniform(-3, 3)))
    for i in range(5):
        a = rng.uniform(0, 6.28)
        r = rng.uniform(.1, .38)
        lobes.append((cx + np.cos(a) * W2 * r, cy + np.sin(a) * H2 * r, rng.uniform(20, 27), rng.uniform(16, 21), 14 + 14 * np.sin(a) * r + rng.uniform(0, 8)))
    for i in range(4):
        a = rng.uniform(3.3, 6.1) if i < 2 else rng.uniform(-.2, 3.3)
        lobes.append((cx + np.cos(a) * W2 * .92, cy + np.sin(a) * H2 * .92, rng.uniform(9, 13), rng.uniform(7, 10), 6 + rng.uniform(-3, 9)))
    lobes = [(np.clip(x, rx + 4, OW - rx - 5), max(y, ry + 4), rx, ry, d) for (x, y, rx, ry, d) in lobes]
    # two windows low in the crown where a limb shows
    cut = np.zeros((OH, OW), bool)
    hue = rng.uniform(-.12, .22)
    ramp = [M(a, b, abs(hue)) for a, b in zip(RUSSET, GOLD if hue > 0 else [RUSSET[0], Y.OXB[1], Y.OXB[2], Y.OXB[3], Y.OXB[4], RUSSET[4]])]
    leaf, m, st = crown(OW, OH, lobes, seed, ramp, glob=(cx, cy, W2 * 1.06, H2 * 1.08), cut=cut)
    # the crown's shade on the trunk
    sh = trunk.m & (ys < cy + H2 + 16)
    drop(trunk, sh, [BARK], 1)
    drop(trunk, trunk.m & (ys < cy + H2 + 8), [BARK], 1)
    ring_out(trunk)
    ring_out(leaf)
    c.over(trunk)
    c.over(leaf)
    return c


BUW, BUH = 56, 46


def bush(kind='gold', seed=1):
    """a bush: a low crown on the ground, five or six clumps. Foot at (BUW / 2, BUH - 5)"""
    rng = np.random.default_rng(seed * 57 + 3)
    lob = []
    cx, cy = BUW / 2, 25
    n = int(rng.integers(5, 7))
    for i in range(n):
        a = np.pi * (1 + i / (n - 1)) + rng.uniform(-.15, .15)
        lob.append((cx + np.cos(a) * 14 * rng.uniform(.85, 1.1), cy + 5 + np.sin(a) * 13 * rng.uniform(.8, 1.1), rng.uniform(9, 12), rng.uniform(8, 10), 2 + rng.uniform(0, 5)))
    for (x, r) in ((-10, 10), (1, 12), (12, 9)):
        lob.append((cx + x + rng.uniform(-2, 2), cy + 8 + rng.uniform(-1, 2), r, r * .82, 9 + rng.uniform(0, 3)))
    lob = [(np.clip(x, rx + 3, BUW - rx - 4), min(max(y, ry + 3), BUH - 6 - ry), rx, ry, d) for (x, y, rx, ry, d) in lob]
    c, m, st = crown(BUW, BUH, lob, seed, GOLD if kind == 'gold' else GREEN, dens=1.08, glob=(cx, cy + 2, 24, 18))
    ring_out(c)
    return c


# ================================================================ his unfinished work
END = ['#6a4438', '#a57c58', '#c49e72', '#dcbf90']                                                       # a sawn end: heart, face, lit face, the edge in the sun


def log_end(c, x, y, r, kind='r', t=0, long=0):
    """one log seen end on: a bark rim, a dull tan face lit on its upper left, one dark heart off its middle. kind: r round,
    h split in half (flat side up), v split (flat side left), w a wedge. long: how much of its bark shows behind it"""
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    if long:
        b = (np.abs(xs - x) <= r) & (ys <= y) & (ys >= y - long - np.sqrt(np.clip(r * r - (xs - x) ** 2, 0, None)) * .55)
        c.on(b, BARK[3])
        c.on(b & (xs < x - r * .4), BARK[4])
        c.on(b & (xs > x + r * .3), BARK[2])
        c.on(b & (np.abs(xs - x + 1) < .6) & (ys > y - long + 2) & (ys < y - r + 3), BARK[1])
        c.on(edge(b), OUT)
    q = ((xs - x) / r) ** 2 + ((ys - y) / r) ** 2 <= 1.08
    if kind == 'h':
        q &= ys >= y - 1
    elif kind == 'v':
        q &= xs >= x - 1.5
    elif kind == 'w':
        q &= (ys - y) >= (x - xs) * .9 - 1
    c.on(q, BARK[1])
    i = edge(q)
    inn = q & ~i
    c.on(inn, END[1 + (t > 0)])
    l = -.6 * (xs - x) - .8 * (ys - y)
    c.on(inn & (l > r * .42), END[2 + (t > 0)])
    c.on(inn & (l < -r * .5), END[0] if t < 0 else END[1])
    c.on(i, OUT)
    if r > 3:
        c.px(int(x + 1), int(y + (1 if kind != 'h' else 2)), END[0])
        c.px(int(x), int(y + (1 if kind != 'h' else 2)), END[0])
        if t >= 0 and kind == 'r':
            c.px(int(x + 1), int(y), END[0])


def woodpile():
    """split wood stacked between two stakes, its top rough, a few pieces not yet stacked. Foot row 45"""
    c = Cv(74, 50)
    for (x, y, h) in ((6, 44, 34), (62, 44, 31)):                                                       # the stakes
        c.box(x - 2, y - h, x + 2, y, BARK[2])
        c.r(x - 1, y - h + 1, x - 1, y - 1, BARK[4])
        c.r(x + 1, y - h + 2, x + 1, y - 1, BARK[1])
        c.r(x - 1, y - h + 1, x + 1, y - h + 1, END[2])
    c.r(8, 20, 60, 44, OUT)
    rows = [
        [(12, 39.5, 4.6, 'r', 0), (21, 40, 4.4, 'h', 1), (30, 39, 5.2, 'r', -1), (40, 40, 4.4, 'w', 0), (48, 39.5, 4.6, 'r', 1), (56, 40, 4, 'v', -1)],
        [(11.5, 31, 4.3, 'v', 1), (20, 32, 5, 'r', 0), (30, 30.5, 4.2, 'h', 0), (38.5, 31.5, 5, 'r', 1), (47, 31, 4.2, 'w', -1), (55.5, 32, 4.6, 'r', 0)],
        [(12, 23, 4.6, 'r', -1), (21.5, 23.5, 4.4, 'w', 1), (30, 22.5, 4.4, 'r', 0), (39.5, 23.5, 4.2, 'h', 1), (48, 23, 4.8, 'r', 0), (56, 24, 4, 'r', -1)]]
    tops = [(55.5, 23, 4.4, 'r', -1, 5), (12.5, 20.5, 4.6, 'r', 0, 5), (21.5, 16.5, 4.8, 'r', 1, 5), (31, 15.5, 4.8, 'v', 0, 5), (40.5, 16, 5, 'r', 0, 5), (49, 18, 4.4, 'r', 1, 5)]
    for r in rows:
        for q in r:
            log_end(c, *q)
    for q in tops:
        log_end(c, *q)
    # two on the ground in front, not stacked yet
    c.grid(60, 40, """
..ooooooo..
.oddccbbao.
oeddcccbaao
oqwdcccbbao
oqqwccbbao.
.oqqobbao..
..ooooooo..
""", {'o': OUT, 'a': BARK[0], 'b': BARK[1], 'c': BARK[2], 'd': BARK[3], 'e': BARK[4], 'q': END[2], 'w': END[3]})
    return c


def block():
    """the chopping block: a wide old stump, its top cut about, the axe left standing in it. Foot row 45"""
    c = Cv(56, 50)
    ys, xs = np.mgrid[0:50, 0:56].astype(float)
    cx, cy, rx, ry = 22, 30, 15, 6
    u = np.clip((xs - cx) / rx, -1, 1)
    arc = np.sqrt(1 - u * u)
    side = (np.abs(xs - cx) <= rx + np.clip(ys - 40, 0, 3) * .7) & (ys >= cy) & (ys <= 39 + ry * np.sqrt(np.clip(1 - ((xs - cx) / (rx + 2)) ** 2, 0, 1)))
    s = (xs - cx) / (rx + 1)
    for q, (a, b) in enumerate(((-2, -.55), (-.55, .1), (.1, .6), (.6, 2))):
        c.on(side & (s >= a) & (s < b), BARK[3 - q])
    for (x, y0, y1, t) in ((9, 34, 40, 4), (13, 37, 44, 1), (17, 36, 41, 1), (18, 37, 42, 4), (23, 38, 45, 1), (28, 36, 42, 0), (32, 35, 41, 0)):
        c.r(x, y0, x, y1, BARK[t], side)
    c.on(edge(side), OUT)
    top = ((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2 <= 1.04
    c.on(top, END[2])
    c.on(top & (((xs - cx + 2) / (rx - 2)) ** 2 + ((ys - cy + 1) / (ry - 1.4)) ** 2 <= 1), END[3])
    c.on(top & (((xs - cx) / (rx - 4)) ** 2 + ((ys - cy) / (ry - 2)) ** 2 <= 1), END[2])
    c.on(edge(top), OUT)
    for (xa, xb, y) in ((13, 17, 31), (27, 32, 29), (15, 19, 27), (24, 28, 33)):                             # old cuts, all one way
        c.r(xa, y, xb, y, END[0], top & ~edge(top))
    c.r(21, 31, 24, 31, END[1])
    # the axe: head down in the wood, haft away to the upper right
    P = lambda a, b: (20 + a * .42 + b * .86, 27 + a * .90 - b * .50)
    haft = Y.poly(56, 50, [P(-2.6, -1), P(-2.6, 34), P(1.0, 34.5), P(1.0, -1)])
    c.on(haft, Y.DECK[3])
    a_ = (xs - 20) * .42 + (ys - 27) * .90
    b_ = (xs - 20) * .86 - (ys - 27) * .50
    c.on(haft & (a_ < -.9), Y.DECK[4])
    c.on(haft & (b_ > 27), Y.DECK[2])
    c.on(edge(haft), OUT)
    head = Y.poly(56, 50, [P(-5.5, -3.4), P(-5.5, 3.2), P(0, 3.0), P(5.2, 5.6), P(5.6, -5.4), P(0, -3.2)])
    c.on(head, Y.IRN[3])
    c.on(head & (b_ < -1), Y.IRN[4])
    c.on(head & (a_ > 2.6), '#c9ccd0')
    c.on(head & (b_ > 1.6) & (a_ < 2), Y.IRN[2])
    c.on(edge(head), OUT)
    bite = top & (a_ > 5.2) & (np.abs(b_) < 6.5)
    c.on(bite & (a_ < 6.6), OUT)
    c.on(bite & (a_ >= 6.6) & (a_ < 7.8), END[0])
    for (x, y, g) in ((41, 43, 0), (4, 44, 1), (47, 40, 1), (38, 47, 1)):                                     # chips
        c.grid(x, y, ("oooo\noqwo\n.ooo", "ooo\noqo\n.oo")[g], {'o': OUT, 'q': END[3], 'w': END[2]})
    return c


TURNIP = """
.g..G.g..
.gG.Gg.g.
..gGGgG..
...GGG...
..ovvvo..
.owvvvpo.
owwvvppuo
owwwppuuo
.owwwpuo.
..ooooo..
"""
PUMP = """
.....oGo.....
..oooGgooo...
.oedoddcdbo..
oeeddcddcbbo.
oedddcddcbbao
oeddcddcbbbao
odddcddcbbaao
.oddcdcbbbao.
..ooooooooo..
"""


def box():
    """the shipping box at the gate: a deep slatted bin, its lid thrown back on its hinges, an arrow painted on the front, half full.
    Foot row 53"""
    c = Cv(60, 58)
    W = [Y.DECK[0], M(Y.WMID[2], Y.AUB[2], .4), M(Y.WMID[3], Y.AUB[3], .55), M(Y.WMID[4], Y.COP[4], .4), M(Y.WMID[5], Y.OCH[4], .4)]
    x0, x1 = 7, 52
    # the lid, standing open behind: its inside, two battens
    c.box(x0 + 1, 3, x1 - 1, 20, W[1])
    for (y, t) in ((4, 2), (9, 1), (14, 1)):
        c.r(x0 + 2, y, x1 - 2, y + 3, W[t + 1])
        c.r(x0 + 2, y, x1 - 2, y, W[min(4, t + 2)])
        c.r(x0 + 2, y + 4, x1 - 2, y + 4, OUT if y < 14 else W[1])
    for x in (x0 + 6, x1 - 10):
        c.box(x, 3, x + 4, 20, W[2])
        c.r(x + 1, 4, x + 1, 19, W[3])
    c.r(x0 + 24, 9, x0 + 31, 9, OUT)
    # the inside: dark, then what is in it
    c.box(x0, 18, x1, 30, DARK2)
    c.r(x0 + 1, 19, x1 - 1, 20, W[0])
    straw = [M(Y.OCH[2], W[1], .4), Y.OCH[3], Y.OCH[4]]
    for i, x in enumerate(range(x0 + 1, x1)):
        h = (2, 4, 3, 5, 3, 4, 2, 5, 4, 3)[i * 7 % 10]
        c.r(x, 29 - h, x, 30, straw[(i * 5) % 3])
    g = {'o': OUT, 'g': Y.SMR[4], 'G': Y.SMR[3], 'v': '#8d5490', 'p': '#c9a5c0', 'u': '#93688f', 'w': '#efe3d2', 'e': '#f2a04a', 'd': '#dc7a30', 'c': '#a8502a', 'b': '#bf5f2c', 'a': '#7f3a2c'}
    c.grid(12, 17, TURNIP, g)
    c.grid(20, 19, TURNIP, g)
    c.grid(30, 19, PUMP, g)
    c.grid(42, 18, TURNIP, g)
    # the front: four slats between posts, dark between them
    c.r(x0, 28, x1, 52, OUT)
    for i, (y, h) in enumerate(((29, 5), (35, 5), (41, 5), (47, 4))):
        t = (3, 2, 3, 2)[i]
        c.r(x0 + 1, y, x1 - 1, y + h - 1, W[t])
        c.r(x0 + 1, y, x1 - 1, y, W[4])
        c.r(x0 + 1, y + h - 1, x1 - 1, y + h - 1, W[1])
        xa = (18, 34, 24, 40)[i]
        c.r(xa, y + 2, xa + 7, y + 2, W[t - 1])
    c.r(x0 + 30, 47, x0 + 34, 50, OUT)                                                                        # a slat with its foot kicked in
    c.r(x0 + 29, 48, x0 + 29, 50, W[1])
    ys, xs = np.mgrid[0:58, 0:60]                                                                               # the arrow: out, down the lane
    ar = ((xs >= 16) & (xs <= 30) & (ys >= 35) & (ys <= 39)) | ((xs >= 31) & (xs <= 41) & (np.abs(ys - 37) <= (41 - xs) * .85))
    ar &= ~((xs + ys * 2) % 13 == 0) | (xs > 24)
    slat = ~(c.a[..., :3] == np.array(rgb(OUT), np.uint8)).all(-1)
    c.on(ar & slat, '#e3d2ac')
    c.on(ar & slat & ((ys == 33) | (ys == 39)), '#bfa680')
    for (x, t) in ((x0 - 1, 3), (x1 - 4, 1)):
        c.box(x, 26, x + 5, 53, W[t])
        c.r(x + 1, 27, x + 1, 52, W[min(4, t + 1)])
        c.r(x + 4, 27, x + 4, 52, W[max(0, t - 1)])
        c.r(x + 1, 27, x + 4, 27, W[min(4, t + 1)])
        for y in (31, 43):
            c.px(x + 2, y, Y.IRN[1])
    # rope at the shaded side
    c.grid(52, 33, ".oo.\norro\n.oro\n.oro\norro\norso\n.oso\n..o.", {'o': OUT, 'r': Y.TAN[4], 's': Y.TAN[2]})
    return c


DARK2 = Y.DARK
CROW = """
.....ooo....
....oabao...
..ggoaeao...
...ooabao...
....oabbao..
...obbccbao.
...obcccbbao
...oabccbbao
....oabbbbao
.....ooabbbo
......lolabo
......l.l.oo
"""


def crow():
    """one crow, for a fence rail: a cool sheen along its back"""
    c = Cv(14, 13)
    c.grid(1, 0, CROW, {'o': '#1b1620', 'a': '#2a2433', 'b': '#3a3648', 'c': '#56587a', 'e': '#d9c27a', 'g': '#4a4450', 'l': '#1b1620'})
    return c


# ================================================================ the ground, strewn
GR = ['#4c5533', '#646b38', '#80843f', '#99974b', '#bfae62']                      # root, shade, the field, a lit blade, a dry tip
DR = ['#74523f', '#926c4f', '#af875f', '#bd9a70', '#cbad83']                      # wet shade, a rut, the yard, trodden, a lip in the sun
TUFT = ("""
....e.....
.e..d..e..
.d.ed.ed..
..dcd.dd.e
.cdcddcdd.
b.cccccdc.
.bcbccbcb.
..baabbab.
...aaaaa..
""", """
...e...e..
e..de.ed..
d.edd.dd.e
cd.cdcdcd.
.ccccdccd.
.bccbccbc.
..babbaab.
...aaaaa..
""", """
..e...
..d.e.
e.dcd.
dcdcd.
.cccc.
.bcbcb
..aab.
""", """
.....e..
..e.ed.e
.ed.dc.d
.dcdccd.
..ccbcc.
..bcabb.
...aaa..
""", """
.e...
.d.e.
dc.d.
.ccd.
.bab.
""", """
...e.
.e.d.
.dcd.
.bcb.
..a..
""")
TS = [[r for r in t.strip('\n').split('\n')] for t in TUFT]
TPAL = {'a': GR[0], 'b': GR[1], 'c': M(GR[1], GR[2], .35), 'd': GR[3], 'e': GR[4]}


def tuft(k, dry=False):
    c = Cv(12, 11)
    p = dict(TPAL)
    if dry:
        p.update({'c': GR[2], 'd': GR[4], 'e': '#d6c67e', 'b': M(GR[1], '#8a6b3c', .5)})
    c.grid(1, 10 - len(TS[k]), '\n'.join(TS[k]), p)
    return c


def wisp(seed, n=11, h=20, dry=.4):
    """standing hay: long blades from one root, bowed over by the wind off the left, dark at the root and gold at the tip"""
    rng = np.random.default_rng(seed)
    c = Cv(34, 30)
    B = []
    for i in range(n):
        x = 13 + rng.uniform(-4.5, 5)
        L_ = h * rng.uniform(.5, 1.05)
        bow = rng.uniform(-.25, .95) * 9
        B.append((rng.uniform(0, 1), x, L_, bow, rng.random() < dry))
    for (_, x, L_, bow, d) in sorted(B):
        for t in np.linspace(0, 1, int(L_ * 1.6)):
            X, Y_ = 13 + (x - 13) * (.55 + .95 * t) + bow * t ** 2.1, 27 - .16 * (x - 13) ** 2 * .5 - L_ * (t - .16 * max(0, bow) / 9 * t ** 3)
            k = 0 if t < .16 else 1 if t < .36 else (3 if d else 2) if t < .72 else 4 if d else 3
            c.px(int(round(X)), int(round(Y_)), GR[k])
            if t < .45:
                c.px(int(round(X)) + 1, int(round(Y_)), GR[max(0, k - 1)])
        if d and L_ > h * .7:                                                                                       # a seed head
            for q in range(3):
                c.px(int(round(X)) + q // 2, int(round(Y_)) + q, ('#d9c27a', '#cbae62', '#a98a48')[q])
    return c


def drift(w, h, seed, dry=.12, dens=1.0):
    """a drift of grass, a decal: tufts crowded at its heart and thinning to singles, strokes trailing off downwind. Its shape is
    two or three overlapping streaks, never an oval"""
    rng = np.random.default_rng(seed)
    c = Cv(w + 14, h + 14)
    st = [(rng.uniform(.15, .45), rng.uniform(.3, .7), rng.uniform(.22, .36), rng.uniform(.22, .36)), (rng.uniform(.5, .85), rng.uniform(.25, .75), rng.uniform(.2, .34), rng.uniform(.18, .3)),
          (rng.uniform(.3, .7), rng.uniform(.3, .7), rng.uniform(.2, .3), rng.uniform(.16, .28))]
    f = lambda x, y: max(1 - ((x / w - a) / p) ** 2 - ((y / h - b) / q) ** 2 for a, b, p, q in st)
    pts = []
    for _ in range(int(w * h * dens / 9)):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        v = f(x, y)
        if v < -.9 or rng.random() > .20 + .8 * max(0, v):
            continue
        dm = 5.2 if v > .3 else 7.5 if v > -.1 else 11
        if all((x - a) ** 2 + ((y - b) * 1.7) ** 2 > dm * dm for a, b, _ in pts):
            pts.append((x, y, v))
    for (x, y, v) in sorted(pts, key=lambda p: p[1]):
        k = int(rng.integers(0, 4)) if v > .25 else int(rng.choice([2, 3, 4, 5])) if v > -.2 else int(rng.choice([4, 5, 5]))
        t = tuft(k, rng.random() < dry)
        c.over(t, int(x) + 1, int(y) + 1)
    return c


STONES = ("""
..dee..
.dddcc.
ddccccb
bcccbba
.aaaaa.
""", """
.dee.
ddccb
bccba
.aaa.
""", """
dec
cba
.a.
""", """
.dde...
ddcccc.
bcccbba
.aaaaa.
""", """
de
ba
""")


def stone(k):
    c = Cv(9, 7)
    c.grid(1, 1, STONES[k], {'a': DR[0], 'b': Y.STON[1], 'c': Y.STON[2], 'd': Y.STON[3], 'e': Y.STON[4]})
    return c


# ================================================================ tilled soil
SO = ['#573c36', '#6b4a3c', '#805b45', '#986f51', '#ab8462']
WE = ['#35262d', '#443234', '#543d3b', '#664b45', '#7c5f56']
SW, SH_ = 320, 256


def _per(x, n, a, seed):
    """a smooth wobble that closes on itself after n px"""
    rng = np.random.default_rng(seed)
    return a * sum(rng.uniform(.4, 1) / k ** .8 * np.sin(2 * np.pi * x / n * k + rng.uniform(0, 6.28)) for k in (1, 2, 3, 5, 8, 13))


def soil_tex(wet=False):
    """the tilled ground as one texture in world space, 10 squares by 8, seamless: every furrow has its own depth and wander, a
    lumpy crest in the light, a long quiet face, and a trough in the shade; clods of three sizes, rolled where they fell"""
    P = WE if wet else SO
    rng = np.random.default_rng(8)
    hs = []
    while sum(hs) < SH_ - 14:
        hs.append(int(rng.integers(9, 14)))
    hs.append(SH_ - sum(hs))
    if hs[-1] > 14:
        hs[-1:] = [hs[-1] // 2, hs[-1] - hs[-1] // 2]
    x = np.arange(SW)
    n = len(hs)
    B = [5 + sum(hs[:r]) + _per(x, SW, 1.5, 50 + r) + _per(x, SW // 5, .5, 90 + r) for r in range(n)]
    B.append(B[0] + SH_)
    top, side, size = [], [], []
    for r in range(n):                                                                                  # each ridge is a row of heaps the hoe left, none the same width or height
        e = [int(rng.integers(0, 9))]
        while e[-1] < SW - 9:
            e.append(e[-1] + int(rng.choice([5, 7, 9, 12, 16, 22, 30])))
        e[-1] = SW + e[0]
        t, k, z = np.zeros(SW), np.zeros(SW), np.zeros(SW)
        for a0, a1 in zip(e, e[1:]):
            hi = rng.uniform(.6, 3.6)
            for q in range(a0, a1):
                u = (q - a0 + .5) / (a1 - a0) * 2 - 1
                t[q % SW], k[q % SW], z[q % SW] = hi * np.sqrt(max(0, 1 - abs(u) ** 1.7)), u, hi
        top.append(t)
        side.append(k)
        size.append(z)
    a = np.zeros((SH_, SW, 3), np.uint8)
    for r in range(n):
        nx = (r + 1) % n
        for X in range(SW):
            y0, y1 = int(round(B[r][X] - top[r][X] + 1)), int(round(B[r + 1][X] - top[nx][X] + 1))
            h = y1 - y0
            u, z = side[r][X], size[r][X]
            up = (0 if u > .7 and z > 1.6 else 1) + (z > 1.2 and u < .5) + (z > 2.6 and -.7 < u < .1)                                      # the light catches a heap's left shoulder and lets go of its right
            for y in range(y0, y1):
                p = y - y0
                t = 3 if p < up else 2
                if u > .7 and p < z - .9 and z > 2:
                    t = 1                                                                               # its right flank, rounding away
                if p >= h - 3 - (z > 3):
                    t = min(t, 1)
                if p >= h - (2 if size[nx][X] > 2.4 else 1) and not (size[nx][X] < 1.7 and abs(side[nx][X]) < .7):
                    t = 0                                                                               # the trough, broken where the next heap is low
                a[y % SH_, X] = rgb(P[t])
    for q, (cx, cy) in enumerate(Y.scatter(rng, 120, SW, SH_, 13)):
        g = ('.eed.\nedddc\ndcccb\n.aaa.', '.ed.\neddc\n.aa.', 'edc\n.a.', '.eedd..\neddddcc\nddddccb\ndccccbb\n.bbaaa.')[(q * 5) % 4 if q % 5 else 3]
        pal = {'e': P[4], 'd': P[3], 'c': P[2], 'b': P[1], 'a': P[0]}
        for j, row in enumerate(g.split('\n')):
            for i, ch in enumerate(row):
                if ch != '.':
                    a[(int(cy) + j) % SH_, (int(cx) + i) % SW] = rgb(pal[ch])
    return a


_ST = {}


def soil_cut(i, j, up=True, dn=True, lf=True, rt=True):
    """where the soil is in a square at the plot's edge, and what its edge does: (mask, shade), shade -2, -1 or +1 step"""
    wx, wy = (i % 3) * 32 + np.arange(32), (j % 3) * 32 + np.arange(32)
    e = lambda q, sd: 2 + np.round(_per(q, 96, .95, sd))
    et, eb, el, er = e(wx, 1), e(wx, 2), e(wy, 3), e(wy, 4)
    y, x = np.mgrid[0:32, 0:32]
    m = np.ones((32, 32), bool)
    d = np.zeros((32, 32), int)
    if not up:
        m &= y >= et[None]
        d = np.where(y < et[None] + 2, -2, np.where(y < et[None] + 4, -1, d))
    if not dn:
        m &= y <= 31 - eb[None]
        d = np.where(y >= 31 - eb[None] - 1, 1, d)
    if not lf:
        m &= x >= el[:, None]
        d = np.where((x < el[:, None] + 1) & (d == 0), -1, d)
    if not rt:
        m &= x <= 31 - er[:, None]
    for (o, X2, Y2) in ((not up and not lf, x, y), (not up and not rt, 31 - x, y), (not dn and not lf, x, 31 - y), (not dn and not rt, 31 - x, 31 - y)):
        if o:
            m &= (12 - X2).clip(0) ** 2 + (12 - Y2).clip(0) ** 2 < 122
    return m, d


def soil_wet(i, j, up=True, dn=True, lf=True, rt=True):
    """how far the water has gone in a watered square: up/dn/lf/rt, that neighbour is wet too"""
    wx, wy = (i % 3) * 32 + np.arange(32), (j % 3) * 32 + np.arange(32)
    e = lambda q, sd: 4 + np.round(_per(q, 96, 1.7, sd))
    y, x = np.mgrid[0:32, 0:32]
    m = np.ones((32, 32), bool)
    if not up:
        m &= y >= e(wx, 11)[None]
    if not dn:
        m &= y <= 31 - e(wx, 12)[None]
    if not lf:
        m &= x >= e(wy, 13)[:, None]
    if not rt:
        m &= x <= 31 - e(wy, 14)[:, None]
    return m


def soil2(i, j, up=True, dn=True, lf=True, rt=True, wn=None):
    """one square, from the textures and the two sets of edges, as the game will put it together"""
    for w in (0, 1):
        if w not in _ST:
            _ST[w] = soil_tex(bool(w))
    X, Y_ = (i * 32) % SW, (j * 32) % SH_
    t = _ST[0][Y_:Y_ + 32, X:X + 32].copy()
    m, d = soil_cut(i, j, up, dn, lf, rt)
    idx = np.zeros((32, 32), int)
    for q in range(5):
        idx[(t == rgb(SO[q])).all(-1)] = q
    idx = np.clip(idx + d, 0, 4)
    pal = np.array([rgb(c) for c in SO], np.uint8)
    out = pal[idx]
    if wn is not None:
        k = soil_wet(i, j, *wn)
        out[k] = np.array([rgb(c) for c in WE], np.uint8)[idx][k]
    c = Cv(32, 32)
    c.a[m, :3] = out[m]
    c.a[m, 3] = 255
    return c


# ================================================================ the fence going away
POSTV = """
...ooooo...
.ooeeeeeoo.
oeeeqeeeddo
oeeqwqeeddo
oodeeqeddoo
odoooooooao
odccbbbbbao
odccbcbbbao
odccbcbbbao
odcccbbbbao
odccbbbcbao
odccbbbcbao
odcbbbbcbao
odccbbbbbao
odccbcbbbao
odccbcbbbao
odccbbbbbao
odcccbbbbao
odccbbcbbao
odccbbcbbao
odcbbbbbbao
odccbbbbbao
odccbbbbbao
odcccbbbbao
occbbbbbaao
ocbbbbbbaao
oobbbbbaaoo
.ooooooooo.
"""


def fence_away():
    """the run going away: posts with a wide pale sawn top, and between them one narrow rail over
    another, the high one lit along its left and the low one in its shade. Two squares up from its post; foot row 99, posts 11 px, rails 6"""
    P = {}
    F = Y.FEN
    pal = {'o': OUT, 'a': F[0], 'b': F[1], 'c': F[2], 'd': F[3], 'e': M(F[4], '#f0dcb0', .45), 'q': F[3], 'w': F[1]}
    for name, s in (('v_a', 0), ('v_b', 1)):
        c = Cv(18, 102)
        for y in range(37, 78):
            b = int(round((.9 if s else -.7) * np.sin((y - 37) / 41 * 3.14)))
            c.r(5 + b, y, 10 + b, y, OUT)
            c.r(6 + b, y, 6 + b, y, F[4])
            c.r(7 + b, y, 7 + b, y, F[3] if (y + 9 * s) % 23 > 6 else F[2])
            c.r(8 + b, y, 9 + b, y, F[1])
            if (y + 7 * s) % 19 > 3:
                c.px(8 + b, y, F[2])
        c.grid(2, 72, POSTV, pal)
        P[name] = c
    return P


def short_bay(c, n):
    """the same piece for a bay n px long (32 to 64), where the run has to meet a corner"""
    q = Cv(c.w, c.h)
    q.over(c)
    q.a[:37 + 64 - n] = 0
    return q


# ================================================================ polish variants, beside their locks
import contextlib


@contextlib.contextmanager
def _with(**k):
    """draw a locked piece with some of its parts swapped; everything is put back after"""
    old = {n: getattr(Y, n) for n in k}
    try:
        for n, v in k.items():
            setattr(Y, n, v)
        yield
    finally:
        for n, v in old.items():
            setattr(Y, n, v)


PLANE = ['#4b3438', '#7c6156', '#a78c72', '#c4ab8b', '#ddc9a4', '#f0e2c0']                  # boards that look at the sky: silver over tan, cooler than the walls
ROCKER = """
.oo...................
oeco..................
oedo..................
.oedo.................
.oedo.................
.oedo.................
..oedo................
..oedo................
..oedoooooooooo.......
..oedeeeeeeeedco......
...oddooooooooco......
...oedo......oco......
...oedo......oco......
...oedooooooooooooo...
...oeeeeeeeeeeeeeddo..
...oddddddddddddddco..
....ooooooooooooooo...
....oco.......oco.....
....oco.......oco.....
....oco.......oco.....
.oo.oco.......oco..oo.
oedoocooooooooocooodco
.oeeeddddddddddddddco.
..ooooooooooooooooo...
"""
BOOTS = """
.ooo.ooo..
oedoocbo..
oddooccbo.
odcoocbbo.
odcoocbboo
occooccbbbo
occcoobbbbo
.ooooooooo.
"""
IVY = ("""
.e..d..
eeddddc
.eddcc.
..ddc..
...c...
""", """
..e..d.
.eeddcc
edddcc.
..ddc..
..c....
""", """
.e.d.
eeddc
.ddc.
..c..
""", """
.ed.
eddc
.dc.
""")


def creeper2(w):
    """the creeper, thinner: stems first, then leaves hung along them one by one, close at the foot, far apart at the top, the
    boards showing between. Gold in the sun at the top, wine at the foot"""
    rng = np.random.default_rng(31)
    top = ['#6d3a2c', '#9a4d2c', '#c9732f', '#e79c3e', '#f6c566']
    low = [M(Y.OXB[1], Y.PLU[1], .4), '#6b2c30', '#963b32', '#bf5836', '#df8544']
    stems = [((224, 206), (221, 188), (226, 168), (222, 148), (226, 128), (221, 112)), ((221, 188), (213, 176), (215, 160), (211.5, 146)), ((226, 168), (230, 152), (229, 136)),
             ((222, 148), (215, 136), (216, 122)), ((224, 206), (212, 201), (203, 203)), ((224, 200), (232, 190), (231, 176))]
    path = []
    for s in stems:
        for a, b in zip(s, s[1:]):
            n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])))
            for q in range(n):
                x, y = a[0] + (b[0] - a[0]) * q / n + .8 * np.sin(q * .7), a[1] + (b[1] - a[1]) * q / n
                w.px(int(x), int(y), Y.DECK[0])
                w.px(int(x) + 1, int(y), OUT)
                path.append((x, y))
    L = Cv(w.w, w.h)
    soft = np.zeros((w.h, w.w), bool)
    pts = []
    for (x, y) in path:
        k = np.clip((206 - y) / 95, 0, 1)
        if rng.random() < .95 - .45 * k:
            sd = rng.choice([-1, 1])
            pts.append((y + rng.uniform(-1.5, 2), x + sd * rng.uniform(1, 6.5 - 2.5 * k), k, sd))
    got = []
    for (y, x, k, sd) in sorted(pts):
        if any((x - a) ** 2 + ((y - b) * 1.15) ** 2 < 21 for a, b in got):
            continue
        got.append((x, y))
        rp = [M(a, b, k ** .8) for a, b in zip(low, top)]
        t = 1 if sd < 0 or rng.random() < .3 else 0
        g = Cv(w.w, w.h)
        g.grid(int(x) - 3, int(y) - 2, IVY[int(rng.integers(0, 3)) if rng.random() < .82 else 3], {'e': rp[3 + t], 'd': rp[2 + t], 'c': rp[1 + t], 'b': rp[1]})
        q = np.pad(g.m, 1)
        L.on((q[:-2, 1:-1] | q[2:, 1:-1] | q[1:-1, :-2] | q[1:-1, 2:]) & ~g.m & ~L.m, OUT)
        rim = (q[:-2, 1:-1] | q[1:-1, :-2]) & ~g.m
        L.on(rim, M(rp[0], OUT, .5))
        soft |= rim
        soft &= ~g.m
        L.over(g)
    all_ = Cv(w.w, w.h)
    all_.over(w)
    all_.over(L)
    L.on(Y.edge(all_.m) & soft & L.m, OUT)                                                                  # past the house's corner a leaf wears the full outline
    w.over(L)


_loft, _door = Y.loft, Y.door


def loft2(w):
    """the loft window, its right curtain held aside at the height of a hand"""
    _loft(w)
    x, y = 170, 80
    d = Y.GLASS[0]
    cu = [M(Y.WHT[1], Y.PLU[2], .3), M(Y.WHT[2], Y.PLU[3], .25), M(Y.WHT[3], Y.PLU[4], .15)]
    w.r(x + 4, y + 5, x + 10, y + 22, cu[1])
    w.r(x + 12, y + 5, x + 18, y + 22, cu[1])
    for xx in (x + 5, x + 8, x + 14, x + 17):
        w.r(xx, y + 5, xx, y + 22, cu[0])
    w.r(x + 6, y + 5, x + 6, y + 22, cu[2])
    for q, n in enumerate((0, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 1, 1, 1)):                                     # the gap, widest where it is held
        if n:
            w.r(x + 12, y + 8 + q, x + 11 + n, y + 8 + q, d)
    w.r(x + 17, y + 14, x + 18, y + 14, cu[2])
    w.r(x + 11, y + 4, x + 11, y + 23, Y.TRIM[2])
    w.r(x + 4, y + 13, x + 18, y + 13, Y.TRIM[2])


def house2():
    """the house with its polish: the floor and the steps catch the sky (a colour of their own, lit lips, the wall behind them a
    step into shade), a taller door, his chair at a man's size and turned to the lamp window, his boots by the door, the loft
    curtain held aside, a thinner creeper. The masses, the roofs and the lamp window are the lock's"""
    with _with(PEAVE=116, CHAIR='', creeper=creeper2, loft=loft2, door=lambda b, x, y: _door(b, x, y - 4)):
        L = Y.house()
    ys, xs = np.mgrid[0:Y.HH, 0:Y.HW]
    b, f = L['back'], L['front']
    wall = (xs >= 5) & (xs <= Y.WX0 - 1) & (ys >= 121) & (ys <= Y.WALLF - 1)
    door_ = (xs >= 72) & (xs <= 109)
    k = wall & ~door_
    b.a[k, :3] = np.round(b.a[k, :3] * np.array([.86, .82, .86])).astype(np.uint8)                          # the wall in the porch's shade
    # the floor: long boards from above, lit lips, a paler path from the door
    for i, (ya, yb) in enumerate(((173, 176), (177, 181), (182, 186), (187, 191), (192, 195))):
        t = 3
        b.r(3, ya, Y.WX0 + 1, yb, PLANE[t])
        b.r(3, yb, Y.WX0 + 1, yb, PLANE[2])                                                                  # quiet seams: a floor, not more steps
        if not i:
            b.r(3, ya, Y.WX0 + 1, ya + 1, PLANE[0])
    for (i, xj) in ((1, 24), (1, 60), (1, 118), (2, 42), (2, 104), (3, 16), (3, 70), (3, 128), (4, 34), (4, 96)):
        ya, yb = ((173, 176), (177, 181), (182, 186), (187, 191), (192, 195))[i]
        b.r(xj, ya, xj, yb - 1, PLANE[2])
    for (i, xa, xb) in ((1, 80, 101), (2, 78, 99), (3, 76, 105), (4, 78, 104)):
        ya, yb = ((173, 176), (177, 181), (182, 186), (187, 191), (192, 195))[i]
        b.r(xa, ya, xb, yb - 1, PLANE[4])
    b.r(Y.WX0 - 7, 173, Y.WX0 + 1, 190, PLANE[1])                                                                 # the front room's shade on it
    for y in (177, 182, 187):
        b.r(Y.WX0 - 7, y, Y.WX0 + 1, y, PLANE[2])
    b.r(3, 173, 3, 195, OUT)
    pal = {'o': OUT, 'e': Y.DECK[4], 'd': Y.DECK[3], 'c': Y.DECK[1], 'b': Y.DECK[0]}
    b.grid(28, 156, ROCKER, pal)
    b.grid(121, 170, BOOTS, {'o': OUT, 'e': '#a87850', 'd': '#7e5238', 'c': '#5e3b2e', 'b': '#432a28'})
    # the steps: pale treads from above, dark risers
    xa, xb = 73, 109
    y = Y.DECKF
    f.r(xa, y, xb, y, PLANE[5])
    for q in (0, 1):
        ty = y + 3 + q * 7
        f.r(xa, ty, xb, ty + 3, PLANE[3])
        f.r(xa + (8, 11)[q], ty, xb - (9, 7)[q], ty + 3, PLANE[4])
        f.r(xa, ty + 4, xb, ty + 4, PLANE[5])
        f.r(xa, ty + 5, xb, ty + 5, OUT)
        f.r(xa, ty + 6, xb, ty + 6, PLANE[0])
        f.r((xa + 22, xa + 15)[q], ty, (xa + 22, xa + 15)[q], ty + 3, PLANE[2])
    f.r(3, y, xa - 5, y, PLANE[4])
    f.r(xb + 5, y, Y.WX0, y, PLANE[4])
    w = Cv(Y.HW, Y.HH)
    for n in ('back', 'front', 'wing'):
        w.over(L[n])
    L['whole'] = w
    Y.tidy(w, [L[n] for n in ('back', 'front', 'wing', 'whole')], 6.5)
    return L


def gable_shadow():
    """the house's shadow on the ground, in the house's own shape: the front room's gable and the main roof laid down away from the
    sun, to the right and a little toward us. (image, dx, dy): where its top left goes from the house's"""
    W, H = Y.HW + 90, Y.HH + 60
    A, B = .30, .17                                                                                    # a wall one pixel tall reaches this far right, this far down
    m = np.zeros((H, W), bool)
    base = Y.FOOT
    for dz in range(0, 36, 1):                                                                          # the front room, front to back
        g = [(136, 0), (226, 0), (232, 98), (181, 164), (130, 98)]
        m |= Y.poly(W, H, [(x + h * A, base - dz + h * B) for x, h in g])
    for dz in range(0, 32):                                                                             # the main house behind the porch, and the porch itself
        g = [(3, 0), (150, 0), (150, 76), (3, 76)]
        m |= Y.poly(W, H, [(x + h * A * .3, base - dz + h * B) for x, h in g])
    ys, xs = np.mgrid[0:H, 0:W]
    m &= (xs - 227) < 5 + (ys - 168) * .62                                                               # the far eave's end, slanting back to the wall
    d = ndi.distance_transform_edt(m)
    out = np.zeros((H, W, 4), np.uint8)
    out[..., :3] = (38, 26, 44)
    out[..., 3] = np.where(m, 80, 0)
    out[m & (d <= 1), 3] = 40
    return out


def well2():
    """the well under a hood of two slopes, its gable to us like the front room's: the left slope in the sun, the right in shade"""
    c = Y.well()
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    keep = c.a.copy()
    c.a[:29] = 0
    for (x, t) in ((9, 2), (54, 1)):                                                                       # the posts run on up
        c.box(x, 24, x + 5, 34, Y.DECK[t])
        c.r(x + 1, 25, x + 1, 33, Y.DECK[t + 1])
        c.r(x + 4, 25, x + 4, 33, Y.DECK[t - 1])
    c.a[31:] = keep[31:]
    cx = 34
    rk = 13 + np.abs(xs - cx) * .56
    fr = (np.abs(xs - cx) <= 24) & (ys >= rk) & (ys <= 29)                                                    # the gable: three boards
    c.on(fr, Y.DECK[2])
    for y in (19, 24):
        c.r(0, y, c.w - 1, y, Y.DECK[1], fr)
        c.r(0, y + 1, c.w - 1, y + 1, Y.DECK[3], fr)
    c.box(8, 27, 60, 31, Y.DECK[2])
    c.r(9, 28, 59, 28, Y.DECK[4])
    drop(c, fr & (ys < rk + 6), [Y.DECK], 1)
    sl = (np.abs(xs - cx) <= 33) & (ys >= rk - 13) & (ys <= rk + 1)
    v = ys - (rk - 13)
    lt = sl & (xs < cx)
    shakes(c, lt, v, lambda x, q: 3 if q == 0 and x > 10 or q == 1 and 12 < x < 26 else 2, Y.ROOF, (7, 9, 8, 6), (7, 8), seed=2)
    shakes(c, sl & (xs >= cx), v, lambda x, q: 1, Y.ROOF, (8, 7, 9, 6), (7, 8), seed=5)
    Y.blob(c, sl, xs, v, 61, 11, 5, 3)
    c.on(edge(sl), OUT)
    rd = (np.abs(xs - cx) <= 2) & (ys >= rk - 14) & (ys <= 15)
    c.on(rd, Y.ROOF[2])
    c.on(rd & (xs < cx), Y.ROOF[4])
    c.on(rd & (xs == cx + 2), OUT)
    c.on(rd & (ys < rk - 13), OUT)
    rb = (np.abs(xs - cx) <= 34) & (ys >= rk) & (ys <= rk + 4)
    c.on(rb, Y.DECK[3])
    c.on(rb & (xs < cx) & (ys < rk + 2.2), Y.DECK[4])
    c.on(rb & (xs >= cx), Y.DECK[2])
    c.on(edge(rb), OUT)
    return c


def moon(c, k=1.0):
    """the cold edge: where a shape's outline looks up or up and left at the moon, one crisp line of it, and the planes that face the
    sky a breath of it. A layer of light, drawn over the dark at night (screen), so a shape is still a shape past the lamp"""
    m = c.m
    p = np.pad(m, 2)
    up = m & ~p[:-4, 2:-2]                                                                                    # nothing two rows above
    up |= m & ~p[1:-3, 2:-2]
    lf = m & ~p[2:-2, 1:-3]
    out = np.zeros(m.shape + (4,), np.uint8)
    out[..., :3] = (96, 122, 176)
    a = np.where(up, 105, np.where(lf, 58, 0))
    out[..., 3] = np.round(a * k)
    return out
