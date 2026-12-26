#!/usr/bin/env python3
"""bust_pip.py: Everett's talk-box bust (sprite id pip). A boy of twelve who writes everything into a notebook.

Measured from his own walking figure (spr/v3/people/pip.png), never from the men's columns: his head is as wide as a grown
man's, his shoulders are not (22 px of figure against 26 to 36), and he stands lower in the frame. Tousled brown hair with
a cowlick, round glasses, a green jumper, an amber scarf, the strap of his satchel, and the red notebook held to his
chest with both hands; the pencil is behind his ear. At the funeral: a black jumper buttoned
up to a white collar, his hand on the strap of the satchel, no book.

  python3 bust_pip.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import tube, spline  # noqa: E402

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
INNER = {'skin': '#6b382c'}
_B = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
BLACK = {'wool': _B, 'scarf': _B, 'strap': _B[:5]}
SK0 = '#8a4e3c'
PAL = {'b': '#4a2a1a', 'k': '#1d120c', 'i': '#3f2717', 'j': '#7d5431', 'J': '#b98550', 'w': '#e9ece6', 'W': '#ffffff', 'q': '#bcc0c2',
       '0': '#7a4334', '1': '#b06a50', '2': '#d9977a', '3': '#f0bb98', '4': '#fbd6b3', '5': '#fff0d4', 'm': '#7a2f2a', 'l': '#c47a68', 'L': '#e09a86',
       't': '#fbf6ea', 'u': '#5a2020', 'g': '#c4635a', 'G': '#2c2b3b', 'H': '#4a4a66', 'I': '#7f86a6'}

TORSO = both([(64, 111), (55, 112.6), (46, 116.6), (38, 121.4), (33.6, 128), (34, 139), (37.4, 151), (38.4, 168), (37.4, 186), (36, 208), (36, 208)])
STANCE = dict(lean=3.6, slope=1.2, sway=0.6, turn=1.0)
H = dict(face=[(64, 60), (53, 60.8), (46, 66), (44.4, 76), (44.4, 87), (47, 95.4), (53, 101.6), (60, 104.6), (64, 105)],
         skull=[(64, 46), (54.6, 47), (47, 51.4), (42.6, 59.4), (41.6, 70), (43.4, 79.4), (50.6, 86), (64, 88)],
         ear=[(46, 77), (42.6, 75.4), (39.6, 77.4), (39, 81.6), (40.4, 86.6), (43, 89.6), (46, 88.6)],
         ey=80, ex=48, chin=105, lid='child', gain=2.3, my=97, mw=5.4, smile=0.5, play=0.7,
         nose=dict(top=82, base=89.6, bridge=1.2, wing=3.2, ball=2.8, tip=0.2),
         brow=dict(pts=[(59.6, 71), (54, 69.4), (47.6, 71.6)], w=(1.1, 1.4, 0.3), mat='hair', light=None, lower=0.6),
         flush=[(47, 87.4), (52, 86.6), (57, 89), (56, 94), (49, 94.4)],
         mouths='child', build=0.74, torso=TORSO, neck=[(64, 98), (57, 98), (56.4, 110), (59, 116), (64, 118)],
         arms=[[([(41, 127.6), (36, 140), (32.4, 153), (32.4, 164)], (7.8, 7.8, 7.4, 7.4)), ([(32.4, 164), (40, 166), (49, 161.6), (56, 156.6)], (7.4, 7.2, 6.2, 5.2))],
               [([(87, 127.6), (92, 140), (95.8, 153), (96, 164)], (7.6, 7.6, 7.2, 7.2)), ([(96, 164.4), (91, 169), (84, 169.6), (78, 167)], (7.2, 7, 6, 5.2))]],
         hands=[[(55, 151), (62, 148), (70, 149), (72, 154), (66, 159), (57, 160)], [(80, 161), (74, 160), (69, 164), (71, 170), (79, 172)]])
GLASS = ('-6 ....GGGGG....', '-5 ..GG.....GG..', '-4 .G.........H.', '-3 .G.........H.', '-2 G...........H', '-1 G...........H', '0 G...........H', '1 G...........H', '2 G...........H',
         '3 .G.........H.', '4 .G.........H.', '5 ..GH.....HH..', '6 ....HHHHH....')


def body(f, mourn):
    w = f.ramps['wool']
    f.form('torso', spline(TORSO), 'wool', k=0.6)
    f.plane('torso', [(84, 122), (96, 124), (94, 208), (78, 208), (84, 170)], -0.7, 2.4)
    f.creases('torso', [([(37, 136), (45, 143), (55, 144)], (2.2, 1.7, 0), 1.2), ([(91, 136), (84, 143), (76, 144)], (2.0, 1.5, 0), 1.0), ([(38, 187), (48, 181), (61, 183)], (1.9, 1.5, 0), 1.0), ([(90, 185), (82, 179), (71, 181)], (1.8, 1.3, 0), 0.9)])
    for x in range(41, 90, 4):                               # the ribbed hem
        f.ink([(x, 193), (x, 200)], w[1], on='torso', straight=True)
    f.form('neck', spline(both(H['neck'])), 'skin', k=0.5, lower=0.9)
    if mourn:                                                # a white collar over the black jumper
        f.at = (0, -3.6)
        for n, q, low in (('cN', [(56, 107), (56, 107), (52, 111), (53, 117), (59, 122), (59, 122), (64, 116), (64, 116)], 0), ('cF', [(72, 107), (72, 107), (76, 111), (75, 117), (69, 122), (69, 122), (64, 116), (64, 116)], 0.5)):
            f.form(n, spline(q), 'linen', k=0.5, lower=low, cast=((0, 1, 1.4), (1, 2, 0.7)), cast_on=['torso', 'neck'])
        f.at = (0, 0)


SN, SF = (41.6, 127.6), (86.6, 127.4)
R = (8.0, 7.6, 7.2, 6.4, 5.2)
ON = ['torso', 'strap', 'bag', 'flap', 'sTail', 'fr0', 'fr1', 'cN', 'cF']


def shoulders(f):
    f.melt([(32, 113), (54, 113), (50, 122), (42, 128), (30, 128)])
    f.melt([(74, 113), (96, 113), (98, 127), (87, 128), (79, 122)])


def arms(f, mourn):
    """his upper arms; in black his near hand is on the strap of his satchel, the other arm hangs"""
    if mourn:
        G.sleeve(f, 'armF', SF, (96, 164), (93, 208), 1, 'wool', R, on=ON, lower=0.45, k=0.6)
        G.sleeve(f, 'armN', SN, (30.6, 163), (50.4, 148.4), -1, 'wool', R, on=ON, k=0.6, cuff=(5, 'wool'))
        shoulders(f)
        G.hand(f, 'fist', -1, (51.4, 147.6), -18, 0.84, on=ON + ['armN', 'armN.cuff'], cut=SK0)
        G.recuff(f, 'armN', -0.1)
        return
    G.sleeve(f, 'armF', SF, (97, 163), (80, 169), 1, 'wool', R, on=ON, lower=0.45, k=0.6, cuff=(5, 'wool'))
    G.sleeve(f, 'armN', SN, (30.6, 162), (54, 157.6), -1, 'wool', R, on=ON, k=0.6, cuff=(5, 'wool'))
    shoulders(f)


def satchel(f):
    st = f.ramps['strap']
    f.form('strap', tube([(47, 113), (56, 131), (68, 153), (80, 178), (88, 196)], (2.3, 2.4, 2.4, 2.4, 2.4)), 'strap', k=0.5, clip='torso', cast=((1, 1, 1.2), (1, 2, 0.6)), cast_on='torso')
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
    # the arms come forward over it: one hand under its corner, the other laid across the cover
    ov = ON + ['book', 'pages', 'label']
    arms(f, False)
    G.hand(f, 'curl', 1, (79.4, 168.6), 4, 0.84, name='fhand', on=ov, cut=SK0, lower=0.1)
    G.recuff(f, 'armF', 0.35)
    G.hand(f, 'hug', -1, (55, 157), -12, 0.86, name='hand', on=ov + ['fhand'], cut=SK0)
    G.recuff(f, 'armN')


# his hair: one tousled mass, five points of their own lengths over the brow, a short tuft on the crown
MASS = [(43.4, 77), (39.8, 70), (39, 61), (42, 52.6), (48.4, 46.4), (56, 43), (60.4, 42), (62, 37.6), (62, 37.6), (66.6, 41.4), (71, 39.6), (71, 39.6), (72.6, 43), (80, 46.6), (86, 53), (89, 62), (88, 71), (84.8, 77.6), (84.8, 77.6),
        (84.4, 70), (81, 63.6), (78.6, 71), (78.6, 71), (74, 63.4), (68.4, 70), (68.4, 70), (65, 63), (58.6, 71.6), (58.6, 71.6), (56.6, 64.4), (50.4, 70.6), (50.4, 70.6), (49, 64.6), (45, 70)]


def head(f, face, mourn):
    f.form('nape', spline(both([(64, 60), (46, 60), (42, 68), (43.6, 79), (52, 82), (64, 82)])), 'hair', k=0.3, lower=1.8, group='hair')
    F.bare(f, H, face, skull=False, cast_on=['neck', 'sBack', 'sBand', 'cN', 'cF', 'nape'])
    f.turn = STANCE['turn']
    G.features(f, H, face, PAL, RAMPS['skin'])
    f.at = (f.turn, 0)
    F.nose(f, H, [RAMPS['skin'][1], RAMPS['skin'][2], RAMPS['skin'][3]])
    F.brows(f, H, face)
    glasses(f)
    f.at = (0, 0)
    on = ['face', 'earN', 'earF', 'nape', 'browN', 'browF']
    f.mass('fr', MASS, on=on)
    f.creases('fr', [([(63, 43), (53, 49), (49, 58), (50.4, 69)], (0.8, 1.8, 1.5, 0), 1.3), ([(64, 43), (72, 50), (75.4, 59), (73.6, 68)], (0.8, 1.8, 1.5, 0), 1.3),
                     ([(71, 45), (80, 52), (84, 61), (85, 72)], (0.6, 1.6, 1.4, 0), 1.2), ([(57, 45.6), (49, 50.6), (43.6, 58), (42.6, 67)], (0, 2.2, 1.6, 0), -1.1), ([(65, 47), (66, 54), (67.6, 63)], (0, 1.8, 0), -1.0)])
    if not mourn:                                            # the pencil behind his ear, over the hair
        f.form('pencil', tube([(80.6, 78), (95, 69.4)], (1.7, 1.7), cap=False), 'pencil', k=0.9, group='pencil', cast=((0, 1, 1.2),), cast_on=['earF', 'face', 'fr'])
        f.px('68 94 rr\n69 94 rr\n70 94 r', {'r': '#c25947'}, on='pencil')
        f.mass('tip', [(85, 66), (89, 69), (88.6, 73), (85.4, 78), (85.4, 78), (83.4, 72)], lower=0.3, on=['pencil', 'earF', 'face'])


def glasses(f):
    ex, ey, on = 47, H['ey'], ['face', 'nose', 'earN', 'earF']                                      # each glass goes with its eye in one piece
    rows = [ln.split() for ln in GLASS]
    f.px('\n'.join('%d %d %s' % (ey + int(y), ex, r.replace('.', '-')) for y, r in rows), PAL, on=on, c=(ex + 6.5, ey))
    f.px('\n'.join('%d %d %s' % (ey + int(y), 127 - ex - 12, r[::-1].translate(str.maketrans('.GH', '-HG'))) for y, r in rows), PAL, on=on, c=(127 - ex - 5.5, ey))
    f.px('%d 60 -GGGGGG-\n%d 60 G------G' % (ey - 2, ey - 1), PAL, on=on, c=(64, ey - 2))
    f.px('%d 45 GG' % (ey - 2), PAL, on=on, c=(47, ey))
    f.px('%d 81 GG' % (ey - 2), PAL, on=on, c=(81, ey))


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    f.cloth = 'soft' if mourn else 'knit'
    f.matt = {'wool': (0.6, 0.4) if mourn else (0.9, 0.5), 'scarf': (1.2, 0.5), 'hair': (1.4, 0.6)}
    f.slope, f.sway = STANCE['slope'], STANCE['sway']
    body(f, mourn)
    satchel(f)
    if mourn:
        arms(f, mourn)
    else:
        scarf(f)
        book(f)
    f.slope, f.lean = 0.0, STANCE['lean']
    head(f, face, mourn)
    f.lean = 0.0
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
