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
import bust_face as F  # noqa: E402
from bust_face import both  # noqa: E402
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
    'fish': ['#272f33', '#48585a', '#77898a', '#aab6ac', '#e0e6d6'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
    'navy': ['#1d1c2a', '#292e46', '#2f4664', '#4b6488', '#6e86a6'],
}
MID = {'skin': 3.8, 'flush': 3.8, 'white': 3.6, 'knit': 3.0, 'cap': 3.0, 'strap': 2.2, 'wicker': 2.6, 'fish': 2.6, 'navy': 2.0, 'brass': 2.6}
GAIN = {'skin': 3.2, 'flush': 3.2, 'white': 4.2, 'knit': 4.4, 'cap': 4.6, 'strap': 3.0, 'wicker': 3.0, 'fish': 4.0, 'navy': 3.0, 'brass': 4.0}
DITH = {'knit': 0.34, 'cap': 0.34}
INNER = {'skin': '#5a2f2b', 'white': '#5f5a68', 'fish': '#222c24'}
BLACK = {'knit': ['#121017', '#1d1a22', '#2a2830', '#3a3942', '#4e4e58', '#6b6b78'], 'cap': ['#121017', '#1d1a22', '#2a2830', '#3a3942', '#4e4e58', '#6b6b78'],
         'navy': ['#0f0e14', '#19171f', '#24222b', '#322f3a', '#444250']}
PAL = {'b': '#43241f', 'k': '#141a2a', 'i': '#26456a', 'j': '#4780b0', 'J': '#8cc4e6', 'u': '#3a1518', 'w': '#dcdcd8', 'W': '#ffffff', 'q': '#aeb0b8',
       '0': '#6f3f3a', '1': '#a5675a', '2': '#cb8f79', '3': '#e3b497', '4': '#f0cfb1', '5': '#fce6cf', '6': '#fff6e6',
       'm': '#5b2522', 'l': '#b0605a', 'L': '#d08b7e', 't': '#f3ece0', 'g': '#8a3f3f'}

# ---- his shapes (px of the cell) ---------------------------------------------------------------------------------------------
TORSO = both([(64, 88), (50, 88), (40, 93.4), (30, 98.4), (19.6, 105), (16, 115), (16.6, 128), (14.6, 142), (11, 156), (9.6, 170), (11, 182), (15, 192), (17, 208), (17, 208)])
CAP = both([(64, 2.6), (54, 3.4), (45.6, 7.4), (40.4, 14), (38, 23), (38.4, 32), (50, 36), (64, 37)])
BAND = both([(64, 30), (49, 28.6), (36.8, 25), (36.8, 25), (36, 31), (37.4, 37), (37.4, 37), (50, 40), (64, 41)])
H = dict(face=[(64, 33), (53, 34), (46, 39), (45, 48), (44.8, 59), (46.8, 69.4), (52.4, 78), (59.6, 83.6), (64, 84.4)],
         skull=[(64, 21), (56, 21.8), (49, 25.4), (44.2, 32), (42.8, 41), (44.2, 51), (51, 58), (64, 60)],
         ear=[(46.4, 47), (42.6, 45.6), (39.4, 47.4), (38.4, 51.6), (39.6, 57.4), (42.2, 61), (46.4, 60.6)],
         ey=54, ex=48, chin=84, lid='open', moods={'neutral': 'warm'}, my=74, mw=6.4, smile=1.6,
         nose=dict(top=49, base=67.4, bridge=2.7, wing=6.6, ball=5.0, tip=1.2, red=True),
         brow=dict(pts=[(60.6, 46), (54.4, 42.2), (46, 45.4)], w=(1.8, 3.0, 0.4), mat='white', light=(0.4, 0.4, 1.6), far=(0.4, 0.4, 1.0), inner='#4e4a56'),
         stache=dict(pts=[(65.6, 68.4), (57.6, 70.2), (49.6, 74), (42, 68.4)], w=(2.2, 4.8, 3.6, 0), mat='white', light=(0.45, 0.2, 1.0), far=(0.4, 0.17, 0.6)),
         flush=[(46, 60), (51, 58.6), (57, 60), (58.4, 66), (51, 70.6), (46, 68.6)],
         marks=[([(47.6, 57), (45.6, 58.6)], (1,), None), ([(47, 54.6), (45, 54.6)], (1,), None), ([(47.6, 52), (45.8, 50.8)], (1,), None),
                ([(57.4, 65), (54, 67.6), (52.8, 71)], (2, 1, 1), None)],
         torso=TORSO, neck=[(64, 76), (54, 76), (53, 94), (57, 102), (64, 105)],
         arms=[[([(23, 113), (16.4, 129), (12.4, 145), (12.4, 160)], (11.4, 11.8, 11.6, 11.6)), ([(12.6, 160.6), (22, 154), (31, 146), (40, 137.6)], (11.6, 11.2, 9.6, 7.6))],
               [([(105, 113), (111.6, 129), (115.6, 145), (115.4, 159)], (11, 11.4, 11.4, 11.2)), ([(115.4, 159.6), (109, 167.6), (98, 173)], (11.2, 9.6, 7.4))]],
         hands=[[(38, 136), (41, 127), (48, 122), (56, 125), (58, 133), (53, 140), (46, 143)], [(99, 167), (90, 167), (82, 171), (80, 178), (88, 182), (99, 181)]])
# his white hair comes out under the cap in tapering locks, no two alike; the beard, his left half and his right
SIDE = [('s1', [(45, 35), (38.4, 41), (34.6, 49), (36, 59.4)], (3, 4.4, 3.8, 0), (0.42, 0.18, 1.0)),
        ('s2', [(45.6, 36), (41.4, 43), (40, 51), (43.4, 60)], (3, 4, 3.4, 0), (0.36, 0.16, 1.0)),
        ('s3', [(48, 38), (45.6, 44), (45.4, 51.6)], (2.2, 2.6, 0), (0.35, 0.2, 0.9))]
SIDF = [('t1', [(83, 35), (89.4, 41.6), (92.6, 50), (90.4, 61)], (2.8, 4.2, 3.6, 0), (0.3, 0.14, 0.5)),
        ('t2', [(82.4, 36), (86.8, 43), (88, 50.6), (85, 58.6)], (2.8, 3.8, 3.2, 0), (0.3, 0.13, 0.5)),
        ('t3', [(80, 38), (82.6, 44), (82.4, 50.4)], (2, 2.4, 0), None)]
BEARD = [('bL1', [(44, 56), (38, 65), (36, 77), (40.4, 88), (38.4, 97)], (2.6, 5.4, 6.4, 4.6, 0), (0.36, 0.14, 1.2)),
         ('bR1', [(84, 56), (90, 65), (92, 77), (87.6, 87), (90, 95)], (2.4, 5, 6, 4.2, 0), (0.3, 0.1, 0.6)),
         ('bL2', [(47, 65), (42.4, 78), (44.6, 92), (52.4, 101), (50.6, 110)], (4, 7, 7, 4.4, 0), (0.4, 0.14, 1.2)),
         ('bR2', [(81, 65), (85.6, 77), (83.4, 91), (76, 100.6), (78.4, 108.6)], (4, 6.6, 6.8, 4.2, 0), (0.32, 0.11, 0.7)),
         ('bL3', [(54.6, 73), (49.6, 86), (52.6, 99), (61, 107), (60, 116)], (4.6, 6.8, 6.8, 4.2, 0), (0.42, 0.13, 1.2)),
         ('bR3', [(73.6, 73), (78.4, 86), (75, 98), (68.6, 106.4), (71, 114.6)], (4.6, 6.8, 6.6, 4, 0), (0.36, 0.12, 0.8)),
         ('bC', [(64, 77), (60.4, 90), (62, 102), (67.4, 111), (64.6, 122)], (5, 6.4, 6.2, 4, 0), (0.36, 0.14, 1.2)),
         ('bN', [(58.6, 77), (55.4, 85), (56.8, 93), (54.4, 100)], (3, 4, 3, 0), (0.36, 0.17, 1.1)),
         ('bF', [(69.4, 77), (72.6, 85), (71, 93), (73.4, 100)], (3, 4, 2.8, 0), (0.36, 0.15, 0.9)),
         ('bM', [(64.4, 79), (63.6, 87), (66.6, 95), (64.8, 102)], (3.6, 4, 2.6, 0), (0.36, 0.17, 1.1))]


def body(f, wear):
    mourn = wear == 'mourning'
    f.form('torso', spline(TORSO), 'knit', k=0.62)
    f.form('hem', spline(both([(64, 194), (40, 192.4), (12, 185), (12, 185), (12, 208), (12, 208), (64, 208)])), 'knit', clip='torso', group='torso', lower=0.6, k=0.5, body=[spline(TORSO)])
    # knitted ribs that run out round his belly and in again under it
    for x0, b in ((32, -11), (39, -8), (46, -5.4), (53, -2.8), (60, -0.8), (68, 0.8), (75, 2.8), (82, 5.4), (89, 8), (96, 11)):
        f.fold('torso', [(x0, 108), (x0 + b * 0.5, 130), (x0 + b, 160), (x0 + b * 0.7, 190)], w=3.4, d=0.95, lip=0.55, lw=3.0, ends=(0.12, 0.02), side=1)
    f.glow('torso', (50, 156), 30, 30, 1.0)
    f.plane('torso', [(10, 178), (40, 187), (64, 189), (90, 187), (118, 178), (118, 200), (10, 200)], -1.3, 2.4)
    f.plane('torso', [(96, 110), (112, 110), (120, 206), (92, 206), (100, 170), (98, 140)], -0.8, 3)
    # the armpits pull the wool
    f.fold('torso', [(27, 124), (33, 131), (42, 134), (52, 133)], w=7, d=1.7, lip=0.9, ends=(0.1, 0.7))
    f.fold('torso', [(25, 136), (31, 144), (38, 147)], w=6, d=1.5, lip=0.7, ends=(0.1, 0.7))
    f.fold('torso', [(101, 126), (95, 133), (87, 135)], w=6, d=1.5, lip=0.6, side=-1, ends=(0.1, 0.7))
    if 'hem' in f.masks:                                     # the ribbed hem, drawn in under the belly
        k = f.ramps['knit']
        f.ink([(12, 185.4), (30, 190.6), (48, 193.4), (64, 194), (80, 193.4), (98, 190.6), (116, 185.4)], [k[1], k[0], k[0], k[0], k[0], k[0]], on='hem')
        for i in range(21):
            x = 16 + i * 4.8
            f.ink([(x, 188 + 6.4 * (1 - ((x - 64) / 50) ** 2)), (x + (64 - x) * 0.03, 201)], k[1], on='hem', straight=True)


def sleeve(f, name, S, E, W, r, side):
    """an arm of his jersey, shoulder to elbow to wrist, with its ribbed cuff"""
    f.form(name + '.up', tube([S, ((S[0] * 2 + E[0]) / 3 + side * 1.0, (S[1] * 2 + E[1]) / 3), ((S[0] + E[0] * 2) / 3 + side * 1.2, (S[1] + E[1] * 2) / 3), E], (r[0], r[0] * 1.02, r[1], r[1])), 'knit',
           group=name, cast=((2, 1, 1.0),), cast_on='torso')


def arm_near(f, mourn):
    k = f.ramps['knit']
    if mourn:
        sleeve(f, 'armN', (23, 113), (12.6, 160), None, (11.4, 11.4), -1)
        f.form('armN.low', tube([(12.8, 156), (12.8, 172), (15.4, 188)], (11, 10, 8)), 'knit', group='armN', cast=((2, 1, 1.0),), cast_on='torso')
        folds_near(f, True)
        f.melt([(20, 96), (50, 96), (44, 119), (20, 119)])
        f.form('cuffN', tube([(14.8, 184), (16.2, 194)], (8.6, 8.2), cap=False), 'knit', cast=((1, 1, 0.8),), cast_on='torso')
        f.form('handN', spline([(9.6, 193), (22.6, 193), (25, 200), (24.6, 212), (8.6, 212), (8.2, 200)]), 'skin', k=0.8)
        return
    # the forearm comes up across him to the strap: upper arm first, then the forearm over it
    sleeve(f, 'armN', (23, 113), (12.4, 160), None, (11.4, 11.6), -1)
    f.form('armN.low', tube([(12.4, 160.6), (22, 154), (31.4, 145.8), (39.4, 138.4)], (11.4, 11.2, 9.6, 8)), 'knit', group='armN', cast=((1, 3, 1.5), (2, 5, 0.8)), cast_on='torso')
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
    sleeve(f, 'armF', (105, 113), (115.6, 158), None, (10.8, 11.2), 1)
    f.plane('armF', [(98, 104), (106, 120), (108, 160), (100, 160), (98, 130)], -0.7, 2)
    f.melt([(84, 96), (112, 96), (112, 117), (90, 117)])
    if mourn:
        f.form('armF.low', tube([(115.4, 154), (116, 170), (113.6, 188)], (10.8, 9.8, 7.8)), 'knit', group='armF', cast=((-1, 1, 1.0),), cast_on='torso')
        f.fold('armF', [(101, 158), (109, 163), (119, 162)], w=6, d=1.6, lip=0.7, ends=(0.1, 0.6))
        f.form('cuffF', tube([(114, 184), (113, 194)], (8.4, 8), cap=False), 'knit')
        f.form('handF', spline([(107, 193), (119.4, 193), (121, 200), (120, 212), (105, 212), (105, 200)]), 'skin', k=0.8, lower=0.4)
    f.fold('armF', [(97, 124), (103, 131), (112, 133)], w=6, d=1.5, lip=0.7, ends=(0.1, 0.7))
    f.fold('armF', [(102, 142), (110, 147), (119, 146)], w=6, d=1.6, lip=0.7, ends=(0.1, 0.6))


def creel(f):
    """the creel at his far hip: the strap from his near shoulder, the lid, the basket, the fish's tail"""
    f.form('strap', tube([(30, 90), (38.6, 111), (47.4, 133), (56, 156), (63.4, 180)], (3.4, 3.5, 3.5, 3.5, 3.5)), 'strap', k=0.45, clip='torso', cast=((1, 1, 1.2), (2, 3, 0.7)), cast_on='torso')
    st = RAMPS['strap']
    for (ax, ay), (bx, by) in (((33, 97), (39, 111.6)), ((58.4, 162.4), (62.6, 175))):       # stitches along both edges
        for n in range(6):
            t = n / 6
            x, y = ax + (bx - ax) * t, ay + (by - ay) * t
            f.ink([(x - 1.7, y + 0.8), (x - 1.4, y + 1.6)], st[4], on='strap', straight=True)
    f.form('buckle', spline([(50, 150.4), (50, 150.4), (57.2, 147.4), (57.2, 147.4), (60.4, 155), (60.4, 155), (53.2, 158), (53.2, 158)]), 'brass', k=0.5, cast=((1, 1, 1.2),), cast_on=['strap', 'torso'])
    f.form('tongue', spline([(52.6, 151.8), (52.6, 151.8), (56.2, 150.2), (56.2, 150.2), (57.8, 153.8), (57.8, 153.8), (54.2, 155.4), (54.2, 155.4)]), 'strap', k=0.4, lower=0.6)
    f.form('basket', spline([(62, 184), (62, 184), (64, 194), (66, 210), (66, 210), (112, 210), (112, 210), (115.4, 194), (116.6, 182), (116.6, 182), (90, 188)]), 'wicker', k=0.7, cast=((-2, 1, 1.0),), cast_on='torso')
    f.form('lid', spline([(60.4, 178.6), (66, 174), (80, 171.4), (98, 170.8), (112, 173), (118.4, 177.6), (117, 183.6), (104, 187), (88, 188), (72, 187), (61.6, 184)]), 'wicker', k=0.5, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='basket')
    # the dark mouth of the creel, and out of it the tail of a pond carp: the wrist of the tail with its scales, the fin with its rays
    f.form('mouthc', oval((74, 177.6), 8.6, 3.4), 'strap', k=0.2, lower=2.4, group='lid')
    on = dict(cast=((2, 1, 1.4), (3, 3, 0.7)), cast_on=['torso', 'lid', 'strap', 'mouthc'])
    f.form('fin', spline([(70.4, 162), (65.6, 156), (60.4, 146), (60.4, 146), (68.6, 147), (75.4, 152.6), (75.4, 152.6), (81.6, 145), (89.6, 141.4), (89.6, 141.4), (87.4, 152), (80.4, 162)]), 'fish', k=0.5, lower=0.5, group='fish', **on)
    f.form('tail', spline([(70, 160), (75, 157.6), (80.6, 160), (80, 166), (81.4, 172), (81, 178.4), (67.6, 178.4), (67.6, 172), (69.8, 166)]), 'fish', k=0.8, group='fish', **on)
    fr = RAMPS['fish']
    for a, b in (((71.4, 160), (63, 148.6)), ((73, 158.6), (67.4, 149.4)), ((74.6, 158), (72.4, 152)), ((76.6, 158), (79, 151)), ((78, 159), (84.4, 146.6)), ((79.6, 160.6), (87.6, 145.4))):
        f.ink([a, b], [fr[1], fr[1], fr[2]], on='fin', straight=True)
    f.px('163 71 1-1-1-1\n165 72 1-1-1\n167 71 1-1-1-1\n169 70 1-1-1-1-1\n171 69 1-1-1-1-1\n164 71 4-4\n166 70 4-4\n168 70 4-4\n170 69 4-4-4', {'1': fr[1], '4': fr[4]}, on='tail')
    X, Y = f.X, f.Y
    import numpy as np
    sag = 5.0 * (1 - ((X - 90) / 28) ** 2)
    r = np.floor((Y - sag) / 4)
    u, v = ((X + 3.5 * (r % 2)) % 7) / 7, ((Y - sag) % 4) / 4
    w = f.where('basket')
    f.val[w] += (0.9 * np.sin(np.pi * u) - 0.9 * (v > 0.74) - 0.5 * (u < 0.15))[w]
    w = f.where('lid')
    f.val[w] += (0.45 * np.sin(np.pi * u) - 0.6 * (((Y - sag * 0.4) % 3) > 2))[w]
    f.fold('lid', [(61, 183), (74, 186), (90, 186.8), (106, 185.6), (117.4, 182)], w=2.6, d=1.2, lip=1.0, ends=(0.02, 0.02))


def fist(f):
    """his near fist round the strap: the back of the hand, four fingers of their own lengths over it, the thumb up along it"""
    f.form('hand', spline([(38.4, 135.6), (39.4, 129.4), (43, 124.4), (48, 121.8), (52, 124), (56, 131.6), (56.4, 137), (52.6, 140.4), (46.6, 143)]), 'skin', k=0.7, group='hand',
           cast=((1, 2, 1.4), (2, 4, 0.7)), cast_on=['torso', 'strap'])
    kn = dict(group='hand', cast=((0, 1, 1.0),), cast_on='hand')
    for i, (p, w) in enumerate((([(54, 138), (57.4, 136.8), (60.4, 136.4)], (2.4, 2.4, 1.8)), ([(52.8, 134), (57, 132.2), (60.6, 131.4)], (2.7, 2.8, 2.1)),
                                ([(51, 129.4), (55.6, 127.2), (59.6, 126.2)], (2.8, 2.9, 2.2)), ([(49, 125), (53, 122.8), (56.4, 121.8)], (2.7, 2.8, 2.1)))):
        f.form('hand.f%d' % i, tube(p, w), 'skin', k=0.9, group='f%d' % i if i else 'f0', inner='#7d4a40', cast=((1, 1, 1.0),), cast_on=['torso', 'strap', 'hand'])
    f.form('hand.thumb', tube([(42.8, 128), (45.4, 121.8), (50, 118.8), (55, 120)], (3.2, 3.1, 2.8, 2.2)), 'skin', k=0.9, group='thumb', inner='#7d4a40', cast=((1, 1, 1.2),), cast_on=['torso', 'strap', 'hand'])
    f.plane('hand', [(56.4, 119), (62, 119), (65, 139), (59, 139)], -1.1, 0.7)
    f.px("""
    118 53 55                 | his nail
    125 52 55                 | a light on each knuckle
    128 51 55
    133 53 55
    137 54 4
    """, PAL, on='hand')


def far_hand(f):
    f.at = (5, 0)
    _far_hand(f)
    f.at = (0, 0)


def _far_hand(f):
    """his far hand flat on the lid: the forearm comes forward to it"""
    f.form('armF.low', tube([(110.4, 159.6), (106, 166.4), (99.4, 171.6)], (10.8, 9.4, 7.8)), 'knit', group='armF', cast=((-1, 2, 1.4), (0, 4, 0.8)), cast_on=['torso', 'lid', 'basket', 'tail'])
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
    dn = F.drop(face)
    under = dict(cast=((1, 2, 1.5), (2, 5, 1.0)), cast_on=['torso', 'strap', 'armN', 'armF'])
    f.form('nape', spline(both([(64, 34), (46, 34), (40, 40), (38.6, 50), (41, 62), (64, 66)])), 'white', k=0.3, lower=2.4, group='beard')
    for n, p, w, li in SIDF[:1] + SIDE[:1]:
        f.lock(n, p, w, 'white', light=li, lower=0.8 if n[0] == 't' else 0, cast=((1, 1, 1.0),), cast_on=['nape', 's1', 't1'])
    f.at = (0, dn)
    f.form('beard', spline(both([(64, 70), (45, 60), (42, 74), (46, 90), (56, 103), (64, 108)])), 'white', k=0.3, lower=2.2, group='beard', **under)
    f.at = (0, 0)
    F.bare(f, H, face, skull=False, cast_on=['nape', 'beard'])
    f.at = (0, dn)
    for n, p, ww, li in BEARD:
        f.lock(n, p, ww, 'white', light=li, root=0.5, tip=0.5, cast=((1, 1, 1.5), (2, 3, 0.8)), cast_on=['torso', 'strap', 'beard', 'face'] + [q[0] for q in BEARD])
    f.at = (0, 0)
    F.eyes(f, H, H['moods'].get(face, face), PAL)
    F.marks(f, H, face, RAMPS['skin'])
    F.mouth(f, H, face, PAL, ['face', 'bC', 'bN', 'bF', 'bM', 'bL3', 'bR3'])
    F.stache(f, H, face, [q[0] for q in BEARD])
    F.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    F.brows(f, H, face)
    for n, p, w, li in SIDF[1:] + SIDE[1:]:
        f.lock(n, p, w, 'white', light=li, lower=0.6 if n[0] == 't' else 0, cast=((1, 1, 1.0),), cast_on=['face', 'earN', 'earF'])


def cap(f):
    f.sq = (37, 0.78)
    f.form('cap', spline(CAP), 'cap', k=0.85)
    for x0, x1, x2 in ((56, 46.6, 42.6), (58.6, 52.6, 49.8), (62, 59.6, 58.6), (66, 68.4, 69.4), (69.4, 75.4, 78.2), (72, 81.4, 85.4)):
        f.fold('cap', [(x0, 3.4), (x1, 14), (x2, 31)], w=4.4, d=1.5, lip=0.9, lw=3.6, ends=(0.25, 0.02))
        f.ink([(x0 * 0.3 + x1 * 0.7, 10.6), ((x1 + x2) / 2 + (0.8 if x0 > 64 else -0.8), 22), (x2, 31)], [f.ramps['cap'][1], f.ramps['cap'][0], f.ramps['cap'][0]], on='cap')
    f.sq = None
    f.form('band', spline(BAND), 'cap', k=1.0, cast=((0, 1, 1.4), (1, 2, 1.0)), cast_on=['face', 'earN', 'earF', 's1', 's2', 's3', 't1', 't2', 't3', 'browN', 'browF'])
    for i in range(9):
        x = 41 + i * 5.75
        t = 1 - ((x - 64) / 27) ** 2
        f.fold('band', [(x, 25.2 + 4.4 * t), (x, 32 + 3 * t), (x + (64 - x) * 0.02, 37 + 3.6 * t)], w=3.2, d=1.3, lip=0.8, lw=2.6, ends=(0.06, 0.06))
        f.ink([(x, 26.6 + 4.2 * t), (x + (64 - x) * 0.02, 35.4 + 3.4 * t)], f.ramps['cap'][0 if x > 50 else 1], on='band', straight=True)


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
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
    f.at = (0, -2 + F.ride(face))
    cap(f)
    return f


MEASURES = """measure                              his     the table (men; old man)
face width at the eyes, skin         37      33 to 36.5; 36
eyes, both alike, width x height     11 x 5  8 to 12 x 4 to 6
iris width                           5       5 to 6
chin (under his beard) to cap        77      62 to 75; 72 under a hat
mouth width                          12      12 to 14
shoulders, deltoid to deltoid        97      96 to 100; 89
shoulders with sleeves               127     105 to 121; 100 (he is stout)
upper arm, sleeve                    23      22 to 25"""

WHO = ('An old man of about seventy, stout and merry: he keeps the bait shop and fishes the pond, tells tall tales about fish '
            'and goes quiet when somebody asks about the pond itself.')
HEADBOX = (24, 0, 100, 124)

if __name__ == '__main__':
    M.cli(globals())
