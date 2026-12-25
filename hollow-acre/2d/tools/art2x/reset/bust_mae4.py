#!/usr/bin/env python3
"""CAITLYN's bust (id mae), THE LIT FORMS of the pick (bust_sketch.sketch_a at the measured head): every form of the
drawing as a volume, lit from the upper left, set to its ramp's steps (bust_lit.py). Her own outlines, her own ramps;
nothing here is typed by eye yet: the hand pass comes after this (clusters cleaned, edges stepped, the features typed).

The forms, back to front:
  the back of her hair; the two far locks and the outer near lock (behind her shoulders)
  her body: torso, neck and both arms blown up as ONE form (a shoulder runs into its arm with no seam), with typed
    bumps: the collarbones, the pit between them, each breast its own soft round form
  her jeans and belt, then her charcoal top: cloth on the body's own surface, so it turns over each breast (a lit top
    on each, a soft curved shadow under each, the two meeting lower in the middle), with small folds from the armpit
  her near arm again, over the top (it throws a shadow on it)
  her face: an egg with a nose (a ridge and a ball), cheeks, lips, a chin, two shallow sockets; her chin's shadow falls
    on her neck
  the two near locks in front of her shoulder (shadows on shoulder and chest), then the two fringes (shadows on her
    forehead and cheek)
  flat for now: her eyes, brows and mouth, her glasses and their faint line on her cheeks

  python3 bust_mae4.py sheet <folder> [reference bust png ...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bust_sketch as S  # noqa: E402
import bust_lit as L  # noqa: E402
from bust_lit import mound, ridge, mix  # noqa: E402

CW, CH = 128, 200
X0, Y0, Z = S.VIEW_A
HAIR = ['#5a3a20', '#a27434', '#cfa458', '#ecd084', '#f9e7ae', '#fffbe6']
PINK = ['#6b2452', '#a93b7d', '#c94f90', '#dc5f9f', '#f590bb', '#ffcbdd']
RAMPS = {
    'skin': ['#a85a4a', '#d58d70', '#e9ae8e', '#f6c9a6', '#fde0bc', '#fff1dc'],
    'hair': HAIR,
    'pink': PINK,
    'melt': [mix(a, b, 0.5) for a, b in zip(HAIR, PINK)],
    'top': ['#121018', '#1b1924', '#2a2835', '#3b3949', '#4a4860', '#66647c'],
    'jeans': ['#2c4470', '#44649a', '#5a7fb0', '#7598c6', '#93b6da'],
    'belt': ['#4a3020', '#7d5836', '#8f6038', '#b08050'],
}
INNER = {'skin': '#a85a4a', 'hair': '#8a6026', 'pink': '#8a2c66', 'melt': '#8a4646', 'top': '#121018',
         'jeans': '#2c4470', 'belt': '#4a3020'}
FAMILY = {'pink': 'hair', 'melt': 'hair'}
KEY = '#ff00ff'
# each ribbon's wave of light: its length, and how far from the root its first crest lies (the cell's px along its flow
# line). The four ribbons of the crown have their crests at one height: the ring of light round her head
WAVES = {'NA': [(60.0, 15.0), (64.0, 19.0)], 'FA': [(64.0, 17.0), (60.0, 13.0)],
         'NB': [(50.0, 42.0), (52.0, 32.0)], 'N2': [(70.0, 22.0)], 'NC': [(58.0, 38.0)],
         'FB': [(56.0, 36.0), (56.0, 46.0)], 'FC': [(60.0, 42.0)]}


def T(pts):
    """the pose's px -> the cell's"""
    return [((x - X0) * Z, (y - Y0) * Z) for x, y in pts]


def build(features=True):
    P = S.Place(S.PIVOT, S.HEAD_AT, -8.0, S.HEAD_A)
    hs = S.HEAD_A * Z                   # one of the head's own px in the cell

    def H(pts, hang=1.0):               # the head's own px -> the cell's
        return T(P(pts, hang))

    def hp(p):
        return H([p])[0]
    t = S.POSE_A
    sc = L.Scene(CW, CH, RAMPS, INNER, FAMILY)

    def lock(name, cast=(), cast_on=None, lower=0):
        k = S.LOCKS[name]
        hang = k.get('hang', 'fall')
        sc.locks(name, [H(S.spline(k['pts']), hang)], [H(S.curve(sp), hang) for sp in k['spines']],
                 pink=k.get('tips'), cast=cast, cast_on=cast_on, lower=lower, waves=WAVES.get(name))

    # ---- behind her
    sc.add('back', [H(S.spline(S.HAIR_BACK), 'fall')], 'hair', k=0.5, thr=[-0.3, 0.1, 0.5], lower=2, cap=1)
    lock('FC', cast=[(1, 1, 1)], lower=1)
    lock('FB', cast=[(1, 1, 1)])
    lock('NC', cast=[(1, 1, 1)])
    # ---- her body, one form: torso, neck, both arms
    far, near = T(S.arm_of(t['far'])), T(S.arm_of(t['near']))
    torso = T(S.spline(t['torso']))
    bumps = [ridge(T(S.curve(q)), 2.4, 1.7, ends=0.18) for q in t['bones']]
    px, py = T([t['pit']])[0]
    bumps.append(mound((px, py), 3.8, 3.6, -1.9))
    for b in t['bust']:
        (cx, cy), = T([b['c']])
        bumps.append(mound((cx, cy), b['rx'] * Z, b['ry'] * Z, b['h'] * Z, ry2=b['ry2'] * Z, p=1.6))
    # her arms: a hint of the muscle's turn on each upper arm, the round of her shoulder, the bone of her near elbow
    an, af = t['near'], t['far']
    mid = lambda a, f: T([S.lerp(a['S'], a['E'], f)])[0]
    bumps += [mound(mid(an, 0.42), 5.4 * Z, 10.0 * Z, 1.5, rot=35.6), mound(mid(an, 0.02), 7.0 * Z, 7.0 * Z, 1.2),
              mound(mid(af, 0.4), 4.6 * Z, 10.0 * Z, 1.1, rot=-11.0), mound(mid(an, 1.04), 3.4 * Z, 3.4 * Z, 1.3)]
    sc.add('body', [far, torso, near], 'skin', k=0.5, bumps=bumps, cast=[(1, 1, 1)], cast_on=['back', 'FC', 'FB', 'NC'])
    sc.add('jeans', [T(S.spline(t['jeans']))], 'jeans', on='body', group='jeans', clip='body')
    sc.add('belt', [T(S.spline(t['belt']))], 'belt', on='body', group='belt', clip='body')
    # ---- her top: cloth on her body, small folds pulled from the armpit and to the waist
    folds = [ridge(T(S.curve(q)), 2.0, 1.5) for q in t['folds']]
    # two or three folds from the bust to the waist, and from each armpit: an ordinary top on a natural figure
    folds += [ridge(T(q), 1.9, h) for q, h in (([(41.0, 121.0), (46.0, 123.6), (51.0, 123.6)], 1.3),
                                               ([(92.0, 119.0), (87.6, 122.0), (83.0, 122.4)], 1.2),
                                               ([(52.0, 138.0), (50.6, 147.0), (49.6, 157.0)], 1.4),
                                               ([(63.0, 140.0), (64.6, 150.0), (65.0, 160.0)], 1.2),
                                               ([(79.0, 138.0), (80.6, 147.0), (81.0, 156.0)], 1.3))]
    tm = sc.add('top', [T(S.spline(t['top']))], 'top', on='body', bumps=folds, group='top', clip='body',
                thr=[-0.12, 0.34, 0.74, 0.90, 0.97])
    from scipy import ndimage
    sc.shade(ndimage.binary_dilation(tm, iterations=1) & ~tm, 1, on=['body'])
    sc.add('near', [near], 'skin', on='body', group='body', cast=[(1, 1, 3), (1, 2, 2), (2, 3, 1)], cast_on=['top', 'jeans', 'belt'])
    # the darks inside the forms: her armpits, the crease of her near elbow
    pm = lambda q: L.mask_of([T(q)], CW, CH, 1)
    sc.shade(pm([(37.6, 110.0), (41.6, 113.0), (42.0, 122.0), (39.6, 126.0), (37.6, 118.0)]), 2, on=['body', 'top', 'near'])
    sc.shade(pm([(92.6, 106.0), (96.4, 109.0), (95.0, 118.0), (92.0, 120.0), (91.6, 112.0)]), 2, on=['body', 'top'])
    sc.shade(pm([(16.4, 139.4), (20.6, 140.4), (21.2, 142.8), (17.0, 143.6)]), 2, on=['near', 'body'])
    # ---- her face
    fb = [ridge([hp((43.6, 46.0)), hp((44.2, 50.0)), hp((44.9, 53.6))], 2.2 * hs, 1.3 * hs, ends=0.12),      # the bridge
          mound(hp((45.0, 54.0)), 2.6 * hs, 2.2 * hs, 1.7 * hs, rot=-8),                                   # the ball
          mound(hp((30.6, 56.0)), 7.6 * hs, 6.0 * hs, 0.8 * hs, rot=-8),                                   # her near cheek
          mound(hp((45.0, 61.8)), 5.2 * hs, 2.8 * hs, 0.7 * hs, rot=-8),                                   # her lips
          mound(hp((45.4, 66.6)), 4.4 * hs, 3.0 * hs, 1.0 * hs, rot=-8)]                                   # her chin
    sc.add('face', [H(S.spline(S.FACE))], 'skin', k=0.34, bumps=fb, group='face',
           cast=[(1, 3, 3), (2, 6, 2), (3, 9, 1)], cast_on=['body', 'back', 'FB', 'FC'])
    # her nose, one can find it: the lit edge of its bridge, the light on its ball, the small shade under its tip
    one = lambda q: L.mask_of([H(q)], CW, CH, 1)
    sc.shade(one(S.spline([(42.8, 46.6), (43.4, 50.0), (44.0, 53.4), (45.0, 53.0), (44.4, 49.6), (43.8, 46.4)])), -1, on=['face'])
    sc.shade(one(S.spline([(45.4, 48.0), (46.2, 51.0), (47.2, 54.4), (46.0, 54.8), (45.2, 51.0)])), 1, on=['face'])
    sc.shade(one(S.spline([(43.0, 55.2), (45.2, 56.2), (47.8, 55.4), (46.8, 57.4), (44.2, 57.4)])), 2, on=['face'])
    # and the soft shade under her lower lip
    sc.shade(one(S.spline([(42.6, 64.8), (45.0, 65.5), (47.6, 64.7), (45.1, 66.3)])), 1, on=['face'])
    # ---- in front of her shoulder, then over her forehead
    lock('N2', cast=[(1, 1, 3), (2, 2, 2), (3, 3, 1)], cast_on=['body', 'top', 'face'])
    lock('NB', cast=[(1, 1, 3), (2, 2, 2), (3, 4, 1)], cast_on=['body', 'top', 'near', 'face', 'N2', 'NC'])
    # three or four deep darks between the locks and under her jaw
    hm = lambda q: L.mask_of([H(q, 'fall')], CW, CH, 1)
    sc.shade(hm(S.spline([(24.0, 62.0), (30.0, 64.0), (33.0, 72.0), (32.0, 82.0), (28.0, 84.0), (25.0, 74.0)])), 2, on=['back', 'N2', 'NB'])
    sc.shade(hm(S.spline([(58.0, 60.0), (62.0, 58.0), (65.0, 70.0), (66.0, 82.0), (62.0, 84.0), (60.0, 72.0)])), 2, on=['back', 'FB', 'FC'])
    sc.shade(hm(S.spline([(13.0, 44.0), (17.0, 47.0), (16.0, 57.0), (12.6, 60.0), (11.0, 52.0)])), 1, on=['NB', 'NC'])
    sc.shade(hm(S.spline([(33.0, 67.0), (41.0, 71.4), (45.0, 74.4), (40.0, 77.0), (34.0, 74.0), (30.6, 70.0)])), 1, on=['body'])
    lock('FA', cast=[(0, 2, 1), (-1, 1, 1)], cast_on=['face', 'FB', 'FC'])
    lock('NA', cast=[(1, 2, 1)], cast_on=['face', 'NB'])
    sc.clean()
    if features:
        flat(sc, P)
    return sc


# ======================================================================================================================
# THE HAND PASS: typed over the lit forms, one row a line: 'y x0 letters' ('-' leaves a pixel as it is). Her head is
# tilted eight degrees, so her eye line, her glasses and her mouth climb one pixel in seven to the right
# ======================================================================================================================
SK = RAMPS['skin']
LET = {'k': S.FRAME, 'l': '#241014', 'W': '#f8f9f4', 'w': '#d3dcd6', 'i': '#22403a', 'j': '#5a8f80', 'e': '#9ad2b8',
       'n': '#7a4a26', 'N': '#a06c3c', 'p': '#8a3040', 'f': '#c8606a', 'x': '#e08c88', 'X': '#f2b0a6', 'c': '#b77a62',
       'q': '#f2b3a2', '0': SK[0], '1': SK[1], '2': SK[2], '3': SK[3], '4': SK[4], '5': SK[5],
       'A': HAIR[0], 'B': HAIR[1], 'C': HAIR[2], 'D': HAIR[3], 'E': HAIR[4]}
GLASSES = """
72 52 kkkkk                | the near frame: its top bar two pixels, climbing
73 51 kkkkkk
71 57 kkkkkkk
72 57 kkkkkkk
70 64 kkkkk
71 64 kkkkkk
74 51 k
75 51 k
76 51 k
77 51 k
78 51 k
79 52 k
80 52 k
81 52 k
82 52 k
83 52 k
84 53 kkkkkk               | its lower rim, one pixel
83 59 kkkkkkk
82 66 kkkk
72 69 k
73 69 k
74 69 k
75 69 k
76 69 k
77 70 k
78 70 k
79 70 k
80 70 k
81 70 k
72 70 k                    | the bridge: a low arch
71 71 kkk
72 74 k
69 75 kkkkkk               | the far frame
70 75 kkkkkk
68 81 kkkkkk
69 81 kkkkkk
71 75 k
72 75 k
73 75 k
74 75 k
75 75 k
76 76 k
77 76 k
78 76 k
79 76 k
80 76 k
81 77 kkkkkk
80 83 kkkkkk
70 87 k
71 87 k
72 87 k
73 87 k
74 87 k
75 88 k
76 88 k
77 88 k
78 88 k
79 88 k
"""
FACE_HAND = """
70 52 nn                   | her near brow: one pixel of skin over the frame's bar, heavier toward her nose
69 54 nnn
68 56 nnnnnnnnnnn
67 58 nnnnnnnnn
66 75 nnnn                 | her far brow
65 77 nnnnnnnn
64 79 nnnnn
66 85 nN
74 58 ccccc                | the crease over her near lid
75 55 lllll                | her near eye: a heavy upper lash, darkest at the outer corner, lifting past it
76 53 llllllllllllll
75 52 l
74 51 l
77 53 llWWjiikiijWWc
78 54 lWWiikkiijWWq
79 55 WwjikkijeWw
80 56 wwjeejwww
81 58 cccccc
71 79 ccc                  | her far eye
72 80 lllll
73 77 lllllllll
72 86 l
74 76 cWjWkijWWl
75 76 WWikkijWw
76 76 wWjikijw
77 77 wwejjw
78 78 cccc
80 73 55                   | her nose: a light on its tip
79 73 5
81 75 2
82 72 2112                 | and one small shadow under it
83 73 22
88 71 f                    | her mouth: under her nose on the face's own axis, closed, a soft smile
88 72 fff
87 75 ffff
89 71 ppppp
88 75 pppp
87 79 p
88 70 p
90 72 xXxx
89 76 xxx
91 73 2222
86 56 qqqqq                | a little warmth on her cheeks
87 57 qqqqq
84 82 qqq
"""
# a few strands loose over her shoulders: each a line of light hair with its dark under it
STRANDS = [[(43.0, 124.0), (40.0, 129.0), (38.0, 135.0), (38.6, 141.0)], [(46.0, 131.0), (44.0, 137.0), (44.6, 143.0)],
           [(100.0, 103.0), (103.0, 108.0), (105.0, 114.0), (104.4, 120.0)]]


def poke(sc, text):
    for ln in text.strip('\n').split('\n'):
        ln = ln.split('|')[0].strip()
        if not ln:
            continue
        y, x0, row = ln.split()
        y, x0 = int(y), int(x0)
        for i, ch in enumerate(row):
            if ch != '-':
                sc.over[y, x0 + i] = L.rgb(LET[ch])
                sc.over_on[y, x0 + i] = True


def flat(sc, P):
    """THE HAND PASS (the name is the first stage's): her glasses, her eyes, brows, nose and mouth typed; the faint line
    her glasses throw on her cheeks; a few loose strands"""
    for q in STRANDS:
        m = Image.new('1', (CW, CH), 0)
        ImageDraw.Draw(m).line(q, fill=1, width=1)
        m = np.array(m, dtype=bool)
        sc.paint(L.shift(m, 1, 1) & (sc.mat == sc.mats.index('skin')), SK[2])
        sc.paint(m, HAIR[3])
    before = sc.over_on.copy()
    poke(sc, GLASSES)
    gon = sc.over_on & ~before
    sc.shade(L.shift(gon, 0, 1) & ~gon, 1, on=['face'])
    poke(sc, FACE_HAND)


def sheet(out, refs=()):
    os.makedirs(out, exist_ok=True)
    sc = build()
    im = sc.render()
    im.save(os.path.join(out, 'lit_1x.png'))
    im.resize((CW * 4, CH * 4), Image.NEAREST).save(os.path.join(out, 'lit_4x.png'))
    names = ['lit_1x.png', 'lit_4x.png']
    if refs:
        tiles = [im.resize((CW * 4, CH * 4), Image.NEAREST)]
        for p in refs:
            r = Image.open(p).convert('RGBA')
            r = r.crop(r.getbbox())
            g = Image.new('RGBA', r.size, L.GROUND)
            g.alpha_composite(r)
            tiles.append(g.convert('RGB').resize((r.width * 4, r.height * 4), Image.NEAREST))
        Hh = max(x.height for x in tiles)
        sh = Image.new('RGB', (sum(x.width for x in tiles) + 16 * (len(tiles) + 1), Hh + 32), L.GROUND)
        x = 16
        for tl in tiles:
            sh.paste(tl, (x, 16 + Hh - tl.height))
            x += tl.width + 16
        sh.save(os.path.join(out, 'lit_beside_refs.png'))
        names.append('lit_beside_refs.png')
    print('wrote', out, names)


def rgba():
    """the bust as the game gets it: the ground clear"""
    sc = build()
    a = np.array(sc.render().convert('RGBA'))
    a[(sc.owner < 0) & ~sc.over_on, 3] = 0
    return a


def judge(out):
    """the critic's folder, made to be read cold: no labels, no names; today's portrait goes in unnamed (piece_x). The
    talk box on the game's own frames (kept beside the folder): by day under half of that scene's light, and at night
    on the same frame under the moon grade"""
    import bust as B
    import bust_f as BF
    os.makedirs(out, exist_ok=True)
    a = rgba()
    save = lambda im, n: im.save(os.path.join(out, n))
    dark = (16, 18, 30, 255)
    for k in (1, 3):
        save(B.row([B.up(a, k, B.SHEET)], ['']), 'bust_%dx.png' % k)
        save(B.row([B.up(B.moonlit(a), k, dark)], [''], ground=dark), 'bust_night_%dx.png' % k)
        save(B.row([B.up(B.today('mae', 'neutral'), k, B.SHEET)], ['']), 'piece_x_%dx.png' % k)
    save(B.row([B.up(a[28:128, 26:110], 6, B.SHEET)], ['']), 'face_6x.png')
    save(B.row([B.up(B.grey(a), 3, B.SHEET)], ['']), 'bust_grey_3x.png')
    src = os.path.join(os.path.dirname(os.path.abspath(out)), B.STILLS)
    for n, (still, v) in sorted(B.stills(src).items()):
        dpr = v.get('dpr', 1)
        args = ([q * dpr for q in v['box']], v['su'] * dpr, BF.NAME['mae'], BF.CHAT_LINE['neutral'])
        kw = dict(fs=v.get('fs', 18), ns=v.get('ns', 15), pad=tuple(v.get('pad', (14, 12))))
        day = B.lit(a, tuple(v['light'])) if v.get('light') else a
        save(B.chat_box(still, *args, day, BF.CHAT_SCALE[n] * dpr, **kw), 'chat_%s_day.png' % n)
        moon = Image.fromarray(B.night(np.array(still.convert('RGBA'))))
        save(B.chat_box(moon, *args, B.moonlit(a), BF.CHAT_SCALE[n] * dpr, **kw), 'chat_%s_night.png' % n)
    print('wrote', out, sorted(os.listdir(out)))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'sheet':
        sheet(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) > 2 and sys.argv[1] == 'judge':
        judge(sys.argv[2])
    else:
        print(__doc__)
