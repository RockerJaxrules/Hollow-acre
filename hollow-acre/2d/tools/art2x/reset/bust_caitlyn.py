#!/usr/bin/env python3
"""CAITLYN's bust (id mae, 25), the eighth round, on the brush box (bust_men.Fig) with the women's arms (bust_arms.py): her head as it
was right (even, front on, a narrow round chin, both eyes on one row), long blonde hair in big quiet locks with pink ends, one side
falling in front of her shoulder and the other behind her back, glasses, a black scoop-neck top, jeans; one hand on her hip, the other
arm round her order book. At a funeral a black cardigan, buttoned, and folded hands.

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
from bust_kit import C, judge, moon  # noqa: E402
from bust_lady import SL, SR, TORSO, Lady  # noqa: E402
from bust_men import MOODS, oval, spline, tube  # noqa: E402

RAMPS = {
    'skin': A.SKIN,
    'hair': ['#3d2416', '#6b4522', '#96672b', '#bb8b3c', '#d3a64e', '#e9c670', '#fbe6ac'],
    'melt1': ['#45261c', '#744630', '#a36a42', '#cb9460', '#deb07c', '#efca98', '#fbe6c4'],
    'melt2': ['#4e2a34', '#7c4850', '#ad6870', '#d08a8e', '#e2a5a0', '#efc0b6', '#f9dfd6'],
    'pink': ['#5e2c4c', '#8a4470', '#b25c8e', '#d079a9', '#e294bd', '#f0b6d1', '#fadbe7'],
    'top': ['#0f0e15', '#1a1922', '#262430', '#343240', '#454353', '#5c5a6d'],
    'knit': ['#0a090e', '#131219', '#1e1c26', '#2a2834', '#3a3847', '#504e60'],
    'jeans': ['#1b2342', '#2c3d69', '#40598a', '#5677a6', '#7595c0', '#9bb6d6'],
    'slacks': ['#0c0b10', '#16151c', '#201f28', '#2b2a35', '#3a3946', '#4e4d5c'],
    'belt': ['#33200f', '#573a22', '#7d5836', '#9c7348', '#bb9060'],
    'gold': ['#6e451c', '#a9823c', '#dcb65e', '#f3dd94'],
    'cloth': ['#4a1f22', '#6e2c2c', '#93403a', '#b05a4c', '#c97a66'],
    'page': ['#8d7f66', '#b9ab8e', '#dccfb2', '#f1e8d2'],
    'wood': ['#6b4522', '#c08a34', '#ecc04e', '#fae08c'],
    'horn': ['#17161d', '#3a3848', '#565469', '#77758c'],
}
MID = {'skin': 4.1, 'hair': 3.4, 'melt1': 3.4, 'melt2': 3.4, 'pink': 3.4, 'top': 2.5, 'knit': 2.4, 'jeans': 2.5, 'slacks': 2.4, 'belt': 2.2, 'gold': 1.8, 'horn': 1.8, 'cloth': 2.3, 'page': 2.2, 'wood': 1.9}
GAIN = {'skin': 3.4, 'hair': 4.6, 'top': 3.6, 'knit': 3.8, 'jeans': 3.8, 'slacks': 3.6, 'belt': 3.0, 'gold': 3.0, 'horn': 3.0, 'cloth': 3.2, 'page': 2.0, 'wood': 3.0}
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
    """ordinary black jersey: one light over the whole chest, a shade that follows the cloth down, folds that pull to the hip she stands on"""
    f.form('top', spline(TOP), 'top', k=0.5, clip=['torso', 'jeans'], body=[spline(TRUNK)], cast=((0, 1, 0.7),), cast_on=['torso'])
    f.glow('top', (52, 119), 20, 13, 1.1, rot=-14)
    f.plane('top', [(80, 100), (92, 108), (91, 134), (85, 150), (85, 166), (92, 188), (74, 188), (76, 160), (78, 140), (82, 124)], -0.9, 3)
    f.fold('top', [(42, 129), (50, 135.4), (60, 136), (66, 133.6), (74, 136), (82, 133.6), (88, 127)], w=8, d=1.3, lip=0.25, ends=(0.12, 0.12))
    f.fold('top', [(43, 117), (48, 122), (55, 124)], w=4, d=0.9, lip=0.6, ends=(0.05, 0.7))
    f.fold('top', [(87, 114), (82, 119), (76, 121)], w=4, d=0.9, lip=0.5, side=-1, ends=(0.05, 0.7))
    for q, w, d in (([(84, 146), (74, 152), (62, 159), (51, 167.4)], 6, 1.6), ([(86, 160), (75, 166), (63, 171), (52, 175)], 6, 1.5), ([(88, 172), (77, 177), (66, 179.6)], 5, 1.2)):
        f.fold('top', q, w=w, d=d, lip=0.9, side=-1, ends=(0.35, 0.12))
    f.fold('top', [(44.6, 150), (51, 153), (58, 152.6)], w=5, d=1.5, lip=0.8, ends=(0.05, 0.6))
    f.fold('top', [(44, 157.6), (50, 159.4), (55, 158)], w=4, d=1.3, lip=0.7, ends=(0.05, 0.6))


def cardigan(f):
    """at a funeral: black wool over it, buttoned to the collarbones"""
    f.form('top', spline([(46, 94), (51, 98.6), (57, 101), (64, 102), (71, 100.4), (77, 97), (82, 92), (92, 98), (96, 112), (92, 124), (92, 186), (92, 186), (78, 188), (62, 187), (48, 185), (32, 182), (32, 182),
                          (32, 126), (28, 108), (38, 98)]), 'knit', k=0.5, clip=['torso', 'jeans'], body=[spline(TRUNK)], cast=((0, 1, 0.9),), cast_on=['torso'])
    f.glow('top', (50, 117), 20, 13, 1.0, rot=-14)
    f.plane('top', [(80, 100), (92, 108), (91, 134), (85, 150), (85, 166), (92, 188), (74, 188), (76, 160), (78, 140), (82, 124)], -0.8, 3)
    f.fold('top', [(42, 131), (50, 136), (60, 136.6), (66, 135), (74, 136.6), (82, 134), (88, 128)], w=8, d=1.2, lip=0.25, ends=(0.12, 0.12))
    for q, w, d in (([(84, 148), (74, 154), (68, 157.4)], 6, 1.4), ([(61, 160), (52, 166.4)], 5, 1.3), ([(86, 162), (75, 168), (68, 170.6)], 6, 1.4)):
        f.fold('top', q, w=w, d=d, lip=0.8, side=-1, ends=(0.35, 0.2))
    f.fold('top', [(44.6, 150), (51, 153), (58, 152.6)], w=5, d=1.4, lip=0.8, ends=(0.05, 0.6))
    f.fold('top', [(48, 96.6), (57, 103.4), (64, 104.4), (72, 102.6), (80, 96)], w=2.6, d=1.2, lip=1.2, side=1, ends=(0.05, 0.05))
    band = [(67, 104), (67.8, 126), (67, 150), (65, 187)]
    f.fold('top', band, w=3.2, d=1.4, lip=0.9, lw=2.6, side=-1, ends=(0.01, 0.01))
    f.ink(band, f.ramps['knit'][0], on='top')
    for y in range(110, 184, 12):
        x = float(np.interp(y, [q[1] for q in band], [q[0] for q in band])) - 2.6
        f.form('b%d' % y, oval((x, y), 1.8, 1.8), 'horn', k=0.9, cast=((0, 1, 1.0),), cast_on='top')


def belt(f, wear):
    f.form('belt', tube(BELT, (3.2, 3.3, 3.3, 3.3, 3.2), cap=False), 'belt', k=0.7, lower=0 if wear == 'day' else 1, clip=['torso', 'top', 'jeans'], cast=((0, 1, 1.0),), cast_on='jeans')
    f.form('buckle', spline([q for p in ((60.6, 179.4), (69.2, 181), (68.4, 188.6), (59.8, 187)) for q in (p, p)]), 'gold', k=0.7, cast=((1, 1, 1.0),), cast_on=['belt', 'jeans'])
    f.form('buckle.i', spline([q for p in ((62.6, 181.8), (67, 182.6), (66.6, 186.2), (62.2, 185.4)) for q in (p, p)]), 'belt', k=0.4, lower=0.6, group='buckle')


def book(f):
    """her order book, bound in red cloth, a pencil in it"""
    on = ['torso', 'top', 'jeans', 'belt']
    f.form('pencil', tube([(82, 136), (83, 146)], (1.3, 1.3)), 'wood', k=0.8, cast=((1, 0, 0.8),), cast_on=on)
    f.form('page', spline([p for q in ((64.4, 143.6), (90.4, 139), (96, 174), (70, 180)) for p in (q, q)]), 'page', k=0.2, lower=0.4)
    f.form('book', spline([p for q in ((61, 145), (88, 140.4), (93.6, 176), (67, 181.6)) for p in (q, q)]), 'cloth', k=0.35, cast=((-1, 1, 1.2), (-1, 2, 0.6), (1, 2, 0.8)), cast_on=on)
    f.fold('book', [(65, 144.8), (68, 163), (71, 181)], w=2, d=1.0, lip=0.6, ends=(0.01, 0.01))
    f.form('label', spline([p for q in ((71.6, 149), (83.4, 147), (84.8, 155.4), (73, 157.4)) for p in (q, q)]), 'page', k=0.2, cast=())
    f.ink([(74, 151.8), (81.6, 150.4)], RAMPS['page'][0], on='label')
    f.ink([(74.6, 154.4), (80, 153.4)], RAMPS['page'][0], on='label')


def arms(f, wear):
    on = ['torso', 'top', 'jeans', 'belt']
    belt(f, wear)
    if wear == 'day':
        book(f)
        A.arm(f, 'hug', 'R', SR, on=on + ['book', 'label', 'page'], lower=0.3)
        A.arm(f, 'hip', 'L', SL)
        f.melt([(20, 92), (44, 92), (44, 108), (36, 110), (20, 104)])
        f.melt([(86, 90), (108, 90), (108, 102), (94, 108), (86, 106)])
        A.hand(f, 'hug', 'R', SR, on=on + ['book', 'label', 'page'], lower=0.25)
        A.hand(f, 'hip', 'L', SL, on=on)
        return
    for s, at in (('R', SR), ('L', SL)):
        A.sleeve(f, 'clasp', s, at, 'knit', d=1.5, on=on, lower=0.3 if s == 'R' else 0.0)
    f.melt([(20, 90), (46, 90), (46, 104), (36, 107), (20, 102)])
    f.melt([(84, 88), (108, 88), (108, 100), (94, 105), (84, 102)])
    A.clasp(f, 64.4, 171.6, on=on)
    for s, at, d in (('R', SR, -1), ('L', SL, 1)):
        x, y = A.turn([A.WRIST['clasp']], s, at)[0]
        f.form('cuff' + s, tube([(x - 6 * d, y - 3.6), (x - 0.6 * d, y - 0.4)], (5.6, 5.4), cap=False), 'knit', lower=0.2, cast=((d, 1, 1.0),), cast_on=['cL', 'cR'])


def head(f, look):
    W.head(f)
    c = C()
    M5.face(c, look, EYES, BROWS, MOUTH, cheek=65 if look in ('warm', 'laughing') else 66, brow_x=dict(worried=50, afraid=49, cold=48).get(look, 47))
    on = (c.a[..., 3] > 0) & f.where('face')
    f.over[on], f.on[on] = c.a[on][:, :3], True


# ---- the faces: the near eye typed once, the far one is its mirror with the light on the same side
NEAR = {
    'neutral': ['.............', '....tttttt...', '..tsssssssst.', '..LLLLLLLLLL.', 'LLLLLLLLLLLLL', 'LLLdHHdddeLL.', '..WdHHdddeWw.', '..WdeeddeeWw.', '..wdeffffeWw.', '...wdfggfdw..', '....llmmml...'],
    'warm': ['....tttttt...', '..tsssssssst.', '..LLLLLLLLLL.', 'LLLLLLLLLLLLL', 'LLLwdddddwwLL', '.LwdHHdddewl.', '..WdHHdddeWw.', '..wdeffffeWw.', '...llmmmmll..', '....ssssss...', '.............'],
    'laughing': ['.............', '.............', '....tttttt...', '....LLLLLL...', '..LLLLLLLLL..', '.LLL.....LLL.', 'LLL.......LL.', 'LL...........', '.............', '.............', '.............'],
    'worried': ['.......tttt..', '....ttsssst..', '......LLLLLL.', '...LLLLLLLLLL', 'LLLLLwdddwwLL', '.LwdHHdddewl.', '..WdHHdddeWw.', '..WdeeddeeWw.', '..wdeffffeWw.', '...wdfggfdw..', '...lllmmmll..'],
    'afraid': ['....tttttt...', '..LLLLLLLLLL.', 'LLLLWWWWWLLLL', '.LWWdddddWWl.', '..WdHHdddeWw.', '..WdHHddeeWw.', '..WdeeddeeWw.', '..WWdeffeWWw.', '...wWfggWWw..', '....llmmml...', '.............'],
    'cold': ['.............', '..tttttttttt.', '.SSSSSSSSSSS.', 'LLLLLLLLLLLLL', 'LLwdddddddwLL', '.LWdHHdddeWl.', '..WdHHdddeWw.', '..WdeeddeeWw.', '..wdeffffeWw.', '...wdfggfdw..', '....llmmml...'],
}
EYES = {k: W.eyes(v) for k, v in NEAR.items()}
BROWS = dict(M6.BROWS, cold=(44, ['bbbb........', 'bbbbbbbb....', '...bbbbbbbbb', '.......bbbbb']), worried=(39, ['.........bbb', '......bbbbbb', '...bbbbbb...', '.bbbbb......', '.bb.........']),
             afraid=(39, ['.......bbbb.', '....bbbbbbbb', '..bbbbbb....', '.bbb........']))
MOUTH = dict(M6.MOUTH, neutral=(58, 71, ['............o', '....rr.rr..oo', 'o.rrrrrrrrro.', '.ooooooooooo.', '...pphhppp...', '....pppp.....', '.....sss.....']),
             warm=(57, 71, ['o.............o', 'oo..rrr.rrr..oo', '.oorrrrrrrrroo.', '...ooooooooo...', '....pphhppp....', '.....pppp......', '......sss......']),
             worried=(59, 73, ['...rrrrr...', '.rrooooorr.', '.oo.....oo.', '...pphpp...', '....ppp....', '....sss....']),
             afraid=(59, 72, ['...rr.rr...', '..rrrrrrr..', '..oZZZZZo..', '..oMMMMMo..', '..oMMMMMo..', '...ooooo...', '...ppppp...', '....sss....']))


# ---- the hair: a few big locks from the parting, which is 4 px beside the middle, each with its own light and dark side
# name, line, half widths, light (where, half its length, how strong), how dark, dyed from
LEFT = [('hL1', [(70, 20.4), (53, 23), (39.6, 34.6), (35.4, 52), (35, 72), (35, 92), (33, 111), (34.4, 128), (41, 142)], (4.4, 6, 6.8, 6.8, 7, 7.6, 7.6, 5.8, 0), (0.17, 0.1, 1.5), 0.0, 0.7),
        ('hL2', [(68, 23), (55, 28), (46, 40), (42.6, 56), (43, 76), (46, 96), (48.4, 113), (47, 128), (43, 139)], (2.4, 5, 6, 5.6, 6, 6.6, 6, 4, 0), (0.42, 0.12, 1.2), 0.1, 0.74),
        ('hL3', [(68.4, 24.6), (59, 29.6), (50, 40), (45.4, 53), (44, 66), (45.6, 79), (50, 90), (50.6, 101)], (1.6, 4, 4.4, 3.6, 3.4, 3.6, 2.8, 0), (0.26, 0.1, 0.9), 0.8, None)]
RIGHT = [('hR1', [(64, 20.4), (81, 23), (92, 34.6), (95.4, 52), (95, 70), (93, 86), (89, 100)], (4.4, 6, 6.8, 6.6, 6.6, 6.4, 5), (0.24, 0.1, 0.9), 0.45, None),
         ('hR2', [(68.6, 23), (79, 28), (86.4, 40), (88.8, 56), (88.6, 74), (86.4, 93)], (2.2, 4.8, 5.8, 5, 4.6, 4), (0.5, 0.12, 0.7), 0.6, None),
         ('hR3', [(69, 24.6), (76, 29.6), (81.6, 40), (84.4, 52), (85, 64), (84, 76), (81.4, 87)], (1.4, 3.6, 4, 3.2, 3, 2.6, 0), (0.28, 0.1, 0.7), 1.0, None)]


def hair_back(f):
    f.form('hBack', spline([(65, 19), (50, 21.4), (38, 33), (34, 52), (35, 80), (44, 98), (64, 100), (84, 98), (94, 80), (96, 52), (92, 33), (80, 21.4)]), 'hair', k=0.3, lower=2.2)
    # the far side hangs down her back: its ends show between her waist and her arm
    f.lock('hB1', [(90, 84), (95, 102), (96, 119), (91, 136)], (6, 7.4, 6.4, 0), 'hair', light=(0.4, 0.2, 0.6), lower=0.7, cast=())
    f.ends('hB1', [(90, 84), (95, 102), (96, 119), (91, 136)], 0.42)


def hair(f):
    W.hairline(f, strands=())
    on = ['face', 'hLine', 'torso', 'top', 'armL', 'armR', 'sleeveL', 'sleeveR']
    keep = f.keep
    for rows in (RIGHT, LEFT):
        f.keep = keep if rows is RIGHT else None                                # the near side falls in front of her shoulder
        for i, (n, p, w, li, low, t0) in enumerate(rows):
            f.lock(n, p, w, 'hair', light=li, lower=low, root=0.6, tip=0.3, cast=((1, 1, 1.0), (2, 2, 0.6)), cast_on=on + [r[0] for r in rows])
            if t0:
                f.ends(n, p, t0, ph=i * 1.9)
    # three short strands fall over her brow
    for i, (p, w) in enumerate((([(67.4, 26), (62.4, 30), (58.4, 35.6), (57.6, 42)], (1.4, 2.5, 2, 0)), ([(68.6, 26), (73.6, 30), (76.6, 35), (77, 40.6)], (1.4, 2.2, 1.7, 0)), ([(68, 27), (66.4, 32), (67, 37.6)], (1.2, 1.7, 0)))):
        f.lock('hS%d' % i, p, w, 'hair', light=(0.45, 0.2, 0.7), lower=0.35, root=0.8, tip=0.2, cast=((1, 1, 1.0),), cast_on=['face', 'hLine', 'hL3', 'hR3'])


def build(face='neutral', wear='day'):
    f = Lady(RAMPS, MID, INNER, GAIN)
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
    return f


def bust(look='neutral', wear='day'):
    return build(look, wear).render()


def faces(wear='day'):
    return np.concatenate([bust(m, wear) for m in MOODS], axis=1)


def night(a):
    return moon(a, .75, [(RAMPS['top'][3], (8, 9, 15)), (RAMPS['top'][4], (8, 9, 15)), (RAMPS['knit'][4], (10, 11, 18)), (RAMPS['knit'][3], (8, 9, 14))])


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
