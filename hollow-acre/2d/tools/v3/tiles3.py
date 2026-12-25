#!/usr/bin/env python3
"""tiles3.py: the town's paving as tiles that repeat without a seam (384 x 384): the footway's slabs, the square's setts, the tar.
The colours and the way a stone is laid are the town pictures' own (tools/art2x/reset/town.py, lay()).
And what stands at the front of a porch, cut out of the house's own pictures, so whoever is on the boards is behind it: the store's
four posts; Agnes's posts, rail, hanging lamp and the edge of the porch roof.

  python3 tiles3.py <spr/v3>     writes tex_walk.png tex_setts.png tex_tar.png, store_posts*.png, agnes_porch*.png
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
S = 384
rgb = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
WLK = [rgb(c) for c in ('#4d4849', '#676160', '#7d7671', '#8d867e', '#9d968b', '#b0a99b')]
TAR = [rgb(c) for c in ('#2f2d35', '#3d3b42', '#48464c', '#535054', '#625e60', '#777270')]
SET = [rgb(c) for c in ('#434147', '#565356', '#696462', '#76706a', '#847d74', '#958d81')]
MOSS = rgb('#6c7033')
mid = lambda a, b, q: a * (1 - q) + b * q


def field(n, seed):
    """a slow noise that meets itself at the edges, about -.5 to .5"""
    a = ndi.gaussian_filter(np.random.default_rng(seed).normal(0, 1, (S, S)), n / 2.6, mode='wrap')
    return a / (np.abs(a).max() + 1e-9) * .5


def cells(P, sx, sy, wob):
    """which point is nearest, round the edges too"""
    P = np.array(P)
    n = len(P)
    Q = np.concatenate([P + [i * S, j * S] for i in (-1, 0, 1) for j in (-1, 0, 1)]) * [sx, sy]
    y, x = np.mgrid[0:S, 0:S].astype(float)
    return cKDTree(Q).query(np.stack([x.ravel() * sx, ((y + wob) * sy).ravel()], 1))[1].reshape(S, S) % n


def setts(seed):
    r = np.random.default_rng(seed)
    R, C = 46, 29
    P = [(((q + .5 * (k % 2)) * S / C + r.normal(0, 1.5)) % S, (k * S / R + r.normal(0, .8)) % S) for k in range(R) for q in range(C)]
    return cells(P, 1, (S / C) / (S / R), 8.8 * field(60, seed + 2))


def flags(seed):
    r = np.random.default_rng(seed)
    y, x = np.mgrid[0:S, 0:S].astype(float)
    X, V = (x + 1.8 * field(14, seed)) % S, (y + 1.8 * field(14, seed + 1)) % S
    yb = np.linspace(0, S, 15)[1:] + np.append(r.uniform(-1.6, 1.6, 13), 0)
    row = np.minimum(np.searchsorted(yb, V), 13)
    k = np.zeros((S, S), int)
    for q in range(14):
        w = r.uniform(38, 60, 8)
        xb = np.cumsum(w / w.sum() * S)
        s = row == q
        k[s] = q * 20 + np.searchsorted(xb, (X[s] + r.uniform(0, 48)) % S)
    return k


def lay(k, R, seed, joint, chip, moss, own_=.44, broad=.5):
    """each stone a little its own, joints that come and go, light on some of the upper left edges, moss here and there"""
    r = np.random.default_rng(seed)
    n = k.max() + 1
    f = (field(70, seed + 5) * 2.4 + field(24, seed + 6) * .9) * broad
    t = (np.bincount(k.ravel(), f.ravel(), n) / np.maximum(1, np.bincount(k.ravel(), minlength=n)) + r.normal(0, own_, n))[k]
    a = np.zeros((S, S, 3))
    a[:] = R[3]
    a[t > .55] = mid(R[3], R[4], .55)
    a[t > 1.15] = R[4]
    a[t < -.55] = mid(R[3], R[2], .6)
    a[t < -1.2] = R[2]
    up, lf = k != np.roll(k, 1, 0), k != np.roll(k, 1, 1)
    j = up | lf
    hi = (np.roll(up, 1, 0) | np.roll(lf, 1, 1)) & ~j & (r.random(n)[k] < chip) & (t > -.4)
    a[hi] = np.where((t > .4)[hi][:, None], mid(R[4], R[5], .5), R[4])
    wear = field(26, seed + 7) + .5 * field(7, seed + 8)
    a[j] = mid(R[2], R[1], .35)
    a[j & (wear > .30 - joint * .4)] = R[1]
    a[j & (wear < -.25)] = mid(R[3], R[2], .75)
    a[j & (field(40, seed + 9) + .4 * field(5, seed + 10) > moss)] = mid(MOSS, R[2], .35)
    return a


def tar(seed):
    r = np.random.default_rng(seed)
    a = np.zeros((S, S, 3))
    t = field(100, seed) * 1.2 + ndi.uniform_filter1d(field(9, seed + 1), 41, axis=1, mode='wrap') * 1.2
    a[:] = TAR[3]
    a[t < -.3] = mid(TAR[3], TAR[2], .4)
    for q in range(170):
        x, y = r.integers(0, S - 3), r.integers(0, S)
        a[y, x:x + r.integers(1, 3)] = TAR[5] if q % 3 else TAR[1]
    for q in range(5):                                      # cracks, wandering
        x, y = r.uniform(0, S, 2)
        for _ in range(int(r.integers(24, 90))):
            a[int(y) % S, int(x) % S] = TAR[1]
            x, y = x + r.choice([1, 1, 0]), y + r.choice([-1, 0, 1, 1])
    return a


def posts(d):
    """each post from its dark outline on the left to the one on the right, row by row, from under the awning to the boards"""
    a = np.asarray(Image.open(os.path.join(d, 'store.png')).convert('RGBA')).astype(int)
    out = np.abs(a[..., :3] - (46, 26, 1)).sum(2) < 12
    green = (a[..., 1] > a[..., 0] + 12) & (a[..., 1] > a[..., 2] + 4)
    m = np.zeros(out.shape, bool)
    for c in (33, 107, 181, 255):
        for y in range(152, 229):
            if not green[y, c]:
                if m[y - 1, c] and out[y, c]:                # its foot
                    m[y, c - 4:c + 5] = out[y, c - 4:c + 5]
                continue
            for step in (-1, 1):
                x = c
                while abs(x - c) < 6 and green[y, x]:
                    m[y, x] = True
                    x += step
                if out[y, x]:
                    m[y, x] = True
    m = ndi.binary_closing(m, np.ones((5, 1)))
    for n in ('store', 'store_lit', 'store_moon', 'store_lit_moon'):
        b = np.asarray(Image.open(os.path.join(d, n + '.png')).convert('RGBA')).copy()
        b[~m] = 0
        Image.fromarray(b).save(os.path.join(d, n.replace('store', 'store_posts') + '.png'), optimize=True)


CREAM = [(246, 238, 212), (229, 216, 182), (203, 187, 155), (164, 147, 126)]


def porch(d):
    a = np.asarray(Image.open(os.path.join(d, 'agnes.png')).convert('RGBA')).astype(int)
    out = np.abs(a[..., :3] - (46, 26, 1)).sum(2) < 12
    cream = np.min([np.abs(a[..., :3] - c).sum(2) for c in CREAM], 0) < 12
    green = (a[..., 1] > a[..., 0] + 4) & (a[..., 1] > a[..., 2] + 10)
    m = np.zeros(out.shape, bool)
    m[152:158, 112:252] = True                               # the roof's edge
    for c in (115, 160, 239):                                # the posts, with the brackets at their heads
        for y in range(158, 230):
            for step in (-1, 1):
                x = c
                while abs(x - c) < 15 and cream[y, x]:
                    m[y, x] = True
                    x += step
                if out[y, x] and abs(x - c) < 16:
                    m[y, x] = True
    m[206:211, 166:236] = True                               # the rail
    m[223:227, 166:236] = True
    for k in range(10):
        m[211:223, 169 + 7 * k:173 + 7 * k] = True
    m[218:236, 226:252] |= green[218:236, 226:252] | out[218:236, 226:252]     # the bush at its end
    for y in range(157, 173):                                # the lamp on its hook: cap, glass, foot
        w = 0 if y == 157 else y - 158 if y < 162 else 4 if y in (162, 170) else 2 if y == 172 else 3
        m[y, 196 - w:198 + w] = True
    m &= a[..., 3] > 0
    for n in ('', '_lit', '_out'):
        for q in ('', '_moon'):
            b = np.asarray(Image.open(os.path.join(d, 'agnes' + n + q + '.png')).convert('RGBA')).copy()
            b[~m] = 0
            Image.fromarray(b).save(os.path.join(d, 'agnes_porch' + n + q + '.png'), optimize=True)


WOOD = np.array([[26, 17, 16], [44, 30, 26], [70, 50, 38], [99, 74, 53], [128, 99, 70], [156, 126, 90]], float)


def lpc(d, n):
    return np.asarray(Image.open(os.path.join(d, '..', 'lpc', 'obj', n + '.png')).convert('RGBA')).copy()


def outhouse(d):
    """Agnes's outhouse: the door end of the old lean-to, with a side wall of its own"""
    a = lpc(d, 'shed_b')
    ys, xs = np.where(a[..., 3] > 200)
    l = 59
    c = a[:, l - 1:xs.max() + 1].copy()
    c[:, 0:2][c[:, 0:2, 3] > 200] = [30, 22, 22, 255]
    ys, xs = np.where(c[..., 3] > 200)
    c = c[ys.min():ys.max() + 1]
    Image.fromarray(c).save(os.path.join(d, 'outhouse.png'), optimize=True)
    return c.shape


def platform(d):
    """the crop-watch platform: two bays of the old water tower's legs in weathered timber, a deck, a rail and a bench for two"""
    a = lpc(d, 'watertower')
    leg = a[382:468, 0:150].astype(float)                    # the two lowest bays, their feet and the ladder
    lum = leg[..., :3].mean(-1)
    out = np.zeros((150, 124, 4), np.uint8)
    ys, xs = np.where(leg[..., 3] > 200)
    x0 = (xs.min() + xs.max()) // 2 - 62
    L = leg[:, max(0, x0):max(0, x0) + 124]
    lum = L[..., :3].mean(-1)
    q = np.clip((lum - 16) / 40 * 4 + 1, 1, 5)
    rng = np.random.default_rng(7)
    grain = (rng.random((L.shape[0] // 3 + 1, L.shape[1])).repeat(3, 0)[:L.shape[0]] - .5) * .5
    col = WOOD[np.clip(np.round(q + grain), 0, 5).astype(int)]
    m = L[..., 3] > 200
    H = L.shape[0]
    top = 150 - H
    out[top:, :L.shape[1]][m] = np.c_[col[m], np.full(m.sum(), 255)].astype(np.uint8)

    def rect(x, y, w, h, i, edge=True):
        for yy in range(y, y + h):
            g = 0
            for xx in range(x, x + w):
                if rng.random() < .12:                       # the grain runs along the board
                    g = int(rng.integers(-1, 2)) if rng.random() < .5 else 0
                if 0 <= yy < 150 and 0 <= xx < 124:
                    e = edge and (xx in (x, x + w - 1) or yy in (y, y + h - 1))
                    out[yy, xx] = [*WOOD[0 if e else int(np.clip(i + g, 1, 5))].astype(int), 255]
    # the deck: its boards seen a little from above, and its front edge
    for k in range(4):
        rect(6, top - 16 + k * 4, 112, 5, 4 if k % 2 else 3)
    rect(4, top - 1, 116, 7, 2)
    # the bench, against the back rail
    rect(40, top - 26, 44, 5, 4)
    rect(43, top - 22, 3, 9, 2)
    rect(78, top - 22, 3, 9, 2)
    # the rail behind and at the sides
    for x in (6, 34, 87, 115):
        rect(x, top - 42, 4, 28, 3)
    rect(5, top - 43, 115, 4, 4)
    rect(5, top - 32, 34, 3, 3)
    rect(86, top - 32, 34, 3, 3)
    Image.fromarray(out).save(os.path.join(d, 'platform.png'), optimize=True)


def stripe(d):
    """a line of white paint across the road, by hand: thick here, dry there; and three rings of chalk on a rock"""
    rng = np.random.default_rng(11)
    o = np.zeros((116, 14, 4), np.uint8)
    e0 = np.cumsum(rng.integers(-1, 2, 60)).clip(-1, 1)
    e1 = np.cumsum(rng.integers(-1, 2, 60)).clip(-1, 1)
    for y in range(2, 114):
        for x in range(3 + e0[y // 2], 11 + e1[y // 2]):
            r = rng.random()
            if r < .05 + .1 * (np.sin(y * .21) > .75):
                continue
            c = (232, 228, 214) if r < .7 else (212, 206, 192) if r < .9 else (184, 180, 170)
            o[y, x] = [*c, 255]
    Image.fromarray(o).save(os.path.join(d, 'stripe.png'), optimize=True)
    for n in range(3):
        o = np.zeros((18, 18, 4), np.uint8)
        for k in range(150):
            t = k / 150 * 6.6 + n
            r = 6.2 + .7 * np.sin(t * 2 + n * 2) + (.5 if k > 140 else 0)
            y, x = int(round(8.5 + r * np.sin(t))), int(round(8.5 + r * np.cos(t)))
            if rng.random() < .82:
                o[y, x] = [226, 222, 208, 255]
        Image.fromarray(o).save(os.path.join(d, 'chalk_%s.png' % 'abc'[n]), optimize=True)


WOOL = [(29, 20, 23), (52, 37, 37), (77, 57, 50), (105, 80, 63), (133, 104, 78), (160, 131, 98)]


def coat(d):
    """Grandpa's good wool coat, clean, buttoned to the neck: on the last fence post, and on a peg"""
    def draw(w, h, cx, top, hem, sh, wd, lo, cuff, post):
        o = np.zeros((h, w, 4), np.uint8)
        n = lambda x, y, i: o.__setitem__((y, x), (*WOOL[max(0, min(5, int(round(i))))], 255)) if 0 <= x < w and 0 <= y < h else None
        if post:                                             # the post first: silver oak, split at the top
            for y in range(2, h - 3):
                for x in range(cx - 3, cx + 4):
                    i = 5 - abs(x - cx + 1.4) * .9 - (1.4 if (x * 7 + y // 5) % 11 == 0 else 0) - (1 if y < 4 and x == cx + 1 else 0)
                    c = [(38, 30, 32), (66, 54, 50), (94, 79, 70), (124, 107, 92), (152, 135, 114), (178, 162, 138)][max(1, min(5, int(round(i))))]
                    o[y, x] = (*((38, 30, 32) if x in (cx - 3, cx + 3) or y == 2 else c), 255)
        W = {}
        for y in range(top, hem + 1):
            t = (y - top) / (hem - top)
            W[y] = sh * min(1, .55 + (y - top) * .16) if y < top + 3 else sh - (sh - wd) * min(1, (y - top - 3) / 11) if t < .42 else wd + (lo - wd) * (t - .42) / .58
        for side in (-1, 1):                                 # the sleeves, hanging empty and flat
            for y in range(top + 1, cuff + 1):
                k = (y - top - 1) / (cuff - top - 1)
                a0 = sh - 1.5 + k * 1.2
                b0 = a0 + (2.6 if y < top + 3 else 4.2)
                for x in range(int(round(cx + side * a0)) if side > 0 else int(round(cx - b0)), (int(round(cx + b0)) if side > 0 else int(round(cx - a0))) + 1):
                    e = x in (int(round(cx + side * b0)),) or y == cuff or y == top + 1
                    n(x, y, 0 if e else (3.6 if side < 0 else 1.8) - (1.2 if y == cuff - 3 else 0) + (.8 if side < 0 and x == int(round(cx - b0)) + 1 else 0))
        for y in range(top, hem + 1):
            b = W[y]
            x0, x1 = int(round(cx - b)), int(round(cx + b))
            for x in range(x0, x1 + 1):
                u = (x - cx) / b
                i = 3.4 - u * 1.5
                if y > top + (hem - top) * .5:               # the skirt's folds
                    i += .9 * np.sin(u * 7.5 + .6) - .2
                if x in (x0, x1) or y == hem or (y == top and post == 0):
                    i = 0
                elif x == cx + 2 and y > top + 2:            # where it closes
                    i = .6
                elif x == cx + 1 and y > top + 2:
                    i += .7
                n(x, y, i)
        for k in range(5):                                   # five horn buttons, every one of them done up
            y = top + 5 + round(k * (hem - top - 14) / 4.2)
            o[y, cx] = (214, 186, 132, 255)
            o[y + 1, cx] = (*WOOL[1], 255)
        for y, a0 in ((top - 2, 3), (top - 1, 4), (top, 4), (top + 1, 4), (top + 2, 3)):       # the collar, turned up and shut
            for x in range(cx - a0, cx + a0 + 1):
                n(x, y, 0 if abs(x - cx) == a0 or y == top - 2 else 4.2 - (x - cx) * .5 if x != cx + 1 else .5)
        for sx in (-1, 1):                                   # two flapped pockets
            y = top + round((hem - top) * .6)
            for x in range(cx + (3 if sx > 0 else -7), cx + (8 if sx > 0 else -2)):
                if abs(x - cx) < W[y] - 1:
                    n(x, y, .8)
                    n(x, y - 1, 4 if sx < 0 else 2.6)
        return o
    p = draw(34, 54, 16, 9, 41, 8.2, 7, 9.6, 33, 1)
    for y in (51, 52):                                       # grass at its foot, nothing else
        for x in (10, 12, 13, 15, 18, 20, 21, 23):
            if (x + y) % 3:
                p[y - (x % 2), x] = (86, 98, 44, 255)
    Image.fromarray(p).save(os.path.join(d, 'coat_post.png'), optimize=True)
    k = draw(20, 30, 9, 5, 28, 5.2, 5, 6.8, 22, 0)
    for y, x in ((1, 9), (1, 10), (2, 8), (2, 11)):          # the loop it hangs by
        k[y, x] = (*WOOL[1], 255)
    Image.fromarray(k).save(os.path.join(d, 'coat_hook.png'), optimize=True)


def leaf(d):
    """one corn leaf, laid on the grass"""
    o = np.zeros((9, 26, 4), np.uint8)
    for x in range(1, 25):
        t = (x - 1) / 23
        y = 5.6 - 3.4 * np.sin(t * 2.3 + .35) + t * 2.4
        b = 1.9 * np.sin(np.pi * min(1, t * .92 + .06)) ** .7 + .2
        for yy in range(9):
            v = yy - y
            if abs(v) <= b + .35:
                c = (40, 58, 30) if abs(v) > b - .4 else (168, 178, 92) if abs(v) < .5 else (112, 142, 62) if v < 0 else (82, 112, 50)
                o[yy, x] = (*c, 255)
        if 0 <= int(y + b + 1) < 9:
            o[int(y + b + 1), x] = (20, 26, 14, 90) if o[int(y + b + 1), x][3] == 0 else o[int(y + b + 1), x]
    Image.fromarray(o).save(os.path.join(d, 'cornleaf.png'), optimize=True)


def clock(d):
    """the town hall's clock, stopped at two: it stands where the little round window was"""
    o = np.zeros((25, 25, 4), np.uint8)
    for y in range(25):
        for x in range(25):
            r = np.hypot(x - 12, y - 12)
            if r <= 11.7:
                l = (x - 12) * .7 + (y - 12)
                o[y, x] = (*((36, 28, 34) if r > 10.8 else ((196, 176, 138) if l < 0 else (140, 118, 92)) if r > 9.2 else (74, 58, 52) if r > 8.4 else (226, 216, 190) if l < 3 else (206, 194, 168)), 255)
    for k in range(12):
        a = k / 12 * 2 * np.pi
        y, x = int(round(12 - 7 * np.cos(a))), int(round(12 + 7 * np.sin(a)))
        o[y, x] = (84, 66, 60, 255)
    for y in range(6, 13):
        o[y, 12] = (32, 24, 32, 255)                         # the long hand at twelve
    for x, y in ((13, 11), (14, 11), (15, 10), (16, 10)):    # the short one at two
        o[y, x] = (32, 24, 32, 255)
        o[y + 1, x] = (90, 74, 66, 255) if (x, y + 1) != (13, 12) else (32, 24, 32, 255)
    o[12, 12] = (150, 60, 48, 255)
    Image.fromarray(o).save(os.path.join(d, 'clock.png'), optimize=True)


F35 = {'L': 'x..x..x..x..xxx', 'O': 'xxxx.xx.xx.xxxx', 'W': 'x.xx.xx.xxxxx.x', 'E': 'xxxx..xx.x..xxx', 'R': 'xx.x.xxx.x.xx.x', 'M': 'x.xxxxxxxx.xx.x', 'A': '.x.x.xxxxx.xx.x', 'D': 'xx.x.xx.xx.xxx.',
       'I': 'xxx.x..x..x.xxx', 'V': 'x.xx.xx.xx.x.x.', 'S': '.xxx...x...xxx.', 'B': 'xx.x.xxx.x.xxx.', 'C': '.xxx..x..x...xx', 'K': 'x.xx.xxx.x.xx.x', ' ': '.' * 15}


def word(o, t, x, y, c):
    for ch in t:
        for i, q in enumerate(F35[ch]):
            if q == 'x':
                o[y + i // 3, x + i % 3] = (*c, 255)
        x += 4


def wet(c, y, seed, depth=5):
    """cut a thing off at the waterline: its last rows go dark and green, and a broken line of light lies round its foot"""
    rng = np.random.default_rng(seed)
    c = c[:y].copy()
    h, w = c.shape[:2]
    for k in range(depth):
        r = h - 1 - k
        m = c[r, :, 3] > 200
        q = .5 + .1 * k
        c[r, m, :3] = (c[r, m, :3] * q + np.array([22, 40, 34]) * (1 - q)).astype(np.uint8)
    out = np.zeros((h + 4, w + 8, 4), np.uint8)
    out[:h, 4:4 + w] = c
    xs = np.where(c[h - 1, :, 3] > 200)[0]
    if len(xs):
        a, b = xs.min() + 1, xs.max() + 7
        x = a
        while x < b:
            n = int(rng.integers(3, 9))
            out[h + int(rng.integers(0, 2)), x:min(b, x + n)] = (120, 158, 176, 190)
            x += n + int(rng.integers(2, 7))
        for x in range(a + 3, b - 3, 7):
            out[h + 2, x:x + int(rng.integers(2, 5))] = (70, 104, 130, 150)
    return out


def drowned(d):
    """Lower Marrow: what stands out of Black Lake once two feet of it are let go, and the spire that always did; the sign, the weathercock; the sluice's wheel; the dam with this story's words; Nan's rail"""
    save = lambda o, n: (Image.fromarray(o).save(os.path.join(d, n + '.png'), optimize=True), print(n, o.shape[1], o.shape[0]))
    st = lpc(d, 'rg_steeple')
    st[:30][(st[:30, :, 0] > 150) & (st[:30, :, 2] < 120) & (st[:30, :, 3] > 0)] = 0            # no cross: a ball, polished on one side
    ys, xs = np.where(st[..., 3] > 200)
    tx, ty = int(round(xs[ys == ys.min()].mean())), ys.min()
    for y in range(-5, 5):
        for x in range(-4, 5):
            r = np.hypot(x, y)
            if r < 4.4:
                st[ty - 3 + y, tx + x] = (*((38, 28, 30) if r > 3.5 else (244, 222, 150) if x < -1 and y < 1 else (196, 152, 74) if x < 1 else (126, 92, 52)), 255)
    top = ty - 9
    save(wet(st[top:], ty + 58 - top, 1), 'spire_high')
    save(wet(st[top:], ty + 84 - top, 2), 'spire_low')
    rf = lpc(d, 'rg_roofpeak')
    R = rf.astype(float)
    red = (R[..., 0] > R[..., 2] * 1.35) & (R[..., 3] > 0)
    red = red & (np.arange(rf.shape[1])[None] > 60)
    bare = rf.copy()
    bare[red | ((np.arange(rf.shape[1])[None] > 68) & (np.arange(rf.shape[1])[None] < 86) & (np.arange(rf.shape[0])[:, None] < 22))] = 0
    ys, xs = np.where(bare[..., 3] > 200)
    seen, todo = np.zeros(bare.shape[:2], bool), [(int(np.median(ys)), int(np.median(xs)))]           # only the roof itself: no crumbs of the chimney
    while todo:
        y, x = todo.pop()
        if 0 <= y < seen.shape[0] and 0 <= x < seen.shape[1] and not seen[y, x] and bare[y, x, 3] > 0:
            seen[y, x] = True
            todo += [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]
    for x in range(66, 92):                                                                          # (and nothing standing over its slope)
        c = np.where(seen[:, x])[0]
        t = int(round(np.interp(x, (54, 108), (np.where(seen[:, 54])[0].min(), np.where(seen[:, 108])[0].min())))) if len(c) else 0
        seen[:max(0, t - 1), x] = False
    bare[~seen] = 0
    y1 = int(np.percentile(ys, 86))

    def tint(c, m, lo=0):
        q = c.astype(float)
        q[..., :3] = np.clip(q[..., :3] * np.array(m) + lo, 0, 255)
        return q.astype(np.uint8)
    hole = bare.copy()                                                                             # the church's ridge: a hole in its slates as big as a door
    for y in range(18, 34):
        for x in range(40, 56):
            if abs(x - 48) + abs(y - 26) * .7 < 9 + ((x * 7 + y * 5) % 3) and hole[y, x, 3] > 200:
                e = abs(x - 48) + abs(y - 26) * .7 > 7
                hole[y, x] = (58, 48, 46, 255) if e else (12, 14, 22, 255)
    save(wet(hole, y1, 3), 'roof_church')
    save(wet(tint(rf, [1.28, .98, .8])[:, 8:], y1 - 3, 4), 'roof_mill')
    save(wet(tint(bare, [1.5, .92, .74])[:, ::-1][:, 14:104], y1 - 5, 5), 'roof_baker')
    save(wet(tint(bare, [.98, 1.06, .92]), y1 + 1, 6), 'roof_inn')
    ch = lpc(d, 'rg_chimney')
    ys, xs = np.where(ch[..., 3] > 200)
    save(wet(ch[ys.min():], 46, 7), 'stack_a')
    save(wet(tint(ch[ys.min():, ::-1], [.92, .96, 1.04]), 33, 8), 'stack_b')
    # the lych-gate: a little roof of its own on two posts
    g = np.zeros((40, 56, 4), np.uint8)
    for x in (10, 11, 12, 13, 42, 43, 44, 45):
        g[18:40, x] = (*(int(v) for v in WOOD[1 if x in (10, 13, 42, 45) else 3]), 255)
    for y in range(20):
        a, b = 27 - int(y * 1.3), 28 + int(y * 1.3)
        a, b = max(1, a), min(54, b)
        for x in range(a, b + 1):
            e = x in (a, b) or y in (0, 19)
            v = .8 + .22 * ((x // 5 + y // 4) % 2) + (.1 if x < 28 else -.12) - (.18 if y % 4 == 3 else 0)
            g[y, x] = (24, 20, 28, 255) if e else (int(94 * v), int(100 * v), int(112 * v), 255)
    save(wet(g, 34, 9), 'roof_gate')
    # LOWER MARROW · DRIVE SLOW, straight up out of the lake, with weed on it
    o = np.zeros((58, 62, 4), np.uint8)
    for x in (28, 29, 30, 31):
        o[22:54, x] = (*(int(v) for v in WOOD[0 if x in (28, 31) else 3]), 255)
    o[2:26, 3:59] = (28, 22, 26, 255)
    o[3:25, 4:58] = (214, 208, 188, 255)
    o[23:25, 4:58] = (168, 158, 138, 255)
    o[4, 5:57] = (236, 230, 212, 255)
    word(o, 'LOWER MARROW', 7, 7, (38, 30, 34))
    word(o, 'DRIVE SLOW', 11, 15, (38, 30, 34))
    rng = np.random.default_rng(10)
    for x in list(range(5, 24, 2)) + [40, 47, 48, 52, 55]:
        n = int(rng.integers(2, 11))
        o[24:24 + n, x] = (52, 84, 52, 255) if x % 4 else (74, 108, 62, 255)
    for x, y in ((6, 20), (7, 21), (8, 21), (9, 22), (12, 22), (52, 21), (53, 22), (50, 22), (56, 19), (56, 20), (56, 21)):
        o[y, x] = (88, 118, 70, 255)
    save(wet(o, 52, 11), 'sign_lower')
    # a weathercock, on what was a barn
    w = np.zeros((46, 34, 4), np.uint8)
    w[14:46, 16:18] = (44, 38, 44, 255)
    w[14:46, 16] = (92, 84, 88, 255)
    w[24, 6:28] = (44, 38, 44, 255)
    for x in (6, 27):
        w[22:27, x] = (44, 38, 44, 255)
    cock = ['..........xx....', 'x........xxxx...', 'xx......xxxxxx..', 'xxx....xxxx.....', 'xxxx..xxxxx.....', '.xxxxxxxxxx.....', '..xxxxxxxxx.....', '...xxxxxxx......', '.....xxxx.......', '......xx........', '......xx........']
    for j, r in enumerate(cock):
        for i, q in enumerate(r):
            if q == 'x':
                w[4 + j, 9 + i] = (150, 104, 58, 255) if j < 3 or (i + j) % 5 == 0 else (104, 70, 46, 255)
    save(wet(w, 42, 12), 'weathercock')
    # the sluice's wheel on its post, and the same wheel turned
    for n, t0 in (('a', 0.), ('b', .39)):
        o = np.zeros((44, 34, 4), np.uint8)
        o[18:42, 14:20] = (30, 26, 32, 255)
        o[18:41, 15:19] = (92, 88, 92, 255)
        o[18:41, 15] = (128, 122, 122, 255)
        o[38:42, 11:23] = (30, 26, 32, 255)
        o[39:41, 12:22] = (104, 98, 100, 255)
        for y in range(0, 32):
            for x in range(1, 33):
                r, a = np.hypot(x - 16.5, y - 15.5), np.arctan2(y - 15.5, x - 16.5) - t0
                sp = abs((a / (np.pi / 3) + .5) % 1 - .5) * np.pi / 3 * r < 1.25
                if 11.2 <= r <= 15.2 or r < 3.4 or (r < 12 and sp):
                    e = r > 14.4 or 11.2 <= r < 12 and not sp or 2.8 < r < 3.4 and not sp
                    l = (x + y) < 30
                    o[y, x] = (30, 24, 28, 255) if e else ((176, 74, 54, 255) if l else (124, 48, 42, 255))
        save(o, 'sluice_' + n)
    # ten small stones in a row, one hand's work, each worn its own way
    for n in range(10):
        rng = np.random.default_rng(40 + n)
        o = np.zeros((26, 20, 4), np.uint8)
        hh, lean = 18 + int(rng.integers(0, 4)), (-1, 0, 0, 1)[int(rng.integers(0, 4))]
        for y in range(hh):
            hw = 6 if y > 2 else (3, 5, 6)[y]
            sh = lean * (hh - y) // 9
            for x in range(-hw - 1, hw + 2):
                X, Y = 10 + x + sh, 24 - hh + y
                e = abs(x) > hw or y == 0
                v = 1.12 if x < -hw + 2 or y < 2 else .78 if x > hw - 2 else 1 - .02 * y
                v += (rng.random() - .5) * .08
                o[Y, X] = (26, 24, 30, 255) if e else tuple(int(np.clip(c * v, 0, 255)) for c in (122, 122, 120)) + (255,)
        for y in range(3):                                                                         # a name, too worn to read from here
            for x in range(-3, 4 - (y * n) % 3):
                if (x * 5 + y * 3 + n) % 4:
                    o[24 - hh + 5 + y * 3, 10 + x + lean * (hh - 5 - y * 3) // 9, :3] = (84, 82, 84)
        for _ in range(9 + n % 4):
            x, y = int(rng.integers(4, 17)), int(rng.integers(24 - hh // 2, 24))
            if o[y, x, 3] > 0 and o[y, x, 0] > 60:
                o[y, x, :3] = (74, 92, 58) if rng.random() < .6 else (100, 112, 72)
        o[23, 2:18][o[23, 2:18, 3] == 0] = (40, 48, 30, 150)
        for x in range(2, 18, 1):
            if rng.random() < .6:
                t = int(rng.integers(1, 5))
                o[25 - t:25, x] = (74, 86, 44, 255) if x % 3 else (112, 112, 56, 255)
        save(o, 'old_%d' % (n + 1))
    # Nan's rail by the boathouse door: a place for forty floats, thirty-nine hung on it, one bare nail
    o = np.zeros((44, 86, 4), np.uint8)
    for x in (2, 3, 4, 81, 82, 83):
        o[2:44, x] = (*(int(v) for v in WOOD[0 if x in (2, 4, 81, 83) else 3]), 255)
    rng = np.random.default_rng(13)
    k = 0
    for r in range(4):
        y = 3 + r * 9
        o[y:y + 3, 1:85] = (*(int(v) for v in WOOD[0]), 255)
        o[y:y + 2, 2:84] = (*(int(v) for v in WOOD[4]), 255)
        o[y + 1, 2:84] = (*(int(v) for v in WOOD[3]), 255)
        for i in range(10):
            x = 6 + i * 7 + int(i > 4) * 2
            o[y, x + 2] = (176, 170, 168, 255)
            k += 1
            if k == 27:
                o[y + 1, x + 2] = (206, 200, 196, 255)
                continue
            c = [(186, 70, 52), (212, 190, 150), (196, 152, 98), (170, 58, 46), (222, 206, 172)][int(rng.integers(0, 5))]
            for v in range(5):
                for u in range(5):
                    if (u in (0, 4)) and (v in (0, 4)):
                        continue
                    q = 1.1 if u + v < 3 else .72 if u + v > 5 else .95
                    o[y + 2 + v, x + u] = (*(int(min(255, z * q)) for z in c), 255)
            if k % 3:
                o[y + 4, x + 1:x + 4] = (232, 222, 200, 255) if c[0] < 200 and c[1] < 90 else (176, 66, 50, 255)
    save(o, 'float_rail')
    # the dam: its plate has this story's name, and the other story's years are off the wall
    a = lpc(d, 'rg_dam')
    for y in (75, 91, 107, 123, 139):
        a[y - 5:y + 4, 396:450] = a[y + 4:y + 13, 396:450].copy()
    a[52:69, 119:213] = (30, 22, 26, 255)
    a[53:68, 120:212] = (176, 124, 62, 255)
    a[53, 120:212] = (222, 178, 104, 255)
    a[66:68, 120:212] = (132, 88, 46, 255)
    word(a, 'BLACK LAKE RESERVOIR', 126, 58, (44, 28, 26))
    save(a, 'dam')


if __name__ == '__main__':
    out = sys.argv[1]
    posts(out)
    porch(out)
    print(outhouse(out))
    platform(out)
    stripe(out)
    for n, a in (('setts', lay(setts(74), SET, 75, .55, .30, .27, .56, .7)), ('walk', lay(flags(64), WLK, 65, .6, .5, .27)), ('tar', tar(66))):
        Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(os.path.join(out, 'tex_%s.png' % n), optimize=True)
    coat(out)
    leaf(out)
    clock(out)
    drowned(out)
