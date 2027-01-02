#!/usr/bin/env python3
"""AGNES's bust (id agnes, old), on the brush box (bust_men.Fig), the women's head (bust_lady.py) and the arm sheet (bust_arms.py), after her
walking figure: white hair swept up into a bun with a teal band, blue eyes over half-moon glasses, a knitted teal shawl with a gold brooch
over a white collar and a plum dress, her hands folded. At a funeral she wears black and holds a gray shawl closed over a handkerchief.

  python3 bust_agnes.py one <out.png> [look] [day|mourning]
  python3 bust_agnes.py bare <out.png>        head, neck and arms, the trunk a plain form
  python3 bust_agnes.py install <folder>      the four sheets of six faces
  python3 bust_agnes.py judge <folder>        the critics' folder
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_arms as A  # noqa: E402
import bust_lady as W  # noqa: E402
from bust_kit import both, judge  # noqa: E402
from bust_lady import Lady, eyes  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

RAMPS = {
    'skin': ['#7a4434', '#a95e4c', '#d08a72', '#e2a688', '#f1c3a4', '#fbdcc0', '#fff0de'],
    'hair': ['#4a4658', '#76728a', '#a09db2', '#c6c3cc', '#e4e1de', '#f8f5ec', '#ffffff'],
    'plum': ['#22143a', '#38234f', '#513468', '#6d4c88', '#8b68a6', '#a98ac0'],
    'teal': ['#17323c', '#275059', '#3f7274', '#5f9690', '#86b8ab', '#aed6c6'],
    'black': ['#0b0a10', '#14131b', '#1f1e29', '#2b2a37', '#3b3a4a', '#515062'],
    'slate': ['#22212a', '#36353f', '#4e4c58', '#686672', '#84828d', '#a19fa8'],
    'linen': ['#8a8a9e', '#b0b0c4', '#d2d2de', '#eceaea', '#fbf8f2', '#ffffff'],
    'gold': ['#6e451c', '#b07c2a', '#e2b448', '#f8e08a'],
    'gray': ['#34323e', '#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a', '#9a98b0'],
}
MID = {'skin': 4.0, 'hair': 3.7, 'plum': 2.5, 'teal': 2.8, 'black': 2.4, 'slate': 2.7, 'linen': 3.4, 'gold': 2.0, 'gray': 2.8}
GAIN = {'skin': 3.4, 'hair': 4.2, 'plum': 3.8, 'teal': 3.8, 'black': 3.8, 'slate': 3.6, 'linen': 3.0, 'gold': 3.0, 'gray': 3.4}
INNER = {'skin': '#7a4434', 'hair': '#5e5a70', 'plum': '#22143a', 'teal': '#17323c', 'black': '#08070b', 'slate': '#1a1920', 'linen': '#8a8a9e'}
LEAN = 0                                                                       # the head is held straight: both eyes on one row
SL, SR = (34.4, 109.0), (94.0, 107.6)                                          # rounder, lower shoulders than the young women's
HEAD = both([(64, 27), (52, 30), (46, 41), (44.4, 53), (44.8, 63), (46.6, 70.6), (50, 76.6), (55.6, 80.4), (59.6, 82.2), (64, 82.8)])
TRUNK = [(57, 80), (56.4, 90), (50.6, 95.4), (42, 98.6), (34.6, 102.6), (30.4, 108.6), (33, 118), (37, 127), (38.6, 137), (38.8, 147), (37.6, 157), (35, 168), (32.8, 180), (31.6, 193), (31, 208), (31, 208),
         (97, 208), (97, 208), (96.4, 193), (95, 180), (92.6, 168), (90, 157), (88.8, 147), (89, 137), (90.6, 127), (94.6, 117), (98, 107), (94, 101.4), (86, 97.4), (77, 94), (71.6, 89), (71, 80)]


# ---- the dress, the collar, the shawl
def dress(f, m):
    f.form('dress', spline([(50, 90), (54, 88), (64, 91), (74, 87.6), (78, 90), (87, 96), (96, 102), (98, 108), (94, 118), (90, 128), (89, 138), (89, 148), (90.4, 158), (93, 169), (95.4, 181), (97, 208), (97, 208),
                            (30, 208), (30, 208), (32.4, 180), (34.8, 168), (37.4, 157), (38.6, 147), (38.4, 137), (36.8, 127), (32.6, 118), (30, 109), (34, 102), (42, 97.6)]), m, k=0.55, body=[spline(TRUNK)], cast=())
    f.plane('dress', [(80, 100), (100, 100), (100, 208), (84, 208), (82, 170), (80, 140)], -0.8, 3.0)
    for q, s, d in (([(52, 158), (48, 176), (44, 206)], 1, 1.7), ([(60, 160), (58, 182), (57, 206)], 1, 1.5), ([(72, 160), (76, 182), (78, 206)], -1, 1.5), ([(80, 157), (85, 176), (89, 206)], -1, 1.7)):
        f.fold('dress', q, w=6, d=d, lip=0.9, side=s, ends=(0.05, 0.05))
    f.fold('dress', [(42, 150), (52, 154), (64, 155), (76, 153.6), (87, 149)], w=4, d=1.4, lip=0.6, ends=(0.1, 0.1))       # drawn in a little at the waist, no belt
    f.ink([(65.4, 120), (65.8, 140), (65.6, 156), (66, 206)], RAMPS[m][1], on='dress')
    for i, y in enumerate((139, 152)):
        f.form('btn%d' % i, oval((62.6, y), 1.6, 1.7), m, k=0.9, lower=-1.2, cast=((0, 1, 1.0),), cast_on=['dress'])


def collar(f):
    on = ['dress', 'torso', 'shL', 'shR']
    for n, q, low in (('coR', [(72, 81), (78, 84.6), (82.6, 91), (81, 97.6), (74.6, 100.6), (68, 101), (65.4, 98), (66, 93.4), (70, 88)], 0.35),
                      ('coL', [(56, 81.6), (50, 86), (46.4, 92.6), (48.4, 99), (55, 102), (61.6, 102), (64.8, 98.6), (63.6, 93.6), (59, 89)], 0.0)):
        f.form(n, spline(q), 'linen', k=0.4, lower=low + 0.3, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=on)
    for n, q in (('coL', [(48.6, 92), (50, 98), (56, 100.4), (62.6, 100.2)]), ('coR', [(80.6, 91), (79.6, 96), (74, 98.8), (67.4, 99)])):                       # a stitched hem
        f.ink(q, RAMPS['linen'][1], on=n)
    f.fold('coL', [(56, 84), (53, 92), (54, 100)], w=3, d=0.9, lip=0.4, ends=(0.2, 0.3))
    f.fold('coR', [(73, 83), (76, 91), (74.6, 98)], w=3, d=0.9, lip=0.4, side=-1, ends=(0.2, 0.3))


# each half: from the neck over the shoulder to the elbow and along the lower edge up to the brooch
SHAWL_L = [(54, 85), (45, 91), (35.6, 96.6), (27, 103.6), (21.6, 113), (18.6, 124), (17.4, 134), (18.6, 143), (18.6, 143), (28, 142.6), (38, 139), (48, 133), (57, 126.4), (66, 120), (66, 120), (65, 111), (60, 101), (55, 93)]
SHAWL_R = [(74, 84), (83, 90), (92.4, 95), (101, 101.6), (106.6, 111), (109.8, 122), (111, 132), (110, 141), (110, 141), (101, 141), (91, 137.6), (81, 132), (72, 126), (63, 120), (63, 120), (65.6, 111), (70, 101), (73.6, 92)]
EDGE_L = [(17.4, 141.4), (28, 141.4), (38, 137.6), (48, 131.6), (57, 125), (64.6, 119.4)]
EDGE_R = [(111, 139.4), (101, 139.6), (91, 136.2), (81, 130.6), (72, 124.6), (65, 119.6)]


def shawl(f, m, day):
    on = ['dress', 'torso', 'sleeveL', 'sleeveR', 'btn0']
    dk = RAMPS[m][1]
    for n, q, e, low, s in (('shR', SHAWL_R, EDGE_R, 0.45, -1), ('shL', SHAWL_L, EDGE_L, 0.0, 1)):
        # the fringe hangs from the edge in bunches of unequal length
        E = np.array(e)
        t = np.r_[0, np.cumsum(np.hypot(*np.diff(E, axis=0).T))]
        for i, u in enumerate((2.2, 7.6, 12.4, 17.8, 23, 27.6, 33, 38, 43.4)):
            x, y = np.interp(u, t, E[:, 0]), np.interp(u, t, E[:, 1])
            L = (8.4, 9.6, 8.0, 9.4, 8.6, 9.8, 8.4, 9.0, 7.6)[i]
            f.form('%s.t%d' % (n, i), tube([(x, y), (x + 0.3 * s, y + L * 0.55), (x + (0.9, -0.6, 0.5)[i % 3], y + L)], (1.5, 2.0, 1.3)), m, k=0.7, group=n + 't', lower=low + 0.7, cast=((s, 1, 1.0),), cast_on=on)
        f.form(n, spline(q), m, k=0.65, lower=low, cast=((s, 1, 1.4), (s * 2, 3, 0.8)), cast_on=on + ['shR'])
        f.weft(n, e, pitch=4.6, w=1.3, d=0.55, across=False)                                                    # the knit: soft ridges along the lower edge
        f.form(n + 'e', tube(e, (2.9, 2.9, 2.9, 2.8, 2.6, 2.2), cap=False), m, k=0.9, lower=low - 0.25, cast=((0, 1, 1.3),), cast_on=[n] + ['%s.t%d' % (n, i) for i in range(9)] + on)
        for u in np.arange(3, t[-1] - 2, 4.2):
            x, y = np.interp(u, t, E[:, 0]), np.interp(u, t, E[:, 1])
            f.ink([(x - 0.8 * s, y - 1.6), (x + 0.8 * s, y + 1.4)], dk, on=n + 'e')
    for on_, q, d, s in (('shL', [(63, 116), (52, 119), (40, 119), (28, 114)], 2.2, 1), ('shL', [(62, 120), (50, 127), (37, 131), (24, 131)], 1.8, 1), ('shL', [(59, 106), (50, 105), (41, 106)], 1.3, 1),
                         ('shR', [(66, 116), (77, 118), (89, 117), (101, 112)], 2.2, -1), ('shR', [(68, 120), (80, 126), (92, 129.6), (105, 129.6)], 1.8, -1), ('shR', [(70, 106), (79, 104), (88, 104.6)], 1.3, -1)):
        f.fold(on_, q, w=8, d=d, lip=0.9, side=s, ends=(0.02, 0.6))
    f.glow('shL', (33, 107), 10, 8, 0.8, rot=-35)
    f.form('bro', oval((64.6, 118.4), 4.4, 3.7), 'gold', k=0.9, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['shL', 'shR', 'shLe', 'shRe', 'dress'])
    f.form('stone', oval((64.6, 118.2), 2.2, 1.8), 'teal' if day else 'black', k=0.8, lower=0.4, cast=())


def kerchief(f):
    """a folded handkerchief that hangs soft from her thumb: broad quiet folds, one rounded corner lower than the other"""
    on = ['dress', 'shL', 'shR', 'shLe', 'shRe', 'sleeveL', 'sleeveR', 'handR'] + ['%s.t%d' % (n, i) for n in ('shL', 'shR') for i in range(9)]
    f.form('cloth.b', spline([(66, 131), (74, 127.6), (84, 128.6), (89.6, 133), (90.4, 142), (88.6, 151), (82, 153), (77, 145), (70, 139)]), 'linen', k=0.5, lower=1.1, cast=((1, 1, 1.3), (1, 2, 0.6)), cast_on=on)
    f.form('cloth', spline([(63.4, 131), (69, 127.4), (77, 129), (82.6, 133.6), (84.4, 142), (83, 152), (79.6, 160), (72.6, 158.4), (68.4, 150), (64.4, 140)]), 'linen', k=0.5, group='cloth', cast=((1, 1, 1.2),), cast_on=on + ['cloth.b'])
    for q, d in (([(69, 134), (73, 144), (75, 158)], 1.3), ([(72, 132.6), (79, 140), (81.6, 152)], 1.1)):
        f.fold('cloth', q, w=5, d=d, lip=0.7, ends=(0.15, 0.1))


def cuff(f, s, at, pose, m, on, lower=0.0):
    A.cuff(f, pose, s, at, m, a=3.4, b=-0.8, lower=lower, on=on)


def arms(f, wear):
    on = ['torso', 'dress', 'btn1']
    if wear == 'bare':
        for s, at in (('R', SR), ('L', SL)):
            A.arm(f, 'clasp', s, at, lower=0.3 * (s == 'R'))
        A.clasp(f, 64.2, 174, on=on)
        return
    m = 'plum' if wear == 'day' else 'black'
    if wear == 'day':
        for s, at in (('R', SR), ('L', SL)):
            A.sleeve(f, 'clasp', s, at, m, d=2.0, on=on, lower=0.3 * (s == 'R'))
        A.clasp(f, 64.2, 174, on=on)
        for s, at in (('R', SR), ('L', SL)):
            cuff(f, s, at, 'clasp', 'linen', ['cL', 'cR', 'cL.t'], 0.3 * (s == 'R'))
        shawl(f, 'teal', True)
        return
    A.sleeve(f, 'hug', 'R', SR, m, d=2.0, on=on, lower=0.3)
    A.hand(f, 'hug', 'R', SR, on=on, lower=0.25, joined=False)
    cuff(f, 'R', SR, 'hug', 'linen', ['handR'], 0.3)
    shawl(f, 'slate', False)
    on = ['dress', 'shL', 'shR', 'shLe', 'shRe', 'sleeveR', 'handR']
    f.keep = f.where(['shL', 'shLe'] + ['shL.t%d' % i for i in range(9)])                              # her arm comes out from under the shawl
    A.sleeve(f, 'hold', 'L', SL, m, d=2.0, on=on)
    f.keep = None
    A.hand(f, 'hold', 'L', SL, on=on, joined=False)
    kerchief(f)
    A.thumb(f, 'L', SL, on=['handL', 'cloth'])
    cuff(f, 'L', SL, 'hold', 'linen', ['handL'])


# ---- the hair: swept back and up from the forehead and the temples into the bun
def bun(f, m):
    f.form('bun', spline([(64, 3.6), (56, 5), (51.6, 10.4), (52.6, 17), (58, 21.6), (66, 23), (74, 21), (78, 15.6), (76.6, 8.6), (71, 4.6)]), 'hair', k=0.8, group='bun', cast=())
    f.wedge('bun', [(55, 18.6), (57.6, 11), (64, 7.4), (71, 9.4)], (0.4, 1.4, 1.2, 0), 1.7)
    f.wedge('bun', [(60, 21), (61.6, 15), (66, 12.4), (70, 15)], (0.6, 1.3, 1.0, 0), 1.7)
    f.wedge('bun', [(75.6, 16), (73, 20), (67, 22)], (0, 1.8, 0.6), 1.5)
    f.wedge('bun', [(54.6, 12), (58, 7), (64, 5.4)], (0, 1.5, 0), -1.3)
    f.form('tie', tube([(55.4, 21.4), (64.6, 23.6), (74.4, 21)], (2.2, 2.6, 2.2)), m, k=0.8, cast=((0, 1, 1.3), (0, 2, 0.8)), cast_on=['hL', 'hR', 'hTop'])


def hair_back(f):
    f.form('hBack', spline([(64, 20), (50, 23), (41, 32), (38, 45), (39.6, 58), (44, 66), (84, 66), (88.4, 58), (90, 45), (87, 32), (78, 23)]), 'hair', k=0.4, lower=2.2)


def hair(f, m):
    on = ['face', 'earL', 'earR']
    # the two sides rise from the temples in a full soft roll, the front goes straight back over them
    f.mass('hR', [(66, 21), (77, 21.6), (86, 28), (90.4, 38), (90, 49), (86.6, 57.6), (86.6, 57.6), (83.8, 52), (82, 46), (77.6, 39.6), (71, 35), (65, 33)], lower=0.4, on=on)
    f.mass('hL', [(62, 21), (51, 21.6), (42, 28), (37.4, 38.6), (37.8, 50), (41.4, 59), (41.4, 59), (44.4, 53.4), (46.2, 47), (50.6, 40.4), (57, 35.6), (64, 33)], on=on)
    f.mass('hTop', [(55.6, 21.6), (64, 20), (73, 21.6), (74.8, 28), (72, 35.4), (68, 38.4), (68, 38.4), (62, 36.6), (56.6, 39), (52, 43.6), (52, 43.6), (51.6, 36), (53, 28)], lower=-0.1, on=on + ['hL', 'hR'])
    f.wedge('hL', [(43, 57), (41.6, 47), (45, 36), (54, 25)], (1.3, 1.7, 1.2, 0), 1.7)                            # shade runs up from the temple and from the hairline
    f.wedge('hL', [(49, 42.6), (50.4, 34), (56, 25)], (1.4, 1.2, 0), 1.4)
    f.wedge('hL', [(39.6, 46), (42, 34), (50, 25.6)], (0, 2.2, 0), -1.4)
    f.wedge('hR', [(86, 55), (87, 46), (83.6, 36), (74, 25)], (1.4, 1.8, 1.3, 0), 1.7)
    f.wedge('hR', [(79.6, 42), (77.6, 33.6), (71.6, 25)], (1.4, 1.3, 0), 1.4)
    f.wedge('hTop', [(56, 38.6), (57.6, 31), (62, 23.4)], (1.2, 1.3, 0), 1.3)
    f.wedge('hTop', [(67.6, 37), (69.6, 30), (68, 23.4)], (1.4, 1.2, 0), 1.3)
    f.wedge('hTop', [(60.6, 34), (63, 28), (64.6, 23)], (0, 1.8, 0), -1.2)
    f.lock('wL', [(44.4, 50), (43, 58), (44.4, 66), (42.8, 71)], (1.0, 1.4, 1.1, 0), 'hair', light=(0.4, 0.2, 0.6), lower=0.4, cast=((1, 1, 0.9),), cast_on=on)    # a wisp that came loose
    bun(f, m)


def glasses(f):
    """half-moons low on the nose: she looks over them"""
    c = ['#3a4a58', '#26323e']
    on = ['face', 'earL', 'earR', 'hL', 'hR', 'wL']
    for a, b in ((47.4, 60.4), (67.8, 80.8)):
        q = [(a, 62.4), (b, 62.4)]
        f.plane('face', [(a, 62), (b, 62), (b - 1, 67), (b - 4, 69), (a + 4, 69), (a + 1, 67)], 0.35, 0.4)
        f.ink(q, c[1], on=on, straight=True)
        f.ink([(a, 62.4), (a + 0.6, 66), (a + 3.6, 69.2), (b - 3.6, 69.2), (b - 0.6, 66), (b, 62.4)], c[0], on=on)
        f.ink([(a + 2.6, 66.6), (a + 5, 64.4)], '#ffffff', on='face', straight=True)
    f.ink([(60.4, 63), (62.4, 61.8), (65.8, 61.8), (67.8, 63)], c[0], on=on)
    f.ink([(47.4, 62.4), (43, 59)], c[0], on=on, straight=True)
    f.ink([(80.8, 62.4), (85, 59)], c[0], on=on, straight=True)


NEAR = {
    'neutral': ['.............', '...ssssss....', '.ssttttttss..', 's.tttttttttss', '..LLLLLLLLLLs', '.LWwdHddewWL.', '..WwdHeefwWl.', '..wwdeffewww.', '...wwfggwww..', '....lmmmll...', '.............'],
    'warm': ['.............', '...ssssss....', '.ssttttttss..', 's.LLLLLLLLss.', '.LLwdHdewLLs.', '..WwdHeefwWl.', '..wwdeffewwl.', '...lllllll...', '...mttttm....', '.............', '.............'],
    'laughing': ['.............', '.............', '....ssssss...', '...LLLLLLL...', '.LLL.....LLL.', '.L.........Ls', '....tttttt...', '...mm...mm...', '.............', '.............', '.............'],
    'worried': ['.........ss..', '.....ssssts..', '..sssttttttt.', '.sttttLLLLLL.', '.LLLLLdddewL.', '.LWwdHddewWL.', '..WwdHeefwWl.', '..wwdeffewww.', '...wwfggwww..', '....lmmmll...', '.............'],
    'afraid': ['....sssss....', '..ssttttts...', '...LLLLLLL...', '.LLWWWWWWWLL.', '.LWWdddddWWL.', '..WWdHHdeWWw.', '..WWdHeefWWw.', '..WWdeffeWWw.', '...wWfggWWw..', '....llmmml...', '.............'],
    'cold': ['.............', '.............', '..ssssssss...', '.sttttttttss.', '..SSSSSSSSSSs', '.LLLLLLLLLLLL', '..WwdHeefwWl.', '..wwdeffewww.', '...wwfggwww..', '....lmmmll...', '.............'],
}
FACE = dict(
    iris=('#26406c', '#4674aa', '#7eaed6', '#c4e0f0'), brow=('#8b879a', '#b2aebc'), eye=dict(S='#b87a6a', s='#cc8e78', t='#e8b294', m='#c08a78', L='#4a3230', l='#8a5a4c'),
    mouth=dict(o='#8a443e', r='#bd6f66', p='#d99384', h='#efb8a4'),
    nose=[(63, 63, '5'), (63, 64, '5'), (63, 65, '6'), (63, 66, '5'), (62, 65, '5'), (65, 64, '3'), (65, 65, '3'), (66, 66, '2'), (66, 67, '2'), (61, 68, '2'), (62, 69, '1'), (63, 69, '2'), (64, 70, '2'), (65, 69, '1'), (66, 69, '1'), (67, 68, '2')],
    # her years: a pouch under each eye, three short lines at the outer corner, the fold from nose to mouth, a line on the forehead
    lines=[(50, 59, '2'), (51, 60, '2'), (52, 60, '2'), (53, 60, '2'), (54, 60, '2'), (55, 60, '3'), (78, 59, '2'), (77, 60, '2'), (76, 60, '2'), (75, 60, '2'), (74, 60, '2'), (73, 60, '3'),
           (46, 58, '2'), (46, 60, '3'), (47, 59, '2'), (82, 58, '1'), (81, 59, '1'), (82, 60, '2'),
           (59, 70, '3'), (58, 71, '2'), (57, 72, '3'), (56, 73, '3'), (55, 74, '3'), (69, 70, '3'), (70, 71, '2'), (71, 72, '2'), (72, 73, '2'), (73, 74, '3'),
           (74, 79, '2'),
           (59, 41, '3'), (60, 41, '3'), (61, 41, '3'), (62, 41, '3'), (63, 41, '3'), (64, 41, '3'), (65, 41, '3'), (66, 41, '3'), (62, 39, '4'), (63, 39, '4'), (64, 39, '4'), (65, 39, '4')],
    EYES={k: eyes(v) for k, v in NEAR.items()},
    BROWS={'neutral': (46, ['....bbbbb...', '..bbbbbbbbc.', '.bb.....ccc.']), 'warm': (45, ['....bbbbb...', '..bbbbbbbbc.', '.bb.....ccc.']), 'laughing': (45, ['....bbbbb...', '..bbbbbbbbc.', '.bb......cc.']),
           'worried': (43, ['.........bb.', '......bbbbbb', '...bbbbbcc..', '.bbbb.......'], 1), 'afraid': (42, ['.........bbb', '......bbbbb.', '...bbbbb....', '.bbbb.......', '.b..........'], 1), 'cold': (47, ['.bb.........', '.bbbbbb.....', '....bbbbbb..', '........bbbb'])},
    MOUTH={'neutral': (58, 74, ['...rrr.rrr...', '.ooooooooooo.', '...pphhppp...', '....pppp.....', '.............', '....ssss.....']),
           'warm': (57, 73, ['.o...........o.', '..orrrr.rrrrrro', '...oooooooooo..', '....pphhppp....', '.....pppp......', '...............', '.....ssss......']),
           'laughing': (56, 73, ['.o.............o.', '..orrrrr.rrrrrro.', '..oZZZZZZZZZZZo..', '...oZZZZZZZZZo...', '...ooMMMMMMMoo...', '....ooMqqqMoo....', '.....rpppppr.....', '.......pph.......', '.................', '......sssss......']),
           'worried': (58, 74, ['....rrrrr....', '..rooooooor..', '.oo.pphpp.oo.', '.....ppp.....', '.............', '....sssss....']),
           'afraid': (59, 73, ['...rrrrr...', '..roooooor.', '..oMMMMMo..', '..oMMMMMo..', '..oMMMMMo..', '...ooooo...', '...pphpp...', '....ppp....', '...........', '....sss....']),
           'cold': (59, 74, ['...........', '..rrr.rrr..', '.ooooooooo.', 'o...php...o', '...........', '...ssss....'])})
LINE_ = '\u201cSit down, child. The stove is warm.\u201d'      # a plain line for the critics' talk box


def build(look='neutral', wear='day'):
    f = Lady(RAMPS, MID, INNER, GAIN)
    bare = wear == 'bare'
    f.at, f.lean = (0, 0), LEAN
    if not bare:
        hair_back(f)
    f.at, f.lean = (0, -2), 0
    W.torso(f, TRUNK, neckline=False)
    if bare:
        W.dummy(f)
    else:
        dress(f, 'plum' if wear == 'day' else 'black')
    arms(f, wear)
    if not bare:
        collar(f)
    f.at, f.lean = (0, 0), LEAN
    drop = {'laughing': 1.6, 'afraid': 2.6}.get(look, 0)                                             # with an open mouth the jaw drops
    for n, s in (('earL', 1), ('earR', -1)):
        q = [(45.4, 50.6), (42.4, 49), (40, 51.6), (40.4, 57), (42.6, 62.6), (45.4, 64.6), (47, 62), (47, 53)]
        f.form(n, spline(q if s > 0 else [(128 - x, y) for x, y in q][::-1]), 'skin', k=0.6, lower=0.5 if s > 0 else 0.9, cast=())
        q = [(43, 52), (42.6, 56), (44, 60)]
        f.fold(n, q if s > 0 else [(128 - x, y) for x, y in q], w=1.8, d=1.4, lip=0.3, ends=(0.1, 0.2))
    W.head(f, on=['torso', 'dress', 'coL', 'coR'], outline=[(x, y + drop * np.clip((y - 72) / 8, 0, 1)) for x, y in HEAD], cheek=0.3)
    f.plane('face', [(47, 68), (52, 69), (55, 74), (54, 78), (49, 74)], -0.7, 1.2)                    # the cheeks a little hollow, the jaw soft beside the chin
    f.plane('face', [(81, 68), (76, 69), (73, 74), (74, 78), (79, 74)], -0.5, 1.2)
    f.glow('face', (64, 79.6), 4, 2.4, 0.5)
    W.features(f, look, FACE)
    if not bare:
        for s, x in (('L', 43.6), ('R', 84.4)):
            f.form('drop' + s, oval((x, 66.6), 1.6, 2.0), 'gold', k=0.8, cast=())
        hair(f, 'teal' if wear == 'day' else 'black')
        glasses(f)
    return f


def bust(look='neutral', wear='day'):
    return build(look, wear).render()


def faces(wear='day'):
    return W.six(bust, wear)


def night(a):
    return W.night(a, [(RAMPS['black'][k], (8, 9, 15)) for k in (2, 3, 4)] + [(RAMPS['plum'][k], (9, 9, 17)) for k in (1, 2, 3)], RAMPS['skin'])


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) > 1 and a[0] in ('one', 'bare'):
        Image.fromarray(bust(*a[2:4]) if a[0] == 'one' else bust('neutral', 'bare')).save(a[1])
    elif len(a) > 1 and a[0] == 'install':
        for wear, n in (('day', 'agnes'), ('mourning', 'agnes_mourning')):
            s = faces(wear)
            Image.fromarray(s).save(os.path.join(a[1], n + '.png'), optimize=True)
            Image.fromarray(night(s)).save(os.path.join(a[1], n + '_night.png'), optimize=True)
    elif len(a) > 1 and a[0] == 'judge':
        b = bust()
        judge(a[1], b, night(b), faces(), 'agnes', 'Agnes', LINE_, head=(28, 2, 100, 92))
    else:
        print(__doc__)
