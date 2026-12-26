#!/usr/bin/env python3
"""JUNE's bust (id june, 26), the third round, on the brush box (bust_men.Fig), the women's head and body (bust_lady.py) and the arm
sheet (bust_arms.py), after her walking figure: a blue mail carrier's cap with a gold badge, a long ginger plait over one shoulder,
teal eyes, freckles, a blue coat open over a white blouse, a loose red kerchief, a letter in her hand, the mail bag on its strap, the
other hand in her coat pocket. At a funeral the coat is black and closed and her hands are folded.

  python3 bust_june.py one <out.png> [look] [day|mourning]
  python3 bust_june.py install <folder>      the four sheets of six faces
  python3 bust_june.py judge <folder>        the critics' folder
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_arms as A  # noqa: E402
import bust_lady as W  # noqa: E402
from bust_kit import both, judge  # noqa: E402
from bust_lady import SL, SR, Lady, eyes, mirror, rot  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

RAMPS = {
    'skin': ['#7d3b33', '#b8685a', '#d68c76', '#eab093', '#f7caae', '#fde1ca', '#fff3e6'],
    'hair': ['#4a2018', '#702e1a', '#9c4622', '#c4622e', '#de8040', '#f0a35c', '#fcd092'],
    'coat': ['#18203f', '#263360', '#334684', '#4359a0', '#5c76ba', '#86a0d6'],
    'black': ['#0b0a10', '#14131b', '#1f1e29', '#2b2a37', '#3b3a4a', '#515062'],
    'navy': ['#0c0e1c', '#171927', '#25283f', '#3a4060', '#5d6888', '#a2aecb'],
    'linen': ['#8a8a9e', '#b0b0c4', '#d2d2de', '#eceaea', '#fbf8f2', '#ffffff'],
    'red': ['#5e161e', '#90262c', '#bb3a34', '#d9574a', '#ee846c'],
    'tan': ['#584429', '#7f6540', '#a98f5e', '#cbb381', '#e6d6aa'],
    'strap': ['#341c10', '#54321c', '#74482a', '#98663c', '#b98a58'],
    'gold': ['#6e451c', '#b07c2a', '#e2b448', '#f8e08a'],
    'gray': ['#34323e', '#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a', '#9a98b0'],
}
MID = {'skin': 4.1, 'hair': 3.2, 'coat': 2.6, 'black': 2.4, 'navy': 2.2, 'linen': 3.4, 'red': 2.4, 'tan': 2.7, 'strap': 2.2, 'gold': 2.0, 'gray': 2.8}
GAIN = {'skin': 3.4, 'hair': 4.4, 'coat': 4.0, 'black': 3.8, 'navy': 4.0, 'linen': 3.0, 'red': 3.4, 'tan': 3.4, 'strap': 3.0, 'gold': 3.0, 'gray': 3.4}
INNER = {'skin': '#7d3b33', 'hair': '#5a2616', 'coat': '#141a38', 'black': '#08070b', 'linen': '#8a8a9e', 'red': '#5e161e'}

PANEL_L = [(48, 93), (40, 96), (31, 99.6), (26, 105), (31, 116), (36.4, 125), (39.4, 135), (41, 145), (42.6, 153), (39.6, 164), (34.4, 176), (31, 190), (29.6, 206), (29.6, 206), (69, 206), (69, 206), (68, 180),
           (67.6, 160), (67, 141), (67, 141), (60, 128), (54, 114), (50, 103)]
PANEL_R = [(80, 91), (88, 93.4), (96, 95.6), (101, 102), (95, 114), (90.6, 124), (88.4, 134), (86.6, 145), (86, 154), (89.6, 165), (95.4, 176), (100.6, 190), (103, 206), (103, 206), (60, 206), (60, 206), (63, 180),
           (64, 160), (66, 141), (66, 141), (73, 128), (77, 114), (79.6, 103)]


def coat(f, wear):
    day, m = wear == 'day', 'coat' if wear == 'day' else 'black'
    body = [spline(W.TORSO)]
    if day:
        f.form('blouse', spline([(46, 95), (46, 95), (50.4, 93), (50.4, 93), (52.6, 104), (57.6, 113.6), (64.6, 121), (71.6, 113), (75.6, 103), (77.6, 91.6), (77.6, 91.6), (82, 92), (82, 92), (86, 112), (76, 132),
                                 (67, 144), (55, 134), (45, 114)]), 'linen', k=0.5, cast=((0, 1, 0.8), (0, 2, 0.4)), cast_on='torso', body=body)
        f.fold('blouse', [(65, 122), (65.6, 132), (66, 142)], w=3, d=1.2, lip=0.6, ends=(0.05, 0.1))
        f.fold('blouse', [(53, 116), (57, 124), (62, 131)], w=4, d=1.0, lip=0.5, ends=(0.1, 0.5))
        f.fold('blouse', [(77, 113), (73, 121), (69, 128)], w=4, d=1.0, lip=0.4, side=-1, ends=(0.1, 0.5))
    else:
        f.form('blouse', spline([(52, 90), (64, 95), (75, 89), (80, 100), (68, 118), (60, 118), (48, 102)]), 'linen', k=0.5, lower=0.6, cast=((0, 1, 0.8),), cast_on='torso')
    c = dict(cast=((1, 1, 1.4), (1, 3, 0.7)), cast_on=['blouse', 'torso'])
    r = PANEL_R if day else [(80, 90)] + PANEL_R[1:18] + [(66, 118), (66, 118), (74, 108), (78, 99)]
    l = PANEL_L if day else [(48, 92)] + PANEL_L[1:18] + [(67, 118), (67, 118), (59, 109), (52, 100)]
    f.form('top.r', spline(r), m, k=0.5, group='top', body=body, lower=0.15, **c)
    f.form('top.l', spline(l), m, k=0.5, group='topl', body=body, cast=((1, 0, 1.2), (1, 1, 1.0), (2, 2, 0.5)), cast_on=['blouse', 'torso', 'top'])
    T = ['top', 'topl']
    f.glow(T, (45, 120), 15, 14, 0.8, rot=-20)
    f.plane(T, [(84, 100), (102, 104), (94, 124), (88, 146), (90, 166), (98, 206), (80, 206), (82, 170), (79, 148), (84, 122)], -0.35, 3)
    # the coat is cut to the waist: a seam on either side, folds that pull to the button, the skirt opening below
    f.fold('topl', [(47, 119), (50, 134), (52, 151), (49, 168), (46, 186)], w=4, d=1.0, lip=0.6, ends=(0.2, 0.2))
    f.fold('top', [(83, 119), (80, 134), (78, 150), (81, 168), (84, 186)], w=4, d=1.0, lip=0.5, side=-1, ends=(0.2, 0.2))
    for q, d in (([(66, 153), (57, 152), (46, 155.6)], 1.6), ([(66, 156), (58, 158.6), (48, 165)], 1.4)):
        f.fold('topl', q, w=5, d=d, lip=0.8, ends=(0.05, 0.6))
    for q, w, d in (([(69, 152), (77, 151), (86, 154)], 5, 1.6), ([(69, 155), (77, 165), (86, 178), (93, 196)], 7, 1.2), ([(69, 157), (73, 174), (76, 204)], 5, 1.2)):
        f.fold('top', q, w=w, d=d, lip=1.3, side=-1, ends=(0.04, 0.4))
    f.wedge(T, [(87, 152), (90, 166), (96.6, 179), (101.4, 198)], (0, 1.5, 1.8, 1.4), -1.3)       # a cool rim down her far side
    f.wedge(T, [(98.6, 104), (94, 115), (90, 128)], (0.6, 1.2, 0), -0.8)
    # collar and lapels
    if day:
        lap = [(50, 93), (45, 99), (42.4, 107.6), (42.4, 107.6), (47.4, 110.4), (47.4, 110.4), (44.6, 116), (44.6, 116), (53, 129), (66.8, 142.4), (66.8, 142.4), (60, 128), (54.4, 114), (51, 103)]
        rlap = [(79.6, 91), (84.4, 96.6), (87, 105), (87, 105), (82.6, 108.4), (82.6, 108.4), (85.6, 113.6), (85.6, 113.6), (78, 128), (67.4, 142), (67.4, 142), (73, 128), (77, 114), (79.6, 102)]
    else:
        lap = [(50, 91), (44, 98), (42.4, 106), (42.4, 106), (48, 107.6), (48, 107.6), (47, 112), (47, 112), (56, 117), (66.8, 119.6), (66.8, 119.6), (59, 110), (52, 100)]
        rlap = [(78, 89), (85, 95.6), (87.4, 103), (87.4, 103), (82, 105.4), (82, 105.4), (83.6, 110), (83.6, 110), (76, 116), (67.4, 119.6), (67.4, 119.6), (74, 109), (78, 99)]
    for n, q, w in (('lapR', rlap, 0.35), ('lapL', lap, -0.25)):
        f.form(n, spline(q), m, k=0.5, lower=w, cast=((1, 1, 1.3), (1, 2, 0.7)), cast_on=T + ['blouse', 'torso', 'lapR'])
    if day:                                                                 # the blouse's collar lies open over the lapels
        for n, q, w in (('wingR', [(78, 89), (82.6, 93), (86, 99.6), (86, 99.6), (81, 107), (81, 107), (77, 100.6), (76.4, 94)], 0.5), ('wingL', [(52, 90), (47.6, 94), (44.6, 100.6), (44.6, 100.6), (50.4, 108.4), (50.4, 108.4), (54, 102), (54, 95)], 0.0)):
            f.form(n, spline(q), 'linen', k=0.6, lower=w, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=T + ['lapL', 'lapR', 'torso'])
    for i, y in enumerate((163, 176, 189) if day else (127, 142, 157, 172, 187)):
        f.form('b%d' % i, oval((62.6, y), 2.1, 2.1), 'gold', k=0.9, cast=((0, 1, 1.4), (1, 1, 1.0)), cast_on=T)
    if day:
        kerchief(f)


def kerchief(f):
    """red cotton, tied loose, the knot slid to the side"""
    T = ['torso', 'blouse', 'lapL', 'lapR', 'top', 'topl', 'wingL', 'wingR']
    f.form('scarf', tube([(52, 91), (57, 95.6), (65, 98), (73, 97.6), (79, 93)], (2.2, 2.7, 3.0, 2.8, 2.2), cap=False), 'red', k=0.8, cast=((0, 1, 1.4), (0, 3, 0.7)), cast_on=T)
    f.fold('scarf', [(54, 93), (62, 97.6), (72, 98)], w=2, d=1.1, lip=0.6, ends=(0.1, 0.3))
    f.form('sc2', spline([(57, 97.4), (53.4, 100.6), (51, 105.4), (53.6, 106), (55.4, 108.4), (58.4, 103.6), (60, 99)]), 'red', k=0.7, lower=0.5, cast=((0, 1, 1.0), (1, 2, 0.6)), cast_on=T)
    f.form('sc1', spline([(58.6, 98.4), (58.4, 103), (59.4, 109.4), (61.4, 107.8), (64.2, 108.6), (63.6, 103), (62.6, 98.8)]), 'red', k=0.7, cast=((0, 1, 1.0), (1, 2, 0.6)), cast_on=T + ['sc2'])
    f.form('knot', oval((60, 97.2), 3.2, 2.8), 'red', k=0.9, lower=-0.3, cast=((0, 1, 1.4),), cast_on=['sc1', 'sc2', 'scarf'])


def strap(f, T):
    q = [(84, 86), (88, 95), (87, 107), (81.4, 121), (71, 137), (57.6, 155), (45, 172)]
    f.form('strap', tube(q, (2.8,) * 7, cap=False), 'strap', k=0.7, clip=T, cast=((1, 1, 1.2), (1, 2, 0.6)), cast_on=T)
    f.wedge('strap', [(x - 0.8, y) for x, y in q[1:]], (0.8,) * 6, -1.2)


def bag(f):
    T = ['top', 'topl', 'lapR', 'lapL', 'blouse']
    strap(f, T)
    at = f.at
    f.at = (at[0], at[1])
    f.form('bag', spline([(28, 176), (32, 172.6), (54, 171.4), (58, 175), (60, 206), (60, 206), (25.6, 206), (25.6, 206)]), 'tan', k=0.5, cast=((1, 0, 1.4), (2, 1, 0.7)), cast_on=T)
    f.form('flap', spline([(27.6, 175), (31, 171.6), (54.6, 170.4), (58.6, 174), (59.4, 184), (53, 191), (43.6, 193.4), (33, 192), (26.6, 186)]), 'tan', k=0.5, lower=-0.2, cast=((0, 1, 1.3), (0, 3, 0.7)), cast_on='bag')
    f.fold('flap', [(29.6, 184), (35, 189), (43.6, 190.4), (52, 188), (56.6, 182)], w=1.8, d=0.8, lip=0.4, ends=(0.05, 0.05))
    f.form('buckle', oval((43.6, 189.6), 2.6, 3.2), 'gold', k=0.8, cast=((1, 1, 1.0),), cast_on=['flap', 'bag'])
    f.at = at


def cuff(f, side, at, pose, m, on):
    """the coat sleeve's turned edge, a white shirt cuff under it"""
    A.cuff(f, pose, side, at, 'linen', a=3, b=-1.6, r=(4.4, 4.3), lower=0.4, on=on, name='shirt' + side)
    A.cuff(f, pose, side, at, m, a=8.6, b=1.4, r=(6.6, 6.2), on=['shirt' + side, 'sleeve' + side])


def arms(f, wear):
    T = ['top', 'topl', 'lapR', 'lapL', 'strap', 'bag', 'flap', 'blouse', 'sc1', 'sc2', 'torso']
    if wear == 'bare':
        A.arm(f, 'belt', 'R', SR, on=T, lower=0.3)
        A.pocket(f, 'R', SR, 'gray', on=T, lower=0.2)
        A.arm(f, 'low', 'L', SL, on=T)
        A.hand(f, 'low', 'L', SL, on=T)
        letter(f, T)
        A.shoulder(f, 'R', SR)
        A.shoulder(f, 'L', SL)
        return
    if wear != 'day':
        A.sleeve(f, 'hang', 'R', SR, 'black', d=1.8, on=T, lower=0.35)
        A.hand(f, 'hang', 'R', SR, on=T, lower=0.2, joined=False)
        cuff(f, 'R', SR, 'hang', 'black', ['handR'])
        A.sleeve(f, 'low', 'L', SL, 'black', d=1.8, on=T)
        f.melt([(24, 92), (44, 92), (44, 101), (34, 104), (24, 100)])
        f.melt([(84, 88), (106, 88), (106, 100), (96, 103), (84, 98)])
        A.hand(f, 'low', 'L', SL, on=T, joined=False)
        cuff(f, 'L', SL, 'low', 'black', ['handL'])
        letter(f, T, black=True)
        return
    # the far hand is in her coat pocket, the near one holds out a letter
    A.sleeve(f, 'belt', 'R', SR, 'coat', d=1.8, on=T, lower=0.3)
    f.melt([(84, 88), (106, 88), (106, 100), (96, 103), (84, 98)])
    A.pocket(f, 'R', SR, 'coat', on=T, lower=0.2)
    cuff(f, 'R', SR, 'belt', 'coat', ['handR'])
    A.sleeve(f, 'low', 'L', SL, 'coat', d=1.8, on=T + ['sleeveR'])
    f.melt([(24, 92), (44, 92), (44, 101), (34, 104), (24, 100)])
    A.hand(f, 'low', 'L', SL, on=T + ['sleeveR'], joined=False)
    cuff(f, 'L', SL, 'low', 'coat', ['handL'])
    letter(f, T)


def letter(f, T, black=False):
    Q = [(64.6, 133.4), (95, 129.4), (97.4, 147), (67, 150.6)]
    f.form('letter', spline([p for q in Q for p in (q, q)]), 'black' if black else 'linen', k=0.2, cast=((1, 1, 1.4), (2, 2, 0.8)), cast_on=T + ['handL', 'sleeveL', 'sleeveR', 'armR'])
    if black:                                                                # a mourning letter: the paper has a black edge
        m = np.array(Q).mean(0)
        f.form('letter.i', spline([tuple(m + (np.array(q) - m) * (0.87, 0.78)) for q in Q for _ in (0, 1)]), 'linen', k=0.2, group='letter', cast=())
    f.ink([(65.4, 134), (81.6, 142), (93.4, 131.6)], RAMPS['linen'][1], on='letter', straight=True)
    f.plane('letter', [(66, 135), (81.6, 143), (95, 131), (97, 147), (67, 150)], -0.5, 0.2)
    f.form('seal', oval((81.4, 141), 2.7, 2.6), 'black' if black else 'red', k=0.9, cast=((0, 1, 1.0),), cast_on='letter')
    A.thumb(f, 'L', SL, on=['letter', 'handL'], pose='low')


# ---- the hair: a side sweep under the cap, one side plaited over her shoulder, the other goes back behind her neck
PATH = [(43.4, 82), (40.6, 94), (39.4, 107), (40.4, 119), (42, 130)]


def hair_back(f):
    f.form('hBack', spline([(64, 16), (48, 20), (40, 34), (39, 56), (41, 78), (46, 94), (60, 96), (74, 92), (82, 80), (87, 66), (90, 50), (87, 34), (80, 20)]), 'hair', k=0.3, lower=2.2)
    # the far side goes back under her jaw and behind her neck
    f.mass('hFarB', [(84, 44), (91, 50), (91.4, 62), (87.6, 75), (80.6, 86), (71, 95), (66, 95), (72, 86), (79, 75), (83, 62)], lower=0.9)
    f.wedge('hFarB', [(72, 92), (80, 81), (85.6, 68)], (1.6, 1.6, 0), 1.2)


NEAR_ = [(66, 24), (50, 23), (42, 33), (38, 46), (37, 60), (37.4, 73), (35.8, 83), (35, 91), (40, 97), (46.6, 92), (47.6, 82), (45.6, 71), (45.2, 60), (48, 50.6), (54, 42.6), (62, 36.6), (69, 33)]
FAR_ = [(62, 24), (80, 23), (88, 32), (91.4, 45), (91.6, 57), (89.6, 68), (84, 79.6), (84, 79.6), (84.8, 69), (85.6, 59), (84.6, 49.6), (81, 41.6), (75, 36), (66, 33)]


def hair(f, wear):
    on = ['face', 'torso', 'top', 'topl', 'lapL', 'lapR', 'blouse', 'scarf']
    keep, lean = f.keep, f.lean
    f.mass('hFar', FAR_, lower=0.4, on=on)
    f.wedge('hFar', [(85, 78), (87.4, 67), (88.4, 55), (86, 43)], (0.8, 1.8, 1.3, 0), 1.5)
    f.wedge('hFar', [(83, 33), (88, 41), (89.6, 50)], (0, 1.7, 0), -1.1)
    f.keep, f.lean = None, 0
    # the plait: lobes that cross from either side, each over the one before; the first two run out of the mass above
    f.form('pBack', tube(PATH, (3.6, 4, 4, 3.6, 3)), 'hair', lower=1.2, cast=())
    P = np.array(PATH)
    n = 9
    for i in range(n):
        t = i / (n - 1) * (len(P) - 1)
        k = min(int(t), len(P) - 2)
        x, y = P[k] + (P[k + 1] - P[k]) * (t - k)
        s, w = 1 if i % 2 else -1, (3.6, 4.6, 5.8, 6.4, 6.6, 6.2, 5.8, 5.2, 4.4)[i]
        f.lock('p%d' % i, [(x + s * w * 0.95, y - 6.8), (x + s * w * 0.72, y - 1), (x - s * w * 0.1, y + 4.4), (x - s * w * 0.62, y + 6.6)], (2.2, w * 0.68, w * 0.6, 0.6), 'hair', light=(0.38, 0.22, 1.9), root=0.6, tip=0.2,
               lower=-0.45 if s < 0 else 0.1, group='hair' if i < 2 else None, cast=((0, 1, 1.2), (1, 2, 0.7)), cast_on=on + ['sleeveL', 'p%d' % (i - 1), 'p%d' % (i - 2)])
    f.mass('tuft', [(38.6, 131), (45.6, 131), (48.4, 140), (46.4, 151), (46.4, 151), (44.4, 146), (44.4, 146), (40.4, 157), (40.4, 157), (38, 148), (37.6, 139)], on=on + ['sleeveL'])
    f.wedge('tuft', [(44, 148), (42.8, 141), (43, 134)], (1.2, 1.2, 0), 1.4)
    f.form('tie', tube([(38.4, 131.6), (45.6, 131.6)], (2.3, 2.3)), 'red' if wear == 'day' else 'black', k=0.9, cast=((0, 1, 1.4),), cast_on=['tuft'])
    f.lean = lean
    f.mass('hNear', NEAR_, on=on)
    f.wedge('hNear', [(43.6, 95), (43, 84), (41.8, 71), (42.8, 57)], (1.2, 1.9, 1.4, 0), 1.5)
    f.wedge('hNear', [(62, 35), (52.6, 40), (46.4, 49)], (0.8, 1.3, 0), 1.2)
    f.wedge('hNear', [(48, 30), (42.4, 39), (40, 51)], (0, 2.2, 0), -1.4)
    f.wedge('hNear', [(39.4, 60), (40, 70), (39.4, 80)], (0, 1.4, 0), -1.0)
    f.keep = keep
    for i, (q, w) in enumerate((([(63, 31), (56.6, 36), (52, 43), (51.4, 49.6)], (1.6, 2.7, 2, 0)), ([(72, 31), (77.6, 35.6), (80.6, 41.6), (80.8, 47)], (1.4, 2.2, 1.6, 0)))):
        f.lock('hS%d' % i, q, w, 'hair', group='hair', light=(0.4, 0.2, 0.9), root=0.5, cast=((1, 1, 1.0),), cast_on=['face', 'hNear', 'hFar'])


def cap(f, wear):
    m = 'coat' if wear == 'day' else 'black'
    R = lambda q: rot(q, 0)                                                  # the cap sits as the head does: the lean is the box's
    f.plane('face', R([(42, 27), (88, 27), (87, 38), (78, 41.6), (64, 42.6), (50, 41.6), (42, 38)]), -1.4, 0.8)
    f.form('cap', spline(R([(40.6, 28), (37.4, 23), (37.4, 17), (43, 12), (54, 9), (66, 8.4), (79, 9.8), (89, 13.4), (92.4, 18), (91, 23.6), (87.6, 28), (64, 30)])), m, k=0.7)
    f.fold('cap', R([(39, 20.6), (50, 17), (65, 15.8), (80, 17.2), (91, 21.4)]), w=5, d=1.5, lip=0.9, ends=(0.05, 0.05))
    f.plane('cap', R([(78, 9), (94, 14), (92, 30), (84, 31), (85, 19)]), -1.0, 2)
    f.form('band', spline(R([(40, 22.6), (52, 25), (64, 25.8), (76, 25), (88.4, 22.8), (88, 29.6), (76, 32.2), (64, 33), (52, 32.2), (40.6, 29.4)])), 'navy', k=0.4, lower=0.4, cast=((0, 1, 0.8),), cast_on='cap')
    f.form('visor', spline(R([(41, 28.8), (52, 30.8), (64, 31.6), (76, 30.8), (87.6, 29), (87, 33.4), (79.6, 37.2), (64, 38.8), (49, 37.2), (41.6, 33.4)])), 'navy', k=0.7, cast=((0, 1, 1.5), (0, 2, 1.0)), cast_on=['face', 'hNear', 'hFar', 'hS0', 'hS1'])
    f.glow('visor', R([(54, 33.8)])[0], 8, 2, 1.6, rot=4)
    x, y = R([(64.4, 27.4)])[0]
    f.form('badge', oval((x, y), 3.8, 4.2), 'gold', k=0.9, cast=((1, 1, 1.4),), cast_on=['band', 'cap', 'visor'])
    f.glow('badge', (x + 0.6, y + 0.6), 1.6, 1.8, -1.4)


NEAR = {
    'neutral': ['....ttttt....', '...LLLLLLL...', '..LLLLLLLLL..', 'L.LwwdddwwLL.', '.LWddddddeWL.', '..WdHHdddeWw.', '..WdHHddeeWw.', '..WdeeddeeWw.', '..wdeffffeww.', '...wdfggfdw..', '....lmmml....'],
    'warm': ['....ttttt....', '..ttsssstt...', '...LLLLLLL...', '..LLLLLLLLL..', 'L.LwwdddwwLL.', '.LWdHHdddeWL.', '..WdHHddeeWw.', '..wdeffffeww.', '...lldfgdll..', '.....mmmm....', '.............'],
    'laughing': ['.............', '.............', '....tttttt...', '....LLLLLL...', '..LLLLLLLLL..', 'LLLL.....LLL.', '.LL........L.', '.............', '.............', '.............', '.............'],
    'worried': ['.......ttt...', '....ttssssst.', '......LLLLLL.', '...LLLLLLLLLL', '.LLLwddddwLL.', '.LWdHHdddeWl.', '..WdHHddeeWw.', '..WdeeddeeWw.', '..wdeffffeww.', '...wdfggfdw..', '...lllmmmll..'],
    'afraid': ['....tttttt...', '...LLLLLLLL..', 'L.LLLLLLLLLL.', '.LWWdddddWWL.', '..WWdHHdeWWw.', '..WWdHHdeWWw.', '..WWdeedeWWw.', '..WWdeffeWWw.', '...wWfgfWWw..', '....llmmml...', '.............'],
    'cold': ['.............', '..tttttttttt.', '.SSSSSSSSSSS.', '.LLLLLLLLLLL.', 'LLLwdddddwLLL', '.LWdHHdddeWl.', '..WdHHddeeWw.', '..wdeeddeeww.', '..wdeffffew..', '...wdfggfw...', '....llmml....'],
}
FACE = dict(
    iris=('#0f3b42', '#1f8086', '#5cc2b4', '#bdf0dc'), brow=('#94441f', '#b8623a'), eye=dict(S='#e0a088', s='#cc8a80', t='#e2ab95'), blush=('#f5bda3', '#f4b69c'), cheek=67, x=46, row=50,
    mouth=dict(o='#93363c', r='#cc5f60', p='#ec928a', h='#fdd0c2'),
    freckles=[(50, 65), (53, 68), (56, 65), (59, 67), (69, 67), (72, 65), (75, 68), (78, 65), (61, 64), (67, 64)], freckle='#cf8463',
    nose=[(63, 65, '5'), (63, 66, '6'), (64, 66, '6'), (64, 65, '5'), (65, 67, '2'), (62, 68, '2'), (63, 69, '1'), (64, 69, '3'), (65, 69, '1'), (66, 68, '3')],
    EYES={k: eyes(v) for k, v in NEAR.items()},
    BROWS={'neutral': (44, ['.....bbbbb..', '..bbbbbbbbb.', '.bbb....ccc.']), 'warm': (42, ['....bbbbbb..', '..bbbbbbbbb.', '.bbb.....cc.']), 'laughing': (42, ['....bbbbb...', '..bbbbbbbbb.', '.bbb.....cc.']),
           'worried': (42, ['..........bb', '.......bbbbb', '....bbbbbb..', '.bbbbbb.....', '.bbb........'], 2), 'afraid': (41, ['........bbbb', '.....bbbbbbb', '..bbbbbb....', '.bbbb.......', '.b..........'], 1), 'cold': (46, ['.bbbbbbbbb..', '..bbbbbbbbbb', '.......cccc.'])},
    MOUTH={'neutral': (57, 72, ['.....rr.rr.....', 'o..rrrrrrrrr..o', '.ooooooooooooo.', '....pphhppp....', '.....ppppp.....', '......sss......']),
           'warm': (56, 71, ['o...............o', 'oo....rr.rr....oo', '.oorrrrrrrrrrroo.', '..oZZZZZZZZZZZo..', '...oZZZZZZZZZo...', '....ppphhpppp....', '......ppppp......', '.......sss.......']),
           'laughing': (56, 70, ['o...............o', 'oorrrrrr.rrrrrroo', '.oZZZZZZZZZZZZZo.', '..oZZZZZZZZZZZo..', '..ooMMMMMMMMMoo..', '...ooMMqqqMMoo...', '....rooooooor....', '......pphpp......', '.......sss.......']),
           'worried': (59, 72, ['...rr.rr...', '..rrrrrrr..', '.ooooooooo.', 'o..pphpp..o', '....ppp....', '....sss....']),
           'afraid': (60, 72, ['..rrrrr..', '.rooooor.', '.oZZZZZo.', '.oMMMMMo.', '.oMMMMMo.', '..ooooo..', '..ppppp..', '...sss...']),
           'cold': (58, 72, ['....rrrrr....', '..rrrrrrrrr..', '.ooooooooooo.', '....pphpp....', '.....sss.....'])})

DOWN = 4                                                                        # she is small: head and body stand lower in the picture
ROUND = both([(64, 29), (52.6, 31.6), (45.4, 40.6), (42.8, 52), (42.8, 62), (45, 70), (50, 76.6), (57, 80.6), (64, 81.6)])


def small(x, y):
    """narrow shoulders, short in the body"""
    return 64 + (x - 64) * 0.925, y - 1.5 * np.clip((y - 90) / 40, 0, 1)


LEAN = 0                                                                     # the head is held straight, as the cap is
LINE_ = '\u201cOne for you. It has been round the county twice.\u201d'      # a plain line for the critics' talk box


def build(look='neutral', wear='day'):
    f = Lady(RAMPS, MID, INNER, GAIN)
    bare = wear == 'bare'
    f.at, f.lean = (0, DOWN), LEAN
    if not bare:
        hair_back(f)
    f.at, f.lean, f.build = (0, DOWN - 2), 0, small
    W.torso(f, neckline=not bare)
    if bare:
        W.dummy(f)
        if wear == 'bare':
            strap(f, ['torso'])
    else:
        coat(f, wear)
    if wear == 'day':
        bag(f)
    arms(f, wear)
    f.at, f.lean, f.build = (0, DOWN), LEAN, None
    W.head(f, on=['torso', 'blouse', 'scarf', 'lapL', 'lapR'], outline=ROUND, cheek=0.2)
    f.glow('face', (50.6, 67.4), 7, 6, 0.15)
    f.glow('face', (77, 67.6), 6, 5.6, 0.15)
    W.features(f, look, FACE)
    if bare:
        return f
    f.behind(['torso', 'top', 'topl', 'lapL', 'lapR', 'blouse', 'scarf', 'sleeveL', 'sleeveR', 'knot'], neck=((40, 60), (88, 60), (88, 84), (76, 88), (52, 88), (40, 86)))
    hair(f, wear)
    f.keep = None
    W.brow_over(f, look, FACE, ['hS0', 'hS1', 'hNear', 'hFar'])
    f.at = (0, DOWN + 2)
    cap(f, wear)
    return f


def bust(look='neutral', wear='day'):
    return build(look, wear).render()


def faces(wear='day'):
    return W.six(bust, wear)


def night(a):
    return W.night(a, [(RAMPS['black'][3], (8, 9, 15)), (RAMPS['black'][4], (8, 9, 15)), (RAMPS['black'][2], (8, 9, 14))], RAMPS['skin'])


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) > 1 and a[0] == 'one':
        Image.fromarray(bust(*a[2:4])).save(a[1])
    elif len(a) > 1 and a[0] == 'install':
        for wear, n in (('day', 'june'), ('mourning', 'june_mourning')):
            s = faces(wear)
            Image.fromarray(s).save(os.path.join(a[1], n + '.png'), optimize=True)
            Image.fromarray(night(s)).save(os.path.join(a[1], n + '_night.png'), optimize=True)
    elif len(a) > 1 and a[0] == 'judge':
        b = bust()
        judge(a[1], b, night(b), faces(), 'june', 'June', LINE_, head=(32, 6, 96, 92))
    else:
        print(__doc__)
