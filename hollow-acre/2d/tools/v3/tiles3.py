#!/usr/bin/env python3
"""tiles3.py: the town's paving as tiles that repeat without a seam (384 x 384): the footway's slabs, the square's setts, the tar.
The colours and the way a stone is laid are the town pictures' own (tools/art2x/reset/town.py, lay()).
And the store's four porch posts, cut out of its own pictures, so whoever stands on the boards is behind them.

  python3 tiles3.py <spr/v3>     writes tex_walk.png tex_setts.png tex_tar.png, store_posts*.png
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


if __name__ == '__main__':
    out = sys.argv[1]
    posts(out)
    for n, a in (('setts', lay(setts(74), SET, 75, .55, .30, .27, .56, .7)), ('walk', lay(flags(64), WLK, 65, .6, .5, .27)), ('tar', tar(66))):
        Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(os.path.join(out, 'tex_%s.png' % n), optimize=True)
