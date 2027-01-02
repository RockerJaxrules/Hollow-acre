"""The valley from the rim, the morning after rain (valley_rain, the first thing the game shows), painted for the reset. cutpic.py calls parts().

   The land is a real landform. Its plan is the game's own (src/terrain3.js, t3Plan: x east 0-600, y south 0-640, a pace each), so farm, town, church, river, lake,
   roads and woods lie where they lie when you walk there. The church in the lake shows only the ball on its steeple: the water has to fall before anybody sees more. `height` gives the land its hills and the mountain with the tunnel; `look` sees it from the south rim, high
   up, in one perspective; and everything that stands on it is put at its place on the plan, sized by how far off it is.
   Layers, back to front: sky, range, land (all of the valley and the mountain), via (the bridge and what stands before the train), slope (the wood under the fence),
   near (the edge, the gravel, the road), boughs. Light from the upper left. Haze is five flat steps, never a blur.

       python3 valleypic.py <out folder>      the layers, the whole picture, and what each screen shows of it"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import scipy.ndimage as nd
from cutpic import noise, rng, sweep, Lay, hx

W, H = 900, 640
CX, CY, F, VY, HC = 430, 800, 500, 143.6, 188.4         # the eye: over plan (430, 800), F the scale, VY the height of the horizon in the picture, HC the eye's height
HAZE = '#aebccb'; TIER = (0, .08, .18, .31, .47)
R = dict(
 grass='#25343c #35503f #4f6c45 #72894b #9da958 #cfc974', mead='#3a4038 #5b6238 #80823f #a7a24c #cdbf62 #ecdc8c', straw='#553636 #865436 #b37c39 #d9a647 #f0ca67 #fbe7a2', stub='#665048 #8d6d50 #b39360 #cfb377 #e6d295 #f6ebbd',
 earth='#2f2430 #473138 #63443f #805c4b #a07c5f #bf9f7c', sprout='#2f4640 #46654a #628350 #86a15b #b0bd6b #d8d68c', heath='#3a2f3c #57434a #775b52 #97785a #b89a6c #d6bf8c', ash='#3a3645 #524b58 #6e6569 #8b817d #a99f92 #c9c0ab',
 orange='#47213a #75303a #ab4a33 #d67236 #f0a24a #fbd27c', red='#3c1c36 #64223a #953238 #c44b3b #e47a4b #f6b173', gold='#473434 #785432 #ab8036 #d6aa42 #f0d062 #fcefa0', olive='#29332f #434e33 #67703a #8f9145 #b8b35b #dcd486', fir='#142433 #1d3a40 #2e5349 #476c50 #6c8b5c #9aad6e', bare='#2f2635 #4b3b46 #6d5859 #93796f #b89f8c #d8c6ac',
 rock='#2b2740 #433c56 #625a70 #877b87 #ae9f9c #d3c3ac #f1e4c4', via='#2a263c #453f55 #675f70 #8e8387 #b6a798 #dccdae', water='#2f4a6b #46688a #6b8dab #9ab6c4 #cbd8d2 #f4efd6', road='#6d5d60 #94807a #bda68c #dcc8a2', tar='#3c3c50 #565a6e #7f8898 #b7c2c6',
 white='#565a78 #8a8ea4 #bdbdc0 #e4dfd0 #fdf8e6', wstone='#4e4a5c #787080 #a39a98 #cac0ac #e9dfc4', brick='#40202e #6c2f34 #98463c #bf6a4c #dc9468', yel='#6a4636 #a4743c #d8a848 #f3d272 #fdeca8', teal='#22404e #35646a #558c82 #86b39a #b9d5b4', blue='#2c3656 #45567c #6c82a0 #9cb0be #ccd6d2', wood='#2c1e2a #4c3434 #72503f #9c7650 #c6a270',
 slate='#25263f #3a4060 #566084 #8090a6 #b4bfc6', roofb='#32212e #553640 #7c5148 #a57558 #cc9f74', roofr='#451c2c #7a2c32 #b0483a #d6704a #eea06a', roofg='#1f3038 #31504a #4c7354 #789663 #aab87c', roofp='#2e2440 #4c3a5e #6d5679 #967d95 #c2aab4',
 ink='#1c1626', win='#ffd27a', gilt='#f0cf7c', rust='#8a3a30', cream='#fff4d4')
IX, N = {}, 0
for _k, _c in R.items(): IX[_k] = (N, len(_c.split())); N += len(_c.split())
def ix(m, v, t=0):
    """the index of step v of a ramp at haze step t; v may be an array (it is held inside the ramp)"""
    a, n = IX[m]; return 1 + np.asarray(t) * N + a + np.clip(v, 0, n - 1)
STEP = np.zeros(1 + N * len(TIER), int); LAST = np.zeros(1 + N * len(TIER), int)
for _k, (_a, _n) in IX.items():
    for _t in range(len(TIER)): STEP[1 + _t * N + _a:1 + _t * N + _a + _n] = np.arange(_n); LAST[1 + _t * N + _a:1 + _t * N + _a + _n] = _n - 1
def lut():
    t = np.zeros((1 + N * len(TIER), 4), np.uint8); hz = np.array(hx(HAZE), float); i = 1
    for a in TIER:
        for c in R.values():
            for q in c.split(): t[i] = tuple(int(round(v)) for v in np.array(hx(q)) * (1 - a) + hz * a) + (255,); i += 1
    return t
def tone(lay, m, d):
    """the painted dots inside mask m, d steps lighter or darker in their own colours"""
    a = lay.a[m]; s = STEP[a]; lay.a[m] = np.where(a > 0, a - s + np.clip(s + d, 0, LAST[a]), 0)

# ---------------------------------------------------------------- the plan, as the game has it
Q = lambda s: [tuple(float(v) for v in q.split(',')) for q in s.split()]
RIVER = Q('330,40,1.4 336,60,1.6 348,80,1.8 364,100,2 376,116,2.4 380,128,3.4 386,140,3 398,160,2.0 418,180,1.9 440,200,1.9 463,219,2.0 487,233,2.0 509,247,2.1 514,263,2.1 499,278,2.2 488,295,2.3 488,311,2.4 495,325,2.5 496,342,2.6 488,357,2.8 489,371,3.0 504,381,3.2 521,388,3.5 527,399,3.7 516,409,3.9 502,416,4.2 495,425,4.8 496,435,6.6')
BROOKS = [Q('150,150,1.1 166,190,1.2 190,230,1.2 226,262,1.2 262,274,1.2 330,274,1.3 384,297,1.3 420,294,1.3 452,296,1.4 478,306,1.5 492,316,1.6'), Q('556,206,.7 536,220,.7 540,236,.8 524,246,.8 512,252,.9')]
LAKE = Q('462,430 478,419 500,415 516,417 536,412 560,418 582,414 602,424 616,440 606,456 612,470 594,480 570,478 548,488 520,486 498,492 476,484 468,474 448,470 440,458 450,448 446,438')
ROAD = Q('0,330 24,328 66,346 100,346 140,344 180,350 230,352 262,320 280,317 300,317.4 320,322 350,338 364,343 377,343 391,334.6 396,333.9 440,333.9 476,333.4 489.8,342.4 501.2,344.2 520,346 548,350')
LANES = [Q(s) for s in ('278,303 276,310 278,316.6', '262,320 256,300 264,262 300,240 326,200 360,184 380,170', '391,332 391,312 402,292 420,262 440,228 460,206', '320,322 330,380 360,420 400,440 440,424 462,420', '230,352 200,400 190,450 200,500 240,520 300,528 380,530',
         '180,350 150,300 130,250 130,200', '530,346 534,320 540,303', '548,350 556,330 560,300', '301,455 316,461 336,455 354,442 372,430', '412,334 412,352 420,364', '446,334 448,356 436,372', '428,334 429,310 431,294 433,289 436,278', '533,322 526,304 522,284 520,262')]
def seg(P, X, Y):
    """how far every spot is from a line of points, in paces"""
    d = np.full(np.shape(X), 1e9)
    for a, b in zip(P, P[1:]):
        vx, vy = b[0] - a[0], b[1] - a[1]; t = np.clip(((X - a[0]) * vx + (Y - a[1]) * vy) / (vx * vx + vy * vy + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - a[0] - t * vx, Y - a[1] - t * vy))
    return d
def soft(P, n=2):
    """the same course with its corners cut, n times"""
    for _ in range(n):
        q = [P[0]]
        for a, b in zip(P, P[1:]): q += [tuple(u * .75 + v * .25 for u, v in zip(a, b)), tuple(u * .25 + v * .75 for u, v in zip(a, b))]
        P = q + [P[-1]]
    return P
def inside(P, X, Y):
    c = np.zeros(np.shape(X), bool)
    for (x0, y0, *_), (x1, y1, *_) in zip(P, P[1:] + P[:1]): c ^= ((y0 > Y) != (y1 > Y)) & (X < (x1 - x0) * (Y - y0) / (y1 - y0 + 1e-12) + x0)
    return c
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
# ---------------------------------------------------------------- the lie of the land
X0, Y0, GW, GH = -420, -60, 1640, 660
def ridge(X, Y, P, side):
    """a mountain's ridge: along the points (x, y, height) it is that high, and falls away on both sides, `side` paces wide for its full height"""
    out = np.full(np.shape(X), -500.)
    for a, b in zip(P, P[1:]):
        vx, vy = b[0] - a[0], b[1] - a[1]; t = np.clip(((X - a[0]) * vx + (Y - a[1]) * vy) / (vx * vx + vy * vy), 0, 1); d = np.hypot(X - a[0] - t * vx, Y - a[1] - t * vy); h = a[2] + (b[2] - a[2]) * t; out = np.maximum(out, h - d * side)
    return out
PORT = (618., 163.); DECK = 60.                                                 # where the line goes into the mountain, and how high it runs
_G = {}
def height():
    if 'h' in _G: return _G['h']
    y, x = np.mgrid[0:GH, 0:GW].astype(float); X, Y = x + X0, y + Y0; n1 = noise(GW, GH, 90, 70, 3, 4) - .5; n2 = noise(GW, GH, 34, 30, 8, 3) - .5; cr = 1 - np.abs(noise(GW, GH, 70, 60, 21, 3) * 2 - 1)
    h = 2 + n1 * 2.4
    # north: the upland with the burnt wood and the quarry, a step up from the valley, with the river's gorge cut through it
    up = 34 * sm((139 + n2 * 26 + 10 * np.sin(X * .03) - Y) / 13) + sm((100 - Y) / 150) * (30 + 46 * noise(GW, GH, 130, 90, 5, 3)); go = seg(RIVER[:7], X, Y); up *= 1 - .62 * np.exp(-(go / 13) ** 2)
    h += up * sm((X - 60) / 60)
    # west: the birch hill the line comes out of, and the rim going on toward you
    h = np.maximum(h, ridge(X, Y, [(-160, 60, 170), (-20, 120, 122), (56, 160, 80), (92, 176, 52)], .95) + n2 * 16 + cr * 8 - 8); h = np.maximum(h, ridge(X, Y, [(-60, 120, 120), (-50, 260, 96), (-70, 420, 110), (-40, 560, 120)], .8) + n2 * 18 + cr * 10)
    # north-east: the mountain. Its spur comes down to the line at PORT, and its long side goes on toward you above Wickham
    m = np.maximum.reduce([ridge(X, Y, [(800, 0, 350), (730, 60, 262), (676, 112, 198), (646, 144, 150), (PORT[0] + 2, PORT[1] - 6, 112)], 1.7), ridge(X, Y, [(800, 0, 380), (770, 150, 262), (742, 270, 196), (716, 380, 158), (742, 520, 150)], 1.25),
                           ridge(X, Y, [(730, 60, 270), (690, 190, 150), (650, 236, 66)], 1.6), ridge(X, Y, [(756, 210, 226), (694, 292, 104), (646, 330, 34)], 1.5), ridge(X, Y, [(800, 0, 380), (690, 10, 226), (600, 20, 130), (520, 40, 84)], 1.2),
                           ridge(X, Y, [(748, 300, 206), (700, 392, 92), (676, 430, 26)], 1.5), ridge(X, Y, [(742, 420, 180), (700, 500, 80), (676, 560, 30)], 1.5), ridge(X, Y, [(740, 130, 250), (700, 142, 180), (662, 200, 96), (640, 214, 40)], 1.9)])
    m = np.maximum(m, ridge(X, Y, [(800, 0, 350), (846, -30, 372), (900, 40, 300), (960, 120, 260)], 1.3)); m = np.maximum(m, ridge(X, Y, [(812, -20, 352), (742, -44, 318), (690, -30, 232), (640, -50, 180), (560, -50, 120)], 1.35)); m = m + (cr - .5) * 40 * sm(m / 60) + n2 * 16 * sm(m / 50); st = 27 + n1 * 14; f = (m / st) % 1; m = np.where(m > 16, m * .35 + .65 * st * (np.floor(m / st) + sm((f - .42) / .5)), m)          # (ledges: the slope goes up in steps, a face and a shelf)
    h = np.maximum(h, m)
    h += 15 * sm(1.6 - np.hypot((X - 446) / 34, (Y - 266) / 19)) ; h += 4 * sm(1.7 - np.hypot((X - 317) / 9, (Y - 311) / 5))      # Church Hill, and the mound at Hollow Acre
    h += 9 * sm((150 - X) / 60) * sm((Y - 180) / 60)                                                                             # the dry side lies higher
    # the shelf the line runs on from the bridge into the tunnel, and before it on the left hill
    h = np.where((X < PORT[0] + 4 + n2 * 8) & (X > 520) & (Y > PORT[1] - 5) & (Y < 214), np.minimum(h, DECK - 1 - np.maximum(0, Y - PORT[1] - 4) * (1.15 + n2)), h)
    sh = np.exp(-(np.maximum(0, np.abs(Y - PORT[1]) - 5) / 5) ** 2)
    for a, b in ((594, PORT[0] + 1), (60, 84)): k = sh * ((X > a) & (X < b)); h = h * (1 - k) + (DECK - 1) * k
    lk = inside(LAKE, X, Y); h = np.where(lk, 0, h); dl = nd.distance_transform_edt(~lk); h = np.where(dl < 16, np.minimum(h, dl * .35), h)
    _G['h'] = h; return h
def at(g, X, Y):
    q = nd.map_coordinates(g, [np.atleast_1d(np.asarray(Y, float) - Y0), np.atleast_1d(np.asarray(X, float) - X0)], order=1, mode='nearest'); return q if np.ndim(X) else float(q[0])
def spot(X, Y, up=0):
    """a place on the plan, in the picture"""
    d = CY - Y; return 450 + (X - CX) * F / d, VY + (HC - at(height(), X, Y) - up) * F / d
def look(h, near, far, step, sample):
    """which spot of the land each dot of the picture shows: distance, plan x, plan y (nan where it is sky)"""
    ds = np.arange(near, far, step); col = np.arange(W) - 449.5; ys = np.zeros((len(ds), W), np.float32)
    for i, d in enumerate(ds): ys[i] = VY + (HC - sample(CX + col * d / F, np.full(W, CY - d))) * F / d
    lo = np.minimum.accumulate(ys, 0); D = np.full((H, W), np.nan)
    for x in range(W): k = np.searchsorted(-lo[:, x], -(np.arange(H) + .5)); ok = k < len(ds); D[ok, x] = ds[np.minimum(k, len(ds) - 1)][ok]
    return D, CX + (np.arange(W)[None] - 449.5) * D / F, CY - D
def tier(d): return np.where(d < 390, 0, np.where(d < 492, 1, np.where(d < 604, 2, np.where(d < 740, 3, 4))))

# ---------------------------------------------------------------- trees, from a dot to a crown of forty: one form in the light (upper left), its heaps only a dark step under each and a lit one on top
_T = {}
def crown(r, seed):
    """a round tree: its steps (0-5), 10 and up for the trunk, -1 for nothing; it stands on the middle of the lowest line"""
    k = (r, seed)
    if k in _T: return _T[k]
    q = rng(seed * 131 + r * 7 + 5); w = 2 * r + 5; tr = max(1, int(r * .42)); h = int(2 * r) + tr + 3; a = np.full((h, w), -1); cx, cy = w // 2, h - tr - r - 1; y, x = np.mgrid[0:h, 0:w]
    for j in range(tr + 2): b = max(1, r // 4) if r > 3 else 1; a[h - 1 - j, cx - b // 2:cx - b // 2 + b] = 10 + (np.arange(b) < b / 2)
    if r < 4:
        dx, dy = (x - cx) / (r + .35), (y - cy) / (r * .92 + .35); m = dx * dx + dy * dy <= 1; t = -dx * .55 - dy * .8; v = np.where(t > .55, 4, np.where(t > .05, 3, np.where(t > -.5, 2, 1)))
        if r > 1 and q.rand() < .7: m[cy + q.choice([-1, 1]), cx + r] = 0
        a = np.where(m, v, a)
    else:
        n = 5 if r < 7 else 7 if r < 12 else 11; L = [(0, .05, .80, .78)]; an = q.rand() * 6.3
        for i in range(n): u = an + i * 6.283 / n + (q.rand() - .5) * .5; L.append((np.cos(u) * .56, np.sin(u) * .52 - .04, .40 + q.rand() * .12, .36 + q.rand() * .1))
        L.append((q.rand() * .3 - .2, -.28, .42, .38)); L = [L[0]] + sorted(L[1:], key=lambda b: b[1]); own = np.full((h, w), -1); T = np.zeros((h, w)); jit = np.kron(q.rand(h // 2 + 1, w // 2 + 1), np.ones((2, 2)))[:h, :w]
        for i, (bx, by, bw, bh) in enumerate(L):
            ex, ey = (x - cx - bx * r) / (bw * r + .3), (y - cy - by * r) / (bh * r + .3); m = ex * ex + ey * ey <= .82 + jit * .36; own[m] = i; T[m] = (-ex * .42 - ey * .62)[m]
        g = (-(x - cx) * .5 - (y - cy) * .72) / r; t = g * .62 + T * .52 + (jit - .5) * .16; v = np.where(t > .72, 5, np.where(t > .34, 4, np.where(t > -.02, 3, np.where(t > -.42, 2, 1)))); m = own >= 0
        dn = np.vstack([own[1:], np.full((1, w), -1)]); up = np.vstack([np.full((1, w), -1), own[:-1]]); v = np.where((dn > own) & (own > 0) & (v > 1) & (jit > .25), v - 1, v); v = np.where((dn < 0) & m, np.minimum(v, 1), v)
        if r > 5: v = np.where((dn < 0) & m & (g < -.2), 0, v)
        a = np.where(m, v, a)
    a = a[:, (a >= 0).any(0)] if False else a; _T[k] = a; return a
def firs(h, seed):
    """a fir: skirts one over the other, each lit on its left and dark under the next"""
    k = ('f', h, seed)
    if k in _T: return _T[k]
    q = rng(seed * 77 + h); w = int(h * .62) | 1; w = max(3, w); a = np.full((h + 1, w + 2), -1); c = (w + 2) // 2; n = max(2, int(round(h / 4.6))); a[h, c] = 10; a[h - 1, c] = 10; per = (h - 1) / n
    for y in range(h - 1):
        i = int(y / per); f = (y - i * per) / per; hw = (.18 + .82 * (i + f * .9 + .25) / (n + .15)) * w / 2 * (.62 + .38 * f); l, r = c - int(round(hw + q.rand() * .5 - .2)), c + int(round(hw + q.rand() * .5 - .2))
        for x in range(max(0, l), min(w + 1, r) + 1):
            u = (x - c) / (hw + .6); v = 4 if u < -.55 else 3 if u < -.05 else 2 if u < .5 else 1
            if f > .74 and h > 7: v -= 1
            if f < .2 and i and h > 9: v = max(1, v - 1)
            a[y, x] = max(0, min(4, v))
    _T[k] = a; return a
class Land(Lay):
    """the painting of the valley: the dots, how far off each is, and where the light falls"""
    def __init__(s): super().__init__(W, H); s.D = np.full((H, W), 1e9); s.sun = np.zeros((H, W), int); s.O = np.full((H, W), 1e9)
    def stamp(s, a, x, y, mat, t, d=None, lit=None, trunk='bare', shadow=True, cap=5):
        """a drawing of steps, standing at (x, y), hidden by land that is nearer than d"""
        h, w = a.shape; x0, y0 = int(round(x)) - w // 2, int(round(y)) - h + 1; xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
        if xa >= xb or ya >= yb: return
        q = a[ya - y0:yb - y0, xa - x0:xb - x0]; m = q >= 0
        if d is not None: m = m & (s.D[ya:yb, xa:xb] >= d - 6)
        if lit is None: yy, xx = min(H - 1, max(0, int(y))), min(W - 1, max(0, int(x))); lit = s.sun[yy, xx]
        if shadow: s.shade(x, y, max(1, w // 2 - 1), d)
        v = np.where(q >= 10, ix(trunk, q - 10 + (lit > 0), t), ix(mat, np.minimum(cap, np.maximum(0, q + lit)), t)); s.a[ya:yb, xa:xb][m] = v[m]; s.O[ya:yb, xa:xb][m] = 0 if d is None else d
    def shade(s, x, y, r, d=None):
        """the shadow at a thing's foot: to the right and a little down, flat on the ground"""
        x, y = int(round(x)), int(round(y)); hh = 1 if r < 4 else 2 if r < 8 else 3
        for j in range(hh):
            a, b = x - r // 2 + j, x + int(r * 1.7) - j * 2; yy = y + j - (hh > 2)
            if 0 <= yy < H and b > a: tone(s, (slice(yy, yy + 1), slice(max(0, a), min(W, max(0, b)))), -1)
def sunlight(h, D, X, Y):
    """+1 where the sun comes through the clouds, -1 where a cloud's or a hill's shadow lies"""
    y, x = np.mgrid[0:H, 0:W].astype(float); lx, ly, lz = -1.0, -.36, .80; gy, gx = np.mgrid[0:GH, 0:GW].astype(np.float32); sh = np.zeros((GH, GW), bool)
    for k in range(4, 120, 5): sh |= nd.map_coordinates(h.astype(np.float32), [gy + ly * k, gx + lx * k], order=1, mode='nearest') > h + lz * k + 1
    sh = nd.binary_opening(sh, np.ones((3, 3))); cast = at(sh.astype(float), np.nan_to_num(X), np.nan_to_num(Y)) > .5
    n = noise(W, H, 150, 26, 41, 2); s = np.where(n > .60, 1, np.where(n < .30, -1, 0))
    for cx, cy, a, b in ((306, 336, 92, 17), (452, 300, 60, 16), (560, 420, 90, 26), (612, 236, 90, 34), (250, 420, 120, 26)): s = np.where(np.hypot((x - cx) / a, (y - cy) / b) + (noise(W, H, 40, 9, int(cx), 2) - .5) * .35 < 1, 1, s)
    s = sweep(s + 2, 120) - 2; return np.where(cast, -1, s), cast

# ---------------------------------------------------------------- the ground
def cells(X, Y, sx, sy, seed, turn=0):
    """a patchwork of fields: for every spot which field it lies in, the way to its nearest boundary (paces), and which field is across it"""
    c, s = np.cos(turn), np.sin(turn); U, V = (X * c + Y * s) / sx, (-X * s + Y * c) / sy; q = rng(seed); G = 80; ju, jv = q.rand(G, G) * .62 + .19, q.rand(G, G) * .5 + .25; iu, iv = np.floor(U).astype(int), np.floor(V).astype(int); best = np.full(U.shape, 1e9); sec = best.copy(); A = np.zeros(U.shape, int); B = A.copy(); PU = np.zeros(U.shape); PV = PU.copy(); QU = PU.copy(); QV = PU.copy()
    for a in range(-1, 2):
        for b in range(-1, 2):
            gu, gv = iu + a, iv + b; k = (gu % G) * G + gv % G; pu, pv = gu + ju[gu % G, gv % G], gv + jv[gu % G, gv % G]; d = np.maximum(np.abs(U - pu), 0) ** 2 + (V - pv) ** 2; c1 = d < best; c2 = ~c1 & (d < sec)
            sec = np.where(c1, best, np.where(c2, d, sec)); B = np.where(c1, A, np.where(c2, k, B)); QU = np.where(c1, PU, np.where(c2, pu, QU)); QV = np.where(c1, PV, np.where(c2, pv, QV)); best = np.where(c1, d, best); A = np.where(c1, k, A); PU = np.where(c1, pu, PU); PV = np.where(c1, pv, PV)
    e = (sec - best) / (2 * np.hypot(PU - QU, PV - QV) + 1e-9); return A, e * min(sx, sy), B
POLY = {}
def plan(name):
    """the game's own quarters, by hand from its plan"""
    if not POLY:
        for n, s in dict(birch='56,140 100,96 170,84 214,100 236,140 220,200 170,236 110,240 66,216', ash='180,0 452,0 448,104 410,122 350,124 290,126 236,118 190,96', pine='448,60 700,40 720,240 650,262 600,206 520,206 470,196 452,140', quarry='290,128 376,128 372,166 330,172 296,160', farm='230,252 290,246 330,262 334,298 318,312 290,338 250,336 228,300',
            corn='306,300 330,280 326,220 340,196 374,184 404,196 418,236 410,262 396,300 378,328 340,336 310,330', town='392,286 476,288 484,330 480,372 440,392 402,386 380,344', wickham='504,318 546,314 556,360 530,384 506,376', fen='504,186 548,186 562,250 552,310 506,310 494,250', dry='30,260 110,250 160,270 150,340 100,380 40,384',
            orchard='330,350 380,346 392,400 350,420 322,396', rot='130,470 230,452 262,500 240,560 170,572 120,536', low='240,506 380,506 470,530 500,572 380,578 262,582 240,560', wood1='200,230 236,246 232,300 220,330 196,300', wood2='80,400 160,390 230,420 240,460 130,470 80,450', wood3='404,440 440,430 452,500 430,540 396,520').items(): POLY[n] = Q(s)
    return POLY[name]
def hsh(*k):
    v = 2166136261
    for q in k: v = ((v ^ (int(q) & 0xffffffff)) * 16777619) & 0xffffffff; v ^= v >> 13
    return (v % 100003) / 100003
def ground():
    """the land without what stands on it: slopes, rock, fields, roads and water"""
    h = height(); D, X, Y = look(h, 218, 858, .5, lambda a, b: at(h, a, b)); ok = ~np.isnan(D); L = Land(); L.D = np.where(ok, D, 1e9); X = np.where(ok, X, 0); Y = np.where(ok, Y, 0); D0 = np.where(ok, D, 860); y, x = np.mgrid[0:H, 0:W].astype(float)
    gy, gx = np.gradient(h); sx, sy = at(gx, X, Y), at(gy, X, Y); slope = np.hypot(sx, sy); hh = at(h, X, Y); nn = np.sqrt(1 + sx * sx + sy * sy); lam = (.66 * sx + .26 * sy + .70) / nn
    sun, cast = sunlight(h, D, X, Y); L.sun = sun; tw = noise(W, H, 50, 7, 77, 2) - .5; T = tier(D0 + tw * 50); L.T = T; base = np.clip(np.round(2.35 + (lam - .74) * 3.2), 1, 4).astype(int)
    big = noise(W, H, 70, 16, 5, 2); fine = noise(W, H, 16, 5, 6, 2)
    A = np.where(big > .5, ix('grass', base + (fine > .72), T), ix('mead', base - (fine < .22), T))
    # --- the fields
    c, e, c2 = cells(X, Y, 38, 27, 12, .10); keep = ok & (slope < .42) & (hh < 26); ex = np.abs(np.gradient(e, axis=1)) + 1e-6; ey = np.abs(np.gradient(e, axis=0)) + 1e-6; epx = e / np.hypot(ex, ey).clip(.05, 3); L.e, L.cell = e, c
    L.open = []; I = {n: inside(plan(n), X, Y) for n in ('birch', 'ash', 'corn', 'town', 'farm', 'wickham', 'fen', 'dry', 'orchard', 'rot', 'low', 'wood1', 'wood2', 'wood3', 'quarry')}; L.I = I; corn = np.zeros((H, W), bool)
    for k in np.unique(c[keep]):
        f = keep & (c == k)
        if f.sum() < 12: continue
        g = hsh(k, 3); dd = float(np.median(D0[f])); q = {n: I[n][f].mean() > .5 for n in I}
        mat = 'straw' if q['corn'] and g < .8 else 'stub' if q['corn'] else ('heath' if g < .5 else 'stub' if g < .8 else 'mead') if q['dry'] else ('heath' if g < .7 else 'earth') if q['rot'] else 'grass' if q['orchard'] or q['town'] or q['wood1'] or q['wood2'] or q['wood3'] else ('heath' if g < .4 else 'olive') if q['fen'] else 'mead' if q['farm'] else \
            'straw' if g < .20 else 'stub' if g < .42 else 'grass' if g < .58 else 'mead' if g < .72 else 'earth' if g < .87 else 'sprout'
        v = np.full(f.sum(), 3 if mat in ('straw', 'stub') else 2) + (hsh(k, 8) > .62) - 0; fi = fine[f]; bg = big[f]; 
        th = hsh(k, 5); row = mat in ('straw', 'earth', 'sprout') or mat == 'stub' and th > .4
        if row:                                                              # rows: toward you or across, never closer than the picture can show
            a = (.08 if th < .5 and dd > 372 else 1.45 if dd > 372 or hsh(k, 6) < .5 else 1.75) + (hsh(k, 6) - .5) * .5; along = X[f] * np.cos(a) + Y[f] * np.sin(a); pxu = np.hypot(np.cos(a) * F / dd, np.sin(a) * 94200 / dd ** 2); want = 5.2 if dd < 420 else 4.2 if dd < 520 else 3.4; u = (along * pxu / want + hsh(k, 7)) % 1
            if dd < 640: lo, hi = (.24, .62) if dd < 520 else (.3, 2); v = np.where(u < lo, v - (2 if mat == 'earth' and dd < 460 else 1), np.where(u > hi, v + 1, v))
        if not row and mat in ('mead', 'grass', 'heath', 'olive'): v = v + (fi > .84) - (fi < .10)
        A[f] = ix(mat, np.clip(v + (sun[f]), 0, 5), T[f])
        if mat in ('stub', 'mead') and dd < 520: L.open.append((mat, k, dd))
        if mat == 'straw' and (q['corn'] or g < .1): corn |= f
    L.corn = corn; fld = keep.copy(); L.fld = fld
    # --- the slopes above the fields: grass and heath, with the bare rock where it is steep
    sl = ok & ~keep; m1 = np.where(I['ash'] & (hh > 24), 1, 0); v = np.clip(base + (fine > .74) - (fine < .2) + np.where(sun > 0, 1, 0) - np.where(sun < 0, 1, 0), 0, 5); A = np.where(sl, np.where(m1 > 0, ix('ash', v, T), np.where(big > .62, ix('heath', v, T), np.where(hh > 120, ix('olive', v, T), ix('mead', v, T)))), A)
    rk = sl & (slope + (noise(W, H, 40, 14, 91, 2) - .5) * .9 > np.where(hh > 60, 1.42, 1.1)); rk |= sl & (np.abs(X - 614) < 36) & (Y > 150) & (Y < 196); rk = nd.binary_opening(rk, np.ones((3, 3))); rk = sweep(rk.astype(int), 90) > 0; L.rock = rk; A = np.where(rk, rocks(L, lam, sun, T, D0), A)
    L.a = np.where(ok, A, 0); L.slope, L.hh, L.X, L.Y, L.ok, L.lam = slope, hh, X, Y, ok, lam
    waters(L, X, Y, D0, T); roads(L, X, Y, D0, T); tone(L, L.ok & (X > 520) & ~L.rock & ~L.fld & (hh > 12) & (D0 < 690), -1); scree(L); return L
def rocks(L, lam, sun, T0, D):
    """bare rock: great blocks, each with a side to the light and a side in shade that meet in one edge running down it, a lit lip on top; dark only where one block
    stands before another; and a few long breaks from top to foot"""
    from scipy.spatial import cKDTree
    y, x = np.mgrid[0:H, 0:W].astype(float); P = []; q = rng(19); yy = 40.
    while yy < 540:
        xx = (480 if yy < 200 else 60) + q.rand() * 20; big = 0
        while xx < W + 30:
            d = D[min(H - 1, int(yy)), min(W - 1, int(xx))]; s = np.clip(9400 / d, 10, 27); s *= q.choice([.6, .9, 1.3, 2.1]); P.append((xx + (q.rand() - .5) * s * .6, yy + (q.rand() - .5) * s * 1.2, s)); xx += s * (.85 + q.rand() * .5)
        yy += np.clip(8200 / D[min(H - 1, int(yy)), 700], 10, 25)
    P = np.array(P); wx, wy = (noise(W, H, 16, 12, 3, 2) - .5) * 8, (noise(W, H, 16, 12, 4, 2) - .5) * 6; pts = np.stack([(x + wx).ravel(), (y + wy).ravel() * .60], 1); tr = cKDTree(P[:, :2] * [1, .60]); dd, ii = tr.query(pts, k=2); nb = tr.query(P[:, :2] * [1, .60], k=3)[1]; own = np.where(rng(11).rand(len(P)) < .46, nb[:, 1], np.arange(len(P))); own = own[own]; i1, i2 = own[ii[:, 0]].reshape(H, W), own[ii[:, 1]].reshape(H, W); gap = np.where(i1 == i2, 9, (dd[:, 1] - dd[:, 0]).reshape(H, W))
    n1 = np.maximum(1, np.bincount(i1.ravel(), minlength=len(P))); s = np.bincount(i1.ravel(), lam.ravel(), len(P)) / n1; s = s + (rng(4).rand(len(P)) - .5) * .16; c0 = np.clip(np.floor((s - .16) * 4.4), 0, 3).astype(int) + 1; q = rng(23); off, lean = (q.rand(len(P)) - .62) * .55 * P[:, 2], (q.rand(len(P)) - .35) * .7
    U = x + wx - P[i1, 0] - off[i1]; Vv = y + wy - P[i1, 1]; edge = U + Vv * lean[i1] + (noise(W, H, 6, 5, 9, 1) - .5) * 2.5; v = np.where(edge < 0, c0[i1] + 1, c0[i1] - 1); v = np.where((edge >= 0) & (edge < 1.1) & (c0[i1] > 1), c0[i1], v); v = np.where(Vv < -P[i1, 2] * .62, c0[i1] + 1, v)          # (its top leans back into the light)
    vx, vy = P[i2, 0] - P[i1, 0], P[i2, 1] - P[i1, 1]; up = vy + vx * .5 < 0; pr = (np.minimum(i1, i2) * 31 + np.maximum(i1, i2) * 17) % 8; v = np.where((gap < 1.3) & up & (vy < -abs(vx) * .3) & ((c0[i2] < c0[i1]) | (pr < 3)), np.maximum(v, c0[i1]) + 1, v); dk = (gap < 1.25) & ~up & ((c0[i2] >= c0[i1]) & (pr < 6) | (pr < 3)); v = np.where(dk, np.maximum(0, np.minimum(v, c0[i2]) - 1), v)
    q = rng(31)
    for _ in range(64):                                                      # the long breaks
        a, b = q.randint(520, W - 4), q.randint(70, 400); n = q.randint(26, 90); X_ = float(a)
        for k in range(n):
            yy = b + k; X_ += q.choice([-1, 0, 0, 0, 0, 1]) + .12
            if yy < H and 1 < X_ < W - 2 and L.rock[yy, int(X_)]: v[yy, int(X_)] = 0; v[yy, int(X_) + 1] = min(5, v[yy, int(X_) + 1] + 1) if k % 7 < 5 else v[yy, int(X_) + 1]
            elif k > 4 and q.rand() < .3: break
    T = np.round(np.bincount(i1.ravel(), T0.ravel(), len(P)) / n1).astype(int)[i1]; sun = np.round(np.bincount(i1.ravel(), sun.ravel().astype(float), len(P)) / n1).astype(int)[i1]; v = v + np.where(sun > 0, 1, 0) - np.where((sun < 0) & (v > 1), 1, 0); return ix('rock', np.clip(v, 0, 6), T)
def scree(L):
    """broken stone lying in fans at the foot of the rock"""
    q = rng(41); fan = noise(W, H, 26, 20, 47, 2); foot = L.ok & ~L.rock & ~L.wet & (L.way > 2) & (L.hh > 5); n = noise(W, H, 30, 14, 43, 2); xx = np.arange(W)[None]; ys, xs = np.where(foot & (n > .42) & (fan > .52) & ((xx > 540) | (xx < 110)))
    up = lambda a, b, k: L.rock[max(0, a - k), b]
    for i in q.permutation(len(ys))[:26000]:
        a, b = ys[i], xs[i]; k = next((k for k in (2, 5, 9) if up(a, b, k)), 0)
        if not k or q.rand() > (.42 if k < 4 else .22 if k < 7 else .10) or b > W - 6: continue
        w = q.randint(1, 4) + (L.D[a, b] < 420); t = L.T[a, b]; L.box(b, a, w, 1, ix('rock', 1 + (q.rand() < .4), t)); L.box(b, a - 1, max(1, w - 1), 1, ix('rock', 3 + (q.rand() < .3) - (L.sun[a, b] < 0), t))
def waters(L, X, Y, D, T):
    wig = (noise(W, H, 22, 6, 13, 2) - .5); riv = np.min([seg(soft([(a, b)])if False else [(a[0], a[1]), (b[0], b[1])], X, Y) / (((a[2] + b[2]) / 2) * 1.5) for a, b in zip(soft(RIVER), soft(RIVER)[1:])], 0); br = np.min([seg(soft(b), X, Y) for b in BROOKS], 0) / 1.5
    lk = inside(soft(LAKE), X + wig * 11, Y + wig * 5) | (np.hypot((X - 408) / 12, (Y - 374) / 8) + wig * .3 < 1); wet = L.ok & (lk | (riv + wig * .35 < 1) & (Y > 152) | (br < 1) & (D < 560)); L.lake = lk & L.ok; L.wet = wet
    y, x = np.mgrid[0:H, 0:W].astype(float); n = noise(W, H, 46, 3.0, 14, 2); n2 = noise(W, H, 110, 5, 15, 2); rip = noise(W, H, 20, 1.6, 16, 1)
    glade = np.exp(-((x - 556 + (n2 - .5) * 90) / (30 + (y - 385) * .5)) ** 2); hill = sm((x + (n - .5) * 90 + (n2 - .5) * 70 - 610 - (y - 392) * .5) / 26)                     # the sky lies in it in level bands, brightest in the middle; to the right the wooded slope, upside down
    q = 2.5 + (n2 - .5) * 2.6 + glade * 1.7 - hill * 1.7 + (rip - .5) * .5; v = np.where(L.lake, np.clip(np.round(q), 1, 5), np.where(n > .7, 4, np.where(n > .35, 3, 2))).astype(int); v = sweep(v, 7)
    ban = nd.binary_dilation(wet, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])) & ~wet & L.ok; L.a[ban] = ix('grass', 1, T)[ban]; L.a[wet] = ix('water', v, T)[wet]
    # the river's banks: the far one a cut face of earth with its shade in the water, the near one a lip of grass, and gravel where the bend lets it lie
    rv = wet & ~L.lake; gr = noise(W, H, 15, 5, 29, 1); dry = ~wet & L.ok; S = lambda k: np.roll(rv, k, 0) & dry
    m = S(-2) & (D < 520); L.a[m] = ix('grass', 4, T)[m]; m = S(-1); L.a[m] = ix('earth', np.where(gr > .6, 3, 2), T)[m]; m = S(1); L.a[m] = np.where(gr > .52, ix('stub', 4, T), ix('grass', 3, T))[m]; m = S(2) & (gr > .60) & (D < 560); L.a[m] = ix('stub', 3, T)[m]
    m = rv & ~np.roll(wet, 1, 0); L.a[m] = ix('water', 1, T)[m]; m = rv & ~np.roll(wet, 1, 1) & np.roll(wet, 1, 0); L.a[m] = ix('water', 2, T)[m]
    col = noise(W, H, 9, 40, 18, 1); wd = L.lake & (hill > .55) & (n > .44) & (n < .62); L.a[wd] = np.where(col > .72, ix('gold', 1, T), np.where(col > .5, ix('olive', 1, T), ix('fir', 1, T)))[wd]; sh = L.lake & ~np.roll(L.lake, 1, 0); L.a[sh] = ix('water', 0, T)[sh]; sh = L.lake & ~np.roll(L.lake, 3, 0) & ~sh; L.a[sh] = ix('water', 1, T)[sh]
    east = L.lake & ~np.roll(L.lake, -1, 0) | L.lake & ~np.roll(L.lake, -1, 1); L.a[east] = ix('water', np.where(n2 + (n - .5) * .5 > .5, 5, 3), T)[east]; beach = np.roll(L.lake, 1, 1) & ~wet & L.ok | np.roll(L.lake, 2, 1) & ~wet & L.ok & (n > .4); L.a[beach] = ix('stub', 4, T)[beach]; L.wetd = nd.distance_transform_edt(~wet)
def roads(L, X, Y, D, T):
    far = np.clip((D - 470) / 300, 0, 1); rd = seg(soft(ROAD), X, Y); ln = np.min([seg(soft(p), X, Y) for p in LANES], 0); ok = L.ok & (~L.wet | (rd < 3)); w1, w2 = 2.7 + far * 1.4, 1.5 + far * 1.3; k = noise(W, H, 14, 4, 71, 2)
    m = ok & (ln < w2 + .9); L.a[m] = ix('road', 0, T)[m]; m = ok & (ln < w2); L.a[m] = ix('road', np.where(k > .5, 3, 2), T)[m]; m = ok & (rd < w1 + 1.1); L.a[m] = ix('road', 0, T)[m]; m = ok & (rd < w1); L.a[m] = ix('tar', np.where(k > .60, 3, 2), T)[m]; L.way = np.minimum(rd - w1, ln - w2)

# ---------------------------------------------------------------- houses: each the game's own, from the front, at the size of a thumbnail
class Hut(Lay):
    """a small house: b, box of a ramp's step; it stands on the middle of its lowest line"""
    def __init__(s, w, h, t): super().__init__(w, h); s.t = t; s.c = w // 2; s.g = h - 1
    def b(s, x, y, w, h, m, v=0):
        if w > 0 and h > 0: s.box(x, y, w, h, ix(m, v, s.t))
    def wall(s, x, y, w, h, m, v=3):
        """a wall standing on y: its left in the light, the last bit to the right in shade, a line of shade under the eaves"""
        s.b(x, y - h + 1, w, h, m, v); s.b(x, y - h + 1, max(1, w // 4), h, m, v + 1); e = max(1, w // 7); s.b(x + w - e, y - h + 1, e, h, m, v - 1); s.b(x, y - h + 1, w, 1, m, v - 2)
    def side(s, x, y, w, h, m, v=2):
        """the long slope of a roof, its eave on y: it draws in upward; ridge lit, left half a step lighter, courses broken"""
        for j in range(h):
            a = (j * 2) // 3; s.b(x + a, y - j, w - 2 * a, 1, m, v); s.b(x + a, y - j, (w - 2 * a) // 2, 1, m, v + 1 if j % 3 else v); s.b(x + w - a - max(1, w // 8), y - j, max(1, w // 8), 1, m, v - 1)
        a = ((h - 1) * 2) // 3; s.b(x + a, y - h + 1, w - 2 * a, 1, m, v + 2); s.b(x, y, w, 1, m, v - 2 if v > 1 else 0)
    def gable(s, x, y, w, h, m, wall, v=3):
        """the front with its point: wall up to the point, the two roof edges, left lit, right dark"""
        for j in range(h):
            a = int(round(j * (w / 2) / h)); s.b(x + a, y - j, w - 2 * a, 1, wall, v); s.b(x + a, y - j, max(1, (w - 2 * a) // 4), 1, wall, v + 1)
            s.b(x + a - 1, y - j, 2, 1, m, 4); s.b(x + w - a - 1, y - j, 2, 1, m, 1)
        s.b(x + w // 2 - (w % 2 == 0), y - h, 1 + (w % 2 == 0), 1, m, 4)
    def win(s, x, y, w=1, h=2, on=0):
        s.b(x, y, w, h, 'win' if on else 'ink')
    def pot(s, x, y, h=3): s.b(x, y - h, 2, h, 'brick', 2); s.b(x, y - h, 1, h, 'brick', 3); s.b(x, y - h, 2, 1, 'brick', 1)
def hut(kind, t):
    L = Hut(44, 60, t); c, g = L.c, L.g
    if kind == 'church':                                                     # white boards, slate; the tower to the west, its spire the tallest thing in the town
        L.wall(c - 6, g, 21, 8, 'white'); L.side(c - 7, g - 8, 23, 9, 'slate'); L.wall(c - 14, g, 9, 20, 'white')
        for j in range(17): w = max(1, int(round((17 - j) / 17 * 10)) | 1); L.b(c - 10 - w // 2, g - 20 - j, w, 1, 'slate', 1); L.b(c - 10 - w // 2, g - 20 - j, max(1, w * 2 // 3), 1, 'slate', 2); L.b(c - 10 - w // 2, g - 20 - j, max(1, w // 3), 1, 'slate', 3)
        L.b(c - 15, g - 20, 11, 1, 'slate', 0); L.b(c - 10, g - 41, 1, 5, 'gilt'); L.b(c - 11, g - 40, 3, 1, 'gilt'); L.win(c - 11, g - 17, 3, 4); L.b(c - 10, g - 16, 1, 2, 'gilt'); L.b(c - 11, g - 4, 3, 5, 'roofr', 1); L.b(c - 11, g - 5, 3, 1, 'white', 1); L.win(c - 10, g - 10, 1, 2)
        for i in range(4): L.win(c - 3 + i * 4, g - 5, 2, 4); L.b(c - 3 + i * 4, g - 5, 1, 1, 'white', 1)
    elif kind == 'store':                                                    # Coyle's: brick, a brown roof with its one window, the striped awning
        L.wall(c - 9, g, 18, 7, 'brick'); L.side(c - 10, g - 7, 20, 7, 'roofb'); L.pot(c + 5, g - 12, 4); L.b(c - 2, g - 11, 4, 3, 'white', 3); L.b(c - 3, g - 12, 6, 1, 'roofb', 4); L.win(c - 1, g - 10, 2, 2)
        for i in range(18): L.b(c - 9 + i, g - 5, 1, 2, 'white' if i % 4 < 2 else 'roofg', 3 if i % 4 < 2 else 2)
        L.b(c - 9, g - 3, 18, 3, 'ink'); L.b(c - 7, g - 2, 4, 2, 'win'); L.b(c + 3, g - 2, 4, 2, 'win'); L.b(c - 1, g - 3, 2, 4, 'roofg', 2); L.b(c - 9, g - 3, 1, 4, 'white', 3); L.b(c + 8, g - 3, 1, 4, 'white', 2)
    elif kind == 'hall':                                                     # the town hall: pale stone, a green copper roof, the clock tower
        L.wall(c - 11, g, 22, 8, 'wstone'); L.side(c - 12, g - 8, 24, 5, 'teal'); L.wall(c - 4, g - 9, 8, 9, 'wstone'); L.b(c - 5, g - 18, 10, 1, 'wstone', 4); L.b(c - 1, g - 16, 3, 3, 'cream'); L.b(c, g - 15, 1, 2, 'ink')
        for j, w in enumerate((8, 8, 6, 4, 2)): L.b(c - w // 2, g - 19 - j, w, 1, 'teal', 1); L.b(c - w // 2, g - 19 - j, max(1, w // 2), 1, 'teal', 3)
        for i in (-9, -6, 5, 8): L.win(c + i, g - 5, 1, 3)
        for i in range(4): L.b(c - 4 + i * 2 + (i > 1), g - 6, 1, 7, 'wstone', 4)
        L.b(c - 1, g - 3, 2, 4, 'teal', 1)
    elif kind == 'tavern': L.wall(c - 9, g, 18, 8, 'wood', 3); L.side(c - 10, g - 8, 20, 7, 'roofr'); L.pot(c - 7, g - 13, 4); [L.win(c - 7 + i * 4, g - 5, 2, 2, i % 3 != 1) for i in range(4)]; L.b(c - 1, g - 3, 2, 4, 'ink'); L.b(c - 9, g - 7, 18, 1, 'wood', 1)
    elif kind == 'school': L.wall(c - 9, g, 18, 6, 'yel'); L.gable(c - 9, g - 6, 18, 8, 'roofg', 'yel'); L.wall(c - 2, g - 12, 5, 5, 'yel'); L.b(c - 1, g - 15, 3, 2, 'ink'); [L.b(c - 3 + j, g - 17 - j, 7 - 2 * j, 1, 'roofg', 3) for j in range(4)]; [L.win(c + i, g - 4, 2, 3) for i in (-7, -4, 3, 6)]; L.b(c - 1, g - 4, 3, 5, 'roofg', 1); L.b(c, g - 9, 2, 2, 'ink')
    elif kind == 'mill': L.wall(c - 9, g, 13, 8, 'wstone'); L.gable(c - 9, g - 7, 13, 8, 'roofr', 'white'); L.win(c - 7, g - 5, 2, 2); L.b(c - 3, g - 4, 2, 5, 'roofr', 1); L.win(c - 3, g - 10, 2, 2); [L.dot(int(round(c + 8 + np.cos(a) * r)), int(round(g - 5 + np.sin(a) * r)), ix('wood', 3 if a > 2.6 and a < 5 else 1, t)) for r in (5, 4.4) for a in np.arange(0, 6.3, .12)]; L.b(c + 4, g - 5, 9, 1, 'wood', 2); L.b(c + 8, g - 9, 1, 9, 'wood', 2)
    elif kind == 'inn': L.wall(c - 11, g, 22, 6, 'wstone'); L.b(c - 11, g - 9, 22, 4, 'cream'); [L.b(c - 11 + i * 3, g - 9, 1, 4, 'wood', 1) for i in range(8)]; L.b(c + 8, g - 9, 3, 4, 'wood', 2); L.side(c - 12, g - 10, 24, 7, 'roofr', 3); L.pot(c - 9, g - 15, 4); L.pot(c + 7, g - 15, 4); [L.win(c + i, g - 4, 2, 2, 1) for i in (-9, -5, 3, 7)]; L.b(c - 1, g - 3, 2, 4, 'teal', 1)
    elif kind == 'chapel': L.wall(c - 7, g, 14, 7, 'blue'); L.gable(c - 7, g - 6, 14, 8, 'slate', 'blue'); L.wall(c - 2, g - 13, 5, 6, 'white', 2); [L.b(c - 3 + j // 2, g - 19 - j, 7 - 2 * (j // 2), 1, 'teal', 3 if j % 2 else 2) for j in range(7)]; L.b(c - 1, g - 3, 3, 4, 'roofr', 1); L.win(c - 5, g - 4, 1, 3); L.win(c + 4, g - 4, 1, 3); L.b(c, g - 9, 2, 2, 'ink')
    elif kind == 'barn':                                                     # Grandpa's barn: red boards, a grey roof broken twice, white crosses on its doors
        for j in range(9): a = 0 if j < 3 else (j - 3) if j < 6 else 3 + (j - 5) * 2; L.b(c - 11 + a, g - 9 - j, 22 - 2 * a, 1, 'roofr', 2); L.b(c - 11 + a, g - 9 - j, max(1, 7 - a), 1, 'roofr', 3); L.b(c - 13 + a, g - 9 - j, 3, 1, 'slate', 4); L.b(c + 10 - a, g - 9 - j, 3, 1, 'slate', 1)
        L.wall(c - 11, g, 22, 9, 'roofr', 2); L.b(c - 5, g - 18, 10, 2, 'slate', 3); L.b(c - 2, g - 13, 4, 4, 'ink'); L.b(c - 1, g - 12, 2, 2, 'straw', 3); L.b(c - 5, g - 6, 10, 7, 'roofr', 1); L.b(c - 5, g - 6, 10, 1, 'white', 3); L.b(c, g - 6, 1, 7, 'white', 3); L.b(c - 5, g - 6, 1, 7, 'white', 3); L.b(c + 4, g - 6, 1, 7, 'white', 2)
        for i in range(4): L.b(c - 4 + i, g - 5 + i, 1, 1, 'white', 3); L.b(c + 1 + i % 3, g - 1 - i, 1, 1, 'white', 2)
    elif kind == 'farm':                                                     # the farmhouse: white boards gone grey, slate, the wing, the porch
        L.wall(c - 12, g, 24, 8, 'white'); L.side(c - 13, g - 8, 26, 8, 'slate'); L.gable(c + 1, g - 7, 10, 7, 'slate', 'white'); L.b(c + 1, g - 7, 10, 7, 'white', 3); L.gable(c + 1, g - 8, 10, 6, 'slate', 'white'); L.b(c + 10, g - 7, 1, 8, 'white', 1); L.pot(c - 9, g - 13, 5); L.win(c + 5, g - 10, 2, 2)
        L.win(c + 4, g - 5, 3, 3); L.b(c - 13, g - 5, 14, 2, 'slate', 2); L.b(c - 13, g - 5, 14, 1, 'slate', 4); L.b(c - 12, g - 3, 12, 3, 'white', 1); [L.b(c - 12 + i * 4, g - 3, 1, 4, 'white', 4) for i in range(4)]; L.b(c - 6, g - 3, 2, 4, 'ink'); L.win(c - 10, g - 3, 2, 2)
    elif kind == 'silo': L.wall(c - 3, g, 6, 17, 'brick', 2); L.b(c - 3, g - 13, 6, 1, 'brick', 1); L.b(c - 3, g - 8, 6, 1, 'brick', 1); L.b(c - 3, g - 3, 6, 1, 'brick', 1); L.b(c - 3, g - 17, 6, 1, 'slate', 1); L.b(c - 2, g - 18, 4, 1, 'slate', 4); L.b(c - 2, g - 19, 2, 1, 'slate', 4)
    elif kind == 'feed': L.wall(c - 9, g, 18, 6, 'teal', 2); [L.b(c - 9 + (0 if j < 2 else (j - 1) * 2), g - 6 - j, 18 - 2 * (0 if j < 2 else (j - 1) * 2), 1, 'teal', 3 if j < 3 else 2) for j in range(5)]; [L.b(c - 10 + (0 if j < 2 else (j - 1) * 2), g - 6 - j, 2, 1, 'roofb', 4) or L.b(c + 8 - (0 if j < 2 else (j - 1) * 2), g - 6 - j, 2, 1, 'roofb', 1) for j in range(6)]; L.b(c - 3, g - 4, 6, 5, 'roofr', 2); L.b(c - 3, g - 4, 6, 1, 'white', 3); L.b(c, g - 4, 1, 5, 'white', 3); L.b(c + 5, g - 2, 3, 3, 'straw', 3)
    elif kind == 'garage': [L.b(c - 9 + a, g - 7 - j, 10 - 2 * a, 1, 'slate', 4 if j > 1 else 3) for j, a in enumerate((0, 0, 1, 2))]; L.wall(c - 9, g, 10, 7, 'roofr', 2); L.b(c - 7, g - 4, 6, 5, 'ink'); L.wall(c + 1, g, 9, 5, 'white'); L.side(c, g - 5, 11, 3, 'roofb'); L.win(c + 3, g - 3, 4, 2, 1)
    elif kind == 'post': L.wall(c - 7, g, 14, 7, 'yel', 2); L.side(c - 8, g - 7, 16, 5, 'slate'); L.b(c - 1, g - 4, 2, 5, 'blue', 1); L.win(c - 5, g - 4, 2, 2, 1); L.win(c + 3, g - 4, 2, 2, 1); L.b(c - 4, g - 6, 8, 1, 'cream')
    elif kind == 'agnes': L.wall(c - 6, g, 14, 8, 'white'); L.side(c - 7, g - 8, 16, 6, 'roofp'); L.wall(c - 9, g, 6, 11, 'white'); [L.b(c - 9 + j // 2, g - 11 - j, 6 - 2 * (j // 2), 1, 'roofp', 3) for j in range(6)]; L.pot(c + 4, g - 12, 4); L.win(c - 7, g - 8, 2, 2); L.win(c - 7, g - 3, 2, 3, 1); L.b(c, g - 4, 2, 5, 'teal', 2); L.win(c + 4, g - 4, 2, 2)
    elif kind == 'halt': L.wall(c - 10, g, 20, 6, 'roofr', 1); L.b(c - 8, g - 4, 16, 2, 'cream'); L.side(c - 12, g - 6, 24, 6, 'roofp', 2); L.pot(c + 6, g - 10, 4); L.b(c - 1, g - 3, 2, 4, 'ink'); L.win(c - 6, g - 4, 2, 2, 1); L.win(c + 4, g - 4, 2, 2, 1); L.b(c - 14, g + 0, 28, 1, 'wstone', 3)
    elif kind == 'bait': L.wall(c - 6, g, 12, 7, 'blue', 2); L.gable(c - 6, g - 6, 12, 7, 'roofb', 'blue', 2); L.b(c - 1, g - 3, 2, 4, 'roofr', 1); L.win(c - 4, g - 4, 2, 2, 1); L.win(c + 3, g - 4, 2, 2)
    elif kind == 'forge': L.wall(c - 8, g, 16, 6, 'wstone', 2); L.side(c - 9, g - 6, 18, 6, 'roofb', 1); L.pot(c + 3, g - 10, 5); L.b(c - 5, g - 4, 5, 5, 'ink'); L.b(c - 4, g - 1, 3, 1, 'win')
    elif kind == 'ruin': L.wall(c - 6, g, 5, 6, 'wstone', 1); L.b(c - 6, g - 7, 2, 2, 'wstone', 2); L.wall(c + 2, g, 3, 4, 'wstone', 1)
    else:                                                                    # a home: each in its own colours
        _, w, wa, ro, k = kind; w |= 1; L.wall(c - w // 2, g, w, 6 + (k == 1), wa)
        if k == 2: L.gable(c - w // 2, g - 5, w, 7, ro, wa)
        else: L.side(c - w // 2 - 1, g - 6 - (k == 1), w + 2, 6, ro)
        L.pot(c + (3 if k else -5), g - 10 - (k == 1), 4); L.b(c, g - 3, 2, 4, 'ink'); L.win(c - w // 2 + 2, g - 4, 2, 2, k != 1); L.win(c + w // 2 - 3, g - 4, 2, 2, 0)
    ys, xs = np.where(L.a > 0); return L.a, xs.min() - c, xs.max() - c
TOWN = [('church', 449, 266), ('agnes', 382, 329), ('store', 399, 330), ('home,13,yel,roofb,0', 416, 329), ('hall', 436, 328), ('tavern', 459, 330), ('feed', 479, 330), ('garage', 364, 341),
        ('home,11,wstone,roofp,1', 384, 307), ('post', 404, 306), ('mill', 424, 309), ('home,13,teal,roofb,0', 454, 307), ('home,12,brick,roofg,2', 472, 309), ('forge', 402, 352), ('home,13,white,roofr,0', 380, 357), ('bait', 394, 369), ('school', 459, 361), ('home,12,yel,roofp,2', 478, 351),
        ('home,13,brick,roofg,0', 446, 376), ('home,12,white,roofb,1', 426, 382), ('home,12,blue,slate,0', 474, 374), ('home,13,wstone,roofr,2', 465, 388), ('chapel', 522, 316), ('inn', 514, 339), ('home,12,white,teal,1', 532, 337), ('home,13,teal,roofp,0', 546, 340), ('home,12,brick,roofr,2', 518, 360), ('home,13,yel,roofb,0', 535, 362), ('home,13,wood,roofb,0', 468, 419),
        ('home,13,white,roofp,1', 556, 303), ('farm', 284, 298), ('barn', 254, 297), ('silo', 239, 295), ('halt', 583, 236), ('home,11,wood,roofb,0', 326, 146), ('home,10,wood,roofg,2', 500, 226), ('home,12,white,roofr,0', 206, 372), ('home,12,brick,roofb,2', 116, 322), ('home,13,white,slate,1', 300, 452), ('home,12,yel,roofr,0', 352, 404)]
def place(L, item, X, Y, T=None):
    x, y = spot(X, Y); d = CY - Y; t = int(tier(d)) if T is None else T; k = item if ',' not in item else tuple(int(q) if q.isdigit() else q for q in item.split(',')); a, l, r = hut(k, t); h, w = a.shape; x, y = int(round(x)), int(round(y)); x0, y0 = x - w // 2, y - h + 1
    L.shade(x + (l + r) // 2 + 3, y + 1, (r - l), d); ya, yb, xa, xb = max(0, y0), min(H, y0 + h), max(0, x0), min(W, x0 + w); q = a[ya - y0:yb - y0, xa - x0:xb - x0]; m = (q > 0) & (L.D[ya:yb, xa:xb] >= d - 9); L.a[ya:yb, xa:xb][m] = q[m]; L.O[ya:yb, xa:xb][m] = d

# ---------------------------------------------------------------- hedges, woods, and all that stands on the land, from far to near
def hedges(L):
    c = L.cell; f = L.fld & ~L.wet & (L.way > .8) & ~L.I['town'] & ~L.I['orchard']; e = np.zeros((H, W), bool); cr, cd = np.roll(c, -1, 1), np.roll(c, -1, 0); e |= (c != cr) & f; e |= (c != cd) & f; other = np.where(c != cr, cr, cd); lo, hi = np.minimum(c, other), np.maximum(c, other); pair = (lo * 7919 + hi * 104729) % 1009
    n = noise(W, H, 13, 5, 51, 2); y, x = np.mgrid[0:H, 0:W]
    for t, hh in ((3, 1), (2, 2), (1, 3), (0, 4)):
        m = e & (L.T == t) & (pair % 10 < 7) & (n > .2)
        if t < 2: m |= np.roll(m, 1, 1)
        kind = np.where(pair % 9 < 5, 0, np.where(pair % 9 < 7, 1, np.where(n > .55, 2, 0))); g = nd.binary_dilation(m, np.ones((1, 3))) if t < 2 else m; tone(L, np.roll(g, 1, 0) & ~g & L.fld, -1); hgt = np.clip(np.round(hh * (.55 + n * .8)), 1, hh + 1)
        for k in range(hh + 1):
            u = np.roll(m, -k, 0) & (np.roll(hgt, -k, 0) > k)
            for i, mt in enumerate(('olive', 'fir', 'orange')): q = u & (np.roll(kind, -k, 0) == i); L.a[q] = ix(mt, (1 if k == 0 else 2 if k < hh - 1 else 3) + (L.sun > 0) + ((x // 3 * 5 + pair) % 3 == 0) * (k > 0), min(t, 3))[q]
    L.hedge = e
def things(L):
    """every tree, house and fence, sorted by how far off it is"""
    q = rng(61); Z = []; I = L.I; dens = noise(W, H, 60, 22, 33, 3); dens2 = noise(W, H, 26, 12, 34, 2); hx_, hy_ = [], []
    for i, (k, X, Y) in enumerate(TOWN): Z.append((CY - Y, 'house', X, Y, k, 0, 0))
    near_h = np.zeros((H, W), bool); wx = ((noise(W, H, 30, 22, 95, 2) - .5) * 44).astype(int); gy_, gx_ = np.mgrid[0:H, 0:W]; mass = (noise(W, H, 74, 40, 93, 2) * .66 + noise(W, H, 24, 15, 94, 2) * .34)[gy_, np.clip(gx_ + wx, 0, W - 1)] + np.where(L.rock, -.02, .05); leafy = noise(W, H, 46, 26, 96, 2)
    for k, X, Y in TOWN: x, y = spot(X, Y); near_h[max(0, int(y) - 7):int(y) + 12, max(0, int(x) - 12):int(x) + 13] = 1
    YY, XX = np.mgrid[0:H, 0:W]; clear = (XX > 434) & (XX < 482) & (YY > 398) & (YY < 482) | (np.hypot((L.X - 282) / 66, (L.Y - 308) / 25) < 1) & (L.D < 560) | (np.abs(XX - 521) < 17) & (np.abs(YY - 350) < 11) | (np.abs(XX - 578) < 15) & (YY > 366) & (YY < 404) | (np.abs(XX - 580) < 22) & (YY > 418) & (YY < 452) | (XX > 566) & (XX < 690) & (YY > 200) & (YY < 262 + (XX - 566) * .16) & (XX < 640)       # room for the one who looks, for Hollow Acre, and for the mouth of the tunnel
    Z.append((CY - PORT[1], 'bridge', 0, 0, 0, 0, 0)); Z.append((CY - PORT[1] + 6, 'draw', 385., 139., falls, 0, 0)); acre(Z)
    for mat, k, dd in L.open:
        ys, xs = np.where(L.fld & (L.cell == k) & (L.e > 5) & ~near_h & ~clear & (L.way > 4) & ~L.I['town'] & ~L.I['orchard'] & ~L.wet)
        if len(ys) < 30 or hsh(k, 21) > (.75 if mat == 'stub' else .5): continue
        for i in range(3 + int(hsh(k, 22) * 5)): j = int(hsh(k, i, 23) * len(ys)); Z.append((float(L.D[ys[j], xs[j]]), 'draw', L.X[ys[j], xs[j]], L.Y[ys[j], xs[j]], bale if mat == 'stub' else sheep, 0, 0))
    for i, (a, b, k) in enumerate(((577, 366, 'gold'), (579, 371, 'olive'), (576, 375, 'olive'))): Z.append((float(L.D[b, a]), 'tree', a, b, k, .1 + i % 3 * .3, i + 3))
    lakeside(Z)
    yy = 60.
    while yy < 568:
        xx = q.rand() * 5
        while xx < W:
            a, b = int(yy + q.rand() * 3), int(xx + (q.rand() - .5) * 3); st = 4.
            if 0 <= a < H and 0 <= b < W and L.ok[a, b]:
                d = L.D[a, b]; R0 = 2300 / d; st = max(3., R0 * 1.25); g = q.rand(); hh = L.hh[a, b]; w = 0; kinds = 'orange'
                if L.wet[a, b] or L.way[a, b] < 1.6 or near_h[a, b] or clear[a, b]: w = 0
                elif not L.fld[a, b]:                                        # the slopes: wood in drifts, thinner upward; on rock only the ledges
                    up = np.clip((hh - 70) / 190, 0, 1); w = (dens[a, b] * .7 + dens2[a, b] * .5 > .46 + up * .5) * .95; w = w * (.07 if L.rock[a, b] else 1); east = L.X[a, b] > 520
                    kinds = ('fir fir fir olive orange gold' if hh < 110 else 'fir fir fir fir olive') if east else 'gold gold gold orange olive fir' if L.X[a, b] < 210 else 'bare bare bare fir olive'
                    if I['ash'][a, b]: w *= .38
                    if east and d < 690 and hh > 9:                          # the mountain's side: whole woods, dark inside, their edge and their upper left in the light; few trees stand alone
                        k = mass[a, b] - .505 - max(0, hh - 120) * .0009; ul = mass[max(0, a - 9), max(0, b - 11)] - .505; w = .95 if k > 0 else .02 if k > -.04 else .002
                        kinds = 'gold orange gold olive' if leafy[a, b] > .60 else 'fir' if k > .03 else 'fir fir fir orange gold'; kinds = ' '.join(z + ('-' if ul > .07 and k > .05 else '+' if ul < 0 and k > 0 else '') for z in kinds.split())
                elif I['birch'][a, b]: w = .85; kinds = 'gold gold gold orange'
                elif I['rot'][a, b]: w = .16; kinds = 'bare bare olive'
                elif I['fen'][a, b]: w = .07; kinds = 'bare olive bare'
                elif I['wood1'][a, b] or I['wood2'][a, b] or I['wood3'][a, b]: w = .8 if dens2[a, b] > .3 else .1; kinds = 'red orange olive orange fir gold'
                elif L.hedge[max(0, a - 1):a + 2, max(0, b - 1):b + 2].any(): w = .055 if d > 480 else .09; kinds = 'orange red gold olive orange gold'
                elif L.wetd[a, b] < 6: w = .05; kinds = 'olive gold olive'
                elif I['town'][a, b]: w = .035; kinds = 'red orange gold'
                else: w = .0015; kinds = 'orange red'
                if g < w: ks = kinds.split(); Z.append((float(d), 'tree', b, a, ks[q.randint(len(ks))], q.rand(), q.randint(1 << 16)))
            xx += st
        yy += max(2.2, 1500 / L.D[min(H - 1, int(yy)), 450] if L.ok[min(H - 1, int(yy)), 450] else 2.4)
    for i in range(9):                                                       # the orchard: rows of apple trees, a gap here and there
        for j in range(7):
            X, Y = 336 + i * 6.6 + j * .8 + (hsh(i, j, 5) - .5) * 2.6, 352 + j * 9.5 + (hsh(i, j, 6) - .5) * 4
            if inside(plan('orchard'), np.array([X]), np.array([Y]))[0] and hsh(i, j, 4) > .16: x, y = spot(X, Y); Z.append((CY - Y, 'tree', x, y, 'apple', hsh(i, j, 7), i * 7 + j))
    for d, k, X, Y, a, b, c in sorted(Z, key=lambda z: -z[0]):
        t = int(tier(d))
        if k == 'house': place(L, a, X, Y, 1 if a in ('farm', 'barn', 'silo') else None)
        elif k == 'bridge': bridge(L)
        elif k == 'draw': a(L, X, Y, d, t)
        else:
            lt = {'-': -1, '+': 1}.get(a[-1]); a = a.rstrip('+-'); r = 2150 / d * (.72 + b * .62)
            if a == 'fir': L.stamp(firs(max(4, int(round(r * 3.0))), c % 5), X, Y, 'fir', t, d, lt, cap=4)
            elif a == 'apple':
                g = hsh(c, 9)
                if g < .08: L.stamp(snag(max(4, int(round(r * 2.0))), c % 6), X, Y, 'bare', t, d, shadow=False)
                else: L.stamp(crown(max(2, int(round(2150 / d * (.5 + b * .62)))), int(hsh(c, 8) * 9)), X, Y, 'red' if g < .50 else 'orange' if g < .68 else 'olive' if g < .90 else 'gold', t, d)
            elif a == 'bare': L.stamp(snag(max(4, int(round(r * 2.6))), c % 6), X, Y, 'bare', t, d, shadow=False)
            else: L.stamp(crown(max(1, int(round(r))), c % 9), X, Y, a, t, d, lt)
def snag(h, seed):
    k = ('s', h, seed)
    if k in _T: return _T[k]
    q = rng(seed * 31 + h); w = h | 1; a = np.full((h, w), -1); c = w // 2; x = float(c)
    for y in range(h - 1, -1, -1):
        a[y, int(round(x))] = 1 if y > h * .3 else 2; x += (q.rand() - .5) * .5; x = min(w - 1, max(0, x))
        if y < h * .7 and q.rand() < .5:
            s = q.choice([-1, 1]); u = x
            for j in range(q.randint(1, max(2, h // 3))):
                u += s; yy = y - j // 2
                if 0 <= int(round(u)) < w and yy >= 0: a[yy, int(round(u))] = 2 if s < 0 else 1
    _T[k] = a; return a
def land(): L = ground(); hedges(L); things(L); return L

# ---------------------------------------------------------------- Hollow Acre: his field, the fence, the mound and what stands on it
def falls(L, X, Y, d, t):
    """the river comes out of a notch in the rock behind the bridge, breaks on a ledge, and falls into a pool: the still picture of it, which the game sets moving (FALLS)"""
    x, y0, y1 = FALLS; K = lambda v: ix('rock', v, 3); Wt = lambda v: ix('water', v, 2); n = noise(W, H, 6, 5, 37, 1)
    for y in range(248, y1 + 3):                                             # the rock round it: the left wall in shade, the right one to the light, broken by ledges
        for a in range(379, 420):
            i = a - x - int((n[y, a] - .5) * 4); q = (y - 248) // 9; edge = (y - 248) % 9
            v = 1 if -9 < i < 0 else 0 if -4 < i < 5 and y < y0 + 3 else 4 if 0 <= i < 7 + q else 2 if i >= 0 else 3 if i < -13 else 2
            if edge == int(n[60, a] * 5) + 2 and v: v = min(5, v + 1) if i > 0 or i < -12 else v
            if edge == int(n[60, a] * 5) + 3 and v > 1: v -= 1
            L.dot(a, y, K(v))
    for a, b, w in ((x - 7, y0 - 1, 5), (x + 3, y0, 6)): L.box(a, b, w, 1, K(5)); L.box(a, b + 1, w, 2, K(3 if a > x else 2)); L.box(a + 1, b - 1, w - 2, 1, ix('olive', 2, 3))
    mid = y0 + 11
    def drop(a, w, ya, yb, sd):
        for y in range(ya, yb + 1):
            for i in range(w):
                k = hsh(i, sd); f = ((y - k * 40) % (6 + int(k * 6))) / (6 + int(k * 6)); e = i in (0, w - 1)
                if e and hsh(y // 2, i, sd) < .3: continue
                L.dot(a + i, y, Wt(3 if e else 5 if f < .5 else 4 if f < .8 else 3))
    L.box(x - 5, y0 - 3, 4, 3, K(0)); L.box(x - 4, y0 - 1, 4, 1, Wt(3)); drop(x - 4, 5, y0, mid, 5); L.box(x + 1, y0 - 2, 3, 6, K(1)); L.box(x - 8, y0 - 2, 4, 5, K(2)); L.box(x - 8, y0 - 2, 3, 1, K(4))
    L.box(x - 5, mid + 1, 12, 2, K(4)); L.box(x - 5, mid + 3, 12, 1, K(1)); L.box(x - 4, mid + 1, 10, 1, Wt(4)); L.box(x - 3, mid, 7, 1, Wt(5)); drop(x + 1, 6, mid + 1, y1, 9); drop(x - 3, 2, mid + 2, y1 - 1, 13)
    py, px = y1 + 4, x + 3
    for j in range(-4, 5):                                                   # the pool: dark under the rock, rings going out from the foot of the fall
        w = int(17 * np.sqrt(max(0, 1 - (j / 4.6) ** 2)) + n[j + 30, 40] * 3); L.box(px - w - 1, py + j, 2 * w + 2, 1, K(1 if j < 0 else 3)); L.box(px - w, py + j, 2 * w, 1, Wt(1 if j == -4 else 2))
        if j > -3 and j % 2 == 0: a = px - w + 3 + (j * 5) % 7; L.box(a, py + j, max(0, w - 4), 1, Wt(3)); L.box(a + w + 1, py + j, max(0, w // 2 - 2), 1, Wt(3 if j else 4))
    for a, b, w, v in ((-5, -3, 4, 4), (-1, -4, 10, 5), (-3, -3, 13, 5), (0, -2, 5, 4), (7, -2, 5, 4), (10, -4, 2, 4)): L.box(x + a, py + b, w, 1, Wt(v))
    for a, b, w in ((-15, 1, 5), (-10, 3, 4), (14, 3, 5), (19, 0, 3)): L.box(px + a, py + b, w, 2, K(2)); L.box(px + a, py + b, w - 1, 1, K(5))
    for i in range(12): L.box(px + 15 + i, py - 1 + i // 6, 3, 2, Wt(2 + (i % 4 == 0)))
FALLS = (397, 259, 283)
def acre(Z):
    def fence(L, X, Y, d, t): x, y = (int(round(v)) for v in spot(X, Y)); L.box(x, y - 3, 1, 4, ix('white', 2, t)); L.dot(x, y - 3, ix('white', 4, t)); L.box(x + 1, y - 2, 3, 1, ix('white', 3, t)); L.box(x + 1, y, 3, 1, ix('grass', 1, t))
    def field(L, X, Y, d, t):                                                # ploughed in rows, pumpkins left lying in it
        x0, y0 = (int(round(v)) for v in spot(X, Y))
        for j in range(12):
            for i in range(31):
                a, b = x0 - 30 + i + (11 - j) // 2, y0 - 11 + j
                if L.fld[b, a] and not L.wet[b, a]: L.dot(a, b, ix('earth', 1 if (i - j // 3) % 5 == 0 else 3 if (i - j // 3) % 5 == 2 else 2, t))
        for i, (a, b) in enumerate(((-26, -9), (-19, -8), (-10, -9), (-24, -5), (-14, -5), (-6, -6), (-28, -1), (-20, -2), (-9, -2), (-3, -3))): L.box(x0 + a, y0 + b, 3, 2, ix('orange', 3, t)); L.dot(x0 + a, y0 + b, ix('orange', 5, t)); L.box(x0 + a, y0 + b + 2, 3, 1, ix('earth', 0, t)); L.dot(x0 + a + 1, y0 + b - 1, ix('grass', 2, t))
    def mound(L, X, Y, d, t):
        x, y = (int(round(v)) for v in spot(X, Y)); y += 2
        for i in range(-13, 14):
            hh = int(round(6 * np.cos(i / 13 * 1.5) ** .8))
            for j in range(hh): L.dot(x + i, y - j, ix('mead', 4 if j >= hh - 2 and i < 5 else 3 if i < 2 else 2, t))
        tone(L, (slice(y + 1, y + 2), slice(x - 10, x + 17)), -1); K = ix('ink', 0, t); y -= 5; L.box(x, y - 7, 1, 8, K); L.box(x - 2, y - 5, 5, 1, K); L.box(x - 1, y - 5, 2, 3, K); L.dot(x - 2, y - 4, K); L.box(x - 1, y - 8, 3, 1, K); L.dot(x, y - 9, K); L.dot(x - 1, y - 7, ix('straw', 4, t))
    for i in range(20):
        if i not in (12, 13): Z.append((CY - 316., 'draw', 232 + i * 4.1, 316., fence, 0, 0))
    Z += [(CY - 311., 'draw', 246, 311., field, 0, 0), (CY - 311., 'draw', 317, 311., mound, 0, 0), (CY - 285., 'tree', *spot(301, 285), 'gold', .95, 3), (CY - 286., 'tree', *spot(270, 286), 'orange', .8, 4), (CY - 309., 'tree', *spot(331, 309), 'bare', .9, 2)]

def bale(L, X, Y, d, t):
    x, y = (int(round(v)) for v in spot(X, Y)); w = 5 if d < 400 else 4 if d < 470 else 3; h = w - 1; L.shade(x + 1, y + 1, w, d); L.box(x - w // 2, y - h + 1, w, h, ix('straw', 3, t)); L.box(x - w // 2, y - h + 1, w, 1, ix('straw', 5, t)); L.box(x - w // 2 + w - 1, y - h + 1, 1, h, ix('straw', 1, t)); L.box(x - w // 2, y, w, 1, ix('straw', 2 if w < 4 else 1, t))
    if w > 3: L.dot(x - w // 2 + w - 2, y - h // 2, ix('straw', 1, t))
def sheep(L, X, Y, d, t):
    x, y = (int(round(v)) for v in spot(X, Y)); w = 4 if d < 430 else 3; f = -1 if hsh(X * 9, 4) < .5 else 1; L.shade(x + 1, y + 1, 3, d); L.box(x, y - 2, w, 2, ix('white', 4, t)); L.box(x, y - 1, w, 1, ix('white', 2, t)); L.dot(x + (w if f > 0 else -1), y - 2, ix('ink', 0)); L.dot(x, y, ix('ink', 0)); L.dot(x + w - 1, y, ix('ink', 0))
def lakeside(Z):
    def square(L, X, Y, d, t):
        x, y = (int(round(v)) for v in spot(X, Y))
        for j in range(-3, 4): w = int(15 * np.sqrt(1 - (j / 4) ** 2)); L.box(x - w, y + j, 2 * w, 1, ix('wstone', 2 if j % 2 else 3, t))
        L.box(x - 3, y - 1, 7, 2, ix('wstone', 1, t)); L.box(x - 3, y - 2, 7, 1, ix('wstone', 4, t)); L.box(x - 2, y - 1, 5, 1, ix('water', 4, t)); L.box(x, y - 6, 1, 5, ix('wstone', 3, t)); L.dot(x, y - 7, ix('water', 5, t)); L.dot(x - 1, y - 6, ix('water', 4, t)); L.dot(x + 1, y - 5, ix('water', 4, t))
    def isle(L, X, Y, d, t):
        x, y = (int(round(v)) for v in spot(X, Y)); n = noise(80, 1, 7, 2, 5, 2)[0]
        for j in range(-4, 4):
            w = int(19 * np.sqrt(max(0, 1 - (j / 4.4) ** 2))) + int(n[j + 40] * 3); L.box(x - w, y + j, 2 * w, 1, ix('mead' if j < 1 else 'rock', 4 if j < -1 else 3 if j < 2 else 1, t))
        for j in range(4, 12): w = int(16 * (1 - (j - 3) / 11) + n[j + 9] * 6) - (j % 3 == 0) * 3; L.box(x - w + 1, y + j, max(0, 2 * w - 1), 1, ix('water', 0 if j < 7 else 1, t))
        for a, b, k, h in ((-8, -2, 'fir', 17), (-2, -3, 'fir', 22), (6, -1, 'red', 5), (12, 0, 'gold', 4), (-13, 0, 'olive', 3), (2, 1, 'fir', 13)): L.stamp(firs(h, abs(a) % 5) if k == 'fir' else crown(h, abs(a) % 9), x + a, y + b, k, t, d, 0)
    def spire(L, X, Y, d, t):                                                # the drowned church: the water is high, so only the ball on its steeple shows, one bright dot, and a ring round it
        x, y = (int(round(v)) for v in spot(X, Y)); Wt = lambda v: ix('water', v, t)
        for k, (o, w) in enumerate(((-1, 3), (-1, 4), (-2, 5), (-2, 5), (-3, 7), (-3, 6), (-4, 8), (-3, 8), (-4, 9), (-3, 7))):     # what goes down from it, hardly darker than the water
            for i in range(w):
                q = L.a[y + 3 + k, x + o + i]; b = ix('water', 0, t)
                if (k + 1) % 4 and b < q <= b + 5: L.a[y + 3 + k, x + o + i] = q - 1
        for a, b, w, v in ((-3, 0, 2, 2), (3, 0, 2, 2), (-5, 1, 2, 2), (5, 1, 2, 2), (-3, 2, 3, 1), (1, 2, 4, 1), (-2, 1, 2, 5), (2, 1, 2, 5)): L.box(x + a, y + b, w, 1, Wt(v))
        L.box(x, y - 1, 2, 3, ix('slate', 1, t)); L.box(x, y - 1, 1, 2, ix('slate', 3, t)); L.box(x, y - 3, 2, 2, ix('gilt', 0, 0)); L.dot(x, y - 3, ix('cream', 0, 0)); L.dot(x + 1, y - 2, ix('straw', 3, 0))
    def ford(L, X, Y, d, t):                                                 # the road's own bridge over the river
        x = 521; ys = np.where(L.way[330:365, x] < 0)[0]; y = 330 + (int(ys.max()) if len(ys) else 16); V = lambda v: ix('via', v, 1)
        for i in range(-11, 12): h = 1 if abs(i) > 8 else 0; L.dot(x + i, y - 1 + h, V(5)); L.box(x + i, y + h, 1, 2, V(3 if i % 4 else 2)); L.box(x + i, y + 2, 1, 3 - (abs(i) > 9), V(2 if abs(i) > 4 else 0)); L.dot(x + i, y - 6 + h, V(4)); L.dot(x + i, y - 5 + h, V(2))
        L.box(x - 3, y + 4, 7, 2, ix('water', 1, 1))
    def dock(L, X, Y, d, t):
        x, y = (int(round(v)) for v in spot(X, Y))
        for i in range(17): L.box(x + i, y + i // 5, 1, 2, ix('wood', 4 if i % 3 else 2, t)); L.dot(x + i, y + 2 + i // 5, ix('wood', 1, t))
        for i in (4, 10, 16): L.box(x + i, y - 1 + i // 5, 1, 6, ix('wood', 1, t)); L.box(x + i, y + 5 + i // 5, 1, 2, ix('water', 1, t))
        L.box(x + 9, y + 8, 9, 1, ix('roofr', 2, t)); L.box(x + 8, y + 7, 11, 1, ix('white', 3, t)); L.box(x + 10, y + 9, 7, 1, ix('water', 1, t)); L.box(x + 12, y + 7, 3, 1, ix('wood', 1, t))
    def reeds(L, X, Y, d, t):
        x, y = (int(round(v)) for v in spot(X, Y))
        for i in range(-5, 6): hh = 2 + int(hsh(X, i) * 5); L.box(x + i, y - hh, 1, hh, ix('olive' if i % 3 else 'straw', 1 + (i % 2) + (hh > 4), t)); L.dot(x + i, y - hh, ix('straw', 3 if i % 3 else 1, t))
    Z += [(CY - 349., 'draw', 430, 350., square, 0, 0), (CY - 456., 'draw', 562, 456., isle, 0, 0), (CY - 449., 'draw', 520, 449., spire, 0, 0), (CY - 345., 'draw', 497, 345., ford, 0, 0), (CY - 424., 'draw', 470, 425., dock, 0, 0)]
    for X, Y in ((449, 444), (441, 456), (447, 468), (452, 471), (470, 476), (478, 485), (497, 493), (522, 488), (547, 490), (571, 480), (594, 482), (612, 471), (607, 455), (600, 423), (559, 419)): Z.append((CY - Y - .5, 'draw', float(X), Y + .5, reeds, 0, 0))

# ---------------------------------------------------------------- the bridge and the tunnel
RAIL = 245                                                                    # the rails' own line in the picture; the bridge's coping lies one dot over it
MOUTH = 615                                                                   # here the near side of the portal begins: the train goes in behind it
def bridge(L):
    """tall piers on the ground they stand on, round arches, each stone course broken; the inner side of an arch shows the light only right of the middle"""
    V = lambda v, t=2: ix('via', v, t); d = CY - PORT[1]; q = rng(8); y, x = np.mgrid[0:H, 0:W]; foot = [spot(CX + (a - 449.5) * d / F, PORT[1])[1] for a in range(W)]; X1 = 578; streak = noise(W, H, 5, 40, 17, 1)
    for a in range(170, X1 + 2):
        k = (X1 - a + 20) % 40 - 20; ap = abs(k); base = max(int(foot[a]) + 1, 266 if a > 540 else 0); right = a > 450                     # k: how far left of a pier's middle
        for b in range(RAIL - 1, min(base, 330)):
            if L.D[b, a] < d - 6 and not (a > 500 and b < 258): continue
            hw = 4.6 + (b > 292) * .5 + (b - 268) * .02 if b > 268 else 20 - np.sqrt(max(0, 15.4 ** 2 - (268 - b) ** 2)) if b > 252 else 99
            t = 2
            if ap > hw:
                m = k < 0 if right else k > 0                               # the thickness of the pier or the arch, seen through the opening
                if (right and k < 0 or not right and k > 0) and False: pass
                near = ap - hw
                if near < 2.6 and ((k > 0) == right): L.dot(a, b, V(4 if right and b > 262 else 2 if right else 1)); L.O[b, a] = d
                elif b < 256 and near < 2: L.dot(a, b, V(1)); L.O[b, a] = d
                continue
            v = 3
            if b > 252:
                if k > hw - 1.6: v = 4
                elif k < -hw + 2.4: v = 1 if k < -hw + 1.2 else 2
                if b < 269 and hw - ap < 2: v = 4 if (a + b * 2) % 5 else 2                    # the ring of the arch, stone by stone
                if b in (268, 269): v = 4 if b == 268 else 1
            if (b - 1) % 5 == 0 and (a * 7 + b * 3) % 11 > 2 and v > 1 and b > 253: v -= 1
            if streak[b, a] > .80 and 251 < b < 280 and v > 2: v -= 1
            if b == RAIL - 1: v = 5
            elif b == RAIL: v = 4
            elif b == RAIL + 4: v = 4 if a % 4 < 2 else 1
            elif b == RAIL + 5: v = 1
            if b > base - 4 and q.rand() < .7: L.dot(a, b, ix('olive', 1 + (q.rand() < .5), t)); L.O[b, a] = d; continue
            L.dot(a, b, V(v)); L.O[b, a] = d
    portal(L)
def portal(L):
    """the line goes into the mountain: a shelf of its own ground comes out of the slope to meet the bridge, and in the rock at its end stands one plain round arch of
    stone, turned a little toward the bridge, with a low wall on either side"""
    V = lambda v, t=2: ix('via', v, t); K = lambda v, t=2: ix('rock', v, t); q = rng(3); cut = noise(W, H, 9, 6, 23, 2)
    def put(x, y, v): L.dot(x, y, v); L.O[y, x] = 600.
    for x in range(579, 622):                                                # the bridge's own wall and coping go on over the rock, up to the arch and under it
        bot = int(271 - (x - 579) * .42 + cut[262, x] * 5)
        for y in range(RAIL - 1, bot):
            v = 5 if y == RAIL - 1 else 4 if y == RAIL or y == RAIL + 4 and x % 4 < 2 else 1 if y in (RAIL + 4, RAIL + 5) else 2 if (y - 1) % 5 == 0 and (x * 7 + y * 3) % 11 > 2 or (x + (y // 5) * 4) % 9 == 0 and y > RAIL + 5 else 3
            put(x, y, V(v))
        put(x, bot, K(0)); put(x, bot + 1, K(4 if x % 6 < 4 else 2))
    for x in range(592, 624):                                                # the arch: a ring of stones with the dark in it
        o = int(round((x - 606) * .12)); xc = (x - 607) / 8.4
        for y in range(214 + o, RAIL - 1):
            Y = y - o; d = np.hypot(xc * 8.4, min(Y, 232) - 232) if Y < 232 else abs(x - 607); r = d / 8.9
            if r < 1:                                                       # inside: the far wall catches a little light, then nothing
                e = (x - 598) + (Y < 228) * 2; put(x, y, V(2) if e < 2 else V(1) if e < 5 and (Y % 4 or e < 3) else ix('via', 0, 0) if e < 8 else ix('ink', 0))
            elif d < 13:
                k = int((np.arctan2(232 - Y, x - 607) * 4.6) + 20) if Y < 232 else 40 + (Y - 232) // 4; v = 4 if k % 2 else 3
                if x > 612: v -= 1
                if d > 12: v = 4 if x < 606 or Y < 224 and x < 612 else 1
                put(x, y, V(v + (abs(x - 607) < 2 and Y < 224)))
            elif d < 14.2: put(x, y, K(0 if x > 604 else 1))                  # the rock's own edge round it
    for x in range(598, MOUTH): put(x, RAIL - 1, V(5 if x < 602 else 3 if x < 606 else 2 if x < 610 else 1)); put(x, RAIL, V(4 if x < 606 else 2 if x < 611 else 1))
    for x in range(620, 640):                                                # the low wall on the near side goes down in steps and ends among fallen stones
        k = x - 620; t0 = 235 + k // 5 * 3; bot = 251 - k // 7
        for y in range(t0, bot): j = y - t0; put(x, y, V(5 if j == 0 else 4 if j == 1 else 1 if j == 2 else 2 if j % 4 == 0 or (x + j // 4 * 4) % 7 == 0 else 3 - (k > 14)))
        put(x, t0 - 1, K(1)); put(x, bot, K(0))
    for x, y, w, h in ((637, 251, 7, 5), (643, 253, 5, 3), (632, 254, 6, 4), (641, 247, 4, 3)): L.box(x, y - h, w, h, K(3)); L.box(x, y - h, w - 1, 1, K(5)); L.box(x + w - 2, y - h + 1, 2, h - 1, K(1)); L.box(x + 1, y, w, 1, K(0)); L.O[y - h:y + 1, x:x + w] = 600.
    for i in range(30):                                                      # the wood comes down to it on both sides and over it; thorn and fallen stone under the shelf
        x, y = ((580 + q.randint(0, 60), 0), (574 + q.randint(0, 70), 1))[i % 2]; a = q.randint(1, 4)
        if y: yy = int(268 + (x - 574) * .05 + q.rand() * 9); a += 1
        else: yy = 212 - int(6 * np.cos((x - 607) / 22)) + (abs(x - 607) > 14) * int((abs(x - 607) - 14) * .9) - q.randint(0, 5)
        if y and i % 4 == 1: w = q.randint(3, 7); L.box(x, yy - w // 2, w, w // 2 + 1, K(2)); L.box(x, yy - w // 2, w - 1, 1, K(5)); L.box(x, yy + 1, w, 1, K(0))
        else: L.stamp(crown(a, i % 9), x, yy + a, ('olive', 'olive', 'orange', 'fir', 'gold')[i % 5], 2, None, 0, shadow=False)
    for x, y, h in ((570, 241, 15), (575, 239, 19), (581, 241, 13), (586, 236, 10), (612, 207, 10), (617, 209, 15), (623, 211, 18), (629, 215, 13), (646, 246, 17), (651, 250, 12)): L.stamp(firs(h, h % 5), x, y, 'fir', 2, None, 0, shadow=False, cap=4)
def bridge_front(L):
    """what the train runs behind: the coping, whatever stands nearer than the line, and the near side of the portal"""
    f = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; near = (np.minimum(L.O, L.D) < CY - PORT[1] - 9) & (y > 210) & (y < 262); deck = (y >= RAIL - 1) & (y <= RAIL + 5) & (x > 160) & (x < 624); m = (near & ((x < 560) | (x >= MOUTH) & (x < 690))) | deck; f.a = np.where(m, L.a, 0); return f

# ---------------------------------------------------------------- the sky and the far hills
SK = dict(sky='#46608a #5a769b #728ead #8fa6ba #aebcc3 #cbcfc4 #e4dcc1 #f6e8c0', cloud='#4c5272 #636a88 #8186a0 #a6a7b4 #cbc5c2 #eadccb #fdf3dc', ra='#66799a #788ba5 #8d9eb1 #a7b4bb #c4cac3', rb='#7189a4 #8399af #99abbb #b2c0c5 #cdd3ca', rc='#8aa2ba #9ab0c2 #acbeca #bfcbcd #d3d8cf')
SI, _n = {}, 1
for _k, _c in SK.items(): SI[_k] = _n; _n += len(_c.split())
def sky_lut():
    t = np.zeros((_n, 4), np.uint8); i = 1
    for c in SK.values():
        for q in c.split(): t[i] = hx(q) + (255,); i += 1
    return t
def heap(lay, cx, cy, w, h, seed, dark=0):
    """a cloud: heaps on a level foot, the upper left of each in the light, the foot of all of them in shade"""
    q = rng(seed); n = int(10 + w / 13); L = []
    for i in range(n): u = (i + q.rand()) / n * 2 - 1; r = h * (.30 + .34 * (1 - u * u) * q.uniform(.6, 1.1)); L.append((cx + u * w * .5, cy - r * .5 - (1 - u * u) * h * .55 * q.rand(), r * 1.5, r))
    L.sort(key=lambda b: b[1]); y, x = np.mgrid[0:H, 0:W]; own = np.full((H, W), -1); T = np.zeros((H, W)); j = noise(W, H, 9, 6, seed + 1, 2) - .5
    for i, (a, b, rx, ry) in enumerate(L):
        ya, yb, xa, xb = max(0, int(b - ry - 3)), min(H, int(b + ry + 4)), max(0, int(a - rx - 3)), min(W, int(a + rx + 4)); s = np.s_[ya:yb, xa:xb]; ex, ey = (x[s] - a) / rx, (y[s] - b) / ry; m = (ex * ex + ey * ey + j[s] * .5 < 1) & (y[s] < cy + j[s] * 6); own[s][m] = i; T[s][m] = (-ex * .45 - ey * .75)[m]
    m = own >= 0; g = (cy - y) / h; t = T * .62 + (g - .42) * .95 + j * .25 - dark * .26; v = np.digitize(t, (-.44, -.20, .04, .30, .56, .80)); lay.put(m, SI['cloud'] + sweep(np.where(m, v, 0), 10)); 
def torn(lay, cx, cy, w, h, seed, dark=0, lean=0.):
    """a cloud the wind has been at: it lies slanting, open in places, thick in one end and drawn out to rags at the other; the light on its upper left edges"""
    y, x = np.mgrid[0:H, 0:W].astype(float); u, v = (x - cx) / (w * .5), (y - cy + (x - cx) * lean) / (h * .5); n = noise(W, H, 64, 20, seed, 4); b = 1 - np.abs(noise(W, H, 44, 20, seed + 2, 3) * 2 - 1); f = 1 - u * u * (.8 + .5 * u) - v * v * (1.5 + (v > .2) * 1.6) + (n - .5) * 2.1 + (b - .6) * .7 - .28 - 7 * np.clip(np.abs(u) - .82, 0, 1) ** 1.3 - 5 * np.clip(np.abs(v) - 1.0, 0, 1)
    m = nd.binary_opening((f > 0) & (np.abs(u) < 1.25) & (np.abs(v) < 1.5), np.ones((2, 5))); g = nd.gaussian_filter(np.clip(f, 0, .9), 2.2); g2 = nd.gaussian_filter(np.clip(f, 0, .9), 7); z = (nd.shift(g, (-3, -3), order=1) - nd.shift(g, (3, 3), order=1)) * 1.3 + (nd.shift(g2, (-7, -5), order=1) - nd.shift(g2, (7, 5), order=1)) * 1.7 - v * .22 - dark * .2 + .10
    lay.put(m, SI['cloud'] + sweep(np.where(m, np.digitize(z, (-.62, -.34, -.10, .14, .36, .62)), 0), 12))
def sky():
    lay = Lay(W, H); y, x = np.mgrid[0:H, 0:W]; v = np.clip(y / 214, 0, 1) ** 1.25 - (np.abs(x - 330) / 900) ** 1.5 * .55 + (noise(W, H, 260, 9, 4, 2) - .5) * .09; lay.put(y >= 0, SI['sky'] + sweep(np.clip((v * 8.3).astype(int), 0, 7), 60))
    for f, a in ((heap, (800, 70, 380, 92, 3, 1.2)), (torn, (150, 62, 400, 74, 8, 0, -.12)), (heap, (606, 98, 210, 88, 5, .8)), (torn, (420, 92, 330, 46, 15, .2, .08)), (heap, (880, 140, 240, 52, 11, 1.0)), (heap, (330, 146, 120, 22, 13, -.3)), (heap, (560, 146, 190, 26, 17, .3)), (heap, (60, 140, 230, 40, 19, .1))): f(lay, *a)
    r = rng(5)
    for cx, cy, w, h in ((170, 166, 220, 5), (380, 172, 170, 4), (560, 170, 200, 5), (300, 182, 120, 3), (470, 186, 110, 3), (90, 180, 140, 4)):
        tp = np.floor(np.repeat(r.uniform(.4, 1, w // 14 + 1), 14)[:w] * np.clip(1 - np.abs(np.arange(w) / (w - 1) * 2 - 1) ** 2.4, 0, 1) * h).astype(int)
        for i in range(w):
            for f in range(tp[i]): lay.dot(cx - w // 2 + i, cy - f, SI['cloud'] + (4 if f < 1 else 6 if f == tp[i] - 1 else 5))
    return lay
def range_():
    """the hills beyond: three depths of them, their ridges lit on the left; the way out of the valley lies open left of the middle, and the light comes through it"""
    gw, gh, k = 1000, 420, 4; y, x = np.mgrid[0:gh, 0:gw].astype(float); X, Y = x * k - 1600, y * k - 1720; cr = 1 - np.abs(noise(gw, gh, 70, 46, 12, 5) * 2 - 1); n = noise(gw, gh, 130, 90, 14, 3); d = CY - Y; sx = 450 + (X - CX) * F / d
    sx2 = sx + (noise(gw, gh, 40, 60, 77, 3) - .5) * 120; gate = 1 - .97 * np.exp(-(np.abs(sx2 - 384 - (d - 900) * .02) / 100) ** 2.2); h = (cr ** 1.5 * 190 + n * 96) * (.55 + (d - 860) / 1650 * 1.25) * gate * (.85 + .5 * np.exp(-((sx - 130) / 150) ** 2)) * sm((d - 870) / 160) + 12 * sm((d - 860) / 60) + (1 - gate) * sm((d - 1300) / 500) * np.clip(noise(gw, gh, 38, 60, 78, 3) - .34, 0, 1) * 84
    f = lambda a, b: nd.map_coordinates(h, [(np.asarray(b) + 1720) / k, (np.asarray(a) + 1600) / k], order=1, mode='nearest')
    D, PX, PY = look(None, 862, 2460, 2.5, f); ok = ~np.isnan(D); PX, PY, D = np.where(ok, PX, 0), np.where(ok, PY, 0), np.where(ok, D, 3000); gy, gx = np.gradient(h, k); s = f(PX, PY) * 0 + nd.map_coordinates(gx, [(PY + 1720) / k, (PX + 1600) / k], order=1, mode='nearest'); s2 = nd.map_coordinates(gy, [(PY + 1720) / k, (PX + 1600) / k], order=1, mode='nearest')
    lam = (.66 * s + .26 * s2 + .7) / np.sqrt(1 + s * s + s2 * s2); lam = nd.uniform_filter(lam, (3, 5)); lay = Lay(W, H); lam = lam + (np.kron(rng(2).rand(H // 2, W // 2), np.ones((2, 2))) - .5) * .05 * (D < 1700); v = np.zeros((H, W), int)
    for a, b in ((860, 1240), (1240, 1700), (1700, 2600)):
        m = ok & (D >= a) & (D < b)
        if m.any(): v[m] = np.digitize(lam[m], np.percentile(lam[m], (16, 42, 70, 90)))
    v = sweep(v, 10)
    yy = np.arange(H)[:, None]; mat = np.where(D < 1240, SI['ra'], np.where(D < 1700, SI['rb'], SI['rc'])); lay.a = np.where(ok, mat + v, 0); low = (yy > 300); lay.a = np.where(low, SI['ra'] + 1, lay.a)
    q = rng(9)                                                               # the wood along the nearest ridge
    e = ok & ~np.roll(ok, 1, 0)
    for b in range(0, W):
        ys = np.where(e[:, b])[0]
        if len(ys) and D[ys[0], b] < 1300 and q.rand() < .55: hh = q.randint(1, 4); lay.box(b, ys[0] - hh, 1, hh, SI['ra'] + 1)
    lay.a = np.roll(lay.a, 23, 0); lay.a[:23] = 0; return lay

# ---------------------------------------------------------------- this side: the wood on the slope under the fence, the edge, the gravel and the road, the boughs overhead
def slope():
    """the tops of the wood that goes down from the edge. Behind the one who looks it lies low and quiet"""
    L = Land(); q = rng(17); y, x = np.mgrid[0:H, 0:W]; L.a = np.where(y > 476 + (noise(W, 1, 40, 2, 3)[0] * 8).astype(int)[None], ix('fir', 1), 0); Z = []
    for row, (yb, r0, r1, st) in enumerate(((474, 7, 11, 12), (490, 11, 16, 17), (512, 14, 20, 22), (540, 16, 22, 26), (570, 16, 22, 26))):
        X = -10 + q.rand() * 10
        while X < W + 12:
            calm = 428 < X < 490; r = q.randint(r0, r1); low = (16 if row < 2 else 8) if calm else 0; Z.append((yb + q.randint(-6, 7) + low - (12 * (abs(X - 450) / 450) ** 1.5 if row < 3 else 0), X, r - (4 if calm and row < 2 else 0), q.rand(), q.randint(99), calm)); X += st * (.7 + q.rand() * .6)
    for yb, X, r, a, sd, calm in sorted(Z):
        if a < .30 and not calm: L.stamp(firs(int(r * 2.9), sd % 5), X, yb + 3, 'fir', 0, None, 0, shadow=False, cap=4)
        else: L.stamp(crown(max(5, r), sd % 9), X, yb, ('olive', 'olive', 'olive')[sd % 3] if calm else ('orange', 'red', 'gold', 'olive', 'orange', 'gold')[sd % 6], 0, None, -1 if sd % 3 == 0 else 0, shadow=False)
    return L
def tuft(L, x, y, h, seed, mat='grass', lift=0):
    q = rng(seed); n = 4 + h // 2 + q.randint(0, 3); L.box(x - n // 2, y - 1, n, 2, ix(mat, 1 + lift))
    for i in range(n):
        dx = i - n // 2; u = dx / (n / 2); hh = max(2, int(h * (1 - abs(u) * .5)) + q.randint(0, 2))
        for k in range(hh): f = k / hh; L.dot(x + dx + int(round(u * f * f * h * .5)), y - k, ix(mat, (1 if f < .3 else 2 if f < .62 or i % 2 and u < .2 else 3 if f < .86 or u > .2 else 4) + lift))
def leaf(L, x, y, seed):
    m = ('orange', 'red', 'gold', 'orange')[seed % 4]; L.box(x, y, 2 + seed % 2, 1, ix(m, 3)); L.dot(x + seed % 2, y - 1, ix(m, 4)); L.box(x, y + 1, 2 + seed % 2, 1, ix('earth', 0)) if seed % 3 == 0 else None
POSTS = [12, 71, 118, 177, 222, 285, 327, 384, 432, 484, 527, 591, 676, 722, 787, 838, 884]     # no two steps alike; she stands between 432 and 484
TALL = (18, 17, 20, 16, 18, 19, 17); LEAN = {3: -3, 10: 6, 14: 2}; GAP = 11     # one leans far over; after the twelfth the cable lies in the grass and a post is gone
def near():
    """the wet grass at the edge with its cable fence, the gravel of the pull-off with the sky lying in its ruts, the road"""
    L = Land(); y, x = np.mgrid[0:H, 0:W]; X = np.arange(W); g = lambda a, sd: noise(W, 1, a, 2, sd, 2)[0] - .5; ed = np.round(456 + g(70, 4) * 10).astype(int); gv = np.round(482 + g(44, 3) * 11 + np.maximum(0, np.abs(X - 420) - 330) * .3).astype(int); rd = np.round(556 + g(30, 13) * 4).astype(int)
    m = y >= ed[x]; n = noise(W, H, 40, 9, 2, 2); L.put(m, ix('grass', sweep(np.where(n > .70, 3, np.where(n > .32, 2, 1)), 30))); L.put(m & (y < ed[x] + 2), ix('grass', 4)); L.put(m & (n < .16), ix('earth', 2))
    # the gravel: broad wet and dry pieces, two ruts along it
    gm = y >= gv[x]; n = noise(W, H, 80, 11, 12, 3); rut = np.minimum(np.abs(y - 511 - 3 * np.sin(x / 90.)), np.abs(y - 538 - 2 * np.sin(x / 70.))); v = np.where(n > .76, 4, np.where(n > .44, 3, 2)); v = np.where(rut < 4, np.maximum(1, v - 1), v); L.put(gm, ix('stub', 0)); L.put(gm, np.where(sweep(v, 30) >= 3, ix('road', sweep(v, 30) - 2), ix('earth', sweep(v, 30) + 2)))
    L.put(gm & (y < gv[x] + 2), ix('earth', 2)); d = noise(W, H, 88, 9, 22, 2) + np.where(rut < 5, .10, -.04); mid = (y > gv[x] + 9) & (y < rd[x] - 3); K = np.ones((4, 11)); K[0, 0] = K[0, -1] = K[-1, 0] = K[-1, -1] = 0; pm = nd.binary_opening((d > .80) & mid, K)
    pm &= noise(W, H, 13, 3, 24, 2) + np.clip(nd.distance_transform_edt(pm) - 1, 0, 3) * .4 > .34; pm = nd.binary_opening(pm, np.ones((2, 5))); rim = nd.binary_dilation(pm, np.array([[0, 0, 0, 0, 0, 0, 0], [0, 1, 1, 1, 1, 1, 0], [1] * 7])) & gm; L.put(rim, ix('earth', 3)); s2 = noise(W, H, 60, 5, 32, 2); L.put(pm, ix('water', np.where(s2 > .72, 5, np.where(s2 > .44, 4, np.where(s2 > .2, 3, 2))))); L.put(pm & ~np.roll(pm, 1, 0), ix('water', 1)); L.put(rim & np.roll(pm, 1, 0) & ~pm, ix('road', 3))
    r = rng(6); drift = noise(W, H, 34, 9, 91, 2)
    for i in range(900):                                                    # pebbles: a lit top and a shade under it, in drifts
        a, b = r.randint(0, W), r.randint(470, 556)
        if not gm[b, a] or rim[max(0, b - 2):b + 3, max(0, a - 4):a + 5].any() or b > rd[a] - 2 or drift[b, a] < .6: continue
        w = r.randint(2, 6); hh = 1 + (w > 3); mt = 'rock' if r.rand() < .6 else 'road'; L.box(a, b, w, 1, ix('earth', 1)); L.box(a, b - hh, w, hh, ix(mt, 2)); L.box(a, b - hh, w - 1, 1, ix(mt, 5 if mt == 'rock' else 3))
    # the road: wet tar, the sky in it as long level pieces
    tm = y >= rd[x]; n = noise(W, H, 90, 8, 41, 2); n2 = noise(W, H, 30, 3, 42, 1); L.put(tm, ix('tar', sweep(np.where(n > .84, 2, np.where(n + n2 * .2 > .5, 1, 0)), 40))); L.put(tm & (n > .93), ix('tar', 3)); L.put(tm & (y < rd[x] + 2), ix('earth', 0)); ln = tm & (np.abs(y - 602) < 2) & (x % 64 < 40) & (n2 > .12); L.put(ln, ix('straw', 4)); L.put(tm & (y == 604) & (x % 64 < 40), ix('straw', 2))
    T = [(int(ed[a] + 1 + r.randint(0, 28)), a, i) for i, a in enumerate(r.randint(2, W - 2, 250))] + [(int(gv[a] + r.randint(0, 4)), a, i + 900) for i, a in enumerate(r.randint(2, W - 2, 130))] + [(int(ed[min(W - 1, a)]) + 13, a, -1 - k) for k, a in enumerate(POSTS)]
    top = lambda k: (POSTS[k] + LEAN.get(k, 0), ed[min(W - 1, POSTS[k])] + 13 - TALL[k % len(TALL)] + 5)
    def wire(x0, y0, x1, y1, sag):                                           # one thin line; it catches the light only in the middle of its sag
        n = int(x1 - x0)
        for k in range(n): f = k / n; L.dot(int(x0 + k), int(round(y0 + (y1 - y0) * f + np.sin(f * 3.14) * sag)), ix('slate', 4 if .3 < f < .62 else 3))
    for k in range(len(POSTS) - 1):
        (x0, y0), (x1, y1) = top(k), top(k + 1)
        if k == GAP: wire(x0, y0, x0 + 13, ed[x0 + 13] + 7, 1); wire(x0 + 13, ed[x0 + 13] + 7, x0 + 34, ed[x0 + 34] + 10, -1); wire(x1 - 9, ed[x1 - 9] + 9, x1, y1, -2)       # here it is down
        else: wire(x0, y0, x1, y1, 1.5 + (x1 - x0) * .03)
    for yy, a, i in sorted(T):
        if i < 0:                                                            # a post: old square timber, a band of red glass, grass round its foot
            k = -1 - i; tall, lean, thick = TALL[k % len(TALL)], LEAN.get(k, k % 3 - 1 if k % 4 else 0), 2 if k % 5 == 2 else 3
            for j in range(tall + 1):
                o = a + int(round(lean * j / tall)); y_ = yy - j; w = thick * 2 + 1
                if j > tall - 2: L.box(o - thick, y_, w, 1, ix('wood', 4 if k % 3 else 3)); L.box(o + 1, y_, thick, 1, ix('wood', 3 if k % 3 else 2)); continue
                L.box(o - thick, y_, w, 1, ix('wood', 0)); L.box(o - thick + 1, y_, w - 2, 1, ix('wood', 2)); L.dot(o - thick + 1, y_, ix('wood', 4 if (j + k) % 7 else 3)); L.dot(o - thick + 2, y_, ix('wood', 3)); L.dot(o + thick - 1, y_, ix('wood', 1))
                if k % 4 != 1 and tall - 9 < j < tall - 4: L.box(o - thick + 1, y_, w - 3, 1, ix('roofr', 3 if j < tall - 5 else 4))
            L.box(a - 2, yy - 2, 5, 3, ix('grass', 2)); tuft(L, a - 4, yy + 2, 6, a); tuft(L, a + 4, yy + 2, 4 + k % 3, a + 7)
        else: tuft(L, a, yy, 4 + i % 6, i, 'olive' if i % 9 == 0 else 'grass', 0)
    for i in range(210):
        a, b = r.randint(0, W - 4), int(462 + r.rand() ** 1.6 * 170)
        if noise_hit(a, b): leaf(L, a, b, i)
    for i in range(34):                                                      # late asters in the grass, in threes
        a = r.randint(0, W - 12); b = int(ed[a] + 6 + r.randint(0, 18))
        for k in range(3): L.dot(a + k * 3 + (k == 1), b - k % 2 * 2, ix('roofp', 4)); L.dot(a + k * 3 + (k == 1), b - k % 2 * 2 + 1, ix('grass', 1))
    L.a[:, :] = np.where(y >= np.minimum(ed[x] - 22, 640), L.a, 0); return L
_NH = None
def noise_hit(a, b):
    global _NH
    if _NH is None: _NH = noise(W, H, 60, 12, 93, 2)
    return _NH[b, a] > .5
def boughs():
    """a maple's boughs, close, over both top corners: dark wood, the leaves in heaps, lit on top. They slide the most"""
    L = Land(); L.a = np.zeros((340, W), np.int32); L.h = 340; B = []
    wood = []
    def bough(side, x, y, a, l, w, s, low=False):
        g = rng(s); a0 = a
        for i in range(int(l)):
            e = max(1, int(round(w * (1 - i / l * .82)))); X = x if side > 0 else W - 1 - x; wood.append((X, y, e, hsh(s, i // 11) < (.62 if low else .3))); x += np.cos(a); y += np.sin(a); a += (g.rand() - .5) * .16 + (a0 - a) * .06
            if w > 1.4 and i > l * .2 and g.rand() > .955: k = g.choice([-.75, .6]); bough(side, x, y, a + k, l * (1 - i / l) * .42 + 9, w * .45, s * 5 + i)
            if i % 13 == 6 and i > l * (.42 if low else .3): B.append((side, x + g.randint(-3, 4), y + (g.choice([-7, 7]) if low else 2 + g.rand() * 5), int(5 + g.rand() * 4) if low else int(8 + g.rand() * 4), s * 13 + i))
        B.append((side, x, y + 2, int(6 + w), s * 13 + 1))
    def draw(m):
        for X, y, e, over in wood:
            if m and not over: continue
            L.box(X, y, 1, e, ix('wood', 1)); L.dot(X, y, ix('wood', 4 if e > 3 else 3)); L.dot(X, y + 1, ix('wood', 2)) if e > 3 else None; L.dot(X, y + e - 1, ix('wood', 0)) if e > 1 else None
    bough(1, -4, 92, .10, 214, 7, 2); bough(1, -4, 134, .125, 244, 9, 3, True); bough(-1, -4, 90, .10, 160, 6, 31); bough(-1, -4, 141, .13, 188, 8, 32, True)     # the low one on each side is seen from its thick end to its tip when the picture comes to rest
    draw(0)
    for side, x, y, rad, s in sorted(B, key=lambda t: t[2]):
        a = crown(max(5, rad), s % 9); a = a[:-(int(max(5, rad) * .42) + 1)]; a = np.where(a >= 10, -1, a); xx = x if side > 0 else W - 1 - x; h, w = a.shape; x0, y0 = int(xx) - w // 2, int(y) - h // 2; ya, yb, xa, xb = max(0, y0), min(340, y0 + h), max(0, x0), min(W, x0 + w)
        if ya >= yb or xa >= xb: continue
        q = a[ya - y0:yb - y0, xa - x0:xb - x0]; m = q >= 0; L.a[ya:yb, xa:xb][m] = ix('red' if s % 5 < 2 else 'orange', np.maximum(0, q - (s % 3 == 0)), 0)[m]
        g = rng(s)
        for _ in range(rad): c, b = int(xx + (g.rand() - .5) * rad * 2.4), int(y + (g.rand() - .2) * rad * 1.5); m_ = 'red' if s % 5 < 2 else 'orange'; L.box(c - 1, b, 3, 1, ix(m_, 3)); L.dot(c, b - 1, ix(m_, 4)); L.dot(c, b + 1, ix(m_, 2))
    draw(1); return L
def thin(a, t, most=250):
    """a picture's colours brought down to what one indexed file holds: the two that look most alike become one, the rarer goes into the commoner"""
    u, n = np.unique(a[a > 0], return_counts=True); c = t[u, :3].astype(float); key = {}
    for i, q in enumerate(map(tuple, t[u, :3])): key.setdefault(q, []).append(i)
    if len(key) <= most: return t
    P = np.array(list(key), float); w = np.array([n[v].sum() for v in key.values()], float); G = [list(v) for v in key.values()]; D = ((P[:, None] - P[None]) ** 2 * [.3, .55, .15]).sum(-1); D = D * np.minimum(w[:, None], w[None]) ** .35; np.fill_diagonal(D, 1e18); live = len(P)
    while live > most:
        i, j = np.unravel_index(D.argmin(), D.shape); i, j = (i, j) if w[i] >= w[j] else (j, i); G[i] += G[j]; G[j] = []; w[i] += w[j]; D[j, :] = D[:, j] = 1e18; d = ((P - P[i]) ** 2 * [.3, .55, .15]).sum(-1) * np.minimum(w, w[i]) ** .35; ok = D[i] < 1e17; D[i, ok] = D[ok, i] = d[ok]; live -= 1
    t = t.copy()
    for p, g in zip(P, G): t[u[g], :3] = p
    return t
def parts():
    L = land(); a, b = lut(), sky_lut(); v = bridge_front(L); c = thin(L.a, a); return [('valley_sky', sky(), b), ('valley_range', range_(), b), ('valley_land', L, c), ('valley_via', v, c), ('valley_slope', slope(), a), ('valley_near', near(), a), ('valley_boughs', boughs(), a)]
REST = (470, 327)                                                             # where the camera comes to rest; every layer lies in register there
BOUGH_Y = 30                                                                  # the boughs' own picture lies this far down
def save(im, path):
    """an indexed picture: its own colours, nothing in between"""
    a = np.asarray(im); cols, k = np.unique(a.reshape(-1, 4), axis=0, return_inverse=True); assert len(cols) <= 256, (path, len(cols)); p = Image.new('P', im.size); p.frombytes(k.astype(np.uint8).tobytes()); p.putpalette([int(v) for c in cols for v in c[:3]]); p.save(path, optimize=True, transparency=bytes(int(c[3]) for c in cols)); print(os.path.basename(path), im.size, len(cols), 'colours', os.path.getsize(path))
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); o = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    for n, lay, t in parts(): im = lay.rgba(t); save(im, f'{out}/{n}.png'); o.alpha_composite(im, (0, BOUGH_Y if n == 'valley_boughs' else 0))
    o.convert('RGB').save(f'{out}/valley.png'); q = o.convert('RGB').crop((150, REST[1] - 153, 790, REST[1] + 153)); q.save(f'{out}/desktop_1x.png'); q.resize((1280, 612), Image.NEAREST).save(f'{out}/desktop_2x.png'); o.convert('RGB').crop((275, REST[1] - 261, 665, REST[1] + 262)).save(f'{out}/phone_1x.png'); o.convert('RGB').crop((48, REST[1] - 164, 892, REST[1] + 164)).save(f'{out}/phone_side_1x.png')
