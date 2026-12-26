#!/usr/bin/env python3
"""yard4.py: the farmhouse yard, ROUND 4. Round 3's files (yard3_f.py, yard3.py) stay as they were judged: what the critics adopted is
locked from them here (the house, the well, the block, the box and the run across with their polish, and the night as it is lit).

    python3 yard4.py lock               writes locked/yard_{house,well,block,box,fence,night}_r3 (never over one)
    python3 yard4.py locks              compares every lock of the yard with a fresh drawing
    python3 yard4.py show <outdir>      the yard by day, dusk and night at 2x
    python3 yard4.py check              the locks, repeats, seams, outlines, the gap between the rails, the leafy edges, the light
    python3 yard4.py export <outdir>    PNG + yard.json for the valley builder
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
import yard3 as Q3
import yard3_f as W
import yard4_f as X4

I, arr = Q2.I, Q3.arr
VW, VH, HX, HY, HER, PLOT, OAK, WELL = Q3.VW, Q3.VH, Q3.HX, Q3.HY, Q3.HER, Q3.PLOT, Q3.OAK, Q3.WELL
field, paste = Q2.field, Q2.paste

# ---------------------------------------------------------------- round 3's locks
LOCKS = {'yard_house_r3': (lambda: {**W.house3(), 'lamp': Q1.glowlayer()}, "the house with its small polish, beside round 2's: day 7.5 (7) / 7.5 (7.5), night 7 (5.5) / 7 (5)"),
         'yard_well_r3': (lambda: {'well': W.well3()}, 'the well, its crank clear of the eave: 7 (6.5) / 7 (6.5)'),
         'yard_block_r3': (lambda: {'block': W.block2()}, 'the chopping block: 6.5 (6) / 6.5 (6)'),
         'yard_box_r3': (lambda: {'box': W.box2()}, 'the shipping box: 7 (6.5) / 6.5 (6)'),
         'yard_fence_r3': (W.fence_across, "the run across, its posts told apart: 6.5 (6) / 6 (6)"),
         'yard_night_r3': (lambda: {'night': np.dstack([np.asarray(Q3.views()['night']), np.full((Q2.VH, Q2.VW), 255, np.uint8)])},
                           "the night as lit by yard3.py (moon_crisp, edge_of, lamp_light, grade): edges 6.5 (4.5) / 6.5 (4.5), lamp 6.5 (5.5) / 6.5 (5), the old ones BLOCKING in both. The rules are in yard3.export()'s 'night'")}


def lock():
    for n, (f, note) in LOCKS.items():
        d = os.path.join(HERE, 'locked', n)
        if os.path.exists(d):
            print(n, 'is locked already')
            continue
        P = {k: arr(c) for k, c in f().items()}
        os.makedirs(d)
        for k, a in P.items():
            Image.fromarray(a).save(os.path.join(d, k + '.png'))
        json.dump({'piece': n, 'round': 3, 'scores': note, 'drawn_by': 'yard3.py' if 'night' in n else 'yard3_f.py', 'files': {k: [a.shape[1], a.shape[0]] for k, a in P.items()}}, open(os.path.join(d, 'item.json'), 'w'), indent=1)
        print(n, 'locked:', ', '.join(P))


def check_locks():
    out = Q3.check_locks()
    for n, (f, _) in LOCKS.items():
        df = 0
        for k, c in f().items():
            a, b = np.asarray(Image.open(os.path.join(HERE, 'locked', n, k + '.png')).convert('RGBA')), arr(c)
            df += int((np.where(a[..., 3:] > 0, a, 0) != np.where(b[..., 3:] > 0, b, 0)).any(-1).sum()) if a.shape == b.shape else 10 ** 6
        out.append((n, df))
    return out


# ---------------------------------------------------------------- the ground
_C = {}


def CL(z, k, dry):
    if (z, k, dry) not in _C:
        _C[z, k, dry] = I(X4.clump(z, k, dry))
    return _C[z, k, dry]


def bladed(m, rng, lo=2, hi=6, gap=2.2):
    """a patch with grass for an edge: strokes stood along its upper rim and hung from its lower one, none the same length"""
    H, V = m.shape
    out = ndi.binary_opening(m, iterations=1)
    ys, xs = np.nonzero(out)
    for i in rng.permutation(len(ys))[:int(len(ys) / gap)]:
        y, x = ys[i], xs[i]
        L = int(rng.integers(lo, hi))
        dx = rng.uniform(-.5, .5)
        for q in range(L):
            X, Y_ = int(round(x + dx * q)), y - q
            if 0 <= X < V and 0 <= Y_ < H:
                out[Y_, X] = True
    return out


def ground(parts=False):
    """round 3's painted ground with one pass more. The field has a second quiet tone under it in broad patches with grass for edges; blades and
    clumps lean every way. The dirt is less peach; the lane is two wheel ruts side by side with grass standing between them"""
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    m = Q2.bare()
    rng = np.random.default_rng(91)
    G, D = [Y.rgb(c) for c in W.GR], [Y.rgb(c) for c in X4.DR]
    a = np.zeros((VH, VW, 3), np.uint8)
    a[:] = G[2]
    d_in, d_out = ndi.distance_transform_edt(m), ndi.distance_transform_edt(~m)
    thick = field(VW, VH, 74, 11) + .55 * field(VW, VH, 30, 12)
    plot = (xs > PLOT[0] - 6) & (xs < PLOT[0] + PLOT[2] * 32 + 6) & (ys > PLOT[1] - 4) & (ys < PLOT[1] + PLOT[3] * 32 + 10)
    house = (xs > HX + 2) & (xs < HX + 228) & (ys > 60) & (ys < HY + Y.FOOT)
    f2 = field(VW, VH, 92, 31) + .45 * field(VW, VH, 34, 32) + .22 * field(VW, VH, 9, 33)
    a[bladed(f2 > .10, rng, 3, 9, 1.3)] = Y.rgb(Y.M(W.GR[2], '#94934f', .42))                             # the second tone: drier ground, where the sun lies longest
    # the field's own patches: a lighter one and a duller one, wandering, streaked along the wind
    f1 = field(VW, VH, 58, 21) + .5 * field(VW, VH, 22, 22) + .25 * field(VW, VH, 9, 23)
    tone = [Y.rgb(c) for c in (Y.M(W.GR[2], W.GR[3], .55), Y.M(W.GR[2], W.GR[1], .42), Y.M(W.GR[2], W.GR[1], .22))]
    for _ in range(9000):                                                                 # short strokes lying with the wind, crowded where the field turns lighter or duller: a nap, never a patch
        x, y = int(rng.integers(0, VW - 4)), int(rng.integers(6, VH))
        v = f1[y, x]
        if rng.random() > np.clip(abs(v) * 3.4 - .28, .035, .95):
            continue
        c = tone[0] if v > 0 else tone[1] if rng.random() < .6 else tone[2]
        L, dx = int(rng.integers(2, 6)), rng.uniform(-.5, .5)
        for q in range(L):
            a[y - q, min(VW - 1, max(0, int(round(x + dx * q))))] = c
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
    for side, off, ph in ((1, 9.5, 0), (-1, 9.5, 5)):
        q = ld * ls - (off * side + wander)
        e = np.clip(.80 + .34 * np.sin((lt + ph) * .052 + .4) + .18 * np.sin((lt + ph) * .13 + 2), .30, 1) * np.clip((lt - 10) / 34, 0, 1)
        w = 3.0 * e + .4 * np.sin(lt * .5 + ph) * e
        k = m & (np.abs(q) <= w) & (e > .12)
        a[k] = Y.rgb(Y.M(X4.DR[1], X4.DR[2], .45))
        a[k & (np.abs(q + .5) <= w - 1.4) & (field(VW, VH, 7, 52) > -.12)] = D[1]
        lip = m & (q > w) & (q <= w + 1) & (e > .45) & (field(VW, VH, 8, 51) > -.05)
        a[lip] = D[4]
    old = Z.GR, Z.DR
    Z.GR, Z.DR = W.GR, X4.DR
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
            c = X4.DR[1] if rng.random() < .5 else X4.DR[4]
            for (u, v) in (((0, 0), (1, 0), (2, 1)), ((0, 0), (1, 0)), ((0, 1), (1, 0), (2, 0), (3, 0)))[int(rng.integers(0, 3))]:
                im.putpixel((x + u, y + v), Y.rgb(c) + (255,))
    for _ in range(420):                                                                  # what the wheels leave standing between them
        x, y = int(rng.integers(0, VW)), int(rng.integers(0, VH))
        if m[y, x] and lt[y, x] > 44 and abs(ld[y, x] * ls[y, x] - wander[y, x]) < 3.4 and field(VW, VH, 24, 61)[y, x] > -.18:
            lay.append((y, CL(int(rng.choice([0, 0, 1])), int(rng.integers(0, 16)), bool(rng.random() < .2)), x - 20, y - 23))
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


# ---------------------------------------------------------------- what stands
NEW = {'fix': True}                                             # the corrections beside the locks: house, well, block, the run across
OAK_SEED = 2
_R = {}


def rows():
    k = NEW['fix']
    if k not in _R:
        _R[k] = _rows(k)
    return _R[k]


def _rows(fix):
    L, V = (X4.house4 if fix else W.house3)(), X4.fence_away()
    F = X4.fence_across() if fix else W.fence_across()
    A = [('house_back', Y.WALLF + HY, L['back'], HX, HY), ('house_front', Y.DECKF + 1 + HY, L['front'], HX, HY), ('house_wing', Y.FOOT + HY, L['wing'], HX, HY)]
    A.append(('oak', OAK[1], X4.oak(OAK_SEED), OAK[0] - X4.OW // 2, OAK[1] - (X4.OH - 8)))
    A.append(('well', WELL[1], (X4.well4 if fix else W.well3)(), WELL[0] - 34, WELL[1] - 87))

    def h(k, x, y):
        c = F[k]
        A.append(('fence', y, c, x - 5 - (c.w in (80, 14)), y - Y.FFOOT))
    for q, k in enumerate(('h_b', 'h_a', 'h_c')):
        h(k, 8 + 64 * q, 192)
    h('end', 200, 192)
    for (k, y) in (('v_a', 272), ('v_c', 351)):
        A.append(('fence_v', y, V[k], 8 - 12, y - X4.FBAY - 35))
    for q, k in enumerate(('h_down', 'h_a', 'h_c', 'h_b')):
        h(k, 454 + 64 * q, 122)
    for q, k in enumerate(('h_c', 'h_b', 'h_a', 'h_b', 'h_c', 'h_a')):
        h(k, 8 + 64 * q, 352)
    h('end', 392, 352)
    h('h_a', 522, 352)
    h('h_c', 586, 352)
    B = lambda n, y, c, x, fy: A.append((n, y, c, x, y - fy))
    B('woodpile', 168, X4.woodpile(), 458, 44)
    B('log', 183, X4.loose_log(), 449, 11)
    B('block', 210, (X4.block3 if fix else W.block2)(), 466, 45)
    B('box', 348, W.box2(), 462, 53)
    for (k, s, x, y) in (('gold', 2, 536, 117), ('green', 3, 146, 176), ('green', 4, 572, 338), ('gold', 1, 196, 338)):
        B('bush', y, X4.bush(k, s), x, X4.BUH - 5)
    for (n, y, c, x, yy) in Q3._rows2():
        if n in ('wisp', 'crow', 'her', 'crop'):
            A.append((n, y, c, x, yy))
    return A


def house_mask():
    return X4.house4()['whole'].m


def contact():
    """where a heavy thing meets the ground: two or three dark rows right under its foot, a touch to the right, under the soft shadow's middle"""
    out = np.zeros((VH, VW), float)
    for (n, y, c, x, yy) in rows():
        if n not in ('well', 'box', 'woodpile', 'block', 'log'):
            continue
        a = arr(c)[..., 3] > 0
        lab, k = ndi.label(a, np.ones((3, 3)))
        a = lab == 1 + int(np.argmax(ndi.sum(a, lab, range(1, k + 1))))
        m = np.zeros((VH + 40, VW + 40), bool)
        m[yy + 20:yy + 20 + a.shape[0], x + 20:x + 20 + a.shape[1]] = a
        m = m[20:-20, 20:-20]
        low = np.zeros_like(m)
        low[max(0, y - 12):y + 2] = True
        s = lambda dy, dx: np.roll(np.roll(m & low, dy, 0), dx, 1)
        far = s(3, 1) | s(3, 3) | s(2, 4)
        near = s(1, 0) | s(2, 1) | s(1, 2)
        out = np.maximum(out, np.where(near & ~m, .52, np.where(far & ~m, .30, 0)))
    return out


def shadows(who=True):
    old = Q2.rows, Q2.FEET['fence_v']                                                       # the house's shadow is round 2's lock
    Q2.rows, Q2.FEET['fence_v'] = rows, 12
    try:
        s = Q2.shadows(who)
    finally:
        Q2.rows, Q2.FEET['fence_v'] = old
    # the rails going away throw a thin line of shade each, to the right
    for (n, y, c, x, yy) in rows():
        if n == 'fence_v':
            a = c.m.copy()
            a[y - yy - 8:] = False
            for (dx, dy) in ((5, 4), (6, 4)):
                X, Y_ = x + dx, yy + dy
                q = np.zeros((VH, VW), bool)
                b = a[max(0, -Y_):, max(0, -X):]
                q[max(0, Y_):max(0, Y_) + b.shape[0], max(0, X):max(0, X) + b.shape[1]] = b[:VH - max(0, Y_)]
                k = q & (s[..., 3] < 58)
                s[k] = (38, 26, 44, 58)
    k = contact() * 255
    q = k > s[..., 3]
    s[q] = np.dstack([np.full((VH, VW), 38), np.full((VH, VW), 26), np.full((VH, VW), 44), k]).astype(np.uint8)[q]
    return s


soil2, rim2 = X4.soil2, Q3.rim2


def compose(sun=1.0, who=True):
    im, fr, wh = Q3.compose(sun, who, sys.modules[__name__])
    for (n, y, c, x, yy) in rows():                                                                               # sawn ends: pale by day, not the brightest things in the dark
        if n in ('woodpile', 'log', 'block'):
            t = Image.new('RGBA', (VW, VH))
            paste(t, I(c), x, yy)
            wh[(np.asarray(t)[..., 3] > 0) & (fr == y)] = 4
    return im, fr, wh


def grade(c, mode, who=True):
    """round 3's grade (the lock yard_night_r3) with four corrections: the boards beside the lit window go amber, at dusk the wall under the porch
    roof stays violet so the lamp is the only fire, sawn ends drink the moon as leaves do, and no shade is altered anywhere else"""
    base, fr, wh = c
    a = np.asarray(base.convert('RGB')).astype(np.float32) / 255
    if mode == 'day':
        return base.convert('RGB')
    ys, xs = np.mgrid[0:VH, 0:VW].astype(float)
    porch = (fr == Y.WALLF + HY) & (ys > HY + 117) & (xs < HX + Y.WX0)
    L = Q3.lamp_light(fr, np.minimum(wh, 3))
    r = np.hypot((xs - Q3.WINX) / 1.25, np.floor(ys / 5) * 5 + 2.5 - (Y.LW[1] + Y.LW[3]) / 2 - HY)
    L = np.where((wh == 1) & ~porch, np.maximum(L, .80 * np.exp(-(r / 54) ** 1.7)), L)[..., None]
    lum = (.299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2])[..., None]
    warm = (a * .72 + lum * .28) * np.array([1.0, .74, .45]) * L
    if mode == 'dusk':                                                                           # light on what faces it, violet everywhere else; the ground faces nothing
        t = np.clip((lum - .44) / .36, 0, 1)
        t = t * t * (3 - 2 * t) * np.where(porch, .22, np.where(wh > 0, 1, .42))[..., None]
        o = a * (np.array([112, 122, 184]) / 255 * (1 - t) + np.array([250, 178, 128]) / 255 * t) * .92 + np.array([.030, .018, .055]) + warm * .55
    else:
        o = warm + np.where((wh == 4)[..., None], .70, 1) * Q3.moon_crisp(a, np.minimum(wh, 3))
        e = Q3.edges_night(sys.modules[__name__], who)[..., None] * (1 - np.clip(L * 2.6, 0, 1)) * (.35 + .65 * lum)
        o = 1 - (1 - np.clip(o, 0, 1)) * (1 - np.array([104, 128, 178]) / 255 * .52 * e)
    g = Image.new('RGBA', (VW, VH))
    paste(g, I(Q1.glowlayer()), HX, HY)
    ga = np.asarray(g).astype(np.float32) / 255
    al = ga[..., 3:] * (fr <= Q3.FOOTW)[..., None]
    o = o * (1 - al) + ga[..., :3] * al
    bl = ndi.gaussian_filter(ga[..., :3] * al, (9, 9, 0)) * (.30 if mode == 'night' else .16)
    o = 1 - (1 - np.clip(o, 0, 1)) * (1 - bl * np.array([1, .72, .38]))
    return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8))


def views(who=True):
    b, n = compose(who=who), compose(.30, who=who)
    return {'day': grade(b, 'day', who), 'dusk': grade(b, 'dusk', who), 'night': grade(n, 'night', who)}


def show(out):
    os.makedirs(out, exist_ok=True)
    for k, v in views().items():
        v.resize((VW * 2, VH * 2), 0).save(os.path.join(out, 'y4_%s.png' % k))


# ---------------------------------------------------------------- the checks
def ragged(c, foot=0):
    """how leafy an edge is: the length of the outline over the length of the same outline smoothed"""
    m = c.m.copy()
    if foot:
        m[foot:] = False
    L = lambda k: float((k & ~ndi.binary_erosion(k)).sum())
    return L(m) / L(ndi.gaussian_filter(np.pad(m, 9).astype(float), 3) > .5)


def check():
    bad = []

    def say(ok, s):
        print(('ok    ' if ok else 'FAIL  ') + s)
        if not ok:
            bad.append(s)
    for n, d in check_locks():
        say(d == 0, 'lock %s: %d px differ' % (n, d))
    lu = lambda c: float(Q1.lum(np.array(Y.rgb(c))))
    g, m, n = ground(parts=True)
    a = np.asarray(g.convert('RGB'))
    f = (slice(0, 180), slice(440, 640))
    say(Q2.repeats(a) < .5 and Q2.repeats(a[f]) < .3, 'the painted ground: the most any shift matches it %.2f, its open field %.2f; %d clumps' % (Q2.repeats(a), Q2.repeats(a[f]), n))
    say(not (a == np.array(Y.rgb(Y.OUT))).all(-1).any(), 'the ground carries no outline')
    say(lu(X4.DR[2]) - lu(W.GR[2]) >= 24, 'grey: the lane %.0f over the grass %.0f' % (lu(X4.DR[2]), lu(W.GR[2])))
    pk = lambda c: (lambda q: int(q[0]) - int(q[1]))(Y.rgb(c))
    say(pk(X4.DR[2]) < pk(W.DR[2]), 'the dirt less peach: red over green %d (round 3: %d)' % (pk(X4.DR[2]), pk(W.DR[2])))
    for w in (False, True):
        t = X4.soil_tex(w)
        for ax, (j, mean, mx) in zip(('down', 'across'), Q1.seam(t)):
            say(j <= mx, 'soil %s, join %s: step %.1f, inside %.1f on average and %.1f at most' % ('wet' if w else 'dry', ax, j, mean, mx))
    t = X4.soil_tex()
    say(Q2.repeats(t) < .5, 'soil: the most any shift matches it %.2f' % Q2.repeats(t))
    run = lambda t: max(max(len(s) for s in ''.join('1' if v else '0' for v in r).split('0')) for r in (t == np.array(Y.rgb(Z.SO[0]), np.uint8)).all(-1))
    say(run(t) <= run(W.soil_tex()) + 12, 'soil: the longest unbroken dark line %d px (round 3: %d)' % (run(t), run(W.soil_tex())))
    V = X4.fence_away()
    for k, c in V.items():                                                                  # ground between the rails, all the way from post to post
        gap = []
        for y in range(X4.FBAY + 35 - X4.FBAY + 3, X4.FBAY + 35 - 32):
            r = np.nonzero(c.m[y])[0]
            inside = [x for x in range(r.min(), r.max()) if not c.m[y, x]]
            gap.append(len(inside))
        say(min(gap) >= 2 and np.mean(gap) >= 3, 'fence away %s: ground between its rails in every row, %d px at least and %.1f on average' % (k, min(gap), np.mean(gap)))
    wp = X4.woodpile()
    R = [q[2] for q in X4.piled()]
    q = c_ = wp.m[14:44, 9:58]
    say(q.all(), 'woodpile: no daylight through it; %d pieces from %.1f to %.1f px, %d split' % (len(R), min(R), max(R), sum(p[4] is not None for p in X4.piled())))
    ST = {'house': (X4.house4()['whole'], 90, .035), 'well': (X4.well4(), 39, .035), 'block': (X4.block3(), 39, .05), 'woodpile': (wp, 39, .05), 'loose log': (X4.loose_log(), 27, .05),
          'fence away a': (V['v_a'], 39, .05), 'fence away b': (V['v_b'], 39, .05), 'fence away c': (V['v_c'], 39, .05)}
    for k, c in X4.fence_across().items():
        ST['fence ' + k] = (c, 39, .05)
    for n, (c, cap, gr) in ST.items():
        if n == 'block':
            c.a[~Q3.solid(c.m, 200)] = 0
        q, k = Q1.outline_ring(c), len(np.unique(c.a[c.m][:, :3], axis=0))
        ln = Q1.lone(c.a[..., :3], c.m & ~Y.edge(c.m)) / c.m.sum()
        dt = Q1.dither(np.where(c.m[..., None], c.a[..., :3], 0))
        say(q > .9 and k <= cap and ln <= gr and dt == 0, '%s: outline %.0f %%, %d colours (cap %d), lone pixels %.1f %% (cap %.1f), %d checkers' % (n, 100 * q, k, cap, 100 * ln, 100 * gr, dt))
    LV = {'oak': (X4.oak(2), W.oak(2), 118), 'bush, gold': (X4.bush('gold', 1), W.bush('gold', 1), 36), 'bush, green': (X4.bush('green', 3), W.bush('green', 3), 36)}
    for n, (c, o, ft) in LV.items():
        e = Y.edge(c.m)
        e[ft - 4 if ft < 40 else 999:] = False                                                  # above the hem, where the grass stands over it
        dark = (Q1.lum(c.a[..., :3])[e] < 62).mean()
        _, parts = ndi.label(c.m, np.ones((3, 3)))
        k = len(np.unique(c.a[c.m][:, :3], axis=0))
        ln = Q1.lone(c.a[..., :3], c.m & ~e) / c.m.sum()
        say(dark > .9 and parts == 1 and k <= 27 and ln < .12, '%s: a dark ring round %.0f %% of it, %d part, %d colours, lone pixels %.1f %%' % (n, 100 * dark, parts, k, 100 * ln))
        say(ragged(c, ft) > ragged(o, ft), '%s: its outline is %.2f times a smooth one (round 3: %.2f)' % (n, ragged(c, ft), ragged(o, ft)))
    sat = lambda c: float((c.a[c.m][:, :3].max(1).astype(int) - c.a[c.m][:, :3].min(1)).mean())
    k = X4.oak(2)
    k.a[118:] = 0
    o = W.oak(2)
    o.a[118:] = 0
    say(sat(k) < sat(o), 'the oak a step quieter: mean chroma %.0f (round 3: %.0f)' % (sat(k), sat(o)))
    T = [X4.oak(s) for s in range(1, 11)]
    worst = (0, 0)
    for i in range(10):
        for j in range(i):
            k = T[i].m & T[j].m
            worst = max(worst, (k.sum() / (T[i].m | T[j].m).sum(), -np.abs(Q1.lum(T[i].a[k][:, :3]) - Q1.lum(T[j].a[k][:, :3])).mean()))
    say(worst[0] < .9 or -worst[1] >= 12, 'ten oaks: the two most alike share %.0f %% of their outline and differ inside by %.0f' % (100 * worst[0], -worst[1]))
    # the light
    v = views()
    n = np.asarray(v['night']).astype(float)
    x0, y0, x1, y1 = Y.LW[0] + HX + 4, Y.LW[1] + HY + 4, Y.LW[2] + HX - 2, Y.LW[3] + HY - 5
    b = np.zeros((VH, VW), bool)
    b[y0:y1, x0:x1] = True
    far = ~ndi.binary_dilation(b, iterations=5)
    li, wa = Q1.lum(n), n[..., 0] - n[..., 2]
    say(li[b].mean() > 1.4 * np.percentile(li[far], 99.5), 'night: the window %.0f, the brightest half per cent of the rest %.0f' % (li[b].mean(), np.percentile(li[far], 99.5)))
    away = np.ones((VH, VW), bool)
    away[:, HX + 90:HX + 290] = False
    say(li[away].mean() < 22, 'night: away from the window the dark is %.0f of 255, its brightest hundredth %.0f' % (li[away].mean(), np.percentile(li[away], 99)))
    old = Q1.lum(np.asarray(Image.open(os.path.join(HERE, 'locked', 'yard_night_r3', 'night.png')).convert('RGB')).astype(float))
    p = (slice(128, 168), slice(464, 522))
    say(li[p].max() < old[p].max(), 'night: the brightest sawn end %.0f (round 3: %.0f)' % (li[p].max(), old[p].max()))
    d, o = [np.asarray(q['dusk']).astype(float) for q in (v, Q3.views())]
    p = (slice(HY + 120, HY + 165), slice(HX + 8, HX + 60))
    r = [(q[p][..., 0] - q[p][..., 2]).mean() for q in (d, o)]
    say(r[0] < .5 * r[1], 'dusk: the porch wall, red over blue %.0f (round 3: %.0f); the window %.0f' % (r[0], r[1], (d[b][:, 0] - d[b][:, 2]).mean()))
    print('\n%d failed' % len(bad))
    return not bad


# ---------------------------------------------------------------- export
class _Over:
    """a module with some of its names answered by others"""

    def __init__(self, mod, **k):
        self.__dict__.update(k)
        self.__dict__['_mod'] = mod

    def __getattr__(self, n):
        return getattr(self._mod, n)


def export(out):
    """round 3's export with this round's pieces in it. The names stay: what is adopted takes the plain name, a correction waiting for the critics
    ends in _b, the rest is pending"""
    names = ('clump', 'soil_tex', 'soil2', 'oak', 'bush', 'woodpile', 'loose_log', 'fence_away', 'fence_across', 'DR')
    new = {n: getattr(X4, n) for n in names}
    new.update(house3=X4.house4, well3=X4.well4, block2=X4.block3)
    put = {'W': _Over(W, **new), 'Z': _Over(Z, house2=W.house3, well2=W.well3, block=W.block2, box=W.box2), 'Y': _Over(Y, fence=W.fence_across),
           'CL': CL, 'GROUND': GROUND, 'rows': rows, 'soil2': X4.soil2, 'rim2': rim2, 'house_mask': house_mask}
    old = {k: getattr(Q3, k) for k in put}
    try:
        for k, v in put.items():
            setattr(Q3, k, v)
        Q3.export(out)
    finally:
        for k, v in old.items():
            setattr(Q3, k, v)
    J = json.load(open(os.path.join(out, 'yard.json')))
    P = J['pieces']
    for n in ('farmhouse_b_shadow', 'shipping_box_b'):                                       # no variant of these: the lock stands
        for f in (P[n]['src'], P[n].get('moon')):
            if f:
                os.remove(os.path.join(out, f))
        del P[n]
    F = X4.fence_across()
    for n, p in P.items():
        if n.endswith('_b') and n[:6] == 'fence_' and n[6:-2] in F:
            p['foot'] = [5 + (F[n[6:-2]].w in (80, 14)), Y.FFOOT]
        if n[:7] == 'fence_v' and 'shadow' not in n:
            p.update(foot=[12, X4.FBAY + 35], box=[-6, -X4.FBAY - 2, 6, 0], box_squares=[-.188, round(-(X4.FBAY + 2) / 32, 3), .188, 0], step=[0, -X4.FBAY],
                     short_bay='call yard4_f.fence_away(bay) for another length: the rails end on the far post, so they cannot be cut short')
        if 'locked' in p:
            p['locked'] = 'round 2, adopted' if n == 'farmhouse_shadow' else 'round 1' if n == 'farmhouse_lamp' else 'round 3, adopted'
        elif p.get('pending') == 'polish':
            p['pending'] = 'round 4, a correction beside its lock'
        elif 'pending' in p:
            p['pending'] = 'round 4'
    J['about'] = J['about'].replace('round 3', 'round 4').replace('a small polish variant beside its lock, not adopted yet', 'a correction beside its lock, not adopted yet')
    N = J['night']
    N['round 4, pending'] = {'boards': "the front room's wall takes the larger of the lamp and .80 exp(-(r / 54)^1.7), r stretched 1.25 wide",
                             'dusk': 'the wall under the porch roof faces no light: its share of the evening sun is .22', 'sawn ends': 'woodpile, loose log and block: the moonlit colour x .70',
                             'contact': 'yard4.contact(): under the foot of the well, box, woodpile, block and log two dark rows at .52 and two at .30, a touch to the right, on the shadow layer (keep the darker)',
                             'rails': "the going-away rails throw a thin shade, their own shape moved 5 px right and 4 down, at 58 of 255", 'code': 'yard4.grade(), yard4.shadows()'}
    J['ground']['round 4'] = 'yard4.ground(): a second tone under the field ' + Y.M(W.GR[2], '#94934f', .42) + ' in broad patches (noise of 92, 34 and 9 px) with bladed edges; clumps and strokes lean every way; two ruts 19 px apart along the lane, sprigs between them'
    json.dump(J, open(os.path.join(out, 'yard.json'), 'w'), indent=1)
    miss = [f for p in P.values() for f in (p['src'], p.get('moon')) if f and not os.path.exists(os.path.join(out, f))]
    assert not miss, miss
    print('%d pieces, %d files' % (len(P), len(os.listdir(out))))


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'locks'
    if c == 'lock':
        lock()
    elif c == 'check':
        sys.exit(0 if check() else 1)
    elif c == 'export':
        export(sys.argv[2])
    elif c == 'show':
        show(sys.argv[2])
    else:
        L = check_locks()
        for q in L:
            print('%s: %d px differ' % q)
        sys.exit(1 if any(d for _, d in L) else 0)
