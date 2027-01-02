#!/usr/bin/env python3
"""leaves.py: the LEAF CLUMP material kit (Phase F4): clumps lit as one volume (not texture), with a few hand-placed leaf tips
on the silhouette, in four seasons, at our 2x world density, from the master ramps ('leaves' spring / summer / autumn /
winter) and the shared rules.

    leaf_ramp(season)                                  the season's master ramp, highlight capped under the moon wash
    crown_concept(con, clumps, mat, part, seed)        paint clumps into a 3x concept: each a lumpy sphere (scalloped rim of
                                                       leaf bunches), lit as ONE crown volume blended with its own roundness,
                                                       the back clumps and the underside darker
    bunches(clumps, seed)                              big clumps broken into leaf bunches (the finer octave)
    border_leaves(pc, mask, seed)                      leaf shapes interlocking across each light/shade border, the only
                                                       leaf texture (the interiors stay quiet)
    leaf_tips(pc, mask, mat, seed)                     a few leaf tips standing proud of the silhouette, at uneven spacing
    sun_flecks(pc, mask, seed)                         a few small highlight bunches on the lit upper left
    swatch(season)                                     one clump in each season

Sun Haven's foliage, measured (not copied): 9-12 colours a young tree; clumps of leaf bunches with a lit top shape, a base
body and a darker underside; dark gaps between clumps with limbs showing; a bumpy silhouette of 1-2 px leaf notches; the
outline dark brown. Rules carried over from the wood critic (round 1): chunky lit volumes in 2-3 px clusters, a hue step
toward violet in the darks, few marks, nothing mirrored. STANDARD 12.3: foliage highlights at most 75 % value, reds 70 %.

    python3 -I leaves.py --out leaves_kit.png
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from scipy import ndimage as ndi  # noqa: E402
import kcore as K  # noqa: E402

SEASONS = ('spring', 'summer', 'autumn', 'winter')


def leaf_ramp(season):
    """the season's master leaf ramp, its light and highlight capped (STANDARD 12.3: reds 70 %, other foliage 75 %)"""
    r = K.ramp('leaves', season)
    return K.capped(r, K.LIGHT, 0.70 if season == 'autumn' else 0.75)


def crown_concept(con, clumps, mat, part, seed=0, vol_w=0.5, amb=0.16, z0=0.0, only=None, zmap=None, ao=0.42, ao_r=3.0):
    """clumps: [(cx, cy, r, depth)] in final px (depth: bigger = nearer the viewer). Each clump is a sphere whose rim is
    scalloped into leaf bunches (about one bunch per 5 px of rim); the crown's brightness is the whole silhouette's dome
    (rules.dome_light: one volume, top-left light) blended with each clump's own sphere normal (vol_w: the share of the
    crown volume), so clumps read round but the crown reads as one lit mass. Back clumps sit lower in z and darker; the
    crown's lower third darkens toward its underside. only: indices of the clumps to paint now (the crown's light and
    shape are still worked out from all of them, so a crown painted in two passes around a trunk stays one volume);
    mat may be a dict clump index -> material (variegated bunches). zmap(depth) -> z gives each painted clump's depth in the concept's z-buffer (default z0 + its height). ao: the crevice
    shade where a clump tucks under a nearer one (how far the crown's height rises within ao_r final px), so each clump
    is cut out by a dark crease as Sun Haven's are, instead of melting into its neighbours.
    Returns the crown mask (concept resolution)."""
    r_ = K.rng(seed)
    X, Y = con.X, con.Y
    H, W = X.shape
    hgt = np.full((H, W), -1e9)
    nx = np.zeros((H, W))
    ny = np.zeros((H, W))
    nz = np.zeros((H, W))
    dep = np.zeros((H, W))
    which = np.full((H, W), -1)
    for ci, (cx, cy, rad, d) in enumerate(clumps):
        dx, dy = X - cx, Y - cy
        th = np.arctan2(dy, dx)
        k = max(5, int(2 * np.pi * rad / 5.5))
        ph, ph2 = r_.uniform(0, 2 * np.pi, 2)
        scal = 1 + 0.075 * np.abs(np.sin(k / 2 * th + ph)) + 0.03 * np.sin(k * 0.37 * th + ph2) - 0.05
        rr = rad * scal
        dd = np.hypot(dx, dy)
        inside = dd < rr
        zz = np.sqrt(np.clip(rr ** 2 - dd ** 2, 0, None)) + d * 3
        win = inside & (zz > hgt)
        hgt[win] = zz[win]
        nx[win], ny[win] = (dx / rr)[win], (dy / rr)[win]
        nz[win] = np.sqrt(np.clip(1 - nx[win] ** 2 - ny[win] ** 2, 0.02, 1))
        dep[win] = d
        which[win] = ci
    crown = hgt > -1e8
    hh = np.where(crown, hgt, 0)
    k = int(round(ao_r * con.s)) * 2 + 1
    rise = ndi.maximum_filter(hh, size=k) - hh
    crease = np.clip(rise / (ao_r * con.s * 1.6), 0, 1)
    vol = K.R.dome_light(crown)
    own = K.lambert(nx, ny, nz, amb=0.0)
    b = vol_w * vol + (1 - vol_w) * own
    dmax = max(1e-6, max(c[3] for c in clumps))
    b = b - 0.16 * (1 - dep / dmax)                                   # back clumps darker
    b = b - ao * crease                                               # creases where a clump tucks under a nearer one
    ys = np.where(crown, Y, np.nan)
    y0, y1 = np.nanmin(ys), np.nanmax(ys)
    b = b - 0.22 * np.clip((Y - (y0 + 0.62 * (y1 - y0))) / (0.38 * (y1 - y0)), 0, 1)   # the underside
    b = amb + (1 - amb) * np.clip(b, 0, 1)
    sel = crown if only is None else crown & np.isin(which, list(only))
    z = z0 + hgt if zmap is None else zmap(dep)
    if isinstance(mat, dict):                       # a material per clump (an autumn crown's bunches turn at their own pace)
        for m_id in set(mat.values()):
            ids = [i for i, v in mat.items() if v == m_id]
            con.paint(sel & np.isin(which, ids), m_id, part, b, z=z)
    else:
        con.paint(sel, mat, part, b, z=z)
    return crown


def bunches(clumps, seed=0, size=(5.0, 8.0), density=1.0, hole=None):
    """break big clumps into leaf bunches (the crown's second, finer octave: a crown of a few big balls reads as cotton
    buds, LESSONS): for each clump (cx, cy, R, depth) bunches of radius `size` are scattered over its front hemisphere
    (about one per bunch area of its disc, x density), each pushed out along its normal so the clump's rim breaks into
    bunches; `hole(x, y)` -> True leaves a gap (where the limbs show through). Returns [(x, y, r, depth)], back to front."""
    r = K.rng(seed)
    out = []
    for cx, cy, R, d in clumps:
        n = int(density * (R / np.mean(size)) ** 2 * 1.3) + 3
        for _ in range(n):
            th = r.uniform(0, 2 * np.pi)
            rho = np.sqrt(r.uniform(0, 1)) * 0.86
            nx, ny = rho * np.cos(th), rho * np.sin(th)
            nz = np.sqrt(max(0.0, 1 - rho * rho))
            x, y = cx + R * nx, cy + R * ny * 0.95
            if hole is not None and hole(x, y):
                continue
            out.append((x, y, r.uniform(*size), d + nz * 0.9))
    out.sort(key=lambda b: b[3])
    return out


def _boundary(st, mask, lo, hi):
    """pixels of step `hi` that touch step `lo` (4-neighbours), inside mask"""
    m_hi = mask & (st == hi)
    m_lo = mask & (st == lo)
    touch = np.zeros_like(mask)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        touch |= np.roll(np.roll(m_lo, dy, 0), dx, 1)
    return m_hi & touch


LEAF = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 1)]          # a small leaf bunch: a 2x2 body and a tip, hanging down-right
LEAF2 = [(0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (3, 2)]  # a longer one


def border_leaves(pc, mask, seed=0, spacing=5, steps=((K.SHADOW, K.BASE), (K.BASE, K.LIGHT), (K.DEEP, K.SHADOW))):
    """the only leaf texture: along each light/shade border, small leaf bunches of the lighter step poke into the darker
    side (and a few of the darker step into the lighter), at uneven spacing no closer than `spacing` px, so the border
    interlocks like leaves instead of running as a smooth contour"""
    r = K.rng(seed)
    st = pc.step.copy()
    taken = np.zeros_like(mask)
    for lo, hi in steps:
        ys, xs = np.nonzero(_boundary(st, mask, lo, hi))
        order = r.permutation(len(ys))
        for k in order:
            y, x = int(ys[k]), int(xs[k])
            if taken[max(0, y - spacing):y + spacing, max(0, x - spacing):x + spacing].any():
                continue
            if r.random() < 0.25:
                continue
            shape = LEAF if r.random() < 0.6 else LEAF2
            down = r.random() < 0.8
            fill, into = (hi, lo) if down else (lo, hi)
            ok = 0
            for dy, dx in shape:
                yy, xx = y + dy if down else y - dy, x + dx
                if 0 <= yy < pc.h and 0 <= xx < pc.w and mask[yy, xx] and st[yy, xx] in (lo, hi):
                    pc.step[yy, xx] = fill
                    ok += 1
            if ok:
                taken[y, x] = True


TIP = [(1, 0), (1, 1), (1, -1), (2, 0)]                # a small leaf bunch standing out: 3 px across, 2 deep


def leaf_tips(pc, mask, mat, seed=0, n=10, spacing=9, part=None, step=None):
    """a few leaf bunches standing proud of the silhouette (a 3 px wide, 2 px deep rounded bump pointing outward; thin
    1 px points read as thorns), at uneven spacing, fewer along the shaded underside, in the step of the crown pixel they
    grow from (or `step`); the outline then wraps them"""
    r = K.rng(seed)
    edge = K.ring(mask)
    ys, xs = np.nonzero(edge)
    cy, cx = np.nonzero(mask)
    my, mx = cy.mean(), cx.mean()
    placed = []
    for k in r.permutation(len(ys)):
        if len(placed) >= n:
            break
        y, x = int(ys[k]), int(xs[k])
        if any(abs(y - a) + abs(x - b) < spacing for a, b in placed):
            continue
        if y > my + 0.55 * (cy.max() - my) and r.random() < 0.7:
            continue
        vy, vx = y - my, x - mx
        horiz = abs(vx) > abs(vy)
        sy, sx = (0, int(np.sign(vx))) if horiz else (int(np.sign(vy)), 0)
        s = pc.step[y, x] if step is None else step
        for t, w in TIP:
            py = y + sy * t + (w if horiz else 0)
            px = x + sx * t + (0 if horiz else w)
            if 0 <= py < pc.h and 0 <= px < pc.w and pc.mat[py, px] < 0:
                pc.mat[py, px] = mat
                pc.step[py, px] = s
                if part is not None:
                    pc.part[py, px] = part
        placed.append((y, x))
    return placed


def sun_flecks(pc, mask, seed=0, n=7, spacing=10, src=K.LIGHT, to=K.HI):
    """a few small highlight bunches (leaf-shaped, 4-6 px) on the lit upper left, only where the crown is already at its
    light step: deliberate, never speckle"""
    r = K.rng(seed)
    ys, xs = np.nonzero(mask & (pc.step == src))
    if not len(ys):
        return
    score = -(ys * 0.7 + xs * 0.45) + r.random(len(ys)) * 18
    placed = []
    for k in np.argsort(-score):
        if len(placed) >= n:
            break
        y, x = int(ys[k]), int(xs[k])
        if any(abs(y - a) + abs(x - b) < spacing for a, b in placed):
            continue
        cells = [(y + dy, x + dx) for dy, dx in (LEAF if r.random() < 0.5 else LEAF2)]
        if all(0 <= a < pc.h and 0 <= b < pc.w and mask[a, b] and pc.step[a, b] == src for a, b in cells):
            for a, b in cells:
                pc.step[a, b] = to
            placed.append((y, x))


def swatch(season, seed=4):
    """one clump of three bunches, lit as one volume, with border leaves, tips and flecks"""
    w, h = 46, 40
    con = K.Concept(w, h)
    crown_concept(con, [(18, 20, 12, 1), (29, 16, 12, 0), (25, 25, 12, 2)], 0, 1, seed=seed)
    pc = K.Piece(w, h)
    pc.add(0, leaf_ramp(season))
    K.reduce(con, pc)
    m = pc.mat == 0
    border_leaves(pc, m, seed)
    sun_flecks(pc, m, seed, n=2)
    leaf_tips(pc, m, 0, seed, n=5, spacing=8, part=1)
    return K.finish(pc)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='leaves_kit.png')
    a = ap.parse_args()
    sw = [swatch(s) for s in SEASONS]
    one = K.row([K.on_bg(s, pad=4) for s in sw])
    big = K.row([K.on_bg(s, pad=4, scale=4) for s in sw])
    K.save(K.row([one, big], gap=16), a.out)
    print('wrote', a.out)
