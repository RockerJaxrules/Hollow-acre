#!/usr/bin/env python3
"""JUNE's bust (id june, 26), out of typed shapes (bust_typed.py), after her walking figure: a blue mail carrier's cap with a gold
badge, a long ginger plait over her near shoulder, teal eyes, freckles, a blue coat over a white shirt, a red scarf, a letter in
her hand and the mail bag's strap across her. She looks to the picture's right, her head level.

  python3 bust_june.py bare <out.png>     head and body before hair, cap and clothes, with the measures
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_typed import CH, CW, Face, Typed  # noqa: E402

F = Face(62.0, 65.0, R=19.0, turn=12.0)
IX, IY = 62, 65
RAMPS = {
    'skin': ['#7a3a2c', '#a85a44', '#d18466', '#e4a27e', '#f2bd98', '#fcd8b8', '#fff0dc'],
    'dummy': ['#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a'],
}
LET = {'l': '#2a170e', 'b': '#7a4a34', 'w': '#dfe6e4', 'W': '#ffffff', 'k': '#16302e', 'i': '#23605a', 'j': '#469080', 'J': '#8ccab2',
       'p': '#de9484', 'g': '#9a4420', 'G': '#702e1a', 'm': '#8c3434', 'u': '#cc6862', 'v': '#e89a8c', 'c': '#eca488',
       '0': '#7a3a2c', '1': '#a85a44', '2': '#d18466', '3': '#e4a27e', '4': '#f2bd98', '5': '#fcd8b8', '6': '#fff0dc'}
# the head in its own px (0, 0: its axis on the eye line). The outline is even about the line from the axis to the chin
HEAD = [(4.0, 23.2), (7.2, 22.2), (10.8, 18.8), (14.6, 14.0), (17.0, 9.0), (18.2, 4.0), (17.6, 0.0), (18.3, -6.0), (18.0, -14.0), (15.0, -24.0),
        (8.0, -32.0), (-1.0, -35.0), (-10.0, -32.0), (-16.6, -24.0), (-19.0, -13.0), (-18.8, -3.0), (-17.2, 5.0), (-14.0, 11.0), (-9.6, 16.0),
        (-4.0, 20.6), (0.6, 22.8)]
HEAD_PLANES = [
    (3, [(14, -24), (18, -14), (18.6, -6), (18, 0), (19, 5), (17, 10), (12, 18), (6, 24), (9.0, 18), (13.2, 12), (15.6, 5), (15.6, -3), (14.8, -13)]),
    (3, [(-20, -10), (-17.4, -8), (-16, 2), (-13, 10), (-8, 16.4), (-2, 21), (3, 24), (-4, 23), (-13, 15), (-19, 4)]),
    (5, [(-12, -21), (-2, -25), (7, -22), (8, -15), (1, -12), (-9, -12), (-13, -15)]),
    (5, [(-13, 5), (-8, 4), (-3, 6), (-2, 10), (-7, 12), (-12, 9)]),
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
7 -9 cccccc               | a little colour in her cheeks, a few freckles
8 -10 cccccc
7 11 cccc
8 12 ccc
6 -7 2..2
9 -5 2
5 -4 2
6 13 2
9 11 2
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
NECK = [(-3.0, 14.0), (-3.4, 24.0), (-4.0, 33.0), (-9.0, 39.0), (18.0, 39.0), (12.0, 33.0), (10.0, 24.0), (9.6, 14.0)]
NECK_PLANES = [(2, [(-6, 14), (14, 14), (14, 26), (8, 29), (2, 29), (-6, 24)]), (1, [(-5, 15), (12, 14), (12, 22.6), (7, 26.4), (2, 26.4), (-3, 22.6)]),
               (3, [(8, 26), (14, 25), (14, 36), (20, 40), (10, 40), (9, 33)])]
# her body, bare of clothes: a plain dummy, to measure on (cell px)
TORSO = [(58, 97), (49, 102), (38, 104.6), (31, 110), (32, 120), (36, 132), (41, 146), (46, 160), (45, 172), (40, 188), (38, 204), (38, 204), (92, 204),
         (92, 204), (89, 188), (83, 172), (82, 160), (87, 146), (92, 132), (96, 120), (97, 110), (90, 104.6), (79, 102), (72, 97)]
ARM_N = [(32, 107), (27.4, 113), (26, 126), (24.6, 142), (24, 155), (27, 160.6), (32.6, 160), (34.6, 154), (35.6, 140), (37.4, 126), (38, 114)]
ARM_F = [(96, 107), (100.6, 113), (102, 126), (103.4, 142), (104.6, 156), (104.4, 172), (103.4, 188), (103, 204), (103, 204), (95.6, 204), (95.6, 204),
         (95.4, 188), (95, 172), (94, 156), (92.4, 140), (90.6, 126), (90, 114)]
FORE_N = [(25, 153), (25, 160), (30, 162.6), (42, 157), (56, 149), (60, 144), (56, 139.6), (44, 145), (33, 151)]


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


def bare():
    t = Typed(RAMPS)
    body(t)
    head(t)
    return t.done()


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'bare':
        Image.fromarray(bare()).save(sys.argv[2])
    else:
        print(__doc__)
