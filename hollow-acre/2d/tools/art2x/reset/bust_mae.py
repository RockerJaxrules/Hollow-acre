"""CAITLYN's bust, ROUND 2 (id mae): a new outline after the three drills (bust_d.py), every pixel typed.
Pose C: her near hand at the corner of her glasses, on its own arm from the shoulder (OWNER_QUEUE 87); her far hand in
her pocket, the thumb outside. Her head turned three-quarter with her body, her glasses with it: the far lens the
narrow one, the bars a row closer together on the far side, the temple going back under her fingers.
What the drills settled is taken from them as typed (the dome, the far locks, the fringes, the arms, the top's planes);
what the coordinator's looks changed is typed here:
  - a LIGHT blonde (the drill's went mustard), the far side one step darker, two more locks of fringe;
  - on each side ONE lock that leads the eye from the crown to its pink end: the near one comes forward over her
    shoulder and down her chest (kept behind her raised arm, only its pink showed under her elbow), and one more lock
    lies over the far side's broad plane;
  - the chest's light a step down and broken along the form, one long fold, two wedges at the belt;
  - the far hand's fingers inside the pocket.
The face is new. Her EYES carry it: a black upper lash that thickens and lifts at the outer corner, the whole iris
under it, one clear light in each, a bright white on the near side, a soft skin shadow above and a short light line
below (the first pair, with the lid on the iris and red-brown strokes round it, read drowsy and sore). Soft brows; a
small nose, its lit side and one nostril; full lips; planes under the brow, beside the nose, along the jaw and under
the lip. Three looks change the brows, the lids AND the mouth: neutral (already friendly), warm (the lower lids come
up, the upper ones stay open, her teeth show), worried (the inner brows up and together, white over the iris, the lips
parted).
bust.py composes it (parts(look)); bust_f.py keeps round 1's parts, which the drills still stand on.
"""
import bust_f as BF
import bust_d as BD

# ---- the colours: her sprite's (bust_f.PAL), and for the bust a wider range (agreed for the busts; the sprite keeps its
# own). A LIGHT blonde: base and light pale and not orange, near-white in the shine, ochre only in the deep folds
HAIR = {'A': '#5a3a20', 'B': '#a27434', 'C': '#cfa458', 'D': '#ecd084', 'E': '#f9e7ae', 'F': '#fffbe6'}
PINK = {k: BD.HAIR[k] for k in 'rstuv'}
FACE = {'f': '#d0444a',      # her lips: a warm red
        'x': '#e66c68',      # her lower lip in the light
        'y': '#9f2c38',      # the lips' own shade
        'z': '#f5a69c',      # the light on her lower lip
        'q': '#f3b6a2',      # the flush on her cheeks
        'i': '#22403a',      # her eyes, grey-green with more colour in it than her sprite's: the ring,
        'j': '#5a8f80',      # the iris,
        'e': '#93c9b0',      # and its light
        'W': '#f6f8f2',      # the white of her near eye (the far one keeps the sprite's dimmer w)
        'n': '#a8794a'}      # her brows: soft, a light brown


def palette():
    return dict(BF.palette('mae'), **HAIR, **PINK, **BD.TOP, **FACE)


lock, on, pink, top, only = BD.lock, BD.on, BD.pink, BD.top, BD.only

# ======================================================================================================================
# HER HEAD, three-quarter: the far cheek's line close to the far eye, the chin under the mouth, a round soft jaw
# ======================================================================================================================
_FACE = dict(name='face', form='face', fill='3', runs="""
@28
54-76
51-78
49-79        | y30
47-80
46-80
45-80
44-80 *2     | y34-35
43-80 *4
43-81 *5     | y40-44, the far brow
43-80 *6
43-81 *8     | y51-58, the far cheekbone
43-80 *6     | y59-64: a round face, the cheeks full down to the mouth
44-80
45-79        | y66
45-79
46-78        | y68
47-78
48-77
49-76        | y71
51-75
53-74
55-72        | y74
57-70
60-68        | y76, her chin: round and small
""")
_GLASSES = dict(name='glasses', form='glasses', fill='k', edge=False, runs="""
@46
47-62                        | the near frame's top bar
46-63 68-80                  | y47: and the far frame's, a row lower: the bars follow the turn
46-47 62-63 67-81            | y48
40-47 62-68 80-81 *2         | y49-50: the temple back toward her ear, and the bridge
46-47 62-63 67-68 80-81 *7   | y51-57
46-47 62-63 67-81            | y58: the far frame's lower bar, a row higher
46-63 68-80                  | y59
47-62                        | y60
""")
_GLASS_LIGHT = dict(name='glass_light', form='glasses', fill='K', edge=False, over=['k'], runs="""
@46
49-60        | the light along the top of each frame
@47
70-78
@49
46 *8        | and down the near one's outer bar
""")

# ---- the two locks of fringe the drill did not have: no bare oval of forehead is left
_F2 = lock('F2', 'D', """
@18
60-66 *2     | the near inner lock: from the parting down, its tip swept to the near side over her brow
58-65 *2
57-65 *2     | y22-23
56-64 *2
55-64 *2
54-63 *4     | y28-31
53-62 *2
52-60 *2     | y34-35
51-58 *2
50-56
50-54        | y39
49-52
49-50
""")
_F3 = lock('F3', 'D', """
@19
67-72 *3     | the far inner lock: from the parting out to a point at her far temple
67-76 *4     | y22-25
68-80 *4
69-83 *4     | y30-33
71-84 *2
72-84 *2     | y36-37
73-84 *2
75-84        | y40
76-83
78-82
80-81        | y43
""")

# ======================================================================================================================
# HER ARMS (the drill's, bust_d.py): the near arm from the shoulder forward to an elbow at chest height, the forearm up
# to the hand at her glasses' corner. The far arm down her side, the forearm forward, the hand in her pocket
# ======================================================================================================================
_H1 = dict(name='hand_glasses', form='near_fore', grid=(21, 39, """
............................
............................
............................
......................333...
.....................34433..
....................34433b3.
...................344333b3.
..................34433b33..
.........3333....34433b3....
........344333..34433b3.....
.....333p44333.34433b3......
....3443p4333bp4433b3.......
....3433p43332p433b3........
.333p433p433323333b3........
3443p443b443334433b3........
34333p333333333333b3........
3433b33333333333bb3.........
343333333333333bb23.........
3433333333333bbb23..........
3433333333333bb333..........
34333333333333b44433333.....
.343333333333333344444443333
.343333333333333333333444333
..343333333333333333b44bb3..
..3433333333333bbbbbbbbb23..
...343333333333bb22222222...
...3433333333bbb22223.......
....343333333bbb223.........
....343333333bbb23..........
.....34333333bb23...........
.....3433333bb23............
....34333333bb23............
....3433333bb23.............
...34333333bb23.............
...3433333bb23..............
"""))
_FAR_FORE = dict(name='far_fore', form='body', fill='3', runs="""
@136
92-104 *4    | the far forearm, forward and in from the elbow at her waist
91-103 *4
90-102 *4    | y144-147
89-100 *3
88-99 *3     | y151-153
87-98 *3
86-96 *3     | y157-159
84-95 *3
83-93 *2     | y163-164
82-92 *2
""")
# her far hand in her pocket: the four fingers have gone in under the pocket's edge, which cuts the back of the hand
# on a slant, a knuckle at the cut for each; the thumb stays outside, down along the cloth. Nothing reaches the cell's
# bottom row
_H2 = dict(name='hand_pocket', form='body', grid=(70, 167, """
...........34333333b23..
...........34333333b23..
...........34333333b23..
...........34333333b23..
...........34333333b23..
...........34333333b23..
..........343333333b23..
..........343333333b23..
..........343333333b23..
.........3433333333b23..
.......3334433333333b23.
......3443b433333333b23.
.....3433bb333333333b23.
....3433b34433333333b23.
....34333.3344333333b23.
...34333....33333333b23.
...34333.....3344333b23.
...3433........33333b23.
..34333.........3344b23.
..34333...........33b23.
..3433.............34b3.
...3b3..............333.
...22................33.
"""))
_POCKET_SEAM = dict(name='pocket_seam', form='jeans', fill='l', edge=False, runs="""
@181
79           | the pocket's edge along the cut
80-81
82           | y183
83-84
85
86-87        | y186
88
89
90           | y189
91-92
93
""")
_FAR_ARM_PLANES = [p for p in BD._FAR_ARM_PLANES if p['name'] in ('far_upper_shade', 'far_upper_deep', 'far_elbow')] + [
    dict(name='far_fore_light', fill='4', on=['far_fore'], over=['3'], runs="""
@138
93-95 *4     | lit along the top, a plane that ends in a point
92-94 *4
91-93 *4     | y146-149
90-91 *4
89-90 *4
"""),
    dict(name='far_fore_shade', fill='b', on=['far_fore'], over=['3'], runs="""
@136
100-103 *4   | its far side
99-102 *4
98-101 *4    | y144-147
96-99 *3
95-98 *3     | y151-153
94-97 *3
93-95 *3     | y157-159
92-94 *3
90-92 *4
"""),
    dict(name='far_fore_deep', fill='2', on=['far_fore'], over=['3', 'b'], runs="""
@136
102-103 *4
101-102 *4
100-101 *4   | y144-147
98-99 *3
97-98 *3
"""),
]

# ======================================================================================================================
# HER TOP (the drill's planes; the coordinator's look: the chest's light one step down and broken along the form, ONE
# long fold from the raised arm, TWO wedges at the belt)
# ======================================================================================================================
_TOP_PLANES = [
    top('chest_half', 'S', """
@96
43-47 *2     | the near strap, and the leaf of light it opens into
43-49 *2
44-51 *2     | y100-101
45-54 *2
46-57 *2
47-60 *2     | y106-107
47-63 *2
47-64 *2
48-64 *2     | y112-113
49-63 *2
51-61
54-58        | y117
@106
77-84 *2     | the far side's crest
75-88 *2
74-89 *2     | y110-111
75-89 *2
77-87
80-85        | y115
@128
50-53        | the ridge beside the long fold
51-55
52-57        | y130
53-58
54-59
55-60
56-61        | y134
57-62 *2
58-63
59-63 *2     | y138-139
60-64
61-64 *2
62-65        | y143
63-65 *2
64-66
65-66        | y147
65-67
66-67
66
@164
54-55 *2     | the near side of each fold at the belt
53-55 *4
52-54 *3     | y170-172
@166
71-72 *3
70-72 *4
"""),
    top('chest_break', 'R', """
@101
47           | the strap's pull runs on through the light, and breaks it along the form
47-48
48-49
49-50        | y104
50-51
51-52 *2
52-53        | y108
53-54
54-55 *2
55-56        | y112
56-57
57-58 *2
58           | y116
@108
82-83        | and one through the far crest
81-82 *2
80-81 *2     | y111-112
80
"""),
    top('under', 'Q', """
@118
47-50        | the cloth falling into shade under the chest: a crescent that ends in points
46-55
46-60        | y120
47-64
49-66
52-66
56-65        | y124
60-63
@117
90-93        | and the far one, deeper: it is seen from the side
86-93
81-93
77-93        | y120
74-93
73-92
73-90
74-87        | y124
76-83
@110
67-69 *3     | the cloth pulled between
68-69 *3
68 *3        | y116-118
"""),
    top('far_side', 'Q', """
@90
86-88 *6     | the far strap turning away
88-91 *8
89-92 *6     | y104-109
@126
86-92 *2     | the far side of the ribcage, a plane that widens to the waist
84-90 *2
82-89 *4     | y130-133
81-88 *4
80-87 *4     | y138-141
79-86 *4
78-85 *4     | y146-149
78-84 *5
"""),
    top('pull', 'Q', """
@127
46-48        | the ONE long fold, from the near seam where her raised arm pulls: wide at the seam, a point at the waist
46-49
47-50
47-51        | y130
48-52
48-53
49-54
50-55        | y134
51-56
52-56
53-57
54-58        | y138
55-58
56-59
57-60
58-60        | y142
59-61
60-62
61-62
62-63        | y146
63-64
64
64-65
65           | y150
"""),
    top('hem', 'Q', """
@159
58           | TWO folds rising from the belt, a long one and a short one
58 *2
57-59 *2     | y162-163
57-60 *2
56-60 *2
56-61 *2     | y168-169
55-62 *3
@165
75 *2
74-76 *3     | y167-169
73-77 *3
"""),
    top('rim', 'U', """
@89
48 *2
49 *2
50 *2        | y93-94
51 *2
52 *2
53           | y99
54
55
56
57           | y103
58
"""),
]

# ======================================================================================================================
# HER HAIR. The eye follows one lock from the crown to its pink end on each side:
#   near: the big lock (N1) down her cheek behind her hand, forward over her shoulder between her forearm and her neck,
#   and down her chest to a pink point (the drill's hung behind her arm, and only its pink showed under her elbow)
#   far: the drill's lock (L5) over the far shoulder to its pink curl, the outer one (FB) behind it, and one more lock
#   (L7) from her far temple to her collarbone, lying over the far lock's broad plane
# The dome and the two fringes are the drill's; two inner locks of fringe are new. The far side one step darker than the
# near (C against D), ochre only in the deep folds
# ======================================================================================================================
_N1 = lock('N1', 'D', """
@13
44-52
42-52
40-51
39-50        | y16
37-49 *2
35-48 *2
33-47 *2     | y21-22
32-46 *2
31-45 *2
30-44 *2     | y27-28
29-44 *4
28-43 *4     | y33-36
27-43 *4
26-43 *8     | y41-48, down her cheek
26-42 *12
27-42 *4     | y61-64
28-42 *4
29-43 *4     | y69-72
31-44 *4
33-46 *4     | y77-80, forward over her shoulder
35-48 *4
37-50 *3     | y85-87
39-51 *4
40-52 *8     | y92-99, down her chest
41-53 *8
42-53 *4     | y108-111
43-53 *4
44-53 *3     | y116-118
45-53 *3
46-52 *3     | y122-124
47-52 *2
48-52 *2     | y127-128
49-52 *2
50-52
51-52        | y132
52
""")
_L7 = lock('L7', 'D', """
@42
87-92 *6     | one more far lock: from her far temple down the far lock's plane to a point on her collarbone
86-92 *6
86-93 *6     | y54-59
85-92 *6
85-91 *6     | y66-71
84-90 *4
83-89 *4     | y76-79
82-88 *4
81-87 *3     | y84-86
81-86 *3
80-85 *2     | y90-91
80-84 *2
80-83 *2
80-82        | y96
80-81
80
""")
_DROP = ('M2_', 'L5_B', 'W1_', 'N1_', 'N2_', 'NB_', 'L2_')
_HAIR_PLANES = [p for p in BD._HAIR_PLANES if not p['name'].startswith(_DROP)] + [
    # ---- N1, the near lock: its outer face lit from the crown to her cheek, a plane that ends in a point; the fringe's
    # shadow on it; the strand next to her face and neck in shade; a crest of light where it comes over her shoulder;
    # its near edge lit down her chest and its far side in shade
    on('N1', 'E', """
@13
44-49
42-48
40-46
39-45        | y16
37-43 *2
35-41 *2
33-39 *2     | y21-22
32-37 *2
31-35 *2
30-33 *2     | y27-28
29-32 *4
28-31 *4     | y33-36
27-31 *4
26-31 *4     | y41-44
26-30 *4
26-29 *4     | y49-52
26-28 *4
26-27 *4     | y57-60, the plane's point
@78
34-37        | the crest over her shoulder
34-39
35-41        | y80
36-43
37-45
37-46        | y83
38-47
39-48
40-49        | y86
41-49
42-49
43-48        | y89
44-47
@92
41-43 *6     | and down its near edge
42-43 *6     | y98-103
43-44 *4
"""),
    on('N1', 'C', """
@52
35-37 *6     | the strand next to her face and neck
35-38 *6
36-39 *5     | y64-68
38-42 *4
40-44 *4     | y73-76
42-46 *4
@92
49-52 *8     | its far side, down her chest
49-53 *24    | y100-123
49-52 *10
"""),
    on('N1', 'B', """
@14
52-54        | the fringe's shadow on it
50-52
48-50 *2     | y16-17
45-47 *2
42-44 *2
40-42 *2     | y22-23
38-40 *2
37-39 *2
36-38 *2     | y28-29
35-37 *2
35-36 *4     | y32-35
34-35 *6
35-36 *4     | y42-45
36-37 *4
37-38 *4     | y50-53
@46
34 *12       | a strand's edge down the lock
35 *8        | y58-65
36 *7
@100
52 *22       | against her top
"""),
    on('N1', 'F', """
@22
34-37        | its piece of the crown's band
33-36
32-35
32-33        | y25
@83
39-43        | the dab on her shoulder
40-45
42-45
"""),
    # ---- L7, the one more far lock, and its shadow on the far lock under it
    on('L7', 'E', """
@54
87-90 *4
87-89 *4     | y58-61
86-88 *4
"""),
    on('L7', 'C', """
@42
91-92 *12
92-93 *6     | y54-59
91-92 *6
90-91 *6     | y66-71
89-90 *4
88-89 *4     | y76-79
87-88 *4
86-87 *6     | y84-89
84-85 *6
"""),
    on('L5', 'B', """
@60
93 *6        | the new lock's shadow on it
92-93 *6
91-92 *4     | y72-75
90-91 *4
89-90 *4
88-89 *3     | y84-86
87-88 *3
86-87 *2
85-86 *2     | y92-93
84-85 *2
"""),
    on('L5', 'B', """
@24
86-87 *2     | the far fringe's shadow
87-88 *14    | y26-39
86-87 *3
@44
81-82 *16    | against her cheek and neck
82-83 *8     | y60-67
83-84 *8
84 *4        | y76-79
@104
99-101 *4    | the curl's underside, a thin one
98-100 *4
97-99 *3     | y112-114
96-98 *3
"""),
    on('F2', 'C', """
@22
63-64 *2     | the big fringe's shadow on it
61-62 *2
59-60 *2     | y26-27
57-58 *2
55-56 *2
@32
61-62 *2     | and its own underside
59-60 *2
57-58 *2     | y36-37
55-56
53-54
"""),
    on('F2', 'E', """
@26
62-63 *2
60-62 *2
58-61 *2     | y30-31
56-59 *2
54-57 *2
52-55 *2     | y36-37
51-53
"""),
    on('F3', 'E', """
@24
70-72 *2
71-74 *2
72-76 *2     | y28-29
74-78 *2
76-80 *2
"""),
    on('F3', 'C', """
@22
67-68 *4     | its underside over her forehead
68-69 *4
69-70 *4     | y30-33
71-72 *2
72-73 *2
73-74 *2     | y38-39
75-76
76-77
@22
70-71 *2     | the far fringe's shadow on it
72-73 *2
74-75 *2     | y26-27
76-77 *2
78-79 *2
80-81 *2     | y32-33
81-82 *2
82-83 *2
"""),
]
_HAIR_PINK = [p for p in BD._HAIR_PINK if p['name'].startswith(('L5', 'FB'))] + [
    pink('N1', """
@102
45 *2        | pink strands reaching up between the blonde ones
45 49        | y104
44-45 49
44-46 49
44-46 48-49  | y107
43-46 48-50
43-47 48-51
42-53        | y110
0-127 *24
"""),
]

# ======================================================================================================================
# HER FACE: the planes, then the features (a grid for each look: brows and eyes; her nose; a mouth for each look)
# ======================================================================================================================
def skin(name, fill, over, runs):
    return dict(name='face_' + name, fill=fill, on=['face'], over=list(over), runs=runs)


# between her collarbones round 1 typed a deeper stroke down the middle: here it is one soft shadow
_NECKLINE = [dict(name='neck_clear', fill='3', on=['chest'], over=['2'], runs="""
@100
68-70 *4
"""), dict(name='neck_soft', fill='b', on=['chest'], over=['2', '3'], runs="""
@104
68-70 *4
""")]


_FACE_PLANES = [
    skin('fringe_shade', 'b', '3', """
@20
44-81 *17    | her forehead under the fringe
"""),
    skin('far_side', 'b', '3', """
@37
78-81 *24    | the far side of her face, turning away
77-80 *6     | y61-66
76-79
75-78 *2     | y68-69
74-77
73-76        | y71
72-75
71-74
69-72        | y74
67-70
"""),
    skin('frame_shade', 'b', '3', """
@61
47-62        | her glasses' shadow on her cheeks
@60
68-80
"""),
    skin('beside_nose', 'b', '3', """
@56
69-72 *2     | beside her nose, the far side
@60
70-72
71-73
72-73        | y62
"""),
    skin('under_cheek', 'b', '3', """
@68
47-49        | under her near cheek, along the jaw
48-51
49-53        | y70
50-55
52-57
54-59        | y73
56-61
58-62
"""),
    skin('cheek_light', '4', '3', """
@39
49-57 *2     | her brow bone
@62
48-57        | her near cheekbone
48-58
49-57        | y64
@74
63-67        | her chin
"""),
    skin('flush', 'q', '3b', """
@64
47-52        | the flush on her cheeks
47-54
48-54        | y66
49-53
@63
75-78
74-78
75-77        | y65
"""),
]

# the brows and eyes of each look, x48-79, y40-58 (the frames are drawn over the dots). Her eyes carry her face: a
# black upper lash that thickens and lifts at the outer corner, the whole iris under it, one clear light in each, a
# bright white on the near side; a soft skin shadow above the lash and one short light line below, no red strokes
_EYES = {
    'neutral': dict(name='eyes', form='face', edge=False, grid=(48, 40, """
................................
................................
..nnnnnnn.......................
.nnnnnnnnnnnnn.........nnnnnn...
n.........nnnn.......nnnnnnnnnn.
.....................nn.........
................................
................................
................................
kkkbbbbbbbbb..........bbbbbbbkk.
.kkkkkkkkkkk....44b...kkkkkkkkk.
.kwWWiiiiWWWb...44b...wwiiiwwwk.
..WWiggjjiWW....44b...wigjjiww..
..WWigkkjiWWq...44b...wigkjiww..
..WWijkkeiWW....44b...wijkeiww..
..bWjeeeejWb....44b...wjeeejwb..
...bWjeejWb.....44b...bwjejwb...
....444444......44b.....4444....
................44b.............
""")),
    # warm, a real smile: the upper lids stay open, the lower lids come up two rows over the iris, the brows a row
    # higher, the light and the flush of her cheeks under the eyes
    'warm': dict(name='eyes', form='face', edge=False, grid=(48, 40, """
................................
..nnnnnnn.......................
.nnnnnnnnnnnnn.........nnnnnn...
n.........nnnn.......nnnnnnnnnn.
.....................nn.........
................................
................................
................................
................................
kkkbbbbbbbbb..........bbbbbbbkk.
.kkkkkkkkkkk....44b...kkkkkkkkk.
.kwWWiiiiWWWb...44b...wwiiiwwwk.
..WWiggjjiWW....44b...wigjjiww..
..WWigkkjiWWq...44b...wigkjiww..
..bWjjkkejWb....44b...bjjkejwb..
...bbbbbbbb.....44b....bbbbbb...
................44b.............
...qqqqqqqq.....44b....qqqqqq...
................44b.............
""")),
    # worried: the brows' inner ends up and together, a crease between them; her eyes wide, white over the iris (the
    # far iris a row smaller, so the white shows there too)
    'worried': dict(name='eyes', form='face', edge=False, grid=(48, 40, """
...........nnnn.................
........nnnnnnn....nnnn.........
.....nnnnnn.....b..nnnnnnn......
..nnnnnn........b......nnnnnn...
nnnnn.....................nnnnn.
.............................nnn
................................
................................
kkbbbbbbbbbb....................
.kkkkkkkkkkk..........bbbbbbbkk.
.kwWWWWWWWWW....44b...kkkkkkkkk.
..WWWiiiiWWWb...44b...wwwwwwwwk.
..WWiggjjiWW....44b...wwiiiwww..
..WWigkkjiWWq...44b...wigjjiww..
..WWijkkeiWW....44b...wigkjiww..
..bWjeeeejWb....44b...wjeeejwb..
...bWjeejWb.....44b...bwjejwb...
....444444......44b.....4444....
................44b.............
""")),
}
# her nose: small, the tip a little up, so its underside shows: the lit side toward us, the far side in shade, ONE
# nostril (the far one), the near wing only a soft turn; x62-72, y60-65
_NOSE = dict(name='nose', form='face', edge=False, grid=(62, 60, """
...44.b2...
..44443b2..
.3444443b2.
.b344433b2.
..b233311p.
...bbbbbb..
"""))
# her mouth for each look, x56-75, y66-74: full lips, the line between them, the shade under the lower one
_MOUTH = {
    # neutral is friendly: both corners lifted a row, joined to the line
    'neutral': dict(name='mouth', form='face', edge=False, grid=(56, 66, """
....................
..........b.........
.......fffyfff......
...11ffffffffff11...
....111111111111....
......fxxzzxxxf.....
.......yfffffy......
.......bbbbbbb......
........bbbbb.......
""")),
    # warm: a smile two px wider each side, the corners a row higher, her teeth showing
    'warm': dict(name='mouth', form='face', edge=False, grid=(56, 66, """
....................
....................
..11..fffffffff..11.
....11fffffffff11...
......1ggggggg1.....
......fxxzzzxxf.....
.......yfffffy......
........bbbbb.......
....................
""")),
    # worried: smaller, her lips parted (two dark rows between them), the corners down a row
    'worried': dict(name='mouth', form='face', edge=False, grid=(56, 66, """
....................
....................
....................
.......fffyfff......
......111111111.....
.....1..11111..1....
.......xxzzxxx......
........fffff.......
........bbbbb.......
""")),
}

FACE_BOX = (48, 40, 79, 74)
FACE_ROWS = {'brows': (40, 45), 'eyes': (48, 58), 'mouth': (66, 74)}


def parts(look='neutral'):
    """her bust's parts, first to last, with a look's brows, eyes and mouth"""
    eyes, mouth = _EYES.get(look, _EYES['neutral']), _MOUTH.get(look, _MOUTH['neutral'])
    return ([BD._L6, BD._FB,                                                      # the hair behind her
             BD._FAR_UPPER, BF._CHEST, BF._TOP, BF._BELT, BF._JEANS,
             only(BF._SKIN_BODY, ['chest']), only(BF._LIGHT_BODY, ['chest'])] + _NECKLINE
            + [only(BF._BELT_BITS, ['belt']), only(BF._JEANS_SHADE, ['jeans']), only(BF._JEANS_LIGHT, ['jeans'])]
            + _TOP_PLANES
            + [BD._NEAR_UPPER, _N1, BD._L5, _L7, _FACE] + _FACE_PLANES + [eyes, _NOSE, mouth,
               _F3, BD._L4, _F2, BD._L1, _GLASSES, _GLASS_LIGHT,
               _FAR_FORE, _H2, _POCKET_SEAM, BD._NEAR_FORE, _H1]
            + BD._NEAR_ARM_PLANES + _FAR_ARM_PLANES + _HAIR_PLANES + _HAIR_PINK)
