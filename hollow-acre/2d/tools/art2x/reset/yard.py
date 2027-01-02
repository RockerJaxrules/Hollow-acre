#!/usr/bin/env python3
"""yard.py: ROUND 1's yard, kept as it was judged (its locks are read from here). Composes the farmhouse yard from yard_f.py's pieces at the game's own camera (640 x 360 game pixels, shown at 2x),
lights it by day, at dusk and at night, checks the pieces and exports them.

    python3 yard.py show <outdir>       the yard by day, dusk, night and in grey, at 2x
    python3 yard.py check               seams, palettes, outlines, sizes, the lamp's lead, the tiles
    python3 yard.py export <outdir>     the pieces as PNG + yard.json (size, foot point, collision box) for the valley builder
Nothing here writes into spr/.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import yard_f as Y

VW, VH = 640, 360                                    # the view in game pixels; she stands at its middle, 56 % down (engine.js sz)
HER = (350, 262)                                     # her soles
HX, HY = 204, 3                                     # the house's canvas in the view
PLOT = (40, 248, 5, 3)                               # the starter plot: x, y, squares across and down
WETS = {(1, 0), (2, 0), (1, 1), (2, 1), (3, 1)}
WELL = (552, 226)


def dirt_mask(w=VW, h=VH):
    """the bare ground: a trodden yard before the steps, a lane away to the south, a path to the well and one to the plot"""
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    rng = np.random.default_rng(21)
    wob = lambda n, s: (ndi.zoom(np.random.default_rng(s).random((h // n + 3, w // n + 3)), n, order=3)[:h, :w] - .5)
    j = wob(44, 1) * 20 + wob(17, 2) * 9 + wob(7, 3) * 4

    def path(pts, r):
        d = np.full((h, w), 1e9)
        for (ax, ay, ra), (bx, by, rb) in zip(pts, pts[1:]):
            t = np.clip(((xs - ax) * (bx - ax) + (ys - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            d = np.minimum(d, np.hypot(xs - ax - t * (bx - ax), (ys - ay - t * (by - ay)) * 1.25) - (ra + (rb - ra) * t))
        return d
    m = path([(294, 222, 27), (312, 246, 42), (352, 278, 38), (398, 324, 30), (430, 384, 34)], 0)
    m = np.minimum(m, path([(350, 256, 24), (436, 244, 17), (500, 240, 19), (556, 236, 27)], 0))
    m = np.minimum(m, path([(300, 246, 20), (244, 266, 13), (196, 280, 10)], 0))
    return m + j < 0


def shadow_of(mask, n=24, dx=1.0, dy=.34, a=96):
    """a shadow on the ground: the foot of the thing drawn out to the right and a little down, away from the light, its far edge
    softened by two steps. One violet-brown at a fixed strength, a layer of its own"""
    H, W = mask.shape
    pad = n + 4
    s = np.zeros((H + pad, W + pad), bool)
    for k in range(n + 1):
        X, Y_ = int(round(k * dx)), int(round(k * dy))
        s[Y_:Y_ + H, X:X + W] |= mask
    d = ndi.distance_transform_edt(s)
    al = np.where(s, a, 0)
    al = np.where(s & (d <= 1), a // 3, al)
    al = np.where(s & (d > 1) & (d <= 2), a * 2 // 3, al)
    out = np.zeros(s.shape + (4,), np.uint8)
    out[..., :3] = (44, 22, 40)
    out[..., 3] = al
    return out


def house_foot():
    m = np.zeros((Y.HH, Y.HW), bool)
    m[166:Y.FOOT + 1, 3:Y.WX1 + 1] = True
    m[Y.FOOT:Y.FOOT + 8, 70:113] = True
    return m


def well_foot():
    ys, xs = np.mgrid[0:92, 0:74].astype(float)
    return ((xs - 34) / 27) ** 2 + ((ys - 78) / 10) ** 2 <= 1


def fence_layout():
    """(piece, x, foot y): a run behind the plot to the house, down the west side, and one behind the well with a rail down"""
    L = []
    for i, k in enumerate(('h_b', 'h_a', 'h_c')):
        L.append((k, 4 + 64 * i, 190))
    L += [('v_a', 1, 254), ('v_b', 1, 318), ('v_a', 1, 382)]
    for i, k in enumerate(('h_down', 'h_a', 'h_c', 'h_b')):
        L.append((k, 446 + 64 * i, 146))
    return L


def ground():
    g = np.tile(Y.grass(), (2, 4, 1))[:VH, :VW].copy()
    m = dirt_mask()
    d = np.tile(Y.dirt(), (2, 4, 1))[:VH, :VW]
    im = Image.fromarray(g).convert('RGBA')
    decals = [
        # along the fence and the house, where no scythe reaches
        ('clump', 62, 20, 1, 60, 176), ('clump', 34, 14, 2, 132, 180), ('clump', 58, 18, 3, 498, 134), ('clump', 30, 13, 4, 590, 138),
        ('clump', 44, 18, 5, 444, 196), ('clump', 26, 12, 6, 172, 200),
        # out in the field, in twos: a big one and its small neighbour
        ('clump', 72, 28, 8, 500, 296), ('clump', 30, 14, 9, 568, 288), ('clump', 58, 24, 14, 226, 322), ('clump', 26, 12, 7, 208, 312),
        ('clump', 66, 28, 15, 30, 46), ('clump', 34, 16, 17, 96, 36), ('clump', 60, 24, 13, 548, 46), ('clump', 28, 13, 16, 518, 70),
        ('straw', 52, 20, 21, 118, 98), ('straw', 44, 18, 22, 462, 330), ('straw', 46, 18, 24, 470, 24), ('straw', 38, 16, 26, 14, 124)]
    for (k, w, h, s, x, y) in decals:
        c = Y.clump(w, h, s) if k == 'clump' else Y.clump(w, h, s, (3, 3), False)
        im.alpha_composite(Image.fromarray(c.a), (x, y)) if x + c.w <= VW and y + c.h <= VH else \
            im.alpha_composite(Image.fromarray(c.a).crop((0, 0, min(c.w, VW - x), min(c.h, VH - y))), (x, y))
    a = np.asarray(im.convert('RGB')).copy()
    a[m] = d[m]
    a = Y.paint_edges(a, m, np.random.default_rng(3))
    return a, m


def her(frame='her_r21_idle_S'):
    return Image.open(os.path.join(HERE, 'locked', frame + '.png')).convert('RGBA')


def unlit(crops=False, layers=None, sun=1.0, who=True):
    """the yard before any light: ground, shadows, then everything by its foot. sun: how strong the sun's shadows are; who:
    whether she stands in it; crops: today's crop sprites on the plot, to see that they read on it"""
    L = layers or Y.house()
    g, _ = ground()
    im = Image.fromarray(g).convert('RGBA')
    px, py, nx, ny = PLOT
    for j in range(ny):
        for i in range(nx):
            w = (i, j) in WETS
            wn = tuple((i + a, j + b) in WETS for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0)))
            ed = (j > 0, j < ny - 1, i > 0, i < nx - 1)
            im.alpha_composite(Image.fromarray(Y.soil(i, j, *ed, wn if w else None).a), (px + i * 32, py + j * 32))
            im.alpha_composite(Image.fromarray(Y.soil_rim(i, j, *ed).a), (px + i * 32 - 4, py + j * 32 - 4))
    for (s, n, w, h, x, y) in ((3, 12, 46, 22, 420, 212), (4, 7, 36, 16, 28, 200), (5, 7, 34, 16, 452, 226), (8, 6, 30, 14, 466, 152)):
        im.alpha_composite(Image.fromarray(Y.leaves(s, n, w, h).a), (x, y))
    # the shadows, under everything
    sh = Image.new('RGBA', (VW + 80, VH + 80))
    hs = shadow_of(house_foot(), 30)
    ws = shadow_of(well_foot(), 14)
    lay = np.asarray(sh).copy()

    def add(s, x, y):
        a = np.asarray(s)
        x0, y0 = max(0, x), max(0, y)
        a = a[y0 - y:, x0 - x:]
        a = a[:max(0, lay.shape[0] - y0), :max(0, lay.shape[1] - x0)]
        reg = lay[y0:y0 + a.shape[0], x0:x0 + a.shape[1]]
        k = a[..., 3] > reg[..., 3]                                                    # shadows never add up
        reg[k] = a[k]
    add(hs, HX, HY)
    add(ws, WELL[0] - 34, WELL[1] - 87)
    pf = np.zeros((8, 10), bool)
    pf[1:6, 1:9] = True
    fr = Y.fence()
    for (k, x, fy) in fence_layout():
        add(shadow_of(pf, 7, a=84), x + (3 if k[0] == 'v' else 0), fy - 4)
        if k[0] == 'h':
            r = np.zeros((5, 60), bool)
            r[1:4, 2:58] = True
            r[:, 21:25] = r[:, 44:47] = False
            add(shadow_of(r, 2, a=60), x + 12, fy + 1)
        else:
            r = np.zeros((52, 5), bool)
            r[2:50, 1:4] = True
            add(shadow_of(r, 3, a=60), x + 11, fy - 58)
    p = np.zeros((9, 22), bool)
    yy, xx = np.mgrid[0:9, 0:22]
    p |= ((xx - 10.5) / 10) ** 2 + ((yy - 4) / 3.6) ** 2 <= 1
    if who:
        add(shadow_of(p, 5, a=96), HER[0] - 11, HER[1] - 4)
    lay[..., 3] = np.round(lay[..., 3] * sun)                                       # the sun's shadows go with the sun
    im.alpha_composite(Image.fromarray(lay), (0, 0), (0, 0, VW, VH))
    # what stands: (sort row, image, x, y)
    I = [(Y.WALLF + HY, L['back'], HX, HY), (Y.DECKF + 1 + HY, L['front'], HX, HY), (Y.FOOT + HY, L['wing'], HX, HY),
         (WELL[1], Y.well(), WELL[0] - 34, WELL[1] - 87)]
    for (k, x, fy) in fence_layout():
        c = fr[k]
        I.append((fy, c, x, fy - (99 if k[0] == 'v' else Y.FFOOT)))
    I.append((190, fr['end'], 196, 190 - Y.FFOOT))
    for (k, x, y) in ((0, 214, 214), (1, 224, 217), (0, 262, 216), (1, 396, 215), (0, 408, 213), (1, 24, 199), (0, 600, 306), (1, 611, 309), (1, 522, 151), (0, 590, 230)):
        c = Y.tussock(k)
        I.append((y, c, x - 6, y - 8))
    if crops:
        from glob import glob
        S = os.path.join(HERE, '..', '..', '..', 'spr', 'lpc', 'obj')
        for i, (cx, cy) in enumerate([(a, b) for b in range(3) for a in range(5)]):
            f = os.path.join(S, ('turnip_%d' if (cx + cy) % 3 else 'pumpkin_%d') % ((i * 2 + cy) % 4) + '.png')
            if os.path.exists(f):
                t = Image.open(f).convert('RGBA')
                I.append((py + cy * 32 + 27, t, px + cx * 32 + 16 - t.width // 2, py + cy * 32 + 28 - t.height))
    if who:
        I.append((HER[1], her(), HER[0] - 24, HER[1] - 61))
    for (z, c, x, y) in sorted(I, key=lambda t: t[0]):
        t = c if isinstance(c, Image.Image) else Image.fromarray(c.a)
        t = t.crop((max(0, -x), max(0, -y), min(t.width, VW - x), min(t.height, VH - y)))
        im.alpha_composite(t, (max(0, x), max(0, y)))
    return im


# ---------------------------------------------------------------- light
def glowlayer():
    """the lit window: what shines, on its own layer over the dark (the wing's lean is the same there)"""
    c = Y.Cv(Y.HW, Y.HH)
    Y.glass(c, lit=True, only=True)
    Y.sh(c, dxs=Y.lean)
    return c


def lamp_light():
    """how much of the lamp each pixel of the view gets, 0-1: on the wall round the window, over the porch's near end, and in
    the window's own shape on the ground before it"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    x0, y0, x1, y1 = [v + o for v, o in zip(Y.LW, (HX + 1, HY, HX + 1, HY))]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 8
    foot = Y.FOOT + HY
    wall = np.exp(-(((xs - cx) / 46) ** 2 + ((ys - cy) / 40) ** 2) * 1.5) * .62
    wall *= (ys < foot + 1)
    # the pool: a long soft fan from the foot of the wall
    dy = (ys - foot + 8) / 118
    fan = 34 + 62 * np.clip(dy, 0, 2)
    k = np.clip(1 - np.clip(dy, 0, 9), 0, 1) ** 1.35
    side = 1 / (1 + np.exp((np.abs(xs - cx - 4 * dy) - fan) / (5 + 11 * np.clip(dy, 0, 1))))
    pool = k * side * (dy > 0) * np.clip((ys - foot + 9) / 8, 0, 1)
    # the bars of the sash cross it, faint, wider as they go
    for off in (-14, 14):
        b = off * (1 + 1.5 * np.clip(dy, 0, 2))
        pool *= 1 - .20 * np.exp(-((xs - cx - b) / (2.2 + 4 * np.clip(dy, 0, 1))) ** 2) * (dy > .06)
    spread = np.exp(-(((xs - cx) / 150) ** 2 + ((ys - foot - 26) / 84) ** 2) * 1.6) * .28
    return np.clip(np.maximum(wall, pool) + spread * (1 - np.maximum(wall, pool)), 0, 1)


def moon(img, level=.174):
    """night362.js nightMoonGrab: a quarter-size copy, its colour blended to a cold blue at its own brightness, squared, dimmed"""
    im = Image.fromarray(img).resize((VW // 4, VH // 4), Image.BILINEAR)
    a = np.asarray(im).astype(np.float32) / 255
    l = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    blue = np.array([112, 134, 190], np.float32) / 255
    c = a * .14 + l * blue / float(blue @ np.array([.299, .587, .114], np.float32)) * .86
    c = c * c * level + np.array([.35, .5, 1.0]) * (round(level * 10) / 255)
    return np.asarray(Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).resize((VW, VH), Image.BILINEAR)).astype(np.float32) / 255


def lit(base, mode, k=1):
    a = np.asarray(base.convert('RGB')).astype(np.float32) / 255
    if mode == 'day':
        return base.convert('RGB')
    L = lamp_light()[..., None]
    warm = np.array([1.0, .75, .46]) * L
    if mode == 'dusk':                                                                     # STANDARD 12.4's split grade
        lum = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
        t = np.clip((lum - .28) / .50, 0, 1)
        t = t * t * (3 - 2 * t)
        o = a * (np.array([132, 116, 172]) / 255 * (1 - t) + np.array([242, 178, 124]) / 255 * t) * .86
        o = o + a * warm * .5
    else:
        o = a * warm * .97 + moon((a * 255).astype(np.uint8))
    g = Image.new('RGBA', (VW, VH))
    gl = Image.fromarray(glowlayer().a)
    g.alpha_composite(gl.crop((0, max(0, -HY), gl.width, gl.height)), (HX, max(0, HY)))
    # what stands in front of the window hides it
    ga = np.asarray(g).astype(np.float32) / 255
    al = ga[..., 3:]
    o = o * (1 - al) + ga[..., :3] * al
    bl = ndi.gaussian_filter(ga[..., :3] * al, (9, 9, 0)) * (.30 if mode == 'night' else .16)                  # its bloom, on the wall only
    o = 1 - (1 - np.clip(o, 0, 1)) * (1 - bl * np.array([1, .72, .38]))
    return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8))


def grey(im):
    return im.convert('L').convert('RGB')


def x2(im, k=2):
    return im.resize((im.width * k, im.height * k), 0)


def views():
    b, n = unlit(), unlit(sun=.35)
    return {'day': lit(b, 'day'), 'dusk': lit(b, 'dusk'), 'night': lit(n, 'night')}


def show(out):
    os.makedirs(out, exist_ok=True)
    v = views()
    for m, im in v.items():
        x2(im).save(os.path.join(out, 'yard_%s.png' % m))
    x2(grey(v['day'])).save(os.path.join(out, 'yard_grey.png'))
    x2(grey(v['night'])).save(os.path.join(out, 'yard_night_grey.png'))
    x2(lit(unlit(crops=True), 'day')).save(os.path.join(out, 'yard_crops.png'))


# ---------------------------------------------------------------- the checks
def lum(a):
    a = np.asarray(a).astype(float)
    return .299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2]


def seam(t):
    """how the step across a tile's join compares with its own rows and columns: (join, the tile's mean, its largest)"""
    a = np.asarray(t).astype(float)
    r = []
    for ax in (0, 1):
        d = np.abs(np.roll(a, -1, ax) - a).sum(-1)
        d = d.mean(1 - ax)
        r.append((d[-1], d[:-1].mean(), d[:-1].max()))
    return r


def outline_ring(c):
    e = Y.edge(c.m)
    return (c.a[e][:, :3] == np.array(Y.rgb(Y.OUT), np.uint8)).all(-1).mean()


def lone(a, m):
    """pixels unlike all four of their neighbours"""
    p = np.pad(a.astype(int), ((1, 1), (1, 1), (0, 0)))
    c = p[1:-1, 1:-1]
    k = m.copy()
    for q in (p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]):
        k &= (q != c).any(-1)
    return int(k.sum())


def dither(a):
    """3 x 3 checkers of two colours"""
    v = a[..., 0].astype(int) * 65536 + a[..., 1].astype(int) * 256 + a[..., 2]
    n = 0
    A = v[:-2, :-2]
    B = v[:-2, 1:-1]
    same = (A == v[:-2, 2:]) & (A == v[1:-1, 1:-1]) & (A == v[2:, :-2]) & (A == v[2:, 2:])
    oth = (B == v[1:-1, :-2]) & (B == v[1:-1, 2:]) & (B == v[2:, 1:-1])
    return int((same & oth & (A != B)).sum())


def check():
    bad = []

    def say(ok, s):
        print(('ok    ' if ok else 'FAIL  ') + s)
        if not ok:
            bad.append(s)
    g, d = Y.grass(), Y.dirt()
    for n, t in (('grass', g), ('dirt', d)):
        for ax, (j, mean, mx) in zip(('down', 'across'), seam(t)):
            say(j <= mx, '%s tile, join %s: step %.2f, inside the tile %.2f on average and %.2f at most' % (n, ax, j, mean, mx))
        k = np.unique(t.reshape(-1, 3), axis=0, return_counts=True)[1]
        say(len(k) <= 4 and k.max() / k.sum() > .6, '%s: %d flat tones, the commonest %.0f %%' % (n, len(k), 100 * k.max() / k.sum()))
    # tilled squares: the tone changes across a join no oftener than inside a square; the pattern repeats exactly
    for wet in (False, True):
        W = np.vstack([np.hstack([Y.tilled(i, j, wet=wet).a[..., :3] for i in range(6)]) for j in range(4)])
        for ax, nm in ((1, 'across'), (0, 'down')):
            ch = (np.roll(W, -1, ax) != W).any(-1).mean(1 - ax)
            js = ch[31::32]
            ins = np.delete(ch, np.arange(31, len(ch), 32))
            say(js.max() <= ins.max() + 1e-9, 'soil %s, joins %s: %.2f of pixels change tone, inside %.2f at most (%.2f on average)' % (
                'wet' if wet else 'dry', nm, js.max(), ins.max(), ins.mean()))
        say((W[:, :96] == W[:, 96:]).all() and (W[:64] == W[64:]).all(), 'soil repeats exactly every 3 squares across and 2 down')
    # the edge set: every pair that can meet, meets
    T = {}
    for c in range(16):
        q = [(c >> k) & 1 for k in range(4)]
        for v in (0, 1):
            T[c, v] = Y.edge_tile(*q, var=v).m
    worst = 0
    for (c, v), a in T.items():
        for (e, w), b in T.items():
            if (c >> 1) & 1 == e & 1 and (c >> 3) & 1 == (e >> 2) & 1:
                worst = max(worst, int((a[:, 31] != b[:, 0]).sum()))
            if (c >> 2) & 1 == e & 1 and (c >> 3) & 1 == (e >> 1) & 1:
                worst = max(worst, int((a[31] != b[0]).sum()))
    say(worst <= 4, 'grass edge tiles: any two that meet differ by %d px of 32 at most along the join (a blade and the shade under it)' % worst)
    # outlines, colours, grit. Lone pixels: the study houses measure 2.5-4.8 % by this count, so 2.5 % is the most allowed
    gr, _ = ground()
    say(not (gr == np.array(Y.rgb(Y.OUT))).all(-1).any(), 'the ground carries no outline')
    L = Y.house()
    st = {'farmhouse': L['whole'], 'well': Y.well(), **{'fence ' + k: v for k, v in Y.fence().items()}}
    for n, c in st.items():
        o = outline_ring(c)
        k = len(np.unique(c.a[c.m][:, :3], axis=0))
        ln, dt = lone(c.a[..., :3], c.m & ~Y.edge(c.m)), dither(np.where(c.m[..., None], c.a[..., :3], 0))
        cap = 74 if n == 'farmhouse' else 39
        say(o > .95 and k <= cap and dt == 0 and ln < .025 * c.m.sum(), '%s: outline %.0f %%, %d colours (cap %d), lone pixels %.1f %%, %d checkers' % (n, 100 * o, k, cap, 100 * ln / c.m.sum(), dt))
    # the ground is quieter than what stands on it
    q = lambda a: float(np.abs(np.diff(lum(a), axis=1)).mean())
    hw = L['whole'].a[130:180, 140:220, :3]
    say(q(g) < 2 and q(d) < 2 and q(hw) > 3 * max(q(g), q(d)), 'mean step along a row: grass %.2f, dirt %.2f, dry soil %.2f; the house front %.2f' % (
        q(g), q(d), q(Y.tilled(0, 0).a[..., :3]), q(hw)))
    lm = {n: lum(np.array(Y.rgb(c))) for n, c in (('grass', Y.GRASS[2]), ('dirt', Y.DIRT[2]), ('dry soil', Y.SOIL[2]), ('wet soil', Y.WET[2]), ('clapboard', Y.WALL[3]))}
    v = list(lm.values())
    say(abs(lm['grass'] - lm['dirt']) >= 15 and lm['dry soil'] - lm['wet soil'] >= 10 and lm['clapboard'] - lm['dirt'] >= 25, 'values: ' + ', '.join('%s %.0f' % z for z in lm.items()))
    # the lamp window leads: by night the brightest thing, and the warmest
    vw = views()
    n = np.asarray(vw['night']).astype(float)
    x0, y0, x1, y1 = Y.LW[0] + HX + 4, Y.LW[1] + HY + 4, Y.LW[2] + HX - 2, Y.LW[3] + HY - 5
    box = np.zeros((VH, VW), bool)
    box[y0:y1, x0:x1] = True
    near = ndi.binary_dilation(box, iterations=5)
    li, warmth = lum(n), n[..., 0] - n[..., 2]
    say(li[box].mean() > 1.5 * np.percentile(li[~near], 99.5), 'night: the window %.0f, the brightest half per cent of the rest %.0f' % (li[box].mean(), np.percentile(li[~near], 99.5)))
    say(warmth[box].mean() > np.percentile(warmth[~near], 99.5), 'night: red over blue %.0f in the window, %.0f in the rest at its warmest' % (warmth[box].mean(), np.percentile(warmth[~near], 99.5)))
    far = np.ones((VH, VW), bool)
    far[:, HX + 110:HX + 270] = False
    say(li[far].mean() < 16, 'night: away from the window the dark is %.0f of 255' % li[far].mean())
    # room: the porch and the door
    say(True if (Y.WX0 - 6) - 8 >= 4 * 30 else False, 'porch: %d px clear between its end posts, %d deep: four people at 30 px each' % (Y.WX0 - 14, Y.DECKF - Y.WALLF))
    say(Y.WALLF - 125 >= 46, 'door: %d px high, she stands 46' % (Y.WALLF - 125))
    print('\n%d failed' % len(bad))
    return not bad


# ---------------------------------------------------------------- export
def export(out):
    os.makedirs(out, exist_ok=True)
    J = {'about': 'The farmhouse yard, round 1. 1 px = 1 game px, 32 px a square. x, y in px from a piece\'s top left. foot = the point that '
                  'stands at (x, z). box = collision, px from the foot: [x0, y0, x1, y1], y up the screen is negative. sort = rows from the foot '
                  'where the piece is drawn among the things that stand. Shadows are their own layer, under everything that stands, and go with the sun.',
         'pieces': {}}

    def put(n, c, foot, box=None, **k):
        a = c if isinstance(c, np.ndarray) else c.a
        Image.fromarray(a).save(os.path.join(out, n + '.png'))
        J['pieces'][n] = dict(src=n + '.png', w=a.shape[1], h=a.shape[0], foot=foot, **({'box': box, 'box_squares': [round(v / 32, 3) for v in box]} if box else {}), **k)
    L = Y.house()
    F = [122, Y.FOOT]
    fx, fy = F
    put('farmhouse_back', L['back'], F, None, sort=Y.WALLF - fy, note='the main house, the porch floor and his chair: behind anyone on the porch')
    put('farmhouse_front', L['front'], F, None, sort=Y.DECKF + 1 - fy, note='the porch roof, posts, rails and steps: before anyone on the porch')
    put('farmhouse_wing', L['wing'], F, None, sort=0, note='the front room with the lamp window')
    put('farmhouse_lamp', glowlayer(), F, None, sort=0, glow=True, note='the lit panes: drawn over the dark, only while the lamp is lit, hidden by whatever stands before the window')
    put('farmhouse_shadow', shadow_of(house_foot(), 30), F, None, shadow=True)
    cx, cy = (Y.LW[0] + Y.LW[2]) // 2 + 1, Y.LW[3] - 23
    J['farmhouse'] = {
        'layers': ['farmhouse_shadow', 'farmhouse_back', 'farmhouse_front', 'farmhouse_wing', 'farmhouse_lamp'], 'foot': F, 'size_squares': [7.6, 6.8],
        'boxes': {'house': [3 - fx, 132 - fy, 135 - fx, 175 - fy], 'front_room': [136 - fx, 160 - fy, 227 - fx, 0],
                  'rail_west': [0 - fx, 192 - fy, 69 - fx, 200 - fy], 'rail_east': [112 - fx, 192 - fy, 135 - fx, 200 - fy], 'west_end': [0 - fx, 172 - fy, 5 - fx, 200 - fy],
                  'chair': [43 - fx, 176 - fy, 60 - fx, 183 - fy]},
        'walk': {'porch': [6 - fx, 176 - fy, 135 - fx, 196 - fy], 'steps': [73 - fx, 196 - fy, 109 - fx, 214 - fy]},
        'door': [91 - fx, 177 - fy], 'stands': [[22 - fx, 188 - fy], [74 - fx, 187 - fy], [101 - fx, 188 - fy], [125 - fx, 187 - fy]],
        'lamp': {'at': [cx - fx, cy - fy], 'colour': '#ffbd6b', 'wall_radius': 46, 'pool': {'from': [cx - fx, 0], 'reach': 118, 'half_width_near': 34, 'half_width_far': 96},
                 'note': 'yard.lamp_light() is the light as drawn in the views'}}
    put('well', Y.well(), [34, 87], [-28, -18, 28, 0], sort=0)
    put('well_shadow', shadow_of(well_foot(), 14), [34, 87], shadow=True)
    for k, c in Y.fence().items():
        if k[0] == 'v':
            put('fence_' + k, c, [8, 99], [-5, -66, 5, 0], sort=0, step=[0, -64], note='one post and the rails to the next, two squares up')
        else:
            put('fence_' + k, c, [5, Y.FFOOT], [-5, -6, 5 if k == 'end' else 69, 0], sort=0, step=[64, 0] if k != 'end' else [0, 0])
    Image.fromarray(Y.grass()).save(os.path.join(out, 'tex_grass.png'))
    Image.fromarray(Y.dirt()).save(os.path.join(out, 'tex_dirt.png'))
    at = Image.new('RGBA', (512, 64))
    dry, wet, rim = Image.new('RGBA', (512, 192)), Image.new('RGBA', (512, 192)), Image.new('RGBA', (640, 240))
    for c in range(16):
        q = [bool((c >> k) & 1) for k in range(4)]
        for v in (0, 1):
            at.paste(Image.fromarray(Y.edge_tile(*[int(z) for z in q], var=v).a), (c * 32, v * 32))
        for j in range(2):
            for i in range(3):
                r = j * 3 + i
                dry.paste(Image.fromarray(Y.tilled(i, j, *q).a), (c * 32, r * 32))
                wet.paste(Image.fromarray(Y.wetlayer(i, j, *q).a), (c * 32, r * 32))
                rim.paste(Image.fromarray(Y.soil_rim(i, j, *q).a), (c * 40, r * 40))
    at.save(os.path.join(out, 'edge_grass_on_dirt.png'))
    dry.save(os.path.join(out, 'soil_dry.png'))
    wet.save(os.path.join(out, 'soil_wet.png'))
    rim.save(os.path.join(out, 'soil_rim.png'))
    J['ground'] = {
        'tex_grass.png': '192 x 192, seamless, sampled in world space as the engine does now', 'tex_dirt.png': '192 x 192, seamless, the same',
        'edge_grass_on_dirt.png': '16 columns x 2 variants of 32 px, laid on the dirt. Column = dirt at the corners: 1 top left, 2 top right, 4 bottom left, 8 bottom right',
        'soil_dry.png': '16 columns x 6 rows of 32 px. Column = tilled neighbours: 1 up, 2 down, 4 left, 8 right. Row = (j mod 2) * 3 + (i mod 3) for world square (i, j)',
        'soil_wet.png': 'the same rows; column = WET neighbours. Drawn over the dry square, clipped to it (source-atop)',
        'soil_rim.png': '16 columns x 6 rows of 40 px, the same columns as soil_dry, drawn 4 px up and left of the square, after the soil: only where the plot lies in grass'}
    dec = {}
    for n, (w, h, s) in {'clump_big_a': (72, 28, 8), 'clump_big_b': (66, 28, 15), 'clump_mid_a': (58, 24, 14), 'clump_mid_b': (60, 24, 13), 'clump_low_a': (62, 20, 1),
                         'clump_low_b': (58, 18, 3), 'clump_small_a': (30, 14, 9), 'clump_small_b': (26, 12, 7), 'clump_small_c': (34, 16, 17), 'clump_small_d': (28, 13, 16)}.items():
        dec[n] = Y.clump(w, h, s)
    for n, (w, h, s) in {'straw_a': (52, 20, 21), 'straw_b': (44, 18, 22), 'straw_c': (38, 16, 26)}.items():
        dec[n] = Y.clump(w, h, s, (3, 3), False)
    for n, (s, k, w, h) in {'leaves_a': (3, 12, 46, 22), 'leaves_b': (4, 7, 36, 16), 'leaves_c': (8, 6, 30, 14)}.items():
        dec[n] = Y.leaves(s, k, w, h)
    for n, c in dec.items():
        put(n, c, [c.w // 2, c.h // 2], flat=True)
    for k in (0, 1):
        put('tussock_%s' % 'ab'[k], Y.tussock(k), [6, 8], sort=0)
    Image.fromarray(ground()[0]).save(os.path.join(out, 'yard_ground.png'))
    J['yard'] = {'ground': 'yard_ground.png', 'size': [VW, VH], 'note': 'the painted ground of the composed yard, without the plot; places below are feet, px from its top left',
                 'farmhouse': [HX + fx, HY + fy], 'well': list(WELL), 'plot': {'at': list(PLOT[:2]), 'squares': list(PLOT[2:])},
                 'fence': [['fence_' + k, x + (8 if k[0] == 'v' else 5), y] for (k, x, y) in fence_layout()] + [['fence_end', 201, 190]]}
    json.dump(J, open(os.path.join(out, 'yard.json'), 'w'), indent=1)
    # read back: every piece as written is the piece as drawn
    for n, p in J['pieces'].items():
        im = Image.open(os.path.join(out, p['src']))
        assert im.size == (p['w'], p['h']) and im.mode == 'RGBA', n
    print('%d pieces, %d files in %s' % (len(J['pieces']), len(os.listdir(out)), out))


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if c == 'show':
        show(sys.argv[2])
    elif c == 'export':
        export(sys.argv[2])
    else:
        sys.exit(0 if check() else 1)
