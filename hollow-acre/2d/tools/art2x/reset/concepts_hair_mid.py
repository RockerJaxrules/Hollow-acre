#!/usr/bin/env python3
"""concepts_hair_mid.py: concept-first SILHOUETTE thumbnails for HER four MEDIUM hairs (P1 B6 hair, the medium family,
concept round 1; OWNER_QUEUE decisions 16, 28 and 29): the LOB, the BANGS, the SHAGGY and the WAVY, beside her locked bob.

    python3 -I concepts_hair_mid.py check [judge dir]   every grid typed right (rows in order, no overlap), inside the
                                                        family's box, off her eyes and mouth, lint clean on her idle
                                                        frame 0, no doubled outline, no sliver of ear or skull past the
                                                        hair, no hole beside her neck over any locked top, in front of or
                                                        behind each shoulder as PASSES says; prints the width profiles,
                                                        the crown lines and the closest pairs; then REBUILDS the critic
                                                        folder into a scratch folder and compares it byte for byte with
                                                        <judge dir>/her_hair_mid_concepts_r1 (the hand-written brief.txt
                                                        left out). Exit 1 on a problem
    python3 -I concepts_hair_mid.py review <folder>     the critic folder
    python3 -I concepts_hair_mid.py show <cut> <A|B> <S|E|N|W>    one grid as letters with a ruler (for typing)

Why concept first: the short family failed three pixel rounds because its cuts were never designed apart (decision 16).
Its two concept rounds (concepts_hair.py) taught what to design and what to draw for the critic; this file is that method
on the medium family. It reads concepts_hair.py (how a grid is typed and outlined, the light ground, the labelled sheet,
the skull's top line, the outer edge) and never changes it.

THE RULE: every cut has its own outline from EVERY side, told apart by SHAPE, not by a pixel of size: where the length
ends, how the ends break, where the volume sits, the fringe line, the parting, the crown. So each cut is built round its
own hem and its own side line, held in all four facings:
          crown, px over her skull    the sides                    the hem from behind       side on
  LOB     1 all round, sleek          straight from the ears to    an ARCH: high at the      the hem SLOPES DOWN TO
                                      the collarbone               nape, low at both sides   THE FRONT, blunt
  BANGS   1, wide and level           ruler straight               level (B: a U), down      a STEP AT THE BROW, the
                                                                   her back                  lengths BEHIND the
                                                                                             shoulder
  SHAGGY  LIFTED off centre (A 3,     broken: tips out over        RAGGED, tips on three     broken tips down the
          B 2), at the back side on   notches at two or three      or four rows              back of the head
                                      heights, never level left
                                      and right
  WAVY    2, a step at the parting    SWING out, in and out        two broad scallops        an S down the back edge
  (bob)   2, wide                     straight, then both ends     a slant to one long lock  one tail flicking up and
                                      flick out at the jaw                                   back

HAIR AND SHOULDERS. The hair is one layer over the clothes (hair 65 over top 40 and outer 50), so a length BEHIND a
shoulder is one whose drawing stops at the shoulder's line, and it must stop there over any top. Measured over every
locked garment (clothes_f): facing S the shoulders' top line is row 37, x15-32, in every one of them, and row 38 x14-34
(the tank's x15-33);
side on the near shoulder is row 37, x19-31 facing E and x18-30 facing W. A length behind the shoulders ends on row 36
inside those columns and may go on down only outside them. PASSES says, per option and facing, what is in front and what
is behind; check holds the drawing to it and looks for holes beside the neck over each of LOCKED_TOPS.

A grid is typed as in concepts_hair.py: one row per frame row, 'y x0-x1 x2-x3 ...' (frame coordinates, inclusive runs),
every pixel of the shape typed by hand; the outline is the shape's own border recoloured in the fixed reset outline o
(#2e1a01), all round, and fill where it meets her head's own outline. One hair value (her bob's base step D).
The family's BOX: a medium hair is longer than her head part's box (hair.head_box ends on row 40 facing S, N and W, on row
37 facing E) and the shaggy's lift stands a row over its top (row 16); check prints how far each option goes past it, for
the pixel round and the install.

Measured first (Sun Haven's medium and long PLAYER wigs, player_clothing_worn_FBLR/wigs, F R B at native size, flat;
STUDY AND MEASURE ONLY, nothing traced, copied or kept here). Back widths: the top row, a quarter, half and three quarters
of the way down, the bottom row. The side edge: px in from the hair's widest point, going down:
  wig (front size)         back widths      the side edge                     the ends            side on
  Blunt Bangs (31x36)      10 30 26 29 19   1 in at the brow, 3 at the        blunt, level        the fringe 10 px in front
                                            cheek, 0 at the ends                                  of the lengths, the step
                                                                                                  within 3 rows; the hem 3
                                                                                                  rows lower at the back
  Pop Serious (31x40)      10 24 26 26 18   dead straight for 20 rows,        level, the corners  a 9 px step at the brow
                                            then a 2-3 px flick               rounded             on one row
  Split Dye (36x37)        6 25 28 33 6     tips 1-2 px out on rows 12 and    5-8 tips over 10    the tips sweep back and
                                            16, 4 px further out by row 29,   rows                down
                                            back 4 px on the next row
  Singer (31x46)           2 19 24 25 18    0 on row 22, 4-5 in for 5 rows,   level behind,       an S on the back edge,
                                            0 again on row 34                 points in front     12 rows a swing
  Starlight Leader         20 32 34 38 14   6 in, 2, 4, 0 on row 30: two      rounded             the same S
    (38x43)                                 swings of 2-4 px, 6-9 rows each
  Strawberry (38x46)       30 36 26 24 9    5-6 in for 20 rows, then a 6 px   tips over 8 rows    a flare at the ends
                                            flare over the last 10
From the front all six leave an opening of 8-16 px (mostly 10-14) over the neck and the chest between two lengths 7-15 px
wide: at rest their lengths hang in FRONT of both shoulders.
What it says: medium hair is named low down. The tops are one dome (24-30 px wide a quarter of the way down on the three
with nothing tied on top); what differs is the side edge below the cheek (straight, nipped, stepped in tips, swinging
2-6 px over 6-12 rows) and the last 3-10 rows (level, ragged, scalloped, flared). Side on a fringe is a step of 9-10 px.
"""
import os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import hair as H                # read only: her locked bob as a layer, her head part's box
import concepts_hair as K       # read only: the grid reader, the outline rule, the ground, the sheets, the short cuts
import clothes as CL            # read only: her figure in the locked garments (the shoulder checks and one sheet)

FACINGS = K.FACINGS                 # 'SENW'
CUTS = ('lob', 'bangs', 'shaggy', 'wavy')
OPTS = 'AB'
FOLDER = 'her_hair_mid_concepts_r1'
ORDER = [(c, o) for c in CUTS for o in OPTS]
BOB = ('bob', '')                   # her locked bob, flattened (its mask read from her head part, never typed)
# the short family's cuts as its round 3 shows them (concepts_hair.T3): the two picked, and both options of the crop and
# the pixie, so whichever its critic picks has been compared
SHORTS = tuple(sorted(K.T3))
SHORTS_SHOWN = (('short', 'A'), ('crop', 'A3'), ('pixie', 'A3'), ('buzz', 'A'))
# the cold sheet's fixed order, numbered 1-9: the eight options and her bob
COLD = [('shaggy', 'B'), ('lob', 'A'), ('wavy', 'B'), BOB, ('bangs', 'A'), ('lob', 'B'), ('wavy', 'A'), ('bangs', 'B'),
        ('shaggy', 'A')]
COLOUR = {'lob': (209, 73, 91), 'bangs': (46, 134, 171), 'shaggy': (59, 178, 115), 'wavy': (142, 107, 191),
          'bob': (222, 148, 38), 'short': (110, 98, 90), 'crop': (110, 98, 90), 'pixie': (110, 98, 90),
          'buzz': (110, 98, 90)}
SLOT = {'lob': (0, 0), 'bangs': (1, 0), 'shaggy': (2, 0), 'wavy': (0, 1), 'bob': (1, 1)}   # a pixel's 3 by 2 parts
CROP = (12, 48, 2, 46)              # rows 12-47, columns 2-45: her head, her shoulders and the longest hair
CROWN = K.CROWN                     # rows 16-23, as the short family's
# the family's box per facing: her head part's columns, a row over its top (the shaggy's lift), down to row 43
BOX = {'S': (6, 15, 41, 43), 'E': (6, 15, 36, 43), 'N': (6, 15, 41, 43), 'W': (11, 15, 41, 43)}
# her torso's columns under the shoulder line (row 37), inside every locked garment: where a length is in front or behind
TORSO = {'S': (16, 31), 'E': (20, 30), 'W': (19, 29)}
MID_S = 23                          # facing S her right is x16-23, her left x24-31
# every locked garment that covers the shoulders (clothes.ITEM_LOCKS)
LOCKED_TOPS = ('tank', 'tee', 'longtee', 'shirt', 'sweater', 'turtleneck', 'hoodie', 'polo', 'western', 'uniform',
               'blousetop', 'dress', 'nightgown', 'robe')
TOPS_SHOWN = ('tank', 'hoodie', 'uniform')      # bare shoulders; a thick hood at the nape; the widest sleeves
# what passes in front of the shoulders and what behind them. S: (her right side, her left side). E: her right side is the
# near one, W: her left. From behind (N) every length lies over her back. 'on': the tips lie on the shoulder (row 37-38)
PASSES = {
    ('lob', 'A'): {'S': ('front', 'front'), 'E': 'front', 'W': 'front'},
    ('lob', 'B'): {'S': ('front', 'front'), 'E': 'front', 'W': 'front'},
    ('bangs', 'A'): {'S': ('behind', 'behind'), 'E': 'behind', 'W': 'behind'},
    ('bangs', 'B'): {'S': ('behind', 'front'), 'E': 'behind', 'W': 'front'},
    ('shaggy', 'A'): {'S': ('on', 'on'), 'E': 'behind', 'W': 'behind'},
    ('shaggy', 'B'): {'S': ('front', 'front'), 'E': 'front', 'W': 'front'},
    ('wavy', 'A'): {'S': ('front', 'front'), 'E': 'front', 'W': 'front'},
    ('wavy', 'B'): {'S': ('behind', 'front'), 'E': 'behind', 'W': 'front'},
}

# ---- the concepts: every row typed by hand ------------------------------------------------------------------------
# Her head, for typing: concepts_hair.py's notes (facing S the skull x19-28 on row 18, the ears x12-35 on rows 27-30, the
# eyes x17-22 and x26-30, the neck x21-27 from row 35, the shoulders row 37; facing N x' = 47 - x; facing E the back of the
# skull x15-16, the eye x28-30, the neck x24-29, the near shoulder x19-31 on row 37; facing W x' = 49 - x).
LINES = {
    ('lob', 'A'): 'the long bob: a sleek low crown, a parting on her right with the front falling across her forehead to '
                  'her left temple; both sides straight down to the collarbone, ending blunt on one row in front of her '
                  'shoulders. Side on the hem runs down to the front, 6 rows over the depth of her head; from behind a '
                  'shallow arch over the nape.',
    ('lob', 'B'): 'the same cut angled hard: the nape short and close under a fuller back of the head, the front lengths '
                  'two rows longer and narrower; side on the hem falls 9 rows to the front, from behind a high arch with '
                  'the front lengths showing past her shoulders.',
    ('bangs', 'A'): 'a straight fringe level across the brow from temple to temple over ruler-straight lengths, all of '
                    'them BEHIND the shoulders, their edges showing past both arms. Side on a square step at the brow, the '
                    'jaw and neck clear, a straight panel down her back; from behind a straight length to below the '
                    'shoulder blades ending level.',
    ('bangs', 'B'): 'the fringe a row shorter in the middle than at the temples; one length brought forward over her LEFT '
                    'shoulder to the collarbone, the other behind her right one. From behind a slimmer length, narrower '
                    'than her shoulders, ending in a U.',
    ('shaggy', 'A'): 'short layers all over: the crown lifted 3 px on her right side of the middle; a choppy fringe in '
                     'uneven points; tips breaking the sides at the temple, the jaw and the shoulder, never level left and '
                     'right; the tips lie on her shoulders. Side on three tips down the back of the head and a side lock '
                     'in points at the jaw.',
    ('shaggy', 'B'): 'long layers: no fringe, the front split from a middle parting and swept off the forehead; one tier '
                     'ending at the cheek on her right and at the jaw on her left, then the long tier to the collarbone '
                     'in ragged points in front of her shoulders.',
    ('wavy', 'A'): 'one big loose wave a side: a parting on her right with the hair lifted on its heavy side, both sides '
                   'swinging out at the cheek, in under the jaw and out again at the chest, in front of both shoulders; '
                   'the two sides a couple of rows apart. From behind two broad scallops.',
    ('wavy', 'B'): 'two smaller waves a side, turn about left and right; a deep parting on her left; her right side BEHIND '
                   'the shoulder, her left in front of it to the chest.',
}
MID = {
    ('lob', 'A'): {
        'S': """
17 19-28
18 17-30
19 16-31
20 15-32
21 14-33
22 14-33
23 13-20 22-34
24 13-18 25-34
25 13-17 28-34
26 13-16 30-34
27 12-16 31-35
28 12-16 31-35
29 12-16 31-35
30 12-16 31-35
31 12-16 31-35
32 12-16 31-35
33 12-17 31-35
34 12-18 30-35
35 12-19 28-35
36 12-20 28-35
37 12-20 28-35
38 12-20 28-35
39 12-20 28-35
""",
        'E': """
17 19-26
18 17-28
19 16-29
20 15-30
21 15-31
22 14-31
23 14-30
24 14-28
25 14-27
26 14-26
27 14-26
28 14-26
29 14-26
30 14-26
31 14-26
32 14-26
33 14-26
34 15-27
35 17-28
36 19-28
37 21-28
38 23-28
39 25-28
""",
        'N': """
17 19-27
18 17-29
19 16-30
20 15-31
21 14-32
22 14-32
23 13-33
24 13-33
25 13-33
26 12-34
27 12-34
28 12-34
29 12-34
30 12-34
31 13-33
32 13-33
33 13-33
34 12-34
35 12-34
36 12-20 26-34
37 12-17 29-34
38 12-15 31-34
39 12-14 32-34
""",
        'W': """
17 23-30
18 21-32
19 20-33
20 19-34
21 18-34
22 17-35
23 17-35
24 18-35
25 20-35
26 22-35
27 23-35
28 23-35
29 23-35
30 23-35
31 23-35
32 23-35
33 23-35
34 22-34
35 21-32
36 21-30
37 21-28
38 21-26
39 21-24
""",
    },
    ('lob', 'B'): {
        'S': """
17 19-28
18 17-30
19 16-31
20 15-32
21 14-33
22 14-33
23 13-20 22-34
24 13-18 25-34
25 13-17 28-34
26 13-16 30-34
27 12-16 31-35
28 12-16 31-35
29 12-16 31-35
30 12-16 31-35
31 12-16 31-35
32 12-16 31-35
33 12-17 31-35
34 12-18 30-35
35 12-19 28-35
36 12-20 28-35
37 12-18 30-35
38 12-18 30-35
39 12-18 30-35
40 12-18 30-35
41 12-18 30-35
""",
        'E': """
17 19-26
18 17-28
19 16-29
20 15-30
21 14-31
22 14-31
23 13-30
24 13-28
25 13-27
26 13-26
27 13-26
28 13-26
29 13-26
30 13-26
31 14-26
32 15-26
33 17-26
34 18-27
35 20-28
36 21-28
37 22-28
38 23-28
39 24-28
40 25-28
41 25-28
""",
        'N': """
17 19-27
18 17-29
19 16-30
20 15-31
21 14-32
22 14-32
23 13-33
24 13-33
25 13-33
26 12-34
27 12-34
28 12-34
29 12-34
30 12-34
31 12-34
32 12-34
33 12-34
34 12-34
35 12-20 28-34
36 12-20 28-34
37 12-17 30-34
38 12-15 32-34
39 12-14 32-34
40 12-14 32-34
""",
        'W': """
17 23-30
18 21-32
19 20-33
20 19-34
21 18-35
22 17-35
23 17-36
24 18-36
25 20-36
26 22-36
27 23-36
28 23-36
29 23-36
30 23-36
31 23-35
32 23-34
33 23-32
34 22-31
35 21-29
36 21-28
37 21-27
38 21-26
39 21-25
40 21-24
41 21-24
""",
    },
    ('bangs', 'A'): {
        'S': """
17 18-29
18 16-31
19 15-32
20 14-33
21 13-34
22 12-35
23 12-35
24 12-35
25 12-35
26 12-16 31-35
27 12-16 31-35
28 12-16 31-35
29 12-16 31-35
30 12-16 31-35
31 12-16 31-35
32 12-16 31-35
33 12-17 31-35
34 12-18 30-35
35 12-20 28-35
36 12-20 28-35
37 12-15 33-35
38 12-14 34-35
39 12-14 34-35
""",
        'E': """
17 19-27
18 17-29
19 15-31
20 14-32
21 14-33
22 13-33
23 13-33
24 13-33
25 13-33
26 13-24
27 13-24
28 13-24
29 13-23
30 13-23
31 13-23
32 13-22
33 13-22
34 13-22
35 13-21
36 13-23
37 13-18
38 13-18
39 13-18
40 13-18
41 13-18
42 13-17
""",
        'N': """
17 18-28
18 16-30
19 15-31
20 14-32
21 13-33
22 12-34
23 12-34
24 12-34
25 12-34
26 12-34
27 12-34
28 12-34
29 12-34
30 13-33
31 13-33
32 13-33
33 13-33
34 13-33
35 13-33
36 13-33
37 13-33
38 13-33
39 13-33
40 13-33
41 13-33
42 13-33
""",
        'W': """
17 22-30
18 20-32
19 18-34
20 17-35
21 16-35
22 16-36
23 16-36
24 16-36
25 16-36
26 25-36
27 25-36
28 25-36
29 26-36
30 26-36
31 26-36
32 27-36
33 27-36
34 27-36
35 28-36
36 26-36
37 31-36
38 31-36
39 31-36
40 31-36
41 31-36
42 32-36
""",
    },
    ('bangs', 'B'): {
        'S': """
17 18-29
18 16-31
19 15-32
20 14-33
21 13-34
22 12-35
23 12-35
24 12-35
25 12-19 28-35
26 12-16 31-35
27 12-16 31-35
28 12-16 31-35
29 12-16 31-35
30 12-16 31-35
31 12-16 31-35
32 12-16 31-35
33 13-17 31-35
34 13-18 30-35
35 13-20 28-35
36 14-20 28-36
37 29-36
38 29-36
39 29-36
40 29-36
41 30-35
""",
        'E': """
17 19-27
18 17-29
19 15-31
20 14-32
21 14-33
22 13-33
23 13-33
24 13-33
25 13-33
26 13-26
27 13-26
28 13-26
29 14-25
30 14-25
31 14-24
32 14-23
33 14-22
34 13-21
35 13-20
36 13-23
37 13-18
38 13-18
39 13-18
40 13-18
41 13-18
42 14-18
43 15-17
""",
        'N': """
17 18-28
18 16-30
19 15-31
20 14-32
21 13-33
22 12-34
23 12-34
24 12-34
25 12-34
26 12-34
27 12-34
28 12-34
29 12-34
30 12-34
31 13-33
32 13-33
33 13-33
34 13-33
35 13-33
36 14-32
37 14-32
38 14-32
39 14-32
40 14-32
41 15-31
42 16-30
43 19-27
""",
        'W': """
17 22-30
18 20-32
19 18-34
20 17-35
21 16-35
22 16-36
23 16-36
24 16-36
25 16-36
26 23-36
27 23-36
28 23-36
29 23-35
30 23-35
31 23-35
32 23-35
33 23-35
34 22-35
35 21-35
36 20-36
37 20-36
38 20-36
39 20-36
40 20-36
41 20-36
42 21-35
""",
    },
    ('shaggy', 'A'): {
        'S': """
15 20-24
16 18-27
17 18-28
18 16-30
19 15-32
20 14-33
21 13-34
22 13-34
23 12-35
24 12-35
25 11-19 21-25 27-33
26 11-17 23-24 31-34
27 10-16 31-35
28 12-16 31-35
29 12-16 31-35
30 11-16 31-36
31 11-16 31-36
32 10-16 31-37
33 14-17 31-33
34 14-18 30-33
35 13-19 28-34
36 12-20 28-35
37 11-15 17-19 29-31 33-36
38 11-14 18 30 34-36
""",
        'E': """
15 19-22
16 17-25
17 16-27
18 15-28
19 14-29
20 14-30
21 13-31
22 13-32
23 12-32
24 12-32
25 11-28 30-32
26 11-26
27 13-26
28 13-26
29 13-26
30 12-26
31 12-26
32 11-26
33 14-22 24-26
34 14-21 25
35 13-20
36 13-23
37 12-15 17-19
38 12-14 18
""",
        'N': """
15 23-27
16 20-29
17 19-29
18 17-31
19 15-32
20 14-33
21 13-34
22 13-34
23 12-35
24 12-35
25 13-36
26 13-36
27 12-37
28 12-35
29 12-35
30 11-36
31 11-36
32 10-37
33 13-34
34 13-34
35 12-35
36 12-35
37 11-16 18-35
38 11-13 18-25 27-36
39 19-24 28-31 34-36
40 20-22 29
""",
        'W': """
15 27-30
16 24-32
17 22-33
18 21-34
19 20-35
20 19-35
21 18-36
22 17-36
23 17-37
24 17-37
25 17-18 20-38
26 23-38
27 23-36
28 23-36
29 23-36
30 23-37
31 23-37
32 23-38
33 23-25 27-35
34 24 28-35
35 29-36
36 26-36
37 30-37
38 31-32 35-37
""",
    },
    ('shaggy', 'B'): {
        'S': """
16 19-25
17 17-28
18 16-30
19 15-31
20 14-32
21 14-33
22 13-34
23 13-22 25-34
24 12-20 27-35
25 12-18 29-35
26 11-17 30-35
27 11-16 31-35
28 10-16 31-36
29 10-16 31-36
30 12-16 31-36
31 13-16 31-37
32 13-16 31-37
33 13-17 31-34
34 12-18 30-34
35 12-19 28-34
36 12-20 28-35
37 11-20 28-35
38 11-20 28-36
39 10-16 18-20 28-36
40 10-15 18-19 29-32 34-37
41 10-12 18 30-31 35-37
""",
        'E': """
16 17-23
17 16-26
18 15-28
19 14-29
20 14-30
21 13-31
22 13-31
23 12-30
24 12-28
25 12-27
26 11-26
27 11-26
28 10-26
29 10-26
30 14-26
31 14-26
32 14-26
33 14-26
34 13-26
35 13-27
36 13-27
37 12-28
38 12-28
39 11-15 17-28
40 11-14 18-22 24-28
41 11-12 19-21 25-28
42 20 26-27
""",
        'N': """
16 22-28
17 19-30
18 17-31
19 16-32
20 15-33
21 14-33
22 13-34
23 13-34
24 12-35
25 12-35
26 12-36
27 12-36
28 11-37
29 11-37
30 11-34
31 10-34
32 10-34
33 13-34
34 13-35
35 13-35
36 12-35
37 12-36
38 11-36
39 10-16 18-37
40 10-15 19-26 28-37
41 10-12 20-25 29-33 35-37
42 21-24 30-31
43 22
""",
        'W': """
16 26-32
17 23-33
18 21-34
19 20-35
20 19-35
21 18-36
22 18-36
23 19-36
24 21-37
25 22-37
26 23-37
27 23-37
28 23-38
29 23-38
30 23-38
31 23-39
32 23-39
33 23-35
34 23-35
35 22-35
36 22-36
37 21-36
38 21-37
39 21-32 34-37
40 21-25 27-31 35-38
41 21-24 28-30 36-38
42 22-23 29
""",
    },
    ('wavy', 'A'): {
        'S': """
16 23-29
17 17-20 22-31
18 15-32
19 14-33
20 13-34
21 13-35
22 12-19 23-35
23 12-18 25-36
24 11-17 27-36
25 11-17 29-37
26 10-16 30-37
27 10-16 31-37
28 10-16 31-37
29 10-16 31-36
30 11-16 31-35
31 11-16 31-35
32 12-16 31-34
33 13-17 31-34
34 13-18 30-35
35 13-19 28-36
36 12-20 28-37
37 11-19 29-38
38 10-18 30-38
39 9-17 31-38
40 9-17 31-38
41 9-16 32-37
42 10-15 32-36
43 12-14 33-34
""",
        'E': """
16 23-27
17 19-29
18 17-30
19 15-31
20 14-31
21 13-31
22 13-30
23 12-28
24 12-27
25 11-26
26 11-26
27 11-25
28 11-25
29 12-25
30 12-25
31 13-25
32 14-25
33 14-26
34 14-27
35 13-27
36 12-28
37 11-28
38 10-28
39 9-27
40 9-26
41 9-25
42 10-16 18-24
43 11-14 19-23
""",
        'N': """
16 18-24
17 16-25 27-30
18 15-32
19 14-33
20 13-34
21 13-34
22 12-35
23 12-35
24 11-36
25 11-36
26 11-36
27 11-36
28 11-35
29 11-35
30 12-34
31 12-34
32 13-34
33 13-34
34 13-35
35 12-36
36 11-37
37 10-37
38 9-38
39 9-38
40 9-38
41 10-38
42 10-23 25-37
43 12-20 27-35
""",
        'W': """
16 22-26
17 20-30
18 19-32
19 18-34
20 18-35
21 18-36
22 19-36
23 21-37
24 22-37
25 23-38
26 23-38
27 24-38
28 24-38
29 24-37
30 24-37
31 24-36
32 24-35
33 23-35
34 22-35
35 22-36
36 21-37
37 21-38
38 21-39
39 22-40
40 23-40
41 24-40
42 25-31 33-39
43 26-30 35-38
""",
    },
    ('wavy', 'B'): {
        'S': """
16 18-24
17 16-26 28-30
18 15-32
19 14-33
20 13-34
21 12-34
22 11-24 27-35
23 11-22 29-35
24 11-20 30-36
25 12-18 31-37
26 12-17 31-37
27 12-16 31-37
28 12-16 31-36
29 11-16 31-35
30 10-16 31-35
31 10-16 31-34
32 10-16 31-35
33 11-17 31-36
34 12-18 30-37
35 13-19 28-37
36 12-20 28-37
37 12-15 29-34
38 11-14 29-34
39 10-13 28-34
40 10-12 29-34
41 11-12 29-35
42 30-36
43 31-35
""",
        'E': """
16 21-26
17 18-28
18 16-30
19 15-31
20 14-32
21 13-32
22 12-31
23 12-30
24 11-29
25 10-27
26 10-26
27 11-25
28 12-25
29 13-25
30 13-25
31 12-25
32 11-24
33 10-23
34 10-23
35 10-22
36 11-23
37 12-18
38 12-18
39 11-18
40 10-18
41 10-17
42 10-16
43 11-14
""",
        'N': """
16 23-29
17 17-19 21-31
18 15-32
19 14-33
20 13-34
21 13-35
22 12-35
23 12-36
24 11-36
25 11-35
26 10-34
27 10-34
28 11-34
29 12-34
30 13-35
31 13-36
32 12-36
33 11-36
34 10-35
35 10-34
36 10-34
37 11-34
38 12-35
39 13-36
40 13-37
41 13-37
42 13-26 28-36
43 15-23 30-35
""",
        'W': """
16 23-28
17 21-31
18 19-33
19 18-34
20 18-35
21 18-36
22 19-37
23 20-37
24 21-38
25 23-39
26 23-39
27 24-38
28 24-37
29 24-36
30 24-36
31 24-37
32 24-38
33 23-39
34 22-39
35 21-39
36 21-38
37 22-37
38 22-37
39 22-38
40 22-39
41 22-39
42 23-29 32-39
43 24-28 34-38
""",
    },
}


# ---- her bob, flattened, and one table of every shape ------------------------------------------------------------------
def runs(mask):
    """a mask as a grid's text ('y x0-x1 ...'): how her locked bob is put into the same table, read and never typed"""
    out = []
    for y in range(mask.shape[0]):
        xs = np.nonzero(mask[y])[0]
        if len(xs):
            cuts = np.nonzero(np.diff(xs) > 1)[0] + 1
            out.append('%d %s' % (y, ' '.join('%d-%d' % (s[0], s[-1]) for s in np.split(xs, cuts))))
    return '\n'.join(out)


def lined(text):
    """a grid with its edge over the clothes forced to the outline: an 'o x,y ...' line for every edge pixel with a
    neighbour outside the shape on row 38 or lower. concepts_hair's rule leaves an edge fill where it meets her figure's
    own dark line, which is right on her head and on the shoulders' top line (row 37), the same under every garment, and
    wrong below it: another garment has its lines elsewhere, and the hair would lie on it with no edge"""
    shape = K.parse(text)[0]
    edge = sorted((x, y) for x, y in shape if any(q not in shape and q[1] >= 38 for q in
                                                  ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))))
    return text.rstrip('\n') + ('\no ' + ' '.join('%d,%d' % p for p in edge) if edge else '') + '\n'


TABLE = {k: dict({f: lined(MID[k][f]) for f in FACINGS}, soft=False) for k in MID}
PLAIN = {k: dict(MID[k], soft=False) for k in MID}      # as typed, for concepts_hair's own checks
TABLE[BOB] = dict({f: lined(runs(C.compose([H.item('bob', f)]) != '.')) for f in FACINGS}, soft=False)
TABLE.update({k: K.T3[k] for k in SHORTS})
_REGION = {}


def region(k, f):
    if (k, f) not in _REGION:
        _REGION[(k, f)] = K.region(k[0], k[1], f, TABLE)
    return _REGION[(k, f)]


def worn(k, f):
    return K.worn(k[0], k[1], f, TABLE)


def name(k):
    return ('%s %s' % k).strip()


# ---- how far apart two shapes lie ----------------------------------------------------------------------------------
def grow(reg):
    """the shape a pixel larger all round (4 neighbours)"""
    p = np.pad(reg, 1)
    return p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]


def pair(a, b, f):
    """(px where one shape is and the other is not; the same with either one allowed to be a pixel larger all round, the
    smallest of the three: what is left is shape, not size; the outer edge px they share; the crown rows' px apart)"""
    ra, rb = region(a, f), region(b, f)
    y0, y1 = CROWN
    n = int((ra ^ rb).sum())
    return (n, min(n, int((grow(ra) ^ rb).sum()), int((ra ^ grow(rb)).sum())), int((K.outer(ra, f) & K.outer(rb, f)).sum()),
            int((ra ^ rb)[y0:y1].sum()))


def closest(pairs, f):
    """the pair closest facing f, by the shape left when a pixel of size is taken out: (measures, a, b)"""
    return min(((pair(a, b, f), a, b) for a, b in pairs), key=lambda t: (t[0][1], t[0][0]))


def set_pairs(o):
    """one letter's four cuts and her bob, every pair"""
    return list(itertools.combinations([(c, o) for c in CUTS] + [BOB], 2))


def any_pairs():
    """any pick of one option per cut, and her bob: every pair of two different cuts"""
    return [(a, b) for a, b in itertools.combinations(ORDER + [BOB], 2) if a[0] != b[0]]


def short_pairs():
    """every option against every short cut of the short family's round 3"""
    return [(a, b) for a in ORDER for b in SHORTS]


GROUPS = (('set A and her bob', lambda: set_pairs('A')), ('set B and her bob', lambda: set_pairs('B')),
          ('any pick of one option per cut, and her bob', any_pairs), ('any option and any short cut', short_pairs))


def profile(k, f):
    """the hair's width on every third row from row 17"""
    r = region(k, f)
    return ' '.join('%2d' % (np.nonzero(r[y])[0].max() - np.nonzero(r[y])[0].min() + 1) if r[y].any() else ' .'
                    for y in range(17, 44, 3))


def distances():
    print('outer widths on rows 17, 20, 23 ... 41 facing N, and px over her skull per column facing N (the crown line)')
    for k in ORDER + [BOB]:
        print('  %-9s %s   |%s|' % (name(k), profile(k, 'N'), K.crown_line(region(k, 'N'), 'N')))
    print('pairs: px apart / px apart if either may be a pixel larger all round / outer edge px shared / crown px apart')
    for o in OPTS:
        for f in FACINGS:
            print('  set %s %s  %s' % (o, f, '  '.join('%s-%s %d/%d/%d/%d' % ((a[0][:2], b[0][:2]) + pair(a, b, f))
                                                      for a, b in set_pairs(o))))
    for title, pairs in GROUPS:
        for f in FACINGS:
            m, a, b = closest(pairs(), f)
            print('  closest, %s, facing %s: %s and %s, %d px apart, %d with a pixel of size taken out, %d outer edge px '
                  'shared, %d apart on the crown' % ((title, f, name(a), name(b)) + m))
    print('the two options of each cut, px apart, S E N W: ' + '; '.join(
        '%s %s' % (c, ' '.join(str(pair((c, 'A'), (c, 'B'), f)[0]) for f in FACINGS)) for c in CUTS))


# ---- her figure in the locked garments ---------------------------------------------------------------------------------
_BODY = {}


def body(f, top):
    """her bald figure facing f in a garment, in paint order without any hair: (letters, which layer each px shows)"""
    if (f, top) not in _BODY:
        _BODY[(f, top)] = CL.paint(f, [top], hair=False)
    return _BODY[(f, top)]


def dressed(k, f, top):
    """her figure in a garment (its own palette) with the hair over it, on the light ground"""
    ch, who = body(f, top)
    a = np.zeros((C.FH, C.FW, 4), np.uint8)
    a[..., :3] = C.hexrgb(K.GROUND)
    a[..., 3] = 255
    layers = [(np.where(who == 'base', ch, '.'), CL.base_pal()), (np.where(who == top, ch, '.'), CL.item_pal(top)),
              (K.hair(k[0], k[1], f, TABLE), C.PAL['f'])]
    for c, pal in layers:
        r = C.render(c, pal)
        on = r[..., 3] > 0
        a[on] = r[on]
    return a


# ---- checks ---------------------------------------------------------------------------------------------------------
def parts_of(mask):
    """the mask's connected pieces (4 neighbours), each a sorted list of (x, y)"""
    left = {(int(x), int(y)) for y, x in zip(*np.nonzero(mask))}
    out = []
    while left:
        todo = [left.pop()]
        got = []
        while todo:
            x, y = todo.pop()
            got.append((x, y))
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q in left:
                    left.remove(q)
                    todo.append(q)
        out.append(sorted(got))
    return out


def passes(k, f):
    """in front of or behind the shoulder, read off the drawing: the lowest hair row inside her torso's columns"""
    x0, x1 = TORSO[f]
    r = region(k, f)

    def side(a, b):
        ys = np.nonzero(r[:, a:b + 1].any(1))[0]
        low = ys.max() if len(ys) else 0
        return 'behind' if low < 37 else 'on' if low < 39 else 'front'
    return (side(x0, MID_S), side(MID_S + 1, x1)) if f == 'S' else side(x0, x1)


def check_grid(k, f):
    # concepts_hair's own checks (typing, eyes and mouth, lint, the doubled outline) on the grid as typed, its box left
    # out: this family's is longer (BOX). Then the lint again with the edge over the clothes lined
    bad = [b for b in K.check_grid(k[0], k[1], f, PLAIN) if "her head part's box" not in b]
    if any(b.startswith('typing') for b in bad):
        return bad
    if C.lint(worn(k, f)):
        bad.append('fill open to the outside')
    r = region(k, f)
    ys, xs = np.nonzero(r)
    x0, y0, x1, y1 = BOX[f]
    if xs.min() < x0 or ys.min() < y0 or xs.max() > x1 or ys.max() > y1:
        bad.append('outside the family\'s box %s: x %d-%d, y %d-%d' % (BOX[f], xs.min(), xs.max(), ys.min(), ys.max()))
    if len(parts_of(r)) > 1:
        bad.append('the hair is in %d pieces' % len(parts_of(r)))
    # a sliver: a piece of her head (rows 12-35) cut off by the hair, too small to be her face, her ear or her neck
    seen = (K.bald(f) != '.') & ~r
    seen[36:] = False
    bad += ['a sliver of her head past the hair %s' % p for p in parts_of(seen) if len(p) < 6]
    if f in TORSO and passes(k, f) != PASSES[k][f]:
        bad.append('passes her shoulders %s, PASSES says %s' % (passes(k, f), PASSES[k][f]))
    # a hole: the ground closed in by the hair and her figure over her neck and shoulders, in any locked garment
    for top in LOCKED_TOPS:
        b = body(f, top)[0] != '.'
        was = {p for q in parts_of(~b) if len(q) < 40 for p in q}
        for q in parts_of(~(b | r)):
            if len(q) < 40 and min(y for _, y in q) < 39 and not set(q) <= was:
                bad.append('a hole over the %s at %s' % (top, q[:4]))
    return bad


def check(judge=K.JUDGE):
    bad = 0
    if set(MID) != set(ORDER) or set(LINES) != set(ORDER) or set(PASSES) != set(ORDER) or \
            sorted(COLD) != sorted(ORDER + [BOB]):
        print('the concepts are not the four cuts by two options, or the cold sheet does not list each and her bob once')
        bad += 1
    for f in FACINGS:
        n = int((region(BOB, f) != (C.compose([H.item('bob', f)]) != '.')).sum())
        if n:
            print('her bob facing %s: %d px off her locked bob\'s shape' % (f, n))
            bad += 1
    for k in ORDER:
        probs = [(f, p) for f in FACINGS for p in check_grid(k, f)]
        for f, p in probs:
            print(name(k), f, p)
        bad += len(probs) > 0
        past = []
        for f in FACINGS:
            ys = np.nonzero(region(k, f))[0]
            _, by, _, bh = H.head_box(f)
            past.append('%s %d over, %d under' % (f, max(0, by - ys.min()), max(0, ys.max() - (by + bh - 1))))
        if not probs:
            print('%s: typed in order, in the family\'s box, off her eyes and mouth, lint clean, no doubled outline, no '
                  'sliver, no hole over %d garments; S her right %s and her left %s, E %s, W %s; rows past her head box: %s'
                  % (name(k), len(LOCKED_TOPS), PASSES[k]['S'][0], PASSES[k]['S'][1], PASSES[k]['E'], PASSES[k]['W'],
                     ', '.join(past)))
    distances()
    return bad + K.rebuild(judge, FOLDER, review)


# ---- the critic's folder --------------------------------------------------------------------------------------------
def overlay(o, scale=12):
    """one letter's four cuts and her bob laid over one another, per facing: on top each outline in its colour and its own
    sixth of every pixel (a shared edge shows all its colours); under it the coverage: a pixel only one hair covers in its
    colour, by two to five a darker and darker grey"""
    picks = [(c, o) for c in CUTS] + [BOB]
    y0, y1, x0, x1 = CROP
    cw, ch = (x1 - x0) * scale, (y1 - y0) * scale
    out = Image.new('RGBA', (12 + 4 * (cw + 12), 2 * (ch + 24) + 34), (255, 255, 255, 255))
    d = ImageDraw.Draw(out)
    sw, sh = scale // 3, scale // 2
    for j, f in enumerate(FACINGS):
        bl = K.bald(f)
        regs = {k[0]: region(k, f) for k in picks}
        edges = {c: K.border(r) for c, r in regs.items()}
        ox = 12 + j * (cw + 12)
        for panel, what in enumerate(('the outlines', 'covered by one (its colour), two, three, four, all five')):
            oy = 14 + panel * (ch + 24)
            d.text((ox, oy - 12), 'facing %s, set %s and her bob: %s' % (f, o, what), fill=(0, 0, 0, 255))
            for y in range(y0, y1):
                for x in range(x0, x1):
                    px, py = ox + (x - x0) * scale, oy + (y - y0) * scale
                    base = (255, 255, 255) if bl[y, x] == '.' or y > 36 else \
                        (200, 196, 190) if bl[y, x] == 'o' else (232, 229, 224)
                    on = [c for c in regs if regs[c][y, x]]
                    if panel and on:
                        base = COLOUR[on[0]] if len(on) == 1 else \
                            {2: (206, 202, 198), 3: (164, 160, 157), 4: (112, 108, 107), 5: (56, 52, 54)}[len(on)]
                    d.rectangle([px, py, px + scale - 1, py + scale - 1], fill=base)
                    if not panel:
                        for c in on:
                            if edges[c][y, x]:
                                sx, sy = SLOT[c]
                                d.rectangle([px + sx * sw, py + sy * sh, px + sx * sw + sw - 1, py + sy * sh + sh - 1],
                                            fill=COLOUR[c])
    legend(d, picks, out.height - 20)
    return out


def legend(d, picks, y, step=150):
    for i, k in enumerate(picks):
        d.rectangle([12 + i * step, y, 26 + i * step, y + 14], fill=COLOUR[k[0]])
        d.text((32 + i * step, y + 2), name(k), fill=(0, 0, 0, 255))


def edge_sheet(scale=10):
    """the edge lines: per facing, each hair's OUTER edge (where it meets the ground, crown to ends) in its colour at full
    pixel, black where two or more fall on one pixel; set A over set B, her bob in both"""
    y0, y1, x0, x1 = CROP
    cw, ch = (x1 - x0) * scale, (y1 - y0) * scale
    out = Image.new('RGBA', (12 + 4 * (cw + 12), 2 * (ch + 26) + 26), (255, 255, 255, 255))
    d = ImageDraw.Draw(out)
    for b, o in enumerate(OPTS):
        picks = [(c, o) for c in CUTS] + [BOB]
        oy = 16 + b * (ch + 26)
        for j, f in enumerate(FACINGS):
            bl = K.bald(f)
            edges = [(k[0], K.outer(region(k, f), f)) for k in picks]
            ox = 12 + j * (cw + 12)
            d.text((ox, oy - 13), 'facing %s, set %s and her bob: outer edges; black: shared' % (f, o), fill=(0, 0, 0, 255))
            for y in range(y0, y1):
                for x in range(x0, x1):
                    on = [c for c, e in edges if e[y, x]]
                    col = (255, 255, 255) if bl[y, x] == '.' or y > 36 else \
                        (200, 196, 190) if bl[y, x] == 'o' else (232, 229, 224)
                    if on:
                        col = COLOUR[on[0]] if len(on) == 1 else (0, 0, 0)
                    px, py = ox + (x - x0) * scale, oy + (y - y0) * scale
                    d.rectangle([px, py, px + scale - 2, py + scale - 2], fill=col)
    legend(d, [(c, '') for c in CUTS] + [BOB], out.height - 20)
    return out


def closest_sheet(scale=4):
    """the measured closest pair per facing, a row per group of GROUPS. Each cell: the two hairs alone (dark over her head
    in a mid grey) and where they differ (only the first in its colour, only the second in its colour, both dark grey)"""
    y0, y1, x0, x1 = CROP
    tw, th = (x1 - x0) * scale, (y1 - y0) * scale
    cell = 3 * (tw + 4) + 10
    out = Image.new('RGBA', (12 + 4 * cell, len(GROUPS) * (th + 52) + 6), (200, 196, 188, 255))
    d = ImageDraw.Draw(out)
    ink = (40, 36, 44, 255)
    for r, (title, pairs) in enumerate(GROUPS):
        oy = 6 + r * (th + 52)
        for j, f in enumerate(FACINGS):
            m, a, b = closest(pairs(), f)
            ra, rb = region(a, f), region(b, f)
            ox = 12 + j * cell
            d.text((ox, oy), 'facing %s, %s:' % (f, title), fill=ink)
            d.text((ox, oy + 12), '%s and %s, %d px apart' % (name(a), name(b), m[0]), fill=ink)
            d.text((ox, oy + 24), '(%d if one may be a pixel larger all round; %d outer edge px shared)' % m[1:3], fill=ink)
            diff = K.outline_only(None, f)
            diff[ra & ~rb, :3] = COLOUR[a[0]]
            diff[rb & ~ra, :3] = COLOUR[b[0]]
            diff[ra & rb, :3] = (60, 56, 58)
            for i, t in enumerate((K.outline_only(ra, f), K.outline_only(rb, f), diff)):
                im = Image.fromarray(t[y0:y1, x0:x1], 'RGBA').resize((tw, th), Image.NEAREST)
                out.alpha_composite(im, (ox + i * (tw + 4), oy + 38))
    return out


def review(out):
    os.makedirs(out, exist_ok=True)

    def save(im, fn):
        im.save(os.path.join(out, fn))
    frames = {k: [K.on_ground(worn(k, f)) for f in FACINGS] for k in ORDER + [BOB]}
    context = [K.on_ground(K.bald(f)) for f in FACINGS]
    # the cold sheet: the eight options and her bob in a fixed mixed order, numbered only
    for s in (1, 4):
        save(K.labelled([frames[k] for k in COLD], ['%d' % (i + 1) for i in range(len(COLD))], s,
                        crop=None if s == 1 else CROP, lw=24), 'cold_%dx.png' % s)
    # the line-up: her bob first, each cut's two options, her bald head as context last
    order = [BOB] + ORDER
    labs = ['bob (locked)'] + [name(k) for k in ORDER]
    rows = [frames[k] for k in order] + [context]
    for s in (1, 4):
        save(K.labelled(rows, labs + ['bald'], s, lw=84), 'lineup_%dx.png' % s)
    save(K.labelled(rows, labs + ['bald'], 4, crop=CROP, lw=84), 'heads_4x.png')
    # each letter's four cuts under her bob
    for o in OPTS:
        ks = [BOB] + [(c, o) for c in CUTS]
        save(K.labelled([frames[k] for k in ks], ['bob (locked)'] + [name(k) for k in ks[1:]], 4, crop=CROP, lw=84),
             'set_%s_4x.png' % o)
    # the outline alone: her bob, the eight, the short family's four, her bare head
    ks = order + list(SHORTS_SHOWN)
    sil = [[K.outline_only(region(k, f), f) for f in FACINGS] for k in ks] + [[K.outline_only(None, f) for f in FACINGS]]
    labs2 = labs + ['(%s)' % name(k) for k in SHORTS_SHOWN] + ['bald']
    for s in (1, 4):
        save(K.labelled(sil, labs2, s, crop=CROP, lw=84), 'outline_only_%dx.png' % s)
    for o in OPTS:
        save(overlay(o), 'overlay_%s.png' % o)
    save(edge_sheet(), 'edge_lines.png')
    save(closest_sheet(), 'closest_pairs.png')
    # every option over three locked garments
    cols = ['%s %s' % (t, f) for t in TOPS_SHOWN for f in FACINGS]
    save(K.labelled([[dressed(k, f, t) for t in TOPS_SHOWN for f in FACINGS] for k in ORDER], [name(k) for k in ORDER], 3,
                    crop=(12, 46, 2, 46), cols=cols), 'over_tops_3x.png')


def show(cut, opt, f):
    k = (cut, '' if cut == 'bob' else opt)
    ch, h = worn(k, f), K.hair(k[0], k[1], f, TABLE)
    print('    ' + ''.join(str(x // 10) for x in range(C.FW)))
    print('    ' + ''.join(str(x % 10) for x in range(C.FW)))
    for y in range(12, 46):
        # the hair in its own letters (o, D); under it her bald frame in lower case, her own outline as '+'
        print('%2d  %s' % (y, ''.join(h[y, x] if h[y, x] != '.' else '.' if ch[y, x] == '.' else
                                      '+' if ch[y, x] == 'o' else ch[y, x].lower() for x in range(C.FW))))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check(sys.argv[2] if len(sys.argv) > 2 else K.JUDGE) else 0)
    elif cmd == 'review':
        review(sys.argv[2])
    elif cmd == 'show':
        show(*sys.argv[2:5])
