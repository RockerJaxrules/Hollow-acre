#!/usr/bin/env python3
"""bust_silas.py: Silas Crane's talk-box bust. The sexton: lean, tired, dry, gentle; he digs the graves before anyone dies.

The same man as his walking figure (spr/v3/people/silas.png): a charcoal flat cap, dusty hair over his ears, a sallow
long face with low lids and green eyes, stubble, an amber scarf wound twice with one end hanging, a slate work coat with
a clay-coloured belt. He leans on his spade: both hands on its grip, the far one over the near one. In mourning: black,
a grey scarf, the spade at home, both arms down.

  python3 bust_silas.py sketch <out.png> [two reference busts]    python3 bust_silas.py look <out.png> [k x0 y0 x1 y1]
  python3 bust_silas.py measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import tube, spline, oval  # noqa: E402

PID, NAME = 'silas', 'Silas Crane'
SAYS = '\u201cMorning! Don\u2019t mind this one. It\u2019s for later.\u201d'
RAMPS = {
    'skin': ['#5c3732', '#94614f', '#b98669', '#d5a988', '#e9c8a6', '#f8e2c4'],
    'stub': ['#4f3631', '#7d5c4e', '#a07a67', '#ba967f', '#cfae94', '#e0c6ab'],
    'stub2': ['#553632', '#895f4f', '#ad8067', '#c89f84', '#dcbb9d', '#ecd4b8'],
    'hair': ['#241a1d', '#3b2e30', '#544843', '#70685f', '#948d84', '#bdb8ae'],
    'cap': ['#1b1a20', '#2a292f', '#3c3b41', '#525156', '#6f6e70', '#96979a'],
    'coat': ['#1d1c29', '#293046', '#3d485e', '#566578', '#768a98', '#a3b7be'],
    'scarf': ['#54290f', '#84501a', '#b17626', '#d99b36', '#f3c15c', '#ffe39a'],
    'belt': ['#2f170f', '#573020', '#7e4d2e', '#a56c42', '#c99364'],
    'wood': ['#38231a', '#5f412b', '#8a6541', '#b18b5b', '#d8ba86'],
    'horn': ['#1f1512', '#46322a', '#7a5f4c', '#b29a80', '#e0d0b8'],
}
MID = {'skin': 3.6, 'stub': 3.6, 'stub2': 3.6, 'hair': 2.5, 'cap': 2.5, 'coat': 2.7, 'scarf': 2.9, 'belt': 2.3, 'wood': 2.5, 'horn': 2.2}
GAIN = {'skin': 3.2, 'stub': 3.2, 'stub2': 3.2, 'hair': 4.4, 'cap': 4.4, 'coat': 4.4, 'scarf': 4.8, 'belt': 3.0, 'wood': 4.0, 'horn': 4.0}
DITH = {'scarf': 0.3}
INNER = {'skin': '#4a2925', 'stub': '#4a2925', 'stub2': '#4a2925'}
BLACK = {'coat': ['#100f15', '#1a1920', '#27262e', '#373640', '#4d4d59', '#6e6f7e'], 'cap': ['#100f15', '#1b1a22', '#292831', '#3a3944', '#51515e', '#737484'],
         'scarf': ['#1f1e25', '#33323a', '#4a4951', '#64636a', '#828187', '#a4a3a8'], 'belt': ['#100e12', '#1d1a1f', '#2b282d', '#3e3a40', '#575259']}
PAL = {'b': '#33201d', 'k': '#141812', 'i': '#36402a', 'j': '#6d8048', 'J': '#a9bd7c', 'w': '#d6d3c6', 'W': '#ffffff', 'q': '#a5a196',
       '0': '#5c3732', '1': '#94614f', '2': '#b98669', '3': '#d5a988', '4': '#e9c8a6', '5': '#f8e2c4',
       'm': '#5a2a26', 'l': '#a8695a', 'L': '#c58d79', 'h': '#3b2e30', 'H': '#544843', 'v': '#a97a68', 'V': '#8a5a50', 't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = both([(64, 94), (50, 94), (41, 99.6), (31, 106.4), (22, 115), (19, 126), (23, 138), (29.6, 152), (32, 170), (31.4, 188), (29.6, 206), (29.6, 206)])
CAP = both([(64, 17.4), (54.6, 18), (46.6, 21), (40.8, 27), (39.4, 33.6), (42.4, 39), (52, 41.4), (64, 42)])
PEAK = both([(64, 38.6), (53.4, 38.8), (46.4, 41), (46.6, 45), (54.4, 47.6), (64, 48.4)])
STANCE = dict(lean=-5.0, slope=1.8, sway=1.2, turn=-1.0)
H = dict(face=[(64, 37), (54, 37.8), (47.8, 42.4), (46.6, 52), (47, 62), (48.4, 71), (52, 79.6), (58, 86), (64, 87.4)],
         skull=[(64, 26.6), (56, 27.4), (49, 31), (46, 37.6), (44.6, 46.6), (46, 56.6), (51, 63.6), (64, 65.6)],
         ear=[(47.8, 53), (44.8, 51.6), (42, 53.4), (41, 57.6), (41.8, 63.6), (44.4, 67.4), (47.8, 66.4)], earmat='skin', lipmat='skin',
         ey=59, ex=49, chin=90, lid='heavy', my=80, mw=6.8, smile=0.7,
         nose=dict(top=53, base=71, bridge=1.9, wing=4.2, ball=3.2, tip=1.0),
         brow=dict(pts=[(60, 51.8), (54.4, 50.4), (47.2, 53.8)], w=(1.3, 2.1, 0.4), mat='hair', light=(0.35, 0.3, 1.3), far=(0.35, 0.3, 0.9), lower=0.2),
         hollow=[(48, 65), (53.6, 68.6), (56.6, 74), (55, 81.4), (50.4, 77)],
         marks=[([(50.6, 65), (54, 66.4), (57.6, 65.4)], (1, 1, 2), None), ([(58, 72), (55, 75), (54, 79), (54.6, 82)], (2, 1, 1, 2), None), ([(49, 56.6), (47.4, 55.4)], (1,), None), ([(49, 60), (47.4, 61.4)], (1,), None),
                ([(62, 49), (62.6, 52)], (2,), None), ([(56, 45), (64, 44.4)], (2,), None)],
         mouths='soft', build=0.94, torso=TORSO, neck=[(64, 78), (55, 78), (54, 98), (58, 106), (64, 109)], at_body=(0, -4), at_head=(0, 3),
         arms=[[([(28.4, 118), (21, 133), (14.6, 149), (13, 163)], (9.4, 9.4, 9, 9)), ([(13, 163), (22, 163), (32, 158.6), (41, 153.4)], (9, 8.8, 7.8, 6.6))],
               [([(99.6, 118), (107, 133), (113.4, 149), (115, 163)], (9.2, 9.2, 8.8, 8.8)), ([(115, 163), (106, 163), (96, 158), (86.4, 152.4)], (8.8, 8.6, 7.6, 6.4))]],
         hands=[[(38, 148), (48, 146), (60, 149), (66, 155), (62, 163), (50, 164), (40, 159)], [(88, 146), (76, 141), (64, 141), (56, 146), (58, 152), (72, 155), (87, 157)]])


def coat(f, mourn):
    f.form('torso', spline(TORSO), 'coat', k=0.55)
    f.plane('torso', [(90, 104), (108, 106), (102, 140), (96, 206), (80, 206), (88, 170), (88, 140)], -0.9, 3)
    f.glow('torso', (42, 128), 14, 18, 0.7, rot=20)
    f.creases('torso', [([(24, 134), (34, 142), (47, 143)], (2.6, 1.9, 0), 1.3), ([(103, 133), (95, 141), (84, 142)], (2.4, 1.7, 0), 1.1), ([(70, 154), (58, 160), (46, 160)], (1.8, 1.5, 0), 0.9), ([(33, 188), (41, 178), (52, 172)], (2.2, 1.5, 0), 1.0)])
    # the front laps over; horn buttons
    f.fold('torso', [(71.6, 108), (72.4, 140), (72, 170), (71.6, 206)], w=3.4, d=1.6, lip=0.9, lw=3, side=-1, ends=(0.01, 0.01))
    f.ink([(72.2, 108), (73, 140), (72.6, 170), (72.2, 199)], f.ramps['coat'][0], on='torso')
    for y in (128, 172):
        f.form('btn%d' % y, oval((67.4, y), 2.5, 2.5), 'horn', k=0.9, cast=((1, 1, 1.2),), cast_on='torso')
    # pocket flaps
    f.form('flapN', spline([(34, 172), (34, 172), (49, 174.4), (49, 174.4), (48.4, 182), (48.4, 182), (34.4, 180), (34.4, 180)]), 'coat', k=0.3, body=[spline(TORSO)], cast=((0, 1, 1.3), (1, 2, 0.8)), cast_on='torso')
    f.form('flapF', spline([(80, 174.4), (80, 174.4), (94, 172), (94, 172), (93.6, 179.6), (93.6, 179.6), (80.4, 182), (80.4, 182)]), 'coat', k=0.3, body=[spline(TORSO)], lower=0.9, cast=((0, 1, 1.2),), cast_on='torso')
    f.form('belt', tube([(29, 189.6), (46, 193), (64, 194), (82, 193), (99, 189.6)], (3.6, 3.7, 3.7, 3.7, 3.6), cap=False), 'belt', k=0.6, clip='torso', cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='torso')
    # the collar turned up behind the scarf
    f.form('colN', spline([(43, 90), (35.6, 95), (33.4, 101), (38.4, 112), (48, 122), (48, 122), (56, 116), (50, 104)]), 'coat', k=0.6, cast=((1, 1, 1.3), (2, 2, 0.8)), cast_on='torso')
    f.form('colF', spline([(85, 90), (92.4, 95), (94.6, 101), (90.4, 111), (82.6, 120), (82.6, 120), (76, 115), (79.6, 104)]), 'coat', k=0.6, lower=0.8, cast=((0, 1, 1.2),), cast_on='torso')


def scarf(f):
    s = f.ramps['scarf']
    on = ['torso', 'colN', 'colF']
    f.form('sBack', spline([(44, 80), (62, 77), (82, 81), (86, 92), (80, 100), (46, 100), (40, 92)]), 'scarf', k=0.4, lower=1.8)
    f.form('sTail', spline([(72, 104), (70.6, 118), (73.6, 134), (75, 146), (75, 146), (92.6, 144), (92.6, 144), (91.6, 130), (88, 116), (85, 102)]), 'scarf', k=0.6, cast=((1, 2, 1.4), (2, 4, 0.8)), cast_on=on + ['btn128'])
    f.fold('sTail', [(76, 106), (76.6, 122), (80, 145)], w=5, d=1.5, lip=0.9, side=-1, ends=(0.1, 0.05))
    f.fold('sTail', [(82, 106), (84, 124), (87, 144)], w=4, d=1.3, lip=0.8, side=-1, ends=(0.1, 0.05))
    for i in range(7):                                       # its fringe: threads of their own lengths
        x = 76 + i * 2.6
        f.form('fr%d' % i, tube([(x, 143.6 - i * 0.3), (x + 0.4, 148), (x + (0.8, 0.2, 1, 0.4, 1.2, 0.6, 1.4)[i], 151.4 + (0, 1.6, 0.4, 2, 1, 1.8, 0)[i])], (1.5, 1.4, 1)), 'scarf', k=0.8, lower=0.3, group='fr%d' % (i % 2), cast=((1, 1, 1.0),), cast_on=on)
    f.form('sLow', spline([(36, 91), (45, 97), (60, 101), (75, 98), (87, 90), (92, 96), (89, 105), (78, 112.6), (63, 115), (48, 113), (36, 106), (32, 98)]), 'scarf', k=0.75, cast=((1, 2, 1.6), (2, 4, 1.0)), cast_on=on + ['sTail'])
    f.fold('sLow', [(35, 97), (46, 104.6), (62, 108), (77, 105)], w=4.6, d=1.5, lip=0.9, ends=(0.05, 0.3))
    f.fold('sLow', [(56, 112), (68, 111.4), (80, 107), (89, 98)], w=4, d=1.4, lip=0.8, side=1, ends=(0.4, 0.05))
    f.form('sUp', spline([(41, 83), (48, 91), (60, 95.4), (73, 94), (82, 86), (88.4, 88), (86, 96), (76, 102.6), (62, 105), (48, 102.4), (38.4, 95), (37, 87)]), 'scarf', k=0.8, cast=((0, 1, 1.6), (1, 3, 1.0)), cast_on=['sLow', 'sTail'])
    f.fold('sUp', [(39, 87), (48, 95.4), (62, 99.4), (74, 97.4)], w=4.4, d=1.5, lip=0.9, ends=(0.05, 0.3))
    f.fold('sUp', [(66, 103), (77, 98.4), (86.4, 88)], w=4, d=1.4, lip=0.8, ends=(0.4, 0.05))
    f.ink([(42, 93.6), (46, 97)], s[1], on='sUp')


SN, SF = (28.6, 121), (99.4, 121)                            # his shoulders slope


def arms(f, mourn):
    on = ['torso', 'belt', 'flapN', 'flapF', 'btn128', 'btn172']
    if mourn:                                                # his hands are behind his back
        G.sleeve(f, 'armF', SF, (112.6, 160), (88, 184), 1, 'coat', (9.4, 8.8, 8.4, 7.6, 6.6), lower=0.45, k=0.6)
        G.sleeve(f, 'armN', SN, (15.6, 160), (40, 184), -1, 'coat', (9.6, 9, 8.6, 7.8, 6.6), k=0.6)
    else:
        G.sleeve(f, 'armF', SF, (113.6, 160), (87, 152.6), 1, 'coat', (9.4, 8.8, 8.4, 7.6, 6.4), on=on, lower=0.45, cuff=(6, 'coat'))
        G.sleeve(f, 'armN', SN, (14.6, 161), (41, 157), -1, 'coat', (9.6, 9, 8.6, 7.8, 6.4), on=on, cuff=(6, 'coat'))
    shoulders(f)


def shoulders(f):
    f.melt([(16, 98), (48, 98), (41, 114), (32, 121), (16, 121)])
    f.melt([(80, 98), (112, 98), (112, 120), (96, 121), (87, 114)])


def spade(f):
    """the grip of a grave spade: a bar across the top, two arms that run together into the shaft"""
    c = dict(cast=((2, 1, 1.4), (3, 2, 0.8)), cast_on=['torso', 'belt', 'btn172', 'flapN', 'flapF'])
    f.form('shaft', tube([(63, 178), (63, 194), (63, 212)], (3.5, 3.3, 3.3), cap=False), 'wood', k=1.0, group='sp', **c)
    f.form('gl', tube([(45.6, 156), (48.6, 167), (55.6, 176), (62, 184)], (2.9, 2.9, 2.9, 2.8)), 'wood', k=1.0, group='sp', **c)
    f.form('gr', tube([(80.6, 156), (77.6, 167), (70.6, 176), (64, 184)], (2.9, 2.9, 2.9, 2.8)), 'wood', k=1.0, group='sp', lower=0.4, **c)
    f.form('bar', tube([(44.4, 156.4), (82, 156.4)], (3.4, 3.4)), 'wood', k=1.0, cast=((1, 2, 1.4),), cast_on=['torso', 'gl', 'gr'])
    f.ink([(62, 188), (62, 200)], f.ramps['wood'][3], on='shaft')
    f.ink([(64.6, 186), (64.4, 197)], f.ramps['wood'][1], on='shaft')
    f.px('179 61 01\n180 61 10', {'0': f.ramps['wood'][0], '1': f.ramps['wood'][3]}, on='shaft')


def hands(f):
    """his right hand is closed over the grip, his left lies on top of it"""
    on = ['torso', 'bar', 'gl', 'gr', 'flapN', 'flapF', 'belt', 'btn172']
    G.hand(f, 'bar', -1, (41, 156), 0, 1.12, name='nh', on=on, cut='#54312b')
    G.recuff(f, 'armN')
    G.hand(f, 'hold', 1, (86, 151.4), 2, 1.1, name='fh', on=on + ['nh'] + ['nh.f%d' % i for i in range(4)], cut='#54312b', lower=0.1)(on + ['nh', 'fh'])
    G.recuff(f, 'armF', 0.35)


# his dusty hair, a thin mass a side, from under the cap to the jaw
NEAR = [(49.6, 38), (42.6, 41), (39.6, 50), (39.4, 60), (42, 69), (39, 77.6), (39, 77.6), (45, 75.6), (47.6, 70), (47.6, 70), (49.6, 75), (50.4, 66), (49.4, 56), (49.6, 47)]
FAR = [(78.6, 38), (85.4, 41), (88.4, 50), (88.6, 60), (86, 68), (89.4, 75), (89.4, 75), (83.4, 74), (80.4, 69), (80.4, 69), (78.6, 73), (77.8, 64), (78.6, 55), (78.4, 47)]


def head(f, face, mourn):
    F.bare(f, H, face, skull=mourn, cast_on=['sUp', 'sLow'])
    f.dye('face', both([(64, 79.6), (58, 80.6), (53, 77), (48.6, 70), (45, 66), (47, 80), (56, 90), (64, 93)]), 'stub2')      # a day's beard, only on the jaw
    f.turn = STANCE['turn']
    y = f.at[1]
    G.features(f, H, face, PAL, RAMPS['skin'])
    f.at = (f.turn, y)
    F.nose(f, H, RAMPS['skin'])
    F.brows(f, H, face)
    f.at = (0, y)
    on = ['face', 'skull', 'earN', 'earF', 'sUp', 'sLow']
    f.mass('hF', FAR, lower=0.5, on=on)
    f.mass('hN', NEAR, on=on)
    f.creases('hN', [([(46, 42), (43.4, 54), (45.4, 66)], (0.8, 1.6, 0), 1.2), ([(42, 46), (41, 55), (42.6, 63)], (0, 1.2, 0), -0.9)])
    f.creases('hF', [([(82, 42), (84.6, 54), (82.6, 66)], (0.8, 1.5, 0), 1.2)])
    if mourn:                                                # bareheaded: thin hair laid across from the side
        f.mass('hTop', [(47.6, 46), (44, 38), (47, 30.6), (55, 26), (66, 24.6), (77, 27), (84, 33.6), (86, 42), (84, 50), (84, 50), (82, 44.6), (80, 46), (80, 46), (77.6, 38.6), (73, 41.6), (73, 41.6), (70, 35.4), (64, 38.8), (64, 38.8),
                        (61, 33.6), (55, 38.4), (55, 38.4), (52.6, 35.4), (50, 40)], on=on)
        f.creases('hTop', [([(79.6, 44), (79.4, 36), (73, 28.6)], (1.4, 1.5, 0), 1.2), ([(72.6, 40), (71.4, 33), (65, 27)], (1.4, 1.4, 0), 1.1), ([(63.6, 37.4), (61, 31.4), (56, 28)], (1.2, 1.2, 0), 1.0), ([(54.6, 37), (52, 33), (49, 32)], (1.0, 1.0, 0), 0.9),
                            ([(76, 38), (74, 32), (69, 27.6)], (0, 1.6, 0), -0.9), ([(66.6, 35), (64, 30.4), (59, 27.4)], (0, 1.5, 0), -0.9)])


CAP = [(42, 41), (38.6, 36.6), (39, 30), (45, 24.6), (54, 21.6), (65, 20.6), (77, 22), (86, 26), (89, 31.6), (88, 37.4), (84.6, 41), (75, 42.6), (64, 43), (52, 42.6)]
PEAK = [(42.6, 40), (53, 41.6), (64, 42), (75, 41.4), (85, 39.6), (87.4, 43.4), (83, 47), (74, 49), (62, 49.4), (50, 48.4), (42.4, 46.2), (40, 43)]


def cap(f):
    """a dark, worn cap that sags forward over its peak"""
    c = f.ramps['cap']
    hd = ['face', 'hN', 'hF', 'earN', 'earF']
    f.form('peak', spline(PEAK), 'cap', k=0.45, lower=0.8, cast=((0, 1, 1.3), (0, 2, 0.8)), cast_on=['nose', 'browN', 'browF'] + hd)
    f.ink([(43.4, 45), (51, 47.2), (62, 48.2), (74, 47.8), (83, 45.6)], [c[2], c[3], c[4], c[3], c[3], c[2]], on='peak')
    f.form('cap', spline(CAP), 'cap', k=0.4, group='cap', cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak'] + hd)
    f.creases('cap', [([(41, 39), (52, 33), (66, 36)], (2.4, 1.9, 0), 1.2), ([(87, 38), (78, 33.6), (68, 35)], (2.0, 1.5, 0), 1.0), ([(57, 23.6), (48, 27), (43, 32)], (0, 2.2, 0), -1.0), ([(66, 21), (71, 27), (70, 33)], (0.4, 1.1, 0), 0.9)])


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    f.cloth = 'thin' if mourn else 'soft'
    f.matt = {'coat': (0.5, 0.4) if mourn else (0.9, 0.5), 'scarf': (1.2, 0.5), 'cap': (1.0, 0.5), 'hair': (1.6, 0.6)}
    f.at, f.slope, f.sway = (0, -4), STANCE['slope'], STANCE['sway']
    if mourn:
        arms(f, mourn)
    coat(f, mourn)
    if mourn:
        shoulders(f)
    else:
        arms(f, mourn)
    scarf(f)
    if not mourn:
        spade(f)
        hands(f)
    f.at, f.slope, f.lean = (0, 3), 0.0, STANCE['lean']
    head(f, face, mourn)
    if not mourn:
        f.at = (0, 1)
        cap(f)
    f.at, f.lean = (0, 0), 0.0
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         34      33 to 36.5
eyes, both alike, width x height     11 x 4  8 to 12 x 4 to 6 (lids low)
iris width                           5       5 to 6
chin to the top of his cap           79      62 to 75 to the crown
mouth width                          14      12 to 14
shoulders, deltoid to deltoid        94      96 to 100 (he is lean)
shoulders with sleeves               117     105 to 121 (elbows out on the spade)
upper arm, sleeve                    21      22 to 25"""

WHO = ('A lean, tired man of about fifty-five, dry and gentle: the sexton. He digs the graves, and he digs them before anybody has died.')
HEADBOX = (28, 8, 104, 122)

if __name__ == '__main__':
    M.cli(globals())
