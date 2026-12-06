"""fx2x: weather and particles for the 2x world (W0): falling leaves, fireflies at dusk, rain, and the eyes in the woods.

Every particle lives in the world (weather366.js): it has a spot on the ground and a height above it, and drifts with one
wind from the west. Leaves are small lit shapes that turn as they fall, each with a faint shadow on the ground under it.
Fireflies are a 2x2 core with a soft glow on their own layer (self-lit, STANDARD 9). Rain is the game's own grey-blue
(owner: not bright blue): a thin slanted streak with a lighter head per drop, and a splash exactly where it lands; on water
a ring instead. The eyes are a pair of small red glints in the dark under the trees, on the glow layer, only at night.
"""
import math
import numpy as np
from PIL import Image
from wk import RAMPS, hash2

WIND = (1.0, 0.28)      # the slant: x per unit of fall


def leaf_shapes():
    """four turns of a falling leaf, 5-7 px: lit face, dark edge, a stalk pixel"""
    R = {k: RAMPS[k] for k in ('russet', 'straw', 'bark')}
    shapes = [
        ["..aa..", ".abba.", "abbbbc", ".cbbc.", "..cc.d"],
        ["...aa", "..abc", ".abbc", "abbc.", "cc..."],
        ["aabbcc", ".cbbc."],
        [".a.", "abc", "abc", "abc", ".c."],
    ]
    out = []
    for mat in ('russet', 'straw', 'bark'):
        r = R[mat]
        pal = {'a': r[4], 'b': r[3], 'c': r[2], 'd': r[1]}
        for sh in shapes:
            h, w = len(sh), len(sh[0])
            a = np.zeros((h, w, 4), np.uint8)
            for j, row in enumerate(sh):
                for i, ch in enumerate(row):
                    if ch in pal:
                        a[j, i, :3] = pal[ch]
                        a[j, i, 3] = 255
            out.append(Image.fromarray(a, 'RGBA'))
    return out


def falling_leaves(img, trees, n=36, t=0.0, seed=3):
    """leaves dropping from the crowns (trees: list of (x, y_ground, crown_half_width, crown_height)), drifting east"""
    rng = np.random.RandomState(seed)
    shapes = leaf_shapes()
    W, H = img.size
    sh = Image.new('RGBA', (5, 2), (0x32, 0x21, 0x25, 70))
    for k in range(n):
        tx, ty, hw, ch = trees[k % len(trees)]
        ph = (rng.rand() + t * (.16 + .06 * rng.rand())) % 1.0          # how far through its fall
        h0 = ch * (.55 + .4 * rng.rand())
        hgt = h0 * (1 - ph)
        gx = tx + (rng.rand() - .5) * hw * 1.6 + ph * 70 + 6 * math.sin(ph * 9 + k)
        gy = ty + (rng.rand() - .5) * 40
        sx, sy = int(gx), int(gy - hgt)
        turn = int((ph * 14 + k) % 4)
        im = shapes[(k % 3) * 4 + turn]
        if 0 <= sx < W - 8 and 0 <= sy < H - 8:
            img.alpha_composite(sh, (int(gx) - 1, int(gy)))
            img.alpha_composite(im, (sx, sy))


def fireflies(img, spots, n=34, t=0.0, seed=5):
    """a 2x2 pale yellow-green core and a soft glow, blinking (each on for about 60% of its cycle)"""
    rng = np.random.RandomState(seed)
    W, H = img.size
    glow = np.zeros((25, 25, 4), np.uint8)
    yy, xx = np.mgrid[0:25, 0:25]
    d = np.hypot(xx - 12, yy - 12) / 12
    glow[..., 0], glow[..., 1], glow[..., 2] = 214, 236, 120
    glow[..., 3] = (np.clip(1 - d, 0, 1) ** 2 * 120).astype(np.uint8)
    glow = Image.fromarray(glow, 'RGBA')
    core = Image.new('RGBA', (2, 2), (246, 250, 176, 255))
    halo = Image.new('RGBA', (4, 4), (200, 220, 96, 150))
    placed = []
    for k in range(n):
        cx, cy, rx, ry = spots[k % len(spots)]
        ph = (rng.rand() + t * (.3 + .3 * rng.rand())) % 1.0
        on = ph < .6
        x = int(cx + (rng.rand() - .5) * 2 * rx + 10 * math.sin(t * 2 + k))
        y = int(cy + (rng.rand() - .5) * 2 * ry + 6 * math.cos(t * 1.7 + k * 1.3))
        # never two side by side (a pair reads as eyes): keep 26 px across and 12 down from every other
        if not on or any(abs(x - px) < 90 and abs(y - py) < 12 for (px, py) in placed):
            continue
        placed.append((x, y))
        if 12 <= x < W - 13 and 12 <= y < H - 13:
            img.alpha_composite(glow, (x - 12, y - 12))
            img.alpha_composite(halo, (x - 1, y - 1))
            img.alpha_composite(core, (x, y))


def eyes(img, spots):
    """two small red glints a hand apart in the dark under the trees, each with a faint glow"""
    for (x, y) in spots:
        g = np.zeros((19, 19, 4), np.uint8)
        yy, xx = np.mgrid[0:19, 0:19]
        d = np.hypot(xx - 9, yy - 9) / 9
        g[..., 0], g[..., 1], g[..., 2] = 220, 40, 30
        g[..., 3] = (np.clip(1 - d, 0, 1) ** 2 * 110).astype(np.uint8)
        G = Image.fromarray(g, 'RGBA')
        for dx in (0, 9):
            img.alpha_composite(G, (x + dx - 9, y - 9))
            img.alpha_composite(Image.new('RGBA', (3, 2), (255, 96, 70, 255)), (x + dx - 1, y))
            img.alpha_composite(Image.new('RGBA', (1, 1), (255, 220, 200, 255)), (x + dx - 1, y))


def moon_water(img, water, dist, waterline, occ=None, seed=9):
    """the moon on the pond at night, on the glow layer (water reflects the moon; the moonlit wash, made from the unlit
    frame, can't): a few glint lanes of different lengths across the open water, each a run of short pale strokes close
    together, and the waterline under the north bank as a broken two-tone line. Hidden wherever a sprite stands in front."""
    W, H = img.size
    over = np.zeros((H, W, 4), np.uint8)
    rng = np.random.RandomState(seed)
    ys, xs = np.where(water & (dist > 14))
    if len(xs):
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        cx, cy = (x0 + x1) / 2, y0 + (y1 - y0) * .42
        for k, (ln, dy) in enumerate([(150, -9), (96, 3), (52, 14), (34, -20)]):
            lx = cx - ln / 2 + (rng.rand() - .5) * 30
            gy = int(cy + dy)
            x = lx
            while x < lx + ln:
                seg = 3 + int(rng.rand() * 6)
                fade = 1 - abs((x - lx) / ln - .5) * 1.6
                for d in range(seg):
                    xi = int(x + d)
                    if 0 <= gy < H and 0 <= xi < W and water[gy, xi] and dist[gy, xi] > 10:
                        over[gy, xi] = (176, 192, 224, int(150 * max(.25, fade)))
                x += seg + 1 + int(rng.rand() * 3)
    # the waterline: only where the bank faces us (not round the sides), broken into runs of two tones
    side = np.zeros_like(waterline)
    land = ~water
    for dx in (3, 4, 5):
        side |= np.roll(land, dx, axis=1) | np.roll(land, -dx, axis=1)
    wl = waterline & ~side
    xx = np.arange(W)[None, :]
    run = np.sin(xx * .061) + .7 * np.sin(xx * .173 + 1.3)
    over[wl & (run > .35)] = (160, 176, 210, 110)
    over[wl & (run > -.45) & (run <= .35)] = (112, 126, 162, 90)
    if occ is not None:
        over[occ, 3] = 0
    img.alpha_composite(Image.fromarray(over, 'RGBA'))


def rain(img, water_mask, t=0.0, seed=7, cell=44):
    """one drop per patch of ground: a thin slanted streak (tail, lighter head) above its spot, and a splash on the spot"""
    W, H = img.size
    rng = np.random.RandomState(seed)
    ink = (170, 190, 220, 140)
    ink2 = (192, 208, 232, 190)
    spl = (184, 202, 228, 180)
    over = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    px = over.load()
    for gy in range(0, H, cell):
        for gx in range(0, W, cell):
            ph = (rng.rand() + t * 1.4) % 1.0
            x0, y0 = gx + rng.rand() * cell, gy + rng.rand() * cell
            if ph < .82:
                hgt = 220 * (1 - ph / .82)
                ln = 12
                for i in range(ln):
                    yy = int(y0 - hgt - i)
                    xx = int(x0 - hgt * WIND[1] - i * WIND[1])
                    if 0 <= xx < W and 0 <= yy < H:
                        px[xx, yy] = ink2 if i < 3 else ink
            else:
                k = (ph - .82) / .18
                xi, yi = int(x0), int(y0)
                if 0 < yi < H - 3 and 3 < xi < W - 4:
                    if water_mask[yi, xi]:
                        r = 2 + int(k * 4)
                        for a in range(0, 360, 20):
                            xx, yy = int(xi + r * math.cos(math.radians(a))), int(yi + r * .4 * math.sin(math.radians(a)))
                            if 0 <= xx < W and 0 <= yy < H:
                                px[xx, yy] = spl
                    else:
                        w = 1 + int(k * 3)
                        for (dx, dy) in [(-w, 0), (w, 0), (-1, -1), (1, -1), (0, -2) if k < .5 else (0, 0)]:
                            px[xi + dx, yi + dy] = spl
    img.alpha_composite(over)
