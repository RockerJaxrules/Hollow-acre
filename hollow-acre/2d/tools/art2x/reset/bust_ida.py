#!/usr/bin/env python3
"""bust_ida.py: Ida Hale's talk-box bust, 50, the pastor's younger sister. She plays the organ, and she bakes.

The same woman as her walking figure (spr/v3/people/ida.png): an ash blonde bob full at the jaw, a pink flower in it, blue eyes, a blue dress with a white round collar and
cuffs, a pink apron. She holds a pie she has just taken out. In mourning: black, no flower, the hymn book before her.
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

PID, NAME = 'ida', 'Ida'
RAMPS = {
    'skin': ['#653335', '#9c5c55', '#c98676', '#e8ad95', '#f7cbb1', '#fde1cc', '#fff2e4'],
    'hair': ['#5a4a45', '#83705f', '#ab987e', '#cfbf9f', '#e8dcc0', '#fbf5e2'],
    'silver': ['#7d7a80', '#a5a3a8', '#c9c8ca', '#e4e4e3', '#fbfbfa'],
    'dress': ['#142746', '#1f3f6c', '#2f5e95', '#4680b8', '#6ea4d2', '#a3cbe6'],
    'linen': ['#6d7086', '#a3a7ba', '#d0d2da', '#f0eee8', '#ffffff'],
    'apron': ['#7a3b50', '#ad6078', '#d88d9d', '#efb2b8', '#fbd3d1', '#fff0ea'],
    'petal': ['#7c2448', '#bb3f6a', '#e66f90', '#f7a5b4', '#ffd6d8'],
    'gold': ['#5a3616', '#a06a22', '#d9a63e', '#f6d878', '#fff6c8'],
    'crust': ['#4f2610', '#884a1b', '#bd752c', '#dc9c48', '#f0c277', '#fbe2ab'],
    'jam': ['#3d0a1c', '#6d1226', '#9c2230', '#c8463e'],
    'tin': ['#3b4354', '#667085', '#98a2b2', '#c8ced4', '#f1f3f2'],
    'book': ['#2a0b14', '#4b1420', '#6e2230', '#913743', '#b5575a'],
    'page': ['#8d7c66', '#c2b294', '#e6dcc0', '#f8f3e0'],
    'black': ['#101016', '#1b1b24', '#292a35', '#3a3b49', '#50525f', '#6a6c7a'],
}
MID = dict(silver=2.6, skin=4.1, hair=3.0, dress=2.8, linen=3.0, apron=2.9, petal=2.7, gold=2.4, crust=2.9, jam=1.8, tin=2.6, book=2.3, page=2.3, black=2.3)
GAIN = dict(silver=3.2, skin=3.3, hair=4.2, dress=4.0, linen=3.2, apron=3.6, petal=3.4, gold=4.0, crust=3.8, jam=2.4, tin=4.0, book=3.4, page=3.0, black=3.8)
INNER = dict(skin='#7e4540', hair='#5a4a45', dress='#142746', linen='#7f8398', apron='#7a3b50', petal='#7c2448', crust='#4f2610', tin='#3b4354', book='#2a0b14', black='#0c0d14')
DARK = dict(dress=RAMPS['black'])
SK0 = '#7e4540'

TORSO = both([(64, 90), (53, 91), (43, 95.4), (34, 100.6), (28, 108), (26, 119), (28, 133), (30.6, 146), (31.6, 158), (29, 172), (25, 188), (23, 208), (23, 208)])
NECK = [(64, 76), (55.4, 76), (55, 91), (58, 99), (64, 102)]
SN, SF = (31.4, 113.4), (96.6, 113.4)                              # the left one of the picture, the right one

NEAR = {
    'neutral': ['.............', '...sssssss...', '..sttttttts..', '....LLLLLL...', '..LLLdddLLLL.', '.LLWddddWWL..', '.l.WHddeWWl..', '..wWdeefWw...', '...wweffw....', '....lmmml....', '.............'],
    'warm': ['.............', '...sssssss...', '..sttttttts..', '.stttttttts..', '..LLLLLLLLL..', '.LLLLLLLLLLL.', 'L..WHddeWwl..', '...wdeefw....', '...mmmmmmm...', '....sssss....', '.............'],
    'laughing': D.SHUT,
    'worried': ['......ssss...', '....sstttss..', '...stttttts..', '....LLLLLLL..', '..LLLLLLLLLL.', '.LLwddddWWL..', '.l.WHddeWWl..', '..wWdeefWw...', '...wweffw....', '....lmmml....', '.............'],
    'afraid': ['.............', '...sssssss...', '...ttttttt...', '...LLLLLLL...', '.LLLLLLLLLLL.', '.LWWddddWWL..', '..WWHddeWWw..', '..wWdeefWw...', '...wWeffWw...', '....llmml....', '.............'],
    'cold': ['.............', '..sssssssss..', '.sttttttttss.', '.SSSSSSSSSSS.', '.LLLLLLLLLLL.', 'LLLwddddWLLL.', '.l.WHddeWwl..', '..wWdeefWw...', '...wweffw....', '....lmmml....', '.............'],
}
# a woman of fifty: a soft full cheek that has come down a little to the jaw, heavier lids, a smaller iris, thin lips, the fold of somebody who smiles
FACE = dict(deg=-14, contour=1.0, k=0.34, jaw=[(64, 28), (53.4, 30), (46.8, 38.6), (44.4, 50), (44.2, 58), (45.2, 66), (47.6, 73.4), (52.6, 80), (58.6, 83), (64, 83.8)], EYES=NEAR, cheeks=0.8,
            iris=('#1f416c', '#36699d', '#639ac6', '#a5cbe4'), brow=('#66523f', '#87705a'), browover=('#5c4838', '#7d6650'), blush=('#f3bba6', '#e9a795'), cheek=67,
            mouth=dict(o='#843c3c', r='#b65f59', p='#d6877b', h='#f3bcab'),
            nose=['..55.3..', '..5..3..', '..5..3..', '.35.....', '.366.3..', '.3665.3.', '.235532.', '..2112..'], ny=59,
            BROWS=dict(D.THIN, neutral=(42, ['.....bbbb....', '...bbbbbbbb..', '..bbbb..bbbb.', '.bb.......cc.']),
                       warm=(41, ['.....bbbb....', '...bbbbbbbb..', '..bbbb..bbbb.', '.bb.......cc.']), laughing=(40, ['.....bbbbb...', '...bbbbbbbb..', '..bbb....bbb.', '.bb.......cc.']),
                       afraid=(38, ['.........bbb.', '.......bbbbbb', '....bbbbbbb..', '..bbbbbb.....', '.bbb.........', '.b...........'], 0.6)),
            MOUTH={'neutral': (1, ['o...........o', '.o..rr.rr..o.', '.oorrrrrrroo.', '...ooooooo...', '....pphpp....', '.....sss.....']),
                   'warm': (1, ['oo...........oo', '.oo.rrr.rrr.oo.', '..orrrrrrrrro..', '...oZZZZZZZo...', '....ooooooo....', '....pphhppp....', '......sss......']),
                   'laughing': (0, ['o...............o', 'oo.rrrrr.rrrrr.oo', '.oZZZZZZZZZZZZZo.', '..oZZZZZZZZZZZo..', '..ooMMMMMMMMMoo..', '...ooMMqqqMMoo...', '....ooooooooo....', '......pphpp......', '.......sss.......']),
                   'worried': (2, ['....rr.rr....', '..rrrrrrrrr..', '.oorrooorroo.', 'oo.ooooooo.oo', '....phhpp....', '.....sss.....']),
                   'afraid': (1, ['...rr.rr...', '..rrrrrrr..', '.ooZZZZZoo.', '.oMMMMMMMo.', '.oMMMMMMMo.', '..ooooooo..', '...pphpp...', '....sss....']),
                   'cold': (2, ['...rr.rr...', '..rrrrrrr..', '.ooooooooo.', 'o..pphpp..o', '....sss....'])},
            lines=D.years(eye=0, fold=0, feet=3, jowl=3) + [(57, 67, '3'), (56, 68, '3'), (55, 69, '2'), (54, 70, '2'), (54, 71, '3'), (70, 67, '3'), (71, 68, '2'), (72, 69, '2'), (73, 70, '2'), (73, 71, '3'), (60, 80, '3'), (61, 81, '3'), (62, 81, '3'), (63, 81, '3'), (64, 81, '3'), (65, 80, '3')])

NIGHT = ((), RAMPS['hair'][2:] + list(FACE['blush']) + [FACE['mouth'][k] for k in 'orp'])


def body(f, mourn):
    r = f.ramps['dress']
    f.form('torso', spline(TORSO), 'dress', k=0.55)
    f.glow('torso', (50, 126), 11, 10, 0.6)
    f.plane('torso', [(36, 137), (48, 143), (62, 140), (66, 140), (80, 143), (92, 136), (92, 147), (76, 151), (52, 151), (36, 147)], -0.9, 1.8)
    f.ink([(65.4, 102), (66, 130), (65.6, 158)], r[1], on='torso')
    for y in (114, 126, 138, 150):
        f.form('bt%d' % y, oval((63, y), 1.6, 1.6), 'linen' if not mourn else 'tin', k=0.8, lower=0.4, cast=((1, 1, 1.0),), cast_on='torso')
    f.creases('torso', [([(38, 124), (44, 131), (52, 133)], (1.9, 1.4, 0), 0.9), ([(90, 124), (84, 131), (77, 133)], (1.9, 1.4, 0), 0.9)])
    if not mourn:
        f.form('apron', spline(both([(64, 156), (50, 157), (35, 159), (24, 172), (19, 188), (17, 208), (17, 208), (64, 208)])), 'apron', k=0.45, clip=['torso'], body=[spline(TORSO)], cast=((0, -1, 0.8),), cast_on='torso')
        f.form('sash', spline(both([(64, 154), (50, 155), (36.6, 158), (34.6, 163), (48, 162.6), (64, 161.6)])), 'apron', k=0.7, lower=0.4, clip=['torso', 'apron'], cast=((0, 1, 1.2),), cast_on=['apron'])
        for x, x1, w in ((45, 40, 2.2), (57, 55, 2.0), (71, 73, 2.2), (82, 88, 2.4)):
            f.wedge('apron', [(x1, 206), ((x + x1) / 2, 182), (x, 163)], (w * 1.3, w, 0), 1.1)
    else:
        f.form('sash', spline(both([(64, 155), (50, 155), (36.6, 153), (34.6, 158), (48, 160.6), (64, 160.6)])), 'dress', k=0.7, lower=-0.5, clip=['torso'], cast=((0, 1, 1.2),), cast_on=['torso'])
        for x, x1, w in ((45, 40, 2.2), (57, 55, 2.0), (71, 73, 2.2), (82, 88, 2.4)):
            f.wedge('torso', [(x1, 206), ((x + x1) / 2, 182), (x, 163)], (w * 1.3, w, 0), 1.1)


def collar(f, mourn):
    m = 'linen'
    for n, q, low in (('F', D.G.F.mir, 0.25), ('N', lambda p: p, 0.0)):
        f.form('col' + n, spline(q([(54.6, 88), (54.6, 88), (48, 92.6), (45, 98), (48, 104.6), (55, 107.6), (61.6, 105.6), (64, 101.4), (64, 101.4), (58, 97)])), m, k=0.35, lower=low, cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'neck'])
        f.ink(q([(47.4, 98.4), (50, 103), (55.4, 105.4), (60.6, 103.8)]), f.ramps[m][2], on='col' + n)
    f.form('pin', oval((64, 103.4), 2.6, 2.4), 'gold', k=0.8, cast=((0, 1, 1.2),), cast_on=['colN', 'colF', 'torso'])


PIE = (62, 160)


def pie(f):
    x, y = PIE
    on = ['torso', 'apron', 'sash', 'armN', 'armF', 'bt150', 'bt138']
    f.form('dish', spline([(x - 31, y + 1), (x - 31, y + 1), (x + 31, y + 1), (x + 31, y + 1), (x + 27, y + 9), (x + 23, y + 14.4), (x + 12, y + 17), (x, y + 17.6), (x - 12, y + 17), (x - 23, y + 14.4), (x - 27, y + 9)]), 'tin', k=0.55, cast=((1, 2, 1.4), (2, 4, 0.9)), cast_on=on)
    f.form('jam', oval((x, y), 29, 7.6), 'jam', k=0.1, lower=0.3)
    r = f.ramps['jam']
    # the lattice: strips that run over the dome both ways
    bend = lambda t: -3.4 * (1 - t * t)
    for i, a in enumerate((-19, -9, 1, 11, 21)):
        f.form('la%d' % i, tube([(x + a - 7, y + 6.8 * math.sqrt(max(1 - ((a - 7) / 29) ** 2, 0))), (x + a, y - 2.6), (x + a + 7, y - 7.0 * math.sqrt(max(1 - ((a + 7) / 29) ** 2, 0)))], (2.0, 1.9, 1.5), cap=False), 'crust', k=0.7, group='l%d' % i, clip=['jam', 'la0', 'la1', 'la2', 'la3'], cast=((1, 1, 1.0),), cast_on=['jam'])
    for i, a in enumerate((-17, -7, 3, 13, 23)):
        f.form('lb%d' % i, tube([(x + a - 8, y - 7.0 * math.sqrt(max(1 - ((a - 8) / 29) ** 2, 0))), (x + a, y - 2.0), (x + a + 7, y + 6.8 * math.sqrt(max(1 - ((a + 7) / 29) ** 2, 0)))], (1.5, 1.9, 2.0), cap=False), 'crust', k=0.7, group='m%d' % i, clip=['jam', 'la0', 'la1', 'la2', 'la3', 'la4'], cast=((1, 1, 1.0),), cast_on=['jam', 'la0', 'la1', 'la2', 'la3', 'la4'])
    # the crimped rim: small rounds, the back ones first
    n = 26
    a = sorted((2 * math.pi * i / n for i in range(n)), key=lambda t: math.sin(t))
    for i, t in enumerate(a):
        f.form('cr%d' % i, oval((x + 30 * math.cos(t), y + 7.8 * math.sin(t)), 3.8, 2.7), 'crust', k=0.75, lower=0.35 if math.sin(t) < 0 else -0.1, group='cr%d' % (i % 3), inner=RAMPS['crust'][1], cast=((0, 1, 1.0),), cast_on=['jam', 'dish', 'la0', 'la1', 'la2', 'la3', 'la4', 'lb0', 'lb1', 'lb2', 'lb3', 'lb4'] + on)


def book(f):
    """her hymn book, held up before her in both hands"""
    x, y = 62, 146
    on = ['torso', 'sash', 'bt126', 'bt138', 'bt150', 'armN', 'armF']
    f.form('pg', [(x - 14, y - 21), (x + 16.6, y - 21), (x + 16.6, y + 20), (x - 14, y + 20)], 'page', k=0.1, lower=0.4, cast=((1, 2, 1.4), (3, 4, 0.8)), cast_on=on)
    f.form('bk', [(x - 16, y - 20), (x + 14, y - 20), (x + 14, y + 22), (x - 16, y + 22)], 'book', k=0.12, cast=((1, 1, 1.2),), cast_on=['pg'] + on)
    f.plane('bk', [(x - 17, y - 21), (x - 12, y - 21), (x - 12, y + 23), (x - 17, y + 23)], -0.8, 0.3)
    f.glow('bk', (x - 4, y - 10), 9, 8, 0.8)
    g = f.ramps['gold']
    f.px('\n'.join(['%d %d aabb' % (y - 12 + i, x - 3) for i in range(18)] + ['%d %d aaaaabbbbb' % (y - 7 + i, x - 6) for i in range(3)]), dict(a=g[2], b=g[1]), on='bk')
    f.ink([(x - 10, y - 17.4), (x + 11, y - 17.4), (x + 11, y + 19), (x - 10, y + 19), (x - 10, y - 17.4)], g[1], on='bk', straight=True)


def arms(f, mourn, turn):
    on = ['torso', 'apron', 'sash', 'colN', 'colF', 'bt114', 'bt126', 'bt138', 'bt150']
    A, B = turn(*SN, 0), turn(*SF, 0)
    r = (11.0, 10.4, 9.4, 8.2, 6.2)
    if mourn:
        D.arm(f, 'armN', A, (15.6, 153), (37, 164), 'dress', r, on, cuff=(5, 'linen'))
        D.arm(f, 'armF', B, (113.6, 153), (91, 163.6), 'dress', r, on, lower=0.35, cuff=(5, 'linen'))
    else:
        D.arm(f, 'armN', A, (13.6, 151), (23.4, 171), 'dress', r, on, cuff=(5, 'linen'))
        D.arm(f, 'armF', B, (114.6, 151), (103, 171.4), 'dress', r, on, lower=0.35, cuff=(5, 'linen'))
    D.join(f, -1)
    D.join(f, 1)
    if mourn:
        book(f)
        on = on + ['bk', 'pg']
        # one hand under the lower edge, one round the far edge: thumbs in front
        K.slab(f, 'handN', [(35, 160), (40, 157), (45, 158.6), (47.6, 163), (47, 168.6), (42, 171.6), (36, 169.6)], on=on, cut=SK0)
        K.fingers(f, 'handN', [[(44, 169), (52, 171), (58.6, 170.6)], [(45.6, 165.6), (54, 167.6), (62, 167)], [(45.6, 162), (54, 163.6), (61, 163)]], (2.3, 2.5, 2.1), on=on, cut=SK0)
        K.fin(f, 'handN.t', [(42, 160.4), (46.6, 154.6), (51, 151.6)], (2.8, 2.6, 2.1), on=on + ['handN'], cut=SK0)
        K.slab(f, 'handF', [(93, 159), (87, 156.6), (81, 157.4), (77, 161.6), (77, 167), (81, 170.4), (87, 170), (93, 168)], on=on, cut=SK0)
        K.fingers(f, 'handF', [[(82, 168.4), (74, 169.6), (68, 168.8)], [(80, 164.6), (71.6, 165.4), (66, 164.4)], [(80, 160.8), (72.6, 160.8), (67.6, 159.6)]], (2.3, 2.5, 2.1), on=on + ['handN'], cut=SK0)
        K.fin(f, 'handF.t', [(84, 159), (79.6, 153.4), (75.6, 150)], (2.8, 2.6, 2.1), on=on + ['handF'], cut=SK0)
    else:
        pie(f)
        x, y = PIE
        on = on + ['dish'] + ['cr%d' % i for i in range(26)]
        # both hands carry the dish from the sides: the fingers below it, the thumbs on its rim
        K.slab(f, 'handN', [(20.6, 169), (25, 166.6), (31, 167), (35.6, 170), (37, 174.6), (34, 178.6), (28, 179), (22, 176)], on=on, cut=SK0)
        K.fingers(f, 'handN', [[(29, 177), (36, 181), (42, 182)], [(32, 174.6), (40, 178), (47, 179)], [(34, 171.6), (42, 174.4), (49.6, 175.4)]], (2.3, 2.5, 2.1), on=on, cut=SK0)
        K.fin(f, 'handN.t', [(27, 169.6), (31, 163.6), (36, 161)], (2.9, 2.7, 2.2), on=on + ['handN'], cut=SK0)
        K.slab(f, 'handF', [(105.6, 169), (100, 166.6), (94, 167), (89.4, 170), (88, 174.6), (91, 178.6), (97, 179), (104, 176)], on=on, cut=SK0)
        K.fingers(f, 'handF', [[(96, 177), (89, 181), (83, 182)], [(93, 174.6), (85, 178), (78, 179)], [(91, 171.6), (83, 174.4), (75.6, 175.4)]], (2.3, 2.5, 2.1), on=on, cut=SK0)
        K.fin(f, 'handF.t', [(98, 169.6), (94, 163.6), (89, 161)], (2.9, 2.7, 2.2), on=on + ['handF'], cut=SK0)
    G.recuff(f, 'armN')
    G.recuff(f, 'armF', 0.35)


Z = lambda q: [(64.6 + (x - 64.6) * 0.945, 82 + (y - 82) * 0.955) for x, y in q]       # the hair sits closer to a smaller head
BACK = Z([(64, 15), (46, 20), (37, 34), (35, 52), (37, 68), (43, 80), (56, 86), (72, 86), (85, 80), (91, 68), (93, 52), (91, 34), (82, 20)])
LEFT = Z([(72, 14), (58, 12.6), (46, 16.6), (37.6, 26), (33, 39), (31.6, 53), (32.4, 66), (36.6, 76), (43.6, 81), (50, 79.6), (50, 79.6), (46.6, 75), (44.6, 68), (44.4, 58), (46.4, 48), (52, 39), (61, 31), (70, 25)])
SWEEP = Z([(74, 15), (66, 21), (56, 27), (48, 35), (43.6, 45), (42.4, 53), (42.4, 53), (46.4, 45.4), (51, 41.6), (51, 41.6), (52, 43), (59, 37.6), (59, 37.6), (61, 38.6), (69, 33.4), (76, 26), (78, 19)])
RIGHT = Z([(70, 13.6), (81, 15), (91, 22), (97, 34), (99, 49), (98.6, 62), (96, 73), (90, 80.6), (82, 83), (75, 80.6), (75, 80.6), (80, 77), (83, 70), (84.4, 61), (84.4, 51), (82, 42), (78, 34), (73, 26)])


def hair(f, mourn):
    on = ['face', 'neck', 'colN', 'colF', 'torso', 'armN', 'armF']
    f.mass('hR', RIGHT, lower=0.3, on=on)
    f.wedge('hR', [(80, 81), (87, 74), (90, 62), (89, 48)], (1.2, 2.0, 1.6, 0), 1.5)
    f.wedge('hR', [(88, 79), (94, 70), (95.4, 58)], (1.0, 1.6, 0), 1.2)
    f.wedge('hR', [(85, 56), (85, 44), (80, 32), (74, 24)], (1.4, 1.8, 1.3, 0), 1.3)
    f.wedge('hR', [(92, 46), (89, 33), (80, 22)], (0, 2.2, 0), -1.4)
    f.wedge('hR', [(93, 72), (93, 60), (92, 50)], (0, 1.5, 0), -1.0)
    f.wedge('hR', [(84, 78), (88, 68), (87.6, 56)], (0, 1.3, 0), -0.9)
    f.wedge('hR', [(80, 74), (84.6, 66), (84, 54)], (0, 1.3, 0), -1.3)
    for n, q, w in (('sv1', [(72, 19), (80, 25), (85.6, 36), (87, 48)], (0.2, 1.3, 1.4, 0)), ('sv2', [(91.6, 44), (92.6, 56), (90, 68)], (0, 1.1, 0))):
        f.lock(n, q, w, 'silver', light=(0.4, 0.3, 0.6), group='hair', cast=(), clip=['hR'])
    f.mass('hL', LEFT, on=on)
    f.wedge('hL', [(45, 78), (40, 68), (38.6, 54), (42, 40)], (1.2, 2.0, 1.6, 0), 1.4)
    f.wedge('hL', [(36, 70), (34.4, 58), (36, 44)], (0.8, 1.4, 0), 1.0)
    f.wedge('hL', [(36, 52), (40, 36), (50, 24), (62, 17)], (0, 2.3, 2.0, 0), -1.5)
    f.wedge('hL', [(42, 70), (41, 58), (43, 47)], (0, 1.4, 0), -1.0)
    f.wedge('hL', [(44, 34), (54, 23), (67, 16.6)], (0, 1.5, 0), 1.0)
    f.lock('sv3', [(45, 77), (39.6, 68), (37.4, 58)], (0, 1.2, 0), 'silver', light=(0.4, 0.3, 0.6), group='hair', cast=(), clip=['hL'])
    f.mass('hS', SWEEP, lower=-0.1, on=on + ['hL', 'hR', 'sv1'])
    f.wedge('hS', [(46, 49), (50, 39), (60, 29), (72, 21)], (1.0, 1.6, 1.4, 0), 1.3)
    f.wedge('hS', [(63, 39.6), (70, 31), (75, 22)], (1.2, 1.5, 0), 1.2)
    f.wedge('hS', [(47, 41), (54, 32), (65, 24)], (0, 1.7, 0), -1.3)
    f.wedge('hS', [(57, 41), (65, 32), (73, 23)], (0, 1.4, 0), -1.0)
    if not mourn:                                             # the pink flower over her far temple
        c = (40.6, 46)
        for i in range(6):
            a = 2 * math.pi * (i + 0.2) / 6
            f.form('fp%d' % i, tube([(c[0] + 1.6 * math.cos(a), c[1] + 1.6 * math.sin(a)), (c[0] + 5.4 * math.cos(a), c[1] + 5.4 * math.sin(a))], (2.0, 3.0)), 'petal', k=0.7, group='fp%d' % (i % 3), cast=((1, 1, 1.0),), cast_on=['hL', 'hS'])
        f.form('fe', oval(c, 2.2, 2.2), 'gold', k=0.8, cast=((1, 1, 0.8),), cast_on=['fp%d' % i for i in range(6)])


def night(a, wear='day'):
    """the moon does not turn her grey: blonde stays blonde"""
    o, c = D.night(a, RAMPS, *NIGHT), RAMPS['hair']
    for k in range(6):
        m = (a[..., :3] == np.array(D.rgb(c[k]))).all(-1)
        o[m, :3] = np.clip(o[m, :3].astype(int) + (13 + 2 * k, 6 + k, -10 - 3 * k), 0, 255)
    return o


def build(look='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = D.Dame(dict(RAMPS, **(DARK if mourn else {})), MID, dict(INNER, **({k: '#0c0d14' for k in DARK} if mourn else {})), GAIN)
    if mourn:
        f.night()
    f.rough = 0.6
    f.matt = {'linen': (0.8, 0.5)}
    if mourn:
        f.matt['dress'] = (0.8, 0.5)
    f.form('hBack', spline([(x, y + 3) for x, y in BACK]), 'hair', k=0.3, lower=2.0)
    f.slope = -1.2
    turn = f.chest(TORSO, -18)
    body(f, mourn)
    f.build = None
    f.form('colI', spline([(51.6, 91), (55, 87), (73, 87), (76.6, 91), (74, 99), (68, 104), (60, 104), (53.6, 99)]), 'linen', k=0.3, lower=1.7, cast=())
    D.neck(f, [(64, 76), (55.4, 76), (54.8, 90), (57.6, 98), (64, 101.4)], on=('hBack', 'colI'))
    f.plane('neck', [(66, 76), (76, 76), (76, 104), (66, 104), (69, 94)], -0.9, 1.0)
    f.fold('neck', [(58.6, 88), (60, 94), (62.6, 99)], w=2.2, d=0.9, lip=0.6, ends=(0.2, 0.1))
    f.fold('neck', [(69, 89), (67.4, 95), (65, 99)], w=2.2, d=0.9, lip=0.5, side=-1, ends=(0.2, 0.1))
    f.build = turn
    collar(f, mourn)
    f.build = None
    f.slope = 0.0
    arms(f, mourn, turn)
    f.at = (0, 3)                                             # a short neck: she carries her head low
    D.head(f, FACE, look, on=('neck', 'colN', 'colF', 'pin', 'torso'))
    T.jaw(f, ('neck', 'colI'), deep=2.6, over=0.5, reach=9.0)
    hair(f, mourn)
    D.brow_over(f, FACE, look, ['hS', 'hL'])
    f.at = (0, 0)
    return f


if __name__ == '__main__':
    from PIL import Image
    a = sys.argv[1:]
    if a[0] == 'install':                                     # install [folder]
        D.install(sys.modules['__main__'], *a[1:2])
    else:                                                     # <out.png> [face] [clothes]
        Image.fromarray(build(*a[1:3]).render()).save(a[0])
