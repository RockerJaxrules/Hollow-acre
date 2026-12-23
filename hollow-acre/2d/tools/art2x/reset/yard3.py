#!/usr/bin/env python3
"""yard3.py: the farmhouse yard, ROUND 3. Round 2's files (yard2_f.py, yard2.py) stay as they were judged: what it passed or had
adopted is locked from them here (the polished house and its shadow, the well, the chopping block, the shipping box).

    python3 yard3.py show <outdir>      the yard by day, dusk and night at 2x
    python3 yard3.py lock               writes locked/yard_{house,house_shadow,well,block,box}_r2 (never over one)
    python3 yard3.py locks              compares every lock of the yard with a fresh drawing
    python3 yard3.py check              the locks, repeats, seams, palettes, outlines, values, the lamp's light and lead, the seeds
    python3 yard3.py export <outdir>    PNG + yard.json for the valley builder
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
import yard2 as Q2
import yard2_f as Z

I = Q2.I
arr = lambda c: c if isinstance(c, np.ndarray) else c.a
VW, VH, HX, HY, HER, PLOT, WETS, OAK, WELL = Q2.VW, Q2.VH, Q2.HX, Q2.HY, Q2.HER, Q2.PLOT, Q2.WETS, Q2.OAK, Q2.WELL
field, paste = Q2.field, Q2.paste
FOOTW = HY + Y.FOOT                                   # the row the lamp window's wall stands on
WINX = HX + 1 + (Y.LW[0] + Y.LW[2]) / 2               # the window's middle
NIGHT = {'moon': 'crisp', 'edge': True, 'lamp': True}


import yard3_f as W

# ---------------------------------------------------------------- the ground
_C = {}


def CL(z, k, dry):
    if (z, k, dry) not in _C:
        _C[z, k, dry] = I(W.clump(z, k, dry))
    return _C[z, k, dry]


def bladed(m, rng, lo=2, hi=6, gap=2.2):
    """a patch with grass for an edge: strokes stood along its upper rim and hung from its lower one, none the same length"""
    H, V = m.shape
    out = ndi.binary_opening(m, iterations=1)
    ys, xs = np.nonzero(out)
    for i in rng.permutation(len(ys))[:int(len(ys) / gap)]:
        y, x = ys[i], xs[i]
        L = int(rng.integers(lo, hi))
        dx = rng.uniform(-.2, .6)
        for q in range(L):
            X, Y_ = int(round(x + dx * q)), y - q
            if 0 <= X < V and 0 <= Y_ < H:
                out[Y_, X] = True
    return out


def ground(parts=False):
    """the painted ground: two flat textures and everything strewn by place. The field: broad low patches a breath off its tone with grass for
    edges; on them drifts of clumps in four sizes that merge. The dirt: a clear step over the grass; one pair of wheel ruts that comes and goes
    together, tapering; stones in five or six groups, no two alike"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    m = Q2.bare()
    rng = np.random.default_rng(91)
    G, D = [Y.rgb(c) for c in W.GR], [Y.rgb(c) for c in W.DR]
    a = np.zeros((VH, VW, 3), np.uint8)
    a[:] = G[2]
    d_in, d_out = ndi.distance_transform_edt(m), ndi.distance_transform_edt(~m)
    thick = field(VW, VH, 74, 11) + .55 * field(VW, VH, 30, 12)
    plot = (xs > PLOT[0] - 6) & (xs < PLOT[0] + PLOT[2] * 32 + 6) & (ys > PLOT[1] - 4) & (ys < PLOT[1] + PLOT[3] * 32 + 10)
    house = (xs > HX + 2) & (xs < HX + 228) & (ys > 60) & (ys < HY + Y.FOOT)
    # the field's own patches: a lighter one and a duller one, wandering, streaked along the wind
    f1 = field(VW, VH, 58, 21) + .5 * field(VW, VH, 22, 22) + .25 * field(VW, VH, 9, 23)
    tone = [Y.rgb(c) for c in (Y.M(W.GR[2], W.GR[3], .55), Y.M(W.GR[2], W.GR[1], .42), Y.M(W.GR[2], W.GR[1], .22))]
    for _ in range(9000):                                                                 # short strokes lying with the wind, crowded where the field turns lighter or duller: a nap, never a patch
        x, y = int(rng.integers(0, VW - 4)), int(rng.integers(6, VH))
        v = f1[y, x]
        if rng.random() > np.clip(abs(v) * 3.4 - .28, .035, .95):
            continue
        c = tone[0] if v > 0 else tone[1] if rng.random() < .6 else tone[2]
        L, dx = int(rng.integers(2, 6)), rng.uniform(.05, .5)
        for q in range(L):
            a[y - q, min(VW - 1, int(round(x + dx * q)))] = c
    near = np.zeros((VH, VW))
    for (x0, y0, x1, y1) in ((0, 188, 200, 196), (0, 190, 10, 360), (452, 122, 640, 130), (430, 196, 452, 214), (204, 208, 272, 214), (0, 340, 392, 352), (508, 340, 640, 352)):
        near = np.maximum(near, np.exp(-(np.clip(np.maximum(x0 - xs, xs - x1), 0, None) ** 2 + np.clip(np.maximum(y0 - ys, ys - y1), 0, None) ** 2) / 80))
    rim = np.exp(-((d_out - 5) / 5) ** 2) * np.clip(field(VW, VH, 30, 9) * 2.6 + .42, 0, 1)
    dens = np.clip((thick - .13) * 3.0, 0, 1) + near * (.30 + .9 * np.clip(field(VW, VH, 26, 10) + .25, 0, 1)) + rim * .85
    dens[plot | m | house] = 0
    a[bladed((ndi.gaussian_filter(dens, 2.5) > .62) & ~m, rng, 3, 7, 1.8)] = Y.rgb(Y.M(W.GR[1], W.GR[2], .45))            # the ground a drift grows from, so its clumps are one mass
    a[m] = D[2]
    rag = field(VW, VH, 9, 5) * 9 + field(VW, VH, 4, 6) * 5
    a[m & (d_in > 9 + rag * 1.1) & (field(VW, VH, 26, 7) + .3 * field(VW, VH, 9, 8) > -.16)] = D[3]
    # the ruts: one cart, two wheels
    ld, lt, ls = Q2.seg(Q2.LANE, xs, ys)
    wander = 2.4 * np.sin(lt * .05) + 1.0 * np.sin(lt * .15 + 1)
    env = np.clip(.62 + .75 * np.sin(lt * .052 + .4) + .35 * np.sin(lt * .13 + 2), 0, 1)                      # both wheels bite and let go together
    for side, off, ph in ((1, 9.5, 0), (-1, 9.5, 5)):
        q = ld * ls - (off * side + wander)
        e = np.clip(.62 + .75 * np.sin((lt + ph) * .052 + .4) + .35 * np.sin((lt + ph) * .13 + 2), 0, 1) * np.clip((lt - 14) / 30, 0, 1)
        w = 2.7 * e + .25 * np.sin(lt * .5 + ph) * e
        k = m & (np.abs(q) <= w) & (e > .12)
        a[k] = Y.rgb(Y.M(W.DR[1], W.DR[2], .45))
        a[k & (np.abs(q + .5) <= w - 1.4) & (field(VW, VH, 7, 52) > -.12)] = D[1]
        lip = m & (q > w) & (q <= w + 1) & (e > .45) & (field(VW, VH, 8, 51) > -.05)
        a[lip] = D[4]
    old = Z.GR, Z.DR
    Z.GR, Z.DR = W.GR, W.DR
    try:
        a = Q2.edges(a, m, np.random.default_rng(3))
    finally:
        Z.GR, Z.DR = old
    im = Image.fromarray(a).convert('RGBA')
    lay = []
    # stones: a few groups along the banks, each a big one and its crumbs
    put = []
    ey, ex = np.nonzero(m & (d_in > 2) & (d_in < 7))
    for i in rng.permutation(len(ey)):
        x, y = ex[i], ey[i]
        if len(put) >= 7:
            break
        if y < 226 and 200 < x < 440 or any((x - p) ** 2 + (y - q) ** 2 < 4200 for p, q in put) or np.hypot(x - HER[0], y - HER[1]) < 30:
            continue
        t = int(rng.integers(0, 3))
        ks = [(0, 5, 6), (2, 4), (1, 3, 6), (4, 5), (2, 1, 5), (3, 6), (1, 5)][len(put)]
        put.append((x, y))
        for q, k in enumerate(ks):
            lay.append((y + q, I(W.stone(k, t if q < 2 else (t + 1) % 3)), int(x + q * rng.uniform(5, 8) * (1 if len(put) % 2 else -1)) - 4, int(y + rng.uniform(-2, 4) * (q > 0)) - 4))
    for _ in range(46):                                                                  # crumbs and scuffs
        x, y = int(rng.integers(0, VW - 4)), int(rng.integers(0, VH - 3))
        if m[y:y + 2, x:x + 4].all() and d_in[y, x] > 4:
            c = W.DR[1] if rng.random() < .5 else W.DR[4]
            for (u, v) in (((0, 0), (1, 0), (2, 1)), ((0, 0), (1, 0)), ((0, 1), (1, 0), (2, 0), (3, 0)))[int(rng.integers(0, 3))]:
                im.putpixel((x + u, y + v), Y.rgb(c) + (255,))
    pts = {}
    N = 0
    for _ in range(60000):                                                                # clumps, their size by how thick it grows here
        x, y = rng.uniform(2, VW - 2), rng.uniform(4, VH + 8)
        yi, xi = min(VH - 1, int(y)), int(x)
        v = dens[yi, xi]
        if rng.random() > v * v * .8 + .0016 or m[yi, xi] or house[yi, xi] or plot[yi, xi]:
            continue
        z = int(rng.choice([1, 2, 3], p=[.22, .46, .32])) if v > .75 else int(rng.choice([0, 1, 2], p=[.3, .5, .2])) if v > .3 else int(rng.choice([0, 1], p=[.55, .45]))
        dm = (4.5, 7, 10.5, 14)[z] * (1 if v > .3 else 1.9)
        gx, gy = int(x // 24), int(y // 24)
        if any((x - p) ** 2 + ((y - q) * 1.75) ** 2 < ((dm + e) * .56) ** 2 for u in (-1, 0, 1) for w in (-1, 0, 1) for p, q, e in pts.get((gx + u, gy + w), ())):
            continue
        pts.setdefault((gx, gy), []).append((x, y, dm))
        N += 1
        dry = rng.random() < (.16 if v < .3 else .07)
        lay.append((y, CL(z, int(rng.integers(0, 16)), bool(dry)), int(x) - 20, int(y) - 23))
    for (cx, cy, rx, ry, n) in ((88, 172, 70, 22, 40), (160, 186, 40, 9, 12), (438, 214, 26, 9, 12), (24, 200, 22, 12, 7), (560, 122, 44, 8, 7), (520, 176, 26, 8, 6), (300, 330, 36, 16, 5)):
        for _ in range(n):
            t, r = rng.uniform(0, 6.283), rng.uniform(0, 1) ** .7
            x, y = cx + np.cos(t) * r * rx, cy + np.sin(t) * r * ry
            if 0 <= x < VW - 6 and 0 <= y < VH - 5 and not plot[int(y), int(x)]:
                c = Y.Cv(7, 6)
                c.grid(0, 0, Y.LF[int(rng.integers(0, 3)) if r < .55 else int(rng.integers(3, 5))], dict(zip('dcb', Q2.LEAF[int(rng.integers(0, 3))])))
                lay.append((y - 4, I(c), int(x), int(y)))
    for (_, t, x, y) in sorted(lay, key=lambda q: q[0]):
        paste(im, t, x, y)
    return (im, m, N) if parts else im


_G = {}


def GROUND():
    if 'g' not in _G:
        _G['g'] = ground()
    return _G['g'].copy()


soil2 = W.soil2


def rim2(i, j, *ed):
    c = Q2.rim2(i, j, *ed)
    for p, q in zip(Z.GR, W.GR):
        c.a[(c.a[..., 3] > 0) & (c.a[..., :3] == np.array(Y.rgb(p), np.uint8)).all(-1), :3] = Y.rgb(q)
    return c


# ---------------------------------------------------------------- what stands
NEW = {'polish': True}
_rows2 = Q2.rows
_R = {}


def rows():
    k = tuple(sorted(NEW.items()))
    if k not in _R:
        _R[k] = _rows()
    return _R[k]


def _rows():
    p = NEW['polish']
    L, V = (W.house3 if p else Z.house2)(), W.fence_away()
    F = W.fence_across() if p else Y.fence()
    A = [('house_back', Y.WALLF + HY, L['back'], HX, HY), ('house_front', Y.DECKF + 1 + HY, L['front'], HX, HY), ('house_wing', Y.FOOT + HY, L['wing'], HX, HY)]
    A.append(('oak', OAK[1], W.oak(OAK_SEED), OAK[0] - W.OW // 2, OAK[1] - (W.OH - 8)))
    A.append(('well', WELL[1], (W.well3 if p else Z.well2)(), WELL[0] - 34, WELL[1] - 87))
    h = lambda k, x, y: A.append(('fence', y, F[k], x - 5, y - Y.FFOOT))
    for q, k in enumerate(('h_b', 'h_a', 'h_c')):
        h(k, 8 + 64 * q, 192)
    h('end', 200, 192)
    for (k, y) in (('v_a', 245), ('v_c', 298), ('v_b', 351)):
        A.append(('fence_v', y, Z.short_bay(V[k], 53), 8 - 9, y - 99))
    for q, k in enumerate(('h_down', 'h_a', 'h_c', 'h_b')):
        h(k, 454 + 64 * q, 122)
    for q, k in enumerate(('h_c', 'h_b', 'h_a', 'h_b', 'h_c', 'h_a')):
        h(k, 8 + 64 * q, 352)
    h('end', 392, 352)
    h('h_a', 522, 352)
    h('h_c', 586, 352)
    B = lambda n, y, c, x, fy: A.append((n, y, c, x, y - fy))
    B('woodpile', 168, W.woodpile(), 458, 44)
    B('log', 183, W.loose_log(), 449, 11)
    B('block', 210, (W.block2 if p else Z.block)(), 466, 45)
    B('box', 348, (W.box2 if p else Z.box)(), 462, 53)
    for (k, s, x, y) in (('gold', 2, 536, 117), ('green', 3, 146, 176), ('green', 4, 572, 338), ('gold', 1, 196, 338)):
        B('bush', y, W.bush(k, s), x, W.BUH - 5)
    for (n, y, c, x, yy) in _rows2():
        if n in ('wisp', 'crow', 'her', 'crop'):
            A.append((n, y, c, x, yy))
    return A


OAK_SEED = 2


def house_mask():
    return Z.house2()['whole'].m


_S = []


def shadows(who=True):
    old = Q2.rows, Z.gable_shadow
    Q2.rows = rows
    if NEW['polish']:
        if not _S:
            _S.append(W.house_shadow3())
        Z.gable_shadow = lambda: _S[0]
    try:
        return Q2.shadows(who)
    finally:
        Q2.rows, Z.gable_shadow = old


# ---------------------------------------------------------------- the yard, put together
def compose(sun=1.0, who=True, src=None):
    """(picture before any light, the foot row of what is drawn at each pixel, what it is: 0 ground, 1 house, 3 leaves, 2 anything else)"""
    src = src or sys.modules[__name__]
    im = src.GROUND()
    px, py, nx, ny = PLOT
    for j in range(ny):
        for i in range(nx):
            ed = (j > 0, j < ny - 1, i > 0, i < nx - 1)
            wn = tuple((i + a, j + b) in WETS for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))) if (i, j) in WETS else None
            paste(im, I(src.soil2(i, j, *ed, wn)), px + i * 32, py + j * 32)
            paste(im, I(src.rim2(i, j, *ed)), px + i * 32 - 4, py + j * 32 - 4)
    s = src.shadows(who)
    s[..., 3] = np.round(s[..., 3] * sun)
    im.alpha_composite(Image.fromarray(s))
    fr = np.repeat(np.arange(VH)[:, None], VW, 1).astype(float)
    wh = np.zeros((VH, VW), int)
    for (n, y, c, x, yy) in sorted(src.rows(), key=lambda r: r[1]):
        if n == 'her' and not who:
            continue
        paste(im, I(c), x, yy)
        t = Image.new('RGBA', (VW, VH))
        paste(t, I(c), x, yy)
        k = np.asarray(t)[..., 3] > 0
        fr[k], wh[k] = y, 1 if n.startswith('house') else 3 if n in ('oak', 'bush') else 2
    return im, fr, wh


def lamp_light(fr, wh):
    """the lamp in the window. On the front of the house it dies away board by board; on the ground it opens out from the window and is
    broken by the grass; what stands in the yard is lit as the ground at its foot is. No edge of it is a line"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    y0, y1 = Y.LW[1] + HY, Y.LW[3] + HY
    cy = (y0 + y1) / 2 + 4
    b = np.floor((ys - HY + field(VW, VH, 26, 71) * 4) / 5) * 5 + HY + 2.5                                       # by the board
    r = np.hypot((xs - WINX) / 1.22, b - cy + np.clip(y0 - b, 0, None) * .25)
    wall = .88 * np.exp(-(r / 45) ** 1.45)
    if NEW['polish']:                                                                                           # a breath of it behind the loft curtain, so the gap shows black
        wall = wall + .15 * (np.hypot((xs - HX - 181) / 9, (ys - HY - 93) / 11) < 1)
    n = field(VW, VH, 13, 72) * 9 + field(VW, VH, 5, 73) * 5
    dy = fr - FOOTW
    side = np.abs(xs - WINX - np.clip(dy, 0, None) * .05)
    out = 1 / (1 + np.exp(-(dy + 1 - .30 * np.clip(side - 22, 0, None) + n * .8) / (5 + side * .10)))              # it opens forward from the wall, wider as it goes
    d = np.hypot(side / 92, np.clip(dy + 6, 0, None) / 74)
    pool = 1.12 * np.exp(-(d + n * .008) ** 1.7 * 1.9) * out
    k = np.clip(dy / 100, 0, 1)
    for off in (-14, 14):                                                                                       # the window's own bars
        pool *= 1 - .16 * np.exp(-((xs - WINX - off * (1 + 1.5 * k)) / (3 + 5 * k)) ** 2) * (dy > 4)
    up = np.clip((fr - ys) / 60, 0, 1.6)
    L = np.where(wh == 1, wall, pool * np.where(wh >= 2, 1 - .32 * up, 1))
    spread = np.exp(-(((xs - WINX) / 165) ** 2 + ((ys - FOOTW - 22) / 100) ** 2) * 1.5) * .17
    return np.clip(L + spread * (1 - L), 0, 1)


def moon_crisp(a, wh):
    """the engine's moonlit grade (night362.js) at full size, not a quarter: the same cold blue, squared and dimmed, with the drawing still in it"""
    l = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    blue = np.array([112, 134, 190], np.float32) / 255
    c = a * .14 + l * blue / float(blue @ np.array([.299, .587, .114], np.float32)) * .86
    lv = np.choose(wh, (.150, .215, .215, .135))[..., None]                                                      # leaves drink the light
    return c ** 1.7 * lv + np.array([.35, .5, 1.0]) * (2 / 255)


def solid(m, lo=40):
    """a silhouette with nothing inside it and no crumbs beside it"""
    m = ndi.binary_fill_holes(m)
    lab, n = ndi.label(m, np.ones((3, 3)))
    if n:
        s = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i in range(n) if s[i] >= lo])
    return m


def edge_of(m, k=1.0, seed=0):
    """moonlight on a silhouette: only where it turns to the sky's upper left, never a whole line: it comes and goes, and a flat top gets
    less of it than a shoulder. Alpha 0-1"""
    g = ndi.gaussian_filter(np.pad(m, 4).astype(float), 1.4)
    gy, gx = [q[4:-4, 4:-4] for q in np.gradient(g)]
    q = np.hypot(gx, gy) + 1e-6
    f = (gx * .62 + gy * .78) / q                                                                               # 1: straight at the moon
    p = np.pad(m, 1)
    e = m & ~(p[:-2, 1:-1] & p[1:-1, :-2] & p[:-2, :-2])
    h, w = m.shape
    n = field(w, h, 17, 300 + seed) * 1.5 + field(w, h, 5, 340 + seed) * .8
    return np.where(e & (f > .66), np.clip((f - .55) / .45, 0, 1) * np.clip(.46 + n, 0, 1), 0) * k


def views(who=True):
    b, n = compose(who=who), compose(.30, who=who)
    return {'day': grade(b, 'day', who), 'dusk': grade(b, 'dusk', who), 'night': grade(n, 'night', who)}


KE = {'log': .7, 'oak': .5, 'bush': .4, 'fence': .55, 'fence_v': .5, 'her': .5, 'woodpile': .7, 'block': .8, 'box': .8, 'well': .95}


def edges_night(src, who=True):
    e = np.zeros((VH, VW))
    H = Z.house2()['whole'].m if src is Q2 else src.house_mask()
    done = False
    for i, (n, y, c, x, yy) in enumerate(sorted(src.rows(), key=lambda r: r[1])):
        if n == 'her' and not who:
            continue
        a = arr(c)[..., 3] > 0
        full = np.zeros((VH + 80, VW + 80), bool)
        ed = np.zeros((VH + 80, VW + 80))
        yb, xb = yy + 40, x + 40
        h, w = a.shape
        y0, x0 = max(0, -yb), max(0, -xb)
        h, w = min(h, full.shape[0] - yb), min(w, full.shape[1] - xb)
        full[yb + y0:yb + h, xb + x0:xb + w] = a[y0:h, x0:w]
        if n in KE:
            q = edge_of(solid(a), KE[n], i)
            ed[yb + y0:yb + h, xb + x0:xb + w] = q[y0:h, x0:w]
        elif n == 'house_back':
            q = edge_of(solid(H), 1.5, 9)
            ed[yb + y0:yb + h, xb + x0:xb + w] = q[y0:h, x0:w]
        elif n == 'house_wing':
            q = edge_of(solid(a), 1.5, 9)
            ed[yb + y0:yb + h, xb + x0:xb + w] = q[y0:h, x0:w]
        full, ed = full[40:-40, 40:-40], ed[40:-40, 40:-40]
        e[full] = 0
        e = np.maximum(e, ed)
    ys, xs = np.mgrid[0:VH, 0:VW]
    d = np.hypot(xs - WINX, (ys - FOOTW + 40) * 1.2)
    return e * (.34 + .66 * np.exp(-(d / 250) ** 2))


def grade(c, mode, who=True, src=None):
    src = src or sys.modules[__name__]
    base, fr, wh = c
    a = np.asarray(base.convert('RGB')).astype(np.float32) / 255
    if mode == 'day':
        return base.convert('RGB')
    L = (lamp_light(fr, wh) if NIGHT['lamp'] else Q2.lamp_light())[..., None]
    lum = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    warm = (a * .72 + lum * .28) * np.array([1.0, .74, .45]) * L
    if mode == 'dusk':                                                                           # light on what faces it, violet everywhere else; the ground faces nothing
        t = np.clip((lum - .44) / .36, 0, 1)
        t = t * t * (3 - 2 * t) * np.where(wh > 0, 1, .42)[..., None]
        o = a * (np.array([112, 122, 184]) / 255 * (1 - t) + np.array([250, 178, 128]) / 255 * t) * .92 + np.array([.030, .018, .055]) + warm * .55
    else:
        o = warm + (moon_crisp(a, wh) if NIGHT['moon'] == 'crisp' else Q1.moon((a * 255).astype(np.uint8)))
        if NIGHT['edge']:
            e = edges_night(src, who)[..., None] * (1 - np.clip(L * 2.6, 0, 1)) * (.35 + .65 * lum)
            o = 1 - (1 - np.clip(o, 0, 1)) * (1 - np.array([104, 128, 178]) / 255 * .52 * e)
    g = Image.new('RGBA', (VW, VH))
    paste(g, I(Q1.glowlayer()), HX, HY)
    ga = np.asarray(g).astype(np.float32) / 255
    al = ga[..., 3:] * (fr <= FOOTW)[..., None]
    o = o * (1 - al) + ga[..., :3] * al
    bl = ndi.gaussian_filter(ga[..., :3] * al, (9, 9, 0)) * (.30 if mode == 'night' else .16)
    o = 1 - (1 - np.clip(o, 0, 1)) * (1 - bl * np.array([1, .72, .38]))
    return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8))

# ---------------------------------------------------------------- round 2's locks
LOCKS = {'yard_house_r2': (lambda: {**Z.house2(), 'lamp': Q1.glowlayer()}, 'the polished house beside round 1: day 7 (6) / 7.5 (6.5), night 6.5 (5.5) / 7 (6); better in both'),
         'yard_house_shadow_r2': (lambda: {'shadow': Z.gable_shadow()}, "the house's shadow in its own shape: 6.5 (5.5) / 6 (5.5); better in both"),
         'yard_well_r2': (lambda: {'well': Z.well2()}, 'the well under two slopes: 7 (6.5) / 7 (6.5); the hidden well 5.5 / 5.5; better in both'),
         'yard_block_r2': (lambda: {'block': Z.block()}, 'the chopping block: 6.5 / 7; the hidden logs 6.5 / 7'),
         'yard_box_r2': (lambda: {'box': Z.box()}, 'the shipping box: 6.5 / 6.5; the hidden crate 7 / 7')}


def lock():
    for n, (f, note) in LOCKS.items():
        d = os.path.join(HERE, 'locked', n)
        if os.path.exists(d):
            print(n, 'is locked already')
            continue
        os.makedirs(d)
        P = {k: arr(c) for k, c in f().items()}
        for k, a in P.items():
            Image.fromarray(a).save(os.path.join(d, k + '.png'))
        json.dump({'piece': n, 'round': 2, 'scores': note, 'drawn_by': 'yard2_f.py', 'files': {k: [a.shape[1], a.shape[0]] for k, a in P.items()}}, open(os.path.join(d, 'item.json'), 'w'), indent=1)
        print(n, 'locked:', ', '.join(P))


def check_locks():
    out = Q2.check_locks()
    for n, (f, _) in LOCKS.items():
        df = 0
        for k, c in f().items():
            a, b = np.asarray(Image.open(os.path.join(HERE, 'locked', n, k + '.png')).convert('RGBA')), arr(c)
            df += int((np.where(a[..., 3:] > 0, a, 0) != np.where(b[..., 3:] > 0, b, 0)).any(-1).sum()) if a.shape == b.shape else 10 ** 6
        out.append((n, df))
    return out


# ---------------------------------------------------------------- the checks
def ruler(L, wh, w=24):
    """the hardest straight edge in a light: the biggest jump between two rows (or columns) that holds over w px on one kind of thing"""
    best = 0
    for A, H in ((L, wh), (L.T, wh.T)):
        d = np.diff(A, axis=0)
        same = (H[1:] == H[:-1])
        k = np.ones(w) / w
        s = np.abs(ndi.convolve1d(np.where(same, d, 0), k, axis=1))
        ok = ndi.minimum_filter1d(same.astype(int), w, axis=1) > 0
        best = max(best, float(s[ok].max()))
    return best


def check():
    bad = []

    def say(ok, s):
        print(('ok    ' if ok else 'FAIL  ') + s)
        if not ok:
            bad.append(s)
    for n, d in check_locks():
        say(d == 0, 'lock %s: %d px differ' % (n, d))
    g, m, n = ground(parts=True)
    a, o = np.asarray(g.convert('RGB')), np.asarray(Q2.GROUND().convert('RGB'))
    f = (slice(0, 180), slice(440, 640))
    say(Q2.repeats(a) < .5 and Q2.repeats(a[f]) < .3, 'the painted ground: the most any shift matches it %.2f, its open field %.2f; %d clumps' % (Q2.repeats(a), Q2.repeats(a[f]), n))
    say(not (a == np.array(Y.rgb(Y.OUT))).all(-1).any(), 'the ground carries no outline')
    st = lambda b: float((np.abs(np.diff(Q1.lum(b), axis=1)).mean() + np.abs(np.diff(Q1.lum(b), axis=0)).mean()) / 2)
    wp = W.woodpile()
    in_ = arr(wp)[18:42, 10:58, :3]
    drift = (slice(20, 110), slice(150, 206))
    say(st(a[drift]) < .40 * st(in_), 'grey: mean step in the thickest drift %.1f (round 2: %.1f), in the woodpile %.1f' % (st(a[drift]), st(o[drift]), st(in_)))
    lu = lambda c: float(Q1.lum(np.array(Y.rgb(c))))
    say(lu(W.DR[2]) - lu(W.GR[2]) >= 25, 'grey: the lane %.0f over the grass %.0f (round 2: %.0f over %.0f)' % (lu(W.DR[2]), lu(W.GR[2]), lu(Z.DR[2]), lu(Z.GR[2])))
    for w in (False, True):
        t = W.soil_tex(w)
        for ax, (j, mean, mx) in zip(('down', 'across'), Q1.seam(t)):
            say(j <= mx, 'soil %s, join %s: step %.1f, inside %.1f on average and %.1f at most' % ('wet' if w else 'dry', ax, j, mean, mx))
    s0, s2 = W.soil_tex(), Z.soil_tex()
    say(Q2.repeats(s0, 40) < .45, 'soil: the most any shift over 40 px matches it %.2f' % Q2.repeats(s0, 40))
    run = lambda x: max(max(len(z) for z in ''.join('1' if v else ' ' for v in r).split() or ['']) for r in np.abs(np.diff(Q1.lum(x), axis=0)) > 12)
    say(run(s0) < 64, 'soil: the longest unbroken line across it %d px (round 2: %d)' % (run(s0), run(s2)))
    V = W.fence_away()
    ST = {'house': (W.house3()['whole'], 90, .035), 'well': (W.well3(), 39, .035), 'block': (W.block2(), 39, .05), 'box': (W.box2(), 39, .05), 'woodpile': (wp, 39, .05), 'loose log': (W.loose_log(), 27, .05),
          'oak': (W.oak(2), 27, .10), 'bush, gold': (W.bush('gold', 1), 27, .12), 'bush, green': (W.bush('green', 3), 27, .12), 'fence away a': (V['v_a'], 39, .05), 'fence away b': (V['v_b'], 39, .05), 'fence away c': (V['v_c'], 39, .05)}
    for n, (c, cap, gr) in ST.items():
        if n == 'block':                                                                        # its chips are flat on the ground, like leaves: no outline
            c.a[~solid(c.m, 200)] = 0
        q, k = Q1.outline_ring(c), len(np.unique(c.a[c.m][:, :3], axis=0))
        ln = Q1.lone(c.a[..., :3], c.m & ~Y.edge(c.m)) / c.m.sum()
        dt = Q1.dither(np.where(c.m[..., None], c.a[..., :3], 0))
        say(q > .9 and k <= cap and ln <= gr and dt <= (60 if n[:3] in ('oak', 'bus') else 0), '%s: outline %.0f %%, %d colours (cap %d), lone pixels %.1f %% (cap %.1f), %d checkers' % (n, 100 * q, k, cap, 100 * ln, 100 * gr, dt))
    T = [W.oak(s) for s in range(1, 11)]
    worst = (0, 0)
    for i in range(10):
        for j in range(i):
            k = T[i].m & T[j].m
            worst = max(worst, (k.sum() / (T[i].m | T[j].m).sum(), -np.abs(Q1.lum(T[i].a[k][:, :3]) - Q1.lum(T[j].a[k][:, :3])).mean()))
    say(worst[0] < .9 or -worst[1] >= 12, 'ten oaks: the two most alike share %.0f %% of their outline and differ inside by %.0f' % (100 * worst[0], -worst[1]))
    # big light and dark first: the crown blurred to its masses keeps most of its range
    for n, new, old in (('oak', W.oak(2), Z.oak(5)), ('gold bush', W.bush('gold', 1), Z.bush('gold', 2)), ('green bush', W.bush('green', 3), Z.bush('green', 3))):
        def big(c):
            l = np.where(c.m, Q1.lum(c.a[..., :3]), 0).astype(float)
            k = c.m.copy()
            if n == 'oak':
                k[118:] = False
            w = ndi.gaussian_filter(k.astype(float), 3)
            b = ndi.gaussian_filter(l * k, 3) / np.maximum(w, 1e-3)
            i = ndi.binary_erosion(k, iterations=3)
            return b[i].std() / l[i].std()
        say(big(new) >= .70, '%s: %.0f %% of its contrast is in the big masses (round 2: %.0f %%)' % (n, 100 * big(new), 100 * big(old)))
    # the lamp and the night
    c = compose(.30, False)
    L0, L1 = ruler(Q2.lamp_light(), c[2]), ruler(lamp_light(c[1], c[2]), c[2])
    say(L1 < .5 * L0, "the lamp's hardest straight edge: %.3f of its light in one row (round 2: %.3f)" % (L1, L0))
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
    say(li[away].mean() < 22, 'night: away from the window the dark is %.0f of 255, its brightest hundredth %.0f' % (li[away].mean(), np.percentile(li[away], 99)))
    u = np.asarray(v['dusk']).astype(float)
    cd = compose()[2]
    k = (cd == 0) & ~ndi.binary_dilation(m, iterations=2) & (np.hypot(*np.meshgrid(np.arange(VW) - WINX, np.arange(VH) - FOOTW)) > 170)
    w = Q1.lum(np.asarray(Q2.views()['dusk']).astype(float))
    p, q, w = np.percentile(Q1.lum(u)[k], 99.5), np.percentile(Q1.lum(u)[cd > 0], 85), np.percentile(w[k], 99.5)
    say(p < q and p < .8 * w, 'dusk: the brightest half per cent of the grass away from the lamp %.0f (round 2: %.0f), the lit sixth of what stands %.0f' % (p, w, q))
    print('\n%d failed' % len(bad))
    return not bad


# ---------------------------------------------------------------- export
def export(out):
    os.makedirs(out, exist_ok=True)
    S = lambda n: os.path.join(out, n)
    J = {'about': 'The farmhouse yard, round 3. 1 px = 1 game px, 32 px a square. x, y in px from a piece\'s top left. foot = the point that stands at (x, z). box = collision, px from the foot [x0, y0, x1, y1], '
                  'up the screen is negative. sort = rows from the foot where the piece is drawn among the things that stand. "locked" pieces have passed or are adopted; "pending" ones wait for the critics; a name '
                  'ending in _b is a small polish variant beside its lock, not adopted yet. *_shadow.png lie on the ground under everything: where two meet keep the darker, never add; at night draw them at .30', 'pieces': {}}

    def put(n, c, foot, box=None, edge=0, **k):
        a = arr(c)
        Image.fromarray(a).save(S(n + '.png'))
        p = dict(src=n + '.png', w=a.shape[1], h=a.shape[0], foot=foot)
        if box:
            p.update(box=box, box_squares=[round(v / 32, 3) for v in box])
        if edge:                                                                                     # the moon's edge, already broken: white-blue with its strength as alpha
            e = np.zeros(a.shape, np.uint8)
            e[..., :3] = (104, 128, 178)
            m = a[..., 3] > 0
            back = n.startswith('farmhouse') and '_back' in n                                         # the back wears the whole house's outline, where it is its own
            e[..., 3] = np.round(255 * .52 * np.clip(edge_of(solid(house_mask() if back else m), edge, 9), 0, 1) * (m if back else 1))
            Image.fromarray(e).save(S(n + '_moon.png'))
            p['moon'] = n + '_moon.png'
        p.update(k)
        J['pieces'][n] = p
    F = [122, Y.FOOT]
    fx, fy = F
    for tag, L, st in (('', Z.house2(), {'locked': 'round 2, adopted'}), ('_b', W.house3(), {'pending': 'polish'})):
        put('farmhouse%s_back' % tag, L['back'], F, sort=Y.WALLF - fy, edge=1.5, **st)
        put('farmhouse%s_front' % tag, L['front'], F, sort=Y.DECKF + 1 - fy, **st)
        put('farmhouse%s_wing' % tag, L['wing'], F, sort=0, edge=1.5, **st)
    put('farmhouse_lamp', Q1.glowlayer(), F, sort=0, glow=True, locked='round 1', note='the lit panes: drawn over the dark while the lamp is lit')
    put('farmhouse_shadow', Z.gable_shadow(), F, shadow=True, locked='round 2, adopted')
    put('farmhouse_b_shadow', W.house_shadow3(), F, shadow=True, pending='polish')
    cx, cy = (Y.LW[0] + Y.LW[2]) // 2 + 1, Y.LW[3] - 23
    J['farmhouse'] = {'layers': ['farmhouse_shadow', 'farmhouse_back', 'farmhouse_front', 'farmhouse_wing', 'farmhouse_lamp'], 'foot': F,
                      'boxes': {'house': [3 - fx, 132 - fy, 135 - fx, 175 - fy], 'front_room': [136 - fx, 160 - fy, 227 - fx, 0], 'rail_west': [0 - fx, 192 - fy, 69 - fx, 200 - fy],
                                'rail_east': [112 - fx, 192 - fy, 135 - fx, 200 - fy], 'west_end': [0 - fx, 172 - fy, 5 - fx, 200 - fy], 'chair': [28 - fx, 172 - fy, 49 - fx, 181 - fy]},
                      'walk': {'porch': [6 - fx, 176 - fy, 135 - fx, 196 - fy], 'steps': [73 - fx, 196 - fy, 109 - fx, 214 - fy]}, 'door': [91 - fx, 177 - fy],
                      'stands': [[22 - fx, 188 - fy], [74 - fx, 187 - fy], [101 - fx, 188 - fy], [125 - fx, 187 - fy]]}
    J['night'] = {
        'the dark': 'the moonlit grade as night362.js has it, but at FULL size: at a quarter size everything past the lamp was a blur beside crisp pixels. colour = (.14 of the pixel + .86 of its brightness in cold blue) ^ 1.7 '
                    'x .215 for what stands, .150 for the ground, .135 for leaves, + a floor of 2/255 of (.35, .5, 1). yard3.moon_crisp()',
        'the edge': '*_moon.png: screen it over the dark in its piece\'s place, hidden by whatever stands in front, times (.34 + .66 exp(-(d / 250)^2)), d px from the lamp window, times (.35 + .65 of the pixel\'s brightness), and gone where the lamp reaches',
        'the lamp': {'at': [cx - fx, cy - fy], 'colour': '#ffbd73', 'wall': 'from the window outward, .88 exp(-(r / 45)^1.45), r stretched 1.22 wide, stepped every 5 px (a board). No cut at the eave',
                     'ground': 'opens forward from the wall\'s foot, wider as it goes: 1.12 exp(-1.9 d^1.7), d = hypot(across / 92, forward / 74), times a soft step at the wall\'s foot that slants .30 px back per px sideways and is jogged by noise (13 px and 5 px)',
                     'what stands': 'lit as the ground at its foot, a third less by 60 px up', 'around': '.17 exp(-1.5 ((x / 165)^2 + (y / 100)^2))', 'code': 'yard3.lamp_light(), yard3.grade()'},
        'loft': 'farmhouse_b only: .15 of the lamp behind the loft curtain (9 x 11 px round (181, 93) of the canvas), so the gap in it shows black'}
    E = {'locked': 'round 2, adopted'}
    pol = {'pending': 'polish'}
    put('well', Z.well2(), [34, 87], [-28, -18, 28, 0], .95, sort=0, **E)
    put('well_b', W.well3(), [34, 87], [-28, -18, 28, 0], .95, sort=0, **pol)
    A, B = Y.fence(), W.fence_across()
    for k in B:
        for tag, c, st in (('', A[k], {'locked': 'round 1'}), ('_b', B[k], pol)):
            put('fence_' + k + tag, c, [5, Y.FFOOT], [-5, -6, 5 if k == 'end' else 69, 0], .55, sort=0, step=[64, 0] if k != 'end' else [0, 0], **st)
    for k, c in W.fence_away().items():
        put('fence_' + k, c, [9, 99], [-6, -66, 6, 0], .5, sort=0, step=[0, -64], short_bay='for a bay of n px (32 to 64) clear the rows above 101 - n', pending='round 3')
    for s in range(1, 9):
        put('oak_%d' % s, W.oak(s), [W.OW // 2, W.OH - 8], [-13, -9, 13, 2], .5, sort=0, seed=s, pending='round 3')
    for k, ss in (('gold', (1, 2, 5)), ('green', (3, 4, 6))):
        for q, s in enumerate(ss):
            put('bush_%s_%s' % (k, 'abc'[q]), W.bush(k, s), [W.BUW // 2, W.BUH - 5], [-20, -9, 20, 0], .4, sort=0, pending='round 3')
    put('woodpile', W.woodpile(), [36, 44], [-32, -10, 32, 0], .7, sort=0, pending='round 3')
    put('loose_log', W.loose_log(), [13, 11], [-11, -5, 11, 0], .7, sort=0, pending='round 3')
    for n, a, b, f, bx in (('chopping_block', Z.block, W.block2, [22, 45], [-16, -10, 16, 0]), ('shipping_box', Z.box, W.box2, [30, 53], [-24, -12, 24, 0])):
        put(n, a(), f, bx, .8, sort=0, locked='round 2')
        put(n + '_b', b(), f, bx, .8, sort=0, **pol)
    put('crow', Z.crow(), [7, 12], sort=0, note='a stand-in until the creatures\' crow passes')
    for q in range(12):
        put('hay_%02d' % q, Z.wisp(40 + q, 7 + q % 5, 13 + (q * 5) % 9), [13, 26], sort=0)
    put('oak_shadow', Q2.oak_shade(), [78, 34], shadow=True)
    for n, k in (('well', 'well'), ('fence_post', 'fence'), ('fence_v_post', 'fence_v'), ('bush', 'bush'), ('woodpile', 'woodpile'), ('chopping_block', 'block'), ('shipping_box', 'box')):
        q, dx, dy = Q2.shade(k)
        put(n + '_shadow', q, [int(-dx), int(-dy)], shadow=True)
    # atlases
    at = lambda w, h, m='RGBA', c=0: Image.new(m, (w, h), c)
    t = at(16 * W.CW, 5 * W.CH)
    for z in range(5):
        for q in range(16):
            paste(t, CL(z if z < 4 else 1 + q % 3, q, z == 4), q * W.CW, z * W.CH)
    t.save(S('clumps.png'))
    t = at(7 * 11, 3 * 8)
    for q in range(21):
        paste(t, I(W.stone(q % 7, q // 7)), q % 7 * 11, q // 7 * 8)
    t.save(S('stones.png'))
    t = at(35, 18)
    for q in range(15):
        c = Y.Cv(7, 6)
        c.grid(0, 0, Y.LF[q % 5], dict(zip('dcb', Q2.LEAF[q // 5])))
        paste(t, I(c), q % 5 * 7, q // 5 * 6)
    t.save(S('leaves.png'))
    e, mask, wet, rim, tone = at(512, 64), at(512, 288, 'L'), at(512, 288, 'L'), at(640, 240), at(512, 288, 'L', 128)
    for c in range(16):
        q = [bool((c >> k) & 1) for k in range(4)]
        for v in (0, 1):
            x = Y.edge_tile(*[int(z) for z in q], var=v)
            for a, b in zip(Y.GRASS + Y.DIRT, (*W.GR[:4], *W.DR[:4])):
                x.a[(x.a[..., 3] > 0) & (x.a[..., :3] == np.array(Y.rgb(a), np.uint8)).all(-1), :3] = Y.rgb(b)
            e.paste(I(x), (c * 32, v * 32))
        for k in range(9):
            i, j = k % 3, k // 3
            m, d = Z.soil_cut(i, j, *q)
            for im, x in ((mask, m * 255), (tone, 128 + d * 40), (wet, Z.soil_wet(i, j, *q) * 255)):
                im.paste(Image.fromarray(x.astype(np.uint8)), (c * 32, k * 32))
        for k in range(6):
            rim.paste(I(rim2(k % 3, k // 3, *q)), (c * 40, k * 40))
    for n, x in (('edge_grass_on_dirt', e), ('soil_mask', mask), ('soil_shade', tone), ('soil_wet_mask', wet), ('soil_rim', rim)):
        x.save(S(n + '.png'))
    for n, w in (('tex_soil_dry', False), ('tex_soil_wet', True)):
        Image.fromarray(W.soil_tex(w)).save(S(n + '.png'))
    for n, c in (('tex_grass', W.GR[2]), ('tex_dirt', W.DR[2])):
        at(192, 192, 'RGB', Y.rgb(c)).save(S(n + '.png'))
    GROUND().convert('RGB').save(S('yard_ground.png'))
    J['ground'] = {
        'why flat': 'tex_grass and tex_dirt are one tone each: anything baked into a 192 px tile was seen repeating. Everything is strewn by world position',
        'strew grass': 'yard3.ground(): a density field from two octaves of noise (74 px, and 30 px at .55), less .13, times 3, plus the feet of fences and walls and the banks of paths. Over .75 clumps of size 1, 2, 3 '
                       '(.22, .46, .32); over .3 sizes 0, 1, 2 (.3, .5, .2); thinner, single 0s and 1s. Spacing .56 of the two sizes (4.5, 7, 10.5, 14 px) added, rows counted 1.75 times. Draw by row. Under a thick drift '
                       'paint its ground ' + Y.M(W.GR[1], W.GR[2], .45) + '; on the open field short strokes a breath off its tone, crowded by a slow noise',
        'clumps.png': '16 columns x 5 rows of 40 x 26, foot at (20, 23): size 0 sprig, 1 tuft, 2 clump, 3 big clump, then dry ones of sizes 1, 2, 3 in turn (one in fourteen)',
        'stones.png': '7 shapes x 3 tints of 11 x 8. Seven groups in the whole yard: one big one and its crumbs, never evenly along a path',
        'leaves.png': '5 columns x 3 rows of 7 x 6: thick under the oak, blown against fences, a wall and the woodpile',
        'edge_grass_on_dirt.png': '16 columns x 2 variants of 32 px on the dirt. Column = dirt at the corners: 1 top left, 2 top right, 4 bottom left, 8 bottom right. Strew clumps over it',
        'tex_soil_dry.png, tex_soil_wet.png': '320 x 256, seamless, sampled in world space, the same furrows wet and dry',
        'soil_mask.png': '16 columns x 9 rows of 32 px: where the soil is. Column = tilled neighbours: 1 up, 2 down, 4 left, 8 right. Row = (j mod 3) * 3 + (i mod 3)',
        'soil_shade.png': 'the same cells: 128 nothing; 48 and 88 two and one steps darker, 168 one lighter, in the soil\'s five tones ' + ' '.join(Z.SO) + ' (wet ' + ' '.join(Z.WE) + ')',
        'soil_wet_mask.png': 'the same rows; column = WET neighbours: where the wet texture shows, inside soil_mask', 'soil_rim.png': '16 columns x 6 rows of 40 px, drawn 4 px up and left of the square, only where the plot lies in grass'}
    J['yard'] = {'ground': 'yard_ground.png', 'size': [VW, VH], 'farmhouse': [HX + fx, HY + fy], 'plot': {'at': list(PLOT[:2]), 'squares': list(PLOT[2:])},
                 'things': [[n, x, y, yy] for (n, y, c, x, yy) in rows() if n not in ('her', 'crop')], 'note': 'things: name, canvas x, foot row, canvas y'}
    json.dump(J, open(S('yard.json'), 'w'), indent=1)
    dr, we = (np.asarray(Image.open(S(n)).convert('RGB')) for n in ('tex_soil_dry.png', 'tex_soil_wet.png'))
    mk, shd, wm = (np.asarray(Image.open(S(n))) for n in ('soil_mask.png', 'soil_shade.png', 'soil_wet_mask.png'))
    bad = 0
    pal = lambda P: np.array([Y.rgb(c) for c in P], np.uint8)
    for j in range(PLOT[3]):
        for i in range(PLOT[2]):
            ed = (j > 0, j < PLOT[3] - 1, i > 0, i < PLOT[2] - 1)
            wn = tuple((i + a, j + b) in WETS for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))) if (i, j) in WETS else None
            sl = lambda q: (slice((j % 3 * 3 + i % 3) * 32, (j % 3 * 3 + i % 3) * 32 + 32), slice(sum(int(z) << k for k, z in enumerate(q)) * 32, sum(int(z) << k for k, z in enumerate(q)) * 32 + 32))
            t = (dr[j * 32:j * 32 + 32, i * 32:i * 32 + 32][:, :, None] == pal(Z.SO)).all(-1).argmax(-1)
            t = np.clip(t + (shd[sl(ed)].astype(int) - 128) // 40, 0, 4)
            o = pal(Z.SO)[t]
            if wn:
                k = wm[sl(wn)] > 0
                o[k] = pal(Z.WE)[t][k]
            c, k = soil2(i, j, *ed, wn), mk[sl(ed)] > 0
            bad += int((k != c.m).sum() + (o[k & c.m] != c.a[k & c.m][:, :3]).any(-1).sum())
    assert bad == 0, 'the soil atlases differ from the drawing by %d px' % bad
    print('%d pieces, %d files in %s; the soil atlases rebuild the plot, 0 px' % (len(J['pieces']), len(os.listdir(out)), out))


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if c == 'lock':
        lock()
    elif c == 'locks':
        L = check_locks()
        for q in L:
            print('%s: %d px differ' % q)
        sys.exit(1 if any(d for _, d in L) else 0)
    elif c == 'show':
        os.makedirs(sys.argv[2], exist_ok=True)
        for n, im in views().items():
            im.resize((VW * 2, VH * 2), 0).save(os.path.join(sys.argv[2], 'yard3_%s.png' % n))
    elif c == 'export':
        export(sys.argv[2])
    else:
        sys.exit(0 if check() else 1)
