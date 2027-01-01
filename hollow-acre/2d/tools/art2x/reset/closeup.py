"""The close-ups that move (decisions 202, 203): python3 -I closeup.py install <spr/v3/cut>   or   sheet <out.png>
One picture pixel is one pixel of the game's sprites. Each thing that moves is a strip of drawn frames; src/close3.js plays them.
  back_shut   the back door in the night, from your bed (cutpic.py, without anybody), and Max before it: max_door.png, MAX_N frames
  back_dawn   the same door open at first light (cutpic.py), and in it the Hollow, in the colours of its own sheet (creatures/hollow.png):
              hollow_coat.png (the coat, the hands, the stick legs: its hem and fingers move), hollow_head.png (the head coming round), hollow_lit.png (the candle in it)"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutpic as C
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
# ================= the Hollow in the doorway. The pumpkin is a real round thing here: its ribs and its face lie on it by their angle, so it can come round
PUM = ramp('2a0f0c 451a16 6d2f1b 8c4823 ae6934 c98a4a'); RIM = ramp('b8b49a e6dcc0'); HOLE = hx('14060a'); STEM = ramp('1c2416 3c4a26 567034 6e8238'); COAT = ramp('120e18 191420 2b2535 454054 5b5467 8277b0'); STICK = ramp('1c1004 2e1a01 3b2320 63402c 93694a'); BONE = ramp('3a3238 5b5467 8d868c c0b7af e6e0d4')
HW, HH, HX, HY = 148, 132, 74, 84
FACE = [[(-37, -21), (-6, 3), (-14, 8), (-34, 5)], [(33, -23), (38, 3), (15, 9), (7, 4)], [(-45, 6), (-37, 14), (-29, 14), (-27, 20), (-18, 20), (-16, 15), (-9, 15), (-7, 21), (6, 21), (8, 17), (15, 17), (17, 21), (28, 17), (43, 5), (38, 18), (28, 26), (20, 27), (18, 32), (9, 33), (7, 29), (1, 29), (-1, 34), (-15, 32), (-17, 27), (-28, 26), (-39, 18)]]
def headf(yaw, tilt, lit=0):
    """yaw: how far round it still is, in degrees (0: it looks at you); lit: 1 to 3, only the light in it"""
    y, x = np.mgrid[0:HH, 0:HW].astype(float); rx, ry = 52, 43; a = np.radians(tilt); ca, sa = np.cos(a), np.sin(a); X = (x - HX) * ca + (y - HY) * sa; Y = -(x - HX) * sa + (y - HY) * ca; out = np.zeros((HH, HW, 4), np.uint8)
    w = rx * (.62 + .38 * np.clip((Y / ry + 1.05) * 1.1, 0, 1)); s = np.clip(X / w, -1, 1); lon = np.arcsin(s) - np.radians(yaw); rib = np.cos(lon * 9); k = 1 - .055 * (1 - rib) * np.where(Y < 0, 1, .6); v0 = Y / (ry * k); m = (X / rx) ** 2 + v0 * v0 <= 1; e = 1 - np.sqrt(np.minimum(1, (X / rx) ** 2 + v0 * v0))
    im = Image.new('L', (400, 240)); d = ImageDraw.Draw(im); [d.polygon([(200 + a_ * 2, 120 + b * 2) for a_, b in Q], fill=255) for Q in FACE]; F = np.asarray(im) > 0
    l = (lon + np.pi) % (2 * np.pi) - np.pi; front = np.abs(l) < 1.5; fx, fy = w * np.sin(l), Y; ho = m & front & F[np.clip((120 + fy * 2).astype(int), 0, 239), np.clip((200 + fx * 2).astype(int), 0, 399)]
    if lit:
        q = ramp('7a2c10 dd6f1e ffb83e fff0b4'); g = np.clip((fy + 6) / 30, -1, 1); v = np.clip(lit - 1 + (g > .2) + (np.roll(ho, 3, 0) & np.roll(ho, -3, 1) & np.roll(ho, 3, 1)), 0, 3).astype(int); out[ho] = [q[i] + (255,) for i in v[ho]]; return out
    put = lambda M_, c: out.__setitem__(M_, tuple(c) + (255,))
    t = np.clip(np.round(2.6 + rib * 1.1 - v0 * 1.2 - np.clip(X / rx - .1, 0, 1) * 1.9), 0, 5).astype(int); out[m] = [PUM[i] + (255,) for i in t[m]]; put(m & (rib < -.84), PUM[0]); put(m & (e < .05) & (v0 > .1), PUM[0]); put(m & (e < .065) & (v0 < 0), PUM[5]); put(m & (e < .035) & (v0 < .2), RIM[0]); put(m & (e < .03) & (v0 < -.5), RIM[1])
    put(ho, HOLE); up, lf = ho & ~np.roll(ho, 2, 0), ho & ~np.roll(ho, 2 if yaw >= 0 else -2, 1); put(lf, PUM[1]); put(ho & ~np.roll(ho, -2, 0), PUM[3]); put(up, PUM[0])          # the shell's thickness in the cuts
    for i in np.arange(0, 1, .004):                                                                                        # the stem: up, and bent over against the lintel, turning with it
        bend = np.cos(np.radians(yaw)); sx = HX + sa * 40 + (0 if i < .62 else (i - .62) / .38 * 15 * bend) + i * 3; sy = HY - 37 - min(i, .62) / .62 * 30 - (0 if i < .62 else np.sin((i - .62) / .38 * 1.57) * 3); r = 6.4 - i * 2.4
        for j in np.arange(-r, r + .1, .5):
            for kk in (-.5, 0, .5, 1): XX, YY = int(round(sx + (j if i < .62 else kk))), int(round(sy + (kk if i < .62 else j))); 0 <= XX < HW and 0 <= YY < HH and out.__setitem__((YY, XX), STEM[3 if j < -r * .45 else 2 if j < r * .1 else 1 if j < r * .7 else 0] + (255,))
    M_ = out[..., 3] > 0; o = np.zeros_like(M_)
    for dx, dy in ((1, 0), (0, -1)): o |= np.roll(np.roll(M_, dx, 1), dy * -1, 0)
    out[o & ~M_] = hx('1a0a0c') + (255,); return out
YAW = [158, 150, 138, 124, 110, 97, 85, 73, 62, 51, 40, 30, 21, 13, 6, 0]; TILT = lambda y: -11.5 + 9 * np.sin(np.radians(y)) 
def head_strip(): return Image.fromarray(np.concatenate([headf(y, TILT(y)) for y in YAW], 1), 'RGBA')
def lit_strip(): return Image.fromarray(np.concatenate([headf(0, TILT(0), n) for n in (1, 2, 3)], 1), 'RGBA')
CX0, CY0, CW, CH = 298, 196, 170, 236
def coatf(i, n=6):
    """the coat and what hangs out of it, in its own sheet's colours: six frames of a cold draught through the door; the fingers close one after the other"""
    ph = i / n * 2 * np.pi; lay = C.Lay(C.W, C.H); P = {}; L = [(0, 0, 0, 0)]
    for k, r in (('coat', COAT[:1] + COAT + COAT[5:]), ('stick', STICK), ('bone', BONE[:1] + BONE), ('dark', [HOLE]), ('blood', ramp('2c0f20 4a1626 6a1e2c'))): P[k] = len(L); L += [c + (255,) for c in r]
    Cc, K, B = P['coat'], P['stick'], P['bone']; cx = 381; y1 = C.BD[3]; y, x = np.mgrid[0:C.H, 0:C.W].astype(float); rod = C.rod
    for a, b in ((366, 361), (396, 401)): rod(lay, a, 352, b, y1 - 5, 3.3, 2.7, K, 5, .7, -.3); m = a + (b - a) * .45; rod(lay, m - 1, 379, m + 1, 382, 4, 3.8, K, 5, .7, -.3); rod(lay, b - 1, y1 - 5, b + 1, y1 - 4, 3.8, 3.8, K, 5, .6, -.5)
    for s in (-1, 1):
        sw = np.sin(ph + s) * .8; q = C.rng(9 + s); a, b, c = (cx + s * 37, 268), (cx + s * 66, 306), (cx + s * 61 + sw, 352); rod(lay, *a, *b, 11, 8, Cc + 1, 4, s * .2, -.8); rod(lay, *b, *c, 8.4, 7, Cc + 1, 4, s * .9, -.2)
        for i_ in range(-7, 8): l = 2 + q.randint(0, 8); [lay.dot(c[0] + i_ + (round(np.sin(ph + i_ * .5)) if k > 4 else 0), 356 + k, Cc + (1 if k >= l - 2 else 3)) for k in range(l)]
        for i_ in range(0, 61):
            u = i_ / 60; pt = (a[0] + (b[0] - a[0]) * u / .45 + s * 8, a[1] + (b[1] - a[1]) * u / .45 - 6 + u * 8) if u < .45 else (b[0] + (c[0] - b[0]) * (u - .45) / .55 + s * 7.6, b[1] + (c[1] - b[1]) * (u - .45) / .55); lay.box(int(pt[0]), int(pt[1]), 1, 2, Cc + 6)
        hx_, hy = c[0], 356; rod(lay, hx_, hy - 3, hx_ - s, hy + 9, 3.4, 3.2, B, 6, .5, -.6)
        for k in range(4):                                                                                                 # a finger bends at its two joints; its bones keep their length
            cu = max(0, np.sin(ph - k * .8 - (s > 0) * 1.2)) * .75; w = (k - 1.4) * 3.1 * s; a0, b0 = hx_ - s + w * .7, hy + 9; l1 = 11 + (2 if k in (1, 2) else 0); th = np.arctan2(w * .55, l1); J = [(a0, b0)]
            for l, ad, r0, r1, n_ in ((l1, -s * cu * .5, 1.7, 1.3, 1), (10, -s * cu, 1.5, 1.1, 1), (7, -s * (.3 + cu * 1.3), 1.2, .5, 0)): th_ = th + ad; e = (J[-1][0] + np.sin(th_) * l, J[-1][1] + np.cos(th_) * l); rod(lay, *J[-1], *e, r0, r1, B + 1, 5, .5, -.6, n_); J.append(e)
        rod(lay, hx_ - s * 4, hy + 4, hx_ - s * 11, hy + 14, 1.9, 1.4, B + 1, 5, .5, -.6); rod(lay, hx_ - s * 11, hy + 15, hx_ - s * 12, hy + 24, 1.5, .6, B + 1, 5, .5, -.6, 0)
    q = C.rng(3); jit = q.randint(0, 5, C.W); lens = q.randint(0, 14, C.W // 19 + 2)
    for Y in range(250, 396):
        sh = np.sin(ph - (Y - 290) * .035) * max(0, (Y - 292) / 90) * 4.2
        for X0 in range(300, 464):
            X = int(round(X0 - sh)); dx = X - cx; u = (Y - 254) / 118; w = 0 if u < 0 else min(1, np.sqrt(u * 7)) * (36 + u * 17)
            if abs(dx) > w: continue
            rag = abs(((X + 6) % 19) - 9.5) / 9.5; hem = 358 + rag * (11 + lens[X // 19]) + jit[X // 2] * .8 - (16 if abs(dx) < 8 else 0) + np.sin(ph + X * .09) * 1.4
            if Y > hem: continue
            f_ = np.sin(dx / (5.4 + (Y - 250) * .034) + 1.1 + np.sin(Y * .021 + .35 * np.sin(ph))); e = w - abs(dx); k = 6 if e < 1.7 else 4 if e < 3.6 else 3 if f_ > .62 else 1 if f_ < -.5 else 2
            if Y < 272 and k in (2, 3): k -= 1
            v = Cc + k
            if Y > 286 and -1 < dx < 6 - (Y - 250) * .012: v = P['blood'] + (0 if dx < 1 else 1 if dx < 3 else 2)
            if Y > hem - 2: v = Cc + (5 if abs(dx) > w * .5 else 3)
            lay.dot(X0, Y, v)
    N = ((383, 270), (393, 250), (421, 234), (426, 226), (416, 217), (388, 202)); [rod(lay, *N[k - 1], *N[k], 6.4, 6.2, K, 5, .3, -.75) for k in range(1, 6)]
    for a, b, c, d in ((426, 230, 438, 235), (427, 226, 440, 222), (424, 222, 434, 212), (404, 246, 407, 254)): rod(lay, a, b, c, d, 2.3, .7, K, 5, .4, -.6)
    rod(lay, 419, 230, 424, 226, 1, 1, P['dark'], 1, out=0); rod(lay, 398, 243, 412, 236, .8, .8, P['dark'], 1, out=0)
    for Q in (((343, 280), (346, 246), (355, 262), (360, 240), (374, 268), (380, 290)), ((382, 290), (388, 268), (398, 258), (402, 250), (409, 264), (416, 244), (420, 280))):
        m = C.pmask(Q); ed = m & (~np.roll(np.roll(m, 1, 1), 2, 0) | ~np.roll(np.roll(m, -2, 1), 1, 0)); lay.put(m, Cc + 2); lay.put(m & (np.sin(x * .7 + y * .1) > .45), Cc + 3); lay.put(m & (y > 274), Cc + 1); lay.put(ed, np.where(y < 270, Cc + 6, Cc + 5))
    return np.asarray(lay.rgba(np.array(L, np.uint8)))[CY0:CY0 + CH, CX0:CX0 + CW]
def coat_strip(): return Image.fromarray(np.concatenate([coatf(i) for i in range(6)], 1).copy(), 'RGBA')
def plates():
    d, k, o = C.nightdoor(()), C.nightdoor((), 0), C.opendoor(0, 0); r = {n: l.rgba(p.l) for n, l, p in (d[0], o[0])}
    r['back_dark'] = k[0][1].rgba(k[0][2].l).crop((300, 350, 530, 424)); r['back_open'] = r.pop('back_dawn'); return r      # (the floor with no light on it: a shadow is cut from it)
def install(out):
    for n, im in dict(plates(), max_door=max_strip(), hollow_coat=coat_strip(), hollow_head=head_strip(), hollow_cand=lit_strip()).items():
        a = np.asarray(im.convert('RGBA')); cols, ix = np.unique(a.reshape(-1, 4), axis=0, return_inverse=True); f = os.path.join(out, n + '.png'); assert len(cols) <= 256, n      # exact: every colour its own place, clear first
        q = Image.fromarray(ix.reshape(a.shape[:2]).astype(np.uint8), 'P'); q.putpalette(cols[:, :3].astype(np.uint8).tobytes()); q.save(f, optimize=True, **({'transparency': bytes(int(v) for v in cols[:, 3])} if cols[:, 3].min() < 255 else {}))
        assert np.array_equal(np.asarray(Image.open(f).convert('RGBA'))[a[..., 3] > 0], a[a[..., 3] > 0]), n; print(n, im.size, len(cols), os.path.getsize(f))
if __name__ == '__main__': globals()[sys.argv[1]](sys.argv[2])
