#!/usr/bin/env python3
"""bust_dunn.py: Sheriff Dunn's talk-box bust. The law: "I'll write it up. Eventually."

The same man as his walking figure (spr/v3/people/dunn.png): a brown campaign hat with a gold badge, brown hair going
grey at the ears, a heavy brown moustache, olive-green eyes, a khaki uniform shirt, a brown tie, a gold star, and his
arms folded on his belly. His notebook sticks out of the breast pocket with a pencil. In mourning: the same man and the
same arms, a black coat, a black hat, the star dull.

  python3 bust_dunn.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline, oval  # noqa: E402

PID, NAME = 'dunn', 'Sheriff Dunn'
SAYS = '\u201cI\u2019ll write it up. Eventually.\u201d'
RAMPS = {
    'skin': ['#5f332d', '#96574a', '#c08268', '#dfa684', '#f2c79d', '#ffe2b8'],
    'flush': ['#5f2b28', '#96493f', '#c0705a', '#dd9374', '#efb48e', '#fdd3ab'],
    'hair': ['#1f1314', '#38231f', '#543629', '#755036', '#98704d', '#bf986f'],
    'grey': ['#2f2828', '#504644', '#756a66', '#9b918b', '#beb5ad', '#dcd5cc'],
    'hat': ['#29150f', '#49291d', '#6b442e', '#8c6343', '#ae8860', '#d3b48c'],
    'khaki': ['#372617', '#5d482e', '#846f4a', '#a79265', '#c5b487', '#e2d7b0'],
    'tie': ['#22110e', '#41261c', '#633e2d', '#83583e', '#a57955'],
    'gold': ['#5c3a16', '#a06c24', '#d3a03c', '#f4d169', '#fff3bd'],
    'paper': ['#6d6350', '#a2977c', '#cfc5a6', '#efe7cc', '#fffaea'],
    'belt': ['#1f1210', '#39231c', '#573729', '#77503b', '#99705a'],
}
MID = {'skin': 3.6, 'flush': 3.6, 'hair': 2.5, 'grey': 2.6, 'hat': 2.7, 'khaki': 2.9, 'tie': 2.3, 'gold': 2.6, 'paper': 2.8, 'belt': 2.2}
GAIN = {'skin': 3.2, 'flush': 3.2, 'hair': 4.6, 'grey': 4.6, 'hat': 4.6, 'khaki': 4.4, 'tie': 4.0, 'gold': 4.6, 'paper': 3.0, 'belt': 3.6}
INNER = {'skin': '#4b2723'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'hat': _B, 'khaki': ['#111017', '#1d1c25', '#2d2c37', '#40404d', '#595967', '#7b7c8c'], 'tie': _B[:5], 'gold': ['#33291f', '#5c4b35', '#87734f', '#b09c6e', '#d6c79a'], 'belt': _B[:5]}
SK0 = '#6e3d33'
PAL = {'b': '#2f1b17', 'k': '#17160c', 'i': '#3a371c', 'j': '#7d7c40', 'J': '#b9b878', 'w': '#dcd9ce', 'W': '#ffffff', 'q': '#a9a79f',
       '0': '#5f332d', '1': '#96574a', '2': '#c08268', '3': '#dfa684', '4': '#f2c79d', '5': '#ffe2b8', 'm': '#4c1f1e', 'l': '#a4594d', 'L': '#c67c68', 't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = [(47, 90), (37, 96), (27, 101), (17, 107), (14, 118), (18, 132), (22, 146), (21, 162), (19, 178), (20, 206), (20, 206),
         (103, 206), (103, 206), (105, 178), (103, 162), (102, 146), (106, 132), (109, 118), (107, 106), (97, 100), (88, 95), (78, 90)]
CROWN = both([(64, 10), (60, 8.6), (55.4, 5.4), (49, 7.6), (44.6, 14.4), (43.2, 24), (43.8, 33), (52, 36.4), (64, 37.4)])
BRIM = both([(64, 34.6), (45, 33), (30, 30.4), (20.4, 25.6), (18.6, 29.6), (27, 37), (43, 42), (64, 43.6)])
H = dict(face=[(64, 34), (53, 35), (46, 39), (45, 50), (44.6, 60), (45.4, 71), (49.4, 80.4), (56.6, 87), (64, 89)],
         skull=[(64, 25.6), (56, 26.4), (49, 30), (44.2, 36.6), (42.8, 45.6), (44.2, 55.6), (51, 62.6), (64, 64.6)],
         ear=[(46.4, 51), (42.6, 49), (39.2, 51), (38.4, 56), (40, 62), (43, 65.6), (46.4, 64.6)],
         ey=57, ex=48, chin=89, lid='open', my=81, mw=6.8, smile=0.4,
         nose=dict(top=51, base=72, bridge=2.8, wing=6.4, ball=4.8, tip=1.0, red=True),
         brow=dict(pts=[(60.4, 49.8), (54.4, 47), (46.4, 50)], w=(1.7, 2.3, 0.4), mat='hair', light=(0.4, 0.3, 0.6), far=(0.4, 0.3, 0.3)),
         stache=dict(pts=[(65.8, 73.6), (57.4, 75), (48.4, 82)], w=(2.6, 4.6, 0.4), mat='hair', light=(0.45, 0.2, 1.1), far=(0.35, 0.2, 0.5)),
         flush=[(46, 64), (52, 63), (57.4, 65.6), (55.6, 72), (47, 71.6)],
         marks=[([(51.4, 63), (54.6, 64.2), (58, 63)], (2, 1, 2), None), ([(47.4, 57.6), (45.8, 56.6)], (1,), None), ([(59, 86), (64, 85), (64, 85)], (2, 2), None)],
         torso=TORSO, neck=[(62, 78), (50.6, 78), (50, 96), (55, 104), (62, 106)], at_body=(2, 0),
         arms=[[([(22.6, 113.6), (17.6, 127), (13.4, 141), (13.2, 153)], (11.2, 11.6, 11.2, 11)), ([(13.4, 154), (26, 161), (46, 160), (66, 155), (84, 149)], (11, 11, 10, 9, 7.6))],
               [([(102.4, 113.6), (107.6, 127), (111.4, 142), (111.6, 156)], (10.6, 11, 11, 10.8)), ([(111, 157), (96, 166), (76, 168.4), (54, 167), (36, 162)], (10.8, 10.4, 9.6, 9, 8.4))]],
         hands=[[(82, 142), (92, 138), (103, 143), (108, 150), (100, 157), (84, 157)], [(34, 156), (26, 155), (22, 160), (26, 167), (35, 169)]])


def body(f, mourn):
    k = f.ramps['khaki']
    f.form('torso', spline(TORSO), 'khaki', k=0.64)
    f.plane('torso', [(92, 110), (110, 112), (106, 206), (88, 206), (94, 170), (92, 140)], -0.8, 3)
    f.glow('torso', (42, 126), 13, 16, 0.6, rot=20)
    f.fold('torso', [(24, 128), (31, 134), (42, 135)], w=6, d=1.5, lip=0.8, ends=(0.05, 0.7))
    f.fold('torso', [(103, 126), (96, 133), (86, 135)], w=6, d=1.5, lip=0.6, side=-1, ends=(0.05, 0.7))
    f.fold('torso', [(22, 186), (36, 182), (54, 184)], w=6, d=1.3, lip=0.8, ends=(0.05, 0.7))
    f.fold('torso', [(103, 186), (88, 181), (74, 184)], w=6, d=1.3, lip=0.7, side=-1, ends=(0.05, 0.7))
    f.form('neck', spline([(49, 78), (75, 78), (78, 98), (62, 106), (46, 98)]), 'skin', k=0.5, lower=1.0)
    # the front band of the shirt, the tie over it
    f.fold('torso', [(70.4, 104), (71, 140), (70.4, 206)], w=3, d=1.3, lip=0.7, side=-1, ends=(0.01, 0.01))
    f.form('tie', spline([(60.4, 104), (68, 104), (69.4, 112), (72, 130), (73, 150), (66, 160), (58.6, 150), (59, 130), (60, 112)]), 'tie', k=0.6, cast=((1, 1, 1.3), (2, 2, 0.8)), cast_on='torso')
    f.fold('tie', [(66, 112), (64, 130), (64.6, 154)], w=5, d=1.1, lip=0.8, side=-1, ends=(0.1, 0.1))
    f.form('knot', spline([(59, 98.6), (69.6, 98.6), (68.4, 106), (64.4, 108.6), (60.4, 106)]), 'tie', k=0.9, cast=((0, 1, 1.4),), cast_on='tie')
    for n, q, low in (('colN', [(47, 88), (47, 88), (43.6, 93), (47, 104), (55, 113), (55, 113), (63.4, 101), (63.4, 101), (54, 97)], 0), ('colF', [(79.6, 88), (79.6, 88), (83, 93), (80.6, 103), (74, 112), (74, 112), (65.4, 101), (65.4, 101), (74, 97)], 0.5)):
        f.form(n, spline(q), 'khaki', k=0.55, lower=low, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'tie', 'neck', 'knot'])
    # breast pockets: flaps with a button; his notebook and a pencil stick out of the near one
    f.form('note', spline([(33, 116), (33, 116), (44.4, 117.4), (44.4, 117.4), (43.6, 130), (43.6, 130), (32.6, 128), (32.6, 128)]), 'paper', k=0.25, cast=((1, 1, 1.2),), cast_on='torso')
    f.ink([(34, 118.4), (43.6, 119.6)], f.ramps['paper'][1], on='note', straight=True)
    f.form('pencil', tube([(47.4, 113.6), (46.4, 128)], (1.7, 1.7), cap=False), 'gold', k=0.9, cast=((1, 1, 1.0),), cast_on='torso')
    f.px('113 45 lll\n114 45 lll', {'l': '#c25947'}, on='pencil')
    f.form('pockN', spline([(29.4, 122.4), (29.4, 122.4), (50, 125), (50, 125), (49.4, 146), (49.4, 146), (31, 144), (31, 144)]), 'khaki', k=0.3, body=[spline(TORSO)], cast=((1, 1, 1.0),), cast_on='torso')
    f.form('flapN', spline([(28.8, 122), (28.8, 122), (50.4, 124.6), (50.4, 124.6), (50, 129.6), (50, 129.6), (39.4, 133), (39.4, 133), (29.4, 127.4), (29.4, 127.4)]), 'khaki', k=0.3, body=[spline(TORSO)], cast=((0, 1, 1.3), (1, 2, 0.7)), cast_on='pockN')
    f.form('btN', oval((39.6, 129), 1.7, 1.7), 'gold', k=1.0, lower=0.3)
    f.form('flapF', spline([(79, 124.4), (79, 124.4), (97.6, 122), (97.6, 122), (97, 127.4), (97, 127.4), (88.6, 132.4), (88.6, 132.4), (79.4, 129.4), (79.4, 129.4)]), 'khaki', k=0.3, lower=0.5, body=[spline(TORSO)], cast=((0, 1, 1.3), (1, 2, 0.7)), cast_on='torso')
    f.form('btF', oval((88.6, 128.4), 1.7, 1.7), 'gold', k=1.0, lower=0.6)
    # his star
    c = (87.4, 113.4)
    star = [(c[0] + r * math.sin(math.radians(36 * i + 4)), c[1] - r * math.cos(math.radians(36 * i + 4))) for i, r in enumerate((7, 3.3) * 5)]
    f.form('star', star, 'gold', k=0.8, cast=((1, 1, 1.4),), cast_on='torso')
    f.form('starc', oval(c, 2.3, 2.3), 'gold', k=1.0, inner=RAMPS['gold'][1] if not mourn else None)
    f.px('109 85 5\n110 85 5', {'5': f.ramps['gold'][4]}, on='star')
    f.form('belt', tube([(19, 194), (40, 198.6), (62, 200), (84, 198.6), (104, 194)], (4, 4, 4, 4, 4), cap=False), 'belt', k=0.6, clip='torso', cast=((0, -1, 0.8),), cast_on='torso')


def arms(f):
    """folded on his belly: the far forearm goes under, the near one lies over it, its hand on his far sleeve"""
    kh = f.ramps['khaki']
    on = ['torso', 'tie', 'pockN', 'flapN', 'flapF']
    f.form('armF', tube([(102.4, 113.6), (107.6, 127), (111.4, 142), (111.6, 156)], (10.6, 11, 11, 10.8)), 'khaki', group='armF', lower=0.4, cast=((-1, 1, 1.0),), cast_on=on)
    f.fold('armF', [(97, 123), (104, 130), (115, 133)], w=6, d=1.5, lip=0.7, ends=(0.1, 0.7))
    f.form('lowF', tube([(111, 157), (96, 166), (76, 168.4), (54, 167), (36, 162)], (10.8, 10.4, 9.6, 9, 8.4)), 'khaki', group='armF', lower=0.7, cast=((0, 2, 1.5), (0, 5, 0.9)), cast_on=on + ['belt'])
    f.fold('lowF', [(103, 153), (107, 162), (105, 173)], w=6, d=1.7, lip=0.8, side=1, ends=(0.05, 0.4))
    f.fold('lowF', [(96, 158), (92, 167), (86, 176)], w=6, d=1.2, lip=0.7, side=1, ends=(0.1, 0.5))
    f.form('armN', tube([(22.6, 113.6), (17.6, 127), (13.4, 141), (13.2, 153)], (11.2, 11.6, 11.2, 11)), 'khaki', group='armN', cast=((2, 1, 1.0),), cast_on=on + ['lowF', 'note'])
    f.fold('armN', [(28, 123), (20, 130), (8, 132)], w=6, d=1.5, lip=0.8, side=-1, ends=(0.1, 0.7))
    f.form('lowN', tube([(13.4, 154), (26, 161), (46, 160), (66, 155), (80, 150.4)], (11, 11, 10, 9, 7.8)), 'khaki', group='armN', cast=((0, 2, 1.6), (0, 5, 0.9)), cast_on=on + ['lowF', 'belt'])
    f.fold('armN', [(24.6, 143), (17, 147), (5, 145)], w=6, d=1.8, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.fold('armN', [(25, 145), (17, 153), (5, 156)], w=6, d=1.7, lip=0.9, side=-1, ends=(0.05, 0.6))
    f.fold('armN', [(27, 148), (27, 158), (21, 168)], w=6, d=1.6, lip=0.9, side=-1, ends=(0.05, 0.5))
    f.fold('lowN', [(43, 151), (45, 160), (41, 169)], w=6, d=1.2, lip=0.8, side=-1, ends=(0.1, 0.5))
    f.form('cuffN', tube([(74.6, 152.4), (82.6, 149.6)], (8.4, 8), cap=False), 'khaki', cast=((1, 1, 1.2),), cast_on=on + ['lowF', 'armF'])
    f.form('cbtn', oval((77.6, 156), 1.5, 1.5), 'gold', k=1.0, lower=0.4)
    # the near hand on his far sleeve: its back, four fingers of their own lengths, the thumb up
    c = dict(cast=((1, 1, 1.4), (1, 3, 0.8)), cast_on=on + ['armF', 'lowF', 'hand'])
    f.form('hand', spline([(82, 142.4), (88, 140.4), (94.6, 141), (99, 145), (98.6, 151.6), (94, 156.4), (87, 157.4), (82.6, 156.6)]), 'skin', k=0.7, group='hand', **c)
    for i, (p, w) in enumerate((([(92, 154.6), (98.6, 155.6), (104, 158.8)], (2.4, 2.4, 1.8)), ([(94.4, 151), (102, 151.4), (108.4, 154.6)], (2.7, 2.7, 2.0)),
                                ([(94.6, 147), (103, 146.4), (110, 149.4)], (2.7, 2.8, 2.1)), ([(93.4, 143.4), (101, 142), (107.4, 144)], (2.6, 2.7, 2.0)))):
        f.form('hand.f%d' % i, tube(p, w), 'skin', k=0.95, group='hf%d' % i, inner=SK0, **c)
    f.form('hand.th', tube([(85.6, 143.6), (90, 138.4), (95.4, 134.8)], (2.8, 2.7, 2.1)), 'skin', k=0.95, group='hth', inner=SK0, **c)
    f.melt([(82, 139), (95.4, 142), (95.4, 158), (82, 158)])
    f.px('142 98 55\n146 99 55\n151 98 55\n135 93 5', PAL, on='hand')
    f.melt([(12, 97), (46, 97), (40, 120), (12, 120)])
    f.melt([(88, 97), (114, 97), (114, 119), (92, 119)])
    # shoulder straps
    f.form('epN', tube([(41, 98), (31, 102), (21.6, 107.6)], (3, 3.3, 3.6)), 'khaki', k=0.5, cast=((0, 1, 1.2), (1, 2, 0.6)), cast_on=['torso', 'armN'])
    f.form('ebN', oval((38, 99.6), 1.5, 1.5), 'gold', k=1.0, lower=0.2)
    f.form('epF', tube([(86, 98), (95.4, 101.6), (103.6, 107)], (2.8, 3.1, 3.4)), 'khaki', k=0.5, lower=0.5, cast=((0, 1, 1.2), (1, 2, 0.6)), cast_on=['torso', 'armF'])


def head(f, face):
    f.form('nape', spline(both([(64, 38), (46, 37), (41, 46), (40.6, 58), (45, 70), (64, 72)])), 'hair', k=0.5, lower=0.8, group='hr')
    F.bare(f, H, face, skull=False, cast_on=['nape', 'neck', 'colN', 'colF', 'knot', 'tie'])
    F.eyes(f, H, face, PAL)
    F.marks(f, H, face, RAMPS['skin'])
    F.mouth(f, H, face, PAL)
    F.stache(f, H, face)
    F.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    F.brows(f, H, face)
    for n, p, w, m, li in (('hF', [(83.4, 38), (87, 45), (86, 53.4)], (2.8, 3.6, 0), 'hair', (0.35, 0.16, 0.4)), ('hN', [(44.6, 38), (41, 45), (42, 54)], (2.8, 3.6, 0), 'hair', (0.4, 0.2, 1.0)),
                           ('hF2', [(80.8, 39), (82.8, 47), (81.6, 55)], (2.2, 2.7, 0), 'grey', None), ('hN2', [(47.2, 39), (45.2, 47), (46.4, 56)], (2.2, 2.7, 0), 'grey', (0.4, 0.2, 0.7))):
        f.lock(n, p, w, m, light=li, lower=0.4 if 'F' in n else 0.2 if m == 'grey' else 0, cast=((1, 1, 1.0),), cast_on=['earN', 'earF', 'face', 'hN', 'hF'])


def hat(f):
    f.sq = (36, 0.86)
    h = f.ramps['hat']
    f.form('brim', spline(BRIM), 'hat', k=0.6, cast=((0, 1, 1.6), (0, 3, 1.3), (1, 5, 0.9)), cast_on=['face', 'earN', 'earF', 'nape', 'hN', 'hN2', 'hF', 'hF2', 'browN', 'browF', 'nose'])
    f.ink([(21.6, 31.6), (31.6, 36.4), (45.6, 40), (64, 41.4), (83, 40), (99, 36)], [h[3], h[4], h[4], h[4], h[3], h[2], h[1]], on='brim')
    f.fold('brim', [(25, 30), (42, 35.4), (64, 37), (86, 35.4), (103, 30)], w=3.6, d=1.2, lip=0.4, side=-1, ends=(0.1, 0.1))
    f.form('crown', spline(CROWN), 'hat', k=0.75, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='brim')
    # the four dents of the peak
    f.fold('crown', [(58.4, 7.6), (56.4, 14), (55.4, 23)], w=6, d=1.8, lip=1.0, side=-1, ends=(0.1, 0.5))
    f.fold('crown', [(69.6, 7.6), (71.6, 14), (72.6, 23)], w=6, d=1.6, lip=0.9, side=1, ends=(0.1, 0.5))
    f.fold('crown', [(47, 12), (47.4, 19), (49, 26)], w=4, d=1.0, lip=0.7, side=-1, ends=(0.2, 0.5))
    f.form('band', spline(both([(64, 30.6), (52, 29.6), (42.8, 26.6), (42.8, 26.6), (42.8, 32.6), (42.8, 32.6), (52, 36), (64, 37)])), 'tie', k=0.4, body=[spline(CROWN)], cast=((0, 1, 1.2),), cast_on='brim')
    f.form('badge', spline([(59.4, 28), (64, 26.4), (68.6, 28), (68.4, 33), (64, 37), (59.6, 33)]), 'gold', k=0.8, cast=((1, 1, 1.4),), cast_on=['band', 'crown', 'brim'])
    f.px('29 62 5\n30 62 5', {'5': f.ramps['gold'][4]}, on='badge')


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    f.at = (2, 0)
    body(f, mourn)
    arms(f)
    f.at = (0, 0)
    head(f, face)
    f.at = (0, -1 + F.ride(face))
    hat(f)
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         37      33 to 36.5
eyes, both alike, width x height     11 x 5  8 to 12 x 4 to 6
iris width                           5       5 to 6
chin to the top of his hat           84      72 under a hat (Hale); his crown is tall
mouth width                          13      12 to 14
shoulders, deltoid to deltoid        97      96 to 100
shoulders with sleeves               120     105 to 121
upper arm, sleeve                    23      22 to 25"""
WHO = 'A stout, easy-going man of about fifty-five: the sheriff. He tried to leave this valley four times. He writes everything up, eventually.'
HEADBOX = (16, 2, 112, 122)

if __name__ == '__main__':
    M.cli(globals())
