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
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline, oval  # noqa: E402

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

TORSO = both([(64, 94), (50, 94), (41, 99), (31, 104), (21.6, 111), (18.6, 122), (23, 138), (29.6, 152), (32, 170), (31.4, 188), (29.6, 206), (29.6, 206)])
CAP = both([(64, 17.4), (54.6, 18), (46.6, 21), (40.8, 27), (39.4, 33.6), (42.4, 39), (52, 41.4), (64, 42)])
PEAK = both([(64, 38.6), (53.4, 38.8), (46.4, 41), (46.6, 45), (54.4, 47.6), (64, 48.4)])
H = dict(face=[(64, 36), (53, 37), (47.4, 42), (46.8, 52), (47.2, 61), (48.8, 71), (52.4, 80.4), (58.4, 88), (64, 90.4)],
         skull=[(64, 26.6), (56, 27.4), (49, 31), (46, 37.6), (44.6, 46.6), (46, 56.6), (51, 63.6), (64, 65.6)],
         ear=[(47.8, 53), (44.8, 51.6), (42, 53.4), (41, 57.6), (41.8, 63.6), (44.4, 67.4), (47.8, 66.4)], earmat='skin', lipmat='skin',
         ey=59, ex=48, chin=90, lid='heavy', my=80, mw=6.8, smile=0.7,
         nose=dict(top=53, base=73, bridge=2.4, wing=5.0, ball=3.8, tip=1.6, bump=0.5),
         brow=dict(pts=[(60.4, 51.6), (54.4, 51), (47, 53.8)], w=(1.5, 1.8, 0.4), mat='hair', light=None, lower=0.5),
         hollow=[(48.4, 66), (53.4, 69), (57.4, 76), (56, 83), (51, 78)],
         marks=[([(50.6, 65), (54, 66.4), (57.6, 65.4)], (2, 1, 2), None), ([(58.6, 73.4), (56, 76), (55.2, 79.6)], (2, 1, 2), None)],
         torso=TORSO, neck=[(64, 78), (55, 78), (54, 98), (58, 106), (64, 109)], at_body=(0, -4), at_head=(0, 3),
         arms=[[([(28.4, 118), (21.6, 132), (16.6, 146), (16.4, 158)], (9.4, 9.4, 9, 9)), ([(16.6, 158.4), (24, 159.4), (32, 157), (40, 153.4)], (9, 8.8, 7.8, 6.6))],
               [([(99.6, 118), (106.4, 132), (111.4, 146), (111.6, 158)], (9.2, 9.2, 8.8, 8.8)), ([(111.4, 158.4), (104, 159.4), (96, 156.6), (87, 152.4)], (8.8, 8.6, 7.6, 6.4))]],
         hands=[[(38, 148), (48, 146), (60, 149), (66, 155), (62, 163), (50, 164), (40, 159)], [(88, 146), (76, 141), (64, 141), (56, 146), (58, 152), (72, 155), (87, 157)]])


def coat(f, mourn):
    f.form('torso', spline(TORSO), 'coat', k=0.55)
    f.plane('torso', [(90, 104), (108, 106), (102, 140), (96, 206), (80, 206), (88, 170), (88, 140)], -0.9, 3)
    f.glow('torso', (42, 128), 14, 18, 0.7, rot=20)
    f.fold('torso', [(26, 132), (33, 137), (43, 137), (53, 132)], w=7, d=1.7, lip=0.9, ends=(0.05, 0.7))
    f.fold('torso', [(29, 143), (36, 149), (46, 150)], w=6, d=1.5, lip=0.8, ends=(0.05, 0.7))
    f.fold('torso', [(102, 132), (95, 138), (84, 138)], w=6, d=1.6, lip=0.7, side=-1, ends=(0.05, 0.7))
    f.fold('torso', [(33, 186), (39, 176), (48, 170)], w=6, d=1.4, lip=0.7, side=1, ends=(0.05, 0.6))
    f.fold('torso', [(95, 186), (88, 177), (78, 173)], w=6, d=1.4, lip=0.6, side=-1, ends=(0.05, 0.6))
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


def arms(f, mourn):
    if mourn:
        M.arm_down(f, 'armN', (28.4, 118), -1, 'coat', (9.4, 9, 6.8))
        M.arm_down(f, 'armF', (99.6, 118), 1, 'coat', (9.2, 8.8, 6.8), lower=0.6)
    else:
        f.form('armN.up', tube(H['arms'][0][0][0], H['arms'][0][0][1]), 'coat', group='armN', cast=((2, 1, 1.0),), cast_on='torso')
        f.form('armN.low', tube(H['arms'][0][1][0], H['arms'][0][1][1]), 'coat', group='armN', cast=((1, 3, 1.5), (1, 6, 0.8)), cast_on=['torso', 'flapN'])
        f.fold('armN', [(29.6, 126), (24, 133), (15.6, 136)], w=6, d=1.6, lip=0.9, side=-1, ends=(0.1, 0.7))
        f.fold('armN', [(26, 147), (19.6, 150), (9.6, 147)], w=6, d=1.9, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.fold('armN', [(26.4, 149), (19.6, 155.6), (9, 158)], w=5.6, d=1.7, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.fold('armN', [(28, 149.6), (28, 157), (23, 165)], w=5.6, d=1.6, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.form('armF.up', tube(H['arms'][1][0][0], H['arms'][1][0][1]), 'coat', group='armF', lower=0.5)
        f.form('armF.low', tube(H['arms'][1][1][0], H['arms'][1][1][1]), 'coat', group='armF', lower=0.3, cast=((0, 3, 1.5), (0, 6, 0.8)), cast_on=['torso', 'flapF'])
        f.fold('armF', [(94, 126), (101, 133), (111, 136)], w=6, d=1.5, lip=0.8, ends=(0.1, 0.7))
        f.fold('armF', [(101, 147.6), (108, 150.6), (118.6, 148)], w=6, d=1.8, lip=0.8, ends=(0.05, 0.6))
        f.fold('armF', [(100.4, 149.6), (107, 156.4), (118, 159)], w=5.6, d=1.6, lip=0.8, ends=(0.05, 0.6))
        f.fold('armF', [(99, 149.6), (99, 157), (103.4, 165)], w=5.6, d=1.5, lip=0.8, side=1, ends=(0.05, 0.6))
    f.plane('armF', [(90, 106), (98, 120), (100, 150), (92, 150), (88, 130)], -0.8, 2)
    f.melt([(16, 98), (48, 98), (42, 124), (16, 124)])
    f.melt([(80, 98), (112, 98), (112, 124), (86, 124)])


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
    """his right hand holds the grip, four fingers over the bar; his left lies on top of it, its thumb along the edge"""
    sk, sk0 = f.ramps['skin'], '#54312b'
    c = dict(cast=((1, 1, 1.2), (1, 2, 0.7)), cast_on=['torso', 'bar', 'gl', 'gr', 'flapN'])
    f.form('cuffN', tube([(35.4, 155.4), (42.4, 152.4)], (7.2, 6.8), cap=False), 'coat', cast=((1, 1, 1.0),), cast_on='torso')
    f.form('nh', spline([(41.6, 147), (48, 145), (58, 147), (67, 151), (70, 157), (66, 160), (54, 160), (44, 158.6)]), 'skin', k=0.6, group='nh', lower=0.4, **c)
    for i, (p, w) in enumerate((([(47.4, 155), (47, 160), (48.4, 164.4)], (2.7, 2.7, 2.0)), ([(53.2, 155.6), (53, 162), (54, 167.6)], (2.9, 3.0, 2.2)),
                                ([(59.2, 155.6), (59.4, 162.6), (60, 168.4)], (3.0, 3.1, 2.3)), ([(65.2, 155.6), (65.6, 161.4), (65.6, 166)], (2.9, 2.9, 2.2)))):
        f.form('nh.f%d' % i, tube(p, w), 'skin', k=0.9, group='nf%d' % i, inner=sk0, lower=0.4, **c)
        f.px('%d %d %s' % (int(p[2][1]), int(p[2][0]) - 1, '55'), PAL, on='nh.f%d' % i)
    f.form('cuffF', tube([(90, 155), (83, 150.6)], (7, 6.6), cap=False), 'coat', lower=0.3, cast=((-1, 1, 1.0),), cast_on=['torso', 'bar', 'nh', 'gr'])
    o = dict(cast=((0, 1, 2.2), (0, 2, 1.8), (0, 3, 1.0), (-1, 4, 0.5)), cast_on=['torso', 'bar', 'nh', 'gr'])
    f.form('fh', spline([(84, 144.6), (77, 140.6), (68, 138.6), (59, 139), (51.4, 141.6), (46.4, 145.6), (45, 149.6), (48.4, 152.6), (56, 153.4), (66, 154.4), (76, 156), (84, 156)]), 'skin', k=0.75, group='fh', inner=sk0, **o)
    f.form('fh.th', tube([(80, 152.6), (72, 154.6), (65.4, 156.6), (60.6, 157)], (3, 3, 2.7, 2.0)), 'skin', k=0.9, group='fth', inner=sk0, cast=((0, 1, 1.6), (0, 2, 0.8)), cast_on=['nh', 'bar', 'fh'])
    # the three long fingers lie side by side: soft lines between them, one light on each knuckle
    f.ink([(46.6, 145.4), (53, 142.8), (61, 142.6)], [sk[1], sk[1], sk[2]], on='fh')
    f.ink([(45.6, 149), (53, 146.8), (62, 147)], [sk[1], sk[1], sk[2]], on='fh')
    f.px('140 60 555\n144 62 55\n149 63 55\n157 60 55', PAL, on='fh')


# his dusty hair under the cap: two locks behind the ear, two that lie against the cheek; the far side its own
HAIR = [('hB1', [(46, 40), (41.6, 49), (40, 59), (42.6, 68), (40.6, 75)], (2.8, 3.8, 4.2, 3.2, 0), (0.3, 0.12, 1.1)),
        ('hB2', [(47, 40), (44.4, 52), (44.4, 64), (47.4, 73), (45.6, 80)], (2.8, 3.6, 4, 3, 0), (0.62, 0.1, 0.9)),
        ('hF1', [(82, 40), (86.4, 49), (88, 59), (85.6, 68), (87.4, 74)], (2.8, 3.8, 4, 3, 0), (0.3, 0.1, 0.5)),
        ('hF2', [(81, 40), (83.6, 52), (83.6, 63), (80.8, 72), (82, 78)], (2.8, 3.4, 3.8, 2.8, 0), (0.6, 0.09, 0.4))]
TEMPLE = [('hT1', [(45.4, 40), (42, 47), (41.6, 54), (44.4, 61.4)], (3, 4, 3.6, 0), (0.4, 0.16, 1.4)),
          ('hT2', [(49.4, 42), (48.4, 49), (47.6, 56), (49.4, 63)], (2.4, 2.8, 2.2, 0), (0.35, 0.16, 1.2)),
          ('hT4', [(82.6, 40), (86, 47), (86.4, 54), (83.4, 61)], (2.8, 3.8, 3.4, 0), (0.35, 0.14, 0.7)),
          ('hT3', [(78.6, 42), (79.6, 49), (80, 55), (78.4, 61.4)], (2.2, 2.6, 2, 0), None)]


def head(f, face):
    for n, p, w, li in HAIR:
        f.lock(n, p, w, 'hair', light=li, lower=0.4 if 'F' in n else 0, cast=((1, 1, 1.0),), cast_on=['sUp', 'sLow', 'hB1', 'hF1'])
    F.bare(f, H, face, skull=False, cast_on=['sUp', 'sLow', 'hB1', 'hB2', 'hF1', 'hF2'])
    # a day's beard: one flat tone along the jaw and round the mouth, a softer one at its edge
    f.dye('face', both([(64, 73.4), (59, 74), (55, 72.6), (50, 67), (45, 64.6), (47, 78), (56, 90), (64, 93)]), 'stub2')
    f.dye('face', both([(64, 76), (59, 76.4), (54.6, 75.4), (50, 70.4), (46, 68), (48, 80), (56, 91), (64, 94)]), 'stub')
    F.features(f, H, face, PAL, RAMPS['skin'])
    F.nose(f, H, RAMPS['skin'])
    F.brows(f, H, face)
    for n, p, w, li in TEMPLE:
        f.lock(n, p, w, 'hair', light=li, cast=((1, 1, 1.2),), cast_on=['face', 'earN', 'earF', 'hT1', 'hT4'])


def cap(f):
    c = f.ramps['cap']
    f.form('peak', spline(PEAK), 'cap', k=0.7, cast=((0, 1, 1.6), (0, 2, 1.4), (1, 4, 0.9)), cast_on=['face', 'hT1', 'hT2', 'hT3', 'hT4', 'earN', 'earF', 'nose', 'browN', 'browF'], lower=0.3)
    f.ink([(48.4, 43.6), (55, 45.8), (64, 46.4), (73, 45.8), (79.6, 43.6)], [c[2], c[3], c[4], c[3], c[2], c[1]], on='peak')
    f.form('cap', spline(CAP), 'cap', k=0.6, cast=((0, 1, 1.5), (0, 2, 0.8)), cast_on=['peak', 'hT1', 'hT2', 'hT3', 'hT4', 'earN', 'earF', 'hB1', 'hB2', 'hF1', 'hF2'])
    # the panels meet at a button; the cloth sags forward over the peak
    f.fold('cap', [(62.4, 16), (55.6, 25), (53.4, 41)], w=5, d=1.4, lip=0.9, side=-1, ends=(0.15, 0.1))
    f.fold('cap', [(65.6, 16), (72.4, 25), (74.6, 41)], w=5, d=1.4, lip=0.9, side=1, ends=(0.15, 0.1))
    f.fold('cap', [(38, 34), (47, 36.6), (60, 34.6)], w=5, d=1.4, lip=0.8, side=1, ends=(0.1, 0.6))
    f.fold('cap', [(90, 34), (81, 36.4), (69, 34.6)], w=5, d=1.4, lip=0.8, side=-1, ends=(0.1, 0.6))
    f.glow('cap', (54, 23), 11, 5, 0.8, rot=-14)
    f.form('knob', oval((64, 18.4), 3.2, 1.8), 'cap', k=1.0, group='cap', cast=((0, 1, 1.0),), cast_on='cap')


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN, {} if mourn else DITH)
    f.at = (0, -4)
    coat(f, mourn)
    arms(f, mourn)
    scarf(f)
    if not mourn:
        spade(f)
        hands(f)
    f.at = (0, 3)
    head(f, face)
    f.at = (0, 1 + F.ride(face))
    cap(f)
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
