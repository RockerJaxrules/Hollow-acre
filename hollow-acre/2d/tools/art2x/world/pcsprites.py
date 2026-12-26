"""pcsprites: the postcards' new sprites at the 2x standard, code-drawn like W0's (each lit from the top left in its ramp's
six steps, outlined in its darkest step, every one composed from parts by its own seed: nothing stamped).

birch, dead_tree (bare or burnt), building (a parametric house for the town and Wickham: clapboard, brick, stone or
board walls, a side- or front-gabled roof, windows, a door, a sign, an awning, a chimney, a porch), steeple (standing in
water), rope_bridge, boardwalk, lamp, fountain, stall, well, scarecrow, hay, sign, critters: crow, rabbit, deer, frog,
heron, cat.
"""
import math
import numpy as np
from scipy import ndimage as nd
from wk import Sprite, RAMPS, hx, poly, ellipse, soft_ellipse, hash2, shifted_ramp
import nature2x as N
import pc2x  # noqa: registers the ramps
import house2x  # noqa: registers board, slate, trim, lit, paper


def _rect(x, y, x0, y0, x1, y1):
    return (x >= x0) & (x < x1) & (y >= y0) & (y < y1)


def SP_rect(x, y, x0, y0, x1, y1):
    return (x >= x0) & (x < x1) & (y >= y0) & (y < y1)


def finish(S, lit=4):
    S.outline(lit_step=None)
    return S


# ---------------------------------------------------------------- trees
def birch(seed, H=300):
    """a birch: a slender white trunk with black lenticels and scars, leaning a little, thin limbs, a narrow crown of pale gold
    clumps that lets the trunk show through"""
    rng = np.random.RandomState(seed % (2 ** 31))
    W = 170
    AX, AY = 85, H - 24
    S = Sprite(W, H)
    x, y = S.grid()
    leaf = shifted_ramp('birchleaf', seed, hue=8, val=.08)
    bark = 'birchbark'
    N.blob_shadow(S, AX + 16, AY + 1, 46, 11, a=.45)
    top = 70 + rng.rand() * 40
    lean = (rng.rand() - .5) * .12
    tm = N.trunk(S, AX, AY - 2, top, 5 + rng.rand() * 1.5, 8 + rng.rand() * 2, mat=bark, seed=seed, lean=lean, flare=1.2)
    # lenticels: short dark horizontal marks, and a few black scars where limbs fell
    ys, xs = np.where(tm)
    for k in range(len(xs) // 22):
        j = rng.randint(len(xs))
        yy, xx = ys[j], xs[j]
        ln = 2 + rng.randint(4)
        for d in range(ln):
            S.px(xx + d, yy, bark, 0 if rng.rand() < .6 else 1, lock=False)
    for k in range(2 + rng.randint(2)):
        j = rng.randint(len(xs))
        S.put(ellipse(x, y, xs[j], ys[j], 3, 2) & tm, bark, 0)
    # limbs up into the crown
    for k in range(3 + rng.randint(3)):
        side = -1 if k % 2 else 1
        y0 = top + 20 + rng.rand() * 60
        cx = AX + lean * (AY - y0)
        N.limb(S, [(cx, y0), (cx + side * (14 + rng.rand() * 18), y0 - 26 - rng.rand() * 20), (cx + side * (26 + rng.rand() * 24), y0 - 50 - rng.rand() * 30)],
               3, 1.2, mat=bark)
    # the crown: a few loose clumps, narrow, letting light and the trunk through
    C = []
    ccx = AX + lean * (AY - top)
    for k in range(4 + rng.randint(3)):
        C.append((ccx + (rng.rand() - .5) * 70, top - 20 + rng.rand() * 90, 20 + rng.rand() * 16, 14 + rng.rand() * 10, .05 * (rng.rand() - .5), seed + k))
    crown = ((ccx, top + 20), 60, 70)
    N.crown_clumps(S, sorted(C, key=lambda c: c[1]), leaf, crown, leaf=(4.4, 3.2), gap=5.2)
    N.fill_holes(S, leaf, 2)
    S.outline(lit_step=None)
    return S, (W, H, AX, AY)


def dead_tree(seed, burnt=False, H=300, bone=False):
    """a dead tree: the trunk and its bare limbs, forked and broken; burnt ones charred black with ember-red cracks"""
    rng = np.random.RandomState(seed % (2 ** 31))
    W = 220
    AX, AY = 110, H - 24
    S = Sprite(W, H)
    x, y = S.grid()
    mat = 'char' if burnt else (shifted_ramp('bone', seed, hue=4, val=.08) if bone else shifted_ramp('bark', seed, hue=4, val=.1))
    N.blob_shadow(S, AX + 18, AY + 1, 56, 12, a=.45)
    top = 40 + rng.rand() * 110
    if (burnt or bone) and rng.rand() < .4:
        top += 50 + rng.rand() * 70          # snapped off
    lean = (rng.rand() - .5) * (.3 if bone else .14)
    tm = N.trunk(S, AX, AY - 2, top, 5 + rng.rand() * 4, 11 + rng.rand() * 6, mat=mat, seed=seed, lean=lean, flare=1.5)
    if bone and rng.rand() < .35:            # a second trunk forking from the foot
        side = -1 if rng.rand() < .5 else 1
        N.limb(S, [(AX + side * 4, AY - 20), (AX + side * (20 + rng.rand() * 20), AY - 90), (AX + side * (26 + rng.rand() * 30), top + 40 + rng.rand() * 60)], 6, 2, mat=mat)
    N.bark_texture(S, tm, seed=seed + 1)
    for k in range(1 + rng.randint(6)):
        side = -1 if (k + rng.randint(2)) % 2 else 1
        y0 = top + 10 + rng.rand() * (AY - top) * .45
        cx = AX + lean * (AY - y0)
        a = -math.pi / 2 + side * (.35 + rng.rand() * .7)
        L = 40 + rng.rand() * 50
        p1 = (cx + math.cos(a) * L * .5, y0 + math.sin(a) * L * .5)
        p2 = (cx + math.cos(a) * L, y0 + math.sin(a) * L - rng.rand() * 10)
        N.limb(S, [(cx, y0), p1, p2], 4.5, 1.2, mat=mat)
        if rng.rand() < .6:      # a twig fork off the limb
            b = a + side * (.5 + rng.rand() * .4)
            N.limb(S, [p1, (p1[0] + math.cos(b) * L * .4, p1[1] + math.sin(b) * L * .4)], 2.4, 1, mat=mat)
    if burnt:
        # ember-red seams in the bark at the trunk's foot, a few
        ys, xs = np.where(tm & (y > AY - 70))
        for k in range(len(xs) // 60):
            j = rng.randint(len(xs))
            for d in range(3 + rng.randint(5)):
                S.px(xs[j] + (d % 2), ys[j] - d, 'ember', 2 + (d == 1), lock=True)
    S.outline(lit_step=None)
    return S, (W, H, AX, AY)


def willow(seed):
    """a marsh willow: an oak's build with a drooping, sedge-coloured crown"""
    S, meta = N.oak('willow', seed=seed)
    return S, meta


# ---------------------------------------------------------------- the parametric building
def building(seed, w=360, wall_h=150, roof_h=130, wall='clap', paint='paint', roof='slate', gable='side', windows=2,
             door=True, sign=None, awning=None, chimney=True, porch=False, damage=.3, night=False, shop=False):
    """a town building, 3/4 from the front: the roof the biggest mass (lit on its left plane, quiet in the middle, detail at
    the eaves and ridge), the wall in its material, windows with frames and sills (some lit at night, some curtained),
    a door with its step, and the neglect read from the outline first (a sagging eave, a missing shingle)"""
    rng = np.random.RandomState(seed % (2 ** 31))
    pad = 24
    W = w + pad * 2
    H = wall_h + roof_h + 60
    S = Sprite(W, H)
    x, y = S.grid()
    X0, X1 = pad, pad + w
    EY = roof_h + 20                 # eave line
    WY1 = EY + wall_h                # wall foot
    AX, AY = W // 2, WY1 + 14
    paint = shifted_ramp(paint, seed, hue=8, val=.08) if wall in ('clap', 'board') else paint
    roofm = shifted_ramp(roof, seed + 1, hue=6, val=.06)
    # walls
    wallm = _rect(x, y, X0 + 6, EY, X1 - 6, WY1)
    if wall == 'brick':
        bh = ((y - EY) % 10).astype(int)
        col = ((x + ((y - EY) // 10 % 2) * 12) % 24).astype(int)
        st = np.where(bh == 9, 1, np.where(col == 23, 1, np.where(bh == 0, 4, 3)))
        st = np.where(hash2((x // 24).astype(int), (y // 10).astype(int), seed % 997) > .8, st - 1, st)
        S.put(wallm, 'brick', st)
    elif wall == 'stone':
        bh = ((y - EY) % 16).astype(int)
        col = ((x + ((y - EY) // 16 % 2) * 18) % 36).astype(int)
        st = np.where(bh == 15, 1, np.where(col == 35, 1, np.where(bh <= 1, 4, 3)))
        S.put(wallm, 'stone', st)
    else:
        by = ((y - EY) % 9).astype(int)
        st = np.where(by == 0, 4, np.where(by >= 7, 2, 3))
        st = np.where(by == 8, 1, st)
        S.put(wallm, paint, st)
        # peeled patches showing the grey wood
        for k in range(int(damage * 6)):
            px0, py0 = X0 + 20 + rng.rand() * (w - 80), EY + 10 + rng.rand() * (wall_h - 40)
            m = _rect(x, y, px0, py0, px0 + 20 + rng.rand() * 40, py0 + 9 * (1 + rng.randint(3))) & wallm
            S.put(m, 'board', np.where(by == 0, 4, np.where(by >= 7, 2, 3)))
    # corner boards
    for (c0, c1) in [(X0 + 6, X0 + 13), (X1 - 13, X1 - 6)]:
        S.put(_rect(x, y, c0, EY, c1, WY1), 'trim', np.where(x < c0 + 2, 4, np.where(x >= c1 - 2, 2, 3)))
    # foundation
    S.put(_rect(x, y, X0 + 2, WY1, X1 - 2, WY1 + 12), 'stone', np.where(y < WY1 + 3, 3, 2))
    # windows
    nwin = windows
    slots = [X0 + (i + 1) * w / (nwin + 1 + (1 if door else 0)) for i in range(nwin + (1 if door else 0))]
    door_x = None
    if door:
        di = len(slots) // 2 if not shop else 0
        door_x = slots.pop(di)
    lit_any = []
    for i, cx in enumerate(slots):
        ww, wh = 34 + rng.randint(8), 46 + rng.randint(8)
        wx0, wy0 = int(cx - ww / 2), int(EY + wall_h * .28)
        if shop and i == 0:
            ww, wh = int(w * .32), 62
            wx0 = int(cx - ww / 2)
        frame = _rect(x, y, wx0 - 4, wy0 - 4, wx0 + ww + 4, wy0 + wh + 6)
        S.put(frame, 'trim', np.where(y < wy0 - 2, 4, 3))
        glass = _rect(x, y, wx0, wy0, wx0 + ww, wy0 + wh)
        lit = night and rng.rand() < .6
        if lit:
            S.put(glass, 'lit', np.where(y < wy0 + 6, 4, 3))
            lit_any.append((wx0 + ww / 2, wy0 + wh / 2))
        else:
            S.put(glass, 'glass', np.where((x - wx0) + (y - wy0) * .6 < 12, 3, 1))
            if rng.rand() < .4:
                S.put(glass & (x < wx0 + ww * .35), 'curtain', 3)
        S.put(_rect(x, y, wx0 + ww // 2 - 1, wy0, wx0 + ww // 2 + 2, wy0 + wh), 'trim', 2)
        S.put(_rect(x, y, wx0, wy0 + wh // 2 - 1, wx0 + ww, wy0 + wh // 2 + 2), 'trim', 2)
        S.put(_rect(x, y, wx0 - 6, wy0 + wh + 4, wx0 + ww + 6, wy0 + wh + 9), 'trim', 2)       # the sill
        if rng.rand() < damage * .5:
            S.put(_rect(x, y, wx0 - 2, wy0 + wh * .3, wx0 + ww + 2, wy0 + wh * .3 + 7), 'wood', 3)  # a board across
    if door:
        dw, dh = 40, 74
        dx0 = int(door_x - dw / 2)
        S.put(_rect(x, y, dx0 - 4, WY1 - dh - 4, dx0 + dw + 4, WY1), 'trim', 3)
        S.put(_rect(x, y, dx0, WY1 - dh, dx0 + dw, WY1), 'door', np.where(x < dx0 + 3, 4, np.where(x > dx0 + dw - 4, 2, 3)))
        S.put(_rect(x, y, dx0 + 6, WY1 - dh + 8, dx0 + dw - 6, WY1 - dh + 30), 'door', 2)
        S.put(_rect(x, y, dx0 + dw - 9, WY1 - dh * .5, dx0 + dw - 5, WY1 - dh * .5 + 4), 'iron', 4)
        S.put(_rect(x, y, dx0 - 10, WY1, dx0 + dw + 10, WY1 + 10), 'stone', np.where(y < WY1 + 3, 4, 3))
        if night and rng.rand() < .5:
            lit_any.append((door_x, WY1 - dh))
    # awning over the shop front
    if awning:
        ay0 = int(EY + 18)
        m = _rect(x, y, X0 + 10, ay0, X1 - 10, ay0 + 34)
        stripe = ((x - X0) // 24 % 2) == 0
        S.put(m & stripe, awning, np.where(y < ay0 + 6, 4, 3))
        S.put(m & ~stripe, 'canvas', np.where(y < ay0 + 6, 5, 4))
        S.put(_rect(x, y, X0 + 10, ay0 + 34, X1 - 10, ay0 + 40) & (((x - X0) // 12 % 2) == 0), awning, 2)
    # sign board above the door
    if sign:
        sx0, sy0 = (door_x if door_x else (X0 + X1) / 2) - 70, EY + 6
        S.put(_rect(x, y, sx0, sy0, sx0 + 140, sy0 + 26), 'wood', np.where(y < sy0 + 3, 4, 3))
        S.put(_rect(x, y, sx0 + 8, sy0 + 9, sx0 + 132, sy0 + 17) & (((x - sx0) // 7 % 3) != 2), 'paper', 4)   # letters, as marks
    # the roof
    sag = np.clip((x - X1 + 60) / 60, 0, 1) ** 1.6 * (5 * damage)
    # no ruled ridges: the ridge dips toward its middle where the old timbers have given, and tips a little to one end
    taper = np.clip((EY - y) / max(EY - 22, 1), 0, 1)
    rdip = (2 + 7 * damage + 3 * rng.rand()) * np.sin(np.clip((x - X0) / max(w, 1), 0, 1) * np.pi)
    rtip = (rng.rand() - .5) * 6 * (x - (X0 + X1) / 2) / max(w, 1)
    yy = y - sag - (rdip + rtip) * taper
    if gable == 'side':
        RL, RR = X0 + roof_h * .55, X1 - roof_h * .55
        front = poly(x, yy, [(X0 - 14, EY), (RL, 22), (RR, 22), (X1 + 14, EY)])
        lhip = poly(x, yy, [(X0 - 14, EY), (RL, 22), (X0 + 70, EY)])
        rhip = poly(x, yy, [(RR, 22), (X1 + 14, EY), (X1 - 66, EY)])
        st = np.full(x.shape, 3, np.int8)
        st[lhip] = 4
        st[rhip] = 2
    else:
        mid = (X0 + X1) / 2
        front = poly(x, yy, [(X0 - 14, EY), (mid, 14), (X1 + 14, EY)])
        lhip = poly(x, yy, [(X0 - 14, EY), (mid, 14), (mid, EY)])
        st = np.where(lhip, 4, 2).astype(np.int8)
    course = ((EY - yy) % 11)
    st = np.where(front & (course >= 10), np.maximum(1, st - 1), st)
    jo = front & (((x + ((EY - yy) // 11) * 9) % 26) < 1.2) & ((EY - yy) < 40)
    st = np.where(jo, np.maximum(1, st - 1), st)
    S.put(front, roofm, st)
    S.put(front & (yy > EY - 4), roofm, 1)
    S.put(_rect(x, y, X0 - 14, EY, X1 + 14, EY + 7), 'trim', 2)                       # the fascia
    S.put(_rect(x, y, X0, EY + 7, X1, EY + 13) & wallm, paint if wall in ('clap', 'board') else ('brick' if wall == 'brick' else 'stone'), 1)   # the eave's shadow
    # missing shingles
    for k in range(int(damage * 5)):
        mx, my = X0 + 40 + rng.rand() * (w - 80), 40 + rng.rand() * (roof_h - 40)
        S.put(ellipse(x, y, mx, my, 9, 4) & front, 'board', 2)
    if chimney:
        cx0 = int(X1 - w * (.22 + .1 * rng.rand()))
        S.put(_rect(x, y, cx0, 0, cx0 + 26, 50), 'brick', np.where(x < cx0 + 4, 4, np.where(x > cx0 + 21, 2, 3)))
        S.put(_rect(x, y, cx0 - 3, 0, cx0 + 29, 7), 'stone', 3)
        S.chimney = (cx0 + 13, 0)
    if porch:
        S.put(_rect(x, y, X0 + 20, WY1 - 4, X1 - 20, WY1 + 12), 'wood', np.where(y < WY1, 4, 3))
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(W + 40, 60, W / 2 + 30, 22, w * .55, 20, a=.5), -10, WY1 - 8))
    S.lights = lit_any
    S.under_y = WY1
    return S, (W, H, AX, AY)


# ---------------------------------------------------------------- water and the ways over it
def steeple(seed=0, stain=True):
    """the drowned church's steeple standing out of the lake: a stone tower with a louvred belfry and a slate spire leaning a
    little; the water line high on the tower, a dark stain above it"""
    W, H = 150, 420
    S = Sprite(W, H)
    x, y = S.grid()
    AX, AY = 75, 400
    tx0, tx1 = 40, 110
    lean = .03
    xx = x - (AY - y) * lean
    tower = _rect(xx, y, tx0, 170, tx1, AY)
    bh = ((y - 170) % 14).astype(int)
    col = ((xx + ((y - 170) // 14 % 2) * 12) % 24).astype(int)
    st = np.where(bh == 13, 1, np.where(col == 23, 1, np.where(xx < tx0 + 8, 4, np.where(xx > tx1 - 12, 2, 3))))
    S.put(tower, 'stone', st)
    if stain:
        S.put(tower & (y > AY - 70), 'stone', np.maximum(st - 1, 1))          # the stain the water left
        S.put(tower & (y > AY - 76) & (y < AY - 70), 'moss', 3)
    belfry = _rect(xx, y, tx0 + 14, 190, tx1 - 14, 240)
    S.put(belfry, 'trim', 0)
    for k in range(4):
        S.put(_rect(xx, y, tx0 + 16, 196 + k * 11, tx1 - 16, 200 + k * 11), 'wood', 2)
    spire = poly(xx, y, [(tx0 - 6, 172), (75, 10), (tx1 + 6, 172)])
    S.put(spire, 'slate', np.where(xx < 75, 4, 2))
    S.put(spire & (((172 - y) % 12) < 1.5), 'slate', 1)
    S.put(_rect(xx, y, tx0 - 8, 168, tx1 + 8, 176), 'stone', 3)
    S.put(_rect(xx, y, 73, 0, 78, 16), 'iron', 2)
    S.put(_rect(xx, y, 66, 4, 85, 8), 'iron', 2)
    S.outline(lit_step=None)
    return S, (W, H, AX, AY)


def rope_bridge(length=640, seed=0):
    """a rope bridge seen from above, running up the screen: planks with gaps (some missing), two rope rails sagging
    outward a little, posts at each end with their stakes"""
    W, H = 150, length + 60
    S = Sprite(W, H)
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    cx = W / 2
    t = (y - 30) / length
    sway = 6 * np.sin(np.pi * np.clip(t, 0, 1))
    deck = (np.abs(x - cx - sway) < 34) & (y >= 30) & (y <= 30 + length)
    k = ((y - 30) // 13).astype(int)
    gap = ((y - 30) % 13) >= 10
    missing = hash2(k, np.zeros_like(k), seed) < .07
    plank = deck & ~gap & ~missing
    tone = hash2(k, np.ones_like(k), seed + 1)
    st = np.where(tone > .7, 4, np.where(tone < .2, 2, 3))
    st = np.where(((y - 30) % 13) < 2, np.minimum(st + 1, 5), st)
    S.put(plank, 'wood', st)
    for side in (-1, 1):
        rx = cx + side * (38 + 4 * np.sin(np.pi * np.clip(t, 0, 1))) + sway
        rope = (np.abs(x - rx) < 2.5) & (y >= 22) & (y <= 38 + length)
        S.put(rope, 'rope', np.where(x < rx, 4, 2))
        for py in (22, 22 + length + 10):
            S.put(_rect(x, y, rx - 7 if side < 0 else rx - 6, py - 22, rx + 7, py + 8), 'wood', 3)
            S.put(_rect(x, y, rx - 7, py - 22, rx - 3, py + 8), 'wood', 4)
        # the hangers: short ropes from the rail to every third plank
        for kk in range(0, length // 13, 3):
            yy0 = 30 + kk * 13 + 5
            S.put(_rect(x, y, min(rx, cx + side * 34 + 6), yy0, max(rx, cx + side * 34 + 6), yy0 + 2), 'rope', 2)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 10)


def boardwalk_decal(pts, width=64, seed=0, W=2560, H=1536):
    """planks laid across a path over the marsh, on posts; returns an RGBA layer for the ground and the post positions"""
    import pc2x as P
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    d = P.seg_dist(xs, ys, pts)
    m = d < width / 2
    out = np.zeros((H, W, 4), np.uint8)
    R = np.array(RAMPS['wood'], np.uint8)
    # planks run across the walk: their index along it from the distance along the polyline
    along = np.zeros((H, W), np.float32)
    acc = 0
    best = np.full((H, W), 1e9)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        vx, vy = x1 - x0, y1 - y0
        L = math.hypot(vx, vy)
        t = np.clip(((xs - x0) * vx + (ys - y0) * vy) / (L * L), 0, 1)
        dd = np.hypot(xs - (x0 + t * vx), ys - (y0 + t * vy))
        sel = dd < best
        along[sel] = acc + t[sel] * L
        best = np.minimum(best, dd)
        acc += L
    k = (along // 14).astype(int)
    gap = (along % 14) >= 11.5
    tone = hash2(k, np.zeros_like(k), seed)
    st = np.where(tone > .75, 4, np.where(tone < .25, 2, 3))
    st = np.where((along % 14) < 2, np.minimum(st + 1, 5), st)
    broken = hash2(k, np.ones_like(k), seed + 1) < .05
    pl = m & ~gap & ~broken
    out[pl, :3] = R[st[pl]]
    out[pl, 3] = 255
    edge = pl & (d > width / 2 - 2.5)
    out[edge, :3] = R[1]
    gp = m & (gap | broken)
    out[gp, :3] = (12, 16, 16)
    out[gp, 3] = 200
    posts = []
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        for tt in np.arange(0, L, 90):
            for side in (-1, 1):
                px = x0 + (x1 - x0) * tt / L + side * (-(y1 - y0) / L) * (width / 2 + 2)
                py = y0 + (y1 - y0) * tt / L + side * ((x1 - x0) / L) * (width / 2 + 2)
                posts.append((px, py))
    return out, posts


def post_sprite(seed, h=40):
    S = Sprite(14, h + 8)
    x, y = S.grid()
    S.put(_rect(x, y, 2, 2, 12, h + 4), 'wood', np.where(x < 5, 4, np.where(x > 9, 2, 3)))
    S.put(_rect(x, y, 2, 2, 12, 6), 'wood', 5)
    S.outline(lit_step=None)
    return S, (14, h + 8, 7, h + 4)


# ---------------------------------------------------------------- the town's things
def lamp(seed=0, lit=False):
    W, H = 40, 170
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(_rect(x, y, 17, 40, 23, 160), 'iron', np.where(x < 19, 4, 2))
    S.put(_rect(x, y, 12, 154, 28, 164), 'iron', 3)
    S.put(_rect(x, y, 9, 12, 31, 42), 'iron', 2)
    S.put(_rect(x, y, 12, 16, 28, 38), 'lit' if lit else 'glass', 4 if lit else 2)
    S.put(poly(x, y, [(6, 14), (20, 0), (34, 14)]), 'iron', np.where(x < 20, 4, 2))
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(40, 14, 22, 7, 14, 5, a=.4), 0, 156))
    return S, (W, H, 20, 162)


def fountain(seed=0, dry=True):
    """the square's fountain, long dry: a round stone basin with a skin of rainwater, a broken figure on a column"""
    W, H = 300, 260
    S = Sprite(W, H)
    x, y = S.grid()
    cx, cy = 150, 190
    outer = ellipse(x, y, cx, cy, 136, 58)
    rimtop = ellipse(x, y, cx, cy - 10, 136, 56)
    inner = ellipse(x, y, cx, cy - 12, 112, 42)
    S.put(outer & (y > cy - 10), 'stone', np.where(x < cx - 80, 3, 2))
    S.put(rimtop, 'stone', np.where((y < cy - 40) | (x < cx - 100), 4, 3))
    if dry:      # long dry: a cracked stone floor, drifts of dead leaves, one puddle of rain in its lowest corner
        S.put(inner, 'stone', np.where(y < cy - 34, 1, 2))
        S.put(inner & (np.abs(((x - cx) * .7 + (y - cy) * 2) % 37) < 1.2), 'stone', 0)
        lv = inner & (hash2((x // 3).astype(int), (y // 2).astype(int), 7) > .8) & (y > cy - 30)
        S.put(lv & ((x // 3) % 3 == 0), 'pumpkin', 2)
        S.put(lv & ((x // 3) % 3 == 1), 'straw', 3)
        S.put(lv & ((x // 3) % 3 == 2), 'cloth', 3)
        S.put(ellipse(x, y, cx + 50, cy - 6, 22, 7) & inner, 'water', 2)
    else:
        S.put(inner, 'water', 2)
        S.put(inner & (y < cy - 36), 'water', 1)
    S.put(inner & (hash2((x // 4).astype(int), (y // 3).astype(int), 7) > .9), 'moss', 3)
    col = _rect(x, y, cx - 16, 70, cx + 16, cy - 20)
    S.put(col, 'stone', np.where(x < cx - 8, 4, np.where(x > cx + 8, 2, 3)))
    S.put(_rect(x, y, cx - 24, 62, cx + 24, 76), 'stone', 4)
    body = poly(x, y, [(cx - 14, 62), (cx - 18, 28), (cx - 6, 14), (cx + 8, 18), (cx + 12, 40), (cx + 16, 62)])
    S.put(body, 'stone', np.where(x < cx - 4, 4, 2))
    S.put(ellipse(x, y, cx - 4, 10, 9, 8) & (x < cx + 1), 'stone', 4)     # the head, half of it gone
    S.put(_rect(x, y, cx - 12, 60, cx + 14, 64) & (hash2(x.astype(int), y.astype(int), 3) > .5), 'moss', 3)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(W + 20, 70, (W + 20) / 2 + 12, 34, 140, 26, a=.45), -10, cy - 6))
    return S, (W, H, cx, cy + 50)


def stall(seed, cloth='curtain'):
    W, H = 200, 190
    S = Sprite(W, H)
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    S.put(_rect(x, y, 22, 60, 30, 176), 'wood', 3)
    S.put(_rect(x, y, 170, 60, 178, 176), 'wood', 2)
    S.put(_rect(x, y, 14, 112, 186, 136), 'wood', np.where(y < 116, 4, 3))
    S.put(_rect(x, y, 14, 136, 186, 160), 'wood', 2)
    aw = poly(x, y, [(4, 64), (20, 18), (180, 18), (196, 64)])
    stripe = ((x // 22) % 2) == 0
    S.put(aw & stripe, cloth, np.where(y < 30, 4, 3))
    S.put(aw & ~stripe, 'canvas', np.where(y < 30, 5, 4))
    for k in range(5):
        cx = 30 + k * 32 + rng.rand() * 8
        S.put(ellipse(x, y, cx, 104, 12, 9), ['pumpkin', 'apple', 'turnip', 'pumpkin', 'apple'][k], np.where(y < 100, 4, 3))
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(W + 20, 40, W / 2 + 14, 16, 96, 12, a=.45), -4, 160))
    return S, (W, H, 100, 172)


def bench(seed=0):
    W, H = 150, 70
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(_rect(x, y, 8, 10, 142, 24), 'wood', np.where(y < 13, 4, 3))
    S.put(_rect(x, y, 8, 30, 142, 44), 'wood', np.where(y < 33, 4, 3))
    S.put(_rect(x, y, 14, 24, 22, 64), 'iron', 2)
    S.put(_rect(x, y, 128, 24, 136, 64), 'iron', 2)
    S.outline(lit_step=None)
    return S, (W, H, 75, 62)


def well(seed=0):
    W, H = 140, 170
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(ellipse(x, y, 70, 130, 56, 26), 'stone', 3)
    S.put(_rect(x, y, 14, 120, 126, 156) & (ellipse(x, y, 70, 140, 56, 26) | (y < 140)), 'stone', np.where(x < 40, 4, 2))
    S.put(ellipse(x, y, 70, 124, 40, 16), 'water', 0)
    S.put(_rect(x, y, 18, 30, 26, 128), 'wood', 3)
    S.put(_rect(x, y, 114, 30, 122, 128), 'wood', 2)
    S.put(poly(x, y, [(6, 40), (70, 4), (134, 40), (126, 46), (70, 16), (14, 46)]), 'roof', np.where(x < 70, 4, 2))
    S.put(_rect(x, y, 66, 40, 72, 96), 'rope', 3)
    S.put(_rect(x, y, 58, 92, 80, 108), 'wood', 3)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(160, 40, 86, 18, 64, 12, a=.45), -8, 138))
    return S, (W, H, 70, 156)


def scarecrow(seed=0):
    W, H = 120, 200
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(_rect(x, y, 57, 30, 63, 194), 'wood', 3)
    S.put(_rect(x, y, 14, 70, 106, 76), 'wood', 3)
    coat = poly(x, y, [(34, 66), (86, 66), (92, 140), (28, 140)])
    S.put(coat, 'cloth', np.where(x < 52, 4, 2))
    S.put(_rect(x, y, 14, 70, 34, 96), 'cloth', 3)
    S.put(_rect(x, y, 86, 70, 106, 96), 'cloth', 2)
    S.put(ellipse(x, y, 60, 46, 18, 20), 'straw', np.where(x < 56, 4, 3))
    S.put(poly(x, y, [(30, 32), (60, 6), (90, 32)]), 'wood', np.where(x < 60, 3, 2))
    S.put(_rect(x, y, 51, 42, 55, 46), 'straw', 0)
    S.put(_rect(x, y, 65, 42, 69, 46), 'straw', 0)
    for k in range(6):
        S.put(_rect(x, y, 28 + k * 11, 140, 31 + k * 11, 150 + (k % 3) * 4), 'straw', 3)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(120, 30, 70, 12, 36, 8, a=.4), 0, 182))
    return S, (W, H, 60, 192)


def hay(seed=0):
    W, H = 110, 80
    S = Sprite(W, H)
    x, y = S.grid()
    m = ellipse(x, y, 55, 44, 50, 30)
    S.put(m, 'straw', np.where(y < 32, 5, np.where(y < 48, 4, 3)))
    S.put(m & (((x + y * .3) % 9) < 1.5), 'straw', 2)
    S.put(m & (np.abs(x - 40) < 3), 'rope', 2)
    S.put(m & (np.abs(x - 72) < 3), 'rope', 2)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(130, 30, 66, 12, 54, 9, a=.45), -6, 62))
    return S, (W, H, 55, 74)


# ---------------------------------------------------------------- critters (the life)
def crow(seed=0, pose='perch'):
    """a crow: a black body with a cold blue sheen on the back, a heavy beak; perched, or flying (wings up or down)"""
    W, H = 60, 46
    S = Sprite(W, H)
    x, y = S.grid()
    if pose == 'perch':
        body = ellipse(x, y, 30, 26, 14, 10)
        S.put(body, 'feather', np.where(y < 22, 4, 2))
        S.put(poly(x, y, [(38, 24), (54, 34), (50, 38), (34, 32)]), 'feather', 1)        # tail
        S.put(ellipse(x, y, 18, 18, 8, 7), 'feather', 3)                                # head
        S.put(poly(x, y, [(11, 17), (2, 20), (11, 21)]), 'iron', 4)                     # beak
        S.px(16, 16, 'paper', 5)
        S.put(_rect(x, y, 26, 34, 28, 42) | _rect(x, y, 32, 34, 34, 42), 'iron', 1)
    else:
        up = pose == 'up'
        S.put(ellipse(x, y, 30, 26, 12, 6), 'feather', 3)
        wing = poly(x, y, [(22, 24), (4, 6 if up else 40), (30, 22)]) | poly(x, y, [(34, 24), (56, 4 if up else 40), (30, 22)])
        S.put(wing, 'feather', 2)
        S.put(ellipse(x, y, 18, 26, 5, 4), 'feather', 4)
        S.put(poly(x, y, [(13, 25), (6, 27), (13, 28)]), 'iron', 4)
    S.outline(lit_step=None)
    return S, (W, H, 30, 42)


def rabbit(seed=0):
    W, H = 50, 44
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(ellipse(x, y, 28, 30, 15, 10), 'fur', np.where(y < 26, 4, 3))
    S.put(ellipse(x, y, 16, 22, 8, 7), 'fur', 4)
    S.put(ellipse(x, y, 16, 10, 3, 8), 'fur', 3)
    S.put(ellipse(x, y, 21, 11, 3, 8), 'fur', 2)
    S.put(ellipse(x, y, 42, 29, 4, 4), 'paper', 5)      # the white tail
    S.px(13, 21, 'iron', 0)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(50, 14, 27, 7, 16, 4, a=.4), 0, 34))
    return S, (W, H, 26, 40)


def deer(seed=0, pose='stand', flip=False):
    """a deer, three poses (standing alert, grazing with its head down, walking), each from its own seed: its size and coat
    tone vary. Seen from the side; never flipped by mirroring the light: a deer facing right is drawn facing right"""
    rng = np.random.RandomState(seed)
    W, H = 150, 150
    S = Sprite(W, H)
    x, y = S.grid()
    if flip:
        x = W - x
    k = .92 + .16 * rng.rand()
    mat = shifted_ramp('deer', seed, hue=6, val=.1)
    body = poly(x, y, [(42, 64), (70, 58), (104, 60), (118, 68), (116, 84), (104, 92), (74, 92), (48, 92), (36, 80)])
    S.put(body, mat, np.where(y < 66, 4, np.where(y > 84, 2, 3)))
    S.put(body & (y > 86), 'paper', 3)                              # the pale belly
    if pose == 'graze':
        S.put(poly(x, y, [(38, 70), (52, 66), (40, 104), (30, 116), (22, 110), (30, 96)]), mat, 3)
        S.put(poly(x, y, [(22, 106), (32, 108), (28, 126), (18, 128), (14, 120)]), mat, 4)    # the head, muzzle to the grass
        S.put(ellipse(x, y, 36, 104, 3, 6) | ellipse(x, y, 30, 100, 3, 6), mat, 2)          # ears
        S.px(int(W - 25 if flip else 25), 112, 'iron', 0)
        legs = [(46, 0), (58, 0)]
    else:
        lift = -6 if pose == 'alert' else 0
        S.put(poly(x, y, [(40, 72), (34, 40 + lift), (46, 34 + lift), (58, 68)]), mat, 3)    # the neck, thick at the chest
        S.put(ellipse(x, y, 38, 34 + lift, 10, 8), mat, 4)                                   # the skull
        S.put(poly(x, y, [(32, 30 + lift), (14, 36 + lift), (16, 42 + lift), (34, 42 + lift)]), mat, 4)   # the muzzle
        S.put(ellipse(x, y, 15, 38 + lift, 2, 2), 'iron', 0)                                 # the nose
        S.put(poly(x, y, [(42, 28 + lift), (50, 14 + lift), (52, 26 + lift)]) | poly(x, y, [(36, 26 + lift), (40, 12 + lift), (44, 24 + lift)]), mat, 2)
        S.px(int(W - 30 if flip else 30), int(32 + lift), 'iron', 0)
        legs = [(44, 0), (56, 0)]
    for i, (lx, _) in enumerate(legs):                                     # forelegs: straight, a knee, a slim cannon
        dx = (5 if i else -5) if pose == 'walk' else 0
        S.put(poly(x, y, [(lx - 2, 86), (lx + 7, 86), (lx + 5, 112), (lx + 4 + dx, 136), (lx + 1 + dx, 136), (lx, 112)]), mat, 2 if i else 3)
        S.put(SP_rect(x, y, lx + dx, 134, lx + 5 + dx, 140), 'iron', 1)
    for i, hx_ in enumerate((96, 106)):                                  # hind legs: a wide thigh, the hock bent back
        dx = (-5 if i else 5) if pose == 'walk' else 0
        S.put(poly(x, y, [(hx_ - 6, 78), (hx_ + 10, 78), (hx_ + 8, 100), (hx_ + 6, 112), (hx_ + 2 + dx, 136), (hx_ - 1 + dx, 136), (hx_ + 1, 112), (hx_ - 4, 96)]), mat, 2 if i else 3)
        S.put(SP_rect(x, y, hx_ - 1 + dx, 134, hx_ + 4 + dx, 140), 'iron', 1)
    S.put(ellipse(x, y, 118, 68, 5, 6), 'paper', 5)              # the white tail
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(160, 30, 84, 14, 52, 8, a=.4), -6, 126))
    return S, (W, H, 76, 138)


def heron(seed=0, pose='stand'):
    """a grey heron standing in the shallows: long legs, a body like a tilted teardrop, the neck folded in an S, a dagger
    beak, the black crest and the dark wing edge"""
    W, H = 110, 200
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(poly(x, y, [(40, 92), (66, 82), (92, 104), (88, 124), (60, 132), (42, 116)]), 'heron', np.where(y < 100, 4, 3))   # body
    S.put(poly(x, y, [(56, 96), (94, 108), (100, 132), (80, 128)]), 'heron', 2)                                             # the wing
    S.put(poly(x, y, [(84, 120), (104, 136), (98, 140), (80, 128)]), 'feather', 2)                                         # its dark edge
    neck = poly(x, y, [(46, 96), (34, 76), (44, 58), (40, 44), (48, 40), (54, 58), (44, 76), (54, 92)])
    S.put(neck, 'heron', 5)
    S.put(ellipse(x, y, 44, 38, 8, 6), 'heron', 5)
    S.put(poly(x, y, [(38, 36), (6, 42), (38, 41)]), 'straw', 3)                                                            # the beak
    S.put(poly(x, y, [(46, 34), (66, 30), (50, 38)]), 'feather', 1)                                                         # the crest
    S.px(40, 37, 'iron', 0)
    S.put(SP_rect(x, y, 56, 130, 59, 190) | SP_rect(x, y, 66, 130, 69, 188), 'straw', 1)
    S.outline(lit_step=None)
    return S, (W, H, 62, 190)


def watcher(seed=0, h=230):
    """something standing where you aren't looking: too tall, too thin, its shoulders hunched up round a small head that
    tips to one side, arms hanging past its knees, a long coat to the ground. Its face is a pale smudge with two dark
    hollows, the one part of it that catches any light. Placed half behind a trunk, never in a row of lamps."""
    rng = np.random.RandomState(seed)
    W = 76
    S = Sprite(W, h + 10)
    x, y = S.grid()
    tilt = (rng.rand() - .5) * .35
    cx = 38
    coat = poly(x, y, [(cx - 9, 44), (cx + 9, 44), (cx + 13, 120), (cx + 15, h), (cx - 15, h), (cx - 13, 120)])
    S.put(coat, 'feather', np.where(x < cx - 6, 2, 1))
    S.put(coat & (np.abs(x - cx - 1) < 1), 'feather', 0)
    sh = poly(x, y, [(cx - 16, 52), (cx - 6, 36), (cx + 6, 36), (cx + 16, 52), (cx + 12, 58), (cx - 12, 58)])    # hunched shoulders
    S.put(sh, 'feather', np.where(x < cx, 2, 1))
    for sgn in (-1, 1):                                                                                        # arms past the knees
        S.put(poly(x, y, [(cx + sgn * 14, 52), (cx + sgn * 17, 54), (cx + sgn * 16, 176), (cx + sgn * 12, 176)]), 'feather', 1)
        S.put(poly(x, y, [(cx + sgn * 12, 176), (cx + sgn * 17, 176), (cx + sgn * 18, 192), (cx + sgn * 14, 194), (cx + sgn * 12, 186)]), 'linen', 3)
    hx_, hy_ = cx + tilt * 30, 26
    face = ((x - hx_) / 9) ** 2 + ((y - hy_) / 12) ** 2 <= 1
    S.put(face, 'linen', np.where(x < hx_ - 2, 5, 4))
    for ex in (-3.5, 3.5):
        S.put(ellipse(x, y, hx_ + ex + tilt * 4, hy_ - 1 + ex * tilt, 1.8, 2.4), 'feather', 0)
    S.put(R_hair(x, y, hx_, hy_), 'feather', 1)
    S.outline(lit_step=None)
    S.eyes = [(int(hx_ - 3.5), int(hy_ - 1)), (int(hx_ + 3.5), int(hy_ - 1))]
    return S, (W, h + 10, cx, h + 2)


def R_hair(x, y, hx_, hy_):
    """lank dark hair over the top and sides of the head, the face showing through"""
    top = ((x - hx_) / 10.5) ** 2 + ((y - hy_ + 4) / 11) ** 2 <= 1
    face = ((x - hx_) / 7) ** 2 + ((y - hy_ - 3) / 9) ** 2 <= 1
    return top & ~face


def frog(seed=0):
    W, H = 30, 22
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(ellipse(x, y, 15, 13, 10, 7), 'moss', np.where(y < 11, 4, 3))
    S.put(ellipse(x, y, 10, 7, 3, 3) | ellipse(x, y, 20, 7, 3, 3), 'moss', 4)
    S.px(10, 7, 'iron', 0)
    S.px(20, 7, 'iron', 0)
    S.outline(lit_step=None)
    return S, (W, H, 15, 20)


def _heron_old(seed=0):
    W, H = 90, 160
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(ellipse(x, y, 50, 80, 20, 26), 'heron', np.where(x < 46, 4, 2))
    S.put(poly(x, y, [(40, 60), (34, 30), (40, 26), (46, 56)]), 'heron', 4)
    S.put(ellipse(x, y, 38, 24, 8, 7), 'heron', 5)
    S.put(poly(x, y, [(31, 22), (6, 26), (31, 26)]), 'straw', 3)
    S.put(_rect(x, y, 34, 18, 46, 21), 'feather', 1)
    S.put(_rect(x, y, 46, 104, 49, 152) | _rect(x, y, 54, 104, 57, 150), 'straw', 1)
    S.outline(lit_step=None)
    return S, (W, H, 50, 152)


def cat(seed=0):
    W, H = 50, 40
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(ellipse(x, y, 26, 26, 14, 9), 'feather', np.where(y < 22, 4, 2))
    S.put(ellipse(x, y, 13, 18, 7, 7), 'feather', 3)
    S.put(poly(x, y, [(7, 13), (9, 5), (12, 12)]) | poly(x, y, [(14, 12), (17, 5), (19, 13)]), 'feather', 3)
    S.put(poly(x, y, [(38, 28), (48, 14), (46, 12), (36, 26)]), 'feather', 2)
    S.px(10, 17, 'lit', 4)
    S.px(15, 17, 'lit', 4)
    S.outline(lit_step=None)
    return S, (W, H, 26, 35)


def sign(seed=0):
    W, H = 110, 120
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(_rect(x, y, 51, 20, 59, 114), 'wood', 3)
    S.put(poly(x, y, [(8, 22), (86, 18), (100, 32), (86, 46), (8, 44)]), 'wood', np.where(y < 26, 4, 3))
    S.put(poly(x, y, [(14, 52), (92, 56), (92, 74), (14, 72), (2, 62)]), 'wood', np.where(y < 58, 4, 2))
    S.put(_rect(x, y, 16, 29, 76, 34) & (((x - 16) // 6 % 3) != 2), 'paper', 3)
    S.put(_rect(x, y, 22, 61, 84, 66) & (((x - 22) // 6 % 3) != 2), 'paper', 3)
    S.outline(lit_step=None)
    return S, (W, H, 55, 112)


def log(seed=0, L=None):
    """a fallen log lying across the view: bark in rough vertical plates lit on top, a pale cut end with rings, moss on
    the top, a broken stub of a branch; its own length and girth"""
    rng = np.random.RandomState(seed)
    L = L or int(120 + rng.rand() * 120)
    r = int(14 + rng.rand() * 8)
    W, H = L + 30, 2 * r + 20
    S = Sprite(W, H)
    x, y = S.grid()
    cy = H - r - 8
    body = (np.abs(y - cy) <= r) & (x > 8) & (x < L + 8)
    v = (y - cy) / r
    st = np.where(v < -.55, 4, np.where(v < .1, 3, np.where(v < .6, 2, 1)))
    plates = (((x + (hash2(np.floor(y / 5).astype(int), np.zeros_like(y, dtype=int), seed) * 9)) % 11) < 1.4)
    st = np.where(plates & (v > -.6), np.maximum(st - 1, 1), st)
    bark = shifted_ramp('bark', seed, hue=5, val=.1)
    S.put(body, bark, st)
    end = ((x - L - 8) / (r * .45)) ** 2 + ((y - cy) / r) ** 2 <= 1
    S.put(end, 'wood', np.where(np.hypot((x - L - 8) / .45, y - cy) % 6 < 1.5, 3, 4))
    moss = body & (v < -.4) & (hash2((x // 4).astype(int), (y // 3).astype(int), seed + 1) > .45) & (x > 20 + rng.rand() * 40) & (x < L * .7)
    S.put(moss, 'moss', 4)
    bx = int(20 + rng.rand() * (L - 60))
    S.put(poly(x, y, [(bx, cy - r + 2), (bx + 8, cy - r - 12), (bx + 14, cy - r - 10), (bx + 10, cy - r + 2)]), bark, 3)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(W + 10, 30, W / 2 + 8, 14, L * .55, 9, a=.45), -5, H - 22))
    return S, (W, H, W // 2, H - 6)
