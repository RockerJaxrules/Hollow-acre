#!/usr/bin/env python3
"""bust_quinn.py: Brother Quinn's talk-box bust. He rings the chapel bell on every hour and has never been far away.

The same man as his walking figure (spr/v3/people/quinn.png): fifty-four, stout, a round lined face, grey hair cut round
with a peak on the forehead, brown eyes, a brown habit coat with a white collar, a small brass cross on a cord, both
hands folded over his belly. In mourning the same in black.

  python3 bust_quinn.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline, oval  # noqa: E402

PID, NAME = 'quinn', 'Brother Quinn'
SAYS = '\u201cI\u2019m fifty-four. I\u2019ve never been anywhere that was more than an hour away.\u201d'
RAMPS = {
    'skin': ['#5f3a30', '#93614b', '#b98465', '#d6a683', '#ebc6a0', '#fae1c1'],
    'flush': ['#5f332d', '#945546', '#bf7761', '#d9967c', '#ebb698', '#f9d6bb'],
    'hair': ['#2b272b', '#443f42', '#635c5c', '#857c79', '#a99f98', '#cfc6bb'],
    'coat': ['#231815', '#3b2923', '#574034', '#755a48', '#957761', '#b9997e'],
    'linen': ['#6d6a76', '#9c99a4', '#c6c3c8', '#ebe6df', '#fffaf1'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
    'cord': ['#2b1a12', '#4c3020', '#6f4a30', '#936645'],
}
MID = {'skin': 3.6, 'flush': 3.6, 'hair': 2.7, 'coat': 2.7, 'linen': 3.0, 'brass': 2.6, 'cord': 1.8}
GAIN = {'skin': 3.2, 'flush': 3.2, 'hair': 4.2, 'coat': 4.4, 'linen': 3.4, 'brass': 4.4, 'cord': 3.0}
INNER = {'skin': '#4d2c24'}
BLACK = {'coat': ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283'], 'cord': ['#111015', '#1d1b22', '#2c2a32', '#403d47']}
SK0 = '#6b4133'
PAL = {'b': '#36211b', 'k': '#1a100b', 'i': '#3d2314', 'j': '#7d4f2a', 'J': '#b9854e', 'w': '#dedad0', 'W': '#ffffff', 'q': '#aba59b',
       '0': '#5f3a30', '1': '#93614b', '2': '#b98465', '3': '#d6a683', '4': '#ebc6a0', '5': '#fae1c1', 'm': '#4f221d', 'l': '#a25f4e', 'L': '#c5806a',
       't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = both([(64, 92), (50, 92), (40, 97.4), (30, 102), (20.6, 108), (17.4, 118), (19.6, 131), (20, 146), (17.4, 160), (16.4, 176), (19, 192), (21, 208), (21, 208)])
H = dict(face=[(64, 38), (53, 38.6), (46, 43), (44.4, 53), (44, 63), (45.4, 73), (50, 82), (57, 88), (64, 89.6)],
         skull=[(64, 26), (55.6, 26.8), (48.4, 30.6), (43.8, 37.6), (42.4, 47), (44, 57), (51, 63), (64, 65)],
         ear=[(45.6, 52), (42, 50.4), (38.8, 52.4), (38, 56.8), (39.4, 62.6), (42.2, 66), (45.6, 65)],
         ey=59, ex=48, chin=89, lid='heavy', my=80, mw=6.6, smile=0.9,
         nose=dict(top=53, base=73, bridge=2.9, wing=6.4, ball=4.8, tip=0.8, red=True),
         brow=dict(pts=[(60.2, 50), (54.4, 48.8), (46.6, 52.2)], w=(1.5, 2.0, 0.4), mat='hair', light=(0.4, 0.3, 0.4), far=None, lower=0.6),
         flush=[(45, 66), (51, 65), (57, 67.6), (55, 74), (46, 73.6)],
         marks=[([(51, 65), (54.6, 66.4), (58.4, 65.2)], (2, 1, 2), None), ([(57.6, 73.6), (54, 77), (53, 81.6)], (2, 1, 1), None), ([(59.6, 86), (64, 85), (64, 85)], (2, 2), None)],
         torso=TORSO, neck=[(64, 80), (53, 80), (52, 96), (57, 103), (64, 105)],
         arms=[[([(25, 116), (18, 130), (13.6, 144), (13.6, 156)], (11.4, 11.6, 11.2, 11)), ([(13.8, 156), (24, 165), (37, 167.6), (49, 165)], (11, 10.8, 9.4, 7.8))],
               [([(103, 116), (110, 130), (114.4, 144), (114.4, 156)], (11, 11.2, 11, 10.8)), ([(114.2, 156), (104, 165), (91, 167.6), (79, 165)], (10.8, 10.6, 9.2, 7.6))]],
         hands=[[(47, 158), (57, 156), (70, 159), (76, 165), (70, 171), (56, 173), (47, 171)], [(80, 158), (72, 157), (64, 160), (66, 168), (74, 172), (81, 171)]])


def body(f, mourn):
    c = f.ramps['coat']
    f.form('torso', spline(TORSO), 'coat', k=0.62)
    f.glow('torso', (50, 150), 26, 26, 0.7)
    f.plane('torso', [(96, 112), (112, 112), (114, 206), (90, 206), (98, 170), (96, 140)], -0.8, 3)
    f.plane('torso', [(14, 184), (42, 191), (64, 192), (88, 191), (114, 184), (114, 208), (14, 208)], -1.0, 2.4)
    for q, s in ((lambda p: p, 1), (mir, -1)):
        f.fold('torso', q([(26, 130), (34, 136), (46, 137)]), w=6, d=1.5, lip=0.8, side=s, ends=(0.05, 0.7))
        f.fold('torso', q([(24, 188), (34, 182), (46, 184)]), w=6, d=1.4, lip=0.8, side=s, ends=(0.05, 0.6))
        f.fold('torso', q([(50, 100), (47, 118), (48, 142)]), w=5, d=1.0, lip=0.7, side=-s, ends=(0.1, 0.5))
    # the front closes on the middle line, cloth buttons
    f.fold('torso', [(66.6, 106), (67, 150), (66.8, 206)], w=3.4, d=1.5, lip=0.9, side=-1, ends=(0.01, 0.01))
    f.ink([(67.2, 106), (67.6, 150), (67.4, 199)], c[0], on='torso')
    for y in (112, 188):
        f.form('b%d' % y, oval((62.6, y), 2, 2), 'coat', k=1.0, cast=((1, 1, 1.2),), cast_on='torso')
    f.form('neck', spline(both(H['neck'])), 'skin', k=0.5, lower=1.0)
    # the stand-up collar with the white band in its gap
    f.form('band', spline(both([(64, 97.6), (54, 95.6), (51.4, 94), (51.4, 94), (52, 100), (52, 100), (57, 104), (64, 105.4)])), 'linen', k=0.4, cast=((0, -1, 0.6),), cast_on='neck')
    for n, q, low in (('N', lambda p: p, 0), ('F', mir, 0.6)):
        f.form('col' + n, spline(q([(50.4, 90), (50.4, 90), (46, 93.4), (45, 99), (49, 105), (58.4, 109.4), (58.4, 109.4), (59.6, 103.4), (59.6, 103.4), (53.4, 98.4)])), 'coat', k=0.6, lower=low, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['torso', 'band', 'neck'])
    # the cross on its cord
    f.ink([(52, 107), (55.4, 120), (61.4, 130.6)], RAMPS['cord'][2] if not mourn else BLACK['cord'][3], on='torso')
    f.ink([(76, 107), (72.6, 120), (65.6, 130.6)], RAMPS['cord'][1] if not mourn else BLACK['cord'][3], on='torso')
    f.form('cross', [(62, 130), (65.6, 130), (65.6, 134), (69.6, 134), (69.6, 137.6), (65.6, 137.6), (65.6, 146), (62, 146), (62, 137.6), (58, 137.6), (58, 134), (62, 134)], 'brass', k=0.8, cast=((1, 1, 1.4), (1, 2, 0.7)), cast_on='torso')
    f.px('135 60 5\n135 63 5\n132 63 5\n140 63 5\n141 63 5', {'5': RAMPS['brass'][4]}, on='cross')


def arms(f):
    on = ['torso', 'cross', 'b188']
    for n, a, low, s, q in (('armF', H['arms'][1], 0.5, 1, mir), ('armN', H['arms'][0], 0, -1, lambda p: p)):
        f.form(n + '.up', tube(*a[0]), 'coat', group=n, lower=low, cast=((-s, 1, 1.0),), cast_on=on)
        f.form(n + '.low', tube(*a[1]), 'coat', group=n, lower=low * 0.6, cast=((-s, 1, 1.4), (0, 4, 0.9)), cast_on=on)
        f.fold(n, q([(30, 125), (23, 132), (10, 135)]), w=6, d=1.5, lip=0.8, side=s, ends=(0.1, 0.7))
        f.fold(n, q([(25.6, 147), (18, 150.4), (5, 148)]), w=6, d=1.8, lip=0.9, side=s, ends=(0.05, 0.6))
        f.fold(n, q([(26, 149), (18, 157), (6, 160)]), w=6, d=1.7, lip=0.9, side=s, ends=(0.05, 0.6))
        f.fold(n, q([(28, 151), (28, 161), (22, 171)]), w=6, d=1.6, lip=0.9, side=s, ends=(0.05, 0.5))
        f.form('cuff' + n[-1], tube(*((q([(44.4, 166.4), (52, 164.2)])), (8.4, 7.8)), cap=False), 'coat', lower=low * 0.6, cast=((-s, 1, 1.2),), cast_on=on)
    f.melt([(12, 98), (48, 98), (42, 123), (12, 123)])
    f.melt([(80, 98), (116, 98), (116, 123), (86, 123)])


def hands(f):
    """folded over his belly: the far hand under, its fingertips seen at the end; the near one over it, the thumbs crossed"""
    on = ['torso', 'cuffN', 'cuffF', 'cross', 'b188', 'armN', 'armF']
    sk = f.ramps['skin']
    c = dict(cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=on)
    f.form('fh', spline([(78, 157), (71, 156), (64, 158), (60, 163), (62, 169.6), (70, 172.4), (78.6, 171.6)]), 'skin', k=0.7, group='fh', lower=0.4, **c)
    for i, (p, w) in enumerate((([(64, 168), (57, 170), (51.4, 171)], (2.5, 2.5, 1.9)), ([(66, 171), (59, 173.4), (53.6, 175)], (2.4, 2.4, 1.8)))):
        f.form('fh.f%d' % i, tube(p, w), 'skin', k=0.9, group='gf%d' % i, inner=SK0, lower=0.4, **c)
    o = dict(cast=((0, 1, 1.8), (1, 2, 1.2), (1, 3, 0.6)), cast_on=on + ['fh', 'nh'])
    f.form('nh', spline([(50, 156.6), (57, 154.4), (65, 155.4), (70, 159), (70, 165), (64, 169), (56, 170.4), (50, 170.6)]), 'skin', k=0.7, group='nh', **o)
    for i, (p, w) in enumerate((([(62, 168), (69, 169.6), (74.6, 172.8)], (2.4, 2.4, 1.8)), ([(65, 165), (73.6, 165.6), (80, 169)], (2.7, 2.7, 2.0)), ([(66, 161.6), (75.6, 161), (82.6, 164)], (2.8, 2.8, 2.1)), ([(65, 158.2), (73.6, 156.8), (80, 158.8)], (2.6, 2.7, 2.0)))):
        f.form('nh.f%d' % i, tube(p, w), 'skin', k=0.95, group='nf%d' % i, inner=SK0, **o)
    f.form('nh.th', tube([(55.4, 157), (60.6, 151.6), (66.6, 150)], (2.9, 2.8, 2.1)), 'skin', k=0.9, group='nth', inner=SK0, **o)
    f.melt([(50, 152), (65.6, 156), (66, 169), (50, 171)])
    f.px('157 68 55\n161 70 55\n165 69 55\n149 65 5', PAL, on='nh')
    f.ink([(53, 160), (55.6, 164)], sk[2], on='nh')


# his grey hair, cut round: from the crown to both sides, a peak in the middle of the forehead
LOCKS = [('b1', [(82, 40), (87, 48), (86.4, 58)], (3, 4, 0), (0.35, 0.16, 0.4)), ('b2', [(46, 40), (41, 48), (41.4, 58.6)], (3, 4, 0), (0.4, 0.2, 0.9)),
         ('l6', [(66, 25), (78, 28), (86, 37), (87.4, 50)], (3.6, 5.6, 5, 0), (0.35, 0.12, 0.6)), ('l1', [(61, 25), (50, 28), (41.8, 37), (40.8, 51)], (3.6, 5.8, 5, 0), (0.42, 0.15, 1.2)),
         ('l5', [(65, 25.6), (74.6, 30.4), (80.4, 38), (80.6, 46.6)], (3.6, 5.2, 4, 0), (0.45, 0.12, 0.7)), ('l2', [(61, 25.6), (53, 30.4), (47.4, 38), (47.8, 47.4)], (3.6, 5.4, 4.2, 0), (0.45, 0.14, 1.2)),
         ('l4', [(65, 26), (70.4, 32), (74, 38), (72.4, 43.6)], (3.4, 4.6, 3.6, 0), (0.5, 0.12, 0.8)), ('l3', [(62, 26), (58, 32), (54, 38), (56.4, 43.8)], (3.6, 4.8, 3.8, 0), (0.5, 0.13, 1.2)),
         ('l7', [(63, 26), (63, 34), (62.4, 40), (64.4, 47)], (3.6, 4.6, 3.6, 0), (0.45, 0.14, 1.1))]


def head(f, face):
    f.form('mass', spline(both([(64, 22.6), (55, 23.4), (47, 27.4), (42, 35.6), (40.6, 47), (43, 57), (52, 60), (64, 60)])), 'hair', k=0.6, lower=0.8, group='mass')
    F.bare(f, H, face, skull=False, cast_on=['neck', 'band', 'colN', 'colF', 'mass'])
    F.features(f, H, face, PAL, RAMPS['skin'])
    F.nose(f, H, RAMPS['skin'])
    F.brows(f, H, face)
    for n, p, w, li in LOCKS:
        f.lock(n, p, w, 'hair', light=li, root=0.5, tip=0.2, lower=0.4 if n in ('b1', 'l6', 'l5') else 0, cast=((0, 1, 1.0), (1, 2, 0.5)), cast_on=['face', 'mass', 'earN', 'earF', 'browN', 'browF'] + [q[0] for q in LOCKS])


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    body(f, mourn)
    arms(f)
    hands(f)
    head(f, face)
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         39      33 to 36.5 (a round, full face)
eyes, both alike, width x height     11 x 4  8 to 12 x 4 to 6 (lids low)
iris width                           5       5 to 6
chin to the crown                    67      62 to 75
mouth width                          13      12 to 14
shoulders, deltoid to deltoid        93      96 to 100
shoulders with sleeves               123     105 to 121 (stout)
upper arm, sleeve                    23      22 to 25"""
WHO = 'A lay brother of fifty-four, stout and slow and kind. He rings the chapel bell on every hour and has never been far from it.'
HEADBOX = (28, 14, 100, 124)

if __name__ == '__main__':
    M.cli(globals())
