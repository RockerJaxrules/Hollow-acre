#!/usr/bin/env python3
"""bust_hollis.py: Hollis Pruitt's talk-box bust. The mechanic on Route 9: broad, gruff, kind. "It's the car."

The same man as his walking figure (spr/v3/people/hollis.png): an oxblood cap with a peak, a full dark brown beard going
grey at the ears, blue-green eyes, a red kerchief, a grey checked work shirt, brown canvas dungarees. One hand in his
pocket, elbow out; the other holds his big spanner up against his shoulder. In mourning: black, no spanner, arms down.

  python3 bust_hollis.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline, oval  # noqa: E402

PID, NAME = 'hollis', 'Hollis Pruitt'
SAYS = '\u201cBring your car round. I\u2019ll look at her for nothing. It\u2019ll be the car.\u201d'
RAMPS = {
    'skin': ['#5f332d', '#96574a', '#c08268', '#dfa684', '#f2c79d', '#ffe2b8'],
    'flush': ['#5f2b28', '#96493f', '#c0705a', '#dd9374', '#efb48e', '#fdd3ab'],
    'hair': ['#1c1113', '#33201d', '#4e3126', '#6d4631', '#926646', '#bb8f66'],
    'grey': ['#2a2325', '#463b39', '#665955', '#8b7f79', '#b0a69e', '#d2cac0'],
    'cap': ['#2b1014', '#4c1f22', '#6f302e', '#914539', '#b1624b', '#d28d6c'],
    'shirt': ['#2b2933', '#484853', '#6a6e78', '#8c939b', '#b1b7b9', '#d5d8d5'],
    'canvas': ['#2b1b1a', '#483229', '#69503d', '#8b6e53', '#ab8f6f', '#ccb491'],
    'scarf': ['#451320', '#6f212c', '#9c3937', '#c25947', '#de8262', '#f5b48c'],
    'steel': ['#1f222c', '#424a58', '#717b88', '#a4adb5', '#d5dada', '#fcfdfb'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
}
MID = {'skin': 3.6, 'flush': 3.6, 'hair': 2.5, 'grey': 1.8, 'cap': 2.7, 'shirt': 3.0, 'canvas': 2.7, 'scarf': 2.7, 'steel': 2.8, 'brass': 2.6}
GAIN = {'skin': 3.2, 'flush': 3.2, 'hair': 4.6, 'grey': 4.6, 'cap': 4.6, 'shirt': 4.2, 'canvas': 4.2, 'scarf': 4.8, 'steel': 5.0, 'brass': 4.0}
INNER = {'skin': '#4b2723'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'cap': _B, 'shirt': ['#15141b', '#23222b', '#33333d', '#474752', '#5f606d', '#7f808f'], 'canvas': _B, 'scarf': _B}
SK0 = '#6e3d33'
PAL = {'b': '#2b1816', 'k': '#101a20', 'i': '#1f4a5c', 'j': '#4d92a4', 'J': '#93cbd0', 'w': '#dcd9ce', 'W': '#ffffff', 'q': '#a9a79f',
       '0': '#5f332d', '1': '#96574a', '2': '#c08268', '3': '#dfa684', '4': '#f2c79d', '5': '#ffe2b8', 'm': '#4c1f1e', 'l': '#a4594d', 'L': '#c67c68', 't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = [(46, 86), (36, 93), (26, 98), (16, 105), (13, 116), (17, 130), (21, 146), (23, 164), (22, 184), (22, 206), (22, 206),
         (102, 206), (102, 206), (102, 184), (102, 164), (104, 146), (107, 130), (110, 116), (108, 104.6), (98, 97), (87, 92), (78, 86)]
BIB = [(40, 119), (40, 119), (62, 121), (84, 117), (84, 117), (87, 136), (92, 150), (103, 158), (103, 158), (103, 208), (103, 208), (20, 208), (20, 208), (21, 160), (21, 160), (33, 151), (38, 137)]
CAP = both([(64, 5), (54, 6.2), (45.6, 11.6), (40.4, 20.4), (39, 30), (41, 35), (52, 37.4), (64, 38)])
PEAK = both([(64, 33), (53, 34), (44.6, 37.4), (40, 43), (39.4, 48), (43, 49.6), (52, 46.4), (64, 45.4)])
H = dict(face=[(64, 30), (52, 31), (45.6, 36), (45, 48), (45.4, 60), (47, 72), (52, 81), (59, 87), (64, 87.6)],
         skull=[(64, 24.4), (56, 25.2), (49, 28.8), (44.4, 35.4), (43, 44.4), (44.4, 54.4), (51, 61.4), (64, 63.4)],
         ear=[(46.6, 47), (43, 45), (39.6, 47), (38.8, 51.6), (40.2, 57.6), (43, 61), (46.6, 60)],
         ey=52, ex=48, chin=87, lid='open', my=76, mw=6.6, smile=0.4,
         nose=dict(top=46, base=67, bridge=2.7, wing=5.8, ball=4.2, tip=1.0, red=True),
         brow=dict(pts=[(60.4, 45.6), (54.4, 43), (46.4, 46)], w=(1.8, 2.3, 0.4), mat='hair', light=(0.4, 0.3, 0.6), far=(0.4, 0.3, 0.3), lower=0.4),
         stache=dict(pts=[(65.6, 69), (57.6, 70.6), (49, 77)], w=(2.0, 3.8, 0.4), mat='hair', light=(0.45, 0.2, 1.1), far=(0.35, 0.2, 0.6)),
         flush=[(46, 59), (52, 58), (57.4, 61), (56, 67), (46, 66)],
         marks=[([(47.4, 52.4), (45.8, 51.4)], (1,), None), ([(47.4, 55), (45.8, 56)], (1,), None)],
         torso=TORSO, neck=[(62, 76), (52.6, 76), (52, 92), (56, 99), (62, 101)], at_body=(2, 0),
         arms=[[([(22.4, 112), (17.6, 126), (13.8, 140), (13.4, 152)], (11.2, 11.4, 11, 10.6)), ([(13.4, 152), (17.6, 162), (24, 171), (30, 178)], (10.6, 10.2, 8.8, 7.4))],
               [([(102.6, 111), (107.6, 126), (111.6, 142), (112.4, 157)], (10.6, 10.8, 10.8, 10.4)), ([(112.4, 158), (111, 157.6), (106, 154), (100, 148.4)], (10.4, 10.2, 9.2, 7.6))]],
         hands=[[(29, 174), (36, 171), (45, 176), (48, 186), (41, 194), (33, 191)], [(98, 148), (99, 139), (92, 132), (85, 134), (83, 143), (87, 151), (94, 152)]])
BEARD = [('bL1', [(45.4, 51), (42.6, 62), (44, 75), (51, 87)], (2.4, 4.4, 4.8, 0), (0.45, 0.16, 1.1)),
         ('bR1', [(82.6, 51), (85.4, 62), (84, 75), (77.4, 86)], (2.4, 4.4, 4.8, 0), (0.3, 0.12, 0.5)),
         ('bL2', [(47.4, 66), (47.4, 79), (55.4, 92.6)], (3.6, 5.6, 0), (0.45, 0.16, 1.1)),
         ('bR2', [(80.6, 66), (80.6, 79), (73, 91.6)], (3.6, 5.4, 0), (0.35, 0.14, 0.5)),
         ('bL3', [(53.6, 75), (54.6, 86), (61.4, 97)], (4.6, 5.8, 0), (0.45, 0.16, 1.1)),
         ('bR3', [(74.4, 75), (73.6, 86), (67.4, 96)], (4.6, 5.6, 0), (0.4, 0.14, 0.7)),
         ('bC', [(64, 79), (63, 89), (65.4, 100)], (5.4, 5.6, 0), (0.45, 0.17, 1.1))]
A, C = (0.24, -0.97), (92.6, 139.0)                          # his spanner: the way it points, the middle of his grip
B = (0.97, 0.24)


def on_axis(o, q):
    return C[0] + A[0] * o + B[0] * q, C[1] + A[1] * o + B[1] * q


def body(f, mourn):
    cv = f.ramps['canvas']
    f.form('torso', spline(TORSO), 'shirt', k=0.58)
    f.weft('torso', [(63, 84), (62, 120), (62, 200)], 9, 1.7, 0.8)
    f.fold('torso', [(24, 126), (31, 132), (42, 133)], w=6, d=1.4, lip=0.7, ends=(0.05, 0.7))
    f.fold('torso', [(102, 124), (95, 131), (86, 132)], w=6, d=1.4, lip=0.6, side=-1, ends=(0.05, 0.7))
    f.form('bib', spline(BIB), 'canvas', k=0.6, body=[spline(TORSO)], clip='torso', cast=((0, -1, 0.8),), cast_on='torso')
    f.plane('bib', [(90, 140), (104, 150), (104, 208), (90, 208), (95, 170)], -0.8, 3)
    f.glow('bib', (44, 160), 16, 22, 0.6)
    f.fold('bib', [(24, 164), (36, 170), (52, 170), (64, 164)], w=7, d=1.5, lip=0.8, ends=(0.05, 0.5))
    f.fold('bib', [(101, 168), (90, 173), (78, 172)], w=6, d=1.1, lip=0.8, side=-1, ends=(0.05, 0.6))
    f.fold('bib', [(99, 184), (88, 187), (74, 183)], w=6, d=0.9, lip=0.7, side=-1, ends=(0.05, 0.6))
    # the hem of the bib, its pocket, their stitching
    f.ink([(41.4, 122.4), (62, 124.4), (83.4, 120.4)], cv[1], on='bib')
    f.form('pock', spline([(50, 131), (50, 131), (63, 132), (75.6, 130), (75.6, 130), (77, 150), (77, 150), (64, 153), (51, 151.6), (51, 151.6)]), 'canvas', k=0.6, body=[spline(TORSO)], cast=((1, 1, 1.0),), cast_on='bib')
    f.ink([(51.6, 134.4), (63, 135.4), (75, 133.4)], cv[1], on='pock')
    for n in range(8):                                       # stitches: short, light, with gaps
        t = n / 8
        f.ink([(52 + 23 * t, 137 + 1.2 * (1 - (2 * t - 1) ** 2) - 1.4 * t), (53.4 + 23 * t, 137 + 1.2 * (1 - (2 * t - 1) ** 2) - 1.4 * t)], cv[4], on='pock', straight=True)
    for sx, tx, low, n in ((44.4, 38.6, 0, 'N'), (80, 85.6, 0.7, 'F')):
        f.form('str' + n, tube([(tx + (tx - sx) * 0.24, 88), ((sx + tx) / 2 + (tx - sx) * 0.12, 106), (sx, 124)], (3.6, 3.7, 3.7), cap=False), 'canvas', k=0.5, lower=low, cast=((1, 1, 1.0),), cast_on='torso')
        f.form('buck' + n, spline([(sx - 4.2, 117.6), (sx - 4.2, 117.6), (sx + 4.2, 117.4), (sx + 4.2, 117.4), (sx + 4, 123.6), (sx + 4, 123.6), (sx - 4, 123.8), (sx - 4, 123.8)]), 'brass', k=0.5, lower=low, cast=((1, 1, 1.0),), cast_on=['bib', 'torso', 'str' + n])
        f.form('hole' + n, spline([(sx - 2, 119.4), (sx - 2, 119.4), (sx + 2, 119.2), (sx + 2, 119.2), (sx + 2, 121.8), (sx + 2, 121.8), (sx - 2, 122), (sx - 2, 122)]), 'canvas', k=0.2, lower=1.4, group='buck' + n)


def arm_near(f, mourn):
    if mourn:
        M.arm_down(f, 'armN', (22.4, 112), -1, 'shirt', (11.2, 10.8, 8))
    else:
        f.form('armN.up', tube([(22.4, 112), (17.6, 126), (13.8, 140), (13.4, 152)], (11.2, 11.4, 11, 10.6)), 'shirt', group='armN', cast=((2, 1, 1.0),), cast_on=['torso', 'bib'])
        f.form('armN.low', tube([(13.4, 152), (17.6, 162), (24, 171), (29.6, 177)], (10.6, 10.2, 8.8, 7.6)), 'shirt', group='armN', cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=['torso', 'bib'])
        f.weft('armN.up', [(23, 100), (18, 126), (13.6, 152)], 9, 1.7, 0.8)
        f.weft('armN.low', [(12, 146), (18, 162), (29.6, 177)], 9, 1.7, 0.8)
        f.fold('armN', [(24, 120), (19, 128), (9, 131)], w=6, d=1.4, lip=0.8, side=-1, ends=(0.1, 0.7))
        f.fold('armN', [(24.4, 148), (17, 149), (6, 143)], w=6, d=1.9, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.fold('armN', [(24.4, 149), (15, 154), (4, 154)], w=6, d=1.7, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.fold('armN', [(24.6, 151), (18, 159), (9, 165)], w=6, d=1.5, lip=0.8, side=-1, ends=(0.05, 0.6))
        # his hand goes into the slanted pocket: its back and the thumb are seen, the fingers are in it
        f.form('hand', spline([(27, 171), (34, 169.4), (41, 173), (46.6, 180), (48, 188), (42, 196), (33, 193), (27.6, 184)]), 'skin', k=0.75, group='hand', cast=((2, 1, 1.4),), cast_on='bib')
        f.form('hand.th', tube([(38.6, 172), (45, 174.6), (49.6, 180.4), (50.4, 186)], (3, 3, 2.8, 2.2)), 'skin', k=0.9, group='th', inner=SK0, cast=((1, 1, 1.4), (0, 2, 0.8)), cast_on=['bib', 'hand'])
        f.ink([(37, 180), (40.6, 187)], [f.ramps['skin'][3], f.ramps['skin'][2], f.ramps['skin'][2]], on='hand')
        f.ink([(33.6, 183), (36.6, 189)], [f.ramps['skin'][3], f.ramps['skin'][2]], on='hand')
        f.form('cuffN', tube([(25.4, 173.6), (31.4, 180)], (8.4, 8), cap=False), 'shirt', cast=((1, 1, 1.2),), cast_on=['hand', 'bib'])
        f.form('slant', spline([(26, 194), (26, 194), (38, 190), (52, 182.4), (52, 182.4), (54, 186), (54, 186), (54, 208), (54, 208), (21, 208), (21, 208), (21, 195), (21, 195)]), 'canvas', k=0.6, body=[spline(TORSO)], clip=['bib', 'hand', 'hand.th', 'armN'], group='bib', cast=((0, -1, 1.6), (0, -2, 0.7)), cast_on=['hand', 'hand.th'])
        f.ink([(26, 197), (38.6, 193), (52, 185.6)], f.ramps['canvas'][1], on='slant')
        f.fold('slant', [(30, 200), (40, 200), (52, 194)], w=5, d=1.0, lip=1.0, ends=(0.2, 0.3))
    f.melt([(12, 94), (46, 94), (40, 118), (12, 118)])


def arm_far(f, mourn):
    if mourn:
        M.arm_down(f, 'armF', (102.6, 111), 1, 'shirt', (10.6, 10.4, 7.8), lower=0.6)
    else:
        f.form('armF.up', tube([(102.6, 111), (107.6, 126), (111.6, 142), (112.4, 158)], (10.6, 10.8, 10.8, 10.6)), 'shirt', group='armF', lower=0.5, cast=((-1, 1, 1.0),), cast_on=['torso', 'bib'])
        f.weft('armF.up', [(101, 99), (108, 126), (112.4, 160)], 9, 1.7, 0.8)
        f.fold('armF', [(97, 121), (103, 128), (115, 131)], w=6, d=1.4, lip=0.7, ends=(0.1, 0.7))
    f.melt([(86, 94), (114, 94), (114, 117), (92, 117)])


def spanner(f):
    """the big spanner, its jaw up past his shoulder; his far fist round the shaft; the forearm comes forward to it"""
    f.form('low', tube([(112.4, 158), (111, 157.6), (106, 154), (101.4, 149.6)], (10.4, 10.2, 9.2, 7.8)), 'shirt', group='armF', lower=0.2, cast=((-2, 1, 1.4), (-2, 4, 0.8)), cast_on=['torso', 'bib', 'pock'])
    f.fold('low', [(103, 151), (110, 156), (121, 156)], w=6, d=1.7, lip=0.8, side=1, ends=(0.05, 0.4))
    f.weft('low', [(118, 160), (110, 156.6), (100, 148)], 9, 1.7, 0.7)
    ax = [(-26, 0), (-10, 0), (10, 0), (28, 0)]
    f.form('shaft', tube([on_axis(*p) for p in ax], (2.7, 2.5, 2.6, 3.4), cap=False), 'steel', k=1.0, group='sp', cast=((2, 2, 1.4),), cast_on=['torso', 'bib', 'pock', 'armF', 'strF', 'low'])
    f.form('ring', oval(on_axis(-29.6, 0), 5.8, 5.8), 'steel', k=0.8, group='sp', cast=((2, 2, 1.4),), cast_on=['torso', 'bib', 'pock', 'low'])
    f.form('ringh', oval(on_axis(-29.6, 0), 2.6, 2.6), 'canvas', k=0.2, lower=1.2)
    jaw = [(25, -3.2), (29, -6.6), (35, -8.6), (41, -8.2), (45, -7), (45, -7), (45.6, -3.6), (45.6, -3.6), (39, -3.2), (37, 0), (39, 3.2), (45.6, 3.6), (45.6, 3.6), (45, 7), (45, 7), (41, 8.2), (35, 8.6), (29, 6.6), (25, 3.2)]
    f.form('jaw', spline([on_axis(*p) for p in jaw]), 'steel', k=0.6, group='sp', cast=((2, 2, 1.4),), cast_on=['torso', 'armF'])
    f.fold('shaft', [on_axis(*p) for p in ((-20, 0.4), (0, 0.4), (26, 0.4))], w=2, d=1.2, lip=0.8, side=1, ends=(0.05, 0.05))
    f.glow('jaw', on_axis(33, -4), 3, 3, 1.4)
    # his fist: the back of the hand at the far side, four fingers round the shaft, the thumb across in front
    f.form('cuffF', tube([(104.6, 152.6), (98.8, 147)], (8.4, 7.8), cap=False), 'shirt', lower=0.2, cast=((-1, 1, 1.0),), cast_on=['torso', 'bib', 'shaft'])
    c = dict(cast=((-1, 1, 1.2), (0, 2, 0.8)), cast_on=['torso', 'bib', 'pock', 'shaft', 'strF', 'fist'])
    f.form('fist', spline([on_axis(12, 3), on_axis(12.6, 9), on_axis(8, 12), on_axis(-3, 12.4), on_axis(-9.6, 9), on_axis(-9.4, 1), on_axis(0, -1)]), 'skin', k=0.7, group='fist', lower=0.3, **c)
    for i, (p, w) in enumerate((([(-10.6, 7.4), (-10.4, 2), (-9.4, -2.6)], (2.2, 2.4, 1.7)), ([(-5.8, 10.4), (-5.2, 2.6), (-4.6, -5)], (2.6, 2.9, 2.0)),
                                ([(-0.2, 11.6), (0.4, 3), (0.8, -6.8)], (2.8, 3.1, 2.2)), ([(5.6, 10.6), (6, 3), (5.6, -5.4)], (2.7, 3, 2.2)))):
        f.form('fist.f%d' % i, tube([on_axis(*q) for q in p], w), 'skin', k=1.0, group='ff%d' % i, inner=SK0, **c)
        o, q = p[0]                                      # each knuckle a little light, the finger darker where it goes round the steel
        f.glow('fist.f%d' % i, on_axis(o, q - 2.6), 2.6, 2.2, 0.9)
    f.plane('fist', [on_axis(10, -3), on_axis(10, -9), on_axis(-11, -8), on_axis(-13, -1.6), on_axis(0, -3.6)], -0.7, 0.6)
    for o, q in ((-9.4, -2.6), (-4.6, -4.8), (0.8, -6.6)):      # a nail on each finger that comes round toward us
        x, y = on_axis(o, q)
        f.px('%d %d 55' % (y, x), PAL, on='fist')
    f.form('fist.th', tube([on_axis(12, 6.4), on_axis(12.4, 1.6), on_axis(8.6, -3), on_axis(3.4, -5.4)], (2.8, 3, 2.8, 2.1)), 'skin', k=0.9, group='fth', inner=SK0, **c)
    f.glow('fist.th', on_axis(4.4, -4.6), 1.8, 1.4, 1.2)


def kerchief(f):
    f.form('neck', spline([(50, 78), (74, 78), (77, 98), (47, 98)]), 'skin', k=0.5, lower=1.0)
    f.form('kTail', spline([(50, 96), (76, 96), (74, 106), (68, 116), (62.6, 125), (62.6, 125), (56, 115), (51, 105)]), 'scarf', k=0.55, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=['torso', 'bib', 'strN', 'strF'])
    f.fold('kTail', [(56, 97), (58.6, 107), (62.6, 122)], w=5, d=1.5, lip=0.9, side=-1, ends=(0.1, 0.2))
    f.fold('kTail', [(72, 97), (69, 106), (64, 118)], w=4, d=1.3, lip=0.8, side=1, ends=(0.1, 0.3))
    f.form('kBand', spline([(39.6, 84), (46, 91), (56, 96), (66, 97), (78, 92), (86.6, 84), (89, 89), (83, 98), (72, 104), (62, 105.6), (50, 103), (40.6, 96), (37.4, 89)]), 'scarf', k=0.8, cast=((1, 1, 1.4), (1, 3, 0.8)), cast_on=['torso', 'kTail', 'strN', 'strF'])
    f.fold('kBand', [(39, 89), (48, 97), (62, 101)], w=4, d=1.4, lip=0.8, ends=(0.05, 0.4))
    f.fold('kBand', [(66, 103), (78, 98), (87, 88)], w=4, d=1.3, lip=0.7, ends=(0.4, 0.05))


def head(f, face):
    dn = F.drop(face)
    f.form('nape', spline(both([(64, 34), (46, 33), (41, 41), (40, 54), (44, 66), (64, 68)])), 'hair', k=0.4, lower=1.4, group='beard')
    f.at = (0, dn)
    f.form('beard', spline(both([(64, 72), (46, 58), (44, 72), (49.6, 85), (57, 93), (64, 95.6)])), 'hair', k=0.3, lower=1.8, group='beard', cast=((1, 2, 1.6), (1, 4, 1.0)), cast_on=['kBand', 'neck', 'kTail'])
    f.at = (0, 0)
    F.bare(f, H, face, skull=False, cast_on=['nape', 'beard'])
    f.at = (0, dn)
    for n, p, w, li in BEARD:
        f.lock(n, p, w, 'hair', light=li, cast=((1, 1, 1.3), (1, 3, 0.7)), cast_on=['kBand', 'kTail', 'beard', 'face'] + [q[0] for q in BEARD])
    f.at = (0, 0)
    for n, m in (('bL1', lambda p: p), ('bR1', mir)):        # grey where his beard begins, at both ears
        f.dye(n, m([(38, 46), (44.4, 46), (44, 68), (38, 72)]), 'grey')
    F.eyes(f, H, face, PAL)
    F.marks(f, H, face, RAMPS['skin'])
    F.mouth(f, H, face, PAL, ['face', 'beard'] + [q[0] for q in BEARD])
    F.stache(f, H, face, [q[0] for q in BEARD])
    F.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    F.brows(f, H, face)
    for n, p, w, li in (('hF', [(83, 34), (86.6, 41), (86, 49.6)], (2.8, 3.8, 0), (0.35, 0.16, 0.5)), ('hN', [(45, 34), (41.4, 41.4), (41.8, 50)], (2.8, 3.8, 0), (0.4, 0.2, 1.0)),
                        ('hF2', [(80.4, 36), (82.8, 44), (81.8, 52)], (2.4, 2.8, 0), None), ('hN2', [(47.6, 36), (45.2, 44), (46, 52.6)], (2.4, 2.8, 0), (0.4, 0.2, 0.8))):
        f.lock(n, p, w, 'hair', light=li, lower=0.4 if 'F' in n else 0, cast=((1, 1, 1.0),), cast_on=['earN', 'earF', 'face', 'hN', 'hF'])


def cap(f):
    f.sq = (38, 0.76)
    c = f.ramps['cap']
    hd = ['hN', 'hN2', 'hF', 'hF2', 'earN', 'earF', 'nape']
    f.form('peak', spline(PEAK), 'cap', k=0.5, lower=-0.3, cast=((0, 1, 1.5), (0, 2, 1.2), (0, 4, 0.8)), cast_on=['face', 'nose', 'browN', 'browF'] + hd)
    f.ink([(42, 47), (52, 43.8), (64, 42.8), (76, 43.8), (86, 47)], [c[2], c[4], c[4], c[4], c[3], c[2]], on='peak')
    f.form('cap', spline(CAP), 'cap', k=0.75, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak'] + hd)
    f.fold('cap', [(63, 6), (56, 15), (53.4, 36.6)], w=4.6, d=1.3, lip=0.8, side=-1, ends=(0.15, 0.03))
    f.fold('cap', [(65, 6), (72, 15), (74.6, 36.6)], w=4.6, d=1.3, lip=0.8, side=1, ends=(0.15, 0.03))
    f.fold('cap', [(40.4, 31), (52, 34.4), (64, 35), (76, 34.4), (87.6, 31)], w=3.4, d=1.2, lip=0.6, side=1, ends=(0.05, 0.05))
    f.glow('cap', (51, 15), 9, 6, 0.8, rot=-30)
    f.form('knob', oval((64, 5.8), 3, 1.7), 'cap', k=1.0, group='cap', cast=((0, 1, 1.0),), cast_on='cap')
    for x, y in ((52, 17), (63, 15), (75, 17)):                        # two air holes
        f.px('%d %d k' % (y, x), {'k': c[0]}, on='cap')


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    f.at = (2, 0)
    body(f, mourn)
    arm_far(f, mourn)
    arm_near(f, mourn)
    kerchief(f)
    if not mourn:
        spanner(f)
    f.at = (0, 0)
    head(f, face)
    f.at = (0, -4 + F.ride(face))
    cap(f)
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         37      33 to 36.5
eyes, both alike, width x height     11 x 5  8 to 12 x 4 to 6
iris width                           5       5 to 6
chin to the top of his cap           81      62 to 75 to the crown
mouth width                          14      12 to 14
shoulders, deltoid to deltoid        98      96 to 100
shoulders with sleeves               121     105 to 121 (one elbow out)
upper arm, sleeve                    22      22 to 25"""
WHO = 'A broad, bearded man of about fifty, gruff and kind: the mechanic on the main road. He says little, and he means all of it.'
HEADBOX = (28, 0, 106, 128)

if __name__ == '__main__':
    M.cli(globals())
