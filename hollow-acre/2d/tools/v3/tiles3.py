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
