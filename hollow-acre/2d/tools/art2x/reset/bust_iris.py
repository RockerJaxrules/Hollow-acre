#!/usr/bin/env python3
"""IRIS's bust (id iris, 38), on the brush box (bust_men.Fig), the women's head and body (bust_lady.py) and the arm sheet (bust_arms.py),
after her walking figure: a dressmaker with pale blonde waves, blue eyes, a rose-pink jacket open over a purple dress with a low neckline, a
yellow tape measure round her neck, a red corsage in one hand and the other on her hip. At a funeral the jacket is black and closed, a
handkerchief in her hand.

  python3 bust_iris.py one <out.png> [look] [day|mourning]
  python3 bust_iris.py bare <out.png>        head, neck and arms, the trunk a plain form
  python3 bust_iris.py install <folder>      the four sheets of six faces
  python3 bust_iris.py judge <folder>        the critics' folder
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
from bust_men import oval, spline, tube  # noqa: E402

RAMPS = {
    'skin': ['#80403c', '#ba6c64', '#d99384', '#eeb8a2', '#f9d2bc', '#fee8d8', '#fff7ee'],
    'hair': ['#5a4030', '#8a6a48', '#b8965e', '#d8ba7c', '#ebd49a', '#f7e8bc', '#fffae4'],
    'rose': ['#5c1f38', '#8a3454', '#b44e72', '#d06c8e', '#e592ac', '#f4bccb'],
    'plum': ['#22163c', '#35245c', '#4c357c', '#644a98', '#8168b2', '#a690cc'],
    'black': ['#0b0a10', '#14131b', '#1f1e29', '#2b2a37', '#3b3a4a', '#515062'],
    'slate': ['#17161f', '#262533', '#383747', '#4c4b5e', '#646378', '#83829a'],
    'tape': ['#6a4a12', '#a87c20', '#dcae36', '#f4d45e', '#fdf0a4'],
    'red': ['#5a0f1c', '#8e1c2a', '#c0303a', '#e0544e', '#f48c78'],
    'cushion': ['#123c40', '#1f5e60', '#35858a', '#5fb0ac', '#9cd8cc'],
    'leaf': ['#1c3020', '#2f5a38', '#4c8050', '#7eac6c'],
    'linen': ['#8a8a9e', '#b0b0c4', '#d2d2de', '#eceaea', '#fbf8f2', '#ffffff'],
    'gold': ['#6e451c', '#b07c2a', '#e2b448', '#f8e08a'],
    'gray': ['#34323e', '#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a', '#9a98b0'],
}
MID = {'skin': 4.1, 'hair': 3.5, 'rose': 2.8, 'plum': 2.5, 'black': 2.4, 'slate': 2.5, 'tape': 2.5, 'red': 2.3, 'leaf': 2.0, 'cushion': 2.4, 'linen': 3.4, 'gold': 2.0, 'gray': 2.8}
GAIN = {'skin': 3.3, 'hair': 4.4, 'rose': 3.8, 'plum': 3.8, 'black': 3.8, 'slate': 3.6, 'tape': 2.8, 'red': 3.2, 'leaf': 2.6, 'cushion': 3.4, 'linen': 3.0, 'gold': 3.0, 'gray': 3.4}
INNER = {'skin': '#80403c', 'hair': '#6e5034', 'rose': '#5c1f38', 'plum': '#22163c', 'black': '#08070b', 'slate': '#100f16', 'linen': '#8a8a9e', 'tape': '#6a4a12', 'red': '#5a0f1c'}
LEAN = 0                                                                       # she holds herself straight and looks straight at you
LONG = both([(64, 27.4), (52.4, 30.2), (45.6, 40.6), (43.8, 52), (44.4, 61), (47.2, 69), (51.8, 75.8), (57.8, 80.6), (64, 82)])                # a soft cheekbone, a slim round chin


def slim(x, y):
    """a long neck, narrow sloping shoulders"""
    return 64 + (x - 64) * 0.965, y + 3.4 - 0.4 * np.clip((y - 100) / 60, 0, 1)


TRUNK = [(x + 2.4 * np.clip((y - 158) / 14, 0, 1), y - 1.5 * np.clip((y - 158) / 14, 0, 1) * (y < 200)) if x > 70 and y > 158 else (x, y) for x, y in TORSO]
DRESS = [(42, 95), (42, 95), (47, 94), (47, 94), (49, 104), (52.8, 112), (58.4, 116.8), (64.4, 121), (70.2, 116.6), (75.4, 111.6), (78.8, 103), (80.6, 91.6), (80.6, 91.6), (86, 92.6), (86, 92.6), (92, 118),
         (90, 156), (90, 156), (64, 160), (40, 157), (40, 157), (38, 120)]
SKIRT = [(43.4, 153), (43.4, 153), (64, 156.6), (86, 151), (86, 151), (92, 164), (98, 178), (101.6, 192), (103, 208), (103, 208), (28, 208), (28, 208), (30, 192), (34, 178), (39, 165)]
FRONT_L = [(48, 92.6), (40, 95.8), (31, 99.4), (25.8, 105), (31, 116), (36.6, 125), (39.4, 135), (41, 145), (42, 152), (38.6, 163), (34, 174), (31.6, 184), (31.6, 184), (40, 187.6), (48, 186), (48, 186), (51.6, 172),
           (54, 156), (54.6, 142), (52, 128), (47.6, 112), (46.4, 101)]
FRONT_R = [(80, 90.6), (88, 93.2), (96, 95.6), (101.2, 102), (95.4, 114), (91.4, 124), (89.6, 134), (88, 145), (87, 153), (91, 163), (96.6, 173), (100, 182), (100, 182), (91, 185), (82, 183.6), (82, 183.6), (77.6, 170),
           (75.6, 156), (75.4, 142), (78, 128), (82.6, 112), (82.4, 100)]


def clothes(f, wear):
    day = wear == 'day'
    body = [spline(TRUNK)]
    m, d = ('rose', 'plum') if day else ('black', 'slate')
    dress = DRESS if day else [(46, 92), (52, 90), (58, 93), (65, 94), (72, 92), (77, 88), (84, 90), (92, 118), (90, 156), (90, 156), (64, 160), (40, 157), (40, 157), (38, 120)]
    f.form('vest', spline(dress), d, k=0.5, clip=['torso'], body=body, cast=((0, 1, 0.9), (0, 2, 0.4)), cast_on='torso')
    f.form('skirt', spline(SKIRT), d, k=0.5, lower=0.2, body=body, cast=())
    f.glow('vest', (57, 124), 14, 12, 0.9, rot=-14)
    f.fold('vest', [(50, 135), (58, 139), (66, 137.4), (74, 139), (82, 134)], w=7, d=1.2, lip=0.3, ends=(0.1, 0.1))
    f.fold('vest', [(57, 126), (58.6, 140), (59.4, 156)], w=2.4, d=0.8, lip=0.5, ends=(0.2, 0.1))
    f.fold('vest', [(73, 126), (71.6, 140), (70.4, 156)], w=2.4, d=0.8, lip=0.4, side=-1, ends=(0.2, 0.1))
    for q, s in (([(50, 158), (44, 176), (37, 206)], 1), ([(57, 159), (53, 180), (49, 206)], 1), ([(64, 159), (64, 180), (63, 206)], 1), ([(71, 158), (75, 180), (78, 206)], -1), ([(78, 157), (85, 176), (92, 206)], -1)):
        f.fold('skirt', q, w=6, d=1.7, lip=1.0, side=s, ends=(0.03, 0.05))
    f.form('sash', tube([(43, 154), (54, 156.6), (65, 157.4), (76, 156), (87, 151.6)], (2.5, 2.6, 2.6, 2.6, 2.5), cap=False), d, k=0.8, lower=1.0, clip=['vest', 'skirt'], cast=((0, 1, 1.2), (0, 2, 0.5)), cast_on='skirt')
    for n, q, low, s in (('fR', FRONT_R, 0.3, -1), ('fL', FRONT_L, 0.0, 1)):
        if not day:                                                         # buttoned to the waist
            q = q[:-6] + ([(66, 156), (66.6, 142), (66.6, 128), (66, 112), (60, 101), (52, 95)] if n == 'fL' else [(64, 156), (64, 142), (64, 128), (66, 112), (71.6, 100), (78, 93)])
        f.form(n, spline(q), m, k=0.6, lower=low, body=body, cast=((s, 1, 1.4), (s * 2, 2, 0.7)), cast_on=['vest', 'torso', 'skirt', 'sash', 'fR'])
    f.glow('fL', (41, 116), 12, 16, 0.7)
    f.plane('fR', [(86, 100), (102, 100), (94, 124), (90, 150), (100, 184), (90, 186), (84, 160), (87, 130)], -0.8, 2.4)
    for on, q, s, k in (('fL', [(53, 131), (47, 134), (39, 136)], 1, 1.4), ('fL', [(53, 151), (47, 152), (41, 155)], 1, 1.6), ('fL', [(48, 160), (43, 170), (39, 184)], 1, 1.3),
                        ('fR', [(77, 130), (84, 133), (91, 134)], -1, 1.4), ('fR', [(76, 151), (82, 151.6), (88, 154)], -1, 1.6), ('fR', [(82, 160), (87, 170), (92, 183)], -1, 1.3)):
        f.fold(on, q, w=5, d=k, lip=0.7, side=s, ends=(0.1, 0.4))
    if day:                                                                 # a shawl collar that rolls down the open edge
        cl = [(49.6, 89), (44, 92.6), (39, 100), (38.6, 110), (43, 122), (49, 134), (54.6, 143), (54.6, 143), (52.4, 128), (47.8, 112), (46.6, 101), (50, 94)]
        cr = [(78.8, 87), (85, 91), (90, 98), (90.6, 108), (86.6, 120), (81, 132), (75.4, 143), (75.4, 143), (78, 128), (82.4, 112), (82.2, 100), (79, 93)]
    else:
        cl = [(50, 89), (44.4, 93), (42, 101), (47, 107), (57, 113), (66, 119), (66, 119), (64.6, 111), (58, 101), (52, 95)]
        cr = [(78.8, 87), (85, 91), (87, 99), (82, 105.6), (74, 112), (66.4, 119), (66.4, 119), (67, 111), (72.6, 100), (78, 93)]
    for n, q, low in (('colR', cr, 0.35), ('colL', cl, -0.35)):
        f.form(n, spline(q), m, k=0.8, lower=low, cast=((1, 1, 1.3), (0, 2, 0.8)), cast_on=['fL', 'fR', 'torso', 'vest'])
    if not day:
        for i, y in enumerate((126, 140)):
            f.form('b%d' % i, oval((62.6, y), 1.9, 1.9), 'gray', k=0.9, cast=((0, 1, 1.2),), cast_on=['fL', 'fR'])


def tape(f, wear='day', part='tLtR'):
    """her tape measure round her neck: one end hangs down in front, the other is between her fingers and falls from there"""
    on = ['fL', 'fR', 'colL', 'colR', 'torso', 'vest', 'skirt', 'sleeveL', 'sleeveR']
    x, y = A.tip('up', 'R', SR)
    old = f.keep
    f.keep = f.where('torso') & (f.cover([f._o([(56.4, 70), (72, 70), (72.4, 84), (74, 92.6), (54, 92.6), (56, 84)])]) >= 0.5)      # it comes out from behind her neck
    tR = [(68, 80), (75.4, 86), (x + 0.4, y), (x - 2.4, y + 8), (x - 2, y + 22), (x - 4, y + 34), (x - 3, y + 44)]
    tL = [(60, 80), (53, 88), (47.6, 98), (45, 112), (46.4, 130), (47, 150), (45, 171)]
    for n, q, low in (('tL', tL, 0.0), ('tR', tR, 0.2)):
        if n not in part or (n == 'tL' and wear == 'bare'):
            continue
        f.form(n, tube(q, (2.3,) * len(q), cap=False), 'tape', k=0.5, lower=low, cast=((1, 1, 1.4), (1, 2, 0.6)), cast_on=on)
        P = np.array(q)
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
        for i, k in enumerate(np.arange(4, s[-1] - 2, 4.0)):
            px, py = np.interp(k, s, P[:, 0]), np.interp(k, s, P[:, 1])
            f.ink([(px - 1.6, py), (px + (1.4 if i % 3 == 0 else -0.4), py)], RAMPS['tape'][0], on=n)
        px, py = q[-1]
        f.form(n + 'e', spline([p for v in ((px - 2.8, py - 1.6), (px + 2.8, py - 1.4), (px + 2.6, py + 2.2), (px - 2.8, py + 2)) for p in (v, v)]), 'gold', k=0.6, cast=((1, 1, 1.0),), cast_on=on)
    f.keep = old


def pins(f):
    """a teal pincushion on a strap round her wrist, three pins in it"""
    x, y = A.axis('up', 'R', SR)[1]
    on = ['sleeveR', 'cuffR', 'handR', 'fR', 'vest', 'colR']
    f.form('pinband', tube([(x - 5.8, y + 2.6), (x, y + 4.2), (x + 6, y + 3.4)], (2.0, 2.1, 2.0), cap=False), 'cushion', k=0.6, lower=1.0, clip=['handR', 'sleeveR', 'cuffR'], cast=((0, 1, 1.0),), cast_on=on)
    f.form('cushion', oval((x + 3.2, y + 2.4), 5.2, 4.9), 'cushion', k=1.0, cast=((1, 1, 1.4),), cast_on=on + ['pinband'])
    for q in ([(x + 3.2, y - 2.2), (x + 2.6, y + 2.4), (x + 3, y + 7)], [(x - 1.4, y + 1.6), (x + 3, y + 2.6), (x + 8, y + 1.6)]):
        f.ink(q, RAMPS['cushion'][1], on='cushion')
    for (a, b), (c, d), k in (((x + 1.4, y + 0.6), (x - 0.4, y - 4.6), 'tape'), ((x + 4.6, y - 0.4), (x + 5.4, y - 6), 'linen'), ((x + 6.4, y + 1.4), (x + 10.4, y - 2.4), 'tape')):
        f.ink([(a, b), (c, d)], '#d9dde4', on=None, straight=True)
        q = f._o([(c, d)])[0]
        for dx, dy in ((0, 0), (1, 0), (0, -1), (1, -1)):
            f.over[int(q[1]) + dy, int(q[0]) + dx], f.on[int(q[1]) + dy, int(q[0]) + dx] = [int(RAMPS[k][-2][i:i + 2], 16) for i in (1, 3, 5)], True


def kerchief(f):
    """a folded handkerchief that hangs soft from her thumb: broad quiet folds, one rounded corner lower than the other"""
    on = ['vest', 'fL', 'fR', 'handL', 'b0', 'b1', 'sleeveL', 'sleeveR'] + ['handL.f%d' % i for i in range(4)]
    f.form('cloth.b', spline([(66, 131), (74, 127.6), (84, 128.6), (89.6, 133), (90.4, 142), (88.6, 151), (82, 153), (77, 145), (70, 139)]), 'linen', k=0.5, lower=1.1, cast=((1, 1, 1.3), (1, 2, 0.6)), cast_on=on)
    f.form('cloth', spline([(63.4, 131), (69, 127.4), (77, 129), (82.6, 133.6), (84.4, 142), (83, 152), (79.6, 160), (72.6, 158.4), (68.4, 150), (64.4, 140)]), 'linen', k=0.5, group='cloth', cast=((1, 1, 1.2),), cast_on=on + ['cloth.b'])
    for q, d in (([(69, 134), (73, 144), (75, 158)], 1.3), ([(72, 132.6), (79, 140), (81.6, 152)], 1.1)):
        f.fold('cloth', q, w=5, d=d, lip=0.7, ends=(0.15, 0.1))


def arms(f, wear):
    on = ['torso', 'vest', 'skirt', 'sash', 'fL', 'fR', 'colL', 'colR', 'tL', 'tR']
    if wear == 'bare':
        A.arm(f, 'low', 'L', SL, on=on)
        A.hand(f, 'under', 'L', SL, on=on)
        A.arm(f, 'up', 'R', SR, on=on + ['armL', 'handL'], lower=0.2)
        tape(f, wear)
        A.hand(f, 'up', 'R', SR, on=on + ['armR'])
        A.shoulder(f, 'R', SR)
        A.shoulder(f, 'L', SL)
        return
    if wear == 'day':                                                       # one arm across her waist, the elbow of the other in its hand, the tape's end between her fingers
        tape(f, part='tL')
        A.sleeve(f, 'low', 'L', SL, 'rose', d=1.7, on=on)
        f.melt([(18, 90), (46, 90), (46, 101), (36, 104), (18, 102)])
        A.hand(f, 'under', 'L', SL, on=on, joined=False)
        A.cuff(f, 'under', 'L', SL, 'rose', a=7, b=0.4, r=(6.2, 5.8))
        A.sleeve(f, 'up', 'R', SR, 'rose', d=1.7, on=on + ['sleeveL', 'handL', 'cuffL'], lower=0.2)
        f.melt([(84, 86), (108, 86), (108, 99), (96, 102), (84, 99)])
        tape(f, part='tR')
        A.hand(f, 'up', 'R', SR, on=on + ['sleeveR', 'tR'], joined=False)
        A.cuff(f, 'up', 'R', SR, 'rose', a=9, b=3.4, r=(6.0, 5.6))
        pins(f)
        return
    A.sleeve(f, 'hug', 'R', SR, 'black', d=1.7, on=on, lower=0.3)
    f.melt([(84, 86), (108, 86), (108, 99), (96, 102), (84, 99)])
    A.hand(f, 'hug', 'R', SR, on=on, lower=0.25, joined=False)
    A.sleeve(f, 'hold', 'L', SL, 'black', d=1.7, on=on + ['sleeveR', 'handR'])
    f.melt([(18, 90), (46, 90), (46, 101), (36, 104), (18, 102)])
    A.hand(f, 'hold', 'L', SL, on=on, joined=False)
    kerchief(f)
    A.thumb(f, 'L', SL, on=['handL', 'cloth'])
    for s, at, pose in (('R', SR, 'hug'), ('L', SL, 'hold')):
        A.cuff(f, pose, s, at, 'black', a=7, b=0.4, r=(6.2, 5.8), lower=0.1 if s == 'L' else 0.35)


# ---- the hair: soft waves from a side parting to the shoulder, the near side turned out in front of it, the far side behind
def hair_back(f):
    f.form('hBack', spline([(68, 18), (52, 20), (39, 32), (35, 52), (37, 74), (33, 90), (46, 98), (64, 98), (84, 97), (95, 84), (95, 60), (96, 48), (92, 31), (82, 20)]), 'hair', k=0.3, lower=2.4)


NEAR_ = [(72, 16.4), (60, 16), (48.6, 20), (39.6, 28.6), (34.4, 40), (33, 52), (35.4, 63), (35, 73), (30.6, 83), (24, 90.6), (15.6, 94.6), (15.6, 94.6), (24, 98), (31, 97.6), (31, 97.6), (28.6, 104), (24, 109), (24, 109),
         (34, 108), (42, 101.6), (47.4, 92.6), (49.4, 84), (47.6, 74), (45.2, 64), (45.6, 53), (49.6, 43), (57, 34.6), (66, 30), (73, 27)]
SWEEP = [(73, 18), (63, 21.4), (53.6, 28.6), (46, 38.6), (42, 50), (42.6, 61), (45.6, 72), (46.4, 83), (43.4, 93), (36, 101.6), (36, 101.6), (45, 99), (51, 90), (52.2, 80), (49.8, 70), (47.4, 60), (48.6, 50), (53, 42), (59.6, 35.6),
         (66, 32), (71.4, 30), (73.4, 26)]
FAR_ = [(68, 16.4), (79, 16.4), (89.4, 21.6), (96.4, 31), (99, 43), (97.6, 55), (95, 65), (96.4, 75), (100.6, 83.4), (106.6, 88), (106.6, 88), (101, 91.4), (95.6, 92), (92, 98), (84, 98), (84.4, 88), (86.6, 78), (85, 67), (86.4, 57),
        (85.6, 48), (82, 40), (77, 35), (71.6, 30.4), (69, 27)]


def hair(f):
    f.form('hLine', spline([(45, 52), (43, 34), (52, 25), (66, 23), (80, 25), (86, 34), (86.4, 54), (83.4, 44.6), (77.4, 37.6), (70, 33.6), (62, 35), (54, 40), (47.6, 47)]), 'hair', k=0.3, lower=0.7, group='hair', cast=((0, 1, 1.0), (0, 2, 0.5)), cast_on='face')
    on = ['face', 'hLine', 'torso', 'vest', 'fL', 'fR', 'colL', 'colR', 'tL', 'tR', 'sleeveL', 'sleeveR']
    keep = f.keep
    f.mass('hFar', FAR_, lower=0.5, on=on)
    f.wedge('hFar', [(70, 21), (80, 27), (87, 37), (89.6, 50)], (0.6, 1.6, 1.4, 0), 1.4)
    f.wedge('hFar', [(90, 97), (91, 84), (89, 72), (91, 59)], (2.4, 2.3, 1.4, 0), 1.6)
    f.wedge('hFar', [(82, 20.6), (90, 26.6), (94, 37)], (0, 2.6, 0), -1.4)
    f.wedge('hFar', [(93.4, 66), (95.6, 76), (99.6, 84)], (0, 1.8, 0), -1.0)
    f.keep = None
    f.mass('hNear', NEAR_, on=on)
    f.wedge('hNear', [(30.6, 98.6), (36.6, 93), (40, 84), (39.6, 72)], (2.0, 2.3, 1.5, 0), 1.8)
    f.wedge('hNear', [(43.6, 29), (38.4, 40), (37, 52)], (0, 2.3, 0), -1.3)
    f.wedge('hNear', [(37.6, 67), (36, 78), (30, 87.6)], (0, 2.2, 0), -1.3)
    f.mass('hSweep', SWEEP, lower=-0.1, on=on + ['hNear'])
    f.wedge('hSweep', [(73, 22.8), (62, 29), (53.4, 38), (49, 50)], (0.5, 1.5, 1.3, 0), 1.3)
    f.wedge('hSweep', [(38, 101), (46, 95), (49.4, 86), (47.6, 74)], (0.8, 1.7, 1.3, 0), 1.3)
    f.wedge('hSweep', [(63, 22.4), (52.8, 30), (46, 40.4)], (0, 2.8, 0), -1.6)
    f.wedge('hSweep', [(46, 66), (48.4, 76), (47.6, 87)], (0, 1.6, 0), -1.0)
    f.ink([(48, 34.6), (42.6, 45), (41.6, 57), (44, 67)], RAMPS['hair'][1], on=['hNear', 'hSweep'])
    f.ink([(45.6, 78), (45, 88), (40, 97)], RAMPS['hair'][1], on=['hNear', 'hSweep'])
    f.keep = keep
    # two strands from the one parting line, over her brow
    for i, (p, w, q) in enumerate((([(71.6, 22), (65, 27.6), (59.6, 33), (57, 39.6)], (0.8, 2.6, 2.3, 0), 0.0), ([(73.2, 22), (77.4, 28), (81.4, 34.6), (83, 43.6)], (0.8, 2.3, 2.1, 0), 0.35))):
        f.lock('hS%d' % i, p, w, 'hair', group='hair', light=(0.4, 0.2, 0.8), lower=q, root=0.2, tip=0.3, cast=((1, 1, 1.0),), cast_on=['face', 'hLine'])
    f.ink([(72.6, 17), (72.8, 21), (72.6, 25)], RAMPS['hair'][1], on=['hFar', 'hSweep', 'hNear', 'hLine', 'hS0', 'hS1'])


# the near eye typed once, the far one is its mirror: both on one row, one size, one lid; an iris a pixel narrower than a girl's
NEAR = {                                                                       # a long narrow eye with a drawn-out corner
    'neutral': ['.....ttttttt..', '..ttsssssssst.', 'L..SSSSSSSSSS.', 'LLLLLLLLLLLL..', '.LLLLLLLLLLLL.', '..LWWdHHddeLL.', '...WWdHHdeeWw.', '...wWdeffeeWw.', '....wwdfgdww..', '.....llmmml...', '..............'],
    'warm': ['.....ttttttt..', '..ttsssssssst.', 'L..SSSSSSSSSS.', 'LLLLLLLLLLLL..', '.LLLLLLLLLLLL.', '..LWWdHHddeLL.', '...WWdHHdeeWw.', '...wwdeffeew..', '....lldfgdll..', '......mmmm....', '..............'],
    'laughing': ['..............', '..............', '.....ttttttt..', 'L...LLLLLLLL..', '.LLLLLLLLLLLL.', '..LLL.....LLLL', '..L.........L.', '..............', '.....mmmmm....', '..............', '..............'],
    'worried': ['........tttt..', '......tssst...', '.......LLLLLL.', 'L...LLLLLLLLL.', 'LLLLLwwdddwLL.', '..LWWdHHddeWl.', '...WWdHHdeeWw.', '...wWdeffeeWw.', '....wwdfgdww..', '....lllmmmll..', '..............'],
    'afraid': ['.....tttttt...', '....LLLLLLLL..', 'LL.LLLLLLLLLL.', '..LWWWdddWWWL.', '...WWdHHdeWWw.', '...WWdHHdeWWw.', '...WWdeffeWWw.', '....wWfgfWWw..', '.....llmmml...', '..............', '..............'],
    'cold': ['..............', '...tttttttttt.', '..SSSSSSSSSSS.', 'LLSSSSSSSSSSS.', 'LLLLLLLLLLLLLL', '...LwwddddwLL.', '...WWdHHdeeWw.', '...wWdeffeeWw.', '....wwdfgdww..', '.....llmmml...', '..............'],
}
FACE = dict(
    iris=('#1c2f60', '#3868ae', '#78b0e2', '#d2ecfc'), brow=('#7a572e', '#a27d47'), eye=dict(S='#d59aa0', s='#c08092', t='#e4b2ac', m='#b8707a'), blush=('#f7c8b4', '#f3b6a6'), cheek=65, x=46,
    mouth=dict(o='#84263e', r='#bd4660', p='#de7a8a', h='#fbc8cc'),
    nose=[(63, 62, '5'), (63, 63, '6'), (62, 66, '3'), (63, 66, '2'), (64, 67, '3'), (65, 66, '2'), (66, 66, '3')],
    lines=[(55, 69, '3'), (54, 70, '3'), (73, 69, '3'), (74, 70, '3')],                                            # her years: one soft fold beside the mouth
    EYES={k: eyes(v) for k, v in NEAR.items()},
    BROWS={'neutral': (42, ['..bbbbbb....', '.bbbbbbbbbb.', 'bb.....bbccc']), 'warm': (41, ['..bbbbbb....', '.bbbbbbbbbb.', 'bb.....bbccc']), 'laughing': (42, ['.....bbbb...', '...bbbbbbbb.', '.bbbb....cc.']),
           'worried': (40, ['..........bb', '.......bbbbb', '....bbbbbb..', '.bbbbbb.....', '.bbb........'], 2), 'afraid': (38, ['........bbbb', '.....bbbbbbb', '..bbbbbb....', '.bbbb.......', '.b..........'], 1), 'cold': (45, ['..bbbbbbbb..', '.bbbbbbbbbbb', '........cccc'])},
    MOUTH={'neutral': (58, 69, ['....rr.rr....', 'o.rrrrrrrrr.o', '.ooooooooooo.', '...pphhppp...', '...ppppppp...', '....ppppp....', '.....sss.....']),
           'warm': (58, 69, ['o...........o', '.o..rr.rr..o.', '.oorrrrrrroo.', '..oZZZZZZZo..', '...ooooooo...', '...pphhppp...', '....ppppp....', '.....sss.....']),
           'laughing': (56, 69, ['o...............o', 'oorrrrrr.rrrrrroo', '.oZZZZZZZZZZZZZo.', '..oZZZZZZZZZZZo..', '..ooMMMMMMMMMoo..', '...ooMMqqqMMoo...', '....rppppppprr...', '......pphpp......', '.......sss.......']),
           'worried': (58, 70, ['....rr.rr....', '..rrrrrrrrr..', '.oooooooooo..', 'oo.pphhppp.o.', '....ppppp....', '.....sss.....']),
           'afraid': (59, 69, ['...rr.rr...', '..rrrrrrr..', '.ooZZZZZoo.', '.oMMMMMMMo.', '.oMMMMMMMo.', 'o.ooooooo.o', '...ppppp...', '....sss....']),
           'cold': (58, 70, ['....rr.rr....', '..rrrrrrrrr..', '.ooooooooooo.', '....pphpp....', '....ppppp....', '.....sss.....'])})
LINE_ = '\u201cStand straight. I only need the shoulders.\u201d'      # a plain line for the critics' talk box


def build(look='neutral', wear='day'):
    f = Lady(RAMPS, MID, INNER, GAIN)
    bare = wear == 'bare'
    f.at, f.lean = (0, 0), LEAN
    if not bare:
        hair_back(f)
    f.at, f.lean, f.build = (0, -2), 0, slim
    W.torso(f, TRUNK, neckline=not bare)
    if bare:
        W.dummy(f)
    else:
        f.plane('torso', [(40, 92), (92, 88), (96, 128), (36, 128)], -0.55, 2)                                            # the chest a step below the face
        clothes(f, wear)
    arms(f, wear)
    f.at, f.lean, f.build = (0, 0), LEAN, None
    W.head(f, on=['torso', 'vest', 'colL', 'colR'], outline=LONG, cheek=0.1)
    f.plane('face', [(44, 62), (49, 65), (53.4, 70), (55, 76), (50, 75), (45, 69)], -0.35, 1.2)                      # a soft plane under the cheekbone
    W.features(f, look, FACE)
    if not bare:
        f.behind(['torso', 'vest', 'fL', 'fR', 'colL', 'colR', 'tL', 'tR', 'sleeveL', 'sleeveR'], neck=((40, 60), (90, 60), (90, 86), (76, 90), (52, 90), (40, 86)))
        hair(f)
        f.keep = None
        W.brow_over(f, look, FACE, ['hS0', 'hSweep', 'hLine', 'hNear'])
    return f


def bust(look='neutral', wear='day'):
    return build(look, wear).render()


def faces(wear='day'):
    return W.six(bust, wear)


def night(a):
    return W.night(a, [(RAMPS['black'][3], (8, 9, 15)), (RAMPS['black'][4], (8, 9, 15)), (RAMPS['black'][2], (8, 9, 14))], RAMPS['skin'] + list(FACE['blush']))      # her blush stays as warm as her skin: ungraded it turned blue, like a bruise


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) > 1 and a[0] in ('one', 'bare'):
        Image.fromarray(bust(*a[2:4]) if a[0] == 'one' else bust('neutral', 'bare')).save(a[1])
    elif len(a) > 1 and a[0] == 'install':
        for wear, n in (('day', 'iris'), ('mourning', 'iris_mourning')):
            s = faces(wear)
            Image.fromarray(s).save(os.path.join(a[1], n + '.png'), optimize=True)
            Image.fromarray(night(s)).save(os.path.join(a[1], n + '_night.png'), optimize=True)
    elif len(a) > 1 and a[0] == 'judge':
        b = bust()
        judge(a[1], b, night(b), faces(), 'iris', 'Iris', LINE_, head=(28, 6, 104, 92))
    else:
        print(__doc__)
