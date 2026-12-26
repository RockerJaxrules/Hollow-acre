#!/usr/bin/env python3
"""CAITLYN's bust (id mae, 25), the seventh round, on the brush box (bust_men.Fig) with the women's arms (bust_arms.py): her head as it
was right (even, front on, a narrow round chin, both eyes on one row), long blonde hair in big locks that turn and curve out past her
shoulders with pink ends, glasses, a black scoop-neck top, jeans; one hand on her hip, the other's thumb hooked in her belt.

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
from bust_kit import C, both, judge, moon  # noqa: E402
from bust_men import MOODS, Fig, along, curve, oval, spline, tube  # noqa: E402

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
    'horn': ['#17161d', '#3a3848', '#565469', '#77758c'],
}
MID = {'skin': 4.1, 'hair': 3.4, 'melt1': 3.4, 'melt2': 3.4, 'pink': 3.4, 'top': 2.5, 'knit': 2.4, 'jeans': 2.5, 'slacks': 2.4, 'belt': 2.2, 'gold': 1.8, 'horn': 1.8}
GAIN = {'skin': 3.4, 'hair': 4.6, 'top': 3.6, 'knit': 3.8, 'jeans': 3.8, 'slacks': 3.6, 'belt': 3.0, 'gold': 3.0, 'horn': 3.0}
INNER = {'skin': '#7a3b33', 'hair': '#54321a', 'top': '#0b0a10', 'knit': '#08070b'}
SL, SR = (33.8, 105.4), (94.4, 103.0)                      # her shoulder joints: the one over the hip she stands on hangs lower


class Lady(Fig):
    """the box, and a place that is kept free of what is drawn next (shoulders the hair falls behind)"""
    keep = None

    def _put(self, name, m, *a):
        return super()._put(name, m & ~self.keep if self.keep is not None else m, *a)

    def ends(self, name, pts, t0, mats=('melt1', 'melt2', 'pink'), step=0.075, ph=0.0):
        """a lock's dyed end: the colour grows out of the strands, each a little earlier or later than the next"""
        P = curve(self._o(pts))
        d, t, sd = along(P, self.X, self.Y)
        tt = t + 0.04 * np.sin(d * sd * 1.25 + ph)
        for i, m in enumerate(mats):
            q = self.where(name) & (tt > t0 + i * step)
            self.mat[q] = self.mats.index(m)


TORSO = [(57, 80), (56.6, 90), (51, 95.6), (43, 99), (36, 101.4), (31, 106), (34, 113), (39, 120), (42, 127), (41.6, 134), (43, 142), (45.4, 149), (45.6, 154), (43.4, 161), (39.6, 168), (36.4, 176),
         (34.6, 185), (34.8, 195), (36, 206), (36, 206), (90, 206), (90, 206), (91, 197), (90, 187), (87.4, 177), (84.6, 167), (83.4, 158), (84.6, 149), (87.4, 140), (89, 131), (88, 122), (90, 113),
         (95, 105), (92, 98.6), (84, 95.4), (76, 92), (71.6, 88), (71, 80)]
TOP = [(46, 94), (46, 94), (50.4, 93.4), (50.4, 93.4), (51, 104), (53, 113), (58, 120), (64, 122), (70, 120), (75, 113), (77, 104), (78, 91), (78, 91), (82.4, 92), (82.4, 92), (83.6, 102), (87, 111), (92, 120),
       (92, 184), (92, 184), (78, 186), (62, 185), (48, 183), (34, 180), (34, 180), (34, 126), (41, 114), (45, 104)]
BELT = [(33, 178.6), (48, 182.4), (62, 184.4), (76, 184.6), (92, 182.6)]


def body(f, wear):
    day = wear == 'day'
    f.form('torso', spline(TORSO), 'skin', k=0.45)
    # the chin's shadow on the neck, the hollow between the collarbones
    f.plane('torso', [(55, 78), (73, 78), (73, 90), (69, 95), (64, 92), (58, 88)], -1.6, 1.0)
    f.plane('torso', [(55, 78), (73, 78), (73, 86), (66, 87.4), (57, 84)], -0.9, 0.8)
    f.fold('torso', [(61, 99.4), (54, 99.6), (46, 101.6), (37, 105)], w=3, d=1.2, lip=0.8, ends=(0.1, 0.4))
    f.fold('torso', [(67.4, 98.4), (75, 96.8), (83, 97.4), (92, 100)], w=3, d=1.2, lip=0.8, side=1, ends=(0.1, 0.4))
    f.glow('torso', (64.4, 99.6), 2.4, 3, -1.0)
    # the light from the upper left over the whole chest; at the neckline one short soft shadow
    f.glow('torso', (54, 109), 11, 9, 0.7, rot=-20)
    f.plane('torso', [(62.8, 111), (65.2, 111), (67, 119), (66.4, 127), (62, 127), (61, 119)], -1.0, 0.8)
    f.plane('torso', [(63.2, 115), (64.8, 115), (65, 127), (63, 127)], -1.0, 0.4)
    # jeans
    f.form('jeans', spline([(30, 178), (30, 178), (96, 180), (96, 180), (96, 208), (96, 208), (30, 208), (30, 208)]), 'jeans' if day else 'slacks', k=0.5, clip=['torso'], body=[spline(TORSO)])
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
    f.form('top', spline(TOP), 'top', k=0.5, clip=['torso', 'jeans'], body=[spline(TORSO)], cast=((0, 1, 0.7),), cast_on=['torso'])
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
                          (32, 126), (28, 108), (38, 98)]), 'knit', k=0.5, clip=['torso', 'jeans'], body=[spline(TORSO)], cast=((0, 1, 0.9),), cast_on=['torso'])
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
    f.form('belt', tube(BELT, (3.2, 3.3, 3.3, 3.3, 3.2), cap=False), 'belt', k=0.7, lower=0 if wear == 'day' else 1, clip=['torso', 'top', 'jeans', 'hookR'], cast=((0, 1, 1.0),), cast_on='jeans')
    f.form('buckle', spline([q for p in ((62, 180.4), (70.6, 181), (70.4, 188.4), (61.8, 187.8)) for q in (p, p)]), 'gold', k=0.7, cast=((1, 1, 1.0),), cast_on=['belt', 'jeans'])
    f.form('buckle.i', spline([q for p in ((64, 182.6), (68.6, 183), (68.4, 186.4), (63.8, 186)) for q in (p, p)]), 'belt', k=0.4, lower=0.6, group='buckle')


def arms(f, wear):
    on = ['torso', 'top', 'jeans']
    if wear == 'day':
        A.arm(f, 'belt', 'R', SR, on=None, lower=0.35)
        A.arm(f, 'hip', 'L', SL)
        f.melt([(26, 94), (44, 94), (44, 108), (38, 110), (26, 104)])
        f.melt([(86, 92), (104, 92), (104, 102), (92, 108), (86, 106)])
    else:
        A.sleeve(f, 'belt', 'R', SR, 'knit', lower=0.3)
        A.sleeve(f, 'hip', 'L', SL, 'knit')
        f.melt([(26, 92), (46, 92), (46, 106), (38, 109), (26, 104)])            # the seam is seen only under the arm
        f.melt([(84, 90), (104, 90), (104, 102), (92, 107), (84, 104)])
    A.hook(f, 'R', SR, on=on, lower=0.3)
    belt(f, wear)
    A.hand(f, 'belt', 'R', SR, on=on + ['belt'], lower=0.3, joined=wear == 'day')
    A.hand(f, 'hip', 'L', SL, on=on + ['belt'], joined=wear == 'day')
    if wear != 'day':
        for side, at, pose in (('R', SR, 'belt'), ('L', SL, 'hip')):
            x, y = A.turn([A.WRIST[pose]], side, at)[0]
            dx = -2.2 if side == 'R' else 3.4
            dy = 4.4 if side == 'R' else 3.6
            f.form('cuff' + side, tube([(x - dx, y - dy), (x + dx * 0.3, y + dy * 0.3)], (4.9, 4.7), cap=False), 'knit', lower=0.2, cast=((0, 1, 1.0),), cast_on='hand' + side)


HEAD = both([(64, 28), (52, 31), (46, 42), (44, 54), (45, 64), (48, 71), (54, 78), (60, 82), (64, 82.4)])


def head(f, look):
    f.form('face', spline(HEAD), 'skin', k=0.25, cast=((0, 2, 0.8), (0, 4, 0.6)), cast_on=['torso', 'top'])
    f.glow('face', (58, 45), 12, 11, 0.3)                                      # the forehead, soft
    f.glow('face', (52.6, 69), 6.5, 5.5, 0.4)
    f.plane('face', [(80, 40), (87, 40), (87, 70), (77, 80), (67, 84.4), (72, 78), (77.6, 70), (80, 58)], -1.0, 1.0)
    f.plane('face', [(44, 58), (46.6, 66), (53, 76), (60, 82), (56, 83), (44, 72)], -0.6, 0.8)
    c = C()
    M5.face(c, look, EYES, BROWS, MOUTH, cheek=65 if look in ('warm', 'laughing') else 66, brow_x=48 if look in ('afraid', 'cold') else 47)
    on = np.zeros((200, 128), bool)
    dy = int(f.at[1])
    src = np.roll(c.a, dy, 0)
    on = (src[..., 3] > 0) & f.where('face')
    f.over[on], f.on[on] = src[on][:, :3], True


# ---- the faces: hers from the round before, the warm, the cold and the neutral one typed anew
EYES = dict(M6.EYES, cold=(
    ['.............', '..tttttttttt.', '.SSSSSSSSSSS.', 'LLLLLLLLLLLLL', 'LLwdddddddwLL', '.LWdHHdddeWl.', '..WdHHdddeWw.', '..WdeeddeeWw.', '..wdeffffeWw.', '...wdfggfdw..', '....llmmml...'],
    ['.............', '.tttttttttt..', '.SSSSSSSSSSS.', 'LLLLLLLLLLLLL', 'LLwdddddddwLL', '.lwdHHdddeWL.', '.wWdHHdddeW..', '.wWdeeddeeW..', '.wWdeffffew..', '..wdfggfdw...', '...lmmmll....']))
BROWS = dict(M6.BROWS, cold=(44, ['bbbb........', 'bbbbbbbb....', '...bbbbbbbbb', '.......bbbbb']))
MOUTH = dict(M6.MOUTH, neutral=(58, 72, ['....rr.rr....', 'o.rrrrrrrrr.o', '.ooooooooooo.', '...pphhppp...', '....pppp.....', '.....sss.....']),
             warm=(57, 72, ['o.............o', 'oo..rrr.rrr..oo', '.oZZZZZZZZZZZo.', '..oZZZZZZZZZo..', '...ooooooooo...', '....pphhppp....', '.....pppp......']))


# ---- the hair: big locks from the parting, which is 4 px beside the middle; each has its own light and dark side
# name, line, half widths, light (where, half its length, how strong), dyed from
LEFT = [('hL1', [(67, 15.4), (51, 18), (37.4, 32), (33.6, 54), (33, 76), (28.6, 95), (20, 111), (15.4, 126), (20.6, 141)], (4.6, 7.6, 8.4, 7.4, 7, 7, 6.6, 5, 0), (0.17, 0.1, 1.5), 0.66),
        ('hL4', [(38, 58), (32.6, 78), (25, 93), (15.4, 103), (9.6, 114), (12.4, 124)], (3, 5.4, 5.8, 5, 3.8, 0), (0.42, 0.14, 1.2), 0.52),
        ('hL2', [(67, 18), (54, 24), (44, 38), (40, 57), (40.6, 78), (38, 97), (33, 116)], (2.4, 6, 6.8, 6, 5.6, 5, 0), (0.24, 0.1, 1.6), None),
        ('hL3', [(68, 20), (58, 26), (48.4, 37), (43.6, 52), (42.4, 67), (43.4, 81), (47.4, 94)], (1.6, 4.4, 4.8, 3.8, 3.6, 3.6, 0), (0.3, 0.12, 1.4), None)]
RIGHT = [('hR1', [(66, 15.4), (81, 17.8), (93, 32), (96.4, 53), (96, 76), (100.4, 94), (109, 108), (114, 122), (109.6, 137)], (4.6, 7.2, 8, 7.2, 7, 6.8, 6.4, 5, 0), (0.18, 0.08, 0.9), 0.66),
         ('hR4', [(92, 58), (97, 78), (105, 92), (115, 101), (121, 111), (118.4, 121)], (3, 5.2, 5.6, 4.8, 3.6, 0), (0.42, 0.12, 0.8), 0.52),
         ('hR2', [(68, 18), (79, 23.6), (87.4, 37), (90.6, 56), (90, 77), (92, 96), (97, 114)], (2.2, 5.6, 6.4, 5.8, 5.6, 5, 0), (0.26, 0.1, 1.3), None),
         ('hR3', [(68.6, 21), (75.6, 28), (81.6, 39), (85, 52), (86, 66), (84.6, 79), (81, 91)], (1.4, 4, 4.6, 3.8, 3.6, 3.4, 0), (0.3, 0.12, 1.2), None)]


def hair(f):
    for rows, low in ((RIGHT, 0.45), (LEFT, 0.0)):
        for i, (n, p, w, li, t0) in enumerate(rows):
            f.lock(n, p, w, 'hair', light=li, lower=low, root=0.6, tip=0.3, cast=((1, 1, 1.0), (2, 2, 0.6)), cast_on=['face', 'torso', 'top', 'armL', 'armR', 'sleeveL', 'sleeveR'] + [r[0] for r in rows])
            if t0:
                f.ends(n, p, t0, ph=i * 1.9)
    # two strands cross the parting
    f.lock('hX1', [(60, 16.4), (68, 16), (76, 19), (83, 25)], (0.8, 2, 1.8, 0), 'hair', light=(0.45, 0.2, 0.8), cast=(), group='hR2')
    f.lock('hX2', [(75, 19.6), (68, 20.4), (61, 24), (55.6, 30)], (0.6, 1.8, 1.6, 0), 'hair', light=(0.5, 0.2, 0.8), cast=(), group='hL3')


def build(face='neutral', wear='day'):
    f = Lady(RAMPS, MID, INNER, GAIN)
    f.at = (0, 0)
    f.form('hBack', spline([(64, 14), (48, 16), (36, 27), (32, 50), (33, 80), (42, 98), (64, 100), (86, 98), (96, 80), (97, 50), (93, 27), (80, 16)]), 'hair', k=0.3, lower=2.2)
    f.at = (0, -2)
    body(f, wear)
    arms(f, wear)
    shoulders = f.where(['torso', 'top', 'armL', 'armR', 'sleeveL', 'sleeveR', 'jeans', 'handL', 'handR'])
    f.at = (0, 0)
    head(f, face)
    neck = f.cover([[(40, 60), (88, 60), (88, 90), (78, 92), (52, 92), (40, 90)]]) >= 0.5
    f.keep = shoulders & ~neck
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
