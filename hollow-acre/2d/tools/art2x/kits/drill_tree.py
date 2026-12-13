#!/usr/bin/env python3
"""drill_tree.py: F4 drill (c), a young tree made with the leaf clump kit (and the wood kit's bark ramp), in Sun Haven's
three stages (plan §11).

    python3 -I drill_tree.py --out <dir> [--season autumn]   tree_<season>.png, and tree_seasons.png (all four)

1. Concept at 3x: a crown of nine clumps (back, middle and front layers, not mirrored), each a sphere with a scalloped rim
   of leaf bunches, lit as ONE crown volume (leaves.crown_concept); a trunk with a root flare and two limbs, painted between
   the crown's back and front clumps, so the limbs show in the dark gaps under the front clumps; all lit by
   rules.LIGHT_DIR.
2. Reduced to 2x world density with the season's master leaf ramp (highlights capped for the moon wash) and the wood kit's
   dark plank ramp for the bark (a red-violet dark).
3. Kit details at the final density: leaf bunches interlocking across each light/shade border (the only leaf texture),
   a few sun flecks on the lit upper left, leaf tips standing proud of the silhouette, bark grooves and a lit trunk edge.
4. Rules (inner lines, outline, melt) and the polish pass (polish()), then a soft contact shadow.
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import kcore as K  # noqa: E402
import leaves as LV  # noqa: E402
import wood as WD  # noqa: E402

READY = True                           # set when the drill passes its gates and goes to the critic
W, H = 128, 182
LEAF, BARK, LEAF2, FALL = 0, 1, 2, 3
P_CROWN, P_TRUNK, P_LIMB, P_BACK = 10, 20, 21, 10      # one crown part: no drawn contour inside the crown
CLUMPS = [  # the crown's big volumes: cx, cy, R, depth (0 back .. 2.5 front), asymmetric, heavier and higher on the right
    (40, 50, 22, 0.0), (88, 42, 24, 0.0), (63, 27, 21, 0.5),
    (24, 80, 19, 1.0), (104, 76, 19, 1.0), (63, 62, 26, 1.5),
    (42, 106, 19, 2.0), (86, 106, 20, 2.0), (66, 90, 16, 2.5),
]
BACK, MID, FRONT = {0, 1, 2}, {3, 4, 5}, {6, 7, 8}
TRUNK = dict(x=64.0, y0=178.0, y1=104.0, w0=20.0, w1=14.0, flare=8.0)
LIMBS = [((63, 118), (40, 98), 6.0, 3.0), ((65, 114), (90, 96), 6.0, 3.0), ((64, 110), (66, 92), 5.0, 3.0)]
LEAF_EDGES = [(0.22, K.DEEP), (0.45, K.SHADOW), (0.70, K.BASE), (1.01, K.LIGHT)]


def gap(x, y):
    """the gaps under the front clumps where the limbs show through the dark inside of the crown"""
    return abs(x - 64) < 10 and 104 < y < 128                  # one gap at the fork (small round gaps ringed by the outline
                                                               # read as little 'o's)


def capsule(X, Y, p0, p1, w0, w1):
    """a tapered branch from p0 (width w0) to p1 (w1): mask and the across-coordinate (-1..1) for its shading"""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy
    t = np.clip(((X - x0) * dx + (Y - y0) * dy) / L2, 0, 1)
    px, py = x0 + t * dx, y0 + t * dy
    w = (w0 + (w1 - w0) * t) / 2
    d = np.hypot(X - px, Y - py)
    L = np.sqrt(L2)
    side = ((X - px) * (-dy) + (Y - py) * dx) / L       # signed distance across the branch
    return d < w, np.clip(side / np.maximum(w, 1e-3), -1, 1)


def concept(s=3, seed=5):
    con = K.Concept(W, H, s)
    X, Y = con.X, con.Y
    # the crown's dark inside: one mass behind every bunch, deep, so the gaps between bunches show darkness, not sky
    inside = np.zeros_like(X, bool)
    for cx, cy, R, d in CLUMPS:
        inside |= (X - cx) ** 2 + (Y - cy) ** 2 < (R * 0.8) ** 2
    con.paint(inside, LEAF2, P_BACK, 0.10 + 0 * X, z=-10)
    # the leaf bunches of each layer (the crown is lit as one volume across the passes: the light is worked out from all)
    bb = {k: LV.bunches([CLUMPS[i] for i in idx], seed=seed + k, size=(5.0, 8.5), hole=gap if k == 2 else None)
          for k, idx in enumerate((sorted(BACK), sorted(MID), sorted(FRONT)))}
    allb = bb[0] + bb[1] + bb[2]
    n0, n1 = len(bb[0]), len(bb[0]) + len(bb[1])
    rr = K.rng(seed + 31)
    # variegated, but in groups: whole clumps turn red or stay orange (bunch by bunch it read as confetti), a few flip
    near = lambda b: int(np.argmin([(b[0] - c[0]) ** 2 + (b[1] - c[1]) ** 2 for c in CLUMPS]))
    red_clump = {0: True, 1: False, 2: True, 3: False, 4: True, 5: False, 6: True, 7: False, 8: False}
    turned = {i: (LEAF2 if red_clump[near(b)] != (rr.random() < 0.12) else LEAF) for i, b in enumerate(allb)}
    kw = dict(seed=seed, ao_r=2.0, vol_w=0.68, ao=0.5)
    LV.crown_concept(con, allb, {i: turned[i] for i in range(n0)}, P_CROWN, only=set(range(n0)), zmap=lambda d: 0 * d, **kw)
    LV.crown_concept(con, allb, {i: turned[i] for i in range(n0, n1)}, P_CROWN, only=set(range(n0, n1)),
                     zmap=lambda d: 0.5 + 0 * d, **kw)
    # the trunk: a cylinder with a root flare, lit from the left, darker toward the crown (the crown's shade on it)
    T = TRUNK
    t = np.clip((Y - T['y1']) / (T['y0'] - T['y1']), 0, 1)
    half = (T['w1'] + (T['w0'] - T['w1']) * t) / 2 + T['flare'] * np.clip((t - 0.80) / 0.20, 0, 1) ** 2
    u = np.clip((X - T['x']) / np.maximum(half, 1e-3), -1, 1)
    trunk = (np.abs(X - T['x']) < half) & (Y >= T['y1']) & (Y < T['y0'])
    bt = K.lambert(u, 0 * u, np.sqrt(1 - u ** 2), amb=0.18) - 0.32 * np.clip(1 - t * 2.4, 0, 1)
    con.paint(trunk, BARK, P_TRUNK, bt, z=1.0)
    for p0, p1, w0, w1 in LIMBS:
        m, side = capsule(X, Y, p0, p1, w0, w1)
        con.paint(m, BARK, P_LIMB, K.lambert(-side * 0.8, -0.3 + 0 * side, np.sqrt(1 - 0.64 * side ** 2), amb=0.15) - 0.2,
                  z=1.0)
    # the front bunches over the limbs
    LV.crown_concept(con, allb, {i: turned[i] for i in range(n1, len(allb))}, P_CROWN, only=set(range(n1, len(allb))),
                     zmap=lambda d: 2.0 + 0 * d, **kw)
    return con


SECOND = {'spring': ('leaves', 'summer'), 'summer': ('leaves', 'spring'), 'autumn': ('cloth', 'red'),
          'winter': ('leaves', 'winter')}


def ramps_for(season):
    f, n = SECOND[season]
    back = [tuple(K.R.OUTLINE)] + K.capped(K.ramp(f, n), K.LIGHT, 0.70 if season == 'autumn' else 0.75)[1:]
    return {LEAF: LV.leaf_ramp(season), LEAF2: back, BARK: WD.plank_ramp('dark'), FALL: K.ramp('cloth', 'ochre')}


def reduce_stage(con, season):
    pc = K.Piece(W, H)
    for mid, rmp in ramps_for(season).items():
        pc.add(mid, rmp)
    b = K.reduce(con, pc, step_range={BARK: (K.DEEP, K.LIGHT)})
    leaf = (pc.mat == LEAF) | (pc.mat == LEAF2)
    pc.step[leaf] = K.stepify(b, LEAF_EDGES)[leaf]
    return pc


def kit_stage(pc, seed=5):
    leaf = (pc.mat == LEAF) | (pc.mat == LEAF2)
    LV.border_leaves(pc, leaf, seed=seed, spacing=5)
    LV.sun_flecks(pc, leaf & (pc.mat == LEAF), seed=seed, n=6, spacing=11)
    LV.sun_flecks(pc, leaf & (pc.mat == LEAF2), seed=seed + 1, n=3, spacing=11)
    LV.leaf_tips(pc, leaf, LEAF, seed=seed, n=14, spacing=10, part=P_CROWN)
    # bark: grooves along the trunk (long dark streaks, one light), the lit left edge 2 px
    trunk = pc.part == P_TRUNK
    WD.grain(pc, trunk & ~K.ring(trunk), 'v', seed + 1, count=6, light=0.3, length=(8, 18))
    return pc


Z = {P_BACK: 0, P_LIMB: 1, P_TRUNK: 1, P_CROWN: 2}


FALLEN = [  # dx from the trunk, dy from its foot, size 0-2 (LESSONS W0: three sizes, big at the drift's core, ochre and brown)
    (-15, -1, 2), (-24, 1, 1), (-31, 0, 0), (13, 1, 2), (22, -1, 1), (30, 1, 0), (-7, 3, 1)]
LEAF_SHAPES = {0: [(0, 0), (0, 1), (1, 1), (1, 2)],
               1: [(0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (1, 3), (2, 2)],
               2: [(0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2), (2, 3), (3, 3)]}


def polish(img, pc, season='autumn'):
    """the separate polish pass against Sun Haven's young trees at the same game scale:
    - a few fallen leaves in a drift round the foot (three sizes, the big ones near the trunk; ochre with a darker lower
      edge, no outline: they lie flat on the ground);
    - the melt again (glints kept). The contact shadow is a ground layer (kcore.contact_shadow), measured without."""
    out = K.R.melt_clusters(img.copy(), 3, mat=pc.mat, protect=pc.glint)
    och = pc.ramps[FALL]
    fy = int(TRUNK['y0']) - 1
    for dx, dy, sz in (FALLEN if season == 'autumn' else FALLEN[:2]):
        x0, y0 = int(TRUNK['x']) + dx, fy + dy
        cells = LEAF_SHAPES[sz]
        for j, (a, b) in enumerate(cells):
            y, x = y0 + a, x0 + b
            if 0 <= y < out.shape[0] and 0 <= x < out.shape[1] and out[y, x, 3] == 0:
                out[y, x, :3] = och[4] if (a == 0 and sz == 2) else (och[3] if a <= 1 and b < 3 else och[2])
                out[y, x, 3] = 255
    return out


def build(seed=5, season='autumn'):
    con = concept(seed=seed)
    pc = reduce_stage(con, season)
    reduced = pc.rgba()
    kit_stage(pc, seed)
    leaf = (pc.mat == LEAF) | (pc.mat == LEAF2)
    ys = np.nonzero(leaf.any(1))[0]
    hi_up = leaf & (pc.step == K.DEEP) & (np.arange(H)[:, None] < ys.min() + 0.45 * (ys.max() - ys.min()))
    pc.step[hi_up] = K.SHADOW                                     # deep only on the underside and in the gaps
    from scipy import ndimage as ndi
    holes = ndi.binary_fill_holes(pc.mat >= 0) & (pc.mat < 0)      # pinholes in the crown would be outlined as little 'o's
    pc.mat[holes], pc.part[holes], pc.step[holes] = LEAF2, P_CROWN, K.DEEP
    img = K.finish(pc, z=Z)
    img = polish(img, pc, season)
    return con, reduced, img, pc


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='.')
    ap.add_argument('--seed', type=int, default=5)
    ap.add_argument('--season', default='autumn')
    a = ap.parse_args()
    con, reduced, img, pc = build(a.seed, a.season)
    K.save(img, os.path.join(a.out, f'tree_{a.season}.png'))
    K.save(K.contact_shadow(img), os.path.join(a.out, f'tree_{a.season}_shadow.png'))
    K.save(reduced, os.path.join(a.out, f'tree_{a.season}_reduced.png'))
    sea = [build(a.seed, s)[2] for s in LV.SEASONS]
    K.save(K.row([K.on_bg(i) for i in sea]), os.path.join(a.out, 'tree_seasons.png'))
    K.save(K.row([K.on_bg(img, scale=3), K.on_bg(img), K.on_bg(K.grey(img))]), os.path.join(a.out, f'tree_{a.season}_look.png'))
    print('wrote', a.out)
