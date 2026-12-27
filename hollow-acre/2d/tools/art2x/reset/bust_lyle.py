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
import bust_gent as G  # noqa: E402
import bust_hands as N  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import tube, spline, oval  # noqa: E402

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
MID = {'skin': 3.6, 'flush': 3.6, 'hair': 3.0, 'coat': 3.0, 'vest': 2.6, 'linen': 3.0, 'wine': 2.7, 'bag': 2.6, 'brass': 2.6}
GAIN = {'skin': 3.0, 'flush': 3.0, 'hair': 4.4, 'coat': 4.0, 'vest': 4.2, 'linen': 3.4, 'wine': 4.4, 'bag': 4.2, 'brass': 4.4}
MATT = {'coat': (0.3, 0.15), 'vest': (1.2, 0.6), 'hair': (1.6, 0.6)}
INNER = {'skin': '#512c25', 'coat': '#4b4a5a', 'linen': '#6d6a76', 'hair': '#3c3a43'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'coat': ['#101016', '#1b1b23', '#292933', '#373742', '#484854', '#5d5d6a'], 'vest': _B, 'wine': _B}
SK0 = '#75463a'
PAL = {'b': '#3a2520', 'k': '#101622', 'i': '#24466a', 'j': '#4a83ae', 'J': '#93c0de', 'w': '#e0ddd6', 'W': '#ffffff', 'q': '#aeabaa',
       '0': '#66392f', '1': '#a06a53', '2': '#c78e70', '3': '#e2b18e', '4': '#f3cda6', '5': '#fee6c6', 'm': '#54241f', 'l': '#a8604f', 'L': '#cb826b',
       't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540', 'G': '#8a5f22', 'H': '#c4933a', 'I': '#ecc75e'}

TORSO = both([(64, 90), (50, 90), (40, 95.4), (30, 100.4), (20, 107), (16.6, 118), (20.6, 132), (25.6, 148), (26.6, 168), (25, 208), (25, 208)])
STANCE = dict(lean=-1.2, slope=1.6, sway=1.0, turn=-1.0)
H = dict(typed=True, brows=dict(T.BROWS, worried=(-3.6, 0.2, 3.8, -0.6)), face=[(64, 32), (54, 33), (47.6, 38), (46.4, 49), (46.8, 60), (48.4, 70), (52, 80), (57.6, 87.4), (64, 89.6)],
         skull=[(64, 22.6), (55.4, 23.6), (48.4, 28), (44.8, 35.4), (44, 45), (45.4, 55), (51, 62), (64, 64)],
         ear=[(47.6, 51), (44.8, 49.2), (42, 50.6), (41.2, 54.6), (42.2, 59.8), (44.6, 62.8), (47.4, 61.6)],
         ey=57, ex=49, play=1.0, earin=0.6, earjoin=True, chin=88, lid='open', my=79, mw=6.4, smile=0.3,
         nose=dict(top=50, base=71, bridge=2.1, wing=4.8, ball=3.5, tip=1.6, bump=0.3),
         brow=dict(pts=[(59.4, 46.6), (54, 45.2), (46.6, 48.8)], w=(1.1, 1.8, 0.4), mat='hair', light=(0.4, 0.3, 0.6), far=(0.4, 0.3, 0.3), lower=0.8),
         stache=dict(pts=[(65.6, 72.6), (57.8, 73.6), (49.6, 78.6)], w=(2.2, 3.7, 0.4), mat='hair', light=(0.45, 0.2, 1.0), far=(0.35, 0.2, 0.5)),
         flush=[(46, 65), (52, 64.4), (57, 67), (55, 72), (47, 71.6)],
         marks=[([(55, 38.6), (64, 37.6)], (2,), None), ([(48, 55), (46.6, 54)], (1,), None), ([(48, 59), (46.6, 60.4)], (1,), None), ([(57.6, 72), (54.8, 75.4)], (1,), None), ([(51, 63), (54.6, 64.4), (58, 63.4)], (2,), None)],
         mouths0='side', mouths='beard8', build=0.96, torso=TORSO, neck=[(64, 80), (56.4, 80), (55.6, 95), (59, 102), (64, 104)],
         arms=[[([(24.6, 115), (17.4, 130), (12, 146), (11.6, 159)], (11, 11.2, 10.8, 10.4)), ([(11.6, 159), (19, 166.6), (30, 169), (41, 167.6)], (10.4, 10.2, 9, 7.6))],
               [([(103.4, 115), (109.8, 130), (114, 146), (114, 160)], (10.8, 11, 10.8, 10.4)), ([(114, 160), (108, 156), (100, 147), (92.6, 137)], (10.4, 10.4, 9, 7.4))]],
         hands=[[(41, 160), (52, 157), (62, 161), (62, 174), (52, 179), (41, 171)], [(92, 137), (88, 122), (76, 112), (68, 118), (76, 134), (86, 142)]])


T.mouths(G, 'beard8', 'bearded', 'beard')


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
    if not mourn:                                            # the pocket the watch comes out of
        f.form('pock', tube([(69.6, 163), (79, 162.4)], (1.6, 1.6), cap=False), 'vest', k=0.6, lower=0.3, clip='vest', cast=((0, 1, 1.2),), cast_on='vest')
    f.creases('vest', [([(48, 150), (54, 155), (62, 155)], (1.9, 1.4, 0), 1.0), ([(80, 172), (74, 176), (68, 175)], (1.8, 1.3, 0), 0.9)])
    for n, q, low, s in (('N', lambda p: p, 0, 1), ('F', mir, 0.8, -1)):
        f.form('ct' + n, spline(q([(47, 93), (47, 93), (38, 97), (30, 102), (23, 113), (24, 140), (24, 208), (24, 208), (49.6, 208), (49.6, 208), (51.6, 176), (52.6, 146), (52.6, 146), (47.6, 124)])), 'coat', k=0.5, lower=low, body=[spline(TORSO)], clip=['torso', 'vest', 'front', 'neck', 'trs'], group='torso', cast=((1, 1, 1.4), (1, 2, 0.9)), cast_on=['vest', 'front', 'trs', 'pock'])
        f.ink(q([(52.6, 147), (51.6, 176), (49.6, 199)]), c[0], on='ct' + n)
        f.creases('ct' + n, [(q([(24, 126), (32, 134), (43, 136)]), (2.6, 1.8, 0), 1.2), (q([(26, 192), (36, 182), (47, 180)]), (2.4, 1.6, 0), 1.0), (q([(52, 154), (44, 160), (34, 160)]), (1.8, 1.4, 0), 0.9)])
        f.form('lap' + n, spline(q([(49.6, 89), (49.6, 89), (42, 93.6), (37.6, 101), (39.6, 110), (39.6, 110), (43.6, 110.6), (43.6, 110.6), (40.6, 117), (46, 131), (53, 147), (53, 147), (54, 128), (51, 110), (47.4, 100)])), 'coat', k=0.04, lower=low * 0.8 - 0.3, cast=((1, 1, 1.5),), cast_on=['torso', 'vest', 'front', 'neck', 'ctN', 'ctF'])
        f.ink(q([(43.6, 110.8), (48, 108)]), c[1], on='lap' + n)
        f.form('sc' + n, spline(q([(52, 88), (52, 88), (49.6, 93.6), (54.6, 103.4), (54.6, 103.4), (63.6, 100.4), (63.6, 100.4)])), 'linen', k=0.5, lower=low * 0.5, cast=((0, 1, 1.4), (0, 2, 0.6)), cast_on=['front', 'neck', 'lapN', 'lapF', 'vest'])
        f.form('bow' + n, spline(q([(63, 102.6), (56, 98.4), (52.4, 99.4), (52, 104.6), (53, 109), (56.4, 109.6), (63, 105.8)])), 'wine', k=0.8, lower=low * 0.4, group='bow', cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['front', 'vest', 'scN', 'scF', 'lapN', 'lapF'])
        f.fold('bow' + n, q([(62.4, 104.2), (58, 103.4), (54, 104)]), w=2.6, d=1.2, lip=0.7, side=s, ends=(0.05, 0.4))
    f.form('knot', oval((64, 104.4), 2.8, 3), 'wine', k=1.0, group='kn', cast=((1, 1, 1.0),), cast_on=['bowN', 'bowF'])


SN, SF = (24.6, 115), (103.4, 115)
BAG = (3, 2)                                                 # where bag and hand hang
ON = ['torso', 'ctN', 'ctF', 'vest', 'lapN', 'lapF', 'vb140', 'vb153', 'vb166', 'pock']


def arms(f, mourn, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    if mourn:                                                # a white handkerchief in his breast pocket is all that is not black
        G.sleeve(f, 'armF', SF_, (112, 156), (96, 181), 1, 'coat', (11.8, 11, 10.2, 9.2, 7.6), on=ON, lower=0.45, k=0.6)
        G.pocket(f, 'armF', [(80, 169.6), (90, 175), (102, 177.6)], 'coat', ['ctF', 'torso'], TORSO)
        f.build = turn
        f.form('hank', spline([(84, 130.6), (84, 130.6), (95, 127.4), (95, 127.4), (95.6, 130.8), (95.6, 130.8), (84.2, 133), (84.2, 133)]), 'linen', k=0.1, lower=0.9, cast=((0, 1, 1.0),), cast_on='ctF')
        f.ink([(83, 132.4), (89.6, 132.8), (96, 131.4)], f.ramps['coat'][0], on='ctF')
        f.build = None
    else:
        G.sleeve(f, 'armF', SF_, (110.6, 155), (92, 142), 1, 'coat', (12, 11.2, 10.6, 9.6, 7.7), on=ON, lower=0.6, cuff=(6, 'coat'), folds=0.75)
        f.form('armF.g', spline([(92, 128), (102, 126), (110, 136), (108, 150), (100, 146), (94, 138)]), 'coat', k=0.4, lower=0.9, group='armF', clip=['ctF', 'torso', 'lapF'])
        f.creases(['armF', 'armF.g'], [([(95, 136), (102, 142), (109, 149)], (2.0, 1.5, 0), 1.4)])
    f.melt([(12, 96), (47, 96), (40, 110), (30, 116), (12, 116)])
    f.melt([(81, 96), (116, 96), (116, 114), (98, 116), (88, 110)])


def bag(f, turn):
    """the Company's bag, held by its handle at his near side"""
    on = ['torso', 'ctN', 'vest', 'trs', 'armN', 'lapN']
    b, r = f.ramps['bag'], RAMPS['brass']
    f.form('hdl', tube([(21, 184), (22, 175), (28, 170.6), (42, 170), (58, 170.6), (64, 175), (64.6, 184)], (2.4,) * 7), 'bag', k=1.0, lower=0.4, cast=((1, 2, 1.2),), cast_on=on)
    f.form('bag', spline([(18, 184), (24, 180.6), (40, 179.4), (57, 180.6), (63, 184), (68, 196), (69, 212), (69, 212), (11, 212), (11, 212), (12, 196)]), 'bag', k=0.6, cast=((2, 1, 1.4), (3, 3, 0.8)), cast_on=on)
    f.form('jaw', spline([(17.4, 183), (24, 179.6), (40, 178.4), (57, 179.6), (63.6, 183), (62, 187), (40, 188), (19, 187)]), 'bag', k=0.7, lower=-0.6, cast=((0, 1, 1.6), (0, 2, 0.8)), cast_on='bag')
    f.fold('bag', [(26, 189), (22, 199), (22, 210)], w=6, d=1.3, lip=0.8, side=-1, ends=(0.1, 0.1))
    f.fold('bag', [(55, 189), (59, 199), (59, 210)], w=6, d=1.3, lip=0.8, side=1, ends=(0.1, 0.1))
    f.form('lock', spline([(35.6, 184), (35.6, 184), (44.6, 184), (44.6, 184), (44, 191.6), (40, 193.4), (36.2, 191.6)]), 'brass', k=0.5, cast=((1, 1, 1.4),), cast_on=['bag', 'jaw'])
    f.px('187 39 kk\n188 39 kk\n189 39 kk', {'k': r[0]}, on='lock')
    f.at = (0, 0)
    G.sleeve(f, 'armN', turn(*SN, 0), (15.6, 151.4), (34 + BAG[0], 169.4 + BAG[1]), -1, 'coat', (10, 9.4, 9, 8.2, 6.9), on=ON + ['hdl', 'jaw'], cuff=(6, 'coat'))
    f.melt([(12, 96), (47, 96), (40, 110), (30, 116), (12, 116)])
    on = ON + ['hdl', 'jaw', 'bag']
    K.slab(f, 'handN', [(41.6, 164), (46, 160.6), (54, 159.8), (60.6, 161.6), (63.4, 166), (63, 170), (54, 171.6), (45, 172.6), (39, 176), (34, 175)], on=on, cut=SK0)
    K.fingers(f, 'handN', [[(45.6, 167), (45.4, 174), (46.2, 177)], [(50.6, 165.8), (50.6, 175), (51.4, 178.4)], [(55.6, 165.4), (55.8, 175), (56.4, 178.4)], [(60.4, 166.4), (61, 174), (61.2, 177.2)]], (2.4, 2.6, 2.4), on=on, cut=SK0)
    G.recuff(f, 'armN')


def watch(f):
    """he looks at his watch before he looks at you: it lies open in his far hand, its chain goes to a button"""
    b, w = RAMPS['brass'], RAMPS['linen']
    r = f.ramps['skin']
    x, y = 64.6, 136.4                                         # the middle of the watch
    # pinched: the forefinger lies behind the case, its tip comes round under the rim; three fingers curl into the palm; the thumb is on the rim in front
    K.slab(f, 'handF', [(97, 137), (91, 134.6), (85, 133), (80, 135), (78, 140), (78.4, 147), (81.6, 152), (87, 152.4), (92, 150), (97, 149)], on=ON, cut=SK0)
    K.fingers(f, 'handF', [[(84, 149.6), (77, 150.4), (74.6, 151.8)], [(84, 145.4), (74.4, 146.4), (71.4, 148)], [(84, 140.8), (73.6, 143), (66, 145.4)]], (2.6, 2.7, 2.4), (0, 0), on=ON, cut=SK0)
    f.form('case', oval((x, y), 8, 8), 'brass', k=0.5, cast=((1, 1, 1.3), (1, 2, 0.7)), cast_on=ON + ['handF'])
    f.form('stem', tube([(x - 5.4, y + 5.4), (x - 7, y + 7)], (1.7, 1.7)), 'brass', k=0.9)
    f.form('dial', oval((x, y), 5.7, 5.7), 'linen', k=0.12, inner=b[1])
    for a, c in ((0, -4.7), (4.7, 0), (0, 4.7), (-4.7, 0)):    # four hours, and the two hands
        f.ink([(x + a, y + c), (x + a * 0.96, y + c * 0.96)], '#8a7f7c', on='dial', straight=True)
    f.ink([(x, y - 3.2), (x, y)], '#2c1a18', on='dial', straight=True)
    f.ink([(x, y), (x + 2.6, y + 1.4)], '#2c1a18', on='dial', straight=True)
    K.fin(f, 'handF.t', [(88, 137.6), (82, 131.2), (75.4, 129.8), (71.6, 130.8)], (3.4, 3.2, 2.8, 2.3), (0, 0), on=ON + ['case', 'dial', 'handF'], cut=SK0, root=4.6)      # the thumb on the rim, nothing of it on the dial
    # the chain: from the crown down to the button it is hooked to
    P = [(x - 6.4, y + 6.4), (x - 8, y + 13), (x - 5, y + 19.6), (x + 1, y + 23.6), (x + 6.6, y + 25.4)]      # one curve, into his pocket
    f.ink([(a + 0.8, c + 1) for a, c in P], f.ramps['vest'][0], on=['vest', 'front'])
    f.ink(P, [b[3], b[3], b[1]] * 14, on=ON + ['front', 'scN', 'bowN'])
    G.recuff(f, 'armF', 0.5)


# grey hair brushed back off a high forehead from a parting on his right: two masses, two wedges in each, no comb lines
# turned to the left: the near mass goes back from the temple over and behind his ear, the far one is a strip behind the cheek
HFAR = [(47.6, 44), (45.6, 37), (47.6, 29), (54, 22.6), (65, 19), (77, 20), (87, 26.6), (92.4, 37), (93, 48), (91, 57), (87.4, 61.6), (87.4, 61.6), (85, 58), (83.4, 53), (81.4, 50), (81.4, 50), (80.4, 42), (76.6, 42.4), (76.6, 42.4), (75, 35.4), (69.6, 37), (69.6, 37),
        (67, 31.6), (60.6, 34.4), (60.6, 34.4), (56, 32), (51, 36)]
HNEAR = [(54, 26), (46.4, 28), (41.4, 35), (39.6, 44), (40.4, 54), (44, 62), (44, 62), (48, 54), (52, 42), (55, 34)]


def glasses(f):
    """gold spectacles, wider than high; the light runs along the top of the rim"""
    rows = ((-4, '.HIIIIIIIIIH.'), (-3, 'H...........H'), (-2, 'I...........H'), (-1, 'I...........H'), (0, 'H...........G'), (1, 'H...........G'), (2, 'H...........G'), (3, 'G...........G'), (4, '.GG.......GG.'), (5, '...GGGGGGG...'))
    G.specs(f, H, rows, PAL, ['face', 'nose', 'earF', 'earO', 'mF', 'mN'], 'HI', 'HHHGG')


def head(f, face, mourn):
    f.head(-17, R=22.0)
    f.mass('hNear', HNEAR, lower=0.3, on=['neck'])
    G.bare(f, H, face, skull=True, cast_on=['neck', 'scN', 'scF', 'bowN', 'bowF', 'knot', 'front', 'hNear'])
    G.features(f, H, face, PAL, RAMPS['skin'])
    G.under(f, H, face, PAL)
    G.stache(f, H, face)
    G.nose(f, H, RAMPS['skin'], ['mN', 'mF'])
    G.brows(f, H, face)
    f.at = (0, 0)
    on = ['face', 'skull', 'earN', 'earF']
    f.mass('hFar', HFAR, lower=0.3, on=on)
    f.creases('hFar', [([(76.4, 40), (76.8, 31), (70, 23.4)], (1.5, 1.6, 0), 1.2), ([(69.4, 35), (68.6, 28.6), (62, 23)], (1.4, 1.4, 0), 1.1), ([(60.6, 32.4), (59.6, 28), (56, 25)], (1.0, 1.0, 0), 0.9), ([(88, 60), (89, 49), (84.6, 34), (76, 25)], (1.6, 1.7, 1.2, 0), 1.3), ([(91, 44), (87, 32), (79, 24)], (0, 1.6, 0), -0.9), ([(83, 50), (84, 38), (79.6, 28)], (1.4, 1.6, 0), 1.1), ([(86.6, 36), (89.6, 46), (89, 57)], (0, 1.6, 0), -0.8),
                       ([(73, 34), (72, 28), (66, 23)], (0, 1.7, 0), -1.0), ([(80.6, 39), (81, 32), (76, 25.6)], (0, 1.7, 0), -0.9)])
    G.ear(f, H, 'earO')
    glasses(f)


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    if mourn:
        f.night()
    f.cloth = 'pull'
    f.crisp, f.rough = ('coat', 'vest'), 1.0
    f.matt = dict(MATT, **({'coat': (0.5, 0.2)} if mourn else {}))
    f.slope, f.sway = STANCE['slope'], STANCE['sway']
    turn = f.chest(TORSO, -22)
    body(f, mourn)
    f.build = None
    arms(f, mourn, turn)
    if not mourn:
        pass
    f.at = BAG                                               # the bag goes with him to the funeral too
    bag(f, turn)
    if not mourn:
        watch(f)
    f.at = (0, 0)
    f.slope, f.lean = 0.0, STANCE['lean']
    head(f, face, mourn)
    T.jaw(f, ('neck',))
    f.lean = 0.0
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
