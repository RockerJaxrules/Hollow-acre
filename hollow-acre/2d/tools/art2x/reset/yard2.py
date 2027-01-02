#!/usr/bin/env python3
"""yard2.py: the farmhouse yard, ROUND 2: composes it at the game's camera (640 x 360 game pixels, shown at 2x), lights it,
checks it, keeps round 1's locks and exports the pieces for the valley builder.

    python3 yard2.py show <outdir>      the yard by day, dusk, night and in grey, at 2x
    python3 yard2.py lock               writes locked/yard_house_r1, yard_well_r1 and yard_fence_r1 (never over one)
    python3 yard2.py check              the locks, seams, repeats, palettes, outlines, values, the lamp's lead, the seeds
    python3 yard2.py export <outdir>    PNG + yard.json
Nothing here writes into spr/."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import yard as Q1
import yard_f as Y
import yard2_f as Z

VW, VH = 640, 360
HX, HY = 204, 2                                       # the house's canvas in the view
HER = (352, 262)
PLOT = (34, 226, 5, 3)
WETS = {(1, 0), (2, 0), (1, 1), (2, 1), (3, 1)}
OAK = (74, 164, 5)                                    # foot x, y, seed
WELL = (570, 226)
LANE = [(296, 226), (318, 252), (360, 284), (404, 322), (440, 384)]
I = lambda c: Image.fromarray(c if isinstance(c, np.ndarray) else c.a)


def field(w, h, n, seed):
    g = np.random.default_rng(seed).random((h // n + 4, w // n + 4))
    return ndi.zoom(g, n, order=3)[n:n + h, n:n + w] - .5


def seg(pts, xs, ys, sq=1.2):
    """distance to a bent line, how far along it, and which side"""
    d, t0, s0 = np.full(xs.shape, 1e9), np.zeros(xs.shape), np.zeros(xs.shape)
    run = 0
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = np.hypot(bx - ax, by - ay)
        t = np.clip(((xs - ax) * (bx - ax) + (ys - ay) * (by - ay)) / L ** 2, 0, 1)
        dx, dy = xs - ax - t * (bx - ax), (ys - ay - t * (by - ay)) * sq
        q = np.hypot(dx, dy)
        k = q < d
        d[k], t0[k] = q[k], (run + t * L)[k]
        s0[k] = np.sign(dx * (by - ay) - dy * (bx - ax))[k]
        run += L
    return d, t0, s0


def bare():
    """the bare ground: the yard at the steps, the lane to the gate, paths to the well, the plot and the wood"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    j = field(VW, VH, 40, 1) * 22 + field(VW, VH, 15, 2) * 9
    lane, _, _ = seg(LANE, xs, ys)
    m = lane - 27
    for pts, r in (([(292, 226), (322, 240), (372, 250)], 26), ([(360, 256), (440, 246), (504, 238), (556, 232)], 14), ([(306, 246), (250, 256), (200, 262)], 9), ([(470, 240), (478, 214), (486, 196)], 9)):
        m = np.minimum(m, seg(pts, xs, ys)[0] - r)
    m = np.minimum(m, np.hypot((xs - 556) / 1.5, ys - 226) - 26)
    m = np.minimum(m, np.hypot((xs - 488) / 1.6, ys - 190) - 19)
    return ndi.gaussian_filter(m + j, 1.6) < 0


LEAF = [('#d9a04a', '#b87838', '#8a5a34'), ('#c97a3a', '#a55a32', '#75422f'), ('#b98a44', '#94683a', '#6d4c36')]          # fallen leaves: lit, body, shade


def ground(parts=False):
    """the yard's painted ground: two flat textures, then everything strewn by place. Nothing here repeats"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    m = bare()
    a = np.zeros((VH, VW, 3), np.uint8)
    a[:] = Y.rgb(Z.GR[2])
    d_in = ndi.distance_transform_edt(m)
    rag = field(VW, VH, 9, 5) * 9 + field(VW, VH, 4, 6) * 5
    # the field: broad patches where it grows thicker, a hair darker, their edges in blades (laid below)
    thick = field(VW, VH, 74, 11) + .55 * field(VW, VH, 30, 12)
    # the dirt: trodden pale down its middle, damp and dark along its edge
    a[m] = Y.rgb(Z.DR[2])
    a[m & (d_in > 11 + rag * 1.1) & (field(VW, VH, 26, 7) + .3 * field(VW, VH, 9, 8) > -.12)] = Y.rgb(Z.DR[3])
    rng = np.random.default_rng(77)
    # the ruts: two wheels, down the lane, breaking off and wandering; each a dark bed with a lip in the sun on its far side
    ld, lt, ls = seg(LANE, xs, ys)
    wander = 2.2 * np.sin(lt * .06) + 1.1 * np.sin(lt * .17 + 1)
    for side, off, ph in ((1, 11, 0), (-1, 11.5, 2.2)):
        q = ld * ls * side - off - wander * side
        wid = 2.0 + .8 * np.sin(lt * .11 + ph)
        live = m & (lt > 26) & (np.sin(lt * .075 + ph) + .8 * np.sin(lt * .21 + ph * 2) > -1.4) & (ls == side)
        a[live & (np.abs(q) <= wid)] = Y.rgb(Z.M(Z.DR[1], Z.DR[2], .25))
        a[live & (np.abs(q + side * 1.2) <= .5) & (np.sin(lt * .13 + ph * 3) > .25)] = Y.rgb(Z.M(Z.DR[0], Z.DR[1], .4))
        lip = live & (q * side > wid) & (q * side <= wid + 1.2) & (np.sin(lt * .3 + ph) > -.4)
        a[lip] = Y.rgb(Z.DR[4])
    a = edges(a, m, np.random.default_rng(3))
    im = Image.fromarray(a).convert('RGBA')
    lay = []                                                                             # (row, image, x, y): low growth, drawn back to front
    # stones: along the edges of the lane and the yard, in twos and threes, never in the middle
    put = []
    ey, ex = np.nonzero(m & (d_in > 2) & (d_in < 8))
    for i in rng.permutation(len(ey)):
        if len(put) >= 17:
            break
        x, y = ex[i], ey[i]
        if y < 226 and 200 < x < 440 or any((x - p) ** 2 + (y - q) ** 2 < 620 for p, q in put):
            continue
        put.append((x, y))
        for n in range(int(rng.integers(1, 4))):
            k = int(rng.choice([0, 1, 3])) if n == 0 else int(rng.choice([2, 4, 1]))
            lay.append((y + 3, I(Z.stone(k)), int(x + n * rng.uniform(5, 8) - 4), int(y + rng.uniform(-3, 3)) - 3))
    # crumbs and scuffs on the dirt
    for _ in range(70):
        x, y = int(rng.integers(0, VW)), int(rng.integers(0, VH))
        if m[y, x] and d_in[y, x] > 3:
            c = Z.DR[1] if rng.random() < .7 else Z.DR[4]
            for (u, v) in (((0, 0), (1, 0), (2, 1)), ((0, 0), (1, 0)), ((0, 1), (1, 0), (2, 0), (3, 0)))[int(rng.integers(0, 3))]:
                if 0 <= x + u < VW and 0 <= y + v < VH and m[y + v, x + u]:
                    im.putpixel((x + u, y + v), Y.rgb(c) + (255,))
    # the grass: thick where thick says, along the edges of the bare ground, at the foot of the fences and the walls
    near = np.zeros((VH, VW))
    for (x0, y0, x1, y1) in ((0, 188, 200, 196), (0, 190, 10, 360), (452, 122, 640, 130), (430, 196, 452, 214), (204, 208, 272, 214), (0, 340, 392, 352), (508, 340, 640, 352)):
        near = np.maximum(near, np.exp(-(np.clip(np.maximum(x0 - xs, xs - x1), 0, None) ** 2 + np.clip(np.maximum(y0 - ys, ys - y1), 0, None) ** 2) / 90))
    d_out = ndi.distance_transform_edt(~m)
    edge_ = np.exp(-((d_out - 4) / 5) ** 2) * (field(VW, VH, 24, 9) > -.02)
    dens = np.clip((thick - .10) * 2.6, 0, 1) + near * .55 + edge_ * .75
    plot = (xs > PLOT[0] - 6) & (xs < PLOT[0] + PLOT[2] * 32 + 6) & (ys > PLOT[1] - 4) & (ys < PLOT[1] + PLOT[3] * 32 + 10)
    dens[plot] = 0
    dens[m] = 0
    house = (xs > HX + 2) & (xs < HX + 228) & (ys > 60) & (ys < HY + Y.FOOT)
    dens[house] = 0
    pts = {}
    N = 0
    for _ in range(52000):                                                                # tufts, by the density of the place
        x, y = rng.uniform(2, VW - 2), rng.uniform(4, VH + 6)
        v = dens[min(VH - 1, int(y)), int(x)]
        if rng.random() > v * v * .9 + .0045:
            continue
        if m[min(VH - 1, int(y)), int(x)] or house[min(VH - 1, int(y)), int(x)] or plot[min(VH - 1, int(y)), int(x)]:
            continue
        dm = 5.5 if v > .75 else 8 if v > .35 else 15
        gx, gy = int(x // 16), int(y // 16)
        if any((x - a_) ** 2 + ((y - b_) * 1.6) ** 2 < dm * dm for u in (-1, 0, 1) for w in (-1, 0, 1) for a_, b_ in pts.get((gx + u, gy + w), ())):
            continue
        pts.setdefault((gx, gy), []).append((x, y))
        N += 1
        k = int(rng.integers(0, 4)) if v > .55 else int(rng.choice([2, 3, 4, 5]))
        dry = rng.random() < (.30 if thick[min(VH - 1, int(y)), int(x)] < 0 else .10)
        lay.append((y, I(Z.tuft(k, dry)), int(x) - 5, int(y) - 9))
    # single strokes over the open field, a tone off it: a surface, not a pattern
    for _ in range(520):
        x, y = int(rng.integers(1, VW - 5)), int(rng.integers(2, VH - 5))
        if m[y:y + 4, x:x + 4].any() or house[y, x] or plot[y, x] or field_ok(thick, y, x, rng):
            continue
        c = Z.M(Z.GR[1], Z.GR[2], .55) if rng.random() < .7 else Z.M(Z.GR[3], Z.GR[2], .5)
        for (u, v) in Y.BL[int(rng.integers(0, 6))]:
            im.putpixel((x + u, min(VH - 1, y + v)), Y.rgb(c) + (255,))
    # leaves: under the oak and blown against the fence, the creeper, the pile
    for (cx, cy, rx, ry, n) in ((88, 172, 70, 22, 46), (160, 186, 40, 9, 14), (438, 214, 26, 9, 12), (24, 200, 22, 12, 9), (560, 122, 44, 8, 9), (520, 176, 26, 8, 6), (300, 330, 36, 16, 6)):
        for _ in range(n):
            t, r = rng.uniform(0, 6.283), rng.uniform(0, 1) ** .7
            x, y = cx + np.cos(t) * r * rx, cy + np.sin(t) * r * ry
            if 0 <= x < VW - 6 and 0 <= y < VH - 5 and not plot[int(y), int(x)]:
                g = Y.LF[int(rng.integers(0, 3)) if r < .55 else int(rng.integers(3, 5))]
                c = Y.Cv(7, 6)
                p = LEAF[int(rng.integers(0, 3))]
                c.grid(0, 0, g, {'d': p[0], 'c': p[1], 'b': p[2]})
                lay.append((y - 4, I(c), int(x), int(y)))
    for (_, t, x, y) in sorted(lay, key=lambda q: q[0]):
        paste(im, t, x, y)
    return (im, m, N) if parts else im


def field_ok(thick, y, x, rng):
    return rng.random() > .35 + 1.4 * np.clip(thick[y, x] + .15, 0, 1)


def edges(a, m, rng):
    """the lip: the dirt lies a thumb lower. Under a bank its first two rows are in shade, the shade itself uneven; at the near
    side only a thin pale rim where the grass has let go"""
    H, W = m.shape
    up = np.zeros_like(m)
    n = np.round(1.6 + field(W, H, 11, 41) * 3).astype(int)
    for k in (1, 2, 3):
        up |= m & np.pad(~m, ((k, 0), (0, 0)), constant_values=False)[:H] & (n >= k)
    a[up] = Y.rgb(Z.DR[0])
    r2 = m & ~up & np.pad(up, ((1, 0), (0, 0)))[:H] & (field(W, H, 5, 43) > -.05)
    a[r2] = Y.rgb(Z.DR[1])
    lf = m & ~up & np.pad(~m, ((0, 0), (1, 0)), constant_values=False)[:, :W]
    a[lf] = Y.rgb(Z.DR[1])
    dn = m & np.pad(~m, ((0, 1), (0, 0)), constant_values=False)[1:] & (field(W, H, 6, 44) > 0)
    a[dn] = Y.rgb(Z.DR[4])
    # short blades all along it, longer in runs
    b = ~m & ndi.binary_dilation(m)
    s = ndi.gaussian_filter(m.astype(float), 2.5)
    gy, gx = np.gradient(s)
    run = field(W, H, 13, 45)
    ys, xs = np.nonzero(b)
    for i in rng.permutation(len(ys)):
        y, x = ys[i], xs[i]
        if rng.random() > .30 + run[y, x] * 1.3:
            continue
        nx, ny = gx[y, x], gy[y, x]
        q = np.hypot(nx, ny) + 1e-6
        nx, ny = nx / q, ny / q
        L = int(rng.integers(2, 5))
        if ny > .5:
            dx, dy, c, L = nx * .6 + rng.choice([-.4, .5]), .9, Z.GR[1] if rng.random() < .6 else Z.GR[0], L - 1
        elif ny < -.35:
            dx, dy, c = nx * .4 + rng.uniform(-.2, .6), -1, Z.GR[(2, 2, 3, 4)[int(rng.integers(0, 4))]]
        else:
            dx, dy, c = np.sign(nx) * .8, -.7 if rng.random() < .7 else .3, Z.GR[1] if nx > 0 else Z.GR[2]
        for q in range(L + 1):
            X, Y_ = int(round(x + dx * q)), int(round(y + dy * q))
            if 0 <= X < W and 0 <= Y_ < H:
                a[Y_, X] = Y.rgb(c)
    return a


def paste(im, t, x, y):
    x0, y0 = max(0, -x), max(0, -y)
    x1, y1 = min(t.width, im.width - x), min(t.height, im.height - y)
    if x1 > x0 and y1 > y0:
        im.alpha_composite(t.crop((x0, y0, x1, y1)), (x + x0, y + y0))


def rows():
    """what stands: (sort row, piece, its canvas x, y, its foot's shadow or None)"""
    L = Z.house2() if POLISH['house'] else Y.house()
    F, V = Y.fence(), Z.fence_away()
    A = [('house_back', Y.WALLF + HY, L['back'], HX, HY), ('house_front', Y.DECKF + 1 + HY, L['front'], HX, HY), ('house_wing', Y.FOOT + HY, L['wing'], HX, HY)]
    A.append(('oak', OAK[1], Z.oak(OAK[2]), OAK[0] - Z.OW // 2, OAK[1] - (Z.OH - 8)))
    w = Z.well2() if POLISH['well'] else Y.well()
    A.append(('well', WELL[1], w, WELL[0] - 34, WELL[1] - 87))
    h = lambda k, x, y: A.append(('fence', y, F[k], x - 5, y - Y.FFOOT))
    for q, k in enumerate(('h_b', 'h_a', 'h_c')):
        h(k, 8 + 64 * q, 192)
    h('end', 200, 192)
    for (k, y, n) in (('v_a', 245, 53), ('v_b', 298, 53), ('v_a', 351, 53)):                             # three short bays, to meet the front corner
        A.append(('fence_v', y, Z.short_bay(V[k], n), 8 - 7, y - 99))
    for q, k in enumerate(('h_down', 'h_a', 'h_c', 'h_b')):
        h(k, 454 + 64 * q, 122)
    for q, k in enumerate(('h_c', 'h_b', 'h_a', 'h_b', 'h_c', 'h_a')):                               # the front fence, and the gap where the lane goes out
        h(k, 8 + 64 * q, 352)
    h('end', 392, 352)
    h('h_a', 522, 352)
    h('h_c', 586, 352)
    B = lambda n, y, c, x, fy: A.append((n, y, c, x, y - fy))
    B('woodpile', 168, Z.woodpile(), 458, 44)
    B('block', 210, Z.block(), 466, 45)
    B('box', 348, Z.box(), 462, 53)
    for (k, s, x, y) in (('gold', 2, 604, 158), ('green', 3, 152, 176), ('green', 6, 606, 338), ('gold', 5, 198, 338)):
        B('bush', y, Z.bush(k, s), x, Z.BUH - 5)
    for q, (x, y) in enumerate(((20, 194), (68, 195), (138, 195), (186, 196), (18, 262), (20, 330), (84, 354), (150, 355), (216, 354), (282, 355), (330, 353), (536, 355), (600, 356), (468, 125), (534, 126), (598, 125), (214, 214), (262, 215), (396, 213), (440, 212),
                                (462, 171), (531, 170), (462, 212), (538, 229), (604, 231), (458, 350))):
        B('wisp', y, Z.wisp(40 + q, 7 + q % 5, 13 + (q * 5) % 9), x - 13, 26)
    A.append(('crow', 193, Z.crow(), 104, 192 - 24 - 12))
    A.append(('her', HER[1], np.asarray(Q1.her()), HER[0] - 24, HER[1] - 61))
    # his last turnips, in today's art until the crops are drawn
    S = os.path.join(HERE, '..', '..', '..', 'spr', 'lpc', 'obj')
    for (i, j, k) in ((0, 0, 1), (1, 0, 3), (2, 0, 2), (3, 0, 3), (4, 0, 1), (0, 1, 2), (1, 1, 3), (2, 1, 1), (3, 1, 2), (1, 2, 0), (4, 2, 0)):
        f = os.path.join(S, 'turnip_%d.png' % k)
        if CROPS['on'] and os.path.exists(f):
            t = Image.open(f).convert('RGBA')
            A.append(('crop', PLOT[1] + j * 32 + 28, np.asarray(t), PLOT[0] + i * 32 + 16 - t.width // 2, PLOT[1] + j * 32 + 29 - t.height))
    return A


POLISH = {'house': True, 'well': True, 'shadow': True, 'moon': True}
CROPS = {'on': True}


# the shadow at each thing's foot: centre from its foot (dx, dy), half sizes, how far it is drawn out, strength
SHADE = {'well': (0, -8, 27, 9, 14, 84), 'fence': (0, -1, 5, 2.4, 6, 70), 'fence_v': (0, -1, 5.5, 2.6, 6, 70), 'bush': (0, -4, 23, 6, 7, 78), 'woodpile': (0, -3, 31, 5, 9, 84),
         'block': (0, -5, 17, 6, 7, 84), 'box': (0, -4, 24, 5, 9, 84), 'her': (0, -1, 10, 3.6, 5, 84)}
FEET = {'fence': 5, 'fence_v': 7, 'bush': 28, 'woodpile': 36, 'block': 22, 'box': 30, 'her': 24, 'well': 34}


def shade(n):
    """(image, x, y): a thing's shadow, and where its top left goes from the thing's foot"""
    dx, dy, rx, ry, out, a = SHADE[n]
    yy, xx = np.mgrid[0:int(2 * ry + 3), 0:int(2 * rx + 3)]
    m = ((xx - rx - 1) / rx) ** 2 + ((yy - ry - 1) / ry) ** 2 <= 1
    return Q1.shadow_of(m, out, dy=.34, a=a), dx - rx - 1, dy - ry - 1


def oak_shade():
    """a broad broken shade, its edge in lobes, the sun coming through: top left at (-78, -34) from the foot"""
    yy, xx = np.mgrid[0:90, 0:190].astype(float)
    f = np.maximum.reduce([1 - ((xx - a) / p) ** 2 - ((yy - b) / q) ** 2 for a, b, p, q in ((70, 42, 58, 24), (112, 48, 56, 25), (92, 34, 60, 22), (44, 50, 30, 16), (146, 44, 30, 15))])
    n = field(190, 90, 12, 61) + .6 * field(190, 90, 5, 62)
    s = np.zeros((90, 190, 4), np.uint8)
    s[..., :3] = (38, 26, 44)
    s[..., 3] = np.where((f + n * .55 > .06) & ~((n > .36) & (f < .75)), 84, 0)
    return s


def shadows(who=True):
    """every ground shadow on one layer, so none adds up: soft-edged, down and to the right"""
    lay = np.zeros((VH + 120, VW + 160, 4), np.uint8)

    def add(s, x, y):
        x, y = x + 40, y + 40
        a = s[max(0, -y):, max(0, -x):]
        x, y = max(0, x), max(0, y)
        a = a[:max(0, lay.shape[0] - y), :max(0, lay.shape[1] - x)]
        r = lay[y:y + a.shape[0], x:x + a.shape[1]]
        k = a[..., 3] > r[..., 3]
        r[k] = a[k]

    if POLISH['shadow']:
        add(Z.gable_shadow(), HX, HY)
    else:
        add(Q1.shadow_of(Q1.house_foot(), 30), HX, HY)
    add(oak_shade(), OAK[0] - 78, OAK[1] - 34)
    for (n, y, c, x, _) in rows():
        if n in SHADE and (n != 'her' or who):
            q, dx, dy = shade(n)
            add(q, int(x + FEET[n] + dx), int(y + dy))
    return lay[40:40 + VH, 40:40 + VW]


def unlit(sun=1.0, who=True):
    im = GROUND()
    px, py, nx, ny = PLOT
    for j in range(ny):
        for i in range(nx):
            ed = (j > 0, j < ny - 1, i > 0, i < nx - 1)
            wn = tuple((i + a, j + b) in WETS for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))) if (i, j) in WETS else None
            paste(im, I(Z.soil2(i, j, *ed, wn)), px + i * 32, py + j * 32)
            paste(im, I(rim2(i, j, *ed)), px + i * 32 - 4, py + j * 32 - 4)
    s = shadows(who)
    s[..., 3] = np.round(s[..., 3] * sun)
    im.alpha_composite(Image.fromarray(s))
    for (n, y, c, x, yy) in sorted(rows(), key=lambda r: r[1]):
        if n != 'her' or who:
            paste(im, I(c), x, yy)
    return im


_G = {}


def GROUND():
    if 'g' not in _G:
        _G['g'] = ground()
    return _G['g'].copy()


def rim2(i, j, *ed):
    """round 1's rim in round 2's greens"""
    c = Y.soil_rim(i, j, *ed)
    for a, b in zip(Y.GRASS + [Y.SOIL[1], Y.SOIL[2]], (Z.GR[0], Z.GR[1], Z.GR[2], Z.GR[3], Z.SO[1], Z.SO[2])):
        c.a[(c.a[..., 3] > 0) & (c.a[..., :3] == np.array(Y.rgb(a), np.uint8)).all(-1), :3] = Y.rgb(b)
    return c


# ---------------------------------------------------------------- light
def lamp_light():
    """round 1's lamp, reaching further along the boards and with no hot spot out on the grass"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    x0, y0, x1, y1 = [v + o for v, o in zip(Y.LW, (HX + 1, HY, HX + 1, HY))]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 6
    foot = Y.FOOT + HY
    r = np.hypot((xs - cx) / 1.25, ys - cy)
    wall = np.clip(1.02 * np.exp(-(r / 46) ** 1.5), 0, .85) * (ys <= foot)
    wall *= 1 - .6 * ((ys < 112 + HY) & (np.abs(xs - cx) < 60))
    dy = (ys - foot + 6) / 112
    fan = 32 + 50 * np.clip(dy, 0, 2)
    pool = np.clip(1 - np.clip(dy, 0, 9), 0, 1) ** 1.25 / (1 + np.exp((np.abs(xs - cx - 4 * dy) - fan) / (6 + 13 * np.clip(dy, 0, 1)))) * (dy > 0) * np.clip((ys - foot + 6) / 7, 0, 1)
    for off in (-14, 14):
        b = off * (1 + 1.5 * np.clip(dy, 0, 2))
        pool *= 1 - .22 * np.exp(-((xs - cx - b) / (2.2 + 4 * np.clip(dy, 0, 1))) ** 2) * (dy > .06)
    spread = np.exp(-(((xs - cx) / 150) ** 2 + ((ys - foot - 26) / 84) ** 2) * 1.6) * .24
    k = np.maximum(wall, pool)
    return np.clip(k + spread * (1 - k), 0, 1)


def edges_night(who=True):
    """the moon's crisp edge on everything that stands, back to front, hidden by what is in front; none where the lamp reaches"""
    e = np.zeros((VH + 60, VW + 60, 4), np.uint8)
    for (n, y, c, x, yy) in sorted(rows(), key=lambda r: r[1]):
        if n in ('wisp', 'crop', 'crow') or n == 'her' and not who:
            continue
        cc = c
        if isinstance(c, np.ndarray):
            cc = Y.Cv(c.shape[1], c.shape[0])
            cc.a = c
        k = {'oak': .55, 'bush': .45, 'fence': .8, 'fence_v': .8}.get(n, 1)
        a = Z.moon(cc, k)
        m = cc.m
        X, Y_ = x + 30, yy + 30
        x0, y0 = max(0, -X), max(0, -Y_)
        m, a = m[y0:, x0:], a[y0:, x0:]
        X, Y_ = max(0, X), max(0, Y_)
        m, a = m[:max(0, e.shape[0] - Y_), :max(0, e.shape[1] - X)], a[:max(0, e.shape[0] - Y_), :max(0, e.shape[1] - X)]
        r = e[Y_:Y_ + m.shape[0], X:X + m.shape[1]]
        r[m] = a[m]
    return e[30:30 + VH, 30:30 + VW].astype(np.float32) / 255


def lit(base, mode, who=True):
    a = np.asarray(base.convert('RGB')).astype(np.float32) / 255
    if mode == 'day':
        return base.convert('RGB')
    L = lamp_light()[..., None]
    lum = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    warm = (a * .72 + lum * .28) * np.array([1.0, .74, .45]) * L                                  # green goes to amber, never to chartreuse
    if mode == 'dusk':                                                                           # light on what faces it, violet everywhere else
        t = np.clip((lum - .44) / .36, 0, 1)
        t = t * t * (3 - 2 * t)
        o = a * (np.array([112, 122, 184]) / 255 * (1 - t) + np.array([250, 178, 128]) / 255 * t) * .92 + np.array([.030, .018, .055]) + warm * .55
    else:
        o = warm + Q1.moon((a * 255).astype(np.uint8))
        if POLISH['moon']:
            e = edges_night(who)
            k = e[..., 3:] * (1 - np.clip(L * 2.2, 0, 1))
            o = 1 - (1 - np.clip(o, 0, 1)) * (1 - e[..., :3] * k)
    g = Image.new('RGBA', (VW, VH))
    paste(g, I(Q1.glowlayer()), HX, HY)
    ga = np.asarray(g).astype(np.float32) / 255
    al = ga[..., 3:]
    o = o * (1 - al) + ga[..., :3] * al
    bl = ndi.gaussian_filter(ga[..., :3] * al, (9, 9, 0)) * (.30 if mode == 'night' else .16)
    o = 1 - (1 - np.clip(o, 0, 1)) * (1 - bl * np.array([1, .72, .38]))
    return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8))


def views():
    b, n = unlit(), unlit(sun=.30)
    return {'day': lit(b, 'day'), 'dusk': lit(b, 'dusk'), 'night': lit(n, 'night')}


def show(out):
    os.makedirs(out, exist_ok=True)
    v = views()
    for m, im in v.items():
        Q1.x2(im).save(os.path.join(out, 'yard2_%s.png' % m))
    Q1.x2(Q1.grey(v['day'])).save(os.path.join(out, 'yard2_grey.png'))


# ---------------------------------------------------------------- round 1's locks
LOCKS = {'yard_house_r1': (lambda: {**{k: v for k, v in Y.house().items()}, 'lamp': Q1.glowlayer()}, 'the house: day 7.5 / 7, night 7 / 7; the hidden houses 7 and 7.5'),
         'yard_well_r1': (lambda: {'well': Y.well()}, 'the well: 6.5 / 6.5; the hidden well 5.5 / 6'),
         'yard_fence_r1': (lambda: {k: v for k, v in Y.fence().items() if k[0] != 'v'}, "the fence's run across: 5.5 / 5.5; the hidden post 5 / 5")}


def lock():
    for n, (f, note) in LOCKS.items():
        d = os.path.join(HERE, 'locked', n)
        if os.path.exists(d):
            print(n, 'is locked already')
            continue
        os.makedirs(d)
        P = f()
        for k, c in P.items():
            I(c).save(os.path.join(d, k + '.png'))
        json.dump({'piece': n, 'round': 1, 'scores': note, 'drawn_by': 'yard_f.py', 'files': {k: [c.w, c.h] for k, c in P.items()}}, open(os.path.join(d, 'item.json'), 'w'), indent=1)
        print(n, 'locked:', ', '.join(P))


def check_locks():
    out = []
    for n, (f, _) in LOCKS.items():
        d = os.path.join(HERE, 'locked', n)
        df = 0
        for k, c in f().items():
            a = np.asarray(Image.open(os.path.join(d, k + '.png')).convert('RGBA'))
            b = c.a.copy()
            a = np.where(a[..., 3:] > 0, a, 0)
            b = np.where(b[..., 3:] > 0, b, 0)
            df += int((a != b).any(-1).sum()) if a.shape == b.shape else 10 ** 6
        out.append((n, df))
    return out


# ---------------------------------------------------------------- the checks
def repeats(im, lo=26):
    """how much of a picture comes again somewhere else in it: the highest autocorrelation at any shift over lo pixels"""
    a = Q1.lum(np.asarray(im)[..., :3])
    a = a - a.mean()
    H, W = a.shape
    f = np.fft.rfft2(a, (2 * H, 2 * W))
    r = np.fft.irfft2(f * np.conj(f), (2 * H, 2 * W))
    n = np.fft.rfft2(np.ones((H, W)), (2 * H, 2 * W))
    c = np.fft.irfft2(n * np.conj(n), (2 * H, 2 * W))
    k = r / np.maximum(c, 1) / a.var()
    dy = np.minimum(np.arange(2 * H), 2 * H - np.arange(2 * H))[:, None]
    dx = np.minimum(np.arange(2 * W), 2 * W - np.arange(2 * W))[None]
    ok = (np.hypot(dy, dx) > lo) & (c > H * W * .25)
    return float(k[ok].max())


def check():
    bad = []

    def say(ok, s):
        print(('ok    ' if ok else 'FAIL  ') + s)
        if not ok:
            bad.append(s)
    for n, d in check_locks():
        say(d == 0, 'lock %s: %d px differ' % (n, d))
    # the ground
    g, m, n = ground(parts=True)
    a = np.asarray(g.convert('RGB'))
    old, _ = Q1.ground()
    box_ = (slice(0, 180), slice(440, 640))
    say(repeats(a) < .5 and repeats(a[box_]) < .3, 'the painted ground: the most any shift matches it %.2f, its open field %.2f (round 1: %.2f and %.2f); %d tufts' % (
        repeats(a), repeats(a[box_]), repeats(old), repeats(old[box_]), n))
    say(not (a == np.array(Y.rgb(Y.OUT))).all(-1).any(), 'the ground carries no outline')
    for w in (False, True):
        t = Z.soil_tex(w)
        for ax, (j, mean, mx) in zip(('down', 'across'), Q1.seam(t)):
            say(j <= mx, 'soil texture %s, join %s: step %.1f, inside %.1f on average and %.1f at most' % ('wet' if w else 'dry', ax, j, mean, mx))
    t = Z.soil_tex()
    r1 = np.vstack([np.hstack([Y.tilled(i, j).a[..., :3] for i in range(10)]) for j in range(8)])
    rows_ = lambda q: repeats(q - q.mean(1, keepdims=True).astype(q.dtype) * 0, 40)
    say(rows_(t) < .45, 'soil: the most any shift over 40 px matches it %.2f (round 1: %.2f)' % (rows_(t), rows_(r1)))
    for ed in ((True, False, True, True), (True, True, True, False), (False, True, True, True), (True, True, False, True)):
        x = [Z.soil_cut(i, j, *ed)[0] for i, j in ((0, 0), (1, 0) if ed[2] and ed[3] else (0, 1))]
        d = (x[0][:, 31] != x[1][:, 0]).sum() if ed[2] and ed[3] else (x[0][31] != x[1][0]).sum()
        say(d <= 2, 'soil edge %s: neighbours differ by %d px at the join' % (ed, d))
    # what stands: outline, colours, grit
    ST = {'house, polished': (Z.house2()['whole'], 90, .035), 'well, polished': (Z.well2(), 39, .035), 'oak': (Z.oak(5), 27, .10), 'bush, gold': (Z.bush('gold', 2), 27, .12), 'bush, green': (Z.bush('green', 3), 27, .12),
          'woodpile': (Z.woodpile(), 39, .05), 'block': (Z.block(), 39, .05), 'box': (Z.box(), 39, .05), 'fence away a': (Z.fence_away()['v_a'], 39, .05), 'fence away b': (Z.fence_away()['v_b'], 39, .05)}
    for n, (c, cap, gr) in ST.items():
        o, k = Q1.outline_ring(c), len(np.unique(c.a[c.m][:, :3], axis=0))
        ln = Q1.lone(c.a[..., :3], c.m & ~Y.edge(c.m)) / c.m.sum()
        dt = Q1.dither(np.where(c.m[..., None], c.a[..., :3], 0))
        say(o > .9 and k <= cap and ln <= gr and dt <= (0 if n[:4] not in ('oak', 'bush') else 60), '%s: outline %.0f %%, %d colours (cap %d), lone pixels %.1f %% (cap %.1f), %d checkers' % (n, 100 * o, k, cap, 100 * ln, 100 * gr, dt))
    # no two oaks alike
    T = [Z.oak(s) for s in range(1, 13)]
    worst = (0, 0)
    for i in range(12):
        for j in range(i):
            p, q = T[i].m, T[j].m
            iou = (p & q).sum() / (p | q).sum()
            k = p & q
            df = np.abs(Q1.lum(T[i].a[k][:, :3]) - Q1.lum(T[j].a[k][:, :3])).mean()
            worst = max(worst, (iou, -df))
    say(worst[0] < .9 or -worst[1] >= 12, 'twelve oaks: the two most alike share %.0f %% of their outline and differ inside by %.0f' % (100 * worst[0], -worst[1]))
    # values
    lm = {n: Q1.lum(np.array(Y.rgb(c))) for n, c in (('grass', Z.GR[2]), ('dirt', Z.DR[2]), ('dry soil', Z.SO[2]), ('wet soil', Z.WE[2]), ('clapboard', Y.WALL[3]), ('porch floor', Z.PLANE[3]))}
    say(lm['dirt'] - lm['grass'] >= 15 and lm['dry soil'] - lm['wet soil'] >= 10, 'values: ' + ', '.join('%s %.0f' % z for z in lm.items()))
    q = lambda b: float(np.abs(np.diff(Q1.lum(b), axis=1)).mean())
    hw = Z.house2()['whole'].a[130:180, 140:220, :3]
    say(q(a) < .4 * q(hw), 'mean step along a row: the ground %.1f, the house front %.1f' % (q(a), q(hw)))
    # the lamp
    v = views()
    n = np.asarray(v['night']).astype(float)
    x0, y0, x1, y1 = Y.LW[0] + HX + 4, Y.LW[1] + HY + 4, Y.LW[2] + HX - 2, Y.LW[3] + HY - 5
    b = np.zeros((VH, VW), bool)
    b[y0:y1, x0:x1] = True
    far = ~ndi.binary_dilation(b, iterations=5)
    li, wa = Q1.lum(n), n[..., 0] - n[..., 2]
    say(li[b].mean() > 1.5 * np.percentile(li[far], 99.5), 'night: the window %.0f, the brightest half per cent of the rest %.0f' % (li[b].mean(), np.percentile(li[far], 99.5)))
    say(wa[b].mean() > 1.3 * np.percentile(wa[far], 99.5), 'night: red over blue %.0f in the window, %.0f in the rest at its warmest' % (wa[b].mean(), np.percentile(wa[far], 99.5)))
    away = np.ones((VH, VW), bool)
    away[:, HX + 90:HX + 290] = False
    say(li[away].mean() < 18, 'night: away from the window the dark is %.0f of 255' % li[away].mean())
    u = np.asarray(v['dusk']).astype(float)
    gm = ~m & (np.arange(VW)[None] > 470) & (np.arange(VH)[:, None] < 100)
    say(u[gm][:, 2].mean() > .66 * u[gm][:, 0].mean(), 'dusk: the open field is %.0f %.0f %.0f, not mustard' % tuple(u[gm].mean(0)))
    print('\n%d failed' % len(bad))
    return not bad


# ---------------------------------------------------------------- export
def export(out):
    os.makedirs(out, exist_ok=True)
    S = lambda n: os.path.join(out, n)
    J = {'about': 'The farmhouse yard, round 2. 1 px = 1 game px, 32 px a square. x, y in px from a piece\'s top left. foot = the point that stands at (x, z). box = collision, px from the foot '
                  '[x0, y0, x1, y1], up the screen is negative. sort = rows from the foot where the piece is drawn among the things that stand. Pieces marked locked passed round 1; the rest are '
                  'pending. *_moon.png is the cold edge at night: drawn over the dark (screen) in the same place as its piece, hidden by whatever stands before it, fading where a lamp reaches. *_shadow.png lie on the ground under everything; '
                  'where two meet keep the darker, never add; at night draw them at .30', 'pieces': {}}

    def put(n, c, foot, box=None, moon=None, **k):
        a = c if isinstance(c, np.ndarray) else c.a
        Image.fromarray(a).save(S(n + '.png'))
        p = dict(src=n + '.png', w=a.shape[1], h=a.shape[0], foot=foot)
        if box:
            p.update(box=box, box_squares=[round(v / 32, 3) for v in box])
        if moon:
            Image.fromarray(Z.moon(c, moon)).save(S(n + '_moon.png'))
            p['moon'] = n + '_moon.png'
        p.update(k)
        J['pieces'][n] = p
    F = [122, Y.FOOT]
    fx, fy = F
    for tag, L in (('', Y.house()), ('_b', Z.house2())):
        st = {'locked': 'round 1'} if not tag else {'pending': 'polish variant of the locked house'}
        put('farmhouse%s_back' % tag, L['back'], F, moon=1, sort=Y.WALLF - fy, **st)
        put('farmhouse%s_front' % tag, L['front'], F, moon=1, sort=Y.DECKF + 1 - fy, **st)
        put('farmhouse%s_wing' % tag, L['wing'], F, moon=1, sort=0, **st)
    put('farmhouse_lamp', Q1.glowlayer(), F, sort=0, glow=True, locked='round 1', note='the lit panes: drawn over the dark while the lamp is lit')
    put('farmhouse_shadow', Z.gable_shadow(), F, shadow=True, pending='round 2')
    cx, cy = (Y.LW[0] + Y.LW[2]) // 2 + 1, Y.LW[3] - 23
    J['farmhouse'] = {'layers': ['farmhouse_shadow', 'farmhouse_back', 'farmhouse_front', 'farmhouse_wing', 'farmhouse_lamp'], 'foot': F,
                      'boxes': {'house': [3 - fx, 132 - fy, 135 - fx, 175 - fy], 'front_room': [136 - fx, 160 - fy, 227 - fx, 0], 'rail_west': [0 - fx, 192 - fy, 69 - fx, 200 - fy],
                                'rail_east': [112 - fx, 192 - fy, 135 - fx, 200 - fy], 'west_end': [0 - fx, 172 - fy, 5 - fx, 200 - fy], 'chair': [43 - fx, 176 - fy, 60 - fx, 183 - fy], 'chair_b': [28 - fx, 172 - fy, 49 - fx, 181 - fy]},
                      'walk': {'porch': [6 - fx, 176 - fy, 135 - fx, 196 - fy], 'steps': [73 - fx, 196 - fy, 109 - fx, 214 - fy]}, 'door': [91 - fx, 177 - fy],
                      'stands': [[22 - fx, 188 - fy], [74 - fx, 187 - fy], [101 - fx, 188 - fy], [125 - fx, 187 - fy]],
                      'lamp': {'at': [cx - fx, cy - fy], 'colour': '#ffbd73', 'wall_radius': [58, 46], 'pool': {'from': [cx - fx, 0], 'reach': 112, 'half_width_near': 32, 'half_width_far': 82}, 'note': 'yard2.lamp_light() and lit() are the light as drawn'}}
    put('well', Y.well(), [34, 87], [-28, -18, 28, 0], 1, sort=0, locked='round 1')
    put('well_b', Z.well2(), [34, 87], [-28, -18, 28, 0], 1, sort=0, pending='polish variant')
    for k, c in Y.fence().items():
        if k[0] != 'v':
            put('fence_' + k, c, [5, Y.FFOOT], [-5, -6, 5 if k == 'end' else 69, 0], .8, sort=0, step=[64, 0] if k != 'end' else [0, 0], locked='round 1')
    for k, c in Z.fence_away().items():
        put('fence_' + k, c, [7, 99], [-6, -66, 6, 0], .8, sort=0, step=[0, -64], short_bay='for a bay of n px (32 to 64) clear the rows above 101 - n', pending='round 2')
    for s in range(1, 9):
        put('oak_%d' % s, Z.oak(s), [Z.OW // 2, Z.OH - 8], [-13, -9, 13, 2], .55, sort=0, seed=s, pending='round 1')
    for k, ss in (('gold', (1, 2, 5)), ('green', (3, 4, 6))):
        for q, s in enumerate(ss):
            put('bush_%s_%s' % (k, 'abc'[q]), Z.bush(k, s), [Z.BUW // 2, Z.BUH - 5], [-20, -9, 20, 0], .45, sort=0, pending='round 1')
    put('woodpile', Z.woodpile(), [36, 44], [-32, -10, 32, 0], 1, sort=0, pending='round 1')
    put('chopping_block', Z.block(), [22, 45], [-16, -10, 16, 0], 1, sort=0, pending='round 1')
    put('shipping_box', Z.box(), [30, 53], [-24, -12, 24, 0], 1, sort=0, pending='round 1')
    put('crow', Z.crow(), [7, 12], sort=0)
    put('oak_shadow', oak_shade(), [78, 34], shadow=True)
    for n, k in (('well', 'well'), ('fence_post', 'fence'), ('fence_v_post', 'fence_v'), ('bush', 'bush'), ('woodpile', 'woodpile'), ('chopping_block', 'block'), ('shipping_box', 'box')):
        q, dx, dy = shade(k)
        put(n + '_shadow', q, [int(-dx), int(-dy)], shadow=True)
    for q in range(12):
        put('hay_%02d' % q, Z.wisp(40 + q, 7 + q % 5, 13 + (q * 5) % 9), [13, 26], sort=0)
    at = lambda w, h: Image.new('RGBA', (w, h))
    t = at(72, 22)
    for q in range(12):
        paste(t, I(Z.tuft(q % 6, q > 5)), q % 6 * 12, q // 6 * 11)
    t.save(S('tufts.png'))
    t = at(45, 7)
    for q in range(5):
        paste(t, I(Z.stone(q)), q * 9, 0)
    t.save(S('stones.png'))
    t = at(35, 18)
    for q in range(15):
        c = Y.Cv(7, 6)
        c.grid(0, 0, Y.LF[q % 5], dict(zip('dcb', LEAF[q // 5])))
        paste(t, I(c), q % 5 * 7, q // 5 * 6)
    t.save(S('leaves.png'))
    for q, (w, h, s, d) in enumerate(((96, 40, 1, .1), (88, 34, 4, .1), (110, 38, 9, .3), (70, 30, 2, .1), (64, 28, 5, .3), (74, 26, 12, .1), (44, 22, 3, .1), (40, 20, 6, .1), (48, 20, 7, .4), (36, 18, 8, .1))):
        c = Z.drift(w, h, s, d)
        put('drift_%d' % q, c, [c.w // 2, c.h // 2], flat=True)
    e, mask, wet, rim, tone = at(512, 64), Image.new('L', (512, 288)), Image.new('L', (512, 288)), at(640, 240), Image.new('L', (512, 288), 128)
    for c in range(16):
        q = [bool((c >> k) & 1) for k in range(4)]
        for v in (0, 1):
            x = Y.edge_tile(*[int(z) for z in q], var=v)
            for a, b in zip(Y.GRASS + Y.DIRT, (Z.GR[0], Z.GR[1], Z.GR[2], Z.GR[3], *Z.DR[:4])):
                x.a[(x.a[..., 3] > 0) & (x.a[..., :3] == np.array(Y.rgb(a), np.uint8)).all(-1), :3] = Y.rgb(b)
            e.paste(I(x), (c * 32, v * 32))
        for j in range(3):
            for i in range(3):
                m, d = Z.soil_cut(i, j, *q)
                at_ = (c * 32, (j * 3 + i) * 32)
                mask.paste(Image.fromarray((m * 255).astype(np.uint8)), at_)
                tone.paste(Image.fromarray((128 + d * 40).astype(np.uint8)), at_)
                wet.paste(Image.fromarray((Z.soil_wet(i, j, *q) * 255).astype(np.uint8)), at_)
        for j in range(2):
            for i in range(3):
                rim.paste(I(rim2(i, j, *q)), (c * 40, (j * 3 + i) * 40))
    for n, x in (('edge_grass_on_dirt', e), ('soil_mask', mask), ('soil_shade', tone), ('soil_wet_mask', wet), ('soil_rim', rim)):
        x.save(S(n + '.png'))
    for n, w in (('tex_soil_dry', False), ('tex_soil_wet', True)):
        Image.fromarray(Z.soil_tex(w)).save(S(n + '.png'))
    for n, c in (('tex_grass', Z.GR[2]), ('tex_dirt', Z.DR[2])):
        Image.new('RGB', (192, 192), Y.rgb(c)).save(S(n + '.png'))
    ground().convert('RGB').save(S('yard_ground.png'))
    J['ground'] = {
        'why flat': 'tex_grass and tex_dirt are one tone each, 192 x 192: anything baked into a 192 px tile was seen repeating. All the life is strewn by world position',
        'strew grass': 'a density field from two octaves of value noise (74 px and 30 px, the second at .55): over .10 a drift, thickest where the field is highest; plus a strip 10 px wide along every fence, wall and path edge, broken by noise. '
                       'Tufts at least 5.5 px apart in the thick, 8 px at the rim, about one loose tuft to every 60 px of open field; draw by row. drift_0-9.png are ready-made drifts for the same use',
        'tufts.png': '6 columns x 2 rows of 12 x 11: green, dry (one in ten, one in three on thin ground). Root row = the foot', 'stones.png': '5 of 9 x 7, in ones to threes along the edges of paths, never in the middle',
        'leaves.png': '5 columns x 3 rows of 7 x 6: the first three shapes whole, the last two scraps for the rim of a drift. Thick under the oak and blown against fences, a wall and the woodpile',
        'edge_grass_on_dirt.png': '16 columns x 2 variants of 32 px on the dirt. Column = dirt at the corners: 1 top left, 2 top right, 4 bottom left, 8 bottom right. Strew tufts over it',
        'tex_soil_dry.png, tex_soil_wet.png': '320 x 256, seamless, sampled in world space (10 x 8 squares), the same furrows wet and dry',
        'soil_mask.png': '16 columns x 9 rows of 32 px: where the soil is. Column = tilled neighbours: 1 up, 2 down, 4 left, 8 right. Row = (j mod 3) * 3 + (i mod 3)',
        'soil_shade.png': 'the same cells: 128 nothing; 48 and 88 two and one steps darker, 168 one step lighter, in the soil\'s five tones ' + ' '.join(Z.SO) + ' (wet ' + ' '.join(Z.WE) + ')',
        'soil_wet_mask.png': 'the same rows; column = WET neighbours: where the wet texture shows, inside soil_mask', 'soil_rim.png': '16 columns x 6 rows of 40 px, drawn 4 px up and left of the square, only where the plot lies in grass'}
    J['yard'] = {'ground': 'yard_ground.png', 'size': [VW, VH], 'farmhouse': [HX + fx, HY + fy], 'plot': {'at': list(PLOT[:2]), 'squares': list(PLOT[2:])},
                 'things': [[n, x, y, yy] for (n, y, c, x, yy) in rows() if n not in ('her', 'crop')], 'note': 'things: name, canvas x, foot row, canvas y'}
    json.dump(J, open(S('yard.json'), 'w'), indent=1)
    for n, p in J['pieces'].items():
        assert Image.open(S(p['src'])).size == (p['w'], p['h']), n
    # the atlases rebuild the plot as composed
    dr, we = (np.asarray(Image.open(S(n)).convert('RGB')) for n in ('tex_soil_dry.png', 'tex_soil_wet.png'))
    mk, shd, wm = (np.asarray(Image.open(S(n))) for n in ('soil_mask.png', 'soil_shade.png', 'soil_wet_mask.png'))
    bad = 0
    for j in range(PLOT[3]):
        for i in range(PLOT[2]):
            ed = (j > 0, j < PLOT[3] - 1, i > 0, i < PLOT[2] - 1)
            wn = tuple((i + a, j + b) in WETS for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))) if (i, j) in WETS else None
            col = sum(int(q) << k for k, q in enumerate(ed)) * 32
            r = ((j % 3) * 3 + i % 3) * 32
            t = np.stack([(dr[j * 32:j * 32 + 32, i * 32:i * 32 + 32] == Y.rgb(c)).all(-1) for c in Z.SO]).argmax(0)
            t = np.clip(t + (shd[r:r + 32, col:col + 32].astype(int) - 128) // 40, 0, 4)
            o = np.array([Y.rgb(c) for c in Z.SO], np.uint8)[t]
            if wn:
                cw = sum(int(q) << k for k, q in enumerate(wn)) * 32
                k = wm[r:r + 32, cw:cw + 32] > 0
                o[k] = np.array([Y.rgb(c) for c in Z.WE], np.uint8)[t][k]
            c = Z.soil2(i, j, *ed, wn)
            k = mk[r:r + 32, col:col + 32] > 0
            bad += int((k != c.m).sum() + (o[k & c.m] != c.a[k & c.m][:, :3]).any(-1).sum())
    assert bad == 0, 'the soil atlases differ from the drawing by %d px' % bad
    print('%d pieces, %d files in %s; the soil atlases rebuild the plot, 0 px' % (len(J['pieces']), len(os.listdir(out)), out))


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if c == 'show':
        show(sys.argv[2])
    elif c == 'lock':
        lock()
    elif c == 'export':
        export(sys.argv[2])
    else:
        sys.exit(0 if check() else 1)
