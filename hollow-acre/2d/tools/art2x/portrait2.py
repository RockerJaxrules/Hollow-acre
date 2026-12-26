#!/usr/bin/env python3
"""Hollow Acre chat portraits v2 (P2, style 2): bust-up portraits, adult-proportioned, drawn in code ("math" method, px/METHOD.md).

    python3 portrait2.py sample [OUT]     draw the P2a sample (Caitlyn 'mae', Everett 'pip', Gideon 'gideon'; neutral, happy and
                                          scared; day, night and wet) into OUT (default judge/p2_sample), with 1x and 3x sheets
    python3 portrait2.py install          write the sample's game sheets to 2d/spr/hd/port2/ (<id>.png and port2.json; PORT2.md)
    python3 portrait2.py check            the cluster, colour and value checks, printed PASS/FAIL (exit 1 on a FAIL)

How a portrait is drawn (STANDARD.md sections 2-5):
- The cell is 160x192: the head, neck, shoulders and chest to about the bottom of the ribcage. One art px is one device px at the
  desktop size (PORT2.md).
- Every part is a shape placed by hand at 4x (head, ears, neck, shoulders, arms, bust, clothes, each lock of hair, the beard), lit as a
  volume by the one light from the top left, and stepped into its material's six-step ramp (outline, deep, shadow, base, light,
  highlight; shadows turn violet, lights warm; skin and cloth stop at the light step).
- The 4x picture is reduced to 1x by majority (thin lines win at a quarter), then cleaned: no island of a step under 5 px on skin or
  3 px elsewhere, no pixel without a neighbour of its colour (glints apart).
- A warm coloured outline goes round the silhouette, its lit edges on hair and cloth in the deep step instead; skin always keeps the
  dark outline. Inner contours only where one part overlaps another (hair over the face, the jaw over the neck, cloth over skin).
- The face is placed at 1x, pixel by pixel from its parameters: the eyes (lash line, white, three iris steps, pupil, a 2 px glint),
  the brows, the nose, the mouth, the blush. Face colours are fixed and never shaded.
- Night and wet are grades of the same picture's palette (every pixel is a palette entry, so a grade cannot make noise), plus an
  overlay: a cool moon rim on the shaded side at night; drops on the glasses and skin and darker, clumped hair in the rain.
Nothing here is traced or copied from any game or photo; every shape is written below."""
import sys, os, json, math, colorsys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
D2 = os.path.normpath(os.path.join(HERE, '..', '..'))
CW, CH = 176, 224
S = 4
W4, H4 = CW * S, CH * S
_yy, _xx = np.mgrid[0:H4, 0:W4]
XN = ((_xx + .5) / S).astype(np.float32)
YN = ((_yy + .5) / S).astype(np.float32)
FR = dict(k=1.0, ox=80.0, nx=88.0, oy=0.0)     # a character's drawing frame: x_cell = nx + (x - ox) * k, y_cell = oy + y * k
X, Y = XN, YN


def set_frame(k=1.0, ox=80.0, nx=88.0, oy=0.0):
    """shapes are written in the character's own units; the grids X, Y hold each cell sample's place in those units"""
    global X, Y
    FR.update(k=k, ox=ox, nx=nx, oy=oy)
    X = ((XN - nx) / k + ox).astype(np.float32); Y = ((YN - oy) / k).astype(np.float32)


def tx(x): return FR['nx'] + (x - FR['ox']) * FR['k']
def ty(y): return FR['oy'] + y * FR['k']
LV = np.array([-.45, -.62, .64]); LV = LV / np.linalg.norm(LV)
EXPRS = ['neutral', 'happy', 'sad', 'angry', 'surprised', 'scared', 'wrong', 'love', 'laugh', 'cry', 'smug', 'think']
VARS = ['day', 'night', 'wet']
STEP_THR = [.08, .40, .80, .95]          # deep, shadow, base, light, highlight (STANDARD 5)
OUT, DEEP, SHAD, BASE, LITE, HIGH = range(6)


# ---------------------------------------------------------------- colour
def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def _hue_toward(h, t, a):
    d = ((t - h + .5) % 1) - .5
    return (h + d * a) % 1


def ramp6(base, sh=(.84, .74, .82), dp=(.62, .48, .62), lt=.34, hi=.62, warm=(255, 244, 214), outline=None, ol_t=.6,
          ol_c=(30, 14, 18), lift=0.0):
    """six steps: outline, deep, shadow, base, light, highlight. The shadows are the base multiplied by a violet tint (so every
    material's shade turns the same way, violet and a little richer), the lights a mix toward warm yellow (STANDARD 3).
    lift: added to each channel of the shadows, for near-black materials whose multiplied steps would merge."""
    b = hexc(base) if isinstance(base, str) else tuple(base)
    def mul(t, add=0.0): return tuple(int(round(min(255, c * k + add))) for c, k in zip(b, t))
    shd = mul(sh, lift); d = mul(dp, lift * .5)
    l1 = mix(b, warm, lt); l2 = mix(b, warm, hi)
    ol = outline if outline is not None else mix(d, ol_c, ol_t)
    return [ol, d, shd, b, l1, l2]


# ---------------------------------------------------------------- shapes (in final px; masks at 4x)
def poly(pts):
    im = Image.new('L', (W4, H4), 0)
    ImageDraw.Draw(im).polygon([(tx(x) * S, ty(y) * S) for x, y in pts], fill=255)
    return np.asarray(im) > 127


def ell(cx, cy, rx, ry, rot=0.0):
    if rot:
        c, s_ = math.cos(rot), math.sin(rot); dx, dy = X - cx, Y - cy
        return ((dx * c + dy * s_) / rx) ** 2 + ((-dx * s_ + dy * c) / ry) ** 2 <= 1
    return ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 <= 1


def bez(P, n=60):
    P = np.array(P, float); t = np.linspace(0, 1, n)[:, None]
    if len(P) == 2: return (1 - t) * P[0] + t * P[1]
    if len(P) == 3: return (1 - t) ** 2 * P[0] + 2 * (1 - t) * t * P[1] + t * t * P[2]
    if len(P) == 4: return (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t * t * P[2] + t ** 3 * P[3]
    # a chain of cubic segments through the points (Catmull-Rom)
    pts = []
    Q = np.vstack([P[0], P, P[-1]])
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        for t1 in np.linspace(0, 1, max(8, n // (len(P) - 1)), endpoint=False):
            t2, t3 = t1 * t1, t1 * t1 * t1
            pts.append(.5 * ((2 * p1) + (-p0 + p2) * t1 + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    pts.append(P[-1])
    return np.array(pts)


def ribbon(pts, w):
    """a tapered stroke along pts; w: widths spread along it. Returns (mask, u, v): u in -1..1 across (left of travel = -1), v 0..1 along"""
    pts = np.asarray(pts, float)
    d = np.gradient(pts, axis=0); d /= np.maximum(1e-6, np.linalg.norm(d, axis=1))[:, None]
    nn = np.stack([-d[:, 1], d[:, 0]], 1)
    W = np.interp(np.linspace(0, 1, len(pts)), np.linspace(0, 1, len(w)), w)[:, None] / 2
    L = pts + nn * W; R = pts - nn * W
    mask = poly(list(map(tuple, L)) + list(map(tuple, R[::-1])))
    u = np.zeros((H4, W4), np.float32); v = np.zeros((H4, W4), np.float32)
    ys, xs = np.nonzero(mask)
    if len(ys):
        px = X[ys, xs]; py = Y[ys, xs]
        best = np.full(len(ys), 1e9); bi = np.zeros(len(ys), int)
        for i in range(len(pts)):
            dd = (px - pts[i, 0]) ** 2 + (py - pts[i, 1]) ** 2
            m = dd < best; best[m] = dd[m]; bi[m] = i
        off = (px - pts[bi, 0]) * nn[bi, 0] + (py - pts[bi, 1]) * nn[bi, 1]
        u[ys, xs] = np.clip(off / np.maximum(W[bi, 0], .3), -1, 1)
        v[ys, xs] = bi / max(1, len(pts) - 1)
    return mask, u, v


def shift(m, dx, dy):
    dx, dy = int(round(dx * S * FR['k'])), int(round(dy * S * FR['k'])); o = np.zeros_like(m)
    ys = slice(max(0, dy), H4 + min(0, dy)); yd = slice(max(0, -dy), H4 + min(0, -dy))
    xs = slice(max(0, dx), W4 + min(0, dx)); xd = slice(max(0, -dx), W4 + min(0, -dx))
    o[ys, xs] = m[yd, xd]; return o


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def G(cx, cy, sx, sy):
    return np.exp(-(((X - cx) / sx) ** 2 + ((Y - cy) / sy) ** 2))


def vol(cx, cy, rx, ry, flat=.8, amb=.22, k=.62, nzk=1.0):
    """brightness of an ellipsoid lit from the top left (flat < 1 flattens it toward the viewer)"""
    nx = (X - cx) / rx; ny = (Y - cy) / ry; r2 = np.clip(nx * nx + ny * ny, 0, 1)
    nz = np.sqrt(np.clip(1 - r2 * flat, .02, 1)) * nzk
    L = np.sqrt(nx * nx + ny * ny + nz * nz)
    return amb + k * (nx * LV[0] + ny * LV[1] + nz * LV[2]) / L


def cyl(cx, rx, amb=.22, k=.62, ny=0.0, flat=.9):
    nx = np.clip((X - cx) / rx, -1, 1); nz = np.sqrt(np.clip(1 - nx * nx * flat, .02, 1))
    L = np.sqrt(nx * nx + ny * ny + nz * nz)
    return amb + k * (nx * LV[0] + ny * LV[1] + nz * LV[2]) / L


# ---------------------------------------------------------------- palette, canvas
def rgb2lab(c):
    v = np.array(c, float) / 255
    v = np.where(v > .04045, ((v + .055) / 1.055) ** 2.4, v / 12.92)
    xyz = np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]]) @ v
    xyz = xyz / np.array([.95047, 1.0, 1.08883])
    f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def grade(c, kind, var):
    """one palette colour under a variant's light"""
    if var == 'day' or c is None: return c
    r, g, b = [v / 255 for v in c]
    L = .299 * r + .587 * g + .114 * b
    if var == 'night':
        t = float(np.clip((L - .12) / (.62 - .12), 0, 1)); t = t * t * (3 - 2 * t)
        SH, LT = np.array([.5, .52, .76]), np.array([.98, .86, .7])
        if kind in ('face', 'glint'): SH, LT = np.array([.62, .62, .8]), np.array([1.0, .9, .78])
        k = SH * (1 - t) + LT * t
        o = np.array([r, g, b]) * k * (.92 if kind != 'glint' else 1.0) * (.8 if kind == 'hair' else 1.0)
    else:   # wet: a cool overcast, hair and cloth soaked a step darker and a little richer
        k = np.array([.84, .88, .98])
        if kind == 'skin': k = np.array([.93, .92, .95])
        if kind == 'cloth': k = k * .82
        if kind == 'hair': k = np.array([.8, .7, .52])            # soaked: darker and warmer, toward honey, never grey
        o = np.array([r, g, b]) * k
        if kind in ('hair', 'cloth', 'metal') and L > .55: o = o + .08
    return tuple(int(round(v)) for v in np.clip(o, 0, 1) * 255)


class Pal:
    """materials: a six-step ramp each (or a fixed colour), a kind (skin, hair, cloth, metal, glass, face, line), a priority for the
    reduction and the highest step it may use"""
    def __init__(s):
        s.names = ['bg']; s.ramps = [None]; s.kind = [None]; s.prio = [1.0]; s.cap = [5]

    def add(s, name, rmp, kind, prio=1.0, cap=None):
        if isinstance(rmp, (tuple, str)) and not isinstance(rmp, list):
            c = hexc(rmp) if isinstance(rmp, str) else rmp; rmp = [c] * 6
        if cap is None: cap = LITE if kind in ('skin', 'cloth') else HIGH
        if name in s.names:
            i = s.names.index(name); s.ramps[i] = rmp; s.kind[i] = kind; s.prio[i] = prio; s.cap[i] = cap; return i
        s.names.append(name); s.ramps.append(rmp); s.kind.append(kind); s.prio.append(prio); s.cap.append(cap)
        return len(s.names) - 1

    def id(s, name): return s.names.index(name)


class Canvas:
    def __init__(s, pal):
        s.pal = pal
        s.mat = np.zeros((H4, W4), np.int16); s.lit = np.zeros((H4, W4), np.float32)

    def put(s, mask, name, lit):
        i = s.pal.id(name); s.mat[mask] = i
        s.lit[mask] = lit[mask] if isinstance(lit, np.ndarray) else lit

    def add(s, mask, name, d):
        names = name if isinstance(name, (list, tuple)) else [name]
        m = mask & np.isin(s.mat, [s.pal.id(n) for n in names])
        s.lit[m] += d[m] if isinstance(d, np.ndarray) else d

    def where(s, *names): return np.isin(s.mat, [s.pal.id(n) for n in names])


def reduce(cv):
    """4x -> 1x: each pixel takes the material covering most of it (times its priority), and that material's mean light"""
    best = np.zeros((CH, CW)); bid = np.zeros((CH, CW), np.int16); blit = np.zeros((CH, CW), np.float32)
    for i in np.unique(cv.mat):
        m = cv.mat == i
        cnt = m.reshape(CH, S, CW, S).sum((1, 3)).astype(float)
        sc = cnt * (cv.pal.prio[i] if i else .95)
        up = sc > best
        l = (cv.lit * m).reshape(CH, S, CW, S).sum((1, 3)) / np.maximum(cnt, 1)
        best[up] = sc[up]; bid[up] = i; blit[up] = l[up]
    stp = (np.digitize(blit, STEP_THR) + 1).astype(np.int16)
    for i in np.unique(bid):
        m = bid == i; stp[m] = np.minimum(stp[m], cv.pal.cap[i])
    stp[bid == 0] = 0
    return bid, stp, blit


N8 = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
N4 = [(0, -1), (-1, 0), (1, 0), (0, 1)]


def nb(a, dx, dy, fill=0):
    """a shifted so that out[y, x] = a[y + dy, x + dx]"""
    H, W = a.shape
    o = np.full_like(a, fill)
    y0, y1 = max(0, -dy), H - max(0, dy)
    x0, x1 = max(0, -dx), W - max(0, dx)
    o[y0:y1, x0:x1] = a[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
    return o


def clean(bid, stp, pal, keep=None, rounds=3):
    """melt islands of one (material, step) smaller than 5 px on skin or 3 px elsewhere into the same material's most common
    neighbouring step (or the most common neighbour), then any pixel with no 8-neighbour of its own colour"""
    keep = np.zeros_like(bid, bool) if keep is None else keep
    code = bid.astype(np.int32) * 8 + stp
    for _ in range(rounds):
        changed = 0
        for c in np.unique(code):
            if c < 8: continue
            i = c // 8
            mn = 5 if pal.kind[i] == 'skin' else 3
            if pal.kind[i] in ('face', 'line', 'glint'): continue
            lab, n = ndimage.label(code == c, structure=np.ones((3, 3)))
            if n == 0: continue
            sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
            for k in np.nonzero(sizes < mn)[0]:
                isl = lab == k + 1
                if (isl & keep).any(): continue
                ring = ndimage.binary_dilation(isl, np.ones((3, 3))) & ~isl
                cand = code[ring]
                same = cand[(cand // 8 == i) & (cand != c)]
                pick = same if len(same) else cand[cand >= 8]
                if not len(pick): continue
                v, cnts = np.unique(pick, return_counts=True)
                code[isl] = v[np.argmax(cnts)]; changed += 1
        if not changed: break
    # lone pixels
    for _ in range(2):
        alone = np.ones_like(code, bool)
        for dx, dy in N8:
            alone &= nb(code, dx, dy, -1) != code
        alone &= (code >= 8) & ~keep
        ys, xs = np.nonzero(alone)
        for y, x in zip(ys, xs):
            i = code[y, x] // 8
            if pal.kind[i] in ('face', 'line', 'glint'): continue
            nbv = [code[y + dy, x + dx] for dx, dy in N8 if 0 <= y + dy < CH and 0 <= x + dx < CW and code[y + dy, x + dx] >= 8]
            same = [v for v in nbv if v // 8 == i]
            pick = same or nbv
            if pick:
                v, cnts = np.unique(pick, return_counts=True); code[y, x] = v[np.argmax(cnts)]
    return (code // 8).astype(np.int16), (code % 8).astype(np.int16)


# ---------------------------------------------------------------- the painter
class Painter:
    """one portrait: C (the character's settings), ex (expression)"""

    def __init__(s, C, ex):
        s.C, s.ex = C, ex
        s.cx = C.get('cx', 80.0)
        s.pal = Pal(); s.mk_palette()
        s.cv = Canvas(s.pal)
        s.px = []            # 1x placements after the reduction: (y, x, material, step)

    # ---- palette
    def mk_palette(s):
        C, P = s.C, s.pal
        sk = C['skin']
        P.add('skin', C.get('skin_ramp') or ramp6(sk, **C.get('skin_rk', {})), 'skin', 1.0)
        P.add('body', P.ramps[P.id('skin')], 'skin', 1.0)
        P.add('arm', P.ramps[P.id('skin')], 'skin', 1.0)
        P.add('blush', [None] * 6, 'skin', 1.0)
        sr = P.ramps[P.id('skin')]
        bl = mix(sr[BASE], (214, 92, 96), .26 * C.get('blush_k', 1.0))
        P.ramps[P.id('blush')] = [sr[OUT], mix(sr[DEEP], bl, .3), mix(sr[SHAD], bl, .55), bl, mix(sr[LITE], bl, .6), mix(sr[LITE], bl, .6)]
        hr = C.get('hair_ramp') or ramp6(C['hair'], **C.get('hair_rk', {}))
        P.add('hair', hr, 'hair', 1.0)
        P.add('hairb', [hr[OUT], hr[OUT], hr[DEEP], hr[SHAD], hr[BASE], hr[LITE]], 'hair', 1.0)
        if C.get('tip'):
            P.add('tip', ramp6(C['tip'], **C.get('tip_rk', {})), 'hair', 1.0)
            tr = P.ramps[P.id('tip')]; P.add('tipb', [tr[OUT], tr[OUT], tr[DEEP], tr[SHAD], tr[BASE], tr[LITE]], 'hair', 1.0)
        for k in ('top', 'top2', 'top3', 'acc', 'acc2', 'leather', 'pants', 'belt'):
            if C.get(k):
                P.add(k, C.get(k + '_ramp') or ramp6(C[k], **C.get(k + '_rk', {})), 'cloth', 1.0)
        if C.get('top'): P.add('sleeve', P.ramps[P.id('top')], 'cloth', 1.0)
        if C.get('beard'):
            P.add('beard', C.get('beard_ramp') or hr, 'hair', 1.0)
        brw = ramp6(C['brow']) if C.get('brow') else [mix(hr[OUT], (20, 12, 14), .3), mix(hr[DEEP], (20, 12, 14), .25), hr[DEEP], hr[SHAD], hr[SHAD], hr[SHAD]]
        P.add('brow', [brw[OUT], brw[OUT], brw[DEEP], brw[SHAD], brw[BASE], brw[BASE]], 'line', 1.6)
        # face colours (fixed, STANDARD 3)
        P.add('lash', C.get('lash', (38, 20, 26)), 'face', 3.0)
        P.add('sclera', C.get('sclera', (246, 238, 232)), 'face', 1.0)
        P.add('sclera2', C.get('sclera2', (206, 196, 204)), 'face', 1.0)
        er = C['eye']
        P.add('iris1', mix(hexc(er), (20, 18, 40), .45), 'face', 1.0)
        P.add('iris2', hexc(er), 'face', 1.0)
        P.add('iris3', mix(hexc(er), (236, 240, 200), .38), 'face', 1.0)
        P.add('pupil', P.ramps[P.id('lash')][0], 'face', 1.0)
        P.add('glint', (255, 255, 250), 'glint', 1.0)
        P.add('lidline', mix(sr[OUT], sr[DEEP], .45), 'face', 1.0)
        P.add('crease', sr[SHAD], 'face', 1.0)
        lp = C.get('lip')
        lip = hexc(lp) if lp else mix(sr[SHAD], (170, 70, 76), .38)
        P.add('lip1', mix(lip, (40, 10, 24), .38), 'face', 1.0)
        P.add('lip2', lip, 'face', 1.0)
        P.add('lip3', mix(lip, (255, 214, 200), .32), 'face', 1.0)
        P.add('mouth', P.ramps[P.id('lash')][0], 'face', 1.0)
        P.add('teeth', (240, 232, 222), 'face', 1.0)
        P.add('teeth2', P.ramps[P.id('sclera2')][0], 'face', 1.0)
        P.add('tongue', (176, 74, 82), 'face', 1.0)
        if C.get('frame'):
            fr = hexc(C['frame'])
            fo = mix(fr, (12, 8, 12), .5)
            P.add('frame', [fo, fo, fr, mix(fr, (90, 80, 96), .22), mix(fr, (150, 140, 160), .4), mix(fr, (150, 140, 160), .4)], 'line', 2.0)
        if C.get('metal'):
            mr = ramp6(C['metal'], sh=(.7, .7, .8), dp=(.45, .45, .56), lt=.5, hi=.85, warm=(255, 252, 240))
            P.add('metal', [mr[OUT], mr[DEEP], mr[SHAD], mr[BASE], mr[HIGH], P.ramps[P.id('glint')][0]], 'metal', 2.0)
        P.add('cord', P.ramps[P.id('frame')][0] if 'frame' in P.names else (26, 20, 26), 'line', 2.0)

    # ---- shared helpers
    def tone(s, name, step):
        return s.pal.ramps[s.pal.id(name)][step]

    def place(s, y, x, name, step=BASE):
        if 0 <= y < CH and 0 <= x < CW: s.px.append((int(y), int(x), name, step))

    def head_hw(s, y):
        """the face's half width at row y (final px)"""
        C = s.C
        cr, ch, fw = C['crown'], C['chin'], C['face_w']
        ty = C.get('skull_y', cr + (ch - cr) * .42)          # where the round skull meets the jaw
        tw = C.get('temple_w', fw - 1.0)
        y = np.asarray(y, float)
        out = np.zeros_like(y)
        top = y <= ty
        ry = ty - cr
        out[top] = tw * np.sqrt(np.clip(1 - ((ty - y[top]) / ry) ** 2, 0, 1))
        # below: out to the cheek's widest, then the jaw tapering to the chin
        cy = C.get('cheek_y', ty + (ch - ty) * .25)
        t1 = (y - ty) / max(1e-3, cy - ty)
        a = (~top) & (y <= cy)
        out[a] = tw + (fw - tw) * np.sin(np.clip(t1[a], 0, 1) * math.pi / 2)
        b = y > cy
        t = np.clip((y[b] - cy) / (ch - cy), 0, 1)
        jp, jq = C.get('jaw_p', 2.2), C.get('jaw_q', 1.6)       # a superellipse from the cheek to the chin: p high = the jaw holds its width
        w = fw * np.clip(1 - t ** jp, 0, 1) ** (1 / jq)
        cw = C.get('chin_w', 0.0)                              # a flatter, wider chin
        if cw: w = np.maximum(w, cw * np.clip(1 - t ** 10, 0, 1) ** .5)
        out[b] = w
        return out

    def face_poly(s, grow_=0.0):
        C = s.C; cr, ch = C['crown'], C['chin']
        ys = np.linspace(cr, ch, 160)
        hw = s.head_hw(ys) + grow_; tn = C.get('turn', 0.0)
        low = np.clip((ys - C.get('skull_y', cr + 26)) / max(1, ch - C.get('skull_y', cr + 26)), 0, 1)   # the turn shows below the skull
        hl = hw * (1 - .035 * tn * low); hr = hw * (1 + .008 * tn * low)
        sh = -tn * .55 * low                                                                              # the chin swings toward the turn
        return [(s.cx - w + d, y) for w, y, d in zip(hl, ys, sh)] + [(s.cx + w + d, y) for w, y, d in zip(hr[::-1], ys[::-1], sh[::-1])]

    # ---- the body: neck, shoulders, arms (skin), drawn first; clothes go over
    def body(s):
        C, cv = s.C, s.cv
        cx = s.cx
        nw = C['neck_w']; ny0 = C['chin'] - C.get('neck_up', 12); ny1 = C['shoulder_y'] + 4
        sh_y, sh_w = C['shoulder_y'], C['shoulder_w']
        tr = C.get('trap', 9.0)
        yb = (CH - FR['oy']) / FR['k'] + 3
        wy, ww, hy, hw_ = C['waist_y'], C['waist_w'], C['hip_y'], C['hip_w']
        side = [(cx - nw, ny0), (cx - nw - 1, sh_y - tr * .45), (cx - nw - tr * 1.6, sh_y - tr * .05), (cx - sh_w + 10, sh_y + 1.5),
                (cx - sh_w + 2, sh_y + 7), (cx - sh_w, sh_y + 15), (cx - sh_w + 7, sh_y + 30), (cx - ww - 2, (sh_y + 30 + wy) / 2), (cx - ww, wy),
                (cx - (ww + hw_) / 2 - 1, (wy + hy) / 2), (cx - hw_, hy), (cx - hw_ + .5, yb)]
        pts = side + [(2 * cx - x, y) for x, y in side[::-1]]
        s.body_m = poly(pts)
        lit = vol(cx - 4, (sh_y + hy) / 2, sh_w * 1.1, (hy - sh_y) * .75, flat=.85, amb=.24, k=.6)
        # the shoulders' rounds
        for sg in (-1, 1):
            lit = np.where(ell(cx + sg * (sh_w - 9), sh_y + 10, 13, 13), vol(cx + sg * (sh_w - 10), sh_y + 9, 14, 15, amb=.14, k=.72), lit)
        cv.put(s.body_m, 'body', lit)
        # the neck: a cylinder in the head's shadow, lit on its left
        neck = poly([(cx - nw, ny0 - 6), (cx - nw - .5, ny1), (cx + nw + .5, ny1), (cx + nw, ny0 - 6)])
        nl = cyl(cx - 2, nw * 1.2, amb=.16, k=.56)
        cv.put(neck, 'body', nl)
        s.neck_m = neck
        s.arm_m = np.zeros((H4, W4), bool)
        # the collarbones: a soft lit ridge with a shadow under it
        for sg in (-1, 1):
            p = bez([(cx + sg * 3, ny1 + 1), (cx + sg * 12, ny1 + 2.5), (cx + sg * 22, ny1 + 1.5)], 30)
            m, u, v = ribbon(p, [1.2, 2.0, 1.4])
            cv.add(m & s.body_m & ~s.neck_m, 'body', .1)
            m2, _, _ = ribbon(p + np.array([0, 1.8]), [.8, 1.6, 1.0])
            cv.add(m2 & s.body_m & ~s.neck_m, 'body', -.12)
        # the pit of the neck
        cv.add(ell(cx + .5, ny1 + 2.5, 2.4, 1.6) & s.body_m, 'body', -.14)

    def bust(s):
        """an adult woman's bust (STANDARD 2): two soft volumes, the upper slope gentle from under the collarbone, the fullness low, an
        under-shadow; drawn in skin, so a neckline shows the cleavage; the top lies over it"""
        C, cv = s.C, s.cv
        cx = s.cx; by = C['bust_y']; br = C['bust_r']; bx = C['bust_dx']; bry = C.get('bust_ry', br * 1.15)
        s.bust_m = np.zeros((H4, W4), bool); s.bust_lit = np.zeros((H4, W4), np.float32)
        for sg in (-1, 1):
            m = ell(cx + sg * bx, by, br, bry) & (Y > by - bry * .2 - (by - bry * .2 - (by - bry)) * np.clip(1 - np.abs(X - cx - sg * bx) / br, 0, 1) ** .6 - 0)
            l = vol(cx + sg * bx - 1, by - 6, br * 1.35, bry * 1.1, flat=.9, amb=.28, k=.5)
            s.bust_m |= m; s.bust_lit = np.where(m, l, s.bust_lit)
        cv.put(s.bust_m & s.body_m, 'body', s.bust_lit)
        # the under-shadow on the ribs (STANDARD 5: bust onto ribs 0, 1)
        under = shift(s.bust_m, 0, 1.5) & ~s.bust_m & s.body_m
        cv.add(under, 'body', -.3)

    # ---- arms: a limb is a tube from the shoulder through the elbow to the wrist; a hand at its end
    def limb(s, P, w, amb=.16, k=.7):
        if len(P) == 3:
            S_, E_, W_ = P; P = [S_, ((S_[0] + E_[0]) / 2, (S_[1] + E_[1]) / 2), E_, ((E_[0] + W_[0]) / 2, (E_[1] + W_[1]) / 2), W_]
        m, lit, u, v = s.hair_lock(P, w, amb=amb, k=k, hair=False)
        return m, lit, u, v

    def hand(s, W_, d, L, Wd, fingers=3, thumb=-1, mat='arm'):
        """a hand from the wrist W_ along d: a rounded palm and fingers, the fingers parted by short lines in the deep step, a thumb"""
        d = np.array(d, float); d /= np.linalg.norm(d); n = np.array([-d[1], d[0]])
        c = np.array(W_) + d * L * .5
        ang = math.atan2(d[1], d[0])
        m = ell(c[0], c[1], L * .55, Wd * .5, rot=ang)
        lit = vol(c[0] - 1, c[1] - 1, L * .6, Wd * .6, amb=.2, k=.66)
        th = ell(*(np.array(W_) + d * L * .3 + n * thumb * Wd * .45), L * .28, Wd * .2, rot=ang + .5 * thumb)
        s.cv.put(m | th, mat, np.where(th & ~m, lit + .05, lit))
        for j in range(fingers):
            t = (j + 1) / (fingers + 1) - .5
            p0 = c + d * L * .08 + n * t * Wd; p1 = c + d * L * .5 + n * t * Wd * .9
            f, _, _ = ribbon(np.linspace(p0, p1, 8), [.5, .7, .4])
            s.cv.add(f & m, mat, -.32)
        return m | th

    def arms(s):
        """the pose (fixed across faces): 'hip', a hand on the hip and the other arm down; 'cross', the arms folded"""
        C, cv = s.C, s.cv; cx, sy, sw = s.cx, C['shoulder_y'], C['shoulder_w']
        pose = C.get('pose', 'hip'); ua, fa, hl, hwd = C.get('arm_w', (15, 12, 9)), C.get('fore_w', 9), C.get('hand_l', 11), C.get('hand_w', 9)
        sleeve = C.get('sleeve')               # (material, how far down the upper arm), or None for bare arms
        if sleeve: sleeve = ('sleeve',) + tuple(sleeve[1:])     # its own material, so it is outlined where it lies over the shirt
        s.arm_m = np.zeros((H4, W4), bool)
        def put_limb(S_, E_, W_, w):
            m, lit, u, v = s.limb([S_, E_, W_], w)
            if sleeve:
                sm = m & (v < sleeve[1])
                cv.put(m & ~sm, 'arm', lit); cv.put(sm, sleeve[0], lit)
                cuff = m & (v >= sleeve[1] - .04) & (v < sleeve[1] + (.05 if sleeve[2] else .0)) if len(sleeve) > 2 else None
                if cuff is not None: cv.put(cuff, sleeve[0], lit + .12)
            else:
                cv.put(m, 'arm', lit)
            s.arm_m |= m
            return m
        if pose == 'hip':
            S_ = (cx - sw + 8, sy + 8); E_ = (cx - sw - 9, sy + 62); W_ = (cx - sw + 15, sy + 95)
            put_limb(S_, E_, W_, [ua[0], ua[1], ua[1], fa, fa * .9])
            s.arm_m |= s.hand(W_, (1, .55), hl, hwd, thumb=1)
            S2 = (cx + sw - 8, sy + 8); E2 = (cx + sw + 2, sy + 64); W2 = (cx + sw - 1, sy + 112)
            put_limb(S2, E2, W2, [ua[0], ua[1], ua[1], fa, fa * .9])
            s.arm_m |= s.hand(W2, (-.1, 1), hl, hwd, thumb=-1)
        else:   # folded: the upper arms down the sides, the far forearm under, the near one over; each hand on the other's upper arm
            SL, SR = (cx - sw + 8, sy + 8), (cx + sw - 8, sy + 8)
            EL, ER = (cx - sw * .64, sy + 58), (cx + sw * .64, sy + 56)
            for S_, E_ in ((SL, EL), (SR, ER)):
                m, lit, u, v = s.limb([S_, ((S_[0] + E_[0]) / 2, (S_[1] + E_[1]) / 2), E_, (E_[0], E_[1] + .5)], [ua[0], ua[1], ua[1], ua[1], ua[1]])
                if sleeve: cv.put(m & (v < sleeve[1]), sleeve[0], lit); cv.put(m & (v >= sleeve[1]), 'arm', lit)
                else: cv.put(m, 'arm', lit)
                if sleeve and len(sleeve) > 2: cv.put(m & (v >= sleeve[1] - .1), sleeve[0], lit + .14)
                s.arm_m |= m
            WB = (cx - sw * .44, sy + 44)
            m, lit, u, v = s.limb([ER, (ER[0] * .6 + WB[0] * .4, ER[1] - 4), (ER[0] * .25 + WB[0] * .75, WB[1] + 3), (WB[0] + 3, WB[1] + 1)], [fa * 1.1] * 4 + [fa])
            cv.put(m, 'arm', lit - .1); s.arm_m |= m
            s.hand(WB, (-1, -.3), hl, hwd, thumb=1)
            WA = (cx + sw * .44, sy + 38)
            m, lit, u, v = s.limb([EL, (EL[0] * .6 + WA[0] * .4, EL[1] - 7), (EL[0] * .25 + WA[0] * .75, WA[1] + 4), (WA[0] - 3, WA[1] + 1)], [fa * 1.15] * 4 + [fa])
            cv.put(m, 'arm', lit); s.arm_m |= m
            s.hand(WA, (1, -.25), hl * .8, hwd, thumb=-1, fingers=3)

    # ---- hair
    def hair_lock(s, ctrl, w, mat='hair', amb=.2, k=.6, mass=None, shine=None, wave=None, front=True, tone=0.0, hair=True):
        pts = bez(ctrl, 80)
        if wave:
            amp, freq, ph, start = wave
            v = np.linspace(0, 1, len(pts)); a = amp * sstep(start, 1.0, v)
            d = np.gradient(pts, axis=0); d /= np.maximum(1e-6, np.linalg.norm(d, axis=1))[:, None]
            nn = np.stack([-d[:, 1], d[:, 0]], 1)
            pts = pts + nn * (a * np.sin(v * freq * 2 * math.pi + ph))[:, None]
        m, u, v = ribbon(pts, w)
        # a tube across the lock: its normal turns with u around the lock's own direction
        d = np.gradient(pts, axis=0); d /= np.maximum(1e-6, np.linalg.norm(d, axis=1))[:, None]
        idx = np.clip((v * (len(pts) - 1)).astype(int), 0, len(pts) - 1)
        nxl = -d[idx, 1]; nyl = d[idx, 0]
        nz = np.sqrt(np.clip(1 - u * u, 0, 1))
        ndl = (u * nxl * LV[0] + u * nyl * LV[1] + nz * LV[2] * 1.0)
        lit = amb + k * ndl + tone
        if mass is not None: lit = .62 * lit + .38 * mass + tone * .5
        if hair: lit = lit - .26 * sstep(.55, .95, u)          # each clump's shaded edge parts it from the next
        if wave:   # a wave's crest turns to the light, its trough away
            amp, freq, ph, start = wave
            lit = lit + .16 * sstep(start - .2, start + .1, v) * np.cos(v * freq * 2 * math.pi + ph + .6)
        if hair: lit = lit - .1 * sstep(.88, 1.0, v)           # the tips thin and darken
        return m, lit, u, v

    # ---- the final assembly
    def finish(s):
        bid, stp, blit = reduce(s.cv)
        s.bid, s.stp, s.blit = bid, stp, blit
        bid, stp = clean(bid, stp, s.pal)
        s.bid, s.stp = bid, stp
        s.outline()
        s.contours()
        s.post()
        keep = np.zeros_like(s.bid, bool)
        for y, x, name, step in s.px:
            s.bid[y, x] = s.pal.id(name); s.stp[y, x] = step; keep[y, x] = True
        s.keep = keep
        s.skin_islands(keep)
        s.merge_near()

    def merge_near(s, de=6.0):
        """colours under de apart in Lab become one (the most used): fewer colours, none a near-duplicate (STANDARD 3)"""
        P = s.pal
        used = {}
        for i in np.unique(s.bid):
            if i == 0: continue
            for st in np.unique(s.stp[s.bid == i]):
                c = P.ramps[i][st]
                if c is None: continue
                used[tuple(c)] = used.get(tuple(c), 0) + int(((s.bid == i) & (s.stp == st)).sum())
        cols = sorted(used, key=lambda c: -used[c])
        lab = {c: rgb2lab(c) for c in cols}
        canon = {}
        keepc = []
        for c in cols:
            for k in keepc:
                if np.linalg.norm(lab[c] - lab[k]) < de: canon[c] = k; break
            else: keepc.append(c); canon[c] = c
        for i in range(1, len(P.names)):
            R = P.ramps[i]
            if R is None: continue
            P.ramps[i] = [canon.get(tuple(c), tuple(c)) if c is not None else None for c in R]

    def skin_islands(s, keep):
        P = s.pal
        for _ in range(2):
            code = s.bid.astype(np.int32) * 8 + s.stp
            for i in (P.id('skin'), P.id('body'), P.id('blush')):
                for st in np.unique(s.stp[s.bid == i]):
                    lab, n = ndimage.label((code == i * 8 + st) & ~keep, structure=np.ones((3, 3)))
                    if not n: continue
                    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
                    for k in np.nonzero(sizes < 5)[0]:
                        isl = lab == k + 1
                        ring = ndimage.binary_dilation(isl, np.ones((3, 3))) & ~isl
                        cand = code[ring]; cand = cand[(cand // 8 == i) & (cand != i * 8 + st)]
                        if not len(cand):
                            cand = code[ring]; cand = cand[np.isin(cand // 8, [P.id('skin'), P.id('body'), P.id('blush')]) & (cand != i * 8 + st)]
                        if not len(cand):   # a sliver shut in by the face's own features: it takes theirs
                            cand = code[ring]; cand = cand[cand >= 8]
                        if not len(cand): continue
                        v, c = np.unique(cand, return_counts=True); w = v[np.argmax(c)]
                        s.bid[isl] = w // 8; s.stp[isl] = w % 8; code[isl] = w

    def outline(s):
        """the silhouette: the darkest step of the material it touches; on hair and cloth an edge open only to the top or the left
        (lit) takes the deep step instead; skin always the outline. The frame's own edges (the bottom, the sides where the figure runs
        off) get none."""
        P, bid, stp = s.pal, s.bid, s.stp
        fig = bid > 0
        open_ = {}
        for dx, dy in N4:
            o = nb(fig.astype(np.int8), dx, dy, 1) == 0
            open_[(dx, dy)] = o & fig
        H, W = bid.shape
        for (dx, dy), o in open_.items():
            if dy == 1: o[H - 1, :] = False
            if dx == -1: o[:, 0] = False
            if dx == 1: o[:, W - 1] = False
            if dy == -1: o[0, :] = False
        edge = np.zeros_like(fig)
        for o in open_.values(): edge |= o
        lit_only = (open_[(0, -1)] | open_[(-1, 0)]) & ~open_[(1, 0)] & ~open_[(0, 1)]
        for i in np.unique(bid[edge]):
            m = edge & (bid == i)
            if P.kind[i] in ('hair', 'cloth'):
                stp[m & lit_only] = DEEP; stp[m & ~lit_only] = OUT
            elif P.kind[i] in ('face', 'glint', 'line'):
                pass
            else:
                stp[m] = OUT

    def contours(s):
        """inner lines only where one part overlaps another: the front part's edge pixel takes its outline (a hard overlap, another
        material) or its deep step (a softer one)"""
        P = s.pal
        for front, back, step, dirs in s.C.get('contours', []) + s.contour_rules():
            if front not in P.names or back not in P.names: continue
            fi, bis = P.id(front), [P.id(b) for b in (back if isinstance(back, (list, tuple)) else [back])]
            fm = s.bid == fi
            near = np.zeros_like(fm)
            for dx, dy in dirs:
                near |= np.isin(nb(s.bid, dx, dy, 0), bis)
            s.stp[fm & near] = step

    def post(s):
        pass

    def contour_rules(s):
        return [('skin', ['body'], OUT, [(0, 1), (1, 1), (-1, 1)]),
                ('body', ['hairb', 'tipb'], OUT, [(1, 0), (-1, 0)]),
                ('hair', ['skin', 'blush', 'body', 'hairb'], OUT, [(0, 1), (1, 0), (-1, 0)]),
                ('tip', ['skin', 'blush', 'body', 'hairb', 'top'], OUT, [(0, 1), (1, 0), (-1, 0)]),
                ('beard', ['skin', 'blush'], OUT, [(0, 1), (1, 0), (-1, 0), (0, -1)]),
                ('top', ['skin', 'blush', 'body'], OUT, N4), ('top2', ['skin', 'blush', 'body', 'top'], OUT, N4),                 ('acc', ['skin', 'body', 'top', 'top2', 'blush'], OUT, N4), ('leather', ['top', 'top2', 'skin', 'body', 'acc', 'pants'], OUT, N4),
                ('arm', ['top', 'top2', 'pants', 'leather', 'belt', 'body', 'acc', 'sleeve'], OUT, N4),
                ('sleeve', ['top', 'top2', 'pants', 'leather', 'belt', 'body', 'acc'], OUT, N4), ('pants', ['top', 'top2', 'body'], OUT, [(0, -1)]),
                ('belt', ['top', 'top2', 'pants', 'body'], OUT, N4)]

    # ---- the head: ears, the face as one flat volume (mostly base, STANDARD 5), the nose and mouth area shaded at 4x
    def head(s):
        C, cv = s.C, s.cv; cx = s.cx
        ey, ny, my = C['eye_y'], C['nose_y'], C['mouth_y']
        s.ear_m = np.zeros((H4, W4), bool)
        for sg in (-1, 1):
            if sg in C.get('ear_hide', ()): continue
            ew = s.head_hw(np.array([ey + 5.0]))[0]
            ex = cx + sg * (ew - .5)
            ek = C.get('ear_k', 1.0)
            e = ell(ex + sg * 2.0 * ek, ey + 5.5, 3.4 * ek, 7.0, rot=sg * .18)
            cv.put(e, 'skin', vol(ex + sg * 1.5, ey + 4, 4.5 * ek, 8, amb=.24 - .06 * sg, k=.58))
            cv.add(ell(ex + sg * 2.4 * ek, ey + 6.2, 1.3 * ek, 3.6, rot=sg * .18), 'skin', -.3)
            s.ear_m |= e
        fm = poly(s.face_poly())
        cr, ch = C['crown'], C['chin']
        lit = vol(cx - 1, (cr + ch) / 2 + 4, C['face_w'] + 6, (ch - cr) / 2 + 10, flat=.5, amb=.36, k=.42)
        hwr = np.interp(Y, np.linspace(cr, ch, 200), s.head_hw(np.linspace(cr, ch, 200)))
        lit -= .22 * sstep(hwr - 5.5, hwr - 1.0, X - cx) * sstep(cr + 14, cr + 24, Y)      # the shadow crescent at the right edge
        lit += .07 * G(cx - 9, cr + 13, 9, 6)                                      # forehead
        lit += .07 * G(cx - 13, ey + 9, 6, 4)                                      # the lit cheek
        lit += .16 * (ell(cx - 14, ey + 7.5, 5.0, 2.6) & (Y > ey + 5))              # its plane, a step up
        lit -= .1 * G(cx + 16, ey + 13, 3.5, 5)                                    # under the far cheekbone
        lit -= .05 * G(cx - C['eye_dx'], ey - 1, 7, 2.6) + .07 * G(cx + C['eye_dx'], ey - 1, 7, 2.6)   # under the brow ridge
        nk = C.get('nose_k', 1.0)
        lit += .07 * np.exp(-((X - (cx - 1.0)) / .9) ** 2) * sstep(ey + 2, ey + 5, Y) * sstep(ny - 1, ny - 4, Y)   # the bridge
        lit -= .2 * G(cx + 2.4 * nk, ny - 2.5, 1.3 * nk, 3.6)                       # the nose's shaded side
        lit -= .26 * G(cx + .6, ny + 1.3, 3.0 * nk, 1.0)                           # under the nose
        lit += .1 * G(cx - .8, ny - 1.0, 1.4 * nk, 1.1)                            # the tip
        lit -= .14 * G(cx + .5, my + C.get('lip_lo', 3.0) + 2.0, 4.5, 1.3)          # under the lower lip
        lit += .06 * G(cx - 1.5, ch - 5, 4, 2)                                     # the chin
        lit -= .12 * sstep(ch - 5, ch, Y) * sstep(cx - 6, cx + 8, X)              # under the jaw, shaded side
        if C.get('male'):
            lit -= .07 * G(cx + 15, ey + 12, 4, 6)                                 # the cheekbone's shadow, shaded side (STANDARD 2)
        cv.put(fm, 'skin', lit)
        s.face_m, s.face_lit = fm, lit
        # the head throws its shadow on the neck (STANDARD 5: head onto neck 1,2)
        jaw_sh = shift(fm, 1.2, 2.8) & ~fm & s.neck_m
        cv.add(jaw_sh, 'body', -.3)
        # blush
        bk = C.get('blush', .5) + {'happy': .3, 'scared': -.5}.get(s.ex, 0)
        if bk > .15:
            for sg in ((-1,) if C.get('male') else (-1, 1)):
                bm = ell(cx + sg * C.get('blush_dx', 14.0), ey + C.get('blush_dy', 10.0), 5.0 * min(1.25, bk + .45), 2.4 * min(1.25, bk + .45)) & fm
                cv.put(bm, 'blush', lit)

    # ---- the eyes, placed at 1x (STANDARD 3: fixed face colours)
    def eye(s, sg, E):
        C = s.C
        tn = C.get('turn', 0.0); fcx = s.cx - tn
        cx = tx(fcx + sg * C['eye_dx'] * (1 + .05 * tn * sg / 3) + E.get('dx', 0) * sg); cy = ty(C['eye_y'] + E.get('dy', 0))
        a, up, lo = E['a'], E['up'], E['lo']
        if tn and sg < 0: a = a * (1 - .05 * tn)
        tilt, inner = E.get('tilt', 0.0), E.get('inner', 0.0)
        pu, pl = E.get('pu', .62), E.get('pl', .9)
        smile = E.get('smile', 0.0)
        top, bot = {}, {}
        for x in range(int(math.floor(cx - a - 1)), int(math.ceil(cx + a + 1))):
            u = ((x + .5) - cx) / a * sg
            if abs(u) > 1: continue
            w = 1 - u * u
            yu = cy - up * w ** pu - tilt * (u + 1) / 2 + inner * max(0.0, -u)
            yl = cy + lo * w ** pl - tilt * .45 * (u + 1) / 2 - smile * w
            t, b = int(round(yu)), int(round(yl))
            top[x] = t; bot[x] = b
        sc = set()
        for x in top:
            for y in range(top[x], bot[x]): sc.add((y, x))
        # the iris: three steps, darkest under the lid; the pupil; the glint upper right (STANDARD 5)
        gx, gy = E.get('gaze', (0, 0))
        icx, icy = cx + gx * sg if E.get('gaze_mirror') else cx + gx, cy + gy + .3
        r = E['iris']
        irs = set()
        for (y, x) in sc:
            d = math.hypot(x + .5 - icx, (y + .5 - icy) * 1.05)
            if d <= r: irs.add((y, x))
        for (y, x) in sc:
            if (y, x) in irs: continue
            nm = 'sclera2' if (y == top.get(x)) or (x == min(top) or x == max(top)) else 'sclera'
            s.place(y, x, nm)
        for (y, x) in irs:
            ry = (y + .5 - icy) / r
            nm = 'iris1' if ry < -.28 or y == top.get(x) else ('iris3' if ry > .38 else 'iris2')
            s.place(y, x, nm)
        pr = E.get('pupil', r * .42)
        for (y, x) in irs:
            if math.hypot(x + .5 - icx, (y + .5 - icy) * 1.05) <= pr: s.place(y, x, 'pupil')
        if E.get('glint', True) and irs:
            gx0 = int(math.floor(icx + r * .2)); gy0 = int(math.floor(icy - r * .62))
            for yy, xx in ((gy0, gx0), (gy0, gx0 + 1), (gy0 + 1, gx0), (gy0 + 1, gx0 + 1)):
                if (yy, xx) in sc: s.place(yy, xx, 'glint')
            if r >= 3.2:
                lx, ly = int(math.floor(icx - r * .55)), int(math.floor(icy + r * .45))
                if (ly, lx) in irs: s.place(ly, lx, 'iris3')
        # the upper lash line: thicker toward the outer corner, and a flick (wing) for the women
        xs = sorted(top)
        lw = E.get('lash_w', 2)
        for x in xs:
            u = ((x + .5) - cx) / a * sg
            th = 1 + (1 if u > -.35 and lw >= 2 else 0) + (1 if u > .45 and lw >= 3 else 0)
            for k in range(th): s.place(top[x] - 1 - k, x, 'lash')
            if lw >= 2 and abs(u) > .8: s.place(top[x], x, 'lash')
        oc = xs[-1] if sg > 0 else xs[0]
        wing = E.get('wing', 0)
        for k in range(wing):
            s.place(top[oc] - 2 - k, oc + sg * (k + 1), 'lash')
            if k < wing - 1: s.place(top[oc] - 1 - k, oc + sg * (k + 1), 'lash')
        # the lower lid: a soft line on the outer two thirds; a lash dot at its outer end for the women
        for x in xs:
            u = ((x + .5) - cx) / a * sg
            if u > -.25: s.place(bot[x], x, 'lidline')
        if E.get('low_lash'): s.place(bot[oc], oc + sg, 'lidline')
        # the crease above the lid
        if E.get('crease', True):
            for x in xs:
                u = ((x + .5) - cx) / a * sg
                if -.55 < u < .85: s.place(top[x] - lw - 1 - int(E.get('crease_gap', 1)), x, 'crease')
        if smile:   # the cheek lifts under a smiling eye: a crease line under it
            for x in xs:
                u = ((x + .5) - cx) / a * sg
                if -.4 < u < .8: s.place(bot[x] + 2, x, 'crease')
        s.eye_box = getattr(s, 'eye_box', {}); s.eye_box[sg] = (min(xs), min(top.values()) - 2, max(xs), max(bot.values()))

    def nose_plane(s, h, wide):
        """the nose at 1x (a plane, never a dot): the shaded side plane down its right, a lit tip, its underside and the nostrils"""
        C = s.C; cx = int(round(tx(s.cx - C.get('turn', 0.0) * 1.4))); ny = int(round(ty(C['nose_y'])))
        for k in range(h):
            y = ny - 1 - k
            s.place(y, cx + 1, 'skin', SHAD)
            if k < 2 and wide > 1: s.place(y, cx + 2, 'skin', SHAD)
        s.place(ny - 2, cx - 1, 'skin', LITE); s.place(ny - 2, cx, 'skin', LITE)
        if h > 3: s.place(ny - 3, cx - 1, 'skin', LITE)
        for x in range(cx - wide, cx + wide + 1): s.place(ny, x, 'skin', SHAD)
        s.place(ny, cx - wide - 1, 'crease'); s.place(ny, cx + wide + 1, 'lidline'); s.place(ny - 1, cx + wide + 1, 'skin', SHAD)

    def eye_closed(s, sg, E):
        """a happy squint or a laugh: an arc bowed upward"""
        C = s.C
        cx = s.cx + sg * C['eye_dx']; cy = C['eye_y'] + E.get('dy', 0)
        a = E['a']
        for x in range(int(math.floor(cx - a)), int(math.ceil(cx + a))):
            u = ((x + .5) - cx) / a * sg
            if abs(u) > 1: continue
            y = int(round(cy + 1 - E.get('bow', 2.6) * (1 - u * u) ** .8 - E.get('tilt', 0) * (u + 1) / 2))
            s.place(y, x, 'lash')
            if abs(u) < .75: s.place(y - 1, x, 'lash')
        oc = int(round(cx + sg * a)) - (1 if sg > 0 else 0)
        if E.get('wing'): s.place(int(round(cy - E.get('tilt', 0))) - 1, oc + sg, 'lash')

    # ---- the brows at 4x (a thin line wins the reduction)
    def brows(s, B):
        C, cv = s.C, s.cv; cx = s.cx - C.get('turn', 0.0)
        by = C['brow_y']; th = C.get('brow_th', 2.4)
        for sg in (-1, 1):
            di, dm, do = B.get(sg, B.get(0, (0, 0, 0)))
            ar = C.get('brow_arch', 1.6)
            x0, x3 = C.get('brow_x0', 4.0), C.get('brow_x1', 21.0) * (1 - .04 * C.get('turn', 0.0) * (sg < 0))
            P = [(cx + sg * x0, by + di), (cx + sg * (x0 + (x3 - x0) * .38), by - ar + dm), (cx + sg * (x0 + (x3 - x0) * .72), by - ar * .9 + (dm + do) / 2),
                 (cx + sg * x3, by + 1.2 + do)]
            m, u, v = ribbon(bez(P, 40), [th * 1.05, th, th * .85, th * .4])
            cv.put(m, 'brow', .45 + .3 * (X < cx))

    # ---- the mouth, placed at 1x
    def mouth(s, M):
        C = s.C
        mx = tx(s.cx - C.get('turn', 0.0) * 1.15 + M.get('dx', 0)); my = ty(C['mouth_y'] + M.get('dy', 0))
        hw = M.get('hw', C.get('lip_w', 6.0)) * max(FR['k'], .9)
        curve = M.get('curve', 0.0)            # corners up (+) or down (-)
        op = M.get('open', 0.0)                # how far the mouth is open at its middle
        up_th, lo_th = M.get('up', C.get('lip_up', 1.6)), M.get('lo', C.get('lip_lo', 2.6))
        lips = C.get('lip') is not None or M.get('lips', False)
        teeth = M.get('teeth', 0); lteeth = M.get('lteeth', 0)
        shape = M.get('shape', 1.0)            # the opening: 1 = an even lens, >1 rounder at the middle
        line = {}
        for x in range(int(math.floor(mx - hw)), int(math.ceil(mx + hw))):
            u = ((x + .5) - mx) / hw
            if abs(u) > 1: continue
            yl = my - curve * u * u - M.get('skew', 0) * u
            line[x] = yl
        xs = sorted(line)
        for x in xs:
            u = ((x + .5) - mx) / hw
            w = max(0.0, 1 - u * u)
            yt = int(round(line[x]))
            oh = op * w ** (.5 / shape)
            ob = int(round(line[x] + oh))
            if op > 0 and ob > yt:
                for y in range(yt, ob + 1):
                    nm = 'mouth'
                    if y - yt < teeth and abs(u) < M.get('teeth_w', .7): nm = 'teeth' if y - yt < teeth - 1 or teeth == 1 else 'teeth2'
                    if ob - y < lteeth and abs(u) < M.get('teeth_w', .7) * .85: nm = 'teeth2'
                    if M.get('tongue') and ob - y < 2 and abs(u) < .45 and op >= 4: nm = 'tongue'
                    s.place(y, x, nm)
                bot = ob + 1
            else:
                s.place(yt, x, 'lip1' if lips or abs(u) < .85 else 'crease')
                bot = yt + 1
            # the upper lip above the line (the cupid's bow), the lower lip under it
            if lips:
                ut = up_th * (w ** .35) * (1 - .25 * math.exp(-(u * 4) ** 2))
                for k in range(1, int(round(ut)) + 1):
                    s.place(yt - k, x, 'lip1' if k == 1 and op > 0 else 'lip2')
                lt = lo_th * w ** .45
                for k in range(int(round(lt))):
                    nm = 'lip3' if (k == 0 and -.75 < u < .1 and lt > 1.6) else 'lip2'
                    if k == int(round(lt)) - 1 and u > .35: nm = 'lip1'
                    s.place(bot + k, x, nm)
            elif abs(u) < .6 and op <= 0:
                pass
        # the corners
        if M.get('corners', True) and xs:
            for x, sg in ((xs[0], -1), (xs[-1], 1)):
                yc = int(round(line[x] - (M.get('dimple', 0) if curve > 0 else 0)))
                s.place(yc - (1 if curve > 1.2 else 0) + (1 if curve < -1.2 else 0), x + sg, 'crease')
        if M.get('under', True) and not lips:
            # a man's lower lip: one lit row under the line
            for x in xs:
                u = ((x + .5) - mx) / hw
                if abs(u) < .55: s.place(int(round(line[x] + max(0, op * (1 - u * u)))) + 2, x, 'crease')

    # ---- glasses at 1x: thick frames, a lit top-left edge, a glare streak on each lens
    def glasses(s, Gl):
        C = s.C; cx = s.cx
        P = s.pal
        lens = []
        tn = C.get('turn', 0.0); kk = max(FR['k'], .92)
        for sg in (-1, 1):
            ecx = tx(cx - tn + sg * C['eye_dx'] * (1 + .05 * tn * sg / 3))
            Gl = dict(Gl); Gl['w'] = Gl['w'] * kk * ((1 - .05 * tn) if sg < 0 else 1)
            x0, x1 = ecx - Gl['w'] / 2, ecx + Gl['w'] / 2
            if sg > 0: x0, x1 = ecx - Gl['w'] / 2 + Gl.get('shift', 0), ecx + Gl['w'] / 2 + Gl.get('shift', 0)
            else: x0, x1 = ecx - Gl['w'] / 2 - Gl.get('shift', 0), ecx + Gl['w'] / 2 - Gl.get('shift', 0)
            y0, y1 = ty(C['eye_y']) + Gl['y0'] * kk, ty(C['eye_y']) + Gl['y1'] * kk
            lens.append((sg, x0, y0, x1, y1))
        t = Gl.get('t', 2); r = Gl.get('r', 3.0); rb = Gl.get('rb', r)
        s.lens_px = set()

        def inside(x, y, x0, y0, x1, y1, rr, rrb):
            if not (x0 <= x <= x1 and y0 <= y <= y1): return False
            for (ccx, ccy, q) in ((x0 + rr, y0 + rr, rr), (x1 - rr, y0 + rr, rr), (x0 + rrb, y1 - rrb, rrb), (x1 - rrb, y1 - rrb, rrb)):
                if ((x < x0 + q and ccx == x0 + q) or (x > x1 - q and ccx == x1 - q)) and ((y < y0 + q and ccy == y0 + q) or (y > y1 - q and ccy == y1 - q)):
                    if math.hypot(x - ccx, y - ccy) > q: return False
            return True
        frame = {}
        for sg, x0, y0, x1, y1 in lens:
            for y in range(int(y0) - 1, int(y1) + 2):
                for x in range(int(x0) - 1, int(x1) + 2):
                    px, py = x + .5, y + .5
                    o = inside(px, py, x0, y0, x1, y1, r, rb)
                    i_ = inside(px, py, x0 + t, y0 + t, x1 - t, y1 - t, max(.5, r - t), max(.5, rb - t))
                    if o and not i_:
                        # thick dark rims: both px dark; a short lit run on the top-left corner only, the outer bottom and right a step down
                        st = BASE
                        if py > y1 - 1.0 or px > x1 - 1.0: st = DEEP
                        if (py < y0 + 1.0 and x0 + r - .5 <= px <= x0 + r + 3.5) or (px < x0 + 1.0 and y0 + r - .5 <= py <= y0 + r + 2.5): st = LITE
                        frame[(y, x)] = st
                    elif i_:
                        s.lens_px.add((y, x))
        # the bridge and the temples
        lx1 = lens[0][3]; rx0 = lens[1][1]; by = ty(C['eye_y']) + Gl.get('bridge_y', Gl['y0'] + 2) * kk
        for x in range(int(math.floor(lx1)) - 1, int(math.ceil(rx0)) + 1):
            for k in range(Gl.get('bridge_t', 2)):
                frame.setdefault((int(by) + k, x), LITE if k == 0 else BASE)
        for sg, x0, y0, x1, y1 in lens:
            ex_ = x0 if sg < 0 else x1
            hw = s.head_hw(np.array([C['eye_y'] + 3.0]))[0]
            xend = tx(cx + sg * (hw * (1 - .03 * tn if sg < 0 else 1 + .01 * tn) + 1.0))
            tyy = y0 + Gl.get('temple_y', 2.0)
            xa, xb = (int(round(xend)), int(round(ex_))) if sg < 0 else (int(round(ex_)), int(round(xend)))
            for x in range(xa, xb + 1):
                yy = int(round(tyy + abs(x - ex_) * .12))
                frame.setdefault((yy, x), DEEP); frame.setdefault((yy + 1, x), OUT)
        s.frame_px = frame
        for (y, x), st in frame.items(): s.place(y, x, 'frame', st)

    def lens_glare(s):
        """a short pale streak across each lens, upper left: a tint of what is under it (glass, STANDARD 3 highlight)"""
        if not getattr(s, 'lens_px', None): return
        P = s.pal
        ys = [y for y, x in s.lens_px]
        for sg in (-1, 1):
            cx = tx(s.cx - s.C.get('turn', 0.0) + sg * s.C['eye_dx'])
            pts = [(y, x) for (y, x) in s.lens_px if abs(x + .5 - cx) < 11]
            if not pts: continue
            y0 = min(y for y, x in pts); x0 = min(x for y, x in pts); x1 = max(x for y, x in pts)
            for k in range(2):
                for j in range(3 if k == 0 else 2):
                    y = y0 + 1 + j; x = x0 + 2 + k + (2 - j)
                    if (y, x) in s.lens_px: s.glare.add((y, x))
                    if (y, x + 1) in s.lens_px and k == 0: s.glare.add((y, x + 1))

    def apply_glare(s):
        P = s.pal
        for (y, x) in s.glare:
            i = s.bid[y, x]
            if i == 0: continue
            c = P.ramps[i][s.stp[y, x]]
            if c is None: continue
            nm = 'glare_%d_%d' % (i, s.stp[y, x])
            if 'glare' not in P.names: P.add('glare', (214, 226, 236), 'glint')
            s.bid[y, x] = P.id('glare'); s.stp[y, x] = BASE

    def render(s, var='day'):
        """day: the palette as drawn. night (the lantern-lit talk at night): the palette split-graded, the lit steps warmed by the
        lantern and the shaded steps cooled toward the moon, values kept apart (STANDARD 9, 12.4's split grade), then a 1 px cool moon
        rim inside the outline on the shaded (right) side. wet (a storm): hair and cloth a step darker and cooler, a wet sheen, drops on
        the glasses and skin and rain past the figure."""
        P = s.pal
        img = np.zeros((CH, CW, 4), np.uint8)
        for i in np.unique(s.bid):
            if i == 0: continue
            m = s.bid == i
            R = [c if c is not None else (255, 0, 255) for c in P.ramps[i]]
            R = np.array([grade(c, P.kind[i], var) for c in R])
            img[m, :3] = R[np.clip(s.stp[m], 0, 5)]
            img[m, 3] = 255
        if var == 'night':
            fig = img[..., 3] > 0
            right_open = fig & ~nb(fig, 1, 0, False)
            rim = fig & nb(right_open, 1, 0, False) & ~right_open
            kinds = np.array([P.kind[i] in ('hair', 'cloth', 'skin') for i in range(len(P.names))])
            rim &= kinds[s.bid] & (np.arange(CH)[:, None] < CH - 2)
            rim &= ~np.isin(s.bid, [P.id(n) for n in ('skin',) if n in P.names]) | (np.arange(CW)[None, :] > tx(s.cx) + 16)
            img[rim, :3] = (img[rim, :3] * .45 + np.array([150, 168, 226]) * .55).astype(np.uint8)
        if var == 'wet':
            rng = np.random.RandomState(7 + int(s.cx))
            # rain past the figure: short pale streaks on the empty ground of the cell only
            for _ in range(46):
                x0, y0 = rng.randint(0, CW), rng.randint(0, CH); ln = rng.randint(4, 8)
                for k in range(ln):
                    x, y = x0 + k // 3, y0 + k
                    if 0 <= x < CW and 0 <= y < CH and img[y, x, 3] == 0:
                        img[y, x] = (176, 200, 226, 255) if k < ln - 1 else (132, 156, 192, 255)
            # drops: on the lenses and the face, a pale bead with its own dark lower edge (3 px, never a lone pixel)
            spots = [p for p in getattr(s, 'lens_px', set())]
            fs = list(zip(*np.nonzero(np.isin(s.bid, [P.id('skin')]))))
            rng.shuffle(spots); rng.shuffle(fs)
            for (y, x) in spots[:2] + fs[:2]:
                if y + 1 < CH and x + 1 < CW:
                    img[y, x, :3] = (232, 242, 250); img[y, x + 1, :3] = (200, 216, 232)
                    img[y + 1, x, :3] = (150, 166, 190)
        return img


# ---------------------------------------------------------------- the people (STORY_V2 5-6; colours and signature clothes as today's art)
class Caitlyn(Painter):
    """Caitlyn Coyle (id 'mae'), 25, runs the store. Today's portrait's face design redrawn at the new standard (OWNER_PREFERENCES:
    her face stays as it is): the oval face, the black thick square glasses, red lips, the side-swept fringe, blonde hair fading to
    pink, the star earring on the tucked side, the cord pendant, the black tank top with its white trim. Her own natural proportions
    (the likeness rule): no enlarging."""

    def hair_back(s):
        C, cv = s.C, s.cv; cx = s.cx
        s.back_m = np.zeros((H4, W4), bool)
        mass = vol(cx - 6, 74, 44, 70, amb=.1, k=.5)
        locks = [   # behind the neck and shoulders, in shadow: they show between the neck, the jaw, the shoulders and the front fall
            ([(66, 62), (63, 80), (62, 96), (63, 112)], [10, 13, 13, 10], -.06),
            ([(98, 46), (106, 64), (111, 84), (112, 100), (114, 116)], [12, 16, 17, 15, 10], .06),
            ([(94, 54), (100, 72), (103, 90), (104, 106), (106, 118)], [10, 14, 15, 14, 10], -.02),
            ([(91, 62), (95, 80), (97, 98), (98, 112)], [8, 11, 11, 9], -.05),
            # her left side, swept back and tucked behind the ear (the ear is drawn over it)
            ([(100, 40), (106, 54), (108, 68), (107, 84)], [8, 9, 9, 6], .08),
        ]
        for i, (ctrl, w, tone) in enumerate(locks):
            m, lit, u, v = s.hair_lock(ctrl, w, mass=mass, amb=-.06, k=.5, tone=tone)
            tb = m & (Y > C['tip_y'] + 2)
            cv.put(m & ~tb, 'hairb', lit); cv.put(tb, 'tipb', lit)
            s.back_m |= m

    def hair_front(s):
        C, cv = s.C, s.cv; cx = s.cx
        cr, fw = C['crown'], C['face_w']
        mass = vol(cx - 6, cr + 24, 34, 40, amb=.2, k=.64)
        s.hair_m = np.zeros((H4, W4), bool)
        # the cap over the skull, and a thin band down each temple to the ear
        sk = ell(cx + .5, cr + 19.5, fw + 4.2, 25.0)
        hl = cr + C.get('hairline', 9.0) + 7.0 * (np.abs(X - cx - 2) / fw) ** 2      # the hairline, higher in the middle
        cap = sk & (Y < hl)
        cap |= sk & (Y < C['eye_y'] - 4) & (np.abs(X - cx) > fw - 2.2)
        cv.put(cap, 'hair', mass - .04)
        s.hair_m |= cap
        T = C['tip_y']
        locks = [
            # the long fall in front of her right shoulder (the viewer's left): three wavy clumps, pink ends
            ([(55, 44), (46, 62), (42, 82), (47, 100), (40, 118), (45, 136), (38, 150)], [8, 11, 12, 13, 12, 8, 2], -.08, (1.5, 2.2, .3, .3), .72),
            ([(57, 66), (55, 80), (59, 96), (63, 112), (57, 128), (62, 142), (58, 154)], [5, 7, 9, 10, 9, 6, 2], .03, (1.2, 2.0, 3.2, .3), .68),
            ([(58, 46), (50, 66), (48, 86), (54, 104), (48, 122), (53, 140), (47, 158)], [8, 11, 12, 13, 12, 8, 2], .04, (1.5, 2.2, 1.9, .3), .7),
            # the fringe swept from the part across the forehead to her right temple
            ([(86, 25), (76, 29), (66, 36), (59, 46), (55, 58)], [12, 14, 13, 10, 5], .05, None, 2),
            ([(84, 26), (76, 32), (70, 39), (66, 46)], [9, 10, 8, 3], .1, None, 2),
            ([(87, 26), (82, 31), (78, 36)], [6, 5, 1.5], .13, None, 2),
            # the short side, swept back over her left temple to the ear
            ([(87, 24), (96, 27), (103, 35), (106, 46), (106, 56)], [11, 12, 10, 7, 3], -.02, None, 2),
            # from behind that ear, two clumps falling forward over her left shoulder, pink below it
            ([(109, 74), (114, 90), (112, 108), (116, 126), (112, 144)], [8, 11, 12, 10, 3], -.08, (1.4, 2.0, 1.1, .35), 0),
            ([(105, 78), (106, 94), (103, 112), (106, 130), (102, 150)], [6, 9, 10, 8, 2], -.02, (1.2, 2.0, 2.6, .35), 0),
        ]
        for i, (ctrl, w, tone, wave, tip_v) in enumerate(locks):
            m, lit, u, v = s.hair_lock(ctrl, w, mass=mass, wave=wave, tone=tone)
            tipm = m & (Y > T + 3 * np.sin(u * 2 + i * 1.3) + (i % 3)) if tip_v != 2 else np.zeros_like(m)
            cv.put(m & ~tipm, 'hair', lit); cv.put(tipm, 'tip', lit)
            s.hair_m |= m
        # the shine band: one broken arc on the crown, upper left (STANDARD 5)
        band = (np.abs(np.hypot((X - (cx + 6)) / 30, (Y - (cr + 30)) / 27) - 1.0) < .085) & (X < cx + 8) & (Y < cr + 22)
        cv.add(band & s.hair_m, 'hair', .26)
        # the hair's shadow on the forehead and temples (1, 2)
        fh = shift(s.hair_m, 1, 2) & ~s.hair_m
        cv.add(fh & s.face_m, ['skin', 'blush'], -.28)
        cv.add(shift(s.hair_m, 1.5, 2) & ~s.hair_m, 'body', -.25)

    def clothes(s):
        C, cv = s.C, s.cv; cx = s.cx
        sy = C['shoulder_y']
        nb_y = C['neck_bot']                     # the scoop's lowest point
        si = C.get('strap_in', 21.0); so = C.get('strap_out', 31.0)
        def neck_y(x):
            t = np.clip(np.abs(x - cx) / si, 0, 1)
            return (sy - 4) + (nb_y - sy + 4) * np.sqrt(np.clip(1 - t ** 2.2, 0, 1))
        s.neck_y = neck_y
        arm_in = C.get('arm_in', 42.0)
        top = np.zeros((H4, W4), bool)
        # the straps over the shoulders, the armholes curving under them to the side seams
        for sg in (-1, 1):
            top |= poly([(cx + sg * (si - 1), sy - 5), (cx + sg * so, sy - 3), (cx + sg * (so + 2), sy + 8), (cx + sg * (arm_in - 1), sy + 30),
                         (cx + sg * (arm_in + 1), CH + 2), (cx, CH + 2), (cx, sy - 5)])
        hem = C['waist_y'] + 10
        top &= s.body_m & (Y > neck_y(X)) & ~s.arm_m & (Y < hem)
        pants = s.body_m & (Y >= hem)
        cv.put(pants, 'pants', vol(cx - 6, hem + 30, C['hip_w'] * 1.2, 40, amb=.2, k=.6))
        belt = s.body_m & (Y >= hem) & (Y < hem + 4.5)
        cv.put(belt, 'belt', vol(cx - 6, hem, C['hip_w'] * 1.2, 20, amb=.24, k=.6))
        cv.put(ell(cx - 3, hem + 2.2, 3.4, 2.6) & ~ell(cx - 3, hem + 2.2, 1.6, 1.1), 'metal', .7)
        # a fly seam and a pocket line on the jeans
        cv.add((np.abs(X - cx + 1) < .7) & (Y > hem + 5) & pants, 'pants', -.3)
        lit = vol(cx - 4, 152, 54, 66, amb=.24, k=.56)
        lit -= .3 * (shift(s.bust_m, 0, 2.5) & ~s.bust_m)              # the cloth pulled under the bust
        lit -= .1 * sstep(cx + 22, cx + 42, X)
        cv.put(top, 'top', lit)
        s.top_m = top
        # the cleavage: a soft V of the skin's shadow between the two forms, darkest only at its base (LESSONS)
        # the two swells above the neckline: each lit on its upper left, shaded where it turns away (the left one toward the cleft,
        # the right one on its right), so they read round (LESSONS: shade each on its inner, lower curve, one highlight upper left)
        bx, by = C['bust_dx'], C['bust_y']
        brr, bry_ = C['bust_r'], C.get('bust_ry', 24)
        # the right swell turns from the light on its outer side; the left swell is lit (the light is from the left)
        crs = ell(cx + bx, by, brr, bry_) & ~ell(cx + bx - 3.5, by - 4, brr, bry_) & (X > cx + bx - 6)
        cv.add(crs & ~top & s.bust_m, 'body', -.2)
        cv.add(ell(cx - bx + 3, by - 15, 5, 3) & ~top & s.bust_m, 'body', .14)
        cv.add(ell(cx + bx - 6, by - 17, 6, 4) & ~top & s.bust_m, 'body', .1)
        # in the cloth: a soft lit crescent on each form's upper left, a deep fold under each
        for sg in (-1, 1):
            cr_ = ell(cx + sg * bx - 4, by - 4, br_ := C['bust_r'] * .9, C.get('bust_ry', 24) * .8) & ~ell(cx + sg * bx + 1, by + 1, br_, C.get('bust_ry', 24) * .82)
            cr_ &= (np.abs(X - cx) > 6) & (Y > by - C.get('bust_ry', 24) * .55)
            cv.add(cr_ & top & s.bust_m, 'top', .3)

    def post(s):
        """after the reduction: the white trim along the neckline and armholes, at 1x"""
        P = s.pal; ti, ki = P.id('top'), P.id('top3')
        sk = np.isin(s.bid, [P.id('skin'), P.id('blush'), P.id('body')])
        top = s.bid == ti
        edge = top & (nb(sk.astype(np.int8), 0, -1) == 1)
        edge |= top & ((nb(sk.astype(np.int8), -1, 0) == 1) | (nb(sk.astype(np.int8), 1, 0) == 1)) & (np.arange(CH)[:, None] < 150)
        ys, xs = np.nonzero(edge)
        for y, x in zip(ys, xs):
            if y > ty(s.C['neck_bot']) + 3 and abs(x - tx(s.cx)) < 26: continue
            s.bid[y, x] = ki; s.stp[y, x] = BASE
            if y + 1 < CH and s.bid[y + 1, x] == ti: s.stp[y + 1, x] = OUT
        # the cleavage at 1x (LESSONS: a short soft crease, darkest only at its base; never a full-length streak): the crease, the left
        # form's inner side a step down beside it (it turns from the light), the right form's inner edge lit
        bi = P.id('body'); cx = int(round(tx(s.cx) - .5))
        ys = [y for y in range(int(ty(112)), int(ty(150)) + 1) if s.bid[y, cx] == bi]
        if ys:
            yb = max(ys); L = s.C.get('cleft_len', 9)
            for k in range(L):   # one soft 1 px line in the skin's shadow step; the right form's inner edge lit beside its upper part
                y = yb - k
                if s.bid[y, cx] != bi: break
                s.stp[y, cx] = SHAD
                if k < 3 and s.bid[y, cx - 1] == bi: s.stp[y, cx - 1] = SHAD          # a short soft taper at its base, the left form's inner curve
                if 2 <= k < L - 2 and s.bid[y, cx + 1] == bi and s.stp[y, cx + 1] < LITE: s.stp[y, cx + 1] = BASE
            for y in range(yb - L - 1, yb + 1):   # nothing darker than the shadow step round the line
                for x in range(cx - 4, cx + 5):
                    if s.bid[y, x] == bi and s.stp[y, x] == DEEP: s.stp[y, x] = SHAD

    def jewellery(s):
        C = s.C; cx = s.cx
        # the cord: from the neck's sides, a V to a small pendant at the base of the neck (LESSONS: pendants at the base of the neck)
        py = C.get('pendant_y', 113)
        for sg in (-1, 1):
            x0, y0 = cx + sg * (C['neck_w'] - .5), C['chin'] + 4
            n = 14
            for k in range(n + 1):
                t = k / n
                x = x0 + (cx + sg * 1.2 - x0) * t; y = y0 + (py - 1 - y0) * (t ** 1.2)
                s.place(int(round(ty(y))), int(round(tx(x))), 'cord')
        for (dy, dx, st) in ((0, -1, LITE), (0, 0, BASE), (1, 0, SHAD), (0, 1, SHAD), (-1, 0, LITE)):
            s.place(int(round(ty(py))) + dy, int(round(tx(cx))) + dx, 'metal', st)
        # the star earring on the tucked ear
        hw = s.head_hw(np.array([C['eye_y'] + 10.0]))[0]
        ex, ey = int(round(tx(cx + hw * (1 + .008 * C.get('turn', 0)) + 2.5))), int(round(ty(C['eye_y'] + 12)))
        for (dy, dx, st) in ((-2, 0, LITE), (-1, 0, HIGH), (0, -2, LITE), (0, -1, LITE), (0, 0, HIGH), (0, 1, BASE), (0, 2, SHAD), (1, 0, BASE), (2, 0, SHAD),
                             (1, -1, SHAD), (1, 1, SHAD)):
            s.place(ey + dy, ex + dx, 'metal', st)

    def features(s):
        ex = s.ex; C = s.C
        E = dict(a=6.9, up=4.8, lo=2.7, tilt=1.0, iris=4.2, lash_w=3, wing=2, low_lash=True, gaze=(-.2, 0), crease=False)
        B = {0: (0, 0, 0)}
        M = dict(hw=6.4, curve=.9, open=0, dimple=0)
        if ex == 'happy':
            E.update(up=3.8, lo=1.8, smile=1.0, iris=3.6)
            B = {0: (-1.2, -1.6, -.6)}
            M = dict(hw=7.6, curve=2.4, open=4.2, teeth=3, shape=1.4, up=1.5, lo=2.2)
        elif ex == 'scared':
            E.update(up=5.6, lo=3.2, tilt=.4, iris=2.9, pupil=1.1, inner=-.6, gaze=(.2, .3))
            B = {0: (-4.0, -3.0, -.6)}
            M = dict(hw=5.6, curve=-1.4, open=4.6, teeth=2, lteeth=1, shape=.8, up=1.3, lo=2.0)
        s.E, s.B, s.M = E, B, M

    def paint(s):
        s.hair_back()
        s.body()
        s.bust()
        s.clothes()
        s.arms()
        s.head()
        s.features()
        s.hair_front()
        s.brows(s.B)
        s.finish_face()
        return s

    def finish_face(s):
        for sg in (-1, 1): s.eye(sg, s.E)
        s.mouth(s.M)
        s.nose1x()
        s.glasses(s.C['glasses'])
        s.jewellery()

    def nose1x(s):
        s.nose_plane(3, 1)


class Shirted(Painter):
    """a shirt over the shoulders and arms (sleeves), a collar at the neck: shared by Everett's polo and Gideon's work shirt"""

    def shirt(s, sleeve_y=None, open_v=6.0, open_depth=10.0, hem=None, pants=None):
        C, cv = s.C, s.cv; cx = s.cx
        sy = C['shoulder_y']
        top = s.body_m & ~s.neck_m
        top |= s.body_m & s.neck_m & (Y > sy - 3)
        if hem:
            pm = top & (Y >= hem)
            top &= Y < hem
            cv.put(pm, pants or 'pants', vol(cx - 6, hem + 30, C['hip_w'] * 1.2, 40, amb=.2, k=.6))
            cv.add(pm & ~shift(pm, 0, 1.5), pants or 'pants', -.25)     # the hem's shadow on what is under it
        # the opening at the throat: a small V
        v = poly([(cx - open_v, sy - 6), (cx + open_v, sy - 6), (cx, sy - 6 + open_depth)])
        top &= ~v
        lit = vol(cx - 6, sy + 44, C['shoulder_w'] * 1.1, 70, flat=.85, amb=.18, k=.64)
        for sg in (-1, 1):
            ax = cx + sg * (C['shoulder_w'] - 8)
            t = (X - ax) / 9.0
            al = .70 - .48 * sstep(-.15, .75, t) + .1 * sstep(-.2, -.8, t)
            if sg > 0: al -= .1 * sstep(-.3, -.9, t)
            lit = np.where(s.arm_m, al, lit)
            # the shoulder's round
            lit = np.where(ell(cx + sg * (C['shoulder_w'] - 9), sy + 10, 12, 12) & ~s.arm_m, vol(cx + sg * (C['shoulder_w'] - 10), sy + 9, 14, 15, amb=.14, k=.72), lit)
        sl = s.arm_m & (Y > sleeve_y) if sleeve_y else np.zeros_like(top)
        cv.put(top & ~sl, 'top', lit)
        s.top_m = top & ~sl
        s.top_lit = lit
        # the arm against the body: a fold line along the sleeve's inner edge, from the armpit down (STANDARD 10b: cloth has form)
        for sg in (-1, 1):
            edge = s.arm_m & ~shift(s.arm_m, -sg * 1.3, 0) & (Y > sy + 14)
            cv.add(edge & s.top_m, 'top', -.45)
            # two pulls from the shoulder toward the chest, a soft shade with a lit lip above it
            for k, (a0, a1) in enumerate((((C['shoulder_w'] - 16), (sy + 8)), ((C['shoulder_w'] - 22), (sy + 4)))):
                p0 = (cx + sg * a0, a1); p1 = (cx + sg * (a0 * .45), a1 + 22 + 6 * k)
                f, _, _ = ribbon(bez([p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + 2), p1], 24), [.6, 1.6, .6])
                cv.add(f & s.top_m & ~s.arm_m, 'top', -.18)
                f2, _, _ = ribbon(bez([(p0[0], p0[1] - 1.4), ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + .6), (p1[0], p1[1] - 1.4)], 24), [.5, 1.2, .5])
                cv.add(f2 & s.top_m & ~s.arm_m, 'top', .07)
        if sleeve_y:   # the sleeve's hem: a band a step down over the arm
            hem = s.arm_m & (Y > sleeve_y - 2.2) & (Y <= sleeve_y)
            cv.add(hem, 'top', -.3)
        return lit


class Everett(Shirted):
    """Everett Coyle (id 'pip'), 12, a CHILD: Caitlyn's cousin. Child proportions (a bigger head on a narrow body), a plain green polo, no
    logo; dark rounded glasses; short messy brown hair with a side-swept fringe and short sides; ears that stand out a little; his
    skeptical side-eye. Modest, never frightening to him: his 'scared' is a startle, not terror."""

    def hair(s):
        C, cv = s.C, s.cv; cx = s.cx
        cr, fw = C['crown'], C['face_w']
        mass = vol(cx - 6, cr + 20, 32, 34, amb=.2, k=.62)
        s.hair_m = np.zeros((H4, W4), bool)
        sk = ell(cx, cr + 21, fw + 3.0, 25.5)
        hl = cr + C.get('hairline', 11) + 3.0 * (np.abs(X - cx) / fw) ** 2
        cap = sk & (Y < hl)
        cap |= sk & (Y < C['eye_y'] - 10) & (np.abs(X - cx) > fw - 2.2)       # short sides: they stop above the ears
        cv.put(cap, 'hair', mass - .06)
        s.hair_m |= cap
        part = cx - 10
        locks = [   # a short fringe swept from a part on his right (the viewer's left) across the forehead to his left brow
            ([(part, cr), (part + 10, cr + 6), (cx + 10, cr + 13), (cx + 21, cr + 21)], [11, 13, 11, 5], .02),
            ([(part + 1, cr + 3), (part + 9, cr + 10), (cx + 3, cr + 16), (cx + 10, cr + 22)], [9, 10, 8, 3], .07),
            ([(part - 2, cr + 4), (part + 2, cr + 11), (cx - 7, cr + 18)], [8, 8, 2.5], .1),
            ([(part + 17, cr + 1), (cx + 17, cr + 8), (cx + 24, cr + 17), (cx + 27, cr + 25)], [10, 10, 8, 4], -.03),
            ([(part - 4, cr + 2), (cx - 22, cr + 9), (cx - 27, cr + 19), (cx - 28, cr + 26)], [10, 10, 7, 3], -.05),
        ]
        for i, (ctrl, w, tone) in enumerate(locks):
            m, lit, u, v = s.hair_lock(ctrl, w, mass=mass, tone=tone)
            cv.put(m, 'hair', lit); s.hair_m |= m
        # a soft, broken shine on the crown (matte hair: a light step only, in short clumps)
        for k, (x0, y0) in enumerate(((cx - 14, cr + 6), (cx - 6, cr + 3), (cx + 3, cr + 2.5))):
            cv.add(ell(x0, y0, 3.6, 1.6, rot=-.35) & s.hair_m, 'hair', .2)
        cv.add(shift(s.hair_m, 1, 2) & ~s.hair_m & s.face_m, ['skin', 'blush'], -.28)

    def clothes(s):
        C, cv = s.C, s.cv; cx = s.cx; sy = C['shoulder_y']
        s.shirt(open_v=4.5, open_depth=8, hem=C['waist_y'] + 8)
        # the polo collar: two flaps lying on the shoulders, lit on the top, their points meeting over the placket
        for sg in (-1, 1):
            fl = poly([(cx + sg * (C['neck_w'] - .5), sy - 9), (cx + sg * (C['neck_w'] + 9), sy - 3), (cx + sg * 6, sy + 9), (cx + sg * 1.0, sy + 3)])
            fl &= s.body_m | ell(cx, sy, 30, 14)
            cv.put(fl, 'top2', vol(cx + sg * 8 - 2, sy - 6, 14, 10, amb=.24 + (.06 if sg < 0 else -.04), k=.62))
        # the placket: a band down the middle, its edge a step down; two buttons
        pk = (np.abs(X - cx - .5) < 2.6) & (Y > sy + 3) & (Y < sy + 24) & s.top_m
        cv.add(pk & ~shift(pk, 1, 0), 'top', -.15)
        s.buttons = [(int(ty(sy + 9)), int(tx(cx))), (int(ty(sy + 18)), int(tx(cx)))]

    def post(s):
        for y, x in getattr(s, 'buttons', []):
            for dy, dx, st in ((0, 0, LITE), (0, 1, BASE), (1, 0, BASE), (1, 1, SHAD)):
                s.bid[y + dy, x + dx] = s.pal.id('top2'); s.stp[y + dy, x + dx] = st

    def features(s):
        ex = s.ex
        # neutral: his skeptical side-eye: the irises hard to one side, his right brow low and flat, the left up, the lids half down,
        # the mouth a flat line pulled to one side
        E = dict(a=6.9, up=3.3, lo=2.8, tilt=.2, iris=4.3, lash_w=2, wing=0, gaze=(2.6, .4), crease=False, gaze_mirror=False)
        B = {-1: (2.0, 1.2, 1.0), 1: (-1.6, -2.6, -1.4)}
        M = dict(hw=4.8, curve=-.2, skew=-1.0, open=0, dx=2.0)
        if ex == 'happy':
            E.update(up=3.6, lo=1.8, smile=1.2, gaze=(0, 0))
            B = {0: (-1.2, -1.8, -.8)}
            M = dict(hw=6.8, curve=2.4, open=3.6, teeth=2, teeth_w=.9, shape=1.4)   # a full upper row (LESSONS: two lone teeth read as fangs)
        elif ex == 'scared':   # a startle: brows up, eyes round, a small open mouth
            E.update(up=5.4, lo=3.4, iris=3.6, pupil=1.4, gaze=(0, .2))
            B = {0: (-3.0, -2.8, -1.2)}
            M = dict(hw=3.0, curve=-.4, open=3.6, shape=1.8)
        s.E, s.B, s.M = E, B, M

    def nose1x(s):
        s.nose_plane(4, 1)

    def paint(s):
        s.body()
        s.clothes()
        s.arms()
        s.head()
        s.features()
        s.hair()
        s.brows(s.B)
        for sg in (-1, 1): s.eye(sg, s.E)
        s.mouth(s.M)
        if s.M.get('buck'):   # his front teeth a little large (the photos): two upper teeth a row longer
            my = int(round(ty(s.C['mouth_y'] + s.M.get('dy', 0))))
            mx = int(round(tx(s.cx - s.C.get('turn', 0.0) * 1.15 + s.M.get('dx', 0))))
            for x in (mx - 1, mx):
                s.place(my + 3, x, 'teeth')
        s.nose1x()
        s.glasses(s.C['glasses'])
        return s


class Gideon(Shirted):
    """Gideon Brannock (id 'gideon'), the blacksmith who never looks up from the anvil: a broad adult man, dark buzz cut, a full black
    beard, a brown work shirt, a leather apron's straps, the red neckerchief (today's portrait and sprite)."""

    def hair(s):
        C, cv = s.C, s.cv; cx = s.cx
        cr, fw = C['crown'], C['face_w']
        mass = vol(cx - 7, cr + 18, 30, 30, amb=.22, k=.62)
        s.hair_m = np.zeros((H4, W4), bool)
        sk = ell(cx, cr + 20.5, fw + 1.6, 22.0)
        hl = cr + 9.5 + 5.5 * (np.abs(X - cx) / fw) ** 1.6 + 2.2 * np.exp(-((np.abs(X - cx) - 15) / 4) ** 2)   # a little higher at the temples
        cap = sk & (Y < hl)
        cap |= sk & (Y < C['eye_y'] - 3) & (np.abs(X - cx) > fw - 1.5)
        lit = mass.copy()
        lit -= .12 * sstep(hl - 2.5, hl, Y)          # the buzz's edge, thin over the skin
        cv.put(cap, 'hair', lit)
        s.hair_m |= cap
        # matte: a soft lit plane on the crown's upper left, no gloss band (a buzz cut, as today's)
        cv.add(ell(cx - 9, cr + 7, 9, 5) & s.hair_m, 'hair', .12)

    def beard(s):
        C, cv = s.C, s.cv; cx = s.cx
        ey, my, ch = C['eye_y'], C['mouth_y'], C['chin']
        fw = C['face_w']
        bt = C.get('beard_bot', ch + 13)
        mass = vol(cx - 5, (ey + bt) / 2 + 4, fw + 2, (bt - ey) / 2 + 6, flat=.8, amb=.16, k=.66)
        def top_y(x):   # from the sideburn at the ear down to the moustache's corner, a curve, never a level mask line
            t = 1 - np.clip(np.abs(x - cx) / fw, 0, 1)
            return ey + 3 + (my - 4 - (ey + 3)) * t ** .75
        bm = np.zeros((H4, W4), bool); lit = np.zeros((H4, W4), np.float32)
        # clumps from the sideburns round to the chin, back to front (the outer ones first), each a tapered lock with a point
        clumps = []
        for sg in (-1, 1):
            for k, (dx, ln, w) in enumerate(((fw + .6, 0.62, 7.5), (fw - 4.5, 0.86, 9.0), (fw - 10, 1.0, 10.0), (fw - 16, 1.06, 10.5))):
                x0 = cx + sg * dx
                y0 = float(top_y(np.array([x0]))[0]) - 1.5
                yb = y0 + (bt + 3 - y0) * ln
                xb = cx + sg * (dx * (.78 if k < 2 else .62))
                clumps.append(([(x0, y0), (x0 - sg * .5, (y0 + yb) / 2), (xb, min(yb, bt))], [w * .8, w, w * .7, 2.5], k, sg))
        clumps.append(([(cx, ch - 8), (cx + .5, ch + 3), (cx + 1.0, bt + 1)], [12, 13, 10, 3], 4, 0))
        clumps.sort(key=lambda c: c[2])
        for j, (ctrl, w, k, sg) in enumerate(clumps):
            m, l2, u, v = s.hair_lock(ctrl, w, mass=mass, tone=(-.05 if k % 2 else .02))
            l2 = .5 * l2 + .5 * mass
            # each clump its own short shine, on its lit side, at its own height (broken, never one band)
            if sg <= 0: l2 = l2 + .2 * sstep(-.1, -.45, u) * np.exp(-((v - (.3 + .12 * (j % 3))) / .12) ** 2)
            bm |= m; lit = np.where(m, l2, lit)
        # inside the face only from the cheek line down, and never over the mouth's lower lip
        face_or_below = s.face_m | (Y > ch - 10)
        bm &= (Y > top_y(X)) & face_or_below
        lipg = ell(cx + .5, my + 2.8, 5.2, 2.1)
        bm &= ~lipg
        cv.put(bm, 'beard', lit)
        s.beard_m = bm
        # the moustache over the upper lip, a little proud, parted in the middle
        for sg in (-1, 1):
            mu, l3, u, v = s.hair_lock([(cx + sg * .8, my - 4.5), (cx + sg * 5.5, my - 3.5), (cx + sg * 10, my + 1.5)], [4.5, 4.2, 1.5], mass=mass, tone=.06)
            cv.put(mu, 'beard', l3); s.beard_m |= mu
        cv.add(shift(s.beard_m, 1, 2) & ~s.beard_m & (s.neck_m | s.nk_m), ['body', 'acc'], -.3)

    def clothes(s):
        C, cv = s.C, s.cv; cx = s.cx; sy = C['shoulder_y']
        lit = s.shirt(open_v=8, open_depth=14, hem=C['waist_y'] + 4)
        # the leather apron: its bib low on the chest, its straps up over the shoulders
        bib_y = C.get('bib_y', 150)
        yb = (CH - FR['oy']) / FR['k'] + 3
        bib = poly([(cx - 30, bib_y), (cx + 30, bib_y), (cx + 34, C['waist_y']), (cx + 38, yb), (cx - 38, yb), (cx - 34, C['waist_y'])]) & s.body_m
        lt = vol(cx - 6, bib_y + 40, 40, 50, amb=.2, k=.6)
        straps = np.zeros_like(bib)
        for sg in (-1, 1):
            st, _, _ = ribbon(bez([(cx + sg * 27, bib_y + 2), (cx + sg * 26, sy + 16), (cx + sg * 22, sy - 4), (cx + sg * 14, sy - 8)], 40), [6.5, 6, 5.5])
            straps |= st & (s.top_m | s.neck_m)
        cv.put(bib | straps, 'leather', np.where(straps, lit + .04, lt))
        s.leather_m = bib | straps
        # the bib's top seam, a lit stitch row under it
        seam = bib & ~shift(bib, 0, 1.4)
        cv.add(seam, 'leather', .18)
        # the red neckerchief, knotted at the throat, its point hanging under the beard
        bt = C.get('beard_bot', 104)
        nk = poly([(cx - 19, bt + 1), (cx + 19, bt + 1), (cx + 16, bt + 5), (cx + 1.5, bt + 23), (cx - 1.5, bt + 23), (cx - 16, bt + 5)])
        nl = vol(cx - 4, bt + 4, 18, 14, amb=.2, k=.66)
        nl -= .22 * sstep(.5, 2.0, np.abs(X - cx - 6) - np.abs(Y - bt - 8) * .2) * 0
        cv.put(nk, 'acc', nl)
        # two folds running down to the point, and the knot's ends showing either side of the beard's tip
        for sg in (-1, 1):
            f, _, _ = ribbon(bez([(cx + sg * 11, bt + 1), (cx + sg * 6, bt + 9), (cx + sg * 1.5, bt + 18)], 20), [.6, 1.4, .5])
            cv.add(f & nk, 'acc', -.25)
            kn = ell(cx + sg * 9, bt - 1, 4.2, 3.0)
            cv.put(kn, 'acc', vol(cx + sg * 9 - 1, bt - 2, 4.5, 3.5, amb=.3, k=.6))
            nk |= kn
        s.nk_m = nk

    def features(s):
        ex = s.ex
        E = dict(a=5.6, up=2.9, lo=2.0, tilt=-.2, iris=3.3, lash_w=2, wing=0, gaze=(0, .6), crease=True, crease_gap=1)
        B = {0: (.6, .3, .4)}
        M = dict(hw=4.6, curve=-.2, open=0, under=False)
        if ex == 'happy':
            E.update(up=2.4, lo=1.4, smile=1.2, gaze=(0, 0))
            B = {0: (-.8, -1.0, -.4)}
            M = dict(hw=5.6, curve=1.8, open=2.6, teeth=2, shape=1.2, under=False)
        elif ex == 'scared':
            E.update(up=4.2, lo=2.8, iris=2.7, pupil=1.1, gaze=(0, 0))
            B = {0: (-3.4, -2.6, -.4)}
            M = dict(hw=3.8, curve=-.8, open=3.6, teeth=1, shape=1.3, under=False)
        s.E, s.B, s.M = E, B, M

    def nose1x(s):
        s.nose_plane(6, 2)

    def paint(s):
        s.body()
        s.clothes()
        s.arms()
        s.head()
        s.features()
        s.hair()
        s.beard()
        s.brows(s.B)
        for sg in (-1, 1): s.eye(sg, s.E)
        s.mouth(s.M)
        s.nose1x()
        return s


CHARS = {
    'mae': dict(cls=Caitlyn, name='Caitlyn', skin='#f3d2b8', hair='#d2a668', tip='#d4609a', tip_y=110, eye='#76897d', lip='#b8303e',
                blush=.55, blush_k=1.0, cx=80.0, crown=28, chin=94, face_w=26.5, temple_w=24.6, skull_y=54, cheek_y=71, chin_w=6.0,
                jaw_p=2.5, jaw_q=1.9, eye_y=62, eye_dx=12.5, brow_y=48.5, brow_th=2.2, brow_arch=1.8, nose_y=74, mouth_y=82, lip_w=6.4,
                lip_up=1.6, lip_lo=2.6, neck_w=8.0, neck_up=14, shoulder_y=111, shoulder_w=59, trap=9.0, bust_y=146, bust_r=19.0, bust_ry=26.0,
                bust_dx=18.0, neck_bot=141, cleft_top=129, cleft_len=11, ear_hide=(-1,), part=6.0,
                top='#1f1d24', top_rk=dict(sh=(.72, .66, .8), dp=(.5, .44, .58), lt=.22, hi=.3, warm=(250, 236, 226), lift=0), top3='#e6e2e8',
                top3_rk=dict(sh=(.86, .82, .9), dp=(.7, .64, .76), lt=.3, hi=.4),
                skin_rk=dict(sh=(.86, .75, .82), dp=(.66, .5, .62), lt=.36, hi=.5, ol_c=(44, 14, 22), ol_t=.62),
                frame='#17131b', metal='#d8dce4', brow='#9a6a52', hairline=9.0,
                cell=dict(k=.86, ox=80, nx=88, oy=2), turn=3.0, pose='hip', waist_y=196, waist_w=31, hip_y=238, hip_w=40, arm_w=(15, 12, 10), fore_w=9.5, hand_l=12, hand_w=9,
                pants='#5a78a6', pants_rk=dict(sh=(.8, .78, .9), dp=(.58, .56, .72), lt=.24, hi=.36), belt='#7a4e30',
                hair_rk=dict(sh=(.8, .68, .76), dp=(.58, .44, .56), lt=.4, hi=.68), tip_rk=dict(sh=(.8, .68, .8), dp=(.58, .44, .6), lt=.3, hi=.52),
                glasses=dict(w=21, y0=-10, y1=9, t=2, r=3.0, rb=4.0, shift=1, bridge_y=-6, temple_y=3.0)),
    'pip': dict(cls=Everett, name='Everett', skin='#f0cdb2', hair='#6a442a', eye='#71878a', blush=.4, cx=80.0, crown=49, chin=112,
                face_w=27.0, temple_w=26.0, skull_y=74, cheek_y=91, jaw_p=1.9, jaw_q=2.3, chin_w=9.0, eye_y=85, eye_dx=12.0,
                brow_y=74.5, brow_th=2.4, brow_arch=1.0, brow_x0=4.5, brow_x1=19, brow='#5a3826', nose_y=96, mouth_y=103, lip_w=4.4,
                neck_w=7.0, neck_up=4, shoulder_y=123, shoulder_w=41, trap=4.0, ear_k=1.35, sleeve_y=176, hairline=11,
                skin_rk=dict(sh=(.88, .77, .80), dp=(.68, .52, .58), lt=.34, hi=.5, ol_c=(44, 14, 22), ol_t=.62),
                hair_rk=dict(sh=(.76, .66, .78), dp=(.52, .42, .56), lt=.3, hi=.48),
                top='#4f8c52', top_rk=dict(sh=(.78, .78, .9), dp=(.56, .56, .72), lt=.24, hi=.4), top2='#5e9e5e',
                top2_rk=dict(sh=(.78, .78, .9), dp=(.56, .56, .72), lt=.28, hi=.4),
                frame='#241c20', glasses=dict(w=21, y0=-9, y1=8, t=2, r=6.0, rb=6.5, shift=1, bridge_y=-4, temple_y=2.0, dark=True),
                cell=dict(k=.86, ox=80, nx=88, oy=14), turn=2.0, pose='cross', waist_y=204, waist_w=27, hip_y=232, hip_w=29, arm_w=(12, 10.5, 9), fore_w=8.5, hand_l=9, hand_w=8,
                sleeve=('top', .5), pants='#86888c', pants_rk=dict(sh=(.82, .8, .9), dp=(.6, .58, .7), lt=.26, hi=.4)),
    'gideon': dict(cls=Gideon, name='Gideon', male=True, skin='#b07a58', hair='#1e1814', beard=True, eye='#6a4428', blush=-1,
                   cx=80.0, crown=27, chin=95, face_w=27.0, temple_w=26.0, skull_y=52, cheek_y=66, jaw_p=3.2, jaw_q=1.3, chin_w=9.0,
                   eye_y=61, eye_dx=12.5, brow_y=52.5, brow_th=3.4, brow_arch=.7, brow_x0=3.5, brow_x1=20.5, brow='#1c1612',
                   nose_y=75, nose_k=1.35, mouth_y=85, lip_w=4.6, lip='#8a4a44', neck_w=14.5, neck_up=10, shoulder_y=110,
                   shoulder_w=74, trap=13.0, beard_bot=104, cheek_line=10.0,
                   skin_rk=dict(sh=(.84, .74, .80), dp=(.62, .48, .56), lt=.3, hi=.45, ol_c=(36, 14, 18), ol_t=.6),
                   hair_rk=dict(sh=(.8, .78, .9), dp=(.6, .56, .7), lt=.2, hi=.36, warm=(200, 210, 236), lift=8),
                   beard_ramp=None,
                   top='#8e5f3e', top_rk=dict(sh=(.8, .7, .78), dp=(.58, .46, .56), lt=.26, hi=.4),
                   leather='#352419', leather_rk=dict(sh=(.78, .72, .8), dp=(.58, .5, .6), lt=.22, hi=.34),
                   cell=dict(k=.84, ox=80, nx=88, oy=2), turn=2.5, pose='cross', waist_y=200, waist_w=54, hip_y=236, hip_w=55, arm_w=(22, 19, 17), fore_w=16, hand_l=14, hand_w=13,
                   sleeve=('top', .9, True), pants='#34302e', pants_rk=dict(sh=(.82, .8, .9), dp=(.6, .58, .7), lt=.24, hi=.36, lift=6),
                   acc='#b8382a', acc_rk=dict(sh=(.78, .7, .8), dp=(.56, .46, .58), lt=.26, hi=.4)),
}


def draw(cid, ex):
    C = CHARS[cid]
    set_frame(**C.get('cell', {}))
    p = C['cls'](C, ex).paint()
    p.finish()
    p.glare = set(); p.lens_glare(); p.apply_glare()
    if p.glare:
        for (y, x) in p.glare: p.keep[y, x] = True
        p.skin_islands(p.keep)
    return p


def scale(img, k):
    return np.repeat(np.repeat(img, k, 0), k, 1)


def on_bg(img, bg=(196, 146, 92)):
    o = np.zeros(img.shape[:2] + (3,), np.uint8); o[:] = bg
    a = img[..., 3:4] / 255.0
    return (img[..., :3] * a + o * (1 - a)).astype(np.uint8)


SAMPLE = ['mae', 'pip', 'gideon']
SAMPLE_EX = ['neutral', 'happy', 'scared']


def today_cell(cid, ex, var='day'):
    """today's portrait (128 px) from the released sheet, for the side by sides: the repo's spr/portraits sheets still carry the old
    Pip row, so the released game's own embedded sheets are read when they are there (index.html)"""
    j = json.load(open(os.path.join(D2, 'spr', 'portraits', 'portraits_hd.json')))
    rel = os.environ.get('P2_TODAY', '')
    src = os.path.join(rel, 'rel_portraits_hd_%s.png' % var) if rel and os.path.exists(os.path.join(rel, 'rel_portraits_hd_%s.png' % var)) else \
        os.path.join(D2, 'spr', 'portraits', 'portraits_hd_%s.png' % var)
    im = np.array(Image.open(src).convert('RGBA'))
    r, e = j['ids'].index(cid), j['expr'].index(ex)
    return im[r * 128:(r + 1) * 128, e * 128:(e + 1) * 128]


def pad_to(img, w, h, bottom=True):
    o = np.zeros((h, w, 4), np.uint8)
    y0 = h - img.shape[0] if bottom else 0; x0 = (w - img.shape[1]) // 2
    o[y0:y0 + img.shape[0], x0:x0 + img.shape[1]] = img
    return o


def label(img, text, h=12, fg=(240, 230, 214), bg=(40, 28, 22)):
    from PIL import ImageFont
    im = Image.new('RGB', (img.shape[1], h), bg); d = ImageDraw.Draw(im)
    d.text((3, 0), text, fill=fg)
    return np.concatenate([np.array(im), img], 0)


def sheet(rows, gap=4, bg=(52, 38, 30)):
    """rows: lists of RGB tiles; returns one RGB sheet"""
    rh = [max(t.shape[0] for t in r) for r in rows]
    rw = [sum(t.shape[1] for t in r) + gap * (len(r) - 1) for r in rows]
    W, H = max(rw), sum(rh) + gap * (len(rows) - 1)
    o = np.zeros((H, W, 3), np.uint8); o[:] = bg
    y = 0
    for r, h in zip(rows, rh):
        x = 0
        for t in r:
            o[y:y + t.shape[0], x:x + t.shape[1]] = t[..., :3]; x += t.shape[1] + gap
        y += h + gap
    return o


def make_sample(out):
    os.makedirs(out, exist_ok=True)
    cells = {}
    for cid in SAMPLE:
        for ex in SAMPLE_EX:
            p = draw(cid, ex)
            for v in VARS: cells[(cid, ex, v)] = p.render(v)
    BG = (196, 146, 92)
    # NEW: the three, neutral, happy, scared, by day
    rows = [[label(on_bg(cells[(c, e, 'day')], BG), '%s %s' % (CHARS[c]['name'], e)) for e in SAMPLE_EX] for c in SAMPLE]
    sh = sheet(rows); Image.fromarray(sh).save(os.path.join(out, 'new_day_1x.png')); Image.fromarray(scale(sh, 3)).save(os.path.join(out, 'new_day_3x.png'))
    # TODAY above NEW, each character, the three faces (today's 128 cell padded to the new 160x192 frame, bottom aligned)
    rows = []
    for c in SAMPLE:
        rows.append([label(on_bg(pad_to(today_cell(c, e), CW, CH), BG), 'TODAY %s %s' % (CHARS[c]['name'], e)) for e in SAMPLE_EX])
        rows.append([label(on_bg(cells[(c, e, 'day')], BG), 'NEW %s %s' % (CHARS[c]['name'], e)) for e in SAMPLE_EX])
    sh = sheet(rows); Image.fromarray(sh).save(os.path.join(out, 'old_vs_new_1x.png')); Image.fromarray(scale(sh, 2)).save(os.path.join(out, 'old_vs_new_2x.png'))
    # day, night, wet, neutral (and night for every face)
    rows = [[label(on_bg(cells[(c, 'neutral', v)], BG), '%s %s' % (CHARS[c]['name'], v)) for v in VARS] for c in SAMPLE]
    sh = sheet(rows); Image.fromarray(sh).save(os.path.join(out, 'variants_1x.png')); Image.fromarray(scale(sh, 3)).save(os.path.join(out, 'variants_3x.png'))
    # night values: grey copies, so hair, skin and clothes can be seen to stay apart
    g = sh.astype(float) @ np.array([.299, .587, .114]); g = np.repeat(g[..., None], 3, 2).astype(np.uint8)
    Image.fromarray(scale(g, 2)).save(os.path.join(out, 'variants_grey_2x.png'))
    for (c, e, v), im in cells.items():
        Image.fromarray(im).save(os.path.join(out, 'cell_%s_%s_%s.png' % (c, e, v)))
    return cells


def install(ids=None, out=None):
    """the game's sheets (PORT2.md): spr/hd/port2/<id>.png, the faces in columns (the order port2.json lists for that id) and day, night
    and wet in rows; port2.json lists them"""
    out = out or os.path.join(D2, 'spr', 'hd', 'port2')
    os.makedirs(out, exist_ok=True)
    ids = ids or SAMPLE
    L = {'v': 1, 'cw': CW, 'ch': CH, 'vars': VARS, 'crop_y': 6, 'ids': {},
         'note': 'chat portraits v2 (P2): tools/art2x/portrait2.py, PORT2.md; behind ?hd=1 only'}
    for cid in ids:
        sh = np.zeros((CH * len(VARS), CW * len(SAMPLE_EX), 4), np.uint8)
        for j, ex in enumerate(SAMPLE_EX):
            p = draw(cid, ex)
            for i, v in enumerate(VARS):
                sh[i * CH:(i + 1) * CH, j * CW:(j + 1) * CW] = p.render(v)
        Image.fromarray(sh).save(os.path.join(out, cid + '.png'), optimize=True)
        L['ids'][cid] = {'src': 'spr/hd/port2/%s.png' % cid, 'expr': list(SAMPLE_EX)}
    with open(os.path.join(out, 'port2.json'), 'w') as f:
        json.dump(L, f, indent=1); f.write('\n')
    print('installed', ', '.join(ids), 'in', out)


def check():
    """per cell: alpha 0 or 255; no island of one colour under 5 px on skin outside the face's hand-placed features; per character at
    most 40 colours by day; at night hair, skin and clothes keep their medians apart (grey, 0-1) by 0.06 or more"""
    fails = 0
    def ok(name, c, info=''):
        nonlocal fails
        fails += 0 if c else 1
        print(('PASS ' if c else 'FAIL ') + name + ('  ' + str(info) if info != '' else ''))
    for cid in SAMPLE:
        cols = set()
        for ex in SAMPLE_EX:
            p = draw(cid, ex)
            img = p.render('day'); a = img[..., 3]
            ok('%s %s: solid pixels' % (cid, ex), bool(((a == 0) | (a == 255)).all()))
            cols |= {tuple(c) for c in img[a > 0][:, :3]}
            P = p.pal; sk = np.isin(p.bid, [P.id('skin'), P.id('body')])
            code = p.bid.astype(np.int32) * 8 + p.stp
            small = 0
            for c in np.unique(code[sk]):
                lab, n = ndimage.label((code == c) & sk, structure=np.ones((3, 3)))
                for k in range(1, n + 1):
                    isl = lab == k
                    if isl.sum() < 5 and not (isl & p.keep).any(): small += 1
            ok('%s %s: no skin island under 5 px (the hand-placed face pixels apart)' % (cid, ex), small == 0, small)
            if ex == 'neutral':
                night = p.render('night').astype(float)
                g = (night[..., :3] @ np.array([.299, .587, .114])) / 255
                # where they touch (STANDARD 3): each group's median over its pixels within 2 px of the other group
                masks = {}
                for k, names in (('hair', ('hair', 'hairb', 'tip', 'tipb', 'beard')), ('skin', ('skin', 'body', 'arm')), ('clothes', ('top', 'top2', 'sleeve', 'leather', 'acc', 'pants'))):
                    masks[k] = np.isin(p.bid, [P.id(n) for n in names if n in P.names])
                gaps = {}
                ks = list(masks)
                for i, a in enumerate(ks):
                    for b in ks[i + 1:]:
                        na = masks[a] & ndimage.binary_dilation(masks[b], iterations=2); nb_ = masks[b] & ndimage.binary_dilation(masks[a], iterations=2)
                        if na.sum() > 8 and nb_.sum() > 8: gaps[a + '-' + b] = round(abs(float(np.median(g[na])) - float(np.median(g[nb_]))), 3)
                ok('%s night: hair, skin and clothes apart where they touch' % cid, bool(gaps) and min(gaps.values()) >= .06, gaps)
        ok('%s: at most 40 colours by day' % cid, len(cols) <= 40, len(cols))
    print('ALL PASS' if not fails else '%d FAILED' % fails)
    return fails


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'sample'
    if cmd == 'install':
        install(sys.argv[2].split(',') if len(sys.argv) > 2 else None)
    elif cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'sample':
        make_sample(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'judge', 'p2_sample'))
    if cmd == 'quick':
        out = sys.argv[2]
        ids = sys.argv[3].split(',') if len(sys.argv) > 3 else list(CHARS)
        exs = sys.argv[4].split(',') if len(sys.argv) > 4 else ['neutral', 'happy', 'scared']
        tiles = []
        for cid in ids:
            row = [on_bg(draw(cid, e).render()) for e in exs]
            tiles.append(np.concatenate(row, 1))
        sheet = np.concatenate(tiles, 0)
        Image.fromarray(sheet).save(out + '_1x.png')
        Image.fromarray(scale(sheet, 3)).save(out + '_3x.png')
        print('wrote', out)
