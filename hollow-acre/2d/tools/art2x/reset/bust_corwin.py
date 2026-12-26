#!/usr/bin/env python3
"""bust_corwin.py: Corwin Lusk's talk-box bust, the pedlar who comes on the first of the month with two cans of lamp oil.

The same man as his walking figure (spr/v3/people/corwin.png): a soft canary cap with a brown peak, long ash hair on his shoulders,
dark brows, blue eyes, a slate jacket over a butter yellow shirt, and the red oil can, his fist through its handle; the other hand lies
on the can's edge. A pedlar's things on him: a strap with a tin cup and a bell, candles in his pocket, a jay's feather. He is cheerful: the corners of
his mouth are up even when he says nothing. In the black clothes: bareheaded, one of his small lamps burning in his hand.

  python3 bust_corwin.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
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

PID, NAME = 'corwin', 'Corwin Lusk'
SAYS = '\u201cFirst of the month! Two cans of lamp oil, as usual!\u201d'
RAMPS = {
    'skin': ['#6b3f34', '#a5695a', '#cd9379', '#e5b596', '#f4cfb0', '#fde6cb'],
    'flush': ['#6b3a33', '#a7644f', '#d08c73', '#e8ac8e', '#f5c5a6', '#fbdec4'],
    'stub': ['#5f4038', '#93695b', '#b88c77', '#cfa88f', '#dfbfa5', '#eed6be'],
    'hair': ['#2e2a2e', '#4b4648', '#6e6968', '#928c88', '#b6b0a8', '#d6d0c4'],
    'brow': ['#241a1a', '#3a2b29', '#51403b', '#6a5750'],
    'cap': ['#6a3f12', '#a87220', '#d79f2c', '#f0c042', '#f9da72', '#fdeea6'],
    'peak': ['#2b1710', '#48291b', '#694029', '#8c5b3a', '#b07e54', '#d2a77a'],
    'jacket': ['#1b1d2e', '#293149', '#3a4866', '#4f6183', '#6a7fa0', '#8fa3bb'],
    'shirt': ['#6a4320', '#a0752c', '#cfa03c', '#e8c55c', '#f7de88', '#fff3c0'],
    'red': ['#4a141a', '#7a2124', '#a93029', '#cf4a37', '#e97a58', '#f9b48c'],
    'steel': ['#1f222c', '#424a58', '#717b88', '#a4adb5', '#d5dada', '#fcfdfb'],
    'strap': ['#2f1a12', '#51301e', '#774a2c', '#9b6a40', '#be9060'],
    'brass': ['#5a3614', '#94631f', '#cf9a36', '#f0cc66', '#fff0b0'],
    'wax': ['#8a7a5e', '#bdac88', '#e2d5b2', '#f7eed2', '#fffbea'],
    'fire': ['#6a3a1c', '#a4642a', '#d99a3e', '#f4c860', '#ffe9a0', '#fffbe4'],
    'jay': ['#1d2a44', '#2f4a74', '#5079a8', '#8fb4d2', '#e6eef0'],
}
MID = {'skin': 3.7, 'flush': 3.7, 'stub': 3.7, 'hair': 2.6, 'brow': 1.6, 'cap': 2.8, 'peak': 2.4, 'jacket': 2.6, 'shirt': 2.9, 'red': 2.7, 'steel': 2.6, 'strap': 2.4, 'brass': 2.2, 'wax': 2.8, 'jay': 2.2, 'fire': 1.8}
GAIN = {'skin': 3.0, 'flush': 3.0, 'stub': 3.0, 'hair': 3.4, 'brow': 2.6, 'cap': 3.8, 'peak': 3.4, 'jacket': 3.8, 'shirt': 3.6, 'red': 4.0, 'steel': 4.4, 'strap': 3.4, 'brass': 3.6, 'wax': 3.0, 'jay': 3.0, 'fire': 1.0}
MATT = {'jacket': (0.9, 0.5), 'hair': (1.7, 0.6), 'cap': (1.4, 0.6), 'shirt': (1.3, 0.6)}
INNER = {'skin': '#6e4238', 'stub': '#6e4238', 'flush': '#6e4238', 'hair': '#332c2c'}
BLACK = {'jacket': ['#101016', '#1b1b23', '#282832', '#363641', '#474753', '#5c5c69'], 'shirt': ['#6d6a76', '#9c99a4', '#c6c3c8', '#e2ddd8', '#f3eee6', '#fffaf1']}
SK0 = '#7e4c40'
PAL = {'b': '#2a1c1c', 'k': '#101622', 'i': '#1f4a7c', 'j': '#3f86c4', 'J': '#8fd0f0', 'w': '#f4f0ea', 'W': '#ffffff', 'q': '#bdb6b8',
       '0': '#6b3f34', '1': '#a5695a', '2': '#cd9379', '3': '#e5b596', '4': '#f4cfb0', '5': '#fde6cb', 'm': '#5e2a28', 'l': '#c07f6c', 'L': '#cf8672',
       't': '#fbf4e6', 'u': '#3e1518', 'g': '#a8524c'}

STANCE = dict(lean=4.5, turn=1.0)
LEAN = 4.5                                                                   # he puts his head to one side when he greets
SN, SF = (26.6, 113.6), (100.6, 110.4)                                       # the shoulder over the hip he stands on hangs lower
TORSO = [(64, 88), (52, 89), (41, 95.6), (31, 101), (21, 108), (18.6, 119), (23, 133), (28, 148), (31.6, 162), (31, 176), (29, 208), (29, 208), (99, 208), (99, 208), (97.4, 176), (97.6, 162), (100, 146),
         (105.6, 130), (109, 116), (106.6, 105), (97, 98.6), (86, 93.6), (76, 88)]
FACE = [(64, 31), (53, 32), (46.2, 38), (44.8, 48), (45, 59), (45.8, 68), (48.4, 76.4), (54.6, 84), (60, 86.4), (64, 86.8)]
H = dict(face=FACE, skull=[(64, 20), (54, 21), (46.4, 26), (43, 35), (42.8, 46), (45, 56), (51, 62), (64, 63)],
         ear=[(47, 50), (43.6, 47.6), (40.6, 49.4), (40, 53.6), (41.4, 59), (44, 62), (47, 61)],
         ey=55, ex=48, chin=86, lid='open', my=76, mouths='pedlar', torso=TORSO, k=0.36, gain=2.5,
         flush=[(47, 60), (53, 60.4), (55, 64), (52, 67.4), (47.6, 66)],
         nose=dict(top=50, base=68, bridge=2.2, wing=4.8, ball=3.6, tip=1.0),
         brow=dict(pts=[(59.8, 47.2), (53, 45.8), (46, 49.2)], w=(1.4, 2.5, 0.5), mat='brow', light=(0.4, 0.3, 0.5), far=(0.4, 0.3, 0.3)), play=0.7,
         hollow=[(46, 65), (51, 67.4), (53.4, 73), (52, 79), (47.4, 74)],
         marks=[([(46.8, 52.6), (45.2, 51.2)], (1,), None), ([(46.6, 55), (44.8, 55.4)], (1,), None), ([(47, 57.4), (45.4, 58.8)], (1,), None), ([(50, 60.6), (53.4, 61.6), (57, 60.6)], (2,), None),
                ([(58, 68.4), (54.6, 71.4), (53.4, 75.4), (53.8, 78)], (2, 1, 1, 2), None), ([(61.6, 83.4), (64, 83)], (2,), None), ([(55.6, 37.4), (64, 36.6)], (2,), None), ([(54.6, 40.6), (64, 40)], (2,), None)])
FRONT = [(47, 91), (47, 91), (38, 97), (30, 102), (24, 114), (27, 136), (30.6, 160), (29.6, 208), (29.6, 208), (53, 208), (53, 208), (53.6, 176), (54.6, 152), (53.4, 130), (50.4, 111)]
FRONTF = [(81, 89), (81, 89), (90, 94.6), (98, 99.6), (105, 111), (102, 134), (98, 160), (98.6, 208), (98.6, 208), (76, 208), (76, 208), (75, 176), (74, 152), (75, 130), (78, 110)]


# his own mouth: the corners are up even when he says nothing
G.MOUTHS['pedlar'] = dict(G.MOUTHS['broad'], neutral="""-2 l--------------l
                                                       -1 mm------------mm
                                                        0 --mmmmmmmmmmmm--
                                                        1 ----LLLLLLLL----
                                                        2 -----llllll-----""")


def body(f, mourn):
    j, s = f.ramps['jacket'], f.ramps['shirt']
    B = [spline(TORSO)]
    f.form('torso', spline(TORSO), 'jacket', k=0.5)
    f.form('neck', spline(both([(64, 78), (54.8, 78), (54.4, 94), (58, 102), (64, 105)])), 'skin', k=0.45, lower=1.0)
    f.form('shirt', spline([(64, 105), (57, 99), (49, 94), (46, 104), (50, 130), (52, 160), (51, 208), (51, 208), (79, 208), (79, 208), (78, 160), (78, 130), (82, 104), (79, 93), (71, 99)]), 'shirt', k=0.3, body=B, clip=['torso', 'neck'], cast=((0, -1, 0.8),), cast_on='neck')
    f.creases('shirt', [([(50, 118), (58, 121), (67, 128)], (2.2, 1.6, 0), 1.1), ([(78, 116), (71, 122), (66, 132)], (2.0, 1.4, 0), 1.1), ([(53, 162), (60, 165), (70, 162)], (1.8, 1.4, 0), 1.1),
                        ([(77, 140), (70, 143), (66, 150)], (1.8, 1.2, 0), 1.0), ([(55, 124), (61, 129), (64, 136)], (0, 1.6, 0), -0.8)])
    f.ink([(64.4, 106), (64.8, 130), (64.4, 160), (64.2, 199)], s[1], on='shirt')
    if not mourn:
        f.plane('shirt', [(52, 92), (76, 92), (72, 106), (64, 110), (57, 106)], -0.6, 1.2)
    for n, q, low in (('F', [(76, 87), (76, 87), (81, 91), (80, 100), (74, 109), (74, 109), (64.6, 104.4), (71, 98)], 0.5), ('N', [(52, 88), (52, 88), (47, 92), (49, 102), (55.6, 110.6), (55.6, 110.6), (64, 104.4), (57, 98)], -0.3)):
        f.form('sc' + n, spline(q), 'shirt', k=0.5, lower=low, cast=((1, 1, 1.2), (0, 2, 0.6)), cast_on=['shirt', 'neck'])
    for y in (117, 133, 149):
        f.form('sb%d' % y, oval((61.4, y), 1.5, 1.5), 'peak', k=0.9, cast=((1, 1, 1.0),), cast_on='shirt')
    for n, q, sd, low in (('F', FRONTF, -1, 0.55), ('N', FRONT, 1, 0.0)):
        f.form('fr' + n, spline(q), 'jacket', k=0.5, lower=low, body=B, clip=['torso', 'shirt'], group='torso', cast=((sd, 1, 1.4), (sd * 2, 2, 0.8)), cast_on='shirt')
    f.creases('frN', [([(53, 134), (45, 139), (36, 141)], (2.4, 1.8, 0), 1.3), ([(54, 150), (46, 153), (38, 152)], (1.8, 1.4, 0), 1.0), ([(28, 126), (34, 131), (43, 130)], (2.4, 1.6, 0), 1.2),
                      ([(53, 143), (46, 146.4), (39, 146.6)], (0, 1.5, 0), -0.7), ([(30, 178), (38, 173), (46, 173)], (2.2, 1.5, 0), 1.1)])
    f.creases('frF', [([(75, 136), (83, 141), (92, 142)], (2.4, 1.7, 0), 1.2), ([(100, 128), (94, 133), (86, 133)], (2.2, 1.5, 0), 1.1)])
    f.glow('frN', (39, 112), 11, 13, 0.5)
    for q, c, on in (([(51, 112), (53.8, 130), (54.6, 152), (53.6, 176), (53, 199)], j[0], ['frN', 'shirt']), ([(49.6, 114), (52.2, 131), (53, 152), (52, 176), (51.4, 199)], j[4], ['frN']), ([(77.6, 112), (75, 131), (74, 152), (75, 176), (76, 199)], j[0], ['frF', 'shirt'])):
        f.ink(q, c, on=on)
    for n, q, low in (('F', [(79, 86), (79, 86), (87, 89.6), (92, 96), (87, 106), (77, 117), (77, 117), (72.6, 108), (76.6, 97)], 0.55), ('N', [(49, 87), (49, 87), (41, 91.6), (36, 99), (42, 108.6), (52, 118.6), (52, 118.6), (56.4, 109), (52, 97)], -0.15)):
        f.form('col' + n, spline(q), 'jacket', k=0.6, lower=low, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'frN', 'frF', 'shirt', 'neck'])


def wares(f):
    """a pedlar's things: a strap over his shoulder with a brass bell and a tin cup on it, and tallow candles in his breast pocket"""
    on = ['torso', 'frN', 'frF', 'shirt', 'colN', 'colF', 'neck', 'scN', 'scF'] + ['sb%d' % y for y in (117, 133, 149)]
    for i, (x, h) in enumerate(((86.4, 113.6), (90.2, 111), (94, 114.6))):
        f.form('cd%d' % i, tube([(x, h), (x + 0.3, 128)], (1.7, 1.7)), 'wax', k=0.9, lower=0.35, cast=((1, 1, 1.0),), cast_on=on)
        f.ink([(x, h - 1.6), (x + 0.2, h - 3.4)], f.ramps['strap'][1], on=on)
    f.form('pocket', spline([(82, 121), (82, 121), (90, 122.2), (99, 120), (99, 120), (98, 134), (98, 134), (91, 136.4), (84, 135), (84, 135)]), 'jacket', k=0.4, lower=0.6, body=[spline(TORSO)], cast=((0, 1, 1.0),), cast_on=on)
    f.ink([(83, 123.8), (90, 125), (98, 122.8)], f.ramps['jacket'][1], on='pocket')
    P = [(84, 95), (74, 112), (60, 133), (46, 153), (34, 169)]
    f.form('strap', tube(P, (3.4, 3.4, 3.4, 3.4, 3.4), cap=False), 'strap', k=0.7, clip=on, cast=((1, 1, 1.2), (1, 2, 0.8)), cast_on=on)
    f.ink([(x + 1.4, y + 1.6) for x, y in P], f.ramps['strap'][0], on='strap')
    f.ink([(x - 1.6, y - 1.6) for x, y in P], f.ramps['strap'][3], on='strap')
    on = on + ['strap']
    f.form('hookc', tube([(65, 125), (66.6, 129), (66, 132)], (1.1, 1.1, 1.1)), 'steel', k=0.9, cast=((1, 1, 1.0),), cast_on=on)
    f.form('cup', spline([(59.6, 131.6), (59.6, 131.6), (66, 132.8), (72.4, 131.6), (72.4, 131.6), (71.2, 143.4), (71.2, 143.4), (66, 145), (60.8, 143.4), (60.8, 143.4)]), 'steel', k=0.7, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=on)
    f.form('cupin', oval((66, 131.8), 6.2, 1.8), 'steel', k=0.3, lower=1.6)
    f.form('ear', tube([(60, 134), (56.4, 135), (56.6, 139.6), (60.4, 141)], (1.1, 1.1, 1.1, 1.1)), 'steel', k=0.9, cast=((1, 1, 1.0),), cast_on=on)
    f.at = (6, -9)
    f.form('ring', oval((46.4, 153.6), 2.2, 2.2), 'brass', k=0.9, cast=((1, 1, 1.0),), cast_on=on)
    f.form('bell', spline([(44.6, 155.6), (48.4, 155.6), (50.4, 159), (51.2, 163.6), (53.4, 166.4), (53.4, 166.4), (46.4, 167.8), (39.4, 166.4), (39.4, 166.4), (41.6, 163.6), (42.4, 159)]), 'brass', k=0.8, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=on)
    f.ink([(41.4, 164.6), (46.4, 165.8), (51.6, 164.4)], f.ramps['brass'][1], on='bell')
    f.at = (0, 0)


def can(f):
    """the oil can: a red tin with a sloped shoulder, a brass cap and a spout; his fist through the handle"""
    on = ['torso', 'frF', 'frN', 'shirt', 'armF', 'strap', 'bell', 'pocket']
    r = f.ramps['red']
    f.form('spout', tube([(98, 178), (104, 171), (110, 163)], (3.2, 2.5, 1.9), cap=False), 'red', k=0.9, lower=0.4, cast=((1, 1, 1.2),), cast_on=on)
    f.form('lip', tube([(108, 165.6), (111, 161.6)], (2.6, 2.6)), 'brass', k=0.9)
    f.form('hdl', tube([(76, 177), (76, 164), (80, 159.6), (92, 159.6), (96.4, 164), (96.4, 177)], (1.9, 1.9, 1.9, 1.9, 1.9, 1.9)), 'steel', k=1.0, cast=((1, 2, 1.2),), cast_on=on)
    f.form('top', spline([(75, 174), (75, 174), (99, 174), (99, 174), (106, 183), (106, 183), (68, 183), (68, 183)]), 'red', k=0.4, lower=-0.4, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on + ['spout'])
    f.form('tin', spline([(68, 182), (68, 182), (87, 183.4), (106, 182), (106, 182), (106.6, 214), (106.6, 214), (67.4, 214), (67.4, 214)]), 'red', k=0.5, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on)
    f.ink([(69, 184.6), (87, 186), (105, 184.6)], r[4], on='tin')
    f.plane('tin', [(96, 182), (108, 182), (108, 214), (99, 214)], -1.0, 1.4)
    f.creases('tin', [([(73, 187), (73, 200), (73, 214)], (1.6, 1.8, 1.6), -0.9)])
    f.px("""188 80 bbbbbbbbbbbbbbb
            189 79 b-------------bb
            190 78 b---------------b
            192 78 b-------f-------b
            191 78 b---------------b
            193 78 b------fff------b
            194 78 b------fff------b
            195 78 b-----fffff-----b
            196 78 b-----ffhff-----b
            197 78 b-----fhhhf-----b
            198 78 b------fhf------b
            199 78 b---bbbbbbbbb---b""", {'b': r[4], 'f': f.ramps['brass'][3], 'h': f.ramps['brass'][4]}, on='tin')


def arms(f, mourn):
    on = ['torso', 'frN', 'frF', 'shirt', 'strap', 'cup', 'pocket']
    if mourn:
        G.sleeve(f, 'armF', SF, (108.4, 156), (103, 204), 1, 'jacket', (10.4, 9.6, 9, 8.4, 7.4), on=on, lower=0.45, k=0.6)
        G.sleeve(f, 'armN', SN, (15.6, 151), (55, 149.4), -1, 'jacket', (10.6, 9.8, 9.4, 8.4, 6.8), on=on, k=0.6, cuff=(6, 'jacket'))
    else:
        G.sleeve(f, 'armF', SF, (112.6, 153), (90, 151.4), 1, 'jacket', (10.4, 9.6, 9.2, 8.4, 6.8), on=on, lower=0.45, cuff=(6, 'jacket'))
        G.sleeve(f, 'armN', SN, (11.4, 152), (38, 169), -1, 'jacket', (10.6, 9.8, 9.2, 8.2, 6.6), on=on + ['bell'], cuff=(6, 'jacket'))
    f.melt([(12, 96), (47, 96), (41, 106), (30, 112), (12, 112)])
    f.melt([(82, 92), (116, 92), (116, 108), (98, 110), (86, 104)])


def lantern(f):
    """bareheaded, and one of his own small lamps in his hand, burning"""
    on = ['torso', 'frN', 'frF', 'shirt', 'armN', 'armN.cuff', 'armF'] + ['sb%d' % y for y in (117, 133, 149)]
    b, w = f.ramps['brass'], f.ramps['wax']
    f.form('bail', tube([(60, 175), (59.6, 165), (64, 160.6), (76, 160.6), (80.4, 165), (80, 175)], (1.4,) * 6), 'brass', k=0.9, lower=0.5, cast=((1, 1, 1.0),), cast_on=on)
    f.form('glass', spline([(59, 178), (59, 178), (81, 178), (81, 178), (82.4, 214), (82.4, 214), (57.6, 214), (57.6, 214)]), 'fire', k=0.1, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on)
    f.glow('glass', (70, 190), 12, 15, 1.6)
    f.form('flame', spline([(70.4, 181.6), (73.6, 187), (74.4, 191.6), (72, 195), (68, 195), (65.8, 191.6), (67.4, 187)]), 'fire', k=0.1, lower=-2.0, inner=f.ramps['fire'][3], group='glass')
    f.plane('flame', [(70, 187), (72, 191), (70, 194), (68, 191)], 1.4, 0.3)
    f.form('wick', tube([(70, 194), (70, 214)], (1.8, 2.2)), 'brass', k=0.8, lower=0.6)
    for x in (60, 79.8):
        f.form('post%d' % x, tube([(x, 176), (x + (0.6 if x > 70 else -0.6), 214)], (1.5, 1.5)), 'brass', k=0.8, lower=0.2 if x < 70 else 0.6)
    f.form('roof', spline([(66, 169.6), (66, 169.6), (74, 169.6), (74, 169.6), (77, 173), (84, 177), (84, 180), (70, 181), (56, 180), (56, 177), (63, 173)]), 'brass', k=0.6, cast=((0, 1, 1.0),), cast_on=on + ['glass', 'bail'])
    f.ink([(57, 178.4), (70, 179.6), (83, 178.4)], b[1], on='roof')
    G.hand(f, 'bar', -1, (57, 158.6), 0, 1.12, on=on + ['bail', 'roof'], cut=SK0)
    G.recuff(f, 'armN')


# his hair: a broad mass a side out from under the cap, the near one longer, its ends thin and of unequal length; one strand has got loose over his brow
NEAR = [(50, 27), (43, 29.6), (37, 38), (33.4, 50), (31.4, 63), (32.4, 76), (30.6, 88), (26, 97.6), (21.6, 101.6), (21.6, 101.6), (29.6, 101), (33, 99), (33, 99), (31.6, 107), (28, 113.6), (28, 113.6), (37, 109.6), (42, 102), (42, 102), (43, 108),
        (41, 116), (41, 116), (48, 107.6), (50.4, 96), (48.4, 85), (45.6, 75), (45.4, 64), (47, 54), (49, 44), (52, 35)]
FAR = [(77, 27), (85, 29.6), (91.4, 38), (95, 50), (96.6, 62), (95, 74), (96, 85), (100.6, 94), (107, 98.6), (107, 98.6), (99, 99.6), (95.4, 97.6), (95.4, 97.6), (96, 103), (98.6, 108), (98.6, 108), (90, 105.4), (85.4, 98), (85.4, 98), (83.6, 103),
       (80, 106), (80, 106), (79.6, 97), (82, 87), (83.4, 76), (82.6, 64), (81, 54), (79, 44), (76, 35)]


def hair(f, mourn):
    on = ['face', 'earN', 'earF', 'neck', 'neck2', 'nape', 'torso', 'frN', 'frF', 'colN', 'colF', 'shirt', 'armN', 'armF', 'strap']
    f.mass('hFar', FAR, lower=0.45, on=on)
    f.creases('hFar', [([(84, 31), (90, 46), (91, 62), (88.6, 76)], (0.8, 1.9, 1.4, 0), 1.3), ([(92, 100), (90, 90), (90.6, 78)], (2.2, 1.8, 0), 1.4), ([(79, 40), (83.6, 54), (85.4, 68)], (0.8, 1.4, 0), 1.0),
                       ([(88, 40), (92.4, 50), (93.4, 60)], (0, 2.0, 0), -1.0), ([(93, 80), (95.4, 88), (100, 94)], (0, 1.6, 0), -0.8)])
    f.mass('hNear', NEAR, on=on)
    f.creases('hNear', [([(45, 31), (39, 46), (37.4, 62), (39.6, 77)], (0.8, 2.0, 1.5, 0), 1.3), ([(35.6, 104), (39, 95), (38.6, 82)], (2.4, 2.0, 0), 1.5), ([(50, 38), (45.4, 53), (43, 68), (44.4, 80)], (0.8, 1.6, 1.2, 0), 1.1),
                        ([(45, 106), (46.4, 97), (44, 86)], (1.4, 1.3, 0), 1.2), ([(41, 37), (36.4, 48), (34.8, 60)], (0, 2.3, 0), -1.2), ([(46.6, 42), (42.6, 52), (41, 61)], (0, 1.5, 0), -0.9),
                        ([(35.4, 76), (34, 87), (29, 96)], (0, 2.0, 0), -1.0), ([(43, 86), (45, 95), (43.6, 104)], (0, 1.3, 0), -0.8)])
    if mourn:                                                                # bareheaded: a parting off the middle, the hair laid back to both sides
        T1 = [(69, 18), (58, 17), (47.6, 21), (40, 30), (35.6, 42), (34, 54), (34, 54), (41, 55), (46.4, 47), (50, 39.6), (57, 33.4), (66, 29.6), (70, 27)]
        T2 = [(68, 18), (78, 18), (87, 23), (92.6, 32), (95.4, 44), (96, 55), (96, 55), (88, 54), (83, 46), (79, 38), (74, 32), (69, 28)]
        f.mass('hT2', T2, lower=0.35, on=on)
        f.mass('hT1', T1, on=on)
        f.creases('hT1', [([(68, 22), (56, 25), (46.4, 35), (41, 50)], (0.6, 1.9, 1.6, 0), 1.2), ([(65, 28), (56, 31.6), (49.6, 39)], (0.6, 1.4, 0), 1.0), ([(62, 19.4), (50.6, 24), (43, 34)], (0, 2.4, 0), -1.2), ([(58, 28.6), (50, 33.6), (45, 42)], (0, 1.4, 0), -0.8)])
        f.creases('hT2', [([(70, 22), (81, 26), (88, 36), (91, 50)], (0.6, 1.7, 1.4, 0), 1.2), ([(74, 19.6), (84, 24), (90, 33)], (0, 1.9, 0), -0.9)])
        f.ink([(69, 18.6), (69.6, 23), (68.6, 28)], RAMPS['hair'][1], on=['hT1', 'hT2'])
    else:
        f.lock('hS', [(54, 33), (50.4, 38.6), (49.4, 45), (51.4, 50)], (1.4, 2.2, 1.6, 0), 'hair', group='hair', light=(0.4, 0.2, 0.7), cast=((1, 1, 1.0),), cast_on=['face'])


def head(f, face, mourn):
    f.form('nape', spline([(64, 30), (48, 30), (41, 44), (39, 64), (41, 84), (47, 97), (64, 101), (80, 97), (87, 84), (89, 64), (87, 44), (80, 30)]), 'hair', k=0.3, lower=2.2, group='nape')
    f.form('neck2', spline(both([(64, 78), (55.4, 78), (55, 92), (64, 104)])), 'skin', k=0.45, lower=1.1, group='neck')
    F.bare(f, H, face, skull=mourn, cast_on=['nape', 'neck', 'neck2', 'shirt', 'colN', 'colF'])
    f.turn = 1.0
    G.features(f, H, face, PAL, RAMPS['skin'])
    f.at = (1, 0)
    F.nose(f, H, RAMPS['skin'])
    F.brows(f, H, face)
    f.at = (0, 0)
    hair(f, mourn)


CAP = [(40, 36), (36.6, 31), (37, 24.6), (43, 19), (54, 15), (68, 13), (81, 14), (91, 18.6), (95, 25), (93, 32), (88, 36.6), (76, 38.6), (64, 39.2), (50, 38.6)]
PEAK = [(41, 36.6), (52, 38.4), (64, 39), (76, 38.4), (87, 36.6), (90, 40), (84, 45), (74, 46.8), (62, 47.4), (50, 46.4), (41.4, 43.4), (38.4, 39.6)]


def cap(f):
    """a soft canary cap pulled well down: the band lies on the hair, the peak shades his brow, a jay's feather in the band"""
    p = f.ramps['peak']
    on = ['face', 'nose', 'browN', 'browF', 'hNear', 'hFar', 'hS', 'nape']
    f.form('quill', spline([(86, 34), (89, 25), (95, 15), (103, 7.4), (103, 7.4), (103, 16), (99, 26), (92, 35)]), 'jay', k=0.6)
    f.ink([(88, 34), (93, 24), (101.6, 10)], f.ramps['jay'][4], on='quill')
    f.creases('quill', [([(102, 20), (97, 21)], (1.0, 0.6), 1.2), ([(99, 26.6), (94, 27)], (1.0, 0.6), 1.2)])
    f.form('peak', spline(PEAK), 'peak', k=0.5, cast=((0, 1, 1.2), (0, 2, 0.8)), cast_on=on)
    f.ink([(42, 43), (51, 45), (62, 46), (74, 45.4), (84, 43.4)], [p[2], p[3], p[4], p[4], p[3], p[2]], on='peak')
    f.form('cap', spline(CAP), 'cap', k=0.42, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak', 'quill'] + on)
    f.creases('cap', [([(39.6, 34), (48, 29.6), (58, 31)], (2.2, 1.7, 0), 1.1), ([(92, 32), (85, 27.6), (76, 28)], (2.4, 1.6, 0), 1.0),
                      ([(62, 16.4), (50, 20), (42, 26.6)], (0, 2.8, 0), -1.0), ([(72, 18), (66, 22), (62, 27)], (0, 1.8, 0), -0.7), ([(46, 35.6), (56, 33.6), (68, 35)], (0, 1.5, 0), 0.9)])
    f.form('band', tube([(39.4, 35.4), (51, 38), (64, 38.8), (77, 38), (89.4, 35.4)], (1.7, 1.8, 1.8, 1.8, 1.7)), 'peak', k=0.6, lower=0.3, cast=((0, 1, 1.0),), cast_on=['peak'] + on)


def build(face='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    f.matt = dict(MATT, **({'jacket': (0.7, 0.4)} if mourn else {}))
    body(f, mourn)
    if not mourn:
        wares(f)
    arms(f, mourn)
    if mourn:
        f.at = (0, -9)
        lantern(f)
        f.at = (0, 0)
    else:
        f.at = (-9.6, -8)
        can(f)
        f.at = (0, 0)
        G.hand(f, 'bar', 1, (92, 151.4), 0, 1.12, on=['torso', 'frF', 'frN', 'shirt', 'strap', 'bell', 'hdl', 'top', 'armF', 'armF.cuff'], cut=SK0, lower=0.1)
        G.recuff(f, 'armF', 0.35)
        G.hand(f, 'curl', -1, (38.6, 169.4), -4, 1.14, on=['torso', 'frN', 'shirt', 'strap', 'tin', 'top'], cut=SK0)      # it lies on the can's edge
        G.recuff(f, 'armN')
    f.lean = LEAN
    head(f, face, mourn)
    if not mourn:
        f.at = (0, -4)
        cap(f)
        f.at = (0, 0)
    f.lean = 0.0
    return f


build.lift = [(c, k) for c, k in zip(RAMPS['fire'][2:], ((34, 26, 6), (52, 40, 10), (60, 52, 20), (56, 52, 30)))]        # his lamp burns at night too

MEASURES = """crown to chin 72 with his cap, head 38 wide with the eyes 11 x 7; shoulders 84, upper arm 45 (17 to 19 wide), forearm 32; his head leans 4.5 degrees"""
WHO = 'A travelling pedlar who looks about fifty. He comes on the first of every month with lamp oil, cheerful, always the same.'
HEADBOX = (28, 0, 100, 122)

if __name__ == '__main__':
    M.cli(globals())
