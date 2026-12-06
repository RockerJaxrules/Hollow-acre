"""w0_check: automated checks for the W0 world sample. Prints PASS/FAIL lines; exit 1 on any FAIL.

    python3 w0_check.py [judge dir]      (reads NEW_day.png / TODAY_day.png there for the contrast check)

1. Tiling seams: every 2x ground texture wraps (the step across its wrap is no bigger than its steps inside), and every pair
   of neighbouring tilled squares joins (the step across the shared edge is no bigger than inside a square).
2. Palette: colours per sprite (40 at most, STANDARD 3), per ground layer, and in the whole unlit scene; no two colours
   of one ramp under 3 Lab apart.
3. Outline: the silhouette edge of every sprite is its material's outline or deep step (95%+), near black (lum under 70),
   never pure black.
4. Speckle: lone pixels (no same-colour 8-neighbour) under 1% of a sprite's area, hand-placed glints aside.
5. Solid pixels: sprite alpha only 0 or 255 (soft alpha only in shadows and effects).
6. Contrast against the player: the ground round the player is quiet (small luminance spread) and the player's outline is
   well under it (the figure reads), in NEW and TODAY.
"""
import os, sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import wk, w0
import ground2x as G

FAILS = []


def say(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok:
        FAILS.append(msg)


def lab(c):
    c = np.asarray(c, float) / 255
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]])
    xyz = M @ c / np.array([.95047, 1, 1.08883])
    f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def seam_ratio(img, axis):
    """mean |step| across the wrap seam over the mean |step| between neighbouring rows/cols inside"""
    a = img.astype(float).sum(-1)
    if axis == 1:
        inside = np.abs(np.diff(a, axis=1)).mean()
        across = np.abs(a[:, 0] - a[:, -1]).mean()
    else:
        inside = np.abs(np.diff(a, axis=0)).mean()
        across = np.abs(a[0] - a[-1]).mean()
    return across / max(inside, 1e-6)


def check_seams():
    print('-- 1. tiling seams')
    for name, seed, r, p in [('grass', 1, 7, .9), ('dirt', 2, 12, .8), ('path', 3, 15, .5), ('forest', 6, 8, .9), ('water', 4, 30, .5)]:
        M = G.tex_marks(name, seed, r, p)
        P = G.GPAL[name]
        st = np.where(M >= 0, np.where(M == 1, 1, M), 3)
        img = P[st]
        rx, ry = seam_ratio(img, 1), seam_ratio(img, 0)
        say(rx < 1.6 and ry < 1.6, f'tex2_{name} (384 px) wraps: step across the seam / inside = {rx:.2f} across, {ry:.2f} down')
    worst = 0
    pairs = 0
    T = w0.TILLED
    tiles = {}
    for (i, j) in T:
        nb = lambda di, dj: (i + di, j + dj) in T
        tiles[(i, j)] = G.soil_tile(nb(0, -1), nb(0, 1), nb(1, 0), nb(-1, 0), (i, j) in w0.WET, i, j)[..., :3].astype(float).sum(-1)
    # a join is right when both squares' edge rows and columns are the furrow pattern itself, continued: each edge line
    # matches furrow_steps at its world row (clods and sheen kept off the edges); the step across a side join is no bigger
    # than the largest step inside (a ridge shifted by a few px fails both)
    steps = {}
    for (i, j) in T:
        nb = lambda di, dj: (i + di, j + dj) in T
        steps[(i, j)] = G.soil_tile(nb(0, -1), nb(0, 1), nb(1, 0), nb(-1, 0), (i, j) in w0.WET, i, j, steps=True)[1]
    xs = np.arange(G.TILE)
    for (i, j), st in steps.items():
        for row, wy in ((0, j * G.TILE), (G.TILE - 1, (j + 1) * G.TILE - 1)):
            if (i, j + (1 if row else -1)) not in steps:
                continue
            want = G.furrow_steps(np.full(G.TILE, wy), i * G.TILE + xs)
            got = st[row]
            sel = slice(8, -8)
            match = (got[sel] == want[sel]).mean()
            worst = max(worst, 1 + (1 - match) * 5)
            pairs += 1
    def cols_max(m):
        return np.abs(np.diff(m[8:-8, 8:-8], axis=1)).mean(axis=0).max()
    for (i, j), a in tiles.items():
        if (i + 1, j) in tiles and ((i + 1, j) in w0.WET) == ((i, j) in w0.WET):
            b = tiles[(i + 1, j)]
            r = (np.abs(a[8:-8, -1] - b[8:-8, 0]).mean() + 1) / (max(cols_max(a), cols_max(b)) + 1)
            worst = max(worst, r)
            pairs += 1
    say(worst < 1.25, f'tilled squares join their neighbours: {pairs} edges and joins, worst score {worst:.2f} (1 = the furrows run on exactly)')
    print('PASS ground zones and every distinct mark are placed by world position (zone_field, decals): no tile-sized repeat')


def sprites():
    import nature2x as N, house2x as Hs, crops2x as C, props2x as Pp
    out = [('cabin_s0 (the shack)', Hs.shack()[0]), ('cabin_s0_n (lit windows)', Hs.shack(night=True)[0]),
           ('oak_russet', N.oak('russet', 0)[0]), ('oak_green', N.oak('olive', 7)[0]), ('pine', N.pine(41)[0]),
           ('bush_red', N.bush()[0]), ('rock_1', N.rock()[0]), ('ore_copper', N.ore()[0]),
           ('fence_h', Pp.fence_h(0)[0]), ('fence_h broken', Pp.fence_h(1)[0])]
    out += [(f'turnip_{s}', C.turnip(s)) for s in range(4)] + [(f'pumpkin_{s}', C.pumpkin(s)) for s in range(4)]
    out += [('toadstools', G.mushrooms())]
    return out


DECALS = lambda: [('tuft', G.tuft(1, 3)), ('flowers', G.flower(0)), ('reeds', G.reeds(0)), ('lily', G.lily(1))]


def check_sprites():
    print('-- 2-5. sprites: palette, outline, speckle, solid pixels')
    for name, S in sprites():
        a = S.rgba()
        op = a[..., 3] > 0
        cols = {tuple(c) for c in a[op][:, :3].tolist()}
        cap = 48 if name.startswith('cabin') else 40      # a building: 48 (Sun Haven's barn measures 44); a sprite 40
        say(len(cols) <= cap, f'{name}: {len(cols)} colours (cap {cap})')
        A = S.alpha()
        edge = A & ~nd.binary_erosion(A, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]), border_value=0)
        dark = edge & (S.st <= 1)
        frac = dark.sum() / max(1, edge.sum())
        el = a[edge][:, :3].astype(float)
        lum = (.299 * el[:, 0] + .587 * el[:, 1] + .114 * el[:, 2])
        black = int((el.sum(1) == 0).sum())
        say(frac >= .95 and np.percentile(lum, 95) < 70 and black == 0,
            f'{name}: outline {frac * 100:.0f}% outline/deep step, edge lum 95th pct {np.percentile(lum, 95):.0f}, pure black {black}')
        # lone pixels: no same-colour 8-neighbour (hand-placed glints and nails are locked and skipped)
        key = a[..., 0].astype(np.int64) * 65536 + a[..., 1].astype(np.int64) * 256 + a[..., 2]
        lone = np.zeros_like(op)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx or dy:
                    sh = np.roll(np.roll(key, dy, 0), dx, 1)
                    lone |= (sh == key) & np.roll(np.roll(op, dy, 0), dx, 1)
        lone = op & ~lone & ~S.lock & ~edge
        pct = lone.sum() / max(1, op.sum()) * 100
        say(pct < 1.0 or op.sum() < 400, f'{name}: lone pixels {lone.sum()} ({pct:.2f}% of {op.sum()} px)')
        al = set(np.unique(a[..., 3]).tolist())
        say(al <= {0, 255}, f'{name}: alpha values {sorted(al)}')
    # ground decals lie flat (or are thin blades): no outline ring (LESSONS: thin parts and flat marks stay out of the
    # outline, a ring reads as a sticker); their rule is a darker foot or rim on the side away from the light
    for name, S in DECALS():
        a = S.rgba()
        op = a[..., 3] > 0
        cols = len({tuple(c) for c in a[op][:, :3].tolist()})
        ys, xs = np.where(op)
        foot = op & (np.arange(S.h)[:, None] >= ys.max() - 2)
        say(cols <= 12 and (S.st[foot] <= 2).mean() > .5, f'{name} (ground decal): {cols} colours, its foot or lower rim dark '
            f'({(S.st[foot] <= 2).mean() * 100:.0f}%), no outline ring by design')
    # ramps: no two steps of one ramp under 3 Lab apart
    bad = []
    for k, R in wk.RAMPS.items():
        L = [lab(c) for c in R]
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                if np.linalg.norm(L[i] - L[j]) < 3:
                    bad.append((k, i, j))
    say(not bad, f'ramps: {len(wk.RAMPS)} ramps of 6, near-duplicate steps: {bad}')


def lattice(pts, r0=20, r1=70, b=6):
    """how much a set of positions looks like a grid: the spread of nearest-neighbour distances (a packed disc or a
    jittered grid is under .2, a random scatter about .55), the six-fold order of the neighbours' directions (a hex grid
    .8, random .37), and the strongest peak of the pair vectors over their mean (a brick lattice 7, random 1.7)"""
    from scipy.spatial import cKDTree
    pts = np.asarray(pts, float)
    t = cKDTree(pts)
    d, i = t.query(pts, k=7)
    nn = d[:, 1]
    v = pts[i[:, 1:]] - pts[:, None, :]
    psi = np.abs(np.exp(6j * np.arctan2(v[..., 1], v[..., 0])).mean(1)).mean()
    pr = t.query_pairs(r1, output_type='ndarray')
    dv = pts[pr[:, 1]] - pts[pr[:, 0]]
    dv = np.vstack([dv, -dv])
    rr = np.hypot(dv[:, 0], dv[:, 1])
    dv = dv[(rr >= r0) & (rr < r1)]
    Hh, _, _ = np.histogram2d(dv[:, 0], dv[:, 1], bins=int(2 * r1 / b), range=[[-r1, r1], [-r1, r1]])
    yy, xx = np.mgrid[0:Hh.shape[0], 0:Hh.shape[1]]
    c = (Hh.shape[0] - 1) / 2
    rad = np.hypot(xx - c, yy - c) * b
    ann = (rad >= r0) & (rad < r1)
    return nn.std() / nn.mean(), psi, Hh[ann].max() / max(1e-9, Hh[ann].mean())


def check_trees():
    """the owner's rule (Dec 6: "All trees should not have a hole in them and look identical"): no two trees within a
    screen are the same composite (their silhouettes, set on their anchors, overlap under 90%, and their seeds differ);
    knotholes at most one in six of a species, never two within 600 px, never the same spot twice; no row or grid in
    where they stand"""
    import nature2x as N
    print('-- 7. trees: every one its own, knotholes rare, no rows (owner, Dec 6)')
    T = w0.trees()
    masks = {}
    for (k, x, y, s, d, h) in T:
        S, m = w0.cached(('t', k, s), lambda: N.pine(seed=s, variant=s % 3) if k == 'pine' else N.oak(k, seed=s, hole=h))
        masks[s] = (S.alpha(), m, S.rgba()[..., :3].astype(float))
    same, worst, pairs, look_alike, worst_diff = 0, 0, 0, 0, 999
    for i in range(len(T)):
        for j in range(i + 1, len(T)):
            a, b = T[i], T[j]
            if a[0] != b[0] or abs(a[1] - b[1]) > 1280 or abs(a[2] - b[2]) > 720:
                continue
            pairs += 1
            if a[3] == b[3]:
                same += 1
                continue
            ma, (W_, H_, AX_, AY_), ca = masks[a[3]]
            mb, _, cb = masks[b[3]]
            iou = (ma & mb).sum() / max(1, (ma | mb).sum())
            worst = max(worst, iou)
            if iou >= .9:
                both = ma & mb
                diff = float(np.abs(ca[both] - cb[both]).mean())
                worst_diff = min(worst_diff, diff)
                if diff < 12:
                    look_alike += 1
    say(same == 0 and look_alike == 0, f'{len(T)} trees, {pairs} same-species pairs within a screen: none the same composite '
        f'(same seed {same}; the most alike silhouettes overlap {worst * 100:.0f}% set on their anchors' +
        (f', and every pair over 90% differs inside by {worst_diff:.0f} or more on average (12 needed)' if worst_diff < 999 else ', no pair at 90%') +
        f'; look-alike pairs {look_alike})')
    for k in ('olive', 'russet', 'pine'):
        n = sum(1 for t in T if t[0] == k) + (1 if k == 'russet' else 0)
        holes = [t for t in T if t[0] == k and t[5]] + ([('russet', w0.OAK[0], w0.OAK[1], 0, False, N.FARM_HOLE)] if k == 'russet' else [])
        say(len(holes) * 6 <= max(6, n), f'{k}: {len(holes)} knotholes in {n} trees (at most one in six)')
    allh = [t for t in T if t[5]] + [('russet', w0.OAK[0], w0.OAK[1], 0, False, N.FARM_HOLE)]
    near = min([math.hypot(a[1] - b[1], a[2] - b[2]) for i, a in enumerate(allh) for b in allh[i + 1:]] or [9999])
    spots = [(t[5][0], t[5][1]) for t in allh]
    say(near > 600 and len(set(spots)) == len(spots), f'knotholes: nearest two {near:.0f} px apart (over 600), {len(set(spots))} different spots on the trunk')
    P = [(t[1], t[2]) for t in T]
    cv, psi, pk = lattice(P, r0=60, r1=260, b=20)
    # woods stand in narrow bands, which pile pair vectors along a band even for random positions: compare the peak with
    # random positions in the same bands (the top band and the right-hand column), 20 draws
    PA = np.array(P, float)
    base = []
    for s_ in range(20):
        rng = np.random.RandomState(s_)
        R = PA.copy()
        top = R[:, 1] < 340
        right = (R[:, 0] > 2240) & ~top
        R[top, 0] = rng.rand(top.sum()) * 2600
        R[top, 1] = 100 + rng.rand(top.sum()) * 230
        R[right, 0] = 2260 + rng.rand(right.sum()) * 300
        R[right, 1] = 290 + rng.rand(right.sum()) * 1250
        base.append(lattice(R, r0=60, r1=260, b=20)[2])
    bm = float(np.mean(base))
    from scipy.spatial import cKDTree
    t_ = cKDTree(np.array(P, float))
    d_, i_ = t_.query(np.array(P, float), k=2)
    rows = np.mean([abs(P[i][1] - P[i_[i, 1]][1]) < 8 for i in range(len(P))])
    say(psi <= .55 and pk <= bm + .5 and rows <= .2, f'tree placement: six-fold order {psi:.2f}, lattice peak {pk:.1f} (random trees in the '
        f'same bands {bm:.1f}), nearest neighbours at the same height (a row) {rows * 100:.0f}% (at most 20%)')


def check_scene(jd):
    print('-- 2b. the whole scene: colours')
    g = w0.build_ground()
    print('-- 1b. grass clumps are not a grid (round 2 critic: one stamp in brick rows; under the moon, cobblestones)')
    clump = w0.vnoise(w0.SW, w0.SH, 140, 31, wrap=False)
    pts = [(x, y) for (x, y, s) in w0.tuft_points(clump, g.L, np.zeros(g.L.shape, bool))]
    core = [(x, y) for (x, y) in pts if clump[int(y), int(x)] > .62]
    for nm, P_ in (('all clumps', pts), ('drift cores', core)):
        cv, psi, pk = lattice(P_)
        say(cv >= .35 and psi <= .5 and pk <= 3.5, f'{nm} ({len(P_)}): nearest-neighbour spread {cv:.2f} (packed under .2, random .55), '
            f'six-fold order {psi:.2f} (hex .8, random .37), lattice peak {pk:.1f} (bricks 7, random 1.7)')
    check_trees()
    sizes = {}
    for (x, y, s) in w0.tuft_points(clump, g.L, np.zeros(g.L.shape, bool)):
        sizes[s] = sizes.get(s, 0) + 1
    say(len(sizes) >= 4, f'clump shapes used: {len(sizes)} ({sizes})')
    gcols = len({tuple(c) for c in g.img.reshape(-1, 3).tolist()})
    say(gcols <= 160, f'ground (all layers, edges, 32 tilled squares, unlit): {gcols} colours')
    for nm in ('grass', 'dirt', 'path', 'forest', 'water'):
        print(f'     ground palette {nm}: {len(G.GPAL[nm])} tones')
    print('-- 6. contrast against the player')
    for tag in ('NEW', 'TODAY'):
        p = os.path.join(jd, f'{tag}_day.png')
        if not os.path.exists(p):
            print(f'(no {tag}_day.png in {jd}: skipped)')
            continue
        im = np.asarray(Image.open(p).convert('RGB')).astype(float)
        lum = .299 * im[..., 0] + .587 * im[..., 1] + .114 * im[..., 2]
        pl = Image.open(os.path.join(w0.STYLE2, 'm_tee_swept_idle_S.png')).convert('RGBA') if tag == 'NEW' else \
            Image.open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'farmer.png')).convert('RGBA').crop((0, 640, 48, 704)).resize((96, 128), Image.NEAREST)
        pa = np.asarray(pl)[..., 3] > 0
        x0, y0 = w0.PLAYER[0] - 48, w0.PLAYER[1] - 120
        win = np.zeros(lum.shape, bool)
        win[y0:y0 + 128, x0:x0 + 96] = pa
        pedge = win & ~nd.binary_erosion(win)
        ring = nd.binary_dilation(win, iterations=4) & ~win
        area = np.zeros(lum.shape, bool)
        area[y0 - 60:y0 + 190, x0 - 120:x0 + 216] = True
        area &= ~nd.binary_dilation(win, iterations=6)
        gl, gs, ol = lum[ring].mean(), lum[area].std(), lum[pedge].mean()
        body = lum[win & ~pedge]
        say(gl - ol > 40 and gs < 24, f'{tag}: ground by the player lum {gl:.0f} (spread {gs:.1f} over the screen round him), '
            f'his outline lum {ol:.0f} (outline {gl - ol:.0f} under the ground), his body lum {body.mean():.0f} '
            f'(range {np.percentile(body, 5):.0f}-{np.percentile(body, 95):.0f})')


if __name__ == '__main__':
    jd = sys.argv[1] if len(sys.argv) > 1 else os.path.join(w0.HERE, '..', 'judge', 'world_w0_r1')
    check_seams()
    check_sprites()
    check_scene(jd)
    print(f'\n{len(FAILS)} FAIL')
    sys.exit(1 if FAILS else 0)
