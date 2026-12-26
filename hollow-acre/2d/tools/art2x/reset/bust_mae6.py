#!/usr/bin/env python3
"""CAITLYN's bust (id mae, 25), the fourth construction, on the kit (bust_kit.py): the head stays even on its axis, both eyes on one
level; the body under it stands on one leg. Her hip goes out to the picture's left, the shoulder over it drops, the waist's other
side is long; round shoulders outside the hair, one hand on her belt, the other with its thumb in the jeans pocket.

  python3 bust_mae6.py <out.png> [look] [top|mourning]
  python3 bust_mae6.py install <folder>      the four sheets of six faces
  python3 bust_mae6.py judge <folder>        the critics' folder
  python3 bust_mae6.py bare <out.png>        head and body before hair and clothes (a gray dummy for a body)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_kit import *  # noqa: E402,F403
import bust_mae5 as M5  # noqa: E402
from bust_locks import Hair  # noqa: E402
from bust_mae5 import SK, X, Y, outline  # noqa: E402

MOODS = M5.MOODS
TP = dict(line='#121018', Q='#211f2a', R='#302e3b', T='#3f3d4b')                       # her top: cloth, three quiet steps
BK = dict(line='#0b0a0f', Q='#17161e', R='#22202a', T='#2f2d39', U='#45435a')          # in mourning
GOLD = ['#3d2416', '#6b4522', '#a06e2e', '#cb9c46', '#dbb057', '#efcf7c', '#fbe9b4']    # one step darker than her skin, in gray too
TIPS = ['#5e2c4c', '#8a4470', '#b86092', '#d97fae', '#e79bc1', '#f1bad3', '#fadbe7']
# ---- the typed outlines (cell px; a third value: a corner)
NECK = [(57, 72), (57, 85), (55.4, 91), (49, 96), (47, 104), (82, 102), (80, 94), (73, 90), (71, 84), (71, 72)]
TORSO = [(57, 86), (56, 91.4), (51, 95.6), (43, 99), (36, 101.4), (31, 106), (34, 113), (39, 120), (42, 127), (41.6, 134), (43, 142), (45.6, 149), (46, 154), (44, 161),
         (40, 168), (36.4, 176), (34.6, 185), (34.8, 195), (36, 205, 1), (89, 205, 1), (90, 197), (88.6, 187), (86, 177), (84, 167), (83.4, 158), (84.6, 149), (87.4, 140),
         (89, 131), (88, 122), (90, 113), (95, 105), (92, 98.6), (84, 95.4), (76, 92), (72, 88), (71, 84)]
ARM_L = [(40, 100), (33, 102.6), (28.4, 108), (26.4, 115), (24.6, 125), (20.6, 137), (15.4, 147), (13.6, 153), (16, 159), (22, 163.4), (30, 168), (38, 173.4), (44, 172), (46, 167),
         (40, 161), (33.4, 156), (30, 152), (31.6, 146), (36, 136), (40.4, 126), (43, 114), (43, 104)]
ARM_R = [(88, 97.4), (94, 99), (99, 103.4), (101.6, 110), (102.8, 121), (104, 133), (106, 143), (106.6, 150), (104.8, 158), (101.4, 167), (98.4, 175), (96.6, 182), (88, 180), (90, 172),
         (92.6, 163), (95, 154), (95.6, 146), (93.6, 136), (91.6, 126), (88, 116), (85, 106)]
HAND_L = [(38.4, 171), (43.6, 166.6), (49.6, 167.4), (53.6, 171), (53.4, 176.6), (49, 180.6), (43, 179.6), (39, 175.6)]
FINGERS_L = [((47.0, 179.0), (52.4, 187.0), 1.7), ((49.8, 177.6), (56.8, 186.8), 1.9), ((51.6, 174.8), (60.4, 184.0), 2.0), ((52.0, 171.6), (61.4, 179.4), 1.9)]
THUMB_L = ((48.6, 168.8), (56.6, 165.4), 1.9)
HAND_R = [(88.2, 178), (96.6, 180.4), (97.4, 186), (94.6, 191), (88.4, 190.6), (85, 186)]
FINGERS_R = [((95.4, 189), (94.6, 195.6), 1.5), ((92.8, 190), (92.0, 198.4), 1.7), ((89.8, 190), (88.8, 198.8), 1.8), ((87.0, 188), (85.8, 196), 1.7)]
THUMB_R = ((87.6, 181.6), (81.0, 188.0), 1.8)


def arms(c, m, k=SK):
    """each arm turns from its light side through its tone into the shade"""
    c.fill(m['armL'], k['base']); c.fill(m['armR'], k['base'])
    for q in ([(30, 107), (35, 103.6), (38, 108), (36.4, 117), (33, 127), (28, 138), (22, 148), (16.6, 152), (18.6, 145), (23.4, 135), (27, 122), (28, 112)],):
        c.fill(mask(q), k['light'], m['armL'])
    c.fill(mask([(31.6, 109), (34.6, 106), (35.4, 111), (33.6, 120), (30, 130), (29, 126), (30.4, 117)]), k['hi'], m['armL'])
    for q in ([(44, 108), (42.4, 122), (37, 135), (32, 146), (30, 152), (34, 157), (41, 162), (46, 167), (41, 165.4), (33, 160.4), (27.4, 155), (26.6, 149), (31.6, 139), (36.4, 127), (39.4, 114)],
              [(13, 154), (20, 158.4), (30, 163.6), (41, 169), (39, 175), (28, 169), (17, 162)]):
        c.fill(mask(q), k['shad'], m['armL'])
    for q in ([(44, 112), (42, 125), (37.4, 134), (33, 144), (32.6, 141), (37, 130), (40, 119)], [(16, 160), (22, 162), (31, 166.6), (40, 172), (37, 175), (24, 168)]):
        c.fill(mask(q), k['deep'], m['armL'])
    c.fill(mask([(89, 101), (94, 101.4), (97, 107), (97.6, 119), (98.6, 131), (100.4, 143), (99, 154), (96, 164), (94.6, 162), (97, 152), (96.6, 142), (94, 131), (91.6, 119), (88.6, 108)]), k['light'], m['armR'])
    c.fill(mask([(98, 102), (103, 110), (105, 128), (108, 146), (106, 159), (101, 170), (98, 183), (93.6, 182), (97, 170), (101, 159), (103, 148), (101.6, 134), (100, 118)]), k['shad'], m['armR'])
    c.fill(mask([(103, 118), (105.6, 134), (108, 148), (105.6, 160), (101, 170), (99, 182), (97.4, 182), (99.6, 170), (103, 159), (104.6, 148), (103, 134), (102, 122)]), k['deep'], m['armR'])
    outline(c, m['armL'], k['line']); outline(c, m['armR'], k['line'])


def fingers(c, seq, clip, k=SK, far=False):
    """from the little finger to the first; each a light side, its tone, a shade side and a dark rim where it lies on something"""
    out = np.zeros((H, W), bool)
    for a, b, r in seq:
        f = limb(a, b, r + .2, r - .35); c.fill((sh(f, 0, 1) | sh(f, 1, 0)) & ~f & ~clip, k['line'])
        c.fill(f, k['base']); c.fill(f & ~sh(f, 1, 1), k['base' if far else 'light']); c.fill(f & ~sh(f, -1, -1), k['shad']); out |= f
    return out


def hand_l(c, arm, k=SK):
    m = mask(HAND_L); f = fingers(c, FINGERS_L, arm | m, k)
    c.fill(m, k['base']); c.fill(m & ~sh(m, 3, 3), k['light']); c.fill(m & ~sh(m, -1, -2), k['shad'])
    t = fingers(c, [THUMB_L], arm, k); al = m | f | t
    c.fill(edge(al) & ~arm & ~sh(al, 1, 1), k['line'])
    for x, y in ((49, 177), (52, 174), (53, 171)): c.px(x, y, k['shad'])      # the knuckles
    return al


def hand_r(c, arm, k=SK, pocket=None):
    """her far hand hangs from its thumb, the thumb in the pocket"""
    t = limb(*THUMB_R[:2], THUMB_R[2], THUMB_R[2] - .3)
    if pocket is not None: t &= ~pocket
    c.fill((sh(t, 0, 1) | sh(t, -1, 0)) & ~t & ~arm, k['line']); c.fill(t, k['base']); c.fill(t & ~sh(t, -1, -1), k['shad'])
    f = fingers(c, FINGERS_R, arm, k, True); m = mask(HAND_R)
    c.fill(m, k['base']); c.fill(m & ~sh(m, -4, 0), k['shad']); c.fill(m & ~sh(m, 2, 1) & (X < 92), k['light']); al = m | f | t
    c.fill(edge(al) & ~arm & (~sh(al, -1, 0) | ~sh(al, 0, -1)), k['line'])
    return al


def head(c):
    m = mask(both([(64, 30), (52, 32), (46, 42), (44, 54), (45, 64), (48, 71), (54, 78), (60, 82), (64, 82.4)]))
    c.fill(m, SK['base'])
    c.fill(mask([(50, 42), (60, 36), (63, 44), (60, 50), (50, 52)]), SK['light'], m)
    c.fill(mask([(47, 65), (56, 65), (58, 71), (54, 75), (49, 71)]), SK['light'], m)
    c.fill(mask([(79, 40), (86, 40), (86, 70), (76, 80), (67, 84), (72, 78), (77, 70), (79.6, 58)]), SK['shad'], m)
    return m


def trunk(c, m):
    """neck, shoulders and the skin down to the top: the chin's shadow, the collarbones on the sloping shoulder line"""
    c.fill(m['torso'], SK['base']); c.fill(m['neck'], SK['base'])
    c.fill(mask([(35, 105), (43, 102.4), (54, 101.6), (61, 104), (60, 112), (52, 116), (43, 114), (36, 111)]), SK['light'], m['torso'])
    c.fill(mask([(69, 101), (77, 99.4), (85, 101), (85, 109), (77, 112), (70, 109)]), SK['light'], m['torso'])
    c.fill(mask([(56, 74), (72, 74), (72, 90), (70, 95), (65.6, 91), (60, 87), (56, 85)]), SK['shad'], m['neck'])
    c.fill(mask([(56, 74), (72, 74), (72, 86), (67, 86.4), (60, 84), (56, 82)]), SK['deep'], m['neck'])
    for q in ([(61, 99.6), (54, 99.4), (46, 101.4), (37, 104.6)], [(68, 98.4), (75, 96.6), (83, 97), (92, 99.6)]):
        c.fill(line(q, 1.2), SK['shad'], m['torso'])
    c.fill(line([(62, 95), (63.4, 101)], 1.0), SK['shad'], m['torso']); c.fill(line([(68, 95), (66.4, 101)], 1.0), SK['shad'], m['torso'])


def masks():
    return dict(neck=mask(NECK), torso=mask(TORSO), armL=mask(ARM_L), armR=mask(ARM_R))


BELT = [(35, 177.4), (48, 180.4), (62, 182.6), (76, 183.4), (91, 182.6)]


def belt_y(x):
    return np.interp(x, [p[0] for p in BELT], [p[1] for p in BELT])


def top(c, m, k=TP):
    """the black top: its neckline as it was, two quiet planes, folds that pull toward the hip she stands on"""
    t = mask([(46, 95.6, 1), (50, 95, 1), (51, 104), (53, 113), (58, 120), (64, 122), (70, 120), (75, 113), (77, 104), (78, 92.6, 1), (82, 93, 1), (83.4, 103), (86.4, 111), (92, 122, 1), (92, 200, 1),
              (30, 200, 1), (30, 122, 1), (41, 114), (44.6, 105)]) & (m['torso'] | sh(m['torso'], 1, 0)) & (Y < belt_y(X) + 1)
    c.fill(t, k['R'])
    for q in ([(41, 119), (46, 113), (52, 115), (58, 121), (62, 126), (61, 132), (55, 136), (48, 135), (42, 130)], [(67, 126), (72, 120), (79, 116), (84, 118), (85, 124), (80, 130), (73, 132), (68, 131)],
              [(45, 146), (52, 148), (53, 156), (48, 165), (44, 173), (40, 173), (43, 163), (46.6, 154)]):
        c.fill(mask(q), k['T'], t)
    for q in ([(41, 130), (45, 135), (52, 138), (59, 136), (64, 131), (69, 136), (76, 138), (83, 135), (89, 127), (86, 139), (79, 143), (70, 142), (64, 138), (58, 142), (49, 143), (43, 140)],
              [(84, 119), (90, 118), (89, 133), (84, 137), (86, 128)], [(79, 142), (88, 138), (83, 152), (84, 164), (89, 184), (79, 184), (78, 164)]):
        c.fill(mask(q), k['Q'], t)
    # the folds: each runs from her long side down to the hip, dark, with a lit lip under it
    for q in ([(83, 147), (74, 151), (63, 157.4), (53, 165), (46, 171.6), (55, 166.6), (66, 160.6), (76, 154.6)], [(84, 160), (75, 164.6), (65, 169), (55, 174), (48, 177), (59, 175.4), (70, 171.4), (79, 166)],
              [(44, 150), (51, 152.6), (59, 152.4), (52, 155.4), (45.6, 154.6)], [(43, 160.6), (49, 161.6), (54, 160.6), (49, 164), (42.6, 163.6)]):
        f = mask(q); c.fill(sh(f, 0, 2) & ~f, k['T'], t & (X < 76)); c.fill(f, k['Q'], t)
    outline(c, t, k['line'])
    return t


def jeans(c, m, wear):
    J = ('#446394', '#5f83b2', '#2f4472', '#1f2849', '#7d9cc4') if wear == 'top' else ('#25242e', '#33323e', '#1a1922', '#0f0e14', '#3c3b48')
    L = ('#7d5836', '#9a7147', '#5c3f27', '#3a2618') if wear == 'top' else ('#3a2c26', '#4c3a30', '#2a201c', '#15100e')
    j = m['torso'] & (Y >= belt_y(X)); c.fill(j, J[0])
    c.fill(mask([(34, 180), (42, 184), (52, 187), (54, 194), (50, 206), (34, 206)]), J[1], j)
    c.fill(mask([(72, 188), (92, 184), (94, 206), (74, 206), (76, 198)]), J[2], j)
    for q in ([(66, 191), (58, 193), (50, 198), (44, 204), (52, 200), (60, 195.6)], [(66, 194), (60, 199), (56, 206), (61, 202)], [(68, 192), (74, 196), (80, 203), (74, 200)]): c.fill(mask(q), J[2], j)
    c.fill(line([(66, 190), (66.4, 206)], 1.0), J[3], j); outline(c, j, J[3])
    b = j & (Y < belt_y(X) + 6.4); c.fill(b, L[0]); c.fill(b & (X < 52), L[1]); c.fill(b & (X > 78), L[2]); c.fill(b & (~sh(b, 0, 1) | ~sh(b, 0, -1)), L[3])
    y0 = int(belt_y(68))
    for y in range(y0, y0 + 8):
        for x in range(64, 73):
            if y in (y0, y0 + 7) or x in (64, 72): c.px(x, y, '#e2bf6a' if (x < 68 and y < y0 + 5) else '#a9823c')
    return b


def cardigan(c, m, k=BK):
    """at a funeral: a black cardigan over the same cut, buttoned to the collarbones, its sleeves to the wrist"""
    s = m['armL'] & ((X - 18) * .88 + (Y - 157) * .48 < 26.5); r = m['armR'] & (Y < 179)
    for q, far in ((r, 1), (s, 0)):
        c.fill(q, k['Q' if far else 'R'])
    c.fill(mask([(30, 107), (35, 103.6), (38, 108), (36, 118), (32, 129), (26, 141), (19, 151), (16.6, 151), (22, 138), (27, 122)]), k['T'], s)
    c.fill(mask([(13, 154), (20, 158.4), (30, 163.6), (41, 169), (39, 175), (28, 169), (17, 162)]), k['Q'], s); c.fill(mask([(44, 110), (42, 125), (36, 137), (31, 148), (29, 146), (35, 131), (40, 117)]), k['Q'], s)
    c.fill(mask([(90, 101), (95, 101.4), (98, 110), (99, 126), (101, 144), (97, 144), (95, 128), (90, 110)]), k['R'], r)
    for q in ([(20, 147), (26, 149), (32, 150), (25, 152.6), (18, 151.6)], [(21, 154), (28, 155), (34, 157), (27, 158.6)]): c.fill(mask(q), k['Q'], s)
    for q in ([(95, 147), (101, 146), (107, 143), (102, 149.6), (96, 150.4)],): c.fill(mask(q), k['T'], r)
    outline(c, s, k['line']); outline(c, r, k['line'])
    b = mask([(49, 95), (54, 98.6), (59, 101), (64, 102), (70, 100.6), (75, 97.6), (79, 93.6), (86, 95), (90, 100), (92, 112), (92, 206, 1), (30, 206, 1), (30, 122), (40, 112), (42, 101)]) & (m['torso'] | sh(m['torso'], 1, 0)) & (Y < belt_y(X) + 3)
    c.fill(b, k['R'])
    for q in ([(43, 102), (51, 100), (59, 105), (60, 116), (57, 125), (49, 128), (42, 124), (40, 114)], [(70, 104), (77, 100), (83, 104), (84, 115), (79, 124), (72, 126), (68, 116)], [(45, 146), (52, 148), (53, 156), (48, 165), (44, 176), (38, 176), (43, 163), (46.6, 154)]): c.fill(mask(q), k['T'], b)
    for q in ([(41, 127), (47, 132), (57, 132), (64, 130), (71, 132), (80, 130), (89, 124), (86, 137), (77, 140), (64, 137), (52, 140), (43, 137)], [(85, 100), (93, 104), (90, 126), (84, 142), (84, 162), (90, 188), (78, 188), (78, 162), (80, 142), (85, 124)],
              [(83, 149), (74, 153), (63, 159), (53, 166), (46, 172), (55, 168), (66, 162), (76, 156)], [(84, 163), (75, 168), (65, 173), (55, 178), (66, 176), (76, 171)], [(44, 150), (51, 152.6), (59, 152.4), (52, 155.4), (45.6, 154.6)]): c.fill(mask(q), k['Q'], b)
    c.fill(b & ~sh(b, 0, 2) & (Y < 104), k['U'])
    mid = lambda y: np.interp(y, [100, 126, 150, 182], [64.6, 65.4, 64.6, 62.6])
    for y in range(103, 188):
        x = int(round(mid(y)))
        if b[y, x + 2]: c.px(x + 2, y, k['line']); c.px(x - 2, y, k['T'])
    for y in range(107, 181, 11):
        x = int(round(mid(y)))
        for i, a_, b_ in ((0, '#6a6880', '#3c3a4a'), (1, '#565469', '#3c3a4a')): c.px(x + i - 1, y, a_); c.px(x + i - 1, y + 1, b_); c.px(x + i - 1, y + 2, k['line'])
    outline(c, b, k['line'])
    return s | r | b


# ---- the hair: one main tone, locks typed from the parting (4 px beside the middle), light only where a lock bends
HD = 2      # the head sits this much lower than its typed rows (a shorter neck)
MELT = [['#45261c', '#744630', '#ae7348', '#d59f68', '#e2b27a', '#f2cf9a', '#fbe9c8'], ['#4e2a34', '#7c4850', '#b56c70', '#d8908c', '#e4a79c', '#f0c4b4', '#f8dfd4']]


def lk(h, left, right, **kw):
    q = lambda ps: [(x, y + HD) for x, y in ps]
    kw.setdefault('gap', (None, 1)); return h.lock(q(left), q(right), **kw)


def hair_far():
    """the far side falls behind her shoulder"""
    h = Hair(W, H, GOLD, TIPS, line='#2a1a10', fade=1)
    h.back([(x, y + HD) for x, y in [(40, 40), (38, 66), (40, 92), (50, 98), (64, 96), (78, 98), (84, 60), (80, 30), (60, 26)]], 1)
    lk(h, [(66, 16), (78, 17.4), (87, 25), (91, 37), (92, 50), (91.4, 64), (90.4, 78), (90, 92), (91, 108)], [(66, 10.6), (78, 12.4), (88.6, 19), (95, 31.4), (97, 47), (96.6, 62), (96, 76), (95.4, 92), (94, 108)],
       dark=((0, .7), (.4, .5), (1, .3)), lights=[(.35, .24, .36, 2)], dye=False)
    lk(h, [(68, 28), (74, 31), (79, 38.6), (83.4, 48), (85.4, 57), (85.6, 67), (84, 78), (82.4, 90), (82, 104)], [(66, 15), (78, 16.4), (87.4, 25), (91.6, 37), (92.6, 50), (92, 64), (91, 78), (90.6, 94), (91, 108)],
       dark=((0, .85), (.4, .66), (1, .5)), lines=[(.52, .5, .08, .5, 2, 1), (.3, .34, .5, .9, 2, 1)], lights=[(.36, .2, .34, 4), (.68, .24, .33, 2)], dye=False, shadow=1)
    return h


def hair_near():
    h = Hair(W, H, GOLD, TIPS, line='#2a1a10', fade=27, strand=6.0); h.melt = MELT
    # the slim one that has come forward on the far side
    lk(h, [(84, 58), (83, 70), (80.6, 82), (78, 94), (76.8, 105), (77.4, 117), (81, 132)], [(89, 56), (89.6, 68), (88.4, 80), (86.4, 92), (85.4, 104), (84.6, 117), (81, 132)], dark=((0, .8), (.5, .64), (1, .5)), lights=[(.32, .34, .48, 2)])
    lk(h, [(68, 10.6), (57, 11.6), (45.4, 17), (37.4, 28.4), (33.6, 44), (33, 61), (33.6, 78), (35, 94), (35.4, 108), (36, 124), (41.4, 145)],
       [(68, 16), (57, 17), (47, 25), (41, 38), (39, 52), (38.6, 66), (40, 82), (42, 98), (43, 112), (44, 128), (41.4, 145)], dark=((0, .85), (.4, .74), (1, .6)), lite=((0, .2), (.3, .5), (.7, .35), (1, .1)), lights=[(.42, .2, .31, 3)])
    lk(h, [(68, 15.4), (56, 16.4), (46, 25), (40, 38), (38, 52), (37.6, 66), (38.4, 82), (40, 98), (41.4, 112), (42.4, 128), (46.4, 149)],
       [(68, 21), (59, 24), (51, 32), (46, 43), (43.4, 55), (43, 68), (45, 82), (48, 96), (50, 110), (51, 128), (46.4, 149)], dark=((0, .85), (.4, .74), (1, .6)), lite=((0, .1), (.3, .3), (.7, .2), (1, .1)),
       lines=[(.52, .5, .5, .92, 2, 1)], lights=[(.4, .19, .31, 4), (.36, .56, .66, 2)])
    lk(h, [(68, 20), (58, 23), (50, 31), (44.6, 43), (42, 55), (41.4, 68), (43.4, 82), (47, 97), (49, 112), (50, 124), (54.6, 137)],
       [(68, 27), (61, 29.4), (54, 36), (48.6, 45), (44.6, 55), (43.8, 66), (45.8, 79), (50, 92), (54, 106), (56.6, 121), (54.6, 137)], dark=((0, .85), (.4, .76), (1, .62)), lite=((0, .1), (.3, .3), (.7, .25), (1, .1)),
       lights=[(.42, .18, .3, 3), (.42, .6, .71, 3)])
    # the strand along her cheek; it swings out over the others
    lk(h, [(68, 23), (60, 26), (52.6, 34), (47, 44), (42.4, 56), (40.4, 68), (38.4, 80), (37, 92), (36.8, 104), (39.4, 122)],
       [(68, 29), (62, 31), (55, 37.6), (48.8, 46), (44.8, 56), (44.2, 68), (44.2, 80), (43.8, 92), (42.8, 104), (39.4, 122)], dark=((0, .88), (.4, .76), (1, .6)), lite=((0, .1), (.35, .35), (.7, .3), (1, .1)), lights=[(.4, .17, .28, 2), (.38, .57, .66, 2)])
    # two strands cross the parting: only a tone lighter, one thin line under each
    for a, b in (([(60, 14.6), (68, 14), (76, 17), (82.4, 24)], [(60, 16.2), (68, 16.4), (75, 19.4), (82.4, 24)]), ([(75, 20.4), (68, 20.6), (61.6, 23), (56, 28.6)], [(75, 22), (68.6, 23), (63, 25.4), (56, 28.6)])):
        lk(h, a, b, dark=((0, 1), (1, 1)), base=4, shadow=0, dye=False, gap=(None, None))
    return h


STEP = {SK['hi']: SK['base'], SK['light']: SK['base'], SK['base']: SK['shad'], SK['shad']: SK['deep']}


def hair(c, m):
    under = c.a.copy(); body = (m['torso'] | m['armR'] | m['neck'])
    f = hair_far(); a = f.paint(c.a, line=False); a[body] = under[body]; c.a[:] = a
    n = hair_near(); cast = (n.cast | sh(n.tone >= 0, 1, 2) | sh(n.tone >= 0, 2, 1)) & ~(n.tone >= 0)
    for hx, to in STEP.items():
        c.a[cast & np.all(under[..., :3] == hexc(hx)[:3], axis=-1) & np.all(c.a[..., :3] == hexc(hx)[:3], axis=-1)] = hexc(to)
    c.a[:] = n.paint(c.a, line=False)


# ---- the faces that changed
EYES = dict(M5.EYES,
    warm=(['....tttttt...', '..tsssssssst.', '..LLLLLLLLLL.', 'LLLLLLLLLLLLL', 'LLLwdddddwwLL', '.LwdHHdddewl.', '..WdHHdddeWw.', '..wdeffffeWw.', '...llmmmmll..', '....ssssss...', '..............'],
          ['...tttttt....', '.tsssssssst..', '.LLLLLLLLLL..', 'LLLLLLLLLLLLL', 'LLwwdddddwLLL', '.lwdHHdddewL.', '.wWdHHdddeW..', '.wWdeffffew..', '..llmmmmll...', '...ssssss....', '..............']),
    cold=(['.............', '.............', '..tttttttttt.', '.SSSSSSSSSSS.', 'LLLLLLLLLLLLL', 'LLwdddddddwLL', '.LWdHHdddeWw.', '..WdeeddeeWw.', '..wdeffffeWw.', '...wdfggfdw..', '....llmmml...'],
          ['.............', '.............', '.tttttttttt..', '.SSSSSSSSSSS.', 'LLLLLLLLLLLLL', 'LLwdddddddwLL', '.wWdHHdddeWL.', '.wWdeeddeeW..', '.wWdeffffew..', '..wdfggfdw...', '...lmmmll....']))
BROWS = dict(M5.BROWS, warm=(41, ['....bbbbbb..', '.bbbbbbbbbb.', 'bbb......cc.']), cold=(43, ['bbbb........', 'bbbbbbbb....', '...bbbbbbbbb', '.......bbbbb']),
             afraid=(39, ['.......bbbbb', '....bbbbbbbb', '..bbbbbb....', '.bbbb.......']))
MOUTH = dict(M5.MOUTH, afraid=(58, 73, ['....rr.rr....', '...ooooooo...', '..oMMMMMMMo..', '.ooMMMMMMMoo.', 'oo.ooooooo.oo', '...ppppppp...', '.....sss.....']))


def fig(look='neutral', wear='top'):
    c = C(); m = masks(); m['head'] = mask(both([(64, 30), (52, 32), (46, 42), (44, 54), (45, 64), (48, 71), (54, 78), (60, 82), (64, 82.4)]))
    arms(c, m); trunk(c, m)
    # the skin at the neckline, as it was: a soft plane on either side, one short shadow
    for q, k in (([(47, 113), (54, 111), (60, 115), (61, 121), (54, 121), (48, 120)], 'light'), ([(63, 112), (65, 112), (67, 119), (66, 126), (62, 126), (61, 119)], 'shad')): c.fill(mask(q), SK[k], m['torso'])
    c.fill(line([(64, 116), (64, 126)], 1.0), SK['deep'], m['torso'])
    b = jeans(c, m, wear); top(c, m, TP if wear == 'top' else BK)
    if wear != 'top': cardigan(c, m)
    hand_r(c, m['armR'], pocket=b)
    hand_l(c, m['armL'])
    f = C(); h = head(f); f.fill(edge(h) & (Y > 62), SK['line'])
    M5.face(f, look, EYES, BROWS, MOUTH, cheek=65 if look in ('warm', 'laughing') else 66, brow_x=48 if look == 'afraid' else 47)
    f.a[HD:] = f.a[:-HD].copy(); on = f.a[..., 3] > 0; c.a[on] = f.a[on]
    hair(c, m)
    e = edge(c.a[..., 3] > 0) & (Y < H - 1); c.a[e] = hexc('#2a1a10')
    return c


def faces(wear='top'):
    return np.concatenate([fig(m, wear).a for m in MOODS], axis=1)


def night(a):
    return moon(a, .75, [(TP['T'], (8, 9, 15)), (BK['U'], (12, 13, 20)), (BK['T'], (8, 9, 14))])


def bare(new=True):
    """to look at before hair and clothes: a gray dummy for a body, her own neck, arms, hands and head"""
    c = C(); m = masks(); arms(c, m); trunk(c, m)
    d = mask([(47, 98, 1), (51, 97, 1), (53, 108), (57, 116), (64, 119), (71, 115), (75, 106), (77, 94, 1), (81, 94, 1), (86, 106), (100, 122, 1), (100, 205, 1), (30, 205, 1), (30, 122, 1), (44, 112)]) & m['torso']
    for col, q in (('#6e6c80', None), ('#82809a', [(43, 112), (50, 114), (60, 122), (61, 132), (54, 137), (45, 134), (41, 125)]), ('#82809a', [(68, 122), (78, 113), (85, 116), (86, 126), (80, 133), (71, 132)]),
                   ('#5c5a6c', [(41, 130), (48, 138), (58, 137), (65, 131), (72, 136), (82, 134), (90, 126), (86, 142), (78, 144), (64, 140), (52, 143), (43, 140)]),
                   ('#5c5a6c', [(80, 142), (90, 134), (84, 156), (85, 170), (92, 205), (76, 205), (77, 176)]), ('#82809a', [(47, 148), (54, 150), (53, 160), (46, 174), (42, 190), (37, 190), (38, 176), (44, 163)])):
        c.fill(d if q is None else mask(q), col, d)
    outline(c, d, '#3a3848'); hand_l(c, m['armL']); hand_r(c, m['armR'])
    h = head(c); c.fill(edge(h) & (Y > 62), SK['line']); M5.face(c)
    e = edge(c.a[..., 3] > 0) & (Y < H - 1); c.a[e] = hexc('#2a1a10')
    return c


def install(folder):
    """the four sheets: her top and her mourning, by day and by night"""
    for wear, n in (('top', 'mae'), ('mourning', 'mae_mourning')):
        a = faces(wear); Image.fromarray(a).save(os.path.join(folder, n + '.png'), optimize=True); Image.fromarray(night(a)).save(os.path.join(folder, n + '_night.png'), optimize=True)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'bare': bare().save(sys.argv[2], 1)
    elif len(sys.argv) > 2 and sys.argv[1] == 'install': install(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == 'judge':
        import bust_f as BF
        a = fig().a; judge(sys.argv[2], a, night(a), faces(), 'mae', BF.NAME['mae'], BF.CHAT_LINE['neutral'])
    elif len(sys.argv) > 1: fig(*sys.argv[2:4]).save(sys.argv[1], 1)
    else: print(__doc__)
