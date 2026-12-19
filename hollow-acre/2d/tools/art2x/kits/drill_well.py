#!/usr/bin/env python3
"""drill_well.py: F4 drill (b), a stone well made with the stone kit (and the wood kit for its frame), in Sun Haven's three
stages (plan §11).

    python3 -I drill_well.py --out <dir> [--clean]   well.png (mossy, the default), well_clean.png with --clean

1. Concept at 3x: a round well seen from Sun Haven's furniture camera (an ellipse squash of .42): an outer wall of cut
   stone, a cap course overhanging it with a lit top face of radial cap stones, the far inner wall going down into dark
   water, two posts standing on the cap with a crossbeam, a rope and a bucket hanging OVER the opening (in front of the
   dark inside, never on the far rim: LESSONS, the owner on the well's pail). Every surface lit by rules.LIGHT_DIR with its
   real normal: the cylinder brighter on the left, the inner wall brighter on the right and darker with depth.
2. Reduced to 2x world density (majority part, mean brightness, the master ramps: stone grey, dark wood, iron, water).
3. Kit details at the final density: stone courses laid on the cylinder's own arc length (stone.layout), mortar, a lit top
   row per block, chips, cap stones cut radially, moss on the cap and the foot (stone.moss); wood grain, a bucket hoop.
4. Rules (inner lines, outline, melt) and the polish pass (polish()).
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import kcore as K  # noqa: E402
import stone as ST  # noqa: E402
import wood as WD  # noqa: E402

G = 1.4                                # the well's size against the first draft (35 native px wide read half Sun Haven's
                                       # well at the same game scale; now about 50 native px, a common well's width)
W, H = 120, 138
CX = 57.0
RO, RI, RC = 33.0 * G, 24.5 * G, 34.6 * G   # outer wall, inner wall, cap's outer edge
KS = 0.42                              # ellipse squash (the camera)
YR = 68.0                              # the rim plane's centre row
CAP = 5.0                              # the cap course's thickness on the outer face
HW = 35.0                              # the wall's height under the cap
DW = 24.0                              # depth of the water under the far rim (r1: 15 px read as a full basin)
POST_W = 8.0
POST_X = (CX - RO + 7.5, CX + RO - 7.5)
POST_TOP = 8.0
BEAM_Y = (12.0, 20.0)
STONE, CAPM, INNER, WATER, WOODM, RUST, MOSS, BUCKETM, HEMP = 0, 1, 2, 3, 4, 5, 6, 7, 8
IRON = RUST
P_WALL, P_CAPF, P_CAPT, P_INNER, P_WATER, P_POST_L, P_POST_R, P_BEAM, P_ROPE, P_BUCKET, P_HOOP = (
    10, 11, 12, 13, 14, 20, 21, 22, 23, 24, 25)
P_CRANK, P_DRUM = 26, 27
WALL_EDGES = [(0.27, K.DEEP), (0.50, K.SHADOW), (0.64, K.BASE), (1.01, K.LIGHT)]  # r5: light and shade a step further apart   # r3/r4: the shade side two steps
# down, into the violet-grey deep (r4: it still only darkened within the olive)
DRUM_Y, DRUM_R = 30.0, 4.5
BUCKET = (CX + 1, YR - 10, 18.0, 15.0)  # centre x, top y, width, height (r3: lowered into the black)


def concept(s=3):
    con = K.Concept(W, H, s)
    X, Y = con.X, con.Y
    dx = X - CX
    # outer wall (front half): normal (sin t, 0, cos t)
    so = np.clip(dx / RO, -1, 1)
    co = np.sqrt(1 - so ** 2)
    ytop = YR + RO * KS * co + CAP
    wall = (np.abs(dx) < RO) & (Y >= ytop) & (Y < ytop + HW)
    b = K.lambert(so, -0.05 + 0 * so, co, amb=0.10)                       # r2: light the drum as ONE cylinder
    b = b - 0.14 * np.clip((Y - ytop) / HW - 0.65, 0, 1) / 0.35          # darker toward the foot
    b = b - 0.22 * (Y < ytop + 1.6)                                          # the cap's overhang shadow
    con.paint(wall, STONE, P_WALL, b, z=1)
    # the cap course's outer face (overhangs 1.6 px), its top edge rounded toward the light
    sc = np.clip(dx / RC, -1, 1)
    cc = np.sqrt(1 - sc ** 2)
    yct = YR + RC * KS * cc
    capf = (np.abs(dx) < RC) & (Y >= yct) & (Y < yct + CAP)
    bc = K.lambert(sc, -0.25 + 0.5 * (Y - yct) / CAP, cc, amb=0.25)
    con.paint(capf, CAPM, P_CAPF, bc, z=1.1)
    # the cap's top face: the annulus between the inner and the cap's outer ellipse at the rim plane
    e_out = (dx / RC) ** 2 + ((Y - YR) / (RC * KS)) ** 2
    e_in = (dx / RI) ** 2 + ((Y - YR) / (RI * KS)) ** 2
    capt = (e_out <= 1) & (e_in > 1)
    bt = 0.80 - 0.12 * dx / RC + 0.04 * (Y - YR) / (RC * KS)
    con.paint(capt & (Y < YR), CAPM, P_CAPT, bt, z=0.5)                     # the far half: behind the bucket and posts
    con.paint(capt & (Y >= YR), CAPM, P_CAPT, bt, z=1.2)
    # inside: the far inner wall, from its top edge down to the water, then the water
    si = np.clip(dx / RI, -1, 1)
    ci = np.sqrt(1 - si ** 2)
    yback = YR - RI * KS * ci
    inside = e_in <= 1
    d = np.clip((Y - yback) / DW, 0, 1)
    inner = inside & (Y < yback + DW)
    bi = K.lambert(-si, -0.1 + 0 * si, ci, amb=0.20) * (1 - 1.05 * d ** 0.8) * 0.72  # a deep shaft (r5: two steps under the bucket in grey)
    bi = bi - 0.25 * np.clip(-si, 0, 1) * d                                  # the left rim shadows the lower left
    con.paint(inner, INNER, P_INNER, bi, z=0.2)
    water = inside & (Y >= yback + DW)
    con.paint(water, WATER, P_WATER, 0.0 + 0.0 * X, z=0.1)                   # dark water, lit only by its glints
    # the frame: two posts (cylinders standing on the cap) and a crossbeam (a log lying across, lit on top)
    for px, part in zip(POST_X, (P_POST_L, P_POST_R)):
        u = np.clip((X - px) / (POST_W / 2), -1, 1)
        post = (np.abs(X - px) < POST_W / 2) & (Y >= POST_TOP) & (Y < YR + 1.5)
        con.paint(post, WOODM, part, K.lambert(u, 0 * u, np.sqrt(1 - u ** 2), amb=0.2) * 0.95, z=0.6)
    v = np.clip((Y - (BEAM_Y[0] + BEAM_Y[1]) / 2) / ((BEAM_Y[1] - BEAM_Y[0]) / 2), -1, 1)
    beam = (X >= POST_X[0] - POST_W / 2 - 3) & (X < POST_X[1] + POST_W / 2 + 3) & (np.abs(v) < 1)
    con.paint(beam, WOODM, P_BEAM, K.lambert(0 * v, v, np.sqrt(1 - v ** 2), amb=0.2), z=0.8)
    # the winch (r1: 'a crank that turns nothing'): a log drum between the posts with the rope wound on it, rusty iron bands
    # at its ends, and the crank on its axle through the right post (rust: the piece's one accent colour)
    v2 = np.clip((Y - DRUM_Y) / DRUM_R, -1, 1)
    dxl, dxr = POST_X[0] + POST_W / 2, POST_X[1] - POST_W / 2
    drum = (X >= dxl) & (X < dxr) & (np.abs(Y - DRUM_Y) < DRUM_R)
    con.paint(drum, WOODM, P_DRUM, K.lambert(0 * v2, v2, np.sqrt(1 - v2 ** 2), amb=0.2), z=0.75)
    caps = (np.abs(Y - DRUM_Y) < DRUM_R + 1.3) & (((X >= dxl) & (X < dxl + 3)) | ((X >= dxr - 3) & (X < dxr)))
    v3 = np.clip((Y - DRUM_Y) / (DRUM_R + 1.3), -1, 1)
    con.paint(caps, RUST, P_HOOP, K.lambert(0 * v3, v3, np.sqrt(1 - v3 ** 2), amb=0.25), z=0.76)   # r4: end caps
    px = POST_X[1] + POST_W / 2
    yc = DRUM_Y - 2
    axle = (X >= px - 1) & (X < px + 4) & (Y >= yc) & (Y < yc + 4)
    arm = (X >= px + 2) & (X < px + 6) & (Y >= yc) & (Y < yc + 13)
    grip = (X >= px + 2) & (X < px + 11) & (Y >= yc + 10) & (Y < yc + 14)
    cr = axle | arm | grip
    con.paint(cr, RUST, P_CRANK, 0.45 + 0.35 * ((Y < yc + 1.4) | ((Y >= yc + 10) & (Y < yc + 11.4))) + 0 * X, z=0.7)
    # the rope and the bucket, hanging over the opening (in front of the inside, behind the front cap)
    bx, by, bw, bh = BUCKET
    rope = (np.abs(X - bx) < 1.0) & (Y >= DRUM_Y + DRUM_R) & (Y < by)
    con.paint(rope, WOODM, P_ROPE, 0.82 + 0 * X, z=0.9)
    t = (Y - by) / bh
    half = bw / 2 * (1 - 0.26 * t)                                            # narrower at the foot (r4: a box)
    u = np.clip((X - bx) / np.maximum(half, 1e-3), -1, 1)
    bucket = (t >= 0) & (t < 1) & (np.abs(X - bx) < half)
    con.paint(bucket, BUCKETM, P_BUCKET, K.lambert(u, 0 * u, np.sqrt(1 - u ** 2), amb=0.2) * 0.95, z=0.95)
    hoop = bucket & (((t > 0.18) & (t < 0.18 + 1.6 / bh)) | ((t > 0.72) & (t < 0.72 + 1.6 / bh)))
    con.paint(hoop, RUST, P_HOOP, K.lambert(u, 0 * u, np.sqrt(1 - u ** 2), amb=0.25), z=0.96)
    # the bucket's open top: a dark ellipse with a lit far rim
    top = ((X - bx) / (bw / 2)) ** 2 + ((Y - by) / 2.2) ** 2 <= 1
    con.paint(top & (Y >= by - 2.2), BUCKETM, P_BUCKET, 0.12 + 0.75 * (Y < by - 0.6), z=0.97)
    return con


def ramps_for(mossy=True):
    st = ST.stone_ramp('mossy' if mossy else 'grey')
    water = [tuple(K.R.OUTLINE)] + K.ramp('water', 'water')[1:]
    return {STONE: st, CAPM: st, INNER: st, BUCKETM: [tuple(K.R.OUTLINE)] + K.ramp('cloth', 'red')[1:],  # r2: one accent
                                                                                    # big enough to read at 1x, a red bucket
            WATER: water, WOODM: WD.plank_ramp('dark'),
            RUST: K.ramp('metal', 'rust')[:2] + [K.ramp('cloth', 'red')[2]] + K.ramp('metal', 'rust')[3:],  # its shade shared
                                                                                    # with the bucket (palette cap 20)
            MOSS: K.ramp('cloth', 'moss')[:4] + [K.ramp('cloth', 'moss')[3]] * 2,   # a step less saturated (r1); two tones
            HEMP: [tuple(K.R.OUTLINE)] + K.ramp('cloth', 'tan')[1:]}         # r5: rope in its own hemp ramp


def reduce_stage(con, mossy=True):
    pc = K.Piece(W, H)
    for mid, rmp in ramps_for(mossy).items():
        pc.add(mid, rmp)
    b = K.reduce(con, pc, step_range={STONE: (K.DEEP, K.LIGHT), CAPM: (K.SHADOW, K.LIGHT), INNER: (K.OUTLINE, K.BASE),
                                   WATER: (K.OUTLINE, K.OUTLINE), WOODM: (K.DEEP, K.LIGHT), BUCKETM: (K.DEEP, K.LIGHT),
                                   RUST: (K.SHADOW, K.BASE)},                  # rust: two tones and its glint (cap 20)
             edges=[(0.05, K.OUTLINE), (0.12, K.DEEP), (0.40, K.SHADOW), (0.80, K.BASE), (0.95, K.LIGHT)])
    wall = pc.part == P_WALL                                       # the drum's own steps: a lit band left of centre, the right
    pc.step[wall] = K.stepify(b, WALL_EDGES)[wall]                 # fifth two steps down into the deep
    pc._wall_b = b
    return pc


def kit_stage(pc, seed=11, mossy=True):
    yy, xx = pc.yx()
    X, Y = xx + 0.5, yy + 0.5
    dx = X - CX
    # outer wall: courses on the cylinder's arc length
    wall = pc.part == P_WALL
    so = np.clip(dx / RO, -1, 1)
    co = np.sqrt(1 - so ** 2)
    U = RO * np.arcsin(so)
    V = Y - (YR + RO * KS * co + CAP)
    lay = ST.layout(U, V, wall, courses=(12, 11, 12), length=(18, 28), seed=seed)     # r2: bigger, simpler blocks
    busy = np.clip(np.abs(U) / (RO * np.pi / 2) * 1.6 - 0.35, 0, 1)            # variation at the drum's edges, a quiet middle
    wb = getattr(pc, '_wall_b', np.zeros(wall.shape))
    crisp = np.clip((0.70 - wb) / 0.35, 0, 1)                                   # joints faint in the lit band, crisp in shade
    crisp = np.maximum(crisp, np.clip((np.abs(so) - 0.80) / 0.12, 0, 1))        # ... and at the drum's edges
    # r3: the lit band ended in one straight seam through every course (it read as a corner): each stone takes ONE step
    # from the cylinder's light at its own centre, jittered a little, so the band's edge steps along the joints
    rj = K.rng(seed + 41)
    for i in np.unique(lay['id'][wall]):
        sel = wall & (lay['id'] == i)
        bm = float(wb[sel].mean()) + rj.uniform(-0.05, 0.05)
        pc.step[sel] = int(K.stepify(np.array([bm]), WALL_EDGES)[0])
    under = wall & (V < 2)                                                      # r3: a 2 px shadow band under the coping
    jw = ST.blocks(pc, wall, STONE, lay, seed=seed, part=P_WALL, chips=0.45, cracks=0.10, lit_left=dx < 0, busy=busy,
                   crisp=crisp, lips=0.25, lo=K.DEEP, mortar_px=2.0)               # r4: 2 px joints (the wood KIT RULE)
    pc.step[under] = K.DEEP
    # the focal flaw (r3: 'no focal flaw for a run-down piece'): one stone fallen out of the second course on the lit
    # side, a dark recess with the shadow of the stone above along its top and the lit top of the stone below at its foot
    ids2 = [i for i in np.unique(lay['id'][wall & (lay['course'] == 1)])]
    cand = [i for i in ids2 if float(np.median(lay['bw'][wall & (lay['id'] == i)])) <= 21]
    best = min(cand or ids2, key=lambda i: abs(np.median(U[wall & (lay['id'] == i)]) + 0.30 * RO * np.pi / 2))
    gone = wall & (lay['id'] == best) & (lay['du'] < lay['bw'] - 1) & (lay['dv'] < lay['bh'] - 1)
    gy0, gx0 = np.nonzero(gone)                                               # a broken edge: a stepped notch bitten
    for dx_ in range(5):                                                      # out of the stone above at the left end
        for dy in range(1 + (dx_ < 3) + (dx_ < 1)):
            y_, x_ = gy0.min() - 1 - dy, gx0.min() + dx_
            if wall[y_, x_]:
                gone[y_, x_] = True
    # r4: a clean black rectangle read as a letterbox: the recess's back face takes the SHADOW step (the stone behind it),
    # the deep step on its top and left inner edges (the opening's own walls shading it), one corner chipped further,
    # its lower lip lit, and a fragment of the stone lying on the ground below
    pc.step[gone] = K.SHADOW
    pc.step[gone & (lay['dv'] < lay['bh'] / 2)] = K.DEEP                       # r5: the top half of the hole deep: it reads as a hole
    gy, gx = np.nonzero(gone)
    top_in = gone & ~np.vstack([np.zeros((1, W), bool), gone[:-1]])
    left_in = gone & ~np.hstack([np.zeros((H, 1), bool), gone[:, :-1]])
    for _ in range(2):                                                          # 2 px deep along the top and left
        pc.step[top_in | left_in] = K.DEEP
        top_in = np.vstack([np.zeros((1, W), bool), top_in[:-1]]) & gone
        left_in = np.hstack([np.zeros((H, 1), bool), left_in[:, :-1]]) & gone
    cy0, cx1 = gy.min(), gx.max()                                               # the top-right corner chipped away
    for dy in range(3):
        for dx_ in range(3 - dy):
            y_, x_ = cy0 - 1 + dy, cx1 + 1 - dx_
            if wall[y_, x_] and not gone[y_, x_]:
                pc.step[y_, x_] = K.DEEP
    lip = np.vstack([np.zeros((1, W), bool), gone[:-1]]) & ~gone & wall
    pc.step[lip] = K.LIGHT
    pc.step[np.vstack([np.zeros((1, W), bool), lip[:-1]]) & wall & ~gone] = K.BASE
    pc._fragment = int(gx.mean())
    # the far inner wall: courses too, darker, no chips (it is in shadow)
    inner = pc.part == P_INNER
    si = np.clip(dx / RI, -1, 1)
    ci = np.sqrt(1 - si ** 2)
    Ui = RI * np.arcsin(si)
    Vi = Y - (YR - RI * KS * ci)
    layi = ST.layout(Ui, Vi, inner, courses=(8, 8, 9), length=(11, 17), seed=seed + 1)
    ST.blocks(pc, inner, INNER, layi, seed=seed + 1, part=P_INNER, chips=0.0, cracks=0.0, lo=K.OUTLINE, hi=K.BASE,
              mortar=K.OUTLINE, lit_rows=1, lit_left=np.zeros_like(inner), bevel=False)   # the shaft: dark going down
    # the rope wound on the drum (r2: even hatching read as a barber pole): five fat turns across its middle, each a lit
    # strand over a darker one with a dark groove between turns, the bare log showing at both ends
    drum = pc.part == P_DRUM
    ys, xs = np.nonzero(drum)
    if len(xs):
        y0d, y1d = ys.min(), ys.max()
        # r4: the roller read as a second plank: a round read, a 2 px lit band in its upper third, a 2 px deep underside
        pc.step[drum] = K.BASE
        pc.step[drum & (yy >= y0d + 1) & (yy <= y0d + 2)] = K.LIGHT
        pc.step[drum & (yy == y0d)] = K.SHADOW
        pc.step[drum & (yy >= y1d - 1)] = K.DEEP
        xc = int(BUCKET[0])
        # r3: five identical pale blocks read as teeth: the turns touch, each lit on its upper left and shaded under, a step
        # down from before (no highlight), and the fourth turn a px fatter
        widths = (3, 5, 4, 6, 3)                                 # r4: even ticks read as a screw thread: varied widths,
        gaps = (0, 1, 0, 2, 0)                                    # gaps, and the last turn shorter (the rope's end)
        x0 = xc - 12
        for k, (w, gp) in enumerate(zip(widths, gaps)):
            x0 += gp
            for y in range(y0d + 1 + (3 if k == 4 else 0), y1d):
                xx_ = x0 + (y - y0d) // 4
                for j in range(w):
                    if not drum[y, xx_ + j]:
                        continue
                    if j == w - 1:                                  # the groove between turns: the log's dark
                        pc.step[y, xx_ + j] = K.DEEP
                        continue
                    st = K.LIGHT if (j < 2 and y < y1d - 3) else K.BASE
                    pc.mat[y, xx_ + j] = HEMP                       # r5: the rope's own hemp ramp, lit tops
                    pc.step[y, xx_ + j] = st
            x0 += w
    # the cap's top face: stones cut radially (joints along the radius), each with a lit inner edge
    capt = pc.part == P_CAPT
    phi = np.arctan2((Y - YR) / KS, dx)
    r = K.rng(seed + 2)
    cuts = np.sort(np.concatenate([[-np.pi], np.cumsum(r.uniform(0.34, 0.52, 20)) - np.pi]))
    cuts = cuts[cuts < np.pi]
    k = np.searchsorted(cuts, phi, side='right')
    joint = np.zeros_like(capt)
    joint[:, :-1] |= (k[:, :-1] != k[:, 1:])
    joint[:-1, :] |= (k[:-1, :] != k[1:, :])
    pc.step[capt & joint] = K.SHADOW                                # a lit top face: joints a step down, not lines
    for i in np.unique(k[capt]):
        if r.random() < 0.3:
            pc.nudge(capt & (k == i) & ~joint, -1, lo=K.SHADOW, hi=K.LIGHT)
    # the cap's outer face: the same stones carried down (joints under the top's joints)
    capf = pc.part == P_CAPF
    kf = np.searchsorted(cuts, np.arctan2(np.sqrt(np.clip(1 - (dx / RC) ** 2, 0, 1)), dx / RC), side='right')
    jf = np.zeros_like(capf)
    jf[:, :-1] |= (kf[:, :-1] != kf[:, 1:])
    pc.step[capf & jf] = K.SHADOW
    # wood: the posts and the beam as squared timbers with the wood kit's lit volume (a warm lip on the lit side, the base,
    # a shaded underside and the plum dark before the far edge), one or two long streaks each
    for p, ax, n in ((P_POST_L, 'v', 8), (P_POST_R, 'v', 8), (P_BEAM, 'h', 8)):
        m = pc.part == p
        pc.step[m] = K.BASE
        WD.planks(pc, m, WOODM, ax, (n,), part0=p, seed=seed + p, lip=2, seam=K.DEEP, streaks=(1, 2))
        pc.part[m] = p
    # r5: 'two flat bars': the beam's ends past the posts show their sawn end grain, the post tops a lit cap
    beam = pc.part == P_BEAM
    bys_, bxs_ = np.nonzero(beam)
    for xa, xb in ((bxs_.min(), int(POST_X[0] - POST_W / 2)), (int(POST_X[1] + POST_W / 2), bxs_.max() + 1)):
        endm = beam & (xx >= xa) & (xx < xb)
        if endm.any():
            WD.end_grain(pc, endm, WOODM, part=P_BEAM, rings=1, seed=seed, face=K.LIGHT)
    bucket = pc.part == P_BUCKET
    # r4: a flat red box: staves (a dark line every 4-5 px between the hoops), the hoops in rust, a handle (in polish)
    bys, bxs = np.nonzero(bucket)
    for x in range(bxs.min() + 4, bxs.max() - 1, 4 + (1 if seed % 2 else 0)):
        col = bucket[:, x] & (pc.step[:, x] >= K.SHADOW)
        col[:bys.min() + 3] = False
        pc.step[col, x] = K.SHADOW
    # moss: on the cap's top face and the foot of the wall, creeping into the joints
    if mossy:
        upf = capt & ~joint
        wcap = np.clip(1 - np.abs(dx + 8) / RC, 0, 1) * (Y > YR - 4)
        cm = ST.moss(pc, upf, MOSS, seed=seed + 3, amount=0.16, weight=wcap)
        pc.step[cm] = np.minimum(pc.step[cm], K.BASE) - (pc.step[cm] >= K.BASE)   # r2: lost in grey on the lit coping
        # moss in three patches creeping up from the foot and into the joints over them (r1: an even band read as icing)
        for k, (u0, w) in enumerate(((-0.66, 13), (0.12, 7), (0.58, 5))):      # r3: unequal, not mirrored
            uc = u0 * RO * np.pi / 2
            patch = wall & (np.abs(U - uc) < w)
            ST.moss_band(pc, patch, MOSS, U, V, HW, seed=seed + 4 + k, h=(3, 9 + k), cell=6.0)
            climb = jw & (np.abs(U - uc) < w * 0.7) & (V > HW - 9 - 8 - 3 * (k == 0))
            pc.mat[climb] = MOSS
            pc.step[climb] = K.SHADOW
        # moss keeps the part of the stone it grows on: it is a skin on the stone, not a raised part with a contour
    return pc


Z = {P_WATER: 0, P_INNER: 1, P_POST_L: 3, P_POST_R: 3, P_CRANK: 3.5, P_DRUM: 3.2, P_BEAM: 4, P_ROPE: 5, P_BUCKET: 6, P_HOOP: 7, P_WALL: 8, P_CAPF: 9,
     P_CAPT: 9}


def polish(img, pc):
    """the separate polish pass, with fresh eyes against Sun Haven's stone pieces at the same game scale (and the wood
    critic's round 1 notes, which hold here: hardware dark with one glint, nothing mirrored, warm lights):
    - the water: one broken glint lane off centre, three runs stepping down to the right (r2: a level pair read as eyes);
    - one glint each on the bucket's two hoops; the crank's grip a lit cap standing toward the viewer (r2: a flat Z);
    - then the melt again (glints kept)."""
    out = img.copy()
    wat = pc.ramps[WATER]
    m = pc.part == P_WATER
    ys, xs = np.nonzero(m & (out[..., 3] > 0))
    if len(ys):
        y = int(np.median(ys))
        bx = int(BUCKET[0])
        # r2/r3: pairs read as eyes; ONE glint, off centre, three px long
        for x0, L, dy in ((bx - 14, 3, 0),):
            for x in range(x0, x0 + L):
                y_ = y + dy
                if m[y_, x]:
                    out[y_, x, :3] = wat[4]
                    pc.glint[y_, x] = True
    iron = pc.ramps[IRON]
    for p in (P_HOOP, P_CRANK):
        mm = (pc.part == p) & (out[..., 3] > 0)
        lab, n = K.components(mm)
        for i in range(1, n + 1):
            ys, xs = np.nonzero(lab == i)
            k = np.argmin(ys * 100 + xs)
            y, x = ys[k], xs[k]
            for dx in range(2):
                if mm[y, x + dx]:
                    out[y, x + dx, :3] = iron[5]
                    pc.glint[y, x + dx] = True
    # the grip's cap (r3: an arrowhead): a round 5x5 disc facing the viewer at the grip's end, ringed in the outline, lit
    # on its upper left with a glint, shaded lower right
    px = int(POST_X[1] + POST_W / 2) + 10
    py = int(DRUM_Y - 2) + 11
    rust = pc.ramps[IRON]
    disc = ['.ooo.',
            'olhbo',
            'obbso',
            'obsso',
            '.ooo.']
    col = {'o': tuple(K.R.OUTLINE), 'l': rust[5], 'h': rust[3], 'b': rust[3], 's': rust[2]}
    for dy, rowc in enumerate(disc):
        for dx, ch in enumerate(rowc):
            if ch == '.':
                continue
            y_, x_ = py + dy - 2, px + dx - 2
            out[y_, x_, :3] = col[ch]
            out[y_, x_, 3] = 255
            pc.mat[y_, x_] = IRON
            pc.glint[y_, x_] = True
    # the bucket's handle (r4): a 2 px rust bail from rim to rim, rising to the rope
    bx, by, bw, bh = BUCKET
    for i in range(int(bw) + 1):
        x = int(round(bx - bw / 2 + i))
        f = (x - bx) / (bw / 2)
        y = int(round(by - 1 - 6 * (1 - f * f)))
        for dy, st in ((0, 3), (1, 2)):
            if 0 <= x < out.shape[1] and out[y + dy, x, 3] == 0 or pc.part[y + dy, x] in (P_INNER, P_WATER, P_CAPT):
                out[y + dy, x, :3] = rust[st]
                out[y + dy, x, 3] = 255
                pc.mat[y + dy, x] = IRON
    # a crisp 2 px highlight along the coping's lit front-left lip (r3, r5): the cap top's front edge, left of centre
    capt = (pc.part == P_CAPT) & (out[..., 3] > 0)
    cap_hi = pc.ramps[CAPM][5]
    capf = pc.part == P_CAPF
    lipm = capt & np.vstack([capf[1:], np.zeros((1, W), bool)])          # cap-top pixels sitting on the cap's face
    lipm |= np.vstack([np.zeros((1, W), bool), lipm[:-1]]) & capt & False
    ys_, xs_ = np.nonzero(lipm & (np.arange(W)[None, :] < CX - 4) & (np.arange(W)[None, :] > CX - RC + 3))
    for y, x in zip(ys_, xs_):
        for dy in (0, -1):
            if capt[y + dy, x]:
                out[y + dy, x, :3] = cap_hi
                pc.glint[y + dy, x] = True
    # the fallen stone's fragment on the ground below the hole (r4)
    xm = getattr(pc, '_fragment', None)
    if xm is not None:
        col = np.nonzero(out[:, xm, 3] > 0)[0]
        yb = int(col.max()) + 1
        st_r = pc.ramps[STONE]
        st_r = pc.ramps[STONE]
        cc = {'o': tuple(K.R.OUTLINE), 'l': st_r[4], 'b': st_r[3], 's': st_r[2]}
        chunks = ((['.ooooo.', 'ollllbo', 'olbbbso', 'obbbsso', '.ooooo.'], 9, 2), (['.ooo.', 'ollbo', 'obsso', '.ooo.'], 19, 4))
        for frag, ox, oy in chunks:                              # r5: front-right, clear of the base, two uneven chunks
            for dy, rowc in enumerate(frag):
                for dx, ch in enumerate(rowc):
                    if ch != '.':
                        y_, x_ = yb + oy + dy - 2, xm + ox + dx
                        if 0 <= y_ < out.shape[0] and 0 <= x_ < out.shape[1]:
                            out[y_, x_, :3] = cc[ch]
                            out[y_, x_, 3] = 255
    out = K.R.melt_clusters(out, 3, mat=pc.mat, protect=pc.glint)
    return K.heavy_foot(out)                     # r4: the silhouette's shadow sides 2 px heavy (the wood KIT RULE)


def build(seed=11, mossy=True):
    con = concept()
    pc = reduce_stage(con, mossy)
    reduced = pc.rgba()
    kit_stage(pc, seed, mossy)
    img = K.finish(pc, z=Z, lit_inner={P_CAPT, P_BEAM, P_BUCKET}, lit_step={WOODM: K.SHADOW, BUCKETM: K.SHADOW, RUST: K.SHADOW})
    img = polish(img, pc)
    return con, reduced, img, pc


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='.')
    ap.add_argument('--seed', type=int, default=11)
    ap.add_argument('--clean', action='store_true')
    a = ap.parse_args()
    con, reduced, img, pc = build(a.seed, mossy=not a.clean)
    name = 'well_clean' if a.clean else 'well'
    K.save(reduced, os.path.join(a.out, name + '_reduced.png'))
    K.save(img, os.path.join(a.out, name + '.png'))
    K.save(K.contact_shadow(img), os.path.join(a.out, name + '_shadow.png'))     # r2: the contact shadow, a ground layer
    K.save(K.row([K.on_bg(reduced, scale=4), K.on_bg(img, scale=4), K.on_bg(img), K.on_bg(K.grey(img))]),
           os.path.join(a.out, name + '_look.png'))
    print('wrote', a.out)
