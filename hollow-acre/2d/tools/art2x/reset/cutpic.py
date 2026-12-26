#!/usr/bin/env python3
"""cutpic.py: the cutscenes' close-ups at the game's own density (docs/CLOSEUPS.md). One picture pixel is one sprite pixel.

A picture is a few layers of INDEXES (a material and its step), so one drawing serves every hour: PAL[hour] gives the steps their colours. Flat clean clusters
only: every field is cut at whole steps and swept (no cluster under `least` px), never dithered, never blurred, nothing scaled.
  python3 -I cutpic.py acre [out dir]        the layers, and a composed picture at 1x to look at
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(HERE, '..', '..', '..', 'spr', 'v3')

def hx(s): return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
def rng(n): return np.random.RandomState(n)
def noise(w, h, sx, sy, seed, octs=3):
    """smooth noise 0..1, sx by sy px a lump"""
    out = np.zeros((h, w)); amp = 1; tot = 0; r = rng(seed)
    for o in range(octs):
        gw, gh = int(w / sx) + 4, int(h / sy) + 4; g = r.rand(gh, gw)
        yy = np.arange(h) / sy; xx = np.arange(w) / sx
        c = nd.map_coordinates(g, np.meshgrid(yy, xx, indexing='ij'), order=3, mode='wrap'); out += c * amp; tot += amp; amp *= .5; sx = max(2, sx / 2); sy = max(1.5, sy / 2)
    out /= tot; lo, hi = np.percentile(out, 1), np.percentile(out, 99); return np.clip((out - lo) / (hi - lo), 0, 1)
def ring(w, h, sx, sy, seed, octs=3):
    """the same noise, joined up with itself left to right, for a layer that slides on for ever"""
    out = np.zeros((h, w)); amp = 1; tot = 0; r = rng(seed)
    for o in range(octs):
        gw, gh = max(2, int(round(w / sx))), int(h / sy) + 4; g = r.rand(gh, gw); c = nd.map_coordinates(np.hstack([g] * 3), np.meshgrid(np.arange(h) / sy, np.arange(w) / w * gw + gw, indexing='ij'), order=3, mode='wrap')
        out += c * amp; tot += amp; amp *= .5; sx = max(2, sx / 2); sy = max(1.5, sy / 2)
    out /= tot; lo, hi = np.percentile(out, 1), np.percentile(out, 99); return np.clip((out - lo) / (hi - lo), 0, 1)
def sweep(a, least=8, mask=None):
    """clusters smaller than `least` px go to the neighbour they touch most"""
    a = a.copy()
    for v in np.unique(a):
        lab, n = nd.label(a == v)
        if not n: continue
        size = np.bincount(lab.ravel()); small = np.where((size < least) & (np.arange(len(size)) > 0))[0]
        if not len(small): continue
        for i, sl in enumerate(nd.find_objects(lab)):
            if sl is None or size[i + 1] >= least: continue
            y0, y1, x0, x1 = max(0, sl[0].start - 1), sl[0].stop + 1, max(0, sl[1].start - 1), sl[1].stop + 1
            m = lab[y0:y1, x0:x1] == i + 1; ring = nd.binary_dilation(m) & ~m; q = a[y0:y1, x0:x1][ring]
            if len(q): a[y0:y1, x0:x1][m] = np.bincount(q).argmax()
    return a
class Lay:
    """a layer of indexes; 0 is nothing. mat(name,n) hands out n steps"""
    def __init__(s, w, h): s.w, s.h = w, h; s.a = np.zeros((h, w), np.int32)
    def put(s, m, v): s.a[m] = v if np.isscalar(v) else v[m]
    def dot(s, x, y, v):
        x, y = int(x), int(y)
        if 0 <= x < s.w and 0 <= y < s.h: s.a[y, x] = v
    def box(s, x, y, w, h, v): s.a[max(0, int(y)):max(0, int(y + h)), max(0, int(x)):max(0, int(x + w))] = v
    def rgba(s, lut):
        out = np.zeros((s.h, s.w, 4), np.uint8); out[s.a > 0] = lut[s.a[s.a > 0]]; return Image.fromarray(out, 'RGBA')

# ---------------------------------------------------------------- the hill, seen from the porch (acre_dusk, and the same at night, by day, at first light)
HOURS = {
 'dusk': dict(sky='#17163a #231d48 #342656 #4d2f60 #6f3a62 #97495c #c26250 #e2844a #f2a854 #f8cc7c', cloud='#2b1f48 #41284f #6d3656 #b45850 #f0a05a', far='#a25a5e #7d4860', tree='#150d1e #26172c #42263a #6e3c3e #a4583e',
  gold='#331c2c #5a3034 #8a4a36 #c07a3e #eaa850', grass='#140e1e #20162b #322134 #4c3239 #73493c #a46c40', rim='#f2a45c', stone='#1a1322 #3e3044 #6a5058 #b07c60', wood='#0c0812 #181020 #2a1b28 #b0683e', mist='#b8706c'),
 'night': dict(sky='#04050f #060814 #090c1b #0d1226 #121a31 #18233e #1f2d4b #273859 #304468 #3a5076', cloud='#080b18 #0f1528 #19223c #2a3a5a #56709a', far='#16203a #101a30', tree='#04060c #080c16 #0f1624 #1a2438 #2c3c58',
  gold='#080a14 #101420 #1a2132 #28324a #3a4966', grass='#04060c #080c16 #0f1623 #1a2536 #2b3b52 #46607e', rim='#8aa4c8', stone='#05070e #131a2a #26334a #6a84a6', wood='#020307 #060910 #0d121d #405878', mist='#33486a'),
 'day': dict(sky='#4678ae #5084b6 #5e90be #6e9cc6 #80a8cc #94b6d2 #a8c4d8 #bed2dc #d2dedc #e4e8dc', cloud='#a4b6c8 #bccad4 #d6dee0 #ecece4 #fffaee', far='#9cb2be #88a0a8', tree='#3a2018 #64301e #944826 #c26a30 #e6984a',
  gold='#64441e #8c6a2c #b48c3e #d8b256 #f2d680', grass='#38381c #524f27 #70692f #928742 #b6a656 #d8c878', rim='#e8d88c', stone='#3a3a38 #6c6c66 #9c9a8c #ccc8b4', wood='#2a1c14 #4a3224 #6e4e36 #a88458', mist='#e8ecdc'),
 'dawn': dict(sky='#26304e #323a58 #424866 #565672 #6e687e #8a7c8c #a89298 #c8aca2 #e4c6aa #f6dcb8', cloud='#444464 #5e5a78 #8a7a8e #c4a29e #f0ccac', far='#9a8c9c #7a7086', tree='#1c1a2a #2c2638 #4a3840 #72504a #a87a5c',
  gold='#383240 #58484a #846c50 #b0905c #dcc07c', grass='#1a202e #28303a #3a4546 #566354 #7a8668 #a6ae86', rim='#f4d8b8', stone='#22242e #444652 #706e74 #b4aa9e', wood='#12121c #20202a #34323c #a08c80', mist='#d4c4c4')}
MATS = [('sky', 10), ('cloud', 5), ('far', 2), ('tree', 5), ('gold', 5), ('grass', 6), ('rim', 1), ('stone', 4), ('wood', 4), ('mist', 1)]
IX = {}; _n = 1
for _k, _c in MATS: IX[_k] = _n; _n += _c
def lut(h):
    t = np.zeros((_n, 4), np.uint8)
    for k, c in MATS:
        for i, q in enumerate(HOURS[h][k].split()): t[IX[k] + i] = hx(q) + (255,)
    return t

W, H = 760, 560
def spans(lay, prof, x0, y0, col):
    for j, (a, b) in enumerate(prof): lay.box(x0 + a, y0 + j, b - a, 1, col)

def clouds(lay, sx, seed=9):
    """long level banks of cloud with the sun under them: a dark crown, a body, and the underside in hard level pieces that have caught the light. They thin
    out to shreds near the land. The shape is one stretched field cut at a level; the light is what lies open below it"""
    y, x = np.mgrid[0:H, 0:W]; C = IX['cloud']; big = noise(W, H, 190, 26, seed, 4); fine = noise(W, H, 46, 5, seed + 1, 2); d = big * .82 + fine * .18
    level = .60 + np.clip((y - 150) / 160, 0, 1) * .10 + np.clip((40 - y) / 60, 0, 1) * .05; body = d - level
    under = np.zeros((H, W)); run = np.zeros((H, W))                       # px of cloud still below this one
    for yy in range(H - 2, -1, -1): run[yy] = np.where(body[yy] > 0, run[yy + 1] + 1, 0)
    hot = np.clip(1.25 - np.hypot((x - sx) / 420, (y - 300) / 270), 0, 1); wav = noise(W, H, 34, 60, seed + 3, 1)
    lit = np.floor(1 + wav * 3.2 * (.55 + hot * .6)); v = np.where(run <= lit, np.where(hot > .22, 4, 3), np.where(run <= lit * 2 + 1, np.where(hot > .3, 3, 2), np.where(body > .17, 0, np.where(body > .075, 1, 2))))
    m = (body > 0) & (y < 278); m = nd.binary_opening(m, np.ones((1, 9))); a = sweep(np.where(m, C + v, 0), 12); m &= a > 0; lay.put(m, a)
    r = rng(63)                                                              # and streaks low over the hills, thinner and shorter the nearer the land: a long flat back, a lit underside in level pieces, a torn end
    for cx, cy, w, h in ((226, 176, 236, 11), (520, 196, 190, 9), (96, 216, 150, 7), (326, 226, 176, 7), (676, 214, 130, 7), (196, 247, 130, 5), (470, 243, 96, 4), (60, 262, 84, 3), (352, 263, 74, 3), (300, 205, 60, 3)):
        k = 0; tp = np.zeros(w); lt = np.zeros(w, int); bt = np.zeros(w, int)
        while k < w: n = r.randint(9, 30); tp[k:k + n] = r.uniform(.35, 1); lt[k:k + n] = r.choice([1, 1, 2] if h > 5 else [1]); bt[k:k + n] = r.randint(0, 2 + (h > 8)); k += n
        tp = nd.gaussian_filter1d(tp, 3); e = np.clip(1 - np.abs(np.arange(w) / (w - 1) * 2 - 1) ** 2.6, 0, 1); tp = np.floor(tp * e * h).astype(int); bt = np.minimum(bt, tp)
        for i in range(w):
            for f in range(int(tp[i])):
                X, Y = cx - w // 2 + i, cy - bt[i] - f; hot_ = np.hypot((X - sx) / 420, (Y - 300) / 270) < 1.02
                lay.dot(X, Y, C + ((4 if hot_ else 3) if f < lt[i] else (3 if hot_ else 2) if f < lt[i] + 1 and h > 5 else 2 if f < tp[i] * .55 else 1))
        for q in range(3): n = r.randint(6, 26); lay.box(cx + r.choice([-1, 1]) * (w / 2 + r.randint(-8, 14)) - n / 2, cy + r.randint(-4, 2), n, 1, C + r.choice([2, 3, 4]))
def sky(hr):
    lay = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; S = IX['sky']; sx = 560                    # the sun has just gone, behind the wood on the right
    v = np.clip((y + 6) / 318, 0, 1) ** 1.35; d = np.hypot((x - sx) / 2.7, (y - 306)) / 330; v = v * .86 + np.clip(1 - d, 0, 1) * .2
    v += (noise(W, H, 260, 9, 4, 2) - .5) * .085                                              # the bands' edges break into long level tongues
    q = np.clip((v * 10).astype(int), 0, 9); q = sweep(q, 60); lay.put(y < 336, S + q)
    a = lay.a; 
    clouds(lay, sx)
    if hr == 'night':
        r = rng(5)
        for _ in range(120):
            X, Y = r.randint(0, W), r.randint(0, 250)
            if S <= a[Y, X] < S + 10: lay.dot(X, Y, IX['cloud'] + 4 if r.rand() > .8 else IX['cloud'] + 3)
    return lay

LEAF = [((0, 0), (1, 0), (-1, 0), (0, -1)), ((0, 0), (1, 0), (1, -1)), ((0, 0), (-1, 0), (0, 1), (-1, 1)), ((0, 0), (1, 0), (2, 0), (1, -1)), ((0, 0), (0, -1), (1, -1), (-1, 0))]
# the shapes of the valley's own trees (the maples and oaks of spr/v3), small: heaps of leaves as [across, up, half width, half height], in crown widths, the far ones first
CROWN = [
 (1.00, [(.12, .88, .27, .30), (-.20, .66, .30, .30), (.26, .54, .28, .27), (-.06, .34, .34, .28), (.36, .30, .20, .20), (-.34, .32, .20, .20)]),      # a maple, its head to the right, a low heap out to the right
 (1.04, [(-.16, .80, .30, .28), (.20, .76, .28, .28), (-.34, .48, .24, .26), (.06, .46, .32, .30), (.36, .42, .22, .24), (.0, .22, .30, .20)]),         # a maple, broad
 (.86, [(-.04, 1.06, .24, .28), (.12, .76, .30, .28), (-.20, .62, .28, .28), (.20, .38, .30, .26), (-.16, .30, .32, .24)]),                             # a maple, tall
 (1.34, [(-.12, .56, .30, .26), (.20, .54, .28, .25), (-.36, .34, .24, .21), (.04, .30, .32, .24), (.40, .32, .22, .20)]),                              # an oak, wide and flat
 (1.24, [(.04, .72, .32, .28), (-.26, .54, .28, .26), (.16, .46, .28, .24), (-.12, .28, .30, .20), (.40, .24, .22, .16)])]                               # an old oak, one long low arm to the right
def tree(lay, x, y, r, mat, seed, haze=0):
    """one tree of the wood: a trunk, and a crown in the light as ONE form (lit from the right and above, dark on the left and below), its heaps only a dark
    step under each and a lit step on top; the edge is notched leaf by leaf"""
    q = rng(seed); M = IX[mat]; K, L = CROWN[seed % 5]; f = -1 if q.rand() < .4 else 1; S = r * 2.2; tr = max(3, int(r * .55)); base = y - tr + 1
    own = {}
    for n, (a, b, w, h) in enumerate(L):
        cx, cy, rw, rh = x + f * a * S, base - b * S, w * S, h * S; R1, R2 = int(rw) + 2, int(rh) + 2; jx = q.randint(-1, 2, (R2 * 2 + 1, R1 * 2 + 1))
        for dy in range(-R2, R2 + 1):
            for dx in range(-R1, R1 + 1):
                n1 = jx[(dy + R2) // 2, (dx + R1) // 2] * .9; ex, ey = (dx + n1) / rw, (dy + n1 * .5) / rh; d = ex * ex + ey * ey
                if d <= 1: own[(int(round(cx)) + dx, int(round(cy)) + dy)] = (n, ex, ey, d)
    for j in range(tr + 3):                                                  # the trunk, wider at its foot
        w = max(1, int(r * .12)) + (j < 1); lay.box(x - w, y - j, w * 2, 1, IX['tree']); lay.box(x + w - 1, y - j, 1, 1, IX['tree'] + 2)
    top_ = max(b + h for a, b, w, h in L) * S; q2 = q.randint(0, 100, (64,))
    for (X, Y), (n, ex, ey, d) in own.items():
        gx, gy = (X - x) / (S * .55), (base - Y) / top_ * 2 - 1; t = gx * .46 + gy * .42 + (ex * .40 - ey * .34) + (q2[(X // 2 * 5 + Y // 2 * 11) % 64] - 50) / 260; v = 0 if t < -.60 else 1 if t < -.10 else 2 if t < .44 else 3 if t < .90 else 4
        up = own.get((X, Y - 1)); dn = own.get((X, Y + 1))
        if dn and dn[0] > n and v > 0 and q2[(X // 3) % 64] < 62: v -= 1       # where a nearer heap covers this one: its shade, in broken pieces
        if dn is None: v = min(v, 1)
        if q2[(X // 2 * 7 + Y * 13) % 64] < 7: v = max(0, v - 1)
        lay.dot(X, Y, M + max(haze, v))
def fir(lay, x, y, h, mat, seed, haze=0):
    q = rng(seed); M = IX[mat]; n = max(4, h // 5)
    lay.box(x, y - 3, 1, 4, M)
    for i in range(n):
        yy = y - 3 - i * h / n; w = (1 - i / n) * h * .3 + 1.5
        for j in range(int(h / n) + 2):
            ww = w * (1 - j / (h / n + 3)); a, b = int(round(x - ww - q.randint(0, 2))), int(round(x + ww + q.randint(0, 2)))
            for X in range(a, b + 1): lay.dot(X, yy - j, M + max(haze, 0 if X < x - 1 else 1 if X < b - 1 else 2 if j else 1))
        lay.dot(x + int(w), yy, M + max(haze, 3))

def far(hr):
    lay = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; X = np.arange(W)
    f1 = np.round(280 + np.sin(X * .011 + 1) * 9 + (noise(W, 1, 90, 2, 3)[0] - .5) * 20).astype(int); f2 = np.round(299 + np.sin(X * .017 + 4) * 5 + (noise(W, 1, 46, 2, 8)[0] - .5) * 9).astype(int)
    lay.put((y >= f1[x]) & (y < 344), IX['far']); lay.put((y >= f2[x]) & (y < 344), IX['far'] + 1)
    q = rng(21); T = []
    for i in range(150): T.append((q.randint(-8, W + 8), 311 + q.rand() ** 1.2 * 24, q.rand(), i))
    T.sort(key=lambda t: t[1])
    for X0, Y0, k, i in T:
        n = (Y0 - 311) / 24; r = 6 + n * 7 + k * 3
        if k > .76: fir(lay, X0, int(Y0), int(18 + n * 15 + k * 6), 'tree', i, 1 if n < .35 else 0)
        else: tree(lay, X0, int(Y0), r, 'gold' if (i * 7) % 10 < 4 else 'tree', i, 1 if n < .35 else 0)
    # the shade the wood stands in, and the field in front of it: ridges of stubble going away to one point
    G = IX['gold']; R = IX['grass']; hor = np.round(337 + (noise(W, 1, 60, 2, 5)[0] - .5) * 3).astype(int); m = (y >= hor[x]) & (y < 474); dy = np.maximum(1, y - 320)
    # a ridge: a dark trough, its shaded side, a lit crest of one px, the stubble. `room` is the px from one ridge to the next, up and down or across, the
    # smaller: under 7 px there is no room for a ridge, and the field is level patches
    K = 1.15; u = (x - 380) * K / dy + 40.3; f = u % 1; room = np.minimum(dy / K, dy * dy / (K * np.maximum(1, np.abs(x - 380)))); p1 = 1 / np.maximum(1, room); patch = noise(W, H, 90, 8, 12, 2)
    side = np.where(x > 380, 1 - f, f)                                      # the lit side of every ridge faces the sun's side of the picture
    v = np.where(side < p1 * 1.6, R + 1, np.where(side < .34, R + 3, np.where(side < .34 + p1 * 1.3, G + 3, np.where(side < .74, G + 1, R + 3))))
    v = np.where((v == G + 3) & (patch < .42), G + 2, v); v = np.where((v == G + 1) & (patch < .34), R + 3, v)
    v = np.where(room < 7, sweep(np.where(patch > .66, G + 2, np.where(patch > .4, G + 1, np.where(patch > .18, R + 3, R + 2))), 40), v)
    lay.put(m, v); lay.put(m & (y < hor[x] + 1), G + 3)
    hedge = noise(W, 1, 12, 2, 77)[0]
    for X0 in range(W):                                                   # a rough hedge closes the wood off from the field
        hh = 3 + int(hedge[X0] * 7); yy = hor[X0]
        for j in range(hh): lay.dot(X0, yy - 1 - j, IX['tree'] + (1 if j < hh - 2 else 2 if (X0 // 3) % 3 else 3))
    for i in range(520):                                                  # cut stalks along the ridges, a few lit
        yy = 344 + int(q.rand() ** .8 * 120); d = yy - 320; k = q.randint(-90, 90); xx = int(380 + (k + .6) * d / 5.2 + q.randint(-2, 3))
        if not 0 <= xx < W or yy >= 470 or patch[yy, xx] < .45: continue
        for j in range(1 + d // 48): lay.dot(xx, yy - j, G + (4 if q.rand() > .72 else 3))
    return lay

def top(x):
    u = (x - 396) / 330; return 340 + 96 * np.minimum(1, np.abs(u)) ** 1.9
TOPN = (noise(W, 1, 44, 2, 1)[0] - .5) * 6
def path(y): return 396 - (y - 346) * .5 + np.sin(y * .05) * 9 + np.where(y > 430, (430 - y) * .5, 0), 3 + (y - 340) * .085
def tuft(lay, x, y, h, seed, lit, base):
    """a clump of grass: a solid dark foot, five to nine blades out of it, bending away from the middle, the sun's side lit"""
    q = rng(seed); G = IX['gold']; R = IX['grass']; n = 5 + h // 2 + q.randint(0, 3); lay.box(x - n // 2, y - 1, n, 2, base)
    for i in range(n):
        dx = i - n // 2; u = dx / (n / 2); hh = max(2, int(h * (1 - abs(u) * .55)) + q.randint(0, 2)); b = 0
        for k in range(hh):
            f = k / hh; b = int(round(u * f * f * h * .5)); lay.dot(x + dx + b, y - k, R + 2 if f < .34 else R + 3 if f < .67 or i % 2 and u < .2 else G + 2 if not lit or u < 0 else G + 3)
STONES = [(318, 358, 8), (474, 358, 8), (262, 379, 9), (530, 379, 9), (322, 402, 11), (474, 404, 11), (404, 416, 11)]
def hill(hr):
    lay = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; R = IX['grass']; X = np.arange(W); t = top(X) + TOPN; yard = 426 + (noise(W, 1, 80, 2, 5)[0] - .5) * 9; edge = np.round(np.minimum(t, yard)).astype(int)
    m = y >= edge[x]; onhill = (y < 438) | (y < t[x] + 60); sl = np.gradient(t)[x]
    v = 2.35 - (y - edge[x]) / 84 - np.clip(sl * 1.4, -.9, .9) * (x > 396) * -.6 - (x < 396) * .35 + (noise(W, H, 54, 13, 3, 2) - .5) * 1.7
    q = sweep(np.clip(np.floor(v), 1, 3).astype(int), 40); lay.put(m, R + q)
    lay.put(m & (y < edge[x] + 3), R + 4); brk = noise(W, 1, 26, 2, 41)[0]; lay.put(m & (y < edge[x] + 1) & ((x > 420) & (brk[x] > .16) | (brk[x] > .55)), IX['rim'])
    px, pw = path(y.astype(float)); jag = np.round((noise(W, H, 7, 3, 9, 1) - .5) * 5); on = m & (y > 350) & (np.abs(x - px) < pw + jag); on = nd.binary_opening(on, np.ones((3, 5))); lay.put(on, R + 3); lay.put(on & (x > px + pw * .25) & (noise(W, H, 16, 7, 14, 1) > .4), R + 4)
    # grass in drifts: thick on the brow and beside the path, thin in the middle of the slope
    r = rng(31); D = noise(W, H, 60, 22, 17, 2); L = []
    for i in range(2600):
        xx, yy = r.randint(4, W - 4), 342 + int(r.rand() * 206)
        if yy < edge[xx] + 1: continue
        if D[yy, xx] < .6 + r.rand() * .12 - (yy - edge[xx] < 5) * .5 or r.rand() < .45: continue
        p, w = path(np.float64(yy))
        if yy > 350 and abs(xx - p) < w + 4: continue
        L.append((yy, xx, i))
    for i in range(210):                                                  # the brow's own fringe, thick and thin, with the sun in it
        xx = r.randint(6, W - 6); g = noise(W, 1, 36, 2, 71)[0][xx]
        if g > .38: L.append((edge[xx] + 2 + r.randint(0, 3), xx, i * 7 + 1))
    for k, (sx, sy, w) in enumerate(STONES):                              # round every stone: a clump at its lit side, a smaller one at the other, one behind
        for dx, dy in ((w // 2 + 3, 1), (-w // 2 - 3, 1), (w // 2 + 8, 3), (-2, 2)): L.append((sy + dy, sx + dx + r.randint(-1, 2), (k * 4 + dx + 60) * 7 + 1))
    L.sort()
    for yy, xx, i in L: tuft(lay, xx, yy, 4 + int((yy - 340) * .035) + i % 3, i, (i * 5) % 7 < 3 or i % 7 == 1, R + 1)
    # eight stones round him and a flat one at his foot: worn slabs, each its own shape, lit from the right
    S = IX['stone']
    for k, (sx, sy, w, h) in enumerate([(396, 353, 9, 5), (318, 358, 8, 11), (474, 358, 8, 11), (262, 379, 9, 14), (530, 379, 9, 14), (322, 402, 11, 17), (474, 404, 11, 17), (404, 416, 11, 18)]):
        lean = (k % 3) - 1
        for j in range(h):
            c = 2 if j == 0 else 1 if j < 3 else 0; a, b = sx - w // 2 + c + (lean if j < h // 2 else 0), sx + (w + 1) // 2 - c + (lean if j < h // 2 else 0) - (1 if j == 0 and k % 2 else 0)
            for X0 in range(a, b): lay.dot(X0, sy - h + j, S + (0 if X0 == a or j == h - 1 else 3 if X0 >= b - 2 - (j < 3) else 2 if X0 >= b - 4 or j < 2 else 1))
        lay.box(sx - w // 2 - 2, sy, w + 3, 2, R); lay.box(sx - w // 2 - 1, sy - 3, 2, 3, R + 3); lay.box(sx + w // 2 - 1, sy - 2, 1, 2, IX['gold'] + 2)
    return lay

def porch(hr):
    """the rail and two posts close by, dark: 900 wide, they slide the most"""
    lay = Lay(900, H); D = IX['wood']
    def beam(x, y, w, h):
        lay.box(x, y, w, h, D + 1); lay.box(x, y, w, 1, D + 3); lay.box(x, y + 1, w, 1, D + 2); lay.box(x, y + h - 2, w, 2, D)
        for i in range(x + 20, x + w, 118): lay.box(i, y + 1, 1, h - 1, D); lay.box(i + 1, y + 2, 1, h - 4, D + 2)
    def post(x, y, w, h):
        lay.box(x, y, w, h, D + 1); lay.box(x, y, 2, h, D); lay.box(x + w - 1, y, 1, h, D + 3); lay.box(x + w - 3, y, 2, h, D + 2); lay.box(x + w // 2 - 1, y, 1, h, D)
    beam(0, 0, 900, 15); beam(0, 498, 900, 10)
    for x in range(8, 900, 26): post(x, 508, 8, 60)
    for x in (76, 808): post(x, 0, 18, H); beam(x - 6, 15, 30, 7); lay.box(x - 3, 22, 24, 3, D)
    return lay

def mist(h, seed, tall):
    """evening mist: long low banks with flat, stepped edges, one step of one colour; it joins up with itself, so it can slide on for ever"""
    lay = Lay(W, h); r = rng(seed); M = IX['mist']; x = 0
    for k in range(9):
        w = r.randint(90, 260); X = r.randint(0, W); base = h - 3 - r.randint(0, h // 3); n = r.randint(3, tall + 1)
        for j in range(n):
            a = int((j / n) ** 1.6 * w * .34) + r.randint(0, 9); b = w - int((j / n) ** 1.4 * w * .3) - r.randint(0, 12)
            for i in range(a, b): lay.dot((X + i) % W, base - j, M)
    return lay

# ---------------------------------------------------------------- into the game: spr/v3/cut/<name>.png in the first hour's own colours, and the other hours' colours as a table
OUT = os.path.join(V3, 'cut')
def keyed(first):
    """the first hour's colours made different from one another, by a step of one where two are the same: the player reads the step back from the colour"""
    t = first.copy(); seen = {}
    for i in range(1, len(t)):
        c = tuple(int(q) for q in t[i, :3])
        while c in seen: c = (c[0], c[1], c[2] + 1 if c[2] < 255 else c[2] - 9)
        seen[c] = i; t[i, :3] = c
    return t
def save(im, name):
    os.makedirs(OUT, exist_ok=True); a = np.asarray(im); cols = np.unique(a.reshape(-1, 4), axis=0)
    p = Image.new('P', im.size); key = {tuple(c): i for i, c in enumerate(cols)}; flat = a.reshape(-1, 4); ix = np.zeros(len(flat), np.uint8)
    for c, i in key.items(): ix[(flat == c).all(1)] = i
    p.frombytes(ix.tobytes()); p.putpalette([int(v) for c in cols for v in c[:3]]); tr = [int(c[3]) for c in cols]
    p.save(os.path.join(OUT, name + '.png'), optimize=True, transparency=bytes(tr)); print(name, im.size, len(cols), 'colours', os.path.getsize(os.path.join(OUT, name + '.png')))
def install(_=None):
    K = keyed(lut('dusk'))
    for n, f in (('sky', sky), ('far', far), ('hill', hill), ('porch', porch)): save(f('dusk').rgba(K), 'acre_' + n)
    st = sky('night'); a = st.a; b = sky('dusk').a; st.a = np.where(a != b, a, 0); save(st.rgba(K), 'acre_stars')
    save(mist(30, 3, 7).rgba(K), 'acre_mist'); save(mist(34, 8, 9).rgba(K), 'acre_mist2')
    hexs = lambda t: ' '.join('%02x%02x%02x' % tuple(int(q) for q in c[:3]) for c in t[1:])
    print('CUT3_ACRE key', hexs(K)); [print(h, hexs(lut(h))) for h in HOURS]
    for n, f, h in night_parts(): save(f().rgba(night_lut(h)), n)
    VLUT = valley_lut()
    for n, lay in valley_parts(): save(lay.rgba(VLUT), n)
    for f in (forge, hall, pond, doors):
        for n, lay, p in f(): save(lay.rgba(p.l), n)
    q = seat(); save(q.rgba(seat_lut('shade')), 'seat_card'); save(q.rgba(seat_lut('light')), 'seat_card_lit')

def acre(out):
    os.makedirs(out, exist_ok=True)
    for hr in ('dusk', 'night'):
        L = lut(hr); S = {k: f(hr).rgba(L) for k, f in (('sky', sky), ('far', far), ('hill', hill), ('porch', porch))}
        for k, im in S.items(): im.save(f'{out}/acre_{hr}_{k}.png')
        o = Image.new('RGBA', (W, H), (0, 0, 0, 255)); o.alpha_composite(S['sky']); o.alpha_composite(S['far']); o.alpha_composite(S['hill'])
        sc = Image.open(V3 + '/creatures/scarecrow.png').convert('RGBA').crop((0, 176, 96, 352)); a = np.asarray(sc).astype(float); mul = np.array(hx({'dusk': '#6a5474', 'night': '#343e66'}[hr])) / 255; a[..., :3] *= mul; sc = Image.fromarray(a.astype(np.uint8), 'RGBA')
        o.alpha_composite(sc, (396 - 48, 352 - 171)); o.alpha_composite(S['porch'].crop((70, 0, 830, H))); o.convert('RGB').save(f'{out}/acre_{hr}.png'); o.crop((64, 102, 704, 423)).resize((1280, 642), Image.NEAREST).convert('RGB').save(f'{out}/acre_{hr}_2x.png')

# ---------------------------------------------------------------- the card on the seat beside you (seat_card), in two lights: the shade of the car, and
# the light of the road, which the player lets through in bars
SEAT = {'shade': dict(lea='#140a0e #221014 #32171a #43201f #552a26 #6d3a30', pap='#8f8878 #a79f8b #b9b19a', ink='#120e16 #1c1822 #4c4248', map='#5f6858 #77816c #8a937a', wood='#46583f #566a4b', road='#7a3e30 #9a5040', wat='#46606e #587686', met='#2a2830 #55525a #8a8688 #b8b2aa', web='#0e0c10 #1a171c #2a252a', pen='#6a4a1c #a07428 #c49a3c'),
        'light': dict(lea='#1e0e10 #351619 #4e2121 #69302a #854136 #a65a46', pap='#c9bb9c #e6dabd #f4ead0', ink='#1c1620 #2a2230 #6e5e5c', map='#8f9676 #b2ba98 #cad0ae', wood='#6a8456 #80996a', road='#a8503a #cc6a4c', wat='#5c869a #7aa4b6', met='#3a363c #7a7478 #bcb4ac #f2e8d4', web='#161216 #2a2428 #40383a', pen='#94642a #d09a3a #f0c860')}
SM = [('lea', 6), ('pap', 3), ('ink', 3), ('map', 3), ('wood', 2), ('road', 2), ('wat', 2), ('met', 4), ('web', 3), ('pen', 3)]
SX = {}; _m = 1
for _k, _c in SM: SX[_k] = _m; _m += _c
def seat_lut(h):
    t = np.zeros((_m, 4), np.uint8)
    for k, c in SM:
        for i, q in enumerate(SEAT[h][k].split()): t[SX[k] + i] = hx(q) + (255,)
    return t
def word(txt, size):
    """a word in the game's own letters, no soft edges: one mask a letter with its x"""
    from PIL import ImageDraw, ImageFont
    F = ImageFont.truetype(os.path.join(V3, '..', 'fonts', 'HollowPixel-Regular.ttf'), size * 8); out = []; x = 0
    for ch in txt:
        im = Image.new('L', (size * 16, size * 16)); ImageDraw.Draw(im).text((size * 4, size * 2), ch, fill=255, font=F); out.append((x - size // 2, np.asarray(im)[4::8, 4::8] > 90)); x += int(round(F.getlength(ch) / 8))
    return out, x
class Sheet:
    """a flat thing lying a little askew: its rows and columns step by one whole px every `sx` rows and `sy` columns"""
    def __init__(s, lay, x, y, sx, sy): s.l, s.x, s.y, s.sx, s.sy = lay, x, y, sx, sy
    def at(s, i, j): a = i + int(np.floor(j / s.sx)); return s.x + a, s.y + j + int(np.floor(a / s.sy))      # rows first, then columns: no holes
    def dot(s, i, j, v): s.l.dot(*s.at(i, j), v)
    def box(s, i, j, w, h, v):
        for b in range(h):
            for a in range(w): s.dot(i + a, j + b, v)
    def field(s, w, h, F):
        for j in range(h):
            for i in range(w):
                if F[j, i]: s.dot(i, j, F[j, i])
    def text(s, txt, size, cx, y, v):
        L, w = word(txt, size)
        for x, m in L:                                                      # a letter never breaks: it steps as one block
            X, Y = s.at(int(cx - w / 2 + x + size / 2), y + size // 2); X -= size // 2; Y -= size // 2; s.l.put_mask(X, Y, m, v)
def put_mask(s, X, Y, m, v):
    for j, i in zip(*np.nonzero(m)): s.dot(X + i, Y + j, v)
Lay.put_mask = put_mask

def seat():
    lay = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; L = SX['lea']; back = y < 196                       # the backrest above, the seat below, sewn in channels
    sp = np.where(back, 58, 66); xx = np.where(back, x + 8., (x - 380) * (1 - (y - 196) / 1500) + 388); u = (xx % sp) / sp; ch = (xx // sp).astype(int)
    wob = (noise(W, H, 9, 46, 3, 2) - .5) * .12; lump = noise(W, H, 34, 60, 6, 2) - .5
    t = 1 - np.abs(u + wob * .5 - .40) * 2.1; v = 1.0 + t * 2.3 + lump * 1.5 - np.where(back, (y / 196) * -.5 + .7, (y - 196) / 420)       # each channel swells: light left of its middle
    v -= np.clip(1 - np.abs(y - 196) / 20, 0, 1) * 2.2; v += np.where((y > 204) & (y < 212), .8, 0); q = sweep(np.clip(np.floor(v), 1, 4).astype(int), 26); lay.put(y >= 0, L + q)
    d = np.minimum(u, 1 - u) * sp; lay.put(d < 1.5, L); lay.put((d >= 1.5) & (d < 2.5), L + 1); st = ((y + ch * 3) % 10) < 5; left = u > .5       # the seam, and a row of stitches on each side of it
    lay.put((d >= 4) & (d < 5) & st & left & (np.abs(y - 196) > 9), L + 5); lay.put((d >= 4) & (d < 5) & ~st & left & (np.abs(y - 196) > 9), L + 1)
    lay.put(np.abs(y - 196) < 4, L); lay.put((y > 199) & (y < 202), L + 1)
    r = rng(8)                                                                                       # creases, where years of sitting have folded it: a dark stroke with a light one under it
    for _ in range(46):
        cx, cy = r.randint(0, W), r.randint(214, H); n = r.randint(7, 20); b = r.choice([-1, 1]); 
        for k in range(n):
            yy = cy + int(round(b * 2.2 * np.sin(k / n * 3.1))); X = cx + k
            if X >= W or lay.a[min(H - 1, yy), X] <= L: continue
            lay.dot(X, yy, L + 1)
            if 2 < k < n - 2: lay.dot(X, yy + 1, L + 4)
    # the belt, left lying, and its buckle
    for j in range(300, H):
        X = 604 + int((j - 300) * .16); lay.box(X - 3, j, 28, 1, L)
        for i in range(22): lay.dot(X + i, j, SX['web'] + (0 if i in (0, 21) else 2 if i in (3, 4) else 1 if i not in (17, 18) else 0))
    M = SX['met']; lay.box(588, 268, 52, 44, L); lay.box(590, 266, 46, 40, M); lay.box(591, 267, 44, 38, M + 1); lay.box(592, 267, 42, 3, M + 3); lay.box(592, 270, 3, 33, M + 2); lay.box(600, 276, 26, 16, M); lay.box(601, 277, 24, 13, M + 2); lay.box(602, 278, 22, 2, M + 3); lay.box(611, 282, 4, 5, M)
    # the road map, folded
    def shadow(S, w, h, dx, dy):
        for j in range(h):
            for i in range(w):
                X, Y = S.at(i, j); X += dx; Y += dy
                if 0 <= X < W and 0 <= Y < H and lay.a[Y, X]:
                    c = lay.a[Y, X]; lay.a[Y, X] = L + max(0, c - L - 2) if c < L + 6 else SX['map'] if SX['map'] <= c < SX['wood'] else SX['wood'] if c < SX['road'] and c >= SX['wood'] else c
    P = Sheet(lay, 126, 250, 14, -16); w, h = 262, 178; shadow(P, w, h, 6, 6); j, i = np.mgrid[0:h, 0:w]; A = SX['map']; pan = i // 66; f = i % 66
    F = np.where(pan % 2 == 0, A + 2, A + 1); wd = noise(w, h, 46, 34, 14, 3); F = np.where(wd > .60, SX['wood'] + np.where(pan % 2 == 0, 1, 0), F)
    riv = 112 + np.sin(i * .03 + 1) * 15 + np.sin(i * .011) * 8; F = np.where(np.abs(j - riv) < 2.6, SX['wat'] + np.where(pan % 2 == 0, 1, 0), F); lake = np.hypot((i - 206) / 1.7, j - 132 - 6) < 15; F = np.where(lake, SX['wat'] + np.where(pan % 2 == 0, 1, 0), F)
    for a, b, k in ((.036, 62, 24), (.05, 30, 9)):                                                      # the red road, and a thin one
        rd = b + np.sin(i * a) * k; F = np.where(np.abs(j - rd) < (1.6 if k > 10 else .8), SX['road'] + (np.where(pan % 2 == 0, 1, 0) if k > 10 else 0), F)
    rv = 150 + np.sin(j * .05) * 14; F = np.where(np.abs(i - rv) < 1.1, SX['road'], F)
    for tx, ty in ((66, 78), (150, 52), (224, 66), (100, 150), (40, 28)):                                # towns: a dark ring round a light dot
        F[ty - 3:ty + 4, tx - 3:tx + 4] = SX['ink'] + 1; F[ty - 1:ty + 2, tx - 1:tx + 2] = SX['pap'] + 2
    F = np.where((f == 0) & (pan > 0), A, F); F = np.where((f == 1) & (pan > 0), A + 2, F); F = np.where((j == 89), np.where(pan % 2 == 0, A + 1, A), F)
    m = np.minimum(np.minimum(i, j), np.minimum(w - 1 - i, h - 1 - j)); F = np.where(m < 6, np.where(pan % 2 == 0, SX['pap'] + 1, SX['pap']), F); F = np.where(m == 6, SX['ink'] + 2, F); F = np.where((j == h - 1) | (i == w - 1), A, F); P.field(w, h, F)
    # the pencil on it, red end down
    E = SX['pen']
    for k in range(66):
        X, Y = 150 + k, 372 + int(k * .42)
        c = (SX['pap'] if k < 5 else E); 
        for b, vv in enumerate((2, 1, 1, 0)): lay.dot(X, Y + b, (SX['ink'] + 1 if k < 2 else SX['pap'] + min(2, vv)) if k < 7 else E + vv if k < 57 else SX['met'] + 1 + vv if k < 60 else SX['road'] + min(1, vv))
    # the card: black-edged, a cross, two lines, and nothing else as bright
    C = Sheet(lay, 262, 208, 22, -26); w, h = 280, 176; shadow(C, w, h, 9, 9); j, i = np.mgrid[0:h, 0:w]; m = np.minimum(np.minimum(i, j), np.minimum(w - 1 - i, h - 1 - j)); K = SX['ink']; Q = SX['pap']
    lit = i * .55 + j * .9 + (noise(w, h, 60, 40, 4, 2) - .5) * 40; F = np.where(lit < 196, Q + 2, Q + 1); F = np.where(m < 11, K + 1, F); F = np.where((m < 11) & ((j < 2) | (i < 2)), K + 2, F); F = np.where((j > h - 3) | (i > w - 3), K, F); F = np.where(m == 11, Q, F); F = np.where(m == 14, K + 2, F); C.field(w, h, F)
    C.box(136, 32, 8, 30, K + 1); C.box(128, 40, 24, 8, K + 1); C.box(136, 32, 2, 30, K + 2); C.box(128, 40, 8, 2, K + 2); C.box(144, 40, 8, 2, K + 2)
    C.text('Elias Hollow', 32, 140, 72, K); C.box(104, 114, 72, 1, K + 2); C.box(137, 113, 6, 3, K + 2); C.text('Service at ten.', 16, 140, 128, K + 1)
    return lay

def seat_card(out):
    os.makedirs(out, exist_ok=True); lay = seat(); a, b = (lay.rgba(seat_lut(k)) for k in ('shade', 'light')); a.save(f'{out}/seat_shade.png'); b.save(f'{out}/seat_light.png')
    o = a.copy(); m = np.zeros((H, W), bool); y, x = np.mgrid[0:H, 0:W]
    for u, w in ((130, 100), (330, 190), (640, 70)): m |= (x >= u + 90 - y // 3) & (x < u + w + 90 - y // 3)
    o.paste(b, (0, 0), Image.fromarray((m * 255).astype(np.uint8))); o.convert('RGB').save(f'{out}/seat.png'); o.crop((60, 126, 700, 447)).resize((1280, 642), Image.NEAREST).convert('RGB').save(f'{out}/seat_2x.png')

# ---------------------------------------------------------------- the last lamp: the house's end and the hill, by the moon and by his lantern (last_night). The house, the lamp, the scarecrow and the man
# are the game's own sprites; this is everything round them
NW, NH = 860, 680
NIGHT = {'moon': dict(sky='#04050f #070a18 #0b1023 #101832 #172344 #213258 #2f476f', star='#4a5c8c #8a9cca #e4ecff', moon='#a8b4c4 #c4ced4 #e2e8e2 #f6f6ea', cloud='#0b1022 #141d38 #22304e #3c5378 #7890b4', far='#22345a #18253f', tree='#050812 #0a0f1c #121a2d #1b2740 #2c3f60', lamp='#d08a44 #ffc870',
  grass='#03050b #070c16 #0c1421 #131e2f #1f2e42 #344a62', rim='#7f9cc4', path='#16202e #22303f #33465a', stone='#05070e #141c2c #2a3850 #7690b4', corn='#04070d #0a111b #131e2b #21303f #3a5064', near='#020309 #050812 #0a1120 #263654', mist='#253a5c'),
 'lantern': dict(sky='#04050f #070a18 #0b1023 #101832 #172344 #213258 #2f476f', star='#4a5c8c #8a9cca #e4ecff', moon='#a8b4c4 #c4ced4 #e2e8e2 #f6f6ea', cloud='#0b1022 #141d38 #22304e #3c5378 #7890b4', far='#22345a #18253f', tree='#050812 #0a0f1c #121a2d #1b2740 #2c3f60', lamp='#d08a44 #ffc870',
  grass='#1c1009 #2e1b0d #4a2d13 #6e471b #9c6a26 #cc963a', rim='#e8bc5c', path='#5a3a1c #7e5628 #b0823c', stone='#1c1009 #4a3424 #8a6640 #dcb070', corn='#1c1009 #38220f #60401a #946828 #d0a040', near='#020309 #050812 #0a1120 #263654', mist='#6a4a30')}
NM = [('sky', 7), ('star', 3), ('moon', 4), ('cloud', 5), ('far', 2), ('tree', 5), ('lamp', 2), ('grass', 6), ('rim', 1), ('path', 3), ('stone', 4), ('corn', 5), ('near', 4), ('mist', 1)]
NX = {}; _m = 1
for _k, _c in NM: NX[_k] = _m; _m += _c
def night_lut(h):
    t = np.zeros((_m, 4), np.uint8)
    for k, c in NM:
        for i, q in enumerate(NIGHT[h][k].split()): t[NX[k] + i] = hx(q) + (255,)
    return t
MX, MY = 584, 268                                                        # the moon stands behind the head of what is on the post
def n_sky():
    lay = Lay(NW, NH); y, x = np.mgrid[0:NH, 0:NW]; S = NX['sky']; d = np.hypot((x - MX), (y - MY) * 1.12); v = np.clip((y + 30) / 470, 0, 1) ** 1.2 * 4.3 + np.clip(1 - d / 210, 0, 1) ** 1.3 * 3.0 + (noise(NW, NH, 240, 14, 4, 2) - .5) * .7
    lay.put(y < 474, S + sweep(np.clip(v.astype(int), 0, 6), 80))
    T = NX['star']; r = rng(12); band = lambda X, Y: abs((Y - 120) - (X - 300) * .32) < 46 + 18 * np.sin(X * .02)
    for i in range(420):
        X, Y = r.randint(0, NW), int(r.rand() ** 1.15 * 420); b = r.rand()
        if np.hypot(X - MX, Y - MY) < 92 or not band(X, Y) and b < .55: continue
        lay.dot(X, Y, T + (2 if b > .95 else 1 if b > .8 else 0))
        if b > .985:
            for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)): lay.dot(X + a, Y + c, T)
    M = NX['moon']; m = noise(64, 64, 15, 13, 9, 2)
    for j in range(-30, 31):
        w = int(np.sqrt(30.4 ** 2 - j * j))
        for i in range(-w, w + 1): lay.dot(MX + i, MY + j, M + (1 if np.hypot(i + 3, j + 3) > 30.6 else 0 if m[j + 31, i + 31] > .80 else 1 if m[j + 31, i + 31] > .62 else 3 if np.hypot(i + 7, j + 8) < 17 else 2))
    return lay
def n_clouds():
    """thin level banks, dark in the body, their upper edges lit where the moon is behind them"""
    h = 240; lay = Lay(NW, h); C = NX['cloud']; y, x = np.mgrid[0:h, 0:NW]; d = ring(NW, h, 170, 20, 6, 4) * .8 + ring(NW, h, 44, 5, 7, 2) * .2; b = d - .665 - np.clip((30 - y) / 90, 0, 1) - np.clip((y - 196) / 60, 0, 1)
    m = nd.binary_opening(np.hstack([b > 0] * 3), np.ones((1, 11)))[:, NW:2 * NW]; run = np.zeros((h, NW))
    for j in range(1, h): run[j] = np.where(m[j], run[j - 1] + 1, 0)
    e = 1 + ring(NW, h, 30, 60, 11, 1) * 2.2; v = np.where(run <= e, 3, np.where(run <= e * 2 + 1, 2, np.where(b > .1, 0, 1))); v = np.where((v == 3) & (ring(NW, h, 60, 40, 15, 1) > .62), 4, v); a = sweep(np.where(m, C + v, 0), 12); lay.put(m & (a > 0), a); return lay
def n_far():
    lay = Lay(NW, NH); y, x = np.mgrid[0:NH, 0:NW]; X = np.arange(NW); F = NX['far']; f1 = np.round(400 + (noise(NW, 1, 150, 2, 2)[0] - .5) * 34).astype(int); f2 = np.round(428 + (noise(NW, 1, 80, 2, 7)[0] - .5) * 18).astype(int)
    lay.put((y >= f1[x]) & (y < 486), F); lay.put((y >= f2[x]) & (y < 500), F + 1); L = NX['lamp']
    for a, b in ((404, 451), (417, 449), (441, 453)): lay.box(a, b, 2, 2, L + 1); lay.dot(a - 1, b, L); lay.dot(a + 2, b + 1, L); lay.dot(a, b - 1, L)
    global IX; keep = IX; IX = dict(IX, tree=NX['tree'], gold=NX['tree']); q = rng(22); T = []
    for i in range(150): T.append((q.randint(-8, NW + 8), 462 + q.rand() ** 1.2 * 28, q.rand(), i))
    for X0, Y0, k, i in sorted(T, key=lambda t: t[1]):
        n = (Y0 - 462) / 28
        if k > .7: fir(lay, X0, int(Y0), int(17 + n * 16 + k * 6), 'tree', i, 1 if n < .4 else 0)
        else: tree(lay, X0, int(Y0), 6 + n * 7 + k * 3, 'tree', i, 1 if n < .4 else 0)
    IX = keep; return lay
NP = [(326, 522), (356, 528), (396, 512), (446, 486), (486, 452), (512, 414), (523, 380), (525, 346)]     # his way up: the same table as CUT3_NP in cut3scenes.js
def nscale(y): return .5 + .42 * np.clip((y - 340) / 180, 0, 1)
def n_path():
    y, x = np.mgrid[0:NH, 0:NW].astype(float); d = np.full((NH, NW), 99.); side = np.zeros((NH, NW))
    for (ax, ay), (bx, by) in zip(NP, NP[1:]):
        vx, vy = bx - ax, by - ay; t = np.clip(((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy), 0, 1); q = np.hypot(x - ax - vx * t, y - ay - vy * t); s = np.sign((x - ax) * vy - (y - ay) * vx); k = q < d; d[k] = q[k]; side[k] = s[k]
    return d / (2.2 + 9 * nscale(y) ** 2), side
def n_hill():
    lay = Lay(NW, NH); y, x = np.mgrid[0:NH, 0:NW]; X = np.arange(NW); G = NX['grass']; base = 474 + (noise(NW, 1, 70, 2, 5)[0] - .5) * 7; u = np.abs((X - 545) / np.where(X < 545, 262, 300)) ** 1.75; t = np.round(np.minimum(base, 338 + 176 * u + (noise(NW, 1, 40, 2, 1)[0] - .5) * 6)).astype(int)
    m = y >= t[x]; dt = y - t[x]; sl = np.gradient(nd.gaussian_filter1d(t.astype(float), 6))[x]                             # the moon is behind the hill: a lit brow, the near side in shade, a paler fold where the ground lies back
    v = 1.9 + np.clip(1 - dt / 15, 0, 1) * 1.8 + (noise(NW, NH, 60, 15, 3, 2) - .5) * 1.7 - np.clip((y - 560) / 160, 0, 1) * .9 + np.clip(1 - np.hypot((x - 420) / 190, (y - 545) / 42), 0, 1) * .8 - np.clip(sl * (x > 560) * 1.1, 0, .7)
    lay.put(m, G + sweep(np.clip(np.floor(v), 1, 4).astype(int), 40)); lay.put(m & (dt < 1), G + 5); brk = noise(NW, 1, 30, 2, 41)[0]; lay.put(m & (dt < 1) & (np.abs(x - MX) < 210) & (brk[x] > .3), NX['rim'])
    d, side = n_path(); P = NX['path']; j = (noise(NW, NH, 8, 4, 9, 1) - .5) * .45; on = m & (d + j < 1) & (dt > 2); lay.put(on, P + 1); lay.put(on & (side > 0) & (d + j * 2 > .5), P); lay.put(on & (side < 0) & (d > .15) & (d < .72) & (noise(NW, NH, 18, 7, 14, 1) > .42), P + 2)
    S = NX['stone']                                                      # the eight stones round the post, from here
    for a, b, w, h in ((500, 350, 5, 6), (596, 351, 5, 6), (474, 367, 6, 8), (626, 369, 6, 8), (498, 388, 7, 9), (598, 390, 7, 9), (560, 398, 7, 10)):
        for k in range(h): 
            for i in range(-(w // 2) + (k == 0), w - w // 2 - (k == 0)): lay.dot(a + i, b - h + k, S + (3 if k == 0 or k == 1 and i > 0 else 2 if i > 0 and k < h - 2 else 1 if k < h - 1 else 0))
        lay.box(a - w // 2 - 1, b, w + 2, 1, G)
    r = rng(31); D = noise(NW, NH, 58, 20, 17, 2); T = []
    for i in range(1900):
        X0, Y0 = r.randint(3, NW - 3), 344 + int(r.rand() ** .8 * 330)
        if Y0 < t[X0] + 2 or d[Y0, X0] < 1.35: continue
        if D[Y0, X0] < .55 + r.rand() * .15 - (Y0 - t[X0] < 5) * .5 or r.rand() < .35: continue
        T.append((Y0, X0, i))
    fr = noise(NW, 1, 34, 2, 71)[0]
    for i in range(230):
        X0 = r.randint(6, NW - 6)
        if fr[X0] > .42: T.append((t[X0] + 2 + r.randint(0, 3), X0, i))
    for k, (a, b, w) in enumerate(((500, 350, 5), (596, 351, 5), (474, 367, 6), (626, 369, 6), (498, 388, 7), (598, 390, 7), (560, 398, 7))): T += [(b + 1, a + w // 2 + 3, k), (b + 1, a - w // 2 - 2, k + 9), (b + 2, a + w // 2 + 7, k + 20)]
    for Y0, X0, i in sorted(T): n_tuft(lay, X0, Y0, max(3, int((4 + i % 4) * nscale(Y0) + (Y0 > 540) * 2)), i)
    n_corn(lay); return lay
def n_tuft(lay, x, y, h, seed):
    q = rng(seed); G = NX['grass']; n = 4 + h // 2 + q.randint(0, 3); lay.box(x - n // 2, y - 1, n, 2, G + 1)
    for i in range(n):
        u = (i - n // 2) / (n / 2); hh = max(2, int(h * (1 - abs(u) * .55)) + q.randint(0, 2))
        for k in range(hh):
            f = k / hh; lay.dot(x + i - n // 2 + int(round(u * f * f * h * .5)), y - k, G + 2 if f < .34 else G + 3 if f < .67 or i % 2 else G + 4 if k < hh - 1 or q.rand() < .7 else G + 5)
def n_corn(lay):
    """the corn on the right: a standing wall of it, dark, with a ragged top; out of the dark a few stalks at uneven distances, each with long leaves that rise,
    bend and hang, lit where the moon comes over the hill"""
    C = NX['corn']; q = rng(44)
    def leaf(x, y, s, l, up, v):
        for k in range(l):
            f = k / l; Y = y - int(round(np.sin(f * 2.2) * up - f ** 3 * up * 1.1)); lay.dot(x + s * k, Y, C + (v if f < .62 else v - 1)); lay.dot(x + s * k, Y + 1, C + max(0, v - 2)); 
            if l > 13 and f < .5: lay.dot(x + s * k, Y + 2, C + max(0, v - 2))
    for row in range(5):
        y0 = 512 + row * 30; x0 = 640 - row * 14; tp = nd.gaussian_filter1d(q.rand(NW + 40), 2.2); tp = (tp - tp.min()) / np.ptp(tp)
        for X in range(x0, NW): hh = int((30 + row * 5) * min(1, .45 + (X - x0) / 26) + tp[X] * 12); lay.box(X, y0 - hh, 1, hh + 34, C + (1 if row < 2 else 0)); lay.dot(X, y0 - hh, C + (2 if tp[X] > .45 else 1))
        x = x0 + q.randint(4, 12)
        while x < NW + 8:
            h = 40 + row * 6 + q.randint(-7, 8); yb = y0 + q.randint(-2, 8); near = row / 4
            for k in range(h): lay.box(x, yb - k, 2, 1, C + (2 if k > h * .5 else 1))
            for b in range(4): leaf(x + (b % 2), yb - int(h * (.38 + b * .16)), -1 if (b + row) % 2 else 1, int(11 + near * 7 + q.randint(0, 7) - b), 5 + near * 4 + q.randint(0, 3), 4 if b == 3 or b == 2 and q.rand() > .6 else 3)
            for k, dx in ((0, 0), (1, 0), (2, 0), (3, 1), (4, 1), (2, -1), (3, -2), (4, -2), (3, 0)): lay.dot(x + dx, yb - h - k, C + (4 if k > 2 and dx <= 0 else 3))
            x += q.randint(13, 34)
def n_win():
    """the lamp's light on the grass under the window: the same ground in the lantern's colours, a step darker in the second ring, two in the third; no soft edge"""
    lay = n_hill(); y, x = np.mgrid[0:NH, 0:NW]; d = np.hypot((x - 312) / 1.0, (y - 538) * 2.7) + (noise(NW, NH, 9, 3, 51, 2) - .5) * 20; G = NX['grass']; a = lay.a.copy(); out = Lay(NW, NH)
    lim = np.zeros_like(a)
    for k, c in NM:
        if k in ('grass', 'path', 'stone', 'corn'): lim[(a >= NX[k]) & (a < NX[k] + c)] = NX[k]
    a[a == NX['rim']] = G + 5; lim[lay.a == NX['rim']] = G; dn = np.where(d < 34, 0, np.where(d < 62, 1, 2)); m = (d < 96) & (lim > 0) & (y > 521); out.put(m, np.maximum(lim, a - dn)); return out
def n_near():
    """close by and nearly black: a rail fence, tall grass, an oak's bare arm across the corner. 1000 wide, it slides the most"""
    W0 = 1000; lay = Lay(W0, NH); N = NX['near']; r = rng(3)
    lay.box(0, NH - 24, W0, 24, N)
    for b in (72, 46):
        for X in range(W0): Y = NH - b + int(round(np.sin((X % 92) / 92 * 3.14) * 3)); lay.box(X, Y, 1, 5, N); lay.dot(X, Y, N + (2 if (X // 9) % 5 else 1))
    for X in range(34, W0, 92): lay.box(X, NH - 88, 9, 72, N); lay.box(X, NH - 88, 2, 72, N + 2); lay.box(X, NH - 89, 9, 2, N + 3); lay.box(X + 6, NH - 86, 1, 66, N + 1)
    for i in range(620):
        X, h, l = r.randint(0, W0), 12 + r.randint(0, 34), r.choice([-1, 1])
        for k in range(h): lay.box(X + l * k * k * .006, NH - 22 - k, 2 if k < h * .5 else 1, 1, N + (2 if k > h * .72 else 1 if k > h * .3 else 0))
    def arm(x, y, a, l, w, s):
        q = rng(s)
        for i in range(int(l)):
            e = w * (1 - i / l * .75)
            for j in np.arange(-e, e + .5, .5): lay.dot(round(x - np.sin(a) * j), round(y + np.cos(a) * j), N + (2 if j > e - 1.1 and w > 2 else 0))     # (a runs backwards, so the far side of j is the top)
            x += np.cos(a); y += np.sin(a); a += (q.rand() - .5) * .10
            if w > 1 and i > l * .18 and q.rand() > .93: arm(x, y, a + (.6 if q.rand() > .5 else -.6), l * (1 - i / l) * .7 + 8, w * .55, s * 7 + i)
    arm(1004, 96, 3.3, 240, 10, 5); arm(1004, 190, 3.02, 150, 6, 6); return lay

def night_parts():
    return [('night_sky', n_sky, 'moon'), ('night_clouds', n_clouds, 'moon'), ('night_far', n_far, 'moon'), ('night_hill', n_hill, 'moon'), ('night_hill_lit', n_hill, 'lantern'), ('night_window', n_win, 'lantern'), ('night_near', n_near, 'moon')]
def last_night(out):
    os.makedirs(out, exist_ok=True); S = {}
    for n, f, h in night_parts(): S[n] = f().rgba(night_lut(h)); S[n].save(f'{out}/{n}.png')
    o = Image.new('RGBA', (NW, NH), (0, 0, 0, 255)); o.alpha_composite(S['night_sky']); o.alpha_composite(S['night_clouds'], (0, 60)); o.alpha_composite(S['night_far']); o.alpha_composite(S['night_hill'])
    def tint(p, mul, box=None):
        im = Image.open(V3 + '/' + p).convert('RGBA'); im = im.crop(box) if box else im; a = np.asarray(im).astype(float); a[..., :3] *= np.array(hx(mul)) / 255; return Image.fromarray(a.astype(np.uint8), 'RGBA')
    c = tint('creatures/scarecrow.png', '#2c3658', (0, 176, 96, 352)); c = c.resize((60, 109), Image.NEAREST); o.alpha_composite(c, (548 - 30, 344 - 106)); o.alpha_composite(S['night_window'])
    for p, X, Y in (('farmhouse_back', 237, 486), ('farmhouse_front', 237, 511), ('farmhouse_wing', 237, 520)): im = tint(p + '.png', '#4a5680'); o.alpha_composite(im, (X - 122, Y - 215)) if p != 'x' else None
    o.convert('RGB').save(f'{out}/night.png'); o.crop((110, 206, 750, 527)).resize((1280, 642), Image.NEAREST).convert('RGB').save(f'{out}/night_2x.png'); o.crop((229, 130, 619, 642)).convert('RGB').save(f'{out}/night_phone.png')

# ---------------------------------------------------------------- the valley from the rim, the morning after rain (valley_rain). The floor is laid in true perspective: a place on it is
# (X across, Z away), so the fields, the river, the roads and the town lie on one plain. Distance is three steps of haze (T0 near, T1, T2 far), never a blur
VW, VH, VY = 900, 640, 216
HAZE = '#c9cfc6'
VC = dict(sky='#54667e #667a90 #7c90a2 #98a8b2 #b6bebc #d4d0be #ecdfc0 #f8ebcb', cloud='#66748a #8492a2 #a8b2b8 #d6d6cc #fbf3dc', range='#8c9ea4 #a2b0b2 #bac4c0', cliff='#5c6068 #7c7d80 #a09c92 #c8bea8', via='#46444e #66626a #8a847e #b4ac9a',
  straw='#8a6a34 #b08a42 #cca450 #e8ca74', stub='#84744a #a08e5c #b8a86c #d2c284', green='#46583c #5e7046 #788a54 #98a468', earth='#4e3c34 #664e40 #7e624e #9c7e64', mead='#5c6a3a #7a8246 #979c54 #b8b86c', road='#8c8478 #b4a894 #dcd2ba', water='#6c8292 #8ea2aa #b8c2be #f6efd8',
  orange='#4e302e #7a4434 #a8603a #cc8a4c #ecbc6c', red='#50262c #7e3432 #aa4c38 #cc6c46 #e8a064', gold='#4c4228 #726034 #9c8440 #c8a850 #ead07c', fir='#22332e #2e4438 #425840 #5c704c #7c8c5e', wall='#6e6660 #a89c8c #dcd4c4', brick='#5a342e #8a5040 #b4745a', roof='#3c3038 #644446 #8a605a', slate='#363a4a #525a70 #7a8496', ink='#2a222e', win='#ffcc78', white='#8e92a0 #d4d2c8 #fbf6e6', gilt='#e8c478')
NC = dict(grass='#2c3426 #3e482e #56623a #72784a #969860', grav='#4e4a44 #6a645a #868072 #a49c88 #c6bca4', pud='#5c7280 #8aa0a8 #bcc8c4 #f4ecd4', tar='#2c2e38 #3a3c48 #4a4c58 #646874 #98a0a4', post='#342c2c #6a5e54 #a0968a', refl='#8a3c2c #d06a42', wire='#4a4a52 #b8bab6', bark='#241a20 #3e2e32 #5e4846')
VX_, _v = {}, 1
for _k, _c in VC.items(): VX_[_k] = _v; _v += len(_c.split())
VN = _v - 1; NX_ = {}; _v = VN * 3 + 1
for _k, _c in NC.items(): NX_[_k] = _v; _v += len(_c.split())
VTOT = _v
def valley_lut():
    t = np.zeros((VTOT, 4), np.uint8); hz = np.array(hx(HAZE), float)
    for tier, a in enumerate((0, .26, .52)):
        i = 1 + tier * VN
        for c in VC.values():
            for q in c.split(): t[i] = tuple(int(round(v)) for v in np.array(hx(q)) * (1 - a) + hz * a) + (255,); i += 1
    for k, c in NC.items():
        for i, q in enumerate(c.split()): t[NX_[k] + i] = hx(q) + (255,)
    return t
def vp(X, Z): return 450 + X * 100 / Z, VY + 120 / Z
def tier(Z): return 0 if Z < .92 else 1 if Z < 1.55 else 2
VL = dict(river=[(5.1, 2.6), (3.9, 2.3), (3.05, 2.05), (2.5, 1.75), (1.5, 1.5), (1.05, 1.3), (1.22, 1.12), (1.75, 1.0)], out=[(1.45, .86), (.95, .74), (.72, .62), (.98, .5), (.8, .42)], road=[(-.55, .42), (-.3, .56), (-.12, .72), (.1, .9), (.3, 1.0)], west=[(.1, .9), (-.5, .84), (-1.02, .8), (-2.2, .82), (-4, .9)], north=[(.35, 1.02), (.45, 1.25), (.2, 1.6), (-.6, 2.0)])
def seg(P, X, Z):
    P = [np.array(P[0])] + [np.array(p) for p in P[1:]]; Q = []
    for a in range(len(P) - 1):                                              # (a soft course: each bend is rounded once)
        Q += [P[a] * .75 + P[a + 1] * .25, P[a] * .25 + P[a + 1] * .75]
    Q = [P[0]] + Q + [P[-1]]; d = np.full(np.shape(X), 9.)
    for (ax, ay), (bx, by) in zip(Q, Q[1:]):
        vx, vy = (bx - ax) * .6, by - ay; px, py = (X - ax) * .6, Z - ay; t = np.clip((px * vx + py * vy) / (vx * vx + vy * vy), 0, 1); d = np.minimum(d, np.hypot(px - t * vx, py - t * vy))
    return d
H2 = lambda i, j, k=0: rng((int(i) * 7919 + int(j) * 104729 + k * 31 + 5000011) % 2147483647).rand()
def v_sky():
    lay = Lay(VW, VH); y, x = np.mgrid[0:VH, 0:VW]; S = VX_['sky']; C = VX_['cloud']; v = np.clip(y / 232, 0, 1) ** 1.15 - np.abs(x - 560) ** 1.6 / 900 ** 1.6 * .5 + (noise(VW, VH, 260, 9, 4, 2) - .5) * .08; lay.put(y < 262, S + sweep(np.clip((v * 8).astype(int), 0, 7), 60))
    # the rain clouds going off: great grey heaps with a lit top, broken up lower down into level bars with cream undersides
    d = noise(VW, VH, 150, 46, 7, 4); b = d - .46 - np.clip((y - 96) / 120, 0, 1) * .34; m = (b > 0) & (y < 190); m = nd.binary_opening(m, np.ones((3, 9))); run = np.zeros((VH, VW))
    for yy in range(1, 200): run[yy] = np.where(m[yy], run[yy - 1] + 1, 0)
    e = noise(VW, VH, 40, 40, 9, 1); c = np.where(run < 3 + e * 5, 4, np.where(run < 9 + e * 12, 3, np.where(b > .24, 0, np.where(b > .1, 1, 2)))); lay.put(m, C + sweep(np.where(m, c + 1, 0), 24) - 1)
    r = rng(5)
    for cx, cy, w, h in ((150, 168, 260, 9), (420, 182, 200, 7), (700, 166, 240, 9), (560, 200, 150, 5), (250, 201, 170, 5), (60, 192, 120, 5), (820, 194, 150, 6), (380, 150, 170, 7), (620, 140, 190, 9)):
        tp = np.zeros(w); k = 0
        while k < w: n = r.randint(10, 34); tp[k:k + n] = r.uniform(.4, 1); k += n
        tp = np.floor(nd.gaussian_filter1d(tp, 3) * np.clip(1 - np.abs(np.arange(w) / (w - 1) * 2 - 1) ** 2.4, 0, 1) * h).astype(int)
        for i in range(w):
            for f in range(tp[i]): lay.dot(cx - w // 2 + i, cy - f, C + (4 if f < 1 + (h > 6) else 3 if f < tp[i] * .5 else 2))
    return lay
def flank(rg, dep, sd):
    """the side of each hill that has the light (its left): from the ridge down, running out to a point before the foot; the edge steps down the slope"""
    s = nd.gaussian_filter1d(rg.astype(float), 5); g = np.gradient(s); d = np.clip(-g * 5, 0, 1); d = nd.gaussian_filter1d(d, 7) * dep; out = np.zeros((VH, VW), bool); q = rng(sd); j = nd.gaussian_filter1d(q.rand(VW) * 14, 2)
    for a in range(VW):
        n = int(d[a] + (j[a] - 7) * (d[a] > 4))
        for k in range(max(0, n)):
            c = a + k // 2
            if c < VW: out[min(VH - 1, rg[a] + k), c] = True
    return nd.binary_closing(out, np.ones((3, 3)))
def v_far():
    lay = Lay(VW, VH); y, x = np.mgrid[0:VH, 0:VW]; X = np.arange(VW); g = lambda a, sd: noise(VW, 1, a, 2, sd, 3)[0] - .5; R = VX_['range']
    r1 = np.round(182 + g(150, 2) * 38 - 24 * np.exp(-((X - 250) / 90) ** 2)).astype(int); r2 = np.round(206 + g(90, 7) * 26).astype(int); far_ = VN * 1
    lay.put((y >= r1[x]) & (y < 264), R + far_ + 1); lay.put((y >= r1[x]) & (y < 264) & flank(r1, 34, 3), R + far_ + 2)
    lay.put((y >= r2[x]) & (y < 292), R + far_); lay.put((y >= r2[x]) & (y < 292) & flank(r2, 28, 5), R + far_ + 1)
    # the plateau on the right, and its cliff: tall broken columns, each with a lit side, two ledges running through them
    pl = np.where(X < 520, 400, 206 + np.clip((640 - X) / 130, 0, 1) ** 2.2 * 62 + g(34, 9) * 7).round().astype(int); K = VX_['cliff'] + VN; r = rng(77); m = (y >= pl[x]) & (y < 286); lay.put(m, K + 1); x0 = 510
    while x0 < VW:
        w = r.randint(7, 20); a = r.randint(0, 9); jag = r.randint(0, 3, 90)
        for yy in range(196, 286):
            for xx in range(x0, min(VW, x0 + w)):
                if not m[yy, xx]: continue
                u = (xx - x0 + jag[(yy // 4) % 90] - 1) / w; lay.a[yy, xx] = K + (3 if u < .2 else 2 if u < .55 else 1 if u < .86 else 0)
        x0 += w
    for yy0 in (232, 256):
        lv = yy0 + np.round(g(60, yy0) * 9).astype(int); lay.put(m & (y == lv[x]), K + 3); lay.put(m & (y == lv[x] + 1), K + 0)
    lay.put(m & (y < pl[x] + 2), K + 3); lay.put(m & (y > 262 + (noise(VW, VH, 26, 6, 8, 1) - .5) * 14), K + VN + 2); lay.put(m & (y > 274 + (noise(VW, VH, 26, 6, 18, 1) - .5) * 10), K + VN + 3)
    q = rng(51)
    for _ in range(90): X0 = q.randint(546, VW + 6); small(lay, X0, int(pl[min(VW - 1, X0)] + 4 + q.randint(0, 3)), 3 + q.rand() * 2.4, q.choice(['orange', 'red', 'gold', 'fir', 'fir']), q.randint(1 << 20), 1)
    return lay
def small(lay, x, y, r, mat, seed, t):
    """a tree by itself, far off: the wood's own trees, at the size and in the haze of where it stands"""
    global IX; keep = IX; M = VX_[mat] + VN * t; IX = dict(IX, tree=VX_['orange'] + VN * t); IX['leaf'] = M
    if mat == 'fir': fir(lay, int(x), int(y), int(r * 3.4), 'leaf', seed)
    else: tree(lay, int(x), int(y), r, 'leaf', seed)
    IX = keep
def hut(lay, x, y, w, roof, wall, t, seed, lit):
    """a house seen from above and far off: roof in two steps with a lit ridge, the wall under it, its end in shade, a window or two still burning"""
    R, A = VX_[roof] + VN * t, VX_[wall] + VN * t; K = VX_['ink'] + VN * t; h = max(3, int(w * .40)); rh = max(3, int(w * .44)); e = max(1, int(w * .26))
    lay.box(x, y - h, w, h, A + 2); lay.box(x + w - e, y - h, e, h, A + 1); lay.box(x, y - h, w, 1, A)
    for j in range(rh): a = int(j * .45); lay.box(x - 1 + a, y - h - j, w + 2 - a * 2, 1, R + 1); lay.box(x + w + 1 - a - e, y - h - j, e, 1, R)
    a = int((rh - 1) * .45); lay.box(x - 1 + a, y - h - rh + 1, w + 2 - a * 2, 1, R + 2); lay.box(x - 1, y - h, w + 2, 1, R); lay.box(x, y, w, 1, K)
    if w > 7: lay.box(x + int(w * .7), y - h - rh - 1, 2, 3, K); lay.box(x + int(w * .7), y - h - rh - 1, 1, 2, R + 1)
    for k, i in enumerate(range(2, w - e - 1, 3 if w > 9 else 2)): lay.box(x + i, y - max(2, int(h * .62)), 1, 2 if h > 5 else 1, VX_['win'] + VN * min(1, t) if H2(seed, k, 3) < lit else K)
def v_floor():
    lay = Lay(VW, VH); y, x = np.mgrid[0:VH, 0:VW].astype(float); m = (y >= 258) & (y < 474); Z = 120 / np.maximum(1, y - VY); X = (x - 450) * Z / 100; T = np.where(Z < .92, 0, np.where(Z < 1.55, 1, 2)) * VN
    edgeN = (noise(VW, VH, 60, 5, 31, 2) - .5) * .06; T = np.where(Z + edgeN < .92, 0, np.where(Z + edgeN * 2 < 1.55, 1, 2)) * VN
    b = Z * 1.02 - X * .05; j = np.floor(b / .115).astype(int); h5 = np.array([H2(k, 5) for k in range(-10, 60)]); h6 = np.array([H2(k, 6) for k in range(-10, 60)]); jj = np.clip(j + 10, 0, 69); a = (X * .96 + Z * .3 + h5[jj] * .4) / (.34 + h6[jj] * .16); i = np.floor(a).astype(int)
    u = a - i; w = b / .115 - j; e1 = np.minimum(u, 1 - u) * .4; e2 = np.minimum(w, 1 - w) * .115; key = {}; F = np.zeros((VH, VW), int); lum = noise(VW, VH, 90, 12, 14, 2); sun = np.clip(1 - np.hypot((x - 545) / 210, (y - 350) / 58), 0, 1) + np.clip(1 - np.hypot((x - 200) / 150, (y - 402) / 34), 0, 1) * .8 + (noise(VW, VH, 40, 10, 24, 2) - .5) * .3
    up = np.where(sun > .34, 1, 0)                                            # where the sun comes through the cloud: a step lighter, with an edge
    for (ii, jj_) in set(zip(i[m].ravel().tolist(), j[m].ravel().tolist())):
        f = m & (i == ii) & (j == jj_); k = H2(ii, jj_, 40); mat = 'straw' if k < .30 else 'stub' if k < .50 else 'green' if k < .72 else 'earth' if k < .85 else 'mead'; B = VX_[mat]; Zc = float(np.median(Z[f])); v = np.where(lum[f] > .5, 2, 1)
        if mat in ('straw', 'earth') and Zc < 1.5:                             # rows: along the field in the straw, across it in the ploughed land, never closer than 6 px
            n = max(1, round(100 / Zc / 7)); g = (X[f] * n) % 1 if mat == 'straw' else (b[f] / .115 * max(2, round(.115 * 120 / Zc ** 2 / 5))) % 1; px = (n * Zc / 100) if mat == 'straw' else .22; v = np.where(g < px, 0, np.where(g < px * 2.2, 2, 1)); v = np.where((lum[f] < .3) & (v == 0), 1, v)
        F[f] = B + np.clip(v + up[f], 0, 3)
    hed = m & (np.minimum(e1, e2 * 1.6) < .0055 * Z + .002); F = np.where(hed & (Z < 1.9), VX_['green'] + up, F)
    rv = np.minimum(seg(VL['river'], X, Z) / .030, seg(VL['out'], X, Z) / .022) + (noise(VW, VH, 16, 5, 3, 1) - .5) * .16; lk = 1 - np.hypot((X - 2.05) / .86, (Z - .985) / .125) + (noise(VW, VH, 30, 6, 4, 2) - .5) * .2; wet = (rv < 1) | (lk > 0); W = VX_['water']
    F = np.where((rv < 1.55) & ~wet, VX_['green'], F); g1 = noise(VW, VH, 26, 2.2, 6, 2); wv = np.where(g1 > .74, 3, np.where(g1 > .46, 2, 1)); F = np.where(wet, W + wv, F); up_ = np.roll(wet, 1, 0); F = np.where(wet & ~up_, W, F)
    rd = np.minimum(np.minimum(seg(VL['road'], X, Z) / .013, seg(VL['west'], X, Z) / .009), seg(VL['north'], X, Z) / .012); F = np.where(rd < 1.5, VX_['road'], F); F = np.where(rd < 1, VX_['road'] + 1 + up, F)
    ac = np.hypot((X + 1.02) / .34, (Z - .70) / .062); F = np.where(ac < 1, np.where(ac > .9, VX_['green'], VX_['green'] + 1 + up), F)
    F = np.where(m, F + T, 0); mm = F > 0; lay.put(mm, sweep(F, 3)); return lay, X, Z
def v_things(lay):
    bad = lambda X, Z, k: (1 - np.hypot((X - 2.05) / .86, (Z - .985) / .125)) > -.12 or seg(VL['river'], X, Z) < .040 or seg(VL['out'], X, Z) < .034 or seg(VL['road'], X, Z) < .024 * k or seg(VL['west'], X, Z) < .018 * k or seg(VL['north'], X, Z) < .018 * k or np.hypot((X - .42) / .52, (Z - 1.02) / .14) < 1 or np.hypot((X + 1) / .36, (Z - .71) / .08) < 1
    q = rng(61); T = []
    for i in range(1500):
        Z = .46 + q.rand() ** 1.5 * 2.3; X = (q.rand() - .5) * 9.4 * Z; b = Z * 1.02 - X * .05; j = int(np.floor(b / .115)); a = (X * .96 + Z * .3 + H2(j, 5) * .4) / (.34 + H2(j, 6) * .16); u = a % 1; w = (b / .115) % 1; hed = min(min(u, 1 - u) * .4, min(w, 1 - w) * .115 * 1.6) < .022
        wood = np.sin(X * 1.9 + 4) * np.cos(Z * 3.1 + X * .7) + max(0, (Z - 1.35) * .5)
        if not (wood > .62 or hed and q.rand() > .5 or q.rand() > .985) or bad(X, Z, 1): continue
        T.append((Z, 0, X, i, q.rand(), q.rand()))
    HS = [(.05, 1.0), (.16, 1.06), (.22, .94), (.34, 1.08), (.36, .95), (.5, 1.12), (.5, .93), (.62, 1.05), (.64, .95), (.74, 1.1), (.78, .97), (.88, 1.04), (.02, 1.1), (.27, 1.16), (.42, 1.2), (-.12, .98), (-.08, 1.08), (.6, 1.18), (.92, .95), (.14, .87), (.42, .87), (-.3, .92), (.7, .88), (-2.1, .92), (-1.7, 1.3), (1.6, 1.24), (-.9, 1.5), (2.9, 1.2), (.9, .66), (-2.5, 1.6), (.1, 1.7), (1.9, .8)]
    T += [(z, 1, x_, n, 0, 0) for n, (x_, z) in enumerate(HS)] + [(1.01, 2, .46, 0, 0, 0), (.72, 3, -1, 0, 0, 0)]
    for Z, k, X, i, a, b in sorted(T, key=lambda t: -t[0]):
        x, y = vp(X, Z); t = tier(Z); x, y = int(round(x)), int(round(y))
        if not -24 < x < VW + 24: continue
        if k == 0: r = (2.4 + a * 1.8) / Z; small(lay, x, y, max(2.4, r), ('orange', 'red', 'gold', 'fir', 'orange')[int(b * 4.99)], i, t)
        elif k == 1: w = int(round(14.5 / Z)); hut(lay, x - w // 2, y, w, ('roof', 'slate', 'roof')[i % 3], ('wall', 'wall', 'brick')[(i * 5 + i // 3) % 3], t, i, .42)
        elif k == 2:                                                       # the church: white, its spire the tallest thing in the town, a gilt cross
            A = VX_['white'] + VN; S = VX_['slate'] + VN; hut(lay, x - 12, y, 24, 'slate', 'wall', 1, 99, .6); lay.box(x - 20, y - 24, 10, 24, A + 2); lay.box(x - 13, y - 24, 3, 24, A + 1); lay.box(x - 11, y - 24, 1, 24, A); lay.box(x - 21, y - 25, 12, 1, A + 1)
            for j in range(22): hw = max(0, int((22 - j) / 22 * 5.4)); lay.box(x - 15 - hw, y - 26 - j, hw * 2 + 1, 1, S + 1); lay.box(x - 15 - hw, y - 26 - j, max(1, hw // 2 + 1), 1, S + 2); lay.box(x - 15 + hw - hw // 2, y - 26 - j, hw // 2 + 1, 1, S)
            lay.box(x - 15, y - 52, 1, 5, VX_['gilt']); lay.box(x - 16, y - 51, 3, 1, VX_['gilt']); lay.box(x - 17, y - 19, 3, 5, VX_['ink'] + VN); lay.box(x - 17, y - 8, 2, 3, VX_['win'])
        else:                                                              # his farm: the barn, the house, and the mound with the dark thing on its post
            hut(lay, x - 56, y - 2, 20, 'brick', 'brick', 0, 1, 0); hut(lay, x - 31, y, 18, 'roof', 'straw', 0, 2, 1); M = VX_['stub']
            for i_ in range(-30, 31):
                hh = int(round(11 * np.cos(i_ / 30 * 1.57) ** .8))
                for j_ in range(hh): lay.dot(x + 22 + i_, y + 5 - j_, M + (3 if j_ > hh - 3 and i_ < 16 else 2 if i_ < -4 or j_ > hh * .5 else 1))
            K = VX_['ink']; lay.box(x + 22, y - 18, 1, 12, K); lay.box(x + 18, y - 14, 9, 1, K); lay.box(x + 21, y - 14, 3, 6, K); lay.box(x + 20, y - 9, 5, 2, K); lay.box(x + 21, y - 19, 3, 4, VX_['red'] + 2); lay.box(x + 22, y - 19, 2, 2, VX_['orange'] + 3)
def v_via():
    """the viaduct: tall thin piers, each lit on its left side, a dark soffit under every arch, a pale parapet; haze climbs its feet in two steps"""
    lay = Lay(VW, VH); D = 226; q = rng(9)
    for x in range(580):
        k = (x + 6) % 36 - 18; ap = abs(k)
        for y in range(D, 288):
            if not (y < D + 9 or ap > 12.5 or (y < D + 22 and np.hypot(k, y - D - 22) > 12.6)): continue
            t = 0 if y < 252 + (x // 5 * 7 % 5) else 1 if y < 270 + (x // 7 * 5 % 5) else 2; M = VX_['via'] + VN * t; pier = y >= D + 9
            v = 2 if not pier else (3 if -18 <= k < -16 or 12 < k < 14.5 else 2 if k > 14 or k < -15 else 1)
            if pier and 15 < ap and k < 0: v = 1
            if ap < 13.7 and y > D + 9: v = 0
            if y == D: v = 3
            if y in (D + 3, D + 8): v = 0 if y == D + 3 else 1
            lay.dot(x, y, M + v)
    for _ in range(120): X = q.randint(0, 578); Y = q.randint(D + 4, 270); 
    for x in range(570, 594):
        for y in range(D - 14, D + 12):
            d = np.hypot((x - 582) / 11, max(0, D - 3 - y) / 11)
            if d < 1.05: lay.dot(x, y, VX_['via'] + 3 if d > .8 else VX_['ink'])
    return lay
def gtuft(lay, x, y, h, seed, base):
    q = rng(seed); G = NX_['grass']; n = 5 + h // 2 + q.randint(0, 3); lay.box(x - n // 2, y - 1, n, 2, base)
    for i in range(n):
        dx = i - n // 2; u = dx / (n / 2); hh = max(2, int(h * (1 - abs(u) * .55)) + q.randint(0, 2))
        for k in range(hh): f = k / hh; lay.dot(x + dx + int(round(u * f * f * h * .5)), y - k, G + (1 if f < .3 else 2 if f < .62 or i % 2 and u < .2 else 3 if f < .85 or u < 0 else 4))
def v_near():
    """this side: the wet grass at the edge with its cable fence, the gravel of the pull-off and its puddles, the road"""
    lay = Lay(VW, VH); y, x = np.mgrid[0:VH, 0:VW]; X = np.arange(VW); g = lambda a, sd: noise(VW, 1, a, 2, sd, 2)[0] - .5; G, V, P, A = (NX_[k] for k in ('grass', 'grav', 'pud', 'tar'))
    ed = np.round(456 + g(70, 4) * 10).astype(int); gv = np.round(482 + g(44, 3) * 11 + np.maximum(0, np.abs(X - 420) - 330) * .3).astype(int); rd = np.round(556 + g(30, 13) * 4).astype(int); m = y >= ed[x]
    n = noise(VW, VH, 46, 10, 2, 2); lay.put(m, G + sweep(np.where(n > .66, 3, np.where(n > .34, 2, 1)), 30)); lay.put(m & (y < ed[x] + 2), G + 4)
    gm = (y >= gv[x]) & (y < 640); n = noise(VW, VH, 70, 11, 12, 3); q0 = np.where(n > .74, 4, np.where(n > .46, 3, np.where(n > .2, 2, 1))); q0 = np.where((np.abs(y - 512 - (x - 400) * .01) < 4) | (np.abs(y - 538) < 4), np.maximum(1, q0 - 1), q0); lay.put(gm, V + sweep(q0, 30))
    lay.put(gm & (y < gv[x] + 2), V + 1); d = noise(VW, VH, 74, 9, 22, 2); mid = (y > gv[x] + 9) & (y < rd[x] - 3); pm = nd.binary_opening((d > .775) & mid, np.array([[0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0], [1] * 11, [1] * 11, [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0]]))
    lay.put(nd.binary_dilation(pm, np.array([[0, 0, 1, 1, 1, 1, 1, 0, 0], [0, 1, 1, 1, 1, 1, 1, 1, 0], [1] * 9, [0, 1, 1, 1, 1, 1, 1, 1, 0], [0, 0, 1, 1, 1, 1, 1, 0, 0]])) & gm, V + 1); lay.put(pm, P + 1); s2 = noise(VW, VH, 60, 5, 32, 2); lay.put(pm & (s2 > .42), P + 2); lay.put(pm & (s2 > .72), P + 3); lay.put(pm & ~np.roll(pm, 1, 0), P); lay.put(pm & ~np.roll(pm, -1, 0), P + 3)
    r = rng(6)                                                               # pebbles: each a small lump with a lit top and a shade under it, in drifts
    for i in range(1500):
        a, b = r.randint(0, VW), r.randint(470, 640)
        if not gm[b, a] or pm[max(0, b - 2):b + 3, max(0, a - 4):a + 5].any() or b > rd[a] - 2 or noise_at(a, b) < .5: continue
        w = r.randint(2, 6); hh = 1 + (w > 3); lay.box(a, b, w, 1, V); lay.box(a, b - hh, w, hh, V + 2 + r.randint(0, 2)); lay.box(a, b - hh, w - 1, 1, V + 4)
    tm = y >= rd[x]; n = noise(VW, VH, 90, 9, 41, 2); lay.put(tm, A + sweep(np.where(n > .8, 3, np.where(n > .4, 2, 1)), 40)); lay.put(tm & (y < rd[x] + 2), A); lay.put(tm & (n > .9), A + 4); lay.put(tm & (np.abs(y - 602) < 2) & (x % 64 < 40), V + 4); lay.put(tm & (y == 604) & (x % 64 < 40), V + 2)
    T = [(int(ed[a] + 2 + r.randint(0, 26)), a, i) for i, a in enumerate(r.randint(2, VW - 2, 330))] + [(int(gv[a] + r.randint(0, 3)), a, i + 900) for i, a in enumerate(r.randint(2, VW - 2, 150))]
    PO, RE, WI = NX_['post'], NX_['refl'], NX_['wire']
    posts = [(int(ed[a]) + 13, a) for a in range(18, VW, 52)]
    for a in range(18, VW - 1, 52):                                          # the cable: it sags a little between its posts
        y0, y1 = ed[a] + 13, ed[min(VW - 1, a + 52)] + 13
        for k in range(52): yy = int(round(y0 + (y1 - y0) * k / 52 - 13 + np.sin(k / 52 * 3.14) * 3)); lay.dot(a + k, yy, WI + 1); lay.dot(a + k, yy + 1, WI)
    for yy, a, i in sorted(T + [(p[0], p[1], -1) for p in posts]):
        if i < 0: lay.box(a - 3, yy - 18, 7, 19, PO); lay.box(a - 2, yy - 17, 3, 17, PO + 2); lay.box(a + 1, yy - 17, 2, 17, PO + 1); lay.box(a - 2, yy - 14, 4, 4, RE + 1); lay.box(a + 1, yy - 14, 1, 4, RE); gtuft(lay, a - 4, yy + 2, 5, a, G + 1); gtuft(lay, a + 4, yy + 2, 4, a + 7, G + 1)
        else: gtuft(lay, a, yy, 4 + i % 5, i, G + 1)
    return lay
_NA = None
def noise_at(a, b):
    global _NA
    if _NA is None: _NA = noise(VW, VH, 34, 9, 91, 2)
    return _NA[b, a]
def v_boughs():
    """a maple's boughs, close, over both top corners: dark wood, leaves in bunches at the twigs' ends, the lit ones on top. They slide the most"""
    lay = Lay(VW, 300); K = NX_['bark']; bunch = []
    LF = [(0, 0), (1, 0), (-1, 0), (0, -1), (0, 1), (2, -1), (-2, -1), (0, -2), (1, 1), (-1, 1), (1, -1), (-1, -1), (3, -1), (-3, -1), (0, -3)]
    def bough(side, x, y, a, l, w, s):
        g = rng(s)
        for i in range(int(l)):
            e = max(1, int(round(w * (1 - i / l * .85)))); X = x if side > 0 else VW - 1 - x; lay.box(X, y, 1, e, K + 1); lay.dot(X, y, K + 2); lay.dot(X, y + e - 1, K) if e > 1 else None
            x += np.cos(a); y += np.sin(a); a += (g.rand() - .5) * .14 + (.002 if a < .8 else -.004)
            if w > 1.4 and i > l * .2 and g.rand() > .945: bough(side, x, y, a + g.choice([-.7, .6]), l * (1 - i / l) * .55 + 10, w * .5, s * 5 + i)
        bunch.append((side, x, y, 7 + w * 2, s * 13 + 1))
        if w > 2: bunch.append((side, x - np.cos(a) * 22, y - np.sin(a) * 22 + 3, 7, s * 13 + 2))
    for i, (y, a, l, w) in enumerate(((0, .07, 372, 7), (22, .13, 300, 6), (58, .02, 246, 5), (92, .16, 204, 4), (4, .28, 250, 4))): bough(1, -4, y, a, l, w, i + 2)
    for i, (y, a, l, w) in enumerate(((2, .08, 290, 6), (30, .16, 236, 5), (66, .04, 190, 4))): bough(-1, -4, y, a, l, w, i + 31)
    for side, x, y, rad, s in sorted(bunch, key=lambda t: t[2]):
        g = rng(s); L = sorted([(y + (g.rand() - .35) * rad * 1.5, x + (g.rand() - .5) * rad * 2.8) for _ in range(int(rad * 1.5))])
        for n, (b, a) in enumerate(L):
            f = 1 - n / len(L); M = VX_['red' if (s + n) % 5 < 2 else 'orange']; v = 3 if f > .66 else 2 if f > .3 else 1; X = int(round(a if side > 0 else VW - 1 - a)); Y = int(round(b)); fl = 1 if g.rand() > .5 else -1
            for p, q in LF: lay.dot(X + p * fl, Y + q, M + (min(4, v + 1) if q < 0 and p * fl <= 0 else v))
            lay.dot(X, Y + 2, K + 1)
    return lay
def valley_parts():
    fl, X, Z = v_floor(); v_things(fl); mi = Lay(VW, 44); r = rng(3); M = VX_['cloud'] + VN + 3
    for k in range(9):
        w = r.randint(110, 300); a0 = r.randint(0, VW); base = 40 - r.randint(0, 14); n = r.randint(4, 9)
        for j in range(n):
            for i in range(int((j / n) ** 1.6 * w * .34) + r.randint(0, 9), w - int((j / n) ** 1.4 * w * .3) - r.randint(0, 12)): mi.dot((a0 + i) % VW, base - j, M)
    return [('valley_sky', v_sky()), ('valley_far', v_far()), ('valley_floor', fl), ('valley_viaduct', v_via()), ('valley_mist', mi), ('valley_near', v_near()), ('valley_boughs', v_boughs())]
def valley(out):
    os.makedirs(out, exist_ok=True); L = valley_lut(); o = Image.new('RGBA', (VW, VH), (0, 0, 0, 255))
    for n, lay in valley_parts():
        im = lay.rgba(L); im.save(f'{out}/{n}.png')
        if n == 'valley_mist': a = np.asarray(im).copy(); a[..., 3] = a[..., 3] // 2; o.alpha_composite(Image.fromarray(a, 'RGBA'), (0, 262))
        else: o.alpha_composite(im, (0, 104) if n == 'valley_boughs' else (0, 0))
    o.convert('RGB').save(f'{out}/valley.png'); o.crop((130, 155, 770, 476)).resize((1280, 642), Image.NEAREST).convert('RGB').save(f'{out}/valley_2x.png'); o.crop((260, 400, 580, 560)).resize((1280, 640), Image.NEAREST).convert('RGB').save(f'{out}/valley_near4x.png')

# ---------------------------------------------------------------- the second group: Agnes's hall, the pond's water, the forge's calendar. Each has its own small palette
class Pal:
    """named ramps to indexes: P['wood'] is the first of its steps"""
    def __init__(s, **k):
        s.i, n = {}, 1; L = [(0, 0, 0, 0)]
        for a, c in k.items(): s.i[a] = n; q = c.split(); n += len(q); L += [hx(v) + (255,) for v in q]
        s.l = np.array(L, np.uint8)
    def __getitem__(s, k): return s.i[k]
def planks(lay, M, x0, y0, x1, y1, bh, seed, v=2, n=5, seam=2, keep=None, off=0, lit=1):
    """boards lying across: each has its own tone, a lit upper edge, a dark seam, long tapering strokes of grain and now and then a knot the grain goes round"""
    q = rng(seed); y = y0 - off
    while y < y1:
        b = v + (q.rand() > .72) - (q.rand() > .78); S = {}; cl = lambda k: M + max(0, min(n - 1, k))
        def dot(x, yy, k):
            if x0 <= x < x1 and y0 <= yy < y1 and (keep is None or keep[int(yy), int(x)]): lay.dot(x, yy, cl(k))
        for yy in range(y, y + bh):
            for x in range(x0, x1): dot(x, yy, b)
        for _ in range(int((x1 - x0) * bh / 620)):
            l = q.randint(24, 150); a = q.randint(x0 - 40, x1); yy = q.randint(y + 3, y + bh - seam - 1); k = b + (1 if q.rand() > .62 else -1); w = 2 if q.rand() > .7 and bh > 14 else 1; st = yy
            for m in range(l):
                if q.rand() > .965: st += q.choice([-1, 1])
                t = min(m, l - 1 - m)
                if y + 2 < st < y + bh - seam: [dot(a + m, st + z, k) for z in range(w if t > 9 else 1)]
        if q.rand() > .35 and bh > 14:                                      # a knot
            kx, ky = q.randint(x0, x1), y + bh // 2 + q.randint(-3, 4)
            for dy in range(-4, 5):
                for dx in range(-9, 10):
                    d = np.hypot(dx / 8.5, dy / 4.2)
                    if d < 1: dot(kx + dx, ky + dy, b - 2 if d < .42 else b if d < .7 else b - 1)
        for x in range(x0, x1): dot(x, y, b + lit); [dot(x, y + bh - 1 - z, 0 if z < seam - 1 or seam == 1 else b - 1) for z in range(seam)]
        y += bh
def epx(b):
    """a small letter made twice as big with its corners rounded, at one px a px"""
    h, w = b.shape; p = np.pad(b, 1); o = np.zeros((h * 2, w * 2), bool); A, B, C, D = p[:-2, 1:-1], p[1:-1, 2:], p[1:-1, :-2], p[2:, 1:-1]; P = b
    o[::2, ::2] = np.where((C == A) & (C != D) & (A != B), A, P); o[::2, 1::2] = np.where((A == B) & (A != C) & (B != D), B, P); o[1::2, ::2] = np.where((D == C) & (D != B) & (C != A), C, P); o[1::2, 1::2] = np.where((B == D) & (B != A) & (D != C), D, P); return o
ABC = dict(O='01110100011000110001100011000101110', C='01111100001000010000100001000001111', T='11111001000010000100001000010000100', B='11110100011000111110100011000111110', E='11111100001000011110100001000011111', R='11110100011000111110101001001010001', U='10001100011000110001100011000101110', S='01111100001000001110000010000111110')
def big(txt, times):
    L = []
    for c in txt:
        b = np.array([int(v) for v in ABC[c]], bool).reshape(7, 5)
        if times == 6: b = np.kron(epx(epx(b)), np.ones((3, 3), bool))[1::2, 1::2]
        else: b = epx(epx(b))
        L += [b, np.zeros((b.shape[0], times), bool)]
    return np.concatenate(L[:-1], 1)
FORGE = Pal(wood='#0c0808 #1c1210 #30201a #46301f #5e4230', page='#8c7a5a #b8a47c #dccba4 #f0e4c4', red='#3c1210 #64201a #8a3022 #a84a32', cream='#f2dcae', ink='#231612 #4a3630', iron='#22242c #5c6270 #a4acba', dark='#080506')
def forge():
    P = FORGE; lay = Lay(W, H); planks(lay, P['wood'], 0, 0, W, H, 58, 3, 2, 5, 4); y, x = np.mgrid[0:H, 0:W]
    lay.put((np.hypot((x - 340) / 1.15, y - 250) > 330) & (lay.a > P['wood']), lay.a - 1)                      # away from the fire's light the boards go down one step
    X0, X1, Y0 = 258, 498, 106; q = rng(8)
    sh = (x >= X0 + 8) & (x < X1 + 9) & (y >= Y0 + 6); lay.put(sh & (lay.a > P['wood']), np.maximum(P['wood'], lay.a - 2))
    ed = np.cumsum(q.choice([-1, 0, 0, 0, 1], H)); ed -= np.round(np.linspace(ed[0], ed[-1], H)).astype(int); ed = np.clip(ed, -1, 1); pg = (x >= X0) & (x < X1 + ed[y]) & (y >= Y0)
    lay.put(pg, P['page'] + 2); lay.put(pg & ((x - X0) * .5 + (y - Y0) * .9 + 14 * np.sin(x * .035) < 190), P['page'] + 3); lay.put(pg & (x > X1 - 10 + ed[y] - 3 * np.sin(y * .03)), P['page'] + 1); lay.put(pg & (x >= X1 + ed[y] - 1), P['page'])
    crease = np.round(Y0 + 236 + np.sin(x * .021) * 2).astype(int); lay.put(pg & (y == crease), P['page'] + 1); lay.put(pg & (y == crease + 1), P['page'] + 3)
    hd = pg & (y < Y0 + 72); lay.put(hd, P['red'] + 2); lay.put(hd & (y < Y0 + 10 + 3 * np.sin(x * .05)), P['red'] + 1); lay.put(hd & (x < X0 + 2), P['red'] + 3); lay.put(hd & (x > X1 - 9), P['red'] + 1); lay.put(pg & (y >= Y0 + 72) & (y < Y0 + 74), P['red']); lay.put(pg & (y == Y0 + 74), P['page'] + 1)
    k = X0                                                                                                      # what's left of the months torn off before this one
    while k < X1: w = q.randint(3, 15); h = q.randint(1, 8); lay.box(k, Y0 - h, min(w, X1 - k), h + 1, P['page'] + (1 if q.rand() > .4 else 2)); lay.box(k, Y0 - h, min(w, X1 - k), 1, P['page'] + 3); k += w
    lay.box(X0, Y0 + 1, X1 - X0, 1, P['red'])
    m = big('OCTOBER', 4); xx = 378 - m.shape[1] // 2; yy = Y0 + 26; put_mask(lay, xx + 1, yy + 2, m, P['red']); put_mask(lay, xx, yy, m, P['cream'])
    m = big('TUES', 6); put_mask(lay, 378 - m.shape[1] // 2, 296, m, P['ink'])
    for r in range(5):                                                                                          # round it and round again, with a carpenter's flat pencil
        a0 = -2.2 + r * .5; n = 900; wob = q.rand() * 6
        for i in range(n):
            a = a0 + i / n * (6.5 + (r == 4) * .7); R = 1 + .035 * np.sin(a * 2 + wob) + (r - 2) * .032 + (i / n - .5) * .03; xx = 378 + np.cos(a) * 98 * R; yy = 317 + np.sin(a) * 60 * R; th = 3 if np.sin(a * 1.5 + r) > -.5 else 2
            for t in range(th): lay.dot(xx, yy + t, P['ink'] + (1 if t == th - 1 and (i // 40 + r) % 3 == 0 else 0))
    for dy in range(-5, 6):
        for dx in range(-5, 6):
            d = np.hypot(dx, dy)
            if d < 5.4: lay.dot(378 + dx, Y0 + 10 + dy, P['iron'] + (2 if dx + dy < -4 else 1 if dx + dy < 3 else 0))
    lay.box(376, Y0 + 16, 6, 3, P['red']); return [('forge_day', lay, P)]
HALL = Pal(side='#15141d #23222c #34333e #484652 #605e68 #807c7c', frame='#0f0d14 #221e28 #3a343e #564e56 #766c6e #9a9088', paper='#0b0a11 #13101a #1d1824 #2a212e #3a2e38', floor='#0c090d #181012 #271a18 #3a2720 #523828 #6e4e34', run='#1a0e12 #2c161a #401f20 #5c3226', glow='#7a4c24 #b07432 #e0a84e #f8dc96', door='#0c0b12 #17141d #241e29 #352b34 #4a3c42', brass='#6a4a20 #d8a850', pic='#0a090e #4a3c30 #80684a #1e1c26 #34323e')
def hall():
    P = HALL; lay = Lay(W, H); O = (214, -30, 546, 540); I = (330, 150, 430, 322); y, x = np.mgrid[0:H, 0:W].astype(float)
    planks(lay, P['side'], 0, 0, O[0] - 26, H, 30, 4, 3, 6, 3, off=6, lit=2); planks(lay, P['side'], O[2] + 26, 0, W, H, 30, 14, 3, 6, 3, off=6, lit=2)                                 # her boards, outside
    out = (x < O[0] - 26) | (x >= O[2] + 26); far_ = out & (np.minimum(np.abs(x - 188), np.abs(x - 572)) > 150 + 16 * np.sin(y * .02)); lay.put(far_ & (lay.a > P['side']), lay.a - 1)
    s0, s1, s2, s3 = (x - O[0]) / (I[0] - O[0]), (O[2] - x) / (O[2] - I[2]), (y - O[1]) / (I[1] - O[1]), (O[3] - y) / (O[3] - I[3]); m = np.minimum(np.minimum(s0, s1), np.minimum(s2, s3)); ins = (x >= O[0]) & (x < O[2]) & (y < O[3]); z = m / np.maximum(.05, 1.32 - m) * 3.1
    hallw = ins & (m < 1); wl = hallw & ((s0 <= m) | (s1 <= m)); fl = hallw & (s3 <= m) & ~wl; ce = hallw & (s2 <= m) & ~wl & ~fl; W_ = P['paper']
    lay.put(ins, W_ + 1); lay.put(ce, W_ + 0); st = (z * 2.6) % 1; ydn = O[3] - (O[3] - I[3]) * m; yup = O[1] + (I[1] - O[1]) * m; yy = (y - yup) / np.maximum(1, ydn - yup); left = wl & (s0 <= m); lay.put(wl, W_ + 1); lay.put(wl & (st < .5), W_ + 2)              # a striped paper, narrower and narrower
    lay.put(wl & (st > .22) & (st < .28), W_ + 3); lay.put(wl & (yy > .74), P['frame'] + 1); lay.put(wl & (yy > .74) & (((z * 3.4) % 1) < .1), P['frame']); lay.put(wl & (np.abs(yy - .742) < .008), P['frame'] + 3); lay.put(wl & (np.abs(yy - .757) < .006), P['frame']); lay.put(wl & (yy > .955), P['frame'] + 2)
    u = (x - 380) / (166 * (1 - m) + 50 * m); F = P['floor']; b = np.floor(u * 4.2); bt = (b * 7 % 3 == 0); lay.put(fl, F + 2); lay.put(fl & bt, F + 3); lay.put(fl & (((u * 4.2) % 1) < .06 + .05 * m), F + 0); R = P['run']; rn = fl & (np.abs(u) < .54); lay.put(rn, R + 1); lay.put(rn & (np.abs(u) > .44), R + 3); lay.put(rn & (np.abs(u) > .50), R + 0); lay.put(rn & (np.abs(u) < .40) & (np.abs(u) > .36), R + 2)
    dz = (z * 1.55) % 1; lay.put(rn & (np.abs(u) < .34) & (np.abs(dz - .5) * 1.25 + np.abs(u) < .42), R + 2); lay.put(rn & (np.abs(u) < .34) & (np.abs(dz - .5) * 1.25 + np.abs(u) < .2), R + 3)      # its lozenges
    d = (y - I[3]); jag = 3 * np.sin(np.floor(y / 3) * 2.4); e = lambda l, w: fl & (d < l) & (np.abs(x - 380) < w + d * (.42 if l > 30 else .2) + jag - np.maximum(0, d - l * .55) * 1.1)
    lay.put(e(86, 46), F + 4); lay.put(e(86, 46) & rn, R + 3); lay.put(e(46, 44), P['glow']); lay.put(e(22, 42), P['glow'] + 1); lay.put(e(9, 41), P['glow'] + 2)                                          # the light under the door
    X0, Y0, X1, Y1 = I; Q = P['door']; lay.box(X0, Y0, X1 - X0, Y1 - Y0, W_ + 2); lay.box(X0 + 6, Y0 - 4 + 10, 88, Y1 - Y0 - 6, P['frame'] + 2); lay.box(X0 + 6, Y0 + 6, 2, Y1 - Y0 - 6, P['frame'] + 4); lay.box(X0 + 6, Y0 + 6, 88, 2, P['frame'] + 3); lay.box(X0 + 12, Y0 + 12, 76, Y1 - Y0 - 12, Q)
    lay.box(X0 + 14, Y0 + 14, 72, Y1 - Y0 - 17, Q + 2); lay.box(X0 + 14, Y0 + 14, 1, Y1 - Y0 - 17, Q + 4)
    for a, b_, w, h in ((21, 22, 26, 62), (53, 22, 26, 62), (21, 98, 26, 58), (53, 98, 26, 58)): lay.box(X0 + a, Y0 + b_, w, h, Q + 1); lay.box(X0 + a, Y0 + b_, w, 2, Q); lay.box(X0 + a, Y0 + b_, 2, h, Q); lay.box(X0 + a + w - 1, Y0 + b_, 1, h, Q + 3); lay.box(X0 + a, Y0 + b_ + h - 1, w, 1, Q + 4); lay.box(X0 + a + 5, Y0 + b_ + 6, w - 10, h - 12, Q + 2)
    lay.box(X0 + 12, Y1 - 3, 76, 3, P['glow'] + 3); lay.box(X0 + 10, Y1 - 3, 2, 3, P['glow'] + 1); lay.box(X0 + 88, Y1 - 3, 2, 3, P['glow'] + 1); lay.box(X0 + 15, Y1 - 4, 70, 1, P['glow'] + 1); lay.box(X0 + 12, Y0 + 40, 1, 124, P['glow']); lay.box(X0 + 79, Y0 + 84, 5, 5, P['brass']); lay.box(X0 + 79, Y0 + 84, 3, 3, P['brass'] + 1)
    for side in (0, 1):                                                                                          # photographs down both walls, too dark to make out
        for m0, m1 in ((.20, .37), (.47, .60), (.68, .77)):
            for px in range(int(116 * (m1 - m0))):
                mm = m0 + px / 116; X = int(O[0] + 116 * mm) if side == 0 else int(O[2] - 1 - 116 * mm); u0, d0 = O[1] + 180 * mm, O[3] - 218 * mm; a, b_ = int(u0 + (d0 - u0) * .27), int(u0 + (d0 - u0) * .47); w = int(116 * (m1 - m0)); fr = max(1, round(3 * (1 - mm)))
                for Y in range(a, b_ + 1):
                    ed = min(px, w - 1 - px, Y - a, b_ - Y); c = (px - w / 2) / (w * .32), (Y - (a + b_) / 2) / ((b_ - a) * .34); lay.dot(X, Y, P['pic'] + (2 if ed == 0 and (Y - a < 1 or px == 0) else 1 if ed < fr else 0 if ed < fr + 1 else 4 if np.hypot(*c) < 1 and not (abs(c[0]) < .42 and c[1] > -.55) else 3))
                lay.dot(X, b_ + 1, W_); lay.dot(X, b_ + 2, W_)
    f = P['frame']                                                                                               # the front door's frame, round it all
    for a, sgn in ((O[0] - 26, 1), (O[2], -1)):
        prof = [0, 4, 3, 3, 3, 2, 3, 3, 3, 3, 3, 3, 4, 3, 3, 3, 3, 3, 1, 4, 3, 2, 2, 1, 1, 0]; prof = prof if sgn > 0 else prof[::-1]
        for i_, v in enumerate(prof): lay.box(a + i_, 0, 1, H, f + v)
        g = rng(int(a)); [lay.box(a + 3 + g.randint(0, 13), g.randint(0, H), 1, g.randint(8, 40), f + 2) for _ in range(26)]
    planks(lay, f, O[0], O[3], O[2], H, 20, 5, 3, 6, 2); return [('ag_hall', lay, P)]
POND = Pal(water='#141c2a #1e2a38 #2c3a48 #4a4a50 #76604e #a87a50 #d29c5a #f2c880', leaf='#0e1a14 #1a3020 #2a4a2a #44683a #6c8a48', wood='#120a08 #26160e #3c2616 #563822 #724e32 #94704a', shape='#050509 #0c0c14')
PW, PH = 420, 330
def pond():
    P = POND; lay = Lay(PW, PH); y, x = np.mgrid[0:PH, 0:PW].astype(float); A = P['water']; sun = np.exp(-((x - 262) / 74) ** 2)
    n = noise(PW, PH, 46, 3.2, 4, 2); v = 6.1 - y / PH * 5.4 + sun * 1.5 * (1 - y / PH * .8) + (n - .5) * 3.0; lay.put(np.ones((PH, PW), bool), A + sweep(np.clip(np.round(v), 0, 7).astype(int), 16))
    q = rng(5)                                                                                                   # ripples: long thin lenses, a light one with its dark under it, closer together further off
    for _ in range(330):
        Y = int(PH * q.rand() ** 1.25 * .82); l = int(5 + (Y / PH) * 30 * q.rand() + q.rand() * 9); X = q.randint(-10, PW); base = lay.a[min(PH - 1, Y), min(PW - 1, max(0, X + l // 2))]
        lay.box(X, Y, l, 1, min(A + 7, base + 1)); lay.box(X + l // 4, Y + 1, max(1, l // 2), 1, max(A, base - 1))
    L = P['leaf']
    for cx, cy, r in ((18, 40, 13), (46, 58, 16), (12, 78, 15), (58, 92, 12), (30, 108, 17), (66, 124, 10), (8, 142, 13), (40, 152, 14), (86, 72, 8), (76, 40, 9), (18, 184, 12)):
        for dy in range(-r, r + 1):
            for dx in range(int(-r * 1.6), int(r * 1.6) + 1):
                d = np.hypot(dx / 1.6, dy) / r
                if d > 1 or (dx > 0 and abs(dy - dx * .12) < 1 + dx * .05): continue
                a = np.arctan2(dy, dx / 1.6); vein = d > .2 and abs(((a / 6.283 * 9) % 1) - .5) < .05; lay.dot(cx + dx, cy + dy, L + (0 if d > .93 and dy > 0 else 4 if d > .88 and dy < 0 else 1 if vein else 3 if dx * .4 + dy < -r * .18 else 2))
        for dx in range(int(-r * 1.3), int(r * 1.3)): Y = cy + int(np.sqrt(max(0, 1 - (dx / 1.6 / r) ** 2)) * r) + 1; lay.dot(cx + dx, Y, A)
    e = 228; q = rng(9); X = -6; lay.box(0, e - 9, PW, 9, A); lay.box(0, e - 11, PW, 2, A + 1)                    # the dock's last boards, from above, and the dark under their edge
    while X < PW:
        w = 26 + q.randint(0, 4); y0 = e + q.randint(0, 5); b = 3 + (q.rand() > .6) - (q.rand() > .7); M = P['wood']; lay.box(X, y0, w, PH - y0, M + b); lay.box(X, y0, w, 1, M + 5); lay.box(X, y0 + 1, w, 3, M + b - 1); lay.box(X, y0 + 4, w, 1, M + 1); lay.box(X, y0, 1, PH, M + min(5, b + 1)); lay.box(X + w - 2, y0, 2, PH, M)
        for _ in range(9):
            gx = X + 3 + q.randint(0, w - 7); gy = y0 + 6 + q.randint(0, 80); [lay.dot(gx + (k // 17), gy + k, M + b + (1 if _ % 3 == 0 else -1)) for k in range(q.randint(8, 40))]
        for nx in (6, w - 9): lay.box(X + nx, y0 + 9, 2, 2, M); lay.dot(X + nx, y0 + 9, M + 5)
        X += w
    H2_ = Lay(44, 80); K = P['shape']                                                                            # too tall, too thin, a round head
    for Y in range(80):
        for X in range(44):
            dx = X - 21.5; hd = np.hypot(dx / 7.6, (Y - 8) / 7.8) < 1; nk = 14 < Y < 21 and abs(dx) < 1.6; sh = Y >= 19 and abs(dx) < min(9, 1.6 + (Y - 18) ** 1.25 * 1.1) and (Y < 25 or abs(dx) < 5 - (Y - 25) * .034); c = 7.6 + np.sin((Y - 22) / 58 * 3.1) * 2.2; ar = 22 <= Y < 74 and abs(abs(dx) - c) < 1.5 - (Y - 22) * .012 or 66 <= Y < 77 and abs(dx) > 6 and int(abs(abs(dx) - c)) in (0, 2) and abs(abs(dx) - c) < 3
            if hd or nk or sh or ar: H2_.dot(X, Y, K + (1 if dx < -1 and (hd or sh) else 0))
    return [('pond_water', lay, P), ('pond_shape', H2_, P)]
def second(out):
    os.makedirs(out, exist_ok=True)
    for f, r in ((forge, (60, 108, 700, 429)), (hall, (64, 126, 704, 447)), (pond, (50, 80, 370, 240))):
        L = f(); im = L[0][1].rgba(L[0][2].l)
        if f is pond: im.alpha_composite(L[1][1].rgba(L[1][2].l), (222, 146))
        k = 1280 // (r[2] - r[0]); im.crop(r).resize(((r[2] - r[0]) * k, (r[3] - r[1]) * k), Image.NEAREST).convert('RGB').save(f'{out}/{L[0][0]}_2x.png')

# ---------------------------------------------------------------- the third group: his house's doors, from inside (front_shut, back_morn, back_shut, back_dawn, back_noon). One wall, one floor, one door
def boards(lay, M, x0, y0, x1, y1, bw, seed, v=2, n=6, seam=2, lit=1):
    """the same boards, standing"""
    t = Lay(y1 - y0, x1 - x0); planks(t, 1, 0, 0, y1 - y0, x1 - x0, bw, seed, v, n, seam, lit=lit); a = t.a.T; lay.a[y0:y1, x0:x1] = np.where(a > 0, a - 1 + M, lay.a[y0:y1, x0:x1])
def step(lay, m, M, n, k):
    """a patch of light or shade: every step of this ramp inside it goes k up or down"""
    r = m & (lay.a >= M) & (lay.a < M + n); lay.a[r] = np.clip(lay.a[r] + k, M, M + n - 1)
def pmask(P, w=W, h=H):
    from PIL import ImageDraw
    im = Image.new('L', (w, h)); ImageDraw.Draw(im).polygon([(float(a), float(b)) for a, b in P], fill=255); return np.asarray(im) > 0
def rod(lay, x0, y0, x1, y1, r0, r1, M, n, lx=-.6, ly=-.6, out=1):
    """a round stick from one point to another: its lit side, its body, its dark side, and a dark edge away from the light"""
    dx, dy = x1 - x0, y1 - y0; L2 = max(1e-6, dx * dx + dy * dy); R = max(r0, r1) + 1
    for Y in range(int(min(y0, y1) - R), int(max(y0, y1) + R) + 1):
        for X in range(int(min(x0, x1) - R), int(max(x0, x1) + R) + 1):
            t = min(1, max(0, ((X - x0) * dx + (Y - y0) * dy) / L2)); r = r0 + (r1 - r0) * t; ox, oy = X - x0 - dx * t, Y - y0 - dy * t; d = np.hypot(ox, oy)
            if d > r + .2: continue
            k = (ox * lx + oy * ly) / max(1, r); lay.dot(X, Y, M + (0 if n == 1 else 0 if out and d > r - .8 and k < .1 else n - 1 if k > .55 else n - 2 if k > .18 else max(1, n - 3) if k > -.3 else max(0, n - 4)))
def floor(lay, M, y0, seed, v=2, n=6, cx=381, h0=7, g=1.42):
    q = rng(seed); y, h = y0, float(h0)
    while y < H:
        y2 = min(H, int(round(y + h))); planks(lay, M, 0, y, W, y2 + (0 if y2 < H else 40), max(4, y2 - y + (0 if y2 < H else 40)), q.randint(1 << 20), v, n, 2 if h > 11 else 1); sp = 1 + (y - y0) / 150
        for j in range(-4, 5): X = int(cx + (j * 150 + q.randint(0, 120)) * sp); lay.box(X, y, 1 + (h > 18), y2 - y, M); lay.box(X + 1 + (h > 18), y + 1, 1, y2 - y - 1, M + v + 1)
        y = y2; h *= g
def ptree(lay, P, leaf, x, y, r, seed, fr=False):
    global IX; keep = IX; IX = dict(IX, tree=P['trunk'], leaf=P[leaf]); (fir(lay, int(x), int(y), int(r * 3.4), 'leaf', seed) if fr else tree(lay, int(x), int(y), r, 'leaf', seed)); IX = keep
MORN = dict(wall='#1c100b #341e10 #523218 #744a28 #9a6c3e #c49458', iron='#100e14 #25222c #454250 #7e7a88 #c8c4c8', chair='#1a0c08 #3a1e10 #68401e #9a6a34 #c89850 #f0cc84', rush='#5a3c1c #8c662e #bc9448 #dcbc70', light='#d6965a #ffd28a #fff0cc')
RED = Pal(door='#1e0d0a #401a12 #682c1e #8c4430 #b26648 #d8966c', **MORN); GREEN = Pal(door='#0c1a1a #173030 #264c4a #3a6860 #5a8e80 #8ec0ac', **MORN)
def shutdoor(chair):
    P = RED if chair else GREEN; lay = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; x0, x1, y0, y1 = 292, 470, 70, 414; A, D, I = P['wall'], P['door'], P['iron']; q = rng(4)
    boards(lay, A, 0, 0, W, y1, 64, 11, 2, 6, 3); step(lay, (y < y1) & (np.abs(x - 381) > 236 + 14 * np.sin(y * .013)), A, 6, -1); lay.box(0, y1 - 15, W, 15, A + 2); lay.box(0, y1 - 15, W, 1, A + 4); lay.box(0, y1 - 14, W, 2, A + 3); lay.box(0, y1 - 4, W, 4, A)
    for a, b, w, h in ((x0 - 16, y0 - 16, 16, y1 - y0 + 16), (x1, y0 - 16, 16, y1 - y0 + 16)): boards(lay, A, a, b, a + w, b + h, 40, a, 3, 6, 1); lay.box(a, b, 1, h, A); lay.box(a + 1, b, 2, h, A + 5 if a < x0 else A + 4); lay.box(a + w - 2, b, 2, h, A + 1)
    planks(lay, A, x0 - 16, y0 - 16, x1 + 16, y0, 40, 7, 3, 6, 1); lay.box(x0 - 16, y0 - 16, x1 - x0 + 32, 1, A + 5); lay.box(x0 - 16, y0 - 17, x1 - x0 + 32, 1, A); lay.box(x0, y0 - 2, x1 - x0, 2, A)
    boards(lay, D, x0, y0, x1, y1 - 5, 30, 21, 3, 6, 3); step(lay, (y < y0 + 70 + 8 * np.sin(x * .03)) & (x >= x0) & (x < x1), D, 6, -1); lay.box(x0, y0, 2, y1 - y0 - 5, D); lay.box(x1 - 2, y0, 2, y1 - y0 - 5, D); lay.box(x0, y0, x1 - x0, 5, D)
    for b in (126, 330):                                                                                          # the two ledges, nailed through
        planks(lay, D, x0 + 4, b - 13, x1 - 4, b + 13, 26, b, 3, 6, 1); lay.box(x0 + 4, b - 13, x1 - x0 - 8, 2, D + 5); lay.box(x0 + 4, b + 12, x1 - x0 - 8, 3, D)
        for k in range(6): lay.box(x0 + 13 + k * 30, b - 2, 4, 4, I); lay.box(x0 + 13 + k * 30, b - 2, 3, 3, I + 2); lay.box(x0 + 13 + k * 30, b - 2, 1, 1, I + 4)
    step(lay, (x >= x0 + 2) & (x < x1 - 2) & (y > y1 - 26 + 4 * np.sin(x * .09)) & (y < y1 - 5), D, 6, 1); step(lay, (x >= x0 + 2) & (x < x1 - 2) & (y > y1 - 11) & (y < y1 - 5), D, 6, 1)
    floor(lay, A, y1, 31, 2, 6); d = y - y1
    for w, l, k in ((108, 118, 1), (96, 66, 1), (88, 26, 1)): step(lay, (y >= y1) & (d < l + 5 * np.sin(x * .05)) & (np.abs(x - 381) < w + d * (.72 if k else .5)), A, 6, k)      # the day, lying on the boards
    lay.box(x0, y1 - 5, x1 - x0, 1, P['light']); lay.box(x0, y1 - 4, x1 - x0, 3, P['light'] + 2); lay.box(x0, y1 - 1, x1 - x0, 1, P['light'] + 1)
    kx, ky = (x0 + 34, 246) if chair else (x1 - 34, 246)                                                             # the knob on its plate, and the bolt across
    for j in range(-22, 23):
        for i_ in range(-7, 8):
            if abs(i_) + max(0, abs(j) - 17) < 8: lay.dot(kx + i_, ky + j, I + (0 if abs(i_) > 5 or abs(j) > 20 else 2 if i_ < -2 else 1))
    for j in range(-9, 10):
        for i_ in range(-9, 10):
            r = np.hypot(i_, j)
            if r < 8.6: lay.dot(kx + i_, ky - 2 + j, I + (0 if r > 7.4 else 4 if i_ + j < -6 else 3 if i_ + j < 0 else 2 if i_ + j < 6 else 1))
    lay.box(kx - 1, ky + 11, 3, 6, I); bx = x0 - 10 if chair else x1 - 44; lay.box(bx, 187, 56, 13, I); lay.box(bx + 1, 188, 54, 4, I + 3); lay.box(bx + 1, 188, 54, 1, I + 4); lay.box(bx + 1, 192, 54, 6, I + 2); lay.box(bx + 1, 196, 54, 2, I + 1)
    for k in (6, 40): lay.box(bx + k, 183, 9, 21, I); lay.box(bx + k + 1, 184, 6, 19, I + 1); lay.box(bx + k + 1, 184, 2, 19, I + 2); lay.box(bx + k + 3, 185, 2, 2, I + 3); lay.box(bx + k + 3, 200, 2, 2, I + 3)
    if chair:
        C = P['chair']; X = kx + 4; sh = ((x - X - 12) / 66.) ** 2 + ((y - y1 - 36) / 13.) ** 2 < 1; step(lay, sh, A, 6, -2)
        rod(lay, X - 50, ky + 126, X - 48, y1 + 10, 4.2, 3.8, C, 5); rod(lay, X + 50, ky + 126, X + 48, y1 + 10, 4.2, 3.8, C, 5)                                                # the far legs' feet are behind the near ones
        rod(lay, X - 34, ky + 20, X - 40, ky + 122, 4.8, 4.8, C, 6); rod(lay, X + 34, ky + 20, X + 40, ky + 122, 4.8, 4.8, C, 6)
        for yy, h in ((ky + 13, 12), (ky + 44, 9), (ky + 66, 9)):                                                       # the slats, bowed
            for i_ in range(-34, 35):
                b = int(round(3 * np.cos(i_ / 35 * 1.5))); [lay.dot(X + i_, yy + j - b, C + (0 if j in (0, h - 1) else 5 if j == 1 else 4 if j < h * .5 else 3 if i_ < 22 else 2)) for j in range(h)]
        for j in range(30):                                                                                              # the seat: four corners of plaited rush, meeting in the middle
            w = 40 + j * .5
            for i_ in range(-int(w), int(w) + 1):
                u, vv = abs(i_) / w, abs(j - 15) / 15; side = u > vv; k = (int(w - abs(i_)) if side else int(15 - abs(j - 15))) ; lay.dot(X + i_, ky + 92 + j, C if j in (0, 29) or w - abs(i_) < 1 else P['rush'] + (0 if k % 4 == 3 else (3 if not side and j < 15 else 2 if (side and i_ < 0) or j < 15 else 1)))
        for i_ in range(-54, 55): [lay.dot(X + i_, ky + 122 + j, C + (0 if j in (0, 7) else 5 if j == 1 else 4 if j < 4 else 2)) for j in range(8)]
        rod(lay, X - 50, ky + 158, X + 50, ky + 158, 3, 3, C, 6, -.1, -.9); rod(lay, X - 52, ky + 126, X - 50, y1 + 36, 5.4, 4.6, C, 6); rod(lay, X + 52, ky + 126, X + 50, y1 + 36, 5.4, 4.6, C, 6)
    return [('front_shut' if chair else 'back_morn', lay, P)]
BD = (300, 104, 462, 432)
NOON = Pal(wall='#1c100c #34200f #523418 #724c26 #946a38 #b88c50', frame='#2a1a10 #4a3220 #745434 #a07c50 #caa674 #f0d6a0', leaf='#0e201c #1c3a34 #2c564c #407468 #5c9484 #84b8a2', sky='#5a94c4 #78acd2 #9cc6de #c4dce2 #f4f0dc', grass='#46501e #66702a #8a8a38 #ae9f48 #d0ba62 #e8d684', trunk='#2c1c14 #4a3020 #6a4a30 #8c6a44 #a8845a', red='#4e2010 #7a3a1a #a85a26 #d08638 #f0b45c', oak='#22301a #3a5024 #587034 #7c8e46 #a8b05e', straw='#6a4a18 #a87c2c #dcae4c #f8dc88')
DAWN = Pal(wall='#05060a #0a0b13 #11131e #191c2a #232838 #303648', frame='#0b0c14 #171a26 #262b3a #3a4152 #566072 #7c8794', leaf='#05080c #0a1017 #101a23 #182631 #233542 #34495a', sky='#66707e #7c8691 #949ea4 #b0b8b6 #cfd1c9', grass='#474f50 #5a6260 #6e7571 #848a83 #979c92 #a8aba1', trunk='#666f76 #6e777d #767f84 #7e868a #868e91', red='#6c757c #758087 #7e898e #889295 #929c9d', oak='#6c757c #747e85 #7c868c #848e92 #8c9698', straw='#66707e #7c8691 #949ea4 #b0b8b6',
  coat='#07050b #0d0a13 #15111d #1f1a2a #2c2638 #453d5a #7f7a98', stick='#0b0706 #1d120d #352218 #523826 #7a5a40', bone='#1a1618 #48403f #7c7269 #a89d8c #ccc3b0 #e6dfcd', pump='#0c0505 #1f0c0b #351411 #4e2016 #69301b #844526 #a8774c', rim='#8f9692 #b0b4b2', stem='#12180c #24301a #3c4c28 #5c6c42', blood='#18080e #2c0e1a #3a1422', dark='#040204')
def opendoor(noon):
    P = NOON if noon else DAWN; lay = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; x0, y0, x1, y1 = BD; A, F, L, S, G = (P[k] for k in ('wall', 'frame', 'leaf', 'sky', 'grass')); inn = (x >= x0) & (x < x1) & (y >= y0) & (y < y1)
    gl = 318 + np.round((noise(W, 1, 50, 2, 7, 2)[0] - .5) * 12).astype(int)[x]; v = (y - y0) / (gl - y0) * 4.4 + (noise(W, H, 90, 12, 5, 2) - .5) * (1.6 if noon else 2.4); lay.put(inn & (y < gl), S + sweep(np.clip(v, 0, 4).astype(int), 40))
    n = noise(W, H, 34, 9, 6, 2); lay.put(inn & (y >= gl), G + sweep((np.where(n > .7, 4, np.where(n > .36, 3, 2)) if noon else np.clip(5 - (y - gl) / 32 + (n - .5) * 1.4, 1, 5)).astype(int), 20))
    q = rng(61); T = sorted((316 + q.randint(0, 9), q.randint(x0 - 6, x1 + 6), 9 + q.rand() * 8, q.randint(1 << 20), q.rand()) for _ in range(17)); tr = Lay(W, H)
    for b, a, r, sd, k in T: ptree(tr, P, 'red' if k > .5 else 'oak', a, b, r, sd, k < .22)
    lay.a = np.where((tr.a > 0) & inn, tr.a, lay.a)
    if noon:
        for i_ in range(74): a, b = q.randint(x0, x1), int(330 + 96 * q.rand() ** .8); bl = 3 + int((b - 320) / 22); [lay.dot(a + dx * (1 + k // 4), b - k, G + (5 if k > bl * .5 else 3 if dx else 4)) for dx in (-1, 0, 1) for k in range(bl - abs(dx)) if x0 <= a + dx * (1 + k // 4) < x1]
    else:
        for yy, a, w in ((330, 300, 90), (338, 372, 90), (352, 312, 120), (370, 330, 132)): lay.box(max(x0, a), yy, min(w, x1 - a), 2, G + 5); lay.box(max(x0, a + 9), yy - 1, min(w - 22, x1 - a - 9), 1, G + 5)
    wall = (y < y1 + 8) & ~inn; t = Lay(W, H); boards(t, A, 0, 0, W, y1 + 8, 47, 17, 2, 6, 3); lay.a = np.where(wall, t.a, lay.a); near = np.maximum(np.maximum(x0 - x, x - x1), y0 - y); step(lay, wall & (near < 46 + 7 * np.sin(y * .021)), A, 6, 1); step(lay, wall & (near > 190 + 16 * np.sin(y * .017)), A, 6, -1)
    lay.put(wall & (y > y1 - 26) & (y < y1), A + 2); lay.put(wall & (y > y1 - 26) & (y < y1 - 23), A + 4); lay.put(wall & (y >= y1 - 3), A)
    for e in range(17):
        k = 4 if e < 2 else 5 if e < 4 else 3 if e < 9 else 2 if e < 14 else 1 if e < 16 else 0; lay.box(x0 - 1 - e, y0 - 1 - e, 1, y1 - y0 + 1 + e, F + (max(0, k - 1) if e >= 4 else k)); lay.box(x1 + e, y0 - 1 - e, 1, y1 - y0 + 1 + e, F + k); lay.box(x0 - 1 - e, y0 - 1 - e, x1 - x0 + 2 + e * 2, 1, F + (max(0, k - 1) if e < 9 else k))
    for X in range(204, 296):                                                                                            # the door, swung in against the wall
        u = (296 - X) / 92; t0, b0 = y0 - u * 20, y1 + u * 32; c = (u * 3.02) % 1; base = 3 + (int(u * 3) % 2) - (u > .62)
        for Y in range(int(round(t0)), int(b0)):
            w = (Y - t0) / (b0 - t0); k = base + (1 if u < .10 else 0)
            if c < .05: k = 0
            if .12 < w < .2 or .78 < w < .86: k = base + (2 if w < .132 or .78 < w < .792 else 1 if w < .19 or .78 < w < .85 else -2)
            if w < .008 or w > .992 or u > .975: k = 0
            elif u > .95: k = 5
            lay.dot(X, Y, L + max(0, min(5, k)))
    g = rng(77)
    for _ in range(26):
        X = g.randint(208, 292); u = (296 - X) / 92; c = (u * 3.02) % 1; Y = g.randint(130, 430)
        for k in range(g.randint(10, 46)):
            if .1 < c < .95 and lay.a[min(H - 1, Y + k), X] in (L + 2, L + 3, L + 4): lay.a[Y + k, X] -= 1
    for j in range(-9, 10):
        for i_ in range(-6, 7):
            r = np.hypot(i_ / 5.2, j / 7.6)
            if r < 1: lay.dot(216 + i_, 284 + j, F + (0 if r > .84 and i_ + j > 0 else 5 if i_ + j < -5 else 3 if i_ + j < 3 else 1))
    floor(lay, A, y1 + 8, 47, 2, 6); lay.box(0, y1, W, 8, F + 1); lay.box(x0 - 16, y1, x1 - x0 + 32, 8, F + 3); lay.box(x0 - 16, y1, x1 - x0 + 32, 2, F + 5); lay.box(x0 - 16, y1 + 7, x1 - x0 + 32, 1, F); d = y - y1 - 8
    for w, l in ((92, 104), (80, 58)): step(lay, (d >= 0) & (d < l + 5 * np.sin(x * .05)) & (np.abs(x - 381 - d * .1) < w + d * .75), A, 6, 1)
    if noon:
        for _ in range(150):                                                                                              # straw, on the sill and the step, and trodden in
            a = (q.rand() - .5) * 1.7; l = 8 + q.randint(0, 17); X = 381 + (q.rand() + q.rand() - 1) * 92; Y = y1 - 7 + q.rand() ** 1.6 * 52; k = q.randint(1, 4)
            for m in range(l): lay.dot(X + np.cos(a) * m, Y + 1 + np.sin(a) * m * .42, P['straw']); 
            for m in range(l): lay.dot(X + np.cos(a) * m, Y + np.sin(a) * m * .42, P['straw'] + (3 if m < l * .3 else k))
        fr = Lay(W, H); fr.a = lay.a.copy(); fr.a[y0:y1 - 12, x0:x1] = 0; return [('back_noon', lay, P), ('back_noon_front', fr, P)]
    for X in (366, 401): step(lay, (d >= 0) & (d < 60) & (np.abs(x - X - (X - 384) * d * .02) < 4 + d * .05), A, 6, -2)
    step(lay, (d > 24) & (d < 116) & (np.abs(x - 384 - d * .1) < 30 + d * .3), A, 6, -1); hollow1(lay, P); return [('back_dawn', lay, P)]
def hollow1(lay, P):
    """what stands in the doorway, line for line as it was: too tall for the door, the neck folded over twice to bring the head in under the frame. The light is behind it: what you see is mostly edge"""
    cx = 381; y1 = BD[3]; y0 = BD[1]; C, K, B, U, M = (P[k] for k in ('coat', 'stick', 'bone', 'pump', 'stem')); y, x = np.mgrid[0:H, 0:W].astype(float)
    for a, b in ((366, 361), (396, 401)): rod(lay, a, 352, b, y1 - 5, 3.3, 2.7, K, 5, .7, -.3); m = a + (b - a) * .45; rod(lay, m - 1, 379, m + 1, 382, 4, 3.8, K, 5, .7, -.3); rod(lay, b - 1, y1 - 5, b + 1, y1 - 4, 3.8, 3.8, K, 5, .6, -.5)
    for s in (-1, 1):
        q = rng(9 + s); a, b, c = (cx + s * 37, 268), (cx + s * 66, 306), (cx + s * 61, 352); rod(lay, *a, *b, 11, 8, C + 1, 4, s * .2, -.8); rod(lay, *b, *c, 8.4, 7, C + 1, 4, s * .9, -.2)
        for i_ in range(-7, 8): l = 2 + q.randint(0, 8); [lay.dot(c[0] + i_, 356 + k, C + (1 if k >= l - 2 else 3)) for k in range(l)]
        for i_ in range(0, 61):                                                                                       # the cold line down the outside of the sleeve
            u = i_ / 60; pt = (a[0] + (b[0] - a[0]) * u / .45 + s * 8, a[1] + (b[1] - a[1]) * u / .45 - 6 + u * 8) if u < .45 else (b[0] + (c[0] - b[0]) * (u - .45) / .55 + s * 7.6, b[1] + (c[1] - b[1]) * (u - .45) / .55); lay.box(int(pt[0]), int(pt[1]), 1, 2, C + 6)
        hx, hy = c[0], 356; rod(lay, hx, hy - 3, hx - s, hy + 9, 3.4, 3.2, B, 6, .5, -.6)
        for k in range(4):
            w = (k - 1.4) * 3.1 * s; a0, b0 = hx - s + w * .7, hy + 9; a1, b1 = a0 + w * .55, b0 + 11 + (2 if k in (1, 2) else 0); a2, b2 = a1 + w * .16, b1 + 10; a3, b3 = a2 - s * 2.4, b2 + 7
            rod(lay, a0, b0, a1, b1, 1.7, 1.3, B + 1, 5, .5, -.6); rod(lay, a1, b1 + 1, a2, b2, 1.5, 1.1, B + 1, 5, .5, -.6); rod(lay, a2, b2 + 1, a3, b3, 1.2, .5, B + 1, 5, .5, -.6, 0)
        rod(lay, hx - s * 4, hy + 4, hx - s * 11, hy + 14, 1.9, 1.4, B + 1, 5, .5, -.6); rod(lay, hx - s * 11, hy + 15, hx - s * 12, hy + 24, 1.5, .6, B + 1, 5, .5, -.6, 0)
    q = rng(3); jit = q.randint(0, 5, W); lens = q.randint(0, 14, W // 19 + 2)
    for Y in range(250, 394):                                                                                         # the coat: narrow at the shoulder, long, in folds; its hem in rags
        for X in range(306, 458):
            dx = X - cx; u = (Y - 254) / 118; w = 0 if u < 0 else min(1, np.sqrt(u * 7)) * (36 + u * 17)
            if abs(dx) > w: continue
            rag = abs(((X + 6) % 19) - 9.5) / 9.5; hem = 358 + rag * (11 + lens[X // 19]) + jit[X // 2] * .8 - (16 if abs(dx) < 8 else 0)
            if Y > hem: continue
            f_ = np.sin(dx / (5.4 + (Y - 250) * .034) + 1.1 + np.sin(Y * .021)); e = w - abs(dx); k = 6 if e < 1.7 else 4 if e < 3.6 else 3 if f_ > .62 else 1 if f_ < -.5 else 2
            if Y < 272 and k in (2, 3): k -= 1
            v = C + k
            if Y > 286 and -1 < dx < 6 - (Y - 250) * .012: v = P['blood'] + (0 if dx < 1 else 1 if dx < 3 else 2)
            if Y > hem - 2: v = C + (5 if abs(dx) > w * .5 else 3)
            lay.dot(X, Y, v)
    N = ((383, 270), (393, 250), (421, 234), (426, 226), (416, 217), (388, 202)); [rod(lay, *N[k - 1], *N[k], 6.4, 6.2, K, 5, .3, -.75) for k in range(1, 6)]
    for a, b, c, d in ((426, 230, 438, 235), (427, 226, 440, 222), (424, 222, 434, 212), (404, 246, 407, 254)): rod(lay, a, b, c, d, 2.3, .7, K, 5, .4, -.6)
    rod(lay, 419, 230, 424, 226, 1, 1, P['dark'], 1, out=0); rod(lay, 398, 243, 412, 236, .8, .8, P['dark'], 1, out=0)
    for Q in (((343, 280), (346, 246), (355, 262), (360, 240), (374, 268), (380, 290)), ((382, 290), (388, 268), (398, 258), (402, 250), (409, 264), (416, 244), (420, 280))):
        m = pmask(Q); ed = m & (~np.roll(np.roll(m, 1, 1), 2, 0) | ~np.roll(np.roll(m, -2, 1), 1, 0)); lay.put(m, C + 2); lay.put(m & (np.sin(x * .7 + y * .1) > .45), C + 3); lay.put(m & (y > 274), C + 1); lay.put(ed, np.where(y < 270, C + 6, C + 5))
    hx, hy, rx, ry, a = 370, 180, 52, 43, -.2; ca, sa = np.cos(a), np.sin(a); T = lambda p: (hx + p[0] * ca - p[1] * sa, hy + p[0] * sa + p[1] * ca)
    HO = [[(-37, -21), (-6, 3), (-14, 8), (-34, 5)], [(33, -23), (38, 3), (15, 9), (7, 4)], [(-45, 6), (-37, 14), (-29, 14), (-27, 20), (-18, 20), (-16, 15), (-9, 15), (-7, 21), (6, 21), (8, 17), (15, 17), (17, 21), (28, 17), (43, 5), (38, 18), (28, 26), (20, 27), (18, 32), (9, 33), (7, 29), (1, 29), (-1, 34), (-15, 32), (-17, 27), (-28, 26), (-39, 18)]]
    X = (x - hx) * ca + (y - hy) * sa; Y = -(x - hx) * sa + (y - hy) * ca; w = rx * (.62 + .38 * np.clip((Y / ry + 1.05) * 1.1, 0, 1)); rib = np.cos(np.arcsin(np.clip(X / w, -1, 1)) * 7.2); k = 1 - .055 * (1 - rib) * np.where(Y < 0, 1, .6); v0 = Y / (ry * k); r = (X / rx) ** 2 + v0 * v0; e = 1 - np.sqrt(r); m = r <= 1
    v = 3.1 + rib * .9 - v0 * 1.3 - np.clip(X / rx - .1, 0, 1) * 2.2; lay.put(m, U + np.clip(np.round(v), 1, 5).astype(int)); lay.put(m & (rib < -.86), U + 1); lay.put(m & (e < .075) & (v0 < -.1), U + 6); lay.put(m & (e < .035) & (v0 < .25), P['rim'] + 1); lay.put(m & (e < .06) & (e >= .035) & (v0 < -.45), P['rim']); lay.put(m & (e < .035) & (v0 >= .25), U)
    ho = np.zeros((H, W), bool)
    for Q in HO: ho |= pmask([T(p) for p in Q])
    ho &= m; lay.put(ho, P['dark']); lay.put(ho & (~np.roll(np.roll(ho, 1, 1), 3, 0) | ~np.roll(np.roll(ho, -1, 1), 2, 0)), U + 1); lay.put(ho & ~np.roll(ho, -2, 0), U + 3)
    sx, sy = T((4, -39)); rod(lay, sx, sy + 3, sx + 3, y0 + 5, 6, 5, M, 4, -.4, -.6); rod(lay, sx + 3, y0 + 4, sx + 15, y0 + 4, 4.6, 4, M, 4, -.2, -.8); [rod(lay, sx, sy + 3, sx + (i_ - 3) * 6, sy + 7 + abs(i_ - 3) * 1.4, 2.2, .8, M, 4, -.3, -.7) for i_ in range(7)]
    lay.box(BD[0] - 1, y0 - 4, BD[2] - BD[0] + 2, 4, P['frame'] + 2); lay.box(BD[0] - 1, y0 - 1, BD[2] - BD[0] + 2, 1, P['frame'] + 4)
NIGHT5 = Pal(wall='#04050a #080911 #0d0f1a #141725 #1d2232 #2a3042', door='#04070b #080d13 #0d151e #14202b #1e2e3a #2c4250', light='#3c4656 #66717c #a2a9a8 #e2e6de', dog='#050508 #0d0b11 #171319 #221c21 #302829 #4a3f40 #6e6260', collar='#421216', quilt='#06060c #0c0c17 #141524 #1f2133 #2c3046 #3c425a', face='#0a0c12 #566070 #6a7484 #8c98a8')
def nightdoor():
    P = NIGHT5; lay = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; x0, x1, y0, fy = 338, 462, 136, 356; A, D, G = P['wall'], P['door'], P['light']; boards(lay, A, 0, 0, W, fy, 43, 9, 3, 6, 3); step(lay, np.abs(x - 400) > 220 + 16 * np.sin(y * .02), A, 6, -1); lay.box(0, fy - 18, W, 18, A + 2); lay.box(0, fy - 18, W, 2, A + 4); lay.box(0, fy - 3, W, 3, A)
    for e in range(13): k = 5 if e < 1 else 4 if e < 8 else 3 if e < 11 else 0; lay.box(x0 - 1 - e, y0 - 1 - e, 1, fy - y0 + e + 1, A + k); lay.box(x1 + e, y0 - 1 - e, 1, fy - y0 + e + 1, A + max(0, k - 1)); lay.box(x0 - 1 - e, y0 - 1 - e, x1 - x0 + 2 + 2 * e, 1, A + k)
    boards(lay, D, x0, y0, x1, fy, 31, 5, 3, 6, 3); lay.box(x0, y0, x1 - x0, 3, D)
    for b in (162, 296): planks(lay, D, x0 + 3, b, x1 - 3, b + 18, 18, b, 3, 6, 1); lay.box(x0 + 3, b, x1 - x0 - 6, 1, D + 5); lay.box(x0 + 3, b + 18, x1 - x0 - 6, 2, D)
    step(lay, (x >= x0) & (x < x1) & (y > fy - 22 + 3 * np.sin(x * .1)), D, 6, 1)
    for j in range(-4, 5):
        for i_ in range(-4, 5):
            if np.hypot(i_, j) < 4.4: lay.dot(x0 + 14 + i_, 256 + j, G + (1 if i_ + j < -2 else 0) if np.hypot(i_, j) < 3.5 else A)
    floor(lay, A, fy, 21, 2, 6, 400, 9); d = y - fy; gap = np.zeros((H, W), bool)
    for X in (386, 416): gap |= np.abs(x - X - (X - 400) * d * .012) < 5 + d * .05
    for w, l, k in ((62, 64, 1), (60, 34, 1), (58, 14, 2)): step(lay, (d >= 0) & (d < l + 3 * np.sin(x * .07)) & (np.abs(x - 400) < w + d * .5) & ~gap, A, 6, k)
    m = (x > x0) & (x < x1 - 1); g0 = np.minimum(np.abs(x - 386), np.abs(x - 416)) < 5
    lay.put(m & (y == fy - 4), G); lay.put(m & (y == fy - 3), G + 2); lay.put(m & (y == fy - 2), G + 3); lay.put(m & (y == fy - 1), G + 2); lay.put(m & g0 & (y >= fy - 4) & (y < fy), P['face']); lay.put(m & ~g0 & (y == fy), G)
    for j in range(-19, 20):                                                                                            # the clock on the wall
        for i_ in range(-19, 20):
            r = np.hypot(i_, j)
            if r < 18.8: lay.dot(560 + i_, 196 + j, A + 0 if r > 17.6 else A + 5 if r > 15 and i_ + j < 2 else A + 3 if r > 15 else P['face'] + (3 if i_ + j < -15 else 2 if i_ + j < 6 else 1))
    for k in range(12): lay.box(560 + round(np.sin(k * .5236) * 12.4), 196 - round(np.cos(k * .5236) * 12.4), 2 if k % 3 == 0 else 1, 2 if k % 3 == 0 else 1, P['face'])
    rod(lay, 560, 196, 553, 200, 1, .8, P['face'], 1, out=0); rod(lay, 560, 196, 563, 185, .9, .6, P['face'], 1, out=0)
    tuck1(lay, P, 300, 420); return [('back_shut', lay, P), ('back_bed', bed(P), P)]
def tuck1(lay, P, X, Y):
    """Tuck, near to, in that light: an old hound with long ears and a grey muzzle, his head low and his tail down"""
    D = P['dog']; o = lambda Q: pmask([(X + a, Y + b) for a, b in Q]); U = lambda L: np.logical_or.reduce([o(Q) for Q in L]); y, x = np.mgrid[0:H, 0:W]
    far_ = U([[(-46, -34), (-28, -34), (-34, -16), (-31, -5), (-26, -2), (-41, -2), (-43, -16)], [(30, -36), (44, -34), (41, -13), (44, -5), (47, -2), (32, -2), (32, -16)]]); tail = o([(-59, -55), (-65, -44), (-68, -24), (-63, -10), (-59, -9), (-60, -24), (-58, -38), (-50, -48)])
    body = o([(-60, -52), (-48, -62), (-28, -61), (-6, -57), (14, -60), (30, -66), (42, -48), (36, -30), (20, -21), (-4, -23), (-28, -30), (-48, -28), (-60, -38)]); legs = U([[(-61, -50), (-42, -50), (-33, -34), (-44, -18), (-43, -6), (-36, -3), (-35, 0), (-54, 0), (-55, -14), (-62, -28)], [(15, -40), (36, -40), (33, -14), (35, -5), (41, -3), (41, 0), (22, 0), (22, -14)]])
    head = o([(22, -64), (33, -75), (47, -77), (57, -71), (62, -63), (78, -57), (83, -53), (82, -47), (70, -43), (56, -43), (45, -39), (31, -44)]); ear = o([(31, -72), (42, -71), (47, -60), (45, -42), (38, -33), (30, -37), (26, -52)])
    step(lay, ((x - X + 6) / 63.) ** 2 + ((y - Y - 1) / 5.) ** 2 < 1, P['wall'], 6, -2); lay.put(far_, D + 1); n = body | legs | tail | head | ear; sh = lambda m, a, b: ~np.roll(np.roll(m, a, 1), b, 0) & m
    lay.put(n, D + 3); lay.put(body & (y > Y - 38) & ~legs, D + 2); lay.put(legs & (np.roll(legs, -5, 1) == 0), D + 4); lay.put(body & sh(body, 0, 5) & (y < Y - 44), D + 4); lay.put(head, D + 4); lay.put(head & (y > Y - 50), D + 3); lay.put(head & (x > X + 58), D + 5); lay.put(head & (x > X + 60) & (y < Y - 53), D + 6); lay.put(ear, D + 2); lay.put(ear & sh(ear, 3, 2), D + 3)
    lay.put((ear & ~np.roll(ear, -1, 1)) | (ear & ~np.roll(ear, -1, 0)), D); a = n | far_; ed = a & (~np.roll(a, 1, 1) | ~np.roll(a, -1, 0) | ~np.roll(a, 1, 0)); lay.put(ed, D); rt = n & ~np.roll(n, -2, 1); lay.put(rt & (x > X + 14), D + 6); lay.put(rt & (x <= X + 14) & (y > Y - 28), D + 5); lay.put(legs & ~np.roll(legs, -1, 0), D)
    c = np.abs((x - X - 30) * .75 + (y - Y + 42) * .62) < 1.6; lay.put(c & n & ~ear & (x > X + 16) & (x < X + 46) & (y < Y - 32), P['collar']); lay.box(X + 78, Y - 57, 5, 7, D); lay.box(X + 79, Y - 56, 2, 1, D + 6); lay.box(X + 54, Y - 63, 3, 3, D); lay.dot(X + 54, Y - 63, P['face'] + 3); lay.box(X + 66, Y - 47, 12, 1, D)
def bed(P):
    """what you see over your own feet: the quilt, and the rail at the foot of the bed"""
    lay = Lay(900, H); Q, R = P['quilt'], P['wall']; w = noise(900, 1, 40, 2, 5, 1)[0]
    for X in range(900):
        t = int(round(486 - 26 * np.exp(-((X - 330) / 74) ** 2) - 24 * np.exp(-((X - 548) / 80) ** 2) + (w[X] - .5) * 6))
        for Y in range(t, H): a, b = int((X + (Y - t) * .3) // 38), int((Y - t + w[X] * 8) // 30); s_ = int((X + (Y - t) * .3) % 38) < 1 or int((Y - t + w[X] * 8) % 30) < 1; k = (3 if (a + b) & 1 else 2) + (1 if (a * 7 + b * 3) % 5 == 0 else 0); lay.dot(X, Y, Q + (5 if Y - t < 2 else 4 if Y - t < 4 else 1 if s_ else max(0, k - (Y - t > 44))))
    lay.box(150, 470, 600, 15, R + 3); lay.box(150, 470, 600, 2, R + 5); lay.box(150, 483, 600, 2, R)
    for X in (132, 748): lay.box(X, 424, 20, 136, R + 2); lay.box(X + 4, 424, 6, 136, R + 4); lay.box(X + 6, 424, 2, 136, R + 5); lay.box(X + 17, 424, 3, 136, R); lay.box(X - 4, 412, 28, 14, R + 3); lay.box(X - 4, 412, 28, 2, R + 5); lay.box(X - 4, 424, 28, 2, R)
    return lay
def doors(): return shutdoor(1) + shutdoor(0) + nightdoor() + opendoor(0) + opendoor(1)
def third(out):
    os.makedirs(out, exist_ok=True); o = Image.new('RGB', (1290, 1300)); k = 0
    for n, lay, p in doors():
        if n in ('back_bed', 'back_noon_front'): continue
        im = lay.rgba(p.l)
        if n == 'back_shut': im.alpha_composite(bed(p).rgba(p.l).crop((70, 0, 830, 560)))
        r = (61, 140, 701, 461) if n != 'back_shut' else (72, 140, 712, 461); q = im.crop(r).convert('RGB'); q.resize((1280, 642), Image.NEAREST).save(f'{out}/{n}_2x.png'); o.paste(q, ((k % 2) * 645, (k // 2) * 326)); k += 1
    o.save(f'{out}/doors.png')

if __name__ == '__main__':
    globals()[sys.argv[1]](sys.argv[2] if len(sys.argv) > 2 else '/tmp/cutpic')
