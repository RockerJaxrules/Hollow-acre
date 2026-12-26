#!/usr/bin/env python3
"""bust_pip.py: Everett's talk-box bust (sprite id pip). A boy of twelve who writes everything into a notebook.

Measured from his own walking figure (spr/v3/people/pip.png), never from the men's columns: his head is as wide as a grown
man's, his shoulders are not (22 px of figure against 26 to 36), and he stands lower in the frame. Tousled brown hair with
a cowlick, round glasses, a green jumper, an amber scarf, the strap of his satchel, and the red notebook held to his
chest with both hands; the pencil is behind his ear. At the funeral: a black jumper, a white collar, no book.

  python3 bust_pip.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import Fig, tube, spline  # noqa: E402

PID, NAME = 'pip', 'Everett'
SAYS = '\u201cThe shelf\u2019s got nine marks on it. From the turnips.\u201d'
RAMPS = {
    'skin': ['#7a4334', '#b06a50', '#d9977a', '#f0bb98', '#fbd6b3', '#fff0d4'],
    'flush': ['#7a3a32', '#b45f4c', '#dd8a72', '#f2ab8e', '#fac6a4', '#ffe2c4'],
    'hair': ['#38200f', '#56341d', '#754926', '#966535', '#bd8c4c', '#e3bb78'],
    'wool': ['#14302a', '#1d4938', '#2a6a4c', '#3c8c64', '#62b083', '#98d3a8'],
    'scarf': ['#5a3510', '#8a581a', '#b57e27', '#dba93c', '#f2cb68', '#ffe7a6'],
    'strap': ['#341c12', '#5a3620', '#84552f', '#a9774a', '#cb9c68'],
    'book': ['#45141b', '#6e2328', '#943430', '#b7493e', '#d5745a', '#efa384'],
    'paper': ['#8a7a5e', '#bdac88', '#e2d5b2', '#f7eed2', '#fffbea'],
    'pencil': ['#6b4412', '#a9751f', '#e0ac3a', '#f7d572', '#fff0b4'],
    'linen': ['#6d6a76', '#9c99a4', '#c6c3c8', '#ebe6df', '#fffaf1'],
}
MID = {'skin': 3.7, 'flush': 3.7, 'hair': 2.8, 'wool': 2.8, 'scarf': 2.9, 'strap': 2.3, 'book': 2.7, 'paper': 2.8, 'pencil': 2.4, 'linen': 3.0}
GAIN = {'skin': 2.8, 'flush': 2.8, 'hair': 4.0, 'wool': 4.2, 'scarf': 4.6, 'strap': 3.4, 'book': 3.6, 'paper': 3.0, 'pencil': 3.6, 'linen': 3.4}
DITH = {'wool': 0.3, 'scarf': 0.3}
INNER = {'skin': '#6b382c'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'wool': _B, 'scarf': _B, 'strap': _B[:5]}
SK0 = '#8a4e3c'
PAL = {'b': '#4a2a1a', 'k': '#1d120c', 'i': '#3f2717', 'j': '#7d5431', 'J': '#b98550', 'w': '#e9ece6', 'W': '#ffffff', 'q': '#bcc0c2',
       '0': '#7a4334', '1': '#b06a50', '2': '#d9977a', '3': '#f0bb98', '4': '#fbd6b3', '5': '#fff0d4', 'm': '#7a2f2a', 'l': '#c47a68', 'L': '#e09a86',
       't': '#fbf6ea', 'u': '#5a2020', 'g': '#c4635a', 'G': '#2c2b3b', 'H': '#4a4a66', 'I': '#7f86a6'}

TORSO = both([(64, 111), (55, 112.6), (46, 116.6), (38, 121.4), (33.6, 128), (34, 139), (37.4, 151), (38.4, 168), (37.4, 186), (36, 208), (36, 208)])
H = dict(face=[(64, 59), (53, 60), (47, 65.4), (46.2, 76), (46.6, 86), (49.6, 95), (55.6, 102), (61, 105.2), (64, 105.6)],
         skull=[(64, 47.6), (55.6, 48.6), (48.6, 52.6), (44.4, 60), (43.4, 70), (45, 79), (51, 86), (64, 88)],
         ear=[(47, 77), (43.6, 75.4), (40.6, 77.4), (40, 81.6), (41.4, 86.6), (44, 89.6), (47, 88.6)],
         ey=80, ex=48, chin=105, lid='child', gain=2.3, my=97, mw=5.4, smile=0.5, play=0.7,
         nose=dict(top=80, base=91, bridge=1.4, wing=3.6, ball=3.2, tip=0.4),
         brow=dict(pts=[(59.6, 71), (54, 69.4), (47.6, 71.6)], w=(1.1, 1.4, 0.3), mat='hair', light=None, lower=0.6),
         flush=[(47, 87.4), (52, 86.6), (57, 89), (56, 94), (49, 94.4)],
         torso=TORSO, neck=[(64, 98), (57, 98), (56.4, 110), (59, 116), (64, 118)],
         arms=[[([(41, 127.6), (36, 140), (32.4, 153), (32.4, 164)], (7.8, 7.8, 7.4, 7.4)), ([(32.4, 164), (40, 166), (49, 161.6), (56, 156.6)], (7.4, 7.2, 6.2, 5.2))],
               [([(87, 127.6), (92, 140), (95.8, 153), (96, 164)], (7.6, 7.6, 7.2, 7.2)), ([(96, 164.4), (91, 169), (84, 169.6), (78, 167)], (7.2, 7, 6, 5.2))]],
         hands=[[(55, 151), (62, 148), (70, 149), (72, 154), (66, 159), (57, 160)], [(80, 161), (74, 160), (69, 164), (71, 170), (79, 172)]])
GLASS = ('-6 ....GGGGG....', '-5 ..GG.....GG..', '-4 .G.........H.', '-3 .G.........H.', '-2 G...........H', '-1 G...........H', '0 G...........H', '1 G...........H', '2 G...........H',
         '3 .G.........H.', '4 .G.........H.', '5 ..GH.....HH..', '6 ....HHHHH....')


def body(f, mourn):
    w = f.ramps['wool']
    f.form('torso', spline(TORSO), 'wool', k=0.6)
    f.plane('torso', [(84, 122), (96, 124), (94, 208), (78, 208), (84, 170)], -0.7, 2.4)
    f.fold('torso', [(38, 137), (44, 142), (52, 143)], w=5, d=1.4, lip=0.7, ends=(0.05, 0.7))
    f.fold('torso', [(90, 137), (84, 142), (77, 143)], w=5, d=1.4, lip=0.6, side=-1, ends=(0.05, 0.7))
    f.fold('torso', [(38, 186), (48, 181), (60, 183)], w=5, d=1.3, lip=0.7, ends=(0.05, 0.6))
    f.fold('torso', [(90, 184), (82, 179), (72, 181)], w=5, d=1.2, lip=0.6, side=-1, ends=(0.05, 0.6))
    f.form('neck', spline(both(H['neck'])), 'skin', k=0.5, lower=0.9)
    if mourn:                                                # a white collar over the black jumper
        for n, q, low in (('cN', [(56, 107), (56, 107), (52, 111), (53, 117), (59, 122), (59, 122), (64, 116), (64, 116)], 0), ('cF', [(72, 107), (72, 107), (76, 111), (75, 117), (69, 122), (69, 122), (64, 116), (64, 116)], 0.5)):
            f.form(n, spline(q), 'linen', k=0.5, lower=low, cast=((0, 1, 1.4), (1, 2, 0.7)), cast_on=['torso', 'neck'])


def arms(f, mourn):
    up = [H['arms'][0], H['arms'][1]]
    if mourn:                                                # both arms hang; the frame cuts them below the elbow
        up = [[([(41, 127.6), (36.6, 141), (34, 156), (33.6, 172)], (7.8, 7.8, 7.4, 7.2)), ([(33.6, 168), (34, 186), (36, 210)], (7.2, 6.8, 6))],
              [([(87, 127.6), (91.4, 141), (94, 156), (94.4, 172)], (7.6, 7.6, 7.2, 7)), ([(94.4, 168), (94, 186), (92, 210)], (7, 6.6, 5.8))]]
    for n, a, low, s in (('armF', up[1], 0.5, 1), ('armN', up[0], 0, -1)):
        q = (lambda p: p) if s < 0 else mir
        f.form(n + '.up', tube(*a[0]), 'wool', group=n, lower=low, cast=((-s, 1, 1.0),), cast_on='torso')
        f.fold(n, q([(46, 133), (39, 138), (30, 140)]), w=5, d=1.3, lip=0.7, side=s, ends=(0.1, 0.7))
        if mourn:
            f.form(n + '.low', tube(*a[1]), 'wool', group=n, lower=low, cast=((-s, 1, 1.0),), cast_on='torso')
            f.fold(n, q([(41, 168), (35, 172), (27, 171)]), w=5, d=1.4, lip=0.8, side=s, ends=(0.05, 0.6))
    f.melt([(32, 114), (54, 114), (50, 131), (32, 131)])
    f.melt([(74, 114), (96, 114), (96, 131), (78, 131)])


def satchel(f):
    st = f.ramps['strap']
    f.form('strap', tube([(47, 113), (56, 131), (68, 153), (80, 178), (88, 196)], (2.3, 2.4, 2.4, 2.4, 2.4)), 'strap', k=0.5, clip=['torso', 'armN'], cast=((1, 1, 1.2), (1, 2, 0.6)), cast_on='torso')
    f.form('bag', spline([(76, 184), (76, 184), (88, 181.6), (101, 183), (101, 183), (102, 208), (102, 208), (76, 208), (76, 208)]), 'strap', k=0.5, cast=((-1, 1, 1.2),), cast_on='torso')
    f.form('flap', spline([(75, 183), (75, 183), (88, 180.4), (102.4, 182), (102.4, 182), (101.6, 191), (94, 197), (83, 197), (76, 191)]), 'strap', k=0.4, lower=-0.4, cast=((0, 1, 1.5), (0, 2, 0.7)), cast_on='bag')
    f.ink([(77.4, 189), (83.6, 194.4), (93.4, 194.4), (100, 189)], st[1], on='flap')


def scarf(f):
    on = ['torso', 'armN', 'armF', 'strap']
    f.form('sTail', spline([(70, 116), (69.4, 125), (71.4, 135), (71.4, 135), (81, 133.6), (81, 133.6), (80, 124), (78, 115)]), 'scarf', k=0.6, cast=((1, 1, 1.4), (1, 3, 0.8)), cast_on=on)
    f.fold('sTail', [(74.4, 117), (75, 125), (77, 134)], w=3.6, d=1.3, lip=0.8, side=-1, ends=(0.1, 0.05))
    for i, l in enumerate((3.4, 4.6, 3.8, 5)):
        x = 72.8 + i * 2.4
        f.form('fr%d' % i, tube([(x, 133), (x + 0.4, 134.6 + l)], (1.3, 1.0)), 'scarf', k=0.8, lower=0.3, group='fr%d' % (i % 2), cast=((1, 1, 1.0),), cast_on=on)
    f.form('sBack', spline(both([(64, 101), (54, 102), (48, 107), (50, 115), (64, 117)])), 'scarf', k=0.4, lower=1.6)
    f.form('sBand', spline([(48.4, 104.6), (54, 109.4), (63, 111.6), (73, 110), (79.6, 104.6), (83.6, 109), (81, 116), (73, 120.6), (63, 122), (53, 119.6), (46.6, 114.4), (45, 108.6)]), 'scarf', k=0.8, cast=((1, 1, 1.6), (1, 3, 1.0)), cast_on=on + ['sTail'])
    f.fold('sBand', [(46, 109), (54, 115), (64, 117)], w=3.8, d=1.4, lip=0.8, ends=(0.05, 0.3))
    f.fold('sBand', [(66, 120), (75, 115), (82, 108)], w=3.6, d=1.3, lip=0.7, ends=(0.4, 0.05))


def book(f):
    """the notebook held to his chest: one forearm and hand across it, the other hand under its corner"""
    on = ['torso', 'strap', 'armN', 'armF', 'sTail', 'bag', 'flap']
    bk = f.ramps['book']
    f.form('pages', spline([(56, 134), (56, 134), (79.4, 136.6), (79.4, 136.6), (76, 169), (76, 169), (52.6, 166.4), (52.6, 166.4)]), 'paper', k=0.2, cast=((1, 1, 1.4), (2, 3, 0.8)), cast_on=on + ['fr0', 'fr1', 'fr2', 'fr3'])
    f.form('book', spline([(54, 134.6), (54, 134.6), (77.6, 137), (77.6, 137), (74.4, 169), (74.4, 169), (50.6, 166.6), (50.6, 166.6)]), 'book', k=0.25, cast=((1, 0, 0.8),), cast_on='pages')
    f.plane('book', [(52, 134), (57, 134), (53.4, 168), (48, 168)], -1.0, 0.3)                       # its spine
    f.ink([(57.4, 135.6), (54.2, 166)], bk[1], on='book', straight=True)
    f.form('label', spline([(61.6, 139.6), (61.6, 139.6), (73.4, 140.8), (73.4, 140.8), (72.8, 146.8), (72.8, 146.8), (61, 145.6), (61, 145.6)]), 'paper', k=0.2, inner=bk[0])
    f.px('142 63 1111-111\n144 63 111-1', {'1': f.ramps['paper'][0]}, on='label')
    sk = dict(cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['book', 'pages', 'label'] + on)
    # the far hand comes under the corner: palm behind, the thumb on the cover
    (p, w) = H['arms'][1][1]
    f.form('armF.low', tube(p, w), 'wool', group='armF', lower=0.3, cast=((-1, 1, 1.3), (0, 3, 0.8)), cast_on=on)
    f.fold('armF', [(88, 158), (95, 161), (104, 158)], w=4.6, d=1.5, lip=0.8, ends=(0.05, 0.6))
    f.fold('armF', [(88, 160), (92, 167), (99, 170)], w=4.6, d=1.4, lip=0.7, ends=(0.05, 0.6))
    f.form('cuffF', tube([(83, 169.4), (77.4, 167)], (5.8, 5.4), cap=False), 'wool', lower=0.2, cast=((-1, 1, 1.0),), cast_on=on + ['book', 'pages'])
    f.form('fhand', spline([(79, 161.6), (74, 160.4), (69.6, 163), (68, 167), (70.6, 171), (77, 172.4)]), 'skin', k=0.7, group='fhand', **sk)
    f.form('fhand.th', tube([(76.4, 163), (72.4, 159.4), (68.6, 157.4)], (2.3, 2.2, 1.7)), 'skin', k=0.9, group='fth', inner=SK0, **sk)
    f.ink([(69.6, 166.4), (74, 167)], RAMPS['skin'][1], on='fhand')
    f.ink([(70.6, 169), (74.6, 169.4)], RAMPS['skin'][1], on='fhand')
    # the near forearm lies across, the hand flat on the cover
    (p, w) = H['arms'][0][1]
    f.form('armN.low', tube(p, w), 'wool', group='armN', cast=((1, 1, 1.4), (1, 4, 0.8)), cast_on=on + ['book', 'pages'])
    f.fold('armN', [(41, 156), (34, 159), (25, 157)], w=4.6, d=1.6, lip=0.8, side=-1, ends=(0.05, 0.6))
    f.fold('armN', [(41, 158), (35, 164), (27, 167)], w=4.6, d=1.4, lip=0.8, side=-1, ends=(0.05, 0.6))
    f.form('cuffN', tube([(51.4, 160.4), (56.6, 156.4)], (6, 5.4), cap=False), 'wool', cast=((1, 1, 1.2),), cast_on=['book', 'pages', 'torso'])
    f.form('hand', spline([(55, 151.4), (59.6, 148.4), (65, 148), (68, 151), (67, 155.6), (62.6, 159), (58.6, 160)]), 'skin', k=0.7, group='hand', **sk)
    for i, (p, w) in enumerate((([(62.6, 157.4), (67, 157.8), (70.4, 159.6)], (1.9, 1.9, 1.4)), ([(64, 154.8), (69.4, 154.6), (73.4, 156)], (2.1, 2.1, 1.6)),
                                ([(64, 151.8), (70, 151), (74.6, 152)], (2.1, 2.2, 1.6)), ([(63, 149.2), (68.6, 147.8), (72.8, 148.2)], (2.0, 2.0, 1.5)))):
        f.form('hand.f%d' % i, tube(p, w), 'skin', k=0.9, group='hf%d' % i, inner=SK0, **sk)
    f.form('hand.th', tube([(57.4, 150.6), (60, 146.4), (62.6, 143.8)], (2.2, 2.1, 1.6)), 'skin', k=0.9, group='hth', inner=SK0, **sk)
    f.melt([(55, 146), (65, 146), (65, 160), (55, 160)])


# his hair: the mass, then locks that fan from the whorl; the fringe falls in points of its own lengths; two tufts stand up
BACK = [('kF', [(82, 62), (86.6, 69), (86.4, 77)], (3.2, 4, 0), (0.35, 0.16, 0.4)), ('kN', [(46, 62), (41.4, 69), (41.4, 77.6)], (3.2, 4, 0), (0.4, 0.2, 0.9))]
LOCKS = [('c1', [(58, 48.6), (57.6, 43.4), (61.4, 39.4)], (3, 2.8, 0), (0.45, 0.24, 0.9)), ('c2', [(61, 48), (63.6, 41.8), (71, 38.6)], (3.8, 3.6, 0), (0.4, 0.2, 1.0)),
         ('l6', [(64, 47), (77, 49.4), (86, 58), (88, 69)], (4, 5.6, 4.6, 0), (0.35, 0.12, 0.7)), ('l1', [(58, 47), (48.6, 50), (41.4, 58), (40.4, 68)], (4, 5.8, 4.8, 0), (0.42, 0.15, 1.2)),
         ('l5', [(63, 48), (74.6, 52), (80.4, 60), (79.4, 72)], (4, 5.4, 4.2, 0), (0.45, 0.12, 0.8)), ('l2', [(58, 48), (50.6, 53), (47, 61), (49.4, 71.6)], (4, 5.6, 4.6, 0), (0.45, 0.14, 1.2)),
         ('l4', [(62, 48), (69.4, 53.6), (73.4, 61), (71, 69.6)], (3.8, 5, 4, 0), (0.5, 0.12, 0.9)), ('l3', [(59, 48), (56, 55), (55, 63), (59.6, 73)], (4, 5.2, 4.2, 0), (0.5, 0.13, 1.2)),
         ('l7', [(60.6, 48.6), (63.6, 55), (64.6, 61), (67.4, 67.4)], (3.4, 4, 3, 0), (0.5, 0.14, 1.0))]


def head(f, face, mourn):
    f.form('mass', spline(both([(64, 45), (54.6, 46), (46.6, 50.6), (42, 59), (41, 69), (43.6, 78), (52, 80), (64, 80)])), 'hair', k=0.6, lower=0.8, group='mass')
    for n, p, w, li in BACK:
        f.lock(n, p, w, 'hair', light=li, lower=0.5, cast=((1, 1, 1.0),), cast_on=['mass'])
    F.bare(f, H, face, skull=False, cast_on=['neck', 'sBack', 'sBand', 'cN', 'cF', 'mass'])
    F.features(f, H, face, PAL, RAMPS['skin'])
    F.nose(f, H, [RAMPS['skin'][1], RAMPS['skin'][2], RAMPS['skin'][3]])
    F.brows(f, H, face)
    f.form('fshade', spline(both([(64, 60), (50, 61), (47, 68), (64, 66)])), 'skin', k=0.1, lower=0.9, group='face', clip='face')
    glasses(f)
    if not mourn:                                            # the pencil behind his ear
        f.form('pencil', tube([(80, 77.6), (91.6, 69.6)], (1.5, 1.5), cap=False), 'pencil', k=0.9, cast=((0, 1, 1.0),), cast_on=['earF', 'face', 'mass', 'kF'])
        f.px('69 91 rr\n70 90 rr', {'r': '#c25947'}, on='pencil')
    on = ['face', 'mass', 'earN', 'earF', 'kN', 'kF', 'pencil', 'fshade', 'browN', 'browF'] + [q[0] for q in LOCKS]
    for n, p, w, li in LOCKS:
        f.lock(n, p, w, 'hair', light=li, root=0.8, tip=0.3, lower=0.3 if n in ('l6', 'l5', 'c2') else 0, cast=((0, 1, 1.0), (1, 2, 0.5)), cast_on=on)


def glasses(f):
    ex, ey = 47, H['ey']
    rows = []
    for ln in GLASS:
        y, r = ln.split()
        rows += ['%d %d %s' % (ey + int(y), ex, r.replace('.', '-')), '%d %d %s' % (ey + int(y), 127 - ex - 12, r[::-1].replace('.', '-').replace('G', 'h').replace('H', 'G').replace('h', 'H'))]
    rows += ['%d 60 -GGGGGG-' % (ey - 2), '%d 60 G------G' % (ey - 1), '%d 45 GG' % (ey - 2), '%d 81 GG' % (ey - 2)]
    f.px('\n'.join(rows), PAL, on=['face', 'nose', 'earN', 'earF'])
    f.px('%d 49 IW\n%d 49 I\n%d 70 I' % (ey - 4, ey - 3, ey - 4), dict(PAL, W='#dfe6ee', I='#c3cddb'), on='face')


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return F.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face)
    mourn = wear == 'mourning'
    f = Fig(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN, {} if mourn else DITH)
    body(f, mourn)
    arms(f, mourn)
    if not mourn:
        satchel(f)
        scarf(f)
        book(f)
    head(f, face, mourn)
    return f


MEASURES = """measure                              his     from his walking figure
head with hair, width                48      as wide as a grown man's (22 px of 22 to 24)
shoulders with sleeves               79      0.62 of Hollis's (120), 0.85 of Silas's (110)
chin to the top of his hair          68      his eyes lie below the middle of his skull
eyes, both alike, width x height     11 x 8  larger than a man's, set lower
top of the head in the frame         y 38    a grown man's: y 9 to 20
fully covered: jumper, scarf, long sleeves"""
WHO = 'A boy of twelve. He works the till at the shop with his cousin and writes down what he notices in a notebook. Careful, dry, kind.'
HEADBOX = (34, 34, 94, 126)

if __name__ == '__main__':
    M.cli(globals())
