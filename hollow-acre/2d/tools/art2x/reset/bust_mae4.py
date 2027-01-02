#!/usr/bin/env python3
"""CAITLYN's bust (id mae), THE LIT FORMS of the pick (bust_sketch.sketch_a at the measured head): every form of the
drawing as a volume, lit from the upper left, set to its ramp's steps (bust_lit.py). Her own outlines, her own ramps;
nothing here is typed by eye yet: the hand pass comes after this (clusters cleaned, edges stepped, the features typed).

The forms, back to front:
  the back of her hair; the two far locks and the outer near lock (behind her shoulders)
  her body: torso, neck and both arms blown up as ONE form (a shoulder runs into its arm with no seam), with typed
    bumps: the collarbones, the pit between them, each breast its own soft round form
  her jeans and belt, then her charcoal top: cloth on the body's own surface, so it turns over each breast (a lit top
    on each, a soft curved shadow under each, the two meeting lower in the middle), with small folds from the armpit
  her near arm again, over the top (it throws a shadow on it)
  her face: an egg with a nose (a ridge and a ball), cheeks, lips, a chin, two shallow sockets; her chin's shadow falls
    on her neck
  the two near locks in front of her shoulder (shadows on shoulder and chest), then the two fringes (shadows on her
    forehead and cheek)
  flat for now: her eyes, brows and mouth, her glasses and their faint line on her cheeks

  python3 bust_mae4.py sheet <folder> [reference bust png ...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_sketch as S  # noqa: E402
import bust_lit as L  # noqa: E402
from bust_lit import mound, ridge, mix  # noqa: E402

CW, CH = 128, 200
X0, Y0, Z = S.VIEW_A
HAIR = ['#5a3a20', '#a27434', '#cfa458', '#ecd084', '#f9e7ae', '#fffbe6']
PINK = ['#96467a', '#b55b8c', '#d578a4', '#ea8fb4', '#f4b0ca', '#fbd0de']      # her walking figure's own ends (spr/v3/people/mae.png): most of it #ea8fb4
RAMPS = {
    'skin': ['#8c4a3e', '#d58d70', '#e9ae8e', '#f6c9a6', '#fde0bc', '#fff1dc'],      # its deepest a step deeper: her skin has darks
    'hair': HAIR,
    'pink': PINK,
    'melt': [mix(a, b, 0.66) for a, b in zip(HAIR, PINK)],
    'melt1': [mix(a, b, 0.33) for a, b in zip(HAIR, PINK)],
    'top': ['#121018', '#1b1924', '#2a2835', '#3b3949', '#4a4860', '#66647c'],
    'jeans': ['#2c4470', '#44649a', '#5a7fb0', '#7598c6', '#93b6da'],
    'belt': ['#4a3020', '#7d5836', '#8f6038', '#b08050'],
    'dress': ['#0d0c11', '#15141a', '#1f1d25', '#2a2831', '#393743', '#565a6c'],      # her mourning black
}
INNER = {'dress': '#08070b', 'skin': '#7a3c32', 'hair': '#8a6026', 'pink': '#96467a', 'melt': '#94565e', 'melt1': '#8e5c3e', 'top': '#121018',
         'jeans': '#2c4470', 'belt': '#4a3020'}
FAMILY = {'pink': 'hair', 'melt': 'hair', 'melt1': 'hair'}
FADE = 14.0                             # the pink fades in over the last 14 px of every lock
KEY = '#ff00ff'
# her mourning dress, in the pose's px: everything of her body below this line (a high round neck at her collarbones)
DRESS = [(-5.0, 80.0), (50.0, 88.0), (53.5, 91.4), (57.0, 93.6), (61.0, 96.4), (65.6, 97.4), (70.6, 96.0), (74.6, 93.0),
         (78.0, 89.2), (81.0, 86.0), (130.0, 78.0), (130.0, 205.0), (-5.0, 205.0)]
WRIST = 194                             # the cell's row where her near sleeve ends
# each ribbon's wave of light: its length, and how far from the root its first crest lies (the cell's px along its flow
# line). The four ribbons of the crown have their crests at one height: the ring of light round her head
# LOCKS, NOT STRIPES: each big lock is ONE form with its own light side, middle, dark side and dark edge, and a dark gap
# to the next (the sketch types two flow lines for four of them; one is used)
ONE = {'FB': 1, 'FA': 0, 'NB': 0, 'NA': 1}


def T(pts):
    """the pose's px -> the cell's"""
    return [((x - X0) * Z, (y - Y0) * Z) for x, y in pts]


def build(features=True, wear='top', face='neutral'):
    P = S.Place(S.PIVOT, S.HEAD_AT, -8.0, S.HEAD_A)
    hs = S.HEAD_A * Z                   # one of the head's own px in the cell

    def H(pts, hang=1.0):               # the head's own px -> the cell's
        return T(P(pts, hang))

    def hp(p):
        return H([p])[0]
    t = S.POSE_A
    L.HAIR_SPEC = (9.0, 9.0)            # no lights by rule on her hair: every light is typed (LIGHTS)
    sc = L.Scene(CW, CH, RAMPS, INNER, FAMILY)

    def lock(name, cast=(), cast_on=None, lower=0):
        k = S.LOCKS[name]
        hang = k.get('hang', 'fall')
        spines = [k['spines'][ONE[name]]] if name in ONE else k['spines']
        sc.locks(name, [H(S.spline(k['pts']), hang)], [H(S.curve(sp), hang) for sp in spines],
                 pink=[FADE] * len(spines) if k.get('tips') else None, cast=cast, cast_on=cast_on, lower=lower, k=1.5)

    # ---- behind her
    sc.add('back', [H(S.spline(S.HAIR_BACK), 'fall')], 'hair', k=0.5, thr=[-0.3, 0.1, 0.5], lower=2, cap=1)
    lock('FC', cast=[(1, 1, 1)], lower=1)
    lock('FB', cast=[(1, 1, 1)])
    lock('NC', cast=[(1, 1, 1)])
    # ---- her body, one form: torso, neck, both arms
    far, near = T(S.arm_of(t['far'])), T(S.arm_of(t['near']))
    torso = T(S.spline(t['torso']))
    bumps = [ridge(T(S.curve(q)), 2.4, 1.7, ends=0.18) for q in t['bones']]
    px, py = T([t['pit']])[0]
    bumps.append(mound((px, py), 3.8, 3.6, -1.9))
    for b in t['bust']:
        (cx, cy), = T([b['c']])
        bumps.append(mound((cx, cy), b['rx'] * Z, b['ry'] * Z, b['h'] * 0.8 * Z, ry2=b['ry'] * 0.9 * Z, p=1.6))
    # her arms: a hint of the muscle's turn on each upper arm, the round of her shoulder, the bone of her near elbow
    an, af = t['near'], t['far']
    mid = lambda a, f: T([S.lerp(a['S'], a['E'], f)])[0]
    bumps += [mound(mid(an, 0.42), 5.4 * Z, 10.0 * Z, 1.5, rot=35.6), mound(mid(an, 0.02), 7.0 * Z, 7.0 * Z, 1.2),
              mound(mid(af, 0.4), 4.6 * Z, 10.0 * Z, 1.1, rot=-11.0), mound(mid(an, 1.04), 3.4 * Z, 3.4 * Z, 1.3)]
    sc.add('body', [far, torso, near], 'skin', k=0.5, bumps=bumps, cast=[(1, 1, 1)], cast_on=['back', 'FC', 'FB', 'NC'])
    sc.add('jeans', [T(S.spline(t['jeans']))], 'jeans', on='body', group='jeans', clip='body')
    sc.add('belt', [T(S.spline(t['belt']))], 'belt', on='body', group='belt', clip='body')
    # ---- her top: cloth on her body, small folds pulled from the armpit and to the waist
    folds = [ridge(T(S.curve(q)), 2.0, 1.5) for q in t['folds']]
    # two or three folds from the bust to the waist, and from each armpit: an ordinary top on a natural figure
    folds += [ridge(T(q), 1.9, h) for q, h in (([(41.0, 121.0), (46.0, 123.6), (51.0, 123.6)], 1.3),
                                               ([(92.0, 119.0), (87.6, 122.0), (83.0, 122.4)], 1.2),
                                               ([(52.0, 138.0), (50.6, 147.0), (49.6, 157.0)], 1.4),
                                               ([(63.0, 140.0), (64.6, 150.0), (65.0, 160.0)], 1.2),
                                               ([(79.0, 138.0), (80.6, 147.0), (81.0, 156.0)], 1.3))]
    if wear == 'mourning':
        # THE CLOTHES ARE A LAYER: the same body, pose, face and hair in her mourning dress (what her walking figure
        # wears at the funeral): black, a high round neck at her collarbones, long sleeves to the wrist
        folds += [ridge(T(q), 2.4, 1.6) for q in ([(8.0, 136.0), (14.0, 141.0), (22.0, 139.0)],
                                                  [(99.0, 136.0), (105.0, 141.0), (110.0, 138.0)],
                                                  [(22.0, 114.0), (27.0, 120.0), (30.0, 128.0)])]
        tm = sc.add('top', [T(DRESS)], 'dress', on='body', bumps=folds, group='top', clip='body',
                    thr=[-0.12, 0.34, 0.74, 0.90, 0.97])
    else:
        tm = sc.add('top', [T(S.spline(t['top']))], 'top', on='body', bumps=folds, group='top', clip='body',
                    thr=[-0.12, 0.34, 0.74, 0.90, 0.97])
    from scipy import ndimage
    sc.shade(ndimage.binary_dilation(tm, iterations=1) & ~tm, 1, on=['body'])
    sc.add('near', [near], 'skin', on='body', group='body', cast=[(1, 1, 3), (1, 2, 2), (2, 3, 1)], cast_on=['top', 'jeans', 'belt'])
    if wear == 'mourning':
        # her near sleeve, to the wrist: the heel of her hand below it stays skin
        m1, mss = L.mask_of([near], CW, CH, 1), L.mask_of([near], CW, CH, L.SS)
        m1[WRIST:], mss[WRIST * L.SS:] = False, False
        sc.add('sleeve', None, 'dress', on='body', group='sleeve', masks=(m1, mss), bumps=folds,
               thr=[-0.12, 0.34, 0.74, 0.90, 0.97])
    # the darks inside the forms: her armpits, the crease of her near elbow
    pm = lambda q: L.mask_of([T(q)], CW, CH, 1)
    sc.shade(pm([(37.6, 110.0), (41.6, 113.0), (42.0, 122.0), (39.6, 126.0), (37.6, 118.0)]), 2, on=['body', 'top', 'near'])
    sc.shade(pm([(92.6, 106.0), (96.4, 109.0), (95.0, 118.0), (92.0, 120.0), (91.6, 112.0)]), 2, on=['body', 'top'])
    sc.shade(pm([(16.4, 139.4), (20.6, 140.4), (21.2, 142.8), (17.0, 143.6)]), 2, on=['near', 'body'])
    # the inside of both arms: a strip along the inner edge of each upper arm
    for a in (an, af):
        sc.shade(pm(inner_strip(a, 2.6)), 2, on=['near', 'body'])
    # ---- her face
    fb = [ridge([hp((43.6, 46.0)), hp((44.2, 50.0)), hp((44.9, 53.6))], 2.2 * hs, 1.3 * hs, ends=0.12),      # the bridge
          mound(hp((45.0, 54.0)), 2.6 * hs, 2.2 * hs, 1.7 * hs, rot=-8),                                   # the ball
          mound(hp((30.6, 56.0)), 7.6 * hs, 6.0 * hs, 0.8 * hs, rot=-8),                                   # her near cheek
          mound(hp((45.0, 61.8)), 5.2 * hs, 2.8 * hs, 0.7 * hs, rot=-8),                                   # her lips
          mound(hp((45.4, 66.6)), 4.4 * hs, 3.0 * hs, 1.0 * hs, rot=-8)]                                   # her chin
    sc.add('face', [H(S.spline(S.FACE))], 'skin', k=0.34, bumps=fb, group='face',
           cast=[(1, 3, 3), (2, 6, 2), (3, 9, 1)], cast_on=['body', 'back', 'FB', 'FC'])
    # her nose, one can find it: the lit edge of its bridge, the light on its ball, the small shade under its tip
    one = lambda q: L.mask_of([H(q)], CW, CH, 1)
    sc.shade(one(S.spline([(42.8, 46.6), (43.4, 50.0), (44.0, 53.4), (45.0, 53.0), (44.4, 49.6), (43.8, 46.4)])), -1, on=['face'])
    sc.shade(one(S.spline([(45.4, 48.0), (46.2, 51.0), (47.2, 54.4), (46.0, 54.8), (45.2, 51.0)])), 1, on=['face'])
    sc.shade(one(S.spline([(43.0, 55.2), (45.2, 56.2), (47.8, 55.4), (46.8, 57.4), (44.2, 57.4)])), 2, on=['face'])
    # and the soft shade under her lower lip
    sc.shade(one(S.spline([(42.6, 64.8), (45.0, 65.5), (47.6, 64.7), (45.1, 66.3)])), 1, on=['face'])
    # ---- in front of her shoulder, then over her forehead
    lock('F2', cast=[(1, 1, 2), (2, 2, 1)], cast_on=['body', 'top'])
    lock('NB', cast=[(1, 1, 3), (2, 2, 2), (3, 4, 1)], cast_on=['body', 'top', 'near', 'face', 'NC'])
    lock('N2', cast=[(1, 1, 3), (2, 2, 2), (3, 3, 1)], cast_on=['body', 'top', 'face', 'NB', 'NC', 'near'])
    # three or four deep darks between the locks and under her jaw
    hm = lambda q: L.mask_of([H(q, 'fall')], CW, CH, 1)
    sc.shade(hm(S.spline([(24.0, 62.0), (30.0, 64.0), (33.0, 72.0), (32.0, 82.0), (28.0, 84.0), (25.0, 74.0)])), 2, on=['back', 'N2', 'NB'])
    sc.shade(hm(S.spline([(58.0, 60.0), (62.0, 58.0), (65.0, 70.0), (66.0, 82.0), (62.0, 84.0), (60.0, 72.0)])), 2, on=['back', 'FB', 'FC'])
    sc.shade(hm(S.spline([(13.0, 44.0), (17.0, 47.0), (16.0, 57.0), (12.6, 60.0), (11.0, 52.0)])), 1, on=['NB', 'NC'])
    # her skin's darks, one step deeper than before: under her jaw, under her hair at her neck on both sides
    sc.shade(hm(S.spline([(36.0, 68.0), (42.5, 72.6), (46.0, 74.6), (50.0, 73.0), (54.0, 68.6), (56.0, 70.0), (52.0, 76.6),
                          (46.0, 79.0), (40.0, 77.0), (35.0, 72.0)])), 2, on=['body'])
    sc.shade(hm(S.spline([(30.5, 66.0), (34.0, 70.0), (36.0, 80.0), (35.0, 90.0), (32.6, 92.0), (32.0, 80.0), (30.6, 72.0)])), 2, on=['body'])
    sc.shade(hm(S.spline([(56.6, 66.0), (58.6, 64.0), (60.0, 76.0), (59.6, 88.0), (57.6, 90.0), (57.4, 78.0)])), 2, on=['body'])
    lock('FA', cast=[(0, 2, 1), (-1, 1, 1)], cast_on=['face', 'FB', 'FC'])
    lock('NA', cast=[(1, 2, 1)], cast_on=['face', 'NB'])
    sc.clean()
    # THE OUTLINE WHERE SKIN MEETS THE GROUND, stepped by hand: along both arms every stair is one or two rows long
    # and the runs grow and shrink evenly; the two stairs that did not (the top of the near shoulder, the far upper arm)
    # get a pixel each
    for x, y, nm in ((34, 120, 'near'), (118, 119, 'body')):
        i = sc.ids(nm)[0]
        sc.owner[y, x], sc.mat[y, x], sc.step[y, x] = i, sc.mats.index('skin'), 3
    if features:
        flat(sc, P, face, strands=wear != 'mourning')      # on black cloth the loose strands read as scratches
    return sc


# ======================================================================================================================
# THE HAND PASS: typed over the lit forms, one row a line: 'y x0 letters' ('-' leaves a pixel as it is). Her head is
# tilted eight degrees, so her eye line, her glasses and her mouth climb one pixel in seven to the right
# ======================================================================================================================
SK = RAMPS['skin']
LET = {'k': S.FRAME, 'l': '#241014', 'W': '#f8f9f4', 'w': '#d3dcd6', 'i': '#22403a', 'j': '#5a8f80', 'e': '#9ad2b8',
       'n': '#7a4a26', 'N': '#a06c3c', 'p': '#8a3040', 'f': '#c8606a', 'x': '#e08c88', 'X': '#f2b0a6', 'c': '#b77a62',
       'q': '#f2b3a2', '0': SK[0], '1': SK[1], '2': SK[2], '3': SK[3], '4': SK[4], '5': SK[5],
       'A': HAIR[0], 'B': HAIR[1], 'C': HAIR[2], 'D': HAIR[3], 'E': HAIR[4], 'F': HAIR[5],
       'P': RAMPS['top'][0], 'Q': RAMPS['top'][1], 'R': RAMPS['top'][2], 'S': RAMPS['top'][3], 'T': RAMPS['top'][4], 'o': L.LINE}
GLASSES = """
71-72 52 kkkkkkkkkkkkkkkkkk  | the near frame, as heavy as on her walking figure: two pixels on top, then a pixel
73-83 51 k                   | of skin to her lash; its lower rim even, without a step
73-83 70 k
84 52 kkkkkkkkkkkkkkkkkk
72 51 k
72 70 k
72 71 k                      | the bridge
71 72 kk
72 74 k
69-70 76 kkkkkkkkkkkk        | the far frame
71-80 75 k
71-80 88 k
81 76 kkkkkkkkkkkk
70 75 k
70 88 k
"""
FACE_HAND = """
69 52 nnnnn                | her near brow: one pixel of skin over the frame's bar, heavier toward her nose
68 56 nnnnnnnnnnn
67 58 nnnnnnnnn
66 75 nnnn                 | her far brow
65 77 nnnnnnnn
64 79 nnnnn
66 85 nN
74 58 ccccc                | the crease over her near lid
75 55 lllll                | her near eye: a heavy upper lash, darkest at the outer corner, lifting past it
76 53 llllllllllllll
75 52 l
74 51 l
77 53 llWWjiikiijWWc
78 54 lWWiikkiijWWq
79 55 WwjikkijeWw
80 56 wwjeejwww
81 58 cccccc
71 79 ccc                  | her far eye
72 80 lllll
73 77 lllllllll
72 86 l
74 76 cWjWkijWWl
75 76 WWikkijWw
76 76 wWjikijw
77 77 wwejjw
78 78 cccc
80 73 55                   | her nose: a light on its tip
79 73 5
81 75 2
82 72 2112                 | and one small shadow under it
83 73 22
88 71 f                    | her mouth: under her nose on the face's own axis, closed, a soft smile
88 72 fff
87 75 ffff
89 71 ppppp
88 75 pppp
87 79 p
88 70 p
90 72 xXxx
89 76 xxx
91 73 2222
86 56 qqqqq                | a little warmth on her cheeks
87 57 qqqqq
84 82 qqq
"""
# THE SIX FACES: neutral is FACE_HAND; each other mood takes away what it changes ('~') and types it again. Only brows,
# eyes and mouth change: pose, hair and clothes stay
_BROWS = "67-69 52 ~~~~~~~~~~~~~~~~\n64-66 75 ~~~~~~~~~~~~\n"
_EYES = "74-81 52 ~~~~~~~~~~~~~~~~~~\n71-78 76 ~~~~~~~~~~~~\n"
_MOUTH = "86-91 69 ~~~~~~~~~~~~~\n"
FACES = {
    'warm': _MOUTH + """
88 70 p                    | a real smile: wider, both corners up, the lower lids pushed up by it
87 69 p
89 71 ppppp
88 76 pppp
87 80 p
86 81 p
88 71 fffff
87 76 ffff
90 72 xXXx
89 76 xxx
91 73 222
80 56 ccccccccc
81 58 ~~~~~~
77 77 cccccc
78 78 ~~~~
""",
    'laughing': _BROWS + _EYES + _MOUTH + """
67 52 nnnnn                | brows well up; her eyes shut in two arcs; her cheeks push up to the lenses' lower rims
66 56 nnnnnnnnnnn
65 58 nnnnnnnnn
64 75 nnnn
63 77 nnnnnnnn
62 79 nnnnn
64 85 nN
82 55 qqqqqqqqqq
83 54 4444444444444
79 78 qqqqqq
80 77 44444444
76 56 llllllll
77 54 ll
77 64 ll
78 53 l
78 66 l
73 79 llllll
74 77 ll
74 85 l
75 76 l
75 86 l
87 69 p
87 80 p
88 70 pWWWWWWWWp
89 71 pppfffppp
90 72 pffffp
91 73 xxxx
""",
    'worried': _BROWS + _MOUTH + """
69 52 nnnnnn               | her brows' inner ends up; a small mouth, its corners down
68 57 nnnnnn
67 61 nnnnn
66 64 nnn
64 75 nnnn
65 78 nnnnn
66 82 nnnnn
89 72 pppp
88 76 ppp
90 71 p
89 79 p
88 72 fff
87 76 ff
90 73 xxx
89 76 xx
""",
    'afraid': _BROWS + _EYES + _MOUTH + """
68 52 nnnnnn               | brows high, their inner ends up; her eyes wide, white over each iris; her mouth a little open
67 57 nnnnnn
66 61 nnnnn
65 64 nnn
63 75 nnnn
64 78 nnnnn
65 82 nnnnn
73 56 lllll
74 53 llllllllllllll
73 52 l
75 53 lWWWjiiiiijWWc
76 53 lWWWjWikkijWWq
77 54 WWWjikkkijWW
78 54 WWWjikkiejWw
79 55 wWjjeejjWw
80 57 wwwwwww
81 58 cccccc
70 80 lllll
71 77 lllllllll
70 86 l
72 76 cWjiiijWWl
73 76 WWjWkkijWW
74 76 WWikkijWWw
75 76 wWjikijWw
76 77 wwjejww
77 78 cccc
88 73 pppp
89 72 pppppp
90 73 pxxp
91 74 22
""",
    'cold': _BROWS + _EYES + _MOUTH + """
69 52 nnnn                 | brows low and level, their inner ends down; her lids half down; her mouth a flat line
68 55 nnnnnnn
69 61 nnnnnn
66 75 nnnnn
65 79 nnnnnn
65 85 n
76 55 lllll
77 53 llllllllllllll
76 52 l
78 54 lWWiikkiijWWq
79 55 WwjikkijeWw
80 57 cccccc
73 80 lllll
74 77 lllllllll
75 76 WWikkijWw
76 76 wWjikijw
77 78 cccc
89 71 pppp                 | a straight mouth
88 75 ppppp
88 72 ff
87 75 ffff
90 73 xx
89 76 xx
""",
}
MOODS = ('neutral', 'warm', 'laughing', 'worried', 'afraid', 'cold')
# Her hair's lights, every one typed: long, tapered, each along its own strand. Across her crown they make ONE broken
# band, brightest at the upper left; on each side lock one light lies on the belly
LIGHTS = """
42 65 EE                   | the crown, near side: three lights that turn with her skull
43 63 EEE
44 62 FFE
45 60 EFFE
46 59 EFE
47 58 EE
48 58 E
46 56 E
47 54 EE
48 53 EFE
49 52 EFE
50 51 EFE
51 50 EE
52 50 E
53 49 E
51 67 EE
52 65 EEE
53 64 EEE
54 62 EEE
55 61 EE
56 61 E
42 79 E                    | the crown, far side: shorter, dimmer
43 80 E
44 80 EE
45 81 EE
46 82 EE
47 82 EE
48 83 E
49 84 E
51 78 E
52 78 E
53 79 E
54 80 E
55 80 E
66-67 40 E                 | the near locks: one light on each belly
68 39 E
69-74 38 EE
75 38 E
76-77 39 E
84-85 47 E
86-90 46 EE
91-93 48 E
70-74 33 E
75-81 32 E
66-67 94 E                 | the far lock
68 95 E
69-70 94 EE
71-73 95 EE
74-76 97 E
"""
# Her top below the neckline, typed: first its own base tone over what the rule left there, then ONE soft shadow under
# the bust that runs into the far side, the shade down the far side, three folds (from each armpit, and from the near
# waist; a fourth in the far side's shade), and one clean line down its near edge. An ordinary top on a natural figure
TOP_HAND = """
110-199 38 RRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR
118-145 100 QQQQQQQ             | the far side above the bust too
146-153 99 QQQQQQQ            | the far side turns away
154-161 97 QQQQQQQ
162-168 95 QQQQQQ
169-199 93 QQQQQQQQ
146-153 103 PPP
154-161 101 PPP
162-168 98 PPP
169-192 96 PP
193-199 97 PPPPP
159 44 QQQQQQQ                | the one shadow under her bust
160 45 QQQQQQQQQQQQQQ
161 48 QQQQQQQQQQQQQQQQQQQQ
162 54 QQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQ
163 60 QQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQQ
164 66 QQQQQQQQQQQQQQQQQQQQ
148 44 QQ                     | a fold from her near armpit, its lit side above it
149 45 QQ
150 47 QQ
151 48 QQQ
152 50 QQQ
153 52 QQ
154 53 QQ
147 45 SS
148 46 SS
149 47 SSS
150 49 SSS
151 51 SS
152 53 SS
147 102 PP                    | and from the far one, in the shade
148 101 PP
149 100 PP
150 99 PP
151 98 PP
152 97 PP
147 100 SS
148 99 SS
149 98 SS
150 97 SS
181 50 QQQ                    | two folds from her near waist, where it pinches
180 52 QQQ
179 55 QQQ
178 57 QQQ
177 60 QQQ
176 62 QQ
175 64 Q
180 50 SS
179 52 SSS
178 54 SSS
177 57 SSS
176 59 SSS
175 61 SSS
174 63 SS
189 49 QQQ
188 51 QQQQ
187 55 QQQQ
186 59 QQQQ
185 63 QQQ
188 48 SSS
187 51 SSSS
186 55 SSSS
185 59 SSSS
184 63 SSS
183 94 PPP                    | one on the far side
182 92 PPP
181 90 PPP
180 88 PP
182 90 SS
181 88 SS
180 86 SS
"""
# Her neck: two clean planes (the lit near side, the far side in shade) under the shadow of her jaw
NECK_HAND = """
95-108 66 3333333333333333
102-108 74 222222222
101 72 22222222222
100 66 1122111111111111
99 66 1111111111111111
95-98 66 0111111111111111
96-97 73 00000000
98 76 0000000
"""
# Her elbows, typed: the bone's light with a small shade under it outside, the crease inside
ARMS_HAND = """
167 14 5                      | the near elbow's bone
168 13 55
170 13 22
168 20 111                    | and its crease
167 23 11
168 22 0
169 122 5                     | the far elbow
170 122 5
172 121 22
170 112 1
171 113 1
"""
DRESS_LET = dict(zip('PQRSo', RAMPS['dress'][:4] + [L.LINE]))
# a few strands loose over her shoulders: each a line of light hair with its dark under it
STRANDS = [[(43.0, 124.0), (40.0, 129.0), (38.0, 135.0), (38.6, 141.0)], [(46.0, 131.0), (44.0, 137.0), (44.6, 143.0)],
           [(100.0, 103.0), (103.0, 108.0), (105.0, 114.0), (104.4, 120.0)]]


def poke(sc, text, only=None, pal=None):
    """only: a family of materials (a light typed for hair never lands on skin or cloth)"""
    fam = [sc.family.get(m, m) for m in sc.mats]
    for ln in text.strip('\n').split('\n'):
        ln = ln.split('|')[0].strip()
        if not ln:
            continue
        ys, x0, row = ln.split()
        y0, y1 = (int(v) for v in ys.split('-')) if '-' in ys else (int(ys), int(ys))        # 'y0-y1': the row on each
        x0 = int(x0)
        for y in range(y0, y1 + 1):
            for i, ch in enumerate(row):
                if ch == '~':
                    sc.over_on[y, x0 + i] = False                    # take what was typed here away again
                elif ch != '-' and (only is None or (sc.mat[y, x0 + i] >= 0 and fam[sc.mat[y, x0 + i]] == only)):
                    sc.over[y, x0 + i] = L.rgb((pal or LET)[ch])
                    sc.over_on[y, x0 + i] = True


def inner_strip(a, w):
    """a strip of width w along the inside of an upper arm (the side toward her body), in the pose's px"""
    (sx, sy), (ex, ey) = a['S'], a['E']
    La = math.hypot(ex - sx, ey - sy)
    ax, ay = (ex - sx) / La, (ey - sy) / La
    ox, oy = ay * a['out'], -ax * a['out']                     # the arm's outside
    r0, r1, r2 = a['r'][:3]
    ts = (0.14, 0.3, 0.5, 0.7, 0.86)
    rs = [r0 * 0.94, (r0 + r1) / 2, r1 * 0.98, (r1 + r2) / 2, r2]
    edge = [(sx + ax * t * La - ox * r, sy + ay * t * La - oy * r) for t, r in zip(ts, rs)]
    inner = [(sx + ax * t * La - ox * (r - w), sy + ay * t * La - oy * (r - w)) for t, r in zip(ts, rs)]
    return edge + inner[::-1]


def flat(sc, P, face='neutral', strands=True):
    """THE HAND PASS (the name is the first stage's): her glasses, her eyes, brows, nose and mouth typed; the faint line
    her glasses throw on her cheeks; a few loose strands"""
    for q in STRANDS if strands else ():
        m = Image.new('1', (CW, CH), 0)
        ImageDraw.Draw(m).line(q, fill=1, width=1)
        m = np.array(m, dtype=bool)
        sc.paint(L.shift(m, 1, 1) & (sc.mat == sc.mats.index('skin')), SK[2])
        sc.paint(m, HAIR[3])
    poke(sc, LIGHTS, only='hair')
    poke(sc, TOP_HAND, only='top')
    poke(sc, TOP_HAND, only='dress', pal=DRESS_LET)          # the same folds, in her dress's own tones
    poke(sc, ARMS_HAND, only='skin')
    poke(sc, NECK_HAND, only='skin')
    # her top's near edge: ONE clean dark line, black against the black top. The sliver of her own side that the cloth
    # left free (one pixel here and there: a beaded brown line) is not drawn at all
    cloth = [sc.mats.index(m) for m in ('top', 'dress')]
    skin = sc.mats.index('skin')
    for y in range(146, CH):
        xs = np.nonzero(np.isin(sc.mat[y], cloth) & (sc.owner[y] >= 0))[0]
        if not len(xs):
            continue
        x = int(xs.min())
        k = x - 1
        while k >= 0 and sc.owner[y, k] >= 0 and sc.mat[y, k] == skin:
            k -= 1
        if x - 1 - k <= 3:
            sc.owner[y, k + 1:x], sc.over_on[y, k + 1:x] = -1, False
        sc.over[y, x], sc.over_on[y, x] = L.rgb(L.LINE), True
    before = sc.over_on.copy()
    poke(sc, GLASSES)
    gon = sc.over_on & ~before
    sc.shade(L.shift(gon, 0, 1) & ~gon, 1, on=['face'])
    poke(sc, FACE_HAND)
    if face != 'neutral':
        poke(sc, FACES[face])


def sheet(out, refs=(), wear='top'):
    os.makedirs(out, exist_ok=True)
    sc = build(wear=wear)
    im = sc.render()
    im.save(os.path.join(out, 'lit_1x.png'))
    im.resize((CW * 4, CH * 4), Image.NEAREST).save(os.path.join(out, 'lit_4x.png'))
    names = ['lit_1x.png', 'lit_4x.png']
    if refs:
        tiles = [im.resize((CW * 4, CH * 4), Image.NEAREST)]
        for p in refs:
            r = Image.open(p).convert('RGBA')
            r = r.crop(r.getbbox())
            g = Image.new('RGBA', r.size, L.GROUND)
            g.alpha_composite(r)
            tiles.append(g.convert('RGB').resize((r.width * 4, r.height * 4), Image.NEAREST))
        Hh = max(x.height for x in tiles)
        sh = Image.new('RGB', (sum(x.width for x in tiles) + 16 * (len(tiles) + 1), Hh + 32), L.GROUND)
        x = 16
        for tl in tiles:
            sh.paste(tl, (x, 16 + Hh - tl.height))
            x += tl.width + 16
        sh.save(os.path.join(out, 'lit_beside_refs.png'))
        names.append('lit_beside_refs.png')
    print('wrote', out, names)


def rgba(wear='top', face='neutral'):
    """the bust as the game gets it: the ground clear"""
    sc = build(wear=wear, face=face)
    a = np.array(sc.render().convert('RGBA'))
    a[(sc.owner < 0) & ~sc.over_on, 3] = 0
    return a


MOON = 0.75                             # at night she takes this much of the game's moon grade (her figure takes all of it)


def moon(a):
    """her bust at night: cooler and darker with her walking figure's own moon colours (three quarters of the game's
    moon grade); the lit sides of her top's folds are lifted a little so that two folds survive the dark"""
    import bust as B
    n = B.night(a).astype(float)
    out = a.astype(float) + (n - a.astype(float)) * MOON
    lit = np.all(a[..., :3] == np.array(L.rgb(RAMPS['top'][3])), axis=-1)
    out[lit, :3] += (14.0, 15.0, 24.0)
    out[..., 3] = a[..., 3]
    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def faces(wear='top'):
    """the six faces side by side, as the game takes them: one sheet of six cells of 128 x 200, the ground clear"""
    sh = np.zeros((CH, CW * len(MOODS), 4), np.uint8)
    for i, m in enumerate(MOODS):
        sh[:, i * CW:(i + 1) * CW] = rgba(wear, m)
    return sh


def judge(out, a=None, pid='mae', name=None, line=None, head=(26, 28, 110, 128)):
    """the critic's folder, made to be read cold: no labels, no names; today's portrait goes in unnamed (piece_x). The
    talk box on the game's own frames (kept beside the folder): by day under half of that scene's light, and at night
    on the same frame under the moon grade"""
    import bust as B
    import bust_f as BF
    os.makedirs(out, exist_ok=True)
    a = rgba() if a is None else a
    name, line = name or BF.NAME[pid], line or BF.CHAT_LINE['neutral']
    save = lambda im, n: im.save(os.path.join(out, n))
    dark = (16, 18, 30, 255)
    for k in (1, 3):
        save(B.row([B.up(a, k, B.SHEET)], ['']), 'bust_%dx.png' % k)
        save(B.row([B.up(moon(a), k, dark)], [''], ground=dark), 'bust_night_%dx.png' % k)
        save(B.row([B.up(B.today(pid, 'neutral'), k, B.SHEET)], ['']), 'piece_x_%dx.png' % k)
    x0, y0, x1, y1 = head
    save(B.row([B.up(a[y0:y1, x0:x1], 6, B.SHEET)], ['']), 'face_6x.png')
    save(B.row([B.up(B.grey(a), 3, B.SHEET)], ['']), 'bust_grey_3x.png')
    src = os.path.join(os.path.dirname(os.path.abspath(out)), B.STILLS)
    for n, (still, v) in sorted(B.stills(src).items()):
        dpr = v.get('dpr', 1)
        args = ([q * dpr for q in v['box']], v['su'] * dpr, name, line)
        kw = dict(fs=v.get('fs', 18), ns=v.get('ns', 15), pad=tuple(v.get('pad', (14, 12))))
        day = B.lit(a, tuple(v['light'])) if v.get('light') else a
        save(B.chat_box(still, *args, day, BF.CHAT_SCALE[n] * dpr, **kw), 'chat_%s_day.png' % n)
        frame = Image.fromarray(B.night(np.array(still.convert('RGBA'))))
        save(B.chat_box(frame, *args, moon(a), BF.CHAT_SCALE[n] * dpr, **kw), 'chat_%s_night.png' % n)
    print('wrote', out, sorted(os.listdir(out)))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'sheet':
        sheet(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) > 2 and sys.argv[1] == 'judge':
        judge(sys.argv[2])
    else:
        print(__doc__)
