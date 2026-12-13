#!/usr/bin/env python3
"""stone.py: the STONE material kit (Phase F4): cut stone blocks and brick courses, with mortar, chips, a lit top-left face
per block and moss as a variant, at our 2x world density, from the master ramps ('stone' grey / warm / mossy, 'leaves'
for moss) and the shared rules.

    stone_ramp(name)                                            the kit's ramp: master stone steps over a violet dark
    layout(U, V, mask, courses=(8, 7), length=(10, 18), seed)   blocks laid in courses over any surface coordinates (U along
                                                                the course, V down it: flat walls, a well's cylinder, an arch)
    blocks(pc, mask, mat, lay, seed, ...)                       paint them: mortar joints, each block's lit top and left rows,
                                                                its shaded bottom and right, a tone per block, chips, a crack
    bricks(...)                                                 the same with even bricks in half-bond courses
    moss(pc, area, mat_moss, seed, ...)                         moss on the faces that look up, creeping into the joints
    moss_band(pc, area, mat_moss, U, V, v_foot, seed)            moss rising up a wall's foot in rounded cushions
    swatch(kind)                                                the kit's preview wall

Sun Haven's stone, measured (not copied): blocks as flat 3-4 tone faces, the top row and left column a step lighter, the
bottom row and right column a step darker, mortar a dark line (about 2 native px heavy with the block's shaded edge), a few
blocks a step darker or lighter so the wall is not a grid, chipped corners as small notches.

    python3 -I stone.py --out stone_kit.png
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import kcore as K  # noqa: E402


# the kit's stone ramps: the master stone steps with a violet dark under them (the wood critic's round 1 note, shading that
# only gets darker reads dull, holds for stone too); every colour a master-ramp step
STONE_DEEP = {'grey': ('cloth', 'grey', 1), 'mossy': ('cloth', 'grey', 1), 'warm': ('cloth', 'plum', 2)}


def stone_ramp(name):
    """the shared outline colour, a violet dark (cloth grey's deep: a hue step toward violet, STANDARD §3), then the
    master stone ramp's shadow, base, light and highlight"""
    st = K.ramp('stone', name)
    f, n, i = STONE_DEEP[name]
    return [tuple(K.R.OUTLINE), K.ramp(f, n)[i]] + st[2:]


def layout(U, V, mask, courses=(8, 7), length=(10, 18), seed=0, v0=0.0, min_offset=3, bond=None):
    """lay blocks over surface coordinates U (along the course) and V (down from the top course, in px). Each course has
    its own height (cycled from `courses`) and blocks of random lengths in `length`, with joints kept at least min_offset
    px from the joints of the course above (no running joint). bond=(L,) lays even bricks of length L in half bond.
    Returns a dict of arrays: id (block per pixel, -1 outside), du, dv (px from the block's left and top joint), bw, bh."""
    r = K.rng(seed)
    H, W = mask.shape
    uu = np.where(mask, U, np.nan)
    umin, umax = np.nanmin(uu) - 2, np.nanmax(uu) + 2
    vv = np.where(mask, V, np.nan)
    vmax = np.nanmax(vv) + 1
    cid = np.full((H, W), -1)
    out = {k: np.full((H, W), -1, float) for k in ('du', 'dv', 'bw', 'bh')}
    out['id'] = np.full((H, W), -1, int)
    out['course'] = cid
    top, k, prev = v0, 0, []
    bid = 0
    while top < vmax:
        ch = courses[k % len(courses)]
        if bond:
            L = bond[0]
            off = (L / 2) * (k % 2) + umin
            joints = list(np.arange(off - L, umax + L, L))
        else:
            joints, u = [], umin - r.uniform(0, length[1])
            while u < umax + length[1]:
                joints.append(u)
                for _ in range(12):
                    nu = u + r.uniform(*length)
                    if all(abs(nu - p) >= min_offset for p in prev):
                        break
                u = nu
        sel = mask & (V >= top) & (V < top + ch)
        j = np.array(joints)
        idx = np.clip(np.searchsorted(j, U, side='right') - 1, 0, len(j) - 2)
        out['du'][sel] = (U - j[idx])[sel]
        out['bw'][sel] = (j[idx + 1] - j[idx])[sel]
        out['dv'][sel] = (V - top)[sel]
        out['bh'][sel] = ch
        out['id'][sel] = (bid + idx)[sel]
        cid[sel] = k
        bid += len(j) + 1
        prev = joints
        top += ch
        k += 1
    return out


def blocks(pc, mask, mat, lay, seed=0, mortar=K.DEEP, jitter=0.24, chips=0.25, cracks=0.06, lit=True, part=None,
           lo=K.SHADOW, hi=K.LIGHT, mortar_px=1.0, odd=None, odd_share=0.12, lit_rows=2, lit_left=None, busy=None,
           bevel=True, crisp=None, lips=1.0):
    """paint laid blocks over a region whose lighting is already in pc.step (from the concept), as BEVELLED blocks
    (stone round 1, 5.5: 'every block one flat colour between near-black mortar lines reads as a grid, not stones'):
    - the top `lit_rows` rows one step up (2 px: one Sun Haven pixel is two of ours), and the left column one step up on
      blocks of the lit half (lit_left: bool per pixel, read at each block's centre; default all);
    - the bottom row and the right column in the deep step (the bevel turning away from the light);
    - the joint (mortar_px wide at the block's bottom and right) in `mortar`, by default the deep step, one step lighter
      than the outline, so with the bevel it reads as a 2 px groove, not a printed line;
    - variation (a tone a step up or down, chips, cracks, odd stones from material `odd`) gathered where `busy` (0..1 per
      pixel, read at each block's centre) is high, so the middle of a face stays quiet.
    STONE KIT RULE from round 2 (6 against 8: 'every block lit reads as a grid, not a cylinder'): light the whole face as
    ONE form in the concept and let the blocks follow it. crisp (0..1 per pixel) sets how hard each joint is drawn: under
    .33 a joint is only a step down from the stone around it (faint, in the lit band), up to .66 the deep step, above that
    `mortar`; the bevel (deep bottom and right) only where crisp is over .5. lips: the share of the blocks that get the lit
    top lip, and only where the face is lit (base step or more).
    Returns the joint mask."""
    r = K.rng(seed)
    m = mask & (lay['id'] >= 0)
    pc.mat[m] = mat
    if part is not None:
        pc.part[m] = part
    du, dv, bw, bh, bid = lay['du'], lay['dv'], lay['bw'], lay['bh'], lay['id']
    joint = m & ((du >= bw - mortar_px) | (dv >= bh - mortar_px))
    ids = np.unique(bid[m])
    cen = {}
    for i in ids:
        ys, xs = np.nonzero(bid == i)
        cen[i] = (int(np.median(ys)), int(np.median(xs)))
    wt = {i: (1.0 if busy is None else float(busy[cen[i]])) for i in ids}
    tone, oddset, ll = {}, set(), set()
    for i in ids:
        x = r.random()
        j = jitter * wt[i]
        tone[i] = -1 if x < j * 0.6 else (1 if x > 1 - j * 0.4 else 0)
        if odd is not None and r.random() < odd_share * wt[i]:
            oddset.add(i)
        if lit_left is None or lit_left[cen[i]]:
            ll.add(i)
    lut = lambda d: np.vectorize(lambda i: d(i))(np.where(m, bid, -1)) if m.any() else np.zeros_like(bid)
    lipset = {i for i in ids if r.random() < lips}
    T = lut(lambda i: tone.get(i, 0))
    LL = lut(lambda i: i in ll).astype(bool)
    LP = lut(lambda i: i in lipset).astype(bool)
    C = np.ones(m.shape) if crisp is None else crisp
    st0 = pc.step.copy()
    st = st0.copy()
    body = m & ~joint
    st[body] = np.clip(st[body] + T[body], lo, hi)
    if lit:
        top = body & (dv < lit_rows) & LP & ((st0 >= K.BASE) if crisp is not None else True)
        bot = body & (dv >= bh - mortar_px - 1) & ~top
        right = body & (du >= bw - mortar_px - 1) & ~top
        left = body & (du < 1) & ~top & ~bot & LL & LP
        hard = (bot | right) & (C > 0.5)
        soft = (bot | right) & (C <= 0.5) & (C > 0.25)
        if bevel:
            st[hard] = K.DEEP
        else:
            st[hard] = np.clip(st[hard] - 1, K.DEEP, hi)
        st[soft] = np.clip(st[soft] - 1, K.DEEP, hi)
        st[top | left] = np.clip(st[top | left] + 1, lo, K.LIGHT)
    st[joint & (C > 0.66)] = mortar
    st[joint & (C > 0.33) & (C <= 0.66)] = K.DEEP
    faint = joint & (C <= 0.33)
    st[faint] = np.clip(st0[faint] - 1, K.DEEP, hi)
    pc.step[m] = st[m]
    if oddset:
        om = body & lut(lambda i: i in oddset).astype(bool)
        pc.mat[om] = odd
    chips_w = {i: chips * wt[i] for i in ids}
    cracks_w = {i: cracks * wt[i] for i in ids}
    # chips: a 2x1 or 2x2 notch at a block corner, filled with mortar, the stone just under/right of it lit
    for i in ids:
        if r.random() > chips_w[i]:
            continue
        sel = (bid == i) & body
        ys, xs = np.nonzero(sel)
        if len(ys) < 20:
            continue
        corner = r.integers(4)
        y = ys.min() if corner < 2 else ys.max()
        x = xs.min() if corner % 2 == 0 else xs.max()
        sy, sx = (1 if corner < 2 else -1), (1 if corner % 2 == 0 else -1)
        nw, nh = int(r.integers(2, 4)), int(r.integers(1, 3))
        for a in range(nh):
            for b in range(nw - a):
                yy, xx = y + sy * a, x + sx * b
                if 0 <= yy < pc.h and 0 <= xx < pc.w and sel[yy, xx]:
                    pc.step[yy, xx] = mortar
        for b in range(nw - nh + 1):                     # the chip's fresh face, a step up, under the notch
            yy, xx = y + sy * nh, x + sx * b
            if sy > 0 and 0 <= yy < pc.h and 0 <= xx < pc.w and sel[yy, xx]:
                pc.step[yy, xx] = min(K.LIGHT, pc.step[yy, xx] + 1)
    # cracks: a short stepped line of the deep step from a joint into a block
    for i in ids:
        if r.random() > cracks_w[i]:
            continue
        sel = (bid == i) & body
        ys, xs = np.nonzero(sel)
        if len(ys) < 40:
            continue
        y, x = int(ys.min() + 1), int(xs.min() + r.integers(2, max(3, xs.max() - xs.min() - 2)))
        dx = 1 if r.random() < 0.5 else -1
        for t in range(int(r.integers(3, 6))):
            if 0 <= y < pc.h and 0 <= x < pc.w and sel[y, x]:
                pc.step[y, x] = K.DEEP
            y += 1
            if t % 2:
                x += dx
    return joint


def bricks(pc, mask, mat, U, V, length=12, course=6, seed=0, **kw):
    lay = layout(U, V, mask, courses=(course,), bond=(length,), seed=seed)
    return blocks(pc, mask, mat, lay, seed=seed, jitter=kw.pop('jitter', 0.3), chips=kw.pop('chips', 0.15), **kw), lay


def moss(pc, area, mat, seed=0, amount=0.5, drip=4, joints=None, lo=K.SHADOW, hi=K.LIGHT, weight=None, cell=4):
    """moss: soft cushions on the faces that look up (area), each lit as a little cushion (its top row light, the body
    base, its lower edge shadow), with short drips hanging into the joints below (`joints`, up to `drip` px). weight (0..1
    per pixel) biases where it grows (the damp foot, a sheltered ledge). Smooth noise, so the cushions have rounded ragged
    edges, and clumps of 5 px or more, never speckle."""
    from scipy import ndimage as ndi
    r = K.rng(seed)
    H, W = area.shape
    n = r.random((H // cell + 3, W // cell + 3))
    n = ndi.zoom(n, cell, order=3)[:H, :W]
    n = ndi.gaussian_filter(n + 0.35 * r.random((H, W)), 1.0)
    n = (n - n.min()) / max(1e-6, n.max() - n.min())
    if weight is not None:
        n = n * (0.35 + 0.65 * weight)
    thr = np.quantile(n[area], 1 - amount) if area.any() else 1
    cover = area & (n >= thr)
    cover = ndi.binary_closing(cover, np.ones((3, 3))) & area      # cushions, not lace: no pinholes, no rings
    cover = ndi.binary_fill_holes(cover) & area
    cover = ndi.binary_opening(cover, np.ones((2, 2)))
    lab, k = ndi.label(cover)
    if k:
        sizes = np.bincount(lab.ravel())
        cover &= sizes[lab] >= 8
    if joints is not None and drip:
        hang = cover.copy()
        for d in range(1, drip + 1):
            sh = np.zeros_like(cover)
            sh[d:] = hang[:-d]
            hang |= sh & joints & (r.random((H, W)) < 0.8 - d * 0.15)
        cover |= hang
    pc.mat[cover] = mat
    st = np.full((H, W), K.BASE)
    up = cover & ~np.vstack([np.zeros((1, W), bool), cover[:-1]])
    dn = cover & ~np.vstack([cover[1:], np.zeros((1, W), bool)])
    rt = cover & ~np.hstack([cover[:, 1:], np.zeros((H, 1), bool)])
    st[dn | rt] = lo
    st[up & ~dn] = hi
    pc.step[cover] = st[cover]
    return cover


def moss_band(pc, area, mat, U, V, v_foot, seed=0, h=(2, 9), cell=9.0, lo=K.SHADOW, hi=K.LIGHT):
    """moss creeping up a wall from the ground: per position along the wall (U) a height between h[0] and h[1] px from a
    smooth wandering profile, so the band rises in rounded cushions and dips between them; filled down to the foot (V =
    v_foot). Its top row lit, the body base, the last rows at the foot a step down. One solid band: no holes, no rings."""
    r = K.rng(seed)
    us = np.where(area, U, np.nan)
    u0, u1 = np.nanmin(us), np.nanmax(us)
    knots = np.arange(u0 - cell, u1 + 2 * cell, cell)
    hk = r.uniform(h[0], h[1], len(knots))
    hk[r.random(len(knots)) < 0.25] = h[0]                     # bare dips between the cushions
    prof = np.interp(np.where(area, U, u0), knots, hk)
    bump = 1.2 * np.abs(np.sin((np.where(area, U, 0) - u0) / cell * np.pi))   # each cushion rounded on top
    top = v_foot - (prof + bump)
    cover = area & (V >= top)
    pc.mat[cover] = mat
    st = np.full(cover.shape, K.BASE)
    up = cover & ~np.vstack([np.zeros((1, cover.shape[1]), bool), cover[:-1]])
    st[up] = hi
    st[cover & (V >= v_foot - 2) & ~up] = lo
    pc.step[cover] = st[cover]
    return cover


def swatch(kind='grey', w=56, h=40, seed=2, mossy=False, odd='warm'):
    """a preview wall: a course of cut stone over brick courses, lit as one flat face"""
    pc = K.Piece(w + 2, h + 2)
    st = pc.add(0, stone_ramp(kind))
    pc.add(1, K.ramp('leaves', 'summer'))
    pc.add(2, stone_ramp(odd))
    yy, xx = pc.yx()
    face = (yy >= 1) & (yy < h + 1) & (xx >= 1) & (xx < w + 1)
    pc.fill(face, st, K.BASE)
    U, V = xx.astype(float), (yy - 1).astype(float)
    cut = face & (yy < 1 + 22)
    lay = layout(U, V, cut, courses=(8, 7, 7), length=(10, 18), seed=seed)
    j1 = blocks(pc, cut, st, lay, seed=seed, odd=2)
    br = face & (yy >= 1 + 22)
    j2, _ = bricks(pc, br, st, U, V - 22, length=12, course=6, seed=seed, odd=2)
    if mossy:
        upf = face & (yy < 1 + 7) | (face & (yy > h - 8))
        moss(pc, upf, 1, seed=seed, amount=0.6, joints=j1 | j2)
    return K.finish(pc)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='stone_kit.png')
    a = ap.parse_args()
    sw = [swatch('grey'), swatch('warm'), swatch('grey', mossy=True), swatch('mossy', mossy=True)]
    one = K.row([K.on_bg(s, pad=4) for s in sw])
    big = K.row([K.on_bg(s, pad=4, scale=4) for s in sw])
    K.save(K.row([one, big], gap=16), a.out)
    print('wrote', a.out)
