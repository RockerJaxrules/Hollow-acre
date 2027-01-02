"""The town at work (OWNER_QUEUE 181, 183, 198; src/work3.js plays it): each one's own standing body and head from the drawing tools, the arms by joints, never longer than standing,
the thing they work with where the fist is, at the furniture that stands in their room (its pixels come from the room's own drawing file). Two layers a picture: B, the person, laid at
their feet; F, what lies over the furniture (hands, tool). Run: python3 work_f.py <2d> [ids]  -> spr/v3/people/<id>_w.png and the table in src/work3.js; look.py's sheet: work_f.sheet(id)"""
import sys, os, math, json, numpy as np
from PIL import Image
import women as W, people_m_w as H, people_t as T
C = W.C; O = '#2e1a01'
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
ARMS = ('L', 'R', 'near', 'far', 'hold', 'carry', 'idle', 'ARM', 'ARM_L', 'ARM_R', 'ARMS', 'ARM_HIP', 'ARM_HANG')
CW, CH, OX, OY = 144, 128, 48, 40                                # a picture's canvas; the person's own 48 x 64 frame lies at OX, OY, their feet at (72, 100)
FX, FY = OX + 24, OY + 60
YY, XX = np.mgrid[0:CH, 0:CW] + .5


def parts(who, f):
    """[(group, picture), ...] in the order they're laid, the arms left out"""
    if who in T.REST: L = [(n, [(p[2], p[0], p[1]) for p in [T.part(who, n, f)]]) for n in (T.REST[who][f]).split()]; pal = T.P.palette(who, False)
    elif who == 'hollis': L = [(q[0], [(q[1][2], q[1][0], q[1][1])] if len(q) == 2 else [tuple(q[1:])]) for q in H.parts(who, f)]; pal = H.P.palette(who, False)
    else: L = [(q[0], q[3]) for q in W.parts(who, f)]; pal = W.palette(who)
    return [('B' if n in ('body', 'BODY', 'hip') else 'H', Image.fromarray(C.render(C.compose(g), pal))) for n, g in L if n not in ARMS]


SK = {'pale': ('#dd8f78', '#f6c6aa', '#ffe2cc'), 'warm': ('#b06a56', '#e3ab8a', '#fed298')}
def P_(near, far, b, r, sl, fo, sk, w=1): return dict(near=near, far=far, b=b, r=r, sl=sl, fo=fo or sl, sk=sk, w=w)
# near and far shoulder (facing S and N: the left and the right one of the picture), bones, how thick, sleeve and forearm (dark, own, lit), skin; w: how far their W stands from their E turned round
WHO = {'hollis': P_((20, 41), (25, 41), (6.2, 5.6), (3.6, 3.1), ('#68666b', '#82878c', '#aca8a1'), None, SK['warm']),
       'nell': P_((22, 40), (26, 40), (5.8, 5.4), (3.1, 2.5), ('#2f5e36', '#4c8a4a', '#8abb68'), ('#d9886c', '#f6c09a', '#fedcb4'), ('#d9886c', '#f6c09a', '#fedcb4'), 2),
       'abel': P_((20, 41.5), (26, 41.5), (6.4, 5.8), (3.7, 3.0), ('#7a5b4b', '#ab8b6f', '#c9b089'), SK['warm'], SK['warm']),
       'orla': P_((23, 40), (26, 40), (5.8, 5.4), (3.1, 2.7), ('#74331a', '#ac5530', '#d98a54'), None, ('#d47b62', '#eeb48a', '#fdd8ae'), 2),
       'agnes': P_((23, 41), (26, 41), (5.8, 5.4), (3.1, 2.7), ('#39696c', '#5f9e9a', '#a0d0c6'), None, ('#dd8f78', '#fbccb4', '#ffe8d8'), 2),
       'otto': P_((13, 42), (35, 42), (6.2, 5.6), (3.7, 3.2), ('#9f773e', '#c1a355', '#dab460'), None, ('#ca947f', '#deb89d', '#edcfb3')),
       'cora': P_((16.5, 41), (30.5, 41), (5.8, 5.4), (3.0, 2.6), ('#76203a', '#a83550', '#d8687a'), None, SK['pale'], 2),
       'mae': P_((14.5, 41), (33.5, 41), (5.8, 5.4), (2.7, 2.4), ('#e08a7c', '#fdceb3', '#ffe6cc'), None, ('#e08a7c', '#fdceb3', '#ffe6cc'), 2),
       'june': P_((16.5, 41), (30.5, 41), (5.8, 5.4), (3.0, 2.6), ('#2a3a72', '#4059a4', '#6f8bd0'), None, ('#dd8f78', '#fbc9a6', '#ffe3c2'), 2)}


class Pic:
    def __init__(s): s.a = np.zeros((CH, CW, 4), np.uint8)
    def put(s, m, c): s.a[m] = hx(c)
    def r(s, x0, y0, x1, y1, c): x0, y0, x1, y1 = [int(round(v)) for v in (x0, y0, x1, y1)]; s.a[max(y0, 0):max(y1 + 1, 0), max(x0, 0):max(x1 + 1, 0)] = hx(c)
    def box(s, x0, y0, x1, y1, c, hi=None, lo=None):
        s.r(x0, y0, x1, y1, O); s.r(x0 + 1, y0 + 1, x1 - 1, y1 - 1, c)
        if hi: s.r(x0 + 1, y0 + 1, x1 - 1, y0 + 1, hi)
        if lo: s.r(x0 + 1, y1 - 1, x1 - 1, y1 - 1, lo)
    def line(s, a, b, c, w=1):
        n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2) + 1
        for i in range(n + 1):
            x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
            s.r(math.floor(x - (w - 1) / 2), math.floor(y - (w - 1) / 2), math.floor(x - (w - 1) / 2) + w - 1, math.floor(y - (w - 1) / 2) + w - 1, c)
    def rod(s, a, b, c, hi=None, w=1): s.line(a, b, O, w + 2); s.line(a, b, c, w); hi and s.line((a[0], a[1] - (w > 1)), (b[0], b[1] - (w > 1)), hi, 1)
    def ell(s, x, y, rx, ry, c, o=O):
        if o: s.put(((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 <= 1, o); rx -= 1; ry -= 1
        s.put(((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 <= 1, c)
    def img(s, im, x, y):
        a = np.asarray(im); x, y = int(round(x)), int(round(y)); h, w = a.shape[:2]; x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, CW), min(y + h, CH)
        if x1 <= x0 or y1 <= y0: return
        q = a[y0 - y:y1 - y, x0 - x:x1 - x]; m = q[..., 3] > 0; s.a[y0:y1, x0:x1][m] = q[m]


def joint(a, h, l1, l2, side):
    dx, dy = h[0] - a[0], h[1] - a[1]; d = math.hypot(dx, dy); m = l1 + l2 - .15; over = 0
    if d > m: h = (a[0] + dx / d * m, a[1] + dy / d * m); over = d - m; d = m
    d = max(d, abs(l1 - l2) + .3); t = math.atan2(h[1] - a[1], h[0] - a[0]); c = max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))); t += side * math.acos(c)
    return (a[0] + l1 * math.cos(t), a[1] + l1 * math.sin(t)), h, over


def limb(p, a, b, r0, r1, tn):
    dx, dy = b[0] - a[0], b[1] - a[1]; n = dx * dx + dy * dy or 1; k = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / n, 0, 1); qx, qy = a[0] + dx * k, a[1] + dy * k; r = r0 + (r1 - r0) * k; d = np.hypot(XX - qx, YY - qy)
    p.put(d <= r, O); s = ((XX - qx) * -.6 + (YY - qy) * -.8) / np.maximum(r - 1, .5); i = d <= r - 1; p.put(i, tn[1]); p.put(i & (s > .35), tn[2]); p.put(i & (s < -.4), tn[0])


def fist(p, h, sk, big=False):
    x, y = round(h[0] - (3 if big else 2.5)), round(h[1] - (3 if big else 2.5))
    for j, r in enumerate(['.oooo.', 'o233uo', 'o2321o', 'o3221o', 'o2111o', '.oooo.'] if big else ['.ooo.', 'o32uo', 'o321o', 'o211o', '.ooo.']):
        for i, c in enumerate(r):
            if c != '.' and 0 <= y + j < CH and 0 <= x + i < CW: p.a[y + j, x + i] = hx({'o': O, '1': sk[0], '2': sk[1], '3': sk[2], 'u': sk[1]}[c])


_B, FAULT = {}, []
def figure(who, f, q, tool=None, behind=None, over=False):
    """(B, F). q, always as if facing E (W is turned round here): n and f the two hands in the 48 x 64 frame, tip (the trunk forward at the shoulders, px), up (the knees give, px down), nod, x (a shift),
    side (the elbows); tool(p, near hand, far hand) lies between the body and the near arm. Side on the near arm, the tool and the far fist are F; from behind all is B; from the front the arms and tool are F
    over: the arms and the tool go into B too (nothing stands before them)"""
    w = WHO[who]; tip, up, nod, sh = q.get('tip', 0), round(q.get('up', 0)), round(q.get('nod', 0)), round(q.get('x', 0)); hip = 49; big = who in ('hollis', 'abel', 'otto'); g = -1 if f == 'W' else 1
    X = (lambda x: 47 - x + w['w']) if f == 'W' else (lambda x: x)
    L = _B.setdefault((who, f), parts(who, f)); B, F = Pic(), Pic(); F = B if over else F
    sd = q.get('side', (1, 1) if f in 'EW' else (1, -1)); got = []
    for h, s, e in ((q['n'], w['near'], sd[0]), (q['f'], w['far'], sd[1])):
        a = (X(s[0]) + (tip + sh) * g + OX, s[1] + up + OY); j, k, o = joint(a, (X(h[0] + sh) + OX, h[1] + OY), *w['b'], e * g); got.append((a, j, k)); o > 1.2 and FAULT.append((who, round(o, 1), tuple(round(v, 1) for v in h)))

    def arm(p, i, hand=True):
        a, e, h = got[i]; k = math.dist(e, h) or 1; u = (h[0] - (h[0] - e[0]) / k * 1.2, h[1] - (h[1] - e[1]) / k * 1.2)
        limb(p, e, u, w['r'][1] - .1, w['r'][1] - .4, w['fo']); limb(p, a, e, w['r'][0], w['r'][0] - .3, w['sl']); hand and fist(p, h, w['sk'], big)

    def body(gr):
        for k, im in L:
            if k not in gr: continue
            a = np.asarray(im); b = np.zeros_like(a)
            if k == 'H': b = np.roll(np.roll(a, round(tip * 1.1) * g, 1), up + nod, 0)
            else:
                for y in range(64):
                    d, Y = (round(tip * min(1, (hip - y) / 9)) * g, y + up) if y <= hip else (0, y)
                    if y > hip and y <= hip + up: continue
                    if 0 <= Y < 64: b[Y] = np.roll(a[y], d, 0)
                for y in range(hip + up + 1, hip + 1): b[y] = a[hip]                       # on their toes: the waist goes on
            B.img(b, OX + sh * g, OY)
    Hn = [k[2] for k in got]
    if f in 'EW':
        arm(B, 1, False); behind and behind(B, *Hn); body('BH'); tool and tool(F, *Hn); q.get('ff', 1) and fist(F, Hn[1], w['sk'], big); arm(F, 0)
    elif f == 'N': tool and tool(B, *Hn); arm(B, 0); arm(B, 1); body('BH')
    else: body('BH'); behind and behind(F, *Hn); arm(F, 0); arm(F, 1); tool and tool(F, *Hn)
    return B, F, Hn


ease = lambda t, k: {'in': t * t, 'out': 1 - (1 - t) ** 2, 'io': t * t * (3 - 2 * t), 'lin': t, 'hit': t ** 3}[k]
def mix(a, b, t): return tuple(mix(x, y, t) for x, y in zip(a, b)) if isinstance(b, tuple) else (a + (b - a) * t if isinstance(b, (int, float)) and not isinstance(b, bool) and isinstance(a, (int, float)) else b)
def play(base, keys, ms=70):
    """from base through keys [(ms, ease, {pose}, event)]: [(pose, ms since the start, event)]; an unnamed value stays"""
    out, prev, t0 = [], dict(base), 0
    for k in keys:
        d, e, q = k[:3]; ev = k[3] if len(k) > 3 else 0; cur = dict(prev, **q); n = max(1, round(d / ms))
        for i in range(1, n + 1): out.append(({z: mix(prev.get(z, cur[z]), cur[z], ease(i / n, e)) for z in cur}, t0 + i * ms, ev if i == n else 0))
        prev = cur; t0 += n * ms
    return out, prev


WORK = {}                                                       # id -> function giving {seq: [(B, F, ms, event), ...], ...}, props {name: (picture, x, y from its own foot)}
def work(f): WORK[f.__name__] = f; return f


def film(who, base, seqs, draw, hang):
    """every row of seqs begins and ends in base; in comes from the hanging arms, out is in turned round"""
    out = {}
    for n, keys in seqs.items():
        L, end = play(hang if n == 'in' else base, keys); out[n] = [draw(q, t, n) + (70, ev) for q, t, ev in L]
        bad = {k for k in base if n != 'in' and k in end and k not in ('ta', 'j', 'side', 'c', 'k', 'kx', 'w', 'st') and np.abs(np.subtract(np.asarray(end[k], float), np.asarray(base[k], float))).max() > .01}
        if bad: FAULT.append((who, n, 'does not close:', bad))
    if 'in' in out: out['out'] = [(b, f, ms, 0) for b, f, ms, e in out['in'][::-1]] + [draw(dict(hang), 0, 'out') + (70, 0)]
    return out


# ---------------------------------------------------------------- Nell: behind her bench, facing W, at the red board; the plane is the one that lies there
@work
def nell():
    import carp_f as K
    cv = K.Cv(25, 18); K.plane(cv, 0, 0); PL = np.asarray(getattr(cv, 'a')).astype(np.uint8)
    # a bench picture's px (i, j) is her frame's (i - 68, j + 18): she stands at 92, 42 of it. The plane's near grip is at 19.5, 5 of the plane; turned round for figure(): x' = 49 - x
    base = dict(n=(29.5 - .5, 43), f=(35.5, 46), tip=0, up=0, nod=0, x=0., lift=0., cut=0., drop=0., eye=0)
    base['n'] = (49 - (87.5 - 68), 43); base['f'] = (34.5, 46.)                                  # the plane at rest
    hang = dict(base, n=(22, 51), f=(27, 51), off=1)
    d = lambda k, **q: dict(n=(29.5 + k, 43 - q.get('lift', 0)), f=(34.5 + k, 46 - q.get('lift', 0)), **q)
    back = [(280, 'io', d(-5, lift=2., tip=-1, nod=0, up=0)), (140, 'io', d(-5, lift=0., tip=0, nod=0))]
    push = [(70, 'lin', dict(up=1, nod=0), 'shave'), (490, 'in', d(5.5, tip=5, up=1, nod=1, x=1., cut=1., lift=0.)), (140, 'out', dict(tip=5.4)), (140, 'out', d(5, lift=2., tip=4, up=1, drop=1.))]
    home = [(350, 'io', d(0, lift=0., tip=0, up=0, nod=0, x=0., cut=0., drop=0.))]
    seqs = {'in': [(70, 'lin', {}), (280, 'io', dict(base, off=1)), (70, 'lin', dict(off=0))],
            'plane': back + push + home,
            'twice': back + push + [(350, 'io', d(-5, lift=1., tip=0, up=0, nod=0, x=0., cut=0., drop=0.)), (70, 'lin', d(-5, lift=0.))] + push + home,
            # she bends and looks along the board, blows off the dust, comes up
            'sight': [(420, 'io', dict(up=3, tip=3, nod=2)), (560, 'lin', {}), (210, 'io', dict(tip=4, nod=1)), (280, 'lin', {}), (420, 'io', dict(up=0, tip=0, nod=0)), (140, 'lin', {})],
            # the far hand brushes the board clean, twice
            'brush': [(210, 'io', dict(f=(37.5, 47.5), tip=3, nod=1, wipe=1)), (210, 'io', dict(f=(39.5, 48), tip=5)), (210, 'io', dict(f=(36.5, 47.5), tip=3)), (210, 'io', dict(f=(39.5, 48), tip=5)), (280, 'io', dict(f=(34.5, 46.), tip=0, nod=0, wipe=0))],
            # upright, her back straightened, a breath
            'rest': [(420, 'io', dict(tip=-1, nod=-1)), (700, 'lin', {}), (420, 'io', dict(tip=0, nod=0)), (420, 'lin', dict(nod=1)), (210, 'io', dict(nod=0))]}
    hi, lo, SH = '#ffe6b0', '#c89858', [0]

    def draw(q, t, name):
        off = q.get('off', 0)
        def plane(p, n, f):
            x, y = (OX + 0, OY + 38) if off else (round(n[0] - 19.5), round(n[1] - 5))
            if q['cut'] > .04:                                                                  # the shaving comes out of the mouth, curls over, and falls before the board
                mx, my, dr = x + 4, y + 6, q['drop']; mx -= dr * 5; my += dr * 9; m = 5 + q['cut'] * 12
                for k in range(int(m)):
                    a = k * .55; r = 1.2 + k * .16; cx, cy = mx - k * .25 - r * math.cos(a + 3), my - k * .1 + r * math.sin(a + 3); p.r(cx - 1, cy, cx, cy, hi if k % 4 else lo)
            p.img(PL, x, y)
        B, F, _ = figure('nell', 'W', q, plane)
        return B, F
    return film('nell', base, seqs, draw, hang), {}


# ---------------------------------------------------------------- Caitlyn: at the low shelves, her back to us; tins out of the crate, the cloth along the shelf
CAN = None
def _shelf():
    import store_f as K
    return np.asarray(getattr(K.MAKE['shelves'](), 'a')).astype(np.uint8)


@work
def mae():
    a = _shelf(); cans = [a[35:46, 11 + 8 * i:18 + 8 * i].copy() for i in range(6)]; dark = a[40, 60].copy()     # the shelf's six tins, 7 x 11, a pace of 8 px; the back of the shelf
    # she stands at 33, 71 of the shelf's picture: its (i, j) is her frame's (i - 9, j - 11). Tin 0 is at 2..8, 24..34; tin 1 at 10..16
    at = lambda i: (5. + 8 * i, 34.); box = [(-1., 52.), (8., 52.)]                                          # (a tin's place: its middle, its foot row): on the shelf; in the crate
    base = dict(n=(12, 51), f=(38, 41), tip=0, up=0, nod=0, side=(1, -1), h=0, j=(0., 0.), s=0., cl=1); hang = dict(base, f=(36, 51))
    w = [(140, 'io', dict(f=(x, y), s=k % 2)) for k, (x, y) in enumerate(((42.5, 35), (38.5, 35.5), (43, 36), (39, 36.5), (43, 35), (39.5, 35.5)))]
    low = [(210, 'io', dict(f=(38, 41), s=0.))]
    def stock(i):
        c, s = box[i], at(i); g = lambda p, dx=2.5: (p[0] + dx, p[1] - 5)
        return [(350, 'io', dict(n=g(c), tip=-3, up=1, nod=1)), (70, 'lin', dict(h=1, j=c), 'take%d' % i), (420, 'io', dict(n=(g(s)[0] + 1, g(s)[1] + 1), j=(s[0] + 1, s[1] + 1), tip=-1, up=-1, nod=0)), (140, 'io', dict(n=g(s), j=s, up=-2)), (70, 'lin', {}, 'put%d' % i), (70, 'lin', dict(h=0)),
                (110, 'io', dict(n=(g(s)[0] - .5, g(s)[1] - .5))), (110, 'io', dict(n=g(s))), (350, 'io', dict(n=(12, 51), tip=0, up=0)), (140, 'lin', {})]
    i0 = at(1); g0 = (i0[0] + 2.5, i0[1] - 5)
    seqs = {'in': [(70, 'lin', {}), (280, 'io', dict(base))],
            'dust': w + low, 'dustlong': w + w[:3] + [(280, 'lin', {})] + w[1:4] + low, 'stock0': stock(0), 'stock1': stock(1),
            # a tin a little to the side: the hand goes up and turns it straight
            'turn': [(350, 'io', dict(n=g0, up=-1)), (140, 'io', dict(n=(g0[0] - 1, g0[1]))), (140, 'io', dict(n=g0)), (210, 'lin', {}), (350, 'io', dict(n=(12, 51), up=0)), (140, 'lin', {})],
            # the cloth shaken out, low before her; a look along the shelf
            'shake': [(210, 'io', dict(f=(39.5, 44), nod=1, s=0.)), (70, 'lin', dict(s=1.)), (70, 'lin', dict(f=(40, 46), s=0.)), (70, 'lin', dict(f=(39.5, 44), s=1.)), (70, 'lin', dict(f=(40, 46), s=0.)), (70, 'lin', dict(f=(39.5, 44), s=1.)), (210, 'io', dict(f=(38, 41), s=0., nod=0)), (420, 'lin', {})],
            'look': [(280, 'io', dict(nod=-1, tip=1)), (560, 'lin', {}), (280, 'io', dict(tip=-1)), (560, 'lin', {}), (280, 'io', dict(tip=0, nod=0))]}

    def draw(q, t, name):
        i = int(name[-1]) if name.startswith('stock') else 0
        def jar(p, n, f):
            if q['h']:
                x, y = round(OX + q['j'][0] - 3), round(OY + q['j'][1] - 10); c = cans[i].copy()
                if y - OY + 10 > 49: c[max(0, 50 - (y - OY)):] = 0                          # (its foot is still behind the crate's side)
                p.img(c, x, y)
        B, F, H_ = figure('mae', 'N', q, jar); f = H_[1]
        if q['cl']:
            s = round(q['s']); x, y = round(f[0]), round(f[1]); B.box(x - 2, y - 3, x + 7, y + 2, '#e8e0cc', '#fff8e8', '#cfc4ac'); B.box(x + s, y + 1, x + 5 + s, y + 5, '#cfc4ac'); B.r(x + 1 + s, y + 1, x + 4 + s, y + 2, '#e8e0cc'); fist(B, f, WHO['mae']['sk'])
        return B, None
    gap = np.zeros((11, 7, 4), np.uint8); gap[:] = dark
    out = film('mae', base, seqs, draw, hang)
    can = [c[:8] for c in cans]                                                             # what shows of a tin in the crate: rows 42 to 49 of her frame
    return out, {'gap0': (gap, 2 - 24, 24 - 60), 'gap1': (gap, 10 - 24, 24 - 60), 'can0': (can[0], -4 - 24, 42 - 60), 'can1': (can[1], 5 - 24, 42 - 60)}


IR = ('#3a3c44', '#6c707a', '#a4a8b0', '#dfe2e6')
def whole(B, F):
    """one layer: he leans over the thing he works on, all of him is before it"""
    B.img(Image.fromarray(F.a), 0, 0); return None, B


# ---------------------------------------------------------------- Hollis: before the cruiser's nose, facing E, the spanner on the bolt by the radiator; it stays on the bolt when he goes
@work
def hollis():
    b = (46., 41.); L = 9.6; P = lambda th, **k: dict(n=(b[0] - L * math.sin(math.radians(th)), b[1] - L * math.cos(math.radians(th))), th=float(th), **k)
    R0 = 104; base = P(R0, f=(36, 44.5), tip=6, up=0, nod=0, off=0., held=1); hang = dict(base, n=(20, 52), f=(25, 52), tip=0, held=0)
    # off the bolt, up, on again, a pull down to where it bites, the last bit with his weight: the ring turns only while it is on
    up = [(70, 'lin', dict(off=1.)), (350, 'io', P(68, tip=6, nod=0, up=0)), (140, 'lin', dict(off=0.))]; pull = [(420, 'in', P(92, tip=7, nod=1, up=1)), (140, 'hit', P(112, tip=7.4, nod=2, up=2), 'bite'), (210, 'out', dict(tip=7))]
    home = [(70, 'lin', dict(off=1.)), (210, 'io', P(R0, tip=6, nod=0, up=0)), (140, 'lin', dict(off=0.))]
    seqs = {'in': [(70, 'lin', {}), (350, 'io', dict(base, held=0)), (70, 'lin', dict(held=1))], 'turn': up + pull + home, 'twice': (up + pull) * 2 + home,
            # it sits: he leans on it, twice, and it gives a hair
            'hard': up + [(350, 'in', P(80, tip=7, nod=1, up=1)), (210, 'hit', P(84, tip=7.6, nod=2, up=2), 'bite'), (280, 'lin', {}), (140, 'out', P(81, tip=7, up=1)), (210, 'hit', P(92, tip=7.8, up=2), 'bite'), (350, 'lin', {})] + home,
            # down with his head to see the far side of it, and a while of that
            'look': [(350, 'io', dict(tip=7.5, nod=2, up=3)), (700, 'lin', {}), (210, 'io', dict(tip=8, nod=1)), (490, 'lin', {}), (420, 'io', dict(tip=6, nod=0, up=0))],
            # upright, the hand off the spanner, his back straight; then he bends to it again
            'rest': [(70, 'lin', dict(held=0)), (490, 'io', dict(n=(20, 52), tip=0, nod=-1)), (840, 'lin', {}), (280, 'io', dict(nod=1)), (420, 'lin', {}), (420, 'io', dict(n=base['n'], tip=6, nod=0)), (70, 'lin', dict(held=1))]}
    B_ = lambda v: (v[0] + OX, v[1] + OY)

    def spanner(p, q):
        o = q['off'] * 2; c = (b[0] + OX - o, b[1] + OY - o); t = math.radians(q['th']); u = (math.sin(t), math.cos(t)); h = (c[0] - u[0] * L, c[1] - u[1] * L)
        p.rod((h[0] - u[0] * 2, h[1] - u[1] * 2), c, IR[3], None, 1); p.ell(c[0] + .5, c[1] + .5, 3.2, 3.2, IR[3]); p.r(c[0], c[1] - 1, c[0] + 1, c[1], O)

    def draw(q, t, name):
        if not q['held']: q = dict(q, th=float(R0))
        return whole(*figure('hollis', 'E', q, lambda p, n, f: spanner(p, q))[:2])
    part, rest = Pic(), Pic(); x, y = B_(b); part.box(x - 3, y + 1, x + 4, y + 7, IR[1], IR[2]); part.box(x - 1, y - 1, x + 2, y + 2, IR[2]); spanner(rest, dict(off=0., th=float(R0)))
    return film('hollis', base, seqs, draw, hang), {'part': trim(part.a), 'spanner': trim(rest.a)}


# ---------------------------------------------------------------- Miss Vance: behind her desk in the school, facing S; three library books to the left of her, the register to her right
@work
def cora():
    # a desk picture's px is (frame x + 15, frame y - 27): D, where things lie, is its row 21. The left pile's middle is 0, the right one's 42, on the register
    D = 48; CS = ('#7a3a3a', '#3f5a6e', '#5f6a3a'); ly = lambda k: D - 3 * k; ry = lambda k: D - 3 * (k + 1)
    base = dict(n=(12.5, 47.5), f=(33, 47.5), tip=0, up=0, nod=0, side=(1, -1), st=0, bx=0., by=float(D), b=0, op=0., ink=0); hang = dict(base, n=(12, 51), f=(36, 51))

    def one(i):
        k, l = 2 - i, i                                                                         # from the top of the left pile to the top of the right one
        return [(350, 'io', dict(n=(7.5, ly(k) + .5), tip=-3, nod=1)), (70, 'lin', dict(b=1, bx=0., by=float(ly(k))), 'take%d' % i), (140, 'out', dict(n=(8.5, ly(k) - 2.), by=ly(k) - 2.5, bx=1.)), (420, 'io', dict(n=(18, 49.5), f=(31, 49.5), bx=24., by=float(D), tip=0)),
                (140, 'io', dict(op=.4, n=(19, 46.5))), (140, 'lin', dict(op=1., n=(16, 49.5))), (210, 'lin', dict(f=(33, 49.5))),
                (280, 'io', dict(n=(13.5, 44.5), nod=0)), (70, 'lin', dict(st=1)), (140, 'out', dict(n=(13.5, 42))), (110, 'hit', dict(n=(13.5, 45), up=1, nod=1)), (280, 'io', dict(n=(19, 37), up=0, nod=0)), (110, 'hit', dict(n=(20, 46.5), up=1, nod=2), 'stamp'), (140, 'lin', dict(ink=1)),
                (210, 'out', dict(n=(18, 39), up=0, nod=1)), (280, 'io', dict(n=(13.5, 44.5))), (70, 'lin', dict(st=0)), (210, 'lin', dict(n=(13.5, 47.5))),
                (210, 'io', dict(op=.4, f=(30, 46.5), nod=0)), (140, 'lin', dict(op=0., f=(28, 49), ink=0)), (420, 'io', dict(bx=42., by=float(ry(l) - 1), f=(36.5, ry(l) - .5), tip=3)), (70, 'lin', dict(by=float(ry(l)), f=(36.5, ry(l) + .5)), 'put%d' % i), (70, 'lin', dict(b=0)), (350, 'io', dict(base, b=0, bx=0., by=float(D)))]
    seqs = {'in': [(70, 'lin', {}), (280, 'io', dict(base))], 'book0': one(0), 'book1': one(1), 'book2': one(2),
            # over her glasses at the benches, along the one side and the other
            'look': [(280, 'io', dict(nod=-1, tip=-1)), (700, 'lin', {}), (280, 'io', dict(tip=1)), (700, 'lin', {}), (280, 'io', dict(tip=0, nod=0)), (210, 'lin', {})],
            # the pile to her right put square with both hands
            'square': [(280, 'io', dict(tip=3, nod=1, f=(37, 46.5))), (140, 'lin', {}), (110, 'io', dict(f=(36, 46.5))), (110, 'io', dict(f=(37, 46.5))), (350, 'io', dict(f=base['f'], tip=0, nod=0)), (210, 'lin', {})],
            # nothing left to stamp: her hands on the desk, a breath
            'rest': [(420, 'io', dict(nod=1)), (560, 'lin', {}), (420, 'io', dict(nod=0)), (560, 'lin', {})]}

    def book(p, x, y, op, c):
        x, y = round(x) + OX, round(y) + OY
        if op > .5: p.box(x - 8, y - 2, x + 8, y + 3, '#efe6cc', '#fff8e4'); p.r(x, y - 1, x, y + 2, '#b8a884'); [p.r(x + a, y + d, x + a + 4, y + d, '#b8a884') for a in (-6, 2) for d in (0, 2)]
        elif op > .15: p.box(x - 1, y - 2, x + 8, y + 3, '#efe6cc', '#fff8e4'); p.box(x - 3, y - 8, x + 1, y + 3, c)
        else: p.box(x - 5, y - 1, x + 5, y + 3, c); p.r(x - 4, y + 2, x + 4, y + 2, '#efe6cc'); p.r(x - 2, y, x + 2, y, '#d8b060')

    def stamp(p, x, y): x, y = round(x), round(y); p.box(x - 1, y - 5, x + 1, y, '#a8662e'); p.box(x - 2, y + 1, x + 2, y + 4, IR[1], IR[2])
    REST = (13.5 + OX, 44.5 + OY)

    def draw(q, t, name):
        c = CS[2 - int(name[-1])] if name.startswith('book') else CS[0]

        def front(p, *_):
            if q['b']: book(p, q['bx'], q['by'], q['op'], c)
            if q['ink'] and q['op'] > .5: p.r(OX + 18, D + OY, OX + 21, D + 1 + OY, '#a8304a')
            if not q['st']: stamp(p, *REST)

        def tool(p, n, f):
            if q['st']: stamp(p, *n); fist(p, (n[0], n[1] - .5), WHO['cora']['sk'])
        if not q['b'] and min(q['n'][1], q['f'][1]) > 49.8:                                      # the arms still hang: they are behind the desk
            F = Pic(); front(F); return figure('cora', 'S', q, over=True)[0], F
        return figure('cora', 'S', q, tool, front)[:2]
    pr = {}
    for k in range(3):
        a, b = Pic(), Pic(); book(a, 0, ly(k), 0, CS[k]); book(b, 42, ry(k), 0, CS[2 - k]); pr['l%d' % k], pr['r%d' % k] = trim(a.a), trim(b.a)
    a = Pic(); stamp(a, *REST); pr['stamp'] = trim(a.a)
    return film('cora', base, seqs, draw, hang), pr


# ---------------------------------------------------------------- June: behind the window of her counter, facing S; the day's mail out of her left hand into three trays
@work
def june():
    import post_f as K
    # a counter picture's px is (frame x + 73, frame y + 4) of post_f.counter(): she stands at 8.38, 3.2 of the room, the counter at 8.35, 4
    TX = (5.5, 12.5, 19.5); MAIL = ('#a8402e', '#3f5a6e', '#5f6a3a'); D = 50
    base = dict(n=(23.5, 47.5), f=(32., 47.5), tip=0, up=0, nod=1, side=(1, -1), st=1, l=0, c=0, ov=0, dk=0); hang = dict(base, n=(12, 51), f=(36, 51), nod=0, st=0, ov=1)

    def put(k, look, c, up=0):
        x = TX[k]; return [(70, 'lin', dict(n=(25.5, 46.5))), (70, 'lin', dict(l=1, c=c)), (280, 'out', dict(n=(18.5, 44.5), nod=0 if not up else -1)), (look, 'lin', dict(nod=0 if up else 1)), (280, 'io', dict(n=(x, 40.5), nod=2, tip=-1.5 if k == 0 else 0)), (70, 'lin', dict(dk=1)), (140, 'in', dict(n=(x, 43.5))), (70, 'lin', dict(l=0, dk=0)), (70, 'out', dict(n=(x + 1, 41.5))), (210, 'io', dict(n=(23.5, 47.5), tip=0, nod=1))]
    knock = [(210, 'io', dict(n=(25, 46), f=(32, 46))), (110, 'hit', dict(n=(25, 48.5), f=(32, 48.5)), 'put'), (110, 'out', dict(n=(25, 46), f=(32, 46.5))), (110, 'hit', dict(n=(25, 48.5), f=(32, 48.5)), 'put'), (210, 'io', dict(n=base['n'], f=base['f'])), (210, 'lin', {})]
    seqs = {'in': [(70, 'lin', {}), (210, 'io', dict(n=(13, 47), f=(37, 47), nod=1)), (70, 'lin', dict(ov=0)), (210, 'io', dict(n=(17, 47.5), f=(38, 47.5))), (70, 'lin', dict(st=1)), (280, 'io', dict(base))],
            'sort': put(2, 140, 0) + put(0, 280, 1) + put(1, 140, 2), 'two': put(0, 140, 2) + put(2, 140, 1) + [(140, 'lin', {})],
            # one whose writing she knows: she holds it up, looks out of the window over it, and then it goes where the others go
            'know': put(1, 1050, 0, 1) + [(210, 'lin', {})], 'square': knock,
            'look': [(280, 'io', dict(nod=-1, tip=1)), (560, 'lin', {}), (280, 'io', dict(tip=-1)), (630, 'lin', {}), (280, 'io', dict(tip=0, nod=1)), (140, 'lin', {})]}

    def bundle(p, x, y):                                                                      # the post as the train brought it, tied with red; seen from its edge
        x, y = round(x), round(y); p.box(x - 5, y - 6, x + 6, y, '#f4ecd8'); [p.r(x - 4, y - 5 + m, x + 5, y - 5 + m, '#cfc4ac') for m in (1, 3)]; p.r(x, y - 5, x + 1, y - 1, '#a8402e')

    def letter(p, x, y, c): x, y = round(x), round(y); p.box(x - 4, y - 5, x + 4, y + 1, '#f4ecd8'); p.r(x + 2, y - 4, x + 3, y - 3, c); p.r(x - 2, y - 2, x + 1, y - 2, '#a89878')
    REST = (40, D)

    def front(p, k):
        cv = K.Cv(192, 96); K.tray(cv, 75 + k * 7, 45, k, True); p.img(Image.fromarray(np.asarray(cv.a).astype(np.uint8)), OX - 73, OY - 4)

    def draw(q, t, name):
        def mail(p, n, f):
            if q['st']:
                x, y = round(f[0]), round(f[1]) - 1; p.box(x - 7, y - 5, x + 3, y + 2, '#f4ecd8'); p.r(x - 6, y - 4, x - 6, y + 1, '#cfc4ac'); p.r(x - 4, y - 5, x - 4, y + 1, '#cfc4ac'); p.r(x + 1, y - 4, x + 1, y - 4, '#a8402e'); p.r(x - 2, y - 2, x, y - 2, '#a89878'); fist(p, f, WHO['june']['sk'])
            else: bundle(p, REST[0] + OX, REST[1] + OY)
            if q['l']: letter(p, n[0] - 1, n[1] - 1 + 3 * (q['dk'] > .5), MAIL[int(q['c'])])
            if q['dk'] > .5: front(p, min(range(3), key=lambda k: abs(TX[k] - (n[0] - OX))))
            fist(p, n, WHO['june']['sk'])
        if q['ov']:                                                                           # the arms still hang: they are behind the counter
            F = Pic(); bundle(F, REST[0] + OX, REST[1] + OY); return figure('june', 'S', q, over=True)[0], F
        return figure('june', 'S', q, mail)[:2]
    a = Pic(); bundle(a, REST[0] + OX, REST[1] + OY)
    return film('june', base, seqs, draw, hang), {'bundle': trim(a.a)}


# ---------------------------------------------------------------- the sheet and its table
def trim(a):
    m = a[..., 3] > 0
    if not m.any(): return None
    y, x = np.where(m.any(1))[0], np.where(m.any(0))[0]; return a[y[0]:y[-1] + 1, x[0]:x[-1] + 1], int(x[0]) - FX, int(y[0]) - FY


def pack(who):
    """(sheet, table): fr: [[B box], [F box] or 0], a box being [x, y, w, h, from the feet x, y]; seq: {name: [[picture, ms, event]]}; pr: {prop: box}"""
    seqs, props = WORK[who](); boxes, imgs, fr, fk, seq = {}, [], [], {}, {}
    def box(t):
        if t is None: return 0
        k = (t[0].shape, t[0].tobytes())
        if k not in boxes: boxes[k] = len(imgs); imgs.append(t[0])
        return [boxes[k], t[1], t[2]]
    for n, L in seqs.items():
        o = []
        for B, F, ms, ev in L:
            q = (json.dumps(box(trim(B.a)) if B is not None else 0), json.dumps(box(trim(F.a)) if F is not None and F is not B else 0))
            if q not in fk: fk[q] = len(fr); fr.append([json.loads(v) for v in q])
            if o and o[-1][0] == fk[q] and not ev and not o[-1][2:]: o[-1][1] += ms
            else: o.append([fk[q], ms] + ([ev] if ev else []))
        seq[n] = o
    pr = {k: box((a, x, y)) for k, (a, x, y) in props.items()}
    order = sorted(range(len(imgs)), key=lambda i: -imgs[i].shape[0]); W0 = 512; x = y = hh = 0; pos = {}
    for i in order:
        h, w = imgs[i].shape[:2]
        if x + w > W0: x, y, hh = 0, y + hh, 0
        pos[i] = (x, y, w, h); x += w; hh = max(hh, h)
    sh = np.zeros((y + hh, W0, 4), np.uint8)
    for i, (x, y, w, h) in pos.items(): sh[y:y + h, x:x + w] = imgs[i]
    full = lambda b: 0 if not b else [*pos[b[0]], b[1], b[2]]
    return Image.fromarray(sh), {'fr': [[full(b) for b in f] for f in fr], 'seq': seq, 'pr': {k: full(b) for k, b in pr.items()}}


if __name__ == '__main__':
    root = sys.argv[1]; js = os.path.join(root, 'src/work3.js'); ids = sys.argv[2:] or list(WORK)
    for who in ids:
        FAULT.clear(); im, tab = pack(who); p = os.path.join(root, 'spr/v3/people/%s_w.png' % who); im.save(p, optimize=True)
        s = open(js).read(); line = 'W3F.%s=%s;' % (who, json.dumps(tab, separators=(',', ':')).replace('"', "'").replace("'fr'", 'fr').replace("'seq'", 'seq').replace("'pr'", 'pr')); L = s.split('\n'); k = next((i for i, l in enumerate(L) if l.startswith('W3F.%s=' % who)), None)
        if k is None: L.insert(next(i for i, l in enumerate(L) if l.startswith('// (end of the pictures)')), line)
        else: L[k] = line
        open(js, 'w').write('\n'.join(L)); print(who, im.size, os.path.getsize(p) // 1024, 'kB,', len(tab['fr']), 'pictures,', {k: sum(b[1] for b in v) for k, v in tab['seq'].items()}, 'faults:', sorted(set(map(str, FAULT)))[:5])
