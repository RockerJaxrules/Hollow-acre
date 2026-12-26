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
import bust_gent as G  # noqa: E402
from bust_face import both  # noqa: E402
from bust_men import tube, spline, oval  # noqa: E402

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
STANCE = dict(lean=3.2, slope=-2.2, sway=-1.0, turn=1.0)
H = dict(face=[(64, 33), (52, 34), (44, 39.4), (42.2, 49), (41.8, 60), (43.6, 70.4), (49.6, 79.4), (58, 84.6), (64, 85.4)],
         skull=[(64, 21), (54.4, 22), (46.6, 26), (41.6, 33), (40.2, 42), (41.6, 52), (50, 59), (64, 61)],
         ear=[(43.8, 47), (40, 45.6), (36.8, 47.4), (35.8, 51.6), (37, 57.4), (39.6, 61), (43.8, 60.6)],
         ey=54, ex=47, chin=84, lid='open', moods={}, my=74, mw=6.4, smile=1.6,
         nose=dict(top=50, base=66.4, bridge=3.0, wing=7.2, ball=5.6, tip=0.8, red=True),
         brow=dict(pts=[(60, 46.4), (53.6, 42.6), (44.4, 46)], w=(1.8, 3.2, 0.6), mat='white', light=(0.4, 0.4, 1.6), far=(0.4, 0.4, 1.0), inner='#4e4a56'),
         stache=dict(pts=[(65.6, 68.4), (57.6, 70.2), (49.6, 74), (42, 68.4)], w=(2.2, 4.8, 3.6, 0), mat='white', light=(0.45, 0.2, 1.0), far=(0.4, 0.17, 0.6)),
         flush=[(46, 60), (51, 58.6), (57, 60), (58.4, 66), (51, 70.6), (46, 68.6)],
         marks=[([(47.6, 57), (45.6, 58.6)], (1,), None), ([(47, 54.6), (45, 54.6)], (1,), None), ([(47.6, 52), (45.8, 50.8)], (1,), None),
                ([(57.4, 65), (54, 67.6), (52.8, 71)], (2, 1, 1), None)],
         mouths0='round', build=1.12, torso=TORSO, neck=[(64, 76), (54, 76), (53, 94), (57, 102), (64, 105)],
         arms=[[([(23, 113), (16.4, 129), (12.4, 145), (12.4, 160)], (11.4, 11.8, 11.6, 11.6)), ([(12.6, 160.6), (22, 154), (31, 146), (40, 137.6)], (11.6, 11.2, 9.6, 7.6))],
               [([(105, 113), (111.6, 129), (115.6, 145), (115.4, 159)], (11, 11.4, 11.4, 11.2)), ([(115.6, 159), (113, 168), (107, 176), (99.6, 182)], (11, 10.4, 9, 7.8))]],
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


SK0 = '#7d4a40'


def body(f, wear):
    mourn = wear == 'mourning'
    f.form('torso', spline(TORSO), 'knit', k=0.62)
    f.form('hem', spline(both([(64, 194), (40, 192.4), (12, 185), (12, 185), (12, 208), (12, 208), (64, 208)])), 'knit', clip='torso', group='torso', lower=0.6, k=0.5, body=[spline(TORSO)])
    # broad knitted ribs that run out round his belly and in again under it
    for x0, b in () if mourn else ((34, -10), (44, -6.4), (54, -2.6), (64, 0.4), (74, 3), (84, 6.4), (94, 10)):
        f.wedge('torso', [(x0, 104), (x0 + b * 0.5, 130), (x0 + b, 160), (x0 + b * 0.7, 192)], (0.4, 0.9, 1.0, 0.8), 0.9, 0.3)
    f.glow('torso', (48, 154), 28, 28, 0.6)
    f.plane('torso', [(10, 178), (40, 187), (64, 189), (90, 187), (118, 178), (118, 200), (10, 200)], -1.1, 2.4)
    f.plane('torso', [(96, 110), (112, 110), (120, 206), (92, 206), (102, 170), (98, 140)], -0.8, 3)
    f.creases('torso', [([(24, 122), (33, 131), (46, 134)], (3.0, 2.2, 0), 1.2), ([(104, 124), (95, 132), (84, 134)], (2.8, 2.0, 0), 1.1)])
    if 'hem' in f.masks and not mourn:                                     # the ribbed hem, drawn in under the belly
        k = f.ramps['knit']
        f.ink([(12, 185.4), (30, 190.6), (48, 193.4), (64, 194), (80, 193.4), (98, 190.6), (116, 185.4)], [k[1], k[0], k[0], k[0], k[0], k[0]], on='hem')
        for i in range(21):
            x = 16 + i * 4.8
            f.ink([(x, 188 + 6.4 * (1 - ((x - 64) / 50) ** 2)), (x + (64 - x) * 0.03, 201)], k[1], on='hem', straight=True)


SN, SF = (23.4, 112), (104.6, 112)
ON = ['torso', 'hem', 'strap']


def cuff(f, name, W, u, k):
    """the ribbed cuff: five typed ribs along the arm"""
    for q in (-5.4, -2.7, 0, 2.7, 5.4):
        a = (W[0] - u[0] * 6 - u[1] * q, W[1] - u[1] * 6 + u[0] * q)
        f.ink([a, (a[0] + u[0] * 5.4, a[1] + u[1] * 5.4)], k[1], on=[name + '.cuff', name + '.cuff2'], straight=True)


def arm_near(f, mourn):
    if mourn:                                                # both hands are in the pockets of his old sea coat
        G.sleeve(f, 'armN', SN, (12.6, 156), (35, 183), -1, 'knit', (12, 11.4, 10.8, 9.8, 8.2), on=ON, k=0.6)
        G.pocket(f, 'armN', [(24, 179), (37, 175), (50, 169)], 'knit', ['torso'], TORSO)
        f.melt([(14, 94), (50, 94), (42, 106), (32, 113), (12, 113)])
        return
    m = G.sleeve(f, 'armN', SN, (13.6, 157), (39.4, 138.6), -1, 'knit', (12, 11.4, 11, 9.8, 8), on=ON, cuff=(6, 'knit'))
    cuff(f, 'armN', m['W'], m['u2'], f.ramps['knit'])
    f.melt([(14, 94), (50, 94), (42, 106), (32, 113), (12, 113)])


def arm_far(f, mourn):
    if mourn:
        G.sleeve(f, 'armF', SF, (114.8, 155), (92, 183), 1, 'knit', (11.6, 11, 10.4, 9.6, 8), on=ON, lower=0.45, k=0.6)
        G.pocket(f, 'armF', [(78, 170), (91, 176), (104, 180)], 'knit', ['torso'], TORSO)
    f.melt([(80, 94), (114, 94), (116, 112), (98, 113), (88, 106)])


def coat(f):
    """the black clothes: an old sea coat, broad collar, brass buttons done up over his belly"""
    c, B = f.ramps['knit'], [spline(TORSO)]
    f.creases('torso', [([(70, 150), (52, 155), (34, 153)], (2.2, 1.8, 0), 1.0), ([(70, 176), (54, 180), (36, 178)], (2.0, 1.6, 0), 1.0), ([(74, 162), (88, 166), (100, 163)], (1.8, 1.4, 0), 0.9)])
    f.ink([(71, 116), (73, 150), (72, 199)], c[0], on='torso')
    f.ink([(72.4, 118), (74.4, 150), (73.4, 199)], c[3], on='torso')
    for n, q, low in (('F', [(78, 86), (90, 90), (98, 99), (94, 111), (74, 122), (74, 122), (72, 108)], 0.3), ('N', [(50, 86), (38, 90), (29, 99), (33, 112), (66, 124), (66, 124), (60, 106)], -0.25)):
        f.form('lap' + n, spline(q), 'knit', k=0.5, lower=low, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on='torso')
    for y in (134, 152, 170):
        f.form('bb%d' % y, oval((65, y), 2.5, 2.5), 'brass', k=0.9, lower=0.4, cast=((1, 1, 1.2),), cast_on='torso')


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
    """his near fist closed round the strap"""
    G.hand(f, 'fist', -1, (40.6, 137.4), -20, 1.2, name='hand', on=['torso', 'strap', 'armN', 'armN.cuff'], cut=SK0)
    G.recuff(f, 'armN', -0.1)


def far_hand(f):
    """his far hand lies on the lid"""
    on = ['lid', 'basket', 'tail', 'torso', 'fin']
    m = G.sleeve(f, 'armF', SF, (114.8, 155), (100, 177), 1, 'knit', (11.6, 11, 10.8, 9.8, 7.8), on=on, lower=0.4, cuff=(6, 'knit'))
    f.melt([(80, 94), (114, 94), (116, 112), (98, 113), (88, 106)])
    G.hand(f, 'curl', 1, (99.6, 178), -8, 1.1, on=on, cut=SK0, lower=0.15)
    G.recuff(f, 'armF', 0.35)
    cuff(f, 'armF', m['W'], m['u2'], f.ramps['knit'])


# a great white beard: one mass, rounder than any, five blunt waves at its edge
WHITE = [(43, 52), (38.6, 60), (36.6, 70), (37.4, 80), (34.6, 87), (34.6, 87), (41, 90), (42.6, 97), (42.6, 97), (49.4, 97.4), (54.6, 104), (54.6, 104), (60, 102.4), (65, 111), (65, 111), (69.6, 103), (76, 105), (76, 105), (79.4, 97.6), (87, 96),
         (87, 96), (87.4, 89), (93.4, 85), (93.4, 85), (91, 78), (91.4, 69), (89.4, 60), (85, 52), (84.4, 61), (80, 67), (72, 68.6), (64, 69), (56, 68.6), (48, 67), (43.6, 61)]


def head(f, face, mourn):
    dn = F.drop(face)
    f.form('nape', spline(both([(64, 34), (46, 33), (38, 40), (36.6, 51), (40, 62), (64, 66)])), 'white', k=0.3, lower=2.2, group='hair')
    F.bare(f, H, face, skull=mourn, cast_on=['nape', 'torso'])
    f.at = (0, dn)
    f.mass('beard', WHITE, mat='white', on=['face', 'torso', 'strap', 'armN', 'armF', 'lapN', 'lapF'])
    f.creases('beard', [([(53, 103), (54.6, 94), (51, 83)], (2.0, 1.8, 0), 1.3), ([(61, 104), (60.4, 95), (61.6, 86)], (1.6, 1.5, 0), 1.0), ([(77, 104), (77, 95), (79.6, 84)], (2.0, 1.7, 0), 1.4), ([(42, 95), (44, 86), (43, 76)], (1.8, 1.5, 0), 1.2),
                        ([(87.6, 94), (86, 86), (87, 76)], (1.8, 1.4, 0), 1.2), ([(41, 64), (41.6, 74), (45.4, 84)], (0, 2.4, 0), -0.8), ([(66, 88), (66.4, 97), (65.4, 106)], (0, 2.0, 0), -0.7)])
    f.at = (0, 0)
    f.turn = STANCE['turn']
    G.features(f, H, face, PAL, RAMPS['skin'])
    f.at = (f.turn, 0)
    G.under(f, H, face, PAL, ['face', 'beard'])
    G.stache(f, H, face)
    F.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    F.brows(f, H, face)
    f.at = (0, 0)
    on = ['face', 'earN', 'earF', 'skull']
    f.mass('hF', [(82, 34), (90, 34.6), (95, 42), (94, 51), (97, 58), (97, 58), (90.4, 59), (86.6, 64), (86.6, 64), (85, 54), (84, 44)], mat='white', lower=0.6, on=on)
    f.mass('hN', [(46, 34), (38, 34.6), (33, 42), (34, 51), (30.4, 58.4), (30.4, 58.4), (37.4, 59.4), (41, 65), (41, 65), (43, 54), (44, 44)], mat='white', on=on)
    f.creases('hN', [([(37, 58), (38, 50), (42, 41)], (1.6, 1.4, 0), 1.2)])
    f.creases('hF', [([(91, 58), (89.6, 50), (86.4, 41)], (1.6, 1.4, 0), 1.2)])


KCAP = [(39, 36), (38, 27), (41, 18), (48, 11.4), (58, 8), (69, 8), (80, 11.4), (87, 18), (90, 27), (89, 36), (64, 40)]
KBAND = [(36.4, 30), (50, 33), (64, 34), (78, 33), (91.6, 30), (91.6, 30), (92.6, 36), (91, 42), (91, 42), (78, 44.6), (64, 45.4), (50, 44.6), (37, 42), (37, 42), (35.4, 36)]


def cap(f):
    """his knitted cap, a turned-up band of broad ribs, the crown soft and a little to one side"""
    k = f.ramps['cap']
    f.form('cap', spline(KCAP), 'cap', k=0.6)
    for q in ([(58, 9), (49, 17), (45, 31)], [(62, 8.6), (58.6, 18), (57.6, 32)], [(67, 8.6), (71, 18), (72, 32)], [(71, 9), (80, 17), (84, 31)]):
        f.wedge('cap', q, (0.3, 1.1, 0.8), 1.1)
    f.wedge('cap', [(55, 12), (46.6, 19), (43, 28)], (0, 2.2, 0), -0.9)
    f.form('band', spline(KBAND), 'cap', k=0.7, group='band', cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['face', 'earN', 'earF', 'hN', 'hF', 'browN', 'browF'])
    for i in range(10):
        x = 40.6 + i * 5.2
        t = 1 - ((x - 64) / 27) ** 2
        f.ink([(x, 31.6 + 2.6 * t), (x + (64 - x) * 0.02, 41 + 3 * t)], k[1], on='band', straight=True)


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    f.cloth = 'stiff' if mourn else 'knit'
    f.matt = {'knit': (0.5, 0.4) if mourn else (1.0, 0.5), 'white': (1.6, 0.6), 'cap': (1.2, 0.6)}
    f.slope, f.sway = STANCE['slope'], STANCE['sway']
    body(f, wear)
    if mourn:
        coat(f)
    arm_far(f, mourn)
    if not mourn:
        creel(f)
        far_hand(f)
    arm_near(f, mourn)
    if not mourn:
        fist(f)
    f.slope, f.lean = 0.0, STANCE['lean']
    head(f, face, mourn)
    if not mourn:
        f.at = (0, -3)
        cap(f)
        f.at = (0, 0)
    f.lean = 0.0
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
