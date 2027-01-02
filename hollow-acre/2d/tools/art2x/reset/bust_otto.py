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
import bust_hands as N  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_face import both  # noqa: E402
from bust_men import tube, spline, oval  # noqa: E402

PID, NAME = 'otto', 'Otto Lindqvist'
SAYS = '\u201cThat\u2019s not a big fish. That\u2019s a big fish\u2019s nephew.\u201d'
RAMPS = {
    'skin': ['#6f3f3a', '#a5675a', '#cb8f79', '#e3b497', '#f0cfb1', '#fce6cf'],
    'flush': ['#6f3030', '#a44a45', '#cc6f60', '#e0907b', '#edae95', '#facdb6'],
    'white': ['#4e4a56', '#7b7786', '#a5a1ad', '#cecaca', '#ede7df', '#fffaf0'],
    'knit': ['#3f2018', '#643a20', '#875528', '#a87334', '#c49048', '#dfb574'],
    'cap': ['#5c4a1c', '#988030', '#ccb242', '#ecd160', '#f9e88e', '#fff6c8'],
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
BLACK = {'knit': ['#121017', '#1d1a22', '#2a2830', '#3a3942', '#4e4e58', '#6b6b78'], 'cap': ['#17171d', '#2a2a32', '#3f3f49', '#565661', '#70707c', '#8f8f9b'],
         'navy': ['#0f0e14', '#19171f', '#24222b', '#322f3a', '#444250']}
PAL = {'b': '#43241f', 'k': '#141a2a', 'i': '#26456a', 'j': '#4780b0', 'J': '#8cc4e6', 'u': '#3a1518', 'w': '#dcdcd8', 'W': '#ffffff', 'q': '#aeb0b8',
       '0': '#6f3f3a', '1': '#a5675a', '2': '#cb8f79', '3': '#e3b497', '4': '#f0cfb1', '5': '#fce6cf', '6': '#fff6e6',
       'm': '#5b2522', 'l': '#b0605a', 'L': '#d08b7e', 't': '#f3ece0', 'g': '#8a3f3f'}

# ---- his shapes (px of the cell) ---------------------------------------------------------------------------------------------
TORSO = both([(64, 88), (50, 88), (40, 93.4), (30, 98.4), (19.6, 105), (16, 115), (16.6, 128), (14.6, 142), (11, 156), (9.6, 170), (11, 182), (15, 192), (17, 208), (17, 208)])
CAP = both([(64, 2.6), (54, 3.4), (45.6, 7.4), (40.4, 14), (38, 23), (38.4, 32), (50, 36), (64, 37)])
BAND = both([(64, 30), (49, 28.6), (36.8, 25), (36.8, 25), (36, 31), (37.4, 37), (37.4, 37), (50, 40), (64, 41)])
STANCE = dict(lean=2.4, slope=2.0, sway=-1.0, turn=1.0)
H = dict(typed=True, brows=T.BROWS, look=2, cock=2.4, face=[(64, 33), (52, 34), (44, 39.4), (42.2, 49), (41.8, 60), (43.6, 70.4), (49.6, 79.4), (58, 84.6), (64, 85.4)],
         skull=[(64, 21), (54.4, 22), (46.6, 26), (41.6, 33), (40.2, 42), (41.6, 52), (50, 59), (64, 61)],
         ear=[(44.6, 48), (41.8, 46), (39, 47.4), (38, 51.6), (39, 57), (41.4, 60), (44.4, 59)],
         ey=54, ex=48, peak=1.6, play=1.1, earmat='skin', earin=0.6, earjoin=True, chin=84, lid='open', moods={}, my=74, mw=6.4, smile=1.6,
         nose=dict(top=50, base=66.4, bridge=3.0, wing=7.2, ball=5.6, tip=0.8, red=True),
         brow=dict(pts=[(60, 46.4), (53.6, 42.6), (44.4, 46)], w=(1.8, 3.2, 0.6), mat='white', light=(0.4, 0.4, 1.6), far=(0.4, 0.4, 1.0), inner='#4e4a56'),
         stache=dict(pts=[(65.6, 68.4), (57.6, 70.2), (49.6, 74), (42, 68.4)], w=(2.2, 4.8, 3.6, 0), mat='white', light=(0.45, 0.2, 1.0), far=(0.4, 0.17, 0.6)),
         flush=[(46, 60), (51, 58.6), (57, 60), (58.4, 66), (51, 70.6), (46, 68.6)],
         marks=[([(47.6, 57), (45.6, 58.6)], (1,), None), ([(47, 54.6), (45, 54.6)], (1,), None), ([(47.6, 52), (45.8, 50.8)], (1,), None),
                ([(57.4, 65), (54, 67.6), (52.8, 71)], (2, 1, 1), None)],
         mouths0='round', mouths='beard8', build=1.12, torso=TORSO, neck=[(64, 76), (54, 76), (53, 94), (57, 102), (64, 105)],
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


T.mouths(G, 'beard8', 'bearded', 'beard')


def body(f, wear):
    mourn = wear == 'mourning'
    f.form('torso', spline(TORSO), 'knit', k=0.62)
    f.form('hem', spline(both([(64, 194), (40, 192.4), (12, 185), (12, 185), (12, 208), (12, 208), (64, 208)])), 'knit', clip='torso', group='torso', lower=0.6, k=0.5, body=[spline(TORSO)])
    # broad knitted ribs that run out round his belly and in again under it
    if not mourn:
        for q in ([(14, 172), (40, 183), (64, 186), (90, 183), (112, 172), (112, 184), (64, 196), (14, 184)], [(24, 116), (40, 126), (50, 136), (36, 138), (22, 130)], [(84, 128), (104, 118), (106, 136), (88, 140)], [(52, 92), (76, 92), (84, 104), (64, 118), (46, 104)]):
            pass                                             # ribs only: small stitches read as bark
        K.ribs(f, 'torso', [[(64 + (x - 64) * 0.80, 92), (64 + (x - 64) * 0.98, 120), (64 + (x - 64) * 1.12, 152), (64 + (x - 64) * 1.06, 176), (64 + (x - 64) * 0.94, 194)] for x in range(22, 108, 7)])      # a ribbed jumper, the ribs run out over his belly
    f.glow('torso', (46, 150), 24, 26, 1.0)                                # his belly
    f.creases('torso', [([(26, 176), (44, 184), (66, 186), (86, 182)], (0, 2.4, 2.4, 0), 1.1)] if not mourn else [])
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


def arm_ribs(f, name, m):
    """the ribs go on down both parts of his sleeve"""
    S, E, W_, n1, n2 = (m[k] for k in ('S', 'E', 'W', 'n1', 'n2'))
    K.ribs(f, name, [[tuple(S + n1 * o), tuple(E - m['u1'] * 9 + n1 * o)] for o in (-5, 1, 7)] + [[tuple(E + m['u2'] * 7 + n2 * o), tuple(W_ - m['u2'] * 6 + n2 * o * 0.8)] for o in (-4, 2)], 0.8)


def arm_far(f, mourn, turn):                                 # the arm on the left: he stands turned to the left of the picture
    SN_ = turn(*SN, 0)
    if mourn:                                                # both hands are in the pockets of his old sea coat
        G.sleeve(f, 'armN', SN_, (17, 151), (34, 180), -1, 'knit', (11, 10.5, 9.9, 9, 7.6), on=ON, k=0.6)
        G.pocket(f, 'armN', [(23, 176.6), (35, 173), (47, 167)], 'knit', ['torso'], TORSO)
        f.melt([(14, 94), (50, 94), (42, 106), (32, 113), (12, 113)])
        return
    m = G.sleeve(f, 'armN', SN_, (14.6, 155), (34.6, 145), -1, 'knit', (11, 10.5, 10.1, 9.1, 7.5), on=ON, cuff=(6, 'knit'))
    cuff(f, 'armN', m['W'], m['u2'], f.ramps['knit'])
    arm_ribs(f, 'armN', m)
    f.melt([(14, 94), (50, 94), (42, 106), (32, 113), (12, 113)])


def arm_near(f, mourn, turn):
    if mourn:
        G.sleeve(f, 'armF', turn(*SF, 0), (114, 156), (95, 177.6), 1, 'knit', (12.9, 12.2, 11.4, 10.4, 8.2), on=ON, lower=0.45, k=0.6, cuff=(6, 'knit'))
        on = ON + ['armN', 'bb170', 'bb152']
        # his knitted cap, the same he wears by day, in grey wool: held to his belly by its band
        f.at = (-3, 0)
        f.form('ccr', spline([(55.6, 183), (55, 173), (59.6, 165.6), (68, 162), (77, 164), (83, 171), (84.4, 182), (70, 185)]), 'cap', k=0.5, cast=((1, 1, 1.4), (2, 3, 0.9)), cast_on=on)
        for q in ([(66, 163), (60.4, 171), (59, 182)], [(69, 162.4), (67.4, 171), (67.6, 183)], [(71.6, 162.6), (75, 171), (76.4, 182)]):
            f.wedge('ccr', q, (0.3, 1.0, 0.8), 1.1)
        f.form('ccb', spline([(53.4, 180.6), (53.4, 180.6), (62, 182.8), (70, 183.4), (78, 182.6), (86, 180), (86, 180), (86.6, 189), (86.6, 189), (78, 191.8), (70, 192.6), (61, 192), (53.6, 189.6), (53.6, 189.6)]), 'cap', k=0.6, lower=-0.2, cast=((0, 1, 1.4), (0, 2, 0.8), (0, -1, 1.0)), cast_on=on + ['ccr'])
        for i in range(8):
            f.ink([(56 + i * 4, 183 + 1.2 * (1 - ((i - 3.5) / 4) ** 2)), (56.2 + i * 4, 190 + 1.2 * (1 - ((i - 3.5) / 4) ** 2))], f.ramps['cap'][1], on='ccb', straight=True)
        f.at = (0, 0)
        on = on + ['ccr', 'ccb']
        K.slab(f, 'handF', [(98, 172), (92, 171), (86, 172.6), (81.6, 177), (81, 184), (84, 190), (90, 191), (97, 186), (101, 179)], on=on, cut=SK0)
        K.fingers(f, 'handF', [[(86, 188.6), (78, 189), (74.6, 188.6)], [(86, 185), (75.6, 185), (72, 184.4)], [(86, 181), (75.4, 180.4), (71.8, 179.6)], [(86, 177), (77, 175.8), (73.6, 175)]], (2.3, 2.5, 2.3), (0, -0.6), on=on, cut=SK0)
        K.fin(f, 'handF.t', [(92.6, 174.6), (86.4, 169.4), (80, 167.6)], (3.4, 3.1, 2.6), (0, 0), on=on + ['handF'], cut=SK0, root=4.4)
        G.recuff(f, 'armF', 0.4)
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


def creel(f, turn):
    """the creel at his far hip: the strap from his near shoulder, the lid, the basket, the fish's tail"""
    f.build = turn
    f.form('strap', tube([(54, 90), (51.6, 108), (50, 126), (50.6, 144), (57.4, 160), (66, 174), (71, 186)], (3.4, 3.4, 3.5, 3.5, 3.5, 3.5, 3.5)), 'strap', k=0.45, clip='torso', cast=((1, 1, 1.2), (2, 3, 0.7)), cast_on='torso')
    st = RAMPS['strap']
    for (ax, ay), (bx, by) in ():       # stitches along both edges
        for n in range(6):
            t = n / 6
            x, y = ax + (bx - ax) * t, ay + (by - ay) * t
            f.ink([(x - 1.7, y + 0.8), (x - 1.4, y + 1.6)], st[4], on='strap', straight=True)
    f.build, at = None, f.at
    f.at = (at[0] + 2.4, at[1] - 0.6)
    f.form('buckle', spline([(45.6, 161.4), (45.6, 161.4), (52.8, 158), (52.8, 158), (56.4, 165.6), (56.4, 165.6), (49.2, 169), (49.2, 169)]), 'brass', k=0.5, cast=((1, 1, 1.2),), cast_on=['strap', 'torso'])
    f.form('tongue', spline([(48.4, 162.6), (48.4, 162.6), (52, 160.9), (52, 160.9), (53.8, 164.4), (53.8, 164.4), (50.2, 166.1), (50.2, 166.1)]), 'strap', k=0.4, lower=0.6)
    f.at = at
    f.form('basket', spline([(62, 184), (62, 184), (64, 194), (66, 210), (66, 210), (112, 210), (112, 210), (115.4, 194), (116.6, 182), (116.6, 182), (90, 188)]), 'wicker', k=0.7, cast=((-2, 1, 1.0),), cast_on='torso')
    f.form('lid', spline([(60.4, 178.6), (66, 174), (80, 171.4), (98, 170.8), (112, 173), (118.4, 177.6), (117, 183.6), (104, 187), (88, 188), (72, 187), (61.6, 184)]), 'wicker', k=0.5, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='basket')
    # the dark mouth of the creel, and out of it the tail of a pond carp: the wrist of the tail with its scales, the fin with its rays
    f.at = (0, 5)
    f.form('mouthc', oval((74, 174.6), 11, 4.4), 'strap', k=0.2, lower=2.4, group='lid')
    on = dict(cast=((2, 1, 1.4), (3, 3, 0.7)), cast_on=['torso', 'lid', 'strap', 'mouthc'])
    f.form('fin', spline([(70.4, 162), (65.6, 156), (60.4, 146), (60.4, 146), (68.6, 147), (75.4, 152.6), (75.4, 152.6), (81.6, 145), (89.6, 141.4), (89.6, 141.4), (87.4, 152), (80.4, 162)]), 'fish', k=0.5, lower=0.5, group='fish', **on)
    f.form('tail', spline([(70, 160), (75, 157.6), (80.6, 160), (80, 166), (81.4, 172), (81, 178.4), (67.6, 178.4), (67.6, 172), (69.8, 166)]), 'fish', k=0.8, group='fish', **on)
    fr = RAMPS['fish']
    for a, b in (((71.4, 160), (63, 148.6)), ((73, 158.6), (67.4, 149.4)), ((74.6, 158), (72.4, 152)), ((76.6, 158), (79, 151)), ((78, 159), (84.4, 146.6)), ((79.6, 160.6), (87.6, 145.4))):
        f.ink([a, b], [fr[1], fr[1], fr[2]], on='fin', straight=True)
    f.px('163 71 1-1-1-1\n165 72 1-1-1\n167 71 1-1-1-1\n169 70 1-1-1-1-1\n171 69 1-1-1-1-1\n164 71 4-4\n166 70 4-4\n168 70 4-4\n170 69 4-4-4', {'1': fr[1], '4': fr[4]}, on='tail')
    f.at = (0, 0)
    f.form('rim', tube([(60.8, 181), (66, 184.6), (76, 185.6), (88, 184), (90, 183)], (2.2, 2.6, 2.7, 2.6, 1.6)), 'wicker', k=0.8, lower=-0.3, cast=((0, -1, 1.2), (0, 1, 1.0)), cast_on=['tail', 'lid', 'mouthc', 'basket'])      # the near rim of the mouth, before the fish
    X, Y = f.X, f.Y
    import numpy as np
    sag = 5.0 * (1 - ((X - 90) / 28) ** 2)
    r = np.floor((Y - sag) / 4)
    u, v = ((X + 3.5 * (r % 2)) % 7) / 7, ((Y - sag) % 4) / 4
    w = f.where('basket')
    f.val[w] += (0.9 * np.sin(np.pi * u) - 0.9 * (v > 0.74) - 0.5 * (u < 0.15))[w]
    w = f.where('lid')
    f.val[w] += (0.45 * np.sin(np.pi * u) - 0.6 * (((Y - sag * 0.4) % 3) > 2))[w]
    f.form('loop', tube([(55.6, 170), (59.4, 178), (62.6, 184), (65.4, 192)], (3.5, 3.5, 3.5, 3.3), cap=False), 'strap', k=0.5, lower=-0.2, cast=((1, 1, 1.4), (2, 2, 0.7)), cast_on=['lid', 'basket', 'rim', 'torso', 'mouthc'])      # the strap comes over the rim and is riveted to the basket
    f.form('rivet', oval((65, 187), 1.8, 1.8), 'brass', k=0.9)
    f.fold('lid', [(61, 183), (74, 186), (90, 186.8), (106, 185.6), (117.4, 182)], w=2.6, d=1.2, lip=1.0, ends=(0.02, 0.02))


def fist(f):
    """his near fist closed round the strap"""
    on = ['torso', 'strap', 'armN', 'armN.cuff']
    P = K.frame((34.6, 145), -24)
    K.slab(f, 'hand', P([(-4, -6.4), (2, -7), (8, -9), (12.6, -8.4), (14.6, -2), (14, 5), (11.6, 9.6), (6, 9.8), (1, 7.6), (-4, 6.4)]), on=on, cut=SK0)
    K.fingers(f, 'hand', [P(q) for q in ([(8, 7.8), (16, 8.4), (18, 9.6)], [(8.6, 3.2), (17.8, 3.6), (20.2, 5)], [(8.6, -1.8), (18.2, -1.6), (20.8, 0)], [(8, -6.6), (17.2, -6.8), (19.8, -5.2)])], (2.8, 2.9, 2.6), on=on, cut=SK0)
    K.fin(f, 'hand.t', P([(3, -4), (9, -10.4), (15.4, -11.8)]), (3.6, 3.3, 2.7), (0, 0), on=on + ['hand'], cut=SK0, root=4.6)
    G.recuff(f, 'armN', -0.1)


def near_hand(f, turn):
    """his near hand on the creel, four fingers over its rim"""
    on = ['lid', 'basket', 'tail', 'torso', 'fin']
    m = G.sleeve(f, 'armF', turn(*SF, 0), (114, 155), (105.6, 173), 1, 'knit', (12.9, 12.2, 11.6, 10.4, 8.2), on=on, lower=0.4, cuff=(6, 'knit'))
    f.melt([(80, 94), (114, 94), (116, 112), (98, 113), (88, 106)])
    on = on + ['rim']                                        # the hand comes down on the lid and closes over its edge
    K.fin(f, 'handF.t', [(93, 172), (86.4, 172.6), (81, 175.6)], (3.4, 3.2, 2.7), (0, 0), on=on, cut=SK0)
    K.slab(f, 'handF', [(113, 170), (108, 167.4), (101, 165.6), (94, 166.4), (89.4, 170), (88.6, 176), (94, 179), (104, 180), (111, 180), (114, 177)], on=on, cut=SK0)
    K.fingers(f, 'handF', [[(108.4, 174), (109.2, 180.6), (108.8, 183.4)], [(103.2, 172.6), (103.6, 182), (103, 185.6)], [(97.6, 172), (97.6, 182.4), (97, 186)], [(92.2, 173), (91.8, 181), (91.6, 184.4)]], (2.7, 2.9, 2.5), on=on, cut=SK0)
    G.recuff(f, 'armF', 0.35)
    cuff(f, 'armF', m['W'], m['u2'], f.ramps['knit'])
    arm_ribs(f, 'armF', m)


# a great white beard: one mass, rounder than any, five blunt waves at its edge
# turned: on the far side it ends at the cheek's outline, on the near side it runs up to the hair before his ear
WHITE = [(43.6, 50), (40.6, 59), (39, 69), (39.8, 79), (37, 86), (37, 86), (43, 89.4), (44, 97), (44, 97), (50.4, 97), (55, 104), (55, 104), (60.4, 102.4), (65, 111), (65, 111), (69.6, 103), (77, 105), (77, 105), (80.6, 98), (88.6, 96),
         (88.6, 96), (89.4, 89), (95.6, 85), (95.6, 85), (93, 77), (93, 68), (90.4, 60), (86.6, 52), (84.6, 44), (80.6, 44), (81.4, 53), (80, 60.6), (75.6, 66.4), (70, 68.6), (63, 69), (56, 68.4), (49.6, 65.4), (46, 58)]


def head(f, face, mourn):
    dn = F.drop(face)
    f.form('nape', spline(both([(64, 34), (46, 33), (38, 40), (36.6, 51), (40, 62), (64, 66)])), 'white', k=0.3, lower=2.2, group='hair')
    f.head(-17, R=22.0)
    f.mass('hN', [(50, 33), (43, 33.6), (38, 40), (37.6, 48), (34.4, 54.6), (34.4, 54.6), (39.6, 56), (42.6, 62), (42.6, 62), (48, 54), (51, 42)], mat='white', lower=0.2, on=['torso'])
    f.creases('hN', [([(40, 56), (41, 48), (45, 40)], (1.6, 1.4, 0), 1.2)])
    G.bare(f, H, face, skull=mourn, cast_on=['nape', 'torso', 'hN'])
    f.at = (0, dn)
    f.mass('beard', WHITE, mat='white', on=['face', 'torso', 'strap', 'armN', 'armF', 'lapN', 'lapF'])
    f.at = (0, dn)
    T.ends(f, 'white', [([(40, 78), (37, 86), (32.6, 89)], 3.0), ([(47, 92), (47, 100), (43.6, 105)], 3.2), ([(58, 99), (59, 107), (56, 113)], 3.4), ([(70, 100), (72, 108), (77, 112)], 3.2), ([(84, 92), (87, 99), (92, 101)], 3.0), ([(92, 78), (96, 85), (101, 86.6)], 2.8)], on=['torso', 'strap', 'lapN', 'lapF'], prefix='wb', light=(0.3, 0.2, 0.7), inner=f.ramps['white'][1])
    f.creases('beard', [([(53, 103), (54.6, 94), (51, 83)], (2.0, 1.8, 0), 1.3), ([(61, 104), (60.4, 95), (61.6, 86)], (1.6, 1.5, 0), 1.0), ([(77, 104), (77, 95), (79.6, 84)], (2.0, 1.7, 0), 1.4), ([(42, 95), (44, 86), (43, 76)], (1.8, 1.5, 0), 1.2),
                        ([(87.6, 94), (86, 86), (87, 76)], (1.8, 1.4, 0), 1.2), ([(89, 76), (88.6, 66), (84.4, 54)], (1.5, 1.4, 0), 1.0), ([(43, 62), (43.4, 73), (47, 84)], (0, 2.4, 0), -0.8), ([(66, 88), (66.4, 97), (65.4, 106)], (0, 2.0, 0), -0.7)])
    f.at = (0, 0)
    G.ear(f, H, 'earO')
    G.features(f, H, face, PAL, RAMPS['skin'])
    G.under(f, H, face, PAL, ['face', 'beard'])
    G.stache(f, H, face)
    G.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    G.brows(f, H, face)
    f.at = (0, 0)
    on = ['face', 'earN', 'earF', 'skull']
    f.mass('hF', [(82, 41), (86, 36), (92, 37.4), (96.4, 45), (96, 53), (99.4, 60), (99.4, 60), (94, 61.6), (91.6, 68), (91.6, 68), (88.4, 61), (87, 53), (84.6, 47)], mat='white', lower=0.25, on=on)
    f.creases('hF', [([(93.6, 61), (92, 52), (88, 42)], (1.8, 1.6, 0), 1.3), ([(87.6, 55), (87, 47), (83.6, 39)], (1.4, 1.3, 0), 1.0), ([(92, 41), (93.6, 48), (94, 55)], (0, 1.5, 0), -0.8)])
    G.ear(f, H, 'earO')
    if not mourn:
        f.lock('hS', [(80, 34), (84, 39), (86.6, 45), (88, 51)], (2.4, 3.2, 2.2, 0), 'white', group='hair', light=(0.4, 0.2, 0.6), lower=0.3, cast=((1, 1, 1.0),), cast_on=['face', 'earO'])


KCAP = [(39, 36), (38, 27), (41, 18), (48, 11.4), (58, 8), (69, 8), (80, 11.4), (87, 18), (90, 27), (89, 36), (64, 40)]
KBAND = [(36.4, 30), (50, 33), (64, 34), (78, 33), (91.6, 30), (91.6, 30), (92.6, 36), (91, 42), (91, 42), (78, 44.6), (64, 45.4), (50, 44.6), (37, 42), (37, 42), (35.4, 36)]


def cap(f):
    """his knitted cap, a turned-up band of broad ribs, the crown soft and a little to one side"""
    k = f.ramps['cap']
    f.form('cap', spline(KCAP), 'cap', k=0.6)
    for q in ([(58, 9), (49, 17), (45, 31)], [(62, 8.6), (58.6, 18), (57.6, 32)], [(67, 8.6), (71, 18), (72, 32)], [(71, 9), (80, 17), (84, 31)]):
        f.wedge('cap', q, (0.3, 1.1, 0.8), 1.1)
    f.wedge('cap', [(55, 12), (46.6, 19), (43, 28)], (0, 2.2, 0), -0.9)
    f.form('band', spline(KBAND), 'cap', k=0.7, group='band', cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['face', 'earO', 'earF', 'hN', 'hF', 'hS', 'browN', 'browF'])
    for i in range(10):
        x = 40.6 + i * 5.2
        t = 1 - ((x - 64) / 27) ** 2
        f.ink([(x, 31.6 + 2.6 * t), (x + (64 - x) * 0.02, 41 + 3 * t)], k[1], on='band', straight=True)


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    if mourn:
        f.night()
    f.cloth = 'pull'
    f.DARK = ()                                              # his jersey's name is that of the women's black knit: its line is brown by day
    f.matt = {'knit': (0.5, 0.2) if mourn else (0.55, 0.25), 'white': (1.6, 0.6), 'cap': (1.2, 0.6)}
    f.slope, f.sway = STANCE['slope'], STANCE['sway']
    f.crisp, f.rough = ('knit',) if mourn else ('strap',), 0.8
    f.at = (0 if mourn else -1, 0)
    turn = f.chest(TORSO, -21, 25.0)
    body(f, wear)
    if mourn:
        coat(f)
    f.build = None
    if not mourn:
        creel(f, turn)
    arm_far(f, mourn, turn)
    if not mourn:
        fist(f)
    arm_near(f, mourn, turn)
    if not mourn:
        near_hand(f, turn)
    f.at = (0, 0)
    f.slope, f.lean = 0.0, STANCE['lean']
    head(f, face, mourn)
    if not mourn:
        f.at = (0, -4 + G.RIDE.get(face, 0))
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
