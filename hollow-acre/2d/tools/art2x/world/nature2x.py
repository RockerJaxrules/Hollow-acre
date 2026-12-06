"""nature2x: trees, bushes, rocks, ore and the woods' edge for the 2x world (W0 style sample).

Foliage is built the way the lessons say crowns read (LESSONS "Trees and foliage", METHOD "bundle method"): a flat dark
mass behind, then leaf clumps stacked back to front, each one a lit volume (top left) made of drawn leaves, so the borders
between light and shade are leaf shapes, not smooth bands, and the silhouette is notched by the leaves themselves. Back
clumps sit a step darker; the deepest step only along the crown's underside. Trunks are lit cylinders with bark grooves, a
knot and a root flare, reaching up into the crown and down into their shadow.
"""
import math
import numpy as np
from wk import Sprite, ell_normal, bright, step_of, ellipse, poly, soft_ellipse, LIGHT, hash2
from scipy import ndimage as nd


# ---------------------------------------------------------------- leaves and clumps
def clump(S, cx, cy, rx, ry, mat, bias=0.0, seed=0, leaf=(6.4, 4.4), gap=7.0, under=0.10, hi=True, tilt=0.30,
          clip=None, crown=None, wc=0.55, amp=0.16):
    """one leaf clump: leaves on a jittered lattice inside an ellipse, drawn top to bottom. The light is the crown's volume
    (wc) blended with the clump's own dome; each leaf only nudges it (amp), so leaf shapes show where the light changes step
    (the borders) and the middles stay quiet. Returns the clump's mask."""
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    pts = []
    rows = int((2 * ry) / (gap * .78)) + 3
    for j in range(rows):
        yy = cy - ry - gap * .3 + j * gap * .78
        off = (j % 2) * gap * .5
        cols = int(2 * rx / gap) + 3
        for i in range(cols):
            xx = cx - rx - gap * .5 + i * gap + off + (rng.rand() - .5) * gap * .6
            y2 = yy + (rng.rand() - .5) * gap * .5
            if ((xx - cx) / (rx - leaf[0] * .35)) ** 2 + ((y2 - cy) / (ry - leaf[1] * .35)) ** 2 <= 1.0:
                pts.append((xx, y2, rng.rand()))
    pts.sort(key=lambda p: p[1])
    n, _ = ell_normal(x, y, cx - rx * .08, cy - ry * .12, rx * 1.15, ry * 1.2)
    cb = bright(n) - under * np.clip((y - cy) / ry, 0, 1) ** 1.5
    if crown is not None:
        ccx, ccy, crx, cry = crown
        n2, _ = ell_normal(x, y, ccx, ccy, crx * 1.1, cry * 1.15)
        cb = wc * (bright(n2) - .25 * np.clip((y - ccy) / cry, 0, 1) ** 1.4) + (1 - wc) * cb
    cb = cb + bias
    M = np.zeros((S.h, S.w), bool)
    B = np.zeros((S.h, S.w))
    for (lx, ly, r) in pts:
        a = (r - .5) * tilt + (0.45 if lx > cx else -0.45)
        lw, lh = leaf[0] * (.8 + .4 * r), leaf[1] * (.8 + .4 * hash2(int(lx), int(ly), 3))
        x0, x1 = int(max(0, lx - lw - 2)), int(min(S.w, lx + lw + 3))
        y0, y1 = int(max(0, ly - lh - 2)), int(min(S.h, ly + lh + 4))
        if x0 >= x1 or y0 >= y1:
            continue
        sx, sy = x[y0:y1, x0:x1], y[y0:y1, x0:x1]
        c, s_ = math.cos(a), math.sin(a)
        u, v = (sx - lx) * c + (sy - ly) * s_, -(sx - lx) * s_ + (sy - ly) * c
        # a leaf: an oval, its lower half drawn to a point (the tip hangs down and out)
        vv = np.where(v > 0, v * (1 + .5 * np.abs(u) / lw), v)
        m = (u / lw) ** 2 + (vv / lh) ** 2 <= 1
        if clip is not None:
            m &= clip[y0:y1, x0:x1]
        if not m.any():
            continue
        zz = np.sqrt(np.clip(1 - (u / lw) ** 2 - (v / lh) ** 2, 0, 1))
        ln = np.stack([u / lw * .8, v / lh * .9, zz + .35], -1)
        ln /= np.linalg.norm(ln, axis=-1, keepdims=True)
        lb = ln @ LIGHT - .55
        blk = cb[y0:y1, x0:x1] + amp * lb * 2
        B[y0:y1, x0:x1][m] = blk[m]
        M[y0:y1, x0:x1] |= m
    # leaves never leave pinholes: a hole inside the clump takes the clump's own light
    Mf = nd.binary_fill_holes(M)
    if clip is not None:
        Mf &= clip
    hole = Mf & ~M
    B[hole] = cb[hole]
    M = Mf
    st = step_of(B)
    if not hi:
        st = np.minimum(st, 4)
    S.put(M, mat, st)
    return M


def trunk(S, base_x, base_y, top_y, r_top, r_base, mat='bark', seed=1, lean=0.0, flare=1.0):
    """a lit trunk: a cylinder that widens into a root flare, with bark grooves, a knot and roots"""
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    t = np.clip((y - top_y) / max(1, base_y - top_y), 0, 1)
    cxl = base_x + lean * (1 - t) * (base_y - top_y)
    r = r_top + (r_base - r_top) * t ** 3 * flare + (r_base - r_top) * .25 * t
    m = (np.abs(x - cxl) <= r) & (y >= top_y) & (y <= base_y)
    u = np.clip((x - cxl) / np.maximum(r, 1), -1, 1)
    n = np.stack([u, np.zeros_like(u) - .15, np.sqrt(np.clip(1 - u * u, 0, 1))], -1)
    b = bright(n) + .02
    st = step_of(b)
    # bark grooves: long vertical dark runs that wander, one step down; the lit side gets a few light ridges
    for g in range(9):
        gx = (rng.rand() - .5) * 1.6
        y0 = top_y + rng.rand() * (base_y - top_y) * .5
        ln = (base_y - top_y) * (.35 + rng.rand() * .55)
        for yy in range(int(y0), int(min(base_y - 2, y0 + ln))):
            tt = (yy - top_y) / max(1, base_y - top_y)
            rr = r_top + (r_base - r_top) * tt ** 3 * flare + (r_base - r_top) * .25 * tt
            cx_ = base_x + lean * (1 - tt) * (base_y - top_y)
            xx = int(round(cx_ + gx * rr * .8 + math.sin(yy * .21 + g) * .9))
            if 0 <= xx < S.w and m[yy, xx]:
                st[yy, xx] = max(1, st[yy, xx] - 1)
                if gx < -.1 and xx + 1 < S.w and m[yy, xx + 1] and st[yy, xx + 1] >= 3:
                    st[yy, xx + 1] = min(5, st[yy, xx + 1] + (1 if rng.rand() < .5 else 0))
    S.put(m, mat, st)
    return m


def blob_shadow(S, cx, cy, rx, ry, a=.55):
    S.under.append((soft_ellipse(S.w, S.h, cx, cy, rx, ry, a=a), 0, 0))


def limb(S, pts, w0, w1, mat='bark', clip=None, lit=True):
    """a tapered limb along a polyline, shaded as a tube lit from the top left"""
    x, y = S.grid()
    tot = sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))
    acc = 0
    M = np.zeros((S.h, S.w), bool)
    ST = np.zeros((S.h, S.w), np.int8)
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        L = math.hypot(x1 - x0, y1 - y0) or 1
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        sd = (x - x0) * uy - (y - y0) * ux
        t = ((x - x0) * ux + (y - y0) * uy)
        tt = (acc + np.clip(t, 0, L)) / tot
        w = w0 + (w1 - w0) * tt
        m = (np.abs(sd) <= w) & (t >= -w * .7) & (t <= L + w * .7)
        nx, ny = uy * np.clip(sd / np.maximum(w, .5), -1, 1), -ux * np.clip(sd / np.maximum(w, .5), -1, 1)
        nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1))
        b = np.stack([nx, ny, nz], -1) @ LIGHT
        st = step_of(b + .05)
        if not lit:
            st = np.minimum(st, 3)
        ST[m] = st[m]
        M |= m
        acc += L
    if clip is not None:
        M &= clip
    S.put(M, mat, ST)
    return M


def bark_texture(S, m, seed=0, cx=None, r=None, top=0, base=1):
    """long bark grooves (a step down) with a lit ridge beside each on the light side; a few plates broken across"""
    rng = np.random.RandomState(seed)
    ys, xs = np.where(m)
    if not len(xs):
        return
    x0, x1 = xs.min(), xs.max()
    for g in range(int((x1 - x0) / 4.2)):
        gx = x0 + 2 + g * 4.2 + rng.rand() * 1.5
        ya = ys.min() + rng.rand() * (ys.max() - ys.min()) * .35
        yb = ya + (ys.max() - ys.min()) * (.4 + rng.rand() * .6)
        ph = rng.rand() * 6
        for yy in range(int(ya), int(yb)):
            xx = int(round(gx + math.sin(yy * .19 + ph) * 1.1 + (yy - ya) * .02 * (gx - (x0 + x1) / 2) / 6))
            if 0 <= xx < S.w and 0 <= yy < S.h and m[yy, xx]:
                S.st[yy, xx] = max(1, S.st[yy, xx] - 1)
                if xx + 1 < S.w and m[yy, xx + 1] and xx < (x0 + x1) / 2 + 2:
                    S.st[yy, xx + 1] = min(4, S.st[yy, xx + 1] + 1) if S.st[yy, xx + 1] >= 3 else S.st[yy, xx + 1]


def crown_clumps(S, C, mat, crown, bias=0.0, wc=0.40, contour=True, **kw):
    """stack clumps back to front; where a clump's shaded edge lies over another clump, a deep crevice line parts them"""
    painted = np.zeros((S.h, S.w), bool)
    for (cx, cy, rx, ry, b, sd) in C:
        M = clump(S, cx, cy, rx, ry, mat, bias=b + bias, seed=sd, crown=crown, wc=wc, **kw)
        if contour and painted.any():
            nb = nd.binary_dilation(painted & ~M, structure=np.ones((3, 3)))
            edge = M & nb & ~nd.binary_erosion(M, structure=np.ones((3, 3)))
            x, y = S.grid()
            shade = edge & ((x > cx - rx * .25) | (y > cy + ry * .1))
            S.st[shade] = np.minimum(S.st[shade], 1)
        painted |= M
    return painted


# ---------------------------------------------------------------- the oak (russet, autumn), 310 x 282, anchor 144,238
def oak(mat='russet', seed=0):
    W, H, AX, AY = 310, 282, 144, 238
    jr = np.random.RandomState(seed)
    S = Sprite(W, H)
    x, y = S.grid()
    blob_shadow(S, AX + 20, AY + 1, 100, 21, a=.5)
    # roots spreading on the ground from the flare, each a short tapering tube lit on top
    for pts, w0, w1 in [([(AX - 14, AY - 10), (AX - 30, AY - 2), (AX - 44, AY + 2)], 6, 2),
                        ([(AX + 14, AY - 10), (AX + 30, AY - 3), (AX + 42, AY)], 6, 2),
                        ([(AX - 2, AY - 6), (AX - 6, AY + 3)], 5, 3),
                        ([(AX + 8, AY - 6), (AX + 16, AY + 3)], 4, 2.5)]:
        limb(S, pts, w0, w1)
    tm = trunk(S, AX, AY - 2, 140, 16, 24, seed=3, lean=-.03, flare=1.8)
    bark_texture(S, tm, seed=4)
    # the hollow: a dark hole in the trunk, its lower lip lit
    if seed == 0 or jr.rand() < .45:
        hy = 196 if seed == 0 else 180 + jr.rand() * 30
        hx_ = AX + 7 if seed == 0 else AX + (jr.rand() - .5) * 18
        hs = 1 if seed == 0 else .6 + jr.rand() * .5
        hol = ellipse(x, y, hx_, hy, 5.2 * hs, 8.5 * hs)
        lip = ellipse(x, y, hx_, hy + 1.5, 6.5 * hs, 9.5 * hs) & ~hol
        S.put(lip & tm, 'bark', np.where(y > hy + 3, 4, 1))
        S.put(hol & tm, 'bark', 0)
    # limbs up into the crown (they show in its lower gaps)
    if seed == 0:
        limbs = [([(AX - 6, 168), (AX - 26, 140), (AX - 52, 122)], 8, 4), ([(AX + 8, 166), (AX + 30, 142), (AX + 56, 128)], 7, 3.5),
                 ([(AX + 1, 150), (AX + 4, 120), (AX + 10, 96)], 8, 4)]
    else:   # its own limbs: two to four, their angles and lengths by the seed
        limbs = []
        for k in range(2 + jr.randint(3)):
            side = -1 if k % 2 == 0 else 1
            a = math.radians(-90 + side * (18 + jr.rand() * 42))
            L = 40 + jr.rand() * 34
            x0_, y0_ = AX + side * (2 + jr.rand() * 6), 150 + jr.rand() * 20
            xm, ym = x0_ + math.cos(a) * L * .5 + side * jr.rand() * 8, y0_ + math.sin(a) * L * .5
            limbs.append(([(x0_, y0_), (xm, ym), (x0_ + math.cos(a) * L, y0_ + math.sin(a) * L)], 7 + jr.rand() * 2, 3 + jr.rand()))
    for pts, w0, w1 in limbs:
        limb(S, pts, w0, w1)
    C = [  # cx, cy, rx, ry, bias, seed: the back row, the shoulders, the middle, the hanging front, the caps
        (96, 62, 50, 38, -.28, 11), (166, 46, 54, 38, -.22, 12), (230, 70, 48, 38, -.30, 13),
        (44, 112, 38, 32, -.16, 14), (266, 112, 36, 32, -.30, 15),
        (118, 96, 50, 40, -.06, 16), (198, 98, 52, 40, -.14, 17),
        (70, 140, 40, 26, -.06, 18), (232, 142, 40, 26, -.18, 20),
        (150, 108, 34, 26, -.02, 23),
        (126, 38, 40, 28, .06, 21), (64, 82, 34, 28, .04, 22),
    ]
    if seed:
        # another silhouette, not a palette swap: the crown scaled about its middle, the clumps moved, two or three left out
        sx_, sy_ = .82 + jr.rand() * .26, .84 + jr.rand() * .22
        drop = set(jr.choice([0, 2, 3, 4, 8, 11], 2 + jr.randint(2), replace=False))
        C = [(146 + (cx - 146) * sx_ + (jr.rand() - .5) * 30, 150 - (150 - cy) * sy_ + (jr.rand() - .5) * 22,
              rx * (.8 + jr.rand() * .4), ry * (.8 + jr.rand() * .4), b, sd + seed * 31)
             for i, (cx, cy, rx, ry, b, sd) in enumerate(C) if i not in drop]
        # every clump stays inside the frame (a clump cut by the frame's edge reads as a flat wall of leaves)
        C = [(min(max(cx, rx + 10), W - rx - 10), max(cy, ry + 6), rx, ry, b, sd) for (cx, cy, rx, ry, b, sd) in C]
    # the crown: a flat dark mass behind (the clumps' own outline, so it follows any silhouette), then clumps back to front
    back = np.zeros((H, W), bool)
    for (cx, cy, rx, ry, b, sd) in C:
        back |= ellipse(x, y, cx, cy, rx * .92, ry * .92)
    lo = [c for c in C if c[1] > 120]
    for (cx, cy, rx, ry, b, sd) in lo:
        back |= ellipse(x, y, cx, cy + ry * .5, rx * .8, ry * .7)
    gaps = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(118, 146, 16, 9), (186, 150, 15, 8), (150, 124, 9, 7)]:
        gaps |= ellipse(x, y, cx, cy, rx, ry)
    S.put(back & ~gaps, mat, 1)
    painted = crown_clumps(S, C, mat, crown=(146, 90, 138, 86), bias=.18)
    # the hanging front clumps go round the gaps so the limbs show through them
    for (cx, cy, rx, ry, b, sd) in [(108, 160, 30, 16, .0, 24), (194, 162, 30, 15, -.08, 25)]:
        clump(S, cx, cy, rx, ry, mat, bias=b + .18, seed=sd + seed * 7, crown=(146, 90, 138, 86), wc=.4)
    crown = S.is_mat(mat)
    # the deepest step only along the crown's underside: what faces the ground
    below = np.zeros_like(crown); below[:-3] = crown[3:]
    sel = crown & ~below & (y > 110)
    S.st[sel] = np.minimum(S.st[sel], 1)
    # a dead limb out of the crown on the right (run down: the tree is old)
    if seed == 0:
        limb(S, [(258, 98), (280, 84), (300, 74)], 3.2, 1.4, clip=~crown)
        limb(S, [(286, 81), (292, 66), (290, 58)], 1.8, 1.0, clip=~crown)
        limb(S, [(293, 77), (304, 82)], 1.4, .9, clip=~crown)
    fill_holes(S, mat, 1)
    S.melt(8, mats=[mat])
    S.melt(4, mats=['bark'])
    S.outline(lit_step=1)
    return S, (W, H, AX, AY)


def fill_holes(S, mat, step):
    A = S.alpha()
    holes = nd.binary_fill_holes(A) & ~A
    S.put(holes, mat, step)


# ---------------------------------------------------------------- the bush (autumn red), 126 x 110, anchor 62,74
def bush(seed=0):
    """an autumn bush: a tall dome of leaf clumps (taller than wide at its middle), berries in two clusters a value above the
    leaves, no stray twigs"""
    W, H, AX, AY = 126, 110, 62, 74
    S = Sprite(W, H)
    x, y = S.grid()
    blob_shadow(S, AX + 8, AY + 1, 50, 11, a=.5)
    back = ellipse(x, y, 62, 44, 50, 34) | ellipse(x, y, 62, 64, 46, 14)
    S.put(back, 'bushred', 1)
    C = [(38, 46, 24, 22, -.24, 31), (70, 30, 28, 22, -.16, 32), (96, 48, 22, 20, -.30, 33), (52, 18, 20, 14, .04, 36),
         (48, 58, 26, 18, -.04, 34), (84, 62, 26, 15, -.14, 35), (64, 46, 22, 16, .0, 37)]
    if seed:   # another outline: wider and lower, or taller and narrower, the clumps moved
        jr = np.random.RandomState(seed)
        sx_, sy_ = [(1, 1), (1.12, .8), (.84, 1.12)][seed % 3]
        C = [(min(max(62 + (cx - 62) * sx_ + (jr.rand() - .5) * 12, rx + 4), W - rx - 4), max(74 - (74 - cy) * sy_ + (jr.rand() - .5) * 8, ry + 2),
              rx * (.85 + jr.rand() * .3), ry * (.85 + jr.rand() * .3), b, sd + seed * 11) for (cx, cy, rx, ry, b, sd) in C]
        back = np.zeros((H, W), bool)
        for (cx, cy, rx, ry, b, sd) in C:
            back |= ellipse(x, y, cx, cy + ry * .1, rx * .78, ry * .78)
        S.put(back, 'bushred', 1)
    crown_clumps(S, C, 'bushred', crown=(62, 42, 54, 38), bias=.18, leaf=(5.0, 3.6), gap=5.6)
    fill_holes(S, 'bushred', 1)
    m = S.is_mat('bushred')
    below = np.zeros_like(m); below[:-2] = m[2:]
    S.st[m & ~below] = np.minimum(S.st[m & ~below], 1)
    for (bx, by) in [(40, 38), (46, 41), (41, 45), (76, 26), (82, 29), (78, 33), (62, 50), (67, 53)][:(8 if not seed else 3 + 2 * (seed % 3))]:
        r = 3.2
        bm = ellipse(x, y, bx, by, r, r)
        n = np.stack([(x - bx) / r, (y - by) / r, np.sqrt(np.clip(1 - ((x - bx) / r) ** 2 - ((y - by) / r) ** 2, 0, 1))], -1)
        S.put(bm, 'berry', np.clip(step_of(n @ LIGHT + .25), 2, 4))
        S.px(int(bx - 1), int(by - 1), 'berry', 5)
        e = bm & ~nd.binary_erosion(bm)
        S.st[e & (y > by)] = 1
    S.melt(6, mats=['bushred'])
    S.outline(lit_step=1)
    return S, (W, H, AX, AY)


# ---------------------------------------------------------------- rocks: flat faces, each one flat colour (LESSONS rocks)
def facets(S, faces, mat):
    """faces: (polygon, step) painted in order"""
    x, y = S.grid()
    for pts, st in faces:
        S.put(poly(x, y, pts), mat, st)


def crack(S, pts, mat, lip=True):
    """a crack: a dark line that mostly runs one way, its lit lip a step above the face on its upper side"""
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for k in range(n + 1):
            t = k / max(1, n)
            xx, yy = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
            if 0 <= xx < S.w and 0 <= yy < S.h and S.mat[yy, xx] == S.mid(mat):
                cur = S.st[yy, xx]
                S.px(xx, yy, mat, 1)
                if lip and yy - 1 >= 0 and S.mat[yy - 1, xx] == S.mid(mat) and not S.lock[yy - 1, xx]:
                    S.px(xx, yy - 1, mat, min(5, max(cur, S.st[yy - 1, xx]) + 1))


def rock():
    W, H, AX, AY = 62, 50, 28, 32
    S = Sprite(W, H)
    blob_shadow(S, AX + 6, AY + 8, 26, 7, a=.5)
    faces = [
        ([(5, 34), (8, 20), (18, 10), (34, 7), (48, 10), (57, 20), (58, 33), (50, 41), (30, 43), (12, 41)], 2),   # body (shade)
        ([(6, 32), (9, 21), (19, 12), (30, 11), (26, 26), (16, 36), (9, 37)], 3),                                  # left face
        ([(19, 12), (34, 8), (47, 11), (52, 18), (40, 22), (26, 24)], 4),                                          # top
        ([(26, 24), (40, 22), (52, 18), (56, 25), (52, 34), (40, 38), (28, 36)], 2),                               # right face
        ([(16, 36), (26, 26), (28, 36), (40, 38), (34, 41), (20, 41)], 3),                                         # front low
        ([(23, 13), (34, 10), (40, 12), (31, 17), (24, 17)], 5),                                                    # lit crest
        ([(28, 36), (40, 38), (52, 34), (50, 40), (32, 42)], 1),                                                    # underside
    ]
    facets(S, faces, 'stone')
    crack(S, [(36, 12), (34, 18), (37, 23), (35, 30)], 'stone')
    crack(S, [(12, 26), (17, 30), (19, 35)], 'stone')
    # moss along the top's left shoulder (where water sits), in two clumps
    x, y = S.grid()
    mo = (ellipse(x, y, 16, 15, 6, 3.2) | ellipse(x, y, 24, 12, 5, 2.6)) & S.alpha()
    S.put(mo, 'moss', np.where(y < 13.5, 4, 3))
    S.melt(3, mats=['stone', 'moss'])
    S.outline()
    return S, (W, H, AX, AY)


def ore():
    """a copper ore node: a squat dark rock with copper nuggets set in it, each lit top left with a crisp shine"""
    W, H, AX, AY = 56, 48, 28, 42
    S = Sprite(W, H)
    blob_shadow(S, AX + 5, AY + 1, 24, 6, a=.5)
    faces = [
        ([(4, 40), (6, 26), (14, 15), (28, 10), (42, 13), (51, 24), (52, 38), (44, 44), (12, 44)], 2),
        ([(5, 38), (7, 27), (15, 17), (24, 15), (20, 30), (12, 40)], 3),
        ([(15, 17), (28, 11), (41, 14), (46, 21), (34, 25), (21, 26)], 4),
        ([(21, 26), (34, 25), (46, 21), (51, 28), (48, 38), (36, 41), (24, 39)], 2),
        ([(12, 40), (20, 30), (24, 39), (36, 41), (30, 44), (14, 44)], 3),
        ([(24, 39), (36, 41), (48, 38), (44, 43), (28, 44)], 1),
    ]
    facets(S, faces, 'stone')
    x, y = S.grid()
    # copper set in the rock as angular chunks: a lit top facet, a mid face, a dark lower face, one hard glint each
    # a vein first: a crooked dark seam the chunks sit along
    for (x0_, y0_, x1_, y1_) in [(10, 36, 20, 26), (20, 26, 32, 22), (32, 22, 41, 31)]:
        n_ = int(max(abs(x1_ - x0_), abs(y1_ - y0_)))
        for k_ in range(n_ + 1):
            S.px(int(x0_ + (x1_ - x0_) * k_ / n_), int(y0_ + (y1_ - y0_) * k_ / n_), 'copper', 1)
    for (cx, cy, s) in [(18, 27, 7.6), (33, 21, 6.4), (40, 32, 7.0)]:
        top = poly(x, y, [(cx - s, cy - s * .2), (cx - s * .3, cy - s * .8), (cx + s * .6, cy - s * .6), (cx + s * .2, cy)])
        front = poly(x, y, [(cx - s, cy - s * .2), (cx + s * .2, cy), (cx + s * .1, cy + s * .7), (cx - s * .8, cy + s * .5)])
        side = poly(x, y, [(cx + s * .2, cy), (cx + s * .6, cy - s * .6), (cx + s, cy + s * .1), (cx + s * .1, cy + s * .7)])
        S.put(front, 'copper', 3)
        S.put(side, 'copper', 2)
        S.put(top, 'copper', 4)
        S.put((front | side | top) & ~nd.binary_erosion(front | side | top), 'copper', 1)
        S.px(int(cx - s * .3), int(cy - s * .5), 'copper', 5)
    crack(S, [(30, 26), (31, 31), (29, 36)], 'stone')
    S.melt(3, mats=['stone'])
    S.outline()
    return S, (W, H, AX, AY)


# ---------------------------------------------------------------- a pine for the woods' edge (dark, tiered), 150 x 290
PINE_VARIANTS = [dict(n=6, R=72, lean=.0, asym=.10, top=10), dict(n=4, R=82, lean=-.14, asym=.22, top=52),
                 dict(n=8, R=54, lean=.12, asym=.08, top=0)]


def pine(seed=0, H=226, W=170, mat='pine', AY=184, variant=None):
    """a pine of layered tiers (pine_0 at 2x: 170x226, anchor 86,184). Each tier is a skirt of needle clumps (the clump
    method with long drooping needles), so its edge is broken by the needles and its light follows the cone; tiers are
    drawn from the bottom up, each one's hem darkening the tier under it (LESSONS pines); three outline variants"""
    v = PINE_VARIANTS[(seed if variant is None else variant) % 3]
    AX = W // 2
    S = Sprite(W, H)
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    blob_shadow(S, AX + 14, AY + 2, 56, 12, a=.5)
    tm = trunk(S, AX, AY, AY - 40, 7, 11, seed=seed + 2, flare=1.5)
    bark_texture(S, tm, seed=seed)
    n, Rmax, top = v['n'], v['R'], v['top']
    bot = AY - 16
    crown = (AX, (top + bot) / 2 + 10, Rmax * .9, (bot - top) / 2 + 10)
    painted = np.zeros((H, W), bool)
    tiers = []
    for k in range(n):
        t = k / (n - 1)
        hem = top + 30 + (bot - top - 30) * t ** .95
        r = 15 + (Rmax - 15) * t ** .85 * (.92 + .16 * rng.rand())
        cx = AX + v['lean'] * (hem - top) * .5 + (rng.rand() - .5) * 4
        rl, rr = r * (1 - v['asym'] * (rng.rand() - .3)), r * (1 + v['asym'] * (rng.rand() - .7))
        tiers.append((hem, cx, rl, rr))
    for k in range(n - 1, -1, -1):          # bottom first, the top tier last (each hem hangs over the tier below)
        hem, cx, rl, rr = tiers[k]
        r = (rl + rr) / 2
        apex = (tiers[k - 1][0] - 20) if k else top
        ry = max(6, r * .22)
        rx = np.where(x < cx, rl, rr)
        u = (x - cx) / rx
        hemline = hem + ry * np.sqrt(np.clip(1 - u * u, 0, 1)) - ry * .4
        cone = (y >= apex + (hem - apex) * np.abs(u) ** 1.15 * .95) & (np.abs(u) <= 1.05)
        tier = cone & (y <= hemline + 2)
        tier = nd.binary_dilation(tier, iterations=4)          # the needle clumps, not the cone, make the silhouette
        before = painted.copy()
        M = clump(S, cx, (apex + hem) / 2 + ry * .3, r * 1.02, (hem - apex) / 2 + ry * .8, mat, bias=.24 - .05 * (n - 1 - k) / n,
                  seed=seed * 13 + k, leaf=(8.5, 4.2), gap=6.4, tilt=.35, under=.46, crown=crown, wc=.5, amp=.30, clip=tier)
        painted |= M
        # the hem's shadow on the tier below: the rows just under this tier's edge, a step down
        below = np.zeros_like(M)
        for d_ in range(1, 8):
            below[d_:] |= M[:-d_]
        sh = below & ~M & before & S.is_mat(mat)
        S.st[sh] = np.maximum(1, S.st[sh] - 1)
    fill_holes(S, mat, 1)
    S.melt(12, mats=[mat], passes=3)
    S.melt(3, mats=['bark'])
    S.outline(lit_step=1)
    return S, (W, H, AX, AY)


def oak_variant(mat='olive', seed=0, scale=1.0):
    """an oak with its clumps shifted by the seed (another silhouette, not a palette swap) in another ramp"""
    import nature2x as me
    S, meta = oak(mat=mat, seed=seed)
    return S, meta


if __name__ == '__main__':
    import sys
    from PIL import Image
    which = sys.argv[2] if len(sys.argv) > 2 else 'oak'
    S, meta = globals()[which]()
    im = S.image()
    bg = Image.new('RGBA', im.size, (70, 88, 46, 255))
    bg.alpha_composite(im)
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/oak.png'
    big = bg.resize((bg.width * 3, bg.height * 3), Image.NEAREST)
    sheet = Image.new('RGBA', (bg.width + big.width + 10, big.height), (20, 20, 20, 255))
    sheet.alpha_composite(bg, (0, 0)); sheet.alpha_composite(big, (bg.width + 10, 0))
    sheet.save(out)
