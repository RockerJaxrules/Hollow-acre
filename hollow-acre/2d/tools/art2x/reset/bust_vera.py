#!/usr/bin/env python3
"""bust_vera.py: Vera Ashby's talk-box bust (sprite id vera), sixteen, the doctor's daughter. She prints the Wickham paper; her suitcase is always packed.

As docs/PEOPLE_LOOKS.md has her: black hair to the chin, cut a bit crooked by herself, a pencil behind the ear, light brown skin like her father's, dark brown
eyes, a bottle green pinafore over a cream jersey with a high neck and long sleeves, a printer's grey half apron, ink on two fingers. She holds the paper
she has just printed; the other hand is on the handle of her suitcase. She is not at the funeral.

  python3 bust_vera.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | install
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_gent as G  # noqa: E402
import bust_kids as C  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

PID, NAME, SAYS = 'vera', 'Vera', '“I said I’m sixteen.”'
RAMPS = dict(skin=C.SKIN['brown'], flush=C.FLUSH['brown'], hair=['#0c0c12', '#17171f', '#24252f', '#363845', '#535767', '#7f8596'],
             jersey=['#6f6250', '#9a8b73', '#c4b598', '#e4d8bd', '#f7f0dc', '#fffdf2'], pin=['#0d2119', '#163529', '#21503d', '#306b52', '#4d8c70', '#83b79a'],
             apron=['#2f3038', '#484a54', '#656873', '#858892', '#a7aab0', '#cfd0d0'], paper=['#857b68', '#b0a68e', '#d6cdb4', '#efe8d2', '#fdf9ec'],
             case=['#2e1812', '#52301e', '#7a4c2e', '#9f6b42', '#c4925f', '#e6bd8c'], brass=['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
             brow=['#120d10', '#1c1417', '#2a1f22', '#3a2b2d', '#4c3a3a'], pencil=['#6b4412', '#a9751f', '#e0ac3a', '#f7d572', '#fff0b4'])
MID = dict(skin=3.6, flush=3.6, hair=2.1, jersey=3.0, pin=2.6, apron=2.7, paper=2.9, case=2.6, brass=2.6, pencil=2.4, brow=1.8)
GAIN = dict(skin=2.7, flush=2.7, hair=4.0, jersey=3.6, pin=3.8, apron=3.6, paper=2.4, case=4.0, brass=4.4, pencil=3.6, brow=2.0)
INNER = dict(skin='#573020', jersey='#6f6250', pin='#0d2119', apron='#2f3038', paper='#6d6350', case='#2e1812')
SK0 = C.SKIN['brown'][1]
PAL = C.pal('brown', ('#1c100c', '#3e2418', '#7a4c30'), '#1a1518', ('#7a3a2c', '#b87458', '#cf9472'))
TORSO = C.both([(64, 101), (57, 101.6), (50, 104.6), (42.4, 108.4), (36.6, 113), (34, 120.6), (37, 133), (39.6, 147), (40.4, 160), (38.4, 180), (35, 208), (35, 208)])
SN, SF = (41, 116.4), (87, 116.4)
R = (8.0, 7.5, 7.2, 6.3, 5.0)
STANCE = dict(slope=-1.0, sway=-0.8)
H = dict(C.SIXTEEN, brow=dict(C.SIXTEEN['brow'], mat='brow'))
DY = -3
ON = ['torso', 'pin', 'strN', 'strF', 'roll', 'apron', 'band']


def body(f):
    p = f.ramps['pin']
    f.form('torso', spline(TORSO), 'jersey', k=0.6)
    f.creases('torso', [([(37, 128), (45, 134), (53, 135)], (2.0, 1.5, 0), 1.0), ([(91, 128), (83, 134), (75, 135)], (1.8, 1.4, 0), 0.9)])
    f.form('pin', spline(C.both([(64, 124), (52, 123), (52, 123), (50, 134), (43, 142), (38.4, 148), (38.4, 160), (37, 180), (34, 209), (34, 209), (64, 209)])), 'pin', k=0.5, clip='torso', cast=((0, 1, 1.0), (1, 1, 1.0)), cast_on='torso', body=[spline(TORSO)])
    f.ink([(52.6, 125.4), (64, 126.4), (75.4, 125.4)], p[3], on='pin')
    for n, q, low in (('strN', [(48.4, 103), (51, 113), (54.6, 125)], 0), ('strF', [(79.6, 103), (77, 113), (73.4, 125)], 0.5)):
        f.form(n, tube(q, (3.4, 3.4, 3.4), cap=False), 'pin', k=0.6, lower=low, clip=['torso', 'pin'], group='pin', cast=((1, 1, 1.2),), cast_on=['torso', 'pin'])
    C.neck(f, 88, 102, 6.6)
    f.form('roll', spline(C.both([(64, 103.6), (58, 102.4), (54, 99.4), (51, 98), (48.6, 101.6), (48.6, 107), (52.4, 111), (58, 113), (64, 113.6)])), 'jersey', k=0.8, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['torso', 'neck', 'strN', 'strF'])
    for i in range(11):                                      # ribbed, and turned over once
        t = (i - 5) / 5.4
        x, u = 64 + 15.0 * math.sin(t * 1.35), 1 - math.cos(t * 1.2)
        f.ink([(x, 105.2 - 5.4 * u), (x, 111.6 - 5.6 * u)], f.ramps['jersey'][2], on='roll', straight=True)
    f.form('apron', spline(C.both([(64, 163), (52, 162.4), (43, 160.6), (43, 160.6), (41.6, 180), (40.6, 209), (40.6, 209), (64, 209)])), 'apron', k=0.4, clip='pin', cast=((1, 1, 1.2), (-1, 1, 0.8)), cast_on='pin')
    f.form('band', spline(C.both([(64, 161), (52, 160.4), (39, 157.6), (39, 157.6), (38.6, 163), (38.6, 163), (52, 166), (64, 166.6)])), 'apron', k=0.5, lower=-0.2, clip=['pin', 'apron'], cast=((0, 1, 1.2),), cast_on=['pin', 'apron'])
    f.creases('apron', [([(50, 208), (51, 186), (50, 168)], (2.4, 1.6, 0), 1.0), ([(62, 208), (61, 190), (62, 172)], (2.0, 1.4, 0), 0.8)])


def arms(f, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    case(f)
    G.sleeve(f, 'armF', SF_, (98.4, 148), (90.4, 179), 1, 'jersey', R, on=ON + ['hdl', 'case'], lower=0.4, k=0.6, cuff=(5, 'jersey'))
    C.paw(f, 'bar', 1, (91, 184), 0, 0.84, SK0, ON + ['hdl', 'case'], lower=0.2)
    G.recuff(f, 'armF', 0.35)
    news(f)
    G.sleeve(f, 'armN', SN_, (29.4, 144), (45.6, 154), -1, 'jersey', R, on=ON + ['sheet', 'fold'], k=0.6, cuff=(5, 'jersey'))
    C.shoulders(f, (SN_, SF_), 9)
    C.paw(f, 'lay', -1, (46, 153.6), -12, 0.86, SK0, ON + ['sheet', 'fold'])
    ink(f)
    G.recuff(f, 'armN')


def ink(f):
    """the printer's ink on two of her fingers"""
    for n in ('hand.f2', 'hand.f3'):
        q = f.where(n) & (f.X > 65.4)
        f.mat[q], f.val[q] = f.mats.index('hair'), f.val[q] - 0.4


def case(f):
    """her brown suitcase stands before her, packed"""
    on = ON
    f.form('hdl', tube([(66.4, 193), (67, 187.6), (71, 185), (80, 184.4), (89, 185), (93, 187.6), (93.6, 193)], (1.9,) * 7), 'case', k=1.0, lower=0.6, cast=((1, 2, 1.2),), cast_on=on)
    f.form('case', spline([(52, 194), (55, 191), (82, 189.6), (108, 191), (111, 194), (112, 210), (112, 210), (51, 210), (51, 210)]), 'case', k=0.5, cast=((-1, 1, 1.4), (-2, 2, 0.8)), cast_on=on)
    f.ink([(52, 198), (82, 196.6), (112, 198)], RAMPS['case'][0], on='case')
    for n, x in (('c0', 61), ('c1', 100)):
        f.form(n, spline([(x - 3, 193.6), (x - 3, 193.6), (x + 3, 193.4), (x + 3, 193.4), (x + 2.6, 200.4), (x + 2.6, 200.4), (x - 2.6, 200.6), (x - 2.6, 200.6)]), 'brass', k=0.5, cast=((1, 1, 1.2),), cast_on='case')


def news(f):
    """the Wickham paper, folded once, a line of black letters at its head"""
    p, on = f.ramps['paper'], ON + ['hdl', 'case', 'armF']
    f.form('sheet', spline([(47, 130), (47, 130), (77.6, 134.6), (77.6, 134.6), (72.4, 171), (72.4, 171), (42, 166.4), (42, 166.4)]), 'paper', k=0.18, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=on)
    q = lambda u, v: (47.4 + 30 * u - 5 * v, 131 + 4.4 * u + 35 * v)
    for v, a, b, c in ((0.07, 0.1, 0.9, '#2a2830'), (0.11, 0.1, 0.9, '#2a2830'), (0.19, 0.06, 0.94, '#8d8676')):
        f.ink([q(a, v), q(b, v)], c, on='sheet', straight=True)
    for i, v in enumerate((0.27, 0.35, 0.43, 0.51, 0.59, 0.67, 0.75, 0.83, 0.91)):
        for a, b in ((0.08, 0.46), (0.54, 0.92 if i % 3 else 0.8)):
            f.ink([q(a, v), q(b, v)], '#a39b88', on='sheet', straight=True)
    f.ink([q(0.0, 0.5), q(1.0, 0.5)], p[2], on='sheet', straight=True)


BACK = [(45, 58), (41.4, 70), (40.4, 82), (40.4, 92), (42.4, 99), (46, 101), (52, 97), (64, 95), (76, 96), (80.6, 99.6), (85.6, 98), (88.8, 93), (89, 82), (88.4, 70), (86, 58), (76, 48), (54, 48)]
# her own cut: parted on one side, the fringe swept over to the other, chin-long at the sides, one side a finger shorter
CAP = [(48, 80), (47.6, 90), (46.4, 97), (43.6, 101.6), (43.6, 101.6), (39.8, 95), (39.6, 86), (40, 76), (39.6, 66), (41, 55), (45.6, 46.4), (52.4, 40.4), (61, 37.4), (70, 37.6), (78.6, 41), (84.6, 48), (88, 57), (88.4, 66), (87, 71), (83.6, 73), (83.6, 73), (82.6, 67), (80, 59.6), (76, 54), (72, 50.4), (72, 50.4), (68, 57), (61.6, 60.6), (61.6, 60.6), (57.6, 59), (52, 62.6), (52, 62.6), (49.4, 66), (47.8, 72)]
LOCKS = (('a', [(72, 40), (79.6, 44), (85.4, 54), (84.8, 71)], (2.0, 4.0, 3.6, 0.6), (0.45, 0.2, 1.4)), ('b', [(72, 41), (77.4, 47), (81.4, 55), (82.4, 64)], (1.2, 2.8, 2.4, 0.3), (0.5, 0.2, 1.1)), ('c', [(72, 40), (70.6, 47), (66.4, 54), (61.6, 60.4)], (2.4, 4.6, 3.8, 0.4), (0.42, 0.2, 1.4)),
         ('d', [(71, 39), (64, 44), (57.6, 52), (52.2, 62.2)], (2.6, 5.0, 4.2, 0.4), (0.42, 0.18, 1.5)), ('e', [(70, 38.6), (56, 41), (48.6, 50), (46.8, 64), (47, 80)], (2.4, 4.6, 4.0, 2.6, 0.4), (0.38, 0.14, 1.4)), ('g', [(66, 38.4), (49, 42.6), (42.6, 56), (43.2, 76), (43.4, 100.6)], (2.2, 4.4, 4.0, 3.6, 0.6), (0.4, 0.14, 1.5)))


def head(f, face):
    f.form('nape', spline(BACK), 'hair', k=0.4, lower=0.4, group='hair', cast=((0, 1, 1.2),), cast_on=['roll', 'neck', 'torso'])
    for i, (q, w) in enumerate((([(80, 56), (84, 70), (82.6, 84), (81, 98.4)], (2, 3.4, 3.4, 0.8)), ([(84, 54), (87, 68), (87, 82), (85, 97)], (1.6, 2.6, 2.8, 0.8)))):
        f.lock('n%d' % i, q, w, 'hair', light=(0.62, 0.16, 1.5), lower=0.2, group='hair', cast=((1, 1, 1.0),), cast_on=['nape', 'n0', 'neck', 'roll'])


def build(face='neutral', wear='day'):
    f = C.start(RAMPS, MID, INNER, GAIN, STANCE)
    f.DARK = ('hair',)
    f.cloth, f.matt = 'knit', {'jersey': (0.8, 0.4), 'pin': (0.9, 0.5), 'hair': (2.4, 0.8)}
    C.pose(f, face, -1, 23, 0.85)
    turn = f.chest(TORSO, 12, 13.0)
    body(f)
    f.build = None
    arms(f, turn)
    C.face(f, H, face, PAL, RAMPS['skin'], (0, DY), -10, -1.4, before=lambda g: head(g, face), on=['roll'])
    on = ['face', 'earF', 'nape', 'browN', 'browF']
    f.mass('fr', CAP, on=on)
    for n, p, w, li in LOCKS:
        f.lock('k' + n, p, w, 'hair', light=li, group='hair', cast=((1, 1, 1.0), (1, 2, 0.6)), cast_on=on + ['fr'] + ['k' + q[0] for q in LOCKS])
    f.form('pencil', tube([(83, 72.6), (96, 64.4)], (1.5, 1.5), cap=False), 'pencil', k=0.9, group='pencil', cast=((0, 1, 1.2),), cast_on=['ka', 'kb', 'fr', 'face', 'nape', 'n0', 'n1'])
    G.ear(f, H, 'earO')
    return C.done(f)


MEASURES = 'see bust_kids.py, sixteen'
if __name__ == '__main__':
    C.cli(globals())
