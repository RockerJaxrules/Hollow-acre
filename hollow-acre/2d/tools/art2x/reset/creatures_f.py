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
    'k': '#451a16', 'l': '#6d2f1b', 'm': '#8c4823', 'n': '#ae6934',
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
HOLLOW_CLAW = (-27, -66, 34, (255, 158, 92), 1)
# HOLLOW_BODY: the candle running down the front of it, for when it is close: the chest, then each hand. HOLLOW_NEAR: metres from you, the
# strength of those pools and of the claw's: nothing at its stand-off, where there is only the ember, the whole of it at arm's length
HOLLOW_BODY = {'S': ((0, -84, 38, (255, 158, 92), .85), (-29, -42, 24, (255, 158, 92), 1), (29, -42, 24, (255, 158, 92), .85)),
               'E': ((3, -84, 32, (255, 158, 92), .8), (4, -42, 26, (255, 158, 92), 1)), 'W': ((-3, -84, 32, (255, 158, 92), .8), (-4, -42, 26, (255, 158, 92), 1))}
HOLLOW_NEAR = ((1.5, 1), (3, .72), (5.5, .22), (9, 0))
HOLLOW_HEAT = ((1.5, 1.3, (1, 1, 1)), (3, 1.12, (1, .96, .86)), (5.5, .72, (.9, .6, .34)), (9, .42, (.62, .32, .14)))
HOLLOW_STOOP = {'S': (-3, 9), 'N': (1, 0), 'E': (7, 1), 'W': (-7, 1)}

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
20 39-68:on4k2n3m4lkm4l6k3o
21 38-69:on5ln4m3lkm5l7k3o
22 38-70:on4ln4m4lkm5l7k4o
23 37-71:on4ln4m5lkm5l2kl5k4o
24 37-71:on4ln3m6lkm5l2kl5k4o
25 36-72:on4ln4m5lkm6l8k5o
26 36-73:on3mln3m6lkm6l8kyk4o
27 35-73:omn3ln3m7lkm6l8kyxk3o
28 35-73:omn3ln2m8lkm5kykl6kzyk3o
29 35-73:om2n2lm5km4lkm5kzykl5k2zyxko
30 36-73:om3lm4k2m4lkm5kz2ykl5kz2yko
31 37-72:om2lm4km5lkm5kz3ykl5kzyo
32 37-72:om2lm10lkm4lkz4ykl4ky2o
33 36-72:om3lm9l2km3l2kz5ykl3k2xo
34 36-72:olm2lm8l3km3l2kz6ykl2k3o
35 37-71:olm2lm7l3km2l2kyz6yxk4o
36 37-70:olmlm6l4k2ml3kx2y3zy2k4o
37 38-69:ol3m4l4k3ml3kx7kl2ko
38 39-68:ol3m3l4k3l13k2o
39 40-68:ol8k5lkzkl8k2o
40 41-68:ol8k4lkz2k3l3k4o
41 42-68:o2l6k4lkz3yk2lk2y2xo
42 44-67:o2l3k5lkyz3y7o
43 46-66:o2k5l4kxy3x4o
44 48-65:o18
"""
HOLLOW['head_W'] = """
15 33-48:o16
16 31-51:o2n5lm3k2m3l2o3
17 30-53:o2n5ln3km4l3kl2o2
18 29-54:on6ln3mkm4lkm2l3ko
19 28-55:on6ln4lkm5l2kml3ko
20 27-56:on7ln4lkn2m4l2k2l3ko
21 26-57:on7mn4m2lkn2m4l2kl4ko
22 25-57:on7m2n4m2lkn3m3l3kl3ko
23..24 24-58:on2mn5m2n3m3lkn3m5l2kl2k2o
25 23-59:on3mn4mln4m4lkn3m4l3kl2k2o
26 22-59:on3kykn3mln3m5lkn3m4l3kl2k2o
27 22-60:on2kxykn2m2ln3m5lkn3m5l3kl2k2o
28 22-60:on2kyzkm3lm2kykm4lkn2m6l3kl2k2o
29 22-60:onxyzk2m5kyzkm4lkm8l3kl2k2o
30 22-59:omyz2km4lkyz2km4lkm6k2l3kl2ko
31 23-58:oyzkm5kyz3km4lkm7l4kl2o
32 23-58:oy2km4kyz4km4lkm6l5kl2o
33 23-59:oxkm4kyz5km4lkm6l5kl2ko
34 23-59:olm4kyz6klm3lkm5l6k4o
35 24-58:om3kxyz6yklm2lkm4l6k4o
36 25-58:om2kxy2zy3x2kl4k2l8k4o2
37 26-57:omlkx8kl4k3l8k3o
38 27-56:oklm8l4k4l7k3o
39 27-55:okl2m5l2kzklk4l7k2o
40 27-54:ok4l3k3z2klk4l6k2o
41 27-53:oxy2k2lk2yz3klk2l8o2
42 28-51:oy7z3yklk2l6o2
43 29-49:ox4y3xkl4k5o2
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
44..49 45-49:ovu2o
50..58 45-49:owvuo
59 45-49:ov2uo
60 45-50:owvuvo
61..70 45-50:owvu2o
"""
HOLLOW['neck_E'] = """
42..50 50-54:owvuo
51 50-54:ov2uo
52..60 49-53:owvuo
61..70 48-53:owvu2o
"""
HOLLOW['neck_W'] = """
42..50 41-45:owvuo
51 41-45:ov2uo
52..60 42-46:owvuo
61..70 42-47:owvu2o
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
92 29-36:odc2b2a2
93 28-36:od2c2b2ao
94..95 28-35:odc2b2ao
96 27-35:od2c2b2ao
97 27-34:odc2b2ao
98 26-34:od2c2b2ao
99 26-33:odc2b2ao
100 25-33:od2c2b2ao
101..102 25-33:odc2b3ao
103 25-33:oa2c3bao
104 25-34:odca2b2ao2
105 25-33:odc2abao2
106..109 25-32:odc2bao2
110..115 24-31:odc2bao2
116..117 24-30:odcbao2
118..120 24-29:odcbao
121..122 23-29:od2cbao
123..124 22-29:od2c2bao
125 22-30:od2c2b2ao
126 21-30:odcoc2obao
127 22-23:o2 25-26:o2 28-29:o2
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
92..94 59-67:adc2b2a2o
95 60-67:adc2b2ao
96 60-68:odc2b2a2o
97 61-68:odc2b2ao
98 61-69:odc2b2a2o
99 62-69:odc2b2ao
100 61-70:o2dc2b2a2o
101..102 62-70:o2dc2b2ao
103..104 63-71:odc2b2a2o
105..107 63-72:odc2b3a2o
108 63-72:obcb2a4o
109 63-71:ocb3a3o
110..113 64-71:ocb2a3o
114..122 65-71:ocb2a2o
123..124 65-72:ocb3a2o
125..126 65-73:oc2b3a2o
127 65-74:ocbob2oa2o
128 66-67:o2 69-70:o2 72-73:o2
"""
HOLLOW['hand_L'] = """
125 23-28:otqtso
126 22-28:oq2t2so
127 22-29:oqtqt2so
128 21-30:oqtqtqt2so
129 21-31:oqtqtqtqtso
130 20-32:oqtoqtqtoqtso
131 20-32:oqoqtoqtoqsto
132 19-32:oqtoqtoqtoqoto
133 19-21:oqo 23-32:oqo2qto2to
134 18-21:oqto 23-25:oqo 27-32:oqo2to
135 18-20:oto 22-25:oqto 27-32:oqo2so
136 18-20:oto 22-24:oto 27-29:oto 31-31:o
137 18-20:oso 22-24:oto 27-29:oto
138 19-21:oso 23-25:oso 27-29:oso
139 20-20:o 23-25:oso 27-29:oso
140 24-24:o 28-28:o
"""
HOLLOW['hand_R'] = """
125 68-73:otqtso
126 68-74:oqt2s2o
127 67-74:oqtqt2so
128 66-75:oqt2qtqtso
129 65-76:oqtqtqtqtqso
130 64-77:oqtoqtqtoqtoso
131 64-78:oqtoqtoqtoqtoso
132 64-78:oqo2qtoqtoqtoso
133 64-78:oto2qto2qo3qto
134 64-69:oto2qo 71-73:oqo 75-78:o2to
135 64-69:oso2qo 71-74:oqto 76-78:oto
136 65-65:o 67-69:oto 72-74:oto 76-78:oto
137 67-69:oto 72-74:oto 76-78:oso
138 67-69:oso 71-73:oso 75-77:oso
139 67-69:oso 71-73:oso 76-76:o
140 68-68:o 72-72:o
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
128 48-52:oqtso
129 48-53:oqt2so
130 47-53:oqtqtso
131 47-54:oqtqt2so
132 46-54:oqtoqtoso
133 46-54:oqo2qo2to
134 46-48:oto 50-54:oqoto
135 46-48:oto 50-54:oqoso
136 46-48:oso 50-52:oto 54-54:o
137 47-49:oso 51-53:oto
138 48-48:o 51-53:oso
139 52-52:o
"""
HOLLOW['hand_W'] = """
128 43-47:oqtso
129 42-47:oqt2so
130 42-48:oqtqtso
131 41-48:oqtqt2so
132 41-49:oqtoqtoso
133 41-49:oto2qo2to
134 41-45:otoqo 47-49:oto
135 41-45:osoqo 47-49:oto
136 41-41:o 43-45:oto 47-49:oso
137 42-44:oto 46-48:oso
138 42-44:oso 47-47:o
139 43-43:o
"""

# two thin sticks
HOLLOW['leg_L'] = """
132..147 41-44:owvo
148 40-44:ow2vo
149 40-44:ov2uo
150..169 40-43:owvo
170 39-43:ow2vo
171 39-43:ov2uo
172 40-42:o3
"""
HOLLOW['leg_R'] = """
132..153 51-54:owvo
154 51-55:owv2o
155 51-55:ov2uo
156..169 52-55:owvo
170 52-56:owv2o
171 52-56:ov2uo
172 53-55:o3
"""
HOLLOW['leg_E'] = """
134..149 46-49:owvo
150 46-50:owv2o
151 46-50:ov2uo
152..168 46-49:owvo
169 46-55:ow2vo6
170 46-56:ovw4v3uo
171 46-55:ov2u6o
172 47-54:o8
"""
HOLLOW['leg_W'] = """
134..149 46-49:owvo
150 45-49:ow2vo
151 45-49:ov2uo
152..168 45-48:owvo
169 39-48:o6wv2o
170 38-48:ow4v3u2o
171 39-48:ov3u5o
172 40-47:o8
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
138..140 49-53:owvuo
141 48-54:ow2v2uo
142 48-54:owvuvuo
143 49-54:ov2u2o
144..170 50-54:owvuo
171..172 49-54:ow2vuo
173 49-54:ov2u2o
174 50-53:o4
"""
HOLLOW['stepfar_S'] = """
130..142 37-40:ovuo
143..147 36-39:ovuo
148 35-39:ov2uo
149..158 35-38:ovuo
159..160 34-38:ov2uo
161 35-37:o3
"""
HOLLOW['steparm_L'] = """
75 36-40:o5
76 34-40:o2d2c2b
77 33-40:od2c4b
78 32-40:od2c4b2
79 31-40:od2c5b2
80 30-40:od2c5b3
81 29-40:od2c5b3a
82 28-40:od2c6b3a
83 27-41:od2c6b4ao
84 26-41:od2c7b4ao
85 25-41:od2c7b4a2o
86 23-41:o2d2c7b5a2o
87 21-40:o2d3c7b5a2o
88 19-39:o2d10c3b4ao
89 17-38:o2d3a9dc2b3ao
90 15-37:o2d2a13c2b2ao
91 14-36:od2a15cb2ao
92 13-36:od2a17cbao
93..94 12-35:oda19cbo
95..97 11-34:oda19cbo
98 12-34:oda18cbo
99 12-33:oca17cbo
100 13-33:oca16cbo
101 14-32:oc2a12cb2o
102 15-31:oc3a7c2b3o
103 17-30:o2c5b5o2
104 19-28:o10
"""

# the step away
HOLLOW['stepleg_N'] = """
128..143 39-43:owvuo
144 38-43:ow2vuo
145 37-43:ow2v2uo
146 37-43:owvuvuo
147 37-42:ov2u2o
148..169 37-41:owvuo
170..171 36-41:ow2vuo
172 36-41:ov2u2o
173 37-40:o4
"""
HOLLOW['stepfar_N'] = """
136..146 54-57:ovuo
147 54-58:ov2uo
148..158 55-58:ovuo
159..160 55-59:ov2uo
161 56-58:o3
"""

# the step side on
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
160 33-37:ov2uo
161 33-38:ov2uo2
162 34-40:ov3uo2
163 35-42:o2v3uo2
164 37-43:o2v3uo
165 39-43:o5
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
9 9-20:o6c2b2o2
10 4-21:o5b2c5bebqo2
11 2-22:o2b8c2b4aq2po
12 1-21:ob2a3b7a5o3
13 2-18:o5a9o3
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
10 9-15:c2b4a
11 8-17:oc3b4ao
12..13 8-17:ocd2cb3ao
14 8-16:ocd2cb2ao
15 8-16:oc2dcb2ao
16 9-16:ocdcb2ao
17 9-16:ocbob2ao
18 9-15:ocbobao
19 9-14:obo2bo
20 10-10:o 13-13:o
"""
CROW['farwing_down'] = """
12..15 14-17:a3o
16..17 14-16:a2o
18 14-15:o2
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
            'R': '#7d2a2c', 'r': '#bb453b', 't': '#e6b84e', 'w': '#fffaf0', 'k': '#8a5524', 'm': '#2c2226', 'f': '#b7862f', 'n': '#5b5661', 'g': '#56783a', 'y': '#93ae50'}
# his collar and tag after dark, drawn over the same pixels: the moon turns red to maroon and brass to grey, and a dark red mark at his throat
# could be taken for a wound. So at night it is a strap of tan leather, and the brass is bright
TUCK_NIGHT = {'r': '#d08a4a', 'R': '#8f5c36', 't': '#ffd45e'}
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
29 8-33:oD4C13D4Ht2o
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
25 17-30:or5t2R5o
26 16-31:oE3D2Ht2HD3C2o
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
23 16-31:or6t2R6o
24 15-32:oE3D3Ht2HD3C3o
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
27 12-35:oC3BoCHow2m2w2oHCoC2B2o
28 13-34:oC2BoComw2m2w2moCoCB2o
29 14-33:o4Com2wm2wm2oCo4
30 18-29:omwm6wmo
31 18-29:oGwG6wGo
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
3 13-16:o4
4 11-17:o2cb3o
5 9-18:o2qceb4o
6 8-18:opq2b5ao
7 9-18:o4b4ao
8 13-18:ob3ao
9 12-19:ocb4ao
10 11-19:c2b5ao
11 11-19:cb5a2o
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
128..133 47-50:owvo
134..140 48-51:owvo
141..145 49-52:owvo
146 48-52:o2wvo
147 47-52:ow3vo
148 45-52:o2w2v3o
149 44-52:ow3v3uo
150 42-51:o2w3v2uo2
151 41-49:ow3v2uo2
152 40-47:ow3v2uo
153 38-46:o2w3v2uo
154 37-45:ow3v2uo2
155 36-43:ow3v2uo
156 35-42:ow2v2uo2
157 35-40:owv2uo
158..160 35-39:owvuo
161..162 36-40:owvuo
163 36-41:owv2uo
164 37-41:o2vuo
165 39-40:o2
"""
HOLLOW['walk6_E'] = """
128..129 48-51:owvo
130..131 49-52:owvo
132..133 50-53:owvo
134..135 51-54:owvo
136..137 52-55:owvo
138..139 53-56:owvo
140..141 54-57:owvo
142 54-58:ow2vo
143 55-59:ow2vo
144 55-60:ov2u2o
145 55-59:ov2uo
146..149 56-59:owvo
150..153 55-58:owvo
154..157 54-57:owvo
158..160 53-56:owvo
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
125 23-28:otqtso
126 22-28:oq2t2so
127 22-29:oqtqt2so
128 21-30:oqtqtqt2so
129 21-31:oqtqtqtqtso
130 20-32:oqtoqtqtoqtso
131 20-32:oqoqtoqtoqsto
132 19-32:oqtoqtoqtoqoto
133 19-21:oqo 23-32:oqo2qto2to
134 18-21:oqto 23-25:oqo 27-32:oso2to
135 18-20:oto 22-25:oqto 28-32:o3so
136 18-20:oto 22-24:oto 30-30:o
137 18-20:oso 22-24:oto
138 19-21:oso 23-25:oso
139 20-20:o 24-24:o
"""
HOLLOW['hand_E2'] = """
128 48-52:oqtso
129 48-53:oqt2so
130 47-53:oqtqtso
131 47-54:oqtqt2so
132 46-54:oqtoqtoso
133 46-54:oqo2qo2to
134 46-48:oto 50-54:osoto
135 46-48:oto 51-54:o2so
136 46-48:oso 53-53:o
137 47-49:oso
138 48-48:o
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
25 16-31:or8R6o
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
25 23-24:o2
26 22-26:oEDo2 35-36:o2
27 22-28:oE2D2o2 34-37:oEDo
28 22-30:oE3D3o2 33-37:oE2Do
29 23-37:oE3D4o2E2D2o
30 24-36:o2E3D4ED2o
31 26-35:o2E5Do2
32 28-33:o6
"""
CROW['head_P'] = """
8 14-17:o4
9 13-19:oc2b2o2
10 13-21:c3bebqo2
11 14-22:b4aq2po
12 18-21:o4
"""
HOLLOW['hand_W2'] = """
128 43-47:oqtso
129 42-47:oqt2so
130 42-48:oqtqtso
131 41-48:oqtqt2so
132 41-49:oqtoqtoso
133 41-49:oto2qo2to
134 41-45:otoso 47-49:oto
135 41-44:oso2 47-49:oto
136 42-42:o 47-49:oso
137 46-48:oso
138 47-47:o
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
HOLLOW['claw_palm'] = """
93 17-24:o8
94 16-25:oq5t3o
95 15-26:oq7t3o
96 14-27:oq8t4o
97 14-27:oq9t2so
98..99 14-27:oq2tq4tqt2so
100 14-27:oq2tq4sqt2so
101..102 14-27:oq2sq3tsqt2so
103 15-26:oqsq3tsqtso
104 16-25:oq4tqtso
105 17-24:o8
"""
HOLLOW['claw_little'] = """
95 11-14:o4
96 10-15:oq4t
97 9-15:oq3t2o
98 8-13:oq2t2o
99 7-12:oq2to2
100 6-11:oq2t2o
101 5-10:oq2tso
102 5-9:oq2to
103 4-8:oq2to
104 4-7:oqto
105 3-6:oqto
106..107 3-5:oqo
108 3-4:o2
"""
HOLLOW['claw_thumb'] = """
95 27-30:o4
96 26-31:q2t2so
97 26-32:tq2t2so
98 28-33:oq2tso
99 29-33:oq2to
100 30-34:oq2to
101 30-35:oq2t2o
102 31-36:oq2tso
103 33-36:oqto
104 34-37:oqto
105 35-37:oqo
106 36-37:o2
"""
HOLLOW['claw_ring'] = """
101..102 13-17:oq2to
103..104 12-16:oq2to
105 11-16:oq2t2o
106 11-16:oq2tso
107..108 10-15:oq2to2
109..110 9-13:oq2to
111..112 8-12:oq2to
113 7-12:oq2t2o
114 7-12:oq2to2
115 6-10:o2qto
116..117 6-9:oqto
118 6-8:oqo
119 5-7:oqo
120 5-6:o2
"""
HOLLOW['claw_index'] = """
102..103 23-27:oq2to
104..105 24-28:oq2to
106 24-29:oq2t2o
107 25-30:oq2tso
108 25-29:oq2to
109..110 26-30:oq2to
111..113 27-31:oq2to
114 27-32:oq2t2o
115 28-33:oq2tso
116..117 29-32:oqto
118..119 30-33:oqto
120..121 31-33:oqo
122 32-33:o2
"""
HOLLOW['claw_middle'] = """
103..109 18-22:oq2to
110 17-22:oq2t2o
111 17-22:oq2tso
112..118 17-21:oq2to
119 17-22:oq2t2o
120 17-22:oq2tso
121..123 18-21:oqto
124..125 18-20:oqo
126 19-19:o
"""
TUCK['liecollar_E'] = """
25 25-26:o2
26 24-26:Cr2
27 23-25:Cr2
28..31 22-24:Cr2
32..33 22-24:CR2
34 22-24:Ct2
35 23-24:t2
"""
CROW['crouch'] = """
9 16-19:o4
10 10-21:o6cb3o2
11 6-22:o4c2d2c2b2ebqo2
12 4-23:o2b2c2d2c2b5aq2po
13 3-22:ob13a3o3
14 3-19:oa2ba12o
15 4-19:o16
16 11-11:o 15-15:o
17 10-11:o2 14-15:o2
"""
CROW['legs_push'] = """
15..16 12-12:o 14-14:o
17 11-12:o2 14-15:o2
"""
CROW['wing_half'] = """
3 6-9:o4
4 5-11:ocd2co2
5 5-13:ocbcd2co2
6 6-15:ob3c2d2o2
7 6-16:ocb4c2d2o
8 7-16:o2b5cbo
9 9-16:ob6a
10 10-15:ob4a
"""
HOLLOW['legfar_E'] = """
126..153 50-51:uo
154 50-52:u2o
155 50-52:vuo
156..165 50-51:uo
166 50-56:u2o5
167 50-57:v5u2o
168 50-57:u7o
169 50-57:o8
"""
HOLLOW['legfar_W'] = """
126..149 44-45:ou
150..151 43-45:ovu
152..153 43-44:ou
154 42-44:ovu
155 42-44:ou2
156..165 43-44:ou
166 38-44:o5u2
167 37-44:ov6u
168 37-44:ou7
169 37-44:o8
"""
HOLLOW['steparm_L7'] = """
75 36-40:o5
76 34-40:o2d2c2b
77 33-40:od2c4b
78 32-40:od2c4b2
79 31-40:od2c5b2
80 30-40:od2c5b3
81 29-40:od2c5b3a
82 28-40:od2c6b3a
83 27-41:od2c6b4ao
84 25-41:o2d2c6b5ao
85 23-41:o2d5c6b4ao
86 21-40:o2d3a3d4c3b3ao
87 20-39:od2a9d2c2b2ao
88 19-38:oda13dcb2o
89..91 18-37:oda15cbo
92 18-37:oca15cbo
93 18-36:oca14cbo
94 19-36:oca12c2bo
95 20-35:oc2a9c2bo
96 21-34:o2c10o2
97 23-32:o10
"""
HOLLOW['claw7_palm'] = """
88 22-27:o6
89 21-28:oq4t2o
90 20-29:oq5t3o
91 20-29:oq6t2o
92..93 20-29:oq2tq2tqto
94 20-29:oq2sq2sqso
95 21-28:oqsqtsqo
96 22-27:o6
"""
HOLLOW['claw7_little'] = """
89 18-20:o3
90 16-20:o2q2t
91 15-20:oq2t2o
92 14-19:oq2to2
93 13-17:oqto2
94 12-15:oqto
95 12-14:oqo
96 11-14:oqto
97..98 11-13:oqo
99 12-12:o
"""
HOLLOW['claw7_thumb'] = """
89 29-31:o3
90 28-33:q3to2
91 28-34:tq3tso
92 29-35:o2q2tso
93 31-35:o2qto
94 33-36:oqto
95..96 34-36:oqo
97 35-35:o
"""
HOLLOW['claw7_ring'] = """
94 19-22:oq2o
95 19-22:oqto
96 18-22:oq2to
97 18-21:oqto
98 17-21:oq2to
99 17-20:oqto
100 16-20:oq2to
101 16-19:oqto
102 15-19:oq2to
103 15-18:oqto
104..105 14-17:oqto
106 14-16:oqo
107 13-15:oqo
108 13-14:o2
"""
HOLLOW['claw7_middle'] = """
95..103 22-25:oqto
104 22-25:oqso
105..107 22-25:oqto
108..110 22-24:oqo
111 23-23:o
"""
HOLLOW['claw7_index'] = """
94 26-29:oq2o
95 26-29:oqto
96..97 27-30:oqto
98..99 28-31:oqto
100..101 29-32:oqto
102..103 30-33:oqto
104 31-34:oqso
105 31-34:oqto
106..107 32-35:oqto
108..109 33-35:oqo
110 34-34:o
"""
HOLLOW['steparm_L1'] = """
75 36-40:o5
76 34-40:o2d2c2b
77 33-40:od2c4b
78 32-40:od2c4b2
79 31-40:od2c5b2
80 30-40:od2c6b2
81 29-40:od2c6b3
82 28-40:od2c7b3
83 27-41:od2c8b3o
84 26-41:od2c8b3ao
85 25-41:od2c9b3ao
86 24-41:od2c9b4ao
87 23-41:od2c9b5ao
88 22-41:od2c10b5ao
89 21-41:od2c11b4a2o
90 19-41:o2d2c12b4a2o
91 17-40:o2d7c9b4ao
92 15-40:o2d11c7b4ao
93 13-40:o2d4a7d5c3b5ao
94 12-39:od4a13d3cb4ao
95 11-39:od3a17d2cb3ao
96 10-39:od2a21dcb2ao
97 10-38:oda23dcbo
98 9-38:od2a24cbo
99..102 9-38:oda25cbo
103 9-38:oca25cbo
104..105 10-37:oca23cbo
106 11-37:oca21c2bo
107 12-36:oc2a18c2bo
108 13-35:oc3a14c3bo
109 15-34:o2c6a4c5bo2
110 17-32:o3c9b2o2
111 20-29:o10
"""
HOLLOW['claw1_palm'] = """
98 17-24:o8
99 15-26:o2q6t2o2
100 14-27:oq9t3o
101 13-28:oq11t3o
102 13-29:oq12t3o
103 12-29:oq13t2so
104..105 12-29:oq4tq5tq2t2so
106 12-29:oq3tsq5tq2t2so
107..108 12-29:oq3tsq4tsq2t2so
109 12-29:oq3tsq4tsq2ts2o
110 12-29:oq2t2sq4tsqt2s2o
111 13-28:oqt2sq3t2sqt2so
112 14-27:oqtsq3t2sqtso
113 15-26:o12
"""
HOLLOW['claw1_little'] = """
101 11-15:o5
102 9-15:o2q5
103 8-15:oq5t2
104 7-15:oq4t4
105 6-15:oq3t2so3
106 5-12:oq3t2so
107 4-11:oq3tso2
108 4-9:oq2tso
109 3-8:oq2tso
110 3-7:oq2to
111 2-7:oq2tso
112..113 2-6:oq2to
114 2-5:oqto
115 1-5:oq2to
116..117 1-4:oqto
118..119 1-3:oqo
120 2-2:o
"""
HOLLOW['claw1_thumb'] = """
101 27-30:o4
102 27-32:q4o2
103 27-34:q6to
104 27-35:tq5t2o
105 27-36:t2q5tso
106 29-37:o2q4tso
107 31-38:oq3t2so
108 32-38:oq3tso
109 33-39:oq2t2so
110 34-39:oq2tso
111 34-40:oq3tso
112 35-40:oq2tso
113 36-40:oq2to
114 36-41:oq2tso
115 37-41:oq2to
116..117 38-41:oqto
118..119 39-41:oqo
120 40-40:o
"""
HOLLOW['claw1_ring'] = """
108..110 12-17:oq3to
111..113 11-16:oq3to
114 10-15:oq3to
115..116 10-16:oq3tso
117 9-16:oq3t2so
118 9-15:oq3tso
119 9-15:oq2tso2
120..121 8-13:oq3to
122 8-12:oq2to
123 7-12:oq3to
124..125 7-11:oq2to
126 6-11:oq3to
127 6-11:oq2tso
128 6-10:oq2to
129..130 5-9:oq2to
131 5-8:oqto
132 4-8:oq2to
133..134 4-7:oqto
135 4-6:oqo
136..137 3-5:oqo
138 4-4:o
"""
HOLLOW['claw1_middle'] = """
110..119 18-23:oq3to
120..121 17-23:oq3tso
122 17-23:oq2t2so
123..131 17-22:oq3to
132 17-21:oq2to
133..134 17-22:oq2tso
135..140 18-21:oqto
141..143 18-20:oqo
144 19-19:o
"""
HOLLOW['claw1_index'] = """
109..111 25-30:oq3to
112..114 26-31:oq3to
115 27-32:oq3to
116..117 27-33:oq3tso
118 28-34:oq2t2so
119 28-34:oq3tso
120..121 29-34:oq3to
122 30-34:oq2to
123..124 30-35:oq3to
125 31-35:oq2to
126 31-36:oq3to
127..128 32-36:oq2to
129 32-37:oq2tso
130..131 33-38:oq2tso
132..133 34-37:oqto
134 34-38:oq2to
135..136 35-38:oqto
137..138 36-38:oqo
139 37-37:o
"""
TUCK['tailmid_N'] = """
25 23-24:o2
26..27 22-25:oEDo
28 21-25:oE2Do
29 21-25:oED2o
30 21-25:oEDCo
31 22-25:oDCo
32 22-24:oDo
33 23-23:o
"""
TUCK['tailleft_N'] = """
25 22-23:o2
26 10-11:o2 20-24:o2EDo
27 9-12:oE2o 18-24:o2E2D2o
28 9-13:oE3o 16-24:o2E3D3o
29 9-23:oE4o2E4D3o
30 10-22:oE7D3o2
31 11-20:o2D6o2
32 13-18:o6
"""
TUCK['sitneck_S'] = """
20 18-19:o2 28-29:o2
"""
TUCK['stretch_E'] = """
29 14-14:o
30..31 8-13:oD2C2o 25-31:oD3C2o
"""
TUCK['lie_S'] = """
20 22-33:o12
21 18-36:o4E11Do3
22 16-38:o2E14D5o2
23 14-39:o2E14C2D7o
24 14-40:DE8D6C2E4D5o
25 14-41:D14C2E6D4Co
26 14-42:D13C2E6D5C2o
27 14-42:D13CDE5D6C2o
28 14-42:D13CD2E2D8C2o
29 14-42:D13CD12C2o
30 14-42:D12C2D11C3o
31 14-42:D12C3D10C3o
32 14-42:D10C5D9C4o
33 14-42:D9C4D5o8C2o
34 14-42:D9C3BoCD2oE6D2o3
35 14-42:D9C2BoH3oE2D6C3o
36 14-41:D9CB2oH3GoD3C5o2
37 15-39:o25
"""
TUCK['headlie_S'] = """
23 20-27:o8
24 18-29:o2E5D3o2
25 16-31:o3E5D5o3
26 15-32:oC2oE6D4oCBo
27 14-33:oC3oEH3D2H3DoC2Bo
28 13-34:oC4oD10oC3Bo
29 13-34:oC4oDo3D2o3DoC3Bo
30 13-34:oC4oD2CH4CD2oC3Bo
31 13-34:oC4oCGHo4HGCoC3Bo
32 13-34:oC4oCGH2o2H2GCoC3Bo
33 13-34:oC3Bo2G3o2G3o2C2B2o
34 14-33:oCB2o13B2o
35 15-32:o4H4o2H3Go4
36 18-29:oH3Go2H2G2o
37 19-22:o4 25-28:o4
"""
TUCK['awake_S'] = """
15 19-28:o3D4o3
16 19-28:Dw2oD2ow2D
"""
TUCK['eat_E'] = """
17 27-32:o6
18 24-34:E6D3o2
19 24-36:E5D6o2
20 24-38:E3D10o2
21 24-39:E2D8E4Do
22 24-40:D6o4E3D3o
23 24-41:D5oC4oED5o
24 24-42:D5oC4BoD2H2D2o
25 24-43:D5oC4BoD2o2D2Co
26 25-43:D4oC4BoD4CH2o
27 25-43:D4oC3B2oCD2CH3o
28 25-43:D4CoC2B2oC2DH3Go
29 25-43:D3CBo6C2GH3Go
30 25-43:D2C2r4R2o3GH3Go
31 26-34:C3r3R2o 36-42:o2GH2Go
32 29-33:ot2o2 37-42:oGHG2o
33 29-32:ot2o 38-41:o4
34 30-31:o2
"""
TUCK['bowl_back'] = """
30 36-44:o9
31 34-46:o2B9o2
32 33-47:oIB2f7B2Io
"""
TUCK['bowl_front'] = """
32 33-34:oI 46-47:Io
33 33-47:oI13o
34..35 34-46:oGwG5n4o
36 35-45:oG4n5o
37 36-44:o9
"""
TUCK['liecollar_S'] = """
24 24-27:r3C
25..26 27-29:r2C
27 28-30:r2C
28..30 29-31:r2C
31..32 29-31:R2C
33 29-31:t2C
34 29-30:t2
"""
TUCK['forelie_S'] = """
29 10-24:oED11Co
30 10-24:or8R5o
31 10-24:or5t2R6o
32 10-24:oE2D2Ht2HD3C2o
33..34 10-24:oED2H6D2C2o
35 10-24:oEDoGH4GoDC2o
36 9-25:oH3Go7H3Go
37 10-13:o4 21-24:o4
"""
TUCK['lean_S'] = """
21 37-38:Co
22 20-22:o3 34-38:C4o
23 20-38:oD13C4o
24 20-38:or10R7o
25 19-38:o2r6t2r2R7o
26 17-38:o2E2D5Ht2HD3C5o
27 15-38:o2E4D4H6D3C4o
28 14-38:oE6D4H6D3C4o
29 13-38:oE7D4H5D3C5o
30 12-38:oE6CE2D3oB3oD3C5o
31 11-38:oE6C2E2D3oB3oD3CBC3o
32 10-38:oE6DCoED3oB3oD3CoBC3o
33 9-38:oDE4D2C2oED3oB3oD3CoBC3o
34 9-38:oD5C2o2ED2oB3oD2C2oBC5o
35 8-38:oH6Go3ED2o5D2Co2BH3G2o
36 9-23:o9H4Go 25-38:oH4Go8
37 18-22:o5 26-30:o5
"""
TUCK['headlean_S'] = """
10 27-34:o8
11 25-37:o2E5D3o3
12 23-38:o2E7D4oCo
13 20-38:o3EH3E4D5oCo
14 19-38:oC2oE7D6oCo
15 19-38:oC2oDo3D3H3D3oCo
16 18-38:oC3oD13oCo
17 18-38:oC3oD2H4D2o3D2oCo
18 17-38:oC4oDH2I2H3D5oCo
19 17-38:oC4oDHo4H2GD4oBo
20 17-38:oC4oCH2o2H3GCD3oBo
21 17-38:oC3BoCGHo2H2G2C2D2o3
22 18-36:oC2Bo2G3HG3C3o3
23 19-21:o3 23-34:o12
"""
TUCK['bowl_empty'] = """
30 36-44:o9
31 34-46:o2B9o2
32 33-47:oIB4n3B4Io
"""
TUCK['growldog_E'] = """
12 1-2:o2
13 0-4:oE2o2
14 0-6:oDE3o2
15 1-8:o2DE3o2
16 3-10:oD2E3o2
17 4-27:o2D2E3o7C8Do
18 6-28:o2DE15D4o
19 7-29:o2DE13D6o
20 9-30:oDE13D5o2
21 9-32:oD2E3D3E5D4Cr2D3
22 9-32:oD6CD2E2D6Cr2D3
23 8-32:oD7C2D9Cr2D3
24 8-32:oCD6C2D9Cr2D3
25..26 8-32:oCD6C3D8Cr2C2D
27 8-33:oCD5C5D7CR2C4
28 8-33:oD6C7D5CR2C3o
29 8-33:oD5CoB3o3C2D4Ct2Ho2
30 7-18:oD4C2oB3o 22-32:oC2D4t2Ho
31 6-17:oD3C2o3B2o 22-32:oB3CD3H2o
32 5-11:oD2Co3 14-17:oB2o 22-32:oB3o2D3Co
33..34 5-8:oDCo 14-17:oB2o 22-26:oB3o 28-33:oD3Co
35 5-9:oD2o2 14-17:oB2o 22-26:oB3o 29-34:oD3Co
36 5-10:oH3Go 14-18:oG3o 22-27:oG4o 29-35:oH4Go
37 6-9:o4 15-17:o3 23-26:o4 30-34:o5
"""
TUCK['growlhead_E'] = """
17 33-38:o6
18 31-39:o2E5Do
19 31-40:oE6D2o
20 30-41:oE5C3EDo
21 31-45:DEC5oH2Do4
22 31-46:C4B2o2Do2H3o2
23 31-47:oC2o2D4wkoH2o3
24 31-47:Do2D7C2H2o3
25 33-46:D5CG2o6
26 33-46:D4CG2ow2ow2o
27 34-45:C2G9o
28 33-45:o13
"""
TUCK['hackles_E'] = """
15 19-20:o2 23-25:o3
16 17-26:o2E2o2E2Co
"""
TUCK['hackles2_E'] = """
14 19-20:o2 23-25:o3
15 18-26:oE2o2E2Co
16 17-27:oEC4EC3o
"""
TUCK['growlgap_E'] = """
30 7-7:o
31 18-18:o 29-30:t2
"""
TUCK['halfcollar_E'] = """
17..18 31-31:o
29 28-34:C2r2R2o
30 28-34:Cr2R3o
31..32 29-33:Ct2Ho
33 29-32:o4
"""
TUCK['watchneck_E'] = """
29 28-34:D6o
30 28-35:D7o
31 28-35:Dr4R2o
32 28-35:Dr3R3o
33 28-35:D3t2H2o
34 28-35:o3t2o3
"""
TUCK['awake_E'] = """
17 36-37:wo
"""
TUCK['leanW_S'] = """
21 9-10:oD
22 9-13:oED3 25-27:o3
23 9-27:oE2D14Co
24 9-27:or10R7o
25 9-28:or9t2R6o2
26 9-30:oE2D6Ht2HD4C3o2
27 9-32:oE2D5H6D4C4o2
28 9-33:oE2D5H6D4C6o
29 9-34:oE3D5H5D4C7o
30 9-35:oE3D5oB3oD3C2BC6o
31 9-36:oE3CD4oB3oD3C2B2C6o
32 9-37:oE2DCoED3oB3oD3CoBC7o
33 9-38:oED2CoED3oB3oD3CoB2C7o
34 9-38:oD4C2oE2D2oB3oD2Co2B2C5o
35 9-39:oH4GCo2ED2o5D2Co3GH3G3o
36 9-22:o8H4Go 24-38:oH4Go9
37 17-21:o5 25-29:o5
"""
TUCK['headleanW_S'] = """
10 13-20:o8
11 10-22:o3E5D3o2
12 9-24:oCoE7D4o2
13 9-27:oCoE7D2H3Do3
14 9-28:oCoE6D7oCBo
15 9-28:oCoE3H3ED2o3DoCBo
16 9-29:oCoE5D8oC2Bo
17 9-29:oCoE2o3EDH4D2oC2Bo
18 9-30:oCoE4DH2I2H3DoC3Bo
19 9-30:oCoE3D2H2o4HCoC3Bo
20 9-30:oCoE2D2H4o2HGCoC3Bo
21 9-30:o3D3GH4o2HGCoC2B2o
22 11-29:o3DCG3HG4o2CB2o
23 13-24:o12 26-28:o3
"""
TUCK['digbody_E'] = """
7 3-4:o2
8 2-5:oE2o
9..10 2-6:oED2o
11 2-7:oE2D2o
12 3-7:oE2Do
13 3-12:oE2D2o5
14 4-14:oE2DE5o2
15 5-16:oDE8o2
16 6-17:oE10o
17 6-19:oE11o2 24-28:o5
18 6-30:oDE12o4E5o2
19 6-31:oD2E20D2o
20 6-32:oD3E18D4o
21 6-32:oD6E13D7
22 6-32:oCD10E6D9
23..24 6-32:oCD25
25 6-32:oCD4C2D9C2D8
26 7-32:oD4C3D7C3D8
27 7-32:oD3C2o2C2D5C2D9
28 7-13:oD3C2o 15-32:o2C2D4CD9
29 7-12:oD2C2o 17-31:o2C3D10
30 6-11:oD3Co 19-30:o2C2D7C
31 6-10:oD2Co 21-30:o10
32..34 6-10:oD2Co
35 6-11:oD3o2
36 6-11:oH3Go
37 7-10:o4
"""
TUCK['digfar_E'] = """
26 12-13:o2
27 11-14:oB2o
28 12-15:oB2o
29..34 13-15:oBo
35 13-16:oB2o
36 13-17:oG3o
37 14-16:o3
"""
TUCK['dighead_E'] = """
20 33-35:o3
21 24-37:D9E3o2
22 24-39:D8E5Do2
23 24-40:D6o4E3D3o
24 24-41:D5oC4oE2D4o
25 24-42:D5oC4BoD2H2D2o
26 24-43:D5oC4BoD6Co
27 24-44:D5oC4BoD2o2DCH2o
28 24-45:D5oC3B2oCD3CH4o
29 24-45:D4C2oC2B2oC2DCH5o
30 25-46:D2CBCo6C3GH4o3
31 27-46:Cr5R2o3G2H3o4
32 27-34:Cr4R2o 37-45:o2G4o3
33 28-34:o3t2o2 39-43:o5
34 30-33:ot2o
35 31-32:o2
"""
TUCK['digfore1_E'] = """
29 23-28:D6
30 22-29:oD6C
31 23-30:oD6C
32 24-32:oD6Co
33 25-35:o2D6Co2
34 27-38:o2D6Co3
35 29-40:o2D8o2
36 31-41:o2CD3H4o
37 33-40:o8
"""
TUCK['digfore2_E'] = """
29 23-28:D6
30 23-29:D6C
31 22-30:oD6Co
32 21-29:oD5C2o
33 20-28:oD4C2o2
34 19-26:oD4Co2
35 18-24:oD3Co2
36 17-22:oH3Co
37 18-21:o4
"""
TUCK['digback1_E'] = """
30 22-27:B6
31 22-27:B5o
32 21-26:oB4o
33 20-25:oB3o2
34 20-23:oB2o
35 19-22:oB2o
36 19-23:oG3o
37 20-22:o3
"""
TUCK['digback2_E'] = """
30 26-31:B6
31 26-32:B7
32 26-33:oB6o
33 27-35:o2B5o2
34 29-37:o2B5o2
35 31-39:o2B4Go2
36 33-40:oB2G4o
37 34-40:o7
"""
TUCK['growltail_N'] = """
19 39-40:o2
20 38-41:oEDo
21 36-41:o2ED2o
22 34-40:o2E3Do
23 32-39:o2E3D2o
24 29-38:o3E3D3o
25 27-37:o2E4D3o2
26 25-35:o2E4D3o2
27 24-33:oE4D3o2
28 24-31:oE2D3o2
29 24-29:oD3o2
30 25-27:o3
"""
TUCK['growlbody_N'] = """
22..23 14-31:or9R7o
24 12-33:o2E6CB2CD8o2
25 11-34:oE9CB2CD7C2o
26 10-35:oE9CB2CD7C4o
27 10-35:oE8D2CB2CD6C4o
28 9-36:oE8D3CBCD6C6o
29 9-36:oE7D5CBCD5C6o
30 9-36:oE6D14C6o
31 9-36:oE5D14C7o
32 9-36:oE4D5C6D4C7o
33 10-35:oE2D4o2B6o2D4C4o
34 10-16:oE2D3o 18-25:oB2o2B2o 27-34:oD3C3o
35 9-15:oE2D3o 18-25:oB2o2B2o 28-35:oD3C3o
36 9-15:oH4Go 18-25:oG2o2G2o 28-35:oH3G3o
37 10-14:o5 19-20:o2 23-24:o2 29-34:o6
"""
TUCK['growlhead_N'] = """
13 20-27:o8
14 18-29:o2E4D4o2
15 16-31:o2E6D6o2
16 15-32:o3E6D6o3
17 14-33:oC2oE6D6oB2o
18..19 13-34:oC4oE4D6oCB3o
20 12-35:oC4oE4D8oCB3o
21 12-35:oC3oE3D9C2oB3o
22 13-34:o3E3D10C3o3
23 14-32:oD13C4o
"""
TUCK['warytail_E'] = """
22 5-5:o
23 4-5:oE
24 3-5:oED
25 2-5:oED2
26 2-5:oEDo
27..28 2-5:oD2o
29 2-5:oDCo
30 2-6:oD2Co
31 3-7:oD2Co
32 4-7:oDCo
33 5-6:o2
"""
TUCK['warybody_E'] = """
18 20-28:o9
19 9-12:o4 18-29:o2E8D2
20 7-31:o2E4o5E10D4
21 6-32:oE20D6
22 6-33:oE18D8o
23 5-33:oE14D13o
24 5-34:oE6D22o
25 5-34:oE5D23o
26 5-35:oE4D5C2D18o
27 5-35:oE3D6C3D17o
28 5-35:oD8C7D14o
29 5-36:oD7C11D5r5R2o
30 6-36:oD5C2o4C7D4r4R3o
31 6-13:oD5Co 18-35:o4C3D6t2Ho2
32 5-12:oD5Co 22-34:oC2D6t2Ho
33 4-11:oD5Co 22-33:oB2CoD5o2
34 4-11:oCD4Co 21-25:oB3o 27-32:oD4o
35 5-11:o2D4o 21-24:oB2o 28-34:oD4o2
36 6-12:oH4Go 20-24:oG3o 29-35:oH4Go
37 7-12:o6 21-23:o3 30-34:o5
"""
TUCK['warytail_N'] = """
25 21-25:o5
26..28 20-26:oE2D3o
29 20-25:oE2D2o
30..32 21-25:oED2o
33 21-24:oEDo
34 21-24:oD2o
35 22-23:o2
"""
TUCK['backlegs_E'] = """
30 8-14:oD4Co 16-20:oB3o 22-32:oC2D4t2Ho
31 8-14:oD3C2o 16-19:oB2o 22-31:oCD4CH2o
32 8-13:oD3Co 16-19:oB2o 23-30:oD4o3
33 9-13:oD2Co 17-19:oBo 23-30:oD3oB2o
34 9-13:oD2Co 17-20:oB2o 23-31:oD3oB3o
35 9-13:oD3o 17-20:oB2o 23-32:oD3o2B3o
36 9-14:oH3Go 17-21:oG3o 23-33:oH3GoG4o
37 10-13:o4 18-20:o3 24-32:o9
"""
TUCK['backfeet1_N'] = """
33 10-35:oE2D3o3B6o2D4C4o
34 9-15:oE2D3o 18-25:oB2o2B2o 27-34:oD3C3o
35 9-15:oH4Go 18-25:oG2o2B2o 28-35:oD3C3o
36 10-14:o5 19-20:o2 22-25:oG2o 28-35:oH3G3o
37 23-24:o2 29-34:o6
"""
TUCK['backfeet2_N'] = """
33 10-35:oE2D4o2B6o2D4C4o
34 10-16:oE2D3o 18-25:oB2o2B2o 27-35:oD3C4o
35 9-15:oE2D3o 18-25:oB2o2G2o 28-35:oH3G3o
36 9-15:oH4Go 18-21:oG2o 23-24:o2 29-34:o6
37 10-14:o5 19-20:o2
"""
TUCK['lietail_E'] = """
31 1-2:o2
32 1-3:oDo
33 1-4:oEDo
34 1-5:oE2Do
35 1-13:oDE3o8
36 2-14:oDE9Do
37 3-14:o2D9o
38 5-13:o9
"""
TUCK['lietail2_E'] = """
29 13-14:o2
30 11-15:o2EDo
31 1-2:o2 10-15:oE2D2o
32 1-3:oDo 8-14:o2E2D2o
33 1-4:oEDo 6-13:o2E3Do2
34 1-12:oE2DoE3D2o2
35 1-11:oDE5D2o2
36 2-10:oDE2D3o2
37 3-8:o6
"""
TUCK['leafhead_E'] = """
12 31-36:o6
13 29-38:o2E4D2o2
14 28-39:oE5D5o
15 27-41:oC2E4D3H2Do2
16 26-43:oC4BD4o2DH2o3
17 25-45:oC5BD4koDH3I2o2
18 25-46:oC5BD5CH5Io3
19 25-46:oC5BD4CH7o3
20 25-45:oC5BD3CG2H5Go2
21 25-44:oC5BD2Co3y4o3
22 25-45:oC4B2C3oy3g4o3
23 26-46:oC3B2C2oy2g2G3Hog2o
24 26-42:oC2B2o4y2goG3o 44-46:ogo
25 27-30:o4 34-42:oy2go5 44-46:ogo
26 34-38:oy2go 44-46:ogo
27 34-38:oy2go 45-46:o2
28 34-38:oyg2o
29..30 35-38:oygo
31 36-37:o2
"""
TUCK['leafhead_S'] = """
10 20-27:o8
11 18-29:o2E5D3o2
12 16-31:o3E5D5o3
13 15-32:oC2oE6D4oCBo
14 14-33:oC3oEH3D2H3DoC2Bo
15 14-33:oC3oDo3D2o3DoC2Bo
16 14-33:oC3oDwkCD2CkwDoC2Bo
17 14-33:oC3oDCH2I2H2CDoC2Bo
18 14-33:oC3oCGHo4HGCoC2Bo
19 14-33:oC3oCGH2o2H2GCoC2Bo
20 14-33:oCo16Bo
21 13-34:o2y10g8o2
22 11-36:o2y6g16o2
23 10-37:oy3g3o3GH6Go3g6o
24 10-16:oyg2o3 20-27:o8 31-37:o3g3o
25 10-13:og2o 34-37:og2o
26 11-12:o2 35-36:o2
"""
TUCK['leafends_N'] = """
20 15-32:o18
21 13-34:o2y10g8o2
22 11-36:o2y6g16o2
23 10-37:oy3g3o14g6o
24 10-16:oyg2o3 31-37:o3g3o
25 10-13:og2o 34-37:og2o
26 11-12:o2 35-36:o2
"""


# ---------------------------------------------------------------- the hens: one drawing in three coats, so three hens are three hens
# A B the plumage, light to its shade; L C D the wing, its lit top edge and its two feather tips (lilac on the white one); N M head and neck (the grey one's are the darker);
# r P the comb and the wattle; y Y k the beak and legs (the near leg is the light one); e the eye. The edge is broken: q where the light falls, o in the
# shade, u under the belly
HEN_COATS = {
    'white': {'A': '#f4f0e6', 'B': '#dcd8d8', 'C': '#b6b4c6', 'D': '#8886a0', 'L': '#ffffff', 'N': '#f4f0e6', 'M': '#dcd8d8', 'q': '#75687a', 'o': '#43343f', 'u': '#5c4d66'},
    'russet': {'A': '#c68250', 'B': '#ad6a40', 'C': '#8d4d36', 'D': '#6c382c', 'L': '#e0a468', 'N': '#d99a5c', 'M': '#bd7a48', 'q': '#7c4a36', 'o': '#3d2422', 'u': '#5a3029', 'y': '#f4d684', 'Y': '#cf9a45'},
    'grey': {'A': '#b3b0b2', 'B': '#97939a', 'C': '#76728a', 'D': '#5a5570', 'L': '#d2cfd0', 'N': '#857c88', 'M': '#69606e', 'q': '#564e5e', 'o': '#30283a', 'u': '#40374b'},
}
HEN_PAL = dict({'r': '#ab4632', 'P': '#64261f', 'y': '#dba748', 'Y': '#a06c2c', 'k': '#53361e', 'e': '#1a1012'}, **HEN_COATS['white'])
HEN_EDGE = set('oqukPY')
HEN = {}
HEN['body_E'] = """
10 4-5:q2
11 3-7:qBAq2
12 3-14:qBA3q2A5
13 3-17:oBA2L5A5q
14 3-17:oBC8A4o
15 4-17:oBD2C5A3Bo
16 4-17:oBC6DA2B2o
17 5-16:oBD5B3o2
18 6-14:o2u5o2
"""
HEN['head_E'] = """
6 11-12:P2 14-15:P2
7 10-16:Pr2Pr2P
8 10-16:qr5q
9 9-17:qN7q
10 8-18:qN5eNy2k
11 8-17:qN7Yk
12 8-17:N8rq
13 8-17:N7M2q
14 9-15:N5M2
"""
HEN['nearE'] = """
19 0-2:kyk
20 0-3:ky2k
21 1-2:k2
"""
HEN['farE'] = """
19 0-2:kYk
20 0-3:kY2k
21 1-2:k2
"""
HEN['nearUp'] = """
18 2-3:k2
19 0-3:ky2k
20 1-2:k2
"""
HEN['farUp'] = """
19 0-3:kY2k
20 1-2:k2
"""
HEN['cap'] = """
12 16-16:q
"""
HEN['bow1'] = """
8 3-4:q2
9 2-6:qBAq2
10 2-8:qBA3q2
11 2-11:oBAL4q3 15-16:P2 18-19:P2
12 2-20:oBC6A2q2Pr2Pr2P
13 3-21:oBD2C3AN5r5q
14 3-22:oBC4DA2N10q
15 4-22:oBD3B2A2MN5eN2o
16 5-22:oB6o2MN6Mo
17 6-12:oB4o2 14-21:oMN4Mo
18 7-12:o6 15-21:o2M2y2k
19 17-21:o2kYk
20 20-20:k
"""
HEN['bow2'] = """
5 4-5:q2
6 3-6:qBAq
7 3-8:qBA2q2
8 3-9:oBA4q
9 3-11:oBAL4q2
10 3-12:oBC5A2q
11 4-14:oBD2C3A2q2
12 4-16:oBC4DAN2qP2 18-19:P2
13 5-20:oBD3BA2NPr2Pr2P
14 6-21:oB4A2N3r5q
15 7-22:oB4A2MN7q
16 8-22:oB4MN5eN2o
17 9-22:o5MN6Mo
18 14-21:oMN4Mo
19 15-21:o2M2y2k
20 17-21:o2kYk
21 20-20:k
"""
HEN['tallFar'] = """
18..19 0-2:kYk
20 0-3:kY2k
21 1-2:k2
"""
HEN['tall'] = """
18..19 0-2:kyk
20 0-3:ky2k
21 1-2:k2
"""
HEN['tiptoe'] = """
17..19 0-2:kyk
20 0-3:ky2k
21 1-2:k2
"""
HEN['raised'] = """
16 0-2:kyk
17 0-3:kyk2
18 0-4:ky3k
19 1-3:k3
"""
HEN['alert_E'] = """
3 13-14:P2
4 12-15:Pr2P
5 10-17:q3r2q3
6 9-18:qN8q
7 9-18:qNeN4eMo
8 9-18:qN3y2N2Mo
9 10-17:qN2Y2NMo
10..11 11-16:qN3Mo
12 10-17:qN4M2o
13 9-17:N6M2o
14 10-15:N4M2
"""
HEN['body_S'] = """
11 8-15:qA6q
12 7-16:qA8q
13 6-17:qCA7BDo
14 6-17:oCA7BDo
15 6-17:oC2A5BD2o
16 6-17:oDCBA3B2D2o
17 7-16:oDB5Do2
18 8-14:ou5o
"""
HEN['head_S'] = """
6 11-12:P2
7 10-13:Pr2P
8 9-14:q2r2q2
9 8-15:qN6q
10 8-15:qNeN2eMo
11 8-15:qN2y2NMo
12 8-15:qN2Y2M2o
13 9-14:N4M2
"""
HEN['footL_S'] = """
19 8-10:kyk
20 7-11:ky3k
21 8-10:k3
"""
HEN['footR_S'] = """
19 13-15:kYk
20 12-16:kY3k
21 13-15:k3
"""
HEN['upL_S'] = """
18 9-9:k
19 8-10:kyk
20 9-9:k
"""
HEN['upR_S'] = """
19 13-15:kYk
20 14-14:k
"""
HEN['tiptoe_S'] = """
17..19 8-10:kyk
20 7-11:ky3k
21 8-10:k3
"""
HEN['raised_S'] = """
15 2-3:k2
16 1-3:kyk
17 1-4:kyk2
18 2-5:ky2k
19 3-4:k2
"""
HEN['alert_S'] = """
3 11-12:P2
4 10-13:Pr2P
5 8-15:q3r2q3
6 7-16:qN8q
7 7-16:qNeN4eMo
8 7-16:qN3y2N2Mo
9 8-15:qN2Y2NMo
10..11 9-14:qN3Mo
12 8-15:qN4M2o
13 7-15:N6M2o
14 8-13:N4M2
"""
HEN['body_N'] = """
9 10-13:q4
10 7-8:q2 10-13:L4 15-16:q2
11 6-17:qL2DC4DL2q
12 6-17:oC2DC4DC2o
13 7-16:oC2DC2DC2o
14 6-17:oA2CDC2DCABo
15 6-17:oA3CD2CA2Bo
16 6-17:oBA3B2A2B2o
17 7-16:oB8o
18 8-15:ou6o
"""
HEN['head_N'] = """
6 11-12:P2
7 10-13:Pr2P
8 9-14:q2r2q2
9 8-15:qN6q
10..12 8-15:qN5Mo
"""
HEN['roost_E'] = """
13 4-5:q2
14 3-13:qBAq4A4
15 3-18:oBA2L5A6q
16 3-17:oBC8A4o
17 4-17:oBD2C5A2B2o
18 4-17:oBC6DAB3o
19 5-16:oBD5B4o
20 6-15:oB8o
21 7-14:o8
"""
HEN['tuckhead_E'] = """
9 11-12:P2 14-15:P2
10 10-16:Pr2Pr2P
11 10-16:qr5q
12 9-17:qN7q
13 8-18:qN4q2Ny2k
14 8-17:N8Yk
15 8-17:N8rq
16 9-15:N5M2
"""
HEN['roost_S'] = """
14 7-16:qA8q
15 6-17:qCA7BDo
16 6-17:oCA7BDo
17 5-18:oC3A5BD3o
18 5-18:oDC2BA3B2D3o
19 5-18:oD2B8D2o
20 6-17:oDB8Do
21 7-16:o10
"""
HEN['doze_S'] = """
9 11-12:P2
10 10-13:Pr2P
11 8-15:q3r2q3
12 7-16:qN8q
13 7-16:qNq2N2q2Mo
14 7-16:qN3y2N2Mo
15 8-15:N3Y2NM2
16 9-14:N4M2
"""


# ---------------------------------------------------------------- Ezra's cow, and any other: one drawing in two coats
# L A B C D the hide, from its lit top to its shade; p P s Q the patches, their edge and their shade (on the tan one they are only planes); n N the nose and the udder; h H the horns; k K i the hooves; e i the eye.
# The edge is broken as the hens' is: q lit, o in the shade, u under the belly
COW_COATS = {
    'pied': {'L': '#fbf6ea', 'A': '#e9e2d9', 'B': '#cbc4cb', 'C': '#a39cb8', 'D': '#787094', 'p': '#836a5d', 'P': '#58463f', 's': '#4c3b3b', 'Q': '#362a30', 'o': '#30242a', 'q': '#80727a', 'u': '#4d4259', 'n': '#dba08e', 'N': '#b87566'},
    'tan': {'L': '#e7be86', 'A': '#d1a168', 'B': '#a5713f', 'C': '#805344', 'D': '#5f4149', 'p': '#ddb076', 'P': '#ce9d64', 's': '#c08f57', 'Q': '#a06c42', 'o': '#40272a', 'q': '#8d6244', 'u': '#553742', 'n': '#f0c9b4', 'N': '#c58d7a'},
}
COW_PAL = dict({'n': '#dba08e', 'N': '#b87566', 'h': '#e8d9ae', 'H': '#b39a68', 'k': '#4a362e', 'K': '#33241f', 'e': '#1a1012', 'i': '#f7f2e6'}, **COW_COATS['pied'])
COW_EDGE = set('oqukK')
COW = {}
COW['body_E'] = """
14 15-19:q5 42-48:q7
15 13-21:q2p5q2 39-50:q3p6q3
16 11-53:q2Ap4P4q17L2p2P8q3
17 10-54:qA2p3P7L18Ap2P10q
18 10-54:qA2p2P10L16ApP11q
19 9-55:qA3p2P9sAL14A2sP12o
20 9-55:qA4P9sA2L13A4sP11o
21 9-55:qA5P7sA3L12A5sP11o
22 9-56:qA4P9sA4L9A5sP12Qo
23 9-56:oA3P10sA7L4A7sP12Qo
24 9-56:oBA3P8sA20sP10Q2o
25 9-56:oBA4P5sA8P5A10sP9Q2o
26 9-56:oBA5P2s2A7P8A9sP8Q3o
27 9-56:oB2A14P11A8sP7Q3o
28 9-56:oB2A13P14A7sP6Q3o
29 9-55:oB3A10P15A8sP5Q3o
30 10-55:oB4A7P17A8sP3Q3o2
31 10-53:oCB5A4QP15QB2A4BsQ4B2o2
32 10-52:oC2B8Q2P12Q2B14Co
33 11-51:oC2B8Q3P9Q3B11C3o
34 11-50:oC4B4C2B2Q4P4Q4B10C4o
35 12-49:oDC12Q9C12D2o
36 13-49:oD2C13Q4C13D2o2
37 14-47:oD4u3C21u3o2
38 15-18:o4 22-43:u2DC16Du2
39 24-41:u18
"""
COW['hip'] = """
14 15-19:q5
15 13-21:q2p5q2
16 11-23:q2Ap4P4q2
17 10-23:qA2p3P7L
"""
COW['withers'] = """
14 42-48:q7
15 41-50:qp6q3
16 41-53:Lp3P6q3
17 41-54:Ap2P10q
"""
COW['head_E'] = """
6 52-53:q2
7 52-54:qhq 61-61:q
8 52-55:oh2q 60-62:qhq
9 53-56:oh2o 59-62:qh2o
10 53-62:oHhq4oHo
11 47-49:q3 52-62:qp7q3
12 46-63:qp3q2p5PL5q
13 46-64:op4P8L5q
14 46-65:oQP4QP7L5q
15 47-65:oQ5P2pi3P2L4q
16 48-66:o2Q2P3Qie2P2L5q
17 49-66:Q2P4Qe3P3L4q
18 49-67:QP6p3P4L4q
19 49-67:QP13L4q
20 48-68:PQP14L3q2
21 48-69:PQP13n6q
22 48-70:PQ2P11n8q
23 48-70:P2Q2P10n3Kn2Knq
24 48-70:P3Q3PQ3P4n8o
25 48-69:P6Qo3Q2P2Nn5No
26 48-54:P5Qo 58-70:oQ3N2n4N2o
27 48-53:P4Qo 59-69:o2QN7o
28 48-52:QP2Qo 61-68:o8
"""
COW['chew_E'] = """
6 52-53:q2
7 52-54:qhq 61-61:q
8 52-55:oh2q 60-62:qhq
9 53-56:oh2o 59-62:qh2o
10 53-62:oHhq4oHo
11 47-49:q3 52-62:qp7q3
12 46-63:qp3q2p5PL5q
13 46-64:op4P8L5q
14 46-65:oQP4QP7L5q
15 47-65:oQ5P2pi3P2L4q
16 48-66:o2Q2P3Qie2P2L5q
17 49-66:Q2P4Qe3P3L4q
18 49-67:QP6p3P4L4q
19 49-67:QP13L4q
20 48-68:PQP14L3q2
21 48-69:PQP13n6q
22 48-70:PQ2P11n8q
23 48-70:P2Q2P10n3Kn2Knq
24 48-70:P3Q3PQ3P4n8o
25 48-69:P6Qo3Q2P2Nn5No
26 48-54:P5Qo 58-70:oQ3N2n4N2o
27 48-53:P4Qo 59-69:o2K3N5o
28 48-52:QP2Qo 60-68:oN5o3
29 61-65:o5
"""
COW['face'] = """
6 49-50:q2 63-64:q2
7 49-51:qhq 62-64:qhq
8 49-52:qh2q 61-64:qh2o
9 50-63:ohHq8Hho
10 47-49:q3 51-62:ohp2L4P2ho 64-66:q3
11 46-67:qp3q2p3L4P3q2P3o
12 46-67:op4P4L4P7Qo
13 47-66:oQ4P3L4P3Q4o
14 48-65:o3qpi2PL2Pi2Qo4
15 51-64:qQie2PL2Pe2iQo
16 51-64:qQe3PL2Pe3Qo
17 51-64:oPp3PL2Pp3Qo
18 51-64:oP4L4P2Q2o
19 52-63:qP3L4P2Qo
20 52-63:qP2L6PQo
21 51-63:q2n8No2
22 51-63:qn10No
23 51-63:qn2Kn4Kn2No
24 51-63:on10No
25 52-62:oN9o
26 53-61:o9
"""
COW['faceflick'] = """
6 49-50:q2 63-64:q2
7 49-51:qhq 62-64:qhq
8 49-52:qh2q 61-64:qh2o
9 50-63:ohHq8Hho
10 51-62:ohp2L4P2ho
11 47-66:q5p2PL4P3q5
12 46-67:qp2P3pP2L4P8o
13 47-66:oQ4P3L4P3Q4o
14 48-65:o3qpi2PL2Pi2Qo4
15 51-64:qQie2PL2Pe2iQo
16 51-64:qQe3PL2Pe3Qo
17 51-64:oPp3PL2Pp3Qo
18 51-64:oP4L4P2Q2o
19 52-63:qP3L4P2Qo
20 52-63:qP2L6PQo
21 51-63:q2n8No2
22 51-63:qn10No
23 51-63:qn2Kn4Kn2No
24 51-63:on10No
25 52-62:oN9o
26 53-61:o9
"""
COW['graze'] = """
17 48-52:P2q3
18 48-54:P5q2
19 48-56:P7q2
20 48-57:P9q
21 48-59:P10q2 66-67:q2
22 48-60:P12q 65-67:qhq
23 48-61:P13q 64-67:qhHo
24 48-62:QP13q 64-67:qhHo 71-72:q2
25 48-67:QP14qoHho 70-72:qhq
26 48-72:Q2P14qoHq3hHo
27 48-71:Q2P14p5qHo
28 49-70:Q2P13p2PL3q
29 49-71:oQ2P15L4q
30 50-71:oQ3P5QP7L4q
31 51-71:oQq4Q3P8L3q
32 51-72:q2p5PQ2Ppi3P2L4q
33 50-72:qp3P5Q2PQie2P3L3q
34 50-72:op2P4Q2oP2Qe3P3L3q
35 50-73:oQ6o3P3p3P3L4q
36 51-56:o6 58-73:oQP10L3q
37 57-73:oQP11L3q
38 57-74:oQP11L4q
39 57-74:oQ2P11L3q
40 58-75:oQ2P8n5q2
41 59-76:oQ3P4n9q
42 60-76:o2QP3n10q
43 61-76:oQP3n3Kn4Kno
44 61-76:oQ2P2n10o
45 62-76:oQ2N2n8No
46 63-76:o2N11o
47 65-75:oK9o
48 66-74:o9
"""
COW['hind'] = """
32 12-17:oA5
33 11-18:oA7
34 11-19:oA7B
35 10-19:oA7B2
36 10-19:oA7BC
37 10-20:oA6B2Co
38 11-19:oA4B2Co
39 11-18:oA4BCo
40 10-18:oA5BCo
41 10-17:oBA3BCo
42 11-17:oBA2BCo
43..45 12-17:oA2BCo
46 12-18:oA3BCo
47 12-18:ok5o
48 11-19:ok5K2o
49 11-18:o8
"""
COW['hindup'] = """
32 12-17:oA5
33 11-18:oA7
34 11-19:oA7B
35 10-19:oA7B2
36 10-20:oA7B2o
37 10-20:oA7BCo
38 11-20:oA5B2Co
39 12-20:oA4B2Co
40 12-19:oA3B2Co
41 11-18:oA2B2Co2
42 10-16:ok4o2
43 10-15:ok3Ko
44 11-14:o4
"""
COW['hindreach'] = """
32 12-17:oA5
33 11-18:oA7
34 11-19:oA7B
35 10-19:oA7B2
36 10-20:oA7B2o
37 10-21:oA7B2Co
38 11-21:oA6B2Co
39 12-21:oA5B2Co
40 13-20:oA4B2o
41..42 14-20:oA3BCo
43..44 15-20:oA2BCo
45 15-21:oA3BCo
46 15-21:ok5o
47 14-21:ok5Ko
48 15-20:o6
"""
COW['fore'] = """
32 41-47:A5B2
33..34 40-47:A6B2
35..37 40-48:oA4B2Co
38 40-47:oA4BCo
39..40 41-47:oA3BCo
41..42 41-48:oA4BCo
43..45 42-47:oA2BCo
46 42-48:oA3BCo
47 42-48:ok5o
48 41-49:ok5K2o
49 41-48:o8
"""
COW['foreup'] = """
32 41-47:A5B2
33 40-47:A6B2
34 40-48:A6B2o
35 40-49:oA5B3o
36 40-50:oA6B3o
37 41-51:oA6B3o
38 42-51:oA6B2o
39 43-51:oA6Bo
40 44-51:o2A3BCo
41 45-50:oA2BCo
42 45-49:oA2Bo
43 45-49:ok3o
44 45-49:ok2Ko
45 46-48:o3
"""
COW['forereach'] = """
32 41-47:A5B2
33..34 40-47:A6B2
35 40-48:oA4B2Co
36 40-49:oA5B2Co
37 41-50:oA5B2Co
38 42-51:oA5B2Co
39 43-51:oA5B2o
40 44-51:oA4BCo
41 45-51:oA3BCo
42..44 45-50:oA2BCo
45 45-51:oA3BCo
46 45-51:ok5o
47 44-51:ok5Ko
48 45-50:o6
"""
COW['udder'] = """
35 22-26:n5
36 21-27:n7
37 20-28:n8N
38..39 19-29:on7N2o
40 20-28:on5N2o
41 20-27:onNo2nNo
42 21-22:o2 25-26:o2
"""
COW['tail_E'] = """
16 9-11:q3
17 8-12:qA3q
18 7-12:qA2qA2
19..26 7-9:qAq
27 8-10:qAq
28..31 8-10:qBq
32 7-11:qp2Po
33 7-11:qpP2o
34 7-12:oP4o
35 7-12:oP3Qo
36 7-12:oP2Q2o
37 8-12:oPQ2o
38 8-11:oQ2o
39 9-11:oQo
40 10-10:o
"""
COW['tail2_E'] = """
16 9-11:q3
17 8-12:qA3q
18 7-12:qA2qA2
19 7-9:qAq
20 6-9:qA2q
21 6-8:qAq
22 5-8:qA2q
23..24 5-7:qAq
25 4-7:qA2q
26 4-6:qAo
27 3-6:qA2o
28..29 3-5:qBo
30 2-5:qB2o
31 2-5:qp2o
32 1-5:qp2Po
33 1-6:qpP3o
34..35 1-6:oP3Qo
36 2-6:oP2Qo
37 2-6:oPQ2o
38 3-5:oQo
39 4-4:o
"""
COW['tail3_E'] = """
16 9-11:q3
17 8-12:qA3q
18 7-12:qA2qA2
19 6-9:qA2q
20 6-8:qAq
21..22 5-7:qAq
23 5-7:qAo
24..25 4-6:qBo
26 4-7:qp2o
27 4-8:qpP2o
28 4-9:oP3Qo
29 5-9:oP2Qo
30 6-9:oPQo
31 7-8:o2
"""
COW['under'] = """
24..25 49-54:Q6
26 50-54:Q5
27 51-53:Q3
28 51-52:Q2
"""
COW['lie_E'] = """
26 15-19:q5 42-48:q7
27 13-21:q2p5q2 39-50:q3p6q3
28 11-26:q2Ap4P4q5 36-53:q4L2p3P6q3
29 10-54:qA2p3P7L4q9L5Ap2P10q
30 10-54:qA2p2P10L16ApP11q
31 9-55:qA3p2P9sAL14A2sP12o
32 9-55:qA4P9sA2L13A4sP11o
33 9-55:qA5P7sA3L12A5sP11o
34 9-56:qA4P9sA4L9A5sP12Qo
35 9-56:oA3P10sA7L4A7sP12Qo
36 9-56:oBA3P8sA9P4A7sP10Q2o
37 9-56:oBA4P5sA9P7A7sP9Q2o
38 9-56:oBA5P2s2A8P10A6sP8Q3o
39 9-56:oBA16P12A6sP7Q3o
40 9-56:oBA16P11QA6sP6Q4o
41 9-55:oB2A15QP9Q2BA4BsP5Q4o
42 9-55:oB2A14B2Q2P6Q2B8sQ5B3o
43 9-55:oB3A12B4Q8B18o
44 9-55:oB5A7B9Q4B19Co
45 9-54:oCB40C3o
46 9-53:oC5B9C29o
47 10-52:oC40Do
48 10-51:o2D38o2
49 12-49:o38
"""
COW['lielegs'] = """
36 23-23:B
37 24-24:B
38..41 24-25:BC
42 23-24:BC
43 22-26:BCo3
44 14-29:C3o6A4o3
45 13-32:CL2A14o3
46 13-34:BLA14Bk3o2
47 13-35:CB3A10B3k5o
48 14-36:o2C2B10ok5K2o
49 16-35:o20
"""
COW['lielegf'] = """
40 48-51:o4
41 46-53:o2A4o2
42 45-55:oLA7o2
43 44-56:oLA10o
44 44-57:oA11Bo
45 44-58:oBA10B2o
46 42-59:o4B7A3B2Co
47 41-59:ok4o8BA2BCo
48 41-58:ok4KoB9Co
49 42-57:o16
"""
COW['lietail'] = """
29 12-13:q2
30 11-13:qAq
31 11-13:qAo
32..38 10-12:qAo
39 10-12:qBo
40..42 9-11:qBo
43 10-12:qBo
44 10-12:oBo
45 9-12:opPo
46 9-13:oP3o
47 9-14:oP4o
48 9-14:oPQ3o
49 10-13:o4
"""
TUCK['snarl_E'] = """
14 22-23:o2 26-26:o
15 21-28:oC2o2Co2
16 20-29:oC8o
24 40-45:Go5
25 40-45:ow2mwo
"""


# ---------------------------------------------------------------- the goat: one drawing, with her bell and without it (chapter 7 hangs it on the door)
# L A B C D the hide, from its lit top to its shade; p P Q the black: back, ears, belly and legs; c d the white of her face and beard; h H the horns; r R the strap, b v the bell;
# y w e the eye, amber with a light in it and a bar across; k K the hooves; n the tongue. The edge: q lit, o in the shade
GOAT_PAL = {'L': '#c19463', 'A': '#a2734c', 'B': '#83593f', 'C': '#634238', 'D': '#4a323b', 'p': '#5f4e4e', 'P': '#453739', 'Q': '#30262d', 'c': '#ecdfc6', 'd': '#c3b19d', 'h': '#d9c9a3', 'H': '#93806a', 'r': '#5d4034', 'R': '#432f2c', 'b': '#e6b552', 'v': '#a5752f', 'y': '#e8b04a', 'w': '#fdf6e3', 'e': '#17100f', 'k': '#7a675c', 'K': '#4a3d3b', 'n': '#b9786c', 'o': '#2b1f24', 'q': '#6f5650', 'u': '#3d2f38'}
GOAT_COATS = {'belled': {}, 'bare': {'r': '#a2734c', 'R': '#83593f', 'b': '#a2734c', 'v': '#83593f'}}
GOAT_EDGE = set('oqukK')
GOAT = {}
GOAT['body'] = """
16 10-15:q6
17 9-17:qp6q2
18 8-19:qP9q2 26-31:q6
19 7-32:qLP11q6p4P2q
20 7-34:qL3P21A2q
21 7-35:qAL5AP13LA6q
22 7-36:qA2L5A2L9AL3A6q
23 8-37:qA3L3A3L7A2L4A6o
24 8-38:oA10L5A4L2A7Bo
25 8-38:oA7BA19B2o
26 7-38:oBA7BA19B2o
27 7-38:oBA6B2A11BA6B3o
28 7-38:oB2A5B3A10B2A4B3Co
29 8-38:oB3A2B5A8B10Co
30 8-37:oCB4C2B6A2B12Co
31 9-36:oC7B14C5o
32 9-35:oC4DP2C10P3C5o
33 10-34:oC2DoP15oC3o
34 11-13:o3 15-33:o2P5o2P4o6
35 17-21:o5 24-27:o4
"""
GOAT['head'] = """
2 23-25:q3
3 23-27:qd2q2
4 24-29:qHhdq2
5 25-30:qoHhdq
6 27-31:oHh2q
7 28-32:oHdhq
8 29-33:oHh2q
9 30-36:oHdhq3
10 30-39:oPHhP3q3
11 24-41:q6P10q2
12 23-42:qPp2P5Ac3P6q
13 23-43:oQPA2P3A3cy2wcP4q
14 24-44:o2QP2A5ye2ycAP3Aq
15 26-45:o2A7o3Ac2A4q
16 27-46:qA12c2A3cq
17 26-47:qLA13c6q
18 26-46:qLA6BA6c4Ko
19 26-47:L2A6Bo3BA2Bc5o
20 26-35:LA6B2o 37-46:oB3o6
21 25-35:L2RA5B2o 38-45:o2c4o2
22 25-35:LA2r2A3BRo 40-45:oc3do
23 24-35:L2A4r4Ro 40-44:oc2do
24 24-35:LA6Bb2Bo 41-44:ocdo
25 24-36:A7BbvbBo 42-43:o2
26 25-35:A6Bb2vo
27 26-35:A5B2vBo
28 27-33:A4B2o
"""
GOAT['chew'] = """
2 23-25:q3
3 23-27:qd2q2
4 24-29:qHhdq2
5 25-30:qoHhdq
6 27-31:oHh2q
7 28-32:oHdhq
8 29-33:oHh2q
9 30-36:oHdhq3
10 30-39:oPHhP3q3
11 24-41:q6P10q2
12 23-42:qPp2P5Ac3P6q
13 23-43:oQPA2P3A3cy2wcP4q
14 24-44:o2QP2A5ye2ycAP3Aq
15 26-45:o2A7o3Ac2A4q
16 27-46:qA12c2A3cq
17 26-47:qLA13c6q
18 26-46:qLA6BA6c4Ko
19 26-47:L2A6Bo3BA2Bc5o
20 26-35:LA6B2o 37-46:oB3co5
21 25-35:L2RA5B2o 38-46:o2Bc4o2
22 25-35:LA2r2A3BRo 39-46:oc5do
23 24-35:L2A4r4Ro 39-45:oc3do2
24 24-35:LA6Bb2Bo 40-44:oc2do
25 24-36:A7BbvbBo 41-43:o3
26 25-35:A6Bb2vo
27 26-35:A5B2vBo
28 27-33:A4B2o
"""
GOAT['bleat'] = """
2 23-25:q3
3 23-27:qd2q2
4 24-29:qHhdq2
5 25-30:qoHhdq
6 27-31:oHh2q
7 28-32:oHdhq
8 29-33:oHh2q
9 30-36:oHdhq3
10 30-39:oPHhP3q3
11 24-41:q6P10q2
12 23-42:qPp2P5Ac3P6q
13 23-43:oQPA2P3A3cy2wcP4q
14 24-44:o2QP2A5ye2ycAP3Aq
15 26-45:o2A7o3Ac2A4q
16 27-46:qA12c2A3cq
17 26-47:qLA13c6q
18 26-47:qLA6BA6c5Ko
19 25-47:qL2A6Bo2BA2Bc6o
20 26-35:qA6B2o 37-47:oBK2o7
21 25-35:qLRA5B2o 37-43:oBK4o
22 25-35:LA2r2A3BRo 37-44:oBKn3Ko
23 24-35:L2A4r4Ro 38-44:oB2n2Ko
24 24-35:LA6Bb2Bo 39-45:oBc4o
25 24-36:A7BbvbBo 40-45:oc3do
26 25-35:A6Bb2vo 41-45:oc2do
27 26-35:A5B2vBo 42-44:oco
28 27-33:A4B2o 43-43:o
"""
GOAT['neck'] = """
16 30-32:q3
17 28-33:q2A3q
18 27-34:qLA5q
19 26-35:qLA7q
20 26-35:L2A6Bo
21 25-35:L2A6B2o
22 25-35:LA7B2o
23 24-35:L2A6B3o
24 24-35:rA7B2ro
25 24-35:Ar2A4Br2Bo
26 25-35:A2r6B2o
27 26-35:A4R3B2o
28 27-34:A2Rb3RB
29 28-34:Rb4vR
30 28-34:Rb2Rv2R
31 29-33:Rv3R
"""
GOAT['face'] = """
2 25-27:q3 42-44:q3
3 25-29:qd2q2 40-44:q2d2q
4 26-31:qh2dq2 38-43:q2dhHq
5 27-32:oHdh2q 37-42:qh2dHo
6 28-33:oHh3q 36-41:qh3Ho
7 29-40:oHdh2q2h2dHo
8 30-39:oHh2P2h2Ho
9 31-38:oP6o
10 26-29:q4 31-38:qP6q 40-43:q4
11 25-44:qpA3q2P6q2A3Pq
12 25-44:oP2A3c3P2c3A2BP2o
13 26-43:o2P2Awy2P2wy2ABPo2
14 28-41:o2Aye2APe2yAo2
15 29-40:qA3cA2cA2Bo
16 29-40:oA3cA2cAB2o
17 30-39:oA2c4ABo
18 30-39:oAc6Bo
19 31-39:oc6do
20 31-39:ocKc2Kcdo
21 31-39:odc4d2o
22 32-38:oK4o2
23 32-38:oc4do
24..25 33-37:oc2do
26 34-36:o3
"""
GOAT['faceflick'] = """
2 25-27:q3 42-44:q3
3 25-29:qd2q2 40-44:q2d2q
4 26-31:qh2dq2 38-43:q2dhHq
5 27-32:oHdh2q 37-42:qh2dHo
6 28-33:oHh3q 36-41:qh3Ho
7 29-40:oHdh2q2h2dHo
8 30-39:oHh2P2h2Ho
9 31-38:oP6o
10 31-38:qP6q 40-43:q4
11 26-44:q6P6q2A3Pq
12 25-44:qpA4c3P2c3A2BP2o
13 25-43:o2A4wy2P2wy2ABPo2
14 27-41:o3Aye2APe2yAo2
15 29-40:qA3cA2cA2Bo
16 29-40:oA3cA2cAB2o
17 30-39:oA2c4ABo
18 30-39:oAc6Bo
19 31-39:oc6do
20 31-39:ocKc2Kcdo
21 31-39:odc4d2o
22 32-38:oK4o2
23 32-38:oc4do
24..25 33-37:oc2do
26 34-36:o3
"""
GOAT['graze'] = """
10 39-42:q4
11 39-43:qd2hq
12 40-44:qh2dq
13 41-45:qHh2q
14 41-45:oHdhq
15 42-46:oHh2q
16 42-46:oHhdq
17 43-46:oHhq
18 29-31:q3 43-47:oHh2q
19 28-34:qL3q3 43-47:oHdhq
20 28-37:L7q3 43-47:oHh2q
21 28-47:AL9q5P2Hhq
22 28-48:A3L9P8q
23 28-49:A6L4AP10q
24 28-50:A11P11q
25 28-50:A8q3P5Ac3P2q
26 28-51:BA5qp3P4A2cy2wcP2q
27 28-51:B2A3oP5QA4ye3cP2q
28 28-51:CB2A3o2Q3oA7c2P2q
29 29-52:CB3A3o3A8c2P3q
30 30-52:CB2Rr4B2A8c2P2q
31 31-52:CRb3RBo2BA7c3Pq
32 32-38:Rb3vRo 40-52:oBA6c4q
33 32-38:RbRv2Ro 40-52:oBA7c3q
34 33-37:Rv2Ro 41-53:oBA5c5q
35 34-36:o3 41-53:oB2A4c5q
36 42-53:oB2A3c4Ko
37 42-53:oB3A2c5o
38 43-53:o2B2c2o5
39 44-52:o2c5do
40 45-51:oc4do
41 45-50:oc3do
42 46-50:oc2do
43 46-49:ocdo
44 47-48:o2
"""
GOAT['hind'] = """
27 10-14:A5
28 9-15:A7
29 8-16:oA7B
30 8-16:oA6B2
31 8-16:oA5B2o
32 8-16:oBA4B2o
33 9-15:oBA2B2o
34 9-14:op2ABo
35 10-14:op2Po
36..37 9-13:op2Po
38..41 9-12:opPo
42 9-13:op2Po
43 9-13:ok2Ko
44 9-13:o5
"""
GOAT['hindup'] = """
27 10-14:A5
28 9-15:A7
29 8-16:oA7B
30 8-16:oA6B2
31 8-16:oA5B2o
32 8-16:oBA4B2o
33 9-16:oBA3B2o
34 10-15:op2ABo
35 10-14:op2Po
36 9-13:op2Po
37 8-12:op2Po
38 8-11:opPo
39 8-12:ok2Ko
40 9-11:o3
"""
GOAT['hindreach'] = """
27 10-14:A5
28 9-15:A7
29 8-16:oA7B
30 8-16:oA6B2
31 8-16:oA5B2o
32 8-16:oBA4B2o
33 9-16:oBA3B2o
34 10-16:op2A2Bo
35 11-16:op3Po
36..37 11-15:op2Po
38..41 12-16:op2Po
42 12-16:ok2Ko
43 12-16:o5
"""
GOAT['fore'] = """
29 29-32:A4
30 28-33:A5B
31 28-34:A5Bo
32 28-34:oA3B2o
33 28-34:opA2BPo
34 29-34:op3Po
35..36 29-33:op2Po
37..38 29-34:op3Po
39..41 30-33:opPo
42 30-34:op2Po
43 30-34:ok2Ko
44 30-34:o5
"""
GOAT['foreup'] = """
29 29-32:A4
30 28-33:A5B
31 28-34:A5Bo
32 28-34:oA3B2o
33 28-34:oA2p2Po
34 29-35:op4Po
35 30-36:op4Po
36 31-36:op3Po
37 30-35:op2Po2
38 29-33:op2Po
39 29-33:ok2Ko
40 30-32:o3
"""
GOAT['forereach'] = """
29 29-32:A4
30 28-33:A5B
31 28-34:A5Bo
32 28-34:oA3B2o
33 28-34:opA2BPo
34 29-34:op3Po
35 30-35:op3Po
36 31-36:op3Po
37 32-37:op3Po
38..41 33-37:op2Po
42 33-37:ok2Ko
43 33-37:o5
"""
GOAT['tail'] = """
12 5-6:q2
13 4-7:qp2q
14 4-8:qp2Pq
15 5-9:qpP2q
16 6-10:oP3q
17 7-11:oP3q
18 8-11:oP3
"""
GOAT['tail2'] = """
10 5-7:q3
11 4-8:qp2Pq
12 4-8:qpP2q
13 4-8:qpP2o
14 5-9:qpP2o
15 6-9:qP2q
16 6-10:oP3q
17 7-11:oP3q
18 8-11:oP3
"""
GOAT['liebody'] = """
28 10-15:q6
29 9-17:qp6q2
30 8-19:qP9q2 26-31:q6
31 7-32:qLP11q6p4P2q
32 7-34:qL3P21A2q
33 7-35:qAL5AP13LA6q
34 7-36:qA2L5A2L9AL3A6q
35 8-37:qA3L3A3L7A2L4A6o
36 8-38:oA10L5A4L2A7Bo
37 8-38:oA7BA19B2o
38 7-38:oBA7BA19B2o
39 7-38:oBA6B2A11BA6B3o
40 7-38:oB2A5B3A10B2A4B3Co
41 8-38:oB3A2B5A8B10Co
42 8-36:oCB4C2B19Co
43 9-35:oC8P11C6o
44 10-35:o26
"""
GOAT['lielegs'] = """
36 17-20:L4
37 15-22:L2A4B2
38 14-24:LA8BC
39 14-25:A9B2C
40 14-25:BA8B2C
41 14-26:CBA6B2C3
42 14-30:oCB6p4o5
43 15-32:o2C3p3P4ok4o
44 17-32:o16
"""
GOAT['lielegf'] = """
38 33-36:o4
39 31-38:o2p4o2
40 30-39:op5P3o
41 30-40:op2P7o
42 29-40:ok2oP6Qo
43 28-39:ok3Ko2Q4o
44 29-33:o5 35-38:o4
"""
GOAT['lietail'] = """
27 3-4:q2
28 2-5:qp2q
29 2-9:qpP2q4
30 3-9:oP6
31 4-9:o3P3
"""


# ---------------------------------------------------------------- the sheep: one drawing in two fleeces, white and brown
# L A B C D the fleece, from its lit top to its shade; p P Q the bare face, ears and legs; n the nose; w e the eye; k K the hooves. The edge: q lit, o in the shade, u under her
SHEEP_PAL = {'L': '#f7f1e2', 'A': '#e4dac9', 'B': '#c4b6b0', 'C': '#9b8c98', 'D': '#6f6278', 'p': '#74636a', 'P': '#4f4248', 'Q': '#332a35', 'n': '#a87a78', 'w': '#fdf8ea', 'e': '#140f14', 'k': '#5b4d50', 'K': '#2c242c', 'o': '#2b2230', 'q': '#84747c', 'u': '#574a5e'}
SHEEP_COATS = {'white': {}, 'brown': {'L': '#c09d7f', 'A': '#9d7961', 'B': '#7b5a4e', 'C': '#5c4646', 'D': '#41323b', 'p': '#5f4f55', 'P': '#3b3137', 'Q': '#262029', 'q': '#7a6058', 'u': '#3b2d36'}}
SHEEP_EDGE = set('oqukKQ')
SHEEP = {}
SHEEP['body'] = """
11 13-16:q4 21-25:q5
12 10-29:q3L4q4L5q4
13 9-31:qL20q2
14 7-33:q2L23q2
15 6-34:qL26Aq
16 6-35:qL26A2q
17 5-35:qL21A2L3A3q
18 5-36:qL22A3LA4q
19 5-36:qL7A2L16A5q
20 5-36:qL3A2L3A3L11A8q
21 6-36:oA5L7A3L4A10o
22 5-36:oA9L4A5LA11o
23 5-36:oA24B2A2B2o
24 5-36:oBA23B2AB3o
25 5-36:oB2A8B2A13B5o
26 6-35:oB2A8B3A6BA3B5o
27 6-35:oB4A4B6A4B8C2o
28 5-35:oCB15A2B8C3o
29 5-34:oC2B10CB11C4o
30 6-34:oC4B2C8B3C9Do
31 6-33:oDC23D2o
32 7-32:oD2C2oD2C4oD2C4oDCD2o2
33 8-11:o4 13-18:o3D2o 20-25:o3D2o 27-30:o4
34 16-17:o2 23-24:o2
"""
SHEEP['head'] = """
9 32-36:q5
10 30-38:q2L5q2
11 29-39:qL9q
12 28-40:qL7A2L2q
13 28-41:qL2AL7A2q
14 27-42:qL2A3L2A3L2APq
15 27-43:qL6A6P3q
16 27-44:qA2L3P2QA2P6q
17 27-45:oA3LP4QP2weP4q
18 28-46:oA2pP4QP2e2P2pP2o
19 28-47:oBApP3QP7p2P2o
20 29-48:oBP4QP8p2P2o
21 29-48:oBP3QAP9pPno
22 28-48:oBAP2QA3QP9no
23 28-48:oB2Q2A3B2Q2P5Q3o
24 27-47:oB2A5B3o2Q2P5o
25 27-38:oB3A3B3Co 41-46:o6
26 28-38:oB7C2o
27 28-37:oC2B3C3o
28 29-36:o2C4o2
"""
SHEEP['chew'] = """
9 32-36:q5
10 30-38:q2L5q2
11 29-39:qL9q
12 28-40:qL7A2L2q
13 28-41:qL2AL7A2q
14 27-42:qL2A3L2A3L2APq
15 27-43:qL6A6P3q
16 27-44:qA2L3P2QA2P6q
17 27-45:oA3LP4QP2weP4q
18 28-46:oA2pP4QP2e2P2pP2o
19 28-47:oBApP3QP7p2P2o
20 29-48:oBP4QP8p2P2o
21 29-48:oBP3QAP9pPno
22 28-48:oBAP2QA3QP9no
23 28-48:oB2Q2A3B2Q2P6K2o
24 27-47:oB2A5B3o2Q2P5o
25 27-38:oB3A3B3Co 40-46:oQP4o
26 28-38:oB7C2o 41-45:o5
27 28-37:oC2B3C3o
28 29-36:o2C4o2
"""
SHEEP['neck'] = """
15 31-35:q5
16 30-36:qL5q
17 29-37:qL7q
18 28-38:qL8Aq
19 28-39:qL3A2L3A2q
20 28-40:oL2A3L2A4o
21..22 28-40:oA9B2o
23 28-40:oBA4BA3B2o
24 28-40:oB2A2B3AB2Co
25 29-40:oB8C2o
26 29-39:oCB6C2o
27 30-38:oC2B2C3o
28 31-37:o2C3o2
"""
SHEEP['face'] = """
7 34-39:q6
8 32-41:q2L6q2
9 31-42:qL10q
10 30-43:qL11Aq
11 30-44:qL2A2L4A2L2Aq
12 29-45:qL2A3L4A3LA2q
13 29-45:qL6A2L4A3q
14 29-45:qAL3P2A2P2L2A3q
15 27-46:q4A2P8A2q4
16 27-47:op3qP10QpP2Qo
17 27-47:oP5we2P3e2wP4Qo
18 28-46:oQ2P2e3P3e3P2Q2o
19 29-45:o2QPp3P3p3PQo2
20 31-43:oP11o
21 32-43:oP9Qo
22 32-43:oP4pP4Qo
23 32-42:oP3p2P3Qo
24 33-42:oPnKnKnPQo
25 33-42:oP2n3P2Qo
26 33-41:oQPK3PQo
27 34-40:oQP3Qo
28 35-39:o5
"""
SHEEP['faceflick'] = """
7 34-39:q6
8 32-41:q2L6q2
9 31-42:qL10q
10 30-43:qL11Aq
11 30-44:qL2A2L4A2L2Aq
12 29-45:qL2A3L4A3LA2q
13 29-45:qL6A2L4A3q
14 29-45:qAL3P2A2P2L2A3q
15 31-46:A2P8A2q4
16 29-47:q3P10QpP2Qo
17 28-47:qp2P2we2P3e2wP4Qo
18 27-46:opP4e3P3e3P2Q2o
19 27-45:oPQ3Pp3P3p3PQo2
20 28-43:o4P11o
21 32-43:oP9Qo
22 32-43:oP4pP4Qo
23 32-42:oP3p2P3Qo
24 33-42:oPnKnKnPQo
25 33-42:oP2n3P2Qo
26 33-41:oQPK3PQo
27 34-40:oQP3Qo
28 35-39:o5
"""
SHEEP['graze'] = """
18 30-35:L4q2
19 29-37:L7q2
20 28-42:L10q5
21 28-44:L15q2
22 28-45:L2A2L13q
23 28-46:ALA3L13q
24 28-47:A6L9AL2Aq
25 28-48:A9oL4A3L2Aq
26 28-49:BA9oqA4L2A3q
27 28-50:B2A8oP2qA6P2q
28 28-51:CB2A6oP4QA2P6q
29 28-52:C2B3A4oP4QP9q
30 29-52:oC2B5oQP3QP2weP5q
31 30-53:o2C2B3CoQP2QP2e2P6o
32 32-53:o2C5oQ2oQP2pP6o
33 34-41:o8 43-53:oP9o
34 43-54:oQP9o
35 44-54:oP9o
36 44-54:oQP8o
37 44-54:oQ2P6no
38 45-54:oQP5n2o
39 45-54:oQ2P6o
40 46-54:oQ2P3K2o
41 47-53:oQ4Po
42 48-52:o5
"""
SHEEP['hind'] = """
30..31 10-14:oP3o
32..33 10-14:opP2o
34..39 10-13:opPo
40 10-14:opP2o
41 10-14:ok2Ko
42 10-14:o5
"""
SHEEP['hindup'] = """
30..31 10-14:oP3o
32 10-14:opP2o
33..34 11-14:opPo
35 10-13:opPo
36 9-12:opPo
37 9-12:okKo
38 10-11:o2
"""
SHEEP['hindreach'] = """
30 10-14:oP3o
31 10-14:opP2o
32 11-15:opP2o
33..34 12-15:opPo
35..36 13-16:opPo
37..38 14-17:opPo
39 14-18:opP2o
40 14-18:ok2Ko
41 14-18:o5
"""
SHEEP['fore'] = """
30..31 28-32:oP3o
32..33 28-32:opP2o
34..39 28-31:opPo
40 28-32:opP2o
41 28-32:ok2Ko
42 28-32:o5
"""
SHEEP['foreup'] = """
30 28-32:oP3o
31 28-32:opP2o
32 28-33:opP3o
33 29-33:opP2o
34 30-33:opPo
35 29-32:opPo
36 28-31:opPo
37 28-31:okKo
38 29-30:o2
"""
SHEEP['forereach'] = """
30 28-32:oP3o
31 28-32:opP2o
32 29-33:opP2o
33..34 30-33:opPo
35..36 31-34:opPo
37..38 32-35:opPo
39 32-36:opP2o
40 32-36:ok2Ko
41 32-36:o5
"""
SHEEP['tail'] = """
18 3-4:q2
19 2-5:qLAq
20 2-6:qLA2o
21 2-6:qA3o
22 2-6:oA2Bo
23 2-6:oAB2o
24 2-6:oB3o
25 2-5:oBCo
26 3-4:o2
"""
SHEEP['tail2'] = """
17 2-4:q3
18 1-6:qL2Aq2
19 1-6:qLA4
20 1-6:oA3B2
21 2-6:oAB3
22 3-6:oB3
23 4-6:oC2
24 5-6:o2
"""
SHEEP['liebody'] = """
20 13-16:q4 21-25:q5
21 10-29:q3L4q4L5q4
22 9-31:qL20q2
23 7-33:q2L23q2
24 6-34:qL26Aq
25 6-35:qL26A2q
26 5-35:qL21A2L3A3q
27 5-36:qL22A3LA4q
28 5-36:qL7A2L16A5q
29 5-36:qL3A2L3A3L11A8q
30 6-36:oA5L7A3L4A10o
31 5-36:oA9L4A5LA11o
32 5-36:oA24B2A2B2o
33 5-36:oBA23B2AB3o
34 5-36:oB2A8B2A13B5o
35 6-35:oB2A8B3A6BA3B5o
36 6-35:oB4A4B6A4B8C2o
37 5-35:oCB15A2B8C3o
38 5-34:oC2B10CB11C4o
39 6-34:oC4B2C8B3C9Do
40 5-36:oDC7B2C7BC10D2o
41 6-35:oD2C4D3C5D2C5D3C3Do
42 7-35:oD5o3D2C2D2o2D5o3D2o2
43 8-12:o5 16-21:o6 24-28:o5 32-33:o2
"""
SHEEP['lielegh'] = """
39 14-18:o5
40 13-21:opP4o3
41 13-24:oQP7k2o
42 14-25:oQ2P4ok2Ko
43 15-24:o10
"""
SHEEP['lielegf'] = """
38 33-37:o5
39 32-39:op3P2o2
40 31-40:opP7o
41 30-41:k2oP7Qo
42 29-41:ok2KoQ7o
43 30-40:o11
"""
SHEEP['liechest'] = """
33 28-40:LA10Bo
34 28-40:A11Bo
35 28-40:A10B2o
36 28-40:BA2BA4BAB2o
37 28-40:B2AB2A3B3Co
38 29-40:CB8C2o
39 30-39:C2B2C2B2Co
40 32-33:o2 36-38:o3
"""
