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
# an old brown farm hound: a white muzzle and brows, long drop ears, white feet, a plain red collar with a brass tag. 48x40, feet on row 37. Old is
# the white in his face and how he goes about it; he is never thin, never hurt, and nothing on him may look like a wound. Facing us his back stands
# up behind a low head, in the shade of it, with the forelegs apart under him: a head on top of a column would be a sitting dog. His eyes are dark
# and round with one light each, two px below the brow. Side on: a step from the brow down to the muzzle, a deep chest, thigh and belly one mass.
# Every leg of the walk (pace: H hind, F fore, h f the far ones; 0 to 4 on the ground, 5 to 7 lifted) and of the trot (0 to 2 on the ground, 3 to 5
# lifted) is drawn by itself. The growl is told by the outline: head below the shoulders, hackles up, the tail stiff; from behind the raised hair
# stands in front of his head and hides the collar. The edge: q lit, u inside him, o in the shade. Head and ear are two parts, the ear a beat late
TUCK_PAL = {'o': OUTLINE, 'B': '#3d2a26', 'C': '#5f4235', 'D': '#856247', 'E': '#a98760', 'G': '#857c7a', 'H': '#b9b0a5', 'I': '#e4dccd', 'q': '#765538', 'u': '#4b3324',
            'R': '#7d2a2c', 'r': '#bb453b', 't': '#e6b84e', 'w': '#fffaf0', 'k': '#8a5524', 'm': '#2c2226', 'f': '#b7862f', 'n': '#5b5661', 'g': '#56783a', 'y': '#93ae50'}
TUCK_EDGE = set('oqu')
# his collar and tag after dark, drawn over the same pixels: the moon turns red to maroon and brass to grey, and a dark red mark at his throat
# could be taken for a wound. So at night it is a strap of leather, darker than his coat is light, and the brass is bright
TUCK_NIGHT = {'r': '#a9703f', 'R': '#7a4c30', 't': '#ffd45e'}
TUCK = {}
TUCK['head_E'] = """
12 31-36:q6
13 29-38:q2E4D2o2
14 27-39:q2E5D5o
15 27-40:qC2E4D3H2Do
16 26-41:qC4BD4o2DHqo
17 25-44:qC5BD4koDHq3o2
18 25-46:qC5BD5CH2I4o3
19 25-46:BC5BD4CH7o3
20 25-45:BC5BD3CG2H5Go2
21 25-44:BC5BD2Co10
22 25-43:BC4B2C3G6o3
23 26-40:BC3B2C2o7
24 26-33:BC2B2o3
25 27-30:B4
"""
TUCK['body_E'] = """
16 23-30:q8
17 10-15:q6 20-30:q3E6D2
18 8-30:q2E5Dq4E8D3
19 7-30:oE18D5
20 7-30:oE16D7
21 7-31:qE15D9
22 7-33:qE12D14
23 7-34:qE7D19o
24 7-36:qE5D23o
25 8-36:qE3D24o
26 8-36:qE2D17r6R2o
27 8-35:qE2D17r5R2o
28 8-34:qED8C4D9t2Ho
29 8-33:qD6C11D4Ht2o
30 8-32:oD4C2u2C6u3D4C2o
31 8-13:oD2C2o 17-22:u6 25-31:uD3C2o
"""
TUCK['fore_E'] = """
32..35 26-30:oD2Co
36 26-31:oH3Go
37 27-30:o4
"""
TUCK['tail_E'] = """
18 6-8:q3
19 5-8:qE2D
20 4-7:qE2o
21 3-7:qE2Do
22 3-6:qEDo
23 3-6:qEDo
24 3-6:qDCo
25 3-6:qDCo
26 3-6:qDCo
27 3-5:qDo
28 4-4:o
"""
TUCK['sit_E'] = """
13 19-24:q6
14 17-26:q2E5D3
15 16-27:qE6D5
16 15-27:qE6D6
17 14-27:qE6D7
18 14-28:qE5D9
19 13-28:qE5D10
20 13-30:qE4D13
21 12-33:qE4D16o
22 12-33:qE3D17o
23 11-33:qE3D9r7R2o
24 11-32:qE3D9r6R2o
25 10-32:qE3D14t2H2o
26 10-31:qE2D10CD4H3o
27 9-31:qE2D10C2D4H3o
28 9-31:qED10C3D5C2o
29 8-31:qED4E3D3C3uD4C3o
30 8-30:qD3E5D4C2uD4C2o
31 8-29:qD2E6D4C2uD3C2o
32 8-28:qD2E5D5C2uD2C2o
33 8-28:qD2E5D5C2uD2C2o
34 8-28:oC2D9C3uD2C2o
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
32 3-7:q5
33 2-8:qE3D2o
34 1-8:qE2D3Co
35 1-9:oE3D3Co
36 2-10:o9
"""
TUCK['sit_S'] = """
21 17-30:q2D10o2
22 17-30:or7R5o
23 16-31:or6t2R6o
24 15-32:qE3D3Ht2HD3C3o
25 14-33:qE3D3H6D3C3o
26 13-34:qE4D3H6D3C4o
27 11-36:q2E4CD3H6D3BC4o2
28 10-37:qE5C2ED2H6D3B2C5o
29 9-38:qE6C2ED2uB4uD3B2C6o
30 9-38:qE6C2ED2uB4uD3B2C6o
31 9-38:qE6C2ED2uB4uD3B2C6o
32 9-38:qE6C2ED2uB4uD3B2C6o
33 9-38:qD3E3C2ED2uB4uD3B2C6o
34 9-38:oD5C2uED2uB4uD2CuB2C5o
35 8-39:qH5Go3ED2o2B2o2D2Co3H5Go
36 9-14:o6 16-31:oH4Go4H3G2o 33-38:o6
37 17-21:o5 26-30:o5
"""
TUCK['growlbody_S'] = """
12 20-22:o3 24-25:o2
13 19-27:qC3oC2o2
14 17-31:q2D2C7o4
15 15-32:q2E2D2C6DC4o
16 14-33:qE3D3C5D2C5o
17 13-34:qE3D5C6D2C4o
18 12-35:qE3D3C16o
19 13-34:qE3D2C15o
20 14-33:qE2D2B10C4o
21 14-33:qE2D2B10C4o
22 14-33:qE2D2B10C4o
23 14-33:qE2D2B10C4o
24 14-33:qE2D2B10C4o
25 14-33:qE2D2B10C4o
26 14-33:qE2D2B10C4o
27 14-33:qE2D2B10C4o
28 13-34:qE3D2B10C5o
29 13-34:qE3D2B10C5o
30 12-17:qE3Do 30-35:oC4o
31 12-17:qE3Do 30-35:oC4o
32 11-16:qE3Do 31-36:oC4o
33 11-16:qE3Do 31-36:oC4o
34 10-15:qE3Do 32-37:oC4o
35 9-15:q2E2D2o 32-38:oC4o2
36 8-15:qH4G2o 32-39:oH4G2o
37 9-14:o6 33-38:o6
"""
TUCK['growl_S'] = """
15 21-26:u6
16 19-28:u2E3D3u2
17 18-29:uE5D5u
18 17-30:uE6D6u
19 12-35:qC4uE6D6uC3Bo
20 11-36:qC5Bo2E4D4o2BC4Bo
21 11-36:qC5BE2o2EH2Do2D2BC4Bo
22 11-36:qC5BEwo2H4o2wDBC4Bo
23 11-36:oC5BDH3I4H3DBC4Bo
24 11-36:oC5BH4o4H3GBC4Bo
25 11-35:oC5BH2o6H2GBC4Bo
26 12-35:oC4BHow2ow2ow2oGBC3Bo
27 13-34:oC3BGowm6woGBC2Bo
28 14-33:o5Go2m6o2Go3
29 18-29:oG2o5G3o
30 18-29:oG10o
31 19-28:o10
"""
TUCK['hip_E'] = """
20 9-13:E5
21 9-14:E6
22 9-18:E10
23 8-19:E7D5
24 8-18:E5D6
25 9-18:E3D6C
26 9-18:E2D6C2
27 9-17:E2D6C
28 9-17:ED6C2
29 9-16:D6C2
30 9-14:D4C2
"""
TUCK['farfore_E'] = """
29..35 23-26:oCBo
36 23-27:oG2Bo
37 24-26:o3
"""
TUCK['crouch_E'] = """
17 20-28:q9
18 17-28:q3E6D3
19 14-29:q3E7D6
20 12-29:q2E7D9
21 10-30:q2E7D12
22 9-31:qE7D15
23 8-33:qE6D18o
24 8-33:qE5D19o
25 7-33:qE5D20o
26 7-33:qE4D14r6Ro
27 7-33:qE3D15r6Ro
28 7-33:qE2D10C4D6t2Ho
29 7-33:qE2D9C7D5H2o
30 7-32:qED9C4u5D4Co
31 7-21:qD9C4u 25-31:uD3C2o
32 7-20:qD8C3u2
33 7-18:qD7C2u2
34 7-16:qD6C2o
35 7-16:qD6C2o
36 7-16:qH6G2o
37 8-15:o8
"""
TUCK['lie_E'] = """
24 10-21:q12
25 7-24:q3E9D3q2o
26 5-27:q2E10D8q2o
27 4-29:qE9D14qo
28 3-29:qE8D17o
29 3-30:qE7D19o
30 2-31:qE6D21Co
31 2-31:qE5D9C2D11Co
32 2-32:qE4D9C4D10C2o
33 2-32:qE3D10C5D8C3o
34 2-41:oD13C6D7C3u9o
35 2-41:oD12C8u2D9C2H3Go2
36 3-41:oD5H5G2o10D8C2H3Go2
37 4-16:o13 26-40:o15
"""
TUCK['lid_E'] = """
16 36-37:D2
17 36-37:o2
"""
TUCK['tailup_E'] = """
14 3-5:q3
15 2-5:qE2o
16 2-6:qE2Do
17 3-7:qE2Do
18 3-9:qE2D2q2
19 4-9:oE3D2
20 5-9:o3D2
"""
TUCK['tailmid_E'] = """
18 1-5:q5
19 0-7:qE4Dq2
20 0-7:oD2E2D3
21 1-6:o2D4
22 3-6:o4
"""
TUCK['head_N'] = """
6 20-27:q8
7 18-29:q2E5D3o2
8 17-30:qE6D6o
9 15-32:q2E7D7o2
10 14-33:qC2E7D7C2o
11 13-34:qC3BE6D6BC2Bo
12 13-34:qC3BE6D6BC2Bo
13 13-34:qC3BE6D6BC2Bo
14 13-34:oC3BDE4D7BC2Bo
15 13-34:oC3BD11CBC2Bo
16 13-34:o2C2oCD10CoC2o2
17 15-32:o3r7R5o3
18 17-30:or7R5o
"""
TUCK['tail_N'] = """
18 23-26:CE2C
19 22-28:uE3D2u
20 21-31:uE5D4u
21 21-33:uE7D4u 38-41:q3o
22 22-41:uE7D5u2qE2Do
23 23-40:u2E8D3ED3o
24 25-40:u3E4D8o
25 28-39:o3D8o
26 31-38:o8
"""
TUCK['liecollar_E'] = """
25 25-27:u3
26 24-27:Br2B
27 23-26:Br2B
28 22-25:Br2B
29 22-25:Br2B
30 22-25:BrRB
31 22-25:BrRB
32 22-25:BR2B
33 22-25:BR2B
34 22-25:Bt2B
35 23-24:t2
"""
TUCK['tailmid_N'] = """
18 22-25:CE2C
19 21-26:DE2D2C
20 21-26:DE3DC
21 21-27:DE3D2C
22 21-27:DE3D2C
23 21-27:DE3D2u
24 21-27:uE3D2u
25 21-27:uE3D2u
26 21-27:uE3D2o
27 21-27:oE3D2o
28 21-27:oE3D2o
29 21-27:oE2D2Co
30 21-27:oE2D2Co
31 22-27:oED2Co
32 22-27:oED2Co
33 22-26:oD2Co
34 23-25:oCo
35 24-24:o
"""
TUCK['tailleft_N'] = """
18 21-24:CE2C
19 19-25:uE3D2u
20 16-26:uE5D4u
21 6-9:q4 14-26:qE7D4u
22 6-25:qE2q3E7D6u
23 7-24:qE11D4u2
24 7-22:qE6D6u3
25 8-19:oD8o3
26 9-16:o8
"""
TUCK['sitneck_S'] = """
20 18-19:o2 28-29:o2
"""
TUCK['lie_S'] = """
20 22-33:q12
21 18-36:q4E11Dqo2
22 16-38:q2E14D5o2
23 14-39:q2E14D9o
24 14-40:DE8D7E4D6o
25 14-41:D15E6D5Co
26 14-42:D13CDE6D5C2o
27 14-42:D13CDE5D6C2o
28 14-42:D13CD2E2D8C2o
29 14-42:D13CD12C2o
30 14-42:D12C2D11C3o
31 14-42:D12C3D10C3o
32 14-42:D10C5D9C4o
33 14-42:D9C4D5u8C2o
34 14-42:D9C3BuCD2uE6D2uo2
35 14-42:D9C2BuH3uE2D6C3o
36 14-41:D9CB2oH3GoD3C5o2
37 15-39:o25
"""
TUCK['headlie_S'] = """
21 20-27:q8
22 18-29:q2E5D3qo
23 17-30:qE6D6o
24 15-32:q2E7D7o2
25 14-33:qC2uE6D6uC2o
26 13-34:qC3BE6D6BC2Bo
27 13-34:qC3BE6D6BC2Bo
28 13-34:qC3BEoE2oEDoD2oDBC2Bo
29 13-34:qC3BD2o2H4o2D2BC2Bo
30 13-34:oC3BDH3I4H3DBC2Bo
31 13-34:oC3BH4o4H3GBC2Bo
32 13-34:oC3BGH4o2H3G2BC2Bo
33 13-34:oC3BoG4o2G4oBC2Bo
34 14-33:oCB2o13B2o
35 15-32:o4H4o2H3Go4
36 18-29:oH3Go2H2G2o
37 19-22:o4 25-28:o4
"""
TUCK['eat_E'] = """
17 27-32:q6
18 24-34:E4r2RD2o2
19 24-36:E3r2RD5o2
20 24-38:E3r2RD7o2
21 24-39:E2r2RD5E4Do
22 24-40:D2r2RDB4E3D3o
23 24-41:Dr2RDBC4BED5o
24 24-42:Dr2RDBC4B2D2H2D2o
25 24-43:DrR2DBC4B2D2o2D2Co
26 24-43:rR2D2BC4B2D4CH2o
27 24-43:rR2D2BC3B3CD2CH3o
28 24-43:rR2D2CBC2B3C2DH3Go
29 24-43:rR2DCB5o2C2GH3Go
30 24-43:rR2C8o3GH3Go
31 24-34:rR2C6Do 36-42:o2GH2Go
32 24-33:oR2o7 36-42:B7
33 24-27:ot2o 36-41:kBk2Bk
34 25-26:o2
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
22 23-25:C3
23 25-27:C3
24 26-28:C3
25 27-29:C3
26 28-30:C3
27 28-30:C3
28 28-30:C3
29 28-30:C3
30 28-30:C3
31 28-30:C3
32 28-30:C3
"""
TUCK['forelie_S'] = """
29 10-24:uED11Cu
30 10-24:or8R5o
31 10-24:or5t2R6o
32 10-24:qE2D2Ht2HD3C2o
33 10-24:qED2H6D2C2o
34 10-24:qED2H6D2C2o
35 10-24:qEDuGH4GuDC2o
36 9-25:qH3Go7H3Go
37 10-13:o4 21-24:o4
"""
TUCK['lean_S'] = """
21 37-38:Co
22 20-22:q3 34-38:C4o
23 20-38:qD13C4o
24 20-38:or10R7o
25 19-38:o2r6t2r2R7o
26 17-38:q2E2D5Ht2HD3C5o
27 15-38:q2E4D4H6D3C4o
28 14-38:qE6D4H6D3C4o
29 13-38:qE7D4H5D3C5o
30 12-38:qE6CE2D3uB3uD3C5o
31 11-38:qE6C2E2D3uB3uD3CBC3o
32 10-38:qE6DCuED3uB3uD3CuBC3o
33 9-38:qDE4D2C2uED3uB3uD3CuBC3o
34 9-38:oD5C2u2ED2uB3uD2C2uBC5o
35 8-38:qH6Go3ED2o5D2Co2BH3G2o
36 9-23:o9H4Go 25-38:oH4Go8
37 18-22:o5 26-30:o5
"""
TUCK['headlean_S'] = """
8 24-31:q8
9 22-33:q2E5D3qo
10 20-35:q2E7D5qo
11 18-36:q2E9D7o
12 17-37:qC2E8D8Co
13 16-37:qC3BE6D8BCo
14 16-37:qC3BEoE2oED8BCo
15 15-37:qC3BE3o2E2D2oD2oD2BCo
16 15-37:qC3BE2DH5D2o2D3BCo
17 15-37:qC3BEDH2I4H2D5BCo
18 15-37:oC3BDH3o4H3D4BCo
19 15-37:oC3BDH4o2H4GD3B2o
20 15-37:oC3BDGH3o2H4GD3B2o
21 16-37:oC2BoGoH2o2H2oHGD2CB2o
22 17-37:o5G2o2G2o2G2C3B2o
23 21-37:o2G7o8
24 23-29:o7
"""
TUCK['bowl_empty'] = """
30 36-44:o9
31 34-46:o2B9o2
32 33-47:oIB4n3B4Io
"""
TUCK['halfcollar_E'] = """
17 31-31:o
18 31-31:o
19 28-30:r2R
20 28-30:r2R
21 27-29:r2R
22 27-29:r2R
23 27-29:r2R
24 26-28:r2R
25 26-28:r2R
26 26-28:rR2
27 25-27:rR2
28 25-27:rR2
29 25-27:rR2
30 25-27:rR2
31 25-30:oR2o3
32 25-28:ot2o
33 26-27:o2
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
22 9-13:oED3 25-27:q3
23 9-27:oE2D14Co
24 9-27:or10R7o
25 9-28:or9t2R6o2
26 9-30:oE2D6Ht2HD4C3o2
27 9-32:oE2D5H6D4C4o2
28 9-33:oE2D5H6D4C6o
29 9-34:oE3D5H5D4C7o
30 9-35:oE3D5uB3uD3C2BC6o
31 9-36:oE3CD4uB3uD3C2B2C6o
32 9-37:oE2DCuED3uB3uD3CuBC7o
33 9-38:oED2CuED3uB3uD3CuB2C7o
34 9-38:oD4C2uE2D2uB3uD2Cu2B2C5o
35 9-39:oH4GCo2ED2o5D2Co3GH3G3o
36 9-22:o8H4Go 24-38:oH4Go9
37 17-21:o5 25-29:o5
"""
TUCK['headleanW_S'] = """
8 16-23:q8
9 14-25:q2E5D3qo
10 12-27:q2E7D5o2
11 11-29:qE9D7o2
12 10-30:oCE9D7C2o
13 10-31:oCBE8D6BC2Bo
14 10-31:oCBE8DoD2oDBC2Bo
15 10-32:oCBE2oE2oE2D2o2D3BC2Bo
16 10-32:oCBE3o2E2H5D3BC2Bo
17 10-32:oCBE5H2I4H2D2BC2Bo
18 10-32:oCBE4H3o4H2GDBC2Bo
19 10-32:oCBE3GH4o2H3GDBC2Bo
20 10-32:oCBE3GH4o2H3GDBC2Bo
21 10-31:oCBCD2GHoH2o2H2oGoBC2o
22 10-30:oB2C3G2o2G2o2G2o5
23 10-26:o8G7o2
24 18-24:o7
"""
TUCK['digbody_E'] = """
16 9-17:q9
17 7-19:q2E9q2 24-28:q5
18 5-30:q2E3DE8q4E5D2q
19 4-31:oE2D2E15D7o
20 3-32:oE2DoD2E18D4o
21 3-32:oE2DoD3E15D6o
22 2-32:oE2Do2D7E8D9o
23 2-32:oE2Do2CD23o
24 2-32:oE2Do2CD23o
25 2-32:oD3o2CD5C2D9C2D5o
26 2-5:oD2o 7-32:oD4C3D7C3D7o
27 2-5:oD2o 7-32:oD3C2u2C2D5C2D8o
28 2-4:oDo 7-13:oD3C2o 15-32:u2C2D4CD9
29 2-4:oDo 7-12:oD2C2o 17-31:u2C3D10
30 2-3:o2 6-11:oD3Co 19-30:u2C2D7C
31 6-10:oD2Co 21-30:u10
32 6-10:oD2Co
33 6-10:oD2Co
34 6-10:oD2Co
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
20 29-31:r2R 33-35:q3
21 24-37:D4r2RD2E3qo
22 24-39:D3r2RD2E5Do2
23 24-40:D3r2RB4E3D3o
24 24-41:D2r2RBC4BE2D4o
25 24-42:D2r2RBC4B2D2H2D2o
26 24-43:D2r2RBC4B2D6Co
27 24-44:DrR2DBC4B2D2o2DCH2o
28 24-45:DrR2DBC3B3CD3CH4o
29 24-45:DrR2C2BC2B3C2DCH5o
30 25-46:rR2BCB4o2C3GH4o3
31 25-46:rR2C6Do3G2H3o4
32 24-33:oR2C4o3 37-45:o2G4o3
33 24-31:ot2o5 39-43:o5
34 25-27:oto
35 26-26:o
"""
TUCK['digfore1_E'] = """
27 24-31:D8
28 24-32:D8o
29 24-33:oD7Co
30 25-35:oD8Co
31 27-37:o2D7Co
32 30-39:o2D6Co
33 33-40:oD4H2o
34 34-41:oD2H4o
35 35-41:oHoHoHo
36 36-40:o5
"""
TUCK['digfore2_E'] = """
27 24-31:D8
28 23-31:oD7C
29 22-30:oD6Co
30 21-29:oD6Co
31 20-27:oD5Co
32 19-26:oD4Co2
33 17-24:oD4Co2
34 15-22:oD4Co2
35 14-20:oH3GCo
36 13-19:oH3Go2
37 14-17:o4
"""
TUCK['digback1_E'] = """
28 22-29:B8
29 22-29:oB6o
30 21-28:oB6o
31 20-26:oB5o
32 19-25:oB4o2
33 18-23:oB3o2
34 17-21:oB2o2
35 15-20:oG3Bo
36 15-19:oG2o2
37 16-17:o2
"""
TUCK['digback2_E'] = """
28 26-33:B8
29 26-33:B7o
30 27-35:oB7o
31 28-37:o2B7o
32 30-39:o2B7o
33 32-41:o2B4G3o
34 34-42:o2BG5o
35 35-42:oGoGoGo2
36 36-41:o6
"""
TUCK['warytail_E'] = """
22 5-5:q
23 4-5:qE
24 3-5:qED
25 2-5:qED2
26 2-5:qEDo
27 2-5:qD2o
28 2-5:qD2o
29 2-5:qDCo
30 2-6:qD2Co
31 3-7:oD2Co
32 4-7:oDCo
33 5-6:o2
"""
TUCK['warybody_E'] = """
18 19-27:q9
19 15-28:q4E8D2
20 11-29:q4E11D4
21 8-31:q3E15D6
22 7-32:qE17D7o
23 6-32:qE15D10o
24 5-32:qE13D13o
25 5-32:qE10D16o
26 5-33:qE7D20o
27 5-33:qE5D22o
28 5-33:qE3D8CD8r5R2o
29 5-34:qE2D8C5D5r4R2D2o
30 5-34:qED8C3u4C2D4t2HD3o
31 5-16:qD8C2u 22-34:uCD3t2D4Co
32 5-15:qD7C2o 24-34:uD8Co
33 5-14:oD6C2o 26-36:oBCD6Co
34 5-13:oD5C2o 27-37:oB2oD5Co
35 5-12:oD4C2o 28-38:oB2o2D4Co
36 6-13:oH5Go 29-40:oG3o2H4Go
37 7-12:o6 30-32:o3 35-39:o5
"""
TUCK['warytail_N'] = """
20 22-25:CEDC
21 22-25:uEDu
22 22-25:uEDu
23 22-26:uE2Du
24 22-26:uE2Du
25 22-26:uE2Du
26 22-26:uE2Du
27 22-26:uE2Du
28 23-26:uEDu
29 23-26:uD2u
30 23-26:uDCu
31 23-26:oC2o
32 23-25:oCo
33 23-24:o2
"""
TUCK['lietail_E'] = """
31 1-2:q2
32 1-3:qDo
33 1-4:qEDo
34 1-5:qE2Do
35 1-13:oDE3u8
36 2-14:oDE9Du
37 3-14:o2D9o
38 5-13:o9
"""
TUCK['lietail2_E'] = """
29 13-14:u2
30 11-15:u2EDu
31 1-2:q2 10-15:uE2D2u
32 1-3:qDo 8-14:u2E2D2u
33 1-4:qEDo 6-13:u2E3Du2
34 1-12:qE2DuE3D2u2
35 1-11:oDE5D2u2
36 2-10:oDE2D3o2
37 3-8:o6
"""
TUCK['leafhead_E'] = """
12 31-36:q6
13 29-38:q2E4D2o2
14 27-39:q2E5D5o
15 27-40:qC2E4D3H2Do
16 26-41:qC4BD4o2DHqo
17 25-44:qC5BD4koDHq3o2
18 25-46:qC5BD5CH2I4o3
19 25-46:BC5BD4CH7o3
20 25-45:BC5BD3CG2H5Go2
21 25-44:BC5BD2Co3y4o3
22 25-45:BC4B2C3oy3g4o3
23 26-46:BC3B2C2oy2g2G3Hog2o
24 26-42:BC2B2o4y2goG3o 44-46:ogo
25 27-30:B4 34-42:oy2go5 44-46:ogo
26 34-38:oy2go 44-46:ogo
27 34-38:oy2go 45-46:o2
28 34-38:oyg2o
29 35-38:oygo
30 35-38:oygo
31 36-37:o2
"""
TUCK['leafhead_S'] = """
12 21-26:u6
13 19-28:u2E3D3u2
14 18-29:uE5D5u
15 15-32:q2BE6D6Bo2
16 14-33:qC2BE6D6BC2o
17 13-34:qC3BE6D6BC2Bo
18 13-34:qC3BE2woE2D2woD2BC2Bo
19 13-34:qC3BE2o2EH2Do2D2BC2Bo
20 13-34:qC3BH2o2I4o2HDBC2Bo
21 13-34:oC3BH4o4H3GBC2Bo
22 13-34:oC3BH4o4H3GBC2Bo
23 13-34:oC3BGH4o2H3G2BC2Bo
24 14-33:oCo16Bo
25 13-34:o2y10g8o2
26 11-36:o2y6g16o2
27 10-37:oy3g3o3GH6Go3g6o
28 10-16:oyg2o3 20-27:o8 31-37:o3g3o
29 10-13:og2o 34-37:og2o
30 11-12:o2 35-36:o2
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
TUCK['face_S'] = """
12 21-26:u6
13 19-28:u2E3D3u2
14 18-29:uE5D5u
15 15-32:q2BE6D6Bo2
16 14-33:qC2BE6D6BC2o
17 13-34:qC3BE2o2E2D2o2D2BC2Bo
18 13-34:qC3BE2woE2D2woD2BC2Bo
19 13-34:qC3BE2o2EH2Do2D2BC2Bo
20 13-34:qC3BH2o2I4o2HDBC2Bo
21 13-34:oC3BH4o4H3GBC2Bo
22 13-34:oC3BH4o4H3GBC2Bo
23 13-34:oC3BGH4o2H3G2BC2Bo
24 14-33:oC2oGHoH2o2H2oG2oCBo
25 15-32:o4GHo2G2o2G2o4
26 19-28:o2G6o2
27 21-26:o6
"""
TUCK['wag_S'] = """
4 31-32:qo
5 30-33:qD2o
6 29-33:qD2Co
7 28-32:qD2Co
8 27-31:qD2Co
9 26-30:qD2Co
10 26-29:DC2o
"""
TUCK['growlhead2_N'] = """
9 20-27:q8
10 18-29:q2E5D3o2
11 14-33:q3E7D7o3
12 13-34:qC2qE7D7oC2o
13 12-35:qC3BE6D8BC2Bo
14 12-35:oC3BDE4D9BC2Bo
15 13-34:oC2oD6C8oCBo
16 14-32:o3C5D3C5o3
17 16-31:o2r8R4o2
18 16-31:or9R5o
19 17-30:o14
"""
TUCK['growlrump_N'] = """
19 20-27:C8
20 15-32:qE4C7BD4o
21 14-33:qE5C7BD5o
22 14-33:qE6C7BD4o
23 13-34:qE6C7BD5Co
24 13-34:qE8C4BD6Co
25 12-35:qE8C6BD6Co
26 12-35:qE10C3BD7Co
27 12-35:qE9C4BD7Co
28 12-35:qE10D10C2o
29 12-35:qE9D11C2o
30 12-35:qE6D2C8D3C3o
31 12-35:qE4D2CuB2u2B2uCD3C3o
32 12-22:qE3D2CoB2o 25-35:oB2oD4C2o
33 12-22:qE3DCo2B2o 25-35:oB2o2D3C2o
34 12-22:qE3DCo2B2o 25-35:oB2o2D3C2o
35 11-17:qE3DCo 19-22:oG2o 25-28:oG2o 30-36:oD3C2o
36 10-17:qH5Go 20-21:o2 26-27:o2 30-37:oH4G2o
37 11-16:o6 31-36:o6
"""
TUCK['stiff_N'] = """
26 22-26:DE2CB
27 21-26:oE2DCo
28 21-26:oE2DCo
29 21-26:oE2DCo
30 21-26:oE2DCo
31 22-26:oEDCo
32 22-26:oEDCo
33 22-26:oD2Co
34 23-25:oCo
35 24-24:o
"""
TUCK['trotH0'] = """
29 9-16:D7C
30 8-17:oD7Cu
31 8-18:oD7C2u
32 9-18:oD6C2o
33 9-16:qD4C2o
34 10-16:qD3C2o
35 12-17:qD3Co
36 14-19:qH3Go
37 15-18:o4
"""
TUCK['trotH1'] = """
30 8-17:oD6C2u
31 8-16:oD5C2u
32 8-15:oD4C2o
33 7-14:qD4Co2
34 7-12:qD3Co
35 8-12:qD2Co
36 8-13:qH3Go
37 9-12:o4
"""
TUCK['trotH2'] = """
29 8-16:D7C2
30 7-17:qD7C2u
31 6-15:qD6C2u
32 5-13:qD5C2o
33 4-11:qD4C2o
34 3-8:qD3Co
35 2-7:qD3Co
36 3-7:qH2Go
37 4-6:o3
"""
TUCK['trotH3'] = """
28 8-15:D8
29 7-16:qD7C2
30 6-16:qD7C2u
31 4-14:qD7C2u
32 3-12:qD5C2o2
33 2-9:qD4Co2
34 1-6:qD3Co
35 0-4:oH2Co
36 1-3:o3
"""
TUCK['trotH4'] = """
30 8-17:oD6C2u
31 8-17:oD6C2u
32 9-16:oD5Co
33 10-16:oD4Co
34 12-17:qH3Go
35 13-16:o4
"""
TUCK['trotH5'] = """
29 8-16:D7C2
30 8-17:oD7Cu
31 9-18:oD7Cu
32 11-18:oD5Co
33 12-18:oD4Co
34 13-18:oD3Co
35 14-19:qH3Go
36 15-18:o4
"""
TUCK['trotF0'] = """
30 25-32:D7C
31 25-34:uD6C2o
32 26-34:uD6Co
33 27-34:oD5Co
34 29-35:oD4Co
35 30-36:oD4Co
36 32-37:oH3Go
37 33-36:o4
"""
TUCK['trotF1'] = """
31 25-32:uD4C2o
32 26-31:oD3Co
33 26-31:oD3Co
34 26-31:oD3Co
35 26-30:oD2Co
36 26-31:oH3Go
37 27-30:o4
"""
TUCK['trotF2'] = """
30 24-31:D7C
31 23-31:uD6Co
32 22-29:oD5Co
33 22-28:oD4Co
34 21-26:oD3Co
35 20-25:oD3Co
36 21-25:oH2Go
37 22-24:o3
"""
TUCK['trotF3'] = """
31 23-31:uD6Co
32 22-29:oD5Co
33 21-27:oD4Co
34 20-25:oD3Co
35 19-23:oH2Co
36 20-22:o3
"""
TUCK['trotF4'] = """
31 25-32:uD4C2o
32 26-32:oD4Co
33 26-32:oD4Co
34 24-30:oH2D2Co
35 25-29:o5
"""
TUCK['trotF5'] = """
30 25-32:D7C
31 25-34:uD7Co
32 27-35:oD6Co
33 29-36:oD5Co
34 31-36:oD3Co
35 33-37:oH2Go
36 34-36:o3
"""
TUCK['troth0'] = """
29 12-17:oC3Bo
30 13-18:oC3Bo
31 13-18:oC3Bo
32 14-18:oC2Bo
33 15-19:oC2Bo
34 15-19:oC2Bo
35 16-20:oC2Bo
36 17-21:oG2Bo
37 18-20:o3
"""
TUCK['troth1'] = """
29 10-15:oC3Bo
30 10-15:oC3Bo
31 10-15:oC3Bo
32 10-14:oC2Bo
33 9-13:oC2Bo
34 9-13:oC2Bo
35 10-14:oC2Bo
36 11-15:oG2Bo
37 12-14:o3
"""
TUCK['troth2'] = """
29 10-16:oC4Bo
30 9-15:oC4Bo
31 8-14:oC4Bo
32 7-12:oC3Bo
33 6-11:oC3Bo
34 5-9:oC2Bo
35 5-9:oC2Bo
36 6-9:oGBo
37 7-8:o2
"""
TUCK['troth3'] = """
29 10-16:oC4Bo
30 9-15:oC4Bo
31 7-13:oC4Bo
32 6-11:oC3Bo
33 4-9:oC3Bo
34 3-7:oGCBo
35 4-6:o3
"""
TUCK['troth4'] = """
29 11-16:oC3Bo
30 12-17:oC3Bo
31 12-17:oC3Bo
32 12-16:oC2Bo
33 12-16:oC2Bo
34 13-17:oG2Bo
35 14-16:o3
"""
TUCK['troth5'] = """
29 12-17:oC3Bo
30 13-19:oC4Bo
31 14-20:oC4Bo
32 15-20:oC3Bo
33 16-20:oC2Bo
34 17-21:oC2Bo
35 18-22:oG2Bo
36 19-21:o3
"""
TUCK['trotf0'] = """
29 23-28:oC3Bo
30 24-29:oC3Bo
31 25-30:oC3Bo
32 26-31:oC3Bo
33 27-31:oC2Bo
34 28-32:oC2Bo
35 29-33:oC2Bo
36 30-34:oG2Bo
37 31-33:o3
"""
TUCK['trotf1'] = """
29 23-27:oC2Bo
30 23-27:oC2Bo
31 23-27:oC2Bo
32 23-27:oC2Bo
33 23-27:oC2Bo
34 23-27:oC2Bo
35 23-27:oC2Bo
36 24-28:oG2Bo
37 25-27:o3
"""
TUCK['trotf2'] = """
29 23-28:oC3Bo
30 22-27:oC3Bo
31 21-26:oC3Bo
32 21-25:oC2Bo
33 20-24:oC2Bo
34 19-23:oC2Bo
35 18-22:oC2Bo
36 19-22:oGBo
37 20-21:o2
"""
TUCK['trotf3'] = """
29 23-28:oC3Bo
30 22-27:oC3Bo
31 21-26:oC3Bo
32 20-24:oC2Bo
33 19-23:oC2Bo
34 18-22:oGCBo
35 19-21:o3
"""
TUCK['trotf4'] = """
29 23-27:oC2Bo
30 24-28:oC2Bo
31 24-28:oC2Bo
32 24-28:oC2Bo
33 23-27:oC2Bo
34 22-26:oG2Bo
35 23-25:o3
"""
TUCK['trotf5'] = """
29 24-30:oC4Bo
30 25-31:oC4Bo
31 27-32:oC3Bo
32 28-33:oC3Bo
33 30-34:oC2Bo
34 31-35:oC2Bo
35 32-36:oG2Bo
36 33-35:o3
"""
TUCK['bare_E'] = """
12 31-36:q6
13 29-38:q2E4D2o2
14 27-39:q2E5D5o
15 27-40:qE6D3H2Do
16 26-41:qE5D4o2DHqo
17 25-44:E6D5koDHq3o2
18 25-46:E6D6CH2I4o3
19 25-46:E4D7CH7o3
20 25-45:E3D7CG2H5Go2
21 25-44:D9Co10
22 25-43:D7C3G6o3
23 26-40:D6C2o7
24 26-33:D5o3
"""
TUCK['ear_E'] = """
15 27-29:qC2
16 26-31:qC4B
17 25-31:qC5B
18 25-31:qC5B
19 25-31:BC5B
20 25-31:BC5B
21 25-31:BC5B
22 25-31:BC4B2
23 26-31:BC3B2
24 26-30:BC2B2
25 27-30:B4
"""
TUCK['earback_E'] = """
15 27-29:qC2
16 26-31:qC4B
17 25-31:qC5B
18 25-31:qC5B
19 24-30:BC5B
20 24-30:BC5B
21 23-29:BC5B
22 23-29:BC4B2
23 23-28:BC3B2
24 24-27:BCB2
25 25-26:B2
"""
TUCK['earfwd_E'] = """
15 27-29:qC2
16 26-31:qC4B
17 25-31:qC5B
18 25-31:qC5B
19 26-32:BC5B
20 26-32:BC5B
21 26-32:BC5B
22 27-32:BC4B
23 27-32:BC3B2
24 28-32:BC2B2
25 29-32:B4
"""
TUCK['growllow_E'] = """
12 1-2:q2
13 0-4:qE2q2
14 0-6:oE4q2
15 1-8:o2DE3q2
16 3-10:oD2E3q2
17 4-27:o2D2E3q4C4D2C5oq
18 6-28:o2DE7C10D2o
19 7-30:oqE10CE2C2ECD4o
20 9-32:qE14D7o2
21 9-33:qE11D8r2D2o
22 9-33:qE3D16r2D3
23 8-33:qE2D17Cr2D3
24 8-33:qED18Cr2D3
25 8-33:qD7C2D10Cr2D3
26 8-33:qD7C3D9Cr2C2D
27 8-33:qD6C5D8Cr2C2D
28 8-33:qD6C7D6CR2C3
29 8-33:qD5CB4u3C2D4CR2C3
30 7-18:qD4C2oB3o 22-33:uC2D4R2C2o
31 6-17:qD3C2o3B2o 22-32:oB3D4t2o
32 5-11:qD2Co3 14-17:oB2o 22-32:oB3o2D2t2o
33 5-8:qDCo 14-17:oB2o 22-26:oB3o 28-33:oD3Co
34 5-8:qDCo 14-17:oB2o 22-26:oB3o 28-33:oD3Co
35 5-9:qD2o2 14-17:oB2o 22-26:oB3o 29-34:oD3Co
36 5-10:qH3Go 14-18:oG3o 22-27:oG4o 29-35:oH4Go
37 6-9:o4 15-17:o3 23-26:o4 30-34:o5
"""
TUCK['spikes_E'] = """
14 18-20:o3
15 16-24:o2C3o4
16 15-26:oC4D2C4o
"""
TUCK['growlheadlow_E'] = """
17 33-38:q6
18 31-39:q2E5Do
19 31-40:qE6D2o
20 31-41:E5C3D2o
21 31-45:E2C5oH2Dq2o2
22 31-46:C4B2o2Do2H3o2
23 31-47:BC2B2D4wkoH2o3
24 31-47:B3D7C2H2o3
25 33-46:D5CG2o6
26 33-46:D4CG2ow2ow2o
27 34-45:C2G9o
28 33-45:o13
"""
TUCK['chest_S'] = """
9 21-26:q6
10 19-28:q2D3C3o2
11 18-29:qD3C7o
12 18-29:qD2C8o
13 17-30:qD2C10o
14 17-30:qD2C10o
15 17-30:qDC11o
16 17-30:qDC11o
24 14-33:qE9D8Co
25 14-33:qE9D8Co
26 14-33:qE9D8Co
27 14-33:qE3r6R6D2Co
28 14-33:qE3Dr4t2R4D3Co
29 14-33:qE3D2H3t2H3D4Co
30 14-33:qE3D2H7GD4Co
31 19-28:CH7GC
32 20-27:uGH4Gu
33 21-26:u6
"""
TUCK['foreL_S'] = """
27 14-19:qE2D2u
28 14-19:qE2D2u
29 14-19:qE2D2u
30 14-19:qE2D2u
31 14-19:qE2D2u
32 14-19:qE2D2u
33 14-19:qE2D2u
34 14-19:qE2D2u
35 14-19:qE2D2o
36 13-19:qH4Go
37 14-18:o5
"""
TUCK['foreR_S'] = """
27 28-33:uD3Co
28 28-33:uD3Co
29 28-33:uD3Co
30 28-33:uD3Co
31 28-33:uD3Co
32 28-33:uD3Co
33 28-33:uD3Co
34 28-33:uD3Co
35 28-33:oD3Co
36 28-34:oH4Go
37 29-33:o5
"""
TUCK['liftL_S'] = """
27 14-19:qE2D2u
28 14-19:qE2D2u
29 14-19:qE2D2u
30 13-19:qE3D2u
31 13-19:qE3D2o
32 13-19:oDC3Do
33 13-19:qH4Go
34 12-19:qH5Go
35 12-19:oHoHoHGo
36 13-18:o6
"""
TUCK['liftR_S'] = """
27 28-33:uD3Co
28 28-33:uD3Co
29 28-33:uD3Co
30 28-34:uED3Co
31 28-34:oED3Co
32 28-34:oDC3Do
33 28-34:oH4Go
34 28-35:oH5Go
35 28-35:oHoHoHGo
36 29-34:o6
"""
TUCK['hindL_S'] = """
28 19-22:oB2o
29 19-22:oB2o
30 19-22:oB2o
31 19-22:oB2o
32 19-22:oB2o
33 19-22:oB2o
34 19-22:oB2o
35 19-22:oG2o
36 20-21:o2
"""
TUCK['hindR_S'] = """
28 25-28:oB2o
29 25-28:oB2o
30 25-28:oB2o
31 25-28:oB2o
32 25-28:oB2o
33 25-28:oB2o
34 25-28:oB2o
35 25-28:oG2o
36 26-27:o2
"""
TUCK['rump_N'] = """
19 16-31:q2E6D6o2
20 15-32:qE8D8o
21 14-33:qE9D8Co
22 14-33:qE9D8Co
23 13-34:qE10D9Co
24 13-34:qE10D9Co
25 12-35:qE11D10Co
26 12-35:qE11D10Co
27 12-35:qE10D10C2o
28 12-35:qE10D10C2o
29 12-35:qE9D11C2o
30 12-35:qE6D2C8D3C3o
31 13-19:E4DCu 28-34:uCD3C2
32 19-19:u 28-28:u
"""
TUCK['hindL_N'] = """
28 13-18:qE2DCo
29 13-18:qE2DCo
30 13-18:qE2DCo
31 12-18:qE3DCo
32 13-18:qE2DCo
33 13-18:qE2DCo
34 13-18:qE2DCo
35 13-18:qE2DCo
36 12-17:qH3Go
37 13-16:o4
"""
TUCK['hindR_N'] = """
28 29-34:oD2C2o
29 29-34:oD2C2o
30 29-34:oD2C2o
31 29-35:oD3C2o
32 29-34:oD2C2o
33 29-34:oD2C2o
34 29-34:oD2C2o
35 29-34:oD2C2o
36 30-35:oH2G2o
37 31-34:o4
"""
TUCK['hliftL_N'] = """
28 13-18:qE2DCo
29 13-18:qE2DCo
30 13-18:qE2DCo
31 12-18:qE3DCo
32 13-18:qE2DCo
33 13-18:qE2DCo
34 13-18:qGCGCo
35 13-17:oC3o
36 14-16:o3
"""
TUCK['hliftR_N'] = """
28 29-34:oD2C2o
29 29-34:oD2C2o
30 29-34:oD2C2o
31 29-35:oD3C2o
32 29-34:oD2C2o
33 29-34:oD2C2o
34 29-34:oGCGCo
35 30-34:oC3o
36 31-33:o3
"""
TUCK['foreL_N'] = """
28 19-22:oB2o
29 19-22:oB2o
30 19-22:oB2o
31 19-22:oB2o
32 19-22:oB2o
33 19-22:oB2o
34 19-22:oB2o
35 19-22:oG2o
36 20-21:o2
"""
TUCK['foreR_N'] = """
28 25-28:oB2o
29 25-28:oB2o
30 25-28:oB2o
31 25-28:oB2o
32 25-28:oB2o
33 25-28:oB2o
34 25-28:oB2o
35 25-28:oG2o
36 26-27:o2
"""
TUCK['neck_N'] = """
17 17-30:oC12o
18 17-30:oC12o
19 17-30:oC12o
"""
TUCK['paceH0'] = """
30 8-17:oD6C2u
31 9-17:oD5C2u
32 10-17:oD4C2o
33 10-16:oD4Co
34 10-15:qD3Co
35 11-15:qD2Co
36 12-17:qH3Go
37 13-16:o4
"""
TUCK['paceH1'] = """
30 8-17:oD6C2u
31 8-16:oD5C2u
32 9-16:oD4C2o
33 9-15:oD4Co
34 9-14:qD3Co
35 10-14:qD2Co
36 10-15:qH3Go
37 11-14:o4
"""
TUCK['paceH2'] = """
30 8-17:oD6C2u
31 8-16:oD5C2u
32 8-15:oD4C2o
33 7-14:qD4Co2
34 7-12:qD3Co
35 8-12:qD2Co
36 8-13:qH3Go
37 9-12:o4
"""
TUCK['paceH3'] = """
30 7-16:oD6C2u
31 7-15:oD5C2u
32 6-14:oD5C2o
33 5-12:qD4Co2
34 5-10:qD3Co
35 5-9:qD2Co
36 6-11:qH3Go
37 7-10:o4
"""
TUCK['paceH4'] = """
30 7-16:qD6C2u
31 6-15:qD6C2u
32 5-13:qD5C2o
33 4-11:qD4Co2
34 3-8:qD3Co
35 3-7:qD2Co
36 4-9:qH3Go
37 5-8:o4
"""
TUCK['paceH5'] = """
30 7-16:qD6C2u
31 6-15:qD6C2u
32 5-13:qD5C2o
33 5-12:qD4Co2
34 6-10:qD2Co
35 7-11:qH2Go
36 8-10:o3
"""
TUCK['paceH6'] = """
30 8-17:oD6C2u
31 8-16:oD5C2u
32 8-15:oD5Co
33 8-14:qD4Co
34 8-13:qH3Go
35 9-12:o4
"""
TUCK['paceH7'] = """
30 8-17:oD7Cu
31 9-17:oD5C2u
32 9-16:oD4C2o
33 9-15:oD4Co
34 9-14:qD3Co
35 10-15:qH3Go
36 11-14:o4
"""
TUCK['paceF0'] = """
30 25-32:D7C
31 25-33:uD5C2o
32 26-32:oD4Co
33 27-32:oD3Co
34 28-33:oD3Co
35 29-33:oD2Co
36 30-35:oH3Go
37 31-34:o4
"""
TUCK['paceF1'] = """
31 25-33:uD5C2o
32 26-31:oD3Co
33 26-31:oD3Co
34 27-31:oD2Co
35 27-31:oD2Co
36 28-33:oH3Go
37 29-32:o4
"""
TUCK['paceF2'] = """
31 25-32:uD4C2o
32 26-31:oD3Co
33 26-31:oD3Co
34 26-31:oD3Co
35 26-30:oD2Co
36 26-31:oH3Go
37 27-30:o4
"""
TUCK['paceF3'] = """
31 24-31:uD5Co
32 25-30:oD3Co
33 25-30:oD3Co
34 24-29:oD3Co
35 24-28:oD2Co
36 24-29:oH3Go
37 25-28:o4
"""
TUCK['paceF4'] = """
30 24-31:D7C
31 24-31:uD5Co
32 24-30:oD4Co
33 23-28:oD3Co
34 22-27:oD3Co
35 22-26:oD2Co
36 22-27:oH3Go
37 23-26:o4
"""
TUCK['paceF5'] = """
31 24-31:uD5Co
32 24-30:oD4Co
33 24-29:oD3Co
34 24-28:oD2Co
35 25-29:oH2Go
36 26-28:o3
"""
TUCK['paceF6'] = """
31 25-32:uD4C2o
32 26-32:oD4Co
33 26-31:oD3Co
34 26-31:oH2DCo
35 26-30:o5
"""
TUCK['paceF7'] = """
31 25-33:uD5C2o
32 26-32:oD4Co
33 27-32:oD3Co
34 28-33:oD3Co
35 28-33:oH3Go
36 29-32:o4
"""
TUCK['paceh0'] = """
29 12-17:oC3Bo
30 12-17:oC3Bo
31 13-17:oC2Bo
32 13-17:oC2Bo
33 13-17:oC2Bo
34 13-17:oC2Bo
35 14-18:oC2Bo
36 15-19:oG2Bo
37 16-18:o3
"""
TUCK['paceh1'] = """
29 11-16:oC3Bo
30 11-16:oC3Bo
31 12-16:oC2Bo
32 12-16:oC2Bo
33 11-15:oC2Bo
34 11-15:oC2Bo
35 12-16:oC2Bo
36 13-17:oG2Bo
37 14-16:o3
"""
TUCK['paceh2'] = """
29 10-15:oC3Bo
30 10-15:oC3Bo
31 10-15:oC3Bo
32 10-14:oC2Bo
33 9-13:oC2Bo
34 9-13:oC2Bo
35 10-14:oC2Bo
36 11-15:oG2Bo
37 12-14:o3
"""
TUCK['paceh3'] = """
29 10-15:oC3Bo
30 9-14:oC3Bo
31 9-14:oC3Bo
32 8-12:oC2Bo
33 7-11:oC2Bo
34 7-11:oC2Bo
35 8-12:oC2Bo
36 9-13:oG2Bo
37 10-12:o3
"""
TUCK['paceh4'] = """
29 10-15:oC3Bo
30 9-14:oC3Bo
31 8-13:oC3Bo
32 7-12:oC3Bo
33 6-10:oC2Bo
34 5-9:oC2Bo
35 6-10:oC2Bo
36 7-11:oG2Bo
37 8-10:o3
"""
TUCK['paceh5'] = """
29 10-15:oC3Bo
30 9-14:oC3Bo
31 8-13:oC3Bo
32 8-12:oC2Bo
33 8-12:oC2Bo
34 9-13:oGCBo
35 10-12:o3
"""
TUCK['paceh6'] = """
29 11-16:oC3Bo
30 11-16:oC3Bo
31 11-15:oC2Bo
32 11-15:oC2Bo
33 10-14:oC2Bo
34 11-15:oG2Bo
35 12-14:o3
"""
TUCK['paceh7'] = """
29 12-17:oC3Bo
30 12-17:oC3Bo
31 13-17:oC2Bo
32 13-17:oC2Bo
33 12-16:oC2Bo
34 12-16:oC2Bo
35 13-17:oG2Bo
36 14-16:o3
"""
TUCK['pacef0'] = """
29 23-27:oC2Bo
30 24-28:oC2Bo
31 24-28:oC2Bo
32 25-29:oC2Bo
33 26-30:oC2Bo
34 26-30:oC2Bo
35 27-31:oC2Bo
36 28-32:oG2Bo
37 29-31:o3
"""
TUCK['pacef1'] = """
29 23-27:oC2Bo
30 23-27:oC2Bo
31 24-28:oC2Bo
32 24-28:oC2Bo
33 25-29:oC2Bo
34 25-29:oC2Bo
35 25-29:oC2Bo
36 26-30:oG2Bo
37 27-29:o3
"""
TUCK['pacef2'] = """
29 23-27:oC2Bo
30 23-27:oC2Bo
31 23-27:oC2Bo
32 23-27:oC2Bo
33 23-27:oC2Bo
34 23-27:oC2Bo
35 23-27:oC2Bo
36 24-28:oG2Bo
37 25-27:o3
"""
TUCK['pacef3'] = """
29 23-27:oC2Bo
30 23-27:oC2Bo
31 22-26:oC2Bo
32 22-26:oC2Bo
33 21-25:oC2Bo
34 21-25:oC2Bo
35 21-25:oC2Bo
36 22-26:oG2Bo
37 23-25:o3
"""
TUCK['pacef4'] = """
29 23-27:oC2Bo
30 22-26:oC2Bo
31 22-26:oC2Bo
32 21-25:oC2Bo
33 20-24:oC2Bo
34 20-24:oC2Bo
35 19-23:oC2Bo
36 20-24:oG2Bo
37 21-23:o3
"""
TUCK['pacef5'] = """
29 23-27:oC2Bo
30 22-26:oC2Bo
31 22-26:oC2Bo
32 21-25:oC2Bo
33 21-25:oC2Bo
34 22-26:oGCBo
35 23-25:o3
"""
TUCK['pacef6'] = """
29 23-27:oC2Bo
30 23-27:oC2Bo
31 24-28:oC2Bo
32 24-28:oC2Bo
33 23-27:oC2Bo
34 24-28:oG2Bo
35 25-27:o3
"""
TUCK['pacef7'] = """
29 23-27:oC2Bo
30 24-28:oC2Bo
31 24-28:oC2Bo
32 25-29:oC2Bo
33 25-29:oC2Bo
34 26-30:oC2Bo
35 26-30:oG2Bo
36 27-29:o3
"""
TUCK['faceup_S'] = """
12 21-26:q6
13 19-28:q2E3D3o2
14 18-29:qE5D5o
15 15-32:q2BE6D6Bo2
16 14-33:qC2BE6D6BC2o
17 13-34:qC3BE2o2E2D2o2D2BC2Bo
18 13-34:qC3BE2woE2D2woD2BC2Bo
19 13-34:qC3BE2o2EH2Do2D2BC2Bo
20 13-34:qC3BH2o2I4o2HDBC2Bo
21 13-34:oC3BH4o4H3GBC2Bo
22 13-34:oC3BH4o4H3GBC2Bo
23 13-34:oC3BGH4o2H3G2BC2Bo
24 14-33:oC2oGHoH2o2H2oG2oCBo
25 15-32:o4GHo2G2o2G2o4
26 19-28:o2G6o2
27 21-26:o6
"""
TUCK['waryfar_E'] = """
28 15-19:oC2Bo
29 15-19:oC2Bo
30 15-19:oC2Bo
31 15-19:oC2Bo
32 15-19:oC2Bo
33 15-19:oC2Bo
34 15-19:oC2Bo
35 16-20:oC2Bo
36 17-21:oG2Bo
37 18-20:o3
"""
TUCK['hole_E'] = """
36 29-41:uB11u
37 28-42:uBm11Bu
38 29-41:o13
"""
TUCK['clods1_E'] = """
27 42-43:u2
28 41-43:uCo
29 42-43:o2
31 45-46:uC
32 45-46:o2
33 43-43:u
"""
TUCK['clods2_E'] = """
24 41-42:u2
25 41-42:o2
27 44-46:uCu
28 44-46:o3
30 40-40:u
32 46-47:uC
33 46-47:o2
"""
TUCK['pile1_E'] = """
35 43-45:u3
36 42-46:uC3u
37 41-46:uC4u
38 41-46:o6
"""
TUCK['pile2_E'] = """
34 43-45:u3
35 42-46:uC3u
36 41-46:uCBC2u
37 41-46:uC4u
38 41-46:o6
"""
TUCK['gbelly_E'] = """
29 8-34:qD6C10D5R2C2o
30 8-34:oD6Cu10D5R2Co
"""
TUCK['gtag_E'] = """
31 30-31:t2
32 30-31:t2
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


# ---------------------------------------------------------------- Ezra's horse: a bay mare, heavy in the leg, with a white blaze and four white feet
# L A B C her coat, from its lit top to its shade; M m her black mane and tail; W w v x the white of her blaze and feet; g G n the muzzle; h H the hooves; r y the halter
# and its rings; e i the eye; z the ribbons in her mane, for the last evening (until somebody ties them in, more mane). The edge: q lit, o in the shade, u under her
HORSE_PAL = {'L': '#b57849', 'A': '#935b3d', 'B': '#704435', 'C': '#4f3232', 'q': '#7d4d36', 'o': '#291d26', 'u': '#3e2a2f', 'M': '#352d39', 'm': '#5a4d5c', 'W': '#efe6d8', 'w': '#cbbeb6', 'v': '#968c96', 'x': '#6c6470', 'H': '#54494f', 'h': '#80746f', 'G': '#94838a', 'g': '#b8a69c', 'n': '#4b3c46', 'e': '#1b1620', 'i': '#fdf6e3', 'r': '#6b4a38', 'R': '#4a332e', 'y': '#dba844', 'z': '#352d39'}
HORSE_COATS = {'plain': {}, 'ribbons': {'z': '#8db3c6'}}
HORSE_EDGE = set('oqu')
HORSE = {}
HORSE['body'] = """
22 18-25:q8
23 16-28:q2L8q3
24 15-32:qL13q4 42-48:q7
25 14-51:qL18q9L9o
26 14-53:qL38o
27 13-54:qL38A2o
28 13-55:qL37A4o
29 13-56:qL14A6L14A8o
30 13-57:qL13A10L11A9o
31 13-57:qL12A12L9A10o
32 13-57:qL11A14L7A11o
33 13-57:qL10A16L5AL5A6o
34 13-57:qL8A19L3AL5A6Bo
35 13-57:qL9A22L4A5B3o
36 13-57:qL8A6B2A15L5A2B5o
37 13-56:qL8A6B2A16L5B5o
38 14-55:qL6A6B3A17L4B4o
39 14-55:qAL4A7B3A17L3B5o
40 14-55:qA11B6A13B10o
41 14-54:qA10B9A8B12o
42 14-53:oA10B28o
43 15-52:oA9B27o
44 15-51:oA9B7C14B5o
45 15-49:oA8Bu3C17B4u
46 28-46:u2C15u2
47 31-43:u13
"""
HORSE['tail'] = """
25 12-14:q3
26 10-14:q2mM2
27 9-14:qmM4
28 8-14:qmM4o
29 8-14:qmz3Mo
30 8-13:qmz2Mo
31 7-13:qmM4o
32 7-13:qmM4o
33 7-13:qm2M3o
34 7-13:qmM4o
35 7-13:qmM4o
36 7-13:qm2M3o
37 7-13:qmM4o
38 7-13:qmMmM2o
39 7-13:qmMmM2o
40 7-13:qmMmM2o
41 7-13:qmMmM2o
42 7-13:qmM2mMo
43 7-13:qmM2mMo
44 8-14:qM2mM2o
45 8-13:qM2mMo
46 8-13:qM2mMo
47 8-13:oM4o
48 9-13:oM3o
49 9-12:oM2o
50 10-12:oMo
51 10-11:o2
"""
HORSE['hind'] = """
43 17-25:A7B2
44 15-26:oA8B3
45 15-26:oA8B3
46 15-27:oA9B2o
47 15-26:oA8B2o
48 15-25:oA7B2o
49 15-24:qA6B2o
50 14-22:qA5B2o
51 13-21:qA5B2o
52 12-20:qL2A3B2o
53 12-19:qLA3B2o
54 12-18:qA3B2o
55 13-18:qW2w2o
56 13-18:qW2w2o
57 13-18:qW2w2o
58 13-19:qW3w2o
59 13-20:qW4wvo
60 13-21:qW4w2vo
61 12-21:qW5w2vo
62 12-22:oW5w2v2o
63 13-22:oWwWw2v3o
64 14-22:oh3H4o
65 14-22:oh2H5o
66 14-22:o9
"""
HORSE['hindup'] = """
43 17-25:A7B2
44 15-26:oA8B3
45 15-26:oA8B3
46 15-27:oA9B2o
47 15-27:oA9B2o
48 15-27:oA9B2o
49 16-27:oA8B2o
50 17-26:oA6B2o
51 17-25:oA5B2o
52 15-24:qL2A4B2o
53 14-23:qL2A4B2o
54 13-21:qLA4B2o
55 14-20:qW3w2o
56 15-21:qW3w2o
57 15-22:qW3w2vo
58 14-22:qW4w2vo
59 13-22:oW4w2v2o
60 12-20:ohWwWwv2o
61 12-19:oh2H3vo
62 13-18:ohH3o
63 14-17:o4
"""
HORSE['hindreach'] = """
43 17-25:A7B2
44 15-26:oA8B3
45 15-26:oA8B3
46 15-27:oA9B2o
47 15-28:oA9B3o
48 15-28:oA9B3o
49 16-28:oA8B3o
50 17-27:oA7B2o
51 17-26:oA6B2o
52 16-25:qL2A4B2o
53 16-25:qL2A4B2o
54 17-25:qA5B2o
55 18-24:qW3w2o
56 18-24:qW3w2o
57 19-25:qW3w2o
58 19-26:qW3w2vo
59 19-27:qW4w2vo
60 18-27:qW5w2vo
61 18-28:oW5w2v2o
62 19-28:oWwWw2v3o
63 20-28:oh3H4o
64 20-28:oh2H5o
65 20-28:o9
"""
HORSE['fore'] = """
40 46-49:A4
41 45-50:A6
42 44-51:A6B2
43 43-51:A7B2
44 43-52:A7B2o
45 42-52:uA7B2o
46 42-52:oA7B2o
47 42-51:oA6B2o
48 43-51:oA5B2o
49 43-50:oA4B2o
50 43-50:oA4B2o
51 44-50:oA3B2o
52 43-51:qL2A3B2o
53 43-51:qL3A2B2o
54 43-50:oA4B2o
55 44-49:qW2w2o
56 44-49:qW2w2o
57 44-49:qW2w2o
58 43-49:qW3w2o
59 43-50:qW4wvo
60 43-51:qW4w2vo
61 42-51:qW5w2vo
62 42-52:oW5w2v2o
63 43-52:oWwWw2v3o
64 44-52:oh3H4o
65 44-52:oh2H5o
66 44-52:o9
"""
HORSE['foreup'] = """
40 46-49:A4
41 45-50:A6
42 44-51:A6B2
43 43-51:A7B2
44 43-52:A7B2o
45 42-52:uA7B2o
46 42-52:oA7B2o
47 42-51:oA6B2o
48 43-52:oA6B2o
49 44-52:oA5B2o
50 45-53:oA5B2o
51 45-53:oA5B2o
52 46-54:qL2A3B2o
53 46-54:qL3A2B2o
54 46-53:oA4B2o
55 45-51:qW3w2o
56 44-50:qW3w2o
57 43-50:qW4w2o
58 42-50:qW4w2vo
59 42-51:oW4w2v2o
60 42-50:ohWwWwv2o
61 42-48:oh2H3o
62 43-47:ohH2o
63 44-46:o3
"""
HORSE['forereach'] = """
40 46-49:A4
41 45-50:A6
42 44-51:A6B2
43 43-51:A7B2
44 43-52:A7B2o
45 42-52:uA7B2o
46 42-52:oA7B2o
47 42-51:oA6B2o
48 43-52:oA6B2o
49 44-52:oA5B2o
50 44-52:oA5B2o
51 45-52:oA4B2o
52 45-53:qL2A3B2o
53 45-53:qL3A2B2o
54 46-53:oA4B2o
55 47-53:qW3w2o
56 47-53:qW3w2o
57 48-54:qW3w2o
58 48-55:qW3w2vo
59 48-56:qW4w2vo
60 47-56:qW5w2vo
61 47-57:oW5w2v2o
62 48-57:oWwWw2v3o
63 49-57:oh3H4o
64 49-57:oh2H5o
65 49-57:o9
"""
HORSE['head'] = """
5 57-58:q2
6 56-59:qLAo 62-63:o2
7 56-64:qLA2oB2o2
8 55-65:qL2A2oB2o3
9 54-66:qMLA2M6o2
10 53-67:qmM2L2M5W3o
11 52-68:qmM3L4M3AW3o
12 51-69:qmz2ML6MA3W3o
13 50-70:qmMz2ML6A5W3o
14 49-71:qmM2mML5Ae3A4W3o
15 48-72:qmM2mM2L4Aie2A6W3o
16 47-73:qmM2mM3L4Ae3A6wWr2o
17 47-74:qmM2mML6A10wr2Wgo
18 46-75:qmz2mM2L5A4B3A3w2rW2g2o
19 46-76:qmz2mM3L4A5B3A3wrW2g3o
20 45-76:qmM2mML6A5B3A3wrWg3ngo
21 45-77:qmM2mM2L5A5BuA3B2rg5ngo
22 44-77:qmM2mM3L4A5B2uB4Arg7o
23 44-77:qmM2mML6A5B2uB4yg3G5o
24 43-62:qmz2mM2L5A5B2o 65-77:oB2rg5Go3
25 43-62:qmz2mM3L4A5B2o 66-77:oBRG8o
26 42-62:qmM2mML6A6B2o 67-76:o2G6o2
27 42-61:qMmM3L6A5B2o 69-74:o6
28 42-60:mMmM3L6A4B2o
29 43-60:MmM3L6A4B2o
30 44-59:M3L7A3B2o
31 45-59:M2L7A3B2o
32 47-58:L6A4Bo
"""
HORSE['headback'] = """
7 55-60:q6
8 53-65:q2L5A2o4
9 52-66:qL6A2M4o2
10 51-67:qL5A3BM3W3o
11 50-68:qL3A3B2oM2LMAW3o
12 49-69:oA3B2o2L5MA3W3o
13 49-70:oB2o2zML6A5W3o
14 49-71:qmM2mML5Ae3A4W3o
15 48-72:qmM2mM2L4Aie2A6W3o
16 47-73:qmM2mM3L4Ae3A6wWr2o
17 47-74:qmM2mML6A10wr2Wgo
18 46-75:qmz2mM2L5A4B3A3w2rW2g2o
19 46-76:qmz2mM3L4A5B3A3wrW2g3o
20 45-76:qmM2mML6A5B3A3wrWg3ngo
21 45-77:qmM2mM2L5A5BuA3B2rg5ngo
22 44-77:qmM2mM3L4A5B2uB4Arg7o
23 44-77:qmM2mML6A5B2uB4yg3G5o
24 43-62:qmz2mM2L5A5B2o 65-77:oB2rg5Go3
25 43-62:qmz2mM3L4A5B2o 66-77:oBRG8o
26 42-62:qmM2mML6A6B2o 67-76:o2G6o2
27 42-61:qMmM3L6A5B2o 69-74:o6
28 42-60:mMmM3L6A4B2o
29 43-60:MmM3L6A4B2o
30 44-59:M3L7A3B2o
31 45-59:M2L7A3B2o
32 47-58:L6A4Bo
"""
HORSE['neck'] = """
9 52-53:qM
10 51-54:qmM2
11 50-55:qmM3L
12 49-56:qmM4L2
13 48-58:qmz2mM2L4
14 48-59:qmz2mM2L5
15 47-59:qmM2mM2L6
16 47-59:qmM2mM2L6
17 46-59:qmM2mM3L6
18 46-59:qmz2mM2L7
19 46-59:qmz2mM2L6A
20 45-59:qmM2mM3L5A2
21 45-59:qmM2mM2L6A2
22 44-59:qmM2mM3L5A3
23 44-60:qmM2mM2L6A3B
24 43-61:qmz2mM2L6A4B2
25 43-62:qmz2mM3L5A4B2o
26 42-62:qmM2mM2L6A4B3o
27 42-61:qMmM3L6A5B2o
28 42-61:mMmM3L6A5B2o
29 43-61:MmM3L6A5B2o
30 44-60:M3L7A4B2o
31 45-59:M2L7A3B2o
32 47-58:L6A4Bo
"""
HORSE['face'] = """
4 55-56:q2 65-66:o2
5 54-57:qLAq 64-67:qABo
6 54-58:qLCAq 63-67:qACBo
7 54-67:qLCAM6ACBo
8 54-67:qLAMmM2mM2AB2o
9 54-67:qL2A2MmM2A2B2o
10 53-68:qL3AMW2MA3B3o
11 53-68:qL3AW4A3B3o
12 53-68:qLieA2W4A2ieBo
13 53-68:qLe2A2W4A2e2Bo
14 54-67:qLuA2W4A2uBo
15 54-67:qL2AW4A2B3o
16 55-66:qL2W4A2B2o
17 55-66:qLAW4A2B2o
18 55-66:qLAW4A2B2o
19 55-66:oyr7Ryo
20 55-66:qAgW4gG2Bo
21 54-67:qg3W4g2G3o
22 54-67:qg4W2g3G3o
23 54-67:qgn2g6n2Go
24 54-67:qg2ng6nG2o
25 54-67:qg7G5o
26 55-66:og2n6G2o
27 55-66:oGg5G4o
28 56-65:oG8o
29 57-64:o8
"""
HORSE['faceflick'] = """
4 65-66:o2
5 64-67:qABo
6 52-53:q2 63-67:qACBo
7 51-56:qLAqM2 58-66:M5ACBo
8 51-66:oACLAMmM2mM2AB2o
9 54-67:qL2A2MmM2A2B2o
10 53-68:qL3AMW2MA3B3o
11 53-68:qL3AW4A3B3o
12 53-68:qLieA2W4A2ieBo
13 53-68:qLe2A2W4A2e2Bo
14 54-67:qLuA2W4A2uBo
15 54-67:qL2AW4A2B3o
16 55-66:qL2W4A2B2o
17 55-66:qLAW4A2B2o
18 55-66:qLAW4A2B2o
19 55-66:oyr7Ryo
20 55-66:qAgW4gG2Bo
21 54-67:qg3W4g2G3o
22 54-67:qg4W2g3G3o
23 54-67:qgn2g6n2Go
24 54-67:qg2ng6nG2o
25 54-67:qg7G5o
26 55-66:og2n6G2o
27 55-66:oGg5G4o
28 56-65:oG8o
29 57-64:o8
"""
HORSE['graze'] = """
25 45-54:q10
26 44-57:L2mM6mMq3
27 43-60:L3mM3zM5mMq3
28 43-62:L6mM3mM3z2M2q2
29 43-63:L10mM4mM3q2
30 44-64:L12mM3mM2zq
31 45-65:L13mM3zM2q
32 46-66:AL13mM2mM2q
33 48-67:A2L11mM2zM2q 71-72:o2
34 49-68:A3L10mM2mM2q 70-72:qLo
35 50-68:A4L8mM2zM2q 70-74:qLAo2
36 51-75:A5L7mM4q2LABoBo
37 53-74:A3L7mM4qLABoBo
38 54-74:BA3L7mM4LABo2
39 56-73:oBA3L5mM3ALAo
40 57-73:oBA3L5mM3AWo
41 58-73:oBA3L5mM2AWo
42 59-74:oBA3L6M2AWo
43 60-74:oBA3L6A2Wo
44 60-74:oBA3L4ie2W2o
45 61-75:oBA3L3e3AW2o
46 61-75:oB2A3L5AW2o
47 62-76:oB2A4L3A2W2o
48 62-76:oB2A5L2A2W2o
49 62-76:oB2A9W2o
50 62-76:oB3A8W2o
51 63-76:oB3A7W2o
52 63-77:oB4A6W3o
53 64-77:oB4A5W3o
54 65-77:oyr9Ro
55 66-77:oB2A3g2W3o
56 67-78:oBAg3W4go
57 67-78:oBg5W2g2o
58 68-78:oGg8o
59 68-78:oGg5n2go
60 68-78:oGg5ng2o
61 68-78:oG2g7o
62 68-78:oGn4g3Go
63 69-77:oG2g4Go
64 70-76:oG5o
65 71-75:o5
"""
HORSE['headhigh'] = """
3 55-60:q6
4 53-65:q2L5A2o4
5 52-66:qL6A2M4o2
6 51-67:qL5A3BM3W3o
7 50-68:qL3A3B2oM2LMAW3o
8 49-69:oA3B2o2L5MA3W3o
9 49-70:oB2o2zML5e3A3W3o
10 49-71:qmM2mML4W2e3A4W3o
11 48-72:qmM2mM2L4W2ie2A5W3o
12 47-73:qmM2mM3L4W3eA6wWr2o
13 47-74:qmM2mML6A10wr2Wgo
14 46-75:qmz2mM2L5A4B3A3w2rW2g2o
15 46-76:qmz2mM3L4A5B3A3wrW2g3o
16 45-76:qmM2mML6A5B3A3wrWg3ngo
17 45-77:qmM2mM2L5A5BuA3B2rg5ngo
18 44-77:qmM2mM3L4A5B2uB4Arg7o
19 44-77:qmM2mML6A5B2uB4yg3G5o
20 43-62:qmz2mM2L5A5B2o 65-77:oB2rg5Go3
21 43-62:qmz2mM2L5A5B2o 66-77:oBRG8o
22 43-62:qmz2mM2L5A5B2o 67-76:o2G6o2
23 43-62:qmz2mM3L4A5B2o 69-74:o6
24 43-62:qmz2mM3L4A5B2o
25 43-62:qmz2mM3L4A5B2o
26 42-62:qmM2mML6A6B2o
27 42-61:qMmM3L6A5B2o
28 42-60:mMmM3L6A4B2o
29 43-60:MmM3L6A4B2o
30 44-59:M3L7A3B2o
31 45-59:M2L7A3B2o
32 47-58:L6A4Bo
"""


# ---------------------------------------------------------------- the deer: a doe, and a stag, who is the doe with antlers
# L A B C the coat, from its lit top to its shade; W w v the white of tail, belly, throat and muzzle; n the nose; e i the eye; k K the hooves; a b the antlers.
# The edge: q lit, o in the shade, u under the belly
DEER_PAL = {'L': '#bd9468', 'A': '#9a7050', 'B': '#755342', 'C': '#523c3a', 'q': '#80604c', 'u': '#43323a', 'o': '#2a1f28', 'W': '#f1e9dc', 'w': '#cfc2b4', 'v': '#a39a9c', 'n': '#2e2530', 'e': '#17121a', 'i': '#fdf6e3', 'k': '#4b3d43', 'K': '#33292f', 'a': '#d9c49e', 'b': '#a88d70'}
DEER_COATS = {'plain': {}}
DEER_EDGE = set('oqu')
DEER = {}
DEER['body'] = """
43 16-20:q5
44 14-23:q2L5q3
45 13-35:qL10q12
46 12-41:qL27Ao
47 12-42:qL26A3o
48 11-43:qL10A3L12A5Bo
49 11-43:qL9A6L8A7Bo
50 11-43:qL8A9L5A8Bo
51 11-43:qL7A12L2A9Bo
52 11-42:qL5A23B2o
53 11-42:qL4A22B4o
54 12-41:qL2A21B5o
55 12-41:qA11B5A6B6o
56 12-39:qA9B17o
57 13-39:oA7B6w9B3o
58 13-38:oA7B2o2w10B3o
59 13-22:oA7Bo 25-37:u9B3o
"""
DEER['tail'] = """
45 10-12:q3
46 9-12:qwA2
47 8-12:qwA2B
48 8-13:qwA2Bo
49 8-12:qwA2o
50 8-12:qwABo
51 8-12:qwABo
52 9-12:qwBo
53 9-11:qwo
54 10-10:o
"""
DEER['flag'] = """
35 8-10:q3
36 7-11:qW3o
37 6-11:qW4o
38 6-12:qW5o
39 6-13:qW5wo
40 6-13:qW5wo
41 7-13:qW4wo
42 7-14:qW4w2o
43 8-15:qW4w2o
44 9-15:qW3w3
45 10-14:qW3w
46 11-14:qW2w
47 11-13:qWw
"""
DEER['hind'] = """
56 13-22:oA8B
57 13-22:oA8B
58 13-23:oA7B2o
59 13-22:oA7Bo
60 13-21:oA6Bo
61 14-21:oA5Bo
62 14-20:oA4Bo
63 14-19:oA3Bo
64 13-18:oA3Bo
65 13-17:oA2Bo
66 13-17:oA2Bo
67 14-17:oABo
68 14-17:oABo
69 15-18:oABo
70 15-18:oABo
71 15-18:oABo
72 15-18:oABo
73 15-19:oA2Bo
74 16-20:ok3o
75 16-20:ok2Ko
76 16-20:o5
"""
DEER['hindup'] = """
56 13-22:oA8B
57 13-23:oA8B2
58 13-24:oA8B2o
59 14-24:oA7B2o
60 15-24:oA6B2o
61 16-24:oA5B2o
62 16-23:oA4B2o
63 15-21:oA4Bo
64 14-19:oA3Bo
65 14-18:oA2Bo
66 15-19:oA2Bo
67 16-19:oABo
68 16-19:oABo
69 16-19:oABo
70 15-18:oA2o
71 14-18:ok2Ko
72 14-17:okKo
73 15-16:o2
"""
DEER['hindreach'] = """
56 13-22:oA8B
57 13-23:oA8B2
58 13-24:oA8B2o
59 14-24:oA7B2o
60 15-24:oA6B2o
61 16-24:oA5B2o
62 17-23:oA4Bo
63 17-22:oA3Bo
64 17-22:oA3Bo
65 17-21:oA2Bo
66 18-22:oA2Bo
67 19-22:oABo
68 19-22:oABo
69 20-23:oABo
70 20-23:oABo
71 21-24:oABo
72 21-25:oA2Bo
73 22-26:ok3o
74 22-26:ok2Ko
75 22-26:o5
"""
DEER['fore'] = """
56 34-40:A5Bo
57 34-40:oA4Bo
58 34-40:oA4Bo
59 34-39:oA3Bo
60 35-39:oA2Bo
61 35-39:oA2Bo
62 35-39:oA2Bo
63 35-39:oA2Bo
64 35-39:oA2Bo
65 35-39:oA2Bo
66 36-39:oABo
67 36-39:oABo
68 36-39:oABo
69 36-39:oABo
70 36-39:oABo
71 36-39:oABo
72 36-39:oABo
73 36-40:oA2Bo
74 37-41:ok3o
75 37-41:ok2Ko
76 37-41:o5
"""
DEER['foreup'] = """
56 34-40:A5Bo
57 34-40:oA4Bo
58 35-41:oA4Bo
59 36-41:oA3Bo
60 37-42:oA3Bo
61 38-42:oA2Bo
62 38-42:oA2Bo
63 38-42:oA2Bo
64 38-41:oABo
65 37-40:oABo
66 37-40:oABo
67 36-39:oABo
68 36-39:oABo
69 35-38:oA2o
70 34-38:ok2Ko
71 34-37:okKo
72 35-36:o2
"""
DEER['forereach'] = """
56 34-40:A5Bo
57 34-40:oA4Bo
58 35-41:oA4Bo
59 36-41:oA3Bo
60 37-41:oA2Bo
61 38-42:oA2Bo
62 38-42:oA2Bo
63 39-43:oA2Bo
64 39-43:oA2Bo
65 40-43:oABo
66 40-43:oABo
67 41-44:oABo
68 41-44:oABo
69 41-44:oABo
70 42-45:oABo
71 42-45:oABo
72 42-46:oA2Bo
73 43-47:ok3o
74 43-47:ok2Ko
75 43-47:o5
"""
DEER['head'] = """
23 35-37:q3
24 34-38:qA2wq 48-49:o2
25 34-39:qAw2Aq 47-49:oBo
26 35-40:qAw2Aq 46-49:oB2o
27 35-41:qA2w2Aq 46-49:oB2o
28 36-42:qA2w2Aq 45-49:oB3o
29 37-48:qA4wAq2B2o
30 40-50:qA3L4A2o
31 42-51:qL6A2o
32 42-52:qL5A4o
33 41-53:qL5ieA3Bo
34 41-54:qL5e2A4Bo
35 41-56:qL4A8n2o
36 41-57:qL3A8w2n2o
37 41-57:qL3A7Bw3no
38 41-56:qL3A2w2B4w3o
39 39-48:qL3A3w2o
40 38-48:qL4A2w2Bo
41 38-48:qL4A2wABo
42 37-47:qL5A3Bo
43 36-47:qL5A4Bo
44 35-46:qL6A3Bo
45 34-46:qL7A3Bo
46 34-46:L7A3B2o
47 35-46:L6A4Bo
48 36-45:L4A4Bo
49 37-45:L3A4Bo
50 38-44:LA4Bo
51 39-44:A4Bo
"""
DEER['headflick'] = """
24 48-49:o2
25 47-49:oBo
26 46-49:oB2o
27 46-49:oB2o
28 33-36:q4 45-49:oB3o
29 32-40:qA3w2A2q 45-48:qB2o
30 33-51:o2A2w2A2qA3L4A2o
31 35-50:o3A3qL6A2o
32 42-52:qL5A4o
33 41-53:qL5ieA3Bo
34 41-54:qL5e2A4Bo
35 41-56:qL4A8n2o
36 41-57:qL3A8w2n2o
37 41-57:qL3A7Bw3no
38 41-56:qL3A2w2B4w3o
39 39-48:qL3A3w2o
40 38-48:qL4A2w2Bo
41 38-48:qL4A2wABo
42 37-47:qL5A3Bo
43 36-47:qL5A4Bo
44 35-46:qL6A3Bo
45 34-46:qL7A3Bo
46 34-46:L7A3B2o
47 35-46:L6A4Bo
48 36-45:L4A4Bo
49 37-45:L3A4Bo
50 38-44:LA4Bo
51 39-44:A4Bo
"""
DEER['neck'] = """
34 41-49:qL4A4
35 41-49:qL4A4
36 41-49:qL4A4
37 41-49:qL4A4
38 41-49:qL4Aw2A
39 39-48:qL3A3w2o
40 38-48:qL4A2w2Bo
41 38-48:qL4A2wABo
42 37-47:qL5A3Bo
43 36-47:qL5A4Bo
44 35-46:qL6A3Bo
45 34-46:qL7A3Bo
46 34-46:L7A3B2o
47 35-46:L6A4Bo
48 36-45:L4A4Bo
49 37-45:L3A4Bo
50 38-44:LA4Bo
51 39-44:A4Bo
"""
DEER['face'] = """
24 32-34:q3 58-60:o3
25 31-35:qA2wq 57-61:owA2o
26 31-36:qAw2Aq 56-61:oAw2Bo
27 32-38:qAw3Aq 54-60:oAw3Bo
28 33-40:qA2w2A2q 52-59:oA2w2ABo
29 35-42:qA6q 50-57:oA5Bo
30 37-54:qA3qL5A3oA2Bo
31 39-52:q2L7A3Bo
32 40-52:qL7A3Bo
33 40-52:qLieA5ieBo
34 40-52:qLe2A5e2Bo
35 41-51:qLA6B2o
36 41-51:qLA6B2o
37 42-50:qLA5Bo
38 43-50:qLA4Bo
39 44-50:qAn3Bo
40 44-50:qwn3wo
41 44-50:ow2nw2o
42 45-49:o5
"""
DEER['faceflick'] = """
24 58-60:o3
25 57-61:owA2o
26 56-61:oAw2Bo
27 54-60:oAw3Bo
28 31-33:q3 52-59:oA2w2ABo
29 30-38:qA6q2 50-57:oA5Bo
30 30-54:qAw4A5qL5A3oA2Bo
31 31-52:o2A6q2L7A3Bo
32 33-52:o7qL7A3Bo
33 40-52:qLieA5ieBo
34 40-52:qLe2A5e2Bo
35 41-51:qLA6B2o
36 41-51:qLA6B2o
37 42-50:qLA5Bo
38 43-50:qLA4Bo
39 44-50:qAn3Bo
40 44-50:qwn3wo
41 44-50:ow2nw2o
42 45-49:o5
"""
DEER['graze'] = """
44 35-39:q5
45 35-40:L4q2
46 35-42:L6q2
47 35-44:L8q2
48 36-45:L9q
49 37-46:L9q
50 37-47:A2L8q
51 38-48:A3L7q 56-56:o
52 39-49:A4L6q 55-57:oBo 61-62:q2
53 39-50:BA4L6q 55-57:oBo 60-62:qAo
54 40-51:B2A4L5q 54-57:oB2o 59-62:qwAo
55 41-52:oB2A4L4q 54-56:oBo 58-62:qAwAo
56 42-55:oB2A4L4qoB 57-61:qA2wo
57 44-60:oBA4L4q2A3wo
58 45-59:oBA4L4qA2Bo
59 46-58:oBA4L5o2
60 47-57:oBA4L4q
61 48-58:oBA4L4q
62 49-58:oBA3ieL2q
63 49-59:oBA3e2L3q
64 50-59:oBA5L2q
65 50-59:oB2A4L2q
66 51-59:oBA4L2o
67 51-59:oB2A3L2o
68 52-59:oBA3L2o
69 52-59:oBA4Lo
70 53-59:oBA3wo
71 53-59:ow2Aw2o
72 54-59:own2wo
73 54-59:own2wo
74 55-59:ownwo
75 56-58:o3
"""
DEER['headrun'] = """
28 33-36:q4
29 32-40:qA3w2A2q
30 33-51:o2A2w2A2qA3L4A2o
31 35-50:o3A3qL6A2o
32 42-52:qL5A4o
33 41-53:qL5ieA3Bo
34 41-54:qL5e2A4Bo
35 41-56:qL4A8n2o
36 41-57:qL3A8w2n2o
37 41-57:qL3A7Bw3no
38 41-56:qL3A2w2B4w3o
39 39-48:qL3A3w2o
40 38-48:qL4A2w2Bo
41 38-48:qL4A2wABo
42 37-47:qL5A3Bo
43 36-47:qL5A4Bo
44 35-46:qL6A3Bo
45 34-46:qL7A3Bo
46 34-46:L7A3B2o
47 35-46:L6A4Bo
48 36-45:L4A4Bo
49 37-45:L3A4Bo
50 38-44:LA4Bo
51 39-44:A4Bo
"""
DEER['hback'] = """
56 12-22:oA9B
57 12-22:oA8B2
58 11-21:oA7B2o
59 10-19:oA6B2o
60 9-17:oA5B2o
61 8-15:oA4B2o
62 8-13:oA3Bo
63 7-11:oA2Bo
64 7-10:oA2o
65 6-9:oABo
66 6-9:oABo
67 5-8:oABo
68 5-8:okKo
69 4-7:ok2o
70 4-6:o3
"""
DEER['hpush'] = """
56 12-22:oA9B
57 12-22:oA8B2
58 12-22:oA7B2o
59 12-21:oA6B2o
60 11-19:oA5B2o
61 11-18:oA4B2o
62 11-17:oA3B2o
63 10-15:oA3Bo
64 10-14:oA2Bo
65 9-13:oA2Bo
66 9-12:oABo
67 9-12:oABo
68 8-11:oABo
69 8-11:oABo
70 8-11:oABo
71 7-10:oABo
72 7-10:oABo
73 7-10:oA2o
74 7-10:ok2o
75 7-10:okKo
76 7-10:o4
"""
DEER['htuck'] = """
56 13-23:oA9B
57 13-24:oA10B
58 13-25:oA10Bo
59 14-26:oA9B2o
60 15-26:oA8B2o
61 16-26:oA7B2o
62 16-25:oA6B2o
63 16-23:oA4B2o
64 16-21:oA3Bo
65 16-20:oA2Bo
66 17-21:oA2Bo
67 18-21:oABo
68 19-22:oABo
69 20-23:oABo
70 21-24:oABo
71 22-25:ok2o
72 22-26:ok2Ko
73 23-26:o4
"""
DEER['hplant'] = """
56 13-23:oA9B
57 13-24:oA10B
58 13-26:oA11Bo
59 14-27:oA10B2o
60 15-27:oA9B2o
61 17-27:oA7B2o
62 19-27:oA5B2o
63 21-27:oA4Bo
64 21-26:oA3Bo
65 21-25:oA2Bo
66 22-26:oA2Bo
67 23-26:oABo
68 24-27:oABo
69 25-28:oABo
70 26-29:oABo
71 27-30:oABo
72 28-31:oABo
73 28-32:oA2Bo
74 29-33:ok3o
75 29-33:ok2Ko
76 29-33:o5
"""
DEER['ffold'] = """
55 35-42:A6Bo
56 35-42:oA5Bo
57 37-44:oA5Bo
58 39-45:oA4Bo
59 41-46:oA3Bo
60 43-47:oA2Bo
61 44-47:oA2o
62 43-46:oABo
63 42-45:oABo
64 41-44:oABo
65 40-43:okKo
66 39-42:ok2o
67 39-41:o3
"""
DEER['freach'] = """
55 35-42:A6Bo
56 35-43:oA6Bo
57 37-45:oA6Bo
58 40-47:oA5Bo
59 43-49:oA4Bo
60 45-50:oA3Bo
61 47-51:oA2Bo
62 49-52:oABo
63 50-53:oABo
64 52-55:oABo
65 53-56:oABo
66 54-57:ok2o
67 55-58:okKo
68 56-58:o3
"""
DEER['fland'] = """
55 35-42:A6Bo
56 35-42:oA5Bo
57 36-42:oA4Bo
58 37-43:oA4Bo
59 38-43:oA3Bo
60 39-44:oA3Bo
61 40-44:oA2Bo
62 40-44:oA2Bo
63 41-45:oA2Bo
64 41-45:oA2Bo
65 42-45:oABo
66 42-45:oABo
67 43-46:oABo
68 43-46:oABo
69 44-47:oABo
70 44-47:oABo
71 45-48:oABo
72 45-49:oA2Bo
73 45-49:oA2Bo
74 46-50:ok3o
75 46-50:ok2Ko
76 46-50:o5
"""
DEER['funder'] = """
55 35-41:A6B
56 34-41:oA5Bo
57 34-40:oA4Bo
58 34-40:oA4Bo
59 34-39:oA3Bo
60 34-39:oA3Bo
61 34-38:oA2Bo
62 34-38:oA2Bo
63 34-38:oA2Bo
64 33-37:oA2Bo
65 33-36:oABo
66 33-36:oABo
67 32-35:oABo
68 32-35:oABo
69 31-34:oABo
70 31-34:oABo
71 30-33:oABo
72 30-33:oABo
73 29-33:oA2Bo
74 29-33:ok3o
75 29-33:ok2Ko
76 29-33:o5
"""
DEER['front'] = """
39 24-32:qL3A3Bo
40 24-32:qL3A3Bo
41 24-32:qL2w3ABo
42 24-32:qL2w3ABo
43 24-32:qL2w3ABo
44 23-33:qL4A4Bo
45 23-33:qL4A4Bo
46 22-34:qL5A5Bo
47 21-35:qL6A6Bo
48 21-35:qL6A6Bo
49 20-36:qL6A8Bo
50 20-36:qL6A8Bo
51 20-36:qL5A9Bo
52 20-36:qL4A9B2o
53 20-36:qL3A10B2o
54 21-35:qL2A9B2o
55 21-35:qA10B3o
56 21-35:qA3BC5A3Bo
57 21-35:qA3BoC3oA3Bo
58 22-34:qA2BoC3oA2Bo
59 22-25:qABo 27-29:oCo 31-34:oABo
60 22-25:qABo 27-29:oCo 31-34:oABo
61 22-25:qABo 27-29:oCo 31-34:oABo
62 22-25:qABo 27-29:oCo 31-34:oABo
63 22-25:qABo 27-29:oCo 31-34:oABo
64 22-25:qABo 27-29:oCo 31-34:oABo
65 22-25:qABo 27-29:oCo 31-34:oABo
66 22-25:qABo 27-29:oCo 31-34:oABo
67 22-25:qABo 27-29:oCo 31-34:oABo
68 22-25:qABo 27-29:oCo 31-34:oABo
69 22-25:qABo 27-29:oCo 31-34:oABo
70 22-25:qABo 27-29:oCo 31-34:oABo
71 22-25:qABo 27-29:oCo 31-34:oABo
72 22-25:qABo 27-29:oKo 31-34:oABo
73 22-25:qABo 27-29:oKo 31-34:oABo
74 21-25:ok3o 27-29:o3 31-35:ok3o
75 21-25:ok2Ko 31-35:ok2Ko
76 21-25:o5 31-35:o5
"""
DEER['antler'] = """
10 50-51:q2
11 49-51:qao
12 49-52:qabo
13 43-44:q2 48-51:qabo
14 42-44:qao 48-51:qabo
15 42-44:qao 47-50:qabo
16 42-44:qao 46-50:qa2bo
17 42-49:qaoqa2bo
18 42-49:qaoqa2bo
19 42-48:qa4bo
20 42-47:qa3bo
21 42-46:qa2bo
22 42-45:qabo 50-51:q2
23 42-45:qabo 49-51:qao
24 43-46:qabo 48-50:qao
25 43-49:qaboqao
26 44-49:qa4o
27 45-49:qa2bo
28 45-48:qabo
29 45-48:qabo
30 46-47:ab
"""
DEER['antlerfar'] = """
12 55-56:o2
13 54-56:obo
14 54-56:obo
15 53-55:obo
16 53-55:obo
17 52-54:obo
18 51-53:obo
19 50-52:obo
20 49-51:obo
21 48-50:obo
22 47-49:obo
"""
DEER['antlers'] = """
11 38-39:q2 53-54:o2
12 37-39:qao 53-55:qao
13 36-38:qao 54-56:qao
14 35-37:qao 55-57:qao
15 34-36:qao 38-38:q 54-54:o 56-58:qao
16 33-35:qao 37-39:qao 53-55:qao 57-59:qao
17 33-35:qao 37-39:qao 53-55:qao 57-59:qao
18 33-35:qao 37-39:qao 53-55:qao 57-59:qao
19 33-35:qao 37-39:qao 41-41:q 51-51:o 53-55:qao 57-59:qao
20 34-42:qaoqaoqao 50-58:qaoqaoqao
21 35-42:qa3oqao 50-57:qaoqa2bo
22 36-42:qa2oqao 50-56:qaoqabo
23 37-42:qa2bao 50-55:qababo
24 38-42:qa3o 50-54:qa2bo
25 39-42:qa2o 50-53:qabo
26 40-43:qa2o 49-52:qabo
27 41-44:qa2o 48-51:qabo
28 41-44:qabo 48-51:qbao
29 42-45:qabo 47-50:qbao
"""
DEER['antlerg'] = """
44 66-66:q
45 62-62:q 65-67:qao
46 61-63:qao 66-68:qao
47 61-63:qao 66-68:qao
48 61-63:qao 66-68:qao
49 61-63:qao 66-68:qao
50 61-63:qao 65-67:qao
51 61-63:qao 65-67:qao
52 61-66:qaoqao
53 61-66:qa3bo
54 61-65:qa2bo
55 60-63:qa2o
56 59-62:qa2o
57 58-61:qa2o
58 57-60:qabo
"""
