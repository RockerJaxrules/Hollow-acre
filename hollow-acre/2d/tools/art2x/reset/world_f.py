"""world_f.py: what still stood in the valley under an old picture, drawn new (decisions 215, 217): the burnt trees of Old Marrow and the rim, the crack in the road
that is there twice, the finger post at the halt.

1 art px = 1 game px, 32 px a pace, light from the upper left. A burnt tree is a dead one from plants_f.py's own maker, its table typed here, its bark charcoal.
    python3 world_f.py <out dir>      every piece as a png with its moon, and world.json: size, foot, what touches the ground
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import plants_f as P
import yard_f as Y
from yard2_f import moon
from touch import touch

Cv, OUT, poly, edge, grid = Y.Cv, Y.OUT, Y.poly, Y.edge, P.grid if hasattr(P, 'grid') else None
CHAR = ['#17131b', '#29242b', '#3d373e', '#59535a', '#8f8a8f']                              # charcoal, its plates lit, ash along the light side
SCORCH = ['#2e1f20', '#4a2f28', '#6a4532', '#89603f', '#a67d55']                            # wood the fire got into and left
EMBER = ['#5c1d1a', '#a83c22', '#e2792f']                                                    # one seam in one of them is still warm: "The bricks are black, and still warm on one side"
TABLE = {
    # a: stood in the middle of it. Everything thinner than an arm is gone; five stubs, the top a spike
    'burnt_a': dict(size=(104, 146), bole=[(0, 8, 9.6), (1, 24, 7.8), (-1, 50, 7.0), (2, 78, 5.4), (0, 102, 3.4), (3, 122, 1.2)],
                    limbs=[[(0, 62, 4.4), (-14, 78, 3.4), (-20, 96, 2.0)], [(1, 76, 3.8), (15, 88, 2.8), (19, 103, 1.9), (28, 112, .8)], [(0, 46, 3.4), (13, 55, 2.6), (18, 55, 2.2)], [(1, 98, 2.2), (-9, 108, 1.4), (-11, 119, .7)]],
                    snap=[0, 2], hollow=(-30, 300, 1, 1), scar=(4, 92, 30), roots=[(-19, 0, 4.4), (18, 1, 4.2), (4, 6, 3.6)], twig=(7, 1), ember=(3, 20, 26)),
    # b: broke off in the heat, one arm left that turns up like a hand
    'burnt_b': dict(size=(108, 112), bole=[(0, 8, 10.8), (-2, 20, 9.2), (1, 44, 8.2), (-2, 66, 7.4)],
                    limbs=[[(2, 40, 5.0), (16, 54, 4.2), (30, 58, 3.2), (34, 74, 2.2), (31, 86, 1.2)], [(-3, 50, 3.6), (-17, 60, 2.8), (-22, 60, 2.4)], [(32, 62, 2.0), (42, 68, 1.3), (44, 78, .7)]],
                    snap=[1], top=True, hollow=(-30, 300, 1, 1), scar=(-5, 60, 14), roots=[(-22, 0, 4.8), (20, 0, 4.6), (-5, 7, 4.0)], twig=(6, 1), ember=None),
    # c: thin and leaning, two poles from one root
    'burnt_c': dict(size=(96, 134), bole=[(0, 8, 7.6), (4, 22, 5.8), (9, 48, 4.8), (11, 78, 3.6), (17, 104, 1.6)],
                    limbs=[[(0, 16, 5.0), (-9, 38, 4.0), (-12, 62, 3.0), (-20, 82, 1.9), (-19, 97, .8)], [(10, 62, 2.6), (22, 74, 1.9), (25, 88, .9)], [(-12, 58, 2.2), (-23, 62, 1.7), (-27, 61, 1.5)]],
                    snap=[2], hollow=(-30, 300, 1, 1), scar=(9, 70, 22), roots=[(-15, 0, 3.6), (16, 1, 3.6)], twig=(7, 1), ember=None)}


def charred(img, seed, fy, ember):
    """the bark gone to charcoal: it cracks in plates like a crocodile's back, longer than wide, each with its light upper left corner; ash lies on what looks up"""
    a = img; rng = np.random.default_rng(seed); h, w = a.shape[:2]; m = a[..., 3] > 0
    lum = a[..., :3].astype(float) @ np.array([.299, .587, .114]); ys, xs = np.nonzero(m)
    tone = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in CHAR])
    near = lambda y, x: int(np.argmin(np.abs(tone - a[y, x, :3].astype(int)).sum(1)))
    wide = np.zeros((h, w), int)
    for y in range(h):                                                                        # how wide the wood is here: cracks only where there is room for a plate
        r = np.nonzero(m[y])[0]
        if len(r):
            for s in np.split(r, np.nonzero(np.diff(r) > 1)[0] + 1):
                wide[y, s] = len(s)
    for y in range(6, min(h - 2, fy - 1)):
        for x in range(2, w - 2):
            if not m[y, x] or wide[y, x] < 9 or not (m[y - 2:y + 3, x].all() and m[y, x - 2:x + 3].all()):
                continue
            col = (x + (y // 11) * 3) % 6; row = (y + (x // 6) * 5) % 9
            if row == 0 and col not in (0,) and (x * 7 + y // 9) % 5:
                a[y, x, :3] = tone[0]
            elif row == 1 and col in (1, 2) and near(y, x) >= 1:
                a[y, x, :3] = tone[min(4, near(y, x) + 1)]
            elif col == 0 and (y // 9 + x) % 4 and near(y, x) <= 3:
                a[y, x, :3] = tone[0]
    if ember:
        ex, up, ln = ember; x = w // 2 + ex
        for j in range(ln):
            y = fy - up - j; x += (0, 0, 1, 0, 0, -1, 0, 0, 0, 1, 0, -1)[j % 12]
            if m[y, x] and j % 7 != 5:
                a[y, x, :3] = [int(EMBER[1 if 3 < j < ln - 5 and j % 3 else 0][i:i + 2], 16) for i in (1, 3, 5)]
                if j in (ln // 2, ln // 2 + 1):
                    a[y, x, :3] = [int(EMBER[2][i:i + 2], 16) for i in (1, 3, 5)]
    return a


def burnt(name):
    """-> its picture, its moon and its foot, by plants_f.py's maker of dead trees"""
    d = TABLE[name]; keep = (P.DEAD, P.WOOD, P.DEADS.get('a')); P.DEAD, P.WOOD = CHAR, SCORCH; P.RAMP['burnt'] = P.RAMP['deadoak']; s = {'a': 1, 'b': 2, 'c': 3}[name[-1]]; key = 'abc'[s - 1]; was = P.DEADS[key]; P.DEADS[key] = d
    try:
        q = P.deadoak('burnt', s)
    finally:
        P.DEAD, P.WOOD = keep[:2]; P.DEADS[key] = was
    fy = d['size'][1] - 16; q['img'] = charred(q['img'].copy(), 900 + s, fy, d['ember']); return q


def crack():
    """the crack in the tar, the same one on Route 9 and by the farm's gate: a lane's width long, forked twice like a bird's foot, its lips lit, a tuft of grass in the
    wider end. Lies on the road. 60 x 30, its middle (30, 15)"""
    c = Cv(60, 30); D, S, L = '#17151d', '#262530', '#565662'
    line = [(2, 9), (7, 10), (10, 13), (16, 13), (20, 16), (27, 15), (31, 18), (38, 17), (43, 20), (50, 19), (57, 23)]
    arm1 = [(20, 16), (22, 11), (27, 8), (28, 4)]; arm2 = [(38, 17), (42, 12), (48, 11), (52, 7)]; arm3 = [(31, 18), (30, 22), (33, 26)]

    def go(pts, wide):
        for (a, b) in zip(pts, pts[1:]):
            n = max(abs(b[0] - a[0]), abs(b[1] - a[1]))
            for i in range(n + 1):
                x, y = round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n); t = wide(x)
                c.px(x, y, D)
                if t > 1: c.px(x, y + 1, D)
                if t > 2: c.px(x, y + 2, S)
                lit.append((x, y + t)); shade.append((x, y - 1))
    lit, shade = [], []
    go(line, lambda x: 3 if 24 <= x <= 36 else 2 if 12 < x < 48 else 1); [go(a, lambda x: 1) for a in (arm1, arm2, arm3)]
    for i, (x, y) in enumerate(lit):
        if not c.m[y, x] and i % 5 != 3: c.px(x, y, L)                                        # the lower lip looks up at the light
    for i, (x, y) in enumerate(shade):
        if not c.m[y, x] and i % 4 == 0: c.px(x, y, S)
    for (x, y) in ((24, 19), (35, 22), (45, 23), (14, 16), (46, 15)): c.px(x, y, '#3c3b46'); c.px(x + 1, y, L)     # crumbs
    for (x, y, h, k) in ((30, 17, 5, '#4d5633'), (32, 17, 7, '#6f763b'), (33, 18, 4, '#5b6338'), (35, 18, 6, '#80843f'), (29, 17, 3, '#6f763b')):
        for j in range(h): c.px(x + (j > h - 3) * (1 if x > 31 else -1), y - j, k)
    return c


def fingerpost():
    """two boards on an oak post by the track, for whoever comes off the train: one up the rim, one down to the valley. Nobody has painted the letters since; grooves where
    they were. 52 x 64, foot (25, 60)"""
    O = ['#2b1a14', '#4a3024', '#6b4a35', '#8a6548', '#a98560', '#c8a880']; B = ['#5b4c42', '#8d7c68', '#b9a88c', '#d8c9aa', '#efe4c8']; c = Cv(52, 64)
    c.r(21, 6, 29, 60, OUT); c.r(22, 7, 28, 59, O[2]); c.r(22, 7, 23, 59, O[4]); c.r(24, 7, 25, 59, O[3]); c.r(28, 7, 28, 59, O[1])
    for y in (33, 41, 50): c.r(24, y, 24, y + 5, O[1]); c.r(26, y - 5, 26, y - 1, O[1])
    k = poly(52, 64, [(20, 7), (25, 2), (30, 7)]); c.on(k, OUT); c.on(k & ~edge(k), O[4]); c.px(25, 5, O[2]); c.px(26, 5, O[2])

    def board(pts, y0, y1, xs, seed):
        k = poly(52, 64, pts); c.on(k, OUT); j = k & ~edge(k); c.on(j, B[2]); g = np.mgrid[0:64, 0:52]
        c.on(j & (g[0] == y0 + 1), B[4]); c.on(j & (g[0] == y1 - 1), B[1]); c.on(j & (g[0] == (y0 + y1) // 2 + 3) & ((g[1] * 3 + seed) % 11 > 4), B[1])
        for x in xs:                                                                          # the letters: cut, their paint gone
            for q, row in enumerate(('#.#', '#.#', '##.', '#.#')[:4] if (x + seed) % 2 else ('##.', '#..', '##.', '#..')):
                for i, ch in enumerate(row):
                    if ch == '#' and (x + q + i + seed) % 5: c.px(x + i, y0 + 3 + q, B[0])
        for x in (22, 27): c.px(x, (y0 + y1) // 2, '#3a3238')
    board([(5, 11), (40, 11), (40, 21), (5, 21), (1, 16)], 11, 21, (8, 12, 16, 31, 35), 1)
    board([(12, 24), (46, 24), (50, 29), (46, 34), (12, 34)], 24, 34, (15, 32, 36, 40), 2)
    for (x, h, k) in ((16, 4, 1), (18, 6, 3), (19, 3, 0), (31, 5, 2), (33, 7, 4), (35, 3, 1), (20, 2, 2), (30, 3, 0)):
        for j in range(h): c.px(x + (j > h // 2) * (-1 if x < 25 else 1), 61 - j, P.GRASS[k])
    c.r(18, 60, 32, 61, P.GRASS[1]); return c


def parts():
    out = {}
    for n in TABLE:
        q = burnt(n); out[n] = (Image.fromarray(q['img']), Image.fromarray(q['moon']), tuple(int(v) for v in q['foot']), q['touch'])
    for n, f, foot in (('roadcrack', crack, (30, 15)), ('fingerpost', fingerpost, (25, 60))):
        c = f(); out[n] = (Image.fromarray(c.a), None if n == 'roadcrack' else Image.fromarray(moon(c)), foot, [] if n == 'roadcrack' else touch(c, foot))
    return out


if __name__ == '__main__':
    D = sys.argv[1]; os.makedirs(D, exist_ok=True); J = {}
    for n, (im, mo, foot, t) in parts().items():
        im.save(os.path.join(D, n + '.png')); mo and mo.save(os.path.join(D, n + '_moon.png')); J[n] = dict(w=im.width, h=im.height, foot=list(foot), touch=t)
    json.dump(J, open(os.path.join(D, 'world.json'), 'w'), default=int); print(J)
