#!/usr/bin/env python3
"""bust_kids.py: WHAT THE CHILDREN'S AND THE TEENAGERS' BUSTS SHARE. Never the grown-ups' columns, never the women's kit.

Measures (px in the 128 x 200 cell), from their own walking figures (how tall they stand beside a grown man: Tobias 37, Finn 39, Bram 46, Wes 52 of 52)
and from what a body is at that age (shoulders to head: 1.4 at nine, 1.6 at twelve, 1.75 at sixteen, 1.8 at seventeen, 2.0 grown):

                                     nine      twelve    sixteen (girl)  seventeen (boy)   grown man
  chin to the top of the hair        61 to 68  67        63              71                68
  face at the eyes, skin             37 to 39  35        34              35                33 to 36.5
  eye row above the chin             21 to 23  25        25              28                32 to 34
  the nearer eye, w x h              11 x 8    11 x 7    11 x 7          11 x 6            8 to 12 x 4 to 6
  nose, bridge to base               4.5 to 6.5  9       8.5             15                20
  neck, width                        12 to 12.5  16      13; in a roll   18                14 to 21
  shoulders, deltoid to deltoid      54 to 58  64        62              81                96
  all of them, 40 below the chin     74 to 79  87        76              92                not measured
  sleeve, upper arm                  14 to 16  16        15              19                22 to 25
  top of the hair (cap) in the cell  44 to 56  36        33              15                9 to 20
Nine: round cheeks, the widest place low, a button nose, no jaw. Twelve: the face has grown longer, the nose has a bridge, the cheeks are going.
Sixteen, seventeen: a jaw and a chin of their own, a grown nose, a smooth skin, a neck; the shoulders are still narrow, the wrists thin.
Every head sits on a neck that is seen, with the jaw's shadow on it, and every collar goes round that neck.
"""
import math
import os
import sys

import numpy as np
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_face as F  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_fists as K  # noqa: E402
import bust_hands as N  # noqa: E402
import bust_lit as L  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_face import both, mir  # noqa: E402,F401
from bust_men import CH, CW, oval, spline, tube  # noqa: E402,F401

# ---- heads: typed with the chin on row 100 and the middle on column 64; f.at sets each on its own neck
NINE = dict(typed=True, brows=T.BROWS, smallear=True, chin=100, lid='child', gain=2.3, k=0.42, play=0.6,
            face=[(64, 52), (54, 53), (47.4, 58), (45.2, 67), (44.6, 77), (44.8, 85), (48, 92.6), (54.6, 98), (60.4, 100), (64, 100.2)],
            ear=[(47, 74), (44, 72.4), (41.2, 74), (40.6, 78), (41.8, 82.6), (44.2, 85.4), (47, 84.4)], earin=0.6, earjoin=True, contour=0.4,
            ey=77, ex=49, my=92, nose=dict(top=80, base=86, bridge=1.0, wing=2.8, ball=2.5, tip=0.2),
            brow=dict(pts=[(59.4, 67), (54, 65.6), (47.8, 67.6)], w=(0.9, 1.3, 0.3), mat='hair', light=None, lower=0.4),
            flush=[(45.6, 84), (51.6, 83), (56.6, 85.6), (55.6, 90.4), (48.4, 91)], mouths='nine')
TWELVE = dict(typed=True, brows=T.BROWS, smallear=True, chin=100, lid='twelve', gain=2.5, k=0.42, play=0.7,
              face=[(64, 49), (54, 50), (48, 55), (46.6, 65), (46.6, 75), (47.6, 83), (50.8, 90.4), (56, 96.4), (60.6, 99.4), (64, 100)],
              ear=[(47.6, 71.6), (44.6, 70), (41.8, 71.6), (41.2, 75.6), (42.4, 80.6), (44.8, 83.6), (47.6, 82.6)], earin=0.6, earjoin=True, contour=0.6,
              ey=74, ex=49, my=91, nose=dict(top=74, base=84.4, bridge=1.4, wing=3.5, ball=2.9, tip=0.5),
              brow=dict(pts=[(59.4, 64.6), (54, 63), (47.4, 65.4)], w=(1.0, 1.5, 0.3), mat='hair', light=None, lower=0.5),
              flush=[(47, 82), (52, 81), (57, 84), (55.4, 88), (49, 88)], mouths='twelve')
SIXTEEN = dict(typed=True, brows=T.BROWS, smallear=True, chin=100, lid='sixteen', gain=2.5, k=0.42, play=0.8,
               face=[(64, 46), (54, 47), (48.4, 52), (47, 61), (47, 71), (47.8, 80), (50.8, 88.6), (55.8, 95.4), (60.4, 99), (64, 99.8)],
               ear=[(47.6, 69), (44.6, 67.4), (41.8, 69), (41.2, 73), (42.4, 78), (44.8, 81), (47.6, 80)], earin=0.6, earjoin=True, contour=0.6,
               ey=72, ex=49, my=90, nose=dict(top=70, base=82.8, bridge=1.3, wing=3.4, ball=2.7, tip=0.6),
               brow=dict(pts=[(59.4, 62.4), (54, 60.8), (47.4, 63.4)], w=(1.0, 1.4, 0.3), mat='hair', light=None, lower=0.0),
               flush=[(47, 80), (52, 79), (57, 82), (55.4, 86), (49, 86)], mouths='sixteen')
SEVENTEEN = dict(typed=True, brows=T.BROWS, smallear=False, chin=100, lid='young', gain=2.7, k=0.42, play=0.9,
                 face=[(64, 43), (54, 44), (48, 49), (46.4, 59), (46.4, 70), (47.2, 79), (50, 87.8), (55.4, 95.6), (60.4, 99.6), (64, 100.2)],
                 ear=[(47.2, 66), (44.4, 64.2), (41.6, 65.6), (40.8, 69.6), (41.8, 75.4), (44.2, 79), (47, 78)], earin=0.6, earjoin=True, contour=0.9,
                 ey=70, ex=49, my=90, nose=dict(top=65, base=82.4, bridge=1.7, wing=4.0, ball=3.2, tip=1.0),
                 brow=dict(pts=[(59.4, 60.2), (54, 58.4), (46.8, 61.2)], w=(1.2, 1.8, 0.4), mat='hair', light=None, lower=1.0),
                 flush=[(47, 79), (52, 78), (57, 81), (55, 86), (49, 85)], mouths='seventeen')
G.EYES['twelve'] = dict(G.EYES['young'], neutral="""-4 ..2222222..
                                                    -3 ..bbbbbbb..
                                                    -2 .bbiiiiibb.
                                                    -1 bqwikkkiwqb
                                                     0 .wwikkkiww.
                                                     1 .wwjkkkjww.
                                                     2 .2wjJJJjw2.
                                                     3 ...22222...""", warm="""-4 ..2222222..
                                                    -3 ..bbbbbbb..
                                                    -2 .bbiiiiibb.
                                                    -1 bqwikkkiwqb
                                                     0 .wwikkkiww.
                                                     1 .22jJJJj22.
                                                     2 ..3333333..""", worried="""-4 .....222222
                                                    -3 ....bbbbbb.
                                                    -2 ..bbiiiibb.
                                                    -1 bqwikkkiwqb
                                                     0 .wwikkkiww.
                                                     1 .wwjkkkjww.
                                                     2 .2wjJJJjw2.
                                                     3 ...22222...""", afraid="""-5 ..2222222..
                                                    -4 ..bbbbbbb..
                                                    -3 .bbqqqqqbb.
                                                    -2 bbwwiiiwwbb
                                                    -1 bwwikkkiwwb
                                                     0 .wwikkkiww.
                                                     1 .wwwjJjwww.
                                                     2 ...11111...""")
G.EYES['sixteen'] = dict(G.EYES['young'], neutral="""-4 ..2222222..
                                                     -3 ..bbbbbbb..
                                                     -2 .bbbiiibbb.
                                                     -1 bbqikkkiqbb
                                                      0 .wwikkkiww.
                                                      1 .wwjkkkjww.
                                                      2 ..wjJJJjw..
                                                      3 ...22222...""", warm="""-4 ..2222222..
                                                     -3 ..bbbbbbb..
                                                     -2 .bbbiiibbb.
                                                     -1 bbqikkkiqbb
                                                      0 .wwjkkkjww.
                                                      1 .22jJJJj22.
                                                      2 ..3333333..""")
T.mouths(G, 'nine', 'child', 'child')
G.MOUTHS['nine'].update(neutral="""-1 m---------m
                                      0 -mmmmmmmmm-
                                      1 ---LLLLL---
                                      2 ----lll----""")
G.MOUTHS['twelve'] = dict(G.MOUTHS['child'], **dict(T.CHILD, neutral="""-1 m----------m
                                                                       0 -mmmmmmmmmm-
                                                                       1 ---LLLLLL---
                                                                       2 ----llll----""", warm="""-1 m----------m
                                                                       0 mmttttttttmm
                                                                       1 -mmttttttmm-
                                                                       2 ---mmmmmm---
                                                                       3 ----LLLL----""", laughing="""-2 m----------m
                                                                       -1 mmmmmmmmmmmm
                                                                       0 -mttttttttm-
                                                                       1 -muuuuuuuum-
                                                                       2 --muggggum--
                                                                       3 ---mmmmmm---
                                                                       4 ----LLLL----"""))
G.MOUTHS['sixteen'] = dict(G.MOUTHS['twelve'], neutral="""-1 m----------m
                                                          0 -mmmmmmmmmm-
                                                          1 ---LLLLLL---
                                                          2 -----ll-----""")
T.mouths(G, 'seventeen', 'shaven', 'soft')
G.MOUTHS['seventeen'].update(neutral="""-1 l------------m
                                        0 -mmmmmmmmmmmm-
                                        1 ----LLLLLL----
                                        2 -----llll-----""")

# ---- what every mood does to a child: brows well apart and never up in the hair, mouths half as big again, and the whole head and one shoulder move with them
KBROWS = {'neutral': (0, 0, 0, 0), 'warm': (-1.4, -2.0, 0.0, 0), 'laughing': (-2.4, -3.2, -0.6, -0.4), 'worried': (-3.6, 0.4, 4.4, 2.0), 'afraid': (-5.4, -3.4, 0.8, 1.6), 'cold': (3.8, 0.4, -2.0, 2.0)}
# lean (degrees more to the side he leans to anyway), how far one shoulder comes up and the other goes down (px), the head aside, the head down (px)
POSE = {'neutral': (0, 0, 0, 0), 'warm': (1.8, 1.0, 0, 0), 'laughing': (-3.6, -1.6, 0, -1), 'worried': (2.2, -2.0, 0, 2), 'afraid': (-2.4, 0.8, -2, 3), 'cold': (-3.4, 1.8, 0, 1)}
CROSS = """-4 .222.......
           -3 bbbbb......
           -2 .bbbbbbbb..
           -1 .wiibbbbbbb
            0 .wikkkiwbbb
            1 .wwikkkiww.
            2 ..wjJJJjw..
            3 ..3333333.."""
# seventeen: a grown boy's hard look, a pixel row more open than the men's
G.EYES['teen'] = dict(G.EYES['young'], cold="""-4 ..2222222..
                                               -3 .222222222.
                                               -2 bbbbbbbbbbb
                                               -1 bqqikkkiqqb
                                                0 .wwikkkiww.
                                                1 .wwjJJJjww.
                                                2 ..1111111..""")
for _k in ('child', 'twelve', 'sixteen'):
    G.EYES[_k] = dict(G.EYES[_k], cold=CROSS)
G.EYES['button'] = dict(G.EYES['child'], neutral="""-5 ...22222...
                                                     -4 ..bbbbbbb..
                                                     -3 .bbiiiiibb.
                                                     -2 .bqikkkiqb.
                                                     -1 .bwikkkiwb.
                                                      0 ..wikkkiw..
                                                      1 ..wjkkkjw..
                                                      2 ..2jJJJj2..
                                                      3 ...22222...""", warm="""-4 ...22222...
                                                     -3 ..bbbbbbb..
                                                     -2 .bbiiiiibb.
                                                     -1 .bqikkkiqb.
                                                      0 .bwikkkiwb.
                                                      1 ..2jJJJj2..
                                                      2 ..3333333..""")
G.EYES['quiet'] = dict(G.EYES['child'], neutral="""-5 ...222222..
                                                    -4 ..bbbbbbbb.
                                                    -3 .bbiiiiiibb
                                                    -2 bbbikkkiibb
                                                    -1 b.qwikkkiwb
                                                     0 ..wikkkiww.
                                                     1 ..wjkkkjww.
                                                     2 ..2jJJJjw2.
                                                     3 ...22222...""", warm="""-4 ...222222..
                                                    -3 ..bbbbbbbb.
                                                    -2 .bbiiiiiibb
                                                    -1 bbqikkkiwqb
                                                     0 b.wikkkiww.
                                                     1 ..2jJJJj22.
                                                     2 ..3333333..""")
G.EYES['sixteen'] = dict(G.EYES['sixteen'], neutral="""-5 ...22222...
                                                        -4 ..bbbbbbb..
                                                        -3 .bbiiiiibb.
                                                        -2 bbbikkkibbb
                                                        -1 bqwikkkiwqb
                                                         0 .wwikkkiww.
                                                         1 .wwjkkkjww.
                                                         2 ..wjJJJjw..
                                                         3 ...22222...""", warm="""-4 ..2222222..
                                                        -3 ..bbbbbbb..
                                                        -2 .bbiiiiibb.
                                                        -1 bqwikkkiwqb
                                                         0 .wwikkkiww.
                                                         1 .22jJJJj22.
                                                         2 ..3333333..""", worried=G.EYES['twelve']['worried'], afraid=G.EYES['twelve']['afraid'])
BIG = dict(laughing="""-2 mm----------mm
                       -1 mmmmmmmmmmmmmm
                        0 -mttttttttttm-
                        1 -mttttttttttm-
                        2 -mmuuuuuuuumm-
                        3 --mmuggggumm--
                        4 ----mmmmmm----""", worried="""-1 -----mmmm-----
                        0 ---mmttttmm---
                        1 --mmuuuuuumm--
                        2 -mmmmmmmmmmmm-
                        3 -m--LLLLLL--m-""", afraid="""-2 ----mmmmmm----
                       -1 ---mttttttm---
                        0 --mmuuuuuumm--
                        1 --muuuuuuuum--
                        2 -mmuuggggUumm-
                        3 -mmmggggggmmm-
                        4 ---mmmmmmmm---""".replace('U', 'u'), cold="""-1 ---mmmmmmm----
                        0 -mmmmmmmmmmm--
                        1 mm---------mm-
                        2 ---LLLLLLL----
                        3 ----lllll-----""")
WIDE = dict(laughing="""-2 mm------------mm
                        -1 mmmmmmmmmmmmmmmm
                         0 -mttttttttttttm-
                         1 -mttttttttttttm-
                         2 -mmuuuuuuuuuumm-
                         3 --mmuggggggumm--
                         4 ---mmmmmmmmmm---
                         5 -----LLLLLL-----""", worried="""-1 ------mmmm------
                         0 ----mmttttmm----
                         1 --mmmuuuuuummm--
                         2 -mmmmmmmmmmmmmm-
                         3 -m---LLLLLL---m-""", afraid="""-2 -----mmmmmm-----
                        -1 ---mmttttttmm---
                         0 ---muuuuuuuum---
                         1 --mmuuuuuuuumm--
                         2 --muuggggggum---
                         3 --mmggggggggmm--
                         4 ----mmmmmmmm----""", cold=BIG['cold'])
for _k, _v in (('nine', BIG), ('twelve', WIDE), ('sixteen', WIDE), ('seventeen', WIDE)):
    G.MOUTHS[_k] = dict(G.MOUTHS[_k], **_v)
G.MOUTHS['small9'] = dict(G.MOUTHS['nine'], neutral="""-1 --m-----m--
                                                        0 ---mmmmm---
                                                        1 ----LLL----
                                                        2 -----l-----""", warm="""-1 -m-------m-
                                                        0 -mmmmmmmmm-
                                                        1 --mtttttm--
                                                        2 ---mmmmm---
                                                        3 ----LLL----""")
G.MOUTHS['gap9'] = dict(G.MOUTHS['nine'], warm="""-1 m----------m
                                                   0 mmmmmmmmmmmm
                                                   1 -mttttuuttm-
                                                   2 --mmttttmm--
                                                   3 ----mmmm----""", laughing=BIG['laughing'].replace("0 -mttttttttttm-", "0 -mttttuuttttm-"))
G.MOUTHS['full9'] = dict(G.MOUTHS['nine'], neutral="""-1 -m-------m-
                                                       0 --mmmmmmm--
                                                       1 ---LLLLL---
                                                       2 ---LlllL---""")

# four children of nine and ten, four heads: Tobias long and narrow below with a turned-up nose, Finn broad with wide-set eyes, Ruth a heart with a small chin, Edwin a ball
_E = lambda dx, dy: [(x + dx, y + dy) for x, y in NINE['ear']]
TOBIAS9 = dict(NINE, brows=KBROWS, play=0.8, ey=77, ex=49, my=92, mouths='gap9', ear=_E(0.6, 0.6),
               face=[(64, 52), (54, 53), (47.8, 58), (46, 67), (45.8, 76), (46.8, 84), (50.4, 91.4), (56.4, 97.4), (61, 100), (64, 100.4)],
               nose=dict(top=79, base=85.6, bridge=1.0, wing=2.6, ball=2.5, tip=-0.5), brow=dict(NINE['brow'], pts=[(59, 67.4), (54, 66), (48.2, 68.4)], w=(1.0, 1.3, 0.3)))
FINN9 = dict(NINE, brows=KBROWS, play=0.8, ey=79, ex=48, my=93, mouths='nine', ear=_E(-1.6, 1.6), gain=1.9, contour=0.3,
             face=[(64, 53), (53.4, 54), (46.2, 59.6), (43.8, 68), (43.2, 78), (44, 86), (47.8, 93.2), (54.4, 98), (60, 99.8), (64, 100)],
             nose=dict(top=82, base=87.4, bridge=1.2, wing=3.4, ball=2.9, tip=0.0), brow=dict(NINE['brow'], pts=[(59, 69.6), (53.4, 68), (46.8, 70.2)], w=(1.0, 1.4, 0.4)),
             flush=[(45, 86), (51, 85), (56, 87.6), (55, 92.2), (48, 92.6)])
RUTH9 = dict(NINE, brows=KBROWS, play=0.75, ey=78, ex=48.8, my=92, mouths='small9', lid='quiet', contour=0.2,
             face=[(64, 53), (54, 54), (47, 59), (44.6, 67), (44, 76), (45, 84), (49, 91.6), (55.8, 97.2), (61, 99.4), (64, 99.8)],
             nose=dict(top=81.6, base=86, bridge=0.8, wing=2.2, ball=2.0, tip=0.0), brow=dict(NINE['brow'], pts=[(59, 68.8), (54, 67), (47.8, 68.8)], w=(0.7, 1.0, 0.3)))
EDWIN9 = dict(NINE, brows=KBROWS, play=0.75, ey=78, ex=49.6, my=93, mouths='full9', lid='button', contour=0.2, ear=_E(-2.0, 1.2),
              face=[(64, 52), (54, 53), (47, 58), (44, 67), (42.6, 76), (42.8, 84), (45.8, 91.4), (51.4, 96.6), (58, 99.6), (64, 100.4)],
              nose=dict(top=81.6, base=87.2, bridge=1.1, wing=3.2, ball=3.0, tip=0.1), brow=dict(NINE['brow'], pts=[(59, 69.6), (54.4, 68), (49, 69.8)], w=(1.0, 1.5, 0.5)),
              flush=[(44, 84), (50.6, 83), (56, 86), (55, 92), (47.4, 92)])
TWELVE.update(brows=KBROWS, ey=75, face=[(64, 50), (54, 51), (47.8, 56), (46.2, 65.4), (46, 75), (46.8, 83.4), (49.8, 90.6), (55.2, 96.2), (60.4, 99.2), (64, 100)],
              nose=dict(top=76, base=85, bridge=1.3, wing=3.2, ball=2.8, tip=0.2), brow=dict(TWELVE['brow'], pts=[(59.2, 66), (54, 64.4), (47.6, 66.6)]), ear=[(x, y + 1.4) for x, y in TWELVE['ear']])
SIXTEEN.update(brows=KBROWS, play=0.75, ey=75, my=91, face=[(64, 48), (54, 49), (47.8, 54), (46, 63), (45.6, 73), (46.4, 82), (49.8, 90), (55.6, 96), (60.6, 99), (64, 99.6)],
               nose=dict(top=76.4, base=85, bridge=1.1, wing=2.8, ball=2.5, tip=0.0), brow=dict(SIXTEEN['brow'], pts=[(59.2, 66), (54, 64.6), (47.6, 66.8)], w=(0.9, 1.3, 0.3)),
               ear=[(x, y + 3) for x, y in SIXTEEN['ear']], flush=[(46.4, 83), (52, 82), (57, 85), (55.4, 89.4), (48.4, 89.4)])
SEVENTEEN.update(lid='teen', brows=KBROWS, play=0.85, ey=72, my=91, nose=dict(top=69, base=84, bridge=1.5, wing=3.7, ball=3.0, tip=0.6), brow=dict(SEVENTEEN['brow'], pts=[(59.4, 62), (54, 60.4), (46.8, 63)]),
                 face=[(64, 45), (54, 46), (48, 51), (46.2, 61), (46, 71), (46.8, 80), (49.6, 88.4), (55, 95.6), (60.2, 99), (64, 99.8)], ear=[(x, y + 2) for x, y in SEVENTEEN['ear']])

BLACK = ['#0f0e13', '#1a1920', '#28272f', '#393843', '#50505d', '#717283']
LINEN = ['#6d6a76', '#9c99a4', '#c6c3c8', '#ebe6df', '#fffaf1']

# ---- skins: deepest, dark, half shade, the tone, light, shine
SKIN = dict(fair=['#7a4334', '#b06a50', '#d9977a', '#f0bb98', '#fbd6b3', '#fff0d4'], pink=['#82452f', '#b86f52', '#de9c7e', '#f3c1a0', '#fddcbc', '#fff2dc'],
            bronze=['#47251b', '#76452f', '#9a6342', '#b9845a', '#d1a176', '#e9c69c'], sun=['#6e3c2c', '#a9694c', '#cd8f6c', '#e7b28c', '#f7cfa5', '#ffe8c6'],
            brown=['#59321f', '#8f5b41', '#b57f5b', '#d09f76', '#e6bf94', '#f7dcb4'])
FLUSH = dict(fair=['#7a3a32', '#b45f4c', '#dd8a72', '#f2ab8e', '#fac6a4', '#ffe2c4'], pink=['#82403a', '#bd6650', '#e38f78', '#f5b095', '#fdcbad', '#ffe6cc'],
             bronze=['#47211b', '#7a3f2e', '#a05a40', '#bf7a56', '#d69770', '#ebbd94'], sun=['#6e342a', '#ad5f48', '#d28066', '#e9a284', '#f6bf9a', '#ffddba'],
             brown=['#59291f', '#93513d', '#ba7255', '#d48f6d', '#e7b089', '#f6d0aa'])


def pal(skin, iris, brow='#3a2318', lip=('#7a2f2a', '#c47a68', '#e09a86')):
    s = SKIN[skin]
    return dict({str(i): c for i, c in enumerate(s)}, b=brow, k='#17100e', i=iris[0], j=iris[1], J=iris[2], w='#eae9e2', W='#ffffff', q='#bcbcba', m=lip[0], l=lip[1], L=lip[2], t='#fbf6ea', u='#541d1e', g='#c4635a')


class Kid(G.Man):
    """the box of the men; what runs out of the picture below goes on below it, so its round is not cut off there (that made a ruled light patch on
    trousers and skirts), and no line is drawn along the picture's edge"""
    MORE = 60

    def form(self, name, polys, mat, k=1.0, group=None, cast=(), cast_on=None, lower=0.0, clip=None, inner=None, bumps=(), gain=None, body=None):
        q = [polys] if isinstance(polys[0][0], (int, float)) else polys
        q, b = [self._o(p) for p in q], [self._o(p) for p in body] if body else None
        if bumps or not any(y >= CH for p in (b or q) for x, y in p):
            return super().form(name, polys, mat, k, group, cast, cast_on, lower, clip, inner, bumps, gain, body)
        m = self.cover(q) >= 0.5
        if clip:
            m &= self.where(clip)
        H_ = CH + self.MORE
        mss = L.mask_of([[(x, y if y < CH else y + self.MORE + 20) for x, y in p] for p in (b or q)], CW, H_, 2)
        h = ndimage.gaussian_filter(k * L.inflate(mss, 2), 1.0)
        gy, gx = np.gradient(h)
        gx, gy = gx * 2, gy * 2
        v = (-gx * L.LIGHT[0] - gy * L.LIGHT[1] + L.LIGHT[2]) / np.sqrt(gx * gx + gy * gy + 1)
        w = mss.astype(float).reshape(H_, 2, CW, 2).sum((1, 3))
        v = (np.where(mss, v, 0).reshape(H_, 2, CW, 2).sum((1, 3)) / np.maximum(w, 1))
        bad = w == 0
        v = v[tuple(ndimage.distance_transform_edt(bad, return_distances=False, return_indices=True))][:CH]
        tone = self.mid[mat] + (gain or self.gain.get(mat, 4.0)) * (v - L.LIGHT[2])
        self._put(name, m, mat, tone, group, cast, cast_on, lower, inner)
        self.flat.append((q, mat))
        return m


# ---- clothes
def ruffle(f, on, a, b, d=0.95):
    """the light on a chest or a skirt stops along a ruled line from a to b (light side: up and left of it): folds that cross it break the line"""
    ax, ay = a
    bx, by = b
    n = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / n, (by - ay) / n
    nx, ny = uy, -ux                                         # towards the light
    P = lambda t, u, v: (ax + (bx - ax) * t + ux * u + nx * v, ay + (by - ay) * t + uy * u + ny * v)
    f.creases(on, [([P(0.08, -2, -1), P(0.2, 0, 2.4), P(0.34, 0, 5.4)], (1.9, 1.5, 0), d), ([P(0.3, 0, 1), P(0.44, 0, -2.4), P(0.62, 0, -5)], (1.7, 1.4, 0), -d),
                   ([P(0.6, -1, -0.6), P(0.72, 0, 2.0), P(0.88, 0, 4.6)], (1.7, 1.3, 0), d), ([P(0.8, 0, 0.8), P(0.92, 0, -1.8), P(1.04, 0, -3.6)], (1.4, 1.2, 0), -d)])


def bands(f, on, rows, mat, x=(24, 104), bow=3.0):
    """stripes knitted into a jersey's front: each goes round him, lower in the middle; rows: (y at the side, how high)"""
    for y, h in rows:
        n = 12
        a = [(x[0] + (x[1] - x[0]) * i / n, y + bow * math.sin(math.pi * i / n)) for i in range(n + 1)]
        f.dye(on, a + [(q, v + h) for q, v in a[::-1]], mat)


def rings(f, name, m, ts, w, mat, r=11.0):
    """the same stripes round a sleeve: ts: where along upper arm (0 to 1) and forearm (1 to 2)"""
    S, E, W, u1, u2, n1, n2 = (np.array(m[k], float) for k in ('S', 'E', 'W', 'u1', 'u2', 'n1', 'n2'))
    keep = (f.build, f.slope, f.sway, f.lean, f.at)
    f.build, f.slope, f.sway, f.lean, f.at = None, 0.0, 0.0, 0.0, (0.0, 0.0)
    for t in ts:
        c, u, n = (S + (E - S) * t, u1, n1) if t < 1 else (E + (W - E) * (t - 1), u2, n2)
        q = [c + n * r * s + u * (w / 2 - 1.6 * (1 - s * s) * 1.0) for s in np.linspace(-1, 1, 9)]
        p = [c + n * r * s + u * (-w / 2 - 1.6 * (1 - s * s) * 1.0) for s in np.linspace(1, -1, 9)]
        f.dye(name, [tuple(v) for v in q + p], mat)
    f.build, f.slope, f.sway, f.lean, f.at = keep


def check(f, on, down, across, d=1.1, w=0.9):
    """a plaid: soft darker lines both ways, darkest where they cross"""
    for q in list(down) + list(across):
        f.wedge(on, q, (w,) * len(q), d)


def raised(f, name, S, E, W, side, mat, r, on, lower=0.0, k=0.6):
    """an arm whose hand is up beside him: down to a pointed elbow, up again to the wrist; between the two the crook is open"""
    S, E, W = (np.array(p, float) for p in (S, E, W))
    a, b = E - S, W - E
    u1, u2 = a / np.hypot(*a), b / np.hypot(*b)
    n1, n2 = np.array((-u1[1], u1[0])) * (1 if -u1[1] * side > 0 else -1), np.array((-u2[1], u2[0])) * (1 if -u2[1] * side > 0 else -1)
    c = dict(cast=((-side, 1, 1.0), (-side, 3, 0.6)), cast_on=list(on))
    tip = E + u1 * r[2] * 0.62 + n2 * r[2] * 0.42            # the bone under the cloth
    f.form(name, [tube([tuple(S - u1 * 1.0), tuple(S + a * 0.5), tuple(E - u1 * 1.0)], (r[0], r[1], r[2] * 0.94))], mat, k=k, lower=lower + 0.35, group=name, **c)
    fore = spline([tuple(W + n2 * r[4]), tuple(E + b * 0.5 + n2 * r[3] * 1.06), tuple(E + b * 0.16 + n2 * r[2] * 1.02), tuple(tip), tuple(tip), tuple(E + u1 * r[2] * 0.5 - n2 * r[2] * 0.5), tuple(E - n2 * r[2] * 1.0 + b * 0.1), tuple(E + b * 0.5 - n2 * r[3]), tuple(W - n2 * r[4]), tuple(W - n2 * r[4]), tuple(W + n2 * r[4])])
    f.form(name + '.fore', fore, mat, k=k, lower=lower, group=name, cast=((-side, 0, 1.3), (-side, 1, 0.9)), cast_on=list(on) + [name])
    f.creases(name, [([S + a * 0.42 - n1 * r[1], S + a * 0.6 - n1 * 1.0, S + a * 0.74 + n1 * r[1] * 0.4], (2.0, 1.5, 0), 1.2)])
    f.creases(name + '.fore', [([E - n2 * r[2] * 0.9 + b * 0.16, E - n2 * 1.0 + b * 0.1, E + n2 * r[2] * 0.5 + b * 0.02], (1.7, 1.3, 0), 1.2), ([E - n2 * r[2] * 0.9 + b * 0.3, E + b * 0.36, E + n2 * r[2] * 0.6 + b * 0.5], (1.4, 1.2, 0), 1.0), ([E + n2 * r[2] * 0.7 + b * 0.1, E + n2 * r[2] * 0.6 + b * 0.24, E + n2 * r[2] * 0.6 + b * 0.4], (0, 1.3, 0), -0.8)])
    return dict(S=S, E=E, W=W, u1=u1, u2=u2, n1=n1, n2=n2)


def cuff(f, name, a, b, w, mat, on, lower=0.0):
    """a knitted cuff from a to b, kept for G.recuff"""
    f.form(name + '.cuff', tube([a, b], w, cap=False), mat, k=0.7, lower=lower, cast=((1 if b[0] > a[0] else -1, 1, 1.0),), cast_on=list(on) + [name])
    f.cuffs[name + '.cuff'] = f.val.copy()


def shoulders(f, S, w=11.0):
    """no line where a sleeve is set into the shoulder"""
    (a, b), (c, d) = S
    f.melt([(a - w, b - 12), (a + w * 0.9, b - 14), (a + w * 0.7, b - 3), (a + 1, b + 1), (a - w, b + 1)])
    f.melt([(c + w, d - 12), (c - w * 0.9, d - 14), (c - w * 0.7, d - 3), (c - 1, d + 1), (c + w, d + 1)])


def neck(f, y0, y1, w, cut=None):
    """the neck: from behind the jaw down into the collar, a little wider where it meets the shoulders"""
    f.form('neck', spline(both([(64, y0), (64 - w, y0), (64 - w, y0 + (y1 - y0) * 0.55), (64 - w - 1.6, y1 - 2), (64 - w * 0.6, y1 + 3), (64, y1 + 4)])), 'skin', k=0.5, lower=0.8)


def crew(f, y, w, mat, h=3.4, drop=4.6, rib=2.6, lower=-0.1, on=('torso', 'neck'), name='crew'):
    """a knitted neckband that goes round the neck: its back is seen behind, its front hangs in a bow"""
    p = [(64 - w, y - 1.4), (64 - w * 0.62, y + drop * 0.62), (64, y + drop), (64 + w * 0.62, y + drop * 0.62), (64 + w, y - 1.4)]
    f.form(name, tube(p, (h / 2,) * 5), mat, k=0.7, lower=lower, cast=((0, 1, 1.3), (0, 2, 0.7)), cast_on=list(on))
    if rib:
        r = f.ramps[mat]
        n = int(w * 2 / rib)
        for i in range(1, n):
            t = i / n * 4
            j = min(int(t), 3)
            a, b = p[j], p[j + 1]
            x, yy = a[0] + (b[0] - a[0]) * (t - j), a[1] + (b[1] - a[1]) * (t - j)
            f.ink([(x, yy - h * 0.3), (x, yy + h * 0.3)], r[2], on=name, straight=True)


# ---- a child's hand (bust_hands, small, round, smooth)
def hand(f, pose, side, at, deg, k, cut, on, **kw):
    return N.put(f, pose, side, at, deg, k, on=on, cut=cut, child=True, **kw)


# the same painting as the men's fists (bust_fists), laid out for small hands: a from the wrist to the finger tips, b across, the thumb at b < 0.
# back; fingers from the lowest to the uppermost (joints, how each piece is turned); thumb; w: half width of a finger
HANDS = {
    'fist': dict(back=[(-3, -4.4), (3, -5.6), (8, -7.6), (12, -7.2), (13, -2), (13, 4), (10.4, 8.2), (5, 7.8), (-3, 4.8)],
                 fingers=[([(10.2, 6.6), (15.4, 7.4), (16.6, 8)], (-0.4, -1)), ([(11.2, 2.6), (17.4, 3.0), (18.8, 3.8)], (0, -1)), ([(11.6, -1.6), (18.2, -1.6), (19.6, -0.8)], (0, -1)), ([(11.2, -5.8), (17.6, -6), (19, -5.2)], (0, -1))],
                 thumb=[(3, -4.4), (8.6, -9.8), (14.4, -11), (18.6, -10.2)]),
    'show': dict(back=[(-3, -4.4), (3, -5.4), (8, -6.6), (11.4, -5.4), (12, 0), (11.4, 5), (8.4, 7.6), (3, 6.8), (-3, 4.6)],
                 fingers=[([(8.4, 5.8), (12.6, 6.2)], (0,)), ([(9.6, 2.2), (15, 2.0)], (0,)), ([(9.8, -1.6), (16, -2.6)], (0,)), ([(9.6, -4.8), (15.4, -7.4), (18.2, -10.4)], (0, 0))],
                 thumb=[(1.6, -3.6), (6.4, -9.6), (11, -13.6), (14.6, -15.6)]),
    'cup': dict(back=[(-3, -4.4), (3, -4.4), (9, -2.4), (18, -1.4), (23.4, -2.8), (25, 0.6), (23, 5.4), (17, 8.8), (9, 9.4), (2, 7), (-3, 4.8)],
                fingers=[], cuts=[[(12.6, 5.8), (18, 5.0), (23, 2.6)], [(12, 2.2), (18, 1.6), (23.6, -0.6)]], thumb=[(2.4, -2.6), (8.4, -5.6), (14.4, -6.4), (18, -5.4)]),
    'lay': dict(back=[(-3, -4.4), (3, -5.6), (8.4, -7), (12, -5.4), (12.8, 0), (11.6, 5.6), (7, 7.6), (1, 5.8), (-3, 4.8)],
                fingers=[([(9.4, 5.6), (15, 7.2), (18.4, 9)], (0, 0)), ([(10.8, 2.2), (18, 3.2), (22.4, 5.2)], (0, 0)), ([(11.2, -1.6), (19.4, -1.4), (24.4, 0.4)], (0, 0)), ([(10.2, -5.2), (18.4, -5.8), (23.2, -4.4)], (0, 0))],
                thumb=[(2, -3.6), (7.4, -9), (12.6, -12.2), (16.4, -13)]),
    'bar': dict(back=[(-4, -4), (0, -7.4), (6, -9), (14, -8.6), (19.4, -6), (21, -1.6), (19, 1.6), (10, 2.2), (2, 2.6), (-3.6, 1)],
                fingers=[([(2, -1.4), (2, 5), (2.6, 7)], (0, -1)), ([(7, -2.2), (7, 6), (7.6, 8.4)], (0, -1)), ([(12.2, -2.2), (12.4, 6), (13, 8.4)], (0, -1)), ([(17.2, -1.8), (17.8, 5), (18, 7.4)], (0, -1))], thumb=None),
    'pen': dict(back=[(-3, -4.4), (3, -6), (8.6, -7.2), (12.4, -4.8), (13, 1), (11, 6.6), (5.4, 7.8), (0, 5.8), (-3, 4.8)],
                fingers=[([(8.8, 6), (13.4, 7.8), (13, 10)], (0, -1)), ([(10.4, 3), (16.6, 5.4), (16.6, 8.4)], (0, -1)), ([(11.4, -0.4), (18.6, 1.8), (20.2, 5)], (0, -1)), ([(10.8, -4.4), (18.4, -4.6), (23.6, -0.2)], (0, 0))],
                thumb=[(2.6, -3.8), (9, -9), (16, -8.4), (21, -4.4)]),
}


def paw(f, pose, side, at, deg, k, cut, on, name=None, w=2.35, thumb=True, lower=0.0, joints=None, tip=None):
    """side: -1 the hand on the left of the picture, it points right; +1 the other. Gives back a function that draws the thumb, over what he
    holds. joints, tip: his own joints for one finger (by number) or for the thumb"""
    d, n, on = HANDS[pose], name or ('hand' if side < 0 else 'fhand'), list(on)
    F_ = K.frame(at, deg, -side)
    P = lambda q: F_([(a * k, b * k) for a, b in q])
    base = K.BASE - lower
    K.slab(f, n, P(d['back']), on=on, cut=cut, lit=2.0, shade=2.2, base=base)
    for i, (q, t) in enumerate(d['fingers']):
        q = (joints or {}).get(i, q)
        K.fin(f, '%s.f%d' % (n, i), P(q), w * k * (0.92 if i == 0 else 1.0), t, on=on + [n], cut=cut, root=2.6 * k, base=base, lit=1.2, shade=1.2, kn=0.7)
    for q in d.get('cuts', ()):
        f.ink(P(q), f.ramps['skin'][1], on=n)

    def th(over=()):
        q = P(tip or d['thumb'])
        K.fin(f, n + '.t', q, [2.8 * k, 2.6 * k, 2.4 * k, 2.0 * k], (0, 0), on=on + [n] + list(over), cut=cut, root=4.0 * k, base=base, lit=1.4, shade=1.2, kn=0)
    if thumb and d['thumb']:
        th()
    return th


def curls(f, name, rows, on, mat='hair', d=1.4):
    """a head of curls: round tufts that lie over one another, each lit on its own shoulder, a hollow in its middle"""
    for i, (x, y, r) in enumerate(rows):
        n = '%s.c%d' % (name, i)
        q = [(x + r * (1 + 0.10 * math.sin(3 * a + i * 1.7)) * math.cos(a), y + r * 0.94 * (1 + 0.10 * math.cos(2 * a + i)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
        f.form(n, spline(q), mat, k=0.62, group='hair', cast=((1, 1, d), (2, 2, d * 0.5)), cast_on=list(on) + [name])
        s = 1 if i % 2 else -1
        f.wedge(n, [(x - s * r * 0.4, y + r * 0.5), (x + s * r * 0.35, y + r * 0.35), (x + s * r * 0.3, y - r * 0.2)], (0.5, 0.9, 0.3), 1.0)


def whorls(f, name, rows, on, mat='hair', d=1.2):
    """loose curls: each strand turns round once and runs out thin. rows: middle, size, where on the ring it begins (degrees), which way it goes"""
    for i, (x, y, r, a0, way) in enumerate(rows):
        q = [(x + r * (1 - 0.13 * j) * math.cos(math.radians(a0 + way * 46 * j)), y + r * 0.92 * (1 - 0.13 * j) * math.sin(math.radians(a0 + way * 46 * j))) for j in range(7)]
        f.lock('%s.w%d' % (name, i), q, (0.5, r * 0.5, r * 0.62, r * 0.5, 0.4), mat, light=(0.34 + 0.05 * (i % 3), 0.2, 1.3), group='hair', cast=((1, 1, d), (2, 2, d * 0.5)), cast_on=list(on) + [name] + ['%s.w%d' % (name, j) for j in range(i)])


def pose(f, mood, s, half, much=1.0):
    """the shoulders go with the mood. s: which way this one leans (1, -1); half: from the middle to a shoulder; much: how lively"""
    a, d, dx, dy = POSE[mood]
    f.mood = (a * s * much, dx * s, dy)
    f.slope += d * s * much * 46.0 / half
    return f


def start(ramps, mid, inner, gain, stance, mourn=False, black=None):
    f = Kid(dict(ramps, **(black or {})) if mourn else ramps, mid, dict(inner, **{k: '#0b0c13' for k in black or {}}) if mourn else inner, gain)
    if mourn:
        f.night()
    f.slope, f.sway = stance.get('slope', 0), stance.get('sway', 0)
    f.rough = stance.get('rough', 0.5)
    return f


def face(f, H, mood, PAL, skin, at, deg, lean, before=None, on=(), R=22.0, D=15.0, keep=('neck',)):
    """the head without its hair, on its neck: at: where the typed head is moved to. before: what lies behind it (hair)"""
    a, dx, dy = getattr(f, 'mood', (0, 0, 0))
    lean, at = lean + a, (at[0] + dx, at[1] + dy)
    f.slope, f.lean, f.sway, f.PIVOT = 0.0, lean, 0.0, (64.0 + at[0], 100.0 + at[1])
    f.at = at
    f.head(deg, R=R, D=D)
    if before:                                                # it falls behind his neck and his collar
        f.keep = f.where(list(keep))
        before(f)
        f.keep = None
    G.bare(f, H, mood, skull=False, cast_on=['neck'] + list(on))
    G.features(f, H, mood, PAL, skin)
    G.nose(f, H, [skin[1], skin[2], skin[3]])
    G.brows(f, H, mood)


def done(f, deep=1.6, reach=7.0):
    f.at = (0.0, 0.0)
    T.jaw(f, ('neck',), deep=deep, reach=reach)
    f.lean, f.build = 0.0, None
    return f


# ---- into the game: <id>.png and _night; whoever is at the funeral also _mourning and _mourning_night; Ruth also _bow and _bow_night (Agnes has tied her ribbon)
SETS = dict(tobias=('day', 'mourning'), bram=('day', 'mourning'), wes=('day', 'mourning'), ruth=('day', 'bow'))


def sheets(pid, build, six=None):
    """{'' or '_night' or '_mourning' ..: the sheet, 768 x 200}; build.glow(day, night) is a lamp in the picture that is lit by night (Tobias's torch)"""
    import bust_men as M
    six = six or (lambda wear: M.six(build, wear=wear))
    done = {}
    for wear in SETS.get(pid, ('day',)):
        k, a = '' if wear == 'day' else '_' + wear, six(wear)
        done[k], n = a, M.moon(a, getattr(build, 'lift', ()))
        if wear == 'day' and hasattr(build, 'glow'):
            n = np.concatenate([build.glow(a[:, x:x + CW], n[:, x:x + CW]) for x in range(0, CW * 6, CW)], 1)
        done[k + '_night'] = n
    return done


def install(pid, sh, out=None):
    from PIL import Image
    out = out or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'spr', 'v3', 'portraits')
    os.makedirs(out, exist_ok=True)
    for k, a in sh.items():
        assert a.shape == (CH, CW * 6, 4), a.shape
        p = os.path.join(out, pid + k + '.png')
        Image.fromarray(a).save(p + '.tmp', format='PNG', optimize=True)      # whole or not at all
        os.replace(p + '.tmp', p)
    print('installed', pid, sorted(sh))


def cli(g):
    """as bust_men.cli; install with the children's own sets"""
    import bust_men as M
    if sys.argv[1:2] == ['install']:
        install(g['PID'], sheets(g['PID'], g['build']))
    else:
        M.cli(g)
