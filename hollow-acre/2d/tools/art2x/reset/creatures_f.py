"""creatures_f.py: the creatures at the reset's density (Sun Haven's own 1x, 1 art px = 1 game unit): THE HOLLOW, A CROW and
TUCK. Every pixel typed by hand; this file holds only the drawings and their colours (creatures.py composes and checks them).

How a part is typed: one line per row, "y L-R:runs", the row's columns L to R inclusive (the reader fails if the letters do not
fill them exactly), more segments on one row after a space. In runs a letter may carry a count (b4 = bbbb). "y1..y2" types the
same row for a straight stretch. Letters are colours in the creature's own palette; 'o' is the reset's one outline (#2e1a01).
Rows and columns are the frame's own (the Hollow: today's 96x176 cell, anchor 48,171; the crow: today's 24x20, feet 12,17;
Tuck: 48x40, feet 24,37).

THE HOLLOW is today's creature (spr/lpc/hollow.png and spr/lpc/obj/scarecrow.png), redrawn, not redesigned (the owner: "same
creature"; OWNER_QUEUE 37). Its features, read off today's frames at 8x and kept:
  1  the head a carved PUMPKIN, squat (39 px wide, 30 tall), lopsided, lobed and shrivelled: dents in its outline, pits in the
     rind; burnt orange falling to plum-brown on the right, with a short fat green stem;
  2  the face CARVED and lit from inside: two tall uneven triangles, inner corners low (a scowl), the right one higher and
     bigger, over one thin crooked grin, broken by its last teeth, rising to the right; amber at every rim; side on it runs round the cheek;
  3  the neck a bare wooden POLE, 21 px of it: far too long, the head carried on it like a head on a stake;
  4  a high torn collar with two raised points;
  5  a long ragged coat, near-black violet, narrow falling shoulders flaring to a hem in SHREDS (broad rags and
     single threads, no two the same length, the dark lining showing between them), a cool lavender edge only where the light strikes (its left edges), a dried seam down the front hardly redder than
     the cloth; three planes, and two or three folds pulled from the shoulders and up from the hem: no strip runs its height;
  6  sleeves too long, hanging clear of the body, ending in bare grey-bone CLAWS: jointed, crooked, two px thick at the
     knuckle and one at the point, at the hem;
  7  legs two THIN sticks, side on the one behind the other, on feet of two wooden slats;
  8  its size: 161 px, three and a half times the player;
  9  by day on its POST: a crossbar behind the shoulders, each sleeve held to it by two thin ties, the forearms hanging out and
     down with the claws splayed along their line, and the head LOLLED forward: the crown toward you, the stem in the middle of
     it, one eye left to see and the other going round the edge, no grin.
The candle is out by day (HOLLOW_DAY: the letters x y z become the dark of the hole and its cut wall). The coat, the pole and the
level head are the same drawings by day and by night; the bowed heads are the post's own.
Two poses are for the first evening: "house", the head turned over its shoulder and tipped up to the farmhouse (up and to the left
of the post), and "lane", the head up and tipped, facing whoever comes up the lane. The step has a coat of its own per facing; toward
you, one arm is up, the claw open out of its sleeve and closing, clear of the coat's outline.
"""
from core import mix, ramp, OUTLINE

T = lambda f, n, i: ramp(f, n)[i]

# ------------------------------------------------------------------------------------------------ THE HOLLOW
HOLLOW_PAL = {
    'o': OUTLINE,
    # the coat: near-black violet, three steps and the lavender edge (today's own hues and values, 450 colours down to four)
    'a': '#191420', 'b': '#2b2535', 'c': '#454054', 'd': '#8277b0',
    'r': '#2c0f20',                                      # the dried seam: near-black plum, barely redder than the coat
    # the rind: capped under the candle (LESSONS A0 r2b: the light source must be the brightest thing)
    'k': '#3f181d', 'l': '#642b22', 'm': '#894425', 'n': '#ab6635',
    # the candle: the cut's lit wall, the glow, the flame
    'x': '#dd6f1e', 'y': '#ffb83e', 'z': '#fff0b4',
    # wood: dark, mid, lit
    'u': T('wood', 'dark', 1), 'v': T('wood', 'dark', 3), 'w': '#93694a',
    # bone: shade, mid, lit
    's': '#5b5467', 't': '#8d868c', 'q': '#c0b7af',
    # rope: shade, lit
    'g': '#8a6a50', 'f': '#c9b089',
    # broken soil: shade, lit
    'h': '#3a2a2a', 'e': '#5d463a',
    # the stem
    'i': '#3c4a26', 'j': '#6e8238',
}
# the candle out: the flame and the glow are the hole's dark, the cut's wall is rind in shade
HOLLOW_DAY = dict(HOLLOW_PAL, z='#170c12', y='#170c12', x='#34151a')

# for the install: the candle's light on the light layer, per facing: x, y from the anchor, radius, colour, strength (the engine
# puts today's eye glow 9 px to the side and 146 px up, ten rows over the eyes; the face is 134-138 px up); the letters x y z are
# the pixels to draw on that layer at their own colour. HOLLOW_STOOP: how far the head moves on the step
HOLLOW_CANDLE = {'S': (0, -134, 26, (255, 128, 44), .85), 'E': (15, -138, 22, (255, 128, 44), .85), 'W': (-15, -138, 22, (255, 128, 44), .85)}
# HOLLOW_SPILL: a second, weaker pool of the same light on the collar and the top of the pole's shadow; HOLLOW_CLAW: the same light
# caught by the claw it holds out on the step toward you. HOLLOW_HEAT: metres from you, the strength of all of these, and what the
# face's own colours are multiplied by: a dull ember at its stand-off of 9 m, a fire at three. It burns hotter as it nears
HOLLOW_SPILL = {'S': (0, -106, 17, (255, 116, 40), .42), 'E': (2, -104, 13, (255, 116, 40), .38), 'W': (-2, -104, 13, (255, 116, 40), .38)}
HOLLOW_CLAW = (-27, -86, 26, (255, 116, 40), .55)
HOLLOW_HEAT = ((1.5, 1.3, (1, 1, 1)), (3, 1.12, (1, .96, .86)), (5.5, .72, (.9, .6, .34)), (9, .42, (.62, .32, .14)))
HOLLOW_STOOP = {'S': (-3, 9), 'N': (3, 8), 'E': (10, 6), 'W': (-10, 6)}

HOLLOW = {}

# the head, level: stand, step (tipped by creatures.TILT), and on the post turned to the house or the lane
HOLLOW['stem_S'] = """
12 46-49:o4
13 45-50:oj2i2o
14 44-50:oj3i2o
15 44-50:oj3i2o
16..17 43-49:oj3i2o
18 42-50:o2j3i2o2
19 41-49:oij3i2o2
20 42-48:oijoijo
"""
HOLLOW['stem_N'] = """
12 45-48:o4
13 44-49:oj2i2o
14..15 44-50:oj3i2o
16..17 45-51:oj3i2o
18 44-52:o2j3i2o2
19 45-53:oij3i2ko
20 46-52:oijoijo
"""
HOLLOW['head_S'] = """
16 52-59:o8
17 38-44:o7 49-60:o3m3l3ko2
18 35-61:o3n5m2lk8m3l3o2
19 34-62:o2n7m2l2k5m4l4ko2
20 33-62:o2n4k3n2m3l2k2m5l4k2o
21 32-62:on4kn3m2km6km4l3kl2ko
22 31-63:on4ln5mkm5lkm5l3kl2ko
23 31-64:on3ln5mkn2m5lkm4l4klk2o
24 30-64:on4ln4m2ln3m4lkm4l4klk2o
25 29-65:on4ln3m3ln4m4l2km3l5klk2o
26 28-65:on4ln3m4ln4m4l2km2l6k4o
27 28-65:on4ln2m2k2mln3m5l2km2l6k4o
28 27-65:omn3ln3m4lmn3m5lk2yl7k4o
29 27-65:omn3ln2m5lm9lk2zyl6k4o
30 27-65:omn3lm4kykm8l2k2z2yl6k4o
31 27-65:omn2mlm4kzykm7l2k2z3yl5k4o
32 27-65:om4lm3kz3ykm6lk2z4yl5k4o
33 27-65:om4lm3kz4ykm5lk2z5yl4k4o
34 27-65:om4lm2kz6ykm4lk2z6yl3k4o
35 27-64:om4lm2kz7ykm3lkz7yxl2k3o
36 28-63:om3lmxyz8ykm2lkz6yx2l2k2o
37 28-62:olm2lkx3y2z5ykm2lkz4y2xl3k2o
38 29-62:ol7kx3y2zyxklkyz2y2xl4k3o
39 30-61:ol10kx2yxklkxy2xl3k2lxyo
40 31-61:ol12kxk2l2kl5kyzxlo
41 32-60:olxl3k2l14ky2zxlo
42 33-60:olxk3yzyk3l6k2xkyxl3o
43 34-59:olxk3xyzyk3yz5ykl4o
44 35-58:olx3kx2kyz6y2xl3o2
45 36-56:ol2x4lx3y2x3l3ko
46 37-55:o19
"""
HOLLOW['head_E'] = """
15 47-62:o16
16 44-64:o3n5m3k2m3l3o2
17 42-65:o2n6m4km3kl5o2
18 41-66:on6lm4lkm4kl5ko
19 40-67:on5ln2m4lkm4lkl4k2o
20 39-68:on4k2n3m4lkm4lkl4k3o
21 38-69:on5ln4m3lkm5l2kl4k3o
22 38-70:on4ln4m4lkm5l2kl4k4o
23 37-71:on4ln4m5lkm5l2kl5k2xko
24 37-71:on4ln3m6lkm5l2kl5k2yxo
25 36-72:on4ln4m5lkm6l3kl4kzy2xo
26 36-73:on3mln3m6lkm6l3kl4kz2y2xo
27 35-73:omn3ln3m7lkm6l3kl4kz3yxo
28 35-73:omn3ln2m8lkm5kykl2kl3kyz2yxo
29 35-73:om2n2lm5km4lkm5kzykl2kl2kxy2x2o
30 36-73:om3lm4k2m4lkm5kz2yk2l4kx2k2o
31 37-72:om2lm4km5lkm5kz3ykl5k3o
32 37-72:om2lm10lkm4lkz4ykl4k3o
33 36-72:om3lm9l2km3l2kz5ykl3k3o
34 36-72:olm2lm8l3km3l2kz6ykl2k3o
35 37-71:olm2lm7l3km2l2kyz6yxk4o
36 37-70:olmlm5lxyk4ml3kx2y3zy2xk3o
37 38-70:ol3m4lky2zk2ml3kx6yxk4o
38 39-69:ol3m3l2kyz2ykl4k7l2k2o
39 40-69:ol8kxyzyk2l11k2o
40 41-68:ol8kxkyz2yk3l5kxyo
41 42-68:o2l7kxykxyz2yk2yz2yzxo
42 44-67:o2l7kx3y2xkyz3yxo
43 46-66:o2k2l6k2x3lx3ko
44 48-65:o18
"""
HOLLOW['head_W'] = """
15 33-48:o16
16 31-51:o2n5lm3k2m3l2o3
17 30-53:o2n5ln3km4l3kl2o2
18 29-54:on6ln3mkm4lkm2l3ko
19 28-55:on6ln4lkm5l2kml3ko
20 27-56:on7ln4lkn2m4l2k2l3ko
21 26-57:on7ln4m2lkn2m4l2kl4ko
22 25-57:on7mln4m2lkn3m3l3kl3ko
23 24-58:omxmn5mln3m3lkn3m5l2kl2k2o
24 24-58:oxykn5mln3m3lkn3m5l2kl2k2o
25 23-59:oxy2zkn3mln4m4lkn3m4l3kl2k2o
26 22-59:oxy2z2kn3mln3m5lkn3m4l3kl2k2o
27 22-60:oxyz3kn2m2ln3m5lkn3m5l3kl2k2o
28 22-60:oxyz2ykm3lm2kykm4lkn2m6l3kl2k2o
29 22-60:ox2y2xkm2lm2kyzkm4lkm8l3kl2k2o
30 22-59:omlx2km4lkyz2km4lkm6k2l3kl2ko
31 23-58:olm7kyz3km4lkm7l4kl2o
32 23-58:olm6kyz4km4lkm6l5kl2o
33 23-59:olm5kyz5km4lkm6l5kl2ko
34 23-59:olm4kyz6klm3lkm5l6k4o
35 24-58:om3kxyz6yklm2lkm4l6k4o
36 25-58:om2kxy2zy3x2kl4k4yxl5k4o
37 25-57:ol3kxyx6kl4k2zy2kl5k3o
38 26-56:ol4k7l4kyz2ykl6k2o
39 26-55:ol13k2yzyxkl6k2o
40 27-54:oyxkl5k3yz2ykxkl6k2o
41 27-53:oxzyz2yk2yz2yxkyxkl7o2
42 28-51:oxyz3ykxy2x3kl7o2
43 29-49:okx3lx3k2l6k2o2
44 30-47:o18
"""
HOLLOW['head_N'] = """
17 36-44:o9
18 35-46:o3n3m2l2o2 51-57:o7
19 34-60:o2n6m2lk8m2l3o3
20 33-61:o2n7mlk9lm3l2ko2
21 33-62:on6m3knm7lkm4l2k2o
22 33-63:on6m2kn3m2km4lkm3l2klko
23 32-64:on6m2kn4m2km5lkm3l2klko
24 31-63:on6m2ln5m2km5lkm3l2k2o
25 31-63:on6mln5m2km6l2km3l2ko
26 30-66:on6m2ln5m2km6l3km2l3ko3
27 30-67:on5k2ln5m3km6l3km2l3klk2o
28 30-67:on5m2ln4m4km6l3km2l3klk2o
29 30-68:omn4m2ln3m4km7l4kml4klk2o
30 30-68:om2n3mln3m5km7l4kml4klk2o
31 31-68:om5lm8km6l5kl5k4o
32 32-68:om4lm7lkm3k2ml5kl5k4o
33 32-68:om4lm7lkm6l5kl5k4o
34..35 31-68:om4l2m6l2km5l6kl4k5o
36 31-68:olm4l2m6lkm5l5kl5k5o
37 32-67:olm4lm5l2km5l5kl4k5o
38 33-67:olm3lm5l2km4l6kl4k5o
39 33-66:ol2m2l2m4l3km3l5kl5k4o
40 34-65:ol4km3l4kl8kl4k4o
41 34-64:ol4kl7kl7kl4k4o
42 35-63:ol3k2l6kl7kl3k4o
43 35-62:okl3kl6kl6k2l2k4o
44 36-61:ok2l2kl5kl5k8o
45 37-60:ok4l4k2l4k7o2
46 38-59:o2k4l2k2l2k7o3
47 40-57:o3k12o3
48 43-54:o12
"""
HOLLOW['headtilt_S'] = """
20 34-34:o
39 61-61:o
43 58-58:o
"""
HOLLOW['headtilt_N'] = """
20 37-37:o
39 66-66:o
43 61-61:o
"""

# the head on the post, lolled forward: crown to us, one eye left to see
HOLLOW['head_S_bow'] = """
22 40-50:o11
23 38-52:o2n8ln2o2
24 37-58:olmn7mln2m2o6
25 33-59:o5lmn7mln3m4l2o2
26 32-59:omn4mlmn6mln3m4l2ko
27 31-60:omn5m2lmn5mln2m5l3ko
28 31-60:omn6mlmn4m2lnm6l3ko
29 31-60:omn6m2lmn2m2lm7l2k2lo
30 30-61:olmn5m3lk7m4k3m2l2ko
31 29-61:ol4m7lk7lk3m5l2ko
32 29-62:omn3l5m2lk8lm6l3k2o
33 29-63:omn6l5k7lm8l3k2o
34 29-64:omn8m3lk5lk2m8l3k2o
35 28-65:omn9m3lm2lm3lk3m6l3k3o
36 28-65:omn8m2lm4lm7k3m4l2k3o
37 27-65:omn8m2ln2m3lm8k4l3k4o
38 27-64:omn6m3lmn2m3lm10k4l2k2o
39 26-64:om2zxn4m3lmn2m3lm11k4lk2o
40 26-63:olz2xn4m2lm2n2m3lm10l2k5o
41 26-63:olz3xn3m2lm2n2m3lm9l3k5o
42 26-62:olz3xn2m2lm3n2m3lm8l3k5o
43 27-62:oz4xm3lm8lm7l4k5o
44 28-61:oz3xm2lm6xzmlm7l4k4o
45 29-61:o2xl3m6xz2mlm6l4k5o
46 31-60:ol2m6xz3mlm6l4k4o
47 31-60:om7xz4mlm5l4k5o
48 32-60:om5xz5l2m5l4k5o
49 32-59:om4xz6l2m4l4k5o
50 33-59:ol3xz6l2m3l4k6o
51 33-58:ol4x3z3l8k6o
52 34-57:o2l10k9o3
53 36-54:o6k7o6
54 41-49:o9
"""
HOLLOW['stem_bow'] = """
28 43-46:o4
29 42-47:oj3io
30 41-47:oj4io
31 41-47:oj3i2o
32 41-47:oj2i3o
33 42-46:oi3o
34 43-45:o3
"""
HOLLOW['head_E_bow'] = """
18 54-64:o11
19 50-67:o4n8m2o4
20 47-69:o3n7m5l3m3o2
21 45-70:o2n6m4l5n3m3lo2
22 43-71:o2n6m3l3n5m5l3o2
23 42-72:on6m2l3n6m4l2m3lk2o
24 41-73:on6m2l2n7m3l2m5l3ko
25 40-73:omn5m2l2n7m3l2m6l3ko
26 39-74:omn5m2l2n7m3l2m6l4k2o
27 39-73:omn5ml2n7m3l2m7l4ko
28 38-73:omn5m2ln7m3l2m7l5ko
29 38-74:omn5ml2n6m4lm8l5k2o
30 37-75:om2n4ml2n7m3l2m7l6k3o
31 37-75:om2n4mln7m4lm8l6k3o
32 37-75:om2n3m2ln6m5lm7l7k3o
33 38-75:om2n2ml2n6m4lm7l8k3o
34 39-74:om3l2n6m5lm7l8k2o
35 39-74:om3ln6m6lm7l8k2o
36 38-74:olm3ln5m6l2m7l2zxl4k2o
37 38-74:olm3ln4m7lm7l2z2xl3k3o
38 38-73:olm3ln3m8lm6l2z4xl2k2o
39 39-73:olm2lm11lm4l2z6xlkz2o
40 39-73:olm2lm11lm2l2z7xl2z3o
41 40-72:olml2m10l2z10xlz3o
42 40-72:olml2m10lkz9xl2xz2o
43 41-71:ol3m9l2kz8xl3x2o
44 42-70:ol3m8l2kz6xl4k2o
45 42-70:ol3m7l3k2z4xl5k2o
46 43-69:ol4m4l5k2z2xl5k2o
47 44-68:ol5xz3l4x2l5k3o
48 45-67:ok3xz6lz4xk5o
49 46-66:o2k2z10xk3o3
50 48-64:o3x8k2o4
51 50-61:o12
"""
HOLLOW['stem_E_bow'] = """
16 72-75:o4
17 71-76:oj3io
18 70-76:oj3i2o
19 69-75:oj3i2o
20 68-74:oj2i3o
21 67-73:oj2i2o2
22 67-71:o2i2o
23 68-70:o3
"""
HOLLOW['head_W_bow'] = """
18 31-41:o11
19 28-45:o4m2n8o4
20 26-48:o2n3l2n8m5o3
21 25-50:o2n3l2n6l4m7o2
22 24-52:o2l2n5l2n5l2m6l3o2
23 23-53:omln6l2n6ml2m6l4o
24 22-54:om2ln5l2n7m2l2m6l4o
25 22-55:om3ln5l2n7m2l2m6l4o
26 21-56:om4ln6l2n6m3l2m5l5o
27 21-55:om4l2n6l2n6m3l2m5l3o
28 20-56:om5l2n6l2n6m4lm5l3ko
29 20-57:om6ln7l2n5m4l2m4l4ko
30 20-58:om6ln7l2n5m5lm4l4k2o
31 21-58:om5l2n6mln5m5lm4l4k2o
32 22-58:om5ln5m2l2n3m6lm3l5k2o
33 22-58:om5ln4m4ln2m7l2m2l5k2o
34..35 21-58:olm6lm8lm8l2m2l4k3o
36 21-57:olm5xzlm7lm7l3ml4k3o
37 21-57:olm5xz2lm6lm7l3ml4k3o
38 22-57:olm3xz4lm6lm6l3ml4k3o
39 22-56:oz2klxz6lm4lm6l7k3o
40 22-56:oz3l2xz7lm2l2m5l7k3o
41 23-55:oz3lxz10l2m4l7k3o
42 23-55:oz2xl2xz9klm4l7k3o
43 24-54:ox2l3xz8kl2m3l6k3o
44 25-53:ol6xz6kl10k3o
45 25-53:ol7xz4k2l9k4o
46 26-52:ol7xz2k2l9k4o
47 27-51:ol8x2l4z3xk5o
48 28-50:ok5xz4lz6xk3o
49 29-49:o3k3xz10k2o2
50 31-47:o4k2x8o3
51 34-45:o12
"""
HOLLOW['stem_W_bow'] = """
16 20-23:o4
17 19-24:oj3io
18 19-25:oj3i2o
19 20-26:oj3i2o
20 21-27:oj2i3o
21 22-28:o2j2i2o
22 24-28:oi2o2
23 25-27:o3
"""

# the head turned to the house: round over its shoulder and tipped up, the crown rolled away; only the edge of the face left
HOLLOW['head_house'] = """
15 38-51:o14
16 35-54:o3n7m4l2ko3
17 33-57:o2n10m5l3k2o3
18 32-59:on9ln3m3lkm3l3ko2
19 31-61:omxn7ln4m2lkm5kl4o2
20 30-62:omzxn6ln5mlkm5lkl4k2o
21 29-63:omxz2xn4ln5mlkm5lkm2l3klko
22 29-64:oxz3xn3ln5m2km6km3l3kl2ko
23 28-65:omxz3xn2ln5m2km7km3l3kl2k2o
24 28-66:omz5xnln4m3km6lkm2l4kl2k3o
25 27-67:omxz5xnln4m3km7km3l4kl2k3o
26 27-68:omx5m3ln3m4km7km2l5kl2k4o
27 27-68:om9ln2m5km6lkml6kl2k4o
28 27-68:om8lm7km6lkml6kl2k5o
29 27-68:olm7lm7km6lkl7klk6o
30 28-68:ol2m5lm7km5l2kl7klk6o
31 28-68:olk2l5m6lkm5l2kl6klk7o
32 28-68:oz2xz2xkl2m5lkm4l3kl6k9o
33 29-68:ozxlxz2xklm3l2km4l3kl6k9o
34 30-68:olx2z3xkl2ml2km3l4kl6k9o
35 31-68:ol3x2zxkl4kl7kl5k10o
36 32-67:ol11kl7kl5k9o
37 33-67:okl10kl6kl4k10o
38 34-67:o2l9kl6kl4k10o
39 36-66:ok2l7kl5kl3k10o
40 37-65:ok3l5kl5kl2k10o
41 38-64:o2k3l3k2l4k12o
42 40-63:o2k6l3k12o
43 42-62:o2k16o3
44 44-59:o16
"""
HOLLOW['stem_house'] = """
10 60-63:o4
11 58-63:o2j2io
12 57-63:oj3i2o
13 55-62:o2j3i2o
14 54-61:oj4i2o
15 53-60:oj4i2o
16 52-60:oj4i2o2
17 51-59:o2j3i3o
18 50-56:oijoijo
"""

# the pole it is carried on; the collar's far side behind it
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
HOLLOW['collar_back'] = """
66 43-52:o10
67..70 43-52:a10
"""

# the coat
HOLLOW['coat_S'] = """
64 42-42:o 53-53:o
65 41-43:odo 52-54:oco
66..67 41-44:odco 51-54:obao
68 41-45:odcbo 50-54:ob2ao
69 40-46:odc2bao 49-55:ob3a2o
70 40-55:odc3b2o2b3a3o
71..73 40-55:odc5r2b4a2o
74..76 39-56:odcbc4r2b5abo
77..79 39-56:od2b2c3r2b4a2bo
80..82 38-57:od2cb2c3r2b4a2b2o
83..84 38-57:odc3b2c3r2b3a2b2o
85..87 37-58:odc4b3c2r2b3a2b2ao
88..89 36-59:odc5b3c2r2b2a3b3ao
90..91 36-59:odc6b3cr2b2a3b3ao
92..93 35-60:odc7babcr2b2a3b3a2o
94..96 35-60:odc7babcr2ba4b3a2o
97..99 34-61:od2c8babr2ba4b4a2o
100..102 34-61:odc9babr2a5b4a2o
103..104 33-62:od2c3bc6b2r2a5b4a3o
105..107 33-62:odc4bc6b2r2a5b4a3o
108..110 32-63:od2c3b2c6b2r2a5b5a3o
111..113 31-64:od2c4b3c5b2r2a6b5a3o
114..116 31-64:odc4b4c4b3r3a5b5a3o
117..119 30-65:od2c3b2ab2c3b3r3a6b3ab2a3o
120..122 29-66:od2c3b2a2b2c3b3r3a6b3a2b2a3o
123..125 28-67:od2c2b3a3b2c3b3r4a5b3a3b2a3o
126..127 27-68:od2c2b3a4b3c2b3r4a5b3a4b2a3o
128..129 27-68:od2cb3a5b3c2b3r4a5b3a4b2a3o
130 27-68:od2cb3ob6o2b4r4a7o2ba7o
131..132 27-68:od2cb3ob5oa2ob3r4a6oa2oba6o
133..134 28-68:odcb2ob5oa3odb2r3bo2ba2oa3ob2a5o
135 28-68:odb3ob5oa3odb2r3bo2ba2oa3odba5o
136 28-32:odb2o 33-50:ob5o5db2r2bo 52-68:oba2o5dba5o
137..138 29-31:obo 33-38:ob4o 43-49:odbor2o 52-56:oba2o 60-68:odba5o
139 30-30:o 33-37:ob3o 43-48:odboro 52-55:obao 60-68:odba5o
140 33-37:ob3o 43-47:odbo2 52-55:obao 60-68:ob2a5o
141 33-37:ob3o 43-45:obo 52-55:obao 61-68:ob2a4o
142 33-36:ob2o 43-45:obo 52-55:obao 61-67:oboa3o
143 33-36:ob2o 44-44:o 52-54:oao 62-67:o2a3o
144 33-36:ob2o 53-53:o 63-67:oa3o
145 33-35:obo 63-66:oa2o
146 34-34:o 63-66:oa2o
147 64-66:oao
148 65-65:o
"""
HOLLOW['coat_N'] = """
64 42-42:o 53-53:o
65 41-43:odo 52-54:oco
66..67 41-44:odco 51-54:obao
68 41-45:odcbo 50-54:ob2ao
69 40-55:odc3bo4b3a2o
70 40-55:odc4b6a3o
71..73 40-55:odc5b5a3o
74..76 39-56:odc2bc3b5a4o
77..79 39-56:od2cb2c2b5a4o
80..83 38-57:odc3b2c3b5a4o
84..87 37-58:odc4b2c3b6a4o
88..91 36-59:odc5b2c3b5a6o
92..94 35-60:od2c5b2c2b6a7o
95..96 35-60:od2c5b2cb7a7o
97..99 34-61:od2c6b10a8o
100..102 34-61:od2c2bc4b9a8o
103..104 33-62:od2c2bc4b10a9o
105..107 33-62:odc3b2c3b10a4b2a3o
108..110 32-63:od2c2b2c3b11a4b3a3o
111..113 31-64:od2c2b3c2b12a5b3a3o
114..116 31-64:odc2b3c2b13a5b3a3o
117..119 30-65:od2cb3cb9a2b5a5b2a4o
120..122 29-66:od2cb13a3b5a12o
123..125 28-67:od2c2b12a4b5a13o
126..127 27-68:od2c2b12a5b5a14o
128..129 27-68:od2cb13a5b5a14o
130 27-68:od2cb4o3b6a5b3o4da11o
131..132 27-68:od2cb3oa3ob5a2odab2oa4oba3oda5o
133..135 28-68:odcb2oa4ob5ao2daboa5oda2o2da5o
136 28-45:odcb2o6b5ao 46-60:odao8ba2o 61-68:oda5o
137..138 28-32:odcbo 38-45:ob5ao 46-49:odao 56-60:oba2o 61-68:oda5o
139 29-31:oco 38-45:ob3obao 47-48:o2 56-59:obao 61-68:oda5o
140 29-31:oco 38-45:ob3obao 56-59:obao 61-68:oba5o
141 30-30:o 38-45:ob3o2ao 56-59:obao 61-68:oba2oa2o
142 38-42:ob3o 44-44:o 56-59:obao 62-68:oao2a2o
143 38-41:ob2o 56-59:obao 63-63:o 65-68:oa2o
144..145 38-41:ob2o 56-58:obo 65-67:oao
146 39-40:o2 56-58:obo 65-67:oao
147 57-57:o 66-66:o
"""
HOLLOW['coat_E'] = """
64 54-54:o
65 53-55:oco
66 46-47:o2 53-55:oco
67 45-48:odco 52-55:ocbo
68 45-49:odc2o 52-55:ocbo
69 45-55:odc3o3cbo
70 45-55:odc4bcbao
71..73 44-55:odc4b2a3o
74..77 44-56:odc4b2a4o
78..80 43-56:odc5b2a4o
81..84 42-57:od2c5b2a5o
85..88 41-57:odc6b3a5o
89..91 40-57:od2c6b3a5o
92..94 39-58:od2c6b4a6o
95..97 39-58:odc4b7a6o
98..100 38-58:od2c4b7a6o
101..103 37-59:od2c4b8a7o
104..106 37-59:od2c3b9a7o
107..109 36-60:od2c2bcb3ab5a8o
110..112 35-60:od2c2bcb3a2b5a4b2a2o
113..116 35-60:od2c2b5a2b5a4b2a2o
117..119 34-61:od2cb7a2b5a4b2a3o
120..122 33-61:od2cb6a3b5a5b2a3o
123..125 32-61:od2cb6a3b5a3b2a6o
126..128 32-62:od2cb5a4b5a4b2a6o
129 31-62:od2cb5a4b5a4b3a6o
130 31-62:od2cb3o3b8a6o3a4o
131..132 31-62:od2cb2oa3ob7a5oa3oa3o
133..134 31-62:od2b2oa4ob6oa4oa4oda2o
135 32-62:odb2oa4ob6oa4oa4oda2o
136 32-62:odb2o6b6oa4o6da2o
137..138 32-35:odbo 41-52:ob5o2a3o 58-62:oda2o
139 32-35:odbo 41-47:ob3obo 49-51:oao 58-62:oda2o
140 32-35:odbo 41-47:ob2o2bo 50-50:o 58-61:odao
141 32-35:odbo 41-44:ob2o 46-46:o 58-61:odao
142 32-34:odo 41-44:ob2o 58-61:odao
143 33-33:o 41-44:ob2o 58-61:odao
144 41-43:obo 58-60:obo
145 41-43:obo 59-59:o
146..149 41-43:obo
150 42-42:o
"""
HOLLOW['coat_W'] = """
64 41-41:o
65 40-42:odo
66 40-42:odo 48-49:o2
67 40-43:odco 47-50:obao
68 40-43:odco 46-50:ob2ao
69 40-50:odc2o3b2ao
70 40-50:odc4b2a2o
71..73 40-51:odc4b3a2o
74..77 39-51:odc4b3a3o
78..80 39-52:odc2bc2b3a3o
81..84 38-53:odc2b2c2b3a4o
85..88 38-54:odc3b2cb3a5o
89..91 38-55:odc4b2cb3a5o
92..94 37-56:od2c4b6a6o
95..97 37-56:odc5b7a5o
98..100 37-57:odc5b7a6o
101..103 36-58:od2c5b8a6o
104..106 36-58:odc5b9a6o
107..109 35-59:od2c2bc2b10a6o
110..112 35-60:od2c2b2cb10a3b2a2o
113..116 35-60:odc2b2cb4a2b5a3b3ao
117..119 34-61:od2cb7a3b5a4b3ao
120..122 34-62:odc2b6a4b5a5b3ao
123..125 34-63:odcb7a4b5a5b3a2o
126..128 33-63:od2cb6a5b4a11o
129 33-64:od2cb5a5b4a13o
130 33-64:od2cbo3b10a4o3da5o
131..132 33-64:od2coa3ob9a3oa3oda4o
133..135 33-64:od2oa4ob3ob5a2oa4oda4o
136 33-64:od2o6b3ob5a2o6da4o
137..138 33-36:odco 41-52:ob2ob5ao2 58-64:oda4o
139 33-36:odco 42-43:o2 46-52:ob4ao 58-64:odaoa2o
140 33-35:odo 47-52:ob3ao 59-64:o3a2o
141 33-35:odo 47-52:ob3ao 61-64:oa2o
142..143 33-35:odo 48-52:ob2ao 62-64:oao
144 33-35:odo 49-52:obao 63-63:o
145 34-34:o 49-52:obao
146..149 50-52:oao
150 51-51:o
"""

# the arms and the bare claws, standing
HOLLOW['arm_L'] = """
74 38-41:o4
75 36-41:o2dc2a
76 35-41:od2c2ba
77 34-41:od2c2b2a
78..79 34-41:odc3b2a
80 33-41:od2c2b3a
81..82 33-40:odc3b2a
83..84 32-40:odc3b3a
85 31-39:od2c2b3a
86..87 31-39:odc3b3a
88 30-38:od2c2b3a
89..90 30-38:odc2b3a2
91 29-37:od2c2b2a2
92 28-36:od2c2b2a2
93..94 28-35:odc2b2ao
95 27-34:od2c2bao
96..97 26-33:odc2b2ao
98 25-33:od2c2b2ao
99..100 24-32:od2c2b2ao
101..102 23-32:od2c2b3ao
103 23-32:oa2c3b2ao
104 23-31:odca2b2ao
105 23-30:odc2abao
106..109 23-29:odc2bao
110..115 22-28:odc2bao
116..120 22-27:odcbao
121..122 21-27:od2cbao
123..124 20-27:od2c2bao
125 20-28:od2c2b2ao
126 19-28:odcoc2obao
127 20-21:o2 23-24:o2 26-27:o2
"""
HOLLOW['arm_R'] = """
74 54-57:o4
75 54-59:adb2o2
76 54-60:adcb2ao
77..79 54-61:adc2b2ao
80 54-62:adc2b2a2o
81..82 55-62:adc2b2ao
83..84 55-63:adc2b2a2o
85..87 56-64:adc2b2a2o
88..90 57-65:adc2b2a2o
91 58-66:adc2b2a2o
92..93 59-67:adc2b2a2o
94 60-67:adc2b2ao
95 61-68:odc2b2ao
96..97 62-69:odc2b2ao
98..99 63-70:odc2b2ao
100 64-71:odc2b2ao
101..102 65-72:odc2b2ao
103..104 65-73:odc2b2a2o
105..107 65-74:odc2b3a2o
108 65-74:obcb2a4o
109 66-74:ocb3a3o
110..113 67-74:ocb2a3o
114..122 68-74:ocb2a2o
123..124 68-75:ocb3a2o
125..126 68-76:oc2b3a2o
127 68-77:ocbob2oa2o
128 69-70:o2 72-73:o2 75-76:o2
"""
HOLLOW['hand_L'] = """
125 21-26:otqtso
126 20-26:oq2t2so
127 19-27:oqtqt2s2o
128 18-28:oqtqt2qts2o
129 17-30:oqt2qtqtqtsto2
130 16-31:oqtoqtoqtoqsotso
131 15-31:oqtoqto2qtoqsotso
132 14-31:oqto2qto2qto2qsoto
133 13-16:oqso 18-31:oqto2qto2qsoto
134 13-15:oto 18-20:oqo 22-24:oqo 27-31:oqoto
135 13-15:oto 17-19:oto 22-24:oto 27-31:otoso
136 13-15:oso 17-19:oto 22-24:oto 27-30:otoo
137 13-15:oso 17-19:oso 22-24:oto 26-28:oto
138 14-14:o 17-19:oso 22-24:oso 26-28:oso
139 18-18:o 22-24:oso 27-27:o
140 23-23:o
"""
HOLLOW['hand_R'] = """
125 69-74:otqtso
126 69-75:oqt2s2o
127 68-76:oqtqt2s2o
128 67-77:otqtqt2qtso
129 66-78:otsqtqtqt2s2o
130 64-79:oqtoqtoqtoqtoqso
131 64-80:oqsoqtoqto2qtoqso
132 64-81:otoqso2qto2qto2qso
133 64-77:otoqso2qto2qto 79-82:oqso
134 64-68:otoqo 70-72:oqo 75-77:oqo 80-82:oto
135 64-68:osoto 70-72:oto 76-78:oto 80-82:oto
136 65-68:o2to 70-72:oto 76-78:oto 80-82:oso
137 67-72:oto2to 76-78:oso 80-82:oso
138 67-72:oso2so 76-78:oso 81-81:o
139 68-68:o 70-72:oso 77-77:o
140 71-71:o
"""
HOLLOW['arm_E'] = """
73 48-52:ad2ca
74 47-52:adc2ba
75..88 47-53:adc2b2a
89..98 47-54:adc2b2ao
99..106 46-53:adc2b2ao
107..118 46-52:adc2bao
119..126 46-53:adc2b2ao
127..128 46-55:odcb5ao
129 46-55:ocbob3obo
130 47-48:o2 50-52:o3 54-54:o
"""
HOLLOW['arm_W'] = """
73 43-47:ad2ca
74 42-47:adc2ba
75..88 42-48:adc2b2a
89..98 41-48:adc2b2ao
99..106 42-49:adc2b2ao
107..118 43-49:adc2bao
119..126 42-49:adc2b2ao
127..128 40-49:odcb5ao
129 40-49:obob3obao
130 41-41:o 43-45:o3 47-48:o2
"""
HOLLOW['hand_E'] = """
128 48-53:oqt2so
129 47-53:oqtqtso
130 47-54:oqtqt2so
131 46-54:oqtqtqtso
132 45-55:oqtoqotsoto
133 45-55:oto2to2toto
134 45-54:oqtoqto2to
135..136 46-54:oto2to2to
137 46-54:oso2to2so
138 47-47:o 49-51:oso 53-53:o
139 50-50:o
"""
HOLLOW['hand_W'] = """
128 42-47:oqt2so
129 42-48:oqtqtso
130 41-48:oqtqt2so
131 41-49:oqtqtqtso
132 40-50:otoqtototso
133 40-50:ototo2to2to
134 41-50:oto2qtotso
135..136 41-49:oto2to2to
137 41-49:oso2to2so
138 42-42:o 44-46:oso 48-48:o
139 45-45:o
"""

# two thin sticks
HOLLOW['leg_L'] = """
132..147 41-44:owvo
148 40-44:ow2vo
149 40-44:ov2uo
150..166 40-43:owvo
167 40-44:owv2o
168 39-44:o2wvuo
169 39-44:ow2vuo
170 39-44:ov3uo
171 39-44:ovu3o
172 40-43:o4
"""
HOLLOW['leg_R'] = """
132..153 51-54:owvo
154 51-55:owv2o
155 51-55:ov2uo
156..167 52-55:owvo
168 52-56:owv2o
169 52-57:ow2vuo
170 52-57:ov3uo
171 52-57:ov2u2o
172 53-56:o4
"""
HOLLOW['leg_E'] = """
134..149 46-49:owvo
150 46-50:owv2o
151 46-50:ov2uo
152..164 47-50:owvo
165 46-50:ow2vo
166 45-53:ow2v2o4
167 45-53:ow2v2u3o
168 45-53:owv2u4o
169 45-56:owv2uo7
170 45-57:ow2v2w5v2o
171 45-57:ov5u2v3uo
172 46-56:o11
"""
HOLLOW['leg_W'] = """
134..149 46-49:owvo
150 45-49:ow2vo
151 45-49:ov2uo
152..164 45-48:owvo
165 45-49:owv2o
166 42-50:o4w2v2o
167 42-50:ou3w2v2o
168 42-50:ou4wv2o
169 39-50:o7wv2uo
170 38-50:ow6v4uo
171 38-50:ow2v4u2v2uo
172 39-49:o11
"""

# the post: the bar, the upright set in the ground, the sleeves over it, the claws along the forearm's own line
HOLLOW['bar'] = """
75 7-88:o82
76 6-89:owuw79uo
77 6-89:owuv40w12v27uo
78 6-89:ovuv18u9v34u11v7uo
79 6-89:ouvu79uo
80 7-88:o82
"""
HOLLOW['upright'] = """
132..146 44-51:ov2u4o
147..150 44-51:owv3u2o
151 44-51:owvwvu2o
152 44-51:ow2uvu2o
153 44-51:owvuvu2o
154..169 44-51:owv3u2o
"""
HOLLOW['mound'] = """
168 39-41:o3 52-54:o3
169 37-43:o2e2o3 51-55:oeh2o
170 35-57:o2e2h2oe2o2he2oeh2o5
171 34-57:oe2h3oe2h3oe2h2oh2eh2o
172 34-57:oh2oh4oeh4oh3oh4o
173 35-56:o22
"""
HOLLOW['postleg_L'] = """
132..146 41-44:owvo
147 40-44:ow2vo
148..157 40-43:owvo
158 39-43:o2wvo
159 39-43:owv2o
160 39-43:ov2uo
161 40-42:o3
"""
HOLLOW['postleg_R'] = """
132..150 51-54:owvo
151 51-55:owv2o
152..161 52-55:owvo
162 52-56:owv2o
163 52-56:ov2uo
164 53-55:o3
"""
HOLLOW['sleeve_L'] = """
74 34-40:o7
75 28-40:o6d3c4
76 24-40:o4d6c7
77 22-40:o2d4c9b4
78 20-40:o2d3c8b8
79 19-40:od2c7b6a6
80 18-40:od2c6b7a7
81 17-40:od2c5b6a10
82 16-40:od2c5b5a7o5
83 15-36:od2c4b5a6o4
84 14-33:od2c4b4a4o5
85 13-29:od2c3b4a4o3
86 13-27:odc4b4a3o2
87 12-26:od2c3b4a3o2
88 11-25:od2c3b3a4o2
89 10-24:odc3b4a4o2
90 9-22:odc3b4a4o
91 8-21:od2c3b4a3o
92 7-20:od2c2b4a4o
93 6-19:od2cob3oa4o
94 7-9:o3 11-13:o3 15-18:oa2o
95 16-17:o2
"""
HOLLOW['sleeve_R'] = """
74 55-61:o7
75 55-67:c4d3o6
76 55-71:c7d6o4
77 55-73:b4c9d4o2
78 55-75:b8c8d3o2
79 55-76:a6b6c8bo
80 55-77:a7b7c7bo
81 55-78:a10b5c6b2o
82 55-79:o5a7b4c6b2o
83 59-80:o4a6b4c5b2o
84 62-81:o5a4b4c4b2o
85 66-82:o3a4b3c4b2o
86 68-82:o2a3b4c3b2o
87 69-83:o2a3b3c4b2o
88 70-84:o2a3b3c3b3o
89 71-85:o2a3b3c3b3o
90 73-86:oa3b3c3b3o
91 74-87:oa3b3c3b3o
92 75-88:oa3b3c3b3o
93 76-89:oa4ob3ocb2o
94 77-80:oa2o 82-84:o3 86-88:o3
95 78-79:o2
"""
HOLLOW['posthand_L'] = """
92 7-14:o2qtqtso
93 4-14:o3q2tqt2so
94 2-14:o2q2t2q2t2s2o
95 1-14:oq2toqt2qt2s2o
96 0-15:oqto2qtoqtqts3o
97 0-16:oto2qt2oqtoqtosto
98 0-17:osoqto2qto2qto2sto
99 1-8:oqto2qto 10-13:oqto 15-17:oso
100 1-3:oto 5-8:oqto 10-13:oqto 16-16:o
101 1-3:oso 5-7:oto 10-13:oqto
102 2-2:o 5-7:oto 10-12:oto
103 5-7:oso 10-12:oto
104 6-6:o 10-12:oto
105 10-12:oso
106 11-11:o
"""
HOLLOW['posthand_R'] = """
92 81-88:oq2t2s2o
93 81-91:oq2tqt2so3
94 81-93:oq2t2q2t2s2o2
95 81-94:oq2t2qt2soqt2o
96 80-95:oq2tqtqtoqto2qto
97 79-95:oqtoqtoqtoqt2o2to
98 78-95:oqto2qto2qto2qtoso
99 78-80:oso 82-85:oqto 87-94:oqto2qto
100 79-79:o 82-85:oqto 87-90:oqto 92-94:oto
101 82-85:oqto 88-90:oto 92-94:oso
102 83-85:oto 88-90:oto 93-93:o
103 83-85:oto 88-90:oso
104 83-85:oto 89-89:o
105 83-85:oso
106 84-84:o
"""
HOLLOW['ropes_S'] = """
73 25-26:o2 69-70:o2
74 15-16:o2 24-27:of2o 68-71:of2o 79-80:o2
75..77 14-17:ofgo 24-27:ofgo 68-71:ofgo 78-81:ofgo
78 14-17:ofgo 24-27:og2o 68-71:ofgo 78-81:ofgo
79..80 14-17:ofgo 24-27:ofgo 68-71:ofgo 78-81:ofgo
81 14-17:og2o 24-27:ofgo 68-71:ofgo 78-81:og2o
82 14-17:o4 24-27:ofgo 68-71:og2o 78-81:o4
83 24-27:of2o 69-70:o2
84 24-26:ogo
85 25-25:o
"""
HOLLOW['backpost'] = """
62 46-49:o4
63..72 45-50:owv2uo
73 44-51:o8
74 43-52:of2go2f2go
75 43-52:ogf2gf2g2o
76 43-52:o2gf3g2o2
77 43-52:o2gf2g2o3
78 43-52:ogf3gfg2o
79 43-52:of2g3f2go
80 43-52:og2o3g3o
81 43-52:o10
82..88 45-50:owv2uo
89 45-50:ovuvuo
90 45-50:owvuvo
91..102 45-50:owv2uo
103 45-50:ov2u2o
104 46-49:ov2o
105 47-48:o2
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
HOLLOW['postarm_E'] = """
72 47-52:o6
73 45-54:o2d4c2o2
74 44-55:od2c5b2ao
75 44-55:odc2o6bo
76 44-55:odc2ow3vobo
77 44-55:odcbowuwvobo
78 44-55:odcbow2uvobo
79 44-55:odb2ov2u2oao
80 44-55:odb2o6ao
81 44-54:odc2b3a3o
82 44-53:ofgf2gf2go
83 44-53:og2fg2fg2o
84 44-53:o2dc2b2ao2
85..90 45-52:odc2b2ao
91..98 44-51:odc2b2ao
99 43-51:odc2b3ao
100..101 42-51:od2c2b3ao
102 42-52:odcoc2boa2o
103 43-44:o2 46-48:o3 50-51:o2
"""
HOLLOW['postarm_W'] = """
72 43-48:o6
73 41-50:o2d4c2o2
74 40-51:od2c5b2ao
75 40-51:odo6cbao
76 40-51:odow3vocbao
77 40-51:odowuwvocbao
78 40-51:odow2uvocbao
79 40-51:ocov2u2ob2ao
80 40-51:oco6b2ao
81 41-51:oc3b3a3o
82 42-51:ofgf2gf2go
83 42-51:og2fg2fg2o
84 42-51:o2dc2b2ao2
85..90 43-50:odc2b2ao
91..98 44-51:odc2b2ao
99 44-52:odc2b3ao
100..101 44-53:od2c2b3ao
102 43-53:odcoc2boa2o
103 44-45:o2 47-49:o3 51-52:o2
"""

# the step toward us: the coat split by the near stick, one shoulder down, the other arm up, its claw open at us out of the cuff
HOLLOW['coat_step_S'] = """
66 41-41:o
67 40-42:odo
68 40-43:odco
69 40-44:odcbo 52-53:o2
70 39-44:odc2bo 51-54:ob2o
71 39-45:odc2b2o 50-54:ob2ao
72 39-46:odc3bao 49-55:ob3a2o
73 39-55:odc4b2o2b3a3o
74..76 38-56:odc3bc3r2b4a3o
77..79 38-57:odc3b2c2r2b4a4o
80..82 37-58:od2c3b2c2r2b5a4o
83..85 36-59:odc5b2c2r2b5a5o
86..88 36-60:odc5b3cr2b5a6o
89..91 35-61:od2c5b3cr2b5a7o
92..94 35-62:odc6bab2r2b5a8o
95..97 34-62:od2c7babr2b5a8o
98..100 33-63:od2c3bc4babr2b5a9o
101..103 32-64:od2c3b2c3ba2br3b4a10o
104..106 31-65:od2c3b3c3ba2br3b4a11o
107..109 30-66:od2c3b4c3ba2br3b4a6b2a4o
110..111 29-66:od2c3b2ab2c3ba2br3b4a6b3a3o
112..113 28-67:od2c3b2a2b2c3b3r2oaorb3a5b3a4o
114..115 27-67:od2c3b2a3b2c3b3roa3orb3a4b3a4o
116..117 26-68:od2c2b3a3b3c2b3roa5orb3a3b4a4o
118..119 25-68:od2c2b3a4b3c2b3oa7orb3a2b4a4o
120..121 24-69:od2c2b3a5b3c2b3oa8orb3a2b4a4o
122..123 23-69:od2c2b4a4b3c2b3oa10orb3a2b3a4o
124..125 23-69:od2cb4a5b3c2b3oa11orb3a2b3a3o
126..127 22-70:od2cb4a6b3cb3oa13orb3a2b3a3o
128..129 22-70:od2cb4a6b3cb3oa14orb3a2b2a3o
130..131 21-70:od2cb4o4b9oa16orb3a6o
132..134 21-70:od2cb3oa4ob5odboa17orb2a6o
135 21-70:od2b3o7b5odboa5o3a9orb2a6o
136 21-27:od2b3o 33-47:ob5odboa3o2 51-70:oa8orb2a6o
137 22-27:odb3o 33-45:ob4o2dbo4 52-70:oa4o4rb2a6o
138 22-27:odb3o 33-42:ob4o2dbo 53-56:o4 60-70:orb2a6o
139 22-26:odb2o 33-42:ob4o2dbo 60-70:orboa6o
140 22-26:odb2o 33-37:odb2o 39-42:odbo 60-70:orboa6o
141..142 22-25:odbo 33-37:odb2o 39-41:obo 60-62:obo 63-69:oda4o
143 22-25:odbo 33-36:odbo 40-40:o 61-61:o 63-69:oda4o
144 22-25:odbo 33-36:odbo 63-68:oba2o2
145..146 22-24:odo 34-36:obo 63-67:oda2o
147 23-23:o 35-35:o 64-66:oao
148 64-66:oao
149 65-65:o
"""
HOLLOW['stepleg_S'] = """
118..128 48-51:ovuo
129..137 48-52:owvuo
138..139 49-53:owvuo
140 49-54:ow2vuo
141..142 48-55:ow2v2u2o
143 48-55:owvuvu2o
144 49-55:ov3u2o
145 50-55:ov2u2o
146..161 50-55:ow2vuo
162..164 50-56:ow2v2uo
165..166 49-56:ow3v2uo
167 48-56:ow4v2uo
168..169 47-56:ow4v3uo
170 46-57:ow5v3u2o
171 46-57:ow4v4u2o
172 46-57:ow3v4u3o
173 46-57:ov5u5o
174 47-57:o11
"""
HOLLOW['stepfar_S'] = """
130..142 37-40:ovuo
143..147 36-39:ovuo
148 35-39:ov2uo
149..156 35-38:ovuo
157 34-38:o2vuo
158 33-38:o2v2uo
159 32-37:o2v2uo
160 32-36:ov2uo
161 32-35:o4
"""
HOLLOW['steparm_L'] = """
75 36-40:o5
76 34-40:o2d2c2b
77 33-40:od2c4b
78 32-40:od2c5b
79 31-40:od2c5b2
80 31-40:odc6b2
81 30-40:od2c5b2a
82 30-40:odc6b2a
83 29-41:od2c5b3ao
84 29-41:odc6b3ao
85 28-41:od2c5b4ao
86 28-41:odc6b4ao
87 27-41:od2c5b4a2o
88 27-41:odc6b4a2o
89 26-40:od2c5b4a2o
90 26-40:odc6b4a2o
91 25-40:od2c5b5a2o
92 25-40:odc6b5a2o
93 24-39:od2c5b5a2o
94 24-39:odc6b5a2o
95 15-39:o11c6b5a2o
96 14-40:oda16c2b4a2o
97 13-41:oda18c2b4a2o
98 13-41:od2a17dcb4a2o
99 13-41:od3a15d2cb4a2o
100 14-40:oc2d3a9d3c2b4a2o
101 14-39:oc4d10c3b5a2o
102 15-38:oc7b12a3o
103 15-38:oc6b12a4o
104 16-37:oc5b11a4o
105 17-36:oc4b10a4o
106 18-36:ob13a4o
107 19-35:o2b9a4o2
108 21-33:o13
"""
HOLLOW['stephand_L'] = """
64 18-18:o
65 17-19:oqo
66 15-15:o 17-20:oqto
67 14-16:oqo 18-21:oqto
68 13-15:oqo 18-21:oqto 26-26:o
69 12-15:oqto 19-22:oqto 25-27:oqo
70 11-14:oqto 19-23:oqt2o 26-28:oqo
71 8-8:o 10-14:oqt2o 19-23:oqt2o 26-29:oqto
72 7-13:oqo2qto 19-23:oqt2o 27-30:oqto
73 6-13:oqo2qt2o 20-23:oqto 27-31:oqt2o
74 5-13:oqto2qt2o 19-23:oqt2o 28-31:oqto
75 4-7:oqto 9-13:oqt2o 19-23:oqt2o 28-32:oqt2o
76 3-7:oqt2o 9-12:oqto 19-22:oqto 28-32:oqt2o
77 3-6:oqto 9-13:oqt2o 19-22:oqto 28-32:oqt2o
78 2-6:oqt2o 9-13:oqt2o 18-22:oqt2o 28-31:oqto 33-33:o
79 2-6:oqt2o 10-13:oqto 18-22:oqt2o 27-31:oqt2o 32-34:oqo
80 2-6:oqt2o 10-14:oqt2o 18-22:oqt2o 27-31:oqt2o 33-35:oqo
81 2-5:oqto 10-14:oqt2o 18-22:oqt2o 26-30:oqt2o 33-36:oqto
82 2-6:oqt2o 11-15:oqt2o 18-22:oqt2o 26-30:oqt2o 34-37:oqto
83 3-6:oqto 11-15:oqt2o 18-22:oqt2o 25-29:oqt2o 34-38:oqt2o
84 3-7:oqt2o 11-15:oqt2o 18-22:oqt2o 25-29:oqt2o 34-38:oqt2o
85 4-8:oqt2o 12-16:oqt2o 18-22:oqt2o 24-28:oqt2o 34-37:oqto
86 4-9:oq2t2o 12-16:oqt2o 18-22:oqt2o 24-28:oqt2o 33-37:oqt2o
87 5-28:oq2t2o3q2t2oq2t2o2q2t2o 32-37:oq2t2o
88 6-36:oq3t3q2t3q2t3sq2t3o3q2t2o
89 7-35:o2q3t3q2t2s3t4s2t2q3t2o
90 9-33:oq3t2s4t4s4t3q2to
91 10-32:oq2t3s5t3s4t3so
92 11-31:oq2t2s6t2s5t2o
93 12-30:oq2t2s5t3s5o
94 13-29:oqt3s4t3s4o
95 14-27:oqt3s8o
96..97 16-25:oqt2s5o
98 16-25:ost2s5o
"""

# the step away
HOLLOW['coat_step_N'] = """
66 55-55:o
67 54-56:oco
68 42-42:o 53-56:ocbo
69 41-43:odo 52-56:ocb2o
70 41-44:odco 51-57:ocb3ao
71 41-57:odc2o6b4a2o
72 40-57:odc4b7a4o
73..75 40-58:odc5b7a4o
76..78 39-58:odc6b7a4o
79..81 39-59:od2c6b6a5o
82..85 38-60:odc4b2c3b6a5o
86..88 38-61:odc5b2c2b6a6o
89..91 37-62:od2c5b3cb6a7o
92..94 37-63:od2c6b10a7o
95..97 36-64:od2c8b9a8o
98..100 36-64:od2c7b10a4b2a2o
101..103 35-65:od2c7b11a4b3a2o
104..106 35-66:od2c3bc3b11a5b3a2o
107..109 34-67:od2c3b2c2b12a5b4a2o
110..112 34-68:od2c3b3cb12a6b4a2o
113..115 33-69:od2c3b3cb5a2b6a7b4a2o
116..118 33-70:od2c2b9a3b6a8b4a2o
119..121 32-71:od2c2b9a4b6a8b5a2o
122..124 32-72:odc2b10a4b6a9b5a2o
125..127 31-73:odc2b10a5b6a10b4a3o
128..130 31-74:odc2b9a6b6a11b3a4o
131 31-74:odc3bo3b16a18o
132 31-74:odc2boa3ob9odb4a6o3a9o
133..134 31-74:odc2boa3ob9odb4a5oa3oda7o
135..136 32-74:odboa4ob8o2db4a4oa4oda7o
137 32-74:odbo6b8o2db4a4o6da7o
138..139 32-34:odo 40-48:ob4ob2o 50-59:odb4a3o 65-74:oda7o
140..141 32-34:odo 40-44:ob3o 45-47:obo 51-58:ob4a2o 65-74:oda7o
142 33-33:o 40-43:ob2o 46-46:o 52-57:ob3ao 65-74:oba3oa3o
143 40-43:ob2o 52-57:ob3ao 65-74:oba3oa3o
144..145 40-43:ob2o 53-56:ob2o 65-69:oba2o 70-74:oa3o
146..147 40-42:obo 54-56:obo 65-68:odao 71-74:oa2o
148 41-41:o 55-55:o 65-67:odo 71-73:oao
149 65-67:odo 71-73:oao
150 66-66:o 71-73:oao
151 72-72:o
"""
HOLLOW['stepleg_N'] = """
128..143 39-43:owvuo
144 38-43:ow2vuo
145 37-44:ow2v2u2o
146 37-44:owvuvu2o
147 37-43:ov3u2o
148 37-42:ov2u2o
149..163 36-41:ow2vuo
164..166 36-42:ow2v2uo
167 35-43:o2w2v2u2o
168 34-44:o2w2v3u3o
169 33-45:ow3v4u4o
170 33-46:ow3v5u4o
171 33-46:ow2v2uv3uvu2o
172 33-46:o2u3ou4ouo2
173 35-45:o11
"""
HOLLOW['stepfar_N'] = """
136..146 54-57:ovuo
147 54-58:ov2uo
148..157 55-58:ovuo
158 55-59:ov2uo
159 55-60:ov2u2o
160 55-60:ovu3o
161 56-59:o4
"""

# the step side on
HOLLOW['coat_step_E'] = """
65 60-60:o
66 52-53:o2 59-61:oco
67 51-54:odco 58-61:ocbo
68 51-55:odc2o 58-61:ocbo
69 51-61:odc3o3cbo
70 50-61:odc5bcbao
71..73 50-61:odc4b2a3o
74..76 49-61:odc4b2a4o
77..79 48-62:od2c5b2a4o
80..82 47-62:od2c5b3a4o
83..85 46-62:od2c6b3a4o
86..88 45-63:od2c7b3a5o
89..91 44-63:od2c4bc3b3a5o
92..94 43-63:od2c4b2c3b3a5o
95..97 42-64:od2c6b6a7o
98..100 41-64:od2c6b7a7o
101..103 40-64:od2c6b8a7o
104..106 39-65:od2c2bc2b10a4b2a2o
107..109 38-65:od2c2b2cb11a4b2a2o
110..112 37-65:od2c2b2cb5a2b4a4b3a2o
113..115 36-65:od2cb8a3b4a5b3a2o
116 34-66:o2d2cb9a3b5a5b3a2o
117..118 34-66:od3cb9a3b5a5b3a2o
119..121 33-66:od3cb9a4b5a5b3a2o
122..124 32-66:od3cb8a5b5a6b3a2o
125..127 31-66:od3cb8a5b5a12o
128..129 30-66:od2cb8a6b5a13o
130 29-66:od2cb3o3b10a7o3a7o
131..132 29-66:od2cb2oa3ob9a6oa3oda5o
133..134 29-66:od2b2oa4ob8a2oa3oa4oda5o
135 30-66:odb2oa4ob8a2oa3oa4oda5o
136 30-66:odb2o6b8a2oa3o6da5o
137..138 30-34:odb2o 39-49:ob7a2o 50-53:oa2o 59-66:oda5o
139..140 30-33:odbo 39-48:ob3ob3ao 50-52:oao 59-66:oda5o
141 30-33:odbo 39-42:ob2o 44-48:ob2ao 51-51:o 59-66:oda2oa2o
142 30-33:odbo 39-42:ob2o 44-48:ob2ao 59-66:oda2oa2o
143..144 30-33:odbo 39-42:ob2o 45-47:obo 59-62:odao 64-66:oao
145 30-32:odo 39-42:ob2o 46-46:o 59-62:odao 65-65:o
146 30-32:odo 39-42:ob2o 59-62:odao
147..148 30-32:odo 39-41:obo 59-61:odo
149 31-31:o 39-41:obo 60-60:o
150..151 39-41:obo
152 40-40:o
"""
HOLLOW['stepleg_E'] = """
128..130 48-51:owvo
131..133 49-52:owvo
134..136 50-53:owvo
137..139 51-54:owvo
140..142 52-55:owvo
143..145 53-56:owvo
146 53-57:ow2vo
147 54-58:ow2vo
148 54-59:ov2u2o
149 55-59:o2wvo
150..151 56-59:owvo
152..154 57-60:owvo
155..157 58-61:owvo
158..160 59-62:owvo
161..163 60-63:owvo
164 61-64:owvo
"""
HOLLOW['stepfar_E'] = """
128..130 46-49:ovuo
131..133 45-48:ovuo
134..136 44-47:ovuo
137..139 43-46:ovuo
140..142 42-45:ovuo
143 41-45:ov2uo
144..146 41-44:ovuo
147..148 40-43:ovuo
149..150 39-42:ovuo
151..152 38-41:ovuo
153..154 37-40:ovuo
155..156 36-39:ovuo
157..158 35-38:ovuo
159 34-37:ovuo
160 33-38:o2vuo2
161 33-39:ov3uo2
162 33-41:ov2uv3o2
163 34-43:ou2v4uo2
164 35-44:o2u2v3u2o
165 37-45:o3v2u2o2
166 40-44:o5
"""
HOLLOW['farsleeve_E'] = """
78 58-64:o7
79 58-65:c3b3o2
80 58-66:c3b4o2
81 58-67:b2c3b3o2
82 58-68:b3c3b3o2
83 59-69:a2b2c3b2o2
84 60-70:a3b2c3bo2
85 61-71:a3b2c3b2o
86 61-71:oa3b2c2b2o
87 62-72:oa3b2c2b2o
88 63-73:oa3b2c2b2o
89 64-74:oa3b2c2b2o
90 65-75:oa3b2c2b2o
91 66-76:oa3b2c2b2o
92 67-77:oa3b2c2b2o
93 67-78:oa2ob2oc2b2o
94 68-69:o2 71-72:o2 74-77:o4
"""
HOLLOW['armback_E'] = """
80 54-56:dcb
81..82 53-57:adcb2
83..85 52-57:adcb2o
86..88 51-56:adcb2o
89..91 50-55:adcb2o
92..94 49-54:adcb2o
95..97 48-53:adcb2o
98..100 47-52:adcb2o
101..102 46-51:adcb2o
103..104 45-50:adcbao
105..106 44-49:adcbao
107..108 43-48:adcbao
109..110 42-47:adcbao
111..112 41-46:adcbao
113..114 40-45:adcbao
115..116 39-44:adcbao
117..118 38-44:odcb2ao
119..120 37-43:odcb2ao
121 36-43:odcb3ao
122 36-43:ocobobao
123 37-37:o 39-39:o 41-42:o2
"""
HOLLOW['coat_step_W'] = """
65 35-35:o
66 34-36:odo 42-43:o2
67 34-37:odco 41-44:obao
68 34-37:odco 40-44:ob2ao
69 34-44:odc2o3b2ao
70 34-45:odc5b2a2o
71..73 34-45:odc4b3a2o
74..76 34-46:odc4b3a3o
77..79 33-47:odc6b3a3o
80..82 33-48:odc6b3a4o
83..85 33-49:odc7b3a4o
86..88 32-50:od2c7b3a5o
89..91 32-51:odc4bc4b3a5o
92..94 32-52:odc4b2c4b3a5o
95..97 31-53:od2c5b8a6o
98..100 31-54:odc6b8a4b2ao
101..103 31-55:odc6b9a4b2ao
104..106 30-56:od2c2bc2b10a4b3ao
107..109 30-57:odc3b2cb10a5b3ao
110..112 30-58:odc2b2cb5a2b5a5b3ao
113..115 30-59:odc2b2cb5a2b5a6b3ao
116 29-61:od2c2b8a2b5a6b4ao2
117..118 29-61:od2c2b8a2b5a6b4a2o
119..121 29-62:odc2b8a4b5a6b4a2o
122 29-64:odc2b8a4b5a6b5a2o2
123..124 29-64:odc2b8a4b5a6b5a3o
125..127 29-65:odc2b8a5b4a15o
128..129 29-66:odcb8a6b4a16o
130 29-67:odc2b2o3b10a8o3a8o
131..132 29-67:odc2boa3ob9a7oa3oda6o
133..135 29-67:odcboa4ob4ob5a5oa4oda6o
136 29-67:odcbo6b4ob5a5o6da6o
137..138 29-32:odco 38-42:ob3o 43-53:ob5a4o 59-67:oda6o
139 29-32:odco 38-41:ob2o 44-52:ob4a3o 59-67:oda2oa3o
140..141 29-31:odo 38-41:ob2o 45-51:ob3a2o 59-62:odao 63-67:oa3o
142..143 29-31:odo 38-40:obo 46-50:ob2ao 59-62:odao 63-67:oa3o
144 30-30:o 38-40:obo 47-50:obao 59-61:odo 64-67:oa2o
145 39-39:o 47-50:obao 60-60:o 64-67:oa2o
146 47-50:obao 64-67:oa2o
147..148 48-50:oao 65-67:oao
149 49-49:o 66-66:o
"""
HOLLOW['stepleg_W'] = """
128..130 44-47:owvo
131..133 43-46:owvo
134..136 42-45:owvo
137..139 41-44:owvo
140..142 40-43:owvo
143..145 39-42:owvo
146 38-42:ow2vo
147 37-41:ow2vo
148 36-41:ov2u2o
149 36-40:owvo2
150..151 36-39:owvo
152..154 35-38:owvo
155..157 34-37:owvo
158..160 33-36:owvo
161..163 32-35:owvo
164 31-34:owvo
"""
HOLLOW['stepfar_W'] = """
128..130 46-49:ovuo
131..133 47-50:ovuo
134..136 48-51:ovuo
137..139 49-52:ovuo
140..142 50-53:ovuo
143 50-54:ov2uo
144..146 51-54:ovuo
147..148 52-55:ovuo
149..150 53-56:ovuo
151..152 54-57:ovuo
153..154 55-58:ovuo
155..156 56-59:ovuo
157..158 57-60:ovuo
159 58-61:ovuo
160 57-62:o2vuo2
161 56-62:o2uv2uo
162 54-62:o2v3uv2o
163 52-61:o2uv4u2o
164 51-60:ou2v3u2o2
165 50-58:o2u2v2o3
166 51-55:o5
"""
HOLLOW['farsleeve_W'] = """
78 31-37:o7
79 30-37:o2d2c4
80 29-37:o2d2c5
81 28-37:o2d2c4b2
82 27-37:o2d2c4b3
83 26-36:o2d2c3b2a2
84 25-35:o2d2c3b2a2
85 24-34:od2c3b3a2
86 24-34:od2c3b2a2o
87 23-33:od2c3b2a2o
88 22-32:od2c3b2a2o
89 21-31:od2c3b2a2o
90 20-30:od2c3b2a2o
91 19-29:od2c3b2a2o
92 18-28:od2c3b2a2o
93 17-28:od2cob2oa3o
94 18-20:o3 22-23:o2 25-27:o3
"""
HOLLOW['armback_W'] = """
80 39-41:dcb
81..82 38-42:adcb2
83..85 38-43:adcb2o
86..88 39-44:adcb2o
89..91 40-45:adcb2o
92..94 41-46:adcb2o
95..97 42-47:adcb2o
98..100 43-48:adcb2o
101..102 44-49:adcb2o
103..104 45-50:adcb2o
105..106 46-51:adcb2o
107..108 47-52:adcb2o
109..110 48-53:adcb2o
111..112 49-54:adcb2o
113..114 50-55:adcbao
115..116 51-56:adcbao
117..118 51-57:odcb2ao
119..120 52-58:odcb2ao
121 52-59:odcb3ao
122 52-59:ocobobao
123 53-53:o 55-55:o 57-58:o2
"""



# ------------------------------------------------------------------------------------------------ A CROW
# today's one crow (src/crows.js), at its own 24x20 cell, feet on row 17, facing right (the engine turns it round for the left,
# so its light sits along the top of the back and the wing, never on one end), and at its size (perched 19x11 px, today's 17x11).
# A thick bill with a hooked point, the same in flight; one eye that catches the light. Turned (you have come close) it stands up
# tall and looks back over its shoulder: its own drawing. In flight one body and two wings: the near wing a broad blade with a
# lit leading edge and two finger feathers, the far one a step darker; on the down beat the body rises two rows.
CROW_PAL = {'o': '#130e1a', 'a': '#262233', 'b': '#373650', 'c': '#525673', 'd': '#8089ab', 'p': '#635e66', 'q': '#a19a9c', 'e': '#f4dc94'}
CROW = {}
CROW['perch'] = """
9 12-18:o7
10 10-19:o2c2b4ao
11 8-19:o2c2d2b4ao
12 7-19:oc2d2c2b3a2o
13 6-18:oc2b6a3o
14 5-17:ob3a2b3a3o
15 4-16:ob2a2oa6o
16 4-8:oa2o2 10-15:o6
17 5-6:o2 11-12:o2 14-15:o2
"""
CROW['fly_body'] = """
8 15-18:o4
9 7-20:o8c2b2o2
10 3-21:o4b4c5bebqo2
11 2-22:ob9c2b4aq2po
12 2-21:oa3b8a5o3
13 3-18:o4a9o3
14 7-15:o9
"""
CROW['wing_up'] = """
0 3-4:o2 7-8:o2
1 2-5:ocbo 6-9:ocbo
2 2-5:ocbo 6-10:odcbo
3 3-11:ocb2dcb2o
4 4-12:ocb2dcb2o
5 4-13:ocb2d2cb2o
6 5-14:ocb2dc2b2o
7 6-14:ocb2dcb2o
8 7-15:ocb2c2b2o
9 8-15:ob3cb2o
10 9-14:ab4a
"""
CROW['farwing_up'] = """
1 16-19:o4
2 15-20:oab2ao
3 14-20:oa2b2ao
4 14-19:oa2bao
5 13-18:oa3bo
6 13-17:oa3o
7 12-16:oa3o
8 12-15:oa2o
"""
CROW['wing_level'] = """
2 2-5:o4
3 1-7:od3o3
4 1-9:oc2d3o3
5 1-10:obc3d3o2
6 2-13:ob3c3d2o3
7 3-14:o2b4c3dbo
8 5-16:o3b5c2bo
9 8-17:o2b6ao
10 10-14:a5
"""
CROW['farwing_level'] = """
3 17-18:o2
4 16-19:oa2o
5 15-19:oa3o
6 14-18:oa3o
7 14-17:a3o
8 15-17:a2o
"""
CROW['wing_down'] = """
10 9-14:c2b3a
11 8-15:oc2b3ao
12 7-15:oc2b4ao
13 6-14:oc2b4ao
14 5-13:oc2b4ao
15 4-12:oc2b4ao
16 3-11:ocb2ab2ao
17 3-10:ocbo2bao
18 2-5:ocbo 7-10:obao
19 2-5:ocbo 7-9:obo
20 3-4:o2 8-8:o
"""
CROW['farwing_down'] = """
11 12-17:a5o
12 12-17:oa4o
13 13-17:oa3o
14..15 13-17:oaoao
16 14-14:o 16-16:o
"""
# ------------------------------------------------------------------------------------------------ TUCK, Grandpa's dog
# new (STORY_V2 §6.2; the look follows the earlier proposal: a brown farm hound, a grey muzzle and brows, tan socks, a red
# collar). 48x40, feet on row 37. OLD is the dull coat, the grey of the long muzzle, the brows and the paws, the heavy lids, the
# head carried at the height of the back, the back sagging, the belly hanging, the legs thin and the tail down; a farm dog is
# the long drop ears and the plain collar with its brass tag. The growl is told by the outline: the back high behind, the head low
# and thrust out in front of it; side on the ear flat back, a low broken ridge of hackles, the foreleg braced, the tail stiff, the
# collar right round the neck; toward you the skull under its own shoulders, an ear hanging wide each side, the forelegs splayed, and
# no red at all (a red bar there reads as a wound); then the teeth. The eyes are the same brown in every pose.
TUCK_PAL = {'o': OUTLINE, 'B': '#3d2a26', 'C': '#5f4235', 'D': '#856247', 'E': '#a98760', 'G': '#857c7a', 'H': '#b9b0a5', 'I': '#e4dccd',
            'R': '#7d2a2c', 'r': '#bb453b', 't': '#e6b84e', 'w': '#fffaf0', 'k': '#8a5524', 'm': '#561a24'}
TUCK = {}
TUCK['head_E'] = """
12 31-36:o6
13 29-38:o2E4D2o2
14 28-39:oE5D5o
15 27-41:oC2E4D3H2Do2
16 26-43:oC4BD4o2DH2o3
17 25-45:oC5BD4koDH3I2o2
18 25-46:oC5BD5CH5Io3
19 25-46:oC5BD4CH7o3
20 25-45:oC5BD3CG2H5Go2
21 25-44:oC5BD2Co10
22 25-43:oC4B2C3G6o3
23 26-40:oC3B2C2o7
24 26-33:oC2B2o3
25 27-30:o4
"""
TUCK['body_E'] = """
16 23-30:o8
17 10-15:o6 20-30:o3E6D2
18 8-30:o2E5Do4E8D3
19 7-30:oE18D5
20 7-30:oE16D7
21 7-31:oD2E11D11
22 7-33:oD26
23 7-34:oD26o
24 7-36:oCD27o
25 8-36:oCD26o
26 8-36:oD19r6R2o
27 8-35:oD7C6D6r5R2o
28 8-34:oD5C11D6t2Ho
29 8-33:oD4C13D4H3o
30 8-32:oD3C2o3C6o3D4C2o
31 8-13:oD2C2o 17-22:o6 25-31:oD3C2o
"""
TUCK['hind_E'] = """
31 8-15:oD4C2o
32 8-14:oD3Co2
33 7-12:oD2Co2
34 7-11:oD2Co
35 8-12:oD2Co
36 8-13:oH3Go
37 9-12:o4
"""
TUCK['fore_E'] = """
32..35 26-30:oD2Co
36 26-31:oH3Go
37 27-30:o4
"""
TUCK['far_E'] = """
29..31 15-18:oCBo 23-26:oCBo
32..33 16-19:oCBo 23-26:oCBo
34..35 17-20:oCBo 23-26:oCBo
36 17-21:oG2Bo 23-27:oG2Bo
37 18-20:o3 24-26:o3
"""
TUCK['tail_E'] = """
18 6-8:o3
19 5-8:oE2D
20 4-7:oE2o
21 3-7:oE2Do
22..23 3-6:oEDo
24..26 3-6:oDCo
27 3-5:oDo
28 4-4:o
"""
TUCK['sit_E'] = """
13 19-24:o6
14 17-26:o2E5D3
15 16-27:oE6D5
16 15-27:oE6D6
17 14-27:oE6D7
18 14-28:oE5D9
19 13-28:oE5D10
20 13-30:oE4D13
21 12-33:oE4D16o
22 12-33:oE3D17o
23 11-33:oE3D9r7R2o
24 11-32:oE3D9r6R2o
25 10-32:oE3D14t2H2o
26 10-31:oE2D9C2D4H3o
27 9-31:oE2D9C3D4H3o
28 9-31:oED10C3D5C2o
29 8-31:oED4E3D3C3oD4C3o
30 8-30:oD3E5D4C2oD4C2o
31 8-29:oD2E6D4C2oD3C2o
32..33 8-28:oD2E5D5C2oD2C2o
34 8-28:oC2D9C3oD2C2o
35 8-28:oC3D8C2o2D2C2o
36 9-28:o3C2H5G2o3H3Go
37 12-20:o9 24-27:o4
"""
TUCK['sitfar_E'] = """
29..35 28-32:CB3o
36 28-32:G2B2o
37 28-31:o4
"""
TUCK['sittail_E'] = """
32 3-7:o5
33 2-8:oE3D2o
34 1-8:oE2D3Co
35 1-9:oE3D3Co
36 2-10:o9
"""
TUCK['hackles_E'] = """
15 17-19:o3 24-25:o2
16 13-30:o4C3o4C2o5
17 11-30:o2C17o
18 13-26:D14
"""
TUCK['growl_E'] = """
17 31-37:o7
18 29-39:o2E5D2o2
19 27-41:o2E5D3H2Do2
20 24-43:o3C5D3o3DCDo3
21 23-45:oC7BD4wkoCH3o3
22 23-46:oC6B2D5C2GH4o3
23 24-46:oB6oD4C2GH5o3
24 25-45:o6D5Co9
25 29-44:oD5Comwmw2mwo
26 29-43:oD4C2om6o
27 29-43:oD3C3omwm2wmo
28 29-43:oC5o2G6o
29 30-42:o6G6o
30 35-41:o7
"""
TUCK['growlcollar_E'] = """
23 24-28:Br2RB
24 24-28:Br2RB
25 25-29:Br2RB
26 25-29:Br2RB
27 26-29:Br2R
28 26-29:Bt3
29 27-28:t2
"""
TUCK['brace_E'] = """
29 26-33:D5C2o
30 26-33:oD4C2o
31 27-33:oD3C2o
32 26-34:o3D3C2o
33 29-34:oD3Co
34..35 30-35:oD2C2o
36 30-36:oH4Go
37 31-35:o5
"""
TUCK['head_S'] = """
10 20-27:o8
11 18-29:o2E5D3o2
12 16-31:o3E5D5o3
13 15-32:oC2oE6D4oCBo
14 14-33:oC3oEH3D2H3DoC2Bo
15 14-33:oC3oDo3D2o3DoC2Bo
16 14-33:oC3oDwkCD2CkwDoC2Bo
17 14-33:oC3oD2CH4CD2oC2Bo
18 14-33:oC3oDCH2I2H2CDoC2Bo
19 14-33:oC3oCGHo4HGCoC2Bo
20 14-33:oC3oCGH2o2H2GCoC2Bo
21 14-33:oC3o2GH2o2H2Go2C2Bo
22 14-33:o2C2o2G8o2C2o2
23 16-17:o2 20-27:o8 30-31:o2
"""
TUCK['body_S'] = """
22 18-29:oD10o
23 17-30:oE2D8C2o
24 17-30:or7R5o
25 17-30:oE2D3t2D3C2o
26 16-31:oE3D2H4D3C2o
27..28 16-31:oE2D2H6D2C2o
29 16-31:oE2D2GH4GD2C2o
30 16-31:oE2D2oB4oD2C2o
31..32 16-31:oED2o2B4o2D2Co
33..35 16-31:oED2oB2o2B2oD2Co
36 15-32:oH3GoG2o2G2oH3Go
37 16-19:o4 21-22:o2 25-26:o2 28-31:o4
"""
TUCK['sit_S'] = """
21 17-30:oD12o
22 17-30:or7R5o
23 16-31:oE3D3t2D3C3o
24 15-32:oE3D3H4D3C3o
25 14-33:oE3D3H6D3C3o
26 13-34:oE4D3H6D3C4o
27 11-36:o2E4CD3H6D3BC4o2
28 10-37:oE5C2ED2CH4CD3B2C5o
29..32 9-38:oE6C2ED2oB4oD3B2C6o
33 9-38:oD3E3C2ED2oB4oD3B2C6o
34 9-38:oD5C2oED2oB4oD2CoB2C5o
35 8-39:oH5Go3ED2o2B2o2D2Co3H5Go
36 9-14:o6 16-31:oH4Go4H3G2o 33-38:o6
37 17-21:o5 26-30:o5
"""
TUCK['growlbody_S'] = """
12 21-22:o2 24-25:o2
13 19-27:o2B2oB2o2
14 17-31:o2D2B7o4
15 15-32:o2E2D2B6DC4o
16 14-33:oE3D3B2C3D2C5o
17 13-34:oE3D5C6D2C4o
18 12-35:oE3D3C16o
19 13-34:oE3D2C15o
20..27 14-33:oE2D2B10C4o
28..29 13-34:oE3D2B10C5o
30..31 12-17:oE3Do 30-35:oC4o
32..33 11-16:oE3Do 31-36:oC4o
34 10-15:oE3Do 32-37:oC4o
35 9-15:o2E2D2o 32-38:oC4o2
36 8-15:oH4G2o 32-39:oH4G2o
37 9-14:o6 33-38:o6
"""
TUCK['growl_S'] = """
16 20-27:o8
17 18-29:o2E5D3o2
18 16-31:o2E6D6o2
19 13-34:oC3oE6D6oC2Bo
20 12-35:oC4oE3C2D2C2D3oC3Bo
21 11-36:oC5oDo2D6o2DoC4Bo
22 11-36:oC5oDwko2D2o2kwDoC4Bo
23 11-36:oC5oDC2GH4GC2DoC4Bo
24 11-36:oC5oDGH2o4H2GCoC4Bo
25 11-36:oC5oCGH3o2H3GCoC4Bo
26 11-36:oC5oCH2o6H2CoC4Bo
27 12-35:oC3BoCHowmw2mwoHCoC2B2o
28 13-34:oC2BoComwm4wmoCoCB2o
29 14-33:o4Com8oCo4
30 18-29:omwmwm2wmwmo
31 18-29:oG10o
32 19-28:oG8o
33 20-27:o8
"""
CROW['head_R'] = """
7 15-18:o4
8 14-20:oc2b2o2
9 13-21:oc2bebqo2
10 14-22:b4aq2po
11 19-21:o3
"""
CROW['head_L'] = """
2 13-16:o4
3 11-17:o2c2b2o
4 10-17:oc2b3ao
5 7-17:o3ceb4ao
6 6-17:opq2cb5ao
7 7-17:o4cb4ao
8 11-18:oc2b2a2o
9 11-19:oc2b3a2o
"""
TUCK['tailstiff_E'] = """
19 5-7:o3
20 3-7:o2E2D
21 1-6:o2E3D
22 1-7:oE2D2o2
23 1-5:oD2o2
24 1-3:o3
"""
CROW['glide_body'] = """
8 15-18:o4
9 11-20:o4c2b2o2
10 8-21:o3c5bebqo2
11 5-22:o3b4c2b4aq2po
12 4-21:oa2b7a5o3
13 4-18:o4a7o4
14 8-14:o7
"""
CROW['legs'] = """
17 11-12:o2 14-15:o2
"""
TUCK['hip_E'] = """
20 9-13:E5
21 9-14:E6
22 9-18:E6D2C2
23 8-19:E6D4C2
24 8-19:E5D5C2
25 9-19:E4D5C2
26 9-19:E3D6C2
27 9-19:E2D6C3
28 9-17:ED6C2
29 9-16:D6C2
30 9-14:D4C2
"""
HOLLOW['walk1_E'] = """
128..133 48-51:owvo
134..139 49-52:owvo
140..144 50-53:owvo
145 50-54:owv2o
146 51-55:ow2vo
147 51-55:ov2uo
148..153 52-55:owvo
154..159 53-56:owvo
160..164 54-57:owvo
"""
HOLLOW['walk2_E'] = """
128..133 46-49:owvo
"""
HOLLOW['walk3_E'] = """
128..132 46-49:owvo
133..138 45-48:owvo
139..144 44-47:owvo
145 43-47:ow2vo
146 43-47:ov2uo
147..151 43-46:owvo
152..156 42-45:owvo
157..160 41-44:owvo
161..164 40-43:owvo
"""
HOLLOW['walk5_E'] = """
128..131 47-50:owvo
132..136 48-51:owvo
137..141 49-52:owvo
142..144 50-53:owvo
145 49-53:ow2vo
146 48-53:ow2v2o
147 47-52:ow2v2o
148 46-51:ow2v2o
149 45-50:ow2v2o
150 44-49:ow2v2o
151 43-48:ow2v2o
152 42-47:ow2v2o
153 41-46:ow2v2o
154 40-45:ow2v2o
155 39-44:ow2v2o
156 38-43:ow2v2o
157 37-42:ow2v2o
158 36-41:ow2v2o
159 35-41:ow3v2o
160 35-41:ow3vuo
161 36-41:ov3uo
162 37-42:ov3uo
163 38-43:ov3uo
164 39-43:ov2uo
165 40-44:ov2uo
166 41-44:o4
"""
HOLLOW['walk6_E'] = """
128..131 47-50:owvo
132..135 48-51:owvo
136..139 49-52:owvo
140..143 50-53:owvo
144..146 51-54:owvo
147 51-55:ow2vo
148 51-55:ov2uo
149..151 51-54:owvo
152..154 50-53:owvo
155..157 49-52:owvo
158 48-52:ow2vo
"""
HOLLOW['walk7_E'] = """
128..130 48-51:owvo
131..133 49-52:owvo
134..136 50-53:owvo
137..139 51-54:owvo
140..142 52-55:owvo
143..145 53-56:owvo
146 53-57:ow2vo
147 54-58:ow2vo
148 54-59:ov2u2o
149 55-59:o2wvo
150..152 56-59:owvo
153..155 57-60:owvo
156..158 58-61:owvo
159..160 59-62:owvo
"""
HOLLOW['bare_top'] = """
58 46-50:o5
59 45-51:ow2v2uo
60 44-51:ow2v3uo
61..72 44-51:owv3u2o
82..90 44-51:owv3u2o
91 44-51:owvwvu2o
92 44-51:ow2uvu2o
93 44-51:owvuvu2o
94..118 44-51:owv3u2o
119 44-51:owvwvu2o
120 44-51:owvuvu2o
121..131 44-51:owv3u2o
"""
HOLLOW['ropes_loose'] = """
73 15-16:o2 25-26:o2 69-70:o2 79-80:o2
74 14-17:of2o 24-27:of2o 68-71:of2o 78-81:of2o
75..80 14-17:ofgo 24-27:ofgo 68-71:ofgo 78-81:ofgo
81 14-17:ofgo 24-27:ofgo 68-71:ofgo 78-82:ofg2o
82 14-18:of2go 24-27:og2o 68-72:ofg2o 78-82:ofogo
83 14-18:ofogo 25-27:ogo 68-72:ofogo 78-82:o3go
84 14-18:ofogo 25-27:ogo 68-72:ogogo 80-82:ogo
85 14-18:ogogo 26-26:o 68-71:ogo2 80-82:ogo
86 14-17:ogo2 69-71:ogo 81-81:o
87 15-17:ogo 70-70:o
88 15-17:ogo
89 16-16:o
"""
HOLLOW['hand_L2'] = """
125 21-26:otqtso
126 20-26:oq2t2so
127 19-27:oqtqt2s2o
128 18-28:oqtqt2qts2o
129 17-30:oqt2qtqtqtsto2
130 16-31:oqtoqtoqtoqsotso
131 15-31:oqtoqto2qtoqsotso
132 14-31:oqto2qto2qto2qsoto
133 13-16:oqso 18-31:oqto2qto2qsoto
134 13-15:oto 18-20:oqo 22-24:oqo 27-31:oqoto
135 13-15:oto 17-19:oto 22-24:oto 27-31:otoso
136 13-15:oso 17-19:oto 22-24:oso 27-30:otoo
137 13-15:oso 17-19:oso 23-23:o 26-28:oto
138 14-14:o 17-19:oso 26-28:oso
139 18-18:o 27-27:o
"""
HOLLOW['hand_E2'] = """
128 48-53:oqt2so
129 47-53:oqtqtso
130 47-54:oqtqt2so
131 46-54:oqtqtqtso
132 45-55:oqtoqotsoto
133 45-55:oto2to2toto
134 45-54:oqtoqto2to
135 46-54:oto2to2to
136 46-54:oto2so2to
137 46-53:oso2o2so
138 47-47:o 53-53:o
"""
CROW['peck'] = """
8 3-6:o4
9 3-11:oab2o5
10 4-15:o2b2c2b2o4
11 6-18:oc3d2b4o3
12 7-19:ob2c2b4cb2o
13 8-20:oa2b4oc2ebo
14 9-20:oa4o2b3ao
15 10-20:o7q2po
16 11-11:o 14-14:o 17-20:oqpo
17 11-12:o2 14-15:o2 18-19:o2
"""
TUCK['farhind_E'] = """
29..31 15-18:oCBo
32..35 16-19:oCBo
36 16-20:oG2Bo
37 17-19:o3
"""
TUCK['farfore_E'] = """
29..35 23-26:oCBo
36 23-27:oG2Bo
37 24-26:o3
"""
TUCK['crouch_E'] = """
17 20-28:o9
18 17-28:o3E6D3
19 14-29:o3E7D6
20 12-29:o2E7D9
21 10-30:o2E6D13
22 9-31:oE6D16
23 8-33:oE5D19o
24 8-33:oE4D20o
25 7-33:oE4D20Co
26 7-33:oE3D15r6Ro
27 7-33:oE3D11C4r6Ro
28 7-33:oE3D9C7D3t2Ho
29 7-33:oE2D9C9D3H2o
30 7-32:oE2D8C4o5D4Co
31 7-21:oD9C4o 25-31:oD3C2o
32 7-20:oD8C3o2
33 7-18:oD7C2o2
34..35 7-16:oD6C2o
36 7-16:oH6G2o
37 8-15:o8
"""
TUCK['lie_E'] = """
24 10-21:o12
25 7-24:o3E9D3o3
26 5-27:o2E10D8o3
27 4-29:oE9D14o2
28 3-29:oE8D17o
29 3-30:oE7D19o
30 2-31:oE6D21Co
31 2-31:oE5D8C3D11Co
32 2-32:oE4D9C4D10C2o
33 2-32:oE3D10C5D8C3o
34 2-41:oD13C6D7C3o10
35 2-41:oD12C8o2D9C2H3G2o
36 3-41:oD5H5G2o10D8C2H3G2o
37 4-16:o13 26-40:o15
"""
TUCK['lid_E'] = """
16 36-37:D2
17 36-37:o2
"""
TUCK['tailup_E'] = """
14 3-5:o3
15 2-5:oE2o
16 2-6:oE2Do
17 3-7:oE2Do
18 3-9:oE2D2o2
19 4-9:oE3D2
20 5-9:o3D2
"""
TUCK['tailmid_E'] = """
18 1-5:o5
19 0-7:oE4Do2
20 0-7:oD2E2D3
21 1-6:o2D4
22 3-6:o4
"""
TUCK['legs_S_L'] = """
33 16-31:oED2oB2o2B2oD2Co
34 16-31:oH2GoB2o2B2oD2Co
35 16-31:o5B2o2B2oD2Co
36 20-32:oG2o2G2oH3Go
37 21-22:o2 25-26:o2 28-31:o4
"""
TUCK['legs_S_R'] = """
33 16-31:oED2oB2o2B2oD2Co
34 16-31:oED2oB2o2B2oH2Go
35 16-31:oED2oB2o2B2o5
36 15-27:oH3GoG2o2G2o
37 16-19:o4 21-22:o2 25-26:o2
"""
TUCK['head_N'] = """
10 20-27:o8
11 18-29:o2E5D3o2
12 16-31:o3E6D4o3
13 15-32:oC2oE6D4oCBo
14..18 14-33:oC3oE5D5oC2Bo
19..20 14-33:oC3oE3D6CoC2Bo
21 14-33:oC3oD8C2oC2Bo
22 14-33:o2C2oD7C3oC2o2
23 16-31:o3D6C4o3
"""
TUCK['body_N'] = """
22 18-29:oE3D5C2o
23 17-29:oE3D6C2o
24 17-30:or7R5o
25 16-31:oE4D6C4o
26..27 15-32:oE5D7C4o
28..29 14-33:oE5D8C5o
30 14-33:oE4D9C5o
31 14-33:oE3D9C6o
32 15-32:oE2D8C6o
33..35 15-32:oE2D3oB4oD2C3o
36 14-32:oH4G2o5H3G3o
37 15-20:o6 26-31:o6
"""
TUCK['legs_N_L'] = """
33 15-32:oE2D3oB4oD2C3o
34 15-32:oH3G2oB4oD2C3o
35 15-32:o7B4oD2C3o
36 21-32:o5H3G3o
37 26-31:o6
"""
TUCK['legs_N_R'] = """
33 15-32:oE2D3oB4oD2C3o
34 15-32:oE2D3oB4oH2G3o
35 15-32:oE2D3oB4o7
36 14-25:oH4G2o5
37 15-20:o6
"""
TUCK['tail_N'] = """
26 22-24:o3
27 21-24:oE2o
28..33 21-25:oEDCo
34 22-24:oDo
35 23-23:o
"""
CROW['head_P'] = """
8 14-17:o4
9 13-19:oc2b2o2
10 13-21:c3bebqo2
11 14-22:b4aq2po
12 18-21:o4
"""
HOLLOW['hand_W2'] = """
128 42-47:oqt2so
129 42-48:oqtqtso
130 41-48:oqtqt2so
131 41-49:oqtqtqtso
132 40-50:otoqtototso
133 40-50:ototo2to2to
134 41-50:oto2qtotso
135 41-49:oto2to2to
136 41-49:oto2so2to
137 41-49:oso5so
138 42-42:o 45-45:o 48-48:o
"""
HOLLOW['head_house_NE'] = """
12 35-38:o4
13 35-40:oj2io2
14 35-41:oj3i2o
15 36-43:oj3i2o2
16 37-44:oj4i2o
17 38-45:oj4i2o 47-60:o14
18 38-63:o2j4i2omn9m4o3
19 39-65:oj3i3o2m2n9m5o2
20 39-66:o2mojiojiomn6ln5m4o
21 37-67:o2m4ln5kmn6lm7xmo
22 36-68:omn2m3lmn5kmn6lm6xzmo
23 35-69:omln4m2lmn5kmn5mlm4xz2xmo
24 34-69:omn2ln5mln5mkmn6lm3xz3xo
25 33-70:omn3ln5mln6mkmn6lm2xz3xmo
26 32-70:omn4ln5mln6mkmn5mlmxz5mo
27 31-71:omn4ln6mln6mkmn5mlmxz5xmo
28 30-71:om2n4ln6mln6mkm2n3m2lm3x5mo
29 30-71:om2n4ln5m2ln5m2km7km4l5o
30 30-71:om2n5ln5m2ln4m3km7km3l5o
31 30-71:om3n4ln4m3kn3m4km6lkm2l6o
32 30-70:om3n3mln3m4km7km5l2kl7o
33 30-70:om4n2m2km6km7km4l8k2lo
34 30-70:om8km6km6lkm3l5kxz2xz2o
35 30-69:olm7km6km5l2km2l4kxz2xlxzo
36 30-68:olm7km5lkm4l3kl5kxz3x2ko
37 30-67:ol2m7km4lkm2l5kl4kxzx2k3o
38 31-66:ol3m5km2l3kl7kl5k6o
39 31-65:ol4m4lkl4kl6kl4k7o
40 31-64:ol9kl4kl5k2l2k7o2
41 32-62:ol8k2l3kl4k11o
42 33-61:ol6k4l2k15o
43 34-60:ok2l5k17o2
44 35-58:ok3l3k15o2
45 36-56:o3k16o2
46 39-54:o16
"""
