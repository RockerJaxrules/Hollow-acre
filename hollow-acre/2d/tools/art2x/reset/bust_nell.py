#!/usr/bin/env python3
"""NELL's bust (id nell, 39), the fourth round, on the brush box (bust_men.Fig), the women's head and body (bust_lady.py) and the arm
sheet (bust_arms.py), after her walking figure: a carpenter with ginger-blonde hair, a ponytail from the crown that falls behind her
shoulder, a red headband, green eyes, a green checked work shirt open over a low vest top, its sleeves rolled, a tool belt, her saw
over one shoulder and the other hand on her hip. At a funeral her shirt is black and buttoned, a white flower in her hand.

  python3 bust_nell.py one <out.png> [look] [day|mourning]
  python3 bust_nell.py bare <out.png>        head, neck and arms, the trunk a plain form
  python3 bust_nell.py install <folder>      the four sheets of six faces
  python3 bust_nell.py judge <folder>        the critics' folder
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_arms as A  # noqa: E402
import bust_lady as W  # noqa: E402
from bust_kit import both, judge  # noqa: E402
from bust_lady import SL, SR, TORSO, Lady, eyes  # noqa: E402
from bust_men import along, curve, oval, spline, tube  # noqa: E402

RAMPS = {
    'skin': ['#74382a', '#a85e46', '#cd8464', '#e5a27c', '#f3bd95', '#fcd7b3', '#ffeed6'],
    'hair': ['#4a2612', '#7c451a', '#ad6c28', '#d2923c', '#e8b154', '#f7ce7c', '#feeab4'],
    'shirt': ['#13281a', '#1f4429', '#2f6138', '#437c46', '#5f9a57', '#86ba72'],
    'check': ['#1d3a1f', '#346030', '#50803f', '#6f9d50', '#92ba68', '#b9d48c'],
    'vest': ['#8a7a6c', '#b9a792', '#dbcbb2', '#efe3cd', '#fbf4e4', '#ffffff'],
    'black': ['#0b0a10', '#14131b', '#1f1e29', '#2b2a37', '#3b3a4a', '#515062'],
    'red': ['#5e161e', '#90262c', '#bf3c36', '#dc5b4c', '#f08a72'],
    'brown': ['#2c1a12', '#432b1e', '#5c3e2a', '#745338', '#8e6a4a', '#aa8662'],
    'hide': ['#3a2010', '#613a1e', '#8c5628', '#ad743a', '#cc9658'],
    'steel': ['#444c5a', '#6d7886', '#97a3ae', '#c0cad1', '#e2e9ec', '#ffffff'],
    'wood': ['#4a2a16', '#7a4a26', '#a8713c', '#c99455', '#e6ba82'],
    'gold': ['#6e451c', '#b07c2a', '#e2b448', '#f8e08a'],
    'horn': ['#3c3022', '#7c6a4c', '#c0ad86', '#ece0c0'],
    'gray': ['#34323e', '#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a', '#9a98b0'],
    'leaf': ['#1c3020', '#365638', '#5a7e50', '#86a874'],
}
MID = {'skin': 4.1, 'hair': 3.4, 'shirt': 2.7, 'check': 2.7, 'vest': 3.2, 'black': 2.4, 'red': 2.4, 'brown': 2.4, 'hide': 2.3, 'steel': 3.0, 'wood': 2.4, 'gold': 2.0, 'horn': 2.0, 'gray': 2.8, 'leaf': 2.0}
GAIN = {'skin': 3.5, 'hair': 4.6, 'shirt': 3.8, 'check': 3.8, 'vest': 3.0, 'black': 3.8, 'red': 3.4, 'brown': 3.6, 'hide': 3.4, 'steel': 2.6, 'wood': 3.2, 'gold': 3.0, 'horn': 2.6, 'gray': 3.4, 'leaf': 2.6}
INNER = {'skin': '#74382a', 'hair': '#5c3214', 'shirt': '#13281a', 'black': '#08070b', 'vest': '#8a7a6c', 'red': '#5e161e'}
# she stands on the hip under her hand: it goes out and up
TRUNK = [(x + 2.4 * np.clip((y - 158) / 14, 0, 1), y - 1.5 * np.clip((y - 158) / 14, 0, 1) * (y < 200)) if x > 70 and y > 158 else (x, y) for x, y in TORSO]
BELT = [(33, 184), (47, 185.6), (62, 185), (78, 181.6), (95, 176.4)]
VEST = [(44, 94), (44, 94), (49, 93.4), (49, 93.4), (50, 104), (52.6, 113.4), (58, 120), (64.4, 121.8), (70.6, 119.6), (75.4, 112.6), (77.6, 103), (79, 91.6), (79, 91.6), (84, 92.4), (84, 92.4), (90, 118),
        (92, 177), (92, 177), (78, 181.6), (62, 185), (40, 184.6), (40, 184.6), (38, 120)]
FRONT_L = [(48.6, 92.6), (40, 95.8), (31, 99.4), (25.8, 105), (31, 116), (36.6, 125), (38.6, 135), (39.6, 145), (40.6, 153), (37.6, 164), (33.6, 176), (33, 184), (33, 184), (51, 185.4), (51, 185.4), (52, 176),
           (54, 158), (53, 142), (50.4, 126), (47.6, 110), (47.4, 100)]
FRONT_R = [(79.6, 90.6), (88, 93.2), (96, 95.6), (101.2, 102), (95.4, 114), (91.4, 124), (90.6, 134), (89, 145), (87.4, 154), (90.6, 164), (95.6, 172), (96, 176), (96, 176), (76.6, 182), (76.6, 182), (76, 174),
           (75.4, 158), (77.6, 142), (80.6, 126), (82, 112), (81, 100)]


def checks(f, on, line, pitch=9.6, w=3.4):
    """a woven check that turns with the cloth: broad quiet bands both ways, one tone where they lie alone and where they cross"""
    P = curve(f._o(line))
    d, t, sd = along(P, f.X, f.Y)
    L = sum(np.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:]))
    (x0, y0), (x1, y1) = P[-2], P[-1]
    l = np.hypot(x1 - x0, y1 - y0)
    past = (f.X - x1) * (x1 - x0) / l + (f.Y - y1) * (y1 - y0) / l                # past its end the line runs on straight
    a, b = (d * sd + 60 * pitch) % pitch, np.where(past > 0, L + past, t * L) % pitch
    ok = f.where(on)
    f.val += np.where(ok & ((a < w) | (b < w)), 0.85, 0) + np.where(ok & (a < w) & (b < w), 0.55, 0)
    f.mat[ok & ((a < w) | (b < w))] = f.mats.index('check')


def clothes(f, wear):
    day = wear == 'day'
    body = [spline(TRUNK)]
    f.form('pants', spline([(30, 186), (30, 186), (98, 178), (98, 178), (99, 208), (99, 208), (30, 208), (30, 208)]), 'brown' if day else 'black', k=0.5, clip=['torso'], body=body)
    if day:
        f.form('vest', spline(VEST), 'vest', k=0.5, clip=['torso', 'pants'], body=body, cast=((0, 1, 0.8), (0, 2, 0.3)), cast_on='torso')
        f.glow('vest', (56, 124), 13, 11, 0.6, rot=-14)
        f.glow('vest', (73, 123), 8, 8, 0.35)
        f.plane('vest', [(52, 137), (60, 140), (70, 139), (80, 135), (80, 146), (68, 150), (54, 147)], -0.8, 1.6)
        f.fold('vest', [(50, 134), (58, 138), (66, 136.4), (74, 138), (82, 133)], w=7, d=1.2, lip=0.3, ends=(0.1, 0.1))
        for q, d in (([(52, 150), (60, 155), (70, 157), (78, 163)], 1.3), ([(51, 163), (60, 168), (70, 170), (78, 176)], 1.3), ([(78, 146), (70, 150), (62, 151)], 1.0)):
            f.fold('vest', q, w=5, d=d, lip=0.6, ends=(0.1, 0.4))
        for x in (55, 61, 67, 73):
            f.fold('vest', [(x, 123), (x + 0.4, 150), (x, 188)], w=1.6, d=0.4, lip=0.2, ends=(0.1, 0.1))
        for n, q, low, s in (('fR', FRONT_R, 0.3, -1), ('fL', FRONT_L, 0.0, 1)):
            f.form(n, spline(q), 'shirt', k=0.6, lower=low, body=body, cast=((s, 1, 1.4), (s * 2, 2, 0.7)), cast_on=['vest', 'torso', 'pants'])
        checks(f, 'fL', [(43, 90), (45, 120), (46, 150), (43, 192)])
        checks(f, 'fR', [(88, 90), (86, 120), (83, 150), (87, 190)])
        f.glow('fL', (41, 116), 11, 16, 0.7)
        f.plane('fR', [(86, 100), (102, 100), (94, 124), (90, 150), (98, 188), (88, 190), (84, 160), (87, 130)], -0.8, 2.4)
        for on, q, s, d in (('fL', [(51, 129), (46, 134), (38, 137)], 1, 1.5), ('fL', [(53, 152), (47, 153), (40, 157)], 1, 1.4), ('fL', [(52, 166), (45, 168), (37, 174)], 1, 1.2),
                            ('fR', [(79, 129), (84, 133), (91, 135)], -1, 1.4), ('fR', [(76, 152), (82, 152.6), (88, 156)], -1, 1.4), ('fR', [(77, 164), (84, 165), (92, 170)], -1, 1.2)):
            f.fold(on, q, w=5, d=d, lip=0.7, side=s, ends=(0.1, 0.6))
        # the open edges: a stitched hem, the collar lying wide
        for on, q in (('fL', [(48.4, 108), (51.6, 126), (54, 142), (54.8, 158), (52, 180)]), ('fR', [(81, 110), (79.4, 126), (76.6, 142), (74.6, 158), (76, 180)])):
            f.fold(on, q, w=2.4, d=0.9, lip=0.8, side=1 if on == 'fL' else -1, ends=(0.05, 0.05))
        for n, q, low in (('colR', [(79, 88), (84, 92), (91, 99), (91, 99), (87.6, 108.6), (87.6, 108.6), (81.4, 104), (78.6, 97)], 0.4), ('colL', [(49.6, 89.6), (44, 93.6), (37, 100.6), (37, 100.6), (41, 110.4), (41, 110.4), (47.6, 106), (50.6, 98)], -0.3)):
            f.form(n, spline(q), 'shirt', k=0.6, lower=low, cast=((1, 1, 1.3), (0, 2, 0.8)), cast_on=['fL', 'fR', 'torso', 'vest'])
        for i, y in enumerate((133, 149, 165)):
            f.form('b%d' % i, oval((50.8 + (y > 140) * 1.2 - (y > 160) * 0.6, y), 1.5, 1.5), 'horn', k=0.8, cast=((0, 1, 1.0),), cast_on='fL')
    else:
        f.form('vest', spline([(46, 93), (52, 96), (58, 99), (65, 100), (72, 98.6), (79, 91), (88, 93.2), (96, 95.6), (101.2, 102), (95.4, 114), (91.4, 124), (90.6, 134), (89, 145), (87.4, 154), (90.6, 164), (95.6, 174),
                              (96, 176), (96, 176), (78, 181.6), (62, 185), (33, 184), (33, 184), (33.6, 176), (37.6, 164), (40.6, 153), (39.6, 145), (38.6, 135), (36.6, 125), (31, 116), (25.8, 105), (31, 99.4)]), 'black', k=0.5, body=body,
               cast=((0, 1, 0.9),), cast_on='torso')
        f.glow('vest', (48, 118), 18, 14, 0.8, rot=-14)
        f.plane('vest', [(84, 100), (102, 104), (94, 124), (88, 146), (90, 166), (98, 190), (80, 190), (82, 166), (80, 146), (84, 122)], -0.8, 3)
        for q, w, d in (([(42, 132), (52, 137), (64, 136), (76, 138), (88, 131)], 8, 1.2), ([(43, 152), (53, 154.6), (62, 153)], 5, 1.4), ([(42, 164), (54, 166), (64, 164)], 5, 1.2), ([(88, 152), (78, 156), (70, 155.6)], 5, 1.3)):
            f.fold('vest', q, w=w, d=d, lip=0.4 if w > 6 else 0.7, ends=(0.1, 0.4))
        band = [(65.6, 100), (66, 126), (65.6, 154), (66, 190)]
        f.fold('vest', band, w=3, d=1.3, lip=0.8, side=-1, ends=(0.01, 0.01))
        f.ink(band, RAMPS['black'][0], on='vest')
        for n, q, low in (('colR', [(79, 87.6), (84, 91), (85.6, 98), (80, 104.6), (80, 104.6), (66.4, 101), (66.4, 101), (74, 96)], 0.2), ('colL', [(50, 88.6), (45.6, 93), (45, 100), (51.4, 106.4), (51.4, 106.4), (64.8, 101), (64.8, 101), (56.6, 97)], -0.3)):
            f.form(n, spline(q), 'black', k=0.6, lower=low, cast=((1, 1, 1.3), (0, 2, 0.8)), cast_on=['vest', 'torso'])
        for i, y in enumerate((110, 124, 138, 152, 166)):
            f.form('b%d' % i, oval((62.4, y), 1.6, 1.6), 'gray', k=0.8, cast=((0, 1, 1.0),), cast_on='vest')
    f.form('belt', tube(BELT, (3.7, 3.7, 3.7, 3.7, 3.6), cap=False), 'hide' if day else 'black', k=0.7, clip=['torso', 'pants', 'vest', 'fL', 'fR'], cast=((0, 1, 1.2), (0, 2, 0.6)), cast_on=['pants'])
    f.form('buckle', spline([p for q in ((60, 180.6), (70, 178.6), (71, 187.4), (61, 189.6)) for p in (q, q)]), 'gold', k=0.7, cast=((1, 1, 1.0),), cast_on=['belt', 'pants'])
    f.form('buckle.i', spline([p for q in ((62.4, 183), (68, 181.8), (68.6, 185.6), (63, 187)) for p in (q, q)]), 'hide' if day else 'black', k=0.4, lower=0.6, group='buckle')


def tools(f):
    """the pouch on her belt: a folding rule, a chisel, a pencil"""
    on = ['fL', 'vest', 'belt', 'pants']
    f.form('rule', spline([p for q in ((34, 170), (39, 169), (41, 190), (36, 190)) for p in (q, q)]), 'horn', k=0.4, cast=((1, 1, 1.0),), cast_on=on)
    f.ink([(35.6, 173), (37, 172.8)], RAMPS['horn'][0], on='rule')
    f.ink([(36, 177), (37.6, 176.8)], RAMPS['horn'][0], on='rule')
    f.form('chisel', tube([(45, 168), (46, 178), (46.6, 188)], (2.4, 2.7, 2.2)), 'wood', k=0.9, cast=((1, 1, 1.0),), cast_on=on)
    f.form('pencil', tube([(51.6, 171.6), (51.4, 188)], (1.4, 1.4)), 'red', k=0.8, cast=((1, 1, 1.0),), cast_on=on)
    f.form('pouch', spline([(30, 183.6), (31.6, 181.6), (56, 183), (57.6, 185), (57, 208), (57, 208), (30, 208), (30, 208)]), 'hide', k=0.6, cast=((1, 1, 1.4), (2, 1, 0.8)), cast_on=on)
    f.fold('pouch', [(31, 187), (44, 188.4), (57, 188)], w=1.8, d=1.0, lip=0.8, ends=(0.02, 0.02))
    f.fold('pouch', [(44, 190), (44.4, 206)], w=2, d=1.0, lip=0.6, ends=(0.05, 0.05))


H0, U, N = np.array([63.0, 142.4]), np.array([-0.6, -0.8]), np.array([0.8, -0.6])     # the saw: its grip, along the blade, toward the teeth


def saw(f):
    on = ['fL', 'fR', 'vest', 'torso', 'colL', 'armL', 'sleeveL', 'turnupL', 'belt']
    P = lambda s, d: tuple(H0 + U * s + N * d)
    w = lambda s: 10.2 - 4.4 * (s - 12) / 70
    teeth = [[P(s, w(s) - 1), P(s + 3.6, w(s) - 1), P(s + 2.6, w(s) + 1.9)] for s in np.arange(17, 78, 3.6)]
    f.form('blade', [spline([q for p in (P(82, 5.6), P(82, -5.4), P(12, -9.4), P(12, 10.2)) for q in (p, p)])] + teeth, 'steel', k=0.1, lower=0.3, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=on)
    f.plane('blade', [P(8, -11), P(84, -7), P(84, -3.4), P(8, -5)], -0.9, 0.4)
    f.plane('blade', [P(34, 11), P(46, 11), P(52, -11), P(40, -11)], 1.0, 0.4)
    f.plane('blade', [P(50, 11), P(53, 11), P(59, -11), P(56, -11)], 0.8, 0.3)
    # a carpenter's handle: a broad wooden loop, her fingers go through it
    f.form('grip', spline([P(17, 11), P(16, 0), P(16, -9.6), P(6, -11), P(-6, -9), P(-14, -9.6), P(-18.6, -4), P(-18, 6), P(-12.6, 15), P(-3, 17.4), P(7, 15.4)]), 'wood', k=0.7, cast=((1, 1, 1.4), (2, 2, 0.8)), cast_on=on + ['blade'])
    f.form('hole', spline([P(3, 10), P(-4, 12.4), P(-10.6, 10), P(-13, 3), P(-9, -3), P(2, 0)]), 'vest', k=0.2, lower=0.4, cast=())
    f.form('rivet', oval(P(12, 5), 1.5, 1.5), 'gold', k=0.8, cast=())
    f.form('rivet2', oval(P(12, -5.4), 1.5, 1.5), 'gold', k=0.8, cast=())


def flower(f):
    """at a funeral: one white flower"""
    on = ['vest', 'colL', 'colR', 'b0', 'b1', 'sleeveL']
    f.form('stem', tube([(66, 150), (65, 134), (63, 116)], (1.3, 1.3, 1.2)), 'leaf', k=0.7, cast=((1, 1, 1.0),), cast_on=on)
    f.form('leaf', spline([(64.6, 126), (69, 119), (76, 117), (73, 123), (67, 127)]), 'leaf', k=0.6, cast=((1, 1, 1.0),), cast_on=on)
    for i in range(6):
        a = np.radians(i * 60 + 12)
        x, y = 62.4 + 4.6 * np.cos(a), 111 + 4.2 * np.sin(a)
        f.form('petal%d' % i, oval((x, y), 3.4, 3.1), 'vest', k=0.7, cast=((1, 1, 0.8),), cast_on=on + ['petal%d' % j for j in range(i)])
    f.form('eye', oval((62.4, 111), 2.3, 2.1), 'gold', k=0.8, cast=())


def arms(f, wear):
    on = ['torso', 'vest', 'fL', 'fR', 'belt', 'pants', 'buckle']
    if wear == 'bare':
        A.arm(f, 'belt', 'R', SR, lower=0.3)
        A.arm(f, 'low', 'L', SL)
        A.hook(f, 'R', SR, on=on, lower=0.2)
        f.form('belt', tube(BELT, (3.7, 3.7, 3.7, 3.7, 3.6), cap=False), 'hide', k=0.7, clip=['torso', 'hookR'], cast=((0, 1, 1.2),), cast_on=['torso'])
        A.hand(f, 'belt', 'R', SR, on=on + ['hookR'], lower=0.25)
        A.fist(f, 'L', SL, 'skin', 'handL', on, 0.0, -22, o=(61, 149.4))
        A.shoulder(f, 'R', SR)
        A.shoulder(f, 'L', SL)
        return
    if wear == 'day':
        # the far arm hangs, its thumb behind the belt
        A.arm(f, 'belt', 'R', SR, on=on, lower=0.3)
        A.rolled(f, 'belt', 'R', SR, 'shirt', t=0.74, lower=0.3)
        checks(f, 'sleeveR', [(97, 96), (102, 116), (109, 138)])
        f.melt([(84, 88), (108, 88), (108, 100), (96, 104), (84, 100)])
        f.keep = f.where(['belt', 'buckle'])
        A.hook(f, 'R', SR, on=on, lower=0.2)
        f.keep = None
        A.hand(f, 'belt', 'R', SR, on=on + ['hookR'], lower=0.25)
        A.arm(f, 'low', 'L', SL, on=on)
        A.rolled(f, 'low', 'L', SL, 'shirt', t=0.72)
        checks(f, 'sleeveL', [(31, 98), (26, 120), (22, 144)])
        f.melt([(18, 92), (44, 92), (44, 102), (34, 105), (18, 104)])
        saw(f)
        A.fist(f, 'L', SL, 'skin', 'handL', on + ['blade', 'grip'], 0.0, -22, o=(61, 149.4))
        return
    A.sleeve(f, 'belt', 'R', SR, 'black', d=1.6, on=['vest'], lower=0.3)
    f.keep = f.cover([[(70, 190), (92, 184), (112, 179), (112, 214), (70, 214)]]) >= 0.5
    A.hand(f, 'belt', 'R', SR, on=on, lower=0.3, joined=False)
    f.keep = None
    f.ink([(82, 188.6), (92, 186), (101, 183.6)], RAMPS['black'][0], on=['handR', 'pants', 'belt'])
    A.sleeve(f, 'fist', 'L', SL, 'black', d=1.6, on=on)
    f.melt([(18, 90), (46, 90), (46, 101), (36, 104), (18, 102)])
    f.melt([(84, 86), (108, 86), (108, 99), (96, 102), (84, 99)])
    flower(f)
    A.hand(f, 'fist', 'L', SL, on=on + ['stem'], joined=False)
    for s, at, pose in (('R', SR, 'belt'), ('L', SL, 'fist')):
        x, y = A.turn([A.WRIST['belt' if pose == 'belt' else 'hold']], s, at)[0]
        e = A.turn([[q for q in A.ARMS[pose] if len(q) > 2][0][:2]], s, at)[0]
        n = np.hypot(x - e[0], y - e[1])
        u, v = (x - e[0]) / n, (y - e[1]) / n
        f.form('cuff' + s, tube([(x - 5.6 * u, y - 5.6 * v), (x + 0.6 * u, y + 0.6 * v)], (5.6, 5.4), cap=False), 'black', k=0.7, lower=0.1, cast=((round(u), round(v), 1.2),), cast_on=['hand' + s])


# ---- the hair: a fringe swept to one side, a band, the rest drawn up to the crown and down her back in one tail
def tail(f):
    """from the crown, over and down behind her shoulder: one mass, two dark wedges, one broken light"""
    f.mass('tail', [(79, 19), (82, 10), (91, 8), (99.4, 12.6), (105, 23.6), (107, 37), (105.4, 51), (101.8, 64), (101, 77), (104, 88), (110, 97), (110, 97), (102.6, 97), (98, 108), (92, 108), (88.6, 96), (87.4, 82), (87.6, 66), (86.4, 52),
                    (85.4, 38), (83.6, 26)], lower=0.3)
    f.wedge('tail', [(90.4, 106), (91.4, 88), (92.6, 70), (95.6, 53)], (2.6, 2.5, 1.5, 0), 1.7)
    f.wedge('tail', [(100, 98), (98.8, 85), (99.6, 72)], (1.8, 1.5, 0), 1.3)
    f.wedge('tail', [(82, 16), (90, 15.6), (96, 24), (98.6, 37)], (0.8, 1.8, 1.5, 0), 1.4)
    f.wedge('tail', [(87.6, 11), (96.4, 15), (102, 27)], (0, 2.5, 0), -1.6)
    f.wedge('tail', [(104, 38), (102.6, 49), (98.6, 60)], (0, 2.0, 0), -1.1)
    f.wedge('tail', [(95.6, 74), (95, 86), (96.6, 96)], (0, 1.5, 0), -0.8)


def hair(f, wear):
    m = 'red' if wear == 'day' else 'black'
    on = ['face', 'ear', 'torso', 'vest', 'fL', 'colL', 'hLine']
    low = dict(cast=((1, 1, 1.0), (2, 2, 0.6)), cast_on=on)
    # the cap of hair behind the band, drawn back to the crown
    f.form('dome', spline([(43.6, 42), (43, 32), (50, 22), (60, 17), (70, 16), (80, 19.6), (87, 29), (87.6, 42), (78, 30), (64, 26), (51, 31)]), 'hair', k=0.6, group='hair', cast=())
    for q in ([(48, 30), (56, 23), (68, 18)], [(58, 26), (66, 21), (73, 18)], [(84, 32), (80, 24), (74, 19)]):
        f.fold('dome', q, w=2.6, d=1.4, lip=1.0, ends=(0.15, 0.1))
    f.form('tie', tube([(84.4, 7.4), (89.4, 11), (91.4, 17), (89.8, 23.6), (85, 28.6)], (1.8, 2.1, 2.2, 2.1, 1.7), cap=False), m, k=0.9, clip=['dome', 'tail'], cast=((1, 0, 1.4), (2, 1, 0.8)), cast_on=['dome', 'tail'])
    # in front of the band: a broad sweep to the near side, a chin-long lock beside it, a dark wedge between the two
    f.form('hUnder', spline([(52, 30), (43, 38), (39.6, 54), (40.6, 72), (46.6, 86), (50, 80), (47.4, 66), (47, 52), (54, 42)]), 'hair', k=0.3, lower=2.4, cast=((1, 1, 0.8),), cast_on='face')
    f.form('hLine', spline([(45, 56), (42.4, 42), (47, 33), (56, 27.6), (66, 26), (77, 28.6), (85, 36), (87.6, 46), (87, 58), (84.4, 54), (83, 45), (77, 37), (69, 34), (59, 35.6), (50.6, 43)]), 'hair', k=0.4, lower=0.9, cast=((0, 1, 1.1), (0, 2, 0.6)), cast_on='face')
    f.mass('hFar', [(66, 27), (77, 28), (85.4, 35), (87.8, 43), (86.6, 50), (83.6, 57), (83.6, 57), (83.8, 50), (82.6, 45), (78, 38), (71, 34)], lower=0.4, on=on)
    f.wedge('hFar', [(74, 32), (81, 37.6), (85, 47)], (0.8, 1.3, 0), 1.3)
    f.mass('hNear', [(60, 26), (49, 28), (42, 37), (38.4, 48), (37.4, 60), (38.8, 71), (42.4, 80), (47.8, 88), (47.8, 88), (47.4, 79), (45.6, 70), (44.6, 60), (46, 50), (53, 40)], lower=0.35, on=on)
    f.wedge('hNear', [(47.4, 87), (43.4, 77), (41.6, 65), (43.4, 52)], (1.2, 2.0, 1.4, 0), 1.6)
    f.wedge('hNear', [(42.4, 39), (40, 48), (39.6, 58)], (0, 1.6, 0), -1.3)
    f.wedge('hNear', [(40.6, 66), (42, 73), (45, 80)], (0, 0.9, 0), -0.6)
    f.mass('hSweep', [(78, 28), (66, 26.4), (55, 29), (47, 37), (42.4, 47), (41.6, 56), (43.4, 64), (43.4, 64), (45, 55), (49.4, 46.6), (58, 40.4), (68, 36.4), (77, 33.6)], lower=-0.1, on=on + ['hNear'])
    f.wedge('hSweep', [(76, 32), (65, 34.6), (55, 40.4), (47.4, 50)], (0.6, 1.5, 1.4, 0), 1.3)
    f.wedge('hSweep', [(65, 28.8), (55, 33), (48.6, 41.6)], (0, 2.7, 0), -1.7)
    f.wedge('hSweep', [(44.6, 47), (43.6, 53), (43.6, 59)], (0, 0.9, 0), -0.8)
    f.ink([(49, 33.6), (43.6, 43), (42, 54), (43.6, 61)], RAMPS['hair'][1], on=['hNear', 'hSweep'])
    f.form('band', tube([(35, 48), (39.6, 38.6), (46.6, 29.8), (56, 24.4), (66, 22.8), (76, 24.8), (83, 30.6), (86, 38), (87, 47)], (2, 2.4, 2.8, 3, 3, 3, 2.7, 2.2, 1.6), cap=False), m, k=0.8, clip=['hLine', 'hNear', 'hSweep', 'hFar', 'dome', 'hUnder'], cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['hLine', 'hNear', 'hSweep', 'hFar'])
    f.glow('band', (53, 26), 7, 3, 0.9, rot=-28)


# the near eye typed once, the far one is its mirror: both on one row, one size, one lid; an iris a pixel narrower than a girl's
NEAR = {
    'neutral': ['....tttttt...', '..tsssssssst.', '...LLLLLLLL..', 'L.LLLLLLLLLL.', 'LLLwwddddwLL.', '.LWWdHHddeWl.', '..WWdHHdeeWw.', '..WWdeedeeWw.', '..wwdeffeeww.', '...wwdfgdww..', '....llmml....'],
    'warm': ['....tttttt...', '..tsssssssst.', '...LLLLLLLL..', 'L.LLLLLLLLLL.', 'LLLwwddddwLL.', '.LWWdHHddeWl.', '..WWdHHdeeWw.', '..wwdeffeeww.', '...lldfgdll..', '.....mmmm....', '.............'],
    'laughing': ['.............', '.............', '....tttttt...', '...LLLLLLL...', '.LLLLLLLLLLL.', 'LLLL.....LLLL', 'LL.........L.', '.............', '....mmmmm....', '.............', '.............'],
    'worried': ['........ttt..', '.....ttssst..', '.......LLLLL.', '....LLLLLLLL.', '.LLLLwdddwLL.', 'LLWWdHHddeWl.', '..WWdHHdeeWw.', '..WWdeedeeWw.', '..wwdeffeeww.', '...wwdfgdww..', '...lllmmmll..'],
    'afraid': ['....tttttt...', '...LLLLLLLL..', '.LLLLLLLLLLL.', 'LLWWWdddWWWL.', '..WWdHHdeWWw.', '..WWdHHdeWWw.', '..WWdeedeWWw.', '..WWdeffeWWw.', '...wWfgfWWw..', '....llmmml...', '.............'],
    'cold': ['.............', '.............', '..tttttttttt.', '.SSSSSSSSSSS.', '.LLLLLLLLLLL.', 'LLLwwddddwLLL', '..WWdHHddeWl.', '..WWdeedeeWw.', '..wwdeffeeww.', '...wwdfgdww..', '....llmml....'],
}
FACE = dict(
    iris=('#1e3a18', '#477a30', '#86b852', '#cbe690'), brow=('#8c5220', '#b57a38'), eye=dict(S='#d89a78', s='#c08068', t='#deaa88', m='#b46a54'), blush=('#f0b48c', '#eca983'), cheek=65,
    mouth=dict(o='#8c362e', r='#c25c4c', p='#de8872', h='#f6bca4'),
    nose=[(63, 63, '5'), (63, 64, '6'), (62, 66, '2'), (63, 67, '1'), (64, 67, '3'), (65, 67, '1'), (66, 66, '2'), (64, 68, '3')],
    lines=[(55, 70, '3'), (54, 71, '3'), (73, 70, '3'), (74, 71, '3')],                                            # her years: one soft fold beside the mouth
    EYES={k: eyes(v) for k, v in NEAR.items()},
    BROWS={'neutral': (44, ['...bbbbbbbb.', '.bbbbbbbbbb.', '.bbb....ccc.']), 'warm': (43, ['....bbbbbb..', '.bbbbbbbbbb.', '.bbb....ccc.']), 'laughing': (43, ['...bbbbbb...', '.bbbbbbbbbb.', '.bbb....ccc.']),
           'worried': (42, ['........bbb.', '.....bbbbbbb', '..bbbbbbb...', '.bbbb.......'], 1), 'afraid': (40, ['.........bbb', '......bbbbbb', '...bbbbbb...', '.bbbbb......', '.bb.........'], 1), 'cold': (46, ['.bbbbbbbbb..', '.bbbbbbbbbbb', '........cccc'])},
    MOUTH={'neutral': (57, 70, ['.....rr.rr.....', '.o.rrrrrrrrr.o.', '..ooooooooooo..', '....pphhppp....', '.....ppppp.....', '......sss......']),
           'warm': (57, 70, ['.o...........o.', '.oo..rr.rr..oo.', '..orrrrrrrrro..', '...oZZZZZZZo...', '....ooooooo....', '....pphhppp....', '.....ppppp.....', '......sss......']),
           'laughing': (56, 70, ['o...............o', 'oorrrrrr.rrrrrroo', '.oZZZZZZZZZZZZZo.', '..oZZZZZZZZZZZo..', '..ooMMMMMMMMMoo..', '...ooMMqqqMMoo...', '....rooooooor....', '......pphpp......', '.......sss.......']),
           'worried': (58, 71, ['....rrrrr....', '..rrooooorr..', '.oo.......oo.', '....pphpp....', '.....ppp.....', '.....sss.....']),
           'afraid': (59, 70, ['...rr.rr...', '..rrrrrrr..', '.ooZZZZZoo.', '.oMMMMMMMo.', '.oMMMMMMMo.', 'o.ooooooo.o', '...ppppp...', '....sss....']),
           'cold': (59, 72, ['...rrrrr...', '.ooooooooo.', '...pphpp...', '....sss....'])})
JAW = both([(64, 28), (52, 30.8), (45.2, 41), (43.4, 53), (43.8, 62), (46.4, 70), (51, 76.4), (57.2, 81), (64, 82.6)])                      # firm but rounded: a soft cheek, a chin little wider than the mouth


def strong(x, y):
    """a carpenter's: broad shoulders, the hips as they were"""
    return 64 + (x - 64) * (1.095 - 0.07 * np.clip((y - 120) / 46, 0, 1)), y


LEAN = 0                                                                     # the head is held straight
LINE_ = '\u201cHold this end. No, the other end.\u201d'      # a plain line for the critics' talk box


def build(look='neutral', wear='day'):
    f = Lady(RAMPS, MID, INNER, GAIN)
    bare = wear == 'bare'
    f.at, f.lean = (0, 0), LEAN
    if not bare:
        tail(f)
    f.at, f.lean, f.build, f.belly = (0, -2), 0, strong, 3.0
    W.torso(f, TRUNK, neckline=not bare)
    if bare:
        W.dummy(f)
    else:
        clothes(f, wear)
        if wear == 'day':
            tools(f)
    arms(f, wear)
    f.at, f.lean, f.build = (0, 0), LEAN, None
    W.head(f, on=['torso', 'vest', 'colL', 'colR'], cheek=0.2, outline=JAW)
    f.form('ear', spline([(84, 51), (87, 49.6), (89, 52), (88.4, 57), (86.4, 62), (84, 62.6)]), 'skin', k=0.6, lower=0.6, cast=())
    f.fold('ear', [(87.4, 52), (86, 55), (86.4, 59)], w=1.6, d=1.4, lip=0.3, ends=(0.1, 0.2))
    W.features(f, look, FACE)
    if not bare:
        f.form('stud', oval((86, 63.4), 1.3, 1.3), 'gold', k=0.8, cast=())
        hair(f, wear)
        W.brow_over(f, look, FACE, ['hSweep', 'hNear', 'hLine'])
    return f


def bust(look='neutral', wear='day'):
    return build(look, wear).render()


def faces(wear='day'):
    return W.six(bust, wear)


def night(a):
    return W.night(a, [(RAMPS['black'][3], (8, 9, 15)), (RAMPS['black'][4], (8, 9, 15)), (RAMPS['black'][2], (8, 9, 14))], RAMPS['skin'])


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) > 1 and a[0] in ('one', 'bare'):
        Image.fromarray(bust(*a[2:4]) if a[0] == 'one' else bust('neutral', 'bare')).save(a[1])
    elif len(a) > 1 and a[0] == 'install':
        for wear, n in (('day', 'nell'), ('mourning', 'nell_mourning')):
            s = faces(wear)
            Image.fromarray(s).save(os.path.join(a[1], n + '.png'), optimize=True)
            Image.fromarray(night(s)).save(os.path.join(a[1], n + '_night.png'), optimize=True)
    elif len(a) > 1 and a[0] == 'judge':
        b = bust()
        judge(a[1], b, night(b), faces(), 'nell', 'Nell', LINE_, head=(34, 6, 110, 92))
    else:
        print(__doc__)
