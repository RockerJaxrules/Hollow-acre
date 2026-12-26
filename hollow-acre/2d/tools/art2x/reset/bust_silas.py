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
from bust_men import Fig, tube, spline, oval  # noqa: E402

PID, NAME = 'silas', 'Silas Crane'
SAYS = '\u201cMorning! Don\u2019t mind this one. It\u2019s for later.\u201d'
RAMPS = {
    'skin': ['#5c3732', '#94614f', '#b98669', '#d5a988', '#e9c8a6', '#f8e2c4'],
    'stub': ['#4b3331', '#75574d', '#957363', '#b08d78', '#c8a78e', '#dcc2a8'],
    'hair': ['#241a1d', '#3b2e30', '#544843', '#70685f', '#948d84', '#bdb8ae'],
    'cap': ['#1b1a20', '#2a292f', '#3c3b41', '#525156', '#6f6e70', '#96979a'],
    'coat': ['#1d1c29', '#293046', '#3d485e', '#566578', '#768a98', '#a3b7be'],
    'scarf': ['#54290f', '#84501a', '#b17626', '#d99b36', '#f3c15c', '#ffe39a'],
    'belt': ['#2f170f', '#573020', '#7e4d2e', '#a56c42', '#c99364'],
    'wood': ['#38231a', '#5f412b', '#8a6541', '#b18b5b', '#d8ba86'],
    'horn': ['#1f1512', '#46322a', '#7a5f4c', '#b29a80', '#e0d0b8'],
}
MID = {'skin': 3.6, 'stub': 3.5, 'hair': 2.5, 'cap': 2.5, 'coat': 2.7, 'scarf': 2.9, 'belt': 2.3, 'wood': 2.5, 'horn': 2.2}
GAIN = {'skin': 3.2, 'stub': 3.2, 'hair': 4.4, 'cap': 4.4, 'coat': 4.4, 'scarf': 4.8, 'belt': 3.0, 'wood': 4.0, 'horn': 4.0}
DITH = {'scarf': 0.3, 'stub': 0.5}
INNER = {'skin': '#4a2925', 'stub': '#4a2925'}
BLACK = {'coat': ['#100f15', '#1a1920', '#27262e', '#373640', '#4d4d59', '#6e6f7e'], 'cap': ['#100f15', '#1b1a22', '#292831', '#3a3944', '#51515e', '#737484'],
         'scarf': ['#1f1e25', '#33323a', '#4a4951', '#64636a', '#828187', '#a4a3a8'], 'belt': ['#100e12', '#1d1a1f', '#2b282d', '#3e3a40', '#575259']}
PAL = {'b': '#33201d', 'k': '#141812', 'i': '#36402a', 'j': '#6d8048', 'J': '#a9bd7c', 'w': '#d6d3c6', 'W': '#ffffff', 'q': '#a5a196',
       '0': '#5c3732', '1': '#94614f', '2': '#b98669', '3': '#d5a988', '4': '#e9c8a6', '5': '#f8e2c4',
       'm': '#5a2a26', 'l': '#a8695a', 'L': '#c58d79', 'h': '#3b2e30', 'H': '#544843', 'g': '#70685f', 'v': '#a97a68', 'V': '#8a5a50'}

TORSO = [(48, 94), (38, 99), (27, 104), (17.6, 111), (15, 122), (20, 138), (26, 152), (28.6, 170), (28, 188), (26, 206), (26, 206),
         (97, 206), (97, 206), (95, 188), (94.6, 170), (97, 152), (102, 138), (107, 122), (106, 110), (97, 104), (87, 99), (77, 94)]
FACE = [(47, 40), (46, 52), (46.4, 61), (48.6, 71), (52, 80), (57.4, 87.6), (64, 91.4), (71, 90), (76.4, 83.4), (79, 74), (79.8, 66),
        (81.4, 60), (80.4, 52), (81.4, 42), (62, 36)]
EAR = [(46, 54), (42.4, 51.6), (39.2, 53.4), (38.6, 58), (40.2, 64), (43, 68.4), (47, 67)]
CAP = [(38, 39), (35.6, 32), (37.6, 24.6), (44.6, 18.6), (55, 15.8), (67, 16), (79, 19), (88, 25.6), (91.6, 32.6), (88.6, 39), (79, 41.4), (62, 42), (47, 41.6)]
PEAK = [(50, 38.8), (62, 40.8), (75, 40), (86, 36), (92.4, 33.4), (93, 37.6), (88, 43), (79, 47), (68, 48.4), (57.6, 47), (51.4, 43.6)]


def coat(f, mourn):
    f.form('torso', spline(TORSO), 'coat', k=0.55)
    f.plane('torso', [(90, 104), (108, 106), (102, 140), (96, 206), (80, 206), (88, 170), (88, 140)], -0.9, 3)
    f.glow('torso', (42, 128), 14, 18, 0.7, rot=20)
    f.fold('torso', [(22, 132), (30, 137), (42, 137), (52, 132)], w=7, d=1.7, lip=0.9, ends=(0.05, 0.7))
    f.fold('torso', [(25, 143), (33, 149), (44, 150)], w=6, d=1.5, lip=0.8, ends=(0.05, 0.7))
    f.fold('torso', [(101, 132), (93, 138), (82, 138)], w=6, d=1.6, lip=0.7, side=-1, ends=(0.05, 0.7))
    f.fold('torso', [(30, 186), (36, 176), (45, 170)], w=6, d=1.4, lip=0.7, side=1, ends=(0.05, 0.6))
    f.fold('torso', [(93, 186), (86, 177), (76, 173)], w=6, d=1.4, lip=0.6, side=-1, ends=(0.05, 0.6))
    # the front laps over; horn buttons
    f.fold('torso', [(69.6, 108), (70.4, 140), (70, 170), (69.6, 206)], w=3.4, d=1.6, lip=0.9, lw=3, side=-1, ends=(0.01, 0.01))
    f.ink([(70.2, 108), (71, 140), (70.6, 170), (70.2, 199)], f.ramps['coat'][0], on='torso')
    for y in (128, 172):
        f.form('btn%d' % y, oval((65.4, y), 2.5, 2.5), 'horn', k=0.9, cast=((1, 1, 1.2),), cast_on='torso')
    # pocket flaps
    f.form('flapN', spline([(31, 172), (31, 172), (47, 174.4), (47, 174.4), (46.4, 182), (46.4, 182), (31.4, 180), (31.4, 180)]), 'coat', k=0.3, body=[spline(TORSO)], cast=((0, 1, 1.3), (1, 2, 0.8)), cast_on='torso')
    f.form('flapF', spline([(77, 174.4), (77, 174.4), (91.6, 172), (91.6, 172), (91.6, 179.6), (91.6, 179.6), (77.4, 182), (77.4, 182)]), 'coat', k=0.3, body=[spline(TORSO)], lower=0.9, cast=((0, 1, 1.2),), cast_on='torso')
    f.form('belt', tube([(26, 189.6), (44, 193), (62, 194), (80, 193), (97.6, 189.6)], (3.6, 3.7, 3.7, 3.7, 3.6), cap=False), 'belt', k=0.6, clip='torso', cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='torso')
    # the collar turned up behind the scarf
    f.form('colN', spline([(41, 90), (33, 95), (30.4, 101), (36, 112), (46, 122), (46, 122), (54, 116), (48, 104)]), 'coat', k=0.6, cast=((1, 1, 1.3), (2, 2, 0.8)), cast_on='torso')
    f.form('colF', spline([(84, 90), (92, 95), (94.4, 101), (90, 111), (82, 120), (82, 120), (75, 115), (79, 104)]), 'coat', k=0.6, lower=0.8, cast=((0, 1, 1.2),), cast_on='torso')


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
        M.arm_down(f, 'armN', (25, 118), -1, 'coat', (10.6, 10, 7.4))
        M.arm_down(f, 'armF', (99.6, 117), 1, 'coat', (9.8, 9.6, 7.2), lower=0.6)
    else:
        f.form('armN.up', tube([(25, 118), (18.6, 132), (13.6, 146), (13.4, 158)], (10.6, 10.8, 10.4, 10.2)), 'coat', group='armN', cast=((2, 1, 1.0),), cast_on='torso')
        f.form('armN.low', tube([(13.6, 158.4), (21, 159.6), (29, 157.4), (36, 154)], (10.2, 10, 8.8, 7.4)), 'coat', group='armN', cast=((1, 3, 1.5), (1, 6, 0.8)), cast_on=['torso', 'flapN'])
        f.fold('armN', [(27, 126), (21, 133), (13, 136)], w=6, d=1.6, lip=0.9, side=-1, ends=(0.1, 0.7))
        f.fold('armN', [(24.6, 147), (17, 150), (8, 147)], w=6, d=1.9, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.fold('armN', [(25, 149), (17, 156), (7, 158)], w=5.6, d=1.7, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.fold('armN', [(26, 150), (25, 158), (20, 166)], w=5.6, d=1.6, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.form('armF.up', tube([(99.6, 117), (105.4, 131), (110, 145), (110.4, 157)], (9.8, 10, 9.8, 9.6)), 'coat', group='armF', lower=0.5)
        f.form('armF.low', tube([(110, 157.6), (101, 160), (90, 158.4), (80, 154.4)], (9.6, 9.6, 8.6, 7.2)), 'coat', group='armF', lower=0.3, cast=((0, 3, 1.5), (0, 6, 0.8)), cast_on=['torso', 'flapF'])
        f.fold('armF', [(94, 126), (101, 133), (111, 136)], w=6, d=1.5, lip=0.8, ends=(0.1, 0.7))
        f.fold('armF', [(98.6, 148), (106, 151), (116, 148)], w=6, d=1.8, lip=0.8, ends=(0.05, 0.6))
        f.fold('armF', [(98, 150), (105, 157), (115, 159)], w=5.6, d=1.6, lip=0.8, ends=(0.05, 0.6))
        f.fold('armF', [(97, 151), (98, 159), (102, 166)], w=5.6, d=1.5, lip=0.8, side=1, ends=(0.05, 0.6))
    f.plane('armF', [(90, 106), (98, 120), (100, 150), (92, 150), (88, 130)], -0.8, 2)
    f.melt([(14, 98), (46, 98), (40, 124), (14, 124)])
    f.melt([(84, 98), (112, 98), (112, 121), (90, 121)])


def spade(f):
    """his spade under both hands: the bar of the grip, the shaft going down in front of him"""
    f.form('shaft', tube([(55, 157), (54, 180), (53, 210)], (3.3, 3.2, 3.2), cap=False), 'wood', k=1.0, cast=((2, 1, 1.4), (3, 2, 0.8)), cast_on=['torso', 'belt', 'btn172'])
    f.ink([(54.4, 166), (54, 176), (53.6, 186)], f.ramps['wood'][3], on='shaft')
    f.ink([(56, 172), (55.4, 190)], f.ramps['wood'][1], on='shaft')
    f.form('bar', tube([(39, 156.4), (70, 157.6)], (3.5, 3.4)), 'wood', k=1.0, cast=((1, 2, 1.4),), cast_on=['torso', 'shaft'])


def hands(f):
    sk0 = '#6b4038'
    c = dict(cast=((1, 1, 1.2), (1, 2, 0.7)), cast_on=['torso', 'bar', 'shaft'])
    # the near hand comes over the bar from above: its back on top, four fingers down over the front
    f.form('cuffN', tube([(32, 156), (38.4, 152.6)], (7.8, 7.2), cap=False), 'coat', cast=((1, 1, 1.0),), cast_on='torso')
    f.form('nh', spline([(37, 147.6), (42, 145), (50, 146), (58.6, 149), (61.4, 154), (59, 158.4), (50, 158.6), (42, 158.4), (37.6, 158)]), 'skin', k=0.7, group='nh', lower=0.3, **c)
    for i, (p, w) in enumerate((([(42.8, 153), (41.4, 158), (42.4, 162)], (2.5, 2.5, 1.9)), ([(47.6, 154), (46.6, 160), (47.4, 165)], (2.7, 2.8, 2.1)),
                                ([(52.8, 154), (52.2, 161), (53, 166)], (2.8, 2.9, 2.2)), ([(58, 154), (58, 160), (58.4, 164.6)], (2.8, 2.8, 2.2)))):
        f.form('nh.f%d' % i, tube(p, w), 'skin', k=0.9, group='nf%d' % i, inner=sk0, lower=0.3, **c)
    f.form('cuffF', tube([(84, 156), (77, 151.4)], (7.6, 7), cap=False), 'coat', lower=0.3, cast=((-1, 1, 1.0),), cast_on=['torso', 'bar', 'nh'])
    # the far hand lies over it, tired: four fingers of their own lengths droop over the near one's knuckles
    o = dict(cast=((0, 1, 1.6), (0, 2, 1.0), (-1, 3, 0.6)), cast_on=['torso', 'bar', 'shaft', 'nh'])
    f.form('fh', spline([(78.6, 145.4), (72, 141.4), (65, 140), (60, 142.4), (60, 149), (64.6, 154.6), (72, 157), (78.4, 156.6)]), 'skin', k=0.6, group='fh', **o)
    for i, (p, w) in enumerate((([(69, 153.4), (63.4, 154.2), (59.8, 157), (59.6, 160)], (2.4, 2.4, 2.2, 1.7)), ([(65.6, 150.6), (58, 150.4), (53, 153.4), (52, 157.4)], (2.7, 2.7, 2.5, 1.9)),
                                ([(64, 146.6), (55, 145.6), (49, 148.6), (47.2, 153)], (2.8, 2.8, 2.6, 2.0)), ([(64.6, 142.8), (57, 141.2), (51.4, 143), (49, 146.6)], (2.7, 2.7, 2.5, 1.9)))):
        f.form('fh.f%d' % i, tube(p, w), 'skin', k=0.85, group='ff%d' % i, inner=sk0, cast=((0, 1, 1.2),), cast_on=['torso', 'bar', 'shaft', 'nh', 'fh'])
    f.melt([(62.4, 139), (80, 139), (80, 158), (66, 158), (63, 150)])
    f.px('141 60 55\n145 59 55\n150 61 4\n143 68 55\n144 67 55', PAL, on='fh')


HAIR = [('hB1', [(43, 40), (38, 49), (36.6, 58), (39, 67), (36.6, 74)], (3, 4.4, 4.8, 3.8, 0), (0.3, 0.12, 1.1)),
        ('hB2', [(45, 40), (42, 52), (42, 64), (45.4, 73), (43.6, 81)], (3, 4, 4.4, 3.4, 0), (0.62, 0.1, 0.9)),
        ('hF1', [(82, 40), (85.6, 50), (85.6, 60), (82.6, 69)], (2.4, 3.4, 3, 0), (0.3, 0.12, 0.5))]
TEMPLE = [('hT1', [(44, 40), (41.4, 47), (40.6, 54), (43, 60)], (2.6, 3.6, 3, 0), (0.4, 0.16, 1.4)),
          ('hT2', [(48, 42), (47.4, 50), (46.4, 57), (48.6, 64)], (2.6, 3, 2.4, 0), (0.35, 0.16, 1.2)),
          ('hT3', [(81.4, 44), (81.6, 50), (80, 57)], (1.6, 2, 0), None)]


def head(f):
    for n, p, w, li in HAIR:
        f.lock(n, p, w, 'hair', light=li, cast=((1, 1, 1.0),), cast_on=['sUp', 'sLow', 'hB1'])
    f.form('ear', spline(EAR), 'skin', k=0.8, lower=0.3)
    f.fold('ear', [(44.4, 55), (41.4, 56), (41.6, 61), (44, 64)], w=2, d=1.7, lip=0.3, ends=(0.1, 0.1))
    f.form('face', spline(FACE), 'skin', k=0.42, gain=2.6, cast=((1, 2, 1.8), (1, 4, 1.0)), cast_on=['sUp', 'sLow', 'ear'])
    # stubble along the jaw and round his mouth; the planes: cheekbone, the hollow under it, the turned side
    f.dye('face', [(47, 66), (52, 74), (58, 77), (62, 74), (68, 73.4), (74, 75), (79, 70), (76, 84), (66, 93), (54, 86), (48, 76)], 'stub')
    f.plane('face', [(77, 44), (84, 44), (84, 74), (72, 92), (68, 92), (75, 80), (78.4, 66)], -1.0, 0.7)
    f.plane('face', [(48, 66), (54, 69), (59, 75), (57.6, 82), (52, 78)], -0.9, 0.9)
    f.plane('face', [(76.4, 67), (79, 66), (77, 76), (74, 80), (74.4, 72)], -0.6, 0.6)
    f.glow('face', (52.6, 65), 5.6, 2.8, 1.0, rot=12)
    f.glow('face', (65, 87), 4.4, 3, 0.8)
    f.plane('face', [(49, 51), (62, 51), (64, 57), (49, 57)], -0.8, 0.8)
    f.plane('face', [(68, 51), (80, 51), (80, 57), (69, 57)], -0.8, 0.8)


def nose(f):
    sk = RAMPS['skin']
    f.form('nose', spline([(64.6, 51), (68.2, 51), (69.4, 57), (70.6, 62), (72.8, 67), (73.2, 70.2), (71, 72.8), (67.4, 73.6), (64.2, 72.6), (63.2, 70), (64.4, 66), (65, 59)]), 'skin', group='face', k=0.7, cast=((1, 1, 1.0),), cast_on='face')
    f.val[f.where('nose')] += 0.4
    f.plane('nose', [(68.6, 50), (71, 50), (75, 68), (73, 75), (63, 75), (68, 71.8), (71, 69), (69.4, 61)], -1.5, 0.5)
    f.ink([(69.8, 54), (70.6, 59), (71.4, 63.6), (73.2, 68), (72.8, 71.2), (70.6, 73), (67, 73.8), (64.4, 72.8)], [sk[2], sk[1], sk[1], sk[1], sk[0], sk[0], sk[0]], on=['nose', 'face'])
    f.ink([(63.6, 68.4), (62.4, 70.4), (63.6, 73)], [sk[2], sk[1]], on=['nose', 'face'])
    f.px('62 66 5\n63 66 55\n68 68 55\n69 68 55', PAL, on='nose')


def features(f, face):
    f.px("""
    56 50 111111111           | his near eye: green, tired, the lid low over it
    57 49 bbbbbbbbbbb
    58 48 bqqiiiiqwwbb
    59 48 bwwiWkkiwwb
    60 49 wwwjkkjww2
    61 50 2wjJJJjw2
    62 51 12JJ2221
    63 52 111111
    56 70 1111111             | his far eye
    57 69 bbbbbbbbb
    58 69 bqiiiqwbb
    59 69 bwiWkkiwb
    60 70 wjkkjww2
    61 70 2jJJj21
    62 71 1222
    63 71 1111
    65 50 --1111              | the bags of a man who gets up before the sun
    64 49 -2----22
    65 72 1111
    58 46 1
    60 46 1
    """, PAL, on='face')


def mouth(f, face):
    f.ink([(59.4, 78.6), (61, 80), (65, 80.4), (69, 80), (72, 80), (74.6, 79)], [PAL['V'], PAL['m'], PAL['m'], PAL['m'], PAL['V']], on='face')
    f.px('81 63 LLLLLLL\n83 64 vvvvvv\n77 58 V\n79 65 vvv', PAL, on='face')
    f.ink([(61, 73), (58.6, 75.4), (57.6, 78)], [PAL['2'], PAL['v'], PAL['V']], on='face')
    f.ink([(74.6, 74), (76, 76.4), (76, 78)], [PAL['v'], PAL['V']], on='face')


def brows(f, face):
    f.lock('browN', [(62.6, 51.4), (56, 51.4), (48, 54.6)], (1.5, 1.7, 0.4), 'hair', light=None, group='face', lower=0.6)
    f.lock('browF', [(68.6, 51.2), (74, 51), (80, 53.4)], (1.4, 1.6, 0.4), 'hair', light=None, group='face', lower=0.8)


def cap(f):
    c = f.ramps['cap']
    f.form('peak', spline(PEAK), 'cap', k=0.7, cast=((0, 1, 1.6), (0, 2, 1.4), (1, 4, 0.9)), cast_on=['face', 'hT1', 'hT2', 'hT3', 'ear', 'nose', 'hF1', 'browN', 'browF'], lower=0.3)
    f.ink([(52, 43.6), (60, 46.2), (69, 47.2), (80, 45.6), (90, 41)], [c[1], c[3], c[3], c[2]], on='peak')
    f.form('cap', spline(CAP), 'cap', k=0.6, cast=((0, 1, 1.5), (0, 2, 0.8)), cast_on=['peak', 'hT1', 'hT2', 'ear', 'hB1', 'hB2', 'hF1'])
    # the panels meet at a button; the cloth sags forward over the peak
    f.fold('cap', [(61, 13), (54, 22), (51, 40)], w=5, d=1.4, lip=0.9, side=-1, ends=(0.15, 0.1))
    f.fold('cap', [(64, 13), (74, 22), (78, 40)], w=5, d=1.4, lip=0.9, side=1, ends=(0.15, 0.1))
    f.fold('cap', [(34, 33), (44, 35.4), (58, 33)], w=5, d=1.4, lip=0.8, side=1, ends=(0.1, 0.6))
    f.fold('cap', [(93, 32), (84, 33.6), (72, 31)], w=5, d=1.4, lip=0.8, side=-1, ends=(0.1, 0.6))
    f.glow('cap', (52, 20), 13, 6, 0.8, rot=-12)
    f.form('knob', oval((62, 17.2), 3.4, 1.9), 'cap', k=1.0, group='cap', cast=((0, 1, 1.0),), cast_on='cap')


def build(face='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN, {'stub': 0.5} if mourn else DITH)
    f.at = (0, -4)
    coat(f, mourn)
    arms(f, mourn)
    scarf(f)
    if not mourn:
        spade(f)
        hands(f)
    f.at = (0, 3)
    head(f)
    features(f, face)
    nose(f)
    mouth(f, face)
    brows(f, face)
    for n, p, w, li in TEMPLE:
        f.lock(n, p, w, 'hair', light=li, cast=((1, 1, 1.2),), cast_on=['face', 'ear', 'hT1'])
    cap(f)
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         34      33 to 36.5
near eye, width x height             11 x 5  8 to 12 x 4 to 6
far eye, width                       8       5.5 to 8.5
iris width                           5       5 to 6
chin to the top of his cap           79      62 to 75 to the crown
mouth width                          14      12 to 14
shoulders, deltoid to deltoid        94      96 to 100 (he is lean)
shoulders with sleeves               117     105 to 121 (elbows out on the spade)
upper arm, sleeve                    21      22 to 25"""

if __name__ == '__main__':
    cmd, a = (sys.argv[1] if len(sys.argv) > 1 else 'measures'), sys.argv[2:]
    if cmd == 'measures':
        print(MEASURES)
    elif cmd == 'sketch':
        M.row([build().sketch(2)] + [M.up(M.ref(p), 2) for p in a[1:]], 12).save(a[0])
    elif cmd == 'look':
        im = build(*a[6:]).render()
        k, x0, y0, x1, y1 = [int(v) for v in a[1:6]] if len(a) > 5 else (4, 0, 0, 128, 200)
        M.row([M.up(im[y0:y1, x0:x1], k), M.up(im, 1)]).save(a[0])
    elif cmd == 'judge':
        M.judge(a[0], build().render(), PID, NAME, SAYS, M.BRIEF % (
            'A lean, tired man of about fifty-five, dry and gentle: the sexton. He digs the graves, and he digs them before anybody has died.', NAME), (28, 8, 104, 122))
    elif cmd == 'install':
        M.install(PID, build)
