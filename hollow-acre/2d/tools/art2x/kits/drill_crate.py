#!/usr/bin/env python3
"""drill_crate.py: F4 drill (a), a wooden crate made with the wood kit, in Sun Haven's three stages (plan §11).

    python3 -I drill_crate.py --out <dir>      writes crate_concept.png (3x, smooth), crate_reduced.png, crate.png (final)

1. Concept at 3x: a closed crate seen front-on with its lid's top face (Sun Haven's furniture view): lid boards running
   front to back, their sawn ends making the lid's front lip, a front of three boards in a frame of stiles and rails, a
   diagonal brace, iron corner brackets. Every surface lit by rules.LIGHT_DIR with its real normal, the frame and brace
   raised with bevels, the lid's lip casting a shadow on the front, the foot darkened where it meets the ground.
2. Reduced to 2x world density: majority part per 3x3, mean brightness stepped into the master wood ramps.
   Value plan, from Sun Haven's crates (measured: outline #2a1800, a 3-4 colour wood whose base sits near value .36 and
   whose gaps are drawn in the outline colour): the boards at mid wood's SHADOW step (value .32) with lit rows at its base,
   the lid a full step over them (mid wood's light), the frame and brace in dark wood, gaps in the outline colour with a
   deep row over them (Sun Haven's gaps are 2 native px heavy at our density).
3. Kit details at the final density (wood.py): board edges, gaps and grain, a knot, the lid's end grain, nail heads.
4. Rules (inner lines, outline, melt), then the polish pass (polish()), made after looking at the piece beside Sun Haven's
   crates and barrels at the same game scale.
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import kcore as K  # noqa: E402
import wood as WD  # noqa: E402

W, H = 62, 61
LID, LIP, BOARD, FRAME, BRACE, IRON = 0, 1, 2, 3, 4, 5      # materials
P_LID, P_LIP, P_BOARDS, P_STILE_L, P_STILE_R, P_RAIL_T, P_RAIL_B, P_BRACE, P_BRK = 10, 20, 100, 30, 31, 32, 33, 40, 50
P_GAP = 60
LID_X = (3, 59)
LID_Y = (4, 17)
LIP_Y = (17, 21)
FR_X = (4, 58)
FR_Y = (21, 59)
STILE = 7
RAIL_T, RAIL_B = 6, 7
LID_BOARDS = (12, 16, 13, 15)               # uneven (the critic: four equal planks read as ruled)
BOARDS = (10, 7, 8)
BRACE_W = 6.5
BRK = 9                                                        # the corner brackets' arm length
BRK_SHORT = 7                                                  # the bottom-right one, a shorter replacement
BRK_ARMS = ((9, 9), (13, 4), (8, 11), (7, 7))                  # not mirrored (r2): an L, a strap over the corner, a tall L,
                                                               # and a short replacement with a lost rivet
BRACKETS = ((FR_X[0], FR_Y[0], 1, 1), (FR_X[1], FR_Y[0], -1, 1), (FR_X[0], FR_Y[1], 1, -1), (FR_X[1], FR_Y[1], -1, -1))


def lid_board_index(X):
    edges = np.cumsum((LID_X[0],) + LID_BOARDS)
    return np.clip(np.searchsorted(edges, X, side='right') - 1, 0, len(LID_BOARDS) - 1), edges


def concept(s=3):
    con = K.Concept(W, H, s)
    X, Y = con.X, con.Y
    xl, xr = FR_X
    yt, yb = FR_Y
    # the lid's top face: lit from above (light step), the back and right a little darker, each board rounded across
    top = (Y >= LID_Y[0]) & (Y < LID_Y[1]) & (X >= LID_X[0]) & (X < LID_X[1])
    bi, e = lid_board_index(X)
    u = (X - e[bi]) / np.array(LID_BOARDS)[bi]
    b = 0.66 - 0.04 * (X - LID_X[0]) / (LID_X[1] - LID_X[0])
    b = np.where(Y < LID_Y[0] + 3, 0.34, b)                            # the far edge, a step down
    con.paint(top, LID, P_LID, b, z=1)
    # the lid's lip: the boards' sawn ends, facing us (1 px overhang each side)
    lip = (Y >= LIP_Y[0]) & (Y < LIP_Y[1]) & (X >= LID_X[0]) & (X < LID_X[1])     # lock: a lid at most 1 px wider than the body
    con.paint(lip, LIP, P_LIP, 0.70 - 0.10 * (X - LID_X[0]) / 56, z=3)
    # the front: lit from the left, the lip's cast shadow along its top, darker toward the foot
    front = (Y >= yt) & (Y < yb) & (X >= xl) & (X < xr)
    shade = lambda: (- 0.10 * (X - xl) / (xr - xl) - 0.10 * np.clip((Y - (yb - 9)) / 9, 0, 1)
                     - 0.26 * (Y < yt + 2.2))
    con.paint(front, BOARD, P_BOARDS, 0.62 + shade(), z=0)                # boards at the base step (r1: one step too dim)
    # the frame: raised slabs with a bevel (lit top and left, shaded bottom and right)

    def slab(mask, part, mat, base, bev=1.7, z=2):
        d_top = Y - np.where(mask, Y, np.inf).min()
        d_left = X - np.where(mask, X, np.inf).min()
        d_bot = np.where(mask, Y, -np.inf).max() - Y
        d_right = np.where(mask, X, -np.inf).max() - X
        bb = base + 0.0 * X
        bb = np.where(d_bot < bev, bb - 0.24, bb)
        bb = np.where(d_right < bev, bb - 0.18, bb)
        bb = np.where(d_top < bev, bb + 0.34, bb)
        bb = np.where((d_left < bev) & (d_bot >= bev), bb + 0.32, bb)
        con.paint(mask, mat, part, bb, z=z)
    fr = 0.60
    slab(front & (Y < yt + RAIL_T), P_RAIL_T, FRAME, fr + shade())
    slab(front & (Y >= yb - RAIL_B), P_RAIL_B, FRAME, fr + shade())
    slab(front & (X < xl + STILE) & (Y >= yt + RAIL_T) & (Y < yb - RAIL_B), P_STILE_L, FRAME, fr + shade())
    slab(front & (X >= xr - STILE) & (Y >= yt + RAIL_T) & (Y < yb - RAIL_B), P_STILE_R, FRAME, fr + shade())
    # the brace: from the bottom-left corner of the opening to the top-right, raised; its upper-left edge lit
    x0, y0, x1, y1 = xl + STILE, yb - RAIL_B, xr - STILE, yt + RAIL_T
    dx, dy = x1 - x0, y1 - y0
    L = np.hypot(dx, dy)
    nx, ny = dy / L, -dx / L                                            # the normal pointing up and left of the line
    dist = (X - x0) * nx + (Y - y0) * ny
    opening = front & (X >= xl + STILE) & (X < xr - STILE) & (Y >= yt + RAIL_T) & (Y < yb - RAIL_B)
    br = opening & (np.abs(dist) < BRACE_W / 2)
    bb = fr + shade() - np.where(dist < -BRACE_W / 2 + 1.6, 0.24, 0.0)       # no lit edge: a brace is a step darker (r2)
    con.paint(br, BRACE, P_BRACE, bb, z=2.5)
    # iron corner brackets: L plates over the frame's four corners, bevelled
    for k, (cx, cy, sx, sy) in enumerate(BRACKETS):
        Lx, Ly = BRK_ARMS[k]
        ax = (sx * (X - cx) >= 0) & (sx * (X - cx) < Lx) & (sy * (Y - cy) >= 0) & (sy * (Y - cy) < 4)
        ay = (sx * (X - cx) >= 0) & (sx * (X - cx) < 4) & (sy * (Y - cy) >= 0) & (sy * (Y - cy) < Ly)
        slab(front & (ax | ay), P_BRK + k, IRON, 0.62 + 0 * X, bev=1.2, z=3)    # lock: lit iron mid-tone, a dark edge
    return con


def concept_preview(con, ramps):
    """the concept painted smoothly (each material's ramp interpolated by brightness): the 'painted' stage"""
    img = np.zeros((con.H, con.W, 4), np.uint8)
    for mid, rmp in ramps.items():
        m = con.mat == mid
        if not m.any():
            continue
        R_ = np.array(rmp[1:6], float)                       # deep .. highlight
        t = np.clip(con.b[m], 0, 1) * 4
        i = np.clip(t.astype(int), 0, 3)
        f = (t - i)[:, None]
        img[m, :3] = (R_[i] * (1 - f) + R_[i + 1] * f).astype(np.uint8)
        img[m, 3] = 255
    return img


def ramps_for():
    light, mid, dark = WD.plank_ramp('light'), WD.plank_ramp('mid'), WD.plank_ramp('dark')
    return {LID: light, LIP: light, BOARD: mid, FRAME: dark, BRACE: dark, IRON: K.ramp('metal', 'iron')}


def reduce_stage(con):
    pc = K.Piece(W, H)
    for mid, rmp in ramps_for().items():
        pc.add(mid, rmp)
    K.reduce(con, pc, step_range={LID: (K.SHADOW, K.BASE), LIP: (K.SHADOW, K.LIGHT), BOARD: (K.SHADOW, K.BASE),
                                   FRAME: (K.DEEP, K.LIGHT), BRACE: (K.DEEP, K.LIGHT), IRON: (K.BASE, K.LIGHT)})
    return pc


def rivet(pc, y, x):
    """a rivet on the iron plate: a 2x2 dome, its top-left lit, its lower right in the deep step"""
    for (a, c), st in zip(((y, x), (y, x + 1), (y + 1, x), (y + 1, x + 1)), (K.LIGHT, K.SHADOW, K.SHADOW, K.DEEP)):
        pc.set(a, c, st, mat=IRON)


def edges_lid():
    return np.cumsum((LID_X[0],) + LID_BOARDS)


def kit_stage(pc, seed=7):
    yy, xx = pc.yx()
    xl, xr = FR_X
    yt, yb = FR_Y
    # front boards: lit volumes at 2 px weight (warm lip, base, red-violet underside, outline seam), long streaks, a knot
    boards = pc.part == P_BOARDS
    WD.planks(pc, boards, BOARD, 'h', BOARDS, part0=P_BOARDS, seed=seed, streaks=(1, 2))     # lock: the knot competed with the hole
    pc.part[boards] = P_BOARDS                                     # one part: the boards meet in seams, not inner lines
    # the frame's cast shadow on the recessed boards: under the top rail and right of the left stile only (top-left light)
    cast = boards & (((yy >= yt + RAIL_T) & (yy < yt + RAIL_T + 1)) | ((xx >= xl + STILE) & (xx < xl + STILE + 2)))
    pc.step[cast & (pc.step >= K.SHADOW)] = np.maximum(K.DEEP, pc.step[cast & (pc.step >= K.SHADOW)] - 1)
    # the lid: boards running front to back, each a lit left lip and a red-violet edge before its seam
    top = pc.part == P_LID
    WD.planks(pc, top, LID, 'v', LID_BOARDS, part0=P_LID, seed=seed + 1, lip=2, under=2, seam=K.OUTLINE,
              streaks=(1, 2), light_streak=0.0, tone_jitter=(0, 0, 0, -1))     # grain, and one darker plank (r2)
    pc.part[top] = P_LID
    # the lid's lip: each board's sawn end
    lip = pc.part == P_LIP
    edges = np.cumsum((LID_X[0],) + LID_BOARDS)
    for i in range(len(LID_BOARDS)):
        a, b = edges[i], edges[i + 1]
        m = lip & (xx >= (a if i else a - 1)) & (xx < (b if i < len(LID_BOARDS) - 1 else b + 1))
        WD.end_grain(pc, m, LIP, part=P_LIP, rings=2, seed=seed + i)      # one part: the joins are drawn, not contoured
        pc.step[m & (xx == b - 1)] = K.OUTLINE                     # the join between two ends, as the lid seams
    # frame grain: one long streak per member, on its lit body
    r = K.rng(seed + 5)
    for p, ax in ((P_STILE_L, 'v'), (P_STILE_R, 'v'), (P_RAIL_T, 'h'), (P_RAIL_B, 'h'), (P_BRACE, None)):
        m = pc.part == p
        inner = m & ~K.ring(m) & (pc.step == K.BASE)
        if ax:
            WD.grain(pc, inner, ax, int(r.integers(1 << 30)), count=1, light=0.5, length=(8, 16))
    # nails: the brace's two ends and one on each stile, not mirrored; rivets on the brackets (one missing on the short one)
    mid = (yt + RAIL_T + yb - RAIL_B) // 2
    nails = [(mid - 3, xl + 2), (mid + 4, xr - 5), (yb - RAIL_B - 5, xl + STILE + 2), (yt + RAIL_T + 2, xr - STILE - 4)]
    for y, x in nails:
        WD.nail(pc, y, x, IRON)
    RIV = {0: ((5, 1),), 1: ((8, 1),), 2: ((1, 6), (4, 2)), 3: ((3, 1),)}     # lock: some dropped, some offset
    for k, (cx, cy, sx, sy) in enumerate(BRACKETS):
        for ox, oy in RIV[k]:
            px = cx + sx * ox - (1 if sx < 0 else 0)
            py = cy + sy * oy - (1 if sy < 0 else 0)
            rivet(pc, py, px)
        if k == 3:                                                 # the lost rivet: an empty hole
            pc.set(cy - 6, cx - 2, K.OUTLINE)
            pc.set(cy - 6, cx - 3, K.OUTLINE)
    # the focal flaw (r2: 'one thing to look at'; a run-down horror farm): the middle board split open from the right stile,
    # its lower half caved in (tried first: a sprung lid plank, which read as a slot in the lid at 1x)
    bmid = boards & (yy >= yt + RAIL_T + BOARDS[0]) & (yy < yt + RAIL_T + BOARDS[0] + BOARDS[1])
    ys = np.nonzero(bmid.any(1))[0]
    WD.split(pc, bmid, BOARD, xr - STILE - 1, xr - STILE - 17, int(ys.min() + 3), seed=seed + 9, open_px=4)
    return pc


Z = {P_BOARDS: 0, P_LID: 1, P_GAP: 2, P_STILE_L: 4, P_STILE_R: 4, P_RAIL_T: 4, P_RAIL_B: 4, P_BRACE: 5}
for _i in range(4):
    Z[P_LIP + _i] = 3
    Z[P_BRK + _i] = 6


def polish(img, pc):
    """the separate polish pass, made with fresh eyes against Sun Haven's crates and barrels at the same game scale:
    - each cast-iron bracket catches the light in ONE 2 px glint at its top-left corner (round 1: light grey brackets were
      the brightest thing on the front);
    - round 3: the lid's lip no longer gets a lit top row (r2: the yellow trim line competed with the brace);
    - the contact shadow (r2) is a ground layer added by with_shadow(): #322125 at 60 %, offset down-right (lock polish);
    - tried and dropped: a second outline pixel on the shadow sides (kcore.heavy_foot) grounds the crate beside Sun Haven's
      2 px lines at game scale, but pushes the inner-line density over Sun Haven's band (159 against 143);
    - stray 1-2 px runs left by the kit stamps meeting the lines are melted again (the rules' melt, glints kept)."""
    out = img.copy()
    iron = pc.ramps[IRON]
    xl, xr = FR_X
    yt, yb = FR_Y
    for k in range(4):                                         # one top-left glint per bracket (cast iron, r1 fix 3)
        ys, xs = np.nonzero((pc.part == P_BRK + k) & (out[..., 3] > 0) & ~K.ring(pc.part == P_BRK + k))
        if len(ys):
            i = np.argmin(ys * 100 + xs)
            y0, x0 = ys[i], xs[i]
            for dx in range(2):
                if pc.mat[y0, x0 + dx] == IRON:
                    out[y0, x0 + dx, :3] = iron[5]
                    pc.glint[y0, x0 + dx] = True
    return K.R.melt_clusters(out, 3, mat=pc.mat, protect=pc.glint)


def build(seed=7):
    con = concept()
    pc = reduce_stage(con)
    reduced = pc.rgba()
    kit_stage(pc, seed)
    mid_shadow = tuple(WD.plank_ramp('mid')[K.SHADOW])
    img = K.finish(pc, z=Z, lit_step={LID: mid_shadow, LIP: mid_shadow, BOARD: K.SHADOW, FRAME: K.SHADOW, BRACE: K.SHADOW},
                   lit_inner={P_STILE_R, P_RAIL_B, P_BRACE, P_LIP} | {P_BRK + i for i in range(4)})
    img = polish(img, pc)
    return con, reduced, img, pc


def with_shadow(img):
    return K.contact_shadow(img)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='.')
    ap.add_argument('--seed', type=int, default=7)
    a = ap.parse_args()
    con, reduced, img, pc = build(a.seed)
    K.save(concept_preview(con, ramps_for()), os.path.join(a.out, 'crate_concept.png'))
    K.save(reduced, os.path.join(a.out, 'crate_reduced.png'))
    K.save(img, os.path.join(a.out, 'crate.png'))
    K.save(with_shadow(img), os.path.join(a.out, 'crate_shadow.png'))
    K.save(K.row([K.on_bg(reduced, scale=4), K.on_bg(img, scale=4), K.on_bg(img), K.on_bg(K.grey(img))]),
           os.path.join(a.out, 'crate_look.png'))
    print('wrote', a.out)
