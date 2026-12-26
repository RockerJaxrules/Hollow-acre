"""The chat portraits' DRILLS (after Caitlyn's round 1: the bust 4 / 4.5 against today's 5 / 5.5 and hidden busts at 8 to
8.5; hair 3.5, hands 3 to 3.5, top 3.5 to 4: the gap is FORM, not finish). Three studies typed before round 2 is drawn:
her HAIR as big overlapping locks; the two HANDS of the new pose, each on its whole arm (OWNER_QUEUE 87: people use their
own limbs, nothing is drawn on); and her TOP on a ribcage. bust.py composes them (the same parts as bust_f.py: runs,
grids, forms and the line between them; here also planes kept 'on' one part, a dye table, and the hair's own dark
between two locks) and writes ONE picture, the drills beside today's portrait and round 1's bust.
    python3 -I bust.py drills <folder>      python3 -I bust.py check
Every pixel is typed. The colours are her sprite's (bust_f.PAL), but the blonde, the pink and the top take a wider range
here: a sprite's steps are too close for a bust (HAIR, TOP below).
"""
import bust_f as BF

# the bust's blonde: her sprite's hue taken deeper and richer, ochre brown to lemon. Her sprite's base (luma 177) is as
# light as the reference's LIGHT step (179); at bust size the hair needs the reference's range (deep 70 to shine 226)
HAIR = {'A': '#3f2414', 'B': '#74451c', 'C': '#a8742c', 'D': '#d09f3c', 'E': '#ecc758', 'F': '#fdec9c',
        # and her pink the same way: the sprite's hue, more colour in it, so the ends stay pink beside a black top
        'r': '#6b2452', 's': '#a93b7d', 't': '#dc5f9f', 'u': '#f590bb', 'v': '#ffcbdd'}
# her black top: the sprite's four steps and one more between its base and its light (S), so a plane can turn without a
# jump: deep, base, half-light, light, rim
TOP = {'Q': '#17151f', 'R': '#2a2835', 'S': '#3b3949', 'T': '#524f66', 'U': '#8684a0'}


def palette():
    return dict(BF.palette('mae'), **HAIR, **TOP)


# the dye: a lock's own end turns from the blonde's steps to the pink's (people_f.RAMPS['mae'] tips). The border is
# typed as teeth, pink strands reaching up between blonde ones, each lock at its own height: never a bar across
PINK = {'A': 'r', 'B': 'r', 'C': 's', 'D': 't', 'E': 'u', 'F': 'v'}


def lock(name, fill, runs):
    """one lock: its own form, so the lock over it draws the hair's dark between them"""
    return dict(name=name, form=name, group='hair', inline='A', fill=fill, runs=runs)


def on(name, fill, runs):
    return dict(name=name + '_' + fill, fill=fill, on=[name], over=list('ABCDEF'), runs=runs)


def pink(name, runs):
    return dict(name=name + '_pink', map=PINK, on=[name], runs=runs)


# ======================================================================================================================
# DRILL 1, HAIR: the blonde head, no face. A dome behind (L6) and eight locks of unequal size, each a curved wedge that
# ends in a point, each lying over the one behind:
#   N1  the big near lock: from the crown down her cheek, in to her neck, out over her shoulder, and curling in to a point
#   L2  a thin lock that leaves it at her jaw and ends on her collarbone
#   N2  the outer near lock, behind her shoulder: out at the shoulder, in behind N1, and a point that flicks out
#   NB  the longest near lock, under both: seen only below them, to its point
#   L5  the far lock: out over the far shoulder and curling in to a point
#   FB  the outer far lock, its point flicking out;  M2  the longest far lock, under both
#   L1  the big near fringe from the parting across her forehead to a point at her cheek;  L4  the far fringe;  W1  a wisp
# The crown at y8. ONE band of shine, broken, across the crown. The ends pink on BOTH sides, lock by lock
# ======================================================================================================================
_L6 = lock('L6', 'C', """
@8
60-72
56-76
52-79
49-81
47-83        | y12
45-84
43-86
41-87
40-88        | y16
39-89
38-90 *2
37-91 *2     | y20-21
36-92 *14
""")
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
27-42 *4     | y61-64, in toward her neck
28-42 *4
28-43 *4     | y69-72
29-43 *4
29-44 *8     | y77-84
28-44 *3     | y85-87, over her shoulder and out
27-43 *3
25-43 *3     | y91-93
24-42 *3
22-41 *3     | y97-99
21-40 *3
20-39 *4     | y103-106
19-38 *6     | y107-112, its belly
20-38 *4
21-38 *3     | y117-119, and it curls in
22-38 *3
24-38 *3     | y123-125
26-39 *3
28-39 *2     | y129-130
30-39 *2
32-40 *2     | y133-134
34-40 *2
35-40 *2     | y137-138
37-40
38-40        | y140
39-40
40
""")
_L2 = lock('L2', 'D', """
@52
38-42 *4     | a thin lock that leaves the big one at her jaw
38-43 *4
39-44 *4     | y60-63
39-45 *4
40-46 *4     | y68-71
41-47 *4
42-48 *3     | y76-78
43-49 *3
44-50 *3     | y82-84
46-51 *2
47-51 *2     | y87-88
48-52 *2
50-52        | y91
51-52
52
""")
_N2 = lock('N2', 'D', """
@42
24-30 *4     | the outer near lock, from behind the big one
23-30 *4
22-30 *4     | y50-53
21-30 *4
20-30 *4     | y58-61
19-30 *4
18-30 *4     | y66-69
17-30 *4
16-30 *4     | y74-77
15-30 *4
14-29 *4     | y82-85, out at her shoulder
13-28 *4
13-27 *4     | y90-93
13-25 *4
13-24 *4     | y98-101, and in again
14-23 *4
14-22 *3     | y106-108
14-21 *3
13-20 *3     | y112-114, its point flicks out
12-19 *3
11-17 *2     | y118-119
10-16 *2
9-14 *2      | y122-123
8-12 *2
7-10 *2      | y126-127
7-8
7
""")
_NB = lock('NB', 'C', """
@100
15-30 *16    | the longest near lock, under both: seen below them
16-30 *8     | y116-123
17-30 *4
17-31 *4     | y128-131
18-31 *4
19-31 *3     | y136-138
20-31 *3
21-24 26-31 *3       | y142-144, its end parts in two points
22-24 27-31 *3
23 27-31 *2          | y148-149
28-30 *6
28-29 *2     | y156-157
29 *3
""")
_L5 = lock('L5', 'C', """
@13
77-84
78-86 *2
80-88 *2     | y16-17
81-89 *2
82-91 *4     | y20-23
82-92 *4
81-92 *8     | y28-35
81-93 *16    | y36-51, the far side is the narrow one
81-94 *8
82-95 *4     | y60-63
82-96 *4
83-97 *4     | y68-71
83-98 *4
84-99 *4     | y76-79
85-100 *4
86-101 *4    | y84-87, out over the far shoulder
87-102 *4
88-103 *4    | y92-95
89-103 *4
90-103 *4    | y100-103
91-102 *4
91-101 *4    | y108-111, and it curls in
91-100 *3
90-99 *3     | y115-117
90-98 *3
89-96 *3     | y121-123
89-95 *2
88-93 *2     | y126-127
88-92 *2
88-90 *2     | y130-131
88-89
88
""")
_FB = lock('FB', 'C', """
@56
92-98 *4     | the outer far lock, from behind the far one
92-100 *4
93-102 *4    | y64-67
94-104 *4
95-106 *4    | y72-75
96-107 *4
97-108 *4    | y80-83
98-109 *8
99-110 *8    | y92-99
100-111 *8
100-112 *12  | y108-119
101-112 *4
102-112 *3   | y124-126, and it turns in to its point
103-111 *3
104-111 *3   | y130-132
105-110 *3
106-110 *2   | y136-137
107-109 *2
107-108 *2   | y140-141
107
""")
_M2 = lock('M2', 'C', """
@104
91-103 *24   | the longest far lock, under both
92-103 *8    | y128-135
93-103 *4
94-102 *3    | y140-142
95-102 *3
96-101 *3    | y146-148
96-100 *2
97-100 *2    | y151-152
97-99 *2
98-99 *2     | y155-156
98 *2
""")
_L4 = lock('L4', 'D', """
@15
67-74
67-77 *2
68-80 *2     | y18-19
70-82 *2
72-84 *2
74-85 *2     | y24-25
76-86 *2
78-86 *2
80-86 *2     | y30-31
82-86 *2
83-86 *2
84-86 *2     | y36-37
85-86 *2
85
""")
_L1 = lock('L1', 'D', """
@13
58-66
55-66
53-66
51-66 *2     | y16-17
48-65 *2
45-64 *2
43-62 *2     | y22-23
41-60 *2
40-58 *2
39-56 *2     | y28-29
38-54 *2
37-52 *2
37-50 *2     | y34-35
36-48 *2
36-46 *2
36-45 *2     | y40-41
37-44 *2
37-43 *2
38-42 *2     | y46-47
38-41 *2
39-41 *2
39-40 *2     | y52-53
40
""")
_W1 = lock('W1', 'D', """
@24
62-64 *2     | a wisp from the parting over her forehead
63-65 *2
64-66 *2
C:66 67 *2   | y30-31
C:67 68 *2
68
""")

_HAIR_PLANES = [
    # ---- the dome behind: deep at the parting, its near rim catching the light
    on('L6', 'B', """
@13
64-68 *6     | the parting
"""),
    on('L6', 'D', """
@8
60-66
56-64
52-60
49-56
46-52        | y12
"""),
    # ---- N1, the big near lock. From the crown to her cheek its outer face is lit, a plane that ends in a point; the
    # fringe's shadow lies on it; at her jaw it turns under, in shade; over her shoulder a crest of light crosses it;
    # its belly is lit down the near edge and turns under toward her body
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
@86
29-32        | the crest over her shoulder
28-35
27-38        | y88
27-40
26-41
25-41        | y91
25-40
25-38
24-36        | y94
24-33
23-30
22-27        | y97
22-25
21-23
21-23 *3     | y100-102, and down the belly's near edge
20-23 *4
19-22 *6     | y107-112
20-22 *4
21-23 *3     | y117-119
22-24 *3
24-25 *3     | y123-125
26-27 *3
"""),
    on('N1', 'C', """
@52
35-37 *6     | the strand next to her face, turning under at her jaw
35-38 *6
36-38 *4     | y64-67
37-39 *4
37-40 *4     | y72-75
38-41 *4
38-43 *5     | y80-84
@94
40-42 *3     | the belly's underside, a wedge that widens as the lock curls in
38-41 *3
36-40 *3     | y100-102
34-39 *4
31-38 *6     | y107-112
29-38 *4
28-38 *6     | y117-122
29-38 *3
31-39 *3     | y126-128
33-39 *2
34-39 *2     | y131-132
36-40 *2
37-40 *2
38-40 *2     | y137-138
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
36 *8
37 *6        | y74-79
@100
39-40 *3     | against her body
38-39 *4
37-38 *19    | y107-125
38-39 *5
@101
30 *5        | a strand's edge in the belly
29 *10       | y106-115
30 *4
31 *3        | y120-122
32 *3
33 *2
"""),
    # ---- L2, the thin lock at her jaw
    on('L2', 'E', """
@56
38-39 *4
39-40 *8     | y60-67
40-41 *4
41-42 *4
"""),
    on('L2', 'C', """
@64
44-45 *4
45-46 *4
46-47 *4     | y72-75
47-48 *3
48-49 *3
48-50 *3     | y82-84
49-51 *2
50-51 *2
51-52 *2
"""),
    # ---- N2, the outer near lock: the big lock's shadow down its inner side, a leaf of light on its bulge at her
    # shoulder, shade where it goes in behind, and its flicking point lit along the top
    on('N2', 'B', """
@42
24-25 *19    | y42-60
25-26 *4
26-27 *8     | y65-72
27-28 *12
26-27 *3     | y85-87
25-26 *3
23-24 *3     | y91-93
22-23 *3
20-21 *3     | y97-99
19-20 *3
18-19 *4     | y103-106
17-18 *6
18-19 *4     | y113-116
"""),
    on('N2', 'E', """
@62
19-20 *4
18-21 *4
17-21 *4     | y70-73
16-21 *4
15-20 *4     | y78-81
14-19 *4
13-17 *4     | y86-89
13-15 *4
13-14 *4     | y94-97
@112
13-15 *3     | the point's upper edge
12-14 *3
11-13 *2     | y118-119
10-12 *2
9-11 *2
8-9 *2       | y124-125
"""),
    on('N2', 'C', """
@94
17-22 *4
16-20 *4     | y98-101
16-19 *4
15-17 *6     | y106-111
@112
17-20 *3     | the point's underside
16-19 *3
15-17 *2     | y118-119
14-16 *2
13-14 *2
11-12 *2     | y124-125
9-10 *2
"""),
    # ---- NB, the longest near lock, the under layer: in shade, lit down its near side, the big lock's shadow across it
    on('NB', 'D', """
@118
17-19 *6
18-21 *8     | y124-131
19-22 *4
20-23 *6     | y136-141
22-24 *6
24-25 *4     | y148-151
"""),
    on('NB', 'B', """
@120
20-21 *3     | under the big lock's curl
22-23 *3
24-25 *3     | y126-128
26-27 *2
28-29 *2     | y131-132
30-31 *2
30-31 *14    | y135-148
29-30 *4
"""),
    # ---- L5, the far lock, in shade: the crown's light at its top, the far fringe's shadow, a lit ridge facing front,
    # deep where it turns away, a crest over the far shoulder, and its curl lit along the top
    on('L5', 'D', """
@12
76-82 *2
78-84 *2
80-86 *2     | y16-17
81-87 *2
82-87 *4     | y20-23
@42
83-86 *6     | the ridge
83-87 *8     | y48-55
84-87 *6
84-88 *6     | y62-67
85-88 *6
86-89 *4     | y74-77
87-90 *2
86-90        | y80, the crest over the far shoulder
86-93
87-96        | y82
87-98
88-99
88-100       | y85
89-100
90-100
91-100       | y88
93-100
95-100
97-99        | y91
@100
90-92 *4     | the curl's upper edge
91-93 *8     | y104-111
91-92 *3
90-91 *6     | y115-120
89-90 *3
"""),
    on('L5', 'E', """
@83
89-94
90-96
92-97
94-97        | y86
"""),
    on('L5', 'B', """
@24
86-87 *2     | the far fringe's shadow
87-88 *14    | y26-39
86-87 *3
@30
92 *6        | turning away
92-93 *10    | y36-45
91-93 *6
92-94 *8     | y52-59
93-95 *4
95-96 *4     | y64-67
97 *4
@44
81-82 *16    | against her cheek and neck
82-83 *8     | y60-67
83-84 *8
84 *4        | y76-79
@96
100-103 *4   | the curl's underside
99-103 *4    | y100-103
98-102 *4
97-101 *4    | y108-111
96-100 *3
95-99 *3     | y115-117
94-98 *3
93-96 *3     | y121-123
92-95 *2
91-93 *2
"""),
    # ---- FB, the outer far lock: the far lock's shadow down its inner side, a leaf of light on its bulge, its
    # flicking point lit along the top and deep underneath
    on('FB', 'B', """
@56
95-96 *4
96-97 *4
97-98 *4     | y64-67
98-99 *4
99-100 *4    | y72-75
100-101 *4
101-102 *4   | y80-83
102-103 *4
103-104 *4   | y88-91
104-105 *12
103-104 *4   | y104-107
102-103 *4
101-102 *3   | y112-114
100-101 *3
"""),
    on('FB', 'D', """
@82
104-106
104-107 *2
105-108 *4   | y85-88
106-108 *4
107-108 *3   | y93-95
@116
102-104 *8   | the point's near side
103-105 *6   | y124-129
105-106 *6
107 *4       | y136-139
"""),
    # ---- M2, the longest far lock, the under layer
    on('M2', 'B', """
@118
99 *3        | under the far lock's curl
97-98 *3
96-97 *2     | y124-125
94-95 *2
93-94 *2
93 *2        | y130-131
@120
101-103 *8   | along the outer lock
102-103 *12  | y128-139
"""),
    on('M2', 'D', """
@130
93-95 *6
94-96 *4     | y136-139
95-97 *3
96-98 *3     | y143-145
97-98 *3
97-98 *2
"""),
    # ---- L4, the far fringe
    on('L4', 'E', """
@16
69-77 *2
72-80 *2
75-82 *2     | y20-23
78-84 *2
80-85 *2
"""),
    on('L4', 'C', """
@15
67-68 *3
68-69 *2     | y18-19, its underside over her forehead
70-71 *2
72-73 *2
74-75 *2     | y24-25
76-77 *2
78-79 *2
80-81 *2     | y30-31
82-83 *2
83-84 *2
84 *2
85 *3        | y38-40
"""),
    # ---- L1, the big near fringe: one lit plane from the parting, the underside in shade, the tip deep
    on('L1', 'E', """
@14
55-63
53-63
51-63 *2     | y16-20
48-61 *2
45-58 *2
43-55 *2     | y22-26
41-52 *2
40-49 *2
39-47 *2     | y28-32
38-45 *2
37-43 *2
37-41 *2     | y34-38
36-40 *2
"""),
    on('L1', 'C', """
@13
65-66 *5     | the parting
63-65 *2     | y18-19, the underside over her forehead
62-64 *2
60-62 *2
58-60 *2     | y24-25
56-58 *2
54-56 *2
52-54 *2     | y30-31
50-52 *2
48-50 *2
46-48 *2     | y36-37
44-46 *2
43-45 *2
42-44 *2     | y42-43
41-43 *2
41-42 *2
40-41 *2     | y48-49
"""),
    on('L1', 'B', """
@50
40-41 *2
39-40 *2
40
"""),
    # ---- THE SHINE: one band across the crown, broken into five pieces, lower toward the sides; and one dab on each
    # side where a long lock turns over a shoulder
    on('L1', 'F', """
@16
55-60
52-59
50-56        | y18
51-53
@21
46-49        | the second piece
45-48
45-46        | y23
"""),
    on('L4', 'F', """
@17
71-74
72-77
75-79
79-80        | y20
"""),
    on('N1', 'F', """
@22
34-37
33-36
32-35
32-33        | y25
@89
32-36        | the dab on her shoulder
30-34
29-31
"""),
    on('L5', 'F', """
@19
84-87
85-89
87-89
@84
91-94        | the dab on the far shoulder
93-95
"""),
]

_HAIR_PINK = [
    pink('N1', """
@104
24 *2        | pink strands reaching up between the blonde ones
24-25 30
23-25 30
23-25 30-31 35       | y108
23-26 29-31 35
22-26 29-31 35-36
22-26 29-32 34-36    | y111
21-27 29-32 34-37
21-27 28-32 34-37
20-32 34-38          | y114
0-127 *28
"""),
    pink('N2', """
@96
15 *3
15 18        | y99
14-15 18
14-16 18
14-16 18-19 *2       | y102-103
0-127 *26
"""),
    pink('NB', """
@108
0-127 *53
"""),
    pink('L5', """
@100
95 *2
95 99
94-95 99     | y103
94-96 99
94-96 98-99
93-96 98-100 *2      | y106-107
92-96 98-101
92-101
0-127 *24
"""),
    pink('FB', """
@108
106 *2
106 110
105-106 110          | y111
105-107 110
105-107 109-110
104-107 109-111      | y114
103-107 109-111
102-112
0-127 *22
"""),
    pink('M2', """
@108
0-127 *50
"""),
]

DRILL_HAIR = ([_L6, _M2, _NB, _N2, _FB, BF._CHEST, BF._TOP, _N1, _L5, _L2, BF._FACE, _L4, _L1, _W1]
              + _HAIR_PLANES + _HAIR_PINK)

# ======================================================================================================================
# DRILL 2, HANDS, each on its own arm (the owner's rule, OWNER_QUEUE 87: people use their own limbs, nothing is drawn
# on). The two arms of the new pose (C) on round 1's body, a blank head with her glasses:
#   her NEAR arm: from the shoulder the upper arm comes forward and down to the elbow at chest height, so it is seen
#   short; the forearm rises in front of it from the elbow to the wrist beside her cheek (44 px: a hand and a half);
#   the hand at the corner of her glasses, seen from the back: the index finger laid over the frame's top corner, the
#   thumb under its lower corner, the other three fingers folded, their backs three rounded steps of unequal height
#   her FAR arm: the upper arm down behind her side, the elbow at her waist, the forearm forward across the belt, the
#   thumb gone under the pocket's edge and four fingers hanging on her hip, grouped, their tips at four heights
# The lines between fingers are skin shadow (b, 2, p), short, and they fade toward the knuckle: never the deep red,
# never the whole finger long
# ======================================================================================================================
_NEAR_UPPER = dict(name='near_upper', form='body', fill='3', runs="""
@104
19-44 *4     | the upper arm, coming forward: its underside rises from the elbow to the armpit
20-43        | y108
21-41
22-38
23-33        | y111
23-28
""")
_NEAR_FORE = dict(name='near_fore', form='near_fore', fill='3', runs="""
@74
23-34 *3     | the forearm, from her wrist
22-34 *3
21-33 *3     | y80-82
20-33 *3
19-32 *3     | y86-88
18-32 *3
16-31 *3     | y92-94, the muscle under the elbow swells
15-30 *3
14-29 *3     | y98-100
13-28 *3
13-27 *2     | y104-105
13-26 *2
13-25 *2     | y108-109, the elbow: the lowest point
14-24
14-23
15-22        | y112
16-20
""")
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
....3433p4333bb433b3........
.333p433b433333333b3........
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
_NEAR_ARM_PLANES = [
    dict(name='h1_light', fill='4', on=['hand_glasses'], over=['3'], runs="""
@54
23-27 *2     | the back of her hand catches the light on the little finger's side
23-28 *3
23-27 *2
24-26
"""),
    dict(name='fore_light', fill='4', on=['near_fore'], over=['3'], runs="""
@74
24-26 *3     | the forearm's lit side, a plane that ends in a point before the elbow
23-25 *3
22-24 *3     | y80-82
21-24 *3
20-23 *3     | y86-88
19-22 *3
18-21 *3     | y92-94
17-20 *3
16-18 *3     | y98-100
15-16 *3
"""),
    dict(name='fore_shade', fill='b', on=['near_fore'], over=['3'], runs="""
@74
31-33 *6     | and its far side, turning away
30-32 *6     | y80-85
29-31 *3
28-31 *3     | y89-91
27-30 *3
26-29 *3     | y95-97
25-28 *3
24-27 *3     | y101-103
22-26 *2
20-25 *2     | y106-107
17-24 *2
16-23
15-22
16-21        | y112
"""),
    dict(name='fore_deep', fill='2', on=['near_fore'], over=['3', 'b'], runs="""
@98
28 *3        | the elbow's own shadow
27 *3
26 *2        | y104-105
24-25 *2
22-24 *2
19-23
17-22        | y111
"""),
    dict(name='upper_shade', fill='b', on=['near_upper', 'chest'], over=['3', '4'], runs="""
@86
33-35 *3     | the forearm's shadow on her shoulder and upper arm
32-34 *3     | y89-91
31-34 *3
30-33 *3     | y95-97
29-32 *3
28-31 *3     | y101-103
27-30 *2
26-29 *2     | y106-107
26-43        | the underside, to the armpit
25-41        | y109
24-38
24-33
"""),
    dict(name='upper_deep', fill='2', on=['near_upper', 'chest'], over=['3', '4', 'b'], runs="""
@92
32 *6        | close under the forearm
31 *3        | y98-100
29-30 *3
28-29 *2     | y104-105
27-28 *2
26-27        | y108
25-26
24-28 *2     | y110-111
@107
42-44        | the armpit's fold
40-43
"""),
]
_FAR_UPPER = dict(name='far_upper', form='body', fill='3', runs="""
@88
88-96 *2     | the far upper arm, down behind her side: thinner than the near one, it is further off
87-99 *2
87-101 *4    | y92-95
88-102 *8
89-103 *8    | y104-111
90-103 *12
91-103 *16   | y124-139
""")
_FAR_FORE = dict(name='far_fore', form='body', fill='3', runs="""
@136
92-104 *4    | the far forearm, forward from the elbow at her waist
91-103 *4
90-102 *4    | y144-147
89-101 *4
88-100 *4    | y152-155
87-99 *4
86-98 *3     | y160-162
85-97 *2
85-95 *2     | y165-166
""")
_H2 = dict(name='hand_pocket', form='body', grid=(74, 167, """
..........34333333b23.....
..........34333333b23.....
..........34333333b23.....
..........34333333b23.....
..........34333333b23.....
..........34333333b23.....
.........343333333b23.....
.........343333333b23.....
.........343333333b23.....
........3433333333b23.....
.......34433333333b23.....
.......34433333333bb23....
.....33344333333333bb23...
...3443334333333333bb23...
..343333b3333333333bb23...
..33333bb3333333333bb23...
..33bbb233333333333bb23...
...2222b33333333333bb23...
......3433333333333bb23...
......34434434434433b23...
......343b43b43b4333b23...
......3433b433b433b33b3...
......3433b433b433b33b3...
......3433b433b433b33b3...
......3433b433b433243b3...
......3433243324332 3b3...
......34332433243 3pbb3...
......3433p43324333.......
......343bp433p4333.......
.......bbb3433p4333.......
..........343bp4b3........
..........33bb3333........
...........222............
""".replace(' ', '3')))
_FAR_ARM_PLANES = [
    dict(name='far_upper_shade', fill='b', on=['far_upper'], over=['3'], runs="""
@96
95-98 *8     | her side's shadow on the far arm, and the arm turning away
95-99 *8     | y104-111
95-100 *12
94-100 *16   | y124-139
"""),
    dict(name='far_upper_deep', fill='2', on=['far_upper'], over=['3', 'b'], runs="""
@108
95 *16       | close against her side
94 *8        | y124-131
@100
101-102 *36  | and down its far edge
"""),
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
97-100 *4
96-99 *4     | y152-155
95-98 *4
94-97 *3     | y160-162
93-96 *2
93-94 *2
"""),
    dict(name='far_fore_deep', fill='2', on=['far_fore'], over=['3', 'b'], runs="""
@136
102-103 *4
101-102 *4
100-101 *4   | y144-147
99-100 *4
98-99 *4
"""),
    dict(name='far_elbow', fill='2', on=['far_fore', 'far_upper'], over=['3', 'b', '4'], runs="""
@133
92-94        | the fold inside her far elbow: three pixels, not a line across the arm
93-96
95-97
"""),
]
_POCKET_SEAM = dict(name='pocket_seam', fill='l', on=['jeans'], over=list('HGMN'), runs="""
@179
74-75        | the pocket's mouth, running under her hand
75-76
76-77
77-78        | y182
78-79
79-80
80-81
81-82        | y186
82-83
83-84
""")
_POCKET_EDGE = dict(name='pocket_edge', form='jeans', fill='H', edge=False, runs="""
@179
l:74-75      | the pocket's edge lies over her thumb
l:75-76 74
l:76-77 74-75
l:77-78 74-76        | y182
l:78-79 74-77
l:79-80 74-78
""")


# ======================================================================================================================
# DRILL 3, CLOTH: her tank top on a ribcage and shoulders (round 1's outline: the straps, the scoop, the waist). The
# body under it is read from PLANES: the top of the chest catches the light (a leaf from the near strap's base, a slim
# crest on the far side: she is turned), the cloth falls into shade under it, the far side of the ribcage turns away,
# and the near side is pulled by the raised arm: one long fold from the near seam to the waist, a ridge of light along
# it. The FOLDS are wedges that start at a point of tension and end in a point: two at the near waist, three rising from
# the belt. A 1 px lit rim down the scoop's near edge. No shine: it is cotton
# ======================================================================================================================
def top(name, fill, runs):
    return dict(name='top_' + name, fill=fill, on=['top'], over=list('QRSTU'), runs=runs)


_TOP_FOLDS = [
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
@144
50-55        | over each fold at the near waist
50-57
@151
51-56
51-59
@147
80-84        | a fold catching light in the far side's shade
78-84
81-84
@164
54-55 *2     | the near side of each fold at the hem
53-55 *4
52-54 *3     | y170-172
@160
66-67 *6
65-67 *3     | y166-168
64-67 *4
@164
77-78 *2
76-78 *3
75-78 *4
"""),
    top('chest_light', 'T', """
@104
48-52 *2
49-56 *2
50-59 *2     | y108-109
51-60 *2
53-59 *2
55-57        | y114
@109
78-84
77-85 *2
79-84        | y112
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
46-48        | the long fold from the near seam, where her raised arm pulls: wide at the seam, a point at the waist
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
    top('waist', 'Q', """
@146
50-56        | two folds at the near waist, from the seam
50-54
50-52
@153
51-58
51-56
51-53
"""),
    top('hem', 'Q', """
@159
58           | three folds rising from the belt, each a point widening down to the hem
58 *2
57-59 *2     | y162-163
57-60 *2
56-60 *2
56-61 *2     | y168-169
55-62 *3
@156
70 *2
70-71 *2
69-71 *3     | y160-162
69-72 *3
68-72 *3
68-73 *4     | y169-172
@161
81 *2
80-82 *3
80-83 *3     | y166-168
79-84 *4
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
DRILL_CLOTH = [BF._CHEST, BF._TOP, BF._SKIN_BODY, BF._LIGHT_BODY] + _TOP_FOLDS


def only(part, names):
    """a round-1 plane kept to the parts it was typed for"""
    return dict(part, name=part['name'] + '_kept', on=names)


# the arms' figure: round 1's body, the top with the cloth drill's planes, and the two arms with their hands
DRILL_HANDS = ([_FAR_UPPER, BF._CHEST, BF._TOP, BF._BELT, BF._JEANS,
                only(BF._SKIN_BODY, ['chest']), only(BF._LIGHT_BODY, ['chest']),
                only(BF._BELT_BITS, ['belt']), only(BF._JEANS_SHADE, ['jeans']), only(BF._JEANS_LIGHT, ['jeans'])]
               + _TOP_FOLDS
               + [_POCKET_SEAM, BF._FACE, BF._GLASSES, _NEAR_UPPER, _NEAR_FORE, _H1, _FAR_FORE, _H2, _POCKET_EDGE]
               + _NEAR_ARM_PLANES + _FAR_ARM_PLANES)

DRILLS = {'hair': DRILL_HAIR, 'hands': DRILL_HANDS, 'cloth': DRILL_CLOTH}

# the drills' own numbers beside the reference's (counted on Iris, Lucia and Lynn for the hair; Lucia's, Iris's and
# Catherine's hands; Zaria's dark top and Lucia's jacket), printed by bust.py check
MEASURED = {
    'locks': ('8 and a wisp over a dome, 6-19 px wide', '6-9 big locks, 8-22 px wide, unequal'),
    'ends': ('10 points of 1-2 px after 8-25 rows of taper', 'points of 1-2 px after 8-15 rows'),
    'curve': ('the long ones bend twice: out, in, and a point that curls or flicks', 'S-curved ribbons, flicked points'),
    'overlap': ('each lock over the one behind, the hair dark between', 'a near lock over the next, the line a wedge there'),
    'outline': ('10 points, 6 gaps of background', '5-9 points, 2-4 gaps'),
    'shine': ('one band in 5 pieces of 10-23 px, and 2 dabs', 'one band in 4-6 pieces of 8-22 px, 2-3 dabs lower'),
    'tones': ('5 and the line between locks; pink 4', '5-6 and the line'),
    'range': ('luma 78 to 232, the line 43', 'luma 70 to 226, the line 8-38'),
    'hands': ('28 and 26 px; fingers 3-5 px; short soft lines', '16-28 px; fingers 3-5 px, a lit top, the line between'),
    'arms': ('upper arm short (seen end on), forearm 44 px = 1.5 hands', 'a forearm about a hand and a half'),
    'cloth': ('5 tones; planes, 9 wedges from 6 points; a 1 px rim', '3-4 tones; curved wedges from the seams; a thin lit edge'),
}
