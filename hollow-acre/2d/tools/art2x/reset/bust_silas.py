#!/usr/bin/env python3
"""bust_silas.py: Silas Crane's talk-box bust. The sexton: lean, tired, dry, gentle; he digs the graves before anyone dies.

The same man as his walking figure (spr/v3/people/silas.png): a charcoal flat cap, dusty hair over his ears, a sallow
long face with low lids and green eyes, stubble, an amber scarf wound twice with one end hanging, a slate work coat with
a clay-coloured belt. He leans on his spade: both hands on its grip, the far one over the near one. In mourning: black,
a grey scarf, the spade at home, both arms down.

  python3 bust_silas.py sketch <out.png> [two reference busts]    python3 bust_silas.py look <out.png> [k x0 y0 x1 y1]
  python3 bust_silas.py measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_hands as N  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import tube, spline, oval  # noqa: E402

PID, NAME = 'silas', 'Silas Crane'
SAYS = '\u201cMorning! Don\u2019t mind this one. It\u2019s for later.\u201d'
RAMPS = {
    'skin': ['#5c3732', '#94614f', '#b98669', '#d5a988', '#e9c8a6', '#f8e2c4'],
    'stub': ['#4f3631', '#7d5c4e', '#a07a67', '#ba967f', '#cfae94', '#e0c6ab'],
    'stub2': ['#553632', '#895f4f', '#ad8067', '#c89f84', '#dcbb9d', '#ecd4b8'],
    'hair': ['#241a1d', '#3b2e30', '#544843', '#70685f', '#948d84', '#bdb8ae'],
    'cap': ['#1b1a20', '#2a292f', '#3c3b41', '#525156', '#6f6e70', '#96979a'],
    'coat': ['#1d1c29', '#293046', '#3d485e', '#566578', '#768a98', '#a3b7be'],
    'scarf': ['#54290f', '#84501a', '#b17626', '#d99b36', '#f3c15c', '#ffe39a'],
    'belt': ['#2f170f', '#573020', '#7e4d2e', '#a56c42', '#c99364'],
    'wood': ['#38231a', '#5f412b', '#8a6541', '#b18b5b', '#d8ba86'],
    'horn': ['#1f1512', '#46322a', '#7a5f4c', '#b29a80', '#e0d0b8'],
}
MID = {'skin': 3.6, 'stub': 3.6, 'stub2': 3.6, 'hair': 2.5, 'cap': 2.5, 'coat': 2.7, 'scarf': 2.9, 'belt': 2.3, 'wood': 2.5, 'horn': 2.2}
GAIN = {'skin': 3.2, 'stub': 3.2, 'stub2': 3.2, 'hair': 4.4, 'cap': 4.4, 'coat': 4.4, 'scarf': 4.8, 'belt': 3.0, 'wood': 4.0, 'horn': 4.0}
DITH = {'scarf': 0.3}
INNER = {'skin': '#4a2925', 'stub': '#4a2925', 'stub2': '#4a2925'}
BLACK = {'coat': ['#100f15', '#1a1920', '#27262e', '#373640', '#4d4d59', '#6e6f7e'], 'cap': ['#100f15', '#1b1a22', '#292831', '#3a3944', '#51515e', '#737484'],
         'scarf': ['#1f1e25', '#33323a', '#4a4951', '#64636a', '#828187', '#a4a3a8'], 'belt': ['#100e12', '#1d1a1f', '#2b282d', '#3e3a40', '#575259']}
PAL = {'b': '#33201d', 'k': '#141812', 'i': '#36402a', 'j': '#6d8048', 'J': '#a9bd7c', 'w': '#d6d3c6', 'W': '#ffffff', 'q': '#a5a196',
       '0': '#5c3732', '1': '#94614f', '2': '#b98669', '3': '#d5a988', '4': '#e9c8a6', '5': '#f8e2c4',
       'm': '#5a2a26', 'l': '#a8695a', 'L': '#c58d79', 'h': '#3b2e30', 'H': '#544843', 'v': '#a97a68', 'V': '#8a5a50', 't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = both([(64, 94), (50, 94), (41, 99.6), (31, 106.4), (22, 115), (19, 126), (23, 138), (29.6, 152), (32, 170), (31.4, 188), (29.6, 206), (29.6, 206)])
CAP = both([(64, 17.4), (54.6, 18), (46.6, 21), (40.8, 27), (39.4, 33.6), (42.4, 39), (52, 41.4), (64, 42)])
PEAK = both([(64, 38.6), (53.4, 38.8), (46.4, 41), (46.6, 45), (54.4, 47.6), (64, 48.4)])
STANCE = dict(lean=-2.0, slope=-1.6, sway=1.2, turn=-1.0)
H = dict(typed=True, brows=dict(T.BROWS, worried=(-3.6, 0.2, 3.8, -0.6)), face=[(64, 37), (54, 37.8), (47.8, 42.4), (46.6, 52), (47, 62), (48.4, 71), (52, 79.6), (58, 86), (64, 87.4)],
         skull=[(64, 26.6), (56, 27.4), (49, 31), (46, 37.6), (44.6, 46.6), (46, 56.6), (51, 63.6), (64, 65.6)],
         ear=[(47.8, 53), (45, 51.2), (42.2, 52.6), (41.4, 56.6), (42.4, 62), (44.8, 65.2), (47.6, 64)], earin=0.6, earjoin=True, earmat='skin', lipmat='skin',
         ey=59, ex=50, chin=90, lid='heavy', my=79, peak=1.6, mw=6.8, smile=0.7,
         nose=dict(top=53, base=72, bridge=1.9, wing=4.2, ball=3.2, tip=1.0),
         brow=dict(pts=[(60, 51.8), (54.4, 50.4), (47.2, 53.8)], w=(1.3, 2.1, 0.4), mat='hair', light=(0.35, 0.3, 1.3), far=(0.35, 0.3, 0.9), lower=0.2),
         hollow=[(47, 65), (51.6, 67.6), (53.4, 72), (52, 77.4), (48.6, 73)],
         marks=[([(50.6, 65), (54, 66.4), (57.6, 65.4)], (1, 1, 2), None), ([(57.6, 72.6), (55, 75.4), (54.2, 78)], (2, 2, 2), None), ([(49, 56.6), (47.4, 55.4)], (1,), None), ([(49, 60), (47.4, 61.4)], (1,), None),
                ([(62, 49), (62.6, 52)], (2,), None), ([(56, 45), (64, 44.4)], (2,), None)],
         mouths='dry8', build=0.94, torso=TORSO, neck=[(64, 78), (55, 78), (54, 98), (58, 106), (64, 109)], at_body=(0, -4), at_head=(0, 3),
         arms=[[([(28.4, 118), (21, 133), (14.6, 149), (13, 163)], (9.4, 9.4, 9, 9)), ([(13, 163), (22, 163), (32, 158.6), (41, 153.4)], (9, 8.8, 7.8, 6.6))],
               [([(99.6, 118), (107, 133), (113.4, 149), (115, 163)], (9.2, 9.2, 8.8, 8.8)), ([(115, 163), (106, 163), (96, 158), (86.4, 152.4)], (8.8, 8.6, 7.6, 6.4))]],
         hands=[[(38, 148), (48, 146), (60, 149), (66, 155), (62, 163), (50, 164), (40, 159)], [(88, 146), (76, 141), (64, 141), (56, 146), (58, 152), (72, 155), (87, 157)]])


T.mouths(G, 'dry8', 'shaven', 'soft')


def coat(f, mourn):
    f.form('torso', spline(TORSO), 'coat', k=0.55)
    f.plane('torso', [(90, 104), (108, 106), (102, 140), (96, 206), (80, 206), (88, 170), (88, 140)], -0.9, 3)
    if not mourn:
        f.glow('torso', (42, 128), 14, 18, 0.4, rot=20)
    f.creases('torso', [([(52, 126), (50, 146), (46, 166)], (1.6, 1.9, 0), 1.0), ([(84, 124), (86, 146), (82, 168)], (1.6, 1.8, 0), 0.9)] if mourn else [([(24, 134), (34, 142), (47, 143)], (2.6, 1.9, 0), 1.3), ([(103, 133), (95, 141), (84, 142)], (2.4, 1.7, 0), 1.1), ([(70, 154), (58, 160), (46, 160)], (1.8, 1.5, 0), 0.9), ([(33, 188), (41, 178), (52, 172)], (2.2, 1.5, 0), 1.0)])
    # the front laps over; horn buttons
    f.fold('torso', [(71.6, 108), (72.4, 140), (72, 170), (71.6, 206)], w=3.4, d=1.6, lip=0.9, lw=3, side=-1, ends=(0.01, 0.01))
    f.ink([(72.2, 108), (73, 140), (72.6, 170), (72.2, 199)], f.ramps['coat'][0], on='torso')
    for y in (128, 172):
        f.form('btn%d' % y, oval((67.4, y), 2.5, 2.5), 'horn', k=0.9, cast=((1, 1, 1.2),), cast_on='torso')
    # pocket flaps
    f.form('flapN', spline([(34, 172), (34, 172), (49, 174.4), (49, 174.4), (48.4, 182), (48.4, 182), (34.4, 180), (34.4, 180)]), 'coat', k=0.3, body=[spline(TORSO)], cast=((0, 1, 1.3), (1, 2, 0.8)), cast_on='torso')
    f.form('flapF', spline([(80, 174.4), (80, 174.4), (94, 172), (94, 172), (93.6, 179.6), (93.6, 179.6), (80.4, 182), (80.4, 182)]), 'coat', k=0.3, body=[spline(TORSO)], lower=0.9, cast=((0, 1, 1.2),), cast_on='torso')
    f.form('belt', tube([(24, 185), (34, 190.4), (48, 193.6), (64, 194.6), (80, 193.6), (94, 190.4), (104, 185)], (3.8,) * 7, cap=False), 'belt', k=0.6, clip='torso', cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on='torso')
    # the collar turned up behind the scarf
    f.form('colN', spline([(43, 90), (35.6, 95), (33.4, 101), (38.4, 112), (48, 122), (48, 122), (56, 116), (50, 104)]), 'coat', k=0.6, cast=((1, 1, 1.3), (2, 2, 0.8)), cast_on='torso')
    f.form('colF', spline([(85, 90), (92.4, 95), (94.6, 101), (90.4, 111), (82.6, 120), (82.6, 120), (76, 115), (79.6, 104)]), 'coat', k=0.6, lower=0.8, cast=((0, 1, 1.2),), cast_on='torso')


def scarf(f):
    T.scarf(f, (62.6, 92), 1.0, on=['torso', 'colN', 'colF', 'btn128'], long=42.0)


SN, SF = (28.6, 121), (99.4, 121)                            # his shoulders slope


def arms(f, mourn, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    on = ['torso', 'belt', 'flapN', 'flapF', 'btn128', 'btn172']
    if mourn:                                                # his hands are folded before him
        G.sleeve(f, 'armF', SF_, (108, 154), (78, 175), 1, 'coat', (8.8, 8.4, 8.2, 7.6, 6.6), on=on, lower=0.45, k=0.6, cuff=(6, 'coat'))
        G.sleeve(f, 'armN', SN_, (14.6, 161), (45, 172), -1, 'coat', (10.6, 9.9, 9.3, 8.4, 7), on=on, k=0.6, cuff=(6, 'coat'))
    else:
        G.sleeve(f, 'armF', SF_, (107.6, 151.6), (95.6, 167.4), 1, 'coat', (8.6, 8.2, 7.8, 7.3, 6.4), on=on, lower=0.45, cuff=(6, 'coat'))      # this hand is in his pocket
        y, f.at = f.at, (0, 0)
        K.slab(f, 'wf', [(100, 162), (92, 158), (85, 165), (81, 175), (92, 184), (98, 174)], on=on, cut='#54312b', minus=['armF', 'armF.cuff'], base=2.6)
        for q in ([(89.4, 166.6), (87, 175)], [(93, 168.4), (91.4, 176)], [(96.4, 169.6), (95.6, 176)]):      # his knuckles, the fingers go in below them
            f.ink(q, [f.ramps['skin'][2], f.ramps['skin'][1], f.ramps['skin'][1]], on='wf', straight=True)
        f.at = y
        G.pocket(f, 'armF', [(76, 173), (87, 176.4), (99, 176)], 'coat', ['torso', 'flapF', 'belt', 'wf'], TORSO)
        y, f.at = f.at, (0, 0)
        K.fin(f, 'wf.t', [(90.4, 164), (84.6, 166.4), (81.4, 171), (80.6, 174.4)], (3.3, 3.2, 3.0, 2.5), (0, 0, -0.6), on=['torso', 'armF.pk', 'flapF', 'wf'], cut='#54312b', root=3.4)      # his thumb hangs out over the edge
        f.at = y
        G.recuff(f, 'armF', 0.45)
        f.form('belt2', tube([(64, 194.6), (80, 193.6), (94, 190.4), (104, 185)], (3.8,) * 4, cap=False), 'belt', k=0.6, clip=['armF.pk', 'torso'], group='belt', lower=0.5, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['torso', 'armF.pk'])
        G.sleeve(f, 'armN', SN_, (14, 163), (42.6, 155.4), -1, 'coat', (10.6, 9.9, 9.4, 8.5, 6.8), on=on, cuff=(6, 'coat'))
    shoulders(f)


def shoulders(f):
    f.melt([(16, 98), (48, 98), (41, 114), (32, 121), (16, 121)])
    f.melt([(80, 98), (112, 98), (112, 120), (96, 121), (87, 114)])


def spade(f):
    """the grip of a grave spade: a crossbar between two arms that run together into the shaft"""
    c = dict(cast=((2, 1, 1.4), (3, 2, 0.8)), cast_on=['torso', 'belt', 'btn172', 'flapN', 'flapF'])
    f.at = (3.4, f.at[1] + 1)
    f.form('shaft', tube([(59, 180), (59, 194), (59, 212)], (3.5, 3.3, 3.3), cap=False), 'wood', k=1.0, group='sp', **c)
    f.form('gl', tube([(41.6, 156), (43.6, 168), (50.6, 178), (58, 186)], (2.9, 2.9, 2.9, 2.8)), 'wood', k=1.0, group='sp', **c)
    f.form('gr', tube([(76.8, 156), (74.6, 168), (67.4, 178), (60, 186)], (2.9, 2.9, 2.9, 2.8)), 'wood', k=1.0, group='sp', lower=0.4, **c)
    f.form('bar', tube([(39.4, 156), (79.4, 156)], (3.6, 3.6)), 'wood', k=1.0, cast=((1, 2, 1.4),), cast_on=['torso', 'gl', 'gr'])
    f.ink([(58, 190), (58, 200)], f.ramps['wood'][3], on='shaft')
    f.ink([(60.6, 188), (60.4, 199)], f.ramps['wood'][1], on='shaft')


def hands(f):
    """his right hand is closed over the crossbar, which is seen on both sides of it"""
    y = f.at[1]
    f.at = (0, 0)
    on = ['torso', 'bar', 'gl', 'gr', 'flapN', 'belt', 'btn172']
    k = dict(on=on, cut='#54312b')
    K.fin(f, 'nh.t', [(66, 146), (72.6, 147.6), (77.6, 149.6)], (3.0, 2.9, 2.4), (0, 0), **k)                       # the thumb lies along the bar
    K.slab(f, 'nh', [(38, 148), (45, 144.6), (52, 141.4), (60, 140.4), (67, 142), (71, 146), (71, 151), (60, 152), (50, 153), (44, 156), (38, 156)], **k)
    for i, (x, a, b) in enumerate(((52.4, 147.4, 156.6), (57.8, 146, 158), (63.2, 145.6, 158.4), (68.4, 146.6, 157.6))):      # little finger first
        K.fin(f, 'nh.f%d' % i, [(x, a), (x + 0.2, a + 6), (x + 0.8, b)], (2.5, 2.8, 2.6), (0, -1), on=on + ['nh'], cut='#54312b', root=2.4)
    f.at = (0, y - 1)
    G.recuff(f, 'armN')


# his dusty hair, a thin mass a side, from under the cap to the jaw
# turned to the right: the near mass goes back from the temple and falls behind the ear, the far one is a strip behind the cheek
NEAR = [(50, 37), (43, 39), (37.6, 46), (35, 56), (35, 66), (36, 74), (33, 81.6), (33, 81.6), (40.4, 81), (45, 77), (47.4, 70), (46.4, 60), (46.8, 52), (50.4, 45)]
FAR = [(76, 36), (82.6, 39), (86.4, 47), (87.4, 57), (86, 66), (88.8, 73.6), (88.8, 73.6), (83.6, 73.4), (80, 78), (80, 78), (76.6, 68), (75, 54), (74.4, 44)]


def head(f, face, mourn):
    on = ['face', 'skull', 'earN', 'earF', 'sUp', 'sLow']
    f.head(17)
    f.mass('hF', FAR, lower=0.5, on=on)
    f.creases('hF', [([(80, 42), (84, 54), (83, 68)], (0.8, 1.5, 0), 1.2)])
    G.bare(f, H, face, skull=mourn, cast_on=['sUp', 'sLow', 'hF'])
    G.stubble(f, 'face', both([(64, 84.4), (57.6, 83.4), (52.6, 78), (48.8, 70), (45, 66), (46.6, 79), (55, 91), (64, 94)]), 'stub2', 0.75)      # a day's beard, scattered along the jaw
    y = f.at[1]
    G.features(f, H, face, PAL, RAMPS['skin'])
    G.nose(f, H, RAMPS['skin'])
    G.brows(f, H, face)
    f.at = (0, y)
    f.mass('hN', NEAR, on=on)
    f.creases('hN', [([(37, 81), (41.4, 72), (41.6, 58), (44, 44)], (2.0, 1.6, 1.2, 0), 1.4), ([(38.6, 50), (37.4, 62), (38, 72)], (0, 1.7, 0), -1.1), ([(45, 48), (44, 58), (44.6, 70)], (0, 1.4, 0), -0.8)])      # two locks, one cut between them
    G.ear(f, H, 'earO')
    f.lock('hS', [(50.6, 39), (47.4, 45), (45.4, 51), (43.4, 58)], (2.2, 3.0, 2.0, 0), 'hair', group='hair', light=(0.4, 0.2, 0.7), cast=((1, 1, 1.0),), cast_on=['face', 'earO'])
    if mourn:                                                # bareheaded: thin hair laid across from the side
        f.mass('hTop', [(47.6, 46), (44, 38), (47, 30.6), (55, 26), (66, 24.6), (77, 27), (84, 33.6), (86, 42), (84, 50), (84, 50), (82, 44.6), (80, 46), (80, 46), (77.6, 38.6), (73, 41.6), (73, 41.6), (70, 35.4), (64, 38.8), (64, 38.8),
                        (61, 33.6), (55, 38.4), (55, 38.4), (52.6, 35.4), (50, 40)], on=on)
        f.creases('hTop', [([(79.6, 44), (79.4, 36), (73, 28.6)], (1.4, 1.5, 0), 1.2), ([(72.6, 40), (71.4, 33), (65, 27)], (1.4, 1.4, 0), 1.1), ([(63.6, 37.4), (61, 31.4), (56, 28)], (1.2, 1.2, 0), 1.0), ([(54.6, 37), (52, 33), (49, 32)], (1.0, 1.0, 0), 0.9),
                            ([(76, 38), (74, 32), (69, 27.6)], (0, 1.6, 0), -0.9), ([(66.6, 35), (64, 30.4), (59, 27.4)], (0, 1.5, 0), -0.9)])


CAP = [(42, 41), (38.6, 36.6), (39, 30), (45, 24.6), (54, 21.6), (65, 20.6), (77, 22), (86, 26), (89, 31.6), (88, 37.4), (84.6, 41), (75, 42.6), (64, 43), (52, 42.6)]
PEAK = [(42.6, 40), (53, 41.6), (64, 42), (75, 41.4), (85, 39.6), (87.4, 43.4), (83, 47), (74, 49), (62, 49.4), (50, 48.4), (42.4, 46.2), (40, 43)]


def cap(f):
    """a dark, worn cap that sags forward over its peak"""
    c = f.ramps['cap']
    hd = ['face', 'hN', 'hF', 'hS', 'earN', 'earO']
    f.form('peak', spline(PEAK), 'cap', k=0.45, lower=0.8, cast=((0, 1, 1.3), (0, 2, 0.8)), cast_on=['nose', 'browN', 'browF'] + hd)
    f.ink([(43.4, 45), (51, 47.2), (62, 48.2), (74, 47.8), (83, 45.6)], [c[2], c[3], c[4], c[3], c[3], c[2]], on='peak')
    f.form('cap', spline(CAP), 'cap', k=0.4, group='cap', cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['peak'] + hd)
    f.creases('cap', [([(40.6, 31), (46, 26), (55, 23.2), (66, 22.2), (76, 23.6)], (0.6, 1.0, 1.0, 1.0, 0), -1.5)])
    f.creases('cap', [([(41, 39), (52, 33), (66, 36)], (2.4, 1.9, 0), 1.2), ([(87, 38), (78, 33.6), (68, 35)], (2.0, 1.5, 0), 1.0), ([(57, 23.6), (48, 27), (43, 32)], (0, 2.2, 0), -1.0), ([(66, 21), (71, 27), (70, 33)], (0.4, 1.1, 0), 0.9)])


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    if mourn:
        f.night()
    f.cloth = 'thin' if mourn else 'soft'
    f.matt = {'coat': (0.5, 0.2), 'scarf': (1.2, 0.5), 'cap': (1.0, 0.5), 'hair': (1.6, 0.6)}
    f.at, f.slope, f.sway = (0, -4), STANCE['slope'], STANCE['sway']
    f.crisp, f.rough = ('coat', 'scarf'), 1.0
    f.cloth = 'pull'
    turn = f.chest(TORSO, 22)
    coat(f, mourn)
    f.build = None
    arms(f, mourn, turn)
    f.build = turn
    scarf(f)
    f.build = None
    if mourn:
        f.at = (0, 0)
        on, c = ['torso', 'belt', 'flapN', 'flapF', 'btn172', 'armN', 'armF'], '#54312b'
        K.slab(f, 'hN', [(47, 166), (56, 167), (63, 172), (65, 179), (60, 183), (52, 181), (46, 178.6), (43.6, 177)], on=on, cut=c, base=2.6)
        K.fingers(f, 'hN', [[(54, 180), (62, 185), (68.6, 186.6)], [(55, 176.6), (65, 181.4), (72.6, 182.4)]], (2.3, 2.5, 2.2), (0, -0.8), on=on, cut=c)      # two of the lower hand's fingers come out below
        G.recuff(f, 'armN')
        on += ['hN', 'armN.cuff2']
        K.slab(f, 'hF', [(77, 167.4), (70, 163), (63.4, 163), (60.4, 167), (60, 174), (63, 179), (70, 180.4), (76, 180.6), (80, 179)], on=on, cut=c)
        K.fingers(f, 'hF', [[(66, 177), (57.6, 178), (54.6, 179.6)], [(65, 173.4), (54.4, 174), (51, 175.8)], [(65, 169.2), (53.6, 169.2), (50.2, 170.8)], [(65.6, 165.2), (55.6, 164.6), (52, 165.8)]], (2.5, 2.7, 2.4), on=on, cut=c)
        K.fin(f, 'hF.t', [(74.6, 168.4), (68, 162.6), (61, 161)], (3.2, 3.0, 2.4), (0, 0), on=on + ['hF'], cut=c, root=4)
        G.recuff(f, 'armF', 0.4)
    else:
        spade(f)
        hands(f)
    f.at, f.slope, f.lean = (0, 3), 0.0, STANCE['lean']
    head(f, face, mourn)
    if not mourn:
        f.at = (0, 1 + G.RIDE.get(face, 0))
        cap(f)
    f.at, f.lean = (0, 0), 0.0
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         34      33 to 36.5
eyes, both alike, width x height     11 x 4  8 to 12 x 4 to 6 (lids low)
iris width                           5       5 to 6
chin to the top of his cap           79      62 to 75 to the crown
mouth width                          14      12 to 14
shoulders, deltoid to deltoid        94      96 to 100 (he is lean)
shoulders with sleeves               117     105 to 121 (elbows out on the spade)
upper arm, sleeve                    21      22 to 25"""

WHO = ('A lean, tired man of about fifty-five, dry and gentle: the sexton. He digs the graves, and he digs them before anybody has died.')
HEADBOX = (28, 8, 104, 122)

if __name__ == '__main__':
    M.cli(globals())
