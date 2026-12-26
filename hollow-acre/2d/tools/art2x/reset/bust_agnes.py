#!/usr/bin/env python3
"""AGNES's bust (id agnes, old), out of typed shapes (bust_typed.py), after her walking figure: white hair parted in the middle and
swept up into a bun with a teal band, blue eyes over half-moon glasses, a teal shawl with a gold brooch over a white collar and a
purple dress, her hands folded. She looks to the picture's right, her head level.

  python3 bust_agnes.py bare <out.png>     head and body before hair, glasses and clothes, with the measures
  python3 bust_agnes.py install <folder>   her four sheets
  python3 bust_agnes.py judge <folder>     the critics' folder
  python3 bust_agnes.py one <out.png>      the neutral face
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_kit import judge, moon  # noqa: E402
from bust_locks import Hair  # noqa: E402
from bust_typed import CH, CW, Face, Typed  # noqa: E402

F = Face(60.0, 67.0, R=19.0, turn=12.0)
IX, IY = 60, 67
RAMPS = {
    'skin': ['#7a4434', '#a95e4c', '#d58c74', '#e6aa8a', '#f3c4a2', '#fde0bd', '#fff2de'],
    'plum': ['#231536', '#3a2450', '#523468', '#6f4d88', '#8d68a6'],
    'teal': ['#1f3a46', '#38646c', '#5f9694', '#82b2a8', '#a2cbbb', '#c4e0cf'],
    'linen': ['#8d8798', '#b7b0c4', '#dcd8dc', '#f4ede0', '#fffdf6'],
    'gold': ['#6e451c', '#b07c2a', '#e2b448', '#f8e08a'],
    'dummy': ['#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a'],
}
SILVER = ['#3d3846', '#76728a', '#a5a3b5', '#cfccd2', '#eeeae4', '#fffdf6', '#ffffff']      # her walking figure's own
# in mourning (her walking figure's black sheet): the same dress in black, a slate gray shawl, her collar and brooch as they are
BLACK = dict(RAMPS, plum=['#0b0a0f', '#15141b', '#211f29', '#2f2d39', '#434150'], teal=['#1c1b22', '#33323c', '#4a4853', '#626069', '#7b7983', '#94929b'])
LET = {'D': '#4e1c24', 'K': '#1f3a46', 'z': '#c9dcdc', 'l': '#3a2420', 'b': '#7a4434', 'w': '#dfe3e2', 'W': '#ffffff', 'k': '#1c2740', 'i': '#2f5686', 'j': '#5c8cc0', 'J': '#9cc4e4',
       'p': '#dc9a88', 'g': '#a5a3b5', 'G': '#76728a', 'm': '#8a4440', 'u': '#c67a70', 'v': '#e2a294',
       '0': '#7a4434', '1': '#a95e4c', '2': '#d58c74', '3': '#e6aa8a', '4': '#f3c4a2', '5': '#fde0bd', '6': '#fff2de'}
# the head in its own px (0, 0: its axis on the eye line). The outline is even about the line from the axis to the chin
HEAD = [(4.0, 23.4), (8.0, 22.6), (12.4, 19.6), (16.2, 15.0), (17.6, 10.0), (18.4, 5.0), (17.7, 0.0), (18.4, -6.0), (18.0, -14.0), (15.0, -24.0),
        (8.0, -32.0), (-1.0, -35.0), (-10.0, -32.0), (-16.6, -24.0), (-19.0, -13.0), (-18.9, -3.0), (-17.6, 5.0), (-15.6, 11.0), (-12.4, 16.0),
        (-6.0, 21.0), (0.0, 23.0)]
HEAD_PLANES = [
    (3, [(14, -24), (18, -14), (18.6, -6), (18, 0), (19, 5), (18, 10), (13, 19), (6, 24), (9.6, 18), (13.6, 12), (15.8, 5), (15.4, -3), (14.6, -13)]),
    (3, [(-20, -10), (-17, -8), (-15.6, 2), (-13, 10), (-8, 17), (-2, 22), (3, 24), (-4, 23), (-13, 15), (-19, 4)]),
    (5, [(-12, -21), (-2, -25), (7, -22), (8, -15), (1, -12), (-9, -12), (-13, -15)]),
    (5, [(-13, 6), (-8, 4.6), (-3, 7), (-3, 11), (-8, 12.6), (-12, 10)]),
    (3, [(-11, -4), (-7, -6.6), (-1, -5.6), (2, -2), (1, 1), (-1, -3), (-6, -4.6), (-10, -2)]),
    (3, [(7, -5.6), (12, -6.6), (16.6, -3.6), (16, -2), (12, -4.6), (8, -3.4)]),
]
FACE_PX = """
-10 -8 ggggggg            | her brows, thin and gray
-9 -10 gggGgggg
-10 9 gggggg
-9 8 ggggGggg
-6 -9 22222222            | her near eye: the lid hangs a little at the outer corner
-4 -9 lllllllll
-3 -11 lllwikkkkiwl
-2 -11 .lwwiWkkiwwl
-1 -11 ..wwijkjJww
0 -11 ..wwjjJJjwp
1 -11 ...wwjJjwp
2 -11 ....bbbbp
-6 8 222222               | her far eye, the same turned away
-4 8 lllllll
-3 7 lwikkiwll
-2 7 lwiWkiwwl
-1 7 .wijkJww
0 7 .wjjJJwp
1 7 ..wjJwp
2 7 ...bbb
4 -9 33333                | age: a soft bag under each eye, three short lines at the near corner, one short crease each side of the nose
5 -5 333
4 9 3333
-3 -14 33
0 -13 2
1 -14 3
3 -13 3
10 -1 3
11 -2 3
10 10 3
11 11 3
-16 -3 3333333
-3/1 5 3                  | her nose: the bridge's shade side, the light on the ball, the wings
2/4 6 3
5/7 7 3
8 8 3
-2/2 4 5
3/5 4 55
6/7 4 555
8 4 566
8 1 3
9 0 2
10 1 21322212
9 9 2
13 -3 2                   | her mouth: level, both corners lifted alike
13 11 2
14 -2 m
14 10 m
15 -1 mm
15 8 mm
15 1 uuu.uuu
16 0 mmmmmmmmm
17 1 uvvvuuu
18 3 uuu
19 1 333333
21 2 5555
"""
NECK = [(-3.0, 14.0), (-3.4, 22.0), (-4.0, 28.0), (-9.0, 33.0), (18.0, 33.0), (12.0, 28.0), (10.4, 22.0), (10.0, 14.0)]
NECK_PLANES = [(2, [(-6, 14), (14, 14), (14, 26), (8, 29.6), (2, 29.6), (-6, 24)]), (1, [(-5, 15), (12, 14), (12, 23), (7, 27), (2, 27), (-3, 23)]),
               (3, [(8, 27), (14, 26), (14, 36), (20, 39), (10, 39), (9, 33)])]
# her body, bare of clothes: a plain dummy, to measure on (cell px)
TORSO = [(56, 93), (46, 98), (35, 102), (29, 108), (31, 119), (35, 133), (41, 147), (43, 159), (41, 175), (38, 204), (38, 204), (84, 204), (84, 204),
         (82, 175), (80, 159), (82, 147), (88, 133), (93, 119), (95, 108), (89, 102), (78, 98), (70, 93)]
ARM_N = [(30, 105), (26, 111), (23, 125), (21.4, 141), (21.4, 153), (25, 158), (32, 157), (35, 151), (36.6, 137), (38, 123), (38, 111)]
ARM_F = [(94, 105), (98, 111), (101, 125), (102.6, 141), (102.6, 153), (99, 158), (92, 157), (89, 151), (87.4, 137), (86, 123), (86, 111)]
FORE_N = [(23, 151), (22, 157), (27, 163), (40, 169), (54, 174), (57, 167), (44, 161), (32, 153)]
FORE_F = [(101, 151), (102, 157), (97, 163), (84, 169), (70, 174), (67, 167), (80, 161), (92, 153)]


def body(t):
    t.shape('torso', TORSO, 'dummy', 2)
    t.shape('armF', ARM_F, 'dummy', 1, line=0)
    t.shape('foreF', FORE_F, 'dummy', 1, line=0)
    t.shape('armN', ARM_N, 'dummy', 3, line=0)
    t.shape('foreN', FORE_N, 'dummy', 3, line=0)


def head(t):
    q = lambda ps: [(s, F.pts(p)) for s, p in ps]
    t.shape('neck', F.pts(NECK), 'skin', 4, q(NECK_PLANES), line=None)
    t.shape('head', F.pts(HEAD), 'skin', 4, q(HEAD_PLANES), line=1)
    t.px(FACE_PX, LET, IX, IY)


# ---- her clothes (cell px)
SHAWL_N = [(53, 90), (43, 93.6), (34, 98), (26.6, 105), (22, 116), (20.4, 130), (21.6, 141), (26, 146.6), (36, 141.4), (49, 132.4), (60, 121.6), (63, 117), (57, 104)]
SHAWL_F = [(73, 90), (83, 93.6), (92, 98), (99, 105), (103.4, 116), (105, 130), (103.8, 141), (99, 146.6), (89, 141.4), (77, 132.4), (66, 121.6), (63, 117), (69, 104)]
SHAWL_N_PLANES = [
    (3, [(53.1, 92), (43.2, 95), (32.4, 101), (24.3, 111), (21.6, 124), (27.9, 124), (36.9, 114), (47.7, 107), (56.7, 106)]),
    (4, [(46.8, 94.6), (36, 99.6), (27, 109), (24.3, 118), (28.8, 117), (36, 108), (45.9, 101)]),
    (1, [(62.1, 117), (51.3, 113), (38.7, 115), (26.1, 126), (36.9, 120.6), (49.5, 118.4)]),
    (3, [(60.3, 119), (47.7, 120.6), (35.1, 126), (22.5, 135), (26.1, 137), (38.7, 130), (51.3, 124)]),
    (1, [(61.2, 121), (51.3, 125.6), (38.7, 132), (26.1, 139.6), (28.8, 143), (40.5, 137), (53.1, 129)]),
]
SHAWL_F_PLANES = [
    (3, [(74.7, 92), (83.7, 95.6), (92.7, 101), (96.3, 107), (87.3, 105), (76.5, 101)]),
    (1, [(63.9, 117), (76.5, 113), (89.1, 115), (101.7, 125), (104.4, 138), (98.1, 146), (94.5, 136), (87.3, 124), (76.5, 118)]),
    (2, [(67.5, 119), (80.1, 121), (90.9, 128), (96.3, 138), (87.3, 133), (76.5, 125)]),
    (1, [(64.8, 121), (74.7, 127), (87.3, 136), (96.3, 143), (87.3, 141), (74.7, 131)]),
]
TAIL_N = [(61, 120), (57.6, 129), (54, 139), (49.6, 152), (49.6, 152), (57, 147), (61.4, 137), (64.4, 123)]
TAIL_F = [(64, 121), (68.4, 129), (71.4, 137), (76.6, 147), (76.6, 147), (69, 144), (65, 135), (62, 124)]
COLLAR_N = [(55.4, 86), (53, 92), (55, 99), (60, 104), (64, 98), (60, 94)]
COLLAR_F = [(71.6, 86), (74, 92), (72, 99), (67, 104), (64, 98), (68, 94)]


def clothes(t):
    t.shape('dress', TORSO, 'plum', 2, [
        (3, [(41, 146), (49, 143), (52, 156), (48, 176), (47, 204), (39, 204), (43, 176)]),
        (1, [(74, 140), (90, 134), (84, 156), (84, 204), (72, 204), (74, 176)]),
        (1, [(52, 172), (60, 176), (72, 176), (78, 170), (76, 180), (62, 183), (50, 180)]),
        (3, [(56, 182), (60, 184), (59, 204), (53, 204)]), (1, [(61, 184), (65, 184), (64, 204), (60, 204)])])
    t.shape('sleeveF', ARM_F, 'plum', 1, [(2, [(92, 118), (97, 120), (99, 140), (97, 156), (93, 150)]), (0, [(99, 120), (104, 146), (103, 160), (99, 160), (101, 146)])], line=0)
    t.shape('sleeveN', ARM_N, 'plum', 2, [(3, [(24, 118), (29, 120), (28, 140), (27, 156), (22, 154), (23, 136)]), (1, [(33, 118), (38, 118), (35, 142), (33, 158), (29, 156), (32, 138)])], line=0)
    t.shape('foreF', FORE_F, 'plum', 1, [(2, [(99, 153), (90, 157), (76, 164), (72, 168), (84, 165), (98, 158)])], line=0, shadow=[(-1, 2, 1)])
    t.shape('foreN', FORE_N, 'plum', 2, [(3, [(24, 152), (34, 155), (46, 163), (54, 167), (42, 164), (28, 159)]), (1, [(22, 160), (32, 166), (54, 175), (40, 172), (26, 166)]),
                                         (4, [(24, 153), (30, 155), (36, 159), (28, 157)])], line=0, shadow=[(1, 2, 1)])
    t.shape('cuffF', [(70, 165.6), (73.6, 163.6), (76, 171), (72, 173.4)], 'linen', 2, line=0, sharp=True)
    t.shape('cuffN', [(51, 164.6), (55, 166.4), (52.6, 175), (48, 172.6)], 'linen', 3, line=0, sharp=True)
    hands(t)
    t.shape('shawlF', SHAWL_F, 'teal', 2, SHAWL_F_PLANES, line=0, shadow=[(0, 1, 1), (0, 2, 1)])
    t.shape('tailF', TAIL_F, 'teal', 1, [(2, [(65.6, 123), (69, 130), (72, 138), (74, 144), (69, 141), (66, 133)])], line=0, shadow=[(1, 2, 1)])
    t.shape('shawlN', SHAWL_N, 'teal', 2, SHAWL_N_PLANES, line=0, shadow=[(0, 1, 1), (1, 3, 1)])
    t.shape('tailN', TAIL_N, 'teal', 2, [(3, [(61, 122), (57.6, 131), (53, 144), (56, 142), (60, 132), (63, 124)]), (1, [(64, 124), (62, 138), (58, 148), (55, 149), (60, 137)])], line=0, shadow=[(1, 2, 1)])
    t.shape('bodice', [(57, 97), (63, 117), (69, 97), (63, 100)], 'plum', 1, [(2, [(58, 98), (62, 113), (62, 100)])], line=0)
    t.shape('collarF', COLLAR_F, 'linen', 2, [(1, [(70, 88), (74, 92), (72, 99), (69, 100), (70, 93)])], line=0)
    t.shape('collarN', COLLAR_N, 'linen', 3, [(4, [(54, 90), (57, 93), (59, 99), (56, 98)]), (1, [(56, 86), (62, 94), (64, 97), (58, 93)])], line=0, shadow=[(1, 1, 1)])
    # the brooch
    t.px("""
117 61 yyyyy
118 60 yYYoooy
119 59 yYXooooq
120 59 yYooooqq
121 60 yooooqq
122 61 qqqqq
""", {'y': '#6e451c', 'Y': '#f8e08a', 'X': '#ffffff', 'o': '#e2b448', 'q': '#b07c2a'})


def hands(t):
    """folded: her far hand under, her near hand over it, four fingers of their own lengths"""
    t.shape('handF', [(73, 164), (67, 162), (61, 165), (60, 172), (64, 177), (71, 176), (75, 171)], 'skin', 3, [(2, [(74, 166), (72, 176), (62, 178), (66, 173), (71, 170)])], line=0, shadow=[(0, 1, 1)])
    for a, b, ra, rb in (((68, 175.6), (62.6, 178.2), 1.6, 1.3),):
        t.finger(a, b, ra, rb, steps=(4, 3, 2), tip=None)
    t.shape('handN', [(52, 167), (57, 163), (62, 164), (63.6, 169), (61, 174.6), (55, 176), (51, 173)], 'skin', 4, [(5, [(53, 167), (58, 164), (61, 166), (57, 169)]), (2, [(52, 173), (56, 173.6), (61, 172), (60, 176), (54, 177)])], line=1)
    for a, b, ra, rb in (((59, 174), (66.0, 176.4), 1.7, 1.3), ((61, 171.6), (69.6, 173.6), 1.9, 1.5), ((61.6, 168.4), (70.6, 169.8), 2.0, 1.6), ((60.6, 165.2), (68.6, 166.0), 1.9, 1.5)):
        t.finger(a, b, ra, rb)


def back_hair(t):
    h = Hair(CW, CH, SILVER)
    h.back([(60, 27), (45, 31), (36, 44), (34, 60), (37, 74), (44, 80), (60, 82), (76, 80), (83, 74), (85, 60), (83, 44), (75, 31)], 1, behind=False)
    # the bun, wound from four strands, and its shade side
    h.back([(62, 9.6), (52, 11.6), (47.6, 19), (50, 27), (58, 31), (68, 31), (75, 26), (76, 18), (71, 11.4)], 2, behind=False)
    h.lock([(50, 27), (47.6, 19), (52, 12), (63, 9.4)], [(57, 30), (54, 22), (57, 16), (63, 9.4)], dark=((0, .8), (1, .7)), lights=[(.4, .3, .62, 3)], base=3)
    h.lock([(57, 30), (54.6, 22), (59, 14), (71, 11)], [(65, 31), (62, 25), (64, 18), (71, 11)], dark=((0, .75), (1, .6)), lights=[(.35, .3, .6, 3)], base=3)
    h.lock([(65, 31), (62.6, 24), (66, 16.4), (76, 17)], [(73, 29), (71, 24), (72, 20), (76, 17)], dark=((0, .6), (1, .5)), lights=[(.35, .35, .6, 2)], base=3)
    t.hair(h)
    # the teal band round it
    t.shape('band', [(51, 27.4), (57, 31), (62, 32), (68, 31.4), (74, 27.4), (74.6, 30.4), (68, 35), (57, 35), (50.4, 30.4)], 'teal', 2, [(4, [(52, 28.6), (58, 32), (60, 34), (54, 32)]), (1, [(68, 31), (75, 27), (75, 31), (68, 35)])], line=0)


def front_hair(t):
    h = Hair(CW, CH, SILVER)
    # far side, then near: parted in the middle, swept out and back over the top of the ears
    h.lock([(63, 29), (73, 31), (80, 42), (81, 56), (80, 68), (77, 77)], [(64, 27.6), (77, 29), (85, 42), (86, 58), (84, 70), (77, 77)], dark=((0, .8), (.4, .5), (1, .4)), lights=[(.3, .3, .5, 2)])
    h.lock([(63.4, 34), (71, 36), (77, 46), (78.6, 58), (78.4, 68), (77, 76)], [(64, 30), (75, 32.4), (82, 44), (83, 58), (82, 68), (77, 76)], dark=((0, .85), (.4, .66), (1, .5)), lights=[(.35, .24, .46, 3)])
    h.lock([(64, 45.6), (70, 46), (74.4, 52), (76.6, 59), (77, 66), (76.6, 73)], [(63.6, 34.4), (72, 37), (78, 46.6), (80, 58), (80, 67), (76.6, 73)], dark=((0, .9), (.4, .74), (1, .6)), lines=[(.5, .5, .05, .45, 2, 1)], lights=[(.4, .2, .42, 3)])
    h.lock([(62.6, 27.6), (48, 29), (37, 41), (33.6, 57), (36, 70), (43, 78)], [(63, 30), (51, 33), (42, 44), (39, 58), (40.6, 70), (43, 78)], dark=((0, .85), (.4, .76), (1, .6)), lite=((0, .2), (.3, .4), (.7, .3), (1, 0)), lights=[(.35, .26, .5, 3)])
    h.lock([(63, 30), (51, 33), (42, 45), (38.4, 58), (40, 69), (43.6, 77)], [(63.4, 35), (54, 38), (46, 48), (43, 59), (43, 69), (43.6, 77)], dark=((0, .85), (.4, .74), (1, .6)), lite=((0, .1), (.3, .3), (.7, .25), (1, 0)), lines=[(.55, .55, .45, .85, 2, 1)], lights=[(.4, .22, .46, 3)])
    h.lock([(63.6, 35), (54, 38), (46, 49), (42.4, 60), (42.6, 68), (45, 75)], [(64, 45.8), (57.6, 46.6), (51, 53), (47, 61), (46, 69), (45, 75)], dark=((0, .9), (.4, .76), (1, .6)), lite=((0, .1), (.3, .25), (.7, .2), (1, 0)), lines=[(.34, .36, .08, .6, 2, 1), (.66, .62, .05, .45, 2, 1)], lights=[(.5, .2, .44, 4)])
    t.hair(h)


GLASSES = """
4 -11 KKKKKKKKKKKKK        | half moons, low on her nose: she looks over them
5/6 -11 K
5/6 1 K
7 -10 K
7 0 K
8 -9 KKKKKKKKK
5 -9 zzz
6 -9 z
4 7 KKKKKKKKKK
5/6 7 K
5/6 16 K
7 8 K
7 15 K
8 9 KKKKKK
5 9 zz
3 2 KKKKK
4 -15 KKKK
"""


def bust(face='neutral', wear='day'):
    t = Typed(RAMPS if wear == 'day' else BLACK)
    q = lambda ps: [(s_, F.pts(p)) for s_, p in ps]
    back_hair(t)
    t.shape('neck', F.pts(NECK), 'skin', 4, q(NECK_PLANES), line=None)
    clothes(t)
    t.shape('ear', F.pts([(-17, -1), (-20.6, -2), (-21.4, 3), (-19.6, 9), (-17, 11), (-15.6, 6)]), 'skin', 3, [(2, F.pts([(-18, 1), (-19.6, 3), (-18, 8)]))], line=1)
    t.shape('head', F.pts(HEAD), 'skin', 4, q(HEAD_PLANES), line=1)
    t.px(face_px(face), LET, IX, IY)
    t.px(GLASSES, LET, IX, IY)
    front_hair(t)
    t.px("13 -18 yo\n14 -18 oo\n15 -18 oq", {'y': '#f8e08a', 'o': '#e2b448', 'q': '#b07c2a'}, IX, IY)      # a small gold earring
    return t.done()


# ---- the six faces: what differs from the neutral one is typed over a face without brows, eyes and mouth
def _split(text):
    """the neutral face's rows by what they are"""
    part, out = None, {}
    for ln in text.strip('\n').split('\n'):
        if '|' in ln:
            w = ln.split('|')[1]
            part = 'brows' if 'brows' in w else 'eyes' if 'eye' in w else 'mouth' if 'mouth' in w else 'rest'
            if 'age' in w:
                part = 'rest'
        out.setdefault(part, []).append(ln)
    return {k: '\n'.join(v) for k, v in out.items()}


FACES = {
    'warm': dict(eyes="""
-5 -9 22222222             | the lower lids pushed up
-3 -9 lllllllll
-2 -11 lllwikkkkiwl
-1 -11 .lwwiWkkjwwl
0 -11 ..wwjJJjww
1 -11 ..pbbbbbbp
2 -9 333333
-5 8 222222
-3 8 lllllll
-2 7 lwikkiwll
-1 7 lwiWkjwwl
0 7 .wjJJjwp
1 7 .pbbbbp
2 9 3333
""", mouth="""
12 -4 2
12 12 2
13 -3 m
13 11 m
14 -2 mm
14 9 mm
15 -1 mmuuu.uuumm
16 1 mmmmmmm
17 1 uvvvuuu
18 3 uuu
19 1 333333
21 2 5555
"""),
    'laughing': dict(brows="""
-11 -8 ggggggg
-10 -10 gggGgggg
-11 9 gggggg
-10 8 ggggGggg
""", eyes="""
-5 -9 22222222             | shut in two arcs
-3 -7 lllll
-2 -9 lllllllll
-1 -10 lll.....lll
0 -11 ll.......ll
2 -9 3333333
-5 8 222222
-3 9 lllll
-2 8 lllllll
-1 7 lll...lll
0 7 ll.....ll
2 9 33333
""", mouth="""
12 -4 2
12 12 2
13 -3 m
13 11 m
14 -2 mmmmmmmmmmmmm
15 -2 mWWWWWWWWWWWm
16 -1 mWWWWWWWWWm
17 -1 mDDDDDDDDDm
18 0 mDDuuuDDm
19 1 mmmmmmm
20 2 uuuuu
"""),
    'worried': dict(brows="""
-11 -3 gggg
-10 -6 ggGgggg
-9 -10 gggggg
-8 -11 ggg
-11 6 gggg
-10 6 gggGggg
-9 11 ggggg
-8 14 ggg
""", mouth="""
14 1 uuu.uuu
15 0 mmmmmmmmm
16 -1 mm
16 8 mm
17 2 uvvuu
18 2 33333
20 3 555
"""),
    'afraid': dict(brows="""
-12 -5 ggggg
-11 -9 gggGgggg
-10 -11 gggg
-12 7 ggggg
-11 7 gggGggggg
-10 13 ggg
""", eyes="""
-6 -8 222222               | wide, the iris smaller and free of the lids
-5 -9 lllllllll
-4 -11 lllwwwwwwwll
-3 -11 .lwwwkkkwwwl
-2 -11 ..wwiWkkiww
-1 -11 ..wwikkjiww
0 -11 ..wwwjJjwwp
1 -11 ...wwwwwwp
2 -11 ....bbbbp
-6 9 22222
-5 8 lllllll
-4 7 lwwwwwwll
-3 7 lwwkkkwwl
-2 7 .wiWkiww
-1 7 .wikkjww
0 7 .wwjJwwp
1 7 ..wwwwp
2 7 ...bbb
""", mouth="""
14 2 uu.uu
15 1 mmmmmmm
16 0 mDDDDDDDm
17 0 mDDDDDDDm
18 1 mmmmmmm
19 2 uuuuu
20 2 33333
"""),
    'cold': dict(brows="""
-8 -10 gggggggggg
-7 -8 ggGggggg
-8 7 ggggggggg
-7 7 gggGggg
""", eyes="""
-5 -9 3333333333           | the lids half down
-4 -10 33333333333
-3 -11 333333333333
-2 -11 llllllllllll
-1 -11 .lwikkkkiwl
0 -11 ..wijkkjiww
1 -11 ...wjJJjwp
2 -11 ....bbbbp
-5 8 3333333
-4 8 33333333
-3 7 333333333
-2 7 lllllllll
-1 7 lwikkiwl
0 7 .wijkjwp
1 7 ..wjJwp
2 7 ...bbb
""", mouth="""
15 1 uuu.uuu
16 -1 mmmmmmmmmmm
17 1 uuuuuuu
18 2 33333
20 3 555
"""),
}
LINE_ = '\u201cSit down, child. The stove is warm.\u201d'      # a plain line for the critics' talk box
MOODS = ('neutral', 'warm', 'laughing', 'worried', 'afraid', 'cold')


def face_px(look):
    p = _split(FACE_PX)
    p.update(FACES.get(look, {}))
    return p['rest'] + '\n' + p['brows'].strip('\n') + '\n' + p['eyes'].strip('\n') + '\n' + p['mouth'].strip('\n')


def faces(wear='day'):
    return np.concatenate([bust(m, wear) for m in MOODS], axis=1)


def night(a):
    return moon(a, .75, [(RAMPS['teal'][3], (6, 7, 12)), (RAMPS['plum'][3], (6, 6, 12))])


def bare():
    t = Typed(RAMPS)
    body(t)
    head(t)
    return t.done()


def measures(a):
    """read off the picture itself"""
    skin = {tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in RAMPS['skin']}
    f = a[..., 3] > 0
    w = lambda y: np.nonzero(f[y])[0]
    head_w = w(IY)
    print('crown to chin', 24 + 35, '| face at the eyes', head_w.max() - head_w.min() + 1, '| near eye', 11, 'far eye', 9, 'between', 6,
          '| shoulders (dummy)', max(w(y).max() - w(y).min() + 1 for y in range(104, 122)), '| waist', 80 - 43, '| upper arm', 11)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'bare':
        a = bare()
        measures(a)
        Image.fromarray(a).save(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == 'install':
        for wear, n in (('day', 'agnes'), ('black', 'agnes_mourning')):
            f = faces(wear)
            Image.fromarray(f).save(os.path.join(sys.argv[2], n + '.png'), optimize=True)
            Image.fromarray(night(f)).save(os.path.join(sys.argv[2], n + '_night.png'), optimize=True)
    elif len(sys.argv) > 2 and sys.argv[1] == 'judge':
        f = faces()
        a = f[:, :CW].copy()
        judge(sys.argv[2], a, night(a), f, 'agnes', 'Agnes', LINE_, head=(28, 4, 94, 100))
    elif len(sys.argv) > 2 and sys.argv[1] == 'one':
        Image.fromarray(bust()).save(sys.argv[2])
    else:
        print(__doc__)
