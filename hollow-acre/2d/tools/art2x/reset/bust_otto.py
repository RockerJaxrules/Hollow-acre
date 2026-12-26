#!/usr/bin/env python3
"""bust_otto.py: Otto Lindqvist's talk-box bust. A stout old fisherman who tells lies about fish, never about the pond.

The same man as his walking figure (spr/v3/people/otto.png): a knitted mustard watch cap with a turned-up rib, a mustard
fisherman's jersey, a great round white beard, blue eyes, a ruddy nose, and the wicker creel on its strap with a fish's
tail out of the lid. His near fist holds the strap at his chest, his far hand keeps the lid shut. In mourning: black
wool, no creel, both arms down.

  python3 bust_otto.py sketch <out.png> [two reference busts]    python3 bust_otto.py look <out.png> [k x0 y0 x1 y1]
  python3 bust_otto.py measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
from bust_men import Fig, tube, curve, spline, oval  # noqa: E402

PID, NAME = 'otto', 'Otto Lindqvist'
SAYS = '\u201cThat\u2019s not a big fish. That\u2019s a big fish\u2019s nephew.\u201d'
RAMPS = {
    'skin': ['#6f3f3a', '#a5675a', '#cb8f79', '#e3b497', '#f0cfb1', '#fce6cf'],
    'flush': ['#6f3030', '#a44a45', '#cc6f60', '#e0907b', '#edae95', '#facdb6'],
    'white': ['#4e4a56', '#7b7786', '#a5a1ad', '#cecaca', '#ede7df', '#fffaf0'],
    'knit': ['#4d291c', '#7c4e26', '#a3732f', '#c59a40', '#dfb955', '#f5da8c'],
    'cap': ['#4d291c', '#7c4e26', '#a87630', '#cfa143', '#e8c05c', '#fde09a'],
    'strap': ['#341b15', '#5a3324', '#7d4e34', '#9e6d48', '#c09263'],
    'wicker': ['#3f221c', '#6a4630', '#97714f', '#ba9b7b', '#dcc7a0'],
    'fish': ['#2b4557', '#427e8d', '#7fb0bd', '#cbdfe5', '#f4fbfb'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
    'navy': ['#1d1c2a', '#292e46', '#2f4664', '#4b6488', '#6e86a6'],
}
MID = {'skin': 3.8, 'flush': 3.8, 'white': 3.6, 'knit': 3.0, 'cap': 3.0, 'strap': 2.2, 'wicker': 2.6, 'fish': 2.6, 'navy': 2.0, 'brass': 2.6}
GAIN = {'skin': 3.2, 'flush': 3.2, 'white': 4.2, 'knit': 4.4, 'cap': 4.6, 'strap': 3.0, 'wicker': 3.0, 'fish': 4.0, 'navy': 3.0, 'brass': 4.0}
DITH = {'knit': 0.34, 'cap': 0.34}
INNER = {'skin': '#5a2f2b', 'white': '#5f5a68', 'fish': '#22333f'}
BLACK = {'knit': ['#121017', '#1d1a22', '#2a2830', '#3a3942', '#4e4e58', '#6b6b78'], 'cap': ['#121017', '#1d1a22', '#2a2830', '#3a3942', '#4e4e58', '#6b6b78'],
         'navy': ['#0f0e14', '#19171f', '#24222b', '#322f3a', '#444250']}
PAL = {'b': '#43241f', 'k': '#141a2a', 'i': '#26456a', 'j': '#4780b0', 'J': '#8cc4e6', 'w': '#dcdcd8', 'W': '#ffffff', 'q': '#aeb0b8',
       '0': '#6f3f3a', '1': '#a5675a', '2': '#cb8f79', '3': '#e3b497', '4': '#f0cfb1', '5': '#fce6cf', '6': '#fff6e6',
       'm': '#5b2522', 'l': '#b0605a', 'L': '#d08b7e', 't': '#f3ece0', 'g': '#8a3f3f'}

# ---- his shapes (px of the cell) ---------------------------------------------------------------------------------------------
TORSO = [(48, 87), (38, 93.6), (28, 98.6), (19, 105), (17, 114), (19, 128), (23, 142), (21, 158), (19, 172), (19, 188), (21, 206), (21, 206),
         (100, 206), (100, 206), (103, 188), (103, 172), (101, 158), (100, 142), (103, 128), (108, 114), (107, 104.6), (98, 98), (87, 93), (76, 88)]
CAP = [(38, 32), (37, 22), (40, 13), (47, 6.4), (57, 3), (68, 4.4), (78, 9.4), (84.6, 17), (86.6, 26), (86.5, 32), (76, 36), (62, 37), (48, 36)]
BAND = [(35.6, 26), (35.6, 26), (47, 29), (62, 30.4), (77, 28.8), (88.4, 25), (88.4, 25), (89, 31), (87.6, 36.6), (87.6, 36.6),
        (76, 39.6), (62, 41), (48, 40), (37, 37), (37, 37), (34.8, 32)]
FACE = [(44, 36), (43.4, 48), (44.4, 60), (47, 72), (54, 80), (63, 84), (73, 80), (79, 71), (81.2, 61), (81.8, 50), (81, 36), (62, 32)]
EAR = [(45, 48), (41.4, 46.6), (38.2, 48.4), (37.2, 52.6), (38.4, 58.4), (41, 62), (45, 62)]
# beard: (name, line, half widths, its light)
SIDE = [('puffB', [(43, 36), (37, 41), (33.6, 48), (33.4, 55), (36.4, 60)], (3, 4.6, 5, 4, 0.8), (0.42, 0.2, 1.0)),
        ('puffA', [(46, 37), (43.4, 43), (41.4, 48), (43, 54)], (2.4, 3.4, 2.6, 0), (0.4, 0.2, 0.9)),
        ('puffF', [(81, 36), (86.4, 41), (88, 48), (85.6, 56)], (2.4, 3.8, 3.6, 0.8), (0.3, 0.15, 0.5))]
BEARD = [('bL1', [(42.4, 55), (36, 65), (34, 77), (38.6, 88), (36.4, 97)], (2.6, 5.6, 6.6, 4.6, 0), (0.36, 0.14, 1.2)),
         ('bR1', [(82.2, 54), (87.6, 64), (89.6, 76), (85.6, 87), (88, 95)], (2.2, 4.6, 5.6, 4, 0), (0.3, 0.1, 0.6)),
         ('bL2', [(45, 64), (40.4, 78), (42.6, 92), (50.4, 101), (48.6, 110)], (4, 7, 7, 4.4, 0), (0.4, 0.14, 1.2)),
         ('bR2', [(80, 64), (85, 77), (82.6, 91), (75.6, 100), (78, 108)], (4, 6.2, 6.4, 4, 0), (0.32, 0.11, 0.7)),
         ('bL3', [(53, 72), (48, 86), (51, 99), (59.4, 107), (58.4, 116)], (4.6, 6.8, 6.8, 4.2, 0), (0.42, 0.13, 1.2)),
         ('bR3', [(74, 72), (78.4, 86), (74.6, 98), (68, 106), (70.4, 114)], (4.6, 6.6, 6.4, 4, 0), (0.36, 0.12, 0.8)),
         ('bC', [(64, 76), (59.6, 90), (61.4, 102), (66.8, 111), (64, 122)], (5, 6.4, 6.2, 4, 0), (0.36, 0.14, 1.2)),
         ('bN', [(57.6, 76), (54.4, 84), (55.8, 92), (53.4, 99)], (3, 4, 3, 0), (0.36, 0.17, 1.1)),
         ('bF', [(70, 76), (73, 84), (70.6, 92), (73.2, 99)], (3, 4, 2.8, 0), (0.36, 0.15, 0.9)),
         ('bM', [(65.4, 78), (64.6, 86), (67.4, 94), (65.6, 101)], (3.6, 4, 2.6, 0), (0.36, 0.17, 1.1))]
STACHE = [('mF', [(66, 67.6), (73.4, 69.4), (80, 73.4), (86.4, 70)], (2.4, 4.6, 3.2, 0), (0.32, 0.2, 0.7)),
          ('mN', [(67.6, 67.6), (58, 69.6), (49.6, 74.6), (41.4, 70.8)], (2.4, 5, 3.8, 0), (0.45, 0.2, 1.0))]


def body(f, wear):
    mourn = wear == 'mourning'
    f.form('torso', spline(TORSO), 'knit', k=0.62)
    f.form('hem', spline([(17, 190), (60, 196.4), (105, 190), (105, 190), (105, 208), (105, 208), (17, 208), (17, 208)]), 'knit', clip='torso', group='torso', lower=0.4, k=0.5, body=[spline(TORSO)])
    # knitted ribs that follow the round of his belly
    for x0, x1, x2 in ((27, 24, 26), (35, 32, 34), (43.6, 41, 42.6), (52.6, 51, 51.8), (62, 61.6, 61.8), (71.6, 72.6, 72), (81, 83, 81.6), (89.6, 92.6, 90.6), (96.6, 99.6, 97.8)):
        f.fold('torso', [(x0, 112), (x1 - 0.4, 134), (x1, 164), (x2, 208)], w=3.4, d=0.95, lip=0.55, lw=3.0, ends=(0.12, 0.02), side=1)
    f.glow('torso', (44, 158), 22, 26, 0.6)
    f.plane('torso', [(92, 110), (108, 110), (106, 206), (84, 206), (90, 170), (93, 140)], -0.8, 3)
    # the armpits pull the wool
    f.fold('torso', [(27, 124), (33, 131), (42, 134), (52, 133)], w=7, d=1.7, lip=0.9, ends=(0.1, 0.7))
    f.fold('torso', [(25, 136), (31, 144), (38, 147)], w=6, d=1.5, lip=0.7, ends=(0.1, 0.7))
    f.fold('torso', [(101, 126), (95, 133), (87, 135)], w=6, d=1.5, lip=0.6, side=-1, ends=(0.1, 0.7))
    # the rib of the hem
    if 'hem' in f.masks:
        f.ink([(20, 190.6), (40, 194.6), (60, 196), (82, 194.6), (102, 190.6)], [f.ramps['knit'][1], f.ramps['knit'][0], f.ramps['knit'][0], f.ramps['knit'][0]], on='hem')
        for i in range(17):
            x = 22 + i * 4.8
            f.ink([(x, 193 + 3.2 * (1 - ((x - 61) / 41) ** 2)), (x + (61 - x) * 0.02, 203)], f.ramps['knit'][1], on='hem', straight=True)


def sleeve(f, name, S, E, W, r, side):
    """an arm of his jersey, shoulder to elbow to wrist, with its ribbed cuff"""
    f.form(name + '.up', tube([S, ((S[0] * 2 + E[0]) / 3 + side * 1.0, (S[1] * 2 + E[1]) / 3), ((S[0] + E[0] * 2) / 3 + side * 1.2, (S[1] + E[1] * 2) / 3), E], (r[0], r[0] * 1.02, r[1], r[1])), 'knit',
           group=name, cast=((2, 1, 1.0),), cast_on='torso')


def arm_near(f, mourn):
    k = f.ramps['knit']
    if mourn:
        sleeve(f, 'armN', (24, 113), (15.6, 160), None, (11.4, 11.4), -1)
        f.form('armN.low', tube([(15.8, 156), (15.6, 172), (18, 188)], (11, 10, 8)), 'knit', group='armN', cast=((2, 1, 1.0),), cast_on='torso')
        folds_near(f, True)
        f.melt([(20, 96), (50, 96), (44, 119), (20, 119)])
        f.form('cuffN', tube([(17.4, 184), (18.8, 194)], (8.6, 8.2), cap=False), 'knit', cast=((1, 1, 0.8),), cast_on='torso')
        f.form('handN', spline([(12, 193), (25, 193), (27.4, 200), (27, 212), (11, 212), (10.6, 200)]), 'skin', k=0.8)
        return
    # the forearm comes up across him to the strap: upper arm first, then the forearm over it
    sleeve(f, 'armN', (24, 113), (15.4, 160), None, (11.4, 11.6), -1)
    f.form('armN.low', tube([(15.2, 160.6), (24, 153.6), (32.6, 145.4), (39.4, 138.4)], (11.4, 11.2, 9.6, 8)), 'knit', group='armN', cast=((1, 3, 1.5), (2, 5, 0.8)), cast_on='torso')
    folds_near(f, False)
    f.melt([(20, 96), (50, 96), (44, 119), (20, 119)])
    f.form('cuffN', tube([(36.4, 141.6), (42.6, 135.2)], (8.4, 7.4), cap=False), 'knit', cast=((1, 2, 1.0),), cast_on='torso', k=0.9)
    for q in (-5, -2.4, 0.2, 2.8, 5.2):
        a, b = (35.8 + q * 0.68, 142.2 + q * 0.74), (42.2 + q * 0.64, 136 + q * 0.7)
        f.ink([a, b], k[1], on='cuffN', straight=True)


def folds_near(f, down):
    f.glow('armN', (17, 116), 9, 14, 0.6, rot=12)
    f.fold('armN', [(27, 122), (22, 131), (14, 136)], w=6, d=1.5, lip=0.8, side=-1, ends=(0.1, 0.7))
    if down:
        f.fold('armN', [(27, 158), (20, 164), (10, 165)], w=6, d=1.7, lip=0.9, side=-1, ends=(0.1, 0.6))
        f.fold('armN', [(26, 170), (19, 175), (11, 175)], w=5, d=1.3, lip=0.7, side=-1, ends=(0.1, 0.6))
        return
    # the crook of the elbow: the sleeve bunches there in three folds that run out from it
    f.fold('armN', [(27.6, 144.6), (20, 147.4), (11, 145)], w=6, d=2.0, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.fold('armN', [(27, 146), (20, 153), (9.4, 155.4)], w=6, d=1.7, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.fold('armN', [(28, 147), (27, 155), (22, 165)], w=6, d=1.6, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.fold('armN.low', [(33, 139), (35.6, 146), (34, 153)], w=5, d=1.2, lip=0.7, side=-1, ends=(0.05, 0.6))


def arm_far(f, mourn):
    sleeve(f, 'armF', (103.4, 113), (112.4, 158), None, (10.6, 11), 1)
    f.plane('armF', [(96, 104), (104, 120), (106, 160), (98, 160), (96, 130)], -0.7, 2)
    f.melt([(84, 96), (112, 96), (112, 117), (90, 117)])
    if mourn:
        f.form('armF.low', tube([(112.4, 154), (113.6, 170), (111.6, 188)], (10.8, 9.8, 7.8)), 'knit', group='armF', cast=((-1, 1, 1.0),), cast_on='torso')
        f.fold('armF', [(101, 158), (109, 163), (119, 162)], w=6, d=1.6, lip=0.7, ends=(0.1, 0.6))
        f.form('cuffF', tube([(112, 184), (111, 194)], (8.4, 8), cap=False), 'knit')
        f.form('handF', spline([(105, 193), (117.4, 193), (119, 200), (118, 212), (103, 212), (103, 200)]), 'skin', k=0.8, lower=0.4)
    f.fold('armF', [(97, 124), (103, 131), (112, 133)], w=6, d=1.5, lip=0.7, ends=(0.1, 0.7))
    f.fold('armF', [(102, 142), (110, 147), (119, 146)], w=6, d=1.6, lip=0.7, ends=(0.1, 0.6))


def creel(f):
    """the creel at his far hip: the strap from his near shoulder, the lid, the basket, the fish's tail"""
    f.form('strap', tube([(29.6, 90), (39, 111), (49.6, 133), (61.6, 154), (73, 176)], (3.4, 3.5, 3.5, 3.5, 3.5)), 'strap', k=0.45, clip='torso', cast=((1, 1, 1.2), (2, 3, 0.7)), cast_on='torso')
    st = RAMPS['strap']
    for (ax, ay), (bx, by) in (((33, 97), (39.6, 112)), ((56, 144.6), (60.8, 153)), ((66, 161.4), (72, 172.6))):       # stitches along both edges
        for n in range(6):
            t = n / 6
            x, y = ax + (bx - ax) * t, ay + (by - ay) * t
            f.ink([(x - 1.7, y + 0.8), (x - 1.4, y + 1.6)], st[4], on='strap', straight=True)
    f.form('buckle', spline([(58.4, 155.6), (58.4, 155.6), (65.2, 151.6), (65.2, 151.6), (69.6, 159), (69.6, 159), (62.8, 163), (62.8, 163)]), 'brass', k=0.5, cast=((1, 1, 1.2),), cast_on=['strap', 'torso'])
    f.form('tongue', spline([(61, 156.6), (61, 156.6), (64.8, 154.4), (64.8, 154.4), (67, 158), (67, 158), (63.2, 160.4), (63.2, 160.4)]), 'strap', k=0.4, lower=0.6)
    f.form('tail', spline([(80, 180), (78, 170), (77, 162), (71, 153), (69.6, 147), (69.6, 147), (76, 148.6), (81, 153), (81, 153), (85, 147), (92, 144.4), (92, 144.4), (91.6, 152), (87, 160), (85.6, 170), (87, 180)]),
           'fish', k=0.7, cast=((2, 2, 1.2),), cast_on='torso')
    for a, b in (((79.4, 163), (74, 152.4)), ((81, 161), (78.6, 153)), ((83, 161), (85.6, 151.6)), ((84.6, 163), (89.4, 149.4))):
        f.ink([a, b], [RAMPS['fish'][1], RAMPS['fish'][1], RAMPS['fish'][2]], on='tail', straight=True)
    f.form('basket', spline([(62, 184), (62, 184), (64, 194), (66, 210), (66, 210), (112, 210), (112, 210), (115.4, 194), (116.6, 182), (116.6, 182), (90, 188)]), 'wicker', k=0.7, cast=((-2, 1, 1.0),), cast_on='torso')
    f.form('lid', spline([(60.4, 178.6), (66, 174), (80, 171.4), (98, 170.8), (112, 173), (118.4, 177.6), (117, 183.6), (104, 187), (88, 188), (72, 187), (61.6, 184)]), 'wicker', k=0.5, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='basket')
    X, Y = f.X, f.Y
    import numpy as np
    sag = 5.0 * (1 - ((X - 90) / 28) ** 2)
    r = np.floor((Y - sag) / 4)
    u, v = ((X + 3.5 * (r % 2)) % 7) / 7, ((Y - sag) % 4) / 4
    w = f.where('basket')
    f.val[w] += (0.9 * np.sin(np.pi * u) - 0.9 * (v > 0.74) - 0.5 * (u < 0.15))[w]
    w = f.where('lid')
    f.val[w] += (0.45 * np.sin(np.pi * u) - 0.6 * (((Y - sag * 0.4) % 3) > 2))[w]
    f.ink([(66, 180), (78, 176), (92, 175.2), (106, 176.4), (113, 179.4)], [RAMPS['wicker'][1]], on='lid')
    f.fold('lid', [(61, 183), (74, 186), (90, 186.8), (106, 185.6), (117.4, 182)], w=2.6, d=1.2, lip=1.0, ends=(0.02, 0.02))


def fist(f):
    """his near fist round the strap: the back of the hand, four fingers of their own lengths over it, the thumb up along it"""
    f.form('hand', spline([(38.4, 135.6), (39.4, 129.4), (43, 124.4), (48, 121.8), (52, 124), (56, 131.6), (56.4, 137), (52.6, 140.4), (46.6, 143)]), 'skin', k=0.7, group='hand',
           cast=((1, 2, 1.4), (2, 4, 0.7)), cast_on=['torso', 'strap'])
    kn = dict(group='hand', cast=((0, 1, 1.0),), cast_on='hand')
    for i, (p, w) in enumerate((([(54, 138), (57.4, 136.8), (60.4, 136.4)], (2.4, 2.4, 1.8)), ([(52.8, 134), (57, 132.2), (60.6, 131.4)], (2.7, 2.8, 2.1)),
                                ([(51, 129.4), (55.6, 127.2), (59.6, 126.2)], (2.8, 2.9, 2.2)), ([(49, 125), (53, 122.8), (56.4, 121.8)], (2.7, 2.8, 2.1)))):
        f.form('hand.f%d' % i, tube(p, w), 'skin', k=0.9, group='f%d' % i if i else 'f0', inner='#7d4a40', cast=((1, 1, 1.0),), cast_on=['torso', 'strap', 'hand'])
    f.form('hand.thumb', tube([(42.4, 129), (45, 123.4), (47.4, 118.6), (48.4, 114.4)], (3.2, 3, 2.7, 2.1)), 'skin', k=0.9, group='thumb', inner='#7d4a40', cast=((1, 1, 1.2),), cast_on=['torso', 'strap', 'hand'])
    f.plane('hand', [(56.4, 119), (62, 119), (65, 139), (59, 139)], -1.1, 0.7)
    f.px("""
    115 47 55                 | his nail
    116 47 5
    124 49 5                  | a light on each knuckle
    128 51 55
    133 53 55
    137 54 4
    """, PAL, on='hand')


def far_hand(f):
    """his far hand flat on the lid: the forearm comes forward to it"""
    f.form('armF.low', tube([(113, 159.6), (107, 167), (100.4, 171.6)], (10.8, 9.4, 7.8)), 'knit', group='armF', cast=((-1, 2, 1.4), (0, 4, 0.8)), cast_on=['torso', 'lid', 'basket', 'tail'])
    f.fold('armF', [(103, 154), (111, 157), (120, 153)], w=6, d=1.7, lip=0.8, ends=(0.05, 0.6))
    f.fold('armF', [(103, 156), (109, 164), (117, 166)], w=6, d=1.5, lip=0.8, ends=(0.05, 0.6))
    f.form('cuffF', tube([(103.4, 169.4), (96.8, 173)], (8, 7.2), cap=False), 'knit', cast=((-1, 1, 1.2), (-1, 3, 0.7)), cast_on=['lid', 'basket', 'torso', 'tail'])
    for q in (-4.4, -1.6, 1.2, 4):
        f.ink([(103.2 + q * 0.48, 169.8 + q * 0.88), (97 + q * 0.46, 173 + q * 0.84)], f.ramps['knit'][1], on='cuffF', straight=True)
    s = dict(cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['lid', 'basket', 'palmF'])
    f.form('palmF', spline([(98, 167.4), (91.6, 167), (86.4, 169.4), (83.8, 173.6), (85.6, 178.6), (91, 180.6), (97.4, 180)]), 'skin', k=0.75, lower=0.2, **s)
    for i, (p, w) in enumerate((([(88, 170.6), (82, 171.6), (76.6, 175)], (2.6, 2.6, 2.0)), ([(88, 174), (81, 175.6), (76, 180.4)], (2.7, 2.7, 2.1)),
                                ([(89, 177), (83.4, 179.2), (79.6, 184.4)], (2.7, 2.6, 2.1)), ([(91.6, 179), (87.4, 181.6), (85, 186)], (2.4, 2.3, 1.9)))):
        f.form('palmF.f%d' % i, tube(p, w), 'skin', k=0.9, lower=0.2, group='g%d' % i, inner='#7d4a40', cast=((0, 1, 1.3), (1, 2, 0.8)), cast_on=['lid', 'basket', 'palmF'])


def head(f, face):
    w, sk = RAMPS['white'], RAMPS['skin']
    under = dict(cast=((1, 2, 1.5), (2, 5, 1.0)), cast_on=['torso', 'strap', 'armN', 'armF'])
    f.form('nape', spline([(45, 34), (38, 38), (35, 48), (36, 62), (46, 66), (80, 66), (87, 58), (87, 42), (80, 34)]), 'white', k=0.3, lower=2.6, group='beard')
    f.lock(*SIDE[2][:3], mat='white', light=SIDE[2][3], lower=0.8)
    f.lock(*SIDE[0][:3], mat='white', light=SIDE[0][3])
    f.form('ear', spline(EAR), 'flush', k=0.8)
    f.fold('ear', [(42.6, 52), (40, 53), (40.4, 58), (42.6, 60)], w=2, d=1.6, lip=0.3, ends=(0.1, 0.1))
    f.form('beard', spline([(42, 60), (36, 76), (38, 94), (48, 108), (62, 115), (76, 106), (86, 92), (87, 74), (82, 60), (62, 74)]), 'white', k=0.3, lower=2.6, group='beard', **under)
    f.form('face', spline(FACE), 'skin', k=0.4, gain=2.4)
    for n, p, ww, li in BEARD:
        f.lock(n, p, ww, 'white', light=li, root=0.5, tip=0.5, cast=((1, 1, 1.5), (2, 3, 0.8)), cast_on=['torso', 'strap', 'beard'] + [q[0] for q in BEARD])
    # the planes of his face: broad cheeks, a round ruddy nose
    f.plane('face', [(78, 36), (84, 36), (84, 78), (75, 78), (79, 64), (79, 50)], -0.9, 0.8)
    f.plane('face', [(47, 47), (54, 45), (62, 47), (63, 52), (48, 51)], -0.7, 0.7)
    f.plane('face', [(67, 47), (74, 45), (80, 46.4), (79, 50), (68, 52)], -0.7, 0.6)
    f.dye('face', [(45, 58), (51, 57.4), (58, 60), (59, 66), (50, 70), (44, 68)], 'flush')
    f.dye('face', [(74, 58), (79, 57.4), (82, 60), (80, 68), (74, 66)], 'flush')
    f.glow('face', (50.6, 60.6), 6, 3.4, 0.9, rot=8)


def nose(f):
    sk = RAMPS['skin']
    f.form('nose', spline([(65, 48.4), (68.6, 48.6), (70, 53), (72.6, 58), (74, 62), (72.4, 66), (68, 67.6), (63.6, 67.2), (60.8, 64.8), (61.4, 61.2), (64, 57.6), (64.8, 53)]), 'skin', group='face', k=0.75,
           cast=((1, 1, 1.2), (2, 2, 0.8)), cast_on=['face', 'mN', 'mF'])
    f.dye('nose', [(60, 59), (66, 56), (74, 58), (75, 70), (60, 70)], 'flush')
    f.val[f.where('nose')] += 0.35
    f.plane('nose', [(69.6, 50), (71, 50), (76, 62), (73, 69), (63, 69), (68, 65.6), (71, 62)], -1.4, 0.6)
    f.ink([(70.2, 52), (71.2, 55.6), (73.6, 60.4), (74, 64), (72.4, 67), (68, 68.6), (64, 68)], [sk[2], sk[1], sk[1], '#a44a45', '#6f3030', '#6f3030', '#a44a45'], on=['nose', 'face'])
    f.ink([(61.4, 61.4), (60.4, 63.4), (61.4, 66)], ['#cb7a69', '#a5534c'], on=['nose', 'face'])
    f.px('59 66 56\n60 65 566\n61 66 55', PAL, on='nose')


def features(f, face):
    f.ink([(49, 49), (52, 47.6), (56.4, 47.8), (60, 49.6)], RAMPS['skin'][1], on='face')
    f.ink([(71, 47.8), (74, 46.8), (77.6, 47.8)], RAMPS['skin'][1], on='face')
    f.px("""
    51 51 bbbbbbb             | his near eye: blue, open, the lower lid pushed up by a lifetime of smiling
    52 49 bbqqiiiqwbb
    53 48 bqwwiWkkiwwwb
    54 49 wwwijkkjiww2
    55 50 2wwjJJJjw2
    56 51 122jj221
    57 52 111111
    50 71 bbbbbb              | his far eye
    51 70 bqiiiqwbb
    52 69 bwiWkkiwwb
    53 70 wijkkjiww
    54 70 2wjJJjw2
    55 72 2jj21
    56 72 1111
    52 46 1                   | two lines at the corner, one soft one under the eye
    51 45 1
    55 47 1
    56 46 1
    59 49 -22222
    58 73 2222
    """, PAL, on='face')


def cap(f):
    f.form('cap', spline(CAP), 'cap', k=0.85)
    for a, b, c in (((55, 3.6), (45.4, 13), (41.6, 28)), ((56, 3.4), (51, 15), (49, 30)), ((58, 3), (57.6, 16), (57.4, 31)), ((60, 3), (65, 15), (66.4, 31)), ((62, 3.2), (72, 13), (75, 29)), ((64, 3.6), (79, 14), (82.4, 28))):
        f.fold('cap', [a, b, c], w=4.4, d=1.5, lip=0.9, lw=3.6, ends=(0.25, 0.02))
        f.ink([(a[0] * 0.3 + b[0] * 0.7, a[1] * 0.3 + b[1] * 0.7), ((b[0] + c[0]) / 2 + (0.6 if b[0] > 60 else -0.6), (b[1] + c[1]) / 2), c], [f.ramps['cap'][1], f.ramps['cap'][0], f.ramps['cap'][0]], on='cap')
    f.form('band', spline(BAND), 'cap', k=1.0, cast=((0, 1, 1.4), (1, 2, 1.0)), cast_on=['face', 'ear', 'puffA', 'puffB', 'puffF', 'browN', 'browF'])
    for x0, x1 in ((40.6, 41.4), (45.8, 46.2), (51.6, 51.8), (57.8, 57.8), (64.2, 64), (70.4, 70), (76, 75.6), (81, 80.6), (85, 84.8)):
        t = 1 - ((x0 - 62) / 26.5) ** 2
        f.fold('band', [(x0, 25.6 + 4.2 * t), (x0 - 0.3, 32 + 3 * t), (x1, 37 + 3.4 * t)], w=3.2, d=1.3, lip=0.8, lw=2.6, ends=(0.06, 0.06))
        f.ink([(x0, 26.8 + 4.2 * t), (x1, 35.4 + 3.4 * t)], f.ramps['cap'][0 if x0 > 50 else 1], on='band', straight=True)


def build(face='neutral', wear='day'):
    mourn = wear == 'mourning'
    r = dict(RAMPS, **(BLACK if mourn else {}))
    f = Fig(r, MID, INNER, GAIN, {} if mourn else DITH)
    body(f, wear)
    arm_far(f, mourn)
    if not mourn:
        creel(f)
        far_hand(f)
    arm_near(f, mourn)
    head(f, face)
    if not mourn:
        fist(f)
    features(f, face)
    # the moustache and his mouth under it, then his brows, the hair at his temple, the cap over all
    f.form('mouth', spline([(59.6, 73.4), (66, 74.4), (72.4, 72.8), (71.4, 77), (66.4, 79), (61, 77.4)]), 'flush', k=0.6, lower=1.2, cast=((0, 1, 1.2),), cast_on=['bC', 'bL3', 'bR3'])
    f.px('74 60 mmmmmmmmmmm\n75 60 mmmmmmmmmmm\n76 62 Lllllll', PAL, on='mouth')
    for n, p, ww, li in STACHE:
        f.lock(n, p, ww, 'white', light=li, root=0.2, cast=((0, 1, 1.4), (1, 2, 1.0)), cast_on=['face', 'mouth', 'mF'] + [q[0] for q in BEARD])
    nose(f)
    f.lock('browN', [(61.8, 45.8), (55.4, 43), (46.4, 46.6)], (1.8, 3, 0.4), 'white', light=(0.4, 0.4, 1.6), cast=((0, 1, 1.0),), cast_on=['face'], inner=RAMPS['white'][0])
    f.lock('browF', [(68.2, 45), (74, 42.2), (81.4, 45.6)], (1.7, 2.7, 0.4), 'white', light=(0.4, 0.4, 1.2), cast=((0, 1, 1.0),), cast_on=['face'], inner=RAMPS['white'][0], lower=0.2)
    f.lock(*SIDE[1][:3], mat='white', light=SIDE[1][3], cast=((1, 1, 1.0),), cast_on=['face', 'ear'])
    cap(f)
    return f


MEASURES = """measure                              his     the table (men; old man)
face width at the eyes, skin         37      33 to 36.5; 36
near eye, width x height             11 x 5  8 to 12 x 4 to 6
far eye, width                       9       5.5 to 8.5
iris width                           5       5 to 6
chin (under his beard) to cap        77      62 to 75; 72 under a hat
mouth width                          12      12 to 14
shoulders, deltoid to deltoid        97      96 to 100; 89
shoulders with sleeves               118     105 to 121; 100 (he is stout)
upper arm, sleeve                    23      22 to 25"""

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
            'An old man of about seventy, stout and merry: he keeps the bait shop and fishes the pond, tells tall tales about fish '
            'and goes quiet when somebody asks about the pond itself.', NAME), (24, 0, 100, 124))
    elif cmd == 'install':
        M.install(PID, build)
