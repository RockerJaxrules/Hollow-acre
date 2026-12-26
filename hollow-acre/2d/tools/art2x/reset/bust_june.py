#!/usr/bin/env python3
"""JUNE's bust (id june, 26), out of typed shapes (bust_typed.py), after her walking figure: a blue mail carrier's cap with a gold
badge, a long ginger plait over her near shoulder, teal eyes, freckles, a blue coat over a white shirt, a red scarf, a letter in
her hand and the mail bag's strap across her. She looks to the picture's right, her head level.

  python3 bust_june.py bare <out.png>     head and body before hair, cap and clothes
  python3 bust_june.py one <out.png>      the neutral face
  python3 bust_june.py install <folder>   her four sheets
  python3 bust_june.py judge <folder>     the critics' folder
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_agnes import MOODS, _split  # noqa: E402
from bust_kit import judge, moon  # noqa: E402
from bust_locks import Hair  # noqa: E402
from bust_typed import CH, CW, Face, Typed  # noqa: E402

F = Face(62.0, 65.0, R=19.0, turn=12.0)
IX, IY = 62, 65
RAMPS = {
    'skin': ['#7a3a2c', '#a85a44', '#d18466', '#e4a27e', '#f2bd98', '#fcd8b8', '#fff0dc'],
    'coat': ['#141a38', '#253363', '#3a4f94', '#4f68ae', '#6680c0', '#93a8da'],
    'navy': ['#0f1122', '#1a1b2b', '#2a2d46', '#434a6c', '#7e8599'],
    'linen': ['#8a8a9e', '#b4b4c6', '#dadae2', '#f2f0ec', '#ffffff'],
    'red': ['#64181e', '#96282c', '#c43e34', '#e0604c', '#f28c72'],
    'tan': ['#584429', '#7f6540', '#a98f5e', '#d0b987', '#e8d9b0'],
    'strap': ['#341c10', '#54321c', '#7c4c2c', '#a06a3c'],
    'gold': ['#6e451c', '#b07c2a', '#e2b448', '#f8e08a'],
    'dummy': ['#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a'],
}
GINGER = ['#4a2018', '#702e1a', '#9a4420', '#c4622e', '#e48a48', '#f7b474', '#ffe0b0']      # her walking figure's own
BLACK = dict(RAMPS, coat=['#0b0a0f', '#14131a', '#201f28', '#2d2c37', '#3e3d4b', '#5a596a'], navy=['#08070b', '#100f15', '#1c1b23', '#302f3a', '#5c5b68'],
             red=['#0d0c12', '#191820', '#282731', '#3a3945', '#504f5d'])      # in mourning: the same in black
LET = {'D': '#541a20', 'l': '#2a170e', 'b': '#7a4a34', 'w': '#dfe6e4', 'W': '#ffffff', 'k': '#16302e', 'i': '#23605a', 'j': '#469080', 'J': '#8ccab2',
       'p': '#de9484', 'g': '#9a4420', 'G': '#702e1a', 'm': '#8c3434', 'u': '#cc6862', 'v': '#e89a8c', 'c': '#eca488',
       '0': '#7a3a2c', '1': '#a85a44', '2': '#d18466', '3': '#e4a27e', '4': '#f2bd98', '5': '#fcd8b8', '6': '#fff0dc'}
# the head in its own px (0, 0: its axis on the eye line). The outline is even about the line from the axis to the chin
HEAD = [(4.0, 23.6), (8.2, 22.8), (12.2, 19.6), (15.8, 14.6), (17.8, 9.0), (18.4, 4.0), (17.6, 0.0), (18.3, -6.0), (18.0, -14.0), (15.0, -24.0),
        (8.0, -32.0), (-1.0, -35.0), (-10.0, -32.0), (-16.6, -24.0), (-19.0, -13.0), (-18.8, -3.0), (-17.8, 5.0), (-15.4, 11.0), (-11.6, 16.0),
        (-5.6, 21.0), (0.0, 23.2)]
HEAD_PLANES = [
    (3, [(14, -24), (18, -14), (18.6, -6), (18, 0), (19, 5), (17, 10), (12, 18), (6, 24), (9.0, 18), (13.2, 12), (15.6, 5), (15.6, -3), (14.8, -13)]),
    (3, [(-20, -10), (-17.4, -8), (-16, 2), (-13, 10), (-8, 16.4), (-2, 21), (3, 24), (-4, 23), (-13, 15), (-19, 4)]),
    (5, [(-12, -21), (-2, -25), (7, -22), (8, -15), (1, -12), (-9, -12), (-13, -15)]),
    (5, [(-15, 4), (-9, 3.4), (-3, 5), (-2, 9), (-5, 13), (-10, 12), (-14, 9)]),
    (3, [(-12, -4), (-8, -7.4), (-1, -6.4), (2, -2), (1, 1), (-1, -3), (-6, -4.6), (-10, -2)]),
    (3, [(7, -6), (12, -7.4), (16.6, -4), (16, -2), (12, -4.6), (8, -3.4)]),
]
FACE_PX = """
-11 -7 gggggg             | her brows, ginger
-10 -10 gggGGggg
-9 -11 ggg
-11 9 ggggg
-10 8 gGGggggg
-9 14 gg
-7 -8 222222              | her near eye
-5 -8 lllllll
-4 -10 lllllllllb
-3 -12 llwwikkkkiwl
-2 -11 lwwiWWkkkiwl
-1 -11 .wwiWkkkjiw
0 -11 .wwijkkjJww
1 -11 ..wwjJJJjw
2 -11 ...bbbbbb
-7 9 22222                | her far eye, the same turned away
-5 9 lllllll
-4 8 llllllll
-3 7 lwikkkiwll
-2 7 lwiWWkiwl
-1 7 .wiWkkjw
0 7 .wijkjJw
1 7 ..wjJJw
2 7 ...bbbb
-3/1 5 3                  | her nose: the bridge's shade side, the light on the ball, the wings
2/4 6 3
5/7 7 3
-2/2 4 5
3/5 4 55
6/7 5 56
8 1 3
8 5 55
9 2 2332223
6 -9 ccccc                | one soft patch of colour on each cheek
7 -10 ccccccc
8 -9 ccccc
6 12 ccc
7 11 cccc
8 12 ccc
14 -2 2                   | her mouth: level, both corners lifted alike
14 10 2
15 -1 mm
15 8 mm
15 1 uuu.uuu
16 1 mmmmmmm
17 1 uvWvuuu
18 2 uuuuu
19 3 333
21 2 5555
"""
NECK = [(-3.0, 14.0), (-3.4, 22.0), (-4.0, 28.0), (-9.0, 34.0), (18.0, 34.0), (12.0, 28.0), (10.4, 22.0), (10.0, 14.0)]
NECK_PLANES = [(2, [(-6, 14), (14, 14), (14, 26), (8, 29), (2, 29), (-6, 24)]), (1, [(-5, 15), (12, 14), (12, 22.6), (7, 26.4), (2, 26.4), (-3, 22.6)]),
               (3, [(8, 26), (14, 25), (14, 36), (20, 40), (10, 40), (9, 33)])]
# her body, bare of clothes: a plain dummy, to measure on (cell px)
TORSO = [(58, 92), (49, 97), (38, 99.6), (31, 105), (32, 115), (36, 127), (41, 141), (46, 155), (45, 167), (40, 183), (38, 204), (38, 204), (92, 204),
         (92, 204), (89, 183), (83, 167), (82, 155), (87, 141), (92, 127), (96, 115), (97, 105), (90, 99.6), (79, 97), (72, 92)]
ARM_N = [(32, 102), (27.4, 108), (26, 121), (24.6, 137), (24, 150), (27, 155.6), (32.6, 155), (34.6, 149), (35.6, 135), (37.4, 121), (38, 109)]
ARM_F = [(96, 102), (100.6, 108), (102, 121), (103.4, 137), (104.6, 151), (104.4, 167), (103.4, 183), (103, 204), (103, 204), (95.6, 204), (95.6, 204),
         (95.4, 183), (95, 167), (94, 151), (92.4, 135), (90.6, 121), (90, 109)]
FORE_N = [(25, 148), (25, 155), (30, 157.6), (42, 152), (56, 144), (60, 139), (56, 134.6), (44, 140), (33, 146)]


def body(t):
    t.shape('torso', TORSO, 'dummy', 2)
    t.shape('armF', ARM_F, 'dummy', 1, line=0)
    t.shape('armN', ARM_N, 'dummy', 3, line=0)
    t.shape('foreN', FORE_N, 'dummy', 3, line=0)


def head(t):
    q = lambda ps: [(s, F.pts(p)) for s, p in ps]
    t.shape('neck', F.pts(NECK), 'skin', 4, q(NECK_PLANES), line=None)
    t.shape('head', F.pts(HEAD), 'skin', 4, q(HEAD_PLANES), line=1)
    t.px(FACE_PX, LET, IX, IY)


# ---- her clothes (cell px)
PANEL_N = [(53, 91), (41, 96.6), (32, 103), (32, 115), (36, 127), (41, 141), (46, 155), (45, 167), (40, 183), (38, 204), (38, 204), (69, 204), (69, 204), (69, 134), (59, 118)]
PANEL_F = [(79, 91), (90, 96.6), (97, 103), (96, 115), (92, 127), (87, 141), (82, 155), (83, 167), (89, 183), (92, 204), (92, 204), (64, 204), (64, 204), (64, 134), (73, 118)]
LAPEL_N = [(54, 89), (47, 97), (45.6, 109), (45.6, 109), (53, 109.6), (53, 109.6), (51, 114), (51, 114), (67, 134), (67, 134), (62, 118), (57.6, 104)]
LAPEL_F = [(78, 89), (85, 97), (86.4, 109), (86.4, 109), (79.4, 109.6), (79.4, 109.6), (81, 114), (81, 114), (67, 134), (67, 134), (70.4, 118), (74.4, 104)]
HAND_F = [(96, 177), (94.4, 182), (94.6, 188), (97, 190.6), (102, 190.6), (104.4, 186), (103.6, 177)]


def clothes(t, wear='day'):
    t.shape('shirt', [(56, 90), (52, 100), (56, 118), (66, 136), (77, 118), (80, 100), (76, 90)], 'linen', 3, [
        (2, [(70, 100), (80, 98), (77, 118), (67, 136), (68, 118)]), (4, [(57, 103), (61, 106), (62, 117), (59, 118)]),
        (1, [(66.4, 106), (67.6, 106), (67.6, 136), (66.4, 136)])], line=1)
    t.shape('throat', [(60, 88), (60.6, 98), (66.6, 109), (72, 98), (73, 88)], 'skin', 4, [(3, [(68, 90), (74, 88), (72, 99), (67, 108)]), (2, [(59, 88), (74, 88), (73, 95), (66, 97.6), (60, 95)])], line=None)
    t.shape('shirtN', [(56.6, 88), (54, 95), (58, 105), (65, 109), (61, 98)], 'linen', 4, [(2, [(57, 88), (62, 98), (65, 109), (60, 100)])], line=1, shadow=[(1, 1, 1)])
    t.shape('shirtF', [(75.6, 88), (78, 95), (74.6, 105), (67.6, 109), (71.6, 98)], 'linen', 3, [(2, [(76, 90), (78, 96), (74, 105), (72, 105), (74, 96)])], line=1, shadow=[(0, 1, 1)])
    # a red kerchief, loose round her neck
    t.shape('kerchief', [(56, 87), (59, 93), (66, 96.6), (73, 93), (76, 87), (77, 91), (74, 97), (66.6, 100.4), (59, 98), (55, 92)], 'red', 2, [(3, [(56, 89), (60, 94.6), (65, 97), (60, 96.6), (56, 92)]), (1, [(70, 94), (76, 88), (76, 93), (71, 98)])], line=0, shadow=[(0, 2, 1)])
    t.shape('endF', [(67, 98), (71, 104), (73, 111), (69, 109), (66, 102)], 'red', 1, line=0)
    t.shape('endN', [(66, 98), (62.6, 105), (61.4, 113), (65.4, 109), (67.6, 101)], 'red', 2, [(3, [(65, 100), (62.6, 107), (63, 109), (66, 102)])], line=0, shadow=[(1, 1, 1)])
    t.shape('knot', [(64, 96), (69, 96), (70, 100), (66.6, 102.6), (63.4, 100)], 'red', 3, [(4, [(64.6, 97), (67, 97), (66, 99)])], line=0)
    t.shape('armF', ARM_F, 'coat', 1, [(2, [(92, 108), (97, 104), (100, 112), (100, 130), (97, 128), (94, 118)]), (0, [(100, 116), (106, 140), (106, 190), (101, 190), (102, 150)]),
                                       (2, [(96, 146), (100, 144), (101, 156), (98, 160)]), (0, [(94, 156), (100, 153), (104, 151), (101, 158), (96, 161)])], line=0)
    t.shape('panelF', PANEL_F, 'coat', 1, [(2, [(80, 96), (90, 99), (94, 105), (92, 118), (84, 124), (80, 114)]), (0, [(88, 128), (96, 118), (93, 130), (84, 150), (84, 168), (93, 190), (93, 204), (84, 204), (80, 170), (80, 150)]),
                                           (0, [(72, 128), (82, 130), (92, 122), (90, 131), (80, 136), (71, 135)])], line=0)
    t.shape('panelN', PANEL_N, 'coat', 2, [
        (3, [(50, 96), (41, 99), (34, 104), (35, 116), (40, 126), (50, 128), (56, 122), (50, 112)]),
        (4, [(46, 98), (38, 102), (36, 108), (40, 114), (45, 110)]),
        (1, [(37, 127), (46, 133), (57, 132), (64, 130), (68, 136), (60, 139), (47, 140), (40, 136)]),
        (1, [(62, 136), (69, 136), (69, 204), (60, 204), (59, 168)]),
        (3, [(46, 142), (52, 144), (53, 158), (49, 172), (46, 186), (42, 186), (47, 166), (48, 154)]),
        (1, [(46, 160), (56, 163), (64, 160), (56, 167), (47, 167)]), (3, [(47, 170), (56, 170), (62, 167), (56, 173), (48, 175)])], line=0, shadow=[(1, 1, 1)])
    t.shape('lapelF', LAPEL_F, 'coat', 1, [(2, [(79, 93), (84, 98), (85, 107), (79, 107), (76, 103)])], line=0, shadow=[(0, 1, 1), (0, 2, 1)])
    t.shape('lapelN', LAPEL_N, 'coat', 3, [(4, [(53, 92), (48, 98), (47, 107), (51, 107), (55, 101)]), (2, [(58, 106), (62, 118), (67, 133), (60, 124), (54, 112)])], line=0, shadow=[(-1, 1, 1), (0, 2, 1)])
    for y in (142, 157, 172, 187):
        t.shape('button%d' % y, [(63, y - 1.6), (65.4, y - 1.6), (66.4, y), (65.4, y + 1.8), (63, y + 1.8), (62, y)], 'gold', 2, line=0, shadow=[(1, 1, 1)])
        t.px("0 63 Y\n0 64 o\n1 64 q", {'Y': '#f8e08a', 'o': '#e2b448', 'q': '#b07c2a'}, 0, y - 1)
    if wear == 'day':       # at a funeral she carries no mail
        t.shape('strap', [(85.6, 95.4), (90, 98), (47, 178), (42.4, 175)], 'strap', 2, [(3, [(86, 95), (87.6, 96), (44.6, 177), (43, 176)]), (1, [(89, 97.6), (90.4, 98.4), (47.4, 178.6), (46, 177.8)])], line=0, sharp=True, shadow=[(1, 1, 1), (1, 2, 1)])
        # the mail bag at her near hip
        t.shape('bag', [(24, 173), (24, 173), (37, 171), (50, 174), (50, 174), (52, 188), (51, 204), (51, 204), (22, 204), (22, 204), (22, 188)], 'tan', 2, [
            (3, [(25, 175), (38, 173), (44, 175), (42, 186), (36, 204), (23, 204), (23, 188)]), (1, [(46, 175), (52, 176), (53, 204), (45, 204), (47, 190)])], line=0, shadow=[(1, 0, 1), (2, 0, 1)])
        t.shape('flap', [(23.6, 173), (23.6, 173), (37, 170.6), (50.6, 174), (50.6, 174), (50, 183), (43, 189), (37, 190.4), (30, 189), (23, 183)], 'tan', 3, [(4, [(25, 175), (37, 172.6), (44, 174.6), (36, 179), (26, 180)]), (2, [(45, 176), (51, 176), (50, 184), (43, 189), (37, 190), (44, 184)])], line=0, shadow=[(0, 1, 1), (0, 2, 1)])
        t.shape('buckle', [(35, 185), (40, 185), (40, 191), (35, 191)], 'gold', 2, [(3, [(35, 185), (37, 185), (37, 188), (35, 188)])], line=0, sharp=True)
    t.shape('armN', ARM_N, 'coat', 2, [(3, [(29, 106), (33, 105), (34, 118), (32, 134), (30, 148), (26, 148), (26, 128)]), (4, [(29, 107), (32, 107), (32, 118), (30, 130), (27.6, 128), (28, 114)]),
                                       (1, [(36, 108), (39, 110), (37, 130), (35, 146), (31, 148), (33, 134)]), (1, [(25, 146), (31, 144), (35, 141), (33, 149), (26, 151)])], line=0, shadow=[(1, 1, 1)])
    # her near hand: the fingers go behind the letter, the thumb lies on it
    if wear == 'day':
        for a, b, ra, rb in (((56, 143), (66, 141.6), 2.0, 1.7), ((55.6, 140), (66, 138), 2.0, 1.7)):
            t.finger(a, b, ra, rb, tip=None)
        t.shape('letter', [(60.6, 122.6), (86.6, 118), (89.6, 135), (63.6, 139.6)], 'linen', 3, [(4, [(61, 123), (75, 120.6), (74, 128), (63, 131)]), (2, [(76, 131), (88, 119), (90, 135), (72, 138.4)])], line=0, sharp=True, shadow=[(1, 1, 1), (1, 2, 1), (2, 3, 1)])
    t.shape('foreN', FORE_N, 'coat', 2, [(3, [(26, 150), (33, 147), (45, 141), (55, 136), (52, 140), (40, 146), (29, 153)]), (1, [(27, 158), (42, 153), (57, 144), (60, 141), (57, 147), (42, 156), (30, 160)]),
                                         (1, [(33, 146), (39, 149), (43, 154), (38, 152)])], line=0, shadow=[(0, 1, 1), (1, 2, 1)])
    t.shape('cuffN', [(51.4, 136.6), (55, 134.4), (60, 143.4), (56, 146)], 'linen', 4, [(2, [(55, 141), (59, 141), (60, 144), (56, 146)])], line=0, sharp=True)
    t.shape('handN', [(55, 135.4), (59, 133.4), (63, 135), (65, 139), (63, 143), (59, 143.6)], 'skin', 4, [(5, [(56, 135.6), (59, 134.4), (62, 136), (59, 138)]), (2, [(59, 142), (64, 139), (64, 143), (60, 144.6)])], line=1)
    if wear == 'day':
        t.finger((60, 135.8), (66.4, 131.8), 2.2, 1.8)
    else:                   # laid flat on her coat: four fingers of their own lengths, the thumb up
        for a, b, ra, rb in (((61, 143), (69.6, 143.4), 1.7, 1.4), ((62.6, 140.6), (73, 140), 1.9, 1.5), ((63, 137.6), (73.6, 136), 2.0, 1.6), ((62, 135), (71, 132.4), 1.9, 1.5)):
            t.finger(a, b, ra, rb)
        t.finger((57.6, 134.6), (61, 128.6), 2.0, 1.6)
    t.shape('cuffF', [(95.4, 174), (104.4, 174), (104, 179), (95.4, 179)], 'linen', 2, line=0, sharp=True)
    for a, b, ra, rb in (((102.4, 187), (101.8, 194.6), 1.5, 1.2), ((100, 188), (99.2, 197.4), 1.7, 1.3), ((97.2, 188), (96.2, 196.4), 1.7, 1.3)):
        t.finger(a, b, ra, rb, steps=(4, 3, 2), tip=None)
    t.shape('handF', HAND_F, 'skin', 3, [(2, [(101, 178), (104.6, 178), (104.6, 190), (101, 190)]), (4, [(95.6, 180), (98, 180), (97.6, 187), (95.6, 187)])], line=1)
    t.finger((95.8, 181), (92.6, 189.4), 1.7, 1.3, steps=(5, 4, 2), tip=None)
    if wear == 'day':
        letter(t)


def letter(t):
    """the envelope's flap (two creases to a red seal)"""
    t.px("""
124 63 rr
125 65 rr
126 67 rr
127 69 rr
122 85 rr
123 83 rr
124 81 rr
125 79 rr
126 77 rr
127 76 r
126 72 SSS
127 71 STsSS
128 71 SsSSX
129 71 SSSXX
130 72 XXX
""", {'r': '#b4b4c6', 'S': '#c43e34', 's': '#e0604c', 'T': '#f28c72', 'X': '#96282c'})


CAP = [(41, 41), (38, 32), (41, 24.6), (52, 20.4), (66, 19.6), (80, 22), (88, 29), (87, 39.6), (84, 42), (75, 38), (64, 37), (52, 38.4)]
BAND = [(41.6, 40), (52, 37), (64, 35.8), (75, 36.8), (84.6, 40.4), (83.8, 47.6), (74, 44.6), (64, 43.6), (52, 45), (42.8, 48.6)]
VISOR = [(43.6, 48.4), (52, 44.6), (64, 43.2), (75, 44.2), (83.6, 47.6), (83, 51), (75, 50.4), (65, 50), (54, 51.4), (46, 54)]


def cap(t):
    t.shape('cap', CAP, 'coat', 2, [
        (3, [(40, 38), (40, 31), (44, 25.6), (56, 22), (66, 22), (58, 27), (50, 32), (46, 38)]), (4, [(42, 33), (45, 27.4), (54, 24), (56, 25), (49, 29.4), (45, 35)]),
        (1, [(74, 22), (82, 24), (89, 30), (87, 42), (78, 39), (81, 31)]), (1, [(45, 38), (56, 33), (70, 33), (82, 38), (76, 38), (64, 36.6), (52, 38)])], line=0)
    t.shape('band', BAND, 'navy', 1, [(2, [(43, 41), (52, 38.6), (60, 37.4), (60, 41), (52, 42), (44, 45)]), (0, [(76, 38), (84, 41), (84, 47), (76, 45)])], line=0)
    t.shape('visor', VISOR, 'navy', 1, [(3, [(47, 49.4), (54, 46.4), (63, 45), (62, 46.6), (54, 48.2), (48, 51)]), (4, [(50, 48), (56, 46.4), (56, 47.2), (51, 49)])], line=0)
    # the badge: a gold horn's shield on the band's middle, on the line of her nose
    t.px("""
34 64 yyyyy
35 63 yYYoqy
36 62 yYXooqqy
37 62 yYoyoqqy
38 62 yYoyooqy
39 63 yooooqy
40 63 yoqqqqy
41 64 yqqqy
42 65 yyy
""", {'y': '#6e451c', 'Y': '#f8e08a', 'X': '#ffffff', 'o': '#e2b448', 'q': '#b07c2a'})


def moved_(t, q):
    from bust_typed import mask, moved
    m = mask(q)
    return (moved(m, 0, 2) | moved(m, 1, 3)) & t.m['head']


def back_hair(t):
    h = Hair(CW, CH, GINGER)
    h.back([(62, 30), (45, 34), (39, 48), (38, 66), (40, 82), (46, 92), (60, 94), (76, 94), (84, 88), (87, 72), (86, 50), (80, 34)], 1, behind=False)
    h.lock([(80, 44), (84, 56), (84, 70), (82, 82), (76, 94)], [(83, 42), (88.6, 56), (89.4, 72), (87, 86), (76, 94)], dark=((0, .7), (.5, .55), (1, .4)), lights=[(.35, .2, .42, 2)])
    t.hair(h)


# the plait's lobes: its middle line from under her ear down over her near shoulder, and its half width there
PLAIT = [((42.6, 80), 5.6), ((40.6, 88), 6.4), ((39.6, 96.6), 6.6), ((40, 105.4), 6.4), ((41.2, 114), 6.0), ((42.8, 122.4), 5.5), ((44.6, 130.4), 5.0), ((46.2, 137.6), 4.2)]


def front_hair(t):
    h = Hair(CW, CH, GINGER)
    # under the cap: a lock swept to each temple, the near side drawn back into the plait
    h.lock([(80, 47), (81.6, 54), (82, 62), (81, 71)], [(83.6, 46), (86, 54), (86, 64), (81, 71)], dark=((0, .7), (.5, .6), (1, .5)), lights=[(.35, .2, .5, 2)])
    h.lock([(70, 48), (75, 50), (79, 55), (81.6, 63)], [(82, 47), (83, 51), (83, 57), (81.6, 63)], dark=((0, .8), (.5, .65), (1, .5)), lights=[(.4, .3, .6, 2)], lines=[(.55, .5, .1, .5, 2, 1)])
    h.lock([(43, 46), (39, 56), (38, 68), (39.6, 78), (44, 86)], [(48, 46), (45, 57), (44, 68), (45.6, 77), (44, 86)], dark=((0, .85), (.5, .74), (1, .6)), lite=((0, .2), (.4, .4), (1, .1)), lights=[(.3, .16, .4, 2)], lines=[(.6, .6, .35, .8, 2, 1)])
    h.lock([(60, 48), (52, 51), (45.6, 57), (43, 66), (43.4, 76)], [(46, 47), (43, 52), (40.6, 59), (40.4, 68), (43.4, 76)][::1], dark=((0, .85), (.5, .7), (1, .6)), lite=((0, .0), (1, .0)), lights=[(.5, .25, .5, 2)], lines=[(.3, .35, .1, .55, 2, 1)])
    # the plait, lobe over lobe
    n = len(PLAIT)
    for k in range(n - 1):
        (x0, y0), w0 = PLAIT[k]
        (x1, y1), w1 = PLAIT[k + 1]
        for side in ((-1, 1) if k % 2 == 0 else (1, -1)):
            o, i_ = w0 * side, -1.4 * side
            left = [(x0 + o * .35, y0 - 2.6), (x0 + o * 1.0, y0 + 1.0), (x1 + o * .8, y1 - 1.6), (x1 + i_, y1 + 2.4)]
            right = [(x0 + o * .35, y0 - 2.6), (x0 + i_, y0 + 1.4), (x1 + i_ * 1.2, y1 - 3.0), (x1 + i_, y1 + 2.4)]
            if side > 0:
                left, right = right, left
            h.lock(left, right, dark=((0, .9), (.4, .74), (1, .4)) if side < 0 else ((0, .8), (.4, .6), (1, .4)), lite=((0, .1), (.4, .3), (.8, .1)) if side < 0 else (),
                   lights=[(.42, .3, .66, 2)] if side < 0 else [(.4, .28, .5, 1)], shadow=1, gap=(1, 1))
    h.lock([(43.6, 141), (41.6, 147), (42, 154), (46.6, 162)], [(50, 140), (51.6, 147), (50.6, 155), (46.6, 162)], dark=((0, .8), (.5, .64), (1, .5)), lite=((0, .1), (.5, .3), (1, .1)), lines=[(.5, .5, .1, .8, 2, 1)], lights=[(.3, .2, .5, 2)])
    t.hair(h)
    t.shape('tie', [(42.6, 137.4), (50, 136.4), (50.8, 141), (43.4, 142)], 'red', 2, [(3, [(43, 138), (46, 137.4), (46.4, 141), (43.6, 141.4)]), (1, [(49, 137), (51, 137), (51, 141), (49.6, 141)])], line=0, sharp=True)


FACES = {
    'warm': dict(eyes="""
-6 -8 222222              | the lower lids pushed up
-4 -8 lllllll
-3 -10 lllllllllb
-2 -12 llwwikkkkiwl
-1 -11 lwwiWWkkkiwl
0 -11 .wwijkkjJww
1 -10 .pbbbbbbp
2 -8 333333
-6 9 22222
-4 9 lllllll
-3 8 llllllll
-2 7 lwikkkiwll
-1 7 lwiWWkiwl
0 7 .wijkjJw
1 7 .pbbbbp
2 9 3333
""", mouth="""
12 -3 2
12 11 2
13 -2 m
13 10 m
14 -1 mm
14 8 mm
15 0 mmuuu.uumm
16 1 mmmmmmmm
17 1 uvWvvuuu
18 2 uuuuu
19 3 333
21 2 5555
"""),
    'laughing': dict(brows="""
-12 -7 gggggg
-11 -10 gggGGggg
-10 -11 ggg
-12 9 ggggg
-11 8 gGGggggg
-10 14 gg
""", eyes="""
-6 -8 222222              | shut in two arcs
-4 -8 llllll
-3 -10 lllllllll
-2 -11 lll.....lll
-1 -11 ll.......ll
1 -9 3333333
-6 9 22222
-4 9 lllll
-3 8 lllllll
-2 7 lll...lll
-1 7 ll.....ll
1 9 3333
""", mouth="""
12 -3 2
12 11 2
13 -2 mmmmmmmmmmmmm
14 -2 mWWWWWWWWWWWm
15 -1 mWWWWWWWWWm
16 -1 mDDDDDDDDDm
17 0 mDDuuuDDm
18 1 mmmmmmm
19 2 uvvuu
"""),
    'worried': dict(brows="""
-12 -2 ggg
-11 -5 gggGGg
-10 -9 gggggg
-9 -11 gggg
-12 6 ggg
-11 6 gGGggg
-10 9 gggggg
-9 14 gg
""", mouth="""
14 1 uuu.uuu
15 0 mmmmmmmmm
16 -1 m
16 9 m
16 2 uuuuu
17 3 uvv
18 3 333
20 3 555
"""),
    'afraid': dict(brows="""
-13 -5 ggggg
-12 -9 ggGGgggg
-11 -11 gggg
-13 7 ggggg
-12 7 ggGGgggg
-11 13 ggg
""", eyes="""
-7 -8 222222               | wide, the iris smaller and free of the lids
-6 -8 lllllll
-5 -10 lllllllllb
-4 -12 llwwwwwwwwwl
-3 -11 lwwwikkkiwwl
-2 -11 .wwiWkkkiww
-1 -11 .wwijkkjiww
0 -11 .wwwijjiwww
1 -11 ..wwwwwwwp
2 -11 ...bbbbbb
-7 9 22222
-6 9 lllllll
-5 8 llllllll
-4 7 lwwwwwwwll
-3 7 lwwikkiwl
-2 7 .wiWkkiw
-1 7 .wijkjiw
0 7 .wwijiww
1 7 ..wwwwp
2 7 ...bbbb
""", mouth="""
14 2 uu.uu
15 1 mmmmmmm
16 0 mDDDDDDDm
17 0 mDDDDDDDm
18 1 mmmmmmm
19 2 uvvuu
20 3 333
"""),
    'cold': dict(brows="""
-9 -11 gggggggg
-8 -9 ggGGggggg
-9 11 ggggggg
-8 7 ggGGgggg
""", eyes="""
-6 -8 3333333              | the lids half down
-5 -10 3333333333
-4 -11 33333333333
-3 -12 llllllllllll
-2 -11 lllllllllll
-1 -11 lwwikkkkkiwl
0 -11 .wwijkkjJww
1 -11 ..wwjJJJjw
2 -11 ...bbbbbb
-6 9 33333
-5 8 33333333
-4 7 333333333
-3 7 llllllllll
-2 7 lllllllll
-1 7 lwikkkiwl
0 7 .wijkjJw
1 7 ..wjJJw
2 7 ...bbbb
""", mouth="""
15 1 uuu.uuu
16 -1 mmmmmmmmmmm
17 1 uvvvuuu
18 3 333
20 3 555
"""),
}
LINE_ = '\u201cOne for you. It has been round the county twice.\u201d'      # a plain line for the critics' talk box


def face_px(look):
    p = _split(FACE_PX)
    p.update(FACES.get(look, {}))
    return '\n'.join(p[k].strip('\n') for k in ('rest', 'brows', 'eyes', 'mouth'))


def bust(face='neutral', wear='day'):
    t = Typed(RAMPS if wear == 'day' else BLACK)
    q = lambda ps: [(s_, F.pts(p)) for s_, p in ps]
    back_hair(t)
    t.shape('neck', F.pts(NECK), 'skin', 4, q(NECK_PLANES), line=None)
    clothes(t, wear)
    t.shape('head', F.pts(HEAD), 'skin', 4, q(HEAD_PLANES), line=1)
    t.drop(moved_(t, VISOR), 1)
    t.px(face_px(face), LET, IX, IY)
    front_hair(t)
    cap(t)
    return t.done()


def faces(wear='day'):
    return np.concatenate([bust(m, wear) for m in MOODS], axis=1)


def night(a):
    return moon(a, .75, [(RAMPS['coat'][3], (6, 7, 12))])


def bare():
    t = Typed(RAMPS)
    body(t)
    head(t)
    return t.done()


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'bare':
        Image.fromarray(bare()).save(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == 'install':
        for wear, n in (('day', 'june'), ('black', 'june_mourning')):
            f = faces(wear)
            Image.fromarray(f).save(os.path.join(sys.argv[2], n + '.png'), optimize=True)
            Image.fromarray(night(f)).save(os.path.join(sys.argv[2], n + '_night.png'), optimize=True)
    elif len(sys.argv) > 2 and sys.argv[1] == 'judge':
        f = faces()
        a = f[:, :CW].copy()
        judge(sys.argv[2], a, night(a), f, 'june', 'June', LINE_, head=(30, 14, 96, 100))
    elif len(sys.argv) > 2 and sys.argv[1] == 'one':
        Image.fromarray(bust()).save(sys.argv[2])
    else:
        print(__doc__)
