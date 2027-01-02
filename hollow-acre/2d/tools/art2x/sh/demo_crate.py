#!/usr/bin/env python3
"""demo_crate.py: a small wooden crate made only with the master ramps and the shared rules, at our 2x world density: the
worked example of how a generator uses ramps.py and rules.py (Phase F2/F3), and the owner sheet's demo piece.

    python3 -I demo_crate.py --out crate.png [--shadow]

Steps: block the parts (a lit top face, a front of three planks between two corner posts, iron corner brackets and nails),
shade each part as a volume lit from the top left with its own ramp, add a little grain as 3-4 px streaks, then the rules:
inner lines where parts overlap, the warm-brown outline lightened on lit edges, small clusters melted, and (optionally) the
soft drop shadow.
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
import ramps as RP  # noqa: E402
import rules as R  # noqa: E402

W, H = 58, 62
TOP, PLANK, POST, IRON = 0, 1, 2, 3


def crate(seed=4):
    wood, wood_l, iron = RP.ramp('wood', 'mid'), RP.ramp('wood', 'light'), RP.ramp('metal', 'iron')
    img = np.zeros((H, W, 4), np.uint8)
    mat = np.full((H, W), -1)
    part = np.full((H, W), -1)
    x0, x1, yt, yf, yb = 5, 53, 6, 19, 58          # left, right, top of the lid, top of the front, bottom

    def put(mask, p, m, ramp, bias=0.0, lit_max=4):
        st = R.step_for(np.clip(R.dome_light(mask) * 0.7 + 0.3 * (1 - np.linspace(0, 1, W))[None, :] + bias, 0, 1))
        st = np.clip(st, 2, lit_max)
        img[mask, :3] = np.array(ramp, np.uint8)[st[mask]]
        img[mask, 3] = 255
        mat[mask], part[mask] = m, p
    yy, xx = np.mgrid[0:H, 0:W]
    # the lid seen from above: a slanted top face, lit (light step), its boards running across
    top = (yy >= yt) & (yy < yf) & (xx >= x0 + (yf - yy) // 3) & (xx < x1 - (yf - yy) // 3)
    put(top, TOP, 0, wood_l, bias=0.35)
    # the front: three planks between two corner posts
    front = (yy >= yf) & (yy < yb) & (xx >= x0) & (xx < x1)
    put(front, PLANK, 1, wood, bias=-0.05)
    for py in (yf + 13, yf + 26):                   # the gaps between planks: the deep step (as the plank's own shadow)
        img[py, x0:x1, :3] = wood[1]
        img[py + 1, x0:x1, :3] = wood[2]
    posts = front & ((xx < x0 + 7) | (xx >= x1 - 7))
    put(posts, POST, 1, wood, bias=0.1)
    # grain: short streaks in the shadow step (3-4 px, never single)
    rng = np.random.default_rng(seed)
    for _ in range(14):
        y, x = int(rng.integers(yf + 2, yb - 2)), int(rng.integers(x0 + 9, x1 - 12))
        if (part[y, x:x + 4] == PLANK).all() and (img[y, x:x + 4, :3] != wood[1]).all():
            img[y, x:x + int(rng.integers(3, 5)), :3] = wood[2]
    for _ in range(5):
        y, x = int(rng.integers(yt + 3, yf - 3)), int(rng.integers(x0 + 8, x1 - 12))
        if (part[y, x:x + 4] == TOP).all():
            img[y, x:x + 4, :3] = wood_l[3]
    # iron brackets on the four front corners, with nails (2 px, the highlight over the light step)
    nails = np.zeros((H, W), bool)
    for (bx, by) in ((x0, yf), (x1 - 7, yf), (x0, yb - 7), (x1 - 7, yb - 7)):
        br = (yy >= by) & (yy < by + 7) & (xx >= bx) & (xx < bx + 7)
        put(br, IRON + (bx > W // 2) + 2 * (by > H // 2), 2, iron, bias=0.15, lit_max=4)
        img[by, bx:bx + 7, :3] = iron[4]                       # a bevel: lit top and left, shaded bottom and right
        img[by:by + 7, bx, :3] = iron[4]
        img[by + 6, bx + 1:bx + 7, :3] = iron[2]
        img[by + 1:by + 7, bx + 6, :3] = iron[2]
        ny, nx = by + 3, bx + 3
        img[ny, nx:nx + 2, :3] = iron[5]                       # a nail head: a 2 px glint over its shadow
        img[ny + 1, nx:nx + 2, :3] = iron[1]
        nails[ny:ny + 2, nx:nx + 2] = True
    ramps = {0: wood_l, 1: wood, 2: iron}
    z = {TOP: 0, PLANK: 1, POST: 2}
    for k in range(IRON, IRON + 4):
        z[k] = 3
    img = R.inner_lines(img, mat, ramps, parts=part, z=z)
    img = R.outline(img, mat, ramps)
    img = R.melt_clusters(img, 3, mat=mat, protect=nails)
    return img, mat


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='demo_crate.png')
    ap.add_argument('--shadow', action='store_true')
    a = ap.parse_args()
    img, _ = crate()
    if a.shadow:
        img = R.drop_shadow(img)
    Image.fromarray(img, 'RGBA').save(a.out)
    print('wrote', a.out)
