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

READY = False                          # set when the drill passes its gates and goes to the critic
W, H = 124, 176
LEAF, BARK = 0, 1
P_CROWN, P_TRUNK, P_LIMB = 10, 20, 21
CLUMPS = [  # cx, cy, r, depth (0 back .. 2.5 front): an asymmetric crown, heavier and higher on the right
    (40, 50, 20, 0.0), (84, 40, 23, 0.0), (61, 28, 20, 0.5),
    (24, 74, 17, 1.0), (100, 66, 19, 1.0), (60, 54, 25, 1.5),
    (41, 92, 17, 2.0), (83, 93, 18, 2.0), (63, 72, 15, 2.5),
]
FRONT = {6, 7, 8}
TRUNK = dict(x=62.0, y0=172.0, y1=96.0, w0=13.0, w1=9.0, flare=6.0)
LIMBS = [((61, 104), (42, 84), 5.0, 3.0), ((63, 100), (84, 82), 5.0, 3.0), ((62, 98), (64, 70), 4.0, 2.5)]
LEAF_EDGES = [(0.24, K.DEEP), (0.47, K.SHADOW), (0.73, K.BASE), (1.01, K.LIGHT)]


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
    # the crown's back and middle clumps first
    back = set(range(len(CLUMPS))) - FRONT
    LV.crown_concept(con, CLUMPS, LEAF, P_CROWN, seed=seed, only=back, zmap=lambda d: 0 * d)
    # the trunk: a cylinder with a root flare, lit from the left, darker toward the crown (the crown's shade on it)
    T = TRUNK
    t = np.clip((Y - T['y1']) / (T['y0'] - T['y1']), 0, 1)
    half = (T['w1'] + (T['w0'] - T['w1']) * t) / 2 + T['flare'] * np.clip((t - 0.82) / 0.18, 0, 1) ** 2
    u = np.clip((X - T['x']) / np.maximum(half, 1e-3), -1, 1)
    trunk = (np.abs(X - T['x']) < half) & (Y >= T['y1']) & (Y < T['y0'])
    bt = K.lambert(u, 0 * u, np.sqrt(1 - u ** 2), amb=0.18) - 0.30 * np.clip(1 - t * 2.2, 0, 1)
    con.paint(trunk, BARK, P_TRUNK, bt, z=1.0)
    for p0, p1, w0, w1 in LIMBS:
        m, side = capsule(X, Y, p0, p1, w0, w1)
        con.paint(m, BARK, P_LIMB, K.lambert(-side * 0.8, -0.3 + 0 * side, np.sqrt(1 - 0.64 * side ** 2), amb=0.15) - 0.25,
                  z=1.0)
    # the front clumps over the limbs
    LV.crown_concept(con, CLUMPS, LEAF, P_CROWN, seed=seed, only=FRONT, zmap=lambda d: 2.0 + 0 * d)
    return con


def ramps_for(season):
    return {LEAF: LV.leaf_ramp(season), BARK: WD.plank_ramp('dark')}


def reduce_stage(con, season):
    pc = K.Piece(W, H)
    for mid, rmp in ramps_for(season).items():
        pc.add(mid, rmp)
    b = K.reduce(con, pc, step_range={BARK: (K.DEEP, K.LIGHT)})
    leaf = pc.mat == LEAF
    pc.step[leaf] = K.stepify(b, LEAF_EDGES)[leaf]
    return pc


def kit_stage(pc, seed=5):
    leaf = pc.mat == LEAF
    LV.border_leaves(pc, leaf, seed=seed, spacing=5)
    LV.sun_flecks(pc, leaf, seed=seed, n=7, spacing=11)
    LV.leaf_tips(pc, leaf, LEAF, seed=seed, n=14, spacing=10, part=P_CROWN)
    # bark: grooves along the trunk (long dark streaks, one light), the lit left edge 2 px
    trunk = pc.part == P_TRUNK
    WD.grain(pc, trunk & ~K.ring(trunk), 'v', seed + 1, count=4, light=0.25, length=(8, 18))
    return pc


Z = {P_LIMB: 1, P_TRUNK: 1, P_CROWN: 2}


def polish(img, pc):
    """the separate polish pass against Sun Haven's young trees at the same game scale:
    - the deepest step only on the crown's underside and in its gaps: deep pixels high in the crown lifted a step;
    - the melt again (glints kept), then a soft contact shadow under the root flare."""
    out = img.copy()
    return K.R.drop_shadow(K.R.melt_clusters(out, 3, mat=pc.mat, protect=pc.glint), width=1.1)


def build(seed=5, season='autumn'):
    con = concept(seed=seed)
    pc = reduce_stage(con, season)
    reduced = pc.rgba()
    kit_stage(pc, seed)
    leaf = pc.mat == LEAF
    ys = np.nonzero(leaf.any(1))[0]
    hi_up = leaf & (pc.step == K.DEEP) & (np.arange(H)[:, None] < ys.min() + 0.45 * (ys.max() - ys.min()))
    pc.step[hi_up] = K.SHADOW                                     # deep only on the underside and in the gaps
    img = K.finish(pc, z=Z)
    img = polish(img, pc)
    return con, reduced, img, pc


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='.')
    ap.add_argument('--seed', type=int, default=5)
    ap.add_argument('--season', default='autumn')
    a = ap.parse_args()
    con, reduced, img, pc = build(a.seed, a.season)
    K.save(img, os.path.join(a.out, f'tree_{a.season}.png'))
    K.save(reduced, os.path.join(a.out, f'tree_{a.season}_reduced.png'))
    sea = [build(a.seed, s)[2] for s in LV.SEASONS]
    K.save(K.row([K.on_bg(i) for i in sea]), os.path.join(a.out, 'tree_seasons.png'))
    K.save(K.row([K.on_bg(img, scale=3), K.on_bg(img), K.on_bg(K.grey(img))]), os.path.join(a.out, f'tree_{a.season}_look.png'))
    print('wrote', a.out)
