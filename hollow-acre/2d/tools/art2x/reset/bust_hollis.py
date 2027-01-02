#!/usr/bin/env python3
"""bust_hollis.py: Hollis Pruitt's talk-box bust. The mechanic on Route 9: broad, gruff, kind. "It's the car."

The same man as his walking figure (spr/v3/people/hollis.png): an oxblood cap with a peak, a full dark brown beard going
grey at the ears, blue-green eyes, a red kerchief, a grey checked work shirt, brown canvas dungarees. One hand in his
pocket, elbow out; the other holds his big spanner up against his shoulder. In mourning: black, no spanner, arms down.

  python3 bust_hollis.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_trim as T  # noqa: E402
import bust_hands as N  # noqa: E402
import bust_fists as K  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import tube, spline, oval  # noqa: E402

PID, NAME = 'hollis', 'Hollis Pruitt'
SAYS = '\u201cBring your car round. I\u2019ll look at her for nothing. It\u2019ll be the car.\u201d'
RAMPS = {
    'skin': ['#5f332d', '#96574a', '#c08268', '#dfa684', '#f2c79d', '#ffe2b8'],
    'flush': ['#5f2b28', '#96493f', '#c0705a', '#dd9374', '#efb48e', '#fdd3ab'],
    'hair': ['#1c1113', '#33201d', '#4e3126', '#6d4631', '#926646', '#bb8f66'],
    'grey': ['#2a2325', '#463b39', '#665955', '#8b7f79', '#b0a69e', '#d2cac0'],
    'cap': ['#2b1014', '#4c1f22', '#6f302e', '#914539', '#b1624b', '#d28d6c'],
    'shirt': ['#2b2933', '#484853', '#6a6e78', '#8c939b', '#b1b7b9', '#d5d8d5'],
    'canvas': ['#2b1b1a', '#483229', '#69503d', '#8b6e53', '#ab8f6f', '#ccb491'],
    'scarf': ['#451320', '#6f212c', '#9c3937', '#c25947', '#de8262', '#f5b48c'],
    'steel': ['#1f222c', '#424a58', '#717b88', '#a4adb5', '#d5dada', '#fcfdfb'],
    'linen': ['#8a8794', '#b4b1ba', '#d6d3d6', '#ece7e0', '#fbf6ea'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
}
MID = {'skin': 3.6, 'flush': 3.6, 'hair': 2.5, 'grey': 1.8, 'cap': 2.7, 'shirt': 3.0, 'canvas': 2.7, 'scarf': 2.7, 'steel': 2.8, 'brass': 2.6, 'linen': 3.0}
GAIN = {'skin': 3.2, 'flush': 3.2, 'hair': 4.6, 'grey': 4.6, 'cap': 4.6, 'shirt': 4.2, 'canvas': 4.2, 'scarf': 4.8, 'steel': 5.0, 'brass': 4.0, 'linen': 3.0}
INNER = {'skin': '#4b2723', 'hair': '#23130f'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'shirt': ['#101016', '#1b1b23', '#292933', '#373742', '#484854', '#5d5d6a'], 'scarf': ['#101016', '#1b1b23', '#292933', '#373742', '#484854', '#5d5d6a']}
MATT = {'shirt': (0.5, 0.2), 'canvas': (0.6, 0.3), 'hair': (1.6, 0.6), 'cap': (1.3, 0.6), 'scarf': (1.3, 0.6)}
SK0 = '#6e3d33'
PAL = {'b': '#2b1816', 'k': '#101a20', 'i': '#1f4a5c', 'j': '#4d92a4', 'J': '#93cbd0', 'w': '#f0ebe0', 'W': '#ffffff', 'q': '#a9a79f',
       '0': '#5f332d', '1': '#96574a', '2': '#c08268', '3': '#dfa684', '4': '#f2c79d', '5': '#ffe2b8', 'm': '#4c1f1e', 'l': '#a4594d', 'L': '#c67c68', 't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = [(46, 85), (36, 90.6), (26, 94.4), (15.4, 100.6), (12, 112), (17, 130), (21, 146), (23, 164), (22, 184), (22, 206), (22, 206),
         (102, 206), (102, 206), (102, 184), (102, 164), (104, 146), (107, 130), (110, 116), (109, 100.6), (98, 94), (87, 90.4), (78, 85)]
BIB = [(40, 119), (40, 119), (62, 121), (84, 117), (84, 117), (87, 136), (92, 150), (103, 158), (103, 158), (103, 208), (103, 208), (20, 208), (20, 208), (21, 160), (21, 160), (33, 151), (38, 137)]
CAP = both([(64, 5), (54, 6.2), (45.6, 11.6), (40.4, 20.4), (39, 30), (41, 35), (52, 37.4), (64, 38)])
PEAK = both([(64, 33), (53, 34), (44.6, 37.4), (40, 43), (39.4, 48), (43, 49.6), (52, 46.4), (64, 45.4)])
STANCE = dict(lean=-2.0, slope=2.4, sway=-1.4, turn=-1.0)
H = dict(typed=True, brows=dict(T.BROWS, worried=(-3.6, 0.2, 3.8, -0.6)), face=[(64, 31), (52, 32), (44.2, 37), (42.6, 48), (42.8, 60), (44, 70), (47, 79.6), (54, 86.6), (60, 88.4), (64, 88.6)],
         skull=[(64, 22), (54, 23), (46, 27.6), (41.6, 35), (40.6, 44.4), (42.4, 54.4), (50, 61.4), (64, 63.4)],
         ear=[(44.6, 47.6), (41.4, 46), (38, 47.6), (37, 52), (38.4, 57.6), (41, 61), (43.6, 60)], earin=-1.6,
         ey=52, ex=47, chin=87, lid='open', peak=1.4, my=76, mw=6.6, smile=0.4,
         nose=dict(top=46, base=66, bridge=3.1, wing=6.6, ball=4.8, tip=0.8, red=True),
         brow=dict(pts=[(59.6, 45.8), (53, 43), (44.4, 46.8)], w=(1.9, 3.0, 0.6), mat='hair', light=(0.4, 0.3, 0.6), far=(0.4, 0.3, 0.3), lower=0.4),
         stache=dict(pts=[(65.6, 68.4), (57, 70), (47.4, 76.6)], w=(2.2, 4.2, 0.4), mat='hair', light=(0.45, 0.2, 1.0), far=(0.35, 0.2, 0.6)),
         flush=[(46, 59), (52, 58), (57.4, 61), (56, 67), (46, 66)],
         marks=[([(46.4, 52), (44.6, 50.8)], (1,), None), ([(46.4, 55.4), (44.6, 56.6)], (1,), None), ([(50, 58), (53.6, 59), (57, 58)], (2,), None), ([(56, 37.6), (64, 36.8)], (2,), None), ([(62, 43), (62.4, 46)], (2,), None)],
         mouths0='broad', mouths='beard8', build=1.08, play=1.1, torso=TORSO, neck=[(64, 76), (48.6, 76), (47.6, 90), (54, 98), (64, 100)], at_body=(2, 0),
         arms=[[([(22.4, 112), (17.6, 126), (13.8, 140), (13.4, 152)], (11.2, 11.4, 11, 10.6)), ([(13.4, 152), (17.6, 162), (24, 171), (30, 178)], (10.6, 10.2, 8.8, 7.4))],
               [([(102.6, 111), (108, 126), (112.4, 143), (113, 159)], (10.6, 10.8, 10.8, 10.4)), ([(113, 159), (105, 157), (95, 152), (85.6, 146.4)], (10.4, 10.2, 9, 7.6))]],
         hands=[[(29, 174), (36, 171), (45, 176), (48, 186), (41, 194), (33, 191)], [(86, 151), (90, 140), (80, 130), (68, 131), (64, 140), (70, 149), (80, 153)]])
# turned to the left of the picture: on the far side the beard ends at the cheek's outline, on the near side it runs up past the jaw to the hair before his ear
T.mouths(G, 'beard8', 'bearded', 'beard')
BEARD = [(46, 47), (43.6, 56), (42, 66), (42, 77), (45, 86.6), (50, 93), (53, 98), (53, 98), (57.4, 96), (61, 103), (61, 103), (65.8, 98.6), (70.6, 101.6), (70.6, 101.6), (74.4, 96), (81, 92.4), (86, 85.6), (88.6, 77),
         (88.4, 66), (85.4, 59), (84.4, 50), (84, 43), (80.4, 43), (79.8, 52), (79.4, 60), (75.6, 66), (70, 69.6), (62, 70.4), (53, 68.6), (48.6, 64), (47.4, 56)]
A, C = (0.33, -0.944), (73.0, 141.0)                          # his spanner: the way it points, the middle of his grip
B = (0.944, 0.33)


def on_axis(o, q):
    return C[0] + A[0] * o + B[0] * q, C[1] + A[1] * o + B[1] * q


def body(f, mourn):
    cv = f.ramps['canvas']
    f.form('torso', spline(TORSO), 'shirt', k=0.58)
    if not mourn:
        f.weft('torso', [(63, 84), (62, 120), (62, 200)], 9, 1.7, 0.8)
    f.creases('torso', [([(24, 122), (31, 129), (40, 131)], (2.6, 1.8, 0), 1.2), ([(102, 122), (95, 129), (87, 130)], (2.4, 1.6, 0), 1.1)])
    if mourn:
        return coat(f)
    f.form('bib', spline(BIB), 'canvas', k=0.6, body=[spline(TORSO)], clip='torso', cast=((0, -1, 0.8),), cast_on='torso')
    f.plane('bib', [(90, 140), (104, 150), (104, 208), (90, 208), (95, 170)], -0.8, 3)
    f.creases('bib', [([(24, 160), (36, 167), (50, 167)], (2.6, 1.8, 0), 1.2), ([(101, 164), (90, 171), (78, 170)], (2.4, 1.6, 0), 1.0), ([(84, 124), (80, 134), (82, 146)], (1.6, 1.4, 0), 0.8), ([(44, 126), (46, 142), (56, 156)], (1.6, 2.0, 0), 1.0), ([(48, 124), (50, 140), (60, 154)], (0, 1.8, 0), -0.7), ([(92, 140), (84, 158), (66, 165)], (1.8, 1.6, 0), 1.0)])
    # the hem of the bib, its pocket, their stitching
    f.ink([(41.4, 122.4), (62, 124.4), (83.4, 120.4)], cv[1], on='bib')
    f.form('pock', spline([(50, 131), (50, 131), (63, 132), (75.6, 130), (75.6, 130), (77, 150), (77, 150), (64, 153), (51, 151.6), (51, 151.6)]), 'canvas', k=0.6, body=[spline(TORSO)], cast=((1, 1, 1.0),), cast_on='bib')
    f.ink([(51.6, 134.4), (63, 135.4), (75, 133.4)], cv[1], on='pock')
    for n in range(8):                                       # stitches: short, light, with gaps
        t = n / 8
        f.ink([(52 + 23 * t, 137 + 1.2 * (1 - (2 * t - 1) ** 2) - 1.4 * t), (53.4 + 23 * t, 137 + 1.2 * (1 - (2 * t - 1) ** 2) - 1.4 * t)], cv[4], on='pock', straight=True)
    for sx, tx, low, n in ((44.4, 38.6, 0, 'N'), (80, 85.6, 0.7, 'F')):
        f.form('str' + n, tube([(tx + (tx - sx) * 0.24, 88), ((sx + tx) / 2 + (tx - sx) * 0.12, 106), (sx, 124)], (3.6, 3.7, 3.7), cap=False), 'canvas', k=0.5, lower=low, cast=((1, 1, 1.0),), cast_on='torso')
        f.form('buck' + n, spline([(sx - 4.2, 117.6), (sx - 4.2, 117.6), (sx + 4.2, 117.4), (sx + 4.2, 117.4), (sx + 4, 123.6), (sx + 4, 123.6), (sx - 4, 123.8), (sx - 4, 123.8)]), 'brass', k=0.5, lower=low, cast=((1, 1, 1.0),), cast_on=['bib', 'torso', 'str' + n])
        f.form('hole' + n, spline([(sx - 2, 119.4), (sx - 2, 119.4), (sx + 2, 119.2), (sx + 2, 119.2), (sx + 2, 121.8), (sx + 2, 121.8), (sx - 2, 122), (sx - 2, 122)]), 'canvas', k=0.2, lower=1.4, group='buck' + n)


def coat(f):
    """the black clothes: a double-breasted jacket buttoned to the chest, a black neckerchief, a white collar"""
    c, B = f.ramps['shirt'], [spline(TORSO)]
    f.form('lin', spline([(52, 90), (76, 90), (72, 108), (64, 120), (56, 108)]), 'linen', k=0.3, clip='torso')
    f.form('frF', spline([(78, 86), (78, 86), (100, 96), (110, 110), (106, 140), (102, 206), (102, 206), (54, 206), (54, 206), (54, 124), (54, 124), (66, 116), (74, 104)]), 'shirt', k=0.5, lower=0.3, body=B, clip=['torso', 'lin'], group='torso', cast=((-1, 1, 1.2),), cast_on='lin')
    f.form('frN', spline([(47, 86), (47, 86), (28, 96), (14, 108), (18, 140), (22, 206), (22, 206), (74, 206), (74, 206), (73, 124), (73, 124), (62, 116), (52, 102)]), 'shirt', k=0.5, body=B, clip=['torso', 'lin', 'frF'], group='torso', cast=((1, 1, 1.3), (2, 2, 0.8)), cast_on=['lin', 'frF'])
    f.creases('frN', [([(72, 136), (58, 141), (44, 140)], (2.0, 1.6, 0), 1.0), ([(72, 160), (56, 166), (38, 164)], (2.2, 1.8, 0), 1.1), ([(24, 124), (33, 131), (44, 131)], (2.4, 1.6, 0), 1.1), ([(26, 186), (40, 180), (58, 181)], (2.2, 1.6, 0), 1.0)])
    f.ink([(72.4, 123), (73.2, 160), (73.4, 199)], c[0], on=['frN', 'frF'])
    for n, q, low in (('F', [(79, 84), (79, 84), (90, 90), (95, 98), (89, 104), (92, 109), (71, 124), (71, 124), (72, 106)], 0.3), ('N', [(45, 84), (45, 84), (34, 91), (29, 99), (36, 105), (33, 110), (60, 124.6), (60, 124.6), (54, 106)], -0.25)):
        f.form('lap' + n, spline(q), 'shirt', k=0.5, lower=low, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['frN', 'frF', 'lin', 'torso'])
    for x, y in ((49, 136), (67, 135), (49.6, 156), (68, 155), (50, 176), (69, 175)):
        f.form('bt%d%d' % (x, y), oval((x, y), 2.1, 2.1), 'grey', k=1.0, lower=-0.6, cast=((1, 1, 1.4),), cast_on=['frN', 'frF'])


TORSO = [(64 + (x - 64) * 1.08, y) for x, y in TORSO]           # a broad man
SN, SF = (17.6, 109.0), (108.0, 108.4)          # straight shoulders


def arm_near(f, mourn, turn):
    SN_ = turn(*SN, 0)
    on = ['torso', 'bib', 'frN', 'frF', 'lapN', 'strN']
    if mourn:
        G.sleeve(f, 'armN', SN_, (15.4, 152), (22, 204), -1, 'shirt', (10.2, 9.4, 8.8, 8.2, 7.2), on=on, k=0.6)
    else:                                                    # his hand is in the slanted pocket of the apron
        G.sleeve(f, 'armN', SN_, (14.6, 149), (33, 182), -1, 'shirt', (10.2, 9.4, 8.8, 8.2, 7.2), on=on, folds=0.9)
        f.weft('armN', [(24, 99), (17, 130), (11.4, 156)], 9, 1.7, 0.7)
        f.form('slant', spline([(22, 184), (22, 184), (34, 181), (47, 176), (54, 172), (54, 172), (57, 178), (58, 208), (58, 208), (20, 208), (20, 208)]), 'canvas', k=0.5, body=[spline(TORSO)], clip=['bib', 'armN'], group='bib', lower=-0.2, cast=((0, -1, 1.6), (0, -2, 0.7)), cast_on=['armN', 'bib'])
        f.ink([(22, 185.4), (34, 182.4), (47, 177.4), (54, 173.4)], f.ramps['canvas'][0], on=['slant', 'armN'])
        f.ink([(22, 188), (34, 185), (47, 180), (55, 176)], f.ramps['canvas'][4], on='slant')
        f.creases('slant', [([(26, 199), (36, 194), (48, 194)], (2.0, 1.5, 0), 1.0), ([(36, 184), (44, 188), (50, 190)], (0, 2.4, 0), -0.8)])
    f.melt([(12, 94), (46, 94), (38, 106), (28, 112), (12, 112)])


def arm_far(f, mourn, turn):
    SF_ = turn(*SF, 0)
    on = ['torso', 'bib', 'frN', 'frF', 'lapF', 'pock', 'strF']
    if mourn:
        G.sleeve(f, 'armF', SF_, (110.8, 158), (88, 185), 1, 'shirt', (10.8, 10.2, 9.8, 9.0, 8), on=on, lower=0.45, k=0.6)
        G.pocket(f, 'armF', [(76, 171), (88, 175.6), (101, 178)], 'shirt', ['frN', 'frF', 'torso'], TORSO)
    else:
        G.sleeve(f, 'armF', SF_, (114.0, 163.0), (88.4, 150.4), 1, 'shirt', (10.8, 10.2, 9.7, 9.0, 7.6), on=on, lower=0.4, folds=0.9, cuff=(6, 'shirt'))
        f.weft('armF', [(101, 99), (108, 126), (113.4, 158)], 9, 1.7, 0.6)
    f.melt([(86, 94), (114, 94), (114, 112), (100, 112), (90, 106)])


def spanner(f):
    """the big spanner, its jaw up past his shoulder; his far fist round the shaft; the forearm comes forward to it"""
    ax = [(-26, 0), (-10, 0), (10, 0), (28, 0)]
    f.form('shaft', tube([on_axis(*p) for p in ax], (2.7, 2.5, 2.6, 3.4), cap=False), 'steel', k=1.0, group='sp', cast=((2, 2, 1.4),), cast_on=['torso', 'bib', 'pock', 'armF', 'strF', 'low'])
    f.form('ring', oval(on_axis(-29.6, 0), 5.8, 5.8), 'steel', k=0.8, group='sp', cast=((2, 2, 1.4),), cast_on=['torso', 'bib', 'pock', 'low'])
    f.form('ringh', oval(on_axis(-29.6, 0), 2.6, 2.6), 'canvas', k=0.2, lower=1.2)
    jaw = [(25, -3.2), (29, -6.6), (35, -8.6), (41, -8.2), (45, -7), (45, -7), (45.6, -3.6), (45.6, -3.6), (39, -3.2), (37, 0), (39, 3.2), (45.6, 3.6), (45.6, 3.6), (45, 7), (45, 7), (41, 8.2), (35, 8.6), (29, 6.6), (25, 3.2)]
    f.form('jaw', spline([on_axis(*p) for p in jaw]), 'steel', k=0.6, group='sp', cast=((2, 2, 1.4),), cast_on=['torso', 'armF'])
    f.fold('shaft', [on_axis(*p) for p in ((-20, 0.4), (0, 0.4), (26, 0.4))], w=2, d=1.2, lip=0.8, side=1, ends=(0.05, 0.05))
    f.glow('jaw', on_axis(33, -4), 3, 3, 1.4)
    on = ['torso', 'bib', 'pock', 'shaft', 'strF', 'armF']
    K.slab(f, 'handF', [(94, 144), (88, 142.4), (82.6, 140.4), (77.4, 141), (74.6, 145), (73, 152), (73.8, 157.6), (80, 159.6), (88, 158.4), (94, 157)], on=on, cut=SK0)
    K.fingers(f, 'handF', [[(79, 157.2), (68.4, 156.8), (65.8, 158)], [(79, 152.9), (68, 152.4), (65.4, 153.8)], [(79.6, 148.6), (69.4, 148), (66.8, 149.4)], [(80, 144.4), (71.4, 143.8), (68.8, 145)]], (2.3, 2.6, 2.3), (0, -1.5), on=on, cut=SK0)
    K.fin(f, 'handF.t', [(87, 145.6), (81.4, 139.6), (76.4, 135.4), (71.6, 133)], (3.3, 3.1, 2.8, 2.3), (0, 0), on=on + ['handF'], cut=SK0, root=4.4)
    G.recuff(f, 'armF')


def kerchief(f):
    f.form('neck', spline([(46, 76), (82, 76), (84, 98), (44, 98)]), 'skin', k=0.5, lower=1.0)
    f.form('kTail', spline([(50, 96), (76, 96), (74, 106), (68, 116), (62.6, 125), (62.6, 125), (56, 115), (51, 105)]), 'scarf', k=0.55, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=['torso', 'bib', 'strN', 'strF'])
    f.fold('kTail', [(56, 97), (58.6, 107), (62.6, 122)], w=5, d=1.5, lip=0.9, side=-1, ends=(0.1, 0.2))
    f.fold('kTail', [(72, 97), (69, 106), (64, 118)], w=4, d=1.3, lip=0.8, side=1, ends=(0.1, 0.3))
    f.form('kBand', spline([(39.6, 84), (46, 91), (56, 96), (66, 97), (78, 92), (86.6, 84), (89, 89), (83, 98), (72, 104), (62, 105.6), (50, 103), (40.6, 96), (37.4, 89)]), 'scarf', k=0.8, cast=((1, 1, 1.4), (1, 3, 0.8)), cast_on=['torso', 'kTail', 'strN', 'strF'])
    f.fold('kBand', [(39, 89), (48, 97), (62, 101)], w=4, d=1.4, lip=0.8, ends=(0.05, 0.4))
    f.fold('kBand', [(66, 103), (78, 98), (87, 88)], w=4, d=1.3, lip=0.7, ends=(0.4, 0.05))


def head(f, face, mourn):
    f.form('nape', spline(both([(64, 34), (47, 32), (42.4, 41), (41.4, 54), (45, 66), (64, 68)])), 'hair', k=0.4, lower=1.8, group='hair')
    f.val[f.where(['neck'])] -= 3.0                             # under his beard and jaw it is dark
    f.head(-18)
    G.bare(f, H, face, skull=mourn, cast_on=['nape', 'kBand', 'kTail', 'neck'])
    f.at = (0, F.drop(face))                                 # one mass, its sideburns thin at the ears, three unequal tips; dark wedges run up between them
    f.mass('beard', [(64 + (x - 64) * (1.09 if y < 66 else 1.05 if y < 76 else 1.0), y) for x, y in BEARD], on=['face', 'kBand', 'neck', 'kTail'])
    f.creases('beard', [([(58, 97), (58.6, 88), (55.6, 78)], (2.2, 1.8, 0), 1.4), ([(67, 99), (69, 90), (73.4, 80)], (2.0, 1.7, 0), 1.3), ([(48.6, 90), (48.6, 80), (46.6, 70)], (1.6, 1.4, 0), 1.0), ([(82, 89), (83.6, 80), (83.6, 70)], (1.8, 1.5, 0), 1.0), ([(85.6, 74), (85.4, 66), (83, 57)], (1.3, 1.2, 0), 0.9),
                        ([(46, 62), (46.4, 73), (50.6, 84)], (0, 2.2, 0), -1.1), ([(60.6, 82), (62, 90), (62.4, 97)], (0, 2.2, 0), -1.0), ([(54.6, 72), (53.4, 79), (54, 86)], (0, 1.8, 0), -0.8), ([(76, 74), (77, 82), (75.4, 90)], (0, 1.6, 0), -0.7), ([(83, 58), (81.6, 66), (79, 72)], (0, 1.4, 0), -0.8)])
    # the beard starts in single hairs on the cheek
    F.pair(f.plane, 'face', [(46, 58), (49, 60), (52, 64), (58, 67.4), (58, 73), (46, 72)], -0.9, 1.3)      # a shade of beard on the cheek before the beard
    f.at = (0, 0)
    G.ear(f, H, 'earO')
    G.features(f, H, face, PAL, RAMPS['skin'])
    G.under(f, H, face, PAL, ['face', 'beard'])
    G.stache(f, H, face)
    G.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    G.brows(f, H, face)
    f.at = (0, 0)
    on = ['earN', 'earF', 'face']
    if mourn:                                                # bareheaded: thick brown hair brushed back from the brow, over the ear
        f.mass('hT', [(43.6, 51), (40.4, 44), (41, 34), (48, 25), (57, 19), (69, 16.4), (81, 19.4), (89.6, 28), (93, 39), (93.4, 50), (91, 58), (91, 58), (90, 49), (86, 45.6), (81.4, 46), (81, 41), (78, 36), (69, 32.6), (59, 32.4), (51.6, 35.4), (48.4, 40.4)], on=on)
        f.creases('hT', [([(54, 33.6), (61, 26), (72, 22.4), (81, 24)], (2.0, 1.6, 1.0, 0), 1.2), ([(66, 32), (75, 28.6), (84, 33), (88, 42)], (2.0, 1.6, 1.1, 0), 1.2), ([(77, 35), (83.6, 38), (88, 48)], (1.8, 1.4, 0), 1.2), ([(48, 38), (49, 30), (56, 23.4)], (1.6, 1.3, 0), 1.1),
                         ([(58, 30.6), (66, 24.6), (77, 25)], (0, 1.7, 0), -1.1), ([(70, 31), (79, 31.4), (86, 40)], (0, 1.6, 0), -1.0), ([(53, 24.6), (62, 19.6), (72, 18.6)], (0, 1.8, 0), -1.2)])
    else:
        f.mass('hF', [(81, 32), (89.6, 32), (92.6, 40), (93, 50), (91, 58), (91, 58), (90, 50), (87, 45.6), (83, 46), (80.6, 41)], lower=0.3, on=on)
        f.creases('hF', [([(83, 34), (87.4, 41), (89, 52)], (1.3, 1.3, 0), 1.0), ([(88, 35), (90, 42), (90, 50)], (0, 1.3, 0), -0.8)])


CAP = [(39.4, 37.6), (35, 32), (34.6, 25), (40, 19), (50, 14.6), (62, 12.6), (75, 13.6), (86, 18), (92.4, 24), (92, 30.4), (88, 36), (77, 38), (64, 38.6), (51, 39)]
PEAK = [(40, 36.4), (52, 37.6), (64, 38), (76, 37.4), (87, 35.4), (89, 39), (84.4, 43.4), (75, 45.4), (62, 46), (49, 46.4), (40.4, 45), (36.6, 41.4)]


def cap(f):
    """a brick red cap in one piece: the crown lies over the root of its peak"""
    c = f.ramps['cap']
    hd = ['hN', 'hF', 'earN', 'earF', 'nape']
    f.form('peak', spline(G.wide(PEAK, 1.04)), 'cap', k=0.5, lower=0.7, cast=((0, 1, 1.2), (0, 2, 0.8)), cast_on=['face', 'nose', 'browN', 'browF'] + hd)
    f.ink([(40, 44), (50, 45), (62, 44.6), (75, 44), (84, 42)], [c[2], c[3], c[4], c[3], c[3], c[2]], on='peak')
    f.form('cap', spline(G.wide(CAP, 1.04)), 'cap', k=0.45, group='cap', cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak'] + hd)
    f.creases('cap', [([(62, 13), (54, 20), (50, 31)], (0.5, 1.3, 0), 1.0), ([(65, 13), (76, 19), (81, 30)], (0.5, 1.3, 0), 1.0), ([(38, 35.6), (47, 30.6), (58, 32)], (2.4, 1.8, 0), 1.2), ([(90, 33), (81, 28.6), (71, 31)], (2.2, 1.6, 0), 1.1), ([(48, 38), (60, 34.6), (74, 36.6)], (0.8, 1.3, 0), 1.0),
                      ([(55, 16), (45, 20.4), (39.4, 27)], (0, 2.6, 0), -1.1), ([(68, 14), (65, 20), (62, 27)], (0, 2.0, 0), -0.8)])


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    if mourn:
        f.night()
    f.cloth = 'pull'
    f.matt = dict(MATT, **({'shirt': (0.5, 0.2)} if mourn else {}))
    f.at, f.slope, f.sway = (2, 0), STANCE['slope'], STANCE['sway']                # the shoulder with the spanner hangs lower, his chest stands over the other leg
    f.crisp, f.rough = ('shirt', 'canvas', 'scarf'), 1.0
    turn = f.chest(TORSO, -23)
    body(f, mourn)
    f.build = None
    arm_near(f, mourn, turn)                                 # the arm on the left is the far one: he stands turned to the left of the picture
    arm_far(f, mourn, turn)
    f.build = turn
    kerchief(f)
    f.build = None
    if not mourn:
        spanner(f)
    f.at, f.slope, f.lean = (0, 0), 0.0, STANCE['lean']
    head(f, face, mourn)
    f.dye('neck', [(36, 66), (96, 66), (96, 104), (36, 104)], 'hair')      # the bit of neck beside his beard lies in the beard's shade, no raw red
    T.jaw(f, ('neck',), over=1.6)
    if not mourn:
        f.at = (0, -3 + G.RIDE.get(face, 0))
        cap(f)
        f.at = (0, 0)
    f.lean = 0.0
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         37      33 to 36.5
eyes, both alike, width x height     11 x 5  8 to 12 x 4 to 6
iris width                           5       5 to 6
chin to the top of his cap           81      62 to 75 to the crown
mouth width                          14      12 to 14
shoulders, deltoid to deltoid        98      96 to 100
shoulders with sleeves               121     105 to 121 (one elbow out)
upper arm, sleeve                    22      22 to 25"""
WHO = 'A broad, bearded man of about fifty, gruff and kind: the mechanic on the main road. He says little, and he means all of it.'
HEADBOX = (28, 0, 106, 128)

if __name__ == '__main__':
    M.cli(globals())
