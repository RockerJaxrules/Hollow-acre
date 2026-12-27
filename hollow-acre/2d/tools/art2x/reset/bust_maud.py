#!/usr/bin/env python3
"""bust_maud.py: Maud Thorne's talk-box bust, 45, foreman of the quarry. She reads rock like a book, and she knocks before she cuts.

The same woman as her walking figure (spr/v3/people/maud.png): a thick rust red mane swept over one shoulder, a red band round her head, brown eyes, freckles, a tan work
jacket over a red shirt, jeans, a ring in her ear. Her hammer lies on her shoulder. In mourning: the same jacket in black, a white flower.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_dame as D  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_dame import both, oval, spline, tube  # noqa: E402

PID, NAME = 'maud', 'Maud'
RAMPS = {
    'skin': ['#54281f', '#874a30', '#b06f4c', '#cf9268', '#e5b286', '#f2cda2', '#fbe4c2'],
    'hair': ['#35120f', '#5c1d17', '#85301b', '#aa4822', '#c9692f', '#e4964f'],
    'band': ['#4a0f1a', '#7d1722', '#ae242b', '#d63e36', '#f06a50'],
    'coat': ['#33251a', '#564027', '#7d6038', '#a4834c', '#c6a566', '#e2c88d'],
    'shirt': ['#3d0f1b', '#6a1824', '#96262c', '#bb3c37', '#d6604d', '#ec9071'],
    'jeans': ['#18233f', '#24375d', '#355080', '#4d6da0', '#6f90bf'],
    'leather': ['#26150f', '#46291a', '#6b4226', '#8f5e34', '#b58148'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
    'iron': ['#1d212b', '#343a48', '#525b6b', '#7a8494', '#a9b2bd', '#dde3e6'],
    'wood': ['#3a2014', '#6a4022', '#976234', '#c08a4e', '#e0b577'],
    'petal': ['#7b7f8f', '#b4b6bd', '#dedcd8', '#f7f3ea', '#ffffff'],
    'leaf': ['#15291f', '#24452f', '#3a6641', '#5b8a55'],
    'black': ['#101016', '#1b1b24', '#292a35', '#3a3b49', '#50525f', '#6a6c7a'],
}
MID = dict(skin=4.0, hair=2.9, band=2.3, coat=2.9, shirt=2.6, jeans=2.1, leather=2.1, brass=2.4, iron=2.6, wood=2.4, petal=2.8, leaf=1.8, black=2.3)
GAIN = dict(skin=3.4, hair=4.4, band=3.4, coat=4.2, shirt=4.0, jeans=3.4, leather=3.4, brass=4.0, iron=4.4, wood=3.4, petal=3.0, leaf=3.0, black=3.8)
INNER = dict(skin='#6b3626', hair='#35120f', coat='#3d2c1c', shirt='#3d0f1b', band='#4a0f1a', wood='#3a2014', iron='#1d212b', black='#0c0d14')
DARK = dict(coat=RAMPS['black'], shirt=['#1d1e28', '#2f313d', '#444754', '#5a5d6b', '#727583', '#8c8f9c'], jeans=['#12131b', '#1d1e29', '#2a2c39', '#3b3e4d', '#525668'], band=['#101118', '#1c1d28', '#2c2e3c', '#444759', '#62667a'], leather=['#0d0e14', '#171821', '#242631', '#363946', '#4d505f'], brass=['#1d212b', '#343a48', '#525b6b', '#7a8494', '#a9b2bd'])
SK0 = '#6b3626'

TORSO = both([(64, 88), (52, 89), (42, 94), (33, 99.6), (26.5, 106), (24.6, 116), (28, 128), (32, 142), (35, 156), (35.6, 170), (33.6, 184), (33, 208), (33, 208)])
NECK = [(64, 74), (55, 74), (54.6, 90), (57, 99), (64, 103)]
SN, SF = (28.6, 112.6), (99.4, 112.6)

NEAR = {
    'neutral': ['.............', '...sssssss...', '..stttttttt..', '...LLLLLLLL..', '.LLLLLLLLLLL.', 'LLLwddddeLLL.', '.lWWdHddeWWl.', '..wWdHdeeWw..', '...wdeefew...', '....lmmml....', '.............'],
    'warm': ['.............', '.............', '...ssssssss..', '..sttttttts..', '..LLLLLLLLL..', 'LLLLLLLLLLLL.', '.LwWdHddeWLL.', '..wWdHdeeWl..', '...mmmmmmm...', '....ssssss...', '.............'],
    'laughing': D.SHUT,
    'worried': ['.............', '......ssssss.', '....stttttt..', '.....LLLLLLL.', '..LLLLLLLLLL.', '.LLwdddddwLL.', '.lWWdHddeWWl.', '..wWdHdeeWw..', '...wdeefew...', '....lmmmml...', '.............'],
    'afraid': ['.............', '....ttttt....', '...LLLLLLL...', '.LLLLLLLLLLL.', '.LWWdddddWWL.', '..WWdHHdeWWw.', '..WWdHdeeWWw.', '..wWdeefeWw..', '...wWeffWw...', '....llmml....', '.............'],
    'cold': ['.............', '.............', '..ssssssssss.', '..SSSSSSSSSS.', '.LLLLLLLLLLL.', 'LLLLLLLLLLLL.', '.lwWdHddeWwl.', '..wWdHdeeWw..', '...wdeefew...', '....lmmml....', '.............'],
}
FACE = dict(deg=15, jaw=[(64, 26), (53, 28), (46, 37), (43.6, 50), (43.8, 60), (45.6, 68), (49.4, 75.6), (55.4, 81.4), (64, 83.4)], EYES=NEAR,
            iris=('#371a10', '#6e3a1c', '#a4662c', '#d89a50'), brow=('#4e1a13', '#702a18'), blush=('#dd9a72', '#d3845f'), cheek=66,
            mouth=dict(o='#74302a', r='#b0594a', p='#cd7e66', h='#ecab8d'),
            freckles=[(50, 62), (53, 63), (56, 65), (60, 63), (64, 62), (68, 63), (73, 62), (76, 64), (79, 62), (52, 66), (75, 67), (66, 64)],
            nose=['..55.33..', '..55.23..', '..56.23..', '..56..2..', '..566.2..', '.35665...', '.2355232.', '..21.12..', '...222...'], ny=57,
            BROWS={
                'neutral': (43, ['....bbbbbbb..', '..bbbbbbbbbb.', '.bbbbbb..bbc.', '.bb.......cc.']), 'warm': (42, ['....bbbbbb...', '..bbbbbbbbbb.', '.bbbbb..bbbb.', '.bb.......cc.']), 'laughing': (41, ['....bbbbbb...', '..bbbbbbbbbb.', '.bbbb....bbb.', '.bb.......cc.']),
                'worried': (42, ['.........bbb.', '.......bbbbbb', '....bbbbbbbb.', '..bbbbbbb....', '.bbbbb.......', '.bb..........'], 0.6), 'afraid': (40, ['........bbbb.', '......bbbbbbb', '...bbbbbbbb..', '.bbbbbb......', '.bbb.........'], 0.6),
                'cold': (44, ['.bbb.........', '.bbbbbbb.....', '..bbbbbbbbb..', '.....bbbbbbbb', '.........bbbb'], 0.6)},
            MOUTH={'neutral': (1, ['o.............o.', 'oo..rrr.rrr..oo.', '.ooooooooooooo..', '....pphhhppp....', '.....pppppp.....', '......ssss......']),
                   'warm': (0, ['o..............o', 'oo..rrrr.rrrr.oo', '.oorrrrrrrrrroo.', '..oZZZZZZZZZZo..', '...ooooooooooo..', '....pphhhppp....', '.....pppppp.....', '......ssss......']),
                   'laughing': (0, ['o................o', 'oorrrrrr..rrrrrroo', '.oZZZZZZZZZZZZZZo.', '..oZZZZZZZZZZZZo..', '..ooMMMMMMMMMMoo..', '...ooMMqqqqMMoo...', '....rroooooorr....', '......pphhpp......', '.......ssss.......']),
                   'worried': (1, ['....rrr.rrr....', '..rrrrrrrrrrr..', '.ooooooooooooo.', 'o..ppphhpppp..o', '....pppppppp...', '.....ssssss....']),
                   'afraid': (0, ['....rr.rr....', '..rrrrrrrrr..', '.ooZZZZZZZoo.', '.oMMMMMMMMMo.', '.oMMMMMMMMMo.', 'o.ooooooooo.o', '...pphhppp...', '....sssss....']),
                   'cold': (2, ['....rrr.rrr....', '..rrrrrrrrrrr..', '.ooooooooooooo.', '....pphhhpp....', '.....sssss.....'])},
            browover=('#35120f', '#4e1a13'), lines=[(x, y, c) for s in (-1, 1) for x, y, c in ((64 + s * 18 - (s > 0), 56, '2'), (64 + s * 19 - (s > 0), 55, '3'), (64 + s * 18 - (s > 0), 58, '2'), (64 + s * 19 - (s > 0), 59, '3'), (64 + s * 17 - (s > 0), 60, '3'), (64 + s * 18 - (s > 0), 61, '3'),
                                                    (64 + s * 7 - (s > 0), 61, '3'), (64 + s * 8 - (s > 0), 62, '2'), (64 + s * 9 - (s > 0), 62, '2'), (64 + s * 10 - (s > 0), 62, '2'), (64 + s * 11 - (s > 0), 61, '3'), (64 + s * 9 - (s > 0), 72, '3'))])

NIGHT = ((), list(FACE['blush']) + [FACE['mouth'][k] for k in 'orp'])


def body(f, mourn, turn):
    r, c = f.ramps['shirt'], f.ramps['coat']
    f.form('torso', spline(TORSO), 'coat', k=0.5)
    f.form('shirt', spline(both([(64, 92), (54, 90), (50, 100), (47, 118), (47, 146), (48, 176), (48, 200), (64, 206)])), 'shirt', k=0.55, clip=['torso'], cast=())
    f.glow('shirt', (56, 120), 8, 9, 0.7)                      # the shirt over her chest, and its soft shade below
    f.plane('shirt', [(48, 131), (57, 134), (64, 131), (71, 134), (82, 129), (82, 139), (70, 142), (56, 142), (46, 139)], -0.8, 1.6)
    f.creases('shirt', [([(50, 150), (56, 156), (63, 157)], (1.8, 1.4, 0), 1.1), ([(80, 160), (74, 166), (67, 167)], (1.8, 1.3, 0), 1.0), ([(49, 172), (56, 170), (61, 173)], (0, 1.4, 0), -0.8)])
    f.creases('shirt', [([(63, 131), (57, 134), (50, 139)], (1.5, 1.4, 0), 1.1), ([(67, 131), (74, 135), (81, 141)], (1.5, 1.4, 0), 1.1), ([(63, 132), (58, 138), (53, 145)], (1.2, 1.1, 0), 0.9), ([(62, 129), (56, 130.6), (50, 133)], (0, 1.2, 0), -0.8),
                        ([(68, 147), (74, 150), (80, 156)], (1.4, 1.2, 0), 1.0), ([(68, 129.4), (74, 131), (80, 134.6)], (0, 1.2, 0), -0.8)])
    f.ink([(65.4, 106), (66, 140), (65.6, 184)], r[0], on='shirt')
    for y in (117, 131, 146, 161, 176):
        f.form('bt%d' % y, oval((63, y), 1.3, 1.3), 'brass' if not mourn else 'iron', k=0.8, lower=0.3, cast=((1, 1, 1.0),), cast_on='shirt')
    f.form('belt', spline(both([(64, 184), (48, 181), (36, 178), (34, 187), (48, 190), (64, 193)])), 'leather', k=0.5, clip=['shirt', 'torso'], cast=((0, 1, 1.2),), cast_on=['shirt', 'torso'])
    f.form('jns', spline(both([(64, 192.6), (48, 190), (34, 186), (30, 208), (30, 208), (64, 208)])), 'jeans', k=0.4, clip=['shirt', 'torso'])
    f.form('bkl', spline([(59.6, 184), (59.6, 184), (69.4, 184), (69.4, 184), (69.4, 193), (69.4, 193), (59.6, 193), (59.6, 193)]), 'brass', k=0.3, cast=((1, 1, 1.0),), cast_on=['belt'])
    f.ink([(62, 186.4), (67, 186.4), (67, 190.6), (62, 190.6), (62, 186.4)], f.ramps['brass'][0], on='bkl', straight=True)
    for n, q, low in (('N', lambda p: p, 0.0), ('F', D.G.F.mir, 0.3)):
        f.form('ct' + n, spline(q([(49, 88), (49, 88), (40, 94), (31, 100), (24, 108), (24, 130), (24, 190), (24, 190), (44, 194), (44, 194), (49.6, 172), (51, 146), (51, 146), (49.6, 122)])), 'coat', k=0.5, lower=low, body=[spline(TORSO)], clip=['torso', 'shirt', 'belt', 'jns'], group='torso',
               cast=((1, 1, 1.5), (2, 2, 0.8)), cast_on=['shirt', 'belt', 'jns', 'bt117', 'bt131'])
        f.ink(q([(48.6, 122), (49.6, 146), (48.4, 170), (43.4, 191)]), c[0], on='ct' + n)
        f.creases('ct' + n, [(q([(29, 128), (36, 136), (47, 138)]), (2.3, 1.7, 0), 1.2), (q([(34, 178), (40, 170), (48, 168)]), (2.0, 1.4, 0), 1.0)])
        f.form('flap' + n, spline(q([(34, 146), (34, 146), (47, 147), (47, 147), (46.6, 152.4), (40, 154), (34, 151.6)])), 'coat', k=0.4, lower=low - 0.2, clip=['ct' + n], cast=((0, 1, 1.2),), cast_on=['ct' + n])
        f.form('col' + n, spline(q([(52, 83), (52, 83), (44, 88.6), (39.6, 97), (41, 106), (46, 117), (50, 124), (50, 124), (53.6, 110), (55, 98), (54, 90)])), 'coat', k=0.35, lower=low * 0.7 - 0.35, cast=((1, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'shirt', 'ctN', 'ctF'])
        f.form('sc' + n, spline(q([(53.6, 85), (53.6, 85), (52, 92), (56, 105), (56, 105), (64, 101), (64, 101), (57, 95)])), 'shirt', k=0.5, lower=low * 0.7 - 0.3, cast=((0, 1, 1.3),), cast_on=['shirt', 'neck', 'colN', 'colF'])


def hammer(f):
    """a mason's hammer: the ash haft up over her shoulder, the head behind"""
    a, b = (79.0, 161.0), (105.6, 87.0)
    on = ['torso', 'shirt', 'ctF', 'colF', 'scF', 'armF', 'flapF']
    f.form('haft', tube([a, ((a[0] + b[0]) / 2 + 0.6, (a[1] + b[1]) / 2), b], (2.7, 2.4, 2.4)), 'wood', k=0.8, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=on)
    u, v = (0.335, -0.942), (0.942, 0.335)
    P = lambda s, t: (b[0] + v[0] * s + u[0] * t, b[1] + v[1] * s + u[1] * t)
    q = [P(-13, -5.6), P(-13, 5.6), P(-9.6, 6.6), P(5, 6.2), P(14, 2.2), P(14, -2.2), P(5, -6.2), P(-9.6, -6.6)]
    f.form('iron', q, 'iron', k=0.7, cast=((1, 2, 1.2),), cast_on=on + ['haft'])
    f.plane('iron', [P(-14, -8), P(16, -8), P(16, -1), P(-14, -1)], -1.0, 0.5)
    f.ink([P(-9.4, 6), P(-9.4, -6)], f.ramps['iron'][1], on='iron', straight=True)
    f.ink([P(-9, 4), P(5, 4), P(12, 1.4)], [f.ramps['iron'][5], f.ramps['iron'][4]], on='iron')


def flower(f):
    on = ['torso', 'shirt', 'ctF', 'colF', 'scF', 'armF', 'flapF']
    f.form('stem', tube([(83, 160), (89, 141), (92, 122), (92, 112)], (1.2, 1.2, 1.2, 1.2)), 'leaf', k=0.9, cast=((1, 1, 1.2),), cast_on=on)
    f.form('lf', spline([(93, 124), (97, 118), (102, 117), (100, 122), (95, 126)]), 'leaf', k=0.6, cast=((1, 1, 1.0),), cast_on=on)
    import math
    c = (91.6, 107)
    for ring, n, l, w in ((0, 9, 8.6, 2.5), (1, 7, 5.4, 2.2)):
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * ring) / n
            f.form('pt%d%d' % (ring, i), tube([c, (c[0] + l * math.cos(a), c[1] + l * 0.86 * math.sin(a))], (w * 0.7, w)), 'petal', k=0.8, lower=0.5 - 0.5 * ring, group='pt%d' % (i % 2 + 2 * ring), inner='#8d909c', cast=((1, 1, 0.8),), cast_on=on)
    f.form('eye', oval(c, 2.3, 2.1), 'brass', k=0.8, lower=0.2)


def arms(f, mourn, turn):
    on = ['torso', 'shirt', 'ctN', 'ctF', 'flapN', 'flapF', 'belt', 'jns', 'colN', 'colF']
    A, B = turn(*SN, 0), turn(*SF, 0)
    r = (10.6, 9.8, 9.0, 8.2, 6.6)
    if mourn:
        D.arm(f, 'armN', A, (14.4, 151), (43, 178), 'coat', r, on, k=0.62)
        G.pocket(f, 'armN', [(33.6, 175.6), (39.6, 170.6), (48, 168)], 'coat', ['ctN', 'torso'], TORSO)
    else:
        D.arm(f, 'armN', A, (13.4, 151), (31.4, 169.4), 'coat', r, on, k=0.62, cuff=(5, 'coat'))
        # on her hip: the back of the hand to us, four fingers lie forward on the belt, the thumb goes behind
        K.slab(f, 'handN', [(30, 167), (34, 164.6), (40, 166), (45, 169.6), (46.6, 174), (44, 178.6), (38, 179), (32, 176), (28.6, 172)], on=on, cut=SK0)
        K.fingers(f, 'handN', [[(38, 177), (43.4, 183.4), (46.4, 187.4)], [(41, 175.4), (47, 181), (50.6, 184.6)], [(43.4, 172.6), (50, 177), (54, 180)], [(44, 169.4), (51, 172.4), (55.6, 174.6)]], (2.3, 2.3, 1.9), on=on, cut=SK0)
        G.recuff(f, 'armN')
    D.arm(f, 'armF', B, (113.4, 155), (96, 145.4), 'coat', r, on, lower=0.5, k=0.62, cuff=(5, 'coat'))
    D.join(f, -1)
    D.join(f, 1)
    (flower if mourn else hammer)(f)
    on = on + ['haft', 'stem', 'scF']
    # her fist round it: the back of the hand to us, the fingers go over the haft from the right and close behind it
    V = lambda q: [(x - 4.8, y + 1.4) for x, y in q] if not mourn else [(x - 3, y + 1) for x, y in q]
    K.slab(f, 'handF', V([(104, 146), (105, 139), (101.6, 132), (96.6, 129.4), (91.6, 131), (89.4, 136), (89, 143), (91, 148.6), (96, 150.6), (101, 150)]), on=on, cut=SK0)
    K.fingers(f, 'handF', [V(q) for q in [[(94.6, 147.6), (89, 149), (85.4, 148.6)], [(93.6, 143.4), (87, 144.4), (83.6, 143.8)], [(93.6, 139), (87.6, 139.4), (84.2, 138.8)], [(94.4, 134.6), (89.4, 134.6), (86.2, 134)]]], (2.4, 2.5, 2.1), on=on, cut=SK0)
    K.fin(f, 'handF.t', V([(100, 134), (96.6, 128.6), (93.4, 125.4)]), (2.9, 2.7, 2.1), on=on + ['handF'], cut=SK0)
    G.recuff(f, 'armF', 0.5)


BACK = [(64, 18), (48, 24), (41, 38), (40, 56), (42, 78), (46, 94), (60, 100), (74, 96), (86, 82), (90, 62), (90, 42), (82, 26)]
CROWN = [(42.6, 43), (42, 31), (49, 20), (60, 14), (73, 13.6), (84, 19), (91, 29.6), (93, 41), (93, 41), (84, 33), (70, 28.6), (56, 31.6)]
FALL = [(61, 31), (51, 33), (43, 39), (38, 50), (35.4, 62), (35, 74), (30, 86), (25.4, 98), (23.6, 112), (26, 126), (30, 135), (30, 135), (32, 128), (36, 133), (42, 141), (42, 141), (41.4, 131), (46, 133), (51, 131), (51, 131), (50.6, 119), (53, 106), (51.6, 94), (48.4, 82), (47, 70),
        (46, 60), (49, 50), (55, 41)]
FRINGE = [(82, 31), (72, 28), (60, 29.6), (51, 35), (46.4, 44), (44.6, 55), (45.4, 63), (45.4, 63), (48, 52), (51, 45), (51, 45), (54, 42), (60, 40), (60, 40), (65, 36.6), (73, 37), (81, 41.6), (85, 51), (85, 51), (87.6, 44), (87, 36)]
SIDE = [(82, 31), (89, 36), (93.4, 46), (93, 58), (90.6, 68), (91.6, 77), (86, 84), (86, 84), (84.6, 76), (85.4, 66), (84.4, 56), (82.4, 46)]


def hair_back(f):
    f.form('hBack', spline(BACK), 'hair', k=0.3, lower=2.0)


def hair(f):
    on = ['face', 'neck', 'torso', 'ctN', 'ctF', 'colN', 'colF', 'scN', 'scF', 'armN', 'shirt']
    f.mass('hSide', SIDE, lower=0.5, on=on)
    f.wedge('hSide', [(87, 82), (88, 70), (89.6, 56)], (1.4, 1.6, 0), 1.3)
    f.mass('hFall', FALL, on=on)
    f.wedge('hFall', [(42, 139), (39, 122), (40, 104), (42, 88)], (1.2, 2.2, 1.8, 0), 1.7)
    f.wedge('hFall', [(31, 131), (30.4, 116), (33, 100), (38, 86)], (1.0, 1.9, 1.4, 0), 1.4)
    f.wedge('hFall', [(50, 128), (47, 114), (48, 100)], (1.2, 1.6, 0), 1.4)
    f.wedge('hFall', [(47, 78), (43, 64), (45, 50), (53, 38)], (1.6, 2.0, 1.4, 0), 1.6)
    f.wedge('hFall', [(39, 62), (40, 50), (47, 39)], (0, 2.0, 0), -1.4)
    f.wedge('hFall', [(28, 112), (31, 98), (37, 84)], (0, 1.9, 0), -1.3)
    f.wedge('hFall', [(36, 124), (35.6, 110), (38, 96)], (0, 1.5, 0), -1.1)
    f.wedge('hFall', [(45, 122), (44, 106), (45.6, 92)], (0, 1.4, 0), -1.0)
    f.mass('hFringe', FRINGE, lower=-0.1, on=on + ['hFall', 'hSide'])
    f.wedge('hFringe', [(48, 58), (51, 46), (59, 37), (70, 31)], (1.0, 1.6, 1.5, 0), 1.4)
    f.wedge('hFringe', [(63, 40), (69, 35), (77, 32)], (1.0, 1.3, 0), 1.2)
    f.wedge('hFringe', [(83, 49), (81, 41), (76, 35)], (1.2, 1.5, 0), 1.2)
    f.wedge('hFringe', [(50, 44), (57, 35), (67, 30.6)], (0, 1.8, 0), -1.4)
    f.mass('hCrown', CROWN, lower=-0.1, on=['hFringe', 'hSide', 'hFall'])
    f.wedge('hCrown', [(47, 38), (52, 26), (64, 17)], (1.8, 1.6, 0), 1.2)
    f.wedge('hCrown', [(60, 30), (66, 21), (74, 16)], (1.6, 1.4, 0), 1.1)
    f.wedge('hCrown', [(76, 29), (79, 22), (77, 16)], (1.7, 1.4, 0), 1.2)
    f.wedge('hCrown', [(88, 35), (87, 27), (80, 19)], (1.6, 1.4, 0), 1.2)
    f.wedge('hCrown', [(50, 30), (56, 21), (66, 16.4)], (0, 2.2, 0), -1.6)
    f.wedge('hCrown', [(68, 27), (72, 20), (73, 16)], (0, 1.7, 0), -1.0)
    # she ties it up in a hurry: three locks over the crown, one of them out at the top, one down over the band
    c = dict(cast=((1, 1, 1.4), (1, 2, 0.6)), cast_on=['hCrown'], inner=RAMPS['hair'][1])
    f.lock('lk1', [(78, 14.4), (66, 15), (56, 19.6), (49, 27.6), (45, 37)], (0.4, 2.6, 3.4, 3.4, 2.2), 'hair', light=(0.45, 0.2, 1.2), group='lk1', **c)
    f.lock('lk2', [(75, 13.8), (71, 20), (64, 26), (58, 31)], (0.6, 2.8, 2.8, 1.4), 'hair', light=(0.35, 0.2, 0.9), group='lk2', lower=0.3, **c)
    f.lock('lk3', [(75, 13.6), (83, 18), (88.6, 26), (90.6, 37)], (0.6, 2.8, 2.9, 1.4), 'hair', light=(0.35, 0.18, 0.9), group='lk3', lower=0.4, **c)
    b = ['hFringe', 'hCrown', 'hFall', 'hSide', 'face', 'lk1', 'lk2', 'lk3']
    f.form('knT1', spline([(90, 38), (96, 34), (103, 32.6), (106, 36), (100, 40), (93, 42)]), 'band', k=0.6, lower=0.3)
    f.form('knT2', spline([(90, 40), (97, 43), (102, 49), (100.6, 54), (95, 50), (89, 45)]), 'band', k=0.6, lower=0.6, cast=((1, 1, 1.0),), cast_on=b)
    f.form('band', tube([(42.4, 42), (48, 34.6), (57, 29.8), (68, 28.4), (80, 31), (90, 38.6)], (3.2, 3.4, 3.4, 3.4, 3.2, 3.0), cap=False), 'band', k=0.7, cast=((0, 1, 1.3),), cast_on=b)
    f.fold('band', [(47, 37), (57, 31.6), (68, 30.4), (80, 33)], w=2.2, d=0.9, lip=0.6, ends=(0.05, 0.05))
    f.lock('lk6', [(61, 26), (55, 31), (51.4, 38), (51.6, 46)], (0.5, 1.8, 1.7, 0), 'hair', light=(0.4, 0.2, 1.0), group='lk6', cast=((1, 1, 1.2),), cast_on=['band'] + b, inner=RAMPS['hair'][0])
    f.form('knot', oval((91, 39.4), 3.4, 3.6), 'band', k=0.9, lower=-0.2, cast=((1, 1, 1.0),), cast_on=b + ['knT1', 'knT2'])


def build(look='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = D.Dame(dict(RAMPS, **(DARK if mourn else {})), MID, dict(INNER, **({k: '#0c0d14' for k in DARK} if mourn else {})), GAIN)
    if mourn:
        f.night()
    f.crisp, f.rough = ('coat', 'shirt'), 0.8
    f.matt = {'coat': (0.8, 0.5), 'black': (0.8, 0.5)}
    hair_back(f)
    f.slope, f.sway = 1.4, 1.0
    turn = f.chest(TORSO, 20)
    body(f, mourn, turn)
    f.build = None
    D.neck(f, NECK, on=())
    for n in ('scN', 'scF'):                                  # the shirt's collar stands before the neck
        pass
    f.build = turn
    c = f.ramps['shirt']
    for n, q, low in (('N', lambda p: p, 0.0), ('F', D.G.F.mir, 0.4)):
        f.form('sd' + n, spline(q([(54, 86), (54, 86), (51.6, 92), (55.6, 106), (55.6, 106), (64.6, 101.6), (64.6, 101.6), (57.6, 95)])), 'shirt', k=0.5, lower=low - 0.3, cast=((0, 1, 1.3),), cast_on=['shirt', 'neck', 'colN', 'colF'])
    f.build = None
    f.slope = 0.0
    arms(f, mourn, turn)
    f.slope = f.sway = 0.0
    D.head(f, FACE, look, on=('neck', 'sdN', 'sdF', 'colN', 'colF', 'shirt'))
    T.jaw(f, ('neck',))
    hair(f)
    D.brow_over(f, FACE, look, ['hFringe'])
    return f


if __name__ == '__main__':
    from PIL import Image
    a = sys.argv[1:]
    if a[0] == 'install':                                     # install [folder]
        D.install(sys.modules['__main__'], *a[1:2])
    else:                                                     # <out.png> [face] [clothes]
        Image.fromarray(build(*a[1:3]).render()).save(a[0])
