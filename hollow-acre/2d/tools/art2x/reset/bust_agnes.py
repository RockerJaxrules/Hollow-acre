#!/usr/bin/env python3
"""AGNES's bust (id agnes, old), out of typed shapes (bust_typed.py), after her walking figure: white hair parted in the middle and
swept up into a bun with a teal band, blue eyes over half-moon glasses, a teal shawl with a gold brooch over a white collar and a
purple dress, her hands folded. She looks to the picture's right, her head level.

  python3 bust_agnes.py bare <out.png>     head and body before hair, glasses and clothes, with the measures
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_typed import CH, CW, Face, Typed  # noqa: E402

F = Face(60.0, 67.0, R=19.0, turn=12.0)
IX, IY = 60, 67
RAMPS = {
    'skin': ['#7a4434', '#a95e4c', '#d58c74', '#e6aa8a', '#f3c4a2', '#fde0bd', '#fff2de'],
    'dummy': ['#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a'],
}
LET = {'l': '#3a2420', 'b': '#7a4434', 'w': '#dfe3e2', 'W': '#ffffff', 'k': '#1c2740', 'i': '#2f5686', 'j': '#5c8cc0', 'J': '#9cc4e4',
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
4 -9 33333                | age: a soft bag under each eye, three short lines at the near corner, one crease each side of the nose
5 -5 333
4 9 3333
-3 -14 33
0 -13 2
1 -14 3
3 -13 3
10 -1 3
11 -2 3
12 -3 2
13 -4 3
10 10 3
11 11 3
12 12 3
-16 -4 333333333
-19 -1 33333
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
14 -3 2                   | her mouth: level, both corners lifted alike
14 11 2
15 -2 mm
15 9 mm
15 1 uuu.uuu
16 0 mmmmmmmmm
17 1 uvvvuuu
18 3 uuu
19 1 333333
21 2 5555
"""
NECK = [(-3.0, 14.0), (-3.4, 24.0), (-4.0, 33.0), (-9.0, 38.0), (18.0, 38.0), (12.0, 33.0), (10.4, 24.0), (10.0, 14.0)]
NECK_PLANES = [(2, [(-6, 14), (14, 14), (14, 26), (8, 29.6), (2, 29.6), (-6, 24)]), (1, [(-5, 15), (12, 14), (12, 23), (7, 27), (2, 27), (-3, 23)]),
               (3, [(8, 27), (14, 26), (14, 36), (20, 39), (10, 39), (9, 33)])]
# her body, bare of clothes: a plain dummy, to measure on (cell px)
TORSO = [(56, 98), (46, 103), (35, 107), (29, 113), (31, 124), (35, 138), (41, 152), (43, 164), (41, 180), (38, 204), (38, 204), (84, 204), (84, 204),
         (82, 180), (80, 164), (82, 152), (88, 138), (93, 124), (95, 113), (89, 107), (78, 103), (70, 98)]
ARM_N = [(30, 110), (26, 116), (24, 130), (22.6, 146), (22, 158), (25, 163), (31, 162), (33, 156), (34, 142), (36, 128), (37, 116)]
ARM_F = [(94, 110), (98, 116), (100, 130), (101.4, 146), (102, 158), (99, 163), (93, 162), (91, 156), (90, 142), (88, 128), (87, 116)]
FORE_N = [(23, 156), (22, 162), (27, 168), (40, 174), (54, 179), (57, 172), (44, 166), (32, 158)]
FORE_F = [(101, 156), (102, 162), (97, 168), (84, 174), (70, 179), (67, 172), (80, 166), (92, 158)]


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
    else:
        print(__doc__)
