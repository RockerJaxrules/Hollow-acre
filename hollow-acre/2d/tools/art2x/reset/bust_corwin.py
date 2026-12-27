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
import numpy as np  # noqa: E402
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_hands as N  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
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
MID['jlit'], GAIN['jlit'] = 2.6, 3.8
MATT = {'jacket': (0.45, 0.15), 'hair': (1.7, 0.6), 'cap': (1.4, 0.6), 'shirt': (1.3, 0.6)}
INNER = {'skin': '#6e4238', 'stub': '#6e4238', 'flush': '#6e4238', 'hair': '#332c2c'}
BLACK = {'jlit': ['#121117', '#1e1a20', '#2d272b', '#403636', '#574843', '#725d50'], 'jacket': ['#101016', '#1b1b23', '#282832', '#363641', '#474753', '#5c5c69'], 'shirt': ['#17161d', '#24232c', '#33323d', '#444350', '#585766', '#6f6e7e']}
SK0 = '#7e4c40'
PAL = {'b': '#2a1c1c', 'k': '#101622', 'i': '#1f4a7c', 'j': '#3f86c4', 'J': '#8fd0f0', 'w': '#f4f0ea', 'W': '#ffffff', 'q': '#bdb6b8',
       '0': '#6b3f34', '1': '#a5695a', '2': '#cd9379', '3': '#e5b596', '4': '#f4cfb0', '5': '#fde6cb', 'm': '#5e2a28', 'l': '#c07f6c', 'L': '#cf8672',
       't': '#fbf4e6', 'u': '#3e1518', 'g': '#a8524c'}

STANCE = dict(lean=1.2, turn=1.0)
LEAN = 1.2                                                                   # he puts his head to one side when he greets
SN, SF = (26.6, 113.6), (100.6, 110.4)                                       # the shoulder over the hip he stands on hangs lower
TORSO = [(64, 88), (52, 89), (41, 95.6), (31, 101), (21, 108), (18.6, 119), (23, 133), (28, 148), (31.6, 162), (31, 176), (29, 208), (29, 208), (99, 208), (99, 208), (97.4, 176), (97.6, 162), (100, 146),
         (105.6, 130), (109, 116), (106.6, 105), (97, 98.6), (86, 93.6), (76, 88)]
FACE = [(64, 31), (53, 32), (46.2, 38), (44.8, 48), (44.6, 58), (45, 67.6), (46.6, 76), (51.2, 82.4), (57.2, 86), (64, 86.6)]
H = dict(typed=True, brows=T.BROWS, face=FACE, skull=[(64, 20), (54, 21), (46.4, 26), (43, 35), (42.8, 46), (45, 56), (51, 62), (64, 63)],
         ear=[(46.6, 51), (44, 48.4), (41.4, 49.8), (41, 54), (42.2, 59), (44.2, 62), (46.4, 60.6)],
         ey=55, ex=49, earin=0.4, chin=85, lid='open', peak=0.6, my=76, mouths='pedlar8', torso=TORSO, k=0.36, gain=2.5,
         flush=[(49, 60), (55, 60.4), (57, 63), (54, 65.4), (49.6, 64.6)],
         nose=dict(top=49, base=69, bridge=2.9, wing=5.6, ball=4.4, tip=1.6, bump=0.5),
         brow=dict(pts=[(59.8, 47.2), (53, 45.8), (46, 49.2)], w=(1.4, 2.5, 0.5), mat='brow', light=(0.4, 0.3, 0.5), far=(0.4, 0.3, 0.3)), play=0.7,
         hollow=[(46.4, 65.6), (53, 69.4), (55, 75), (51.6, 80.6), (46.4, 75)],
         marks=[([(46.8, 52.6), (45.2, 51.2)], (1,), None), ([(46.6, 55), (44.8, 55.4)], (1,), None), ([(47, 57.4), (45.4, 58.8)], (1,), None), ([(50.6, 60.6), (53.4, 61.4), (56.4, 60.6)], (2,), None),
                ([(57.6, 68.6), (55.6, 70.8)], (2,), None), ([(55.6, 39), (64, 38.4)], (2,), None)])
FRONT = [(47, 91), (47, 91), (38, 97), (30, 102), (24, 114), (27, 136), (30.6, 160), (29.6, 208), (29.6, 208), (53, 208), (53, 208), (53.6, 176), (54.6, 152), (53.4, 130), (50.4, 111)]
FRONTF = [(81, 89), (81, 89), (90, 94.6), (98, 99.6), (105, 111), (102, 134), (98, 160), (98.6, 208), (98.6, 208), (76, 208), (76, 208), (75, 176), (74, 152), (75, 130), (78, 110)]


# his own mouth: the corners are up even when he says nothing
G.MOUTHS['pedlar'] = dict(G.MOUTHS['broad'], neutral="""-3 m--------------m
                                                       -2 mm------------mm
                                                       -1 -mmm--------mmm-
                                                        0 ---mmmmmmmmmm---
                                                        1 ----LLLLLLLL----
                                                        2 -----LLLLLL-----""")


T.mouths(G, 'pedlar8', 'shaven', 'pedlar')
G.MOUTHS['grave8'] = dict(G.MOUTHS['pedlar8'], neutral=T.GRAVE)            # he does not smile at a funeral
GH = dict(H, mouths='grave8')


def body(f, mourn):
    j, s = f.ramps['jacket'], f.ramps['shirt']
    B = [spline(TORSO)]
    f.form('torso', spline(TORSO), 'jacket', k=0.5)
    f.form('neck', spline(both([(64, 78), (56.4, 78), (55.4, 94), (58, 102), (64, 105)])), 'skin', k=0.45, lower=1.0)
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
    """a pedlar's things: the strap over his shoulder and a tin cup on it"""
    on = ['torso', 'frN', 'frF', 'shirt', 'colN', 'colF', 'neck', 'scN', 'scF'] + ['sb%d' % y for y in (117, 133, 149)]
    P = [(94, 90), (86, 99), (75, 113.6), (60, 133), (46, 152), (33, 168)]
    f.form('strap', tube(P, (4.2, 4.4, 4.4, 4.4, 4.3, 4.2), cap=False), 'strap', k=0.22, clip=on, cast=((1, 1, 1.2), (1, 2, 0.8)), cast_on=on)
    f.ink([(x + 2.0, y + 2.0) for x, y in P], f.ramps['strap'][1], on='strap')
    f.ink([(x - 2.2, y - 2.2) for x, y in P], f.ramps['strap'][4], on='strap')
    on = on + ['strap']
    f.build, f.at = None, (-2.6, 4.6)
    f.form('ear', tube([(61.4, 136), (57, 134.6), (54, 137.6), (54.6, 142.6), (58.6, 145), (61.6, 143.6)], (1.4,) * 6), 'steel', k=0.9, cast=((1, 1, 1.0),), cast_on=on)      # his tin mug hangs by a thong from the strap
    f.form('cup', spline([(60, 131.6), (60, 131.6), (66.6, 133.2), (73.6, 131.6), (73.6, 131.6), (73, 147), (73, 147), (66.8, 148.8), (60.6, 147), (60.6, 147)]), 'steel', k=0.7, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=on)
    f.form('cupin', oval((66.8, 131.6), 6.8, 2.2), 'steel', k=0.3, lower=1.7)
    f.ink([(60.6, 144.6), (66.8, 146.4), (73, 144.6)], f.ramps['steel'][1], on='cup')
    f.ink([(63.4, 135.6), (63.6, 143)], f.ramps['steel'][5], on='cup', straight=True)
    f.form('loop', tube([(63.4, 126.6), (59.4, 131.4), (57, 136.6), (57.6, 141)], (2.2, 2.2, 2.1, 1.8)), 'strap', k=0.8, lower=-0.7, cast=((1, 1, 1.0),), cast_on=on + ['ear', 'cup'])      # the loop that carries it: round the strap and through the handle
    f.form('stud', oval((61, 129.6), 1.5, 1.5), 'brass', k=0.8, lower=-0.6, group='loop')
    f.at = (0, 0)


CAN = ['torso', 'frF', 'frN', 'shirt', 'armF', 'armN', 'strap', 'cup']


def can(f):
    """the oil can: a red tin with a sloped shoulder, a brass cap, a long spout and a big side handle that a fist goes through"""
    on, r = CAN, f.ramps['red']
    f.form('spout', tube([(93, 190), (102, 176), (109, 162), (114, 152)], (4.4, 3.2, 2.4, 1.8), cap=False), 'red', k=0.9, lower=0.3, cast=((1, 1, 1.2),), cast_on=on)
    f.form('lip', tube([(112.4, 154.6), (115.4, 149)], (2.7, 2.7)), 'brass', k=0.9)
    f.form('hdl', tube([(68, 168), (60, 164.6), (54, 165), (51.4, 169), (51, 180), (51.4, 191), (54, 196), (60, 197), (68, 195)], (2.1,) * 9), 'steel', k=1.0, cast=((1, 2, 1.2),), cast_on=on)
    f.form('cap', oval((81, 156), 5, 3.6), 'brass', k=0.8, cast=((0, 2, 1.0),), cast_on=on)
    f.form('top', spline([(77, 158), (77, 158), (85, 158), (85, 158), (98, 169), (98, 169), (81, 172), (64, 169), (64, 169)]), 'red', k=0.4, lower=-0.4, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on + ['spout', 'hdl'])
    f.form('tin', spline([(64, 168), (64, 168), (81, 171.4), (98, 168), (98, 168), (98.6, 214), (98.6, 214), (63.4, 214), (63.4, 214)]), 'red', k=0.6, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on + ['spout', 'hdl'])
    f.ink([(65, 170.6), (81, 174), (97, 170.6)], r[4], on='tin')
    for y in ():                                   # the handle ends in two plates riveted to the tin
        f.form('pl%d' % int(y), tube([(62.4, y), (69, y + 0.4)], (3.0, 2.6)), 'steel', k=0.7, cast=((1, 1, 1.2),), cast_on=['tin', 'top', 'hdl'])
        f.px('%d 67 k' % int(y + 0.4), {'k': f.ramps['steel'][0]}, on='pl%d' % int(y))
    f.plane('tin', [(89, 168), (100, 168), (100, 214), (92, 214)], -1.0, 1.4)
    f.creases('tin', [([(69, 175), (69, 190), (69, 214)], (1.6, 1.8, 1.6), -0.9)])
    f.px("""178 81 f
            179 80 fff
            180 80 fff
            181 79 fffff
            182 78 fffhfff
            183 77 fffhhhfff
            184 77 ffhhhhhff
            185 77 ffhhchhff
            186 77 ffhcccfff
            187 78 ffhcfff
            188 79 fffff""", {'f': f.ramps['brass'][2], 'h': f.ramps['brass'][3], 'c': f.ramps['brass'][4]}, on='tin')


def arms(f, mourn, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    on = ['torso', 'frN', 'frF', 'shirt', 'strap', 'cup', 'pocket']
    if mourn:
        G.sleeve(f, 'armF', SF_, (103, 151), (99, 204), 1, 'jacket', (9.4, 8.8, 8.4, 7.8, 7), on=on, lower=0.45, k=0.6)
        G.sleeve(f, 'armN', SN_, (15.6, 156), (53, 150.4), -1, 'jacket', (11.6, 10.4, 9.6, 8.6, 6.8), on=on, k=0.6, cuff=(6, 'jacket'))
    else:
        f.form('side', spline([(84, 98), (95, 102), (102, 114), (106.6, 127), (107.6, 142), (100, 152), (97, 164), (88, 166), (84, 130)]), 'jacket', k=0.4, lower=0.7, group='torso')      # the jacket goes on behind his arm
        G.sleeve(f, 'armF', SF_, (107, 149), (84.6, 122.6), 1, 'jacket', (9.6, 9.0, 8.8, 7.8, 6.6), on=on, lower=0.45, cuff=(6, 'jacket'), kind='stiff', folds=0.8)
        f.form('armF.g', spline([(86, 118), (95, 116), (106, 126), (108, 142), (100, 150), (91, 140), (84, 128)]), 'jacket', k=0.4, lower=0.5, group='armF', clip=['side', 'torso', 'frF'])
        f.creases(['armF', 'armF.g'], [([(86, 125), (94, 134), (103, 145)], (2.2, 1.6, 0), 1.5), ([(90, 125), (98, 132), (105, 141)], (0, 1.8, 0), -0.8)])
        G.sleeve(f, 'armN', SN_, (12.4, 159), (35.4, 180.4), -1, 'jacket', (11.6, 10.4, 9.6, 8.6, 6.8), on=on, cuff=(6, 'jacket'))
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
    y, on = f.at[1], on + ['bail', 'roof']
    f.at = (0, 0)
    c1 = f.ramps['skin'][1]                                  # a fist seen from its knuckles: the first joints face us, the second turn under into the shade, the thumb closes over two of them
    K.slab(f, 'handN', [(47, 144.6), (54, 142.6), (59.4, 139.6), (66, 138.2), (73, 138.8), (79, 141.6), (81, 146), (80, 150.6), (70, 152), (60, 152), (54, 154.4), (47, 156.6)], on=on, cut=SK0)
    K.fingers(f, 'handN', [[(59, 147), (58.8, 151), (60.4, 154.6)], [(64.6, 145.6), (64.4, 151.4), (65.4, 155.8)], [(70.2, 145.2), (70.2, 151.4), (70.8, 156)], [(75.8, 145.8), (76, 151), (76, 154.4)]], (2.7, 2.8, 2.6), (0, -1), on=on, cut=c1, root=2.0)
    K.fin(f, 'handN.t', [(80.4, 147), (81, 152.4), (75.6, 156.2), (68.4, 157)], (3.0, 3.1, 2.8, 2.3), (0, 0, 0), on=on + ['handN'], cut=SK0, root=3.0)
    hd = f.where('handN')                                    # the lamp lights the under edge of his hand, and a little of the coat round it
    rim = hd & ~np.roll(hd, -2, 0) & np.roll(hd, -1, 0) & (f.Y > 150)
    f.val[rim] = np.maximum(f.val[rim], 3.9)
    f.mat[rim] = f.mats.index('flush')
    d = np.hypot((f.X - 69.6) / 1.0, (f.Y - 178) / 1.15)
    for r_, up_ in ((23, 0.35), (18.5, 0.6)):
        q = f.where(['torso', 'frN', 'frF', 'shirt', 'armN']) & (d < r_)
        f.val[q] += up_
        f.mat[q] = f.mats.index('jlit')
    f.at = (0, y)
    G.recuff(f, 'armN')


# his hair: the near side goes back from the temple, behind the ear and down over the shoulder in three locks, one over the other; the far one is a strip behind the cheek
BACK = [(47, 26), (40, 31), (34.6, 41), (32, 54), (31, 66), (31.8, 78), (28.6, 89), (22, 97.4), (16.6, 100), (16.6, 100), (24, 101.4), (30.6, 98.6), (30.6, 98.6), (28, 106), (22.4, 112.6), (22.4, 112.6), (32, 110), (38, 102), (42, 92), (45, 78), (45.4, 62), (46, 46), (51, 34)]
LOCK2 = [(45.6, 30), (40, 38), (37.6, 50), (36.4, 64), (37.4, 78), (36.4, 91), (32.6, 102), (32.6, 102), (39.6, 97.6), (43.6, 88), (44.4, 76), (43, 64), (43.4, 52), (47, 42), (50, 33)]
LOCK1 = [(43.6, 60), (41.4, 70), (42.6, 81), (44.4, 92), (43, 103), (38, 112.4), (38, 112.4), (46.6, 107), (50.6, 97), (49.6, 86), (46.6, 76), (45.6, 66)]
FAR = [(74, 26), (84, 30), (90, 39), (93, 51), (94, 63), (92.4, 74), (93.4, 84), (98, 92.6), (104, 96.6), (104, 96.6), (96, 98), (92.4, 95.6), (92.4, 95.6), (92.6, 101), (95, 106.6), (95, 106.6), (86.6, 103), (81, 95), (78, 84), (76, 60), (74, 40)]
ON = ['face', 'neck', 'neck2', 'nape', 'torso', 'frN', 'frF', 'colN', 'colF', 'shirt', 'armN', 'armF', 'strap', 'scN', 'scF']


def hair_far(f):
    f.mass('hFar', FAR, lower=0.55, on=ON)
    f.creases('hFar', [([(86, 34), (90, 48), (90.6, 62), (88.6, 76)], (0.8, 1.7, 1.2, 0), 1.2), ([(90, 99), (88, 89), (88, 78)], (2.0, 1.6, 0), 1.3), ([(91.4, 78), (93.4, 87), (99, 94)], (0, 1.5, 0), -0.9), ([(86, 56), (87.6, 66), (86, 80)], (0, 1.2, 0), -0.7)])


def hair(f, mourn):
    r = RAMPS['hair']
    f.mass('hBack', BACK, lower=0.5, on=ON)
    f.creases('hBack', [([(33.4, 60), (34.6, 76), (31, 90)], (0, 1.6, 0), -1.0), ([(30, 104), (34, 94), (35.6, 82)], (1.8, 1.5, 0), 1.2), ([(22, 99.6), (29, 94), (33, 84)], (1.2, 1.3, 0), 1.0)])
    f.mass('hNear', LOCK2, lower=-0.1, on=ON + ['hBack'])
    f.creases('hNear', [([(44, 34), (40.6, 46), (39.4, 62), (40, 76)], (0, 1.7, 1.2, 0), -1.2), ([(35.6, 99), (39.4, 90), (40.4, 78)], (1.6, 1.4, 0), 1.2), ([(46.4, 36), (43, 47), (41.8, 60)], (0.8, 1.2, 0), 1.0)])
    f.mass('hLock', LOCK1, lower=0.0, on=ON + ['hBack', 'hNear'])
    f.creases('hLock', [([(43.8, 66), (44.6, 80), (47, 92)], (0, 1.4, 0), -1.1), ([(42, 109), (46.6, 101), (47.6, 91)], (1.5, 1.2, 0), 1.2)])
    f.ink([(37.4, 44), (36.2, 58), (36.8, 74), (36.4, 88), (33.6, 98)], r[0], on=['hNear', 'hBack'])
    f.ink([(42.4, 66), (42.4, 78), (44, 90), (43, 101), (40, 108)], r[0], on=['hNear', 'hBack', 'hLock'])
    if mourn:                                                                # bareheaded: a parting off the middle, the hair laid back to both sides
        T1 = [(69, 18), (58, 17), (47.6, 21), (40, 30), (35.6, 42), (34, 54), (34, 54), (41, 55), (46.4, 47), (50, 39.6), (57, 33.4), (66, 29.6), (70, 27)]
        T2 = [(67, 18), (77, 18), (85, 23), (90.6, 32), (93, 44), (94, 55), (94, 55), (88.6, 52), (83.6, 43), (79, 36), (74, 31), (68, 28)]
        on = ON + ['hBack', 'hNear', 'hFar']
        f.mass('hT2', T2, lower=0.35, on=on)
        f.mass('hT1', T1, on=on)
        f.creases('hT1', [([(68, 22), (56, 25), (46.4, 35), (41, 50)], (0.6, 1.9, 1.6, 0), 1.2), ([(65, 28), (56, 31.6), (49.6, 39)], (0.6, 1.4, 0), 1.0), ([(62, 19.4), (50.6, 24), (43, 34)], (0, 2.4, 0), -1.2), ([(58, 28.6), (50, 33.6), (45, 42)], (0, 1.4, 0), -0.8)])
        f.creases('hT2', [([(70, 22), (80, 26), (86, 35), (89, 48)], (0.6, 1.7, 1.4, 0), 1.2), ([(74, 19.6), (83, 24), (88, 33)], (0, 1.9, 0), -0.9)])
        f.ink([(68, 18.6), (68.6, 23), (67.6, 28)], r[1], on=['hT1', 'hT2'])
        G.ear(f, H, 'earO')
    else:
        G.ear(f, H, 'earO')
        f.lock('hS', [(48, 33), (45.4, 40), (44, 47), (42.6, 56)], (2.4, 3.0, 2.0, 0), 'hair', group='hair', light=(0.4, 0.2, 0.7), cast=((1, 1, 1.0),), cast_on=['face', 'earO'])


def head(f, face, mourn):
    f.form('nape', spline([(64, 30), (48, 30), (41, 44), (39, 64), (41, 84), (47, 97), (64, 101), (80, 97), (87, 84), (89, 64), (87, 44), (80, 30)]), 'hair', k=0.3, lower=2.2, group='nape')
    f.head(19)
    hair_far(f)
    f.form('neck2', spline(both([(64, 78), (56.6, 78), (56, 92), (64, 104)])), 'skin', k=0.45, lower=1.1, group='neck')
    G.bare(f, H, face, skull=mourn, cast_on=['nape', 'neck', 'neck2', 'shirt', 'colN', 'colF'])
    G.features(f, GH if mourn else H, face, PAL, RAMPS['skin'])
    G.nose(f, H, RAMPS['skin'])
    G.brows(f, H, face)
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
    if mourn:
        f.night()
    f.matt = dict(MATT, **({'jacket': (0.5, 0.2)} if mourn else {}))
    f.crisp, f.rough, f.cloth = ('jacket', 'shirt'), 1.0, 'pull'
    turn = f.chest(TORSO, 24)
    body(f, mourn)
    if not mourn:
        wares(f)
    f.build = None
    arms(f, mourn, turn)
    if mourn:
        f.at = (0, -9)
        lantern(f)
        f.at = (0, 0)
    else:
        on = CAN + ['frF', 'colF', 'scF', 'scN', 'neck', 'frN', 'sb133', 'sb117']
        P = K.frame((85.6, 121.6), -40, -1)
        K.slab(f, 'handF', P([(-4, -6), (2, -6.6), (8, -8.6), (13, -8), (14.4, -2), (14, 5), (11.6, 9.6), (6, 9.4), (1, 7), (-4, 6)]), on=on, cut=SK0)
        K.fingers(f, 'handF', [P(q) for q in ([(8, 7.6), (16, 8.2), (18.4, 9.2)], [(8.6, 3.2), (18, 3.6), (20.6, 5)], [(8.6, -1.6), (18.6, -1.4), (21.2, 0)], [(8, -6.2), (17.6, -6.4), (20.4, -5)])], (2.6, 2.8, 2.5), on=on, cut=SK0)
        G.recuff(f, 'armF', 0.35)
        can(f)
        on = CAN + ['hdl', 'tin']                              # through the handle and round it
        K.slab(f, 'handN', [(31, 176), (37, 174), (43, 172.4), (47.4, 173.4), (49, 178), (49, 186), (47.6, 191.4), (43, 192.6), (37, 190), (31, 188)], on=on, cut=SK0)
        K.fingers(f, 'handN', [[(43, 190), (52.4, 190.6), (54.6, 190.6)], [(43, 185.6), (54, 186), (56.6, 186)], [(43, 180.8), (54.6, 181.2), (57.4, 181.2)], [(43, 176), (54.4, 176.4), (57, 176.6)]], (2.5, 2.7, 2.5), (0, -0.6), on=on, cut=SK0)
        K.fin(f, 'handN.t', [(37.4, 177), (44, 172), (51, 173.4), (56, 177.6)], (3.4, 3.1, 2.8, 2.4), (0, 0, 0), on=on + ['handN'], cut=SK0, root=4.4)
        G.recuff(f, 'armN')
    f.lean = LEAN
    head(f, face, mourn)
    T.jaw(f, ('neck', 'neck2', 'nape'))
    T.ends(f, 'hair', [([(34, 72), (30, 81), (24.6, 85)], 2.4), ([(92, 80), (97, 87), (103, 88.6)], 2.4)])
    if not mourn:
        f.at = (0, -4 + G.RIDE.get(face, 0))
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
