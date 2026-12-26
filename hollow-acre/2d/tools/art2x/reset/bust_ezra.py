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
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline, oval  # noqa: E402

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
BLACK = {'plaid': ['#15141b', '#23222b', '#33333d', '#474752', '#5f606d', '#7f808f'], 'plaid2': ['#0f0e13', '#18171e', '#24232b', '#33323c', '#464651', '#5f606c'], 'vest': _B}
SK0 = '#653a30'
PAL = {'b': '#38221d', 'k': '#1c120a', 'i': '#5a3d18', 'j': '#a27c35', 'J': '#e0bd6a', 'w': '#dedad0', 'W': '#ffffff', 'q': '#a9a49a',
       '0': '#55302a', '1': '#8d5c48', '2': '#b07c60', '3': '#cd9f7e', '4': '#e4c09c', '5': '#f7dcb9', 'm': '#4c1f1e', 'l': '#9d574a', 'L': '#bd7a66',
       'o': '#2a1712', 'y': '#e89b35', 't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = [(48, 90), (38, 95), (28, 100), (19, 107), (16, 118), (20, 134), (26, 150), (28, 170), (27, 206), (27, 206), (98, 206), (98, 206),
         (97, 170), (98, 150), (102, 134), (107, 118), (105, 106), (97, 100), (88, 95), (77, 90)]
VEST_N = [(43, 94), (43, 94), (37, 97), (33, 108), (32, 124), (29, 140), (27, 170), (25, 208), (25, 208), (67, 208), (67, 208), (66.4, 160), (66, 136), (66, 136), (58, 120), (50, 106)]
VEST_F = [(82, 94), (82, 94), (89, 97), (92.6, 108), (94, 124), (97, 140), (98.6, 170), (100, 208), (100, 208), (66.6, 208), (66.6, 208), (66.4, 160), (66.2, 136), (66.2, 136), (72, 120), (78, 106)]
SKULL = [(64, 24), (56, 24.8), (49, 28.4), (45.4, 35), (44, 44), (45.4, 54), (51, 61), (64, 63)]
CAP = both([(64, 12), (52, 12.8), (43, 16.6), (37.4, 23), (36.8, 29.6), (41, 35), (51, 37.6), (64, 38.2)])
PEAK = both([(64, 34.6), (53, 35), (45.4, 37.6), (45, 42), (53, 45), (64, 46)])
H = dict(face=[(64, 30), (53, 31), (46.8, 36), (46, 48), (46.4, 60), (48.6, 71), (53.6, 80), (60, 86.6), (64, 87.4)], skull=SKULL,
         ear=[(47.4, 46), (43, 43.4), (38.6, 45), (36.6, 50.6), (38, 58.6), (41.6, 64), (47.4, 63)],
         ey=54, ex=48, chin=87, lid='open', my=76, mw=6.2, smile=0.2,
         nose=dict(top=48, base=69, bridge=2.4, wing=5.6, ball=4.4, tip=1.8, bump=0.6, red=True),
         brow=dict(pts=[(60.6, 47.6), (54.4, 44.8), (46.2, 48.4)], w=(1.6, 2.5, 0.4), mat='white', light=(0.4, 0.4, 1.4), far=(0.4, 0.4, 0.9), inner='#4e4a56'),
         stache=dict(pts=[(65.6, 70.6), (58, 72), (50, 78)], w=(2.2, 3.8, 0.4), mat='white', light=(0.45, 0.22, 1.1), far=(0.35, 0.2, 0.6)),
         flush=[(47, 60), (52.6, 59.4), (57, 62.6), (54.6, 67.6), (48, 66.6)], hollow=[(47.6, 64), (53, 67), (56.4, 75), (55.4, 81), (50, 77)],
         marks=[([(47.4, 52.6), (45.8, 51.6)], (1,), None), ([(47.4, 55), (45.6, 56.4)], (1,), None), ([(51.6, 60), (54.6, 61.2), (58, 60.2)], (2, 1, 2), None), ([(58, 70), (55.4, 73.6), (54.6, 78)], (2, 1, 2), None)],
         torso=TORSO, neck=[(62, 76), (53.4, 76), (53, 94), (57, 102), (62, 105)], at_body=(2, 0),
         arms=[[([(25, 114.6), (19.6, 129), (15, 143), (14.6, 156)], (10.6, 10.8, 10.4, 10.2)), ([(14.6, 156), (23, 157.6), (32, 153.6), (41, 146.6)], (10.2, 10.2, 8.8, 7.2))],
               [([(100, 114.6), (105, 128), (109, 143), (109.6, 157)], (10, 10.2, 10, 10)), ([(109.4, 157.4), (103, 166), (93, 170.6), (80, 172)], (10, 10, 8.8, 7.2))]],
         hands=[[(41, 139), (50, 134), (62, 137), (68, 143), (62, 149), (48, 151)], [(80, 165), (70, 162), (59, 162), (55, 168), (61, 175), (72, 179), (80, 179)]])


def body(f, mourn):
    f.form('torso', spline(TORSO), 'plaid', k=0.56)
    f.weft('torso', [(65.6, 84), (65.6, 120), (65.6, 206)], 9, 4.5, 0.95, dye='plaid2')
    f.fold('torso', [(23, 128), (30, 134), (40, 135)], w=6, d=1.5, lip=0.7, ends=(0.05, 0.7))
    f.fold('torso', [(101, 128), (94, 134), (85, 135)], w=6, d=1.5, lip=0.6, side=-1, ends=(0.05, 0.7))
    f.form('neck', spline([(50, 76), (76, 76), (77, 98), (66, 112), (51, 98)]), 'skin', k=0.5, lower=0.9)
    f.fold('neck', [(59, 86), (61.4, 96), (65, 106)], w=3.4, d=1.2, lip=0.5, ends=(0.1, 0.2))
    # the shirt's own collar, open one button, and its front
    f.form('front', spline([(52, 100), (66, 109), (78, 100), (78, 100), (72, 130), (67, 142), (62, 130), (52, 100)]), 'plaid', k=0.3, group='torso')
    f.weft('front', [(65.6, 84), (65.6, 120), (65.6, 206)], 9, 4.5, 0.95, dye='plaid2')
    f.ink([(66.4, 109), (66.6, 124), (66.6, 137)], f.ramps['plaid'][0], on='front')
    f.form('btn', oval((63.2, 120), 1.9, 1.9), 'horn', k=0.9, cast=((1, 1, 1.0),), cast_on='front')
    for n, q, low in (('N', VEST_N, 0), ('F', VEST_F, 0.7)):
        f.form('vest' + n, spline(q), 'vest', k=0.6, body=[spline(TORSO)], clip=['torso', 'front', 'neck'], lower=low, cast=((1, 1, 1.2), (1, 2, 0.8)), cast_on=['torso', 'front'])
    f.fold('vestN', [(31, 134), (39, 141), (50, 143)], w=6, d=1.4, lip=0.8, ends=(0.05, 0.7))
    f.fold('vestN', [(30, 186), (39, 180), (50, 180)], w=6, d=1.2, lip=0.7, side=-1, ends=(0.05, 0.6))
    f.fold('vestF', [(96, 184), (87, 178), (76, 179)], w=6, d=1.2, lip=0.6, side=1, ends=(0.05, 0.6))
    for y in (152, 172, 192):
        f.form('vb%d' % y, oval((63, y), 2.1, 2.1), 'horn', k=0.9, cast=((1, 1, 1.0),), cast_on='vestN')
    f.form('colN', spline([(50, 86), (50, 86), (44.6, 91), (46, 100), (54, 109), (54, 109), (62, 103.6), (62, 103.6), (55, 95)]), 'plaid', k=0.6, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'front', 'vestN', 'neck'])
    f.form('colF', spline([(77, 86), (77, 86), (81.6, 91), (81, 100), (75, 108), (75, 108), (68, 103.6), (68, 103.6), (73.6, 95)]), 'plaid', k=0.6, lower=0.5, cast=((0, 1, 1.2),), cast_on=['torso', 'front', 'vestF', 'neck'])
    for n in ('colN', 'colF'):
        f.weft(n, [(44, 90), (56, 104)], 9, 4.5, 0.95, dye='plaid2')


def arms(f, mourn):
    pl = dict(pitch=9, w=4.5, d=0.95, dye='plaid2')
    if mourn:
        M.arm_down(f, 'armF', (100, 114.6), 1, 'plaid', (10, 9.8, 7.4), lower=0.6)
        M.arm_down(f, 'armN', (25, 114.6), -1, 'plaid', (10.6, 10.2, 7.6))
    else:
        f.form('armF.up', tube([(100, 114.6), (105, 128), (109, 143), (109.6, 157)], (10, 10.2, 10, 10)), 'plaid', group='armF', lower=0.4, cast=((-1, 1, 1.0),), cast_on=['torso', 'vestF'])
        f.weft('armF.up', [(98, 100), (105, 128), (109.6, 160)], **pl)
        f.fold('armF', [(94, 124), (101, 131), (112, 134)], w=6, d=1.5, lip=0.7, ends=(0.1, 0.7))
        f.form('armN.up', tube([(25, 114.6), (19.6, 129), (15, 143), (14.6, 156)], (10.6, 10.8, 10.4, 10.2)), 'plaid', group='armN', cast=((2, 1, 1.0),), cast_on=['torso', 'vestN'])
        f.weft('armN.up', [(27, 100), (19.6, 129), (14.6, 158)], **pl)
        f.fold('armN', [(27, 124), (21, 131), (12, 134)], w=6, d=1.5, lip=0.8, side=-1, ends=(0.1, 0.7))
    f.melt([(14, 97), (46, 97), (40, 121), (14, 121)])
    f.melt([(86, 97), (112, 97), (112, 119), (91, 119)])


def hen(f):
    """the hen: tail, body, breast and neck, her head; her wing in three rows of feathers"""
    h = f.ramps['hen']
    c = dict(cast=((1, 1, 1.4), (2, 3, 0.9)), cast_on=['vestN', 'vestF', 'torso', 'front', 'armF', 'btn', 'vb152', 'vb172'])
    for i, (p, w) in enumerate((([(62, 142), (52, 134), (42, 129.4)], (4.6, 4.4, 1)), ([(63, 140), (54, 129), (46.6, 120.6)], (4.8, 4.6, 1)), ([(66, 138), (59.6, 126), (55, 115.6)], (5, 4.6, 1)))):
        f.lock('tail%d' % i, p, w, 'hen', light=(0.5, 0.25, 0.7), lower=0.5 if i < 2 else 0.2, **c)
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
    pl = dict(pitch=9, w=4.5, d=0.95, dye='plaid2')
    sk = RAMPS['skin']
    # the far forearm under her, his hand round her breast
    f.form('low', tube([(109.4, 157.4), (103, 166), (93, 170.6), (82, 172)], (10, 10, 8.8, 7.4)), 'plaid', group='armF', lower=0.2, cast=((0, 2, 1.5), (0, 5, 0.8)), cast_on=['vestN', 'vestF', 'vb172', 'vb192', 'armF.up'])
    f.weft('low', [(112, 152), (103, 166), (82, 172)], **pl)
    f.fold('low', [(99, 158), (106, 163), (116, 164)], w=6, d=1.6, lip=0.9, ends=(0.05, 0.6))
    f.fold('low', [(98, 161), (102, 170), (109, 175)], w=6, d=1.5, lip=0.8, ends=(0.05, 0.6))
    f.form('cuffF', tube([(86, 171.8), (78.4, 172)], (7.8, 7.4), cap=False), 'plaid', lower=0.2, cast=((-1, 1, 1.2),), cast_on=['vestN', 'vestF', 'hen'])
    c = dict(cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['vestN', 'vestF', 'hen', 'wing', 'palm', 'vb172', 'cuffF'])
    f.form('palm', spline([(80, 165.6), (72, 163.4), (64.6, 163.6), (60, 167.6), (62, 173.6), (69, 177.6), (79, 178.4)]), 'skin', k=0.7, group='palm', **c)
    for i, (p, w) in enumerate((([(70, 176), (63, 174.6), (57.6, 170.6)], (2.4, 2.4, 1.8)), ([(68, 172.6), (60, 170.4), (54, 165)], (2.7, 2.7, 2.0)),
                                ([(68, 168.6), (60, 166), (54.6, 159.8)], (2.7, 2.8, 2.1)), ([(70, 165), (63, 162), (58.6, 156.4)], (2.6, 2.6, 2.0)))):
        f.form('palm.f%d' % i, tube(p, w), 'skin', k=0.9, group='pf%d' % i, inner=SK0, **c)
    f.px('170 57 55\n171 58 5\n165 54 5\n166 54 5\n160 55 5\n161 55 5\n157 59 5\n158 59 5', PAL, on='palm')
    f.melt([(66, 160), (80, 160), (80, 180), (68, 180)])
    # the near forearm comes up across him; the hand lies along her back
    f.form('nlow', tube([(14.6, 156), (23, 157.6), (32, 153.6), (39.6, 148)], (10.2, 10.2, 8.8, 7.4)), 'plaid', group='armN', cast=((1, 2, 1.5), (1, 5, 0.8)), cast_on=['vestN', 'torso', 'tail0', 'tail1'])
    f.weft('nlow', [(10, 154), (23, 157.6), (39.6, 148)], **pl)
    f.fold('armN', [(26, 145), (18, 148), (8, 145)], w=6, d=1.8, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.fold('armN', [(26.4, 147), (18, 154), (8, 156)], w=6, d=1.6, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.fold('nlow', [(27, 148), (27, 156), (22, 164)], w=6, d=1.5, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.form('cuffN', tube([(36, 151), (42.4, 145.4)], (7.8, 7.2), cap=False), 'plaid', cast=((1, 1, 1.2),), cast_on=['vestN', 'tail0', 'tail1', 'hen', 'wing'])
    c = dict(cast=((0, 1, 1.4), (1, 2, 0.9)), cast_on=['hen', 'wing', 'tail0', 'tail1', 'tail2', 'vestN', 'nh'])
    f.form('nh', spline([(40, 139.6), (46, 135.4), (53, 134.4), (58.6, 137.6), (59, 144), (54.6, 149), (48, 151.4), (43.6, 151)]), 'skin', k=0.7, group='nh', **c)
    for i, (p, w) in enumerate((([(52, 147.6), (59, 148.4), (64.6, 151.6)], (2.4, 2.4, 1.8)), ([(54, 144.4), (62, 144.4), (69, 147.6)], (2.7, 2.7, 2.0)),
                                ([(54, 140.6), (63, 139.8), (71, 142.6)], (2.7, 2.8, 2.1)), ([(53, 137.2), (61, 135.6), (68, 137.6)], (2.6, 2.6, 2.0)))):
        f.form('nh.f%d' % i, tube(p, w), 'skin', k=0.9, group='nf%d' % i, inner=SK0, **c)
    f.melt([(40, 132), (55.4, 132), (55.4, 152), (40, 152)])
    f.px('135 57 55\n139 58 55\n143 57 55\n137 48 55', PAL, on='nh')


SIDE = [('p1', [(84, 37), (90.4, 41.4), (94.6, 49)], (2.8, 4.2, 0), (0.35, 0.16, 0.6)), ('p2', [(84.4, 43), (90.6, 50), (92, 59.4)], (3, 4.4, 0), (0.4, 0.14, 0.4)),
        ('p3', [(84, 51), (88.4, 58), (86.6, 67)], (3, 3.8, 0), None), ('p4', [(44.6, 37), (38, 40.4), (32.8, 47)], (2.8, 4.4, 0), (0.45, 0.2, 1.0)),
        ('p5', [(44, 43), (36.6, 49), (34.4, 58.6)], (3, 4.6, 0), (0.45, 0.17, 1.0)), ('p6', [(44, 51), (38.8, 58), (40.6, 68)], (3, 4, 0), (0.4, 0.17, 0.8))]
TUFT = [('tF', [(80.8, 34), (84.4, 40), (84.4, 46), (81.4, 51)], (2.6, 3.4, 2.4, 0), (0.35, 0.16, 0.6)), ('tN', [(47.2, 34), (43.6, 40), (43.8, 46.4), (47, 52)], (2.6, 3.4, 2.4, 0), (0.4, 0.2, 1.0))]
BEARD = [('gL', [(59, 80.4), (57.4, 88.4), (62.4, 97.4)], (3, 4.2, 0), (0.45, 0.2, 1.0)), ('gR', [(69, 80.4), (70.8, 88.4), (66.4, 96.6)], (3, 4.2, 0), (0.4, 0.17, 0.5)),
         ('gC', [(64, 79.4), (62.8, 90.4), (65.4, 102.4)], (4.4, 4.8, 0), (0.45, 0.2, 1.1))]


def head(f, face, mourn):
    for n, p, w, li in SIDE:
        f.lock(n, p, w, 'white', light=li, lower=0.6 if n < 'p4' else 0, cast=((1, 1, 1.0),), cast_on=['colN', 'colF', 'neck'] + [q[0] for q in SIDE])
    F.bare(f, H, face, skull=mourn, cast_on=['neck', 'colN', 'colF', 'front'] + [q[0] for q in SIDE])
    if mourn:                                                # bareheaded: two easy lines over a high forehead
        for y in (33, 38):
            f.fold('skull', [(52, y + 1.6), (64, y), (76, y + 1.6)], w=3, d=0.8, lip=0.4, ends=(0.3, 0.3))
            f.fold('face', [(52, y + 1.6), (64, y), (76, y + 1.6)], w=3, d=0.8, lip=0.4, ends=(0.3, 0.3))
    f.at = (0, F.drop(face))
    for n, p, w, li in BEARD:
        f.lock(n, p, w, 'white', light=li, cast=((1, 1, 1.2), (1, 3, 0.8)), cast_on=['face', 'neck', 'colN', 'colF', 'front', 'gL', 'gR'])
    f.at = (0, 0)
    F.eyes(f, H, face, PAL)
    F.marks(f, H, face, RAMPS['skin'])
    F.mouth(f, H, face, PAL, ['face', 'beard'] + [q[0] for q in BEARD])
    F.stache(f, H, face, [q[0] for q in BEARD])
    F.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    F.brows(f, H, face)
    for n, p, w, li in TUFT:
        f.lock(n, p, w, 'white', light=li, lower=0.5 if n == 'tF' else 0, cast=((1, 1, 1.0),), cast_on=['earN', 'earF', 'face'])


def cap(f):
    c = f.ramps['cap']
    hd = ['earN', 'earF', 'tN', 'tF', 'face'] + [q[0] for q in SIDE]
    f.form('peak', spline(PEAK), 'cap', k=0.7, lower=0.2, cast=((0, 1, 1.5), (0, 2, 1.2), (1, 3, 0.8)), cast_on=['nose', 'browN', 'browF'] + hd)
    f.ink([(47, 41), (54.6, 43.4), (64, 44.2), (73.4, 43.4), (81, 41)], [c[2], c[3], c[4], c[3], c[2], c[1]], on='peak')
    f.form('cap', spline(CAP), 'cap', k=0.62, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak'] + hd)
    f.fold('cap', [(37, 29.6), (47, 32.4), (61, 30)], w=5, d=1.4, lip=0.9, side=1, ends=(0.1, 0.6))
    f.fold('cap', [(91, 29.6), (81, 32), (69, 30)], w=5, d=1.4, lip=0.8, side=-1, ends=(0.1, 0.6))
    f.fold('cap', [(61.4, 12), (55, 20), (52, 35)], w=4.6, d=1.2, lip=0.8, side=-1, ends=(0.15, 0.2))
    f.fold('cap', [(66.6, 12), (73, 20), (76, 35)], w=4.6, d=1.2, lip=0.8, side=1, ends=(0.15, 0.2))
    f.glow('cap', (52, 19), 11, 5, 0.7, rot=-16)


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN, DITH)
    f.at = (2, 0)
    body(f, mourn)
    arms(f, mourn)
    if not mourn:
        hen(f)
        forearms(f)
    f.at = (0, 0)
    head(f, face, mourn)
    if not mourn:
        f.at = (0, -3 + F.ride(face))
        cap(f)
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
