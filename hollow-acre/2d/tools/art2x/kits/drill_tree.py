#!/usr/bin/env python3
"""drill_tree.py: F4 drill (c), a young tree made with the leaf clump kit, by the owner-approved method for nature: the 3D
BLOCKOUT plus the hand finish (tools/px/METHOD.md; the coordinator's ruling after round 1 scored 4 against 8).

    python3 -I drill_tree.py --out <dir> [--season autumn]   tree_<season>.png, _shadow.png, tree_seasons.png

1. Concept at 3x: the tree modelled in tools/px/blockout.py as solid shapes (a flared trunk, roots, three limbs forking
   into the crown, the crown as six big lumped spheres with a fine leaf octave), ray-marched from the 30 degree camera, lit
   ONCE from the upper left with self-shadow and creases, the crown's normals bent toward one dome so it reads as ONE
   volume (round 1: 'a pile of same-sized blobs, each lit on its own'), and banded into the ramp steps.
2. Reduced to 2x world density: the majority step per 3x3 (kcore.reduce_chars), into the leaf kit's ramp (the season's
   master steps, a deep plum for the inside and the underside) and the wood kit's dark ramp for the bark.
3. The hand finish at the final density: red and orange as a hue DRIFT inside each value step (not a swap between clumps),
   leaf bunches interlocking across the light/shade borders, pointed leaf tips cut into the silhouette along the line
   between light and shade, sun flecks on the big lit masses, bark grooves and lights, a knot, fallen leaves in graded
   drifts, then the rules and a contact shadow layer (#322125 at 60 %, offset down-right).
"""
import argparse, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'px'))
import numpy as np  # noqa: E402
from scipy import ndimage as ndi  # noqa: E402
import kcore as K  # noqa: E402
import leaves as LV  # noqa: E402
import wood as WD  # noqa: E402
import blockout as BO  # noqa: E402

READY = True                           # set when the drill passes its gates and goes to the critic
W, H = 156, 212
S = 3                                  # the concept's scale
LEAF, BARK, LEAF2, FALL, MOSS = 0, 1, 2, 3, 4
P_CROWN, P_BARK = 10, 20
ORIGIN = (77, 204)                     # the trunk's foot on screen (final px)
CROWN = [  # big masses (x, y, z, r) in world units = final px: two big lit masses up and left, one volume under a dome
    (-13, 94, -6, 30), (19, 89, -10, 28), (-30, 74, 4, 21), (32, 72, 2, 21), (-3, 114, -14, 21), (6, 88, 17, 15),
]                                      # (the front mass sits high, so the fork's pocket under it shows the limbs)
DOME = dict(c=[0, 86, 0], rr=[58, 42, 40], w=0.35, seams=0.8)   # lumps show inside the one volume
G = 1.24                               # the whole tree's scale (the tree gate wants 166 px or more of height)


def scene():
    """the blockout scene at S x (blockout's x is 1:1 with the screen, so every coordinate is scaled, not the camera)"""
    sh = []
    k = S * G
    sc = lambda v: [a * k for a in v]
    sh.append({"type": "cylinder", "c": [0, 0, 0], "r": 10 * k, "h": 56 * k, "mat": "bark", "flare": 4 * k})
    for a, b, r0, r1 in (([-6, 5, 0], [-17, 0, 5], 5, 2), ([6, 5, 0], [18, 0, 3], 5, 2), ([0, 4, 6], [3, 0, 14], 4.5, 2)):
        sh.append({"type": "branch", "a": sc(a), "b": sc(b), "r0": r0 * k, "r1": r1 * k, "mat": "bark", "bias": -0.12})
    for a, b, r0, r1 in (([-1, 38, 0], [-24, 66, 6], 7, 3), ([2, 42, 0], [25, 70, 4], 6.5, 3), ([0, 44, 3], [5, 82, 12], 5, 2.5)):
        sh.append({"type": "branch", "a": sc(a), "b": sc(b), "r0": r0 * k, "r1": r1 * k, "mat": "bark"})
    for i, (x, y, z, r) in enumerate(CROWN):
        sh.append({"type": "sphere", "c": sc([x, y, z]), "r": r * k, "mat": "leaf", "seed": i,
                   "lumps": 2.8 * k, "lumpfreq": 0.40 / k, "lumps2": 1.8 * k, "lumpfreq2": 1.0 / k, "stepdown": 0.55})
    return {"size": [W * S, H * S], "origin": [ORIGIN[0] * S, ORIGIN[1] * S], "elev": 30, "gamma": 1.25,
            "materials": {"leaf": {"chars": "12345", "ambient": 0.12, "shade": 0.55, "hi": "6", "hi_at": 0.9},
                          "bark": {"chars": "WVUT", "ambient": 0.28, "shade": 0.45}},
            "dome": {"mat": "leaf", "c": sc(DOME['c']), "rr": sc(DOME['rr']), "w": DOME['w'], "seams": DOME['seams']},
            "shapes": sh, "noshadow": True}


CHARS = {'1': (LEAF, K.DEEP), '2': (LEAF, K.SHADOW), '3': (LEAF, K.BASE), '4': (LEAF, K.LIGHT), '5': (LEAF, K.LIGHT),
         '6': (LEAF, K.HI), 'W': (BARK, K.DEEP), 'V': (BARK, K.SHADOW), 'U': (BARK, K.BASE), 'T': (BARK, K.LIGHT)}
SECOND = {'spring': ('leaves', 'summer'), 'summer': ('leaves', 'spring'), 'autumn': ('cloth', 'red'),
          'winter': ('leaves', 'winter')}
PLUM = ('cloth', 'plum', 2)            # the crown's inside and underside (round 1: 'a deep violet or navy inside')


def ramps_for(season):
    cap = 0.70 if season == 'autumn' else 0.75
    plum = K.ramp(*PLUM[:2])[PLUM[2]]
    main = LV.leaf_ramp(season)
    f, n = SECOND[season]
    second = K.capped(K.ramp(f, n), K.LIGHT, cap)
    main = [tuple(K.R.OUTLINE), plum] + main[2:]
    second = [tuple(K.R.OUTLINE), plum] + second[2:5] + [second[4]]   # no highlight in the drift (a red one went pink)
    return {LEAF: main, LEAF2: second, BARK: WD.plank_ramp('dark'), FALL: K.ramp('cloth', 'ochre'),
            MOSS: K.ramp('cloth', 'moss')}


_GRID = {}


def concept():
    if 'g' not in _GRID:
        _, _, mat, _ = BO.render(scene())
        _GRID['g'] = [[c if c else '.' for c in row] for row in mat]
    return _GRID['g']


def masses():
    """which crown mass each final pixel shows (a second render of the same shapes, one flat material per mass), for the
    creases where one mass overlaps another"""
    if 'm' not in _GRID:
        sc_ = scene()
        mats = {}
        for i, sh_ in enumerate(sc_['shapes']):
            if sh_['mat'] == 'leaf':
                nm = 'm%d' % len(mats)
                mats[nm] = {'chars': 'ABCDEFGH'[len(mats)]}
                sh_['mat'] = nm
            else:
                sh_['mat'] = 'bk'
        mats['bk'] = {'chars': 'Z'}
        sc_['materials'] = mats
        sc_.pop('dome', None)
        _, _, mat, _ = BO.render(sc_)
        g = np.array([[c if c else '.' for c in row] for row in mat])
        out = np.full((H, W), -1)
        for y in range(H):
            for x in range(W):
                cell = g[y * S:(y + 1) * S, x * S:(x + 1) * S].ravel()
                cell = cell[(cell != '.') & (cell != 'Z')]
                if len(cell) * 2 >= S * S:
                    v, c = np.unique(cell, return_counts=True)
                    out[y, x] = 'ABCDEFGH'.index(v[np.argmax(c)])
        _GRID['m'] = out
    return _GRID['m']


def reduce_stage(grid, season):
    pc = K.Piece(W, H)
    for mid, rmp in ramps_for(season).items():
        pc.add(mid, rmp)
    K.reduce_chars(grid, S, CHARS, pc, parts={LEAF: P_CROWN, BARK: P_BARK})
    return pc


def drift(seed, cell=22.0):
    """a smooth hue-drift field 0..1 over the canvas (where the crown turns red, whatever its light)"""
    r = K.rng(seed)
    n = r.random((int(H / cell) + 3, int(W / cell) + 3))
    return np.clip(ndi.zoom(n, cell, order=3)[:H, :W], 0, 1)


TIP = [(1, 0), (1, 1), (2, 0)]                   # a pointed leaf tip, 2 px wide at its root, 1 px at its point


def pointed_tips(pc, crown, seed, n=18, spacing=7):
    """pointed leaf tips cut into the silhouette, most where the light turns to shade along the edge, a few in the light,
    none along the underside (round 1: 'no leaf tips show at game scale'; Sun Haven: 'pointed tips round the edge')"""
    r = K.rng(seed)
    edge = K.ring(crown)
    ys, xs = np.nonzero(edge)
    cy, cx = np.nonzero(crown)
    my, mx = cy.mean(), cx.mean()
    score = np.array([(2.0 if pc.step[y, x] in (K.BASE, K.SHADOW) else 1.0) * (0.15 if y > my + 18 else 1.0) for y, x in
                      zip(ys, xs)]) * r.random(len(ys))
    placed = []
    for k in np.argsort(-score):
        if len(placed) >= n:
            break
        y, x = int(ys[k]), int(xs[k])
        if any(abs(y - a) + abs(x - b) < spacing for a, b in placed):
            continue
        vy, vx = y - my, x - mx
        horiz = abs(vx) > abs(vy) * 0.8
        sy, sx = (0, int(np.sign(vx))) if horiz else (int(np.sign(vy)), 0)
        st = pc.step[y, x]
        for t, w in TIP:
            py, px = (y + w, x + sx * t) if horiz else (y + sy * t, x + w)
            if 0 <= py < pc.h and 0 <= px < pc.w and pc.mat[py, px] < 0:
                pc.mat[py, px], pc.step[py, px], pc.part[py, px] = pc.mat[y, x], st, P_CROWN
        placed.append((y, x))


def kit_stage(pc, seed=5):
    crown = pc.part == P_CROWN
    # red and orange as a hue drift inside each value step (round 1: the clump swap made most of the change, not the light)
    d = drift(seed + 3, cell=15.0)
    pc.mat[crown & (d > 0.66) & (pc.step >= K.SHADOW)] = LEAF2      # small turned patches, never in the plum inside
    # the inside and the underside: the deep plum pocket at the fork stays; deep pixels high in the lit masses lift a step
    ys = np.nonzero(crown.any(1))[0]
    hi_up = crown & (pc.step == K.DEEP) & (np.arange(H)[:, None] < ys.min() + 0.35 * (ys.max() - ys.min()))
    pc.step[hi_up] = K.SHADOW
    # creases where one mass overlaps another (round 1: 'the creases are small spots spread evenly'): along each boundary,
    # the pixels of the mass further back take the plum deep, 2 px, except in the brightest upper-left light
    mid = masses()
    zc = {i: c[2] for i, c in enumerate(CROWN)}
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nb = np.roll(np.roll(mid, dy, 0), dx, 1)
        back = crown & (mid >= 0) & (nb >= 0) & (nb != mid) & (np.vectorize(lambda a: zc.get(a, 0))(mid) <
                                                               np.vectorize(lambda a: zc.get(a, 0))(nb))
        pc.step[back & (pc.step <= K.BASE)] = K.DEEP
        back2 = np.roll(np.roll(back, dy, 0), dx, 1) & crown & (mid >= 0) & (pc.step <= K.SHADOW)
        pc.step[back2] = K.DEEP
    # the fork pocket (round 1: 'no deep pocket and no limbs'): two limbs climb from the trunk into the plum underside, drawn
    # only where the crown is at its plum deep, lit on their upper-left edge
    bark = pc.part == P_BARK
    bys, bxs = np.nonzero(bark)
    ytop = bys.min()
    tx = int(np.median(bxs[bys < ytop + 3]))
    yy, xx = pc.yx()
    for ex, ey, w0 in ((tx - 22, ytop - 20, 4.5), (tx + 20, ytop - 22, 4.0)):
        t = np.clip(((xx - tx) * (ex - tx) + (yy - ytop) * (ey - ytop)) / float((ex - tx) ** 2 + (ey - ytop) ** 2), 0, 1)
        px, py = tx + t * (ex - tx), ytop + t * (ey - ytop)
        dd = np.hypot(xx - px, yy - py)
        limb = (dd < w0 * (1 - 0.55 * t)) & crown & (pc.step == K.DEEP)
        pc.mat[limb], pc.part[limb], pc.step[limb] = BARK, P_BARK, K.SHADOW
        lit = limb & ((xx - px) * -(ey - ytop) + (yy - py) * (ex - tx) < 0)
        pc.step[lit] = K.BASE
    crown = pc.part == P_CROWN
    LV.border_leaves(pc, crown, seed=seed, spacing=5)
    LV.sun_flecks(pc, crown & (pc.mat == LEAF), seed=seed, n=5, spacing=12)
    pointed_tips(pc, crown, seed)
    # bark: grooves along the trunk, its lit left edge a step up, a knot with a lit lower lip
    bark = pc.part == P_BARK
    trunk = bark & (np.arange(W)[None, :] > ORIGIN[0] - 13) & (np.arange(W)[None, :] < ORIGIN[0] + 13) & \
        (np.arange(H)[:, None] > ORIGIN[1] - 60)
    WD.grain(pc, trunk & ~K.ring(trunk), 'v', seed + 1, count=5, light=0.35, length=(8, 18))
    WD.knot(pc, ORIGIN[1] - 26, ORIGIN[0] + 5, BARK, axis='v')
    # bark lights: two short glints on the lit ridge; moss on the root flare's shaded side (the damp foot)
    tys, txs = np.nonzero(trunk & (pc.step == K.LIGHT))
    for y0 in (ORIGIN[1] - 44, ORIGIN[1] - 18):
        sel = np.nonzero(np.abs(tys - y0) < 2)[0]
        if len(sel):
            x = int(txs[sel].min()) + 1
            for dy in range(3):
                pc.set(y0 + dy, x, K.HI, glint=True)
    foot = bark & (np.arange(H)[:, None] > ORIGIN[1] - 9) & (np.arange(W)[None, :] > ORIGIN[0] + 2)
    mz = foot & (drift(seed + 9, cell=6) > 0.45)
    pc.mat[mz] = MOSS
    pc.step[mz] = np.where(pc.step[mz] >= K.BASE, K.BASE, K.SHADOW)
    return pc


Z = {P_BARK: 1, P_CROWN: 2}
FALLEN = [  # graded drifts (LESSONS W0): big leaves at a drift's core, small at its rim; ochre and brown, no lone pixels
    (-16, 0, 2), (-22, 2, 1), (-28, 1, 1), (-34, 3, 0), (14, 1, 2), (20, -1, 1), (27, 2, 1), (33, 0, 0), (-9, 3, 0)]
LEAF_SHAPES = {0: [(0, 0), (0, 1), (1, 1), (1, 2)],
               1: [(0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (1, 3), (2, 2)],
               2: [(0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2), (2, 3), (3, 3)]}


def polish(img, pc, season='autumn'):
    """the separate polish pass against Sun Haven's trees at the same game scale: fallen leaves in two graded drifts (no
    outline: they lie flat), then the melt again. The contact shadow is a ground layer (kcore.contact_shadow)."""
    out = K.R.melt_clusters(img.copy(), 3, mat=pc.mat, protect=pc.glint)
    och = pc.ramps[FALL]
    fy = ORIGIN[1] - 1
    for dx, dy, sz in (FALLEN if season == 'autumn' else FALLEN[:2]):
        x0, y0 = ORIGIN[0] + dx, fy + dy
        for a, b in LEAF_SHAPES[sz]:
            y, x = y0 + a, x0 + b
            if 0 <= y < out.shape[0] and 0 <= x < out.shape[1] and out[y, x, 3] == 0:
                last = a == max(c[0] for c in LEAF_SHAPES[sz])
                out[y, x, :3] = och[4] if (a == 0 and sz == 2) else (och[1] if (last and sz == 2) else
                                                                     (och[3] if a <= 1 and b < 3 else och[2]))
                out[y, x, 3] = 255
    return out


def build(seed=5, season='autumn'):
    grid = concept()
    pc = reduce_stage(grid, season)
    reduced = pc.rgba()
    kit_stage(pc, seed)
    img = K.finish(pc, z=Z, lit_step={BARK: K.SHADOW})
    img = polish(img, pc, season)
    return grid, reduced, img, pc


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='.')
    ap.add_argument('--seed', type=int, default=5)
    ap.add_argument('--season', default='autumn')
    a = ap.parse_args()
    grid, reduced, img, pc = build(a.seed, a.season)
    K.save(img, os.path.join(a.out, f'tree_{a.season}.png'))
    K.save(K.contact_shadow(img), os.path.join(a.out, f'tree_{a.season}_shadow.png'))
    K.save(reduced, os.path.join(a.out, f'tree_{a.season}_reduced.png'))
    sea = [K.contact_shadow(build(a.seed, s)[2]) for s in LV.SEASONS]
    K.save(K.row([K.on_bg(i) for i in sea]), os.path.join(a.out, 'tree_seasons.png'))
    print('wrote', a.out)
