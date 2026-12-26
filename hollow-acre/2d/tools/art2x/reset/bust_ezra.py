#!/usr/bin/env python3
"""bust_ezra.py: Ezra Bell's talk-box bust. Feed and stock: he talks to animals more than to people.

The same man as his walking figure (spr/v3/people/ezra.png): an olive tweed cap over a bald head, white hair at his ears,
a white moustache and goatee, amber eyes, weathered skin, a red plaid shirt, a brown waistcoat, and his white hen on his
arm: she sits on his far forearm, his near hand lies on her back. In mourning: bareheaded, black, no hen, both arms down.

  python3 bust_ezra.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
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
BLACK = {'plaid': _K, 'plaid2': _K, 'vest': ['#0c0c11', '#15151c', '#20202a', '#2c2c37', '#3a3a47', '#4c4c5a']}
MATT = {'plaid': (1.0, 0.5), 'plaid2': (1.0, 0.5), 'vest': (0.9, 0.5), 'white': (1.5, 0.7), 'cap': (1.2, 0.6)}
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
STANCE = dict(lean=5.0, slope=-2.0, sway=1.4, turn=1.0)
H = dict(face=[(64, 29), (55, 30), (49.4, 35), (48, 46), (48.4, 57), (49.4, 65), (51, 73), (55, 82.4), (60.4, 88.6), (64, 89.4)], skull=[(64, 21), (56, 22), (50, 26.4), (46.8, 34), (46, 44), (47.4, 54), (52, 61), (64, 63)],
         ear=[(49, 46), (45.6, 43.4), (42, 44.8), (40, 50.6), (41.2, 58.6), (44.4, 63), (49, 61.6)],
         ey=54, ex=49, chin=87, lid='small', my=76, mw=6.2, smile=0.2,
         nose=dict(top=47, base=70.4, bridge=2.0, wing=4.9, ball=4.0, tip=2.4, bump=1.2, red=True),
         brow=dict(pts=[(60.2, 47.4), (55, 44.6), (47.6, 48.8)], w=(1.4, 2.5, 0.6), mat='white', light=(0.4, 0.4, 1.4), far=(0.4, 0.4, 0.9), inner='#4e4a56'),
         stache=dict(pts=[(65.6, 71.6), (58.6, 73), (51.6, 79.4)], w=(2.0, 3.6, 0.4), mat='white', light=(0.45, 0.22, 1.1), far=(0.35, 0.2, 0.6)),
         flush=[(47, 60), (52.6, 59.4), (57, 62.6), (54.6, 67.6), (48, 66.6)], hollow=[(48.6, 62), (53.4, 65.6), (56, 72), (55, 80), (50.6, 73)],
         marks=[([(49, 52), (47.4, 50.6)], (1,), None), ([(49, 54.6), (47, 55)], (1,), None), ([(49.4, 57), (47.6, 58.6)], (1,), None), ([(50.6, 58.4), (54.4, 60), (58.4, 58.6)], (1, 2, 2), None), ([(52, 61.6), (55.6, 62.4)], (2,), None), ([(55.6, 36), (64, 35)], (2,), None), ([(54.6, 39.6), (64, 38.8)], (2,), None), ([(58, 71), (55.4, 74)], (1,), None)],
         mouths0='soft', build=0.9, play=1.5, torso=TORSO, neck=[(62, 76), (53.4, 76), (53, 94), (57, 102), (62, 105)], at_body=(2, 0),
         arms=[[([(25, 114.6), (19.6, 129), (15, 143), (14.6, 156)], (10.6, 10.8, 10.4, 10.2)), ([(14.6, 156), (23, 157.6), (32, 153.6), (41, 146.6)], (10.2, 10.2, 8.8, 7.2))],
               [([(100, 114.6), (105, 128), (109, 143), (109.6, 157)], (10, 10.2, 10, 10)), ([(109.4, 157.4), (103, 166), (93, 170.6), (80, 172)], (10, 10, 8.8, 7.2))]],
         hands=[[(41, 139), (50, 134), (62, 137), (68, 143), (62, 149), (48, 151)], [(80, 165), (70, 162), (59, 162), (55, 168), (61, 175), (72, 179), (80, 179)]])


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
    for y in (152, 172, 192):
        f.form('vb%d' % y, oval((63, y), 2.1, 2.1), 'horn', k=0.9, cast=((1, 1, 1.0),), cast_on='vestN')
    f.form('colN', spline([(50, 86), (50, 86), (44.6, 91), (46, 100), (54, 109), (54, 109), (62, 103.6), (62, 103.6), (55, 95)]), 'plaid', k=0.6, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'front', 'vestN', 'neck'])
    f.form('colF', spline([(77, 86), (77, 86), (81.6, 91), (81, 100), (75, 108), (75, 108), (68, 103.6), (68, 103.6), (73.6, 95)]), 'plaid', k=0.6, lower=0.5, cast=((0, 1, 1.2),), cast_on=['torso', 'front', 'vestF', 'neck'])
    for n in () if mourn else ('colN', 'colF'):
        f.weft(n, [(44, 90), (56, 104)], 9, 4.5, 0.95, dye='plaid2')


SN, SF = (25, 114), (100, 114)


def arms(f, mourn):
    pl = dict(pitch=9, w=4.5, d=0.95, dye='plaid2')
    on = ['torso', 'vestN', 'vestF', 'front', 'vb152', 'vb172', 'vb192']
    if mourn:                                                # his hands lie folded over the head of a stick
        G.sleeve(f, 'armF', SF, (109.6, 155), (79, 170), 1, 'plaid', (10, 9.4, 9, 8, 6.8), on=on, lower=0.45, k=0.6, cuff=(6, 'plaid'))
        G.sleeve(f, 'armN', SN, (14.4, 156), (45, 172.6), -1, 'plaid', (10.4, 9.8, 9.2, 8.2, 6.8), on=on, k=0.6, cuff=(6, 'plaid'))
    else:
        G.sleeve(f, 'armF', SF, (109.4, 156), (82, 170), 1, 'plaid', (10, 9.6, 9.2, 8.4, 7), on=on, lower=0.4, folds=0.9, cuff=(6, 'plaid'))
        f.weft('armF', [(98, 100), (105, 128), (110, 160)], **pl)
        f.weft('armF.cuff', [(110, 158), (82, 170)], pitch=7, w=3, d=0.8, dye='plaid2')
    f.melt([(14, 97), (45, 97), (39, 109), (30, 114), (14, 114)])
    f.melt([(86, 97), (112, 97), (112, 112), (98, 114), (88, 108)])


def stick(f):
    on = ['torso', 'vestN', 'vestF', 'front', 'vb152', 'vb172', 'vb192', 'armN', 'armF']
    f.form('stick', tube([(63, 172), (63.6, 190), (64, 208)], (2.6, 2.4, 2.4)), 'horn', k=0.9, cast=((1, 1, 1.2), (2, 2, 0.6)), cast_on=on)
    f.form('knob', oval((63, 169), 6.6, 4), 'horn', k=0.9, lower=-0.4, cast=((1, 1, 1.0),), cast_on=on + ['stick'])
    G.hand(f, 'hug', 1, (80, 169.6), -8, 1.08, name='sF', on=on + ['stick', 'knob'], cut=SK0, lower=0.2, thumb=False)
    G.hand(f, 'hug', -1, (45.6, 171), -12, 1.1, name='sN', on=on + ['stick', 'knob', 'sF'] + ['sF.f%d' % i for i in range(4)], cut=SK0)
    G.recuff(f, 'armN')
    G.recuff(f, 'armF', 0.4)


def hen(f):
    """the hen: tail, body, breast and neck, her head; her wing in three rows of feathers"""
    h = f.ramps['hen']
    c = dict(cast=((1, 1, 1.4), (2, 3, 0.9)), cast_on=['vestN', 'vestF', 'torso', 'front', 'armF', 'btn', 'vb152', 'vb172'])
    f.form('tail', spline([(68, 134), (62, 131), (58.6, 124), (58.4, 114.6), (62, 107.6), (62, 107.6), (55, 109.6), (51.6, 116), (51.6, 116), (49.6, 113), (45, 112.6), (45, 112.6), (44.4, 118.6), (46, 123), (46, 123), (41.6, 122.4),
                            (38, 125), (38, 125), (42, 129.4), (47.4, 133), (52, 139), (55, 148), (62, 152), (70, 146)]), 'hen', k=0.45, lower=0.2, **c)
    f.creases('tail', [([(51.8, 115), (54.6, 125), (62, 136)], (1.5, 1.3, 0), 1.5), ([(46, 122.6), (50.6, 130), (58, 139)], (1.4, 1.2, 0), 1.4), ([(58, 111), (55.6, 118), (58.6, 128)], (0, 1.3, 0), -0.9), ([(46.6, 115), (49, 121), (54, 129)], (0, 1.2, 0), -0.8)])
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


def forearms(f):
    """the far hand under her breast, the near one along her back: she sits quietly in the crook of his arm"""
    pl = dict(pitch=9, w=4.5, d=0.95, dye='plaid2')
    on = ['vestN', 'vestF', 'torso', 'front', 'hen', 'wing', 'vb152', 'vb172', 'vb192', 'tail']
    G.hand(f, 'low', 1, (80, 170.4), -4, 1.1, name='palm', on=on, cut=SK0, lower=0.2)
    G.recuff(f, 'armF', 0.35)
    G.sleeve(f, 'armN', SN, (14.6, 156), (43, 146), -1, 'plaid', (10.4, 9.8, 9.4, 8.4, 6.8), on=on, folds=0.9, cuff=(6, 'plaid'))
    f.weft('armN', [(27, 100), (19.6, 129), (14, 160)], **pl)
    f.melt([(14, 97), (45, 97), (39, 109), (30, 114), (14, 114)])
    G.hand(f, 'hold', -1, (44, 145.4), 4, 1.1, name='nh', on=on, cut=SK0)
    G.recuff(f, 'armN')


SIDEN = [(48.6, 33), (42, 34), (37.4, 39.6), (34, 47), (30, 51.4), (30, 51.4), (34.6, 52.6), (34.6, 58), (31.6, 63), (31.6, 63), (37.6, 63), (38.6, 69.6), (38.6, 69.6), (43.4, 66), (45.6, 60), (46, 50), (47.6, 42)]
SIDEF = [(79.6, 33), (86, 34), (90.6, 39.6), (93.4, 46), (97.6, 49.6), (97.6, 49.6), (93, 52), (93, 57.4), (95.6, 61.6), (95.6, 61.6), (89.6, 62.4), (88.4, 68), (88.4, 68), (84, 65), (82.4, 59), (82, 50), (80.4, 42)]
GOAT = [(56, 81), (55, 86), (56.6, 92), (57, 96.4), (57, 96.4), (60.6, 95.6), (64.6, 103.6), (64.6, 103.6), (67.4, 96.4), (71, 97.4), (71, 97.4), (72.4, 90), (72.6, 84), (71, 80.4), (64, 82)]


def head(f, face, mourn):
    on = ['colN', 'colF', 'neck', 'torso', 'vestN', 'vestF']
    F.bare(f, H, face, skull=mourn, cast_on=on + ['front'])
    if mourn:                                                # bareheaded: two easy lines over a high forehead
        for y in (33, 38):
            f.fold('skull', [(52, y + 1.6), (64, y), (76, y + 1.6)], w=3, d=0.8, lip=0.4, ends=(0.3, 0.3))
            f.fold('face', [(52, y + 1.6), (64, y), (76, y + 1.6)], w=3, d=0.8, lip=0.4, ends=(0.3, 0.3))
    f.at = (0, F.drop(face))
    f.mass('beard', G.wide(GOAT, 1.0, 2.4), mat='white', on=['face', 'front'] + on)
    f.creases('beard', [([(59.6, 95), (60.4, 89), (58.6, 84)], (1.5, 1.2, 0), 1.2), ([(68.6, 96), (69, 89), (70, 84)], (1.5, 1.2, 0), 1.3), ([(63, 86), (63.6, 93), (64.4, 100)], (0, 1.6, 0), -0.8)])
    f.at = (0, 0)
    f.turn = 1.0
    G.features(f, H, face, PAL, RAMPS['skin'])
    f.at = (1, 0)
    G.under(f, H, face, PAL, ['face', 'beard'])
    G.stache(f, H, face)
    F.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    F.brows(f, H, face)
    f.at = (0, 0)
    e = ['earN', 'earF', 'face'] + on                        # white tufts over his ears, one mass a side with three soft points
    f.mass('hF', G.wide(SIDEF, 0.95), mat='white', lower=0.6, on=e)
    f.mass('hN', G.wide(SIDEN, 0.95), mat='white', on=e)
    f.creases('hN', [([(33.6, 54), (38.6, 50), (43, 43)], (1.6, 1.4, 0), 1.2), ([(36.6, 64), (41, 58), (44.6, 50)], (1.6, 1.4, 0), 1.2)])
    f.creases('hF', [([(94, 53), (89, 49), (84.6, 43)], (1.5, 1.3, 0), 1.1), ([(90.4, 62.6), (87, 57), (83.6, 50)], (1.5, 1.3, 0), 1.1)])


CAP = [(43, 36.4), (39.6, 32), (39.6, 25.6), (44.6, 20), (54, 16.4), (65, 15), (77, 16.4), (86.4, 20.4), (89.6, 26), (88.6, 32), (85, 36.4), (75, 38), (64, 38.4), (53, 38)]
PEAK = [(43, 35.4), (53, 37), (64, 37.6), (75, 37), (85, 35.4), (87.4, 39.6), (83, 43.6), (74, 45.6), (62, 46), (50, 45), (42.6, 42.6), (40.4, 38.6)]


def cap(f):
    """an old flat cap of moss green cloth, small, close to the skull, its peak over his brow; no weave, two flat tones"""
    c = f.ramps['cap']
    hd = ['earN', 'earF', 'face', 'hN', 'hF']
    f.form('peak', spline(G.wide(PEAK, 0.95)), 'cap', k=0.45, lower=0.8, cast=((0, 1, 1.2), (0, 2, 0.8)), cast_on=['nose', 'browN', 'browF'] + hd)
    f.ink([(43, 41.4), (51, 43.8), (62, 44.8), (74, 44.4), (83, 42)], [c[2], c[3], c[4], c[3], c[3], c[2]], on='peak')
    f.form('cap', spline(G.wide(CAP, 0.95)), 'cap', k=0.42, group='cap', cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak'] + hd)
    f.creases('cap', [([(42, 34), (50, 30), (60, 31.6)], (2.2, 1.6, 0), 1.1), ([(87, 33), (79, 28.6), (70, 30.6)], (2.2, 1.5, 0), 1.1), ([(66, 15.4), (70, 22), (68, 28)], (0.4, 1.1, 0), 0.9), ([(57, 18.4), (49, 21.6), (44.4, 27)], (0, 2.2, 0), -1.0)])


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    f.cloth = 'thin'
    f.matt = dict(MATT, **({'plaid': (0.6, 0.4), 'vest': (0.6, 0.4)} if mourn else {}))
    f.at, f.slope, f.sway = (2, 0), STANCE['slope'], STANCE['sway']                # he leans a little toward the hen
    body(f, mourn)
    arms(f, mourn)
    if mourn:
        stick(f)
    else:
        hen(f)
        forearms(f)
    f.at, f.slope, f.lean = (0, 0), 0.0, STANCE['lean']
    head(f, face, mourn)
    if not mourn:
        f.at = (0, -4)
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
