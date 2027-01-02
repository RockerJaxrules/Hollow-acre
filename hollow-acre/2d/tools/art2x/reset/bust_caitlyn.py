#!/usr/bin/env python3
"""CAITLYN's bust (id mae, 25), the eleventh round, on the brush box (bust_men.Fig) with the women's arms (bust_arms.py): her head as it
was right (even, front on, a narrow round chin, both eyes on one row), long blonde hair in big quiet locks with pink ends, one side
falling in front of her shoulder and the other behind her back, glasses, a black scoop-neck top, jeans; one hand out on her hip
bone, the other holds her order book up against her ribs, a pencil in her hair. At a funeral a black cardigan, buttoned, and folded hands.

  python3 bust_caitlyn.py one <out.png> [look] [day|mourning]
  python3 bust_caitlyn.py install <folder>      the four sheets of six faces
  python3 bust_caitlyn.py judge <folder>        the critics' folder
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_arms as A  # noqa: E402
import bust_mae5 as M5  # noqa: E402
import bust_mae6 as M6  # noqa: E402
import bust_lady as W  # noqa: E402
from bust_kit import C, judge  # noqa: E402
from bust_lady import SL, SR, TORSO, Lady  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

RAMPS = {
    'skin': A.SKIN,
    'hair': ['#3f2a1e', '#704e2c', '#a07a42', '#c8a254', '#e4c474', '#f4e09c', '#fdf4cc'],
    'melt1': ['#432a24', '#76523e', '#aa7e58', '#d0a478', '#e6c298', '#f2dab4', '#fceeda'],
    'melt2': ['#4a2a36', '#7e5258', '#ae7a7e', '#d09c9e', '#e2b8b6', '#efd0cc', '#f9e6e2'],
    'pink': ['#5e2c4c', '#8a4470', '#b25c8e', '#d079a9', '#e294bd', '#f0b6d1', '#fadbe7'],
    'top': ['#0f0e15', '#1a1a24', '#272734', '#373848', '#4b4d62', '#666a84'],
    'knit': ['#0a090e', '#131219', '#1e1c26', '#2a2834', '#3a3847', '#504e60'],
    'jeans': ['#1b2342', '#2c3d69', '#40598a', '#5677a6', '#7595c0', '#9bb6d6'],
    'slacks': ['#0c0b10', '#16151c', '#201f28', '#2b2a35', '#3a3946', '#4e4d5c'],
    'belt': ['#33200f', '#573a22', '#7d5836', '#9c7348', '#bb9060'],
    'gold': ['#6e451c', '#a9823c', '#dcb65e', '#f3dd94'],
    'gray': ['#34323e', '#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a', '#9a98b0'],
    'cloth': ['#4a1f22', '#6e2c2c', '#93403a', '#b05a4c', '#c97a66'],
    'page': ['#8d7f66', '#b9ab8e', '#dccfb2', '#f1e8d2'],
    'jade': ['#123a36', '#1f5a52', '#33806f', '#57a78e', '#8fcdb0'],
    'horn': ['#17161d', '#3a3848', '#565469', '#77758c'],
}
MID = {'skin': 4.1, 'hair': 3.4, 'melt1': 3.4, 'melt2': 3.4, 'pink': 3.4, 'top': 2.5, 'knit': 2.4, 'jeans': 2.5, 'slacks': 2.4, 'belt': 2.2, 'gold': 1.8, 'horn': 1.8, 'cloth': 2.3, 'gray': 2.8, 'page': 2.2, 'jade': 2.4}
GAIN = {'skin': 3.4, 'hair': 4.6, 'top': 3.0, 'knit': 3.8, 'jeans': 3.8, 'slacks': 3.6, 'belt': 3.0, 'gold': 3.0, 'horn': 3.0, 'cloth': 3.2, 'gray': 3.4, 'page': 2.0, 'jade': 3.0}
INNER = {'skin': '#7a3b33', 'hair': '#54321a', 'top': '#0b0a10', 'knit': '#08070b'}


TOP = [(46, 94), (46, 94), (50.4, 93.4), (50.4, 93.4), (51, 104), (53, 113), (58, 120), (64, 122), (70, 120), (75, 113), (77, 104), (78, 91), (78, 91), (82.4, 92), (82.4, 92), (83.6, 102), (87, 111), (92, 120),
       (92, 184), (92, 184), (78, 186), (62, 185), (48, 183), (34, 180), (34, 180), (34, 126), (41, 114), (45, 104)]
BELT = [(30, 175.6), (46, 180.6), (62, 184), (77, 185.6), (93, 185)]
# she stands on the hip under her hand: it goes out and up, the other side hangs
TRUNK = [(x - 2.2 * np.clip((y - 158) / 14, 0, 1), y) if x < 60 and y > 158 else (x, y) for x, y in TORSO]


def body(f, wear):
    day = wear == 'day'
    W.torso(f, TRUNK)
    # jeans
    f.form('jeans', spline([(28, 175), (28, 175), (96, 182), (96, 182), (96, 208), (96, 208), (28, 208), (28, 208)]), 'jeans' if day else 'slacks', k=0.5, clip=['torso'], body=[spline(TRUNK)])
    for q, sd in (([(66, 191), (57, 193), (48, 199), (42, 207)], 1), ([(67, 195), (60, 200), (55, 208)], 1), ([(68, 192), (75, 196), (82, 204)], -1)):
        f.fold('jeans', q, w=5, d=1.5, lip=0.8, side=sd, ends=(0.05, 0.6))
    f.ink([(66.4, 190), (66.8, 200)], f.ramps['jeans' if day else 'slacks'][0], on='jeans')
    if day:
        top(f)
    else:
        cardigan(f)
    f.plane('jeans', [(34, 181), (92, 184), (92, 189), (62, 191), (34, 186)], -0.9, 0.8)


def top(f):
    """ordinary black jersey: one soft light over the whole chest, four long folds that fall from the armpits and draw in at the waist"""
    f.form('top', spline(TOP), 'top', k=0.4, clip=['torso', 'jeans'], body=[spline(TRUNK)], cast=((0, 1, 0.7),), cast_on=['torso'])
    f.glow('top', (52, 121), 20, 15, 1.5, rot=-14)
    f.glow('top', (75, 119), 11, 10, 0.6)
    f.plane('top', [(84, 96), (96, 108), (96, 134), (92, 150), (96, 190), (80, 190), (78, 164), (80, 140)], -0.8, 6)
    f.fold('top', [(41, 128), (50, 135), (60, 136.4), (68, 135.4), (78, 135.6), (88, 128)], w=11, d=0.8, lip=0.2, ends=(0.2, 0.2))
    f.fold('top', [(44.6, 119), (45.6, 132), (49, 147), (54.4, 163), (57, 182)], w=8, d=1.2, lip=0.7, side=-1, ends=(0.3, 0.3))
    f.fold('top', [(42.6, 148), (50, 157.6), (60, 163.6), (72, 166.6), (84, 166)], w=7, d=1.2, lip=0.8, ends=(0.15, 0.4))
    f.fold('top', [(40, 163), (49, 171), (60, 175.4), (74, 177)], w=6, d=1.0, lip=0.7, ends=(0.15, 0.4))
    f.fold('top', [(88, 117), (85, 130), (79, 146), (73, 164), (71, 182)], w=8, d=1.0, lip=0.6, ends=(0.3, 0.3))


def cardigan(f):
    """at a funeral: long black wool over it, buttoned to the collarbones, down over the belt"""
    f.form('top', spline([(46, 94), (51, 98.6), (57, 101), (64, 102), (71, 100.4), (77, 97), (82, 92), (92, 98), (96, 112), (92, 124), (94, 186), (98, 208), (98, 208), (24, 208), (24, 208), (30, 182),
                          (32, 126), (28, 108), (38, 98)]), 'knit', k=0.5, clip=['torso', 'jeans'], body=[spline(TRUNK)], cast=((0, 1, 0.9),), cast_on=['torso'])
    f.glow('top', (50, 117), 20, 13, 1.0, rot=-14)
    f.plane('top', [(84, 96), (96, 108), (96, 134), (92, 150), (98, 208), (80, 208), (78, 164), (80, 140)], -0.8, 6)
    f.fold('top', [(42, 131), (50, 136), (60, 136.6), (66, 135), (74, 136.6), (82, 134), (88, 128)], w=8, d=1.2, lip=0.25, ends=(0.12, 0.12))
    f.fold('top', [(44.6, 119), (45.6, 132), (49, 147), (52, 160)], w=8, d=1.1, lip=0.6, side=-1, ends=(0.3, 0.3))
    f.fold('top', [(88, 117), (85, 130), (80, 146), (77, 160)], w=8, d=1.0, lip=0.6, ends=(0.3, 0.3))
    for q, sd in (([(44, 156), (41, 174), (38, 206)], 1), ([(54, 164), (52, 184), (51, 206)], 1), ([(78, 162), (80, 184), (82, 206)], -1)):                    # it hangs from the waist
        f.fold('top', q, w=8, d=1.2, lip=0.7, side=sd, ends=(0.2, 0.05))
    f.fold('top', [(48, 96.6), (57, 103.4), (64, 104.4), (72, 102.6), (80, 96)], w=2.6, d=1.2, lip=1.2, side=1, ends=(0.05, 0.05))
    band = [(67, 104), (67.8, 126), (67, 150), (66, 187), (66, 208)]
    f.fold('top', band, w=3.2, d=1.4, lip=0.9, lw=2.6, side=-1, ends=(0.01, 0.01))
    f.ink(band, f.ramps['knit'][0], on='top')
    for y in range(110, 206, 12):
        x = float(np.interp(y, [q[1] for q in band], [q[0] for q in band])) - 2.6
        f.form('b%d' % y, oval((x, y), 1.8, 1.8), 'horn', k=0.9, cast=((0, 1, 1.0),), cast_on='top')


def belt(f, wear):
    f.form('belt', tube(BELT, (3.2, 3.3, 3.3, 3.3, 3.2), cap=False), 'belt', k=0.7, lower=0 if wear == 'day' else 1, clip=['torso', 'top', 'jeans'], cast=((0, 1, 1.0),), cast_on='jeans')
    f.form('buckle', spline([q for p in ((58, 179.8), (66.6, 181), (66, 188.6), (57.4, 187.4)) for q in (p, p)]), 'gold', k=0.7, cast=((1, 1, 1.0),), cast_on=['belt', 'jeans'])
    f.form('buckle.i', spline([q for p in ((60, 182.2), (64.4, 182.8), (64, 186.4), (59.6, 185.8)) for q in (p, p)]), 'belt', k=0.4, lower=0.6, group='buckle')


def book(f):
    """her order book, bound in red cloth, up against her ribs; a price tag hangs out of it on its string"""
    on = ['torso', 'top', 'jeans', 'handR', 'handR.f0', 'handR.f3', 'armR']
    q4 = lambda *q: spline([p for c in q for p in (c, c)])
    f.ink([(68, 125), (62.6, 126.4), (59.4, 132)], RAMPS['page'][1], on=['top', 'torso'])
    f.form('tag', q4((57, 131.6), (61.4, 131), (63, 133), (63.8, 141.6), (57.4, 142.4), (56, 133.8)), 'page', k=0.2, cast=((1, 1, 1.0),), cast_on=on)
    f.ink([(58.8, 136.6), (61.8, 136.2)], RAMPS['cloth'][1], on='tag', straight=True)
    f.ink([(59, 139), (61.4, 138.8)], RAMPS['page'][0], on='tag', straight=True)
    f.form('page', q4((66.4, 122.6), (92.6, 126.6), (89.6, 162.6), (63, 159)), 'page', k=0.2, lower=0.4)
    f.form('book', q4((63.6, 123.6), (90.6, 127.8), (87.4, 162.2), (59.8, 160.4)), 'cloth', k=0.35, cast=((-1, 1, 1.2), (-1, 2, 0.6), (0, 1, 1.4), (0, 2, 0.8)), cast_on=on)
    f.fold('book', [(67.8, 124.2), (66, 143), (63.8, 161.6)], w=2, d=1.0, lip=0.6, ends=(0.01, 0.01))
    f.form('label', q4((73, 132), (84.6, 133.8), (83.8, 142.2), (72.2, 140.4)), 'page', k=0.2, cast=())
    f.ink([(74.6, 135.2), (82, 136.4)], RAMPS['page'][0], on='label')
    f.ink([(74.4, 138), (79.8, 138.8)], RAMPS['page'][0], on='label')


def arms(f, wear):
    on = ['torso', 'top', 'jeans', 'belt']
    if wear == 'day':
        belt(f, wear)
        holds(f, on)
        return
    for s, at in (('R', SR), ('L', SL)):
        A.sleeve(f, 'cradle', s, at, 'knit', d=1.5, on=on, lower=0.3 if s == 'R' else 0.0)
    f.melt([(20, 90), (46, 90), (46, 104), (36, 107), (20, 102)])
    f.melt([(84, 88), (108, 88), (108, 100), (94, 105), (84, 102)])
    A.clasp(f, 64.4, 167.6, on=on)
    for s, at, d in (('R', SR, -1), ('L', SL, 1)):
        x, y = A.turn([A.WRIST['cradle']], s, at)[0]
        f.form('cuff' + s, tube([(x - 6 * d, y - 3.6), (x - 0.6 * d, y - 0.4)], (5.6, 5.4), cap=False), 'knit', lower=0.2, cast=((d, 1, 1.0),), cast_on=['cL', 'cR'])


def holds(f, on):
    """one hand out on her hip bone, the other arm under the book"""
    A.arm(f, 'cradle', 'R', SR, on=on, lower=0.3)
    A.arm(f, 'side', 'L', SL)
    A.shoulder(f, 'L', SL)
    A.shoulder(f, 'R', SR)
    A.hand(f, 'cradle', 'R', SR, on=on, lower=0.15)
    book(f)
    A.palm_thumb(f, 'cradle', 'R', SR, on=['book', 'label'])
    A.hand(f, 'side', 'L', SL, on=on)


def head(f, look):
    W.head(f)
    c = C()
    M5.face(c, look, EYES, BROWS, MOUTH, cheek=65 if look in ('warm', 'laughing') else 66, brow_x=BROW_X.get(look, 47))
    on = (c.a[..., 3] > 0) & f.where('face')
    f.over[on], f.on[on] = c.a[on][:, :3], True


# ---- the faces: the near eye typed once, the far one is its mirror with the light on the same side
NEAR = {
    'neutral': ['.............', '....tttttt...', '..tsssssssst.', '..LLLLLLLLLL.', 'LLLLLLLLLLLLL', 'LLLdHHdddeLL.', '..WdHHdddeWw.', '..WdeeddeeWw.', '..wdeffffeWw.', '...wdfggfdw..', '....llmmml...'],
    'warm': ['....tttttt...', '..tsssssssst.', '..LLLLLLLLLL.', 'LLLLLLLLLLLLL', 'LLLdHHdddeLL.', '..WdHHdddeWw.', '..wdeffffeww.', '...lldggdll..', '.....mmmm....', '...ssssss....', '.............'],
    'laughing': ['.............', '.............', '....tttttt...', '...LLLLLLL...', 'LLLLLLLLLLLL.', '.LLLL....LLLL', 'LLL.......LL.', '.L...........', '....mmmmm....', '.............', '.............'],
    'worried': ['.......tttt..', '....ttsssst..', '......LLLLLL.', '...LLLLLLLLLL', 'LLLLLwdddwwLL', '.LwdHHdddewl.', '..WdHHdddeWw.', '..WdeeddeeWw.', '..wdeffffeWw.', '...wdfggfdw..', '...lllmmmll..'],
    'afraid': ['....tttttt...', '..LLLLLLLLLL.', 'LLLLLLLLLLLLL', '.LWWdddddWWL.', '..WWdHHdeWWw.', '..WWdHHdeWWw.', '..WWdeedeWWw.', '..WWdeffeWWw.', '...wWfgfWWw..', '....llmmml...', '.............'],
    'cold': ['.............', '..tttttttttt.', '.SSSSSSSSSSS.', 'LLLLLLLLLLLLL', 'LLwdddddddwLL', '.LWdHHdddeWl.', '..WdHHdddeWw.', '..WdeeddeeWw.', '..wdeffffeWw.', '...wdfggfdw..', '....llmmml...'],
}
EYES = {k: W.eyes(v) for k, v in NEAR.items()}
BROWS = dict(M6.BROWS, cold=(45, ['...bbbbbb...', '.bbbbbbbbbbb', 'bb.....bbbbb']), worried=(39, ['.........bbb', '......bbbbbb', '...bbbbbb...', '.bbbbb......', '.bb.........']),
             afraid=(38, ['.........bbb', '......bbbbbb', '...bbbbbb...', '.bbbbb......', '.bb.........']))
BROW_X = dict(worried=50, afraid=49, cold=48)
MOUTH = dict(M6.MOUTH, neutral=(58, 71, ['.............', 'o...rr.rr...o', '.orrrrrrrrro.', '..ooooooooo..', '...pphhppp...', '....pppp.....', '.....sss.....']),
             warm=(56, 71, ['.................', 'o....rrr.rrr....o', 'ooorrrrrrrrrrrooo', '...orZZZZZZZro...', '....ooooooooo....', '.....pphhppp.....', '......pppp.......', '.......sss.......']),
             worried=(59, 73, ['...rrrrr...', '.rrooooorr.', '.oo.....oo.', '...pphpp...', '....ppp....', '....sss....']),
             afraid=(59, 72, ['...rr.rr...', '..rrrrrrr..', '.ooZZZZZoo.', '.oMMMMMMMo.', '.oMMMMMMMo.', 'o.ooooooo.o', '...ppppp...', '....sss....']))


# ---- the hair, typed by hand: a mass on either side of the parting (4 px beside the middle), the near one in front of her shoulder, the
# far one behind her back; a broad lock crosses the near mass, one slim lock comes forward over the far shoulder
NEAR_ = [(71, 16), (60, 15.4), (49, 19), (40, 27), (34.4, 38.6), (32, 52), (33.6, 65), (34, 77), (33.6, 88), (33.4, 100), (34, 112), (35.6, 125), (40.6, 141), (40.6, 141), (41.6, 131), (43.6, 121), (43.6, 121),
         (45.4, 128), (51.4, 134.4), (51.4, 134.4), (53, 123), (52.4, 111.6), (50, 100), (47, 88), (44.6, 76), (43.4, 63), (44.6, 51), (49.6, 41.6), (57.4, 34), (66.4, 29.6), (71.4, 27)]
SWEEP = [(72, 18.6), (63, 22), (54.4, 29.4), (46.4, 39), (40.8, 51), (38.4, 64), (39.4, 77), (43, 89), (48.6, 99), (55.4, 107), (55.4, 107), (51.6, 95.6), (47.8, 84), (45, 72), (44, 61), (45.4, 51), (50, 42.6), (57, 36.4), (65, 32.6), (70.4, 30.6), (72.4, 26)]
FAR_ = [(67, 16), (77.6, 16), (87.6, 21), (94.6, 31), (97.6, 44), (96.6, 58), (94, 72), (95.6, 86), (100, 99), (100, 99), (84, 99), (84, 99), (83.4, 88), (85, 76), (86.4, 64), (85.6, 53), (82.4, 43.6), (77, 36.6), (71, 31), (69.4, 27)]
FORWARD = [(89, 62), (92.6, 74), (93.8, 88), (91.8, 101), (88.4, 112), (87.4, 121), (88.6, 131), (88.6, 131), (80.6, 124), (78, 112), (80.6, 100), (84, 88), (84.6, 75), (85.4, 64)]


def hair_back(f):
    f.form('hBack', spline([(66, 18), (50, 21.4), (38, 33), (34.6, 52), (36, 80), (45, 98), (64, 100), (84, 98), (94, 80), (95, 52), (91, 33), (80, 21.4)]), 'hair', k=0.3, lower=2.4)


def tips(f, on, line, t0, ph=0.0):
    """the pink: it grows out of the strands toward the points"""
    f.ends(on, line, t0, step=0.07, ph=ph)


def hair(f):
    on = ['face', 'hLine', 'torso', 'top', 'armL', 'armR', 'sleeveL', 'sleeveR', 'belt', 'book']
    f.form('hLine', spline([(45, 52), (43, 34), (52, 25), (66, 23), (80, 25), (86, 34), (86.4, 54), (83.4, 44.6), (77.4, 37.6), (70, 33.6), (62, 35), (54, 40), (47.6, 47)]), 'hair', k=0.3, lower=0.7, group='hair', cast=((0, 1, 1.0), (0, 2, 0.5)), cast_on='face')
    keep = f.keep
    # the far side
    f.mass('hFar', FAR_, lower=0.55, on=on)
    f.wedge('hFar', [(69, 21), (78, 27), (85, 38), (88.4, 52)], (0.6, 1.5, 1.3, 0), 1.5)          # from the parting
    f.wedge('hFar', [(92, 99), (91, 86), (89.4, 73), (90.4, 62)], (3.2, 2.4, 1.2, 0), 1.6)          # up from the shoulder
    f.wedge('hFar', [(84.6, 97), (85.6, 84), (87, 70), (86.6, 56)], (1.6, 1.4, 1.0, 0), 1.0)
    f.wedge('hFar', [(80.6, 20.6), (88, 26.6), (92, 36.6)], (0, 2.6, 0), -1.5)                 # the light, broken
    f.wedge('hFar', [(94, 44), (94.4, 53), (93, 61)], (0, 1.3, 0), -0.8)
    f.keep = None
    f.mass('hFor', FORWARD, lower=0.5, on=on)
    f.wedge('hFor', [(85.6, 127), (85.6, 114), (89, 101), (90.6, 88)], (2.0, 2.0, 1.4, 0), 1.1)
    f.wedge('hFor', [(81, 118), (81.6, 108), (85, 96)], (0.8, 0.9, 0), 0.9)
    f.wedge('hFor', [(88, 78), (88.6, 88), (86.8, 98)], (0, 1.2, 0), -0.9)
    f.ends('hFor', [(87, 62), (88.4, 80), (86.6, 100), (83, 114), (88, 132)], 0.62, step=0.08, ph=1.0)
    # the near side, down over the edge of her top
    f.mass('hNear', NEAR_, on=on + ['hFor'])
    f.wedge('hNear', [(43.4, 122), (42, 108), (39.6, 95), (39, 82)], (1.6, 2.2, 1.5, 0), 1.9)   # between its two points
    f.wedge('hNear', [(38.4, 128), (36.6, 112), (36.4, 97)], (1.0, 1.2, 0), 1.0)
    f.wedge('hNear', [(41, 32), (38, 42), (36.4, 55), (37, 68)], (0, 1.9, 1.7, 0), -1.0)
    f.wedge('hNear', [(35.6, 80), (34.8, 93), (35, 106)], (0, 1.6, 0), -1.1)
    f.mass('hSweep', SWEEP, lower=-0.1, on=on + ['hNear'])
    f.wedge('hSweep', [(72.6, 22.6), (62, 28.6), (53.4, 37), (48.6, 48)], (0.4, 1.3, 1.2, 0), 1.3)
    f.wedge('hSweep', [(54.6, 106), (49, 94), (45, 82), (43.8, 70)], (0.8, 1.9, 1.3, 0), 1.3)
    f.wedge('hSweep', [(62, 22.6), (52.4, 29.6), (45.6, 39.6)], (0, 2.9, 0), -1.8)
    f.wedge('hSweep', [(43, 46), (40.8, 55), (40.4, 64)], (0, 1.6, 0), -1.1)
    # a line only where the crossing lock lies over the rest: it fades out both ways
    f.ink([(48, 34.6), (42.6, 45), (39, 57), (38, 68)], RAMPS['hair'][1], on=['hNear', 'hSweep'])
    f.ink([(40, 80), (44, 91), (50, 101)], RAMPS['hair'][1], on=['hNear', 'hSweep'])
    f.ends('hNear', [(70, 20), (48, 24), (36, 48), (35, 76), (35, 104), (40.6, 139)], 0.74, ph=0.0)
    f.keep = keep
    # two strands from the one parting line, over her brow: near and far
    for i, (p, w, q) in enumerate((([(70.4, 22), (64.4, 27.6), (59.6, 33), (57.4, 39.6)], (0.8, 2.6, 2.3, 0), 0.0), ([(72, 22), (76, 28), (80, 34.6), (81.6, 43.6)], (0.8, 2.2, 2.0, 0), 0.35))):
        f.lock('hS%d' % i, p, w, 'hair', group='hair', light=(0.4, 0.2, 0.8), lower=q, root=0.2, tip=0.3, cast=((1, 1, 1.0),), cast_on=['face', 'hLine'])
    f.ink([(71.4, 17), (71.6, 21), (71.4, 25)], RAMPS['hair'][1], on=['hFar', 'hSweep', 'hNear', 'hLine', 'hS0', 'hS1'])


def build(face='neutral', wear='day'):
    f = Lady(RAMPS, MID, INNER, GAIN)
    if wear in ('bare', 'hair'):                                                # the stages: head and arms on a plain trunk; the hair on it
        return stage(f, wear == 'hair')
    f.at = (0, 0)
    hair_back(f)
    f.at = (0, -2)
    body(f, wear)
    arms(f, wear)
    shoulders = f.where(['torso', 'top', 'armL', 'armR', 'sleeveL', 'sleeveR', 'jeans', 'handL', 'handR'])
    f.at = (0, 0)
    head(f, face)
    f.keep = shoulders & ~(f.cover([[(40, 60), (88, 60), (88, 90), (78, 92), (52, 92), (40, 90)]]) >= 0.5)
    hair(f)
    f.keep = None
    y, rows = BROWS[face]                                                       # a raised brow is seen through the strands over it
    c = C()
    c.grid(BROW_X.get(face, 47), y, rows, dict(b='#8a5f34', c='#b58a4e'))
    W.put(f, c, (53, y), on=['hS0', 'hSweep', 'hLine', 'hNear'])
    glasses(f)
    if wear == 'day':
        pencil(f)
    return f


def pencil(f):
    """a clerk's: stuck in her hair over the near ear, a strand across it"""
    on = ['hNear', 'hSweep', 'hBack']
    f.form('pencil', tube([(35.4, 58.4), (41.6, 47.6), (47.2, 37.8)], (1.7, 1.7, 1.7), cap=False), 'jade', k=0.8, clip=on, cast=((1, 1, 1.4), (1, 2, 0.7)), cast_on=on)
    f.form('point', spline([(45.8, 37), (45.8, 37), (48.6, 38.6), (48.6, 38.6), (49.6, 33.8), (49.6, 33.8)]), 'page', k=0.4, cast=(), group='pencil')




def glasses(f):
    """the arms run from the outer rims back under her hair; one glint in the near lens"""
    ink = np.array([int('1b1820'[i:i + 2], 16) for i in (0, 2, 4)])
    for x in range(45, 48):
        for y in (48, 62):
            if x > 46 and f.where('face')[y, x]:
                f.over[y, x], f.on[y, x] = ink, True
    for x, y in ((44, 52), (43, 52), (84, 52), (85, 52)):
        f.over[y, x], f.on[y, x] = ink, True
    f.px("""60 47 h
59 48 h
58 49 h""", {'h': '#fff6ea'}, on='face')


def stage(f, with_hair):
    if with_hair:
        hair_back(f)
    f.at = (0, -2)
    W.torso(f, TRUNK, neckline=False)
    W.dummy(f)
    holds(f, ['torso'])
    f.at = (0, 0)
    head(f, 'neutral')
    if with_hair:
        f.behind(['torso', 'armL', 'armR', 'handL', 'handR'], neck=((40, 60), (88, 60), (88, 90), (78, 92), (52, 92), (40, 90)))
        hair(f)
        f.keep = None
    return f


def bust(look='neutral', wear='day'):
    return build(look, wear).render()


def faces(wear='day'):
    return W.six(bust, wear)


def night(a):
    return W.night(a, [(RAMPS['top'][3], (8, 9, 15)), (RAMPS['top'][4], (8, 9, 15)), (RAMPS['knit'][4], (10, 11, 18)), (RAMPS['knit'][3], (8, 9, 14))], RAMPS['skin'] + ['#f1b498', '#f0a892'])      # her blush stays as warm as her skin: ungraded it turned blue, like a bruise


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) > 1 and a[0] == 'one':
        Image.fromarray(bust(*a[2:4])).save(a[1])
    elif len(a) > 1 and a[0] == 'install':
        for wear, n in (('day', 'mae'), ('mourning', 'mae_mourning')):
            s = faces(wear)
            Image.fromarray(s).save(os.path.join(a[1], n + '.png'), optimize=True)
            Image.fromarray(night(s)).save(os.path.join(a[1], n + '_night.png'), optimize=True)
    elif len(a) > 1 and a[0] == 'judge':
        import bust_f as BF
        b = bust()
        judge(a[1], b, night(b), faces(), 'mae', BF.NAME['mae'], BF.CHAT_LINE['neutral'])
    else:
        print(__doc__)
