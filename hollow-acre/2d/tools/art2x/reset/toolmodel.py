"""toolmodel.py: his and her tools, one little model each, in numbers (OWNER_QUEUE 150, 151). Every facing and every frame of a swing is
this model turned in space and looked at by one camera; no side has a drawing of its own, and nothing is ever stretched.

Lengths are px (32 to a metre). In space: right, up, towards us. The camera looks down at CAM, so a height shows as .84 of itself, a depth as .54,
and nothing longer than it is. A swing turns in a standing plane: `az` is the plane's way off his facing (degrees; facing S and N towards the
screen's right, side on towards us), `el` the handle's way in it from the hand to the head: 0 level before him, 90 straight up, 145 back over
his shoulder, -30 down to the ground. `grip` is how far from the handle's butt the near hand holds: hands slide, the handle stays."""
import math
import limb as B

CAM = (.839, .545)
LIGHT = (-.5, .72, .48)
MODEL = {
    # handle: length (butt to head); head: see each shape. bend: the angle between the head and the handle, towards him
    'hoe': dict(handle=34, neck=3.2, rod=1.1, width=(8.4, 9.2), height=8.4, thick=1.5, bend=78),
    'axe': dict(handle=27, poll=3.4, blade=9.6, eye=4.4, edge=9.4, thick=(2.8, 1.0)),
    'pick': dict(handle=28, half=10.5, thick=2.2, wide=(3.9, 1.3), curve=24),
    # butt, reel: where the two hands hold it, from its butt; off: how far under the rod the reel hangs, size: its radius, crank: the middle of its handle's way round, under the rod, and how far out that goes (the fist on it touches the rod all the way);
    # stiff: as far as here it never bends
    'rod': dict(handle=38, butt=4.4, reel=10.6, off=3.3, size=1.9, crank=(1.5, 1.8), stiff=14, thick=22),
    'can': dict(body=(4.5, 6.6), rim=-6.2, spout=((3.6, -11.2), (11.4, -5.6)), thick=(1.45, 1.05), rose=(2.5, 1.3), arch=(3.7, .7)),
}
FACE = {'E': (1, 0), 'W': (-1, 0), 'S': (0, 1), 'N': (0, -1)}
dot3 = lambda p, q: sum(a * b for a, b in zip(p, q))


def add(p, *vs):
    x, y, z = p
    for k, v in vs:
        x += v[0] * k; y += v[1] * k; z += v[2] * k
    return x, y, z



scr = lambda v: (v[0], v[2] * CAM[1] - v[1] * CAM[0])
near = lambda v: v[2] * CAM[0] + v[1] * CAM[1]
n4 = lambda x, y: ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))


def axes(f, el, az=0., roll=0.):
    """the handle's way h, the way n its leading side looks, the way w across the swing; roll: turned round the handle, the edge from below to his left"""
    fx, fz = FACE[f]; sx, sz = (1, 0) if f in 'SN' else (0, 1)
    q, e = math.radians(az), math.radians(el)
    ax, az_ = fx * math.cos(q) + sx * math.sin(q), fz * math.cos(q) + sz * math.sin(q)
    c, s = math.cos(e), math.sin(e)
    h, n, w = (ax * c, s, az_ * c), (ax * s, -c, az_ * s), (-az_, 0, ax)
    if roll:
        a, b = math.cos(math.radians(roll)), math.sin(math.radians(roll)) * (-1 if f == 'W' else 1)
        n, w = tuple(a * p - b * q for p, q in zip(n, w)), tuple(a * q + b * p for p, q in zip(n, w))
    return h, n, w


class Solid:
    """points of surfaces, the nearest one seen, sixteen to a pixel"""
    N = 4

    def __init__(self, x, y):
        self.at, self.buf = (x, y), {}

    def dot(self, p, nrm, part, tag=0.):
        if nrm[2] * CAM[0] + nrm[1] * CAM[1] < -.03:
            return
        N = self.N; d = p[2] * CAM[0] + p[1] * CAM[1]
        k = (math.floor((self.at[0] + p[0] + .5) * N), math.floor((self.at[1] + p[2] * CAM[1] - p[1] * CAM[0] + .5) * N))
        if k not in self.buf or self.buf[k][0] < d - 1e-6:
            self.buf[k] = (d, part, dot3(nrm, LIGHT) / (math.sqrt(dot3(nrm, nrm)) or 1), tag)

    def slab(self, o, u, v, inside, box, part, step=.2):
        """a flat piece in the plane of u and v round o: inside(a, b) -> its thickness there, or 0"""
        w = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        a0, a1, b0, b1 = box; na, nb = int((a1 - a0) / step) + 1, int((b1 - b0) / step) + 1
        T = {(i, j): inside(a0 + i * step, b0 + j * step) for i in range(na) for j in range(nb)}
        for (i, j), t in T.items():
            if not t:
                continue
            a, b = a0 + i * step, b0 + j * step; p = add(o, (a, u), (b, v))
            for g in (1, -1):
                self.dot(add(p, (g * t / 2, w)), tuple(g * c for c in w), part, (a, b))
            out = [q for q in n4(i, j) if not T.get(q)]
            if out:
                nr = add((0, 0, 0), *[(q[0] - i, u) for q in out], *[(q[1] - j, v) for q in out])
                for k in range(int(t / step) + 2):
                    self.dot(add(p, (min(k * step, t) - t / 2, w)), nr, part, (a, b))

    def tube(self, p, q, r0, r1, part, cap=None):
        """a round piece from p to q; cap: the part its far end is"""
        d = add(q, (-1, p)); L = math.sqrt(dot3(d, d)); d = tuple(c / L for c in d)
        e = (0, 1, 0) if abs(d[1]) < .9 else (1, 0, 0)
        a = (d[1] * e[2] - d[2] * e[1], d[2] * e[0] - d[0] * e[2], d[0] * e[1] - d[1] * e[0]); m = math.sqrt(dot3(a, a)); a = tuple(c / m for c in a)
        b = (d[1] * a[2] - d[2] * a[1], d[2] * a[0] - d[0] * a[2], d[0] * a[1] - d[1] * a[0])
        ring = [(math.cos(t * math.pi / 36), math.sin(t * math.pi / 36)) for t in range(72)]
        for i in range(int(L / .2) + 2):
            t = min(1., i * .2 / L)
            for c, s in ring:
                nr = add((0, 0, 0), (c, a), (s, b)); self.dot(add(p, (t * L, d), (r0 + (r1 - r0) * t, nr)), nr, part, t)
        for o, g, r, nm in ((p, -1, r0, part), (q, 1, r1, cap or part)):
            for i in range(int(r / .2) + 2):
                k = min(i * .2, r)
                for c, s in ring:
                    self.dot(add(o, (k * c, a), (k * s, b)), tuple(g * x for x in d), nm, k)

    def box(self, parts=None):
        """where the model ends on the screen: (left, top, right, bottom)"""
        P = [k for k, q in self.buf.items() if not parts or q[1] in parts]
        return tuple(g(p[i] for p in P) / self.N + (g is max) / self.N - .5 for g in (min, max) for i in (0, 1))

    def cells(self, need=7, love=()):
        """{pixel: (part, light, tag)}: a pixel is the part most of it shows; the parts in `love` win a little early"""
        C, out = {}, {}
        for (X, Y), q in self.buf.items():
            C.setdefault((X // self.N, Y // self.N), []).append(q)
        for p, qs in C.items():
            W = {}
            for q in qs:
                W[q[1]] = W.get(q[1], 0) + (1.5 if q[1] in love else 1)
            if len(qs) >= need or len(qs) >= need - 2 and max(W, key=W.get) in love:
                k = max(sorted(W), key=W.get); mine = [q for q in qs if q[1] == k]
                tag = mine[len(mine) // 2][3]
                out[p] = (k, sum(q[2] for q in mine) / len(mine), tag)
        return {p: c for p, c in out.items() if any(q in out for q in n4(*p))}


def tone(v, p, m):
    """metal: one grey for every face, a light line where it ends up or left, a dark one down or right; darker only turned right away"""
    x, y = p; up, dn = (x - 1, y) not in m or (x, y - 1) not in m, (x + 1, y) not in m or (x, y + 1) not in m
    return 'b' if v < -.25 or dn and not up else 'l' if up and not dn or v > .86 else 'm'




def hoe_head(S, end, h, n, w):
    M = MODEL['hoe']; b = math.radians(M['bend']); d = add((0, 0, 0), (-math.cos(b), h), (math.sin(b), n))
    w0, w1 = M['width']

    def ins(a, c):
        if a < M['neck']:       # (the thin neck the plate hangs from)
            return M['thick'] if abs(c) <= M['rod'] else 0
        return M['thick'] if abs(c) <= (w0 + (w1 - w0) * (a - M['neck']) / (M['height'] - M['neck'])) / 2 else 0
    S.slab(end, d, w, ins, (-1, M['height'], -w1 / 2, w1 / 2), 'head')
    return lambda t: 'e' if t[0] > M['height'] - 1.2 else 's' if t[0] < M['neck'] - .4 else '', add(end, (M['height'], d))


def axe_head(S, end, h, n, w):
    M = MODEL['axe']; L, E = M['blade'], M['edge'] / 2; o = add(end, (-M['eye'] / 2, h))

    def ins(v, u):
        if v < 1.4:
            return M['thick'][0] if abs(u) <= M['eye'] / 2 else 0
        k = (v - 1.4) / (L - 1.4)
        top = M['eye'] / 2 - .5 + (E - 1.4) * k ** 1.5; low = M['eye'] / 2 - .5 + (E - .6) * k ** 1.3
        return M['thick'][0] + (M['thick'][1] - M['thick'][0]) * k if -low <= u <= top and v <= L - .06 * u * u else 0
    S.slab(o, n, h, ins, (-M['poll'], L, -E - 1.5, E + 1.5), 'head')
    return lambda t: 'e' if t[0] > L - .06 * t[1] ** 2 - 1.3 else 's' if abs(t[0]) < 1.5 else '', add(o, (L, n))


def pick_head(S, end, h, n, w):
    M = MODEL['pick']; o = add(end, (-1.6, h)); H = M['half']; a, b = M['wide']
    mid = lambda v: -v * v / M['curve']
    ins = lambda v, u: (M['thick'] if abs(u - mid(v)) <= (a + (b - a) * abs(v) / H) / 2 else 0) if abs(v) <= H else 0
    S.slab(o, n, h, ins, (-H, H, -H * H / M['curve'] - 1.5, 2.6), 'head')
    return lambda t: 'e' if abs(t[0]) > H - 1.3 else 's' if abs(t[0]) < 1.4 else '', add(o, (H, n), (mid(H), h))


HEAD = {'hoe': hoe_head, 'axe': axe_head, 'pick': pick_head}


def draw(tool, f, G, el, az=0., grip=8., sag=0., roll=0., pull=(.5, 0, -.87)):
    """the tool with the near hand's place on it at the screen's point G -> dict(px, wood: its handle's pixels, at(t): the point t px up the
    handle from that hand, foot: where its edge or point is, tip, says: what the model must show here)"""
    M = MODEL[tool]; h, n, w = axes(f, el, az, roll); L = M['handle']; hs = scr(h)
    at = lambda t: (G[0] + hs[0] * t, G[1] + hs[1] * t)
    if tool == 'rod':
        return pole(M, f, G, h, n, grip, sag, pull)
    S = Solid(*G); end = tuple(c * (L - grip) for c in h)
    ink, foot = HEAD[tool](S, end, h, n, w)
    C = S.cells(); head = {p: ink(t) or tone(v, p, C) for p, (k, v, t) in C.items()}
    line = B.outline(set(head)); wood = B.haft(at(-grip), at(L - grip - .5))
    px = {**wood, **{p: 'o' for p in line}, **head}
    F = scr(foot)
    return dict(G=G, px=px, wood=wood, head=set(head), at=at, foot=(G[0] + F[0], G[1] + F[1]), says=math.hypot(*hs) * L, h=hs, box=S.box(), ends=(at(-grip), at(L - grip - .5)))


def pole(M, f, G, h, n, grip, bend, pull):
    """the rod, one length and one way of bending from every side: stiff to M['stiff'], from there it gives way more and more towards `pull` (before him, to his
    right, up), by `bend` degrees at the tip. Drawn as a line one pixel wide with its dark side as far as M['thick'], then alone; the reel hangs under it"""
    fx, fz = FACE[f]; rx, rz = -fz, fx                     # (his right hand's side)
    if f == 'W':                                          # (W is E mirrored, and so is his right side)
        rx, rz = 0, 1
    if f == 'E':
        rx, rz = 0, 1
    p = (pull[0] * fx + pull[1] * rx, pull[2], pull[0] * fz + pull[1] * rz); k = dot3(p, h); p = add(p, (-k, h)); m = math.sqrt(dot3(p, p)) or 1; p = tuple(c / m for c in p)
    L, S0, st = M['handle'], M['stiff'], .25; q = tuple(-grip * c for c in h); P = []; b = math.radians(bend); i = 0
    while i * st <= L:
        t = i * st; P.append((t, q)); a = b * max(0., (t - S0) / (L - S0)) ** 1.3; q = add(q, (st * math.cos(a), h), (st * math.sin(a), p)); i += 1
    X = [(t, (G[0] + s[0], G[1] + s[1])) for t, v in P for s in (scr(v),)]
    at = lambda t: X[max(0, min(len(X) - 1, int(round((t + grip) / st))))][1] if t + grip >= 0 else tuple(G[i] + scr(h)[i] * t for i in (0, 1))
    core, thick = [], set()
    for (t, a), (_, z) in zip(X, X[1:] + X[-1:]):
        c = (math.floor(a[0] + .5), math.floor(a[1] + .5))
        if c not in core:
            if len(core) > 1 and abs(core[-2][0] - c[0]) == 1 and abs(core[-2][1] - c[1]) == 1:
                core.pop()
            core.append(c)
        if t < M['thick']:
            thick.add((c[0] + 1, c[1]) if abs(z[1] - a[1]) > abs(z[0] - a[0]) else (c[0], c[1] + 1))
    tip = core[-1]; px = {c: 'w' for c in thick - set(core)}; px.update({c: 'v' for c in core})
    px = {**{c: 'o' for c in B.outline(set(px)) if math.dist(c, tip) > 1.5 or len(core) < 6}, **px, **{c: 'o' for c in core[-2:]}}
    wood = dict(px)
    hub = add((0, 0, 0), (M['reel'] - grip, h), (M['off'], n)); s = scr(hub); c = (G[0] + s[0], G[1] + s[1])
    reel = {(x, y) for x in range(int(c[0]) - 4, int(c[0]) + 6) for y in range(int(c[1]) - 4, int(c[1]) + 6) if (x - c[0]) ** 2 + (y - c[1]) ** 2 <= M['size'] ** 2}
    px.update({z: 'o' for z in B.outline(reel) if px.get(z) not in ('v', 'w')})
    px.update({(x, y): 'i' if x + y < c[0] + c[1] - 1.2 else 'r' if x + y < c[0] + c[1] + .8 else 'g' for x, y in reel})

    def crank(deg):
        """where the reel's handle is, turned by deg"""
        a = math.radians(deg); u, r = M['crank']; s = scr(add((0, 0, 0), (M['reel'] - grip + r * math.cos(a), h), (u + r * math.sin(a), n))); return G[0] + s[0], G[1] + s[1]
    line = [z for _, z in X]
    return dict(G=G, px=px, wood=wood, head=reel, at=at, foot=tip, h=scr(h), butt=line[0], end=line[-1], line=line, core=core, crank=crank, hub=c, says=sum(math.dist(a, z) for a, z in zip(line, line[1:])))


def rod_faults(d):
    """the drawn rod against its model: every pixel of it on the model's line, no gap, its ends where the model's are; never longer than itself"""
    out = []; far = max(min(math.dist(c, p) for p in d['line']) for c in d['core'])
    if far > .75:
        out.append('rod: a pixel %.1f px off its line' % far)
    if any(max(abs(a[0] - b[0]), abs(a[1] - b[1])) > 1 for a, b in zip(d['core'], d['core'][1:])):
        out.append('rod: a gap in it')
    for n, a, b in (('butt', d['core'][0], d['butt']), ('tip', d['foot'], d['end'])):
        if math.dist(a, b) > 1.1:
            out.append('rod: its %s %.1f px off' % (n, math.dist(a, b)))
    if d['says'] > MODEL['rod']['handle'] + .01:
        out.append('rod longer than itself')
    return out


def can(f, G, pitch, az=0.):
    """the can with the top of its handle in the hand at G, tipped forward by `pitch` -> dict(px, foot: the middle of its rose, says)"""
    M = MODEL['can']; a, u, w = axes(f, -pitch, az); u = tuple(-c for c in u); o = (0, 0, 0)
    P = lambda x, y, s=0.: add(o, (x, a), (y, u), (s, w))
    S = Solid(*G); R, H = M['body']; T = M['rim']; up = P(0, 1); dn = P(0, -1)
    for i in range(160):
        c, s = math.cos(math.pi * i / 80), math.sin(math.pi * i / 80); nr = P(c, 0, s)
        for j in range(int(H / .15) + 1):
            S.dot(P(R * c, T - min(H, j * .15), R * s), nr, 'body', min(1., j * .15 / H))
        for j in range(24):
            r = R * j / 23; rim = r > R - .9
            S.dot(P(r * c, T - (0 if rim else .8), r * s), up, 'rim' if rim else 'in'); S.dot(P(r * c, T - H, r * s), dn, 'foot')
    (x0, y0), (x1, y1) = M['spout']; S.tube(P(x0, y0), P(x1, y1), *M['thick'], 'spout')
    d = (x1 - x0, y1 - y0); L = math.hypot(*d); d = (d[0] / L, d[1] / L); rr, deep = M['rose']
    S.tube(P(x1 - d[0] * .3, y1 - d[1] * .3), P(x1 + d[0] * deep, y1 + d[1] * deep), rr - .5, rr, 'cup', 'rose')
    hw, hr = M['arch']; pts = []
    for i in range(41):
        t = math.pi * i / 40; e = 1 / max(abs(math.cos(t)), abs(math.sin(t))) ** .6; pts.append((hw * math.cos(t) * e, T + min(1., math.sin(t) * e) * -T))
    for p, q in zip(pts, pts[1:]):
        S.tube(P(*p), P(*q), hr, hr, 'arch')
    C = S.cells(love=('arch',)); px, depth = {}, {'arch': 3, 'rose': 4, 'cup': 4, 'spout': 2, 'body': 1, 'rim': 1, 'in': 0, 'foot': 1}
    for p, (k, v, t) in C.items():
        px[p] = ('g' if (p[0] + 2 * p[1]) % 3 == 0 else 'i') if k == 'rose' else ('r' if v > .35 else 'g') if k == 'cup' else 'b' if k in ('in', 'foot') else 'l' if k == 'rim' else tone(v, p, {q for q in C if C[q][0] == k})
        if k == 'body' and .4 < t < .56:
            px[p] = 'b' if v > -.25 else 's'
        if any(q in C and depth[C[q][0]] > depth[k] and (C[q][0] != 'arch' or k == 'in') and depth[k] < 4 for q in n4(*p)):
            px[p] = 'o' if k != 'in' else 's'
    px.update({q: 'o' for q in B.outline(set(C))})
    F = scr(P(x1 + d[0] * deep, y1 + d[1] * deep)); s0, s1 = scr(P(x0, y0)), scr(P(x1, y1))
    return dict(G=G, px=px, foot=(G[0] + F[0], G[1] + F[1]), says=math.dist(s0, s1), mouth=(G[0] + (s1[0] + F[0]) / 2, G[1] + (s1[1] + F[1]) / 2), cells=C, box=S.box(('body', 'rim', 'in', 'foot')))


def check(tool, d):
    """where a drawing leaves its model (OWNER_QUEUE 151), measured in the drawn pixels: every end of the handle, every side of the head and of the
    can's body and both ends of its spout lie where the model has them from there, one pixel off at most; the handle is two pixels thick"""
    out = []

    def sides(P, box, n):
        got = (min(p[0] for p in P) - .5, min(p[1] for p in P) - .5, max(p[0] for p in P) + .5, max(p[1] for p in P) + .5)
        for g, b, side in zip(got, box, ('left', 'top', 'right', 'foot')):
            if abs(g - b) > 1.01:
                out.append('%s: its %s %.1f px off' % (n, side, g - b))
    if tool == 'can':
        C = d['cells']; sides([p for p in C if C[p][0] in ('body', 'rim', 'in', 'foot')], d['box'], 'body')
        R = [p for p in C if C[p][0] in ('rose', 'cup')]; m = tuple((min(p[i] for p in R) + max(p[i] for p in R)) / 2 for i in (0, 1))
        if math.dist(m, d['mouth']) > 1.5:
            out.append('rose %.1f px from the spout\'s end' % math.dist(m, d['mouth']))
        if d['says'] > math.dist(*MODEL['can']['spout']) + .01:
            out.append('spout longer than itself')
        return out
    if tool == 'rod':
        return rod_faults(d)
    u = d['h']; m = math.hypot(*u); u = (u[0] / m, u[1] / m); core = [p for p, c in d['wood'].items() if c in 'hM']
    for t, e in ((d['ends'][0], -1), (d['ends'][1], 1)):
        k = max(core, key=lambda p: e * (p[0] * u[0] + p[1] * u[1])); g = (k[0] - t[0]) * u[0] + (k[1] - t[1]) * u[1]
        if abs(g) > 1.3:
            out.append('handle: its %s %.1f px off' % ('head end' if e > 0 else 'butt', g * e))
    b = [-p[0] * u[1] + p[1] * u[0] for p in core]
    if max(b) - min(b) > 2.6:
        out.append('handle %.1f px thick' % (max(b) - min(b)))
    sides(d['head'], d['box'], 'head')
    return out
