"""vehicles_f.py: the vehicles as solid things, in px (a pace is 32). x to the front, y to the right side, z up. vehicles.py draws them.
Nobody's make: a plain red saloon of the seventies and a farm pickup twenty years older."""
import math
import numpy as np
from vehicles import FLAT, Model, open_door

CHR = ['#262735', '#4a5064', '#7f8899', '#b3bcc2', '#dfe4de', '#fffaf0']
TYR = ['#110e14', '#1d1a22', '#2b2831', '#3d3a44', '#57545e', '#75737b']
GLS = ['#121826', '#1d2c3d', '#34505f', '#6d9aa0', '#c4e4da', '#f2fbf0', '#263849']
GUM = ['#120e16', '#1f1a24', '#2c2733', '#3d3846', '#4c4756', '#5c5766']
MUD = ['#2c1c18', '#4a3228', '#694a38', '#86644a', '#a5835f', '#bd9d76']
COMMON = dict(chr=CHR, tyre=TYR, glass=GLS, gum=GUM, mud=MUD, black=['#100c12', '#19141b', '#231d26', '#302a34', '#403a45', '#524c58'],
              lamp=['#5c4a34', '#a8936a', '#dccb98', '#f4eac0', '#fffbe2', '#ffffff'], amber=['#54220e', '#92400f', '#c96a16', '#ee9a2c', '#ffcb62', '#fff0ae'],
              tail=['#3a0a12', '#66101a', '#9c1a20', '#cf2f28', '#f4604a', '#ffb090'], plate=['#4a4438', '#8d8468', '#c4b98f', '#e8dfb8', '#f8f2d4', '#fffbe8'],
              seat=['#1c1218', '#2e1f22', '#48302c', '#634238', '#7c5646', '#96705a'], wall=['#5c564e', '#8c8474', '#b8ae98', '#ddd4bc', '#f0ead4', '#fffbe8'])


def hsh(a, b, k=0):
    v = np.sin(a * 127.1 + b * 311.7 + k * 74.7) * 43758.5453
    return v - np.floor(v)


def lumps(a, b, k=0):
    """soft noise of the paint's own place, so that dirt stays where it is while the car turns"""
    i, j = np.floor(a), np.floor(b)
    u, v = a - i, b - j
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (hsh(i, j, k) * (1 - u) + hsh(i + 1, j, k) * u) * (1 - v) + (hsh(i, j + 1, k) * (1 - u) + hsh(i + 1, j + 1, k) * u) * v


def bent(z0, z1, k, wide=None):
    """what a hand does and a lens can't. From the side the cabin leans in toward its roof (by k), so that the roof is shallow and the windows tall; from the ends it is as wide as it is.
    wide: seen from an end, nothing at the far end stands out past this"""
    def f(P, cs, sn):
        P = P.copy()
        w = np.clip((P[..., 2] - z0) / (z1 - z0), 0, 1.15)
        P[..., 1] *= 1 - k * min(1, abs(cs) * 1.25) ** 2 * w
        if wide and abs(cs) < FLAT:                                                          # (only where no side wheel is drawn: the game sets the wheels itself, and they don't bend)
            far = np.clip(-np.sign(sn) * P[..., 0] / 12 - .6, 0, 1)
            y = np.abs(P[..., 1])
            P[..., 1] = np.sign(P[..., 1]) * (y - np.maximum(0, y - wide) * far)
        return P
    return f


def ring(w, sill, crease, top, sh=2.6, crown=1.2):
    return [(w * .90, sill), (w, crease - 4), (w + .4, crease), (w * .975, top - sh), (w * .90, top), (0, top + crown)]


def at_side(m, P, y0, z0, y1, z1, side, **k):
    """a pane or a panel in the slanting side of a cabin: its corners as (x, z)"""
    m.face([(x, side * (y0 + (y1 - y0) * (z - z0) / (z1 - z0)), z) for x, z in P], n=(0, side * (z1 - z0), y0 - y1), **k)


# ---------------------------------------------------------------- the red car, and its numbers
# cab = foot and roof of the windscreen, foot and roof of the back pane; doors = the seams (the last one stops over the wheel); win = the side panes
CAR = dict(body=['#33101a', '#5c1522', '#8a1e29', '#b32b2d', '#cd4336', '#f0866a', '#db5643'], cab=(25, 1, -46, -31), roof=(46.4, 48.4), doors=((19.5, 9), (-12.5, 9), (-30, 21)), grips=(-10, -28),
           win=([(17.5, 31.5), (-11, 31.5), (-11, 45), (-1.5, 45)], [(-14.5, 31.5), (-39.5, 31.5), (-27.5, 45), (-14.5, 45)]), seats=((-8, 38), (-32, 37)), boot=1, gleam=(-22, 4.4))


def redcar(door=None, K=CAR):
    m = Model(dict(COMMON, body=K['body'], cream=['#54452f', '#85714e', '#b39d70', '#d9c796', '#efe3bb', '#fffae0', '#f6edcb'], wood=['#2e1a12', '#523020', '#6e4328', '#8a5832', '#a87444', '#c89a64']))
    m.gap = 5
    W = 28.5
    FX, RX, R = 39, -38, 11
    arch = lambda c: (np.abs(c[..., 1]) > 18) & ((np.hypot(c[..., 0] - FX, c[..., 2] - R) < 13) | (np.hypot(c[..., 0] - RX, c[..., 2] - R) < 13))
    st = [(-61, ring(W * .92, 13, 20, 29)), (-58, ring(W * .98, 10, 20, 30.2)), (-37, ring(W, 8, 20, 30.8)), (24, ring(W, 8, 20, 30)), (44, ring(W, 8, 19.6, 27.6)), (57, ring(W * .965, 10, 19, 25)), (61.5, ring(W * .89, 13, 18.4, 23.2))]
    m.loft(st, [('body', 0), ('body', 0), ('body', 0), ('body', 1), ('body', 0)], 'body', ('body', 'body'), arch)
    for sg in (1, -1):                                                                       # the wells, and the floor between the wheels
        for X in (FX, RX):
            m.face([(X - 14, sg * 15, 3), (X + 14, sg * 15, 3), (X + 14, sg * 15, 24.5), (X - 14, sg * 15, 24.5)], 'black', 'well', (0, sg, 0), tone=1)
            m.wheels.append((X, sg * 29.4, R, 8, X > 0, dict(rim=6.2, mat='chr', ring='wall', rt=3, holes=4, at=4.4, hole=1.1, hub=2.4, hubmat='chr', ht=5)))
        m.face([(-56, sg * 23, 5), (56, sg * 23, 5), (56, sg * 23, 12), (-56, sg * 23, 12)], 'black', 'well', (0, sg, 0), tone=1)
        P = [(x, sg * (W + .4) * k, 20.2) for x, k in ((-56, .99), (-51.5, .99))], [(x, sg * (W + .4), 20.2) for x in (-24.5, 25.5)], [(52.5, sg * (W + .4) * .975, 20.2), (56, sg * (W + .4) * .97, 19.6)]
        for x, z in K['doors']:
            m.lines([(x, sg * W * .9, 30), (x, sg * W * .98, 27.4), (x, sg * W, z)], None, -2, 1.5, (0, sg, .3))
        for a, b in P:
            m.line(a, b, 'chr', 4, 2, (0, sg, 0))                                            # the chrome strip along the side, over the seams of the doors: one line
        if K.get('planks'):                                                                 # boards along its side, in a light frame
            for a, b in ((-56, -51.5), (-25, 25), (52.5, 55)):
                m.face([(a, sg * (W + .5) * (.99 if a < -50 or a > 50 else 1), 13), (b, sg * (W + .5) * (.99 if a < -50 or a > 50 else 1), 13), (b, sg * (W + .5) * (.99 if a < -50 or a > 50 else 1), 19.6), (a, sg * (W + .5) * (.99 if a < -50 or a > 50 else 1), 19.6)], 'wood', 'body', (0, sg, 0), tone=3, lift=.3)
            m.line((-25, sg * (W + .7), 16.4), (25, sg * (W + .7), 16.4), 'wood', 1, 1.6, (0, sg, 0))
        for x in K['grips']:
            m.lines([(x, sg * (W + .2), 25), (x + 3, sg * (W + .2), 25)], 'chr', 5, 2, (0, sg, 0))
        m.lines([(-57, sg * W * .9, 30.4), (-37, sg * W * .9, 31), (24, sg * W * .9, 30.4), (44, sg * W * .9, 28), (57, sg * W * .87, 25.2)], None, 1, 1, (0, sg, 1))       # the light on its shoulder
        m.lines([(23, sg * 21, 30.9), (44, sg * 20.8, 28.4), (55.5, sg * 20, 26)], None, -2, 1.2)   # the bonnet's edge
        if K['boot']:
            m.lines([(-44, sg * 21, 31.6), (-58.5, sg * 20, 30.6)], None, -2, 1.2)
    m.line((55.5, 20, 26), (55.5, -20, 26), None, -2, 1.2)
    hood = lambda x: 30.8 - (x - 24) * .12 if x < 44 else 28.4 - (x - 44) * .2
    for a, b, y, e in ((24, 43.5, -18.6, (0, -1, 0)), (43.5, 53.6, -18.4, (0, -1, 0)), (24, 43.5, 18.6, (0, 1, 0)), (43.5, 53.6, 18.4, (0, 1, 0))):
        m.line((a, y, hood(a)), (b, y, hood(b)), None, 1, 1.4, lit=e)                         # the light along the edges of the bonnet and the boot that look at it
    m.line((53.6, -18.4, 26.8), (53.6, 18.4, 26.8), None, 1, 1.4, lit=(1, 0, 0))
    for A, B, e in () if not K['boot'] else (((-45.5, -18.6, 31.8), (-56.6, -18, 30.9), (0, -1, 0)), ((-56.6, -18, 30.9), (-56.6, 18, 30.9), (-1, 0, 0)), ((-45.5, 18.6, 31.8), (-56.6, 18, 30.9), (0, 1, 0))):
        m.line(A, B, None, 1, 1.4, lit=e)
    for sg in (1, -1):                                                                       # the raised middle of it: one edge in the light, one in the dark
        P = [(24, sg * 7.5, 31.6), (44, sg * 7, 29.2), (53, sg * 6.4, 27.4)]
        m.lines(P, None, -1, 1.8, lit=(0, -sg, 0))
        m.lines(P, None, 1, 1.8, lit=(0, sg, 0))
    # the cabin
    b, (r, t) = 30, K['roof']
    (BF, RF, BR, RR), yb, yr = K['cab'], 25, 20.4
    top = K.get('top', 'body')
    B = [(BF, yb), (BR, yb), (BR, -yb), (BF, -yb)]
    U = [(RF, yr), (RR, yr), (RR, -yr), (RF, -yr)]
    T = [(RF - 3, yr - 3), (RR + 3, yr - 3), (RR + 3, -yr + 3), (RF - 3, -yr + 3)]
    c = (-12, 0, 30)
    for i in range(4):
        j = (i + 1) % 4
        m.face([B[i] + (b,), B[j] + (b,), U[j] + (r,), U[i] + (r,)], 'body', 'cab', c=c)
        m.face([U[i] + (r,), U[j] + (r,), T[j] + (t,), T[i] + (t,)], top, 'cab', c=c, bias=0)
    m.face([p + (t,) for p in T], top, 'cab', (0, 0, 1))
    for a, w in (K['gleam'],) if K['gleam'] else ():
        m.face([(a, -16, t), (a + w, -16, t), (a + w - 7, 16, t), (a - 7, 16, t)], 'body', 'cab', (0, 0, 1), bias=1, lift=.3)
    m.lines([U[0] + (r,), U[1] + (r,)], 'chr', 3, 1.2, (0, 1, 0))                              # the drip rail
    m.lines([U[2] + (r,), U[3] + (r,)], 'chr', 3, 1.2, (0, -1, 0))
    for i, e in enumerate(((0, 1, 0), (-1, 0, 0), (0, -1, 0), (1, 0, 0))):
        m.line(T[i] + (t,), T[(i + 1) % 4] + (t,), None, 1, 1.3, lit=e)
    if K.get('rack'):                                                                        # rails on its roof
        for y in (-13, 13):
            m.tube((RF - 12, y, t + 2.4), (RR + 5, y, t + 2.4), .9, 'chr', 'rack%d' % y, 5)
        for x in (RF - 13, (RF + RR) / 2 - 4, RR + 6):
            m.tube((x, -13, t + 2.4), (x, 13, t + 2.4), .9, 'chr', 'rackx%d' % x, 5)
    if K.get('stripes'):                                                                     # two light bands from nose to tail
        for y in (-6.5, 2.5):
            for A, B in (((24, 31.6), (44, 29.2)), ((44, 29.2), (56, 26.6)), ((RF - 3, t), (RR + 3, t)), ((BF + 1, 30.9), (24, 31.4))):
                m.face([(A[0], y, A[1] + .3), (B[0], y, B[1] + .3), (B[0], y + 4, B[1] + .3), (A[0], y + 4, A[1] + .3)], 'cream', 'cab' if A[1] > 40 else 'body', (0, 0, 1), bias=0, lift=.5)
    for sg in (1, -1):
        for k, F in enumerate(K['win']):
            at_side(m, F, yb, b, yr, r, sg, mat='glass', part='pane%d%d' % (k, sg), lift=.4)
            m.inside.append(dict(P=np.array([(x, sg * 23, z) for x, z in F]), n=np.array([0, -sg, 0.]), mat='open', part=0, bias=0, lift=0, cut=None, two=True, tone=1, set=None))
    x_ = lambda z, e0, e1: e0 + (e1 - e0) * (z - b) / (r - b)
    y_ = lambda z: yb + (yr - yb) * (z - b) / (r - b)
    for e0, e1, n, nm in ((BF, RF, (1, 0, 1.2), 'front'), (BR, RR, (-1, 0, K.get('back', .9)), 'back')):
        m.face([(x_(z, e0, e1), sg * (y_(z) - 2.4), z) for z, sg in ((31.4, 1), (r - 1.2, 1), (r - 1.2, -1), (31.4, -1))], 'glass', 'pane' + nm, n, lift=.4)
    # inside: two benches, the wheel
    for x, h in K['seats']:
        m.box((x - 4, -20, 14), (x, 20, h), 'seat', 'in', inside=True)
        m.box((x, -20, 14), (x + 11, 20, 23), 'seat', 'in', inside=True)
    for w, n in (((BF, yb), (0, 1)),):
        m.face([(BF, yb, 8), (BR, yb, 8), (BR, yb, 31), (BF, yb, 31)], 'black', 'in', (0, 1, 0), inside=True, two=True, tone=1)
        m.face([(BF, -yb, 8), (BR, -yb, 8), (BR, -yb, 31), (BF, -yb, 31)], 'black', 'in', (0, 1, 0), inside=True, two=True, tone=1)
    m.face([(BF, yb, 12), (BF, -yb, 12), (BR, -yb, 12), (BR, yb, 12)], 'black', 'in', (0, 0, 1), inside=True, two=True, tone=1)
    m.tube((9, -9, 33.5), (9.6, -9, 34.2), 4.6, 'black', 'in')
    # the ends
    for sg, x, nm in ((1, 61.5, 'F'), (-1, -61, 'R')):
        E = lambda y0, y1, z0, z1, d=0: [(x + d, y0, z0), (x + d, y1, z0), (x + d, y1, z1), (x + d, y0, z1)]
        n = (sg, 0, 0)
        q = [(sg * 57, 29.4), (sg * 62.6, 27.6), (sg * 64.6, 19), (sg * 64.6, -19), (sg * 62.6, -27.6), (sg * 57, -29.4)]
        zb, zt = (10, 15) if sg > 0 else (11.5, 17)
        for i in range(5):
            m.face([q[i] + (zb,), q[i + 1] + (zb,), q[i + 1] + (zt,), q[i] + (zt,)], 'chr', 'bump' + nm, c=(0, 0, 14))
        m.face([p + (zt,) for p in q], 'chr', 'bump' + nm, (0, 0, 1))
        m.lines([(a - sg * .8, b, zt) for a, b in q], 'chr', 5, 1.2)
        if sg > 0 and K.get('grille'):                                                      # a wide mask, its lamps set into it
            m.face(E(-26, 26, 14.6, 22.8, .1), 'chr', 'body', n, tone=4)
        if sg > 0:
            m.face(E(-15.5, 15.5, 15, 22, .3), 'black', 'body', n, tone=1, lift=.8 if K.get('grille') else 0)
            for z, q in ((16.5, (.9, 1)), (18.5, (.9, 1)), (20.5, (.9, 1)), (18.6, (0, .9))):
                m.line((x + .5, -14, z), (x + .5, 14, z), 'chr', 3, 1.6, n, near=q)
            m.lines(E(-16, 16, 15, 22.4, .5), 'chr', 5, 1.6, n, shut=True)
            for y in (-21.2, 21.2):
                m.disc((x + .4, y, 18.9), n, 4.4, 'chr', 'body', 18, tone=4, lift=.6)
                m.disc((x + .6, y, 18.9), n, 3.2, 'lamp', 'body', 16, tone=3, lift=.9)
                m.line((x + .8, y - 1, 20.4), (x + .8, y - 1, 19.4), 'lamp', 5, 3, n)
                m.face([(64.8, y - 3.4, 11), (64.8, y + 1.6, 11), (64.8, y + 1.6, 13.6), (64.8, y - 3.4, 13.6)], 'amber', 'bumpF', n, lift=.6, tone=3)
        else:
            m.face(E(-26, 26, 18, 26.8, -.2), 'black', 'body', n, tone=1, lift=.3)                 # a dark panel between the lamps, so that they show on the red
            for y in (-1, 1):
                a, w = y * 14.5, y * 25.6
                m.face(E(min(a, w), max(a, w), 19, 25.6, -.3), 'tail', 'body', n, tone=2, lift=.5)
                m.lines(E(min(a, w), max(a, w), 19, 25.6, -.4), 'chr', 4, 2, n, shut=True)
                m.lines([(x - .5, y * 16, 23.6), (x - .5, y * 24, 23.6)], 'tail', 4, 2.4, n)
            m.face(E(-6, 6, 19, 25, -.3), 'plate', 'body', n, tone=3, lift=.5)
            m.line((x - .5, -3.5, 22), (x - .5, 3.5, 22), 'plate', 1, 2, n)
        if sg > 0:
            m.face([(64.9, -5, 9.6), (64.9, 5, 9.6), (64.9, 5, 14.4), (64.9, -5, 14.4)], 'plate', 'bumpF', n, tone=3, lift=.5)
            m.line((65, -3, 12), (65, 3, 12), 'plate', 1, 2, n)
    for sg in (1, -1):
        m.far = sg
        m.box((15, min(sg * 25.5, sg * 30), 31.5), (17.6, max(sg * 25.5, sg * 30), 34.6), 'chr', 'mirror%d' % sg)
        m.far = None
        side = lambda x0, x1, z0, z1: [(x, sg * (W * (1 if abs(x) < 57 else 1 - .017 * (abs(x) - 57)) + .5), z) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]
        m.face(side(57.2, 61.6, 14.6, 21), 'chr', 'body', (.3, sg, 0), tone=4, lift=1.4)       # what tells the front from the back: the lamp comes round the corner,
        m.face(side(58.4, 61.6, 15.6, 20), 'lamp', 'body', (.3, sg, 0), tone=4, lift=1.8)
        m.face(side(51.4, 55.6, 20.8, 23), 'amber', 'body', (0, sg, 0), tone=4, lift=1.4)      # an orange light before the wheel,
        m.face(side(-60.6, -56.4, 18.6, 25.8), 'tail', 'body', (-.3, sg, 0), tone=3, lift=1.4)  # and the red one behind
        m.lines([side(-60.6, -56.4, 18.6, 25.8)[k] for k in (3, 2, 1, 0)], 'chr', 4, 2.4, (-.3, sg, 0))
        m.lines([(x, y, z - 2) for x, y, z in side(-60, -57.4, 25.8, 25.8)[:2]], 'tail', 4, 2.4, (-.3, sg, 0))
    for y0, y1 in ((-17, -3), (3, 17)):
        m.lines([(BF + .5, y0, 31.2), (BF - 1, y1, 32.2)], 'black', 1, 2, (1, 0, .3), near=(.6, 1))
    if door:
        sg, a = door
        q, n = open_door(m, sg, a, -12.5, 19.5, 9, 30, 45.4, 28.6, 21, 1, ['body', 'cab', 'pane0%d' % sg], None, 'seat')
        for z, t in ((20.2, 5), (28.5, 0), (29.5, 0)):
            P = q([(-12.5, z), (19.5, z)])
            m.line(P[0], P[1], 'chr' if t else None, 4 if t else 1, 2, n)
        P = q([(-10, 25), (-7, 25)])
        m.line(P[0], P[1], 'chr', 5, 2, n)
        P = q([(-9, 22), (4, 22)], 2.4)
        m.line(P[0], P[1], 'seat', 5, 2, -n)
    m.plan = (-61, 63, 27.5)
    m.ends = ((59.4, 46, 18, 28), (-58, -46, 18, 28))
    m.warp = bent(30, 46.4, .34)
    m.soft = [('body', 'cab', 0), ('body', 'body', 1), ('body', 'body', -1)]
    m.seats = dict(driver=(-3, -8.5, 24.5), beside=(-3, 8.5, 24.5))
    m.bench = False
    m.turns = (52.5, 120, 247.5, 315)
    m.dash = (32.8, 'seat', 5, 2) if K is CAR else None

    def wear(s):
        b = s.mat == s.keys.index('body')
        c = s.car
        low = b & (c[..., 2] < 9.5 + 5 * lumps(c[..., 0] / 7, np.sign(c[..., 1]) * 3 + c[..., 2] / 9, 1)) & (c[..., 2] < 15)
        s.mat[low] = s.keys.index('mud')
        s.tone[low] = np.clip(s.tone[low], 1, 3)
    m.wear = wear
    m.mats['open'] = m.mats['glass']
    return m


# ---------------------------------------------------------------- Caitlyn's truck
def coyle(load=None, door=None):
    m = Model(dict(COMMON, body=['#14251f', '#1f3b30', '#2f5742', '#467a55', '#6a9e68', '#a2c988'], cream=['#54452f', '#85714e', '#b39d70', '#d9c796', '#efe3bb', '#fffae0', '#f6edcb'],
                   wood=['#2e1a12', '#523020', '#7a4c2e', '#a06c3e', '#c39058', '#e0b87e'], crate=['#33200f', '#5e3f1e', '#8b6530', '#b88c48', '#d8b26a', '#f0d596'],
                   pump=['#4a1a0c', '#8a3a12', '#c05e1a', '#e48428', '#f6a848', '#ffd28a'], leaf=['#17240f', '#2a4018', '#466324', '#688a34', '#92b04c', '#c0d47a']), '#17130f')
    m.gap = 5
    R, FX, RX = 12, 42, -44

    def cut(X, r=14):
        return lambda c: (np.hypot(c[..., 0] - X, c[..., 2] - R) < r) & (np.abs(c[..., 1]) > 18)
    # the bonnet: narrow, round over the top, its nose rolled down to the bars
    hood = lambda w, t: [(w, 14), (w, t - 9), (w * .93, t - 4), (w * .70, t - 1), (w * .35, t), (0, t + .4)]
    m.loft([(27, hood(18.5, 41)), (48, hood(17, 40)), (57, hood(16, 39)), (62, hood(14.6, 36.5))], [('body', 0)] * 5, 'hood', ('', 'body'))
    m.line((28, 0, 41.8), (60, 0, 36.6), 'chr', 4, 2)
    m.lines([(28, 13.4, 40.4), (56, 11.6, 37.8)], None, -2, 1.3)
    m.lines([(28, -13.4, 40.4), (56, -11.6, 37.8)], None, -2, 1.3)
    # the bars
    m.face([(62, -12.5, 13), (62, 12.5, 13), (62, 12.5, 31), (62, -12.5, 31)], 'black', 'hood', (1, 0, 0), tone=1, lift=1.2)
    for z, q in ((15.5, (.9, 1)), (18.5, (.9, 1)), (21.5, (.9, 1)), (24.5, (.9, 1)), (27.5, (.9, 1)), (17.5, (0, .9)), (22.5, (0, .9)), (27.5, (0, .9))):
        m.line((62.4, -11.5, z), (62.4, 11.5, z), 'cream', 4, 3, (1, 0, 0), near=q)
    m.lines([(62.4, -12.5, 13), (62.4, -12.5, 30), (62.4, -9, 32), (62.4, 9, 32), (62.4, 12.5, 30), (62.4, 12.5, 13)], 'cream', 5, 3, (1, 0, 0))

    def fender(X, y0, y1, prof, part, sg):
        f = lambda t: [(y1, 9), (y1, t - 6), (y1 - 1.4, t - 2.4), (y1 - 4, t - .4), (y0, t)]
        c = np.array([X, 0, 12.])
        P = [(x, [(sg * y, max(9, z)) for y, z in f(t)]) for x, t in prof]
        for i in range(len(P) - 1):
            for j in range(4):
                A = [(P[i][0],) + P[i][1][j], (P[i + 1][0],) + P[i + 1][1][j], (P[i + 1][0],) + P[i + 1][1][j + 1], (P[i][0],) + P[i][1][j + 1]]
                n = np.cross(np.subtract(A[2], A[0]), np.subtract(A[3], A[1]))
                if np.dot(n, np.mean(A, 0) - c * [1, 0, 1] - [0, sg * (y0 - 4), 0]) < 0:
                    n = -n
                for T in ((0, 1, 2), (0, 2, 3)):
                    m.face([A[t] for t in T], 'body', part, n, cut=cut(X))
        for x, q in (P[0], P[-1]):
            m.face([(x,) + p for p in q] + [(x, sg * y0, 9)], 'body', part, (1 if x > X else -1, 0, 0), cut=cut(X))
        m.lines([(x, sg * (y1 - 3), max(9, t)) for x, t in prof[1:-1]], None, 1, 1.2)
        m.face([(X - 14, sg * 16.5, 3), (X + 14, sg * 16.5, 3), (X + 14, sg * 16.5, 26), (X - 14, sg * 16.5, 26)], 'black', 'well', (0, sg, 0), tone=1)
    for sg in (1, -1):
        fender(FX, 14, 29, [(25, 15), (28, 22), (33, 28), (39, 31), (45, 31), (51, 29), (56, 25), (60, 19), (62, 14)], 'fenF%d' % sg, sg)
        fender(RX, 22, 29.5, [(-59, 11), (-57.5, 19), (-53, 26), (-47, 28.6), (-41, 28.6), (-35, 26), (-30, 20), (-28, 14)], 'fenR%d' % sg, sg)
        for X in (FX, RX):
            m.wheels.append((X, sg * 29.6, R, 8, X > 0, dict(rim=7, mat='cream', ring='cream', rt=2, holes=5, at=5.2, hole=1.1, hub=3, hubmat='chr', ht=4)))
        m.box((-28, min(sg * 20, sg * 28), 8), (26, max(sg * 20, sg * 28), 10.5), 'black', 'step%d' % sg)
        # the lamps, on the fenders
        m.tube((49, sg * 20.5, 29.5), (57, sg * 20.5, 28.5), 3.6, 'body', 'eye%d' % sg, 14, 5)
        m.tube((57, sg * 20.5, 28.5), (58.6, sg * 20.5, 28.5), 5, 'chr', 'eye%d' % sg, 16, bias=1)
        m.disc((58.6, sg * 20.5, 28.5), (1, 0, 0), 5, 'chr', 'eye%d' % sg, 18, tone=4)
        m.disc((58.8, sg * 20.5, 28.5), (1, 0, 0), 3.7, 'lamp', 'eye%d' % sg, 16, tone=3, lift=.4)
        m.line((59, sg * 20.5 - 1, 30.1), (59, sg * 20.5 - 1, 29.1), 'lamp', 5, 3, (1, 0, 0))
    # the cab: round shoulders, its roof cream
    z0, zb, zr, zt = 11, 36, 53, 56.5
    lo = [(28, 23), (-10, 24)]
    P0, P1, P2 = [(29, 22), (26, 24.5), (-9, 24.5), (-11, 22)], [(24.5, 18.5), (22, 21), (-7, 21), (-9.5, 18.5)], [(19, 14), (17.5, 16), (-3.5, 16), (-5, 14)]
    full = lambda Q: Q + [(x, -y) for x, y in Q[::-1]]
    A, B, C = full(P0), full(P1), full(P2)
    c = (8, 0, 34)
    for i in range(8):
        j = (i + 1) % 8
        m.face([A[i] + (z0,), A[j] + (z0,), A[j] + (zb,), A[i] + (zb,)], 'body', 'cab', c=(8, 0, 24))
        m.face([A[i] + (zb,), A[j] + (zb,), B[j] + (zr,), B[i] + (zr,)], 'body', 'cab', c=c)
        m.face([B[i] + (zr,), B[j] + (zr,), C[j] + (zt,), C[i] + (zt,)], 'cream', 'cab', c=c)
        m.line(B[i] + (zr - .4,), B[j] + (zr - .4,), 'cream', 1, 1.2, np.append(np.add(A[i], A[j]) / 2 - [8, 0], 0))
    m.face([p + (zt,) for p in C], 'cream', 'cab', (0, 0, 1))
    for i in range(8):
        j = (i + 1) % 8
        m.line(C[i] + (zt,), C[j] + (zt,), None, 1, 1.3, lit=np.append(np.add(C[i], C[j]) / 2 - [7, 0], 0) / 14)
    side = lambda P, sg, **k: at_side(m, P, 24.5, zb, 21, zr, sg, **k)
    W1 = [(21.5, 37.5), (-3.5, 37.5), (-2.5, 50.5), (18.5, 50.5)]
    for sg in (1, -1):
        side(W1, sg, mat='glass', part='pane%d' % sg, lift=.4)
        m.inside.append(dict(P=np.array([(x, sg * 22.6, z) for x, z in W1]), n=np.array([0, -sg, 0.]), mat='open', part=0, bias=0, lift=0, cut=None, two=True, tone=1, set=None))
        m.lines([(24, sg * 24.6, 36), (24, sg * 24.6, 13)], None, -2, 1.6, (0, sg, 0))         # the door
        m.lines([(-6, sg * 24.6, 36), (-6, sg * 24.6, 13), (24, sg * 24.6, 13)], None, -2, 1.6, (0, sg, 0))
        m.lines([(25, sg * 24.6, 36.4), (-8, sg * 24.6, 36.4)], None, 1, 1.4, (0, sg, 0))
        m.line((-3.5, sg * 24.8, 33.2), (0, sg * 24.8, 33.2), 'chr', 5, 2, (0, sg, 0))
        m.text.append(("COYLE'S", (9, sg * 24.6, 24.5), 14.6, sg, 'cream'))
        m.far = sg
        m.tube((27, sg * 23, 39), (26, sg * 27, 41), .8, 'chr', 'mirror%d' % sg, 5)
        m.box((25.5, min(sg * 26.5, sg * 30.5), 39.5), (27, max(sg * 26.5, sg * 30.5), 44.5), 'chr', 'mirror%d' % sg)
        m.far = None
    fx = lambda z: 29 + (24.5 - 29) * (z - zb) / (zr - zb)
    for sg in (1, -1):                                                                       # two panes in front, one behind
        m.face([(fx(z), sg * y, z) for y, z in ((1.2, 38), (19.6, 38), (16.8, 50.6), (1.2, 50.6))], 'glass', 'paneF%d' % sg, (1, 0, .27), lift=.4)
    m.face([(-10.8, y, z) for y, z in ((-14, 40), (14, 40), (13, 50), (-13, 50))], 'glass', 'paneB', (-1, 0, .1), lift=1)
    m.box((-7, -20, 14), (-3, 20, 42), 'seat', 'in', inside=True)
    m.box((-3, -20, 14), (9, 20, 27), 'seat', 'in', inside=True)
    for sg in (1, -1):
        m.face([(27, sg * 23, 10), (-9, sg * 23, 10), (-9, sg * 23, 37), (27, sg * 23, 37)], 'black', 'in', (0, 1, 0), inside=True, two=True, tone=1)
    # the bed: a green tray, two boards on posts all round it
    x0, x1, w, fl = -70, -13, 24, 25.4
    for sg in (1, -1):
        m.face([(x0, sg * w, 12), (x1, sg * w, 12), (x1, sg * w, 26), (x0, sg * w, 26)], 'body', 'bed', (0, sg, 0))
        m.face([(x0, sg * w, 26), (x1, sg * w, 26), (x1, sg * (w - 2), 26), (x0, sg * (w - 2), 26)], 'body', 'bed', (0, 0, 1), bias=1)
        for k, (a, b) in enumerate(((27.5, 32), (34, 38.5))):
            m.box((x0, min(sg * w, sg * (w - 2)), a), (x1, max(sg * w, sg * (w - 2)), b), 'wood', 'board%d' % sg, bias=0)
        for x in (x0 + 1, x0 + 19, x0 + 37, x1 - 4):
            m.box((x, min(sg * (w + 1.4), sg * (w - 2)), 22), (x + 3.4, max(sg * (w + 1.4), sg * (w - 2)), 40.5), 'wood', 'post%d' % sg, bias=-1)
    m.box((x0, -w, 12), (x0 + 2, w, 26), 'body', 'bed')                                       # the tailgate
    for a, b in ((27.5, 32), (34, 38.5)):
        m.box((x0, -w, a), (x0 + 2, w, b), 'wood', 'boardB')
        m.box((x1 - 2, -w, a), (x1, w, b), 'wood', 'boardF')
    for y in (-w, -8, 5, w - 3.4):
        m.box((x0 - 1.4, y, 22), (x0 + 2, y + 3.4, 40.5), 'wood', 'postB', bias=-1)
    m.face([(x0, -w, fl), (x1, -w, fl), (x1, w, fl), (x0, w, fl)], 'wood', 'floor', (0, 0, 1), bias=-2)
    for y in (-15, -8, -1, 6, 13):
        m.line((x0 + 2, y, fl), (x1 - 2, y, fl), 'wood', 1, 1.2)                                 # its boards
    for sg in (1, -1):
        m.face([(x0, sg * (w - 2), fl), (x1, sg * (w - 2), fl), (x1, sg * (w - 2), 26), (x0, sg * (w - 2), 26)], 'body', 'floor', (0, -sg, 0), bias=-2)
        m.face([(x0 - 1.6, sg * 21 - 2, 14), (x0 - 1.6, sg * 21 + 2, 14), (x0 - 1.6, sg * 21 + 2, 19), (x0 - 1.6, sg * 21 - 2, 19)], 'tail', 'bed', (-1, 0, 0), tone=3, lift=.4)
    m.face([(x0 - 1.6, -15, 13.5), (x0 - 1.6, -5, 13.5), (x0 - 1.6, -5, 18.5), (x0 - 1.6, -15, 18.5)], 'plate', 'bed', (-1, 0, 0), tone=3, lift=.4)
    m.line((x0 - 1.8, -12.5, 16), (x0 - 1.8, -7.5, 16), 'plate', 1, 2, (-1, 0, 0))
    m.box((x0 + 14, -20, 6), (58, 20, 12), 'black', 'well', bias=-1)
    q = [(58, 27), (63, 25), (65.5, 19), (65.5, -19), (63, -25), (58, -27)]
    for i in range(5):
        m.face([q[i] + (10.5,), q[i + 1] + (10.5,), q[i + 1] + (15,), q[i] + (15,)], 'chr', 'bumpF', c=(0, 0, 14))
    m.face([p + (15,) for p in q], 'chr', 'bumpF', (0, 0, 1))
    m.lines([(a - .8, b, 15) for a, b in q], 'chr', 5, 1.2)
    m.face([(65.8, 6, 10.5), (65.8, 16, 10.5), (65.8, 16, 15), (65.8, 6, 15)], 'plate', 'bumpF', (1, 0, 0), tone=2, lift=.4)
    m.line((66, 8, 13), (66, 14, 13), 'plate', 1, 2, (1, 0, 0))
    if load:
        def crate(x, y, z, a, b, h, part, fill=None):
            m.box((x, y, z), (x + a, y + b, z + h), 'crate', part, top='crate')
            for q in (h * .36, h * .7):
                m.lines([(x, y + b, z + q), (x + a, y + b, z + q)], None, -2, 1.3, (0, 1, 0))
                m.lines([(x, y, z + q), (x, y + b, z + q)], None, -2, 1.3, (-1, 0, 0))
                m.lines([(x + a, y, z + q), (x + a, y + b, z + q)], None, -1, 1.3, (1, 0, 0))
            m.face([(x + 1.6, y + 1.6, z + h), (x + a - 1.6, y + 1.6, z + h), (x + a - 1.6, y + b - 1.6, z + h), (x + 1.6, y + b - 1.6, z + h)], fill or 'black', part, (0, 0, 1), tone=2, lift=.4)
        crate(-31, -20, fl, 15.5, 40, 10, 'c1', 'leaf')                                       # one long crate across the bed, a board down its middle
        m.box((-30, -1, fl + 8), (-17, 1, fl + 11), 'crate', 'c1')
        for i, (x, y) in enumerate(((-27, -15), (-20, -9), (-26, -7), (-20, -16))):
            m.ball((x, y, fl + 11), 3.6, 'leaf', 'g%d' % i, .8, 0, 8, 5)
        for i, (x, y) in enumerate(((-27, 6), (-20, 6), (-27, 13), (-20, 14))):
            m.ball((x, y, fl + 11), 3.4, 'tail' if i & 1 else 'tail', 'a%d' % i, .9, 0, 8, 5)
        for i, (x, y, z, r) in enumerate(((-42, -12, 7, 9), (-59, -13, 6.4, 8.4), (-41, 9, 7, 9), (-60, 5, 7, 8.6), (-51, -2, 14.5, 8.4), (-50, 15, 6, 7))):
            m.ball((x, y, fl + z), r, 'pump', 'p%d' % i, .78, 1, 16, 7)
            m.tube((x, y, fl + z + r * .7), (x + .8, y, fl + z + r * .78 + 2.6), 1.1, 'leaf', 'p%d' % i, 6, bias=-1)
    if door:
        sg, a = door
        q, n = open_door(m, sg, a, -6, 24, 13, 36, 51.6, 24.6, 21.4, 20, ['cab', 'pane%d' % sg], None, 'cream')
        P = q([(-3.5, 33.2), (0, 33.2)])
        m.line(P[0], P[1], 'chr', 5, 2, n)
        P = q([(-2, 27), (12, 27)], 2.4)
        m.line(P[0], P[1], 'cream', 1, 2, -n)
    m.plan = (-69, 63, 27)
    m.ends = ((59.6, 49, 18, 28), (-62.5, -51, 15, 25))
    m.warp = bent(36, 53, .34, 24.6)
    m.soft = [('cream', 'cab', 0)]
    m.seats = dict(driver=(5, -8.5, 32), beside=(11, 8.5, 32))                                  # (whoever rides along sits a little further forward: from the side both faces are seen)
    m.turns = (45, 135, 232.5, 315)

    def wear(s):
        c = s.car
        b = np.isin(s.mat, [s.keys.index('body')])
        low = b & (c[..., 2] < 10 + 6 * lumps(c[..., 0] / 6, np.sign(c[..., 1]) * 3 + c[..., 2] / 9, 2)) & (c[..., 2] < 16)
        s.mat[low] = s.keys.index('mud')
        s.tone[low] = np.clip(s.tone[low], 1, 3)
    m.wear = wear
    m.mats['open'] = m.mats['glass']
    return m


MAKE = dict(red=redcar, coyle=coyle, coyle_full=lambda **k: coyle('crates', **k))
