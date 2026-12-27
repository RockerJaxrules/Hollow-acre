#!/usr/bin/env python3
"""bust_tess.py: Tess Harlow's talk-box bust, 52, who keeps the Lantern Inn. Every lamp in the house is lit, all night.

The same woman as her walking figure (spr/v3/people/tess.png): long copper hair with one silver lock, let down over her shoulder, amber eyes, a green dress with a white edge
at the neck, a belt with the keys of the house. She holds up her lantern. In mourning: black with a high collar, a candle.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_dame as D  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_dame import both, oval, spline, tube  # noqa: E402

PID, NAME = 'tess', 'Tess'
RAMPS = {
    'skin': ['#5e2c24', '#95543e', '#c27d5b', '#e2a47c', '#f3c598', '#fbdcb6', '#fff0d6'],
    'hair': ['#5c2314', '#8f3d18', '#bd5c20', '#db7f30', '#f0a550', '#fccf87'],
    'streak': ['#946a58', '#b3978a', '#cdbcb2', '#e6dcd4', '#f8f4ee'],
    'green': ['#0e2a22', '#17412f', '#215a3d', '#2f7649', '#4b955c', '#7db87a'],
    'linen': ['#6d7086', '#a3a7ba', '#d0d2da', '#f0eee8', '#ffffff'],
    'belt': ['#2c1810', '#51301b', '#7a4c29', '#a26d3b', '#c8965a'],
    'gold': ['#5a3616', '#a06a22', '#d9a63e', '#f6d878', '#fff6c8'],
    'iron': ['#15171f', '#262a36', '#3c4252', '#5b6374', '#8b94a3'],
    'glass': ['#b0601c', '#e69a35', '#ffd069', '#fff0b2', '#fffce8'],
    'wax': ['#8f7f6c', '#c5b69c', '#ebe0c6', '#fdf8e6'],
    'black': ['#101016', '#1b1b24', '#292a35', '#3a3b49', '#50525f', '#6a6c7a'],
}
MID = dict(skin=4.1, hair=2.9, streak=2.9, green=2.7, linen=3.0, belt=2.2, gold=2.4, iron=1.9, glass=3.0, wax=2.2, black=2.3)
GAIN = dict(skin=3.4, hair=4.4, streak=3.4, green=4.0, linen=3.2, belt=3.4, gold=4.0, iron=3.6, glass=2.6, wax=2.8, black=3.8)
INNER = dict(skin='#7a4030', hair='#5c2314', streak='#8f6a5c', green='#0e2a22', linen='#7f8398', belt='#2c1810', iron='#15171f', gold='#5a3616', black='#0c0d14')
DARK = dict(green=RAMPS['black'])
SK0 = '#7a4030'

TORSO = both([(64, 88), (55, 90), (46, 95), (38, 99.6), (32, 105.6), (30.4, 115), (33.6, 128), (38, 141), (41.6, 154), (40.6, 167), (35.6, 181), (31, 208), (31, 208)])
NECK = [(64, 74), (56, 74), (55.6, 90), (50, 96), (47, 104), (54, 116), (64, 118)]
SN, SF = (33.6, 112), (94.4, 112)

NEAR = {
    'neutral': ['....sssss....', '..sstttttss..', '...LLLLLLL...', '.LLLLLLLLLL..', 'LLLLwddddLLL.', 'L.WWdHddeWWl.', '..wWdHdeeWw..', '..wwdeefeww..', '...lleffll...', '....mmmmm....', '.............'],
    'warm': ['.............', '....sssss....', '..sstttttss..', '...LLLLLLL...', '.LLLLLLLLLLL.', 'LLLWdHddeWLL.', '..wWdHdeeWl..', '...lleffell..', '....mmmmm....', '...sssssss...', '.............'],
    'laughing': D.SHUT,
    'worried': ['.......sss...', '....ssstttss.', '......LLLLLL.', '...LLLLLLLLL.', 'LLLLWddddwLL.', '.LWWdHddeWWl.', '..WWdHdeeWw..', '..wWdeefeWw..', '...wweffeww..', '...lllmmmll..', '.............'],
    'afraid': ['.............', '....ttttt....', '...LLLLLLL...', '.LLLLLLLLLLL.', '.LWWdddddWWL.', '..WWdHHdeWWw.', '..WWdHdeeWWw.', '..wWdeefeWw..', '...wWeffWw...', '....llmml....', '.............'],
    'cold': ['.............', '.............', '..ssssssssss.', '.SSSSSSSSSSS.', 'LLLLLLLLLLLL.', '.LLWdddddWLL.', '..WWdHdeeWwl.', '..wWdeefeWw..', '...wweffeww..', '....llmmml...', '.............'],
}
FACE = dict(deg=-15, jaw=[(64, 25), (53.4, 27), (46.2, 36), (44, 48.6), (44.6, 58), (47.6, 66.6), (52.8, 75.6), (58.6, 82.6), (64, 84.4)], EYES=NEAR, cheeks=0.9, contour=1.3,
            iris=('#4a2810', '#8c5520', '#cc9436', '#f2d68a'), brow=('#6e3218', '#994f26'), blush=('#f2b592', '#e59c7f'), cheek=66,
            mouth=dict(o='#8a2c2e', r='#c4504a', p='#e0786a', h='#fac0ac'),
            nose=['..55.3..', '..5..3..', '..5..3..', '..5.....', '.366.3..', '.3665.3.', '.235532.', '..2112..'], ny=59,
            BROWS=dict(D.THICK, neutral=(43, ['....bbbbb....', '..bbbbbbbbbb.', '.bbb.....ccc.', '.b...........'])),
            MOUTH={'neutral': (1, ['..............o', 'o....rr.rr...oo', '.oorrrrrrrroo..', '...ooooooooo...', '....pphhppp....', '.....ppppp.....', '......sss......']),
                   'warm': (0, ['o...............o', 'oo...rrr.rrr...oo', '.ooorrrrrrrrrooo.', '...oZZZZZZZZZo...', '....ooooooooo....', '.....pphhppp.....', '......ppppp......', '.......sss.......']),
                   'laughing': (0, ['o...............o', 'oorrrrrr.rrrrrroo', '.oZZZZZZZZZZZZZo.', '..oZZZZZZZZZZZo..', '..ooMMMMMMMMMoo..', '...ooMMqqqMMoo...', '....rpppppppr....', '......pphpp......', '.......sss.......']),
                   'worried': (2, ['....rr.rr....', '..rrrrrrrrr..', '.ooooooooooo.', 'o..pphhppp..o', '....ppppp....', '.....sss.....']),
                   'afraid': (1, ['...rr.rr...', '..rrrrrrr..', '.ooZZZZZoo.', '.oMMMMMMMo.', '.oMMMMMMMo.', 'o.ooooooo.o', '...ppppp...', '....sss....']),
                   'cold': (2, ['....rr.rr....', '..rrrrrrrrr..', '.ooooooooooo.', '....pphpp....', '.....sss.....'])},
            lines=D.years(eye=0, fold=2, feet=3))

NIGHT = (RAMPS['glass'], RAMPS['hair'][1:] + list(FACE['blush']) + [FACE['mouth'][k] for k in 'orp'])


def body(f, mourn):
    r = f.ramps['green']
    f.form('torso', spline(TORSO), 'green', k=0.55)
    f.glow('torso', (51, 125), 10, 9, 0.7)
    f.plane('torso', [(38, 135), (49, 141), (62, 138), (66, 138), (79, 141), (90, 134), (90, 144), (77, 149), (51, 149), (38, 144)], -0.9, 1.7)
    f.creases('torso', [([(41, 147), (49, 153), (58, 155)], (2.0, 1.5, 0), 1.0), ([(87, 147), (80, 153), (72, 155)], (2.0, 1.5, 0), 1.0), ([(37, 122), (43, 130), (51, 133)], (1.8, 1.3, 0), 0.8)])
    f.form('belt', spline(both([(64, 163), (52, 161.6), (40.6, 159), (40, 166), (52, 169), (64, 170.4)])), 'belt' if not mourn else 'green', k=0.6, lower=0 if not mourn else -0.6, clip=['torso'], cast=((0, 1, 1.3),), cast_on=['torso'])
    for x, x1, w in ((47, 41, 2.2), (57, 54, 1.9), (72, 75, 2.1), (82, 89, 2.3)):
        f.wedge('torso', [(x1, 206), ((x + x1) / 2, 186), (x, 172)], (w * 1.3, w, 0), 1.2)
    f.wedge('torso', [(44, 206), (47, 188), (51, 174)], (2.2, 1.6, 0), -0.8)


def neckline(f, mourn):
    """an ordinary round neck with a white edge; in black a high collar"""
    q = [(47, 92), (46.6, 100), (50, 108), (57, 113.4), (64, 115)]
    if not mourn:
        D.neck(f, [(64, 78), (56, 78), (55.6, 89), (48, 94), (47.6, 100), (51, 107.4), (57.4, 112.4), (64, 114)], on=())
        f.fold('neck', [(61, 100), (56, 99.4), (50.4, 97.6)], w=2.6, d=0.9, lip=0.7, ends=(0.1, 0.4))
        f.fold('neck', [(67.6, 100), (73, 99.4), (78, 97.6)], w=2.6, d=0.9, lip=0.7, side=1, ends=(0.1, 0.4))
        f.form('trim', tube(both([(49, 90.6), (47.8, 100), (51, 108), (57.4, 113), (64, 114.4)])[:9], (1.9,) * 9, cap=False), 'linen', k=0.8, cast=((0, 1, 1.3), (0, -1, 0.8)), cast_on=['neck', 'torso'])
    else:
        D.neck(f, [(64, 78), (56, 78), (55.6, 90), (58, 96), (64, 98)], on=())
        f.form('trim', spline(both([(64, 91), (57, 89.6), (54.6, 87.6), (52.6, 93), (56, 98.6), (64, 100.6)])), 'green', k=0.6, lower=-0.5, cast=((0, 1, 1.2),), cast_on=['neck', 'torso'])
        r = f.ramps['green']
        f.ink([(64.6, 101), (65, 130), (64.6, 163)], r[0], on='torso')
        for y in range(108, 160, 10):
            f.form('bt%d' % y, oval((62.4, y), 1.3, 1.3), 'iron', k=0.8, lower=-0.6, cast=((1, 1, 1.0),), cast_on='torso')


LAMP = (53, 154)


def lantern(f, on):
    x, y = LAMP
    f.glow('torso', (x + 7, y + 4), 17, 21, 1.1)
    f.glow('armF', (x + 24, y + 22), 14, 8, 0.7)
    f.form('bail', tube([(x - 9.4, y - 8), (x - 9.6, y - 17), (x - 7, y - 20.6), (x, y - 21.8), (x + 7, y - 20.6), (x + 9.6, y - 17), (x + 9.4, y - 8)], (1.1,) * 7, cap=False), 'iron', k=0.9, cast=((1, 1, 1.0),), cast_on=on)
    f.form('cap0', spline([(x - 3.4, y - 16.6), (x + 3.4, y - 16.6), (x + 5, y - 13), (x + 11, y - 9), (x + 12, y - 5.6), (x + 12, y - 5.6), (x - 12, y - 5.6), (x - 12, y - 5.6), (x - 11, y - 9), (x - 5, y - 13)]), 'iron', k=0.6, cast=((1, 1, 1.2),), cast_on=on + ['bail'])
    f.form('gls', spline([(x - 9.6, y - 5.4), (x - 9.6, y - 5.4), (x + 9.6, y - 5.4), (x + 9.6, y - 5.4), (x + 10.4, y + 6), (x + 9, y + 16.6), (x + 9, y + 16.6), (x - 9, y + 16.6), (x - 9, y + 16.6), (x - 10.4, y + 6)]), 'glass', k=0.2, inner=RAMPS['iron'][0], cast=((1, 1, 0.9),), cast_on=on)
    f.glow('gls', (x, y + 6), 6, 9, 1.2)
    f.plane('gls', [(x - 12, y + 12), (x + 12, y + 12), (x + 12, y + 18), (x - 12, y + 18)], -0.8, 1.2)
    f.form('wick', tube([(x, y + 16.6), (x, y + 10)], (2.6, 2.4), cap=False), 'wax', k=0.7)
    f.form('flm', spline([(x + 0.4, y - 3), (x - 2.6, y + 3), (x - 3, y + 7.4), (x, y + 10.4), (x + 3, y + 7.4), (x + 2.4, y + 3)]), 'glass', k=0.1, lower=-1.2, inner=RAMPS['glass'][1], cast=())
    for a in (-5.6, 5.6):
        f.ink([(x + a, y - 5), (x + a * 1.1, y + 6), (x + a, y + 16)], RAMPS['iron'][1], on=['gls', 'wick'])
    f.form('foot', spline([(x - 11, y + 16), (x - 11, y + 16), (x + 11, y + 16), (x + 11, y + 16), (x + 12.4, y + 21.6), (x + 12.4, y + 21.6), (x - 12.4, y + 21.6), (x - 12.4, y + 21.6)]), 'iron', k=0.5, cast=((1, 2, 1.4),), cast_on=on)
    return ['bail', 'cap0', 'gls', 'foot', 'flm', 'wick']


def candle(f, on):
    x, y = LAMP[0], LAMP[1] + 1
    f.glow('torso', (x + 7, y - 22), 15, 14, 1.0)
    f.form('gls', tube([(x, y - 23), (x + 0.2, y), (x, y + 17)], (3.4, 3.4, 3.4), cap=False), 'wax', k=0.8, cast=((1, 1, 1.2),), cast_on=on)
    f.ink([(x - 2, y - 20), (x - 2, y - 14)], RAMPS['wax'][3], on='gls')
    f.form('flm', spline([(x + 0.4, y - 37), (x - 3, y - 30), (x - 2.8, y - 26), (x, y - 23.6), (x + 2.8, y - 26), (x + 3, y - 30)]), 'glass', k=0.2, lower=1.1, inner=RAMPS['glass'][0], cast=())
    f.glow('flm', (x, y - 27.4), 2.0, 3.4, 2.4)
    f.ink([(x, y - 26), (x, y - 23)], '#3a2a20', on=['flm', 'gls'], straight=True)
    f.form('foot', spline([(x - 13, y + 17), (x, y + 14.6), (x + 13, y + 17), (x + 11, y + 21), (x, y + 22.6), (x - 11, y + 21)]), 'gold', k=0.6, cast=((1, 2, 1.3),), cast_on=on)
    return ['gls', 'foot', 'flm']


def keys(f):
    """the keys of the house on an iron ring at her belt"""
    x, y = 84, 171
    on = ['torso', 'belt']
    a = [math.radians(t) for t in range(0, 361, 24)]
    g = RAMPS['gold']
    for dx, dy, w in ((-3, 16, 2.6), (3.6, 14, 2.4)):
        f.form('ky%d' % (dx > 0), tube([(x + dx * 0.4, y + 3), (x + dx, y + dy)], (1.2, 1.2), cap=False), 'gold', k=0.9, cast=((1, 1, 1.2),), cast_on=on)
        f.form('kb%d' % (dx > 0), [(x + dx, y + dy - 4), (x + dx + 4.4, y + dy - 4.4), (x + dx + 4.4, y + dy), (x + dx, y + dy + 0.6)], 'gold', k=0.5, lower=0.4, group='ky%d' % (dx > 0), cast=((1, 1, 1.0),), cast_on=on)
    f.ink([(x + 4.4 * math.cos(t), y + 4.4 * math.sin(t)) for t in a], [g[2], g[1], g[2], g[3], g[2]], on=on + ['ky0', 'ky1', 'kb0', 'kb1'])


CUFF = (8, 'green')                                          # turned back, of the dress's own cloth


def arms(f, mourn, turn):
    on = ['torso', 'belt', 'trim', 'neck'] + ['bt%d' % y for y in range(108, 160, 10)]
    A, B = turn(*SN, 0), turn(*SF, 0)
    r = (9.6, 8.8, 7.8, 6.8, 5.4)
    D.arm(f, 'armF', B, (113, 152), (84, 170.6), 'green', r, on, lower=0.35, cuff=CUFF)
    D.join(f, 1)
    onl = on + ['armF']
    lamp = (candle if mourn else lantern)(f, onl)
    # her far hand lies under it, the thumb along its foot
    x, y = LAMP
    K.slab(f, 'handF', [(86, 167), (80, 165.6), (73, 168), (66, 172), (62, 176), (65, 180), (73, 180.8), (81, 179), (87, 175)], on=onl + lamp, cut=SK0)
    K.fingers(f, 'handF', [[(69, 179), (59, 181.4), (49, 180.4)], [(67, 175.6), (56, 177.6), (45, 176.4)]], (2.4, 2.5, 2.1), on=onl + lamp, cut=SK0)
    K.fin(f, 'handF.t', [(75, 169), (69.6, 166.6), (64.6, 168.4)], (2.8, 2.6, 2.1), on=onl + lamp + ['handF'], cut=SK0)
    G.recuff(f, 'armF', 0.35)
    if mourn:
        D.arm(f, 'armN', A, (14, 152), (36, 155), 'green', r, on + lamp, cuff=CUFF)
        q = [[(47, 156), (53, 157), (55, 155.6)], [(48, 152), (54.4, 152.8), (56.4, 151.4)], [(48, 148), (54.4, 148.4), (56.4, 147)], [(47, 144.2), (53, 144), (55, 142.8)]]
        s = [(35, 146), (39, 142), (45, 141.4), (49.6, 144), (50.6, 149), (49.4, 155), (45, 158), (39, 156.6), (34, 154)]
        t = [(41, 144), (46, 139.4), (50.4, 137.4)]
        dx, dy = 1, 5
    else:
        # she carries it by its ring: the hand lies over the bar from behind, four fingers close down over it
        f.form('armN0', tube([(24, 128), (15.6, 151), (33, 138.6)], (7.0, 6.6, 5.0)), 'green', k=0.4, lower=1.2, group='armN')      # what one sees in the crook of a sharply bent arm
        D.arm(f, 'armN', A, (13.6, 153.6), (38.4, 134.4), 'green', (10.4, 10.0, 8.6, 7.4, 5.6), on + lamp, cuff=CUFF)
        s = [(35.6, 117.6), (40, 113), (46, 111.4), (54, 112), (59.6, 115), (61.6, 120), (60, 124.6), (52, 126), (44, 126), (39, 126.6), (36, 123)]
        q = [[(56.6, 118.4), (58.8, 124.6), (57.4, 129.4)], [(52.4, 117.6), (54, 125.4), (53.2, 130.6)], [(48, 118), (49.2, 125.8), (48.8, 130.8)], [(43.8, 119.4), (44.8, 125.6), (44.8, 129.6)]]
        t = [(39.6, 122), (41.6, 127), (45.6, 131.4)]
        dx, dy = 2, 7
    mv = lambda p: [(x + dx, y + dy) for x, y in p]
    q, s, t = [mv(p) for p in q], mv(s), mv(t)
    D.join(f, -1)
    K.slab(f, 'handN', s, on=on + lamp, cut=SK0)
    K.fingers(f, 'handN', q, (2.2, 2.3, 1.9), on=on + lamp, cut=SK0)
    if mourn:
        K.fin(f, 'handN.t', t, (2.6, 2.4, 1.9), on=on + lamp + ['handN'], cut=SK0)
    G.recuff(f, 'armN')


BACK = [(66, 16), (50, 20), (40, 32), (38, 48), (40, 64), (44, 78), (50, 90), (62, 96), (80, 96), (92, 84), (95, 64), (94, 44), (86, 26)]
LEFT = [(74, 16.6), (62, 13.6), (50, 16.6), (41, 25), (36.6, 37), (35.6, 50), (37, 62), (35, 74), (32.4, 84), (34, 95), (34, 95), (38.6, 90), (43.6, 91.6), (43.6, 91.6), (45.6, 81), (44.6, 71), (43.6, 61), (45, 50), (50, 40), (60, 31), (70, 24)]
FALL = [(70, 15.4), (82, 16.6), (92, 24), (98.4, 36), (100, 50), (98, 63), (99, 75), (104.4, 87), (108, 100), (107, 114), (102.6, 125), (103, 136), (97, 145), (97, 145), (96.6, 137), (90, 142.6), (90, 142.6), (89, 133), (83.4, 134), (83.4, 134), (83, 124), (86, 112), (88, 100), (86.4, 89),
        (85.6, 80), (86.6, 72), (87.6, 62), (87, 54), (85, 48.6), (80.6, 43), (77, 35), (73, 28), (70, 24)]
SWEEP = [(75, 16), (66, 18.4), (56, 23), (47.6, 31), (42.6, 41), (40.6, 51), (41, 60), (38, 69), (38, 69), (43.4, 66), (46.6, 59), (47.4, 50), (50, 42), (55, 35.4), (62, 30.4), (72, 25.6)]


def hair(f):
    on = ['face', 'neck', 'trim', 'torso', 'armF', 'armF.cuff2']
    f.mass('hFall', FALL, lower=0.1, on=on)
    f.wedge('hFall', [(96, 143), (98, 128), (99, 113), (96, 97)], (1.2, 2.2, 1.8, 0), 1.6)
    f.wedge('hFall', [(88, 137), (90, 121), (94, 106), (91, 92)], (1.2, 2.0, 1.6, 0), 1.6)
    f.wedge('hFall', [(103, 122), (104, 106), (100, 90)], (1.0, 1.7, 0), 1.3)
    f.wedge('hFall', [(88, 88), (90, 74), (91, 60), (86, 44)], (1.4, 2.0, 1.5, 0), 1.5)
    f.wedge('hFall', [(94, 78), (94.6, 62), (92, 45), (84, 30)], (1.4, 1.9, 1.3, 0), 1.3)
    f.wedge('hFall', [(92, 58), (89, 42), (80, 27)], (0, 1.8, 0), -1.4)
    f.wedge('hFall', [(94, 118), (97, 104), (93, 88), (92, 74)], (0, 1.8, 1.4, 0), -1.3)
    f.wedge('hFall', [(86, 128), (89, 114), (91.6, 102)], (0, 1.5, 0), -1.1)
    f.wedge('hFall', [(101, 128), (103.6, 112), (101, 98)], (0, 1.3, 0), -1.0)
    c = dict(group='hair', cast=(), clip=['hFall'])
    # her grey: strands that come and go, none of them runs all the way
    for n, q, w, low in (('stk', [(74, 18), (81.6, 25), (87, 36), (88.6, 49)], (0.2, 1.3, 1.6, 0), 0), ('stk2', [(80, 19.6), (87.6, 27), (92.6, 39), (93.4, 52), (92, 62)], (0, 1.0, 1.4, 1.0, 0), 0.4), ('stk3', [(88.8, 58), (88.4, 69), (90, 80), (93.6, 91)], (0, 1.3, 1.4, 0), 0.1),
                         ('stk4', [(97.4, 58), (96.6, 68), (99.4, 79), (103, 88)], (0, 0.8, 0.9, 0), 0.7), ('stk5', [(97, 92), (97.6, 102), (95, 114), (91, 125)], (0, 1.3, 1.3, 0), 0.3)):
        f.lock(n, q, w, 'streak', light=(0.4, 0.25, 0.7), lower=low, **c)
    f.mass('hLeft', LEFT, on=on)
    f.wedge('hLeft', [(39, 92), (40, 78), (40, 62), (43, 46)], (1.0, 1.9, 1.5, 0), 1.4)
    f.wedge('hLeft', [(37, 80), (39, 68), (38, 54)], (0, 1.2, 0), -0.9)
    f.wedge('hLeft', [(47, 32), (56, 22.6), (68, 17)], (0, 1.6, 0), 1.1)
    f.mass('hSweep', SWEEP, lower=-0.1, on=on + ['hLeft', 'hFall'])
    f.wedge('hSweep', [(41, 66), (44.6, 56), (47, 44), (55, 32), (66, 24)], (0.8, 1.3, 1.4, 1.2, 0), 1.3)
    f.wedge('hSweep', [(43, 49), (48, 36), (58, 26), (69, 19.6)], (0, 1.8, 1.7, 0), -1.4)
    f.wedge('hSweep', [(58, 32), (66, 25), (73, 20)], (0.8, 1.2, 0), 1.0)
    f.ink([(76, 16.6), (74.6, 22), (71.6, 27)], RAMPS['hair'][1], on=['hFall', 'hSweep', 'stk'])


EAR = dict(ear=[(47.6, 50), (44.8, 48.2), (42, 49.6), (41.2, 53.6), (42.2, 58.8), (44.6, 61.8), (47.4, 60.6)], earin=-1.4, earjoin=True, typed=True)
HOOP = (80.6, 66.4)


def hoop(f):
    D.stamp(f, ['.23.', '3..2', '3..1', '3..1', '.22.'], *HOOP, {str(k): RAMPS['gold'][k] for k in (1, 2, 3)}, ['hFall', 'face', 'neck', 'hBack', 'earF'])



def light(f, mourn):
    """her flame on what is near it: the hands, the inner side of both sleeves, the dress, and from below her throat and chin"""
    x, y = (LAMP[0], LAMP[1] + (6 if not mourn else -27))
    f.lamp = D.lit(f, (x, y), [(['handN'] + ['handN.f%d' % i for i in range(4)] + ['handN.t'], 5, 1.0), (['handF', 'handF.t'] + ['handF.f%d' % i for i in range(4)], 5, 1.0), (['armN', 'armN.cuff', 'armN.cuff2'], 6, 1.0),
                               (['armF', 'armF.cuff', 'armF.cuff2'], 6, 1.0), (['face'], 4, 1.2), (['neck'], 3, 0.8), (['trim'], 2, 1.1), (['hFall', 'stk3'], 4, 0.9)], R=100.0)
    d = np.hypot(f.X - x, (f.Y - y) * 0.9)
    m = f.where(['torso', 'belt'])
    f.lamp = np.maximum(f.lamp, m * np.floor(np.clip(1.0 - (d - 6) / 26, 0, 0.6) * 5 + 0.5) / 5)


_L = {}


def night(a, wear='day'):
    if wear not in _L:
        _L[wear] = build('neutral', wear).lamp
    return D.night(a, RAMPS, *NIGHT, lamp=_L[wear])


def build(look='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = D.Dame(dict(RAMPS, **(DARK if mourn else {})), MID, dict(INNER, **({k: '#0c0d14' for k in DARK} if mourn else {})), GAIN)
    if mourn:
        f.night()
    f.rough = 0.5
    f.matt = {'linen': (0.8, 0.5)}
    if mourn:
        f.matt['green'] = (0.8, 0.5)
    f.form('hBack', spline(BACK), 'hair', k=0.3, lower=2.0)
    f.slope = -1.4
    turn = f.chest(TORSO, -19)
    body(f, mourn)
    neckline(f, mourn)
    if not mourn:
        pass
    f.build = None
    f.slope = 0.0
    arms(f, mourn, turn)
    D.head(f, FACE, look, on=('neck', 'trim', 'torso'))
    T.jaw(f, ('neck',), reach=8.0)
    f.keep = f.where(['handF', 'handN'])
    hair(f)
    f.keep = None
    f.head(FACE['deg'], R=20.0, D=12.0)
    T.ear(f, EAR)
    f.build = None
    hoop(f)
    D.brow_over(f, FACE, look, ['hSweep', 'hLeft'])
    light(f, mourn)
    return f


if __name__ == '__main__':
    from PIL import Image
    a = sys.argv[1:]
    if a[0] == 'install':                                     # install [folder]
        D.install(sys.modules['__main__'], *a[1:2])
    else:                                                     # <out.png> [face] [clothes]
        Image.fromarray(build(*a[1:3]).render()).save(a[0])
