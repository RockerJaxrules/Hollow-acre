#!/usr/bin/env python3
"""bust_tobias.py: Tobias Coyle's talk-box bust (sprite id tobias), nine, Caitlyn's little brother. He sings the tall-man rhyme and never gets to its end.

The same boy as his walking figure: ginger hair that stands up, freckles, green eyes, a blue zipped jacket over a yellow shirt. He holds his torch in
both hands; at night its glass keeps a little light. At the funeral: a black jacket over a white shirt, three late asters from the yard in his
hands.

  python3 bust_tobias.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | install
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_gent as G  # noqa: E402
import bust_kids as C  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_men import oval, spline, tube  # noqa: E402

PID, NAME, SAYS = 'tobias', 'Tobias', '“The tall man came to the garden gate...”'
RAMPS = dict(skin=C.SKIN['pink'], flush=C.FLUSH['pink'], hair=['#4a1a12', '#7e3219', '#ad4f24', '#d07335', '#ee9d54', '#ffcb88'],
             coat=['#16243c', '#223b5a', '#315a80', '#437a9f', '#69a2bf', '#a5cddd'], yel=['#7a5212', '#a9771f', '#d2a032', '#eec455', '#fbe08c', '#fff3c0'],
             tin=['#2f323b', '#4e535e', '#757b86', '#a0a6ad', '#cdd1d2', '#f4f5f1'], red=['#451418', '#74242a', '#a63a36', '#cb5a48', '#e6886a', '#f7bb9c'],
             leaf=['#1c2a1c', '#2f452a', '#48653a', '#688850', '#92ad72'], petal=['#77727f', '#a9a5ae', '#d6d3d6', '#f3f0ec', '#fffdf6'], yolk=['#7a5212', '#b57f22', '#e0ad3c', '#f7d874', '#fff0b4'],
             glass=['#4f7f8c', '#78aab4', '#a6d0d4', '#cfe8e6', '#ecf8f2', '#ffffff'], linen=C.LINEN)
MID = dict(skin=3.6, flush=3.6, hair=2.8, coat=2.7, yel=2.9, tin=2.8, red=2.7, glass=3.0, linen=3.0, leaf=2.4, petal=3.0, yolk=2.6)
GAIN = dict(skin=2.6, flush=2.6, hair=4.2, coat=4.2, yel=3.6, tin=5.0, red=4.4, glass=3.0, linen=3.4, leaf=3.6, petal=3.2, yolk=3.8)
INNER = dict(skin='#74402f', coat='#16243c', yel='#7a5212', linen='#6d6a76')
SK0 = C.SKIN['pink'][1]
PAL = C.pal('pink', ('#1f3f2a', '#4d7f4a', '#8fbf76'), '#6e2f1a', ('#84352c', '#cc8068', '#e8a48c'))
TORSO = C.both([(64, 124), (57, 124.6), (50.6, 127), (44, 130), (39, 134.6), (37.4, 142), (39.8, 153), (41, 168), (40.6, 184), (40, 208), (40, 208)])
SN, SF = (43.4, 137), (84.6, 137)
R = (7.8, 7.4, 7.1, 6.3, 5.2)
STANCE = dict(slope=-0.7, sway=-0.5)
H = C.TOBIAS9
DY = 19
ON = ['torso', 'colN', 'colF', 'tee', 'flapN', 'flapF']


def body(f, mourn):
    c = f.ramps['coat']
    f.form('torso', spline(TORSO), 'coat', k=0.6)
    f.creases('torso', [([(40, 146), (48, 152), (57, 153)], (2.2, 1.7, 0), 1.1), ([(88, 146), (81, 152), (72, 153)], (2.0, 1.5, 0), 1.0), ([(42, 184), (51, 178), (60, 180)], (1.8, 1.4, 0), 0.9), ([(86, 182), (79, 176), (70, 178)], (1.6, 1.2, 0), 0.8)])
    f.form('tee', spline(C.both([(64, 122), (56, 122), (55, 128), (59, 136), (64, 141)])), 'linen' if mourn else 'yel', k=0.4, clip='torso', cast=())
    C.neck(f, 112, 123.4, 6.2)
    C.crew(f, 123.0, 7.4, 'linen' if mourn else 'yel', h=3.6, drop=4.0, rib=0, on=['tee', 'neck'])
    for n, q, low in (('colN', [(55.4, 119.6), (55.4, 119.6), (50, 122.4), (47.4, 127.4), (50.6, 132.6), (57, 137.6), (62.6, 143), (62.6, 143), (61.4, 136), (57.6, 129), (55.4, 124)], -0.4), ('colF', C.mir([(55.4, 119.6), (55.4, 119.6), (50, 122.4), (47.4, 127.4), (50.6, 132.6), (57, 137.6), (62.6, 143), (62.6, 143), (61.4, 136), (57.6, 129), (55.4, 124)]), 0.3)):
        f.form(n, spline(q), 'coat', k=0.55, lower=low, cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'tee', 'crew', 'neck'])
    f.ink([(64, 143), (64.4, 160), (64, 192)], c[0], on='torso')
    f.ink([(65.2, 144), (65.6, 160), (65.2, 192)], c[4], on='torso')
    f.form('hem', spline(C.both([(64, 192), (52, 191.4), (40, 189.4), (40, 189.4), (40, 195), (40, 195), (52, 197.4), (64, 198)])), 'coat', k=0.6, lower=0.4, clip='torso', cast=((0, 1, 1.2),), cast_on='torso')
    for x in range(42, 88, 3):
        f.ink([(x, 193), (x, 196)], c[1], on='hem', straight=True)


def arms(f, mourn, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    G.sleeve(f, 'armN', SN_, (32.4, 160.4), (49.6, 172.4), -1, 'coat', R, on=ON, k=0.6, cuff=(4.6, 'coat'))
    G.sleeve(f, 'armF', SF_, (96, 160), (82.4, 162.6), 1, 'coat', R, on=ON, lower=0.45, k=0.6, cuff=(4.6, 'coat'))
    C.shoulders(f, (SN_, SF_), 9)


def asters(f):
    """white, with a yellow eye, held by the stems in both hands"""
    on = ON + ['hem', 'armN', 'armF']
    for i, q in enumerate(([(63.6, 186), (65.4, 164), (60, 148)], [(65, 188), (67, 166), (68, 144)], [(66.4, 186), (68, 166), (76, 150)])):
        f.form('stem%d' % i, tube(q, (1.0, 1.0, 0.9)), 'leaf', k=0.8, group='stem%d' % i, cast=((1, 1, 1.0),), cast_on=on)
    f.lock('blade0', [(64.6, 158), (58.6, 156), (54.6, 151)], (0.8, 2.0, 0), 'leaf', light=(0.5, 0.3, 0.6), cast=((1, 1, 1.0),), cast_on=on)
    f.lock('blade1', [(69, 157), (74, 157), (79, 154)], (0.8, 1.9, 0), 'leaf', light=(0.5, 0.3, 0.4), cast=((1, 1, 1.0),), cast_on=on)
    for i, (x, y, r) in enumerate(((59.6, 146.4, 6.0), (76, 148.6, 5.6), (68, 141.6, 6.6))):
        n = 13
        q = []
        for a in range(n):
            t = 2 * math.pi * a / n + i
            q += [(x + r * math.cos(t), y + r * 0.86 * math.sin(t)), (x + r * 0.72 * math.cos(t + math.pi / n), y + r * 0.62 * math.sin(t + math.pi / n))]
        f.form('ast%d' % i, q, 'petal', k=0.35, group='ast%d' % i, cast=((1, 1, 1.4), (1, 2, 0.7)), cast_on=on + ['ast0', 'ast1', 'stem0', 'stem1', 'stem2', 'blade0', 'blade1'])
        for a in range(0, n, 2):
            t = 2 * math.pi * a / n + i + math.pi / n
            f.ink([(x + r * 0.36 * math.cos(t), y + r * 0.32 * math.sin(t)), (x + r * 0.6 * math.cos(t), y + r * 0.52 * math.sin(t))], RAMPS['petal'][1], on='ast%d' % i, straight=True)
        f.form('eye%d' % i, oval((x, y - 0.2), 2.0, 1.7), 'yolk', k=0.8, group='eye%d' % i)
    ov = on + ['stem0', 'stem1', 'stem2', 'blade0', 'blade1']
    C.paw(f, 'fist', -1, (50, 172.4), -8, 0.82, SK0, ov)
    G.recuff(f, 'armN')
    C.paw(f, 'fist', 1, (81.6, 162.6), -2, 0.82, SK0, ov + ['hand'], lower=0.2)
    G.recuff(f, 'armF', 0.35)


def torch(f):
    """a tin torch, held upright before him in both hands, its head up under his chin's height"""
    on = ON + ['hem', 'armN', 'armF']
    a, b = (62.4, 188), (67.4, 152)
    f.form('barrel', tube([a, b], (4.6, 4.6), cap=False), 'red', k=0.9, cast=((1, 1, 1.4), (2, 2, 0.8)), cast_on=on)
    f.form('bell', spline([(63, 156), (63, 156), (62, 150), (58, 139), (58, 139), (79, 141.6), (79, 141.6), (73.4, 151), (71.6, 157), (71.6, 157)]), 'red', k=0.8, cast=((1, 1, 1.4), (1, 2, 0.7)), cast_on=on + ['barrel'], group='barrel')
    f.form('rim', spline([(57, 137.6), (59, 133.4), (64.6, 131.2), (71.6, 131.6), (77.6, 134.4), (80, 138.6), (77.6, 142), (70, 143.2), (61.6, 141.6)]), 'tin', k=0.4, lower=-0.6, group='rim', cast=((0, 1, 1.4),), cast_on=on + ['bell'])
    f.form('lens', spline([(59.8, 137.4), (61.6, 134.8), (65.8, 133.4), (71.4, 133.8), (75.8, 135.8), (77.2, 138.4), (75, 140.2), (69.4, 141), (62.6, 139.8)]), 'glass', k=0.45, group='lens', inner=RAMPS['tin'][1])
    f.px('135 63 WWWW\n136 62 WWW\n137 62 W\n138 73 WW', {'W': '#ffffff'}, on='lens')
    ov = on + ['barrel', 'butt', 'bell']
    C.paw(f, 'fist', -1, (50, 172.4), -8, 0.82, SK0, ov)
    G.recuff(f, 'armN')
    C.paw(f, 'fist', 1, (81.6, 162.6), -2, 0.82, SK0, ov + ['hand'], lower=0.2)
    G.recuff(f, 'armF', 0.35)


SPIKES = [(46.6, 72), (43.2, 66), (42, 57), (43, 50), (43.6, 45.4), (43.6, 45.4), (48.4, 43.6), (52.4, 40), (55.4, 39.4), (55.6, 35.4), (55.6, 35.4), (60.4, 38), (64, 36.8), (68, 36.8), (72.4, 32), (72.4, 32), (75, 38.2), (79, 40.2), (86, 39), (86, 39), (83.6, 44.6), (85.4, 48), (87.6, 50.6), (87.6, 50.6), (86, 54), (86, 60), (85, 66), (82.6, 71),
          (82.6, 71), (81.6, 63), (79, 57), (75.4, 60.6), (75.4, 60.6), (72.4, 54.6), (65.4, 58.6), (65.4, 58.6), (63, 54), (56, 59.6), (56, 59.6), (54.6, 55.4), (50, 60.6), (50, 60.6), (49, 60), (48, 66)]
LOCKS = (('a', [(66, 45), (76, 47), (81.6, 55), (81.6, 66)], (2.4, 4.0, 3.2, 0), (0.4, 0.2, 0.7)), ('b', [(66, 44), (71, 49), (74.6, 54), (75.4, 60.4)], (2.4, 3.6, 2.8, 0), (0.45, 0.2, 0.9)), ('c', [(66, 44), (66.4, 50), (67.4, 54), (65.6, 58.4)], (2.6, 4.2, 3.2, 0), (0.45, 0.2, 1.1)),
         ('d', [(65, 44), (60, 48), (57.6, 54), (56.2, 59.4)], (2.8, 4.6, 3.6, 0), (0.42, 0.2, 1.3)), ('e', [(63, 43), (54, 46), (50.4, 52), (50.2, 60.4)], (2.8, 4.4, 3.4, 0), (0.42, 0.2, 1.2)), ('g', [(60, 43), (49, 47), (44.4, 57), (46.4, 71)], (2.6, 4.2, 3.2, 0), (0.42, 0.2, 0.9)))
UP = (([(56, 48), (55.6, 42), (55.6, 35)], 2.3), ([(66, 46), (69, 40), (72.8, 31.6)], 3.1), ([(75, 48), (80, 44), (86.6, 38.8)], 2.8))
FRECKLES = '''85 50 2--2
87 52 2
85 72 2--2
87 74 2'''


def head(f, face):
    f.form('nape', spline(C.both([(64, 50), (48, 52), (44, 60), (45, 72), (54, 76), (64, 76)])), 'hair', k=0.3, lower=1.8, group='hair')


def build(face='neutral', wear='day'):
    mourn = wear == 'mourning'
    f = C.start(RAMPS, MID, INNER, GAIN, STANCE, mourn, dict(coat=C.BLACK))
    f.cloth, f.matt = 'soft', {'coat': (0.7, 0.4) if mourn else (1.0, 0.5), 'hair': (1.6, 0.6)}
    C.pose(f, face, -1, 21)
    turn = f.chest(TORSO, -11, 12.0)
    body(f, mourn)
    f.build = None
    arms(f, mourn, turn)
    (asters if mourn else torch)(f)
    C.face(f, H, face, PAL, RAMPS['skin'], (0, DY), -11, -2.0, before=lambda g: head(g, face), on=['crew', 'colN', 'colF'])
    f.px(FRECKLES, {'2': RAMPS['skin'][2]}, on=['face', 'nose'])
    on = ['face', 'earF', 'nape', 'browN', 'browF']
    f.mass('fr', SPIKES, on=on)
    for n, p, w, li in LOCKS:
        f.lock('k' + n, p, w, 'hair', light=li, group='hair', cast=((1, 1, 1.3), (1, 2, 0.7)), cast_on=on + ['fr'] + ['k' + q[0] for q in LOCKS])
    T.ends(f, 'hair', UP, prefix='u', light=(0.4, 0.3, 0.8))
    return C.done(f)


def glow(day, night):
    """by night his torch is lit: its light lies on his chin, his collar and his fingers"""
    y, x = np.mgrid[0:day.shape[0], 0:day.shape[1]] + 0.5
    up = np.hypot((x - 67.5) / 24.0, (y - 131.0) / 32.0)
    k = np.where(y < 141, np.select([up < 0.45, up < 0.72, up < 1.0], [0.72, 0.5, 0.26], 0.0), np.where(np.hypot((x - 68) / 15.0, (y - 141) / 14.0) < 1, 0.22, 0.0))[..., None]
    out = night.astype(float)
    warm = day[..., :3] * np.array([1.0, 0.93, 0.74])
    dark = np.all(night[..., :3] < 34, -1, keepdims=True)
    out[..., :3] += np.where(dark, 0, (warm - out[..., :3]) * k)
    return np.where(night[..., 3:] > 0, np.clip(np.rint(out), 0, 255), night).astype(np.uint8)


build.glow = glow
build.lift = (('#ecf8f2', (90, 60, -20)), ('#cfe8e6', (100, 60, -20)), ('#a6d0d4', (110, 62, -20)), ('#78aab4', (100, 56, -10)))
MEASURES = 'see bust_kids.py, nine'
if __name__ == '__main__':
    C.cli(globals())
