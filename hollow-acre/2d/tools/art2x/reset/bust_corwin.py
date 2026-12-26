#!/usr/bin/env python3
"""bust_corwin.py: Corwin Lusk's talk-box bust, the pedlar who comes on the first of the month with two cans of lamp oil.

The same man as his walking figure (spr/v3/people/corwin.png): a canary cap with a brown peak and a white patch, long ash
hair on his shoulders, heavy dark brows, blue eyes, a pale face with a grey day's beard, a slate jacket over a butter
yellow shirt, and the red oil can, held by its handle. His other hand is on his hip. In mourning: bareheaded, black.

  python3 bust_corwin.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline, oval  # noqa: E402

PID, NAME = 'corwin', 'Corwin Lusk'
SAYS = '\u201cFirst of the month! Two cans of lamp oil, as usual!\u201d'
RAMPS = {
    'skin': ['#614846', '#97736a', '#bd9a88', '#d9b9a2', '#ead3bc', '#f9ebd8'],
    'flush': ['#61403f', '#9b685f', '#c48d7c', '#dfae98', '#eec8b1', '#f9e2cf'],
    'stub': ['#554543', '#7f6863', '#a08a80', '#bba59a', '#d0bfb2', '#e4d7ca'],
    'stub2': ['#5b4745', '#8b6e67', '#ae9284', '#caaf9e', '#ddc9b7', '#eee1d1'],
    'hair': ['#2c2a31', '#45434a', '#66656c', '#888b91', '#adaeac', '#d4d1c8'],
    'brow': ['#1f1517', '#332325', '#493536', '#614a48'],
    'cap': ['#5a3513', '#9a681c', '#cf9628', '#efbd3a', '#fbdb6e', '#fff2b4'],
    'peak': ['#2b1710', '#48291b', '#694029', '#8c5b3a', '#b07e54', '#d2a77a'],
    'jacket': ['#1c1c2a', '#2c3248', '#3f4d68', '#566886', '#7a8ca4', '#a9b7c6'],
    'shirt': ['#6a4320', '#a0752c', '#cfa03c', '#e8c55c', '#f7de88', '#fff3c0'],
    'red': ['#4a141a', '#7a2124', '#a93029', '#cf4a37', '#e97a58', '#f9b48c'],
    'steel': ['#1f222c', '#424a58', '#717b88', '#a4adb5', '#d5dada', '#fcfdfb'],
    'paper': ['#8a7a5e', '#bdac88', '#e2d5b2', '#f7eed2', '#fffbea'],
}
MID = {'skin': 3.7, 'flush': 3.7, 'stub': 3.6, 'stub2': 3.6, 'hair': 2.7, 'brow': 1.8, 'cap': 2.9, 'peak': 2.6, 'jacket': 2.7, 'shirt': 3.0, 'red': 2.8, 'steel': 2.6, 'paper': 2.8}
GAIN = {'skin': 3.0, 'flush': 3.0, 'stub': 3.0, 'stub2': 3.0, 'hair': 4.4, 'brow': 3.0, 'cap': 4.4, 'peak': 4.2, 'jacket': 4.4, 'shirt': 4.2, 'red': 4.4, 'steel': 4.4, 'paper': 3.0}
INNER = {'skin': '#523a38', 'stub': '#523a38', 'stub2': '#523a38'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'cap': _B, 'peak': _B, 'jacket': ['#15141b', '#23222b', '#33333d', '#474752', '#5f606d', '#7f808f'], 'shirt': ['#6d6a76', '#9c99a4', '#c6c3c8', '#e2ddd8', '#f3eee6', '#fffaf1']}
SK0 = '#6b4e49'
PAL = {'b': '#2e2224', 'k': '#101622', 'i': '#24466a', 'j': '#4a86b6', 'J': '#93c6e4', 'w': '#dcdbd6', 'W': '#ffffff', 'q': '#a9a8ab',
       '0': '#614846', '1': '#97736a', '2': '#bd9a88', '3': '#d9b9a2', '4': '#ead3bc', '5': '#f9ebd8', 'm': '#54302f', 'l': '#a27068', 'L': '#c48f82',
       't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540', 'r': '#a93029'}

TORSO = both([(64, 88), (51, 88), (41, 94), (31, 99), (21, 106), (18, 117), (21.6, 131), (26.6, 147), (28.6, 166), (28, 208), (28, 208)])
CAP = both([(64, 9), (54, 9.6), (45.4, 13.4), (40, 20), (38.8, 28), (41, 33.6), (52, 36), (64, 36.6)])
PEAK = both([(64, 34), (53, 35), (45, 38), (41.6, 43), (43.6, 45.8), (52.6, 44), (64, 43.2)])
H = dict(face=[(64, 32), (53, 33), (46.4, 38), (45.6, 49), (46, 60), (47.8, 71), (52.4, 80.4), (59, 86.6), (64, 87.4)],
         skull=[(64, 23.6), (56, 24.4), (49, 28), (44.8, 34.6), (43.6, 43.6), (45, 53.6), (51, 60), (64, 62)],
         ear=[(46.6, 48), (43.2, 46.4), (40, 48.4), (39.2, 52.6), (40.6, 58.4), (43.2, 61.6), (46.6, 60.6)],
         ey=54, ex=48, chin=87, lid='open', my=77, mw=6.8, smile=1.1,
         nose=dict(top=48, base=69, bridge=2.6, wing=5.6, ball=4.2, tip=1.2, bump=0.4),
         brow=dict(pts=[(60.4, 47.4), (54.4, 45), (46.4, 47.8)], w=(1.9, 2.5, 0.5), mat='brow', light=(0.4, 0.3, 0.6), far=(0.4, 0.3, 0.3)),
         marks=[([(51.4, 60), (54.6, 61.2), (58, 60)], (2, 1, 2), None), ([(47.4, 52), (45.8, 51)], (1,), None), ([(47.4, 57), (45.8, 58)], (1,), None), ([(58, 70), (54.8, 73.4), (54, 77.4)], (2, 1, 2), None)],
         torso=TORSO, neck=[(64, 78), (54.6, 78), (54, 94), (58, 102), (64, 105)],
         arms=[[([(25, 114), (16.6, 128), (11.4, 142), (11, 154)], (10.6, 10.8, 10.4, 10)), ([(11, 154), (16, 163), (24, 169), (32, 172)], (10, 9.8, 8.6, 7.2))],
               [([(103, 114), (109, 128), (113.4, 142), (113, 153)], (10.4, 10.6, 10.2, 9.8)), ([(113, 153), (110, 160), (103, 162), (95, 159)], (9.8, 9.6, 8.4, 7))]],
         hands=[[(33, 165), (40, 168), (42, 175), (38, 181), (31, 180)], [(95, 152), (86, 151), (80, 156), (81, 163), (89, 166), (96, 166)]])


def body(f, mourn):
    j, s = f.ramps['jacket'], f.ramps['shirt']
    f.form('torso', spline(TORSO), 'jacket', k=0.58)
    f.plane('torso', [(92, 106), (110, 108), (102, 206), (86, 206), (92, 170), (92, 140)], -0.8, 3)
    f.form('neck', spline(both(H['neck'])), 'skin', k=0.5, lower=1.0)
    # the shirt between the jacket's fronts, open at the neck, a placket and two buttons
    f.form('shirt', spline(both([(64, 104), (57, 98), (49, 93), (47, 104), (51, 130), (54, 160), (54.6, 208), (54.6, 208), (64, 208)])), 'shirt', k=0.35, clip=['torso', 'neck'], cast=((0, -1, 0.8),), cast_on='neck')
    f.plane('shirt', [(66, 104), (80, 100), (78, 208), (68, 208)], -0.7, 1.6)
    f.fold('shirt', [(66.4, 112), (66.8, 150), (66.6, 206)], w=3, d=1.2, lip=0.8, side=-1, ends=(0.02, 0.01))
    for y in (124, 146):
        f.form('sb%d' % y, oval((63.4, y), 1.6, 1.6), 'peak', k=0.9, cast=((1, 1, 1.0),), cast_on='shirt')
    f.fold('shirt', [(52, 168), (60, 172), (72, 170)], w=5, d=1.2, lip=0.7, ends=(0.05, 0.5))
    for n, q, low in (('N', lambda p: p, 0), ('F', mir, 0.7)):
        f.form('fr' + n, spline(q([(47, 91), (47, 91), (38, 96), (30, 101), (24, 112), (26, 140), (27, 208), (27, 208), (55, 208), (55, 208), (54.6, 164), (52.6, 132), (50.4, 112)])), 'jacket', k=0.55, lower=low, body=[spline(TORSO)], clip=['torso', 'shirt'], group='torso', cast=((1, 1, 1.2), (1, 2, 0.8)), cast_on='shirt')
        f.ink(q([(51, 114), (52.8, 132), (54.4, 164), (54.6, 199)]), j[0], on=['frN', 'frF', 'shirt'])
        f.ink(q([(49.4, 116), (51.4, 134), (52.8, 164), (53, 199)]), j[4 if n == 'N' else 3], on='fr' + n)
        f.fold('fr' + n, q([(26, 130), (33, 136), (45, 137)]), w=6, d=1.5, lip=0.8, side=1 if n == 'N' else -1, ends=(0.05, 0.7))
        f.fold('fr' + n, q([(28, 190), (38, 184), (52, 187)]), w=6, d=1.3, lip=0.8, side=1 if n == 'N' else -1, ends=(0.05, 0.6))
        # the jacket's broad collar
        f.form('col' + n, spline(q([(49, 87), (49, 87), (41, 91), (37.6, 98), (43.6, 107), (52.4, 117), (52.4, 117), (56.4, 108), (52, 97)])), 'jacket', k=0.6, lower=low, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'frN', 'frF', 'shirt', 'neck'])
    f.form('patch', oval((82.6, 126), 4.6, 3.2), 'paper', k=0.3, lower=0.3, cast=((1, 1, 1.0),), cast_on='frF')
    f.px('125 80 1-111\n126 81 11-1', {'1': f.ramps['paper'][0]}, on='patch')


def arms(f, mourn):
    if mourn:
        M.arm_down(f, 'armF', (103, 114), 1, 'jacket', (10.4, 10, 7.6), lower=0.6)
        M.arm_down(f, 'armN', (25, 114), -1, 'jacket', (10.6, 10.2, 7.8))
    else:
        on = ['torso', 'frN', 'frF', 'shirt']
        f.form('armF.up', tube(*H['arms'][1][0]), 'jacket', group='armF', lower=0.5, cast=((-1, 1, 1.0),), cast_on=on)
        f.fold('armF', [(98, 124), (104, 131), (115, 134)], w=6, d=1.5, lip=0.7, ends=(0.1, 0.7))
        # the near arm goes back to his hip: the hand lies flat on it, the thumb behind
        f.form('nhand', spline([(30, 164.6), (36, 164), (43, 167.6), (47, 174), (45.4, 181), (38, 184), (31, 181)]), 'skin', k=0.7, group='nhand', cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=on)
        for i, (p, w) in enumerate((([(35, 178), (37.6, 183), (38, 188)], (2.4, 2.4, 1.8)), ([(38.6, 176.6), (42.6, 182), (43.6, 188)], (2.6, 2.6, 1.9)), ([(41, 173.6), (46.4, 178.6), (48.6, 184.6)], (2.6, 2.6, 1.9)), ([(41.6, 170), (48, 173.4), (51.4, 178.4)], (2.5, 2.5, 1.8)))):
            f.form('nhand.f%d' % i, tube(p, w), 'skin', k=0.9, group='nf%d' % i, inner=SK0, cast=((1, 1, 1.4), (1, 2, 0.7)), cast_on=on + ['nhand'])
        f.melt([(28, 162), (42, 164), (44, 176), (32, 180)])
        f.form('armN.up', tube(*H['arms'][0][0]), 'jacket', group='armN', cast=((2, 1, 1.0),), cast_on=on)
        f.form('armN.low', tube(*H['arms'][0][1]), 'jacket', group='armN', cast=((1, 1, 1.4), (1, 3, 0.8)), cast_on=on + ['nhand'])
        f.fold('armN', [(28, 123), (21, 130), (9, 132)], w=6, d=1.5, lip=0.8, side=-1, ends=(0.1, 0.7))
        f.fold('armN', [(21.6, 149), (14, 151), (3, 147)], w=6, d=1.8, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.fold('armN', [(22, 151), (14, 157), (4, 159)], w=6, d=1.6, lip=0.9, side=-1, ends=(0.05, 0.6))
        f.form('cuffN', tube([(27.6, 171.4), (34, 172.6)], (7.8, 7.4), cap=False), 'jacket', cast=((1, 1, 1.2),), cast_on=on + ['nhand'])
    f.melt([(12, 96), (48, 96), (42, 120), (12, 120)])
    f.melt([(80, 96), (116, 96), (116, 120), (86, 120)])


def can(f):
    """the oil can: a red tin with a sloped shoulder, a spout, a cream label; his fist through the handle"""
    on = ['torso', 'frF', 'frN', 'shirt', 'armF', 'patch']
    r = f.ramps['red']
    f.form('spout', tube([(98, 178), (104, 171), (110, 164)], (3, 2.4, 1.9), cap=False), 'red', k=0.9, lower=0.4, cast=((1, 1, 1.2),), cast_on=on)
    f.form('hdl', tube([(77, 176), (76.6, 164), (81, 159.6), (92, 159.6), (96.4, 164), (96, 176)], (1.9, 1.9, 1.9, 1.9, 1.9, 1.9)), 'steel', k=1.0, cast=((1, 2, 1.2),), cast_on=on)
    f.form('top', spline([(75, 174), (75, 174), (99, 174), (99, 174), (106, 183), (106, 183), (68, 183), (68, 183)]), 'red', k=0.4, lower=-0.5, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on + ['spout'])
    f.form('tin', spline([(68, 182), (68, 182), (87, 183.4), (106, 182), (106, 182), (106.6, 210), (106.6, 210), (67.4, 210), (67.4, 210)]), 'red', k=0.5, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on)
    f.ink([(69, 184.6), (87, 186), (105, 184.6)], r[4], on='tin')
    f.plane('tin', [(96, 182), (108, 182), (108, 210), (98, 210)], -1.0, 1.4)
    f.form('label', spline([(75, 190), (75, 190), (87, 191), (99, 190), (99, 190), (99, 212), (99, 212), (75, 212), (75, 212)]), 'paper', k=0.3, inner=r[0])
    f.px('192 86 r\n193 85 rrr\n194 85 rrr\n195 84 rrrrr\n196 84 rrrrr\n197 85 rrr', PAL, on='label')
    # the forearm comes forward; the fist closes on the handle
    f.form('armF.low', tube(*H['arms'][1][1]), 'jacket', group='armF', lower=0.2, cast=((-1, 1, 1.4), (0, 3, 0.8)), cast_on=on + ['hdl', 'top', 'spout'])
    f.fold('armF', [(103, 147), (111, 150), (121, 146)], w=6, d=1.7, lip=0.8, ends=(0.05, 0.6))
    f.fold('armF', [(103, 149), (110, 156), (119, 158)], w=6, d=1.5, lip=0.8, ends=(0.05, 0.6))
    f.form('cuffF', tube([(100.6, 161), (94.6, 158.6)], (7.6, 7.2), cap=False), 'jacket', lower=0.2, cast=((-1, 1, 1.2),), cast_on=on + ['hdl'])
    c = dict(cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=on + ['hdl', 'top', 'fist'])
    f.form('fist', spline([(95.6, 151.6), (88, 150.4), (80.6, 152), (77, 156.4), (78.6, 162), (86, 164.4), (95, 165)]), 'skin', k=0.7, group='fist', lower=0.1, **c)
    for i, (p, w) in enumerate((([(92.6, 158), (92.4, 163), (91.4, 167.6)], (2.4, 2.4, 1.8)), ([(88, 157.6), (87.4, 163.6), (86.4, 169)], (2.6, 2.7, 2.0)), ([(83.4, 157), (82.6, 163), (81.8, 168.4)], (2.7, 2.7, 2.0)), ([(79.4, 156.4), (78.4, 161.4), (78, 165.6)], (2.5, 2.5, 1.9)))):
        f.form('fist.f%d' % i, tube(p, w), 'skin', k=0.95, group='ff%d' % i, inner=SK0, **c)
    f.px('154 80 55\n154 85 55\n155 90 5', PAL, on='fist')
    f.melt([(76, 149), (97, 149), (97, 157.6), (76, 157.6)])


# his long hair: two broad locks a side down to the chest, thinner ones over them, no two of one length
FALL = [('g1', [(83, 36), (90, 52), (91, 74), (86.6, 96), (90, 115)], (3.6, 5.4, 6, 5, 0), (0.28, 0.08, 0.6)), ('g2', [(82, 38), (86, 54), (86, 72), (81.6, 88), (83.6, 103)], (3, 4.4, 4.8, 4, 0), (0.5, 0.08, 0.5)),
        ('h1', [(45, 36), (37.6, 52), (36.6, 74), (41.4, 98), (37, 120)], (3.6, 5.6, 6.4, 5.4, 0), (0.28, 0.09, 1.2)), ('h2', [(46, 38), (42, 54), (41.6, 72), (46.4, 90), (44, 108)], (3, 4.6, 5, 4.2, 0), (0.55, 0.08, 1.1)),
        ('h3', [(44, 42), (36, 58), (33.6, 78), (35.6, 95), (31.6, 106)], (2.4, 3.6, 3.8, 3, 0), (0.45, 0.1, 1.0))]
CROWN = [('w1', [(65, 25), (75, 27), (83, 36), (86.4, 50)], (3.4, 5.4, 5, 2), (0.35, 0.12, 0.6)), ('w2', [(63, 25), (53, 27), (45, 36), (41.4, 50)], (3.4, 5.6, 5, 2), (0.4, 0.14, 1.2)),
         ('w3', [(65, 26), (72, 31), (78, 40), (82, 52)], (3, 4.4, 3.6, 0), (0.4, 0.12, 0.6)), ('w4', [(63, 26), (56, 31), (50, 40), (46, 52)], (3, 4.6, 3.8, 0), (0.42, 0.13, 1.1))]


def head(f, face, mourn):
    f.form('nape', spline(both([(64, 30), (48, 30), (41.6, 42), (40, 62), (42, 86), (50, 98), (64, 100)])), 'hair', k=0.4, lower=1.8, group='nape', clip=None)
    f.form('neck2', spline(both([(64, 78), (55.6, 78), (55.4, 92), (64, 104)])), 'skin', k=0.5, lower=1.0, group='neck')
    F.bare(f, H, face, skull=mourn, cast_on=['nape', 'neck', 'neck2', 'shirt', 'colN', 'colF'])
    f.dye('face', both([(64, 71), (59, 71.6), (55, 70), (50, 65), (45, 62), (47, 76), (56, 87), (64, 90)]), 'stub2')
    f.dye('face', both([(64, 73.4), (59, 74), (54.6, 73), (50, 68), (46, 66), (48, 78), (56, 88), (64, 91)]), 'stub')
    F.features(f, H, face, PAL, RAMPS['skin'])
    F.nose(f, H, RAMPS['skin'])
    F.brows(f, H, face)
    on = ['face', 'skull', 'earN', 'earF', 'neck', 'neck2', 'nape', 'torso', 'frN', 'frF', 'colN', 'colF', 'shirt', 'armN', 'armF'] + [q[0] for q in FALL + CROWN]
    for n, p, w, li in FALL + (CROWN if mourn else []):
        f.lock(n, p, w, 'hair', light=li, lower=0.6 if n in ('g1', 'g2', 'w1', 'w3') else 0, tip=0.4, cast=((1, 1, 1.3), (1, 3, 0.7)), cast_on=on)


def cap(f):
    p, on = f.ramps['peak'], ['face', 'nose', 'browN', 'browF', 'earN', 'earF', 'nape'] + [q[0] for q in FALL]
    f.form('peak', spline(PEAK), 'peak', k=0.6, cast=((0, 1, 1.5), (0, 2, 1.2), (0, 4, 0.8)), cast_on=on)
    f.ink([(45, 42.6), (53, 40.8), (64, 40), (75, 40.8), (83, 42.6)], [p[2], p[3], p[4], p[3], p[2], p[1]], on='peak')
    f.form('cap', spline(CAP), 'cap', k=0.7, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak'] + on)
    f.fold('cap', [(62.4, 9), (54.4, 18), (52, 36)], w=4.6, d=1.2, lip=0.8, side=-1, ends=(0.15, 0.03))
    f.fold('cap', [(65.6, 9), (73.6, 18), (76, 36)], w=4.6, d=1.2, lip=0.8, side=1, ends=(0.15, 0.03))
    f.form('band', spline(both([(64, 31.6), (52, 31), (39.4, 27.6), (39.4, 27.6), (40.4, 33), (40.4, 33), (52, 36.6), (64, 37.2)])), 'peak', k=0.5, body=[spline(CAP)], cast=((0, 1, 1.2),), cast_on='peak')
    f.form('tag', spline([(57.6, 17), (64, 15.6), (70.4, 17), (71, 23), (69.4, 28), (64, 29.4), (58.6, 28), (57, 23)]), 'paper', k=0.3, cast=((1, 1, 1.2),), cast_on='cap')
    f.px('23 63 rr\n24 63 rr\n25 62 rrrr\n26 61 rrrrrr\n27 61 rrrrrr\n28 62 rrrr', PAL, on='tag')


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    body(f, mourn)
    arms(f, mourn)
    if not mourn:
        can(f)
    head(f, face, mourn)
    if not mourn:
        f.at, f.sq = (0, -4 + F.ride(face)), (45, 0.86)            # pressed lower, the peak clear of his brows
        cap(f)
        f.at, f.sq = (0, 0), None
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         36      33 to 36.5
eyes, both alike, width x height     11 x 5  8 to 12 x 4 to 6
iris width                           5       5 to 6
chin to the top of his cap           80      62 to 75; 72 under a hat (his cap stands high)
mouth width                          13      12 to 14
shoulders, deltoid to deltoid        92      96 to 100 (he is spare)
shoulders with sleeves               122     105 to 121 (a hand on his hip)
upper arm, sleeve                    21      22 to 25"""
WHO = 'A travelling pedlar who looks about fifty. He comes on the first of every month with lamp oil, cheerful, always the same.'
HEADBOX = (28, 0, 100, 122)

if __name__ == '__main__':
    M.cli(globals())
