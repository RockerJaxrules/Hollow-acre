#!/usr/bin/env python3
"""bust_bram.py: Bram Quill's talk-box bust (sprite id bram), twelve, Orla's boy. He draws the valley from the top of the big tree.

The same boy as his walking figure: a brown mop of hair, green eyes, an orange plaid shirt under blue dungarees, his drawing pad. The far hand carries the
pad, the near one has the pencil. On the pad: the white wood he keeps drawing. At the funeral: a black jumper, a white collar, one drawing
rolled up.

  python3 bust_bram.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | install
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_gent as G  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_kids as C  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

PID, NAME, SAYS = 'bram', 'Bram', '“You can see the whole valley from up there.”'
RAMPS = dict(skin=C.SKIN['fair'], flush=C.FLUSH['fair'], hair=['#2c1a12', '#4a2f20', '#6b4a31', '#8d6945', '#b18b5e', '#dbb784'],
             shirt=['#4f1f1a', '#7e3a2a', '#ab573c', '#c97650', '#e39c72', '#f8c79e'], chk=['#3a1614', '#5e2820', '#833d2c', '#a5543c', '#c47856', '#dda37f'], den=['#152034', '#22344d', '#33506e', '#44708f', '#6596b0', '#9fc6d4'],
             paper=['#8b7d64', '#b9ab8c', '#ddd2b4', '#f4ecd6', '#fffaf0'], graph=['#45414a', '#625d66', '#837d83', '#a39c9c', '#bfb7b0'], card=['#3a3020', '#5a4c30', '#7b6a45', '#a08e62', '#c6b588'],
             brass=['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'], pencil=['#6b4412', '#a9751f', '#e0ac3a', '#f7d572', '#fff0b4'], linen=C.LINEN)
MID = dict(chk=2.8, skin=3.6, flush=3.6, hair=2.8, shirt=2.8, den=2.6, paper=2.9, card=2.4, brass=2.6, pencil=2.4, linen=3.0, graph=2.4)
GAIN = dict(chk=4.0, skin=2.7, flush=2.7, hair=4.2, shirt=4.0, den=4.0, paper=2.4, card=3.4, brass=4.4, pencil=3.6, linen=3.4, graph=3.0)
INNER = dict(chk='#4f1f1a', skin='#6b382c', shirt='#4f1f1a', den='#152034', linen='#6d6a76', card='#3a3020')
SK0 = C.SKIN['fair'][1]
PAL = C.pal('fair', ('#1f3f2a', '#4a7a48', '#8cba70'), '#3a2318')
TORSO = C.both([(64, 105), (55.4, 105.8), (47.4, 109), (40.4, 113.4), (35.4, 119), (33.2, 127.6), (36.4, 140), (38.6, 156), (38.6, 174), (37.4, 208), (37.4, 208)])
SN, SF = (40.4, 122), (87.6, 122)
R = (8.6, 8.2, 7.8, 6.9, 5.6)
STANCE = dict(slope=-0.9, sway=-0.8)
H = dict(C.TWELVE)
DY = 3
ON = ['torso', 'bib', 'skN', 'skF', 'strN', 'strF', 'btnN', 'btnF', 'pants']
PAD = [(62, 138), (62, 138), (95, 133), (95, 133), (99.6, 168), (99.6, 168), (66.6, 173), (66.6, 173)]


def dungarees(f, d):
    bib = C.both([(64, 137), (51, 136.4), (51, 136.4), (49.6, 150), (45, 160), (38.6, 167), (38, 208), (38, 208), (64, 208)])
    f.form('bib', spline(bib), 'den', k=0.5, clip='torso', cast=((0, 1, 1.0), (1, 1, 1.0)), cast_on='torso', body=[spline(TORSO)])
    f.ink([(51.6, 138.6), (64, 139.4), (76.4, 138.6)], d[3], on='bib')
    f.form('pock', spline([(56.6, 143), (56.6, 143), (71.4, 143), (71.4, 143), (71, 153), (64, 156), (57, 153)]), 'den', k=0.3, lower=-0.2, clip='bib', cast=((0, 1, 1.0),), cast_on='bib')
    f.creases('bib', [([(40, 176), (50, 172), (60, 174)], (1.9, 1.4, 0), 1.0), ([(88, 178), (79, 173), (70, 175)], (1.8, 1.3, 0), 0.9), ([(63, 184), (54, 187), (46, 193)], (1.7, 1.4, 0), 1.0), ([(66, 184), (75, 188), (84, 195)], (1.7, 1.4, 0), 1.0), ([(66, 199), (71, 192), (72, 184)], (0, 1.8, 0), -0.9), ([(82, 199), (85, 190), (84, 182)], (0, 1.4, 0), -0.8)])
    f.ink([(64.4, 173), (65, 186), (64.6, 199)], d[1], on='bib')
    f.ink([(39, 169), (52, 171.4), (64, 172), (76, 171.4), (89, 169)], d[1], on='bib')
    for n, q, low in (('strN', [(53, 110), (52.4, 122), (53, 137.6)], 0), ('strF', [(75, 110), (75.6, 122), (75, 137.6)], 0.5)):
        f.form(n, tube(q, (2.9, 2.9, 2.9), cap=False), 'den', k=0.6, lower=low, clip=['torso', 'bib'], cast=((1, 1, 1.2),), cast_on=['torso', 'bib'])
    for n, x, low in (('btnN', 53.2, 0), ('btnF', 74.8, 0.5)):
        f.form(n, oval((x, 139.6), 2.0, 2.0), 'brass', k=1.0, lower=low, cast=((1, 1, 1.2),), cast_on=['bib', 'strN', 'strF'])


def body(f, mourn):
    s, d = f.ramps['shirt'], f.ramps['den']
    f.form('torso', spline(TORSO), 'shirt', k=0.6)
    if not mourn:
        for y in range(112, 204, 9):                         # the checks go round him
            f.dye('torso', [(30, y), (47, y + 2.6), (64, y + 3.4), (81, y + 2.6), (98, y), (98, y + 1.8), (81, y + 4.4), (64, y + 5.2), (47, y + 4.4), (30, y + 1.8)], 'chk')
        for x in (43, 53, 63, 73, 83):
            f.dye('torso', [(x, 100), (x + 1.7, 100), (x + 1.7 - (64 - x) * 0.05, 150), (x + 1.7, 205), (x, 205), (x - (64 - x) * 0.05, 150)], 'chk')
    f.creases('torso', [([(36, 134), (44, 140), (52, 141)], (2.2, 1.7, 0), 1.2), ([(92, 134), (84, 140), (76, 141)], (2.0, 1.5, 0), 1.0)])
    C.neck(f, 94, 106, 8.0)
    if mourn:                                                # a black jumper to the hips, grey trousers under it
        C.ruffle(f, 'torso', (43, 128), (69, 117))
        f.creases('torso', [([(38, 176), (48, 171), (58, 173)], (2.0, 1.5, 0), 1.0), ([(90, 178), (81, 172), (71, 174)], (1.8, 1.3, 0), 0.9)])
        f.form('hem', spline(C.both([(64, 190), (50, 189.4), (37, 187.4), (37, 187.4), (37, 193), (37, 193), (50, 195.4), (64, 196)])), 'shirt', k=0.6, lower=-0.2, clip='torso', cast=((0, 1, 1.2),), cast_on='torso')
        f.form('trs', spline(C.both([(64, 196.4), (50, 195.8), (37, 193.4), (37, 193.4), (36, 209), (36, 209), (64, 209)])), 'den', k=0.4, lower=0.6, clip='torso')
    else:
        dungarees(f, d)
    for n, q, low in (('skN', [(54.4, 100.6), (54.4, 100.6), (49.4, 104.6), (48, 110.6), (51, 116.4), (51, 116.4), (58, 116), (64.4, 112.8), (64.4, 112.8), (59, 107.6)], -0.3), ('skF', C.mir([(54.4, 100.6), (54.4, 100.6), (49.4, 104.6), (48, 110.6), (51, 116.4), (51, 116.4), (58, 116), (64.4, 112.8), (64.4, 112.8), (59, 107.6)]), 0.3)):
        f.form(n, spline(q), 'linen' if mourn else 'shirt', k=0.5, lower=low, cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'neck', 'strN', 'strF', 'skN'])


def plaid(f, name, m):
    """the checks of the shirt go round the sleeve and along it, all of one width"""
    C.rings(f, name, m, (0.16, 0.42, 0.68, 0.94, 1.2, 1.46, 1.72), 1.8, 'chk')
    keep = (f.build, f.slope, f.sway)
    f.build, f.slope, f.sway = None, 0.0, 0.0
    S, E, W, u1, u2, n1, n2 = (np.array(m[k], float) for k in ('S', 'E', 'W', 'u1', 'u2', 'n1', 'n2'))
    b = (n1 + n2) / 2 * 1.12
    for o in (-3.4, 3.0):
        a, c = [S - u1 * 9 + n1 * o, S + n1 * o, E + b * o, W + n2 * o * 0.8], [S - u1 * 9 + n1 * (o + 1.7), S + n1 * (o + 1.7), E + b * (o + 1.7), W + n2 * (o * 0.8 + 1.6)]
        f.dye(name, [tuple(q) for q in a + c[::-1]], 'chk')
    f.build, f.slope, f.sway = keep


def arms(f, mourn, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    if mourn:                                                # a drawing for the grave, rolled up and tied
        G.sleeve(f, 'armF', SF_, (103, 149), (91.4, 159), 1, 'shirt', R, on=ON, lower=0.45, k=0.6, cuff=(5, 'shirt'))
        f.form('roll', tube([(34, 173), (93, 152.4)], (5.4, 5.4), cap=False), 'paper', k=0.8, cast=((1, 1, 1.4), (2, 2, 0.9)), cast_on=ON + ['hem', 'trs', 'armF'])
        f.form('roll.e', spline([(91.6, 147.6), (95, 147.4), (97.6, 151), (97.4, 155), (95, 157.2), (92, 155.6)]), 'paper', k=0.3, lower=0.9, group='rolle')
        f.form('tie', tube([(62.6, 156.8), (66.6, 167.8)], (1.2, 1.2), cap=False), 'graph', k=0.6, lower=0.8, clip='roll')
        G.sleeve(f, 'armN', SN_, (26, 149.4), (37.4, 169), -1, 'shirt', R, on=ON + ['roll'], k=0.6, cuff=(5, 'shirt'))
        C.shoulders(f, (SN_, SF_), 10)
        ov = ON + ['roll', 'roll.e', 'tie', 'armN', 'armN.cuff', 'armF', 'armF.cuff']
        C.paw(f, 'fist', 1, (91.6, 158.6), 8, 0.84, SK0, ov, lower=0.2)
        G.recuff(f, 'armF', 0.35)
        C.paw(f, 'fist', -1, (37.6, 168.8), -10, 0.84, SK0, ov + ['fhand'])
        G.recuff(f, 'armN')
        return
    m = G.sleeve(f, 'armF', SF_, (105, 151), (101, 174), 1, 'shirt', R, on=ON, lower=0.4, k=0.6)
    plaid(f, 'armF', m)
    C.shoulders(f, (SN_, SF_), 10)


def pad(f, turn):
    """his drawing pad stands on his far hand and leans on his arm; the near hand has the pencil at its edge"""
    p, on = f.ramps['paper'], ON + ['armF', 'skF']
    f.form('board', spline([(x + (1.6 if x > 80 else -1.4), y + (1.6 if y > 150 else -1.0)) for x, y in PAD]), 'card', k=0.3, cast=((-1, 1, 1.2), (1, 2, 1.0)), cast_on=on)
    f.form('page', spline(PAD), 'paper', k=0.15, cast=((0, 1, 0.8),), cast_on='board')
    q = lambda u, v: (62 + 33 * u + 4.6 * v, 138 + 35 * v - 5 * u)
    g = ('#b3ab9a', '#7d766f', '#3b373b')                    # soft pencil, pencil, the black marks on the bark
    f.form('hill', spline([q(0.03, 0.72), q(0.03, 0.72), q(0.3, 0.6), q(0.55, 0.62), q(0.97, 0.76), q(0.97, 0.76), q(0.97, 0.9), q(0.97, 0.9), q(0.03, 0.9), q(0.03, 0.9)]), 'paper', k=0.05, lower=1.0, group='page', clip='page')
    ov = ['page', 'hill']
    def fir(n, u, v, w, h):
        """a fir of three skirts, its trunk on the hill"""
        a = [(0, 0), (0.26, 0.3), (0.13, 0.3), (0.38, 0.6), (0.2, 0.6), (0.5, 0.9), (0.09, 0.9), (0.09, 1.06)]
        f.form(n, [q(u + w * x, v + h * y) for x, y in a] + [q(u - w * x, v + h * y) for x, y in a[:0:-1]], 'graph', k=0.4, group=n, clip=ov)
        for y in (0.42, 0.72):
            f.ink([q(u - w * 0.1, v + h * y), q(u + w * 0.12, v + h * (y - 0.04))], RAMPS['graph'][3], on=n, straight=True)
    fir('crown', 0.5, 0.08, 0.5, 0.56)
    fir('trunk', 0.85, 0.3, 0.26, 0.4)
    f.ink([q(0.1, 0.2), q(0.15, 0.16), q(0.19, 0.21), q(0.24, 0.16), q(0.29, 0.2)], g[1], on=ov, straight=True)   # a bird over them
    f.ink([q(0.06, 0.62), q(0.06, 0.74)], g[1], on=ov, straight=True)      # a fence down the hill
    f.ink([q(0.17, 0.58), q(0.17, 0.72)], g[1], on=ov, straight=True)
    f.ink([q(0.03, 0.68), q(0.26, 0.6)], g[1], on=ov, straight=True)
    f.ink([q(0.0, 0.93), q(1.0, 0.93)], g[0], on=['page', 'hill'], straight=True)
    ov = on + ['page', 'board', 'hill', 'crown', 'trunk']      # it stands in his hand: the fingers are bent up round its lower edge
    K.slab(f, 'fhand', [(101, 172.6), (95, 172), (87, 173), (80, 174.6), (78.6, 176.6), (81, 179.4), (88, 181.2), (95, 180.8), (101, 179)], on=ov, cut=SK0, lit=1.6, shade=2.0, base=2.8)
    for i, q in enumerate(([(81.4, 176.8), (80.4, 173.4), (80.8, 171.2)], [(85.2, 177.6), (84.2, 172.6), (84.6, 169.6)], [(89, 177.6), (88.2, 171.8), (88.6, 168.8)], [(92.8, 177), (92.4, 171.8), (92.8, 169.4)])):
        K.fin(f, 'fhand.f%d' % i, q, 1.95, (0, 0), on=ov + ['fhand'], cut=SK0, root=2.2, base=2.9, lit=1.0, shade=1.0, kn=0)
    C.cuff(f, 'armF', (102.6, 171.4), (98.8, 176.8), (5.8, 5.2), 'shirt', on, 0.5)
    m = G.sleeve(f, 'armN', turn(*SN, 0), (27.6, 150), (47, 162.4), -1, 'shirt', R, on=ON + ['page', 'board'], k=0.6, cuff=(5, 'shirt'))
    plaid(f, 'armN', m)
    f.form('pencil', tube([(60.6, 143.4), (71, 161)], (1.5, 1.5), cap=False), 'pencil', k=0.9, cast=((1, 1, 1.0),), cast_on=ON + ['page', 'board'])
    f.form('lead', tube([(70.6, 160.2), (73.4, 165)], (1.4, 0.3)), 'linen', k=0.5, group='lead')
    f.ink([(72.6, 163.6), (73.4, 165)], '#2a2426', on='lead', straight=True)
    C.paw(f, 'pen', -1, (47.4, 162), -14, 0.9, SK0, ON + ['page', 'board', 'pencil', 'lead', 'hill', 'crown', 'trunk'])
    G.recuff(f, 'armN')


MOP = [(46.4, 80), (42.6, 73), (40.8, 63), (41.6, 53), (45.6, 44.6), (52, 39), (60, 36), (69, 36), (77.4, 39.4), (83.6, 45.6), (87.4, 55), (88, 65), (86, 74), (82.6, 80), (82.6, 80), (82.4, 72), (81.6, 64), (79, 61), (79, 61), (76, 55), (70.6, 59.4), (70.6, 59.4), (67, 53.6), (60.4, 58.4), (60.4, 58.4), (57.4, 54), (51, 60.4), (51, 60.4), (48.4, 68)]
LOCKS = (('a', [(60, 39), (75, 43), (84.4, 54), (84.8, 79)], (2.8, 5.0, 3.8, 0), (0.4, 0.2, 0.6)), ('b', [(59, 40), (71, 44), (79, 51), (79.2, 61.4)], (3.0, 5.0, 4.0, 0), (0.42, 0.2, 0.9)), ('c', [(58, 40), (65, 45), (71, 51), (70.6, 59.8)], (3.0, 5.0, 4.0, 0), (0.42, 0.2, 1.1)),
         ('d', [(57, 40), (58, 47), (61.6, 52), (60.2, 58.8)], (3.0, 4.8, 3.8, 0), (0.42, 0.2, 1.2)), ('e', [(56, 40), (49, 46), (49.4, 53), (50.8, 61)], (3.0, 5.0, 4.0, 0), (0.42, 0.2, 1.2)), ('g', [(56, 40), (45.6, 46), (42.4, 60), (46, 80)], (2.8, 4.6, 3.6, 0), (0.42, 0.22, 0.9)))


def head(f, face):
    f.form('nape', spline(C.both([(64, 50), (46, 52), (42, 62), (43.6, 78), (48, 85), (56, 88), (64, 88)])), 'hair', k=0.3, lower=1.8, group='hair')


def build(face='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = C.start(RAMPS, MID, INNER, GAIN, STANCE, mourn, dict(shirt=C.BLACK, den=['#0d0e14', '#171922', '#232632', '#323644', '#474c5c', '#676d7e'], brass=['#1a1a20', '#33333c', '#50505a', '#70707a', '#90909a']))
    f.cloth, f.matt = 'soft', {'shirt': (0.8, 0.4), 'den': (0.9, 0.5), 'hair': (1.6, 0.6)}
    C.pose(f, face, 1, 24, 0.85)
    turn = f.chest(TORSO, -13, 14.0)
    body(f, mourn)
    f.build = None
    arms(f, mourn, turn)
    if not mourn:
        pad(f, turn)
        C.shoulders(f, (turn(*SN, 0), turn(*SF, 0)), 10)
    C.face(f, H, face, PAL, RAMPS['skin'], (-1.4, DY), 12, 0.6, before=lambda g: head(g, face), on=['skN', 'skF'])
    on = ['face', 'earN', 'nape', 'browN', 'browF']
    f.mass('fr', MOP, on=on)
    for n, p, w, li in LOCKS:
        f.lock('k' + n, p, w, 'hair', light=li, group='hair', cast=((1, 1, 1.3), (1, 2, 0.7)), cast_on=on + ['fr'] + ['k' + q[0] for q in LOCKS])
    T.ends(f, 'hair', [([(58, 41), (54, 37), (49.4, 35.4)], 2.0), ([(62, 40), (65, 35.6), (70, 33.6)], 2.0)], prefix='u')
    return C.done(f)


MEASURES = 'see bust_kids.py, twelve'
if __name__ == '__main__':
    C.cli(globals())
