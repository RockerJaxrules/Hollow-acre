"""The close-ups that move (decisions 202, 203): python3 -I closeup.py install <spr/v3/cut>   or   sheet <out.png>
One picture pixel is one pixel of the game's sprites. Each thing that moves is a strip of drawn frames; src/close3.js plays them.
  back_shut   the back door in the night, from your bed (cutpic.py, without anybody), and Max before it: max_door.png, MAX_N frames
  back_dawn   the same door open at first light (cutpic.py), and in it the whole of the Hollow: hollow_coat.png (the coat, the hands, the stick legs: hem and fingers move),
              hollow_far.png (the back of its head, and how it begins to come round)
  back_near   the same, near to (door_near): hollow_collar.png, hollow_head.png (the head coming round on its stick), hollow_cand.png (the candle in it: 1, 2, 3)
  at_wheel    the drive in: the car from the side, near to, with a hole where its window is (drive_*.png); who sits in it is the player's own sheet
  seat_card   the seat beside you, bare, and the card that lies on it (seat_*.png)
  hollow_post the scarecrow on the hill as the farmhouse window sees it at dawn"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutpic as C
import hollow_near as Hn
from PIL import Image, ImageDraw
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
ramp = lambda s: [hx(q) for q in s.split()]
# ================= Max, near to, by night: white fur in moonlight, cream ears, the bandana whose red flowers go gold after dark (creatures3.js)
FUR = ramp('161a2a 2a3048 444c68 666f8c 8d96ae b6bdcb dde2e6'); EAR = ramp('17151f 2b2733 463f4a 675c62 8d7f7c b3a290 d2c3a6'); BAN = ramp('1a2018 2e3a26 4a5a34 6e7f48 98a860'); GOLD = ramp('7a5a24 c89a40 f0d080')
NOSE, EYE, GL = hx('0a0810'), hx('0c0a12'), hx('dfe6ee'); GUM, TOOTH = hx('3a2230'), hx('e2e6e6')
MW, MH, MX, MY = 176, 112, 88, 102      # a frame, and where his middle stands on the floor in it
class Pic:
    def __init__(s): s.a = np.zeros((MH, MW, 4), np.uint8)
    def px(s, x, y, c):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < MW and 0 <= y < MH: s.a[y, x] = tuple(c) + (255,)
def lum(u, v, tone=0):
    """the light on a round place: the moon from the upper left, and from the right, low, the strip under the door"""
    z = np.sqrt(max(0, 1 - u * u - v * v)); return 3.35 + 2.1 * max(0, -.42 * u - .72 * v + .42 * z) + 1.3 * max(0, .9 * u + .2 * v - .2) - 1.9 * max(0, v * .9 + .12 * u) + tone
def ball(p, cx, cy, rx, ry, R, seed, tone=0, rough=0, curls=1, dark=None):
    """a round part of him in soft curls: its edge runs in scallops, its light in two or three quiet steps, a few curls in it. rough: the hair stands up (px, along the top)"""
    cx, cy = int(round(cx)), int(round(cy)); q = np.random.RandomState(seed); n = max(6, int(np.pi * (rx + ry) / 9.5)); ph = q.rand() * 6; g = q.rand(9, 9); N = len(R) - 1
    for j in range(-int(ry) - 9, int(ry) + 3):
        for i in range(-int(rx) - 3, int(rx) + 4):
            th = np.arctan2(j / ry, i / rx); r = np.hypot(i / rx, j / ry); c = abs(np.cos(th * n / 2 + ph)); lim = .93 + .09 * c ** .7
            if rough and j < 0 and abs(i) < rx * .8: lim += rough / ry * (.15 + .85 * abs(((i * 1.0 + ph * 3) % 6) / 3 - 1))
            if r > lim: continue
            a, b = (i / rx + 1.3) * 3, (j / ry + 1.3) * 3; x0, y0 = int(a), int(b); fa, fb = a - x0, b - y0; nz = (g[y0 % 9, x0 % 9] * (1 - fa) + g[y0 % 9, (x0 + 1) % 9] * fa) * (1 - fb) + (g[(y0 + 1) % 9, x0 % 9] * (1 - fa) + g[(y0 + 1) % 9, (x0 + 1) % 9] * fa) * fb
            k = lum(i / rx / max(1, r), j / ry / max(1, r), tone) + (nz - .5) * 1.1 - (.9 if r > lim - .09 and (j > 0 or c < .35) else 0); p.px(cx + i, cy + j, R[max(1, min(N, int(round(k))))])
    for b in np.arange(-ry * .62, ry * .7, 9.5):
        for a in np.arange(-rx * .72, rx * .76, 11):
            x, y = a + q.rand() * 6, b + q.rand() * 5; f = 1 if q.rand() < .5 else -1
            if not curls or (x / rx) ** 2 + (y / ry) ** 2 > .66: continue
            k = lum(x / rx, y / ry, tone)
            for t in range(6): u = t / 5 * 2.3 - .5; X, Y = np.cos(u) * 3.4 * f, np.sin(u) * 3; p.px(cx + x + X, cy + y + Y, R[max(1, min(N, int(round(k - 1.05))))]); (1 < t < 5) and p.px(cx + x + X - f, cy + y + Y - 1, R[max(1, min(N, int(round(k + .8))))])
def rodp(p, x0, y0, x1, y1, r0, r1, R, t):
    n = int(np.hypot(x1 - x0, y1 - y0)) * 2 + 1
    for i in range(n + 1):
        u = i / n; r = r0 + (r1 - r0) * u; X, Y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        for j in np.arange(-r, r + .01, .5):
            for k in np.arange(-r, r + .01, .5):
                if j * j + k * k <= r * r: v = t + (1 if -j > r * .3 else -1 if j > r * .45 else 0); p.px(X + k, Y + j, R[max(1, min(6, int(round(v))))])
def ear_(p, x, y, up, far):
    """a long soft ear in cream hair, from its root at the crown. up: 0 hangs, 1 and 2 drawn up and forward, -1 laid back"""
    a = {0: .12, 1: -.30, 2: -.52, -1: .62}[up]; ca, sa = np.cos(a), np.sin(a); L = {0: 30, 1: 28, 2: 27, -1: 27}[up]; y -= {0: 0, 1: 3, 2: 5, -1: 0}[up]
    for j in np.arange(-1, L + 1, .5):
        v = j / L; w = 4.6 + 4.6 * np.sin(min(1, max(0, v) * 1.25) * 1.57) if v < .8 else 9.2 * np.sqrt(max(0, 1 - ((v - .8) / .22) ** 2)); w = max(0, w)
        for i in np.arange(-w, w + .1, .5):
            k = (2.4 if far else 4.1) + (1 if i < -w * .3 and v < .62 else 0) + (1 if v < .2 else 0) - (1 if i > w * .5 else 0) - (1 if v > .8 else 0) - (.9 if abs((i + v * 2.5) % 5.2) < .6 and .25 < v < .96 else 0)
            p.px(x + i * ca - j * sa, y + i * sa + j * ca, EAR[max(0 if w - abs(i) < .8 else 1, min(6, int(round(k))))])
def head(p, x, y, o):
    """his head, looking along the floor to the door: a round crown, a short muzzle, a black nose, long cream ears. o: eye 0 shut .. 1 open, ear, lip, tip (px the nose goes down)"""
    ear, eye, lip, tip = o.get('ear', 0), o.get('eye', 1), o.get('lip', 0), o.get('tip', 0)
    ear_(p, x + 7, y - 15, ear, 1)                                                                                        # the far ear
    ball(p, x, y, 22, 20, FUR, 11, .25); ball(p, x + 3, y - 17, 11, 6.5, FUR, 15, .35, curls=0)                             # the crown, and the tuft on it
    ball(p, x + 15, y + 9 + tip, 11.5, 9, FUR, 12, .45, curls=0); ball(p, x + 10, y + 16 + tip, 9, 6, FUR, 13, -.55, curls=0)   # the muzzle, the chin under it
    nx, ny, ex, ey = x + 25, y + 5 + tip, x + 11, y - 2
    if lip:
        for i in range(10): p.px(x + 13 + i, y + 13 + tip - (i > 6), GUM); p.px(x + 13 + i, y + 14 + tip - (i > 6), GUM)
        for i in (1, 2, 5, 8): p.px(x + 13 + i, y + 13 + tip - (i > 6), TOOTH); (i in (1, 8)) and p.px(x + 13 + i, y + 14 + tip - (i > 6), TOOTH)
        for i in range(3): p.px(x + 15 + i * 2, y + 8 + tip - i, FUR[3])
    else:
        for i in range(9): p.px(x + 14 + i, y + 13 + tip - (1 if i > 6 or i < 1 else 0), FUR[1])
        p.px(nx - 1, ny + 4, FUR[1]); p.px(nx - 1, ny + 5, FUR[1])
    for j, (a, b) in enumerate(((-2, 3), (-3, 3), (-3, 3), (-2, 3), (-1, 2))): [p.px(nx + i, ny - 2 + j, NOSE) for i in range(a, b + 1)]
    p.px(nx - 1, ny - 2, FUR[3]); p.px(nx, ny - 2, GL); p.px(nx + 1, ny - 2, FUR[3])
    if eye > .3:
        for j, (a, b) in enumerate(((-1, 2), (-2, 3), (-2, 3), (-2, 3), (-1, 2))):
            if eye > .7 or j > 1: [p.px(ex + i, ey - 2 + j, EYE) for i in range(a, b + 1)]
        p.px(ex + 1, ey - 1 if eye > .7 else ey + 1, GL); eye > .7 and (p.px(ex + 2, ey - 1, GL), p.px(ex - 1, ey + 1, FUR[2])); [p.px(ex + i, ey + 3, FUR[3]) for i in range(-1, 3)]
    else: [p.px(ex + i, ey + 1 + (1 if -2 < i < 3 else 0), EYE) for i in range(-3, 5)]
    [p.px(ex + i, ey - 5 - (1 if 0 < i < 4 else 0) + lip * (2 if i > 2 else 1), FUR[3 if lip else 4]) for i in range(-2, 5)]                     # the brow
    ear_(p, x - 11, y - 14, ear, 0)
def band(p, x, y, tag, full):
    """the bandana, its point on his chest: green, its flowers gold; a gold tag"""
    for j in range(0, 21 if full else 13):
        a, b = (-15 + j * .5, 13 + j * .1) if j < 7 else (-11.5 + (j - 7) * .95, 13.7 - (j - 7) * .95)
        for i in np.arange(a, b + .1): p.px(x + i, y + j, BAN[0 if j in (6, 7) and i < 9 and i > a + 1 else max(0, min(4, 2 + (i > b - 4) + (j < 2) - (i < a + 4)))])
    for a, b in ((-7, 3), (2, 2), (8, 4), (-4, 11), (4, 10)) + (((0, 16),) if full else ()): [p.px(x + a + u, y + b + v, GOLD[k]) for u, v, k in ((0, 0, 2), (1, 0, 1), (-1, 0, 1), (0, 1, 0), (0, -1, 1))]
    if full: [p.px(x + 1 + u + tag, y + 20 + v, GOLD[k]) for u, v, k in ((1, 0, 1), (0, 1, 2), (1, 1, 2), (2, 1, 1), (0, 2, 1), (1, 2, 1), (2, 2, 0))]
def maxf(o):
    p = Pic(); X, Y = MX - 12, MY; b, h = o.get('br', 0), o.get('hack', 0) * 4; hx_, hy_ = o.get('head', (40, -21)); up = -hy_ - 21; X += o.get('sh', 0); t = o.get('tail', 0)
    for i in range(-62, 70):                                                                                              # the shade he lies on
        for j in range(-2, 5):
            if ((i - 4) / 66) ** 2 + (j / 4.5) ** 2 < 1: p.px(X + i, Y + j, hx('05060c'))
    for i in range(5): u = i / 4; ball(p, X - 47 - 9 * np.sin(u * 2.4) * (1 + t * .2), Y - 9 - u * (4 + 30 * t), 8.5 - u * 1.5, 7.5 - u, FUR, 30 + i, .2, curls=i == 2)        # the tail: a plume along the floor; up it goes when he is awake
    rodp(p, X + 26, Y - 8 - up * .15, X + 50, Y - 5, 6, 5, FUR, 2); ball(p, X + 53, Y - 5, 8, 5, FUR, 21, -1.1, curls=0)                                # the far paw
    ball(p, X - 7, Y - 21 - b, 33, 19 + b, FUR, 2, 0, h); ball(p, X - 27, Y - 20 - b, 22, 19 + b, FUR, 1, .05, h)
    ball(p, X + 17, Y - 22 - b * .5 - up * .18, 20, 20 + up * .18 + b * .5, FUR, 3, .1)
    if up > 4: ball(p, X + 21 + up * .1, Y - 30 - up * .42, 17, 16 + up * .12, FUR, 4, .1, h * .8)
    ball(p, X - 29, Y - 13, 17, 12.5, FUR, 5, .15); ball(p, X - 13, Y - 4.5, 12, 5, FUR, 6, .1, curls=0)                                                  # the thigh, the hind foot
    rodp(p, X + 20, Y - 9, X + 44, Y - 5.5, 7, 6, FUR, 4); ball(p, X + 47, Y - 5.5, 10, 6, FUR, 7, .5, curls=0)
    for a in (43, 48, 52, -9, -5): [p.px(X + a + (k > 1), Y - 3 + k, FUR[2]) for k in range(3)]                                                           # the toes
    band(p, X + 27 + up * .1, Y - 30 - up * .28, o.get('tag', 0), up > 4)
    head(p, X + hx_, Y + hy_, o)
    return edge(p.a)
def edge(a):
    """the dark line round him: only where he stands against the boards, and soft"""
    m = a[..., 3] > 0; out = np.zeros_like(m)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): out |= np.roll(np.roll(m, dx, 1), dy, 0)
    a[out & ~m] = hx('0b0d18') + (255,); return a
UP = dict(eye=1, head=(37, -57), tail=.55, ear=2)
MAX = [dict(eye=0), dict(eye=0, br=1), dict(eye=0, ear=-1), dict(eye=.5), dict(eye=1, head=(40, -27)), dict(eye=1, head=(40, -38), ear=1), dict(eye=1, head=(38, -50), ear=1, tail=.3),
       UP, dict(UP, br=1, tag=1), dict(UP, eye=0), dict(UP, head=(41, -53), ear=-1, hack=1, lip=1, tip=1), dict(UP, head=(41, -53), ear=-1, hack=1, lip=1, tip=1, sh=1, br=1, tag=1)]
def max_strip(): return Image.fromarray(np.concatenate([maxf(o) for o in MAX], 1), 'RGBA')
# ================= the Hollow in the doorway at first light: hollow_near.py draws him (one head, one neck, one coat for every picture he is in), twice: the whole of him, and near to
KF, KN = 2.1, 4.0                          # how many picture pixels one pixel of his sheet is: in the door; near to
FAR, NEAR = (281, 81), (190, 80)           # where the sheet's (0, 0) lies in the picture
def _fr(w, h, at, *pcs):
    """pieces (picture, x, y) laid into one frame whose corner is the sheet's point `at` (in picture pixels)"""
    im = Image.new('RGBA', (w, h))
    for p, x, y in pcs: q = Image.new('RGBA', (w, h)); q.paste(Image.fromarray(p), (int(round(-x - at[0])), int(round(-y - at[1])))); im.alpha_composite(q)
    return im
def _sheet(F, n): w, h = F[0].size; im = Image.new('RGBA', (w * min(n, len(F)), h * -(-len(F) // n))); [im.paste(f, (i % n * w, i // n * h)) for i, f in enumerate(F)]; return im
# how it comes round: from its back (180) to you (0). Slower than anything alive; it stops once, when the first eye is there, and goes on. At the end the head goes over to one side
TURN_F = [180, 176, 171, 165, 159, 153]
TURN_N = [(y, 0, 0) for y in (153, 146, 139, 132, 125, 118, 111, 104, 97, 91, 85, 79, 73, 67, 61, 55, 49, 43, 37, 31, 25, 19, 13, 8, 4, 0)] + [(0, -2, .6), (0, -4, 1.2), (0, -6, 1.8), (0, -8, 2.4)]
def _head(k, yaw, roll=0, lean=0, lit=0, dim=1.0): h, x, y, _ = Hn.head(k, yaw=yaw, pitch=7 if yaw else 8, roll=roll, lean=lean, twist=yaw, lit=lit, dim=dim); return h, x, y
def head_far(): return _sheet([_fr(112, 134, (41, 22), Hn.body(KF, parts='b'), _head(KF, y)) for y in TURN_F], 6)
def head_near(): b = Hn.body(KN, parts='b'); return _sheet([_fr(204, 256, (82, 46), b, _head(KN, *t)) for t in TURN_N], 10)
def head_lit(): b = Hn.body(KN, parts='b'); return _sheet([_fr(204, 256, (82, 46), b, _head(KN, *TURN_N[-1], lit=n, dim=1.0 - .25 * n)) for n in (1, 2, 3)], 3)
def coat_far(n=6): return _sheet([_fr(144, 236, (32, 122), Hn.body(KF, i / n, parts='lcha', fing=1, even=1)) for i in range(n)], n)
def coat_near(n=6): return _sheet([_fr(288, 220, (48, 260), Hn.body(KN, i / n, parts='ca')) for i in range(n)], n)
def door_near():
    """the same doorway, nearer: the lintel, both posts, the door's edge, and nothing behind him but the sky of a grey morning"""
    P = C.DAWN; W, H = C.W, C.H; lay = C.Lay(W, H); y, x = np.mgrid[0:H, 0:W]; A, F, L, S = (P[k] for k in ('wall', 'frame', 'leaf', 'sky')); x0, x1, y0 = 227, 535, 126; inn = (x >= x0) & (x < x1) & (y >= y0)
    v = (y - y0) / 410 * 4.4 + (C.noise(W, H, 170, 23, 5, 2) - .5) * 2.4; lay.put(inn, S + C.sweep(np.clip(v, 0, 4).astype(int), 90)); t = C.Lay(W, H); C.boards(t, A, 0, 0, W, H, 89, 17, 2, 6, 4); lay.a = np.where(~inn, t.a, lay.a)
    near = np.maximum(np.maximum(x0 - x, x - x1), y0 - y); C.step(lay, ~inn & (near < 74 + 10 * np.sin(y * .014)), A, 6, 1)
    for e in range(32):
        k = 4 if e < 3 else 5 if e < 6 else 3 if e < 17 else 2 if e < 27 else 1 if e < 30 else 0; lay.box(x0 - 1 - e, y0 - 1 - e, 1, H, F + (max(0, k - 1) if e >= 6 else k)); lay.box(x1 + e, y0 - 1 - e, 1, H, F + k); lay.box(x0 - 1 - e, y0 - 1 - e, x1 - x0 + 2 + e * 2, 1, F + (max(0, k - 1) if e < 17 else k))
    g = C.rng(5)
    for _ in range(46):                                                                                                   # the grain of the posts and the lintel
        e = g.randint(7, 28); n = g.randint(18, 90); q = g.randint(0, 3); k = F + (1 if e < 17 else 1)
        if q < 2: X = (x0 - 1 - e) if q else (x1 + e); Y = g.randint(y0, H - 20); lay.box(X, Y, 1, n, k)
        else: lay.box(g.randint(x0, x1 - 60), y0 - 1 - e, n, 1, k)
    for X in range(0, 197):                                                                                               # the door, swung in against the wall
        u = (196 - X) / 175; t0 = y0 - u * 38; c = (u * 3.02) % 1; base = 3 + (int(u * 3) % 2) - (u > .62)
        for Y in range(max(0, int(round(t0))), H):
            w = (Y - t0) / 700; k = base + (1 if u < .10 else 0)
            if c < .035: k = 0
            if .12 < w < .2: k = base + (2 if w < .127 else 1 if w < .194 else -2)
            if w < .005: k = 0
            lay.dot(X, Y, L + max(0, min(5, k)))
    for _ in range(40):
        X = g.randint(4, 190); c = ((196 - X) / 175 * 3.02) % 1; Y = g.randint(130, 540)
        for k in range(g.randint(20, 86)):
            if .06 < c < .97 and Y + k < H and lay.a[Y + k, X] in (L + 2, L + 3, L + 4): lay.a[Y + k, X] -= 1
    return lay.rgba(P.l)
# ================= at the wheel (the drive in): the red car from the side you look down at the card on (vehicles.py's red, near to: its paint, its chrome, its window), and nobody in it. Who sits there is
# the player's own sheet, twice as large, laid between the two plates by close3.js. Shown twice as large, like the dock's water. Behind it the wood goes by: a strip that closes on itself
CAR = ramp('1c0f14 5c1522 8a1e29 b32b2d cd4336 db5643 f0866a'); CHR = ramp('4a5064 7f8899 b3bcc2 dfe4de fffaf0'); GLS = ramp('1d2c3d 263849 6d9aa0 c4e4da'); LEA = ramp('12080c 1f0d12 2e1318 42191d 5a2526'); DSH = ramp('120e14 1f1a24 262735 3a3a4a')
VW_, VH_ = 420, 330
NWIN = [(104, 186), (112, 110), (236, 110), (306, 186)]                                                                   # the near window, and through it the far one
FWIN = [(112, 166), (119, 113), (228, 113), (276, 166)]
QC = .84; PX = 1 / QC        # it is measured as if it were larger, and drawn at this much of that: whoever sits in it, twice their sheet's size, fills the window. PX: one pixel in that measure
def poly(P, w=VW_, h=VH_): im = Image.new('L', (w, h)); ImageDraw.Draw(im).polygon([((a - 185) * QC + 200, (b - 150) * QC + 150) for a, b in P], fill=255); return np.asarray(im) > 0
def grid(): y, x = np.mgrid[0:VH_, 0:VW_].astype(float); return (y + .5 - 150) / QC + 150, (x + .5 - 200) / QC + 185
def grow(m, n):
    for _ in range(n): m = m | np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)
    return m
def car_in():
    """inside: the far door, its window, the far pillar, the dash, the wheel, and the back of the bench"""
    a = np.zeros((VH_, VW_, 4), np.uint8); y, x = grid(); p = Hn.put; nw = grow(poly(NWIN), 2); fw = poly(FWIN); m = nw & ~fw; p(a, m, LEA[2]); p(a, m & (y < 113), LEA[1]); p(a, m & (y < 112) & (x % 9 < PX), LEA[0])
    p(a, nw & grow(fw, 2) & ~fw, DSH[1]); p(a, nw & grow(fw, 1) & ~fw & (y > 150), CHR[1])                                 # the far window's frame
    d = m & (y > 168); p(a, d, LEA[2]); p(a, d & (y < 172), LEA[3]); p(a, d & (y < 170), LEA[4]); p(a, d & ((x - (y - 168) // 3) % 23 < PX), LEA[1]); p(a, d & (y > 180), LEA[1])
    fp = poly([(228, 110), (236, 110), (306, 186), (292, 186)]) & nw; p(a, fp, DSH[1]); p(a, fp & ~np.roll(fp, 1, 1), DSH[3])       # the pillar of the windscreen
    ds = poly([(252, 172), (262, 165), (290, 164), (306, 184), (306, 192), (248, 192)]) & nw; p(a, ds, DSH[1]); p(a, ds & ~np.roll(ds, 1, 0), DSH[3]); p(a, ds & np.roll(ds, 1, 0) & ~np.roll(ds, 2, 0), DSH[2]); p(a, ds & (np.abs(y - 177) < 1) & (x > 258) & (x < 292), DSH[0])
    bk = poly([(112, 190), (132, 152), (138, 144), (156, 143), (161, 148), (166, 190)]) & nw; p(a, bk, LEA[2]); p(a, bk & ~np.roll(bk, 2, 0), LEA[4]); p(a, bk & np.roll(bk, 2, 0) & ~np.roll(bk, 5, 0), LEA[3]); p(a, bk & (np.abs((x - 125 - (y - 140) * .1) % 9) < PX), LEA[1]); p(a, bk & ~np.roll(bk, -2, 1), LEA[0]); return Image.fromarray(a)
def car_wheel():
    """the steering wheel, from its side, in three turns of its one spoke; the hands on it are the player's"""
    F = []
    for i in range(3):
        a = np.zeros((56, 36, 4), np.uint8); y, x = np.mgrid[0:56, 0:36] + .5; u = (x - 16) * np.cos(.34) + (y - 28) * np.sin(.34); v = -(x - 16) * np.sin(.34) + (y - 28) * np.cos(.34); r = np.hypot(u / 7.4, v / 23); rim = (np.abs(r - .9) < .13) | ((np.abs(r - .9) < .2) & (np.abs(u) > 4))
        o = (i - 1) * 3; Hn.put(a, (np.abs(v - o) < 1.5) & (r < .9), DSH[2]); Hn.put(a, (np.abs(v - o + 1) < .6) & (r < .9), DSH[3]); q = (u > 0) & (np.abs(v) < 3.2) & (u < 18); Hn.put(a, q, DSH[1]); Hn.put(a, q & (v < -1.6), DSH[3]); Hn.put(a, q & (v > 1.8), DSH[0]); Hn.put(a, rim, DSH[1]); Hn.put(a, rim & (u < 0), DSH[2]); Hn.put(a, rim & (u < 0) & (r > .94), DSH[3]); Hn.put(a, rim & (u < -3) & (np.abs(v + 6 - o) < 5), CHR[0]); F.append(Image.fromarray(a))
    return _sheet(F, 3)
def car_out():
    """outside: the near door and its window, the roof, the mirror. The window is open to what is in there; its glass is drawn on top of them by close3.js"""
    a = np.zeros((VH_, VW_, 4), np.uint8); y, x = grid(); p = Hn.put; nw = poly(NWIN); rw = poly([(-58, 186), (-26, 110), (74, 110), (76, 186)])
    body = poly([(-180, 96), (-60, 84), (252, 84), (262, 88), (348, 172), (600, 196), (600, 470), (-180, 470)]); p(a, body, CAR[4])
    p(a, body & (y < 104), CAR[5]); p(a, body & (y < 88), CAR[6]); p(a, body & (y > 97) & (y < 104), CAR[3]); gt = body & (y >= 100) & (y < 102) & (x < 244); p(a, gt, CHR[3]); p(a, gt & (y > 100), CHR[1])                # the roof, and the gutter over the windows
    fr = poly([(236, 84), (262, 88), (348, 172), (324, 190), (240, 104)]) & body; p(a, fr, CAR[3]); p(a, fr & ~np.roll(fr, -2, 1), CAR[6]); p(a, fr & np.roll(fr, -2, 1) & ~np.roll(fr, -4, 1), CAR[5])      # the pillar of the windscreen
    lo = body & (y >= 186); p(a, lo, CAR[4]); p(a, lo & (y < 189), CAR[3]); p(a, lo & (y >= 192) & (y < 202), CAR[6]); p(a, lo & (y >= 202) & (y < 207), CAR[5]); p(a, lo & (y >= 246), CAR[3]); p(a, lo & (y >= 286), CAR[2]); p(a, lo & (y >= 312), CAR[1]); dx = np.maximum(0, x - 348); hd = body & (x > 347); p(a, hd & (y < 190 + dx * .095), CAR[5]); p(a, hd & (y >= 190 + dx * .095) & (y < 202 + dx * .07), CAR[6]); p(a, hd & (y >= 202 + dx * .07) & (y < 207 + dx * .07), CAR[5]); st = lo & (y >= 231) & (y < 237); p(a, st, CHR[3]); p(a, st & (y > 234), CHR[1]); p(a, st & (y < 232), CHR[4])
    for X in (90, 322): dl = body & (np.abs(x - X) < 1) & (y > 186 if X > 300 else y > 104); p(a, dl, CAR[1]); p(a, body & (np.abs(x - X - 1.7) < .85) & (y > 190), CAR[5])                                                       # the edges of the door
    h = (x > 104) & (x < 134) & (y > 211) & (y < 219); p(a, h, CAR[1]); p(a, h & (y < 217) & (x < 132), CHR[2]); p(a, h & (y < 214) & (x < 132), CHR[4]); p(a, (np.hypot(x - 142, y - 215) < 3), CHR[1]); p(a, (np.hypot(x - 142, y - 215) < 2), CHR[3])      # the handle, the lock
    for w in (nw, rw): e1, e2 = grow(w, 1), grow(w, 4); p(a, e2 & ~w & body, CAR[1]); p(a, e2 & ~e1 & body, DSH[1]); p(a, grow(w, 5) & ~e2 & (y > 186) & body, CHR[3]); a[w] = 0
    ps = body & (x > 76) & (x < 104) & (y > 104) & (y < 186); c = ps & (np.abs(x - 90 - (186 - y) * .06) < 7); p(a, c, CAR[4]); p(a, c & (x < 87), CAR[5])
    mr = poly([(276, 170), (300, 166), (308, 172), (308, 188), (282, 192), (276, 186)]); p(a, grow(mr, 1), CAR[0]); p(a, mr, CHR[2]); p(a, mr & (y < 173), CHR[4]); p(a, mr & (x > 300), CHR[1]); p(a, poly([(279, 174), (297, 171), (297, 185), (282, 188), (279, 184)]), GLS[2]); p(a, poly([(281, 176), (289, 174), (283, 184)]), GLS[3]); p(a, poly([(296, 188), (308, 186), (316, 196), (306, 198)]), CAR[1])      # the mirror
    g = rw & ((x + y) % 97 < 30); q = np.zeros_like(a); p(q, rw, GLS[0]); p(q, rw & ((x * 1.0 + (186 - y) * -.9) % 90 < 20), GLS[1]); a[rw] = q[rw]; return Image.fromarray(a)
RW, RH = 1120, 130
def road_wood():
    """the wood by the road, one turn of it: near trees, far ones under haze, the bank; and behind it the hills and the sky, which hardly move"""
    L = C.lut('day')
    def band(seed, n, y0, y1, r0, r1, hz):
        lay = C.Lay(RW + 240, RH + 60); q = C.rng(seed); T = sorted((y0 + q.rand() * (y1 - y0), i) for i in range(n))
        for j, (Y, i) in enumerate(T):
            X = int((i + .5) * RW / n + q.randint(-14, 15)); r = r0 + q.rand() * (r1 - r0); k = q.rand(); m = 'gold' if k < .42 else 'tree'
            for X2 in (X - RW, X, X + RW): (C.fir(lay, X2 + 120, int(Y) + 40, int(r * 3.2), 'tree', seed * 31 + i, hz) if k > .9 else C.tree(lay, X2 + 120, int(Y) + 40, r, m, seed * 31 + i, hz)) if -130 < X2 < RW + 130 else None
        return lay.a[40:40 + RH, 120:120 + RW]
    a = band(5, 30, 98, 104, 15, 22, 1); b = band(9, 16, 112, 122, 25, 34, 0); o = np.where(b > 0, b, a); im = L[o]; y, x = np.mgrid[0:RH, 0:RW]; gr = (y > 118 + 2 * np.sin(x * 2 * np.pi / RW * 9)); G = C.IX['grass']; g = L[np.where((x * 7 + y * 13) % 11 < 2, G + 4, np.where(y < 121, G + 4, G + 3))]; im = np.where((gr & (o == 0))[..., None], g, im)
    sky = C.Lay(520, 200); Y, X = np.mgrid[0:200, 0:520]; sky.put(Y >= 0, C.IX['sky'] + np.clip((Y / 200 * 9 + (C.noise(520, 200, 80, 9, 4, 2) - .5) * 1.6).astype(int), 0, 9)); h1 = 138 + np.sin(X * .013 + 1) * 13 + (C.noise(520, 1, 60, 1, 3, 2)[0] - .5) * 16; h2 = 152 + np.sin(X * .021 + 3) * 8 + (C.noise(520, 1, 30, 1, 8, 2)[0] - .5) * 9; sky.put(Y > h1, C.IX['far']); sky.put(Y > h2, C.IX['far'] + 1); return Image.fromarray(im.astype(np.uint8)), Image.fromarray(L[sky.a].astype(np.uint8))
def seat_parts():
    """the seat without the card, and the card with the shadow it throws: it slides when the road bends"""
    r = {}; A, B = C.seat(), C.seat(card=0); m = A.a != B.a; ys, xs = np.nonzero(m); box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    for k, n in (('shade', ''), ('light', '_lit')):
        r['seat_bare' + n] = B.rgba(C.seat_lut(k)); a = np.asarray(A.rgba(C.seat_lut(k))).copy(); a[~m] = 0; r['seat_top' + n] = Image.fromarray(a).crop(box)
    print('the card lies at', box); return r
def drive(): w, s = road_wood(); return dict(seat_parts(), drive_wood=w, drive_sky=s, drive_in=car_in(), drive_out=car_out(), drive_wheel=car_wheel())
def plates():
    d, k, o = C.nightdoor(()), C.nightdoor((), 0), C.opendoor(0); r = {n: l.rgba(p.l) for n, l, p in (d[0], o[0])}
    r['back_near'] = door_near(); r['back_dark'] = k[0][1].rgba(k[0][2].l).crop((300, 350, 530, 424)); return r      # (the floor with no light on it: a shadow is cut from it)
def hollow(): return dict(hollow_coat=coat_far(), hollow_far=head_far(), hollow_head=head_near(), hollow_cand=head_lit(), hollow_collar=coat_near(), hollow_grip=Hn.grip(), hollow_finger=Hn.finger(), **{f'hollow_face{i}': Hn.face(i) for i in range(len(Hn.FACE_K))})
# ---------------------------------------------------------------- far off, on the hill at dawn: the post's own sheet, smaller. Each px takes the one colour of the sheet that fills most of
# its square (never a mixture, so nothing goes soft), and the low sun lies along its left side
def far_post(k=.6):
    sh = np.asarray(Image.open(os.path.join(C.V3, 'creatures', 'scarecrow.png')).convert('RGBA')).astype(int); W, H = int(96 * k), int(176 * k); out = np.zeros((H, W * 4, 4), np.uint8)
    for f in range(4):
        a = sh[:176, f * 96:f * 96 + 96]
        for y in range(H):
            for x in range(W):
                d = {}; t = 0
                for j in range(int(y / k), min(176, int(np.ceil((y + 1) / k)))):
                    for i in range(int(x / k), min(96, int(np.ceil((x + 1) / k)))):
                        w = (min((y + 1) / k, j + 1) - max(y / k, j)) * (min((x + 1) / k, i + 1) - max(x / k, i)); t += w; c = a[j, i]
                        if c[3] > 127: q = tuple(int(v) for v in c[:3]); d[q] = d.get(q, 0) + w * (1 if sum(q) < 110 else 1.25)
                if sum(d.values()) >= .42 * max(t, 1e-6): out[y, f * W + x] = (*max(d, key=d.get), 255)
        c = out[:, f * W:(f + 1) * W]; on = c[..., 3] > 0; L = on & ~np.roll(on, 1, 1); r = c[..., :3].astype(float); r = r * .88 + np.array([26, 20, 22]); r[L] = r[L] * .7 + np.array([88, 62, 40]); c[..., :3] = np.where(on[..., None], np.clip(r, 0, 255), 0)
    return dict(hollow_post=Image.fromarray(out))
def install(out, *only):
    """all of it, or only the groups named: plates, hollow, max_, drive, post"""
    G = dict(plates=plates, hollow=hollow, max_=lambda: dict(max_door=max_strip()), drive=drive, post=far_post)
    for n, im in (q for g in only or G for q in G[g]().items()):
        a = np.asarray(im.convert('RGBA')); cols, ix = np.unique(a.reshape(-1, 4), axis=0, return_inverse=True); f = os.path.join(out, n + '.png'); assert len(cols) <= 256, n      # exact: every colour its own place, clear first
        q = Image.fromarray(ix.reshape(a.shape[:2]).astype(np.uint8), 'P'); q.putpalette(cols[:, :3].astype(np.uint8).tobytes()); q.save(f, optimize=True, **({'transparency': bytes(int(v) for v in cols[:, 3])} if cols[:, 3].min() < 255 else {}))
        assert np.array_equal(np.asarray(Image.open(f).convert('RGBA'))[a[..., 3] > 0], a[a[..., 3] > 0]), n; print(n, im.size, len(cols), os.path.getsize(f), flush=True)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
