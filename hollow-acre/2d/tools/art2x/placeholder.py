#!/usr/bin/env python3
"""PLACEHOLDER ONLY: makes spr/hd/pl_base.png, a stand-in 2x sheet of the player's body layer (pl_base) for the idle rows (8-11),
so the 2x path can be seen and tested before the real 2x art exists. It is the 1x art doubled, with Scale2x on the silhouette's edge
(which rounds its stair steps) plus one detail only 2x can hold: a half-pixel rim light along the top-left edges of the skin, in the layer's own lighter skin
tone (light comes from the top left). Every colour is one the 1x layer already uses, so the character maker still recolours it.
Replace it with drawn art (same name, same size), then run hd_index.py.  Usage: python3 placeholder.py"""
import json, os
import numpy as np
from PIL import Image

D2 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(D2, 'spr', 'lpc', 'pl', 'pl_base.png')
OUT = os.path.join(D2, 'spr', 'hd', 'pl_base.png')
ROWS = (8, 9, 10, 11)                 # idle N, W, S, E
FH = 64


def scale2x(a):
    """EPX/Scale2x on an RGBA array (colours compared exactly)."""
    h, w = a.shape[:2]
    k = (a[..., 0].astype(np.int64) << 24) | (a[..., 1].astype(np.int64) << 16) | (a[..., 2].astype(np.int64) << 8) | a[..., 3]
    p = np.pad(k, 1, mode='edge')
    P = p[1:-1, 1:-1]
    A, B, C, Dn = p[:-2, 1:-1], p[1:-1, 2:], p[1:-1, :-2], p[2:, 1:-1]  # up, right, left, down
    e0 = np.where((C == A) & (C != Dn) & (A != B), A, P)
    e1 = np.where((A == B) & (A != C) & (B != Dn), B, P)
    e2 = np.where((Dn == C) & (Dn != B) & (C != A), C, P)
    e3 = np.where((B == Dn) & (B != A) & (Dn != C), Dn, P)
    # only on the silhouette's edge (a pixel next to empty space): inside, small features like the mouth stay as they are
    t = (a[..., 3] == 0)
    tp = np.pad(t, 1, constant_values=True)
    near = t | tp[:-2, 1:-1] | tp[2:, 1:-1] | tp[1:-1, :-2] | tp[1:-1, 2:]
    e0, e1, e2, e3 = (np.where(near, e, P) for e in (e0, e1, e2, e3))
    o = np.zeros((h * 2, w * 2), np.int64)
    o[0::2, 0::2], o[0::2, 1::2], o[1::2, 0::2], o[1::2, 1::2] = e0, e1, e2, e3
    return np.stack([(o >> 24) & 255, (o >> 16) & 255, (o >> 8) & 255, o & 255], -1).astype(np.uint8)


def main():
    a = np.array(Image.open(SRC).convert('RGBA'))
    out = np.zeros((a.shape[0] * 2, a.shape[1] * 2, 4), np.uint8)
    for r in ROWS:
        out[r * FH * 2:(r + 1) * FH * 2] = scale2x(a[r * FH:(r + 1) * FH])
    # the skin tones the layer uses, darkest to lightest (warm, light colours), and the next lighter one for each
    cols = {tuple(int(v) for v in c) for c in out[out[..., 3] == 255][:, :3]}
    skin = sorted([c for c in cols if c[0] > 150 and c[0] > c[1] > c[2]], key=lambda c: sum(c))
    up = {skin[i]: skin[i + 1] for i in range(len(skin) - 1)}
    rgb = out[..., :3]
    edge = (out[..., 3] == 0) | (rgb.astype(int).sum(-1) < 120)          # outside, or the dark outline
    nb = np.zeros_like(edge)
    nb[1:, :] |= edge[:-1, :]
    nb[:, 1:] |= edge[:, :-1]
    ys, xs = np.nonzero(nb & ~edge)
    n = 0
    for y, x in zip(ys, xs):
        c = tuple(int(v) for v in rgb[y, x])
        if c in up and (y // (FH * 2)) in ROWS:
            rgb[y, x] = up[c]
            n += 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    Image.fromarray(out).save(OUT, optimize=True)
    side = OUT[:-4] + '.json'
    json.dump({'placeholder': True, 'note': 'PLACEHOLDER made by tools/art2x/placeholder.py (Scale2x and a rim light): replace '
               'with drawn 2x art'}, open(side, 'w'), indent=1)
    open(side, 'a').write('\n')
    print('wrote', OUT, out.shape[1], 'x', out.shape[0], 'rows', ROWS, 'rim pixels', n)


if __name__ == '__main__':
    main()
