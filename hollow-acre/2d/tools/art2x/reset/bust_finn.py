#!/usr/bin/env python3
"""bust_finn.py: Finn Pike's talk-box bust (sprite id finn), nine, the ferrywoman's boy. He skims stones and counts the bounces.

The same boy as his walking figure: bronze skin, a head of dark curls, a yellow and cream striped jersey (long sleeved: it is October), blue trousers.
He holds a flat river stone up between finger and thumb; three more lie in his other hand. He is not at the funeral.

  python3 bust_finn.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | install
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_gent as G  # noqa: E402
import bust_kids as C  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

PID, NAME, SAYS = 'finn', 'Finn', '“Seven. That one was seven.”'
RAMPS = dict(skin=C.SKIN['bronze'], flush=C.FLUSH['bronze'], hair=['#150d0d', '#261915', '#3a2820', '#523a2c', '#73533b', '#987355'],
             yel=['#6e430f', '#a06a1a', '#cf9328', '#efb63a', '#fbd566', '#ffeca6'], cream=['#7b6a58', '#a89680', '#d2c4aa', '#efe6d0', '#fdf7e8', '#ffffff'],
             blue=['#17293f', '#24435f', '#356584', '#4c8aab', '#78b3cd', '#b4dcea'], stone=['#33363f', '#50555f', '#727883', '#959ba4', '#b9bec3', '#e0e3e2'])
MID = dict(skin=3.6, flush=3.6, hair=2.3, yel=2.9, cream=2.9, blue=2.6, stone=2.8)
GAIN = dict(skin=2.8, flush=2.8, hair=4.4, yel=3.8, cream=3.4, blue=4.0, stone=3.8)
INNER = dict(skin='#5a3022', yel='#7c4c12', cream='#7c4c12', blue='#17293f')
SK0 = C.SKIN['bronze'][0]
PAL = C.pal('bronze', ('#2a1710', '#5a3420', '#96603a'), '#22140f', ('#5e2620', '#a85f4c', '#c98068'))
TORSO = C.both([(64, 122), (57, 122.6), (50.6, 125), (44, 128), (39.4, 132.6), (37.8, 140), (40.6, 151), (42, 166), (41.8, 182), (41, 208), (41, 208)])
SN, SF = (43.6, 135), (84.4, 135)
R = (7.4, 7.1, 6.8, 6.0, 4.9)
STANCE = dict(slope=0.8, sway=0.5)
H = C.FINN9
DY = 17
ON = ['torso', 'crew']
STONES = [(67.2, 165.0, 4.8, 3.0), (59.8, 165.4, 4.4, 2.8), (63.4, 161.2, 4.8, 2.6)]
MASS = [(45.4, 70), (41.6, 66.4), (42.6, 61), (38.6, 57.4), (41, 51), (39.4, 46.4), (44.6, 43.6), (45, 38), (51.4, 37.6), (54, 33.6), (59.6, 35.6), (64.6, 32.6), (69, 35.4), (75, 34), (77.6, 38.6), (83.4, 39.4), (83.6, 44.6), (88.4, 48), (86.4, 53), (89.4, 58.4), (85.6, 62.6), (86, 68), (82.4, 71),
        (82.4, 71), (81.4, 65), (77.4, 61.6), (74.6, 63.4), (70.4, 59.6), (66, 61.6), (61.6, 58.8), (57, 62), (52.4, 60.4), (49.6, 64.4)]
WHORLS = [(66, 40.4, 5.6, 200, 1), (55, 41.6, 5.8, 330, -1), (76.4, 43.6, 5.8, 180, 1), (46.8, 49.4, 5.4, 300, -1), (83.6, 53, 4.8, 220, 1), (62, 49, 6.2, 160, 1), (72.4, 51.6, 5.8, 20, -1), (53, 53, 5.6, 200, 1), (44.6, 60.4, 4.6, 340, -1), (80.6, 61, 4.8, 200, 1),
          (67.4, 57.4, 4.6, 340, -1), (58.4, 58.2, 4.8, 180, 1), (74.6, 59.6, 4.2, 200, 1), (50.6, 61, 4.2, 330, -1)]


def body(f):
    f.form('torso', spline(TORSO), 'yel', k=0.6)
    f.plane('torso', [(80, 128), (96, 130), (94, 208), (78, 208), (82, 170)], -0.6, 2.4)
    C.bands(f, 'torso', [(136.6, 6.4), (149.4, 6.4), (162.2, 6.4), (175, 6.4)], 'cream', bow=3.4)
    f.creases('torso', [([(40, 143), (48, 149), (57, 150)], (2.0, 1.6, 0), 1.0), ([(88, 143), (81, 149), (73, 150)], (1.8, 1.4, 0), 0.9), ([(42, 178), (51, 173), (62, 175)], (1.8, 1.4, 0), 0.9), ([(87, 176), (80, 171), (70, 173)], (1.6, 1.2, 0), 0.8), ([(60, 188), (69, 183), (78, 184)], (2.0, 1.5, 0), 0.9), ([(78, 158), (68, 162), (58, 161)], (1.9, 1.4, 0), 0.9), ([(58, 170), (68, 168), (77, 164)], (0, 1.6, 0), -0.9), ([(74, 190), (82, 186), (88, 186)], (0, 1.6, 0), -0.8)])
    C.ruffle(f, 'torso', (41, 137), (66, 127))
    f.form('hem', spline(C.both([(64, 189), (52, 188.4), (41, 186.4), (41, 186.4), (41, 192.4), (41, 192.4), (52, 194.6), (64, 195.2)])), 'yel', k=0.5, lower=0.5, clip='torso', cast=((0, 1, 1.2),), cast_on='torso')
    for x in range(43, 87, 3):
        f.ink([(x, 190.4), (x, 193)], RAMPS['yel'][2], on='hem', straight=True)
    f.form('trs', spline(C.both([(64, 195.4), (52, 194.8), (41, 192.6), (41, 192.6), (40, 209), (40, 209), (64, 209)])), 'blue', k=0.5, lower=0.4, clip='torso')
    f.creases('trs', [([(58, 201), (66, 198), (75, 199)], (1.4, 1.1, 0), 1.0)])
    C.neck(f, 110, 121.4, 6.2)
    C.crew(f, 121.6, 8.4, 'yel', on=['torso', 'neck'])


def arms(f, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    ts = [0.34, 0.66, 1.2, 1.56]
    m = G.sleeve(f, 'armF', SF_, (94.6, 157), (81.6, 169.4), 1, 'yel', R, on=ON, lower=0.45, k=0.6)
    C.rings(f, 'armF', m, ts, 6.0, 'cream')
    C.cuff(f, 'armF', (85.2, 166.2), (81, 169.8), (5.6, 5.4), 'yel', ON, 0.5)
    for i, (x, y, a, b) in enumerate(STONES):
        f.form('st%d' % i, oval((x, y), a, b), 'stone', k=0.7, lower=(0.5, 0.0, -0.5)[i], group='st%d' % i, cast=((1, 1, 1.4), (1, 2, 0.7)), cast_on=ON + ['st0', 'st1'])
    C.paw(f, 'cup', 1, (81.6, 168.6), 2, 0.86, SK0, ON + ['st0', 'st1', 'st2'], tip=[(2.4, -2.6), (6, -6), (9, -8.8), (11, -10.4)])
    G.recuff(f, 'armF', 0.3)
    m = C.raised(f, 'armN', SN_, (28.6, 160.6), (23.4, 138.6), -1, 'yel', R, ON)
    C.rings(f, 'armN', m, [0.3, 0.68], 5.6, 'cream')
    C.rings(f, 'armN.fore', m, [1.3, 1.72], 5.4, 'cream')
    C.cuff(f, 'armN', (23.8, 141), (22.8, 136.2), (5.7, 5.4), 'yel', ON)
    C.shoulders(f, (SN_, SF_), 9)


def stone(f):
    """between finger and thumb, ready to skim: flat, the size of a biscuit"""
    on = ON + ['armN', 'armN.fore', 'armN.cuff']
    # as one holds it to skim it: the thumb under it, the forefinger bent over its edge
    f.form('flat', spline([(14.4, 114.6), (16.6, 111.8), (22, 110.2), (29, 110), (34.4, 111.8), (35, 114.8), (30.6, 117.4), (21.4, 118), (16, 117)]), 'stone', k=0.8)
    f.creases('flat', [([(16, 116.2), (22, 115.2), (33, 114.2)], (0.4, 0.7, 0.3), 0.8)])
    C.paw(f, 'show', -1, (22.8, 136.4), -74, 0.84, SK0, on + ['flat'], joints={3: [(9.6, -4.8), (17, -3.4), (25.2, -3.0), (30.2, -9.6)]}, tip=[(1.6, -3.6), (7, -8.6), (13, -11), (20.4, -10.6)])
    G.recuff(f, 'armN')


def head(f, mood):
    f.form('nape', spline(C.both([(64, 50), (48, 52), (44, 60), (45, 72), (54, 76), (64, 76)])), 'hair', k=0.3, lower=1.6, group='hair')
    f.at = (0, DY)


def build(face='neutral', wear='day'):
    f = C.start(RAMPS, MID, INNER, GAIN, STANCE)
    f.cloth, f.matt = 'knit', {'yel': (1.0, 0.5), 'cream': (1.0, 0.5)}
    C.pose(f, face, -1, 20)
    turn = f.chest(TORSO, 11, 12.0)
    body(f)
    f.build = None
    arms(f, turn)
    stone(f)
    C.face(f, H, face, PAL, RAMPS['skin'], (0, DY), 11, 2.0, before=lambda g: head(g, face), on=['crew'])
    on = ['face', 'earN', 'nape', 'browN', 'browF']
    f.mass('fr', MASS, on=on, lower=0.5)
    C.whorls(f, 'fr', WHORLS, on)
    return C.done(f, 1.3, 5.0)


MEASURES = 'see bust_kids.py, nine'
if __name__ == '__main__':
    C.cli(globals())
