"""vehicles_f.py: the vehicles as solid things, in px (a pace is 32). x to the front, y to the right side, z up. vehicles.py draws them.
Nobody's make: a plain red saloon of the seventies, a farm pickup twenty years older, the garage's tow truck, and three cars that stand about, new and long dead."""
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
        if wide and abs(cs) < FLAT:                                                          # (only where the body is closed over the wheels: the game sets the wheels itself, and they don't bend; and little by little)
            far = np.clip(-np.sign(sn) * P[..., 0] / 12 - .6, 0, 1) * min(1, (FLAT - abs(cs)) / .12)
            y = np.abs(P[..., 1])
            P[..., 1] = np.sign(P[..., 1]) * (y - np.maximum(0, y - wide) * far)
        return P
    return f


def ring(w, sill, crease, top, sh=2.6, crown=1.2):
    return [(w * .90, sill), (w, crease - 4), (w + .4, crease), (w * .975, top - sh), (w * .90, top), (0, top + crown)]


def sit(m, D, show, beside, up=(0, 0), lone=None):
    """who is seen where (vehicles.py, spot and shown): the driver's place by turns, and whoever sits beside them the same seen in a mirror; up: how much higher that one is, before the windscreen and at the side.
    lone: (from, to, pane, place): from the driver's side, where no windscreen is to be seen, the one beside shows through the driver's window, but only while nobody sits at the wheel: further off, so further up, and darker"""
    m.at = dict(driver=D, beside={(180 - k) % 360: (x, -y, z + up[x < 15]) for k, (x, y, z) in D.items()})
    m.show = dict(driver=show, beside=beside)
    if lone:
        a, b, p, q = lone
        e = m.at['beside'][180]
        m.at['beside'] = {k: v for k, v in m.at['beside'].items() if not a - 4 < k < b + 4}
        m.at['beside'].update({a - 4: e, a + 4: q, b - 4: q, b + 4: e})
        m.show['beside'] = beside + [(a, b, p)]
        m.lone = (a, b)


def at_side(m, P, y0, z0, y1, z1, side, **k):
    """a pane or a panel in the slanting side of a cabin: its corners as (x, z)"""
    m.face([(x, side * (y0 + (y1 - y0) * (z - z0) / (z1 - z0)), z) for x, z in P], n=(0, side * (z1 - z0), y0 - y1), **k)


# ---------------------------------------------------------------- the red car, and the cars that only stand about: the same hand, other numbers
# cab = foot and roof of the windscreen, foot and roof of the back pane; doors = the seams (the last one stops over the wheel); win = the side panes
CAR = dict(body=['#33101a', '#5c1522', '#8a1e29', '#b32b2d', '#cd4336', '#f0866a', '#db5643'], cab=(25, 1, -46, -31), roof=(46.4, 48.4), doors=((19.5, 9), (-12.5, 9), (-30, 21)), grips=(-10, -28),
           win=([(17.5, 31.5), (-11, 31.5), (-11, 45), (-1.5, 45)], [(-14.5, 31.5), (-39.5, 31.5), (-27.5, 45), (-14.5, 45)]), seats=((-8, 38), (-32, 37)), boot=1, gleam=(-22, 4.4))
SEDAN = dict(CAR, body=['#1a2826', '#2e443f', '#476259', '#668578', '#86a292', '#c2d4bd', '#97b1a0'], cab=(24, 5, -45, -30), top='cream', grille='mask', gleam=None,
             win=([(18, 31.5), (-11, 31.5), (-11, 45), (3, 45)], [(-14.5, 31.5), (-38.5, 31.5), (-26.5, 45), (-14.5, 45)]))
WAGON = dict(CAR, body=['#2c1c18', '#573826', '#7f5838', '#a87e52', '#c6a070', '#ecd6a8', '#d3b080'], cab=(24, 4, -59.5, -55), roof=(47, 49), boot=0, rack=1, planks=1, gleam=None, back=.25,
             win=([(18, 31.5), (-10, 31.5), (-10, 45), (2, 45)], [(-13, 31.5), (-31, 31.5), (-31, 45), (-13, 45)], [(-34, 31.5), (-55.5, 31.5), (-53, 45), (-34, 45)]))
COUPE = dict(CAR, body=['#241420', '#43222f', '#6a3140', '#8f4550', '#ad6162', '#e0a88e', '#bd7470'], cab=(12, -10, -54, -28), roof=(43.4, 45.2), doors=((9, 9), (-26, 9)), grips=(-23,), stripes=1, boot=0, back=.9,
             win=([(5, 31.2), (-24, 31.2), (-24, 42), (-11.5, 42)], [(-27.5, 31.2), (-40, 31.2), (-29.5, 42), (-27.5, 42)]), seats=((-18, 37),))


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
    for e in (-1, 1):
        m.lines([(a, e * y, hood(a)) for a, y in ((24, 18.6), (43.5, 18.6), (53.6, 18.4))], None, 1, 1.4, lit=(0, e, 0))                         # the light along the edges of the bonnet and the boot that look at it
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
    m.turns = (52.5, 120, 250, 290)
    sit(m, {0: (8, -15, 31.5), 15: (8, -13.5, 31.5), 45: (8, -10.5, 31.5), 138: (8, -10, 31.5), 158: (-3, -4.5, 26.5), 180: (-2, -2.5, 24.5), 195: (-1, -6, 28), 210: (2, -12, 32), 225: (5, -14, 33), 245: (9, -16, 34), 345: (8, -18, 31.5)},
        [(345, 148, 'panefront'), (151.5, 250, 'pane0-1')], [(32, 195, 'panefront'), (290, 28.5, 'pane01')])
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
    m.seats = dict(driver=(5, -8.5, 32), beside=(11, 8.5, 36))
    m.turns = (52.5, 127.5, 252, 288)
    sit(m, {0: (20, -10.4, 42.5), 45: (20, -10.4, 42.5), 90: (20, -11, 43), 120: (20.5, -10.6, 42), 134: (20, -9.8, 41), 154: (5, -4.5, 34), 172: (5, -3.5, 33), 180: (5.5, -2.5, 32.5), 195: (6, -6, 34.5), 210: (8, -11, 37), 225: (9, -15, 40), 245: (9.5, -18, 43)},
        [(37, 139.5, 'paneF-1'), (149, 252, 'pane-1')], [(40.5, 143, 'paneF1'), (288, 30.5, 'pane1')], (3.5, 4.5), (161, 211, 'pane-1', (10, 4, 34)))                    # (whoever rides along sits higher: Pip's face is low, and from the front he would be a head of hair)

    def wear(s):
        c = s.car
        b = np.isin(s.mat, [s.keys.index('body')])
        low = b & (c[..., 2] < 10 + 6 * lumps(c[..., 0] / 6, np.sign(c[..., 1]) * 3 + c[..., 2] / 9, 2)) & (c[..., 2] < 16)
        s.mat[low] = s.keys.index('mud')
        s.tone[low] = np.clip(s.tone[low], 1, 3)
    m.wear = wear
    m.mats['open'] = m.mats['glass']
    return m


# ---------------------------------------------------------------- Pruitt's tow truck: the pickup's bigger, squarer cousin, ten years younger
def tow(load=None, door=None):
    m = Model(dict(COMMON, body=['#2e1b10', '#64401a', '#94651e', '#c08a2c', '#dcab46', '#f4d684', '#e6ba58'], cream=['#54452f', '#85714e', '#b39d70', '#d9c796', '#efe3bb', '#fffae0', '#f6edcb'],
                   boom=['#260e10', '#4c1a18', '#742a22', '#9c3e2e', '#c25c42', '#e48a64'], dark=['#200a0c', '#3a1214', '#5e1c1c', '#7a2622', '#6a1f1e', '#8c3a30'], steel=['#16161e', '#2a2c36', '#40444f', '#5c626c', '#7e858c', '#a9afb0'],
                   rope=['#1c1614', '#3a2f28', '#5e4e40', '#83705a', '#a8957a', '#cbbb9e']), '#17110e')
    m.gap = 5
    R, FX, RX = 13, 46, -44

    def cut(X, r=15.5):
        return lambda c: (np.hypot(c[..., 0] - X, c[..., 2] - R) < r) & (np.abs(c[..., 1]) > 19)
    # the nose: broad and flat, wings and bonnet in one
    lo, hi = 12, 34
    for sg in (1, -1):
        m.face([(26, sg * 28, lo), (66, sg * 27, lo), (66, sg * 27, hi - 2), (26, sg * 28, hi)], 'body', 'wing%d' % sg, (0, sg, 0), cut=cut(FX))
        m.face([(26, sg * 28, hi), (66, sg * 27, hi - 2), (65, sg * 20, hi), (26, sg * 20, hi + 1.6)], 'body', 'wing%d' % sg, (0, sg * .25, 1))
        m.lines([(26, sg * 28, hi), (66, sg * 27, hi - 2)], None, 1, 1.3, (0, sg, 0))
        m.face([(FX - 16, sg * 18, 3), (FX + 16, sg * 18, 3), (FX + 16, sg * 18, 30), (FX - 16, sg * 18, 30)], 'black', 'well', (0, sg, 0), tone=1)
        m.line((60, sg * 27.4, 25), (64, sg * 27.3, 25), 'amber', 4, 3, (0, sg, 0))
    hood = [(20, hi + 1), (18, hi + 6), (13, hi + 8), (0, hi + 8.6)]
    m.loft([(26, [(y, z + 1.6) for y, z in hood]), (56, hood), (64, [(y * .97, z - 2) for y, z in hood])], [('body', 0)] * 3, 'hood', ('', 'body'))
    m.lines([(28, 13, hi + 9), (62, 12.6, hi + 6.6)], None, -2, 1.3)
    m.lines([(28, -13, hi + 9), (62, -12.6, hi + 6.6)], None, -2, 1.3)
    # its face: a cream mask, four bars, a round lamp each side
    m.face([(66.4, -26, 15), (66.4, 26, 15), (66.4, 26, 31), (66.4, -26, 31)], 'cream', 'face', (1, 0, 0), tone=4)
    m.face([(66.6, -14.5, 17), (66.6, 14.5, 17), (66.6, 14.5, 29.6), (66.6, -14.5, 29.6)], 'black', 'face', (1, 0, 0), tone=1, lift=.4)
    for z, q in ((19.5, (0, 1)), (23, (0, 1)), (26.5, (0, 1))):
        m.line((67, -14, z), (67, 14, z), 'chr', 4, 3, (1, 0, 0), near=q)
    m.face([(64, -20, hi - 1), (64, 20, hi - 1), (63.6, 17, hi + 4.6), (63.6, -17, hi + 4.6)], 'body', 'hood', (1, 0, 0), tone=2)
    for sg in (1, -1):
        m.tube((65.5, sg * 20.6, 23.4), (67.6, sg * 20.6, 23.4), 5.2, 'chr', 'eye%d' % sg, 16, bias=1)
        m.disc((67.8, sg * 20.6, 23.4), (1, 0, 0), 5.2, 'chr', 'eye%d' % sg, 18, tone=4)
        m.disc((68, sg * 20.6, 23.4), (1, 0, 0), 3.9, 'lamp', 'eye%d' % sg, 16, tone=3, lift=.4)
        m.line((68.2, sg * 20.6 - 1, 25), (68.2, sg * 20.6 - 1, 24), 'lamp', 5, 3, (1, 0, 0))
    # the cab
    z0, zb, zr, zt = 12, 39, 57, 60
    P0, P1, P2 = [(28, 24), (26, 27), (-11, 27), (-13, 24)], [(22.5, 21), (20.5, 23.5), (-9, 23.5), (-11, 21)], [(17, 17), (16, 19), (-5, 19), (-7, 17)]
    full = lambda Q: Q + [(x, -y) for x, y in Q[::-1]]
    A, B, C = full(P0), full(P1), full(P2)
    for i in range(8):
        j = (i + 1) % 8
        m.face([A[i] + (z0,), A[j] + (z0,), A[j] + (zb,), A[i] + (zb,)], 'body', 'cab', c=(8, 0, 25))
        m.face([A[i] + (zb,), A[j] + (zb,), B[j] + (zr,), B[i] + (zr,)], 'body', 'cab', c=(8, 0, 36))
        m.face([B[i] + (zr,), B[j] + (zr,), C[j] + (zt,), C[i] + (zt,)], 'cream', 'cab', c=(6, 0, 36))
        m.line(B[i] + (zr - .4,), B[j] + (zr - .4,), 'cream', 1, 1.2, np.append(np.add(A[i], A[j]) / 2 - [7, 0], 0))
    m.face([p + (zt,) for p in C], 'cream', 'cab', (0, 0, 1))
    for i in range(8):
        j = (i + 1) % 8
        m.line(C[i] + (zt,), C[j] + (zt,), None, 1, 1.3, lit=np.append(np.add(C[i], C[j]) / 2 - [5, 0], 0) / 14)
    side = lambda P, sg, **k: at_side(m, P, 27, zb, 23.5, zr, sg, **k)
    W1 = [(21, 40.5), (-4.5, 40.5), (-3.5, 54.5), (17, 54.5)]
    for sg in (1, -1):
        side(W1, sg, mat='glass', part='pane%d' % sg, lift=.4)
        m.inside.append(dict(P=np.array([(x, sg * 25, z) for x, z in W1]), n=np.array([0, -sg, 0.]), mat='open', part=0, bias=0, lift=0, cut=None, two=True, tone=1, set=None))
        m.lines([(23.5, sg * 27.1, 39), (23.5, sg * 27.1, 14)], None, -2, 1.6, (0, sg, 0))
        m.lines([(-7, sg * 27.1, 39), (-7, sg * 27.1, 14), (23.5, sg * 27.1, 14)], None, -2, 1.6, (0, sg, 0))
        m.lines([(25, sg * 27.1, 39.4), (-10, sg * 27.1, 39.4)], None, 1, 1.4, (0, sg, 0))
        m.line((-4.5, sg * 27.3, 36.4), (-1, sg * 27.3, 36.4), 'chr', 5, 2, (0, sg, 0))
        m.face([(22.4, sg * 27.1, 21), (-6, sg * 27.1, 21), (-6, sg * 27.1, 33), (22.4, sg * 27.1, 33)], 'cream', 'cab', (0, sg, 0), tone=4, lift=.3)
        m.text.append(("PRUITT'S", (8.2, sg * 27.3, 26.8), 15.2, sg, 'dark'))
        m.far = sg
        m.tube((26, sg * 26, 43), (25, sg * 30, 45), .8, 'chr', 'mirror%d' % sg, 5)
        m.box((24.5, min(sg * 29.5, sg * 33), 42.5), (26, max(sg * 29.5, sg * 33), 50), 'chr', 'mirror%d' % sg)
        m.far = None
        m.box((-12, min(sg * 22, sg * 30), 9), (28, max(sg * 22, sg * 30), 11.5), 'black', 'step%d' % sg)
    fx = lambda z: 28 + (22.5 - 28) * (z - zb) / (zr - zb)
    m.face([(fx(z), y, z) for y, z in ((-22, 41), (22, 41), (19.4, 54.8), (-19.4, 54.8))], 'glass', 'paneF1', (1, 0, .3), lift=.4)
    m.face([(-12.6, y, z) for y, z in ((-15, 43), (15, 43), (14, 54), (-14, 54))], 'glass', 'paneB', (-1, 0, .1), lift=1)
    m.box((-9, -21, 14), (-5, 21, 45), 'seat', 'in', inside=True)
    m.box((-5, -21, 14), (8, 21, 30), 'seat', 'in', inside=True)
    for sg in (1, -1):
        m.face([(26, sg * 25, 11), (-11, sg * 25, 11), (-11, sg * 25, 40), (26, sg * 25, 40)], 'black', 'in', (0, 1, 0), inside=True, two=True, tone=1)
    # the lamp on its roof
    m.tube((5, 0, zt), (5, 0, zt + 1.6), 4.8, 'steel', 'dome', 12, bias=1)
    m.ball((5, 0, zt + 2), 4.2, 'amber', 'dome', 1.2, 0, 12, 6)
    # behind: two steel boxes with doors, a plate deck between them
    x0, x1, w, dk = -76, -16, 28, 28
    for sg in (1, -1):
        m.face([(x0, sg * w, 13), (x1, sg * w, 13), (x1, sg * w, dk), (x0, sg * w, dk)], 'body', 'box%d' % sg, (0, sg, 0), cut=cut(RX))
        m.face([(x0, sg * w, dk), (x1, sg * w, dk), (x1, sg * (w - 8), dk), (x0, sg * (w - 8), dk)], 'body', 'box%d' % sg, (0, 0, 1))
        m.face([(x0, sg * (w - 8), dk), (x1, sg * (w - 8), dk), (x1, sg * (w - 8), dk - 5), (x0, sg * (w - 8), dk - 5)], 'body', 'box%d' % sg, (0, -sg, 0))
        m.lines([(x0, sg * w, dk), (x1, sg * w, dk)], None, 1, 1.3, (0, sg, 0))
        for a, b in ((-29, -18), (-74, -62)):                                                 # a door in each end of the box
            m.lines([(a, sg * w, 16), (b, sg * w, 16), (b, sg * w, 26), (a, sg * w, 26), (a, sg * w, 16)], None, -2, 1.2, (0, sg, 0))
            m.line(((a + b) / 2 - 1, sg * (w + .2), 21.5), ((a + b) / 2 + 1, sg * (w + .2), 21.5), 'chr', 4, 2, (0, sg, 0))
        m.face([(RX - 16, sg * 18, 3), (RX + 16, sg * 18, 3), (RX + 16, sg * 18, 27), (RX - 16, sg * 18, 27)], 'black', 'well', (0, sg, 0), tone=1)
        m.face([(x0 - .4, sg * 24 - 2.4, 19), (x0 - .4, sg * 24 + 2.4, 19), (x0 - .4, sg * 24 + 2.4, 24), (x0 - .4, sg * 24 - 2.4, 24)], 'tail', 'back', (-1, 0, 0), tone=3, lift=.4)
        for X in (FX, RX):
            m.wheels.append((X, sg * 29, R, 8.5, X > 0, dict(rim=7.4, mat='cream', ring='cream', rt=2, holes=4, at=5.2, hole=1.2, hub=3, hubmat='steel', ht=4)))
    m.face([(x0, -w, 13), (x0, w, 13), (x0, w, dk), (x0, -w, dk)], 'body', 'back', (-1, 0, 0))
    m.face([(x1, -w, 13), (x1, w, 13), (x1, w, dk), (x1, -w, dk)], 'body', 'back', (1, 0, 0))
    m.face([(x0, -20, dk - 5), (x1, -20, dk - 5), (x1, 20, dk - 5), (x0, 20, dk - 5)], 'steel', 'deck', (0, 0, 1), tone=3)
    for x in range(-70, -18, 9):
        m.line((x, -19, dk - 5), (x, 19, dk - 5), 'steel', 2, 1.2)
    m.face([(x0 - .4, -14, 17), (x0 - .4, -4, 17), (x0 - .4, -4, 22), (x0 - .4, -14, 22)], 'plate', 'back', (-1, 0, 0), tone=3, lift=.4)
    m.line((x0 - .6, -11.5, 19.5), (x0 - .6, -6.5, 19.5), 'plate', 1, 2, (-1, 0, 0))
    m.box((x0 - 3, -27, 9), (x0, 27, 14), 'black', 'bumpB')
    for y in range(-24, 24, 8):                                                              # its warning stripes
        m.face([(x0 - 3.2, y, 9.4), (x0 - 3.2, y + 4, 9.4), (x0 - 3.2, y + 6, 13.6), (x0 - 3.2, y + 2, 13.6)], 'body', 'bumpB', (-1, 0, 0), tone=4, lift=.4)
    # the winch behind the cab, and the boom: two legs that meet over the tail, held up by a post each
    m.tube((-24, -9, 31), (-24, 9, 31), 5, 'rope', 'winch', 14)
    for y in (-10.5, 10.5):
        m.tube((-24, y - 1, 31), (-24, y + 1, 31), 6.6, 'steel', 'winch%d' % y, 14)
        m.disc((-24, y + (1.1 if y > 0 else -1.1), 31), (0, 1 if y > 0 else -1, 0), 6.6, 'steel', 'winch%d' % y, 14, tone=3)
        m.box((-27, y - 1.6, dk - 5), (-21, y + 1.6, 30), 'steel', 'winch%d' % y)
    H = (-68, 0, 51.5)
    for sg in (1, -1):
        m.tube((-31, sg * 14, dk - 5), (H[0], sg * 2.4, H[2]), 2.3, 'boom', 'boom%d' % sg, 8)
        m.tube((-57, sg * 15, dk - 5), (-57, sg * 6.6, 44.5), 1.9, 'boom', 'post%d' % sg, 7)
    m.tube((-57, -7, 44), (-57, 7, 44), 1.7, 'boom', 'tie', 7)
    m.tube((H[0], -3.6, H[2]), (H[0], 3.6, H[2]), 3.6, 'steel', 'pulley', 12, bias=1)
    m.line((-26, 0, 35.6), (H[0], 0, H[2] + 3), 'rope', 4, 2)
    m.tube((H[0] - 3, 0, H[2]), (H[0] - 3, 0, 33), .9, 'rope', 'cable', 5)
    m.tube((H[0] - 3, 0, 33.4), (H[0] - 3, 0, 30), 2, 'steel', 'hook', 8)
    m.tube((H[0] - 3, 0, 30), (H[0] - 6, 0, 27), 1.2, 'steel', 'hook', 6)
    m.tube((H[0] - 6, 0, 27), (H[0] - 8, 0, 29.6), 1.1, 'steel', 'hook', 6)
    # under it, and the bumper in front
    m.box((x0 + 14, -20, 7), (60, 20, 13), 'black', 'well', bias=-1)
    q = [(64, 29), (69, 28), (71, 24), (71, -24), (69, -28), (64, -29)]
    for i in range(5):
        m.face([q[i] + (10,), q[i + 1] + (10,), q[i + 1] + (15,), q[i] + (15,)], 'chr', 'bumpF', c=(20, 0, 14))
    m.face([p + (15,) for p in q], 'chr', 'bumpF', (0, 0, 1))
    m.lines([(a - .8, b, 15) for a, b in q], 'chr', 5, 1.2)
    m.face([(71.2, -5, 10.4), (71.2, 5, 10.4), (71.2, 5, 14.6), (71.2, -5, 14.6)], 'plate', 'bumpF', (1, 0, 0), tone=2, lift=.4)
    m.line((71.4, -2.6, 12.6), (71.4, 2.6, 12.6), 'plate', 1, 2, (1, 0, 0))
    m.plan = (-78, 70, 28)
    m.ends = ((65.6, 54, 18, 28), (-74, -52, 18, 28))
    m.warp = bent(39, 57, .34, 27.2)
    m.soft = [('cream', 'cab', 0), ('body', 'hood', 0)]
    m.seats = dict(driver=(5, -8.5, 33.5), beside=(11, 8.5, 33.5))
    m.turns = (52.5, 127.5, 252, 288)
    sit(m, {0: (20, -10.4, 48), 45: (20, -10.4, 48), 90: (20, -11, 48.5), 120: (20.5, -11, 47.5), 134: (19, -11, 46.5), 154: (5, -4.5, 35.5), 172: (5, -3.5, 34.5), 180: (5.5, -2.5, 34), 195: (6, -6, 36), 210: (8, -11, 38.5), 225: (9, -15, 41.5), 245: (9.5, -18, 44.5)},
        [(37, 139.5, 'paneF1'), (149, 252, 'pane-1')], [(40.5, 143, 'paneF1'), (288, 30.5, 'pane1')])

    def wear(s):
        c = s.car
        b = np.isin(s.mat, [s.keys.index('body')])
        low = b & (c[..., 2] < 12 + 6 * lumps(c[..., 0] / 6, np.sign(c[..., 1]) * 3 + c[..., 2] / 9, 5)) & (c[..., 2] < 18)
        s.mat[low] = s.keys.index('mud')
        s.tone[low] = np.clip(s.tone[low], 1, 3)
    m.wear = wear
    m.mats['open'] = m.mats['glass']
    return m


def tipped(m, a, X=-44, Z=13):
    """the whole of it tipped nose up by a degrees over its back axle, the wheels with it"""
    c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))

    def to(p):
        p = np.asarray(p, float)
        return np.stack([X + (p[..., 0] - X) * c - (p[..., 2] - Z) * s_, p[..., 1], Z + (p[..., 0] - X) * s_ + (p[..., 2] - Z) * c], -1)

    def back(p):
        return np.stack([X + (p[..., 0] - X) * c + (p[..., 2] - Z) * s_, p[..., 1], Z - (p[..., 0] - X) * s_ + (p[..., 2] - Z) * c], -1)
    turn = lambda n: np.array([n[0] * c - n[2] * s_, n[1], n[0] * s_ + n[2] * c])
    for f in m.f + m.inside:
        f['P'], f['n'] = to(f['P']), turn(f['n'])
        f['cut'] = (lambda q: lambda p: q(back(p)))(f['cut']) if f['cut'] else None
    for l in m.l:
        l['p'], l['q'] = to(l['p']), to(l['q'])
        l['n'] = None if l['n'] is None else turn(l['n'])
    m.text = [(t[0], tuple(to(t[1]))) + tuple(t[2:]) for t in m.text]
    m.wheels = [(float(q[0]), y, r, w, 0, dict(k, z=float(q[2]))) for x, y, r, w, f, k in m.wheels for q in (to((x, y, r)),)]
    m.along = (c, 0, s_)
    w0 = m.wear

    def wear(s):
        k = s.car
        s.car = back(k)
        w0(s)
        s.car = k
    m.wear = wear
    return m


def tow_up(boots=False):
    """before the garage: its front up on a church pew and two hymn books, and Hollis's boots under it"""
    m = tipped(tow(), 15.5)
    m.mats['pew'] = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in ('#20130e', '#3e2619', '#5c3a25', '#7c5234', '#9a6c46', '#ba8c60')]
    m.mats['book'] = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in ('#260a0e', '#4c141a', '#6e1f24', '#8c2c2e', '#a8443e', '#c87060')]
    m.mats['jean'] = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in ('#141a26', '#23304a', '#344766', '#486084', '#6680a2', '#8ca4c0')]
    m.mats['boot'] = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in ('#1c100c', '#38211a', '#543226', '#704636', '#8c5e4a', '#aa7c62')]
    x0, x1 = 19, 79
    m.box((x0, -42, 9), (x1, -15, 13), 'pew', 'seat_')                                        # the seat, its foot, its back, an end at each side
    m.face([(x0, -40, 0), (x1, -40, 0), (x1, -40, 9), (x0, -40, 9)], 'pew', 'seat_f', (0, -1, 0), tone=2)
    for x in range(x0 + 10, x1, 11):
        m.line((x, -40.2, 1), (x, -40.2, 8.6), 'pew', 1, 1.6, (0, -1, 0))
    m.box((x0, -17, 13), (x1, -14, 27), 'pew', 'back_')
    for x in (x0 - 4, x1):
        m.box((x, -44, 0), (x + 4, -13, 17), 'pew', 'end%d' % x)
        m.box((x, -19, 17), (x + 4, -13, 32), 'pew', 'end%d' % x)
    fx = m.wheels[0][0] if m.wheels[0][0] > 0 else m.wheels[2][0]
    fz = max(w[5]['z'] for w in m.wheels) - m.wheels[0][2]                                      # where the front tyre's foot is: the books fill what is left
    h = (fz - 13) / 2
    m.box((fx - 17, -40, 13), (fx + 15, -19, 13 + h), 'book', 'b1')
    m.face([(fx - 16.4, -40.2, 13 + h * .22), (fx - 11, -40.2, 13 + h * .22), (fx - 11, -40.2, 13 + h * .8), (fx - 16.4, -40.2, 13 + h * .8)], 'cream', 'b1', (0, -1, 0), tone=4, lift=.5)
    m.line((fx - 8, -40.3, 13 + h * .5), (fx + 10, -40.3, 13 + h * .5), 'body', 4, 2, (0, -1, 0))
    m.box((fx - 13, -38, 13 + h), (fx + 14, -20, 13 + 2 * h), 'jean', 'b2')
    m.face([(fx - 12.4, -38.2, 13 + h * 1.2), (fx + 11, -38.2, 13 + h * 1.2), (fx + 11, -38.2, 13 + h * 1.85), (fx - 12.4, -38.2, 13 + h * 1.85)], 'cream', 'b2', (0, -1, 0), tone=4, lift=.5)
    if boots:
        for x, t in ((-5, -1.6), (6, 1.2)):
            m.tube((x, -10, 4.5), (x, -35, 4.2), 3.5, 'jean', 'leg%d' % x, 9)
            m.tube((x, -33, 4), (x + t, -39, 4), 4, 'boot', 'shoe%d' % x, 9)
            m.box((x + t - 3.4, -42, 0), (x + t + 3.4, -38, 9), 'boot', 'shoe%d' % x)
    m.plan, m.ends = (-80, 74, 30), None
    return m


DEAD = dict(sedan=(['#141f1d', '#263832', '#3b5148', '#557063', '#728c7c', '#a3b7a0', '#7f9886'], 3, 'pane11', 1), wagon=(['#231713', '#473022', '#6a4a33', '#8c6a4a', '#a98760', '#cdb48a', '#b6956d'], 11, 'pane1-1', -1),
            coupe=(['#1d1219', '#391f29', '#592d36', '#784143', '#935754', '#c08d78', '#a06660'], 23, 'pane01', 1))


def dead(kind):
    """the same car years after it gave out: down on flat tyres, its paint dull, rust where water stands, one lamp and one window gone, no plates"""
    ramp, k, gone, sd = DEAD[kind]
    K = dict(dict(sedan=SEDAN, wagon=WAGON, coupe=COUPE)[kind], body=ramp)
    m = redcar(K=K)
    m.mats['rust'] = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in ('#24120f', '#43211a', '#663420', '#8a4c28', '#a96838', '#c48a54', '#b0713f')]
    m.mats['cream'] = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in ('#3c342a', '#655a45', '#8b7e62', '#ada07f', '#c6bb99', '#dbd2b2', '#cfc5a4')]
    m.mats['moss'] = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in ('#1a2214', '#2c3a1c', '#435526', '#5f7032', '#828b46', '#a6a862')]
    for f in m.f + m.inside:
        f['P'] = f['P'] - [0, 0, 3]
    for l in m.l:
        l['p'], l['q'] = l['p'] - [0, 0, 3], l['q'] - [0, 0, 3]
    m.wheels = [(x, y, r - 3 + 3 * 0, w, 0, q) for x, y, r, w, f, q in m.wheels]
    m.l = [l for l in m.l if l['mat'] != 'plate']
    m.f = [f for f in m.f if f['mat'] != 'plate']

    def wear(s):
        c, K_ = s.car, s.keys.index
        x, y, z = c[..., 0], c[..., 1], c[..., 2]
        b = np.isin(s.mat, [K_('body'), K_('wood'), K_('cream')])
        n = lumps(x / 11, y / 11 + z / 7, k) * .76 + lumps(x / 4, y / 4 + z / 3, k + 1) * .24
        foot = np.clip((13 - z) / 14, 0, 1)                                                  # most of it along the foot, then on the flat tops
        r = b & (n > .75 - .36 * foot)
        for _ in range(3):                                                                   # whole patches, never a sprinkle
            w = sum(np.roll(r, d, a).astype(int) for d in (1, -1) for a in (0, 1))
            r = b & ((r & (w >= 2)) | (w >= 3))
        cr = r & (s.mat == K_('cream'))                                                      # on the light roof only a stain
        s.tone[cr] = np.clip(s.tone[cr] - 2, 1, 3)
        r = r & ~cr
        s.mat[r] = K_('rust')
        s.tone[r] = np.where(s.tone[r] > 0, np.clip(s.tone[r] - (n[r] > .8), 1, 5), 0)
        q = b & ~r & ~cr & (n > .70 - .36 * foot) & (s.tone > 1) & (s.tone < 6)                        # its edge, a step darker
        s.tone[q] -= 1
        t = np.isin(s.mat, [K_('chr'), K_('wall')])
        s.tone[t] = np.clip(s.tone[t] - 1, 0, 3)
        u = t & (n > .66)
        s.mat[u] = K_('rust')
        for mt, side in (('lamp', sd), ('amber', -sd), ('tail', sd)):
            d = (s.mat == K_(mt)) & (np.sign(y) == side)
            s.mat[d], s.tone[d] = K_('black'), 1
        d = (s.mat == K_('lamp'))
        s.tone[d] = np.clip(s.tone[d] - 2, 1, 3)
        g = (s.mat == K_('glass')) | (s.mat == K_('seat'))
        o = g & (s.pane == m.names.index(gone)) if gone in m.names else g & False
        s.mat[o], s.tone[o] = K_('black'), 1
        yy, xx = np.nonzero(o)
        if len(yy) > 20:                                                                     # what is left of the pane, along its foot
            e = o & (lumps(np.arange(o.shape[1])[None, :] / 2.2 + 0 * n, 0 * n, k) * 4 > (yy.max() - np.arange(o.shape[0])[:, None]))
            s.mat[e], s.tone[e] = K_('glass'), 3
        v = g & ~o & (n > .56) & (s.mat == K_('glass')) & (s.tone < 3)                             # dust on the others
        s.tone[v] = 2
        ms = (s.mat == K_('body')) & (s.nrm[..., 2] > .9) & (lumps(x / 7, y / 7, k + 7) > .84)
        s.mat[ms], s.tone[ms] = K_('moss'), np.clip(s.tone[ms] - 1, 1, 4)
    m.wear = wear
    return m


# ---------------------------------------------------------------- June's van, the bread truck, the sheriff's car, the red car after the tree
def ramp(L):
    return [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in L]


CREAM = ['#54452f', '#85714e', '#b39d70', '#d9c796', '#efe3bb', '#fffae0', '#f6edcb']


def split(P, axis, v):
    """a flat convex piece cut at v across one axis: the parts of it"""
    d = P[:, axis] - v
    if d.min() >= -1e-6 or d.max() <= 1e-6:
        return [P]
    A, B = [], []
    for i in range(len(P)):
        j = (i + 1) % len(P)
        (A if d[i] >= 0 else B).append(P[i])
        if d[i] == 0:
            B.append(P[i])
        if d[i] * d[j] < 0:
            q = P[i] + (P[j] - P[i]) * d[i] / (d[i] - d[j])
            A.append(q)
            B.append(q)
    return [np.array(q) for q in (A, B) if len(q) > 2]


def lowbar(m, part, x0, x1, z0, z1):
    """a bumper in three lengths, so that from the side only the near one is drawn"""
    k = m.names.index(part)
    o = []
    for q in m.f:
        if q['part'] != k:
            o.append(q)
            continue
        P = [q['P']]
        for y in (-13, 13):
            P = [r for p in P for r in split(np.asarray(p, float), 1, y)]
        o += [dict(q, P=p, low=int(np.sign(p[:, 1].mean())) if abs(p[:, 1].mean()) > 12 else 0) for p in P]
    m.f = o
    L_ = []
    for l in m.l:
        a, b = l['p'], l['q']
        if not all(x0 <= p[0] <= x1 and z0 <= p[2] <= z1 for p in (a, b)):
            L_.append(l)
            continue
        T = sorted([0, 1] + [t for y in (-13, 13) if abs(b[1] - a[1]) > 1e-6 for t in ((y - a[1]) / (b[1] - a[1]),) if 0 < t < 1])
        for s_, e in zip(T, T[1:]):
            y = a[1] + (b[1] - a[1]) * (s_ + e) / 2
            L_.append(dict(l, p=a + (b - a) * s_, q=a + (b - a) * e, low=int(np.sign(y)) if abs(y) > 12 else 0))
    m.l = L_
    return m


def shorter(w0, z0, d):
    """straight from an end a long roof looks longer than from anywhere else: there its far end is drawn in by d"""
    def f(P, cs, sn):
        P = w0(P, cs, sn)
        k = np.clip((abs(sn) - .88) / .08, 0, 1) * np.clip((P[..., 2] - z0) / 5, 0, 1)
        P[..., 0] += np.sign(sn) * d * k * np.clip(-np.sign(sn) * P[..., 0] / 45, 0, 1)
        return P
    return f


def shaded(w0, part):
    """and toward that far end it lies a step darker, in two steps"""
    def wear(s):
        w0(s)
        sn = s.R[1, 0]
        if abs(sn) > .9:
            far = -np.sign(sn) * s.car[..., 0]
            q = (s.mat == s.keys.index('cream')) & (s.nrm[..., 2] > .9) & (s.part == s.m.names.index(part))
            s.tone[q & (far > 14) & (s.tone > 4)] = 4
            s.tone[q & (far > 36) & (s.tone == 4)] = 3
    return wear


def rear(m, x, w, zb, half, win, mat='cream', lamp=(20.5, 17, 25)):
    """the back of a box: two doors that meet in the middle, a pane in each, lamps, a plate, a step"""
    n = (-1, 0, 0)
    m.line((x - .3, 0, 12), (x - .3, 0, half), None, -2, 2, n)
    for sg in (1, -1):
        m.lines([(x - .3, sg * w, 13), (x - .3, sg * w, half)], None, -2, 2, n)
        a, b, c, d = win
        m.face([(x - .2, sg * a, c), (x - .2, sg * b, c), (x - .2, sg * b, d), (x - .2, sg * a, d)], 'glass', 'paneB%d' % sg, n, lift=1)
        y, z0, z1 = lamp
        m.face([(x - .4, sg * y - 2, z0), (x - .4, sg * y + 2, z0), (x - .4, sg * y + 2, z1), (x - .4, sg * y - 2, z1)], 'tail', 'body', n, tone=3, lift=.8)
        m.line((x - .5, sg * y - 1, z1 - 2), (x - .5, sg * y + 1, z1 - 2), 'tail', 4, 2.4, n)
    m.line((x - .5, 2.4, zb), (x - .5, 2.4, zb - 4), 'chr', 5, 2.4, n)
    m.face([(x - .3, -13.5, 14.5), (x - .3, -4.5, 14.5), (x - .3, -4.5, 19.5), (x - .3, -13.5, 19.5)], 'plate', 'body', n, tone=3, lift=.7)
    m.line((x - .5, -11.5, 17), (x - .5, -6.5, 17), 'plate', 1, 2.4, n)
    m.box((x - 4, -24, 8.5), (x + 1, 24, 11.5), 'chr', 'bumpR')


def van():
    """June's mail van: a small tall box with a short nose, post blue below, cream above, a mustard line between"""
    m = Model(dict(COMMON, body=['#10192c', '#1c2e4c', '#2b4a70', '#406a92', '#6090b0', '#a4cad6', '#6c9cba'], cream=CREAM, band=['#4a2c10', '#86581c', '#bd8528', '#e0ab3c', '#f3cb66', '#fdeaa8']))
    m.mats['ink'] = m.mats['body']
    m.gap = 5
    W, FX, RX, R = 25.5, 37, -37, 10.5
    arch = lambda c: (np.abs(c[..., 1]) > 17) & ((np.hypot(c[..., 0] - FX, c[..., 2] - R) < 12.6) | (np.hypot(c[..., 0] - RX, c[..., 2] - R) < 12.6))
    low = lambda w, t: [(w * .93, 9.5), (w, 15), (w + .3, t - 9), (w, t - 2.4), (w * .95, t), (0, t + .8)]
    m.loft([(-57, low(W * .95, 33)), (-54.5, low(W, 33)), (40, low(W, 33)), (50, low(W * .97, 32)), (57, low(W * .90, 28.5)), (60.5, low(W * .80, 23.5))], [('body', 0)] * 5, 'body', ('body', 'body'), arch)
    b, r, t, yb, yr = 33, 55, 59, 24.4, 22
    BF, RF, BR, RR = 47, 37, -57, -55.5
    B = [(BF, yb), (BR, yb), (BR, -yb), (BF, -yb)]
    U = [(RF, yr), (RR, yr), (RR, -yr), (RF, -yr)]
    T = [(RF - 4, yr - 4), (RR + 4, yr - 4), (RR + 4, -yr + 4), (RF - 4, -yr + 4)]
    c = (-10, 0, 34)
    for i in range(4):
        j = (i + 1) % 4
        m.face([B[i] + (b,), B[j] + (b,), U[j] + (r,), U[i] + (r,)], 'cream', 'cab', c=c)
        m.face([U[i] + (r,), U[j] + (r,), T[j] + (t,), T[i] + (t,)], 'cream', 'cab', c=c)
    m.face([p + (t,) for p in T], 'cream', 'cab', (0, 0, 1))
    for i, e in enumerate(((0, 1, 0), (-1, 0, 0), (0, -1, 0), (1, 0, 0))):
        m.line(T[i] + (t,), T[(i + 1) % 4] + (t,), None, 1, 1.3, lit=e)
    for x in (-38, -14, 10):                                                                 # the ribs of its roof
        m.line((x, -yr + 4, t), (x, yr - 4, t), 'cream', 3, 1.2)
        m.line((x + 1, -yr + 4, t), (x + 1, yr - 4, t), 'cream', 5, 1.2)
    m.box((17, -6.5, t), (28, 6.5, t + 5), 'wall', 'vent')
    m.face([(18.4, -5, t + 5.1), (26.6, -5, t + 5.1), (26.6, 5, t + 5.1), (18.4, 5, t + 5.1)], 'wall', 'vent', (0, 0, 1), tone=3, lift=.4)
    F1 = [(41.6, 35.2), (20, 35.2), (20, 51), (34.4, 51)]
    for sg in (1, -1):
        for X in (FX, RX):
            m.face([(X - 13.5, sg * 14.5, 3), (X + 13.5, sg * 14.5, 3), (X + 13.5, sg * 14.5, 23.6), (X - 13.5, sg * 14.5, 23.6)], 'black', 'well', (0, sg, 0), tone=1)
            m.wheels.append((X, sg * 26.4, R, 7.5, X > 0, dict(rim=6, mat='cream', ring='wall', rt=3, holes=5, at=4.4, hole=1, hub=2.4, hubmat='chr', ht=5)))
        m.face([(-54, sg * 20, 5), (54, sg * 20, 5), (54, sg * 20, 11), (-54, sg * 20, 11)], 'black', 'well', (0, sg, 0), tone=1)
        at_side(m, F1, yb, b, yr, r, sg, mat='glass', part='pane%d' % sg, lift=.4)
        m.inside.append(dict(P=np.array([(x, sg * 22, z) for x, z in F1]), n=np.array([0, -sg, 0.]), mat='open', part=0, bias=0, lift=0, cut=None, two=True, tone=1, set=None))
        for z, tn in ((31, 4), (30, 3), (29, 2)):                                             # the mustard line all along it, three px
            m.lines([(-54, sg * (W + .1), z), (40, sg * (W + .1), z), (50, sg * W * .98, z - .6)], 'band', tn, 1.8, (0, sg, 0))
        m.lines([(17, sg * yr, 53), (17, sg * yb, 33), (17, sg * W, 28), (17, sg * W, 11.5)], None, -2, 1.9, (0, sg, .1))      # the door slides: its two seams, and the rail behind it
        m.lines([(43, sg * W, 28), (43, sg * W, 24)], None, -2, 1.9, (0, sg, .1))
        m.line((16, sg * (yb - .2), 35), (-28, sg * (yb - .2), 35), 'chr', 2, 1.8, (0, sg, .1))
        m.line((19, sg * (W + .2), 26.4), (22, sg * (W + .2), 26.4), 'chr', 5, 2, (0, sg, 0))
        m.text.append(('mail', (-8, sg * 23.2, 45), 15, sg, 'body'))
        y = lambda z: sg * (yb + (yr - yb) * (z - b) / (r - b))                               # a letter with its flap, in the paint of its foot
        for d, (x0, x1, z0, z1), mt, tn in ((.4, (-46, -31, 39, 49.5), 'body', 2), (.8, (-45, -32, 40, 48.5), 'wall', 5)):
            m.face([(x, y(z) , z) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], mt, 'cab', (0, sg, .1), lift=d, tone=tn)
        m.lines([(-45, y(48), 48), (-38.5, y(43.5), 43.5), (-32, y(48), 48)], 'ink', 3, 2.4, (0, sg, .1))
        m.far = sg
        m.tube((42, sg * 23, 36), (43, sg * 27.5, 38.5), .8, 'chr', 'mirror%d' % sg, 5)
        m.box((42.5, min(sg * 27, sg * 31), 38), (44, max(sg * 27, sg * 31), 41.6), 'chr', 'mirror%d' % sg)
        m.far = None
        for y0, z in ((16.5, 18.5),):                                                         # its face: round lamps far out, an orange one over each
            m.tube((56, sg * y0, z), (61, sg * y0, z), 4.6, 'body', 'eye%d' % sg, 16)
            m.disc((61, sg * y0, z), (1, 0, 0), 4.6, 'chr', 'eye%d' % sg, 18, tone=4)
            m.disc((61.2, sg * y0, z), (1, 0, 0), 3.4, 'lamp', 'eye%d' % sg, 16, tone=3, lift=.4)
            m.line((61.4, sg * y0 - 1, z + 1.6), (61.4, sg * y0 - 1, z + .6), 'lamp', 5, 3, (1, 0, 0))
        for d, e, tn, mt in ((1.4, 0, 4, 'chr'), (1.8, 1, 4, 'lamp')):                        # and from the side it is there too, round the corner of the nose
            m.face([(54.4 + e, sg * 22.6, 14.6 + e), (59.6 - e * .4, sg * 20.6, 14.6 + e), (59.6 - e * .4, sg * 20.6, 21.6 - e), (54.4 + e, sg * 22.6, 21.6 - e)], mt, 'body', (.3, sg, 0), tone=tn, lift=d)
        m.face([(54.6, sg * 20.8, 24.4), (57.4, sg * 20, 23), (57.4, sg * 20, 25.6), (54.6, sg * 20.8, 27)], 'amber', 'body', (.3, sg, .2), tone=4, lift=1.6)
    fx = lambda z: BF + (RF - BF) * (z - b) / (r - b)
    for sg in (1, -1):
        m.face([(fx(z), sg * y, z) for y, z in ((1, 35), (20.4, 35), (18.8, 51), (1, 51))], 'glass', 'paneF%d' % sg, (1, 0, .45), lift=.4)
    m.face([(61, -9.5, 14.5), (61, 9.5, 14.5), (61, 9.5, 20.5), (61, -9.5, 20.5)], 'black', 'body', (1, 0, 0), tone=1, lift=1.2)
    for z in (15.5, 17.5, 19.5):
        m.line((61.3, -9, z), (61.3, 9, z), 'chr', 4, 3, (1, 0, 0), near=(.6, 1))
    for z_, tn in ((25.4, 4), (24.6, 3), (23.8, 2)):                                          # the mustard line runs round the nose: light blue over it, dark under it
        m.line((58.9 + (25.4 - z_) * .7, -20.6, z_), (58.9 + (25.4 - z_) * .7, 20.6, z_), 'band', tn, 2.2, (1, 0, .5))
    m.face([(60.6, -20, 10.5), (60.6, 20, 10.5), (60.6, 20, 23), (60.6, -20, 23)], 'body', 'body', (1, 0, 0), tone=2, lift=.5)
    nz = lambda x: 32 - (x - 50) * .5
    for e, mt, tn, d in ((0, 'body', 1, .9), (1, 'wall', 5, 1.3)):                              # a letter on it
        m.face([(50.2 + e, -6 + e, nz(50.2 + e)), (50.2 + e, 6 - e, nz(50.2 + e)), (57.4 - e, 6 - e, nz(57.4 - e)), (57.4 - e, -6 + e, nz(57.4 - e))], mt, 'body', (.45, 0, 1), lift=d, tone=tn)
    m.lines([(51.4, -5, nz(51.4)), (54.6, 0, nz(54.6)), (51.4, 5, nz(51.4))], 'ink', 2, 3, (.45, 0, 1))
    q = [(58, 23.5), (63, 21), (64.5, 14), (64.5, -14), (63, -21), (58, -23.5)]
    for i in range(5):
        m.face([q[i] + (8.5,), q[i + 1] + (8.5,), q[i + 1] + (12.5,), q[i] + (12.5,)], 'chr', 'bumpF', c=(0, 0, 11))
    m.face([p + (12.5,) for p in q], 'chr', 'bumpF', (0, 0, 1))
    m.lines([(a - .8, b_, 12.5) for a, b_ in q], 'chr', 5, 1.2)
    rear(m, -57, 19, 33, 53, (3.4, 16.5, 38, 49.5), lamp=(21.4, 16, 25))
    m.box((13, -18, 14), (17, -1, 44), 'seat', 'in', inside=True)
    m.box((17, -18, 14), (28, -1, 28), 'seat', 'in', inside=True)
    m.face([(BF, 22, 10), (BR, 22, 10), (BR, 22, 34), (BF, 22, 34)], 'black', 'in', (0, 1, 0), inside=True, two=True, tone=1)
    m.face([(BF, -22, 10), (BR, -22, 10), (BR, -22, 34), (BF, -22, 34)], 'black', 'in', (0, 1, 0), inside=True, two=True, tone=1)
    m.plan, m.ends = (-59, 62, 25), ((58.4, 45, 16, 25), (-56.5, -46, 16, 25))
    lowbar(m, 'bumpR', -63, -55, 8, 13)
    m.warp = shorter(bent(33, 55, .30), 33, 13)
    m.soft = [('cream', 'cab', 0)]
    m.seats = {}                                                                             # (nobody is ever seen in it, nor in the bread truck: June stands beside it. Its windows stay dark)
    w0 = dust(5, 9, 5, 15)

    def wear(s):
        w0(s)
        if abs(s.R[0, 0]) < .4:                                                              # the letter on a side seen this narrow would be a white splinter
            q = (s.part == m.names.index('cab')) & np.isin(s.mat, [s.keys.index(k) for k in ('wall', 'ink', 'body')])
            side = (s.part == m.names.index('cab')) & (s.mat == s.keys.index('cream')) & (abs(s.nrm[..., 1]) > .8)
            s.mat[q] = s.keys.index('cream')
            s.tone[q] = int(np.median(s.tone[side])) if side.any() else 3
    m.wear = shaded(wear, 'cab')
    m.mats['open'] = m.mats['glass']
    return m


def dust(k, z0, dz, top, mats=('body',)):
    def wear(s):
        c = s.car
        b = np.isin(s.mat, [s.keys.index(q) for q in mats])
        low = b & (c[..., 2] < z0 + dz * lumps(c[..., 0] / 6, np.sign(c[..., 1]) * 3 + c[..., 2] / 9, k)) & (c[..., 2] < top)
        s.mat[low] = s.keys.index('mud')
        s.tone[low] = np.clip(s.tone[low], 1, 3)
    return wear


def bread():
    """the bread truck: the farm pickup's front and cab, behind it a tall round-topped box, butter yellow over brown wings, a loaf on its side"""
    m = coyle()
    gone = [i for i, n in enumerate(m.names) if n.startswith(('bed', 'board', 'post', 'floor'))]
    m.f = [f for f in m.f if f['part'] not in gone]
    m.l = [l for l in m.l if max(l['p'][0], l['q'][0]) > -12 or l['p'][2] < 24 and abs(l['p'][1]) > 25]
    m.text = []
    m.l = [l for l in m.l if not (min(l['p'][0], l['q'][0]) > 27 and abs(abs(l['p'][1]) - 13.4) < .1)]    # the edges of the bonnet: each only on the side that looks at us
    for sg in (1, -1):
        m.lines([(28, sg * 13.4, 40.4), (56, sg * 11.6, 37.8)], None, -2, 1.3, (0, sg, .6))
    for l in m.l:
        if l['near'] == (0, .9):                                                             # slats at every turn, never only a black mouth
            l['near'] = (.25, .9)
    m.mats.update(body=ramp(['#38210e', '#6a4316', '#a87426', '#d6a340', '#ecc768', '#fbe9ae', '#f1d27c']), choc=ramp(['#1c100c', '#38201a', '#573226', '#774834', '#986448', '#bd8c66', '#a06c50']))
    for f in m.f:
        if m.names[f['part']].startswith(('fen', 'step')) and f['mat'] in ('body', 'black'):
            f['mat'] = 'choc'
    RX = -44
    arch = lambda c: (np.hypot(c[..., 0] - RX, c[..., 2] - 12) < 14) & (np.abs(c[..., 1]) > 18)
    box = lambda w, t: [(w - .6, 11), (w, 18), (w, 32), (w * .985, 45), (w * .93, t - 6), (w * .74, t - 2), (w * .4, t - .3), (0, t)]
    m.loft([(-67, box(22.4, 54)), (-64, box(24.4, 57)), (-58, box(25, 58.6)), (-16, box(25, 59.4)), (-11.5, box(24, 57.6))], [('body', 0)] * 4 + [('cream', 0)] * 3, 'box', ('body', 'body'), arch)
    for x in (-52, -40, -28):
        for sg in (1, -1):
            m.lines([(x, 0, 59.6), (x, sg * 10, 59.2), (x, sg * 18, 57.4)], 'cream', 3, 1.4)
            m.lines([(x + 1, 0, 59.6), (x + 1, sg * 10, 59.2), (x + 1, sg * 18, 57.4)], 'cream', 5, 1.4)
    for sg in (1, -1):
        for x0, x1 in ((-64, -12.5), (-9, 26)):
            for z, tn in ((33.6, 3), (32.6, 2)):
                m.line((x0, sg * 25.1, z), (x1, sg * 25.1, z), 'choc', tn, 2, (0, sg, 0))                # one brown line from the bonnet to the back
        m.text.append(('bread', (-48, sg * 24.8, 43), 14, sg, 'choc'))
        P = [(-22 + 8.2 * math.cos(a) * (1 - .12 * (math.sin(a) < 0)), 40.6 + (4.6 if math.sin(a) > 0 else 2.6) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        q = lambda x, z: (x, sg * (25.2 - max(0, z - 32) * .03), z)
        m.face([q(x, z) for x, z in P], 'choc', 'box', (0, sg, .05), tone=4, lift=.6)                     # the loaf: its crust, three cuts, dark below
        for x in (-27, -22, -17):
            m.line(q(x, 40.6), q(x, 43.8), 'cream', 4, 2.6, (0, sg, .05))
        m.lines([q(x, z) for x, z in P[9:16]], 'choc', 2, 2.6, (0, sg, .05))
    m.box((-66, -21, 8), (-15, 21, 11.2), 'black', 'well', bias=-1)
    rear(m, -67.2, 17.5, 33, 50, (3, 14.5, 36, 46), lamp=(19.6, 17, 25))
    m.plan, m.ends = (-68, 63, 27), ((59.6, 49, 18, 28), (-65, -53, 15, 25))
    m.soft = [('cream', 'cab', 0)]
    lowbar(m, 'bumpR', -73, -65, 8, 13)
    m.warp = shorter(m.warp, 36, 13)
    m.seats, m.at, m.show = {}, {}, {}                                                       # (nobody is seen in it)
    w0 = shaded(dust(9, 10, 5, 15, ('body', 'choc')), 'box')

    def wear(s):
        w0(s)
        if abs(s.R[0, 0]) > .96:                                                             # the windscreen from its edge: paint, not a blue strip
            q = np.isin(s.part, [m.names.index('paneF1'), m.names.index('paneF-1')]) & np.isin(s.mat, [s.keys.index('glass'), s.keys.index('gum')])
            s.mat[q], s.tone[q] = s.keys.index('body'), 2
    m.wear = wear
    return m


CRUISER = dict(CAR, boot=0, body=['#141a26', '#26313f', '#3b4b5c', '#546879', '#718696', '#b4c6cc', '#7d92a0'], top='cream', gleam=None, grille=None)


def cruiser():
    """the sheriff's car: the same saloon in slate blue, its roof and its doors cream, a star on each, one red lamp on the roof"""
    m = redcar(K=CRUISER)
    m.l = [l for l in m.l if not (min(l['p'][0], l['q'][0]) > 23.5 and max(abs(l['p'][1]), abs(l['q'][1])) < 9 and l['p'][2] > 26)]      # a smooth bonnet, the same at every turn
    m.line((-47.5, 20.5, 31.4), (-47.5, -20.5, 31.4), None, -1, 1.4)                          # the boot: one seam under the window, one light lip
    m.line((-57.6, 20, 30.6), (-57.6, -20, 30.6), None, 1, 1.4)
    W = 28.5
    R_ = [(W * .902, 8.4), (W + .1, 16), (W + .5, 20), (W * .975 + .1, 27.4), (W * .905, 29.6)]
    for sg in (1, -1):
        for x0, x1 in ((-29.3, -13.1), (-12, 19.2)):
            for (y0, z0), (y1, z1) in zip(R_, R_[1:]):
                a = x0
                if x0 < -20 and z1 < 21.5:                                                   # (over the wheel the back door stops)
                    a = -24.6
                m.face([(a, sg * y0, z0), (x1, sg * y0, z0), (x1, sg * y1, z1), (a, sg * y1, z1)], 'cream', 'body', (0, sg * (z1 - z0), y0 - y1), lift=.5)
        m.text.append(('*', (3.5, sg * (W + .4), 19), 7, sg, 'star'))
        for x in (-10, -28):
            m.lines([(x, sg * (W + .4), 25), (x + 3, sg * (W + .4), 25)], 'chr', 2, 3, (0, sg, 0))
        m.line((-51.5, sg * (W + .5), 20.2), (-29, sg * (W + .6), 20.2), 'chr', 4, 2.4, (0, sg, 0))
    m.mats['star'] = ramp(['#141a26', '#1c2738', '#26364c', '#2f4460', '#3b5475', '#4c688c'])
    m.mats['red'] = ramp(['#33080e', '#661019', '#9c1a20', '#cf2f28', '#f4604a', '#ffc0a0'])
    t = 48.4                                                                                 # the lamp on its foot
    m.box((-19, -9, t), (-12, 9, t + 2.4), 'chr', 'bar', bias=-1)
    m.tube((-15.5, 0, t + 2.4), (-15.5, 0, t + 6.4), 4.4, 'red', 'lampR', 12)
    m.ball((-15.5, 0, t + 6), 4.4, 'red', 'lampR', .8, 0, 12, 6)
    for y in (-9, 9):                                                                        # a push bar before the grille
        m.box((63, y - 1.3, 9), (67.4, y + 1.3, 22.4), 'black', 'push', bias=1)
    for z in (13.5, 20.5):
        m.box((65.6, -13, z), (67.6, 13, z + 2), 'black', 'push', bias=1)
    lowbar(m, 'bumpR', -65.5, -56, 10, 18)
    m.plan = (-61, 66, 27.5)
    return m


def red_x():
    """the red car after it met a tree: its nose pushed in round the trunk, the bonnet folded up into a tent, the windscreen starred, one tyre flat, one lamp out and one hanging"""
    m = redcar()
    x0, xe, cy = 21, 62, -5

    def D(p):
        p = np.array(p, float)
        x, y, z = p[..., 0], p[..., 1], p[..., 2]
        t = np.clip((x - x0) / (xe - x0), 0, 1.1)
        g = np.exp(-((y - cy) / 17.) ** 2)
        return np.stack([x - t * (4 + 13 * g), y * (1 + .04 * t), z + t * (3.4 * g - 1) * np.clip((z - 12) / 10, 0, 1)], -1)
    fl, fr = float(D((39, -28, 11))[0]), float(D((39, 28, 11))[0])
    arch = lambda c: (np.abs(c[..., 1]) > 18) & ((np.hypot(c[..., 0] - np.where(c[..., 1] > 0, fr, fl), c[..., 2] - 11) < 13) | (np.hypot(c[..., 0] + 38, c[..., 2] - 11) < 13))
    out = []
    bonnet = lambda q: q['P'][:, 0].min() > 22 and q['P'][:, 0].max() < 58 and q['P'][:, 2].min() > 24.5
    for f in m.f:
        if f['P'][:, 0].max() <= 22:
            f['P'] = D(f['P'])
            f['cut'] = arch if f['cut'] else None
            out.append(f)
            continue
        Q = [f['P']]
        for ax, vs in ((0, (30, 37, 44, 51, 57)), (1, (-24, -16, -10, -5, 0, 6, 12, 20))):
            for v in vs:
                Q = [r for q in Q for r in split(q, ax, v)]
        for q in Q:
            for i in range(1, len(q) - 1):
                T = q[[0, i, i + 1]]
                E = D(T)
                n0, n1 = np.cross(T[1] - T[0], T[2] - T[0]), np.cross(E[1] - E[0], E[2] - E[0])
                if np.linalg.norm(n0) < 1e-6 or np.linalg.norm(n1) < 1e-6:
                    continue
                n = n1 if np.dot(n0, f['n']) > 0 else -n1
                out.append(dict(f, P=E, n=n / np.linalg.norm(n), cut=arch if f['cut'] else None))
    m.f = out
    L_ = []
    for l in m.l:
        a, b = l['p'], l['q']
        if max(a[0], b[0]) <= 22:
            L_.append(dict(l, p=D(a), q=D(b)))
            continue
        if min(a[2], b[2]) > 25 and max(abs(a[1]), abs(b[1])) < 21.5 and min(a[0], b[0]) > 22:         # what was drawn on the bonnet lies in the fold now
            continue
        k = max(1, int(np.linalg.norm(b - a) / 5))
        for i in range(k):
            L_.append(dict(l, p=D(a + (b - a) * i / k), q=D(a + (b - a) * (i + 1) / k)))
    m.l = L_
    # the bonnet: hinged at the windscreen, one ridge across it, its front edge still on the nose; its two sides are dark, and closed
    Y = (-18.6, -11, -5, 2, 10, 18.6)
    A = [D((24.5, y, 31.2 + (1 if abs(y) < 12 else 0))) for y in Y]
    R_ = [np.array([33.5 + .05 * y, y, 37.6 + .03 * y + (.8 if abs(y) < 12 else 0)]) for y in Y]
    B = [D((54.5, y, 26.6)) + (0, 0, .5) for y in Y]
    for P0, P1, e in ((A, R_, -1), (R_, B, 1)):
        for i in range(len(Y) - 1):
            for T in ((P0[i], P0[i + 1], P1[i + 1]), (P0[i], P1[i + 1], P1[i])):
                n = np.cross(T[1] - T[0], T[2] - T[0])
                m.face(T, 'body', 'lid', n if n[2] > 0 else -n)
    for i, sg in ((0, -1), (-1, 1)):
        for T in ((A[i], R_[i], B[i]),):
            m.face(T, 'black', 'lid', (0, sg, 0), tone=2)
            m.face([p - (0, 0, k) for p, k in zip(T, (0, 0, 0))] + [B[i] - (0, 0, 3), A[i] - (0, 0, 3)], 'black', 'lid', (0, sg, 0), tone=1, lift=-.5)
    m.lines(R_, None, 1, 2, (0, 0, 1))
    P = m.wheels
    m.wheels = [((fr if q[1] > 0 else fl) if q[0] > 0 else q[0], q[1], q[2], q[3], 0, dict(q[5], cant=(8 if q[1] > 0 else -9)) if q[0] > 0 else q[5]) for q in P]
    m.ends = ((D((59, 20, 5))[0], fr + 6, 18, 28), (-58, -46, 18, 28))
    m.mats['metal'] = ramp(['#201c22', '#3a3840', '#5c5c66', '#83868e', '#aeb2b4', '#dcdedb'])
    m.plan = (-61, 52, 27.5)
    lowbar(m, 'bumpR', -65.5, -56, 10, 18)
    for q in m.f + m.l:                                                                      # from the side the far half of its bent face would stand up behind the near one like a loose ring
        P = q['P'] if 'P' in q else np.array([q['p'], q['q']])
        if P[:, 0].min() > 34 and q['mat'] in ('chr', 'black', 'lamp', 'amber', 'plate') and m.names[q['part'] if 'part' in q else 0] != 'lid':
            y = P[:, 1].mean()
            q['low'] = int(np.sign(y)) if abs(y) > 12 else 0
    w0 = m.wear

    def wear(s):
        w0(s)
        c, K_ = s.car, s.keys.index
        x, y, z = c[..., 0], c[..., 1], c[..., 2]
        b = s.mat == K_('body')
        q = b & False
        for X, Y_, Z_, r in ((44, -6, 27, 5.2), (47, 20, 23, 3.4), (30, -27, 20, 3.6)):          # the paint is off in three places, where the bark went
            q |= b & (np.hypot((x - X) * .8, np.hypot(y - Y_, z - Z_)) + 2.4 * lumps(x / 2.4, y / 2.4 + z / 2, 5) < r + .6)
        s.mat[q], s.tone[q] = K_('metal'), np.clip(s.tone[q], 1, 4)
        for sg, tn in ((-1, 1),):                                                               # her side's lamp is out
            d = (s.mat == K_('lamp')) & (np.sign(y) == sg)
            s.mat[d], s.tone[d] = K_('black'), tn
        g = (s.mat == K_('glass')) & (s.pane == m.names.index('panefront'))
        if g.sum() > 30:                                                                     # the star in the windscreen
            c0 = np.array([17., -7., 38.])
            keep = (s.mat.copy(), s.tone.copy())
            for dy, dz in ((-13, 2), (-9, 6.5), (-3, 7.5), (5, 7), (13, 3), (15, -2.5), (6, -6.5), (-4, -6.5), (-11, -4.5)):
                f_ = lambda y_, z_: np.array([25 - 24 * (z_ - 30) / 16.4 + .6, y_, z_])
                s.stroke(dict(set=None, n=None, near=None, lit=None, p=D(f_(c0[1], c0[2])), q=D(f_(c0[1] + dy, c0[2] + dz)), mat='glass', tone=4, bias=3))
            bad = (s.mat != keep[0]) & ~g | (s.mat == K_('glass')) & ~g & (s.tone != keep[1])
            s.mat[bad], s.tone[bad] = keep[0][bad], keep[1][bad]
            h = g & (np.hypot(y - c0[1], (z - c0[2]) * 1.1) < 2.6)
            s.mat[h], s.tone[h] = K_('black'), 1
    m.wear = wear
    return m


def raised(m, up):
    """the whole of it stands so much higher"""
    d = np.array([0, 0, up], float)
    for f in m.f + m.inside:
        f['P'] = f['P'] + d
        f['cut'] = (lambda q: lambda c: q(c - d))(f['cut']) if f['cut'] else None
    for l in m.l:
        l['p'], l['q'] = l['p'] + d, l['q'] + d
    m.text = [(t[0], tuple(np.add(t[1], d))) + tuple(t[2:]) for t in m.text]
    b0, w0 = m.warp, m.wear
    m.warp = lambda P, cs, sn: b0(P - d, cs, sn) + d

    def wear(s):
        k = s.car
        s.car = k - d
        w0(s)
        s.car = k
    m.wear = wear
    return m


def cruiser_up():
    """the sheriff's car in Hollis's garage: up on four stacks of timber, its wheels off, its bonnet stood up, a trouble lamp hooked under it, a road map on the dashboard"""
    m = cruiser()
    m.wheels = []
    m.f = [f for f in m.f if f['mat'] != 'plate' and m.names[f['part']] != 'push']
    m.l = [l for l in m.l if l['mat'] != 'plate' and not (min(l['p'][0], l['q'][0]) > 23.5 and max(abs(l['p'][1]), abs(l['q'][1])) < 21.6 and l['p'][2] > 26)]      # (what is drawn on the bonnet goes up with it)
    z = lambda x: 31 - (x - 24) * .12 if x < 44 else 28.6 - (x - 44) * .2
    m.mats['iron'] = ramp(['#1a1c22', '#31353e', '#4e545e', '#757c86', '#a0a6aa', '#d2d6d2'])
    m.mats['rust'] = ramp(['#24120f', '#43211a', '#663420', '#8a4c28', '#a96838', '#c48a54'])
    m.mats['timber'] = ramp(['#2c1b13', '#54371f', '#7c5532', '#a47744', '#c79a62', '#e2c08c'])
    m.mats['paper'] = ramp(['#6a5c4c', '#9a8a72', '#c8b994', '#e6dabb', '#f6efd8', '#fffbe8'])
    m.face([(26, -19, z(26)), (54, -18, z(54)), (54, 18, z(54)), (26, 19, z(26))], 'black', 'bay', (0, 0, 1), tone=1, lift=.8)
    a = math.radians(60)
    H = lambda u, y, t=0: (26 + u * math.cos(a) + t * math.sin(a), y, 32 + u * math.sin(a) - t * math.cos(a))
    m.face([H(0, -19), H(31, -18), H(31, 18), H(0, 19)], 'body', 'lid', (-math.sin(a), 0, math.cos(a)))
    m.face([H(0, -19, 2), H(31, -18, 2), H(31, 18, 2), H(0, 19, 2)], 'body', 'lid', (math.sin(a), 0, -math.cos(a)), tone=1)
    for sg in (1, -1):
        m.face([H(0, sg * 19), H(31, sg * 18), H(31, sg * 18, 2.4), H(0, sg * 19, 2.4)], 'body', 'lid', (0, sg, 0), tone=2)
        m.lines([H(2, sg * 7), H(29, sg * 7)], None, -1, 1.6, (-1, 0, .5))
        m.lines([H(4, sg * 14, 2.2), H(27, sg * 13, 2.2), H(27, 0, 2.2)], None, 1, 1.8, (1, 0, -.4))
    m.face([H(31, -18), H(31, 18), H(31, 18, 2.4), H(31, -18, 2.4)], 'body', 'lid', (.4, 0, 1), tone=5)
    # what is under it: the block, two covers, the round tin of its filter, the radiator, a battery
    m.box((31, -9, 24), (50, 9, 31.6), 'iron', 'eng', bias=-2)
    for sg in (1, -1):
        m.box((32, sg * 11 - 3, 24), (49, sg * 11 + 3, 33), 'iron', 'eng%d' % sg, bias=-1)
        for x in (34, 39, 44):
            m.line((x, sg * 9, 33.1), (x, sg * 13, 33.1), 'iron', 1, 1.6)
            m.line((x + 1, sg * 14.1, 32), (x + 3, sg * 17, 29), 'black', 0, 3)
    m.tube((40, 0, 31.6), (40, 0, 35.6), 6, 'cream', 'tin', 18, bias=-2)
    m.face([(40 + 6 * math.cos(t), 6 * math.sin(t), 35.6) for t in np.linspace(0, 2 * math.pi, 18, endpoint=False)], 'cream', 'tin', (0, 0, 1), tone=3)
    m.disc((40, 0, 35.7), (0, .01, 1), 1.4, 'iron', 'tin', 8, lift=.6, tone=2)
    m.box((52.5, -15, 22), (55, 15, 30.4), 'black', 'rad', bias=1)
    m.box((28, 12, 26), (35, 17.5, 33), 'black', 'bat', bias=1)
    m.tube((49, 4, 31), (53, 8, 30), 1.3, 'black', 'hose', 6, bias=2)
    # the lamp on its hook
    q = H(28, -13, 3.4)
    m.tube(q, np.subtract(q, (0, 0, 4)), .6, 'black', 'trouble', 5)
    m.box(np.subtract(q, (2.6, 2.6, 11)), np.subtract(q, (-2.6, -2.6, 4)), 'lamp', 'trouble')
    m.box(np.subtract(q, (2.8, 2.8, 5.4)), np.subtract(q, (-2.8, -2.8, 3)), 'black', 'trouble', bias=1)
    for sg in (1, -1):                                                                       # drums where its wheels were, four nuts on each
        for X in (39, -38):
            m.tube((X, sg * 18, 11), (X, sg * 26.4, 11), 6.6, 'rust', 'drum%d%d' % (X, sg), 18)
            m.disc((X, sg * 26.4, 11), (0, sg, 0), 6.6, 'rust', 'drum%d%d' % (X, sg), 18, tone=3)
            m.disc((X, sg * 26.5, 11), (0, sg, 0), 2.2, 'iron', 'drum%d%d' % (X, sg), 10, lift=.5, tone=4)
            for t in (.8, 2.4, 3.9, 5.5):
                m.disc((X + 4.4 * math.cos(t), sg * 26.5, 11 + 4.4 * math.sin(t)), (0, sg, 0), .8, 'iron', 'drum%d%d' % (X, sg), 6, lift=.5, tone=5)
    w0 = m.wear

    def wear(s):
        w0(s)
        c, K = s.car, s.keys.index
        x, zz = c[..., 0], c[..., 2]
        b = np.isin(s.mat, [K('body'), K('cream'), K('mud')]) & (zz < 30)
        n = lumps(x / 9, zz / 6, 5) * .7 + lumps(x / 3.5, zz / 3, 6) * .3
        r = b & (n > .92 - .5 * np.clip((15 - zz) / 9, 0, 1)) & (zz < 17)
        for _ in range(3):
            w = sum(np.roll(r, e, q_).astype(int) for e in (1, -1) for q_ in (0, 1))
            r = b & ((r & (w >= 2)) | (w >= 3))
        s.mat[r], s.tone[r] = K('rust'), np.clip(s.tone[r], 1, 4)
        g = (s.mat == K('glass')) & (s.tone >= 4) & (s.tone < 6)                              # dust on the glass, and the map lies against it, folded wrong
        s.tone[g] = 3
        g = (s.mat == K('glass')) & (np.abs(c[..., 1]) > 20) & (x > -5) & (x < 5) & (zz > 31) & (zz < 36.5 + .3 * x)
        s.mat[g] = K('paper')
        s.tone[g] = np.where(np.floor(x[g] / 2.5) % 2 == 0, 4, 3)
        g &= np.abs(zz - 33.5) < .6
        s.mat[g], s.tone[g] = K('red'), 3
    m.wear = wear
    U = 11
    raised(m, U)
    for sg in (1, -1):                                                                       # and what it stands on: end grain to us, a check in each
        for k, X in enumerate((15, -18)):
            for x0, x1, z0, z1 in ((X - 10, X + 10, 0, 9), (X - 7 + k, X + 8 + k, 9, U + 8.6)):
                pt = 'pile%d%d%d' % (sg, k, z0 > 0)
                m.box((x0, min(sg * 14, sg * 29), z0), (x1, max(sg * 14, sg * 29), z1), 'timber', pt)
                cx, y = (x0 if (k + (z0 > 0)) % 2 else x1), sg * 29.1
                for r_ in (4, 8, 12, 16):
                    A = [(cx + r_ * math.cos(t) * (1 if cx == x0 else -1), y, z0 + r_ * .55 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 5)]
                    m.lines([p for p in A if x0 < p[0] < x1 and p[2] < z1 - .5], 'timber', 2, 1.6, (0, sg, 0))
                m.lines([((x0 + x1) / 2, y, z1 - .6), ((x0 + x1) / 2 + .8, y, z1 - 4)], 'timber', 0, 1.8, (0, sg, 0))
    m.face([(-34, -24, .1), (32, -24, .1), (32, 20, .1), (-34, 20, .1)], 'black', 'under', (0, 0, 1), tone=1)
    m.ends = None
    m.plan = (-61, 63, 27.5)
    return m


MAKE = dict(red=redcar, sedan=lambda **k: redcar(K=SEDAN, **k), wagon=lambda **k: redcar(K=WAGON, **k), coupe=lambda **k: redcar(K=COUPE, **k), coyle=coyle, coyle_full=lambda **k: coyle('crates', **k), sedan_x=lambda: dead('sedan'), wagon_x=lambda: dead('wagon'), coupe_x=lambda: dead('coupe'),
            tow=tow, tow_up=tow_up, tow_up_boots=lambda: tow_up(True),
            van=van, bread=bread, cruiser=cruiser, cruiser_up=cruiser_up, red_x=red_x)
