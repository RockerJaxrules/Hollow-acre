#!/usr/bin/env python3
"""bust_ruth.py: Ruth Abernathy's talk-box bust (sprite id ruth), nine. "I was only in the corn."

As docs/PEOPLE_LOOKS.md has her: small, straight-backed, dark brown hair to the shoulders, fair, brown eyes, a navy coat buttoned over a
red wool dress and a white blouse. Both her hands hold the handles of her skipping rope. Two sets: her hair loose, and tied with the blue ribbon once Agnes has done it (chapter 12). She is not at the funeral.

  python3 bust_ruth.py sketch <out> [refs] | look <out> [k x0 y0 x1 y1 face wear] | measures | install
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_gent as G  # noqa: E402
import bust_kids as C  # noqa: E402
from bust_men import curve, oval, spline, tube  # noqa: E402

PID, NAME, SAYS = 'ruth', 'Ruth', '“I was only in the corn.”'
RAMPS = dict(skin=C.SKIN['fair'], flush=C.FLUSH['fair'], hair=['#1e110d', '#352018', '#4f3224', '#6d4833', '#906549', '#ba8f6b'],
             coat=['#0f1626', '#1a2540', '#283a5e', '#3a5180', '#5b76a3', '#93aac8'], red=['#4a1218', '#741f25', '#a03434', '#c44e45', '#e0785f', '#f5ab8c'],
             linen=C.LINEN, ribbon=['#1c3a63', '#2c5c92', '#4283bd', '#6eaedb', '#b0dcf2'], rope=['#5c4a32', '#8d7650', '#bba276', '#dfcb9f', '#f8ecca'],
             wood=['#5a3a1e', '#8d6234', '#bd8c50', '#dfb577', '#f7dcaa'], brass=['#4a2f16', '#8a5f22', '#c4933a', '#ecc75e', '#fff0b0'], straw=['#7a5a1e', '#b8923c', '#e6c56a', '#fbe9a4'])
MID = dict(skin=3.6, flush=3.6, hair=2.6, coat=2.6, red=2.7, linen=3.0, ribbon=2.5, rope=2.7, wood=2.5, brass=2.6, straw=2.0)
GAIN = dict(skin=2.6, flush=2.6, hair=4.0, coat=4.0, red=4.0, linen=3.4, ribbon=3.6, rope=3.4, wood=3.8, brass=4.4, straw=2.6)
INNER = dict(skin='#6b382c', coat='#0f1626', red='#4a1218', linen='#6d6a76', ribbon='#1c3a63', rope='#5c4a32')
SK0 = C.SKIN['fair'][1]
PAL = C.pal('fair', ('#2e1a10', '#64401f', '#a87a44'), '#2a1712', ('#82382f', '#cb7d68', '#e6a08a'))
TORSO = C.both([(64, 122), (57, 122.6), (50.8, 125.2), (44.4, 128.6), (40.4, 133), (39, 140), (41, 151), (41.6, 164), (40, 180), (37, 208), (37, 208)])
SN, SF = (44.4, 135.4), (83.6, 135.4)
R = (7.4, 7.0, 6.6, 5.7, 4.5)
STANCE = dict(slope=0.4, sway=0.3)
H = C.RUTH9
DY = 17
ON = ['torso', 'dress', 'colN', 'colF', 'lapN', 'lapF', 'b0', 'b1', 'b2']


def body(f):
    c = f.ramps['coat']
    f.form('torso', spline(TORSO), 'coat', k=0.6)
    f.creases('torso', [([(41, 146), (48, 151), (56, 152)], (2.1, 1.6, 0), 1.1), ([(87, 146), (80, 151), (72, 152)], (1.9, 1.4, 0), 1.0), ([(40, 196), (45, 182), (46, 168)], (2.6, 1.7, 0), 1.0), ([(86, 198), (82, 184), (81, 170)], (2.4, 1.6, 0), 1.0)])
    f.form('dress', spline(C.both([(64, 121), (55, 122), (54, 130), (58, 140), (64, 148)])), 'red', k=0.4, clip='torso')
    C.neck(f, 111, 122.4, 5.9)
    for n, q, low in (('colN', [(57.4, 120.4), (57.4, 120.4), (51.6, 122.4), (49.6, 127.4), (52.6, 131.6), (58.6, 131.6), (63.6, 126.4), (63.6, 126.4), (60, 124.4)], -0.2), ('colF', C.mir([(57.4, 120.4), (57.4, 120.4), (51.6, 122.4), (49.6, 127.4), (52.6, 131.6), (58.6, 131.6), (63.6, 126.4), (63.6, 126.4), (60, 124.4)]), 0.4)):
        f.form(n, spline(q), 'linen', k=0.4, lower=low, cast=((0, 1, 1.5), (1, 2, 0.8)), cast_on=['torso', 'dress', 'neck'])
    q = [(51.6, 123), (51.6, 123), (46.4, 126.4), (45, 132), (48, 137), (48, 137), (51.6, 136.4), (51.6, 136.4), (56.4, 143), (63.4, 150), (63.4, 150), (60.6, 141), (56, 132), (52.4, 126.4)]
    for n, p, low in (('lapN', q, -0.3), ('lapF', C.mir(q), 0.4)):
        f.form(n, spline(p), 'coat', k=0.4, lower=low, cast=((0, 1, 1.4), (1, 2, 0.8)), cast_on=['torso', 'dress', 'colN', 'colF'])
    f.ink([(64.6, 150), (65.4, 170), (65, 199)], c[0], on='torso')
    f.ink([(65.8, 151), (66.6, 170), (66.2, 199)], c[4], on='torso')
    for i, y in enumerate((154, 170, 186)):
        f.form('b%d' % i, oval((60.6, y), 2.0, 2.0), 'brass', k=1.0, cast=((1, 1, 1.1),), cast_on='torso')


def rope(f, turn):
    """her skipping rope, folded twice: a wooden handle in each hand, the rope runs out of them and hangs in loops"""
    on = ON + ['armN', 'armF']
    r = RAMPS['rope']
    for n, q, low in (('rp.c', [(47, 177), (42.6, 185), (44, 194), (51, 198), (57, 192), (56, 180)], 0.5), ('rp.d', [(82, 176), (86.4, 185), (84, 194), (77, 197.6), (72.4, 191), (73, 180)], 0.7), ('rp', [(60.6, 182), (57.4, 188), (60, 194.6), (66, 196.6), (71.4, 193), (72, 187), (68.4, 182)], 0)):
        f.form(n, tube(q, (1.6,) * len(q), cap=False), 'rope', k=0.8, lower=low, group=n, cast=((1, 1, 1.3),), cast_on=on)
        P = curve(q)
        for a, b in zip(P[2::5], P[4::5]):                    # its twist
            f.ink([(a[0] - 0.5, a[1] - 0.6), (b[0] + 0.5, b[1] + 0.6)], r[1], on=n, straight=True)
    for n, q, low in (('hdA', [(61, 183), (58, 168), (56.8, 161.6)], 0), ('hdB', [(68, 183), (71, 167), (72, 160.4)], 0.3)):
        f.form(n, tube(q, (2.0, 2.2, 2.9)), 'wood', k=0.9, lower=low, group=n, cast=((1, 1, 1.3), (1, 2, 0.7)), cast_on=on + ['rp', 'rp.c', 'rp.d'])
    for a, b in (((55, 165.4), (60.4, 164.4)), ((68.4, 163.6), (73.8, 164.4))):
        f.ink([a, b], RAMPS['ribbon'][2], on=['hdA', 'hdB'], straight=True)
    ov = on + ['hdA', 'hdB', 'rp', 'rp.c', 'rp.d']
    C.paw(f, 'fist', 1, (79.6, 171.8), 4, 0.68, SK0, ov, lower=0.2)
    G.recuff(f, 'armF', 0.35)
    C.paw(f, 'fist', -1, (50, 173.2), 2, 0.68, SK0, ov + ['fhand'])
    G.recuff(f, 'armN')


def arms(f, turn):
    SN_, SF_ = turn(*SN, 0), turn(*SF, 0)
    G.sleeve(f, 'armF', SF_, (94, 158.6), (80.4, 171.6), 1, 'coat', R, on=ON, lower=0.45, k=0.6, cuff=(3.4, 'linen'))
    G.sleeve(f, 'armN', SN_, (33.6, 159.4), (49.4, 173), -1, 'coat', R, on=ON, k=0.6, cuff=(3.4, 'linen'))
    C.shoulders(f, (SN_, SF_), 9)


BACK = [(46, 58), (42, 70), (41, 84), (40, 95), (41.4, 104), (45, 109.6), (45, 109.6), (48.6, 105), (54, 102.6), (64, 101), (74, 102.6), (79, 105), (83.4, 110), (83.4, 110), (87.4, 104), (88.2, 94), (87.4, 82), (86, 68), (82, 56), (72, 48), (56, 48)]
CAP = [(48, 86), (47.4, 95), (46.8, 101), (44.6, 107.4), (44.6, 107.4), (41.2, 101), (40, 92), (41, 78), (40.4, 68), (41.4, 57), (45.4, 48), (52, 42), (61, 39.4), (70, 39.8), (78.4, 43.4), (84.2, 50.4), (87.2, 60), (87.4, 72), (87.4, 84), (88, 93), (87, 101), (84, 107), (84, 107), (82, 99), (82, 88), (82.6, 78), (81.8, 70), (79, 61), (79, 61), (75, 57), (70, 60.4), (70, 60.4), (66, 55.6), (61, 60), (61, 60), (57.4, 55.6), (51.6, 61.6), (51.6, 61.6), (48.4, 70), (47.8, 78)]
LOCKS = (('a', [(63, 42), (77, 45), (85, 57), (84.4, 74), (86, 90), (83.8, 106.4)], (2.8, 4.6, 3.6, 2.6, 2.4, 0.2), (0.3, 0.12, 1.2)), ('a2', [(79, 52), (83.2, 64), (82.8, 78), (83.8, 90), (82.6, 100)], (0.4, 1.7, 1.7, 1.4, 0.2), (0.5, 0.2, 1.0)), ('b', [(62, 42), (72, 45), (78, 52), (78.6, 61)], (3, 4.4, 3.4, 0.3), (0.45, 0.2, 1.0)),
         ('c', [(61, 42), (66, 47), (70.6, 52), (69.8, 60.2)], (3, 4.4, 3.4, 0.3), (0.45, 0.2, 1.2)), ('d', [(60, 42), (60, 48), (62.4, 53), (61, 60)], (3, 4.4, 3.4, 0.3), (0.45, 0.2, 1.3)), ('e', [(59, 42), (52.4, 46), (51.4, 53), (52, 61.4)], (3, 4.4, 3.4, 0.3), (0.45, 0.2, 1.3)),
         ('g', [(59, 42), (46.4, 47), (42.6, 60), (43.8, 76), (42.4, 92), (44.8, 107)], (2.8, 4.6, 3.8, 2.8, 2.6, 0.2), (0.3, 0.12, 1.4)), ('g2', [(50, 52), (46.4, 64), (46.8, 78), (45.6, 90), (46.8, 100)], (0.4, 1.8, 1.8, 1.5, 0.2), (0.45, 0.2, 1.1)))


def head(f, face):
    f.form('nape', spline(BACK), 'hair', k=0.3, lower=0.9, group='hair', cast=((0, 1, 1.2), (1, 2, 0.6)), cast_on=['torso', 'colN', 'colF', 'lapN', 'lapF', 'armN', 'armF', 'neck'])


def bow(f):
    """the blue ribbon goes over her hair; its bow is on the near side"""
    f.form('band', tube([(83.6, 52), (74, 44.6), (62, 43), (50, 46.4), (43, 55)], (1.6, 1.8, 1.8, 1.8, 1.5), cap=False), 'ribbon', k=0.7, clip=['fr', 'ka', 'kb', 'kc', 'kd', 'ke', 'kg'], cast=((0, 1, 1.0),), cast_on=['fr'])
    for n, q, low in (('bw0', [(47, 48), (41, 41), (35, 41.6), (34.6, 48), (39.4, 52)], -0.2), ('bw1', [(47, 48), (47, 39.4), (52, 34.6), (57, 38), (54.4, 45)], 0.1), ('bw2', [(46, 49), (41, 54), (38, 61), (42.6, 61.6), (47, 53)], 0.4)):
        f.form(n, spline([(47, 48)] + q), 'ribbon', k=0.6, lower=low, group=n, cast=((1, 1, 1.3),), cast_on=['fr', 'kg', 'ke', 'band', 'bw0'])
    f.creases('bw0', [([(46, 48), (41, 46), (37, 46)], (0.4, 1.2, 0), 1.2)])
    f.creases('bw1', [([(47.6, 47), (50, 42), (53, 39)], (0.4, 1.2, 0), 1.2)])
    f.form('bw.k', oval((47, 48.4), 2.5, 2.6), 'ribbon', k=0.9, lower=-0.3, group='bwk', cast=((1, 1, 1.2),), cast_on=['bw0', 'bw1', 'bw2', 'fr', 'kg', 'ke'])


def build(face='neutral', wear='day', ribbon=False):
    """wear 'bow', or ribbon: with the blue ribbon in her hair, from when Agnes has tied it (chapter 12)"""
    ribbon = ribbon or wear == 'bow'
    f = C.start(RAMPS, MID, INNER, GAIN, STANCE)
    f.cloth, f.matt = 'soft', {'coat': (0.9, 0.4), 'red': (1.0, 0.5), 'hair': (1.6, 0.6)}
    C.pose(f, face, 1, 20, 0.8)
    turn = f.chest(TORSO, 9, 12.0)
    body(f)
    f.build = None
    arms(f, turn)
    rope(f, turn)
    C.face(f, H, face, PAL, RAMPS['skin'], (0, DY), 9, 1.0, before=lambda g: head(g, face), on=['colN', 'colF'], keep=('neck', 'colN', 'colF', 'lapN', 'lapF', 'dress', 'crew'))
    on = ['face', 'earN', 'nape', 'browN', 'browF']
    f.mass('fr', CAP, on=on + ['torso', 'colN', 'colF', 'lapN', 'lapF', 'armN', 'armF'])
    for n, p, w, li in LOCKS:
        f.lock('k' + n, p, w, 'hair', light=li, group='hair', cast=((1, 1, 1.1), (1, 2, 0.6)), cast_on=on + ['fr'] + ['k' + q[0] for q in LOCKS])
    if ribbon:
        bow(f)
    return C.done(f)


MEASURES = 'see bust_kids.py, nine'
if __name__ == '__main__':
    C.cli(globals())
