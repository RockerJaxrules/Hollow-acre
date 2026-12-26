#!/usr/bin/env python3
"""bust_lyle.py: Dr Lyle Ashby's talk-box bust. He is so very sorry; he is with a patient.

The same man as his walking figure (spr/v3/people/lyle.png): grey hair brushed back, a grey moustache, gold spectacles,
blue eyes, a white coat over a bottle green waistcoat with a watch chain, a wine red bow tie. His near hand holds the
handle of his grandfather's Company bag, his far hand the lapel of his coat. In mourning: the same coat in black, no bag.

  python3 bust_lyle.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline, oval  # noqa: E402

PID, NAME = 'lyle', 'Dr Ashby'
SAYS = '\u201cGood morning. I\u2019m so very sorry. I\u2019m with a patient.\u201d'
RAMPS = {
    'skin': ['#66392f', '#a06a53', '#c78e70', '#e2b18e', '#f3cda6', '#fee6c6'],
    'flush': ['#66332d', '#a05a4c', '#cb7f69', '#e39f86', '#f3bd9f', '#fddcc2'],
    'hair': ['#3c3a43', '#5c5b64', '#80818a', '#a4a7ab', '#c7c9c8', '#ebeae4'],
    'coat': ['#59596a', '#84859a', '#acadba', '#d0cfd2', '#ece8e1', '#fffcf4'],
    'vest': ['#0c211e', '#13332d', '#1d4a3d', '#2c6650', '#468468', '#6fa588'],
    'linen': ['#6d6a76', '#9c99a4', '#c6c3c8', '#ebe6df', '#fffaf1'],
    'wine': ['#33121f', '#531d2e', '#782f3b', '#9e4a4c', '#c66e63', '#eaa08a'],
    'bag': ['#26121a', '#432026', '#643333', '#874d42', '#ab6f5a', '#d39d82'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
}
MID = {'skin': 3.6, 'flush': 3.6, 'hair': 3.0, 'coat': 3.6, 'vest': 2.6, 'linen': 3.0, 'wine': 2.7, 'bag': 2.6, 'brass': 2.6}
GAIN = {'skin': 3.0, 'flush': 3.0, 'hair': 4.4, 'coat': 4.0, 'vest': 4.2, 'linen': 3.4, 'wine': 4.4, 'bag': 4.2, 'brass': 4.4}
INNER = {'skin': '#512c25', 'coat': '#4b4a5a', 'linen': '#6d6a76', 'hair': '#3c3a43'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'coat': ['#15141b', '#23222b', '#33333d', '#474752', '#5f606d', '#7f808f'], 'vest': _B, 'wine': _B}
SK0 = '#75463a'
PAL = {'b': '#3a2520', 'k': '#101622', 'i': '#24466a', 'j': '#4a83ae', 'J': '#93c0de', 'w': '#e0ddd6', 'W': '#ffffff', 'q': '#aeabaa',
       '0': '#66392f', '1': '#a06a53', '2': '#c78e70', '3': '#e2b18e', '4': '#f3cda6', '5': '#fee6c6', 'm': '#54241f', 'l': '#a8604f', 'L': '#cb826b',
       't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540', 'G': '#8a5f22', 'H': '#c4933a', 'I': '#ecc75e'}

TORSO = both([(64, 90), (50, 90), (40, 95.4), (30, 100.4), (20, 107), (16.6, 118), (20.6, 132), (25.6, 148), (26.6, 168), (25, 208), (25, 208)])
H = dict(face=[(64, 34), (53, 34.8), (46, 39), (45, 50), (45, 61), (46.6, 72), (51.6, 81), (58.6, 87.4), (64, 88.4)],
         skull=[(64, 25), (55.8, 25.8), (48.6, 29.6), (44.2, 36.4), (42.8, 45.6), (44.4, 55.6), (51, 62), (64, 64)],
         ear=[(46.2, 50), (42.6, 48.4), (39.4, 50.4), (38.6, 54.8), (40, 60.6), (42.8, 64), (46.2, 63)],
         ey=57, ex=48, chin=88, lid='open', my=79, mw=6.4, smile=0.3,
         nose=dict(top=51, base=71, bridge=2.5, wing=5.6, ball=4.2, tip=1.0, red=True),
         brow=dict(pts=[(60.2, 47.8), (54.4, 45.8), (46.8, 48.8)], w=(1.4, 2.1, 0.4), mat='hair', light=(0.4, 0.3, 0.6), far=(0.4, 0.3, 0.3), lower=0.8),
         stache=dict(pts=[(65.6, 72.6), (57.8, 73.6), (49.6, 78.6)], w=(2.2, 3.7, 0.4), mat='hair', light=(0.45, 0.2, 1.0), far=(0.35, 0.2, 0.5)),
         flush=[(46, 65), (52, 64.4), (57, 67), (55, 72), (47, 71.6)],
         marks=[([(56, 39.6), (64, 38.6), (64, 38.6)], (2, 2), None), ([(58, 73), (54.6, 76.4), (53.6, 80.6)], (2, 1, 2), None)],
         torso=TORSO, neck=[(64, 80), (54.4, 80), (53.6, 95), (58, 102), (64, 104)],
         arms=[[([(24.6, 115), (18, 129), (13.4, 143), (13, 154)], (11, 11.2, 10.8, 10.4)), ([(13, 154), (18, 163), (26, 166.4), (34, 164.4)], (10.4, 10.2, 9, 7.6))],
               [([(103.4, 115), (109.6, 129), (113.6, 143), (113.4, 155)], (10.8, 11, 10.8, 10.4)), ([(113.2, 155), (108, 153), (99, 145), (92, 136)], (10.4, 10.4, 9, 7.4))]],
         hands=[[(33, 157), (42, 156), (48, 161), (47, 168), (39, 171), (32, 171)], [(94, 138), (95, 130), (89, 124), (81, 126), (79, 133), (84, 140), (90, 142)]])


def body(f, mourn):
    v, c = f.ramps['vest'], f.ramps['coat']
    f.form('torso', spline(TORSO), 'coat', k=0.55)
    f.form('neck', spline(both(H['neck'])), 'skin', k=0.5, lower=0.9)
    f.form('front', spline(both([(64, 98), (52, 94), (50, 104), (56, 122), (64, 134)])), 'linen', k=0.3, clip=['torso', 'neck'])
    f.form('vest', spline(both([(64, 131), (64, 131), (57, 118), (50.6, 104), (46, 98), (43, 112), (45, 150), (44.6, 192), (56, 196), (62, 203), (64, 199)])), 'vest', k=0.5, clip=['torso', 'front'], cast=((0, -1, 0.8),), cast_on='front')
    f.form('trs', spline(both([(64, 199), (62, 203), (56, 196), (44, 192), (44, 208), (44, 208), (64, 208)])), 'vest', k=0.4, lower=1.4, clip='torso')
    f.fold('vest', [(66.4, 132), (66.8, 165), (66.4, 200)], w=3.2, d=1.4, lip=0.9, side=-1, ends=(0.01, 0.02))
    f.ink([(67, 133), (67.4, 165), (67, 197)], v[0], on='vest')
    for y in (140, 153, 166, 179):
        f.form('vb%d' % y, oval((63, y), 1.7, 1.7), 'brass', k=1.0, lower=0.2, cast=((1, 1, 1.0),), cast_on='vest')
    if not mourn:                                            # the watch chain hangs from a button to the pocket
        f.ink([(64, 166), (67.4, 171.4), (71.4, 171.4), (74, 164.6)], [RAMPS['brass'][3], RAMPS['brass'][1], RAMPS['brass'][3], RAMPS['brass'][2], RAMPS['brass'][3], RAMPS['brass'][1], RAMPS['brass'][3]], on='vest')
        f.form('pock', tube([(69.6, 163), (79, 162.4)], (1.6, 1.6), cap=False), 'vest', k=0.6, lower=0.3, clip='vest', cast=((0, 1, 1.2),), cast_on='vest')
    f.fold('vest', [(48, 172), (56, 176), (64, 175)], w=5, d=1.2, lip=0.7, ends=(0.05, 0.5))
    for n, q, low, s in (('N', lambda p: p, 0, 1), ('F', mir, 0.8, -1)):
        f.form('ct' + n, spline(q([(47, 93), (47, 93), (38, 97), (30, 102), (23, 113), (24, 140), (24, 208), (24, 208), (49.6, 208), (49.6, 208), (51.6, 176), (52.6, 146), (52.6, 146), (47.6, 124)])), 'coat', k=0.5, lower=low, body=[spline(TORSO)], clip=['torso', 'vest', 'front', 'neck', 'trs'], group='torso', cast=((1, 1, 1.4), (1, 2, 0.9)), cast_on=['vest', 'front', 'trs', 'pock'])
        f.ink(q([(52.6, 147), (51.6, 176), (49.6, 199)]), c[0], on='ct' + n)
        f.fold('ct' + n, q([(25, 131), (32, 137), (43, 138)]), w=6, d=1.5, lip=0.7, side=s, ends=(0.05, 0.7))
        f.fold('ct' + n, q([(28, 176), (37, 184), (40, 202)]), w=7, d=1.4, lip=0.7, side=-s, ends=(0.1, 0.1))
        f.form('lap' + n, spline(q([(49.6, 89), (49.6, 89), (42, 93.6), (37.6, 101), (39.6, 110), (39.6, 110), (43.6, 110.6), (43.6, 110.6), (40.6, 117), (46, 131), (53, 147), (53, 147), (54, 128), (51, 110), (47.4, 100)])), 'coat', k=0.5, lower=low * 0.8, cast=((1, 1, 1.5), (1, 2, 0.9)), cast_on=['torso', 'vest', 'front', 'neck', 'ctN', 'ctF'])
        f.ink(q([(43.6, 110.8), (48, 108)]), c[1], on='lap' + n)
        f.form('sc' + n, spline(q([(52, 88), (52, 88), (49.6, 93.6), (54.6, 103.4), (54.6, 103.4), (63.6, 100.4), (63.6, 100.4)])), 'linen', k=0.5, lower=low * 0.5, cast=((0, 1, 1.4), (0, 2, 0.6)), cast_on=['front', 'neck', 'lapN', 'lapF', 'vest'])
        f.form('bow' + n, spline(q([(63, 102.6), (56, 98.4), (52.4, 99.4), (52, 104.6), (53, 109), (56.4, 109.6), (63, 105.8)])), 'wine', k=0.8, lower=low * 0.4, group='bow', cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['front', 'vest', 'scN', 'scF', 'lapN', 'lapF'])
        f.fold('bow' + n, q([(62.4, 104.2), (58, 103.4), (54, 104)]), w=2.6, d=1.2, lip=0.7, side=s, ends=(0.05, 0.4))
    f.form('knot', oval((64, 104.4), 2.8, 3), 'wine', k=1.0, group='kn', cast=((1, 1, 1.0),), cast_on=['bowN', 'bowF'])


def arms(f, mourn):
    on = ['torso', 'ctN', 'ctF', 'vest', 'lapN', 'lapF']
    if mourn:
        M.arm_down(f, 'armF', (103.4, 115), 1, 'coat', (10.8, 10.4, 7.8), lower=0.6)
        M.arm_down(f, 'armN', (24.6, 115), -1, 'coat', (11, 10.6, 8))
    else:
        f.form('armF.up', tube(*H['arms'][1][0]), 'coat', group='armF', lower=0.7, cast=((-1, 1, 1.0),), cast_on=on)
        f.form('armN.up', tube(*H['arms'][0][0]), 'coat', group='armN', cast=((2, 1, 1.0),), cast_on=on)
        for n, q, s in (('armF', mir, 1), ('armN', lambda p: p, -1)):
            f.fold(n, q([(29, 125), (22, 131), (10, 134)]), w=6, d=1.4, lip=0.6, side=s, ends=(0.1, 0.7))
    f.melt([(12, 96), (47, 96), (41, 121), (12, 121)])
    f.melt([(81, 96), (116, 96), (116, 121), (87, 121)])


def bag(f):
    """the Company's bag, held by its handle at his near side"""
    on = ['torso', 'ctN', 'vest', 'trs', 'armN', 'lapN']
    b, r = f.ramps['bag'], RAMPS['brass']
    f.form('hdl', tube([(27, 184), (28, 173), (35, 168), (45, 168), (52, 173), (53, 184)], (2.1, 2.1, 2.1, 2.1, 2.1, 2.1)), 'bag', k=1.0, lower=0.4, cast=((1, 2, 1.2),), cast_on=on)
    f.form('bag', spline([(18, 184), (24, 180.6), (40, 179.4), (57, 180.6), (63, 184), (68, 196), (69, 212), (69, 212), (11, 212), (11, 212), (12, 196)]), 'bag', k=0.6, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on)
    f.form('jaw', spline([(17.4, 183), (24, 179.6), (40, 178.4), (57, 179.6), (63.6, 183), (62, 187), (40, 188), (19, 187)]), 'bag', k=0.7, lower=-0.6, cast=((0, 1, 1.6), (0, 2, 0.8)), cast_on='bag')
    f.fold('bag', [(26, 189), (22, 199), (22, 210)], w=6, d=1.3, lip=0.8, side=-1, ends=(0.1, 0.1))
    f.fold('bag', [(55, 189), (59, 199), (59, 210)], w=6, d=1.3, lip=0.8, side=1, ends=(0.1, 0.1))
    f.form('lock', spline([(35.6, 184), (35.6, 184), (44.6, 184), (44.6, 184), (44, 191.6), (40, 193.4), (36.2, 191.6)]), 'brass', k=0.5, cast=((1, 1, 1.4),), cast_on=['bag', 'jaw'])
    f.px('187 39 kk\n188 39 kk\n189 39 kk', {'k': r[0]}, on='lock')
    f.form('armN.low', tube(*H['arms'][0][1]), 'coat', group='armN', cast=((1, 1, 1.4), (0, 3, 0.8)), cast_on=on + ['hdl', 'jaw'])
    f.fold('armN', [(24.6, 147), (17, 150), (3, 147)], w=6, d=1.6, lip=0.7, side=-1, ends=(0.05, 0.6))
    f.fold('armN', [(25, 149), (17, 156), (5, 159)], w=6, d=1.5, lip=0.7, side=-1, ends=(0.05, 0.6))
    f.form('cuffN', tube([(29.4, 166), (35.6, 164)], (8, 7.6), cap=False), 'coat', cast=((1, 1, 1.4),), cast_on=on + ['hdl'])
    c = dict(cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=on + ['hdl', 'jaw', 'fist'])
    f.form('fist', spline([(34, 157), (41, 156), (48.6, 158), (51.6, 162.6), (50, 168), (43, 170.4), (34.6, 171)]), 'skin', k=0.7, group='fist', **c)
    for i, (p, w) in enumerate((([(37.6, 163.6), (37.6, 169), (38.4, 173.4)], (2.4, 2.4, 1.8)), ([(41.8, 163.4), (42.2, 169.6), (43, 175)], (2.6, 2.7, 2.0)), ([(46.2, 162.8), (47, 169), (47.8, 174.4)], (2.7, 2.7, 2.0)), ([(50, 162), (51, 167), (51.4, 171.4)], (2.5, 2.5, 1.9)))):
        f.form('fist.f%d' % i, tube(p, w), 'skin', k=0.95, group='ff%d' % i, inner=SK0, **c)
    f.melt([(33, 155), (52, 155), (52, 163.4), (33, 163.4)])
    f.px('160 40 55\n159 45 55\n160 49 5', PAL, on='fist')


def far_hand(f):
    """his far hand on the lapel: four fingers behind its edge, the thumb in front"""
    on = ['torso', 'ctF', 'vest', 'lapF', 'pock', 'vb140', 'vb153']
    f.form('armF.low', tube(*H['arms'][1][1]), 'coat', group='armF', lower=0.3, cast=((-1, 1, 1.4), (-1, 4, 0.9)), cast_on=on)
    f.fold('armF', [(103, 151), (110, 154), (121, 150)], w=6, d=1.6, lip=0.7, ends=(0.05, 0.6))
    f.fold('armF', [(103, 148), (108, 143), (118, 140)], w=6, d=1.4, lip=0.6, side=-1, ends=(0.05, 0.6))
    f.form('cuffF', tube([(96, 141.6), (90.4, 134.6)], (7.8, 7.4), cap=False), 'coat', lower=0.2, cast=((-1, 1, 1.4),), cast_on=on)
    c = dict(cast=((-1, 1, 1.4), (0, 2, 0.8)), cast_on=on + ['fhd'])
    f.form('fhd', spline([(94, 130.6), (91, 124.6), (85.6, 121.6), (80.4, 123.6), (78.4, 129), (81, 135.6), (87, 139)]), 'skin', k=0.7, group='fhd', lower=0.1, **c)
    for i, (p, w) in enumerate((([(84, 135.6), (78.4, 135.4), (74.4, 133)], (2.4, 2.4, 1.8)), ([(82.6, 131.8), (76.4, 131), (72.4, 128)], (2.6, 2.6, 1.9)), ([(82.4, 127.8), (76.8, 126.4), (73.4, 123.4)], (2.6, 2.6, 1.9)), ([(84, 124.2), (79.6, 122), (77, 118.8)], (2.4, 2.4, 1.8)))):
        f.form('fhd.f%d' % i, tube(p, w), 'skin', k=0.95, group='hf%d' % i, inner=SK0, **c)
    f.form('fhd.th', tube([(89.6, 125), (87.6, 119.6), (84.6, 115.6)], (2.6, 2.5, 1.9)), 'skin', k=0.9, group='hth', inner=SK0, **c)
    f.melt([(82, 121), (95, 121), (95, 139), (82, 139)])
    f.px('126 82 5\n130 82 55\n134 84 5', PAL, on='fhd')


# grey hair brushed back off a high forehead, a parting on his right; fuller over the ears
LOCKS = [('b1', [(82, 40), (87.4, 47), (86.6, 57)], (3, 4.2, 0), (0.35, 0.16, 0.5)), ('b2', [(46, 40), (40.6, 47), (41.2, 57.6)], (3, 4.2, 0), (0.4, 0.2, 1.0)),
         ('l1', [(53, 35.6), (47, 31), (41.4, 37), (41, 48)], (2, 4.4, 4.6, 0), (0.5, 0.2, 1.2)), ('l6', [(56, 27), (70, 25), (82, 31), (87.2, 47)], (3, 5.4, 5.4, 0), (0.35, 0.13, 0.7)),
         ('l5', [(55, 29.6), (68, 27.4), (78.4, 32.6), (83.6, 44)], (3, 5, 4.6, 0), (0.4, 0.13, 0.9)), ('l4', [(54, 32.4), (65, 30.6), (75, 34), (80.6, 41.6)], (2.8, 4.4, 4, 0), (0.42, 0.14, 1.1)),
         ('l3', [(53, 34.8), (62, 33.4), (70, 35.6), (75, 39.4)], (2.4, 3.6, 3.2, 0), (0.42, 0.16, 1.2))]


def glasses(f):
    """gold spectacles, wider than high; the light runs along the top of the rim"""
    ex, ey, rows = 47, H['ey'], []
    for y, r in ((-4, '.HIIIIIIIIIH.'), (-3, 'H...........H'), (-2, 'I...........H'), (-1, 'I...........H'), (0, 'H...........G'), (1, 'H...........G'), (2, 'H...........G'), (3, 'G...........G'), (4, '.GG.......GG.'), (5, '...GGGGGGG...')):
        rows += ['%d %d %s' % (ey + y, ex, r.replace('.', '-')), '%d %d %s' % (ey + y, 127 - ex - 12, r[::-1].replace('.', '-'))]
    rows += ['%d 60 HIIIIIIH' % (ey - 2), '%d 45 HH' % (ey - 2), '%d 81 HG' % (ey - 2)]
    f.px('\n'.join(rows), PAL, on=['face', 'nose', 'earN', 'earF'])


def head(f, face, mourn):
    f.form('mass', spline(both([(64, 22.6), (55, 23.2), (47, 27), (42, 35), (40.6, 46), (43, 56), (52, 59), (64, 59)])), 'hair', k=0.6, lower=0.6, group='mass')
    F.bare(f, H, face, skull=False, cast_on=['neck', 'scN', 'scF', 'bowN', 'bowF', 'knot', 'mass', 'front'])
    F.eyes(f, H, face, PAL)
    F.marks(f, H, face, RAMPS['skin'])
    F.mouth(f, H, face, PAL)
    F.stache(f, H, face)
    F.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    F.brows(f, H, face)
    glasses(f)
    for n, p, w, li in LOCKS:
        f.lock(n, p, w, 'hair', light=li, root=0.4, tip=0.2, lower=0.4 if n in ('b1', 'l6') else 0, cast=((0, 1, 1.0), (1, 2, 0.5)), cast_on=['face', 'mass', 'earN', 'earF'] + [q[0] for q in LOCKS])


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    body(f, mourn)
    arms(f, mourn)
    if not mourn:
        bag(f)
        far_hand(f)
    head(f, face, mourn)
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         38      33 to 36.5
eyes, both alike, width x height     11 x 5  8 to 12 x 4 to 6
iris width                           5       5 to 6
chin to the crown                    66      62 to 75
mouth width                          13      12 to 14
shoulders, deltoid to deltoid        95      96 to 100
shoulders with sleeves               122     105 to 121
upper arm, sleeve                    22      22 to 25"""
WHO = 'A country doctor of about sixty, very polite and always just about to go back to a patient. He keeps an old bag he has never opened.'
HEADBOX = (28, 14, 100, 124)

if __name__ == '__main__':
    M.cli(globals())
