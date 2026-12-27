"""tool_icons.py [write]: the five tools' icons (hotbar, bag, chest, shop, forge), 32 x 32 each, side by side in spr/sh/icons.png in ORDER: the
models of toolmodel.py themselves, so what lies in the slot is what he holds (OWNER_QUEUE 150, 151). A small tool is taken larger, never
stretched: the model's own measures times `k`, drawn by the same camera. src/sh1.js shIcon colours them by the tool's grade, the rod by its level.
Without `write`: checks that the file is what this draws."""
import copy
import os
import sys

import numpy as np

import core as C
import toolmodel as TM
import tools_f as TF

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'spr', 'sh', 'icons.png')
ORDER = ('hoe', 'can', 'axe', 'pick', 'rod')
# facing, the handle's way up, the plane's way off, turned round the handle; how much larger, and the handle's own length where all of it would not fit
POSE = {'hoe': ('E', 58, 0, -55, 1.2, 36), 'can': ('E', 0, -20, 0, 1.42, None), 'axe': ('E', 50, 0, 0, 1.14, None),
        'pick': ('E', 48, 0, 0, 1.2, None), 'rod': ('E', 48, 0, 0, 1, None)}
PAL = dict(TF.PAL, x='#c8402c')      # (x: the float's red)
FLOAT = ('ooo', 'oxo', 'oxo', 'oeo', 'ooo')


def larger(M, k):
    f = lambda v: tuple(f(q) for q in v) if isinstance(v, tuple) else v * k
    return {a: copy.copy(v) if a == 'bend' else f(v) for a, v in M.items()}


def draw(t):
    f, el, az, roll, k, L = POSE[t]; was = TM.MODEL[t]; TM.MODEL[t] = M = larger(was, k)
    if L:
        M['handle'] = L
    try:
        px = dict((TM.can(f, (0, 0), el, az) if t == 'can' else TM.draw(t, f, (0., 0.), el, az, M['handle'] / 2, 0, roll))['px'])
    finally:
        TM.MODEL[t] = was
    if t == 'rod':       # (its line hangs from the tip, a float on it)
        x = max(p[0] for p in px); y = min(p[1] for p in px if p[0] == x)
        px.update({(x, y + j): 'i' for j in range(1, 15)}); px.update({(x - 1 + i, y + 14 + j): c for j, r in enumerate(FLOAT) for i, c in enumerate(r)})
    x0, x1, y0, y1 = (g(p[i] for p in px) for i in (0, 1) for g in (min, max))
    assert x1 - x0 < 32 and y1 - y0 < 32, '%s: %d x %d' % (t, x1 - x0 + 1, y1 - y0 + 1)
    ox, oy = (31 - x1 + x0) // 2 - x0, (31 - y1 + y0) // 2 - y0
    G = [['.'] * 32 for _ in range(32)]
    for (x, y), c in px.items():
        G[y + oy][x + ox] = c
    return C.render(np.array(G), PAL)


if __name__ == '__main__':
    from PIL import Image
    a = np.concatenate([draw(t) for t in ORDER], axis=1).astype('uint8')
    if sys.argv[1:] == ['write']:
        Image.fromarray(a, 'RGBA').save(OUT, optimize=True); print('wrote', a.shape)
    else:
        n = int((np.array(Image.open(OUT).convert('RGBA')) != a).any(axis=2).sum()); print('icons.png: %d px off' % n); sys.exit(n > 0)
