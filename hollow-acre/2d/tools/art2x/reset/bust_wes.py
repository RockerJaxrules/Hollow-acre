#!/usr/bin/env python3
"""bust_wes.py: Wes Dunn's talk-box bust (sprite id wes), seventeen, the sheriff's son, apprentice at the garage. He has tried to leave four times.

The same boy as his walking figure: straw blond hair that falls over his brow, blue eyes, a cream work shirt, a blue neckerchief, grey blue dungarees, a
spanner. It lies on his shoulder; the other hand is in his pocket. At the funeral: a buttoned black jacket with a white collar, his hands
laid one over the other.

  python3 bust_wes.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | install
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_gent as G  # noqa: E402
import bust_kids as C  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

PID, NAME, SAYS = 'wes', 'Wes', '“Four times. The road just brings you back.”'
RAMPS = dict(skin=C.SKIN['sun'], flush=C.FLUSH['sun'], hair=['#5a3a20', '#8a6034', '#b98c4c', '#dbb46c', '#f3d48f', '#fff0bf'],
             shirt=['#625846', '#8d8270', '#b5a98f', '#d5c7ae', '#eee3cd', '#fdf8ea'], den=['#1b1f2c', '#2b3344', '#3e4a5e', '#55647a', '#77889a', '#a9b8c2'],
             scarf=['#1a2f4a', '#264b6e', '#356e94', '#4a92b8', '#7bbbd4', '#b7e0ea'], steel=['#2f323b', '#4e535e', '#757b86', '#a0a6ad', '#cdd1d2', '#f4f5f1'],
             brass=['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'], linen=C.LINEN)
MID = dict(skin=3.6, flush=3.6, hair=2.9, shirt=2.9, den=2.6, scarf=2.7, steel=2.8, brass=2.6, linen=3.0)
GAIN = dict(skin=2.9, flush=2.9, hair=4.2, shirt=4.0, den=4.0, scarf=4.2, steel=4.6, brass=4.4, linen=3.4)
INNER = dict(skin='#5f3325', shirt='#5a4f3e', den='#1b1f2c', scarf='#1a2f4a', linen='#6d6a76')
SK0 = C.SKIN['sun'][1]
PAL = C.pal('sun', ('#1f3d5e', '#417aa4', '#86bcd8'), '#5a3a20', ('#6e2f28', '#b06a54', '#d1917a'))
TORSO = C.both([(64, 90), (55, 90.8), (45.6, 94.6), (36.4, 98.8), (28.6, 104.4), (25.4, 113.6), (28.4, 128), (32.6, 146), (33.8, 166), (32.6, 208), (32.6, 208)])
SN, SF = (33.6, 110.4), (94.4, 110.4)
R = (10.0, 9.3, 8.8, 7.9, 6.4)
STANCE = dict(slope=1.3, sway=1.0, rough=0.9)
H = dict(C.SEVENTEEN)
DY = -14
ON = ['torso', 'bib', 'skN', 'skF', 'strN', 'strF', 'btnN', 'btnF', 'ker', 'tie']


def dungarees(f, d):
    bib = C.both([(64, 127), (48.6, 126.4), (48.6, 126.4), (47, 142), (41, 154), (33.6, 162), (33, 208), (33, 208), (64, 208)])
    f.form('bib', spline(bib), 'den', k=0.5, clip='torso', cast=((0, 1, 1.0), (1, 1, 1.0)), cast_on='torso', body=[spline(TORSO)])
    f.ink([(49.4, 129), (64, 129.8), (78.6, 129)], d[3], on='bib')
    f.form('pock', spline([(55, 135), (55, 135), (73, 135), (73, 135), (72.6, 147), (64, 150.4), (55.4, 147)]), 'den', k=0.3, lower=-0.2, clip='bib', cast=((0, 1, 1.0),), cast_on='bib')
    f.ink([(64.6, 136), (64.4, 148)], d[1], on='pock')
    f.creases('bib', [([(36, 172), (47, 167), (58, 170)], (2.2, 1.6, 0), 1.1), ([(92, 176), (82, 170), (71, 172)], (2.0, 1.4, 0), 1.0)])
    f.creases('bib', [([(63, 186), (52, 189), (42, 196)], (2.0, 1.6, 0), 1.0), ([(66, 186), (76, 190), (88, 197)], (2.0, 1.6, 0), 1.0), ([(66, 199), (73, 192), (74, 180)], (0, 2.0, 0), -0.9), ([(46, 180), (56, 178), (64, 180)], (0, 1.6, 0), -0.8)])
    f.ink([(64.4, 174), (65, 187), (64.6, 199)], d[1], on='bib')
    f.ink([(34, 164), (50, 167), (64, 167.6), (78, 167), (94, 164)], d[1], on='bib')
    f.form('waist', spline(C.both([(64, 168), (50, 167.4), (34, 164.4), (34, 164.4), (33.6, 170), (33.6, 170), (50, 173), (64, 173.6)])), 'den', k=0.5, lower=-0.1, clip='bib', cast=((0, 1, 1.2),), cast_on='bib')
    for n, q, low in (('strN', [(44, 92), (47, 110), (50.6, 128)], 0), ('strF', [(84, 92), (81, 110), (77.4, 128)], 0.5)):
        f.form(n, tube(q, (3.4, 3.4, 3.4), cap=False), 'den', k=0.6, lower=low, clip=['torso', 'bib'], cast=((1, 1, 1.2), (1, 2, 0.6)), cast_on=['torso', 'bib'])
    for n, x, low in (('btnN', 50.8, 0), ('btnF', 77.2, 0.5)):
        f.form(n, oval((x, 130.4), 2.3, 2.3), 'brass', k=1.0, lower=low, cast=((1, 1, 1.2),), cast_on=['bib', 'strN', 'strF'])


def body(f, mourn):
    d = f.ramps['den']
    f.form('torso', spline(TORSO), 'shirt', k=0.6)
    f.creases('torso', [([(30, 124), (39, 131), (49, 132)], (2.6, 1.9, 0), 1.3), ([(98, 124), (89, 131), (80, 132)], (2.3, 1.7, 0), 1.1)])
    C.neck(f, 77, 92, 9.0)
    if mourn:                                                # his good jacket, buttoned
        s_ = f.ramps['shirt']
        f.ink([(65, 98), (65.6, 130), (65, 199)], s_[0], on='torso')
        f.ink([(66.2, 100), (66.8, 130), (66.2, 199)], s_[4], on='torso')
        C.ruffle(f, 'torso', (40, 115), (64, 99))
        for y in (112, 131, 187):
            f.form('bt%d' % y, oval((61.6, y), 1.9, 1.9), 'brass', k=1.0, cast=((1, 1, 1.0),), cast_on='torso')
        f.creases('torso', [([(62, 151), (52, 156), (42, 155)], (1.9, 1.5, 0), 1.1), ([(67, 170), (77, 175), (88, 173)], (1.9, 1.5, 0), 1.0), ([(34, 186), (44, 180), (55, 181)], (2.0, 1.5, 0), 1.0)])
    else:
        dungarees(f, d)
    q = [(53, 88), (53, 88), (46.6, 91.4), (44.8, 97), (47.6, 103), (47.6, 103), (56, 101.4), (64, 97), (64, 97), (59, 92.4)]
    for n, p, low in (('skN', q, -0.3), ('skF', C.mir(q), 0.3)):
        f.form(n, spline(p), 'linen' if mourn else 'shirt', k=0.5, lower=low, cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'neck', 'strN', 'strF'])
    if not mourn:                                            # the neckerchief: a turn round the neck, a knot, two ends
        f.form('ker', spline(C.both([(64, 94.4), (57.6, 91.8), (54, 88.8), (52, 91.6), (54.6, 96.4), (60, 100), (64, 101.2)])), 'scarf', k=0.6, cast=((0, 1, 1.4), (0, 2, 0.7)), cast_on=['torso', 'neck', 'skN', 'skF'])
        f.creases('ker', [([(53.6, 91), (58.6, 95.4), (63.6, 98)], (0.6, 1.3, 0.4), 1.2), ([(74.4, 91), (69.4, 95.4), (64.4, 98)], (0.6, 1.2, 0.4), 1.0)])
        for n, p, low in (('tie', [(62.6, 99.6), (59, 105.6), (56.6, 113)], 0), ('tie.b', [(65.6, 99.6), (68, 105.6), (68, 114.4)], 0.5)):
            f.lock(n, p, (1.8, 3.4, 2.6), 'scarf', light=(0.5, 0.3, 0.6), group=n, lower=low, cast=((1, 1, 1.3), (1, 2, 0.7)), cast_on=['torso', 'bib', 'skN', 'skF'])
        f.form('knot', spline([(60.6, 97.6), (64, 96.4), (67.4, 97.6), (68, 101.2), (64.4, 103.2), (60.4, 101.4)]), 'scarf', k=0.9, group='knot', cast=((0, 1, 1.4), (1, 1, 0.8)), cast_on=['ker', 'tie'])


def arms(f, mourn, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    if mourn:
        G.sleeve(f, 'armF', SF_, (107, 146), (81.6, 159), 1, 'shirt', R, on=ON, lower=0.45, k=0.6, cuff=(5, 'shirt'))
        G.sleeve(f, 'armN', SN_, (22.6, 146), (47.4, 161), -1, 'shirt', R, on=ON, k=0.6, cuff=(5, 'shirt'))
        C.shoulders(f, (SN_, SF_), 11)
        ov = ON + ['armN', 'armN.cuff', 'armF', 'armF.cuff']
        C.paw(f, 'fist', 1, (81.8, 159), 0, 0.92, SK0, ov, lower=0.2)
        G.recuff(f, 'armF', 0.35)
        C.paw(f, 'lay', -1, (47.4, 160.4), 6, 0.92, SK0, ov + ['fhand', 'fhand.f0', 'fhand.f1', 'fhand.f2', 'fhand.f3', 'fhand.t'])   # one hand laid over the other
        G.recuff(f, 'armN')
        return
    G.sleeve(f, 'armF', SF_, (108.6, 142), (91.4, 164), 1, 'shirt', R, on=ON, lower=0.45, k=0.6, cuff=(5, 'shirt'))
    f.form('wrist', tube([(90.6, 166.4), (86.6, 172.4), (82, 180)], (4.8, 5.2, 5.4)), 'skin', k=0.7, lower=0.4, group='wrist', cast=((-1, 1, 1.2),), cast_on=['bib', 'torso', 'waist'], inner=SK0)   # his hand goes into the side pocket
    G.recuff(f, 'armF', 0.35)
    q = [(74, 167.4), (83, 171.4), (91, 173.6), (99, 173.6)]
    f.form('hip', spline(q + [(101, 178), (100, 210), (100, 210), (70, 210), (70, 210), (71, 180), (72.6, 170)]), 'den', k=0.5, clip=['bib', 'waist', 'wrist'], group='bib', body=[spline(TORSO)], cast=((0, -1, 1.2),), cast_on=['wrist', 'bib', 'waist'])
    f.ink([(x, y + 0.4) for x, y in q], RAMPS['den'][0], on=['hip', 'wrist'])
    f.ink([(x, y + 2.6) for x, y in q], RAMPS['den'][4], on='hip')
    f.creases('hip', [([(77, 190), (84, 186), (92, 186)], (0, 2.4, 0), -1.0), ([(74, 178), (80, 184), (90, 194)], (1.4, 1.5, 0), 1.0)])
    K.fin(f, 'thb', [(88, 170.6), (81.6, 170), (76.4, 172.4)], [2.6, 2.4, 2.0], (0, 0), on=['bib', 'waist', 'hip', 'wrist'], cut=SK0, root=3.6, base=2.9, lit=1.2, shade=1.2, kn=0)   # the thumb stays outside
    spanner(f)
    G.sleeve(f, 'armN', SN_, (21.6, 145), (41.6, 142), -1, 'shirt', R, on=ON + ['span', 'span.h'], k=0.6, cuff=(6, 'shirt'))
    C.shoulders(f, (SN_, SF_), 11)
    C.paw(f, 'fist', -1, (41.6, 141.6), -24, 1.0, SK0, ON + ['span', 'armN', 'armN.cuff'])
    G.recuff(f, 'armN')


def spanner(f):
    """over his near shoulder: the shaft comes up out of his fist, the open jaw stands behind the shoulder"""
    on = ON + ['armN']
    f.form('span', tube([(61, 149), (25.6, 88)], (2.6, 2.9), cap=True), 'steel', k=0.8, group='span', cast=((1, 1, 1.4), (1, 2, 0.7)), cast_on=on)
    f.ink([(59.4, 147), (28, 93)], RAMPS['steel'][1], on='span', straight=True)
    f.form('span.h', spline([(29.4, 95.6), (22.4, 91.6), (18.6, 84.6), (18.6, 77), (18.6, 77), (22.4, 80), (22.4, 80), (23.6, 84.6), (27.6, 83.6), (28, 78.6), (28, 78.6), (31.6, 81.4), (34, 87), (33.2, 92.6)]), 'steel', k=0.7, group='span', cast=((1, 1, 1.4),), cast_on=on)


TOP = [(46.4, 74), (43.4, 67), (42, 58), (42.6, 48), (46.6, 40), (53, 35), (62, 32.6), (71, 33), (79, 36.6), (84.4, 43), (87, 52), (86.6, 61), (84.4, 70), (84.4, 70), (83.6, 62), (82, 56), (80, 58.4), (80, 58.4), (77, 51.4), (71, 48.6), (67.4, 53), (67.4, 53), (64, 50.4), (59.4, 56), (59.4, 56), (56.4, 53.4), (50.8, 59.4), (50.8, 59.4), (48, 66)]
LOCKS = (('a', [(66, 36), (77.6, 40), (85, 49), (84.2, 69.4)], (1.8, 3.8, 3.0, 0), (0.4, 0.2, 0.6)), ('b', [(67, 36), (75.6, 41), (80.6, 49), (80, 59)], (1.8, 3.4, 2.6, 0), (0.42, 0.2, 0.9)), ('b2', [(68, 36), (73, 41), (76, 47), (75.4, 52.6)], (1.4, 2.6, 1.8, 0), (0.42, 0.2, 0.9)),
         ('g', [(66, 35), (49, 38), (42.8, 51), (45.8, 73)], (2.2, 4.0, 3.4, 0), (0.4, 0.2, 1.0)), ('g2', [(63, 36), (51, 41), (46.4, 52), (47.8, 65)], (1.4, 3.0, 2.4, 0), (0.42, 0.2, 1.1)), ('e', [(70, 36.6), (58, 40), (50.4, 48), (50.2, 59)], (2.2, 4.0, 3.2, 0), (0.42, 0.18, 1.3)),
         ('e2', [(71, 37), (61, 41), (55, 48), (54, 56)], (1.2, 2.6, 2.0, 0), (0.42, 0.2, 1.0)), ('d', [(72, 37), (64, 42), (59.6, 48), (59, 55.6)], (2.0, 3.8, 2.8, 0), (0.42, 0.2, 1.3)), ('c', [(73, 38), (69, 43), (67, 48), (67.2, 52.8)], (1.8, 3.2, 2.4, 0), (0.4, 0.2, 1.1)))


def head(f, face):
    f.form('nape', spline(C.both([(64, 40), (48, 42), (43.4, 54), (44.4, 70), (48, 79), (56, 82), (64, 82)])), 'hair', k=0.3, lower=1.9, group='hair')


def build(face='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = C.start(RAMPS, MID, INNER, GAIN, STANCE, mourn, dict(shirt=C.BLACK, den=['#0d0e14', '#171922', '#232632', '#323644', '#474c5c', '#676d7e'], brass=['#1a1a20', '#33333c', '#50505a', '#70707a', '#90909a']))
    f.cloth, f.matt = 'slack', {'shirt': (0.9, 0.4), 'den': (0.9, 0.5), 'hair': (1.6, 0.6)}
    C.pose(f, face, 1, 30, 0.8)
    turn = f.chest(TORSO, 16, 17.0)
    body(f, mourn)
    f.build = None
    arms(f, mourn, turn)
    C.face(f, H, face, PAL, RAMPS['skin'], (0, DY), 15, 1.6, before=lambda g: head(g, face), on=['skN', 'skF', 'ker'])
    on = ['face', 'earN', 'nape', 'browN', 'browF']
    f.mass('fr', TOP, on=on)
    for n, p, w, li in LOCKS:
        f.lock('k' + n, p, w, 'hair', light=li, group='hair', cast=((1, 1, 1.3), (1, 2, 0.7)), cast_on=on + ['fr'] + ['k' + q[0] for q in LOCKS])
    T.ends(f, 'hair', [([(70, 35), (74, 30.6), (80, 29.6)], 2.4)], prefix='u')
    G.ear(f, H, 'earO')
    return C.done(f, 1.8, 9.0)


MEASURES = 'see bust_kids.py, seventeen'
if __name__ == '__main__':
    C.cli(globals())
