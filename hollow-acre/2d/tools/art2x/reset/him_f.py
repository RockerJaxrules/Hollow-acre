"""him_f.py: the MALE PLAYER's grids, started again on HER rig (OWNER_QUEUE decisions 90 and 107): the same 48x64 frame and
anchor (24, 60), the same head box, skull and eyes as hers (hair_f.BALD), so her hats and hair cuts fit his head and his
layers sit on her anchors. him.py composes, measures, checks and shows them. Every pixel is typed by hand.

He is a BODY THAT WEARS LAYERS, as she is: the bare body (skin 1-4, his underclothes 5-8), his head (the bald scalp and
face), a hair cut (hair_f's own drawings, placed on his head: the cuts are hair only), and items: a top, a bottom, shoes.
Each item is one part a facing at its own place, with FRONT parts where it lies over his arms (the sleeves).

What makes him a man beside her (measured first, him.py's docstring): the shoulders 2 px wider across the body (21
against her 19) and square, the arms hanging straight from them (23-24 px across with his arms; her elbow is out), the
chest flat, the torso a V with no waist and no hip (17, 15, 13 px of chest, ribs and waist against her 15, 13, 9-11;
13 px show between his arms where 11 show between hers), a neck of 7 px against 5, legs a pixel thicker, the jaw kept wide
two rows longer (13 px where her chin is 10, 9 where it is 7) over a flat 9 px chin, a brow stroke of 4 px right over
each eye in his hair's colour, no lashes past the eye, no blush, a quieter mouth, a clear forehead. The skull, the ears
and the eyes are hers, and so is his height. He stands easy: his left hand in his pocket, the elbow a pixel out.

Letters: o the outline; 1-4 skin (deep to light); 5-8 underclothes; w g i j the eye (the white, the glint, the iris
deep and light); p the lip; A-F the hair ramp (his brows use C); Q R T U the top's ramp; G H M N the bottom's; W X Y Z
the shoes'.
"""

# ==================================================================================================================
# FACING S
# ==================================================================================================================
# his head: her bald scalp, ears and eyes (the skull's outline hers to the pixel, so her cuts and hats fit), the forehead
# plain (hers carries her bob's shadow), the brows on row 26, the lids only as wide as the eyes, the jaw wide down to row 33,
# a flat chin, a 7 px neck
HEAD_S = (6, 16, """
....................................
....................................
.............oooooooooo.............
...........oo4444333333oo...........
..........o44444433333332o..........
.........o4444443333333322o.........
.........o3444433333333332o.........
........o334443333333333332o........
........o333333333333333322o........
........o333333333333333322o........
.......oo333333333333333332oo.......
......o433333oooo333oooo33223o......
......o32333owgjw333wgjwo2223o......
......o32o433wiiw333wiiw22o23o......
......o32o3234jj33333jj322o23o......
.......oooo233433332333322ooo.......
...........o33433233233322o.........
...........o333333pp33322o..........
............oo333433322oo...........
..............ooooooooo.............
..............o2222111o.............
""")

# his bare body: shoulders 21 px across (hers 19), a flat chest with the pectorals' under line, straight sides, close-fitting
# shorts to the top of the thigh, legs a pixel thicker than hers
BODY_S = (14, 37, """
.oooooo3332221oooooo.
o4444333333333322221o
o4443333333333322221o
.o44333333333332221o.
.o44333333333332221o.
..o432222332222221o..
...o4333333333221o...
...o4333333333221o...
...o4333333333221o...
...o8888888887777o...
...o6666666665555o...
...o6666666665555o...
...o666666o666555o...
...o666666o666555o...
...o443332o433322o...
...o443332o433322o...
...o443332o433322o...
...o434332o434322o...
...o43332o.o43322o...
...o43332o.o43322o...
...o43332o.o43322o...
...o43332o.o43322o...
..o443332o.o433322o..
..o333322o.o333222o..
..oooooooo.oooooooo..
""")

# his arms: the right (the left of the picture) hanging, bent a little at the elbow, the hand at his thigh; the left
# bent, the elbow a pixel out, the hand in his pocket
FRONT_S = [
    (13, 40, """
o443o.
o443o.
o443o.
o432o.
o432o.
o432o.
.o432o
.o432o
.o432o
.o433o
.o332o
..ooo.
"""),
    (29, 40, """
..o332o.
..o332o.
..o332o.
..o3321o
..o3321o
..o3221o
..o322o.
.o322o..
oo22o...
.ooo....
"""),
]

# a plain tee: a crew neck, short sleeves to the middle of the upper arm, the hem at his belt
TEE_S = (14, 37, """
.oooooo.......oooooo.
oUUUUUU.......TTRRRQo
oUUUUUTUoooooUTTRRRQo
.oUUUTTTTTTTTTTRRRQo.
.oUUTTTTTTTTTTRRRRQo.
..oUTTTTTTTTRRRRQQo..
...oTTTTTTTRRRRQQo...
...oTTTUTTTRRRRQQo...
...oTTTTTRRRRRQQQo...
...ooooooooooooooo...
""")
TEE_FRONT_S = [
    (13, 40, """
oUUTo
oUTTo
oTTRo
ooooo
"""),
    (31, 40, """
oTRQo
oRRQo
oRQQo
ooooo
"""),
]

# trousers: a dark waistband under the tee's hem, straight legs to the boot
TROUSERS_S = (17, 46, """
oHHHHHHHHHHGGGo.
oNMMMMMMHHHHHGo.
oNMMMMMMHHHHHGo.
oNMMMMHoNMHHHGo.
oNMMMMHoNMHHHGo.
oNMMMMHoNMHHHGo.
oNMMMMHoNMHHHGo.
oNMMMMHoNMHHHGo.
oNMMMHo.oNMHHHGo
oNMMMHo.oNMHHHGo
oNMMMHo.oNMHHHGo
""")

# boots: the standing foot straight, the eased foot turned out
BOOTS_S = (15, 57, """
..oZYYXXo.oZYYXXWo...
..oZYYXXo.oZYYXXWoo..
.oZZYYXXo.oZYYXXXXWo.
.oZYYXXXo.oYYYXXXXWWo
.oooooooo.ooooooooooo
""")

# HIS HAIR, one cut with character (the coordinator, after the first standing picture: his was a cap; the reference's young
# men's hair breaks the outline and falls into the face). TOUSLED: four masses and a light band. The CROWN, three strands
# standing out of its top; the FRINGE, parted over his left eye and swept to his right in two locks that fall over his
# forehead to pointed ends, the longer over his right brow; his RIGHT SIDE, down over the top of his ear and out in a
# flick under it; his LEFT SIDE, short, with one strand out at the temple. The light band lies across the top of the
# fringe and the front of the crown (F), the masses part on dark lines (B).
TOUSLED_S = (11, 13, """
...............o...........
..........oo..oFo..........
........ooEEooFFEoooo......
......ooEEFFEFFFFEEDoo.....
....ooDEFFFFEEFFFEEDDCoo...
...oDEEFFEEEEEFEEDDBDDCo...
..oDEEFEEEDDEEFEEDBCDDCCo..
.oDEEEEEDDCDEEEEDBCCDDCCBo.
.oCDEEEDDCCDDEEDCBCCCDCCBBo
.oCDDEEDDBDDEEDCoooooCCBAo.
.oCDDDDCCoDDEDCo.....oCBAo.
.oCDDDCCo.oDCoo......oBAo..
.oCDDCoo...oo........oBAo..
.oCDCo...............oBAo..
oDCBo................oBAo..
oCoo..................oo...
.o.........................
""")

# his brows: a part of their own in the hair's letters (they follow the hair colour, as hers do), laid over his head and
# under his hair: 4 px right over each eye
BROWS_S = (18, 26, """
CCCC.....CCCC
""")

# ==================================================================================================================
# FACING E (his profile, looking right)
# ==================================================================================================================
# her profile's skull, ear and eye; a brow stroke over the eye, no blush, the chin a row deeper and square in front, a
# thicker neck (6 px)
HEAD_E = (6, 16, """
...............................
...............................
.............oooooooo..........
...........oo44443333oo........
..........o444444333333o.......
..........o3444443333333o......
..........o34444333333333o.....
.........o334443333333333o.....
.........o3333333333334433o....
.........o3333333332334333o....
.........o33333443323333333o...
.........o333343233333ooo33o...
.........o333342233333wgi33o...
.........o333343233333wij333o..
..........o333343333333jj332o..
..........o3333333333333333o...
...........o33333333233333po...
............oo3332233333333o...
..............oo3322333333o....
...............o333222oooo.....
...............o333322o........
...............o333322o........
""")

# his body in profile: a chest that comes forward, a hollow at the small of his back, a seat, a flat stomach; the near leg
# under him
BODY_E = (17, 37, """
..oooooooooooooo..
.o44333333333322o.
.o43333333333332o.
.o433333333333332o
.o433333333333322o
.o43333333333322o.
..o433333333322o..
...o43333333322o..
...o43333333322o..
..o888888888877o..
.o6666666666655o..
.o6666666666655o..
..o666666666655o..
....o44333322o....
....o44333322o....
....o44333322o....
....o44333322o....
....o43433322o....
....o4333322o.....
....o4333322o.....
....o4333322o.....
....o4333322o.....
....o43333222o....
....o333332222o...
....ooooooooooo...
""")

# his near arm: hanging, the elbow bent a little, the forearm a pixel forward, the hand at his thigh
FRONT_E = [
    (22, 38, """
o443o.
o443o.
o443o.
o443o.
o432o.
o432o.
o4332o
.o432o
.o432o
.o432o
.o433o
.o332o
..ooo.
"""),
]

TEE_E = (17, 37, """
..oooooooooooooo..
.oUUUTTTTTTTRRRRo.
.oUUTTTTTTTTRRRQo.
.oUUTTTTTTTTTRRRQo
.oUTTTTTTTTTRRRRQo
.oUTTTTTTTTRRRRQo.
..oTTTTTTTRRRRQo..
...oTTTTTTRRRQQo..
...oTTTTRRRRRQQo..
..oooooooooooooo..
""")
TEE_FRONT_E = [
    (22, 38, """
oUUTo
oUTTo
oTTRo
oTRRo
ooooo
"""),
]

# his trousers in profile: the seat, the near leg under him, the far leg half a step behind it
TROUSERS_E = (18, 46, """
.oHHHHHHHHHGGGo
oNMMMMMMMHHHHGo
oNMMMMMMMHHHHGo
.oNMMMMMMHHHHGo
oHGoNMMMMMHHGo.
oHGoNMMMMMHHGo.
oHGoNMMMMMHHGo.
oHGoNMMMMMHHGo.
oHGoNMMMMMHHGo.
oHGoNMMMMHHGo..
oHGoNMMMMHHGo..
""")

BOOTS_E = (16, 57, """
..oXWoZYYXXXWo...
..oXWoZYYXXXWo...
.oXXWoZZYYXXXWo..
.oXXWoZYYYXXXWWo.
.ooooooooooooooo.
""")

# TOUSLED in profile: the three strands out of the crown, the light band from the crown's front into the fringe, the two
# locks of the fringe falling over his forehead to pointed ends, his right side over the top of his ear with a short lock
# in front of it, the nape in two points and a strand out behind
TOUSLED_E = (10, 12, """
..............o...........
........oo...oFo..........
......ooEEoooFFEoooo......
....ooDEEEFFFFFFEEEDoo....
...oDEEFFFFEEEEFFEEDDCoo..
..oDEEFFEEEEDDEEFFEEDDCo..
..oDEEEEEEDDCDEEEFFEEDDCo.
.oCDEEEEDDCCDDEEEEEEDDCCo.
.oCDDEEDDCCCDDDEEEEDDDCCBo
.oCDDDDDCCCDDDDDEEDDDCCBBo
.oCDDDDCCCCDDDDCCDDDCBCCBo
.oCDDDCCCCCDDDCCCCDCooCBo.
.oCDDCCCCCCDDCCCBoCo.oCo..
.oCDCCCCCCDCCBBoo.o...o...
.oCDCCCCCCCBBBo...........
.oCDCCCCBo..oBo...........
.oCCCCCBo....o............
.oCCCCBo..................
oDCCCBo...................
oCoCCBo...................
.o.oCBo...................
....oo....................
""")
BROWS_E = (28, 26, """
CCCC
""")

# ==================================================================================================================
# FACING N (seen from behind)
# ==================================================================================================================
# the back of her skull and her ears; his neck 7 px all the way down
HEAD_N = (6, 16, """
....................................
....................................
.............ooooooooo..............
...........oo444433333oo............
..........o4444443333332o...........
.........o444444333333322o..........
.........o344443333333322o..........
........o33444333333333322o.........
........o33333333333333322o.........
........o33333333333333222o.........
.......oo33333333333333222oo........
......o433333333333333322223o.......
......o323333333333333222222o.......
......o323333333333332222222o.......
.......oo33333333332222222oo........
.........o333333333222222o..........
..........oo33332222222oo...........
............ooo4333322o.............
..............o4333322o.............
..............o4333322o.............
..............o3333322o.............
""")

BODY_N = (14, 37, """
.oooooo4333322oooooo.
o4444333333333322221o
o4443333333333322221o
.o44333333333332221o.
.o44333332333332221o.
..o433333323333221o..
...o4333323333221o...
...o4333323333221o...
...o4333323333221o...
...o8888888887777o...
...o6666666665555o...
...o6666666665555o...
...o666666o666555o...
...o666666o666555o...
...o443332o433322o...
...o443332o433322o...
...o443332o433322o...
...o443322o433222o...
...o43332o.o43322o...
...o43332o.o43322o...
...o43332o.o43322o...
...o43332o.o43322o...
...o43332o.o43322o...
...o33322o.o33222o...
...ooooooo.ooooooo...
""")

# from behind: his left arm (the left of the picture) bent, the elbow a pixel out, the forearm gone round to his pocket;
# his right arm hanging, bent a little at the elbow
FRONT_N = [
    (12, 40, """
.o443o..
.o443o..
.o443o..
o4432o..
o4432o..
o4332o..
.o432o..
..o32o..
..oooo..
"""),
    (30, 40, """
.o332o
.o332o
.o332o
.o321o
.o321o
.o321o
o321o.
o321o.
o321o.
o322o.
o221o.
.ooo..
"""),
]

TEE_N = (14, 37, """
.oooooo.......oooooo.
oUUUUUUUoooooUTTRRRQo
oUUUUUUTTTTTTTTTRRRQo
.oUUUTTTTTTTTTTRRRQo.
.oUUTTTTTTTTTTRRRRQo.
..oUTTTTTTTTRRRRQQo..
...oTTTTTTTRRRRQQo...
...oTTTTTTTRRRRQQo...
...oTTTTTRRRRRQQQo...
...ooooooooooooooo...
""")
TEE_FRONT_N = [
    (12, 40, """
.oUUTo..
.oUTTo..
.oTTRo..
.ooooo..
"""),
    (30, 40, """
.oTRQo
.oRRQo
.oRQQo
.ooooo
"""),
]

TROUSERS_N = (16, 46, """
.oHHHHHHHHHHGGGo
.oNMMMMMMHHHHHGo
.oNMMMMMMHHHHHGo
.oNMMMMHoNMHHHGo
.oNMMMMHoNMHHHGo
.oNMMMMHoNMHHHGo
.oNMMMMHoNMHHHGo
.oNMMMMHoNMHHHGo
oNMMMMHo.oNMHHGo
oNMMMMHo.oNMHHGo
oNMMMMHo.oNMHHGo
""")

BOOTS_N = (15, 57, """
.oZYYYXXo.oZYXXWo.
.oZYYYXXo.oZYXXWo.
.oZYYYXXo.oZYXXWo.
oZZYYXXXo.oYYXWWo.
ooooooooo.ooooooo.
""")

# TOUSLED from behind: the three strands out of the crown, the light band across the upper back of his head, his right
# side (the right of the picture) over the top of his ear and out in a flick under it, a strand out at his left temple,
# the nape in three points
TOUSLED_N = (10, 13, """
...........o................
..........oFo..oo...........
......ooooFFEooEEoo.........
.....ooEFFFFEFFEEDDoo.......
...ooDEFFFFEEFFEEEDDCoo.....
...oDEEFFFEEEEEEEEDDDCCo....
..oDEEFFEEEEDDEEEEDDDCCCo...
.oDEEEEEEEDDCDEEEDDDCCCCBo..
oDCDEEEEDDCCDDEDDDCCCCBBBo..
.oCDDEEDDCCDDDDDCCCCCBBBBo..
.oCDDDDDCCDDDDCCCCCCBBBBAo..
.oCDDDDCCCDDCCCCCCBBBBBBAo..
.oCDDDCCCCCCCCCCBBBBBBBAAo..
.oCCDCCCCCCCCBBBBBBBBAAAAo..
....oCCCCCCCCBBBBBBBBAAAAAo.
....oCCCCCCBBBBBBBAAAAooBAAo
....oCCCCCBBBBBBBAAAAAo.oAAo
.....oCCCCBBBBBBAAAAAo...oo.
......oCCBBBBBAAAAAAo.......
.......oCBooBBAooAAo........
........oo..oBo..oo.........
.............o..............
""")

# ==================================================================================================================
# FACING W (his profile, looking left). The light is top left in every facing: his face is the lit side here. The body,
# the arm, the clothes and the hair are his facing E outlines turned round (x' = 49 - x), each run of fill typed again in
# its lit order; the head is her facing W scalp, ear and eye with his brow, chin and neck.
# ==================================================================================================================
HEAD_W = (11, 16, """
...............................
...............................
............oooooooo...........
..........oo44443333oo.........
.........o444443333332o........
........o4444443333322o........
.......o34444333333322o........
.......o344433333333222o.......
......o3444333333333222o.......
......o3444333333333222o.......
.....o44433332334433222o.......
.....o44ooo333332423222o.......
.....o43igw333332423222o.......
....o443jiw333332433222o.......
....o243jj333333333222o........
.....o4333333333333322o........
.....op33333322333322o.........
.....o4333333333222oo..........
......o3333333222oo............
.......oooo222333o.............
..........o333322o.............
..........o333322o.............
""")

BODY_W = (15, 37, """
..oooooooooooooo..
.o44333333333322o.
.o43333333333332o.
o433333333333332o.
o433333333333322o.
.o43333333333322o.
..o433333333322o..
..o43333333322o...
..o43333333322o...
..o888888888877o..
..o6666666666655o.
..o6666666666655o.
..o666666666655o..
....o44333322o....
....o44333322o....
....o44333322o....
....o44333322o....
....o43433322o....
.....o4333322o....
.....o4333322o....
.....o4333322o....
.....o4333322o....
....o43333222o....
...o333332222o....
...ooooooooooo....
""")

FRONT_W = [
    (22, 38, """
.o443o
.o443o
.o443o
.o443o
.o432o
.o432o
o4332o
o432o.
o432o.
o432o.
o433o.
o332o.
.ooo..
"""),
]

# the tee from his left: the chest is the lit side here, a fold under it, the back in shade
TEE_W = (15, 37, """
..oooooooooooooo..
.oUUUUTTTTTTRRRQo.
.oUUUTTTTTTTRRRQo.
oUUUTTTTTTTTRRRQo.
oUUTTTTTTTTRRRRQo.
.oUTTTRTTTTRRRRQo.
..oUTTTRTTRRRRQo..
..oUTTTTRRRRQQo...
..oTTTRRRRRQQQo...
..oooooooooooooo..
""")
TEE_FRONT_W = [
    (23, 38, """
oUUTo
oUTTo
oUTRo
oTTRo
ooooo
"""),
]

TROUSERS_W = (17, 46, """
oHHHHHHHHHGGGo.
oNMMMMMMMHHHHGo
oNMMMMMMMHHHHGo
oNMMMMMMHHHHGo.
.oNMMMMMHHGoHGo
.oNMMMMMHHGoHGo
.oNMMMMMHHGoHGo
.oNMMMMMHHGoHGo
.oNMMMMMHHGoHGo
..oNMMMMHHGoHGo
..oNMMMMHHGoHGo
""")

BOOTS_W = (17, 57, """
...oZYYXXXWoXWo..
...oZYYXXXWoXWo..
..oZZYYXXXWoXXWo.
.oZYYYXXXWWoXXWo.
.ooooooooooooooo.
""")

# TOUSLED from his left: the fringe is the lit side here (its locks and the crown's front carry the light), the back of
# his head and the nape are in shade
TOUSLED_W = (14, 12, """
...........o..............
..........oFo...oo........
......ooooFFEoooEDoo......
....ooEFFFFFFFEEEDDCoo....
..ooEFFFFFFEEEEEEDDDCCo...
..oEFFFFEEEEEEDDEEDDCCBo..
.oEEFFEEEEDDCDEEDDDCCBBo..
.oDEEFEEEDDCCDDEDDDCCCBBo.
oDEEEEDDCCCDDDDDDCCCCBBAo.
oDEEEDDDCCCDDDDCCCCCBBBAo.
oEEDBDEEDDCCDDDDCCCCCBBAo.
.oEDooDEEDCCCDDDCCCCCBBAo.
..oDo.oDoDDCCCDDCCCCBBBAo.
...o...o.ooDDCCCCDCCBBBAo.
...........oDCCCCCCCBBBAo.
...........oCo..oCCCCBBAo.
............o....oCCCBBAo.
..................oCCBBAo.
...................oCCBBAo
...................oCBBoAo
...................oBAo.o.
....................oo....
""")
BROWS_W = (18, 26, """
CCCC
""")

HEAD = {'S': HEAD_S, 'E': HEAD_E, 'N': HEAD_N, 'W': HEAD_W}
BODY = {'S': BODY_S, 'E': BODY_E, 'N': BODY_N, 'W': BODY_W}
FRONT = {'S': FRONT_S, 'E': FRONT_E, 'N': FRONT_N, 'W': FRONT_W}
ITEMS = {
    'tee': {'S': TEE_S, 'E': TEE_E, 'N': TEE_N, 'W': TEE_W},
    'trousers': {'S': TROUSERS_S, 'E': TROUSERS_E, 'N': TROUSERS_N, 'W': TROUSERS_W},
    'boots': {'S': BOOTS_S, 'E': BOOTS_E, 'N': BOOTS_N, 'W': BOOTS_W},
}
ITEM_FRONT = {'tee': {'S': TEE_FRONT_S, 'E': TEE_FRONT_E, 'N': TEE_FRONT_N, 'W': TEE_FRONT_W}}
ITEM_Z = {'trousers': 30, 'boots': 20, 'tee': 40}
HAIR = {'tousled': {'S': TOUSLED_S, 'E': TOUSLED_E, 'N': TOUSLED_N, 'W': TOUSLED_W}}
BROWS = {'S': BROWS_S, 'E': BROWS_E, 'W': BROWS_W}

# his first colours (the wardrobe recolours every slot; these are only what the pictures show)
PAL = {
    'o': '#2e1a01',
    '1': '#85383a', '2': '#de7e6e', '3': '#fcc49c', '4': '#fedca7',          # her skin ramp, the first pick
    '5': '#2c3140', '6': '#434a5c', '7': '#5a6274', '8': '#7b8494',          # his underclothes: slate
    'w': '#b4cbce', 'g': '#fef9f0', 'i': '#27425e', 'j': '#5b86a8',          # the eye: her white and glint, a blue iris
    'p': '#b9705f',                                                           # the lip, a step quieter than hers
    'A': '#24150f', 'B': '#3a2417', 'C': '#53351f', 'D': '#6f4a2a', 'E': '#8d643a', 'F': '#c39a62',   # brown hair
    'Q': '#364a60', 'R': '#536d85', 'T': '#7591a6', 'U': '#9fb4c2',          # the tee: slate blue
    'G': '#282a22', 'H': '#3d4034', 'M': '#565a48', 'N': '#6f7460',          # the trousers: olive canvas
    'W': '#2e1f16', 'X': '#4a3222', 'Y': '#6a4830', 'Z': '#8a6340',          # the boots: brown leather
}
