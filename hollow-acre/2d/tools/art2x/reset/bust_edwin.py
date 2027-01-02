#!/usr/bin/env python3
"""bust_edwin.py: Edwin Vance's talk-box bust (sprite id edwin), ten, Cora's uncle, who comes home as old as he went. A marble, and a pocket full of more.

As docs/PEOPLE_LOOKS.md has him: round-faced, short, sandy curls, freckles, brown eyes, a thick jersey striped moss green and cream, a grey cap, a scarf, brown tweed
trousers with pockets that bulge. He holds a glass marble up to the light; the other hand is in the bulging pocket. He is not at the funeral.

  python3 bust_edwin.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | install
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_gent as G  # noqa: E402
import bust_kids as C  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

PID, NAME, SAYS = 'edwin', 'Edwin', '“It’s a cat’s eye. You can hold it.”'
RAMPS = dict(skin=C.SKIN['pink'], flush=C.FLUSH['pink'], hair=['#4c2f17', '#7a5228', '#a97b40', '#cda05c', '#e8c484', '#fbe6b4'],
             wool=['#1d2716', '#313f22', '#4a5c31', '#667a44', '#8b9d62', '#b9c68f'], cream=['#6f6450', '#9b8e74', '#c6b999', '#e6dbc0', '#f8f1de', '#fffdf2'],
             cap=['#25262d', '#3d3f48', '#5a5d67', '#7b7e87', '#a0a2a8', '#cacbcc'], scarf=['#3c1418', '#611f26', '#8b3234', '#b14c46', '#d17764', '#efab92'],
             twe=['#2c2018', '#483527', '#665040', '#86705b', '#a8937c', '#ccbba4'], glass=['#17405a', '#2c7393', '#58aac4', '#a2dcea', '#f2ffff'])
MID = dict(skin=3.6, flush=3.6, hair=2.8, wool=2.7, cream=2.9, cap=2.6, scarf=2.7, twe=2.6, glass=2.3)
GAIN = dict(skin=2.6, flush=2.6, hair=4.2, wool=3.8, cream=3.4, cap=4.0, scarf=4.0, twe=3.8, glass=4.6)
INNER = dict(skin='#74402f', wool='#1d2716', cream='#1d2716', cap='#25262d', scarf='#3c1418', twe='#2c2018')
SK0 = C.SKIN['pink'][1]
PAL = C.pal('pink', ('#2e1a10', '#64401f', '#a87a44'), '#6a4420', ('#84352c', '#cc8068', '#e8a48c'))
TORSO = C.both([(64, 117), (57, 117.6), (50, 120.4), (43, 124), (38, 129), (36.6, 137), (39.4, 149), (41, 164), (40.8, 180), (40, 208), (40, 208)])
SN, SF = (43, 132), (85, 132)
R = (8.2, 7.8, 7.4, 6.5, 5.3)
STANCE = dict(slope=-0.8, sway=-0.4)
H = C.EDWIN9
DY = 13
ON = ['torso', 'trs', 'hem']


def body(f):
    f.form('torso', spline(TORSO), 'wool', k=0.6)
    f.plane('torso', [(80, 124), (96, 126), (94, 208), (78, 208), (82, 170)], -0.6, 2.4)
    C.bands(f, 'torso', [(126.6, 7.0), (140.6, 7.0), (154.6, 7.0), (168.6, 7.0)], 'cream', bow=5.0)
    f.creases('torso', [([(39, 140), (48, 146), (57, 147)], (2.2, 1.7, 0), 1.0), ([(89, 140), (81, 146), (72, 147)], (2.0, 1.5, 0), 0.9), ([(58, 182), (68, 176), (79, 177)], (2.1, 1.6, 0), 1.0), ([(80, 158), (69, 163), (58, 162)], (2.0, 1.5, 0), 0.9), ([(57, 172), (68, 169), (78, 165)], (0, 1.7, 0), -0.9), ([(74, 182), (82, 178), (88, 178)], (0, 1.6, 0), -0.8), ([(88, 170), (81, 168), (73, 170)], (1.7, 1.3, 0), 0.9)])
    f.form('hem', spline(C.both([(64, 183), (52, 182.4), (40, 180.4), (40, 180.4), (40, 186.4), (40, 186.4), (52, 188.6), (64, 189.2)])), 'wool', k=0.5, lower=0.2, clip='torso', cast=((0, 1, 1.2),), cast_on='torso')
    f.form('trs', spline(C.both([(64, 189.4), (52, 188.8), (40, 186.6), (40, 186.6), (39, 209), (39, 209), (64, 209)])), 'twe', k=0.5, lower=0.2, clip='torso')
    f.ink([(65, 189), (65.6, 199)], RAMPS['twe'][1], on='trs', straight=True)
    f.creases('trs', [([(64, 192), (72, 195), (82, 193)], (1.6, 1.2, 0), 1.0), ([(78, 200), (84, 196), (88, 195)], (1.4, 1.0, 0), -0.8)])
    C.neck(f, 106, 118, 6.2)


def arms(f, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    ts = [0.3, 0.68, 1.2, 1.62]
    m = G.sleeve(f, 'armN', SN_, (31, 160), (42.6, 186), -1, 'wool', R, on=ON, k=0.6)
    C.rings(f, 'armN', m, ts, 6.4, 'cream')
    f.form('pk', spline([(34, 181), (40, 184), (52, 189), (52, 189), (54, 199), (53, 209), (53, 209), (33, 209), (33, 209), (32, 194)]), 'twe', k=0.7, lower=-0.2, cast=((1, 1, 1.2),), cast_on=ON + ['armN'])   # the pocket bulges
    f.ink([(35, 183.4), (41, 186.4), (52, 191)], RAMPS['twe'][4], on='pk')
    for x, y in ((41, 197), (47.4, 200)):
        f.glow('pk', (x, y), 3.0, 2.6, 0.9)
    m = C.raised(f, 'armF', SF_, (99, 158.4), (104.4, 136.6), 1, 'wool', R, ON, lower=0.4)
    C.rings(f, 'armF', m, [0.36, 0.72], 5.8, 'cream')
    C.rings(f, 'armF.fore', m, [1.3, 1.72], 5.6, 'cream')
    C.cuff(f, 'armF', (104, 139), (105, 134.2), (5.9, 5.6), 'wool', ON, 0.4)
    C.shoulders(f, (SN_, SF_), 9)


def marble(f):
    on = ON + ['armF', 'armF.fore', 'armF.cuff']
    th = C.paw(f, 'show', 1, (105, 134.4), -78, 0.84, SK0, on, thumb=False, lower=0.1, joints={3: [(9.6, -4.8), (17.4, -5.8), (24.4, -6.0)]}, tip=[(1.6, -3.6), (7.4, -11), (14, -15.8), (20.6, -16.2)])
    f.form('mb', oval((109.4, 113.2), 4.3, 4.3), 'glass', k=0.9, cast=((1, 1, 1.0),), cast_on=['fhand'])
    f.ink([(107.2, 115.6), (109.6, 113), (111.6, 110.6)], ['#f0c24a', '#fbe08c', '#d0772c'], on='mb')
    f.glow('mb', (107.8, 111.2), 1.2, 1.0, 2.4)
    th(['mb'])
    G.recuff(f, 'armF', 0.3)


CURLS = [(44.6, 66, 4.2), (43, 72.4, 3.8), (49, 62.4, 4.2), (54.4, 60.6, 4.0), (60, 61.4, 4.2), (66, 60.4, 4.2), (72, 61.4, 4.0), (77.6, 61.4, 4.2), (82.4, 64, 4.4), (84.6, 70, 4.0), (84, 76, 3.4)]


def head(f, face):
    f.form('nape', spline(C.both([(64, 50), (48, 52), (43, 62), (43.4, 76), (47, 83), (56, 86), (64, 86)])), 'hair', k=0.3, lower=1.6, group='hair')


def cap(f, mood):
    """a grey wool cap, a size too big; it goes up with his brow"""
    x, y = f.at
    f.at = (x, y - 3.4 + min(G.RIDE.get(mood, 0), 0) * 0.6)
    on = ['face', 'fr', 'earF', 'nape']
    f.form('cap', spline([(39.6, 58), (37.6, 50), (41, 42), (49.6, 37), (62, 35), (75, 36), (85, 40.4), (91, 48), (90.4, 56), (86.6, 61), (74, 58.6), (62, 57.6), (50, 58.8), (43.4, 61.4)]), 'cap', k=0.5, group='cap', cast=((0, 1, 1.5), (0, 2, 0.8)), cast_on=on)
    f.creases('cap', [([(63, 36), (56, 44), (47, 56)], (0.5, 1.0, 0.5), 1.0), ([(65, 36), (76, 42), (84, 54)], (0.5, 1.0, 0.5), 1.0), ([(64, 36), (65, 46), (65, 56)], (0.4, 0.8, 0.4), 0.8), ([(88, 57), (80, 53), (70, 54)], (2.0, 1.5, 0), 1.2), ([(44, 46), (50, 41), (58, 39)], (0, 1.6, 0), -1.0)])
    f.form('peak', spline([(41.6, 59.6), (50, 56.4), (62, 55), (73, 56), (80, 58.6), (77, 64), (66, 66.6), (53, 66.4), (43.6, 64.4)]), 'cap', k=0.6, lower=0.3, group='peak', cast=((0, 1, 1.6), (0, 2, 1.0), (0, 3, 0.6)), cast_on=on + ['browN', 'browF'])
    f.ink([(44, 63), (54, 64.8), (66, 65), (76, 62.6)], RAMPS['cap'][1], on='peak')
    f.form('btn', oval((63.6, 36), 2.4, 1.6), 'cap', k=0.9, lower=-0.4, group='btn', cast=((0, 1, 1.0),), cast_on='cap')
    f.at = (x, y)


FRECKLES = '''86 50 2--2
88 53 2
86 72 2--2
88 74 2'''


def build(face='neutral', wear='day'):
    f = C.start(RAMPS, MID, INNER, GAIN, STANCE)
    f.cloth, f.matt = 'knit', {'wool': (1.0, 0.5), 'cream': (1.0, 0.5), 'cap': (1.0, 0.5), 'hair': (1.6, 0.6)}
    C.pose(f, face, -1, 21)
    turn = f.chest(TORSO, -11, 12.0)
    body(f)
    f.build = None
    arms(f, turn)
    f.build = turn
    T.scarf(f, (64, 114), 0.62, on=['torso', 'armN', 'armF', 'neck'], tail=-1, long=27.0)
    f.build = None
    marble(f)
    C.face(f, H, face, PAL, RAMPS['skin'], (0, DY), -10, -1.6, before=lambda g: head(g, face), on=['sUp', 'sLow', 'sBack'], R=23.0)
    f.px(FRECKLES, {'2': RAMPS['skin'][2]}, on=['face', 'nose'])
    on = ['face', 'earF', 'nape', 'browN', 'browF']
    f.mass('fr', [(42, 74), (41, 64), (44, 56), (64, 54), (84, 56), (87.6, 64), (86, 76), (82.6, 72), (80, 64), (64, 62.6), (50, 64), (46, 70)], on=on, lower=0.5)
    C.curls(f, 'fr', CURLS, on)
    G.ear(f, H, 'earO')
    cap(f, face)
    return C.done(f, 1.8, 6.0)


MEASURES = 'see bust_kids.py, nine'
if __name__ == '__main__':
    C.cli(globals())
