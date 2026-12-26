#!/usr/bin/env python3
"""bust_gideon.py: Gideon Brannock's talk-box bust. The blacksmith who never looks up from his work.

The same man as his walking figure (spr/v3/people/gideon.png): dark brown skin, black hair cropped close, a short full
black beard, heavy lids, a soot-brown shirt rolled over big forearms, a saddle-leather apron, a red neckcloth, his
hammer. He weighs it in both hands and looks at it, not at you: the near fist on the haft, the far palm under the head.
In mourning: a charcoal coat, a white collar, both arms down, no hammer.

  python3 bust_gideon.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline, oval  # noqa: E402

PID, NAME = 'gideon', 'Gideon Brannock'
SAYS = '\u201c(He doesn\u2019t look up.) Leave it. Tuesday.\u201d'
RAMPS = {
    'skin': ['#321819', '#52302a', '#724738', '#925f4a', '#b07c60', '#d2a283'],
    'flush': ['#341617', '#582c27', '#7c4438', '#9a5b49', '#b6785f', '#d6a083'],
    'hair': ['#0f0e13', '#1a181e', '#28262d', '#38363e', '#4e4c55', '#6f6d76'],
    'shirt': ['#221618', '#3a2927', '#54403a', '#6f594e', '#8d7667', '#ad9786'],
    'apron': ['#371a14', '#5e3220', '#875334', '#aa7546', '#c9985f', '#e6c08a'],
    'scarf': ['#451320', '#6f212c', '#9c3937', '#c25947', '#de8262', '#f5b48c'],
    'wood': ['#38231a', '#5f412b', '#8a6541', '#b18b5b', '#d8ba86'],
    'steel': ['#1b1d26', '#373d49', '#5d6672', '#8b949c', '#bcc4c6', '#f0f4f2'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
    'linen': ['#6d6a76', '#9c99a4', '#c6c3c8', '#ebe6df', '#fffaf1'],
}
MID = {'skin': 3.3, 'flush': 3.3, 'hair': 2.2, 'shirt': 2.6, 'apron': 2.7, 'scarf': 2.7, 'wood': 2.5, 'steel': 2.6, 'brass': 2.6, 'linen': 3.0}
GAIN = {'skin': 4.0, 'flush': 4.0, 'hair': 4.2, 'shirt': 4.4, 'apron': 4.4, 'scarf': 4.8, 'wood': 4.0, 'steel': 5.0, 'brass': 4.0, 'linen': 3.4}
DITH = {'hair': 0.5}
INNER = {'skin': '#2a1315', 'linen': '#6d6a76'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'shirt': _B, 'apron': _B}
SK0 = '#46251f'
PAL = {'b': '#170d10', 'k': '#120b0c', 'i': '#2a1710', 'j': '#6e3f24', 'J': '#a8683c', 'w': '#cfc6ba', 'W': '#fffdf6', 'q': '#968c86',
       '0': '#321819', '1': '#52302a', '2': '#724738', '3': '#925f4a', '4': '#b07c60', '5': '#d2a283', 'm': '#2a1012', 'l': '#8a4a40', 'L': '#b0705f', 't': '#e6dccb', 'u': '#22090c', 'g': '#6f3833'}

TORSO = [(46, 86), (35, 92), (24, 98), (14, 105), (11, 117), (15, 132), (21, 148), (24, 166), (24, 206), (24, 206), (101, 206), (101, 206),
         (101, 166), (104, 148), (109, 132), (113, 117), (110.6, 104.6), (100, 97), (89, 91), (78, 86)]
APRON = [(42, 117), (42, 117), (62, 119.4), (84, 116), (84, 116), (88, 134), (94, 148), (102, 157), (102, 157), (102, 208), (102, 208), (23, 208), (23, 208), (23, 159), (23, 159), (33, 150), (39, 136)]
HAIRLINE = both([(64, 32.6), (55, 33), (48.8, 36), (47.4, 43), (46.6, 51), (41, 51), (40.6, 40), (43, 29.6), (51, 22), (64, 19.4)])
H = dict(face=[(64, 29), (55, 29.6), (47.6, 33), (45, 41), (44.6, 51), (45.4, 62), (47.4, 73), (52.4, 82), (60, 88), (64, 88.4)],
         skull=[(64, 25), (56, 25.8), (49, 29.4), (44, 36), (42.6, 45), (44, 55), (51, 62), (64, 64)],
         ear=[(46.2, 48), (42.6, 46), (39.2, 48), (38.4, 53), (40, 59), (43, 62.4), (46.2, 61.6)], earmat='skin', group='hair', lipmat='skin',
         ey=54, ex=48, chin=88, lid='heavy', gain=3.2, my=77, mw=6.8, smile=0.0,
         nose=dict(top=47, base=69, bridge=3.0, wing=7.0, ball=4.6, tip=0.8),
         brow=dict(pts=[(60.4, 45.6), (54, 44), (46, 46.2)], w=(1.7, 1.9, 0.4), mat='hair', light=None),
         stache=dict(pts=[(65.4, 71.4), (57, 72.2), (49, 79)], w=(1.8, 3.2, 0.4), mat='hair', light=(0.45, 0.2, 0.9), far=(0.35, 0.2, 0.4), group='hair'),
         marks=[([(51.6, 59.6), (54.6, 60.8), (58, 59.8)], (2, 1, 2), None)],
         torso=TORSO, neck=[(62, 76), (50.6, 76), (50, 94), (55, 102), (62, 104)], at_body=(2, 0),
         arms=[[([(21.6, 112.4), (16.6, 124), (12.8, 142)], (12, 12, 11)), ([(12.6, 142), (12.4, 156), (18, 165.6), (29, 169.4)], (10.4, 10.4, 9.8, 7.2))],
               [([(105.4, 112.4), (109.6, 124), (112.6, 142)], (11.4, 11.6, 10.8)), ([(112.6, 142), (113, 156), (109, 165), (99, 170.6)], (10, 10, 9.2, 7))]],
         hands=[[(28, 164), (37, 158), (47, 160), (48, 170), (40, 175), (30, 175)], [(100, 164), (90, 165), (82, 171), (84, 179), (94, 181), (102, 178)]])
BEARD = [('bL1', [(44.6, 54), (43.4, 65), (45.6, 77), (52, 88)], (2, 4, 4.8, 0), (0.45, 0.16, 0.9)),
         ('bR1', [(83.4, 54), (84.6, 65), (82.4, 77), (76, 87.6)], (2, 4, 4.6, 0), (0.3, 0.12, 0.3)),
         ('bL2', [(48, 69), (49.4, 81), (56.6, 93)], (3.8, 5.6, 0), (0.45, 0.16, 0.9)),
         ('bR2', [(80, 69), (78.8, 81), (72, 92.4)], (3.8, 5.4, 0), (0.35, 0.14, 0.4)),
         ('bC', [(64, 78), (63, 87), (65, 97)], (8.6, 8, 0), (0.45, 0.17, 0.9))]
H0, H1 = (17.0, 173.4), (88.0, 158.6)                        # the haft of his hammer


def haft(t, q=0.0):
    dx, dy = H1[0] - H0[0], H1[1] - H0[1]
    n = (dx * dx + dy * dy) ** 0.5
    return H0[0] + dx * t - dy / n * q, H0[1] + dy * t + dx / n * q      # q > 0: below it


def body(f, mourn):
    f.form('torso', spline(TORSO), 'shirt', k=0.6)
    f.fold('torso', [(23, 128), (30, 134), (42, 135)], w=6, d=1.5, lip=0.8, ends=(0.05, 0.7))
    f.fold('torso', [(103, 126), (96, 133), (86, 134)], w=6, d=1.5, lip=0.6, side=-1, ends=(0.05, 0.7))
    f.form('neck', spline([(49, 76), (75, 76), (79, 96), (62, 108), (45, 96)]), 'skin', k=0.5, lower=1.0)
    if mourn:                                                # his one good coat, over a white shirt
        f.form('front', spline([(50, 92), (50, 92), (64, 104), (78, 92), (78, 92), (74, 120), (66, 146), (66, 146), (57, 120)]), 'linen', k=0.3, lower=0.4, clip=['torso', 'neck'])
        f.fold('torso', [(66, 140), (66.6, 170), (66.4, 206)], w=3.4, d=1.4, lip=0.8, side=-1, ends=(0.01, 0.01))
        f.ink([(66.6, 146), (67, 170), (66.8, 199)], f.ramps['shirt'][0], on='torso')
        for n, q, low in (('N', [(45, 87), (45, 87), (38, 96), (38, 108), (45, 113), (43, 118), (66, 148), (66, 148), (61, 122), (52, 100)], 0), ('F', [(82, 87), (82, 87), (89, 96), (89, 107), (83, 112), (85, 117), (66, 148), (66, 148), (71, 122), (77, 100)], 0.7)):
            f.form('lap' + n, spline(q), 'shirt', k=0.5, lower=low, cast=((1, 1, 1.2), (1, 2, 0.8)), cast_on=['torso', 'front'])
        f.form('cN', spline([(49, 86), (49, 86), (47, 92), (53, 104), (53, 104), (64, 101), (64, 101)]), 'linen', k=0.5, cast=((0, 1, 1.2),), cast_on=['front', 'lapN', 'neck'])
        f.form('cF', spline([(79, 86), (79, 86), (81, 92), (76, 103.4), (76, 103.4), (64, 101), (64, 101)]), 'linen', k=0.5, lower=0.5, cast=((0, 1, 1.2),), cast_on=['front', 'lapF', 'neck'])
        for y in (156, 176):
            f.form('b%d' % y, oval((62.4, y), 2.3, 2.3), 'shirt', k=1.0, cast=((1, 1, 1.2),), cast_on='torso')
        return
    a = f.ramps['apron']
    for sx, tx, n, low in ((45.6, 47, 'N', 0), (81, 80, 'F', 0.6)):
        f.form('str' + n, tube([(tx, 84), ((sx + tx) / 2 - (2 if n == 'N' else -2), 102), (sx, 122)], (3, 3.1, 3.2), cap=False), 'apron', k=0.5, lower=low, cast=((1, 1, 1.1),), cast_on='torso')
    f.form('apron', spline(APRON), 'apron', k=0.6, body=[spline(TORSO)], clip=['torso', 'strN', 'strF'], cast=((1, 1, 1.2), (0, -1, 0.6)), cast_on='torso')
    f.plane('apron', [(92, 140), (104, 150), (104, 208), (88, 208), (94, 170)], -0.9, 3)
    f.glow('apron', (50, 134), 13, 12, 0.8, rot=-20)
    f.ink([(43.6, 120.6), (62, 123), (83.4, 119.6)], a[1], on='apron')
    for n in range(9):                                       # stitches under the hem
        t = n / 9
        f.ink([(46 + 36 * t, 125.4 + 1.6 * (1 - (2 * t - 1) ** 2) - 1.6 * t), (47.6 + 36 * t, 125.4 + 1.6 * (1 - (2 * t - 1) ** 2) - 1.6 * t)], a[4], on='apron', straight=True)
    for x, y, low in ((46.6, 121.6, 0), (80, 120.6, 0.5)):
        f.form('riv%d' % x, oval((x, y), 1.9, 1.9), 'brass', k=1.0, lower=low, cast=((1, 1, 1.0),), cast_on=['apron', 'strN', 'strF'])
    f.fold('apron', [(46, 131), (51, 142), (62, 149)], w=7, d=1.2, lip=0.8, side=-1, ends=(0.2, 0.6))
    f.fold('apron', [(25, 190), (40, 186), (58, 189)], w=7, d=1.5, lip=0.9, ends=(0.05, 0.6))
    f.fold('apron', [(101, 184), (86, 183), (70, 187)], w=7, d=1.4, lip=0.8, side=-1, ends=(0.05, 0.6))
    # a little sag of the leather between the two folds
    f.fold('apron', [(48, 199), (62, 195), (80, 199)], w=6, d=1.0, lip=0.7, ends=(0.3, 0.3))


def arms(f, mourn):
    if mourn:
        M.arm_down(f, 'armF', (105.4, 112.4), 1, 'shirt', (11.4, 11, 8), lower=0.6, out=-1)
        M.arm_down(f, 'armN', (21.6, 112.4), -1, 'shirt', (12, 11.6, 8.4), out=-1)
        f.melt([(10, 94), (46, 94), (38, 119), (10, 119)])
        f.melt([(88, 94), (118, 94), (116, 117), (92, 117)])
        return
    sk = dict(k=0.85)
    # far: bare forearm from the rolled sleeve, coming forward under the hammer's head
    f.form('foreF', tube([(113, 142), (113.6, 156), (109, 165), (100, 170.6)], (9.4, 10, 9.2, 7)), 'skin', group='foreF', lower=0.4, cast=((-1, 1, 1.2), (0, 4, 0.8)), cast_on=['torso', 'apron'], **sk)
    f.fold('foreF', [(103, 152), (110, 158), (120, 156)], w=5, d=1.1, lip=0.8, ends=(0.05, 0.6))
    f.form('armF', tube([(105.4, 112.4), (109.6, 122), (112, 132), (112.8, 141)], (11.4, 11.6, 11.4, 11)), 'shirt', group='armF', lower=0.4, cast=((-1, 1, 1.0),), cast_on=['torso', 'apron'])
    f.fold('armF', [(98, 122), (106, 128), (118, 128)], w=6, d=1.5, lip=0.7, ends=(0.1, 0.7))
    f.form('rollF', tube([(103, 142), (112.6, 144.4), (121.6, 141.4)], (4, 4.3, 3.6)), 'shirt', k=0.9, lower=0.3, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='foreF')
    f.fold('rollF', [(103, 143), (112, 146), (122, 143)], w=2.6, d=1.2, lip=0.6, ends=(0.05, 0.05))
    # near: the same, his fist on the haft
    f.form('foreN', tube([(12.6, 142), (12.4, 156), (18, 165.6), (28, 169.4)], (9.8, 10.4, 9.8, 7.4)), 'skin', group='foreN', cast=((2, 1, 1.3), (2, 4, 0.8)), cast_on=['torso', 'apron'], **sk)
    f.fold('foreN', [(23.6, 150), (17, 157), (6, 157)], w=5, d=1.3, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.glow('foreN', (13, 163), 6, 4, 0.7, rot=40)
    f.form('armN', tube([(21.6, 112.4), (16.6, 122), (13.4, 132), (12.8, 141)], (12, 12.2, 11.8, 11.4)), 'shirt', group='armN', cast=((2, 1, 1.0),), cast_on=['torso', 'apron'])
    f.fold('armN', [(28, 122), (20, 128), (8, 128)], w=6, d=1.5, lip=0.8, side=-1, ends=(0.1, 0.7))
    f.form('rollN', tube([(3.6, 141.4), (13, 144.8), (23, 142.4)], (3.8, 4.4, 4.2)), 'shirt', k=0.9, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='foreN')
    f.fold('rollN', [(4, 143), (13, 146.4), (23, 143.6)], w=2.6, d=1.2, lip=0.7, ends=(0.05, 0.05))
    f.melt([(8, 94), (46, 94), (38, 119), (8, 119)])
    f.melt([(88, 94), (120, 94), (118, 117), (92, 117)])


def hammer(f):
    on = ['torso', 'apron', 'foreN', 'foreF', 'rollF']
    # the far palm comes under the head first
    f.form('palm', spline([(102, 163.6), (95, 165), (86, 168), (81, 173), (84, 179), (93, 181), (101, 178.4), (104.6, 172)]), 'skin', k=0.7, lower=0.3, cast=((0, 1, 1.4), (0, 3, 0.8)), cast_on=on)
    f.form('haft', tube([haft(-0.02), haft(0.5), haft(1.0)], (2.9, 2.7, 2.7), cap=True), 'wood', k=1.0, cast=((0, 2, 1.6), (0, 3, 0.8)), cast_on=on + ['palm'])
    f.ink([haft(0.42, -0.8), haft(0.6, -0.8), haft(0.82, -0.8)], f.ramps['wood'][4], on='haft')
    # the head: a cross-peen, its flat face down, a worn bright edge
    f.form('head', spline([(82.6, 144.6), (82.6, 144.6), (94.4, 142), (94.4, 142), (96, 147), (98, 160), (100, 170.4), (100, 170.4), (87.4, 173.2), (87.4, 173.2), (85, 163)]), 'steel', k=0.55, cast=((1, 2, 1.6), (2, 4, 0.8)), cast_on=on + ['palm'])
    f.plane('head', [(92.6, 142), (96, 141.4), (101.6, 171), (96.6, 172)], -1.5, 0.3)
    f.plane('head', [(82, 144), (84.6, 143.4), (90, 173.4), (87, 173.4)], 1.4, 0.3)
    f.ink([(84, 147), (95, 144.6)], f.ramps['steel'][1], on='head', straight=True)
    f.ink([(87, 169.8), (99, 167)], f.ramps['steel'][1], on='head', straight=True)
    f.ink([(87.8, 170.8), (94, 169.4)], f.ramps['steel'][5], on='head', straight=True)
    f.form('eye', oval((90.6, 157), 2.8, 3), 'wood', k=0.5, lower=0.6, group='head')
    # four fingers of the far hand come up over the head's lower edge, the thumb along its side
    c = dict(cast=((0, -1, 0.8), (1, 1, 1.2)), cast_on=['head', 'palm'])
    for i, (p, w) in enumerate((([(99.6, 178), (99.4, 172.6), (97.6, 167)], (2.4, 2.4, 1.8)), ([(95.4, 180), (94.6, 173), (92.4, 165.4)], (2.6, 2.7, 2.0)),
                                ([(90.4, 180), (89, 173), (87, 166)], (2.6, 2.7, 2.1)), ([(85.6, 178), (83.6, 172), (82.4, 167)], (2.5, 2.5, 1.9)))):
        f.form('palm.f%d' % i, tube(p, w), 'skin', k=0.9, group='pf%d' % i, inner=SK0, lower=0.1, **c)
    f.melt([(82, 176.4), (103, 176.4), (103, 184), (82, 184)])
    f.px('167 97 55\n165 92 55\n166 86 55\n167 82 5', PAL, on='palm')
    # his near fist over the haft: back of the hand on top, four fingers down round it
    cx, cy = haft(0.27)
    on2 = ['torso', 'apron', 'haft', 'fist']
    f.form('fist', spline([(26, 163), (31, 158.6), (39, 157), (46, 158.6), (48, 164), (45.6, 170), (37, 173), (28.6, 174.6)]), 'skin', k=0.7, group='fist', cast=((1, 1, 1.4), (1, 3, 0.8)), cast_on=on2)
    c = dict(cast=((1, 1, 1.2), (0, 2, 0.8)), cast_on=on2)
    for i, (p, w) in enumerate((([(30.6, 164), (30.8, 170), (32.6, 175)], (2.4, 2.5, 1.8)), ([(35, 162.6), (35.4, 169.6), (37.4, 175.4)], (2.7, 2.8, 2.0)),
                                ([(40, 161.4), (40.8, 168.6), (42.6, 174.6)], (2.8, 2.9, 2.1)), ([(45, 161.4), (46, 167.4), (47.4, 172)], (2.7, 2.7, 2.0)))):
        f.form('fist.f%d' % i, tube(p, w), 'skin', k=0.95, group='ff%d' % i, inner=SK0, **c)
    f.px('162 30 5\n161 34 55\n160 39 55\n160 44 55', PAL, on='fist')


def neckcloth(f):
    f.form('cloth', spline([(43, 86), (50, 93), (62, 98), (74, 95), (83, 87), (86, 92), (80, 101), (70, 106), (62, 107), (51, 103), (42.6, 96), (40.4, 90)]), 'scarf', k=0.75, cast=((1, 1, 1.4), (1, 3, 0.8)), cast_on=['torso', 'apron', 'strN', 'strF', 'neck'])
    f.fold('cloth', [(42, 91), (51, 98.6), (64, 101.6)], w=4, d=1.4, lip=0.8, ends=(0.05, 0.4))
    f.fold('cloth', [(70, 104), (79, 99), (85, 91)], w=3.6, d=1.2, lip=0.7, ends=(0.4, 0.05))
    for n, p, w in (('t2', [(66, 103), (71, 110), (77, 115)], (2.6, 4, 3)), ('t1', [(63, 103), (61, 111), (56, 119)], (2.6, 4.4, 3.2))):
        f.form(n, tube(p, w), 'scarf', k=0.8, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'apron', 't2'])
        a, b, e = p
        f.fold(n, [a, b, e], w=3, d=1.3, lip=0.7, side=-1, ends=(0.05, 0.2))
    f.form('knot', oval((64.6, 103.4), 4.2, 3.6), 'scarf', k=1.0, cast=((0, 1, 1.4),), cast_on=['cloth', 't1', 't2'])


def head(f, face):
    dn = F.drop(face)
    bw = [q[0] for q in BEARD]
    f.form('nape', spline(both(H['skull'])), 'hair', k=0.8, group='hair')
    f.at = (0, dn)
    f.form('beard', spline(both([(64, 72), (45, 56), (44, 70), (48.6, 83), (56, 91), (64, 94)])), 'hair', k=0.4, lower=0.6, group='hair', cast=((1, 2, 1.6), (1, 4, 1.0)), cast_on=['neck', 'cloth', 'knot', 'cN', 'cF', 'front'])
    f.at = (0, 0)
    F.bare(f, H, face, skull=False, cast_on=['nape', 'beard'], group='hair')
    f.at = (0, dn)
    for n, p, w, li in BEARD:
        f.lock(n, p, w, 'hair', light=li, group='hair', cast=((1, 1, 0.8),), cast_on=['cloth', 'knot', 'beard', 'face'] + bw)
    f.at = (0, 0)
    f.glow('face', (56, 39), 7, 3.6, 0.8, rot=-10)
    f.form('hairT', spline(HAIRLINE), 'hair', k=0.0001, group='hair', cast=((0, 1, 1.0),), cast_on='face')
    # cropped close, no locks: only the light where the round of his crown turns, and a soft broken edge at the brow
    m = f.where('hairT')
    X, Y = f.X, f.Y
    nz = np.sqrt(np.clip(1 - ((X - 64) / 24.0) ** 2 - ((Y - 43) / 24.0) ** 2, 0.02, 1))
    v = (X - 64) / 24.0 * M.LX + (Y - 43) / 24.0 * M.LY + nz * M.LZ
    f.val[m] = (2.2 + 3.4 * (v - M.LZ))[m]
    f.glow('hairT', (54.6, 26.4), 8, 4, 0.9, rot=-28)
    F.eyes(f, H, face, PAL)
    F.marks(f, H, face, RAMPS['skin'])
    F.mouth(f, H, face, PAL, ['face', 'beard'] + [q[0] for q in BEARD])
    F.stache(f, H, face, [q[0] for q in BEARD])
    F.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    F.brows(f, H, face)


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN, DITH)
    f.at = (2, 0)
    body(f, mourn)
    arms(f, mourn)
    if not mourn:
        neckcloth(f)
        hammer(f)
    f.at = (0, 0)
    head(f, face)
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         38      33 to 36.5 (he is broad)
eyes, both alike, width x height     11 x 5  8 to 12 x 4 to 6
iris width                           5       5 to 6
chin to the crown                    79      62 to 75 (his beard is 7 of it)
mouth width                          12      12 to 14
shoulders, deltoid to deltoid        102     96 to 100
shoulders with sleeves               122     105 to 121 (a smith's)
upper arm, sleeve                    24      22 to 25"""
WHO = 'A big, silent man of about forty-five: the blacksmith. He does not look up from his work when he talks, and he says two words where others say ten.'
HEADBOX = (30, 2, 106, 124)

if __name__ == '__main__':
    M.cli(globals())
