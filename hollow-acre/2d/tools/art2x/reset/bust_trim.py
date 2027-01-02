#!/usr/bin/env python3
"""bust_trim.py: WHAT HOLDS THE EIGHT TURNED MEN TOGETHER, drawn once: the ear, the neck under the jaw, hair ends, a scarf, six moods well apart.
bust_gent.py asks for them where a man's H says so (typed=True, brows=BROWS); bust_hands.py has the hands."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_men import CH, CW, oval, spline, tube  # noqa: E402,F401

# the near ear, typed: the rim turns over at the top and runs down behind, inside it the dark hollow, the small knob before it, the lobe. 4 light, 1 dark
EAR = '''...3333..
..344443.
.34443333
.34332333
334321223
334211123
334211123
334311123
.34431233
.34432333
..3443333
..3344333
...344333
...34443.
....333..'''.split('\n')

# how the brow moves (px down at its inner end, middle, outer end; how far the inner end goes to the nose). Six moods, no two alike:
BROWS = {'neutral': (0, 0, 0, 0), 'warm': (-1.4, -2.0, 0.2, 0), 'laughing': (-2.6, -3.6, -0.6, -0.4), 'worried': (-4.4, 0.6, 4.8, 2.4), 'afraid': (-5.6, -4.2, -0.4, 1.0), 'cold': (4.0, 1.4, -1.8, 1.8)}
SHAVEN = dict(
    warm="""-2 m--------------m
            -1 mm------------mm
             0 -mmttttttttttmm-
             1 --mmttttttttmm--
             2 ---mmmmmmmmmm---
             3 -----LLLLLL-----""",
    laughing="""-2 mm------------mm
                -1 -mmmmmmmmmmmmmm-
                 0 -mttttttttttttm-
                 1 -mmttttttttttmm-
                 2 --muuuuuuuuuum--
                 3 --mmuggggggumm--
                 4 ----mmmmmmmm----
                 5 -----LLLLLL-----""",
    worried="""-1 -----mmmmmm-----
                0 ---mmm----mmm---
                1 --mm--------mm--
                2 --m--LLLLLL--m--
                3 -----llllll-----""",
    afraid="""-2 -----mmmmmm-----
               -1 ---mmuuuuuumm---
                0 ---muuuuuuuum---
                1 ---muuuuuuuum---
                2 ---mmuggggumm---
                3 ----mmmmmmmm----
                4 -----LLLLLL-----""",
    cold="""0 ---mmmmmmmmmm---
             1 -mmm--------mmm-
             2 -m--LLLLLLLL--m-
             4 -----llllll-----""")
BEARDED = dict(
    neutral="""1 ---mmmmmmmm---
               2 ---LLLLLLLL---
               3 ----llllll----""",
    warm="""0 mm----------mm
            1 -mmttttttttmm-
            2 -mmttttttttmm-
            3 ---mmmmmmmm---
            4 ----LLLLLL----""",
    laughing="""0 mmmmmmmmmmmmmm
                1 -mttttttttttm-
                2 -mttttttttttm-
                3 -muuuuuuuuuum-
                4 --mmuggggumm--
                5 ---mmmmmmmm---
                6 ----LLLLLL----""",
    worried="""1 ----mmmmmm----
               2 --mmm----mmm--
               3 -mm-LLLLLL-mm-
               4 -----llll-----""",
    afraid="""1 ---mmmmmmmm---
              2 --muuuuuuuum--
              3 --muuuuuuuum--
              4 --mmuggggumm--
              5 ---mmmmmmmm---
              6 ----LLLLLL----""",
    cold="""1 --mmmmmmmmmm--
            2 mmm--------mmm
            3 ----LLLLLL----""")
CHILD = dict(
    warm="""-1 m--------m
             0 mmttttttmm
             1 -mmttttmm-
             2 ---mmmm---
             3 ----LL----""",
    laughing="""-1 mmmmmmmmmm
                 0 -mttttttm-
                 1 -muuuuuum-
                 2 --mggggm--
                 3 ---mmmm---""",
    worried="""0 ---mmmm---
               1 -mm----mm-
               2 -m-LLLL-m-""",
    afraid="""-1 ---mmmm---
               0 --muuuum--
               1 --muuuum--
               2 ---mmmm---
               3 ----LL----""",
    cold="""0 --mmmmmm--
            1 mmm----mmm
            2 ---LLLL---""")
GRAVE = """0 --mmmmmmmmmmmm--
           1 ----LLLLLLLL----
           2 ------llll------"""


def mouths(G, name, kind, base):
    """a man's own mouth at rest, the five others well apart"""
    G.MOUTHS[name] = dict(G.MOUTHS[base], **{'shaven': SHAVEN, 'bearded': BEARDED, 'child': CHILD}[kind])


def look(txt, n):
    """the iris goes n columns aside in a typed eye"""
    out = []
    for ln in txt.strip().split('\n'):
        y, r = ln.split()
        i = [k for k, c in enumerate(r) if c in 'ijJkW']
        if i and len(i) == i[-1] - i[0] + 1:
            a, b = i[0], i[-1] + 1
            m = min(n, sum(c in 'wq' for c in r[b:])) if n > 0 else -min(-n, sum(c in 'wq' for c in r[:a]))
            if m > 0:
                r = r[:a] + r[b:b + m] + r[a:b] + r[b + m:]
            elif m < 0:
                r = r[:a + m] + r[a:b] + r[a + m:a] + r[b:]
        out.append(y + ' ' + r)
    return '\n'.join(out)


def ear(f, H, name=None):
    """the near ear: EAR in his skin's cooler tones, a line round it but none where it grows out of the cheek"""
    sd = 1 if f.head_deg > 0 else -1
    X = (lambda x: x) if sd > 0 else (lambda x: 128 - x)
    dx = sd * H.get('earin', 2.4)
    n = name or ('earN' if sd > 0 else 'earF')
    xs, ys = [p[0] for p in H['ear']], [p[1] for p in H['ear']]
    cx, cy = f._o([(X((min(xs) + max(xs)) / 2 - 0.6) + dx, (min(ys) + max(ys)) / 2)])[0]
    rows = EAR if not H.get('smallear') else [r for i, r in enumerate(EAR) if i not in (4, 9)]
    m, t = np.zeros((CH, CW), bool), np.zeros((CH, CW))
    y0, x0 = int(round(cy - len(rows) / 2)), int(round(cx - 4.5))
    k = math.tan(math.radians(f.lean))
    for j, r in enumerate(rows):
        for i, c in enumerate(r if sd > 0 else r[::-1]):
            if c != '.':
                y, x = y0 + j, x0 + i - int(round((j - 7) * k))
                m[y, x], t[y, x] = True, int(c) + (0 if sd > 0 else -0.7 * (c != '4'))
    f._put(n, m, 'skin', t, 'face', ((sd, 0, 0.8), (0, 1, 0.9)), ['face', 'hNear', 'hBack', 'neck', 'neck2', 'beard'], 0.15, f.inner.get('skin'))
    return m


def jaw(f, names=('neck', 'neck2'), deep=2.0, over=0.5, reach=10.0):
    """the shade under the jaw: the neck goes back under the chin, darkest where it meets it"""
    q = f.where(list(names))
    up = f.where(['face', 'earN', 'earF', 'earO', 'beard', 'chin2'])
    d = np.full((CH, CW), 99.0)
    run = np.full(CW, 99.0)
    for y in range(CH):
        run = np.where(up[y], 0.0, run + 1.0)
        d[y] = run
    f.val[q] -= (over + deep * np.clip(1 - d / reach, 0, 1))[q]


def ends(f, mat, rows, on=(), prefix='e', lower=0.0, light=None, inner=None):
    """single flying ends and short strands: (points, half width at the root)"""
    for i, (p, w) in enumerate(rows):
        f.lock('%s%d' % (prefix, i), p, (w, w * 0.9, 0), mat, light=light, group='hair', lower=lower, cast=((1, 1, 0.8),), cast_on=list(on), inner=inner)


def scarf(f, c, k=1.0, on=(), tail=1, mat='scarf', long=34.0, fringe=True, end=None):
    """a woollen scarf wound twice: the lower turn hangs, the upper one comes from behind, falls across it and is drawn into the end that hangs down.
    What makes it cloth: ridges that run along each turn and gather where it is drawn in, no two of one length. c: the pit of his neck; tail: the side of the end"""
    P = lambda q: [(c[0] + tail * x * k, c[1] + y * k) for x, y in q]
    on, r = list(on), f.ramps[mat]                            # end: his own hanging end instead of the common one (a function that draws it)
    W = lambda w: [v * k for v in w]
    f.form('sBack', spline(P([(-22, -10), (0, -14), (21, -10), (25, 0), (18, 8), (-18, 8), (-26, 0)])), mat, k=0.3, lower=1.9)
    if end:
        end(f)
        fringe = False
    else:
        f.form('sTail', spline(P([(7, 14), (6, 28), (8.6, long), (9.4, long + 10), (9.4, long + 10), (18, long + 11), (26.6, long + 8), (26.6, long + 8), (25, long - 8), (23, 22), (19, 10)])), mat, k=0.5, cast=((1, 2, 1.4), (2, 4, 0.8)), cast_on=on)
        f.creases('sTail', [(P([(12, 14), (12.4, 30), (14.6, long + 9)]), W((2.2, 1.6, 0.6)), 1.4), (P([(17.4, 14), (19, 32), (20.6, long + 8)]), W((1.8, 1.7, 0.7)), 1.3), (P([(15, 18), (15.6, 32), (17.4, long + 8)]), W((0, 1.5, 1.2)), -1.0), (P([(9, 24), (9.8, 34), (11.4, long + 8)]), W((0, 1.2, 1.0)), -0.9)])
    if fringe:
        for i, l in enumerate((6, 8.6, 5.6, 8, 6.4, 7.6)):
            x = 11.4 + i * 2.8
            f.form('sTail.f%d' % i, tube(P([(x, long + 7), (x + 0.4, long + 10 + l)]), W((1.7, 1.2))), mat, k=0.8, lower=0.3, group='fr%d' % (i % 2), cast=((1, 1, 1.0),), cast_on=on)
    f.form('sLow', spline(P([(-26, 2), (-17, 9), (-4, 13), (10, 12), (21, 5), (27, 0), (30.4, 6), (27, 14.6), (17, 21), (4, 24.6), (-9, 24.4), (-21, 20), (-29, 12.6), (-30, 5)])), mat, k=0.5, lower=0.2, cast=((1, 2, 1.5), (2, 4, 0.9)), cast_on=on + ['sTail'])
    f.creases('sLow', [(P([(-28, 7), (-18, 15.6), (-3, 19.4), (9, 18)]), W((1.0, 2.0, 1.4, 0)), 1.4), (P([(29, 6), (22, 13), (13, 17.4)]), W((1.6, 1.8, 0)), 1.3), (P([(-26, 13.4), (-14, 20.6), (0, 22.6)]), W((0, 1.6, 0)), 1.0), (P([(-24, 9), (-14, 15), (-2, 16.6)]), W((0, 1.8, 0)), -1.1), (P([(27, 11), (20, 17), (11, 20.6)]), W((0, 1.6, 0)), -0.8)])
    f.form('sUp', spline(P([(-24, -9), (-18, -1.6), (-7, 4), (4, 4.4), (14, 0.6), (21.6, -8), (26.4, -5), (26, 4), (20.6, 11.6), (15, 15.6), (8, 14.4), (-3, 14.6), (-15, 11.4), (-24.6, 5), (-28.4, -3)])), mat, k=0.5, cast=((0, 1, 1.6), (1, 3, 1.0)), cast_on=on + ['sLow', 'sTail'])
    f.creases('sUp', [(P([(-26.6, -4), (-15, 5), (-1, 9.4), (12, 12.6)]), W((0.9, 1.9, 1.7, 0.4)), 1.5), (P([(24.6, -3), (20, 5), (14, 12)]), W((1.4, 1.8, 0.6)), 1.3), (P([(-24, 2), (-12, 9.4), (0, 12)]), W((0, 1.6, 0)), 1.1),
                       (P([(-22, -3.6), (-11, 4), (3, 7)]), W((0, 2.0, 0)), -1.2), (P([(-20, 5.6), (-8, 10.4), (4, 12.4)]), W((0, 1.2, 0)), -0.8), (P([(22, -5), (17, 3), (9, 8)]), W((0, 1.7, 0)), -0.9)])
    # where it is drawn in: the hollow over the hanging end
    f.creases('sUp', [(P([(17, 14), (15, 9), (10, 5.6)]), W((2.0, 1.3, 0)), 1.2)])
