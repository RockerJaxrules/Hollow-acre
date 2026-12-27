#!/usr/bin/env python3
"""bust_quinn.py: Brother Quinn's talk-box bust. He rings the chapel bell on every hour and has never been far away.

The same man as his walking figure (spr/v3/people/quinn.png): fifty-four, stout, a round lined face, grey hair cut round
with a peak on the forehead, brown eyes, a brown habit coat with a white collar, a small brass cross on a cord, both
hands folded over his belly. In mourning the same in black.

  python3 bust_quinn.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | judge <folder> | install
"""
import os
import sys

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_men as M  # noqa: E402
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_trim as T  # noqa: E402
import bust_hands as N  # noqa: E402
import bust_fists as K  # noqa: E402
from bust_face import both, mir  # noqa: E402
from bust_men import tube, spline, oval  # noqa: E402

PID, NAME = 'quinn', 'Brother Quinn'
SAYS = '\u201cI\u2019m fifty-four. I\u2019ve never been anywhere that was more than an hour away.\u201d'
RAMPS = {
    'skin': ['#5f3a30', '#93614b', '#b98465', '#d6a683', '#ebc6a0', '#fae1c1'],
    'flush': ['#5f332d', '#945546', '#bf7761', '#d9967c', '#ebb698', '#f9d6bb'],
    'hair': ['#2b272b', '#443f42', '#635c5c', '#857c79', '#a99f98', '#cfc6bb'],
    'coat': ['#231815', '#3b2923', '#574034', '#755a48', '#957761', '#b9997e'],
    'book': ['#24141a', '#421f28', '#6a2f38', '#96525a', '#bd7f80'],
    'linen': ['#6d6a76', '#9c99a4', '#c6c3c8', '#ebe6df', '#fffaf1'],
    'brass': ['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'],
    'cord': ['#2b1a12', '#4c3020', '#6f4a30', '#936645'],
}
MID = {'book': 1.8, 'skin': 3.6, 'flush': 3.6, 'hair': 2.7, 'coat': 2.7, 'linen': 3.0, 'brass': 2.6, 'cord': 1.8}
GAIN = {'book': 3.0, 'skin': 3.2, 'flush': 3.2, 'hair': 4.2, 'coat': 4.4, 'linen': 3.4, 'brass': 4.4, 'cord': 3.0}
MATT = {'coat': (0.5, 0.2), 'hair': (1.6, 0.6)}
INNER = {'skin': '#4d2c24'}
BLACK = {'coat': ['#101016', '#1b1b23', '#292933', '#373742', '#484854', '#5d5d6a'], 'cord': ['#111015', '#1d1b22', '#2c2a32', '#403d47']}
SK0 = '#6b4133'
PAL = {'b': '#36211b', 'k': '#1a100b', 'i': '#3d2314', 'j': '#7d4f2a', 'J': '#b9854e', 'w': '#dedad0', 'W': '#ffffff', 'q': '#aba59b',
       '0': '#5f3a30', '1': '#93614b', '2': '#b98465', '3': '#d6a683', '4': '#ebc6a0', '5': '#fae1c1', 'm': '#4f221d', 'l': '#a25f4e', 'L': '#c5806a',
       't': '#efe7d8', 'u': '#3a1716', 'g': '#8a4540'}

TORSO = both([(64, 92), (50, 92), (40, 97.4), (30, 102), (20.6, 108), (17.4, 118), (19.6, 131), (20, 146), (17.4, 160), (16.4, 176), (19, 192), (21, 208), (21, 208)])
STANCE = dict(lean=2.0, slope=1.4, sway=0.8, turn=1.0)
H = dict(typed=True, brows=dict(T.BROWS, worried=(-3.6, 0.2, 3.8, -0.6)), face=[(64, 38), (52, 38.8), (44.4, 43.6), (42.4, 54), (41.6, 65), (42, 74.6), (45.4, 84), (53, 90.6), (59, 92), (64, 92.2)],
         skull=[(64, 27), (54.6, 27.8), (46.6, 31.6), (42, 38.6), (40.8, 48), (42.4, 58), (50, 64), (64, 66)],
         ear=[(45, 54), (42.2, 52), (39.4, 53.6), (38.6, 57.6), (39.8, 62.6), (42.2, 65.6), (45, 64.2)],
         ey=59, ex=49, earin=0.6, earjoin=True, chin=89, lid='small', my=80, mw=6.6, smile=0.9,
         nose=dict(top=54, base=72, bridge=2.8, wing=6.2, ball=5.0, tip=0.4, red=True),
         brow=dict(pts=[(60, 51.4), (54, 50), (45.6, 53.8)], w=(1.5, 2.2, 0.5), mat='hair', light=(0.4, 0.3, 0.4), far=None, lower=0.6),
         flush=[(45, 66), (51, 65), (57, 67.6), (55, 74), (46, 73.6)],
         marks=[([(50.6, 64), (54.4, 65.4), (58, 64.4)], (2,), None), ([(57.4, 73), (53.4, 77), (52.4, 82.4)], (1, 1, 2), None), ([(47.4, 57), (45.6, 56)], (1,), None), ([(47.4, 60.4), (45.6, 61.6)], (1,), None), ([(56, 86.6), (60, 88), (64, 88.2)], (2, 1, 1), None), ([(56, 44.4), (64, 43.6)], (2,), None)],
         mouths='kind8', build=1.06, torso=TORSO, neck=[(64, 80), (53, 80), (52, 96), (57, 103), (64, 105)],
         arms=[[([(25, 116), (18, 130), (13.6, 144), (13.6, 156)], (11.4, 11.6, 11.2, 11)), ([(13.8, 156), (24, 165), (37, 167.6), (49, 165)], (11, 10.8, 9.4, 7.8))],
               [([(103, 116), (110, 130), (114.4, 144), (114.4, 156)], (11, 11.2, 11, 10.8)), ([(114.2, 156), (104, 165), (91, 167.6), (79, 165)], (10.8, 10.6, 9.2, 7.6))]],
         hands=[[(47, 158), (57, 156), (70, 159), (76, 165), (70, 171), (56, 173), (47, 171)], [(80, 158), (72, 157), (64, 160), (66, 168), (74, 172), (81, 171)]])


G.MOUTHS['kind'] = dict(G.MOUTHS['round'], neutral="""-1 l------------l
                                                     0 mm----------mm
                                                     1 --mmmmmmmmmm--
                                                     2 ----LLLLLL----
                                                     3 -----llll-----""")


T.mouths(G, 'kind8', 'shaven', 'kind')
G.MOUTHS['grave8q'] = dict(G.MOUTHS['kind8'], neutral=T.GRAVE)            # he does not smile at a funeral


def body(f, mourn):
    c = f.ramps['coat']
    f.form('torso', spline(TORSO), 'coat', k=0.62)
    f.glow('torso', (48, 152), 24, 24, 0.5)
    f.plane('torso', [(96, 112), (112, 112), (114, 206), (90, 206), (100, 170), (96, 140)], -0.8, 3)
    # the cloth hangs from the shoulders over his belly, which goes on down past his hands
    f.creases('torso', [([(25, 126), (34, 133), (46, 135)], (2.6, 1.9, 0), 1.2), ([(103, 126), (94, 133), (83, 135)], (2.6, 1.8, 0), 1.1), ([(50, 106), (45, 122), (45, 142)], (1.6, 1.8, 0), 0.9), ([(80, 106), (85, 122), (85, 140)], (1.6, 1.7, 0), 0.9),
                        ([(22, 196), (38, 188), (56, 187)], (2.4, 1.8, 0), 1.0), ([(106, 196), (92, 188), (76, 187)], (2.4, 1.6, 0), 1.0), ([(52, 110), (50, 126), (52, 142)], (0, 1.8, 0), -0.6)])
    # the front closes on the middle line, cloth buttons
    f.fold('torso', [(66.6, 106), (67, 150), (66.8, 206)], w=3.4, d=1.5, lip=0.9, side=-1, ends=(0.01, 0.01))
    f.ink([(67.2, 106), (67.6, 150), (67.4, 199)], c[0], on='torso')
    for y in (112, 188):
        f.form('b%d' % y, oval((62.6, y), 2, 2), 'coat', k=1.0, cast=((1, 1, 1.2),), cast_on='torso')
    f.form('neck', spline(both(H['neck'])), 'skin', k=0.5, lower=1.0)
    # the stand-up collar with the white band in its gap
    f.form('band', spline(both([(64, 97.6), (54, 95.6), (51.4, 94), (51.4, 94), (52, 100), (52, 100), (57, 104), (64, 105.4)])), 'linen', k=0.4, cast=((0, -1, 0.6),), cast_on='neck')
    for n, q, low in (('N', lambda p: p, 0), ('F', mir, 0.6)):
        f.form('col' + n, spline(q([(50.4, 90), (50.4, 90), (46, 93.4), (45, 99), (49, 105), (58.4, 109.4), (58.4, 109.4), (59.6, 103.4), (59.6, 103.4), (53.4, 98.4)])), 'coat', k=0.6, lower=low, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['torso', 'band', 'neck'])
    # the cross on its cord
    f.ink([(52, 107), (55.4, 120), (61.4, 130.6)], RAMPS['cord'][-1] if not mourn else '#7a6a4a', on='torso')
    f.ink([(76, 107), (72.6, 120), (65.6, 130.6)], RAMPS['cord'][-1] if not mourn else '#7a6a4a', on='torso')
    f.form('cross', [(62, 130), (65.6, 130), (65.6, 134), (69.6, 134), (69.6, 137.6), (65.6, 137.6), (65.6, 146), (62, 146), (62, 137.6), (58, 137.6), (58, 134), (62, 134)], 'brass', k=0.8, cast=((1, 1, 1.4), (1, 2, 0.7)), cast_on='torso')
    f.px('135 60 5\n135 63 5\n132 63 5\n140 63 5\n141 63 5', {'5': RAMPS['brass'][4]}, on='cross')


SN, SF = (25.4, 116), (102.6, 116)


def arms(f, mourn, turn):
    on = ['torso', 'cross', 'b188']                          # the arm on the left is the far one
    G.sleeve(f, 'armN', turn(*SN, 0), (17, 150), (38, 166) if mourn else (42, 166), -1, 'coat', (10.4, 9.9, 9.4, 8.7, 7.5), on=on, cuff=(6, 'coat'))
    G.sleeve(f, 'armF', turn(*SF, 0), (114, 160), (87.6, 189.4) if mourn else (81, 169.6), 1, 'coat', (12.4, 11.7, 11, 10, 8.3), on=on, lower=0.45, cuff=(6, 'coat'))
    f.melt([(12, 98), (47, 98), (40, 111), (30, 116), (12, 116)])
    f.melt([(82, 98), (116, 98), (116, 115), (98, 117), (90, 110)])


def book(f):
    """his prayer book, under his folded hands"""
    b = f.ramps['book']
    f.form('leaves', spline([p for q in ((46, 150), (77, 148.6), (78.8, 186.6), (47, 187.6)) for p in (q, q)]), 'linen', k=0.3, lower=0.8, cast=((1, 2, 1.4), (2, 3, 0.8)), cast_on=['torso', 'armN', 'armF', 'cross'])
    f.form('book', spline([p for q in ((44, 151), (75, 149.6), (76.4, 187.4), (45, 189)) for p in (q, q)]), 'book', k=0.25, cast=((1, 1, 1.0),), cast_on=['torso', 'leaves'])
    f.ink([(46.4, 153.4), (72.8, 152), (74, 185), (47.4, 186.4), (46.4, 153.4)], b[3], on='book', straight=True)
    f.px("""155 60 G
            156 60 G
            157 58 GGGGG
            158 60 G
            159 60 G
            160 60 G""", {'G': RAMPS['brass'][3]}, on='book')


def hands(f, mourn):
    """folded over his belly: the near hand laid over the far one, one thumb on top; in black round the edge of his prayer book and under it"""
    if mourn:
        on = ['torso', 'armN', 'armF', 'cross', 'book', 'leaves']
        # the book stands in his far hand: the fingers run under its lower edge, the ball of the hand is at its corner, the thumb lies up on the cover
        K.fingers(f, 'hF', [[(75, 196.4), (65, 197.4), (60, 197)], [(74, 193.6), (62.6, 194.4), (57.4, 193.8)], [(74, 190.6), (61, 191.2), (55, 190.6)]], (2.5, 2.7, 2.7), (0, 0), on=on, cut=SK0, root=0)
        K.slab(f, 'hF', [(92, 184), (86, 181.4), (80, 181.6), (75.4, 184.6), (71.6, 188.6), (70.6, 194), (74, 199), (82, 201), (92, 199)], on=on, cut=SK0)
        f.melt([(69, 187.6), (77, 187.6), (77, 200), (69, 200)])
        K.fin(f, 'hF.t', [(84, 187), (77.4, 181.6), (69.6, 180.4)], (3.8, 3.5, 2.8), (0, 0), on=on + ['hF'], cut=SK0, root=4.4)
        G.recuff(f, 'armF', 0.4)
        K.slab(f, 'hN', [(33, 161), (40, 158.6), (47, 156.4), (53, 157.6), (55.6, 162), (55.6, 169), (53, 174.6), (46, 175.6), (39, 173.6), (33, 173)], on=on, cut=SK0)
        K.fingers(f, 'hN', [[(49, 172.6), (59, 175), (63, 176.6)], [(50, 168.8), (62, 170.6), (67.6, 172)], [(50.6, 164.4), (63, 165.2), (69.4, 166.4)], [(49.6, 160), (61.6, 159.8), (67.4, 160.8)]], (2.7, 2.8, 2.5), (0, 0), on=on, cut=SK0)
        K.fin(f, 'hN.t', [(41.6, 161.6), (48, 154.6), (55, 151.6)], (3.6, 3.3, 2.7), (0, 0), on=on + ['hN'], cut=SK0, root=4.6)
        G.recuff(f, 'armN')
        return
    on = ['torso', 'cross', 'b188', 'armN', 'armF']
    # the far hand lies under: only its back is seen, at the right and as an edge below; the near one lies whole on top of it
    K.slab(f, 'hF', [(87, 163), (79, 161.6), (70, 163), (60, 167), (54, 173), (57, 177.6), (68, 180), (78, 179.4), (87, 176.6)], on=on, cut=SK0, base=2.2)
    ov = on + ['hF']
    K.slab(f, 'hN', [(45, 158.6), (51, 156), (56.6, 157), (59.6, 161), (59.6, 167), (57, 172.6), (50, 174), (43.6, 172.6), (39.4, 170)], on=ov, cut=SK0, cast=((0, 1, 1.6), (1, 2, 1.2), (1, 3, 0.8)))
    K.fingers(f, 'hN', [[(53, 171), (63, 173.4), (68, 174.6)], [(54, 167.4), (67, 169), (72.6, 170.6)], [(54.4, 163.2), (68.4, 164), (75, 165.6)], [(53.6, 159), (67, 159), (73.4, 160.4)]], (2.7, 2.8, 2.5), on=ov, cut=SK0, cast=((0, 1, 1.4), (1, 2, 1.0)))
    K.fin(f, 'hN.t', [(48, 159.6), (55, 154.6), (62, 153.8)], (3.4, 3.1, 2.6), (0, 0), on=ov + ['hN'], cut=SK0, root=4.2)
    G.recuff(f, 'armN')
    G.recuff(f, 'armF', 0.4)


# his grey hair, cut round with a bowl: one mass from the crown, its fringe in five uneven points
# thin grey hair, the forehead high: a short mass over each ear, two combed over the top, the scalp between them
SIDEN = [(50, 28), (43.6, 32), (39.6, 40), (38.6, 50), (40, 59), (43, 64), (43, 64), (47, 58), (50, 46), (52, 36)]           # the far one: a strip behind the cheek
SIDEF = [(80, 28), (86.6, 32), (90.6, 40), (92, 50), (91.4, 60), (88.6, 67), (88.6, 67), (85, 63), (83.6, 55), (82.6, 50), (81, 49), (81, 49), (81, 43), (78.6, 37), (76, 33)]
TOPN = [(61.4, 22.6), (52, 23.4), (44.4, 28), (41, 35), (40.6, 43), (40.6, 43), (44.4, 40), (47.6, 35.6), (52, 36.6), (56.4, 34.4), (60, 30), (63, 26)]
TOPF = [(58.4, 23.4), (66, 21.6), (76, 22.8), (84, 27.6), (88.6, 35), (89.4, 45), (89.4, 45), (84.6, 43.6), (81.4, 39.4), (77, 36.6), (71.4, 33.4), (67, 35.4), (60, 33.4), (57, 28.6)]


def head(f, face, mourn):
    f.head(-10, R=24.0)
    f.form('chin2', spline([(50, 82), (47.4, 90), (53, 97.4), (64, 99.4), (75, 97.4), (80.6, 90), (78, 82)]), 'skin', k=0.5, lower=0.5, cast=((0, 1, 1.2), (0, 2, 0.6)), cast_on=['neck', 'band', 'colN', 'colF'])      # a soft double chin
    f.mass('sN', SIDEN, lower=0.2, on=['neck'])
    G.bare(f, H, face, skull=True, cast_on=['neck', 'band', 'colN', 'colF', 'chin2', 'sN'])
    G.features(f, dict(H, mouths='grave8q') if mourn else H, face, PAL, RAMPS['skin'])
    G.nose(f, H, RAMPS['skin'])
    G.brows(f, H, face)
    f.at = (0, 0)
    on = ['face', 'skull', 'earN', 'earF', 'browN', 'browF']
    f.mass('sF', SIDEF, lower=0.4, on=on)
    f.creases('sF', [([(88, 65), (88.4, 54), (86, 42)], (1.6, 1.5, 0), 1.2), ([(84, 60), (84, 52), (82, 44)], (1.2, 1.2, 0), 0.9)])
    G.ear(f, H, 'earO')
    f.mass('tF', TOPF, lower=0.2, on=on + ['sF'])
    f.mass('tN', TOPN, on=on + ['sN'])
    f.creases('tF', [([(86, 41), (82, 32), (73, 26)], (1.4, 1.5, 0), 1.2), ([(76, 35.6), (71.4, 29.4), (63, 26)], (1.3, 1.4, 0), 1.1), ([(66, 34), (62.6, 30.6), (59.4, 28)], (0.9, 0.9, 0), 0.9), ([(82, 37), (77, 30), (68, 25)], (0, 1.6, 0), -0.9)])
    f.creases('tN', [([(52.6, 37), (53, 31), (55, 27)], (1.3, 1.0, 0), 1.0), ([(48, 28), (45.6, 31), (44.6, 35)], (0, 1.5, 0), -1.0), ([(42, 41), (45, 35), (51, 30)], (1.1, 1.1, 0), 1.0)])


def build(face='neutral', wear='day'):
    if wear == 'bare':
        return G.bare_man(H, RAMPS, MID, INNER, GAIN, PAL, face, **STANCE)
    mourn = wear == 'mourning'
    f = G.Man(dict(RAMPS, **(BLACK if mourn else {})), MID, INNER, GAIN)
    if mourn:
        f.night()
    f.cloth = 'pull'
    f.matt = dict(MATT, **({'coat': (0.5, 0.2)} if mourn else {}))
    f.slope, f.sway = STANCE['slope'], STANCE['sway']
    f.crisp, f.rough = ('coat',), 1.0
    turn = f.chest(TORSO, -21, 25.0)
    body(f, mourn)
    f.build = None
    arms(f, mourn, turn)
    if mourn:
        book(f)
    hands(f, mourn)
    f.slope, f.lean = 0.0, STANCE['lean']
    head(f, face, mourn)
    T.jaw(f, ('neck',), over=0.3)
    # below his chin: the soft neck lies in the shade of the jaw (his face is not touched: nothing above its last row)
    y0 = np.nonzero(f.where('face'))[0].max()
    f.val[f.where('chin2') & (f.Y > y0 + 2)] -= 1.0
    f.val[f.where('chin2') & (f.Y > y0 + 2) & (f.Y < y0 + 5)] -= 0.8
    f.lean = 0.0
    return f


MEASURES = """measure                              his     the table (men)
face width at the eyes, skin         39      33 to 36.5 (a round, full face)
eyes, both alike, width x height     11 x 4  8 to 12 x 4 to 6 (lids low)
iris width                           5       5 to 6
chin to the crown                    67      62 to 75
mouth width                          13      12 to 14
shoulders, deltoid to deltoid        93      96 to 100
shoulders with sleeves               123     105 to 121 (stout)
upper arm, sleeve                    23      22 to 25"""
WHO = 'A lay brother of fifty-four, stout and slow and kind. He rings the chapel bell on every hour and has never been far from it.'
HEADBOX = (28, 14, 100, 124)

if __name__ == '__main__':
    M.cli(globals())
