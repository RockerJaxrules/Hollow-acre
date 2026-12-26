"""The CHAT PORTRAITS, redrawn from scratch and TYPED (OWNER_QUEUE decisions 45 and 69): busts in the manner of the
reference's chat busts, at their own native size. Round 1: CAITLYN (game id mae), three concept poses in flat values, then
the picked pose finished with three faces (neutral, warm, worried). bust.py composes, checks and writes the pictures.
ROUND 2 of her bust was a new outline in its own file, bust_mae.py (after the drills, bust_d.py). ROUND 3 is DRAWN
FIRST (bust_sketch.py: curves, measured on the reference) and then turned into pixels and gone over by hand
(bust_mae3.py over bust_mae3_base.py); parts() below hands round 3 out. Round 1's parts stay here: the three concept
poses, and the body the drills and round 2 stood on.

Why typed: the last portraits (P2a, tools/art2x/bust3d, never shipped) were shapes lit by formulas and read as "pale flat
vector art" beside the reference (LESSONS "Chat portraits v2"). Nothing here is lit, shaded or outlined by a formula: every
plane, lock, fold and feature is a typed run or a typed letter.

How a bust is typed (bust.py compose): a list of PARTS on a cell of 128 x 200 (cut at the hips), painted first to last.
  a run part    '@y' sets the row, then one line a row: 'x0-x1' runs in the part's fill (a lone 'x' is one pixel),
                'L:x0-x1' in the letter L, '*n' repeats the row n times; margin notes after '|'
  a grid part   letters typed whole at (x0, y0), '.' empty: the eyes with her glasses, the nose, the mouth
  'over'        a part that only recolours the letters it names: the light, the shade and the lines of one material lie
                on that material and never on a neighbour or on the line
  a FORM        every part names its form (hair, body, face, top...). THE LINE between two forms is the one thing not
                typed: after the last part a pixel on the edge of the figure, or against a form painted before its own,
                takes the line's letter (the form on top carries the line on its own edge; two parts of one form never
                draw a line between them, so an arm joins its shoulder and a strand its hair). Lines INSIDE a form (the
                parting, the locks, the fingers, a fold) are typed.

Measured first (Sun Haven's chat busts, portraits/busts at native size: Lynn, Iris, Lucia, Anne, Catherine, Kitty, Xyla,
Zaria and four men, in their Fall and Summer clothes; STUDY AND MEASURE ONLY, nothing traced, copied or kept here):
  | measure        | the reference                                                        | hers                          |
  | native figure  | women 97-202 x 176-237 px (plain figures 97-128 x 188-197), 13-27k px | 91 x 195 in a 128 x 200 cell  |
  | what shows     | crown to the upper thigh, cut at the hips                             | the same                      |
  | the turn       | three-quarter, head and body; the far eye foreshortened (8 px to 13)  | three-quarter to the right    |
  | head           | 67-80 px with hair, 0.35-0.37 of the height; 70-80 wide               | 71 px, 0.36; 78 wide          |
  | face           | hairline to chin 39-48, 30-38 wide at the eyes                        | 47 by 39                      |
  | brow to chin   | 42-45% of the head (the features sit low under a big crown)           | 31 of 71 px, 44%              |
  | eyes           | 10-14 px with the lash, 6-9 rows; a 2 px dark lash, 3-4 iris tones    | 12 and 9 px, 8 rows           |
  | brows          | 10-12 px, 1-2 px thick, 2-4 rows over the lash, the hair's colour     | 9-10 px, 2 px, 3 rows         |
  | mouth, nose    | 9-10 px, two dark lines and the lips; a shadow and one white px       | 10 px; the same               |
  | the line       | one dark warm brown (#2a1800 / #2e1a01) on 75-100% of the silhouette; | #2e1a01 between forms         |
  |                | dark px 12-28% of the figure, 75-290 per 1000 inside it (median 120)  | 26% with her black top, 228   |
  | colours        | 34-91 a bust, median about 65                                         | 36                            |
  | skin           | 5-6 tones, luma 232 to 130, large light planes, salmon shadows        | 5: light, base, soft, shadow, deep |
  | blonde hair    | line, deep L70, shadow L111, base L143, light L179, shine L226: wide   | her sprite's own six steps;   |
  |                | ribbons, dark lines between, chunky pale patches, wedges at the tucks | three ribbons a side          |
  | dark cloth     | 4 tones, luma 45-136, one big form and a fold                         | 4 tones, one lit plane        |
  | hands          | 16-28 px, fingers 3-4 px, the line between every finger, a lit ridge   | 16 px, fingers 3 px           |
  | shoulders      | about 77 px across at three-quarter, 44 at the chest, 40 at the waist | 65 (91 with her arms), 50, 34 |
What it says: a bust is a big head (over a third of the picture) on a small turned body, the face low under a tall
crown, the eyes a seventh of the head's width each and the richest thing in the picture; a material is 4-6 flat tones
with hard edges; one warm near-black line goes all round and dozens of darker lines run inside.

CAITLYN: the same woman as her sprite (people_f.RAMPS['mae'], spr/v3/people/mae.png): 25, long blonde hair parted in the
middle and swept off her forehead, running into pink at the ends lock by lock with a peach row between; square black
glasses; grey eyes; a black tank top with a plain scoop and wide straps; a black hair tie on her right wrist; her left
thumb in her front pocket; a brown belt with a brass buckle, blue jeans. Her colours are her sprite's own letters and
hexes. An adult, natural proportions, an ordinary top, an ordinary pose; her face is the main thing in the picture.
  the poses (CONCEPT, flat values, one a material)
    A  her near arm down, the far thumb in her pocket: quiet, the hand below the cut
    B  her near hand on her hip with the elbow out, the far thumb in her pocket: PICKED. The gap between her arm and
       her waist opens the silhouette, both hands are in the picture, and it is her sprite's own stance turned
    C  her near hand up at the corner of her glasses: characterful, but the forearm covers her hair and crowds her face
  the faces (_EYES, _MOUTH: grids over the same head; the brows, the lids and the mouth each move 2-3 px)
    neutral  level brows over the frames; a closed mouth, its line rising two rows to the far corner (her
             one-sided smile)
    warm     the brows a row up and arched; the lower lids pushed up over the foot of each iris; a closed smile three
             px wider with both corners two rows up; a blush under each lens
    worried  each brow a slant, its inner end three rows over its outer end, a crease between; the upper lash lifted
             off the inner two thirds of each eye; the mouth three px narrower with its corners a row down
"""
CW, CH = 128, 200
LINE = 'o'

PAL = {
    'mae': {
        'o': '#2e1a01',
        # skin: deep, shadow, base, light (people_f.RAMPS['mae'], her sprite's own)
        '1': '#85383a', '2': '#de7e6e', '3': '#f6c9a6', '4': '#fde6c2',
        'b': '#eeb096', 'p': '#b96158', 'L': '#c2454f',
        'w': '#d3dcd6', 'g': '#fef9f0', 'i': '#2f3a3a', 'j': '#6d7d78',
        'A': '#4b2c1e', 'B': '#7a4d2b', 'C': '#b5853f', 'D': '#d9b057', 'E': '#f0d27c', 'F': '#fff0b4', 'V': '#8f6038',
        'r': '#5a2a4c', 's': '#96467a', 't': '#c9669a', 'u': '#ea8fb4', 'v': '#fbc3d2', 'h': '#e29f88',
        'k': '#1d1922', 'K': '#332c38',
        'Q': '#1a1822', 'R': '#2b2936', 'T': '#434153', 'U': '#7a788c',
        'l': '#1f2849', 'G': '#2b3a63', 'H': '#446394', 'M': '#6288b8', 'N': '#93b6da',
        'a': '#46301f', 'c': '#7d5836', 'd': '#dcb65e',
    },
}


NAME = {'mae': 'Caitlyn Coyle'}
# the faces' lines for the talk-box pictures (hers from the script's first evening; the worried one a plain line)
CHAT_LINE = {'neutral': '\u201cThere\u2019s a wake at mine. Hot food, warm stove. Follow me down.\u201d',
             'warm': '\u201cEverybody came. He\u2019d have hidden in the barn.\u201d',
             'worried': '\u201cYou\u2019re his. You\u2019ve got his chin.\u201d'}
# THE PROPOSAL for the talk box: screen px an art px (css px; whole device px either way)
CHAT_SCALE = {'desktop': 2, 'phone': 1}
# where a face may change (the brows to the chin, inside the hair), and its three parts by rows
FACE_BOX = {'mae': (41, 50, 97, 93)}
FACE_ROWS = {'mae': {'brows': (50, 58), 'eyes': (60, 79), 'mouth': (83, 92)}}

# her own numbers beside the reference's (the table in the docstring), printed by bust.py check
MEASURED = {'mae': {
    'cell': ('128 x 200, cut at the hips', 'women 97-202 x 176-237; plain figures 97-128 x 188-197'),
    'head': ('69 px with hair (y8-76), 0.35', '67-80 px, 0.35-0.37 of the height'),
    'face': ('49 tall, 39 wide at the eyes', '39-48 tall, 30-38 wide'),
    'eyes': ('11 and 9 px wide, 8 rows with the lash', '10-14 px with the lash, the far one 8; 6-9 rows'),
    'brows': ('13 and 10 px, 2 px', '10-12 px, 1-2 px'),
    'mouth': ('12 px', '9-10 px'),
    'shoulders': ('65 px, 92 with the arms', 'about 77 at three-quarter'),
    'waist': ('34 px', 'about 40'),
    'hand': ('28 px at her glasses, fingers 3-5 px', '16-28 px, fingers 3-4 px'),
    'forearm': ('44 px, a hand and a half', 'about a hand and a half'),
    'line': ('#2e1a01 between forms, the hair\'s own dark between locks', '#2a1800 / #2e1a01 on 75-100% of the silhouette'),
}}

def palette(pid):
    """her sprite's colours: the concept poses and the drills' base"""
    return PAL[pid]


def bust_palette(pid):
    """the finished bust's colours: the sprite's, and the wider range agreed for the busts (bust_mae.py)"""
    if pid == 'mae':
        import bust_mae3
        return bust_mae3.palette()
    return PAL[pid]


# ======================================================================================================================
# CAITLYN (id mae): the shapes, typed as runs. Flat, they are the concept poses (one value a material); the finished bust
# types its planes over the same shapes
# ======================================================================================================================
_HAIR_BACK = dict(name='hair_back', form='hair', fill='D', runs="""
@8
50-80
46-84
43-87
40-89
38-91        | y12
36-93
34-94
33-95
32-96        | y16
31-96 *2
30-97 *2     | y19-20
29-97 *4     | y21-24
28-98 *6     | y25-30
27-98 *10    | y31-40
26-99 *10    | y41-50
26-100 *10   | y51-60
25-100 *6    | y61-66
24-100 *6    | y67-72
24-101 *6    | y73-78
23-101 *6    | y79-84
23-102 *6    | y85-90
22-103 *6    | y91-96
22-104 *8    | y97-104
22-105 *8    | y105-112
23-106 *8    | y113-120
24-106 *16   | y121-136
25-105 *12   | y137-148
26-104 *4    | y149-152
26-104 *2    | y153-154
27-104 *4    | y155-158
28-104       | y159
28-31 33-104 | y160
29-31 33-104
30 33-40 42-104      | y162
33-40 43-46 48-93 95-104
33-40 44-46 48-86 88-93 95-104   | y164
33-40 45 89-92 95-104
34-40 90-91 95-104   | y166
34-39 90 95-104
35-39 95-103         | y168
36-38 96-102
37 97-101            | y170
98-100
99
""")

_FAR_UPPER_ARM = dict(name='far_upper_arm', form='body', fill='3', runs="""
@88
88-96
87-99
86-101
86-102       | y91
87-103 *4    | y92-95
88-104 *6    | y96-101
89-105 *10   | y102-111
90-106 *10   | y112-121
91-106 *18   | y122-139
""")

_CHEST = dict(name='chest', form='body', fill='3', runs="""
@72
57-71 *6     | the neck, y72-77
57-72 *4
56-73 *2     | y82-83
53-75
49-78        | y85
45-81
41-84        | y87
37-87
34-90        | y89
32-92
31-93        | y91
30-94 *13    | y92-104
32-93 *2
38-92 *2     | y107-108
45-91 *2     | y109-110
""")

_TOP = dict(name='top', form='top', fill='R', runs="""
@88
42-49 82-87
41-49 82-88
41-49 82-88  | y90
41-50 82-89 *2
41-51 81-90 *2       | y93-94
41-52 81-91
41-52 80-91          | y96
41-53 80-91 *2
42-54 79-92          | y99
42-55 79-92
43-56 78-92          | y101
43-57 78-92
44-58 77-92          | y103
44-59 76-92
45-61 75-91          | y105
45-62 74-91
45-64 72-91          | y107
45-67 70-91          | y108
45-91
45-92                | y110
45-93 *2
45-94 *10            | y113-122
45-93 *2
46-92 *2             | y125-126
46-90 *2
47-89 *4             | y129-132
48-88 *4
48-87 *4             | y137-140
49-86 *4
50-85 *4             | y145-148
51-84 *6             | y149-154, the waist
51-85 *4
50-86 *4             | y159-162
49-87 *4
48-89 *3             | y167-169
47-90 *3             | y170-172
""")

_BELT = dict(name='belt', form='belt', fill='c', runs="""
@173
47-90 *2
46-91 *4
""")

_JEANS = dict(name='jeans', form='jeans', fill='H', runs="""
@179
46-91 *4
45-92 *4
44-93 *5
43-95 *4
42-96 *4
""")

_FAR_FOREARM = dict(name='far_forearm', form='body', fill='3', runs="""
@136
92-106 *4
91-105 *4    | y140-143
90-104 *4
89-103 *4    | y148-151
88-101 *4
87-100 *4    | y156-159
86-98 *4
85-97 *4     | y164-167
84-95 *4
83-94 *4     | y172-175
82-93 *2     | the wrist
80-93 *2     | the hand at her front pocket, y178-179
79-93 *2
79-92 *2
79-91 *2     | y184-185
80-90 *2
81-89 *2
82-87 *2     | y190-191
""")

_FACE = dict(name='face', form='face', fill='3', runs="""
@29
61-71
55-75
51-78
48-79        | y32
46-80 *2
44-80 *2
43-80 *4     | y37-40
42-80 *4
42-79 *2     | y45-46
42-78 *5     | y47-51, the dip at the eye
42-79 *2
42-80 *9     | y54-62, the cheekbone
43-79 *2
44-79        | y65
45-78
46-78
48-77        | y68
50-76
52-75
54-74        | y71
56-73
58-72
61-70        | y74
64-68
""")

_NEAR_ARM_HIP = dict(name='near_arm', form='body', fill='3', runs="""
@89
33-41
31-43
30-44        | y91
30-45 *5     | y92-96
29-45 *4     | y97-100
28-45 *4
27-45 *4     | y105-108
26-42        | y109, the arm leaves the body
26-41
25-40        | y111
25-39
24-38 *2     | y113-114
23-37 *2
22-36 *4     | y117-120
21-35 *2
20-34 *2     | y123-124
19-33 *4
18-32 *4     | y129-132
17-31 *4     | y133-136, the elbow
16-32 *2
16-33        | y139
17-34
17-35        | y141
18-36
19-37
20-37        | y144
21-38
22-39
23-40        | y147
24-40
25-41
26-42        | y150
27-42
28-43
29-44        | y153
30-44
31-45
32-46        | y156
33-46
34-47
35-52        | y159, the hand on her hip
36-54
37-56        | y161
38-57
39-58
40-59        | y164
41-59
42-60
44-60        | y167
46-60
47-59
48-59        | y170
50-58
51-57
53-56        | y173
""")

_HAIR_FRONT = dict(name='hair_front', form='hair', fill='D', runs="""
@5
58-74
53-79
49-83
46-86        | y8
43-88
41-90
39-91        | y11
37-93
36-94
34-95        | y14
33-96
32-96
31-97 *2     | y17-18
30-98 *3
29-98 *4     | y22-25
28-99 *3     | y26-28
28-64 68-99  | y29, the parting opens
28-60 72-99
28-57 74-99  | y31
27-55 76-99
27-53 77-99
27-52 78-99  | y34
27-51 79-99
27-50 80-99
26-49 81-99  | y37
26-48 81-99 *2
26-47 81-99 *2       | y40-41
26-46 81-99 *2
26-45 81-99 *2       | y44-45
25-44 81-100 *16     | y46-61
25-45 81-100 *2
25-46 81-100 *2      | y64-65
24-47 81-100 *2
24-48 81-100 *2
24-49 81-100 *2      | y70-71
24-50 81-100 *6      | y72-77
24-49 81-101 *2
24-48 81-101 *2      | y80-81
23-47 81-101 *2
23-46 81-101         | y84
23-46 82-101
23-46 85-101         | y86
23-47 *2             | y87-88
23-33 38-47
23-31 38-47          | y90
23-30 38-47
38-47 *8             | y92-99, the strand over her shoulder
38-48 *8
39-48 *8             | y108-115
39-49 *8
40-49 *6             | y124-129
40-48 *4
41-48 *4             | y134-137
42-47 *3
42-46 *2             | y141-142
43-46 *2
44-45 *2
45                   | y147
""")

_GLASSES = dict(name='glasses', form='glasses', fill='k', edge=False, runs="""
@47
46-61 66-78
45-62 65-79
38-46 61-62 65-66 78-79      | y49, the arm back to her ear
38-46 61-66 78-79            | y50, and the bridge
45-46 61-66 78-79
45-46 61-62 65-66 78-79 *6   | y52-57
45-62 65-79
46-61 66-78                  | y59
""")

_MARKS = dict(name='marks', form='face', fill='i', edge=False, runs="""
@43
V:50-59 V:68-76      | the brows over the frames
V:47-58 V:69-78
@50
o:49-58 o:69-75
o:48-59 o:68-76      | the lashes
w:49-50 51-56 w:57-58 w:69 70-74 w:75 *4   | the eyes
@64
2:66-70
@67
p:64-70 1:72
1:62-71
p:64-69              | a one-sided mouth
""")

_TIPS = dict(name='tips', form='hair', fill='t', over=['D'], runs="""
@126
41-48 *2
40-48 *2
39-49 *20            | the strand's end
@142
24-47 *40            | the ends behind her arm
""")


_NEAR_ARM_DOWN = dict(name='near_arm', form='body', fill='3', runs="""
@89
33-41
31-43
30-44        | y91
30-45 *5
29-45 *12    | y97-108
29-43
29-42 *6     | y110-115
28-42 *8
28-41 *10    | y124-133
27-41 *8     | the elbow
27-40 *10    | y142-151
28-40 *12
28-39 *12    | y164-175
29-39 *12
29-38 *12    | y188-199
""")

_NEAR_ARM_UP = dict(name='near_arm', form='body', fill='3', runs="""
@89
33-41
31-43
30-44
30-45 *5     | y92-96
29-45 *4
28-45 *4     | y101-104
26-45 *4
24-41 *2     | y109-110
23-39 *2
21-37 *2     | y113-114
20-36 *2
18-35 *2
17-34 *2     | y119-120
16-33 *2
15-32 *2
15-31 *2     | y125-126
16-30 *2
18-28        | y129
""")

_NEAR_FOREARM_UP = dict(name='near_forearm', form='body', fill='3', runs="""
@42
42-46 *2     | her fingertips on the frame's corner
40-47 *2
38-47 *4     | y46-49
36-46 *4
34-45 *4     | y54-57
33-44 *6     | y58-63
32-43 *4     | the wrist
31-43 *4     | y68-71
30-42 *4
29-41 *4     | y76-79
27-40 *4
26-39 *4     | y84-87
25-38 *4
24-37 *4     | y92-95
22-36 *4
21-35 *4     | y100-103
20-34 *4
18-33 *4     | y108-111
17-32 *4
16-32 *4     | y116-119
15-31 *7     | y120-126
""")


# ======================================================================================================================
# CAITLYN, the finished bust (pose B): the same shapes, then every plane, lock, fold and feature typed over them
# ======================================================================================================================
# her glasses, brows and eyes, x38-79, y43-59: two square black rings (the far one narrower with the turn), the bridge, the
# arm back to her ear; the brows over the frames; in each lens a 2 px lash, a grey iris dark at the top with its glint,
# the white either side, a soft lower lid
_EYES = {
    # neutral: the brows level over the frames, their outer ends a row lower
    'neutral': dict(name='eyes', form='glasses', edge=False, grid=(38, 41, """
..........................................
..........................................
.............VVVVVVVVV........VVVVVVVV....
.........VVVVVVVV.................VVVVVVV.
..........................................
..........................................
........kkkkkkkkkkkkkkkk....kkkkkkkkkkkkk.
.......kkkkkkkkkkkkkkkkkk..kkkkkkkkkkkkkkk
kkkkkkkkkg.oooooooooo..kk..kkg.ooooooo..kk
kkkkkkkkk.oooooooooooo.kkkkkk.ooooooooo.kk
.......kk.owwiiiiiiwwo.kkkkkk.owiiiiiwo.kk
.......kk..wwiggiiiww..kk..kk..wigiiiw..kk
.......kk..wwjgiiijww..kk..kk..wjgiijw..kk
.......kk..wwjjiijjww..kk..kk..wjjijjw..kk
.......kk...wjjjjjjw...kk..kk...jjjjj...kk
.......kk...2.jjjj.2...kk..kk....jjj.2..kk
.......kk..............kk..kk...........kk
.......kKKKKKKKKKKKKKKKKk..kKKKKKKKKKKKKKk
........KKKKKKKKKKKKKKKK....KKKKKKKKKKKKK.
""")),
    # warm: the brows a row up and arched, the lower lids pushed up over the foot of each iris (a smile reaches the
    # eyes), a blush under each lens
    'warm': dict(name='eyes', form='glasses', edge=False, grid=(38, 41, """
..............VVVVVVV..........VVVVVV.....
...........VVVVVVVVVVV.......VVVVVVVVVV...
.........VVV..........................VVVV
..........................................
..........................................
..........................................
........kkkkkkkkkkkkkkkk....kkkkkkkkkkkkk.
.......kkkkkkkkkkkkkkkkkk..kkkkkkkkkkkkkkk
kkkkkkkkkg.oooooooooo..kk..kkg.ooooooo..kk
kkkkkkkkk.oooooooooooo.kkkkkk.ooooooooo.kk
.......kk.owwiiiiiiwwo.kkkkkk.owiiiiiwo.kk
.......kk..wwiggiiiww..kk..kk..wigiiiw..kk
.......kk..wwjgiiijww..kk..kk..wjgiijw..kk
.......kk..2wjjiijjw2..kk..kk..2jjijj2..kk
.......kk...22222222...kk..kk...22222...kk
.......kk..............kk..kk...........kk
.......kk..............kk..kk...........kk
.......kKKKKKKKKKKKKKKKKk..kKKKKKKKKKKKKKk
........KKKKKKKKKKKKKKKK....KKKKKKKKKKKKK.
""")),
    # worried: each brow a slant, its inner end three rows over its outer end, a crease between them; the upper lids
    # lifted off the inner halves of the eyes
    'worried': dict(name='eyes', form='glasses', edge=False, grid=(38, 41, """
..................VVVV........VVV.........
...............VVVVV..........VVVVV.......
............VVVVV.......bb.......VVVVV....
.........VVVVV..........bb.........VVVVV..
..........................................
..........................................
........kkkkkkkkkkkkkkkk....kkkkkkkkkkkkk.
.......kkkkkkkkkkkkkkkkkk..kkkkkkkkkkkkkkk
kkkkkkkkkg.ooo.........kk..kkg......oo..kk
kkkkkkkkk.oooooooooooo.kkkkkk.ooooooooo.kk
.......kk.owwiiiiiiwwo.kkkkkk.owiiiiiwo.kk
.......kk..wwiggiiiww..kk..kk..wigiiiw..kk
.......kk..wwjgiiijww..kk..kk..wjgiijw..kk
.......kk..wwjjiijjww..kk..kk..wjjijjw..kk
.......kk...wjjjjjjw...kk..kk...jjjjj...kk
.......kk...2.jjjj.2...kk..kk....jjj.2..kk
.......kk..............kk..kk...........kk
.......kKKKKKKKKKKKKKKKKk..kKKKKKKKKKKKKKk
........KKKKKKKKKKKKKKKK....KKKKKKKKKKKKK.
""")),
}
_NOSE = dict(name='nose', form='face', edge=False, grid=(65, 60, """
.....bb.
.....bb.
..g4.bb.
......b.
.22221..
"""))
_MOUTH = {
    # neutral: closed, the line rising two rows to its far corner: her one-sided smile
    'neutral': dict(name='mouth', form='face', edge=False, grid=(59, 65, """
................
............11..
.....pppp.11....
...1111111......
.....pLLLLp.....
......2222......
""")),
    # warm: a closed smile three px wider, both corners two rows up, the cheeks lifted (a blush under each lens)
    'warm': dict(name='mouth', form='face', edge=False, grid=(59, 60, """
bbbbb..........bbbb
.bbbb...........bb.
...................
...................
...................
...................
.1............1....
..1..ppppppp.1.....
...1111111111......
.....pLLLLLp.......
......2222.........
""")),
    # worried: narrower by three px, the corners a row down, the lower lip pushed up
    'worried': dict(name='mouth', form='face', edge=False, grid=(59, 65, """
................
................
......ppppp.....
....11111111....
...1..pLLp..1...
......2222......
""")),
}

# ---- her skin's planes, typed over the base: the light (4) on what faces the top left, a soft shadow (b) and the shadow
# (2) where the hair, the jaw and the frames shade her
_SKIN_FACE = dict(name='skin_face', form='face', fill='b', over=['3'], runs="""
@29
61-71        | the hair's shadow along the hairline
55-75
51-55 72-78
48-51 75-79  | y32
46-48 77-80 *2
44-46 78-80 *2
50-51 77-80  | y37, and down the near temple
49-50 77-80 *2
48-49 77-80 *2       | y40-41
47-48 77-80 *2
46-47 77-80          | y44
46-47 76-79 *2
45-46 76-78 *5       | y47-51
45-46 76-79 *2
45-46 77-80 *7       | y54-60
45-46 76-80 *2       | y61-62
46-47 76-79 *2
47-48 75-79          | y65
48-49 74-78
49-50 73-78          | y67
72-77
71-76
70-75                | y70
69-74
68-73
67-72                | y73
66-70
""")
_LIGHT_FACE = dict(name='light_face', form='face', fill='4', over=['3'], runs="""
@33
56-66
53-68 *2
51-69 *4     | y36-39
53-67
@60
47-57 *2     | under the near lens
48-58 *3
50-58        | y65
@70
60-66
61-66 *2
""")
_SKIN_BODY = dict(name='skin_body', form='body', fill='b', over=['3'], runs="""
@72
2:57-72 *2   | the jaw's shadow on her neck
2:57-72 *2
2:57-69 *2   | y76-77
57-68 *2
57-64 *2     | y80-81
@86
68-80        | under the far collarbone
70-84
@89
47-60        | under the near collarbone
44-58
@92
88-94 *12    | the far shoulder turns away
@100
62-64 73-76  | the chest, either side of the cleft
63-65 72-75
64-66 2:69 71-74     | y102
65-67 2:69 71-73
66-67 2:69 71-72 *4  | y104-107
@92
43-45 *12    | the near arm's inner side
@104
42-45 *4
@109
40-42
39-41
38-40        | y111
37-39
36-38 *2
35-37 *2     | y115-116
34-36 *4
33-35 *2     | y121-122
32-34 *2
31-33 *4     | y125-128
30-32 *4
29-31 *4     | y133-136
@139
17-30
18-31        | the forearm's underside
19-28
20-29        | y142
21-30
22-31
23-32        | y145
24-33
25-34
26-35        | y148
27-36
28-37
29-38        | y151
30-39
31-40
32-41        | y154
33-41
34-42
35-43        | y157
36-44
37-45
38-46        | y160
39-47
40-47
41-48        | y163
42-48
44-49
46-50        | y166
47-52
48-54
50-55        | y169
51-55
53-56
@92
95-98 *4     | the far arm against her body
95-99 *6
95-100 *10   | y102-111
95-100 *10
92-96 *18    | y122-139
92-96 *4
91-95 *4     | y144-147
90-94 *4
89-93 *4
88-92 *4     | y156-159
87-91 *4
86-90 *4
85-89 *4     | y168-171
84-88 *4
83-87 *2
""")
_LIGHT_BODY = dict(name='light_body', form='body', fill='4', over=['3'], runs="""
@84
58-66        | the collarbones and the near shoulder
54-70
48-62 72-76
43-58        | y87
39-54
36-46
34-42        | y90
32-40
31-38 *3     | y92-94
30-36 *4
30-34 *4     | y99-102
29-33 *4
28-32 *2     | y107-108
27-31 *2
26-30 *2     | y111-112
25-29 *2
24-28 *2
23-27 *4     | y117-120
22-26 *2
21-25 *2
20-24 *4     | y125-128
19-23 *4
18-22 *4     | y133-136
@140
31-34        | the forearm's top
33-36
35-38 *2     | y142-143
37-40 *2
39-42 *2
41-44 *2     | y148-149
43-45 *2
44-47 *2
46-48 *2     | y154-155
47-49 *2
@97
62-70 *3     | the chest's light
""")


_SKIN_DEEP = dict(name='skin_deep', form='body', fill='2', over=['3', 'b'], runs="""
@78
70-72 *6     | the far side of her neck
@102
44-45 *6     | the crease at her arm
@100
95 *36       | where the far arm goes behind her
""")
_FACE_DEEP = dict(name='face_deep', form='face', fill='2', over=['3', 'b'], runs="""
@46
45 *16       | under the hair at her temple
""")

# ---- her hair: three ribbons each side of the parting (the lines between them typed), the light on the near crown with
# a shine a ribbon, the far side and every tuck in shade, the pink coming in lock by lock with a peach row between
_TIPS_B = dict(name='tips', form='hair', fill='t', over=['D'], runs="""
@122
h:41-48 *2   | the strand turns
40-48 *6     | y124-129
40-48 *4
41-48 *4     | y134-137
42-47 *3
42-46 *2
43-46 *2
44-45 *2
45           | y147
@132
h:36-40 *2   | the hair behind her arm, lock by lock
36-40 *4     | y134-137
h:41-50 36-40 *2     | y138-139
36-50 *8     | y140-147
24-50 *30    | y148 on: the ends
""")
_HAIR_SHADE = dict(name='hair_shade', form='hair', fill='C', over=['D'], runs="""
@12
90-96        | the far crown falls away from the light
89-97 *2
88-98 *6     | y15-20
86-98 *4
84-99 *4     | y25-28
82-99 *5     | y29-33
81-90 95-100 *54     | y34-87, the far curtain, a lit stripe left in it
@29
62-64        | under the front ribbon, along the hairline
58-60
55-57
53-55        | y32
51-53
50-52
49-51        | y35
48-50
47-49
46-48 *2     | y38-39
45-47 *2
44-46 *2
43-45 *2     | y44-45
42-44 *16    | y46-61
43-45 *2
44-46 *2
45-47 *2     | y66-67
36-37 46-48 *2
36-37 47-49 *2       | y70-71
28-29 36-37 44-50 *6 | y72-77, the tuck under her jaw
28-29 36-37 43-49 *2
28-29 36-37 42-48 *2 | y80-81
28-29 35-37 41-47 *2
28-29 35-37 41-47 *5 | y84-88
@89
23-29 *30    | beside and behind her arm
@92
44-47 *16    | the strand's far side
45-48 *16    | y108-123
@109
36-50 *24    | the hair in the crook of her arm
""")
_HAIR_DEEP = dict(name='hair_deep', form='hair', fill='B', over=['D', 'C'], runs="""
@40
81-82 *47    | behind her cheek and her neck
@66
48-56 *4     | behind her neck
49-56 *4
50-56 *8     | y74-81
47-56 *5
@76
73-80 *10
@109
42-45 *6     | deep in the crook
43-46 *8
44-48 *8     | y123-130
""")
_HAIR_LIGHT = dict(name='hair_light', form='hair', fill='E', over=['D'], runs="""
@9
46-56
44-58
42-60        | y11
40-61
38-59
37-57        | y14
36-55
35-53
34-51        | y17
33-49
33-47
32-45        | y20
32-43
31-41
31-39        | y23
30-37
29-36 *4     | y25-28
29-35 *6
28-34 *6     | y35-40
26-28 32-34 *20      | y41-60, each ribbon's lit side
26-28 33-35 *11      | y61-71
@13
69-74        | the far ribbon's crest
70-77
72-79
@92
39-41 *32    | the strand's lit edge
""")
_HAIR_SHINE = dict(name='hair_shine', form='hair', fill='F', over=['E'], runs="""
@11
50-56
46-53        | the middle ribbon's shine
43-48
41-44        | y14
@17
36-39
34-37        | the outer ribbon's
33-35
@25
30-31 *5
@17
55-58
53-56        | the front ribbon's
@46
33-34 *7
@98
40 *9
""")
_HAIR_LINES = dict(name='hair_lines', form='hair', fill='B', over=['D', 'C', 'E', 'F'], runs="""
@9
A:67 *11     | the parting
A:66 *9
@12
63-64        | between the front ribbon and the middle one
61-62
59-60
57-58        | y15
55-56
53-54
51-52
50           | y19
48-49
47
46
45           | y23
44
43
42
41 *2        | y27-28
40 *2
39 *6        | y31-36
38 *24       | y37-60
38-39 *4     | y61-64, where it tucks
39 *6
40 *10       | y71-80
39 *8
@7
55-56        | between the middle ribbon and the outer one
52-54
49-51
47-48        | y10
45-46
43-44
41-42
40           | y14
38-39
37
36
35           | y18
34 *2
33 *2
32 *4        | y23-26
31 *8
30 *26       | y35-60
31 *12       | y61-72
30-31 *4     | y73-76
31 *15
@10
70-71        | the far ribbons
72-73
74-75
76-77
78-79        | y14
80-81
82
83-84
85
86           | y19
87
88
89 *3
90 *6        | y25-30
91 *54       | y31-84
""")
_HAIR_WAVES = dict(name='hair_waves', form='hair', fill='E', over=['D', 'C'], runs="""
@64
26-29        | a crest across the near lengths
27-31
29-33
31-35        | y67
33-37
35-37
@102
D:23-25      | and one beside her arm
D:23-27
D:24-29
D:26-29      | y105
D:28-29
@48
D:84-86      | the far curtain's
D:84-88
D:85-90
D:87-90      | y51
D:89-90
@104
40-42        | the strand's
40-44
41-45
43-46
""")
_TIPS_SHADE = dict(name='tips_shade', form='hair', fill='s', over=['t'], runs="""
@124
45-48 *24    | the strand's far side, in pink
@134
39-40 *14
@140
44-50 *8
@148
29-31 37-40 44-50 *30
""")
_TIPS_LIGHT = dict(name='tips_light', form='hair', fill='u', over=['t'], runs="""
@124
40-41 *18
@134
36 *14
@148
24-26 32-34 *20
""")


# ---- her top: black, shaded as one form: the light (T) on the near strap and the top of each side of the chest, a lit
# edge (U) where the cloth turns to the light, the deep step (Q) under the chest, down the far side and in the folds the
# hand on her hip pulls
_TOP_LIGHT = dict(name='top_light', form='top', fill='T', over=['R'], runs="""
@89
42-45 *10    | the near strap
43-46 *4
44-47 *4     | y103-106
46-50 *2
47-58 *2     | y109-110, one plane down her near side
47-59 *4
47-58 *4     | y115-118
@126
50-56 *4
51-57 *16    | y130-145
52-57 *10
52-56 *10    | y156-165
@109
76-84 *3     | the far side's crest
""")
_TOP_EDGE = dict(name='top_edge', form='top', fill='U', over=['R', 'T'], runs="""
@90
42 *8        | the strap's lit edge
""")
_TOP_DEEP = dict(name='top_deep', form='top', fill='Q', over=['R', 'T'], runs="""
@120
47-57 80-92
46-60 78-92  | a fold under each side of the chest
48-60 79-90  | y122
@109
90-91 *2     | the far side turns away
91-92 *2
92-93 *8     | y113-120
@125
88-91 *4
86-89 *4     | y129-132
85-88 *8
84-87 *8     | y141-148
82-84 *12    | the waist's far side
83-86 *8
@148
61-63        | the folds the hand pulls
59-61
57-59
55-57        | y151
53-55
52-54
@155
65-67
63-65
61-63        | y157
59-61
57-59
55-57
@170
48-90 *3     | the hem's shadow
""")
_BELT_BITS = dict(name='belt_bits', form='belt', fill='a', over=['c'], runs="""
@173
d:65-72
d:65 66-71 d:72 *2
d:65-72              | the buckle
@177
47-64 73-90 *2       | the belt's underside
""")
_JEANS_SHADE = dict(name='jeans_shade', form='jeans', fill='G', over=['H'], runs="""
@179
46-91        | under the belt
@180
l:68 80-91 *3
l:68 81-92 *4        | the fly and the far hip
l:68 82-93 *5
l:68 83-95 *4
l:68 84-96 *4
@180
l:72-77
l:77-79              | her pocket's mouth
""")
_JEANS_LIGHT = dict(name='jeans_light', form='jeans', fill='M', over=['H'], runs="""
@181
49-60 *6
48-61 *6     | the near thigh
47-60 *7
@182
N:51-54 *3
""")
# ---- her hands: the near one on her hip, its back to us, four fingers round the front of the hip with the line between
# every finger and a lit knuckle; the black hair tie on that wrist; the far hand's fingers outside her pocket
_HANDS = dict(name='hands', form='body', fill='1', over=['3', '4', 'b', '2'], runs="""
@162
52-53        | index and middle
54-55
56-57
58           | y165
@165
51-52        | middle and ring
53-54
55-56
57-58        | y168
@168
50-51        | ring and little
52-53
54-55
56           | y171
@161
4:48-50
@164
4:47-49      | the knuckles
@167
4:47-48
@181
83 86 89 *8  | the far hand's fingers
@153
k:43-44      | the hair tie
k:42-43
k:41-42
k:40-41      | y156
k:39-40
k:38-39
k:37-38
k:36-37      | y160
""")

BUST = {
    'mae': [_HAIR_BACK, _FAR_UPPER_ARM, _CHEST, _TOP, _BELT, _JEANS, _FAR_FOREARM, _FACE, _NEAR_ARM_HIP, _HAIR_FRONT,
            _TIPS_B, _HAIR_SHADE, _HAIR_DEEP, _HAIR_LIGHT, _HAIR_SHINE, _HAIR_WAVES, _HAIR_LINES, _TIPS_SHADE, _TIPS_LIGHT,
            _SKIN_FACE, _LIGHT_FACE, _SKIN_BODY, _LIGHT_BODY, _SKIN_DEEP, _FACE_DEEP, _TOP_LIGHT, _TOP_EDGE, _TOP_DEEP, _BELT_BITS,
            _JEANS_SHADE, _JEANS_LIGHT, _HANDS, _NOSE, 'mouth', 'eyes'],
}

CONCEPT = {
    'mae': {
        # A: her arm down, the thumb of her far hand in her pocket
        'A': [_HAIR_BACK, _FAR_UPPER_ARM, _CHEST, _TOP, _BELT, _JEANS, _FAR_FOREARM, _FACE, _NEAR_ARM_DOWN, _HAIR_FRONT,
              _GLASSES, _MARKS, _TIPS],
        # B: her near hand on her hip, the elbow out; the far thumb in her pocket
        'B': [_HAIR_BACK, _FAR_UPPER_ARM, _CHEST, _TOP, _BELT, _JEANS, _FAR_FOREARM, _FACE, _NEAR_ARM_HIP, _HAIR_FRONT,
              _GLASSES, _MARKS, _TIPS],
        # C: her near hand up, pushing her glasses up at the corner; the far thumb in her pocket
        'C': [_HAIR_BACK, _FAR_UPPER_ARM, _CHEST, _TOP, _BELT, _JEANS, _FAR_FOREARM, _FACE, _NEAR_ARM_UP, _HAIR_FRONT,
              _GLASSES, _MARKS, _TIPS, _NEAR_FOREARM_UP],
    },
}


def parts(pid, look='neutral', pose=None):
    """the parts of a bust, first to last: a concept pose (flat), or the finished bust with a look's eyes and mouth"""
    if pose:
        return CONCEPT[pid][pose]
    if pid == 'mae':                                    # round 3: drawn first, then pixels (bust_mae3.py)
        import bust_mae3
        return bust_mae3.parts(look)
    return round1(pid, look)


def round1(pid, look='neutral'):
    """round 1's finished bust (the drills' picture shows it beside them)"""
    table = {'eyes': _EYES, 'mouth': _MOUTH}
    return [table[q].get(look, table[q]['neutral']) if isinstance(q, str) else q for q in BUST[pid]]
