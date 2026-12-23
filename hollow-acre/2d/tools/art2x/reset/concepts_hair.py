#!/usr/bin/env python3
"""concepts_hair.py: concept-first SILHOUETTE thumbnails for HER four short hairs (P1 B6 hair, restarted concept first).

    python3 -I concepts_hair.py check [judge dir]       every grid of the three rounds typed right (rows in order, no
                                                        overlap), inside her head part's box, off her eyes and mouth,
                                                        lint clean on her idle frame 0, no doubled outline; prints round
                                                        1's notches and outline distances (each option set, the worst of
                                                        the 81 picks, the parked round 3 hairs measured the same way),
                                                        round 2's and round 3's crown lines, crown and outline distances
                                                        and closest pairs; then REBUILDS the three critic folders into
                                                        scratch folders and compares them byte for byte with <judge dir>/
                                                        her_hair_concepts_r1, _r2 and _r3 (the hand-written briefs left
                                                        out). Exit 1 on a problem
    python3 -I concepts_hair.py review <folder>         round 1's critic folder (below)
    python3 -I concepts_hair.py review2 <folder>        round 2's critic folder (ROUND 2, below)
    python3 -I concepts_hair.py review3 <folder>        round 3's critic folder (ROUND 3, below)
    python3 -I concepts_hair.py show <cut> <opt> <S|E|N|W> [r1|r2|r3]   one grid as letters with a ruler (for
                                                        typing); round 2 by default (opt A, A2, B or B2); r1 for round
                                                        1's A-C; r3 for round 3's crop and pixie A3, B3

Why: the woman's four short hairs (short, crop, pixie, buzz) were PARKED after three rounds and three drills
(OWNER_QUEUE decision 16). Both final critics named one cause: short, crop and pixie shared ONE notched crown silhouette
from the side and from behind, so the cuts were never designed apart, and pixel polish cannot fix a silhouette. So, as
the man's costume (concepts_m.py) and her front and back swings (concepts_fb.py) went, hair restarts concept first: flat
four-facing silhouettes, THREE options per cut, a blind critic picks the clearest, then pixels.

THE RULE THIS ROUND TESTS: every cut has its own outline from EVERY side, so no two cuts share a crown, a side or a back
shape. Each cut is built round one vocabulary that holds in all four facings, and each option varies something real
inside it (where the volume sits, the nape's line, the sideburn, the fringe's angle, the one-sided asymmetry):
  SHORT  one-sided LENGTH: her right side long (over the ear to the jaw or a long piece before it), her left tucked
         behind the ear; from behind the hem runs on a slant; side on her right is long, her left close with the ear
         out.
  CROP   HIGH AND OPEN: the volume on top (tufts or a sweep, 2 px over the skull), the sides and back close (0-1 px),
         BOTH EARS FULLY OUT, the face open, one softer longer piece; from behind the nape tapers narrower than her
         head, with skin either side.
  PIXIE  LOW AND WISPY: a smooth crown (2 px over the top, 1 at the sides), a long diagonal fringe, the hair over the
         TOPS of the ears (option B tries them out), wisps breaking the LOWER outline (before the ears, at the nape),
         the lowest nape of the four.
  BUZZ   THE SKULL ITSELF: 1 px over it (2 on the crown at most), a soft hairline (no outline across the forehead), the
         ears out, the nape high on the neck. Never bare skin (STANDARD §7).

What a thumbnail is: FLAT SHAPES. One hair value (her bob's base step D, which the dyes recolour) inside ONE outline all
round in the fixed reset outline o (#2e1a01; decision 16, as Sun Haven's wigs do), worn over her bald head
(hair_f.BALD) and her locked face and figure (her idle frame 0, read through hair.frame), on a plain light ground. No
light, no clumps, no shine: the shape alone.
How a grid is typed: one row per frame row, 'y x0-x1 x2-x3 ...' (frame coordinates, inclusive runs; a lone 'x' is one
pixel): every pixel of the shape typed by hand, the runs never overlapping. The outline is the shape's own border
recoloured (no pixel added or moved): a shape pixel with a 4-neighbour on the ground is o; one that touches her head's
own outline (the skull's edge, an eye's lid line, the ear's join, the jaw) stays fill and lets her line be the edge
(LESSONS "where the hair ends on her head's own outline, end it in fill"), so no two dark lines run side by side; one
that touches only her skin is o, except in a soft cut (the buzz), whose hairline is a soft edge of fill. A line
'o x,y ...' or 'D x,y ...' forces those pixels to the outline or the fill. Margin notes after '|'. Every grid stays
in her head part's box (hair.head_box), as a hair item must.

Measured first (Sun Haven's short PLAYER wigs, player_clothing_worn_FBLR/wigs, F R B L at native size, flat; STUDY AND
MEASURE ONLY, nothing traced, copied or kept here). Width profile from the top down (the top row, a quarter, half and
three quarters of the way down, the bottom row) and the hem:
  wig (front size)       back: widths, hem                       front                        side
  Student Windswept      7 21 20 20 4: narrows to a rounded V    one swept mass; one lock     the crown's tips point
    (25x22)              point at the nape, tips on the crown    hooks in to the jaw, the     FORWARD; a lock before
                                                                 other side a short point     the ear; a smooth back
  Snow Day Windswept     3 23 27 27 6: a BELL, the hem ragged    a swept top; ragged locks    the tips sweep BACK;
    (32x28)              (rows alternating 0/1 across)           2-3 deep down both sides     a ragged hem
  Pop Sensation Cool     6 26 30 29 4: a wide square, an M hem   a shaggy square notched      a ragged box
    (30x29)              (low at both sides, up in the middle)   all round
  Pop Sensation Emo      2 27 26 22 10: a rectangle, a LEVEL     a spiky crown, long locks    spikes up and back
    (29x30)              hem
  Elvish Bob (33x28)     8 30 28 26 8: round, a level notched    locks curving in to the      a bob hooking forward
                         hem                                     chin
  Pop Sensation Weeb     10 22 24 31 13: a BELL flaring at both  a dome over flicks out at    a fringe peak forward,
    (34x28)              lower corners, a level hem              the jaw                      a flick back below
  Heartthrob (side       13 25 31 32 1: widening, a ragged hem   (no front)                   the tips sweep back and
    31x27)                                                                                    down
What it says: no two short wigs share a back. Each has its own width profile (narrowing to a point, straight down to a
level or M hem, widening into a bell) and its own hem line, and its side view says which way the hair goes (tips
forward, swept back, a dome with a forward peak). They are 25-34 px wide, 2-7 px of hair each side of a face about
20 px wide (the salon view), and only 21-30 tall: the volume sits at the SIDES, not on the crown.

ROUND 2 (CONCEPTS2, judge/her_hair_concepts_r2). Round 1's blind critic picked short A (5.0), crop B (5.0), pixie B
(5.0) and buzz A (4.0), and found the four could NOT be told apart by outline alone: all four shared ONE CROWN in every
facing (each stood 2 px over her skull on the same rows) and differed only at the hem. Blocking: short A's flick a wing
at shoulder height (S, N); buzz A side on a straight diagonal hairline (a swim cap). Its first fix: each pick its own
CROWN LINE within the 2 px allowance. So round 2 refines the four picks, one shape change each, and adds one
alternative per cut (A2, B2) that pushes the crown difference further: eight options.
Measured first (the same wigs' CROWN LINES: the top line across the width, where its highest point sits, how wide the
plateau within a row of the top, how fast it falls; F R B L, flat):
  front   Student Windswept the peak a little off centre (36-60 % of the width), its plateau wide (28-76 %), one side
          falling 11 rows and the other 8; Snow Day Windswept a NARROW central peak (47-53 %) falling 18 rows each side;
          Pop Sensation Cool and Elvish Bob an M (two bumps over a 1-2 row dip in the middle); Emo the peak at ONE SIDE
          (27-31 %); Weeb a long FLAT plateau (32-64 %); Starlight Streak the peak right of centre (40-69 %)
  side    (face to the right) Snow Day the peak at the FRONT (61-71 %), Student just in front of centre (50-65 %), Weeb a
          wide flat top (25-70 %), Heartthrob centre-back (35-52 %), Emo, Battle Exchange and E-Battler at the BACK
          (24-28 %, 30-43 %, 29-41 %)
  back    the front's line mirrored: Student 40-64 %, Snow Day a narrow 44-50 %, Emo at one side, Weeb and Heartthrob a
          wide flat top (28-77 %)
What it says: no two wigs share a crown line either. Each puts its top's volume in its own place (the middle, one side;
the front, the back) and its own shape (a narrow peak, a wide plateau, an M, a slope), held the same way round the head
(the back mirrors the front, the side says front or back). At her size (the top may stand 2 px over her skull) that is
a choice of 0, 1 or 2 px per part of the crown, so each cut takes its own place:
  BUZZ   0: the skull itself, everywhere (1 px inside every other cut).
  SHORT  1 all round (less volume than round 1), the weight LOW: her right side from the temple to the jaw, side on
         the lower back of the head.
  CROP   a SLOPE: 2 px (and a rounded corner) high over her right temple, down across the crown to 1 and to her skull
         on her left; side on the lift at the FRONT of the crown, the back close; from behind the lift on her right.
  PIXIE  2 over the crown, fullest at the BACK (side on highest behind, the front 1 px over), closing in to a close nape.
The crown is measured as the rows 16-23 (the top to the temples); check prints each pick's height over her skull per
column, the crown and outline distances per pair, the outline pixels two cuts share on the crown, and the closest pair
per facing (the four refined picks, the four alternatives, and any pick of one option per cut).

ROUND 3 (CONCEPTS3, judge/her_hair_concepts_r3): crop and pixie only. Round 2's blind critic picked short A 5.5, crop B
5.0, pixie B2 5.5 and buzz A 5.0; short A and buzz A went to pixels (hair_f.py, another artist), so here they are FIXED
context drawn from CONCEPTS2, never redrawn. The four were told apart by outline facing S and E, but E only by a 1 px
bump between crop and pixie, N not at all (pixie and buzz a larger and a smaller ball) and W not at all (crop and pixie
the same rounded cap: her clipped side hides the lift). Its changes: the crop a WEDGE rising 2 px over 4 px instead of
the front knob and temple curl (a quiff facing S and E, a lopsided egg from behind); the pixie's long fringe side
carried ROUND THE BACK (her right ear covered, her left out) with STAGGERED nape tufts (no mirrored notches, not a ball
from behind, not a mushroom side on); crop and pixie apart facing E and W, and the pixie from the buzz facing N, by
SHAPE, not by a 1 px bump. Two options per cut: A3 refines the round 2 pick, B3 is a bolder alternative.
Round 3's shapes: the crop low at the back and on her left, high and flat over the front and her right, the ears out,
the nape level and high; the pixie high at the back of the crown, longest at the front of her right side and climbing
to short staggered tufts at the nape, the right ear under hair and the left ear out, so from behind it is lopsided where
the buzz is round. check prints round 3's crown lines and, for each of the two sets (each with short A and buzz A), the
distances per pair, the three named pairs (crop and pixie facing E and W, pixie and buzz facing N) and the closest pair
per facing.
"""
import os, sys, itertools, tempfile, filecmp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import hair as H          # read only: her bald idle frame 0 (hair.frame), her head part's box, the doubled test
import hair_f as HF       # read only: the parked round 3 hairs, measured the same way for the record

GROUND = '#e4dfd6'                  # the plain light ground (concepts_fb.GROUND)
FACINGS = 'SENW'
CUTS = ('short', 'crop', 'pixie', 'buzz')
OPTS = 'ABC'
FILL = 'D'                          # her hair's base step: the one hair value
OUTLINE = 'o'                       # the fixed reset outline #2e1a01
JUDGE = os.path.join(HERE, '..', 'judge')
FOLDER = 'her_hair_concepts_r1'
# the outline-alone views: the hair in one dark tone over her head in a mid grey, no face
SIL_HAIR, SIL_HEAD = '#2a2530', '#9b9389'
# the overlay: one colour per cut, each drawing its outline in its own quarter of every pixel
CUT_COLOUR = {'short': (209, 73, 91), 'crop': (46, 134, 171), 'pixie': (59, 178, 115), 'buzz': (142, 107, 191)}
QUARTER = {'short': (0, 0), 'crop': (1, 0), 'pixie': (0, 1), 'buzz': (1, 1)}
# rows of the frame by part of the head, for the outline distances: the crown, the sides (temples to the ears), below
ZONES = (('crown', 16, 22), ('sides', 22, 30), ('lower', 30, 41))
# the cold sheet's fixed order (numbered 1-12, so the critic reads each option before knowing what it is meant to be)
COLD = [('pixie', 'B'), ('short', 'A'), ('buzz', 'C'), ('crop', 'B'), ('short', 'C'), ('pixie', 'A'),
        ('crop', 'C'), ('buzz', 'A'), ('short', 'B'), ('crop', 'A'), ('buzz', 'B'), ('pixie', 'C')]
# round 2: round 1's four picks refined, and one alternative each that pushes the crown difference further
FOLDER2 = 'her_hair_concepts_r2'
REFINED = (('short', 'A'), ('crop', 'B'), ('pixie', 'B'), ('buzz', 'A'))
ALTERNATIVE = (('short', 'A2'), ('crop', 'B2'), ('pixie', 'B2'), ('buzz', 'A2'))
ORDER2 = [k for pair in zip(REFINED, ALTERNATIVE) for k in pair]
COLD2 = [('crop', 'B2'), ('buzz', 'A'), ('short', 'A2'), ('pixie', 'B'), ('buzz', 'A2'), ('crop', 'B'),
         ('pixie', 'B2'), ('short', 'A')]
CROWN = (16, 24)                    # the crown's rows: her hair's top (16) to the temples (23)
# round 3: crop and pixie only, two options each, beside round 2's short A and buzz A, fixed (gone to pixels)
FOLDER3 = 'her_hair_concepts_r3'
FIXED = (('short', 'A'), ('buzz', 'A'))
OPTS3 = (('crop', 'A3'), ('crop', 'B3'), ('pixie', 'A3'), ('pixie', 'B3'))
SETS3 = (('refined', (('short', 'A'), ('crop', 'A3'), ('pixie', 'A3'), ('buzz', 'A'))),
         ('bolder', (('short', 'A'), ('crop', 'B3'), ('pixie', 'B3'), ('buzz', 'A'))))
COLD3 = [('pixie', 'B3'), ('crop', 'A3'), ('pixie', 'A3'), ('crop', 'B3')]
NAMED3 = (('E', 'crop', 'pixie'), ('W', 'crop', 'pixie'), ('N', 'pixie', 'buzz'))

# ---- the concepts: every row typed by hand ------------------------------------------------------------------------
# Her head, for typing (frame coordinates). Facing S: the skull's outline from row 18 (x19-28) to x12-35 at the ears
# (rows 27-30: her right ear x12-14, her left x33-35); her eyes x17-22 and x26-30, their top outline on row 27, so a
# fringe ends on row 25 over the eyes (26 between them or at the temples). Facing N: x12-34 at the ears (rows 27-29),
# the neck x21-27 from row 34. Facing E: the face to screen right, the ear x20-25 rows 27-30, the eye x28-30, the back
# of the skull x15-16, the box ends on row 37. Facing W: the face to screen left, the eye x19-21, the ear x25-29 rows
# 26-30, the back of the skull x33-34. Facing S and E show her RIGHT side long for the short cut (screen left facing S,
# the near side facing E); facing N and W her left (tucked) side.
CONCEPTS = {
    ('short', 'A'): {
        'line': 'flick out: a swept fringe from her left parting to her right temple; her right side over the ear to '
                'the jaw, flicking down and out below it (1 out per 2 down); her left side tucked behind the ear, the '
                'ear out. From behind a slanting hem, high behind her left ear, low to the flick on her right. Side '
                'on her right side long to the jaw, its tip back under it; her left close with the ear out.',
        'soft': False,
        'S': """
16 20-27
17 17-30
18 15-31
19 14-32
20 13-33
21 12-33
22 11-34
23 11-27 31-34
24 11-24 32-34
25 11-21 33-34
26 10-17 33-35
27 10-16
28 10-15
29 10-15
30 10-15
31 10-15
32 10-15
33 10-15
34 10-14
35 9-13
36 8-11
37 7-9
38 7-8
""",
        'E': """
16 19-26
17 16-29
18 15-31
19 14-32
20 14-33
21 13-33
22 13-34
23 13-34
24 13-33
25 13-31
26 13-29
27 13-26
28 13-25
29 13-25
30 13-25
31 14-25
32 14-25
33 15-25
34 16-24
35 16-22
36 15-19
37 14-16
""",
        'N': """
16 19-26
17 16-29
18 15-31
19 14-32
20 13-33
21 13-34
22 12-35
23 12-35
24 12-35
25 12-35
26 12-36
27 14-36
28 14-36
29 14-36
30 14-36
31 15-36
32 16-36
33 19-36
34 23-36
35 28-37
36 34-38
37 36-39
38 38-39
""",
        'W': """
16 21-28
17 18-31
18 17-33
19 17-34
20 16-35
21 15-35
22 15-35
23 16-35
24 17-35
25 21-35
26 31-35
27 31-35
28 31-35
29 31-35
30 31-34
31 30-34
32 29-33
33 28-33
34 29-33
35 30-33
36 31-33
37 32-33
""",
    },
    ('short', 'B'): {
        'line': 'earlobe flick, lifted crown: the crown lifted at her parting (the top peaks over her left eye), a '
                'steeper fringe; her right side shorter, flicking out at the earlobe, the jaw clear; her left tucked, '
                'the ear out. From behind the flick at ear height on one side over a nape tapering to the middle. '
                'Side on her right side ends at the earlobe.',
        'soft': False,
        'S': """
16 23-30
17 18-31
18 16-32
19 14-33
20 13-33
21 12-33
22 12-34
23 12-28 31-34
24 12-25 32-34
25 11-22 33-34
26 11-18 33-35
27 11-16
28 11-16
29 11-15
30 10-14
31 9-12
32 8-10
33 8
""",
        'E': """
16 20-27
17 17-30
18 15-31
19 14-32
20 13-33
21 13-33
22 13-34
23 13-34
24 13-33
25 13-31
26 13-29
27 13-26
28 13-26
29 13-25
30 14-25
31 15-24
32 16-18 21-23
33 17 22
""",
        'N': """
16 16-23
17 15-28
18 14-30
19 13-32
20 13-33
21 13-34
22 12-34
23 12-34
24 12-34
25 12-35
26 12-35
27 14-35
28 14-35
29 15-35
30 15-36
31 16-30 34-37
32 18-28 36-38
33 20-26 38
""",
        'W': """
16 19-26
17 17-31
18 16-33
19 15-34
20 14-35
21 14-36
22 14-36
23 15-36
24 17-35
25 20-35
26 31-35
27 31-35
28 31-35
29 31-35
30 30-35
31 30-34
32 29-34
33 28-33
34 27-32
35 28-31
""",
    },
    ('short', 'C'): {
        'line': 'long front piece, stacked back: the length only in front of her right ear, a 3 px piece from the '
                'fringe down past the cheek to the jaw, flicking out, the ear showing behind it; the back cut short '
                'and stacked, fullest at the crown, close at the nape; her left side close, the ear out. From behind '
                'a slant down to the piece, whose end shows under her right ear.',
        'soft': False,
        'S': """
16 19-28
17 17-30
18 15-32
19 14-33
20 13-33
21 13-33
22 13-33
23 13-27 31-34
24 13-24 32-34
25 13-21 33-34
26 13-18 33-34
27 14-16
28 14-16
29 14-16
30 14-16
31 14-16
32 13-16
33 12-15
34 11-14
35 10-12
36 9-10
""",
        'E': """
16 19-26
17 16-29
18 15-31
19 14-32
20 13-33
21 13-33
22 13-34
23 13-34
24 14-33
25 14-31
26 15-29
27 15-19 24-26
28 15-19 24-26
29 15-19 24-26
30 16-19 25-26
31 16-18 25-26
32 17-18 25-27
33 18-19 25-27
34 26-27
""",
        'N': """
16 19-27
17 16-30
18 15-31
19 14-32
20 14-33
21 13-33
22 13-34
23 12-34
24 13-34
25 14-34
26 14-35
27 14-35
28 14-35
29 15-35
30 15-35
31 16-35
32 18-34
33 20-26 32-35
34 33-36
35 34-36
36 35
""",
        'W': """
16 21-28
17 18-32
18 16-34
19 15-36
20 14-37
21 14-37
22 14-37
23 15-37
24 17-36
25 20-35
26 31-35
27 31-34
28 31-34
29 31-34
30 30-33
31 30-32
32 29-31
33 28-30
""",
    },
    ('crop', 'A'): {
        'line': 'tousled top, soft fringe: two tufts up on the crown (2 px over), the sides and back close, both ears '
                'out, a soft fringe point over her right brow; the nape tapering to a V. Side on the soft piece hangs '
                'forward over the brow and the close back steps in under the top.',
        'soft': False,
        'S': """
16 20-23 26-27
17 17-30
18 15-32
19 15-32
20 14-33
21 14-33
22 14-33
23 14-25 30-33
24 14-23 31-33
25 14-16 19-22 32-33
26 14-16 32-33
27 15-16 31-32
28 15
""",
        'E': """
16 20-23 26-27
17 18-30
18 16-32
19 15-32
20 14-33
21 14-33
22 15-33
23 15-34
24 15-26 31-34
25 15-24 32-34
26 15-24
27 15-19 25-26
28 15-19 25
29 15-19
30 16-19
31 16-18
32 17-18
33 18-19
34 19
""",
        'N': """
16 19-20 23-26
17 16-30
18 15-31
19 14-32
20 14-32
21 14-32
22 14-32
23 14-32
24 14-32
25 14-32
26 14-32
27 15-31
28 16-30
29 17-29
30 18-28
31 19-27
32 20-26
33 21-25
34 22-24
35 23
""",
        'W': """
16 21-22 25-28
17 18-31
18 17-33
19 17-34
20 16-35
21 16-35
22 16-34
23 16-34
24 17-34
25 20-34
26 23-24 30-34
27 23-24 30-33
28 23 30-33
29 30-33
30 30-32
31 29-32
32 29-31
33 28-30
34 27-28
""",
    },
    ('crop', 'B'): {
        'line': 'swept to her right, temple curl: the top swept toward her right side (2 px fuller there, close on '
                'her left), the forehead open, a soft curl at her right temple in front of the ear, both ears out; '
                'from behind the fuller side and a nape in two points. Side on (her right) the swept ends over the '
                'temple and the curl.',
        'soft': False,
        'S': """
16 20-29
17 17-31
18 15-32
19 14-33
20 13-33
21 13-33
22 13-33
23 13-20 29-33
24 13-16 31-33
25 14-16 32-33
26 14-17 32-33
27 15-17 31-32
28 16-17
29 17
""",
        'E': """
16 19-27
17 17-30
18 15-32
19 14-33
20 14-33
21 13-33
22 13-33
23 14-32
24 14-24 27-30
25 15-24 28-29
26 15-24 26-27
27 15-19 25-27
28 15-19 25-26
29 15-19 26
30 16-19
31 16-18
32 17-19
33 18-19
34 18
""",
        'N': """
16 18-27
17 16-30
18 15-31
19 14-32
20 14-33
21 14-34
22 14-34
23 14-34
24 14-33
25 14-32
26 14-32
27 15-31
28 16-30
29 17-29
30 18-28
31 18-22 24-28
32 19-21 25-27
33 20 26
""",
        'W': """
16 20-25 28-30
17 18-31
18 17-33
19 17-34
20 16-34
21 16-34
22 16-34
23 16-34
24 17-34
25 20-34
26 23-24 30-34
27 23-24 30-33
28 30-33
29 30-33
30 30-32
31 29-32
32 29-31
33 28-30
34 28
""",
    },
    ('crop', 'C'): {
        'line': 'brushed forward, piece at her left temple: the top brushed forward (side on its front stands 2-3 px '
                'over the brow and falls soft over it), a short front from her parting, a soft longer piece down her '
                'left temple in front of the ear, both ears out; from behind a close back tapering to a short rounded '
                'nape.',
        'soft': False,
        'S': """
16 20-27
17 17-30
18 15-32
19 15-32
20 14-33
21 14-33
22 14-33
23 14-17 22-33
24 14-15 26-33
25 14-15 29-33
26 14 31-33
27 31-32
28 32
""",
        'E': """
16 21-27
17 18-30
18 16-32
19 15-33
20 15-34
21 15-34
22 15-34
23 15-34
24 15-28 31-34
25 15-26 32-33
26 15-24
27 15-19
28 15-19
29 16-19
30 16-19
31 17-19
32 18-19
33 19
""",
        'N': """
16 19-27
17 16-30
18 15-31
19 14-32
20 14-32
21 14-32
22 14-32
23 14-32
24 14-32
25 14-32
26 14-32
27 15-31
28 16-30
29 17-29
30 18-28
31 19-27
32 20-26
33 21-25
""",
        'W': """
16 20-26
17 17-30
18 16-32
19 15-33
20 15-34
21 15-34
22 15-34
23 15-34
24 17-34
25 19-34
26 21-24 30-34
27 22-24 30-33
28 22-23 30-33
29 22 30-33
30 30-32
31 29-32
32 29-31
33 28-30
34 28
""",
    },
    ('pixie', 'A'): {
        'line': 'diagonal fringe to the cheekbone, wisps forward: a smooth close crown (1 px), a long diagonal fringe '
                'from her left parting past her right brow to a point on the cheekbone; the hair over the tops of the '
                'ears, a wisp before each ear pointing down onto the cheek; from behind three nape wisps of uneven '
                'length. Side on the fringe a gentle diagonal from the brow down to the cheekbone.',
        'soft': False,
        'S': """
16 20-27
17 17-30
18 16-31
19 15-32
20 14-33
21 14-33
22 13-34
23 13-28 32-34
24 13-25 33-34
25 13-22 33-34
26 12-17 32-35
27 13-14 15-16 32-33 34-35
28 13 15-16 32 34
29 16 32
30 16
""",
        'E': """
16 19-26
17 17-28
18 16-29
19 15-30
20 14-31
21 14-31
22 14-32
23 14-33
24 14-33
25 14-32
26 14-30
27 14-27
28 14-19 21-22 24-26
29 14-19 25-26
30 15-19 25-26
31 15-19 26
32 16-19
33 17-20
34 18-21
35 18-19 21-23
36 22-23
37 23
""",
        'N': """
16 20-26
17 17-29
18 16-30
19 15-31
20 14-32
21 14-32
22 13-33
23 13-33
24 13-33
25 13-33
26 12-34
27 12-13 15-31 33-34
28 13 15-31 33
29 15-31
30 15-31
31 15-31
32 16-30
33 17-29
34 19-28
35 20-21 23-25 27-28
36 23-24
37 24
""",
        'W': """
16 23-30
17 21-32
18 20-33
19 19-34
20 18-35
21 17-35
22 17-35
23 16-35
24 17-35
25 19-35
26 21-35
27 22-24 26-27 30-35
28 22-24 30-35
29 23-24 30-35
30 23 30-34
31 30-34
32 30-33
33 29-32
34 28-31
35 26-27 29-30
36 25-26 29
37 25
""",
    },
    ('pixie', 'B'): {
        'line': 'steep long fringe, fuller back, long V nape: the fringe steeper and longer (to the jaw line on her '
                'right), wisps hanging straight down before the ears, the crown fuller toward the back; from behind a '
                'long V nape ending in two wisps.',
        'soft': False,
        'S': """
16 20-27
17 17-30
18 16-31
19 15-32
20 14-33
21 14-33
22 13-33
23 13-30 33
24 13-28 33
25 13-25 33
26 13-17 22-23 33-34
27 14-16
28 14-16
29 14-16
30 15-16
31 15-16
32 16
""",
        'E': """
16 18-25
17 16-28
18 14-29
19 13-30
20 13-31
21 13-31
22 13-32
23 13-32
24 14-32
25 14-31
26 14-30
27 14-19 25-27
28 14-19 25-27
29 14-19 25-26
30 15-19 25-26
31 15-19 25-26
32 16-19 26
33 17-20
34 18-21
35 19-22
36 20-21
37 21
""",
        'N': """
16 19-27
17 16-30
18 15-31
19 14-32
20 13-33
21 13-33
22 13-33
23 13-33
24 13-33
25 14-32
26 14-32
27 14-32
28 14-32
29 14-32
30 14 16-30 32
31 16-30
32 17-29
33 18-28
34 19-27
35 20-22 25-26
36 21-22 25
37 21
""",
        'W': """
16 22-29
17 20-32
18 18-34
19 17-35
20 17-36
21 17-36
22 16-36
23 16-36
24 17-35
25 18-35
26 20-24 30-35
27 21-24 30-35
28 22-24 30-34
29 22-24 30-34
30 23-24 30-34
31 23 30-33
32 30-33
33 29-32
34 28-31
35 27-30
36 26-27 29
37 26
""",
    },
    ('pixie', 'C'): {
        'line': 'shallow fringe, short wispy nape: a shallow side-swept fringe ending at her right temple, the crown '
                'lifted a pixel on top, short wisps before the ears; from behind a nape of four short points in a '
                'row, two of them longer.',
        'soft': False,
        'S': """
16 21-26
17 18-30
18 17-31
19 16-32
20 15-32
21 14-33
22 14-33
23 13-29 32-34
24 13-24 33-34
25 13-19 33-34
26 12-16 32-35
27 13-15 32-34
28 14-15 33
""",
        'E': """
16 17-22
17 16-27
18 15-29
19 14-30
20 14-31
21 14-32
22 14-33
23 14-33
24 14-32
25 14-30
26 14-28
27 14-26
28 14-19 24-25
29 14-19
30 14-19
31 15-19
32 16-20
33 17-18 20-21
34 18
""",
        'N': """
16 20-25
17 17-29
18 16-30
19 15-31
20 14-32
21 14-32
22 13-33
23 13-33
24 13-33
25 13-33
26 12-34
27 12-34
28 13-33
29 14-32
30 14-32
31 15-31
32 16-30
33 17-29
34 18-19 21-23 25-26 28
35 22 25
""",
        'W': """
16 27-32
17 23-33
18 21-34
19 20-35
20 19-35
21 18-35
22 17-35
23 17-35
24 18-35
25 20-35
26 22-35
27 23-35
28 24-25 30-35
29 30-35
30 30-34
31 30-34
32 29-33
33 27-28 30-32
34 28 31
""",
    },
    ('buzz', 'A'): {
        'line': 'even: 1 px over the skull everywhere, a soft rounded hairline (no outline across the forehead), '
                'short pointed sideburns, the outline stepping in above each ear, a level nape high on the neck.',
        'soft': True,
        'S': """
17 19-28
18 17-30
19 16-31
20 15-32
21 14-33
22 14-33
23 13-19 28-34
24 13-16 31-34
25 13-15 32-34
26 13-15 32-34
27 15 32
""",
        'E': """
17 19-26
18 17-28
19 16-29
20 15-30
21 15-30
22 14-29
23 14-28
24 14-27
25 14-26
26 14-25
27 14-19 25
28 14-19
29 14-19
30 15-19
31 15-20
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
26 13-33
27 14-32
28 14-32
29 14-32
30 14-32
31 15-31
""",
        'W': """
17 23-30
18 21-32
19 20-33
20 19-34
21 19-34
22 20-34
23 21-35
24 22-35
25 23-35
26 24-35
27 24 30-35
28 30-35
29 30-35
30 30-34
31 29-34
""",
    },
    ('buzz', 'B'): {
        'line': 'soft crown, dipped nape: 2 px on the crown fading to 1 at the sides, a soft point at the middle of '
                'the hairline, the nape level with a soft dip in the middle.',
        'soft': True,
        'S': """
17 19-28
18 17-30
19 16-31
20 15-32
21 14-33
22 14-33
23 13-34
24 13-16 22-25 31-34
25 13-15 32-34
26 13-15 32-34
27 15 32
""",
        'E': """
16 20-25
17 18-27
18 17-28
19 16-29
20 15-30
21 15-30
22 14-29
23 14-28
24 14-27
25 14-26
26 14-25
27 14-19 25
28 14-19
29 14-19
30 15-19
31 15-20
32 16-20
33 18-20
""",
        'N': """
16 20-26
17 18-28
18 17-29
19 16-30
20 15-31
21 14-32
22 14-32
23 13-33
24 13-33
25 13-33
26 13-33
27 14-32
28 14-32
29 14-32
30 14-32
31 15-31
32 16-21 25-30
""",
        'W': """
16 24-29
17 22-31
18 21-32
19 20-33
20 19-34
21 19-34
22 20-34
23 21-35
24 22-35
25 23-35
26 24-35
27 24 30-35
28 30-35
29 30-35
30 30-34
31 29-34
32 28-33
33 28-31
""",
    },
    ('buzz', 'C'): {
        'line': 'longer sideburns, rounded nape: 1 px over, the hairline at the temples running down into longer '
                'pointed sideburns, the nape a rounded U.',
        'soft': True,
        'S': """
17 19-28
18 17-30
19 16-31
20 15-32
21 14-33
22 14-33
23 13-34
24 13-17 30-34
25 13-16 31-34
26 13-16 31-34
27 14-16 31-33
28 15-16 31-32
29 16 31
""",
        'E': """
17 19-26
18 17-28
19 16-29
20 15-30
21 15-30
22 14-30
23 14-29
24 14-28
25 14-27
26 14-26
27 14-19 25-26
28 14-19 25-26
29 14-19 25
30 15-19
31 15-20
32 16-21
33 18-21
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
26 13-33
27 14-32
28 14-32
29 14-32
30 14-32
31 15-31
32 17-29
33 19-27
""",
        'W': """
17 23-30
18 21-32
19 20-33
20 19-34
21 19-34
22 19-34
23 20-35
24 21-35
25 22-35
26 23-35
27 23-24 30-35
28 23-24 30-35
29 24 30-35
30 30-34
31 29-34
32 28-33
33 28-31
""",
    },
}

# ---- round 2: the four picks refined (A, B) and one alternative each (A2, B2), every row typed by hand ----------------
# Her skull's shells, for typing (each a pixel further out, 4-neighbour): facing S the top row 18 x19-28 is 0 over, row
# 17 x19-28 1 over, row 16 x19-28 2 over; the sides at the temples (row 21) x15/x32 at 0, x14/x33 at 1, x13/x34 at 2.
# Facing N row 21 x15/x31 at 0. Side on (E) the back of the skull x16 at rows 20-22, x15 at 23-29; (W) x33-34.
CONCEPTS2 = {
    ('short', 'A'): {
        'line': 'flick at the jaw, sleek crown: the crown 1 px over her skull all round (less volume than round 1, none '
                'added on top); a swept fringe from her left parting to her right temple; her right side falls from the '
                'temple, a pixel out from the ear, to the jaw and flicks down and out 2-3 px there, ending at the jaw; '
                'her left side tucked behind the ear, the ear out. From behind a slanting hem, high behind her left ear, '
                'low to the flick on her right. Side on the crown stays 1 px over and the weight sits LOW at the back of '
                'the head (2 px), with her right side\'s length showing below the nape facing W.',
        'soft': False,
        'S': """
17 19-28
18 17-30
19 16-31
20 15-32
21 14-33
22 13-33
23 12-27 31-34
24 12-24 32-34
25 12-21 33-34
26 11-17 33-34
27 11-16
28 11-15
29 11-15
30 11-15
31 11-15
32 11-15
33 10-14
34 9-12
35 9
""",
        'E': """
17 19-26
18 17-28
19 16-29
20 15-30
21 15-31
22 15-31
23 14-31
24 13-30
25 13-29
26 13-28
27 13-26
28 13-25
29 13-25
30 13-25
31 13-25
32 13-25
33 13-25
34 14-24
35 14-15
""",
        'N': """
17 19-27
18 17-29
19 16-30
20 15-31
21 14-32
22 14-33
23 13-34
24 13-34
25 13-34
26 12-35
27 14-35
28 14-35
29 14-35
30 14-35
31 15-35
32 16-35
33 20-35
34 27-36
35 35-37
""",
        'W': """
17 23-30
18 21-32
19 20-33
20 19-34
21 18-34
22 17-35
23 17-35
24 17-35
25 21-35
26 31-36
27 31-36
28 31-36
29 31-36
30 31-36
31 30-35
32 29-35
33 28-34
34 29-34
35 30-34
36 32-34
""",
    },
    ('short', 'A2'): {
        'line': 'sleeker, the weight at the jaw: the crown 1 px over on the heavy side of her parting and lying on her '
                'skull on the parting side (a 1 px step at the parting, front and back), her left side flat behind the '
                'ear; her right side close down to the cheek, then fuller to the jaw (an A-line), the same flick at the '
                'jaw. Side on the back hugs her head to the ear line and swells only at the nape.',
        'soft': False,
        'S': """
17 19-27
18 17-28
19 16-30
20 15-31
21 14-32
22 14-32
23 13-27 31-33
24 13-24 32-33
25 13-21 33
26 12-17 33-34
27 11-16
28 11-15
29 10-15
30 10-15
31 10-15
32 10-15
33 10-14
34 9-12
35 9
""",
        'E': """
17 19-26
18 17-28
19 16-29
20 15-30
21 15-31
22 15-31
23 14-31
24 14-30
25 14-29
26 14-28
27 14-26
28 13-25
29 12-25
30 12-25
31 12-25
32 12-25
33 12-25
34 13-24
35 13-14
""",
        'N': """
17 20-27
18 19-29
19 17-30
20 16-31
21 15-32
22 15-32
23 14-33
24 14-33
25 14-33
26 13-34
27 14-34
28 14-35
29 14-36
30 14-36
31 15-36
32 16-36
33 20-36
34 27-37
35 35-38
""",
        'W': """
17 23-30
18 21-32
19 20-33
20 19-34
21 18-34
22 17-34
23 17-35
24 17-35
25 21-35
26 31-35
27 31-35
28 31-36
29 31-36
30 31-36
31 30-36
32 29-36
33 28-35
34 29-35
35 30-35
36 32-34
""",
    },
    ('crop', 'B'): {
        'line': 'lifted on her right: the top swept to her right and lifted there into a high rounded corner over her '
                'right temple (2 px over her skull), sloping down across the crown to 1 px and to her skull on her left; '
                'her left side clipped close; the forehead open under a slanting edge, a soft curl at her right temple in '
                'front of the ear, both ears out. Side on the lift sits at the FRONT of the crown, the back close. From '
                'behind the lift on her right and a short, level, high taper at the nape.',
        'soft': False,
        'S': """
16 16-22
17 15-25
18 14-29
19 13-31
20 13-32
21 13-33
22 13-27 31-33
23 13-22 31-33
24 14-18 32-33
25 14-16 32-33
26 14-17 32-33
27 15-17 31-32
28 16-17
29 17
""",
        'E': """
16 23-27
17 20-28
18 17-29
19 16-30
20 15-30
21 15-31
22 15-31
23 14-30
24 14-24 27-30
25 14-24 28-29
26 14-24 26-27
27 14-19 25-27
28 14-19 25-26
29 14-19 26
30 15-19
31 16-19
32 17-19
""",
        'N': """
16 26-31
17 20-32
18 18-33
19 16-33
20 15-33
21 14-33
22 14-32
23 13-33
24 13-33
25 13-33
26 13-33
27 15-31
28 15-31
29 15-31
30 16-30
31 17-29
32 18-28
""",
        'W': """
16 22-26
17 21-29
18 20-32
19 19-33
20 19-34
21 18-34
22 18-34
23 18-35
24 18-35
25 21-35
26 23-24 30-35
27 23-24 30-35
28 30-35
29 30-35
30 30-34
31 30-33
32 30-32
""",
    },
    ('crop', 'B2'): {
        'line': 'lifted higher, clipped closer: the swept corner on her right a pixel higher and wider, the top down to '
                'her skull from the middle to her left (a steeper slope); side on the lift a pixel higher at the front '
                'and the back on her skull under a 1 px step at the top\'s back edge. The same curl and level high taper.',
        'soft': False,
        'S': """
16 15-23
17 14-26
18 13-28
19 13-30
20 13-31
21 14-32
22 14-26 31-32
23 14-21 31-33
24 14-17 32-33
25 14-16 32-33
26 14-17 32-33
27 15-17 31-32
28 16-17
29 17
""",
        'E': """
16 22-28
17 19-29
18 17-30
19 16-30
20 15-30
21 16-31
22 16-31
23 15-30
24 15-24 27-30
25 15-24 28-29
26 15-24 26-27
27 15-19 25-27
28 15-19 25-26
29 15-19 26
30 16-19
31 16-19
32 17-19
""",
        'N': """
16 23-31
17 20-32
18 18-33
19 16-33
20 15-33
21 15-32
22 15-32
23 14-32
24 14-32
25 14-32
26 14-32
27 15-31
28 15-31
29 15-31
30 16-30
31 17-29
32 18-28
""",
        'W': """
16 21-27
17 20-30
18 19-32
19 19-33
20 19-34
21 18-33
22 18-33
23 18-34
24 18-34
25 21-34
26 23-24 30-34
27 23-24 30-34
28 30-34
29 30-34
30 30-33
31 30-32
32 30-31
""",
    },
    ('pixie', 'B'): {
        'line': 'a full crown, fullest at the back: the crown 2 px over her skull, side on highest toward the BACK (the '
                'front 1 px over), the back of the head curving in to a close nape; the long steep fringe from her left '
                'parting to the jaw line on her right; a wisp before each ear, the ears out. From behind the crown full '
                'and the sides closing in to an uneven row of nape points (round 1 pixie C\'s back).',
        'soft': False,
        'S': """
16 19-28
17 17-30
18 16-31
19 15-32
20 14-33
21 14-33
22 14-33
23 13-30 33
24 13-28 33
25 13-25 33
26 13-17 22-23 32-33
27 14-16 32
28 14-16 32
29 14-16
30 15-16
31 15-16
32 16
""",
        'E': """
16 18-24
17 16-26
18 15-28
19 15-29
20 14-30
21 14-31
22 14-32
23 15-32
24 15-32
25 15-31
26 15-30
27 15-19 25-27
28 15-19 25-27
29 15-19 25-26
30 16-19 25-26
31 16-19 25-26
32 17-20 26
33 18-19 21
34 19
""",
        'N': """
16 19-27
17 17-29
18 15-31
19 14-32
20 14-32
21 13-33
22 13-33
23 14-32
24 14-32
25 14-32
26 14-32
27 14-32
28 14-32
29 14-32
30 15-31
31 16-30
32 17-29
33 18-28
34 18-19 21-23 25-26 28
35 22 25
""",
        'W': """
16 25-31
17 23-33
18 21-34
19 20-34
20 19-35
21 18-35
22 17-35
23 17-34
24 17-34
25 18-34
26 20-24 30-34
27 21-24 30-34
28 22-24 30-34
29 22-24 30-34
30 23-24 30-33
31 23 30-33
32 29-32
33 28 30-31
34 30
""",
    },
    ('pixie', 'B2'): {
        'line': 'a piecey crown: B\'s shape with lock ends breaking the crown\'s outline (a pixel out over a notch, '
                'pointing down): side on two at the back of the crown, from behind one each side, from the front one at '
                'her left temple; the nape points a pixel longer.',
        'soft': False,
        'S': """
16 19-28
17 17-30
18 16-31
19 15-32
20 14-33
21 14-33
22 14-34
23 13-30 33
24 13-28 33
25 13-25 33
26 13-17 22-23 32-33
27 14-16 32
28 14-16 32
29 14-16
30 15-16
31 15-16
32 16
""",
        'E': """
16 17-23
17 16-25
18 15-27
19 15-28
20 14-29
21 14-30
22 16-31
23 15-32
24 15-32
25 14-31
26 16-30
27 15-19 25-27
28 15-19 25-27
29 15-19 25-26
30 16-19 25-26
31 16-19 25-26
32 17-20 26
33 18-19 21
34 19-20
35 19
""",
        'N': """
16 19-27
17 17-29
18 15-31
19 14-32
20 14-32
21 13-33
22 13-33
23 15-31
24 14-32
25 13-33
26 15-31
27 14-32
28 14-32
29 14-32
30 15-31
31 16-30
32 17-29
33 18-28
34 18-19 21-23 25-26 28
35 22 25-26
36 25
""",
        'W': """
16 26-32
17 24-33
18 22-34
19 21-34
20 20-35
21 19-35
22 18-33
23 17-34
24 17-34
25 18-35
26 20-24 30-33
27 21-24 30-34
28 22-24 30-34
29 22-24 30-34
30 23-24 30-33
31 23 30-33
32 29-32
33 28 30-31
34 29-30
35 30
""",
    },
    ('buzz', 'A'): {
        'line': 'the skull itself: the hair lies ON her skull with no height (1 px inside every other cut on the crown '
                'and the sides); a soft rounded hairline across the brow; side on the hairline runs from the temple to a '
                'sideburn in front of the ear, round the ear and down to the nape (round 1 buzz C\'s); from behind a '
                'shallow V nape high on the neck. A soft cut: no outline across her skin.',
        'soft': True,
        'S': """
18 19-28
19 17-30
20 16-31
21 15-32
22 15-32
23 14-19 28-33
24 14-16 31-33
25 14-15 32-33
26 13-15 32-34
27 15 32
""",
        'E': """
18 19-26
19 17-28
20 16-29
21 16-30
22 16-30
23 15-29
24 15-27
25 15-26
26 15-26
27 15-19 25-26
28 15-19 25-26
29 15-19 25-26
30 16-19
31 16-20
32 17-21
33 19-21
""",
        'N': """
18 19-27
19 17-29
20 16-30
21 15-31
22 15-31
23 14-32
24 14-32
25 14-32
26 13-33
27 14-32
28 14-32
29 14-32
30 14-32
31 16-30
32 18-28
33 20-27
34 22-25
""",
        'W': """
18 23-30
19 21-32
20 20-33
21 19-33
22 19-33
23 20-34
24 22-34
25 23-34
26 23-34
27 23-24 30-34
28 23-24 30-34
29 23-24 30-34
30 30-33
31 29-33
32 28-32
33 28-30
""",
    },
    ('buzz', 'A2'): {
        'line': 'the skull itself, soft points: the same crown (it cannot sit closer); the sideburns end in soft points '
                'angled forward onto the cheek, and from behind the nape ends in two short soft points instead of one V.',
        'soft': True,
        'S': """
18 19-28
19 17-30
20 16-31
21 15-32
22 15-32
23 14-20 27-33
24 14-17 30-33
25 14-16 31-33
26 13-16 31-34
27 15-16 31-32
28 16 31
""",
        'E': """
18 19-26
19 17-28
20 16-29
21 16-30
22 16-30
23 15-29
24 15-27
25 15-26
26 15-26
27 15-19 25-26
28 15-19 25-26
29 15-19 26-27
30 16-19 27
31 16-20
32 17-21
33 18-20
34 19-20
35 20
""",
        'N': """
18 19-27
19 17-29
20 16-30
21 15-31
22 15-31
23 14-32
24 14-32
25 14-32
26 13-33
27 14-32
28 14-32
29 14-32
30 14-32
31 16-30
32 18-28
33 20-27
34 21-23 25-26
35 22 25
""",
        'W': """
18 23-30
19 21-32
20 20-33
21 19-33
22 19-33
23 20-34
24 22-34
25 23-34
26 23-34
27 23-24 30-34
28 23-24 30-34
29 22-23 30-34
30 22 30-33
31 29-33
32 28-32
33 29-31
34 29-30
35 29
""",
    },
}


# ---- round 3: crop and pixie only, every row typed by hand (short A and buzz A stay as CONCEPTS2 has them) ----------
CONCEPTS3 = {
    ('crop', 'A3'): {
        'line': 'the wedge (round 2\'s crop B without its front knob and temple curl): the top rises 2 px over 4 px from '
                'her skull on her left to a flat top 2 px over her skull on her right, its corner following her head '
                'round (no knob); her right side ends clean over the temple, above the ear (no curl); her left side '
                'clipped close; both ears out; the forehead open under a slanting edge. Side on the same wedge rises from '
                'the back of the crown (on her skull) to the flat top over the front, the front on her brow\'s line, the '
                'back clipped 1 px over, a short sideburn. From behind the slope across the top to the flat top and a '
                'squarer corner on her right, the sides close, a short, level, high taper at the nape.',
        'soft': False,
        'S': """
16 19-22
17 17-24
18 16-30
19 15-31
20 14-32
21 13-33
22 13-27 31-33
23 13-22 31-33
24 14-18 32-33
25 15-17 32-33
26 32-33
27 31-32
""",
        'E': """
16 23-26
17 21-27
18 19-28
19 17-29
20 16-30
21 15-31
22 15-31
23 14-31
24 14-30
25 14-28
26 14-19 25-27
27 14-19 25-26
28 14-19
29 15-18
30 16-17
""",
        'N': """
16 23-30
17 21-31
18 17-32
19 16-32
20 15-32
21 14-32
22 14-32
23 13-32
24 13-32
25 13-32
26 13-33
27 15-31
28 15-31
29 15-31
30 16-30
31 18-28
""",
        'W': """
16 23-26
17 22-28
18 21-30
19 20-32
20 19-33
21 18-34
22 18-34
23 18-34
24 18-34
25 21-34
26 23-24 30-34
27 23-24 30-34
28 30-34
29 30-33
30 31-32
""",
    },
    ('crop', 'B3'): {
        'line': 'the wedge with a swept fringe: A3\'s top, sides and back, but the top\'s high side falls forward as a '
                'fringe swept from her left parting across her right brow to the temple, lying down (not lifted), so only '
                'her left temple shows the forehead; side on the front comes a little lower down the brow; from behind as '
                'A3.',
        'soft': False,
        'S': """
16 19-22
17 17-24
18 16-30
19 15-31
20 14-32
21 13-33
22 13-29 31-33
23 13-27 32-33
24 14-24 32-33
25 15-21 32-33
26 16-17 32-33
27 31-32
""",
        'E': """
16 23-26
17 21-27
18 19-28
19 17-29
20 16-30
21 15-31
22 15-32
23 14-32
24 14-31
25 14-29
26 14-19 25-27
27 14-19 25-26
28 14-19
29 15-18
30 16-17
""",
        'N': """
16 23-30
17 21-31
18 17-32
19 16-32
20 15-32
21 14-32
22 14-32
23 13-32
24 13-32
25 13-32
26 13-33
27 15-31
28 15-31
29 15-31
30 16-30
31 18-28
""",
        'W': """
16 23-26
17 22-28
18 21-30
19 20-32
20 19-33
21 18-34
22 18-34
23 18-34
24 18-34
25 21-34
26 23-24 30-34
27 23-24 30-34
28 30-34
29 30-33
30 31-32
""",
    },
    ('pixie', 'A3'): {
        'line': 'the long side carried round the back (round 2\'s pixie B2: the full crown highest at the back with one '
                'lock end side on, the long steep fringe to the jaw line on her right): her RIGHT ear covered, the hair '
                'lying over it, longest at the front and climbing toward the back, so side on its lower edge slopes up '
                'from the fringe\'s tip at the cheek to a short nape; her LEFT side close, the left ear out with a wisp '
                'before it. From behind cut high behind her left ear, over her right ear, and three nape tufts ending on '
                'different rows; one lock end on her left side only (no mirrored notches).',
        'soft': False,
        'S': """
16 19-28
17 17-30
18 16-31
19 15-32
20 14-33
21 14-33
22 14-34
23 13-30 33
24 13-28 33
25 13-25 33
26 12-17 22-23 32-33
27 12-16 32
28 12-16 32
29 12-16
30 12-16
31 12-13 15-16
32 15-16
33 16
""",
        'E': """
16 17-23
17 16-25
18 15-27
19 14-28
20 14-29
21 13-30
22 15-31
23 15-32
24 15-32
25 15-31
26 15-30
27 15-27
28 15-27
29 15-26
30 15-26
31 16-17 19-26
32 21-25
33 24
""",
        'N': """
16 19-27
17 17-29
18 15-31
19 14-32
20 14-32
21 13-33
22 13-33
23 15-33
24 14-33
25 14-33
26 14-33
27 15-34
28 16-34
29 16-34
30 17-34
31 18-34
32 19-33
33 20-22 24-26 28-32
34 24-26 28-30
35 25
""",
        'W': """
16 26-32
17 24-33
18 22-34
19 21-35
20 20-35
21 19-36
22 18-34
23 17-34
24 17-35
25 18-35
26 20-24 30-35
27 21-24 30-35
28 22-24 30-35
29 22-24 30-35
30 23-24 30-35
31 30-34
32 29-34
33 28-30 32-34
34 29 33
35 33
""",
    },
    ('pixie', 'B3'): {
        'line': 'bolder pieces and asymmetry: A3 with two lock ends at the back of the crown side on, the long side\'s '
                'lower edge in three tufts, the nape tufts a row longer, and her left side cut closer (no wisp before the '
                'left ear, the hair behind it cut higher, a short sideburn).',
        'soft': False,
        'S': """
16 19-28
17 17-30
18 16-31
19 15-32
20 14-33
21 14-33
22 14-34
23 13-30 33
24 13-28 33
25 13-25 33
26 12-17 22-23 33
27 12-16
28 12-16
29 12-16
30 12-16
31 12-13 15-16
32 12 15-16
33 16
34 16
""",
        'E': """
16 17-23
17 16-25
18 15-27
19 14-28
20 14-29
21 13-30
22 15-31
23 14-32
24 13-32
25 15-31
26 15-30
27 15-27
28 15-27
29 15-26
30 15-26
31 15-16 18-26
32 16 19-20 22-26
33 20 23-25
34 24
""",
        'N': """
16 19-27
17 17-29
18 15-31
19 14-32
20 14-32
21 13-33
22 15-33
23 14-33
24 14-33
25 15-33
26 15-33
27 16-34
28 17-34
29 18-34
30 18-34
31 19-34
32 20-34
33 21-23 25-27 29-34
34 26-27 30-31 33-34
35 26 34
""",
        'W': """
16 26-32
17 24-33
18 22-34
19 21-35
20 20-35
21 19-36
22 18-34
23 17-35
24 17-36
25 18-34
26 20-22 30-34
27 21-22 30-34
28 30-34
29 30-34
30 30-34
31 30-34
32 29-34
33 28-30 32-34
34 29 33-34
35 34
""",
    },
}
# the table round 3's sheets read: the two fixed cuts from round 2 and round 3's own options (no key is shared)
T3 = dict([(k, CONCEPTS2[k]) for k in FIXED] + list(CONCEPTS3.items()))


# ---- reading a grid --------------------------------------------------------------------------------------------------
def parse(text):
    """a typed grid -> (the shape's pixels, the pixels forced to the outline, the pixels forced to fill). Rows go top
    to bottom, runs left to right, and no pixel is typed twice"""
    shape, hard, soft = set(), set(), set()
    last = -1
    for ln in text.strip('\n').split('\n'):
        ln = ln.split('|')[0].strip()
        if not ln:
            continue
        a = ln.split()
        if a[0] in ('o', 'D'):
            for p in a[1:]:
                x, y = map(int, p.split(','))
                (hard if a[0] == 'o' else soft).add((x, y))
            continue
        y = int(a[0])
        if y <= last:
            raise ValueError('row %d typed after row %d' % (y, last))
        last = y
        prev = -1
        for run in a[1:]:
            x0, x1 = (int(v) for v in run.split('-')) if '-' in run else (int(run), int(run))
            if x0 > x1 or x0 <= prev:
                raise ValueError('row %d: run %s out of order or overlapping' % (y, run))
            prev = x1
            shape.update((x, y) for x in range(x0, x1 + 1))
    return shape, hard, soft


def bald(f):
    """her idle frame 0 facing f with the bald head (hair.frame('bald', f)), as letters"""
    return C.compose(H.frame('bald', f))


def hair(cut, opt, f, table=None):
    """the concept's hair layer facing f: letters o (the outline) and D (the one hair value), '.' elsewhere. table:
    round 1's CONCEPTS by default, CONCEPTS2 for round 2"""
    c = (CONCEPTS if table is None else table)[(cut, opt)]
    shape, hard, soft = parse(c[f])
    bl = bald(f)
    out = np.full((C.FH, C.FW), '.', dtype='<U1')
    for (x, y) in shape:
        outside = [(a, b) for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if (a, b) not in shape]
        inside = [(a, b) for a, b in outside if 0 <= a < C.FW and 0 <= b < C.FH]
        ground = len(inside) < len(outside) or any(bl[b, a] == '.' for a, b in inside)
        line = any(bl[b, a] == 'o' for a, b in inside)
        skin = any(bl[b, a] not in '.o' for a, b in inside)
        # on the ground: the outline. Against her own outline (the skull's edge, an eye's lid line, the ear's join,
        # the jaw): fill, so her line is the edge and no two dark lines run side by side. Against her skin alone: the
        # outline, or fill for a soft cut (the buzz's hairline)
        ch = OUTLINE if ground or (skin and not line and not c['soft']) else FILL
        if (x, y) in hard:
            ch = OUTLINE
        if (x, y) in soft:
            ch = FILL
        out[y, x] = ch
    return out


def worn(cut, opt, f, table=None):
    """her idle frame 0 facing f wearing the concept (the bald head under it)"""
    ch = bald(f)
    h = hair(cut, opt, f, table)
    m = h != '.'
    ch[m] = h[m]
    return ch


def region(cut, opt, f, table=None):
    return hair(cut, opt, f, table) != '.'


def parked_region(cut, f):
    """the parked round 3 hair (hair_f.HAIR[cut]) as a shape, measured the same way for the record"""
    x0, y0, rows = HF.HAIR[cut][f]
    return C.compose([(C.part(rows), x0, y0)]) != '.'


def on_ground(chars, ground=GROUND):
    a = C.render(chars, C.PAL['f'])
    g = np.zeros_like(a)
    g[..., :3] = C.hexrgb(ground)
    g[..., 3] = 255
    o = a[..., 3] > 0
    g[o] = a[o]
    return g


def outline_only(reg, f):
    """the outline-alone view: the hair in one dark tone over her head (rows 12-36 of her bald frame) in a mid grey"""
    bl = bald(f)
    a = np.zeros((C.FH, C.FW, 4), np.uint8)
    a[..., :3] = C.hexrgb(GROUND)
    a[..., 3] = 255
    head = np.zeros(bl.shape, bool)
    head[12:37] = bl[12:37] != '.'
    a[head, :3] = C.hexrgb(SIL_HEAD)
    if reg is not None:
        a[reg, :3] = C.hexrgb(SIL_HAIR)
    return a


# ---- how far apart two cuts lie -------------------------------------------------------------------------------------
def apart(a, b):
    """pixels where one shape is and the other is not: in all, and per zone of the head (crown, sides, lower)"""
    x = a ^ b
    return int(x.sum()), {z: int(x[y0:y1].sum()) for z, y0, y1 in ZONES}


def pairs_table(shapes, label):
    """shapes: {cut: {facing: bool array}} -> the printed table and the smallest distance seen"""
    worst = None
    for f in FACINGS:
        cells = []
        for a, b in itertools.combinations(CUTS, 2):
            n, z = apart(shapes[a][f], shapes[b][f])
            cells.append('%s-%s %3d (%s)' % (a[:2], b[:2], n, '/'.join('%d' % z[k] for k, _, _ in ZONES)))
            if worst is None or n < worst[0]:
                worst = (n, f, a, b, z)
        print('  %s %s  %s' % (label, f, '  '.join(cells)))
    return worst


def notches(reg):
    """the crown's notches: dips in the top line (the highest hair row per column) at least a row deep and at most 3
    columns wide, with higher hair on both sides: the notched crown both round 3 critics saw on three cuts"""
    cols = [int(np.nonzero(reg[:, x])[0].min()) if reg[:, x].any() else None for x in range(reg.shape[1])]
    xs = [x for x, t in enumerate(cols) if t is not None]
    n, x = 0, xs[0] + 1 if xs else 0
    while xs and x < xs[-1]:
        if cols[x] is not None and cols[x - 1] is not None and cols[x] > cols[x - 1]:
            for w in range(1, 4):
                if x + w <= xs[-1] and cols[x + w] is not None and cols[x + w] < cols[x] and \
                        all(cols[x + k] is not None and cols[x + k] >= cols[x] for k in range(w)):
                    n += 1
                    x += w
                    break
        x += 1
    return n


def distances():
    """print the outline distances; return the worst (smallest) distance over the 81 picks"""
    print('notches in the crown\'s top line, S E N W (the parked round 3: %s)' % '  '.join(
        '%s %s' % (c, ' '.join(str(notches(parked_region(c, f))) for f in FACINGS)) for c in CUTS))
    for o in OPTS:
        print('  set %s: %s' % (o, '  '.join('%s %s' % (c, ' '.join(str(notches(region(c, o, f))) for f in FACINGS))
                                           for c in CUTS)))
    print('outline distances: pixels where one cut\'s hair is and the other\'s is not, all (crown/sides/lower rows '
          '%s)' % ', '.join('%d-%d' % (y0, y1 - 1) for _, y0, y1 in ZONES))
    for o in OPTS:
        w = pairs_table({c: {f: region(c, o, f) for f in FACINGS} for c in CUTS}, 'set ' + o)
        z = '/'.join(str(v) for v in w[4].values())
        print('  set %s closest: %s-%s facing %s, %d px (crown/sides/lower %s)' % (o, w[2], w[3], w[1], w[0], z))
    pk = pairs_table({c: {f: parked_region(c, f) for f in FACINGS} for c in CUTS}, 'parked r3')
    z = '/'.join(str(v) for v in pk[4].values())
    print('  parked r3 closest: %s-%s facing %s, %d px (crown/sides/lower %s)' % (pk[2], pk[3], pk[1], pk[0], z))
    regs = {(c, o, f): region(c, o, f) for c in CUTS for o in OPTS for f in FACINGS}
    worst = None
    for pick in itertools.product(OPTS, repeat=len(CUTS)):
        for (a, oa), (b, ob) in itertools.combinations(list(zip(CUTS, pick)), 2):
            for f in FACINGS:
                n, z = apart(regs[(a, oa, f)], regs[(b, ob, f)])
                if worst is None or n < worst[0]:
                    worst = (n, f, a + ' ' + oa, b + ' ' + ob, z)
    print('  any pick of one option per cut (81 picks), closest pair: %s and %s facing %s, %d px (crown/sides/lower %s)'
          % (worst[2], worst[3], worst[1], worst[0], '/'.join(str(v) for v in worst[4].values())))
    return worst


# ---- round 2: each cut's own crown line -------------------------------------------------------------------------------
def skull_top(f):
    """her bald head's top row per column (the first non-ground row, rows 12-30)"""
    bl = bald(f)
    top = {}
    for x in range(C.FW):
        ys = [y for y in range(12, 31) if bl[y, x] != '.']
        if ys:
            top[x] = ys[0]
    return top


def crown_line(reg, f):
    """per column of her skull, how many px the hair's top stands over her skull's top there ('-' where the hair's top
    lies under it, ' ' where no hair): the line the round 1 critic found shared by all four cuts"""
    top = skull_top(f)
    out = ''
    for x in range(min(top), max(top) + 1):
        ys = np.nonzero(reg[:, x])[0]
        out += ' ' if not len(ys) else '-' if ys[0] > top[x] else '%d' % min(9, top[x] - ys[0])
    return out


def border(reg):
    """the shape's own edge: its pixels with a 4-neighbour outside it"""
    p = np.pad(reg, 1)
    inner = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    return reg & ~inner


def crown_apart(a, b, f):
    """(OUTER edge pixels the two shapes share on the crown, pixels where one is and the other is not on the crown, the
    same over the whole hair); the crown is rows CROWN"""
    y0, y1 = CROWN
    return int((outer(a, f) & outer(b, f))[y0:y1].sum()), int((a ^ b)[y0:y1].sum()), int((a ^ b).sum())


def volume_at(reg, f):
    """where the crown's volume sits: over the columns of her skull's dome (its top within 2 rows of the highest), the
    px of hair standing over her skull's top, their middle against the dome's middle (in her terms: her right or left
    facing S and N, the front or back side on), and the most px over it"""
    top = skull_top(f)
    dome = [x for x in top if top[x] <= min(top.values()) + 2]
    over = {x: max(0, top[x] - int(np.nonzero(reg[:, x])[0][0])) if reg[:, x].any() else 0 for x in dome}
    high = max(over.values())
    if not high:
        return 'none (on her skull)', high
    mid = (min(dome) + max(dome)) / 2.0
    dx = sum(x * n for x, n in over.items()) / float(sum(over.values())) - mid
    side = {'S': ('her right', 'her left'), 'N': ('her left', 'her right'), 'E': ('the back', 'the front'),
            'W': ('the front', 'the back')}[f]
    where = 'the middle' if abs(dx) < 1.0 else side[0] if dx < 0 else side[1]
    return '%s (%+.1f px), %d px over' % (where, dx, sum(over.values())), high


def closest(picks, f, table=None):
    """the pair of picks whose hair lies closest facing f: (all px apart, crown px apart, shared crown edge px, a, b).
    table: CONCEPTS2 by default, T3 for round 3"""
    T = CONCEPTS2 if table is None else table
    best = None
    for a, b in itertools.combinations(picks, 2):
        sh, cr, al = crown_apart(region(a[0], a[1], f, T), region(b[0], b[1], f, T), f)
        if best is None or (al, cr) < best[:2]:
            best = (al, cr, sh, a, b)
    return best


def any_pick_closest(f):
    """the closest pair facing f over every pick of one option per cut (2 x 2 x 2 x 2 = 16 picks)"""
    best = None
    for pick in itertools.product(*[(r, a) for r, a in zip(REFINED, ALTERNATIVE)]):
        c = closest(pick, f)
        if best is None or c[:2] < best[:2]:
            best = c
    return best


def distances2():
    """round 2's measures, printed"""
    print('crown lines: px over her skull\'s top per column (- under it), and where the crown\'s volume sits')
    for f in FACINGS:
        for k in ORDER2:
            reg = region(k[0], k[1], f, CONCEPTS2)
            where, high = volume_at(reg, f)
            print('  %s %-5s %-2s %s  top %d over, volume %s' % (f, k[0], k[1], crown_line(reg, f), high, where))
    for name, picks in (('refined', REFINED), ('alternatives', ALTERNATIVE)):
        print('the %s: per pair shared outer crown edge px / crown px apart (rows %d-%d) / all px apart' %
              ((name,) + (CROWN[0], CROWN[1] - 1)))
        for f in FACINGS:
            cells = []
            for a, b in itertools.combinations(picks, 2):
                sh, cr, al = crown_apart(region(a[0], a[1], f, CONCEPTS2), region(b[0], b[1], f, CONCEPTS2), f)
                cells.append('%s-%s %2d/%2d/%3d' % (a[0][:2], b[0][:2], sh, cr, al))
            c = closest(picks, f)
            print('  %s  %s  closest %s %s and %s %s: %d px (crown %d, shared crown edge %d)' %
                  ((f, '  '.join(cells)) + c[3] + c[4] + (c[0], c[1], c[2])))
    for f in FACINGS:
        c = any_pick_closest(f)
        print('  any pick of one option per cut (16), facing %s closest %s %s and %s %s: %d px (crown %d, shared %d)' %
              ((f,) + c[3] + c[4] + (c[0], c[1], c[2])))


def picks3():
    """every round 3 pick: short A and buzz A with one crop option and one pixie option (2 x 2 = 4 picks)"""
    return [(FIXED[0], c, p, FIXED[1]) for c in OPTS3[:2] for p in OPTS3[2:]]


def any_pick_closest3(f):
    best = None
    for pick in picks3():
        c = closest(pick, f, T3)
        if best is None or c[:2] < best[:2]:
            best = c
    return best


def named3(picks):
    """the three pairs round 2's critic could not part: crop and pixie facing E and W, pixie and buzz facing N, as
    (facing, a, b, (shared outer crown edge, crown px apart, all px apart))"""
    out = []
    for f, ca, cb in NAMED3:
        a = [k for k in picks if k[0] == ca][0]
        b = [k for k in picks if k[0] == cb][0]
        out.append((f, a, b, crown_apart(region(a[0], a[1], f, T3), region(b[0], b[1], f, T3), f)))
    return out


def distances3():
    """round 3's measures, printed"""
    print('crown lines: px over her skull\'s top per column (- under it), and where the crown\'s volume sits')
    for f in FACINGS:
        for k in OPTS3:
            reg = region(k[0], k[1], f, T3)
            where, high = volume_at(reg, f)
            print('  %s %-5s %-2s %s  top %d over, volume %s' % (f, k[0], k[1], crown_line(reg, f), high, where))
    for name, picks in SETS3:
        print('the %s set (%s): per pair shared outer crown edge px / crown px apart (rows %d-%d) / all px apart' %
              ((name, ', '.join('%s %s' % k for k in picks)) + (CROWN[0], CROWN[1] - 1)))
        for f in FACINGS:
            cells = []
            for a, b in itertools.combinations(picks, 2):
                sh, cr, al = crown_apart(region(a[0], a[1], f, T3), region(b[0], b[1], f, T3), f)
                cells.append('%s-%s %2d/%2d/%3d' % (a[0][:2], b[0][:2], sh, cr, al))
            c = closest(picks, f, T3)
            print('  %s  %s  closest %s %s and %s %s: %d px (crown %d, shared crown edge %d)' %
                  ((f, '  '.join(cells)) + c[3] + c[4] + (c[0], c[1], c[2])))
        print('  named pairs: ' + '; '.join('%s %s %s and %s %s %d px apart (crown %d, shared crown edge %d)' %
                                            ((f,) + a + b + (v[2], v[1], v[0])) for f, a, b, v in named3(picks)))
    for f in FACINGS:
        c = any_pick_closest3(f)
        print('  any of the four picks, facing %s closest %s %s and %s %s: %d px (crown %d, shared %d)' %
              ((f,) + c[3] + c[4] + (c[0], c[1], c[2])))


# ---- checks ---------------------------------------------------------------------------------------------------------
def check_grid(cut, opt, f, table=None):
    bad = []
    c = (CONCEPTS if table is None else table)[(cut, opt)]
    try:
        shape, _, _ = parse(c[f])
    except ValueError as e:
        return ['typing: %s' % e]
    h = hair(cut, opt, f, table)
    m = h != '.'
    ys, xs = np.nonzero(m)
    bx, by, bw, bh = H.head_box(f)
    if xs.min() < bx or ys.min() < by or xs.max() >= bx + bw or ys.max() >= by + bh:
        bad.append('outside her head part\'s box %s: x %d-%d, y %d-%d' % ((bx, by, bw, bh), xs.min(), xs.max(),
                                                                          ys.min(), ys.max()))
    bl = bald(f)
    cov = [(x, y) for y, x in zip(ys, xs) if bl[y, x] in set('wgijp')]
    if cov:
        bad.append('over her eyes or mouth at %s' % cov[:6])
    ch = worn(cut, opt, f, table)
    pr = C.lint(ch)
    if pr:
        bad.append('fill open to the outside %s' % [(x, y, k) for _, x, y, k in pr][:8])
    head = ch
    dbl = []
    for y, x in zip(*np.nonzero(h == OUTLINE)):
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < C.FH and 0 <= xx < C.FW and h[yy, xx] == '.' and bl[yy, xx] == 'o' \
                    and H.doubled(head, h, bl, (x, y, xx, yy)):
                dbl.append((int(x), int(y), int(xx), int(yy)))
    if dbl:
        bad.append('doubled outline %s' % dbl[:6])
    return bad


def check_table(table, keys):
    """every grid of one round: typed in order, in her head box, off her eyes and mouth, lint clean, no doubled
    outline; prints one line per option and returns the number of options with a problem"""
    bad = 0
    for (cut, opt) in keys:
        c = table[(cut, opt)]
        missing = [f for f in FACINGS if f not in c]
        if missing:
            print(cut, opt, 'not drawn facing', missing)
            bad += 1
            continue
        probs = {f: check_grid(cut, opt, f, table) for f in FACINGS}
        if any(probs.values()):
            for f, p in probs.items():
                for q in p:
                    print(cut, opt, f, q)
            bad += 1
        else:
            size = []
            for f in FACINGS:
                ys, xs = np.nonzero(region(cut, opt, f, table))
                size.append('%s %dx%d' % (f, xs.max() - xs.min() + 1, ys.max() - ys.min() + 1))
            print('%s %s: typed in order, in her head box, off her eyes and mouth, lint clean, no doubled outline; %s'
                  % (cut, opt, ', '.join(size)))
    return bad


def check(judge=JUDGE):
    print('ROUND 1 (CONCEPTS, %s)' % FOLDER)
    bad = check_table(CONCEPTS, sorted(CONCEPTS, key=lambda k: (CUTS.index(k[0]), k[1])))
    if set(CONCEPTS) != {(c, o) for c in CUTS for o in OPTS} or sorted(COLD) != sorted(CONCEPTS):
        print('the concepts are not the four cuts by three options, or the cold sheet does not list each once')
        bad += 1
    distances()
    print('ROUND 2 (CONCEPTS2, %s)' % FOLDER2)
    bad += check_table(CONCEPTS2, ORDER2)
    if set(CONCEPTS2) != set(ORDER2) or sorted(COLD2) != sorted(ORDER2) or \
            [k[0] for k in REFINED] != list(CUTS) or [k[0] for k in ALTERNATIVE] != list(CUTS):
        print('round 2 is not the four refined picks and one alternative per cut, or the cold sheet does not list '
              'each once')
        bad += 1
    distances2()
    print('ROUND 3 (CONCEPTS3, %s; short A and buzz A fixed from round 2)' % FOLDER3)
    bad += check_table(T3, OPTS3)
    if set(CONCEPTS3) != set(OPTS3) or sorted(COLD3) != sorted(OPTS3) or set(T3) != set(OPTS3) | set(FIXED):
        print('round 3 is not crop and pixie A3 and B3 beside the fixed short A and buzz A, or the cold sheet does not '
              'list each once')
        bad += 1
    distances3()
    bad += rebuild(judge, FOLDER, review)
    bad += rebuild(judge, FOLDER2, review2)
    bad += rebuild(judge, FOLDER3, review3)
    return bad


def rebuild(judge=JUDGE, folder=FOLDER, build=None):
    """rebuild a critic folder into a scratch folder and compare it byte for byte with judge/<folder> (brief.txt is
    written by hand and left out)"""
    build = build or review
    have = os.path.join(judge, folder)
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        mine = sorted(os.listdir(tmp))
        if not os.path.isdir(have):
            print('rebuilt %d files; no %s to compare with' % (len(mine), have))
            return 0
        theirs = sorted(x for x in os.listdir(have) if x != 'brief.txt')
        diff = [x for x in mine if x not in theirs or not filecmp.cmp(os.path.join(tmp, x), os.path.join(have, x),
                                                                      shallow=False)]
        extra = [x for x in theirs if x not in mine]
        print('%s: %d files rebuilt, %s' % (folder, len(mine), 'all the same byte for byte' if not diff and not extra
                                            else 'DIFFERENT %s, not rebuilt %s' % (diff, extra)))
        return len(diff) + len(extra)


# ---- the critic's folder --------------------------------------------------------------------------------------------
def labelled(rows, labels, scale, crop=None, pad=4, lw=72, cols=FACINGS):
    """rows of RGBA frames -> one labelled sheet (columns S E N W) on a light neutral ground"""
    tiles = [[t[crop[0]:crop[1], crop[2]:crop[3]] if crop else t for t in r] for r in rows]
    th, tw = tiles[0][0].shape[:2]
    W = lw + len(cols) * (tw * scale + pad) + pad
    Ht = 14 + len(tiles) * (th * scale + pad) + pad
    out = Image.new('RGBA', (W, Ht), (200, 196, 188, 255))
    d = ImageDraw.Draw(out)
    for j, c in enumerate(cols):
        d.text((lw + pad + j * (tw * scale + pad) + 2, 2), c, fill=(40, 36, 44, 255))
    for i, (r, lab) in enumerate(zip(tiles, labels)):
        y = 14 + pad + i * (th * scale + pad)
        d.text((4, y + 2), lab, fill=(40, 36, 44, 255))
        for j, t in enumerate(r):
            im = Image.fromarray(t, 'RGBA')
            if scale != 1:
                im = im.resize((tw * scale, th * scale), Image.NEAREST)
            out.alpha_composite(im, (lw + pad + j * (tw * scale + pad), y))
    return out


HEAD_CROP = (10, 46, 2, 46)          # rows 10-45, columns 2-45: her head and shoulders


def overlay(opt, scale=8, picks=None, table=None, title=None):
    """one option set: per facing, the four cuts' hair outlines each in its colour and its own quarter of every pixel
    (where two cuts share an edge the pixel shows both colours), and under it the coverage: a pixel only one cut covers
    in that cut's colour, two in a light grey, three in a mid grey, all four in a dark grey; her head's outline faint.
    Round 1 passes an option letter (the four cuts of that letter); round 2 passes picks, its table and a title"""
    picks = picks or [(c, opt) for c in CUTS]
    title = title or 'set %s' % opt
    cw, chh = 40 * scale, 30 * scale
    x0, y0 = 4, 12
    W = 4 * (cw + 12) + 12
    Ht = 2 * (chh + 24) + 60
    out = Image.new('RGBA', (W, Ht), (255, 255, 255, 255))
    d = ImageDraw.Draw(out)
    q = scale // 2
    for j, f in enumerate(FACINGS):
        bl = bald(f)
        head = np.zeros(bl.shape, bool)
        head[12:37] = bl[12:37] != '.'
        regs = {c: region(c, o, f, table) for c, o in picks}
        ox = 12 + j * (cw + 12)
        d.text((ox, 2), 'facing %s, %s: the outlines' % (f, title), fill=(0, 0, 0, 255))
        d.text((ox, chh + 30), 'facing %s, %s: one cut / two / three / all four' % (f, title), fill=(0, 0, 0, 255))
        for panel in (0, 1):
            oy = 14 + panel * (chh + 28)
            for y in range(y0, y0 + 30):
                for x in range(x0, x0 + 40):
                    px, py = ox + (x - x0) * scale, oy + (y - y0) * scale
                    base = (232, 229, 224) if head[y, x] else (255, 255, 255)
                    if head[y, x] and bl[y, x] == 'o':
                        base = (200, 196, 190)
                    d.rectangle([px, py, px + scale - 1, py + scale - 1], fill=base)
                    if panel == 0:
                        for c in CUTS:
                            r = regs[c]
                            if r[y, x] and any(not (0 <= y + dy < C.FH and 0 <= x + dx < C.FW) or not r[y + dy, x + dx]
                                               for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))):
                                qx, qy = QUARTER[c]
                                d.rectangle([px + qx * q, py + qy * q, px + qx * q + q - 1, py + qy * q + q - 1],
                                            fill=CUT_COLOUR[c])
                    else:
                        on = [c for c in CUTS if regs[c][y, x]]
                        if len(on) == 1:
                            d.rectangle([px, py, px + scale - 1, py + scale - 1], fill=CUT_COLOUR[on[0]])
                        elif on:
                            g = {2: (190, 186, 182), 3: (130, 126, 124), 4: (60, 56, 58)}[len(on)]
                            d.rectangle([px, py, px + scale - 1, py + scale - 1], fill=g)
    ly = Ht - 22
    lx = 12
    for c, o in picks:
        d.rectangle([lx, ly, lx + 14, ly + 14], fill=CUT_COLOUR[c])
        qx, qy = QUARTER[c]
        d.text((lx + 20, ly + 2), '%s %s (outline in the %s %s quarter)' % (c, o, ('top', 'bottom')[qy],
                                                                          ('left', 'right')[qx]), fill=(0, 0, 0, 255))
        lx += 250
    return out


def review(out):
    os.makedirs(out, exist_ok=True)
    order = [(c, o) for c in CUTS for o in OPTS]
    frames = {k: [on_ground(worn(k[0], k[1], f)) for f in FACINGS] for k in order}
    context = [on_ground(bald(f)) for f in FACINGS]
    labels = ['%s %s' % k for k in order]
    # the cold sheet: the twelve in a fixed mixed order, numbered only
    cold = [frames[k] for k in COLD]
    for s in (1, 4):
        labelled(cold, ['%d' % (i + 1) for i in range(len(COLD))], s,
                 crop=None if s == 1 else HEAD_CROP, lw=24).save(os.path.join(out, 'cold_%dx.png' % s))
    # the line-up: every cut by every option by every facing, her bald head as context last
    rows = [frames[k] for k in order] + [context]
    labs = labels + ['bald (context)']
    for s in (1, 4):
        labelled(rows, labs, s).save(os.path.join(out, 'lineup_%dx.png' % s))
    labelled(rows, labs, 4, crop=HEAD_CROP).save(os.path.join(out, 'heads_4x.png'))
    # one sheet per option set (the four cuts side by side, heads at 4x)
    for o in OPTS:
        labelled([frames[(c, o)] for c in CUTS], ['%s %s' % (c, o) for c in CUTS], 4,
                 crop=HEAD_CROP).save(os.path.join(out, 'set_%s_4x.png' % o))
    # the outline alone: the hair in one dark tone over her head in a mid grey
    sil = [[outline_only(region(k[0], k[1], f), f) for f in FACINGS] for k in order] + \
          [[outline_only(None, f) for f in FACINGS]]
    for s in (1, 4):
        labelled(sil, labs, s, crop=HEAD_CROP).save(os.path.join(out, 'outline_only_%dx.png' % s))
    # the overlays: per option set, the four cuts' outlines over one another
    for o in OPTS:
        overlay(o).save(os.path.join(out, 'overlay_%s.png' % o))


def outer(reg, f):
    """the shape's outer edge: its pixels with a 4-neighbour on the ground (neither hair nor her head): the silhouette
    the hair adds to her head, not its line against her face"""
    bl = bald(f)
    g = np.pad((bl == '.') & ~reg, 1)
    near = g[:-2, 1:-1] | g[2:, 1:-1] | g[1:-1, :-2] | g[1:-1, 2:]
    return reg & near


def crown_sheet(scale=10, blocks=None, table=None, legend=None):
    """the crown lines: per facing, each cut's OUTER edge (where its hair meets the ground) in its own colour at full
    pixel, black where two or more cuts' outer edges meet on one pixel; her bald head faint under them. Top block the
    four refined picks, under it the alternatives (round 3 passes its two sets, T3 and its legend)"""
    blocks = blocks or (('refined', REFINED), ('alternatives', ALTERNATIVE))
    T = CONCEPTS2 if table is None else table
    legend = legend or [(c, '%s %s (top) / %s (bottom)' % (c, o, o2)) for (c, o), (_, o2) in zip(REFINED, ALTERNATIVE)]
    y0, y1, x0, x1 = 14, 38, 6, 42
    cw, ch = (x1 - x0) * scale, (y1 - y0) * scale
    W = 12 + 4 * (cw + 12)
    Ht = 2 * (ch + 34) + 40
    out = Image.new('RGBA', (W, Ht), (255, 255, 255, 255))
    d = ImageDraw.Draw(out)
    for b, (name, picks) in enumerate(blocks):
        oy = 4 + b * (ch + 34)
        for j, f in enumerate(FACINGS):
            bl = bald(f)
            edges = [(c, outer(region(c, o, f, T), f)) for c, o in picks]
            ox = 12 + j * (cw + 12)
            d.text((ox, oy), 'facing %s, %s: outer edges; black: shared' % (f, name),
                   fill=(0, 0, 0, 255))
            for y in range(y0, y1):
                for x in range(x0, x1):
                    on = [c for c, e in edges if e[y, x]]
                    col = (255, 255, 255)
                    if bl[y, x] != '.':
                        col = (200, 196, 190) if bl[y, x] == 'o' else (232, 229, 224)
                    if len(on) == 1:
                        col = CUT_COLOUR[on[0]]
                    elif on:
                        col = (0, 0, 0)
                    px, py = ox + (x - x0) * scale, oy + 14 + (y - y0) * scale
                    d.rectangle([px, py, px + scale - 2, py + scale - 2], fill=col)
    ly, lx = Ht - 22, 12
    for c, text in legend:
        d.rectangle([lx, ly, lx + 14, ly + 14], fill=CUT_COLOUR[c])
        d.text((lx + 20, ly + 2), text, fill=(0, 0, 0, 255))
        lx += 250
    return out


def closest_sheet(scale=4, rows=None, table=None):
    """the measured closest pair per facing: the top row among the four refined picks, the bottom row over every pick
    of one option per cut. Each cell: the two hairs alone (dark over her head in a mid grey) and where they differ
    (a pixel only the first covers in its colour, only the second in its colour, both a dark grey)"""
    y0, y1, x0, x1 = HEAD_CROP
    tw, th = (x1 - x0) * scale, (y1 - y0) * scale
    cell = 3 * (tw + 4) + 8
    W = 12 + 4 * cell
    rows = rows or (('the refined picks', lambda f: closest(REFINED, f)),
                    ('any pick of one option per cut', any_pick_closest))
    T = CONCEPTS2 if table is None else table
    Ht = len(rows) * (th + 60) + 10
    out = Image.new('RGBA', (W, Ht), (200, 196, 188, 255))
    d = ImageDraw.Draw(out)
    for r, (name, find) in enumerate(rows):
        oy = 6 + r * (th + 60)
        for j, f in enumerate(FACINGS):
            al, cr, sh, a, b = find(f)
            ra, rb = region(a[0], a[1], f, T), region(b[0], b[1], f, T)
            ox = 12 + j * cell
            d.text((ox, oy), 'facing %s, %s:' % (f, name), fill=(40, 36, 44, 255))
            d.text((ox, oy + 12), '%s %s and %s %s, %d px apart' % (a + b + (al,)), fill=(40, 36, 44, 255))
            d.text((ox, oy + 24), '(crown rows %d-%d: %d apart, %d outer edge px shared)' % (CROWN[0], CROWN[1] - 1,
                                                                                         cr, sh),
                   fill=(40, 36, 44, 255))
            diff = outline_only(None, f)
            diff[ra & ~rb, :3] = CUT_COLOUR[a[0]]
            diff[rb & ~ra, :3] = CUT_COLOUR[b[0]]
            diff[ra & rb, :3] = (60, 56, 58)
            for k, t in enumerate((outline_only(ra, f), outline_only(rb, f), diff)):
                im = Image.fromarray(t[y0:y1, x0:x1], 'RGBA').resize((tw, th), Image.NEAREST)
                out.alpha_composite(im, (ox + k * (tw + 4), oy + 38))
    return out


def review2(out):
    """round 2's critic folder"""
    os.makedirs(out, exist_ok=True)
    T = CONCEPTS2
    frames = {k: [on_ground(worn(k[0], k[1], f, T)) for f in FACINGS] for k in ORDER2}
    context = [on_ground(bald(f)) for f in FACINGS]
    # the cold sheet: the eight in a fixed mixed order, numbered only
    cold = [frames[k] for k in COLD2]
    for s in (1, 4):
        labelled(cold, ['%d' % (i + 1) for i in range(len(COLD2))], s,
                 crop=None if s == 1 else HEAD_CROP, lw=24).save(os.path.join(out, 'cold_%dx.png' % s))
    # the line-up: each cut's refined pick and its alternative, her bald head as context last
    rows = [frames[k] for k in ORDER2] + [context]
    labs = ['%s %s' % k for k in ORDER2] + ['bald (context)']
    for s in (1, 4):
        labelled(rows, labs, s).save(os.path.join(out, 'lineup_%dx.png' % s))
    labelled(rows, labs, 4, crop=HEAD_CROP).save(os.path.join(out, 'heads_4x.png'))
    # the four refined picks side by side, and the four alternatives
    for name, picks in (('refined', REFINED), ('alternatives', ALTERNATIVE)):
        labelled([frames[k] for k in picks], ['%s %s' % k for k in picks], 4,
                 crop=HEAD_CROP).save(os.path.join(out, '%s_4x.png' % name))
    # the outline alone: the hair in one dark tone over her head in a mid grey
    sil = [[outline_only(region(k[0], k[1], f, T), f) for f in FACINGS] for k in ORDER2] + \
          [[outline_only(None, f) for f in FACINGS]]
    for s in (1, 4):
        labelled(sil, labs, s, crop=HEAD_CROP).save(os.path.join(out, 'outline_only_%dx.png' % s))
    # the overlays, the crown lines and the closest pairs
    overlay(None, picks=REFINED, table=T, title='refined').save(os.path.join(out, 'overlay_refined.png'))
    overlay(None, picks=ALTERNATIVE, table=T, title='alternatives').save(os.path.join(out, 'overlay_alternatives.png'))
    crown_sheet().save(os.path.join(out, 'crown_lines.png'))
    closest_sheet().save(os.path.join(out, 'closest_pairs.png'))


def named_sheet(scale=4):
    """round 3's named pairs per set: crop and pixie facing E and W, pixie and buzz facing N. Each cell: the two hairs
    alone (dark over her head in a mid grey) and where they differ (only the first in its colour, only the second in its
    colour, both a dark grey), with the pixels apart"""
    y0, y1, x0, x1 = HEAD_CROP
    tw, th = (x1 - x0) * scale, (y1 - y0) * scale
    cell = 3 * (tw + 4) + 8
    W = 12 + len(NAMED3) * cell
    Ht = len(SETS3) * (th + 60) + 10
    out = Image.new('RGBA', (W, Ht), (200, 196, 188, 255))
    d = ImageDraw.Draw(out)
    for r, (name, picks) in enumerate(SETS3):
        oy = 6 + r * (th + 60)
        for j, (f, a, b, (sh, cr, al)) in enumerate(named3(picks)):
            ra, rb = region(a[0], a[1], f, T3), region(b[0], b[1], f, T3)
            ox = 12 + j * cell
            d.text((ox, oy), 'facing %s, the %s set:' % (f, name), fill=(40, 36, 44, 255))
            d.text((ox, oy + 12), '%s %s and %s %s, %d px apart' % (a + b + (al,)), fill=(40, 36, 44, 255))
            d.text((ox, oy + 24), '(crown rows %d-%d: %d apart, %d outer edge px shared)' % (CROWN[0], CROWN[1] - 1,
                                                                                         cr, sh),
                   fill=(40, 36, 44, 255))
            diff = outline_only(None, f)
            diff[ra & ~rb, :3] = CUT_COLOUR[a[0]]
            diff[rb & ~ra, :3] = CUT_COLOUR[b[0]]
            diff[ra & rb, :3] = (60, 56, 58)
            for k, t in enumerate((outline_only(ra, f), outline_only(rb, f), diff)):
                im = Image.fromarray(t[y0:y1, x0:x1], 'RGBA').resize((tw, th), Image.NEAREST)
                out.alpha_composite(im, (ox + k * (tw + 4), oy + 38))
    return out


def review3(out):
    """round 3's critic folder: crop and pixie, two options each, beside the fixed short A and buzz A"""
    os.makedirs(out, exist_ok=True)
    rows_k = [FIXED[0]] + list(OPTS3) + [FIXED[1]]
    frames = {k: [on_ground(worn(k[0], k[1], f, T3)) for f in FACINGS] for k in rows_k}
    context = [on_ground(bald(f)) for f in FACINGS]
    # the cold sheet: the four options in a fixed mixed order, numbered only
    cold = [frames[k] for k in COLD3]
    for s in (1, 4):
        labelled(cold, ['%d' % (i + 1) for i in range(len(COLD3))], s,
                 crop=None if s == 1 else HEAD_CROP, lw=24).save(os.path.join(out, 'cold_%dx.png' % s))
    # the line-up: the four options between the two fixed cuts (context, not scored), her bald head last
    labs = ['%s %s (fixed)' % FIXED[0]] + ['%s %s' % k for k in OPTS3] + ['%s %s (fixed)' % FIXED[1], 'bald (context)']
    rows = [frames[k] for k in rows_k] + [context]
    for s in (1, 4):
        labelled(rows, labs, s, lw=96).save(os.path.join(out, 'lineup_%dx.png' % s))
    labelled(rows, labs, 4, crop=HEAD_CROP, lw=96).save(os.path.join(out, 'heads_4x.png'))
    # each set of four side by side
    for name, picks in SETS3:
        labelled([frames[k] for k in picks], ['%s %s' % k for k in picks], 4,
                 crop=HEAD_CROP).save(os.path.join(out, 'set_%s_4x.png' % name))
    # the outline alone
    sil = [[outline_only(region(k[0], k[1], f, T3), f) for f in FACINGS] for k in rows_k] + \
          [[outline_only(None, f) for f in FACINGS]]
    for s in (1, 4):
        labelled(sil, labs, s, crop=HEAD_CROP, lw=96).save(os.path.join(out, 'outline_only_%dx.png' % s))
    # the overlays (each set with the fixed two), the crown lines, the named pairs and the closest pairs
    for name, picks in SETS3:
        overlay(None, picks=picks, table=T3, title=name).save(os.path.join(out, 'overlay_%s.png' % name))
    legend = [('short', 'short A (fixed, both)'), ('crop', 'crop A3 (top) / B3 (bottom)'),
              ('pixie', 'pixie A3 (top) / B3 (bottom)'), ('buzz', 'buzz A (fixed, both)')]
    crown_sheet(blocks=SETS3, table=T3, legend=legend).save(os.path.join(out, 'crown_lines.png'))
    named_sheet().save(os.path.join(out, 'named_pairs.png'))
    closest_sheet(rows=[('the %s set' % name, (lambda p: lambda f: closest(p, f, T3))(picks)) for name, picks in SETS3]
                  + [('any of the four picks', any_pick_closest3)], table=T3).save(os.path.join(out,
                                                                                         'closest_pairs.png'))


def show(cut, opt, f, rnd='r2'):
    table = {'r1': None, 'r2': CONCEPTS2, 'r3': T3}[rnd]
    ch = worn(cut, opt, f, table)
    h = hair(cut, opt, f, table)
    print('    ' + ''.join(str(x // 10) for x in range(C.FW)))
    print('    ' + ''.join(str(x % 10) for x in range(C.FW)))
    for y in range(12, 42):
        # the hair in its own letters (o, D); under it her bald frame in lower case, her own outline as '+'
        print('%2d  %s' % (y, ''.join(h[y, x] if h[y, x] != '.' else
                                      ('.' if ch[y, x] == '.' else '+' if ch[y, x] == 'o' else ch[y, x].lower())
                                      for x in range(C.FW))))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check(sys.argv[2] if len(sys.argv) > 2 else JUDGE) else 0)
    elif cmd == 'review':
        review(sys.argv[2])
    elif cmd == 'review2':
        review2(sys.argv[2])
    elif cmd == 'review3':
        review3(sys.argv[2])
    elif cmd == 'show':
        show(*sys.argv[2:6])
