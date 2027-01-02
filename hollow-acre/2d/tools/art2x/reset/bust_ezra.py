#!/usr/bin/env python3
"""bust_ezra.py: Ezra Bell's talk-box bust. Feed and stock: he talks to animals more than to people.

The same man as his walking figure (spr/v3/people/ezra.png): an olive tweed cap over a bald head, white hair at his ears,
a white moustache and goatee, amber eyes, weathered skin, a red plaid shirt, a brown waistcoat, and his white hen on his
arm: she sits on his far forearm, his near hand lies on her back. In mourning: bareheaded, black, no hen, both arms down.

  python3 bust_ezra.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_hands as N  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import tube, spline, oval  # noqa: E402

PID, NAME = 'ezra', 'Ezra Bell'
SAYS = '\u201cThey won\u2019t come out while you\u2019re looking at them. Turn your back. Give it a minute.\u201d'
RAMPS = {
    'skin': ['#55302a', '#8d5c48', '#b07c60', '#cd9f7e', '#e4c09c', '#f7dcb9'],
    'flush': ['#552a27', '#8f5043', '#b56d58', '#d08e74', '#e4b093', '#f6d0b2'],
    'white': ['#4e4a56', '#7b7786', '#a5a1ad', '#cecaca', '#ede7df', '#fffaf0'],
    'cap': ['#2c1f16', '#4b4124', '#6d6235', '#8c7e49', '#ad9c65', '#d5c48d'],
    'plaid': ['#43151d', '#6b232a', '#943a36', '#b7543f', '#d27a55', '#eba97a'],
    'plaid2': ['#22101a', '#3a1722', '#57252c', '#75352f', '#924c3b', '#b06a4e'],
    'vest': ['#28161a', '#43291f', '#61402d', '#7e593e', '#9d7552', '#bc956d'],
    'hen': ['#57423c', '#8d7768', '#bba68c', '#ddd0b6', '#f3ebd9', '#fffdf4'],
    'comb': ['#5c1820', '#96282d', '#c9463a', '#e76f52', '#ffa680'],
    'beak': ['#6d3a17', '#b36a22', '#e09a37', '#f7c766', '#ffe7a5'],
    'horn': ['#1f1512', '#46322a', '#7a5f4c', '#b29a80', '#e0d0b8'],
}
MID = {'skin': 3.6, 'flush': 3.6, 'white': 3.6, 'cap': 2.8, 'plaid': 2.9, 'plaid2': 2.9, 'vest': 2.6, 'hen': 3.7, 'comb': 2.4, 'beak': 2.4, 'horn': 2.2}
GAIN = {'skin': 3.4, 'flush': 3.4, 'white': 4.2, 'cap': 4.4, 'plaid': 4.4, 'plaid2': 4.4, 'vest': 4.2, 'hen': 4.0, 'comb': 4.0, 'beak': 4.0, 'horn': 4.0}
DITH = {'cap': 0.42}
INNER = {'skin': '#4a2822', 'white': '#5f5a68', 'hen': '#6b5348', 'comb': '#5c1820'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
_K = ['#101016', '#1b1b23', '#292933', '#373742', '#484854', '#5d5d6a']
BLACK = {'cap': ['#121017', '#1e1c1d', '#2c2a2a', '#3d3a38', '#524e49', '#6b665e'], 'plaid': _K, 'plaid2': _K, 'vest': ['#0c0c11', '#15151c', '#20202a', '#2c2c37', '#3a3a47', '#4c4c5a']}
MATT = {'plaid': (0.5, 0.2), 'plaid2': (0.5, 0.2), 'vest': (0.5, 0.2), 'white': (1.5, 0.7), 'cap': (1.2, 0.6)}
SK0 = '#653a30'
PAL = {'b': '#38221d', 'k': '#1c120a', 'i': '#4e2c14', 'j': '#8a5526', 'J': '#c98f4e', 'w': '#dedad0', 'W': '#ffffff', 'q': '#a9a49a',
       '0': '#55302a', '1': '#8d5c48', '2': '#b07c60', '3': '#cd9f7e', '4': '#e4c09c', '5': '#f7dcb9', 'm': '#4c1f1e', 'l': '#9d574a', 'L': '#bd7a66',
       'o': '#2a1712', 'y': '#e89b35', 't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = [(48, 90), (38, 95), (28, 100), (19, 107), (16, 118), (20, 134), (26, 150), (28, 170), (27, 206), (27, 206), (98, 206), (98, 206),
         (97, 170), (98, 150), (102, 134), (107, 118), (105, 106), (97, 100), (88, 95), (77, 90)]
VEST_N = [(43, 94), (43, 94), (37, 97), (33, 108), (32, 124), (29, 140), (27, 170), (25, 208), (25, 208), (67, 208), (67, 208), (66.4, 160), (66, 136), (66, 136), (58, 120), (50, 106)]
VEST_F = [(82, 94), (82, 94), (89, 97), (92.6, 108), (94, 124), (97, 140), (98.6, 170), (100, 208), (100, 208), (66.6, 208), (66.6, 208), (66.4, 160), (66.2, 136), (66.2, 136), (72, 120), (78, 106)]
SKULL = [(64, 24), (56, 24.8), (49, 28.4), (45.4, 35), (44, 44), (45.4, 54), (51, 61), (64, 63)]
CAP = both([(64, 12), (52, 12.8), (43, 16.6), (37.4, 23), (36.8, 29.6), (41, 35), (51, 37.6), (64, 38.2)])
PEAK = both([(64, 34.6), (53, 35), (45.4, 37.6), (45, 42), (53, 45), (64, 46)])
STANCE = dict(lean=1.6, slope=-2.0, sway=1.4, turn=1.0)
H = dict(typed=True, brows=dict(T.BROWS, worried=(-3.6, 0.2, 3.8, -0.6)), face=[(64, 29), (55, 30), (49.4, 35), (48, 46), (48.4, 57), (49.4, 65), (51, 73), (55, 82.4), (60.4, 88.6), (64, 89.4)], skull=[(64, 21), (56, 22), (50, 26.4), (46.8, 34), (46, 44), (47.4, 54), (52, 61), (64, 63)],
         ear=[(47.4, 47), (44.8, 44.6), (41.8, 45.8), (40.6, 50.4), (41.8, 56.8), (44.2, 60.4), (47, 59)],
         ey=54, ex=50, earin=0.8, earjoin=True, chin=87, lid='small', my=76, mw=6.2, smile=0.2,
         nose=dict(top=47, base=70.4, bridge=2.0, wing=4.9, ball=4.0, tip=2.4, bump=0.8, edge=2, red=True),
         brow=dict(pts=[(60.2, 47.4), (55, 44.6), (47.6, 48.8)], w=(1.4, 2.5, 0.6), mat='white', light=(0.4, 0.4, 1.4), far=(0.4, 0.4, 0.9), inner='#4e4a56'),
         stache=dict(pts=[(65.6, 71.6), (58.6, 73), (51.6, 79.4)], w=(2.0, 3.6, 0.4), mat='white', light=(0.45, 0.22, 1.1), far=(0.35, 0.2, 0.6)),
         flush=[(47, 60), (52.6, 59.4), (57, 62.6), (54.6, 67.6), (48, 66.6)], hollow=[(48.6, 62), (53.4, 65.6), (56, 72), (55, 80), (50.6, 73)],
         marks=[([(49, 52), (47.4, 50.6)], (1,), None), ([(49, 54.6), (47, 55)], (1,), None), ([(49.4, 57), (47.6, 58.6)], (1,), None), ([(50.6, 58.4), (54.4, 60), (58.4, 58.6)], (1, 2, 2), None), ([(52, 61.6), (55.6, 62.4)], (2,), None), ([(55.6, 36), (64, 35)], (2,), None), ([(54.6, 39.6), (64, 38.8)], (2,), None), ([(58, 71), (55.4, 74)], (1,), None)],
         mouths0='soft', mouths='beard8', build=0.9, play=1.1, torso=TORSO, neck=[(62, 76), (53.4, 76), (53, 94), (57, 102), (62, 105)], at_body=(2, 0),
         arms=[[([(25, 114.6), (19.6, 129), (15, 143), (14.6, 156)], (10.6, 10.8, 10.4, 10.2)), ([(14.6, 156), (23, 157.6), (32, 153.6), (41, 146.6)], (10.2, 10.2, 8.8, 7.2))],
               [([(100, 114.6), (105, 128), (109, 143), (109.6, 157)], (10, 10.2, 10, 10)), ([(109.4, 157.4), (103, 166), (93, 170.6), (80, 172)], (10, 10, 8.8, 7.2))]],
         hands=[[(41, 139), (50, 134), (62, 137), (68, 143), (62, 149), (48, 151)], [(80, 165), (70, 162), (59, 162), (55, 168), (61, 175), (72, 179), (80, 179)]])


T.mouths(G, 'beard8', 'bearded', 'beard')


def body(f, mourn):
    f.form('torso', spline(TORSO), 'plaid', k=0.56)
    if not mourn:
        f.weft('torso', [(65.6, 84), (65.6, 120), (65.6, 206)], 9, 4.5, 0.95, dye='plaid2')
    f.creases('torso', [([(23, 124), (30, 131), (39, 133)], (2.6, 1.8, 0), 1.2), ([(101, 124), (94, 131), (86, 132)], (2.4, 1.6, 0), 1.1)])
    f.form('neck', spline([(55, 76), (73.4, 76), (75.4, 98), (66, 112), (52, 98)]), 'skin', k=0.5, lower=0.9)
    f.fold('neck', [(59, 86), (61.4, 96), (65, 106)], w=3.4, d=1.2, lip=0.5, ends=(0.1, 0.2))
    # the shirt's own collar, open one button, and its front
    f.form('front', spline([(52, 100), (66, 109), (78, 100), (78, 100), (72, 130), (67, 142), (62, 130), (52, 100)]), 'plaid', k=0.3, group='torso')
    if not mourn:
        f.weft('front', [(65.6, 84), (65.6, 120), (65.6, 206)], 9, 4.5, 0.95, dye='plaid2')
    f.ink([(66.4, 109), (66.6, 124), (66.6, 137)], f.ramps['plaid'][0], on='front')
    f.form('btn', oval((63.2, 120), 1.9, 1.9), 'horn', k=0.9, cast=((1, 1, 1.0),), cast_on='front')
    for n, q, low in (('N', VEST_N, 0), ('F', VEST_F, 0.7)):
        f.form('vest' + n, spline(q), 'vest', k=0.6, body=[spline(TORSO)], clip=['torso', 'front', 'neck'], lower=low, cast=((1, 1, 1.2), (1, 2, 0.8)), cast_on=['torso', 'front'])
    f.creases('vestN', [([(32, 130), (40, 138), (51, 140)], (2.4, 1.7, 0), 1.2), ([(29, 188), (40, 181), (53, 181)], (2.2, 1.5, 0), 1.0), ([(65, 150), (55, 154), (44, 153)], (1.6, 1.3, 0), 0.9)])
    f.creases('vestF', [([(97, 186), (87, 179), (76, 180)], (2.2, 1.5, 0), 1.0)])
    for y in (152, 172) if mourn else (152, 172, 192):
        f.form('vb%d' % y, oval((63, y), 2.1, 2.1), 'horn', k=0.9, cast=((1, 1, 1.0),), cast_on='vestN')
    f.form('colN', spline([(50, 86), (50, 86), (44.6, 91), (46, 100), (54, 109), (54, 109), (62, 103.6), (62, 103.6), (55, 95)]), 'plaid', k=0.6, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'front', 'vestN', 'neck'])
    f.form('colF', spline([(77, 86), (77, 86), (81.6, 91), (81, 100), (75, 108), (75, 108), (68, 103.6), (68, 103.6), (73.6, 95)]), 'plaid', k=0.6, lower=0.5, cast=((0, 1, 1.2),), cast_on=['torso', 'front', 'vestF', 'neck'])
    if mourn:                                                # in black the shirt is buttoned up to his neck
        f.form('stock', spline([(52, 95), (58, 98.6), (66, 100), (74, 98.6), (79, 95), (79, 95), (76, 106), (66.4, 115), (57, 106)]), 'plaid', k=0.4, lower=-0.3, cast=((0, 1, 1.0),), cast_on=['front', 'neck', 'colN', 'colF'], clip=['front', 'neck', 'torso'])
        f.ink([(66.4, 101), (66.6, 112)], f.ramps['plaid'][0], on='stock')
    for n in () if mourn else ('colN', 'colF'):
        f.weft(n, [(44, 90), (56, 104)], 9, 4.5, 0.95, dye='plaid2')


SN, SF = (25, 114), (100, 114)


def arms(f, mourn, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    pl = dict(pitch=9, w=4.5, d=0.95, dye='plaid2')
    on = ['torso', 'vestN', 'vestF', 'front', 'vb152', 'vb172', 'vb192']
    if mourn:                                                # one hand on the crook of his stick, the other in his pocket
        G.sleeve(f, 'armF', SF_, (106, 153), (86, 181), 1, 'plaid', (9.2, 8.8, 8.4, 7.8, 7), on=on, lower=0.45, k=0.6)
        G.pocket(f, 'armF', [(74, 168), (85, 172.4), (98, 174.6)], 'vest', ['vestN', 'vestF', 'torso'], TORSO)
        G.sleeve(f, 'armN', SN_, (13.6, 156), (37, 170), -1, 'plaid', (11.4, 10.6, 9.8, 8.6, 7), on=on, k=0.6, cuff=(6, 'plaid'))
    else:
        G.sleeve(f, 'armF', SF_, (106, 151.6), (87.6, 168.6), 1, 'plaid', (9.2, 8.8, 8.6, 7.9, 6.7), on=on, lower=0.4, folds=0.9, cuff=(6, 'plaid'))
        f.weft('armF', [(92, 98), (100, 124), (107, 156)], **pl)
        f.weft('armF.cuff', [(107, 152), (87.6, 168.6)], pitch=7, w=3, d=0.8, dye='plaid2')
    f.melt([(14, 97), (45, 97), (39, 109), (30, 114), (14, 114)])
    f.melt([(86, 97), (112, 97), (112, 112), (98, 114), (88, 108)])


def stick(f):
    on = ['torso', 'vestN', 'vestF', 'front', 'vb152', 'vb172', 'vb192', 'armN', 'armF']
    # one piece from the floor to the end of its crook, seen on both sides of his fist
    f.form('stick', tube([(49, 210), (49, 194), (49.2, 181), (52.6, 174.6), (60, 172), (67.6, 173), (72.6, 177.6), (73.4, 183.4), (72.4, 187)], (3.1, 3.1, 3.2, 3.3, 3.4, 3.4, 3.3, 3.2, 3.0)), 'horn', k=1.0, lower=-0.5, cast=((1, 1, 1.4), (2, 2, 0.8)), cast_on=on)
    f.form('ferr', tube([(49, 186), (49, 189.6)], (3.7, 3.7), cap=False), 'horn', k=1.0, lower=-1.6, cast=((0, 1, 1.2),), cast_on=['stick'])
    on = on + ['stick', 'ferr']
    K.fin(f, 'sN.t', [(58, 166), (65, 167.6), (70.4, 170.6)], (3.0, 2.9, 2.4), (0, 0), on=on, cut=SK0)
    K.slab(f, 'sN', [(32, 164), (38, 162.4), (45, 160), (53, 159), (60, 160.6), (64, 165), (63.6, 170), (53, 171), (44, 172), (38, 175.6), (32, 176)], on=on, cut=SK0)
    K.fingers(f, 'sN', [[(45.4, 166.4), (45.2, 174), (46, 177)], [(50.8, 165), (50.8, 175), (51.6, 178.4)], [(56, 164.6), (56.2, 175), (57, 178.4)], [(61, 165.6), (61.6, 174), (62, 177.4)]], (2.5, 2.7, 2.4), on=on, cut=SK0)
    G.recuff(f, 'armN')


def hen(f):
    """the hen: tail, body, breast and neck, her head; her wing in three rows of feathers"""
    h = f.ramps['hen']
    c = dict(cast=((1, 1, 1.4), (2, 3, 0.9)), cast_on=['vestN', 'vestF', 'torso', 'front', 'armF', 'btn', 'vb152', 'vb172'])
    # her tail: five round feathers, each over the last, from one root
    for i, (tip, w) in sorted(enumerate((((44.6, 133.6), 3.6), ((36.4, 122.4), 4.6), ((47, 116.6), 4.0), ((51.4, 101.6), 5.4), ((62.4, 110.2), 4.4), ((69.6, 118.6), 3.4))), key=lambda q: -(q[0] % 2)):      # six, no two of one length or width, the long ones lie behind
        rt = (63 + i * 1.6, 150 - i * 0.6)
        m = ((tip[0] + rt[0]) / 2 - 1.6 + i * 0.5, (tip[1] + rt[1]) / 2 - 2.0)
        f.form('tail.f%d' % i, tube([rt, m, (tip[0] + (m[0] - tip[0]) * 0.2, tip[1] + (m[1] - tip[1]) * 0.2)], (2.2, w * 0.92, w)), 'hen', k=0.4, group='tl%d' % i, inner=h[1], lower=(0.7, 1.3, 0.8, 1.5, 0.9, 1.6)[i], **c)
        f.fold('tail.f%d' % i, [tip, m, rt], w=2.2, d=1.0, lip=0.7, side=-1, ends=(0.12, 0.3))
        f.ink([(tip[0] + (m[0] - tip[0]) * 0.1, tip[1] + (m[1] - tip[1]) * 0.1), m], [h[2], h[2], h[1]], on='tail.f%d' % i)
    for i, q in ((1, [(33, 118), (39, 117), (41, 124), (35, 127)]), (3, [(46, 97), (55, 96), (56.6, 103), (48, 106)])):      # dusky ends on the long two
        f.plane('tail.f%d' % i, q, -1.1, 0.8)
    f.plane('tail', [(56, 128), (72, 124), (72, 152), (54, 148)], -0.9, 2.0)
    f.form('hen', spline([(57, 138), (54.6, 147), (57, 157), (66, 165), (79, 167.4), (91, 163), (98, 153), (99.4, 140), (100.6, 129), (101.6, 121), (100, 113.6), (94.4, 109.6), (88.4, 111), (85, 117), (82.6, 126),
                          (76, 134), (66, 136.6)]), 'hen', k=0.62, **c)
    f.plane('hen', [(56, 154), (68, 160), (82, 161), (96, 152), (96, 166), (76, 172), (56, 164)], -1.0, 1.6)
    f.plane('hen', [(97, 122), (104, 120), (102, 150), (94, 160), (96, 140)], -0.9, 1.0)
    for a, b, d in (((88, 124), (93, 127), (98, 124)), ((86, 130), (92, 133.6), (99, 130)), ((88, 139), (93, 142), (98, 139)), ((90, 148), (94, 150), (97.6, 147))):
        f.ink([a, b, d], [h[3], h[2], h[2], h[3]], on='hen')
    f.form('wing', spline([(62, 140), (72, 136), (83, 138), (89, 145), (88, 152), (81, 158), (70, 159), (61, 155), (56, 148)]), 'hen', k=0.6, cast=((0, 1, 1.3), (1, 2, 0.9)), cast_on='hen')
    for y, xs in ((143.6, (66, 73, 80)), (149, (62.6, 69.6, 76.6, 83.4)), (154, (66, 73, 80))):
        for x in xs:                                     # each feather a small round edge with its shade under it
            f.fold('wing', [(x - 3.6, y - 1.6), (x - 1, y + 1.6), (x + 2.6, y + 1), (x + 3.8, y - 2)], w=2.6, d=1.5, lip=0.8, side=1, ends=(0.2, 0.2))
    # her head: comb, wattle, beak, an amber eye
    f.form('comb', spline([(88.4, 111.6), (87.6, 106.6), (90, 104.6), (91.6, 107), (93, 102.6), (95.4, 102.6), (96, 106), (98.6, 103.8), (100.4, 106.2), (99.6, 111), (94, 111.6)]), 'comb', k=0.9, **c)
    f.form('beak', spline([(99.6, 114), (99.6, 114), (104, 115.4), (107.6, 118.6), (107.6, 118.6), (103, 119.8), (99.4, 119.8), (99.4, 119.8)]), 'beak', k=0.8, **c)
    f.form('wattle', spline([(97.6, 120), (101.4, 120), (101.6, 124.6), (99.4, 127.4), (97.2, 124.6)]), 'comb', k=0.9, lower=0.3, cast=((1, 1, 1.0),), cast_on=['hen', 'armF'])
    f.px('115 94 ooo\n116 93 oyoWo\n117 93 oyooo\n118 94 ooo\n117 101 ooooo\n113 92 -2222'.replace('ooooo', 'ooo'), dict(PAL, **{'2': h[2]}), on=['hen', 'beak'])


def forearms(f, turn):
    """the far hand under her breast, the near one along her back: she sits quietly in the crook of his arm"""
    pl = dict(pitch=9, w=4.5, d=0.95, dye='plaid2')
    on = ['vestN', 'vestF', 'torso', 'front', 'hen', 'wing', 'vb152', 'vb172', 'vb192', 'tail']
    hn = ['hen', 'wing', 'tail']                             # the hand goes in under her: her feathers lie over it, only the thumb comes up in front
    K.slab(f, 'palm', [(90, 162), (82, 161), (74, 163), (68, 168), (69, 174.6), (76, 176.6), (84, 175), (90, 173)], on=on, cut=SK0, minus=hn)
    K.fingers(f, 'palm', [[(76, 172.8), (67, 173), (62.4, 170.6)], [(76, 168.6), (66, 168.8), (60.4, 166)]], (2.8, 2.9, 2.7), (0, -1), on=on, cut=SK0, minus=hn)
    K.slab(f, 'palm.h', [(87.6, 163), (83, 160.6), (79.4, 162.4), (77.6, 168), (79, 174.6), (85, 176), (91, 174)], on=on, cut=SK0, group='palm', lit=0.3)      # the ball of his thumb, in front of her
    K.fin(f, 'palm.t', [(85, 164.6), (79, 158.8), (75.4, 152.4)], (3.7, 3.2, 2.6), (0, 0), on=on + ['palm'], cut=SK0, root=4.6)
    G.recuff(f, 'armF', 0.35)
    G.sleeve(f, 'armN', turn(*SN, 0), (13.8, 159.4), (43.6, 146.4), -1, 'plaid', (11.4, 10.8, 10.2, 9, 7.1), on=on, folds=0.9, cuff=(6, 'plaid'))
    f.weft('armN', [(26, 102), (19, 132), (13, 164)], **pl)
    f.melt([(14, 97), (45, 97), (39, 109), (30, 114), (14, 114)])
    K.slab(f, 'nh', [(39, 142), (45, 139.6), (52, 137.4), (57.6, 138.6), (60, 143), (60, 149), (57.4, 154), (51, 155), (45, 153.6), (39, 153)], on=on, cut=SK0)
    K.fingers(f, 'nh', [[(54, 152), (62.4, 154.6), (65.6, 158)], [(55, 148.4), (66, 150.6), (69.6, 154.6)], [(55.4, 144.4), (67.4, 145.8), (71.6, 149.6)], [(54.6, 140.4), (66, 140.8), (70.4, 143.8)]], (2.5, 2.7, 2.4), on=on, cut=SK0)
    K.fin(f, 'nh.t', [(47, 142.6), (53, 136), (60, 133)], (3.4, 3.1, 2.5), (0, 0), on=on + ['nh'], cut=SK0, root=4.4)
    G.recuff(f, 'armN')


# turned to the right: the near tuft goes back from the temple behind his ear, the far one is a strip behind the cheek (drawn before the face)
SIDEN = [(52, 31), (46, 31), (40, 34), (36, 40), (33.6, 47), (29, 51.4), (29, 51.4), (34, 53), (34.4, 58.6), (31, 64.4), (31, 64.4), (37, 64), (39, 69.4), (39, 69.4), (43.4, 65.6), (45.6, 58), (47.4, 48), (51, 40)]
SIDEB = [(50, 38.6), (45, 38), (40, 40.4), (36.6, 44.6), (31.6, 47.4), (31.6, 47.4), (35.4, 50), (33, 55.6), (30, 58.4), (30, 58.4), (35.4, 59.4), (35.4, 64.4), (33.6, 68), (33.6, 68), (39.4, 67.4), (43.4, 63), (45.6, 57), (46.6, 49)]      # bareheaded: it begins thin, over the ear
SIDEF = [(76, 31), (83, 32), (88, 37.6), (90.4, 44.6), (95, 48.4), (95, 48.4), (90.6, 51), (90.4, 56.4), (93, 60.6), (93, 60.6), (87, 62), (85, 67.6), (85, 67.6), (80, 65), (77, 56), (75, 44)]
GOAT = [(57.4, 79.6), (53.6, 81.4), (52.4, 85.6), (54, 90.4), (57.4, 95), (58, 100.6), (58, 100.6), (61.8, 99), (65.4, 107), (65.4, 107), (68.4, 99.4), (72, 100.6), (72, 100.6), (73, 94.4), (75.4, 89.4), (75.4, 84.4), (73.4, 80.8), (69.4, 79.4), (66.6, 81.6), (61, 81.6)]


def head(f, face, mourn):
    on = ['colN', 'colF', 'neck', 'torso', 'vestN', 'vestF']
    e = ['earN', 'earF', 'face'] + on                        # white tufts over his ears, one mass a side with three soft points
    f.val[f.where(['neck'])] -= 1.6
    f.head(17)
    f.mass('hF', SIDEF, mat='white', lower=0.7, on=e)
    f.creases('hF', [([(92, 50), (87, 47), (82, 40)], (1.5, 1.3, 0), 1.1), ([(88, 61.6), (85, 56), (81, 48)], (1.5, 1.3, 0), 1.1)])
    G.bare(f, H, face, skull=mourn, cast_on=on + ['front', 'stock', 'hF'])
    if mourn:                                                # bareheaded: two easy lines over a high forehead
        for y in (33, 38):
            f.fold('skull', [(52, y + 1.6), (64, y), (76, y + 1.6)], w=3, d=0.8, lip=0.4, ends=(0.3, 0.3))
            f.fold('face', [(52, y + 1.6), (64, y), (76, y + 1.6)], w=3, d=0.8, lip=0.4, ends=(0.3, 0.3))
    f.at = (0, F.drop(face))
    f.mass('beard', GOAT, mat='white', on=['face', 'front', 'stock'] + on)
    f.creases('beard', [([(60.6, 99), (60.4, 92), (57.4, 85)], (1.7, 1.4, 0), 1.3), ([(69.6, 99.6), (70, 92), (72, 86)], (1.6, 1.3, 0), 1.3), ([(63.4, 88), (64, 96), (65, 103)], (0, 1.8, 0), -0.9), ([(55, 83), (55.4, 88), (57.4, 92)], (0, 1.4, 0), -0.7)])
    f.at = (0, 0)
    G.features(f, H, face, PAL, RAMPS['skin'])
    G.under(f, H, face, PAL, ['face', 'beard'])
    G.stache(f, H, face)
    G.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    G.brows(f, H, face)
    f.at = (0, 0)
    f.mass('hN', SIDEB if mourn else SIDEN, mat='white', on=e)
    f.creases('hN', [([(32, 52), (38, 47), (45, 37)], (1.5, 1.5, 0), 1.3), ([(34, 63), (38.6, 57), (43, 45)], (1.6, 1.4, 0), 1.3), ([(39.4, 68), (42, 61), (44, 52)], (1.2, 1.1, 0), 1.0), ([(35, 45), (40, 38), (47, 34)], (0, 1.6, 0), -0.9), ([(35.6, 60), (39.6, 52), (45, 41)], (0, 1.3, 0), -0.8)])
    T.ends(f, 'white', [([(88, 42), (93, 43), (98, 40.6)], 2.4)] + ([] if mourn else [([(40, 38), (34, 41.6), (27.6, 41)], 2.6)]), prefix='wh')
    if mourn:
        f.melt([(44, 34), (52, 34), (52, 46), (44, 46)])
    G.ear(f, H, 'earO')
    if not mourn:
        f.lock('hS', [(51, 34), (47.4, 39), (44.6, 44), (42, 50)], (2.4, 3.2, 2.2, 0), 'white', group='hair', light=(0.4, 0.2, 0.7), cast=((1, 1, 1.0),), cast_on=['face', 'earO'])


CAP = [(43, 36.4), (39.6, 32), (39.6, 25.6), (44.6, 20), (54, 16.4), (65, 15), (77, 16.4), (86.4, 20.4), (89.6, 26), (88.6, 32), (85, 36.4), (75, 38), (64, 38.4), (53, 38)]
PEAK = [(43, 35.4), (53, 37), (64, 37.6), (75, 37), (85, 35.4), (87.4, 39.6), (83, 43.6), (74, 45.6), (62, 46), (50, 45), (42.6, 42.6), (40.4, 38.6)]


def cap(f):
    """an old flat cap of moss green cloth, small, close to the skull, its peak over his brow; no weave, two flat tones"""
    c = f.ramps['cap']
    hd = ['earN', 'earO', 'face', 'hN', 'hF', 'hS']
    f.form('peak', spline(G.wide(PEAK, 0.95)), 'cap', k=0.45, lower=0.8, cast=((0, 1, 1.2), (0, 2, 0.8)), cast_on=['nose', 'browN', 'browF'] + hd)
    f.ink([(43, 41.4), (51, 43.8), (62, 44.8), (74, 44.4), (83, 42)], [c[2], c[3], c[4], c[3], c[3], c[2]], on='peak')
    f.form('cap', spline(G.wide(CAP, 0.95)), 'cap', k=0.42, group='cap', cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak'] + hd)
    f.creases('cap', [([(42, 34), (50, 30), (60, 31.6)], (2.2, 1.6, 0), 1.1), ([(87, 33), (79, 28.6), (70, 30.6)], (2.2, 1.5, 0), 1.1), ([(66, 15.4), (70, 22), (68, 28)], (0.4, 1.1, 0), 0.9), ([(57, 18.4), (49, 21.6), (44.4, 27)], (0, 2.2, 0), -1.0)])


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    if mourn:
        f.night()
    f.cloth = 'pull'
    f.matt = dict(MATT, **({'plaid': (0.5, 0.2), 'vest': (0.5, 0.2)} if mourn else {}))
    f.at, f.slope, f.sway = (2, 0), STANCE['slope'], STANCE['sway']                # he leans a little toward the hen
    f.crisp, f.rough = ('plaid', 'vest'), 0.9
    turn = f.chest(TORSO, 22)
    body(f, mourn)
    f.build = None
    arms(f, mourn, turn)
    if mourn:
        stick(f)
    else:
        hen(f)
        forearms(f, turn)
    f.at, f.slope, f.lean = (0, 0), 0.0, STANCE['lean']
    head(f, face, mourn)
    T.jaw(f, ('neck',))
    f.val[f.where('neck') & (f.Y > np.nonzero(f.where('face'))[0].max() + 1)] -= 0.9      # his throat in the beard's shade; nothing beside the face is touched
    if not mourn:
        f.at = (0, -4 + G.RIDE.get(face, 0))
        cap(f)
        f.at = (0, 0)
    f.lean = 0.0
    return f


MEASURES = """measure                              his     the table (men; old man)
face width at the eyes, skin         36      33 to 36.5; 36
eyes, both alike, width x height     11 x 5  8 to 12 x 4 to 6
iris width                           5       5 to 6
chin to the top of his cap           75      62 to 75; 72 under a hat
mouth width                          12      12 to 14
shoulders, deltoid to deltoid        96      96 to 100; 89
shoulders with sleeves               115     105 to 121; 100
upper arm, sleeve                    21      22 to 25"""
WHO = 'A weathered old man of about seventy who sells feed and keeps stock. He is easy with animals and short with people.'
HEADBOX = (28, 6, 108, 126)

if __name__ == '__main__':
    M.cli(globals())
