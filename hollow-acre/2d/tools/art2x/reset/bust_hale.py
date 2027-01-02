#!/usr/bin/env python3
"""Pastor Hale's bust for the talk box: THE DRAWING FIRST (his shapes in curves, bust_sketch's own tools), then THE LIT
FORMS (bust_lit: every shape a volume, lit from the upper left, on his own ramps). No pixel is typed by hand yet.

He is seventy: warm, dry, kind eyes. The same man as his walking figure (the newest one): a low round-crowned black
parson's hat with a flat wide brim and no band, white hair in soft puffs at both temples, thin dark glasses, blue eyes, a
white band collar in a black frock coat, a red-brown Bible with a pale cross held in front of him (his own near arm
bends to it; the hand is under the book, below the picture's edge).

TWO RULES FROM THE START (LESSONS, the top of the portraits' block):
  1  his head is sized against his shoulders from the measured table of the reference's men, never by eye: a face of
     35-36 px of skin at the eyes on shoulders of about 105 with their sleeves; chin to crown about 70; a near eye 11 px
     wide and 5 tall (a man's eye is half as tall as a woman's there), a neck of 19 in a loose collar
  2  every shape is a volume the light can turn: the hat a dome on a disc, the head an egg with a nose (a ridge and a
     ball), a cheekbone, a hollow cheek, jowls and bags under the eyes (his age lies in these planes, not in lines), the
     neck and the sleeves cylinders, the chest a barrel, the lapels and the book slabs. On black cloth the light follows
     the folds from the shoulder, the armpit, the elbow and the buttons, and a cold rim runs down the lit side, so the
     coat is not a hole

  python3 bust_hale.py sheet <folder> [reference bust png ...]     # sketch and lit forms at 4x and 1x; beside
                                                                   # reference busts at one scale when paths are given
  python3 bust_hale.py measures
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
from bust_sketch import Canvas, Place, spline, curve, oval, rrect, limb, GROUND, LINE  # noqa: E402
from bust_lit import mound, ridge  # noqa: E402

CW, CH = 128, 200
KEY = '#ff00ff'

# ---- his ramps, dark to light, and the one flat colour of each for the sketch ----------------------------------------------
RAMPS = {
    'skin': ['#8f5346', '#b9775f', '#d59b84', '#efc5ab', '#fbdcc6', '#fff0e2'],
    'silver': ['#5d6272', '#8a90a0', '#b4b9c4', '#d6dade', '#f2f3f3', '#ffffff'],
    'coat': ['#0e0d13', '#17151d', '#211f29', '#2d2b37', '#3d3c4b', '#5c6078'],      # the last: the cold rim
    'hat': ['#0c0b10', '#15131a', '#1d1b24', '#292731', '#383744', '#565a70'],
    'linen': ['#8f93a3', '#b9bcc8', '#d9dadf', '#f1eee6', '#ffffff'],
    'book': ['#3a1612', '#56231c', '#743224', '#8f4630', '#ab5f40'],
    'page': ['#b3a587', '#d2c4a4', '#e8dcc0', '#f6eeda'],
}
INNER = {'skin': '#8f5346', 'silver': '#5d6272', 'coat': '#08070b', 'hat': '#08070b', 'linen': '#8f93a3',
         'book': '#2a0f0d', 'page': '#8a7c62'}
THR = {
    'skin': [-0.30, 0.06, 0.36, 0.76, 0.93],
    'silver': [-0.25, 0.10, 0.42, 0.74, 0.90],
    'coat': [-0.25, 0.22, 0.64, 0.72, 0.775],
    'hat': [-0.25, 0.22, 0.58, 0.70, 0.80],
    'linen': [-0.1, 0.25, 0.5, 0.86],
    'book': [-0.1, 0.3, 0.72, 0.9],
    'page': [0.0, 0.4, 0.8],
}
FLAT = {m: r[min(3, len(r) - 2)] for m, r in RAMPS.items()}
FLAT.update(coat='#211f29', hat='#1d1b24', book='#743224')
BROW = '#70747f'
WHITE, IRIS0, IRIS1, IRIS2 = '#e9ece6', '#27304a', '#6f8fb4', '#b4cde4'
FRAME = '#17141c'
LID = '#5a3a34'
SKIN_D, SKIN_S = '#b9775f', '#d59b84'
LIP, LIP_L, LIP_D = '#b8776a', '#d49a8a', '#7a4038'
CROSS = '#efe6d0'

# ---- his head, typed in its own px (three-quarter, he looks to the picture's right; the pivot is the top of his neck) ------
PIVOT = (62.0, 86.0)
TILT = -4.0                             # his head leans a little to his near shoulder
DOWN = 6.0                              # the whole figure sits this much lower in the cell than it is typed
AT = (62.5, 86.0 + DOWN)
HEAD = 1.1                              # beside two of the reference's men the head as typed was a size too small on
                                        # his shoulders: a tenth larger about the top of his neck
BODY_X = 0.93                           # and his shoulders in by a fourteenth
RISE = 6.0                              # his body this much higher under the same head: no long thin neck
FACE = [(79.0, 34.0), (80.4, 44.0), (79.3, 50.0), (80.5, 56.0), (79.6, 63.0), (77.4, 71.0), (74.0, 78.4), (69.4, 83.4),
        (64.6, 84.6), (60.0, 83.2), (53.4, 79.6), (47.8, 73.6), (44.8, 66.0), (43.7, 58.0), (43.2, 48.0), (43.6, 38.0),
        (45.4, 30.0), (55.0, 25.0), (68.0, 24.0), (76.4, 28.0)]
EAR = [(43.6, 49.6), (40.6, 48.6), (37.8, 50.6), (36.8, 54.6), (37.6, 59.4), (39.6, 63.4), (42.4, 65.4), (44.6, 64.0),
       (44.6, 57.0)]
EYE_N = dict(upper=[(62.2, 52.9), (60.4, 51.0), (57.6, 50.2), (54.6, 50.6), (52.0, 52.4)],
             lower=[(52.0, 52.4), (54.4, 53.9), (57.4, 54.4), (60.2, 54.1), (62.2, 52.9)], iris=(57.0, 52.3), r=2.6)
EYE_F = dict(upper=[(69.8, 52.9), (71.2, 51.1), (73.4, 50.3), (75.6, 50.7), (77.3, 52.4)],
             lower=[(77.3, 52.4), (75.6, 53.9), (73.4, 54.3), (71.4, 54.0), (69.8, 52.9)], iris=(73.3, 52.3), r=2.4)
LENS_N, LENS_F = ((57.0, 52.6), 7.4, 5.2), ((74.0, 52.6), 5.2, 5.0)
# the hat: a low round crown on a flat wide brim, no band
BRIM = ((61.0, 31.0), 39.0, 5.6)
CROWN = [(39.4, 29.6), (39.0, 20.0), (40.4, 11.0), (45.0, 6.6), (54.0, 5.2), (66.0, 5.0), (76.0, 6.2), (81.6, 10.2),
         (83.8, 19.0), (84.0, 27.0), (83.6, 29.6), (83.6, 29.6), (76.0, 32.6), (61.5, 33.8), (47.0, 32.6), (39.4, 29.6),
         (39.4, 29.6)]
HAIR_B = [(39.6, 31.0), (46.0, 30.0), (46.4, 44.0), (44.8, 56.0), (44.8, 64.0), (45.6, 68.6), (43.0, 70.2), (39.0, 67.4),
          (36.0, 60.0), (34.2, 50.0), (35.2, 40.0)]
HAIR_T = [(41.6, 31.0), (50.4, 31.0), (51.4, 37.0), (50.0, 42.6), (48.4, 47.6), (47.4, 52.0), (45.8, 55.6), (43.0, 53.6),
          (40.4, 49.6), (38.6, 44.0), (38.8, 37.0)]
HAIR_F = [(78.6, 31.6), (82.8, 32.0), (84.6, 38.0), (83.2, 44.6), (80.8, 47.4), (80.2, 40.0)]

# ---- his body, typed before it is drawn in (BODY_X) and lowered (DOWN) -------------------------------------------------------
TORSO = [(47.0, 91.0), (37.0, 97.0), (25.6, 104.8), (16.4, 112.6), (13.0, 120.0), (20.0, 126.0), (26.0, 133.0), (30.6, 142.0),
         (31.0, 160.0), (31.6, 180.0), (32.0, 203.0), (32.0, 203.0), (93.0, 203.0), (93.0, 203.0), (93.4, 182.0),
         (95.0, 162.0), (97.6, 146.0), (101.0, 134.0), (105.0, 124.0), (106.4, 114.0), (99.0, 105.0), (90.0, 98.4),
         (79.6, 92.4), (79.6, 92.4), (73.0, 97.4), (66.2, 99.6), (56.0, 96.8), (47.0, 91.0), (47.0, 91.0)]
ARM_N = dict(S=(21.4, 126.6), E=(15.0, 180.0), W=(35.0, 182.0), r=(11.2, 12.4, 8.4))
ARM_F = dict(S=(105.0, 124.6), E=(116.0, 178.0), W=(112.0, 212.0), r=(10.6, 11.6, 9.0))
BAND = [(49.6, 82.6), (49.6, 82.6), (55.0, 86.6), (61.0, 88.8), (66.4, 89.4), (72.0, 88.2), (77.6, 84.4), (77.6, 84.4),
        (79.6, 92.4), (79.6, 92.4), (73.0, 97.4), (66.2, 99.6), (56.0, 96.8), (47.6, 91.2), (47.6, 91.2)]
SHIRT = [(54.0, 95.6), (66.2, 99.6), (75.0, 96.6), (72.0, 108.0), (69.4, 125.0), (65.0, 110.0)]      # the shirt front in the V
LAPEL_N = [(48.0, 92.4), (48.0, 92.4), (55.0, 97.0), (62.6, 104.0), (69.0, 126.0), (69.0, 126.0), (62.6, 120.0),
           (54.6, 110.0), (47.6, 100.0)]
LAPEL_F = [(79.2, 93.4), (79.2, 93.4), (74.6, 97.6), (71.2, 104.0), (69.6, 126.0), (69.6, 126.0), (74.6, 118.0),
           (79.0, 108.0), (81.4, 99.0)]
FRONT = [(69.3, 126.0), (70.0, 145.0), (70.8, 170.0), (71.4, 203.0)]
BUTTONS = [(71.6, 134.0), (72.4, 152.0), (73.0, 170.0)]
BOOK_Q = [(41.4, 160.4), (67.6, 157.0), (72.8, 200.0), (46.6, 200.0)]
BOOK_SPINE = [(41.4, 160.4), (45.6, 159.9), (50.8, 200.0), (46.6, 200.0)]
BOOK_PAGES = [(41.4, 160.4), (67.6, 157.0), (67.9, 159.6), (41.7, 163.0)]
CUFF = [(33.0, 171.6), (40.4, 170.6), (42.4, 191.6), (34.4, 192.6)]
FINGERS = [(171.8, 6.8), (177.6, 7.2), (182.0, 7.0), (186.2, 6.0)]      # the first a little apart      # each finger: its height on the book's edge, its length
CROSS_Q = [[(57.4, 162.4), (60.0, 162.1), (61.6, 176.0), (59.0, 176.3)], [(53.6, 166.6), (64.0, 165.2), (64.3, 167.6), (53.9, 169.0)]]
# THE COAT, typed as planes in the cell's own px (light from the upper left): (step, outline). Wool: broad and soft, one step
# from its neighbour, every fold a lit side with its shade under it; they start at the armpits and the elbows
PLANES = [
    (3, [(48, 93), (38, 98), (20, 113), (12, 126), (10, 146), (8, 166), (7, 180), (12, 182), (15, 166), (17, 150), (21, 138), (30, 130), (42, 124), (54, 121), (58, 114), (50, 102)]),
    (4, [(48, 94), (34, 102), (19, 115), (13, 125), (12, 140), (14, 141), (17, 129), (24, 119), (36, 110), (48, 104)]),
    (3, [(80, 96), (92, 105), (103, 114), (110, 121), (113, 134), (109, 140), (105, 128), (97, 119), (86, 112), (81, 108)]),
    (4, [(80, 95), (92, 104), (103, 113), (100, 115), (90, 108), (81, 101)]),
    (1, [(83, 128), (90, 138), (91, 150), (90, 203), (82, 203), (83, 170), (80, 146)]),                       # the far side of his body
    (1, [(32, 141), (40, 146), (42, 154), (39, 170), (42, 203), (32, 203), (31, 170)]),                       # the near arm's shade on it
    (3, [(31, 132), (44, 130), (58, 129), (67, 130), (58, 133), (44, 135)]),                                  # from the near armpit
    (1, [(30, 137), (44, 135), (58, 133), (66, 131), (58, 136), (46, 140), (34, 143)]),
    (3, [(34, 144), (46, 146), (60, 151), (66, 156), (54, 153), (42, 151)]),
    (1, [(33, 148), (44, 152), (56, 154), (66, 157), (54, 158), (40, 157)]),
    (3, [(97, 124), (88, 127), (75, 131), (88, 131), (98, 130)]),                                             # from the far armpit
    (1, [(99, 131), (88, 131), (75, 132), (86, 136), (97, 142)]),
    (1, [(25, 140), (31, 146), (32, 172), (27, 170), (24, 156)]),                                             # inside the near sleeve
    (3, [(27, 168), (19, 163), (10, 161), (9, 167), (18, 168)]),                                              # its elbow
    (1, [(31, 172), (20, 169), (10, 168), (9, 172), (18, 175)]),
    (3, [(30, 176), (20, 177), (8, 176), (8, 183), (20, 183)]),
    (1, [(36, 181), (24, 184), (10, 184), (12, 193), (36, 193)]),
    (1, [(97, 140), (102, 146), (106, 168), (105, 203), (98, 203)]),                                          # inside the far one
    (1, [(114, 128), (122, 160), (126, 180), (122, 203), (116, 203), (120, 180), (116, 160), (111, 140)]),      # and its far edge
    (3, [(105, 163), (112, 159), (119, 158), (118, 162), (111, 165)]),
    (1, [(104, 168), (112, 166), (121, 162), (122, 167), (112, 171)]),
    (3, [(106, 171), (113, 173), (121, 178), (119, 183), (111, 178)]),
    (1, [(105, 174), (112, 179), (120, 184), (119, 190), (109, 184)]),
    (0, [(31, 146), (33, 152), (34, 173), (31, 173)]),                                                       # his arm lies against his side
]
FOLDS = []


def B(pts, sx=BODY_X):
    return [(63.0 + (x - 63.0) * sx, y + DOWN - RISE) for x, y in pts]


def N(pts):
    return B(pts, 1.0)


def sleeve(a):
    return [B(limb(a['S'], a['E'], a['r'][0], a['r'][1])), B(limb(a['E'], a['W'], a['r'][1], a['r'][2]))]


def shapes(P):
    """his shapes, back to front: (name, outlines in the cell's px, material)"""
    return [
        ('hairB', [P(spline(HAIR_B))], 'silver'), ('hairF', [P(spline(HAIR_F))], 'silver'),
        ('neck', [N(limb((62.8, 82.0), (63.4, 96.0), 11.6, 11.8))], 'skin'),
        ('torso', [B(spline(TORSO)), B([(26.0, 146.0), (34.0, 146.0), (34.0, 182.0), (26.0, 182.0)])] + sleeve(ARM_F) + sleeve(ARM_N), 'coat'),
        ('shirt', [B(SHIRT)], 'linen'),
        ('band', [N(spline(BAND))], 'linen'),
        ('lapelF', [B(spline(LAPEL_F))], 'coat'), ('lapelN', [B(spline(LAPEL_N))], 'coat'),
        ('cuff', [N(CUFF)], 'linen'),
        ('book', [N(BOOK_Q)], 'book'), ('spine', [N(BOOK_SPINE)], 'book'), ('pages', [N(BOOK_PAGES)], 'page'),
        ('fingers', [N(limb((41.4 + (y - 160.4) * 0.131 - 1.6, y), (41.4 + (y - 160.4) * 0.131 + n, y + 0.5), 2.3, 2.0))
                     for y, n in FINGERS], 'skin'),
        ('ear', [P(spline(EAR))], 'skin'), ('face', [P(spline(FACE))], 'skin'),
        ('hairT', [P(spline(HAIR_T))], 'silver'),
        ('brim', [P(oval(*BRIM))], 'hat'), ('crown', [P(spline(CROWN))], 'hat'),
    ]


def eye(cv, P, e, far=False):
    """a man's eye of seventy: a flat almond half as tall as a woman's; the upper lid a dark brown line, heavier outward,
    with its fold hanging over the outer corner; the lower lid pushed up by a smile; a whole iris with one light"""
    cv.zoom = P.scale
    upper, lower = curve(e['upper']), curve(e['lower'])
    almond = P(upper + lower)
    c, r = e['iris'], e['r']
    rx = r * (0.9 if far else 1.0)

    def inner():
        cv.fill(almond, WHITE)
        cv.fill(P(oval(c, rx, r)), IRIS0)
        cv.fill(P(oval((c[0], c[1] + r * 0.2), rx * 0.78, r * 0.74)), IRIS1)
        cv.fill(P(oval((c[0] + rx * 0.1, c[1] + r * 0.5), rx * 0.5, r * 0.34)), IRIS2)
        cv.fill(P(oval(c, rx * 0.42, r * 0.44)), FRAME)
        cv.fill(P(oval((c[0] - rx * 0.42, c[1] - r * 0.4), r * 0.34, r * 0.34)), '#ffffff')
    cv.inside(almond, inner)
    cv.stroke(P(upper), 0.5, 1.2, LID, wm=1.0)
    d = -1 if far else 1
    i, o = e['upper'][0], e['upper'][-1]
    top = min(p[1] for p in e['upper'])
    cv.stroke(P(curve([(i[0] - 0.6 * d, i[1] - 2.6), ((i[0] + o[0]) / 2, top - 1.5), (o[0] - 0.4 * d, o[1] - 0.9),
                       (o[0] - 2.2 * d, o[1] + 0.9)])), 0.3, 0.3, SKIN_D, wm=0.6)
    cv.zoom = 1.0


def features(cv, P, lines=True):
    """his eyes, brows and mouth; the lines of his face (crow's feet, the folds from his nose, the far edge of his nose):
    few, because his age lies in the planes"""
    eye(cv, P, EYE_N)
    eye(cv, P, EYE_F, far=True)
    cv.zoom = P.scale
    cv.stroke(P(curve([(63.6, 46.6), (60.0, 45.2), (55.6, 45.0), (50.2, 47.4)])), 1.9, 0.8, BROW, wm=2.4)
    cv.stroke(P(curve([(69.4, 46.6), (72.4, 45.3), (75.6, 45.2), (79.4, 47.2)])), 1.8, 0.7, BROW, wm=2.2)
    if lines:
        for a, b in (((51.0, 52.0), (48.6, 50.6)), ((50.8, 53.4), (48.2, 54.0))):
            cv.stroke(P(curve([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 0.2), b])), 0.5, 0.15, SKIN_D)
        cv.stroke(P(curve([(69.4, 49.4), (71.0, 55.0), (73.0, 60.0), (74.3, 63.4), (73.2, 66.0), (70.8, 67.2), (68.0, 66.4)])),
                  0.3, 0.5, SKIN_D, wm=0.7)
        cv.stroke(P(curve([(66.6, 63.2), (65.0, 64.8), (65.4, 66.6), (67.4, 66.9)])), 0.5, 0.4, SKIN_D)
        cv.stroke(P(curve([(65.0, 66.6), (62.6, 69.4), (61.4, 72.6), (61.6, 75.2)])), 0.5, 0.2, SKIN_D, wm=0.6)
        cv.stroke(P(curve([(74.6, 66.8), (76.2, 69.6), (76.6, 72.6)])), 0.4, 0.2, SKIN_D, wm=0.5)
    # his mouth: thin lips, closed, a dry small smile (the near corner up a little more)
    cv.fill(P(spline([(63.6, 72.4), (66.6, 72.0), (69.4, 72.5), (70.6, 72.2), (72.6, 72.0), (75.0, 72.0), (72.6, 73.2),
                      (70.0, 73.5), (66.4, 73.3)])), LIP)
    cv.fill(P(spline([(65.0, 73.6), (68.0, 73.9), (70.4, 74.0), (73.6, 73.4), (72.4, 75.2), (69.8, 75.8), (66.8, 75.3)])), LIP_L)
    cv.stroke(P(curve([(62.8, 72.0), (64.4, 72.9), (68.0, 73.4), (70.4, 73.6), (73.4, 73.1), (75.4, 71.9)])), 0.4, 0.4, LIP_D, wm=0.8)
    cv.stroke(P(curve([(62.8, 72.0), (62.2, 71.2)])), 0.5, 0.2, LIP_D)
    cv.zoom = 1.0


def glasses_lines(P):
    """his glasses: thin dark frames, a little rounded; the top bar a touch heavier; the arm back to his ear"""
    out = [P(rrect(c, hx, hy, 2.2)) for c, hx, hy in (LENS_N, LENS_F)]
    tops = [P([(c[0] - hx + 1.8, c[1] - hy - 0.9), (c[0] + hx - 1.8, c[1] - hy - 0.9)]) for c, hx, hy in (LENS_N, LENS_F)]
    bridge = P(curve([(64.4, 50.8), (66.6, 49.8), (68.8, 50.8)]))
    arm = P(curve([(49.6, 50.6), (46.0, 50.2), (43.2, 50.6)]))
    return out, tops, bridge, arm


def sketch(k=4, view=(0.0, 0.0, 1.0)):
    """THE DRAWING: his shapes flat, one line round each, his features in curves"""
    x0, y0, z = view
    cv = Canvas(CW / z, CH / z, k * z, origin=(x0, y0))
    P = Place(PIVOT, AT, TILT, HEAD)
    for name, polys, mat in shapes(P):
        cv.group([(q, FLAT[mat]) for q in polys])
        if name == 'torso':
            for q, r, h in FOLDS:
                cv.stroke(B(curve(q)), 0.4, 0.4, RAMPS['coat'][4], wm=1.6)
            cv.stroke(B(curve(FRONT)), 0.6, 0.6, LINE)
            for x, y in BUTTONS:
                cv.shape(B(oval((x, y), 1.9, 1.9), 1.0), RAMPS['coat'][4], w=0.5)
        if name == 'pages':
            for q in CROSS_Q:
                cv.fill(N(q), CROSS)
        if name == 'face':
            features(cv, P)
    out, tops, bridge, arm = glasses_lines(P)
    for q in out:
        cv.line(q, FRAME, 0.7, closed=True)
    for q in tops:
        cv.stroke(q, 1.1, 1.1, FRAME)
    cv.stroke(bridge, 0.9, 0.9, FRAME)
    cv.stroke(arm, 0.7, 0.7, FRAME)
    return cv.done()


HAT = [
    (3, [(33, 30), (33, 16), (37, 8), (46, 4), (60, 3), (72, 4), (62, 9), (50, 13), (42, 20), (38, 31)]),
    (4, [(34, 24), (34, 15), (39, 8), (48, 5), (56, 4.6), (48, 9), (41, 14), (37, 25)]),
    (1, [(72, 5), (80, 11), (82, 20), (82, 34), (70, 34), (75, 24), (76, 14)]),
    (0, [(33, 31), (46, 34), (62, 35), (80, 31), (80, 34), (62, 38), (44, 37)]),
]
SILVER = [(4, [(33, 40), (36, 40), (37, 47), (41, 55), (38, 53), (34, 47)]), (4, [(39, 40), (42, 40), (42, 48), (43, 54), (40, 49)]),
          (1, [(36, 39), (39, 39), (39, 48), (43, 58), (39, 53), (37, 47)]), (1, [(43, 39), (46, 39), (45, 47), (45, 53), (43, 49)]),
          (2, [(45, 39), (49, 39), (47, 46), (46, 52)])]
COLLAR = [(1, [(50, 84), (58, 88), (66, 90), (73, 88), (78, 83), (78, 90), (72, 95), (65, 96), (57, 93), (51, 88)]),
          (0, [(52, 85), (58, 89), (66, 91), (73, 88), (77, 85), (76, 89), (71, 93), (64, 94), (57, 91)])]


def planes(sc, name, qs, base=None):
    """typed planes over a form of that name: each outline takes its step (no light is worked out here)"""
    own = sc.owner == sc.ids(name)[0]
    if base is not None:
        sc.step[own] = base
    for st, q in qs:
        sc.step[own & L.mask_of([spline(q)], CW, CH, 1)] = st


# his hand, typed in the cell's px: the back of it comes out of the cuff, the thumb's root goes behind the spine, four fingers
# of their own lengths lie over the cover (knuckle, tip, the half width at both ends)
BACK = [(39.6, 175.0), (42.0, 170.8), (46.0, 168.6), (50.4, 170.0), (51.6, 176.0), (51.4, 183.0), (49.4, 189.0), (44.6, 190.6), (40.4, 189.0)]
FINGER = [((48.6, 171.8), (60.4, 173.0), 2.7, 2.1), ((49.8, 177.0), (63.4, 178.8), 2.8, 2.2), ((49.6, 182.4), (61.6, 184.4), 2.7, 2.1),
          ((48.0, 187.2), (56.6, 189.2), 2.3, 1.8)]


def hand(sc):
    """painted, not lit: a soft back, a light on each knuckle, each finger a top light, a middle and a shade under it"""
    sk, bk = RAMPS['skin'], RAMPS['book']
    put = lambda y, x, c: (sc.over.__setitem__((y, x), L.rgb(c)), sc.over_on.__setitem__((y, x), True))
    back = L.mask_of([spline(BACK)], CW, CH, 1)
    edge = back & ~(L.shift(back, 1, 0) & L.shift(back, -1, 0) & L.shift(back, 0, 1) & L.shift(back, 0, -1))
    for y, x in zip(*np.nonzero(back)):
        t = (y - 169.0) / 21.0 + (x - 44.0) * 0.02
        put(y, x, sk[1] if edge[y, x] and x < 48 else sk[4] if t < 0.3 else sk[3] if t < 0.72 else sk[2])
    for (x0, y0), (x1, y1), w0, w1 in FINGER[::-1]:
        n = int(round(x1 - x0))
        rows = []
        for i in range(-2, n + 2):
            x = int(round(x0)) + i
            t = i / n
            yc = y0 + (y1 - y0) * t
            w = w0 + (w1 - w0) * max(t, 0) + (0.35 if abs(t - 0.5) < 0.09 else 0)
            if i >= n - 1:
                w -= (0.8, 1.5, 9)[i - n + 1]
            top, bot = int(round(yc - w)), int(round(yc + w))
            rows.append((x, i, t, top, bot))
        for x, i, t, top, bot in rows:
            if bot < top or w0 <= 0:
                continue
            for y in range(top, bot + 1):
                f = (y - top) / max(bot - top, 1)
                c = sk[4] if f < 0.38 else sk[3] if f < 0.7 else sk[2]
                if y == bot:
                    c = sk[1] if i > 1 else sk[2]
                put(y, x, c)
            if i > 0:
                put(bot + 1, x, bk[0])
            if abs(t - 0.5) < 0.5 / n:                        # the joint's crease
                put(top + 1, x, sk[2]); put(top + 2, x, sk[2])
        x, i, t, top, bot = rows[n + 1 if len(rows) > n + 1 else -1]
        for k in (-2, -1):
            put(top + 1, rows[n][0] + k + 1, sk[5])           # the nail
        put(top + 1, rows[n][0] + 2, bk[0])
        kx, ky = int(round(x0)), int(round(y0 - w0 + 1))
        put(ky, kx + 1, sk[5]); put(ky + 1, kx + 1, sk[5]); put(ky + 2, kx - 1, sk[2]); put(ky + 3, kx - 1, sk[2])      # its knuckle


def lit(flat=True, face='neutral'):
    """THE LIT FORMS: each shape a volume (bust_lit), back to front"""
    P = Place(PIVOT, AT, TILT, HEAD)
    hp = P.pt
    hs = HEAD
    sc = L.Scene(CW, CH, RAMPS, INNER)
    L.THR.update(THR)
    G = {name: (polys, mat) for name, polys, mat in shapes(P)}

    def add(name, **kw):
        polys, mat = G[name]
        return sc.add(name, polys, mat, **kw)

    def folds(fs):
        return [ridge(B(curve(q)), r, h) for q, r, h in fs]
    add('hairB', k=0.9)
    add('hairF', k=0.9)
    add('neck', k=0.8, bumps=[ridge(N([(60.6, 84.0), (60.2, 96.0)]), 1.6, -0.7, ends=0.1)])       # a looser neck: one soft furrow
    # his chest: a barrel; the cloth is pulled from the shoulders, the armpits and each button; the front edge laps over
    front = [ridge(B([(x - 1.6, y) for x, y in curve(FRONT)]), 2.0, 0.8, ends=0.05)]
    add('torso', k=0.62, bumps=folds(FOLDS) + front, thr=[-0.22, 0.26, 0.64, 0.77, 0.87])
    add('shirt', k=0.2, lower=1)
    planes(sc, 'torso', PLANES, 2)
    bm = add('band', k=0.14, cast=[(1, 2, 1)], cast_on=['torso'])
    from scipy import ndimage
    sc.shade(ndimage.binary_dilation(bm, iterations=2) & ~bm, 1, on=['neck'])
    add('lapelF', k=0.9, cast=[(1, 1, 1)], cast_on=['torso'])
    add('lapelN', k=0.9, cast=[(1, 1, 1), (2, 2, 1)], cast_on=['torso', 'lapelF'])
    for i, (x, y) in enumerate(BUTTONS):
        sc.add('button%d' % i, [B(oval((x, y), 2.0, 2.0), 1.0)], 'coat', k=1.2, bias=0.12, cast=[(1, 1, 1)], cast_on=['torso'])
    add('cuff', k=0.5, cast=[(1, 1, 1)], cast_on=['torso'])
    add('book', k=0.12, cast=[(2, 2, 2), (3, 4, 1)], cast_on=['torso', 'cuff'])
    add('spine', k=0.6, lower=1, group='book')
    add('pages', k=0.2, group='book')
    for q in CROSS_Q:
        sc.paint(L.mask_of([N(q)], CW, CH, 1), CROSS)
    hand(sc)
    # his head: an egg; his age in its planes
    add('ear', k=0.7, bumps=[mound(hp((41.2, 57.0)), 2.2 * hs, 5.0 * hs, -1.4 * hs)])
    fb = [ridge([hp((67.4, 48.6)), hp((68.6, 55.0)), hp((70.2, 61.6))], 2.6 * hs, 1.7 * hs, ends=0.1),      # the bridge
          mound(hp((70.6, 63.6)), 3.1 * hs, 2.8 * hs, 2.2 * hs),                                         # its ball
          mound(hp((66.6, 80.6)), 5.0 * hs, 3.4 * hs, 1.0 * hs)]                                         # his chin
    add('face', k=0.48, bumps=fb, cast=[(1, 3, 2), (2, 6, 1)], cast_on=['neck', 'band', 'torso', 'hairB'])
    one = lambda q: L.mask_of([P(q)], CW, CH, 1)
    sc.shade(one(spline([(68.0, 66.8), (70.8, 67.6), (73.6, 66.6), (72.0, 69.0), (69.2, 69.0)])), 2, on=['face'])      # under his nose
    sc.shade(one(spline([(66.6, 76.6), (69.8, 77.4), (73.0, 76.4), (70.0, 78.4)])), 1, on=['face'])                    # under his lip
    sc.shade(one(spline([(52.6, 56.4), (57.0, 57.4), (61.6, 56.2), (57.0, 58.2)])), 1, on=['face'])                    # the bags
    sc.shade(one(spline([(70.4, 56.2), (73.6, 57.2), (76.8, 56.0), (73.6, 58.0)])), 1, on=['face'])
    add('hairT', k=1.0, cast=[(1, 1, 1)], cast_on=['face', 'ear'])
    add('brim', k=0.35, cast=[(0, 2, 2), (1, 4, 2), (2, 7, 1)], cast_on=['face', 'ear', 'hairT', 'hairB', 'hairF'])
    # more light on the brim's front edge: a line along it, brightest toward the light
    (bx, by), brx, bry = BRIM
    for t0, t1, st in ((95, 165, 5), (20, 95, 4)):
        arc = P([(bx + (brx - 0.6) * math.cos(math.radians(t)), by + (bry - 1.5) * math.sin(math.radians(t))) for t in range(t0, t1 + 1, 3)])
        m = Image.new('1', (CW, CH), 0)
        ImageDraw.Draw(m).line(arc, fill=1, width=1)
        sc.step[np.array(m, dtype=bool) & (sc.owner == sc.ids('brim')[0])] = st
    add('crown', k=0.75, cast=[(1, 1, 1)], cast_on=['brim'],
        bumps=[ridge([hp((50.0, 10.6)), hp((61.0, 9.0)), hp((73.0, 10.6))], 3.4 * hs, -1.1 * hs, ends=0.3)])       # a soft dent
    planes(sc, 'crown', HAT, 2)
    planes(sc, 'hairT', SILVER, 3)
    planes(sc, 'band', COLLAR)                                                          # the chin's shadow
    seam = Image.new('1', (CW, CH), 0)
    ImageDraw.Draw(seam).line(N([(65.5, 90.4), (66.2, 99.0)]), fill=1, width=1)
    sc.paint(np.array(seam, dtype=bool) & bm, INNER['linen'])
    sc.clean()
    if flat:
        before = sc.over_on.copy()
        poke(sc, GLASSES)
        gon = sc.over_on & ~before
        sc.shade(L.shift(gon, 0, 1) & ~gon, 1, on=['face'])
        poke(sc, FACE_HAND)
        if face != 'neutral':
            poke(sc, FACES[face])
        poke(sc, BODY_HAND, only='coat')
    return sc


# ======================================================================================================================
# THE HAND PASS: typed over the lit forms, one row a line: 'y x0 letters'. His head leans four degrees, so his eye line and
# his glasses climb one pixel in fourteen to the right
# ======================================================================================================================
LET = {'U': RAMPS['coat'][5], 'T': RAMPS['coat'][4], 'k': FRAME, 'b': LID, 'd': '#b9775f', 'D': '#8f5346', 'w': '#d9dcd6', 'W': '#ffffff', 'i': IRIS0, 'j': IRIS1,
       'J': IRIS2, 'p': '#e0a898', 'g': BROW, 'G': '#a4a8b2', 'm': LIP_D, 'u': LIP, 'v': LIP_L, '5': '#fff0e2', '4': '#fbdcc6', '3': '#efc5ab', '2': '#d59b84', '1': '#b9775f', 'K': '#4a1e1c', 'r': '#a8584e'}
GLASSES = """
50 49 kkkkkkkkkkkk         | the near frame: heavier and rounder, as on his walking figure; two pixels on top
51 47 kkkkkkkkkkkkkkkk
52-58 46 k
52-58 63 k
59 47 k
59 62 k
60 48 kk
60 60 kk
61 50 kkkkkkkkkk
51 64 kkk                  | the bridge
49 70 kkkkkkk              | the far frame
50 68 kkkkkkkkkkk
51-57 67 k
51-57 79 k
58 68 k
58 78 k
59 69 kk
59 76 kk
60 71 kkkkk
53 43 kkk                  | the arm, back to his ear
54 40 kkk
"""
# His body, typed: the near lapel's lit edge (it has thickness), his knuckles
BODY_HAND = """
100 49 U                   | the near lapel's edge, lit
102 50 U
104 51 UU
106 53 U
108 54 U
110 55 UU
112 57 U
114 58 UU
116 60 U
118 61 UU
120 63 U
122 64 UU
124 66 UU
101 49 U
103 51 U
105 52 U
107 53 UU
109 55 U
111 56 U
113 57 UU
115 59 U
117 60 UU
119 62 U
121 63 UU
123 65 UU
"""
FACE_HAND = """
48 47 gggggggggggggg       | his near brow: a pixel of skin between it and the bar; a few hairs up at its outer end
47 50 gggggggggg
47 46 G
46 47 G
46 45 G
47 68 gggggggggg           | his far brow
46 70 ggggggg
46 78 G
45 79 G
52 51 dddddddd             | his near eye: a fold over the lid that hangs at the outer corner; open and kind
53 49 dbbbbbbbbbb
54 49 bwwikkkiwwd
54 53 W
55 49 dwwijkkjwwp
56 50 dwwjJJjwp
57 52 dddddd
59 51 22222222             | a soft bag under it
53 48 d                    | three wrinkles at its corner
52 47 d
56 48 d
56 47 d
58 48 d
59 47 d
51 69 dddddddd             | his far eye
52 69 bbbbbbbb
52 77 d
53 69 wikkkiwb
53 71 W
54 69 wijkkjwp
55 70 wjJJjw
56 70 dddddd
58 71 2222
54-55 66 4                 | the bridge of his nose, lit
56-57 66 44
58-59 67 44
60-61 68 44
62-63 69 44
64 70 44
57 71 d                    | his nose: its far edge, the tip, the wing
58 71 d
59 72 d
60 72 d
61 72 d
62 73 d
63 73 d
64 74 d
65 74 d
66 74 d
67 73 d
65 71 55
66 68 d
67 67 d
68 68 dDDD
70 64 d                    | one short crease beside the nostril; nothing round his mouth
71 63 2
72 62 2
76 62 m                    | his mouth: thin lips, closed, level, a gentle lift at both ends
77 62 mm
78 64 mmmmmmm
77 71 mmmm
76 75 mm
79 65 uuuuuuu
78 72 uu
81 66 222222               | a soft shade under the lower lip, then his chin by itself
82 67 2222
84 65 4444
85 65 444
"""


_BROWS = "45-49 45 ~~~~~~~~~~~~~~~~~~\n45-48 68 ~~~~~~~~~~~~\n"
_EYES = "52-57 48 ~~~~~~~~~~~~~\n51-56 69 ~~~~~~~~~\n"
_MOUTH = "75-80 61 ~~~~~~~~~~~~~~~~~\n"
FACES = {
    'warm': _EYES + _MOUTH + """
52 51 dddddddd             | his lower lids pushed up; both corners of his mouth lifted
53 49 dbbbbbbbbbb
54 49 bwwijkkjiwwd
54 53 W
55 49 dwwjjJjjwp
56 50 ddddddddd
58 51 2222222
51 69 dddddddd
52 69 bbbbbbbb
53 69 wijkkjwb
53 71 W
54 70 wjJJjw
55 70 ddddddd
57 71 2222
75 61 m
76 62 mm
77 63 mmm
78 65 mmmmmmm
77 71 mmmm
76 75 mm
75 77 m
79 66 uuuuuuu
""",
    'laughing': _BROWS + _EYES + _MOUTH + """
47 47 gggggggggggggg       | brows up, his eyes shut in two arcs, his mouth open on his teeth
46 49 ggggggggggg
45 47 G
46 68 ggggggggggg
45 70 gggggggg
53 53 bbbbb
54 51 bbb---bbb
55 50 bb-------bb
57 51 22222222
52 71 bbbbb
53 70 bb---bb
54 69 b-------b
56 71 22222
75 61 mm
76 62 mmmmmmmmmmmmmmm
77 63 mWWWWWWWWWWWm
78 64 mKwwwwwwwKm
79 64 mKKKKKKKKKm
80 65 mKrrrrrKm
81 67 mmmmmm
75 76 m
""",
    'worried': _BROWS + _EYES + _MOUTH + """
48 47 ggggg                | the inner ends of his brows up; the corners of his mouth down
47 49 gggggggg
46 53 gggggggg
45 57 gggg
45 68 gggg
46 68 ggggggg
47 73 ggggggg
46 47 2222
44 60 2
52 51 dddddddd
53 49 dbbbbbbbbbb
54 49 bwwikkkiwwd
54 53 W
55 49 dwwijkkjwwp
56 50 dwwjJJjwwp
57 51 pppppppp
59 51 22222222
51 69 dddddddd
52 69 bbbbbbbb
53 69 wikkkiwb
53 71 W
54 69 wijkkjwp
55 69 wwjJJjwp
56 70 pppppp
58 71 2222
77 64 mmmmmmmmmm
78 62 mm
78 73 mmm
78 65 uuuuuuu
""",
    'afraid': _BROWS + _EYES + _MOUTH + """
47 47 ggg                  | his brows high, his eyes wide, the iris free of both lids; his mouth a little open
46 48 gggggggggg
45 52 gggggggggg
45 68 ggggggggg
46 74 gggggg
52 50 bbbbbbbbbb
53 49 bwwwwwwwwwwd
54 49 bwwwikiwwwwd
54 53 W
55 49 dwwwkkkwwwp
56 50 wwwikiwwwp
57 51 dddddddd
51 69 bbbbbbbb
52 69 wwwwwwwb
53 69 wwikiwwb
53 71 W
54 69 wwkkkwwp
55 69 wwikiwwp
56 70 dddddd
76 67 mmmmm
77 66 mKKKKKm
78 65 mKKKKKKKm
79 65 mKKKKKKKm
80 66 muuuuum
81 67 mmmmm
""",
    'cold': _BROWS + _EYES + _MOUTH + """
47 47 gggggg               | his brows down on the rim toward his nose, his lids low, a straight mouth
48 48 ggggggggggg
49 53 ggggggggg
48 68 gggggg
47 69 ggggggggggg
46 74 ggggg
44-46 64 1
53 50 dddddddddd
54 49 dbbbbbbbbbb
55 49 bwwikkkiwwd
56 50 wwijkkjwwp
57 51 dddddddd
52 69 dddddddd
53 69 bbbbbbbb
54 69 wikkkiwb
55 69 wijkkjwp
56 70 dddddd
77 63 mmmmmmmmmmmmm
78 65 uuuuuuu
""",
}
MOODS = ('neutral', 'warm', 'laughing', 'worried', 'afraid', 'cold')


def faces():
    """the six faces side by side, as the game takes them: six cells of 128 x 200, the ground clear"""
    return np.concatenate([rgba(m) for m in MOODS], axis=1)


def poke(sc, text, only=None):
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
                elif ch != '-' and (only is None or (sc.mat[y, x0 + i] >= 0 and sc.mats[sc.mat[y, x0 + i]] == only)):
                    sc.over[y, x0 + i] = L.rgb(LET[ch])
                    sc.over_on[y, x0 + i] = True


def rgba(face='neutral'):
    """his bust as the game gets it: the ground clear"""
    sc = lit(face=face)
    a = np.array(sc.render().convert('RGBA'))
    a[(sc.owner < 0) & ~sc.over_on, 3] = 0
    return a


def judge(out):
    """the critic's folder (bust_mae4.judge: read cold, no labels, today's portrait unnamed among the pieces)"""
    import bust_mae4 as M
    M.judge(out, rgba(), 'hale', 'Pastor Hale', '\u201cCome and stand with us. He kept a place for you, and so did we.\u201d',
            head=(24, 2, 104, 102))


def measures():
    """his numbers, read off what is typed (cell px; the head's own at its size, the body's drawn in)"""
    xs = [p[0] for p in spline(FACE) if 50.0 <= p[1] <= 54.0]
    h, b = HEAD, BODY_X
    return {
        'face width, the skin one sees': round((max(xs) - 47.4) * h, 1),
        'near eye, width': round((EYE_N['upper'][0][0] - EYE_N['upper'][-1][0]) * h, 1),
        'far eye, width': round((EYE_F['upper'][-1][0] - EYE_F['upper'][0][0]) * h, 1),
        'eye height with its lid': round((max(p[1] for p in EYE_N['lower']) - min(p[1] for p in EYE_N['upper']) + 0.6) * h, 1),
        'iris width': round(2 * EYE_N['r'] * h, 1),
        'chin to crown (the skull under the hat)': round((84.6 - 19.0) * h, 1),
        'chin to the top of the hat': round((84.6 - 9.4) * h, 1),
        'mouth width': round((75.4 - 62.8) * h, 1),
        'neck width': 19.4,
        'collar width': round(77.6 - 49.6, 1),
        'shoulders with the sleeves': round(((ARM_F['S'][0] + ARM_F['r'][0]) - (ARM_N['S'][0] - ARM_N['r'][0])) * b, 1),
        'brow to nose tip': round((66.4 - 46.0) * h, 1),
        'nose tip to chin': round((84.6 - 66.4) * h, 1),
    }


def beside(first, refs):
    tiles = [first]
    for p in refs:
        r = Image.open(p).convert('RGBA')
        r = r.crop(r.getbbox())
        g = Image.new('RGBA', r.size, GROUND)
        g.alpha_composite(r)
        tiles.append(g.convert('RGB').resize((r.width * 4, r.height * 4), Image.NEAREST))
    H = max(t.height for t in tiles)
    sh = Image.new('RGB', (sum(t.width for t in tiles) + 16 * (len(tiles) + 1), H + 32), GROUND)
    x = 16
    for t in tiles:
        sh.paste(t, (x, 16 + H - t.height))
        x += t.width + 16
    return sh


def sheet(out, refs=()):
    os.makedirs(out, exist_ok=True)
    a = sketch()
    a.save(os.path.join(out, 'hale_sketch.png'))
    a.resize((CW, CH), Image.LANCZOS).save(os.path.join(out, 'hale_sketch_1x.png'))
    sketch(k=4, view=(28.0, 4.0, 2.0)).save(os.path.join(out, 'hale_face.png'))
    im = lit().render()
    im.save(os.path.join(out, 'hale_lit_1x.png'))
    big = im.resize((CW * 4, CH * 4), Image.NEAREST)
    big.save(os.path.join(out, 'hale_lit_4x.png'))
    im.crop((24, 4, 104, 104)).resize((640, 800), Image.NEAREST).save(os.path.join(out, 'hale_lit_head_8x.png'))
    names = ['hale_sketch.png', 'hale_sketch_1x.png', 'hale_face.png', 'hale_lit_1x.png', 'hale_lit_4x.png', 'hale_lit_head_8x.png']
    if refs:
        beside(a, refs).save(os.path.join(out, 'hale_beside_refs.png'))
        beside(big, refs).save(os.path.join(out, 'hale_lit_beside_refs.png'))
        names += ['hale_beside_refs.png', 'hale_lit_beside_refs.png']
    print('wrote', out, names)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'measures'
    if cmd == 'sheet':
        sheet(sys.argv[2], sys.argv[3:])
    elif cmd == 'judge':
        judge(sys.argv[2])
    else:
        for name, v in measures().items():
            print('%-42s %s' % (name, v))
