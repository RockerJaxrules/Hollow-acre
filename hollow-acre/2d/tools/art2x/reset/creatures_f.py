"""creatures_f.py: the creatures at the reset's density (Sun Haven's own 1x, 1 art px = 1 game unit): THE HOLLOW, A CROW and
TUCK. Every pixel typed by hand; this file holds only the drawings and their colours (creatures.py composes and checks them).

How a part is typed: one line per row, "y L-R:runs", the row's columns L to R inclusive (the reader fails if the letters do not
fill them exactly), more segments on one row after a space. In runs a letter may carry a count (b4 = bbbb). "y1..y2" types the
same row for a straight stretch. Letters are colours in the creature's own palette; 'o' is the reset's one outline (#2e1a01).
Rows and columns are the frame's own (the Hollow: today's 96x176 cell, anchor 48,171; the crow: today's 24x20, feet 12,17;
Tuck: 48x40, feet 24,37).

THE HOLLOW is today's creature (spr/lpc/hollow.png and spr/lpc/obj/scarecrow.png), redrawn, not redesigned (the owner: "same
creature"). Its features, read off today's frames at 8x and kept:
  1  the head a carved PUMPKIN, squat (39 px wide, 30 tall), five lobes, burnt orange falling to plum-brown on the right, with a
     crooked green stem;
  2  the face CARVED and lit from inside: two tall uneven triangles, inner corners low (a scowl), the right one higher and
     bigger, over one wide grin that follows the pumpkin's lower rim, a few teeth left in it; the light is the brightest thing;
  3  the neck a bare wooden POLE, 21 px of it: far too long, the head carried on it like a head on a stake;
  4  a high torn collar with two raised points;
  5  a long ragged coat, near-black violet, narrow falling shoulders flaring to a torn hem, a cool lavender edge only where the
     light strikes (its left edges), a dried dark seam down the front;
  6  sleeves too long, hanging clear of the body, ending in bare BONE hands, the fingers spread, at the hem;
  7  legs two thin wooden STICKS on wooden feet;
  8  its size: 161 px, three and a half times the player;
  9  by day on its POST: a crossbar behind the shoulders, the sleeves lashed to it with rope, the forearms hanging, the pumpkin
     slumped on its short neck with the candle OUT (the carving dark), the sticks dangling off the ground beside a thick post.
The day and the night creature are the SAME drawings: one coat, one pair of hands, one head per facing. By day the candle is out
(HOLLOW_DAY: the three light letters x y z become the dark of the hole and its cut wall), the arms are on the bar and the head
is down; at night the arms hang, the head is up and lit, and the post is gone.
"""
from core import mix, ramp, OUTLINE

T = lambda f, n, i: ramp(f, n)[i]

# ------------------------------------------------------------------------------------------------ THE HOLLOW
HOLLOW_PAL = {
    'o': OUTLINE,
    # the coat: near-black violet, three steps and the lavender edge (today's own hues and values, 450 colours down to four)
    'a': '#191420', 'b': '#2b2535', 'c': '#454054', 'd': '#8277b0',
    'r': T('cloth', 'oxblood', 1),                       # the dried seam
    # the rind: capped under the candle (LESSONS A0 r2b: the light source must be the brightest thing)
    'k': '#451a20', 'l': '#6e2f24', 'm': '#974a26', 'n': '#bd6f38',
    # the candle: the cut's lit wall, the glow, the flame
    'x': '#dd6f1e', 'y': '#ffb83e', 'z': '#fff0b4',
    # wood: dark, mid, lit
    'u': T('wood', 'dark', 1), 'v': T('wood', 'dark', 3), 'w': '#93694a',
    # bone: shade, mid, lit
    's': '#6d6674', 't': '#aaa39f', 'q': '#e3dccb',
    # rope: shade, lit
    'g': '#8a6a50', 'f': '#c9b089',
    # the stem
    'i': '#3c4a26', 'j': '#6e8238',
}
# the candle out: the flame and the glow are the hole's dark, the cut's wall is rind in shade
HOLLOW_DAY = dict(HOLLOW_PAL, z='#170c12', y='#170c12', x='#5a2620')

# for the install: the candle's light on the light layer, per facing: x, y from the anchor, radius, colour, strength (the engine
# puts today's eye glow 9 px to the side and 146 px up, ten rows over the eyes; the face is 134-138 px up); the letters x y z are
# the pixels to draw on that layer at their own colour. HOLLOW_STOOP: how far the head moves on the step
HOLLOW_CANDLE = {'S': (0, -134, 26, (255, 128, 44), .85), 'E': (15, -138, 22, (255, 128, 44), .85), 'W': (-15, -138, 22, (255, 128, 44), .85)}
HOLLOW_STOOP = {'S': (3, 5), 'N': (3, 5), 'E': (8, 3), 'W': (-8, 3)}

HOLLOW = {}

HOLLOW['stem_S'] = """
12 50-54:o5
13 49-55:oj2i3o
14 48-54:oj2i2o2
15 47-52:oj2i2o
16 46-51:oj2i2o
17 45-51:oj3i2o
18 44-52:o2j3i2o2
19 45-50:oijoio
"""
HOLLOW['stem_N'] = """
12 41-45:o5
13 40-46:oj2i3o
14 41-47:o2j2i2o
15 43-48:oj2i2o
16 44-49:oj2i2o
17 44-50:oj3i2o
18 43-51:o2j3i2o2
19 45-50:oijoio
"""
HOLLOW['head_S'] = """
17 39-54:o16
18 36-57:o3n3ln2ln2m2lmlklo3
19 34-59:o2n5ln3ln2m2lm2lkl2ko2
20 33-60:on5ln4ln3m3lm3lkl2ko
21 32-61:omn4ln4mln3m3lm4lkl2ko
22 31-62:omn4ln4mln3m4lm4l2kl2ko
23 30-62:omn3mln4m2ln2m5lm4l2kl2ko
24 30-63:omn3mln3m3ln2m5km5l2kl2ko
25 29-64:om2n2mln3m4lnm6km4l3kl3ko
26 28-64:om2n2mln3m4ln2m6km5l3kl2ko
27 28-65:om2n2mln2m5ln2m6km5l3kl3ko
28 27-65:om2n2m2ln2m5ln2m7klxm2l3kl3ko
29 27-65:om2n2m2ln2m5lnm8k2zlml3kl3ko
30 27-65:om2n2m2lnmlxkm2lnm8kz2lml3kl3ko
31 27-65:om3nm2lm2lzkm2lm8lkz3lml2kl2k2o
32 27-65:om6lm2lz2kmlm8kz4lml2kl2k2o
33 27-65:olm5lmlz3kl2m7lkz4lml2kl2k2o
34 27-64:olm5lmlz4klm6lkz6l3klk2o
35 28-64:olm4lmlz5km6lkz6l3klk2o
36 28-63:olm4l2z6km5lkz8l2klko
37 28-63:ol2m3l2z7km4lkz6y2xlxlko
38 29-62:ol2m2lyz8km3lkz4y2x2lkyxo
39 30-61:olxklx2y2z6km2lkzy2x3l2kzyo
40 31-60:oyxkl2x4y3zkml2kx2l3k2z2yo
41 32-59:oyz3k2l4x2lml4k3z4yo
42 33-58:oyz5l3k7l3z4yo
43 34-57:oxyz4l2z7l2z4xo
44 35-56:o2xyz5l3z6yxo2
45 37-54:o2lx2y2x2y3x3lo2
46 39-52:o14
"""
HOLLOW['head_E'] = """
15 47-62:o16
16 44-65:o3nln2ln3lm3lmlko3
17 42-67:o2n2ln3ln4lm4lm3lko2
18 41-68:on3ln3ln4mlm5lm3l2ko
19 40-69:omn2ln4ln3m2lm6km2l3ko
20 39-70:omn2ln4ln3m3lm7km2l3ko
21 38-70:omn2ln4mln2m4lm8kml2k2o
22 38-71:omn2ln3m2ln2m4lm8km2l2k2o
23 37-72:omn2ln3m2ln2m5lm9km2lxlko
24 36-72:om2n2ln2m3lnm6lm9kmlkz2xo
25 36-73:om2n2ln2m3lnm6lm9kmlkz3xo
26 35-73:om2n2ln2m4lm7lm5lxkmklkz4xo
27 35-73:om2n2lnm5lm7lm5lzklk2z4yxo
28 35-73:om4lnm5lm7lm4lz2klk2xy2xlko
29 35-73:om4lm6lm7lm4lz3kl3xl2k2o
30 35-73:om4lm6lm7lm4lz4kl5k2o
31 35-73:olm3lm6lm6lkm3lz5kl5k2o
32 35-72:olm3lm6lm6lkm3lz6kl3k2o
33 36-72:olm3lm6lm5lkm2lz8kl2k2o
34 36-71:olm3lm6lm5lkml2xy2z5klk2o
35 36-71:ol2m2lm6lm4l2kml3x3y2z3klko
36 37-70:olm2lm6lm4l2kl8x2y2xko
37 38-69:olm2lm5lm4l2klxkl6xlk2o
38 39-68:olmlm5lm3l3k2zykl5k3o
39 40-67:ol3m5lm2l3kxz2k2l2kzyxo
40 41-66:ol3m4lml4kxz3klz4o
41 42-65:ol3m3l7xyz3lz2yo
42 43-64:o2l4kl5x3yz2y2o2
43 45-62:o2k2l6x6o2
44 47-60:o14
"""
HOLLOW['head_W'] = """
15 33-48:o16
16 30-51:o3n3ln3lm3lmlklo3
17 28-53:o2n5ln4lm4lm2lklko2
18 27-54:omn5ln5lm5lm2lkl2ko
19 26-55:omn5ln5mlm5lm2l2kl2ko
20 25-56:omn5ln5m2lm6lm2l2kl2ko
21 25-57:omn3mln5m3lm6lm3l2kl2ko
22 24-57:om2n3mln4m4lm6lm3l2klk2o
23 23-58:omlxlnmln4m5lm7km2l3klk2o
24 23-59:oxz2knmln3m6lm7km2l3kl2k2o
25 22-59:oxz3knmln3m6lm7km2l3kl2k2o
26 22-60:oxz4kmlmkxlnm4lm7km2l4kl2k2o
27 22-60:oxyz4klmkzlnm4lm7km2l4kl2k2o
28 22-60:ol2xy2xkmlkz2lm4lm7km2l4klk3o
29 22-60:om3lxm2lkz3lm4lm6lkml5klk3o
30 22-60:om6lkz4lm4lm6lkml5klk3o
31 22-60:om6lkz5lm3lm6lkl6klk3o
32 23-60:om4lkz6lm3lm5l2kl6klk3o
33 23-59:om3lkz8lm2lm4l2kl6klk3o
34 24-59:om2lkz5y2xlml2m4l2kl6k5o
35 24-59:omlkz3y2x3ml3km3l3kl6k5o
36 25-58:olxy2x2m2l6km2l4kl5k5o
37 26-57:oml2xm3l3kxlkl6kl5k4o
38 27-56:ol7k2yzk2l6kl5k3o
39 28-55:oxyzkl2k2z2xkl5kl5k3o
40 29-54:oz4lkz3xkl5kl4k3o
41 30-53:oyz2lz3yxl5kl3k4o
42 31-52:o2y2z2yx3l5k5o2
43 33-50:o2x6l4k4o2
44 35-48:o14
"""
HOLLOW['head_N'] = """
17 41-56:o16
18 38-59:o3n3ln2lnm2lm2kl2o3
19 36-61:o2n4ln3ln2m2lm3lkl2ko2
20 35-62:on5ln4ln3m2lm3lkl3ko
21 34-63:omn4ln4ln4m3lm3lkl3ko
22 33-64:omn4ln5ln3m4lm4lkl3ko
23 33-65:omn3mln4mln3m4lm4l2kl3ko
24 32-65:omn3mln4m2ln2m5lm4l2kl2k2o
25 31-66:om2n2mln4m3ln2m5lm5l2kl2k2o
26 31-67:om2n2mln3m4ln2m5km5l2kl3k2o
27 30-67:om2n2m2ln3m4lnm6km5l2kl3k2o
28..30 30-68:om2n2mln3m5lnm6km5l3kl3k2o
31..32 30-68:om5lnm7lm7km4l4kl2k3o
33 30-68:olm4lm8lm6lkm4l4kl2k3o
34 31-68:olm3lm8lm6lkm3l5kl2k3o
35 31-67:olm3lm7lkm6lkm3l5klk3o
36..37 32-67:olm3lm6lkm5l2km2l6klk3o
38 33-66:ol2m2lm5lkm4l3km2l5klk3o
39 34-65:ol2mlm5l2km3l3kl7k4o
40 35-64:ol3km3l3km2l4kl6k4o
41 36-63:ol3kl5kl5kl6k4o
42 37-62:ol3kl5kl4kl5k4o
43 38-61:okl2kl4kl4kl4k4o
44 39-60:o2k2l4kl4kl3k3o2
45 41-58:o2k4l6k4o2
46 43-56:o14
"""
# by day, facing you: the same pumpkin tipped forward on its pole. More of the crown shows, the stem comes toward you, the
# carving slides down to the lower rim; the grin is all but hidden (the head hangs over it)
HOLLOW['head_S_bow'] = """
21 39-54:o16
22 36-57:o3n4ln3lm3lmlko3
23 34-59:o2n5ln4lm4lm3l2ko2
24 33-60:on6ln4ln2m3lm4lkl2o
25 32-61:omn6ln4ln2m3lm4lkl2ko
26 31-62:omn6lmn3mln2m3lm4lkml2ko
27 30-62:omn6mlmn3mlnm3lm5lkml2ko
28 30-63:omn5m2ln3mln2m3lm5lmlkml2o
29 29-64:omn6mln4mln2m3lm5lm2lkl2ko
30 28-64:om2n5m2ln3m2ln2m4lm5lmlkl2ko
31 28-65:om2n5m2ln3m2ln2m4lm5lmlkl2k2o
32..33 27-65:om3n4m2ln3m3lnm5lm6l2kl2k2o
34 27-65:om3n3m3ln2m4lm6lm6l2kl2k2o
35 27-65:om5nm2lm7lm6lm6l2kl2k2o
36 27-65:om7lm8lm6lm6l2kl2k2o
37 27-65:olm5lm3zkm5lm5lkz2lm2l2kl2k2o
38 27-64:olm5lm3z2km4lm5kz3lm2l2klk2o
39 28-64:olm4lm2z3km4lm5kz4lml2klk2o
40 28-63:olm4lmlz4km3lm4kz5l4klko
41 28-63:ol2m3l2z6km2lm4kz6l3klko
42 29-62:ol2m2l2z7kmlm3kz7l3k2o
43 30-61:ol2ml3xz7km2lkz4x3l2k2o
44 31-60:ol5x5z3kl3kz2x2l4k2o
45 32-59:okzl9xl11kzko
46 33-58:oz3k2l14k2z3o
47 34-57:oxz5l2z5l2z6xo
48 35-56:o2x3z12x3o2
49 37-54:o2k3l8k3o2
50 39-52:o14
"""
HOLLOW['neck'] = """
44..49 45-50:ovu3o
50..53 45-50:owvu2o
54..58 45-50:owv2uo
59 45-50:ovuvuo
60 45-50:owvuvo
61..70 45-50:owv2uo
"""
HOLLOW['neck_E'] = """
42..47 50-55:ovu3o
48..52 50-55:owvu2o
53..55 49-54:owv2uo
56 49-54:ovuvuo
57..59 49-54:owv2uo
60..70 48-53:owv2uo
"""
HOLLOW['neck_W'] = """
42..47 40-45:ovu3o
48..52 40-45:owvu2o
53..55 41-46:owv2uo
56 41-46:ovuvuo
57..59 41-46:owv2uo
60..70 42-47:owv2uo
"""
# the collar's far side, behind the pole
HOLLOW['collar_back'] = """
66 43-52:o10
67..70 43-52:a10
"""
HOLLOW['coat_S'] = """
64 42-42:o 53-53:o
65 41-43:odo 52-54:oco
66..67 41-44:odco 51-54:obao
68 41-45:odcbo 50-54:ob2ao
69 40-46:odc2bao 49-55:ob3a2o
70 40-55:odc3b2o2b3a3o
71..73 40-55:odc4br2b3a3o
74..78 39-56:odc5br2ab3a3o
79..83 38-57:odc6br2ab3a4o
84..87 37-58:odc6b2r2ab4a4o
88 36-59:odc2rc4b2r2ab5a4o
89 36-59:odc2arc3b2r2ab5a4o
90 36-59:odc3arc2b2r2ab5a4o
91 36-59:odc4a2cb2r2ab5a4o
92 35-60:odc6ab3r2ab6a4o
93..95 35-60:odc7b3r2ab6a4o
96..99 34-61:odc7b4r2ab6a5o
100..104 33-62:odc7b5r2ab6a6o
105..107 32-63:od2c6b6r2ab6a7o
108 32-63:od2c6b6r2ab3ab2a7o
109 32-63:od2c6b6r2ab3a2ba7o
110 31-64:od2c6b2ab4r2ab4a2a8o
111..114 31-64:od2c6b2ab4r2ab6a8o
115..118 30-65:od2c6b2a2b4r2ab5a3b3a4o
119..122 29-66:od2c6b3a2b4r2ab5a3b4a4o
123..126 28-67:od2c6b4a2b4r2ab5a3b5a4o
127..128 27-68:od2c5b5a3b4r2ab5a3b6a4o
129..131 27-68:od2c3ac2b4a2b5r2ab5a2b4ab2a4o
132..133 27-68:od2c3oc2b4a2b5r2ab5a2b4ob2a4o
134 27-68:od2c3oc2b4oab5r2ab5aob4ob2a4o
135..136 27-32:od2c2o 34-39:ocb3o 41-55:ob5r2ab5o 57-60:ob2o 62-68:oba4o
137 27-32:od2c2o 35-39:ob2ao 41-55:ob4or2ab4ao 57-60:ob2o 62-68:oba4o
138 28-32:odc2o 35-39:ob2ao 42-45:ob2o 47-54:orab3ao 57-60:ob2o 62-68:oba4o
139 28-32:odc2o 35-38:obao 42-45:ob2o 48-53:oab2ao 57-60:ob2o 63-68:oba3o
140 28-32:odc2o 36-37:o2 42-45:ob2o 49-52:obao 58-60:oao 63-68:oba3o
141 28-31:odco 42-44:obo 50-51:o2 59-59:o 63-67:oba2o
142 28-31:odco 42-44:oao 63-67:oba2o
143 28-31:odco 43-43:o 63-66:obao
144 28-30:odo 63-66:obao
145 28-30:odo 64-66:oao
146 29-29:o 64-66:oao
147 65-65:o
"""
HOLLOW['coat_N'] = """
63 42-42:o 53-53:o
64 41-43:odo 52-54:oao
65 41-54:odco8bao
66..67 41-54:odc4b4a3o
68 40-55:odc4b5a4o
69 40-55:oda13o
70..73 40-55:odc5b4a4o
74..78 39-56:odc5b5a5o
79..83 38-57:odc5b3ab4a4o
84..87 37-58:odc5b4ab5a4o
88..91 36-59:odc6b4ab5a5o
92..95 35-60:odc6b5ab6a5o
96..99 34-61:odc6b6ab6a6o
100..104 33-62:odc6b7a2b6a6o
105 32-63:od2c5b8a2b4aba7o
106 32-63:od2c5b8a2b3a2ba7o
107 32-63:od2c5b8a2b2a2b2a7o
108 32-63:od2c5b8a2b2ab3a7o
109 32-63:od2c5b8a2b6a7o
110..114 31-64:od2c5b3ab5a2b6a8o
115..118 30-65:od2c5b3a2b5a2b5a3b3a4o
119..122 29-66:od2c5b4a2b5a2b5a3b4a4o
123..126 28-67:od2c5b5a2b5a2b5a3b5a4o
127..128 27-68:od2c5b5a3b5a2b5a3b6a4o
129..131 27-68:od2c3acb4a2b7a2b5a2b4ab2a4o
132..133 27-68:od2c3ocb4a2b7a2b5a2b4ob2a4o
134 27-68:od2c3ocb4aob7a2b5aob4ob2a4o
135..136 27-32:od2c2o 34-39:ob3ao 41-55:ob6a2b4ao 57-60:ob2o 62-68:oba4o
137 27-32:od2c2o 34-38:ob2ao 41-55:ob5aoab4ao 57-60:ob2o 62-68:oba4o
138 27-32:od2c2o 35-38:obao 42-47:ob3ao 49-55:ob3a2o 57-60:ob2o 62-68:oba4o
139 28-32:odc2o 35-38:obao 42-47:ob3ao 50-54:ob2ao 57-60:ob2o 63-68:oba3o
140 28-32:odc2o 36-37:o2 43-46:obao 50-54:ob2ao 58-59:o2 63-68:oba3o
141 28-32:odc2o 43-46:obao 51-53:oao 63-67:oba2o
142 28-31:odco 44-45:o2 52-52:o 63-66:obao
143 28-31:odco 63-66:obao
144 28-31:odco 64-66:oao
145 28-30:odo 65-65:o
146 28-30:odo
147 29-29:o
"""
HOLLOW['coat_E'] = """
65 46-47:o2
66 45-48:odco 53-55:o3
67 45-49:odcbo 52-55:obao
68 45-55:odc2bo2b2ao
69..70 45-55:odc2b3a3o
71..76 44-56:odc3b3a4o
77..80 43-56:odc4b3a4o
81..84 42-57:odc4b4a5o
85..88 41-57:odc5b4a5o
89..92 40-57:odc5b5a5o
93..98 39-58:odc5b6a6o
99..102 38-58:odc6b6a6o
103..106 37-59:od2c5b7a7o
107..109 36-60:od2c5b8a8o
110..113 35-60:od2c5b9a8o
114..117 34-60:od2c5b10a8o
118..123 33-60:od2c5b3a2b6a8o
124..127 32-61:od2c5b4a2b6a9o
128..132 31-61:od2c5b5a2b6a9o
133 31-61:od2c4ob4a2b6a10o
134 31-61:od2c3aob4a2b6a3oa6o
135..136 31-37:od2c2ao 39-53:ob3a2b5a3o 55-61:oa5o
137 31-36:od2cao 40-52:ob2a2b4a3o 55-61:oa5o
138 32-36:odcao 40-52:ob2a2b4a3o 55-60:oa4o
139 32-36:odcao 41-51:oba2b4a2o 56-60:oa3o
140 32-35:odao 41-51:oba2b2o2a2o 56-60:oa3o
141 32-35:odao 42-46:oa2bo 49-50:o2 57-60:oa2o
142 33-35:oao 43-45:oao 57-60:oa2o
143 33-35:oao 44-44:o 58-59:o2
144 34-34:o
"""
HOLLOW['coat_W'] = """
65 48-49:o2
66 40-42:o3 47-50:obao
67 40-43:odco 46-50:ob2ao
68 40-50:odc2o2b2a2o
69..70 40-50:odc3b3a2o
71..76 39-51:odc3b4a3o
77..80 39-52:odc3b5a3o
81..84 38-53:odc4b5a4o
85..88 38-54:odc4b6a4o
89..92 38-55:odc4b6a5o
93..98 37-56:odc4b7a6o
99..102 37-57:odc4b8a6o
103..106 36-58:odc5b8a7o
107..109 35-59:odc5b9a8o
110..113 35-60:odc5b9a9o
114..117 35-61:odc5b6a2b5a6o
118..123 35-62:odc5b6a2b5a7o
124..127 34-63:odc5b7a2b6a7o
128..132 34-64:odc5b7a3b6a7o
133 34-64:odc4b8a3b6ob3a3o
134 34-64:odc4bob6a3b6ob3a3o
135..136 34-40:odc3bo 42-56:ob5a3b5o 58-64:ob2a3o
137 34-40:odc3bo 43-55:ob4a3b4o 59-64:oba3o
138 35-40:odc2bo 43-55:ob4a3b4o 59-63:oba2o
139 35-39:odcbo 44-54:ob3a3b3o 59-63:oba2o
140 35-39:odcbo 44-54:ob2o2a2b3o 60-63:oa2o
141 35-38:odbo 45-46:o2 49-53:oab2o 60-63:oa2o
142 35-38:odbo 50-52:obo 60-62:oao
143 36-37:o2 51-51:o 60-62:oao
144 61-61:o
"""
HOLLOW['arm_L'] = """
74 38-41:o4
75 36-41:o2dc2a
76..77 35-41:od2c2ba
78..79 34-41:odc3b2a
80 33-41:odc3b3a
81 33-40:odc3b2a
82..83 32-40:odc3b3a
84..85 31-39:odc3b3a
86..87 30-38:odc3b3a
88..89 29-37:odc3b3a
90..91 28-36:odc3b3a
92 28-35:odc2b3a
93 27-35:odc3b3a
94 27-34:odc2b3a
95 26-34:odc3b2ao
96 26-33:odc2b2ao
97..98 25-32:odc2b2ao
99 25-31:odc2bao
100 24-31:odc2ba2o
101 23-31:odc2a2b2o
102 23-30:odac2bao
103 23-30:odc3bao
104 24-30:odc2bao
105 23-30:odc2b2ao
106..110 23-29:odc2bao
111 22-29:odc2b2ao
112..115 22-28:odc2bao
116..122 21-27:odc2bao
123..124 20-27:odc3bao
125 20-26:odcobao
126 21-22:o2 24-26:o3
"""
HOLLOW['arm_R'] = """
74 54-57:o4
75 54-59:adb2o2
76..77 54-60:adcb2ao
78..79 54-61:adcb2a2o
80 54-62:adcb3a2o
81 55-62:adcb2a2o
82..83 55-63:adcb3a2o
84..85 56-64:adcb3a2o
86..87 57-65:adcb3a2o
88..89 58-66:adcb3a2o
90..91 59-67:adcb3a2o
92 60-67:adcb2a2o
93 60-68:adcb3a2o
94 61-68:adcb2a2o
95 61-69:odcb3a2o
96 62-69:odcb2a2o
97..98 63-70:odcb2a2o
99 64-70:odb2a2o
100 64-71:oda2b2ao
101 64-72:odba2b2ao
102 65-72:odb2abao
103 65-72:odb3a2o
104 65-71:odb2a2o
105 65-72:odb3a2o
106..110 66-72:odb2a2o
111 66-73:odb3a2o
112..115 67-73:ocb2a2o
116..122 68-74:ocb2a2o
123..124 68-75:ocb3a2o
125 69-75:oaob2ao
126 69-71:o3 73-74:o2
"""
# bare bone hands, the fingers spread; their own drawing, hung at either wrist (by day the same hands hang off the bar)
HOLLOW['hand_L'] = """
125 21-26:otqtso
126 21-26:oq2tso
127 20-26:oqtqtso
128 20-27:oqtqt2so
129 19-27:oq2tqt2so
130 18-28:oqtqtqt2s2o
131 18-28:oqoqototoso
132..133 17-28:oqo2qototoso
134 17-27:oqo2qototo2
135 16-18:oqo 20-26:oqototo
136 16-18:oto 20-26:ototoso
137 16-18:oto 20-26:ototoso
138 16-18:oso 20-25:ototo2
139 17-17:o 20-24:osoto
140 21-24:o2so
141 23-23:o
"""
HOLLOW['hand_R'] = """
125 69-74:oqt2so
126 69-74:oqt2so
127 69-75:oqt2s2o
128 68-75:osqt2s2o
129 68-76:otq2t2s2o
130 67-77:otq2tqt2s2o
131 67-77:otoqototoso
132..133 67-78:otoqototo2so
134 68-78:o2qototo2so
135 69-75:oqototo 77-79:oso
136..137 69-75:ototoso 77-79:oso
138 70-75:o2toso 77-79:oso
139 71-75:otoso 78-78:o
140 71-74:oso2
141 72-72:o
"""
HOLLOW['leg_L'] = """
132..149 41-44:owvo
150 40-45:ow2vuo
151 40-45:ovwvuo
152 40-45:ov2u2o
153..168 41-44:owvo
169 40-45:o2wvo2
170 40-45:ow2vuo
171 40-45:ov2u2o
172 40-45:o6
"""
HOLLOW['leg_R'] = """
132..149 51-54:owvo
150 50-55:ow2vuo
151 50-55:ovwvuo
152 50-55:ov2u2o
153..168 51-54:owvo
169 50-55:o2wvo2
170 50-55:ow2vuo
171 50-55:ov2u2o
172 50-55:o6
"""
HOLLOW['arm_E'] = """
73 48-53:c3b2a
74..78 47-53:adc2b2a
79..84 46-52:adc2b2a
85..92 45-51:adc2b2a
93..112 44-50:adc2b2a
113..118 45-51:adc2b2a
119..123 46-52:adc2b2a
124..128 47-53:adc2b2a
129..130 46-54:odc3b2ao
131 46-54:odcobaoao
132 47-48:o2 50-51:o2 53-53:o
"""
HOLLOW['arm_W'] = """
73 42-47:c3b2a
74..78 42-48:adc2b2a
79..84 43-49:adc2b2a
85..92 44-50:adc2b2a
93..112 45-51:adc2b2a
113..118 44-50:adc2b2a
119..123 43-49:adc2b2a
124..128 42-48:adc2b2a
129..130 41-49:odc3b2ao
131 41-49:odocbobao
132 42-42:o 44-45:o2 47-48:o2
"""
HOLLOW['hand_E'] = """
130..131 48-53:oqt2so
132 48-54:oq2t2so
133 47-54:oq2t2s2o
134 47-55:oqtqt2s2o
135..136 47-55:oqototoso
137..138 46-55:oqo2totoso
139 46-55:oto2totoso
140 46-54:oto2toso2
141 46-48:oto 49-53:otoso
142 46-48:oso 49-53:ososo
143 47-47:o 49-53:o3so
144 52-52:o
"""
HOLLOW['hand_W'] = """
130..131 42-47:oqt2so
132 41-47:oq2t2so
133 41-48:oq2t3so
134 40-48:oq2tqt2so
135..136 40-48:otoqototo
137..138 40-49:otoqoto2so
139 40-49:otototo2so
140 41-49:o2toto2so
141 42-46:ototo 47-49:oso
142 42-46:ososo 47-49:oso
143 42-46:oso3 48-48:o
144 43-43:o
"""
# side on the feet are flat wooden soles, two slats, toes the way it faces; the far leg a step darker and a row or two up
HOLLOW['leg_E'] = """
130..149 46-50:owvuo
150 45-50:ow2vuo
151 45-50:owv2uo
152 45-50:o2v2uo
153..165 46-50:owvuo
166 46-54:owvuo5
167 45-55:ow3v5uo
168 45-55:ov9o
169 45-55:ou9o
170 45-55:ov8uo
171 46-54:o9
"""
HOLLOW['farleg_E'] = """
130..162 52-55:ovuo
163 52-59:ovuo5
164 51-60:ov6u2o
165 51-60:ou8o
166 52-59:o8
"""
HOLLOW['leg_W'] = """
130..149 45-49:owvuo
150 45-50:owv2uo
151 45-50:owv2uo
152 45-50:owvu2o
153..165 45-49:owvuo
166 41-49:o5wvuo
167 40-50:ow3v5uo
168 40-50:ov9o
169 40-50:ou9o
170 40-50:ov8uo
171 41-49:o9
"""
HOLLOW['farleg_W'] = """
130..162 40-43:ovuo
163 36-43:o5vuo
164 35-44:ov6u2o
165 35-44:ou8o
166 36-43:o8
"""

# ---- the post, by day. The bar lies behind the shoulders, the sleeves are lashed to it, the upright shows under the coat with the
# sticks dangling beside it, clear of the ground
HOLLOW['bar'] = """
75 7-88:o82
76 6-89:owuw79uo
77 6-89:owuv40w12v27uo
78 6-89:ovuv18u9v34u11v7uo
79 6-89:ouvu79uo
80 7-88:o82
"""
HOLLOW['upright'] = """
132..142 44-51:ow2v2u2o
143 44-51:ow2vu3o
144..150 44-51:ow2v2u2o
151 44-51:owvwvu2o
152 44-51:ow2uvu2o
153 44-51:owvuvu2o
154..166 44-51:ow2v2u2o
167 44-51:owv3u2o
168 44-51:ov4u2o
169 44-51:ov3u3o
170 45-50:ov2u2o
171 46-49:o4
"""
HOLLOW['postleg_L'] = """
132..155 41-44:owvo
156 40-44:ow2vo
157 40-44:ov2uo
158 41-44:o4
"""
HOLLOW['postleg_R'] = """
132..157 51-54:owvo
158 51-55:ow2vo
159 51-55:ov2uo
160 51-54:o4
"""
HOLLOW['sleeve_L'] = """
74 33-40:o8
75 27-40:o6d4c4
76 23-40:o4d6c8
77 21-40:o2d4c8b6
78 20-40:od2c7b11
79 19-40:odc5b13a2
80 18-40:odc4b8a9
81 17-40:odc4b5a5o8
82 16-33:odc4b4a2o6
83 15-28:odc4b3a2o3
84 14-26:odc3b4a2o2
85 13-25:odc3b4a2o2
86 12-24:odc3b4a2o2
87 11-23:odc3b4a2o2
88 10-21:odc3b4a2o
89 9-20:odc3b4a2o
90 8-19:odc3b4a2o
91 7-18:odc3b4a2o
92 6-17:odc3b4a2o
93 6-17:o2c2ob2o2a2o
94 7-8:o2 11-12:o2 15-16:o2
"""
HOLLOW['sleeve_R'] = """
74 55-62:o8
75 55-68:c4d4o6
76 55-72:b4c6d4o4
77 55-74:b8c8b2o2
78 55-75:b12c5b3o
79 55-76:a4b10c4b3o
80 55-77:a10b7c3b2o
81 55-78:o8a5b6c2b2o
82 62-79:o6a2b5c2b2o
83 67-80:o3a2b5cb2o
84 69-81:o2a2b4cb3o
85 70-82:o2a2b4cb3o
86 71-83:o2a2b4cb3o
87 72-84:o2a2b4cb3o
88 74-85:oa2b4cb3o
89 75-86:oa2b4cb3o
90 76-87:oa2b4cb3o
91 77-88:oa2b4cb3o
92 78-89:oa2b4cb3o
93 78-89:oa2o2b2ob2o2
94 79-80:o2 83-84:o2 86-87:o2
"""
HOLLOW['ropes_S'] = """
73 24-26:o3 69-71:o3
74 23-27:of2go 68-72:of2go
75 23-27:ofgfo 68-72:ofgfo
76 23-27:of2go 68-72:of2go
77 23-27:ogfgo 68-72:ogfgo
78 23-27:of2go 68-72:of2go
79 23-27:ofgfo 68-72:ofgfo
80 23-27:of2go 68-72:of2go
81 23-27:ogfgo 68-72:ogfgo
82 23-28:of2goo 67-72:oof2go
83 24-29:o3fgo 66-71:ogfo3
84 27-29:ogo 66-68:ogo
85 28-28:o 67-67:o
"""
HOLLOW['stem_bow'] = """
18 48-51:o4
19 47-52:oj3io
20 46-52:oj3i2o
21..22 46-51:oj2i2o
23 45-51:oj3i2o
24 44-51:oj3i3o
25 43-52:o2j3i3o2
26 43-52:oj2oi2oi2o
27 44-45:o2 47-48:o2 50-51:o2
"""
HOLLOW['backpost'] = """
62 46-49:o4
63 45-50:owv2uo
64..72 45-50:owv2uo
73 43-52:o2f2gf2go2
74 43-52:ofgof2ogfo
75 43-52:ogfgogfg2o
76 43-52:o2gfgfg2o2
77 43-52:o2fgf2go3
78 43-52:ofgfogfgfo
79 43-52:ofgo2f2ogo
80 43-52:o3gf2go3
81 44-51:o2fg2fo2
82..88 45-50:owv2uo
89 45-50:ovuvuo
90 45-50:owvuvo
91..102 45-50:owv2uo
103 45-50:ov2u2o
104 46-49:ov2o
105 47-48:o2
"""
HOLLOW['postarm_E'] = """
73 46-54:o9
74 45-55:ow8uo
75 45-55:owv6wuo
76 45-55:owvw4vwuo
77 45-55:owvwv2wvwuo
78 45-55:owvwvuwvwuo
79 45-55:owvw4vwuo
80 45-55:owv6wuo
81 45-55:ow2v4u2uo
82 45-55:ou9o
83 44-55:odo9o
84 44-54:ofgf2gf2gfo
85 44-53:ogf2gf2gfo
86 44-53:o2dcb3ao2
87..92 44-52:odc2b2a2o
93..101 45-52:odc2b2ao
102 44-53:odc3b2a2o
103 44-53:odcob2oa2o
104 45-46:o2 48-49:o2 51-52:o2
"""
HOLLOW['postarm_W'] = """
73 41-49:o9
74 40-50:ow8uo
75 40-50:owv6wuo
76 40-50:owvw4vwuo
77 40-50:owvwv2wvwuo
78 40-50:owvwvuwvwuo
79 40-50:owvw4vwuo
80 40-50:owv6wuo
81 40-50:ow2v4u2uo
82 40-50:ou9o
83 40-51:o10ao
84 41-51:ofgf2gf2gfo
85 42-51:ofgf2gf2go
86 42-51:o2dcb3ao2
87..92 43-51:odc2b2a2o
93..101 43-50:odc2b2ao
102 42-51:odc3b2a2o
103 42-51:oc2ob2oa2o
104 43-44:o2 46-47:o2 49-50:o2
"""
HOLLOW['backstub_E'] = """
62 41-44:o4
63..76 40-45:owv2uo
77 40-45:o6
"""
HOLLOW['backstub_W'] = """
62 51-54:o4
63..76 50-55:owv2uo
77 50-55:o6
"""
HOLLOW['stepleg_E'] = """
128..132 47-51:owvuo
133..135 48-52:owvuo
136..137 49-53:owvuo
138..140 50-54:owvuo
141..143 51-55:owvuo
144..145 52-56:owvuo
146..147 53-57:owvuo
148 52-58:ow2vu2o
149 52-58:owv3uo
150 53-59:o2v2u2o
151 54-58:owvuo
152..153 55-59:owvuo
154..156 56-60:owvuo
157..159 57-61:owvuo
160..161 58-62:owvuo
162..165 59-63:owvuo
166 59-67:owvuo5
167 58-68:ow3v5uo
168 58-68:ov9o
169 58-68:ou9o
170 58-68:ov8uo
171 59-67:o9
"""
HOLLOW['stepfar_E'] = """
128..132 48-51:ovuo
133..135 47-50:ovuo
136..138 46-49:ovuo
139..141 45-48:ovuo
142..144 44-47:ovuo
145..147 43-46:ovuo
148..150 42-45:ovuo
151..153 41-44:ovuo
154..156 40-43:ovuo
157..159 39-42:ovuo
160..162 38-41:ovuo
163 37-44:o2vuo4
164 36-45:ov6u2o
165 36-45:ou8o
166 37-44:o8
"""
HOLLOW['stepleg_W'] = """
128..132 44-48:owvuo
133..135 43-47:owvuo
136..137 42-46:owvuo
138..140 41-45:owvuo
141..143 40-44:owvuo
144..145 39-43:owvuo
146..147 38-42:owvuo
148 37-43:ow2v2uo
149 37-43:owv3uo
150 36-42:owv2u2o
151 37-41:owvuo
152..153 36-40:owvuo
154..156 35-39:owvuo
157..159 34-38:owvuo
160..161 33-37:owvuo
162..165 32-36:owvuo
166 28-36:o5wvuo
167 27-37:ow3v5uo
168 27-37:ov9o
169 27-37:ou9o
170 27-37:ov8uo
171 28-36:o9
"""
HOLLOW['stepfar_W'] = """
128..132 44-47:ovuo
133..135 45-48:ovuo
136..138 46-49:ovuo
139..141 47-50:ovuo
142..144 48-51:ovuo
145..147 49-52:ovuo
148..150 50-53:ovuo
151..153 51-54:ovuo
154..156 52-55:ovuo
157..159 53-56:ovuo
160..162 54-57:ovuo
163 51-58:o4vuo2
164 50-59:ov6u2o
165 50-59:ou8o
166 51-58:o8
"""
HOLLOW['reach_E'] = """
84 54-58:o5
85 54-60:b2c3o2
86 54-62:b4c3o2
87 54-64:b5c4o2
88 54-65:a2b5c3bo
89 54-67:a4b4c3bo2
90 54-68:a6b4c2bao
91 54-69:a8b4cbao
92 54-70:o3a7b4cbo
93 57-71:o3a4b5cbo
94 60-71:o3a3b3cbo
95 62-72:o2a3b3cbo
96 63-72:o2a2b3cbo
97 64-73:oa2b3cbao
98 64-73:oa2o2b2o3
99 65-66:o2 69-70:o2
"""
HOLLOW['reach_W'] = """
84 37-41:o5
85 35-41:o2dc2b2
86 33-41:o2dc3b3
87 31-41:o2dc4b4
88 30-41:odc4b4a2
89 28-41:o2dc4b4a3
90 27-41:odc4b4a5
91 26-41:odc4b4a6
92 25-41:odc3b4a5o3
93 24-38:odc3b4a3o3
94 24-35:odc3b3ao3
95 23-33:odc3b3ao2
96 23-32:odc2b3ao2
97 22-31:odc3b2a2o
98 22-31:o3c2o2a2o
99 25-26:o2 29-30:o2
"""
HOLLOW['ropetail'] = """
83 47-49:ofo
84..86 47-49:ogo
87 47-49:ofo
88..90 47-49:ogo
91 48-48:o
"""

# ------------------------------------------------------------------------------------------------ A CROW
# today's one crow (src/crows.js), at its own 24x20 cell, feet on row 17, facing right (the engine turns it round for the left,
# so its light sits along the top of the back and the wing, never on one end). A tapered body, a real head, a thick pale beak,
# one eye that catches the light; the folded wing is one plane with its top edge lit. Head turned, the same bird looks back over
# its shoulder. In flight one body and two wings: the near wing a broad blade with a lit leading edge and fingered tips, the
# far one a step darker; on the down beat the body rises two rows.
CROW_PAL = {'o': OUTLINE, 'a': '#1d1a26', 'b': '#323143', 'c': '#4d5069', 'd': '#7f8aaa', 'p': '#635e66', 'q': '#a19a9c', 'e': '#f4dc94'}
CROW = {}
CROW['body'] = """
8 7-19:od3c2b2ab3o
9 6-19:od3c4b2ab2o
10 5-19:oc4b5ab2ao
11 4-18:obc3b5ab2ao
12 3-17:ob6a3b2a2o
13 2-16:ob4a4oba3o
14 1-15:ob3a2o2a5o2
15 1-6:oba2o2 9-13:o5
16 2-4:o3 10-10:o 13-13:o
17 9-11:o3 13-15:o3
"""
CROW['head'] = """
1 14-17:o4
2 13-18:oc3bo
3 12-19:oc3b3o
4 12-21:oc2b2ebo3
5 11-23:ocb5aq3o2
6 10-21:oc2b5ap2o
7 8-20:o2c3b5ao2
"""
CROW['head_turned'] = """
1 13-16:o4
2 12-17:oc3bo
3 11-18:oc3b3o
4 9-18:o3ceb3ao
5 7-19:o2q3cb5ao
6 9-19:op2b6ao
7 8-19:o2c3b5ao
"""
CROW['fly_body'] = """
8 15-18:o4
9 5-21:o10c2b2o3
10 2-21:o3c5b5cbebq2o
11 0-22:o2b4c3b8a2q2po
12 0-21:ob4b9a5o3
13 0-18:ob3a12o3
14 0-15:oa2o3a8o2
15 1-2:o2 6-13:o8
"""
CROW['wing_up'] = """
0 4-6:o3
1 3-7:oacdo
2 2-8:oab2cdo
3 2-9:oab3cdo
4 1-10:oa2b4cdo
5 2-11:oa2b4cdo
6 3-12:oa2b4cdo
7 4-13:oa2b4cdo
8 5-14:oa2b4cdo
9 6-14:oa2b3c2d
10 7-14:oa2b3c2
"""
CROW['farwing_up'] = """
1 11-13:o3
2 10-14:oa3o
3 10-15:oa4o
4 11-15:oa3o
5 11-16:oa4o
6..7 12-16:oa3o
8 13-16:oa2o
"""
CROW['wing_level'] = """
11 8-14:ab3c2d
12 7-14:oab3c2d
13 6-14:oab4cdo
14 5-13:oab4cdo
15 3-12:o2ab4cdo
16 2-11:oaoab3cdo
17 2-10:oabob2cdo
18 3-9:obobcdo
19 4-4:o 6-8:o3
"""
CROW['farwing_level'] = """
3 6-8:o3
4 5-10:oa2bo2
5 5-12:oa4bo2
6 6-13:oa5bo
7 7-14:oa5bo
8 8-14:oa5o
"""
CROW['wing_down'] = """
11 8-14:ab3c2d
12 7-14:oab3c2d
13..14 7-14:oab3cdo
15..16 7-13:oab2cdo
17 8-13:oabcdo
18 8-12:oabco
19 9-11:o3
"""
CROW['farwing_down'] = """
13..15 13-17:oa3o
16 14-17:oa2o
17 14-16:oao
18 15-15:o
"""

# ------------------------------------------------------------------------------------------------ TUCK, Grandpa's dog
# new (STORY_V2 §6.2; the look follows the earlier proposal: a brown farm hound, a grey muzzle and brows, tan socks, a red
# collar). 48x40, feet on row 37. OLD is the grey, the heavy lids, the head carried low and the short stiff legs; a farm dog is
# the long drop ears and the plain collar with its brass tag. The growl is told by the outline: the head down in front of the
# shoulders, the ears flat back, the hackles up along his spine, the tail straight out, the forelegs braced; then the teeth.
TUCK_PAL = {'o': OUTLINE, 'B': '#4b2a22', 'C': '#78462d', 'D': '#a4683b', 'E': '#cb9454', 'G': '#8f8583', 'H': '#c6bcb1', 'I': '#f0e9dc',
            'R': '#7d2a2c', 'r': '#bb453b', 't': '#e6b84e', 'w': '#fffaf0', 'k': '#8a5524', 'y': '#f2b63c', 'm': '#561a24'}
TUCK = {}
TUCK['head_E'] = """
4 29-36:o8
5 27-38:o2E6D2o2
6 26-39:oE8D4o
7 25-40:oC2E7D5o
8 24-41:oC3oE5D3H3Do
9 23-42:oDC3BD8C3D2o
10 23-44:oD2C2BD8o3DH2o2
11 23-45:oD2C2BD8wkoHI3o2
12 23-46:oD2C2BD7CD2H2I3Go2
13 23-46:oDC3BD6C2H4I3o3
14 23-45:oDC3BD5C3H8o
15 23-45:oC4BD3C4o7G2o
16 24-44:oC3oC7H2G5o2
17 25-42:oC2oB6G7o
18 26-41:o3r7o6
"""
TUCK['body_E'] = """
16 12-24:o13
17 10-25:o2E10D4
18 9-28:oE12D7
19 8-36:oD2E10D8R7o
20 8-36:oD4E6D10t2C3H2o
21 8-36:oD9CD11t2CH3o
22 8-36:oD9C2D12H4o
23 8-36:oD8C3D12H4o
24 8-35:oD8C4D11H3o
25 8-35:oD7C6D8C2EH2o
26 8-34:oD6C11B3D5o
27 9-34:oD5Co11D6Co
"""
TUCK['hind_E'] = """
30 9-16:oD4C2o
31 8-15:oD4C2o
32 8-14:oD3C2o
33 8-13:oD3Co
34 9-14:oD3Co
35 9-15:oE3Do2
36 9-16:oE4D2o
37 10-15:o6
"""
TUCK['fore_E'] = """
30 27-34:oD4C2o
31 28-34:oD4Co
32..34 28-33:oD3Co
35 28-34:oE3Do2
36 28-35:oE4D2o
37 29-34:o6
"""
TUCK['far_E'] = """
28..33 16-20:oC2Bo 22-26:oC2Bo
34 16-21:oC2Bo2 22-27:oC2Bo2
35 16-22:oD3CBo 22-28:oD3CBo
36 17-21:o5 23-27:o5
"""
TUCK['tail_E'] = """
17 7-10:o4
18 6-10:oE2D2
19 5-9:oE2Do
20 4-8:oE2Do
21..22 3-7:oEDCo
23..24 2-6:oEDCo
25 2-5:oDCo
26 2-5:oEDo
27 3-4:o2
"""
TUCK['sit_E'] = """
17 19-24:o6
18 17-30:o2E6D6
19 16-32:oE7D8o
20 15-33:oE7D10o
21 14-33:oE7D5t2D2H2o
22 13-33:oE7D6t2H4o
23 12-33:oE7D9H4o
24 11-33:oE6D3CD7H4o
25 10-33:oE5D6CD6H4o
26 9-33:oE4D9CD7H2o
27 9-33:oE3D10C2D5E3o
28 8-33:oE2D12C2D8o
29 8-32:oED13C2BD6o
30 8-32:oD14C2BoD5o
31..32 8-32:oD14C2BoD4Co
33 8-32:oD13C3BoD4Co
34 8-32:oC2D10C4BoE4Co
35 9-34:oC3B3oE6D2oE6D2o
36 10-34:o7E6Do2E6D2o
37 17-23:o7 26-33:o8
"""
TUCK['sitfar_E'] = """
29..33 32-34:C2o
34 33-36:C2o2
35 33-37:C3Bo
36 33-37:o5
"""
TUCK['sittail_E'] = """
32 3-7:o5
33 2-8:oE3D2o
34 1-8:oE2D3Co
35 1-9:oE3D3Co
36 2-10:o9
"""
TUCK['growl_E'] = """
14 29-37:o9
15 27-39:o2E7D2o2
16 25-41:o2E9D4o2
17 22-42:o3C3E6D5H3o
18 21-43:oC6BE4D3o4HD2o
19 21-45:oBC5BD8y2oDH3o2
20 22-46:o2B4oD7C3H2GI2o3
21 24-46:o5D6C3H2GI3o3
22 28-45:oD5C3H5I3o
23 28-45:oC7ow2mw2mw2o
24 28-45:oC7om2wm3wmo
25 28-44:oC6BoH2G5o
26 28-43:oB7G7o
27 28-42:o15
"""
TUCK['hackles_E'] = """
14 14-15:o2 19-20:o2 23-24:o2
15 13-16:oCDo 18-21:oCDo 22-25:oCDo
16 13-26:oC2DoC2DoC2D2o
17 12-27:oC3D2C3D2C3Do
18 11-29:oD2C3D2C3D2C3D2o
"""
TUCK['growltail_E'] = """
13 1-3:o3
14 0-5:oE2Do2
15 0-7:oE3DCo2
16 1-9:o2E3DCo2
17 3-11:o2E3DCo2
18 5-12:o2E3D2o
19 7-11:o2D3
"""
TUCK['head_S'] = """
8 19-28:o10
9 16-31:o3E7D3o3
10 14-33:o2C2E9D3C2o2
11 13-34:oC4E8D4C4o
12 12-35:oDC3oE7D5oC3Bo
13 12-35:oDC3oDH3D4H3DoC3Bo
14 12-35:oDC3oDC3D4C3DoC3Bo
15 12-35:oDC3oDo3D4o3DoC3Bo
16 12-35:oDC3oDwkoH4okwDoC3Bo
17 12-35:oDC3oD2H2I4H2C2oC3Bo
18 12-35:oDC3oDH3o4H3CoC3Bo
19 12-35:oDC3oCH4o2H4CoC3Bo
20 13-34:oC3oCHo3G2o3HCoC2Bo
21 14-33:o5G10o5
22 18-29:or7R3o
"""
TUCK['body_S'] = """
22 15-32:oD16o
23 14-33:oE4D4t2D4C4o
24..25 14-33:oE3D3H6D3C3o
26 14-33:oE3D4H4D4C3o
27 14-33:oE3D4H3D4C4o
28 14-33:oE3D3CB4CD3C3o
29..33 14-33:oE3D2CoB4oD3C3o
34 14-33:oE5CoC4oE4D2o
35 13-34:oE6Do6E5D2o
36 13-21:oE2oE2oDo 26-34:oE2oD2oDo
37 14-20:o7 27-33:o7
"""
TUCK['sit_S'] = """
20 17-30:oD12o
21 16-31:oE4D2t2D4C2o
22 15-32:oE4D3t2D4C3o
23..24 15-32:oE3D2H6D3C2o
25 14-33:oE4D2H6D3C3o
26 12-35:o2ECE4D2H4D3C3BCo2
27 11-36:oE3CE4D3H2D4C3BC3o
28 10-37:oE4DCE3D2CB2CD3C2BC4Bo
29..31 10-37:oE4DCE3D2oB2oD3C2BC4Bo
32 10-37:oE3D2CE3D2oB2oD3C2BC4Bo
33 10-37:oD5CE3D2oB2oD3C2BC4Bo
34 10-37:oD5BE4CoB2oE4CBC4Bo
35 9-38:oE5o2E5o4E4Do2D5o
36 9-15:oE2oE2o 16-22:oE2oE2o 25-31:oE2oD2o 32-38:oD2oD2o
37 10-14:o5 17-21:o5 26-30:o5 33-37:o5
"""
TUCK['growl_S'] = """
13 19-28:o10
14 16-31:o3E7D3o3
15 14-33:o2C2E9D3C2o2
16 11-36:o4C2BE7D5BC2o4
17 10-37:oDC4BoDo2D6o2DoBC4Bo
18 10-37:oC4Bo2Dy2o2D2o2y2Do2BC4o
19 11-15:o5 17-30:oD4H4C4o 32-36:o5
20 17-30:oD3H6C3o
21 17-30:oD2H2o4H2C2o
22 17-30:oD2H3o2H3C2o
23 18-29:oCI3H2I3Co
24 18-29:oCw2mw2mw2Co
25 18-29:oCwm6wCo
26 19-28:oGw2m2w2Go
27 19-28:oG8o
28 20-27:o8
"""
TUCK['growlbody_S'] = """
8 23-24:o2
9 22-25:oCDo
10 19-20:o2 22-25:oCDo 27-28:o2
11 18-29:oCDoC2D2oCDo
12 17-30:oC2D2C2D2C2D2o
13 16-31:oC3D8C3o
14 15-32:oE3D10C3o
15..18 14-33:oE4D10C4o
19..28 14-33:oE3D11C4o
29 13-34:oE4D2CB8CD2C2o
30 13-34:oE3DCoB8oD3C2o
31 13-34:oE3DCo2B6o2D3C2o
32..33 12-18:oE3DCo 20-27:oB2o2B2o 29-35:oD3C2o
34 11-18:oE4DCo 20-27:oC2o2C2o 29-36:oE3D3o
35 11-18:oE5Do 20-27:o8 29-36:oE3D3o
36 11-18:oE2oE2Do 29-36:oE2oD3o
37 12-17:o6 30-35:o6
"""
TUCK['brace_E'] = """
30 27-35:oD5C2o
31 28-36:oD5C2o
32 29-36:oD4C2o
33 30-37:oD4C2o
34 31-38:oE3D2o2
35 32-39:oE4D2o
36 32-40:oE5D2o
37 33-39:o7
"""
TUCK['growlcollar_E'] = """
21 25-28:o4
22..26 25-27:Rr2
27 26-28:t2o
28 26-28:t2o
"""
