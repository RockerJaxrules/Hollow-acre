#!/usr/bin/env python3
"""JUNE's bust (id june, 26), the second round, on the brush box (bust_men.Fig), the women's head and body (bust_lady.py) and the arm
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
from bust_kit import judge, moon  # noqa: E402
from bust_lady import SL, SR, Lady, eyes, mirror, rot  # noqa: E402
from bust_men import MOODS, oval, spline, tube  # noqa: E402

RAMPS = {
    'skin': ['#7d3b33', '#b8685a', '#d68c76', '#eab093', '#f7caae', '#fde1ca', '#fff3e6'],
    'hair': ['#4a2018', '#702e1a', '#9c4622', '#c4622e', '#de8040', '#f0a35c', '#fcd092'],
    'coat': ['#141a38', '#212d58', '#304280', '#4359a0', '#5c76ba', '#86a0d6'],
    'black': ['#0b0a10', '#14131b', '#1f1e29', '#2b2a37', '#3b3a4a', '#515062'],
    'navy': ['#0c0e1c', '#171927', '#25283f', '#3a4060', '#5d6888', '#a2aecb'],
    'linen': ['#8a8a9e', '#b0b0c4', '#d2d2de', '#eceaea', '#fbf8f2', '#ffffff'],
    'red': ['#5e161e', '#90262c', '#bb3a34', '#d9574a', '#ee846c'],
    'tan': ['#584429', '#7f6540', '#a98f5e', '#cbb381', '#e6d6aa'],
    'strap': ['#341c10', '#54321c', '#74482a', '#98663c', '#b98a58'],
    'gold': ['#6e451c', '#b07c2a', '#e2b448', '#f8e08a'],
}
MID = {'skin': 4.1, 'hair': 3.2, 'coat': 2.6, 'black': 2.4, 'navy': 2.2, 'linen': 3.4, 'red': 2.4, 'tan': 2.7, 'strap': 2.2, 'gold': 2.0}
GAIN = {'skin': 3.4, 'hair': 4.4, 'coat': 4.0, 'black': 3.8, 'navy': 4.0, 'linen': 3.0, 'red': 3.4, 'tan': 3.4, 'strap': 3.0, 'gold': 3.0}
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
    f.form('top.r', spline(r), m, k=0.5, group='top', body=body, lower=0.35, **c)
    f.form('top.l', spline(l), m, k=0.5, group='topl', body=body, cast=((1, 0, 1.2), (1, 1, 1.0), (2, 2, 0.5)), cast_on=['blouse', 'torso', 'top'])
    T = ['top', 'topl']
    f.glow(T, (45, 120), 15, 14, 0.8, rot=-20)
    f.plane(T, [(84, 100), (102, 104), (94, 124), (88, 146), (90, 166), (98, 206), (80, 206), (82, 170), (79, 148), (84, 122)], -0.8, 3)
    # the coat is cut to the waist: a seam on either side, folds that pull to the button, the skirt opening below
    f.fold('topl', [(47, 119), (50, 134), (52, 151), (49, 168), (46, 186)], w=4, d=1.0, lip=0.6, ends=(0.2, 0.2))
    f.fold('top', [(83, 119), (80, 134), (78, 150), (81, 168), (84, 186)], w=4, d=1.0, lip=0.5, side=-1, ends=(0.2, 0.2))
    for q, d in (([(66, 153), (57, 152), (46, 155.6)], 1.6), ([(66, 156), (58, 158.6), (48, 165)], 1.4)):
        f.fold('topl', q, w=5, d=d, lip=0.8, ends=(0.05, 0.6))
    for q, d in (([(69, 152), (77, 151), (86, 154)], 1.6), ([(69, 156), (77, 159.6), (85, 166)], 1.4)):
        f.fold('top', q, w=5, d=d, lip=0.7, side=-1, ends=(0.05, 0.6))
    # collar and lapels
    if day:
        lap = [(50, 93), (45, 99), (42.4, 107.6), (42.4, 107.6), (47.4, 110.4), (47.4, 110.4), (44.6, 116), (44.6, 116), (53, 129), (66.8, 142.4), (66.8, 142.4), (60, 128), (54.4, 114), (51, 103)]
        rlap = [(79.6, 91), (84.4, 96.6), (87, 105), (87, 105), (82.6, 108.4), (82.6, 108.4), (85.6, 113.6), (85.6, 113.6), (78, 128), (67.4, 142), (67.4, 142), (73, 128), (77, 114), (79.6, 102)]
    else:
        lap = [(50, 91), (44, 98), (42.4, 106), (42.4, 106), (48, 107.6), (48, 107.6), (47, 112), (47, 112), (56, 117), (66.8, 119.6), (66.8, 119.6), (59, 110), (52, 100)]
        rlap = [(78, 89), (85, 95.6), (87.4, 103), (87.4, 103), (82, 105.4), (82, 105.4), (83.6, 110), (83.6, 110), (76, 116), (67.4, 119.6), (67.4, 119.6), (74, 109), (78, 99)]
    for n, q, w in (('lapR', rlap, 0.35), ('lapL', lap, -0.25)):
        f.form(n, spline(q), m, k=0.5, lower=w, cast=((1, 1, 1.3), (1, 2, 0.7)), cast_on=T + ['blouse', 'torso', 'lapR'])
    for i, y in enumerate((147, 160.6, 174.4, 188) if day else (127, 142, 157, 172, 187)):
        f.form('b%d' % i, oval((62.6, y), 2.1, 2.1), 'gold', k=0.9, cast=((0, 1, 1.4), (1, 1, 1.0)), cast_on=T)
    if day:
        kerchief(f)


def kerchief(f):
    """red cotton, tied loose at the side of her neck"""
    f.form('scarf', tube([(52, 92.6), (56, 97.6), (63, 100.6), (70, 99), (76, 92)], (2.6, 3.2, 3.5, 3.3, 2.4), cap=False), 'red', k=0.8, cast=((0, 1, 1.4), (0, 3, 0.7)), cast_on=['torso', 'blouse', 'lapL', 'lapR'])
    f.fold('scarf', [(53, 95), (60, 100), (68, 100.4)], w=2, d=1.1, lip=0.6, ends=(0.1, 0.3))
    f.form('sc2', spline([(73, 98), (78.4, 103), (83, 108), (79.6, 110.6), (78, 113), (74, 107), (71, 100)]), 'red', k=0.7, lower=0.5, cast=((0, 1, 1.0), (1, 2, 0.6)), cast_on=['torso', 'blouse', 'lapR', 'top'])
    f.form('sc1', spline([(70.6, 99), (73, 106), (72.6, 115), (69, 114.4), (66.4, 116), (67.4, 107), (68, 100)]), 'red', k=0.7, cast=((0, 1, 1.0), (1, 2, 0.6)), cast_on=['torso', 'blouse', 'sc2'])
    f.form('knot', oval((71.6, 97.6), 3.2, 2.7), 'red', k=0.9, lower=-0.3, cast=((0, 1, 1.4),), cast_on=['sc1', 'sc2', 'scarf'])


def bag(f):
    T = ['top', 'topl', 'lapR', 'lapL', 'blouse']
    f.form('strap', tube([(89, 96), (80, 112), (69, 131), (56, 152), (45, 172)], (2.7, 2.7, 2.8, 2.8, 2.8), cap=False), 'strap', k=0.7, clip=T, cast=((1, 1, 1.2), (1, 2, 0.6)), cast_on=T)
    f.form('mail', spline([p for q in ((37, 169), (49.6, 164), (55, 176), (42, 180)) for p in (q, q)]), 'linen', k=0.2, cast=((1, 0, 1.0),), cast_on=T)
    f.form('bag', spline([(28, 176), (32, 172.6), (54, 171.4), (58, 175), (60, 206), (60, 206), (25.6, 206), (25.6, 206)]), 'tan', k=0.5, cast=((1, 0, 1.4), (2, 1, 0.7)), cast_on=T)
    f.form('flap', spline([(27.6, 175), (31, 171.6), (54.6, 170.4), (58.6, 174), (59.4, 184), (53, 191), (43.6, 193.4), (33, 192), (26.6, 186)]), 'tan', k=0.5, lower=-0.2, cast=((0, 1, 1.3), (0, 3, 0.7)), cast_on='bag')
    f.fold('flap', [(29.6, 184), (35, 189), (43.6, 190.4), (52, 188), (56.6, 182)], w=1.8, d=0.8, lip=0.4, ends=(0.05, 0.05))
    f.form('buckle', oval((43.6, 189.6), 2.6, 3.2), 'gold', k=0.8, cast=((1, 1, 1.0),), cast_on=['flap', 'bag'])


def cuff(f, side, at, pose, m, on):
    """the coat sleeve's turned edge, a white shirt cuff under it"""
    x, y = A.turn([A.WRIST[pose]], side, at)[0]
    e = A.turn([[q for q in A.ARMS[pose] if len(q) > 2][0][:2]], side, at)[0]
    n = np.hypot(x - e[0], y - e[1])
    u, v = (x - e[0]) / n, (y - e[1]) / n
    f.form('shirt' + side, tube([(x - 3 * u, y - 3 * v), (x + 1.6 * u, y + 1.6 * v)], (4.4, 4.3), cap=False), 'linen', k=0.7, lower=0.4, cast=((0, 1, 0.8),), cast_on=on)
    f.form('cuff' + side, tube([(x - 8.6 * u, y - 8.6 * v), (x - 1.4 * u, y - 1.4 * v)], (6.6, 6.2), cap=False), m, k=0.7, lower=0.1, cast=((round(u), round(v), 1.0),), cast_on=['shirt' + side, 'sleeve' + side])


def arms(f, wear):
    T = ['top', 'topl', 'lapR', 'lapL', 'strap', 'bag', 'flap', 'blouse']
    if wear != 'day':
        for s, at in (('R', SR), ('L', SL)):
            A.sleeve(f, 'clasp', s, at, 'black', d=1.8, on=T, lower=0.35 if s == 'R' else 0.0)
        A.clasp(f, 64.4, 171.6, on=T)
        for s, at in (('R', SR), ('L', SL)):
            cuff(f, s, at, 'clasp', 'black', ['cL', 'cR'])
        return
    A.sleeve(f, 'belt', 'R', SR, 'coat', d=1.8, on=['top'], lower=0.35)
    # her hand is in the coat's pocket: below its slanted edge the cloth stays on top of the fingers, the thumb is out
    f.keep = f.cover([[(70, 188), (92, 183), (110, 178.8), (110, 214), (70, 214)]]) >= 0.5
    A.hand(f, 'belt', 'R', SR, on=T, lower=0.3, joined=False)
    f.keep = None
    cuff(f, 'R', SR, 'belt', 'coat', ['handR'])
    f.plane('top', [(80, 188), (102, 183), (106, 210), (81, 210)], 0.7, 0.4)
    f.fold('top', [(81, 190), (92, 187.4), (102, 185)], w=4, d=1.9, lip=1.4, ends=(0.02, 0.02))
    f.ink([(81, 187.2), (92, 184.8), (101, 182.8)], RAMPS['coat'][0], on=['handR', 'top'])
    f.fold('top', [(95, 188), (94, 196), (96, 206)], w=5, d=1.2, lip=0.6, ends=(0.05, 0.3))
    f.form('thumbR', tube([(91.6, 177), (87.6, 180), (85.6, 187)], (2.6, 2.5, 1.9)), 'skin', k=0.9, inner=A.CUT, lower=0.2, cast=((0, 1, 1.0), (1, 1, 0.8)), cast_on=T)
    f.melt([(88, 172), (96, 172), (96, 181), (90, 179)])
    f.melt([(84, 88), (106, 88), (106, 100), (96, 103), (84, 98)])
    A.sleeve(f, 'hold', 'L', SL, 'coat', d=1.8, on=T)
    f.melt([(24, 92), (44, 92), (44, 101), (34, 104), (24, 100)])
    A.hand(f, 'hold', 'L', SL, on=T, joined=False)
    cuff(f, 'L', SL, 'hold', 'coat', ['handL'])
    f.form('letter', spline([p for q in ((64.6, 122.4), (95, 118.4), (97.4, 136), (67, 139.6)) for p in (q, q)]), 'linen', k=0.2, cast=((1, 1, 1.4), (2, 2, 0.8)), cast_on=T + ['handL', 'sleeveL'])
    f.ink([(65.4, 123), (81.6, 131), (93.4, 120.6)], RAMPS['linen'][1], on='letter', straight=True)
    f.plane('letter', [(66, 124), (81.6, 132), (95, 120), (97, 136), (67, 139)], -0.5, 0.2)
    f.form('seal', oval((81.4, 130), 2.7, 2.6), 'red', k=0.9, cast=((0, 1, 1.0),), cast_on='letter')
    A.thumb(f, 'L', SL, on=['letter', 'handL'])


# ---- the hair: a side sweep under the cap, one side plaited over her shoulder, the other goes back behind her neck
PATH = [(43.4, 82), (40.6, 94), (39.4, 107), (40.4, 119), (42, 130)]


def hair_back(f):
    f.form('hBack', spline([(64, 16), (48, 20), (40, 34), (39, 56), (41, 78), (46, 94), (60, 96), (74, 92), (82, 80), (87, 66), (90, 50), (87, 34), (80, 20)]), 'hair', k=0.3, lower=2.0)
    f.lock('hBR', [(87, 38), (90, 53), (87.6, 68), (81, 81), (70, 93)], (4.6, 5.4, 5.8, 5.6, 4), 'hair', light=(0.4, 0.14, 0.8), lower=0.9, root=0.4, cast=())


def hair(f, wear):
    on = ['face', 'torso', 'top', 'topl', 'lapL', 'lapR', 'blouse', 'scarf']
    low = dict(cast=((1, 1, 1.0), (2, 2, 0.6)), cast_on=on)
    f.lock('hR1', [(80, 22), (87.6, 34), (90, 48), (88.6, 62), (84.6, 75)], (4, 5, 5, 3.6, 0), 'hair', light=(0.3, 0.12, 0.9), lower=0.5, root=0.6, **low)
    f.lock('hR2', [(70, 26), (79, 33), (84.6, 44), (86, 57), (84.8, 68), (82, 77)], (2.4, 4, 4, 3.2, 2.4, 0), 'hair', light=(0.34, 0.12, 1.1), lower=0.4, root=0.8, **low)
    keep, f.keep = f.keep, None
    # the plait: lobes that cross from either side, each over the one before
    f.form('pBack', tube(PATH, (3.6, 4, 4, 3.6, 3)), 'hair', lower=1.2, cast=())
    P = np.array(PATH)
    n = 10
    for i in range(n):
        t = i / (n - 1) * (len(P) - 1)
        k = min(int(t), len(P) - 2)
        x, y = P[k] + (P[k + 1] - P[k]) * (t - k)
        s, w = 1 if i % 2 else -1, (2.6, 3.6, 4.8, 5.8, 6.2, 6.1, 5.7, 5.2, 4.7, 4.0)[i]
        f.lock('p%d' % i, [(x + s * w * 0.95, y - 6.4), (x + s * w * 0.72, y - 1), (x - s * w * 0.1, y + 4), (x - s * w * 0.62, y + 6)], (2.2, w * 0.66, w * 0.6, 0.6), 'hair', light=(0.38, 0.2, 1.3), root=0.7, tip=0.3,
               lower=0.0 if s < 0 else 0.35, cast=((0, 1, 1.2), (1, 2, 0.7)), cast_on=on + ['sleeveL', 'p%d' % (i - 1), 'p%d' % (i - 2)])
    f.lock('tuft', [(42, 133), (43.6, 140), (43, 148), (40, 155)], (3, 4.6, 4, 0), 'hair', light=(0.35, 0.2, 1.2), root=0.8, cast=((1, 1, 1.2), (1, 2, 0.6)), cast_on=on + ['sleeveL'])
    f.lock('tuft2', [(43, 133), (45.6, 140), (46.6, 147), (45.4, 152)], (2, 2.6, 2.2, 0), 'hair', light=(0.4, 0.2, 0.8), root=0.8, lower=0.4, cast=((1, 1, 1.0),), cast_on=on + ['sleeveL'])
    f.form('tie', tube([(38.4, 132.4), (45.6, 132.4)], (2.3, 2.3)), 'red' if wear == 'day' else 'black', k=0.9, cast=((0, 1, 1.4),), cast_on=['tuft', 'tuft2'])
    f.lock('hL1', [(52, 22), (43.4, 34), (39.6, 50), (38.8, 66), (40.4, 80), (43.6, 93)], (4, 5.4, 5.8, 5.6, 5, 0), 'hair', light=(0.26, 0.12, 1.6), root=0.6, tip=0.5, cast=((1, 1, 1.0), (1, 2, 0.6)), cast_on=on + ['p0', 'p1', 'p2', 'p3'])
    f.keep = keep
    f.lock('hL2', [(66, 26), (55, 33), (47.6, 43), (43.8, 56), (43.6, 69), (46.6, 80)], (2.4, 4.4, 4.6, 3.8, 3.4, 0), 'hair', light=(0.32, 0.12, 1.5), root=0.8, **low)
    # loose strands: from under the cap across the brow, and one beside the far cheek
    for q, w in (([(62, 31), (55, 35.6), (49.6, 42), (47.4, 50)], (1.6, 2.6, 2, 0)), ([(72, 31), (77.6, 35), (81, 41), (81.8, 48)], (1.4, 2.3, 1.8, 0))):
        f.lock('hS%d' % int(q[0][0]), q, w, 'hair', light=(0.4, 0.2, 1.0), root=0.5, cast=((1, 1, 1.0),), cast_on=on + ['hR2', 'hL2'])


def cap(f, wear):
    m = 'coat' if wear == 'day' else 'black'
    R = lambda q: rot(q, -3)
    f.plane('face', R([(42, 27), (88, 27), (87, 38), (78, 41.6), (64, 42.6), (50, 41.6), (42, 38)]), -1.4, 0.8)
    f.form('cap', spline(R([(40.6, 28), (37.4, 23), (37.4, 17), (43, 12), (54, 9), (66, 8.4), (79, 9.8), (89, 13.4), (92.4, 18), (91, 23.6), (87.6, 28), (64, 30)])), m, k=0.7)
    f.fold('cap', R([(39, 20.6), (50, 17), (65, 15.8), (80, 17.2), (91, 21.4)]), w=5, d=1.5, lip=0.9, ends=(0.05, 0.05))
    f.plane('cap', R([(78, 9), (94, 14), (92, 30), (84, 31), (85, 19)]), -1.0, 2)
    f.form('band', spline(R([(40, 22.6), (52, 25), (64, 25.8), (76, 25), (88.4, 22.8), (88, 29.6), (76, 32.2), (64, 33), (52, 32.2), (40.6, 29.4)])), 'navy', k=0.4, lower=0.4, cast=((0, 1, 0.8),), cast_on='cap')
    f.form('visor', spline(R([(41, 28.8), (52, 30.8), (64, 31.6), (76, 30.8), (87.6, 29), (87, 33.4), (79.6, 37.2), (64, 38.8), (49, 37.2), (41.6, 33.4)])), 'navy', k=0.7, cast=((0, 1, 1.5), (0, 2, 1.0)), cast_on=['face', 'hL1', 'hL2', 'hR1', 'hR2', 'hS62', 'hS72'])
    f.glow('visor', R([(54, 33.8)])[0], 8, 2, 1.6, rot=4)
    x, y = R([(64.4, 27.4)])[0]
    f.form('badge', oval((x, y), 3.8, 4.2), 'gold', k=0.9, cast=((1, 1, 1.4),), cast_on=['band', 'cap', 'visor'])
    f.glow('badge', (x + 0.6, y + 0.6), 1.6, 1.8, -1.4)


NEAR = {
    'neutral': ['....tttttt...', '..ttsssssst..', '...LLLLLLLL..', 'L.LLLLLLLLLL.', 'LLLwdddddwLL.', '.LWdHHdddeWl.', '..WdHHddeeWw.', '..WdeeddeeWw.', '..wdeffffeww.', '...wdfggfdw..', '....llmml....'],
    'warm': ['....tttttt...', '..ttsssssst..', '...LLLLLLLL..', 'L.LLLLLLLLLL.', 'LLLwdddddwLL.', '.LWdHHdddeWl.', '..WdHHddeeWw.', '..wdeffffeww.', '...lldfgdll..', '.....mmmm....', '....ssssss...'],
    'laughing': ['.............', '.............', '....tttttt...', '....LLLLLL...', '..LLLLLLLLL..', 'LLLL.....LLL.', '.LL........L.', '.............', '.............', '.............', '.............'],
    'worried': ['.......ttt...', '....ttssssst.', '......LLLLLL.', '...LLLLLLLLLL', '.LLLwddddwLL.', '.LWdHHdddeWl.', '..WdHHddeeWw.', '..WdeeddeeWw.', '..wdeffffeww.', '...wdfggfdw..', '...lllmmmll..'],
    'afraid': ['....ssssss...', '...LLLLLLLL..', '.LLLWWWWWLLL.', '.LWWdddddWWl.', '..WWdHHddWWw.', '..WWdHHdeWWw.', '..WWdeddeWWw.', '..wWWeffeWWw.', '...wWWWWWWw..', '....llmmll...', '.............'],
    'cold': ['.............', '..tttttttttt.', '.SSSSSSSSSSS.', '.LLLLLLLLLLL.', 'LLLwdddddwLLL', '.LWdHHdddeWl.', '..WdHHddeeWw.', '..wdeeddeeww.', '..wdeffffew..', '...wdfggfw...', '....llmml....'],
}
FACE = dict(
    iris=('#0f3b42', '#1f8086', '#5cc2b4', '#bdf0dc'), brow=('#94441f', '#b8623a'), eye=dict(S='#e0a088', s='#cc8a80', t='#e2ab95'), blush=('#f3b49c', '#efa38e'), cheek=67,
    mouth=dict(o='#93363c', r='#cc5f60', p='#ec928a', h='#fdd0c2'),
    freckles=[(50, 65), (53, 68), (56, 65), (59, 67), (69, 67), (72, 65), (75, 68), (78, 65), (61, 64), (67, 64)], freckle='#cf8463',
    nose=[(63, 64, '5'), (63, 65, '6'), (64, 65, '5'), (65, 65, '2'), (65, 66, '2'), (62, 67, '2'), (63, 68, '1'), (64, 68, '2'), (65, 68, '1'), (66, 67, '2')],
    EYES={k: eyes(v) for k, v in NEAR.items()},
    BROWS={'neutral': (43, ['.....bbbbb..', '..bbbbbbbbb.', '.bbb....ccc.']), 'warm': (42, ['....bbbbbb..', '..bbbbbbbbb.', '.bbb.....cc.']), 'laughing': (42, ['....bbbbb...', '..bbbbbbbbb.', '.bbb.....cc.']),
           'worried': (42, ['........bbb.', '.....bbbbbbb', '..bbbbbb....', '.bbb........']), 'afraid': (41, ['.......bbbb.', '....bbbbbbbb', '..bbbbb.....', '.bb.........']), 'cold': (44, ['.bbb........', '..bbbbbbb...', '....bbbbbbbb', '........bbbb'])},
    MOUTH={'neutral': (57, 71, ['..............o', 'o....rr.rr...oo', 'oo.rrrrrrrrroo.', '..ooooooooooo..', '....pphhppp....', '.....pppp......', '......sss......']),
           'warm': (56, 70, ['o...............o', 'oo...rrr.rrr...oo', '.ooorrrrrrrrrooo.', '..orZZZZZZZZZro..', '...rrZZZZZZZrr...', '....pppphhppp....', '......pppp.......', '.......sss.......']),
           'laughing': (56, 70, ['o...............o', 'oorrrrrr.rrrrrroo', '.oZZZZZZZZZZZZZo.', '..oZZZZZZZZZZZo..', '..ooMMMMMMMMMoo..', '...ooMMqqqMMoo...', '....rooooooor....', '......pphpp......', '.......sss.......']),
           'worried': (59, 72, ['...rrrrr...', '.rrooooorr.', '.oo.....oo.', '...pphpp...', '....ppp....', '....sss....']),
           'afraid': (59, 71, ['...rr.rr...', '..rrrrrrr..', '..ooooooo..', '..oMMMMMo..', '..oMMMMMo..', '...oMMMo...', '...ppppp...', '....sss....']),
           'cold': (58, 72, ['....rrrrr....', '..rrrrrrrrr..', '.ooooooooooo.', '....pphpp....', '.....sss.....'])})

LINE_ = '\u201cOne for you. It has been round the county twice.\u201d'      # a plain line for the critics' talk box


def build(look='neutral', wear='day'):
    f = Lady(RAMPS, MID, INNER, GAIN)
    f.at = (0, 0)
    hair_back(f)
    f.at = (0, -2)
    W.torso(f)
    coat(f, wear)
    if wear == 'day':
        bag(f)
    arms(f, wear)
    f.at = (0, 0)
    W.head(f, on=['torso', 'blouse', 'scarf', 'lapL', 'lapR'])
    W.features(f, look, FACE)
    f.behind(['torso', 'top', 'topl', 'lapL', 'lapR', 'blouse', 'scarf', 'sleeveL', 'sleeveR', 'knot'], neck=((40, 60), (88, 60), (88, 84), (76, 88), (52, 88), (40, 86)))
    hair(f, wear)
    f.keep = None
    cap(f, wear)
    return f


def bust(look='neutral', wear='day'):
    return build(look, wear).render()


def faces(wear='day'):
    return np.concatenate([bust(m, wear) for m in MOODS], axis=1)


def night(a):
    return moon(a, .75, [(RAMPS['black'][3], (8, 9, 15)), (RAMPS['black'][4], (8, 9, 15)), (RAMPS['black'][2], (8, 9, 14))])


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
