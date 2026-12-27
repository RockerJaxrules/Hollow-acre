#!/usr/bin/env python3
"""bust_cora.py: Cora Vance's talk-box bust, 51, the schoolteacher. She counts things under her breath.

The same woman as her walking figure (spr/v3/people/cora.png): violet grey hair put up in a knot with two pencils through it, steel spectacles, amber eyes, a crimson dress
with a white collar. Her slate is on her arm, the chalk in her other hand. In mourning: black, the school's register, a white handkerchief.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_dame as D  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_dame import both, oval, spline, tube  # noqa: E402

PID, NAME = 'cora', 'Cora'
RAMPS = {
    'skin': ['#55302b', '#875346', '#b67d64', '#d8a485', '#ecc4a2', '#f8dabc', '#fdecd8'],
    'hair': ['#2c2436', '#463b52', '#655873', '#887b95', '#aea2b7', '#d8cfdc'],
    'grey': ['#655873', '#8f8399', '#b9b0c0', '#dcd6de', '#f4f1f2'],
    'dress': ['#380d1f', '#5e152d', '#8a2139', '#b13547', '#cf5a62', '#e78f8b'],
    'linen': ['#6d7086', '#a3a7ba', '#d0d2da', '#f0eee8', '#ffffff'],
    'belt': ['#26150f', '#46291a', '#6b4226', '#8f5e34', '#b58148'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
    'slate': ['#10151c', '#1b232c', '#28333d', '#374550', '#4b5c67'],
    'wood': ['#3f2413', '#6f4522', '#9f6c35', '#c99650', '#e9c27e', '#f8e0ab'],
    'chalk': ['#8c93a0', '#c6cad0', '#f0efe9', '#ffffff'],
    'pen': ['#6a3a10', '#b06a18', '#e9a62c', '#ffd35e', '#fff0a6'],
    'tie': ['#0f1118', '#1c1f2b', '#2d3142', '#474d63'],
    'book': ['#0f1210', '#1b221d', '#29352c', '#3b4c3f', '#546a57'],
    'page': ['#8d7c66', '#c2b294', '#e6dcc0', '#f8f3e0'],
    'black': ['#101016', '#1b1b24', '#292a35', '#3a3b49', '#50525f', '#6a6c7a'],
}
MID = dict(grey=2.4, skin=4.1, hair=2.8, dress=2.7, linen=3.0, belt=2.1, brass=2.4, slate=1.9, wood=2.9, chalk=2.0, pen=2.4, tie=1.8, book=2.0, page=2.3, black=2.3)
GAIN = dict(skin=3.4, hair=4.4, dress=4.0, linen=3.2, belt=3.4, brass=4.0, slate=2.6, wood=3.8, chalk=2.6, pen=3.4, tie=2.8, book=3.0, page=3.0, black=3.8)
INNER = dict(skin='#6e4036', hair='#2c2436', dress='#380d1f', linen='#7f8398', wood='#3f2413', slate='#10151c', black='#0c0d14', book='#0f1210')
DARK = dict(dress=RAMPS['black'])
SK0 = '#6e4036'

TORSO = both([(64, 88), (56, 90), (48, 95), (40, 99.6), (34, 105), (32.4, 114), (36.4, 128), (40.4, 142), (43.4, 156), (42.6, 168), (38, 182), (34.6, 208), (34.6, 208)])
NECK = [(64, 74), (56, 74), (55.6, 91), (59, 99), (64, 102)]
SN, SF = (35.0, 111.4), (92.6, 111.4)

NEAR = {
    'neutral': ['.............', '..sssssssss..', '..ttttttttt..', '...LLLLLLLL..', '.LLLLLLLLLLL.', 'LLLwddddeLLL.', '.lWWdHddeWW..', '..wWdHdeeWw..', '...wdeefew...', '....lmmml....', '.............'],
    'warm': ['.............', '.............', '..sssssssss..', '..ttttttttt..', '..LLLLLLLLL..', 'LLLLLLLLLLLL.', '.LwWdHddeWL..', '..wWdHdeeW...', '...lmmmmml...', '.............', '.............'],
    'laughing': D.SHUT,
    'worried': ['.............', '......ssssss.', '....sttttt...', '.....LLLLLLL.', '..LLLLLLLLLL.', '.LLwddddeWL..', '.lWWdHddeWW..', '..wWdHdeeWw..', '...wdeefew...', '....lmmml....', '.............'],
    'afraid': ['.............', '....ttttt....', '...LLLLLLL...', '.LLLLLLLLLLL.', '.LWWdddddWWL.', '..WWdHHdeWWw.', '..WWdHdeeWWw.', '..wWdeefeWw..', '...wWeffWw...', '....llmml....', '.............'],
    'cold': ['.............', '.............', '..ssssssssss.', '..SSSSSSSSSS.', '.LLLLLLLLLLL.', 'LLLLLLLLLLLL.', '.lwWdHddeWw..', '..wWdHdeeWw..', '...wdeefew...', '....lmmml....', '.............'],
}
FACE = dict(deg=14, depth=11.0, jaw=[(64, 25), (53.6, 27), (46.4, 36), (44.4, 49), (44.6, 59), (46.4, 68), (50.4, 76.4), (56.6, 82.6), (64, 84.6)], EYES=NEAR, cheeks=0.7,
            iris=('#4b2b10', '#8a5a1e', '#c48f34', '#efcf7c'), brow=('#4a3e56', '#6d6079'), blush=('#e8b092', '#dd9680'), cheek=67,
            mouth=dict(o='#7a2c34', r='#b04a50', p='#cf7470', h='#f0b0a0'),
            nose=['..55.33..', '..55..3..', '..55..3..', '..55..3..', '..556.2..', '..3665...', '..35552..', '..21.12..', '...222...'], ny=58,
            BROWS=dict(D.THIN, neutral=(42, ['......bbb....', '...bbbbbbbb..', '.bbbbb...bbc.', '.bb........c.']),
                       afraid=(39, ['.........bbb.', '.......bbbbbb', '....bbbbbb...', '..bbbbb......', '.bbb.........', '.b...........'], 0.8)),
            MOUTH={'neutral': (2, ['o....rr.rr...o', '.oorrrrrrrroo.', '...oooooooo...', '....pphhpp....', '.....pppp.....', '......ss......']),
                   'warm': (1, ['oo..........oo', '.oorrr.rrrroo.', '..orrrrrrrro..', '...oZZZZZZo...', '....oooooo....', '....pphhpp....', '.....pppp.....', '......ss......']),
                   'laughing': (0, ['o..............o', 'oorrrrr.rrrrrroo', '.oZZZZZZZZZZZZo.', '..oZZZZZZZZZZo..', '..ooMMMMMMMMoo..', '...ooMMqqMMoo...', '....rroooorr....', '......pphp......', '.......ss.......']),
                   'worried': (2, ['....rr.rr....', '..rrrrrrrrr..', '.ooooooooooo.', 'o...pphhp...o', '....ppppp....', '.....sss.....']),
                   'afraid': (1, ['...rr.rr...', '..rrrrrrr..', '.ooZZZZZoo.', '.oMMMMMMMo.', '.oMMMMMMMo.', '..ooooooo..', '...pphpp...', '....sss....']),
                   'cold': (3, ['....rr.rr....', '..rrrrrrrrr..', '.ooooooooooo.', '....phhpp....', '.....sss.....'])},
            lines=D.years(eye=0, fold=2, feet=3, low=1))

NIGHT = ((), list(FACE['blush']) + [FACE['mouth'][k] for k in 'orp'])


def body(f, mourn):
    r = f.ramps['dress']
    f.form('torso', spline(TORSO), 'dress', k=0.55)
    f.glow('torso', (52, 124), 9, 9, 0.6)
    f.plane('torso', [(40, 134), (50, 139), (62, 136), (66, 136), (78, 139), (88, 133), (88, 143), (76, 147), (52, 147), (40, 143)], -0.8, 1.6)
    f.ink([(64.4, 104), (65, 130), (64.6, 163)], r[0], on='torso')
    for y in range(112, 162, 9):
        f.form('bt%d' % y, oval((62.4, y), 1.2, 1.2), 'brass' if not mourn else 'tie', k=0.8, lower=0.1, cast=((1, 1, 1.0),), cast_on='torso')
    f.creases('torso', [([(43, 146), (50, 152), (58, 154)], (1.9, 1.4, 0), 1.0), ([(85, 146), (79, 152), (72, 154)], (1.9, 1.4, 0), 1.0)])
    f.form('belt', spline(both([(64, 162), (52, 161), (42.4, 159), (42, 167), (52, 169.6), (64, 170)])), 'belt' if not mourn else 'dress', k=0.6, lower=0 if not mourn else -0.6, clip=['torso'], cast=((0, 1, 1.3),), cast_on=['torso'])
    f.form('bkl', spline([(60, 161), (60, 161), (69, 161), (69, 161), (69, 171), (69, 171), (60, 171), (60, 171)]), 'brass', k=0.3, cast=((1, 1, 1.0),), cast_on=['belt'])
    f.ink([(62.4, 163.6), (66.6, 163.6), (66.6, 168.4), (62.4, 168.4), (62.4, 163.6)], f.ramps['brass'][0], on='bkl', straight=True)
    for x, x1, w in ((50, 45, 2.0), (59, 57, 1.7), (72, 75, 2.0), (81, 87, 2.1)):
        f.wedge('torso', [(x1, 206), ((x + x1) / 2, 186), (x, 172)], (w * 1.3, w, 0), 1.2)


def collar(f):
    """a high white collar with its two points, a black ribbon tied under it"""
    f.form('stand', spline(both([(64, 93), (57, 90), (55, 88.6), (54.6, 95), (57, 101), (64, 104)])), 'linen', k=0.5, lower=1.3, group='colN', cast=((0, 1, 1.0),), cast_on=['torso', 'neck'])
    for n, q, low in (('F', D.G.F.mir, 0.25), ('N', lambda p: p, 0.0)):
        f.form('rb' + n, spline(q([(63, 103), (58.6, 106), (56.4, 112), (56.8, 120), (56.8, 120), (60.6, 118.4), (60.6, 118.4), (62, 111)])), 'tie', k=0.7, lower=low, cast=((1, 1, 1.2),), cast_on=['torso', 'bt112', 'bt121'])
        f.form('col' + n, spline(q([(55, 88), (55, 88), (50, 93.6), (47, 100), (51, 109), (51, 109), (58, 106), (64, 101), (64, 101), (58.6, 95.6)])), 'linen', k=0.35, lower=low, cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'neck', 'stand', 'rbN', 'rbF'])
    f.form('kn', oval((64, 103), 2.6, 2.3), 'tie', k=0.9, lower=-0.6, cast=((0, 1, 1.0),), cast_on=['colN', 'colF', 'rbN', 'rbF'])


def slate(f):
    """a wooden frame round black slate, held against her: she has been counting on it"""
    on = ['torso', 'belt', 'bkl', 'armF', 'armN', 'rbN', 'rbF', 'colF', 'bt112', 'bt121', 'bt130', 'bt139', 'bt148', 'bt157']
    c, a = (82.0, 147.0), math.radians(7)
    P = lambda x, y: (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))
    f.form('frm', [P(-21, -25), P(21, -25), P(21, 25), P(-21, 25)], 'wood', k=0.16, cast=((-1, 1, 1.2), (1, 2, 1.3), (2, 4, 0.8)), cast_on=on)
    f.plane('frm', [P(-22, 21), P(22, 21), P(22, 26), P(-22, 26)], -0.7, 0.4)
    f.plane('frm', [P(17, -26), P(22, -26), P(22, 26), P(17, 26)], -0.9, 0.4)
    f.form('slt', [P(-16.4, -20.4), P(16.4, -20.4), P(16.4, 20.4), P(-16.4, 20.4)], 'slate', k=0.06, lower=0.0)
    f.plane('slt', [P(-17, -21), P(17, -21), P(17, -18.6), P(-14.4, -18.6), P(-14.4, 21), P(-17, 21)], -1.0, 0.4)
    f.plane('slt', [P(-4, -22), P(8, -22), P(-6, 22), P(-18, 22)], 0.7, 1.5)
    for q in ((-19, -23), (19, -23), (19, 23), (-19, 23)):
        f.ink([P(q[0] * 0.86, q[1] * 0.89), P(q[0] * 1.08, q[1] * 1.06)], f.ramps['wood'][1], on='frm', straight=True)
    w, w2 = f.ramps['chalk'][2], f.ramps['chalk'][0]
    for r, n in ((-12, 5), (0, 5), (12, 2)):                  # tallies, by fives
        for g in range(2 if r < 12 else 1):
            x0 = -12.6 + g * 14
            for i in range(min(n, 4)):
                f.ink([P(x0 + i * 2.8, r - 4), P(x0 + i * 2.8 - 0.4, r + 4)], w if (i + g) % 3 else w2, on='slt')
            if n == 5:
                f.ink([P(x0 - 1.6, r + 2.6), P(x0 + 10, r - 2.6)], w, on='slt')


def register(f):
    on = ['torso', 'belt', 'bkl', 'armF', 'armN', 'rbN', 'rbF', 'colF', 'bt112', 'bt121', 'bt130', 'bt139', 'bt148', 'bt157']
    c, a = (82.0, 147.0), math.radians(7)
    P = lambda x, y: (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))
    f.form('pg', [P(-17, -23), P(20.4, -23), P(20.4, 24.4), P(-17, 24.4)], 'page', k=0.08, cast=((-1, 1, 1.2), (1, 2, 1.3), (2, 4, 0.8)), cast_on=on)
    f.form('bk', [P(-19, -24), P(18, -24), P(18, 25), P(-19, 25)], 'book', k=0.14, cast=((1, 1, 1.0),), cast_on=['pg'])
    f.plane('bk', [P(-20, -26), P(-14, -26), P(-14, 26), P(-20, 26)], -0.9, 0.3)
    f.form('lab', [P(-8, -15), P(12, -15), P(12, -4), P(-8, -4)], 'page', k=0.05, lower=0.3, cast=((1, 1, 0.8),), cast_on=['bk'])
    f.ink([P(-5, -11), P(9, -11)], f.ramps['page'][0], on='lab', straight=True)
    f.ink([P(-3, -8), P(7, -8)], f.ramps['page'][0], on='lab', straight=True)


def arms(f, mourn, turn):
    on = ['torso', 'belt', 'bkl', 'colN', 'colF', 'rbN', 'rbF', 'bt112', 'bt121', 'bt130', 'bt139', 'bt148', 'bt157']
    A, B = turn(*SN, 0), turn(*SF, 0)
    r = (8.8, 8.0, 7.4, 6.6, 5.2)
    D.arm(f, 'armF', B, (108.6, 152.6), (99.4, 173.4), 'dress', r, on, lower=0.4, cuff=(5, 'linen'))
    D.join(f, 1)
    (register if mourn else slate)(f)
    on = on + ['frm', 'slt', 'bk', 'pg', 'lab']
    # the hand under the lower edge: the palm carries it, the finger ends come up in front
    K.slab(f, 'handF', [(100.6, 169), (95, 168.6), (89, 171), (79, 173.4), (77, 177), (82, 180.6), (92, 180.4), (100, 178.6)], on=on, cut=SK0)
    K.fingers(f, 'handF', [[(92, 177), (91.4, 170.6), (90.6, 167)], [(87, 177.6), (86, 170), (85, 165.6)], [(82, 177.6), (80.6, 170), (79.8, 166)], [(77.6, 177), (76, 170.6), (75.4, 167.4)]], (2.2, 2.3, 1.9), on=on, cut=SK0)
    G.recuff(f, 'armF', 0.4)
    # the other one comes up from the elbow, the chalk between finger and thumb
    D.arm(f, 'armN', A, (21.6, 150.6), (41.4, 139), 'dress', r, on + ['frm'], cuff=(5, 'linen'))
    D.join(f, -1)
    if mourn:                                                 # a white handkerchief, gathered in her hand
        f.form('hk', spline([(47, 137), (46, 146), (42.6, 154), (42.6, 154), (48, 153.6), (51, 160), (51, 160), (54, 152), (60, 153), (60, 153), (57, 145), (56, 137)]), 'linen', k=0.6, cast=((1, 2, 1.3),), cast_on=on)
        f.creases('hk', [([(47, 152), (49.6, 145), (50, 139)], (1.2, 1.2, 0), 1.2), ([(56, 151), (54, 145), (53.6, 139)], (1.2, 1.2, 0), 1.2)])
        f.form('hk2', spline([(48, 131), (46, 126), (50, 123), (53, 125.6), (57, 122.6), (59, 127), (56, 132)]), 'linen', k=0.6, lower=0.2, cast=((1, 1, 1.0),), cast_on=on)
        K.slab(f, 'handN', [(38.6, 135), (43, 130.4), (49, 129.4), (54, 131.6), (56, 136), (54.6, 141), (49, 144), (43, 144)], on=on + ['hk', 'hk2'], cut=SK0)
        K.fingers(f, 'handN', [[(50, 141.6), (56, 143.4), (58.6, 142.6)], [(51.6, 138.2), (58.6, 139.4), (61, 138.4)], [(52, 134.6), (58.8, 135), (61.4, 134)]], (2.2, 2.3, 1.9), on=on + ['hk'], cut=SK0)
        K.fin(f, 'handN.t', [(45, 132.6), (49.6, 127.6), (54, 126)], (2.6, 2.4, 1.9), on=on + ['handN', 'hk2'], cut=SK0)
    else:
        K.slab(f, 'handN', [(38, 135.4), (41.4, 130.6), (46, 127.6), (51, 128), (54, 131.6), (54, 137), (51, 142), (44.6, 144)], on=on, cut=SK0)
        K.fingers(f, 'handN', [[(47, 142), (52.6, 146), (55.4, 144.2)], [(49.6, 140.4), (56, 143.6), (58.8, 141.4)]], (2.2, 2.3, 1.9), on=on, cut=SK0)
        f.form('chk', tube([(50.4, 115.4), (64.4, 136)], (1.8, 1.8), cap=False), 'chalk', k=0.8, lower=-0.6, cast=((1, 1, 1.2),), cast_on=on + ['handN'])
        K.fin(f, 'handN.i', [(49.6, 129), (55.6, 124.6), (61.4, 129.6)], (2.4, 2.3, 1.9), on=on + ['handN', 'chk'], cut=SK0)
        K.fin(f, 'handN.t', [(45.4, 135), (53, 136.6), (60, 135.4)], (2.7, 2.4, 1.9), on=on + ['handN', 'chk'], cut=SK0)
    G.recuff(f, 'armN')


BUN = [(66, 2.6), (74, 3.6), (79.4, 8), (80, 14), (76, 19.6), (68, 21.6), (59, 21), (53.6, 16.4), (53, 10), (57.6, 4.6)]
CAP = [(43.4, 56), (40.4, 48), (40.4, 37), (44.6, 26), (54, 18.6), (66, 16.4), (78, 19), (87, 27), (90.4, 38), (89.4, 50), (87.4, 53), (87.4, 53), (85, 48), (82.4, 41.6), (77, 36.4), (70, 33.4), (70, 33.4), (61, 35), (54, 39.6), (50, 46), (47.4, 53), (46.6, 58), (46.6, 58)]


def hair(f, mourn):
    on = ['face', 'neck']
    f.form('p1b', tube([(47, 3.6), (60, 10)], (1.5, 1.5), cap=False), 'pen', k=0.8)
    f.form('p2b', tube([(86.6, 4), (74, 10)], (1.5, 1.5), cap=False), 'pen', k=0.8)
    f.mass('hBun', BUN, on=())
    f.wedge('hBun', [(55, 18), (62, 21), (70, 21.4), (78, 18)], (1.2, 1.8, 1.8, 1.0), 1.2)
    f.wedge('hBun', [(56, 17), (62, 10), (71, 6)], (1.4, 1.5, 0), 1.4)
    f.wedge('hBun', [(63, 19), (70, 14), (77, 11)], (1.6, 1.5, 0), 1.4)
    f.wedge('hBun', [(57, 11), (63, 6.6), (70, 4.8)], (0, 1.5, 0), -1.4)
    f.wedge('hBun', [(64, 15), (70, 10.6), (76, 9)], (0, 1.4, 0), -1.2)
    f.mass('hCap', CAP, on=on)
    f.wedge('hCap', [(54, 23), (60, 25), (68, 25.6), (77, 24)], (1.2, 1.6, 1.6, 1.0), 1.1)
    f.form('rib', tube([(55, 20.4), (61, 23), (68, 23.2), (76, 21.4)], (1.8, 1.9, 1.9, 1.7), cap=False), 'dress', k=0.8, lower=0.2, cast=((0, 1, 1.2),), cast_on=['hCap'])
    f.wedge('hCap', [(47, 54), (47, 43), (53, 33), (62, 26)], (1.0, 1.7, 1.4, 0), 1.4)
    f.wedge('hCap', [(43, 50), (43, 38), (49, 28), (57, 23)], (1.0, 1.7, 1.3, 0), 1.2)
    f.wedge('hCap', [(70, 30), (70, 26), (68, 24)], (1.6, 1.2, 0), 1.4)
    f.wedge('hCap', [(84, 44), (81, 34), (74, 26)], (1.0, 1.8, 0), 1.4)
    f.wedge('hCap', [(88, 48), (86, 36), (79, 25)], (1.0, 1.7, 0), 1.2)
    f.wedge('hCap', [(44.6, 44), (48, 32), (57, 25)], (0, 1.9, 0), -1.6)
    f.wedge('hCap', [(51, 41), (57, 32), (65, 26)], (0, 1.7, 0), -1.3)
    f.wedge('hCap', [(84, 38), (80, 29), (74, 24.6)], (0, 1.3, 0), -1.0)
    f.lock('gr', [(68.6, 25), (60, 29), (53, 36), (49.4, 45)], (0.4, 1.3, 1.2, 0), 'grey', light=(0.4, 0.3, 0.6), lower=0.6, group='hair', cast=(), clip=['hCap'])
    q = {str(i): c for i, c in enumerate(RAMPS['pen'])}
    for n, d in (('p1b', 1), ('p2b', -1)):
        x, y = (47, 3.6) if d > 0 else (86.6, 4)
        f.form(n + 'e', oval((x + d * 0.6, y + 0.3), 1.9, 1.8), 'dress', k=0.7, lower=-0.8, cast=())


SPEC = ['.SHHHHHHHHHs.', 'S...........s', 'S...........s', 'S...........s', 's...........s', 's...........s', '.s.........s.', '..sssssssss..']


def specs(f):
    """steel spectacles low enough to look over: a glass round each eye, one bow back to the ear"""
    pal = dict(S='#55719a', s='#38507a', H='#9db7d2')
    f.head(FACE['deg'], R=20.0, D=12.0)
    on = ['face', 'hCap', 'earN', 'wisp']
    a = D.stamp(f, SPEC, 64 - 10.6, 57.6, pal, on, lv=54)
    b = D.stamp(f, SPEC, 64 + 9.8, 57.6, pal, on, drop=(5, 7, 11), lv=54)
    f.build = None
    f.ink([(a[0] + 13.4, a[1] + 1.5), (b[0] - 0.6, b[1] + 1.5)], pal['s'], on=on, straight=True)
    f.ink([(a[0] - 0.6, a[1] + 1.5), (45.4, a[1] + 0.5)], pal['s'], on=on, straight=True)


EAR = dict(ear=[(47.6, 50), (44.8, 48.2), (42, 49.6), (41.2, 53.6), (42.2, 58.8), (44.6, 61.8), (47.4, 60.6)], earin=0.4, earjoin=True, typed=True)


def build(look='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = D.Dame(dict(RAMPS, **(DARK if mourn else {})), MID, dict(INNER, **({k: '#0c0d14' for k in DARK} if mourn else {})), GAIN)
    if mourn:
        f.night()
    f.rough = 0.5
    f.matt = {'linen': (0.8, 0.5)}
    if mourn:
        f.matt['dress'] = (0.8, 0.5)
    f.slope = 0.8
    turn = f.chest(TORSO, 17)
    body(f, mourn)
    f.build = None
    D.neck(f, NECK)
    f.build = turn
    collar(f)
    f.build = None
    f.slope = 0.0
    arms(f, mourn, turn)
    f.at = (0, 2)                                             # the neck two pixels shorter
    D.head(f, FACE, look, on=('neck', 'stand', 'colN', 'colF', 'kn'))
    T.jaw(f, ('neck',))
    hair(f, mourn)
    f.head(FACE['deg'], R=20.0, D=12.0)
    T.ear(f, EAR)
    f.build = None
    f.form('drop', oval((46.4, 61.4), 1.6, 1.6), 'brass', k=0.8, lower=-0.4, cast=())
    D.brow_over(f, FACE, look, ['hCap'])
    specs(f)
    f.at = (0, 0)
    return f


if __name__ == '__main__':
    from PIL import Image
    a = sys.argv[1:]
    if a[0] == 'install':                                     # install [folder]
        D.install(sys.modules['__main__'], *a[1:2])
    else:                                                     # <out.png> [face] [clothes]
        Image.fromarray(build(*a[1:3]).render()).save(a[0])
